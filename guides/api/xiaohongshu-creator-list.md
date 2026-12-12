# 怎样把小红书博主检索结果变成可去重的候选池

TalenLabs · 2026 年 12 月 12 日

每个检索组合单独编号，保存关键词、排序和页码。候选入库用博主编号，共享来源表记录它为何被搜到。

## 准备一条输入

按关键词和排序查找小红书博主，返回昵称、账号编号和粉丝数。

| 输入名 | 用途 | 传值要求 |
| --- | --- | --- |
| `page_num` | 页码，1-250（上游只放出前 5000 条） | 选填，默认 `1` |
| `page_size` | 每页数量，1-20（网页固定 20，建议保持 20） | 选填，默认 `20` |
| `keyword` | 搜索词；空=只筛选不搜索 | 选填，默认 `""` |
| `search_type` | 1=按笔记关键词找博主(默认) 0=按昵称搜 | 选填，默认 `1` |
| `column` | 排序字段，共 34 个，见接口说明的排序字段表 | 选填，默认 `"comprehensiverank"` |
| `sort` | 排序方向 desc/asc | 选填，默认 `"desc"` |
| `brand_user_id` | 品牌方/广告主用户ID，可不填 | 选填 |
| `similar_user_id` | 找相似博主：填一个博主的 userId，返回与他相似的博主，**并且可以叠加下面所有筛选**（这是它与 /get_blogger_similar 的关键区别） | 选填 |
| `similar_word` | 配合 similar_user_id 的博主昵称，仅用于回显、不影响结果 | 选填 |

## 先核对参数

下面这条命令只检查参数格式和当前接口说明。复制运行后，查看 `validation.valid` 和 `status`，再决定是否取业务数据。

```sh
curl -fsS 'https://api.talenlabs.com/api-hub/v1/tools/inspect' \
  -H 'Content-Type: application/json' \
  --data '{"slug":"xiaohongshu-creator-list","input":{"page_num":1,"page_size":20,"keyword":"","search_type":1,"column":"comprehensiverank","sort":"desc"},"validate":true}'
```

本文给出的输入已向线上参数检查接口提交，返回 `validation.valid = true`。此结果只说明参数通过检查，作品能否读取还取决于来源与权限。

## 读返回时先核对哪些字段

下面的路径出自工具目录已有的字段记录（2026-12-02），`[*]` 表示列表中的一项。实际业务响应以当次来源为准。

| 返回内容 | 来源结果中的路径 |
| --- | --- |
| 名称 | `data.kols[*].name` |
| 账号编号 | `data.kols[*].userId` |
| 粉丝数 | `data.kols[*].fansCount` |

## 正式调用和验收

正式路由为 `POST /api-hub/v1/tools/xiaohongshu-creator-list/run`。用自己的服务密钥作为 Bearer 凭据，提交以下请求体。示例将人民币上限设为 0；如果本次报价大于 0，先核对费用，再自行设定愿意承担的单次上限。飞书商品套餐另行计算。

```json
{
  "inputs": {
    "page_num": 1,
    "page_size": 20,
    "keyword": "",
    "search_type": 1,
    "column": "comprehensiverank",
    "sort": "desc"
  },
  "max_cny": 0
}
```

第二个关键词命中同一人时，候选数保持不变，发现路径增加一条。

[本工具的当前说明与报价](https://api.talenlabs.com/api-hub/tools/xiaohongshu-creator-list) · [接入文档](https://api.talenlabs.com/api-hub/docs)
