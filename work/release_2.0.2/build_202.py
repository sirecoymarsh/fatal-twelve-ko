"""2.0.2: 2.0.1 ZIP 에 선택지 위 대사 번역 블록 파일 하나를 더한다.

빠진 10개 번역 블록(메뉴와 함께 나오는 대사 7, 007_2 ID 불일치 1, 음성만 있는 블록 2)을
tl/korean/scenario/scenario_zz_choice_prompts.rpyc 로 넣는다. 구판(6.99.14.3)·Steam판(7.3.5)
엔진으로 각각 컴파일한 rpyc 를 쓴다. 기존 131개 파일은 바꾸지 않고, 2.0.1 설치본에서
바로 올릴 수 있게 v2-0-1-installed 사전 상태 묶음을 더한다.
"""
import hashlib, json, zipfile
from pathlib import Path

WORK = Path(__file__).resolve().parent
PROJECT = WORK.parents[1]
PUBLISH = PROJECT / "게시용"
PREVIOUS = "FatalTwelve_KoreanPatch_2.0.1"
RELEASE = "FatalTwelve_KoreanPatch_2.0.2"
BASE_ZIP = PUBLISH / (PREVIOUS + ".zip")
BASE_HASH = "28d47e2e18f804b90db10e38e939383cdf750db2470d6019e3f91d1697b73e19"
OUTPUT = PUBLISH / (RELEASE + ".zip")
NEW_REL = "game/tl/korean/scenario/scenario_zz_choice_prompts.rpyc"
NEW_FILES = {
    "payload/" + NEW_REL: WORK / "sources/legacy_scenario_zz_choice_prompts.rpyc",
    "steam/" + NEW_REL: WORK / "sources/steam_scenario_zz_choice_prompts.rpyc",
}


def sha(data):
    return hashlib.sha256(data).hexdigest()


def rec(data):
    return {"size": len(data), "sha256": sha(data)}


def patch_readme(raw):
    text = raw.decode("utf-8-sig")
    assert text.count("통합 패치 2.0.1") == 1
    text = text.replace("통합 패치 2.0.1", "통합 패치 2.0.2", 1)
    text = text.replace(
        "2.0.1 수정\n",
        "2.0.2 수정\n선택지와 함께 나오는 대사 7곳과 번역 블록 ID가 어긋나 있던 대사 1곳이 일본어로 나오던 것을 한국어로 고쳤습니다.\n\n2.0.1 수정\n", 1)
    needle = "확인된 2.0.0 설치본에서는 바로 업그레이드할 수 있습니다. 복원하면 해당 2.0.0 상태로 돌아갑니다."
    assert text.count(needle) == 1
    text = text.replace(needle, "확인된 2.0.0·2.0.1 설치본에서는 바로 업그레이드할 수 있습니다. 복원하면 설치 직전 상태로 돌아갑니다.", 1)
    text = text.replace("기존 2.0.0의 파일 해시가 거절되면", "기존 설치본의 파일 해시가 거절되면", 1)
    return text.encode("utf-8")


def patch_edition(payload, profiles, new_entry):
    states = []
    for entry in payload:
        target = {"size": entry["size"], "sha256": entry["sha256"]}
        same = next((s for s in entry["pre_states"] if s["kind"] == "file"
                     and s["size"] == target["size"] and s["sha256"] == target["sha256"]), None)
        if same is None:
            same = {"id": "v2-0-1-file", "kind": "file", **target}
            entry["pre_states"].append(same)
        states.append({"path": entry["path"], "state_id": same["id"]})
    payload.append(new_entry)
    for profile in profiles:
        profile["states"].append({"path": NEW_REL, "state_id": "absent"})
    states.append({"path": NEW_REL, "state_id": "absent"})
    profiles.append({"id": "v2-0-1-installed", "states": states})


def emit():
    assert sha(BASE_ZIP.read_bytes()) == BASE_HASH
    new_data = {name: path.read_bytes() for name, path in NEW_FILES.items()}
    with zipfile.ZipFile(BASE_ZIP) as base:
        msrc = base.read(PREVIOUS + "/install_manifest.json")
        assert base.read(PREVIOUS + "/install_manifest.sha256").split()[0].decode() == sha(msrc)
        manifest = json.loads(msrc)
        assert manifest["release_version"] == "2.0.1"
        inventory = {r["path"]: {"size": r["size"], "sha256": r["sha256"]} for r in manifest["package_files"]}
        names = {i.filename.removeprefix(PREVIOUS + "/") for i in base.infolist() if not i.is_dir()}
        assert names == inventory.keys() | {"install_manifest.json", "install_manifest.sha256"}
        changes = {}
        readme = base.read(PREVIOUS + "/README_KO.txt")
        assert rec(readme) == inventory["README_KO.txt"]
        changes["README_KO.txt"] = patch_readme(readme)
        for prefix, payload, profiles in (("payload", manifest["payload"], manifest["supported_prestate_profiles"]),
                                          ("steam", manifest["steam"]["payload"], manifest["steam"]["profiles"])):
            name = prefix + "/" + NEW_REL
            entry = {"path": NEW_REL, "package_path": name, **rec(new_data[name]), "kind": "compiled",
                     "pre_states": [{"id": "absent", "kind": "absent"}]}
            patch_edition(payload, profiles, entry)
        for row in manifest["package_files"]:
            if row["path"] in changes:
                row.update(rec(changes[row["path"]]))
        for name, data in new_data.items():
            manifest["package_files"].append({"path": name, **rec(data)})
            changes[name] = data
        manifest.update(patch_id="fatal-twelve-ko-2-0-2", release_version="2.0.2", release_root_name=RELEASE)
        mbytes = (json.dumps(manifest, ensure_ascii=False, indent=2) + "\n").encode("utf-8")
        changes["install_manifest.json"] = mbytes
        changes["install_manifest.sha256"] = (sha(mbytes) + " *install_manifest.json\n").encode("ascii")
        scratch = OUTPUT.with_suffix(".zip.partial")
        template = base.getinfo(PREVIOUS + "/README_KO.txt")
        with zipfile.ZipFile(scratch, "w") as out:
            for name in sorted(names | set(new_data)):
                if name in names:
                    src = base.getinfo(PREVIOUS + "/" + name)
                else:
                    src = template
                info = zipfile.ZipInfo(RELEASE + "/" + name, src.date_time)
                info.compress_type = zipfile.ZIP_DEFLATED if name in new_data else src.compress_type
                if name in changes:
                    out.writestr(info, changes[name]); continue
                with base.open(src) as s, out.open(info, "w") as t:
                    h = hashlib.sha256(); n = 0
                    while chunk := s.read(1 << 20):
                        t.write(chunk); h.update(chunk); n += len(chunk)
                    assert {"size": n, "sha256": h.hexdigest()} == inventory[name], name
    scratch.replace(OUTPUT)
    ah = sha(OUTPUT.read_bytes())
    (WORK / "archive.sha256").write_text(f"{ah}  {OUTPUT.name}\n", encoding="ascii")
    ev = {"archive": OUTPUT.as_posix(), "size": OUTPUT.stat().st_size, "sha256": ah, "baseline_sha256": BASE_HASH,
          "manifest_sha256": sha(mbytes), "added": {k: rec(v) for k, v in new_data.items()}}
    (WORK / "build.json").write_text(json.dumps(ev, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(json.dumps(ev, ensure_ascii=False))


if __name__ == "__main__":
    emit()
