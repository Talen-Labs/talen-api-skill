# 给 B 站素材卡保留来源与作品身份

TalenLabs · 2026 年 12 月 12 日

一次归档要能回答“这张卡指的是哪条视频”。标题会改，先保存原链接和作品编号，再保存标题、作者与公开指标。另设采集时间便于回看。

> **网页操作**　在[作品数据查询](https://api.talenlabs.com/api-hub/post-data)里粘贴 B 站视频链接或 BV 号，先核对标题和 UP 主，再把原链接与查询时间一起记到素材卡上。

## 准备一条输入

从视频链接整理单条视频资料。

| 输入名 | 用途 | 传值要求 |
| --- | --- | --- |
| `url` | 视频链接 | 必填 |

## 先核对参数

下面这条命令只检查参数格式和当前接口说明。复制运行后，查看 `validation.valid` 和 `status`，再决定是否取业务数据。

```sh
curl -fsS 'https://api.talenlabs.com/api-hub/v1/tools/inspect' \
  -H 'Content-Type: application/json' \
  --data '{"slug":"bilibili-video","input":{"url":"https://www.bilibili.com/video/BV1S5uKzzE4r"},"validate":true}'
```

本文给出的输入已向线上参数检查接口提交，返回 `validation.valid = true`。此结果只说明参数通过检查，作品能否读取还取决于来源与权限。

## 把结果放回业务表

拿一个带分享参数和一个不带参数的同作品链接，人工核对它们对应的 BV 号。

## 正式调用和验收

正式路由为 `POST /api-hub/v1/tools/bilibili-video/run`。用自己的服务密钥作为 Bearer 凭据，提交以下请求体。示例将人民币上限设为 0；如果本次报价大于 0，先核对费用，再自行设定愿意承担的单次上限。飞书商品套餐另行计算。

```json
{
  "inputs": {
    "url": "https://www.bilibili.com/video/BV1S5uKzzE4r"
  },
  "max_cny": 0
}
```

[本工具的当前说明与报价](https://api.talenlabs.com/api-hub/tools/bilibili-video) · [接入文档](https://api.talenlabs.com/api-hub/docs)
