# 把视频号账号标识和展示名分别存放

TalenLabs · 2026 年 12 月 12 日

整理视频号名录时，展示名适合让人看，平台账号标识适合关联其他表。把最近核对日期和公开资料一起保存，以便辨认名称变更。

## 准备一条输入

整理账号主页资料和可返回的统计信息。

| 输入名 | 用途 | 传值要求 |
| --- | --- | --- |
| `username` | 视频号 finder username（v2_…@finder 格式） | 选填 |
| `raw` | True=原始响应；False=精简解析结构 | 选填，默认 `true` |
| `channel_id` | 填写 sph 开头的账号 ID，或单独填写内部账号编号。 | 选填 |

## 先核对参数

下面这条命令只检查参数格式和当前接口说明。复制运行后，查看 `validation.valid` 和 `status`，再决定是否取业务数据。

```sh
curl -fsS 'https://api.talenlabs.com/api-hub/v1/tools/inspect' \
  -H 'Content-Type: application/json' \
  --data '{"slug":"wechat-channels-profile","input":{"username":"v2_060000231003b20faec8c6e4811dc1d4c602ee30b0771bbcf220c67926bb76ab7702ac335a53@finder","raw":false},"validate":true}'
```

本文给出的输入已向线上参数检查接口提交，返回 `validation.valid = true`。此结果只说明参数通过检查，作品能否读取还取决于来源与权限。

## 把结果放回业务表

按展示名搜索可以返回多个账号；按账号键连接到作品表时应只对应一个身份。

## 正式调用和验收

正式路由为 `POST /api-hub/v1/tools/wechat-channels-profile/run`。用自己的服务密钥作为 Bearer 凭据，提交以下请求体。示例将人民币上限设为 0；如果本次报价大于 0，先核对费用，再自行设定愿意承担的单次上限。飞书商品套餐另行计算。

```json
{
  "inputs": {
    "username": "v2_060000231003b20faec8c6e4811dc1d4c602ee30b0771bbcf220c67926bb76ab7702ac335a53@finder",
    "raw": false
  },
  "max_cny": 0
}
```

[本工具的当前说明与报价](https://api.talenlabs.com/api-hub/tools/wechat-channels-profile) · [接入文档](https://api.talenlabs.com/api-hub/docs)
