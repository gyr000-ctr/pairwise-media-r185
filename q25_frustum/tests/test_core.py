import math
import time

import pytest

import q25_frustum as pkg


def bad(fn):
    try:
        fn()
    except ValueError:
        return True
    return False


CUBE = [(-1.0, 0.0, 0.0, 1.0), (1.0, 0.0, 0.0, 1.0),
        (0.0, -1.0, 0.0, 1.0), (0.0, 1.0, 0.0, 1.0),
        (0.0, 0.0, -1.0, 1.0), (0.0, 0.0, 1.0, 1.0)]


def fr():
    return pkg.Frustum(CUBE)


def scaled():
    return pkg.Frustum([(a * 3.0, b * 3.0, c * 3.0, d * 3.0) for a, b, c, d in CUBE])


CASES = [
    ("原点盒可见", lambda: fr().visible((-0.1, -0.1, -0.1, 0.1, 0.1, 0.1))),
    ("右侧盒剔除", lambda: fr().test((2.0, -0.1, -0.1, 3.0, 0.1, 0.1)) == 1),
    ("左侧盒剔除", lambda: fr().test((-3.0, -0.1, -0.1, -2.0, 0.1, 0.1)) == 2 and fr().test((-0.1, 2.0, -0.1, 0.1, 3.0, 0.1)) == 4),
    ("前方盒剔除", lambda: fr().test((-0.1, -0.1, 2.0, 0.1, 0.1, 3.0)) == 16),
    ("跨边界可见", lambda: fr().test((0.5, -0.1, -0.1, 1.5, 0.1, 0.1)) == 0),
    ("层级剪枝", lambda: fr().cull_tree({"box": (-0.5, -0.5, -0.5, 0.5, 0.5, 0.5), "children": [{"box": (0.1, 0.1, 0.1, 0.2, 0.2, 0.2), "id": "a"}, {"box": (2.0, 2.0, 2.0, 3.0, 3.0, 3.0), "id": "b"}]}) == ["a"]),
    ("层级整枝剪掉", lambda: fr().cull_tree({"box": (5.0, 5.0, 5.0, 6.0, 6.0, 6.0), "children": [{"box": (0.1, 0.1, 0.1, 0.2, 0.2, 0.2), "id": "a"}]}) == [] and bad(lambda: fr().cull_tree({"children": []}))),
    ("退化盒", lambda: fr().visible((0.0, 0.0, 0.0, 0.0, 0.0, 0.0))),
    ("两面同时剔除", lambda: bin(fr().test((2.0, 2.0, -0.1, 3.0, 3.0, 0.1))).count("1") == 2),
    ("缩放不变", lambda: fr().test((2.0, -0.1, -0.1, 3.0, 0.1, 0.1)) == scaled().test((2.0, -0.1, -0.1, 3.0, 0.1, 0.1))),
    ("批量", lambda: fr().test_many([(-0.1, -0.1, -0.1, 0.1, 0.1, 0.1), (5.0, 5.0, 5.0, 6.0, 6.0, 6.0)])[0] == 0 and fr().test_many([]) == []),
    ("平面数不对", lambda: bad(lambda: pkg.Frustum(CUBE[:5]))),
    ("零法线", lambda: bad(lambda: pkg.Frustum([(0.0, 0.0, 0.0, 1.0)] * 6))),
    ("包围盒下界大于上界", lambda: bad(lambda: fr().test((1.0, 0.0, 0.0, -1.0, 1.0, 1.0)))),
    ("掩码范围", lambda: all(0 <= fr().test(b) <= 63 for b in [(-9, -9, -9, -8, -8, -8), (8, 9, 10, 11, 12, 13)])),]


@pytest.mark.parametrize("name,check", CASES, ids=[c[0] for c in CASES])
def test_spec(name, check):
    assert check() is True
