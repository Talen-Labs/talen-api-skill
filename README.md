# TalenLabs · 社媒数据查询 Skill

**[下载 WorkBuddy 安装包](https://github.com/Talen-Labs/talen-api-skill/releases/latest/download/talenlabs.zip)** · [官网备用下载](https://api.talenlabs.com/api-hub/agent) · [官网创作者工具](https://api.talenlabs.com/api-hub/creator-tools) · [其他专项技能](https://github.com/Talen-Labs/talen-api-skill/releases/latest)

WorkBuddy 电脑端打开「技能 → 添加技能 → 上传技能」，直接选上面的 `talenlabs.zip`。用 Codex、Claude Code 或 Cursor 时，可以安装这个仓库。两种安装方式选一种即可。需要 Node.js 18.12 或更高版本。

- 同一设备的 TalenLabs 系列技能共享一次 1000 点免注册试用，首次查余额或按点取数时领取。受网络和当日试用额度限制。安装多个技能不会重复赠送。
- [注册](https://api.talenlabs.com/api-hub/register)后免费版每月 1000 点。在本机配置[本人 API Key](https://api.talenlabs.com/api-hub/console/token) 后，与官网共享账号点数。设备赠点与账号点数分开使用。请勿把密钥发在对话里。
- 先核对点数，再决定是否运行。没有点数时可查看[套餐与充值](https://api.talenlabs.com/api-hub/plans)或联系微信 **langnaqi**。不会自动改用钱包。WorkBuddy 自身的模型费用由 WorkBuddy 单独计算。

## 试试查询评论

> 用 TalenLabs 看看这篇小红书笔记下大家都在问什么。先告诉我最多扣多少点，再决定是否查询。

粘贴笔记链接即可。小红书分享短链走[官网评论导出](https://api.talenlabs.com/api-hub/comment-export)，一次最多查 20 条公开一级评论。只按取得的评论分析，不把网页显示的总数当作已读取的条数。

发来一条同行的抖音视频链接，Agent 就能按需读取视频互动数据、提取口播文案、查看公开评论。你可以比较几条作品的开头，看看同行怎么介绍产品，再从评论原话里找出观众反复问的问题。

## 只想解决一件事时

可以直接下载下面的专项技能。每个 ZIP 都能独立导入，和通用版共享同一份设备试用额度。这里提供手动安装包，WorkBuddy 市场的版本和上架时间以平台展示为准。

| 按任务下载 | 适合做什么 |
| --- | --- |
| [今日热搜榜与热点日报](https://github.com/Talen-Labs/talen-api-skill/releases/latest/download/talen-hot-digest.zip) | 汇总抖音、微博和 B 站热搜，找出多个榜单都出现的词 |
| [关键词挖掘与笔记SEO](https://github.com/Talen-Labs/talen-api-skill/releases/latest/download/talen-xhs-keywords.zip) | 从小红书下拉词找长尾问题，核对搜索指数 |
| [短视频账号诊断与对标分析](https://github.com/Talen-Labs/talen-api-skill/releases/latest/download/talen-account-benchmark.zip) | 比较抖音账号近期的更新节奏和典型点赞数 |
| [爆款视频搜索与同行分析](https://github.com/Talen-Labs/talen-api-skill/releases/latest/download/talen-channels-research.zip) | 搜索视频号同行作品，按赞数和作者整理样本 |
| [视频总结与时间戳笔记](https://github.com/Talen-Labs/talen-api-skill/releases/latest/download/talen-bili-learning.zip) | 把 B 站公开字幕整理为可跳转的学习笔记 |
| [出海短视频搜索与选题](https://github.com/Talen-Labs/talen-api-skill/releases/latest/download/talen-global-video.zip) | 对比 TikTok 与 YouTube 的商品视频选题 |
| [直播带货达人筛选](https://github.com/Talen-Labs/talen-api-skill/releases/latest/download/talen-live-scout.zip) | 按粉丝与直播表现筛选小红书带货主播 |
| [新媒体数据日报与周报](https://github.com/Talen-Labs/talen-api-skill/releases/latest/download/talen-media-report.zip) | 按作品编号计算两次抖音数据快照之间的净变化 |
| [抖音低粉爆款选题](https://github.com/Talen-Labs/talen-api-skill/releases/latest/download/talen-douyin-radar.zip) | 找出抖音低粉高播放作品 |
| [达人报价与投放比价](https://github.com/Talen-Labs/talen-api-skill/releases/latest/download/talen-creator-budget.zip) | 按合作报价和阅读中位数筛选小红书博主 |
| [社媒评论洞察](https://github.com/Talen-Labs/talen-api-skill/releases/latest/download/social-comment-insight-pro.zip) | 从公开评论提炼读者疑问与原话 |
| [视频转文字与字幕整理](https://github.com/Talen-Labs/talen-api-skill/releases/latest/download/talen-subtitle-kit.zip) | 提取口播或整理字幕文件 |

## 先在浏览器里查一条

打开 [TalenLabs 创作者工具](https://api.talenlabs.com/api-hub/creator-tools)即可使用网页版，无需安装 Skill。按你手里的材料选入口。

| 你手里有 | 可以直接做什么 |
| --- | --- |
| 一条视频链接 | [提取口播文案或已有字幕](https://api.talenlabs.com/api-hub/video-to-text)，或把[公开一级评论导出到 Excel](https://api.talenlabs.com/api-hub/comment-export) |
| 一条作品或一个作者主页 | [查单条作品的互动数据](https://api.talenlabs.com/api-hub/post-data)，或[列出作者近期作品](https://api.talenlabs.com/api-hub/creator-posts) |
| 一个行业或选题词 | 查[抖音低粉爆款](https://api.talenlabs.com/api-hub/douyin-hits)，或比较[小红书关键词指数](https://api.talenlabs.com/api-hub/keyword-insights) |
| 一位开通商业合作的小红书博主 | 看[粉丝画像](https://api.talenlabs.com/api-hub/creator-audience)，再核对[图文和视频报价](https://api.talenlabs.com/api-hub/creator-rates) |

已有工具怪 API Key，可以在[全能接口调用器](https://api.talenlabs.com/api-hub/tool-by-code)里按功能名查参数并试跑。网页版的试用、登录和计费条件见各工具页。

## 长视频怎样算点数？

可以先问「这条 30 分钟的视频提取全文要多少点？先报个价」。支持按时长扣点的接口会按整条视频估算，30 分钟按 1,800 秒算，取作品的费用只算一次。一个账号下的 Key 共享点数。已有字幕可以直接读取时，按字幕接口单独报价。

普通 API 和 Skill 的抖音、小红书口播转写按实际时长扣点，可处理超过 5 分钟的视频。飞书字段捷径仍限 5 分钟。详见[文案提取与长视频计费](references/transcription.md)。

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
- 查 **TikTok** 作品、评论或字幕时，先核对[官网任务](references/website.md)的实时状态和报价。通用 API 目录里的同名演示不能代替真实查询。[飞书字段捷径](https://api.talenlabs.com/check)使用独立套餐。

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

## 核对点数和状态

```sh
node scripts/cli.mjs plans
node scripts/cli.mjs balance
node scripts/cli.mjs site-preview comments "在这里替换为公开小红书笔记链接" --count 20
```

官网任务用同一组输入和预查返回的 `points` 作为 `site-run` 的 `--max-points`，用 `site-status` 查结果。通用接口用 `inspect` 查看 `point_price`，用 `run --max-points` 限制整单点数，具体以实际回执为准。部分功能需要正式账号或单独权限。旧版 `--max-cny` 按人民币单次限价，不能与点数混用。MCP 连接使用本人授权。

## 看它怎么选接口

在仓库目录运行下面三行命令，依次查找接口、校验帖子链接、读取正文和作者。

```sh
node scripts/cli.mjs discover 'X 帖子' --platform X
node scripts/cli.mjs inspect x-public-post --inputs '{"url":"https://x.com/jack/status/20"}'
node scripts/cli.mjs run x-public-post --url 'https://x.com/jack/status/20' --max-cny 0 --wait
```

想看平台还开放了什么，可以运行 `node scripts/cli.mjs catalog`。目录会随平台更新。调用前以目标接口的实时状态为准；固定演示、待开放的接口和需要特定权限的工具都有各自的使用条件。[Skill 调用规则](SKILL.md) · [如何从需求选择接口](references/routing.md) · [MCP、REST 与模型接入](references/protocols.md)

## 检查版本

在技能目录里运行 `node scripts/cli.mjs version`。官网接入包使用 `node cli.mjs version`。只读取本地文件，不查账号、不联网。两边输出的 `sha256` 相同，说明运行的是同一份核心代码。你也可以对助手说「帮我检查 TalenLabs 核心版本，只查本地」。

## 更新安装

本仓库和[官网 Agent 接入包](https://api.talenlabs.com/api-hub/agent)共用同一个 [CLI](scripts/cli.mjs)。已用 Git 安装的用户可在安装目录执行 `git pull --ff-only`，手动导入的用户可重新下载最新 ZIP。市场安装请以平台审核后的更新为准。安装包不会在后台下载并执行新程序。

## 维护与服务

本项目由工具怪 Talen 维护并提供在线数据服务。客户端和调用说明采用 [MIT 许可证](LICENSE)。接口的使用条件见[接入说明](references/protocols.md)。[平台服务](https://api.talenlabs.com/api-hub/) · [维护者主页](https://jjr.youbanghulian.com.cn/)
