"""Static checks for a Ren'Py translation patch. Standard library only (Python 3.11+).

    python ci/renpy_check.py [ci/renpy_check.toml]

Everything about one game lives in the TOML file, so this script can be copied to another
Ren'Py project as it is. Without [source] the checks that need the original script are skipped.
Prints "file:line: [rule] message" and exits 1 when anything is found.
"""
from __future__ import annotations

import json
import re
import sys
import tomllib
from collections.abc import Iterator
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

STRING = r'"((?:[^"\\]|\\.)*)"'
HEADER = re.compile(r"translate (\w+) (style )?(\w+):\s*(?:#.*)?$")
SPEAKER = r'[A-Za-z_]\w*|"(?:[^"\\]|\\.)*"'
SAY = re.compile(rf"\s+(?:({SPEAKER})(?: [\w ]+?)? )?{STRING}((?: nointeract)?)\s*$")
VOICE = re.compile(r"\s+(voice .+?)\s*$")
PAIR = re.compile(rf"\s+(old|new) {STRING}\s*$")
# "%%" and "%(name)s" are the only safe uses: Ren'Py 6/7 runs `text % dict` on every line shown.
BAD_PERCENT = re.compile(r"%(?!\(\w+\)[-#0 +]*\d*(?:\.\d+)?[a-zA-Z])")
FORMAT = re.compile(r"%(?:\(\w+\))?[-#0+]*\d*(?:\.\d+)?[a-zA-Z%]")
TAG = re.compile(r"\{[^{}]*\}")
FIELD = re.compile(r"(?<!\[)\[[^\[\]]+\]")
KANA = re.compile(r"[\u3041-\u3096\u30a1-\u30fa]")
RUBY = re.compile(r"\{/?r[bt]\}")
API = re.compile(r"(?<![\w.])renpy\.([A-Za-z_]\w*)")
JOSA = {"이": True, "은": True, "을": True, "과": True, "가": False, "는": False, "를": False, "와": False}


@dataclass
class Source:
    """One line of the original script."""

    speaker: str | None
    text: str
    voices: list[str]


@dataclass
class Block:
    """One `translate <language> <id>:` block."""

    file: str
    line: int
    says: list[tuple[int, str | None, str]] = field(default_factory=list)
    voices: list[str] = field(default_factory=list)


@dataclass(frozen=True)
class Finding:
    file: str
    line: int
    rule: str
    message: str
    key: str = ""

    def __str__(self) -> str:
        return f"{self.file}:{self.line}: [{self.rule}] {self.message}"


class Checker:
    def __init__(self, root: Path, config: dict[str, Any]) -> None:
        self.root, self.config = root, config
        self.game = config["paths"]["game"]
        self.language = config["paths"]["language"]
        self.tl = f"{self.game}/tl/{self.language}"
        self.found: list[Finding] = []
        self.blocks: dict[str, Block] = {}
        self.strings: dict[str, tuple[str, int, str]] = {}
        self.api = self.words(config["paths"]["api"])
        self.particles = [
            (re.compile(re.escape(word) + "([이은을과가는를와])(?=[ ,.])"), (ord(word[-1]) - 0xAC00) % 28 != 0)
            for word in config.get("glossary", {})
        ]

    def add(self, file: str, line: int, rule: str, message: str, key: str = "") -> None:
        self.found.append(Finding(file, line, rule, message, key))

    def words(self, path: str) -> set[str]:
        return set((self.root / path).read_text("utf-8").split())

    # -- reading ---------------------------------------------------------------------------------
    def read_translation(self, file: str, text: str) -> None:
        """Strict on purpose: a line this does not understand is an error, never skipped."""
        mode, block, old = "", Block(file, 0), None
        for number, line in enumerate(text.splitlines(), 1):
            if not line.strip() or line.lstrip().startswith("#"):
                continue
            if not line[0].isspace():
                if old:
                    self.add(file, old[0], "syntax", "old without new")
                    old = None
                header = HEADER.match(line)
                if not header:
                    mode = ""
                    self.add(file, number, "syntax", f"not a translate header: {line[:60]}")
                    continue
                language, style, name = header.groups()
                if language != self.language:
                    self.add(file, number, "syntax", f"language is {language}, expected {self.language}")
                mode = "python" if style else name if name in ("strings", "python") else "block"
                if mode == "block":
                    block = Block(file, number)
                    if name in self.blocks:
                        first = self.blocks[name]
                        self.add(file, number, "duplicate", f"{name} is already in {first.file}:{first.line}", name)
                    else:
                        self.blocks[name] = block
            elif mode == "python":
                continue
            elif mode == "strings" and (pair := PAIR.match(line)):
                kind, value = pair.groups()
                if (kind == "old") == (old is not None):
                    self.add(file, number, "syntax", f"{kind} out of order")
                if kind == "old":
                    old = (number, value)
                elif old:
                    self.add_string(file, old[0], old[1], value)
                    old = None
            elif mode == "block" and (say := SAY.match(line)):
                block.says.append((number, say[1], say[2]))
            elif mode == "block" and (voice := VOICE.match(line)):
                block.voices.append(voice[1])
            else:
                self.add(file, number, "syntax", f"unexpected line: {line.strip()[:60]}")
        if old:
            self.add(file, old[0], "syntax", "old without new")

    def add_string(self, file: str, line: int, old: str, new: str) -> None:
        if old in self.strings:
            first = self.strings[old]
            # Ren'Py refuses to start: "A translation for ... already exists".
            self.add(file, line, "duplicate", f"string already translated in {first[0]}:{first[1]}: {old[:40]}", old)
        else:
            self.strings[old] = (file, line, new)

    def read_source(self) -> tuple[dict[str, Source], set[str]]:
        says: dict[str, Source] = {}
        menus: set[str] = set()
        for path in sorted(self.root.glob(self.config["source"]["catalog"])):
            with path.open(encoding="utf-8") as rows:
                for raw in rows:
                    row = json.loads(raw)
                    text, name = row["source"]["text_ja"], row["localization"]["translation_id"]
                    if name:
                        speaker = row["speaker"]["code"] if row["speaker"] else None
                        voices = [c.strip() for c in row["source"]["group_code"] if c.strip().startswith("voice ")]
                        says[name] = Source(speaker, text, voices)
                    else:
                        menus.add(text)
        return says, menus

    # -- rules -----------------------------------------------------------------------------------
    def check_text(self, file: str, line: int, text: str, key: str, percent: bool) -> None:
        if percent and BAD_PERCENT.search(text.replace("%%", "")):
            self.add(file, line, "percent", f"crashes when shown; use ％ or %%: {text[:50]}", key)
        if text.count("{rb}") != text.count("{/rb}") or text.count("{rt}") != text.count("{/rt}"):
            self.add(file, line, "tags", f"unclosed ruby tag: {text[:50]}", key)
        if KANA.search(text):
            self.add(file, line, "untranslated", f"kana left in the translation: {text[:50]}", key)
        for good, bad in self.config.get("glossary", {}).items():
            for word in bad:
                if word in text:
                    self.add(file, line, "glossary", f"「{word}」 should be 「{good}」", key)
        for regex, final in self.particles:
            for hit in regex.finditer(text):
                if JOSA[hit[1]] != final:
                    self.add(file, line, "particle", f"wrong particle: 「{hit[0]}」", key)

    def check_translation(self) -> None:
        for name, block in self.blocks.items():
            for line, _, text in block.says:
                self.check_text(block.file, line, text, name, self.config["paths"].get("percent", True))
        for old, (file, line, new) in self.strings.items():
            self.check_text(file, line, new, old, False)
            if not new.strip() and old.strip():
                self.add(file, line, "untranslated", f"empty translation: {old[:40]}", old)
            for what, regex in (("format", FORMAT), ("tag", TAG), ("variable", FIELD)):
                if sorted(regex.findall(old)) != sorted(regex.findall(new)):
                    self.add(file, line, "tags", f"{what} differs from the original: {old[:40]}", old)

    def check_against_source(self) -> None:
        says, menus = self.read_source() if "catalog" in self.config["source"] else ({}, set())
        engine = self.words(self.config["source"]["ids"])
        for name in sorted(engine - self.blocks.keys()):
            self.add(self.tl, 0, "missing", f"no translation block for {name}: the original text is shown", name)
        for name in sorted(self.blocks.keys() - engine):
            block = self.blocks[name]
            self.add(block.file, block.line, "unknown-id", f"the game has no line with the id {name}", name)
        for text in sorted(menus - self.strings.keys()):
            self.add(self.tl, 0, "missing", f"menu text is not translated: {text[:40]}", text)
        for name, block in self.blocks.items():
            if not (source := says.get(name)):
                continue
            if len(block.says) != 1:
                self.add(block.file, block.line, "shape", f"{len(block.says)} lines of dialogue, expected 1", name)
                continue
            line, speaker, text = block.says[0]
            if speaker != source.speaker:
                self.add(block.file, line, "speaker", f"speaker is {speaker}, original has {source.speaker}", name)
            if block.voices != source.voices:
                self.add(block.file, line, "voice", f"voice is {block.voices}, original has {source.voices}", name)
            if (source.text[:1] in "「『") != (text[:1] in "「『"):
                self.add(block.file, line, "quote", f"spoken/narrated differs, lines may be shifted: {text[:40]}", name)
            for what, regex in (("tag", TAG), ("variable", FIELD)):
                original, korean = (sorted(regex.findall(RUBY.sub("", t))) for t in (source.text, text))
                if original != korean:
                    self.add(block.file, line, "tags", f"{what} differs from the original: {text[:40]}", name)

    def check_code(self, file: str, text: str) -> None:
        code = re.sub(r"(?m)^[ \t]*#.*", "", text)

        def line_of(hit: re.Match[str]) -> int:
            return code.count("\n", 0, hit.start()) + 1

        for hit in API.finditer(code):
            if hit[1] not in self.api:
                self.add(file, line_of(hit), "api", f"renpy.{hit[1]} is not in every supported engine", hit[1])
        for rule in self.config.get("forbid", []):
            for hit in re.finditer(rule["pattern"], code, re.MULTILINE):
                self.add(file, line_of(hit), rule["rule"], rule["reason"])
        for rule in self.config.get("follow", []):
            for hit in re.finditer(rule["when"], code):
                after = code[hit.end() :].split("\n", rule["within"] + 1)[1 : rule["within"] + 1]
                if not re.search(rule["then"], "\n".join(after)):
                    self.add(file, line_of(hit), rule["rule"], rule["reason"])

    def check_release_list(self, files: list[str]) -> None:
        release = self.config["release"]
        shipped, local = set(release["shipped"]), set(release["local_only"])
        code = {f for f in files if not f.startswith(self.tl + "/")}
        listed = {f"{self.game}/{name}" for name in shipped | local}
        for name in sorted(shipped & local):
            self.add(name, 0, "release", "listed as both shipped and local only")
        for file in sorted(code - listed):
            self.add(file, 0, "release", "new file: list it under shipped or local_only")
        for file in sorted(listed - code):
            self.add(file, 0, "release", "listed in the config but missing")

    # -- running ---------------------------------------------------------------------------------
    def files(self) -> Iterator[tuple[str, str]]:
        for path in sorted((self.root / self.game).rglob("*.rpy")):
            file = path.relative_to(self.root).as_posix()
            try:
                yield file, path.read_text("utf-8-sig")
            except UnicodeDecodeError as error:
                self.add(file, 0, "syntax", f"not UTF-8: {error}")

    def run(self) -> list[Finding]:
        texts = dict(self.files())
        for file, text in texts.items():
            if file.startswith(self.tl + "/"):
                self.read_translation(file, text)
            self.check_code(file, text)
        self.check_translation()
        if "source" in self.config:
            self.check_against_source()
        if "release" in self.config:
            self.check_release_list(list(texts))
        if not self.blocks:
            self.add(self.tl, 0, "missing", "no translation blocks were read: is the path right?")
        return self.apply_exceptions()

    def apply_exceptions(self) -> list[Finding]:
        """Exceptions name one rule and one id. One that no longer matches is an error, so none go stale."""
        left = self.found
        for allow in self.config.get("allow", []):
            kept = [f for f in left if (f.rule, f.key) != (allow["rule"], allow["id"])]
            if len(kept) == len(left):
                message = f"remove unused exception: {allow['rule']} {allow['id']}"
                kept.append(Finding("config", 0, "stale-allow", message))
            left = kept
        return left


def main() -> int:
    config = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).with_suffix(".toml")
    checker = Checker(config.resolve().parents[1], tomllib.loads(config.read_text("utf-8")))
    findings = checker.run()
    for finding in findings:
        print(finding)
    print(f"{len(checker.blocks)} blocks, {len(checker.strings)} strings: {len(findings)} problem(s)")
    return 1 if findings else 0


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")  # type: ignore[union-attr]
    raise SystemExit(main())
