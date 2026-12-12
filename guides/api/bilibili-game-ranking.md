# 比较 B 站游戏榜时，怎样固定同一个榜类

TalenLabs · 2026 年 12 月 12 日

先确认榜单类别及其编号，再获取页内条目。保留榜类、日期、页码和条目位置，榜单类别变化时另建观察。

## 准备一条输入

查看 B站游戏榜单中的游戏名称和游戏编号。

| 输入名 | 用途 | 传值要求 |
| --- | --- | --- |
| `ranking_type` | 1 热度，2 口碑，5 预约，6 新游，7 B指，11 端游 | 选填 |
| `page_num` | 页码，从 1 开始 | 选填，默认 `1` |
| `page_size` | 每页条数 | 选填，默认 `20` |

## 先核对参数

下面这条命令只检查参数格式和当前接口说明。复制运行后，查看 `validation.valid` 和 `status`，再决定是否取业务数据。

```sh
curl -fsS 'https://api.talenlabs.com/api-hub/v1/tools/inspect' \
  -H 'Content-Type: application/json' \
  --data '{"slug":"bilibili-game-ranking","input":{"page_num":1,"page_size":20},"validate":true}'
```

本文给出的输入已向线上参数检查接口提交，返回 `validation.valid = true`。此结果只说明参数通过检查，作品能否读取还取决于来源与权限。

## 读返回时先核对哪些字段

下面的路径出自工具目录已有的字段记录（2026-12-02），`[*]` 表示列表中的一项。实际业务响应以当次来源为准。

| 返回内容 | 来源结果中的路径 |
| --- | --- |
| 标题 | `data.hot_list[*].title` |
| 游戏编号 | `data.hot_list[*].game_base_id` |

## 正式调用和验收

正式路由为 `POST /api-hub/v1/tools/bilibili-game-ranking/run`。用自己的服务密钥作为 Bearer 凭据，提交以下请求体。示例将人民币上限设为 0；如果本次报价大于 0，先核对费用，再自行设定愿意承担的单次上限。飞书商品套餐另行计算。

```json
{
  "inputs": {
    "page_num": 1,
    "page_size": 20
  },
  "max_cny": 0
}
```

把两份榜单合并前核对类别一致；不同榜单中都排第一并不构成并列成绩。

[本工具的当前说明与报价](https://api.talenlabs.com/api-hub/tools/bilibili-game-ranking) · [接入文档](https://api.talenlabs.com/api-hub/docs)
