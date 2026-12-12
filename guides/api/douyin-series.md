# 抖音连载合集如何保存自己的标识和名称

TalenLabs · 2026 年 12 月 12 日

作品入库时如果发现合集编号，先建立一张合集卡片，记名称和观察时间。合集简介变更只更新资料，不通过名称新建另一个合集。

## 准备一条输入

用合集编号查看名称、累计播放量和已更新集数。

| 输入名 | 用途 | 传值要求 |
| --- | --- | --- |
| `mix_id` | 合集id | 必填 |

## 先核对参数

下面这条命令只检查参数格式和当前接口说明。复制运行后，查看 `validation.valid` 和 `status`，再决定是否取业务数据。

```sh
curl -fsS 'https://api.talenlabs.com/api-hub/v1/tools/inspect' \
  -H 'Content-Type: application/json' \
  --data '{"slug":"douyin-series","input":{"mix_id":"7302011174286002217"},"validate":true}'
```

本文给出的输入已向线上参数检查接口提交，返回 `validation.valid = true`。此结果只说明参数通过检查，作品能否读取还取决于来源与权限。

## 读返回时先核对哪些字段

下面的路径出自工具目录已有的字段记录（2026-12-02），`[*]` 表示列表中的一项。实际业务响应以当次来源为准。

| 返回内容 | 来源结果中的路径 |
| --- | --- |
| 合集名称 | `mix_info.mix_name` |
| 更新集数 | `mix_info.statis.updated_to_episode` |

## 正式调用和验收

正式路由为 `POST /api-hub/v1/tools/douyin-series/run`。用自己的服务密钥作为 Bearer 凭据，提交以下请求体。示例将人民币上限设为 0；如果本次报价大于 0，先核对费用，再自行设定愿意承担的单次上限。飞书商品套餐另行计算。

```json
{
  "inputs": {
    "mix_id": "7302011174286002217"
  },
  "max_cny": 0
}
```

取到合集资料后，先核对编号，再去查具体分集；这一步不能推断全集条数。

[本工具的当前说明与报价](https://api.talenlabs.com/api-hub/tools/douyin-series) · [接入文档](https://api.talenlabs.com/api-hub/docs)
