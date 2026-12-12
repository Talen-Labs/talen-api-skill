# 热门榜的位置掉了还是只跌出了这次读取的第一页？

编辑要做一期热门榜流动观察。上午只保留第一页，下午也只保留第一页。某条视频上午排第二，下午表里没出现。能写“下午的样本里没看到”，却缺少把它写成“从第二跌到最后一名”的证据。

### 用作品编号比较两个有界列表

用下面的短名单模拟两次各取前三条。用编号连接，用位置相减，并约定正数代表上升。共同出现的作品有两次名次，可以计算升降。只出现在一侧的条目保留是哪次观察；空的位置不补成 0 或榜尾。

```python
before = {work: rank for rank, work in enumerate(["A", "B", "C"], 1)}
after = {work: rank for rank, work in enumerate(["C", "A", "D"], 1)}
for work in sorted(before.keys() | after.keys()):
    if work in before and work in after:
        print(work, "名次变化", before[work] - after[work])
    else:
        print(work, "仅上午可见" if work in before else "仅下午可见")
```

运行得到

```text
A 名次变化 -1
B 仅上午可见
C 名次变化 2
D 仅下午可见
```

把报告标题写成“两次榜单前三条对比”，即使将来数据更多，读者也知道原来的统计范围。实际使用时再记录榜单类别、读取页码和采集时间。若要讨论整日热度趋势，就要设计多次观察，单靠两张截面解释不了上榜时长。

[B 站当前热门榜工具](https://api.talenlabs.com/api-hub/tools/bilibili-public-popular) · [TalenLabs](https://www.talenlabs.com/)
