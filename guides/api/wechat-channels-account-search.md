# 在指定视频号内查找讲过某个主题的作品

TalenLabs · 2026 年 12 月 12 日

全平台搜索适合发现候选，用账号内检索才能回答“这个账号讲过哪些”。把账号标识、关键词和原作品标题放在同一条检索记录里。

## 准备一条输入

按关键词搜索指定视频号的作品，返回标题和作品标识。

| 输入名 | 用途 | 传值要求 |
| --- | --- | --- |
| `username` | 创作者 finder username（v2_…@finder 格式） | 必填 |
| `keyword` | 在该号内搜索的关键词（1-100 字） | 必填 |
| `cursor` | 翻页游标：首页留空；翻页时原样回传上一页响应的 next_cursor（不透明字符串，勿解析或拼接） | 选填 |
| `raw` | 使用已验收的精简结果格式。 | 选填，默认 `false` |

## 先核对参数

下面这条命令只检查参数格式和当前接口说明。复制运行后，查看 `validation.valid` 和 `status`，再决定是否取业务数据。

```sh
curl -fsS 'https://api.talenlabs.com/api-hub/v1/tools/inspect' \
  -H 'Content-Type: application/json' \
  --data '{"slug":"wechat-channels-account-search","input":{"username":"v2_060000231003b20faec8c6e4811dc1d4c602ee30b0771bbcf220c67926bb76ab7702ac335a53@finder","keyword":"新闻","raw":false},"validate":true}'
```

本文给出的输入已向线上参数检查接口提交，返回 `validation.valid = true`。此结果只说明参数通过检查，作品能否读取还取决于来源与权限。

## 读返回时先核对哪些字段

下面的路径出自工具目录已有的字段记录（2026-12-02），`[*]` 表示列表中的一项。实际业务响应以当次来源为准。

| 返回内容 | 来源结果中的路径 |
| --- | --- |
| 标题 | `items[*].title` |
| 内容类型 | `items[*].type` |

## 正式调用和验收

正式路由为 `POST /api-hub/v1/tools/wechat-channels-account-search/run`。用自己的服务密钥作为 Bearer 凭据，提交以下请求体。示例将人民币上限设为 0；如果本次报价大于 0，先核对费用，再自行设定愿意承担的单次上限。飞书商品套餐另行计算。

```json
{
  "inputs": {
    "username": "v2_060000231003b20faec8c6e4811dc1d4c602ee30b0771bbcf220c67926bb76ab7702ac335a53@finder",
    "keyword": "新闻",
    "raw": false
  },
  "max_cny": 0
}
```

换关键词后重新从第一页检索；没有命中时说明本次条件，不推断账号从未谈过此事。

[本工具的当前说明与报价](https://api.talenlabs.com/api-hub/tools/wechat-channels-account-search) · [接入文档](https://api.talenlabs.com/api-hub/docs)
