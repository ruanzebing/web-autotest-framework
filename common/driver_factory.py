# -*- coding: utf-8 -*-
"""浏览器创建的唯一出口。

框架内不允许在其它任何地方 new webdriver。
"""
from selenium import webdriver
from selenium.webdriver.chrome.service import Service

from config.settings import (
    DRIVER_PATH,
    HEADLESS,
    PAGE_LOAD_TIMEOUT,
    WINDOW_SIZE,
)


def create_driver() -> webdriver.Chrome:
    options = webdriver.ChromeOptions()

    if HEADLESS:
        options.add_argument("--headless=new")

    options.add_argument(f"--window-size={WINDOW_SIZE}")
    options.add_argument("--disable-blink-features=AutomationControlled")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--no-sandbox")
    options.add_experimental_option("excludeSwitches", ["enable-automation"])
    options.add_experimental_option("useAutomationExtension", False)

    driver = webdriver.Chrome(
        service=Service(executable_path=DRIVER_PATH),
        options=options,
    )

    # 隐式等待归零：等待全部交给显式等待，避免 (隐式 + 显式) 叠加超时
    driver.implicitly_wait(0)
    driver.set_page_load_timeout(PAGE_LOAD_TIMEOUT)

    # 抹掉 navigator.webdriver 标记，降低被识别为自动化的概率
    try:
        driver.execute_cdp_cmd(
            "Page.addScriptToEvaluateOnNewDocument",
            {
                "source": "Object.defineProperty(navigator, 'webdriver', "
                          "{get: () => undefined})"
            },
        )
    except Exception:
        pass

    return driver

