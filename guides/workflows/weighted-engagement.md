# 两条视频的互动率都是百分数，为什么一平均就错了？

做短视频周报时，“平均一条作品表现如何”和“这批播放合计产生多少点赞”经常共用一个叫点赞率的字段。用两行样例把它们算开，你会发现两张都算对的报表，结论也可以相差很大。

### 用一张两行表复算

假设甲有 100 次播放、10 次点赞，乙有 900 次播放、18 次点赞。甲的比例更高，乙却贡献了大多数播放。先确认同一条作品的播放与点赞来自同次观察。练习里两条播放均大于零；实际数据出现缺失时应先标记，再说明哪些行进入分母。

```python
videos = [{"plays": 100, "likes": 10}, {"plays": 900, "likes": 18}]
per_video = sum(v["likes"] / v["plays"] for v in videos) / len(videos)
per_play = sum(v["likes"] for v in videos) / sum(v["plays"] for v in videos)
print(f"每条作品等权：{per_video:.1%}")
print(f"所有播放合计：{per_play:.1%}")
```

运行得到

```text
每条作品等权：6.0%
所有播放合计：2.8%
```

复盘选题时，若希望每条内容都有同样权重，就展示第一行，并保留样本数。向团队汇报这批内容一共承接了多少次点赞，可以给第二行，旁边放 28 次点赞和 1,000 次播放。两者均属计数比值，无法单靠公开数据推导有多少独立观众。

[B 站公开视频的播放量与点赞数字段](https://api.talenlabs.com/guides/bilibili-public-video/) · [TalenLabs](https://www.talenlabs.com/)
