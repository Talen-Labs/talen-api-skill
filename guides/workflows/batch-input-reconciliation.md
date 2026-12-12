# 交给飞书 20 条短视频，怎样找出结果表里完全没出现的那几行？

打开结果表看到一屏绿色，并不能回答「这批是不是全回来」。彻底没写回的那一行连失败标记也没有。做批量提取时，最好能从原来的提交清单逐行对账。

### 给提交行分配自己的编号

以下缩小成四行练习。两行可以指向同一作品，因为交给两个编辑是两个交付任务，所以按本次的提交行编号核对。保留一条明确失败的回执和一条重复的成功回执，看看它们是否会把另一条完全缺少回执的记录掩盖掉。

```python
from collections import defaultdict

submitted = ["行01", "行02", "行03", "行04"]
receipts = [("行01", "成功"), ("行01", "成功"), ("行03", "失败"), ("行04", "成功")]
by_row = defaultdict(list)
for row, status in receipts:
    by_row[row].append(status)
for row in submitted:
    print(row, "、".join(by_row[row]) or "无回执")
```

运行得到

```text
行01 成功、成功
行02 无回执
行03 失败
行04 成功
```

查行02时要回头确认任务是否仍在进行，直接再提交一次可能造成重复执行。行03已经收到失败回执，可按失败原因处理。行01虽然有两条回执，交付清单里也只能销掉一行；这样才能追踪本次提交到底还欠哪条结果。

[飞书多维表格批量口播示例](https://api.talenlabs.com/guides/feishu-douyin-transcript/) · [TalenLabs](https://www.talenlabs.com/)
