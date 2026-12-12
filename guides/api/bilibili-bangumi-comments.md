# 如何按单集整理 B 站番剧评论

TalenLabs · 2026 年 12 月 12 日

单集评论使用单集编号，不应把季度编号直接传入。给每条评论附单集信息和返回页，页内的剧透或角色讨论另做标签。

## 准备一条输入

用剧集编号查看番剧评论正文、作者和点赞数。

| 输入名 | 用途 | 传值要求 |
| --- | --- | --- |
| `ep_id` | 分集链接中ep后的数字 | 必填 |
| `mode` | 排序：3热门，2时间 | 选填，默认 `3` |
| `pagination_str` | 翻页JSON，首页留空 | 选填，默认 `""` |

## 先核对参数

下面这条命令只检查参数格式和当前接口说明。复制运行后，查看 `validation.valid` 和 `status`，再决定是否取业务数据。

```sh
curl -fsS 'https://api.talenlabs.com/api-hub/v1/tools/inspect' \
  -H 'Content-Type: application/json' \
  --data '{"slug":"bilibili-bangumi-comments","input":{"ep_id":359441},"validate":true}'
```

本文给出的输入已向线上参数检查接口提交，返回 `validation.valid = true`。此结果只说明参数通过检查，作品能否读取还取决于来源与权限。

## 读返回时先核对哪些字段

下面的路径出自工具目录已有的字段记录（2026-12-02），`[*]` 表示列表中的一项。实际业务响应以当次来源为准。

| 返回内容 | 来源结果中的路径 |
| --- | --- |
| 回复正文 | `data.replies[*].content.message` |
| 评论编号 | `data.replies[*].rpid_str` |
| 作者昵称 | `data.replies[*].member.uname` |

## 正式调用和验收

正式路由为 `POST /api-hub/v1/tools/bilibili-bangumi-comments/run`。用自己的服务密钥作为 Bearer 凭据，提交以下请求体。示例将人民币上限设为 0；如果本次报价大于 0，先核对费用，再自行设定愿意承担的单次上限。飞书商品套餐另行计算。

```json
{
  "inputs": {
    "ep_id": 359441
  },
  "max_cny": 0
}
```

一个系列的两集分别取样后，统计结果能按单集拆开，避免把后续剧情提早归到前一集。

[本工具的当前说明与报价](https://api.talenlabs.com/api-hub/tools/bilibili-bangumi-comments) · [接入文档](https://api.talenlabs.com/api-hub/docs)
