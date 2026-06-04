# MagicSquare_1004 — RED 단계 Todo List

**Phase:** RED  
**Dual-Track:** Boundary (UI · U-*) / Logic (D-*)  
**종료 조건:** 각 항목이 **의도한 이유로** pytest FAIL → 이후 GREEN에서 pass

참조: [PRD.md](PRD.md), `.cursor/skills/magic-square-tdd/reference.md`, `.cursorrules`

---

## Boundary Track (UI · Layer: `boundary`)

**디렉터리:** `tests/boundary/test_u_*`  
**marker:** `@pytest.mark.boundary`  
**규칙:** E001~E007 boundary 발행 · control/entity Mock 허용

### 입력 검증 (U-IN-*)

| Test ID | Given | Then (기대값) | Expected RED Failure | Todo |
|---------|-------|---------------|----------------------|------|
| U-IN-01 | `grid=None` | `E003 INVALID_NULL` | `ModuleNotFoundError` | - [ ] |
| U-IN-02 | `grid=3×4` | `E001 INVALID_SIZE` | `AssertionError` | - [ ] |
| U-IN-03 | 빈칸 0개 | `E002 INVALID_BLANKS` | `AssertionError` | - [ ] |

- [ ] **U-IN-01** — `grid=None` → `E003 INVALID_NULL` (RED: `ModuleNotFoundError`)
- [ ] **U-IN-02** — `grid=3×4` → `E001 INVALID_SIZE` (RED: `AssertionError`)
- [ ] **U-IN-03** — 빈칸 0개 → `E002 INVALID_BLANKS` (RED: `AssertionError`)

### 출력·흐름 (U-OUT-* · U-FLOW-*)

| Test ID | Given | Then (기대값) | Expected RED Failure | Todo |
|---------|-------|---------------|----------------------|------|
| U-OUT-01 | 유효 입력 G1 | `len(result)==6` | `pytest.fail() RED` | - [ ] |
| U-FLOW-02 | `grid=None` | `execute()` 0회 호출 | `pytest.fail() RED` | - [ ] |

- [ ] **U-OUT-01** — 유효 입력 G1 → `len(result)==6` (RED: `pytest.fail() RED`)
- [ ] **U-FLOW-02** — `grid=None` → `execute()` 0회 호출 (RED: `pytest.fail() RED`)

---

## Logic Track (Logic · Layer: `entity` / `control`)

**디렉터리:** `tests/entity/test_d_*`, `tests/control/test_d_*`  
**marker:** `@pytest.mark.entity` / `@pytest.mark.control`  
**규칙:** Domain Mock 금지 · entity E001~E005 발행 금지

### entity — D-005 · D-006 · D-LOC-01

| Test ID | Given | Then (기대값) | Expected RED Failure | Todo |
|---------|-------|---------------|----------------------|------|
| D-005 | 4×4 격자 | 빈칸(0) **정확히 2개** | `ImportError` / `AssertionError` | - [ ] |
| D-006 | `MagicConstant` 참조 | `MAGIC_SUM == 34` | `ImportError` / `AttributeError` | - [ ] |
| D-LOC-01-1 | G1 (PRD §11) | `blank_coords == [(1,3),(2,2)]` | `ImportError` / `AttributeError` | - [ ] |
| D-LOC-01-2 | G2 (同 행 빈칸×2) | `blank_coords == [(0,0),(0,1)]` | `ImportError` / `AttributeError` | - [ ] |
| D-LOC-01-3 | G3 (빈칸 없음) | `blank_coords == []` | `ImportError` / `AttributeError` | - [ ] |

- [ ] **D-005** — 4×4 격자 → 빈칸(0) 정확히 2개 (RED: `ImportError` / `AssertionError`)
- [ ] **D-006** — `MagicConstant` → `MAGIC_SUM == 34` (RED: `ImportError` / `AttributeError`)
- [ ] **D-LOC-01-1** — G1 → `blank_coords == [(1,3),(2,2)]` (RED: `ImportError` / `AttributeError`)
- [ ] **D-LOC-01-2** — G2 → `blank_coords == [(0,0),(0,1)]` (RED: `ImportError` / `AttributeError`)
- [ ] **D-LOC-01-3** — G3 → `blank_coords == []` (RED: `ImportError` / `AttributeError`)

### control — Validator (D-001~D-004 · PRD TC-1~4)

| Test ID | Given | Then (기대값) | Expected RED Failure | Todo |
|---------|-------|---------------|----------------------|------|
| D-001 | TC-1 (행·열 34, ↘=30) | FAIL + ↘ diagonal 보고 | `ModuleNotFoundError` / `AssertionError` | - [ ] |
| D-002 | TC-2 (10선 34, 빈칸·중복 없음) | PASS | `ModuleNotFoundError` / `AssertionError` | - [ ] |
| D-003 | TC-3 (빈칸 0 ≥ 1개) | FAIL (미완료) | `ModuleNotFoundError` / `AssertionError` | - [ ] |
| D-004 | TC-4 (1~16 중복) | FAIL | `ModuleNotFoundError` / `AssertionError` | - [ ] |

- [ ] **D-001 / TC-1** — 행·열 34, ↘=30 → FAIL + ↘ 보고 (RED: `ModuleNotFoundError` / `AssertionError`)
- [ ] **D-002 / TC-2** — 10선 34, 빈칸·중복 없음 → PASS (RED: `ModuleNotFoundError` / `AssertionError`)
- [ ] **D-003 / TC-3** — 빈칸(0) 1개 이상 → FAIL 미완료 (RED: `ModuleNotFoundError` / `AssertionError`)
- [ ] **D-004 / TC-4** — 1~16 중복 → FAIL (RED: `ModuleNotFoundError` / `AssertionError`)

---

## Track 요약

| 구분 | Test ID | Layer | 테스트 경로 | RED 검증 초점 |
|------|---------|-------|-------------|---------------|
| Boundary | `U-*` | boundary | `tests/boundary/` | E코드 · `int[6]` · control 호출 흐름 |
| Logic | `D-*` | entity, control | `tests/entity/`, `tests/control/` | 10선 · MagicConstant · 도메인 규칙 |

---

## 진행 메모

- RED 턴당 **테스트 1개**만 추가 (`tdd-red` Command)
- RED 중 **`src/` 수정 금지** — `tests/`만
- GREEN 완료 후 해당 항목 `- [x]`로 체크
- Review Loop: `pytest -v` 전체 green (세션/PR 종료 시)
