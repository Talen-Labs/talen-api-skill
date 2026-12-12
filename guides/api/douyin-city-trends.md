# 做本地内容，怎样固定抖音城市热点的比较范围

TalenLabs · 2026 年 12 月 12 日

用目标城市编码固定地理范围，同一日不同城市分别存。看到同名热点，保留城市和时间两个维度再比较。

## 准备一条输入

按城市查看抖音本地热点的名次、城市和热度。

| 输入名 | 用途 | 传值要求 |
| --- | --- | --- |
| `page` | 页码 | 必填 |
| `page_size` | 每页数量 | 必填 |
| `order` | 排序方式 | 必填 |
| `city_code` | 城市编码，从城市列表获取，空为全部 | 选填，默认 `""` |
| `sentence_tag` | 热点分类标签，从热点榜分类获取，多个分类用逗号分隔，空为全部 | 选填，默认 `""` |
| `keyword` | 热点搜索词 | 选填，默认 `""` |

## 先核对参数

下面这条命令只检查参数格式和当前接口说明。复制运行后，查看 `validation.valid` 和 `status`，再决定是否取业务数据。

```sh
curl -fsS 'https://api.talenlabs.com/api-hub/v1/tools/inspect' \
  -H 'Content-Type: application/json' \
  --data '{"slug":"douyin-city-trends","input":{"page":1,"page_size":10,"order":"rank"},"validate":true}'
```

本文给出的输入已向线上参数检查接口提交，返回 `validation.valid = true`。此结果只说明参数通过检查，作品能否读取还取决于来源与权限。

## 读返回时先核对哪些字段

下面的路径出自工具目录已有的字段记录（2026-12-02），`[*]` 表示列表中的一项。实际业务响应以当次来源为准。

| 返回内容 | 来源结果中的路径 |
| --- | --- |
| 热点名称 | `data.objs[*].sentence` |
| 热点编号 | `data.objs[*].sentence_id` |
| 热度 | `data.objs[*].hot_score` |
| 城市 | `data.objs[*].city_name` |

## 正式调用和验收

正式路由为 `POST /api-hub/v1/tools/douyin-city-trends/run`。用自己的服务密钥作为 Bearer 凭据，提交以下请求体。示例将人民币上限设为 0；如果本次报价大于 0，先核对费用，再自行设定愿意承担的单次上限。飞书商品套餐另行计算。

```json
{
  "inputs": {
    "page": 1,
    "page_size": 10,
    "order": "rank"
  },
  "max_cny": 0
}
```

汇总前检查城市编码是否为空。缺失时不能把返回内容直接命名为某城市榜。

[本工具的当前说明与报价](https://api.talenlabs.com/api-hub/tools/douyin-city-trends) · [接入文档](https://api.talenlabs.com/api-hub/docs)
