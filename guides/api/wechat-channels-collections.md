# 怎样列出同一个视频号的不同合集

TalenLabs · 2026 年 12 月 12 日

先取得账号的合集目录，保留平台给出的合集标识和名字。名称相似的合集不要按标题合并，先打开看看它们所属的账号与主题。

## 准备一条输入

查看视频号博主创建的合集名称、合集编号和作品数量。

| 输入名 | 用途 | 传值要求 |
| --- | --- | --- |
| `username` | 视频号 finder username（v2_…@finder 格式） | 必填 |
| `raw` | 使用已验收的精简结果格式。 | 选填，默认 `false` |

## 先核对参数

下面这条命令只检查参数格式和当前接口说明。复制运行后，查看 `validation.valid` 和 `status`，再决定是否取业务数据。

```sh
curl -fsS 'https://api.talenlabs.com/api-hub/v1/tools/inspect' \
  -H 'Content-Type: application/json' \
  --data '{"slug":"wechat-channels-collections","input":{"username":"v2_060000231003b20faec8c6e4811dc1d4c602ee30b0771bbcf220c67926bb76ab7702ac335a53@finder","raw":false},"validate":true}'
```

本文给出的输入已向线上参数检查接口提交，返回 `validation.valid = true`。此结果只说明参数通过检查，作品能否读取还取决于来源与权限。

## 读返回时先核对哪些字段

下面的路径出自工具目录已有的字段记录（2026-12-02），`[*]` 表示列表中的一项。实际业务响应以当次来源为准。

| 返回内容 | 来源结果中的路径 |
| --- | --- |
| 名称 | `collections[*].name` |
| 合集编号 | `collections[*].topic_id` |
| 作品数 | `collections[*].feed_count` |

## 正式调用和验收

正式路由为 `POST /api-hub/v1/tools/wechat-channels-collections/run`。用自己的服务密钥作为 Bearer 凭据，提交以下请求体。示例将人民币上限设为 0；如果本次报价大于 0，先核对费用，再自行设定愿意承担的单次上限。飞书商品套餐另行计算。

```json
{
  "inputs": {
    "username": "v2_060000231003b20faec8c6e4811dc1d4c602ee30b0771bbcf220c67926bb76ab7702ac335a53@finder",
    "raw": false
  },
  "max_cny": 0
}
```

目录里每个合集占一行；该合集里有几条作品留给作品列表查询。

[本工具的当前说明与报价](https://api.talenlabs.com/api-hub/tools/wechat-channels-collections) · [接入文档](https://api.talenlabs.com/api-hub/docs)
