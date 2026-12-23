# 05 · System Design（Staff 级，2026–2027）

> 定位：Staff / Senior Staff（Google L6–L7、Meta E6–E7、Amazon L6–L7 同级）后端/平台岗位。
> 语言约定：**中文 = 理解与笔记；English = 面试时直接说出口的句子。**

**目录** <a id="toc"></a>

- [0. 时间紧时的最短路径（算法和 AI 学习优先时用）](#s0)
- [目录](#h1)
- [1. Staff 级 SD 考什么](#s1)
  - [1.1 Senior vs Staff：同一道题，评分点不同](#s1-1)
  - [1.2 45 分钟框架（Meta/Google 常见）](#s1-2)
  - [1.3 60 分钟框架（Amazon/Stripe/部分 Staff loop）](#s1-3)
  - [1.4 Staff 级加分动作清单（每场至少做 3 个）](#s1-4)
  - [1.5 常见扣分 → 替代做法](#s1-5)
  - [1.6 三个让推理“看得见”的习惯（边界 → 决策式审查 → 收尾）](#s1-6)
    - [习惯 1：先画边界，再放服务](#h2)
    - [习惯 2：“Do a reliability / security / cost review of this design” → 当成决策题，不背清单](#h3)
    - [习惯 3：每个回答以“取舍 + 风险 + 下一步检查”收尾](#h4)
  - [1.7 需求发现清单（0–5′ 用；7 项，问完写一张“需求与假设”便签）](#s1-7)
    - [把数字变成设计：9 个指标 × 3 档](#s1-7-tiers)
  - [1.8 被追问、被反驳、被改需求：五个固定套路](#s1-8)
  - [1.9 自评打分表、按模式的标准追问、画完图自查](#s1-9)
- [2. 核心积木速查](#s2)
  - [2.1 Partitioning / Sharding](#s2-1)
  - [2.2 Replication & Consistency](#s2-2)
  - [2.3 Caching](#s2-3)
  - [2.4 Queues / Streams](#s2-4)
  - [2.5 Idempotency & Dedup](#s2-5)
  - [2.6 Outbox / CDC（双写问题）](#s2-6)
  - [2.7 Saga / Compensation](#s2-7)
  - [2.8 Workflow Engine & State Machine](#s2-8)
  - [2.9 Rate Limiting & Backpressure](#s2-9)
  - [2.10 Retries with Jitter](#s2-10)
  - [2.11 Multi-region / Multi-DC](#s2-11)
  - [2.12 Deterministic Routing / Gradual Rollout](#s2-12)
  - [2.13 Observability](#s2-13)
  - [2.14 Back-of-envelope 速查](#s2-14)
  - [2.15 Security & Recovery：身份优先授权 + RTO/RPO](#s2-15)
  - [2.16 迁移：分批（wave）、切换标准、回滚触发](#s2-16)
  - [2.17 从真实大事故学到的设计教训（Staff 加分素材）](#s2-17)
  - [2.18 Kafka 机制层追问 10 题（消息队列八股的 Staff 答法）](#s2-18)
    - [实战 case：线上积压了几百万条，先扩消费者还是扩分区？](#s2-18-lag)
  - [2.19 DNS 与负载均衡（GSLB、L4/L7、分层部署、客户端负载均衡）](#s2-19)
    - [客户端负载均衡（client-side load balancing）：P2C + aperture](#s2-19-client)
  - [2.20 CDN：选边缘、回源、新鲜度](#s2-20)
  - [2.21 Blob / 对象存储：分块、元数据、垃圾回收](#s2-21)
  - [2.22 通信方式与故障模型（RPC、推送协议、fail-stop → Byzantine）](#s2-22)
  - [2.23 AI 组件当积木（AI building blocks）](#s2-23)
  - [2.24 可用性与容量规划](#s2-24)
- [3. 题库](#s3)
  - [3.1 ★ Distributed Rate Limiter](#s3-1)
  - [3.2 ★ Notification System（push / email / SMS / in-app）](#s3-2)
  - [3.3 ★ Payment System & Ledger（最高优先，领域最近）](#s3-3)
  - [3.4 ★ KYC / Identity Verification Platform（你的主场——但按“通用设计题”答）](#s3-4)
  - [3.5 ★ Workflow Orchestration Engine / Distributed Job Scheduler](#s3-5)
  - [3.6 ★ Webhook Delivery Platform](#s3-6)
  - [3.7 ★ Feature Flag & Dynamic Config Platform（含 policy-as-config）](#s3-7)
  - [3.8 ★ News Feed（Meta 高频，你的短板，必须练熟）](#s3-8)
  - [3.9 经典题（按模式分组）](#s3-9)
    - [读扩展](#s3-9-reads)
    - [写扩展与计数](#s3-9-writes-counting)
    - [扇出（fan-out）](#s3-9-fan-out)
    - [实时更新](#s3-9-realtime)
    - [争用与正确性](#s3-9-contention)
    - [异步长任务与管道](#s3-9-async-pipelines)
    - [地理位置](#s3-9-geo)
    - [基础设施积木题](#s3-9-infra)
  - [3.10 领域题关键点](#s3-10)
  - [3.11 ★ Distributed Unique ID Generator（分布式唯一 ID 生成器）](#s3-11)
    - [方案 A：Snowflake（雪花算法）——本地算，不走网络](#h6)
    - [方案 B：号段模式 + 双缓冲（Leaf-segment, double buffer）——批量向数据库要号](#h7)
    - [怎么选](#h8)
    - [对外单号：别让竞争对手数出你的订单量](#h9)
    - [因果顺序：Lamport 时钟、向量时钟、TrueTime](#s3-11-causality)
    - [追问 & 英文回答](#h10)
    - [原帖纠错（照原帖说会被问倒的地方）](#h11)
  - [3.12 ★ Top-K / Trending（实时热门榜：最近一小时最热的 K 个）](#s3-12)
    - [主路径：按 itemId 分区 → 窗口计数 → 本地 top-k → 合并 → Redis](#h12)
    - [精确 vs 近似：Count-Min Sketch + Space-Saving](#h13)
    - [窗口与迟到数据：滚动 / 滑动 / watermark](#h14)
    - [热点、重算与上线](#h15)
    - [追问 & 英文回答](#h16)
  - [3.13 ★ Tinder：滑卡、配对、配对通知](#s3-13)
    - [主流程：滑动 → 原子置位 → 配对 → 通知](#s3-13-flow)
    - [深挖](#s3-13-deep)
  - [3.14 ★ Spotify：歌单编辑、多设备同步、播放](#s3-14)
    - [主流程：编辑 → 版本 +1 → 其他设备按版本补 → 播放](#s3-14-flow)
    - [深挖](#s3-14-deep)
  - [3.15 ★ 百万用户广播推送：10 分钟发完、不丢不重](#s3-15)
    - [主流程：拆批 → 过滤和去重 → 按供应商限速发送](#s3-15-flow)
    - [深挖](#s3-15-deep)
  - [3.16 ★ YouTube：上传、转码、播放](#s3-16)
    - [主流程：直传 → 并行转码 → manifest → CDN 播放](#s3-16-flow)
    - [深挖](#s3-16-deep)
  - [3.17 ★ Booking.com：按城市和日期找有空房的酒店](#s3-17)
    - [主流程：找候选 → 逐晚检查 → 排序；下单再查一次](#s3-17-flow)
    - [深挖](#s3-17-deep)
- [4. 把我做过的系统当设计题来讲](#s4)
- [5. 资源](#s5)
  - [附：练习方法](#h5)
- [6. 中英术语表（面试用英文说）](#s6)

---

## 0. 时间紧时的最短路径（算法和 AI 学习优先时用） <a id="s0"></a> [↑ 目录](#toc)

SD 每周只给 **1 个 2–2.5h 时间块**（对应 00 的周六上午），其余时间留给算法和 AI。原则：**少读、多讲、靠 mock 暴露缺口（gaps）再补**。

| 做 | 不做 |
|---|---|
| 精读 §1.1、§1.2、§1.4、§1.6–1.9（≈ 60 分钟，一次） | 不从头读 §2——只在 mock 中卡住时查对应积木（building block） |
| 只练 **6 + 2 题**：Rate limiter · Notification · Payment & Ledger · Workflow / Job scheduler · News feed · “你做过的系统”（KYC）＋ AI：RAG with permissions · 你的合规（compliance） agent | 不刷 44 题；其余题在 Phase 3 按目标公司真题再补 |
| 每题一个循环：**45′ 口述 mock → 15′ 用 §1.9 打分表自评、对照 §1.4 清单复盘（retro） → 在 08 勾选** | 不整本读 DDIA / Alex Xu；mock 暴露缺口后只读对应章节 |
| Mock 找 Claude：直接说 *“mock SD：<题名>，Staff 级，按 05 §1 评分”* | 不再看新课程——Educative SA 课（2026-10-26）和 Grokking *Modern System Design Interview*（2026-10-26 先挑读约 22 节，2026-12-10/11 读完全部 219 节）已消化，要点并入 §1、§2（含新积木 §2.19–2.24）、§3（含新题 30–42）；面试前只看 [05a 速记卡](05a-sa-course-cheatsheet.md) |

**每题必须做到的 5 件事**（复盘时逐条打勾）：先写需求（requirements）与假设（assumption）便签（§1.7）→ 先画信任边界（trust boundary）和故障域（failure domain）（§1.6）→ 说出“难点”，深挖（deep dive） 2 处 → 讲一个部分失败（partial failure）场景和恢复 → 用“取舍（trade-off） + 风险 + 检查”收尾。

---

## 目录 <a id="h1"></a> [↑ 目录](#toc)

0. [时间紧时的最短路径](#s0)
1. [Staff 级 SD 考什么 & 时间分配框架](#s1)
2. [核心积木速查](#s2)
3. [题库（44 题，15 题完整拆解：§3.1–3.8、§3.11–3.17）](#s3)
4. [把我做过的系统当设计题来讲](#s4)
5. [资源](#s5)
6. [中英术语表](#s6)

---

## 1. Staff 级 SD 考什么 <a id="s1"></a> [↑ 目录](#toc)

### 1.1 Senior vs Staff：同一道题，评分点不同 <a id="s1-1"></a> [↑ 目录](#toc)

> 怎么防止被降级（故障、回滚、数据修复怎么讲）：[Staff Level System Design 要求](staff%20level%20system%20design要求.md)。

| 维度 | Senior（L5/E5）能过 | Staff（L6+/E6+）要额外展示 |
|---|---|---|
| **Scoping** | 列出功能需求、非功能需求（non-functional requirements） | **主动砍范围（cut scope）并说明为什么**；指出哪个需求决定架构（“这题的难点其实是 X”） |
| **驱动对话** | 跟着面试官提示走 | **自己掌控节奏**：先给全貌，再说“我建议深入 A 和 B，因为风险最大”，让面试官选 |
| **Tradeoff** | 知道 SQL vs NoSQL 各有优缺点 | **把 tradeoff 绑到需求上**并给出决定：“因为我们要的是 per-user 强一致（strong consistency）、跨用户无需事务（transaction），所以选按 userId 分片（sharding）的关系库（relational database）” |
| **失败模式** | 提到 retry、replica | **逐边界**讲部分失败（partial failure）：DB 写成功但事件没发、重复投递（redelivery）、乱序（out-of-order）、下游（downstream）半成功（partial success）；以及**如何发现**（监控）和**如何恢复**（重放（replay）、补偿（compensation）、人工） |
| **演进（evolution）** | 给一个终态（end-state）设计 | 给 **v1 → v2 → v3**：先上线什么、什么信号触发下一步、如何无停机（zero-downtime）迁移（migration） |
| **运维与组织** | 很少涉及 | 发布（release）策略（灰度（gradual rollout / canary）、shadow、回滚（rollback））、on-call、成本、多团队 ownership、API 契约治理、合规（compliance）/隐私 |
| **深度** | 每个组件讲到“用 Kafka” | 至少一处讲到**机制层**：分区键（partition key）、幂等键（idempotency key）存在哪、背压（backpressure）如何传导、重试（retry）为什么加 jitter |

> 一句话：**Senior 证明你会搭系统；Staff 证明你能为一个组织做对的取舍（trade-off），并让系统在出错时可恢复。**
> EN: "A Senior shows they can build a system; a Staff engineer shows they can make the right trade-offs for an organization and keep the system recoverable when things go wrong."

你的优势正好在 Staff 那一列的后四行（失败模式、演进、发布、跨团队契约）。弱项通常在**经典 C 端高并发（high concurrency）题**（feed、chat、cache）的量化与存储细节——这是本章题库要补的。

**同一道题，各级别要“主动”说出什么**（课程原例：通知服务，Grokking Modern SD「Guide to prepare for a System Design interview in 2027」）：
- **Mid**：端到端（end-to-end）跑通（API → DB → 队列 → worker → provider），能说清为什么要队列；20 分钟内出 baseline。
- **Senior**：不等提示，自己提出 provider 限流（rate limiting）、“DB 写成功但入队失败”的缝隙、重复发送。
- **Staff**：依赖（dependency）、迁移（migration）、团队 ownership、SLA：**别的团队也通过它发消息**怎么隔离、**密码重置不能排在营销邮件后面**、**不停机换 provider**。
- **Principal**：多 region、DR、成本与风险：region 挂了怎么办、**每百万条消息的成本**。
- **面试官视角的拒绝理由**：mid 级最常见的是“设计从头到尾没跑通”（记录成“时间管理”）；**senior 级最常见的是“等着面试官告诉你往哪深挖”**——所以 Staff 一定要自己点名深挖点（§1.2 的 22–38′）。
- **AI 题的动词升级**：L4 “放对位置”（检索在生成之前、知道推理贵且慢）→ L5 “推理取舍”（检索 vs 更大上下文 vs 更强模型，给理由）→ L6+ “架构并顶住反驳”（评估指标、降级路径、花费上限、分阶段上线、跨团队可靠性流程）（Grokking Modern SD「How Roles and Tools Reshaped the System Design Interview」）。
- **按服务寿命分配设计投入**（Twilio 前 VP 的经验）：长期稳定的核心路径（短信、邮件投递）重投入扩展性和服务边界；预期会重写几次的部分（UI）少投入（Grokking Modern SD「6 Tips from a System Design Expert: How Twilio Builds for Scale」）。
- *"Beyond making it work, I'd want to cover who else sends through this service, how we keep password resets from queueing behind marketing email, and how we'd switch providers without downtime."*

**面试官评分表上的四项，以及每项常见的评语**（小红书「一口气看懂 System Design 面试」（Chen，2026-12-08，视频；评分表和题型图引自 Hello Interview「Interviewer Rubric」「Types of System Design Interviews」））：每家公司的评分表写法不同，但基本都打这四项。

| 评分项 | 看什么 | 扣分评语 / 加分评语（视频原例） |
|---|---|---|
| 问题拆解（Problem Navigation） | 题目很模糊时，能不能找对方向，先做最重要的那条路径 | 扣分：“时间全花在用户表上，最重要的部分一点没碰” |
| 方案设计（Solution Design） | 每一块怎么解决，最后能不能拼成一个整体 | 加分：“用多层缓存扛住了巨大的读取量” |
| 技术功底（Technical Excellence） | 懂不懂常用技术，用得对不对 | 加分：“对 Redis、Elasticsearch 和倒排索引（inverted index）都很熟” |
| 沟通协作（Communication and Collaboration） | 能不能把想法讲清楚，把追问当讨论 | 扣分：“问他有没有别的方法，他马上防备起来（defensive）” |

- **六种题型，先确认自己面的是哪一种**：产品设计（product design，如打车软件）和基础设施设计（infrastructure design，如限流器）占绝大多数；另有低层 / 面向对象设计（low-level design，如停车场的类）、前端设计（frontend design，页面和组件）、机器学习系统设计（ML system design，建模和特征）、机器学习基础设施设计（ML infrastructure design，训练和部署平台）。
- **级别期待**：entry level 一般不考；mid level 把基础讲扎实；senior 要很快过完基础，把时间留给一两个最难的点做 deep dive；staff 及以上“得专门调整，不能照着 senior 的方式准备”。视频没有展开 staff 怎么调整，本文的 [§1.4](#s1-4) 和每道 ★ 题开头的 60 分钟讲法就是这部分。
- *"I'll treat your alternative as a real option: here's what it buys us, here's what it costs, and given our requirements here's which one I'd pick."*

### 1.2 45 分钟框架（Meta/Google 常见） <a id="s1-2"></a> [↑ 目录](#toc)

| 时间 | 阶段 | 做什么 | 开口句（English） |
|---|---|---|---|
| 0–5′ | **需求 & 范围** | 功能 3–5 条；非功能（non-functional）（规模、延迟（latency）、一致性（consistency）、可用性（availability）、合规（compliance））；明确砍掉什么 | *"Before I draw anything, let me pin down scope. I'll focus on X and Y and explicitly leave Z out unless you want it."* |
| 5–8′ | **规模估算（estimation）** | DAU（daily active users）、QPS（queries per second；均值/峰值（peak））、存储、带宽；**只算会影响设计的数** | *"Let me do a quick estimate — mainly to decide whether a single primary is enough or we need to partition."* |
| 8–12′ | **API & 数据模型** | 3–5 个核心 API；核心实体与主键/分区键 | *"The partition key is the most consequential decision here, so let me call it out now."* |
| 12–22′ | **高层架构（high-level architecture）** | 画端到端（end-to-end）数据流；每个框说清职责；标出同步/异步（sync / async）边界 | *"Here's the happy path end to end. The synchronous part ends here; everything after this is async."* |
| 22–38′ | **深挖 2 处** | 选风险最大的 2 个点：热点、一致性（consistency）、失败恢复、扩展 | *"I'd like to go deep on two things: how we stay correct under duplicate delivery, and how we handle the hot-key case. Does that match what you want to see?"* |
| 38–43′ | **失败、运维、演进** | 部分失败表、监控（monitoring）指标（metrics）、发布与回滚（rollback）、v2 演进 | *"Let me walk through what breaks first as we grow 10x, and how we'd know."* |
| 43–45′ | **总结** | 复述关键决策和代价 | *"To summarize the key tradeoffs: we chose A over B because..., accepting the cost of..."* |

**执行细节**（Grokking Modern SD「Guide to prepare…2027」「Introduction to Modern System Design」「System Design Interview PDF」；小红书「System Design临时抱佛脚攻略」）：
- 45 分钟轮实际设计时间只有 **35–40 分钟**；最后留 **5–10 分钟**给取舍讨论和面试官追问。
- **两轮迭代**：第一轮约 80% 时间做出能跑通的 baseline，第二轮找瓶颈、改进。*"I'll spend most of the time on a solid baseline, then do a second pass to find bottlenecks and refine."*
- baseline 要**走一个真实请求**：数据存在哪、调用方什么时候拿到响应、响应之后还发生什么。没说“存在哪”就说“accepted”是课程点名的常见缺口。
- API：实体用名词（User、Notification、DeliveryAttempt），2–3 个端点，默认 REST，流式场景再换；**用户身份从 auth token 取，不放在请求体字段里**。
- **落后时砍什么**：先砍估算和 nice-to-have；**一个完整的简单设计胜过一个做了一半的复杂设计**。
- **另一种时间分配**（小红书「一口气看懂系统设计答题流程：45min6步走完」（Chen，2026-12-09，视频，引用 Hello Interview Delivery Framework））：需求 5′ → 核心实体 2′ → API 5′ → 数据流 5′（只有数据处理类题才需要，如爬虫，可跳过）→ 高层设计 10–15′ → 深挖 10′。功能需求只挑**最重要的 3 条**；非功能 3–5 条且**带数字**（“搜索 500 ms 内返回”）；估算不放开头，到某个数会改变设计时再算。高层设计**按 API 一个一个搭**（发帖 → 关注 → 看 feed），数据模型只写和设计相关的字段。Meta 级面试最常见的挂法是到最后没有一个能跑通的系统，反馈写的是“时间管理”。
- **技术名词用通用名**（message queue、KV store），除非你能顶住对这个产品的追问——说出 Kafka 就会被问 Kafka（§2.18）。

### 1.3 60 分钟框架（Amazon/Stripe/部分 Staff loop） <a id="s1-3"></a> [↑ 目录](#toc)

在 45′ 框架基础上：需求 7′、估算 5′、API/模型 8′、高层 12′、**深挖 18′（3 处）**、失败/运维/演进 7′、总结 3′。多出的时间**花在深挖和演进**，不要花在画更多框。

每道 ★ 题（§3.1–3.8、§3.11–3.17）开头都有一张按这个时间排好的 **60 分钟讲法**：只讲 2 个预先选好的深挖点，每个按“风险 → 决定 → 放弃的方案 → 代价 → 谁承担 → 什么信号出现要改”讲；再加一句“故意不做什么”、损失边界和 3 个指标。题目里其余内容等被追问时再用。

### 1.4 Staff 级加分动作清单（每场至少做 3 个） <a id="s1-4"></a> [↑ 目录](#toc)

> 用途：**面试中**边讲边勾。为什么这些算 Staff 信号见 [§1.1](#s1-1) 的 Staff 列，不再重复；mock 结束后的自评用 [§1.9 打分表](#s1-9)。每条后面的【】标出它对应打分表的哪一维。

- [ ] 说出**“这道题真正的难点”**，并据此排序深挖。【需求】
- [ ] 至少一处给出**被否决的方案（rejected alternative）**和否决理由（句式见 §1.8 套路 1）。【取舍】
- [ ] 主动画**状态机（state machine）**（订单/支付/验证/任务），而不是只画服务框。【数据与 API】
- [ ] 讲一个**部分失败场景**（写库成功、发消息失败）及恢复方式（outbox / reconciliation）。【失败】
- [ ] 讲**发布**：feature flag、灰度（gradual rollout / canary）百分比、shadow、回滚（rollback）条件。【安全 / 运维 / 成本】
- [ ] 讲**可观测性（observability）**：哪 3 个指标告警（alerting），SLO 是什么。【安全 / 运维 / 成本】
- [ ] 讲**演进**：v1 用最简单的方案，什么信号触发 v2。【规模】
- [ ] 讲**组织边界（organizational boundary）**：哪个团队拥有哪个数据，契约（contract）如何版本化（versioning）。【安全 / 运维 / 成本】
- [ ] 讲**成本**（外部 vendor 按次收费、存储冷热分层）。【安全 / 运维 / 成本】
- [ ] 第一张图先画**信任边界（trust boundary）和故障域（failure domain）**，再放具体技术（§1.6 习惯 1）。【能跑通的设计】
- [ ] 收尾给出**取舍（trade-off）的代价 + 会推翻设计的风险 + 能产生证据（evidence）的检查**（§1.6 习惯 3）。【沟通与时间】
- [ ] 容量（capacity）估算从**实测单机容量**出发，并说清冗余（redundancy）防的是“丢一台”还是“丢一个 AZ”；顺带点出**配额（quota）**会挡住扩容（scale-out）（§2.24）。【规模】
- [ ] 被改需求 / 被反驳时，先说**哪条假设（assumption）变了**，只改图的一处，再给两方案对比（§1.8）。【取舍】

### 1.5 常见扣分 → 替代做法 <a id="s1-5"></a> [↑ 目录](#toc)

> 来源：原有 6 条 + Grokking Modern SD「System Design Interview Trap: Why Engineers Fail and Succeed」「Guide to prepare…2027」。

| 扣分 | 替代做法 |
|---|---|
| 一上来就画 Kafka + Redis + Cassandra，说不清为什么 | 先画按职责命名的框和边界，某个需求要求时再贴技术并说出是哪个需求（[§1.6 习惯 1](#h2)） |
| “exactly-once” 一笔带过 | 说清**幂等（idempotent）在哪一层、副作用（side effect）如何去重（dedupe）**（§2.5） |
| 不给结论：“都可以，看情况” | Staff 要说 *"Given these requirements, I'd pick X."*（完整的两分钟决策句见 §1.8 套路 1） |
| 被问“负载翻倍了”就答“加机器 / 分库”，而瓶颈其实在计算或依赖 | 当成一次线上事故来诊断：*"Did user count go up, or per-user traffic? Are DB latencies rising? Is the cache hit ratio dropping?"* |
| 画了 “NoSQL” 框却说不出主键和访问模式 | 每个核心 API 能写出**具体的请求、响应和主键 / 排序键**，以及分页、版本、幂等键（idempotency key）。写不出来，图就是猜的 |
| 组件当黑盒：加了组件不说**它带来什么新风险、在压力下怎么监控** | 说出压力怎么传导。例：流量突增、缓存命中率（hit ratio）下降 → 压力沿 cache → DB → 队列传导；激进重试（retry）和配错的健康检查（health check）会放大它，**健康检查甚至能把一个刚恢复的服务重新打挂**（§2.19） |
| “It scales” / “行业标准”当理由；把架构当“标准答案”背 | 把每个组件当假设，说三件事：解决什么（满足哪个当前约束）、让什么变难、什么变化会让你换掉它（breaking point）。*"This cache improves read latency, but it adds a stampede risk when hot keys expire; I'd mitigate with request coalescing and jittered TTLs."* |
| 说自己的设计“完美” | 主动点出弱点：*"This won't survive 10x, which we don't expect this year; I'd add monitoring on it and plan the upgrade."*（收尾三件套见 §1.6 习惯 3） |

已由其他小节覆盖、这里只留指针：
- 被问“如果 X 挂了 / 变慢”只答“加 replica”，或一口气报出 retry + 队列 + DLQ + 熔断（circuit breaker）却不说牺牲什么、新组件带来什么新故障模式（failure mode）→ [§1.8 套路 5](#s1-8)。
- 被挑战时死守第一版（沉没成本（sunk cost））→ §1.8 套路 4（明说哪条假设被推翻，必要时擦掉一个组件）；打分表“取舍”一维。
- 估算算了一堆数但没有用来做任何决定 → §1.9 画完图自查第 4 问、§2.14“估算够做决定就停”。
- 15 分钟列功能，最后没跑通端到端 → §1.9 打分表“需求”“能跑通的设计”（功能只留 3 条）、§1.2“落后时砍什么”。

### 1.6 三个让推理“看得见”的习惯（边界 → 决策式审查 → 收尾） <a id="s1-6"></a> [↑ 目录](#toc)

> 来源：Educative *Solutions Architect Interview Prep* 课程通讯（2026-10，Naeem ul Haq），按 Staff 后端 SD 改写。原文面向 SA 设计轮，但核心判断通用：**面试官打分的是每个框和箭头背后的理由，服务名写对不加分。**
> 和本章关系：习惯 1 是 §1.5 第一条扣分（red flag）项的正面做法；习惯 2 是“review this design”类追问（follow-up question）的标准答法；习惯 3 升级 §1.2 最后 2 分钟的总结。

#### 习惯 1：先画边界，再放服务 <a id="h2"></a> [↑ 目录](#toc)

第一张图只用**按职责命名的框**（"API tier"、"decision service"、"ledger store"），然后画两种线：

| 线 | 含义 | 它回答面试官的哪个问题 | 典型位置 |
|---|---|---|---|
| **Trust boundary**（信任边界） | 暴露面（exposure / attack surface）、身份或数据敏感度发生变化的地方 | 哪里要认证（authentication）/鉴权（authorization）、校验输入、加密（encryption）、脱敏（redaction）？ | 公网 ↔ edge/gateway；应用层 ↔ 数据层；我方 ↔ 第三方 vendor（出站调用 + 入站回调）；PII 区 ↔ 非 PII 区 |
| **Failure domain**（故障域） | 会因同一个故障一起挂掉的一组组件 | 什么会一起挂？挂掉一个时谁还在服务？ | AZ / DC / region；共享的 DB 主库（primary）、Kafka 集群；**同一家 vendor**；**同一次配置推送（config push）或发布**（最常被忽略的故障域） |

再标出请求路径和 sync/async 分界（§1.2 的 12–22′ 已要求）。**具体技术（Kafka、Redis…）等某个需求要求它时再贴上，并说出是哪个需求。** 例如：两个 AZ 都放应用容量，就能直接说出“丢一个 AZ 时谁继续扛流量”。

![先画边界再放服务：两条信任边界 + 两个 AZ 故障域 + 静态资源单独路径](img/01-baseline-boundaries.svg)

画图细则（来自课程免费课 *Draw a Baseline Diagram…*）：
- **信任边界（trust boundary） ≠ 授权（authorization）**。边界只说明“数据层不接受公网直连、只有应用层通向数据层”；**哪个身份能发哪个请求**是授权问题，单独讲（§2.15）。面试官追问“这条线就安全了吗”时，正确回答是“不，这条线只限定路径，授权靠身份”。
- **箭头只画请求流**，不画管理、监控、部署连线——否则图上看不出请求走哪。
- **静态资源单独走一条路**（对象存储 + CDN），不让应用层逐个转发图片。
- **只声明你验证过的韧性**：cache、DB 在 baseline 里先是“逻辑角色”，复制（replication）和 failover 机制没讲清前，不要说“高可用”。
- **不加没有需求撑腰的组件**（队列、搜索集群、第二个 region…）；要加就同时说出它挂了会怎样。
- **1 分钟从左到右口述**：客户端 → 公网边界 → ingress → 无状态（stateless）应用（两个故障域（failure domain））→ cache / DB（数据层边界后）+ 静态资源路径。口述本身会暴露假设（一个 region 够不够、session 不存本地），这正是要让面试官听到的。

- *"Before I name any technologies, let me draw two kinds of lines: where trust changes, and what can fail together. That tells us where we need authentication and validation, and which components must not share a failure domain."*

#### 习惯 2：“Do a reliability / security / cost review of this design” → 当成决策题，不背清单 <a id="h3"></a> [↑ 目录](#toc)

各家云的 Well-Architected 框架 pillar 划分不同，背 pillar 名不加分。被问到时可以一句话点破差异，然后切换到共通关注点：

| 云 | 结构 | 要点 |
|---|---|---|
| AWS | 6 pillar | Operational Excellence、Security、Reliability、Performance Efficiency、Cost Optimization、Sustainability |
| Google Cloud | 6 类 | 与 AWS 大体对应，但把 **security, privacy and compliance** 合成一项，性能叫 performance optimization |
| Azure | 5 个核心 pillar | Reliability、Security、Cost Optimization、Operational Excellence、Performance Efficiency；**sustainability 是核心之外的单独指南** |

> 来源：课程免费课 *Use Well-Architected as a Decision Conversation*（2026-10）。各家框架会更新，面试前以官方文档为准。

按**共通关注点**讲：security、reliability、performance、cost（可加 operability）。每个关注点固定四步：

**Requirement（需求）→ Risk（当前设计哪里会不满足）→ Smallest change（最小改动）→ Evidence（什么证据证明改对了）**

“最小改动”是 Staff 信号——不借审查之名重新设计；“证据”把话题接到 §2.13 可观测性（observability）和 §2.12 灰度（gradual rollout / canary）。

| 关注点 | Requirement | Risk | Smallest change | Evidence |
|---|---|---|---|---|
| Performance | 一次性 500K 验证要在可控时间内消化 | 加 pod 只会制造更多 vendor throttle（§2.14） | 队列削峰（load leveling） + per-vendor 令牌桶（token bucket） | 压测（load test）下 throttle 率、backlog age、清空时间 |
| Reliability | 丢一个 DC 不中断验证流程 | 有进行中流程的状态在本地内存 | 状态外置（externalize） + 延迟重试（retry）走消息 | DC 故障演练（game day）期间的错误率与恢复时间 |
| Security | PII 不出现在日志/指标里 | 调试日志打印原始请求 | 字段级脱敏，日志只记 hash | 日志扫描规则零命中、审计（audit）抽查 |
| Cost | vendor 按次计费，重试不能重复收费 | 超时（timeout）后重试 → 同一用户被付费调用两次 | 调 vendor 前按幂等键（idempotency key）去重 | 每次验证的付费调用数 ≈ 1.0 |

> 上表是**答题模板**，不是“我们做过”的陈述；用自己的项目回答时套这四列。

- **改动要“相称”**：权限过宽 → 收窄身份权限 + 审计证据，不需要报一串安全服务名；预算紧 → 找闲置/超配容量 → 有度量的调整 → 用成本与利用率（utilization）信号验证，**同时盯性能回退**。
- **证据是证据，不是保证**：压测、延迟（latency）、错误率趋势只能支撑决定，不要说成“这样就保证不会挂”。
- **被反驳时看面试官在考什么**：考框架记忆，pillar 名就够；考架构判断，答案必须是 需求 → 风险 → 相称的改动 → 承认的代价 → 可观测的证据。

- *"For reliability, the requirement is surviving the loss of one data center. The risk in this design is in-flight state held in memory. The smallest change is moving that state out and driving retries through the queue. And I'd want evidence: a controlled failover drill where error rate and recovery time stay within the SLO."*

#### 习惯 3：每个回答以“取舍 + 风险 + 下一步检查”收尾 <a id="h4"></a> [↑ 目录](#toc)

画完图不要说“done”。收尾三件套：

1. **我选的取舍（trade-off） + 它的代价**：*"We're starting with one region and two availability zones because it keeps the design simple and survives a zone loss. The cost: users far from that region see higher latency, and a full regional outage is still an open risk."*
2. **会推翻这个设计的风险**（= v2 的触发信号，接 §1.4 “演进”）：流量超过估算峰值（peak）；cache 命中率（hit ratio）不足以压住 DB；数据分级要求更强的隔离（isolation）或保留期（retention period）控制；业务要求的 RTO/RPO 超过 baseline 能给的；业务不能接受整个 region 挂掉；某个依赖（dependency）的硬上限比假设低。
3. **能产生证据的检查**：
   - **先确认压测输入**：峰值请求数、读写比、payload 大小、可接受延迟——输入错了，压测结果没有意义；
   - 和业务、安全方**确认数据分级**；
   - 受控地干掉一个 AZ/DC 的应用容量，验证请求仍能继续；注入 vendor 超时（timeout）；shadow 流量；对账（reconciliation）报告。

- *"So the main trade-off is X over Y, and we pay for it with Z. Two things would change this design: A and B. Before trusting it in production I'd run a load test at three times the estimated peak and a controlled zone failure."*
- 这一收尾告诉面试官**你知道设计会在哪里坏**——这本身就是 Staff 评分点（evaluation criteria）。

### 1.7 需求发现清单（0–5′ 用；7 项，问完写一张“需求与假设”便签） <a id="s1-7"></a> [↑ 目录](#toc)

来源：课程 *Drive Discovery with a Requirements Checklist and Assumptions*（2026-10-26 登录后读完全文，下表与便签已按全文校对）。核心观点：**过早报出 cache / DB / LB，就把设计锁进了没验证过的假设里**——同样是 browse → cart → checkout，单 region 还是多 region、目录能不能短暂过期、峰值时 checkout 是否必须正确，架构完全不同。

| # | 问什么 | 它决定什么 | 一句 English |
|---|---|---|---|
| 1 | **用户与客户端类型**：C 端浏览器/App、内部运营、合作方 API | 认证方式、流量形态、要支持的接口 | *"Who are the callers — end users, internal operators, or partner systems?"* |
| 2 | **地域 / region** | 网络路径、数据驻留、能接受的恢复方案 | *"Is this one market or several? Any data-residency rules?"* |
| 3 | **峰值 vs 均值** | 是否要削峰（load leveling）、自动扩容（autoscaling）、预热（pre-warming） | *"What's the peak-to-average ratio, and is the peak predictable, like a sale?"* |
| 4 | **延迟** | 同步/异步分界、缓存（cache）、就近部署（deploy close to users） | *"What latency does the user actually notice, and on which path?"* |
| 5 | **数据敏感度** | 信任边界（trust boundary）、加密、脱敏、保留期 | *"Which data is sensitive — PII, payment data — and who's allowed to see it?"* |
| 6 | **可用性（availability）**（含 RTO/RPO） | 故障域（failure domain）数量、复制方式、DR 层级 | *"If we lose a zone or a region, how long can we be down and how much data can we lose?"* |
| 7 | **预算** | 托管 vs 自建、冷热分层（hot/cold tiering）、vendor 调用成本 | *"Is there a cost ceiling I should design under?"* |

**问完立刻写一张便签**（白板（whiteboard）角落 / 共享文档顶部），后面每个决定都指回它：

```
Confirmed:  web + mobile shoppers; one market; checkout must be correct at peak
Assumed:    peak ≈ 10× average (flash sale); catalog may be stale ≤ 1 min; PII + payment refs
Priorities: 1) checkout correctness  2) availability during peak  3) cost
Out of scope: recommendations, search ranking, seller tools
```

- *"I'll write these down as assumptions; if any of them is wrong, tell me and I'll show you which part of the design changes."*——**主动把假设变成可以被推翻的东西**，是 Staff 的 scoping 信号（§1.1）。

全文补充的三点：
- **需求要排优先级（prioritize）**（P1 / P2 / P3），个性化、营销通知、分析报表这类“有价值但不是第一版必须”的需求**停车**。拿不准就请面试官排序：*"If I had to rank these, I'd put checkout correctness first and personalization out of scope — does that match your priorities?"*
- **用一句话收束需求**（可直接套）：*"We're designing X for Y users. The priorities are A and B. I'm assuming C and D, and I still need E."*
- **只要“能改变下一个决定”的那条证据**：峰值并发数据验证流量假设；数据分级验证敏感边界；SLO 把“高可用”变成可观测目标。没改变决定的问题不问。

#### 把数字变成设计：9 个指标 × 3 档 <a id="s1-7-tiers"></a>

> 来源：小红书「系统设计的9个指标，每个分三档」（载哥硅谷笔记，2026-12-08，视频，https://xhslink.com/o/1V4UYKynfnJ ）。表里的档位和做法来自视频；表后标“补充”的是我加的。上面 7 项解决“问什么”，这张表解决“拿到数字以后选什么”。

**三步用法**：① **问出数字**（QPS、P99、可用性；没给就自己假设并说出来）→ ② **落到档位** → ③ **说出取舍**：因为是这一档，所以用 A，不用 B。
- *"You said fifty milliseconds at P99, so I can afford one durable write in the request path. That's why the fan-out goes through a queue instead of running inline."*

| 指标 | 小 | 中 | 大 |
|---|---|---|---|
| 同步接口延迟（P99 latency） | ≤ 10 ms → 只读内存 | 10–200 ms → 一次持久写（durable write） | ≥ 1 s → 异步返回 |
| 异步端到端延迟（end-to-end latency） | 几秒内 → 实时流（streaming） | 几分钟 → 微批（micro-batch） | 几小时到一天 → 离线批处理（batch） |
| 写吞吐（write throughput） | < 1K/s → 单主（single leader） | 1K–100K/s → 水平扩展（horizontal scaling） | > 100K/s → 分片（sharding） |
| 读吞吐（read throughput） | < 1K/s → 直接读库 | 1K–100K/s → 缓存 + 副本（replica） | > 100K/s → 多层缓存 |
| 可用性（availability） | 99.9%，每月约 43 min → 单可用区（AZ） | 99.95–99.99%，22–4 min → 多 AZ 自动切换（failover） | 99.999%，约 26 s → 多 region 双活（active-active） |
| 持久性（durability，RPO） | 可丢几秒 → 异步复制 | RPO = 0，单 region → 多 AZ 同步写 | region 级灾难也要 0 → 跨 region 复制 |
| 一致性（consistency） | 可以晚一点 → 最终一致（eventual） | 读己之写（read-your-writes）、单 key 强一致 → 按 key 强一致 | 跨 key 全局强一致 → 分布式事务（distributed transaction） |
| 存储与保留期（retention） | GB → 单机 | TB → 分区（partitioning）+ 冷热分层（tiering） | PB → 对象存储（object storage）为主 |
| 并发与扇出（fan-out） | < 1K → 线程池（thread pool） | 1K–100K → 异步 + 隔离（isolation） | 100K–1M → 分层扇出 |

**视频的例子**：题目要求“写入 P99 50 ms，可用性 99.99%”。
- 延迟在中档 → 同步路径只写一次库，不在请求里同步扇出。
- 可用性在中档 → 部署三个 AZ、自动切换，不留需要人半夜操作的恢复步骤（4 个 9 的每月预算见 [§2.24](#s2-24)）。
- **只有最难的那个指标决定架构**：其余指标选够用的最简单一档，时间花在最难的那个上。

**补充：这张表哪里会被追问**
- **档位是起点，不是规则**：走索引、数据在内存里的单行读，数据库也常能在 10 ms 内返回；单主能扛多少写取决于行大小、索引和硬件（[§2.14](#s2-14) 写的是千到万级 TPS）。先说假设，再说用压测确认。
- **写吞吐的中档和大档会重叠**：无状态服务加机器就能水平扩展，但数据库的写要水平扩展，本身就是分片。单主写满时，先批量写、用队列削峰，再分片。
- **“跨 region 复制”不自动等于 RPO = 0**：异步复制会丢掉还没传完的那一段；真要 0 必须跨 region **同步**提交，每次写多付一次跨 region 往返。*"Zero RPO across regions means synchronous commit, so every write pays a cross-region round trip. I'd confirm the business really needs that."*
- **200 ms–1 s 视频没有归档**：可以同步做，但要给每一跳设超时；尾延迟压不住就改成异步返回。
- **一个系统可以同时落在不同档**：按路径分别定，例如 checkout 要按 key 强一致，浏览量计数最终一致就够。

### 1.8 被追问、被反驳、被改需求：五个固定套路 <a id="s1-8"></a> [↑ 目录](#toc)

> 来源：Educative *Solutions Architect Interview Prep* 付费章节（2026-10-26 读完）中的 *Critique the Storefront Design*、*Choose an Execution Model*、*Objection Handling*、*Run a Full Mock … With a Requirement Change*。原文面向 SA 的客户对话，这里只保留 Staff SWE 设计轮也会遇到的部分。

**套路 1：选型 / “为什么用 X” → 两分钟决策句（5 段）**

需求 → 决定 → **被否决的每个方案各一句理由** → 最不确定的假设 + 要什么证据 → 什么变化会推翻这个选择。
- *"We need container compatibility and separately scalable web and worker processes, and a small on-call team. So I'd run it on a managed container platform. I ruled out functions because we may hold long-lived connections, a PaaS because worker control is too constrained, and VMs because host patching exceeds the team. The shakiest assumption is connection behavior — I'd want traces of request duration and concurrent connections. If we do need long-lived bidirectional sessions, that changes the choice."*
- 补一句常被追问的：**托管服务减少的是运维量，不是责任**（*"Managed services reduce toil, not accountability."*）——身份权限、数据保护、配置正确性（correctness）、监控告警（monitoring and alerting）永远是自己的。“为什么不全用托管”要答成**需求问题**：自定义 runtime、可移植性、数据驻留（data residency）、出网（egress）成本/延迟、可观测性（observability）不够。

**套路 2：被质疑优先级（“为什么先做这个，不先加缓存？”）**

1. 把**一个**下一步绑到最重要的需求上（例如 checkout 不能停 → 先消除未测试过的单点（single point of failure）故障域（failure domain））。
2. 点名一个替代方案，按**它的真实代价**否决：加缓存改善浏览延迟，但不降低 checkout 依赖的故障风险；“到处加冗余（redundancy）”贵且复杂，还没先解决最关键的那个边界。
3. 反问**哪条假设会改变排序**：哪条用户路径最重要？已约定的可用性/延迟/恢复目标是什么？哪些组件已经有测试过的冗余和回滚（rollback）？
- *"I'd still do this first because it protects the revenue path. Caching helps browse latency but doesn't touch checkout's failure risk. What would change my ranking is if checkout already has a tested failover — then latency becomes the top risk."*

**套路 3：被反对（“太贵了” / “会被锁定” / “为什么不多云” / “安全合规会卡住”）**

固定循环：**把反对改写成可验证的担忧 → 问一个问题找真实动因 → 说清近期 vs 长期的取舍（trade-off） → 选择缩范围 / 缓解 / 小实验 → 收尾给“谁、何时、交付什么”**。

| 反对 | 找动因的那一个问题 |
|---|---|
| 太贵 | *"Is the concern upfront spend this quarter, or the total cost over three years?"*（前者 → 缩小第一期范围；后者 → 做敏感性分析） |
| 锁定 | *"Which dependency would be most costly to change later — runtime, data format, skills, contract, or a managed feature?"*（缓解：定义可移植边界——schema 文档、导出流程、IaC、接口隔离 provider 特有行为） |
| 多云 | *"What failure, commercial or regulatory risk must multi-cloud reduce?"*（小实验：只验证那个需求，比如把可移植数据恢复到第二个环境，而不是所有组件双份） |
| 合规会卡 | *"Which specific obligation or evidence requirement would block phase one?"*（做一次有范围的差距评估，不承诺“我们合规”） |

- 收尾句：*"The main concern is ⟨X⟩. I recommend ⟨re-scope / mitigation / experiment⟩, accepting ⟨near-term cost⟩ to reduce ⟨long-term risk⟩. Before committing we need ⟨evidence⟩, and ⟨owner⟩ can have it by ⟨date⟩."*
- 这套也适用于**跨团队（cross-team）设计评审（design review）**和 behavioral 的 “disagreement” 题（07 G1/G3）。目标不是驳倒对方，是让分歧（disagreement）变成证据能回答的问题。

**套路 4：面试中途改需求（例如 “EU 客户的数据不能出 EU”）**

![改需求：上传前按归属路由到隔离的区域栈](img/09-residency-regional-stacks.svg)

1. **说出便签上哪条假设变了**（§1.7），不要“顺手加个复制”。
2. **只改拓扑的一处**：驻留 → 上传前就按客户归属路由；每个客户记录带上它的数据区域；部署**隔离的 EU 区域栈**（自己的 ingress、对象存储、队列、worker、DB、密钥（secrets）、监控权限、恢复计划）；全局只留最少的运维元数据（metadata），并核实其中没有文档内容或派生敏感字段。
3. **两方案对比**：区域隔离（爆炸半径（blast radius）小、满足驻留，代价是发布/观测复杂度翻倍）vs 多区域 active-active（可用性更好，但更难保证数据不越界）。没有更严格的 RTO 要求时选隔离。
4. **更新收尾**：新的取舍、新风险（意外跨境数据流动）、新检查（**测试路由会拒绝错误的驻留分配**、区域恢复演练）。
- *"That changes my assumption about a single data boundary. Instead of replicating, I'd route each customer to its home region before upload and stand up an isolated EU stack. It costs us a second deployment to operate; it buys us residency and a smaller blast radius."*

**套路 5：被追问“如果 X 变慢 / 挂了怎么办” → 先锁定损失边界（loss boundary），不往上堆组件**

> 来源：小红书「SDE面 L5 被定成 L4，输在讲不出取舍」（作者自称面试官，6 页图文，2026-11-04 读）。原帖是情绪化的观点文，这里只留可操作的部分，并补上它没讲清的几处（见下方“原帖要补的地方”）。

![同一个追问的两种答法：堆组件 vs 锁定损失边界](img/24-loss-boundary-vs-patching.svg)

面试官随口一句 *"What if the Payment Service latency spikes?"*，常见的扣分答法是一口气报出重试（retry） + 指数退避（exponential backoff） + 异步重试队列（async retry queue） + 死信队列（DLQ） + 熔断（circuit breaker） + 降级兜底（fallback）。每个组件都“对”，但**没有一个决定**：没说要牺牲什么，也没说新组件带来的新故障模式（failure mode）。在评分表（rubric）上这就是“会用工具、不会做取舍”的证据。

每加一个组件都有代价，答的时候要说出来：
- **重试**：下游（downstream）数据库因锁竞争（lock contention）变慢时，每次失败再重试 2 次，最坏情况下打到下游的尝试次数变成 **3 倍**；每层都这样就**逐层相乘**（3 层 → 27 倍，见 [§2.10](#s2-10)）。没有重试预算（retry budget）、限流（rate limiting）和抖动（jitter），就会形成重试风暴（retry storm），把小事故变成级联故障（cascading failure）。
- **异步重试队列**：原本同步完成的操作变成异步，如果写入确认和查询语义没处理好，就打破读己之写（read-your-writes）：用户刚付完款却看到“未支付”。前端状态机要跟着改，客服还会多收一批“状态不对”的工单。
- **熔断 + 兜底**：又多一套状态，值班（on-call）排查时要多看一层。

**答法：先分清“请求有没有发出去”，再决定接受什么损失（4 步）**
1. **划边界**：请求**还没提交**给支付方 vs **已经提交但超时**，两类的处理完全不同。
2. **没提交的 → 快速失败（fail fast）**，让用户稍后再试。给出量级并标明是假设：*"Say this is about 0.5% of requests during an incident."* 再对照 SLO / 错误预算（error budget）：在预算内就**故意不加**异步队列，换来更低的代码复杂度和值班成本。
3. **已提交但超时的 → 结果未知（unknown outcome）**：通过状态查询（status query）、回调（callback）或对账（reconciliation）确认结果；要重试只能用**同一个幂等键（idempotency key）**，否则就是重复扣款（double charge）。这条不能“接受损失”，因为钱可能已经扣了。
4. **说出复查信号**：什么数据会让你改主意，到那时加的第一个控制是什么（通常是重试预算，而不是队列）。

**同一道题的延伸追问**（小红书「面 L5 被定成 L4？看这道支付题」（进击的so拼，2026-11-19，视频），作者说是照上面那篇帖子模拟的对话）
- **已提交但超时的订单，用户看到的是“支付确认中”**，不是失败页；后台按**原支付单号**查状态，等回调或对账。这时不能让用户重新付一次（那是新支付、新扣款）。
- 被追问“你愿意挡掉多少用户”：过载时挡的是**新进来的**请求，给已经发出去的支付留出恢复的余量；在入口限流（admission control），而不是每一层各自重试。挡多少取决于下游能持续承受的并发，和挡掉的用户影响之间怎么平衡。
- **上线后怎么证明这个决定对**：限流开关打开不等于事故结束。三个数一起看：入口挡掉的请求数、下游延迟、**最老一笔“确认中”订单已经等了多久**。前两个说明服务恢复没有；第三个说明用户是否还不知道自己被扣了钱，它不降下来事故就没结束。
- 收尾句式：画完图问自己“这样上线，**谁先承担代价**？”——说出是哪类用户、什么代价、用什么数据验证。
> EN: *"I'd rather shed some new checkouts at the edge than let retries bury the payments already in flight. I'll know it worked when entry rejections, downstream latency, and the age of the oldest pending payment all come back down."*

> EN: *"I'd split this by whether the request reached the provider. If it hasn't, I fail fast and let the user retry — say that's about half a percent of requests during an incident, which stays inside our error budget. I'm deliberately not adding an async retry queue for that: it would cost us a second state machine and break read-your-writes for a small gain. If the request did reach the provider and timed out, the outcome is unknown, so I confirm it through a status query or reconciliation and only retry with the same idempotency key. If the failure rate starts eating the error budget, the first thing I'd add is a retry budget, not a queue."*

**取舍的本质是选哪个代价**：用户体验受损（UX loss）、基础设施账单变大（infra cost）、团队背上运维负担（operational burden），三个里挑一个最便宜的，并说清为什么。“Kafka 和 RabbitMQ 谁吞吐（throughput）高”、背 CP / AP 这类脱离业务约束的对比不算取舍。
> EN: *"Every option here costs something — user experience, infra spend, or operational burden. I'm choosing to pay in ⟨X⟩ because ⟨requirement⟩, and here's the signal that would make me switch."*

**原帖要补的地方（照原帖说可能被追问倒）**

| 原帖说法 | 问题 | 面试里改成 |
|---|---|---|
| “下游过载时直接 fail 掉尚未提交的请求” | 判断“过载”本身就要一个信号：超时、并发上限（concurrency limit）或熔断。这其实也加了控制，只是只加了一个 | 说清用哪个信号判断过载，并承认这是**唯一**加的控制 |
| “这类请求占 0.5%” | 数字是作者假设的。如果失败的恰好是高价值订单，损失可能远大于复杂度成本 | 明说是假设，并说出**什么数据会推翻它**（失败率、订单金额分布、对 SLO 的消耗） |
| 只举了“加”和“不加”两个极端 | 中间有便宜的选项：一层重试 + 重试预算（如重试量不超过正常流量的 10%）+ 抖动 | 答法 B 不是“永远不重试”，而是**只加数据支持的那一个控制，并说出没加什么** |
| 结尾提到 “Reverse Decision Tree” 和“四步叙事结构” | 原帖没给内容（作者说之后再写），不能当成已知框架引用 | 用本节的 4 步；挖项目里的取舍用 [§4.3](#s4)（约束 → 选择 → 替代方案 → 代价） |
| 首屏唯一一条评论：“L5 不需要这种级别的取舍” | 对 L5 也许成立，但你面的是 Staff，这正是加分项 | 无需理会，按 Staff 标准准备 |

<small>📖 名词解释</small>
<small>

- **损失边界（loss boundary）**：先说清“出事时最多损失什么、损失落在谁身上”，再决定加不加组件。
- **快速失败（fail fast）**：发现下游扛不住就立刻返回错误，不排队、不硬等，免得请求堆积拖垮自己。
- **错误预算（error budget）**：SLO 允许的失败量。例如 99.9% 可用，就允许 0.1% 的请求失败，预算没用完就不必为剩下的失败加复杂度。
- **重试预算（retry budget）**：给重试设总量上限，例如重试请求不能超过正常请求的 10%，超出就不再重试，防止重试风暴。
- **读己之写（read-your-writes）**：自己刚写入的数据，自己马上能读到。改成异步后容易被打破。
- **结果未知（unknown outcome）**：请求发出后超时，你不知道对方有没有执行成功，只能去查，不能当成失败。
- **运维负担（operational burden）**：系统上线后团队要持续付出的值班、排障、升级成本。
- **死信队列（DLQ, dead-letter queue）**：重试到上限仍失败的消息放进去，等人工或单独流程处理。
</small>

### 1.9 自评打分表、按模式的标准追问、画完图自查 <a id="s1-9"></a> [↑ 目录](#toc)

> 用途：**mock 结束后**自评；面试中边讲边做的动作见 [§1.4](#s1-4)（每条已标出对应本表哪一维）。

**自评打分表（rubric）**：每项 0 = 缺失或错误，1 = 被面试官提示后才补上，2 = 自己主动做到。目标：在 ≥ 2 次**没见过的题**的 mock 上每项都是 2；**一项严重缺口仍然会挂**（Grokking Modern SD「Guide to prepare…2027」）。

| 维度 | 2 分的样子 | 0–1 分的样子 |
|---|---|---|
| 需求 | 3 条清楚的功能 + 约束 | 一长串没排序的功能 |
| 能跑通的设计 | 每个核心操作端到端走通 | 少一个核心操作 |
| 数据与 API | 实体、访问模式、端点都有 | 只有表，不知道怎么查 |
| 规模 | 找到真实瓶颈并解决 | “加机器” |
| 失败 | 具体故障场景、诚实的保证 | “我们会重试” |
| 安全 / 运维 / 成本 | 访问控制、指标、一个成本决定 | 只在被问时才提 |
| 取舍 | 比较替代方案，题目变了设计跟着变 | 死守第一版 |
| 沟通与时间 | 按时完成、有深度、有总结 | 没讲完 |

**按模式练：每个模式有固定的追问（twist）**（Grokking Modern SD「Guide to prepare…2027」；小红书「System Design临时抱佛脚攻略」）。时间少时优先端到端练 URL Shortener、News Feed、Chat、Ticket Booking：先画主路径，再答追问。

| 模式 | 代表题 | 一定会被问的追问 |
|---|---|---|
| 读扩展（scaling reads） | URL Shortener、Typeahead | 短码碰撞？少数 key 吃掉大部分流量（热链接）？ |
| 写扩展（scaling writes） | Metrics、分片计数器 | 某个客户突然发 10 倍？ |
| 扇出（fan-out） | News Feed、Twitter | 一个账号有几百万粉丝？分页怎么做？ |
| 实时更新 | Chat、Google Docs、Uber | 同一用户 3 台设备？断线重连怎么补消息、怎么去重？ |
| 争用与正确性 | Payment、Ticket Booking、Calendar | 两个人同时抢最后一张票 / 最后一个时段？ |
| 异步长任务 | YouTube 转码、Web Crawler、Notification | worker 做到一半挂了？**消费者处理成功但 ack 前崩溃？** |
| 限流 | Rate Limiter | 很多 API 服务器怎么共享同一个额度？ |
| 地理位置搜索 | Yelp、Uber | 球场散场，几千人同时叫车？ |
| AI / LLM | 客服机器人、代码助手 | 模型 provider 挂了？源文档权限被撤销？ |

**画完图自查 5 问**（小红书「System Design临时抱佛脚攻略」）——五个都能答，这道题才算练过：
1. 每个关键箭头是**请求、响应还是事件**？
2. 每个异步任务都有**具名的消费者**吗？
3. 缓存在**哪一步失效**？
4. 每个估算出来的数**推动了哪个架构决定**？
5. 能沿着图走一遍**成功请求**，再走一遍**超时 / 重试**吗？

**卡住时可以说的句子**（Grokking Modern SD「Guide to prepare…2027」；确认范围、说出假设、改需求的句子见 §1.2、§1.7、§1.8）：
- *"I haven't used that database, but here's what the design needs from it."*
- *"Let me look at what could go wrong, starting with the provider timing out."*

**题目带 AI 功能时**（Grokking Modern SD「How AI Reshaped System Design and Interviews」；积木见 [§2.23](#s2-23)，详细见 [06](https://github.com/whicter/AI-Learning-Notes/blob/main/ai_system_design/06-ai-system-design.md)）：先分清**确定性的部分**（权限、定价规则、最终副作用（side effect））和**模型生成的部分**；首字延迟（time-to-first-token）和完整响应分开做预算、流式输出；检索证据不足或推理超预算时降级为“返回带引用的搜索结果”。
- *"Access control, pricing and side effects stay deterministic; the model only drafts text from retrieved, permission-filtered context. If evidence is weak or inference blows the budget, we fall back to cited search results."*

---

## 2. 核心积木速查 <a id="s2"></a> [↑ 目录](#toc)

每块格式：**要点**（3–6 条，开口就说）→ **机制 / 细节**（按子主题分组）→ **追问（follow-up question）**（问题 + 英文答法）。§2.15 以后的专题节按各自结构组织。面试里可以顺手用自己做过的系统举一个例子，一场用 1–2 次即可，不要喧宾夺主。（带真实项目例子的完整版只存在本地：project_deep_dive 第 31 篇。）

### 2.1 Partitioning / Sharding <a id="s2-1"></a> [↑ 目录](#toc)

> 来源：Grokking Modern SD「Data Partitioning」「Ensure Scalability and Replication」「Trade-Offs in Databases」「Types of Databases」「Guide to prepare…2027」「The All-in-One System Design Master Template」「Scalable Systems 101」；小红书「System Design临时抱佛脚攻略」。

**要点**
- 选分区键（partition key） = 选“哪些操作需要在同一分片（sharding）内完成”。**相关表用同一个分区键**：Customer 和 Orders 都按 Customer_Id 分片，一个客户和他的订单落在同一分片，join 不跨机器。
- Hash 分区均匀但范围查询（range query）差；Range 分区利于范围扫描但有热点（hot spot）。
- **永远不用 hash(key) mod N 决定节点**；用固定分区数或一致性哈希（consistent hashing）+ 虚拟节点，减少扩容（scale-out）迁移（migration）量。
- 热点 key 用加盐/拆分/本地缓存（in-process cache）；热分区重新拆分。
- 二级索引（secondary index）：local（scatter-gather 读）vs global（写放大、异步）。
- **先写查询、先选库型，再选分区键**；复制解决读，分片解决写和数据量。

**分片方式与分片数**
- **垂直分片（vertical sharding）**：按表或列拆到不同机器，例如员工资料表和员工照片（大 blob）分开放，两边都保留主键 EmployeeID；通常是手工、静态的。按行拆才是水平分片（horizontal sharding）。
- **分片数估算**：单节点放 50 GB、总数据 10 TB → 10 TB / 50 GB = 200 个分片，再按增长和副本留余量。

**重平衡（rebalancing）**
- 为什么不能 mod N：N 一变，几乎所有 key 都换位置（1235 mod 5 = 0，加一台后 1235 mod 6 = 5）。三种可用的重平衡方式：

  | 方式 | 怎么做 | 代价 | 谁在用 |
  |---|---|---|---|
  | 固定分区数 | 一开始就建很多分区（如 1,000 个），每个节点分到若干个；新节点整块“偷”走一些分区 | 分区数要一开始定对：太少则每个分区太大、迁移贵；太多则管理开销大 | Elasticsearch、Riak |
  | 动态分区 | 分区超过大小阈值就分裂，太小就合并，分区数随数据量变化 | 在线读写期间分裂、迁移很复杂（延迟和一致性） | HBase、MongoDB |
  | 按节点数成比例 | 每个节点固定个数的分区；新节点把现有分区拆开，拿走一部分 | 拆分点随机，可能不均 | Cassandra（vnodes） |

- **虚拟节点（virtual node）的两个好处**：一台机器挂了，它的负载分散给很多台，而不是全压给环上顺时针的邻居；机器配置不同时，大机器分到更多虚拟节点（容量 2 倍 → 虚拟节点 2 倍）。
- *"I never place keys with hash mod N — adding one node would move almost every key. I'd use a fixed number of partitions or consistent hashing with virtual nodes, so a new node takes over whole partitions and only that slice moves."*

**请求路由与跨分片查询**
- **请求路由（request routing）三种**：任意节点接请求、不是自己的就转发 · 独立的 routing tier · 客户端持有分区表直接打到 owner（少一跳）。分区表放在 ZooKeeper 这类协调服务里，变更时通知 routing tier（HBase、SolrCloud 这样做）。**课程说 Kafka 也用 ZooKeeper 管分区，已过时**：Kafka 4.0 起改用 KRaft（见 [§2.18](#s2-18)）。
- **二级索引**：*"A local secondary index keeps writes on one shard, but every read is scatter-gather and waits for the slowest shard; a global index partitioned by term is the reverse."*
- **跨分片查询先在数据所在地过滤（push the filter down）**：课程例子（50 Mbps 链路、每次传输固定 0.1 s 延迟、每行 25 字节）——把 10 万行的表搬到另一端 0.5 s，把两张共 101 万行的表反方向搬 4.24 s，先在源端过滤到 10 行再传 ≈ 0.1 s。

**先选库型，再写查询**
- **库型**：关系库（要 ACID 和 join：支付、预订）· KV 存储（按主键查：session、购物车）· 文档库（字段各不相同的商品目录、CMS）· 图数据库（graph database；好友的好友、推荐、反欺诈）· **列式存储（columnar；Redshift、BigQuery，分析时只读需要的列）不等于宽列存储（wide-column；Cassandra、HBase，高吞吐写入的 OLTP）**。NewSQL（Spanner）= 水平扩展 + ACID + SQL。
  - *"Wide-column stores like Cassandra are for write-heavy OLTP; columnar stores like BigQuery are for analytics — they get mixed up a lot."*
- **选库前的 7 个数据问题**：现在多少数据、增长多快、谁来读（人还是服务）、读多还是写多、强一致还是能容忍延迟、持久性要求、隐私 / 监管规则。
- **把 3–4 个核心查询写出来，每个查询决定一个存储选择**：
  - 短码 → 原 URL：KV，或关系库唯一索引；短码就是查找键，碰撞在生成时处理。
  - 用户最近 20 笔订单：复合索引（composite index）`(user_id, created_at, id)`，**同一个索引同时支撑过滤、排序和 cursor 分页**。
  - 抢最后一件库存：关系库事务（transaction） + 条件更新 `WHERE stock > 0`，看影响行数（affected rows）判断抢没抢到。
  - 某会话的最新消息：按 `conversation_id` 分区、会话内序号排序；追问是**超大群会不会成热点**。
- **cursor 分页要稳定排序**：`GET /orders?cursor=…&limit=20` 返回 `next_cursor`；排序键用 `(created_at, id)`，`id` 打破同一时间戳的并列，否则翻页会漏或重。cursor 编码上一页最后一行的 `(created_at, id)`，下一页查 `WHERE (created_at, id) < (:c, :i) ORDER BY created_at DESC, id DESC LIMIT 20`。

**演进顺序与热分区**
- **演进顺序**：单机 + 单库 → 多应用实例 + LB + 读副本（read replica） → 分片 + shard manager（记录分片位置、路由查询） → API gateway、限流、异步 worker 与任务队列 → 缓存、CDN、pub/sub。每一步都由上一步撞到的瓶颈触发。*"Replication fixes reads; sharding fixes writes and data size — I add each only when the previous stage hits its limit."*
- **热分区（hot partition）的缓解**：重新分区把热分区拆冷、读多场景上 CQRS 读模型（§2.2）、跨服务改用 outbox / 异步消息代替同步多服务调用。

**追问**
- 重新分片（sharding）怎么不停机？→ *"I pre-split into many more partitions than nodes, so resharding only moves whole partitions: copy one in the background, catch up from the change log, flip its entry in the partition map, and fence the old owner."*
- 跨分片事务（transaction）怎么办？→ *"First I choose the key so the common transaction stays on one shard; for the rare cross-shard case I use a saga with an outbox rather than 2PC."*（[§2.7](#s2-7)）
- 热点用户怎么办？→ *"Split the hot key with a salt suffix and merge on read, put a short in-process cache in front, or give that tenant its own partition."*

### 2.2 Replication & Consistency <a id="s2-2"></a> [↑ 目录](#toc)

> 来源：课程补充（读副本、CQRS）；Grokking Modern SD「Spectrum of Consistency Models」「Key Concepts to Prepare for the System Design Interview」「System Design Interview Trap」「Fault Tolerance」「Data Replication」「Versioning Data and Achieving Configurability」。

**要点**
- 单主（single-leader；简单、写入瓶颈（bottleneck））/ 多主（multi-leader；冲突解决（conflict resolution））/ 无主（leaderless）quorum（R+W>N）。
- 同步（sync）vs 异步（async）复制（replication） = 延迟（latency） vs RPO；常见落点：同步到一个热备，其余异步。
- **读副本（read replica） = 读容量，不是正确性（correctness），也不是 failover 方案**；路由规则要显式写出来。
- 一致性按业务例子选：最终一致 → 因果一致 → 顺序一致 → 线性一致；线性一致性（linearizability）只在真正需要的地方用（余额、唯一性、锁）。会话级保证：读己之写（read-your-writes）、单调读（monotonic reads）。
- CAP 只讲分区时；PACELC 提醒平时也在用延迟换一致性。

**读副本路由与 CQRS**

![读副本路由规则 vs CQRS 读模型](img/06-replica-routing-cqrs.svg)

- **路由规则**：需要新鲜度（freshness）的读（下单确认页、下单后立即查库存）→ 主库（primary），或用该库有书面新鲜度契约的一致性（consistency）特性；能容忍旧数据的读（目录、历史订单）→ 副本；写后把该 session **钉在主库一段时间**是折中，不是“副本一定追上了”。诊断信号：**只有走副本的页面**报“刚下的单不见了” → 复制延迟（replication lag） / 路由；走主库的页面也没有 → 别的问题。
- **CQRS 是读模型的极端版**：只有当读侧需要**不同的规模或不同的数据形状**（不同索引、文档结构）时才值得。代价是 projector 代码、**projector 也要幂等（idempotent）**（会重放（replay））、投影延迟（projection lag）指标（metrics）+告警（alerting）、可从变更日志重建读模型、对账（reconciliation）。读侧没有写模型给不了的需求（requirements） → 副本 + 缓存（cache）就是更好的答案。*"CQRS earns its cost only when reads need a different scale or shape than the write model can serve."* 下单永远对**写模型**做最终校验，不信展示出来的价格/库存。

**一致性模型谱系，从弱到强**——面试按**业务例子**说，不背定义：

| 模型 | 保证什么 | 业务例子 |
|---|---|---|
| 最终一致（eventual consistency） | 停止写入后各副本最终收敛；之前可能读到旧值 | 点赞数；DNS 记录更新 |
| 因果一致（causal consistency） | 有因果关系的操作所有人按同一顺序看到；无关的操作顺序可以不同 | 回复永远显示在原评论之后 |
| 顺序一致（sequential consistency） | 保留每个客户端自己的操作顺序，但不保证实时可见 | 同一个好友的帖子按发布顺序出现 |
| 线性一致（linearizability） | 写入一被确认，之后任何客户端都读到它 | 改密码后旧密码立刻失效；余额 |

- 越强越要协调（共识（consensus）、同步复制（replication）、quorum），延迟越高、可用性越低。*"Comments need causal consistency so a reply never shows before its parent; a like count can be eventually consistent; a password change needs a linearizable read."*
- **ACID 的 C ≠ CAP 的 C**：ACID 的一致性 = 数据库约束成立（唯一值、外键）；CAP 的一致性 = 所有副本对外呈现同一个值。*"Don't confuse ACID consistency, constraints holding, with CAP consistency, all replicas agreeing."*
- **PACELC**：网络分区（Partition）时在可用性（A）和一致性（C）之间选；**否则（Else）平时也要在延迟（L）和一致性（C）之间选**。PA/EL：Dynamo、Cassandra；PC/EC：Spanner、HBase；MongoDB 常被归为 PA/EC（一致性可配）。*"CAP only covers partitions; PACELC reminds us that even when healthy we trade latency for consistency — Cassandra picks latency, Spanner picks consistency."*

**复制怎么实现**
- **同步 vs 异步的落点**：主库同步复制到**一个**热备，failover 不丢已确认的写；其余副本异步复制供读。*"Hot standby with synchronous replication to one replica, so failover loses no acknowledged writes; async replicas serve reads."*
- **复制日志的三种实现**：
  - **statement-based**（旧版 MySQL）：主库记下 SQL 语句，从库重新执行。`NOW()`、`RAND()` 这类非确定函数会让主从数据不一样。
  - **WAL shipping**（PostgreSQL、Oracle）：传底层字节级变更，能处理非确定性也用于崩溃恢复，但和存储引擎的内部格式绑死，主从不能跨版本 → 集群升级难。
  - **logical / row-based**（MySQL row 格式 binlog、PostgreSQL logical replication）：传行级变更，跨引擎版本兼容，也是 CDC 的数据来源（[§2.6](#s2-6)）。
  - *"I'd replicate with row-based logical logs: unlike statement replay it's deterministic, and unlike WAL shipping replicas can run a different engine version, so upgrades can roll."*
- **多主（multi-leader）冲突的三种处理**：避免冲突（同一条记录的写都路由到同一个主；用户换地区或那个主挂了就失效）· LWW（last-write-wins，按时间戳留最后一个；时钟偏差会**静默丢写**）· 自定义合并（写时或读时合并，或者交给用户选）。复制拓扑：环形、星形里一个节点挂了就会断掉传播；全互联（all-to-all）最稳。多主的典型场景是离线客户端：日历 App 每台设备都是一个“主”，联网后再同步。
- **无主（leaderless）quorum 怎么调**：N = 3 时——

  | R | W | 效果 |
  |---|---|---|
  | 2 | 2 | 默认，读写平衡 |
  | 1 | 3 | 读快写慢（写要等全部副本），读多写少用 |
  | 3 | 1 | 写快读慢（读要问全部副本），写多读少用 |
  | 2 | 1 | 不行：R + W = 3，不大于 N，读可能碰不到最新写 |

  读延迟 = R 个副本里最慢的那个；R 越大越一致，也越慢、越容易因为副本不够而失败。
  - *"With N equal to three I default to R two, W two; for a read-heavy store, R one and W three — as long as R plus W is greater than N, every read overlaps the latest write."*

**追问**
- 用户刚改完资料就刷新看不到怎么办？→ 读己之写：*"For a short window after a write I route that user's reads to the primary, or carry the write's version and only read from a replica that has caught up to it."*
- 跨 region 写冲突（conflict）？→ *"First I avoid it by giving each record a home region that takes all its writes; where I can't, I use an explicit merge rule, and never last-write-wins for money, because clock skew silently drops writes."*
- leader-follower 遇到网络分区怎么办？两种答法都要能说：一致性优先 = 拿不到 quorum 就**拒绝写入**（fail fast，守住不变量）；可用性优先 = **本地先接受写入，事后靠冲突解决（conflict resolution）或单写者保证来合并**。然后按产品选一个。*"Under a partition I either reject writes without quorum to protect the invariant, or accept them locally and reconcile later; for payments I'd reject, for a shopping cart I'd accept and merge."*

### 2.3 Caching <a id="s2-3"></a> [↑ 目录](#toc)

> 来源：小红书「System Design临时抱佛脚攻略」（读写路径）；Grokking Modern SD「Background of Distributed Cache」「System Design Interview Trap」「Evaluation of a Distributed Cache's Design」「High-Level Design of a Distributed Cache」。

**要点**
- 读：cache-aside / read-through；写：write-through / write-back（write-behind）/ write-around，按“写完会不会马上读、能不能丢”选。
- **写路径先更新 DB，提交后再删缓存**；TTL + 主动失效兜底。
- 三防：防击穿（singleflight / 互斥重建）、防雪崩（TTL 抖动（jitter））、防穿透（空值缓存 / Bloom filter）。
- 命中率决定延迟：用有效访问时间算，淘汰算法拿真实流量回放来选。
- 多 pod 下**本地缓存 = 不一致来源**；缓存不是事实来源（source of truth），挂了压力全转到 DB。

**读写路径**（先画读，再画写）
- 读：Client → API → Redis 命中返回；未命中 → 读 DB → 回填缓存并设 TTL。
- 写：**先更新 DB，提交后再删缓存**（删而不是改，避免两个并发写把旧值写回缓存）。
- *"Read path: cache, then DB on a miss with a TTL backfill. Write path: commit to the DB, then delete the key; if the delete fails, the CDC-driven invalidator retries it, and the TTL bounds how long a stale value can live."*

**写策略三种怎么选**
- write-through（缓存和 DB 一起写，都成功才返回：一致，但写慢；适合写完马上读回）
- write-back（只写缓存，异步落库：写最快，但缓存节点挂了就丢已确认的写——只给能容忍丢失的数据用，如计数、指标）
- **write-around**（直接写 DB、不碰缓存，下次读未命中再加载：适合写多、刚写的数据短期不会被读，避免一次性数据把缓存挤满）
- *"Write-through when the data is read right after it's written, write-back when write latency matters and a little loss is acceptable, write-around for write-heavy data that's rarely re-read."*

**过期与命中率**
- **过期两种**：主动过期（后台进程定期扫描、删掉过期项）vs 被动过期（只在访问时检查 TTL，过期就删掉并当作未命中）。Redis 两种都用。
- **有效访问时间（effective access time）**= 命中率 × 命中耗时 + 未命中率 × 未命中耗时。课程例：命中 5 ms、未命中 30 ms（含查 DB 和回填）；未命中率 10% → 0.9 × 5 + 0.1 × 30 = **7.5 ms**，未命中率 5% → 0.95 × 5 + 0.05 × 30 = **6.25 ms**。淘汰算法要拿真实访问日志回放来比，不要凭感觉选。
  - *"With 5 ms hits and 30 ms misses, cutting the miss rate from 10% to 5% takes effective access time from 7.5 to 6.25 ms, so I'd pick the eviction policy by replaying real traffic."*

**缓存 vs KV 存储**
- 接口一样（get / put），区别在于是不是事实来源：缓存可以丢、可以从 DB 预热回来、会按 LRU/TTL 淘汰；KV 存储必须持久化、靠复制保证不丢、不会自己淘汰。
- 单机内部实现（哈希表 + 双向链表的 LRU、锁竞争的三种解法）、独立部署 vs 和应用同机、缓存节点挂掉和重新加入：见 §3.9 [#11](#sd-11)。

**追问**
- 缓存和 DB 怎么保持一致？→ 准备三个追问：① **失效**：什么时候删、**删失败怎么办**（重试删除；或用 outbox / CDC 驱动删除，见 §2.6；TTL 兜底让旧值最多活一个 TTL）；② **热 key**；③ **击穿**。英文答法见上面读写路径那句。
- 热 key（hot key）？→ 见 §2.1、#11。*"For a hot key I put a short-lived in-process cache in front of Redis and replicate the key for reads, with request coalescing so a miss triggers only one rebuild."*
- 击穿 / 雪崩 / 穿透？→ singleflight 互斥重建 · TTL 加 jitter · 空值缓存或 Bloom filter。

### 2.4 Queues / Streams <a id="s2-4"></a> [↑ 目录](#toc)

> 来源：Grokking Modern SD「Introduction to Pub-Sub」「Evaluation of a Distributed Messaging Queue's Design」「Considerations of a Distributed Messaging Queue's Design」「Guide to prepare…2027」「6 Tips from a System Design Expert: How Twilio Builds for Scale」。

**要点**
- 队列用于工作分发；日志流（log stream）支持重放（replay）、多个消费组与分区内顺序。*"A queue hands each message to one worker; pub-sub hands each message to every subscriber."*
- 至少一次（at-least-once）是常态 → 消费幂等（idempotent consumption）；分区键（partition key）和背压（backpressure）需要明确语义。
- 顺序只按 key / 分区保证，不承诺全局顺序。
- 告警看**最老消息的年龄**，不只看队列长度。
- 队列只吸收短时尖峰；下游硬上限低于持续峰值时，加 worker 没用。
- Kafka 机制层（ISR、高水位（high watermark）、重平衡（rebalance）、exactly-once 的边界、不丢数据三段配置）见 [§2.18](#s2-18)；完整的“设计一个消息队列 / pub-sub”答法（含单队列并发怎么不靠锁）见 §3.9 [#32](#sd-32)。

**消息什么时候删：两种模型**
- **visibility timeout（SQS 式）**：消费者取走消息后，消息对别人隐藏一段时间；处理完由消费者显式调用 delete；超时还没删就重新可见、交给别的 worker。结果是至少一次投递，**消费者必须幂等**。超时要设得比处理耗时的 p99 长；超时到了还在处理，就会被别的 worker 重复处理（SQS 允许处理中途延长可见时间）。
- **offset 跟踪（Kafka 式）**：消息读完不删，每个消费者自己记读到哪，后台按保留期统一清理 → 多个消费组可以各自重放。
- **进死信队列（DLQ）的四种情况**：重试超过上限 · 目标队列已经被删 · 队列长度超限 · 消息自己的 TTL 过期。

**顺序**
- 尽力而为（best-effort，按到达顺序存：生产者发 A、B、C、D，B 因网络慢晚到，就存成 A、C、D、B）vs 严格顺序（按生产顺序）。课程比较了三种给消息编号的办法：服务端按到达顺序编号（突发时成瓶颈，而且早发晚到的消息拿到更大的号）· 客户端时间戳（不同客户端时钟有偏差）· 同步时钟时间戳 + 进程 ID，再在一个时间窗口内在线排序（课程选这个）。
- **课程的选择要改**：真实系统（Kafka、SQS FIFO、Pub/Sub ordering key）不做全局时钟排序，只保证**同一个 key / 分区 / message group 内有序**——生产者用同一个 key 把需要有序的消息送进同一分区，broker 追加的顺序就是投递顺序。全局严格顺序等于全局只有一个写入点，吞吐上不去。
  - *"I wouldn't promise a global order; I'd guarantee order per key by routing that key to one partition, where the broker's append order is the delivery order."*

**积压与下游上限**
- **监控最老消息的年龄（age of oldest message）**：长度 1 万条可能 2 秒就清空，也可能卡了 2 小时；年龄直接对应用户感受到的延迟，告警按它设。
- **队列只吸收短时尖峰**：课程通知服务例子：1,000 万条/天 ≈ 116 条/s 均值，10 倍峰值 ≈ 1,160 条/s，而 provider 上限 500 条/s → 每秒多出约 660 条；**加 worker 没用，因为瓶颈在 provider**。可选项：买更多 provider 容量、拆到两家 provider、按紧急程度排优先级、接受峰值时更长的延迟。*"The queue absorbs short spikes only; if the provider caps at 500 a second and peak is 1,160, more workers won't help — I'd prioritize urgent messages and add a second provider."*
- **下游不是你的系统时，加机器不解决问题**（Twilio 经验）：运营商不会返回干净的错误，只会丢或延迟消息 → 每个 provider 一个队列 + 单独限流 + 重试；内部服务间“闲聊”流量过大时，加实例反而更糟，要先审查通信和分区。

**追问**
- 一个消费组积压时，哪些资源仍会影响其他工作？→ *"The backlog itself is per group, but groups still share brokers, disks, network and the slow group's downstream, like a shared database. I'd isolate noisy workloads with separate topics or clusters and quotas."*
- 排序覆盖哪个 topic、分区和实际写者？→ *"Order holds only within one partition, and only among messages from the same idempotent producer; two producers writing the same key, or a change of key, gives no order between them."*

### 2.5 Idempotency & Dedup <a id="s2-5"></a> [↑ 目录](#toc)

> 来源：课程补充（异步下单）；小红书「System Design临时抱佛脚攻略」（API 方法表）；Grokking Modern SD「Distributed System Design Patterns」。

**要点**
- 幂等键（idempotency key）（客户端生成 / 业务自然键）+ 结果存储；“检查-执行”必须原子（唯一约束（unique constraint）、条件写（conditional write）、CAS（compare-and-set））。
- 幂等键必须**稳定**，并且**一直带到外部 provider**。
- **消息去重 ≠ 副作用（side effect）去重**（邮件、外部调用、扣款（charge）要各自有幂等（idempotent））。
- worker 只在“记录安全结果之后”才 ack；DLQ 不是完成路径。
- 内容哈希（content hash）去重适合“数据没变就不重做”；另有版本检查、可交换操作两种手段。

**异步下单：稳定键、ack 时机、DLQ**

![异步下单：稳定幂等键、ack 时机、崩溃点、DLQ 恢复](img/05-async-order-idempotency.svg)

- **关键坑：每次重试（retry）生成新的 attemptId = 白做**——重复扣款缺陷又回来了。幂等键用 orderId + paymentAttemptId。只在自己库里写去重记录不够：**provider 已扣款、worker 在记录完成前崩溃**时，本地记录证明不了外部扣没扣——要么复用同一个 provider 侧幂等键，要么和 provider 对账（reconciliation）。
- **ack 时机**：读 workflow 状态 → 做下一个未完成步骤 → 落状态 → ack。
- **DLQ**：进 DLQ 的消息带 orderId、操作名、尝试次数、失败原因；恢复前先查 order intent、去重记录、provider 结果，修好原因或取消订单再**有意识地**重放（replay）——**盲目整批回灌主队列只会重建 backlog**。重试要区分瞬时 vs 永久失败，并设上限。
- **用 3 个故障注入（fault injection）测试证明“一次逻辑支付 ≤ 一次扣款”**（Staff 加分：给出验证方式而不只说“我们幂等”）：① 同一 orderId + attemptId 发两次 → 一次扣款一条记录；② provider 接受后、记录完成前杀掉 worker → 恢复时复用同一幂等键或对账；③ 构造永久失败 → 达到上限进 DLQ，健康订单不受影响。

**写 API 时逐个方法说清幂等性**

| 方法 | 例子 | 重复调用的结果 |
|---|---|---|
| `GET` | `GET /orders?cursor=…&limit=20` | 只读，天然幂等；返回 `next_cursor` |
| `POST` | `POST /orders` → `201 Created` | **不幂等**：客户端超时重试会建两单 → 带 `Idempotency-Key` 头 |
| `PUT` | `PUT /profiles/{id}` 整体替换 | 幂等：重复多次最终状态一样 |
| `PATCH` | `PATCH /orders/{id}` | 看语义：“把状态设为 X”幂等；“数量加 1”每次都累加，不幂等 |
| `DELETE` | `DELETE /items/{id}` | 幂等：第二次返回 404 也算幂等（状态没变） |

- 状态冲突（例如订单已取消还要发货）→ **409 Conflict**；被限流 → **429 Too Many Requests**（带 `Retry-After`，§3.1）。POST 的去重和结果存储按上面要点做。
- *"POST creates, so it carries an Idempotency-Key; the server enforces it with a unique constraint and replays the stored response. PUT and DELETE are idempotent by definition — a second DELETE returning 404 is still idempotent."*
- **另外两种幂等手段**：**版本检查**（请求带 version，旧版本的更新直接拒绝）；**可交换操作**（设计成先后顺序无关的操作，如集合加入、取最大值）。

- **幂等键服务的存储与语义**（作为独立服务被问到时）：存 `(client_id, key) → (request_hash, status, response)`，TTL 24h+；**插入即占位**：第一个请求插入一条“处理中（in-progress）”记录，并发到达的同键请求看到占位就不再执行（防并发重复）。
  - 同键、但请求体不同（request_hash 不一致）→ 拒绝（例如 409 / 422）。
  - 结果未知（处理中、或下游超时）→ 让客户端**轮询状态**，而不是重放请求。

**追问**
- 幂等键（idempotency key）存哪、存多久？→ *"In the same database and transaction as the business write, under a unique constraint, together with the stored response; I keep it at least as long as clients may retry, typically a day to a few days, then expire it."*
- 并发两个相同请求同时到？→ *"Both try to insert the key; the unique constraint lets exactly one win. The other either waits and replays the stored response, or gets a 409 while the first is still in flight."*

### 2.6 Outbox / CDC（双写问题） <a id="s2-6"></a> [↑ 目录](#toc)

> 来源：小红书「System Design临时抱佛脚攻略」（两条路径图）；Grokking Modern SD「Design of Google Calendar」「Guide to prepare…2027」「Distributed System Design Patterns」。

**要点**
- “写 DB + 发消息”不是原子的。不用 outbox 的典型事故：DB 写成功、入队失败 → DB 里有一条**孤儿记录（orphan record）**，永远没人处理。
- Transactional outbox：同一事务写业务表 + outbox 表，relay（轮询或 CDC/Debezium）投递（delivery）。CDC：直接从 binlog 流出变更。
- **成功 = 业务行 + outbox 行已提交**，之后全部异步带重试。
- relay 是 at-least-once → 消费者按事件 ID 去重并比较版本号。
- 只在单个资源内保证顺序。

**画两条路径**（图中编号对应）

![同步路径一次本地事务返回订单号，异步路径由 outbox 发布事件给多个消费者|800](img/29-sync-async-outbox.svg)

- **同步**（1–4）：Client → API gateway → LB → 订单服务 → 订单 DB，**订单行和 outbox 行在同一个事务里写**，提交后返回订单号。它回答“客户端什么时候拿到结果”。
- **异步**（5–6，A/B）：outbox publisher 读新行 → Kafka（key = 订单号）→ 通知服务（A）、搜索索引（B）各自消费。它回答“谁消费、失败怎么办”。
- 深挖点：消费组（consumer group）、分区键（partition key）、重试、DLQ，以及下面三条规则。

**outbox 之后的三条规则**
- **成功的定义**：业务行 + outbox 行已提交。之后的通知、同步、投影全部异步带重试；下游晚到（邀请邮件延迟）不会让一次成功的写变成失败。
- **消费者按事件 / mutation ID 去重，并比较版本号**：publisher 崩溃重启会重发，at-least-once 和乱序都会发生，晚到的旧消息不能覆盖新状态。
- **只在单个资源（一个订单 / 一个日历 / 一个文档）内保证顺序**：用资源 ID 当分区键，Kafka 只保证分区内有序；全局排序要额外协调，换不来正确性。
- *"The request succeeds once the row and its outbox entry commit in one transaction. A relay publishes afterwards, at least once, so consumers dedupe by event ID and compare versions — a late, older message can never overwrite newer state — and I only need ordering per resource, not globally."*

**事件溯源（event sourcing） + outbox**
- 只存事件序列，状态靠重放得出；写侧追加事件、读侧建投影（projection），天然配 CQRS（§2.2）。好处：审计轨迹、可以查“某个时间点的状态”；代价：重放管理、schema 演进、投影延迟。

**追问**
- relay 挂了？→ *"Nothing is lost: the rows stay in the outbox, and when the relay restarts it resumes from the last published row. Some events go out twice, which consumers already dedupe."*
- 重复投递？→ 消费者按事件 ID 去重 + 比较版本号（上面第二条规则）。
- outbox 表膨胀？→ *"Delete published rows on a schedule, or partition the table by day and drop old partitions; with CDC the relay reads the log, so the outbox only needs to live briefly."*

### 2.7 Saga / Compensation <a id="s2-7"></a> [↑ 目录](#toc)

> 来源：Grokking Modern SD「Distributed System Design Patterns」「System Analysis vs. System Design」。

**要点**
- 跨服务长事务拆成本地事务 + 补偿（compensation）；编排（orchestrator）vs 协同（choreography）。
- 有些副作用**不可逆**（已发邮件、已调外部 vendor、已限制账户）→ 要设计“前向修正”而非回滚（rollback）。
- 跨微服务、长流程 → saga（+ outbox）；同一个数据库内的多行 → 本地事务就够，不需要 2PC。
- 库存这类争用场景常用乐观锁（optimistic locking）+ 重试代替 2PC。

**两阶段提交（2PC, two-phase commit）vs saga**
- 2PC：协调者先发 **prepare**（各参与方锁住资源并表态能否提交），全部同意再发 **commit**。强一致，但**同步阻塞**：参与方在两个阶段之间一直持锁，**协调者在 prepare 之后挂掉，参与方就卡在“不确定”状态**。适合少量参与方、都在自己掌控的数据库里、正确性远比吞吐重要的场景。
- Saga：每个服务做本地事务 + 发事件，失败由补偿步骤处理；不阻塞、可扩展，代价是隔离性弱、调试和追踪难。
- 乐观锁 + 重试：冲突时重试，而不是全体阻塞（课程的售票例子）。
- *"2PC blocks every participant on the coordinator between prepare and commit, so across microservices I'd use a saga with compensating steps and keep 2PC, if at all, inside one database boundary."*

**追问**
- 补偿也失败了？→ *"Compensations are idempotent and retried with backoff; if one keeps failing, the saga parks in a needs-attention state with an alert and a runbook — it's never silently dropped."*
- 如何保证最终一致（eventual consistency）？→ *"Every step and compensation is driven from persisted saga state through an outbox, and a reconciliation job finds sagas stuck past their deadline."*

### 2.8 Workflow Engine & State Machine <a id="s2-8"></a> [↑ 目录](#toc)

**要点**
- 长流程（分钟到天）需要持久化（persist）状态、定时器（timer）、重试（retry）、人工步骤 → 显式状态机（state machine）或 workflow engine（Temporal/Cadence/Step Functions）。
- 状态要区分“处理中 / 等用户 / 等人工 / 技术失败 / 业务失败 / 完成”。

**追问**
- 为什么不直接用 Temporal？→ *"I would, if the team can operate it: durable timers and retries come for free. I'd hand-roll a state machine only when the flow is short, the states are few, or we can't take on another stateful platform."*
- 状态爆炸怎么办？→ *"Keep top-level states coarse — in progress, waiting on user, waiting on review, failed, done — and push detail into sub-workflows or step records instead of new states."*

### 2.9 Rate Limiting & Backpressure <a id="s2-9"></a> [↑ 目录](#toc)

> 来源：Grokking Modern SD「Requirements of a Rate Limiter's Design」。完整题目见 [§3.1](#s3-1)。

**要点**
- token bucket（允许突发）/ leaky bucket（平滑）/ fixed vs sliding window。
- 分布式限流（rate limiting）状态必须集中（Redis + Lua 原子）或做分片（sharding）配额（quota）。
- **背压（backpressure）**：有界队列 + 拒绝/降级（graceful degradation），让过载可见并快速失败（fail fast）；无界队列（unbounded queue） = 延迟无限增长。
- 限流器要懂操作成本，负载均衡器（load balancer）只数请求。

**机制**
- **三种节流（throttling）**：hard（超过就拒）· soft（允许超出一个百分比：限 500、容忍 5% → 最多 525）· elastic / dynamic（系统有空闲资源时允许超出，没有固定上限）。
- **为什么负载均衡器不能当限流器**：LB 能按阈值拒绝或排队，但只数请求，不知道每个操作有多贵（一次便宜的读和一次昂贵的导出算一样）；要按操作限流，限流器得放在懂业务的网关或应用层。*"A load balancer counts requests, not cost; to limit an expensive operation I need a limiter that understands operations."*
- **每个 DC 各自限流有漏洞**：同一个用户从两台机器发请求，其中一台走 VPN 被路由到另一个 DC，两边各算各的，总量就超了限。要一个一致的全局上限只能用全局共享的计数（比如分布式 token bucket），代价是跨 DC 的延迟和更少的冗余路径；同 DC 内通常 < 1 ms。
- **单机层面**：Linux cgroups 可以限制一组进程的 CPU 时间、内存、磁盘 I/O、网络带宽并做计量；限流服务可以把规则下发给每个节点上的 cgroups 去执行。

**追问**
- 分布式限流的精度 vs 性能？→ *"A central Redis counter is exact but costs a network hop per request; at high volume each node keeps a local token bucket that leases quota from the central store in batches, trading a little overshoot for speed."*
- 下游有硬 TPS 上限怎么办？→ *"Put a queue in front and drain it with a token bucket set below the downstream limit; the queue absorbs bursts, and I alert on the age of the oldest message."*（§2.4）

### 2.10 Retries with Jitter <a id="s2-10"></a> [↑ 目录](#toc)

> 来源：课程补充（重试风暴、超时语义）；Grokking Modern SD「Distributed System Design Patterns」「System Design Interview Trap」。

**要点**
- 只重试（retry）可重试错误（超时（timeout）、5xx、限流（rate limiting）），不重试 4xx 业务错误。
- **超时 ≠ 失败，是“结果未知”**：有副作用的调用能不能重试取决于幂等键 / provider 契约。
- 指数退避（exponential backoff） + **jitter**（full / equal / decorrelated）+ 上限 + 总次数/总时长预算。
- 重试放大：每层都重试 3 次 → 3^n；配合 circuit breaker 和舱壁（bulkhead）。
- 降级优先返回旧数据。

![重试风暴的反馈环，以及 5 个控制手段的顺序](img/04-retry-storm-controls.svg)

**控制手段的顺序与归属**
- **顺序**：先定**超时预算（timeout budget）**（嵌在整个请求的总 deadline 里，给重试留时间）→ 有上限的重试（次数 + 总时长）→ 指数退避 + jitter → **按依赖分开的** circuit breaker（库存挂了不该熔断支付）→ 限流（边缘、服务内、下游前三处）。
- **超时的含义**（课程里最值得记的一句）：调用方不等了，下游可能已经扣款。*"A timeout is an uncertain outcome, not a failure — I only retry a side effect if the provider gives me idempotency."*
- **重试决策放在调用方**：只有调用方知道剩余 deadline 和这个操作是否幂等（idempotent）；网关（gateway）只能做粗粒度的总 deadline / 准入限制，推断不了业务幂等。
- **明确的拒绝永远不重试**：校验失败、支付被拒、鉴权（authorization）失败、**库存不足**（再发一次也变不出库存）。
- **证据对应控制**：错误率看失败、延迟看是否逼近 deadline、**饱和度**（在途请求数、连接数、队列深度、线程耗尽）看调用方是否在堆积。下游请求率在故障中下降 = 熔断（circuit breaking）/限流在起作用，**不等于找到了根因（root cause）**。

**隔离与降级**
- **舱壁（bulkhead）**：每个依赖、每类请求用**单独的线程池 / 连接池**，一个依赖卡死只耗尽自己的池，不会拖垮整个服务。和熔断器、超时、请求预算一起用。*"Separate connection pools per dependency, so a slow recommendation service can't exhaust the threads checkout needs."*
- **降级优先返回旧数据**：推荐服务挂了 → 熔断后返回缓存里的旧列表，而不是报错。**宁可给旧数据，也不给错误页**。韧性三问：去掉这个框系统会停吗（单点）？依赖变慢时怎么降级（缓存、部分结果、隐藏功能）？**恢复回来的服务会不会被积压的请求再次打垮**（§2.17 第 5 条）？
- **慢节点 ≠ 死节点**：超时后切走的旧节点可能稍后照样完成写入，failover 路径要 fence 旧节点或保证操作幂等（详见 [§2.22](#s2-22) 故障模型）。

**重试风暴的量化与过载下的取舍**（小红书「L6系统设计面试，输在太想让系统不出错」（进击的so拼，2026-12-16，视频））
- **放大有多大**：4 层调用、每层最多尝试 3 次 → 最底层最坏 1 → 3 → 9 → 27 → **81 次**。jitter 只把时间错开，不增加容量。
- **亚稳态故障（metastable failure）**：新流量停了，系统也恢复不了——下游过载 → 变慢 → 更多超时 → 更多重试 → 更过载，重试流量自己维持着过载。等不来自愈，要靠重试预算（retry budget）给额外调用设上限；预算紧张时**优先恢复已扣款的订单**，个性化推荐这类先降级。
- **Goodput（有效吞吐）**：每秒处理 10,000 个请求，其中 9,000 个完成时用户已经超时离开，真正有用的只有 1,000。过载时看 goodput，不看 throughput。
- **Deadline 传播（deadline propagation）**：总预算 500 ms，上游已经用掉 400 ms，下游只剩 100 ms；到期就停掉没人等的计算、释放资源（例：机票搜索网关 500 ms 超时、用户已关页，后端还在查十几家航空公司）。
- **取消之前先问“业务效果是否已经发生”**：还在搜索 → 取消；用户已付款、航空公司已出票 → 页面关了也要把交易记录补完。
- 收尾一问：*"Do I save this one request, or protect the other 99,999?"*——有时候让一个请求失败才是更好的设计。

**追问**
- 为什么要 jitter？→ *"Without jitter, clients that failed together retry together, so every backoff step is another synchronized spike; jitter spreads them out."*
- 多层重试怎么避免放大？→ *"Retry at one layer only, the caller that knows the deadline and whether the call is idempotent; inner layers fail fast, and a retry budget caps retries at about 10% of normal traffic."*（3 层各重试 2 次 → 27 倍，见 [§1.8 套路 5](#s1-8)）

### 2.11 Multi-region / Multi-DC <a id="s2-11"></a> [↑ 目录](#toc)

**要点**
- active-passive（简单、RTO 较长）vs active-active（冲突、数据归属）。
- 按用户 home region 路由；全局唯一性需要单一写入点或共识（consensus）。
- DNS/GSLB 故障切换（failover）（[§2.19](#s2-19)）；DR 档位见 [§2.15](#s2-15)。
- 数据驻留（data residency）合规（GDPR、中国数据）；面试中途改成驻留需求的答法见 [§1.8 套路 4](#s1-8)。

**追问**
- 跨区域（cross-region）一致性？→ *"Each record has a home region that owns its writes; other regions read asynchronously replicated copies, and anything needing global uniqueness goes through a single writer or a consensus store."*
- region 故障时正在进行的流程怎么办？→ *"Workflow state is replicated with the data, so the surviving region resumes from the last persisted step; steps are idempotent, and anything with an unknown outcome is reconciled before it's retried."*

### 2.12 Deterministic Routing / Gradual Rollout <a id="s2-12"></a> [↑ 目录](#toc)

- **要点**：按稳定 key 哈希分桶（bucketing） → 同一用户每次落同一路径（可复现（reproducible）、可审计（auditable））；灰度（gradual rollout / canary）、A/B、切流（traffic shifting）都用同一机制；配置即发布（无需部署）。

### 2.13 Observability <a id="s2-13"></a> [↑ 目录](#toc)

> 来源：课程补充（三种信号、事故、逐边界排障）；Grokking Modern SD「Scalable Systems 101」「Key Concepts…」「Distributed Systems Considerations and Trade-Offs」「Introduction to Distributed Logging」「Focus on Client-Side Errors in a Monitoring System」「Design of a Client-Side Monitoring System」。

**要点**
- RED（rate/errors/duration）给服务，USE 给资源；**业务指标 ≠ 技术指标**。
- metrics / logs / traces 回答三个不同问题；分布式 tracing 贯穿异步边界（trace id 写进事件）。
- SLO 写成可测的句子 + error budget；看 p95 / p99；告警按症状不按原因。
- 事故先保护客户（可逆止血），再诊断；排障按边界逐层排除。
- 服务器端监控看不见“请求根本没到”的故障 → 客户端上报，collector 放在另一个故障域。

**信号与 SLO**
- **三种信号**：**metrics** = 是否不健康、范围多大、缓解有没有起效（证明不了根因（root cause））；**logs** = 这一跳返回了什么错误（按错误码、依赖、配置版本、release 分组）；**traces** = 一个慢请求的时间花在哪一段（下游 span 变长 vs 新的应用 span）。
- **SLO 要写成可测的句子**：例如 *"99.9% of requests under 300 ms, error rate under 0.1%."* 对应的 SLI：请求延迟、可用性、**饱和度**（CPU、内存、队列深度）。看 **p95 / p99 尾延迟（tail latency）**，不看平均值；错误预算（error budget）决定这个周期做功能还是做可靠性。
- **故障检测靠心跳（heartbeat）**：有中心节点时，所有服务器定期向它发心跳；没有中心节点时，每台随机挑几台互发。连续丢 N 次心跳才标记为“疑似故障”，不是一次就判死。
- **跨服务排障**：跨服务的请求串联见下面“日志本身的规则”；另外监控复制延迟（replica lag）和分区大小；**混沌工程（chaos engineering）**：主动杀节点、注入网络延迟，验证 failover、重试和降级真的生效。

**事故（incident）前三步**（“dashboard 上 p95 和 5xx 都涨了、CPU 正常、20 分钟前刚发布”）

![事故：先保护客户（定级、分角色、可逆止血、验证），再诊断](img/10-incident-response.svg)

1. **说客户影响 + 定级（severity） + 范围**（全部 region / 某个 AZ / 只有 checkout 路径）。
2. **分角色**：incident commander 管定级、沟通节奏、决策记录；service owner 管技术止血（mitigation）和诊断。小团队一人兼任也要把两类决定分开说。
3. **最低风险、可逆的止血**：暂停发布 → 关 feature flag（比整体回滚（rollback）快）→ 回滚；CPU 正常时**不要先假设（assumption）是容量问题**去扩容（scale-out）/限流（rate limiting）。每个止血都配成功判据（p95、5xx、**完成的 checkout 数**观察一段时间）——改善了也只说明止血有效，**不说明根因**。
- *"First I protect customers: pause releases and flip off the new flag. Then I use logs grouped by release version and traces of slow checkouts to separate 'bad deploy' from 'slow dependency'."*
- 复盘（retro）：blameless，找**多个**贡献因素（发布、配置校验不足、依赖超时（timeout）、告警阈值），只挑**一个有证据支撑**的 follow-up（如：trace 显示重试放大了依赖延迟 → 改重试策略 + 加对应故障的压测（load test））。接 07 S7 的 RCA 故事。

**逐边界排障法**（课程用“应用连不上私有数据库”做例子，方法通用）

![逐边界排障：DNS → 路由 → 过滤 → 身份 → 授权，以及每种症状指向哪一层](img/02-debug-ladder.svg)

- 按依赖顺序列假设（DNS 解析 → 路由/回程 → 网络过滤 → workload 身份 → 数据库授权），每步说：**假设、能区分它和下一层的最小测试、预期观察（什么结果排除、什么结果保留）**。
- 信号含义：**SYN 超时** = 路由/过滤/回程都还可能；**TCP reset** = 有东西主动拒绝了，要先找出是谁发的；**认证（authentication）错误** = 网络已通，问题在身份；授权（authorization）拒绝 = 身份已验证但没权限。
- **排到一层没问题，只排除这一层，不证明后面都对**；收集证据期间只做安全的止血（恢复已知良好的 DNS 记录、回滚昨天的变更、切流到健康实例）。
- *"A clean private DNS answer is evidence of naming, not of reachability."* / *"Reachability is not authorization."*

**日志本身的规则**（完整的日志管道见 [§3.9 #36](#sd-36)）
- **结构化（JSON）+ 级别**：DEBUG / INFO / WARNING / ERROR / FATAL；生产通常只收 WARNING 及以上，DEBUG/INFO 留给开发或临时排障。print 语句不行：没有级别、写到 stdout 不持久、没有因果信息。
- **控量靠采样（sampling）和过滤**：高量低价值事件（例如评论）按可配置比例记录；或按消息类型只记高优先级。**但端到端链路不能采样**：一笔 ATM / 支付交易要经过风控、卡校验、有效期检查等多个服务，缺任何一跳的日志，整条链路就拼不起来。
- **不记 PII 和密钥**（姓名、地址、邮箱、卡号、密码）；确实要记就先加密。日志会暴露内部流程，日志系统本身要按数据存储来保护；日志库也是攻击面（Log4Shell，CVE-2021-44228，2021-11，CVSS 10.0，远程代码执行）。
- **跨服务串联**：入口服务为每个请求向 sequencer 要一个**因果有序**的 ID（ID1 < ID2 表示 ID1 先发生），传给所有扇出调用，每行日志都带上；按这个 ID 过滤、升序排序，就是这个请求的完整时间线。这和“trace id 写进事件”是同一件事。
- *"Logs are structured JSON with a severity, no PII or secrets. I sample high-volume, low-value events, but never a payment flow, where every hop is needed end to end. The edge assigns a causally ordered request ID and every service logs it, so I can rebuild one request's timeline."*

**服务器端监控看不见的故障 → 客户端上报**
- **看不见什么**：DNS 解析失败 · 客户端到服务商之间的路由出错（例如别的 ISP 错误宣告了你的 BGP 前缀，用户流量被带去了别处）· CDN 或中间设备故障。这些请求根本没到服务器，**服务器日志和 5xx 率都是干净的**；看“流量下跌”又容易误报漏报（只影响一小部分用户时淹没在自然波动里）。
- **两种做法**：主动探测（prober，从全球各地定时发请求）——全球有 10 万多个自治系统（AS），铺不全，而且合成流量不代表真实用户；**真实用户上报**——客户端里嵌一个小 agent，失败时把报告发给一个独立于主服务的 collector，collector 侧做流处理发现错误尖刺。
- **collector 必须在另一个故障域（failure domain）**：主服务 IP 不通 → collector 用别的 IP；主域名解析不了 → 用别的域名；主 AS 被劫持 → 放在别的 ASN；不和主服务走同一家 CDN。最后一公里断网绕不过去 → agent 先在本地缓存，联网后补报。
- **规模与隐私**：只采样约 1% 的用户；collector 就近部署、分层聚合；用户可以关闭上报；只报服务器日志里本来就会有的字段（不报 traceroute、不报 DNS 解析器信息，避免被用来定位或识别用户）；报告端到端加密，防止 ISP 或中间设备篡改。
- *"Server logs can't see a user whose request never arrived. I'd embed a small reporting agent in the client that sends failures to a collector on a different IP, domain and ASN, sample about one percent of users, and buffer reports until connectivity comes back."*

**追问**
- 课程在每个设计里都要问的一句：*"How would we know this is broken before customers tell us?"* → *"Symptom-based SLO burn-rate alerts on the user path, plus synthetic probes and client-side reports that live outside our own failure domain."*
- “p95 和 5xx 都涨了、CPU 正常、刚发布”怎么办？→ 上面事故前三步。
- “应用连不上数据库”怎么查？→ 上面逐边界排障法。

### 2.14 Back-of-envelope 速查 <a id="s2-14"></a> [↑ 目录](#toc)

> 来源：Grokking Modern SD 估算两节（2026-10-26）及各题 Requirements 一节；小红书「System Design临时抱佛脚攻略」（口算捷径）。本节只管估算；定容、冗余、可用性几个 9、自动扩容见 [§2.24](#s2-24)。

| 常用数 | 值 |
|---|---|
| 1 天 | ≈ 86,400 s ≈ **10^5 s** |
| 1M 请求/天 | ≈ **12 QPS**（均值）；峰值（peak）按 2–5× |
| 100M DAU × 10 次/天 | ≈ 10^9/天 ≈ **12K QPS** |
| 内存访问 / SSD 随机读 / 同 DC RTT / 跨洲 RTT | ~100 ns / ~100 µs / ~0.5 ms / ~100–150 ms |
| 单机 Redis | ~10^5 ops/s 量级 |
| 单 Kafka 分区 | ~MB/s 到数十 MB/s 量级 |
| 单关系库（relational database）主（OLTP） | 千到万级 TPS（视 schema/硬件） |
| 1 KB × 1B 条 | ≈ 1 TB |

- **口算捷径**：1 天直接按 10^5 s → 100 万次/天 ≈ 10 QPS、1 亿次/天 ≈ 1,000 QPS（上表 12 QPS 的取整版，口算够用）；没有流量曲线时峰值取均值 3–5 倍（上表 2–5× 的偏保守一端），并说明是假设。
- **存储 = 每天新增条数 × 每条大小 × 保留天数 × 副本数**：100 万条/天 × 1 KB ≈ 1 GB/天 ≈ **365 GB/年**，3 副本 ≈ **1.1 TB/年**；索引和备份另算。

**估算（back-of-the-envelope estimate）的硬规则**

![估算链：DAU → 请求 → 峰值 → 服务器 / 存储 / 带宽](img/11-estimation-pipeline.svg)

- **峰值别走两个极端**：只用日均 → “5 亿 DAU 只要 2 台机器”，一听就错；假设“所有 DAU 同一秒到达” → 15 万台，也荒谬。**默认用 80/20：80% 流量落在 20% 时间（约 4.8 小时）里**，并说出来这是假设、上线后用监控校正。
- **单节点量级参照**（只记数量级）：关系库 ~1K QPS、KV 存储 ~10K、缓存 10 万–100 万；CPU 活 : 内存活 : IO 活 ≈ 1 : 10 : 100。教学里常用“64 核单机 ~64K RPS”只适合 CPU 密集的极简估算，有 IO 时要打折。
- **带宽 = 每天字节数 ÷ 86,400 × 8**（别忘了字节→比特）；社交/视频类**出网（egress） ≫ 入网（ingress）**（Twitter 例：入 ~24 Gbps、出 ~394 Gbps）——这句话直接推出“必须上 CDN”。
- **每个结果都做合理性检查**：数字离谱时说出是哪条假设错了，而不是改数字凑结果。
- **估算够做决定就停**：例如均值 2,000 QPS、峰值 10K → 拆读写比 → 单实例吞吐 → 缓存能吸收多少 → 决定要不要分片（sharding）。不改变决定的数不算。
- **GPU 层按 token 算，不按请求算**：请求数只说明到达压力，真正的工作量是 prefill + decode 的 token/秒（例子见 [§2.23 ⑤](#s2-23)）。Web 层通常几十到几千台，便宜；GPU 层才是成本中心。*"For the model tier I size in tokens per second, not requests."*

**课程纠错：别照搬课程各题的服务器数**
- Grokking Modern SD 几乎每章都“用 DAU 当峰值 RPS ÷ 单机 64K RPS”（500M DAU → ~8K 台；Search 150M DAU → 2,350 台），就是上面第一条说的“所有 DAU 同一秒到达”那个极端，只能当上界。最离谱的三处：Payment **把每天 5,000 万笔交易当成 5,000 万 RPS** → 782 台，而同一节前面刚算出峰值只有 **~1,400 TPS**；Typeahead 把每天的字符数当成每秒请求数，算出“每秒 525 亿请求 → 82 万台”；客服 bot 50M ÷ 每 GPU 200 次/秒 → **25 万台 GPU**（课程自己也承认实际只要几百到几千台）。Instagram 一节倒是给了下界（按日均只要 ~2 台）。
- 面试里两端都说，再用 80/20 收窄，并说清哪个是上限、哪个是估计：*"Uniform load gives me a floor of a couple of servers, everyone-at-once gives a ceiling of eight thousand; with 80% of traffic in 20% of the day I'd plan around the middle and correct it with real peak data."*

**估算练习（假设数字）**
- 持续 10 QPS = 一天 864K 次——“大量每日请求”不一定是高 QPS，难点（the hard part / crux）往往是**批次集中**和**外部依赖的硬上限**。
- 如果一次性来 500K 个验证，vendor 只有个位数 TPS（~6–10），清空要 **14–23 小时**；内部 pod 扩再多只会制造更多 throttle。所以设计目标是**削峰（load leveling） + 可控消化 backlog**，不是“跑得更快”。（假设值）
- *"I'd translate each stage into completed tasks per second, including calls per task and retries, and compare service, database and vendor capacity. If vendor quota is the binding constraint, adding pods won't increase completion throughput. The forecast alone doesn't identify the measured bottleneck."*

**经典题估算速查**（数字是课程假设，面试时说“assume”。每行最后一列才是重点：这个数决定了什么）

| 题 | 关键假设 → 结果 | 这个数决定什么 |
|---|---|---|
| URL shortener | 每月 2 亿新链接、读写 100:1 → 写 ~76/s、重定向 ~7.6K/s；每条 500 B × 5 年 120 亿条 ≈ 6 TB；缓存每日热门 20% ≈ 66 GB | 数据很小，难点是**不可预测的唯一 ID** 和重定向延迟 |
| Typeahead | 每天 35 亿次搜索 × 15 个字符，**每次按键都是一个请求**；新增不同查询 ~60 GB/天 | 存储小，**请求率**决定机器数；按键间隔 ~160 ms → 响应 < 200 ms |
| Web crawler | 50 亿页 × ~2 MB ≈ 10 PB / 次全量；每页 60 ms → 单机串行 9.5 年 → 一天爬完要 ~3.5K 个 worker、~1 Tbps | 必须分布式 + 每台多线程；带宽和存储是成本中心 |
| YouTube | 每分钟上传 500 小时 × 压缩后 6 MB/分钟 ≈ **180 GB/分钟（每种编码一份）**；上传:观看 1:300 → 播放出网 ~12 Tbps | 必须 CDN；存储随编码格式数线性放大 |
| Instagram | 每天 6,000 万照片 × 3 MB + 3,500 万视频 × 150 MB ≈ **5.4 PB/天（~2 EB/年）**；入 ~500 Gbps，读写 100:1 → 出 ~50 Tbps | CDN + ISP/IXP 边缘缓存、压缩是必选 |
| Quora | 3 亿 DAU 每人每天 1 问 → ~116 TB/天（视频占 75 TB）；出网 ~215 Gbps ≈ 入网 20× | 读多；媒体走 blob + CDN |
| WhatsApp | 每天 1,000 亿条 × 100 B = 10 TB/天；服务端只留 30 天 → ~300 TB；收发各 ~1 Gbps（不含媒体）；单机 ~1,000 万长连接 → 20 亿用户只要 ~200 台 chat server | 定容指标是**连接密度**，不是 CPU |
| Uber | 300 万在线司机每 4 秒上报 → **~75 万次位置写/秒**，但只有 ~114 Mbps | 难点是空间索引的**写入频率**，不是带宽（§3.9 #27） |
| Google Maps | 3,200 万 DAU × 50 次 ≈ 18.5K 路线请求/秒；每次响应 ~2 MB 地图 → 出网 ~300 Gbps；路网数据 20+ PB 但几乎不变 | 难点是**计算**（最短路径）和路况新鲜度，不是存储增长 |
| Yelp | 5 亿地点 × ~1.3 KB ≈ 650 GB；加 10 年评论 ≈ 2.8 TB | 单机都放得下；难点是读 QPS 和空间查询延迟 |
| News feed | 5 亿 DAU × 每天打开 10 次 ≈ 58K RPS；每人预计算 200 条 → 文本 0.5 PB、媒体 ~56 PB | 只给活跃用户预计算；媒体进 blob + CDN |

### 2.15 Security & Recovery：身份优先授权 + RTO/RPO <a id="s2-15"></a> [↑ 目录](#toc)

课程第 7 模块的主题。本节原先按通用知识补齐，2026-10-26 读完付费原文后已核对，并补了下面带“课程补充”标记的几条。

- **身份优先授权（identity-first authorization）**：网络位置不等于可信（接 §1.6“信任边界（trust boundary） ≠ 授权”）。每个请求都带身份——用户用 token，服务之间用 **workload identity**（mTLS / 平台签发的服务身份）；**短期凭证（short-lived credentials）**自动轮换（rotation），代替写在配置里的长期密钥；最小权限（least privilege）；**下游服务自己再鉴权一次**，不信任上游“已经检查过了”。
- **RTO / RPO**：RTO = 能停多久；RPO = 能丢多少数据（按时间算）。RPO 由**复制方式**决定（同步复制 ≈ 0，但写延迟更高；异步复制 = 复制延迟（replication lag）那么长）；RTO 由**备用环境有多“热”**决定。
- **DR 四档**（AWS DR 白皮书的常用叫法，跨云通用）：

![DR 四档：备用 region 里一直在跑什么、数据在哪](img/07-dr-tiers.svg)

| 档位 | RTO / RPO | 成本 | 什么时候选 |
|---|---|---|---|
| Backup & restore | 小时级 / 小时级 | 最低 | 内部工具、能接受停机 |
| Pilot light（核心数据持续复制，计算按需拉起） | 几十分钟 / 分钟级 | 低 | 多数后台系统 |
| Warm standby（缩小规模的完整副本一直在跑） | 分钟级 / 秒到分钟级 | 中 | 面向用户的核心流程 |
| Multi-site active-active | 接近 0 / 接近 0 | 最高，还要处理冲突与数据归属（§2.11） | 支付、身份等不能停的核心 |

- **证据**（接 §1.6 习惯 2）：**定期恢复演练（drill）**——没恢复过的备份不算备份；failover 演练要实测 RTO 和 RPO，不能拿配置值当结果。
- **课程补充**：
  - **授权按“谁 → 对什么 → 能做什么 → 在什么条件下”说**，每条箭头旁边写一个身份：人类管理员（联邦登录，只对某个环境有配置权限）、API workload → 订单服务（只能“提交订单”，不能删除）、订单服务 → DB（只读写订单表）。用户身份在网关验 JWT，下游按 claims 做**资源级**授权（只能看自己的订单）。*"It's in a private subnet, so it's secure?" → "A private subnet limits paths; identity and policy decide permission."*
  - **凭证分两条路**：第一方云 API 用 workload identity（短期、自动轮换、审计（audit）好）；**第三方 token**（如物流/vendor API key）对方验不了你的云身份 → 放 secrets manager，只允许这个服务的身份读取，轮换后服务要**重新加载或 fail closed**。两条路分开，才能单独撤销云权限或单独轮换第三方 token。证据：云审计日志、secret 读取日志、资产清单里还有没有长期 key。
  - **多 AZ ≠ region 级 DR**：AZ 是同一 region 内的故障域（failure domain）。retries 和幂等（idempotent）只保护单个请求，**不会产生一份可恢复的数据，也不会把流量切到别的 region**。
  - **先问 RTO/RPO 再选档**：能停多久？能丢多少订单/支付/库存数据？有没有合同或监管承诺（取最严的）？**能否先降级（graceful degradation）为“只读浏览”而 checkout 暂停？** 然后选**能被证明满足目标的最简单一档**。
  - **failover 要有显式决策点**（谁根据哪些健康信号宣布 region 故障）；切回后验证 catalog 读、checkout 写、支付集成、防重复下单再开放 checkout；**failback（切回主 region）也要演练**，它是另一个数据对账（reconciliation）边界。
- **用指标驱动事故处理**：按症状告警（SLO burn rate），先止血（回滚（rollback）、切流、降级）再找根因（接 §2.13）。
- *"I'd pick the DR tier from the business's RTO and RPO, not the other way round. For the checkout path that's probably warm standby; for internal tooling, backup and restore is fine — and either way I'd trust it only after a restore drill."*

### 2.16 迁移：分批（wave）、切换标准、回滚触发 <a id="s2-16"></a> [↑ 目录](#toc)

> 来源：课程 *Migration Waves, Cutover Criteria, and Rollback Triggers*（2026-10-26）。原题是“上云”，但方法适用于任何**有状态迁移（stateful migration）**——支付 provider 换成自建、旧系统换新平台、数据库换引擎。§1.1 “演进”一行要求的“如何无停机迁移”就用这个答。

![迁移 Wave 1：谁是权威、双向同步、切换标准、回滚触发](img/08-migration-cutover.svg)

- **先问截止日期是谁定的**（租约（lease）/合同硬约束（hard constraint），还是偏好？），成功怎么度量，**能停多久、能丢多少**（“零订单丢失”直接决定切换方式），有没有监管约束、团队有多少人能值班（on-call）。
- **依赖发现**：上游入口、下游履约/财务、定时批处理、身份提供方、网络路径、文件传输、通知、其他读这个库的消费者。每个依赖记：owner、数据流向、认证方式、敏感度、断掉的影响、怎么测。
- **按组件选策略，不要一刀切**：rehost（原样搬，最快、回滚（rollback）简单）/ replatform（小改用托管能力）/ refactor（深改，最慢、回滚最难）/ retire（下线没人用的集成）/ retain（暂时保留）。截止日期固定时，**为了“现代化”而 refactor 是在加交付和回滚风险**——只有被约束逼到（OS 不再支持、现设计满足不了可用性）才改。
- **Wave 1 = 能碰到真实依赖的最小范围**，用来证明迁移方法本身。顺序：基础就绪（权限、网络、日志监控、备份）→ 数据同步（频率由 RPO 决定）→ **旧系统保持权威**直到通过标准 → 用代表性订单/消息/身份流程**彩排 runbook** → 切换（cutover） → 切换后验证。
- **切换标准（cutover criteria）和回滚触发（rollback triggers）要在窗口开始前写好**：
  - 切换标准：同步延迟（sync lag）在阈值内、订单数和金额对账（reconciliation）一致、端到端（end-to-end）测试交易成功、变更 owner 已批准、失败交易告警已就绪。
  - 回滚触发：对账失败、同步延迟异常、代表性订单处理不了、关键集成不可用。
- **零丢单下的回滚**：切换窗口内暂停写入或在边缘排队；回滚 = 停止写新系统、恢复旧系统为权威路径。**新系统切换后接的单不能丢** → 回滚窗口内保持**反向同步（reverse replication）**（新 → 旧）；做不到反向同步，就在 go/no-go 之前让新系统只读，保证没有“只存在于新系统”的订单。
- *"If dependency mapping confirms the foundations and critical integrations are ready, we migrate a limited slice first, keep the legacy system authoritative, rehearse, and cut over only after reconciliation and end-to-end tests pass. We roll back on data-integrity, critical-transaction or sync-lag triggers — and we keep reverse replication until the rollback window closes."*

### 2.17 从真实大事故学到的设计教训（Staff 加分素材） <a id="s2-17"></a> [↑ 目录](#toc)

> 来源：Grokking *Modern System Design Interview* 的 “Lessons from System Failures” 三节（2026-10-26），基于公开的事后报告。面试里被问“what can go wrong / how would you make this resilient”时，引一个真实事故比空讲更有说服力。

![三次大事故的共同模式：例行变更 → 隐藏的共享依赖 → 级联 → 恢复工具也挂了](img/20-outage-cascades.svg)

| 事故 | 一句话经过 | 要带走的设计点 |
|---|---|---|
| Facebook 2021（约 6 小时） | 一次评估容量的维护命令把所有 DC 从骨干网断开；审计工具没拦住；DNS 服务器连不上 DC 就按“保护机制”撤回自己的路由 → 全球解析不到 | **自动化 + 配置推送（config push）是最大的故障域（failure domain）**（呼应 §1.6）；保护机制在“全部同时失联”的边界条件下反而致命；远程运维工具依赖同一网络 → 只能派人进机房 |
| AWS Kinesis 2020 | 给前端集群加机器 → 超过 OS 线程上限 → 分片（sharding）映射建不起来；Cognito、CloudWatch 依赖它，自动扩容（autoscaling）和 Lambda 又依赖 CloudWatch，状态页还依赖 Cognito | **扩容（scale-out）本身就是一次变更**，要灰度（gradual rollout / canary）；启动时从权威存储读元数据，不要从同伴节点读；关键服务给独立的前端集群做隔离 |
| AWS us-east-1 2021（约 8 小时） | 内部网络的自动扩容引发连接风暴 → 链路设备拥塞 → **激进重试（retry）让拥塞持续** → 控制面（control plane） API 失败（已在跑的实例正常），监控数据也传不出来 | **控制面和数据面（data plane）分离**；有界重试 + 削峰（§2.10）；监控链路不能和被监控系统共用同一条路 |
| Amazon Prime Day 2018（数小时） | 开售流量超过预估容量；自动扩容因配置问题跟不上，只能手动加机器；微服务依赖级联，连带其他业务受影响。临时退到简化版首页、挡掉国际流量。损失估计超过 1 亿美元（约 120 万美元/分钟） | **容量估算错是首要原因**——估算要基于有依据的假设；大促**提前定时扩容**，不只靠反应式扩容；预先准备降级页面和**砍非核心功能的开关**（Grokking Modern SD「How Amazon Scales for Prime Day」） |

**可以直接说的五条**：
1. 配置推送、容量变更都按发布（release）对待：分阶段、金丝雀（canary）、异常自动停。 / EN: "Treat config pushes and capacity changes as releases: staged, canaried, auto-halt on anomalies."
2. 画出隐藏依赖（hidden dependency）：监控、状态页、认证、紧急登录通道（break-glass）**不能依赖它们要观察的系统**。 / EN: "Map hidden dependencies: monitoring, status pages, auth and break-glass access must not depend on the system they observe."
3. 控制面（control plane）挂了，数据面（data plane）要能继续服务（已运行的工作负载不受管理 API 影响）。 / EN: "If the control plane is down, the data plane keeps serving."
4. 有界重试 + 削峰（load leveling），否则重试风暴（retry storm）会延长事故；节点启动从权威存储引导。 / EN: "Bounded retries plus load leveling, or a retry storm prolongs the outage; nodes bootstrap from the authoritative store."
5. 计划冷启动（cold start）：容量逐步恢复，防止回来时被积压流量再次打垮；演练“所有远程工具都不可用”的场景。 / EN: "Plan the cold start: restore capacity gradually so the backlog doesn't knock it over again, and drill the 'no remote tools' scenario."

- *"The pattern in most large outages is the same: a routine change, a hidden shared dependency, then the tools you need to recover depend on the thing that's down. So I'd ask of this design: what does our monitoring and our rollback path depend on?"*
- **课程补充：从外面看自己**（Grokking Modern SD「Lessons from System Failures」）：
  - **监控要有独立、分布在各地的观测点（vantage points）**：组件故障是常态，目标是“只影响少数用户、只持续很短”。Downdetector 这类众包信号几乎总显示有人在某处出问题，所以要靠自己的多地探测区分“局部”和“全局”。
  - 状态页和探测也要放在自己的故障域之外（上面第 2 条）：大事故里内部 dashboard 往往和服务一起挂，公司只能退到 Twitter 这类外部渠道发通告。
  - **故障域的定义**：两个域互相在对方的爆炸半径（blast radius）之外，才算独立。
  - *"I'd host the status page and the synthetic probes outside our own failure domain — a dashboard that shares the blast radius goes down with the service."*


### 2.18 Kafka 机制层追问 10 题（消息队列八股的 Staff 答法） <a id="s2-18"></a> [↑ 目录](#toc)

> 来源：小红书「Kafka面试 Top10 真题，背完再去面试。」（运维面试系列 30，5 页图文，2026-11-04 读；首屏无评论）。原帖每题只有一句话 + 一个配置项，有几处过时或说错。这里每题给：**一句话答案 → Staff 要补的机制 → 原帖要改的地方 → 英文**。SD 轮里 Kafka 通常不单独考，而是在你画了 Kafka 之后被追问，[§1.1](#s1-1) 的“深度”一行要的就是这一层。

![一个分区的写入路径与读取路径：ISR、高水位、消费组、提交 offset](img/25-kafka-write-read-path.svg)

**1. 架构（architecture）**
- 一句话：生产者（producer）把消息按 key 哈希写到主题（topic）的某个分区（partition）的主副本（leader）；从副本（follower）主动拉取（pull）复制；消费组（consumer group）里每个分区只分给一个消费者，按 offset 顺序拉取。
- 补充：元数据和控制器（controller）现在由 **KRaft** 管，**Kafka 4.0 起彻底去掉了 ZooKeeper**。还在背“ZooKeeper 管选举”会显得过时。
- EN: *"Producers hash the key to a partition and write to its leader; followers pull from the leader; within a consumer group each partition goes to exactly one consumer, which reads by offset."*

**2. 为什么是日志（log）而不是队列（queue）**
- 一句话：消息读完不删，按保留期（retention）删除。所以能回放（replay），多个消费组各自记 offset、互不影响。
- 补充：除了按时间/大小删除，还有**日志压缩（log compaction）**：每个 key 只留最新一条，适合当“最新状态表”（例如配置、用户资料的变更流）。代价是日志没有工作分发队列的单条确认和单条重试。Kafka 4.x 在推进 share groups（KIP-932，像队列一样多个消费者共享一个分区），提一句即可，别说它已经成熟。
- EN: *"It's a retained log, not a delete-on-read queue, so any group can replay from an old offset. The trade-off is that per-message acknowledgement and retry are things I build on top."*

**3. 分区（partition）的作用**
- 一句话：分区是并行度和顺序的单位：**同一分区内有序（ordered），跨分区无序（unordered）**；组内消费者数超过分区数，多出来的空闲。
- 补充：分区数要按“目标吞吐 ÷ 单个消费者吞吐”估，再留余量。分区多的代价：每个分区都有文件句柄、副本复制和主副本选举成本，broker 挂掉时恢复更慢。
- **原帖要改**：“partition 越多并行度越高”只对一半——超过消费者数量后不再提高，而且**事后加分区会打乱按 key 的顺序**（见第 7 题）。所以分区数应该一开始就按峰值留够。
- EN: *"Partitions are the unit of both parallelism and ordering. I size them up front from peak throughput, because adding partitions later remaps keys and breaks per-key ordering."*

**4. 主副本选举（leader election）和 ISR**
- 一句话：每个分区有一个主副本和若干从副本；**ISR（in-sync replicas，同步副本集合）**是跟上主副本的那些副本，落后超过 `replica.lag.time.max.ms` 就被踢出。主副本挂了，只从 ISR 里选新的。
- 补充：**高水位（HW, high watermark）**= 所有 ISR 都已经有的位置，消费者只能读到高水位以下，所以换主之后已读的数据不会消失。`unclean.leader.election.enable=false`（默认）：ISR 全挂时宁可分区不可用，也不让落后副本当主而丢数据——这是一个**可用性 vs 不丢数据**的取舍，要能说出来。
- EN: *"Only in-sync replicas can become leader, and consumers only read below the high watermark, so a failover never un-reads data. Disabling unclean election picks durability over availability."*

**5. 为什么写入快**
- 一句话：顺序追加写（append-only）+ 操作系统页缓存（page cache）+ 批量（batching）和压缩（compression）。
- **原帖要改**：原帖把**零拷贝（zero-copy, `sendfile`）**算进“写入快”，不对。零拷贝用在**读路径**：broker 把页缓存里的数据直接发给网卡，不经过用户态，省掉两次内存拷贝。而且**开了 TLS 就用不上**，因为加密（encryption）必须在用户态做。面试官很爱追这一点。
- EN: *"Writes are fast because they're sequential appends into the page cache, batched and compressed. Zero-copy helps the read path, sending page-cache data straight to the socket — and it's lost once you enable TLS."*

**6. 消费组（consumer group）和重平衡（rebalance）**
- 一句话：组内成员增减、或者消费者处理太慢没按时 poll，都会触发分区重新分配。
- **原帖要改**：“Rebalance 全组停消费”是旧的**急切式（eager）**协议。现在有：**协作式增量重平衡（cooperative incremental rebalancing）**，只迁移需要动的分区，其余照常消费；**静态成员（static membership, `group.instance.id`）**，滚动重启不触发重平衡；**新的消费组协议（KIP-848，Kafka 4.0 正式可用）**，分配改由 broker 端协调。
- 补充：最常见的“重平衡风暴”根因是单条处理太慢，超过 `max.poll.interval.ms`，消费者被判死、踢出、再加入，循环往复，积压越来越多。修法是缩小每次 poll 的条数（`max.poll.records`）或把重活移出 poll 循环，而不是一味调大超时。
- EN: *"With cooperative rebalancing and static membership, a rolling deploy doesn't stop the whole group. The rebalance storms I'd actually worry about come from slow processing exceeding max.poll.interval.ms."*

**7. 消息积压（consumer lag）怎么排查**
- 完整的处理步骤见下面的[实战 case](#s2-18-lag)。
- 一句话：看 lag（= 日志末尾 offset − 已提交 offset）的**形状**，而不只是总数。
- 补充（按形状分支）：
  - **所有分区都在涨** → 消费吞吐不够：处理逻辑太重、下游（DB / 外部 API）变慢，或者消费者数量已经到分区上限。
  - **只有一两个分区在涨** → 热点 key（hot key）或数据倾斜（skew）；或者**一条毒消息（poison message）**反复失败卡住了这个分区，要有重试上限 + 死信主题（DLT, dead-letter topic）。
  - **lag 锯齿状、伴随频繁重平衡** → 见第 6 题的重平衡风暴。
- **原帖要改**：“分区不够加 partition”有两个前提：消费者数量真的到了上限；能接受**按 key 顺序被打乱**（老 key 映射到新分区，新旧消息可能被不同消费者并发处理）。更稳的办法往往是在分区内按 key 并行处理，或先修下游的慢。
- EN: *"I look at the shape of lag. If every partition grows, consumers or the downstream are too slow; if one partition grows, it's a hot key or a poison message. Adding partitions is a last resort, since it remaps keys and breaks ordering."*

**8. Exactly-once 怎么实现**
- 一句话：**幂等生产者（idempotent producer）**用 producer ID + 每分区序号，让生产者重试不会写出重复；**事务（transactions）**让“消费 → 处理 → 写回 Kafka”的输出和 offset 提交一起成功或一起失败，下游消费者要设 `isolation.level=read_committed`。
- 补充：Kafka 的 exactly-once **只管 Kafka 到 Kafka**。只要处理里有写数据库、调支付这类外部副作用（side effect），就回到 at-least-once + 业务幂等：把 offset 和结果写在同一个数据库事务里，或用业务键 / `(topic, partition, offset)` 去重（见 [§2.5](#s2-5)）。
- EN: *"Kafka's exactly-once covers read-process-write inside Kafka. The moment there's an external side effect, I'm back to at-least-once delivery with an idempotent write on my side."*

**9. 为什么不要建太多 topic**
- 一句话：真正的成本单位是**集群里分区的总数**：元数据、文件句柄、副本复制、换主时间都随它增长；topic 只是分区的分组。
- **原帖要改**：“大 topic 加分区优于多 topic”不能一概而论。要隔离的东西（不同保留期、不同权限、不同 SLA、多租户（multi-tenancy））就该分 topic；同类数据别按用户或按天拆成大量小 topic。KRaft 之后单集群能承载的分区数比 ZooKeeper 时代高很多，但具体上限要按版本和硬件压测，别背数字。
- EN: *"What costs us is total partition count, not topic count. I split topics where retention, access or SLA differ, and never create a topic per user."*

**10. 怎么保证不丢数据**
- 一句话：三段都要配，缺一段就会丢：
  - **生产者**：`acks=all`（**Kafka 3.0 起已是默认**，幂等也默认开启）。
  - **broker**：副本数 3 + `min.insync.replicas=2` + 禁止 unclean 选举。只设 `acks=all` 不设 `min.insync.replicas` 是常见坑：ISR 缩到只剩主副本时，`acks=all` 等于 `acks=1`。
  - **消费者**：**先处理、再提交 offset**（关掉自动提交，或确保自动提交发生在处理之后），重复由业务幂等兜住。
- 补充：Kafka 默认**不对每条消息做 fsync**，不丢靠的是多副本落在不同机架 / 可用区（AZ），而不是刷盘。所以副本要跨故障域（failure domain）摆放。
- 取舍：`acks=all` + `min.insync.replicas=2` 的代价是写延迟变高，并且 ISR 不足时**拒绝写入**——用可用性换不丢数据。
- EN: *"No data loss needs all three hops: acks=all on the producer, replication factor three with min.insync.replicas two and no unclean election on the broker, and commit-after-process on the consumer. Durability comes from replicas in different zones, not from fsync."*

#### 实战 case：线上积压了几百万条，先扩消费者还是扩分区？ <a id="s2-18-lag"></a> [↑ 目录](#toc)

> 来源：小红书「Kafka 消息积压到底该扩消费者还是扩分区？」（牛码窝，2026-12-22，视频，https://xhslink.com/o/2UthlIqCZWm ）。标了“补充”的是我加的。按 lag 形状判断单个分区、毒消息，见上面第 7 题。

**结论：都不先扩，先找原因。** 如果是下游数据库慢，加消费者只会让它更慢。

> EN: *"Neither first. I find out whether consumption slowed down, production spiked, or consumers are stuck. If the database behind the consumers is the bottleneck, more consumers make it worse."*

**第 1 步：看 lag 曲线**

| 曲线 | 说明 | 接着查 |
|---|---|---|
| 匀速上涨 | 消费一直比生产慢 | 单条处理时间、下游延迟 |
| 突然垂直上升 | 生产突增，或者消费者停了 | 生产速率、消费者是否还活着 |
| 不动，也没在消费 | 消费卡死，或者下游超时 | 线程堆栈、下游超时 |

- **原视频要改**：第三行只在生产也停了时才成立。消费卡死但生产还在继续，lag 会一直涨。所以要**同时看生产速率和提交 offset 的速率**，不能只看 lag。
- lag 大不等于消费者挂了。

**第 2 步：找原因**
- 下游 RPC 慢、慢 SQL、锁等待。
- 一条一条串行处理，处理完才拉下一批。
- 线程池太小，或者队列满了开始拒绝。
- 处理时间超过 `max.poll.interval.ms`，消费者被踢出消费组 → rebalance → 更慢。**这比单纯的慢更糟**，因为整个组都会停一下。
- 消费者数已经超过分区数，多出来的在空闲。

**第 3 步：按这个顺序处理**

| 顺序 | 做什么 | 代价 / 注意 |
|---|---|---|
| 1 | 先修下游：设超时、处理慢 SQL 和锁 | 不修这个，后面几步都没用 |
| 2 | 加消费者，**最多加到分区数** | 加的时候会触发一次 rebalance |
| 3 | 拉一批，合并成批量写或线程池并行 | 只有整批都处理完才能提交 offset；要保序就按 key 分给固定线程 |
| 4 | 积压太大：起一个只搬运的消费者，快速转存到分区更多的临时 topic，再慢慢处理 | 多一次搬运；临时 topic 要用同一个 key |
| 5 | 扩分区 | key 会映射到别的分区，切换期间同一个 key 可能乱序；**分区数不能再减少** |
| 6 | 调参数：`max.poll.records`、`fetch.min.bytes`、`max.poll.interval.ms` | 处理慢就调小每批条数，别只调大超时 |

**算一下多久能追平（补充）**：追平时间 = 积压量 ÷（消费速率 − 生产速率）。
- 积压 600 万条，生产 2,000 条/秒，消费 3,000 条/秒 → 6,000 秒 ≈ **100 分钟**。
- 消费提到 5,000 条/秒 → 2,000 秒 ≈ **33 分钟**。
- 所以消费速率只比生产快一点点时，追平会非常慢。追之前先确认下游能不能承受 5,000 条/秒。
- 如果业务等不了，要决定**丢什么**：过期的消息（例如 1 小时前的推送）直接跳过，订单和支付一条都不能丢。

> EN: *"Six million behind, producing two thousand a second and consuming three thousand, takes a hundred minutes to drain. At five thousand it's about thirty-three, so I'd check the database can take five thousand before I scale."*

**第 4 步：防止再发生**
- 告警看 lag 的增速和**最老一条消息等了多久**，不只看条数。
- 下游调用设超时、批量、限流；消费者做幂等（idempotent），重复消费不会重复处理。
- 按峰值压测，分区数留余量；大促**之前**扩，不在高峰时扩。
- 提前想好 key 的分布，避免热点分区。

**追问 & 英文回答**
- *"You have 12 partitions and 12 consumers and still can't keep up?"* → *"More consumers would sit idle. I'd batch writes or process in parallel inside each consumer, keyed so order holds, and only then consider more partitions."*
- *"How do you add partitions without breaking order?"* → *"I'd create a new topic with more partitions, switch producers to it, let consumers drain the old one first, then start on the new one."*
- *"Consumers keep getting kicked out of the group."* → *"Processing takes longer than max.poll.interval. I'd lower max.poll.records so each batch finishes in time, then fix the slow call."*

<small>📖 名词解释</small>
<small>

- **分区（partition）**：一个主题被切成的多段日志，每段内有序，可分布在不同机器上并行处理。
- **offset（偏移量）**：消息在分区里的序号。消费者记住自己读到第几号，就能断点续读或回放。
- **ISR（in-sync replicas，同步副本集合）**：跟得上主副本的副本名单。只有名单里的副本能被选为新的主副本。
- **高水位（HW, high watermark）**：所有同步副本都已经写入的位置，消费者只能读到这里之前。
- **LEO（log end offset，日志末尾偏移）**：主副本日志里下一条消息将要用的序号。
- **`acks`**：生产者要等几个副本确认才算写成功。`all` = 所有同步副本都写入。
- **`min.insync.replicas`**：同步副本至少要有几个，写入才被接受，不够就报错拒写。
- **unclean 选举（unclean leader election）**：允许不在同步名单里的落后副本当主副本，会丢掉它没跟上的数据。
- **零拷贝（zero-copy）**：数据从磁盘缓存直接交给网卡，不复制到应用程序内存里，省 CPU。
- **重平衡（rebalance）**：消费组成员变化时，重新分配“哪个消费者读哪个分区”。
- **日志压缩（log compaction）**：每个 key 只保留最新一条的保留策略。
- **KRaft**：Kafka 自带的元数据共识协议（基于 Raft），取代 ZooKeeper。
- **毒消息（poison message）**：每次处理都会失败的消息，不跳过就会一直卡住它所在的分区。
- **死信主题（DLT, dead-letter topic）**：重试到上限仍失败的消息转存到这里，等人工或单独流程处理。
</small>

### 2.19 DNS 与负载均衡（GSLB、L4/L7、分层部署、客户端负载均衡） <a id="s2-19"></a> [↑ 目录](#toc)

> 来源：Grokking Modern SD 的 DNS 两节和负载均衡三节（「Introduction to Domain Name System」「How the Domain Name System Works」「Introduction to Load Balancers」「Global and Local Load Balancing」「Advanced Details of Load Balancers」）。图中编号对应下面的步骤。

![域名解析（1–4），再经过三层负载均衡（5–7），最后按路径分流（A、B）|800](img/28-dns-lb-tiers.svg)

**DNS 解析怎么走**
1. 客户端向本地解析器（resolver，ISP 或公共 DNS）发**一次递归查询（recursive query）**：只要最终 IP。
2–4. 解析器自己做**迭代查询（iterative query）**：问根服务器 → 得到 `.com` TLD 服务器的地址（referral）→ 问 TLD → 得到公司权威 DNS（authoritative DNS）的地址 → 问权威 DNS → 拿到 IP。根和 TLD **只给转介，不替你继续查**，这样中心设施的负载最小。名字从右往左解析。
- **记录类型**：A（主机名 → IPv4）、AAAA（→ IPv6）、CNAME（别名 → 规范名）、NS（域 → 权威 DNS 主机名）、MX（邮件服务器）。
- **每一层都缓存**（浏览器、OS、解析器）；即使域名没缓存，解析器也常缓存了 TLD / 权威服务器的地址，可以跳过根。
- **DNS 是最终一致的**：记录变更要等各层缓存的 TTL 过期才生效，从秒到天。
- **TTL 和故障切换**：TTL 越小，切到备用集群后用户受影响的时间越短（重视可用性的公司低到 **120 s**），代价是 DNS 查询更多。**要换 IP 前先把 TTL 调低**，等旧 TTL 过期后再换，并让旧 IP 在过渡期继续服务或转发。*"For fast failover I'd keep a low TTL, like 120 seconds, trading more DNS queries for at most a couple of minutes of stale routing — and I'd lower it ahead of any planned IP change."*
- **传输**：默认 UDP（无握手、快，失败就重发、常换一台服务器）；响应超过 512 字节或区域传送（zone transfer）走 TCP；隐私需求用 DoH / DoT。
- **规模**：13 个逻辑根服务器（A–M），由约 1,000 个副本实例承载。

**全局负载均衡（GSLB）：先选 region / DC**
- **DNS 轮询（round robin）**：每次返回多个 IP 并轮换顺序。两个问题：**大 ISP 缓存一个 IP，把它所有用户都送到同一台**（负载不均）；**检测不到故障**，TTL 过期前一直把挂掉的 IP 发出去。
- **更稳的 GSLB**：权威 DNS 按**解析器的 IP**（通常离用户近）+ 各 DC 的健康和容量返回最近的健康 DC（GeoDNS，如 Route 53、Cloudflare）；或用 **anycast**（同一个 IP 在多个地点宣告，网络路由把流量送到最近的点）；或用应用交付控制器（ADC）按实时健康转发。**每个 DC 的本地 LB 通过控制面连接持续向 GSLB 上报健康**，GSLB 据此按区域配置导流、自动切走故障区域。
- **为什么 DNS 不够、还要本地 LB**：512 字节放不下所有服务器 IP；客户端随机挑 IP 可能撞上忙的 DC；缓存和长 TTL 让故障恢复慢。

**本地负载均衡：在 DC 内选实例**
- 客户端连的是**虚拟 IP（VIP）**，LB 作为反向代理把请求分到后端池。LB 自身也要冗余（主备对或多实例），**不能成为单点**。
- **算法**：轮询；加权轮询（机器配置不同）；**最少连接（least connections）**（请求耗时差异大时最好用，长任务不会堆在一台）；最短响应时间（延迟敏感）；IP 哈希（会话粘性（session stickiness））；URL 哈希（不同路径到不同集群）。静态算法（轮询）简单但看不到实时负载；动态算法（最少连接）要交换状态，但能绕开过载和不健康的实例，实际效果更好。
- **有状态 vs 无状态 LB**：有状态 LB 记住“客户端 → 后端”映射，要在所有 LB 之间同步，限制扩展；无状态 LB 用**一致性哈希（consistent hashing）**算出后端，更快更轻，但扩缩容时映射会变。**最好把会话状态放到分布式缓存或 DB，让 LB 无状态。**
- **L4 vs L7**：L4 看 TCP/UDP，同一连接的所有包都送到同一后端，不看内容，快；L7 看 HTTP 头、URL、cookie，能按路径路由、终止 TLS（TLS termination）、限流、改写头，聪明但更耗 CPU。
- **大 DC 的分层部署**（图中 5–7）：第 0 层 DNS → **第 1 层 ECMP 路由器**（等价多路径，用 IP 哈希或轮询把流量分给多台 L4 LB，让 LB 层本身能横向扩）→ **第 2 层 L4 LB**（用一致性哈希保证同一连接一直落到同一台 L7 LB，扩缩容和故障时不断连）→ **第 3 层 L7 LB**（终止 TLS、做 HTTP 健康检查、按路径分流：A `/slides` → 幻灯片集群，B `/docs` → 文档集群）。应用服务器只管业务逻辑。
- **直接服务器返回（DSR, direct server return）**：响应不必原路穿过每一层 LB，可以由服务器直接回到出口路由器，省掉 LB 带宽（大响应如视频字节）。**但如果 TLS 在 L7 LB 终止，响应必须回到 L7 LB 加密**，所以 DSR 多用于非 HTTPS 流量。
- **实现形态**：硬件 LB（性能高、贵、锁定供应商）；软件 LB（如 HAProxy / NGINX，便宜、可编程，用便宜的影子实例做 HA）；云 LB（按用量计费，GSLB 能力强）；服务之间还可以用客户端负载均衡（client-side load balancing），见下面[客户端负载均衡](#s2-19-client)。
- **健康检查的坑**：探测太频繁、或者实例刚恢复就把全部流量切回去，会把恢复中的服务再次打挂 → 健康检查要有间隔和阈值，恢复的实例**慢启动（slow start）**逐步加权重（Grokking Modern SD「System Design Interview Trap」）。
- *"Two layers: GeoDNS or anycast picks a healthy region using health data each data center's load balancers report, then inside the region traffic goes ECMP routers, L4 balancers with consistent hashing for connection affinity, and L7 balancers that terminate TLS and route by path. I keep the balancers stateless by pushing session state into a cache, and use least-connections where request costs vary."*

**追问**：DNS 轮询为什么不够？（ISP 缓存导致不均 + 检测不到故障）· 会话粘性还是无状态？（状态放缓存，LB 无状态）· L4 还是 L7？（要按内容路由或终止 TLS 就要 L7）· LB 自己挂了？（VIP + 主备 / ECMP 后面多台）。

#### 客户端负载均衡（client-side load balancing）：P2C + aperture <a id="s2-19-client"></a> [↑ 目录](#toc)

> 来源：Grokking Modern SD「Client-side Load Balancer for Twitter」。Twitter 的实现是 Finagle 里的 deterministic aperture；同一思路也在 Netflix、Yelp、gRPC 客户端里用。

- **为什么不用中心 LB**：Twitter 从 Ruby on Rails 单体（monolith）拆成微服务（microservices），每个服务几百到几千个实例。服务之间的每次 RPC 都过一层中心负载均衡器（load balancer），它就成了吞吐瓶颈、额外一跳延迟和一个故障点。
- **做法**：负载均衡逻辑放进调用方的 RPC 库；后端实例向服务注册中心（service registry）注册，调用方从注册中心拿实例列表，**自己挑**发给哪个实例。好处：少一层硬件、少一跳、没有单一漏斗、没有中心排队。代价（课程没讲，面试要补）：每种语言都要一个客户端库，改策略要升级所有调用方；常见折中是 sidecar 代理（service mesh），逻辑仍在客户端一侧，但和业务代码解耦。
- **两层要分开均衡**：**请求（request）分布**（L7，每个请求发给谁）和**会话（session）分布**（L5，每个客户端和哪些实例保持连接）。会话不均，请求一定不均。
- **请求层：P2C（power of two random choices）**——每个请求随机挑两个实例，发给负载（在途请求数或延迟）低的那个。只多看一个，负载分布比“随机挑一个”好**指数级**，而且不需要全局协调。*"Pick two at random and send to the less loaded one — it's almost free and dramatically better than random."*
- **会话层四种方案**（每个客户端连多少、连哪些实例）：

| 方案 | 做法 | 可扩展 | 均匀 | 省连接 |
|---|---|---|---|---|
| 全连接（mesh） | 每个客户端连每个实例 | 否（几千 × 几千条连接 + 健康检查） | 是 | 否 |
| 随机 aperture | 每个客户端随机连一个子集，子集大小按负载动态调整 | 是 | **否**（有的实例被很多客户端选中，有的闲着） | 是 |
| 确定性 aperture（离散环） | 客户端和实例都按序号放到环上，每个客户端连顺时针接下来的 N 个（如 3 个）实例 | 是 | 弱：单个服务均匀，但**多个不同的调用方服务**打同一组后端时，各自的环叠在一起会出热点 | 是 |
| 确定性 aperture（连续环） | 客户端占环上一段连续区间，按区间和实例的**重叠比例**分配，可以只占某个实例的一部分；挑选时在区间内取两个坐标，用 P2C 按重叠比例加权 | 是 | 是 | 是（边界上可能多一条连接） |

- **确定性 aperture 的好处**：客户端之间几乎不用协调（只要知道自己的序号和总数）；客户端或实例数量变化时，只有少量连接要换，类似一致性哈希（consistent hashing），但它保证**每个实例分到的连接数相等**。
- *"At microservice scale a central load balancer is a throughput bottleneck and an extra hop, so each client balances itself: P2C picks the instance per request, and a deterministic aperture on a continuous ring decides which subset of instances each client keeps sessions to — fair, scalable, and stable when either side resizes."*
- **追问：什么时候还是要中心 LB？** 外部流量入口（要 TLS 终止、WAF、全局路由）和调用方不受你控制的时候（第三方客户端、浏览器）。客户端负载均衡只适合服务之间的内部 RPC。*"Client-side balancing is for internal RPC where we own the callers; the edge still needs a real load balancer."*

### 2.20 CDN：选边缘、回源、新鲜度 <a id="s2-20"></a> [↑ 目录](#toc)

> 来源：Grokking Modern SD 的 CDN 一章（「Introduction to a CDN」「Design of a CDN」「In-Depth Investigation of CDN: Part 1 / Part 2」「Evaluation of CDN's Design」）。本节是机制；“Design a CDN”这道题的答法见 §3.9 [#34](#sd-34)。

- **为什么需要**：只有一个源站（origin）有三个问题——延迟（2021-12 实测：美东到美西 RTT ~63 ms，美东到开普敦 ~226 ms；语音通话端到端要 < 150 ms）· 同一份字节给每个用户各发一遍，长路径要穿过多个 ISP、容易拥塞 · 单点。CDN 把内容放到离用户一跳的地方，源站只发一次。
- **组件**：路由系统（决定用户去哪个边缘）· scrubber（流量清洗服务器，检测到攻击时把 DDoS 流量和正常流量分开）· 边缘服务器（edge server；热数据放内存，冷数据放 SSD/HDD）· parent cache（上一层的区域缓存，挡住长尾回源）· distribution system（把内容推到各边缘）· 源站（事实来源）· 管理系统（延迟、丢包、负载、计费用量）。

![CDN：DNS 选边缘，未命中依次问上一层缓存和源站|800](img/31-cdn-request-flow.svg)

- **请求流程（对应图中编号）**：1. 用户解析域名，CDN 的权威 DNS 按位置、负载、缓存情况返回某个边缘的 IP；2. 请求（遭受攻击时先过 scrubber）到 PoP 内的负载均衡器，再到边缘服务器，命中就从内存或 SSD 返回；3. 未命中先问同一 PoP 的兄弟节点，再问 parent cache；4. 还未命中才回源。静态文件也可以由 distribution system 提前推到边缘（虚线）。
- **push vs pull**：push（源站主动推，适合很少变的静态资源：logo、商品图；副本多、可用性好，但内容常变时白推）· pull（第一次被请求时回源拉，按 TTL 缓存；适合动态、长尾、访问量大的内容，省存储）。真实 CDN 都是混合的。*"Push for static assets that rarely change, pull with a TTL for everything else."*
- **动态内容也能加速**：edge scripting（在边缘按用户位置、时间、第三方 API 生成内容）· 源站到边缘之间压缩 · ESI（Edge Side Includes：页面里标出动态片段，边缘把缓存的静态部分和回源拿到的动态片段拼起来）。视频用 DASH / HLS：manifest 列出各清晰度的分段地址，播放器按网速选。
- **“最近”的边缘 = 网络路径短、带宽大、负载低**，不一定是地理上最近。四种路由方式：

  | 方式 | 怎么做 | 取舍 |
  |---|---|---|
  | DNS 重定向（Akamai） | 权威 DNS 先按用户位置选 PoP，再在 PoP 内做负载均衡；第二步的记录用短 TTL | 控制细，负载变了能把用户挪走；但要不停更新 DNS，切换受 DNS 缓存拖累 |
  | Anycast | 所有边缘共用一个 IP，BGP 把请求送到网络上最近的那个 | 简单、攻击流量天然被分散；路由由网络决定，不看服务器负载 |
  | HTTP 302 | 源站返回 `Location` 指向 CDN 地址 | 最简单，多一次往返 |
  | 客户端自己选 | 给客户端一个候选列表 | 客户端没有全局信息，可能挑到忙的 |

- **新鲜度（一致性）四种手段**：定期轮询（每隔一个 TTR 回源检查；内容很少变时浪费带宽）· **TTL + 再验证**（过期后问源站有没有变，没变就续期——HTTP 的 `If-None-Match` / `304` 就是这个）· **租约（lease）**（源站承诺租期内一有变化就通知边缘，到期续租，消息最少；自适应租约按代理负载调租期长短）· purge API（必须立刻生效时主动清）。*"TTL with revalidation for most objects; a lease or an explicit purge for content that must update quickly."*
- **放在哪**：放进 ISP 网络内部（Akamai、Netflix：离用户一跳，适合电影这类不常变的大文件）vs 放在 IXP（互联网交换点）附近（Google：数据量大、变化快）。**Split TCP**：用户的 TCP 连接在附近边缘终止，边缘到中心机房走长期保持、大窗口的连接，省掉长距离的三次握手和慢启动（slow start）。
- **租 vs 自建**：商用 CDN 的风险是对方故障、某些地区覆盖差、共享 IP 因为别的客户的内容被封。自建私有 CDN（Netflix Open Connect：设备放进 ISP 和 IXP，不存用户数据，命中率接近 95%，control plane 在云上）前期贵、长期便宜、端到端可控，通常和商用 CDN 互为备份。
- **失败怎么办**：边缘挂了 → 心跳检测把它摘掉，同 PoP 的其他节点接流量；源站挂了 → 边缘继续返回过期缓存（serve stale），可用性优先。
- *"The CDN hit ratio is the key metric: every miss costs origin egress and a long round trip, which is why we add a parent tier for the long tail and keep the hot set in RAM."*

### 2.21 Blob / 对象存储：分块、元数据、垃圾回收 <a id="s2-21"></a> [↑ 目录](#toc)

> 来源：Grokking Modern SD「System Design: A Blob Store」「Design of a Blob Store」「Design Considerations of a Blob Store」「Evaluation of a Blob Store's Design」。本节是机制；“Design S3”这道题的答法和流程图见 §3.9 [#33](#sd-33)。

- **是什么**：存图片、视频、备份这类非结构化大对象；命名空间是扁平的（账户 → 容器（container）→ blob，容器不能嵌套）；**一次写、多次读**；blob 不可变，更新 = 上传一个新版本。S3、Google Cloud Storage、Azure Blob 都是这一类。KV 存储的值只放 KB 到 MB 级，大对象放 blob 存储、值里只存引用（Grokking Modern SD「System Design: The Key-Value Store」）。
- **分块（chunking）**：上传的数据切成固定大小的块（例如 64 MB），分散到多个数据节点（data node）；元数据记录“这个 blob 由哪些块组成、每块在哪几台节点上”。块越小，元数据越多、manager node 越忙；块越大，碎片越多、I/O 越差。blob 大小不是块大小的整数倍时最后一块不满，所以元数据还要存 blob 的总大小。
- **三层元数据，各按自己的 ID 分片**：账户 → 容器列表（按 account_ID）· 容器 → blob 列表（按 container_ID）· blob → 块列表和块位置（按 blob_ID）。所有 ID 由唯一 ID 生成器发。
- **数据按完整路径做范围分区（range partitioning）**：key = account + container + blob，同一用户的 blob 落在同一个分区，“列出我的文件”只扫一个分区；按 blob ID 随机散列会把列表查询变成全局扫描。
- **列表分页**：按前缀列，结果超过一页就带一个 continuation token，客户端拿着它取下一页。排序必须靠写入时就建好的索引，不能在请求时对上亿条排序。用户可以给 blob 打 key-value 标签（上传日期、媒体类型），由索引服务建可搜索的索引。
- **副本放三个地方**：同一 DC（防磁盘、机架坏）· 同 region 的另一个 DC（防机房级灾难）· 另一个 region（防区域级灾难）。集群内同步复制（写在关键路径上，换强一致和耐久性），跨 region 异步复制。**课程前后矛盾**：设计考量一节说每块三份，评估一节又说每个 blob 四份；面试说“默认三份，按耐久性目标调整”。
- **删除 = 墓碑（tombstone）+ 垃圾回收（garbage collection）**：同步删掉所有块的所有副本太慢 → 只在元数据里标记 DELETED，对外立刻不可见并返回成功，后台 GC 再清理元数据和块。代价是空间晚一点才回收；好处是删除快，也方便支持“保留期内可恢复”。
- **按偏移量读（流式 / Range 读）**：块序号 = floor(offset / 块大小)，块内位置 = offset mod 块大小。例：64 MB 一块、offset = 100 MB → 第 2 块（下标 1）里的第 36 MB。读到块的末尾就用同样方法取下一块。
- **缓存三处**：客户端缓存块位置（下次直接找数据节点）· 前端缓存分区表 · manager node 缓存热点块；公开 blob 交给 CDN 按 `Cache-Control` 的 TTL 缓存。
- **冷热分层与生命周期**（以 Azure 为例）：Hot（常访问）→ Cool（很少访问，至少存 30 天）→ Archive（极少访问，至少存 180 天，读取延迟不定）。生命周期规则按年龄或不活跃自动降层、到期删除，可以只对某个容器或前缀生效。
- **为什么消息系统不把消息存进 blob 存储**：blob 存储为大对象优化，小读小写效率差（跨区域复制更差）；消息应该存在 broker 本地磁盘上顺序追加（Grokking Modern SD「Design of a Pub-Sub System」）。
- *"I'd chunk blobs into fixed-size pieces on data nodes, keep the chunk map in metadata partitioned by account and container so listing stays on one partition, replicate each chunk three ways — rack, data center, region — and make deletes a tombstone that a garbage collector reclaims later."*

### 2.22 通信方式与故障模型（RPC、推送协议、fail-stop → Byzantine） <a id="s2-22"></a> [↑ 目录](#toc)

> 来源：Grokking Modern SD「Network Abstractions: Remote Procedure Calls」「The Spectrum of Failure Models」「Fault Tolerance」「System Design Primer」「Key Concepts…」「Best Practices for Achieving Low Latency」。

**RPC（remote procedure call，远程过程调用）**
- 让调用远程函数看起来像本地调用：客户端 stub 把参数**编组（marshalling）**成标准格式 → RPC runtime 发出并等待 → 服务端 runtime 收到交给服务端 stub → 解组后本地调用 → 结果原路返回。runtime 负责传输、重传、确认、加密。
- **网络失败不能被抽象掉**：本地调用不会“超时但其实执行了”，远程调用会。所以超时、重试、幂等必须由应用层决定（§2.10）。*"Internal calls use gRPC for performance and typed contracts, but I still set explicit timeouts and idempotent retries at the application level, because a remote call can fail in ways a local call can't."*
- **gRPC** = HTTP/2 + Protocol Buffers：多路复用、双向流、多语言、强类型契约；代价是学习曲线和工具链（浏览器直连需要代理）。

**按调用方选协议**

| 场景 | 选 | 理由 |
|---|---|---|
| 公开 API、简单 CRUD | REST（HTTP） | 无状态、通用、好缓存；可能多取或少取数据 |
| 移动端要拼多个来源的嵌套数据、网络慢 | GraphQL | 客户端只取需要的字段；代价是缓存更难、学习曲线 |
| 服务间内部调用 | gRPC | 低延迟、流式、强类型 |
| 服务器单向推送（feed、通知、配置更新） | SSE（server-sent events） | 一条长连接，只有服务器发；客户端发消息要另走 HTTP |
| 双向实时（聊天、协同编辑） | WebSocket | 一条 TCP 上全双工，任一方随时发 |
| 长连接不可用时的兜底 | 长轮询（long polling） | 服务器挂住请求直到有数据，客户端收到后立刻再发 |
| 实时游戏、语音视频 | UDP / QUIC | 不等重传；QUIC 建连快 |
| 低带宽设备遥测 | MQTT | 轻量发布订阅（车辆、IoT） |

- 短轮询（short polling）：客户端反复请求，没数据就返回空——最浪费，只在频率很低时用。
- **HTTP/2 多路复用**：一个连接并发多个请求（页面同时取图片、详情、样式），解决 HTTP/1.1 的队头阻塞（head-of-line blocking）。HTTP/1.1 vs HTTP/2 是常见追问。
- *"For server push I'd use SSE if traffic is one-way, like feeds and notifications, and WebSockets if both sides send, like chat; long polling is the fallback when persistent connections aren't available."*

**故障模型（failure models），从易到难**

| 模型 | 表现 | 设计含义 |
|---|---|---|
| Fail-stop | 节点永久停止，**其他节点能可靠发现** | 最简单：直接切走 |
| Crash | 节点静默停止，**别人发现不了** | 要靠心跳 + 超时去猜（§2.13） |
| Omission（遗漏） | 收不到请求或发不出响应 | 重试 + 幂等 |
| Temporal（时序） | 结果正确但**太晚**（算法慢、时钟不同步） | 超时后它可能还会完成 → 要 fencing |
| Byzantine（拜占庭） | 任意行为：乱发消息、错误结果（bug 或恶意） | 最难；一般业务系统不防，区块链和高安全系统才防 |

- **把“慢”当成“挂”会出事**：超时后你切走了，原节点稍后照样完成写入 → 重复或冲突。切换时要撤销旧节点的租约、用 fencing token 让存储拒绝旧主的写，或者让操作幂等。 *"A slow node isn't a dead node: if I time it out and fail over, it may still complete the write, so the failover path must fence the old node or be idempotent."*

**容错（fault tolerance）的几种做法**
- **故障切换的冷热**：热备（hot failover，备机一直在跑，切换几乎零停机）vs 温 / 冷备（用时才启动，有延迟但省资源）——和 §2.15 的 DR 四档对应。
- **前向恢复 vs 后向恢复**：前向 = 识别并修正错误状态继续跑（异常处理）；后向 = 回到故障前的稳定状态（检查点）。
- **检查点（checkpointing）必须是“一致的一组”**：各进程定期把状态存到稳定存储，挂了从最近的检查点恢复。如果各进程**不协调地**存检查点，可能出现“接收方记录了收到某消息、发送方却没记录发过”的**孤儿消息（orphan message）**，回滚到这组检查点会得到不可能的状态。所以恢复要回到一组**一致的检查点**（流处理里的 Flink checkpoint 就是协调好的一致快照，§3.12）。*"Long-running jobs checkpoint progress so a crashed worker resumes from the last consistent checkpoint instead of starting over."*

**追问**：为什么内部用 gRPC 不用 REST？· SSE 和 WebSocket 怎么选？· 节点超时了就一定挂了吗？· 检查点为什么要协调？

### 2.23 AI 组件当积木（AI building blocks） <a id="s2-23"></a> [↑ 目录](#toc)

> 来源：Grokking Modern SD 的 7 节 AI building blocks（「Models as Components in a System」到「Evaluating and Protecting AI Features」）+ 4 道 AI 原生设计题（ChatGPT、AI/ML 数据基础设施、LLM 客服 bot、AI 代码助手），2026-12 读。RAG、agent、语义缓存（semantic cache）、guardrails 的机制已在 [06](https://github.com/whicter/AI-Learning-Notes/blob/main/ai_system_design/06-ai-system-design.md) 展开，这里只留经典 SD 轮里会被追问的部分：输出契约、打分流水线、token 预算、按 token 定容、上线闸门。

**① 模型是一个组件：先定输出契约，再选基础设施**（「Models as Components in a System」）
- **四种输出，四种处理方式**：预测（prediction，送餐 35 分钟、欺诈分 0.92）→ 喂给业务规则，不直接给用户看；分类（classification）→ 概率 + 阈值决定路由；排序（ranking）→ 还要叠加库存、广告位、地区可售等产品规则；生成内容（generated content）→ 用户直接读，验证要求最高（schema 校验、内容过滤、空或跑题时的兜底）。
- **执行方式按“决策点”选，不按产品选**：同步（结账时风控打分；模型慢或挂 = 请求慢或挂）/ 异步（上传文档后排队做摘要）/ 预计算（夜间算好推荐放缓存；峰值时便宜，但输入变了就旧）。同一个客服产品可以同步流式生成回复草稿，同时夜间预计算工单标签。
- **在哪跑**：托管 endpoint（上线快、运维少，规模大了贵、控制少）· 自托管（延迟可控、量大时便宜，运维重）· 端上（隐私好、离线可用，模型小）。
- **两类失败，两条兜底链**：
  - 答错 / 不确定（模型健康但输出不可靠）→ 置信度阈值，落到规则或人审（欺诈分在边界附近 → 人工复核；生成内容没过校验 → 拒绝）。
  - 没答（超时、发布失败、宕机）→ 备用的小模型或旧模型 → 上次的缓存结果（昨天的推荐）→ 优雅降级（支付多加一步验证、商品页隐藏 AI 区块）。**兜底不能依赖同一个模型。**
- *"I treat the model as a component with an output contract. A fraud score feeds approve, review or decline; generated text needs schema checks and filters. I pick sync, async or precomputed per decision point, and I design separate fallbacks for wrong answers and for missing answers."*

**② 打分流水线：ranking / prediction / classification**（「Ranking, Prediction, and Classification Pipelines」）
- **feed 排序请求路径（约 150 ms，从百万条里挑几十条）**：请求上下文（用户、设备、地区、会话）→ **候选生成**（便宜信号：关注、粗粒度 embedding、热门池，百万 → 几百，追求召回（recall），没召回的后面排不到）→ **资格过滤**（屏蔽、年龄限制、已删除、地区不可用、两个来源的重复）→ **特征查询**（按用户、按 item、按用户×item）→ ranker 打分 → reranker 按多样性、新鲜度调整。检索或特征存储超时 → 返回缓存的热门内容。原则：**便宜的计算铺得广，贵的计算用得窄。**
- **特征三种新鲜度**：批量（7 天观看历史，便宜稳定但旧）· 流式（最近 5 分钟点击、最近失败的支付尝试，需要低延迟写的事件管道）· 请求时（设备、当前查询，最新但只描述这一次）。每个特征写明可接受的过期时间：7 天偏好每小时更新就够，欺诈计数要秒级。
- **离线 + 在线特征存储（feature store）**：离线存历史值用于训练和复现，在线存最新值用于毫秒级查询。**同一个特征定义、同一条计算管道写两个存储**，否则就是训练-线上不一致（training-serving skew）。课程测验的例子：`avg_spend_30d` 一个 Spark 批任务算一份、一个老的 Flink 流任务算一份，两个值不一样 —— 绕过了 feature store。
- **按时间点正确（point-in-time correctness）**：周二 14:00 的训练样本只能用当时已有的特征；用了周三的聚合就是把未来信息泄露（leakage）进训练，离线指标虚高。
- **预计算 vs 在线打分**：慢变化的（夜间流失风险分）预计算，延迟稳定但新用户 / 新 item 要等下一批（冷启动（cold start））；依赖请求上下文的（送餐 ETA：距离、路况、餐厅负载）在线算，超时回退到历史均值。常见最优是混合：预计算候选和先验分，在线对小集合重排。
- **阈值是政策，不是模型**：欺诈分 p∈[0,1]，三档：p < 0.20 放行；0.20 ≤ p < 0.70 加验证；p ≥ 0.70 拦截。改容忍度不用重训，但**每个新模型版本的分数分布会变，阈值要重新校准**。假阳性（误拦正常交易）和假阴性（漏掉欺诈，业务承担损失）的代价要说出来。
- **标签又慢又偏**：拒付（chargeback）几周到几个月后才到，先用人审结论当代理标签；被拦截的交易永远看不到“到底是不是欺诈”，所以“加验证”那一档的人审结果最有价值。上线：shadow（对比延迟和分数分布）→ canary → 扩量，保留上一版模型以便回滚。新鲜度 bug 和阈值错误先表现为产品症状（feed 变旧、误拦变多），服务日志里没有报错。
- *"For fraud, the model emits a score and a separate policy maps bands — allow under 0.2, verify up to 0.7, block above. Thresholds move without retraining, but I re-calibrate them for every model version, and the reviewer outcomes in the verify band are my least biased labels."*

**③ 一次 LLM 请求的 token 预算**（「Tokens, Context Windows, and Generation」）
- **预算由应用负责，不是模型**：32k 窗口的例子 = 系统提示 1k + 用户消息 0.5k + 历史 10k + 检索 18.5k + 预留输出 2k。实际要留余量，并用模型自己的 tokenizer 计数（按字符数估只是粗略值）。
- **超了怎么办按固定顺序**：① 先预留输出 token ② 给检索设上限 ③ 放最有用的最近几轮 ④ 更早的轮次做摘要 ⑤ 还超就丢低价值上下文。让超大请求被“明确地裁剪或拒绝”，而不是随机失败。
- **存下来的历史 ≠ 发出去的上下文**：数据库存全部消息（审计、分析）；每次请求由 request builder 在预算内挑选。这也是隐私边界：存什么和发给模型 provider 什么是两个决定。
- **延迟 ≈ TTFT + 输出 token 数 × 每 token 解码时间**：长 prompt 拉长 prefill → 首 token 慢；长回答拉长 decode。流式输出只改善感知延迟，不缩短 TTFT；用户离开时取消生成能省下剩余 decode（已花的 prefill 收不回）；前缀缓存（prefix caching）要求稳定内容放前面、每次变化的放后面。
- *"The context window is a budget the application owns: reserve output first, cap retrieval, keep recent turns, summarize older ones. A long prompt hurts time-to-first-token; a long answer hurts decode time."*

**④ 检索与 RAG：06 没细讲的几条**（「Embeddings and Retrieval」「Retrieval-Augmented Generation」）
- **过滤放在检索前还是后**：前过滤（pre-filtering）每个候选槽位都有用，但需要按过滤条件分区或支持过滤的索引，过滤条件很严时部分 ANN 索引会变慢；后过滤简单但浪费槽位 —— 取回 50 条、只有 8 条过了权限检查，reranker 只剩 8 条可选，相关又合规的文档可能根本没被取回。按过滤条件的选择性决定。
- **embedding 要版本化**：v1 文档向量和 v2 查询向量之间的距离没有意义（同一家 provider 也一样）。每个 chunk 记录 embedding 模型版本；迁移用影子索引（shadow index，建第二个索引、对比质量再切）、离线全量重算、或按热度增量迁移（新索引没建完前继续用旧的）。
- **embedding 服务挂了 → 退到只用关键词检索**，并在日志和指标里标出当前检索模式（相关性变了，要看得出来）。
- **RAG 的版本元数据**：chunk ID 包含文档 ID + 版本；没有版本元数据就答不了“最新的报销上限是多少”，也没法在重新导入时替换正确的 chunk。旧版本要么删除，要么标记为 superseded 并在检索时只取最新。**先授权、再检索**（HR 案件记录根本不进候选集）。
- **固定流水线优先，agent 次之**：每多一步 agent 循环就多一次推理调用，延迟和成本相乘；只有“下一步取决于上一步结果”时才用 agent。退款这类有副作用的工具调用要带幂等键，并在风险阈值以上走人工审批（agent 循环的细节见 06 §2.3）。

**⑤ 模型服务按 token 定容**（「Serving Models within Latency and Cost Budgets」）
- **算例**：7B 模型，平均 20 req/s、突发 60 req/s，每次 1,500 输入 + 200 输出 token，目标 p95 TTFT 700 ms、p95 总时长 4 s。稳态 = 30,000 prefill token/s + 4,000 decode token/s。假设单 GPU 在这个目标下能做约 10,000 prefill token/s、约 1,500 decode token/s（批处理后）→ prefill 3.0 张 + decode ≈ 2.7 张 = 5.7 → 至少 6 张，加 25% 余量 ≈ **8 张 GPU**。decode 处理的 token 只有 prefill 的 1/8，却要几乎一样多的 GPU —— **输出长度决定服务成本**。3 倍突发全部不排队要约 17 张，所以短突发靠队列 + 准入控制（admission control）吸收。单卡速率是示意值，面试时说明假设。
- **KV cache 往往比算力先成为并发上限**：随序列长度、批大小、同时在线的会话数增长；7B 级模型一个 32k token 的对话就可能要几 GB。内存不够时服务端会驱逐会话，被驱逐的请求要重算。量化（8 位 / 4 位权重）腾出显存给 KV cache 和更大的批，质量损失要用 eval 验证。
- **批处理**：静态批处理（一批一起跑完）vs 连续批处理（continuous batching，每个 decode 步重新调度，完成的离开、新的加入）。批窗口 10 ms 几乎不增加延迟，100 ms 利用率更高但可能让 TTFT 超标；聊天类用短窗口。
- **两种缓存**：响应缓存（完整 prompt → 完整答案，在 API 层查，只对重复问题有用）；前缀缓存（共享前缀的 KV 状态，在 worker 上，要求同一模型、**token 级完全相同**的前缀 —— 多一个空格就不命中，语义相近也不命中）。所以路由要考虑会话 / 前缀亲和（prefix-aware routing），同时打散会话防止热点副本。
- **过载的顺序**：每个 worker 的队列先变长 → TTFT 上升 → 触发准入阈值（最大队列深度、显存上限），新请求被拒、延后或改路由 → 超时，客户端重试。控制手段：有上限的重试（带 jitter，每次重试都是真实算力）、能传到 worker 的取消（客户端断开就停止解码、释放显存）、降级模式（小模型、更低的输出上限、部分结果）。自动扩容（autoscaling）只对持续的队列增长起作用，路径上的控制先生效。
- *"I size LLM serving in tokens, not requests: 20 requests a second at 1,500 in and 200 out is 30K prefill and 4K decode tokens a second — about six GPUs, eight with headroom, and decode costs nearly as much as prefill. Bursts go to queues with admission control on queue depth and KV-cache memory."*

**⑥ 上线闸门：能量化的“可以上线”**（「Evaluating and Protecting AI Features」）
- **指标对准用户会注意到的失败**：检索看 recall@5；回答看“正确且有检索证据支持”（groundedness，人审或按人工标注校准过的 LLM judge）；排序看 NDCG@k、MRR；分类看 precision/recall（哪种错更伤人）；运维看 p95 延迟、token 用量、每请求成本、兜底率。正确但 p95 要 8 s，或四分之一请求走兜底 —— 不能上线。
- **评测集固定且版本化**，覆盖正常、边界（文档稀少、措辞模糊、接近上下文上限）、失败（正确行为是拒答的权限敏感问题）、对抗（藏在内容里的恶意指令）。200 条的评测集上 1–2 个点的提升可能只是噪声，要报置信区间。先跑基线（现有关键词搜索或规则 FAQ），证明 AI 的延迟和成本值得。
- **数字化的上线标准，事先批准**：例如 groundedness ≥ 0.85、p95 ≤ 2 s、每请求 ≤ $0.03、兜底率 ≤ 8%、越权检索 = 0。版本化整套配置（模型 ID、prompt 版本、检索参数、reranker、阈值）；内部用户 → 5% → 全量，每一步对照阈值，任何一项越线就回滚到上一版配置，安全类越线立即回滚。上线后持续抽样生产流量、定期重跑评测（用户行为、文档、provider 模型都会漂移）。
- **授权由代码保证，不交给模型**；多租户隔离覆盖存储与检索范围、会话记忆、工具调用三处。**缓存 key 只用问题文本会把一个租户的答案泄露给另一个租户** → 缓存 key 要包含授权范围（permission-aware caching）。
- *"I'd gate launch on a versioned eval set beating a keyword-search baseline, plus numeric limits agreed in advance — say groundedness at least 0.85, p95 under 2 seconds, under three cents a request, fallback under 8%, zero unauthorized retrievals — and roll back the whole versioned config on any breach."*

**⑦ 四道 AI 原生设计题速记**
- **ChatGPT 类对话系统**（「System Design: ChatGPT System」「Design of a ChatGPT System」）：1.5B 请求/天 ≈ 17K RPS，入 ~278 Mbps、出 ~694 Mbps，Web 层很便宜，容量规划在 GPU 推理层。权重大小 = 参数量 × 每参数字节：3B 参数 FP16 ≈ 6 GB，要整体放进显存，大模型要跨多卡切分。**精确匹配缓存对 LLM 几乎没用** → 语义缓存（prompt embedding + ANN + 相似度阈值），和精确缓存混用（语义缓存的坑见 06 §2.8）。**内容审核放在生成之后**（违规的是模型输出；输入过滤可以再加）。计费按 token 用量从使用日志算，计费和日志走 pub-sub，不在响应路径上。
- **LLM 客服 bot**（「Design of an LLM-Powered Customer Support Bot」）：**按成本分层路由**——简单 FAQ（营业时间、退货政策）→ 小的微调模型，< 200 ms；中等（设备不充电排障）→ 大模型 + RAG，500 ms–1 s；复杂 / 敏感（争议扣款、要求找经理）→ 大模型 + RAG + 转人工，1–3 s。先只记录分类结果两周、验证分类器后再启用路由。知识新鲜度靠**导入管道在文档变化时重新切块、重新 embedding**，不靠重训模型。置信度低于阈值就带完整对话转人工；阈值太低淹没坐席、太高用户永远找不到人，每周校准。函数调用（查订单、发起退款）走结构化工具调用。目标：2–3 s 响应、99.9% 可用。
- **AI 代码助手**（「System Design of an AI-Powered Code Assistant」）：行内补全首 token < 300 ms → IDE 端先按 BM25 / Jaccard 给上下文片段排序并截断（整文件发过去既超窗口又慢）；客户端 debounce 150–200 ms；后端先查以**组装后 prompt 的哈希**为 key 的 Redis 缓存（命中率 10–20% 就能明显减少 GPU 用量），未命中再进 GPU 集群（vLLM 类框架做批处理和 KV cache 优化），SSE 流式返回。**推理失败或超时就返回空建议，IDE 永远不弹错误。** 接受 / 拒绝 / 修改的反馈 fire-and-forget 进 Kafka → 列式存储，按模型版本算接受率和“建议 vs 最终代码”的编辑距离，驱动微调和回滚（模型注册表记录版本、量化级别、部署状态）。注意评审瓶颈：AI 让代码产出变快，团队评审跟不上，所以看接受率和下游质量，不看原始产出量。
- **AI/ML 数据基础设施**（「High-Level / Detailed Design of Scalable Data Infrastructure for AI/ML」）：五层 = 采集 → 原始数据湖 → 处理 → 处理后存储 + feature store → 模型服务。原始区**不可变、读时定 schema（schema-on-read）**，保留原貌以便重算和合规；处理区写时定 schema（schema-on-write）、列式 Parquet、hive 式分区（`year=…/month=…`）支持分区裁剪（partition pruning），用支持 ACID 和 time travel 的表格式。**采集处用 schema registry 拒收不兼容的记录**（移动端、业务库、第三方 API 的 schema 漂移是常见事故），每个数据集流向下游前过数据质量检查（如 Great Expectations）；每条数据带时间戳、Kafka offset、批次 ID 以便追溯血缘（lineage）。估算：原始 1.5 TB/天 → 加上转换（2.5×）和特征（0.5×）≈ 6 TB/天 ≈ 2.2 PB/年（未计副本和版本）；Kafka 峰值 53 MB/s ÷ 每节点约 10 MB/s ≈ 6 个节点；在线特征服务 15K RPS ÷ 500 ≈ 30 台。
- 经典题里的 AI 功能（Calendar 自然语言约会、Metrics 事故分析、Docs 写作助手）共用同一个模式：**模型只产出结构化意图或只读分析，确定性代码负责授权、校验和写入，模型挂了核心功能照常工作。** 见 [#14](#sd-14)、[#29](#sd-29)、[#39](#sd-39)。

### 2.24 可用性与容量规划 <a id="s2-24"></a> [↑ 目录](#toc)

> 来源：课程补充（无状态层定容、配额、每单成本）；Grokking Modern SD「Availability」「Reliability」「Maintainability」「Scalable Systems 101」「How Amazon Scales for Prime Day」「The Reality Is More Complicated」「Best Practices for Achieving Low Latency」。估算本身（常用数、80/20 峰值、带宽、存储）见 [§2.14](#s2-14)。

**要点**
- 定容从**实测单机容量**出发，每个数带单位、标明是假设还是实测；冗余说清防的是“丢一台”还是“丢一个 AZ”。
- 更多无状态实例不解决共享依赖的上限；**配额（quota）**是被忽略的容量风险。
- 几个 9 = 停机预算：4 个 9 每月约 4 分钟，恢复必须自动化；串行依赖的可用性相乘。
- 可用性 ≈ MTBF / (MTBF + MTTR)，最便宜的是压低 MTTR。
- 自动扩容（autoscaling）按层选信号；大促要“预测 + 反应”两手；某个维度涨 10 倍就重新设计。

**无状态（stateless）层定容（最容易算错的是冗余（redundancy））**

![定容：丢一台 = N+1；丢一个 AZ（2 个 AZ）= 每个 AZ 扛全量](img/03-capacity-az-n-plus-1.svg)

| 步骤 | 例子（虚构数） |
|---|---|
| 峰值 = 均值 × 峰值倍数 | 120 RPS × 10 = **1,200 RPS** |
| 单机容量用**实测值**并附条件（代表性请求组合、p95 ≤ 300 ms 时），不用厂商 benchmark | 80 RPS / 实例 |
| 乘目标利用率（utilization） | 80 × 70% = 56 RPS |
| 实例数 | ceil(1,200 / 56) = **22**；+20% 突发余量（headroom） → **27** |
| 防“丢一台”（实例级 N+1） | **28**，分布在 ≥ 2 个 AZ |
| 防“丢一个 AZ”（**AZ 级 N+1**） | 2 个 AZ 时剩下的那个要扛全部 → **每个 AZ 27 台 = 54**；3 个 AZ 时每个 AZ 要扛 1/2 → 约 1.5× |

- **Little 定律（Little's Law）**：在途请求数 L = 到达率 λ × 平均耗时 W。例：2,000 RPS × 200 ms = **约 400 个在途请求** → 用来定连接池和实例数。目标利用率留在 **50–70%**，给突发留余量。
- **启动时间决定基线（baseline）**：新实例要拉镜像、初始化、过健康检查、注册到 LB；如果要几分钟，突发流量先到 → 必须**预热（pre-warming）**或按计划提前扩容（scale-out）。扩容粒度大（一次加一台大机器）既会过冲又会慢。
- 需求变了，按这个顺序重算：需求形态 → 实测容量 → 利用率目标 → 冗余要求 → 启动延迟 → 扩容粒度。
- **更多无状态实例不解决共享依赖（shared dependency）的上限**：先找第一个瓶颈（DB 写/锁、热 key、缓存击穿（cache stampede）、第三方限流（rate limiting）、broker 上限），说出要看的指标。隐藏状态（内存 session、本地磁盘上传、长连接（persistent connections））会让负载均衡分不匀、自动扩容失效。函数计算会**瞬间创建大量连接**，最先打满的往往是 DB / 第三方的连接上限。
- **配额是被忽略的容量风险**：代码健康但扩容卡住，先怀疑 provider 配额——区域 CPU 核数/实例族、LB 数、**IP 地址池**、函数并发/突发上限。配额有作用域（账号/项目、region），**生产 region 的配额可能比开发 region 小**。做法：上线前查清配额名和作用域 → 提前申请提额并当成上线依赖跟踪 → 容量压测验证能拉起峰值规模；提额来不及 → 预置容量（贵）或多 region 预案（复杂）。*"Before I trust autoscaling, I'd check the regional compute, load-balancer and IP quotas for this account — and if they can't be raised in time, pre-provision."* AI 场景下对应的是模型 provider 的 token / 请求配额（[06 §1.5、§2.8](https://github.com/whicter/AI-Learning-Notes/blob/main/ai_system_design/06-ai-system-design.md)）。
- **成本按业务单位讲**：**每完成一单的成本** = 月成本 / 完成订单数（分母是完成的订单，不是 page view 或支付尝试）。给**低 / 高两档**区间而不是一个数；敏感性最高的通常是：峰值倍数（决定预置容量）、**出网流量**、缓存命中率（hit ratio）、利用率、转化率（conversion rate）（转化率低时每单成本上升，哪怕基础设施用量不变）。计算器结果是“场景估算”，不是账单承诺。

**可用性与可靠性**

| 可用性 | 每年停机 | 每月停机 | 每周停机 |
|---|---|---|---|
| 99%（2 个 9） | 3.65 天 | 7.2 h | 1.68 h |
| 99.9%（3 个 9） | 8.76 h | 43.8 min | 10.1 min |
| 99.99%（4 个 9） | 52.6 min | 4.32 min | 1.01 min |
| 99.999%（5 个 9） | 5.26 min | 25.9 s | 6.05 s |

- **4 个 9 每月只有约 4 分钟**：任何需要人工介入的 failover 都已经超预算，恢复必须自动化。*"Four nines is about four minutes a month, so any manual failover step already blows the budget."*
- **比较 SLA 时看口径**：provider 可能把计划内维护、只影响部分客户的故障、攻击导致的停机排除在外。
- **串行依赖的可用性相乘**：一个请求要经过 5 个各 99.9% 的服务 ≈ 99.5%；所以关键路径上的同步依赖越少越好（Prime Day 一课：一次购买要扇出到库存、支付、物流、推荐，全部要一起扩、一起可用）。
- **可靠性 vs 可用性**：MTBF = （总时间 − 总停机）/ 故障次数（多久坏一次）；MTTR = 总修复时间 / 修复次数（坏了多久修好）。可用性 ≈ MTBF / (MTBF + MTTR)。**经常坏但几秒就恢复**的系统可用性可以很高、可靠性却很低；**很少坏但一修好几天**的系统可靠但不可用。提高可用性最便宜的通常是**压低 MTTR**（自动恢复、runbook、可观测性）。*"I'd invest in fast automated recovery: availability depends on MTTR as much as MTBF."*
- **延迟的业务代价**（引用公开数据）：Amazon 每慢 100 ms 约损失 1% 销售额；Google 搜索慢 500 ms 流量下降约 20%。用来解释“为什么要定 p99 预算并按跳分配”。*"Amazon measured roughly one percent of sales lost per hundred milliseconds, so I'd set a p99 budget and spend it hop by hop."*

**扩容与突发**
- **自动扩容按层选信号**：worker 按**队列深度 / 等待时间**扩；API 服务器按 **RPS + p95 延迟**扩；可预见的大促用**定时扩容**提前预热；用**阶梯扩容（step scaling）**防振荡；设最小 / 最大实例数，并在配额不足、region 故障时测试扩容。*"I'd autoscale workers on queue age and API servers on RPS plus p95, with min and max bounds and step scaling to avoid oscillation."*
- **大促要“预测 + 反应”两手**：2018 年 Prime Day 的教训（§2.17）——只靠反应式自动扩容会慢一拍，要按历史数据**提前定时扩容**，同时准备砍掉非核心功能保住下单。
- **突发流量**：水平扩展 + 溢出到公有云（cloud bursting）；但云也不是无限的——数据中心的并发资源往往被事先签的合同封顶，要提前谈。
- **数量级变 10 倍，通常要换设计**：按平均值（如“平均视频 5 分钟”）设计并保持水平扩展（horizontal scaling）没问题，但某个维度涨 10×，往往要重新设计；10× 和 100× 的成本点完全不同。*"I'll design for these averages and scale horizontally, but if any one of them grows ten times, I'd revisit the design, not just add machines."*

**追问**
- “多加一台就能扛 AZ 故障吧？”→ 错。*"Surviving a zone loss is a different requirement from surviving an instance loss — with two zones, each zone must carry the full peak."*
- “能不能做到 99.999%？”→ 这类数字是 SLA 或长期统计出来的，面试里不要拍一个几个 9，改讲**容错（fault tolerance）**：软件故障、单机故障、整个 DC 故障各怎么扛。*"Rather than promise five nines, let me show how the design survives a bad deploy, a server loss and a data-center loss — availability follows from that."*

---
## 3. 题库 <a id="s3"></a> [↑ 目录](#toc)

标 ★ 的题有完整拆解（3.1–3.8，以及 3.11 ID 生成器、3.12 Top-K、3.13 Tinder、3.14 Spotify、3.15 广播推送、3.16 YouTube、3.17 找酒店）；其余在 3.9（经典题，按模式分组）和 3.10（领域题）给关键点。建议顺序：先练领域相近题（自信、有真实例子），再补经典 C 端题（大厂高频，你的短板）。

| # | 题目 | 类型 | 优先级 |
|---|---|---|---|
| 1 | ★ Rate Limiter（分布式） | 经典 | 高 |
| 2 | ★ Notification System | 经典 | 高 |
| 3 | ★ Payment System & Ledger | 领域 | 最高 |
| 4 | ★ KYC / Identity Verification Platform | 领域（你的） | 最高 |
| 5 | ★ Workflow Orchestration / Distributed Job Scheduler | 领域/经典 | 最高 |
| 6 | ★ Webhook Delivery Platform | 领域 | 高 |
| 7 | ★ Feature Flag & Dynamic Config Platform | 领域 | 高 |
| 8 | ★ News Feed | 经典 | 高（Meta 必练） |
| 9 | URL Shortener | 经典 | 中（热身） |
| 10 | Chat / Messaging（WhatsApp/Slack） | 经典 | 高 |
| 11 | Distributed Cache | 经典 | 中 |
| 12 | Search Autocomplete / Typeahead | 经典 | 中 |
| 13 | File Storage & Sync（Dropbox） | 经典 | 中 |
| 14 | Metrics & Monitoring（Datadog） | 经典 | 中 |
| 15 | Ticketing / Booking（Ticketmaster） | 经典 | 高（并发库存 / concurrent inventory） |
| 16 | Distributed Key-Value Store | 经典 | 中 |
| 17 | Web Crawler | 经典 | 低 |
| 18 | Top-K / Leaderboard（完整版 [§3.12](#s3-12)） | 经典 | 中 |
| 19 | Fraud / Risk Rules Engine | 领域 | 高 |
| 20 | Audit Log Service | 领域 | 中 |
| 21 | Multi-tenant Compliance-as-a-Service | 领域 | 中 |
| 22 | Unique ID Generator（完整版 [§3.11](#s3-11)） | 领域 | 中 |
| 23 | Periodic Re-verification Scheduler（批量到期） | 领域（你的） | 高 |
| 24 | Large-scale ETL / Data Pipeline | 领域 | 中 |
| 25 | Inventory Management / Reservation | 领域 | 中 |
| 26 | Ad Click Aggregation（流式聚合） | 经典 | 中 |
| 27 | Proximity / Ride-hailing（Yelp、Uber） | 经典 | 中（地理索引 / geospatial index） |
| 28 | Video Streaming（YouTube；完整版 [§3.16](#s3-16)） | 经典 | 中 |
| 29 | Collaborative Editing（Google Docs） | 经典 | 中（OT/CRDT） |
| 30 | Year-in-Review / Spotify Wrapped（批量预计算） | 经典 | 中（批处理 + 尖峰读） |
| 31 | E-commerce at Peak（Prime Day / 大促） | 经典 | 中（容量 + 降级） |
| 32 | Distributed Message Queue / Pub-Sub | 经典 | 中 |
| 33 | Blob / Object Store（S3） | 经典 | 中 |
| 34 | CDN | 经典 | 低（多作为子系统被追问） |
| 35 | Distributed Search（倒排索引 + 分片检索） | 经典 | 中 |
| 36 | Distributed Logging | 经典 | 中 |
| 37 | Code Deployment System（CI/CD） | 经典 | 中 |
| 38 | Online Judge（LeetCode） | 经典 | 中（沙箱 + 队列） |
| 39 | Calendar（Google Calendar） | 经典 | 中（重复事件 + 同步） |
| 40 | Q&A Platform（Quora） | 经典 | 中（按数据分级的一致性、重复问题检测） |
| 41 | Maps Routing & ETA（Google Maps） | 经典 | 中（图分段 + 实时路况） |
| 42 | Photo Sharing（Instagram） | 经典 | 中（媒体存储 + Explore 推荐） |
| 43 | Like System（高并发点赞，[§3.9](#sd-43)） | 经典 | 中（热点计数） |
| 44 | ★ Hotel Search（Booking.com，[§3.17](#s3-17)） | 经典 | 中（两阶段查询 + 库存） |

---

### 3.1 ★ Distributed Rate Limiter <a id="s3-1"></a> [↑ 目录](#toc)

> **60 分钟讲法（60-minute talk track）**：面试时只主动讲这张表；下面的内容是被追问时的备用材料。时间按 [§1.3](#s1-3)。
>
> | 时间 | 讲什么 | Say it |
> |---|---|---|
> | 0–7′ 需求 | 按 user / API key / IP 限流，多条规则（每秒 + 每天），N 个网关实例。决定设计的数字：额外延迟 < 1–2 ms → 不能每次都精确全局计数 | *"The number that drives this is under two milliseconds of added latency, so exact global counting on every request is off the table."* |
> | 7–32′ 估算 + API + 主流程 | `allow(key, rule_id, cost)` → 429 + Retry-After；网关里的中间件 + 本地规则缓存 → Redis 集群（按 key 分片），Lua 脚本原子地补充并扣减 token | *"The gateway middleware checks a token bucket in Redis with one Lua script, so refill and consume are atomic."* |
> | 32–41′ 深挖 ① 精度 vs 延迟 | 风险：每次请求一次 Redis RTT。决定：网关小批量预领 token。放弃：每次请求都精确全局计数。代价：短时间会多放过几个请求，由下游承担。改的信号：要保护的是按次收费的下游 | *"Each gateway leases tokens in small batches. The cost is a few extra requests getting through; if this protects a paid downstream, I'd switch to exact counting."* |
> | 41–50′ 深挖 ② Redis 挂了 | 决定：入口限流 fail-open + 本地粗粒度兜底；出口限流（保护付费 vendor）fail-closed。放弃：一律 fail-closed（限流器挂了等于整个网关挂了）。代价：故障期间被刷的风险由我们自己承担 | *"Ingress limits fail open with a coarse local fallback; egress limits that protect a paid vendor fail closed. Who pays decides the direction."* |
> | 50–57′ 失败 + 不做什么 | 损失边界：fail-open 时最多放过多少（本地兜底的上限）。不做：全局精确的滑动窗口日志。指标：各规则拒绝率、Redis 延迟、fail-open 的时长 | *"I won't build an exact sliding log. I'd watch the deny rate per rule, Redis latency, and how long we've been failing open."* |
> | 57–60′ 总结 | 选了近似换延迟；fail 方向按谁承担代价来定 | *"Approximate counting for latency, and the failure direction set by who bears the cost."* |

**需求（requirements）**：按 user / API key / IP 限流（rate limiting）；多规则（每秒 + 每天）；分布式（N 个网关（gateway）实例）；延迟（latency） <1–2 ms 额外开销；限流服务挂了要**fail-open 还是 fail-closed** 必须明确。

**API**
```
allow(key, rule_id, cost=1) -> {allowed: bool, remaining, retry_after_ms}
HTTP: 429 + Retry-After + X-RateLimit-Remaining
```

**数据模型**：`rule(rule_id, scope, limit, window, algorithm)`；计数状态 `bucket:{rule}:{key} -> (tokens, last_refill_ts)` 存 Redis。

**架构**
```
Client → API Gateway (limiter middleware, local rules cache)
              │  Lua script (atomic refill+consume)
              ▼
        Redis Cluster (sharded by key)      Rules Service → push config
              │
        (async) metrics: allowed/denied per rule
```

**深挖（deep dive）**
- 算法：token bucket（允许突发，最常用）vs sliding window log（精确（exact）但耗内存）vs sliding window counter（近似（approximate）、省内存）。
- 原子性（atomicity）：Redis Lua 脚本里完成 refill + consume，避免 race。
- 性能：每次请求一次 Redis RTT；超高 QPS 时用**本地预取配额（quota）**（每个实例批量领取 token，牺牲精度换延迟）。
- 热 key（hot key）：单个大客户打爆一个 Redis 分片（sharding） → 本地限流前置 + key 拆分。
- 故障：Redis 不可用 → 通常 fail-open（保可用）+ 本地粗粒度兜底（fallback / safety net）；对**保护付费下游（downstream）**的场景应 fail-closed。

**Tradeoff 句**：*"Exact global accuracy costs a network round trip per request. For abuse protection, approximate is fine, so I'd let each gateway lease tokens in small batches."*

**Staff 扩展**
- 区分**入口限流**（保护自己）和**出口限流**（保护下游 vendor，必须集中/持久化（persisted））。
- 背压（backpressure）：有界队列（bounded queue） + 拒绝，让过载可见。

**课程补充**（Grokking Modern SD「Design of a Rate Limiter」「Rate Limiter Algorithms」）

- **五种算法对比**：

  | 算法 | 每个 key 存什么 | 突发 | 要记住的点 |
  |---|---|---|---|
  | token bucket | 2 个数（剩余 token、上次补充时间） | 允许，最多到桶容量 | 默认选。容量 C 和速率 R 难调。窗口边缘也会超：容量 3、每分钟补 3 个，第 1 分钟末攒满 3 个一次用完，1.33 分钟又补 1 个 → 0.66–1.33 分钟这 40 秒放行了 4 个 |
  | leaky bucket | 一个队列 + 固定流出速率 | 不允许，输出恒定 | 下游要恒定速率时用；突发会把队列塞满，新请求排很久 |
  | fixed window counter | 每个窗口 1 个计数 | 窗口交界处可到 2 倍 | 限 10 次/分钟：01:29 来 10 个、01:30 又 10 个 → 一分钟内放行 20 个 |
  | sliding window log | 每个请求一个时间戳（sorted set） | 精确 | 内存大，被拒的请求也要记 |
  | sliding window counter | 2 个计数（上个窗口、本窗口） | 近似平滑 | 估计值 = 上窗口数 × (窗口长 − 本窗口已过时间) / 窗口长 + 本窗口数。例：限 100 次/分钟，上一分钟 88、本分钟 12，进入本分钟 15 s → 88 × 45/60 + 12 = 66 + 12 = **78** < 100，放行。前提是上一个窗口的请求均匀分布 |

  - *"Token bucket is my default: two numbers per key and short bursts up to the bucket size. Fixed windows let twice the limit through at the boundary; the sliding window counter fixes that with two counters — 88 times 45 over 60 plus 12 is 78, under a limit of 100."*
- **组件拆分**：rule DB（服务 owner 配规则；例：Lyft 开源限流服务的 YAML 规则——`domain: messaging`、`message_type: marketing`、每天 5 条）→ rules retriever（后台进程，发现规则变了就刷新缓存）→ 进程内规则缓存 → client identifier builder（按 IP、登录 ID、API key 生成计数 key）→ decision-maker（跑算法）。超限返回 429；hard 节流直接拒，soft / elastic 节流可以放行或排队稍后处理（三种节流见 [§2.9](#s2-9)）。
- **为什么计数必须原子**：两个并发请求各自读到 3、各自写回 4 → 少计一次（竞态（race condition））；上面的 Lua 脚本就是为此，不用加锁。单个 key 太热时也可以用分片计数器（sharded counter），读的时候求和，读稍慢。
- **关键路径上先判、后记**：用缓存里的计数立刻决定放行，计数更新异步写回 → 最终一致，可能多放过几个请求。*"I decide from the cached count and update it off the critical path, accepting a few extra requests in exchange for no added latency."*
- **集中 vs 分散计数**：集中在一个 Redis / PostgreSQL 精确，但有网络延迟和锁竞争；每个限流节点本地计数快，但同步之前会短暂超限；在 LB 上开 sticky session 把同一个用户固定到一个节点能缓解，但牺牲容错和扩展性。

---

### 3.2 ★ Notification System（push / email / SMS / in-app） <a id="s3-2"></a> [↑ 目录](#toc)

> **60 分钟讲法（60-minute talk track）**：面试时只主动讲这张表；下面的内容是被追问时的备用材料。时间按 [§1.3](#s1-3)。
>
> | 时间 | 讲什么 | Say it |
> |---|---|---|
> | 0–7′ 需求 | 多渠道、偏好与退订、交易类 > 营销类、至少一次投递 + 去重 | *"At-least-once delivery with dedupe, and transactional messages must never wait behind marketing."* |
> | 7–12′ 估算 | 1,000 万条/天 ≈ 116 条/s，10 倍峰值 ≈ 1,160 条/s，provider 上限 500 条/s → 瓶颈在 provider，不在我们 | *"Peak is about 1,160 a second against a provider cap of 500, so the bottleneck is the provider, and adding workers won't help."* |
> | 12–32′ API + 主流程 | `POST /notifications` 带幂等键，持久化后返回 202；outbox → 高 / 批量两条优先级队列 → 各渠道 worker → provider；回调更新状态 | *"The API returns 202 once it's durably stored; an outbox feeds separate high-priority and bulk queues."* |
> | 32–41′ 深挖 ① 重复发送 | 风险：调用 provider 超时，可能已经发出。决定：API 幂等键 + worker 条件更新“已发送” + provider 自己的幂等键或投递回执。放弃：超时就直接重发。代价：多一次查询；偶尔重复由用户承担 | *"A provider timeout may already have sent it, so I check the delivery report or use the provider's idempotency key before retrying."* |
> | 41–50′ 深挖 ② 营销洪峰 | 决定：交易类、营销类分队列、分 worker 池，每个 provider 单独限流和熔断。放弃：一个队列按优先级排序（洪峰时仍会排队）。代价：营销类变慢，由营销团队承担。改的信号：交易类队列最老消息变老 | *"Separate pools mean a marketing blast slows marketing, not password resets."* |
> | 50–57′ 失败 + 不做什么 | 损失边界：provider 全挂时交易类切换备用 provider，营销类暂停。不做：exactly-once 投递。指标：最老消息的年龄、provider 错误率、重试量 | *"I won't promise exactly-once. I'd alert on the oldest message's age, provider error rate, and retry volume."* |
> | 57–60′ 总结 | 瓶颈在 provider；隔离优先级；重复可控、不可消除 | *"The provider is the bottleneck, priorities are isolated, and duplicates are bounded rather than impossible."* |

**需求**：多渠道（multi-channel）；模板（templates）与本地化（localization）；用户偏好（preferences）与退订（unsubscribe）；优先级（交易类 > 营销类）；**至少一次投递（at-least-once delivery） + 去重（dedupe）**；定时/批量发送；第三方 provider 限流（rate limiting）与故障切换（failover）。

**API**
```
POST /notifications {idempotency_key, user_id, template_id, params, channels?, priority, send_at?}
GET  /notifications/{id}/status
PUT  /users/{id}/preferences
```

**数据模型**：`notification(id, idempotency_key UNIQUE, user_id, template, status, created_at)`；`delivery_attempt(notification_id, channel, provider, status, attempt_no, provider_msg_id)`；`user_pref(user_id, channel, category, opted_in)`。

**架构**
```
Producers ─► Notification API ─► (dedupe on idempotency_key) ─► DB
                                     │
                                     ▼
                         Priority queues (high / bulk)
                                     │
              ┌──────────────┬───────┴───────┬──────────────┐
          Push worker    Email worker    SMS worker    In-app worker
              │               │               │
         APNs/FCM      Email providers   SMS providers (per-provider rate limit,
                                                         circuit breaker, failover)
                                     │
                     Provider callbacks (delivered/bounced) → status update
```

**深挖**
- 去重：API 层幂等键（idempotency key）唯一约束（unique constraint）；worker 层“已发送”状态条件更新（conditional update），防重复发。
- 优先级隔离（priority isolation）：交易类与营销类**分队列分 worker 池**，营销洪峰不饿死交易通知（批量与实时使用不同消费组（separate consumer groups）同理）。
- 外部 provider：每家独立限流和熔断（circuit breaking）；按 hash 或权重分流、故障切换（failover）。
- 定时发送：延迟队列（delay queue） / 按分钟分桶（bucketing）的调度表；避免整点惊群（thundering herd）加 jitter。
- 偏好/合规（compliance）：发送前最后一刻检查退订（不是入队时）。
- **课程补充（完整例子：通知服务）**（Grokking Modern SD「Guide to prepare…2027」）：
  - `POST /notifications`（带 `Idempotency-Key`）**在请求持久化之后**返回 `202 Accepted {id}`；`GET /notifications/{id}` 返回 `queued | sent | failed`。调用方只需要“已接受”，投递在后台。
  - 算术：1,000 万条/天 ≈ 116 条/s，10 倍峰值 ≈ 1,160 条/s，provider 上限 500 条/s → 瓶颈在 provider，加 worker 没用（选项见 §2.4）。
  - **DB 与队列之间的缝隙**用 outbox 封住；relay 可能重发 → worker 去重。
  - **API 幂等和 provider 调用是两回事**：调用 provider 超时可能已经发出 → 用 provider 的幂等支持，或查投递回执（delivery report）再决定。面试官最想听到的追问：*"What if the retry succeeds but the first attempt also did?"*
  - 运维：告警看**最老消息的年龄**、投递延迟、provider 错误率、重试量；多次失败进 DLQ，并有**安全的重发路径**。
  - *"The API returns 202 once the notification is durably stored; an outbox keeps the DB write and the queue publish from diverging, workers dedupe because the relay can publish twice, and the provider call carries its own idempotency key."*
- **百万人广播：10 分钟发完、不漏不重、不半夜吵醒人**（小红书「系统设计面试 百万用户推送怎么不丢不重？」（Chen，2026-11-24，视频）；完整解答见 [§3.15](#s3-15)；例子：你关注的比赛开始了，要通知 100 万人）：
  - **先问清“10 分钟”指什么**：是交给推送服务（APNs / FCM、短信和邮件供应商），还是用户真的收到（作者在笔记正文里提的）。算量：100 万条 / 10 分钟 ≈ 每秒 1,700 条。
  - **预处理层多做两件事**：查用户偏好，关掉这一类的不发；**查时区，半夜的压到早上再发**；再填模板。
  - **广播不能一个请求里带 100 万个用户**：fan-out 先把名单按批拆开，比如 1,000 人一批、每批一个独立任务，很多 worker 并行处理；一共 1,000 批，看完成了多少批就知道进度。
  - **幂等键 = 活动 ID + 用户 ID**：发之前查这个 ID 是不是已经发过（重试时“发成功了但确认丢了”会让用户收到两条）。队列一般只保证至少一次，去重必须自己做。
  - **两个运维开关**：第三方告诉你设备已失效（换手机、卸载 App）时及时清掉，不然每次都白发；再加一个**总开关**，发现内容发错了能在发到一半时紧急停下。
  - *"For a million-user broadcast I split the audience into batches of a thousand, one task each, so many workers run in parallel and progress is just batches done. The dedupe key is campaign ID plus user ID. Preprocessing drops opted-out users and holds night-time sends until morning, and there's a kill switch to stop a bad campaign halfway."*
- **实时事件通知：在线走长连接，离线走系统推送，先存后推**（小红书「System Design拆解 - Tinder如何配对通知」（Harold Z.，2026-11-26，视频）；完整解答见 [§3.13](#s3-13)；例子：5,000 万日活的约会 App，两人互相右滑后要让双方都知道）：
  - **为什么不让 App 轮询（polling）**：每隔几秒问一次“有新配对吗”，5,000 万用户里绝大部分回答是“没有”，服务器白忙；问得慢一点通知就晚；App 关了就根本不会再问，这条配对用户永远不知道。
  - **三种情况**：App 开着 → 服务器经 WebSocket 长连接直接推，马上弹出；App 关了 → 长连接已断，走 APNs / FCM（苹果、谷歌的推送服务），锁屏弹通知；推送没送到 → 配对在推送之前就已写进配对数据库，用户下次打开 App 时把错过的配对拉下来。
  - **配对服务只往 Kafka 发一个配对事件**，通知、聊天、分析服务各自消费，配对服务不直接调用它们。
  - 视频留的追问：几千万人同时在线，服务器怎么知道对方的长连接在哪一台机器上？答法见 [#10 Chat](#sd-10) 的连接注册表（user → WebSocket 服务器）。
  - *"Online users get a real-time push over WebSocket; offline users get APNs or FCM. The match is stored before any push, so a failed push loses nothing — the app pulls missed matches on next open. The match service only publishes an event to Kafka; notification, chat and analytics each consume it."*

**Staff 扩展**：送达率与延迟 SLO 分类别；模板版本化（template versioning）与审核；“通知”与“业务状态”解耦（decouple）——**邮件发送成功不代表任务状态正确**（你的第 14 章观点）；成本（SMS 昂贵）→ 渠道降级（graceful degradation）策略。

---

### 3.3 ★ Payment System & Ledger（最高优先，领域最近） <a id="s3-3"></a> [↑ 目录](#toc)

> **60 分钟讲法（60-minute talk track）**：面试时只主动讲这张表；下面的内容是被追问时的备用材料。时间按 [§1.3](#s1-3)。
>
> | 时间 | 讲什么 | Say it |
> |---|---|---|
> | 0–7′ 需求 | 付款 → PSP 扣款 → 记账 → 打款；不能重复扣、不能丢钱；对账。决定设计的不是吞吐，是正确性 | *"The hard part here isn't throughput, it's never charging twice and never losing money."* |
> | 7–12′ 估算 | 5,000 万笔/天，峰值约 1,400 TPS；峰值 10,000 笔/秒 × 0.1% 超时 = 每秒 10 笔可能被重复扣 | *"Even a 0.1% timeout rate at 10,000 a second is ten possible double charges every second."* |
> | 12–32′ API + 主流程 | `POST /payments` 带 `Idempotency-Key`；状态机 CREATED → AUTHORIZED → CAPTURED → SETTLED；本地事务写 payment + outbox → 复式记账 ledger（append-only） | *"One local transaction writes the payment row and an outbox row; the ledger consumes events idempotently by transaction ID."* |
> | 32–41′ 深挖 ① 超时 = 结果未知 | 决定：置 UNKNOWN，用 PSP 查询接口 / 回调 / 对账收敛，重试复用同一个键。放弃：超时就重扣。代价：用户短时间看到“支付确认中”。改的信号：UNKNOWN 积压变多 | *"I'd rather fail a payment than double-charge, so an ambiguous timeout goes to UNKNOWN and we reconcile instead of retrying the charge."* |
> | 41–50′ 深挖 ② 幂等记录放哪 | 决定：持久库唯一约束原子占位，Redis 只做加速；同键不同金额 → 409。放弃：只放 Redis（主从切换会丢键，导致再扣一次）。代价：每笔多一次 DB 写 | *"The idempotency record lives behind a unique constraint in the database; Redis alone can lose the key on failover."* |
> | 50–57′ 失败 + 不做什么 | 损失边界：结果未知时先拦新请求，最坏是延迟到账，不是重复扣。不做：异步自动重试扣款。指标：入口被拦的请求数、PSP 延迟、最老一笔待确认支付等了多久 | *"I'd watch blocked requests, PSP latency, and the age of the oldest pending payment."* |
> | 57–60′ 总结 | 宁可失败也不重复扣；对账是最终兜底 | *"Correctness over availability, with reconciliation as the final safety net."* |

**需求**：用户付款 → 调用 PSP 扣款（charge） → 记账 → 卖家结算（settlement）/打款（payout）；**不能重复扣款、不能丢钱**；对账（reconciliation）；退款；多币种（可砍）；审计（audit）。非功能（non-functional）：正确性 >> 延迟；可用性（availability）高但宁可失败也不重复扣。

**API**
```
POST /payments {idempotency_key, payer_id, payee_id, amount, currency, method_token}
     -> {payment_id, status: PENDING|SUCCEEDED|FAILED|REQUIRES_ACTION}
POST /payments/{id}/refunds {idempotency_key, amount}
GET  /payments/{id}
PSP webhook: POST /psp/callbacks
```

**数据模型**
- `payment(id, idempotency_key UNIQUE, status, amount, currency, psp_ref, version)` — 状态机（state machine）：`CREATED → AUTHORIZING → AUTHORIZED → CAPTURED → SETTLED`，分支 `FAILED / REFUNDED`。
- **复式账本（double-entry ledger）** `ledger_entry(id, txn_id, account_id, amount(+/-), currency, created_at)`，**append-only**，每个 txn 借贷和为 0。余额 = 物化视图（materialized view）/定期快照（snapshot） + 增量。
- `outbox(id, aggregate_id, event_type, payload, published_at)`。

**架构**
```
Client ─► Payment API ─(idempotency check)─► Payment Service ──► PSP (Stripe/Adyen…)
                                  │   local txn: payment row + outbox row
                                  ▼
                         Outbox relay / CDC ─► Event bus
                                  │
               ┌──────────────────┼────────────────────┐
           Ledger Service    Payout Service      Notification
          (double-entry,     (scheduled, KYC
           append-only)       gate before payout)
                                  │
                  Reconciliation job: our ledger vs PSP settlement files vs bank
```

**深挖**
- **幂等（idempotent）**：客户端幂等键（idempotency key） + 服务端存“键 → 请求指纹 + 最终响应”；同键不同参数 → 409。调用 PSP 也带幂等键（PSP 侧去重）。
- **未知结果**：PSP 超时（timeout） ≠ 失败。状态置 `UNKNOWN`，用 PSP 查询接口（status query API）/回调（callback）/对账收敛，**绝不盲目重试（retry）扣款**。
- **重复扣款有多常见**（小红书「System Design拆解 - Payment System 1」（Harold Z.，2026-11-17，视频））：峰值 10,000 笔/秒 × 0.1% 超时 = **每秒 10 笔**有可能被重复扣。幂等键由**商户服务端**在发请求前生成（UUID）并先存下来，放在请求头 `Idempotency-Key` 里；支付服务查 `key → response` 表：没有 → 扣款、存结果、返回；有 → 直接返回存下的结果。两条规则：**重试必须复用同一个键**（换新键 = 新支付 = 再扣一次）；**键会过期**（Stripe 保留 24 小时）。
  - 视频留的追问：**两个重试几乎同时到，都没查到键**怎么办？先查后写有竞态（race condition），要让“占位”本身是原子的：唯一约束插入 / 条件写入（如 DynamoDB conditional put）/ Redis `SET NX`；插入失败的一方等第一个请求的结果（首屏评论给出的答法，与 [§2.5](#s2-5) 的“处理中占位”一致）。
- **幂等键只放 Redis 不够**（小红书「L6系统设计面试，输在太想让系统不出错」（进击的so拼，2026-12-16，视频））：provider 已扣款、服务在更新 DB 前崩溃，重试时去 Redis 查键——但主从切换（failover）可能丢掉刚写的键，“查不到就再扣一次”。幂等记录要落在持久库（唯一约束），Redis 只做加速。同一个键先来 $1,000、再来 $1,500 → 金额不一致，拒绝复用旧结果。结果不确定时：① 到 provider 查原交易 → ② 核对金额和支付状态 → ③ 对账后补齐订单记录。这套成本对支付值得，对推荐结果不值得。
- **“用户连点两次确认支付，怎么保证只扣一次？”——只答“加个锁”不够**（小红书无标题视频（数只轻舟，2026-12-07，视频）；标“补充”的是视频只提了问题、没给答案的地方）：
  - **先说重复从哪来**：手抖连点、网络卡顿又点一次、客户端超时重试、网关 / 负载均衡重试、消息队列重复投递。重复是常态。按钮置灰只是体验优化，防不住刷新页面、开两个窗口、直接调接口。
  - **两层标识**：订单号 / 支付单号认出“同一笔业务”，幂等键认出“同一个请求”。补充：两个窗口会生成两个不同的幂等键，只靠幂等键拦不住；还要限制**同一订单同时只能有一笔未失败的支付**（订单级唯一约束），明确失败后才允许新建一笔。
  - **唯一约束冲突不是 500**：捕获冲突，查出已有记录，返回“已支付”或“处理中”；其他插入失败（如数据库超时）不能当成“已处理”。补充：分库分表后唯一索引只在单个分片内有效，所以按订单号分片，让同一订单的请求总落在同一个分片。
  - **先看订单状态，把重复请求变成一次查询**：

    | 当前状态 | 重复请求怎么回 |
    |---|---|
    | 待支付 | 继续走支付流程（补充：用条件更新抢“待支付 → 支付中”，只有一个请求能成功） |
    | 支付中 | 返回“处理中”，让客户端稍后查询 |
    | 支付成功 | 直接返回成功，不再扣款 |
    | 已关闭 | 返回“订单已关闭” |

  - **分布式锁（distributed lock）只是辅助**，用来减少并发冲突。要说清的坑：锁订单还是锁用户（补充：锁订单，锁用户会挡住他的其他订单）；超时短了，业务没做完锁就放了，长了，进程挂掉后别人要干等；只能释放自己加的锁（补充：锁里存随机值，用 Lua 脚本比对后再删）；Redis 主从切换可能丢锁。锁失效后第二个请求进来，靠唯一约束兜底。
  - **支付渠道的回调也会重复**：先验签，再按渠道交易号去重，然后才改订单状态。
  - **监控**：同一订单的支付请求次数、幂等命中次数、唯一约束冲突次数、支付成功率、重复扣款告警。
  - *"A lock only reduces contention; it can expire or be lost on failover. What guarantees one charge is a unique constraint on the order's active payment, a conditional state transition, and the same idempotency key passed to the provider. A duplicate request isn't an error — it just reads the current status."*
- **双写（dual write）**：payment 状态与事件用 outbox；ledger 消费者（consumer）按 txn_id 幂等（idempotent）。
- **对账**：每日与 PSP 结算文件、银行流水三方对账，差异进人工队列。这是“最终正确性”的兜底。
- **一致性（consistency）**：同一账户余额更新串行化（serialized）（按 account 分区（partition） / 行锁 / 乐观锁（optimistic locking） version）。
- **风控（risk check）放在调用 PSP 之前，并设计它挂了怎么办**（课程补充）：风控服务报错时不必整单失败——**按金额分级 fallback**：小额放行、接受小风险，大额拒绝或转人工。这是一个明确的风险 vs 体验取舍（trade-off），要说出来。
- **两步扣款（two-step payment）**：authorize（冻结（hold）额度）→ capture（真正扣款），中间可取消；**争议/拒付（chargeback）**单独一个服务和状态分支，不要塞进主状态机。
- **卡支付的角色与两个阶段**（Grokking Modern SD「Introduction to the Payment System」）：持卡人、商户、发卡行（issuer）、收单行（acquirer）、卡组织（card network，校验卡信息、定交易规则）、支付网关（payment gateway）。
  - **授权（authorization，同步、秒级）**：网关 → 发卡行校验卡、风控、可用额度 → 返回授权码。只冻结额度，**钱没动**。
  - **清算结算（settlement，批量，通常每天）**：商户把当天已授权的交易打包发给收单行 / 处理方（Stripe 这类网关同时也是处理方）→ 资金从发卡行转到商户银行 → 对账 → 到账，用户账单上才出现这笔交易。
  - **授权成功、结算失败**是要设计的状态：授权过期、账户关闭、capture 时余额不足 → 需要状态跟踪、重试和对账，不能把“授权成功”当成“收到钱”。
- **估算说明难点不在吞吐**：5,000 万笔/天，峰值约 500 万笔/小时 ≈ 1,400 TPS；每笔约 100 B → 存储约 5 GB/天，带宽 ~1–1.5 Mbps。难点是正确性、幂等和可审计。（同一节按“DAU 当 RPS”算的服务器数别照搬，见 [§2.14](#s2-14) 课程纠错。）
- **风控分数要按档映射成动作**：放行 / 加验证/ 拦截 / 人工复核，每个决定连同分数、模型版本记入审计；风控只能给结账增加一个有上限的延迟。阈值与模型分离的做法见 [§2.23 ②](#s2-23)。
- *"Card payments are two-phase: authorization is synchronous and only places a hold; settlement is batched daily and actually moves the money. So 'authorized' is not 'paid' — I track settlement separately and reconcile it."*

**Tradeoff 句**：*"I'd rather fail a payment than double-charge, so on an ambiguous PSP timeout we park it in UNKNOWN and reconcile, instead of retrying the charge."*

---

### 3.4 ★ KYC / Identity Verification Platform（你的主场——但按“通用设计题”答） <a id="s3-4"></a> [↑ 目录](#toc)

> **60 分钟讲法（60-minute talk track）**：面试时只主动讲这张表；下面的内容是被追问时的备用材料。时间按 [§1.3](#s1-3)。
>
> | 时间 | 讲什么 | Say it |
> |---|---|---|
> | 0–7′ 需求 | 多国家、多实体类型的身份验证；多 vendor；人工审核；结果决定账户后果；政策经常变、要能审计和回滚。约束：vendor 慢且有 TPS 上限 | *"Policies change often and must be auditable, and the vendors are slow and rate-limited — those two facts shape everything."* |
> | 7–32′ 估算 + API + 主流程 | `POST /kyc/submissions` → 202 + case_id；事件进 → 编排器：需求评估 → 政策评估（配置驱动）→ 执行动作 → vendor 网关 → 结果回来再评估 → check / 后果 | *"Submission returns 202 with a case ID; the orchestrator evaluates requirements, then policy from config, then calls vendors through a gateway."* |
> | 32–41′ 深挖 ① 政策是配置不是代码 | 决定：按国家 × 实体类型的版本化配置，可预览、可回滚。放弃：每个国家写一套代码。代价：配置本身要校验和审批。改的信号：配置开始写出 if-else | *"Policy is versioned config with preview and rollback, so a new market is a config change, not a code change."* |
> | 41–50′ 深挖 ② vendor 慢且限流 | 决定：持久化 case 状态；被限流就落库 + 延迟事件 + jitter 退避；确定性分桶做多 vendor 分流和灰度。放弃：同步调用 vendor。代价：用户等得更久 | *"Throttled calls are persisted and retried later with jitter, and deterministic bucketing lets us shift traffic between vendors."* |
> | 50–57′ 失败 + 不做什么 | 损失边界：执行后果前重读当前状态，宁可晚限制也不错限制。不做：一上来讲内部架构。指标：vendor 限流率、人审队列长度、到期未完成的 case 数 | *"Before applying a consequence I re-read current state. I'd watch vendor throttling, review-queue depth, and overdue cases."* |
> | 57–60′ 总结 | 政策是配置；外部依赖异步化；正确性和审计优先于延迟 | *"Config-driven policy, async vendors, and auditability over latency."* |

> 面试官问“Design a KYC system”时，**先按通用题设计**，再在深挖时自然引入真实经验。不要一上来背内部架构。第 4 节讲“设计你做过的系统”的另一种问法。

**需求**：卖家在多个国家注册、按国家/实体类型（entity type）/风险收集并验证身份（个人证件、公司注册、银行账户归属）；多 vendor；人工审核（manual review）；结果决定账户后果（consequence）（限制收款/上架）；周期性复审（periodic re-verification）；政策（policy）频繁变更且需可审计、可回滚（rollback）。非功能：正确性与可审计 > 延迟；外部 vendor 慢且有 TPS 上限；PII 安全。

**API**
```
POST /kyc/submissions {user_id, entity, data, idempotency_key}   -> 202 {case_id}
GET  /kyc/users/{id}/status          -> per-check status + required actions + deadlines
Events in:  PROFILE_CHANGED, ACCOUNT_TYPE_CHANGED, VENDOR_RESULT, REVIEW_DECISION, DEADLINE_REACHED
Events out: KYC_STATUS_CHANGED, CONSEQUENCE_APPLIED
```

**数据模型（核心是把“状态”拆对）**
| 实体 | 表达 |
|---|---|
| `policy_config(market, entity_type, version)` | 要求哪些 check、阈值（thresholds）、期限、后果——**配置而非代码** |
| `requirement(user, check_type, action)` | 当前政策要求做什么（collect / verify / none） |
| `check(user, entity, check_type, state)` | AWAITING_DATA / PENDING_REVIEW / PASSED / FAILED … |
| `verification_case(id, vendor, state, attempts)` | 一次执行：IN_PROGRESS / THROTTLED / COMPLETED |
| `evidence_profile(owner, entity, data_digest, result, provenance)` | 可复用（reusable）证据，绑定身份快照 |
| `consequence(user, type, due_date, state)` | 账户限制及期限 |

**架构**
```
Event bus ─► Intake consumers (filter irrelevant events, isolate batch vs real-time groups)
                 │
                 ▼
          Orchestrator ─► Requirement eval ─► Policy eval (config-driven rules) ─► Action exec
                                                                                     │
                                                    digest dedup ── same? short-circuit
                                                                                     ▼
                                            Verification method svc (202, persistent case state)
                                                                                     │
                                         Vendor gateway (adapters + anti-corruption layer,
                                         deterministic bucket routing, throttle → delayed retry)
                                                                                     │
                                                         Vendors / Manual review queue
                                                                                     │
                       VENDOR_RESULT → evidence profile → re-evaluate policy → check/consequence
```

**深挖（选 2–3 个）**
1. **配置驱动（config-driven）的政策**：维度 = 国家 × 站点分类 × 法律实体 × 法规（regulation）实体 × tier/版本；共享 evaluator/actions，差异在配置。版本化（versioned），可预览、可回滚。
2. **外部依赖（dependency）与背压（backpressure）**：202 异步（async）接受；持久化（persist） case 状态；vendor 限流（rate limiting） → 落库 + 延迟事件 + 抖动（jitter）退避（backoff）；确定性分桶（deterministic bucketing）做多 vendor 分流/灰度（gradual rollout / canary）/切流（traffic shifting）。
3. **正确性**：至少一次投递 → digest 去重 + 状态守卫（state guard）；后果执行前重读当前状态；区分“技术错误”和“业务未通过”。
4. **周期复审（periodic re-verification）洪峰**：到期日（due date）分散（jitter）、独立 consumer group、按 vendor 容量（capacity）节流消化。
5. **回滚与发布（release）**：政策变更 = 单向门（one-way door）→ 预览模式（preview mode）+ 灰度（canary） + 业务补偿（compensation）式回滚。

**Staff 扩展**：PII（最小权限（least privilege）、加密（encryption）、脱敏（redaction）日志、数据驻留（data residency））；审计（audit；谁、何时、依据哪个政策版本做了什么决定）；人审（manual review）容量作为一等约束（风险分层决定哪些需要人审）；AI 辅助排障（只读工具、证据输出、诊断与修复分离）。

---

### 3.5 ★ Workflow Orchestration Engine / Distributed Job Scheduler <a id="s3-5"></a> [↑ 目录](#toc)

> **60 分钟讲法（60-minute talk track）**：面试时只主动讲这张表；下面的内容是被追问时的备用材料。时间按 [§1.3](#s1-3)。
>
> | 时间 | 讲什么 | Say it |
> |---|---|---|
> | 0–7′ 需求 | 多步骤工作流（等回调、定时器、人工步骤）；重试与超时；worker 崩了能继续；百万级并发实例 | *"The key requirement is that a workflow survives a worker crash and resumes at the right step."* |
> | 7–32′ 估算 + API + 主流程 | `start / signal / GET`；History 服务按 workflow_id 分片，同一事务写 history + 任务；Matching 服务放任务队列，worker 拉取；Timer 服务按时间桶扫描 | *"History is sharded by workflow ID and written in the same transaction as the next task, so nothing is lost between steps."* |
> | 32–41′ 深挖 ① 持久化执行 | 决定：每步完成写 append-only history，任务超时重新派发，步骤必须幂等。放弃：只在内存里跑。代价：每步多一次写；业务方要把步骤写成幂等 | *"Every step is recorded before moving on; a crashed task times out and is redispatched, so steps must be idempotent."* |
> | 41–50′ 深挖 ② 队头阻塞与洪峰 | 决定：按紧急程度分队列，每个任务带 delay tolerance，快到上限就提升（aging）；海量同时到期加 jitter。放弃：一个 FIFO。代价：可延后的任务跑得更晚 | *"Separate urgent and delayable queues with aging, so long jobs can't starve urgent ones."* |
> | 50–57′ 失败 + 不做什么 | 损失边界：任务超出执行上限就杀掉并通知提交方。不做：组织已有 Temporal 时自建引擎。指标：队列积压、定时器延迟、超出等待上限的任务数 | *"If the org already runs Temporal, I'd adopt it. I'd watch queue backlog, timer lag, and tasks past their wait bound."* |
> | 57–60′ 总结 | 难点在步骤幂等和业务状态怎么对应工作流状态，不在引擎本身 | *"The real design work is step idempotency and mapping business state to workflow state."* |

**需求**：定义多步骤工作流（workflow；含等待外部回调（callback）、定时器（timer）、人工步骤）；步骤重试（retry）与超时（timeout）；持久化，可在 worker 崩溃后继续；定时任务（cron）与一次性延迟任务；可观测（每个实例在哪一步）；百万级并发实例。

**API**
```
POST /workflows/{type}/start {workflow_id(idempotent), input}
POST /workflows/{id}/signal {name, payload}       # external event (e.g. vendor callback)
GET  /workflows/{id}                               # current state + history
POST /schedules {cron | run_at, workflow_type, input}
```

**数据模型**
- `workflow_instance(id, type, state, current_step, version, shard)`
- `history_event(workflow_id, seq, type, payload)` — append-only，事件溯源（event sourcing）可重放（replay）
- `timer(fire_at, workflow_id, timer_id)` — 按时间分桶分片（sharding）
- `task_queue(queue_name, task)` — worker 拉取（pull）

**架构**
```
Clients ─► Frontend ─► History service (sharded by workflow_id; owns state + history)
                              │  writes: history + transfer tasks (outbox-like, same txn)
                              ▼
                   Matching service (task queues) ◄── Workers (poll, execute, heartbeat)
                              │
                   Timer service (time-bucketed scan → fire → enqueue)
```

**深挖**
- **持久化执行**：每步完成写 history；worker 崩了，任务超时后重新派发；步骤必须幂等（或外部调用带幂等键（idempotency key））。
- **定时器**：分时间桶 + 分片扫描；海量同时到期 → 加 jitter 或限速消化。
- **分片与所有权**：workflow_id 哈希（hash）到 shard，shard 由单一 owner 处理（租约（lease）/成员协议（membership protocol）），避免并发修改同一实例。
- **背压（backpressure）**：任务队列长度、worker 并发上限；下游受限时降速而不是堆积重试。
- **版本**：工作流定义变更时，在途实例按旧版本继续（版本标记）。
- **按紧急程度分队列（课程补充）**：单个 FIFO 会让长任务堵住紧急任务（队头阻塞（head-of-line blocking））→ 分 urgent / delayable / periodic；每个任务带 **delay tolerance**，调度器优先“容忍度最短”的；**aging**：可延后任务快到容忍上限时提升为紧急，防饥饿（starvation）。
- **执行上限（execution cap）**：超过时限就杀掉、释放槽位、通知提交方（防死循环）；合法的长任务（如训练）要**checkpoint**，被抢占或机器挂了能续跑。
- **多租户（multi-tenant）**：不可信代码进容器/VM 沙箱（sandbox） + 每租户资源上限；可延后任务挪到低峰跑。
- **课程补充：提交到执行的完整路径**（Grokking Modern SD「Design of a Distributed Task Scheduler」）：客户端 → **限流器**（按订阅等级和系统负载拒绝超额提交）→ **task submitter 集群**（cluster manager 用心跳监控，记录“任务 → 接收节点”，节点挂了把它的任务转给健康节点）→ 唯一 ID → **关系库存任务元数据** + **图数据库存依赖 DAG**（拓扑排序决定先后）→ **batching and prioritization**（按 delay tolerance 或 execution cap 排序，只把 top-K 推进队列，K 由当前空闲资源和订阅等级决定）→ 分布式队列 → queue manager → resource manager → 资源。
  - **为什么先进 DB 再进队列**：不是所有任务都马上能跑（定时的、每天 / 每月的、等依赖的）；队列是短期保存，保留期有限；需要跟踪生命周期和重试的任务放 DB，**快执行时才推进队列**。也保证了持久性（durability）：任务一提交就落进持久的分布式 DB。
  - **任务表字段**：`TaskID, UserID, SchedulingType(once/daily/weekly/monthly/annually), TotalAttempts(最大重试), ResourceRequirements(Basic/Regular/Premium), ExecutionCap(从分到资源开始算的最长运行时间), Status(waiting/in progress/done/failed), DelayTolerance(开始前能容忍的延迟), ScriptPath`。资源需求很难让用户精确报，所以做成**分档**（basic / regular / premium）。
  - **队列语义**：任务在队列里一直留到执行成功；失败后重新可见（visibility timeout）再被拉走；queue manager 删除成功任务、执行重试上限、按峰谷选队列；resource manager 分配资源、监控执行、**杀掉超出资源上限的任务**。
  - **有界等待时间（bounded waiting time）**：任务在规定窗口内没被调度，就通知用户，而不是无限等待。
  - 规模参考：Facebook 的分布式调度器 Async 按紧急程度排序 —— 直播通知要低延迟，好友推荐可以放宽。
- *"Tasks are persisted in a relational store first — retries, execution cap, delay tolerance — with dependencies as a DAG; a batcher pushes only the top-K ready tasks into a durable queue with visibility timeouts. A task that can't be scheduled within its bound triggers a notification instead of waiting forever."*

![调度器：按紧急程度分队列 + aging + 执行上限](img/19-scheduler-priority-queues.svg)

**Tradeoff 句**：*"Build vs. adopt: if the org already runs Temporal or Step Functions, I'd adopt it. The interesting design work is then in step idempotency and in how business state maps onto workflow state — not in rebuilding the engine."*


---

### 3.6 ★ Webhook Delivery Platform <a id="s3-6"></a> [↑ 目录](#toc)

> **60 分钟讲法（60-minute talk track）**：面试时只主动讲这张表；下面的内容是被追问时的备用材料。时间按 [§1.3](#s1-3)。
>
> | 时间 | 讲什么 | Say it |
> |---|---|---|
> | 0–7′ 需求 | 向成千上万第三方 endpoint 投递；至少一次；签名；重试最长 3 天；慢或坏的 endpoint 不能拖垮别的租户 | *"The defining requirement is that one bad endpoint can't hurt anyone else."* |
> | 7–32′ 估算 + API + 主流程 | 订阅 API；事件 → fan-out 匹配订阅 → delivery 行 + 按 endpoint 分区的队列 → dispatcher（并发上限、超时、熔断）→ 成功标记，失败按退避重试 → DLQ | *"Fan-out writes delivery rows into per-endpoint partitions, and dispatchers cap concurrency per endpoint."* |
> | 32–41′ 深挖 ① 隔离 | 决定：按 endpoint 分区 + 并发上限，坏 endpoint 只积压自己的队列。放弃：所有租户共用一个队列。代价：分区多、调度更复杂 | *"A slow endpoint only backs up its own partition."* |
> | 41–50′ 深挖 ② 顺序与重复 | 决定：默认不保证顺序；客户用 event_id 去重、用 timestamp 处理乱序；需要时按 key 串行。放弃：全局有序。代价：客户要自己处理乱序 | *"I don't guarantee ordering by default; customers dedupe on event ID, and per-key ordering is opt-in because it costs throughput."* |
> | 50–57′ 失败 + 不做什么 | 损失边界：重试 3 天后进 DLQ、停用 endpoint、通知客户，客户可以手动重放。不做：exactly-once。指标：各 endpoint 积压、投递成功率、被停用的 endpoint 数 | *"After three days it goes to the DLQ and the customer can replay. I'd watch per-endpoint backlog and success rate."* |
> | 57–60′ 总结 | 隔离优先；把重复和乱序交给有 event_id 的客户处理 | *"Isolation first, and duplicates and ordering handled by the customer with event IDs."* |

**需求**：向成千上万第三方 endpoint 投递（delivery）事件；至少一次（at-least-once）；按订阅（subscription）过滤；签名（signature）防伪；失败重试（retry）最长 N 天；**慢/坏 endpoint 不能拖垮其他租户**；客户可查看投递日志并手动重放。

**API**
```
POST /subscriptions {endpoint_url, event_types[], secret}
GET  /deliveries?subscription_id=&status=
POST /deliveries/{id}/replay
Outgoing: POST endpoint  headers: X-Signature (HMAC), X-Event-Id, X-Timestamp
```

**数据模型**：`subscription`；`event(id, type, payload, created_at)`；`delivery(id, event_id, subscription_id, status, attempt, next_attempt_at, last_error)`。

**架构**
```
Internal events ─► Fan-out service (match subscriptions) ─► delivery rows + queue
                                                               │
                        Per-endpoint (or per-tenant) queues / partitions
                                                               │
                Dispatcher workers (per-endpoint concurrency cap, timeout, circuit breaker)
                         │ success → mark delivered
                         │ fail → schedule retry (exp backoff + jitter) → after max → DLQ, disable endpoint, notify customer
```

**深挖**
- **隔离**：按 endpoint 分区 + 并发上限，坏 endpoint 只积压自己的队列（noisy neighbor）。
- **顺序**：一般不保证；需要时按 key 串行（代价是吞吐（throughput））。告诉客户用 event_id 去重、用 timestamp/version 处理乱序（out-of-order）。
- **安全**：HMAC 签名 + 时间戳防重放；SSRF 防护（禁止内网地址）；secret 轮换（rotation）双签。
- **重试预算**：指数退避（exponential backoff） + jitter，最长 3 天；熔断（circuit breaking）后定期探测。


---

### 3.7 ★ Feature Flag & Dynamic Config Platform（含 policy-as-config） <a id="s3-7"></a> [↑ 目录](#toc)

> **60 分钟讲法（60-minute talk track）**：面试时只主动讲这张表；下面的内容是被追问时的备用材料。时间按 [§1.3](#s1-3)。
>
> | 时间 | 讲什么 | Say it |
> |---|---|---|
> | 0–7′ 需求 | 按用户 / 百分比 / 属性定向；秒级生效、不发代码；SDK 本地求值；审计、审批、回滚；一个错误配置不能打挂全站 | *"The biggest risk isn't latency, it's one bad config taking down every service at once."* |
> | 7–32′ 估算 + API + 主流程 | 控制面（校验、审批、版本化）→ 版本化存储 → 分发（CDN / 流 / relay）→ SDK 本地缓存、进程内求值、磁盘上存 last-known-good | *"SDKs evaluate in-process from a local cache, so the control plane can be down and flags still work."* |
> | 32–41′ 深挖 ① 安全发布 | 决定：schema 校验 + staged rollout（先 1% 或一个 region）+ 错误率上升自动回滚。放弃：改完立刻全量生效。代价：生效变慢几分钟 | *"Every change goes through schema validation and a staged rollout with automatic rollback on error rate."* |
> | 41–50′ 深挖 ② 一致性与分桶 | 决定：`hash(flag_key + user_id) % 100` 让同一用户稳定；配置最终一致，要同时切多个 flag 时用同一版本快照。放弃：强一致推送。代价：几秒内不同实例看到不同版本 | *"Deterministic hashing keeps a user stable, and flags that must switch together ship in one versioned snapshot."* |
> | 50–57′ 失败 + 不做什么 | 损失边界：分发挂了 SDK 用 last-known-good 继续跑。不做：请求路径上调远程服务求值。指标：配置传播延迟、SDK 求值错误、发布后错误率 | *"I won't put a network call on the request path. I'd watch propagation lag and post-change error rates."* |
> | 57–60′ 总结 | 本地求值保可用；分阶段发布控制爆炸半径 | *"Local evaluation for availability, staged rollout to limit blast radius."* |

**需求**：创建 flag/配置；按用户/百分比/属性定向；秒级生效且**不发布代码**；服务端 SDK 本地求值（local evaluation）（低延迟、控制面（control plane）挂了仍能工作）；审计、审批、回滚（rollback）；配置 schema 校验，防止一个错误配置打挂全站。

**API**
```
Control plane: PUT /flags/{key} {rules, rollout%, variants}  (requires approval for prod)
               POST /flags/{key}/rollback {to_version}
SDK:           evaluate(flag_key, context) -> variant     # in-process, no network
Streaming:     SDK subscribes to config updates (SSE/long-poll)
```

**数据模型**：`flag(key, version, rules_json, status)`；`flag_version(key, version, rules_json, author, approved_by, created_at)`（不可变）；`audit_log`。

**架构**
```
UI/API ─► Control plane (validation, approvals, versioning) ─► Config store (versioned)
                                                                   │ publish
                                                     Distribution (CDN/stream/relay proxies)
                                                                   │
                                Service SDKs (local cache, evaluate in-process, last-known-good on disk)
```

**深挖**
- **确定性分桶**：`hash(flag_key + user_id) % 100` → 同一用户稳定、不同 flag 独立。
- **安全发布**：schema 校验、静态检查、staged rollout（先 1%/一个 region）、自动回滚条件（错误率上升）、**last-known-good**。
- **一致性**：配置最终一致（eventual consistency），几秒传播；需要原子（atomic）切换多个 flag 时用同一版本快照。
- **治理**：谁能改 prod、需几人审批；flag 生命周期（过期清理技术债（technical debt））。


---

### 3.8 ★ News Feed（Meta 高频，你的短板，必须练熟） <a id="s3-8"></a> [↑ 目录](#toc)

> **60 分钟讲法（60-minute talk track）**：面试时只主动讲这张表；下面的内容是被追问时的备用材料。时间按 [§1.3](#s1-3)。
>
> | 时间 | 讲什么 | Say it |
> |---|---|---|
> | 0–7′ 需求 | 发帖、看 feed、分页；读远多于写；feed 延迟 < 200 ms；新帖秒级出现即可 | *"Reads dominate, the feed must load in under 200 milliseconds, and a new post can take seconds to appear."* |
> | 7–12′ 估算 | 500M DAU × 10 次刷新 ≈ 60K QPS 均值、峰值 150K+；写 5–10K QPS | *"About 60K reads a second on average and 150K at peak, against 5 to 10K writes."* |
> | 12–32′ API + 主流程 | `POST /posts`、`GET /feed?cursor=`；发帖 → 异步 fan-out 把 post_id 推进粉丝的 feed cache；读 → 取预计算 ID + 合并大 V 帖子 → 排序 → hydrate | *"Posts fan out asynchronously into followers' caches; reads merge celebrity posts, rank, and hydrate."* |
> | 32–41′ 深挖 ① push / pull / 混合 | 决定：普通作者 push、大 V（>1M 粉）读时 pull，只给活跃用户 fan-out。放弃：全 push（大 V 写放大）或全 pull（读太慢）。代价：读路径多一次合并 | *"Push for normal authors, pull for celebrities, and only fan out to active users."* |
> | 41–50′ 深挖 ② 什么时候排序 | 决定：fan-out 时存候选 + 便宜的预计算分数，打开时对有上限的候选做最后一轮排序，短 TTL 缓存。放弃：只在写时排（顺序会旧）。代价：打开时多一点延迟 | *"A capped final ranking pass runs when the feed opens, cached with a short TTL."* |
> | 50–57′ 失败 + 不做什么 | 损失边界：排序挂了返回缓存候选按时间倒序；fan-out 积压时先保读。不做：给不活跃用户 fan-out。指标：feed p99 延迟、fan-out 队列积压、cache 命中率 | *"If ranking is down, I serve cached candidates newest-first rather than fail the feed."* |
> | 57–60′ 总结 | 混合 fan-out 换读延迟；排序可降级 | *"Hybrid fan-out for read latency, and ranking that degrades instead of failing."* |

**需求**：用户发帖；关注者看到按时间/排序的 feed；分页；规模 ~10^8–10^9 DAU；读远多于写；feed 延迟 <200 ms；新帖可容忍秒级延迟出现。

**估算（back-of-the-envelope estimate）**：500M DAU × 10 次刷新 ≈ 5×10^9 读/天 ≈ 60K QPS 均值、峰值（peak） ~150K+；写 ~5–10K QPS。

**API**
```
POST /posts {content, media_ids}
GET  /feed?cursor=&limit=20
POST /follow/{user_id}
```

**数据模型**：`post(post_id[time-sortable], author_id, content, created_at)` 按 author 分片（sharding）；`follow(follower_id, followee_id)` 双向索引；`feed_cache(user_id → [post_id…])` 存 Redis，只存最近 N 条 ID。

**架构**
```
Post ─► Post Service ─► Post store ─► Fan-out service (async, queue)
                                          │ for normal authors: push post_id into followers' feed caches
                                          │ for celebrities: skip (pull at read time)
Read ─► Feed Service ─► feed cache (precomputed IDs) + merge celebrity posts (pull) ─► rank ─► hydrate (post/user caches) ─► client
```

![News feed：普通作者 push、大 V pull、读时合并](img/21-newsfeed-hybrid-fanout.svg)

**深挖**
- **Push vs Pull vs Hybrid**：push（fan-out on write）读快但大 V 写放大；pull 写便宜读慢；**混合**：普通用户 push、大 V（如 >1M 粉）读时 pull 合并。
- **只为活跃用户 fan-out**：不活跃用户读时再构建，省存储。
- **分页**：cursor = 最后一个 post_id（时间可排序 ID，如 Snowflake）而非 offset。
- **排序**：候选生成（几百条）→ 轻量排序模型（ranking model）→ 重排（reranking；去重、多样性（diversity））。
- **热点（hot spot）**：大 V 帖子的 hydrate 走多级缓存（cache）。
- **删除/隐私**：读时过滤 + 异步清理 feed cache。

**Staff 扩展**：fan-out 队列积压时的降级（先保证读，延后写入扇出）；cache 冷启动（cold start）；跨 region（feed cache 就近（close to users），post 存储全局复制）；ranking 实验平台；**成本**（feed cache 内存）。

**课程补充（Grokking「Newsfeed System」「Twitter」「Instagram」各节）**
- **feed cache 存 `<post_id, author_id>`**，媒体给缩略图 + blob/CDN 链接（读时 hydrate 见上面架构）。关注关系放图数据库（graph database）；不想多运维一种库时，用 Postgres 的两张表（顶点表、边表，属性放 JSON 列）模拟属性图（property graph）。时间线也可以放 KV（key = userId，value = post ID 列表）；value 超过 KV 的单值上限（几 MB）时，课程的做法是放 blob、KV 里存指针——更常见的做法是只保留最近 N 条（上面数据模型），更早的走拉取（pull）。
- **什么时候排序，三选一**：
  - **fan-out 时排**（写时）：读最快最便宜；但点赞、评论进来后顺序就旧了，而且会给从不打开 app 的人白排。
  - **打开时排**（读时）：最新鲜；每次打开都付排序延迟。
  - **混合（多数大厂）**：fan-out 时只放候选 + 一个便宜的预计算分数；打开时对**有上限的候选数**做最后一轮排序；排好的结果短 TTL 缓存，用户隔很久回来或来了高优先级帖子就失效。
  - *"Fan-out stores candidates with a cheap precomputed score; a capped final ranking pass runs when the feed opens, and the ranked result is cached with a short TTL."*
- **排序挂了的兜底**：返回缓存里的候选，按时间倒序（reverse-chronological）——这是课程写进非功能需求的一条（“ranking 不可用时仍要在延迟预算内出 feed”）。*"If ranking is down, I serve the cached candidates newest-first rather than fail the feed."*
- **排序模型做什么**：对每个候选预测“点赞 / 评论 / 分享”的概率，合成一个相关性分数，取前 N。要能说出**评估与上线**：先用日志离线评估，再 A/B；同时看护栏指标（guardrail metrics：隐藏、举报、“少看这类”），防止模型靠点击率赢了、feed 质量却变差。**冷启动**：新用户、新帖先用新鲜度 + 热度 + 少量探索（exploration）。
- **LLM / 视觉模型特征只在发帖时算一次**：发帖后异步读文字和图片，产出话题标签、embedding、“是不是骗互动”等信号，存在帖子上当排序特征；feed 读路径只用快的排序模型。LLM 管道落后时，新帖先用基础特征排。*"Expensive model enrichment runs once per post, asynchronously at publish time; the read path only ever calls the fast ranker."*
- **一致性：全局最终一致，但对自己是读己之写（read-your-writes）**：美东比美西早一点看到一条推文没关系，但自己刚点的赞、刚发的回复必须马上看到（Twitter 一节的非功能需求）。实现（课程没讲，补）：客户端先乐观地显示自己的写入，服务端读 feed 时把“自己最近的帖子”从主库合并进来。
- **API 细节**：分页用 `max_result` + `next_token`（游标），最后一页没有 `next_token`；Instagram 的 `viewNewsfeed(userID, generate_timeline)` 带上次请求时间，只返回之后没看过的帖子。Twitter 搜索分两种索引：**最近 7 天**（所有用户用，热数据）和**全量归档**（研究分析用，冷数据）。
- **离开主 feed 的东西不要拖累主 feed**：Explore（推荐没关注的人）、Stories（24 小时过期，用 TTL 或定时任务删）各走自己的路径，挂了或慢了都不影响首页 feed。


---

### 3.9 经典题（按模式分组） <a id="s3-9"></a> [↑ 目录](#toc)

> 分组对应 §1.9 的“按模式练”表；每组内按题号排列。题号 27–29 来自 2026-10-26 消化的 Grokking *Modern System Design Interview*，30–42 来自 2026-12-10/11 读完全书（219 节）后补的缺口题。

#### 读扩展 <a id="s3-9-reads"></a> [↑ 目录](#toc)

**9. URL Shortener**（热身题，10 分钟讲完） <a id="sd-9"></a>
> 来源：Grokking「TinyURL」。估算见 [§2.14](#s2-14) 速查——数据小，所以重点讲 ID。

- **ID 生成**：计数器 / 预分配号段（ID segment allocation，避免单点（single point of failure））再编码 vs 哈希截断（要处理碰撞）。默认前者：
  - **Base-58 而不是 Base-62/64**：Base-64 里的 `+`、`/` 在 URL 里要转义，`0/O`、`I/l` 肉眼分不清；去掉这 6 个就是 Base-58（比特币地址也用它）。和十进制 ID 一一对应，所以**编码本身不会碰撞**，唯一性完全来自 ID。
    - 长度：log2(58) ≈ 5.86 位/字符，64 位 ID 最多 **11 个字符**；ID 从 10 亿起发，保证至少 **6 个字符**（58^5 ≈ 6.6 亿 < 10^9）。比 10 亿小的号可以留给更短的自定义短码。
  - **不可预测（unpredictability）**：连续 ID 会让人顺着号猜出别人的私密链接。课程做法：sequencer 给每台服务器一段 ID 区间，服务器**在区间内随机挑一个没用过的 ID**（used / unused 状态存在可扩展的 NoSQL 里，不放内存）。补一句（课程结论里也提到加盐）：区间内随机只能挡住顺序猜测，要真正不可推算，就像 §3.11「对外单号」那样对 ID 做**带密钥的可逆打乱**（Feistel / FPE）再编码。
- **自定义别名（custom alias）**：靠唯一约束保证不重复。做法：校验格式（只能用 Base-58 字符、≤ 11 个字符）→ 把别名**解码回十进制 ID**，在 ID 表里标成 used（已占用就报错）→ 生成器以后永远不会再发这个 ID。这样自定义和自动生成的短码共用一个 ID 空间、不会撞。
- **读路径**：读多写少（read-heavy），重定向走缓存 + CDN；301（可缓存）vs 302（每次回到服务端，可统计）；点击分析异步进流式管道，不阻塞重定向。
- **存储和地域**：映射之间没有关系 → NoSQL；课程选 MongoDB（单主 + 只读副本扛读多写少，唯一键冲突兜底），不选 Cassandra/Riak 这类无主库，因为读要 quorum，读多时更贵。多 DC 之间不全局一致也没关系（创建到第一次点击通常有间隔）；更稳的做法是**在短码里放一个标识所属 DC 的字符**，重定向直接路由到拥有它的 DC。缓存按 DC 本地部署（Memcached）。按 `api_dev_key` 限流（fixed window）。过期链接 5 年后删除，**不回收**短码。
- 编码代码（面试被要求写时；`decode` 是反过来逐位 ×58 累加）：

```java
public class Base58
{
    private static final String ALPHABET = "123456789ABCDEFGHJKLMNPQRSTUVWXYZabcdefghijkmnopqrstuvwxyz";

    public static String encode(long id)
    {
        StringBuilder builder = new StringBuilder();
        while (id > 0)
        {
            builder.append(ALPHABET.charAt((int) (id % 58)));
            id = id / 58;
        }
        return builder.reverse().toString();
    }

    public static long decode(String shortKey)
    {
        long id = 0;
        for (int i = 0; i < shortKey.length(); i++)
        {
            id = id * 58 + ALPHABET.indexOf(shortKey.charAt(i));
        }
        return id;
    }
}
```

> 实际运行结果：`encode(2468135791013L)` → `"27qMi57J"`（和课程例子一致）；`decode("27qMi57J")` → `2468135791013`；`encode(1000000000L)` → `"2XNGAK"`（6 个字符）；`encode(Long.MAX_VALUE)` → `"NQm6nKp8qFC"`（11 个字符）。

- *"A sequencer hands each server a range of 64-bit IDs; the server picks unused IDs from its range at random and Base-58 encodes them — six to eleven characters, no look-alike characters, and no collisions because the encoding is one-to-one. A custom alias is decoded back to its numeric ID and marked used, so the generator can never hand it out."*

**12. Search Autocomplete** <a id="sd-12"></a>
> 来源：Grokking Modern SD typeahead 各节（延迟预算出自「Evaluation of the Typeahead Suggestion System's Design」）。

- **延迟预算有来源**：两次按键平均间隔 ~160 ms，建议返回慢于 ~200 ms 就已经过时了；每次按键都是一个请求，机器数由请求率决定（估算见 [§2.14](#s2-14) 速查）。
- **数据结构**：Trie（或前缀（prefix）→ top-K 预计算表），每个节点存该前缀的 top-K。
- **在线路径只读、离线路径重建**：查询日志 → 按窗口聚合（带衰减）→ trie builder 按频次出新快照、定期刷新 → **备用副本建好再切换**（不在线上原地改 trie）。按字母范围（range）分片（sharding）会不均（某些首字母热得多）→ 按实测负载切分。
- **客户端优化**：debounce（停顿约 160 ms 才发请求）；输入阈值（打够几个字符才发第一次）；本地缓存最近的建议；**进入搜索页就提前建好连接**（通常是 WebSocket），而不是等第一次按键。服务端前缀查询走缓存（短前缀命中率极高），热门前缀推到 CDN / ISP 边缘缓存。
- **趋势与取舍**：离线重建让读路径又快又便宜，但新热点要等下一次构建；实时更新更新鲜，但写会和读在热路径上争用。常见答法：离线全局 top-K + 在线实时热词流（滑动窗口（sliding window）计数）合并。
- **个性化**：按用户搜索历史、位置、语言；历史存在服务端、客户端也缓存一份，个性化结果排在全局结果前面。
- **兜底与质量**：个性化/排序模型挂了，退回“该前缀下最常见的补全”；**低置信度的建议宁可不显示**。assembler 把新查询加进候选库时有门槛（以前出现过、且次数超过阈值），挡掉一次性的噪声和刷词。过滤敏感词、多语言、拼写纠错（可砍）。
- *"Suggestions must land within one keystroke gap, about 160 ms, so most of the win is on the client: debounce, wait for a couple of characters, keep a local cache and open the connection when the search page loads. If the ranker fails, I fall back to plain most-frequent completions, and I'd rather show nothing than a low-confidence suggestion."*

![Typeahead：在线只读路径 + 离线重建 trie](img/13-typeahead-paths.svg)

**30. Year-in-Review / Spotify Wrapped（批量预计算）** <a id="sd-30"></a>
- **需求与规模**：每个符合条件的用户（例如听歌时长达标）都生成一份年度报告，**不管他打不打开**；数据覆盖约 1 月 1 日到 11 月中下旬；按播放次数排行，**单次播放超过 30 s 才算**。课程估计 2024 年约 7 亿月活、约 3 亿人访问 Wrapped（标题写 “7M users”，正文是几亿，以正文为准）。
- **核心设计 = 离线批处理 + 反向 ETL（reverse ETL）**：播放事件进 Kafka / Pub/Sub → 按用户和时间组织的历史存储（课程用 Bigtable 存时间序列）→ Spark 批处理按用户聚合全年 → 结果写数仓（BigQuery）→ 反向 ETL 把每个用户的摘要推到**按 user_id 查的服务存储**，前端经 API 读取；通知通过 pub/sub 发邮件 / 站内信。
- **难点**：一是**聚合时避免跨节点 shuffle**——数据按 `(user_id, time)` 布局，同一用户的数据在同一节点，聚合在本地完成（课程：2019 年用 Bigtable + BigQuery 处理了 5 倍数据、成本降 25%）；二是**12 月上线当天的读尖峰**——因为结果是预算好的，尖峰只是读：结果放缓存 / CDN，分享卡片图片提前生成。
- **批处理和实时分开**：Wrapped 走批处理，日常推荐走实时流（Kafka + Spark Streaming），共用数据但不共用 SLA。
- **追问**：用户在报告日之后还在听歌？（截止日固定，报告是快照）· 批处理失败或数据错了？（按用户分区可重跑，结果按版本写、切指针，和 §3.12 Kappa 重算同理）· 隐私？（GDPR / CCPA，数据驻留）。
- *"Wrapped is a precompute problem: batch-aggregate the year per user offline, lay the data out by user and time so the aggregation never shuffles across nodes, store the result keyed by user, and serve it from cache and CDN — so the December spike is just reads."*

**31. E-commerce at Peak（Prime Day / 大促）** <a id="sd-31"></a>
- **主路径**：首页 → 搜索服务（Elasticsearch 全文检索）+ 推荐服务（按购买 / 搜索历史，新用户给热门）→ 购物车服务 → 订单服务 → 支付网关；服务之间用 pub/sub 异步解耦。首要指标是**可扩展性和可用性**，性能和一致性其次（下单本身仍要正确，见 §3.3、§3.10 #25）。
- **钱算得出来**：课程按历史增长推算大促约 **500 万美元/分钟**；99.9% 一天停 1.46 分钟 ≈ 730 万美元，99.99% 一天 8.6 秒 ≈ 72 万美元——**大促当天多一个 9 值得花钱，平时不一定**。
- **难点 1：容量**——一个请求扇出到库存、支付、物流、推荐，全部要一起扩；**基于历史数据提前定时扩容**并预热，再叠加反应式自动扩容和 LB；压测按最坏情况。
- **难点 2：降级**——提前准备**砍非核心功能的开关**（推荐、评论）和**简化版首页**；必要时按地区挡流量，保住下单路径。依赖之间加熔断器和舱壁（§2.10），防止一个慢依赖级联。
- **数据层**：跨 AZ / region 复制、按负载分区、不同数据用不同存储、分布式缓存、定期备份；监控响应时间、利用率、错误和安全事件，自动恢复（重启实例、自动 failover）；故障演练（game day）。
- **教训**：2018 年 Prime Day 宕机数小时（§2.17）：容量估算错 + 自动扩容配置问题 + 依赖级联。*"At five million dollars a minute, each extra nine on the peak day is worth buying: I'd pre-scale on a schedule from last year's curve rather than trust reactive autoscaling alone, and keep kill switches that shed recommendations and reviews to protect checkout."*

**40. Q&A Platform（Quora）** <a id="sd-40"></a>
- **需求与难点**：提问/回答（可带图片视频）、投票、评论、搜索、个性化 feed、**答案按质量排序**、**发帖时提示重复问题**。读多（出网 ~215 Gbps ≈ 入网 20×，估算见 §2.14）。难点：答案排序、个性化、**同一个意图只保留一个问题**。重复提示要**精确率优先于召回率**——错误的提示比没有提示更糟。
- **按数据分级选存储和一致性**：问题、回答、评论、投票放 MySQL，数据中心内**同步复制**（强一致；多几毫秒写延迟没关系，因为流程是“等人来回答”）；前面挡 Memcached（用 `multiget` 一次取多 key）；实时浏览数放 Redis（原子自增）或走 Kafka 异步（最终一致）；排序分数、ML 特征、搜索索引放 KV 存储——课程里 Quora 用 **MyRocks（RocksDB 引擎的 MySQL）替换 HBase，P99 从 80 ms 降到 4 ms**，且能沿用 MySQL 的数据搬运工具；媒体进 blob + CDN。*"I pick consistency per data class: synchronous replication for questions and answers, because humans don't notice a few extra milliseconds, and eventual consistency for view counters."*
- **MySQL 纵向分片（vertical sharding）**：按表分区——经常 join 的表放同一个分区，热表单独一个分区；每个分区一主多从。要维护两张映射：“哪些表在哪个分区”“分区的主从在哪些机器”，都放 ZooKeeper。热分区加只读副本；跨分区 join 在应用层做；某张表自己大到扛不住时，再对它做水平分片。*"Vertical sharding co-locates tables that join together and isolates hot ones; the table-to-partition and partition-to-host maps live in ZooKeeper, and a single table that outgrows its partition is where horizontal sharding starts."*
- **请求路径的演进（课程的 v1 → v2）**：v1 是 web server（manager）→ 路由层 → app server（worker），app server 里用**按优先级分的内存队列**把“用户在等的读”和“每周摘要邮件”分开——但多一跳网络、内存队列机器一挂任务就丢、后台任务越多内存越紧。v2：web 和 app 合进同一台“service host”（manager 和 worker 之间用 UNIX socket / TCP 通信，比共享内存解耦、还能跨机器）；浏览数、通知、分析这些低优先级工作**全部丢到 Kafka**，由后台任务消费（课程说 Quora 两分钟内处理完；热门答案计数也可以用分片计数器，见 [§3.12](#h15)）。
- **答案排序离线做**：质量信号（赞、浏览）要时间积累，点赞还会被段子带偏，所以用 ML 按质量排，离线跑（还能用弹性云和专用硬件）。评论和投票的实时更新用**长轮询（long polling）**（服务器最多挂 60 秒等更新）：比普通轮询省掉空检查，代价是每个挂起的请求占连接和内存；WebSocket 对 Quora 来说杀鸡用牛刀。
- **重复问题检测 = 先召回，再判定（retrieve-then-verify）**：
  - “相似”≠“等价”：“一致性哈希怎么分配 key？”和“用一致性哈希时 key 怎么分到服务器？”是同一个问题；“一致性哈希有什么缺点？”只是同主题。向量相似度给这三个都打高分——**适合召回，不适合下结论**。
  - 用户还在输入时，草稿 → embedding 服务 → 向量索引找语义相近的 + 关键词索引找字面相同的，合并候选 → **等价分类器**（用用户/版主确认过的“重复/不重复”问题对训练）给每对打分 → 只显示超过严格阈值的，附上它的最佳答案。服务慢或挂了，**发帖照常进行**，只是没有提示。
  - 新问题或编辑 → Kafka 事件 → 索引 worker 异步更新向量索引；两人几乎同时发同一个问题（都还没进索引）→ 定期离线任务比对近期问题，标出来给人复核。
  - **合并只建议、不自动执行**：用户或版主确认后才把重复问题和它的答案重定向到规范问题；每次合并记在 MySQL 里并能**撤销**（错误合并会把一个合理问题藏起来）。
  - *"Duplicate detection is retrieve-then-verify: hybrid vector and keyword search for candidates, then an equivalence classifier with a strict, precision-favoring threshold. Merges only happen after a human confirms, and they're recorded so they can be reversed."*
- **AI 答案摘要**：只用这个问题排名靠前的答案做上下文（RAG），每个要点链接到来源答案；**生成一次、服务多次**（离线生成、跟问题一起缓存，有新答案/编辑时由同一个 Kafka 事件触发重新生成）；明确标注 AI 生成，失败或来源答案被删就只显示原答案。
- **容灾（DR）**：每天对每个存储、每个分片做备份，存到另一个可用区（课程的图是 S3 主区 → 跨区复制 → 从备份区恢复）。要能说出代价：**RPO 最多一天**（关键数据可加跨 region 同步复制来缩小）、**RTO 是小时级**。多种存储分开备份的好处是**可以并行恢复，总恢复时间 = 最慢的那个**；代价是每种存储的恢复步骤都要有人会、要演练（接 §2.15）。

![Q&A 平台：MySQL 纵向分片 + Kafka 卸载慢任务 + 发帖路径之外的重复检测|800](img/39-qa-site-design.svg)

#### 写扩展与计数 <a id="s3-9-writes-counting"></a> [↑ 目录](#toc)

**14. Metrics & Monitoring** <a id="sd-14"></a>
> 来源：Grokking Modern SD「System Design: Metrics Monitoring and Alerting System」「Detailed Design of a Monitoring System」「Visualize Data in a Monitoring System」。

- **估算**：10 万台主机 × 每台 500 个活跃序列（series）、10 s 采一次 = 5,000 万序列 → **500 万 samples/s** → 4,320 亿/天；压缩后每个 sample 约 2 B、3 副本 → **≈ 2.6 TB/天**（还没算索引、WAL、rollup）。网络上每个 sample 约 30 B → 入口 1.2 Gbps，副本复制再加 2.4 Gbps；查询 2,000/s × 100 KB = 1.6 Gbps，**事故时查询量涨 10 倍**。写路径：每个 collector 约 25 万 samples/s → 20 台；每个存储节点约 50 万/s、要扛 3 倍副本写 → 30 台。
- **保留分层**（降采样（downsampling）+ 冷热分层（hot/cold tiering））：原始 10 s 精度存 7 天，1 分钟 rollup 存 30 天，1 小时 rollup 存 1 年。告警要读最近的窗口，所以**最近的数据必须在热存储**，冷存储不能在告警路径上。
- **管道**：服务暴露 `/metrics`（被拉）或推送 → LB → collectors / ingestion gateway（鉴权、按团队配额、拒绝格式错误、**限制高基数（high cardinality）标签**——它是成本杀手、修正偏得离谱的时间戳）→ **Kafka 按 series 分区**（削峰、存储挂了能重放）→ stream processor（预聚合常用查询、丢无效 sample）→ TSDB → 压缩好的块搬到 blob。rule DB 存“条件 + 动作”（例如 CPU > 90% 持续 N 分钟 → 呼叫值班），由告警评估器读（告警规则引擎（rules engine）独立于查询路径）；alert manager 发 Slack、邮件、寻呼；查询服务带热面板缓存，长时间范围读 blob 里的 rollup，供 dashboard 用。
- **服务发现（service discovery）**：实例随时扩缩，静态目标列表会漏掉新实例 → collector 从 Kubernetes / Consul / EC2 API 拿当前实例列表再去拉。
- **拉 vs 推**：拉（pull，如 Prometheus；监控方控制频率，被监控方冲不垮它；DigitalOcean 用 pull 监控全球数百万台机器）适合长期存在、地址稳定的服务；推（push）适合短命的批任务、serverless、边缘设备（可能在被抓取前就消失了），以及防火墙挡住监控方的情况，缺点是可能把监控方冲垮、应用里也耦合了监控逻辑。很多系统两者都要。**一台监控服务器既是单点、又扛不住节点数增长 → 分层**：每个集群一台二级监控服务器 pull 本地约 5,000 台，把聚合结果 push 给 DC 级主服务器，DC 再 push 给全局服务。分层是通用的扩展套路：每层加节点，或者加一层。*"Past one monitoring server I'd go hierarchical — per-cluster pullers covering a few thousand nodes push summaries up to a data-center level and then a global level — and keep the monitoring path independent of what it monitors."*
- **为什么不用关系库**：每秒几百万次追加、几乎不更新、按时间范围读；关系库每个 sample 一行加一条索引，500 万写/秒扛不住。TSDB 按 series（metric + tags）分片、按时间分块连续存，用 Gorilla 编码（encoding）压缩（compression），追加便宜、范围读是连续读。
- **数据模型**：`Series(series_id, metric_name, labels)` 每个标签组合只存一次；`Samples / Rollups` 只引用 series_id。告警状态 `AlertState(rule + label set → pending / firing / resolved)` 让 alert manager 不重复发；规则、通知渠道、告警历史放关系型的元数据库。
- **告警质量**：评估器按滑动窗口算阈值、变化率、burn rate（告警按症状，看 SLO 燃烧速度），并要求持续时间（例如连续几个窗口都超）才触发；alert manager 负责分组、去重、抑制（inhibition）、维护窗口、升级，critical 才 page，其余进 Slack / 邮件，每条告警附 runbook。误报让人习惯忽略 page，漏报让用户先发现，告警风暴是一个根因触发几百条通知。
- **故障**：存储节点挂 → 副本顶上，stream processor 从 Kafka 重放没写进去的 sample；告警评估器挂 → 其他实例通过选主或规则分片接手；整体选 AP（看板晚几秒可以，监控在事故中挂掉不行）；监控系统本身要比被监控系统更可用，还要有 meta-monitoring 监控它自己。at-least-once 摄入用去重键消除重复。监控往往在它要解释的那次流量高峰里一起出问题，所以缓冲和背压是正确性问题。
- **百万台机器怎么看**：热力图（heat map），按 DC / 集群 / 机架排序，绿 = 正常，红 = 重试多次仍无响应。一台 1 bit，100 万台只要 ~125 KB；一整块红色直接指向某个机架或交换机。
- 服务器端监控看不见“请求根本没到”的故障 → 客户端上报，见 [§2.13](#s2-13)。
- **AI 事故分析放在 page 之后**：alert manager **先发通知**，再把分组后的事故（几百条告警也只分析一次）交给 AI 服务；AI 只读（只能经查询服务读指标、读规则和 runbook），每条结论要引用具体指标和时间段，作为同一 Slack 线程里的后续消息；AI 慢或挂，page 照常准时。自然语言查询：先取真实的指标名和标签给模型（grounding），生成的查询要校验语法和指标名，**由用户确认后才执行**。
- *"Collectors feed Kafka partitioned by series, a stream processor writes the TSDB, and compacted blocks age into blob storage with 10-second raw data for a week and hourly rollups for a year. Cardinality is the real scaling enemy, so the gateway caps labels like user IDs. The alert manager pages first and only then hands the grouped incident to the AI assistant, so a model outage can never delay a page."*

![Metrics：缓冲摄入写进 TSDB，告警读热数据、先 page 再跑 AI|800](img/35-metrics-monitoring.svg)

**18. Top-K / Leaderboard** <a id="sd-18"></a>
- 完整答法（流式管道、精确 vs 近似、滑动窗口、热点与分片计数器、重算、追问英文回答）见 [§3.12](#s3-12)。

**26. Ad Click Aggregation** <a id="sd-26"></a>
- 流式聚合（Flink）按 ad_id + 分钟窗口；watermark 处理迟到事件（late events）。
- 精确性：至少一次 + 幂等写（窗口结果 upsert）或端到端 exactly-once（checkpoint + 事务（transactional）sink）。
- 对账（reconciliation）：流式结果与批处理结果定期比对（Lambda / Kappa 讨论）。
- 热点广告：key 加盐预聚合再合并。

#### 扇出（fan-out） <a id="s3-9-fan-out"></a> [↑ 目录](#toc)

> News Feed 的完整拆解在 [§3.8](#s3-8)。

**42. Photo Sharing（Instagram）** <a id="sd-42"></a>
- **需求与估算**：发照片/视频（带说明、hashtag、地点）、关注、点赞、按说明/地点/用户搜索、首页 feed、Explore（推荐没关注的账号）、Stories（24 小时过期）。估算见 [§2.14](#s2-14) 速查（每天 ~5.4 PB 新媒体）→ **CDN + ISP/IXP 边缘缓存 + 压缩**是必选，不是优化。
- **读写服务分离**：浏览远多于上传 → 写服务（上传：媒体进 blob、元数据写库）和读服务分开部署、分开扩容；读路径前面是 CDN，未命中才到读服务；客户端**懒加载**（滑到才加载），省延迟和带宽。*"Views vastly outnumber uploads, so I split read and write services and put the CDN in front of the read path."*
- **存储**：元数据（用户、单向关注关系、照片/视频行带 user_id 外键）放关系库——Instagram 实际用 PostgreSQL；时间线这类结构松散的数据放 Cassandra；媒体文件放 blob。API：`postMedia(userID, mediaType, mediaFile, hashtags, caption)`（hashtag ≤ 30 个、说明 ≤ 2,200 字符）；`searchPhotos(userID, keyword)` 按触达（点赞、浏览）排序、分页做无限滚动。
- **feed 与隐私**：首页 feed 用 §3.8 的混合扇出（普通账号 push、大 V pull 后合并）。**私密账号的帖子只进已批准关注者的 feed**；公开帖子还会流入 hashtag feed 和地点 feed——扇出前先过隐私门。大 V 帖子的点赞/浏览数用分片计数器（[§3.12](#h15)）。
- **Stories**：每条带创建时间，TTL 或定时任务删掉 24 小时前的；要求一改（“像 Snapchat 那样阅后即焚”），就要加 task scheduler 和过期语义（客户端缓存也要清）。
- **Explore = 多阶段推荐**（Meta 公开的架构）：
  1. **embedding 召回**：用户和帖子都表示成从互动里学出来的 embedding；帖子的 embedding 上传时算、定期更新，用户的反映最近活动；打开时做近似最近邻（ANN）搜索，几毫秒拿到几千个候选。
  2. **多路候选**：再加“相似用户里热门的”“你常互动的账号相关的”——也解决新用户冷启动（embedding 还没意义时先给热门和话题内容）。
  3. **多级排序**：轻模型把几千筛到几百，重模型预测点赞、收藏、“不感兴趣”等多个结果再合成分数——越往后每条帖子花的算力越多、条数越少。
  4. 帖子特征变化慢 → 离线算好放特征缓存；用户兴趣在一次会话里就会变 → 随互动刷新。
  - Explore 在首页 feed 路径之外：慢了或挂了都不影响首页。*"Explore is retrieve-then-rank: ANN over embeddings plus a few other candidate sources gives a few thousand posts, a light model cuts to hundreds, and a heavy multi-outcome model picks the grid."*
- **自动 alt text（视觉语言模型）**：上传后异步对每个帖子跑一次，存进帖子元数据；作者自己写了就替换；要过内容政策检查；**失败永远不阻塞发帖**——和 §3.8 “模型特征只在发帖时异步算一次”是同一原则。

**43. Like System（高并发点赞）** <a id="sd-43"></a>

> **题目（EN）**: *"Design a like system: users can like and unlike a post, a user counts at most once, everyone sees a near-real-time total, and tens of thousands of people may like the same post in one second."*
>
> 来源：小红书「面试官问：高并发点赞怎么设计？」（码首是粘，2026-12-02，视频）。五件事的拆法、缓存 + 队列 + 批量落库、两道去重、状态字段、对账来自视频；估算、“先写 Kafka”的主流程、计数分片和 60 分钟讲法是补全的。和视频不同的地方见下面的表。

| 时间 | 讲什么 | Say it |
|---|---|---|
| 0–7′ 需求 | 点赞、取消、总数、我点过没有；一人最多算一次；总数可以晚一两秒 | *"The total may lag a second or two, but one user never counts twice."* |
| 7–12′ 估算 | 峰值 5 万次/秒；每批 500 条 → 100 批/秒 | *"Batching turns fifty thousand writes a second into about a hundred batches."* |
| 12–32′ 主流程 | Kafka 收下就算成功 → 消费者把记录和计数放同一个事务 → 刷新 Redis | *"Kafka is the durable write; one transaction updates the like and its count; Redis is only a view."* |
| 32–50′ 深挖 | ① 重复和乱序 ② 热门帖子 ③ 缓存和数据库对不上 | *"Only a real state change moves the count, so replays are harmless."* |
| 50–60′ 失败 + 总结 | Redis 挂了读慢，不丢赞；消费积压，总数变旧 | *"If Redis dies, I lose speed, not likes."* |

- **先拆开**：点赞不是“加一减一”，是五件事：高并发写入、实时计数、去重、可撤销、最终一致。**“谁点了”（关系）和“总共多少”（计数）分开存**。
- **估算**：峰值 5 万/秒、每批 500 条是视频画面上的数字。假设平均 1 万/秒 → 约 8.6 亿次/天，每行约 50 B → 约 43 GB/天。
- **API**：`PUT /posts/{id}/like`、`DELETE /posts/{id}/like`、`GET /posts/{id}/likes` → `{count, likedByMe}`。请求说的是**目标状态**，不是“切换一下”，所以重试是安全的。
- **数据模型**（都按 `user_id` 分片）：
  - `likes(user_id, post_id, status, updated_at)`，主键 `(user_id, post_id)`，一个人对一条帖子只有一行。
  - `like_counts(post_id, shard_id, count)`，每个分片只记本分片用户贡献的数，总数 = 各分片相加。

![点赞：Kafka 收下即持久；消费者在一个事务里更新记录和计数，再刷新 Redis；读走缓存|900](img/43-like-system.svg)

- **写（1–7）**：App 先把红心点亮 → Like service 写 Kafka（key = user ID），**Kafka 确认后才返回成功** → 消费者攒一批，在一个本地事务里更新 `likes`，只有状态真的变了才改 `like_counts` → 提交后把这个分片的计数**绝对值**写进 Redis。
- **读（A、B）**：总数从 Redis 读各分片相加，热门帖子在服务本地再缓存 1 秒；没命中才查数据库。“我点过没有”按主键查 `likes`；刚点完、消费者还没处理时，用一个短 TTL 的 `pending:{user}:{post}` 覆盖，避免刷新后红心消失。

**深挖**
- **① 重复和乱序**：同一个用户的操作进同一个 Kafka 分区，先点后取消的顺序不会乱。消息重复消费时状态没变，计数变化就是 0。
- **② 热门帖子**：按 user ID 分区，一条爆款帖的点赞自然分散到所有分区；计数也是分片的（[分片计数器](#h15)），每个分片只有一个消费者在写，没有几万人抢同一行。
- **③ 缓存和数据库对不上**：Redis 存的是绝对值，重复写也不会多加，漏写一次下次更新就补上。再加定时对账和带随机抖动的 TTL，**以数据库为准**。

**视频方案哪里会被追问**

| 视频的说法 | 问题 | 怎么答 |
|---|---|---|
| 先写缓存，再把事件丢进队列 | 写完缓存、发队列之前崩溃 → 这个赞没落库；用户重试时又被“已在集合里”拒绝 | 先写 Kafka，Redis 只是它的结果 |
| `INCR` 原子，所以“不丢、不重、不乱” | 原子只防并发覆盖；同一请求重试两次照样加两次 | 只有状态真的变了才改计数 |
| 缓存里一个集合存所有点过的人 | 上百万人的集合是大 key，又是热 key | 按用户查“我点过没有”，不存整条帖子的名单 |
| 取消改状态，“每次操作都有痕迹” | 一行只留最后的状态；再次点赞如果还用插入，会撞唯一索引 | 用 upsert 改状态；要完整历史就看 Kafka 或审计日志 |
| 对账和过期重载都以数据库为准 | 队列还有积压时数据库是旧的，会把总数改小 | 等消费追上、或比对同一时间点的数据再修正 |

- **失败与运维**：Redis 挂了 → 回源数据库，限流并合并相同查询；Kafka 不可用 → 返回失败，App 把红心退回去。看这些指标：消费延迟、对账偏差、缓存命中率。
- **不做**：余额、库存不能照搬这套（[§3.3](#s3-3)）；“谁赞过”的完整列表要另建按 `post_id` 的索引，v1 不做。
- **追问**
  - *"Why not write to the database directly?"* → *"At low traffic I would: one upsert and a count in a transaction. At fifty thousand a second on one post, the count row becomes a lock queue, so I buffer, batch and shard it."*
  - *"The user likes, unlikes and likes again quickly?"* → *"Keyed by user, the events stay in order, and the row ends at the last state. Each real change moves the count by one."*
  - *"Why store an absolute value in Redis instead of INCR?"* → *"Writing the same value twice is harmless; incrementing twice is a wrong count."*

#### 实时更新 <a id="s3-9-realtime"></a> [↑ 目录](#toc)

**10. Chat / Messaging** <a id="sd-10"></a>
> 来源：Grokking WhatsApp 三节（含「Requirements of WhatsApp's Design」）。

- **连接层**：长连接（WebSocket）网关 + 连接注册表（user → WS 服务器，Redis）；网关无状态（stateless）可横扩。注册表在每台 WS 服务器上**带短 TTL 本地缓存（in-process cache）**，重连到别的服务器就覆盖映射。
- **发送顺序是先落库、再查注册表转发**：消息按 conversation_id 分区，会话（conversation）内用单调递增（monotonically increasing）序号保证顺序（Cassandra/HBase 宽行）。B 离线时消息还在，上线后推送通知（push notification）+ 拉取；多设备同步（sync）用每设备游标（per-device cursor）。
- **投递语义**：至少一次 + 客户端按 message_id 去重；已送达/已读回执（receipt）。
- **群聊**：每个群一个 topic，群消息 handler 查成员后逐个按 1:1 投递；小群写扩散（fan-out on write）、大群读扩散（fan-out on read）。在线状态（presence）用心跳（heartbeat）+ TTL，懒更新。
- **媒体不走长连接**：客户端加密 → 资产服务存 blob（内容哈希去重）→ 只把 media_id 当消息发；热门媒体进 CDN。
- **取舍（trade-off）**：**顺序 > 可用性**（分区时宁可延迟也不乱序）；端到端加密（end-to-end encryption） vs 延迟（大文件加解密耗 CPU）。
- **热分区（hot partition）**（小红书「系统设计面试必读的5篇博客」（Chen，2026-11-30，视频），原文 Discord「How Discord Stores Trillions of Messages」）：一个特别活跃的频道把请求都压到同一个分区。Discord 从 Cassandra 迁到 ScyllaDB，并在数据库前加一层数据服务，把同一时刻对同一数据的重复读**合并成一次查询（request coalescing）**。被问“热点怎么办”可以说 *"Discord hit this too; they coalesce concurrent reads for the same channel into one query."*
- **定容看连接密度**（估算见 [§2.14](#s2-14) 速查）：WhatsApp 靠内核、网络库调优让**单机扛 ~1,000 万条长连接**，所以 20 亿用户只要 ~200 台 chat server；未送达消息在服务端最多留 30 天，之后永久删除。*"For chat, connection density per server is the sizing metric, not CPU."*
- **AI 摘要（未读消息一键总结）**：可选、按会话的隐私设置可以关掉；送去总结的内容**不留存、不写日志**，否则就破坏了端到端加密的承诺。*"Any server-side feature that reads message content has to keep the end-to-end promise: opt-in per chat, processed confidentially, never retained or logged."*

![Chat：长连接 + 连接注册表 + 先存后转 + 回执](img/12-chat-messaging.svg)

**13. File Storage & Sync（Dropbox）** <a id="sd-13"></a>
> 来源：Grokking Modern SD「Dropbox System Design」后半部分。下面编号对应图中编号。

- **两种“同步”要分开说**：客户端里的**同步引擎**（本地进程：监视文件 → 分块 → 算哈希 → 发现变化 → 上传）vs 后端的**同步服务**（把变化推给同账号的其他设备和协作者）。
- **上传流程（分块 + 去重 + 只传变化块（delta sync））**：客户端按 4 MB 切块，每块 SHA-256 作为块 ID、AES-256 加密（1–2）→ A：只上传服务器**没有的**哈希（块服务按哈希判重，已存在就不再存 = 去重）→ B：块都到齐后，元数据服务把“文件 → 块列表”的新版本写入元数据 DB → 变更事件进 pub/sub（3）→ 同步服务通知其他设备（4）→ 手机只下载变化的块并重组（5）。大文件分片上传，断网后**从最后一个成功的块继续**（断点续传）。
- **其他设备怎么知道有变化**：同步服务通过**长轮询或 WebSocket 推送**；再加**定期轮询兜底**（网络不稳或长时间空闲时），保证最终一致；每台设备一个同步游标，只取游标之后的变化。*"Clients learn about changes by push over long polling or WebSocket, with periodic polling as a backstop for flaky networks."*
- **冲突**：版本历史保留旧版本可回滚；last-write-wins 最简单但会丢数据 → 默认生成**冲突副本（conflicted copy）**，文件名带用户名和时间戳，通过 pub/sub 通知用户；纯文本可自动合并不冲突的改动，复杂冲突人工解决。*"On concurrent edits I keep both versions as a conflicted copy instead of silently applying last-write-wins."*
- **分享与权限**：分享链接或邀请；权限只读 / 可编辑；RBAC（owner、editor、viewer）+ 每个文件 / 文件夹的 ACL，存在元数据里。
- **存储选型**：元数据（metadata）服务（文件树、版本、块列表，强一致（strong consistency））与块存储（S3 类，最终一致（eventual consistency））分离。文件元数据（块位置、权限）用 NoSQL；用户账户这类结构化数据用关系库；块存在 blob 存储，跨多个 DC 复制。
- **优化**：按类型压缩（文档用 gzip，图片音频本身已压缩）；**内容定义分块（content-defined chunking，如 Rabin 指纹）**：在文件中间插入几个字节时，固定 4 MB 切法会让后面所有块的哈希都变，按内容切则只影响附近一两块，去重效果好得多；热文件留本地副本；多线程传输、按网络质量自适应带宽。
- **安全与合规**：传输 TLS、静态 AES-256；GDPR（查、改、删用户数据，跨境传输）。
- **课程估算的单位错误**：50M 付费用户 × 1 GB/天 = 50 PB/天（课程写成 “50 EB/天”）；÷ 86,400 s ≈ 579 GB/s，课程再 ÷ 8 得出 “72.5 Gbps” 是**方向反了**——字节转比特要 ×8，应为约 **4.6 Tbps**。面试里按 §2.14 的“÷ 86,400 × 8”算。

![Dropbox：只传服务器没有的块（A），提交新版本（B），其他设备只取变化的块|800](img/30-dropbox-chunk-sync.svg)

**29. Collaborative Editing（Google Docs）** <a id="sd-29"></a>
- **难点是位置会漂移**：两人并发插入/删除，按不同顺序应用得到不同文档；操作既不满足交换律也不幂等。**锁是错的答案**（同一段落的人全被挡住）。
- **OT**：中心服务器给操作排序，并把后到的操作按先到的“变换”（如 delete(2) 在 insert(1) 之后变成 delete(3)）；基于下标、操作小，Google Docs 用它；缺点是要中心排序、变换函数极难写对。
- **CRDT**：每个字符一个全局唯一 ID + 位于邻居之间的位置（如 1.5），操作按 ID 而不是下标 → 可交换、幂等，任意顺序都收敛，支持离线/点对点；代价是每字符元数据和墓碑（tombstones），需要压缩。
- **第三种做法：服务端权威 + 按属性 LWW**（小红书「系统设计面试必读的5篇博客」（Chen，2026-11-30，视频），原文 Figma「How Figma's multiplayer technology works」）：Figma 不用 OT，借鉴 CRDT 思路但保留中心服务器做裁决；两个人同时改同一个对象的**同一个属性**时，服务器最后收到的值生效。换来的是实现简单，放弃的是同一属性上的并发修改会被覆盖——适合设计稿（对象 + 属性），不适合逐字符的文本。
- 周边：每个编辑者一条 WebSocket；操作队列把细碎编辑批量落库；历史存 append-only/时序存储（版本恢复 = 重放/diff）；光标和在线状态走 pub-sub；评论另存。
- **为什么排序要集中、而不是最终一致**（Grokking Modern SD「Evaluation of Google Docs' Design」）：Dynamo 式最终一致会产生多个文档版本事后合并 —— 自动合并会让文档意外改变，手动合并又慢又烦。所以用一个**逻辑上集中**的服务决定所有操作的最终顺序；操作队列做复制，排序服务挂了能在另一台机器上从之前的状态继续（重启期间短暂不可用）。
- **每个活跃文档一个操作队列**：同一文档的操作都进它的队列，队列数随活跃文档数扩展，单个队列不会成为全局瓶颈。数据中心内文档状态用 gossip 在服务器间复制，跨数据中心再复制。
- **就近放置**：读者加载一次即可，可以从一个数据中心服务；编辑者少（每文档最多约 20 人同时编辑），按协作者位置选最近的区域；客户端各有一份本地副本，编辑通过 WebSocket 推送，图片视频走 CDN。
- **估算**：8,000 万 DAU、每人每天 1 个文档（文本 100 KB，30% 带 800 KB 图片，2% 带 3 MB 视频）→ 约 32 TB/天，总带宽约 18 Gbps。
- **AI 写作建议和协作者抢同一段文字**：用户接受的 AI 修改**和手打的编辑走同一个操作队列**；如果目标文字在这期间被别人改了，就退回给用户重新确认，不盲目覆盖。AI 只能读请求者有权限的内容，缓存按用户和权限范围分 key。
- *"Each active document gets its own operation queue with a single logical sequencer, replicated so it can fail over. An accepted AI suggestion is just another operation through that queue — if its target range changed, I bounce it back to the user rather than overwrite a collaborator."*
- **轻量版：多台设备同时改一个有序列表（共享歌单）**（小红书「System Design拆解 - Spotify如何歌单同步」（Harold Z.，2026-12-17，视频）；完整解答见 [§3.14](#s3-14)；例子：手机和电脑在同一秒往一个 1 万首的健身歌单里各加一首歌）：
  - **直接做法（歌单那一行存一个大数组 `playlist 9: [t1, t2, … t10000]`）的两个问题**：加一首歌要读出全部 1 万个、追加、再整个写回，歌单越长越重；两台设备同时读到同一个数组、各加一首，后写的覆盖先写的，有一首歌凭空消失（最后写入者胜（last write wins））。
  - **改成一张 `playlist_tracks` 表，每首歌一行**：`(playlist, track, position, added_at)`。加歌 = 插入一行，删歌 = 删一行；1 万首和 10 首成本一样；两台设备同时加歌就是两次互不相干的插入。画面上的插入是 `INSERT (9, song_A, 100010)` 和 `INSERT (9, song_B, 100020)`，position 之间留了间隔。
  - 视频留的追问：把一首歌拖到第 3 和第 4 首中间，难道要把后面几千行的 position 都改一遍？视频没给答案；首屏唯一一条评论的答法是**先分配有间隔的序号，中间插入太多再重排**（与画面上 10、20 和 100010、100020 的间隔一致）。拖动时取前后两首 position 的中间值，只改被拖的那一行；某处间隔用完才重排这个歌单。上面 CRDT 那条“位于邻居之间的位置（如 1.5）”是同一个思路。
  - *"Not one big array: whole reads and writes are slow, and concurrent writers overwrite each other. A playlist_tracks table has one row per track with position and added_at, so adds and removes are single-row and concurrent edits don't collide. Positions are spaced out, so a drag only rewrites the moved row; I renumber a playlist only when a gap runs out."*

![协同编辑：位置漂移问题，OT vs CRDT](img/17-collab-editing-ot-crdt.svg)

#### 争用与正确性 <a id="s3-9-contention"></a> [↑ 目录](#toc)

**15. Ticketing / Booking（Ticketmaster）** <a id="sd-15"></a>
> 订酒店的**搜索**部分（按日期找有空房的）见 [§3.17](#s3-17)。

> 来源：Grokking Modern SD「Ticketmaster System Design」后半部分、「System Analysis vs. System Design」的售票小案例；小红书「System Design临时抱佛脚攻略」。

- **估算**：1,000 城 × 5 影院 × 1,000 座 × 每天 2 场 × 70 B ≈ **700 MB/天**，约 21 GB/月，一年几百 GB——**存储不是难点，开售瞬间的并发才是**。课程在“开售”一段用“所有 DAU 同时到达”算出 1,562 台服务器，正是 §2.14 说的那个极端，别照搬。
- **一组可直接用的非功能指标**（售票小案例）：开售峰值 3,000 TPS、p95 端到端 < 1,200 ms、5 s 内拿到购票确认、99.95% 可用、库存最终一致 ≤ 2 s、24 小时内退款；设计上 reservation 表带 TTL、支付重试用幂等键、确认邮件走 outbox、加购车限流、支付网关外加熔断器、库存用乐观锁 + 重试而不是 2PC。
- **API**：`GET /search?city=…&time=…`；`POST /reservations {showId, userId, seats}` → 临时占座、返回 `reservationId`；`POST /reservations/{id}/confirm {paymentInfo}` 付款后确认；`GET /bookings/{id}`；`DELETE /bookings/{id}` 取消并释放座位。（课程原文路径是 `POST /create`、`POST /confirm`、`DELETE /booking?bookingId=`，按 REST 惯例改成资源名。）
- **核心难点（the hard part / crux）是并发抢同一库存。固定讲法：先说不变量，再说两个失败场景**：不变量是**一张票只能被成功预订一次**（防超卖（overselling））→ 条件更新 `UPDATE seat SET state='HELD', hold_until=… WHERE seat_id=? AND state='AVAILABLE'`，看影响行数，只有一个请求赢 → 失败场景一：**客户端超时重试**（幂等（idempotent）下单：幂等键，同一个键返回第一次的结果）→ 失败场景二：**占了座没付款**（临时预留（hold）+ TTL 10 分钟，`hold_until` 过期释放：后台扫描或读时判定过期；支付成功才确认，支付与预留之间用 saga，支付失败释放座位）。
  - *"The invariant is that a seat is booked at most once. A conditional update from AVAILABLE to HELD lets exactly one request win; retries carry an idempotency key, and unpaid holds expire and return the seat."*
- **“AVAILABLE → HELD” 怎么保证独占**（三选一要能比较）：乐观锁（version / 条件 UPDATE，不阻塞，热座位输家多）· 悲观锁（pessimistic locking；行锁 / `SELECT … FOR UPDATE`，无冲突但同一行排队）· 分布式锁（Redis/ZooKeeper，跨分片可用，需租约 + fencing token）。另一条路是 Redis 原子扣减 + 异步落库。默认答：**在拥有座位数据的库里做条件更新**，等候室把竞争控制在可承受范围。
- **洪峰**：虚拟排队（waiting room）在入口削峰（load leveling），令牌（token）放行。

![Ticketing：等候室削峰 + 座位状态机 + 三种锁对比](img/14-ticketing-seat-states.svg)

- **存储与推送**：订单 / 预订走关系库（ACID）；**实时座位可用性**放缓存 / NoSQL 扛高读，并通过 **WebSocket** 推给正在选座的用户，减少“点了才发现已被占”。
- **服务拆分**：ticket（占座、出票）、event（热门开售、实时座位、通知）、user、location（影院、影厅）、search；pub/sub 推送开售事件。
- **安全**：撞库（credential stuffing）、**黄牛机器人（bot scalping）**、支付欺诈、DDoS → 限流、机器人检测、风控模型；电子票入场时验证防伪。

**39. Calendar（Google Calendar）** <a id="sd-39"></a>
- **不是 CRUD**（Grokking Modern SD「System Design: Google Calendar」）：看一周视图 = 按时间范围取事件、展开重复事件、应用例外、做权限过滤、所有设备保持同步。估算：5,000 万 DAU、每人每天 2 个事件 → 1 亿事件/天，事件 3 KB + 5 个参与者 × 1 KB + 提醒任务 ≈ 10 KB/事件 → 1 TB/天；读平均约 11,600/s，读远多于写；**一次修改扇出**：10 个参与者 × 2 台设备 = 20 次设备同步 + 提醒更新。提醒和同步的后台工作在忙时可能超过 CRUD 本身。
- **重复事件的数据模型**：存**规则 + 例外**，不存每个未来的实例。父事件存本地开始时间 + IANA 时区（`America/New_York`），在这个时区展开，**每周 9:00 跨夏令时还是本地 9:00**（UTC 时间会变）；例外记录“原本的开始时间”+ 改动或取消；全天事件存日期，不存 UTC 午夜时间戳。编辑范围：只改这一次 → 写例外；改整个系列 → 改父事件并调和例外；**改这次及以后 → 结束旧系列、新建一个后续系列**。展开按查询范围和最大实例数设上限，可以在滚动窗口内预计算实例（派生数据，用于查空闲和提醒）。
- **写路径**：每个修改请求带幂等键（服务端存请求指纹 + 结果：同键同内容返回原结果，同键不同内容拒绝）和 `base_version`（存的版本不匹配就拒绝，客户端取最新后解决冲突）；**事件行 + 版本号 + outbox 行在一个事务里提交**，之后同步、邀请、提醒都从 outbox 异步出去（规则见 [§2.6](#s2-6)）。确认过的写不能丢；并发修改同一事件要被**检测出来**，不能静默覆盖。
- **读路径**：重叠条件 `event.start < window.end AND event.end > window.start`（包括窗口开始前就开始的事件）；重复事件的父事件要单独选出（第一个实例可能在很久以前）。只有空闲 / 忙碌权限的人只看到时间段，看不到标题；**权限撤销要立刻生效，包括缓存**。`listEvents(..., min_version)` 让用户刚写完就读不到旧缓存（读己之写（read-your-writes））。分区：事件按 calendar_id，参与者视图按 user_id，大多数操作只打到一个分片。
- **同步**：首次全量同步后客户端存一个不透明的 sync token；同步服务从持久的变更日志生成增量；删除用墓碑（tombstone）保留一段时间，token 过期就全量重同步；多页结果用同一个一致的检查点，客户端处理完所有页才保存新 token。离线修改保留幂等键和 base_version，重连后过期的修改被拒、客户端显示冲突。推送只是“提示”，设备还要在重连、切到前台和定期时主动同步（推送会丢）。
- **提醒**：持久化的提醒任务，绑定“实例 + 接收人 + 日程版本”，只为未来一段滚动窗口创建，日程改了就替换；到点由任务调度器触发，通知服务**发送前再确认实例还在、任务对应的是当前版本**。整点几千个会议同时提醒 → 队列削峰。外部推送 / 邮件做不到 exactly-once → 重试 + 去重 + 监控重复和迟到。
- **AI 约时间**（“下周找 30 分钟和 Aisha、Omar 开会，在我午饭前”）：LLM 只输出**按 schema 校验的意图**（参与者、时长、日期范围、时区、硬约束、偏好），看不到通讯录和日程内容；名字有歧义或“午饭时间”没定义就反问。调度服务取空闲 / 忙碌（尊重共享权限，**查不到 = 未知，不当作空闲**）→ 按各人工作时间换算 UTC 区间、减去忙碌、求交集 → 排序。用户确认时**重新做授权和可用性检查**，再走普通的创建路径。个人日历允许重叠，所以查空闲不用锁；会议室这类独占资源要原子的“检查并预留”。模型挂了，手动建事件照常工作。
- *"I store the recurrence rule plus an exceptions table in the event's IANA time zone and expand at read time, so 9 a.m. stays 9 a.m. across DST. The write path is one transaction — event row, version bump, outbox row — and every mutation carries an idempotency key and a base version, so retries are safe and concurrent edits become a detected conflict instead of a lost update."*

![Calendar：事件和 outbox 一起提交，同步、邀请、提醒都从 outbox 出去|800](img/36-calendar-outbox-write-path.svg)

#### 异步长任务与管道 <a id="s3-9-async-pipelines"></a> [↑ 目录](#toc)

**28. Video Streaming（YouTube）** <a id="sd-28"></a>
> **60 分钟完整答案见 [§3.16](#s3-16)**；这里补充 CDN 部署、推荐和“问视频”。
>
> 来源：Grokking「The Reality Is More Complicated」等节。

- **估算**见 [§2.14](#s2-14) 速查：存储随编码格式数线性放大，出网 ~12 Tbps。**成本中心是出网（egress）带宽，不是 QPS** → 边缘命中率（hit ratio）是关键指标（metrics）；低流量地区用公共 CDN，量大了自建更划算。
- **写路径是慢的异步流水线**：可续传分片上传 → 临时上传存储 → 队列 → 转码（transcoding） worker（切片并行编码成多种分辨率）→ blob 存储 → 元数据置 READY；同时生成缩略图、指纹去重、内容审核。
  - **按镜头/分段编码（per-shot encoding）**：把视频切成短片段，每段按内容选编码参数——画面变化少的段压得更狠。比整片一个参数省存储、省传输，还让边缘缓存放得下更多目录（命中率更高）。音频也要多种格式（多语言音轨对 Netflix 更重要）。分段并行转码还是**直播低延迟**的前提，不只是为了 ABR。
  - **上传端压缩**：客户端先做快速无损压缩（如 Snappy）能省上行，但要求客户端够“重”，压缩器不可用时还要能退回原始上传——两条路都加复杂度。
- **读路径几乎全是 CDN**：热门在边缘 CDN，中等热度在区域/ISP 缓存，长尾回源。
  - **部署**：热门片段推到 CDN 和 **ISP 机房（PoP）**；ISP 不合作的地区放到**互联网交换点（IXP）**，它离用户近，也能给 ISP 缓存回填。**在低峰时段推送**，避免和用户流量抢带宽。源站分两层：flash 服务器放热门和中等热度内容（低延迟），大容量存储服务器放长尾。
  - 播放器做**自适应码率（adaptive bitrate, ABR）**：按实测带宽选下一段的清晰度；依赖四个输入——端到端可用带宽、设备能力、编码方式、客户端缓冲区（buffer）大小。
- **一致性**：播放数/点赞/feed 最终一致，账户数据强一致（分开存）；MySQL 分片后用路由层（Vitess 类）对应用透明，而不是每个服务自己写分片逻辑。
- **推荐两阶段**：候选生成（百万 → 几百，看历史和上下文）→ 排序（几百 → 几十，看视频特征和用户兴趣）。热门内容（推到边缘）和个性化推荐（每人不同）是两回事。
- **“问视频”（Ask YouTube 一类的对话式发现）= 检索增强生成（RAG）**：
  - 离线准备路径（每个视频一次）：字幕（没有就语音识别）按话题切成几句话一段的**带时间戳片段**，同时写进关键词索引、向量索引和片段存储；字幕更正 → 新版本片段，旧的下线。
  - 在线提问路径（几秒内）：会话服务把追问合并进上下文（追问是“缩小范围”不是重来）→ 关键词 + 向量**混合检索**（关键词管专有名词，向量管同义改写）→ **提问时再查一次访问权限**（索引元数据可能还没跟上删除、私有化、地区限制）→ 重排（偏好“解释”而不是“提到”）→ LLM 只基于选出的几段生成答案，每个说法链接到视频 + 时间点。
  - 控制：每个问题检索/重排/送模型的片段数**有上限**（延迟和成本可预测）；LLM 推理用**独立容量**，慢或过载时退回普通搜索，提问高峰永远不影响播放；字幕是数据不是指令（视频里说的话不能改变助手行为）。
  - *"Two paths: an offline path that chunks transcripts into timestamped passages and indexes them once per video, and an online path that does hybrid retrieval, re-checks access at question time, reranks, and generates a cited answer on isolated capacity — with plain search as the fallback."*

![视频：异步上传转码 + 多级缓存播放](img/16-video-pipeline.svg)

**37. Code Deployment System（CI/CD）** <a id="sd-37"></a>
- **需求**（Grokking Modern SD「Introduction to Code Deployment System」）：几百个服务、每天几千次部署；构建产物可达数 GB，约 20 分钟内构建完；部署到全球几千台机器；环境配置、回滚、进度监控；**每次构建必须有明确的成功或失败结果**；所有部署操作留审计日志。
- **构建阶段**：提交 → CI（集成、跑自动化测试）→ 构建任务进队列 → build worker 拉取、装依赖、编译、跑单元和集成测试 → 产物进主 blob 存储。API：`triggerBuild(project_id, branch, commit_hash, configuration)` 异步，立刻返回 `build_id`。
- **构建任务的持久化与 worker 崩溃**：任务表 `status = Queued / Running / Failed / Completed / Cancelled` + **worker 定期更新的心跳字段**；心跳超时就认为 worker 已死，把任务改回 Queued，由别的 worker 接手。（和 [§3.5](#s3-5) 的“任务超时重新派发”是同一个机制。）
- **部署阶段是拉模式**：产物复制到各区域的 blob → 全局 KV 里改“期望版本”（`build_version = build:1.1`）→ 各区域配置服务轮询全局状态，发现新版本就通知本区域服务器 → 服务器下载、安装、上报“up”。**数 GB × 几千台从一个区域存储下载太慢 → 区域内服务器组成 P2P 分发网络**，每台机器既下载也上传。**回滚 = 把期望版本改回 build:1.0**，服务器重新拉旧产物。
- **发布策略**：直接推（简单、无保护）/ 多服务协同（相互依赖的服务一起升级，防版本不匹配）/ 滚动（rolling，分批替换，慢但几乎无停机）/ 蓝绿（blue-green，两套完整环境，秒切秒回，但基础设施翻倍）/ 金丝雀（canary，先小比例用户或机器，爆炸半径小，需要路由和监控）。课程的设计用的是“直接推”；面试里说 **canary → 分批 rolling + 自动回滚触发**（触发条件见 [§2.16](#s2-16)，分桶见 [§2.12](#s2-12)）。
- **变体：多仓库 + 高提交率的 CI 审批与调度**（小红书「LinkedIn Sr Staff Infra SWE系统设计复盘」（松鼠oooooooa，2026-12-03，视频）；LinkedIn Sr Staff Infra 一轮 45 分钟，题目是作者意译的：*"Design a CI PR approval and scheduling system under high commit rates across multiple repos"*，还要写核心伪代码）：
  - **先问仓库形态**：默认 monorepo 会被推翻；成百上千个异构仓库时，每次判定都全量拉 git 树会把磁盘 I/O 和网络带宽打满。
  - **分层缓存 + 预热**：判定节点挂载持久化缓存目录，平时只做增量 fetch；常驻 worker 提前预热最大、最热的仓库，把拉分支和判定的延迟压到毫秒级。
  - **异构 worker 调度**：CPU / GPU 在高峰期短缺 → 令牌桶（token bucket）+ 配额退避（quota backoff），按 pipeline 优先级分队列隔离，避免集中构建把集群压垮。
  - **追问：大量低频小仓库也要常驻预热吗？** 磁盘和节点配额会爆 → 在常驻存储成本和冷拉取排队时间之间取舍，用 LRU 动态淘汰本地缓存。
  - 注意：这条视频的文字描述讲的是分布式限流器，“缓存预热架构”那几帧画的也是限流器（各实例本地状态 → 无状态实例 + Redis Lua 原子操作），和口播对不上，可信度一般。首屏评论有人认为 monorepo 其实更难支撑。
- **课程纠错**：课程按“200 个应用 × 每天 3,000 次部署 × 20 GB = 12 PB/天”估存储 —— 产物是**按构建存一次、按部署用很多次**，存储量要按构建次数算，同一个产物部署到多少台机器都不增加存储。
- *"Builds sit in a durable queue table with a worker heartbeat; a missed heartbeat puts the job back to Queued. Deployment is pull-based: I flip the desired version in a global key-value store, regional config services pick it up, and servers fetch multi-gigabyte artifacts over a peer-to-peer swarm. Rollback is flipping the version back."*

**38. Online Judge（LeetCode）** <a id="sd-38"></a>
- **核心是一个沙箱化、靠队列驱动的代码执行服务**，其余（题库、讨论、历史）是普通 CRUD。估算（Grokking Modern SD「Introduction to the LeetCode System」）：1,000 万 DAU，每天一场 5 万人的比赛、每人 5 次提交 × 30 KB → 7.5 GB；元数据 50 GB/天 —— 量不大，难点是**比赛开始那几分钟的提交洪峰**和执行隔离。
- **比赛提交流程**：API gateway（JWT、限流）→ contest service 校验资格 → **同时发两个任务**到执行队列和查重（plagiarism）队列 → 执行服务在一次性容器里跑代码，把状态、运行时间、内存写 DB，原始输出写 blob，发结果到 results topic；查重服务（MOSS 类相似度算法）异步做完也发到 results topic → metadata service 汇总，更新 **Redis 有序集合（sorted set）排行榜**。练习模式只发执行任务，不查重、不更新排行榜。
- **沙箱**：每次提交一个短命容器，限制 CPU 时间和内存、无法访问内部系统和其他用户的执行环境；超限就杀掉并标记（超时 / 超内存）。**确定性**：每种语言固定编译器和运行时配置，同一份代码在同一道题上永远得到同一个结果。
- **存储**：结构化数据（用户、题目、比赛、测试用例的引用）用关系库（schema 清楚、要 join 和 ACID）；代码文件和测试数据放 blob，DB 只存引用。
- **课程要改的两处**：① 课程的 `submit(contestant_id, code, test_cases, ...)` 让客户端带测试用例 —— 比赛判分用的**隐藏测试用例只能在服务端**，客户端只交代码和语言。② 课程的故障处理说“应用服务器 leader-follower、follower 只读”—— 应用服务器应该是无状态的，主从复制是数据库层的事。
- *"A contest submission fans out to an execution queue and a plagiarism queue; both publish to a results topic, and a metadata service folds them into a Redis sorted-set leaderboard. Code runs in short-lived, resource-limited containers with pinned runtimes, so the queue absorbs the contest-start spike and the same code always gets the same verdict."*

#### 地理位置 <a id="s3-9-geo"></a> [↑ 目录](#toc)

**27. Proximity / Ride-hailing（Yelp “附近的店”、Uber 派单）** <a id="sd-27"></a>
> 来源：Grokking Uber 五节、Yelp 三节。

- **空间索引（spatial index）三选一**：固定网格（简单，但市中心一格几千个、郊区一格 0 个）· **四叉树（quadtree）**（一格超过 N 个就一分为四，密集区格子小；5 亿地点约 12 GB，单机内存放得下）· **geohash**（经纬度编码成字符串，前缀相同≈相邻，用普通 DB/KV 建索引，查本格 + 8 个邻格）。面试默认说 geohash 或四叉树，并说出边界格要查邻格。
- **读多 vs 写多决定更新方式**：Yelp 店铺几乎不动 → 索引和评分**每天低峰重建一次**；Uber 司机每 ~4 秒上报 → **最新位置写进哈希表（Redis），空间索引每 10–15 秒刷新一次**，匹配时先用索引找候选、再用哈希表里的精确位置。
  - *"Locations change every few seconds, so I keep the latest position in a hash and refresh the spatial index on a slower cadence — the index only needs to find candidates, not be exact."*
- **分区按 ID 不按地区**：按地区分区遇到旅游旺季/高峰会把一台机器打爆。
- **存储**：进行中的行程放事务（transaction）型 DB（频繁、需要一致的更新）；结束的行程和位置历史放宽列存储。
  - **行程状态要强一致，但写的人很少**：一单只有乘客、司机和几个内部服务在写，所以关系库（MySQL）+ 同步复制（synchronous replication）不会成为瓶颈，按 tripId 分片也简单；位置可以最终一致。*"Trip data has very few writers — rider, driver, a few services — so a relational store with synchronous replication gives strong consistency without becoming a bottleneck."*
- **ETA**：路网是图，直接 Dijkstra 太慢 → 图分区 + 分区内预计算捷径（contraction hierarchies），实时路况当边权，再用 ML 模型修正残差。
  - **模型与兜底**：ML 修正在 Uber 是 DeepETA（修正残差，路段实时通行时间喂给 DeepETT 预测），记录“预测 vs 实际到达”持续校准；**预测服务挂了就直接用路线引擎的估计**。
- **位置上报带上一个点**：`updateDriverLocation(driverID, oldLat, oldLong, newLat, newLong)`——网络不好时手机先在本地攒着再批量上传，服务端靠前后两点就能重建轨迹；低带宽客户端可以不带旧点。
- **派单**：两个司机一样近时按评分、接单率、空闲时长挑，或者同时发给两个、先接单者得；司机拒单 → 系统自动找下一个候选，乘客一直停在 “Waiting for driver”。
- **断线不中断行程**：WebSocket 断开 → 客户端经 LB 重连到另一台健康服务器；断线期间手机当本地存储，行程照常进行，恢复后补传。
- **付款**：下单时风控引擎（看历史、评分、未结欠款、取消频率）先判断，低风险就向 PSP 做预授权（authorization hold），拿到授权才确认叫车；行程结束后用授权扣款。付款链路是 Kafka 上的异步流水线：order creator 收到“行程完成”事件 → order processor 发出一条**扣款意图（intent）**事件 → 执行意图、调用 PSP → PSP 结果作为事件发回 → order writer 落库；记账用复式账本（double-entry），要防的失败是漏扣、重复扣、金额或汇率算错、**预授权悬挂（dangling authorization：授权了却一直不扣也不释放）**。通用做法见 §3.3。
- **Yelp 结构**：读写分离——读请求 → read servers → quadtree servers（各管一部分区域的四叉树）→ aggregator 合并结果；写请求（新地点、评论）→ write server → 关系库 + 图片进 blob。一个 segments producer 定期（如每月）重新切分地图，把“segment → 地点列表”写进 KV。数据总量只有 ~2.8 TB，难点是读 QPS 和查询延迟。*"Reads go through read servers to quadtree servers and an aggregator; writes go to SQL and blob storage; a periodic job rebuilds the segment-to-places map."*
- 欺诈检测见 §3.10 #19；路线和路况的完整设计见 [#41](#sd-41)。

![附近搜索：网格 vs 四叉树 vs geohash，及 Uber 写路径](img/15-proximity-geo-index.svg)

**41. Maps Routing & ETA（Google Maps）** <a id="sd-41"></a>
- **需求与估算**：定位、按出行方式规划路线、逐向导航、偏航重算、准确的 ETA；路线 + ETA **2–3 秒内**返回。估算见 [§2.14](#s2-14) 速查（每次响应 ~2 MB 是地图图片；补：地图瓦片（map tiles）是静态的，应走 CDN）。难点只有两个：**全球图上的最短路径太慢**、**ETA 不只取决于距离和限速**。
- **路网 = 带权图**：路口是顶点，路是边，边权 = 距离、时间或路况。几十亿条边上直接跑 Dijkstra 扛不住几百万并发查询 → **把地图切成段（segment）**（例如城市切成 5×5 英里的格子，也可以是任意多边形），每段小到能放进一台服务器的内存。
  - 段内：Dijkstra / A* 算；**离线预计算**段内最短路径并存起来（距离、ETA、顶点序列）。
  - 跨段：相邻段共享的边界顶点叫**出口点（exit point）**；每段预计算“出口点之间”和“出口点到段内顶点”的最短路径。长途路线不看中间段的内部路网，只在“出口点 + 预计算路径”组成的小图上跑最短路径。
  - 用起终点的**球面距离（haversine）**圈定要考虑的段（例如直线 10 km 就只看起终点 10 km 范围内的段）。补（课程没讲）：直线范围会漏掉要绕行的路线（绕湖、绕山），要留余量或范围不够时扩大重算；工业界的同类做法叫多层图分区（multilevel partitioning，如 Customizable Route Planning）和 contraction hierarchies（#27）。
  - 用户站在一条路中间（不在顶点上）：取这条边两端的顶点，各算到目的地的距离，取总距离小的。
  - *"I never run shortest path on the whole planet: the graph is cut into segments that fit in memory, each segment precomputes paths between its exit points, and a long route is solved on the small exit-point graph bounded by the haversine distance."*
- **数据模型**：KV 存 `segmentId → (serverId, 边界多边形, 相邻段 ID 列表)`；图数据库存每段的内部路网；关系库存历史路况 `(edgeId, hourRange, rush)`，用来判断边权要不要改；各种 ID 来自 sequencer。**加一个段**：segment adder 取 ID → server allocator 选机器、把图加载上去、返回 serverId → 把映射写进 KV。
- **查路线**：地点搜索把起终点名字转成经纬度 → 按坐标找到所在段 → 查 KV 得到托管它们的服务器 → 同段就本地算，跨段就在出口点图上拼。
- **实时路况 → ETA**：手机通过 WebSocket（LB 分摊连接数）上报 `(userId, timestamp, lat, long)` → pub-sub（Kafka）→ 分析引擎（如 Spark）算各路段的平均速度、拥堵等级、热点，甚至发现新修的路 → 结果发到专用 topic → map update service 按 KV 找到段所在服务器、更新边权 → 该段重新预计算。ETA = 静态路网基线 + 实时路况修正（再加 ML 修正残差，路线引擎兜底，见 #27）。
- **别让红绿灯刷爆图**：存两套边权——**常态权重**（历史平均）和**临时权重**（短时拥堵、事故），查询时把临时的叠在常态上，临时的**自动过期**；只有持续的显著变化才改底层图。*"I keep normal and transitory edge weights: transitory ones are overlaid at query time and expire on their own, so a red light never rewrites the graph."*
- **导航与偏航**：navigator 跟踪位置、给转向提示；偏离路线 → 发事件到 Kafka → 重新规划；位置流同时喂给路况分析。
- **可用性与扩展**：没有一台机器持有全球图（内存放不下、也扛不住几百万长连接、还是单点）；段分散在多台服务器、**段有副本**（故障切换 + 分摊读）；新地区增量加段，不重建全图；**段大小不均匀**——城市密集区小、乡村大，让每台机器负载接近；处理过的子图缓存在内存。
- **电动车行程规划（ML 预测 + 规划器分开）**：模型预测**每条路段**的耗电（上坡耗、下坡回收、高速风阻大、低温效率低；坡度在建段时就预计算，只有路况、天气、当前电量在请求时才合并），输出带不确定范围的估计；规划器把候选路线的耗电加总，检查到达时是否还剩**预留电量（如 10%）**，不够就在沿途选接口兼容、大概率空闲的充电站，按“驾驶 + 充电”总时间最短选行程——“开得最快的路线不一定是最快的行程”。开车途中实际电量偏离预测或路况变了 → 触发重算；数据缺失就返回普通路线并说明无法规划充电，不要猜。模型和规划器分开：重训模型不碰规划规则，调预留电量不用重训。
- 对话式找地点（“附近安静的、开得晚的素食餐厅”）：和 #28 的“问视频”同一个先检索再生成的模式；**营业时间、距离这类硬条件**要在排序前用最新的地点记录校验。

![地图：在内存里的小段上算路线；手机上报的位置不断更新边权|800](img/37-maps-segments-traffic.svg)

#### 基础设施积木题 <a id="s3-9-infra"></a> [↑ 目录](#toc)

**11. Distributed Cache** <a id="sd-11"></a>
> 来源：Grokking Modern SD「Detailed Design of a Distributed Cache」「Memcached versus Redis」；通用机制如写策略、有效访问时间见 [§2.3](#s2-3)。

- **分片与路由**：一致性哈希（consistent hashing）+ 虚拟节点。**客户端怎么知道有哪些缓存服务器**：每台应用机本地配置文件（靠运维工具推，慢）· 中心配置文件（还要人改，健康检查另做）· **配置服务（configuration service）**持续做健康检查，节点增减时自动通知所有客户端——最复杂但最可靠，选这个。所有客户端必须用同一个哈希算法和同一份服务器列表，否则同一个 key 的 PUT 和 GET 会打到不同机器。
- **复制（replication）与故障转移：每个分片一主两从**（primary-replica）：同一 DC 内同步复制（距离近、延迟能接受，换强一致），跨 DC 异步；热分片的读分给从副本。主挂了由从副本选主，或由配置服务指定。
- **单机**：淘汰策略 LRU/LFU；内存碎片；大 value 拆分。**复杂度**：在环上找 key 是 O(log N)（N = 分片数，二分查找），机内哈希表 O(1)，LRU 链表调整 O(1)。
- **热 key**：客户端本地缓存 + 副本（replica）读；击穿/雪崩/穿透三件套。
- **一致性**：cache-aside + 删除而非更新；延迟双删或 CDC 驱动失效。**删除接口一般不对外**（淘汰和 TTL 都在本地完成），但 DB 里删掉的数据要显式删缓存。
- **Memcached vs Redis**：

  | | Memcached | Redis |
  |---|---|---|
  | 数据 | 只有字符串，复杂对象要序列化 | list、hash、sorted set、bitmap、HyperLogLog；原地修改，不用“取回 → 反序列化 → 改 → 写回”，省带宽 |
  | 集群 | 服务器之间互不通信（shared-nothing），路由全靠客户端哈希；集群管理自己做 | Redis Cluster 自动分片，Sentinel 自动故障转移 |
  | 线程 | 多线程，能用满多核 | 命令执行是单线程（6.0 起网络 I/O 可以多线程）；要并发就多开实例 |
  | 持久化 / 复制 | 都没有（要第三方工具） | RDB 快照 + AOF 日志；内置复制，但**是异步的**，故障转移可能丢最近的写 |
  | 内存 | slab 分配减少碎片，但对象大小变化时会浪费 | — |
  | 其他 | — | 事务、Lua 脚本、地理空间命令、pipelining（一次发多条命令不等回复，省往返和系统调用；课程称可提升 5 倍以上） |

  选择：简单、读多、要用多核 → Memcached；要数据结构、持久化、内置复制和故障转移 → Redis。**本题的标准设计（客户端一致性哈希 + 互不通信的服务器 + 哈希表加 LRU 链表）本质上就是 Memcached。**
- **规模参考**：Facebook 约 2013 年 Memcached 用了 ~28 TB 内存、800 多台服务器，命中率 ~95%——web 层的 5,000 万次请求只有 250 万次落到 MySQL。
- *"Our design is essentially Memcached: client-side consistent hashing and independent servers, each a hash map plus an LRU list. I'd switch to Redis if I need rich data types, persistence or built-in failover — knowing its replication is asynchronous, so a failover can lose recent writes."*
- **从 §2.3 移来**（Grokking Modern SD「High-Level Design of a Distributed Cache」「Evaluation of a Distributed Cache's Design」；通用机制见 [§2.3](#s2-3)）：
  - **单机内部**：哈希表（hash table）+ 双向链表（doubly linked list）= O(1) 的 LRU（命中就把节点移到表头，满了从表尾淘汰）。高并发下给整个结构加一把锁会成为瓶颈，三种解法：只锁一部分（segmented locks）· 先记下要做的调整、稍后批量提交（命中率高时大部分请求根本不需要改链表）· 无锁实现。
    - *"Under heavy concurrency a single lock around the LRU list kills throughput, so I'd use segmented locks or record hits and apply the list updates in batches — with a high hit ratio most requests don't need to restructure the list."*
  - **部署两种**：独立缓存集群（dedicated；硬件和扩缩容和应用分开，可以做成多个团队共用的 cache-as-a-service，这时要用 key 前缀做命名空间防冲突）vs 和应用同机（co-located；省钱、随应用自动扩，但争 CPU 和内存，应用机挂了缓存一起没）。
  - **缓存节点挂了 / 回来了**：客户端把发往它的请求当作未命中处理、直接回源，所以**缓存挂掉会把压力全部转到 DB 上**（高峰期可能连锁打挂 DB），缓存也要有副本；节点恢复后**追平数据之前不接流量**，否则会返回旧值。
    - *"A cache outage turns into a database outage, so the cache needs replicas too — and a node that rejoins stays out of rotation until it has caught up."*

**16. Distributed Key-Value Store（Dynamo 风格）** <a id="sd-16"></a>
> 来源：Grokking Modern SD 的 Key-Value Store 五节，按 Dynamo 讲。

- **需求定调**：“永远可写（always writable）”是硬需求 → 选 AP、无主（peer-to-peer）复制，冲突留到读的时候解决；一致性级别在建库实例时配置，运行中不改；机器可以新旧混用（按容量分虚拟节点）。值只放 KB 到 MB 级，大对象放 blob 存储（[§2.21](#s2-21)）。
- **API**：`get(key) → (values[], context)`（可能返回多个互相冲突的版本）· `put(key, context, value)`（context 里是上次读到的向量时钟，告诉系统“我是基于哪个版本改的”）。
- **放在哪（一致性哈希分区 + N 副本，quorum R/W 可调）**：key 的哈希（Dynamo 用 MD5，128 位）落在环上，顺时针第一个节点是协调者（coordinator），再往后 N − 1 个**不同物理机**组成 preference list（跳过属于同一台物理机的虚拟节点，免得两份副本在同一台机器上）。N = 3 时 key K → B、C、D。

![Dynamo 式写入：N = 3、W = 2，C 挂了由 D 暂存并带 hint|800](img/33-kv-sloppy-quorum-hinted-handoff.svg)

- **写流程（对应图中编号）**：1. 客户端经负载均衡器（或直接由 partition-aware 客户端库，少一跳）打到协调者 A；2. A 生成新的向量时钟、本地写一份，再发给 preference list 上的 B、C，**收到 W − 1 个确认**（加上自己共 W 个）就返回成功；3. C 挂了，就用环上后面第一个健康节点 D 顶上（sloppy quorum），D 存下数据和一个 hint：“这本来是 C 的”；4. C 恢复后 D 把数据交还给 C 并删掉自己那份（hinted handoff）。
- **读流程**（含读修复（read repair））：问 preference list 前 N 个可达节点，等 R 个回复；如果版本之间没有因果关系，全部返回给客户端合并，合并结果再写回覆盖旧版本（像 Git 的合并冲突）。
- **冲突：向量时钟（vector clock）或 LWW**。向量时钟例：A 处理写 → [A,1]；A 再写 → [A,2]；网络分区期间 B 处理一次写 → [A,2][B,1]，C 也处理一次写 → [A,2][C,1]。两者互不包含 → 并发，读到两个兄弟版本；客户端合并后由 A 写回 [A,3][B,1][C,1]。故障多时时钟条目会越来越长 → 超过阈值（如 10 条）就按每条记录的最后更新时间删最旧的，代价是偶尔把有先后关系的版本误判成冲突。
- **永久故障用反熵（anti-entropy）**：hinted handoff 只管短时故障。每个节点给自己负责的每个 key range 维护一棵 Merkle tree（叶子 = 每个 key 的值的哈希，父节点 = 子节点哈希的哈希）；两个副本先比根，相同就结束，不同就往下比，只同步不一致的叶子——省磁盘 I/O 和带宽。代价：节点加入或离开时 key range 变了，树要重算。
- **成员与故障检测（membership / failure detection）**：gossip——每个节点定期随机挑一个节点，交换持久化的成员变更历史，最终所有节点看到同样的成员表，没有中心节点。**临时掉线不触发重平衡**（大多数故障是短暂的），只有显式加入 / 下线或长时间失联才改环。
- **存储引擎**：LSM（写优化）vs B-tree（读优化）。
- **课程没说的坑**：用 sloppy quorum 时，R + W > N 不再保证读到最新值——写可能落在 preference list 之外的节点（D），读的 R 个节点里未必有它（Dynamo 论文和 DDIA 都指出过）。
- *"Temporary failures: sloppy quorum plus hinted handoff keeps writes available. Permanent divergence: Merkle-tree anti-entropy syncs only the key ranges that differ. Membership: gossip, no central coordinator. And with a sloppy quorum, R plus W greater than N no longer guarantees I read the latest write."*

**17. Web Crawler** <a id="sd-17"></a>
> 来源：Grokking「Web Crawler」。估算见 [§2.14](#s2-14) 速查（必须分布式 + 每台多线程）。

- **分布式与礼貌性（politeness）**：URL frontier = 优先级队列（priority queue）+ **按域名礼貌限速**（per-host 队列）；按域名哈希分配给 worker，保证同域礼貌性；robots.txt 缓存。
- **组件**：Scheduler = URL frontier 优先级队列 + 一个关系库存所有 URL 及其**优先级和重爬频率**；自建 DNS resolver 缓存常用域名的 IP（DNS 查询是隐藏的延迟大头）；service host 管 worker、分配 URL；HTML fetcher 按 URL scheme 选协议模块（HTTP、FTP…，可扩展）；extractor 拆出链接和文档，文档先放 Document Input Stream（如 Redis）给后面的组件共用；去重见下一条。
- **去重**：URL 先规范化（normalization），再查 Bloom filter / **URL 校验和表**；内容查**文档校验和表**（重定向产生的新 URL 能过 URL 去重，但会被文档去重挡住）。课程的校验和只能去**完全相同**的副本，改一个字节就当新页面——近似重复要用内容指纹（simhash）。
- **爬虫陷阱（crawler trap）的形态**：无意义的查询参数变体、内部链接无限重定向、日历页（无限日期）、动态生成的无限页面、循环目录（`/a/b/a/b/...`）。**识别**：URL 模式里有循环、某个域的页面数多得不合理。**处理**：每个域限制页数和深度（挡住无限 URL 空间）、标记禁区；robots.txt 优先级最高（但挡不住恶意陷阱）；**按服务器首字节时间（TTFB）调速**——响应慢的站爬得更慢。
- **垃圾页分类放在 fetch 路径之外**：去重之后进分类队列，单独的 classifier worker 池消费；分类器慢或挂了，页面在队列里等，不丢、也不拖慢抓取。分数变成三种决定：收录 / 排除 / **暂缓复查**（不确定的不直接丢）。每个 URL 存“决定 + 分数 + 模型版本”，页面变化或新模型上线时重新入队——可复现。这和支付风控打分是同一个模式（§3.10 #19）。*"Spam classification runs off a queue after dedup, so a slow model never stalls fetching or politeness; uncertain pages are deferred, not dropped, and every decision is stored with the model version."*
- **为 AI 训练爬数据**（GPTBot 一类专用爬虫；Google-Extended 让站点只退出 AI 训练、不影响搜索）：按 user agent 应用 robots.txt 规则，**记录每个页面是哪条规则允许的**，使用前再查一次（站点可能后来退出），训练前过滤个人数据、低质量和重复文本。
- **重爬调度**：每个 URL 一个默认或指定的重爬频率（优先级越高越频繁，优先级决定在队列里的位置），或者按优先级分多个队列、先清空高优先级。各组件定期把状态 checkpoint 到对象存储，挂了能续爬。

![Web crawler：frontier → 礼貌抓取 → 去重 → fetch 路径之外的垃圾页分类|800](img/38-web-crawler-pipeline.svg)

**32. Distributed Message Queue / Pub-Sub（SQS、Kafka 式）** <a id="sd-32"></a>
- **需求**：建 / 删队列（名字、最大长度、单条最大大小）· send · receive · 处理完 delete；非功能：确认收下就不丢、可用、按队列数和消息量水平扩展、高吞吐低延迟。单机队列是一个加锁的临界区，又是单点 → 要分片 + 复制（Grokking Modern SD「Requirements of a Distributed Messaging Queue's Design」）。
- **架构**：负载均衡器 → 无状态前端（校验、认证鉴权、**按请求哈希去重**、派发、采集用量）→ 元数据服务（队列在哪些 broker 上；缓存 + 存储。元数据小就全量复制到每台；大就分片，分片表放在前端上或者每台元数据主机上）→ 后端 broker 存消息（Grokking Modern SD「Design of a Distributed Messaging Queue: Part 1」）。
- **后端两种组织方式**：主从（每个队列一个主节点负责读写和复制；内部 cluster manager 看心跳、指定主）vs 独立主机集群（消息发给集群里任一台，它按“队列 → 主机”表复制给其他存这个队列的主机；外部 cluster manager 维护“队列 → 集群”表，大队列可以拆到多个集群）。同步复制一致但慢、换主期间不可用；异步快但可能丢（Grokking Modern SD「Design of a Distributed Messaging Queue: Part 2」）。
- **投递与容量**：visibility timeout 给出至少一次语义，消费者必须幂等；DLQ 的四种来源和顺序问题见 [§2.4](#s2-4)。某个队列的消息量超过阈值（如 80%）就扩它的存储，量下去再缩；给热队列做性能隔离，不拖累别的队列。
- **pub-sub 变体**：API 是 `create(topic)`、`write(topic, message)`（单条上限 1 MB）、`subscribe` / `unsubscribe`、`read(topic)`、`delete_topic`，消息按保留期自动删除（默认 7 天；金融可能要几周，分析数据读完即删）。设计三步演进（Grokking Modern SD「Design of a Pub-Sub System」）：
  1. 每个订阅者一个队列、每条消息复制一份 → 百万订阅者就是百万个队列，存储成倍放大；
  2. 只存一份 + 引用计数，全部订阅者读完才删 → 读得慢的订阅者卡住队头，其他人也前进不了；
  3. **topic 拆成分区、存成只追加的日志，每个消费者在 KV 存储里记自己的 offset**，消息只按保留期删除——就是 Kafka 的做法（机制追问见 [§2.18](#s2-18)）。
- **分区与副本**：生产者带 key（或 partition ID）→ 分区内严格有序；不带就加权轮询（weighted round robin）。每个分区三份副本放在不同 broker，cluster manager 在 leader 挂掉时选新 leader；consumer manager 管授权、保留期、push 还是 pull、offset。消息存 broker 本地磁盘顺序追加，不放 blob 存储（[§2.21](#s2-21)）。
- **从 §2.4 移来**（Grokking Modern SD 分布式消息队列一章；通用机制见 [§2.4](#s2-4)）：
  - **单个队列的并发不靠锁**：每个队列一个线程串行处理入队和出队（serialization），没有锁竞争；或者拆成多个队列，各有专属的生产者和消费者。
- **追问**：
  - *"How do you keep strict order?"* → *"Per key, not globally: the producer sends a key, all messages for that key land in one partition, and the partition's append order is the delivery order. A global order needs a single sequencer and caps throughput."*
  - *"A consumer crashes mid-message?"* → *"The visibility timeout expires and another worker gets it, so processing has to be idempotent. I set the timeout above the p99 processing time and extend it for long jobs."*

**33. Blob / Object Store（S3）** <a id="sd-33"></a>
- **需求与 API**：建 / 删 / 列容器，put、get（系统生成的 URL）、delete、list blob；耐久（不显式删除就一直在）、可用、数十亿个对象、大文件高吞吐、**强一致**（所有人看到同一个 blob）。`createContainer(name)` · `putBlob(containerPath, blobName, data)`（同名再传 → 新版本号）· `getBlob(blobPath)` · `deleteBlob(blobPath)`（只做标记）· `listBlobs(containerPath)` · `listContainers(accountId)`（Grokking Modern SD「Requirements of a Blob Store's Design」「Design of a Blob Store」）。
- **估算**（课程以 YouTube 视频 + 缩略图为例，假设值）：每天 25 万个上传 × (50 MB + 20 KB) ≈ **12.5 TB/天**（单副本、单清晰度）→ 入网 ≈ 12.5 TB ÷ 86,400 s ≈ **1.16 Gb/s**；500 万 DAU × 每人每天 20 次读 × 50 MB ≈ **463 Gb/s 出网**。结论：读远大于写，瓶颈是出网带宽 → 前面必须有 CDN（[§2.20](#s2-20)）。
  - **课程的服务器数要改**：它把 500 万 DAU 直接当成 500 万 RPS，再除以每台 500 RPS 得到 1 万台——正是 [§2.14](#s2-14) 说的“所有 DAU 同一秒到达”的错误。按 1 亿次读/天、80/20 规则算，峰值约 1 亿 × 0.8 ÷ 17,280 s ≈ **4,600 RPS**；真正的瓶颈是带宽和磁盘，不是请求数。

![Blob 存储：manager node 只发块位置，字节直接写数据节点|800](img/32-blob-store-write-read.svg)

- **写流程（对应图中编号）**：网关（限流）→ 负载均衡器（按用户所在区域路由）→ 前端 → 1. 问 manager node 写到哪；manager 用唯一 ID 生成器给 blob 编号、切成固定大小的块、按剩余空间挑数据节点 → 2. 把“blob → 块 → 节点”写进元数据库 → 3. 前端把块写到数据节点 → 4. 数据节点之间复制（集群内同步，跨 region 异步）→ 返回完整路径（账户、容器、blob ID）。**读**：前端向 manager 要块位置（manager 顺便检查公开 / 私有权限）→ 直接从数据节点读；客户端缓存块位置，读失败（数据被挪走了）就清掉缓存重新问。后台 GC 定期清掉标了删除的块。
- **难点 1：manager node 既是单点也是瓶颈**：shadow manager + 定期快照（checkpoint）+ 操作日志存在外部存储，挂了从快照恢复再重放日志；它不在数据路径上，只发块位置，所以单台能撑约 **1 万 QPS**（课程数）。再大就开多个互相独立的实例，每个实例有自己的 manager 和数据节点、管几 PB；要在一个实例里继续扩，就得把元数据本身做成分布式的（Grokking Modern SD「Evaluation of a Blob Store's Design」）。
- **难点 2：删除与并发写**：删除只打墓碑、立即返回，GC 稍后回收；同名的两个并发上传由 manager 串行处理并分配版本号。
- **可靠性**：数据节点向 manager 发心跳，挂了就把它上面的块补齐到目标副本数；监控发现磁盘快坏了，提前让 manager 把数据迁走并更新映射。分块大小、三层元数据、按路径分区、分页、副本放置、Range 读见 [§2.21](#s2-21)。
- **追问**：
  - *"Why isn't the manager a throughput bottleneck?"* → *"It only hands out chunk locations; the bytes flow directly between frontends and data nodes, so one manager handles metadata for thousands of data nodes. When it does saturate, I shard into independent instances."*
  - *"How do you list a user's million files?"* → *"Range-partition metadata by account and container so the list is a single-partition scan, return a page plus a continuation token, and keep the sort order in an index built at write time."*

**34. CDN** <a id="sd-34"></a>
- **需求**：功能——从源站拉（pull）或接收推送（push）、响应用户请求、在自己的各层里查找内容、把更新同步给同一 PoP 的兄弟节点、按 TTL 或 purge 删除；非功能——低延迟、扛住突发和 DDoS、水平扩展、无单点、内容安全（Grokking Modern SD「Introduction to a CDN」）。
- **内部 API**（课程版）：`retrieveContent(proxyId, contentType, contentVersion, description)` 边缘 → 源站 · `deliverContent(originId, serverList, contentType, contentVersion, description)` 源站 → 边缘（push，收到新版本就丢掉旧版本）· `requestContent(userId, contentType, description)` 用户 → 边缘 · `searchContent(proxyId, contentType, description)` 边缘 → 同 PoP 兄弟 · `updateContent(proxyId, contentType, description)` 边缘之间同步（例如边缘做完图片缩放、格式转换）（Grokking Modern SD「Design of a CDN」）。
- **主流程**：服务方把域名委托给 CDN 的路由系统 → 源站把内容发布到 distribution system → distribution system 推到边缘，并告诉路由系统内容在哪 → 用户问路由系统 → 拿到最优边缘 → （受攻击时先过 scrubber）→ 边缘命中直接返回，未命中依次问兄弟、parent cache、源站。图和各环节机制见 [§2.20](#s2-20)。
- **深挖四选二**：选边缘（DNS 重定向 vs Anycast）· 新鲜度（TTL 再验证 vs 租约 vs purge）· 长尾（多层缓存：热的在内存，长尾在 SSD 和 parent cache）· 部署（ISP 内部 vs IXP 附近，Split TCP）。
- **评估怎么收尾**（Grokking Modern SD「Evaluation of CDN's Design」）：性能（内存热数据 + 就近路由）· 可用性（多副本、源站挂了返回旧缓存）· 扩展（加边缘、加层）· 可靠与安全（无单点、流量清洗、心跳摘除坏节点）。
- **追问**：
  - *"Rent or build?"* → *"Rent first. Build a private CDN like Netflix's Open Connect only when egress cost and the need for end-to-end control justify it, and keep a commercial CDN as overflow and fallback."*
  - *"What if the origin goes down?"* → *"Edges keep serving stale content past its TTL, which buys time, and the parent tier stops a storm of misses from hitting the origin the moment it comes back."*

**35. Distributed Search（倒排索引 + 分片检索）** <a id="sd-35"></a>
- **三段 + 两阶段**：crawler 抓取并生成文档 → indexer 建倒排索引 → searcher 查询；建索引是离线后台工作，查询是在线路径。估算（Grokking Modern SD「Requirements of a Distributed Search System's Design」，YouTube 搜索）：每个视频的元数据 200 KB + 1,000 个词 × 100 B 索引 = 300 KB，每天 6,000 个新视频 ≈ 1.8 GB/天 —— **字节量很小，难点是查询吞吐和延迟**。
- **倒排索引（inverted index）**：词 → 倒排列表（posting list），每项记文档 ID、词频、出现位置。多词查询 = 倒排列表求交集，而不是扫描全部文档；位置信息支持短语和邻近查询。代价：索引本身占存储；增删文档要重新处理词并更新索引。去掉停用词（stop words）让索引更小，但精确短语查询会受影响。
- **按文档分区 vs 按词分区**：按文档（document partitioning）—— 每个节点只索引自己那批文档，**每个查询扇出到所有分片**，merger 合并，节点之间几乎不传数据；按词（term partitioning）—— 查询只去拥有这些词的节点，但多词查询要跨节点传倒排列表再求交，很贵。课程选按文档分区。
- **建索引和查询分成两个集群**：混在一起时两者争资源、没法各自扩，而且每个副本都要重算一遍索引。改成：indexer 集群用 MapReduce 建索引（mapper 从文档里抽词、输出中间倒排表，reducer 按词合并；cluster manager 负责分配分区、节点挂了重新调度任务）→ 每个分区一个索引文件异步推到 blob 存储（替换上来的节点也从这里取）→ searcher 拉取索引文件，热数据放内存。每个分区 3 副本跨 AZ，负载均衡（load balancer）每个查询为每个分区挑一个副本 → 读容量 3 倍。
- **可用性来自“可以略旧”**：建索引离线进行，查询不需要同步读到最新数据，所以复制延迟不影响查询可用性；节点挂了只需重建它那个分片的索引。
- **追问**：课程的 merger 只按词频排序 —— 面试里说真实系统用 BM25 打分 + 学习排序（learning to rank），候选多时先粗排再精排（同 [§2.23 ②](#s2-23)）。（课程没讲：扇出到所有分片时，最慢的分片决定延迟，可以用对冲请求（hedged requests）或超时后返回部分结果。）
- *"I'd partition by document: each shard indexes its own documents, every query fans out to all shards and a merger ranks the union — no cross-node posting-list joins. Indexing runs in a separate MapReduce cluster that publishes per-shard index files to blob storage; searchers pull them into memory, so indexing load never hurts query latency."*

![Search：离线建索引，查询扇出到独立的 searcher 分片|800](img/34-distributed-search.svg)

**36. Distributed Logging** <a id="sd-36"></a>
- **需求**：所有服务写日志、可搜索、端到端追踪一个请求、统一可视化；写日志不能挡在请求路径上。API：`write(unique_id, message)`，unique_id = 应用 ID + 服务 ID + 时间戳；`search(keyword)` 返回包含关键词的日志。日志规则（级别、采样、PII、因果请求 ID）见 [§2.13](#s2-13)。
- **管道**（Grokking Modern SD「Design of a Distributed Logging Service」）：每台主机一个 log agent（accumulator），**本地缓冲 + 后台线程异步推送** → 每个数据中心一个可横向扩展的 pub-sub（量大就多个实例）→ 数据在 pub-sub 里时有三类消费者：filterer（识别应用，写进该应用的 blob）、error aggregator（发现错误立即通知）、alert aggregator（致命错误通知相关人和监控工具）→ blob → log indexer（用 [#35](#sd-35) 的分布式搜索建索引）→ visualizer。expiration checker 删除过期日志或移到冷存储：普通日志保留几天到几个月，合规日志通常 3–5 年。
- **规模参考**：Facebook 数百万台机器，日志每小时数 PB；每台机器推到 pub-sub Scribe，Scribe 只保留几天，再由其他系统处理和归档。
- **延迟 vs 持久的取舍**：内存缓冲、异步落盘 → agent 崩溃会丢最近一段；用本地磁盘缓冲、冗余 agent 缩小窗口。只有一个 agent 收全机房的日志会成为瓶颈，所以是每台主机一个。
- **多租户**：不同租户 / 应用的日志严格隔离（每个租户一个 pub-sub 实例），端到端加密有性能成本；单一所有者的基础设施可以共享以提高利用率。
- **替代方案**：原始日志不集中，留在各机器本地盘，用类似 grep 的分布式搜索拼出统一视图（Windows Azure Storage 的做法）—— 省网络和存储，代价是查询慢、机器没了日志也没了。
- *"Each host runs a log agent that buffers locally and ships asynchronously to a per-datacenter pub-sub; consumers route logs per application into blob storage, fire error and alert notifications, and an indexer makes them searchable, with a TTL into cold storage. Logging never blocks the request path."*

### 3.10 领域题关键点 <a id="s3-10"></a> [↑ 目录](#toc)

**19. Fraud / Risk Rules Engine** <a id="sd-19"></a>
> 来源：Grokking Modern SD「Ranking, Prediction, and Classification Pipelines」、Grokking「Payment Service and Fraud Detection」（Uber）。

- **同步决策路径（<100 ms）**：特征服务（实时 + 离线特征）→ 规则 + 模型打分 → allow / challenge / review / block。
- **分数和政策分开**：例如 p < 0.20 放行、0.20–0.70 加验证、≥ 0.70 拦截；换模型版本就重新校准阈值。标签又晚又偏（被拦截的交易永远没有真实标签）的处理见 [§2.23 ②](#s2-23)。
  - *"State the bands, the action for each band, and the relative cost of a false positive versus a false negative."*
- **规则**配置化、版本化、可 shadow 运行（只记录不生效）后再启用；冠军/挑战者实验。
- **降级（graceful degradation）**：模型服务挂了 → 回退规则或默认策略，**必须事先定义 fail-open/fail-closed**。
- **人审容量是约束** → 阈值按容量调；反馈闭环（feedback loop；人审结果回流训练）。
- **Uber 风控**：
  - **风控分两段**：下单前的风控引擎（见 #27 付款）决定放不放行、要不要预授权；行程中和行程后的欺诈检测抓的是另一类：绕路拉长时间和距离、GPS 伪造、接单后故意逼乘客取消、假账号、未批准车辆、虚报清洁费等。
  - **两个时间维度**：行程时间（实时：司机和乘客位置对不对得上？用路况区分“故意开慢”和“真堵车”）和**结算时间**（付款数据要几天到几周才结清，拒付（chargeback）晚到）——模型要能吃“延迟到达的标签”。
  - **RADAR 模式（人在回路）**：检测模型从活动时间序列里发现异常的开头，**提出一条拦截规则** → 风控分析师批准或否决 → 批准的规则交给执行系统生效，结果也回流给模型提高准确率。能拦住没见过的新型欺诈（像零日漏洞），而且每条生效的规则都有人负责、可审计。代价：人工审核限制了横向扩展，但换来更少误杀（false positive）。
  - *"The model proposes blocking rules from anomalies in the time series, an analyst approves them, and both the enforcement system and the model learn from that decision — automation finds new fraud fast, and a human stays accountable for every rule that blocks real users."*

**20. Audit Log Service** <a id="sd-20"></a>
- Append-only、不可篡改（哈希链 / WORM 存储）；写路径异步但**不可丢**（outbox）。
- 结构：who / what / when / on-what / why（政策版本、依据证据）/ 结果。
- 查询：按实体与时间索引；冷热分层；保留期（retention period）按法规（金融合规通常要求长期留存）。
- PII：审计日志（audit log）本身要脱敏/加密、访问也要审计。

**21. Multi-tenant Compliance-as-a-Service** <a id="sd-21"></a>
- 租户隔离：逻辑隔离（tenant_id 列 + 行级安全）vs 物理隔离（大租户独立分片（sharding））；noisy neighbor 配额（quota）。
- 每租户配置政策（复用 config 平台）；异步契约（提交 → 回调/事件）。
- 账户聚合：一个法律实体在多个业务线的身份复用 vs 隔离。

**22. Unique ID Generator** <a id="sd-22"></a>
- 完整答法（Snowflake、号段模式、选型、对外单号、因果顺序、追问英文回答）见 [§3.11](#s3-11)；幂等键服务（idempotency key：存什么、TTL、处理中占位、同键不同请求体）见 [§2.5](#s2-5)。

**23. Periodic Re-verification Scheduler（周期复审）** <a id="sd-23"></a>
- 到期日计算与存储（按 due_date 的二级索引（secondary index）/分桶表），每日扫描生成任务。
- **洪峰控制**：首次上线时大量存量用户同时到期 → 分批 cohort、到期日打散、按 vendor 容量节流。
- 任务与后果分离：复审任务 AWAITING_DATA 不等于立即限制，后果有独立 deadline。
- home KYC 与复审是不同任务，可同时 PASSED / AWAITING_DATA / payout ALLOWED。

**24. Large-scale ETL / Data Pipeline** <a id="sd-24"></a>
- 编排（Airflow DAG）与数据传输（消息队列（message queue）/对象存储（object storage））分离；任务幂等（按分区覆写）。
- 数据质量（data quality）：schema 校验、行数/分布检查、失败隔离；回填（backfill）策略。
- 迟到数据（late-arriving data）、依赖上游（upstream）SLA；监控数据新鲜度（freshness）。

**25. Inventory Management / Reservation** <a id="sd-25"></a>
- 库存扣减并发：条件更新（`qty >= n`）/ 预留表 + TTL / 分片库存（热门 SKU 拆子库存）。
- 多仓与补货（replenishment）：预测 → 补货单，事件驱动更新可售量。
- 一致性：订单与库存的 saga；超卖兜底（取消 + 补偿（compensation））。

### 3.11 ★ Distributed Unique ID Generator（分布式唯一 ID 生成器） <a id="s3-11"></a> [↑ 目录](#toc)

> **60 分钟讲法（60-minute talk track）**：面试时只主动讲这张表；下面的内容是被追问时的备用材料。时间按 [§1.3](#s1-3)。
>
> | 时间 | 讲什么 | Say it |
> |---|---|---|
> | 0–7′ 需求 | 每秒几十万个、64 位、大致按时间递增、允许空洞、99.999% 可用；会不会给用户看 | *"I'd confirm the peak rate, whether IDs must be strictly monotonic, and whether customers see them."* |
> | 7–20′ 估算 + 选型 | UUIDv4 做主键会页分裂；单库自增是单点；剩下号段模式和 Snowflake | *"UUIDv4 causes page splits as a primary key and a single counter is a single point of failure, so it's segments or Snowflake."* |
> | 20–32′ 主流程 | Snowflake：1 位符号 + 41 位毫秒时间戳 + 10 位机器号 + 12 位序号，本地算，不走网络；机器号启动时向 ZooKeeper / etcd 注册 | *"Snowflake is computed locally: 41 bits of time, 10 of worker ID, 12 of sequence."* |
> | 32–41′ 深挖 ① 时钟回拨 | 决定：≤ 5 ms 就等；更大就拒绝发号、报警、下线；启动时比对上次写到 ZooKeeper 的时间。放弃：回拨时继续发号。代价：这台机器暂时不可用，其他机器接流量 | *"A small rollback I wait out; a large one takes the node out, because a duplicate ID is worse than a missing node."* |
> | 41–50′ 深挖 ② 号段 + 双缓冲 | 决定：一次向数据库要一段号，用到一定比例就异步加载下一段；用得快就步长 ×2。放弃：每次取号都访问数据库。代价：宕机丢一段号（允许空洞） | *"Segments with a double buffer: the next range loads in the background, and the step doubles when ranges run out fast."* |
> | 50–57′ 失败 + 不做什么 | 损失边界：发号器停 = 下单停，所以不能是单点。不做：严格连续的 ID。对外单号要混淆。指标：时钟回拨次数、号段剩余量、取号延迟 | *"I won't promise gap-free IDs. I'd watch clock rollbacks, remaining segment capacity, and allocation latency."* |
> | 57–60′ 总结 | 按需求选：要单调选号段，要无依赖选 Snowflake | *"Segments when I need monotonic IDs, Snowflake when I want no runtime dependency."* |

> 来源：小红书「艾坤日记」《场景题8：如何设计一个分布式唯一ID生成器》（2026-11-01，13 页图文）+ 作者在评论区的更正 + Grokking *Modern System Design Interview* 的 Sequencer 一章（含「Design of a Unique ID Generator」，原 §3.10 #22 的课程要点已并入本节）。行为细节按美团 Leaf 开源实现核对过；原帖有两处错误，见本节「原帖纠错」，**面试照本节说，不要照原帖说**。

**这题考什么（一句话）**：分库分表（sharding：一张大表拆到很多个数据库里）之后，单个数据库的自增主键（AUTO_INCREMENT：数据库自动给新行编 1、2、3…）就不能用了，因为每个库都会从 1 开始编、彼此重复。所以要一个独立的服务，给全公司每一笔订单、支付流水发一个**全局唯一、大致按时间递增、64 位整数**的 ID。

**需求（先问清楚再画图）**

| 要问的 | 一般答案 | 它决定什么 |
|---|---|---|
| 要多快、多少量？ | 每秒几十万个（hundreds of thousands per second），单次取号微秒级（microseconds） | 能不能每次都去问数据库——不能 |
| 要不要递增（monotonic：后发的比先发的大）？ | 大致递增就够（roughly time-ordered）；严格连续不需要 | Snowflake 只保证大致递增，号段模式保证单调 |
| 能不能有空洞（gaps：中间有号没用上）？ | 可以 | 号段模式宕机会丢一段号，这是可接受的代价 |
| 要多可用？ | 99.999%：发号停了，下单就停了 | 发号器不能是单点（single point of failure） |
| 对外会不会暴露？ | 订单号会给用户看 | 要不要做混淆（obfuscation：让外人看不出递增规律），见下文 |

> *"Before picking an approach I'd confirm three things: the peak rate, whether IDs need to be strictly monotonic or just roughly time-ordered, and whether they're exposed to customers — because that last one changes what we show externally."*

**常见方案为什么不够（选型对比）**

| 方案 | 唯一 | 有序 | 长度 | 主要问题 |
|---|---|---|---|---|
| UUIDv4（随机 UUID，universally unique identifier） | ✅ 概率上唯一 | ❌ 完全随机 | 128 位（36 个字符） | 做 MySQL 主键时插入位置随机 → B+ 树页分裂（page split：一页写满被硬拆成两页），写性能明显下降 |
| UUIDv7 / ULID（按时间排序的 UUID） | ✅ | ✅ 毫秒级大致有序 | 128 位 | 没有协调、实现简单；缺点是比 64 位长一倍，索引更大。**原帖没提，评论区补了，面试可以主动说** |
| 单库自增 / Redis INCR（原子自增） | ✅ | ✅ 严格递增 | 64 位 | 一个中心节点扛所有请求，会被打满，而且是单点 |
| **号段模式（segment mode，美团 Leaf-segment）** | ✅ | ✅ 单调递增 | 64 位 | 依赖数据库（但只是偶尔取一段）；宕机丢号段 |
| **Snowflake（雪花算法）** | ✅ | ✅ 大致按时间 | 64 位 | 依赖机器时钟：时钟往回走（clock rollback）会发重复 ID |

> *"UUIDv4 is unique but random, so as a clustered primary key every insert lands in the middle of the B+ tree and causes page splits. If I want something UUID-like but sequential, UUIDv7 or ULID; if I need a compact 64-bit number at very high rates, it's either a segment allocator or Snowflake."*

**多台库按步长自增为什么不行**（Grokking Modern SD「Design of a Unique ID Generator」）：m = 3 时 A 发 1、4、7，B 发 2、5、8，C 发 3、6、9；B 挂了把 m 改成 2，A 的下一个 = 7 + 2 = 9，和 C 已经发过的 9 重复。

**为什么随机主键慢（被追问时的完整解释）**：MySQL 的 InnoDB 存储引擎（InnoDB storage engine）里，主键就是聚簇索引（clustered index：数据行在磁盘上就按主键顺序存放）。
- 递增主键：每条新行都追加在最后一页的末尾（append-only），写满就开新页，页几乎是满的，磁盘是顺序写（sequential I/O）。
- 随机主键：新行要插进中间某个已经写满的页 → 这一页被拆成两半（页分裂），每页只剩一半有用 → 页数翻倍、随机读写（random I/O）变多、内存缓冲池（buffer pool：数据库放在内存里的页）里的热页被挤出去。
- 原帖说“数百倍随机 I/O”——没给来源，**面试别报这个数**，说“明显变慢、写放大（write amplification：实际写盘量远大于数据本身）”即可。

#### 方案 A：Snowflake（雪花算法）——本地算，不走网络 <a id="h6"></a> [↑ 目录](#toc)

![Snowflake：64 位布局和时钟回拨保护流程](img/22-snowflake-clock-rollback.svg)

- **64 位怎么拆**：1 位符号位（sign bit，恒为 0，保证是正数）+ 41 位毫秒时间戳（timestamp，从自定义起点 epoch 算，约 69 年）+ 10 位机器号（worker ID，最多 1024 台）+ 12 位序号（sequence，同一毫秒内每台机器最多 4096 个）。
- **变体：在数据库里生成**（小红书「系统设计面试必读的5篇博客」（Chen，2026-11-30，视频），原文 Instagram Engineering「Sharding & IDs at Instagram」）：41 位时间戳 + **13 位逻辑分片号** + 10 位分片内序号，由数据库存储过程生成，不需要单独的 ID 服务。预先切成很多逻辑分片放在少量机器上，加机器时只搬逻辑分片，不用重新切数据。
- **机器号怎么分**：服务启动时向协调服务（coordination service：ZooKeeper 或 etcd，专门存少量共享配置、做选主的集群）注册，拿到一个不重复的机器号；Leaf 会把它缓存到本地文件，协调服务挂了也能用旧号重启（weak dependency：弱依赖）。
- **最大风险——时钟回拨（clock moving backwards）**：服务器用 NTP（Network Time Protocol，网络时间协议：定时和标准时间对表）校时，或遇到闰秒（leap second），系统时间可能突然往回跳几毫秒甚至几秒。时间戳一旦回到用过的值，就会发出和以前一模一样的 ID → 数据库主键冲突。
- **三层防护**（从轻到重）：
  1. **小回拨（≤ 5 ms）就等**：等大约两倍回拨时长再重读时间，追上了就继续发号；还没追上就报错。
  2. **大回拨就拒绝发号 + 报警 + 下线**：宁可这台机器暂时不发号（其他机器接流量），也不能发重复 ID。
  3. **启动自检（Leaf-Snowflake 的做法）**：每台机器每 3 秒把自己的当前时间写到 ZooKeeper；重启时如果本地时间比自己上次写的还早，就拒绝启动。
- 原帖还提了“机器号借道（WorkerId shifting）”：把 10 位机器号拆成 5 位真实机器号 + 1 位备用位 + 4 位扩展位，回拨时翻转备用位继续发号。**这是作者自己的设计，不是 Leaf 的**；代价是真实机器只剩 32 台，而且备用位只能扛一次回拨。面试提的话要说清这两个代价。
- 核心代码（面试被要求写时，Java）：

```java
public synchronized long nextId()
{
    long now = System.currentTimeMillis();
    if (now < lastTimestamp)
    {
        long offset = lastTimestamp - now;
        if (offset > MAX_BACKWARD_MS)
        {
            throw new IllegalStateException("clock moved backwards by " + offset + " ms");
        }
        waitMillis(offset * 2);
        now = System.currentTimeMillis();
        if (now < lastTimestamp)
        {
            throw new IllegalStateException("clock still behind after waiting");
        }
    }
    if (now == lastTimestamp)
    {
        sequence = (sequence + 1) & SEQUENCE_MASK;
        if (sequence == 0)
        {
            now = waitUntilNextMillis(lastTimestamp);
        }
    }
    else
    {
        sequence = 0L;
    }
    lastTimestamp = now;
    return ((now - EPOCH) << 22) | (workerId << 12) | sequence;
}
```

> *"Snowflake packs a millisecond timestamp, a worker ID and a per-millisecond sequence into 64 bits, so IDs are generated locally with no network call and are roughly time-ordered. The real risk is the clock moving backwards: for a few milliseconds I wait it out; beyond that the node refuses to issue IDs and alerts, and on startup it refuses to boot if its clock is behind the last time it reported to ZooKeeper. I'd rather lose a node than issue a duplicate."*

#### 方案 B：号段模式 + 双缓冲（Leaf-segment, double buffer）——批量向数据库要号 <a id="h7"></a> [↑ 目录](#toc)

![Leaf 号段模式：两个内存号段，在用的用掉一成就异步加载下一段](img/23-leaf-double-buffer.svg)

- **思路**：不是每个 ID 都问数据库，而是一次要一整段（比如 1000 个），在内存里一个个发；数据库只负责“记录发到哪了”。
- **数据库表（号段表）**：`leaf_alloc(biz_tag, max_id, step, update_time)`，每个业务（biz_tag，如 order）一行，`max_id` 是已经分出去的最大号，`step` 是一次拿多少。
- **要一段**：`UPDATE leaf_alloc SET max_id = max_id + step WHERE biz_tag = 'order'` 再读回新的 `max_id`——这条更新是原子的（atomic：多台发号服务同时执行也不会拿到重叠的段）。
- **双缓冲（double buffer）**：内存里放两个号段槽位。
  1. 业务线程从“在用号段”里用 `AtomicLong.getAndIncrement()`（原子计数器：多线程同时取也不会重复）取号，纳秒级、不加锁。
  2. **在用号段已经用掉 10%** 且备用槽空闲时，用 CAS（compare-and-swap，比较并交换：只有一个线程能把状态从 IDLE 改成 LOADING）抢到加载任务，交给异步（async）线程池去数据库要下一段。业务线程不等。
  3. 在用号段发完时，备用号段通常早就 READY 了 → 直接切换读指针，请求路径上完全不碰数据库。
  4. 极少数情况（数据库很慢、流量暴涨）备用段还没好，线程会短暂等待。
- **自适应步长（adaptive step）**：目标是一个号段大约用 15 分钟。上一段不到 15 分钟就用完 → 下次步长 ×2（有上限）；超过 30 分钟才用完 → 步长 ÷2（不低于配置的最小值）；15–30 分钟之间不变，防止来回抖动。流量涨 100 倍时，步长翻倍 7 次左右就跟上了（1000 → 128,000）。
- **代价**：服务重启时，内存里没发完的号段直接丢弃 → ID 有空洞（gaps）；步长越大，丢得越多。所以“ID 必须连续”的需求（比如发票号）不能用这个方案。

> *"Instead of asking the database for every ID, each node leases a range — say a thousand — with one atomic UPDATE and hands IDs out from memory. With two buffers, once the current range is ten percent used, a background thread fetches the next one, so the request path never waits on the database. The step adapts so a range lasts about fifteen minutes; the cost is that a crash wastes the rest of its range, so IDs have gaps."*

#### 怎么选 <a id="h8"></a> [↑ 目录](#toc)

**一句话版对比**（课程）：UUID（无协调、128 位、不可排序）· DB 自增（单点（single point of failure）、慢）· 号段/范围分配（唯一、快、无因果）· Snowflake（1 符号位 + 41 位毫秒 ≈ 69 年 + 10 位 worker = 1024 台 + 12 位序号 = 每毫秒 4096 个；可排序，但依赖物理时钟，NTP 回拨会破坏顺序）· 向量时钟（真因果，但长度随节点数增长）· TrueTime（返回时间区间，区间不重叠才能定序，要 GPS/原子钟）。ID 里加随机位，防外部推算你的订单量。因果顺序的细节见 [下面](#s3-11-causality)。

| 场景 | 选 | 一句话理由 |
|---|---|---|
| 量极大、不想依赖数据库、能接受“大致递增” | Snowflake | 纯本地计算，没有网络调用 |
| 要严格单调、ID 想短、已有可靠的 MySQL | 号段模式 | 数据库只被偶尔访问；没有时钟问题 |
| 不想自己维护服务、能接受 128 位 | UUIDv7 / ULID | 零协调，天然按时间排序 |
| ID 要对外给用户看 | 任一方案 + 对外混淆（见下） | 内部存真实 ID，对外显示混淆后的号 |

> *"Given these requirements I'd pick a segment allocator: we already run a reliable MySQL, we want short monotonic IDs, and it has no clock dependency. If the database were the thing we wanted to avoid, I'd use Snowflake with a clock-rollback guard."*

#### 对外单号：别让竞争对手数出你的订单量 <a id="h9"></a> [↑ 目录](#toc)

- **问题**：递增 ID 直接显示给用户，别人下两单、看两个单号一相减，就知道你这段时间卖了多少单（这就是二战时用坦克序列号估产量的“德国坦克问题”）。
- **原帖的公式有漏洞**：`Cipher_ID = (Real_ID × Large_Prime + Offset) % Modulo` 是仿射变换（affine transform：乘一个数再加一个数）。相邻两个真实 ID 变换后永远相差同一个常数，**拿到两个单号就能精确算出中间隔了多少单**。验证：Large_Prime=1,000,003、Modulo=10⁹ 时，真实 ID 1000 和 1500 的密文一减、再乘模逆元（modular inverse），正好得到 500。
- **正确做法**：
  - 用**带密钥的（keyed）** Feistel 网络（Feistel network：一种把数字可逆打乱的结构，没有密钥就还原不出来）或保格式加密（format-preserving encryption，如 NIST FF1：加密后还是同样位数的数字）。密钥放在密钥管理服务（KMS，key management service）里，只有发号服务能用。
  - 或者对外单号单独生成（业务前缀 + 日期 + 分库路由位 + 随机串），和内部主键建一张映射表。
- 原帖的复合格式（业务标识 2 位 + 日期 6 位 + 分库路由位 2 位 + 混淆串 8 位）**格式本身可以用**，前提是那 8 位用上面带密钥的方式生成。

> *"Internally I keep the sequential 64-bit ID as the primary key. Externally I never show it raw — a sequential number leaks order volume to anyone who places two orders. I'd map it through a keyed permutation such as a Feistel network or format-preserving encryption, with the key in KMS; a simple multiply-and-add isn't enough, because the difference between two outputs still reveals the count."*

#### 因果顺序：Lamport 时钟、向量时钟、TrueTime <a id="s3-11-causality"></a> [↑ 目录](#toc)

> 来源：Grokking Modern SD「Unique IDs with Causality」（全文）。前面的方案只保证“唯一 + 大致按时间”；当题目要求“回复一定排在评论之后”这类**因果顺序**时，物理时钟不够。

- **为什么物理时钟不够**：时钟漂移（drift）一天可达 **17 s**；NTP 能把机器校到 UTC 的几毫秒内，但受网络延迟影响，校时本身还可能让时间回跳（§方案 A）。两台机器各自的毫秒时间戳**比较不出谁先谁后**。（对比：MiFID 金融法规要求高频交易的时钟和 UTC 差在 100 µs 以内。）
- **UNIX 时间戳 + 服务器 ID**：每台每毫秒一个 ID = 每天 8,640 万个；简单，但同一毫秒的两个事件会撞，因果关系也说不清。
- **Lamport 时钟（Lamport clock）**：每个节点一个计数器；本地事件前 +1；发消息时带上计数；收到时取 `max(本地, 收到的) + 1`。保证：**a 发生在 b 之前 ⇒ L(a) < L(b)**。反过来不成立：L(a) < L(b) 不能说明 a 导致了 b（可能是并发）。加上节点 ID 打破并列就得到一个全序。
- **向量时钟（vector clock）**：每个节点存一个长度为 n 的向量（每个节点一个计数）。本地事件：自己那一格 +1；收到消息：**逐格取最大，再把自己那格 +1**。比较两个向量：每格都 ≤ 且至少一格 < → 有因果先后；互有大小 → **并发**（要冲突解决）。
  - 例（节点 A、B、C）：A 本地事件 [1,0,0] 发给 B；B 收到后 max([0,0,0],[1,0,0]) 再 +1 → [1,1,0]，发给 C；C 此时已有 [0,0,3]，收到后 max → [1,1,3]，+1 → [1,1,4]。于是 C 的这个事件**因果上晚于** A 的第一个事件；而 A 的 [2,0,0] 和 C 的 [0,0,3] 互有大小 → 并发。
  - 课程给的 ID 布局：1 位符号 + 53 位向量时钟 + 10 位 worker。**代价**：向量长度随节点数增长；把浏览器这类客户端也当节点时存储和带宽都扛不住，很容易超过 64 位。
- **TrueTime（Google Spanner）**：API 返回一个时间**区间** [earliest, latest]，保证真实时间在区间内；每个 DC 有 GPS 接收器和原子钟，把不确定度 ε 压在 **7 ms 以内**。**两个区间不重叠才能定序**：A.latest < B.earliest ⇒ B 在 A 之后；重叠则顺序不确定。
  - 课程给的 TrueTime ID 布局：41 位时间戳（取 earliest）+ 4 位不确定度 + 10 位 worker（1,024 台）+ 8 位序号（每毫秒 256 个）。**代价**：GPS 和原子钟贵、运维复杂；区间重叠时仍定不了序。
- **对比**（课程表，“因果”一列是本节新增的维度）：

| 方案 | 唯一 | 可扩展 | 64 位数字 | 因果顺序 |
|---|---|---|---|---|
| UUID | 概率上 | 是 | 否 | 否 |
| DB 自增 | 是（单库） | 否 | 是 | 否 |
| 号段 / 范围分配 | 是 | 是 | 是 | 否 |
| UNIX 时间戳 | 否（同毫秒撞） | 弱 | 是 | 弱 |
| Snowflake | 是 | 是 | 是 | 弱（看时钟） |
| 向量时钟 | 是 | 弱 | 可能超过 | **是** |
| TrueTime | 是 | 是 | 是 | 弱（区间重叠时不定） |

- **时钟漂移被发现时**（课程 AI 题的参考答案）：例如发现差了 5 分钟 → 先停掉受影响节点的发号，校时并验证后再恢复；期间用基于序号的安全兜底（例如号段模式）。
- **课程总结里值得说的三点**：
  - **单调递增的 ID 会在按范围分区的库里造成写热点**（所有新行都落在最后一个分区；课程以 Spanner 为例）——这和 §3.11 开头“递增主键对 InnoDB 友好”正好相反：单机 B+ 树喜欢递增，分布式范围分区讨厌递增。解法：主键前面加哈希前缀或把位反转，用二级索引按时间查。
  - **全局严格顺序很贵**：多节点的中心自增要走共识；课程引用 Spanner 的数据，单行“读-改-写”式发号约 **100 次/秒**。放宽成“每个分区内有序”或“大致有序”吞吐就上去了。
  - **ID 要短**：大主键让索引和更新都变慢；加随机位还能防外人推算业务量（见上一小节）。
- *"Snowflake gives me uniqueness and rough time order, but not causality across machines. If I truly need 'reply after comment', I'd carry causality explicitly: a Lamport clock gives an order consistent with happened-before, a vector clock can also detect concurrent writes but grows with the number of nodes, and TrueTime gets causality from bounded clock uncertainty at the price of GPS and atomic clocks."*
- *"Monotonic IDs are great for a single B+ tree but they hotspot a range-partitioned database, so there I'd hash or bit-reverse the key prefix."*

#### 追问 & 英文回答 <a id="h10"></a> [↑ 目录](#toc)

| 追问 | 中文要点 | 英文回答（可直接说） |
|---|---|---|
| 为什么不用 UUID 做主键？ | 随机 → 聚簇索引页分裂、随机 I/O；128 位让索引更大 | *"Random UUIDs land anywhere in the clustered index, causing page splits and random I/O. If I want UUIDs, I'd use UUIDv7 so inserts stay append-only."* |
| 时钟回拨怎么办？ | 小回拨等；大回拨拒发 + 报警 + 下线；启动时和 ZooKeeper 里的上次时间比 | *"Wait out a few milliseconds; beyond that, refuse to issue IDs, alert, and fail the node's health check. On startup, compare against the last timestamp it reported to ZooKeeper."* |
| 一毫秒内 4096 个用完了？ | 自旋等到下一毫秒；量再大就加机器或者少给机器号多给序号位 | *"It spins to the next millisecond. If that's a real bottleneck, I'd trade worker bits for sequence bits or add nodes."* |
| 大促流量暴涨 100 倍，号段几毫秒就用完？ | 自适应步长：用得快就 ×2；双缓冲提前加载 | *"The step adapts: if a range lasts under fifteen minutes the next one doubles, and the double buffer preloads at ten percent, so the database sees a request every few minutes, not every few milliseconds."* |
| 号段模式数据库挂了？ | 内存里还有当前段 + 备用段可用；步长大的话能撑十几分钟；数据库做主从切换 | *"Both buffers are already in memory, so we keep issuing for minutes while the database fails over. That's another reason to size the range by time, not by count."* |
| 发号服务本身怎么高可用？ | 多实例无状态部署；号段模式各实例拿不同的段，Snowflake 各实例不同机器号 | *"Run several instances behind a load balancer; segments never overlap because of the atomic UPDATE, and Snowflake nodes never share a worker ID."* |
| 怎么防别人推算订单量？ | 对外号用带密钥的可逆打乱；乘加公式不够 | *"A keyed Feistel permutation or FPE for anything customer-facing; an affine formula still leaks the count from two samples."* |

#### 原帖纠错（照原帖说会被问倒的地方） <a id="h11"></a> [↑ 目录](#toc)

| 原帖 | 问题 | 正确说法 |
|---|---|---|
| 第 8 页：“消耗超过 90%（只剩 10%）才异步加载” | 和第 4 页“消耗达 10% 就加载”矛盾；作者已在评论区更正 | **用掉 10% 就开始加载下一段**（Leaf 实现就是这样），用 CAS 保证只触发一次 |
| 第 12 页：乘加公式让“黑客完全无法看出递增规律” | 仿射变换保留差值，两个单号就能算出间隔订单数 | 用带密钥的 Feistel 网络或 FPE |
| 第 5 页代码：时钟一回拨就抛异常 | 和第 6 页“小回拨等待”的说法不一致 | 小回拨等待、大回拨才拒发（见上面代码） |
| 第 11 页：“超过 15 分钟就把步长减半” | Leaf 实际是超过 30 分钟才减半 | 15–30 分钟之间不变，防来回抖 |
| “数百倍随机 I/O”“性能断崖” | 无来源 | 说“明显变慢、写放大”，不报具体倍数 |

<small>

**📖 名词解释**
- **分库分表（sharding）**：一张表太大，按某个键拆到多个数据库里存。拆了之后各库的自增 ID 会互相重复。
- **自增主键（AUTO_INCREMENT）**：数据库在插入新行时自动编号 1、2、3…，只在单个库内唯一。
- **单调递增（monotonically increasing）**：后发的 ID 一定比先发的大。“大致按时间递增（roughly time-ordered）”则允许不同机器之间有少量乱序。
- **聚簇索引（clustered index）**：InnoDB 把整行数据按主键顺序放在 B+ 树的叶子页里；主键的顺序就是数据在磁盘上的顺序。
- **页分裂（page split）**：要往一个已经满了的页中间插数据，只能把这页拆成两页各放一半，既慢又浪费空间。
- **写放大（write amplification）**：为了写一点数据，实际写到磁盘的数据多得多（比如为插一行而重写两整页）。
- **UUIDv7 / ULID**：前 48 位是毫秒时间、后面是随机数的 128 位 ID，生成时不用协调，而且按时间排序，插入数据库时是追加写。
- **时钟回拨（clock moving backwards）**：服务器时间被校时（NTP）或闰秒调整后突然往回跳。
- **NTP（Network Time Protocol，网络时间协议）**：服务器定期和标准时间服务器对表的协议。
- **ZooKeeper / etcd（协调服务）**：存少量共享配置、分配编号、做选主的小集群，这里用来分机器号、记录各节点上报的时间。
- **CAS（compare-and-swap，比较并交换）**：“如果现在的值还是 A，就改成 B”，一步完成；多个线程同时抢时只有一个成功。
- **AtomicLong**：Java 的原子长整型计数器，多线程同时加一也不会重复或丢失。
- **步长（step）**：号段模式一次从数据库拿多少个号。
- **空洞（gaps）**：有些号被分出去但没用上（例如服务重启丢掉了内存里的号段）。
- **德国坦克问题（German tank problem）**：根据观察到的几个序列号估算总数量的经典统计问题——这就是递增单号会泄露业务量的原因。
- **仿射变换（affine transform）**：`a × x + b` 这类“乘一个数再加一个数”的变换；输入相差多少，输出就按固定比例相差多少，所以藏不住规律。
- **Feistel 网络（Feistel network）**：用密钥把数字分成两半反复混合的可逆结构，没有密钥无法还原，也看不出相邻关系。
- **保格式加密（FPE，format-preserving encryption）**：加密后结果和原来格式一样（比如还是 18 位数字），标准算法有 NIST FF1 / FF3-1。
- **KMS（key management service，密钥管理服务）**：集中保管加密密钥的服务，应用只能调用它、拿不到明文密钥。

</small>

### 3.12 ★ Top-K / Trending（实时热门榜：最近一小时最热的 K 个） <a id="s3-12"></a> [↑ 目录](#toc)

> **60 分钟讲法（60-minute talk track）**：面试时只主动讲这张表；下面的内容是被追问时的备用材料。时间按 [§1.3](#s1-3)。
>
> | 时间 | 讲什么 | Say it |
> |---|---|---|
> | 0–7′ 需求 | 最近 1 小时、每分钟刷新、可以近似；1M 事件/秒，1 亿个不同 item/小时，K ≤ 100 | *"Last hour, refreshed every minute, approximate is fine — billing would be a different answer."* |
> | 7–12′ 估算 | 精确计数 1 亿 × 60 B ≈ 6 GB，分 32 个分区放得下；滑动窗口和多维度会再乘上去 | *"Exact counts are about six gigabytes, which fits once partitioned, so I start exact."* |
> | 12–32′ 主流程 + 演进 | v1 小规模直接 `ZINCRBY`；百万级：Kafka 按 itemId 分区 → Flink 窗口计数 → 每个分区大小为 k 的小顶堆 → 合并 → 每个窗口写新的 Redis key 再切指针 | *"I partition by item ID so each item is counted in one place, keep a size-k heap per partition, and merge."* |
> | 32–41′ 深挖 ① 合并为什么精确 | 决定：按 itemId 分区，全局前 K 一定在某个分区的本地前 K 里。放弃：随机或按 userId 分区（会漏掉每个分区都不高、加起来很高的 item）。代价：爆款压在一个分区 → 两阶段聚合 | *"The merge is exact because no item is split across partitions; a hot item gets two-phase aggregation."* |
> | 41–50′ 深挖 ② 滑动窗口与迟到数据 | 决定：一分钟一个桶，加最新的、减最旧的；watermark = 最大事件时间 − 允许乱序，更晚的走旁路输出。放弃：无限等迟到数据。代价：等得越久越准，但榜单越旧 | *"The watermark bounds how long I wait; later events go to a side output and are corrected afterwards."* |
> | 50–57′ 失败 + 不做什么 | 损失边界：流处理挂了，API 继续读上一个完整窗口的 key。不做：v1 就上 Flink。指标：窗口输出延迟、迟到事件比例、最热分区的消费积压 | *"If the pipeline stalls, the API keeps serving the last complete window. I'd watch output lag, late-event rate, and the hottest partition's backlog."* |
> | 57–60′ 总结 | 先精确、规模逼出来再近似；读路径不碰流处理 | *"Exact until scale forces approximation, and the read path never touches the stream."* |

> **题目（EN）**: *"Design a service that shows the top K most-viewed items (videos, products, hashtags) over the last hour, updated every minute, at about one million view events per second."*
>
> ```text
> Input : a stream of events  {itemId: "v42", userId: "u7", ts: 1793944130123}
> Query : GET /trending?window=1h&k=10
> Output: [{"itemId":"v42","count":918233}, {"itemId":"v17","count":702114}, ...]   // refreshed every ~60 s
> ```
>
> 本节是 §3.9 [#18](#sd-18) 的完整版，主体讲“从海量事件里选出前 K 名”；单个热点计数（大 V 帖子的点赞数）用的分片计数器（sharded counter）见 [热点、重算与上线](#h15)。

**先问清的需求（scoping）**

| 问什么 | 为什么影响设计 | 默认假设 |
|---|---|---|
| 时间范围：全时段 vs 最近 1 小时 / 1 天 | 全时段只加不减，一个计数器就够；“最近 1 小时”要让旧数据**过期**，需要窗口（window） | 最近 1 小时，每分钟刷新 |
| 新鲜度（freshness）：秒级还是分钟级 | 决定窗口粒度和要等迟到数据多久 | 分钟级 |
| 精确（exact）还是近似（approximate） | 决定能不能用 Count-Min 这类概率结构 | 热门榜接受近似；计费类必须精确 |
| 数“次数”还是数“人数” | 同一个人刷 1000 次算不算 1000？防刷要按去重用户数（distinct users） | 数次数，单用户每窗口限计 1 次（可选） |
| 维度（dimension）：全站 / 按国家 / 按类目 | 维度一多，榜单数量相乘 | 全站 + 热门国家 |
| 规模：事件/秒、每小时不同 item 数、K 多大 | 决定能不能精确计数 | 1M 事件/秒；1 亿不同 item/小时；K ≤ 100 |

> EN: *"Before I draw anything: is it all-time or a sliding window, how fresh does it need to be, and can it be approximate? For a trending list I'd assume the last hour, refreshed every minute, approximate is fine — billing would be a different answer."*

**估算（back-of-the-envelope）——它决定要不要近似**
- 每小时事件数：1M/s × 3600 ≈ **36 亿**。
- **精确计数**：1 亿个 item × 每个约 60 B（id + 计数 + 哈希表开销）≈ **6 GB**；按 itemId 分 32 个分区，每个约 200 MB。**一个固定窗口（fixed window）精确计数通常放得下**，所以默认先说精确。
- 真正撑爆内存的是**滑动窗口**：“最近 60 分钟、每分钟滑动”要保留 60 个分钟桶，内存 ×60；再乘上国家 × 类目的维度，就该上近似结构了。
- Count-Min 的大小这样算（见下方公式）：每个分区每小时约 N = 36 亿 / 32 ≈ 1.1 亿事件；第 K 名大约 10 万次，希望误差 ≤ 1%（1,000 次），所以 ε ≈ 1,000 / 1.1 亿 ≈ 9×10⁻⁶ → w = e/ε ≈ 30 万列，d = ln(1/0.01) ≈ 5 行 → 150 万个 4 字节计数器 ≈ **6 MB/分区**。
> EN: *"Exact counts for a hundred million items are about six gigabytes, which fits once partitioned, so I'd start exact. Sliding windows and per-country boards multiply that, and that's where Count-Min earns its place — about six megabytes per partition for a one-percent error on the K-th item."*

**演进（evolution）：别一上来就画 Flink**
- **v1（几万事件/秒以内）**：每个事件 `ZINCRBY trending <itemId> 1`，读 `ZREVRANGE 0 K-1`。简单，但 Redis 单线程、单 key 是热点，滑动窗口要自己按分钟分 key 再 `ZUNIONSTORE`。游戏排行榜这类全时段单榜停在这一步就够；并列与分页用 **score + 时间戳复合排序**。
- **v2**：应用服务器先在内存里按秒预聚合（pre-aggregate），每秒批量写一次 `ZINCRBY`，写量降两三个数量级。
- **v3（百万事件/秒）**：下面的流式管道（streaming pipeline）。
> EN: *"At a few thousand events per second I'd just ZINCRBY a sorted set. I move to a streaming pipeline only when one Redis key becomes the bottleneck."*

#### 主路径：按 itemId 分区 → 窗口计数 → 本地 top-k → 合并 → Redis <a id="h12"></a> [↑ 目录](#toc)

![流式 Top-K：按 itemId 分区、窗口计数、本地 top-k、合并、写 Redis](img/26-topk-streaming-pipeline.svg)

1. **Kafka 按 itemId 分区（partition key = itemId）**：同一个 item 的所有事件进同一个分区，所以**每个 item 只在一个地方被计数**，每个分区里的计数都是完整的。这是整个设计能精确合并的前提。
2. **Flink 窗口计数（windowed count）**：每个分区一个任务，在窗口内维护 `itemId → count`。窗口按事件时间（event time）划分，不按机器收到的时间。
3. **本地 top-k 堆（local top-k heap）**：窗口结束时，每个任务用**大小为 k 的小顶堆（min-heap）**扫一遍计数表：新 item 比堆顶大就替换堆顶，O(n log k)。（LeetCode 347 同一个套路。）
4. **合并（merge）**：一个单并行度的合并任务收齐所有分区的本地 top-k，再取一次 top-k。**因为 item 不跨分区，全局前 K 一定出现在某个分区的本地前 K 里，所以合并是精确的。** 如果按随机或按 userId 分区，同一个 item 的计数被拆散到多个分区，本地前 K 的并集就会漏掉“每个分区都不高、加起来很高”的 item。
5. **写 Redis 有序集合（sorted set, ZSET）**：每个窗口写一个新 key（如 `trending:global:202611051310`），写完再把指针 key 切过去；API 只读，`ZREVRANGE key 0 9`。读路径完全不碰流处理。

> EN: *"I partition events by itemId so each item is counted in exactly one place. Each Flink task keeps windowed counts and a size-k min-heap, and a single merge task combines the local top-k lists. That merge is exact because no item is split across partitions. The result is written to a new Redis key per window and a pointer is swapped, so the API only ever reads a complete list."*

#### 精确 vs 近似：Count-Min Sketch + Space-Saving <a id="h13"></a> [↑ 目录](#toc)

![Count-Min Sketch 估计次数；Space-Saving 只用 k 个槽找出高频项](img/27-count-min-space-saving.svg)

- **Count-Min Sketch（计数草图）**：d 行 × w 列的计数器，每行一个哈希函数。来一个事件，每行把对应格子 +1；查询时取 d 个格子里的**最小值**。
  - 只会多算、不会少算（别的 item 撞到同一格只会让数变大）。
  - 误差保证：以至少 1 − δ 的概率，多算的量 ≤ ε × N（N = 窗口内总事件数）。大小：w = ⌈e/ε⌉，d = ⌈ln(1/δ)⌉。**误差是相对总量 N 的**，所以只对高频 item 准，长尾 item 的估计没意义——这正好符合 top-K 的需要。
  - 它能回答“E 大概出现了几次”，但**列不出谁最多**，所以要配一个候选名单。
  - 同样哈希的两个草图可以**逐格相加或相减**，滑动窗口能直接用（见下一小节）。
- **Space-Saving（高频项算法, heavy hitters）**：只留 k 个槽。新 item 已在表里就 +1；不在且表满了，就**踢掉计数最小的那个，新 item 继承它的计数再 +1**。
  - 保证：出现次数超过 N/k 的 item 一定在表里；每个计数最多多算 N/k。
  - 用“stream summary”链表可以 O(1) 找到最小值；面试写 O(k) 扫描版就够。
- **一起用**：Space-Saving（或每分钟的本地 top-k）给候选名单，Count-Min 或精确计数给排序。近似时每个分区要**多留一些候选**（例如 K=10 时本地留 1,000 个），给误差留余量（headroom）。
- **什么时候必须精确**：计费、结算、广告扣费、配额。这些走精确计数 + 批处理对账（reconciliation），见 §3.9 #26。

```java
public class SpaceSaving
{
    private final int capacity;
    private final Map<String, Long> countMap = new HashMap<>();

    public SpaceSaving(int capacity)
    {
        this.capacity = capacity;
    }

    public void add(String item)
    {
        Long count = countMap.get(item);
        if (count != null)
        {
            countMap.put(item, count + 1);
            return;
        }
        if (countMap.size() < capacity)
        {
            countMap.put(item, 1L);
            return;
        }
        String minItem = null;
        long minCount = Long.MAX_VALUE;
        for (Map.Entry<String, Long> entry : countMap.entrySet())
        {
            if (entry.getValue() < minCount)
            {
                minCount = entry.getValue();
                minItem = entry.getKey();
            }
        }
        countMap.remove(minItem);
        countMap.put(item, minCount + 1);
    }

    public List<Map.Entry<String, Long>> topK(int k)
    {
        PriorityQueue<Map.Entry<String, Long>> minHeap = new PriorityQueue<>(Map.Entry.comparingByValue());
        for (Map.Entry<String, Long> entry : countMap.entrySet())
        {
            minHeap.offer(entry);
            if (minHeap.size() > k)
            {
                minHeap.poll();
            }
        }
        List<Map.Entry<String, Long>> result = new ArrayList<>(minHeap);
        result.sort(Map.Entry.<String, Long>comparingByValue().reversed());
        return result;
    }
}
```

> 走一遍（k = 3）：已有 A:9, B:5, C:2 → 来了 A：A 在表里，变 A:10 → 来了 D：不在表里且表满，最小的是 C:2，踢掉 C，写入 D:3。D 的真实次数可能只有 1，多算的最多是 2（被踢者 C 的计数）。`topK(2)` 用大小为 2 的小顶堆，返回 A:10, B:5。

> EN: *"If exact counters don't fit, Count-Min Sketch gives me a fixed-size frequency estimate that only over-counts, by at most epsilon times the window total, and Space-Saving keeps the candidate list in k slots — anything above N over k is guaranteed to be there. I keep extra candidates per partition to absorb the error."*

#### 窗口与迟到数据：滚动 / 滑动 / watermark <a id="h14"></a> [↑ 目录](#toc)

- **滚动窗口（tumbling window）**：固定长度、不重叠，例如每分钟一个（0–1 分、1–2 分…）。最便宜。
- **滑动窗口（sliding window）**：长度 1 小时、每分钟往前滑一次。实现上**不要每分钟重算一小时**，而是用 60 个一分钟的桶：
  - 精确计数：维护一份“当前一小时”的累计表，每分钟**加上最新一分钟、减去滑出去的那一分钟**，再从累计表里重选 top-k（小顶堆不能处理“减少”，所以选前 K 是每分钟重做一次）。
  - 近似计数：每分钟一个 Count-Min 草图；一小时的草图 = 累计草图 + 最新一分钟 − 最老一分钟（逐格加减）。候选名单 = 最近 60 个分钟的本地 top-k 的并集，再用一小时草图给它们排序。
- **watermark（水位线）**：Flink 对“时间戳早于 T 的事件基本都到了”的估计，通常是“见过的最大事件时间 − 允许乱序时间（例如 30 秒）”。watermark 越过窗口结束时间，窗口才出结果。
- **比 watermark 还晚的事件**：三种处理——丢掉；放进旁路输出（side output）事后修正；或者设 allowed lateness，让窗口再更新一次结果。取舍是**等得越久越准，但榜单越旧**。热门榜通常等几十秒就够。
> EN: *"I use one-minute buckets and slide by adding the newest bucket and subtracting the oldest — Count-Min sketches add and subtract cell by cell, so that works for the approximate path too. The watermark trails the max event time by about thirty seconds; anything later goes to a side output instead of holding the board back."*

#### 热点、重算与上线 <a id="h15"></a> [↑ 目录](#toc)

- **热点 item（hot key / skew）**：按 itemId 分区意味着一个爆款的全部流量压在一个分区。**两阶段聚合（two-phase aggregation）**：第一阶段 key 加随机后缀 `itemId#0..7`，分散到 8 个任务各自计数；第二阶段按 itemId 再聚合一次，然后才进入本地 top-k。因为第二阶段又回到“一个 item 一个地方”，合并仍然精确。
- **单个热点计数（大 V 帖子的点赞 / 浏览）= 分片计数器（sharded counter）**（Grokking 课程）：完整的点赞系统见 [#43](#sd-43)。这和“选出前 K 名”是两个问题。一个计数器拆成 N 个分片，写随机 / 轮询 / 按负载落到某个分片，**定期汇总后缓存总数**（读到的是略旧的值）。分片数按预期写量估（作者粉丝数），再按实测增减；分片越多写越便宜、读越贵。**只适合可以最终一致的计数**——余额、库存不能这么做。

![分片计数器：拆分热点 key，定期汇总](img/18-sharded-counters.svg)

- **防刷（bots）**：热门榜更合理的是数“多少不同用户看过”。用 HyperLogLog 按 item 估去重用户数，或者每个 (user, item, window) 只计一次（用一个短 TTL 的去重集合）。
- **多维度榜单**：key 变成 `(country, category, itemId)`，每个组合一份 top-k。例如地区趋势：每个 hashtag 按地区计数 + 滑动窗口，各地区的局部 top-K 再合并成全局。只给流量大的维度做实时榜；长尾维度从 OLAP 存储（Druid / Pinot / ClickHouse）按需查询。
- **重算（recompute）**：计数逻辑有 bug、或要补历史时：
  - **Lambda 架构**：流式路径（快、可能近似）+ 批处理路径（每晚跑 Spark 全量、精确），批结果覆盖流结果。代价是同一套逻辑写两遍，两边可能算得不一样。
  - **Kappa 架构**：只有流式路径；重算就是把新版本作业从 Kafka 的旧 offset 重放一遍，写到新的输出 key，验证后切指针。前提是 Kafka 保留期够长（见 [§2.18](#s2-18) 第 2 题：日志可回放）。热门榜默认选 Kappa。
- **故障恢复**：Flink 定期 checkpoint 计数状态和 Kafka offset，挂了从 checkpoint 恢复。结果按窗口 key 覆盖写（upsert），重复执行也不会把数算两遍——这是幂等（idempotent）输出，不需要端到端事务。
> EN: *"A viral item would pin one partition, so I salt the key for a first-stage count and re-aggregate by itemId before the top-k step, which keeps the merge exact. For recomputation I'd go Kappa: replay Kafka into a new output key, compare, then swap the pointer."*

#### 追问 & 英文回答 <a id="h16"></a> [↑ 目录](#toc)

| 追问 | 要点 | EN |
|---|---|---|
| 为什么按 itemId 分区，不按 userId？ | 按 itemId 每个 item 只在一个分区计数，本地前 K 合并就是精确的；按 userId 会把一个 item 拆散，合并会漏 | *"Partitioning by item keeps each item's count in one place, so merging local top-k lists is exact. By user, an item's count is split and the merge can miss it."* |
| 为什么不直接 Redis `ZINCRBY`？ | 小规模就该这么做；百万级时单 key 是热点、单线程扛不住，滑动窗口也不好做 | *"At small scale I would. At a million events a second one sorted-set key becomes a hot spot, so I pre-aggregate in the stream and write once per window."* |
| 滑动窗口怎么做？ | 一分钟桶；累计表加新减旧；top-k 每分钟重选；近似时用草图逐格加减 | *"One-minute buckets, add the newest, subtract the oldest, re-select top-k each minute."* |
| 什么时候用近似？误差多大？ | 精确计数放不下时（滑动窗口 × 维度）；Count-Min 只多算，误差 ≤ εN，按第 K 名的量级定 ε | *"Only when exact state doesn't fit. Count-Min over-counts by at most epsilon times N, so I size epsilon against the count of the K-th item."* |
| 爆款把一个分区打满？ | key 加盐两阶段聚合，第二阶段按 itemId 合并，仍然精确 | *"Salt the key for a first-stage count, then re-aggregate by itemId."* |
| 迟到事件？ | watermark = 最大事件时间 − 允许乱序；更晚的走旁路输出或 allowed lateness；等得久更准但更旧 | *"The watermark bounds how long I wait; later events go to a side output."* |
| 计数逻辑有 bug，怎么重算？ | Kappa：从 Kafka 重放到新 key，比对后切指针；Lambda 要维护两套逻辑 | *"Replay Kafka into a new key, verify, swap the pointer."* |
| 有人刷榜？ | 数去重用户（HyperLogLog）或每用户每窗口只计一次 | *"I'd rank by distinct users with HyperLogLog, not raw views."* |

<small>📖 名词解释</small>
<small>

- **Top-K**：从很多元素里选出最大的 K 个。
- **小顶堆（min-heap）**：堆顶永远是最小值的树形结构。保持大小为 k，堆里剩下的就是最大的 k 个。
- **滚动窗口（tumbling window）**：首尾相接、不重叠的固定时间段，例如每分钟一段。
- **滑动窗口（sliding window）**：固定长度、按步长往前移动的时间段，例如“最近 60 分钟、每分钟更新”。
- **事件时间（event time）**：事件真正发生的时间，不是服务器收到它的时间。
- **watermark（水位线）**：流处理系统认为“这个时间之前的事件基本都到齐了”的时间点。
- **旁路输出（side output）**：把迟到的数据单独输出，不影响主结果，事后再修正。
- **Count-Min Sketch（计数草图）**：用固定大小的计数器表估计每个元素出现次数，只会多算不会少算。
- **Space-Saving（高频项算法）**：只用 k 个槽找出最频繁的元素，满了就踢掉计数最小的。
- **heavy hitters（高频项）**：出现次数特别多的那几个元素。
- **两阶段聚合（two-phase aggregation）**：先把热点 key 打散分别计数，再按原 key 合并。
- **HyperLogLog**：用很小的内存估算“有多少个不同的元素”（去重计数）。
- **Lambda / Kappa 架构**：Lambda 是流式 + 批处理两条路径；Kappa 只有流式，靠重放日志重算。
- **checkpoint（检查点）**：流处理定期保存的状态快照，挂了可以从这里恢复。
- **OLAP 存储**：为大量聚合查询优化的分析型数据库，例如 Druid、Pinot、ClickHouse。
</small>

### 3.13 ★ Tinder：滑卡、配对、配对通知 <a id="s3-13"></a> [↑ 目录](#toc)

> **60 分钟讲法（60-minute talk track）**：面试时只主动讲这张表；下面的内容是被追问时的备用材料。时间按 [§1.3](#s1-3)。
>
> | 时间 | 讲什么 | Say it |
> |---|---|---|
> | 0–7′ 需求 | 看附近的人、左滑右滑、互相右滑就配对、双方都收到通知；5,000 万 DAU；聊天和付费功能不在范围内 | *"Core loop only: a deck of nearby people, swipes, a match when both swipe right, and both sides told. Chat and payments are out of scope."* |
> | 7–12′ 估算 | 50 亿次滑动/天 ≈ 5.8 万/秒，峰值约 17 万/秒；配对约 5,000 万/天 ≈ 580/秒 | *"Swipes dominate at about sixty thousand a second; matches are a few hundred a second, so the notification path is small."* |
> | 12–30′ 主流程 | 卡片：按地理格子预算好一叠候选放缓存；滑动：一对人一行、两个标志位、原子地置位；配对：match 行和 outbox 行同一个事务；通知：Kafka → 在线走 WebSocket，离线走 APNs / FCM | *"One row per pair with two flags, set atomically, so a simultaneous double right-swipe can't be missed or doubled."* |
> | 30–40′ 深挖 ① 同时右滑 | 决定：pair 行按 (较小 id, 较大 id) 存，条件更新一次返回两个标志。放弃：先查对方再插入（两边同时查都看不到对方，配对丢了）。代价：pair 表行数 = 右滑次数 | *"Check-then-insert loses the match when both swipe at once; a single-row conditional update doesn't."* |
> | 40–50′ 深挖 ② 通知不丢不重 | 决定：配对先落库再推；match ID 当去重键；App 打开时按“上次看到的位置”拉配对。放弃：只靠推送。代价：多一张 outbox 表 | *"The match row is the truth; push is a hint. If the push is lost, the app pulls missed matches on open."* |
> | 50–57′ 失败 + 不做什么 | 推送服务挂了不影响滑动；Kafka 积压只会让通知变晚，配对不会丢。不做：v1 跨地区多活。指标：通知延迟 p99、卡片缓存命中率、pair 表写入延迟 | *"If push is down, swiping still works and matches still commit; users just hear about them later."* |
> | 57–60′ 总结 | 正确性在一行里解决；通知是最终一致的旁路 | *"Correctness lives in one row; notification is an eventually consistent side path."* |

> **题目（EN）**: *"Design Tinder: users see a deck of nearby profiles, swipe right (like) or left (pass), and when two users have both swiped right on each other, both are notified of the match."*
>
> ```text
> GET  /deck?limit=50                      -> [{"userId":"u88","name":"Bob","distanceKm":3}, ...]
> POST /swipes {"targetId":"u88","direction":"RIGHT"}
>                                          -> {"matched":true,"matchId":"m_u17_u88"}
> GET  /matches?since=m_cursor_0193        -> [{"matchId":"m_u17_u88","otherUserId":"u88","createdAt":...}]
> ```
>
> 来源：小红书「System Design拆解 - Tinder如何配对通知」（Harold Z.，2026-11-26，视频），视频只讲配对后怎么通知（要点已并入 [§3.2](#s3-2)）。下面的卡片、滑动存储、同时右滑和估算是按 45–60 分钟面试补全的标准答法。通知部分复用 [§3.2](#s3-2) 和 [#10 Chat](#sd-10) 的连接注册表。

**先问清的需求（scoping）**

| 问什么 | 为什么影响设计 | 默认假设 |
|---|---|---|
| 范围：只要滑卡和配对，还是也要聊天、付费（超级喜欢、看谁喜欢我） | 聊天是另一道题（[#10](#sd-10)） | 卡片 + 滑动 + 配对 + 通知 |
| 规模：DAU、每人每天滑多少 | 滑动是写最多的路径 | 5,000 万 DAU，人均 100 次/天 |
| 配对要多快让对方知道 | 决定要不要长连接 | 在线秒级；离线下次打开前能看到 |
| 左滑要不要永久记住 | 决定卡片里能不能再出现这个人 | 记住，不再出现（可以设 90 天过期） |
| 附近多远、按什么排 | 决定地理索引的粒度 | 用户设定的距离（如 50 km）+ 年龄、性别筛选 |
| 一致性：同时互相右滑会不会漏配对 | 决定滑动写入怎么做 | 不能漏、不能配两次 |

> EN: *"I'll scope it to the core loop: the deck, swipes, matches and match notifications. Chat and paid features are out. Two things must hold: a mutual right-swipe always produces exactly one match, and both people eventually hear about it."*

**估算（back-of-the-envelope）**
- 滑动：5,000 万 × 100 = **50 亿次/天 ≈ 5.8 万/秒**，晚上高峰按 3 倍算约 **17 万/秒**。
- 存储：每次滑动约 40 B（两个 id + 方向 + 时间）→ 每天约 200 GB。左滑占大多数，所以“谁滑过谁”用于卡片过滤时要压缩（见深挖 ③）。
- 配对：假设右滑约一半、其中 2% 成为配对 → 约 **5,000 万次配对/天 ≈ 580/秒**，每次通知 2 个人 → 约 1,200 条通知/秒。通知路径很小，滑动路径才是规模问题。
- 卡片：每次取 50 张，人均每天取 2–3 次 → 约 1.5 亿次/天 ≈ 1,700/秒，读的都是预先算好的缓存。

> EN: *"Swipes are the hot path at about sixty thousand a second, peaking near two hundred thousand. Matches are only a few hundred a second, so notification fan-out is small — the design pressure is on the swipe write and the deck read."*

**API**
- `GET /deck?limit=50`：从缓存里取已经算好的候选；不够了异步补。
- `POST /swipes {targetId, direction}`：返回 `matched` 和 `matchId`。客户端带 `Idempotency-Key`，弱网重发不会重复计数。
- `GET /matches?since=<cursor>`：按游标拉配对，App 打开时和收到推送时都调这个。

**数据模型**

| 表 | 主键 / 分区键 | 内容 | 用途 |
|---|---|---|---|
| `like_pairs` | `(lo_user, hi_user)`，按这对 id 的哈希分片 | `lo_likes_hi`、`hi_likes_lo` 两个标志，时间 | 判断配对；两个人的滑动落在同一行 |
| `swipes_by_user` | `(swiper_id, target_id)`，按 swiper 分片 | 方向、时间 | 卡片过滤“已经滑过的人”；异步写 |
| `matches` | `match_id = hash(lo, hi)`；索引 `(user_id, created_at)` | 两个 user、时间、状态 | 配对的唯一真相，`/matches` 读它 |
| `outbox` | 自增 id | `match_id`、事件类型 | 和 `matches` 同一个事务写，保证事件不丢 |
| `profiles` + 地理索引 | `user_id`；地理格子（geohash / S2 cell）→ user 列表 | 资料、位置、筛选条件 | 生成卡片 |

#### 主流程：滑动 → 原子置位 → 配对 → 通知 <a id="s3-13-flow"></a> [↑ 目录](#toc)

![Tinder：一对人一行两个标志位，配对和 outbox 同一事务，之后通知、聊天、分析分别消费|900](img/40-tinder-match-flow.svg)

1–3. **App → 负载均衡（load balancer）→ API 网关 → Swipe service**：网关鉴权、限流（防脚本狂滑）；Swipe service 把这对人按 `(lo, hi) = (min(a, b), max(a, b))` 排序，找到同一行。左滑只写 `swipes_by_user`，不碰 `like_pairs`。
4. **原子置位**：在这一行上做一次条件更新，把“我喜欢你”那一位置成 1，同时读回两个标志。
   ```sql
   INSERT INTO like_pairs (lo_user, hi_user, lo_likes_hi, hi_likes_lo)
   VALUES ('u17', 'u88', true, false)
   ON CONFLICT (lo_user, hi_user) DO UPDATE SET lo_likes_hi = true
   RETURNING lo_likes_hi, hi_likes_lo;
   ```
   **两个都是 true → 配对**：同一个事务里插入 `matches`（`match_id` 是唯一键，重复插入直接失败、当成已配对）和一行 `outbox`。返回 `matched: true`，滑的这个人马上看到配对动画。
5. **Outbox publisher** 读新行。
6. **发到 Kafka**，key = match ID。消费者各干各的：A 通知服务；B 聊天服务建会话；C 分析。每个都按 match ID 去重。
7. **通知服务查连接注册表（connection registry）**：对方 App 开着 → 找到他连着的 WebSocket 网关，直接推；没有连接 → 走 APNs / FCM；推送也没到 → 下次打开 App 时 `GET /matches?since=` 拉下来。**配对在推送之前就已经落库**，所以推送丢了只会晚，不会丢。

> EN: *"A right swipe is one conditional upsert on the pair row that returns both flags. If both are set, the same transaction inserts the match and an outbox row. The outbox feeds Kafka; the notification service pushes over the user's open WebSocket if there is one, otherwise APNs or FCM, and the app always reconciles by pulling matches since its last cursor."*

**卡片生成（deck）**
- 用户的位置按地理格子（geohash 或 S2 cell）索引；生成卡片时取用户所在格子和相邻格子里的候选，按年龄、性别、距离筛选。
- 过滤已经滑过的人：每个用户一个**布隆过滤器（Bloom filter）**，存在缓存里。说“滑过”可能误判（少量没滑过的人被跳过），但不会把滑过的人再推出来，这正是卡片要的方向。
- 排序：活跃度、资料完整度、双方都可能喜欢的分数（推荐模型的细节不展开）。
- **预先算好一叠（约 200 张）放缓存**，`GET /deck` 只读缓存；剩不到 50 张时异步补。位置变化超过一个格子才重算。

> EN: *"The deck is precomputed: candidates from the user's geo cell and its neighbours, filtered by preferences and a per-user Bloom filter of people already swiped, ranked, and cached about two hundred deep. The read path never runs the geo query."*

#### 深挖 <a id="s3-13-deep"></a> [↑ 目录](#toc)

- **① 两个人同时右滑**
  - 错的做法：“先查对方有没有喜欢我，没有就插入我的喜欢”。Alice 和 Bob 同一毫秒右滑，两边都先查，都看不到对方，都只插入自己的 → **配对永远丢了**。
  - 对的做法：两个人的喜欢**落在同一行**，用一次条件更新完成“置位 + 读回两个标志”。数据库对单行的更新是串行的，后到的那个一定看到两个都是 1。
  - 两边都看到两个 1 怎么办（重试、重放）？`match_id = hash(lo, hi)` 是唯一键，第二次插入失败就当已经配对，不会出现两条配对、两次通知。
  - 用 Redis 也行：`HSET pair:u17:u88 lo 1` 后 `HGETALL` 要放进一段 Lua 脚本里，保证原子；但 Redis 不是持久的真相，配对还是要写数据库。
  - *"Both likes live in one row, and one conditional update sets my flag and returns both. Row-level serialization means whoever lands second sees both flags, and the match ID is a unique key, so a retry can't create a second match."*
- **② 通知不丢、不重、不吵**
  - 不丢：配对和 outbox 同一个事务；推送只是提醒，真相在 `matches` 表，App 打开时按游标补拉。
  - 不重：消费者按 match ID 去重；APNs 的 `apns-collapse-id`、FCM 的 `collapse_key` 设成 match ID，即使重发，手机上也只显示一条。
  - 不吵：配对通知是事务类，走高优先级队列；营销类推送有频率上限，不和它抢。
  - *"Push is a hint, not the record. The app reconciles against the matches table on open, and I set the provider collapse key to the match ID so a duplicate push still shows once."*
- **③ 滑动数据太大**
  - 每天 200 GB，绝大部分是左滑。`like_pairs` 只存右滑；左滑只进 `swipes_by_user`（Cassandra 这类宽表，按 swiper 分区，可以设 TTL）和布隆过滤器。
  - 布隆过滤器大小：一个人滑过 1 万人、误判率 1% 约需 12 KB；5,000 万活跃用户约 600 GB，放 Redis 集群，或按冷热分层（不活跃的用户放回数据库，回来时重建）。
  - *"Right swipes are the only thing the match path needs. Left swipes go to a TTL'd wide table and a Bloom filter for deck filtering — about twelve kilobytes per user for ten thousand swipes at one percent false positives."*
- **④ 热门用户**
  - 一个很受欢迎的人每天收到几十万次右滑：每次右滑都是不同的 pair 行，**不会形成热点行**。
  - 热的是“他出现在很多人的卡片里”：卡片生成时对曝光次数做上限，既控制他的通知量，也让分发更公平。

**失败与运维**
- 推送服务（或 APNs / FCM）挂了：滑动和配对照常写，Kafka 积压，恢复后补发；用户最坏是打开 App 才看到。
- Swipe service 挂一个实例：负载均衡摘掉，客户端带幂等键重试。
- `like_pairs` 某个分片主库挂：这个分片上的右滑短暂失败，客户端重试；不能退化成“先查后插”的旁路，因为那会漏配对。
- 指标：右滑写入 p99、配对到通知送出的延迟 p99、outbox 积压、卡片缓存命中率、布隆过滤器误判率抽样。

**不做什么（v1）**：跨地区多活写（两个人通常在同一地区，按地区部署即可）；实时重算卡片（预算 + 异步补足够）；聊天、付费功能。

**追问 & 英文回答**
- *"Why not just check whether the other person liked you before inserting?"* → *"Two concurrent swipes both read 'no', both insert, and the match is lost. The pair row makes it one atomic operation."*
- *"How does the other user find out if their phone is off?"* → *"APNs or FCM wakes the phone; if that is also lost, the app pulls matches since its cursor on next open. The match row is the source of truth."*
- *"What if the outbox publisher sends the event twice?"* → *"Consumers dedupe on match ID, and the push collapse key is the match ID, so the user still sees one notification."*
- *"Can a user see someone they already passed on?"* → *"The deck filter is a Bloom filter that can only err towards skipping someone extra, never towards showing a person again."*

<small>📖 名词解释</small>
<small>

- **条件更新 / upsert**：一条语句里“没有就插入、有就更新”，数据库保证这一行上原子执行。
- **outbox（发件箱表）**：业务数据和“要发的事件”在同一个事务里写进数据库，再由单独的进程发到消息队列，避免“写库成功、发消息失败”。
- **连接注册表（connection registry）**：记录“哪个用户连在哪台 WebSocket 网关上”的表，通常放 Redis。
- **APNs / FCM**：苹果和谷歌的系统推送服务，App 没在运行时也能弹通知。
- **collapse key（折叠键）**：同一个折叠键的多条推送，手机上只显示最新的一条。
- **布隆过滤器（Bloom filter）**：判断“某个元素在不在集合里”的小内存结构，会误判“在”，不会误判“不在”。
- **geohash / S2 cell**：把地球表面切成格子并编码，相邻位置的编码前缀相同，用来查附近的人。
</small>

---
### 3.14 ★ Spotify：歌单编辑、多设备同步、播放 <a id="s3-14"></a> [↑ 目录](#toc)

> **60 分钟讲法（60-minute talk track）**：面试时只主动讲这张表；下面的内容是被追问时的备用材料。时间按 [§1.3](#s1-3)。
>
> | 时间 | 讲什么 | Say it |
> |---|---|---|
> | 0–7′ 需求 | 建歌单、加歌、删歌、拖动排序、多人协作歌单、手机电脑同步、离线编辑、播放；搜索和推荐不在范围内 | *"Playlists that several devices and several people edit, kept in sync, plus playback. Search and recommendations are out."* |
> | 7–12′ 估算 | 歌单编辑约 7,000/秒峰值，同步读约 7 万/秒峰值；播放 2,000 万人同时在听 × 160 kbps ≈ 3.2 Tbps，只能靠 CDN | *"Playlist writes are small; playback bandwidth is terabits, so audio is a CDN problem, not a service problem."* |
> | 12–30′ 主流程 | 一首歌一行（不是一个大数组）；歌单有版本号和变更日志；其他设备 `GET changes?since=41`；音频按码率切片放对象存储，签名 URL 走 CDN | *"One row per item, a version per playlist, and devices pull the ops since the version they have."* |
> | 30–40′ 深挖 ① 并发编辑和排序 | 决定：每条操作按 item ID 写，位置用留空隙的数字（10、20…），插中间取中值，没空隙了整张歌单重新编号。放弃：整张数组覆盖写（后写的覆盖先写的，丢歌）。代价：重新编号会动所有行 | *"Ops are per item, so two adds never collide; order is a gapped position, renumbered only when a gap runs out."* |
> | 40–50′ 深挖 ② 同步和离线 | 决定：客户端带基础版本号发操作队列，服务器按顺序应用并返回漏掉的操作；日志太旧就发整张快照。放弃：每次打开都下载整张歌单 | *"Clients replay queued ops with an idempotency ID; if their version is older than the log, they get a snapshot."* |
> | 50–57′ 失败 + 不做什么 | 同步通知丢了没关系，打开时按版本号对一次；CDN 一个节点挂了切另一个。不做：OT/CRDT（歌单是条目列表，不是逐字编辑）。指标：同步延迟、快照回退比例、首个音频块延迟 | *"Push only says 'version 42 exists'; the version check on open is what guarantees convergence."* |
> | 57–60′ 总结 | 歌单是一个带版本号的小日志；音频是静态文件 | *"A playlist is a small versioned log; audio is static files behind a CDN."* |

> **题目（EN）**: *"Design Spotify's playlists and playback: users create playlists, add, remove and reorder tracks, share collaborative playlists, and every device sees the same order, including edits made offline. Users can also stream any track."*
>
> ```text
> POST  /playlists/9/items  {"trackId":"song_A","afterItemId":"it_301","clientOpId":"c-77"}
>                           -> {"itemId":"it_512","position":100010,"version":42}
> PATCH /playlists/9/items/it_512 {"afterItemId":"it_118","clientOpId":"c-78"}
>                           -> {"position":350,"version":43}
> GET   /playlists/9/changes?since=41
>                           -> {"version":43,"ops":[{"v":42,"op":"ADD",...},{"v":43,"op":"MOVE",...}]}
> GET   /tracks/song_A/stream?quality=high
>                           -> {"url":"https://cdn.example.com/t/song_A/320/seg_000.ogg?sig=..."}
> ```
>
> 来源：小红书「System Design拆解 - Spotify如何歌单同步」（Harold Z.，2026-12-17，视频）。视频讲到“一首歌一行”和用 position 排序（要点已并入 [§3.9 #29](#sd-29)）；拖动排序的答案来自评论区。版本号、变更日志、离线、播放和估算是按 45–60 分钟面试补全的标准答法。

**先问清的需求（scoping）**

| 问什么 | 为什么影响设计 | 默认假设 |
|---|---|---|
| 范围：歌单、播放、搜索、推荐 | 搜索、推荐各是一道题 | 歌单 + 同步 + 播放 |
| 协作：几个人能同时编辑 | 决定冲突有多频繁 | 协作歌单通常几个人；编辑稀疏 |
| 同一首歌能不能在歌单里出现两次 | 决定条目用 track ID 还是独立的 item ID | 能 → 每个条目有自己的 item ID |
| 离线编辑要不要 | 决定客户端要不要存操作队列 | 要，上线后合并 |
| 同步多快 | 决定要不要推送 | 在线设备几秒内；离线设备打开时 |
| 歌单多大、最热的歌单多少人关注 | 决定读路径的缓存 | 一般几十首，上限 1 万首；编辑精选歌单几千万人关注 |

> EN: *"Each entry gets its own item ID, because the same song can appear twice. I'll assume collaborative playlists have a handful of editors, edits are sparse, offline edits must merge on reconnect, and the biggest editorial playlists have tens of millions of followers but almost no writers."*

**估算（back-of-the-envelope）**
- 用户：2 亿 DAU（假设）。
- 歌单写：人均每天约 1 次编辑 → 2 亿/天 ≈ 2,300/秒，峰值约 **7,000/秒**。很小。
- 同步读：人均每天打开 10 次、每次检查歌单版本 → 20 亿/天 ≈ 2.3 万/秒，峰值约 **7 万/秒**。读的是版本号，大多数回答是“没变”。
- 歌单存储：40 亿个歌单 × 平均 50 首 × 每行约 50 B ≈ **10 TB**，按 playlist ID 分片。
- 播放：假设高峰 2,000 万人同时在听，160 kbps → **约 3.2 Tbps**。这只能是 CDN；源站（对象存储）只处理 CDN 没命中的。
- 曲库：1 亿首，每首 3.5 分钟、三种码率合计约 15 MB → 约 **1.5 PB**，对象存储。

> EN: *"Playlist traffic is a few thousand writes a second and tens of thousands of version checks — a normal sharded database. Playback is about three terabits a second at peak, which only a CDN can serve; the origin is an object store of about a petabyte."*

**数据模型**

| 表 | 主键 / 分区键 | 内容 |
|---|---|---|
| `playlists` | `playlist_id` | 名字、owner、是否协作、**`version`**（每次修改 +1） |
| `playlist_items` | `(playlist_id, item_id)`，按 `playlist_id` 分片 | `track_id`、**`position`**（留空隙的整数）、`added_by`、`added_at` |
| `playlist_changes` | `(playlist_id, version)` | 这次的操作：`ADD` / `REMOVE` / `MOVE` / `RENAME`，带 `client_op_id`；保留最近 N 天或 N 个版本 |
| `playlist_members` | `(playlist_id, user_id)` | 协作者、关注者（关注者多的歌单另存，见深挖 ③） |
| `tracks` | `track_id` | 元数据、每种码率的对象存储路径 |

#### 主流程：编辑 → 版本 +1 → 其他设备按版本补 → 播放 <a id="s3-14-flow"></a> [↑ 目录](#toc)

![Spotify：一行一个条目，每次修改版本 +1；其他设备按版本拉变更；音频从 CDN 取|900](img/41-spotify-playlist-sync.svg)

1–3. **手机 → 负载均衡 → API 网关 → Playlist service**。
4. **一个事务里做三件事**（同一张歌单的数据都在同一个分片上，所以是本地事务）：
   - 插入（或修改、删除）`playlist_items` 的那一行；
   - `playlists.version = version + 1`（这一行的锁也让同一张歌单的修改按顺序执行）；
   - 往 `playlist_changes` 追加一行 `(9, 42, ADD it_512 ...)`。
5. **发 Kafka**（经 outbox 或 CDC），key = playlist ID；**同步通知服务**告诉这张歌单其他在线的设备和协作者：“歌单 9 现在是版本 42”。只发版本号，不发内容。

A. **其他设备补变更**：笔记本手里是版本 41，调 `GET /playlists/9/changes?since=41`，拿到 42 之后的操作，在本地依次应用。版本差太多、日志已经清掉了 → 返回整张歌单快照。
B. **播放**：客户端要某首歌，服务器返回带签名、几分钟过期的 CDN URL；CDN 没命中时回源到对象存储。

> EN: *"Every edit is one local transaction on the playlist's shard: change one item row, bump the playlist version, append the op to the change log. A notifier tells other devices the new version number, and each device pulls the ops since the version it has, or a snapshot if it's too far behind."*

**播放（playback）**
- 上传时转码成 3 种码率（如 96 / 160 / 320 kbps），切成几秒一段的小文件，放对象存储。
- 客户端按网速选码率（自适应码率，adaptive bitrate），网速掉了下一段换低码率。
- **第一段做得小**，并且在用户点之前就预取下一首的第一段，所以点下去马上出声。
- 签名 URL 防盗链；离线下载的歌加密存在本地，许可证定期在线续期。
- 热门歌在 CDN 边缘基本都命中；长尾歌命中率低，靠区域级的中间缓存挡一层。

> EN: *"Audio is transcoded into a few bitrates and small segments in an object store, served through a CDN with short-lived signed URLs. The first segment is small and prefetched for the next track, so playback starts instantly."*

#### 深挖 <a id="s3-14-deep"></a> [↑ 目录](#toc)

- **① 为什么不是一行存整张歌单**
  - 整张歌单存成一个数组：手机加了 A、电脑同时加了 B，两边都是“读整张 → 改 → 写回整张”，后写的覆盖先写的，A 丢了。
  - 一个条目一行：两次添加是两次不同的插入，**根本不冲突**。删除按 item ID 删，删一个已经删掉的条目是空操作。
  - 同一首歌加两次：两个不同的 item ID，两行，都保留。这符合用户预期，也说明为什么键不能用 track ID。
  - *"With one array per playlist, concurrent read-modify-writes lose an add. With one row per item, two adds are two inserts and never conflict."*
- **② 拖动排序：留空隙的位置号**
  - 每行有 `position`，读的时候 `ORDER BY position`。新歌加在末尾：最大值 + 10（视频画面上的例子是 100010、100020）。
  - 拖到 10 和 20 之间：取 15，**只改这一行**。
  - 空隙用完了（10 和 11 之间再插）：把这张歌单整张重新编号成 10、20、30…，版本 +1，在日志里记一次“整体重排”，其他设备收到后直接拉快照。
  - 两个人同时拖同一首歌：都是改同一行的 `position`，后写的生效（last-writer-wins），两个人最后看到的顺序是一样的。对歌单这够了，没必要上 OT / CRDT（那是逐字编辑文档用的，见 [#29](#sd-29)）。
  - 另一种做法：分数索引（fractional indexing），位置用可以无限往中间插的字符串，几乎不用重编号，代价是字符串会越来越长。
  - *"Positions are gapped integers. A move takes the midpoint and touches one row; only when a gap is exhausted do I renumber the playlist, which bumps the version and tells clients to resync."*
- **③ 关注者几千万的热门歌单**
  - 写：几乎只有编辑团队在改，很少。
  - 读：每次修改如果推给 3,000 万关注者，就是一次 3,000 万的扇出（fan-out）。**不推**：只推给协作者和这个人自己的其他设备；关注者打开 App 或打开这张歌单时检查版本号。
  - 整张歌单按 `(playlist_id, version)` 缓存，版本号变了就是一个新 key，不用担心缓存失效；甚至可以放 CDN。
  - *"For an editorial playlist with thirty million followers I don't fan out edits. Followers check the version when they open it, and the snapshot is cached per version, so invalidation is free."*
- **④ 离线编辑**
  - 客户端把离线时的操作排成队列，每个操作带 `client_op_id`（幂等键）和它基于的版本号。
  - 联网后按顺序发；服务器逐条应用（因为操作是按 item ID 写的，不需要复杂的变换），返回新的版本号和期间漏掉的别人的操作。
  - 同一个操作发了两次（网络断在中间）：服务器看到 `client_op_id` 已经处理过，直接返回上次的结果。
  - 冲突的例子：离线时把一首歌拖到第 3 位，同时别人把它删了 → 移动变成空操作，客户端收到“这个条目已删除”。
  - *"Offline edits are a queue of ops, each with a client op ID for idempotency. On reconnect the server applies them in order and returns what the client missed; an op on a deleted item becomes a no-op."*

**失败与运维**
- 同步通知丢了：没关系，设备下次打开时按版本号对一次，一定能追上。推送只是让它更快。
- 一个歌单分片的主库挂了：这些歌单暂时只读（切到副本读），写操作在客户端排队，恢复后重放。
- CDN 一个节点挂了：DNS / Anycast 把用户切到别的节点；签名 URL 和具体节点无关。
- 指标：编辑到其他设备看到的延迟 p99、需要回退到快照的比例（太高说明日志保留太短）、首个音频块的延迟、CDN 命中率、源站出口带宽。

**不做什么（v1）**：OT / CRDT；把整张歌单推给每个关注者；搜索和推荐。

**追问 & 英文回答**
- *"What if two people add the same song at the same moment?"* → *"Two different item IDs, two rows; both stay. If the product wants no duplicates, I'd add a unique constraint on (playlist, track) and the second add becomes a no-op."*
- *"How does a phone that was offline for a month catch up?"* → *"Its version is older than the change log, so it gets a full snapshot at the current version and replays its own queued ops on top."*
- *"Why not CRDTs?"* → *"A playlist is a list of items with sparse edits. Item IDs plus gapped positions give a stable order with last-writer-wins on moves, which is all users notice."*
- *"How do you make playback start instantly?"* → *"Small first segment, prefetch the next track's first segment, and pick a lower bitrate at start, then step up."*

<small>📖 名词解释</small>
<small>

- **版本号（version）**：每次修改加 1 的整数；设备记住自己看到的版本，只要比服务器的小，就知道该补。
- **变更日志（change log）**：按版本号记下每次修改的表，设备可以“只要从某版本之后的变化”。
- **快照（snapshot）**：某个版本时整张歌单的完整内容。
- **分数索引（fractional indexing）**：排序位置用可以无限往两个值中间插的值，插入时不用改别的行。
- **自适应码率（adaptive bitrate）**：按当前网速一段一段地换音质。
- **签名 URL（signed URL）**：带过期时间和签名的链接，过期或被篡改就无法访问。
- **CDC（变更数据捕获）**：从数据库日志里读出每次修改并发到消息队列。
</small>

---
### 3.15 ★ 百万用户广播推送：10 分钟发完、不丢不重 <a id="s3-15"></a> [↑ 目录](#toc)

> **60 分钟讲法（60-minute talk track）**：面试时只主动讲这张表；下面的内容是被追问时的备用材料。时间按 [§1.3](#s1-3)。
>
> | 时间 | 讲什么 | Say it |
> |---|---|---|
> | 0–7′ 需求 | 100 万人、10 分钟；渠道（push / 短信 / 邮件）；广播还是一对一；验证码和营销分优先级；用户能关掉某一类；“10 分钟”指交给推送服务还是用户收到 | *"Ten minutes until we hand it to APNs and FCM — delivery to the phone is outside our control, so I'll measure that separately."* |
> | 7–12′ 估算 | 100 万 / 600 秒 ≈ 1,700 条/秒；拆成 1,000 批、每批 1,000 人；20 个 worker 每批 5 秒 → 约 4 分钟 | *"About seventeen hundred a second. A thousand batches of a thousand users, twenty workers, roughly four minutes, leaving headroom for retries."* |
> | 12–30′ 主流程 | 活动 API 收下就返回 202 → 拆批 → 批次 worker 查偏好、时区、填模板 → 投递表按 (活动, 用户) 唯一插入 → 渠道队列 → 发送 worker 按供应商限速 → 回执更新状态 | *"Split, filter, dedupe, then send at the provider's pace. Each stage is a queue, so each can retry on its own."* |
> | 30–40′ 深挖 ① 不重 | 决定：幂等键 = 活动 ID + 用户 ID，唯一约束；推送带折叠键。放弃：相信队列“恰好一次”。代价：每条多一次数据库写 | *"The queue is at-least-once, so the dedupe key is campaign plus user, enforced by a unique constraint, and the push collapse key catches the last gap."* |
> | 40–50′ 深挖 ② 不丢 + 不吵 | 决定：每批的状态落库，worker 挂了这批重跑；失败按 1、2、4 秒退避，再失败进死信队列；半夜的压到早上，过期的直接丢 | *"Batch status is in the database, so a dead worker's batch is re-leased; night-time sends are deferred, and stale ones expire instead of arriving late."* |
> | 50–57′ 失败 + 不做什么 | 总开关：发错了几秒内停下；失效设备及时清掉。不做：自己维持长连接给离线用户推送。指标：已完成批次 / 1,000、每个供应商错误率、最老消息年龄 | *"There's a kill switch every sender checks, so a wrong campaign stops within seconds, not after a million phones."* |
> | 57–60′ 总结 | 拆批 + 每用户去重 + 按供应商限速 + 能刹车 | *"Batches for progress, a per-user key for no duplicates, per-provider pacing, and a brake."* |

> **题目（EN）**: *"A sports app needs to tell one million followers that a match is starting. Design the system so that all of them get the push within ten minutes, nobody gets it twice, nobody misses it, and nobody is woken up at midnight."*
>
> ```text
> POST /campaigns {"campaignId":"cmp_0412","audience":"followers:match_88","template":"match_start",
>                  "channels":["PUSH"],"priority":"HIGH","expiresAt":"2026-11-24T20:30:00Z"}
>                 -> 202 {"campaignId":"cmp_0412","status":"SPLITTING"}
> GET  /campaigns/cmp_0412
>                 -> {"status":"RUNNING","batchesDone":612,"batchesTotal":1000,"sent":598211,"skipped":13870}
> POST /campaigns/cmp_0412/stop
>                 -> {"status":"STOPPED"}
> ```
>
> 来源：小红书「系统设计面试 百万用户推送怎么不丢不重？」（Chen，2026-11-24，视频），要点已并入 [§3.2](#s3-2)。视频给了四层结构、1,000 人一批、退避 1/2/4 秒 + 死信队列、活动 ID + 用户 ID 去重、状态跟踪、清失效设备、总开关；下面把它补成一场完整面试的答法（估算、数据模型、批次怎么不丢、过期、折叠键）。通用通知系统（一对一、模板、多渠道、outbox）见 [§3.2](#s3-2)，本节只讲**广播**这条路径。

**先问清的需求（scoping）**（视频里的四问 + 两问）

| 问什么 | 为什么影响设计 | 默认假设 |
|---|---|---|
| 渠道：push / 短信 / 邮件 | 每个渠道的供应商、限速、成本不同 | 这次只发 push |
| 一对一还是广播 | 广播要先拆批（fan-out） | 广播给 100 万关注者 |
| 优先级 | 验证码不能排在营销后面 | 比赛开始是高优先级，但和验证码分队列 |
| 用户能不能关掉这一类 | 发之前要过滤 | 能；关了的不发 |
| “10 分钟”指什么 | 交给推送服务我们能控制；用户真正收到取决于手机在不在线 | 10 分钟内交给 APNs / FCM |
| 过了时间还有没有意义 | 比赛开始的通知晚一小时就没用了 | 比赛开始 30 分钟后还没发出的直接丢 |

> EN: *"I'll commit to handing every notification to APNs or FCM within ten minutes; whether the phone is on is outside our control, so delivery and opens are tracked as separate metrics. A match-start push is useless an hour late, so it carries an expiry."*

**估算（back-of-the-envelope）**
- 速率：100 万 / 600 秒 ≈ **1,700 条/秒**（视频的数字）。要留重试和延后的余量，按 3,000 条/秒设计。
- 批次：1,000 人一批 → **1,000 个批次**。一个批次要查 1,000 人的偏好、时区、设备 token（批量查询，几十毫秒）并交出 1,000 条推送，算 5 秒；20 个批次 worker 并行 → 1,000 / 20 × 5 秒 ≈ **250 秒**。
- 推送供应商：APNs 和 FCM 都有单个连接、单个项目的速率上限，具体数字要查当前文档；**设计上按“每个供应商一个令牌桶（token bucket）”来限速**，上限是配置项。
- 投递表：100 万行 × 约 100 B ≈ 100 MB/次活动，按 campaign 分区，保留 30 天后归档。

> EN: *"Seventeen hundred a second on average; I'd design for three thousand to absorb retries. A thousand batches over twenty workers at five seconds each is about four minutes, well inside the ten."*

**数据模型**

| 表 | 主键 | 内容 |
|---|---|---|
| `campaigns` | `campaign_id` | 受众、模板、渠道、优先级、`expires_at`、**`status`**（SPLITTING / RUNNING / STOPPED / DONE）——总开关就是这个字段 |
| `campaign_batches` | `(campaign_id, batch_no)` | 用户范围（游标起止）、`status`（PENDING / LEASED / DONE / FAILED）、租约到期时间、重试次数 |
| `deliveries` | **唯一约束 `(campaign_id, user_id)`** | 设备 token、状态（QUEUED → SENT → DELIVERED → OPENED，或 SKIPPED / FAILED）、供应商返回的 ID |
| `user_prefs` | `user_id` | 每类通知的开关、时区、免打扰时段 |
| `devices` | `(user_id, device_id)` | push token、平台、最后活跃时间、是否失效 |

#### 主流程：拆批 → 过滤和去重 → 按供应商限速发送 <a id="s3-15-flow"></a> [↑ 目录](#toc)

![百万广播：拆成 1,000 批；批次 worker 过滤并按 (活动, 用户) 去重；发送 worker 按供应商限速并检查总开关|900](img/42-broadcast-fanout.svg)

1. **业务方提交活动** → 负载均衡 → Campaign API：校验、写 `campaigns`，**马上返回 202 和 campaign ID**，不在请求里做任何发送。
2. **写活动表**，状态 SPLITTING。
3. **Audience splitter** 按 user_id 游标翻页读关注者名单，每 1,000 人写一行 `campaign_batches`（记录游标范围，不复制 1,000 个 id），并往批次队列放一条任务。写完 1,000 行后活动变成 RUNNING。进度 = DONE 的批次数 / 1,000。
4. **Batch worker** 领一个批次（租约 lease：在表里把这批标成 LEASED、写上到期时间），批量查这 1,000 人的偏好、时区、设备：
   - 关掉了这类通知 → 记 SKIPPED，不发；
   - 现在是他当地的半夜 → 放进**延迟队列（deferred queue）**，到他当地早上 8 点再发；早上 8 点已经过了 `expires_at` → 直接 SKIPPED（比赛都结束了）；
   - 填模板（语言、比赛名字）。
5. **插入投递表**：`INSERT ... ON CONFLICT (campaign_id, user_id) DO NOTHING`。插入成功的才往渠道队列放；插入失败说明这个人已经处理过（批次重跑、消息重复），跳过。
6. **Sender worker** 从渠道队列取，过每个供应商的令牌桶，调用 APNs / FCM。推送带：
   - 折叠键（APNs 的 `apns-collapse-id`、FCM 的 `collapse_key`）= campaign ID → 万一重发，手机上只显示一条；
   - 过期时间（APNs 的 `apns-expiration`、FCM 的 TTL）= `expires_at` → 手机一直不在线，过了就不再送。
7. **发之前查总开关**：活动的 `status` 缓存在每个 sender 本地，几秒刷新一次；变成 STOPPED 就把这条记成 SKIPPED 不发。
- **回执**：供应商返回成功 → SENT；返回“token 无效 / 未注册” → 标记设备失效，以后不再发给它；可重试的错误（超时、429、5xx）→ 按 1、2、4 秒退避重试，3 次还失败 → 死信队列（DLQ），人工看。App 收到推送时回报一次 → DELIVERED；用户点开 → OPENED。

> EN: *"The API only records the campaign and returns 202. A splitter cuts the audience into a thousand cursor ranges. Batch workers lease a batch, drop opted-out users, defer night-time ones, and insert a delivery row keyed by campaign and user — only a successful insert gets queued. Senders pace per provider with a token bucket, check the kill switch, and send with a collapse ID and an expiry."*

#### 深挖 <a id="s3-15-deep"></a> [↑ 目录](#toc)

- **① 不重：为什么要自己去重，去重放在哪**
  - 重复从哪来：队列是**至少一次（at-least-once）**；批次 worker 发到一半挂了，租约到期后这批被别人重跑；APNs 已经收下了但响应在网络上丢了，sender 以为失败又发一次。
  - 前两种：投递表的唯一约束 `(campaign_id, user_id)` 挡住——同一个人在同一个活动里只会进队列一次。
  - 第三种（供应商收下了但我们不知道）**没有办法在我们这边百分之百挡住**：这是“发出去”和“记下来”之间的缝。缩小它：sender 先把这行标成 SENDING 再调用，超时的重试前查一下状态；最后一道是折叠键，就算真的发了两次，手机上也只显示一条。
  - *"Unique (campaign, user) stops re-queued batches and duplicate messages. The one gap I can't close is 'provider accepted, ack lost' — for that, the collapse ID makes a second send replace the first on the phone."*
- **② 不丢：批次和消息怎么不丢**
  - 批次：状态在数据库里，不在 worker 内存里。worker 领批次时写租约到期时间（比如 2 分钟），定期续约；挂了租约过期，别的 worker 重新领。因为第 5 步有唯一约束，重跑一个做了一半的批次是安全的。
  - 消息：渠道队列持久化；发送失败按退避重试，多次失败进 DLQ，有**安全的重放路径**（重放也走唯一约束和总开关）。
  - 卡住的检测：告警看“最老的 PENDING 批次多久了”和“渠道队列最老消息年龄”，不只看队列长度。
  - *"Batch state lives in the database with a lease, so a crashed worker's batch is picked up again, and the unique delivery key makes that replay safe."*
- **③ 不吵：免打扰和过期**
  - 用户时区存在 `user_prefs`；当地 23:00–08:00 的放延迟队列。
  - **过期比延后更重要**：比赛开始的推送早上 8 点到就没意义了。每个活动带 `expires_at`，延迟队列到点时、sender 发之前都检查一次；推送本身也带过期时间，手机离线超过这个时间就不送。
  - 验证码这类事务消息不受免打扰限制，走另一个队列（[§3.2](#s3-2) 的优先级队列）。
  - *"Quiet hours defer, but expiry wins: a match-start push that would land after the match is dropped, both in our deferred queue and via the provider's expiry header."*
- **④ 总开关（kill switch）**
  - 内容发错了（比分写错、发给了错的人群），要在发到一半时停下。`POST /campaigns/{id}/stop` 把状态改成 STOPPED。
  - 生效时间 = sender 缓存刷新间隔（几秒）。已经交给 APNs 的收不回来，所以越早发现越好：**先发 1% 灰度**，看几分钟点击率和投诉，再放剩下的 99%。
  - 停下之后，队列里剩下的消息被取出来时检查状态，直接记 SKIPPED；不需要去队列里一条条删。
  - *"Stop flips the campaign status; senders re-read it every few seconds and skip anything left in the queue. What's already at APNs can't be recalled, which is why a big campaign goes to one percent first."*
- **⑤ 失效设备**
  - 用户换手机、卸载 App 后，旧 token 会被 APNs / FCM 报“未注册”。收到就把设备标成失效，下次活动不再查它。
  - 不清的后果：每次活动都有一大批白发的请求，占掉供应商限额，还会被供应商当成滥用。

**失败与运维**
- APNs 或 FCM 一边出问题：熔断器（circuit breaker）只断那一个供应商，iOS 的消息在队列里等，Android 照常发；恢复后按限速补发，过期的丢掉。
- Splitter 挂了：活动停在 SPLITTING，已经写好的批次照常被处理；splitter 重启后从最后一个游标继续写。
- 数据库是瓶颈：投递表的写入 = 1,700 行/秒，按 campaign 分区，批量插入（1,000 行一次）就够。
- 指标：已完成批次 / 总批次、每个供应商的成功率和延迟、SKIPPED 按原因分（关闭、半夜、过期、失效设备）、DLQ 数量、到 DELIVERED / OPENED 的比例。

**不做什么（v1）**：自己维持长连接给不在前台的手机推（交给 APNs / FCM）；“恰好一次”的承诺（只承诺不重复入队 + 折叠键）；每个用户的个性化发送时间（先按时区）。

**追问 & 英文回答**
- *"Can you guarantee exactly once?"* → *"Not end to end — the provider can accept a message whose ack we lose. I guarantee each user is queued once per campaign, and the collapse ID makes a rare second send invisible."*
- *"What if a worker dies halfway through a batch?"* → *"Its lease expires and another worker re-runs the batch; users already inserted in the delivery table are skipped."*
- *"How do you show progress?"* → *"Batches done out of a thousand, plus sent, skipped by reason, and failed counts from the delivery table."*
- *"Someone sent the wrong text. Now what?"* → *"Hit stop. Senders see it within seconds and skip the rest. That's also why large campaigns go to one percent first."*
- *"What does 'within ten minutes' mean?"* → *"Handed to APNs or FCM within ten minutes. Delivery depends on whether the phone is online, so I track it separately with app-side receipts."*

<small>📖 名词解释</small>
<small>

- **扇出（fan-out）**：把一条“发给 100 万人”的请求拆成很多条小任务分别处理。
- **租约（lease）**：worker 领任务时写下“我在做、到某时间为止”，过期没续约，任务就能被别人重新领。
- **至少一次（at-least-once）**：消息保证会送到，但可能送到不止一次，所以消费者要自己去重。
- **令牌桶（token bucket）**：按固定速度往桶里放令牌，每发一条拿一个，没有令牌就等，用来限速。
- **死信队列（dead letter queue, DLQ）**：重试多次仍失败的消息单独放的队列，等人工处理或安全重放。
- **折叠键（collapse ID / collapse key）**：同一个折叠键的推送，手机上只保留最新一条。
- **熔断器（circuit breaker）**：下游错误率太高时暂时不再调用它，过一段时间再试探。
- **灰度（canary）**：先发给一小部分人，没问题再发给全部。
</small>

---

### 3.16 ★ YouTube：上传、转码、播放 <a id="s3-16"></a> [↑ 目录](#toc)

> **60 分钟讲法（60-minute talk track）**：面试时只主动讲这张表；下面的内容是被追问时的备用材料。时间按 [§1.3](#s1-3)。
>
> | 时间 | 讲什么 | Say it |
> |---|---|---|
> | 0–7′ 需求 | 上传大文件、处理、播放；约 2 秒开播；搜索、推荐、直播不做 | *"Upload, process, watch. Search, recommendations and live streaming are out for today."* |
> | 7–12′ 估算 | 每天 10 万次上传、1 亿次播放，1 : 1,000 → 出网约 11 PB/天，这是最大的成本 | *"Each upload is watched about a thousand times, so I can spend more on upload if it makes playback cheaper."* |
> | 12–30′ 主流程 | 分片直传对象存储 → 每个切片一个转码任务 → manifest → READY；播放器读 manifest，从 CDN 一片一片拿 | *"The file never touches our servers: signed part URLs in, CDN segments out."* |
> | 30–40′ 深挖 ① 爆款视频 | 决定：边缘合并相同请求 + origin shield。放弃：把所有新视频提前推到所有边缘。代价：第一批观众多等一次回源 | *"A million viewers miss at once; the origin should see one request per region, not a million."* |
> | 40–50′ 深挖 ② 转码出错和回滚 | 决定：输出写到带版本的路径，manifest 指针最后才切。放弃：原地覆盖。代价：短期多存一份 | *"A bad encoder release is a data problem, so rollback means flipping the manifest pointer, not just redeploying."* |
> | 50–57′ 失败 + 不做什么 | 转码积压时先出 360p；一家 CDN 挂了切另一家。指标：上传到可播放的时间、首帧延迟、卡顿率、CDN 命中率 | *"Under backlog I publish 360p first and add the higher qualities later."* |
> | 57–60′ 总结 | 写路径慢但可重试；读路径几乎都是静态文件 | *"Slow, retryable writes; static, cacheable reads."* |

> **题目（EN）**: *"Design YouTube: creators upload large videos, and viewers around the world can start watching within about two seconds on any device and network."*
>
> ```text
> POST /videos                {"title":"My trip","sizeBytes":2000000000,"contentType":"video/mp4"}
>                             -> {"videoId":"v9","uploadId":"u1","partSizeBytes":10000000}
> POST /videos/v9/part-urls   {"uploadId":"u1","partNumbers":[1,2,3]}
>                             -> {"urls":["https://raw.example.com/v9?part=1&sig=...", ...]}
> POST /videos/v9/complete    {"uploadId":"u1","parts":[{"n":1,"checksum":"..."}, ...]}
>                             -> 202 {"status":"PROCESSING"}
> GET  /videos/v9             -> {"status":"READY","title":"My trip","manifestUrl":"https://cdn.example.com/v9/3/master.m3u8?sig=..."}
> POST /videos/v9/views       {"viewId":"w-55"}   -> 202
> ```
>
> 来源：小红书「系统设计面试：设计 YouTube」（Codemia.io，2026-12-23，视频，https://xhslink.com/o/2qeSk5YKez4 ）。上传、切片、播放、成本、爆款、播放计数来自视频；API、数据模型、回滚、降级和标了“补充”的数字是按 60 分钟面试补全的。推荐、per-shot encoding、“问视频”见 [§3.9 #28](#sd-28)。

**先问清的需求（scoping）**

| 问什么 | 为什么影响设计 | 默认假设 |
|---|---|---|
| 范围：搜索、推荐、直播 | 各是一道单独的题 | 不做，说成以后再加 |
| 文件最大多大 | 决定要不要分片和断点续传 | 最大 10 GB |
| 上传后多久能看 | 决定转码的并行度 | 几分钟内，可以先出低清 |
| 开播要多快、观众在哪 | 决定要不要 CDN | 约 2 秒，全球 |
| 播放数要多准 | 决定能不能异步汇总 | 晚一两分钟没关系 |

**估算（back-of-the-envelope）**
- 上传：10 万/天 ≈ **1.2/秒**。播放：1 亿/天 ≈ **1,157/秒**，峰值 3–5 倍。
- 一次播放：平均看 7.5 分钟 × 2 Mbps ≈ 112.5 MB。× 1 亿 = **11.25 PB/天 ≈ 130 GB/秒**（约 1 Tbps 平均）。
- 切片请求（补充）：7.5 分钟 ÷ 2 秒 = 225 个切片，× 1 亿 ≈ **26 万次/秒**。切片改成 4 秒，请求数减半，但换清晰度会慢一点。
- 每月的钱（视频给的数）：

| 项目 | 每月 | 怎么来的 |
|---|---|---|
| CDN 出网 | **约 $13.5M** | 11.25 PB/天 × 约 $0.04/GB ≈ $450K/天 |
| 存储 | 约 $720K | 约为 CDN 的 1/19 |
| 转码 | 约 $500K | 约为 CDN 的 1/27 |

- 结论：**省钱先省出网的字节**。[§2.14](#s2-14) 里 YouTube 的数字用的是另一组假设（每分钟上传 500 小时），面试里选一组讲到底。

> EN: *"We push about eleven petabytes a day. At four cents a gigabyte that's thirteen million dollars a month, versus well under a million each for storage and transcoding. So the metric I optimize is bytes delivered."*

**数据模型**

| 表 / 路径 | 主键 | 内容 |
|---|---|---|
| `videos` | `video_id` | 标题、作者、时长、`status`（UPLOADING / PROCESSING / READY / FAILED）、**`manifest_version`** |
| `transcode_tasks` | `(video_id, version, quality, segment_no)` | `status`、`attempt`；主键保证同一个任务只有一行 |
| 对象存储：原始文件 | `raw/{video_id}` | 处理完转冷存储，将来换新编码还要用 |
| 对象存储：切片 | `seg/{video_id}/{version}/{quality}/{segment_no}` | 路径固定，重跑只会覆盖自己 |
| `view_counts` | `(video_id, minute)` | 每分钟一行汇总 |

#### 主流程：直传 → 并行转码 → manifest → CDN 播放 <a id="s3-16-flow"></a> [↑ 目录](#toc)

![YouTube：分片直传、按切片并行转码、manifest、CDN 与 origin shield|900](img/44-youtube-upload-playback.svg)

**上传和处理**

1–3. App 经负载均衡（load balancer）和 API 网关（API gateway）调 **Upload service**：在 Metadata DB 建一行 `UPLOADING`，返回每一片的 presigned URL（带签名、会过期、只能写一个指定位置的地址）。
4. App 把文件切成 5–25 MB 一片，**并行直传对象存储**，每片带校验和（checksum）。10 GB 传到 8 GB 断网，只重传剩下的 2 GB。
5. 传完后对象存储发事件，拆成任务进队列。10 分钟的视频按 2 秒切成 300 片，× 4 种清晰度 = **1,200 个独立任务**。
6. **Transcode workers** 并行跑，哪个失败只重跑哪个。每个切片都从 keyframe（一张完整的画面）开始，所以播放器可以从任何一片开始播，也可以在任何一片换清晰度。
7. 切片写进 Segment store。1,200 个都完成后写 manifest（列出每种清晰度有哪些切片的清单，HLS 是 `.m3u8`，DASH 是 `.mpd`），再把 `videos.status` 改成 `READY`。

**播放**

A. App 问 **Playback service** 要标题和 manifest URL，绝大多数直接命中缓存。
B. 播放器从最近的 **CDN edge** 读 manifest，再一片一片拿。每片按当时的网速选清晰度，这叫自适应码率（adaptive bitrate）。播放器提前存 10–30 秒，掉到 10 秒左右就降一档。边缘没有才经 origin shield 回源。

> EN: *"The client uploads parts straight to object storage with signed URLs. A completion event fans out one transcode task per segment per quality, so a ten-minute video becomes twelve hundred small retryable jobs. When they're all done I write the manifest and flip the video to ready. Playback reads the manifest and pulls segments from the nearest edge, picking a quality for each one."*

#### 深挖 <a id="s3-16-deep"></a> [↑ 目录](#toc)

- **① 为什么不经过自己的服务器上传**
  - 2 GB 文件在 10 Mbps 上行要传约 27 分钟，这段时间一直占着一个连接，服务器重启就断。
  - 直传后我们的服务器只签 URL。代价：上传前看不到内容，所以大小和类型写进签名里限制，病毒扫描和审核放在传完之后、READY 之前。
- **② 爆款视频：一百万人同时点开，边缘还没有副本**
  - **请求合并（request coalescing）**：同一个边缘上对同一片的请求只放一个去回源，其他人等它回来。
  - **origin shield**：所有边缘和对象存储之间再加一层缓存，每个区域只回源一次。
  - 代价：shield 多一跳，并且成了关键节点，要多副本；它挂了要能绕过去直接回源，同时限制并发。
  - *"Coalescing turns a million misses at one edge into one, and the shield turns hundreds of edges into one fetch per region."*
- **③ 播放计数：一个视频每秒 1 万次播放**
  - 每次播放都更新同一行，那一行会变成热点。改成事件进 Kafka，流处理按分钟汇总：60 万次播放变成 **1 次写**。
  - 汇总结果按 `(video_id, minute)` 覆盖写，任务重跑不会多算。刷量过滤放在汇总之前，按 `viewId` 去重。
  - 代价：数字晚一两分钟。更细的计数讨论见 [#43 Like System](#sd-43)。
- **④ 省钱：换更省字节的编码**
  - AV1 的文件大约是 H.264 的一半。视频算的是全部换掉每月省约 $6.75M；**实际要看多少设备能播 AV1**，不能播的还要保留 H.264（补充）。
  - AV1 转码更贵，但只花一次；所以先给播放量高的视频做，长尾视频不做。
  - 量再大就自建 CDN：YouTube 是 Google Global Cache，Netflix 是 Open Connect，把服务器放进运营商机房。
  - *"AV1 costs more compute once and saves bytes on every view, so I'd re-encode only the videos that earn it."*

**接下来十分钟会怎样（故障题）**（补充；答法见 [Staff level 要求](staff%20level%20system%20design要求.md)）

| 出了什么事 | 先止血 | 牺牲什么 | 看什么指标 |
|---|---|---|---|
| 转码积压 | 先只跑 360p，做完就 READY；高清排后面 | 新视频头几十分钟只有低清 | 最老任务等了多久；上传到 READY 的 p99 |
| 新版编码器写出花屏的切片 | 停掉新版本，`manifest_version` 指回旧版本，清 CDN 上的 manifest | 受影响的视频暂时用旧编码 | 各编码版本的播放错误率 |
| 一家 CDN 在某个地区变慢（返回 200，但很慢） | 按播放器上报的卡顿率把那个地区切到另一家 | 新 CDN 是冷的，回源会涨，所以分批切 | 按地区 + CDN 看卡顿率和首帧延迟 |

- **回滚为什么容易**：切片路径带版本，新旧两份都在，READY 之后要改的只有一个指针。如果当初原地覆盖，就只能全部重新转码。
- **灰度（canary）**：新编码器先只处理 1% 的新视频，对比播放错误率和画质分数，再放量。

> EN: *"The CDN keeps returning 200s, so health checks stay green. I'd catch it from player-side rebuffering by region and CDN, and shift traffic in steps, because the second CDN starts cold."*

**不做什么（v1）**：搜索、推荐、直播、自建 CDN、全量 AV1。

**追问 & 英文回答**
- *"Why not upload through your own servers?"* → *"A two-gigabyte upload would hold a connection for about half an hour. Signed URLs let storage absorb that, and our servers only hand out permissions."*
- *"How does the player pick a quality?"* → *"Per segment, from measured bandwidth and how many seconds are buffered. If the buffer drops to about ten seconds, it steps down."*
- *"What happens when a video goes viral?"* → *"Edges coalesce identical misses and go through an origin shield, so storage sees about one fetch per region."*
- *"Where does most of the money go?"* → *"CDN egress, by more than ten to one. So I'd work on hit ratio and codecs before touching storage."*
- *"A worker crashes halfway through a segment?"* → *"The task reappears after its visibility timeout. The output path is fixed, so the rerun overwrites the same object."*
- *"A creator makes a video private?"* → *"New playback requests are refused at once. URLs already issued expire within minutes, and I purge the manifest from the CDN."*

---

### 3.17 ★ Booking.com：按城市和日期找有空房的酒店 <a id="s3-17"></a> [↑ 目录](#toc)

> **60 分钟讲法（60-minute talk track）**：面试时只主动讲这张表；下面的内容是被追问时的备用材料。时间按 [§1.3](#s1-3)。
>
> | 时间 | 讲什么 | Say it |
> |---|---|---|
> | 0–7′ 需求 | 城市或地图范围 + 日期 + 人数 → 每晚都有房的酒店，排好序，< 500 ms；下单要准 | *"Search can be a few seconds stale. Booking cannot."* |
> | 7–12′ 估算 | 500 万家酒店，峰值 20 万次搜索/秒；逐晚查库存至少 1.2 亿行/秒 → 不能打数据库 | *"Two hundred candidates times three nights times two hundred thousand searches is a hundred and twenty million row reads a second."* |
> | 12–30′ 主流程 | Elasticsearch 找 100–200 家候选 → 逐晚检查库存 → 排序出第一页；下单时在数据库里条件更新 | *"Stage one narrows five million hotels to two hundred. Stage two checks every night."* |
> | 30–40′ 深挖 ① 第二步怎么扛住 | 决定：每晚的余房数和价格全部放内存，由库存变更流更新。放弃：每次搜索都查库存库。代价：晚几秒 | *"Nine gigabytes holds every room count for a year, so each node keeps a full copy in memory."* |
> | 40–50′ 深挖 ② 缓存和下单 | 决定：候选酒店缓存 5 分钟，整页结果只缓存 30–60 秒；下单重新检查。放弃：长时间缓存整页结果 | *"I cache what rarely changes, the candidates, and re-check what does, the rooms."* |
> | 50–57′ 失败 + 不做什么 | 变更流落后就在页面上提示并缩短缓存；不做：个性化排序、动态定价。指标：搜索 p99、“点进去没房”的比例 | *"The metric users feel is how often a result turns out to be sold out."* |
> | 57–60′ 总结 | 搜索是预览，下单才是承诺 | *"Search is a preview, not a promise."* |

> **题目（EN）**: *"Design hotel search for Booking.com: given a place, check-in and check-out dates and a number of guests, return hotels that have a room for every night, ranked, in under half a second."*
>
> ```text
> GET  /hotels/search?cityId=sf&checkIn=2027-06-10&checkOut=2027-06-13&guests=2&rooms=1&cursor=
>                      -> {"hotels":[{"hotelId":"h7","roomTypeId":"r2","totalPrice":612.00}, ...],"cursor":"..."}
> POST /bookings       {"hotelId":"h7","roomTypeId":"r2","checkIn":"2027-06-10","checkOut":"2027-06-13",
>                       "expectedPrice":612.00}          Idempotency-Key: k-31
>                      -> 201 {"bookingId":"b88","status":"HELD","holdExpiresAt":"..."}
>                      -> 409 {"reason":"SOLD_OUT"}  or  409 {"reason":"PRICE_CHANGED","newPrice":640.00}
> ```
>
> 来源：小红书「System Design拆解 - Booking.com如何找房」（Harold Z.，2026-12-20，视频，https://xhslink.com/o/7uQJEKhQmoo ）。两阶段查询、500 万家、20 万次/秒、< 500 ms 和“preview, not a promise”来自视频；视频结尾留了“热门城市能不能缓存”没有回答。内存库存、缓存答案、下单、故障和其余数字是补全的。

**先问清的需求（scoping）**

| 问什么 | 为什么影响设计 | 默认假设 |
|---|---|---|
| 搜索结果能旧多久 | 决定能不能用索引和内存副本 | 几秒可以；下单必须准 |
| 6/10 入住、6/13 退房算几晚 | 最容易错的边界 | 3 晚：10、11、12，不含退房日 |
| 三晚能不能换房型 | 决定检查的单位 | 不能，同一个房型三晚都要有 |
| 一次订几间 | 决定存“有没有”还是“有几间” | 1–8 间，所以存数量 |
| 能提前多久订 | 决定库存有多大 | 365 天 |

**估算（back-of-the-envelope）**（酒店数和 QPS 来自视频，其余是假设）
- 库存行数：500 万家 × 5 种房型 × 365 晚 ≈ **91 亿行**。
- 第二步的读取量：20 万次/秒 × 200 家 × 3 晚 = **1.2 亿行/秒**，这还只算每家 1 种房型；5 种房型是 6 亿行/秒。**这是视频没讲的漏洞**：分成两步以后，第二步直接查库存表仍然扛不住。
- 放内存有多大：余房数每晚 1 字节 → 91 亿 × 1 B ≈ **9 GB**；价格每晚 4 字节 → 约 **36 GB**。一台 128 GB 内存的机器放得下完整的一份。
- Elasticsearch：500 万个文档 × 约 2 KB ≈ 10 GB，数据很小，难点是 QPS，靠多副本。

> EN: *"The data is small; the read rate is the problem. Every room count for the next year is about nine gigabytes, so I'd rather replicate it in memory than shard a database for six hundred million reads a second."*

**数据模型**

| 存在哪里 | 主键 | 内容 |
|---|---|---|
| Elasticsearch `hotels` | `hotel_id` | 坐标（`geo_point`）、城市、评分、设施、每种房型住几人。**不放每晚库存** |
| SQL `room_inventory` | `(hotel_id, room_type_id, night)`，按 `hotel_id` 分片 | `available`、`price`、`version` |
| SQL `bookings` | `booking_id` | 状态（HELD / CONFIRMED / CANCELLED / EXPIRED）、`hold_expires_at`、`idempotency_key` 唯一 |
| Availability service 的内存 | `(hotel_id, room_type_id)` → 365 格数组 | 每晚的余房数和价格 |

为什么库存不放进 Elasticsearch：每订一间房就要更新文档，Elasticsearch 的更新是重写整个文档，再等刷新（默认约 1 秒）才搜得到；91 亿个“晚”也会把索引撑大几个数量级。

#### 主流程：找候选 → 逐晚检查 → 排序；下单再查一次 <a id="s3-17-flow"></a> [↑ 目录](#toc)

![Booking 找房：Elasticsearch 找候选，内存里逐晚检查，只有下单才改库存|900](img/45-hotel-search-two-stage.svg)

1–2. 请求经负载均衡（load balancer）和 API 网关（API gateway）到 **Search service**。
3. 问 **Elasticsearch**：城市或地图范围 + 评分 + 设施 + 能住 2 人 → 按基础分返回 **100–200 家候选**。
4. 把候选 ID 一次发给 **Availability service**：每家至少有一种房型在 10、11、12 三晚都有房，才留下，同时返回总价。然后 Search service 按评分、价格、位置排序，返回第一页 25 家。

- **候选不够一页怎么办**：旺季 200 家可能只剩 8 家有房。用游标（`search_after`）再取下一批 200 家，最多 3 轮；还不够就如实返回已有的，并建议换日期或扩大范围。

下单走另一条路：

A. **Booking service** 拿到酒店、房型、日期和用户看到的价格。
B. 在 **Inventory DB** 的一个事务里重新检查并扣库存：
   ```sql
   UPDATE room_inventory
   SET available = available - 1, version = version + 1
   WHERE hotel_id = 'h7' AND room_type_id = 'r2'
     AND night IN ('2027-06-10', '2027-06-11', '2027-06-12')
     AND available >= 1;
   -- must affect exactly 3 rows, otherwise ROLLBACK and return SOLD_OUT
   ```
   同一个事务里核对价格、插入一行 `HELD` 的订单，留房 10 分钟等付款，过期释放（和 [#15](#sd-15) 一样）。
C–D. 库存变化经 CDC（从数据库日志读出每次修改）进 **Kafka**，每个 Availability 节点都消费，更新自己内存里的那几格。

> EN: *"Elasticsearch gives me one or two hundred candidates from static attributes. The availability service checks each night in memory and drops anything with a sold-out night. Booking then re-checks against the database with a conditional update that must touch exactly three rows."*

**时间预算（500 ms，补充）**：网关 20 + Elasticsearch 150 + 内存检查 20 + 排序和取图片文字 60 = 250 ms，剩下的留给取第二批候选和尾延迟（tail latency）。

#### 深挖 <a id="s3-17-deep"></a> [↑ 目录](#toc)

- **① 第二步怎么扛住 6 亿次检查**
  - 每个节点内存里有完整的一份，检查 200 家 × 5 种房型 × 3 晚 = 3,000 次数组读取，不到 1 毫秒。加节点就能线性扩容，不用跨分片合并。
  - 新节点启动：先加载快照，再从快照对应的 Kafka offset 往后追，追上了才接流量。
  - 放弃的方案：Redis 按酒店分片。一次搜索的 200 家散在很多分片上，要并行发很多请求，最慢的那个决定延迟。
  - 代价：每个节点都要消费全部库存变更；数据比数据库晚几秒。
- **② 热门城市的搜索结果能不能缓存，缓存多久**（视频留的问题）
  - **候选酒店可以缓存 5 分钟**：key = 城市 + 筛选条件 + 人数，**不含日期**，所以命中率高；酒店的位置和设施几乎不变。
  - **整页结果只缓存 30–60 秒**：key 里要加日期，组合多，命中率低，而且房间会卖掉。只对最热的城市 + 周末这类组合有用。
  - 不管缓存什么，下单都重新检查。快满的酒店可以跳过缓存。
  - *"Yes, but I cache the two stages differently: candidates for about five minutes, since hotels don't move, and full result pages for under a minute. Booking always re-checks, so a stale cache costs a disappointed click, never a double booking."*
- **③ 两个人抢最后一间房**
  - 条件更新只让一个人成功，另一个影响的行数不是 3，回滚，返回 `SOLD_OUT`。
  - 住 10–12 和住 11–13 的两个人会锁到重叠的行，所以**先按日期顺序锁行**（`SELECT ... ORDER BY night FOR UPDATE`）再更新，避免死锁（deadlock）。
- **④ 价格变了**
  - 下单带上 `expectedPrice`。数据库里的价格不一样，就返回 `PRICE_CHANGED` 和新价格，让用户确认，不能悄悄按新价扣款。

**接下来十分钟会怎样（故障题）**（补充；答法见 [Staff level 要求](staff%20level%20system%20design要求.md)）

| 出了什么事 | 先止血 | 牺牲什么 | 看什么指标 |
|---|---|---|---|
| Elasticsearch 变慢 | 缓存的候选延长到 1 小时；没缓存的城市只按城市 + 评分查，关掉复杂筛选 | 筛选功能变少 | Elasticsearch p99、缓存命中率 |
| 库存变更流落后 5 分钟 | 继续搜索；最后一两间的酒店标“确认时可能已订完”；下单照样准 | 更多人点进去发现没房 | 每个节点落后多少秒、下单 `SOLD_OUT` 的比例 |
| 新版索引把城市归类错了 | alias（指向当前索引的别名）切回旧索引 | 旧索引少了最近几小时的新酒店，重放变更补上 | 各城市的“零结果”比例 |
| 一个节点内存数据错了（返回 200，但结果不对） | 摘掉它，从快照重建 | 其他节点负载上升 | 抽样和数据库对账的不一致率 |

> EN: *"If the inventory stream lags five minutes, search still works and booking is still correct. What degrades is the click-to-sold-out rate, so that's the alert, along with stream lag per node."*

**不做什么（v1）**：个性化排序、动态定价、跨酒店拼房。

**追问 & 英文回答**
- *"Why not do it all in one database query?"* → *"One search would touch thousands of hotels and tens of thousands of inventory rows. At two hundred thousand searches a second no database survives that."*
- *"Why not put availability in Elasticsearch?"* → *"Room counts change on every booking, and each change rewrites a document. I keep slow-changing attributes in the index and fast-changing counts in memory."*
- *"What if only a few of the two hundred candidates have rooms?"* → *"I fetch the next batch with a cursor, up to three rounds, inside the latency budget. After that I return what I have and suggest other dates."*
- *"How stale can the results be?"* → *"A few seconds normally. The booking transaction is the only source of truth, so staleness can waste a click but can't oversell."*
- *"What changes at ten times the traffic?"* → *"Availability nodes and Elasticsearch replicas scale out. The booking database doesn't care, because bookings are a tiny fraction of searches."*

---

## 4. 把我做过的系统当设计题来讲 <a id="s4"></a> [↑ 目录](#toc)

区分“讲一个自己设计的项目”和“从零 Design X”：前者讲你当时的约束、你的决定、否决过的方案和代价；后者按本书通用框架推导，不把熟悉的既有平台机制都算作自己的设计。

- 15 分钟结构：业务问题与约束（2′）→ 架构与数据流（4′）→ 你的关键决定与否决的方案（4′）→ 失败模式与恢复（3′）→ 如果重做（2′）。
- 每个决定按“约束（constraint）→ 选择 → 替代方案 → 代价”准备一句英文。
- 被追问数字时只说经过核实、可公开的口径；分清已有平台、你的改动与今天会加的加固。
- 项目版（真实例子、取舍与数字）只存在本地：project_deep_dive 第 31 篇。

**定级追问会怎么挖：三层连环问**（小红书「只画架构不扛风险，4年SDE平跳却降级」（ABX，2026-12-17，8 页图文，和 [§1.8 套路 5](#s1-8) 同一作者））

作者的例子：后端工程师把老的单体计费模块拆成事件驱动微服务，尾延迟降了，按期上线。组件图和指标讲得再顺，也分不清是团队做的还是你做的——定级会只认**你自己能证明、经得起连环追问的决策链**；证据一模糊就往下压一级（定高了纠正成本大，定低了进组再升就行）。

| 层 | 面试官问什么 | 降级信号 | 要准备的答案 |
|---|---|---|---|
| 1. 边界 | 为什么非拆不可，而不是在单体的热点路径和索引上修？下游财务反对异步事件带来的口径延迟，这个妥协是你谈下来的，还是 Tech Lead 定好交给你落地的？ | “大方向是 TL 和财务对齐的，我负责拆服务、写消费逻辑、推灰度” | 你否决了哪个更“优雅”的方案、为什么；推相邻团队改接口卡在谁的利益上、你拿什么交换 |
| 2. 硬约束 | 双写切换期间，写入吞吐、账务强一致、财务日终对账窗口三者撞车，你放弃了哪个？两边账如果**静默漂移**，怎么确定性地校验？能容忍的最大误差窗口怎么算出来的？ | 背“加重试、建死信队列、配告警” | 放弃了哪一边、留下的脏数据靠什么确定性机制兜住（如按批次全量比对、对账抽样口径），误差窗口的算法 |
| 3. 风险 | 为了赶进度留过没修的边角隐患吗？止损回滚的阈值指标是谁定的？凌晨三点告警，防资损的护栏是你设的，还是默认资深同事来救火？ | “出事时资深同事会接手” | 哪块残留风险是**你批准扛下来的**，靠哪条可观测护栏（对账抽样、自动熔断阈值）锁住爆炸半径 |

**准备时自问两件事**
1. 把 manager 替你砍掉的模糊需求、资深同事谈妥的跨组妥协、替你扛下的上线风险全部剥掉，剩下的决策里有哪一条换成“初级工程师 + AI”来做就会翻车？没有的话，这个项目撑不起高一级。
2. 挑那个“为了赶进度先放行”的隐患，能不能连追两层都不用教科书套话，讲清风险底线是怎么算出来的。

**两个坑**：照着公开的 leveling rubric 把项目改写成“架构权衡”“跨组推进”关键词；让 AI 按 senior 标准润色成“主导架构演进”——这些词在 deep dive 里撑不过十分钟，讲的故事和真实决策权对不上，面试官还会怀疑你没看透项目难在哪。

> EN: *"The part I owned was the cutover trade-off: we accepted a reporting delay for finance in exchange for consistent ledger writes, and I set the reconciliation check and the rollback threshold myself — here's how I sized the error window."*

## 5. 资源 <a id="s5"></a> [↑ 目录](#toc)

只列公认、真实存在的资源（不附可能失效的具体链接）。

**书**
- *Designing Data-Intensive Applications* — Martin Kleppmann（必读：复制（replication）、分区（partitioning）、事务（transactions）、流处理（stream processing）；若第 2 版已出，优先读新版）
- *System Design Interview – An Insider's Guide*, Vol. 1 & 2 — Alex Xu（Vol. 2 与 Sahn Lam 合著；题型覆盖面广，适合补经典题）
- *Understanding Distributed Systems* — Roberto Vitillo（短小、偏工程实践）
- *Database Internals* — Alex Petrov（存储引擎、共识）
- *Site Reliability Engineering* 与 *The Site Reliability Workbook* — Google（免费在线：sre.google）
- *Building Microservices*（2nd ed.）— Sam Newman

**课程/平台**
- Hello Interview（hellointerview.com）— 有 Staff 级评分维度说明和大量题解，适合练节奏
- ByteByteGo（Alex Xu 团队）
- Grokking the System Design Interview / Grokking the Advanced System Design Interview（DesignGurus）
- Educative *Grokking Modern System Design Interview*（订阅已包含；219 节）——**2026-12-10/11 读完整门课（全部 219 节）并已并入本文**（2026-10-26 先按缺口读过约 22 节）：要点在 §1.9、§2（含新积木 §2.19–2.24 和各节“课程补充”）、§3.1–3.8 的课程补充、§3.9（新题 30–44）、§3.11「因果顺序」；课程估算里的错误汇总在 §2.14「课程纠错」。**不用再看**。课里的 AI mock（Newsfeed、Payment、Uber Eats 等）可当免费 SD mock 用。
- MIT 6.824 / 6.5840 Distributed Systems（课程视频与 Raft lab，打底层基础）
- Educative *Solutions Architect Interview Prep*（订阅已包含；31 节文字课 + 3 个 AI mock）——**2026-10-26 已全部读完**，要点并入 §1.6–1.8、§2.2、§2.5、§2.10、§2.13–2.16，一页版见 [05a](05a-sa-course-cheatsheet.md)，**不用再看原课**。跳过未并入的：各云的子网/VPC 作用域、私有 DNS 细节、跨云服务对照表、托管 vs 自建的 IaaS/PaaS/SaaS 责任划分细节（只留了一句结论）——投 Staff SWE 用不上。唯一值得花时间的是它的 AI mock **“E-Commerce Store System Design”**：在 Phase 2 当一次免费 SD mock 用
- AWS / Azure / Google Cloud 各自的 Well-Architected（Architecture）Framework 官方文档——不用背 pillar，扫一遍各家 reliability 和 security 的检查问题，当“review this design”追问（follow-up question）的素材库

**工程文章（强烈推荐与你领域相关的）**
- AWS Builders' Library：*Timeouts, retries, and backoff with jitter*；*Making retries safe with idempotent APIs*；*Avoiding insurmountable queue backlogs*（直接对应你的退避（backoff）、背压（backpressure）话题）
- Marc Brooker 关于 *Exponential Backoff and Jitter* 的文章（AWS Architecture Blog）
- Stripe Engineering Blog：关于 idempotency keys 与 API 设计的文章
- Uber Engineering：Cadence（后演化为 Temporal）相关文章；Temporal 官方文档
- Airbnb / Shopify / Square 工程博客中关于支付、账本（ledger）、对账（reconciliation）的文章
- Netflix Tech Blog、Meta Engineering、Discord（消息存储演进）——补经典 C 端题直觉
- **5 篇按题目对应的博客**（小红书「系统设计面试必读的5篇博客」（Chen，2026-11-30，视频））：Stripe 幂等键（支付）· Instagram 分片与 ID（分布式 ID）· Discord 消息存储（聊天、热分区）· Figma 多人协作（协同编辑）· Cloudflare 限流（滑动窗口只存上一分钟和本分钟两个计数，估计值 = 上一分钟数 × 剩余比例 + 本分钟数，见 [§3.1](#s3-1)）。读法：每篇读完写三行——**问题、选择、放弃了什么**；面试时在对应题里带一句真实系统。顺序：Stripe、Instagram（短）→ Cloudflare → Discord、Figma（最长）。

**论文（挑读）**
- Amazon Dynamo（2007）、Google Spanner（2012）、Kafka（LinkedIn, 2011）、Google Bigtable（2006）、Raft（Ongaro & Ousterhout, 2014）

---

### 附：练习方法 <a id="h5"></a> [↑ 目录](#toc)

1. **每周 2 题**：1 道经典 + 1 道领域；45 分钟计时，录音回听。
2. **每题产出**：一张图 + 一张 tradeoff 表 + 一张失败场景表 + 3 句 English 总结。
3. **Mock**：领域题找懂支付/合规（compliance）的人；经典题用 Hello Interview / interviewing.io 类平台或同伴 mock。
4. **复盘（retro）问自己**：我有没有说出“这题的难点”？有没有否决（reject）一个方案？有没有讲部分失败（partial failure）和恢复？有没有讲发布（release）与回滚（rollback）？第一张图有没有信任边界（trust boundary）和故障域（failure domain）？收尾有没有说代价、风险和下一步检查？冗余（redundancy）算的是丢一台还是丢一个 AZ？被改需求（requirements）时有没有先说哪条假设（assumption）变了？

---

## 6. 中英术语表（面试用英文说） <a id="s6"></a> [↑ 目录](#toc)

> 正文里每个术语第一次出现都写成「中文（English）」；这里集中列出，第三列是面试时可以直接说的一句英文。按主题分组，面试前扫一遍。

**框架与沟通**

| 中文 | English | 面试里怎么说 |
|---|---|---|
| 需求 / 非功能需求 | functional / non-functional requirements | *"Let me separate what it must do from how well it must do it."* |
| 假设 | assumption | *"I'll state this as an assumption — tell me if it's wrong and I'll show what changes."* |
| 范围 | scope | *"I'll scope this to X and Y and explicitly leave Z out."* |
| 取舍 | trade-off | *"The trade-off is A over B, and we pay for it with C."* |
| 难点 | the hard part / crux | *"The hard part of this problem is actually…"* |
| 被否决的方案 | rejected alternative | *"I considered X and rejected it because…"* |
| 证据 / 验证 | evidence / validation | *"The evidence I'd want is a load test at 3× peak."* |
| 最小改动 | smallest change | *"The smallest change that addresses this risk is…"* |
| 演进 | evolution / v1 → v2 | *"v1 is the simplest thing; this signal would trigger v2."* |
| 决策记录 | decision record | *"I'd capture this in a decision record with the assumptions."* |

**边界与可靠性**

| 中文 | English | 面试里怎么说 |
|---|---|---|
| 信任边界 | trust boundary | *"Before I name any technologies, let me draw where trust changes."* |
| 故障域 | failure domain | *"These two share a failure domain — one config push takes both down."* |
| 爆炸半径 | blast radius | *"Cell isolation keeps the blast radius to one region."* |
| 单点故障 | single point of failure (SPOF) | *"The coordinator is a SPOF unless we replicate it."* |
| 冗余（N+1） | redundancy (N+1) | *"N+1 per instance isn't the same as surviving a zone loss."* |
| 级联故障 | cascading failure | *"Retries turned a slowdown into a cascading failure."* |
| 部分失败 | partial failure | *"The DB write succeeded but the event didn't go out — that's the partial failure to design for."* |
| 超时 | timeout | *"A timeout is an unknown outcome, not a failure."* |
| 同步副本 / 高水位 | ISR (in-sync replicas) / high watermark | *"Only in-sync replicas can become leader, and consumers read below the high watermark."* |
| 不丢数据三段配置 | acks=all / min.insync.replicas / commit after process | *"No loss needs all three hops: producer, broker and consumer."* |
| 协作式重平衡 / 静态成员 | cooperative rebalancing / static membership | *"A rolling deploy shouldn't stop the whole consumer group."* |
| 消费积压 / 毒消息 / 死信主题 | consumer lag / poison message / dead-letter topic | *"One partition lagging is a hot key or a poison message, not a capacity problem."* |
| 零拷贝 | zero-copy (sendfile) | *"Zero-copy helps the read path, and TLS turns it off."* |
| 小顶堆 / 本地 top-k 合并 | min-heap / merge local top-k | *"Partitioned by item, merging local top-k lists is exact."* |
| 滚动 / 滑动窗口 / 水位线 | tumbling / sliding window / watermark | *"One-minute buckets; add the newest, subtract the oldest."* |
| 计数草图 / 高频项 | Count-Min Sketch / heavy hitters (Space-Saving) | *"Count-Min only over-counts, by at most epsilon times N."* |
| 两阶段聚合 | two-phase aggregation (key salting) | *"Salt the hot key, then re-aggregate by itemId."* |
| Lambda / Kappa 架构 | Lambda / Kappa architecture | *"I'd recompute Kappa-style: replay Kafka into a new key and swap."* |
| 重试 / 重试风暴 | retry / retry storm | *"Unbounded retries create a retry storm."* |
| 损失边界 / 快速失败 | loss boundary / fail fast | *"Before adding anything, let me say what loss I'm willing to accept."* |
| 错误预算 / 重试预算 | error budget / retry budget | *"If failures stay inside the error budget, I don't add a queue; if they don't, I add a retry budget first."* |
| 运维负担 | operational burden | *"That queue buys half a percent and costs us a second state machine on call."* |
| 读己之写 | read-your-writes | *"Going async here would break read-your-writes for the user who just paid."* |
| 指数退避 + 抖动 | exponential backoff with jitter | *"Jitter keeps callers from coming back in lockstep."* |
| 熔断器 | circuit breaker | *"One breaker per dependency, so inventory failing doesn't trip payments."* |
| 限流 / 削峰 | rate limiting, throttling / load leveling | *"The queue levels the spike; a token bucket protects the vendor."* |
| 背压 | backpressure | *"A bounded queue makes overload visible instead of growing latency forever."* |
| 降级 | graceful degradation | *"Under load we degrade to browse-only rather than fail everything."* |
| 幂等 / 幂等键 | idempotent / idempotency key | *"Every retry carries the same idempotency key end to end."* |
| 至少一次投递 | at-least-once delivery | *"The queue is at-least-once, so the consumer must be idempotent."* |
| 死信队列 | dead-letter queue (DLQ) | *"Poison messages go to a DLQ; we replay them deliberately, never in bulk."* |
| 对账 | reconciliation | *"Reconciliation against the PSP settlement file is the final safety net."* |
| 补偿 | compensation (saga) | *"Rollback here means compensation, not undo."* |
| 发件箱模式 | transactional outbox | *"Write the row and the outbox entry in one transaction."* |
| 状态机 | state machine | *"COMPLETED isn't PASSED — the state machine keeps them separate."* |

**数据**

| 中文 | English | 面试里怎么说 |
|---|---|---|
| 权威数据源 | system of record / source of truth | *"Checkout reads the system of record, never the cache."* |
| 分片 / 分区键 | sharding / partition key | *"The partition key is the most consequential decision here."* |
| 热点 / 热 key | hot spot / hot key | *"A celebrity post is a hot key — I'd shard the counter."* |
| 读副本 / 复制延迟 | read replica / replication lag | *"Fresh reads go to the primary; replicas serve stale-tolerant reads."* |
| 读己之写 | read-your-writes | *"After checkout I pin the session to the primary for read-your-writes."* |
| 最终一致 / 强一致 | eventual / strong consistency | *"Likes can be eventually consistent; balances can't."* |
| 一致性哈希 | consistent hashing | *"Consistent hashing limits data movement when nodes join."* |
| 缓存击穿 / 雪崩 / 穿透 | cache stampede / avalanche / penetration | *"Single-flight rebuild prevents a cache stampede."* |
| 读写分离 / 读模型 | CQRS / read model | *"CQRS only pays off when reads need a different shape or scale."* |
| 分片计数器 | sharded counter | *"Split the counter, aggregate periodically, accept a slightly stale total."* |
| 乐观锁 / 悲观锁 / 分布式锁 | optimistic / pessimistic / distributed lock | *"I'd use a conditional update — optimistic locking in the DB that owns the seat."* |
| 写扩散 / 读扩散 | fan-out on write / fan-out on read | *"Push for normal authors, pull for celebrities."* |
| 四叉树 / geohash | quadtree / geohash | *"Geohash lets me index location in an ordinary key-value store."* |

**容量与成本**

| 中文 | English | 面试里怎么说 |
|---|---|---|
| 估算 | back-of-the-envelope estimation | *"Quick estimate, only to decide whether one primary is enough."* |
| 峰值 / 峰均比 | peak / peak-to-average ratio | *"I'll assume 80% of traffic lands in 20% of the day."* |
| 定容 | capacity planning / sizing | *"I size from tested per-instance capacity, not a vendor benchmark."* |
| 利用率目标 / 余量 | target utilization / headroom | *"70% target utilization plus 20% surge headroom."* |
| 自动扩容 / 扩容 | autoscaling / scale-out | *"Autoscaling can stall on quotas even when the code is healthy."* |
| 预热 | pre-warming | *"Startup takes minutes, so we pre-warm before the sale."* |
| 配额 | (service) quota | *"I'd validate the regional compute, load-balancer and IP quotas first."* |
| 带宽（入 / 出） | ingress / egress bandwidth | *"Egress dominates, which is why the CDN hit ratio is the key metric."* |
| 单位经济 | unit economics / cost per order | *"I'd give a low and high cost-per-order range, not a single number."* |

**安全与恢复**

| 中文 | English | 面试里怎么说 |
|---|---|---|
| 身份优先授权 | identity-first authorization | *"Reachability is not authorization."* |
| 最小权限 | least privilege | *"The API workload can submit orders, not delete them."* |
| 工作负载身份 / 短期凭证 | workload identity / short-lived credentials | *"No static keys in env vars — workload identity for first-party calls."* |
| 恢复时间 / 恢复点目标 | RTO / RPO | *"I pick the DR tier from RTO and RPO, not the other way round."* |
| 备份恢复 / 冷备 / 温备 / 双活 | backup & restore / pilot light / warm standby / active-active | *"Warm standby fits a tight checkout RTO."* |
| 回切 | failback | *"We rehearse failback too — it's another reconciliation boundary."* |
| 数据驻留 | data residency | *"Residency becomes a routing decision made before upload."* |

**发布、迁移与事故**

| 中文 | English | 面试里怎么说 |
|---|---|---|
| 灰度 / 金丝雀 | gradual rollout / canary | *"Expand a stable cohort in stages, using explicit go/no-go criteria."* |
| 回滚 / 回滚触发 | rollback / rollback triggers | *"Rollback triggers are written before the window opens."* |
| 切换 / 切换标准 | cutover / cutover criteria | *"We cut over only after reconciliation passes."* |
| 反向同步 | reverse replication | *"Until the rollback window closes, we replicate new → old."* |
| 止血 | mitigation | *"Mitigate first — flip the flag — then find the root cause."* |
| 根因 | root cause / contributing factors | *"Mitigation working doesn't prove the root cause."* |
| 定级 / 事故指挥 | severity / incident commander | *"The IC owns severity and comms; the owner owns the fix."* |
| 故障注入 / 演练 | fault injection / game day / drill | *"A controlled zone failure is the evidence."* |
| 控制面 / 数据面 | control plane / data plane | *"Running workloads must survive a control-plane outage."* |
| 隐藏依赖 | hidden dependency | *"What do our monitoring and rollback path depend on?"* |
| 冷启动 | cold start | *"Bring capacity back gradually or the backlog knocks it over again."* |
| 可观测性 | observability (metrics / logs / traces) | *"Metrics say something broke; traces say where."* |

**经典题专用**

| 中文 | English | 面试里怎么说 |
|---|---|---|
| 长连接 / 连接注册表 | WebSocket / connection registry | *"A registry maps each user to the gateway holding their socket."* |
| 送达 / 已读回执 | delivery / read receipts | *"Sent, delivered, read — three distinct acks."* |
| 等候室 | virtual waiting room | *"The waiting room bounds contention before seat selection."* |
| 占座（带过期） | seat hold with TTL | *"AVAILABLE → HELD with a TTL → BOOKED on payment."* |
| 转码 / 自适应码率 | transcoding / adaptive bitrate (ABR) | *"The player picks each segment's quality from measured bandwidth."* |
| 操作变换 / 无冲突复制数据类型 | operational transformation (OT) / CRDT | *"Locks are wrong here; OT or CRDTs let edits converge."* |
| 墓碑 | tombstone | *"CRDT tombstones grow and need compaction."* |
| 队头阻塞 / 饥饿 / 老化 | head-of-line blocking / starvation / aging | *"Aging promotes a delayable task before it starves."* |
| 执行上限 / 检查点 | execution cap / checkpointing | *"Long jobs checkpoint so preemption doesn't lose work."* |
| 分布式唯一 ID 生成器 | distributed unique ID generator | *"After sharding, auto-increment collides across shards, so IDs come from a dedicated generator."* |
| 雪花算法 / 机器号 / 序号 | Snowflake / worker ID / sequence | *"Timestamp, worker ID and a per-millisecond sequence packed into 64 bits — no network call."* |
| 时钟回拨 | clock moving backwards | *"Wait out a few milliseconds; beyond that, refuse to issue IDs and take the node out."* |
| 号段模式 / 双缓冲 / 步长 | segment allocation / double buffer / step | *"Lease a range with one atomic UPDATE, preload the next at ten percent used."* |
| 按时间排序的 UUID | UUIDv7 / ULID | *"If I want UUIDs, UUIDv7 keeps inserts append-only."* |
| 保格式加密 / Feistel 网络 | format-preserving encryption (FPE) / Feistel network | *"Customer-facing order numbers go through a keyed permutation, not multiply-and-add."* |
