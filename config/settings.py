# -*- coding: utf-8 -*-
"""全局配置：一处改，全局生效。

所有参数支持环境变量覆盖，便于本地调试与 CI 切换。
"""
import os

# ---------------- 被测环境 ----------------
BASE_URL = os.getenv("BASE_URL", "https://map.baidu.com/")

# ---------------- 驱动 ----------------
# Chrome 与 chromedriver 大版本必须一致，否则报 session not created
DRIVER_PATH = os.getenv(
    "CHROME_DRIVER",
    r"C:\Program Files\Google\Chrome\Application\chromedriver.exe",
)

# ---------------- 等待策略 ----------------
# 统一走显式等待；隐式等待归零，避免两者叠加超时
DEFAULT_TIMEOUT = int(os.getenv("DEFAULT_TIMEOUT", "15"))
PAGE_LOAD_TIMEOUT = int(os.getenv("PAGE_LOAD_TIMEOUT", "30"))

# ---------------- 浏览器 ----------------
HEADLESS = os.getenv("HEADLESS", "0") == "1"
WINDOW_SIZE = os.getenv("WINDOW_SIZE", "1920,1080")

# ---------------- 目录 ----------------
PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REPORT_DIR = os.path.join(PROJECT_ROOT, "report")
SCREENSHOT_DIR = os.path.join(REPORT_DIR, "screenshots")
LOG_DIR = os.path.join(REPORT_DIR, "logs")


def ensure_dirs():
    """确保输出目录存在"""
    for path in (REPORT_DIR, SCREENSHOT_DIR, LOG_DIR):
        os.makedirs(path, exist_ok=True)

