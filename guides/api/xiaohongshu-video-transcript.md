# 怎样区分小红书视频口播与笔记图文文案

TalenLabs · 2026 年 12 月 12 日

先确认输入对应视频笔记。提取声音中的话时保留原链接和文本来源类型；图文笔记正文应走相应的笔记数据渠道。

> **网页操作**　打开[小红书视频转文字](https://api.talenlabs.com/api-hub/video-to-text)并粘贴视频笔记链接，把提取的口播稿与笔记正文分列保存。

## 准备一条输入

粘贴小红书作品链接，识别视频里实际说的话，返回口播文案全文和带时间轴的字幕。

| 输入名 | 用途 | 传值要求 |
| --- | --- | --- |
| `url` | 可粘贴作品链接，或 App 复制的整段分享文字。 | 必填 |

## 先核对参数

下面这条命令只检查参数格式和当前接口说明。复制运行后，查看 `validation.valid` 和 `status`，再决定是否取业务数据。

```sh
curl -fsS 'https://api.talenlabs.com/api-hub/v1/tools/inspect' \
  -H 'Content-Type: application/json' \
  --data '{"slug":"xiaohongshu-video-transcript","input":{"url":"https://www.xiaohongshu.com/explore/64f55b55000000001f03be6d"},"validate":true}'
```

本文给出的输入已向线上参数检查接口提交，返回 `validation.valid = true`。此结果只说明参数通过检查，作品能否读取还取决于来源与权限。

## 把结果放回业务表

纯音乐视频或图文没有可辨人声时，记录原因，不用笔记标题填充转写列。

## 正式调用和验收

正式路由为 `POST /api-hub/v1/tools/xiaohongshu-video-transcript/run`。用自己的服务密钥作为 Bearer 凭据，提交以下请求体。示例将人民币上限设为 0；如果本次报价大于 0，先核对费用，再自行设定愿意承担的单次上限。飞书商品套餐另行计算。

```json
{
  "inputs": {
    "url": "https://www.xiaohongshu.com/explore/64f55b55000000001f03be6d"
  },
  "max_cny": 0
}
```

[本工具的当前说明与报价](https://api.talenlabs.com/api-hub/tools/xiaohongshu-video-transcript) · [接入文档](https://api.talenlabs.com/api-hub/docs)
