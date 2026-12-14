# B 站多 P 视频如何取到指定分集的公开字幕

TalenLabs · 2026 年 12 月 12 日

先在播放器确认目标分集，再保留带分集定位的链接。字幕轨可能因分集不同而不同，记录语种、集序和是否有可读字幕。

> **网页操作**　用[B 站字幕提取](https://api.talenlabs.com/api-hub/video-to-text)读取视频已有的公开字幕。先确认原片有字幕，再检查人名和时间轴。

## 准备一条输入

粘贴 B 站作品链接，提取所选分集的字幕全文和时间轴，优先返回中文。

| 输入名 | 用途 | 传值要求 |
| --- | --- | --- |
| `url` | 支持 BV 号、分享链接和指定分集的链接。 | 必填 |

## 先核对参数

下面这条命令只检查参数格式和当前接口说明。复制运行后，查看 `validation.valid` 和 `status`，再决定是否取业务数据。

```sh
curl -fsS 'https://api.talenlabs.com/api-hub/v1/tools/inspect' \
  -H 'Content-Type: application/json' \
  --data '{"slug":"bilibili-video-subtitle","input":{"url":"https://www.bilibili.com/video/BV1Bz1Yz9EgC/"},"validate":true}'
```

本文给出的输入已向线上参数检查接口提交，返回 `validation.valid = true`。此结果只说明参数通过检查，作品能否读取还取决于来源与权限。

## 把结果放回业务表

抽一段回放并对时间位置；没有公开字幕的分集不能直接声称已经取得口播。

## 正式调用和验收

正式路由为 `POST /api-hub/v1/tools/bilibili-video-subtitle/run`。用自己的服务密钥作为 Bearer 凭据，提交以下请求体。示例将人民币上限设为 0；如果本次报价大于 0，先核对费用，再自行设定愿意承担的单次上限。飞书商品套餐另行计算。

```json
{
  "inputs": {
    "url": "https://www.bilibili.com/video/BV1Bz1Yz9EgC/"
  },
  "max_cny": 0
}
```

[本工具的当前说明与报价](https://api.talenlabs.com/api-hub/tools/bilibili-video-subtitle) · [接入文档](https://api.talenlabs.com/api-hub/docs)
