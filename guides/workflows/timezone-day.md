# 一条 00:10 发布的作品为什么进了昨天的短视频日报？

日报按北京时间分组，数据仓库存 UTC，同一时刻会有两个不同的日期。若在转换时区前直接截取时间字符串的前十个字符，午夜附近的作品就会归错天。

### 把两个只相差二十分钟的时刻放在一起

下面使用带偏移的 ISO 时间字符串。先按时间点解析，再转换到业务采用的时区，最后提取日期。练习使用日期明确的北京时间；真实业务跨多个地区时应按报告定义使用相应时区。有些响应返回 Unix 时间，先对照字段说明弄清秒与毫秒。

```python
from datetime import datetime, timedelta, timezone

beijing = timezone(timedelta(hours=8))
for raw in ["2026-05-01T15:50:00+00:00", "2026-05-01T16:10:00+00:00"]:
    local = datetime.fromisoformat(raw).astimezone(beijing)
    print(raw[:10], "→", local.strftime("%Y-%m-%d %H:%M"))
```

运行得到

```text
2026-05-01 → 2026-05-01 23:50
2026-05-01 → 2026-05-02 00:10
```

把这两条测试数据放到日报构建脚本里，预期应当分属两天。归档多留一列原始时刻，报表里标明按北京时间、按作品发布时间统计。若另一张表统计的是抓取日期，即使双方时区相同，两张表也可能给出不同结果。

[B 站视频取数与作品资料](https://api.talenlabs.com/guides/bilibili-public-video/) · [TalenLabs](https://www.talenlabs.com/)
