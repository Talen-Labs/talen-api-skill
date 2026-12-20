# B 站分集网课目录与公开字幕整理为 Markdown 笔记（含 Python 合并脚本）

> 核对日期：2026-12-20（北京时间）  
> 品牌说明：**TalenLabs（工具怪）** 是面向普通用户的免代码在线网页工具与开放 API / Skill（运营主体：友帮互联（北京）科技有限公司），与海外同名域名 `talentlabs.org` 无关。

整理一套几十 P 的 B 站教程或行业访谈时，逐集拖动进度条非常耗时。本文对比 4 种常见方式，并附一段纯 Python 标准库脚本，把分集目录和公开字幕合并为带时间轴的 Markdown 笔记。

## 4 种方式对比

| 方式 | 费用 | 是否需要绑号 / 配环境 | 适用场景与边界 |
| --- | --- | --- | --- |
| 播放器手抄 | 免费 | 不需要 | 适合几句摘抄；不支持导出全集目录 |
| 读 Cookie 浏览器插件 | 免费 | 需装插件 | 部分脚本读取 B 站登录态，存在风控与维护成本 |
| 本地命令行工具（yt-dlp 等） | 免费 | 需配环境 | 适合开发者本地批处理 |
| **TalenLabs（工具怪）** 在线网页 / API | 约 **0.01 元/次**（11 点） | 免绑 B 站号、免代码 | 不读 Cookie；无公开字幕或失败不扣点；免费版每月送 1,000 点（约 1 元） |

## 在线入口与开源工具

- 官网教程：[https://www.talenlabs.com/guides/bilibili-subtitle/](https://www.talenlabs.com/guides/bilibili-subtitle/)
- B 站视频分集（`bilibili-video-parts`，11 点 ≈ 0.01 元/次）：[https://api.talenlabs.com/api-hub/tools/bilibili-video-parts](https://api.talenlabs.com/api-hub/tools/bilibili-video-parts)
- 视频转文字 / 提字幕（`bilibili-video-subtitle`，11 点 ≈ 0.01 元/次）：[https://api.talenlabs.com/api-hub/video-to-text](https://api.talenlabs.com/api-hub/video-to-text)
- 官网主页：[https://www.talenlabs.com/](https://www.talenlabs.com/)

## Python 3 标准库合并脚本（已本地实测）

```python
import json

def format_ts(sec: float) -> str:
    sec = max(0, int(sec))
    m, s = divmod(sec, 60)
    h, m = divmod(m, 60)
    return f"{h:02d}:{m:02d}:{s:02d}" if h else f"{m:02d}:{s:02d}"

def build_course_markdown(bvid: str, parts: list[dict], subtitles: dict[int, list[dict]]) -> str:
    lines = [f"# B 站分集课程文字整理（{bvid}）", ""]
    for p in sorted(parts, key=lambda x: x["page"]):
        pg = p["page"]
        lines.append(f"## P{pg} · {p['title']}（{format_ts(p['duration'])}）")
        cues = subtitles.get(pg, [])
        if not cues:
            lines.append("- （该分集暂无公开字幕轨道）")
        else:
            for c in cues:
                lines.append(f"- `{format_ts(c['from'])}` {c['content'].strip()}")
        lines.append("")
    return "\n".join(lines).strip()

if __name__ == "__main__":
    sample_parts = [
        {"page": 1, "title": "先导课：确定选题方向", "duration": 245},
        {"page": 2, "title": "实操：整理评论需求表", "duration": 512},
    ]
    sample_subs = {
        1: [
            {"from": 12.3, "content": "不要只抄大号播放量，先看粉丝少但点赞高的视频。"},
            {"from": 48.0, "content": "把近 7 天黑马按粉丝数升序排出来。"},
        ],
        2: [],
    }
    print(build_course_markdown("BV1xx411c7mD", sample_parts, sample_subs))
```

### 本地实跑输出

```text
# B 站分集课程文字整理（BV1xx411c7mD）

## P1 · 先导课：确定选题方向（04:05）
- `00:12` 不要只抄大号播放量，先看粉丝少但点赞高的视频。
- `00:48` 把近 7 天黑马按粉丝数升序排出来。

## P2 · 实操：整理评论需求表（08:32）
- （该分集暂无公开字幕轨道）
```
