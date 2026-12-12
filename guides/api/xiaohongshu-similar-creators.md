# 找相似博主时怎样防止候选名单越扩越偏

TalenLabs · 2026 年 12 月 12 日

以一个明确的种子博主起步，留存种子标识和每个候选的来源页。用内容主题和受众目标人工复核再进合作池。

## 准备一条输入

查询与目标博主相似的小红书账号、昵称和粉丝数。

| 输入名 | 用途 | 传值要求 |
| --- | --- | --- |
| `user_id` | 目标博主用户ID | 必填 |
| `page_num` | 页码，从 1 开始 | 选填，默认 `1` |
| `page_size` | 每页数量，1-4（网页固定 4） | 选填，默认 `4` |

## 先核对参数

下面这条命令只检查参数格式和当前接口说明。复制运行后，查看 `validation.valid` 和 `status`，再决定是否取业务数据。

```sh
curl -fsS 'https://api.talenlabs.com/api-hub/v1/tools/inspect' \
  -H 'Content-Type: application/json' \
  --data '{"slug":"xiaohongshu-similar-creators","input":{"user_id":"5c668b3e0000000012021605"},"validate":true}'
```

本文给出的输入已向线上参数检查接口提交，返回 `validation.valid = true`。此结果只说明参数通过检查，作品能否读取还取决于来源与权限。

## 读返回时先核对哪些字段

下面的路径出自工具目录已有的字段记录（2026-12-02），`[*]` 表示列表中的一项。实际业务响应以当次来源为准。

| 返回内容 | 来源结果中的路径 |
| --- | --- |
| 名称 | `data.kols[*].name` |
| 账号编号 | `data.kols[*].userId` |
| 粉丝数 | `data.kols[*].fansCount` |

## 正式调用和验收

正式路由为 `POST /api-hub/v1/tools/xiaohongshu-similar-creators/run`。用自己的服务密钥作为 Bearer 凭据，提交以下请求体。示例将人民币上限设为 0；如果本次报价大于 0，先核对费用，再自行设定愿意承担的单次上限。飞书商品套餐另行计算。

```json
{
  "inputs": {
    "user_id": "5c668b3e0000000012021605"
  },
  "max_cny": 0
}
```

同一候选被两个种子推荐时，候选只占一行，来源关系可留两条。

[本工具的当前说明与报价](https://api.talenlabs.com/api-hub/tools/xiaohongshu-similar-creators) · [接入文档](https://api.talenlabs.com/api-hub/docs)
