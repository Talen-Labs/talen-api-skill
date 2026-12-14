# 用达人作品列表核对本周新增了哪些投稿

TalenLabs · 2026 年 12 月 12 日

同一达人连续采集时保留页游标、作品编号和发布时间。遇到以前见过的置顶作品时继续看本页，不能把第一条旧作品当成抓完的信号。

> **网页操作**　将抖音作者主页粘贴到[作者作品查询](https://api.talenlabs.com/api-hub/creator-posts)，先导出近期作品，按发布时间核对哪些属于本次观察期。

## 准备一条输入

查看指定账号发布的作品，更新竞品跟踪表。

| 输入名 | 用途 | 传值要求 |
| --- | --- | --- |
| `sec_user_id` | 用户sec_user_id | 必填 |
| `max_cursor` | 最大游标 | 选填，默认 `0` |
| `count` | 每页数量 | 选填，默认 `20` |
| `sort_type` | 排序类型 | 选填，默认 `0` |
| `channel` | 抖音渠道版本 | 选填，默认 `"normal"` |

## 先核对参数

下面这条命令只检查参数格式和当前接口说明。复制运行后，查看 `validation.valid` 和 `status`，再决定是否取业务数据。

```sh
curl -fsS 'https://api.talenlabs.com/api-hub/v1/tools/inspect' \
  -H 'Content-Type: application/json' \
  --data '{"slug":"douyin-user-videos","input":{"sec_user_id":"MS4wLjABAAAANXSltcLCzDGmdNFI2Q_QixVTr67NiYzjKOIP5s03CAE"},"validate":true}'
```

本文给出的输入已向线上参数检查接口提交，返回 `validation.valid = true`。此结果只说明参数通过检查，作品能否读取还取决于来源与权限。

## 把结果放回业务表

更新时间窗口固定后，用作品编号去重，再按发布时间统计本周新增。

## 正式调用和验收

正式路由为 `POST /api-hub/v1/tools/douyin-user-videos/run`。用自己的服务密钥作为 Bearer 凭据，提交以下请求体。示例将人民币上限设为 0；如果本次报价大于 0，先核对费用，再自行设定愿意承担的单次上限。飞书商品套餐另行计算。

```json
{
  "inputs": {
    "sec_user_id": "MS4wLjABAAAANXSltcLCzDGmdNFI2Q_QixVTr67NiYzjKOIP5s03CAE"
  },
  "max_cny": 0
}
```

[本工具的当前说明与报价](https://api.talenlabs.com/api-hub/tools/douyin-user-videos) · [接入文档](https://api.talenlabs.com/api-hub/docs)
