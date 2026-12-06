import math
import time

import pytest

import q25_connlabel as pkg


def bad(fn):
    try:
        fn()
    except ValueError:
        return True
    return False


DIAG = [[1, 0, 0],
        [0, 1, 0],
        [0, 0, 1]]


BLOCK = [[1, 1, 0, 0],
         [1, 1, 0, 2],
         [0, 0, 0, 2]]


CASES = [
    ("对角相连算一块", lambda: pkg.label(DIAG)[1] == 1),
    ("两块分离", lambda: pkg.label(BLOCK)[1] == 2),
    ("背景标零", lambda: pkg.label(BLOCK)[0][0][2] == 0 and pkg.label(BLOCK)[0][0][3] == 0),
    ("编号按行优先", lambda: pkg.label(BLOCK)[0][1][3] == 2),
    ("面积", lambda: [c["area"] for c in pkg.components(BLOCK)] == [4, 2]),
    ("外接矩形", lambda: pkg.components(BLOCK)[0]["bbox"] == (0, 0, 1, 1) and pkg.components(BLOCK)[1]["bbox"] == (3, 1, 3, 2)),
    ("最大块", lambda: pkg.largest(BLOCK) == 4),
    ("无前景", lambda: pkg.largest([[0, 0], [0, 0]]) == 0 and pkg.components([[0, 0]]) == []),
    ("空网格", lambda: pkg.label([]) == ([], 0) and pkg.components([]) == [] and pkg.largest([]) == 0),
    ("单像素", lambda: pkg.label([[5]]) == ([[1]], 1) and pkg.holes([[1, 1, 1], [1, 0, 1], [1, 1, 1]]) == 1 and pkg.holes([[1, 0, 1]]) == 0),
    ("整行连通", lambda: pkg.label([[1, 1, 1, 1]])[1] == 1 and pkg.largest([[1, 1, 1, 1]]) == 4),
    ("各行列数不一致", lambda: bad(lambda: pkg.label([[1], [1, 0]]))),
    ("元素类型", lambda: bad(lambda: pkg.label([[1.0]])) and bad(lambda: pkg.label([["1"]]))),
    ("非整数负值当前景", lambda: pkg.label([[-1, -1]])[1] == 1),
    ("蛇形连通", lambda: pkg.label([[1, 1, 0, 0], [0, 1, 0, 0], [1, 1, 0, 2]])[1] == 2),]


@pytest.mark.parametrize("name,check", CASES, ids=[c[0] for c in CASES])
def test_spec(name, check):
    assert check() is True
