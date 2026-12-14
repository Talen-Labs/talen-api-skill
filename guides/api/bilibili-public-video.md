# 不用 API Key 怎样确认 B 站返回的是目标作品

TalenLabs · 2026 年 12 月 12 日

把 BV 号作为输入，先从返回读作品编号、标题与原始来源，再读取播放等指标。用不同写法的同一链接核对是否指向同一作品。

> **网页操作**　打开[B 站作品数据查询](https://api.talenlabs.com/api-hub/post-data)，输入 BV 号就能查看公开的播放量、点赞数和评论数。记得标注这次查看的时间。

## 准备一条输入

粘贴 B 站视频链接、BV 号或 av 号，免费读取标题、UP 主和公开互动数据。

| 输入名 | 用途 | 传值要求 |
| --- | --- | --- |
| `url` | 支持 B 站视频网址、b23.tv 短链接、BV 号和 av 号。 | 必填 |

## 先核对参数

下面这条命令只检查参数格式和当前接口说明。复制运行后，查看 `validation.valid` 和 `status`，再决定是否取业务数据。

```sh
curl -fsS 'https://api.talenlabs.com/api-hub/v1/tools/inspect' \
  -H 'Content-Type: application/json' \
  --data '{"slug":"bilibili-public-video","input":{"url":"BV1Bz1Yz9EgC"},"validate":true}'
```

本文给出的输入已向线上参数检查接口提交，返回 `validation.valid = true`。此结果只说明参数通过检查，作品能否读取还取决于来源与权限。

## 把结果放回业务表

起码命中编号、标题两项再保存；如返回了别的作品，终止该行处理而非继续填数。

## 免密钥直接查询

只需要公开视频详情时，专用公开入口允许直接发送 BV 号或作品链接，无须登录。以下请求会读取作品数据。

```sh
curl -fsS https://api.talenlabs.com/api-hub/v1/social/bilibili/public-video -H 'Content-Type: application/json' --data '{"url":"BV1Bz1Yz9EgC"}'
```

[实测响应与采集时间](https://api.talenlabs.com/guides/bilibili-public-video/)

## 通过统一运行入口调用

正式路由为 `POST /api-hub/v1/tools/bilibili-public-video/run`。用自己的服务密钥作为 Bearer 凭据，提交以下请求体。示例将人民币上限设为 0；如果本次报价大于 0，先核对费用，再自行设定愿意承担的单次上限。飞书商品套餐另行计算。

```json
{
  "inputs": {
    "url": "BV1Bz1Yz9EgC"
  },
  "max_cny": 0
}
```

[本工具的当前说明与报价](https://api.talenlabs.com/api-hub/tools/bilibili-public-video) · [接入文档](https://api.talenlabs.com/api-hub/docs)
