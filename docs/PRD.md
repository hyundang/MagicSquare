# MagicSquare_1004 — Product Requirements Document (PRD)

**Version:** 0.1 (Draft)  
**Date:** 2026-06-04  
**Status:** Session 3 — Validator scope  
**Source:** [Problem Definition Report](../Report/01.MagicSquare_ProblemDefinition_Report.md)

---

## 1. Overview

MagicSquare_1004는 4×4 부분 마방진(빈칸 2개, 1~16, 합 34) 과제를 ECB 패턴으로 설계·구현하는 학습 프로젝트이다.

본 PRD v0.1은 Mom Test로 확정한 **진짜 문제**를 해결하기 위해, **Session 3**에서 구현할 **검증(Validator)** 범위만 정의한다.

---

## 2. Problem Statement

### 2.1 진짜 문제

부분 마방진을 채울 때 **행·열만 맞추고 10선(특히 대각선) 검증을 빼먹어** 완료로 판단한 뒤, **재작업·감점** 등 추가 비용이 발생한다.

### 2.2 표면 문제 (Non-Goals for v0.1)

| Non-Goal | 이유 |
|----------|------|
| 마방진 Solver / 자동 채우기 | 진짜 문제는 "못 푸는 것"이 아님 |
| GridUI, InputHandler, ResultDisplay | Boundary — 후속 세션 |
| 자동 채점·LMS 제출 연동 | 제출 파이프라인이 아니라 **제출 전 판정**이 핵심 |
| ECB 전체 일괄 구현 | Session 3는 Rule·Command·(Skill)·Test Loop만 |

---

## 3. Target User

**Primary persona:** 프로그래밍 수업에서 4×4 부분 마방진 과제를 받은 학생

- 손으로 풀이 후 코드로 출력해 확인
- 마감 압박 하 행·열만 검증하고 제출하는 경향
- 대각선 누락을 **제출 후** 알게 되어 재작업·감점 경험 (Mom Test 시뮬레이션)

---

## 4. Product Goal

**한 문장:** 부분 마방진을 "완료"로 말하기 전에, **10선**(4행·4열·↘·↙) 합 34를 빠짐없이 확인할 수 있게 한다.

---

## 5. Domain Rules

| Rule ID | Rule |
|---------|------|
| DR-1 | 격자 크기: 4×4 |
| DR-2 | 셀 값: `0` (빈칸) 또는 `1..16` |
| DR-3 | 완료 시 1~16 **중복 없음** |
| DR-4 | 완료 시 **빈칸(0) 없음** |
| DR-5 | **10선** 각각의 합 = **34** |
| DR-6 | 10선 = 4행 + 4열 + ↘ 대각선 + ↙ 대각선 |

---

## 6. Functional Requirements — Session 3 (Validator)

### 6.1 Core Validation

| ID | Requirement | Priority |
|----|-------------|----------|
| FR-V01 | 4×4 격자 입력을 받아 **10선** 각각의 합을 계산한다 | P0 |
| FR-V02 | 각 선의 합이 34인지 판정한다 | P0 |
| FR-V03 | **전체 통과/미통과**를 반환한다 | P0 |
| FR-V04 | 미통과 시 **실패한 선**을 식별한다 (예: `↘ diagonal, sum=30`) | P0 |
| FR-V05 | 빈칸(0)이 남아 있으면 **미완료**로 판정한다 | P0 |
| FR-V06 | 1~16 중복이 있으면 **미통과**로 판정한다 | P1 |

### 6.2 Commands (CLI or API equivalent)

| Command | Description | Output |
|---------|-------------|--------|
| `validate <grid>` | 10선 전체 검증 | PASS / FAIL + failure list |
| `validate-diag <grid>` | ↘·↙ 대각선만 검증 | per-diagonal sum, OK/FAIL |
| `report <grid>` | 10선 각각 합 + OK/FAIL 요약 | structured report |

### 6.3 Skills (Optional)

| Skill | Input | Output |
|-------|-------|--------|
| `check-magic-square` | 4×4 grid | 10-line report, pass/fail |
| `explain-failure` | failed grid | human-readable line, e.g. "↘ diagonal sum 30 (expected 34)" |

---

## 7. Success Criteria

| ID | Criterion | Mom Test Evidence |
|----|-----------|-------------------|
| SC-1 | 검증 한 번으로 **10선 전부** 확인; 행·열만으로 "완료" 불가 | "네 행… 네 열도 34라서 '끝'" |
| SC-2 | 대각선 FAIL 시 **어느 대각선·합**인지 출력 | "↘ 대각선 합이 30" |
| SC-3 | FAIL 상태에서 "완료"로 진행하지 않음 (재제출·25분·감점 전 차단) | "25분 들여서 재제출" |

---

## 8. Test Requirements (Test Loop)

### 8.1 Fixed Test Cases

| Case | Grid condition | Expected |
|------|----------------|----------|
| TC-1 | 행·열 34, **↘ = 30** (시뮬레이션 재현) | FAIL, ↘ reported |
| TC-2 | 10선 모두 34, 빈칸 없음, 중복 없음 | PASS |
| TC-3 | 빈칸(0) 1개 이상 | FAIL (incomplete) |
| TC-4 | 1~16 중복 | FAIL |

### 8.2 Test Loop Process

1. **Red:** TC-1 — 행·열만 OK, ↘ FAIL
2. **Green:** Validator가 10선 검사 + 실패 줄 식별
3. **Refactor:** 행/열/대각선 검사 공통화, Rule ↔ 테스트 1:1 유지

---

## 9. Architecture Notes (ECB — Future)

| Layer | Class (planned) | Session 3 |
|-------|-----------------|-----------|
| Entity | `MagicSquare`, `Cell`, `SolveResult` | Out of scope |
| Control | `SquareValidator` | **In scope** |
| Control | `MissingFinder`, `Solver` | Out of scope |
| Boundary | `GridUI`, `InputHandler`, `ResultDisplay` | Out of scope |

---

## 10. 8-Layer Scope Matrix

| Layer | v0.1 (Session 3) | Later |
|-------|------------------|-------|
| Rule | ✅ 10선, 34, 빈칸, 중복 | — |
| Command | ✅ validate, report | — |
| (Skill) | ✅ check, explain-failure | — |
| Test Loop | ✅ TC-1..4 | — |
| Hook | — | ✅ |
| Agent | — | ✅ |
| UI | — | ✅ |
| Deploy | — | ✅ |

---

## 11. Example Puzzle (Reference)

```
16   3   2  13
 5  10  11   ?
 9   6   ?  12
 4  15  14   1
```

- 빈칸: 2개 (`?`)
- 목표: 10선 각각 합 34

---

## 12. Open Questions

1. 실제 Mom Test Q2 미응답: 대각선 누락을 **언제** 알았는지 — TC 설계·UX copy에 반영
2. 10선 추궁 미완: 증거 3줄에 `10선`·`빈칸 2개` 명시 보완
3. 구현 언어·패키지 구조 — 프로젝트 README 확정 후 PRD v0.2 반영

---

## 13. Revision History

| Version | Date | Change |
|---------|------|--------|
| 0.1 | 2026-06-04 | Initial draft from Mom Test + Session 3 workbook |
