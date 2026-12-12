# 先列出 B 站游戏榜分类，再决定追踪哪个榜

TalenLabs · 2026 年 12 月 12 日

把可查询的榜类及编号做成字典。运营人员看到的是中文榜名，程序保存来源编号，选择发生变化时单独留下记录。

## 准备一条输入

列出可用于 B站游戏热榜的分类名称和分类编号。

该目录查询接受空对象 `{}`。保留查询时间，可以在来源更新后比较两份目录。

## 先核对参数

下面这条命令只检查参数格式和当前接口说明。复制运行后，查看 `validation.valid` 和 `status`，再决定是否取业务数据。

```sh
curl -fsS 'https://api.talenlabs.com/api-hub/v1/tools/inspect' \
  -H 'Content-Type: application/json' \
  --data '{"slug":"bilibili-game-rank-types","input":{},"validate":true}'
```

本文给出的输入已向线上参数检查接口提交，返回 `validation.valid = true`。此结果只说明参数通过检查，作品能否读取还取决于来源与权限。

## 读返回时先核对哪些字段

下面的路径出自工具目录已有的字段记录（2026-12-02），`[*]` 表示列表中的一项。实际业务响应以当次来源为准。

| 返回内容 | 来源结果中的路径 |
| --- | --- |
| 榜单名称 | `data[*].rank_name` |
| 榜单类型编号 | `data[*].rank_type` |

## 正式调用和验收

正式路由为 `POST /api-hub/v1/tools/bilibili-game-rank-types/run`。用自己的服务密钥作为 Bearer 凭据，提交以下请求体。示例将人民币上限设为 0；如果本次报价大于 0，先核对费用，再自行设定愿意承担的单次上限。飞书商品套餐另行计算。

```json
{
  "inputs": {},
  "max_cny": 0
}
```

对字典中的一个榜类打开对应榜单印证。避免把中文名称直接传给要求编号的参数。

[本工具的当前说明与报价](https://api.talenlabs.com/api-hub/tools/bilibili-game-rank-types) · [接入文档](https://api.talenlabs.com/api-hub/docs)
