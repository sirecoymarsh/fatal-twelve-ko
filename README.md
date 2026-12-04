# 페이털 트웰브 (Fatal Twelve) 한국어 패치

## 한국어 통합 패치 2.0.2

**[Windows용 2.0.2 패치 ZIP 바로 받기](https://github.com/sirecoymarsh/fatal-twelve-ko/releases/download/v2.0.2/FatalTwelve_KoreanPatch_2.0.2.zip)** · [최신 릴리스 및 SHA-256](https://github.com/sirecoymarsh/fatal-twelve-ko/releases/latest)

Steam 기본판(Build 11212151, Ren’Py 7.3.5)과 기존 패치 대상 구판(Ren’Py 6.99.14.3)을 지원합니다. 최종 검수 대사·선택지 18,184개 항목, 한국어 UI와 그래픽 90개, 오프닝·엔딩 영상 4편, 플로우 차트와 갤러리 편의 기능을 포함합니다. 특전 메뉴에서 미니 보이스 드라마 세 트랙의 한국어 대본을 읽을 수 있고, 공식 WAV 음원이 있으면 재생에 맞춰 자막을 볼 수 있습니다. 2.0.1에서는 퍼센트 기호가 들어간 본편 대사 세 곳의 크래시를 고쳤고, 2.0.2에서는 선택지와 함께 나오는 대사 7곳과 번역 블록이 어긋나 있던 대사 1곳이 일본어로 나오던 것을 한국어로 고쳤습니다. 설치기는 정품 게임 파일에서 한국어 그래픽과 영상을 차분으로 복원합니다.

게임을 종료하세요. 2.0.1을 설치했다면 복원 없이 바로 2.0.2를 설치하면 됩니다. 기존 설치본의 파일 해시가 거절되면 기존 패치 폴더의 **복원.cmd**를 먼저 실행하세요. 2.0.2 ZIP 전체를 게임 폴더 밖에 푼 뒤 **설치.cmd**를 열어 `fatal.exe`가 있는 폴더를 선택하세요. 게임의 **환경 설정 → 시스템 → 언어**에서 한국어를 선택할 수 있습니다. **복원.cmd**는 설치 직전 상태로 되돌립니다. 구판에서 v1.0.0을 사용 중이라면 그대로 업그레이드할 수 있습니다. 세이브는 만든 판본에서 불러오세요. 구판과 Steam판 간의 세이브 호환은 지원하지 않습니다.

<details>
<summary>이전 텍스트 패치 v1.0.0과 초기 프로젝트 기록</summary>

Fatal Twelve 본편·DLC를 위한 비공식 한국어화 프로젝트입니다.

번역은 **일본어 원문을 기준**으로 진행했으며, 공식 영어 번역문은 번역 입력으로 사용하지 않았습니다. 일본어·영어 언어 슬롯은 수정하지 않고 별도의 한국어 슬롯을 추가합니다.

## v1.0.0 배포 정보

- 버전: `1.0.0`
- 패치: `release/FatalTwelve_KoreanPatch_1.0.0.zip`
- SHA-256: `dae1890ffdad3010c16e4079fbd02424145b1e55ca8f76e475a1c45cdbdbb872`
- 구성: 컴파일된 `.rpyc` 32개와 해시 검증형 설치·복원 스크립트
- 원본 게임 실행 파일·아카이브·음원·이미지: **미포함**

## 설치

1. 게임을 완전히 종료합니다.
2. `release/FatalTwelve_KoreanPatch_1.0.0.zip`을 원하는 폴더에 풉니다.
3. Windows PowerShell 5.1에서 아래 명령을 실행합니다.

```powershell
powershell.exe -NoProfile -ExecutionPolicy Bypass -File .\Install-KoreanPatch.ps1 -GameRoot "Fatal Twelve 게임 폴더"
```

4. `INSTALL PASS`가 표시되었는지 확인합니다.
5. 게임 환경 설정의 언어 항목에서 **한국어**를 선택합니다.

## 원상 복원

게임을 종료한 뒤 패치 폴더에서 실행합니다.

```powershell
powershell.exe -NoProfile -ExecutionPolicy Bypass -File .\Restore-KoreanPatch.ps1 -GameRoot "Fatal Twelve 게임 폴더"
```

`RESTORE PASS`가 표시되었는지 확인합니다.

설치기는 패치와 지원 대상 원본의 SHA-256을 먼저 검사합니다. 백업·상태·복구 사본은 기본적으로 LocalAppData의 별도 폴더에 보관됩니다. 알려진 원본과 다르면 설치 또는 복원을 시작하지 않습니다.

## 번역 및 검증 범위

- 시나리오 스크립트: 29개
- 시나리오 레코드: 18,184개
- 시스템 UI 레코드: 732개
- 최종 마스터 레코드: 18,916개
- 최종 전역 문자열 키: 797개
- 보호 토큰, 숫자, 로마 숫자, 루비 태그, Ren'Py 태그·보간, 인용부호 검사
- 한국어 글리프 커버리지 검사
- 격리 복사본에서 무음 컴파일
- 설치·복원·중단 복구 fixture 및 Windows Defender 검사
- 사용자 화면 검수 반영: 환경 설정 버튼을 `페이지 초기화`로 조정

## 저장소 구조

| 경로 | 내용 |
|---|---|
| `catalog/` | 일본어 권위 카탈로그와 구조 메타데이터 |
| `translations/` | 일본어 원문 기반 초벌·정렬 번역 |
| `work/final_qa/output/masters/` | QA 입력 마스터 |
| `work/final_qa/reviews/` | 최종 교정 매니페스트와 교정 레코드 |
| `work/final_qa/final_text_build_ui_feedback_v2/` | 사용자 UI 피드백까지 반영한 최종 텍스트 빌드 |
| `work/release_pipeline/` | 결정론적 패키지 빌더·설치/복원 테스트 |
| `release/evidence/` | v2 컴파일·패키지·Defender 검증 증거 |
| `release/` | 배포용 ZIP과 SHA-256 |

## 재현 관련 안내

텍스트 최종 적용의 중심 진입점은 다음과 같습니다.

```powershell
python .\work\final_qa\run_final_apply.py `
  --manifest .\work\final_qa\reviews\global_correction_manifest.json `
  --output-root .\work\final_qa\final_text_build_ui_feedback_v2
```

릴리스 컴파일에는 사용자가 합법적으로 보유한 지원 버전의 게임 설치본이 필요합니다. 엔진과 원본 게임 데이터는 저장소에 포함하지 않습니다.

## 권리 고지

Fatal Twelve와 원본 자산의 권리는 각 권리자에게 있습니다. 이 저장소는 원본 게임을 대체하지 않으며, 플레이하려면 정품 게임이 필요합니다. 별도 라이선스가 명시되지 않은 번역·도구·데이터의 이용 허가를 추정하지 마십시오.

</details>
