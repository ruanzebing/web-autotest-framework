# Web 自动化测试框架

基于 **Selenium 4 + Pytest** 的分层 Web UI 自动化测试框架，被测站点为百度地图首页。

## 一、快速开始

```bash
# 1. 安装依赖
pip install -r requirements.txt

# 2. 跑全量
pytest

# 3. 只跑核心主流程
pytest -m smoke

# 4. 无头模式（CI / 无桌面环境）
HEADLESS=1 pytest          # Linux / macOS
set HEADLESS=1 && pytest   # Windows cmd
$env:HEADLESS="1"; pytest  # PowerShell

# 5. 只跑某条需求
pytest -k R003
```

运行结果：
- HTML 报告 → `report/html/report.html`
- JUnit XML → `report/result.xml`（供 CI 解析）
- 失败截图 → `report/screenshots/`
- 运行日志 → `report/logs/run.log`

---

## 二、目录结构

```
test-framework/
├── pytest.ini               # pytest 配置、markers 注册
├── conftest.py              # 全局 fixture + 失败自动截图钩子
├── requirements.txt
├── config/
│   └── settings.py          # 环境地址 / 超时 / 驱动路径 / 目录
├── common/
│   ├── driver_factory.py    # 浏览器创建的唯一出口
│   ├── data_loader.py       # YAML 用例数据加载
│   └── logger.py            # 控制台 + 文件双输出日志
├── pages/                   # ★ 页面对象层
│   ├── base_page.py         # 多候选定位 / 安全点击 / 等待 / 消失等待
│   └── baidu/
│       └── map_page.py      # 百度地图首页定位与行为
├── testdata/
│   └── baidu_map.yaml       # 用例数据（新增用例只改这里）
├── tests/                   # ★ 用例层
│   └── baidu/
│       └── test_map_home.py # 只写业务步骤与断言
└── report/                  # 运行产物（自动生成）
```

---

## 三、五条设计纪律

**1. 浏览器只有一个创建出口**
`common/driver_factory.py`。其它任何地方都不允许 `webdriver.Chrome(...)`，否则超时、无头、窗口尺寸这类全局配置会散落各处。

**2. 隐式等待归零，等待全部显式**
`driver.implicitly_wait(0)`。隐式与显式混用会**叠加超时**——隐式 10 秒 + 显式 20 秒，最坏等 30 秒，反而更慢。

**3. 页面类不写 assert**
`BasePage` 提供的是 `exists()` 这类返回布尔的方法，断言留给用例层。
原因：一旦 Page 里写死 `assert 有结果`，这个页面就无法服务于「验证结果为空」的反向用例，复用性归零。

**4. 测试文件里不出现定位表达式**
`tests/` 下不能有 `By.XPATH`。这是框架腐化的第一道裂缝——今天为省事写一处，两周后到处都是。

**5. 截图交给钩子，不写在用例里**
`conftest.py` 的 `pytest_runtest_makereport` 挂在 `report.failed` 上。
手写截图的问题：用例在中间断言失败时，末尾那行截图代码根本执行不到——**最该留证据的时候偏偏没有证据**。

---

## 四、核心能力说明

| 能力 | 位置 | 解决什么问题 |
|---|---|---|
| 多候选定位 | `BasePage.find()` | 单一定位表达式失效时按序降级，抗页面改版 |
| 安全点击 | `BasePage.safe_click()` | 遮罩层/固定头部导致的 `ElementClickInterceptedException` |
| 等待元素消失 | `BasePage.wait_gone()` | 面板关闭后遮罩残留，导致后续点击被拦截 |
| 失败自动截图 | `conftest.py` hook | 任意步骤失败都能留存证据 |
| 数据驱动 | `testdata/*.yaml` + `parametrize` | 新增用例不改代码 |
| 用例分级 | `pytest.ini` markers | `-m smoke` 只跑核心，`.p0` 可作发布门禁 |

---

## 五、如何扩展

### 加一个新站点

1. `pages/<站点名>/__init__.py`
2. `pages/<站点名>/xxx_page.py` —— 继承 `BasePage`，写定位和页面行为
3. `tests/<站点名>/test_xxx.py` —— 引用页面类，写步骤和断言
4. `testdata/<站点名>.yaml` —— 用例数据

不需要改动框架任何代码。这也是判断框架是否合格的硬标准之一。

### 加一条新用例

只改 `testdata/*.yaml`：

```yaml
cases:
  - id: BD_R002_003
    keyword: 广州
```

---

## 六、已知局限（诚实清单）

| 局限 | 影响 | 下一步 |
|---|---|---|
| 全部用例在 UI 层 | 单条 10–30 秒，回归成本高 | 补接口层，把逻辑回归下沉；UI 只保留核心主流程 |
| `scope="function"` 每用例重启浏览器 | 单次运行总耗时被放大（实测 5 条 66 秒，其中大半是启动开销） | 改 session 级复用 + 每用例清 cookie 重置状态 |
| 无并发 | 59 条用例串行估算 10 分钟以上 | 接 `pytest-xdist -n 4` |
| 无 CI | 依赖手工触发 | 见下方 workflow 模板 |

---

## 七、CI 接入模板

`.github/workflows/ci.yml`：

```yaml
name: UI Automation

on:
  push:
    branches: [main]
  pull_request:

jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with:
          python-version: "3.12"
      - name: Install deps
        run: pip install -r requirements.txt
      - name: Run smoke
        env:
          HEADLESS: "1"
          CHROME_DRIVER: /usr/bin/chromedriver
        run: pytest -m smoke
      - name: Upload report
        if: always()
        uses: actions/upload-artifact@v4
        with:
          name: report
          path: report/
```

**门禁策略**：`-m smoke` 全绿才允许合并；`-m p0` 失败直接阻断发布。

---

## 八、实测结果（2026-12-02）

```
平台：Windows / Python 3.12.1 / Selenium 4.49.0 / pytest 9.1.1
模式：无头 Chrome

collected 5 items
tests\baidu\test_map_home.py .....                    [100%]

======================== 5 passed in 66.08s ========================
```

失败截图钩子已单独验证：构造一条故意失败的用例，截图成功落盘
`report/screenshots/test_deliberate_failure_20261202_184740.png`，
并被写入报告的「失败截图」小节。
