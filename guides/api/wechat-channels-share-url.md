# 手头只有视频号作品编号，怎样补可分享链接

TalenLabs · 2026 年 12 月 12 日

素材表可能只剩作品编号，团队却需要能点击的入口。针对该编号生成分享链接，另开一列保存结果，保留原始编号方便排错。

## 准备一条输入

用视频号作品编号获取可打开的微信分享链接。

| 输入名 | 用途 | 传值要求 |
| --- | --- | --- |
| `object_id` | 作品 objectId（纯数字） | 必填 |
| `raw` | 使用已验收的精简结果格式。 | 选填，默认 `false` |

## 先核对参数

下面这条命令只检查参数格式和当前接口说明。复制运行后，查看 `validation.valid` 和 `status`，再决定是否取业务数据。

```sh
curl -fsS 'https://api.talenlabs.com/api-hub/v1/tools/inspect' \
  -H 'Content-Type: application/json' \
  --data '{"slug":"wechat-channels-share-url","input":{"object_id":"14941130915890399732","raw":false},"validate":true}'
```

本文给出的输入已向线上参数检查接口提交，返回 `validation.valid = true`。此结果只说明参数通过检查，作品能否读取还取决于来源与权限。

## 读返回时先核对哪些字段

下面的路径出自工具目录已有的字段记录（2026-12-02），`[*]` 表示列表中的一项。实际业务响应以当次来源为准。

| 返回内容 | 来源结果中的路径 |
| --- | --- |
| 微信分享链接 | `share_url` |

## 正式调用和验收

正式路由为 `POST /api-hub/v1/tools/wechat-channels-share-url/run`。用自己的服务密钥作为 Bearer 凭据，提交以下请求体。示例将人民币上限设为 0；如果本次报价大于 0，先核对费用，再自行设定愿意承担的单次上限。飞书商品套餐另行计算。

```json
{
  "inputs": {
    "object_id": "14941130915890399732",
    "raw": false
  },
  "max_cny": 0
}
```

发给同事前人工打开一个样例，确认落到对应作品。生成链接成功与作品始终对外可见是两件事。

[本工具的当前说明与报价](https://api.talenlabs.com/api-hub/tools/wechat-channels-share-url) · [接入文档](https://api.talenlabs.com/api-hub/docs)
