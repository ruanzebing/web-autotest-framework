# tests/baidu 百度地图用例

| 文件 | 覆盖内容 |
| :--- | :--- |
| `test_map_home.py` | 首页加载、搜索框回显、路线入口、路况面板 |

## 用例清单

| 用例 | 验证点 | marker |
| :--- | :--- | :--- |
| `test_home_page_loaded` | 页面标题正确、搜索框存在 | smoke / p0 |
| `test_search_input_keyword` | 输入关键字后正确回显（数据驱动） | smoke |
| `test_route_entry_available` | 路线入口存在且能展开面板 | smoke |
| `test_traffic_panel_open` | 路况按钮可打开实时路况面板 | regression |

新增用例只需在 `testdata/baidu_map.yaml` 追加数据，**无需改动代码**。

