# 抖音账号改昵称后，如何认回原来的达人

TalenLabs · 2026 年 12 月 12 日

联系人习惯记昵称，资料表同时保存平台账号标识和每次观察到的昵称。查资料时用同一账号标识，更新展示名称，并保留旧名供检索。

## 准备一条输入

按账号整理对标达人资料，建立达人库。

| 输入名 | 用途 | 传值要求 |
| --- | --- | --- |
| `sec_user_id` | 用户sec_user_id | 必填 |

## 先核对参数

下面这条命令只检查参数格式和当前接口说明。复制运行后，查看 `validation.valid` 和 `status`，再决定是否取业务数据。

```sh
curl -fsS 'https://api.talenlabs.com/api-hub/v1/tools/inspect' \
  -H 'Content-Type: application/json' \
  --data '{"slug":"douyin-profile","input":{"sec_user_id":"MS4wLjABAAAANXSltcLCzDGmdNFI2Q_QixVTr67NiYzjKOIP5s03CAE"},"validate":true}'
```

本文给出的输入已向线上参数检查接口提交，返回 `validation.valid = true`。此结果只说明参数通过检查，作品能否读取还取决于来源与权限。

## 把结果放回业务表

制造一行新昵称记录，只要账号标识相同，就能与旧名归到同一条账号历史。

## 正式调用和验收

正式路由为 `POST /api-hub/v1/tools/douyin-profile/run`。用自己的服务密钥作为 Bearer 凭据，提交以下请求体。示例将人民币上限设为 0；如果本次报价大于 0，先核对费用，再自行设定愿意承担的单次上限。飞书商品套餐另行计算。

```json
{
  "inputs": {
    "sec_user_id": "MS4wLjABAAAANXSltcLCzDGmdNFI2Q_QixVTr67NiYzjKOIP5s03CAE"
  },
  "max_cny": 0
}
```

[本工具的当前说明与报价](https://api.talenlabs.com/api-hub/tools/douyin-profile) · [接入文档](https://api.talenlabs.com/api-hub/docs)
