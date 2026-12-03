# .github/workflows CI 流水线

| 文件 | 作用 |
| :--- | :--- |
| `ci.yml` | push / PR 时自动执行 `pytest -m smoke`，并上传 report 产物 |

## 触发条件

- push 到 `main` 分支
- 创建 Pull Request
- 手动触发（workflow_dispatch）

## 门禁策略

smoke 全绿才允许合并；p0 用例失败直接阻断发布。

## 注意

Ubuntu 环境下的 chromedriver 路径与 Windows 不同。
Selenium 4.6+ 自带 Selenium Manager 会自动下载匹配驱动，建议删掉 `CHROME_DRIVER` 环境变量。



