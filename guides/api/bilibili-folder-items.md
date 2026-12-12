# 如何把 B 站公开收藏夹内容整理成学习清单

TalenLabs · 2026 年 12 月 12 日

使用具体收藏夹编号取内容，保存原条目位置、视频标识和标题。手工标记“想看”“已看”另设列，刷新数据时仅更新来源字段。

## 准备一条输入

用收藏夹编号查看收录作品的 BV 号、标题和时长。

| 输入名 | 用途 | 传值要求 |
| --- | --- | --- |
| `folder_id` | 收藏夹id/collection folder id | 必填 |
| `pn` | 页码 | 选填，默认 `1` |

## 先核对参数

下面这条命令只检查参数格式和当前接口说明。复制运行后，查看 `validation.valid` 和 `status`，再决定是否取业务数据。

```sh
curl -fsS 'https://api.talenlabs.com/api-hub/v1/tools/inspect' \
  -H 'Content-Type: application/json' \
  --data '{"slug":"bilibili-folder-items","input":{"folder_id":"1756059545"},"validate":true}'
```

本文给出的输入已向线上参数检查接口提交，返回 `validation.valid = true`。此结果只说明参数通过检查，作品能否读取还取决于来源与权限。

## 读返回时先核对哪些字段

下面的路径出自工具目录已有的字段记录（2026-12-02），`[*]` 表示列表中的一项。实际业务响应以当次来源为准。

| 返回内容 | 来源结果中的路径 |
| --- | --- |
| 标题 | `data.medias[*].title` |
| 视频 BV 号 | `data.medias[*].bvid` |
| 时长（秒） | `data.medias[*].duration` |

## 正式调用和验收

正式路由为 `POST /api-hub/v1/tools/bilibili-folder-items/run`。用自己的服务密钥作为 Bearer 凭据，提交以下请求体。示例将人民币上限设为 0；如果本次报价大于 0，先核对费用，再自行设定愿意承担的单次上限。飞书商品套餐另行计算。

```json
{
  "inputs": {
    "folder_id": "1756059545"
  },
  "max_cny": 0
}
```

同一视频再次出现时，“已看”状态不因重新导入而消失。

[本工具的当前说明与报价](https://api.talenlabs.com/api-hub/tools/bilibili-folder-items) · [接入文档](https://api.talenlabs.com/api-hub/docs)
