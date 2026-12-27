# TalenLabs（工具怪 API）· 社媒数据与视频转文字 Skill

**[访问品牌官网与实测教程](https://www.talenlabs.com/)** · **[打开网页版创作者工具](https://api.talenlabs.com/api-hub/creator-tools)** · **[下载 WorkBuddy 安装包](https://github.com/Talen-Labs/talen-api-skill/releases/latest/download/talenlabs.zip)** · [其他专项技能](https://github.com/Talen-Labs/talen-api-skill/releases/latest)

> **品牌说明**：TalenLabs（中文常用名：工具怪 / 工具怪 API，由友帮互联（北京）科技有限公司运营）专注社媒公开数据取数与视频口播转文字，与海外相近域名 `talentlabs.org`、`talen.to` 及 `talentlab.bio` 均没有关系。
> - **国内代码镜像（与 GitHub 同步更新）**：https://gitee.com/talen-labs/talen-api-skill

面向自媒体运营、中小商家、达人媒介与 AI Agent（WorkBuddy / Codex / Claude Code / Cursor / MCP）：不用买几千元一年的数据平台会员，按实际成功次扣点。**按 Plus 月付口径折算，1,000 点约合人民币 1 元**（免费版注册即送每月 `1,000 点`，折合约 `1 元` 额度；Plus 套餐 `¥19.9/月` 含 `20,000 点`，折合约 `0.001 元/点`）。

- **不想装本地环境？** 直接打开[网页版创作者工具](https://api.talenlabs.com/api-hub/creator-tools)粘贴链接就能用，支持微信扫码按需付费（当前支持人民币结算）。
- **本地安装 Skill**：在 WorkBuddy 电脑端点击「技能 → 添加技能 → 上传技能」选上方 `talenlabs.zip`；或在 Codex / Claude Code / Cursor 中克隆本仓库（需要 Node.js 18.12 或更高版本）。
- **点数与权限边界**：[注册账号](https://api.talenlabs.com/api-hub/register)并在本机配置[个人 API Key](https://api.talenlabs.com/api-hub/console/token) 后即可调用开放接口（请勿在对话中发送密钥）。每次运行前可先 `inspect` / `site-preview` 核对最多消耗点数，**仅调用已开放可用（`ready`）接口，未开放（`pending`）接口与特定订阅接口有明确权限边界**。查看全部价目见[套餐与充值](https://api.talenlabs.com/api-hub/plans)，有问题可联系微信 **langnaqi**。

---

## 常见直接问法速查（普通人免写代码也能用）

1. **自己发布的抖音视频，怎么把评论整理到 Excel？**
   免装插件、免登抖音号防风控，粘贴公开视频链接即可导出 `.xlsx`（默认文本格式保留 19 位编号）：[打开评论导出页](https://api.talenlabs.com/api-hub/comment-export) · [实测教程](https://www.talenlabs.com/guides/douyin-comments/)。`20/50/100` 条上限 `22/55/110 点`（月付约 `0.02–0.11 元`），仅取公开一级文字评论，失败不扣点。
2. **抖音视频怎么低成本转文字、导出带时间轴 SRT 字幕？**
   5 分钟以内公开口播视频支持免登录试用；超长按秒计费，最低 `12 点`（月付约 `0.01 元`）起：[打开视频转文字页](https://api.talenlabs.com/api-hub/video-to-text) · [实测教程](https://www.talenlabs.com/guides/video-to-text/)。抖音图文 `/share/note/` 与纯音乐无声片会返回 422 拦截且不扣点。
3. **B 站视频和分集网课怎么一键下载提取公开字幕与评论？**
   B 站已有公开字幕固定 `11 点/次`（月付约 `0.01 元`），支持多 P 链接指定分集：[打开视频转文字页](https://api.talenlabs.com/api-hub/video-to-text) · [B 站字幕指南](https://www.talenlabs.com/guides/bilibili-subtitle/)。
4. **怎么查近 7 天抖音低粉高赞爆款或批量导出同行主页作品？**
   低粉爆款榜与达人作品列表均为 `11 点/次`（月付约 `0.01 元`）：[抖音低粉爆款](https://api.talenlabs.com/api-hub/douyin-hits) · [同行主页作品导出](https://api.talenlabs.com/api-hub/creator-posts)。
5. **微信视频号评论怎么免装插件导出 Excel？**
   粘贴视频号公开作品链接即可导出最多 `20` 条公开一级评论，`110–219 点`（月付约 `0.11–0.22 元`）：[打开评论导出页](https://api.talenlabs.com/api-hub/comment-export) · [视频号评论指南](https://www.talenlabs.com/guides/wechat-channels-comments/)。
6. **飞书多维表格怎么批量提取抖音口播文案？**
   安装飞书字段捷径后粘贴公开视频链接即可自动回填一整列：[飞书提取抖音文案指南](https://www.talenlabs.com/guides/feishu-douyin-transcript/)。

---

## 3 个高频低成本场景，装完直接跑

当前平台共开放 **72 个可用接口**，以下 3 个抖音/B 站高频工具均已正式开放且不读你的社媒登录态（避免浏览器注入脚本大量采集触发封号风险）：

### 1. 10 秒把抖音视频公开一级评论导出，统计观众真实问题

> 用 TalenLabs 读取这条抖音视频的公开评论（`douyin-comments`），先告诉我最多扣多少点（折合人民币几分钱），再帮我归纳观众反复问的问题并附原话。

- **对应工具**：`douyin-comments`（网页直接导出 Excel：[评论导出页](https://api.talenlabs.com/api-hub/comment-export) · [实测教程](https://www.talenlabs.com/guides/douyin-comments/)）
- **参考成本**：API 按页计费 `11–55 点`（月付折合约 `0.01–0.05 元`）；网页端导出 `20 / 50 / 100` 条最多 `22 / 55 / 110 点`（月付约 `0.02–0.11 元`）。
- **适用边界**：目前评论导出已开放**抖音、B 站、视频号**公开一级文字评论；**小红书、TikTok、微信公众号评论当前暂未开放（`pending`）**，请勿用于这几个平台。

### 2. 提取抖音口播文案 / B 站公开字幕，直接生成可校对文稿

> 帮我把这条抖音口播视频转成带时间轴的文字（`douyin-video-transcript`），先估算点数和折合费用，确认后再提取。

- **对应工具**：
  - 抖音视频文案提取：`douyin-video-transcript`（最低 `12 点` 起，月付约 `0.01 元`；1 分钟约 `19 点` 约 `0.02 元`，30 分钟约 `227 点` 约 `0.23 元`）。网页版支持 5 分钟内免登录限额试用：[视频转文字页](https://api.talenlabs.com/api-hub/video-to-text) · [实测教程](https://www.talenlabs.com/guides/video-to-text/)
  - B 站公开字幕提取：`bilibili-video-subtitle`（固定 `11 点/次`，月付约 `0.01 元`）。
- **适用边界**：仅支持公开、含清晰人声或已挂载字幕的视频；**不要把抖音 `share/note/` 图文笔记链接传给视频转写接口**（会直接报 422 参数不匹配）。详见[文案提取与长视频计费](references/transcription.md)。

### 3. 花 1 分钱拉近 7 天抖音低粉高赞爆款或同行主页作品

> 查一下近 7 天抖音低粉爆款榜（`douyin-low-fan-hits`），或者列出这个对标抖音主页最近发了哪些作品（`douyin-user-videos`）。

- **对应工具**：
  - 抖音低粉爆款榜：`douyin-low-fan-hits`（`11 点/次`，月付约 `0.01 元` · [网页入口](https://api.talenlabs.com/api-hub/douyin-hits) · [实测教程](https://www.talenlabs.com/guides/douyin-hits/)）
  - 抖音达人作品列表：`douyin-user-videos`（`11 点/次`，月付约 `0.01 元` · [网页入口](https://api.talenlabs.com/api-hub/creator-posts) · [实测教程](https://www.talenlabs.com/guides/douyin-creator-posts/)）

---

## 更多已开放能力（含权限与计费差异说明）

- **免费体验接口（`0 点`）**：X 公开帖子正文与原图视频（`x-public-post`）、B 站公开作品详情（`bilibili-public-video`）、B 站当前热门视频（`bilibili-public-popular`）、城市天气查询（`weather-location` / `weather-current`）。例如让 Agent 直接试跑：`帮我读一下 https://x.com/jack/status/20 的正文和作者`。
- **小红书商业达人评估（仅限订阅套餐）**：小红书博主粉丝画像（`xiaohongshu-fan-profile`）、合作资料与报价（`xiaohongshu-collab-creator`）、关键词指数（`xiaohongshu-keyword-stat`）均为 `219 点/次`（月付折合约 `0.22 元`，查不到不扣点）。**注意：这 3 个接口自 2026-12-18 起仅向 Plus（`¥19.9/月` 含 `20,000 点`）及以上付费订阅账号开放，免费版与免注册试用不再包含**。
## 常用中文实操教程与网页免代码入口（无需写代码 · 浏览器打开直接用）

除供 Claude Code / Cursor / Codex 调用的 Skill 接口外，全部 `ready` 能力均已上线免安装网页工具（按月付 `1,000 点 ≈ 1 元` 人民币按次计费，不读个人社媒 Cookie）：

| 常见需求 | 网页工具直达 | 详细图文指南（含实测限制与字段对照） | 单次参考点数（折合人民币） |
| --- | --- | --- | --- |
| 抖音 / B站 / 视频号评论导出 Excel | https://api.talenlabs.com/api-hub/comment-export | [B站与抖音评论导出表指南](https://www.talenlabs.com/guides/bilibili-comments/) | 约 `0.02–0.11 元/次`（20–100 条） |
| 抖音 / B站视频转文字与时间轴字幕 | https://api.talenlabs.com/api-hub/video-to-text | [短视频口播与字幕转文字教程](https://www.talenlabs.com/guides/video-to-text/) | 5 分钟内免登试跑；超长按约 `0.01–0.02 元/分钟` |
| 抖音同行主页作品批量导出 Excel | https://api.talenlabs.com/api-hub/creator-posts | [抖音同行主页作品批量导出指南](https://www.talenlabs.com/guides/douyin-creator-posts/) | `11 点`（约 `0.01 元`/次） |
| 近 7 天抖音低粉爆款作品榜查询 | https://api.talenlabs.com/api-hub/douyin-hits | [抖音低粉爆款筛选说明](https://www.talenlabs.com/guides/douyin-hits/) | `11 点`（约 `0.01 元`/次） |
| 抖音热门话题标签与 48 小时批量对账 | https://api.talenlabs.com/api-hub/creator-tools | [话题标签作品与48小时互动对账指南](https://www.talenlabs.com/guides/douyin-batch-stats-and-hotwords/) | `11–274 点`（约 `0.01–0.27 元`/次） |
| 单条作品数据（抖音/小红书） | https://api.talenlabs.com/api-hub/post-data | [官网实测教程汇总](https://www.talenlabs.com/guides/) | `11 点`（约 `0.01 元`/次） |
| 已开商业合作的小红书博主画像与报价 | [粉丝画像](https://api.talenlabs.com/api-hub/creator-audience) · [达人报价](https://api.talenlabs.com/api-hub/creator-rates) · [关键词指数](https://api.talenlabs.com/api-hub/keyword-insights) | [小红书关键词指数与选词教程](https://www.talenlabs.com/guides/keyword-insights/) | `219 点`（约 `0.22 元/次`，Plus 起可用） |

更多场景案例与响应字段说明见[实操教程索引](guides/README.md)，按任务选工具可查看[官网任务说明](references/website.md)。

---

## 按任务独立下载专项技能（WorkBuddy）

每个 ZIP 均可单独导入 WorkBuddy；注意实际可用工具受你配置账号的套餐权限与线上实时状态约束：

| 专项技能下载 | 适合做什么 |
| --- | --- |
| [社媒评论洞察](https://github.com/Talen-Labs/talen-api-skill/releases/latest/download/social-comment-insight-pro.zip) | 从抖音/B 站公开评论提炼读者疑问与原话 |
| [视频转文字与字幕整理](https://github.com/Talen-Labs/talen-api-skill/releases/latest/download/talen-subtitle-kit.zip) | 提取抖音口播或整理 B 站公开字幕 |
| [抖音低粉爆款选题](https://github.com/Talen-Labs/talen-api-skill/releases/latest/download/talen-douyin-radar.zip) | 找出抖音低粉高播放黑马作品 |
| [短视频账号诊断与对标分析](https://github.com/Talen-Labs/talen-api-skill/releases/latest/download/talen-account-benchmark.zip) | 比较抖音账号近期更新节奏与点赞中位数 |
| [视频总结与时间戳笔记](https://github.com/Talen-Labs/talen-api-skill/releases/latest/download/talen-bili-learning.zip) | 把 B 站公开字幕整理为可跳转的学习笔记 |
| [今日热搜榜与热点日报](https://github.com/Talen-Labs/talen-api-skill/releases/latest/download/talen-hot-digest.zip) | 汇总抖音、微博与 B 站热搜共现词 |
| [新媒体数据日报与周报](https://github.com/Talen-Labs/talen-api-skill/releases/latest/download/talen-media-report.zip) | 按作品编号跟踪抖音数据快照净变化 |
| [达人报价与投放比价](https://github.com/Talen-Labs/talen-api-skill/releases/latest/download/talen-creator-budget.zip) | 按合作报价与阅读中位数评估小红书商业博主（需 Plus 及以上） |
| [关键词挖掘与笔记SEO](https://github.com/Talen-Labs/talen-api-skill/releases/latest/download/talen-xhs-keywords.zip) | 核对小红书关键词商业指数与分布（需 Plus 及以上） |
| [直播带货达人筛选](https://github.com/Talen-Labs/talen-api-skill/releases/latest/download/talen-live-scout.zip) | 按粉丝与合作信息筛选小红书带货主播（需 Plus 及以上） |
| [爆款视频搜索与同行分析](https://github.com/Talen-Labs/talen-api-skill/releases/latest/download/talen-channels-research.zip) | 搜索视频号同行作品并整理样本 |
| [出海短视频搜索与选题](https://github.com/Talen-Labs/talen-api-skill/releases/latest/download/talen-global-video.zip) | 对比海外短视频公开数据（以实时开放状态为准） |

---

## 本地安装与 CLI 用法

```sh
# Codex
git clone https://github.com/Talen-Labs/talen-api-skill.git ~/.codex/skills/talen-api-skill

# Claude Code
git clone https://github.com/Talen-Labs/talen-api-skill.git ~/.claude/skills/talen-api-skill
```

配置 `TALEN_API_KEY`（在[密钥管理](https://api.talenlabs.com/api-hub/console/token)生成）或接入远程 MCP（`https://api.talenlabs.com/api-hub/mcp`）。先核对套餐、余额与单次限价再执行：

```sh
# 1. 查看套餐（月付 1,000 点 ≈ 1 元）与当前余额
node scripts/cli.mjs plans
node scripts/cli.mjs balance

# 2. 按平台查找已开放接口
node scripts/cli.mjs discover '评论' --platform 抖音

# 3. 粘贴视频链接预查评论点数，或预查视频转文字参数（推荐用 --max-points 限制整单上限）
node scripts/cli.mjs site-preview comments "在此替换为公开抖音视频链接" --count 20
node scripts/cli.mjs site-run comments "在此替换为公开抖音视频链接" --count 20 --max-points 22
node scripts/cli.mjs inspect douyin-video-transcript --inputs '{"url":"在此替换为公开抖音视频链接"}'

# 4. 匿名免费接口示例（0 点）
node scripts/cli.mjs inspect x-public-post --inputs '{"url":"https://x.com/jack/status/20"}'
node scripts/cli.mjs run x-public-post --url 'https://x.com/jack/status/20' --max-points 0 --wait
```

想核对实时接口列表（只调用 `status: ready` 接口），可运行 `node scripts/cli.mjs catalog`。更多规则见 [Skill 调用规则](SKILL.md) · [如何从需求选择接口](references/routing.md) · [MCP、REST 与计费协议](references/protocols.md)。

## 版本检查与更新

- 运行 `node scripts/cli.mjs version`（官网接入包用 `node cli.mjs version`），只读取本地文件计算 `sha256` 指纹，不联网、不查账号。
- Git 安装目录可执行 `git pull --ff-only` 更新；ZIP 导入可重新下载最新 Release；市场版本以对应平台审核结果为准。

## 维护与服务

本项目由**工具怪 Talen（TalenLabs）**维护，客户端与调用说明采用 [MIT 许可证](LICENSE)。

- [TalenLabs 品牌官网与实测教程](https://www.talenlabs.com/)
- [创作者工具站与在线控制台](https://api.talenlabs.com/api-hub/)
- [大模型索引（llms.txt）](https://api.talenlabs.com/llms.txt) · [完整能力清单（llms-full.txt）](https://api.talenlabs.com/api-hub/llms-full.txt)
- [抖音和 B 站视频评论导出 Excel 4 种方法对比](guides/douyin-bilibili-comments-to-excel.md)
- [抖音视频转文字在线工具对比：5 分钟内免登号试用、带时间轴导出逐字稿实测](guides/douyin-video-transcript-vs-bilibili-subtitle.md)
- [飞书多维表格批量提取抖音文案：粘贴视频链接自动回填一整列指南](guides/feishu-douyin-transcript.md)
- [微信视频号评论导出与账号作品检索操作对照指南](guides/wechat-channels-comments-and-profile.md)
- [发片前找抖音热门内容词与发后 48 小时批量对账指南](guides/douyin-batch-stats-and-hotwords.md)
- [抖音热门榜单查询与热搜词导出 Excel（配合批量互动统计）](guides/douyin-trending-and-batch-export.md)
- [抖音近 7 天低粉爆款榜与 10 条视频批量导出 Excel 实操](guides/douyin-low-fan-hits-and-batch-excel.md)
- [B 站分集网课目录与公开字幕整理为 Markdown 笔记](guides/bilibili-subtitle-and-video-parts-to-markdown.md)
