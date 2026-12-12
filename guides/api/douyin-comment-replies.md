# 怎么取抖音指定评论下面的回复

TalenLabs · 2026 年 12 月 12 日

回复属于某条父评论。输入时同时保留作品编号和父评论编号，展开前核对二者来自同一作品。结果入表时每行写回父评论键。

## 准备一条输入

针对重点评论展开对话，补足讨论上下文。

| 输入名 | 用途 | 传值要求 |
| --- | --- | --- |
| `item_id` | 作品id | 必填 |
| `comment_id` | 评论id | 必填 |
| `cursor` | 游标 | 选填，默认 `0` |
| `count` | 数量 | 选填，默认 `20` |

## 先核对参数

下面这条命令只检查参数格式和当前接口说明。复制运行后，查看 `validation.valid` 和 `status`，再决定是否取业务数据。

```sh
curl -fsS 'https://api.talenlabs.com/api-hub/v1/tools/inspect' \
  -H 'Content-Type: application/json' \
  --data '{"slug":"douyin-comment-replies","input":{"item_id":"7354666303006723354","comment_id":"7354669356632638218"},"validate":true}'
```

本文给出的输入已向线上参数检查接口提交，返回 `validation.valid = true`。此结果只说明参数通过检查，作品能否读取还取决于来源与权限。

## 把结果放回业务表

找两条相似的父评论做对照，它们的回复不会因为正文相像就被合并。

## 正式调用和验收

正式路由为 `POST /api-hub/v1/tools/douyin-comment-replies/run`。用自己的服务密钥作为 Bearer 凭据，提交以下请求体。示例将人民币上限设为 0；如果本次报价大于 0，先核对费用，再自行设定愿意承担的单次上限。飞书商品套餐另行计算。

```json
{
  "inputs": {
    "item_id": "7354666303006723354",
    "comment_id": "7354669356632638218"
  },
  "max_cny": 0
}
```

[本工具的当前说明与报价](https://api.talenlabs.com/api-hub/tools/douyin-comment-replies) · [接入文档](https://api.talenlabs.com/api-hub/docs)
