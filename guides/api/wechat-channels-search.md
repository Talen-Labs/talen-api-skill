# 在视频号按关键词搜作品，怎样避免误把同名账号算进去

TalenLabs · 2026 年 12 月 12 日

先定检索词和排序，保留每项结果的作品标识与作者。需要研究某个账号时再按账号标识过滤，不以标题里出现品牌词判定作者身份。

## 准备一条输入

按词找视频，可按发布时间等条件筛选。

| 输入名 | 用途 | 传值要求 |
| --- | --- | --- |
| `keyword` | 搜索关键词（1-100 字） | 必填 |
| `duration` | 时长档（video 垂类专属）：不限 all/0 / 短(<5min) short/1 / 中(5-10min) medium/2 / 长(20min+) long/3，字符串键或整数均可 | 选填，默认 `"all"` |
| `sort` | 排序：不限(相关性) default/0 / 最新(发布时间降序) latest/1 / 最热(点赞降序) hot/2，字符串键或整数均可 | 选填，默认 `"default"` |
| `publish_time` | 发布时间：不限 all/0 / 最近一天 day/1 / 最近七天 week/2 / 最近半年 half_year/3，字符串键或整数均可 | 选填，默认 `"all"` |
| `offset` | 首页传 0；翻页请用 cursor（只传 offset 无效） | 选填，默认 `0` |
| `cursor` | 翻页游标，用法同综合搜索：首页留空；翻页时把上一页响应返回的 cursor 原样传回 | 选填 |
| `raw` | True=原始搜索响应；False=精简解析结构 | 选填，默认 `true` |

## 先核对参数

下面这条命令只检查参数格式和当前接口说明。复制运行后，查看 `validation.valid` 和 `status`，再决定是否取业务数据。

```sh
curl -fsS 'https://api.talenlabs.com/api-hub/v1/tools/inspect' \
  -H 'Content-Type: application/json' \
  --data '{"slug":"wechat-channels-search","input":{"keyword":"美食","raw":false},"validate":true}'
```

本文给出的输入已向线上参数检查接口提交，返回 `validation.valid = true`。此结果只说明参数通过检查，作品能否读取还取决于来源与权限。

## 把结果放回业务表

抽查命中品牌词的一条结果，分别记录“提到品牌”和“品牌账号发布”。

## 正式调用和验收

正式路由为 `POST /api-hub/v1/tools/wechat-channels-search/run`。用自己的服务密钥作为 Bearer 凭据，提交以下请求体。示例将人民币上限设为 0；如果本次报价大于 0，先核对费用，再自行设定愿意承担的单次上限。飞书商品套餐另行计算。

```json
{
  "inputs": {
    "keyword": "美食",
    "raw": false
  },
  "max_cny": 0
}
```

[本工具的当前说明与报价](https://api.talenlabs.com/api-hub/tools/wechat-channels-search) · [接入文档](https://api.talenlabs.com/api-hub/docs)
