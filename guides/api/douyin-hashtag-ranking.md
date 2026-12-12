# 把抖音热门话题排行转成选题观察表

TalenLabs · 2026 年 12 月 12 日

一个话题可关联多条作品。先以话题为单位留排名，再建作品样本表。重复出现的话题按时间串联，避免每次都新建一个永久主题。

## 准备一条输入

查看热门话题名称、话题编号、投稿量和播放量。

| 输入名 | 用途 | 传值要求 |
| --- | --- | --- |
| `page` | 页码 | 选填，默认 `1` |
| `page_size` | 每页数量 | 选填，默认 `10` |
| `date_window` | 时间窗口(小时)，可选 1/24/72/168，代表近1小时/近1天/近3天/近7天，默认24 | 选填，默认 `24` |
| `keyword` | 搜索关键词，对榜单按关键词过滤，空为全部 | 选填，默认 `""` |

## 先核对参数

下面这条命令只检查参数格式和当前接口说明。复制运行后，查看 `validation.valid` 和 `status`，再决定是否取业务数据。

```sh
curl -fsS 'https://api.talenlabs.com/api-hub/v1/tools/inspect' \
  -H 'Content-Type: application/json' \
  --data '{"slug":"douyin-hashtag-ranking","input":{"page":1,"page_size":10,"date_window":24,"keyword":""},"validate":true}'
```

本文给出的输入已向线上参数检查接口提交，返回 `validation.valid = true`。此结果只说明参数通过检查，作品能否读取还取决于来源与权限。

## 读返回时先核对哪些字段

下面的路径出自工具目录已有的字段记录（2026-12-02），`[*]` 表示列表中的一项。实际业务响应以当次来源为准。

| 返回内容 | 来源结果中的路径 |
| --- | --- |
| 话题名称 | `data.objs[*].challenge_name` |
| 话题编号 | `data.objs[*].challenge_id` |
| 播放量 | `data.objs[*].play_cnt` |
| 投稿量 | `data.objs[*].publish_cnt` |

## 正式调用和验收

正式路由为 `POST /api-hub/v1/tools/douyin-hashtag-ranking/run`。用自己的服务密钥作为 Bearer 凭据，提交以下请求体。示例将人民币上限设为 0；如果本次报价大于 0，先核对费用，再自行设定愿意承担的单次上限。飞书商品套餐另行计算。

```json
{
  "inputs": {
    "page": 1,
    "page_size": 10,
    "date_window": 24,
    "keyword": ""
  },
  "max_cny": 0
}
```

在作品表里增加三条作品不应改变话题榜当次的条目数。

[本工具的当前说明与报价](https://api.talenlabs.com/api-hub/tools/douyin-hashtag-ranking) · [接入文档](https://api.talenlabs.com/api-hub/docs)
