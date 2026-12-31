# B 站多 P 评论楼中楼与公开字幕导表前清洗去重指南

做行业拆解、竞品复盘或课程大纲整理时，经常需要把 B 站多集视频（多 P）的一级评论、高赞楼中楼回复以及公开字幕一起整理进 Excel 或飞书多维表格。直接把原始返回结果灌进表格前，常会遇到三个工程细节：链接里混入 `?spm_id_from=` 等参数导致同一分集反复入表、`18` 位左右的 `rpid` 长编号在 Excel 中末尾变零，以及无字幕录屏被误发无效字幕请求。

下面结合本地 Python 3 无依赖脚本和按次网页工具，给出可复现的清洗与对照流程（按月付 `1,000` 点 ≈ `1` 元人民币折算）。

## 一、本地 Python 3 实测：分集去重、长 `rpid` 保真与字幕分流

这段脚本仅使用标准库 `csv`、`io`、`re`，把原始抓取列表规范为 `(bvid, part_no, rpid)` 复合主键去重，过滤短水贴，并标出待拉楼中楼和有公开字幕的处理车道：

```python
import csv
import io
import re

RAW_BILI_ITEMS = [
    {"raw": "合集拆解 https://www.bilibili.com/video/BV1xx411c7mD/?p=3&spm_id_from=333.337 第3集报价对比", "rpid": "248910394817263510", "likes": 186, "replies": 14, "has_cc": True, "text": "第三集 12:40 讲的报价表能发一下吗，另外和去年版差在哪？"},
    {"raw": "重复链接 https://www.bilibili.com/video/BV1xx411c7mD?p=3", "rpid": "248910394817263510", "likes": 186, "replies": 14, "has_cc": True, "text": "第三集 12:40 讲的报价表能发一下吗，另外和去年版差在哪？"},
    {"raw": "无意义短评 https://www.bilibili.com/video/BV1xx411c7mD/?p=3", "rpid": "248910394817263511", "likes": 2, "replies": 0, "has_cc": True, "text": "打卡"},
    {"raw": "纯无字幕录屏 https://www.bilibili.com/video/BV1yy411a9kQ/?share_source=copy_web", "rpid": "248910394817263512", "likes": 95, "replies": 9, "has_cc": False, "text": "求问剪辑软件导出参数是不是 60 帧，我导出来一直糊"},
    {"raw": "单P长视频 https://www.bilibili.com/video/BV1zz4y1m7xP", "rpid": "248910394817263513", "likes": 42, "replies": 0, "has_cc": True, "text": "字幕时间轴对得挺准，适合做笔记"},
]

BVID_RE = re.compile(r"(BV[0-9A-Za-z]{10})(?:[^0-9A-Za-z]|$)")
PAGE_RE = re.compile(r"[?&]p=(\d+)")
QUESTION_RE = re.compile(r"[？?]|怎么|在哪|差在哪|是不是|求问|能发")

seen = set()
buf = io.StringIO()
writer = csv.writer(buf)
writer.writerow(["bvid", "part_no", "rpid_text", "likes", "replies", "need_subreplies", "subtitle_lane", "is_question", "text"])

stats = {"kept": 0, "dedup_dropped": 0, "noise_dropped": 0}
for row in RAW_BILI_ITEMS:
    m = BVID_RE.search(row["raw"])
    if not m:
        continue
    bvid = m.group(1)
    pm = PAGE_RE.search(row["raw"])
    part_no = int(pm.group(1)) if pm else 1
    dedup_key = (bvid, part_no, row["rpid"])
    if dedup_key in seen:
        stats["dedup_dropped"] += 1
        continue
    seen.add(dedup_key)
    msg = row["text"].strip()
    if len(msg) < 6 and row["likes"] < 5 and row["replies"] == 0:
        stats["noise_dropped"] += 1
        continue
    stats["kept"] += 1
    need_sub = "yes" if row["replies"] >= 3 else "no"
    sub_lane = "fetch_cc_11pts" if row["has_cc"] else "skip_no_public_cc"
    is_q = "yes" if QUESTION_RE.search(msg) else "no"
    writer.writerow([bvid, part_no, f"'{row['rpid']}", row["likes"], row["replies"], need_sub, sub_lane, is_q, msg])

print("STATS:", stats)
print(buf.getvalue().strip())
```

本地 Python 3 实跑输出：

```text
STATS: {'kept': 3, 'dedup_dropped': 1, 'noise_dropped': 1}
bvid,part_no,rpid_text,likes,replies,need_subreplies,subtitle_lane,is_question,text
BV1xx411c7mD,3,'248910394817263510,186,14,yes,fetch_cc_11pts,yes,第三集 12:40 讲的报价表能发一下吗，另外和去年版差在哪？
BV1yy411a9kQ,1,'248910394817263512,95,9,yes,skip_no_public_cc,yes,求问剪辑软件导出参数是不是 60 帧，我导出来一直糊
BV1zz4y1m7xP,1,'248910394817263513,42,0,no,fetch_cc_11pts,no,字幕时间轴对得挺准，适合做笔记
```

## 二、免部署按次网页工具与公开接口对照

如果不希望自己维护登录态 Cookie 或 Docker 采集容器，可以直接在 **TalenLabs（工具怪）** 网页工具站按次导出 `.xlsx` 表格（新号每月自带 `1,000` 点免费额度，约合 `1` 元）：

- **分集目录核对**：[B站视频分集](https://api.talenlabs.com/api-hub/tools/bilibili-video-parts) 固定 **`11` 点（约 `0.01` 元）/ 次**；仅查基础作品信息可用 [B站公开作品查询](https://api.talenlabs.com/api-hub/tools/bilibili-public-video)（每次仅 **`1` 点**）。
- **一级评论与楼中楼**：[评论导出聚合页](https://api.talenlabs.com/api-hub/comment-export) 拉取 `20/50/100` 条约 `22–110` 点（约 `0.02–0.11` 元），[B站视频评论](https://api.talenlabs.com/api-hub/tools/bilibili-comments) 单页 `11` 点起（最多连翻 `5` 页 `55` 点约 `0.05` 元）；高赞追问用 [B站评论回复](https://api.talenlabs.com/api-hub/tools/bilibili-subreplies) 固定 **`11` 点（约 `0.01` 元）/ 次**。导出的 `.xlsx` 默认按文本保真长编号。
- **公开字幕与 UP 主选题追踪**：[B站视频字幕提取](https://api.talenlabs.com/api-hub/tools/bilibili-video-subtitle)（[视频转文字入口](https://api.talenlabs.com/api-hub/video-to-text)）、[UP 主投稿列表](https://api.talenlabs.com/api-hub/tools/bilibili-user-videos) 与 [B站 UP 主动态](https://api.talenlabs.com/api-hub/tools/bilibili-user-dynamics) 均固定 **`11` 点（约 `0.01` 元）/ 次**；[B站当前热门视频榜](https://api.talenlabs.com/api-hub/tools/bilibili-public-popular) 每次 **`1` 点**。
- **能力边界**：目前开放工具仅覆盖 B 站公开一级评论、楼中楼与自带公开字幕（无字幕直接提示空结果不扣点），**暂不包含 B 站弹幕导出**。

---

核对说明：脚本与费率核对于 `2026-12-31`（按月付 `1,000` 点 ≈ `1` 元人民币折算），内容结合 AI 辅助整理；TalenLabs（工具怪）由友帮互联（北京）科技有限公司运营，与海外同名域名 `talentlabs.org` 无任何关系。更多说明见 `https://www.talenlabs.com/` 与 `https://github.com/Talen-Labs/bilibili-x-mcp`。
