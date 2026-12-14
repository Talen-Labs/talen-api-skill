# 按投稿顺序回看一个 B 站 UP 主最近的作品

TalenLabs · 2026 年 12 月 12 日

从空间链接取得 UID，选择投稿时间排序并明确每页大小。保存 BV 号和发布时间，单独记录置顶或重复条目供人工核对。

> **网页操作**　在[作者作品查询](https://api.talenlabs.com/api-hub/creator-posts)粘贴 UP 主的 B 站空间链接，导出近期作品。核对置顶作品的实际发布日期。

## 准备一条输入

把对标 UP 主的新投稿加入追踪表。

| 输入名 | 用途 | 传值要求 |
| --- | --- | --- |
| `uid` | 用户UID | 必填 |
| `pn` | 页码，最大100 | 选填，默认 `1` |
| `ps` | 每页数量，最大50 | 选填，默认 `25` |
| `order` | 排序方式 | 选填，默认 `"pubdate"` |

## 先核对参数

下面这条命令只检查参数格式和当前接口说明。复制运行后，查看 `validation.valid` 和 `status`，再决定是否取业务数据。

```sh
curl -fsS 'https://api.talenlabs.com/api-hub/v1/tools/inspect' \
  -H 'Content-Type: application/json' \
  --data '{"slug":"bilibili-user-videos","input":{"uid":"245069296","pn":1,"ps":10,"order":"pubdate"},"validate":true}'
```

本文给出的输入已向线上参数检查接口提交，返回 `validation.valid = true`。此结果只说明参数通过检查，作品能否读取还取决于来源与权限。

## 把结果放回业务表

用发布时间排序后检查边界日期，不能拿空间页上“看起来靠前”的位置代替真实发布日期。

## 正式调用和验收

正式路由为 `POST /api-hub/v1/tools/bilibili-user-videos/run`。用自己的服务密钥作为 Bearer 凭据，提交以下请求体。示例将人民币上限设为 0；如果本次报价大于 0，先核对费用，再自行设定愿意承担的单次上限。飞书商品套餐另行计算。

```json
{
  "inputs": {
    "uid": "245069296",
    "pn": 1,
    "ps": 10,
    "order": "pubdate"
  },
  "max_cny": 0
}
```

[本工具的当前说明与报价](https://api.talenlabs.com/api-hub/tools/bilibili-user-videos) · [接入文档](https://api.talenlabs.com/api-hub/docs)
