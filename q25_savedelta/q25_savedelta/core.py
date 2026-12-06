"""存档差量补丁（初始未实现，仅标准库）。"""


def diff(old, new):
    """算补丁"""
    raise NotImplementedError


def apply(old, patch):
    """合并补丁"""
    raise NotImplementedError


def encode(patch):
    """补丁转字符串"""
    raise NotImplementedError


def decode(text):
    """字符串转补丁"""
    raise NotImplementedError


def migrate(old):
    """v3 存档升到 v4"""
    raise NotImplementedError
