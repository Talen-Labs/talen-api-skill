# 把多条抖音作品的互动数按编号回填

TalenLabs · 2026 年 12 月 12 日

待查列表中可能混有重复、失效或遗漏的作品。先建编号到行的对应关系，把查到的结果按编号合回表，不按数组中的第几个位置回填。

> **网页操作**　要复核批量结果中的某一行，可将对应作品链接粘贴到[单条作品数据查询](https://api.talenlabs.com/api-hub/post-data)，对照公开互动数和两次查询的时间。

## 准备一条输入

一次查最多 50 个作品 ID，更新点赞、播放和分享数。

| 输入名 | 用途 | 传值要求 |
| --- | --- | --- |
| `aweme_ids` | 每行一个作品编号，也可以用逗号分隔。每批最多 50 个。 | 必填 |

## 先核对参数

下面这条命令只检查参数格式和当前接口说明。复制运行后，查看 `validation.valid` 和 `status`，再决定是否取业务数据。

```sh
curl -fsS 'https://api.talenlabs.com/api-hub/v1/tools/inspect' \
  -H 'Content-Type: application/json' \
  --data '{"slug":"douyin-video-stats","input":{"aweme_ids":"7448118827402972455,7126745726494821640"},"validate":true}'
```

本文给出的输入已向线上参数检查接口提交，返回 `validation.valid = true`。此结果只说明参数通过检查，作品能否读取还取决于来源与权限。

## 把结果放回业务表

把三个输入打乱顺序，并故意拿走中间一条返回。其余两条仍应写入正确行。

## 正式调用和验收

正式路由为 `POST /api-hub/v1/tools/douyin-video-stats/run`。用自己的服务密钥作为 Bearer 凭据，提交以下请求体。示例将人民币上限设为 0；如果本次报价大于 0，先核对费用，再自行设定愿意承担的单次上限。飞书商品套餐另行计算。

```json
{
  "inputs": {
    "aweme_ids": "7448118827402972455,7126745726494821640"
  },
  "max_cny": 0
}
```

[本工具的当前说明与报价](https://api.talenlabs.com/api-hub/tools/douyin-video-stats) · [接入文档](https://api.talenlabs.com/api-hub/docs)
