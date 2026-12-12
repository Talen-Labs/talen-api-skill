# 飞书里的三行口播，为什么导出 CSV 后看起来变成了五行？

剪辑发来一份 CSV。用文本编辑器打开，数到五个换行，以为多导出了两条视频。实际上，一条口播里就能有换行和英文逗号。用行数校验交付，会把格式完整的文件误判为损坏。

### 自己写出一份带换行的交付文件，再读回来

示例数据带英文逗号、中文引号和一个换行。把它当作普通表格交给 Python 标准库读写，随后核对记录数和两列的原始文字。真实文件用 open 时指定 newline='' 和双方约好的编码，再把下面的内存文本流换成文件。

```python
import csv
from io import StringIO

source = [["作品编号", "口播"], ["0012", '开头,先听一句。\n他说“继续”。'], ["0013", "下一条"]]
stream = StringIO(newline="")
csv.writer(stream).writerows(source)
stream.seek(0)
restored = list(csv.reader(stream))
assert restored == source
print("作品数", len(restored) - 1)
print("首条编号", restored[1][0], "口播段数", len(restored[1][1].splitlines()))
```

运行得到

```text
作品数 2
首条编号 0012 口播段数 2
```

最有说服力的交付检查是选一条有换行、有逗号、编号有前导零的记录，导出后用接收方的导入方式再打开一次。若对方用表格软件，导入时把编号列指定为文本。CSV 能保存字符串，表格软件仍可能自行猜类型。

[飞书文案字段的实际用途](https://api.talenlabs.com/guides/feishu-douyin-transcript/) · [TalenLabs](https://www.talenlabs.com/)
