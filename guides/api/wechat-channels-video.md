# 视频号分享链接怎样和素材表的原记录对上

TalenLabs · 2026 年 12 月 12 日

把作品来源链接原样留存，再记录接口识别出的作品标识。遇到格式不一致的分享链接，先核对标题与发布账号，再决定是否归为同一作品。

> **网页操作**　打开[视频号作品数据查询](https://api.talenlabs.com/api-hub/post-data)，粘贴分享链接，先对照作者和标题，确认查到的是素材表里的同一条作品。

## 准备一条输入

整理指定作品的内容和账号信息。

| 输入名 | 用途 | 传值要求 |
| --- | --- | --- |
| `object_id` | 作品 objectId（纯数字，最优先） | 选填，默认 `""` |
| `export_id` | 搜索结果中的 exportId（export/ 开头，会过期，需尽快使用）/exportId from search results (starts with export/, expires soon) | 选填，默认 `""` |
| `object_nonce_id` | 配套 objectNonceId（纯数字，可选，提升命中率） | 选填，默认 `""` |
| `share_url` | 视频号分享短链（https://weixin.qq.com/sph/…），仅在 object_id 与 export_id 都为空时使用 | 选填，默认 `""` |
| `raw` | True=原始响应；False=精简解析结构（推荐做媒体下载） | 选填，默认 `true` |

## 先核对参数

下面这条命令只检查参数格式和当前接口说明。复制运行后，查看 `validation.valid` 和 `status`，再决定是否取业务数据。

```sh
curl -fsS 'https://api.talenlabs.com/api-hub/v1/tools/inspect' \
  -H 'Content-Type: application/json' \
  --data '{"slug":"wechat-channels-video","input":{"object_id":"14941130915890399732","raw":false},"validate":true}'
```

本文给出的输入已向线上参数检查接口提交，返回 `validation.valid = true`。此结果只说明参数通过检查，作品能否读取还取决于来源与权限。

## 把结果放回业务表

把很长的作品编号当文本保存，导出再导入后逐位相同，防止表格自动变成科学计数。

## 正式调用和验收

正式路由为 `POST /api-hub/v1/tools/wechat-channels-video/run`。用自己的服务密钥作为 Bearer 凭据，提交以下请求体。示例将人民币上限设为 0；如果本次报价大于 0，先核对费用，再自行设定愿意承担的单次上限。飞书商品套餐另行计算。

```json
{
  "inputs": {
    "object_id": "14941130915890399732",
    "raw": false
  },
  "max_cny": 0
}
```

[本工具的当前说明与报价](https://api.talenlabs.com/api-hub/tools/wechat-channels-video) · [接入文档](https://api.talenlabs.com/api-hub/docs)
