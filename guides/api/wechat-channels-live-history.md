# 怎样把视频号历史直播归入场次表

TalenLabs · 2026 年 12 月 12 日

从目标账号的历史直播列表采样，保留场次标识、来源账号和日期。遇到相同标题时先检查开播时间和场次，避免把周期播出的节目合为一场。

## 准备一条输入

查看指定视频号的历史直播，包括直播标题、记录编号和开播时间。

| 输入名 | 用途 | 传值要求 |
| --- | --- | --- |
| `username` | 视频号 finder username（v2_…@finder 格式） | 必填 |
| `last_buffer` | 翻页游标（base64），首页留空 | 选填，默认 `""` |
| `flag` | 拉取标志，默认 12 | 选填，默认 `12` |
| `raw` | 使用已验收的精简结果格式。 | 选填，默认 `false` |

## 先核对参数

下面这条命令只检查参数格式和当前接口说明。复制运行后，查看 `validation.valid` 和 `status`，再决定是否取业务数据。

```sh
curl -fsS 'https://api.talenlabs.com/api-hub/v1/tools/inspect' \
  -H 'Content-Type: application/json' \
  --data '{"slug":"wechat-channels-live-history","input":{"username":"v2_060000231003b20faec8cae1811ac4d5c702ea32b0771737aa785454f7f8177114cc4d248d66@finder","raw":false},"validate":true}'
```

本文给出的输入已向线上参数检查接口提交，返回 `validation.valid = true`。此结果只说明参数通过检查，作品能否读取还取决于来源与权限。

## 读返回时先核对哪些字段

下面的路径出自工具目录已有的字段记录（2026-12-02），`[*]` 表示列表中的一项。实际业务响应以当次来源为准。

| 返回内容 | 来源结果中的路径 |
| --- | --- |
| 标题 | `lives[*].title` |
| 编号 | `lives[*].id` |
| 创建时间戳 | `lives[*].create_time` |

## 正式调用和验收

正式路由为 `POST /api-hub/v1/tools/wechat-channels-live-history/run`。用自己的服务密钥作为 Bearer 凭据，提交以下请求体。示例将人民币上限设为 0；如果本次报价大于 0，先核对费用，再自行设定愿意承担的单次上限。飞书商品套餐另行计算。

```json
{
  "inputs": {
    "username": "v2_060000231003b20faec8cae1811ac4d5c702ea32b0771737aa785454f7f8177114cc4d248d66@finder",
    "raw": false
  },
  "max_cny": 0
}
```

在原数据没给结束时间时，时长先留空。直播场次、预告和公开视频作品分别入表。

[本工具的当前说明与报价](https://api.talenlabs.com/api-hub/tools/wechat-channels-live-history) · [接入文档](https://api.talenlabs.com/api-hub/docs)
