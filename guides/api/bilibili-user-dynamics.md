# 用 B 站动态追踪更新，怎样区分动态和投稿

TalenLabs · 2026 年 12 月 12 日

动态编号和视频 BV 号分列保存。转发、文字动态与新投稿可以同时出现，只有明确关联作品时才加入作品库。

## 准备一条输入

用 UID 查看 UP 主的动态记录、动态编号和发布时间。

| 输入名 | 用途 | 传值要求 |
| --- | --- | --- |
| `uid` | 用户UID | 必填 |
| `offset` | 开始索引/offset | 选填，默认 `""` |

## 先核对参数

下面这条命令只检查参数格式和当前接口说明。复制运行后，查看 `validation.valid` 和 `status`，再决定是否取业务数据。

```sh
curl -fsS 'https://api.talenlabs.com/api-hub/v1/tools/inspect' \
  -H 'Content-Type: application/json' \
  --data '{"slug":"bilibili-user-dynamics","input":{"uid":"16015678"},"validate":true}'
```

本文给出的输入已向线上参数检查接口提交，返回 `validation.valid = true`。此结果只说明参数通过检查，作品能否读取还取决于来源与权限。

## 读返回时先核对哪些字段

下面的路径出自工具目录已有的字段记录（2026-12-02），`[*]` 表示列表中的一项。实际业务响应以当次来源为准。

| 返回内容 | 来源结果中的路径 |
| --- | --- |
| 动态编号 | `data.items[*].id_str` |
| 内容类型 | `data.items[*].type` |
| 发布时间戳 | `data.items[*].modules.module_author.pub_ts` |

## 正式调用和验收

正式路由为 `POST /api-hub/v1/tools/bilibili-user-dynamics/run`。用自己的服务密钥作为 Bearer 凭据，提交以下请求体。示例将人民币上限设为 0；如果本次报价大于 0，先核对费用，再自行设定愿意承担的单次上限。飞书商品套餐另行计算。

```json
{
  "inputs": {
    "uid": "16015678"
  },
  "max_cny": 0
}
```

一条动态转发已有视频时，应新增动态记录，不要凭这条转发增加一条新投稿。

[本工具的当前说明与报价](https://api.talenlabs.com/api-hub/tools/bilibili-user-dynamics) · [接入文档](https://api.talenlabs.com/api-hub/docs)
