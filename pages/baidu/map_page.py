# -*- coding: utf-8 -*-
"""百度地图首页 页面对象。

定位器来源：实测抓取的页面真实 DOM（含多套候选，按序降级）。
约定：本类只返回状态，不写 assert。
"""
from selenium.webdriver.common.by import By

from config.settings import BASE_URL
from pages.base_page import BasePage


class BaiduMapPage(BasePage):
    """百度地图首页（https://map.baidu.com/）"""

    # ------------------------------------------------ 元素定位
    SEARCH_INPUT = [
        (By.CSS_SELECTOR, "#sole-input"),
        (By.CSS_SELECTOR, "input#sole-input"),
        (By.XPATH, "//input[@id='sole-input']"),
        (By.CSS_SELECTOR, ".search-input input"),
    ]

    SEARCH_BUTTON = [
        (By.CSS_SELECTOR, "#search-button"),
        (By.XPATH, "//*[@id='search-button']"),
    ]

    ROUTE_BUTTON = [
        (By.CSS_SELECTOR, '.route-button[data-title="路线"]'),
        (By.XPATH, '//*[@data-title="路线"]'),
    ]

    ROUTE_PANEL = [
        (By.CSS_SELECTOR, ".route-search"),
        (By.CSS_SELECTOR, "#route-search"),
        (By.XPATH, "//div[contains(@class,'route')]//input"),
    ]

    TRAFFIC_CONTROL = [
        (By.CSS_SELECTOR, "#traffic_control"),
        (By.XPATH, "//*[@id='traffic_control']"),
    ]

    TRAFFIC_LIVE = [
        (By.CSS_SELECTOR, "#tarffic_ss"),
        (By.XPATH, "//*[@id='tarffic_ss']"),
    ]

    # 首页可能弹出的引导/公告遮罩，出现时需先关掉
    POPUP_CLOSE = [
        (By.CSS_SELECTOR, ".new-guide-close"),
        (By.CSS_SELECTOR, ".guide-close"),
        (By.XPATH, "//div[contains(@class,'close') and contains(@class,'guide')]"),
    ]

    # ------------------------------------------------ 页面行为
    def open(self):
        self.driver.get(BASE_URL)
        return self

    def title(self) -> str:
        return self.driver.title

    def dismiss_popup(self):
        """有引导遮罩就关掉，没有则静默跳过"""
        try:
            elements = self.visible(self.driver.find_elements(*self.POPUP_CLOSE[0]))
            if elements:
                self.safe_click(elements[0])
        except Exception:
            pass
        return self

    def search_input(self):
        return self.find(self.SEARCH_INPUT, clickable=True)

    def has_search_input(self, timeout=15) -> bool:
        return self.exists(self.SEARCH_INPUT, timeout=timeout)

    def type_keyword(self, keyword):
        self.input_text(self.search_input(), keyword)
        return self

    def search_value(self) -> str:
        return self.search_input().get_attribute("value") or ""

    def click_search(self):
        self.safe_click(self.find(self.SEARCH_BUTTON, clickable=True))
        return self

    def has_route_entry(self, timeout=10) -> bool:
        return self.exists(self.ROUTE_BUTTON, timeout=timeout)

    def open_route(self):
        self.safe_click(self.find(self.ROUTE_BUTTON, clickable=True))
        return self

    def has_route_panel(self, timeout=10) -> bool:
        return self.exists(self.ROUTE_PANEL, timeout=timeout)

    def has_traffic_control(self, timeout=10) -> bool:
        return self.exists(self.TRAFFIC_CONTROL, timeout=timeout)

    def open_traffic(self):
        self.safe_click(self.find(self.TRAFFIC_CONTROL, clickable=True))
        return self

    def has_traffic_panel(self, timeout=10) -> bool:
        return self.exists(self.TRAFFIC_LIVE, timeout=timeout)

