# 怎样把 B 站热搜词做成可回查的选题日历

TalenLabs · 2026 年 12 月 12 日

取词时记录实际观察时间、原词和榜内次序。同义词可加人工主题标签，但不能覆盖原始写法，否则第二天很难还原当时的榜。

## 准备一条输入

查看 B站实时热搜词、展示名称和热度。

| 输入名 | 用途 | 传值要求 |
| --- | --- | --- |
| `limit` | 返回数量 | 必填 |

## 先核对参数

下面这条命令只检查参数格式和当前接口说明。复制运行后，查看 `validation.valid` 和 `status`，再决定是否取业务数据。

```sh
curl -fsS 'https://api.talenlabs.com/api-hub/v1/tools/inspect' \
  -H 'Content-Type: application/json' \
  --data '{"slug":"bilibili-hot-search","input":{"limit":"10"},"validate":true}'
```

本文给出的输入已向线上参数检查接口提交，返回 `validation.valid = true`。此结果只说明参数通过检查，作品能否读取还取决于来源与权限。

## 读返回时先核对哪些字段

下面的路径出自工具目录已有的字段记录（2026-12-02），`[*]` 表示列表中的一项。实际业务响应以当次来源为准。

| 返回内容 | 来源结果中的路径 |
| --- | --- |
| 热搜词 | `data.trending.list[*].keyword` |
| 热度 | `data.trending.list[*].heat_score` |

## 正式调用和验收

正式路由为 `POST /api-hub/v1/tools/bilibili-hot-search/run`。用自己的服务密钥作为 Bearer 凭据，提交以下请求体。示例将人民币上限设为 0；如果本次报价大于 0，先核对费用，再自行设定愿意承担的单次上限。飞书商品套餐另行计算。

```json
{
  "inputs": {
    "limit": "10"
  },
  "max_cny": 0
}
```

检查词条表是否还可以按某一时刻的次序完整还原当次返回。

[本工具的当前说明与报价](https://api.talenlabs.com/api-hub/tools/bilibili-hot-search) · [接入文档](https://api.talenlabs.com/api-hub/docs)
