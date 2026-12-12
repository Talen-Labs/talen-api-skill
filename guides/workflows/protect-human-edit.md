# 飞书批量回填口播时，怎样留下同事刚改好的那句话？

上午从表里读到一句机器转写，下午准备批量回填时，剪辑已经对着原声修正了一个词。回填脚本如果只认记录编号，就会把人改对的词换回去。这个练习把最小的冲突现场缩成一条记录。

### 比较读取时、写入前和待写入的三份文字

在表里把机器结果和人工校订分列。确实要合并到成稿列时，先保留任务启动时读到的版本，写回前用当前版本做一次比较。下面是本地合并规则的演示。两次读取之间的并发写入仍要靠实际存储提供的条件写入或单一写入者协调。

```python
def merge(base, current, incoming):
    if current == incoming or incoming == base:
        return current, "保留现稿"
    if current == base:
        return incoming, "可回填"
    return current, "待人工合并"

print(*merge("点赞树", "点赞数", "点攒数"))
print(*merge("初稿", "初稿", "校音稿"))
```

运行得到

```text
点赞数 待人工合并
校音稿 可回填
```

验收时让同事在待运行的一行改一个字，再重放同一份样本。能同时找到现稿、机器候选和冲突标记，才方便编辑决定采用哪句。如果同事把成稿故意清空，也属于修改，空值不能当作默认允许覆盖的信号。

[飞书批量提取抖音口播文案实测](https://api.talenlabs.com/guides/feishu-douyin-transcript/) · [TalenLabs](https://www.talenlabs.com/)
