# Agent 数据查询 Skill

**让你的 Agent 拿到原本拿不到的数据。**

发来一条同行的抖音视频链接，Agent 就能按需读取视频互动数据、提取口播文案、查看公开评论。你可以比较几条作品的开头，看看同行怎么介绍产品，再从评论原话里找出观众反复问的问题。

## 安装后可以这样问

> 看看这条抖音视频，作者第一句怎么说？取一页公开评论，列出观众反复问的问题，每个问题附一句原话。

Agent 会摘出作者的开场白，把这一页里问同一件事的评论归到一起，标出条数并附上原话。你可以接着问：「哪些问题视频里没讲清，值得单独拍一期？」

> 帮我读一下 https://x.com/jack/status/20 ，给我正文和作者。

这条帖子的作者是 `jack`，正文只有一句：“just setting up my twttr”。换成你正在研究的公开帖子，也可以让 Agent 一起列出点赞数和转发数。

> 杭州现在多少度？告诉我观测时间。

Agent 会返回杭州的气温、观测时间和数据来源 OpenWeather。遇到重名的地点，可以加上省份或直接给经纬度。天气查询需要客户 Key。

## 还能查哪些数据

- **电商研究**可以从小红书入手，查某个品类有哪些带货主播，或看某个商品关键词的搜索热度。
- 查 **TikTok（TK）** 时，可通过[飞书字段捷径](https://api.talenlabs.com/check)查看作品数据、公开评论和文案的接入方式。这个 Skill 的公开 API 目前提供固定演示，常规作品和评论接口待开放。
- **工商数据**方面，企业登记查询暂未列入公开工具目录。可用接口以[实时目录](https://api.talenlabs.com/api-hub/v1/tools)为准。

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
