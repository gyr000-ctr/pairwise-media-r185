import math
import time

import pytest

import q25_loudgate as pkg


def bad(fn):
    try:
        fn()
    except ValueError:
        return True
    return False


def close(a, b, eps=1e-9):
    if a != a or b != b:
        return False
    return abs(a - b) <= eps


def amp(v, n=100):
    return [v] * n


def mixed():
    m = pkg.Loudness(100)
    m.push(amp(0.5))
    m.push(amp(0.05))
    return m


CASES = [
    ("单块满幅", lambda: close((lambda m: (m.push(amp(1.0)), m.integrated())[1])(pkg.Loudness(100)), -0.691)),
    ("单块十分之一", lambda: close((lambda m: (m.push(amp(0.1)), m.integrated())[1])(pkg.Loudness(100)), -20.691)),
    ("瞬时取最后一块", lambda: close((lambda m: (m.push(amp(0.1)), m.push(amp(1.0)), m.momentary())[2])(pkg.Loudness(100)), -0.691)),
    ("块计数", lambda: (lambda m: (m.push(amp(1.0, 250)), m.blocks())[1])(pkg.Loudness(100)) == 2),
    ("不足一块不计算", lambda: (lambda m: (m.push(amp(1.0, 99)), m.blocks())[1])(pkg.Loudness(100)) == 0),
    ("跨块拼接", lambda: (lambda m: (m.push(amp(1.0, 60)), m.push(amp(1.0, 40)), m.blocks())[2])(pkg.Loudness(100)) == 1),
    ("相对门限剔除", lambda: close(mixed().integrated(), -0.691 + 10.0 * math.log10(0.25))),
    ("静音块被绝对门限剔除", lambda: (lambda m: (m.push(amp(1.0)), m.push(amp(0.0)), m.blocks())[2])(pkg.Loudness(100)) == 2 and close((lambda m: (m.push(amp(1.0)), m.push(amp(0.0)), m.integrated())[2])(pkg.Loudness(100)), -0.691)),
    ("全静音报错", lambda: bad(lambda: (lambda m: (m.push(amp(0.0)), m.integrated()))(pkg.Loudness(100)))),
    ("无块报错", lambda: bad(lambda: pkg.Loudness(100).integrated()) and bad(lambda: pkg.Loudness(100).momentary())),
    ("块长非法", lambda: bad(lambda: pkg.Loudness(0)) and bad(lambda: pkg.Loudness(-5))),
    ("入参类型", lambda: bad(lambda: pkg.Loudness(100).push(1.0)) and bad(lambda: pkg.Loudness(100).push(["a"]))),
    ("非有限采样", lambda: bad(lambda: pkg.Loudness(100).push([float("nan")]))),
    ("静音瞬时为负无穷", lambda: (lambda m: (m.push(amp(0.0)), m.momentary())[1])(pkg.Loudness(100)) == float("-inf")),
    ("小信号积分", lambda: close((lambda m: (m.push(amp(0.01)), m.integrated())[1])(pkg.Loudness(100)), -40.691)),]


@pytest.mark.parametrize("name,check", CASES, ids=[c[0] for c in CASES])
def test_spec(name, check):
    assert check() is True
