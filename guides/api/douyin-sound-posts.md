# 用同款音乐找视频时，如何比较不同拍法

TalenLabs · 2026 年 12 月 12 日

以同一音乐编号限定样本，保存作品编号和来源页，再人工标注画面、转场与首句。这样可把配乐因素固定下来观察做法差异。

## 准备一条输入

查询使用同一首抖音音乐的作品，返回作品编号、文案和作者。

| 输入名 | 用途 | 传值要求 |
| --- | --- | --- |
| `music_id` | 音乐id | 必填 |
| `cursor` | 游标 | 选填，默认 `0` |
| `count` | 数量 | 选填，默认 `10` |

## 先核对参数

下面这条命令只检查参数格式和当前接口说明。复制运行后，查看 `validation.valid` 和 `status`，再决定是否取业务数据。

```sh
curl -fsS 'https://api.talenlabs.com/api-hub/v1/tools/inspect' \
  -H 'Content-Type: application/json' \
  --data '{"slug":"douyin-sound-posts","input":{"music_id":"7136850194742315016"},"validate":true}'
```

本文给出的输入已向线上参数检查接口提交，返回 `validation.valid = true`。此结果只说明参数通过检查，作品能否读取还取决于来源与权限。

## 读返回时先核对哪些字段

下面的路径出自工具目录已有的字段记录（2026-12-02），`[*]` 表示列表中的一项。实际业务响应以当次来源为准。

| 返回内容 | 来源结果中的路径 |
| --- | --- |
| 作品编号 | `aweme_list[*].aweme_id` |
| 作品文案 | `aweme_list[*].desc` |
| 作者昵称 | `aweme_list[*].author.nickname` |

## 正式调用和验收

正式路由为 `POST /api-hub/v1/tools/douyin-sound-posts/run`。用自己的服务密钥作为 Bearer 凭据，提交以下请求体。示例将人民币上限设为 0；如果本次报价大于 0，先核对费用，再自行设定愿意承担的单次上限。飞书商品套餐另行计算。

```json
{
  "inputs": {
    "music_id": "7136850194742315016"
  },
  "max_cny": 0
}
```

样本表每行能回到公开作品；只取一页时别把实际样本数写成使用总人数。

[本工具的当前说明与报价](https://api.talenlabs.com/api-hub/tools/douyin-sound-posts) · [接入文档](https://api.talenlabs.com/api-hub/docs)
