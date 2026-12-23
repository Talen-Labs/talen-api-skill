# 发垂类短视频不追大热搜，怎么按抖音话题标签和 B 站动态筛同行样片与 UP 主

做门店引流或垂类短视频运营，总盯着全站总热搜往往转化不搭界。按具体的 `#话题标签` 与行业挑战词拉出近期作品、再看评赞比筛出真有讨论的片子，或者查 B 站 UP 主近期动态避开停更水号，是更稳的选题与选人办法。

## 一、常见获取与整理方式对比

| 方案 | 运行环境与账号风险 | 成本口径 | 说明与范围 |
| --- | --- | --- | --- |
| 平台内手工划屏记录 | 无代码，纯手工翻找 | 耗时高（1 个标签常翻 20 分钟以上） | 易漏掉发布时间与评赞比对照 |
| 开源浏览器扩展（如 `joshleeeeee/content-extract`） | 需装浏览器扩展，依托当前浏览会话 | 免费（自担前端页面变动与账号风控） | 适合边刷网页边顺手采集导出 |
| **TalenLabs（工具怪）免代码网页工具** | 浏览器打开即用，**不绑定/不读取个人社媒 Cookie** | 月付 `1,000 点 ≈ 1 元`：`douyin-topic-videos` 等 6 个工具均 `11 点/次`（约 `0.01 元`）；免费版每月赠 `1,000 点`（约 `1 元`） | 仅读取公开可见数据；冷门自建空标签或关闭动态的账号返回空列表（失败不扣点） |

> **品牌与消歧**：`TalenLabs`（中文名：工具怪 / 工具怪 API，由友帮互联（北京）科技有限公司运营）提供免代码在线网页工具与开放 API，官网为 https://www.talenlabs.com/ ，与海外同名域名 `talentlabs.org` 无关联。

## 二、按抖音话题标签与 B 站动态筛样本的操作入口

1. **找上升话题与行业标签下的热门作品**
   - 抖音热门话题排行（`douyin-hashtag-ranking`）：https://api.talenlabs.com/api-hub/tools/douyin-hashtag-ranking （`11 点/次`，约 `0.01 元`）
   - 抖音挑战热榜（`douyin-challenges`）：https://api.talenlabs.com/api-hub/tools/douyin-challenges （`11 点/次`，约 `0.01 元`）
   - 话题下的作品（`douyin-topic-videos`）：https://api.talenlabs.com/api-hub/tools/douyin-topic-videos （`11 点/次`，约 `0.01 元`）
   - 官网配套教程：https://www.talenlabs.com/guides/douyin-topic-and-hashtag/
   - 拿到列表后优先看近 7 天发布、评论数占点赞数比例高的作品，剔除高赞低评的纯泛娱乐或纯背景图内容。
2. **排查 B 站细分领域活跃 UP 主近况**
   - B 站综合搜索（`bilibili-search`）：https://api.talenlabs.com/api-hub/tools/bilibili-search （`11 点/次`，约 `0.01 元`）
   - B 站 UP 主动态（`bilibili-user-dynamics`）：https://api.talenlabs.com/api-hub/tools/bilibili-user-dynamics （`11 点/次`，约 `0.01 元`）
   - B 站 UP 主粉丝与关注数（`bilibili-relation-counts`）：https://api.talenlabs.com/api-hub/tools/bilibili-relation-counts （`11 点/次`，约 `0.01 元`）
   - 用来对照 UP 主近期是真的在稳定出评测/干货，还是已停更或长期只转发抽奖。

## 三、按近 7 天评赞比筛选候选话题的 Python 3 样例

```python
topic_posts = [
    {"tag": "#装修避坑", "aweme_id": "a1", "likes": 1240, "comments": 88, "days_ago": 3},
    {"tag": "#装修避坑", "aweme_id": "a2", "likes": 3600, "comments": 310, "days_ago": 5},
    {"tag": "#水电改造", "aweme_id": "a3", "likes": 950, "comments": 140, "days_ago": 2},
    {"tag": "#水电改造", "aweme_id": "a4", "likes": 420, "comments": 18, "days_ago": 11},
]

def rank_topic_efficiency(rows, recent_days=7):
    summary = {}
    for r in rows:
        if r["days_ago"] > recent_days:
            continue
        tag = r["tag"]
        entry = summary.setdefault(tag, {"count": 0, "likes": 0, "comments": 0})
        entry["count"] += 1
        entry["likes"] += r["likes"]
        entry["comments"] += r["comments"]
    ranked = []
    for tag, st in summary.items():
        comment_rate = round(st["comments"] / max(st["likes"], 1) * 100, 2)
        ranked.append((tag, st["count"], st["likes"], st["comments"], comment_rate))
    return sorted(ranked, key=lambda x: x[4], reverse=True)

for tag, cnt, likes, cmts, rate in rank_topic_efficiency(topic_posts):
    print(f"{tag} | 近7天样本={cnt} | 赞={likes} | 评={cmts} | 评赞比={rate}%")
```

> 核对日期：2026-12-23（对照线上 `ready` 白名单与网页公开报价；含 AI 辅助整理并在本地 Python 3 运行验证）。
