# 怎样为一个抖音话题建立作品样本

TalenLabs · 2026 年 12 月 12 日

同一个词可能对应搜索词、挑战或不同话题页。先核对目标话题编号，按固定排序取一页，保存话题编号与作品编号的关系。

## 准备一条输入

根据话题 ID 收集参与该话题的内容。

| 输入名 | 用途 | 传值要求 |
| --- | --- | --- |
| `ch_id` | 话题id | 必填 |
| `cursor` | 游标 | 选填，默认 `0` |
| `sort_type` | 排序类型 | 选填，默认 `0` |
| `count` | 数量 | 选填，默认 `10` |

## 先核对参数

下面这条命令只检查参数格式和当前接口说明。复制运行后，查看 `validation.valid` 和 `status`，再决定是否取业务数据。

```sh
curl -fsS 'https://api.talenlabs.com/api-hub/v1/tools/inspect' \
  -H 'Content-Type: application/json' \
  --data '{"slug":"douyin-topic-videos","input":{"ch_id":"1575791821492238"},"validate":true}'
```

本文给出的输入已向线上参数检查接口提交，返回 `validation.valid = true`。此结果只说明参数通过检查，作品能否读取还取决于来源与权限。

## 把结果放回业务表

同一作品出现在两个话题时保留两条关系，作品素材本身仍可以只存一份。

## 正式调用和验收

正式路由为 `POST /api-hub/v1/tools/douyin-topic-videos/run`。用自己的服务密钥作为 Bearer 凭据，提交以下请求体。示例将人民币上限设为 0；如果本次报价大于 0，先核对费用，再自行设定愿意承担的单次上限。飞书商品套餐另行计算。

```json
{
  "inputs": {
    "ch_id": "1575791821492238"
  },
  "max_cny": 0
}
```

[本工具的当前说明与报价](https://api.talenlabs.com/api-hub/tools/douyin-topic-videos) · [接入文档](https://api.talenlabs.com/api-hub/docs)
