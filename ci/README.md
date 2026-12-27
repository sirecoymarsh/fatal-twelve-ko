# 렌파이 번역 검사

```powershell
python ci/renpy_check.py
```

```powershell
python ci/test_renpy_check.py
```

첫 명령은 `latest/game` 전체를 2초쯤에 훑습니다. 둘째는 과거 버그를 지금 파일에 되살려 넣고 여전히 잡히는지 봅니다.
GitHub 에서는 PR 과 `main` 푸시마다 둘 다 돌아갑니다. 게임 파일은 필요 없습니다.

## 막는 것

| 과거 버그 | 규칙 |
|---|---|
| `90%` 대사에서 게임이 멈춤 (2.0.1) | `percent` |
| 선택지 위 대사 7곳, ID 가 어긋난 대사 1곳, 음성 블록 2곳이 빠짐 (2.0.2) | `missing`, `unknown-id` |
| 대사가 한 칸씩 밀림 | `quote`, `speaker`, `voice` |
| 용어·인명 표기가 갈림, 용어를 바꾼 뒤 조사가 안 맞음 | `glossary`, `particle` |
| 개방을 취소해도 플로우 차트가 열려 있음 | `flowchart-state` |
| 건너뛴 영상이 메뉴를 덮음 | `movie-stop` |
| 개발자용 1회 복구 파일이 배포 소스에 섞임 | `release` |
| 구판 엔진에 없는 함수·코덱, `-O` 로 사라지는 `assert`, `renpy.version` 오용 | `api`, `encoding`, `assert`, `engine-version` |

`flowchart-state` 와 `movie-stop` 은 같은 실수가 되돌아오는 것만 막습니다. 다른 상태 버그는 못 잡습니다.
`quote` 는 대사와 지문이 섞인 구간이 밀렸을 때만 드러납니다.

## 못 막는 것

- 원문에 없는 문장을 지어내거나 뜻을 잘못 옮긴 것
- 구판과 Steam판 사이의 세이브 호환
- 시험 실행이 사용자 설정(`game/saves`)을 바꾸는 것
- 실행해야 정해지는 값의 오류 (예: 없는 시간대 이름을 변수로 넘김)

배포 전에는 지금처럼 직접 실행해서 확인해야 합니다.

## 고칠 때

- 규칙에 걸렸지만 맞는 문장이면 `renpy_check.toml` 의 `[[allow]]` 에 ID 와 이유를 적습니다. 쓰이지 않게 된 예외는 오류로 알려 줍니다.
- `latest/game` 에 `.rpy` 를 새로 넣으면 `shipped` 나 `local_only` 에 적어야 합니다.
- 용어를 새로 정하면 `[glossary]` 에 더합니다.

## 다른 렌파이 게임에 쓰기

`renpy_check.py` 와 `make_renpy_api.py` 를 복사하고, `[paths]` 만 있는 `renpy_check.toml` 로 시작합니다.
`renpy_api.txt` 는 `make_renpy_api.py` 로 만듭니다. 엔진이 `%` 치환을 하지 않는 게임이면 `[paths]` 에 `percent = false` 를 적습니다.
`[source]` 의 `ids` 에는 게임이 실제로 가진 번역 ID 목록을 넣습니다. 이 저장소의 목록은 두 판본의 엔진이 읽은
`translator.default_translates` 에서 뽑았고 서로 같았습니다. 도구로 다시 계산한 ID 는 한 곳이 틀려 있었습니다.
