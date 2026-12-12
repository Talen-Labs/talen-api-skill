# 给抖音热搜榜留快照，找出再次上榜的话题

TalenLabs · 2026 年 12 月 12 日

榜单会变。对同一个榜类分两次采样，保存观察时间、榜名、话题名称和名次。两次都在榜且名次改善，才标“本样本上升”。

## 准备一条输入

把当期热搜词收进每日选题表。

| 输入名 | 用途 | 传值要求 |
| --- | --- | --- |
| `board_type` | 榜单类型 | 选填，默认 `"0"` |
| `board_sub_type` | 榜单子类型 | 选填，默认 `""` |

## 先核对参数

下面这条命令只检查参数格式和当前接口说明。复制运行后，查看 `validation.valid` 和 `status`，再决定是否取业务数据。

```sh
curl -fsS 'https://api.talenlabs.com/api-hub/v1/tools/inspect' \
  -H 'Content-Type: application/json' \
  --data '{"slug":"douyin-trending","input":{"board_type":"0","board_sub_type":""},"validate":true}'
```

本文给出的输入已向线上参数检查接口提交，返回 `validation.valid = true`。此结果只说明参数通过检查，作品能否读取还取决于来源与权限。

## 把结果放回业务表

一个话题上次没出现时写“首次在本样本看到”，不要直接写“首次登上全网热搜”。

## 正式调用和验收

正式路由为 `POST /api-hub/v1/tools/douyin-trending/run`。用自己的服务密钥作为 Bearer 凭据，提交以下请求体。示例将人民币上限设为 0；如果本次报价大于 0，先核对费用，再自行设定愿意承担的单次上限。飞书商品套餐另行计算。

```json
{
  "inputs": {
    "board_type": "0",
    "board_sub_type": ""
  },
  "max_cny": 0
}
```

[本工具的当前说明与报价](https://api.talenlabs.com/api-hub/tools/douyin-trending) · [接入文档](https://api.talenlabs.com/api-hub/docs)
