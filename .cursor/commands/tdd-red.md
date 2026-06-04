# TDD RED — 실패 테스트 먼저

MagicSquare_1004 Dual-Track TDD **RED 단계만**.  
`.cursorrules`, `.cursor/skills/magic-square-tdd/SKILL.md`, D-* ID: `reference.md` 참조.

---

## 필수 선언

**응답 첫 줄 (고정 형식):**

```
Phase: red | Layer: entity|control|boundary | Track: Logic|UI
```

- **Logic Track** → Layer `entity` 또는 `control`, 파일 `tests/<layer>/test_d_*`, ID **D-***
- **UI Track** → Layer `boundary`, 파일 `tests/boundary/test_u_*`, ID **U-***
- 한 턴에 **테스트 1개**만 추가

---

## 절차

1. **ID 확인** — `reference.md`(D-*) 또는 U-* 목록에서 미구현 ID 1개 선택. docstring에 `D-001 / TC-1` 형식 기록.
2. **AAA 테스트 작성** — Arrange(격자·입력) → Act(호출) → Assert(기대 결과). `@pytest.mark.entity|control|boundary` 부여.
3. **파일 위치** — Logic: `tests/entity/test_d_*.py` 또는 `tests/control/test_d_*.py` / UI: `tests/boundary/test_u_*.py`
4. **pytest 실행** — 아래 예시로 **FAIL** 확인 (의도한 이유·메시지).
5. **RED 종료** — 올바른 이유로 fail이면 종료. **GREEN·REFACTOR는 이 Command 범위 밖.**

---

## pytest 예시 (bash)

프로젝트 루트에서:

```bash
# 단일 테스트 (RED 확인)
pytest tests/control/test_d_validate_diagonal_fail.py::test_d_001_row_col_ok_diag_fail -v

# Layer marker
pytest -m control tests/control/test_d_validate_diagonal_fail.py -v

# Logic Track 디렉터리
pytest tests/entity tests/control -k "d_001" -v

# UI Track
pytest tests/boundary/test_u_error_e001.py::test_u_001_invalid_grid_size -v
```

**RED 통과 기준:** `FAILED` 1건, `skip`/`xfail` 0, **의도한 assertion/error**와 일치.

---

## 보고

RED 턴 종료 시 **한국어**로 아래만 보고:

| 항목 | 내용 |
|------|------|
| **선언** | `Phase: red \| Layer: ... \| Track: ...` |
| **테스트 ID** | D-* 또는 U-* (+ PRD TC 매핑) |
| **FAIL 요약** | pytest 출력 1~3줄 (assert 메시지·ImportError 등) |
| **변경 파일** | **`tests/`만** — 추가·수정한 경로 목록 |

---

## 금지

- **`src/` 수정** (prod 코드·stub·`__init__.py` export 추가 포함)
- **Logic Track**에서 `@patch`, `Mock`, `MagicMock` 등 **Domain Mock**
- **assert 완화** (`==` → `in`, tolerance 추가, 조건 삭제)
- **`pytest.skip`**, **`@pytest.mark.xfail`**, 실패 테스트 **삭제**
- RED 전 **`src/`에 맞춘 테스트 후행 작성** (테스트 먼저)
- GREEN·REFACTOR 코드·다음 Phase 선행

---

*다음 단계: `tdd-green` Command (별도).*
