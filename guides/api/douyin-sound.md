# 抖音同名配乐怎样确认用的是哪一首

TalenLabs · 2026 年 12 月 12 日

拿音乐编号查公开资料，记录显示标题和返回的其他辨认信息。仅靠标题容易把同名作品、剪辑版与原声混在一起。

## 准备一条输入

用音乐编号查看抖音音乐名称、作者、时长和使用人数。

| 输入名 | 用途 | 传值要求 |
| --- | --- | --- |
| `music_id` | 音乐id | 必填 |

## 先核对参数

下面这条命令只检查参数格式和当前接口说明。复制运行后，查看 `validation.valid` 和 `status`，再决定是否取业务数据。

```sh
curl -fsS 'https://api.talenlabs.com/api-hub/v1/tools/inspect' \
  -H 'Content-Type: application/json' \
  --data '{"slug":"douyin-sound","input":{"music_id":"7136850194742315016"},"validate":true}'
```

本文给出的输入已向线上参数检查接口提交，返回 `validation.valid = true`。此结果只说明参数通过检查，作品能否读取还取决于来源与权限。

## 读返回时先核对哪些字段

下面的路径出自工具目录已有的字段记录（2026-12-02），`[*]` 表示列表中的一项。实际业务响应以当次来源为准。

| 返回内容 | 来源结果中的路径 |
| --- | --- |
| 标题 | `music_info.title` |
| 时长（秒） | `music_info.duration` |

## 正式调用和验收

正式路由为 `POST /api-hub/v1/tools/douyin-sound/run`。用自己的服务密钥作为 Bearer 凭据，提交以下请求体。示例将人民币上限设为 0；如果本次报价大于 0，先核对费用，再自行设定愿意承担的单次上限。飞书商品套餐另行计算。

```json
{
  "inputs": {
    "music_id": "7136850194742315016"
  },
  "max_cny": 0
}
```

给两个名字相近的条目手工核对编号。查到资料不等于取得音频再利用授权。

[本工具的当前说明与报价](https://api.talenlabs.com/api-hub/tools/douyin-sound) · [接入文档](https://api.talenlabs.com/api-hub/docs)
