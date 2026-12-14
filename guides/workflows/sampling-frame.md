# 评论区出现三次“求链接”，报告里能写百分之多少？

要把评论交给运营，有两个看起来都合理的分母：视频页面显示的评论总数、本次实际取得并读过的评论条数。假设本批有 12 条，其中 3 条在问购买链接，只有后者能直接回答“这一批里有多少人在问链接”。同一作者还可能留言多次，因此这里能数的是留言条数。

> **网页练习**　用[评论导出到 Excel](https://api.talenlabs.com/api-hub/comment-export)获取一批公开一级文字评论，把实际取得的行数和作品页总评论数分开记。

### 给统计结果写上分母

下面用教学样本演示。保留原句、评论编号、标签三项，先按评论编号去重，再数命中标签的条数。表格里单独留一列记录抽样规则，例如“本次取得的第一页一级评论”。换了排序、起始页或是否包含回复，就另开一批，不续写原先的比例。

```python
comments = [(str(i), "求链接" if i < 3 else "其他") for i in range(12)]
comments.append(("0", "求链接"))  # 翻页重叠，已经见过
unique = dict(comments)
hits = sum(label == "求链接" for label in unique.values())
print(f"{hits}/{len(unique)} = {hits / len(unique):.0%}")
```

运行得到

```text
3/12 = 25%
```

把“本次 12 条不重复的一级评论里，3 条问购买链接”贴进周报，读者能回头核对。若只保留“25% 用户有购买意向”，数据就走远了两步：问链接未必代表想买，12 条留言也代表不了全体观众。下次加样本时可保留旧报告的批次号，避免比例被悄悄改写。

[飞书「作品评论入表」字段说明](https://api.talenlabs.com/api-hub/feishu/social-comment-columns) · [TalenLabs](https://www.talenlabs.com/)
