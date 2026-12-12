# B 站直播分区名字变化时怎样维护分类表

TalenLabs · 2026 年 12 月 12 日

读取分区目录，把分区编号作为键，再保存显示名称；如果来源给出层级，将上级路径一并保留。人工使用的分类词另设一列。

## 准备一条输入

查看 B站直播大区及其子分区名称和编号。

该目录查询接受空对象 `{}`。保留查询时间，可以在来源更新后比较两份目录。

## 先核对参数

下面这条命令只检查参数格式和当前接口说明。复制运行后，查看 `validation.valid` 和 `status`，再决定是否取业务数据。

```sh
curl -fsS 'https://api.talenlabs.com/api-hub/v1/tools/inspect' \
  -H 'Content-Type: application/json' \
  --data '{"slug":"bilibili-live-areas","input":{},"validate":true}'
```

本文给出的输入已向线上参数检查接口提交，返回 `validation.valid = true`。此结果只说明参数通过检查，作品能否读取还取决于来源与权限。

## 读返回时先核对哪些字段

下面的路径出自工具目录已有的字段记录（2026-12-02），`[*]` 表示列表中的一项。实际业务响应以当次来源为准。

| 返回内容 | 来源结果中的路径 |
| --- | --- |
| 名称 | `data[*].name` |
| 编号 | `data[*].id` |
| 子分区名称 | `data[*].list[*].name` |

## 正式调用和验收

正式路由为 `POST /api-hub/v1/tools/bilibili-live-areas/run`。用自己的服务密钥作为 Bearer 凭据，提交以下请求体。示例将人民币上限设为 0；如果本次报价大于 0，先核对费用，再自行设定愿意承担的单次上限。飞书商品套餐另行计算。

```json
{
  "inputs": {},
  "max_cny": 0
}
```

改一次自定义中文简称，房间到分区的关联仍应保持。

[本工具的当前说明与报价](https://api.talenlabs.com/api-hub/tools/bilibili-live-areas) · [接入文档](https://api.talenlabs.com/api-hub/docs)
