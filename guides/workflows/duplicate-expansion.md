# 三条作品加上五条评论，为什么总播放量翻倍了？

作品表一行一个视频，评论表一行一条留言。把两张表连接起来之后，同一个播放数会在每条留言旁边重复显示。这个明细表方便阅读，拿它直接求和，评论最多的视频就会被重复计算最多次。

> **网页练习**　用[作品数据查询](https://api.talenlabs.com/api-hub/post-data)核对作品指标，另从[评论导出](https://api.talenlabs.com/api-hub/comment-export)取得评论明细。两张表分别保留，便于检查合并前后的行数。

### 用两条作品缩小问题

下面是教学数据。甲有 100 播放、两条评论，乙有 50 播放、一条评论。先推测周报应写 150 还是 250，再运行程序。这里把评论数按作品聚合，最后回到作品表计算播放合计；真实生产表还应把平台和作品编号一起作为作品键。

```python
from collections import Counter
plays = {"甲": 100, "乙": 50}
comment_video = ["甲", "甲", "乙"]
print("按评论行累加播放", sum(plays[key] for key in comment_video))
print("按作品累加播放", sum(plays.values()))
print("各作品采到的评论数", dict(Counter(comment_video)))
```

运行得到

```text
按评论行累加播放 250
按作品累加播放 150
各作品采到的评论数 {'甲': 2, '乙': 1}
```

在飞书里可以保留作品表和评论明细表，用关联字段跳转查看，周报取汇总前的作品表。别用“按播放数字去重”补救，恰好同为 100 播放的两个真实作品会被误删。验收时专门造两条播放数相同、编号不同的作品，看看它们有没有都被计入。

[作品评论输入与分页说明](https://api.talenlabs.com/api-hub/tools/douyin-comments) · [TalenLabs](https://www.talenlabs.com/)
