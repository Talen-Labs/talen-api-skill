# 小红书粉丝年龄占比和城市占比能直接相乘吗

TalenLabs · 2026 年 12 月 12 日

想选本地合作博主，常会同时看年龄和城市。先分别读取每个维度与分母。同一个人是否同时满足两项，需要交叉分布；只有两个边际占比时不能直接断定重合人数。

> **网页操作**　打开[小红书粉丝画像](https://api.talenlabs.com/api-hub/creator-audience)查看商业博主的年龄和地域分布。分别记录两组占比，保留各自的统计口径。

## 准备一条输入

按博主查询粉丝年龄、兴趣、城市和设备分布。

| 输入名 | 用途 | 传值要求 |
| --- | --- | --- |
| `user_id` | 博主用户ID | 必填 |

## 先核对参数

下面这条命令只检查参数格式和当前接口说明。复制运行后，查看 `validation.valid` 和 `status`，再决定是否取业务数据。

```sh
curl -fsS 'https://api.talenlabs.com/api-hub/v1/tools/inspect' \
  -H 'Content-Type: application/json' \
  --data '{"slug":"xiaohongshu-fan-profile","input":{"user_id":"5c668b3e0000000012021605"},"validate":true}'
```

本文给出的输入已向线上参数检查接口提交，返回 `validation.valid = true`。此结果只说明参数通过检查，作品能否读取还取决于来源与权限。

## 读返回时先核对哪些字段

下面的路径出自工具目录已有的字段记录（2026-12-02），`[*]` 表示列表中的一项。实际业务响应以当次来源为准。

| 返回内容 | 来源结果中的路径 |
| --- | --- |
| 年龄段 | `data.ages[*].group` |
| 所占比例 | `data.ages[*].percent` |
| 名称 | `data.interests[*].name` |

## 正式调用和验收

正式路由为 `POST /api-hub/v1/tools/xiaohongshu-fan-profile/run`。用自己的服务密钥作为 Bearer 凭据，提交以下请求体。示例将人民币上限设为 0；如果本次报价大于 0，先核对费用，再自行设定愿意承担的单次上限。飞书商品套餐另行计算。

```json
{
  "inputs": {
    "user_id": "5c668b3e0000000012021605"
  },
  "max_cny": 0
}
```

如果报告里写“某城某年龄段占比”，应能指出交叉统计的原始出处。

[本工具的当前说明与报价](https://api.talenlabs.com/api-hub/tools/xiaohongshu-fan-profile) · [接入文档](https://api.talenlabs.com/api-hub/docs)
