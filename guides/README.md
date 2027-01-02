# TalenLabs 数据接口与表格实操教程

按正在处理的问题选一篇。接口文章给出可运行的参数检查、正式请求格式和验收方法。文中的报价与平台能力以工具页面的当前说明为准。

## 直接用网页版

[TalenLabs 创作者工具](https://api.talenlabs.com/api-hub/creator-tools)按任务提供输入框。拿到视频链接，可以先[把口播转成文字](https://api.talenlabs.com/api-hub/video-to-text)、[导出评论到 Excel](https://api.talenlabs.com/api-hub/comment-export)或[核对单条作品数据](https://api.talenlabs.com/api-hub/post-data)。找选题时可以[查看作者近期作品](https://api.talenlabs.com/api-hub/creator-posts)，或按行业查[抖音低粉爆款](https://api.talenlabs.com/api-hub/douyin-hits)。

做小红书投放前，可先比较[关键词指数](https://api.talenlabs.com/api-hub/keyword-insights)，再分别查看商业博主的[粉丝画像](https://api.talenlabs.com/api-hub/creator-audience)和[达人报价](https://api.talenlabs.com/api-hub/creator-rates)。试用范围与用量以各工具页为准。

## B站

- [B站分集网课字幕怎么一键提取导笔记？四类常见做法实测对比](bilibili-subtitle-tools-compare.md)
- [B 站多 P 评论楼中楼与公开字幕导表前清洗去重指南](bilibili-subtitles-up-dynamics-dedup.md)
- [B站评论和弹幕怎么导出 Excel？插件、脚本与免登录网页工具实测对比](bilibili-comments-danmaku-tools-compare.md)
- [B 站视频评论导出 Excel、楼中楼回复与弹幕高密时段对照指南](bilibili-comments-subreplies-and-danmaku.md)
- [如何按单集整理 B 站番剧评论](api/bilibili-bangumi-comments.md)
- [B 站番剧的季度资料应该如何建档](api/bilibili-bangumi.md)
- [怎样从 UP 主主页找到公开的 B 站收藏夹](api/bilibili-collection-folders.md)
- [从 B 站评论区取一页一级评论做主题编码](api/bilibili-comments.md)
- [凭 B 站 UID 核对 UP 主公开资料](api/bilibili-creator-info.md)
- [如何把 B 站公开收藏夹内容整理成学习清单](api/bilibili-folder-items.md)
- [B 站同名游戏怎么做版本资料卡](api/bilibili-game-detail.md)
- [先列出 B 站游戏榜分类，再决定追踪哪个榜](api/bilibili-game-rank-types.md)
- [比较 B 站游戏榜时，怎样固定同一个榜类](api/bilibili-game-ranking.md)
- [怎样把 B 站热搜词做成可回查的选题日历](api/bilibili-hot-search.md)
- [B 站直播分区名字变化时怎样维护分类表](api/bilibili-live-areas.md)
- [收到 B 站直播间链接后，怎样核对房间资料](api/bilibili-live-room.md)
- [B 站热门榜连续两页怎样合并](api/bilibili-popular.md)
- [想做 B 站热门快报，怎样取一页可复核的榜单](api/bilibili-public-popular.md)
- [不用 API Key 怎样确认 B 站返回的是目标作品](api/bilibili-public-video.md)
- [B 站粉丝数和关注数怎么避免写反](api/bilibili-relation-counts.md)
- [B 站综合搜索怎样比较两种排序](api/bilibili-search.md)
- [B 站一条主评论下的讨论如何单独导出](api/bilibili-subreplies.md)
- [用 B 站动态追踪更新，怎样区分动态和投稿](api/bilibili-user-dynamics.md)
- [按投稿顺序回看一个 B 站 UP 主最近的作品](api/bilibili-user-videos.md)
- [B 站多 P 视频怎样把每一集单独入表](api/bilibili-video-parts.md)
- [B 站多 P 视频如何取到指定分集的公开字幕](api/bilibili-video-subtitle.md)
- [给 B 站素材卡保留来源与作品身份](api/bilibili-video.md)

## 抖音

- [抖音话题标签热词与上升热点怎么查？四类常见方法对比](douyin-topic-hashtag-tools-compare.md)
- [短视频口播文案与批量数据导出怎么接进 AI 和脚本？三类常见接入方式实测对比](video-transcript-api-and-mcp-tools-compare.md)
- [抖音同行主页作品怎么批量导表？抄表、脚本与在线工具实测对比](douyin-creator-posts-tools-compare.md)
- [飞书多维表格怎么批量提取抖音文案与评论？三种接入方式实测对比](feishu-bitable-short-video-tools-compare.md)
- [抖音热点与低粉爆款链接清洗去重及评分指南](douyin-topics-clean-and-low-fan-score.md)
- [抖音同行主页作品批量导出 Excel 与转文字前图文分流实操指南](douyin-creator-posts-batch-and-note-filter.md)
- [抖音低粉爆款怎么找？手动刷榜单、开源脚本与免登在线工具实测对比](douyin-low-fan-hits-tools-compare.md)
- [抖音评论导出 Excel 与视频转文字怎么选？四类常见做法实测对比](compare-douyin-comments-and-video-to-text-methods.md)
- [抖音挑战榜如何整理成可执行的拍摄候选表](api/douyin-challenges.md)
- [做本地内容，怎样固定抖音城市热点的比较范围](api/douyin-city-trends.md)
- [怎么取抖音指定评论下面的回复](api/douyin-comment-replies.md)
- [从一页抖音评论整理出观众真正问过的问题](api/douyin-comments.md)
- [怎样把抖音弹幕整理成片段反馈](api/douyin-danmaku.md)
- [把抖音热门话题排行转成选题观察表](api/douyin-hashtag-ranking.md)
- [从抖音热门内容词里整理一组待验证选题](api/douyin-hot-words.md)
- [怎样从抖音低粉爆款榜里筛出值得细看的样例](api/douyin-low-fan-hits.md)
- [抖音高赞榜能否用来选脚本开头](api/douyin-most-liked.md)
- [怎样比较抖音高播放作品的覆盖与互动](api/douyin-most-played.md)
- [抖音账号改昵称后，如何认回原来的达人](api/douyin-profile.md)
- [抖音热点上升榜和日常热榜应该怎么用](api/douyin-rising-topics.md)
- [用抖音关键词搜索建立可复跑的选题样本](api/douyin-search.md)
- [按行业关键词找抖音视频并把长口播转成纯文字（网页与开源脚本对照）](douyin-search-and-long-video-transcript.md)
- [抖音合集翻页时如何避免漏掉或重复记录作品](api/douyin-series-posts.md)
- [抖音连载合集如何保存自己的标识和名称](api/douyin-series.md)
- [用同款音乐找视频时，如何比较不同拍法](api/douyin-sound-posts.md)
- [抖音同名配乐怎样确认用的是哪一首](api/douyin-sound.md)
- [怎样为一个抖音话题建立作品样本](api/douyin-topic-videos.md)
- [按抖音话题标签与 B 站动态筛同行样片与 UP 主](douyin-topic-and-hashtag.md)
- [发片前找抖音热门内容词与发后 48 小时批量对账指南](douyin-batch-stats-and-hotwords.md)
- [飞书多维表格批量提取抖音文案：粘贴视频链接自动回填一整列指南](feishu-douyin-transcript.md)
- [抖音视频转文字在线工具对比：5 分钟内免登号试用、带时间轴导出逐字稿实测](douyin-video-transcript-vs-bilibili-subtitle.md)
- [给抖音热搜榜留快照，找出再次上榜的话题](api/douyin-trending.md)
- [抖音热搜榜、上升热点与 B 站热搜词跨平台导出对比](douyin-bilibili-hot-trends.md)
- [抖音热门榜单查询与热搜词导出 Excel（配合批量互动统计）](douyin-trending-and-batch-export.md)
- [用达人作品列表核对本周新增了哪些投稿](api/douyin-user-videos.md)
- [把多条抖音作品的互动数按编号回填](api/douyin-video-stats.md)
- [怎样把抖音视频的口播正文交给脚本编辑](api/douyin-video-transcript.md)
- [怎样把一条抖音分享链接登记成可复查的素材](api/douyin-work.md)

## OpenWeather

- [怎么让天气数据带上地点和观测时刻](api/weather-current.md)
- [天气查询遇到重名城市，如何先做地点消歧](api/weather-location.md)

## 视频号

- [在指定视频号内查找讲过某个主题的作品](api/wechat-channels-account-search.md)
- [将视频号合集目录展开为作品清单](api/wechat-channels-collection-posts.md)
- [怎样列出同一个视频号的不同合集](api/wechat-channels-collections.md)
- [视频号评论采样怎样接续下一页](api/wechat-channels-comments.md)
- [怎样把视频号历史直播归入场次表](api/wechat-channels-live-history.md)
- [把视频号账号标识和展示名分别存放](api/wechat-channels-profile.md)
- [在视频号按关键词搜作品，怎样避免误把同名账号算进去](api/wechat-channels-search.md)
- [手头只有视频号作品编号，怎样补可分享链接](api/wechat-channels-share-url.md)
- [按账号整理视频号作品，怎样保留分页断点](api/wechat-channels-user-videos.md)
- [微信视频号评论导出与账号作品检索操作对照指南](wechat-channels-comments-and-profile.md)
- [视频号分享链接怎样和素材表的原记录对上](api/wechat-channels-video.md)

## X

- [如何核对一条 X 公开帖子的正文和作者](api/x-public-post.md)

## 小红书

- [合作前怎样建一张小红书博主核对卡](api/xiaohongshu-collab-creator.md)
- [查询小红书博主前，怎样确认平台有哪些筛选标签](api/xiaohongshu-creator-categories.md)
- [怎样把小红书博主检索结果变成可去重的候选池](api/xiaohongshu-creator-list.md)
- [怎样给一个小红书博主的笔记建立分析样本](api/xiaohongshu-creator-notes.md)
- [如何判断小红书粉丝趋势图上的断点](api/xiaohongshu-fan-history.md)
- [小红书粉丝年龄占比和城市占比能直接相乘吗](api/xiaohongshu-fan-profile.md)
- [如何读小红书一个词的指数和博主分布](api/xiaohongshu-keyword-stat.md)
- [从小红书带货主播列表做一轮初筛](api/xiaohongshu-live-creators.md)
- [一篇小红书笔记的点赞和收藏怎样分列归档](api/xiaohongshu-note-basic.md)
- [比较小红书博主笔记表现，先固定哪几个筛选项](api/xiaohongshu-note-performance.md)
- [如何区分两个同名的小红书博主](api/xiaohongshu-profile.md)
- [找相似博主时怎样防止候选名单越扩越偏](api/xiaohongshu-similar-creators.md)
- [怎样区分小红书视频口播与笔记图文文案](api/xiaohongshu-video-transcript.md)

## 数据处理实操

- [抖音作品编号末尾是 4218，为什么进了 JavaScript 就变成 4000？](workflows/short-video-id-javascript.md)
- [评论区出现三次“求链接”，报告里能写百分之多少？](workflows/sampling-frame.md)
- [两条视频的互动率都是百分数，为什么一平均就错了？](workflows/weighted-engagement.md)
- [今天查到的播放数比昨天小，周报要把负数改成零吗？](workflows/negative-counter-delta.md)
- [三条作品加上五条评论，为什么总播放量翻倍了？](workflows/duplicate-expansion.md)
- [热门榜的位置掉了还是只跌出了这次读取的第一页？](workflows/partial-rank.md)
- [飞书批量回填口播时，怎样留下同事刚改好的那句话？](workflows/protect-human-edit.md)
- [AI 写的选题报告里，这句「原话」真的能在抖音口播里找到吗？](workflows/quoted-evidence.md)
- [一段短视频转写更新后，怎样只找出需要重新听的词？](workflows/transcript-change-review.md)
- [交给飞书 20 条短视频，怎样找出结果表里完全没出现的那几行？](workflows/batch-input-reconciliation.md)
- [飞书里的三行口播，为什么导出 CSV 后看起来变成了五行？](workflows/csv-roundtrip.md)
- [一条 00:10 发布的作品为什么进了昨天的短视频日报？](workflows/timezone-day.md)
- [同事把「原片链接」改名后，怎样在读错整批飞书数据前停下来？](workflows/schema-rename.md)
- [怎样让选题周报在一个月后还能复现当时看到的播放量？](workflows/asof-replay.md)
- [飞书批量提取口播值不值得用？先把回听和返工也计时](workflows/time-saved-pilot.md)
- [短视频数据接口怎么比价？用一百条任务算一次「可交付行」成本](workflows/effective-row-cost.md)
- [短视频接口返回 0、null 和缺字段，写进飞书时分别填什么？](workflows/missing-zero-views.md)
- [一条爆款把平均播放拉高了，怎么跟编辑讲清账号的常态？](workflows/spike-vs-typical.md)
- [该装飞书字段捷径，还是给脚本接数据接口？从两张交付单判断](workflows/field-or-api.md)
- [抽五条口播给两位编辑验收，怎样保证他们各自打开的是同一批？](workflows/repeatable-audit.md)
- [五分钟里查两次 B 站数据，为什么历史表只该留一个观测点？](workflows/observation-clock.md)
- [想接「短视频数据接口」，怎样从返回字段里挑到真正要的工具？](workflows/selection-by-required-output.md)

## B 站专栏与延伸实操

- [同一条 B 站视频，两次查到的播放量为什么不同？](https://github.com/Talen-Labs/viral-content-skill/blob/main/guides/bilibili-public-counters.md)
- [B站视频多了10条评论，我能知道大家在讨论什么吗？](https://www.bilibili.com/opus/1280838356723302418)
- [同一个 BV 号，为什么我拿到的是另一集字幕？](https://www.bilibili.com/opus/1280850090584440851)
- [把 B 站收藏夹做成学习清单，刷新后还留得住“已学完”吗？](https://www.bilibili.com/opus/1280850116339564550)
- [视频剪掉前 12 秒，旧字幕该往前挪多少？](https://www.bilibili.com/opus/1280852495767175238)
- [想比较两期 B 站投稿，为什么我先把播放量高的那期移出了表？](https://www.bilibili.com/opus/1280852500024393734)

## 飞书公开实操手册

以下手册均已在飞书开放「互联网获得链接的人可阅读」，可直接在浏览器打开或作为多维表格与工具选型参考：

- [不用写循环分页工作流，一张飞书多维表格配合网页工具核验达人弹幕与楼中楼追问](https://s24u7xr5dc.feishu.cn/wiki/SkMlwHWUQiijnCkhtuQcIDhrnok)
- [运营和店长不用盯手机抄数：怎么在飞书多维表格配合网页工具做内容词选品与 48 小时互动对账](https://s24u7xr5dc.feishu.cn/wiki/U1Dtw11VviFWNIkhfUicl7ebn9d)
- [抖音评论导出 Excel 哪种方法最稳？四类常见方式实测对比](https://s24u7xr5dc.feishu.cn/wiki/QWBtw2uNbipJ4pkI7QRc9rxVnYg)
- [抖音和 B 站视频转文字怎么选？四类常见做法实测对比](https://s24u7xr5dc.feishu.cn/wiki/KqJqwXBYDiE62Bki4r7c05J9nhh)
- [抖音低粉爆款怎么找？1 分钱拉近 7 天低粉高赞榜实操手册](https://s24u7xr5dc.feishu.cn/wiki/JaARwHxrCi2eISkG9eGclHLQngg)
- [B 站评论、楼中楼与公开字幕怎么导出整理进表格？](https://s24u7xr5dc.feishu.cn/wiki/RpvwweZW9i86zckqYPwcsIlqnzd)
- [抖音同行近期作品批量导表与 48 小时互动增量复盘手册（TalenLabs）](https://s24u7xr5dc.feishu.cn/wiki/Aju8wdTeHiflVDkwHHhcHF3Jndb)
- [小红书与视频号公开评论怎么区分免费导出与 Plus 达人研究接口？](https://s24u7xr5dc.feishu.cn/wiki/OvPlwmEnYiaDSgkAEbvcdWSynzg)
