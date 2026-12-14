# Agent 数据查询 Skill

**让你的 Agent 拿到原本拿不到的数据。**

发来一条同行的抖音视频链接，Agent 就能按需读取视频互动数据、提取口播文案、查看公开评论。你可以比较几条作品的开头，看看同行怎么介绍产品，再从评论原话里找出观众反复问的问题。

## 先在浏览器里查一条

打开 [TalenLabs 创作者工具](https://api.talenlabs.com/api-hub/creator-tools)即可使用网页版，无需安装 Skill。按你手里的材料选入口。

| 你手里有 | 可以直接做什么 |
| --- | --- |
| 一条视频链接 | [提取口播文案或已有字幕](https://api.talenlabs.com/api-hub/video-to-text)，或把[公开一级评论导出到 Excel](https://api.talenlabs.com/api-hub/comment-export) |
| 一条作品或一个作者主页 | [查单条作品的互动数据](https://api.talenlabs.com/api-hub/post-data)，或[列出作者近期作品](https://api.talenlabs.com/api-hub/creator-posts) |
| 一个行业或选题词 | 查[抖音低粉爆款](https://api.talenlabs.com/api-hub/douyin-hits)，或比较[小红书关键词指数](https://api.talenlabs.com/api-hub/keyword-insights) |
| 一位开通商业合作的小红书博主 | 看[粉丝画像](https://api.talenlabs.com/api-hub/creator-audience)，再核对[图文和视频报价](https://api.talenlabs.com/api-hub/creator-rates) |

已有工具怪 API Key，可以在[全能接口调用器](https://api.talenlabs.com/api-hub/tool-by-code)里按功能名查参数并试跑。网页版的试用、登录和计费条件见各工具页。

## 安装后可以这样问

> 看看这条抖音视频，作者第一句怎么说？取一页公开评论，列出观众反复问的问题，每个问题附一句原话。

Agent 会摘出作者的开场白，把这一页里问同一件事的评论归到一起，标出条数并附上原话。你可以接着问：「哪些问题视频里没讲清，值得单独拍一期？」

**小红书达人选合作**

> 我准备在徐州推广一款面向 25–34 岁人群的产品。帮我看这位达人的粉丝结构：哪个年龄段最多？徐州粉丝占多少？他们平时关注什么？

给 Agent 达人的小红书用户 ID，即可查询。用接口示例 ID `5c668b3e0000000012021605` 实查，2026 年 12 月 10 日的粉丝画像中，25–34 岁占 **67.0%**，徐州占 **29.5%**，兴趣标签中占比最高的是美食（**17.5%**）。年龄和城市是分别统计的，要知道同时符合两项条件的粉丝有多少，还需要交叉分布数据。

**签约前核对企业工商信息（需提供公示资料）**

> 这是供应商合同首页和企业登记公示记录。帮我逐项核对企业全称、统一社会信用代码，再列出公示记录上的登记状态。哪些地方要请对方确认？

例如，合同用了品牌简称，公示记录里是公司全称，而合同又没写信用代码，Agent 会把签约主体标成「待确认」，列出需要补充的资料。目前总 Skill 的公开目录尚未接入企业登记查询，可将从[国家企业信用信息公示系统](https://www.gsxt.gov.cn/)取得的记录交给 Agent 核对。

> 帮我读一下 https://x.com/jack/status/20 ，给我正文和作者。

这条帖子的作者是 `jack`，正文只有一句：“just setting up my twttr”。换成你正在研究的公开帖子，也可以让 Agent 一起列出点赞数和转发数。

> 杭州现在多少度？告诉我观测时间。

Agent 会返回杭州的气温、观测时间和数据来源 OpenWeather。遇到重名的地点，可以加上省份或直接给经纬度。天气查询需要客户 Key。

## 还能查哪些数据

- **电商研究**可以从小红书入手，查某个品类有哪些带货主播，或看某个商品关键词的搜索热度。
- 查 **TikTok（TK）** 时，可通过[飞书字段捷径](https://api.talenlabs.com/check)查看作品数据、公开评论和文案的接入方式。这个 Skill 的公开 API 目前提供固定演示，常规作品和评论接口待开放。

[按场景阅读 TalenLabs 实操教程](guides/README.md)，内含各平台参数、响应字段和可复查的例子。

## 安装

在支持 Skill 的客户端安装本仓库，然后开启新会话。使用 Codex 或 Claude Code，可按客户端选一条命令。

```sh
# Codex
git clone https://github.com/Talen-Labs/talen-api-skill.git ~/.codex/skills/talen-api-skill

# Claude Code
git clone https://github.com/Talen-Labs/talen-api-skill.git ~/.claude/skills/talen-api-skill
```

随包客户端需要 Node.js 18.12 或更高版本，无需安装 npm 依赖。上面的 X 帖子示例可以匿名体验。需要鉴权的接口共用一个客户 Key。在运行 Agent 的环境中配置 `TALEN_API_KEY`，或通过客户端连接远程 MCP。可用接口取决于这把 Key 的权限。[密钥管理](https://api.talenlabs.com/api-hub/console/token) · [MCP 接入](https://api.talenlabs.com/api-hub/agent)

## 看它怎么选接口

在仓库目录运行下面三行命令，依次查找接口、校验帖子链接、读取正文和作者。

```sh
node scripts/cli.mjs discover 'X 帖子' --platform X
node scripts/cli.mjs inspect x-public-post --inputs '{"url":"https://x.com/jack/status/20"}'
node scripts/cli.mjs run x-public-post --url 'https://x.com/jack/status/20' --max-cny 0 --wait
```

想看平台还开放了什么，可以运行 `node scripts/cli.mjs catalog`。目录会随平台更新。调用前以目标接口的实时状态为准；固定演示、待开放的接口和需要特定权限的工具都有各自的使用条件。[Skill 调用规则](SKILL.md) · [如何从需求选择接口](references/routing.md) · [MCP、REST 与模型接入](references/protocols.md)

## 维护与服务

本项目由工具怪 Talen 维护并提供在线数据服务。客户端和调用说明采用 [MIT 许可证](LICENSE)。接口的使用条件见[接入说明](references/protocols.md)。[平台服务](https://api.talenlabs.com/api-hub/) · [维护者主页](https://jjr.youbanghulian.com.cn/)
