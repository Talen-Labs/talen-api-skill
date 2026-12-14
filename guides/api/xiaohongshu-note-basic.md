# 一篇小红书笔记的点赞和收藏怎样分列归档

TalenLabs · 2026 年 12 月 12 日

从笔记标识开始，分栏保留点赞、收藏及采集时间。收藏更多可能提示资料价值，但仅靠两个计数无法判断具体原因。

> **网页操作**　把小红书笔记链接粘贴到[作品数据查询](https://api.talenlabs.com/api-hub/post-data)，先核对笔记标题与公开互动指标。未返回的值请留空。

## 准备一条输入

按笔记编号读取标题或文案、作者，以及蒲公英返回的阅读、点赞、收藏、评论和分享数。短视频基础数据获取捷径可直接粘贴分享链接。

| 输入名 | 用途 | 传值要求 |
| --- | --- | --- |
| `note_id` | 公开笔记链接中的 24 位笔记编号 | 必填 |

## 先核对参数

下面这条命令只检查参数格式和当前接口说明。复制运行后，查看 `validation.valid` 和 `status`，再决定是否取业务数据。

```sh
curl -fsS 'https://api.talenlabs.com/api-hub/v1/tools/inspect' \
  -H 'Content-Type: application/json' \
  --data '{"slug":"xiaohongshu-note-basic","input":{"note_id":"64f55b55000000001f03be6d"},"validate":true}'
```

本文给出的输入已向线上参数检查接口提交，返回 `validation.valid = true`。此结果只说明参数通过检查，作品能否读取还取决于来源与权限。

## 读返回时先核对哪些字段

下面的路径出自工具目录已有的字段记录（2026-12-03），`[*]` 表示列表中的一项。实际业务响应以当次来源为准。

| 返回内容 | 来源结果中的路径 |
| --- | --- |
| 点赞数 | `data.likeNum` |
| 收藏数 | `data.favNum` |
| 评论数 | `data.cmtNum` |
| 分享数 | `data.shareNum` |
| 阅读数 | `data.readNum` |

## 正式调用和验收

正式路由为 `POST /api-hub/v1/tools/xiaohongshu-note-basic/run`。用自己的服务密钥作为 Bearer 凭据，提交以下请求体。示例将人民币上限设为 0；如果本次报价大于 0，先核对费用，再自行设定愿意承担的单次上限。飞书商品套餐另行计算。

```json
{
  "inputs": {
    "note_id": "64f55b55000000001f03be6d"
  },
  "max_cny": 0
}
```

读取时区分“字段存在且为0”和“字段没有返回”。缺字段的笔记不参与两数比值。

[本工具的当前说明与报价](https://api.talenlabs.com/api-hub/tools/xiaohongshu-note-basic) · [接入文档](https://api.talenlabs.com/api-hub/docs)
