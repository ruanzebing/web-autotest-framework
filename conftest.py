# -*- coding: utf-8 -*-
"""全局 fixture 与报告钩子。

纪律：
1. 浏览器只由 driver fixture 创建，用例不自己 new。
2. 失败截图由 hook 统一处理，用例里不写截图代码。
"""
import os
import time

import pytest

from common.driver_factory import create_driver
from common.logger import log
from config.settings import SCREENSHOT_DIR, ensure_dirs


@pytest.fixture(scope="function")
def driver():
    """用例级浏览器实例。

    scope=function 的取舍：牺牲速度换隔离。
    UI 用例最大的隐形杀手是用例间状态污染（登录态、弹窗、滚动位置），
    function 级可保证每条用例从干净浏览器开始。
    若要提速可改 session 级复用，但必须配套清 cookie、回首页重置状态。
    """
    ensure_dirs()
    d = create_driver()
    log.info("浏览器已启动")
    yield d
    d.quit()
    log.info("浏览器已关闭")


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """用例失败时自动截图。

    相比在用例末尾手写截图，hook 的优势是：无论失败在哪一步都能截到，
    而手写截图在断言失败时根本执行不到。
    """
    outcome = yield
    report = outcome.get_result()

    if report.when != "call" or not report.failed:
        return

    d = item.funcargs.get("driver")
    if d is None:
        return

    try:
        ensure_dirs()
        ts = time.strftime("%Y%m%d_%H%M%S")
        path = os.path.join(SCREENSHOT_DIR, f"{item.name}_{ts}.png")
        d.save_screenshot(path)
        report.sections.append(("失败截图", path))
        log.warning("已保存失败截图：%s", path)
    except Exception as err:
        log.error("截图失败：%s", err)

