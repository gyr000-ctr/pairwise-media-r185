"""块级门限响度（初始未实现，仅标准库）。"""


class Loudness:
    """块级门限响度"""

    def __init__(self, block_size=400):
        """构造：块长"""
        raise NotImplementedError

    def push(self, samples):
        """喂采样点"""
        raise NotImplementedError

    def integrated(self):
        """积分响度"""
        raise NotImplementedError

    def momentary(self):
        """瞬时响度"""
        raise NotImplementedError

    def blocks(self):
        """完整块数"""
        raise NotImplementedError
