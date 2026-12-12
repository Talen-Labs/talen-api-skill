# 如何判断小红书粉丝趋势图上的断点

TalenLabs · 2026 年 12 月 12 日

先固定增长类型和时间窗口，按原始日期排序。来源缺少某一天时留下空值；把总粉丝数与新增粉丝数放进不同列。

## 准备一条输入

按日期查询小红书博主粉丝数据的变化。

| 输入名 | 用途 | 传值要求 |
| --- | --- | --- |
| `user_id` | 博主用户ID | 必填 |
| `increase_type` | 曲线口径 1=粉丝总量(默认，累计) 2=粉丝增量(每日新增) | 选填，默认 `1` |
| `date_type` | 时间范围 1=近30日(默认) 2=近60日 | 选填，默认 `1` |

## 先核对参数

下面这条命令只检查参数格式和当前接口说明。复制运行后，查看 `validation.valid` 和 `status`，再决定是否取业务数据。

```sh
curl -fsS 'https://api.talenlabs.com/api-hub/v1/tools/inspect' \
  -H 'Content-Type: application/json' \
  --data '{"slug":"xiaohongshu-fan-history","input":{"user_id":"5c668b3e0000000012021605"},"validate":true}'
```

本文给出的输入已向线上参数检查接口提交，返回 `validation.valid = true`。此结果只说明参数通过检查，作品能否读取还取决于来源与权限。

## 读返回时先核对哪些字段

下面的路径出自工具目录已有的字段记录（2026-12-02），`[*]` 表示列表中的一项。实际业务响应以当次来源为准。

| 返回内容 | 来源结果中的路径 |
| --- | --- |
| 统计日期 | `data.list[*].dateKey` |
| 粉丝指标值 | `data.list[*].num` |

## 正式调用和验收

正式路由为 `POST /api-hub/v1/tools/xiaohongshu-fan-history/run`。用自己的服务密钥作为 Bearer 凭据，提交以下请求体。示例将人民币上限设为 0；如果本次报价大于 0，先核对费用，再自行设定愿意承担的单次上限。飞书商品套餐另行计算。

```json
{
  "inputs": {
    "user_id": "5c668b3e0000000012021605"
  },
  "max_cny": 0
}
```

找一段缺少中间日期的样例，趋势图应能看出缺口，且不会出现虚构的单日跌幅。

[本工具的当前说明与报价](https://api.talenlabs.com/api-hub/tools/xiaohongshu-fan-history) · [接入文档](https://api.talenlabs.com/api-hub/docs)
