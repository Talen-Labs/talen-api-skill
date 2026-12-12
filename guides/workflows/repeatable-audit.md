# 抽五条口播给两位编辑验收，怎样保证他们各自打开的是同一批？

同事分别打开同一批飞书素材，各自按随机函数抽五条。两人都说已验收，却无法解释为什么意见相反。若想讨论的是判断标准，先让两个编辑看到相同样本，并能在交换排序后再抽到它们。

### 用固定批次和记录编号生成抽样顺序

下面把样本缩小为抽三条。候选编号先去重，结合事先定好的批次标识计算摘要，按摘要及原编号排序。别用 Python 内置的 hash 做跨进程复现。真实验收前还要冻结完整候选清单，增删作品会改变哪些编号排在最前面。

```python
from hashlib import sha256

def select(rows, batch, n):
    def order(record):
        return sha256((batch + "|" + record).encode()).digest(), record
    return sorted(set(rows), key=order)[:n]

rows = ["A", "B", "C", "D", "E", "F"]
first = select(rows, "试验甲", 3)
assert len(set(first)) == 3
print("倒序后同样本", first == select(list(reversed(rows)), "试验甲", 3))
print("重复输入后同样本", first == select(rows + ["A"], "试验甲", 3))
```

运行得到

```text
倒序后同样本 True
重复输入后同样本 True
```

发给编辑的清单写上批次、记录编号和核对项目，如「金额是否听清」「说话人是否切换」。若目标是找失败原因，可额外建一组已知困难样本；把它与固定抽样分开，才不会把特意挑进来的问题当作整批的错误率。

[飞书批量产出口播与回听检查](https://api.talenlabs.com/guides/feishu-douyin-transcript/) · [TalenLabs](https://www.talenlabs.com/)
