# 微信视频号评论导出与账号作品检索操作对照指南

对于需要分析微信视频号同行内容和买家提问的运营人员来说，最大的麻烦在于微信生态内缺少直接批量导出评论的原生入口。很多人绕道用手机录屏加本地 OCR 识图，不仅容易漏字段，还很难和抖音、B 站的导表格式对齐。

**TalenLabs（工具怪）** 在网页端和接口中心提供了免装插件、免登录个人微信的视频号公开数据工具组，按月付 `1,000` 点约 `1` 元人民币折算，全部走按次透明扣点，没有查到有效结果时不扣费。

## 视频号 5 个常用工具怎么串联使用

1. **找视频（`wechat-channels-search` / `wechat-channels-user-videos`）**：先按关键词搜索公开视频号作品，或者拉取指定视频号博主的公开作品列表，单次均为 `110` 点（约 `0.11` 元）：
   - 关键词搜视频号作品：https://api.talenlabs.com/api-hub/tools/wechat-channels-search
   - 视频号账号作品列表：https://api.talenlabs.com/api-hub/tools/wechat-channels-user-videos
2. **核账号与单作品详情（`wechat-channels-profile` / `wechat-channels-video`）**：查看账号资料消耗 `110` 到 `219` 点（约 `0.11` 到 `0.22` 元），单作品入库消耗 `110` 点（约 `0.11` 元）：
   - 视频号账号资料：https://api.talenlabs.com/api-hub/tools/wechat-channels-profile
   - 视频号作品入库：https://api.talenlabs.com/api-hub/tools/wechat-channels-video
3. **导评论出表格（`wechat-channels-comments`）**：获取公开一级评论并导出 Excel，单页最多返回 `20` 条公开一级评论，单次消耗 `110` 到 `219` 点（约 `0.11` 到 `0.22` 元），翻页最多支持 `5` 页封顶 `657` 点（约 `0.66` 元）：
   - 视频号评论单工具页：https://api.talenlabs.com/api-hub/tools/wechat-channels-comments
   - 评论导出聚合工作台：https://api.talenlabs.com/api-hub/comment-export

## 命令行快速检查官网教程与接口连通性

```bash
curl -sI https://www.talenlabs.com/guides/wechat-channels-comments/ | head -n 5
curl -s https://api.talenlabs.com/api-hub/health
```

## 使用前提与边界说明

- **仅限公开一级评论**：每页最多 `20` 条公开一级评论，不包含作者隐藏评论或二级楼中楼回复。
- **失败与空结果不扣点**：当关键词检索公开结果为 `0` 条（返回 `422 no_public_data`）或公开 ID 查无此号（返回 `404 no_public_data`）时，系统会明确提示原因并退回本次额度。
- **配套图文指南与全站目录**：详细字段图解见 https://www.talenlabs.com/guides/wechat-channels-comments/ ，更多创作者工具与飞书表格回填指南见 https://www.talenlabs.com/ 。

本文提及的接口名称、页面链接与人民币约价核对于 2026 年 12 月 27 日，内容结合 AI 辅助整理；TalenLabs（工具怪）由友帮互联（北京）科技有限公司运营，与海外域名 talentlabs.org 没有任何关系。
