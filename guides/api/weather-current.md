# 怎么让天气数据带上地点和观测时刻

TalenLabs · 2026 年 12 月 12 日

先确定地点或坐标，区分接口查询时刻与来源观测时刻。展示温度时保留返回单位，缺少观测时间就注明缺失。

## 准备一条输入

输入城市、区县或经纬度，获取实时温度、天气、湿度和风速，也可查询未来 5 天的逐 3 小时预报。

| 输入名 | 用途 | 传值要求 |
| --- | --- | --- |
| `place` | 与经纬度二选一。 | 选填 |
| `country` | 与地名一起使用，例如中国 CN。 | 选填 |
| `latitude` | 纬度 | 选填 |
| `longitude` | 经度 | 选填 |
| `mode` | current 为实时天气，forecast 为逐 3 小时预报。 | 选填，默认 `"current"` |

## 先核对参数

下面这条命令只检查参数格式和当前接口说明。复制运行后，查看 `validation.valid` 和 `status`，再决定是否取业务数据。

```sh
curl -fsS 'https://api.talenlabs.com/api-hub/v1/tools/inspect' \
  -H 'Content-Type: application/json' \
  --data '{"slug":"weather-current","input":{"place":"杭州","country":"CN"},"validate":true}'
```

本文给出的输入已向线上参数检查接口提交，返回 `validation.valid = true`。此结果只说明参数通过检查，作品能否读取还取决于来源与权限。

## 把结果放回业务表

将两个地点的结果并排时，各自展示地点与时间。不要把一次查询当作全天预报。

## 正式调用和验收

正式路由为 `POST /api-hub/v1/tools/weather-current/run`。用自己的服务密钥作为 Bearer 凭据，提交以下请求体。示例将人民币上限设为 0；如果本次报价大于 0，先核对费用，再自行设定愿意承担的单次上限。飞书商品套餐另行计算。

```json
{
  "inputs": {
    "place": "杭州",
    "country": "CN"
  },
  "max_cny": 0
}
```

[本工具的当前说明与报价](https://api.talenlabs.com/api-hub/tools/weather-current) · [接入文档](https://api.talenlabs.com/api-hub/docs)
