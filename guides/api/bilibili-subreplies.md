# B 站一条主评论下的讨论如何单独导出

TalenLabs · 2026 年 12 月 12 日

在视频编号之外还要记根评论编号。把回复按根评论组织，楼中楼页码单独计算，避免把两个不同楼层的对话混成一个人说的话。

## 准备一条输入

用 BV 号和主评论编号查看楼中楼回复及作者。

| 输入名 | 用途 | 传值要求 |
| --- | --- | --- |
| `bv_id` | 作品id | 必填 |
| `pn` | 页码 | 选填，默认 `1` |
| `rpid` | 回复id | 必填 |

## 先核对参数

下面这条命令只检查参数格式和当前接口说明。复制运行后，查看 `validation.valid` 和 `status`，再决定是否取业务数据。

```sh
curl -fsS 'https://api.talenlabs.com/api-hub/v1/tools/inspect' \
  -H 'Content-Type: application/json' \
  --data '{"slug":"bilibili-subreplies","input":{"bv_id":"BV1M1421t7hT","rpid":"237109455120"},"validate":true}'
```

本文给出的输入已向线上参数检查接口提交，返回 `validation.valid = true`。此结果只说明参数通过检查，作品能否读取还取决于来源与权限。

## 读返回时先核对哪些字段

下面的路径出自工具目录已有的字段记录（2026-12-02），`[*]` 表示列表中的一项。实际业务响应以当次来源为准。

| 返回内容 | 来源结果中的路径 |
| --- | --- |
| 回复正文 | `data.replies[*].content.message` |
| 评论编号 | `data.replies[*].rpid_str` |

## 正式调用和验收

正式路由为 `POST /api-hub/v1/tools/bilibili-subreplies/run`。用自己的服务密钥作为 Bearer 凭据，提交以下请求体。示例将人民币上限设为 0；如果本次报价大于 0，先核对费用，再自行设定愿意承担的单次上限。飞书商品套餐另行计算。

```json
{
  "inputs": {
    "bv_id": "BV1M1421t7hT",
    "rpid": "237109455120"
  },
  "max_cny": 0
}
```

从整理表随便选一条回复，能够回到它所属的视频和父评论。

[本工具的当前说明与报价](https://api.talenlabs.com/api-hub/tools/bilibili-subreplies) · [接入文档](https://api.talenlabs.com/api-hub/docs)
