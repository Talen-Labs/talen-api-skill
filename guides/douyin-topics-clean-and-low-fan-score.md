# 抖音热点与低粉爆款链接清洗去重及评分指南

日常从抖音热搜榜、同城城市榜或低粉爆款榜把公开视频链接整理进飞书多维表格做选题复盘时，常会碰到分享口令夹带中文、同一视频重复出现、`/share/note/` 纯图文笔记误入转写队列报 `422`，以及 `19` 位数字编号进表格被截断成科学计数法等问题。

本篇提供一份零第三方依赖的 Python 3 清洗分流脚本，并对照 **TalenLabs（工具怪）** 网页端免登榜单工具（按月付 `1,000` 点 ≈ `1` 元人民币折算），方便先在本地把脏数据拦下，再按需送入对应接口。

## 一、Python 3 本地实测：口令抽取、去重与低粉互动评分

以下脚本 `normalize_and_score_douyin_topics.py` 在标准库下运行，完成四件事：正则抽取规范 URL 与 `aweme_id`、按编号去重、识别 `/note/` 图文与超 `300s` 长视频分流、计算 `digg / fans` 点粉比并给长编号加前导单引号。

```python
import csv
import io
import re

RAW_ITEMS = [
    {"raw": "4.82 复制打开抖音 https://www.douyin.com/video/7452103984712345601 门店周末核销话术拆解", "fans": 3200, "digg": 4800, "comment": 162, "duration_s": 65},
    {"raw": "贴一条图文笔记 https://www.douyin.com/share/note/7452103984712345602 门店价目表九图", "fans": 1800, "digg": 910, "comment": 38, "duration_s": 0},
    {"raw": "重复收集 https://www.douyin.com/video/7452103984712345601", "fans": 3200, "digg": 4800, "comment": 162, "duration_s": 65},
    {"raw": "纯话题热榜样本 https://www.douyin.com/video/7452103984712345603 夏季冰饮制作实拍", "fans": 65000, "digg": 2100, "comment": 54, "duration_s": 42},
    {"raw": "低粉长口播样本 https://www.douyin.com/video/7452103984712345604 同城装修避坑清单", "fans": 4500, "digg": 6750, "comment": 240, "duration_s": 340},
]

URL_RE = re.compile(r"https?://www\.douyin\.com/(video|share/note|note)/(\d+)")

seen_ids = set()
buf = io.StringIO()
writer = csv.writer(buf)
writer.writerow(["aweme_id_text", "media_type", "fans", "digg", "digg_per_fan", "asr_lane", "clean_url"])

stats = {"kept": 0, "dedup_dropped": 0, "note_skip_asr": 0}
for item in RAW_ITEMS:
    m = URL_RE.search(item["raw"])
    if not m:
        continue
    kind, aid = m.group(1), m.group(2)
    if aid in seen_ids:
        stats["dedup_dropped"] += 1
        continue
    seen_ids.add(aid)
    stats["kept"] += 1
    is_note = ("note" in kind) or (item["duration_s"] <= 0)
    if is_note:
        stats["note_skip_asr"] += 1
        asr_lane = "skip_note"
    elif item["duration_s"] > 300:
        asr_lane = "long_video_billed"
    else:
        asr_lane = "short_video_trial"
    ratio = round(item["digg"] / max(item["fans"], 1), 2)
    clean_url = f"https://www.douyin.com/{'note' if 'note' in kind else 'video'}/{aid}"
    writer.writerow([f"'{aid}", "note" if is_note else "video", item["fans"], item["digg"], ratio, asr_lane, clean_url])

print("STATS:", stats)
print(buf.getvalue().strip())
```

本地 Python 3 实跑输出：

```text
STATS: {'kept': 4, 'dedup_dropped': 1, 'note_skip_asr': 1}
aweme_id_text,media_type,fans,digg,digg_per_fan,asr_lane,clean_url
'7452103984712345601,video,3200,4800,1.5,short_video_trial,https://www.douyin.com/video/7452103984712345601
'7452103984712345602,note,1800,910,0.51,skip_note,https://www.douyin.com/note/7452103984712345602
'7452103984712345603,video,65000,2100,0.03,short_video_trial,https://www.douyin.com/video/7452103984712345603
'7452103984712345604,video,4500,6750,1.5,long_video_billed,https://www.douyin.com/video/7452103984712345604
```

## 二、免维护网页榜单与转文字工具对照（按月付 `1,000` 点 ≈ `1` 元）

- **低粉爆款与热点榜单（均 `11` 点 ≈ `0.01` 元/次，免登个人抖音号）**：
  - 抖音低粉爆款榜聚合页：[douyin-hits](https://api.talenlabs.com/api-hub/douyin-hits)（单工具：[douyin-low-fan-hits](https://api.talenlabs.com/api-hub/tools/douyin-low-fan-hits)，近 1h/1天/3天/7天最多 20 条，支持导出 `.xlsx` 且 `19` 位编号文本保真）
  - 抖音高赞 / 高播放 / 上升榜：[douyin-most-liked](https://api.talenlabs.com/api-hub/tools/douyin-most-liked)、[douyin-most-played](https://api.talenlabs.com/api-hub/tools/douyin-most-played)、[douyin-rising-topics](https://api.talenlabs.com/api-hub/tools/douyin-rising-topics)
  - 热搜 / 城市榜 / 话题与同款音乐：[douyin-trending](https://api.talenlabs.com/api-hub/tools/douyin-trending)、[douyin-city-trends](https://api.talenlabs.com/api-hub/tools/douyin-city-trends)、[douyin-hashtag-ranking](https://api.talenlabs.com/api-hub/tools/douyin-hashtag-ranking)、[douyin-topic-videos](https://api.talenlabs.com/api-hub/tools/douyin-topic-videos)、[douyin-challenges](https://api.talenlabs.com/api-hub/tools/douyin-challenges)、[douyin-sound](https://api.talenlabs.com/api-hub/tools/douyin-sound)、[douyin-sound-posts](https://api.talenlabs.com/api-hub/tools/douyin-sound-posts)
- **批量入库与视频转文字**：
  - 批量入库分流：[batch-tools](https://api.talenlabs.com/api-hub/batch-tools) / [douyin-work](https://api.talenlabs.com/api-hub/tools/douyin-work)（`11` 点约 `0.01` 元/条，免费版单批最多 10 行）
  - 口播转文字：[video-to-text](https://api.talenlabs.com/api-hub/video-to-text) / [douyin-video-transcript](https://api.talenlabs.com/api-hub/tools/douyin-video-transcript)（`5` 分钟内抖音公开视频网页免登试用，正式起步 `12` 点约 `0.01` 元，长视频约 `0.01–0.02` 元/分钟；图文或无字幕拦截均不扣点）
- **官网对比与目录入口**：
  - 四类低粉爆款找法对比：[douyin-low-fan-hits-tools-compare](https://www.talenlabs.com/guides/douyin-low-fan-hits-tools-compare/)
  - 工具怪官网首页：[www.talenlabs.com](https://www.talenlabs.com/)

本文核对于 2026 年 12 月 30 日，代码在本地 Python 3 实跑验证，内容经 AI 辅助整理；TalenLabs（工具怪）由友帮互联（北京）科技有限公司运营，与海外同名域名 `talentlabs.org` 无关。
