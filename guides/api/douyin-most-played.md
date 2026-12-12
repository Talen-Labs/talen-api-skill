# 怎样比较抖音高播放作品的覆盖与互动

TalenLabs · 2026 年 12 月 12 日

高播放榜适合找覆盖大的作品。把播放、点赞与播放所在窗口分栏，只有两项指标均已返回且播放大于零时才计算比例。

## 准备一条输入

查看抖音高播放作品、作者和播放量。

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
  --data '{"slug":"douyin-most-played","input":{"page":1,"page_size":10,"date_window":24,"keyword":""},"validate":true}'
```

本文给出的输入已向线上参数检查接口提交，返回 `validation.valid = true`。此结果只说明参数通过检查，作品能否读取还取决于来源与权限。

## 读返回时先核对哪些字段

下面的路径出自工具目录已有的字段记录（2026-12-02），`[*]` 表示列表中的一项。实际业务响应以当次来源为准。

| 返回内容 | 来源结果中的路径 |
| --- | --- |
| 作品标题 | `data.objs[*].item_title` |
| 作品编号 | `data.objs[*].item_id` |
| 作者昵称 | `data.objs[*].nick_name` |
| 播放量 | `data.objs[*].play_cnt` |

## 正式调用和验收

正式路由为 `POST /api-hub/v1/tools/douyin-most-played/run`。用自己的服务密钥作为 Bearer 凭据，提交以下请求体。示例将人民币上限设为 0；如果本次报价大于 0，先核对费用，再自行设定愿意承担的单次上限。飞书商品套餐另行计算。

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

播放缺失和播放为零都不要直接参与除法；原始计数与派生比例分别保存。

[本工具的当前说明与报价](https://api.talenlabs.com/api-hub/tools/douyin-most-played) · [接入文档](https://api.talenlabs.com/api-hub/docs)
