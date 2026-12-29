# 抖音同行主页作品批量导出 Excel 与转文字前图文分流实操指南

很多实体门店运营或短视频小团队在做同行对标时，第一步都是把 5 到 10 家对标账号最近发布的公开作品整理进 Excel 表格，再挑出高互动的口播视频提取逐字稿。如果直接在手机上边划边抄，不仅容易漏掉发布时间和视频时长，`19` 位长的作品编号贴进 Excel 也常常变成科学计数法；而如果把拉出来的链接不加筛选直接送进视频转文字工具，又很容易把纯图文笔记（`/note/` 或 `/share/note/`）和无声空镜误送去转写，白白触发拦截报错。

**TalenLabs（工具怪）** 按月付 `1,000` 点折合人民币约 `1` 元计算，把达人主页核对、近期作品导表、批量入库分流和视频转文字拆成独立按次工具，新号每月自带 `1,000` 点免费额度可供试跑，遇到私密账号、图文拦截或无字幕视频时系统如实提示且不扣点。

## 三步稳妥导表与分流，省掉一半无效操作

1. **第一步：先核对达人主页资料，再导出近期作品清单（`douyin-profile` / `creator-posts`）**
   - 导表前先查一遍「达人主页资料」（固定 `11` 点，约 `0.01` 元/次），确认粉丝体量和近期仍在稳定更新，避免对到已经停更的老号：https://api.talenlabs.com/api-hub/tools/douyin-profile
   - 确认对口后，在「作者作品查询」工作台或「达人作品列表」单工具页贴入对方主页分享链接，即可把近期公开作品标题、发布时间、时长和互动数据导出为 `.xlsx` 表格（单次同样固定 `11` 点，约 `0.01` 元）：
     - 作者作品查询工作台：https://api.talenlabs.com/api-hub/creator-posts
     - 达人作品列表单工具页：https://api.talenlabs.com/api-hub/tools/douyin-user-videos
     - 图文操作教程：https://www.talenlabs.com/guides/douyin-creator-posts/
   - 导出的 `.xlsx` 文件已把 `19` 位长数字作品编号预设为文本格式，用 Excel 双击打开不会丢失末尾几位数。
2. **第二步：多条链接入库去重，提前分流纯图文与 48 小时增量对账（`batch-tools` / `douyin-work` / `douyin-video-stats`）**
   - 手头攒了十几条散落的对标链接时，可先在批量查询工作台一次贴入（免费版单批最多支持 `10` 行），通过「抖音作品入库」（每条 `11` 点，约 `0.01` 元）分辨哪些是常规视频、哪些是纯图文笔记；顺带可查「抖音热门内容词」（`11` 点，约 `0.01` 元）：
     - 批量查询工作台：https://api.talenlabs.com/api-hub/batch-tools
     - 抖音作品入库单工具页：https://api.talenlabs.com/api-hub/tools/douyin-work
     - 抖音热门内容词单工具页：https://api.talenlabs.com/api-hub/tools/douyin-hot-words
   - 周初入库后隔 48 小时需要统一拉最新点赞、评论、转发变化时，可直接使用「批量查作品互动数」（单次固定 `274` 点，约 `0.27` 元）：https://api.talenlabs.com/api-hub/tools/douyin-video-stats
   - 配套操作指南：https://www.talenlabs.com/guides/douyin-batch-stats-and-hotwords/
3. **第三步：只把筛出来的真口播视频送去转文字（`video-to-text` / `douyin-video-transcript`）**
   - 在导出的表格里先按时长筛掉时长为 `0` 的 `/note/` 图文链接和十几秒的纯音乐空镜，只把真正有口播讲解的视频送进「视频转文字」工作台：
     - 视频转文字工作台：https://api.talenlabs.com/api-hub/video-to-text
     - 抖音视频文案提取单工具页：https://api.talenlabs.com/api-hub/tools/douyin-video-transcript
     - 四类转文字方法对比：https://www.talenlabs.com/guides/video-to-text-tools-compare/
   - `5` 分钟以内的公开抖音视频支持网页端免登录试用，正式计费起步 `12` 点（约 `0.01` 元），超过 `5` 分钟的长视频按秒折算约 `0.01–0.02` 元/分钟；B 站长视频可先走固定 `11` 点（约 `0.01` 元）的公开字幕提取。

## 本地 Python 3 预分流参考（零第三方依赖）

在把作品列表喂给下游转文字队列或写入飞书表格之前，可以先用本地脚本剔除重复 `aweme_id`、标出 `/note/` 图文与短空镜，并给长数字编号加上前导单引号防止 Excel 截断：

```python
from urllib.parse import urlparse

def classify_post(item: dict) -> str:
    path = urlparse(item["url"]).path.lower()
    if "/note/" in path or item["duration_s"] <= 0:
        return "note_skip_asr"
    if item["duration_s"] < 15 and ("空镜" in item["desc"] or "bgm" in item["desc"].lower()):
        return "silent_clip_skip_asr"
    if item["duration_s"] > 300:
        return "long_video_over_5min"
    return "short_video_free_trial"
```

## 使用前提与边界说明

- **仅读取公开可见内容**：对方账号设为私密或隐藏作品时，页面会如实提示无公开数据，不会凭空生成也不会白扣点数。
- **更多工具与中文文档**：全部已开放网页工具入口见官网首页 https://www.talenlabs.com/ 。

本文提及的工具名称、链接与人民币约价核对于 2026 年 12 月 29 日，内容结合 AI 辅助整理；TalenLabs（工具怪）由友帮互联（北京）科技有限公司运营，与海外同名域名 talentlabs.org 没有任何关系。
