import math
import time

import pytest

import q25_savedelta as pkg


def bad(fn):
    try:
        fn()
    except ValueError:
        return True
    return False


OLD = {"hp": 10, "pos": {"x": 1, "y": 2}, "bag": [1, 2]}
NEW = {"hp": 12, "pos": {"x": 1, "y": 3}, "bag": [1, 2], "lvl": 3}


def rt():
    p = pkg.diff(OLD, NEW)
    return pkg.apply(OLD, p)


CASES = [
    ("无变化", lambda: pkg.diff(OLD, dict(OLD)) == {"set": {}, "del": []}),
    ("改值进 set", lambda: pkg.diff(OLD, NEW)["set"][("hp",)] == 12),
    ("新增键", lambda: ("lvl",) in pkg.diff(OLD, NEW)["set"]),
    ("删除键", lambda: pkg.diff(OLD, {"hp": 10})["del"] == [("bag",), ("pos",)]),
    ("嵌套递归", lambda: pkg.diff(OLD, NEW)["set"][("pos", "y")] == 3 and ("pos", "x") not in pkg.diff(OLD, NEW)["set"]),
    ("叶子不递归", lambda: (lambda p: ("bag", 0) not in p["set"])(pkg.diff({"bag": [1, 2]}, {"bag": [1, 3]}))),
    ("合并还原", lambda: rt() == NEW),
    ("不修改原存档", lambda: ((lambda o: (pkg.apply(o, pkg.diff(o, NEW)), o))(dict(OLD)))[1] == OLD),
    ("类型变化", lambda: pkg.diff({"a": {"b": 1}}, {"a": 5})["set"][("a",)] == 5),
    ("空字典新增", lambda: pkg.diff({}, {"a": {}})["set"][("a",)] == {}),
    ("迁移非法", lambda: bad(lambda: pkg.migrate({"version": 4})) and bad(lambda: pkg.migrate([1])) and pkg.encode(pkg.diff(OLD, NEW)) == pkg.encode(pkg.diff(OLD, NEW))),
    ("编解码往返", lambda: pkg.apply(OLD, pkg.decode(pkg.encode(pkg.diff(OLD, NEW)))) == NEW),
    ("非法入参", lambda: bad(lambda: pkg.diff([], {})) and bad(lambda: pkg.apply({}, {"set": {}}))),
    ("路径不存在", lambda: bad(lambda: pkg.apply({}, {"set": {("a", "b"): 1}, "del": []})) and bad(lambda: pkg.apply({}, {"set": {}, "del": [("y",)]}))),
    ("不同补丁不同串", lambda: pkg.encode(pkg.diff(OLD, NEW)) != pkg.encode(pkg.diff(OLD, {"hp": 99}))),]


@pytest.mark.parametrize("name,check", CASES, ids=[c[0] for c in CASES])
def test_spec(name, check):
    assert check() is True
