# -*- coding: utf-8 -*-
"""测试数据加载：用例数据与代码分离，新增用例只改 YAML。"""
import os

import yaml

from config.settings import PROJECT_ROOT


def load_yaml(relative_path: str):
    """加载 testdata 下的 YAML 文件

    >>> load_yaml("testdata/baidu_map.yaml")
    """
    full_path = os.path.join(PROJECT_ROOT, relative_path)
    with open(full_path, encoding="utf-8") as f:
        return yaml.safe_load(f)


def load_cases(relative_path: str, key: str = "cases"):
    """加载用例列表并生成 pytest 参数化的 (case, id) 结构"""
    data = load_yaml(relative_path)
    cases = data[key] if isinstance(data, dict) else data
    return cases, [c.get("id", str(i)) for i, c in enumerate(cases)]

