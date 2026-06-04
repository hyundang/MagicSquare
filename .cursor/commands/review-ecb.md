# Review ECB — 아키텍처·계약 리뷰 (읽기 전용)

MagicSquare_1004 **ECB·도메인 계약** 위반만 검사한다.  
`.cursorrules`, `docs/PRD.md`, `Report/02` (E001~E007) 참조.

---

## 필수 선언

**응답 첫 줄 (고정 형식):**

```
Phase: review | Scope: ecb-contract | Mode: read-only
```

---

## 절대 금지 (이 Command)

- **`src/`**, **`tests/`** 및 기타 파일 **수정·생성·삭제**
- 위반 **자동 수정**, 리팩터 제안을 코드 diff로 출력
- pytest 실행은 **선택** — 본 Command는 **정적 ECB·계약 리뷰**가 주 목적

---

## 리뷰 절차

1. **범위 확인** — 사용자가 지정한 경로·PR diff·또는 `src/`, `tests/` 전체
2. **5항목 체크** — 아래 체크리스트 표 기준으로 파일·라인 단위 스캔
3. **위반 표 작성** — 위반 0건이면 "위반 없음" 1행, 있으면 항목별 표
4. **요약** — P0/P1 위반 건수, 수정은 **사용자·별도 Command**에 위임

---

## 체크리스트 (헌법)

| # | 항목 | Pass 기준 |
|---|------|-----------|
| C1 | **import 방향** | `boundary → control → entity` 단방향. `entity`는 상위 import 없음. `boundary`는 `entity` 직접 import·호출 없음. `control`은 `boundary` import 없음 |
| C2 | **entity E001~E005** | `entity`에 E001~E005 문자열·enum·발행·변환·HTTP/CLI 오류 포맷 없음 (도메인 예외만 허용) |
| C3 | **int[6] 1-index** | boundary 정상 출력 `[r1,c1,n1,r2,c2,n2]`, 좌표 **1-index** (0-index 금지). 길이 6, 타입 int |
| C4 | **MagicConstant SSOT** | `34`, `16`(및 PRD 마방진 상수) **리터럴 산재 없음** — `MagicConstant` 경유 |
| C5 | **Logic Track Domain Mock** | `tests/entity`, `tests/control`, `test_d_*`에 `@patch`/`Mock`/`MagicMock`으로 entity·control **domain 교체 없음** |

---

## 위반 보고 표 (템플릿)

**위반 없음:**

| 체크 | 결과 | 파일:라인 | 내용 |
|------|------|-----------|------|
| C1~C5 | ✅ Pass | — | ECB·계약 위반 없음 |

**위반 있음 (예시 형식):**

| 체크 | 심각도 | 파일:라인 | 위반 내용 | 계약 |
|------|--------|-----------|-----------|------|
| C1 | P0 | `src/entity/foo.py:3` | `from control import ...` | entity → 상위 import 금지 |
| C2 | P0 | `src/entity/bar.py:42` | `"E003"` 반환 | entity E001~E005 처리 금지 |
| C3 | P1 | `src/boundary/out.py:10` | `row=0, col=0` | 좌표 1-index |
| C4 | P1 | `src/control/val.py:8` | literal `34` | MagicConstant SSOT |
| C5 | P0 | `tests/control/test_d_x.py:5` | `@patch("entity.Cell")` | Logic Domain Mock 금지 |

- **P0:** 아키텍ture 붕괴·헌법 직접 위반 (merge 전 필수 수정)
- **P1:** 계약·SSOT 위반 (수정 권장)

---

## 스캔 힌트 (Agent용)

```bash
# import 방향 (수동 해석)
rg "^from (boundary|control|entity)" src/
rg "^import (boundary|control|entity)" src/

# E001~E005 in entity
rg "E00[1-5]" src/entity/

# MagicConstant 우회
rg "\b34\b|\b16\b" src/ tests/ --glob "!**/magic_constant*"

# Logic Mock
rg "@patch|Mock|MagicMock" tests/entity tests/control
```

*(위 명령은 **읽기**만 — 결과를 표에 반영)*

---

## 보고 (한국어)

| 항목 | 내용 |
|------|------|
| **선언** | `Phase: review \| Scope: ecb-contract \| Mode: read-only` |
| **검사 범위** | 파일·디렉터리 목록 |
| **위반 표** | C1~C5 — 위 템플릿 |
| **요약** | P0 n건, P1 n건, Pass 항목 |
| **다음 액션** | 수정은 `tdd-red` / `tdd-green` 등 **별도 요청** (본 Command는 수정 안 함) |

---

## 금지

- 코드·테스트 **수정**
- 위반을 **무시하고 LGTM**
- Review Loop 대체 **`pytest`만 실행하고 ECB 미검사**
