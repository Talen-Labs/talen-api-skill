# 将视频号合集目录展开为作品清单

TalenLabs · 2026 年 12 月 12 日

先确定合集标识与所属账号，然后逐页收作品。把合集与作品的从属关系作为单独的记录，便于同作品出现在多个专题。

## 准备一条输入

用合集编号查看视频号作品标题、作品编号和互动数据。

| 输入名 | 用途 | 传值要求 |
| --- | --- | --- |
| `topic_id` | 合集 ID（纯数字，来自 fetch_user_collections 的 topic_id） | 必填 |
| `topic` | 合集名（可选，提高命中） | 选填，默认 `""` |
| `username` | 创作者 finder username（可选，提高命中） | 选填，默认 `""` |
| `last_buffer` | 翻页游标（base64），首页留空 | 选填，默认 `""` |
| `topic_type` | 合集类型，默认 16（与 fetch_user_collections 返回的 topic_type 对齐） | 选填，默认 `16` |
| `raw` | 使用已验收的精简结果格式。 | 选填，默认 `false` |

## 先核对参数

下面这条命令只检查参数格式和当前接口说明。复制运行后，查看 `validation.valid` 和 `status`，再决定是否取业务数据。

```sh
curl -fsS 'https://api.talenlabs.com/api-hub/v1/tools/inspect' \
  -H 'Content-Type: application/json' \
  --data '{"slug":"wechat-channels-collection-posts","input":{"topic_id":"14566594323530189083","raw":false},"validate":true}'
```

本文给出的输入已向线上参数检查接口提交，返回 `validation.valid = true`。此结果只说明参数通过检查，作品能否读取还取决于来源与权限。

## 读返回时先核对哪些字段

下面的路径出自工具目录已有的字段记录（2026-12-02），`[*]` 表示列表中的一项。实际业务响应以当次来源为准。

| 返回内容 | 来源结果中的路径 |
| --- | --- |
| 标题 | `videos[*].title` |
| 编号 | `videos[*].id` |

## 正式调用和验收

正式路由为 `POST /api-hub/v1/tools/wechat-channels-collection-posts/run`。用自己的服务密钥作为 Bearer 凭据，提交以下请求体。示例将人民币上限设为 0；如果本次报价大于 0，先核对费用，再自行设定愿意承担的单次上限。飞书商品套餐另行计算。

```json
{
  "inputs": {
    "topic_id": "14566594323530189083",
    "raw": false
  },
  "max_cny": 0
}
```

核对页数、实际唯一作品数和重复条目三个数字，避免把分页大小当合集规模。

[本工具的当前说明与报价](https://api.talenlabs.com/api-hub/tools/wechat-channels-collection-posts) · [接入文档](https://api.talenlabs.com/api-hub/docs)
