# 天气查询遇到重名城市，如何先做地点消歧

TalenLabs · 2026 年 12 月 12 日

输入地名并限定国家，将候选地名、所属地区和坐标并排列出。请读者或业务表明确选中哪个候选，再发起天气请求。

## 准备一条输入

用中文或英文城市、区县地名查询经纬度，最多返回 5 个匹配地点。

| 输入名 | 用途 | 传值要求 |
| --- | --- | --- |
| `place` | 城市或区县 | 必填 |
| `country` | 例如中国 CN。 | 选填 |
| `limit` | 最多返回地点 | 选填，默认 `5` |

## 先核对参数

下面这条命令只检查参数格式和当前接口说明。复制运行后，查看 `validation.valid` 和 `status`，再决定是否取业务数据。

```sh
curl -fsS 'https://api.talenlabs.com/api-hub/v1/tools/inspect' \
  -H 'Content-Type: application/json' \
  --data '{"slug":"weather-location","input":{"place":"杭州","limit":3},"validate":true}'
```

本文给出的输入已向线上参数检查接口提交，返回 `validation.valid = true`。此结果只说明参数通过检查，作品能否读取还取决于来源与权限。

## 把结果放回业务表

选好地点后用坐标作为定位条件，换语言或换城市拼写不会悄悄指到另一处。

## 正式调用和验收

正式路由为 `POST /api-hub/v1/tools/weather-location/run`。用自己的服务密钥作为 Bearer 凭据，提交以下请求体。示例将人民币上限设为 0；如果本次报价大于 0，先核对费用，再自行设定愿意承担的单次上限。飞书商品套餐另行计算。

```json
{
  "inputs": {
    "place": "杭州",
    "limit": 3
  },
  "max_cny": 0
}
```

[本工具的当前说明与报价](https://api.talenlabs.com/api-hub/tools/weather-location) · [接入文档](https://api.talenlabs.com/api-hub/docs)
