# 按行业关键词找抖音视频并把长口播转成纯文字：网页工具与开源脚本对照

做行业内容调研或起号选题时，常见做法是先按关键词拉一批近期讨论度较高的视频，排除掉纯音乐短片，再把十几到三十分钟的长口播转成文字稿留底。

平时想顺手解决这件事，可以按自己手里的数据量和设备条件，选网页直接查或者本地跑开源模型。

## 网页工具和本地开源方案的差别

| 维度 | 本地开源脚本（如 `video-content-extractor` / `AI-Video-Transcriber` / `video2text`） | TalenLabs（工具怪）网页工具与接口 |
| --- | --- | --- |
| 运行方式 | 需装 Python/桌面端及模型权重，吃本地显卡与硬盘 | 打开浏览器贴词/贴链接直接跑，也提供 CLI 与 API |
| 账号与环境要求 | 部分抓取需自管环境或限频（如 B 站高频易遇 `-412`） | 不绑定、不读取个人抖音或 B 站账号登录态 |
| 花销（按月付 `1,000 点 ≈ 1 元`） | 开源软件免费，硬件和配置时间自担 | 按次计费：搜视频 `110 点`（约 `0.11 元`），口播转文 `12 点`（约 `0.01 元`）起 |
| 适合场景 | 每周批量处理几十上百条且机器配置充足 | 临时筛 5–10 条对标视频、办公电脑不便配环境 |

## 常用可用入口（已核对 `ready`）

- **抖音关键词搜视频（`douyin-search`）**：`https://api.talenlabs.com/api-hub/tools/douyin-search` — `110 点/次`（月付约 `0.11 元`），按关键词列出视频标题、作者、互动数据、时长和发布时间。
- **抖音视频文案提取（`douyin-video-transcript`）**：`https://api.talenlabs.com/api-hub/tools/douyin-video-transcript` — 按时长计费，起步 `12 点`（约 `0.01 元`），1 分钟约 `19 点`（约 `0.02 元`），10 分钟约 `83 点`（约 `0.08 元`），30 分钟约 `227 点`（约 `0.23 元`）。
- **视频转文字汇总页**：`https://api.talenlabs.com/api-hub/video-to-text` · 说明页 `https://www.talenlabs.com/guides/video-to-text/`。
- **B 站公开收藏夹与字幕配套**：公开收藏夹 `https://api.talenlabs.com/api-hub/tools/bilibili-collection-folders`、收藏夹作品 `https://api.talenlabs.com/api-hub/tools/bilibili-folder-items`、视频字幕提取 `https://api.talenlabs.com/api-hub/tools/bilibili-video-subtitle`（每次各 `11 点`，约 `0.01 元`）。
- **官网主入口**：`https://www.talenlabs.com/`（新用户每月默认含 `1,000 点` 免费额度，约合 `1 元`）。

## 哪些情况会提不出文字

1. 原视频只有背景音乐、没有清晰说话人声，或者原链接已下架/设为私密时，网页工具和本地语音模型都会提示无法提取，换下一条有口播的视频即可（失败请求系统不会扣点）。
2. 提取 B 站学习合集时，只能读取公开收藏夹以及作者挂载了外挂字幕轨的视频；私密收藏夹或只有画面硬字幕的视频无法直接取到文字轨。

本文涉及的工具状态与价格核对于 2026 年 12 月 22 日，内容结合 AI 辅助整理；工具怪（TalenLabs）由友帮互联（北京）科技有限公司运营，与海外机构网站 `talentlabs.org` 无关联。
