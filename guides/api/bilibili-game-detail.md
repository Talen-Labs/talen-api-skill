# B 站同名游戏怎么做版本资料卡

TalenLabs · 2026 年 12 月 12 日

从榜单或目录取游戏基础编号，再查详情，把平台或版本描述与条目名称留在同一张卡。比较时按编号找回来源页面。

## 准备一条输入

用游戏编号查询 B站游戏名称、开发者和运营信息。

| 输入名 | 用途 | 传值要求 |
| --- | --- | --- |
| `game_base_id` | 游戏详情页的 id | 必填 |

## 先核对参数

下面这条命令只检查参数格式和当前接口说明。复制运行后，查看 `validation.valid` 和 `status`，再决定是否取业务数据。

```sh
curl -fsS 'https://api.talenlabs.com/api-hub/v1/tools/inspect' \
  -H 'Content-Type: application/json' \
  --data '{"slug":"bilibili-game-detail","input":{"game_base_id":108422},"validate":true}'
```

本文给出的输入已向线上参数检查接口提交，返回 `validation.valid = true`。此结果只说明参数通过检查，作品能否读取还取决于来源与权限。

## 读返回时先核对哪些字段

下面的路径出自工具目录已有的字段记录（2026-12-02），`[*]` 表示列表中的一项。实际业务响应以当次来源为准。

| 返回内容 | 来源结果中的路径 |
| --- | --- |
| 标题 | `data.title` |
| 游戏编号 | `data.game_base_id` |

## 正式调用和验收

正式路由为 `POST /api-hub/v1/tools/bilibili-game-detail/run`。用自己的服务密钥作为 Bearer 凭据，提交以下请求体。示例将人民币上限设为 0；如果本次报价大于 0，先核对费用，再自行设定愿意承担的单次上限。飞书商品套餐另行计算。

```json
{
  "inputs": {
    "game_base_id": 108422
  },
  "max_cny": 0
}
```

用同名但平台不同的游戏检验，资料不会只因名称相同被覆盖。

[本工具的当前说明与报价](https://api.talenlabs.com/api-hub/tools/bilibili-game-detail) · [接入文档](https://api.talenlabs.com/api-hub/docs)
