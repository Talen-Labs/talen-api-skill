# 收到 B 站直播间链接后，怎样核对房间资料

TalenLabs · 2026 年 12 月 12 日

输入房间编号，把房间标题、主播标识和观察时间记录在一起。房间存在和它当时正在直播需要各自的证据。

## 准备一条输入

用直播间编号查询房间标题、主播编号和开播状态。

| 输入名 | 用途 | 传值要求 |
| --- | --- | --- |
| `room_id` | 直播间ID | 必填 |

## 先核对参数

下面这条命令只检查参数格式和当前接口说明。复制运行后，查看 `validation.valid` 和 `status`，再决定是否取业务数据。

```sh
curl -fsS 'https://api.talenlabs.com/api-hub/v1/tools/inspect' \
  -H 'Content-Type: application/json' \
  --data '{"slug":"bilibili-live-room","input":{"room_id":"22816111"},"validate":true}'
```

本文给出的输入已向线上参数检查接口提交，返回 `validation.valid = true`。此结果只说明参数通过检查，作品能否读取还取决于来源与权限。

## 读返回时先核对哪些字段

下面的路径出自工具目录已有的字段记录（2026-12-02），`[*]` 表示列表中的一项。实际业务响应以当次来源为准。

| 返回内容 | 来源结果中的路径 |
| --- | --- |
| 标题 | `data.title` |
| 主播编号 | `data.uid` |
| 直播状态码 | `data.live_status` |

## 正式调用和验收

正式路由为 `POST /api-hub/v1/tools/bilibili-live-room/run`。用自己的服务密钥作为 Bearer 凭据，提交以下请求体。示例将人民币上限设为 0；如果本次报价大于 0，先核对费用，再自行设定愿意承担的单次上限。飞书商品套餐另行计算。

```json
{
  "inputs": {
    "room_id": "22816111"
  },
  "max_cny": 0
}
```

只拿到房间资料时就只报告资料；要判断开播状态，应核对对应状态字段和时间。

[本工具的当前说明与报价](https://api.talenlabs.com/api-hub/tools/bilibili-live-room) · [接入文档](https://api.talenlabs.com/api-hub/docs)
