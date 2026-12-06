"""空间锚点位姿换算（初始未实现，仅标准库）。"""


def apply(p, point):
    """变换点"""
    raise NotImplementedError


def compose(a, b):
    """复合位姿"""
    raise NotImplementedError


def inverse(p):
    """逆位姿"""
    raise NotImplementedError


def relative(a, b):
    """相对位姿"""
    raise NotImplementedError


def world_pose(chain, name):
    """层级世界位姿"""
    raise NotImplementedError
