# 怎样给一个小红书博主的笔记建立分析样本

TalenLabs · 2026 年 12 月 12 日

固定笔记类型、排序和页范围，采样后为每篇保留独立编号。选一类内容做观察时，先写选择规则再统计结果。

> **网页操作**　在[作者作品查询](https://api.talenlabs.com/api-hub/creator-posts)输入小红书商业博主主页或笔记链接，可以先导出近期作品，再按研究条件筛选。

## 准备一条输入

查询博主的笔记明细，包括标题、笔记编号和互动数据。

| 输入名 | 用途 | 传值要求 |
| --- | --- | --- |
| `user_id` | 博主用户ID | 必填 |
| `page_number` | 页码，从 1 开始 | 选填，默认 `1` |
| `page_size` | 每页数量，1-8（蒲公英网页固定 8） | 选填，默认 `8` |
| `note_type` | 笔记类型 0=全部类型(默认) 1=图文 2=视频 | 选填，默认 `0` |
| `order_type` | 排序 1=最新发布(默认) 2=阅读最多 3=互动最多 | 选填，默认 `1` |

## 先核对参数

下面这条命令只检查参数格式和当前接口说明。复制运行后，查看 `validation.valid` 和 `status`，再决定是否取业务数据。

```sh
curl -fsS 'https://api.talenlabs.com/api-hub/v1/tools/inspect' \
  -H 'Content-Type: application/json' \
  --data '{"slug":"xiaohongshu-creator-notes","input":{"user_id":"5c668b3e0000000012021605"},"validate":true}'
```

本文给出的输入已向线上参数检查接口提交，返回 `validation.valid = true`。此结果只说明参数通过检查，作品能否读取还取决于来源与权限。

## 读返回时先核对哪些字段

下面的路径出自工具目录已有的字段记录（2026-12-02），`[*]` 表示列表中的一项。实际业务响应以当次来源为准。

| 返回内容 | 来源结果中的路径 |
| --- | --- |
| 标题 | `data.noteList[*].noteInfo.title` |
| 笔记编号 | `data.noteList[*].noteInfo.noteId` |

## 正式调用和验收

正式路由为 `POST /api-hub/v1/tools/xiaohongshu-creator-notes/run`。用自己的服务密钥作为 Bearer 凭据，提交以下请求体。示例将人民币上限设为 0；如果本次报价大于 0，先核对费用，再自行设定愿意承担的单次上限。飞书商品套餐另行计算。

```json
{
  "inputs": {
    "user_id": "5c668b3e0000000012021605"
  },
  "max_cny": 0
}
```

第一页热门样本与该账号所有笔记属于不同范围，表头要注明取得的范围。

[本工具的当前说明与报价](https://api.talenlabs.com/api-hub/tools/xiaohongshu-creator-notes) · [接入文档](https://api.talenlabs.com/api-hub/docs)
