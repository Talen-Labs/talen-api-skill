# 凭 B 站 UID 核对 UP 主公开资料

TalenLabs · 2026 年 12 月 12 日

合作对接时先核对空间 UID，再留账号公开名称和资料观察日期。签约信息另外核实，公开资料卡不能替代身份或授权证明。

## 准备一条输入

用 UID 查看 UP 主名称、简介和粉丝数。

| 输入名 | 用途 | 传值要求 |
| --- | --- | --- |
| `user_id` | 用户ID | 必填 |

## 先核对参数

下面这条命令只检查参数格式和当前接口说明。复制运行后，查看 `validation.valid` 和 `status`，再决定是否取业务数据。

```sh
curl -fsS 'https://api.talenlabs.com/api-hub/v1/tools/inspect' \
  -H 'Content-Type: application/json' \
  --data '{"slug":"bilibili-creator-info","input":{"user_id":"203680252"},"validate":true}'
```

本文给出的输入已向线上参数检查接口提交，返回 `validation.valid = true`。此结果只说明参数通过检查，作品能否读取还取决于来源与权限。

## 读返回时先核对哪些字段

下面的路径出自工具目录已有的字段记录（2026-12-02），`[*]` 表示列表中的一项。实际业务响应以当次来源为准。

| 返回内容 | 来源结果中的路径 |
| --- | --- |
| 名称 | `data.card.name` |
| 粉丝数 | `data.card.fans` |

## 正式调用和验收

正式路由为 `POST /api-hub/v1/tools/bilibili-creator-info/run`。用自己的服务密钥作为 Bearer 凭据，提交以下请求体。示例将人民币上限设为 0；如果本次报价大于 0，先核对费用，再自行设定愿意承担的单次上限。飞书商品套餐另行计算。

```json
{
  "inputs": {
    "user_id": "203680252"
  },
  "max_cny": 0
}
```

把已核对的主页链接与 UID 同行放置，其他同事能从资料表跳回原页。

[本工具的当前说明与报价](https://api.talenlabs.com/api-hub/tools/bilibili-creator-info) · [接入文档](https://api.talenlabs.com/api-hub/docs)
