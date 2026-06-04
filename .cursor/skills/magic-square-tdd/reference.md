# D-* Logic Track 테스트 ID

Logic Track 전용. UI는 `U-*` (별도 정의).  
파일: `tests/entity/test_d_*`, `tests/control/test_d_*`

| ID | PRD | Layer | 시나리오 |
|----|-----|-------|----------|
| D-001 | TC-1 | control | 행·열 34, ↘=30 → FAIL, ↘ 보고 |
| D-002 | TC-2 | control | 10선 34, 빈칸·중복 없음 → PASS |
| D-003 | TC-3 | control | 빈칸(0) 1개 이상 → FAIL (미완료) |
| D-004 | TC-4 | control | 1~16 중복 → FAIL |
| D-005 | — | entity | 4×4 격자, 빈칸 **정확히 2개** 불변 |
| D-006 | — | entity | `MagicConstant.MAGIC_SUM` (=34) SSOT 참조 |

*U-* ID는 boundary Track 시작 시 `reference.md`에 추가.*
