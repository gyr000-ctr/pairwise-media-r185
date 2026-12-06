"""平面掩码视锥剔除（初始未实现，仅标准库）。"""


class Frustum:
    """平面掩码视锥剔除"""

    def __init__(self, planes):
        """构造：六个平面"""
        raise NotImplementedError

    def test(self, box):
        """返回平面掩码"""
        raise NotImplementedError

    def visible(self, box):
        """是否可见"""
        raise NotImplementedError

    def test_many(self, boxes):
        """批量掩码"""
        raise NotImplementedError

    def cull_tree(self, node):
        """层级剪枝"""
        raise NotImplementedError
