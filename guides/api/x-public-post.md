# 如何核对一条 X 公开帖子的正文和作者

TalenLabs · 2026 年 12 月 12 日

从状态链接提取目标帖子，核对帖子编号和作者标识。正文、被引用帖和媒体链接分别保存，避免把转引的话署名给发布者。

> **网页操作**　在[作品数据查询](https://api.talenlabs.com/api-hub/post-data)里粘贴公开 X 帖子链接，先核对作者和互动数。需要完整正文时，可用下方的 X 帖子接口。

## 准备一条输入

从公开的 X 帖子提取全文、图片、原视频地址和互动数据。支持长帖和指定附件。

| 输入名 | 用途 | 传值要求 |
| --- | --- | --- |
| `url` | 支持 x.com、twitter.com，以及指定第几个视频或图片的分享链接。 | 必填 |

## 先核对参数

下面这条命令只检查参数格式和当前接口说明。复制运行后，查看 `validation.valid` 和 `status`，再决定是否取业务数据。

```sh
curl -fsS 'https://api.talenlabs.com/api-hub/v1/tools/inspect' \
  -H 'Content-Type: application/json' \
  --data '{"slug":"x-public-post","input":{"url":"https://x.com/jack/status/20"},"validate":true}'
```

本文给出的输入已向线上参数检查接口提交，返回 `validation.valid = true`。此结果只说明参数通过检查，作品能否读取还取决于来源与权限。

## 把结果放回业务表

可使用仓库里 jack 的公开示例核对作者和正文。遇到删除或受限状态保留失败说明。

## 正式调用和验收

正式路由为 `POST /api-hub/v1/tools/x-public-post/run`。用自己的服务密钥作为 Bearer 凭据，提交以下请求体。示例将人民币上限设为 0；如果本次报价大于 0，先核对费用，再自行设定愿意承担的单次上限。飞书商品套餐另行计算。

```json
{
  "inputs": {
    "url": "https://x.com/jack/status/20"
  },
  "max_cny": 0
}
```

[本工具的当前说明与报价](https://api.talenlabs.com/api-hub/tools/x-public-post) · [接入文档](https://api.talenlabs.com/api-hub/docs)
