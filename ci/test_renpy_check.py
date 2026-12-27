"""Puts real past bugs back into the current files and checks that each one is reported.

    python ci/test_renpy_check.py
"""
from __future__ import annotations

import re
import tomllib
import unittest
from collections.abc import Callable, Iterator
from functools import cache
from pathlib import Path

from renpy_check import Checker, Finding, Source

ROOT = Path(__file__).resolve().parents[1]
CONFIG = tomllib.loads(Path(__file__).with_name("renpy_check.toml").read_text("utf-8"))
GAME = "latest/game/"
SCENARIO = GAME + "tl/korean/scenario/"
CHART = GAME + "f12_flowchart.rpy"
Texts = dict[str, str]


@cache
def current() -> Texts:
    return dict(Checker(ROOT, CONFIG).files())


@cache
def source() -> tuple[dict[str, Source], set[str]]:
    return Checker(ROOT, CONFIG).read_source()


class Edited(Checker):
    """The current files with an edit applied in memory."""

    def __init__(self, edit: Callable[[Texts], None]) -> None:
        super().__init__(ROOT, CONFIG)
        self.texts = dict(current())
        edit(self.texts)

    def files(self) -> Iterator[tuple[str, str]]:
        yield from self.texts.items()

    def read_source(self) -> tuple[dict[str, Source], set[str]]:
        return source()


def swap(file: str, old: str, new: str) -> Callable[[Texts], None]:
    def edit(texts: Texts) -> None:
        assert old in texts[file], f"{old!r} is no longer in {file}: update this test"
        texts[file] = texts[file].replace(old, new, 1)

    return edit


def append(file: str, code: str) -> Callable[[Texts], None]:
    return lambda texts: texts.update({file: texts.get(file, "") + code})


class PastBugs(unittest.TestCase):
    def caught(self, edit: Callable[[Texts], None], rule: str, count: int = 1) -> list[Finding]:
        found = Edited(edit).run()
        self.assertEqual([f.rule for f in found], [rule] * count, "\n".join(map(str, found[:9])))
        return found

    def test_current_files_are_clean(self) -> None:
        self.assertEqual(Checker(ROOT, CONFIG).run(), [])

    def test_percent_crash(self) -> None:  # fixed in 2.0.1
        for file, text in (("001", "90"), ("003", "0.003"), ("012_01GH", "10")):
            with self.subTest(file):
                self.caught(swap(f"{SCENARIO}scenario_{file}.rpy", text + "％", text + "%"), "percent")

    def test_lines_left_in_japanese(self) -> None:  # fixed in 2.0.2: 7 menu prompts, 1 wrong id, 2 voice only
        found = self.caught(lambda t: void(t.pop(SCENARIO + "scenario_zz_choice_prompts.rpy")), "missing", 10)
        self.assertIn("f007_2_0b1fdfdf", {f.key for f in found})

    def test_menu_text_not_translated(self) -> None:
        pair = '    old "開いてみよう"\n    new "펼쳐 보자"\n'
        self.caught(swap(GAME + "tl/korean/strings/scenario_strings.rpy", pair, ""), "missing")

    def test_old_terms_and_spellings(self) -> None:  # 2026-09-03, 10-02
        for good, bad in (("앨런", "알란"), ("다이아나", "다이애나"), ("오구마", "코구마"), ("시게쓰구", "시게츠구"),
                          ("스콜피언", "스콜피온"), ("대전당", "대회랑"), ("인과의 시각", "인과의 때")):
            with self.subTest(bad):
                file = next(f for f, t in current().items() if f.startswith(SCENARIO) and good in t)
                self.caught(swap(file, good, bad), "glossary")

    def test_particle_left_behind_by_a_term_change(self) -> None:  # 2026-10-02
        file, old = next((f, m[0]) for f, t in current().items() if (m := re.search("대전당은(?= )", t)))
        self.caught(swap(file, old, "대전당는"), "particle")

    def test_shifted_lines(self) -> None:  # 2026-08: lines 310-351 of script 001 were one row off
        def shift(texts: Texts) -> None:
            file = SCENARIO + "scenario_001.rpy"
            lines = texts[file].split("\n")
            says = [i for i, line in enumerate(lines) if line.endswith('"')][310:352]
            moved = [re.search('".*', lines[i])[0] for i in says]  # type: ignore[index]
            for i, text in zip(says, moved[-1:] + moved[:-1], strict=True):
                lines[i] = lines[i][: lines[i].index('"')] + text
            texts[file] = "\n".join(lines)

        found = Edited(shift).run()
        self.assertGreater(len(found), 5)
        self.assertEqual({f.rule for f in found}, {"quote"})

    def test_same_text_translated_twice(self) -> None:  # the game refuses to start
        again = '\n    old "凛火"\n    new "린카"\n'
        self.caught(append(GAME + "tl/korean/ui_complete_strings.rpy", again), "duplicate")

    def test_flowchart_stays_open_after_cancel(self) -> None:  # 2026-11-16
        good = "action Function(f12_fc_set_revealed, not fc_reveal)"
        self.caught(swap(CHART, good, 'action ToggleField(persistent, "f12_fc_reveal")'), "flowchart-state")

    def test_skipped_movie_covers_the_menu(self) -> None:  # 2026-10-02: both stops are needed
        stop = 'renpy.music.stop(channel="movie", fadeout=0)'
        self.caught(swap(CHART, stop, "pass"), "movie-stop")
        self.caught(swap(CHART, "    $ " + stop, ""), "movie-stop")

    def test_developer_only_file_in_the_release(self) -> None:  # 2026-10-02
        self.caught(append(GAME + "f12_local_new_repair.rpy", "init 999 python:\n    pass\n"), "release")

    def test_code_the_old_engine_cannot_run(self) -> None:  # tracebacks of 2026-09-28 .. 11-16
        for code, rule in (("renpy.translate_string(u'x')", "api"), ("codecs.open(p, 'r', 'utf-8-sig')", "encoding"),
                           ("assert capture('x')", "assert"), ("result['engine'] = renpy.version", "engine-version")):
            with self.subTest(code):
                self.caught(append(CHART, f"\ninit python:\n    {code}\n"), rule)

    def test_unreadable_line_is_not_skipped(self) -> None:
        self.caught(append(SCENARIO + "scenario_001.rpy", '\ntranslate korean strings:\n    olld "x"\n'), "syntax")

    def test_style_blocks_are_accepted(self) -> None:  # used by other Ren'Py translations
        style = '\ntranslate korean style say_label:\n    font "fonts/x.ttf"\n'
        self.assertEqual(Edited(append(GAME + "tl/korean/f12_slot.rpy", style)).run(), [])

    def test_speaker_given_as_text(self) -> None:  # "병사 2" "...": also valid, and still checked
        file = SCENARIO + "scenario_001.rpy"
        self.caught(swap(file, '    rinka "', '    "린카" "'), "speaker")

    def test_unused_exception_is_reported(self) -> None:
        line = "'게이코 씨가 편지를 썼다'는"
        self.caught(swap(SCENARIO + "scenario_004.rpy", line, "「게이코 씨가 편지를 썼다」는"), "stale-allow")


def void(_: object) -> None:
    return None


if __name__ == "__main__":
    unittest.main()
