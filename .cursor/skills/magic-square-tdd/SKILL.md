---
name: magic-square-tdd
description: MagicSquare_1004 Dual-Track TDD·ECB 개발 시 Agent가 따를 절차
---

# MagicSquare_1004 — Dual-Track TDD Skill

`.cursorrules`, `docs/PRD.md`, `Report/01`, `Report/02`와 함께 사용한다.  
D-* 테스트 ID 상세: [reference.md](reference.md)

---

## 1. 언제 이 Skill을 켜는가

다음 **하나라도** 해당하면 본 Skill을 적용한다.

- `src/entity`, `src/control`, `src/boundary` 또는 `tests/**` 코드·테스트 작성·수정
- MagicSquare Validator / Solver / 입출력·E001~E007 관련 작업
- 사용자가 **TDD**, **RED/GREEN**, **Dual-Track**, **ECB**, **Logic/UI Track**을 언급
- PRD TC-1~4, 10선 검증, `int[6]` 출력 구현

**켜지 않는 경우:** Report·PRD·README 문서만 수정, git push, Harness 골격만 확인.

---

## 2. 시작 선언 (매 턴)

```
[Phase: RED|GREEN|REFACTOR] [Layer: entity|control|boundary] [Track: Logic|UI]
```

- **한 번에 한 Layer · 한 Track**만 진행
- **한국어**로 보고
- **git commit은 사용자 요청 시만**

---

## 3. Logic Track vs UI Track

| | **Logic Track** | **UI Track** |
|---|-----------------|--------------|
| **Layer** | entity, control | boundary |
| **테스트 ID** | D-* | U-* |
| **파일명** | `test_d_*` | `test_u_*` |
| **디렉터리** | `tests/entity`, `tests/control` | `tests/boundary` |
| **pytest marker** | `@pytest.mark.entity` / `@pytest.mark.control` | `@pytest.mark.boundary` |
| **Mock** | **Domain Mock 금지** — real entity/control | **Mock 허용** — control/entity fake·stub |
| **검증 초점** | 10선·MagicConstant·도메인 규칙 | E001~E007 포맷·`int[6]`·1-index 입출력 |
| **SSOT** | `MagicConstant`, entity 도메인 | Report/02 오류表, boundary 계약 |

---

## 4. ECB · Mock · E001~E007

### 4.1 ECB import (허용 / 금지)

| Layer | 허용 import | 금지 |
|-------|-------------|------|
| **entity** | 표준 라이브러리, 동일 package entity 모듈 | **모든 상위 레이어** (`control`, `boundary`) |
| **control** | `entity` | `boundary`, entity 우회 없이 UI 포맷 |
| **boundary** | `control` | **`entity` 직접 import·호출** |

의존 방향: **boundary → control → entity** (단방향)

### 4.2 Mock (허용 / 금지)

| | 허용 | 금지 |
|---|------|------|
| **Logic** | 없음 (real 객체만) | `@patch`, `Mock`, `MagicMock`으로 entity/control domain 교체 |
| **UI** | boundary 테스트에서 control/entity stub | E코드 문자열·`int[6]` 포맷을 mock으로 대체하지 않고 **boundary 규격으로 assert** |

### 4.3 E001~E007 (허용 / 금지)

| Layer | 역할 | 금지 |
|-------|------|------|
| **entity** | 도메인 데이터·규칙·(필요 시) domain exception | **E001~E005** 및 **모든 E코드** 처리·발행·문자열 변환 |
| **control** | 오케스트레이션·검증·Solver; domain 결과 반환 | E001~E007 **발행·CLI/HTTP 오류 포맷** |
| **boundary** | 입출력·**E001~E007 정의·발행**·`int[6]` | domain 로직 직접 구현 |

- E001~E007 SSOT: **Report/02** (코드表·입력 스키마)
- 상수 SSOT: **`MagicConstant`** — `34`, `16` 리터럴 산재 금지

---

## 5. RED — 6단계

1. **범위 고정** — Layer·Track·D-* 또는 U-* ID 선택 (reference.md 참조)
2. **실패 테스트 1개** — `test_d_*` 또는 `test_u_*`에 **단일** 시나리오 추가
3. **의도 명시** — docstring에 ID·PRD TC 매핑 (예: `D-001 / TC-1`)
4. **실행** — Test Loop pytest (§8) → **fail 확인** (의도한 이유·메시지)
5. **금지 확인** — skip·xfail·assert 완화·테스트 삭제 없음
6. **보고** — 실패 출력 인용, prod 코드 **아직 미작성** 또는 최소 stub만

**RED 종료 조건:** 테스트가 **올바른 이유로** fail.

---

## 6. GREEN — 6단계

1. **최소 구현** — 현재 fail을 통과시키는 **가장 작은** prod 코드만 추가
2. **레이어 준수** — ECB import·E코드·MagicConstant 규칙 위반 없음
3. **실행** — 해당 Track/Layer pytest → **해당 테스트 pass**
4. **회귀** — 같은 Track 내 기존 테스트 pass 확인
5. **금지 확인** — skip·xfail·assert 완화·테스트 삭제로 GREEN 만들지 않음
6. **보고** — pass 출력, 변경 파일·Layer 명시

**GREEN 종료 조건:** 대상 테스트 + 동 Track 기존 테스트 **green**.

---

## 7. REFACTOR — 5단계

1. **전제** — GREEN 상태에서만 시작
2. **범위** — 동작 변경 없이 구조·중복·네이밍만 개선 (10선 검사 공통화 등)
3. **실행** — Test Loop → **동 Track 전체 green**
4. **Review Loop** — 세션 마일스톤 시 전체 `pytest` green (§8)
5. **보고** — 리팩터 내용·테스트 결과

**REFACTOR 종료 조건:** Test Loop + (해당 시) Review Loop **green**.

---

## 8. Test Loop · Review Loop (pytest)

프로젝트 루트에서 실행. 설정: `pyproject.toml` (`testpaths=tests`, `pythonpath=src`).

### Test Loop (개발 중 — 자주)

| 시점 | 명령 | 목적 |
|------|------|------|
| RED 직후 | `pytest tests/<layer>/test_d_*.py -v` 또는 `-k <test_name>` | 의도한 fail |
| GREEN 직후 | 위와 동일 + 같은 Track 디렉터리 | 대상 pass |
| Layer 전체 확인 | `pytest -m entity -v` / `-m control` / `-m boundary` | Track 회귀 |
| Logic Track | `pytest tests/entity tests/control -v` | Domain Mock 없는 전체 Logic |
| UI Track | `pytest tests/boundary -v` | boundary 계약 |

### Review Loop (마일스톤 — 세션·PR 전)

| 시점 | 명령 | 통과 기준 |
|------|------|-----------|
| Layer 완료 선언 | `pytest -m <layer> -v` | 0 fail, skip·xfail 0 |
| Logic 완료 | `pytest tests/entity tests/control -v` | D-* 전부 pass |
| UI 완료 | `pytest tests/boundary -v` | U-* 전부 pass |
| **세션/PR 종료** | **`pytest -v`** | **전체 green**, collected ≥ 1 |

**주의:** `collected 0 items`(exit 5)는 Review Loop **실패**로 간주 — 테스트 누락.

### Golden Master / snapshot

- snapshot·Golden Master **재생성은 사용자 명시 승인 없이 금지**
- 승인 후에도 REFACTOR 규칙·Review Loop green 유지

---

## 9. 완료 보고 항목

작업 턴 종료 시 아래를 포함한다.

1. **선언** — `[Phase] [Layer] [Track]`
2. **테스트 ID** — D-* / U-* 및 PRD TC 매핑
3. **pytest 결과** — 실행 명령 + pass/fail/skip 수
4. **변경 파일** — `src/` · `tests/` 목록
5. **규칙 준수** — ECB import, Mock, E코드, MagicConstant 위반 여부
6. **다음 Phase** — RED / GREEN / REFACTOR 중 무엇을 할지 1줄

---

## 10. 금지 요약 (Skill 전역)

- assert 완화 · `pytest.skip` · `xfail` · 실패 테스트 삭제로 GREEN
- Logic Track Domain Mock
- entity → control/boundary import · boundary → entity 직접 호출
- entity의 E001~E005 (및 E코드) 처리
- `34` / `16` 리터럴 (MagicConstant 미경유)
- GREEN 전 다음 RED · REFACTOR 전 Test Loop 미통과
- 사용자 요청 없는 git commit · snapshot 무단 갱신
