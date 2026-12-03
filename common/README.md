# common 基础能力层

与具体业务无关的通用工具都在这里。

| 文件 | 作用 |
| :--- | :--- |
| `driver_factory.py` | 浏览器创建的**唯一出口**：无头开关、窗口尺寸、超时、反自动化检测 |
| `logger.py` | 日志，同时输出控制台与 `report/logs/run.log` |
| `data_loader.py` | 加载 `testdata/` 下的 YAML 用例数据 |

## 设计要点

- `create_driver()` 里把 `implicitly_wait` 设为 **0**，等待全部交给显式等待，避免两者叠加超时
- 通过 CDP 抹掉 `navigator.webdriver`，降低被识别为自动化的概率

## 纪律

框架内任何地方都**不允许**直接 `webdriver.Chrome(...)`，否则全局配置会散落各处。

