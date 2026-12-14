# 视频号评论采样怎样接续下一页

TalenLabs · 2026 年 12 月 12 日

给每次观察留作品编号、上页返回的翻页值和本页样本数。翻页状态只给原来的作品使用，遇到空结果先记录实际返回。

> **网页操作**　将视频号作品链接粘贴到[评论导出](https://api.talenlabs.com/api-hub/comment-export)，可把取得的公开一级文字评论保存为 Excel。请同时记录实际条数。

## 准备一条输入

围绕一条作品收集评论，整理受众反馈。

| 输入名 | 用途 | 传值要求 |
| --- | --- | --- |
| `object_id` | 作品 objectId（纯数字） | 选填 |
| `last_buffer` | 翻页游标（base64），首页留空 | 选填，默认 `""` |
| `comment_id` | 展开某条评论的二级回复时传其 commentId（纯数字），首页留空 | 选填，默认 `""` |
| `raw` | True=原始响应；False=精简解析结构 | 选填，默认 `true` |
| `share_url` | 粘贴视频号作品链接，或填写作品编号。 | 选填 |

## 先核对参数

下面这条命令只检查参数格式和当前接口说明。复制运行后，查看 `validation.valid` 和 `status`，再决定是否取业务数据。

```sh
curl -fsS 'https://api.talenlabs.com/api-hub/v1/tools/inspect' \
  -H 'Content-Type: application/json' \
  --data '{"slug":"wechat-channels-comments","input":{"object_id":"14941130915890399732","raw":false},"validate":true}'
```

本文给出的输入已向线上参数检查接口提交，返回 `validation.valid = true`。此结果只说明参数通过检查，作品能否读取还取决于来源与权限。

## 把结果放回业务表

切换作品时清空翻页状态。用两条不同作品测试，第二条从自己的起点查起。

## 正式调用和验收

正式路由为 `POST /api-hub/v1/tools/wechat-channels-comments/run`。用自己的服务密钥作为 Bearer 凭据，提交以下请求体。示例将人民币上限设为 0；如果本次报价大于 0，先核对费用，再自行设定愿意承担的单次上限。飞书商品套餐另行计算。

```json
{
  "inputs": {
    "object_id": "14941130915890399732",
    "raw": false
  },
  "max_cny": 0
}
```

[本工具的当前说明与报价](https://api.talenlabs.com/api-hub/tools/wechat-channels-comments) · [接入文档](https://api.talenlabs.com/api-hub/docs)
