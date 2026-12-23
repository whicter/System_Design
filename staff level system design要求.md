# Staff Level System Design 要求：怎么防止被降级 <a id="toc"></a>

> 来源：小红书「为什么L5面系统设计被降级到L4？」（ABX，2026-12-22，图文 7 页，https://xhslink.com/o/5nkhruv6FgJ ）。作者说自己在北美大厂面 system design、参加 debrief（面试后的定级讨论）；这是一个人的经验，不是哪家公司的官方标准。原帖比较的是 L4 和 L5；**Staff 那一列、例子和练习计划是我补充的**，标了“补充”。
>
> 评分点、加分清单、打分表在 [05 §1.1](05-system-design.md#s1-1)、[§1.4](05-system-design.md#s1-4)、[§1.9](05-system-design.md#s1-9)，这里不重复。这篇只讲一件事：**主流程画完以后，怎么证明你是 Staff。**

**目录**
- [1. 一句话结论](#c1)
- [2. 三个级别差在哪](#c2)
- [3. 每个故障用五句话讲完](#c3)
- [4. 原帖的例子：Feed 的下游变慢了](#c4)
- [5. 积压、DLQ 和重放](#c5)
- [6. 回滚：最能拉开差距的一题](#c6)
- [7. 灰色故障：监控全绿，用户在骂](#c7)
- [8. 60 分钟怎么分](#c8)
- [9. 三条练熟的故障链](#c9)
- [10. 怎么练](#c10)
- [11. 面完自查](#c11)

---

## 1. 一句话结论 <a id="c1"></a> [↑ 目录](#toc)

**一切正常时怎么跑，讲得再完整也只能证明你是可靠的 L4。** 这张图 AI 十秒就能画出来。定级看的是：出事以后你先停什么、牺牲什么、怎么退回来。

原帖还提到，有人图很普通，被追问后当场砍掉一半功能，反而拿了 L5。因为砍功能说明他知道什么最重要。

> EN: *"The happy path is the easy half. Let me show you what breaks first, what I'd give up, and how we'd get back."*

## 2. 三个级别差在哪 <a id="c2"></a> [↑ 目录](#toc)

| 面试官问 | L4 的回答 | L5 的回答 | Staff 还要多说什么（补充） |
|---|---|---|---|
| 主流程 | 按给的条件搭出来，缺什么补什么 | 很快讲完，把时间留给风险 | 自己说出最危险的一处，并主动把话题带过去 |
| 下游变慢 | 扩容、重试 | 先限制影响范围，说清代价 | 说出**下一个**会坏的地方，以及哪个团队要配合 |
| 积压 | 降级 + DLQ | 说清丢什么、保什么、用户会看到什么 | 说出这个决定归谁做，事先怎么和产品定好 |
| 看什么指标 | CPU、内存 | 积压增速、DLQ 流入速度、用户看到的延迟 | 哪个指标说明事故**真的结束了** |
| 发版出事 | 回滚代码 | 回滚代码，还要修坏版本写进去的数据 | 一开始就把数据设计成能回滚的 |

## 3. 每个故障用五句话讲完 <a id="c3"></a> [↑ 目录](#toc)

（补充）按这个顺序说，约 3 分钟一个故障，不会漏，也不会变成报组件名。

| 顺序 | 说什么 | 例子：下单时库存服务变慢 |
|---|---|---|
| 1. 影响谁 | 哪些用户、多久以后 | 新订单停在 PENDING，几分钟内连接池占满，浏览商品也变慢 |
| 2. 先停什么 | 第一个动作，要快 | 在入口拒绝一部分新订单，给库存调用设硬超时 |
| 3. 牺牲什么 | 明说代价 | 有些用户现在下不了单；已经付款的一单都不能丢 |
| 4. 看什么 | 一个能说明恢复的指标 | 最老的 PENDING 订单等了多久 |
| 5. 怎么恢复数据 | 出事期间留下的烂摊子 | 用同一个 `orderId` 限速对账，逐个改成成功或取消 |

> EN: *"New orders pile up in PENDING, and within minutes the connection pool is full. First I shed new orders at the edge. That costs us some sales, but no paid order is lost. I watch the age of the oldest PENDING order. Then I reconcile them at a limited rate, using the same order ID."*

**顺序不能反。** 很多人一开口就是第 5 步（DLQ、对账），面试官听到的是：火还在烧，你在讨论怎么重新装修。

## 4. 原帖的例子：Feed 的下游变慢了 <a id="c4"></a> [↑ 目录](#toc)

题目是带推送的 Feed：用户发帖写进主库，消息进队列，worker 把帖子写进每个粉丝的 inbox（写扩散，fan-out on write）。面试官指着 worker 这一段问：

> *"A user with millions of followers posts, or one storage shard starts timing out. What happens in the next ten minutes?"*

**会丢分的回答**：“worker 是无状态的，自动扩容；超时就重试。” 每句都对，但是：
- 瓶颈在变慢的分片和它的连接池，不在 worker。**加 worker 等于加压力。**
- 没有上限的重试会让请求成倍增加，变成重试风暴（retry storm），把只是变慢的分片打挂。

**能得分的回答**：先把影响关在一个地方，再说代价。

| 做什么 | 挡住了什么 | 代价 |
|---|---|---|
| 高粉丝账号不写进每个 inbox，粉丝打开时再读（混合模式） | 一条帖子变成几百万次写 | 读的逻辑更复杂，延迟高一点 |
| 每次写分片都有硬超时，重试次数有上限，间隔加随机抖动（jitter） | 重试风暴 | 有些粉丝晚一点看到 |
| 每个分片用自己的连接池（bulkhead，像船舱一样隔开） | 一个慢分片占满所有连接，拖慢其他分片 | 连接总数变多，平时有些闲着 |

> EN: *"Adding workers makes it worse, because the bottleneck is the slow shard. I'd contain it: a separate connection pool per shard, hard timeouts, and capped retries with jitter. High-follower accounts switch to pull on read. The cost is a more complex read path and slightly slower reads."*

Feed 的完整答案见 [05 §3.8](05-system-design.md#s3-8)。

## 5. 积压、DLQ 和重放 <a id="c5"></a> [↑ 目录](#toc)

**积压时，“降级 + DLQ” 不算回答。** 面试官会接着问：降的是什么？用户会看到什么？

- 可以停的：链接预览、点赞数更新。
- 可以晚的：很久没登录的粉丝先不写，等他们回来再读。
- 可以换的：改成读的时候再查，接受缓存里的数据旧几分钟。
- 不能停的：发帖本身要成功，作者自己要能马上看到。

**告警看业务，不看 CPU**：积压涨得多快、DLQ 每分钟进多少、发帖到粉丝看见要多久。降级做成**一个开关**，值班的人先打开止血，再查原因。

**DLQ 恢复时的三个坑**
1. **里面混着两种消息**：超时的（重试就好）和每次都会失败的（poison pill）。先分开，后一种不能自动重放。
2. **几小时的积压加上线上流量一起灌回去**，会把刚恢复的数据库再打挂。重放要限速，线上流量优先。
3. **旧消息覆盖新数据**：用户 10:00 改名 A，10:05 改名 B；10:00 那条进了 DLQ，11:00 重放，名字又变回 A。写入时带版本号，只接受更新的版本：

```sql
UPDATE profiles
SET name = 'A', version = 7
WHERE user_id = 42 AND version < 7;
-- 0 rows updated means a newer write already landed, so skip this message
```

> EN: *"Before I replay anything, I split timeouts from poison messages. Then I replay at a limited rate behind live traffic, and every write carries a version, so an old message can't overwrite newer data."*

**原帖留的开放题**：DLQ 积了好几个小时，里面有两个 schema 版本，用户的数据这期间也变了。是限速重放，还是丢掉过期的再离线回填？谁来决定？

（补充）我的答法：**看这条消息过期以后还有没有用。**
- 钱、订单、权限：一条都不能丢，按版本限速重放。旧 schema 先转换成新的再处理。
- Feed、推送、计数：过期的直接丢，用主库的当前状态离线重算（backfill），比重放几百万条旧事件更快也更准。
- 谁决定：产品负责人定“多旧算过期”，工程定重放速度。**这个数要在事故之前写进文档。**

> EN: *"It depends on whether an old message still matters. Money and orders: replay all of them, versioned and rate limited. Feed and counters: drop what's expired and rebuild from the source of truth. Product owns the expiry number, and we agree on it before the incident."*

Kafka 积压的排查步骤和追平时间怎么算，见 [05 §2.18 的实战 case](05-system-design.md#s2-18-lag)。

## 6. 回滚：最能拉开差距的一题 <a id="c6"></a> [↑ 目录](#toc)

原帖认为这是 L4 和 L5 差得最远的地方。面试官问：

> *"Your new version has been live for an hour and it's writing bad data. What do you do?"*

只说“回滚到上一个版本”不够：**代码退回去了，这一小时写坏的数据还在**，旧代码可能还读不懂新格式。

| 什么时候 | 做什么 | 没做会怎样 |
|---|---|---|
| 上线前 | 表结构新旧代码都能读写：先加列，等所有代码都用上，再删旧列 | 回滚后旧代码直接报错 |
| 上线前 | 每一行记下是哪个版本写的（`writer_version`） | 分不清哪些行是坏的 |
| 上线前 | 写好并试跑过数据修复脚本 | 半夜出事现写脚本，容易二次事故 |
| 上线中 | 新版本先只算不生效，和旧版本比结果（dark run）；再按 1% → 10% → 50% 放量 | 一出错就影响所有人 |
| 出事后 | 关开关 → 停掉还在写坏数据的任务 → 按 `writer_version` 找出坏行 → 限速修复 → 对账 | 一边修，一边还在写坏 |

> EN: *"Rolling back the binary isn't enough. The new version already wrote bad rows, so I need versioned writes and a repair job. I turn the flag off, stop the writers, find the rows by writer version, repair them at a limited rate, and reconcile."*

**有些东西退不回来**（补充）：发出去的邮件、扣掉的钱、已经发货的包裹。这些只能补偿（退款、更正邮件），所以放量要更慢，而且真正执行前先过一次检查。

## 7. 灰色故障：监控全绿，用户在骂 <a id="c7"></a> [↑ 目录](#toc)

原帖把灰色故障（grey failure）放在 L5 上段和 Staff：服务**没有挂，一直返回 200**，但最慢的那些请求越来越慢，或者结果是错的。健康检查是绿的，DLQ 是空的，按“服务挂了怎么办”准备的答案一个都用不上。

（补充）怎么答：
- **怎么发现**：从用户那一侧量，例如下单成功率、发帖到看见的时间；看 p99，不看平均值；把每台机器和同伴比，找出特别慢的那台。
- **先做什么**：把慢的那台摘掉，但**限制同时最多摘几台**，否则剩下的机器会被压垮。
- **代价**：偶尔会误摘一台好机器。

> EN: *"This one won't trip a health check, because the server still returns 200s. I'd catch it by comparing each instance's p99 with its peers, and eject the outlier. I cap ejections at, say, ten percent of the fleet, so we don't drain ourselves."*

## 8. 60 分钟怎么分 <a id="c8"></a> [↑ 目录](#toc)

（补充）和 [05 §1.3](05-system-design.md#s1-3) 是同一个时间表，这里只看重点放在哪：

| 时间 | 做什么 | 目的 |
|---|---|---|
| 0–30′ | 需求、估算、API、主流程 | 证明你会搭；讲得干脆，不要逐个介绍组件 |
| 30–55′ | 两个深挖 + 两条故障链，至少一条讲到回滚和数据修复 | **定级靠这 25 分钟** |
| 55–60′ | 最大的取舍、最大的风险、下一步 | 让面试官好写反馈 |

**讲完主流程，自己转过去，不要等面试官问：**

> *"The happy path is done. The riskiest part is the inventory call, so I'd like to spend the next ten minutes on what happens when it slows down."*

**面试官有别的想法就跟着走：**

> *"Happy to go there instead. I'll come back to the slow-inventory case if we have time."*

**时间不够先砍什么**：砍功能，不砍故障。

> *"I'll drop search and recommendations from v1, so we have time for the part that can lose money."*

**别和自己前面说的话打架**：第 10 分钟说了“绝不超卖”，第 40 分钟为了扛流量说“库存先从缓存扣”，面试官会抓住这一点。改主意可以，但要自己说出来：

> *"Earlier I promised no overselling. This cache would break that, so I'm keeping the conditional update in the database and only using the cache to turn people away early."*

## 9. 三条练熟的故障链 <a id="c9"></a> [↑ 目录](#toc)

（补充）每条都是上面的五句话，换个题也能用。

| | 订单 + 库存 | 定时任务（job scheduler） | 评论 + 附件扫描 |
|---|---|---|---|
| 出了什么事 | 库存服务变慢 | 整点时，一个租户的几百万个任务占满 worker | 病毒扫描服务挂了 |
| 影响谁 | PENDING 订单堆积，连接占满 | 其他租户的任务全部晚跑 | 如果发评论要等扫描，所有人都发不了 |
| 先停什么 | 入口拒绝一部分新订单 | 给每个租户设并发上限 | 评论照发，附件显示“扫描中”，不能下载 |
| 牺牲什么 | 一部分新订单 | 大租户的任务晚一点 | 附件晚几分钟才能打开 |
| 看什么 | 最老 PENDING 的等待时间 | 该跑的时间和实际开跑的时间差多少 | 最老一个没扫的附件等了多久 |
| 怎么恢复 | 同一个 `orderId` 限速对账 | 错过的任务按规则处理：报表只补最新一次，扣款每次都补 | 限速补扫，新附件优先 |

> EN（定时任务）: *"One tenant's hourly jobs fill every worker, so everyone else runs late. I cap concurrency per tenant. The big tenant waits longer, and the metric is due-to-start delay. For missed runs, a report only needs the latest one; a billing job needs every one."*

> EN（评论）: *"If the scanner is down, comments still post. The attachment shows as 'scanning' and can't be downloaded, so we never serve an unscanned file. I watch the oldest unscanned attachment, then catch up at a limited rate."*

## 10. 怎么练 <a id="c10"></a> [↑ 目录](#toc)

- **背一张更长的故障清单没有用**：原帖说，那只是更高级的模板，多问一层就露馅。
- **只和 AI 练也不够**：原帖说它容易夸你，也很少回头质疑你十分钟前说的假设。

（补充）所以要明确让对方攻击你：

> *"Act as a skeptical Staff interviewer. Don't praise me. Every ten minutes, pick one assumption I made earlier and break it. At the end, tell me the level you'd give and the sentence that decided it."*

| 哪天 | 做什么 |
|---|---|
| 第 1–3 天 | 每天一道题：主流程 15 分钟讲完，再讲它的故障链，录音 |
| 第 4 天 | 一场完整的 60 分钟 mock，按 [05 §1.9](05-system-design.md#s1-9) 打分 |
| 第 5 天 | 只补第 4 天暴露的问题，不学新题 |

**经历面（experience round）也会影响定级**：准备一个你自己做的决定，讲清放弃了哪些方案、怎么说服别的团队、出事后怎么退回来。

## 11. 面完自查 <a id="c11"></a> [↑ 目录](#toc)

每次 mock 后逐条打勾，**少于 6 个就按“可能被降级”处理**（补充，这个数是自己定的练习标准）：

- [ ] 主流程 30 分钟以内讲完。
- [ ] 最危险的地方是我自己先说的，不是面试官问出来的。
- [ ] 至少一次说了“先停什么”，而不是先说加什么。
- [ ] 每个方案都说了代价，以及谁承担。
- [ ] 说出了一个和用户体验有关的告警，不是 CPU。
- [ ] 讲了回滚，并且讲到坏数据怎么修。
- [ ] 重放时讲了限速和版本号。
- [ ] 砍掉了至少一个功能，并说了为什么。
- [ ] 后面的回答没有推翻前面的承诺；推翻了也是我自己指出来的。
