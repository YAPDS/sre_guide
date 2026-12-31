{
  "title": "第 12 章 非抽象大规模系统设计入门",
  "heading": "第 12 章 非抽象大规模系统设计入门",
  "weight": 21,
  "translationKey": "sre-workbook/12-introducing-non-abstract-large-system-design",
  "source": "https://learning.oreilly.com/library/view/the-site-reliability/9781492029496/ch12.html",
  "previous": "11-managing-load",
  "following": "13-data-processing-pipelines"
}

> **机器翻译**：本页为机器翻译初稿，部分内容已校订。

<!-- English original
# Chapter 12. Introducing Non-Abstract Large System Design
-->

<!-- English original
<a id="ref-introducing_non_abstract_large_system_des"></a>
-->

<a id="ref-introducing_non_abstract_large_system_des"></a>

<!-- English original
<em>By Salim Virji, James Youngman, Henry Robertson,<br> Stephen Thorne, Dave Rensin, and Zoltan Egyed<br> with Richard Bondi</em>
-->

<em>作者：Salim Virji, James Youngman, Henry Robertson,<br> Stephen Thorne, Dave Rensin, and Zoltan Egyed<br> 协作：Richard Bondi</em>

<!-- English original
With responsibilities that span production operations and product engineering, SRE is in a unique position to align business case requirements and operational costs. Product engineering teams may not be aware of the maintenance cost of systems they design, especially if that product team is building a single component that factors into a greater production ecosystem.<a id="ref-idm140087954993264"></a><a id="ref-ix_NALSD"></a>
-->

SRE 的职责横跨生产运维和产品工程，因此很适合协调业务需求与运维成本。产品工程团队未必了解自己设计的系统要花多少成本维护，尤其是当他们只负责整个生产环境中的一个组件时。<a id="ref-idm140087954993264"></a><a id="ref-ix_NALSD"></a>

<!-- English original
Based on Google’s experience developing systems, we consider reliability to be the most critical feature of any production system. We find that deferring reliability issues during design is akin to accepting fewer features at higher costs. By following an iterative style of system design and implementation, we arrive at robust and scalable designs with low operational costs. We call this style <em>Non-Abstract Large System Design (NALSD)</em>.
-->

基于 Google 开发系统的经验，我们认为可靠性是任何生产系统中最关键的功能。我们发现在设计过程中延续可靠性问题类似于以更高的成本接受更少的功能。通过遵循系统设计和实现的迭代风格，我们得出了低运营成本的稳健且可扩展的设计。我们称这种风格 <em>非抽象大规模系统设计（NALSD）</em>。

<!-- English original
<a id="ref-what_is_nalsdquestion_mark"></a>
-->

<a id="ref-what_is_nalsdquestion_mark"></a>

<!-- English original
<a id="sec-1"></a>
-->

<a id="sec-1"></a>

<!-- English original
## What Is NALSD?
-->

## 什么是 NALSD？

<!-- English original
This chapter presents a NALSD approach: we begin with the problem statement, gather requirements, and iterate through designs that become increasingly sophisticated until we reach a viable solution.<a id="ref-idm140087954987664"></a> Ultimately, we arrive at a system that defends against many failure modes and satisfies both the initial requirements and additional details that emerged as we iterated.
-->

本章介绍了一种 NALSD 方法：我们从问题陈述开始，收集需求，并通过变得越来越复杂的设计进行迭代，直到我们达到可行的解决方案。<a id="ref-idm140087954987664"></a> 最终，我们得出了一个系统，该系统可以抵御许多故障模式，并满足我们迭代时出现的初始要求和其他细节。

<!-- English original
NALSD describes a skill critical to SRE: the ability to assess, design, and evaluate large systems. Practically, NALSD combines elements of capacity planning, component isolation, and graceful system degradation that are crucial to highly available production systems. Google SREs are expected to be able to start resource planning with a basic whiteboard diagram of a system, think through the various scaling and failure domains, and focus their design into a concrete proposal for resources. Because these systems change over time, it’s vitally important that an SRE is able to analyze and evaluate the key aspects of the system design.
-->

NALSD 描述了对 SRE 至关重要的技能：评估、设计和评估大型系统的能力。实际上，NALSD 结合了对高可用性生产系统至关重要的容量规划、组件隔离和优雅系统退化的要素。Google SRE 预计能够使用系统的基本白板图开始资源规划，思考各种扩展和故障域，并将其设计集中在资源的具体建议中。由于这些系统会随着时间的推移而变化，因此 SRE 能够分析和评估系统设计的关键方面至关重要。

<!-- English original
<a id="ref-why_quotation_marknon_abstractquotation_m"></a>
-->

<a id="ref-why_quotation_marknon_abstractquotation_m"></a>

<!-- English original
<a id="sec-2"></a>
-->

<a id="sec-2"></a>

<!-- English original
## Why “Non-Abstract”?
-->

## 为什么强调“非抽象”？

<!-- English original
All systems will eventually have to run on real computers in real datacenters using real networks. <a id="ref-idm140087954974288"></a>Google has learned (the hard way) that the people designing distributed systems need to develop and continuously exercise the muscle of turning a whiteboard design into concrete estimates of resources at multiple steps in the process. Without this rigor, it’s too tempting to create systems that don’t quite translate in the real world.
-->

所有系统最终都必须使用真实网络在真实数据中心的真实计算机上运行。<a id="ref-idm140087954974288"></a>Google （艰难的方式）了解到，设计分布式系统的人需要开发和持续锻炼将白板设计转化为具体资源估计过程中的资源的肌肉。没有这种严谨性，创造在现实世界中无法完全翻译的系统太诱人了。

<!-- English original
This extra bit of work up front typically leads to fewer last-minute system design changes to account for some unforeseen physical constraint.
-->

预先进行的额外工作通常会导致较少的最后一分钟系统设计更改，以解决一些不可预见的物理限制。

<!-- English original
Please note that while we drive these exercises to discrete results (e.g., number of machines), examples of sound reasoning and assumption making are more important than any final values. Early assumptions heavily influence calculation results, and making perfect assumptions isn’t a requirement for NALSD. The value of this exercise is in combining many imperfect-but-<em>reasonable</em> results into a better understanding of the design.
-->

请注意，虽然我们将这些练习推向离散的结果（例如，机器数量），但合理的推理和假设的示例比任何最终值都更重要。早期的假设会严重影响计算结果，而做出完美的假设并不是 NALSD 的要求。这个练习的价值在于结合了许多不完美但<em>合理的</em>，从而更好地理解了设计。

<!-- English original
<a id="ref-adwords_example"></a>
-->

<a id="ref-adwords_example"></a>

<!-- English original
<a id="sec-3"></a>
-->

<a id="sec-3"></a>

<!-- English original
## AdWords Example
-->

## AdWords 示例

<!-- English original
The Google AdWords service displays text advertisements <a id="ref-ix_AdWd"></a>on Google Web Search. The <em>click-through rate</em> (CTR) metric tells advertisers how well their ads are <a id="ref-ix_NALSDex"></a>performing. CTR is the ratio of times the ad is clicked versus the number of times the ad is shown.<a id="ref-idm140087954963792"></a><a id="ref-idm140087954964464"></a>
-->

Google AdWords 服务在 Google Web 搜索中显示文字广告 <a id="ref-ix_AdWd"></a>。<em>点击率</em>（CTR）指标告诉广告商他们的广告<a id="ref-ix_NALSDex"></a>的效果如何。CTR 是广告点击次数与广告展示次数的比率。<a id="ref-idm140087954963792"></a><a id="ref-idm140087954964464"></a>

<!-- English original
This AdWords example aims to design a system capable of measuring and reporting an accurate CTR<a id="ref-idm140087954960992"></a> for every AdWords ad. The data we need to calculate CTR is recorded in logs of the search and ad serving systems. These logs record the ads that are shown for each search query and the ads that are clicked, respectively.
-->

此 AdWords 示例旨在为每个 AdWords 广告设计一个能够测量和报告准确 CTR<a id="ref-idm140087954960992"></a> 的系统。我们需要计算 CTR 的数据记录在搜索和广告投放系统的日志中。这些日志分别记录了针对每个搜索查询和点击的广告展示的广告。

<!-- English original
<a id="ref-design_process"></a>
-->

<a id="ref-design_process"></a>

<!-- English original
<a id="sec-4"></a>
-->

<a id="sec-4"></a>

<!-- English original
### Design Process
-->

### 设计过程

<!-- English original
Google uses an iterative approach to design systems that meet our goals. <a id="ref-idm140087954957920"></a><a id="ref-idm140087954959264"></a>Each iteration defines a potential design and<a id="ref-idm140087954954928"></a> examines its strengths and weaknesses. This analysis either feeds into the next iteration or indicates when the design is good enough to recommend.
-->

Google 使用迭代方法来设计满足我们目标的系统。<a id="ref-idm140087954957920"></a><a id="ref-idm140087954959264"></a>每次迭代都定义了一个潜在的设计，<a id="ref-idm140087954954928"></a> 检查了它的优势和劣势。此分析要么进入下一次迭代，要么指示设计何时足以推荐。

<!-- English original
In broad strokes, the NALSD process has two phases, each with two to three questions.
-->

一般来说，NALSD 过程有两个阶段，每个阶段都有两到三个问题。

<!-- English original
In the basic design phase, we try to invent a design that <em>works in principle</em>. We ask two questions:
-->

在基本设计阶段，我们尝试发明<em>原则上有效的设计</em>。我们问两个问题：

<!-- English original
**Is it possible?**
-->

**莫非?**

<!-- English original
Is the design even possible? If we didn’t have to worry about enough RAM, CPU, network bandwidth, and so on, what would we design to satisfy the requirements?
-->

设计甚至可能吗？如果我们不必担心足够的 RAM、CPU、网络带宽等，我们将设计什么来满足这些要求？

<!-- English original
**Can we do better?**
-->

**我们能做得更好吗？**

<!-- English original
For any such design, we ask, “Can we do better?” For example, can we make the system meaningfully faster, smaller, more efficient? If the design solves the problem in [O(<em>N</em>) time](http://bit.ly/2LPpixO), can we solve it more quickly—say, O(ln(<em>N</em>))?
-->

对于任何这样的设计，我们会问：“我们能做得更好吗？” 例如，我们能否让系统有意义地更快、更小、更有效率？如果设计解决了 [o(<em>n</em>) 时间](http://bit.ly/2LPpixO) 中的问题，我们能否更快地解决它——比如 O(ln(<em>n</em>)))？

<!-- English original
In the next phase, we <em>try to scale up</em> our basic design—for example, by dramatically increasing a requirement. We ask three questions:
-->

在下一阶段，我们 <em>尝试扩大</em> 我们的基本设计——例如，通过显着增加需求。我们问三个问题：

<!-- English original
**Is it feasible?**
-->

**可行吗?**

<!-- English original
Is it possible to scale this design, given constraints on money, hardware, and so on? If necessary, what distributed design would satisfy the requirements?
-->

考虑到金钱、硬件等方面的限制，是否可以扩展这种设计？如有必要，什么分布式设计能满足要求？

<!-- English original
**Is it resilient?**
-->

**它有韧性吗？**

<!-- English original
Can the design fail gracefully? What happens when this component fails? How does the system work when an entire datacenter fails?
-->

设计可以优雅地失败吗？当这个组件发生故障时会发生什么？当整个数据中心发生故障时，系统如何工作？

<!-- English original
**Can we do better?**
-->

**我们能做得更好吗？**

<!-- English original
While we generally cover these phases and questions in this approximate order, in practice, we bounce around between the questions and phases. For example, during the basic design phase, we often have growth and scaling in the back of our minds.
-->

虽然我们通常以这个近似顺序涵盖这些阶段和问题，但在实践中，我们在问题和阶段之间徘徊。例如，在基本设计阶段，我们经常在脑海中成长和缩放。

<!-- English original
Then we iterate. One design may successfully pass most of the phases, only to flounder later. When that happens, we start again, modifying or replacing components. The final design is the end of a story of twists and turns.
-->

然后我们迭代。一种设计可能会成功通过大部分阶段，但后来才会陷入困境。发生这种情况时，我们重新开始，修改或替换组件。最终的设计是曲折故事的结尾。

<!-- English original
With these concepts in mind, let’s walk through the iterative NALSD process.
-->

考虑到这些概念，让我们来看看迭代的 NALSD 过程。

<!-- English original
<a id="ref-initial_requirements"></a>
-->

<a id="ref-initial_requirements"></a>

<!-- English original
<a id="sec-5"></a>
-->

<a id="sec-5"></a>

<!-- English original
### Initial Requirements
-->

### 初始需求

<!-- English original
Each advertiser may have multiple advertisements. Each ad is keyed by `ad_id` and is associated with a list of search terms selected by the advertiser.<a id="ref-idm140087954935696"></a><a id="ref-idm140087954935984"></a>
-->

每个广告商可以有多个广告。每个广告都由 `ad_id` 键入，并与广告商选择的搜索字词列表相关联。<a id="ref-idm140087954935696"></a><a id="ref-idm140087954935984"></a>

<!-- English original
When displaying a dashboard to an advertiser, <a id="ref-idm140087954932736"></a>we need to know the following for each ad and search term:
-->

向广告商显示仪表盘时，<a id="ref-idm140087954932736"></a>我们需要了解每个广告和搜索字词的以下内容：

<!-- English original
- How often this search term triggered this ad to be shown
- How many times the ad was clicked by someone who saw the ad
-->

- 此搜索字词触发此广告的频率
- 看到广告的人点击了多少次广告

<!-- English original
With this information, we can calculate the CTR: the number of clicks divided by the number of impressions.
-->

有了这些信息，我们就可以计算出点击次数除以展示次数的点击次数。

<!-- English original
We know our advertisers care about two things: that the dashboard displays quickly, and that the data is recent. Therefore, when iterating on the design, we will consider our requirements in terms of SLOs (see [Chapter 2](02-implementing-slos.md#ref-implementing_slos) for more details):
-->

我们知道我们的广告商关心两件事：仪表盘显示得很快，而且数据是最近的。因此，在对设计进行迭代时，我们将根据 SLO 考虑我们的要求（有关详细信息，请参见 [第 2](02-implementing-slos.md#ref-implementing_slos) 章）：

<!-- English original
- 99.9% of dashboard queries complete in &lt; 1 second.
- 99.9% of the time, the CTR data displayed is less than 5 minutes old.
-->

- 99.9% 的仪表盘查询在不到 1 秒内完成。
- 99.9% 的时间，显示的 CTR 数据不到 5 分钟。

<!-- English original
These SLOs provide a reasonable goal that we should be able to consistently meet. They also provide an error budget (see [Chapter 4](http://bit.ly/2szBKsK) in <em>Site Reliability Engineering</em>), which we will compare our solution against in each iteration of the design.
-->

这些 SLO 提供了一个我们应该能够始终如一地实现的合理目标。它们还提供了一个错误预算（参见[第 4 章](http://bit.ly/2szBKsK)in <em>SRE</em>），我们将在每次迭代中比较我们的解决方案设计。

<!-- English original
We aim to create a system that can meet our SLOs and also support millions of advertisers who want to see their CTRs on a dashboard. For transaction rates, let’s assume 500,000 search queries per second and 10,000 ad clicks per second.
-->

我们的目标是创建一个可以满足我们的 SLO 的系统，并支持数百万希望在仪表盘上查看其 CTR 的广告商。对于交易费率，假设每秒有 500,000 个搜索查询和每秒 10,000 个广告点击量。

<!-- English original
<a id="ref-one_machine"></a>
-->

<a id="ref-one_machine"></a>

<!-- English original
<a id="sec-6"></a>
-->

<a id="sec-6"></a>

<!-- English original
### One Machine
-->

### 单机方案

<!-- English original
The simplest starting point is to consider running our entire <a id="ref-idm140087954919696"></a>application <a id="ref-idm140087954918608"></a>on a single computer.
-->

最简单的起点是考虑在一台计算机上运行我们的整个 <a id="ref-idm140087954919696"></a>应用程序 <a id="ref-idm140087954918608"></a>。

<!-- English original
For every web search query, we log:
-->

对于每个网络搜索查询，我们记录：

<!-- English original
**<dfn>`time`</dfn>**
-->

**<dfn>`time`</dfn>**

<!-- English original
The time the query occurred
-->

查询发生的时间

<!-- English original
**<dfn>`query_id`</dfn>**
-->

**<dfn>`query_id`</dfn>**

<!-- English original
A unique query identifier (query ID)
-->

唯一的查询标识符（查询 ID）

<!-- English original
**<dfn>`search_term`</dfn>**
-->

**<dfn>`search_term`</dfn>**

<!-- English original
The query content
-->

查询内容

<!-- English original
**<dfn>`ad_id`</dfn>**
-->

**<dfn>`ad_id`</dfn>**

<!-- English original
The ad IDs of all the AdWords advertisements shown for the search
-->

为搜索显示的所有 AdWords 广告的广告 ID

<!-- English original
Together, this information forms the <em>query log</em>. Every time a user clicks an ad, we log the time of the click, the query ID, and the ad ID in the <em>click log</em>.
-->

一起，这些信息构成了<em>查询日志</em>。每次用户点击广告时，我们都会在<em>点击日志</em>中记录点击时间、查询 ID 和广告 ID。

<!-- English original
You may be wondering why we don’t simply add the `search_term` to the click log to reduce complexity. In the arbitrarily reduced scope of our example, this could be feasible. However, in practice, CTR is actually only one of many insights calculated from these logs. Click logs are derived from URLs, which have inherent size limitations, making the separate query log a more scalable solution. Instead of proving this point by adding extra CTR-like requirements to the exercise, we will simply acknowledge this assumption and move forward.
-->

你可能想知道为什么我们不简单地将 `search_term` 添加到点击日志中以降低复杂性。在我们示例的任意缩小范围内，这可能是可行的。然而，在实践中，CTR 实际上只是从这些日志中计算的众多见解之一。点击日志是从具有固有大小限制的 URL 派生的，使得单独的查询日志成为更具可扩展性的解决方案。我们将简单地承认这一假设并继续前进，而不是通过在练习中添加额外的类似 CTR 的要求来证明这一点。

<!-- English original
Displaying a dashboard requires the data from both logs. We need to be able to show that we can achieve our SLO of displaying fresh data on the dashboard in under a second. Achieving this SLO requires that the speed of calculating a CTR remains constant as the system handles large amounts of clicks and queries.
-->

显示仪表盘需要两个日志中的数据。我们需要能够证明我们可以在一秒钟内实现在仪表盘上显示新数据的 SLO。实现此 SLO 需要计算 CTR 的速度保持不变，因为系统处理大量的点击和查询。

<!-- English original
To meet our SLO of displaying our dashboard in under one second, we need quick lookups of the number of clicked and shown `query_id`s per `search_term` for a given `ad_id`. We can extract the breakdown of <em>shown</em> `query_id`s per `search_term` and `ad_id` from the query log. A CTR dashboard needs all records from both the query log and the click log for the `ad_id`s.
-->

为了满足我们在一秒钟内显示我们的仪表盘的 SLO，我们需要快速查找点击和显示的数量`query_id`每`search_term`对于给定的`ad_id`。我们可以提取出的细分<em>显示</em> `query_id`每`search_term`和`ad_id`从查询日志。CTR 仪表盘需要查询日志和点击日志中的所有记录`ad_id`S。

<!-- English original
If we have more than a few advertisers, scanning through the query log and the click log to generate the dashboard will be very inefficient. Therefore, our design calls for our one machine to create an appropriate data structure to allow fast CTR calculations as it receives the logs. On a single machine, using an SQL database with indexes on `query_id` and `search_term` should be able to provide answers in under a second. By joining these logs on `query_id` and grouping by `search_term`, we can report the CTR for each search.
-->

如果我们有多个广告商，扫描查询日志和点击日志生成仪表盘将非常低效。因此，我们的设计要求我们的一台机器创建一个适当的数据结构，以便在接收日志时进行快速的 CTR 计算。在单台机器上，使用 `query_id` 和 `search_term` 上的索引的 SQL 数据库应该能够在一秒钟内提供答案。通过加入 `query_id` 上的这些日志和 `search_term` 的分组，我们可以报告每次搜索的 CTR。

<!-- English original
<a id="ref-calculations-id00063"></a>
-->

<a id="ref-calculations-id00063"></a>

<!-- English original
<a id="sec-7"></a>
-->

<a id="sec-7"></a>

<!-- English original
#### Calculations
-->

#### 计算能力

<!-- English original
We need to calculate how many resources we need to parse all these logs.<a id="ref-idm140087954896800"></a> To determine our scaling limits,<a id="ref-idm140087954898048"></a> we need to make some assumptions, starting with the size of the query log:
-->

我们需要计算解析所有这些日志所需的资源数量。<a id="ref-idm140087954896800"></a> 为了确定我们的缩放限制，<a id="ref-idm140087954898048"></a>我们需要做一些假设，从查询日志的大小开始：

<!-- English original
**<dfn>`time`</dfn>**
-->

**<dfn>`time`</dfn>**

<!-- English original
64-bit integer, 8 bytes
-->

64 位整数，8 字节

<!-- English original
**<dfn>`query_id`</dfn>**
-->

**<dfn>`query_id`</dfn>**

<!-- English original
64-bit integer, 8 bytes
-->

64 位整数，8 字节

<!-- English original
**<dfn>`ad_id`</dfn>**
-->

**<dfn>`ad_id`</dfn>**

<!-- English original
Three 64-bit integers, 8 bytes
-->

三个 64 位整数，8 个字节

<!-- English original
**<dfn>`search_term`</dfn>**
-->

**<dfn>`search_term`</dfn>**

<!-- English original
A long string, up to 500 bytes
-->

一个长字符串，最多 500 字节

<!-- English original
**<dfn>Other metadata</dfn>**
-->

**<dfn>其他元数据</dfn>**

<!-- English original
500–1,000 bytes of information, such as which machine served the ads, which language the search was in, and how many results the search term returned
-->

500–1,000 字节的信息，例如哪台机器投放广告、搜索使用的语言以及搜索词返回的结果数

<!-- English original
To make sure we don’t prematurely hit a limit, we aggressively round up to treat each query log entry as 2 KB. Click log volume should be considerably smaller than query log volume: because the average CTR is 2% (10,000 clicks / 500,000 queries), the click log will have 2% as many records as the query log. Remember that we chose big numbers to illustrate that these principles scale to arbitrarily large implementations. These estimations seem large because they’re supposed to be.
-->

为了确保我们不会过早达到限制，我们积极地四舍五入将每个查询日志条目视为 2 KB。点击日志量应远小于查询日志量：因为平均点击率为 2%（10,000 次点击/500,000 次查询），点击日志的记录数量将是查询日志的 2%。请记住，我们选择大数字来说明这些原则可扩展到任意大型实现。这些估计似乎很大，因为它们应该是。

<!-- English original
Finally, we can use scientific notation to limit errors caused by arithmetic on inconsistent units. The volume of query logs generated in a 24-hour period will be:
-->

最后，我们可以使用科学符号来限制由不一致单位的算术引起的误差。在 24 小时内生成的查询日志量为：

<!-- English original
- (5 × 10<sup>5</sup> queries/sec) × (8.64 × 10<sup>4</sup> seconds/day) × (2 × 10<sup>3</sup> bytes) = 86.4 TB/day
-->

- (5 × 10<sup>5</sup> 查询/秒) × (8.64 × 10<sup>4</sup> 秒/天) × (2 × 10<sup>3</sup> 字节) = 86.4 TB/天

<!-- English original
Because we receive 2% as many clicks as queries, and we know that our database indexes will add some reasonable amount of overhead, we can round our 86.4 TB/day up to 100 TB of space required to store one day’s worth of log data.
-->

因为我们获得的点击次数是查询的 2%，而且我们知道我们的数据库索引会增加一些合理的开销，我们可以将我们的 86.4 TB/天空间用于存储一天的日志数据所需的 100 TB 空间。

<!-- English original
With an aggregate storage requirement of ~100 TB, we have some new assumptions to make. Does this design still work with a single machine? While it is possible to attach 100 TB of disks to a single machine, we’ll likely be limited by the machine’s ability to read from and write to disk.
-->

总存储需求约为 100 TB，我们有一些新的假设要做。这种设计仍然适用于一台机器吗？虽然可以将 100 TB 的磁盘附加到一台机器上，但我们可能会受到机器读取和写入磁盘的能力的限制。

<!-- English original
For example, a common 4 TB HDD might be able to sustain 200 input/output operations per second (IOPS). If every log entry can be stored and indexed in an average of one disk write per log entry, we see that IOPS is a limiting factor for our query logs:
-->

例如，一个普通的 4 TB HDD 可能能够维持每秒 200 个输入/输出操作（IOPS）。如果每个日志条目可以在每个日志条目的平均一次磁盘写入中存储和索引，我们会看到 IOPS 是我们查询日志的限制因素：

<!-- English original
- (5 × 10<sup>5</sup> queries/sec) / (200 IOPS/disk) = 2.5 × 10<sup>3</sup> disks or 2,500 disks
-->

- （5 × 10<sup>5</sup> 查询/秒）/（200 IOPS/磁盘）= 2.5 × 10<sup>3</sup> 磁盘或 2,500 个磁盘

<!-- English original
Even if we can batch our queries in a 10:1 ratio to limit the operations, in a best-case scenario we’d need several hundred HDDs. Considering that query log writes are only one component of the design’s IO requirements, we need to use a solution that handles high IOPS better than traditional HDDs.
-->

即使我们可以以 10:1 的比例批量查询以限制操作，但在最佳情况下，我们需要数百个 HDD。考虑到查询日志写入只是设计 IO 要求的一个组成部分，我们需要使用比传统 HDD 更好地处理高 IOPS 的解决方案。

<!-- English original
For simplicity’s sake, we’ll move straight to evaluating RAM and skip the evaluation of other storage media, such as solid state disk (SSD). A single machine can’t handle a 100 TB footprint entirely in RAM: assuming we have a standard machine footprint of 16 cores, 64 GB RAM, and 1 Gbps network throughput available, we’ll need:
-->

为简单起见，我们将直接转向评估 RAM 并跳过对固态磁盘（SSD） 等其他存储媒体的评估。一台机器无法完全处理 100 TB 的占用空间：假设我们的标准机器占用空间为 16 核、64 GB RAM 和 1 Gbps 网络吞吐量，我们需要：

<!-- English original
- (100 TB) / (64 GB RAM/machine) = 1,563 machines
-->

- (100 TB) / (64 GB RAM/机器) = 1,563 台机器

<!-- English original
<a id="ref-evaluation"></a>
-->

<a id="ref-evaluation"></a>

<!-- English original
<a id="sec-8"></a>
-->

<a id="sec-8"></a>

<!-- English original
#### Evaluation
-->

#### 评估

<!-- English original
Ignoring our calculations for a moment and imagining we could fit this design in a single machine, would we actually want to? If we test our design by asking <em>what happens when this component fails</em>, we identify a long list of single points of failure (e.g., CPU, memory, storage, power, network, cooling). Can we reasonably support our SLOs if one of these components fails? Almost certainly not—even a simple power cycle would significantly impact our users.
-->

暂时忽略我们的计算并想象我们可以将这种设计融入一台机器，我们真的想要吗？如果我们通过询问 <em>此组件失败时会发生什么来测试我们的设计</em>，我们会确定一长串单点故障（例如，CPU、内存、存储、电源、网络、冷却）。如果这些组件之一出现故障，我们可以合理地支持我们的 SLO 吗？几乎可以肯定不会——即使是简单的电源周期也会对我们的用户产生重大影响。

<!-- English original
Returning to our calculations, our one-machine design once again looks unfeasible, but this step hasn’t been a waste of time. We’ve discovered valuable information about how to <em>reason</em> about the constraints of the system and its initial requirements. We need to evolve our design to use more than one machine.
-->

回到我们的计算，我们的一台机器设计再次看起来不可行，但这一步并不是浪费时间。我们发现了有关如何<em>原因</em>的关于系统约束及其初始要求的有价值的信息。我们需要改进我们的设计以使用不止一台机器。

<!-- English original
<a id="ref-distributed_system"></a>
-->

<a id="ref-distributed_system"></a>

<!-- English original
<a id="sec-9"></a>
-->

<a id="sec-9"></a>

<!-- English original
### Distributed System
-->

### 分布式系统

<!-- English original
The `search_term`s we need are in the query log, and the `ad_id`s are in the click log. <a id="ref-ix_AdWdds"></a>Now <a id="ref-ix_NALSDexdd"></a>that we know we’ll need multiple machines, what’s the best design to join them?
-->

我们需要的 `search_term` 在查询日志中，而 `ad_id` 在点击日志中。<a id="ref-ix_AdWdds"></a>现在 <a id="ref-ix_NALSDexdd"></a>我们知道我们需要多台机器，加入它们的最佳设计是什么？

<!-- English original
<a id="ref-mapreduce"></a>
-->

<a id="ref-mapreduce"></a>

<!-- English original
<a id="sec-10"></a>
-->

<a id="sec-10"></a>

<!-- English original
#### MapReduce
-->

#### MapReduce

<!-- English original
We can process and <a id="ref-idm140087954863088"></a>join the logs with a [MapReduce](http://bit.ly/2kELxue). We <a id="ref-idm140087954860624"></a>can periodically grab the accumulated query logs and click logs, and the MapReduce will produce a data set organized by `ad_id` that displays the number of clicks each `search_term` received.
-->

我们可以处理和<a id="ref-idm140087954863088"></a>加入日志[映射](http://bit.ly/2kELxue)。我们<a id="ref-idm140087954860624"></a>可以周期性地抓取累积的查询日志并点击日志，MapReduce 将生成一个组织的数据集`ad_id`显示每个点击次数`search_term`收到。

<!-- English original
MapReduce works as a batch processor: its inputs are a large data set, and it can use many machines to process that data via workers and produce a result. Once all machines have processed their data, their output can be combined—the MapReduce can directly create summaries of every CTR for every AdWords ad and search term. We can use this data to create the dashboards we need.
-->

MapReduce 用作批处理处理器：它的输入是一个大数据集，它可以使用许多机器通过工作人员来处理这些数据并产生结果。一旦所有机器都处理了它们的数据，它们的输出就可以组合——MapReduce 可以直接为每个 AdWords 广告和搜索词创建每个 CTR 的摘要。我们可以使用这些数据来创建我们需要的仪表盘。

<!-- English original
<a id="ref-evaluation-id00064"></a>
-->

<a id="ref-evaluation-id00064"></a>

<!-- English original
<a id="sec-11"></a>
-->

<a id="sec-11"></a>

<!-- English original
##### Evaluation
-->

##### 评估

<!-- English original
MapReduce is a widely used model of computation that we are confident will scale horizontally. No matter how big our query log and click log inputs are, adding more machines will always allow the process to complete successfully without running out of disk space or RAM.
-->

MapReduce 是一种广泛使用的计算模型，我们相信它会水平扩展。无论我们的查询日志和单击日志输入有多大，添加更多机器将始终允许该过程成功完成，而不会耗尽磁盘空间或 RAM。

<!-- English original
Unfortunately, this type of batch process can’t meet our SLO of joined log availability within 5 minutes of logs being received. To serve results within 5 minutes, we’d need to run MapReduce jobs in small batches—just a few minutes of logs at a time.
-->

不幸的是，这种类型的批处理无法在收到日志后的 5 分钟内满足我们加入的日志可用性的 SLO。要在 5 分钟内提供结果，我们需要小批量运行 MapReduce 作业——一次只需几分钟的日志。

<!-- English original
The arbitrary and nonoverlapping nature of the batches makes small batches impractical. If a logged query is in batch 1, and its click is in batch 2, the click and query will never be joined. While MapReduce handles self-contained batches well, it’s not optimized for this kind of problem. At this point, we could try to figure out potential workarounds using MapReduce. For simplicity’s sake, however, we’ll move on to examine another solution.
-->

批次的任意和非重叠性质使小批次不切实际。如果记录的查询是批次 1，并且其点击是批次 2，则永远不会加入点击和查询。虽然 MapReduce 可以很好地处理自包含的批次，但它并没有针对此类问题进行优化。此时，我们可以尝试使用 MapReduce 找出潜在的解决方法。然而，为了简单起见，我们将继续研究另一种解决方案。

<!-- English original
<a id="ref-logjoiner"></a>
-->

<a id="ref-logjoiner"></a>

<!-- English original
<a id="sec-12"></a>
-->

<a id="sec-12"></a>

<!-- English original
#### LogJoiner
-->

#### LogJoiner

<!-- English original
The number of ads that users click is significantly smaller than the number of ads served. Intuitively, we need to focus on scaling the larger of the two: query logs. <a id="ref-idm140087954849184"></a>We do this by introducing a new distributed system component.<a id="ref-idm140087954848448"></a>
-->

用户点击的广告数量明显少于投放的广告数量。直观地，我们需要专注于缩放两者中较大的一个：查询日志。<a id="ref-idm140087954849184"></a>我们通过引入一个新的分布式系统组件来做到这一点。<a id="ref-idm140087954848448"></a>

<!-- English original
Rather than looking for the `query_id` in small batches, as in our MapReduce design, what if we created a store of all queries that we can look up by `query_id` on demand? <a id="ref-idm140087954844976"></a>We’ll call it the <em>QueryStore</em>. It holds the full content of the query logs, keyed by `query_id`. To avoid repetition, we’ll assume that our calculations from the one-machine design will apply to the QueryStore and we’ll limit the review of QueryStore to what we’ve already covered. For a deeper discussion on how a component like this might work, we recommend reading about Bigtable.<sup><a id="ref-ch12fn1-marker"></a>[1](#ref-ch12fn1)</sup>
-->

而不是像在我们的 MapReduce 设计中那样小批量寻找 `query_id`，如果我们创建了一个可以按 `query_id` 按需查找的所有查询的存储怎么办？<a id="ref-idm140087954844976"></a>我们将其称为 <em>QueryStore</em>。它保存查询日志的全部内容，由`query_id`键入。为避免重复，我们假设我们从一台机器设计中的计算将适用于 QueryStore，我们将对 QueryStore 的审查限制在我们已经涵盖的范围内。有关此类组件如何工作的更深入讨论，我们建议阅读有关 Bigtable 的内容。<sup><a id="ref-ch12fn1-marker"></a>[1](#ref-ch12fn1)</sup>

<!-- English original
Because click logs also have the `query_id`, the scale of our processing loop is now much smaller: it only needs to loop over the click logs and pull in the specific queries referenced. We’ll call this component the <em>LogJoiner</em>.
-->

因为点击日志也有`query_id`，所以我们的处理循环的规模现在要小得多：它只需要遍历点击日志并拉入引用的特定查询。我们将此组件称为 <em>LogJoiner</em>。

<!-- English original
LogJoiner takes a continuous stream of data from the click logs, joins it with the data in QueryStore, and then stores that information, organized by `ad_id`. Once the queries that were clicked on are stored and indexed by `ad_id`, we have half the data required to generate the CTR dashboard. <a id="ref-idm140087954838016"></a>We will call this the <em>ClickMap</em>, because it maps from `ad_id` to the clicks.
-->

LogJoiner 从 Click 日志中获取连续的数据流，将其与 QueryStore 中的数据相连，然后存储按 `ad_id` 组织的信息。一旦点击了`ad_id`的查询被存储和索引，我们就有了生成 CTR 仪表盘所需的一半数据。<a id="ref-idm140087954838016"></a>我们将其称为 <em>ClickMap</em>，因为它从 `ad_id` 映射到点击次数。

<!-- English original
If we don’t find a query for a click (there may be a slowdown in receiving the query logs), we put it aside for some time and retry, up to a time limit. If we can’t find a query for it by that time limit, we discard that click.
-->

如果我们找不到点击查询（接收查询日志可能会出现速度下降），我们将其放在一边并重试，最多可达一个时间限制。如果我们在该时间限制内找不到查询，我们会丢弃该点击。

<!-- English original
The CTR dashboard needs two components for each `ad_id` and `search_term` pair: the number of impressions, and the number of ads clicked on. ClickMap needs a partner to hold the <a id="ref-idm140087954834992"></a>queries, organized by `ad_id`. We’ll call this <em>QueryMap</em>. QueryMap is directly fed all the data from the query log, and also indexes entries by `ad_id`.
-->

CTR 仪表盘每个 `ad_id` 和 `search_term` 对需要两个组件：展示次数和点击广告的数量。ClickMap 需要合作伙伴来保存 <a id="ref-idm140087954834992"></a> 查询，由 `ad_id` 组织。我们将其称为 <em>QueryMap</em>。QueryMap 直接从查询日志中输入所有数据，并按 `ad_id` 索引条目。

<!-- English original
[Figure 12-1](#ref-basic_logjoiner_designsemicolon_the_click) depicts how data flows through the system.
-->

[图 12-1](#ref-basic_logjoiner_designsemicolon_the_click) 描绘了数据如何流经系统。

<!-- English original
The LogJoiner design introduces several new components: LogJoiner, QueryStore, ClickMap, and QueryMap. We need to make sure these components can scale.
-->

LogJoiner 设计引入了几个新组件：LogJoiner、QueryStore、ClickMap 和 QueryMap。我们需要确保这些组件能够扩展。

<!-- English original
<a id="ref-basic_logjoiner_designsemicolon_the_click"></a>
-->

<a id="ref-basic_logjoiner_designsemicolon_the_click"></a>

<!-- English original
![Basic LogJoiner design; the click data is processed and stored so the dashboard can retrieve it](assets/tsrw_1201.png)
-->

![基本的 LogJoiner 设计；点击数据被处理并存储，以便仪表盘可以检索它](assets/tsrw_1201.png)

<!-- English original
<em>Figure 12-1. Basic LogJoiner design; the click data is processed and stored so the dashboard can retrieve it</em>
-->

<em>图 12-1　基本的 LogJoiner 设计；点击数据被处理并存储，以便仪表盘可以检索它</em>

<!-- English original
<a id="ref-calculations-id00065"></a>
-->

<a id="ref-calculations-id00065"></a>

<!-- English original
<a id="sec-13"></a>
-->

<a id="sec-13"></a>

<!-- English original
##### Calculations
-->

##### 计算能力

<!-- English original
From the calculations we performed in previous iterations, we know the QueryStore will be around 100 TB of data for a day of logs. <a id="ref-idm140087954825392"></a><a id="ref-idm140087954823920"></a> We can delete data that’s too old to be of value.
-->

从我们在之前的迭代中执行的计算中，我们知道 QueryStore 将在一天的日志中有大约 100 TB 的数据。<a id="ref-idm140087954825392"></a><a id="ref-idm140087954823920"></a>我们可以删除太旧而无法有价值的数据。

<!-- English original
The LogJoiner should process clicks as they come in and retrieve the corresponding query logs from the QueryStore.
-->

LogJoiner 应在点击时处理点击并从 QueryStore 中检索相应的查询日志。

<!-- English original
The amount of network throughput LogJoiner needs to process the logs is based on how many clicks per second we have in our logs, multiplied by the 2 KB record size:
-->

LogJoiner 处理日志所需的网络吞吐量量取决于我们在日志中每秒的点击次数，乘以 2 KB 的记录大小：

<!-- English original
- (10<sup>4</sup> clicks/sec) × (2 × 10<sup>3</sup> bytes) = 2 × 10<sup>7</sup> = 20 MB/sec = 160 Mbps
-->

- (10<sup>4</sup> 点击/秒) × (2 × 10<sup>3</sup> 字节) = 2 × 10<sup>7</sup> = 20 MB/秒 = 160 Mbps

<!-- English original
The QueryStore lookups incur additional network usage. <a id="ref-idm140087954816448"></a>For each click log record, we look up the `query_id` and return a full log record:
-->

QueryStore 查找会产生额外的网络使用。<a id="ref-idm140087954816448"></a>对于每次点击日志记录，我们查找`query_id`并返回完整的日志记录：

<!-- English original
- (10<sup>4</sup> clicks/sec) × (8 bytes) = 8 × 10<sup>4</sup> = 80 KB/sec = 640 Kbps
- (10<sup>4</sup> clicks/sec) \* (2 × 10<sup>3</sup> bytes) = 2 × 10<sup>7</sup> = 20 MB/sec = 160 Mbps
-->

- (10<sup>4</sup> 点击/秒) × (8 字节) = 8 × 10<sup>4</sup> = 80 kb/秒 = 640 kbps
- (10<sup>4</sup> 点击/秒) \\* (2 × 10<sup>3</sup> 字节) = 2 × 10<sup>7</sup> = 20 MB/秒 = 160 Mbps

<!-- English original
LogJoiner will also send results to ClickMap. We need to store <a id="ref-idm140087954810592"></a>the `query_id`, `ad_id`, and `time`. `search_term`. `time` and `query_id` are both 64-bit integers, so that data will be less than 1 KB:
-->

LogJoiner 还会将结果发送到 ClickMap。我们需要存储<a id="ref-idm140087954810592"></a>`query_id`、`ad_id`和`time`。`search_term`。`time` 和 `query_id` 都是 64 位整数，因此数据将小于 1 KB：

<!-- English original
- (10<sup>4</sup> clicks/sec) × (10<sup>3</sup> bytes) = 10<sup>7</sup> = 10 MB/sec = 80 Mbps
-->

- (10<sup>4</sup> 点击/秒) × (10<sup>3</sup> 字节) = 10<sup>7</sup> = 10 MB/秒 = 80 Mbps

<!-- English original
An aggregate of ~400 Mbps is a manageable rate of data transfer for our machines.
-->

约 400 Mbps 的聚合是我们机器的可管理数据传输率。

<!-- English original
The ClickMap has to store the `time` and the `query_id` for each click, but does not need any additional metadata. We’ll ignore `ad_id` and `search_term` because they are a small linear factor (e.g., number of advertisers × number of ads × 8 bytes). Even 10 million advertisers with 10 ads each is only ~800 MB. A day’s worth of ClickMap is:
-->

ClickMap 必须为每次点击存储 `time` 和 `query_id`，但不需要任何额外的元数据。我们将忽略 `ad_id` 和 `search_term`，因为它们是一个很小的线性因子（例如，广告商数量 × 广告数 × 8 字节）。甚至有 1000 万个广告商每个都有 10 个广告，也只有约 800 MB。一天的 ClickMap 是：

<!-- English original
- (10<sup>4</sup> clicks/sec) × (8.64 × 10<sup>4</sup> seconds/day) × (8 bytes + 8 bytes) = 1.4 × 10<sup>10</sup> = 14 GB/day for ClickMap
-->

- (10<sup>4</sup> 点击/秒) × (8.64 × 10<sup>4</sup> 秒/天) × (8 字节 + 8 字节) = 1.4 × 10<sup>10</sup> = 14 ClickMap 的 GB/天

<!-- English original
We’ll round ClickMap up to 20 GB/day to account for any overhead and our `ad_ids`.
-->

我们将最多 20 GB/天的 ClickMap 四舍五入，以解决任何开销和我们的 `ad_ids`。

<!-- English original
As we fill out the QueryMap, we need to store the `query_id` for each ad that is shown. Our storage need increases because there are potentially three `ad_id`s that could be clicked on for each search query, so we’ll need to record the `query_id` in up to three entries:
-->

当我们填写查询图时，我们需要为显示的每个广告存储 `query_id`。我们的存储需求增加了，因为每个搜索查询可能有三个 `ad_id` 可以点击，因此我们需要将 `query_id` 记录到最多三个条目中：

<!-- English original
- 3 × (5 × 10<sup>5</sup> queries/sec) × (8.64 × 10<sup>4</sup> seconds/day) × (8 bytes + 8 bytes) = 2 × 10<sup>12</sup> = 2 TB/day for QueryMap
-->

- 3 × (5 × 10<sup>5</sup> 查询/秒) × (8.64 × 10<sup>4</sup> 秒/天) × (8 字节 + 8 字节) = 2 × 10<sup>12</sup> = 查询图 2 TB/天

<!-- English original
2 TB is small enough to be hosted on a single machine using HDDs, but we know from our one-machine iteration that the individual small writes are too frequent to store on a hard drive. While we could calculate the impact of using higher IOPS drives (e.g., SSD), our exercise is focused on demonstrating that the system can scale to an arbitrarily large size. In this case, we need to design around a single machine’s IO limitations. <a id="ref-idm140087954783024"></a>Therefore, the next step in scaling the design is to <em>shard</em> the inputs and outputs: to divide the incoming query logs and click logs into multiple streams.
-->

2 TB 足够小，可以使用 HDD 托管在一台机器上，但我们从单机迭代中知道，单个小写入太频繁而无法存储在硬盘驱动器上。虽然我们可以计算使用更高 IOPS 驱动器的影响（例如，SSD），但我们的练习重点是证明该系统可以扩展到任意大尺寸。在这种情况下，我们需要围绕单台机器的 IO 限制进行设计。<a id="ref-idm140087954783024"></a>因此，对设计进行缩放的下一步是 <em>Shard</em> 输入和输出：将传入的查询日志分割并单击日志到多个流中。

<!-- English original
<a id="ref-sharded_logjoiner"></a>
-->

<a id="ref-sharded_logjoiner"></a>

<!-- English original
<a id="sec-14"></a>
-->

<a id="sec-14"></a>

<!-- English original
#### Sharded LogJoiner
-->

#### 分片式 LogJoiner

<!-- English original
Our goal in this iteration is to <a id="ref-idm140087954787824"></a>run multiple LogJoiner instances, each on a different shard of the data.<sup><a id="ref-ch12fn2-marker"></a>[2](#ref-ch12fn2)</sup> To this end, we need to think about several factors:
-->

我们在这次迭代中的目标是 <a id="ref-idm140087954787824"></a> 运行多个 logjoiner 实例，每个实例在不同的数据分片上。<sup><a id="ref-ch12fn2-marker"></a>[2](#ref-ch12fn2)</sup> 为此，我们需要考虑以下几个因素：

<!-- English original
**<dfn>Data management</dfn>**
-->

**<dfn>数据管理</dfn>**

<!-- English original
To join the query logs and click logs, we must match each click log record with its corresponding query log record on the `query_id`. The design should prevent network and disk throughput from constraining our design as we scale.
-->

要加入查询日志并单击日志，我们必须将每个点击日志记录与其在 `query_id` 上的相应查询日志记录相匹配。设计应防止网络和磁盘吞吐量在我们的扩展中约束我们的设计。

<!-- English original
**<dfn>Reliability</dfn>**
-->

**<dfn>可靠性</dfn>**

<!-- English original
We know a machine can fail at any time. When a machine running LogJoiner fails, how do we make sure we don’t lose the work that was in progress?
-->

我们知道一台机器随时可能发生故障。当运行 LogJoiner 的机器出现故障时，我们如何确保不会丢失正在进行的工作？

<!-- English original
**<dfn>Efficiency</dfn>**
-->

**<dfn>效率</dfn>**

<!-- English original
Can we scale up without being wasteful? We need to use the minimum resources that meet our data management and reliability concerns.
-->

我们可以在不浪费的情况下扩大规模吗？我们需要使用满足我们数据管理和可靠性问题的最低资源。

<!-- English original
Our LogJoiner design showed that we can join our query logs and click logs, but the resulting volume of data is very large. If we divide the work into shards based on `query_id`, we can run multiple LogJoiners in parallel.
-->

我们的 LogJoiner 设计表明我们可以加入我们的查询日志并单击日志，但结果的数据量非常大。如果我们基于`query_id`将工作分成碎片，我们可以并行运行多个 logjoiners。

<!-- English original
Provided a reasonable number of LogJoiner instances, if we distribute the logs evenly, each instance receives only a trickle of information over the network. As the flow of clicks increases, we scale horizontally by adding more LogJoiner instances, instead of scaling vertically by using more CPU and RAM.
-->

提供了合理数量的 logJoiner 实例，如果我们均匀分布日志，每个实例只会通过网络接收到少量信息。随着点击流的增加，我们通过添加更多的 Logjoiner 实例来水平扩展，而不是通过使用更多的 CPU 和 RAM 来垂直扩展。

<!-- English original
As shown in [Figure 12-2](#ref-how_should_sharding_workquestion_mark), so that the LogJoiners receive the right messages, we introduce a component called a <em>log sharder</em>, which will direct each log entry to the correct destination. For every record, our click log sharders do the following:
-->

如[图 12-2](#ref-how_should_sharding_workquestion_mark) 所示，为了让日志连接器接收到正确的消息，我们引入了一个称为 <em>log sharder</em> 的组件，它将把每个日志条目定向到正确的目标。对于每条记录，我们的点击日志分片器执行以下操作：

<!-- English original
1. Hash the record’s `query_id`.
2. Modulo the result with <em>N</em> (the number of shards) and add 1 to arrive at a number between 1 and <em>N</em>.
3. Send the record to the shard number in step 2.
-->

1. 哈希记录的 `query_id`。
2. 用 <em>n</em>（碎片数量）对结果进行模数，并加 1 以得出介于 1 和 <em>n</em> 之间的数字。
3. 将记录发送到步骤 2 中的分片号。

<!-- English original
<a id="ref-how_should_sharding_workquestion_mark"></a>
-->

<a id="ref-how_should_sharding_workquestion_mark"></a>

<!-- English original
![How should sharding work?](assets/tsrw_1202.png)
-->

![分片应该如何工作？](assets/tsrw_1202.png)

<!-- English original
<em>Figure 12-2. How should sharding work?</em>
-->

<em>图 12-2　分片应该如何工作？</em>

<!-- English original
Now each LogJoiner will get a consistent subset of the incoming logs broken up by `query_id`, instead of the full click log.
-->

现在，每个 logjoiner 将获得 `query_id` 分解的传入日志的一致子集，而不是完整的单击日志。

<!-- English original
The QueryMap needs to be sharded as well. We know that it will take many hard drives to sustain the IOPS required of QueryMap, and that the size of one day’s QueryMap (2 TB) is too large for our 64 GB machines to store in RAM. However, instead of sharding by `query_id` like the LogJoiner, we will shard on `ad_id`. The `ad_id` is known before any read or write, so using the same hashing approach as the LogJoiner and CTR dashboard will provide a consistent view of the data.
-->

QueryMap 也需要分片。我们知道，需要许多硬盘来维持 QueryMap 所需的 IOPS，而且一天的 QueryMap (2 TB) 的大小对于我们的 64 GB 机器无法存储在 RAM 中来说太大了。然而，而不是分片`query_id`像 Logjoiner 一样，我们将在`ad_id`。那个`ad_id`在任何读写之前都知道，因此使用与 Logjoiner 和 Ctr 仪表盘相同的散列方法将提供一致的数据视图。

<!-- English original
To keep implementations consistent, we can reuse the same log sharder design for the ClickMap as the QueryMap, since the ClickMap is smaller than the QueryMap.
-->

为了保持实现一致，我们可以重用与 QueryMap 相同的 ClickMap 日志分片器设计，因为 ClickMap 小于 QueryMap。

<!-- English original
Now that we know our system will scale, we can move on to address the system’s reliability. Our design must be resilient to LogJoiner failures. If a LogJoiner fails after receiving log messages but before joining them, all its work must be redone. This delays the arrival of accurate data to the dashboard, which will affect our SLO.
-->

既然我们知道我们的系统将扩展，我们可以继续解决系统的可靠性。我们的设计必须能够适应 Logjoiner 故障。如果 LogJoiner 在接收到日志消息后但加入它们之前失败，则必须重做其所有工作。这会延迟准确数据到达仪表盘，这将影响我们的 SLO。

<!-- English original
If our log sharder process sends duplicate log entries to two shards, the system can continue to perform at full speed and process accurate results even when a LogJoiner fails (likely because the machine it is on fails).
-->

如果我们的日志分片器进程将重复的日志条目发送到两个分片，系统可以继续全速执行并处理准确的结果，即使 logjoiner 失败（可能是因为它所在的机器失败）。

<!-- English original
By replicating the work in this way, we reduce (but do not eliminate) the chance of losing those joined logs. Two shards might break at the same time and lose the joined logs. By distributing the workload to ensure no duplicate shards land on the same machine, we can mitigate much of that risk. If two machines fail concurrently and we lose both copies of the shard, the system’s error budget (see [Chapter 4](http://bit.ly/2szBKsK) from the first SRE book) can cover the remaining risk. When a disaster <em>does</em> occur, we can reprocess the logs. The dashboard will show only data that’s a bit older than 5 minutes for a brief window of time.
-->

通过以这种方式复制工作，我们减少（但不消除）失去那些连接日志的机会。两个碎片可能会同时断裂并丢失连接的日志。通过分配工作量以确保没有重复的碎片落在同一台机器上，我们可以减轻大部分风险。如果两台机器同时发生故障并且我们丢失了碎片的两个副本，系统的错误预算（参见第一本 SRE 手册中的 [第 4](http://bit.ly/2szBKsK) 章）可以承担剩余的风险。当发生灾难 <em></em> 时，我们可以重新处理日志。仪表盘将在短时间内仅显示比 5 分钟更早的数据。

<!-- English original
[Figure 12-3](#ref-sharding_of_logs_with_same_query_id_to_du) shows our design for a shard and its replica, where the LogJoiner, ClickMap, and QueryMap are built on both shards.
-->

[图 12-3](#ref-sharding_of_logs_with_same_query_id_to_du) 显示了我们对分片及其副本的设计，其中 logjoiner、ClickMap 和 QueryMap 构建在两个分片上。

<!-- English original
From the joined logs, we can construct a ClickMap on each of the LogJoiner machines. To display our user dashboards, all ClickMaps need to be combined and queried.
-->

从连接的日志中，我们可以在每个 Logjoiner 机器上构建一个 ClickMap。要显示我们的用户仪表盘，所有 ClickMap 都需要组合和查询。

<!-- English original
<a id="ref-evaluation-id00066"></a>
-->

<a id="ref-evaluation-id00066"></a>

<!-- English original
<a id="sec-15"></a>
-->

<a id="sec-15"></a>

<!-- English original
##### Evaluation
-->

##### 评估

<!-- English original
Hosting the sharded components in one datacenter creates a single point of failure: if either the right unlucky pair of machines or the datacenter is disconnected, we lose all the ClickMap work, and user dashboards stop working entirely! We need to evolve our design to use more than one datacenter.
-->

在一个数据中心中托管分片组件会产生一个单点故障：如果正确的一对倒霉机器或数据中心断开连接，我们将失去所有 ClickMap 工作，用户仪表盘完全停止工作！我们需要改进我们的设计以使用不止一种数据中心。

<!-- English original
<a id="ref-sharding_of_logs_with_same_query_id_to_du"></a>
-->

<a id="ref-sharding_of_logs_with_same_query_id_to_du"></a>

<!-- English original
![Sharding of logs with same query_id to duplicate shards](assets/tsrw_1203.png)
-->

![将具有相同 query_id 的日志分片以复制分片](assets/tsrw_1203.png)

<!-- English original
<em>Figure 12-3. Sharding of logs with same query_id to duplicate shards</em>
-->

<em>图 12-3　将具有相同 query_id 的日志分片以复制分片</em>

<!-- English original
<a id="ref-multidatacenter"></a>
-->

<a id="ref-multidatacenter"></a>

<!-- English original
<a id="sec-16"></a>
-->

<a id="sec-16"></a>

<!-- English original
#### Multidatacenter
-->

#### 多数据中心

<!-- English original
Duplicating data across datacenters in different geographic locations allows our serving infrastructure to withstand catastrophic failures.<a id="ref-idm140087954749104"></a><a id="ref-idm140087954750784"></a> If one datacenter is down (e.g., because of a multiday power or network outage), we can fail over to another datacenter. <a id="ref-idm140087954747824"></a>For failover to work, ClickMap data must be available in all datacenters where the system is deployed.
-->

在不同地理位置的数据中心之间复制数据使我们的服务基础设施能够抵御灾难性的故障。<a id="ref-idm140087954749104"></a><a id="ref-idm140087954750784"></a> 如果一个数据中心出现故障（例如，由于多日电源或网络中断），我们可能会故障转移到另一个数据中心。<a id="ref-idm140087954747824"></a>要使故障转移工作，ClickMap 数据必须在系统部署的所有数据中心中可用。

<!-- English original
Is such a ClickMap even possible? We don’t want to multiply our compute requirements by the number of datacenters, but how can we efficiently synchronize work between sites to ensure sufficient replication without creating unnecessary duplication?
-->

这样的 clickmap 是否可能？我们不想将计算要求乘以数据中心的数量，但是我们如何有效地同步站点之间的工作以确保充分的复制而不会产生不必要的重复？

<!-- English original
We’ve just described an example of the well-known [consensus](http://bit.ly/2J2erD7) problem in distributed systems engineering. There are a number of complex algorithms for solving this problem, but the basic idea is:
-->

我们刚刚描述了分布式系统工程中众所周知的 [consensus](http://bit.ly/2J2erD7) 问题的示例。有许多复杂的算法可以解决这个问题，但基本思想是：

<!-- English original
1. Make three or five replicas of the service you want to share (like ClickMap).
2. Have the replicas<a id="ref-idm140087954742560"></a> use a consensus algorithm such as [Paxos](http://bit.ly/1X2NFew) to ensure that we can reliably store the state of the calculations if a datacenter-sized failure occurs.<a id="ref-idm140087954739904"></a>
3. Implement at least one network round-trip time between the participating nodes to accept a write operation. This requirement places a limit on the sequential throughput for the system. We can still parallelize some of the writes to the distributed consensus-based map.
-->

1. 制作要共享的服务的三到五个副本（如 ClickMap）。
2. 让副本<a id="ref-idm140087954742560"></a>使用共识算法，例如[Paxos](http://bit.ly/1X2NFew)来确保在数据中心大小的故障发生时能够可靠地存储计算的状态。<a id="ref-idm140087954739904"></a>
3. 在参与节点之间实现至少一个网络往返时间以接受写操作。此要求限制了系统的顺序吞吐量。我们仍然可以将一些写入并行化到基于分布式的共识映射。

<!-- English original
Following the steps just listed, the multidatacenter design now seems workable in principle. Will it also work in practice? What types of resources do we need, and how many of them do we need?
-->

按照刚才列出的步骤，多数据中心的设计原则上似乎是可行的。它在实践中也会起作用吗？我们需要什么类型的资源，我们需要多少资源？

<!-- English original
<a id="ref-calculations-id00067"></a>
-->

<a id="ref-calculations-id00067"></a>

<!-- English original
<a id="sec-17"></a>
-->

<a id="sec-17"></a>

<!-- English original
##### Calculations
-->

##### 计算能力

<!-- English original
The latency of executing the Paxos algorithm with fault-isolated datacenters means that each operation needs roughly 25 milliseconds to complete. <a id="ref-idm140087954732816"></a><a id="ref-idm140087954735136"></a>This latency assumption is based upon datacenters at least a few hundred kilometers apart. Therefore, in terms of sequential processes, we can only perform one operation per 25 milliseconds or 40 operations per second. If we need to perform sequential processes 10<sup>4</sup> times per second (click logs), we need at least 250 processes per datacenter, sharded by `ad_id`, for the Paxos operations. In practice, we’d want to add more processes to increase parallelism—to handle accumulated backlog after any downtime or traffic spikes.
-->

使用故障隔离数据中心执行 Paxos 算法的延迟意味着每个操作大约需要 25 毫秒才能完成。<a id="ref-idm140087954732816"></a><a id="ref-idm140087954735136"></a>这种延迟假设基于至少相隔几百公里的数据中心。因此，在顺序过程方面，我们每秒只能执行 25 毫秒或 40 次操作的操作。如果我们需要每秒执行 10<sup>4</sup> 次的顺序过程（点击日志），那么对于 Paxos 操作，每个数据中心至少需要 250 个进程（由 `ad_id` 分片）。在实践中，我们希望添加更多进程来增加并行性——在任何停机时间或流量飙升后处理累积的积压。

<!-- English original
Building on our previous calculations for ClickMap and QueryMap, and using the estimate of 40 sequential operations per second, how many new machines do we need for our<a id="ref-idm140087954726400"></a> multidatacenter design?<a id="ref-idm140087954730672"></a>
-->

基于我们之前对 ClickMap 和 QueryMap 的计算，并使用每秒 40 个顺序操作的估计，我们的 <a id="ref-idm140087954726400"></a> 多数据中心设计需要多少新机器？<a id="ref-idm140087954730672"></a>

<!-- English original
Because our sharded LogJoiner design introduces a replica for each log record, we’ve doubled the number of transactions per second to create the ClickMap and QueryMap: 20,000 clicks/second and 1,000,000 queries/second.
-->

因为分片的 LogJoiner 设计为每个日志记录引入了一个副本，所以我们将每秒的事务数加倍以创建 ClickMap 和 QueryMap：每秒 20,000 个点击和 1,000,000 个查询/秒。

<!-- English original
We can calculate the minimum number of processes, or <em>tasks</em>, required by dividing the total queries per second by our maximum operations per second:
-->

我们可以通过将每秒的总查询数除以每秒的最大操作所需来计算最小的进程数，或 <em>tasks</em>

<!-- English original
- (1.02 × 10<sup>6</sup> queries/sec) / (40 operations/sec) = 25,500 tasks
-->

- （1.02 × 10<sup>6</sup> 查询/秒）/（40 个操作/秒）= 25,500 个任务

<!-- English original
The amount of memory for each task (two copies of 2 TB QueryMap):
-->

每个任务的内存量（2 个 TB QueryMap 的两个副本）：

<!-- English original
- (4 × 10<sup>12</sup> bytes) / (25,500 tasks) = 157 MB/task
-->

- （4 × 10<sup>12</sup> 字节）/（25,500 个任务）= 157 MB/任务

<!-- English original
Tasks per machine:
-->

每台机器任务：

<!-- English original
- (6.4 × 10<sup>10</sup> bytes) / (1.57 × 10<sup>8</sup> bytes) = 408 tasks/machine
-->

- （6.4 × 10<sup>10</sup> 字节）/（1.57 × 10<sup>8</sup> 字节）= 408 任务/机器

<!-- English original
We know we can fit many tasks on a single machine, but we need to ensure that we won’t be bottlenecked by IO. The total network throughput for ClickMap and QueryMap (using a high estimate of 2 KB per entry):
-->

我们知道我们可以在一台机器上安装许多任务，但我们需要确保我们不会被 IO 瓶颈。ClickMap 和 QueryMap 的总网络吞吐量（使用每个条目 2 KB 的高估计值）：

<!-- English original
- (1.02 × 10<sup>6</sup> queries/sec) × (2 × 10<sup>3</sup> bytes) = 2.04 GB/sec = 16 Gbps
-->

- (1.02 × 10<sup>6</sup> 查询/秒) × (2 × 10<sup>3</sup> 字节) = 2.04 GB/秒 = 16 Gbps

<!-- English original
Throughput per task:
-->

每个任务的吞吐量：

<!-- English original
- 16 Gbps / 25,500 tasks = 80 KB/sec = 640 Kbps/task
-->

- 16 Gbps / 25,500 任务 = 80 kb/秒 = 640 kbps/任务

<!-- English original
Throughput per machine:
-->

每台机器吞吐量：

<!-- English original
- 408 tasks × 640 Kbps/task = 256 Mbps
-->

- 408 任务 × 640 kbps/任务 = 256 Mbps

<!-- English original
Our combination of 157 MB memory and 640 Kbps per task is manageable. We need approximately 4 TB of RAM in each datacenter to host the sharded ClickMap and QueryMap. If we have 64 GB of RAM per machine, we can serve the data from just 64 machines, and will use only 25% of each machine’s network bandwidth.
-->

我们将 157 MB 内存和 640 kbps 的每项任务组合在一起是可管理的。每个数据中心需要大约 4 TB 的 RAM 来托管分片的 ClickMap 和 QueryMap。如果我们每台机器有 64 GB 的 RAM，我们只需提供来自 64 台机器的数据，并且将仅使用每台机器的 25% 的网络带宽。

<!-- English original
<a id="ref-evaluation-id00068"></a>
-->

<a id="ref-evaluation-id00068"></a>

<!-- English original
<a id="sec-18"></a>
-->

<a id="sec-18"></a>

<!-- English original
##### Evaluation
-->

##### 评估

<!-- English original
Now that we’ve designed a multidatacenter system, let’s review if the dataflow makes sense.<a id="ref-idm140087954705984"></a>
-->

现在我们已经设计了一个多数据中心系统，让我们回顾一下数据流是否有意义。<a id="ref-idm140087954705984"></a>

<!-- English original
[Figure 12-4](#ref-multidatacenter_design) shows the entire system design. You can see how each search query and ad click is communicated to the servers, and how the logs are collected and pushed into each component.
-->

[图 12-4](#ref-multidatacenter_design) 显示了整个系统设计。你可以查看如何将每个搜索查询和广告点击与服务器进行沟通，以及如何收集日志并将其推送到每个组件中。

<!-- English original
We can check this system against our requirements:
-->

我们可以根据我们的要求检查这个系统：

<!-- English original
**10,000 ad clicks per second**
-->

**每秒 10,000 个广告点击量**

<!-- English original
The LogJoiner can scale horizontally to process all log clicks, and store the result in the ClickMap.
-->

LogJoiner 可以水平扩展以处理所有日志点击，并将结果存储在 ClickMap 中。

<!-- English original
**500,000 search queries per second**
-->

**每秒 500,000 个搜索查询**

<!-- English original
The QueryStore and QueryMap have been designed to handle storing a full day of data at this rate.
-->

QueryStore 和 QueryMap 旨在以此速率处理存储一整天的数据。

<!-- English original
**99.9% of dashboard queries complete in &lt; 1 second**
-->

**99.9% 的仪表盘查询在不到 1 秒内完成**

<!-- English original
The CTR dashboard fetches data from QueryMap and ClickMap, which are keyed by `ad_id`, making this transaction fast and simple.
-->

CTR 仪表盘从 QueryMap 和 ClickMap 中获取数据，这些数据由 `ad_id` 键入，使交易变得快速和简单。

<!-- English original
**99.9% of the time, the CTR data displayed is less than 5 minutes old**
-->

**99.9% 的时间，显示的 CTR 数据不到 5 分钟**

<!-- English original
Each component is designed to scale horizontally, meaning that if the pipeline is too slow, adding more machines will decrease the end-to-end pipeline latency.
-->

每个组件都设计为水平扩展，这意味着如果流水线太慢，添加更多机器将减少端到端流水线的延迟。

<!-- English original
We believe this system architecture scales to meet our requirements for throughput, performance, and <a id="ref-idm140087954693920"></a><a id="ref-idm140087954695120"></a>reliability.<a id="ref-idm140087954691856"></a><a id="ref-idm140087954690400"></a>
-->

我们相信这个系统架构能够满足我们对吞吐量、性能和<a id="ref-idm140087954693920"></a><a id="ref-idm140087954695120"></a>可靠性的要求。<a id="ref-idm140087954691856"></a><a id="ref-idm140087954690400"></a>

<!-- English original
<a id="ref-multidatacenter_design"></a>
-->

<a id="ref-multidatacenter_design"></a>

<!-- English original
![Multidatacenter design](assets/tsrw_1204.png)
-->

![多数据中心设计](assets/tsrw_1204.png)

<!-- English original
<em>Figure 12-4. Multidatacenter design</em>
-->

<em>图 12-4　多数据中心设计</em>

<!-- English original
<a id="ref-conclusion-id00069"></a>
-->

<a id="ref-conclusion-id00069"></a>

<!-- English original
<a id="sec-19"></a>
-->

<a id="sec-19"></a>

<!-- English original
## Conclusion
-->

## 结语

<!-- English original
NALSD describes the iterative process of system design that Google uses for production systems. By breaking down software into logical components and placing these components into a production ecosystem with reliable infrastructure, we arrive at systems that provide reasonable and appropriate targets for data consistency, system availability, and resource efficiency. The practice of NALSD allows us to improve our design without starting anew for each iteration. While various design iterations presented in this chapter satisfied our original problem statement, each iteration revealed new requirements, which we could meet by extending our previous work.
-->

NALSD 描述了 Google 用于生产系统的系统设计迭代过程。通过将软件分解成逻辑组件并将这些组件放入具有可靠基础设施的生产生态系统中，我们得出了为数据一致性、系统可用性和资源效率提供合理和适当目标的系统。NALSD 的实践使我们能够在每次迭代重新开始的情况下改进我们的设计。虽然本章中介绍的各种设计迭代满足了我们最初的问题陈述，但每次迭代都揭示了新的要求，我们可以通过扩展我们以前的工作来满足这些要求。

<!-- English original
Throughout this process, we separated software components based on how we expected the system to grow. This strategy allowed us to scale different parts of the system independently and removed dependencies on single pieces of hardware or single instances of software, thereby producing a more reliable system.
-->

在整个过程中，我们根据我们期望系统的增长方式对软件组件进行了分隔。这种策略使我们能够独立地扩展系统的不同部分，并消除对单个硬件或软件实例的依赖，从而产生更可靠的系统。

<!-- English original
Throughout the design process, we continued to<a id="ref-idm140087954677344"></a> improve upon each iteration by asking the four key NALSD questions:
-->

在整个设计过程中，我们通过询问四个关键的 NALSD 问题继续 <a id="ref-idm140087954677344"></a> 改进每次迭代：

<!-- English original
**Is it possible?**
-->

**莫非?**

<!-- English original
Can we build it without “magic”?
-->

我们可以在没有“魔法”的情况下构建它吗？

<!-- English original
**Can we do better?**
-->

**我们能做得更好吗？**

<!-- English original
Is it as simple as we can reasonably make it?
-->

是不是我们可以合理地做到这一点？

<!-- English original
**Is it feasible?**
-->

**可行吗?**

<!-- English original
Does it fit within our practical constraints (budget, time, etc.)?
-->

它是否符合我们的实际限制（预算、时间等）？

<!-- English original
**Is it resilient?**
-->

**它有韧性吗？**

<!-- English original
Will it survive occasional but inevitable disruptions?
-->

它会在偶尔但不可避免的破坏中幸存下来吗？

<!-- English original
NALSD is a learned skill. As with any skill, you need to practice it regularly to maintain your proficiency. Google’s experience has shown that the ability to reason from an abstract requirement to a concrete approximation of resources is critical to building healthy and long-lived systems.<a id="ref-idm140087954674608"></a>
-->

NALSD 是一种学会的技能。与任何技能一样，你需要定期练习以保持熟练程度。Google 的经验表明，从抽象需求推理到对资源的具体近似的推理能力对于构建健康和长寿的系统至关重要。<a id="ref-idm140087954674608"></a>

<!-- English original
## Notes
-->

## 注释

<!-- English original
<a id="ref-ch12fn1"></a><sup>[1](#ref-ch12fn1-marker)</sup> Fay Chang et al., “Bigtable: A Distributed Storage System for Structured Data,” <em>ACM Transactions on Computer Systems (TOCS)</em> 26, no. 2 (2008), [<em>http://bit.ly/2J22BZv</em>](http://bit.ly/2J22BZv).
-->

<a id="ref-ch12fn1"></a><sup>[1](#ref-ch12fn1-marker)</sup> Fay Chang 等人，“Bigtable：结构化数据的分布式存储系统”，<em>ACM 交易在计算机系统（TOCS）</em> 26，第 2 (2008), [<em>http://bit.ly/2J22BZv</em>](http://bit.ly/2J22BZv)。

<!-- English original
<a id="ref-ch12fn2"></a><sup>[2](#ref-ch12fn2-marker)</sup> This section is based on Rajagopal Ananthanarayanan et al., “Photon: Fault-tolerant and Scalable Joining of Continuous Data Streams,” in SIGMOD ’13: <em>Proceedings of the 2013 ACM SIGMOD International Conference on Management of Data</em> (New York: ACM, 2013), [<em>https://sreworkbook.page.link/ZD5a</em>](https://sreworkbook.page.link/ZD5a).
-->

<a id="ref-ch12fn2"></a><sup>[2](#ref-ch12fn2-marker)</sup> 本节基于 Rajagopal Ananthanarayanan 等人，“光子：连续数据流的容错和可扩展连接”，在 Sigmod '13：<em>2013 年 ACM sigmod 的过程中国际数据管理会议</em>（纽约：ACM，2013），[<em>https://sreworkbook.page.link/ZD5a</em>](https://sreworkbook.page.link/ZD5a)。
