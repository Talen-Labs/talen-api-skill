# 按账号整理视频号作品，怎样保留分页断点

TalenLabs · 2026 年 12 月 12 日

用账号标识建任务，分页后先保存作品，再保存下一页位置。中断时从最近一次已落盘的页继续，重叠作品用编号合并。

> **网页操作**　如果手里只有一条视频号作品链接，可用[作者作品查询](https://api.talenlabs.com/api-hub/creator-posts)查看该作者近期作品。按页保存断点时仍用下方接口。

## 准备一条输入

跟踪指定视频号的发帖内容。

| 输入名 | 用途 | 传值要求 |
| --- | --- | --- |
| `username` | 视频号 finder username（v2_…@finder 格式） | 必填 |
| `last_buffer` | 翻页游标（base64），首页留空 | 选填，默认 `""` |
| `raw` | True=原始响应；False=精简解析结构（推荐做媒体下载） | 选填，默认 `true` |

## 先核对参数

下面这条命令只检查参数格式和当前接口说明。复制运行后，查看 `validation.valid` 和 `status`，再决定是否取业务数据。

```sh
curl -fsS 'https://api.talenlabs.com/api-hub/v1/tools/inspect' \
  -H 'Content-Type: application/json' \
  --data '{"slug":"wechat-channels-user-videos","input":{"username":"v2_060000231003b20faec8c6e4811dc1d4c602ee30b0771bbcf220c67926bb76ab7702ac335a53@finder","raw":false},"validate":true}'
```

本文给出的输入已向线上参数检查接口提交，返回 `validation.valid = true`。此结果只说明参数通过检查，作品能否读取还取决于来源与权限。

## 把结果放回业务表

重复导入上一页后，唯一作品数量不增加，最新观察时间可以更新。

## 正式调用和验收

正式路由为 `POST /api-hub/v1/tools/wechat-channels-user-videos/run`。用自己的服务密钥作为 Bearer 凭据，提交以下请求体。示例将人民币上限设为 0；如果本次报价大于 0，先核对费用，再自行设定愿意承担的单次上限。飞书商品套餐另行计算。

```json
{
  "inputs": {
    "username": "v2_060000231003b20faec8c6e4811dc1d4c602ee30b0771bbcf220c67926bb76ab7702ac335a53@finder",
    "raw": false
  },
  "max_cny": 0
}
```

[本工具的当前说明与报价](https://api.talenlabs.com/api-hub/tools/wechat-channels-user-videos) · [接入文档](https://api.talenlabs.com/api-hub/docs)
