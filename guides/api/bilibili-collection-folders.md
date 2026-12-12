# 怎样从 UP 主主页找到公开的 B 站收藏夹

TalenLabs · 2026 年 12 月 12 日

先读取公开目录，给每个夹子保存名称、目录标识和所属 UID。目录只能说明当时可见的夹子，夹里的具体视频另行请求。

## 准备一条输入

用 UID 查看用户公开的收藏夹名称、编号和收藏数量。

| 输入名 | 用途 | 传值要求 |
| --- | --- | --- |
| `uid` | 用户UID | 必填 |

## 先核对参数

下面这条命令只检查参数格式和当前接口说明。复制运行后，查看 `validation.valid` 和 `status`，再决定是否取业务数据。

```sh
curl -fsS 'https://api.talenlabs.com/api-hub/v1/tools/inspect' \
  -H 'Content-Type: application/json' \
  --data '{"slug":"bilibili-collection-folders","input":{"uid":"178360345"},"validate":true}'
```

本文给出的输入已向线上参数检查接口提交，返回 `validation.valid = true`。此结果只说明参数通过检查，作品能否读取还取决于来源与权限。

## 读返回时先核对哪些字段

下面的路径出自工具目录已有的字段记录（2026-12-02），`[*]` 表示列表中的一项。实际业务响应以当次来源为准。

| 返回内容 | 来源结果中的路径 |
| --- | --- |
| 标题 | `data.list[*].title` |
| 编号 | `data.list[*].id` |
| 收藏数量 | `data.list[*].media_count` |

## 正式调用和验收

正式路由为 `POST /api-hub/v1/tools/bilibili-collection-folders/run`。用自己的服务密钥作为 Bearer 凭据，提交以下请求体。示例将人民币上限设为 0；如果本次报价大于 0，先核对费用，再自行设定愿意承担的单次上限。飞书商品套餐另行计算。

```json
{
  "inputs": {
    "uid": "178360345"
  },
  "max_cny": 0
}
```

目录为空就记录未读到公开目录，不能写“该用户没有收藏内容”。

[本工具的当前说明与报价](https://api.talenlabs.com/api-hub/tools/bilibili-collection-folders) · [接入文档](https://api.talenlabs.com/api-hub/docs)
