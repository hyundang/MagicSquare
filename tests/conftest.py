import pytest

# G1 — PRD §11 예시 퍼즐 (0이 2개, row-major)
_G1_ROWS = (
    (16, 3, 2, 13),
    (5, 10, 11, 0),
    (9, 6, 0, 12),
    (4, 15, 14, 1),
)


@pytest.fixture
def grid_g1() -> list[list[int]]:
    return [list(row) for row in _G1_ROWS]
