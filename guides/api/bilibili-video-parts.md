# B 站多 P 视频怎样把每一集单独入表

TalenLabs · 2026 年 12 月 12 日

先拿整条视频的分集目录，分别保存 BV 号、集序、分集标题和目录返回的标识。同一个 BV 号可以对应多行，不宜只按 BV 号覆盖。

## 准备一条输入

用 BV 号查看视频的各集标题、分集编号和时长。

| 输入名 | 用途 | 传值要求 |
| --- | --- | --- |
| `bv_id` | 作品id | 必填 |

## 先核对参数

下面这条命令只检查参数格式和当前接口说明。复制运行后，查看 `validation.valid` 和 `status`，再决定是否取业务数据。

```sh
curl -fsS 'https://api.talenlabs.com/api-hub/v1/tools/inspect' \
  -H 'Content-Type: application/json' \
  --data '{"slug":"bilibili-video-parts","input":{"bv_id":"BV1M1421t7hT"},"validate":true}'
```

本文给出的输入已向线上参数检查接口提交，返回 `validation.valid = true`。此结果只说明参数通过检查，作品能否读取还取决于来源与权限。

## 读返回时先核对哪些字段

下面的路径出自工具目录已有的字段记录（2026-12-02），`[*]` 表示列表中的一项。实际业务响应以当次来源为准。

| 返回内容 | 来源结果中的路径 |
| --- | --- |
| 分集标题 | `data[*].part` |
| 分集编号 | `data[*].cid` |
| 时长（秒） | `data[*].duration` |

## 正式调用和验收

正式路由为 `POST /api-hub/v1/tools/bilibili-video-parts/run`。用自己的服务密钥作为 Bearer 凭据，提交以下请求体。示例将人民币上限设为 0；如果本次报价大于 0，先核对费用，再自行设定愿意承担的单次上限。飞书商品套餐另行计算。

```json
{
  "inputs": {
    "bv_id": "BV1M1421t7hT"
  },
  "max_cny": 0
}
```

选择两集不同标题的作品核对，一次导入后，两集都能分别找到。

[本工具的当前说明与报价](https://api.talenlabs.com/api-hub/tools/bilibili-video-parts) · [接入文档](https://api.talenlabs.com/api-hub/docs)
