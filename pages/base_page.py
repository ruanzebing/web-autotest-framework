# -*- coding: utf-8 -*-
"""页面基类：所有通用能力集中在这里。

约定：
1. 只放与业务无关的通用能力（定位、点击、输入、等待）。
2. 子类只放「元素定位」和「页面行为」，不放 assert。
3. assert 一律写在 tests/ 层。
"""
import time

from selenium.common.exceptions import TimeoutException
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from config.settings import DEFAULT_TIMEOUT


class BasePage:

    TIMEOUT = DEFAULT_TIMEOUT

    def __init__(self, driver):
        self.driver = driver

    # ---------------------------------------------------------------- 等待
    def wait(self, timeout=None) -> WebDriverWait:
        return WebDriverWait(self.driver, timeout or self.TIMEOUT)

    # ---------------------------------------------------------------- 定位
    def find(self, locators, timeout=None, clickable=False):
        """多候选定位：按顺序尝试，任一命中即返回。

        locators 形如：
            [(By.CSS_SELECTOR, "#sole-input"), (By.XPATH, "//input[@id='sole-input']")]

        设计意图：单一定位表达式在页面改版时极易失效，
        给出多条候选并按序降级，可显著降低脚本批量红掉的风险。
        """
        deadline = time.time() + (timeout or self.TIMEOUT)
        last_error = None

        for by, value in locators:
            remain = deadline - time.time()
            if remain <= 0:
                break
            cond = (
                EC.element_to_be_clickable((by, value))
                if clickable
                else EC.presence_of_element_located((by, value))
            )
            try:
                return WebDriverWait(self.driver, min(remain, 3)).until(cond)
            except TimeoutException as err:
                last_error = err

        raise TimeoutException(f"全部候选定位均失败：{locators}") from last_error

    def find_all(self, locators, timeout=None):
        """多候选定位，返回全部匹配元素（可能为空列表）"""
        deadline = time.time() + (timeout or self.TIMEOUT)

        for by, value in locators:
            remain = deadline - time.time()
            if remain <= 0:
                break
            try:
                WebDriverWait(self.driver, min(remain, 3)).until(
                    lambda d: d.find_elements(by, value)
                )
                return self.driver.find_elements(by, value)
            except TimeoutException:
                continue

        return []

    def visible(self, elements):
        """过滤出可见元素，排除 display:none / 尺寸为 0 的节点"""
        return [e for e in elements if e.is_displayed()]

    # ---------------------------------------------------------------- 交互
    def safe_click(self, element):
        """先滚到可视区再点；被遮挡时降级为 JS 点击。

        直接 element.click() 在遮罩层、固定头部、动画未结束时
        会抛 ElementClickInterceptedException，这里做兜底。
        """
        self.driver.execute_script(
            "arguments[0].scrollIntoView({block:'center'});", element
        )
        try:
            element.click()
        except Exception:
            self.driver.execute_script("arguments[0].click();", element)

    def input_text(self, element, value):
        element.clear()
        element.send_keys(str(value))

    # ---------------------------------------------------------------- 状态
    def wait_gone(self, locators, timeout=None):
        """等待元素从页面消失（弹窗、遮罩层、日期面板）

        面板关闭后 DOM 可能仍有残留节点且带遮罩，
        不等它消失就去点页面其它元素会抛 ElementClickInterceptedException。
        """
        def _gone(driver):
            for by, value in locators:
                if self.visible(driver.find_elements(by, value)):
                    return False
            return True

        return self.wait(timeout).until(_gone)

    def exists(self, locators, timeout: int = 5) -> bool:
        """元素是否存在（供用例层断言使用，不抛异常）"""
        try:
            self.find(locators, timeout=timeout)
            return True
        except Exception:
            return False

    def screenshot(self, name):
        from config.settings import SCREENSHOT_DIR
        import os

        os.makedirs(SCREENSHOT_DIR, exist_ok=True)
        path = os.path.join(SCREENSHOT_DIR, f"{name}.png")
        self.driver.save_screenshot(path)
        return path

