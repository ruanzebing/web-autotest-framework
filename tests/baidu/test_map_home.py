# -*- coding: utf-8 -*-
"""百度地图首页 自动化测试用例。

约定：用例层只写业务步骤与断言，不出现任何元素定位表达式。
"""
import pytest

from common.data_loader import load_cases
from pages.baidu.map_page import BaiduMapPage

CASES, CASE_IDS = load_cases("testdata/baidu_map.yaml")


@pytest.mark.smoke
@pytest.mark.p0
class TestBaiduMapHome:
    """首页基础功能"""

    def test_home_page_loaded(self, driver):
        """BD_R001：首页正常加载，搜索框可用"""
        page = BaiduMapPage(driver).open().dismiss_popup()

        assert "百度地图" in page.title(), f"页面标题异常：{page.title()}"
        assert page.has_search_input(), "首页搜索框未出现"

    @pytest.mark.parametrize("case", CASES, ids=CASE_IDS)
    def test_search_input_keyword(self, driver, case):
        """BD_R002：搜索框可输入关键字并正确回显"""
        page = BaiduMapPage(driver).open().dismiss_popup()
        page.type_keyword(case["keyword"])

        assert page.search_value() == case["keyword"], (
            f"搜索框回显不符，期望 {case['keyword']}，实际 {page.search_value()}"
        )

    def test_route_entry_available(self, driver):
        """BD_R003：路线入口存在，点击后展开路线面板"""
        page = BaiduMapPage(driver).open().dismiss_popup()

        assert page.has_route_entry(), "首页未找到【路线】入口"
        page.open_route()
        assert page.has_route_panel(), "点击【路线】后未出现路线面板"


@pytest.mark.regression
class TestBaiduMapTraffic:
    """路况功能（全量回归）"""

    def test_traffic_panel_open(self, driver):
        """BD_R004：点击路况按钮后实时路况面板可打开"""
        page = BaiduMapPage(driver).open().dismiss_popup()

        assert page.has_traffic_control(), "工具条未找到【路况】按钮"
        page.open_traffic()
        assert page.has_traffic_panel(), "点击【路况】后未出现实时路况面板"

