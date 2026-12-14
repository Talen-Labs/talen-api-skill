# 一段短视频转写更新后，怎样只找出需要重新听的词？

同一条作品修订过两次转写，整列标红会让编辑从头听到尾。对校时，改了分段、改了金额、改了语气词，处理优先级完全不同。先做按词块的差异比对，能把回听范围缩到具体的一句话。

> **网页练习**　可用[视频转文字](https://api.talenlabs.com/api-hub/video-to-text)下载口播稿，保存原链接和版本日期，再将校订前后的两份文本放在一起比较。

### 拿两版听写跑一次差异

教学样例故意在短语之间加空格，同事也可以在短稿校对时按停顿分段。中文自然文本直接调用 split 往往只得到整段，长稿可先按已有字幕条目对齐。先保留原本的段落副本，再对两版可比较的词块运行标准库。

```python
from difflib import SequenceMatcher

old = "今天 每盒 十二元 含邮".split()
new = "今天 每盒 二十元 含邮".split()
for tag, a, b, c, d in SequenceMatcher(None, old, new, autojunk=False).get_opcodes():
    if tag != "equal":
        print("原稿", "".join(old[a:b]), "→ 新稿", "".join(new[c:d]))
```

运行得到

```text
原稿 十二元 → 新稿 二十元
```

校验输出只指出两个版本在哪儿分开，无法决定价格到底是多少。发布前请回到原片对应位置，再把核对通过的那一版移入最终稿。金额、时间、人名可以优先回听，其余用词变化交给负责文风的编辑判断。

[飞书口播实测与表格字段](https://api.talenlabs.com/guides/feishu-douyin-transcript/) · [TalenLabs](https://www.talenlabs.com/)
