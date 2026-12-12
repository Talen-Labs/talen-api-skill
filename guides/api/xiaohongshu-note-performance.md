# 比较小红书博主笔记表现，先固定哪几个筛选项

TalenLabs · 2026 年 12 月 12 日

图文或视频、观察期、是否商业内容可能改变样本。把筛选设置和结果一起保存，同一博主改一次筛选就开一组新观察。

## 准备一条输入

按周期查询博主笔记的标题、曝光、点赞和互动表现。

| 输入名 | 用途 | 传值要求 |
| --- | --- | --- |
| `user_id` | 博主用户ID | 必填 |
| `business` | 笔记口径 0=日常笔记(默认) 1=合作笔记 | 选填，默认 `0` |
| `note_type` | 笔记类型 3=图文+视频(默认) 1=图文 2=视频 | 选填，默认 `3` |
| `date_type` | 时间范围 1=近30日(默认) 2=近90日 | 选填，默认 `1` |
| `advertise_switch` | 流量类型 1=全部(含合作) 0=仅自然流量 | 选填，默认 `1` |

## 先核对参数

下面这条命令只检查参数格式和当前接口说明。复制运行后，查看 `validation.valid` 和 `status`，再决定是否取业务数据。

```sh
curl -fsS 'https://api.talenlabs.com/api-hub/v1/tools/inspect' \
  -H 'Content-Type: application/json' \
  --data '{"slug":"xiaohongshu-note-performance","input":{"user_id":"5c668b3e0000000012021605"},"validate":true}'
```

本文给出的输入已向线上参数检查接口提交，返回 `validation.valid = true`。此结果只说明参数通过检查，作品能否读取还取决于来源与权限。

## 读返回时先核对哪些字段

下面的路径出自工具目录已有的字段记录（2026-12-02），`[*]` 表示列表中的一项。实际业务响应以当次来源为准。

| 返回内容 | 来源结果中的路径 |
| --- | --- |
| 标题 | `data.notes[*].title` |
| 笔记编号 | `data.notes[*].noteId` |
| 点赞数 | `data.notes[*].likeNum` |

## 正式调用和验收

正式路由为 `POST /api-hub/v1/tools/xiaohongshu-note-performance/run`。用自己的服务密钥作为 Bearer 凭据，提交以下请求体。示例将人民币上限设为 0；如果本次报价大于 0，先核对费用，再自行设定愿意承担的单次上限。飞书商品套餐另行计算。

```json
{
  "inputs": {
    "user_id": "5c668b3e0000000012021605"
  },
  "max_cny": 0
}
```

将两组样本的筛选条件并排比较，只有口径一致的指标才放同一张趋势图。

[本工具的当前说明与报价](https://api.talenlabs.com/api-hub/tools/xiaohongshu-note-performance) · [接入文档](https://api.talenlabs.com/api-hub/docs)
