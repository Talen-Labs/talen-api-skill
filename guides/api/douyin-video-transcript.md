# 怎样把抖音视频的口播正文交给脚本编辑

TalenLabs · 2026 年 12 月 12 日

输入公开作品链接，保留原作品编号与转写结果。把平台发布标题、视频里说的话和编辑改写稿放三列，再回听专有名词。

> **网页操作**　打开[抖音视频转文字](https://api.talenlabs.com/api-hub/video-to-text)，粘贴视频分享链接，提取口播文案。可下载 TXT，有时间轴时也可导出 SRT。

## 准备一条输入

粘贴抖音作品链接，识别视频里实际说的话，返回口播文案全文和带时间轴的字幕。

| 输入名 | 用途 | 传值要求 |
| --- | --- | --- |
| `url` | 可粘贴作品链接，或 App 复制的整段分享文字。 | 必填 |

## 先核对参数

下面这条命令只检查参数格式和当前接口说明。复制运行后，查看 `validation.valid` 和 `status`，再决定是否取业务数据。

```sh
curl -fsS 'https://api.talenlabs.com/api-hub/v1/tools/inspect' \
  -H 'Content-Type: application/json' \
  --data '{"slug":"douyin-video-transcript","input":{"url":"https://www.douyin.com/video/7705051067092853233"},"validate":true}'
```

本文给出的输入已向线上参数检查接口提交，返回 `validation.valid = true`。此结果只说明参数通过检查，作品能否读取还取决于来源与权限。

## 把结果放回业务表

挑开头一句和一个数字复听；有字幕时间轴时再核对分段。此页介绍 API，飞书次数包单独核算。

## 正式调用和验收

正式路由为 `POST /api-hub/v1/tools/douyin-video-transcript/run`。用自己的服务密钥作为 Bearer 凭据，提交以下请求体。示例将人民币上限设为 0；如果本次报价大于 0，先核对费用，再自行设定愿意承担的单次上限。飞书商品套餐另行计算。

```json
{
  "inputs": {
    "url": "https://www.douyin.com/video/7705051067092853233"
  },
  "max_cny": 0
}
```

[本工具的当前说明与报价](https://api.talenlabs.com/api-hub/tools/douyin-video-transcript) · [接入文档](https://api.talenlabs.com/api-hub/docs)
