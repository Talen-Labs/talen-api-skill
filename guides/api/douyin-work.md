# 怎样把一条抖音分享链接登记成可复查的素材

TalenLabs · 2026 年 12 月 12 日

素材同事转来一段分享口令。先把原文保留下来，另设一列存识别后的作品编号。两个人转发同一作品时按编号合并，别因分享短链不同留两份。

> **网页操作**　用[抖音作品数据查询](https://api.talenlabs.com/api-hub/post-data)打开一条公开作品，先核对标题、作者和发布时间，再决定要入库的字段。

## 准备一条输入

贴分享链接，把作品文案、作者和互动数收入素材表。

| 输入名 | 用途 | 传值要求 |
| --- | --- | --- |
| `share_url` | 分享链接 | 必填 |

## 先核对参数

下面这条命令只检查参数格式和当前接口说明。复制运行后，查看 `validation.valid` 和 `status`，再决定是否取业务数据。

```sh
curl -fsS 'https://api.talenlabs.com/api-hub/v1/tools/inspect' \
  -H 'Content-Type: application/json' \
  --data '{"slug":"douyin-work","input":{"share_url":"https://v.douyin.com/e3x2fjE/"},"validate":true}'
```

本文给出的输入已向线上参数检查接口提交，返回 `validation.valid = true`。此结果只说明参数通过检查，作品能否读取还取决于来源与权限。

## 把结果放回业务表

把同一作品填两遍，核对归档表最终只有一个作品键，旁边能找回原始链接。

## 正式调用和验收

正式路由为 `POST /api-hub/v1/tools/douyin-work/run`。用自己的服务密钥作为 Bearer 凭据，提交以下请求体。示例将人民币上限设为 0；如果本次报价大于 0，先核对费用，再自行设定愿意承担的单次上限。飞书商品套餐另行计算。

```json
{
  "inputs": {
    "share_url": "https://v.douyin.com/e3x2fjE/"
  },
  "max_cny": 0
}
```

[本工具的当前说明与报价](https://api.talenlabs.com/api-hub/tools/douyin-work) · [接入文档](https://api.talenlabs.com/api-hub/docs)
