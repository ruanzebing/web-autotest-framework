# pages/baidu 百度地图页面对象

| 文件 | 作用 |
| :--- | :--- |
| `map_page.py` | `BaiduMapPage`：首页加载、搜索框输入、路线入口、路况面板 |

## 定位策略

定位器来源为实测抓取的页面真实 DOM，每个元素都配了**多套候选**，按序降级：

```python
SEARCH_INPUT = [
    (By.CSS_SELECTOR, "#sole-input"),
    (By.XPATH, "//input[@id='sole-input']"),
    (By.CSS_SELECTOR, ".search-input input"),
]
```

页面改版时，只需在候选列表**最前面**补一条新的，不用改任何逻辑代码。

## 新增站点

新建同级的 `pages/<站点名>/` 目录，继承 `BasePage` 即可，无需改动框架任何代码。

