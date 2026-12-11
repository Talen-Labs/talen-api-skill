# 工具怪 API Skill

让 Agent 按任务选用工具怪 API。你可以给它一条帖子链接、一个地名，或者只说想拿什么数据。它会查平台当天的工具目录，找到对应接口，核对输入、价格和权限，再把结果带回对话。各项需要鉴权的服务共用一个客户 API Key，实际权限以该 Key 为准。

## 安装后可以这样问

> 帮我读一下 https://x.com/jack/status/20 ，给我正文和作者。

这句话需要查询**帖子详情**。Agent 通过 `x-public-post` 读取这条链接。在无需 Key 的实测中，接口返回作者 `jack`，正文为 “just setting up my twttr”，费用为 0 元。你可以换成其他公开帖子。

> 杭州现在多少度？告诉我观测时间。

这句话需要查询**实时天气**。Agent 使用 `weather-current`；遇到地名歧义，可以先用 `weather-location` 确定经纬度。天气查询当前单价为 0 元，需要客户 Key。回答带上观测时间和 OpenWeather 来源。

> 这条抖音视频的观众在问什么？先告诉我取一页评论多少钱。

这次要的是**评论原文**。Agent 检查链接能匹配哪个评论接口、实际取多少条、这一页怎么计费。用户只问报价时，到这里就能回答。已有执行授权时，再按预算取评论并归纳问题。

## 安装

在支持 Skill 的客户端安装本仓库，然后开启新会话。使用 Codex 或 Claude Code，可按客户端选一条命令。

```sh
# Codex
git clone https://github.com/Talen-Labs/talen-api-skill.git ~/.codex/skills/talen-api-skill

# Claude Code
git clone https://github.com/Talen-Labs/talen-api-skill.git ~/.claude/skills/talen-api-skill
```

随包客户端需要 Node.js 18.12 或更高版本，无需安装 npm 依赖。第一条 X 示例可以匿名体验。要用客户 Key，在运行 Agent 的环境中配置 `TALEN_API_KEY`。支持远程 MCP 的客户端也可以连接工具怪服务。[密钥管理](https://api.talenlabs.com/api-hub/console/token) · [MCP 接入](https://api.talenlabs.com/api-hub/agent)

## 看它怎么选接口

在仓库目录运行。前两行只查目录、校验参数；最后一行实际取数，最高单价为 0 元。

```sh
node scripts/cli.mjs discover 'X 帖子' --platform X
node scripts/cli.mjs inspect x-public-post --inputs '{"url":"https://x.com/jack/status/20"}'
node scripts/cli.mjs run x-public-post --url 'https://x.com/jack/status/20' --max-cny 0 --wait
```

想看平台还开放了什么，可以运行 `node scripts/cli.mjs catalog`。目录会随平台更新。调用前以目标接口的实时状态为准；固定演示、待开放的接口和需要特定权限的工具都有各自的使用条件。[Skill 调用规则](SKILL.md) · [如何从需求选择接口](references/routing.md) · [MCP、REST 与模型接入](references/protocols.md)

## 维护与服务

本项目由 **工具怪 Talen** 维护。客户端和调用说明采用 [MIT 许可证](LICENSE)。在线数据由工具怪 API 提供，费用按对应接口的报价和实际回执结算。[平台服务](https://api.talenlabs.com/api-hub/) · [维护者主页](https://jjr.youbanghulian.com.cn/)
