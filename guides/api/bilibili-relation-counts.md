# B 站粉丝数和关注数怎么避免写反

TalenLabs · 2026 年 12 月 12 日

给账号关系建两个字段，分别表示别人关注该账号、该账号关注别人。两者方向相反，画时间曲线前先核对字段来源。

## 准备一条输入

用 UID 查询 UP 主当前粉丝数和关注数。

| 输入名 | 用途 | 传值要求 |
| --- | --- | --- |
| `uid` | 用户UID | 必填 |

## 先核对参数

下面这条命令只检查参数格式和当前接口说明。复制运行后，查看 `validation.valid` 和 `status`，再决定是否取业务数据。

```sh
curl -fsS 'https://api.talenlabs.com/api-hub/v1/tools/inspect' \
  -H 'Content-Type: application/json' \
  --data '{"slug":"bilibili-relation-counts","input":{"uid":"178360345"},"validate":true}'
```

本文给出的输入已向线上参数检查接口提交，返回 `validation.valid = true`。此结果只说明参数通过检查，作品能否读取还取决于来源与权限。

## 读返回时先核对哪些字段

下面的路径出自工具目录已有的字段记录（2026-12-02），`[*]` 表示列表中的一项。实际业务响应以当次来源为准。

| 返回内容 | 来源结果中的路径 |
| --- | --- |
| 粉丝数 | `follower` |
| 关注数 | `following` |

## 正式调用和验收

正式路由为 `POST /api-hub/v1/tools/bilibili-relation-counts/run`。用自己的服务密钥作为 Bearer 凭据，提交以下请求体。示例将人民币上限设为 0；如果本次报价大于 0，先核对费用，再自行设定愿意承担的单次上限。飞书商品套餐另行计算。

```json
{
  "inputs": {
    "uid": "178360345"
  },
  "max_cny": 0
}
```

选一份响应手工核对字段名与中文列名，缺失的一列留空，勿用另一列补齐。

[本工具的当前说明与报价](https://api.talenlabs.com/api-hub/tools/bilibili-relation-counts) · [接入文档](https://api.talenlabs.com/api-hub/docs)
