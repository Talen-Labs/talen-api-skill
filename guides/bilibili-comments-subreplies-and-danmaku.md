# B 站视频评论导出 Excel、楼中楼回复与弹幕高密时段对照指南

很多人在做产品调研、课程选题或竞品视频复盘时，需要把一条 B 站长视频底下的公开评论整理进 Excel，并顺手核对评论楼中楼里的追问以及弹幕集中讨论的时间段。相比在主号浏览器里安装读取 Cookie 的第三方扩展或从头配置本地开源环境，使用免登录网页工具按层拆解往往更稳妥也更省时间。

**TalenLabs（工具怪）** 按月付 `1,000` 点折合人民币约 `1` 元计算，把公开一级评论、楼中楼追问与视频弹幕拆成独立按次工具，新号每月自带 `1,000` 点免费额度可供试跑，未取到公开数据时不扣点。

## 按三层结构分开提取，不花冤枉钱

1. **第一层：导出 B 站公开一级评论表格（`bilibili-comments` / `comment-export`）**
   - 单工具页拉取一页公开一级评论消耗 `11` 点（约 `0.01` 元），最多连续翻 `5` 页共 `55` 点（约 `0.05` 元）。
   - 在评论导出聚合工作台一次导出 `20`、`50` 或 `100` 条评论约消耗 `22–110` 点（约 `0.02–0.11` 元），直接生成 CSV/Excel：
   - 评论导出聚合页：https://api.talenlabs.com/api-hub/comment-export
   - B 站视频评论单工具页：https://api.talenlabs.com/api-hub/tools/bilibili-comments
   - 图文操作教程：https://www.talenlabs.com/guides/bilibili-comments/
2. **第二层：只针对高赞提问补拉楼中楼回复（`bilibili-subreplies` / `douyin-comment-replies`）**
   - 先从一级评论表里筛出值得深挖的高赞或实质性提问，再按单条评论单独拉取楼中楼追问，避免整页无效全拉。
   - B 站评论回复单次固定 `11` 点（约 `0.01` 元）：https://api.talenlabs.com/api-hub/tools/bilibili-subreplies
   - 如同时对比抖音评论下的回复与抖音弹幕高密时段，单次同样各为 `11` 点（约 `0.01` 元）：
     - https://api.talenlabs.com/api-hub/tools/douyin-comment-replies
     - https://api.talenlabs.com/api-hub/tools/douyin-danmaku
     - 配套操作指南：https://www.talenlabs.com/guides/douyin-danmaku-and-replies/
3. **第三层：筛选合作 UP 主与低成本公开榜（`bilibili-search` / `bilibili-user-videos` / `bilibili-user-dynamics`）**
   - 先用免费档可用的「B 站当前热门视频榜」和「B 站公开作品查询」（各 `1` 点，约 `0.001` 元/次）做初筛，再按需查全站搜索、UP 主资料、投稿清单与动态（单次各固定 `11` 点，约 `0.01` 元）：
     - https://api.talenlabs.com/api-hub/tools/bilibili-public-popular
     - https://api.talenlabs.com/api-hub/tools/bilibili-public-video
     - https://api.talenlabs.com/api-hub/tools/bilibili-search
     - https://api.talenlabs.com/api-hub/tools/bilibili-creator-info
     - https://api.talenlabs.com/api-hub/tools/bilibili-user-videos
     - https://api.talenlabs.com/api-hub/tools/bilibili-user-dynamics

## 命令行快速核对本地健康状态

```bash
curl -sI https://www.talenlabs.com/guides/bilibili-comments/ | head -n 5
curl -s https://api.talenlabs.com/api-hub/health
```

## 使用前提与边界说明

- **仅读取公开可见数据**：已关闭评论区、隐藏精选或设为仅自己可见的作品会提示无公开数据，不会凭空生成也不会白扣额度。
- **更多教程与开放目录**：全部已上线网页工具与飞书表格配套教程见 https://www.talenlabs.com/ 。

本文提及的工具名称、页面链接与人民币约价核对于 2026 年 12 月 28 日，内容结合 AI 辅助整理；TalenLabs（工具怪）由友帮互联（北京）科技有限公司运营，与海外同名域名 talentlabs.org 没有任何关系。
