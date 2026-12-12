# B 站综合搜索怎样比较两种排序

TalenLabs · 2026 年 12 月 12 日

比较“默认排序”和另一种文档支持的排序时，只改排序，保持关键词、页码和页大小一致。保留返回位置，分别数两组样本的交集。

## 准备一条输入

按主题寻找测评、教程和相关内容。

| 输入名 | 用途 | 传值要求 |
| --- | --- | --- |
| `keyword` | 搜索关键词 | 必填 |
| `order` | 排序方式 | 必填 |
| `page` | 页码 | 必填 |
| `page_size` | 每页数量 | 必填 |
| `duration` | 时长筛选 | 选填，默认 `0` |
| `pubtime_begin_s` | 开始日期 | 选填，默认 `0` |
| `pubtime_end_s` | 结束日期 | 选填，默认 `0` |

## 先核对参数

下面这条命令只检查参数格式和当前接口说明。复制运行后，查看 `validation.valid` 和 `status`，再决定是否取业务数据。

```sh
curl -fsS 'https://api.talenlabs.com/api-hub/v1/tools/inspect' \
  -H 'Content-Type: application/json' \
  --data '{"slug":"bilibili-search","input":{"keyword":"火影忍者","order":"totalrank","page":1,"page_size":42},"validate":true}'
```

本文给出的输入已向线上参数检查接口提交，返回 `validation.valid = true`。此结果只说明参数通过检查，作品能否读取还取决于来源与权限。

## 把结果放回业务表

交集小表示本次排序选出的内容不同；不能据此断定其中一组代表全站最优内容。

## 正式调用和验收

正式路由为 `POST /api-hub/v1/tools/bilibili-search/run`。用自己的服务密钥作为 Bearer 凭据，提交以下请求体。示例将人民币上限设为 0；如果本次报价大于 0，先核对费用，再自行设定愿意承担的单次上限。飞书商品套餐另行计算。

```json
{
  "inputs": {
    "keyword": "火影忍者",
    "order": "totalrank",
    "page": 1,
    "page_size": 42
  },
  "max_cny": 0
}
```

[本工具的当前说明与报价](https://api.talenlabs.com/api-hub/tools/bilibili-search) · [接入文档](https://api.talenlabs.com/api-hub/docs)
