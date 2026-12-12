# 短视频接口返回 0、null 和缺字段，写进飞书时分别填什么？

在运营看板里，真实的零、一时读不到的值、这一类响应根本没有的字段，看起来都像一个空格。用一行 get 加默认值就能把三种状态压成零，图表会多出其实没发生的变化。

### 用三个本地响应演练导入规则

保留「数值」和「状态」两列。这个样例只接收非负整型计数，把布尔值和异常类型交给人工判断，避免真值被无声计为一次播放。不同接口的字段定义可能不同，先查对应说明再决定要不要接受字符串数字或额外状态。

```python
def decode(row):
    if "plays" not in row:
        return None, "缺字段"
    value = row["plays"]
    if value is None:
        return None, "无读数"
    if type(value) is not int or value < 0:
        return None, "格式待核对"
    return value, "有效"

for item in [{"plays": 0}, {"plays": None}, {}, {"plays": True}]:
    print(*decode(item))
```

运行得到

```text
0 有效
None 无读数
None 缺字段
None 格式待核对
```

图表只接收「有效」的数值，旁边另列覆盖条数。接收方如果必须填数字，应和报表维护人约定单独的状态字段，不能只导出一列零丢掉原因。一旦保存了原始响应，以后接口格式变化还能回头区分数据变化与导入错误。

[B 站公开统计接口实测与输出字段](https://api.talenlabs.com/guides/bilibili-public-video/) · [TalenLabs](https://www.talenlabs.com/)
