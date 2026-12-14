# 五分钟里查两次 B 站数据，为什么历史表只该留一个观测点？

脚本在 10:00 和 10:01 各请求一次，数据库就有了两个请求日志。能不能画成两个独立观测点，要看服务实际返回的采集时间。TalenLabs 的免费 B 站公开作品接口说明里写明，同一作品的结果最长可复用五分钟。

> **网页练习**　可在[作品数据查询](https://api.talenlabs.com/api-hub/post-data)里两次输入同一个 BV 号。分开记录你发起查询的时间，以及来源实际提供的采集时间。

### 把请求时间和采集时间排成两列

下面三条输入都是教学数据。同一个作品、同一采集时刻出现两次时，本地快照表只保留一份；网络请求日志仍可记三条。也要处理同一个采集时刻却出现两个数的异常，保留原始记录以便核对，避免静默覆盖。

```python
reads = [("10:00", "09:59", 60), ("10:01", "09:59", 60), ("10:08", "10:07", 60)]
observed = {}
for requested, collected, plays in reads:
    key = ("示例作品", collected)
    if key in observed and observed[key] != plays:
        raise ValueError("同一快照的计数冲突")
    observed[key] = plays
print("请求", len(reads), "次；独立采集时间", len(observed), "个")
```

运行得到

```text
请求 3 次；独立采集时间 2 个
```

第三次返回的播放量仍是 60，却有新的采集时间，所以它是另一个观测点。仅凭数字是否变化去重，会把真实的持平期也删掉。正式表里请保存完整带日期和时区的 collected_at，另留程序收到响应的时间，日后才能解释延迟。

[免费 B 站接口的采集时间与复用说明](https://api.talenlabs.com/guides/bilibili-public-video/) · [TalenLabs](https://www.talenlabs.com/)
