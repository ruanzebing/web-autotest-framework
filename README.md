<div align="center">

# Web 自动化测试框架

**Selenium 4 + Pytest 分层架构 · 页面对象模式 · 数据驱动 · 失败自动留证**

[![Python](https://img.shields.io/badge/Python-3.12-3776AB?style=flat-square&logo=python&logoColor=white)](https://www.python.org/)
[![Selenium](https://img.shields.io/badge/Selenium-4.49-43B02A?style=flat-square&logo=selenium&logoColor=white)](https://www.selenium.dev/)
[![Pytest](https://img.shields.io/badge/Pytest-9.1.1-0A9EDC?style=flat-square&logo=pytest&logoColor=white)](https://pytest.org/)
[![License](https://img.shields.io/badge/License-MIT-yellow?style=flat-square)](LICENSE)

基于 Selenium 4 + Pytest 的分层 Web UI 自动化测试框架，被测站点为百度地图首页。

</div>

---

## 特性

| 能力 | 解决的问题 |
| :--- | :--- |
| **多候选定位** | 单一定位表达式失效时按序降级，抗页面改版 |
| **安全点击** | 遮罩层、固定头部导致的 `ElementClickInterceptedException` |
| **等待元素消失** | 面板已关闭但遮罩残留，后续操作被拦截 |
| **失败自动截图** | 无论失败在哪一步都能留存证据，不依赖用例末尾手写 |
| **数据驱动** | 新增用例只改 YAML，不动代码 |
| **用例分级** | `smoke` / `regression` / `p0`，可作发布门禁 |

## 架构

```mermaid
flowchart TD
    A["tests 用例层<br/>业务步骤与断言"] --> B["pages 页面对象层<br/>元素定位与页面行为"]
    B --> C["common 基础能力层<br/>多候选定位 · 安全点击 · 等待封装"]
    C --> D["config 配置与驱动层<br/>环境地址 · 超时 · 浏览器创建"]
    E["report 报告与证据<br/>截图 · 日志 · HTML 报告"] -.-> A
```

上层可以调用下层，下层绝不反查上层。这条单向依赖是框架不腐化的前提。

## 项目结构

每个文件的作用一览：

| 路径 | 作用 |
| :--- | :--- |
| `config/settings.py` | 全局配置：站点地址、驱动路径、超时、无头开关、输出目录 |
| `common/driver_factory.py` | 浏览器创建的唯一出口，隐式等待归零，反自动化检测 |
| `common/data_loader.py` | 加载 `testdata/` 下的 YAML 用例数据 |
| `common/logger.py` | 日志，同时输出控制台与文件 |
| `pages/base_page.py` | 页面基类：多候选定位、安全点击、等待元素消失 |
| `pages/baidu/map_page.py` | 百度地图首页对象：搜索、路线入口、路况面板 |
| `tests/baidu/test_map_home.py` | 百度地图首页用例，含数据驱动与分级标记 |
| `testdata/baidu_map.yaml` | 搜索关键字用例数据 |
| `conftest.py` | driver fixture + 失败自动截图钩子 |
| `pytest.ini` | markers 注册、报告输出配置 |
| `requirements.txt` | 依赖清单 |
| `.github/workflows/ci.yml` | CI 流水线，push 时触发 smoke |
| `LICENSE` | MIT 开源协议 |

每个目录下另有独立的 `README.md`，点进目录即可看到该层的详细说明。

## 快速开始

```bash
# 安装依赖
pip install -r requirements.txt

# 跑全量
pytest

# 只跑核心主流程
pytest -m smoke

# 只跑某条需求
pytest -k R003

# 无头模式
HEADLESS=1 pytest          # Linux / macOS
$env:HEADLESS="1"; pytest  # PowerShell
```

运行产物：

| 产物 | 路径 |
| :--- | :--- |
| HTML 报告 | `report/html/report.html` |
| JUnit XML | `report/result.xml`（供 CI 解析） |
| 失败截图 | `report/screenshots/` |
| 运行日志 | `report/logs/run.log` |

## 五条设计纪律

**一、浏览器只有一个创建出口**
集中在 `driver_factory.py`。超时、无头、窗口尺寸这类全局配置不会散落各处。

**二、隐式等待归零，等待全部显式**
`implicitly_wait(0)`。两者混用会叠加超时——隐式 10 秒 + 显式 20 秒，最坏等 30 秒，反而更慢。

**三、页面类不写 assert**
`BasePage` 提供 `exists()` 这类返回布尔的方法，断言留在用例层。
一旦页面类里写死 `assert 有结果`，它就无法服务于「验证结果为空」的反向用例。

**四、测试文件里不出现定位表达式**
`tests/` 下不能有 `By.XPATH`。这是框架腐化的第一道裂缝。

**五、截图交给钩子**
`conftest.py` 的 `pytest_runtest_makereport` 挂在 `report.failed` 上。
手写截图的问题：用例中途断言失败时，末尾那行代码根本执行不到。

## 实测结果

```
平台：Windows / Python 3.12.1 / Selenium 4.49.0 / pytest 9.1.1
模式：无头 Chrome

collected 5 items
tests\baidu\test_map_home.py .....                    [100%]

======================== 5 passed in 63.77s ========================
```

失败截图钩子已单独验证：构造一条故意失败的用例，截图成功落盘并被写入报告小节。

## 如何扩展

新增站点不需要改动框架代码：

1. `pages/<站点>/xxx_page.py` —— 继承 `BasePage`，写定位和页面行为
2. `tests/<站点>/test_xxx.py` —— 引用页面类，写步骤和断言
3. `testdata/<站点>.yaml` —— 用例数据

## 已知局限

| 局限 | 影响 | 下一步 |
| :--- | :--- | :--- |
| 全部用例在 UI 层 | 单条 10–30 秒，回归成本高 | 补接口层，逻辑回归下沉 |
| `scope="function"` 每用例重启浏览器 | 5 条耗时 63 秒，大半是启动开销 | 改 session 级复用 + 清 cookie 重置 |
| 无并发 | 59 条用例串行估算 10 分钟以上 | 接入 `pytest-xdist -n 4` |
| 无 CI 实跑 | 依赖手工触发 | 修正驱动路径后启用 |

## License

本项目基于 [MIT License](LICENSE) 开源。


