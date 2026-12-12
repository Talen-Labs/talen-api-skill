# 如何区分两个同名的小红书博主

TalenLabs · 2026 年 12 月 12 日

合作候选表保留公开主页、用户标识和展示名。先用用户标识确认对象，核对主页公开信息，再补充介绍。昵称相似只作为人工复核信号。

## 准备一条输入

整理博主简介和主页资料，建立品牌合作名单。

| 输入名 | 用途 | 传值要求 |
| --- | --- | --- |
| `user_id` | 用户ID | 选填，默认 `""` |
| `share_text` | 分享链接，支持xiaohongshu.com/xhslink.com/xhslink.cn | 选填，默认 `""` |

## 先核对参数

下面这条命令只检查参数格式和当前接口说明。复制运行后，查看 `validation.valid` 和 `status`，再决定是否取业务数据。

```sh
curl -fsS 'https://api.talenlabs.com/api-hub/v1/tools/inspect' \
  -H 'Content-Type: application/json' \
  --data '{"slug":"xiaohongshu-profile","input":{"user_id":"61b46d790000000010008153"},"validate":true}'
```

本文给出的输入已向线上参数检查接口提交，返回 `validation.valid = true`。此结果只说明参数通过检查，作品能否读取还取决于来源与权限。

## 把结果放回业务表

同名不同标识保留两行；同一标识改名后可以查回之前的记录。

## 正式调用和验收

正式路由为 `POST /api-hub/v1/tools/xiaohongshu-profile/run`。用自己的服务密钥作为 Bearer 凭据，提交以下请求体。示例将人民币上限设为 0；如果本次报价大于 0，先核对费用，再自行设定愿意承担的单次上限。飞书商品套餐另行计算。

```json
{
  "inputs": {
    "user_id": "61b46d790000000010008153"
  },
  "max_cny": 0
}
```

[本工具的当前说明与报价](https://api.talenlabs.com/api-hub/tools/xiaohongshu-profile) · [接入文档](https://api.talenlabs.com/api-hub/docs)
