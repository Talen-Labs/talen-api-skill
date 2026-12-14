# 从一页抖音评论整理出观众真正问过的问题

TalenLabs · 2026 年 12 月 12 日

给一条作品建评论表。请求从作品编号开始，原话和概括分两列，相同意思可合成一个问题，但要留对应评论。评论总数只做背景信息。

> **网页操作**　打开[抖音评论导出](https://api.talenlabs.com/api-hub/comment-export)，粘贴作品链接，选择 20、50 或 100 条的导出上限，保存为 Excel。网页只取公开一级文字评论，统计时以实际导出的行数为准。

## 准备一条输入

按作品读取一页评论，收集产品疑问和反馈。

| 输入名 | 用途 | 传值要求 |
| --- | --- | --- |
| `aweme_id` | 作品id | 必填 |
| `cursor` | 游标 | 选填，默认 `0` |
| `count` | 数量 | 选填，默认 `20` |

## 先核对参数

下面这条命令只检查参数格式和当前接口说明。复制运行后，查看 `validation.valid` 和 `status`，再决定是否取业务数据。

```sh
curl -fsS 'https://api.talenlabs.com/api-hub/v1/tools/inspect' \
  -H 'Content-Type: application/json' \
  --data '{"slug":"douyin-comments","input":{"aweme_id":"7448118827402972455"},"validate":true}'
```

本文给出的输入已向线上参数检查接口提交，返回 `validation.valid = true`。此结果只说明参数通过检查，作品能否读取还取决于来源与权限。

## 把结果放回业务表

选一个概括，能定位到这次返回的具体原话。没有翻到的页不计入频次。

## 正式调用和验收

正式路由为 `POST /api-hub/v1/tools/douyin-comments/run`。用自己的服务密钥作为 Bearer 凭据，提交以下请求体。示例将人民币上限设为 0；如果本次报价大于 0，先核对费用，再自行设定愿意承担的单次上限。飞书商品套餐另行计算。

```json
{
  "inputs": {
    "aweme_id": "7448118827402972455"
  },
  "max_cny": 0
}
```

[本工具的当前说明与报价](https://api.talenlabs.com/api-hub/tools/douyin-comments) · [接入文档](https://api.talenlabs.com/api-hub/docs)
