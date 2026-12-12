# B 站热门榜连续两页怎样合并

TalenLabs · 2026 年 12 月 12 日

榜单会在两次请求之间变化，分别保存请求页码与取样时间。按视频编号合并，名次记录保留“哪次观察看到的位置”。

## 准备一条输入

浏览当前热门作品，发现跨品类选题。

| 输入名 | 用途 | 传值要求 |
| --- | --- | --- |
| `pn` | 页码 | 选填，默认 `1` |

## 先核对参数

下面这条命令只检查参数格式和当前接口说明。复制运行后，查看 `validation.valid` 和 `status`，再决定是否取业务数据。

```sh
curl -fsS 'https://api.talenlabs.com/api-hub/v1/tools/inspect' \
  -H 'Content-Type: application/json' \
  --data '{"slug":"bilibili-popular","input":{"pn":1},"validate":true}'
```

本文给出的输入已向线上参数检查接口提交，返回 `validation.valid = true`。此结果只说明参数通过检查，作品能否读取还取决于来源与权限。

## 把结果放回业务表

若第二页又出现第一页的一条作品，保留一次作品记录、两次观察记录。

## 正式调用和验收

正式路由为 `POST /api-hub/v1/tools/bilibili-popular/run`。用自己的服务密钥作为 Bearer 凭据，提交以下请求体。示例将人民币上限设为 0；如果本次报价大于 0，先核对费用，再自行设定愿意承担的单次上限。飞书商品套餐另行计算。

```json
{
  "inputs": {
    "pn": 1
  },
  "max_cny": 0
}
```

[本工具的当前说明与报价](https://api.talenlabs.com/api-hub/tools/bilibili-popular) · [接入文档](https://api.talenlabs.com/api-hub/docs)
