# 怎样把抖音弹幕整理成片段反馈

TalenLabs · 2026 年 12 月 12 日

弹幕与视频片段关联时，先确认返回中是否真的有播放位置以及单位。保留原句和作品编号；没有时间信息的弹幕可以做主题统计，但不要硬贴到某一秒。

## 准备一条输入

按作品编号查询抖音弹幕文字、弹幕编号和视频内出现的位置。

| 输入名 | 用途 | 传值要求 |
| --- | --- | --- |
| `item_id` | 作品ID | 必填 |
| `count` | 每页数量 | 选填，默认 `20` |
| `offset` | 偏移量 | 选填，默认 `0` |
| `order_type` | 排序类型 | 选填，默认 `1` |
| `is_blocked` | 是否被屏蔽 | 选填，默认 `false` |

## 先核对参数

下面这条命令只检查参数格式和当前接口说明。复制运行后，查看 `validation.valid` 和 `status`，再决定是否取业务数据。

```sh
curl -fsS 'https://api.talenlabs.com/api-hub/v1/tools/inspect' \
  -H 'Content-Type: application/json' \
  --data '{"slug":"douyin-danmaku","input":{"item_id":"7545659154417896746"},"validate":true}'
```

本文给出的输入已向线上参数检查接口提交，返回 `validation.valid = true`。此结果只说明参数通过检查，作品能否读取还取决于来源与权限。

## 读返回时先核对哪些字段

下面的路径出自工具目录已有的字段记录（2026-12-02），`[*]` 表示列表中的一项。实际业务响应以当次来源为准。

| 返回内容 | 来源结果中的路径 |
| --- | --- |
| 正文 | `danmaku_list[*].text` |
| 弹幕编号 | `danmaku_list[*].danmaku_id` |
| 弹幕出现位置（毫秒） | `danmaku_list[*].offset_time` |

## 正式调用和验收

正式路由为 `POST /api-hub/v1/tools/douyin-danmaku/run`。用自己的服务密钥作为 Bearer 凭据，提交以下请求体。示例将人民币上限设为 0；如果本次报价大于 0，先核对费用，再自行设定愿意承担的单次上限。飞书商品套餐另行计算。

```json
{
  "inputs": {
    "item_id": "7545659154417896746"
  },
  "max_cny": 0
}
```

抽一条带时间信息的记录回看对应片段，确认它说的是画面还是泛泛的感想。

[本工具的当前说明与报价](https://api.talenlabs.com/api-hub/tools/douyin-danmaku) · [接入文档](https://api.talenlabs.com/api-hub/docs)
