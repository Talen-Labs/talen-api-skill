# 用抖音关键词搜索建立可复跑的选题样本

TalenLabs · 2026 年 12 月 12 日

研究“咖啡”与“手冲咖啡”时，把每个关键词作为独立搜索。保存排序、时间过滤和第一次返回的搜索标识。后续换词时从第一页开始，否则样本边界会混在一起。

## 准备一条输入

输入行业词或产品名，建立对标作品清单。

| 输入名 | 用途 | 传值要求 |
| --- | --- | --- |
| `keyword` | 关键词 | 选填，默认 `"猫咪"` |
| `cursor` | 偏移游标，用于翻页，从上一次请求返回的响应中获取 | 选填，默认 `0` |
| `sort_type` | 排序方式：0=综合排序 1=最多点赞 2=最新发布 | 选填，默认 `"0"` |
| `publish_time` | 发布时间筛选：0=不限 1=最近一天 7=最近一周 180=最近半年 | 选填，默认 `"0"` |
| `filter_duration` | 视频时长过滤：0=不限 0-1=一分钟以内 1-5=一到五分钟 5-10000=五分钟以上 | 选填，默认 `"0"` |
| `content_type` | 内容类型：0=不限 1=视频 2=图片 3=文章 | 选填，默认 `"0"` |
| `search_id` | 搜索ID，用于翻页，从上一次请求返回的响应中获取 | 选填，默认 `""` |
| `backtrace` | 翻页回溯标识，用于翻页，从上一次请求返回的响应中获取 | 选填，默认 `""` |

## 先核对参数

下面这条命令只检查参数格式和当前接口说明。复制运行后，查看 `validation.valid` 和 `status`，再决定是否取业务数据。

```sh
curl -fsS 'https://api.talenlabs.com/api-hub/v1/tools/inspect' \
  -H 'Content-Type: application/json' \
  --data '{"slug":"douyin-search","input":{"keyword":"咖啡"},"validate":true}'
```

本文给出的输入已向线上参数检查接口提交，返回 `validation.valid = true`。此结果只说明参数通过检查，作品能否读取还取决于来源与权限。

## 把结果放回业务表

挑两条结果打开作品，核对是不是你要研究的主题。在样本表上写明搜索条件，不把搜索结果当全平台作品数。

## 正式调用和验收

正式路由为 `POST /api-hub/v1/tools/douyin-search/run`。用自己的服务密钥作为 Bearer 凭据，提交以下请求体。示例将人民币上限设为 0；如果本次报价大于 0，先核对费用，再自行设定愿意承担的单次上限。飞书商品套餐另行计算。

```json
{
  "inputs": {
    "keyword": "咖啡"
  },
  "max_cny": 0
}
```

[本工具的当前说明与报价](https://api.talenlabs.com/api-hub/tools/douyin-search) · [接入文档](https://api.talenlabs.com/api-hub/docs)
