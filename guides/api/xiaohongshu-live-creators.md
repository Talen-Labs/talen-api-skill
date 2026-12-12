# 从小红书带货主播列表做一轮初筛

TalenLabs · 2026 年 12 月 12 日

先定品类与合作目标，记录列表筛选、排序和页码。把“被列出”和“已核对适合合作”分成两个状态；实际履约能力需其他证据。

## 准备一条输入

查找小红书带货主播，查看昵称、粉丝数、直播天数和观看表现。

| 输入名 | 用途 | 传值要求 |
| --- | --- | --- |
| `page_num` | 页码，1-250（上游只放出前 5000 条） | 选填，默认 `1` |
| `page_size` | 每页数量，1-20（网页固定 20） | 选填，默认 `20` |
| `seed` | 翻页种子：首页传 0，之后回传上一页返回的 seed | 选填，默认 `0` |
| `nick_name` | 按博主昵称搜索 | 选填，默认 `""` |

## 先核对参数

下面这条命令只检查参数格式和当前接口说明。复制运行后，查看 `validation.valid` 和 `status`，再决定是否取业务数据。

```sh
curl -fsS 'https://api.talenlabs.com/api-hub/v1/tools/inspect' \
  -H 'Content-Type: application/json' \
  --data '{"slug":"xiaohongshu-live-creators","input":{"page_num":1,"page_size":20,"seed":0,"nick_name":""},"validate":true}'
```

本文给出的输入已向线上参数检查接口提交，返回 `validation.valid = true`。此结果只说明参数通过检查，作品能否读取还取决于来源与权限。

## 读返回时先核对哪些字段

下面的路径出自工具目录已有的字段记录（2026-12-02），`[*]` 表示列表中的一项。实际业务响应以当次来源为准。

| 返回内容 | 来源结果中的路径 |
| --- | --- |
| 主播昵称 | `data.distributor_info_list[*].distributor_data_info.distributor_name` |
| 主播编号 | `data.distributor_info_list[*].distributor_data_info.distributor_id` |
| 粉丝数 | `data.distributor_info_list[*].distributor_data_info.fans_num` |

## 正式调用和验收

正式路由为 `POST /api-hub/v1/tools/xiaohongshu-live-creators/run`。用自己的服务密钥作为 Bearer 凭据，提交以下请求体。示例将人民币上限设为 0；如果本次报价大于 0，先核对费用，再自行设定愿意承担的单次上限。飞书商品套餐另行计算。

```json
{
  "inputs": {
    "page_num": 1,
    "page_size": 20,
    "seed": 0,
    "nick_name": ""
  },
  "max_cny": 0
}
```

随机抽查候选，能指出它来自哪次检索，且没有把排名当作成交额。

[本工具的当前说明与报价](https://api.talenlabs.com/api-hub/tools/xiaohongshu-live-creators) · [接入文档](https://api.talenlabs.com/api-hub/docs)
