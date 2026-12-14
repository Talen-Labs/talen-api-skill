# 从 B 站评论区取一页一级评论做主题编码

TalenLabs · 2026 年 12 月 12 日

先选一个 BV 号，把实际读到的每条一级评论标上“提问”“纠错”或“其他”。对多主题评论允许留备注，保留原文供复核。

> **网页操作**　将 B 站视频链接粘贴到[评论导出](https://api.talenlabs.com/api-hub/comment-export)，把拿到的公开一级文字评论下载为 Excel，再逐条标注主题。

## 准备一条输入

整理指定视频的评论，收集观众反馈。

| 输入名 | 用途 | 传值要求 |
| --- | --- | --- |
| `bv_id` | 作品id | 必填 |
| `pn` | 页码 | 选填，默认 `1` |

## 先核对参数

下面这条命令只检查参数格式和当前接口说明。复制运行后，查看 `validation.valid` 和 `status`，再决定是否取业务数据。

```sh
curl -fsS 'https://api.talenlabs.com/api-hub/v1/tools/inspect' \
  -H 'Content-Type: application/json' \
  --data '{"slug":"bilibili-comments","input":{"bv_id":"BV1M1421t7hT"},"validate":true}'
```

本文给出的输入已向线上参数检查接口提交，返回 `validation.valid = true`。此结果只说明参数通过检查，作品能否读取还取决于来源与权限。

## 把结果放回业务表

写报告时注明页码和实际取到的条数，楼中楼另取，不把一级样本当所有讨论。

## 正式调用和验收

正式路由为 `POST /api-hub/v1/tools/bilibili-comments/run`。用自己的服务密钥作为 Bearer 凭据，提交以下请求体。示例将人民币上限设为 0；如果本次报价大于 0，先核对费用，再自行设定愿意承担的单次上限。飞书商品套餐另行计算。

```json
{
  "inputs": {
    "bv_id": "BV1M1421t7hT"
  },
  "max_cny": 0
}
```

[本工具的当前说明与报价](https://api.talenlabs.com/api-hub/tools/bilibili-comments) · [接入文档](https://api.talenlabs.com/api-hub/docs)
