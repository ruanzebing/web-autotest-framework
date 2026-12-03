# testdata 测试数据

用例数据与代码分离，**新增用例只改这里**。

| 文件 | 作用 |
| :--- | :--- |
| `baidu_map.yaml` | 百度地图搜索关键字用例数据 |

## 格式

```yaml
cases:
  - id: BD_R002_001
    keyword: 北京
  - id: BD_R002_002
    keyword: 上海
```

`id` 会作为 `parametrize` 的用例 ID 显示在测试报告里，建议按 `<站点>_<需求号>_<序号>` 命名。

