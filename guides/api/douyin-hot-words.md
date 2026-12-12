# 从抖音热门内容词里整理一组待验证选题

TalenLabs · 2026 年 12 月 12 日

选一个业务词限定观察范围，记录时间窗口和分页条件。把榜上原词和自己拟写的选题分栏存，避免把编辑加工的标题写成平台原词。

## 准备一条输入

按时间范围查看抖音热门内容词、热度分数和趋势。

| 输入名 | 用途 | 传值要求 |
| --- | --- | --- |
| `page_num` | 页码 | 选填，默认 `1` |
| `page_size` | 每页数量 | 选填，默认 `10` |
| `date_window` | 时间窗口(小时)，可选 24/72/168，代表近1天/近3天/近7天，默认24 | 选填，默认 `24` |
| `keyword` | 搜索关键字 | 选填，默认 `"抖音"` |

## 先核对参数

下面这条命令只检查参数格式和当前接口说明。复制运行后，查看 `validation.valid` 和 `status`，再决定是否取业务数据。

```sh
curl -fsS 'https://api.talenlabs.com/api-hub/v1/tools/inspect' \
  -H 'Content-Type: application/json' \
  --data '{"slug":"douyin-hot-words","input":{"page_num":1,"page_size":10,"date_window":24,"keyword":"抖音"},"validate":true}'
```

本文给出的输入已向线上参数检查接口提交，返回 `validation.valid = true`。此结果只说明参数通过检查，作品能否读取还取决于来源与权限。

## 读返回时先核对哪些字段

下面的路径出自工具目录已有的字段记录（2026-12-02），`[*]` 表示列表中的一项。实际业务响应以当次来源为准。

| 返回内容 | 来源结果中的路径 |
| --- | --- |
| 热门内容词 | `data.word_list[*].title` |
| 编号 | `data.word_list[*].id` |
| 热度分数 | `data.word_list[*].score` |

## 正式调用和验收

正式路由为 `POST /api-hub/v1/tools/douyin-hot-words/run`。用自己的服务密钥作为 Bearer 凭据，提交以下请求体。示例将人民币上限设为 0；如果本次报价大于 0，先核对费用，再自行设定愿意承担的单次上限。飞书商品套餐另行计算。

```json
{
  "inputs": {
    "page_num": 1,
    "page_size": 10,
    "date_window": 24,
    "keyword": "抖音"
  },
  "max_cny": 0
}
```

每个拟选题都能反查原词及采样日期；榜单热度和搜索量在表中分列。

[本工具的当前说明与报价](https://api.talenlabs.com/api-hub/tools/douyin-hot-words) · [接入文档](https://api.talenlabs.com/api-hub/docs)
