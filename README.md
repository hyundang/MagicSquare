# MagicSquare_1004

4×4 **부분 마방진** 과제를 ECB(Entity-Control-Boundary) 패턴으로 설계·구현하는 학습 프로젝트입니다.

- **격자:** 4×4  
- **빈칸:** 2개 (`0`)  
- **숫자:** 1~16 (중복 없음)  
- **목표 합:** **34** (행·열·대각선 각각)  
- **검증 대상:** **10선** — 4행 + 4열 + ↘ 대각선 + ↙ 대각선

---

## 왜 이 프로젝트인가

Mom Test로 정리한 **진짜 문제**는 “숫자를 못 찾는 것”이 아닙니다.

> 부분 마방진을 채울 때 **행·열만 맞추고 10선(특히 대각선) 검증을 빼먹어** 완료로 판단한 뒤, **재작업·감점** 등 추가 비용이 발생한다.

Session 3(v0.1)은 이 문제를 막기 위해 **제출·완료 전 10선 검증(Validator)** 에 집중합니다.

상세 배경: [Problem Definition Report](Report/01.MagicSquare_ProblemDefinition_Report.md)

---

## 예시 퍼즐

```
16   3   2  13
 5  10  11   ?
 9   6   ?  12
 4  15  14   1
```

빈칸 2개를 채워 **10선** 모두 합이 34가 되도록 완성합니다.

---

## Session 3 범위 (v0.1)

| 포함 | 제외 (후속 세션) |
|------|------------------|
| **Rule** — 10선=34, 빈칸·중복 검사 | 마방진 Solver / 자동 채우기 |
| **Command** — `validate`, `validate-diag`, `report` | GridUI, InputHandler, ResultDisplay |
| **(Skill)** — `check-magic-square`, `explain-failure` | 자동 채점·LMS 제출 연동 |
| **Test Loop** — TC-1~4 | ECB 전체 일괄 구현 |

### Commands (예정)

| Command | 설명 |
|---------|------|
| `validate <grid>` | 10선 전체 검증 → PASS / FAIL + 실패 목록 |
| `validate-diag <grid>` | ↘·↙ 대각선만 검증 |
| `report <grid>` | 10선 각각 합 + OK/FAIL 요약 |

### 성공 기준

1. **SC-1** — 한 번의 검증으로 **10선 전부** 확인 (행·열만으로 “완료” 불가)
2. **SC-2** — 대각선 FAIL 시 **어느 대각선·합**인지 출력 (예: `↘ diagonal sum 30`)
3. **SC-3** — FAIL 상태에서 “완료”로 진행하지 않음

### 테스트 케이스

| Case | 조건 | 기대 결과 |
|------|------|-----------|
| TC-1 | 행·열 34, **↘ = 30** | FAIL, ↘ 보고 |
| TC-2 | 10선 모두 34, 빈칸·중복 없음 | PASS |
| TC-3 | 빈칸(0) 1개 이상 | FAIL (미완료) |
| TC-4 | 1~16 중복 | FAIL |

---

## 아키텍처 (ECB — 계획)

| 역할 | 클래스 | Session 3 |
|------|--------|-----------|
| Entity | `MagicSquare`, `Cell`, `SolveResult` | — |
| Control | **`SquareValidator`** | **구현 대상** |
| Control | `MissingFinder`, `Solver` | — |
| Boundary | `GridUI`, `InputHandler`, `ResultDisplay` | — |

---

## 프로젝트 구조

```
MagicSquare/
├── README.md
├── docs/
│   ├── PRD.md                          # 제품 요구사항 (v0.1)
│   └── RED-TODO.md                     # RED 단계 Todo (Dual-Track)
├── src/
│   ├── entity/
│   ├── control/
│   └── boundary/
├── tests/
│   ├── entity/
│   ├── control/
│   └── boundary/
├── Report/
│   ├── 01.MagicSquare_ProblemDefinition_Report.md
│   └── 01. MagicSquare_1004 Mom Test 보고서.md
└── Prompting/
    ├── 01. MagicSquare_1004 Export Transcript.md
    └── 02. MagicSquare_1004_mom_test_interview.md
```

---

## RED 단계 체크리스트

> 상세: [docs/RED-TODO.md](docs/RED-TODO.md) · **종료 조건:** 각 항목이 의도한 이유로 pytest **FAIL** (이후 GREEN에서 pass)

**진행 규칙:** RED 턴당 테스트 1개 · `tests/`만 수정 · `src/` 수정 금지 · skip/xfail 금지

### Boundary Track (`tests/boundary/test_u_*`)

**입력 검증 (U-IN-*)**

- [ ] **U-IN-01** — `grid=None` → `E003 INVALID_NULL`
- [ ] **U-IN-02** — `grid=3×4` → `E001 INVALID_SIZE`
- [ ] **U-IN-03** — 빈칸 0개 → `E002 INVALID_BLANKS`

**출력·흐름 (U-OUT-* · U-FLOW-*)**

- [ ] **U-OUT-01** — 유효 입력 G1 → `len(result)==6`
- [ ] **U-FLOW-02** — `grid=None` → `execute()` 0회 호출

### Logic Track (`tests/entity|control/test_d_*`)

**entity**

- [ ] **D-005** — 4×4 격자 → 빈칸(0) 정확히 2개
- [ ] **D-006** — `MagicConstant` → `MAGIC_SUM == 34`
- [ ] **D-LOC-01-1** — G1 → `blank_coords == [(1,3),(2,2)]`
- [ ] **D-LOC-01-2** — G2 → `blank_coords == [(0,0),(0,1)]`
- [ ] **D-LOC-01-3** — G3 → `blank_coords == []`

**control — Validator (PRD TC-1~4)**

- [ ] **D-001 / TC-1** — 행·열 34, ↘=30 → FAIL + ↘ 보고
- [ ] **D-002 / TC-2** — 10선 34, 빈칸·중복 없음 → PASS
- [ ] **D-003 / TC-3** — 빈칸(0) 1개 이상 → FAIL (미완료)
- [ ] **D-004 / TC-4** — 1~16 중복 → FAIL

---

## 시작하기

1. [docs/PRD.md](docs/PRD.md)에서 Domain Rules·Functional Requirements 확인
2. [docs/RED-TODO.md](docs/RED-TODO.md) 체크리스트 기준으로 RED → GREEN → REFACTOR 진행
3. RED: 실패 테스트 작성 (`pytest tests/<layer>/ -v`) → GREEN: 최소 구현 → REFACTOR: 구조 개선

---

## 문서

| 문서 | 설명 |
|------|------|
| [docs/PRD.md](docs/PRD.md) | PRD v0.1 — Validator 범위, FR, 테스트 요구사항 |
| [docs/RED-TODO.md](docs/RED-TODO.md) | RED 단계 Dual-Track Todo (Boundary U-* · Logic D-*) |
| [Report/01.MagicSquare_ProblemDefinition_Report.md](Report/01.MagicSquare_ProblemDefinition_Report.md) | Mom Test + 문제 정의 통합 보고서 |

---

## 8계층 로드맵

| Layer | v0.1 (Session 3) | Later |
|-------|------------------|-------|
| Rule | ✅ | — |
| Command | ✅ | — |
| (Skill) | ✅ | — |
| Test Loop | ✅ | — |
| Hook | — | ✅ |
| Agent | — | ✅ |
| UI | — | ✅ |
| Deploy | — | ✅ |

---

## 라이선스

학습용 프로젝트 — 과정/기관 정책에 따릅니다.
