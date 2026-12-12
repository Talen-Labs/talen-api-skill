# 想做 B 站热门快报，怎样取一页可复核的榜单

TalenLabs · 2026 年 12 月 12 日

记录请求页码、采集时间及实际返回条数，选择要报道的条目时保留序号与原视频链接。同日两次榜单也有可能不一样。

## 准备一条输入

读取 B 站官方当前热门视频，每页最多 10 条，返回标题、UP 主、播放、点赞、评论和视频链接。

| 输入名 | 用途 | 传值要求 |
| --- | --- | --- |
| `pn` | 页码 | 选填，默认 `1` |

## 先核对参数

下面这条命令只检查参数格式和当前接口说明。复制运行后，查看 `validation.valid` 和 `status`，再决定是否取业务数据。

```sh
curl -fsS 'https://api.talenlabs.com/api-hub/v1/tools/inspect' \
  -H 'Content-Type: application/json' \
  --data '{"slug":"bilibili-public-popular","input":{"pn":1},"validate":true}'
```

本文给出的输入已向线上参数检查接口提交，返回 `validation.valid = true`。此结果只说明参数通过检查，作品能否读取还取决于来源与权限。

## 把结果放回业务表

把“这页的前三条”写清，别在只取了一页时声称自己算出了全站实时热度。

## 正式调用和验收

正式路由为 `POST /api-hub/v1/tools/bilibili-public-popular/run`。用自己的服务密钥作为 Bearer 凭据，提交以下请求体。示例将人民币上限设为 0；如果本次报价大于 0，先核对费用，再自行设定愿意承担的单次上限。飞书商品套餐另行计算。

```json
{
  "inputs": {
    "pn": 1
  },
  "max_cny": 0
}
```

[本工具的当前说明与报价](https://api.talenlabs.com/api-hub/tools/bilibili-public-popular) · [接入文档](https://api.talenlabs.com/api-hub/docs)
