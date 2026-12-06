import math
import time

import pytest

import q25_xrframes as pkg


def bad(fn):
    try:
        fn()
    except ValueError:
        return True
    return False


def close(a, b, eps=1e-9):
    return len(a) == len(b) and all(abs(x - y) <= eps for x, y in zip(a, b))


S = 0.7071067811865476
ID = (0.0, 0.0, 0.0, 1.0, 0.0, 0.0, 0.0)
T1 = (0.0, 0.0, 0.0, 1.0, 1.0, 2.0, 3.0)
RZ90 = (0.0, 0.0, S, S, 0.0, 0.0, 0.0)


CASES = [
    ("单位位姿不动点", lambda: close(pkg.apply(ID, (1.0, 2.0, 3.0)), (1.0, 2.0, 3.0))),
    ("只平移", lambda: close(pkg.apply(T1, (1.0, 2.0, 3.0)), (2.0, 4.0, 6.0))),
    ("绕 z 转九十度", lambda: close(pkg.apply(RZ90, (1.0, 0.0, 0.0)), (0.0, 1.0, 0.0))),
    ("复合单位", lambda: close(pkg.compose(ID, T1), T1) and close(pkg.compose(T1, ID), T1)),
    ("平移交换后复合", lambda: close(pkg.compose(T1, (0.0, 0.0, 0.0, 1.0, 10.0, 0.0, 0.0)), (0.0, 0.0, 0.0, 1.0, 11.0, 2.0, 3.0))),
    ("逆位姿", lambda: close(pkg.compose(T1, pkg.inverse(T1)), ID)),
    ("旋转的逆", lambda: close(pkg.apply(pkg.inverse(RZ90), (0.0, 1.0, 0.0)), (1.0, 0.0, 0.0))),
    ("相对位姿", lambda: close(pkg.relative(T1, (0.0, 0.0, 0.0, 1.0, 4.0, 2.0, 3.0)), (0.0, 0.0, 0.0, 1.0, 3.0, 0.0, 0.0))),
    ("相对与层级", lambda: close(pkg.relative(RZ90, RZ90), ID) and close(pkg.world_pose({"root": (None, T1), "tip": ("root", ID)}, "tip"), T1) and bad(lambda: pkg.world_pose({"a": ("b", ID), "b": ("a", ID)}, "a")) and bad(lambda: pkg.world_pose({"a": (None, ID)}, "zz"))),
    ("复合单位长度", lambda: abs(sum(v * v for v in pkg.compose(RZ90, RZ90)[:4]) ** 0.5 - 1.0) <= 1e-9),
    ("七元组校验", lambda: bad(lambda: pkg.apply((0.0, 0.0, 0.0, 1.0), (0.0, 0.0, 0.0))) and bad(lambda: pkg.inverse((0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0)))),
    ("零四元数", lambda: bad(lambda: pkg.inverse((0.0, 0.0, 0.0, 0.0, 1.0, 0.0, 0.0)))),
    ("非有限分量", lambda: bad(lambda: pkg.apply((0.0, 0.0, 0.0, float("inf"), 0.0, 0.0, 0.0), (0.0, 0.0, 0.0)))),
    ("非单位四元数被归一", lambda: close(pkg.apply((0.0, 0.0, 0.0, 2.0, 0.0, 0.0, 0.0), (1.0, 0.0, 0.0)), (1.0, 0.0, 0.0))),
    ("点类型", lambda: bad(lambda: pkg.apply(ID, (1.0, 2.0)))),]


@pytest.mark.parametrize("name,check", CASES, ids=[c[0] for c in CASES])
def test_spec(name, check):
    assert check() is True
