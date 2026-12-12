# 同事把「原片链接」改名后，怎样在读错整批飞书数据前停下来？

小组把素材导出模板改版了，旧文件第一列是编号，新文件第一列成了编辑。靠「第几列」读数据，会把一整批编辑名当作品编号，还可能一路跑到交付。可以先对表头做一个便宜的检查。

### 用两版导出模板演示一次

下面是消费端脚本的别名字典，列名以你自己的模板为准。每个逻辑字段必须恰好命中一列，既防漏列也防新旧名同时出现。接入飞书原生记录时可按接口暴露的稳定字段标识绑定；这里专门解决只有表头的 CSV 文件。

```python
aliases = {"id": {"作品编号", "作品ID"}, "url": {"原片链接", "来源链接"}}
def column_map(header):
    result = {}
    for key, names in aliases.items():
        hits = [i for i, label in enumerate(header) if label in names]
        if len(hits) != 1:
            raise ValueError(key + " 匹配到 " + str(len(hits)) + " 列")
        result[key] = hits[0]
    return result

print(column_map(["编辑", "来源链接", "作品ID"]))
try:
    column_map(["作品编号", "原片链接", "来源链接"])
except ValueError as error:
    print(error)
```

运行得到

```text
{'id': 2, 'url': 1}
url 匹配到 2 列
```

把检查放在任何写回、批量调用之前。遇到歧义时拿两列的实际含义找模板维护者核实，例如一列可能是作者主页，另一列才是作品链接。选错后再清洗返回结果，通常比在入口修正映射更费时间。

[飞书口播实测中的视频链接输入](https://api.talenlabs.com/guides/feishu-douyin-transcript/) · [TalenLabs](https://www.talenlabs.com/)
