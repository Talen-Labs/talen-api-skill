# AI 写的选题报告里，这句「原话」真的能在抖音口播里找到吗？

选题报告里有一句带引号的话，编辑点开来源，却只能听到意思相近的表达。把改写当原话的错误很难靠通读发现，可以在交稿前让每条直接引用先过一道文字核对，再回听音频。

> **网页练习**　在[视频转文字](https://api.talenlabs.com/api-hub/video-to-text)提取一份口播稿。若有时间轴，保留 SRT，方便拿着报告里的原话回听对应片段。

### 按作品编号回到对应的转写

下面两条引用有意写得很像。第一条逐字存在，第二条把「十分钟」换成了「马上」。核对时先用作品编号找到那一条转写，只在这条里查；全素材库搜到同一句，也不能证明目标作品的作者这样说过。练习采用精确匹配，保留标点。

```python
transcripts = {"clip-a": "先花十分钟核对原始链接，再交给剪辑。"}
claims = [("clip-a", "先花十分钟核对原始链接"), ("clip-a", "马上核对原始链接")]
for clip, quote in claims:
    start = transcripts[clip].find(quote)
    print(clip, quote, "位置 " + str(start) if start >= 0 else "回听或改作转述")
```

运行得到

```text
clip-a 先花十分钟核对原始链接 位置 0
clip-a 马上核对原始链接 回听或改作转述
```

字符位置能帮编辑快速找到那段转写，不能拿来充当音频秒数。转写本身也可能听错数字、姓名。保留分享链接，重要引语回听；如果是意思相近的总结，去掉引号，并在成稿中标成编辑转述。

[工具怪·短视频文案提取的输入与输出](https://api.talenlabs.com/guides/feishu-douyin-transcript/) · [TalenLabs](https://www.talenlabs.com/)
