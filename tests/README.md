# tests 用例层

**只写业务步骤和断言。**

| 目录 | 作用 |
| :--- | :--- |
| `baidu/` | 百度地图相关用例 |

## 纪律

这里**不允许出现任何定位表达式**（`By.XPATH`、`By.CSS_SELECTOR`）。
一旦出现，说明有人绕过了页面对象层，框架开始腐化。

正确写法：

```python
def test_route_entry_available(self, driver):
    page = BaiduMapPage(driver).open().dismiss_popup()
    assert page.has_route_entry(), "首页未找到【路线】入口"
```

## 用例分级

在 `pytest.ini` 中注册，运行时用 `pytest -m <marker>` 筛选：

| marker | 用途 |
| :--- | :--- |
| `smoke` | 核心主流程，每次提交都跑 |
| `regression` | 全量回归，每日构建跑 |
| `p0` | 致命级，失败必须阻断发布 |

