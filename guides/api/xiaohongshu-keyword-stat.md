# 如何读小红书一个词的指数和博主分布

TalenLabs · 2026 年 12 月 12 日

固定搜索词的准确写法，并保留来源给出的指标名。指数是来源定义的量，博主分布是另一个维度；汇报时把单位和观察时间写在数字旁边。

> **网页操作**　在[小红书关键词指数](https://api.talenlabs.com/api-hub/keyword-insights)里逐个查询候选词，记录原词和查询日期，再比较相对热度。

## 准备一条输入

用关键词查询搜索指数、笔记数、阅读量及相关博主标签分布。

| 输入名 | 用途 | 传值要求 |
| --- | --- | --- |
| `search_word` | 关键词，如 面膜 | 必填 |

## 先核对参数

下面这条命令只检查参数格式和当前接口说明。复制运行后，查看 `validation.valid` 和 `status`，再决定是否取业务数据。

```sh
curl -fsS 'https://api.talenlabs.com/api-hub/v1/tools/inspect' \
  -H 'Content-Type: application/json' \
  --data '{"slug":"xiaohongshu-keyword-stat","input":{"search_word":"咖啡"},"validate":true}'
```

本文给出的输入已向线上参数检查接口提交，返回 `validation.valid = true`。此结果只说明参数通过检查，作品能否读取还取决于来源与权限。

## 读返回时先核对哪些字段

下面的路径出自工具目录已有的字段记录（2026-12-02），`[*]` 表示列表中的一项。实际业务响应以当次来源为准。

| 返回内容 | 来源结果中的路径 |
| --- | --- |
| 搜索指数 | `data.searchWordData.searchScore` |
| 笔记数 | `data.searchWordData.noteNum` |
| 博主内容标签 | `data.wordKolProfile.contentTagStat[*].name` |

## 正式调用和验收

正式路由为 `POST /api-hub/v1/tools/xiaohongshu-keyword-stat/run`。用自己的服务密钥作为 Bearer 凭据，提交以下请求体。示例将人民币上限设为 0；如果本次报价大于 0，先核对费用，再自行设定愿意承担的单次上限。飞书商品套餐另行计算。

```json
{
  "inputs": {
    "search_word": "咖啡"
  },
  "max_cny": 0
}
```

缺少绝对搜索次数时，不要给指数加上“次”。比较两个词时尽量固定采样条件。

[本工具的当前说明与报价](https://api.talenlabs.com/api-hub/tools/xiaohongshu-keyword-stat) · [接入文档](https://api.talenlabs.com/api-hub/docs)
