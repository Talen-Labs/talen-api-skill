# 抖音合集翻页时如何避免漏掉或重复记录作品

TalenLabs · 2026 年 12 月 12 日

以合集标识和游标为一组任务状态。每次保存整页作品后再写下一页游标，结果按作品编号合并，另外保留列表顺序。

## 准备一条输入

按合集编号和分页位置查看抖音作品、作者和文案。

| 输入名 | 用途 | 传值要求 |
| --- | --- | --- |
| `mix_id` | 合集id | 必填 |
| `cursor` | 游标 | 选填，默认 `0` |
| `count` | 数量 | 选填，默认 `20` |

## 先核对参数

下面这条命令只检查参数格式和当前接口说明。复制运行后，查看 `validation.valid` 和 `status`，再决定是否取业务数据。

```sh
curl -fsS 'https://api.talenlabs.com/api-hub/v1/tools/inspect' \
  -H 'Content-Type: application/json' \
  --data '{"slug":"douyin-series-posts","input":{"mix_id":"7302011174286002217"},"validate":true}'
```

本文给出的输入已向线上参数检查接口提交，返回 `validation.valid = true`。此结果只说明参数通过检查，作品能否读取还取决于来源与权限。

## 读返回时先核对哪些字段

下面的路径出自工具目录已有的字段记录（2026-12-02），`[*]` 表示列表中的一项。实际业务响应以当次来源为准。

| 返回内容 | 来源结果中的路径 |
| --- | --- |
| 作品编号 | `aweme_list[*].aweme_id` |
| 作品文案 | `aweme_list[*].desc` |
| 作者昵称 | `aweme_list[*].author.nickname` |

## 正式调用和验收

正式路由为 `POST /api-hub/v1/tools/douyin-series-posts/run`。用自己的服务密钥作为 Bearer 凭据，提交以下请求体。示例将人民币上限设为 0；如果本次报价大于 0，先核对费用，再自行设定愿意承担的单次上限。飞书商品套餐另行计算。

```json
{
  "inputs": {
    "mix_id": "7302011174286002217"
  },
  "max_cny": 0
}
```

模拟重复导入同一页，合集里的唯一作品数应保持不变。

[本工具的当前说明与报价](https://api.talenlabs.com/api-hub/tools/douyin-series-posts) · [接入文档](https://api.talenlabs.com/api-hub/docs)
