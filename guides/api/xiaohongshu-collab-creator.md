# 合作前怎样建一张小红书博主核对卡

TalenLabs · 2026 年 12 月 12 日

用平台用户标识拉取公开合作资料。把展示名、公开指标、采集日期与商务人员的判断分开存。资料变化时添加新观察，保留当时的筛选依据。

> **网页操作**　确认博主身份后，在[小红书达人报价](https://api.talenlabs.com/api-hub/creator-rates)分别查看图文与视频参考价，再用[粉丝画像](https://api.talenlabs.com/api-hub/creator-audience)核对目标受众。两项均面向已开通商业合作的博主。

## 准备一条输入

用账号编号查询小红书博主的合作资料、粉丝数和内容标签。

| 输入名 | 用途 | 传值要求 |
| --- | --- | --- |
| `user_id` | 博主用户ID | 必填 |

## 先核对参数

下面这条命令只检查参数格式和当前接口说明。复制运行后，查看 `validation.valid` 和 `status`，再决定是否取业务数据。

```sh
curl -fsS 'https://api.talenlabs.com/api-hub/v1/tools/inspect' \
  -H 'Content-Type: application/json' \
  --data '{"slug":"xiaohongshu-collab-creator","input":{"user_id":"5c668b3e0000000012021605"},"validate":true}'
```

本文给出的输入已向线上参数检查接口提交，返回 `validation.valid = true`。此结果只说明参数通过检查，作品能否读取还取决于来源与权限。

## 读返回时先核对哪些字段

下面的路径出自工具目录已有的字段记录（2026-12-02），`[*]` 表示列表中的一项。实际业务响应以当次来源为准。

| 返回内容 | 来源结果中的路径 |
| --- | --- |
| 名称 | `data.name` |
| 粉丝数 | `data.fansCount` |

## 正式调用和验收

正式路由为 `POST /api-hub/v1/tools/xiaohongshu-collab-creator/run`。用自己的服务密钥作为 Bearer 凭据，提交以下请求体。示例将人民币上限设为 0；如果本次报价大于 0，先核对费用，再自行设定愿意承担的单次上限。飞书商品套餐另行计算。

```json
{
  "inputs": {
    "user_id": "5c668b3e0000000012021605"
  },
  "max_cny": 0
}
```

公开账号资料支持筛选候选；实际报价、档期和授权需对应的确认记录。

[本工具的当前说明与报价](https://api.talenlabs.com/api-hub/tools/xiaohongshu-collab-creator) · [接入文档](https://api.talenlabs.com/api-hub/docs)
