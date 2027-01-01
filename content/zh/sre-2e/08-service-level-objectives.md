{
  "title": "第 8 章　服务等级目标",
  "heading": "第 8 章　服务等级目标",
  "weight": 18,
  "translationKey": "sre-2e/08-service-level-objectives",
  "original": false,
  "math": true,
  "previous": "08-00-part-iii-situational-awareness-and-continuous-preparedness",
  "following": "09-observability-and-monitoring"
}

> **机器翻译**：本页为机器翻译初稿，部分内容已校订。 [参与人工审校](https://github.com/YAPDS/sre_guide/issues/18)

<!-- English original
# Chapter 8. Service Level Objectives
-->


<!-- English original
<a id="ref-ch08"></a>
-->

<a id="ref-ch08"></a>

<!-- English original
*By Alex Bramley, Brett Beekley, Chris Jones, David Huska, Derek Remund, Ethan Truong, Faraz Khan, Jose Andrade, Micah Lerner, Niall Richard Murphy, Parker Roth, and Yuri Grinshteyn<br> with Carmela Quinito*
-->

*作者：Alex Bramley、Brett Beekley、Chris Jones、David Huska、Derek Remund、Ethan Truong、Faraz Khan、Jose Andrade、Micah Lerner、Niall Richard Murphy、Parker Roth、Yuri Grinshteyn<br>协作者：Carmela Quinito*

<!-- English original
The first edition of *Site Reliability Engineering* did much to popularize the SLO framework and kick-start its adoption across the wider computer industry. Others promptly took the baton and ran with it, producing a wide array of introductory, intermediate, and advanced material in almost every form imaginable. This reflects the continuing need for effective models at all levels of experience to help people understand the behavior of the systems they’re responsible for, the level of service they should provide to users, how much effort is justified to achieve it, and what to do when those expectations aren’t met. As we were writing this edition, SLOs remained the most frequently queried topic in the online version of the first edition.
-->

*《站点可靠性工程》* 第一版在普及 SLO 框架、推动整个计算机行业采用这一框架方面发挥了重要作用。其他人很快接过接力棒，制作了从入门到进阶再到高级的大量资料，形式几乎无所不包。这反映出，无论经验深浅，人们始终需要有效的模型来理解自己负责的系统如何运行、应该向用户提供怎样的服务水平、为此值得投入多少精力，以及未达到预期时该怎么办。在撰写第二版时，SLO 仍是第一版在线版中搜索频率最高的主题。

<!-- English original
The challenge for this chapter is that the market for introductions is already well served, but much of the more advanced material does not make sense without a basic understanding of SLO concepts. Therefore, we’ll start with a brief overview before turning our attention to the following topics, which were either not covered or only briefly addressed the first time around:

- Pitfalls in SLO adoption
- Critical user journeys
- Subordinate SLOs
- SLOs for B2B businesses (and per-customer SLOs)
- Implicit SLOs
- Client-side SLOs
- SLO tooling
- Detecting (and prioritizing) violations across a large field of SLOs
- Weaknesses of the SLO model and some suggestions for how to deal with them
-->

撰写本章的难点在于，市面上已经有充足的入门材料，但要理解许多进阶内容，又需要先掌握 SLO 的基本概念。因此，本章先做简短概述，然后重点讨论第一版没有涉及或只略作介绍的以下主题：

- 采用 SLO 时的常见误区
- 关键用户路径
- 从属 SLO
- 企业对企业（B2B）业务的 SLO，以及每个客户的 SLO
- 隐式 SLO
- 客户侧 SLO
- SLO 工具
- 在大量 SLO 中发现未达标的情况，并确定处理的优先级
- SLO 模型的局限及应对建议

<!-- English original
Readers familiar with SLOs might want to skip the following section, but thanks to this expanded focus, we’re confident that just about every reader will find *something* here to assist them in their SLO journey.
-->

熟悉 SLO 的读者可以跳过下一节。考虑到本章拓展了讨论范围，我们相信几乎每位读者都能从中找到*一些*有助于自己实践 SLO 的内容。

<!-- English original
<a id="sec-1"></a>
-->

<a id="sec-1"></a>

<!-- English original
## The Basics of SLOs
-->

## SLO 基础

<!-- English original
SLO is, of course, an acronym<a id="ref-slos"></a> for service level objective, but the term is also used to refer to a broader framework for understanding system behavior and determining how to respond to it.<sup><a id="ref-id1546-marker"></a>[1](#ref-id1546)</sup> It has both technical and organizational components. The widespread popularity of SLOs is partly due to the simplicity of the base underlying technical model, though as we’ll see, there is a large amount of nuance and variation. That said, in many cases the organizational components are just as important, if not more so.
-->

SLO 当然是服务等级目标的缩写<a id="ref-slos"></a>，但该词也被用来指一个更广泛的框架，用以理解系统行为并确定如何应对它。 <sup><a id="ref-id1546-marker"></a>[1](#ref-id1546)</sup> 它既有技术部分也有组织部分。之所以普遍受欢迎 SLO，部分原因是基础技术模型简单，尽管如此，在许多情况下，组织组成部分同样重要，甚至更为重要。

<!-- English original
Let’s start with a few definitions:
-->

让我们先从几个定义开始：

<!-- English original
**Metric**
-->

**量子**

<!-- English original
A typically numerical measurement of some aspect of system behavior.
-->

典型的系统行为的某些方面的数字测量。

<!-- English original
A common<a id="ref-id1547"></a> example is `http_responses_total_count`. Every time the system responds to a web request, that metric gets incremented. These days, most common pieces of (for example) server software running in a cloud environment come by default with some low-level metrics, but it’s absolutely possible to synthesize them if you need some that are missing.
-->

一个常见的<a id="ref-id1547"></a>例子就是`http_responses_total_count`。系统每次响应网络请求，都会增加该度量。如今，在云层环境中运行的服务器软件（例如）的多数常见部分都是默认的，带有一些低级的度量衡，但是如果需要一些缺失的度量衡，则绝对有可能合成它们。

<!-- English original
**Service level indicator (SLI)**
-->

**服务等级指标 (SLI)**

<!-- English original
A quantifiable measure of service performance.
-->

服务业绩的量化衡量。

<!-- English original
SLIs combine<a id="ref-id1549"></a> metrics into a higher-level construct that tells you how a service is performing. The art of creating good SLIs lies in choosing the right metrics and transforming them in a way that accurately represents the users’ experience of a service. In general, we recommend expressing them as the ratio of two numbers: the number of good events divided by the count of total events. Continuing with the previous example, if we were to calculate `http_responses_200_count` / `http_responses_total_count`, we would have an SLI. We’d probably name it something like `http_success_ratio` or `http_availability`, but naming is often highly domain-specific.
-->

SLI 将<a id="ref-id1549"></a> 度量衡结合到一个更高层次的构造中，可以告诉你某项服务是如何执行的。创造好 SLI 的艺术在于选择正确的衡量标准，并以准确反映用户服务经验的方式加以转化。总的来说，我们建议把它们作为两个数字的比例：好事件的数量除以总事件的数。继续前一个例子，如果我们要计算`http_responses_200_count`/`http_responses_total_count`，我们就会有一个 SLI。也有可能取名`http_success_ratio`或`http_availability`，

<!-- English original
**Service level objective (SLO)**
-->

**服务等级目标 (SLO)**

<!-- English original
A target for an SLI.
-->

目标为一 SLI。

<!-- English original
An SLO combines one or more SLIs with a target. If you express your SLIs as previously recommended—a ratio—your SLO targets will generally be somewhere just short of 100%, for example 99.9%, or “three nines.” Numbers ending in 9 or 5 are very common in this context. SLOs invariably have a time or measurement window associated with them, so you might have an SLO of 99.9% per hour, day, 30 days, 90 days, and so on. (We note that lifetime SLOs are not practical, but we have seen year-long SLOs.)
-->

An SLO 将一个或多个 SLI 与目标结合。如果你按照先前的建议表达你的 SLI——一个比率——你的 SLO 目标一般会差百分之百，例如 99.9%，或者“三个九 ”。以 9 或 5 结尾的数字在这方面非常常见。SLO 总是有一个时间或测量窗口与之相关，因此你可能拥有 SLO 每小时 99.9%，日，30 天，90 天等。（我们注意到寿命 SLO 是不切实际的，但我们已经看到长达 SLO 年。）

<!-- English original
**Service level agreement (SLA)**
-->

**服务等级协议 (SLA)**

<!-- English original
An agreement for what happens when the target isn’t met.
-->

以达成目标后如何应对的协议。

<!-- English original
Targets, by <a id="ref-id1551"></a><a id="ref-id1552"></a>nature, are not always met. An SLA is an agreement between the provider of a service and a consumer of that service, specifying what happens when an SLO violation occurs. (In general, this takes the form of a financial penalty for the service provider, in favor of the service consumer.)
-->

目标，由<a id="ref-id1551"></a><a id="ref-id1552"></a>自然，并非总能达到。一项 SLA 是服务提供方与该服务消费者之间的一项协议，其中具体说明了发生 SLO 项违约时会发生什么情况。（一般而言，这表现为对服务提供方的经济处罚，有利于服务消费者。）

<!-- English original
**Error budget**
-->

**错误预算**

<!-- English original
The allowable limit of service unreliability.
-->

允许的服务限制不可靠。

<!-- English original
An error <a id="ref-id1553"></a><a id="ref-id1554"></a>budget is the gap between perfect (100%) reliability and your service’s SLO target. It represents the maximum amount of unreliability or errors a service may accumulate over a measurement window before triggering a shift in engineering focus to address the breach of the internal target. For example, if your availability SLO is 99.9% over a 30-day window, your error budget permits up to 0.1% of failed requests, or 43.2 minutes of downtime, during that period.
-->

错误<a id="ref-id1553"></a><a id="ref-id1554"></a>预算是完美（100%）可靠性与您服务的 SLO 目标之间的差距。它代表了在启动工程重点转移以解决内部目标被违反之前，服务可能在测量窗口上累积的不可靠性或错误的最大数量。例如，如果您可用性 SLO 在一个 30 天的窗口中为 99.9%，那么您错误预算 允许在那个期间最多达到失败请求的 0.1%，或者 43.2 分钟的停机时间。

<!-- English original
**Burn rate**
-->

**错误预算消耗速率**

<!-- English original
How quickly a service consumes its error budget.
-->

服务消耗其多少错误预算。

<!-- English original
A burn rate of 1 <a id="ref-id1555"></a>means the budget will last exactly as long as you expect it to (the week, or month, or whatever measurement window over which it’s defined), while a higher burn rate means you’ll run out faster than you expect. Using the burn rate for SLO alerting makes it possible to move away from noisy, arbitrary thresholds and instead alert on the true severity of an incident.<sup><a id="ref-id1556-marker"></a>[2](#ref-id1556)</sup>
-->

错误预算消耗速率为 1<a id="ref-id1555"></a>，意味着预算会维持得与你所期望的一样长（一周、月份或任何它所定义的测量窗口），而更高的错误预算消耗速率意味着你耗尽的速度会比预期的要快。使用错误预算消耗速率为 SLO 告警，可以摆脱吵闹，任意的阈值，转而从事件的真实严重程度上告警. <sup><a id="ref-id1556-marker"></a>[2](#ref-id1556)</sup>

<!-- English original
**Critical user journey (CUJ)**
-->

**关键用户路径 （CUJ）**

<!-- English original
A series of <a id="ref-id1557"></a>steps a user takes with a service to accomplish some task that’s important to them.
-->

用户会采取一系列<a id="ref-id1557"></a>步骤，

<!-- English original
Distinct from single service SLIs or SLOs, CUJs generally involve multiple underlying calls to different services and/or computations, even though it looks like just one thing to the user (for example, logging in). Measuring service performance on CUJs is usually a better way to understand how users are actually experiencing that service.
-->

与单项服务 SLI 或 SLO，CUJs 一般涉及多个基础呼叫不同的服务和（或）计算，尽管对用户来说这看起来只是一件事（例如登录）。测量 CUJs 上的服务性能通常是一个更好的方法来理解用户如何实际体验到这种服务。

<!-- English original
All of this might make it seem as though SLOs are an overwhelmingly technical, or even technocratic, exercise. Actually, one of the best things about SLOs is the organizational component. SLOs are a way for the business side and the technical side to talk to each other about the service they’re offering, how it works, and, crucially, what customers should experience from that service. An equally important component is agreeing on what should be done to ensure that experience actually happens. (See [Chapter 7](07-SRE-Engagement-Models.md#ref-ch07) for more on this.)
-->

这一切可能让它看起来像 SLO 是一个压倒性的技术，甚至技术官僚的练习。实际上，SLO 最好的一个方面是组织成分。SLO 是商业界和技术界互相谈论他们所提供的服务、服务的运作方式以及关键是顾客应该从服务中体验到什么。同样重要的一环是商定应如何确保实际发生经验。（关于这一点，详见[第 7 章](07-sre-engagement-models.md#ref-ch07)）。

<!-- English original
In addition, it’s important for everyone to understand why the target is not 100% and what trade-offs are involved in tightening or loosening it (more on this later in the chapter). There are many ways that this can be achieved, but the key point, somewhat paradoxically, is that it is not *engineering* that decides. Instead, a cross-functional group including representatives from business, product, engineering, and operations should come together to discuss it, with the group as a whole, or the business in general, making the decision. This is because SLOs are closely tied to the customer experience—and often informed by CUJs—and therefore have direct business implications. As a result, the business must understand those implications and be prepared to act on them.
-->

以及收紧或放松目标（在本章后面更进一步）所涉及的权衡。有许多方法可以实现这一点，但关键点，有些矛盾的是，不是*工程学*决定的。相反，由企业、产品、工程和业务代表组成的跨职能团队应共同讨论，由整个集团或整个企业共同作出决定。这是因为 SLO 与客户的经验密切相关——而且经常从 CUJs 得到信息——因此具有直接的商业影响。因此，企业必须了解这些影响，并准备就这些问题采取行动。

<!-- English original
Unsurprisingly, there’s a lot of variation in this part of the process. SLO-related decisions can be expressed in many ways: for example, the meeting could conclude with an agreement on “three nines for everything except cart checkout, which is four nines,” or “login and repository checkout is 99.95%, repo apply is 99.5%, and per-byte per-customer data is retrievable at 11 nines a year.” (Note that these 11 nines are not an availability SLO but a durability one!) Not all metrics or SLIs required for SLOs have to be fully implemented, or even exist yet, when these decisions are made. Usually there’s quite a bit of work to do at the start (especially for greenfield implementations). Generally, SLO adoption is a sustained and continual process, benefiting both from tuning the underlying implementation—metrics, SLI choices, etc.—and from regular feedback. We find it typically takes fewer than five high-level SLOs to adequately represent users’ reliability expectations for most services. This number remains practical for business use while still providing meaningful signals to the engineering team to constrain design choices and guide operations.<sup><a id="ref-id1558-marker"></a>[3](#ref-id1558)</sup>
-->

毫不奇怪，这个过程的这一部分有很多不同之处。SLO- 相关决定可以多种方式表达，举例来说，，会议结束时可就“除车厢停检之外的一切物品，三件九件”达成协议。，4 个 9，或“登录和寄存器的检查率为 99.95%，申请回购率为 99.5%。，和每字节的每个客户数据每年 11 个 9 个数据可以检索。” （注意这 11 个 9 个不是可用性 SLO 而是耐久性 1 个！）并非 SLO 所需的所有度量或 SLI 必须完全执行。，甚至还有，等他们决定的时候通常在开始时还有相当一部分工作要做（尤其是绿地执行）。一般而言，采用 SLO是一个持续和持续的过程，既得益于调整基本执行——衡量、SLI 选择等——又受益于定期反馈。我们发现，要充分代表大多数服务的用户的可靠性期望，通常需要不到 5 个高级别 SLO。这个数字对于商业用途来说仍然是实用的，同时仍然为工程团队提供有意义的信号，以限制设计选择和指导操作。 <sup><a id="ref-id1558-marker"></a>[3](#ref-id1558)</sup>

<!-- English original
<a id="sec-2"></a>
-->

<a id="sec-2"></a>

<!-- English original
### External Versus Internal
-->

### 对外目标与内部目标

<!-- English original
Most of what we just<a id="ref-id1559"></a> covered is about SLOs that are offered to users—i.e., externally facing. Internal SLOs are also hugely relevant to running good services, but two aspects are different. First, the SLOs are usually defined on smaller components of the customer journey. For example, a login/security service might have an SLO with an internal storage service for access to password data. Second, financial penalties are not typically offered internally because generally there’s not much point to reallocating funds between divisions of the same company. That doesn’t mean there can’t be consequences of some kind, of course. A common approach is providing a way for the violated party to make sure the violating party puts engineering effort toward fixing the problem. This often occurs at the expense of regular development work.
-->

我们只<a id="ref-id1559"></a> 报道的大部分内容是提供给用户的 SLO ，即外部面孔。内部 SLO 也与运行良好的服务有着巨大的关联，但两个方面是不同的。首先，SLO 通常在客户行程的较团队件上定义。例如，登录/安全服务可能有一个 SLO，有一个内部存储服务，用于访问密码数据。通常不会在内部进行罚款，因为一般说来，在同一家公司的分部之间重新分配资金没有多大意义。也并非没有某种后果。一种共同的办法就是为被侵犯方提供一种方法，确保被侵犯方将工程努力用于解决问题。这样做往往会损害正常的发展工作。

<!-- English original
<a id="sec-3"></a>
-->

<a id="sec-3"></a>

<!-- English original
### Selecting SLIs and Thresholds
-->

### 选择 SLI 和阈值

<!-- English original
A key part of<a id="ref-id1560"></a><a id="ref-id1561"></a> defining SLOs is how you select the SLIs and set the thresholds. We can’t treat this topic in the depth it deserves in the space available here, but we can give a few useful starting points.
-->

<a id="ref-id1560"></a> <a id="ref-id1561"></a> 定义 SLO 的关键部分是您如何选择 SLI 并设定阈值。我们不能在目前空间里深入讨论这个话题，

<!-- English original
We provide two sets of recommendations. The first offers foundational guidance on SLI selection to orient you in the wider space. The second presents more concrete implementations, which may be challenging for beginners to apply without understanding the supporting context. We include both so readers can navigate the material according to their experience level.
-->

我们提出两套建议。第一部分为 SLI 选择提供了基础指导，以引导您进入更广泛的空间。第二项是更具体的执行，初学者在不理解支持性背景的情况下适用可能具有挑战性。我们既包括读者，也能够根据他们的体验水平浏览材料。

<!-- English original
<a id="sec-4"></a>
-->

<a id="sec-4"></a>

<!-- English original
### Recommendations for Beginners
-->

### 给初学者的建议

<!-- English original
To begin, a one-sentence <a id="ref-slo_sli_recom"></a><a id="ref-sli_sel_rec"></a>summary of the initial approach to SLI selection might be something like “Pick the services associated with the most common or important things the user is trying to do, and choose SLIs based on the happy path of how those services work.” For example, let’s say the SLO is “users should be able to log in 99.9% of the time.” The simplest possible approach would be to find the entry point of the login service at your load balancer or frontend and check the overall return code. You’ll miss some detail about precisely what is causing failures, but it’s still a huge improvement over having no SLI at all. A more complex approach, which is beyond the scope of this discussion, would be to define SLIs for all the remote procedure calls or function calls involved in a successful login request (e.g., authentication, user state, and caching services) and then define the login SLO in terms of those SLIs.
-->

开始，一种一刑制的<a id="ref-slo_sli_recom"></a> <a id="ref-sli_sel_rec"></a>对 SLI 选择的最初方法的总结，可能类似于“选择用户试图从事的最常见或最重要的事情的服务。，并基于这些服务如何运作的幸福道路选择 SLI。”，假设 SLO 是“用户应该能够以 99.9 % 的时间登录 ”。最简单的方法是在您负载均衡 或前端找到登录服务的入口，并检查总体返回代码。却比没有 SLI 还大有进步。一个超出本次讨论范围的更为复杂的方法是定义 SLI，定义成功登录请求中涉及的所有远程程序调用或函数调用（如认证，用户状态，以及缓存服务），然后按照这些 SLI 定义登录 SLO。

<!-- English original
In addition to picking a set of <a id="ref-id1562"></a>metrics, you also have to pick some *thresholds*. We’ll consider two kinds here. The first is an availability threshold, which defines how consistently a given behavior must be delivered. The second is <a id="ref-id1563"></a><a id="ref-id1564"></a>a goodness threshold, which defines what constitutes acceptable behavior, such as the desirable service latency.
-->

除了选择一组<a id="ref-id1562"></a> 的度量衡，你还必须选择一些*阈值*。将考虑两种情况。第一个是可用性阈值，它定义了特定行为必须如何一致地交付。第二种是<a id="ref-id1563"></a><a id="ref-id1564"></a>一个善良的门槛，它定义了什么构成可接受的行为，如理想的服务延迟。

<!-- English original
Availability thresholds are typically expressed in nines (e.g., 99.9%). Briefly stated, the meaningful choice here is often understood to be what side of 99.9% you want to be on: 99% is relaxed, and 99.99% is demanding. Most people end up around 99.9% (and a smaller proportion at 99.95%). If you are looking for a number to select thoughtlessly, 99.9% is not a terrible choice to start with, though we are unable to recommend thoughtless selection in general.
-->

可用性 阈值一般以九（如 99.9%）表示。简言之，这里有意义的选择往往被理解为你想站在 99.9%的那一面：99%的选手放松了，99.99%的选手要求要求放松。大多数人最终占 99.9%左右（而比例较小，为 99.95%）。如果你想用数字来选择，99.9%并不是一个可怕的选择，尽管我们无法建议一般的不考虑的选择。

<!-- English original
A key activity of threshold selection involves *goodness* thresholds, and in particular *latency.* It turns<a id="ref-id1565"></a><a id="ref-id1566"></a> out that how slow a service is affects both how much and how happily people use it. A great reference here is [WPOstats.com](http://WPOstats.com), which lists a large number of studies looking at web performance and user behavior. Frontend engineers are extremely aware of this kind of thing, but sadly they are not often the people actually constructing SLOs.
-->

门槛选择的关键活动涉及*不错*阈值，特别是*延迟.*它转动<a id="ref-id1565"></a><a id="ref-id1566"></a>，一个服务的速度如何影响服务使用的程度和人们的快乐程度。这里的参考文献有[WPOstats.com](http://WPOstats.com)，其中列举了大量研究网页表现和用户行为。前方工程师对此类事情极为了解，但可悲的是，他们并非经常是实际建造的人 SLO。

<!-- English original
We recommend starting with a latency SLI (with, of course, a corresponding latency SLO) for your service(s), since neither monitoring nor acting on latency problems does your users a disservice. If you’re just getting started, two useful reference points are that 100 ms feels instantaneous to most people, while anything above 1,000 ms tends to feel quite slow and clunky. It’s possible to get way more precise about abandonment rates, but if you have literally nothing, these are not terrible places to start. One nuance that bears mentioning here is how these SLOs are constructed. A latency SLO is defined by the percentage of requests that meet the latency threshold—e.g., 99% of requests completing in less than 100 ms—not by the latency threshold itself. In other words, you follow the standard SLO pattern of dividing requests into “good” and “total” buckets and then measuring the proportion of good requests.
-->

我们建议从延迟 SLI 开始（当然，对于您服务来说，有一个相应的延迟 SLO），因为对于延迟问题，无论是监控还是行动，你的用户都不会造成不良服务。多数人觉得 100 毫秒是瞬间的感觉，而超过 1000 毫秒的事物往往会觉得相当缓慢和阴沉。放弃率可能更加精确，但如果你什么都没有，这里值得一提的一个细微之处是这些 SLO 是如何构建的。A 延迟 SLO 的定义是符合延迟阈值的请求的百分比——例如，99%的请求在不到 100ms 的情况下完成——而不是延迟阈值本身。换言之，你遵循标准 SLO 将请求分为“好”和“总”桶，然后衡量好请求的比例。

<!-- English original
Another generic approach—though it has significant downsides and is really meant to be used only when you’re experimenting—is to look at the performance of the existing system and codify that into SLOs. The advantage of this is that you know your existing practices are sufficient to deliver this level of performance, because they have been. However, this is an advantage for your organization, not for your users. There are many disadvantages, chief among them that you can rationalize yourself into believing existing service levels are okay simply because they happen to reflect today’s performance. This also means you avoid having the discussion about what the levels should *actually* be, which is the major organizational benefit of approaching the SLO question in the first place.
-->

另一种通用方法——虽然它有重大的缺点，而且实际上只打算用于试验时——是审视现有系统的绩效，并将其编纂为 SLO。这样做的好处在于你知道你现有的做法足以达到这种水平，因为这些做法已经取得了效果。但是，这对你的组织来说是优势，对用户来说不是优势。有许多缺点，其中最主要的是，你可以合理认为现有的服务等级是好的，因为这些水平恰好反映了今天的业绩。这也意味着你避免讨论级别应该是什么*其实*，这是首先接近 SLO 问题的主要组织利益。

<!-- English original
If you’re already familiar with the basics of SLI selection, [Table 8-1](#ref-ch08_table_01) provides some suggestions of SLI types and measurement approaches that are often appropriate for different <a id="ref-id1567"></a>system types.
-->

如果你已经熟悉 SLI 选择的基本原理，[表 8-1](#ref-ch08_table_01)会提供一些往往适合不同<a id="ref-id1567"></a>系统类型 SLI 类型和测量方法的建议。

<!-- English original
<a id="ref-ch08_table_01"></a>
-->

<a id="ref-ch08_table_01"></a>

<!-- English original
**Table 8-1. Common SLIs for different user interactions**

| **User interaction style** | **Suggested SLI types** | **Suggested measurement approaches** |
| --- | --- | --- |
| Request/response | Availability<br> Latency<br> Quality | % of valid requests served successfully.<br> % of valid requests served faster than a threshold.<br> % of valid requests served without degrading quality. |
| Batch/data processing | Coverage<br> Correctness<br> Freshness<br> Throughput | % of valid inputs processed successfully.<br> % of valid inputs producing correct output.<br> % of valid outputs produced more recently than a threshold.<br> % of time the rate of processing inputs is above a threshold. |
| Storage | Throughput<br> Latency<br> Durability | % of time read or write rates are above a threshold.<br> % of valid reads or writes completing faster than a threshold.<br> % of valid reads returning the correct (previously stored) data. |
-->

**表 8-1. 不同用户互动的共同 SLI**

| **用户交互样式** | **建议 SLI 类型** | **建议的衡量办法** |
| --- | --- | --- |
| 请求/答复 | 可用性 <br> 延迟 <br> 质量 | % 有效请求得到成功满足。<br> % 有效请求得到的比门槛更快。<br> % 有效请求获得的不是质量下降。 |
| 批次/数据处理 | 覆盖 <br> 正确性 <br> 新鲜性 <br> 通量 | % 有效输入成功处理。 <br> % 有效输入输出正确。 <br> % 有效产出最近生产超过阈值。 <br> % 时间处理输入率高于阈值。 |
| 储存 | 透量 <br> 延迟 <br> 杜易性 | % 读取或写出的时间率高于阈值。<br> % 有效读取或写出完成的速度高于阈值。<br> % 有效读出返回正确（以前存储）的数据。 |

<!-- English original
Choosing from this simple “menu” can make it easier to decide which aspects of a user interaction to measure. Of course, we haven’t covered the full range of user interaction styles here, but some combination of the approaches in this table is probably a useful place to start. For example, a source code control system exercises aspects of all of them: low-latency interactivity is important for some interactions, freshness of repository data is critical, and storage underpins almost everything. However, it also has requirements for storage durability and commit persistence that, say, an ecommerce<a id="ref-id1568"></a><a id="ref-id1569"></a> checkout system does not.
-->

从这个简单的“菜单”中选择可以更容易地决定用户互动的哪些方面来衡量。当然，我们还没有涵盖所有用户互动风格，但本表中的一些组合方式可能是有用的起点。例如，一个源代码控制系统会操作它们所有部分的方面：低延迟交互对于一些交互很重要，存储器数据的新鲜度至关重要，存储几乎支撑了一切。然而，它还对存储耐久性提出了要求，并坚持一种不具有电子商务<a id="ref-id1568"></a><a id="ref-id1569"></a> 的检验系统。

<!-- English original
<a id="sec-5"></a>
-->

<a id="sec-5"></a>

<!-- English original
### Why Not 100%?
-->

### 为什么不设为 100%？

<!-- English original
Why don’t <a id="ref-slo_trgtprcnt"></a>people just pick 100% as the SLO target? Much has been written on this, but the short answer is the cost gradient—more reliability costs more, financially and temporally. Getting to 100% is very, very costly, and in practice you can’t achieve it anyway due to sources of marginal loss that are almost undetectable in normal operation but impossible to eliminate in principle (for example, [cosmic rays](https://oreil.ly/_B-_1)). Given that 100% availability cannot be guaranteed regardless of what you do, you inevitably have to choose a spot in the trade-off space.
-->

<a id="ref-slo_trgtprcnt"></a>为何不选 100%作为 SLO 目标？已经就此写了很多，但简短的答案是成本梯度——在财务和时间上，可靠性更高。达到 100%是非常非常昂贵的，实际上，由于边缘损失的来源几乎无法在正常操作中察觉到，但原则上无法消除（例如[宇宙射线](https://oreil.ly/_B-_1)），因此你无法实现。鉴于无论你做什么，100%可用性都无法保证，因此你不可避免地必须在权衡空间中选择一个位置。

<!-- English original
If not 100%, though, then what? The core of the self-reinforcing feedback loop that drives improvements in service reliability is the *error budget*. If being more reliable than the target provides only marginal increases in user satisfaction, then being comfortably above it permits the service to take more risks, such as deploying faster or performing A/B tests on small fractions of live traffic. Conversely, being well short of the goal is an indication that *too much* risk has been taken, and that a time of stability may be required to restore users’ trust in the service.
-->

如果不是 100%，那么会怎样？驱动服务可靠性改进的自强化反馈循环的核心是*错误预算*。如果比目标更可靠，用户满意度只会略有提高，那么在服务上方舒适地增加，使服务承担更多的风险，例如更快部署或对少量的直播流量进行 A/B 测试。相反，远远没有达到目标表明*太多了，你别管我* 已经承担了风险，可能需要一段稳定的时间来恢复用户对服务的信任。

<!-- English original
In an idealized world, then, an SLO represents the dividing line between two binary states: business as usual/developing new features when there is error budget to spare, and improving service reliability when there isn’t. Most real engineering organizations will instead vary the engineering effort dedicated to reliability work at specific points on a spectrum between these two extremes, as business priorities dictate. This scenario might look something like [Figure 8-1](#ref-ch08_fig01), where:

- A baseline effort of, say, 10–15%, is spent on reliability (e.g., pager rotation, weekly bug triage, etc.).
- When the remaining error budget drops below ~25%, the amount of engineering effort dedicated to maintaining service reliability quickly ramps up, reaching around 50% by the time the error budget is depleted.
- The effort plateaus at ~90% when the service is deep in the red.
-->

在一个理想化的世界里，SLO 代表两个二进制状态的分界线：在有错误预算可供使用时，一切照旧/开发新的特征，在没有服务可靠性时改进。多数真正的工程组织将改变在这两个极端之间的具体地点为可靠性而专门进行的工程工作，这是业务优先事项所决定的。可能看起来像[图 8-1](#ref-ch08_fig01)，

- 基线工作，比如 10–15%，是用于可靠性（例如传呼机旋转，每周对错误进行分解等）。
- 当其余的错误预算下降至~25%以下时，专门用于维护服务可靠性的工程努力量迅速上坡，到错误预算耗尽时达到 50%左右。
- 服务深处为红色时，努力高原为~90%。

<!-- English original
Please note that this scenario is an illustrative example, not a recommendation!
-->

请注意，这种设想方案是一个说明性的例子，而不是一项建议！

<!-- English original
<a id="ref-ch08_fig01"></a>
![A graph illustrating the balance between engineering time spent on reliability versus the remaining error budget, showing phases of "feature freeze," "increasing trade-offs," and "business as usual."](assets/sre2_0801.png)
-->

<a id="ref-ch08_fig01"></a>
![一张图表说明了在可靠性方面花费的工程时间与其余错误预算之间的平衡，显示了"特质冻结"，"不断加大的权衡"和"一切照旧"的阶段。](assets/sre2_0801.png)

<!-- English original
**Figure 8-1. Example of varying engineering effort depending on error budget**
-->

**图 8-1. 不同工程努力的不同实例 错误预算**

<!-- English original
One mechanism that neatly encapsulates this trade-off between feature work and reliability work is to tie evaluation of a service’s remaining error budget directly to the development cycle, a practice we’ve observed works well for many of our cloud customers. Consider Agile development’s idea of two-week sprints as an example: a quick glance during the retrospective at the service’s SLO performance can provide insight into how much work on reliability should be scheduled in the next sprint. The value of such an approach is that it aligns all parts of the organization around a common goal: providing a service that is *reliable enough* to meet the <a id="ref-id1570"></a>agreed-upon objective.
-->

将服务余下错误预算 的评价直接与开发周期挂钩，是我们观察到的很多云端客户都工作顺利的做法。将积极发展关于两周短跑的想法视为一个例子：在回顾服务 SLO 的绩效时，可以快速地看一看，了解在下一次短跑中应安排多少关于可靠性的工作。这种做法的价值在于它使本组织各部门围绕一个共同目标：提供*足够可靠*服务，以实现<a id="ref-id1570"></a>商定的目标。

<!-- English original
<a id="sec-6"></a>
-->

<a id="sec-6"></a>

<!-- English original
## Pitfalls and Remedies in SLO Adoption
-->

## 采用 SLO 的常见误区及应对方法

<!-- English original
We’ve written [elsewhere](https://sre.google/resources/practices-and-processes/art-of-slos) about the importance of support when implementing SLOs. Any project<a id="ref-slo_adptchlng"></a> that brings together all the key verticals in a business and entails making serious decisions about resource allocation shouldn’t be taken lightly. If internal support wavers, getting to the final destination can be delayed or even deferred indefinitely. This is true during both the planning and implementation phases.
-->

写道：[其他地方](https://sre.google/resources/practices-and-processes/art-of-slos)执行《公约》时支持的重要性 SLO。任何项目<a id="ref-slo_adptchlng"></a>包括企业中所有关键纵向因素，如果内部支持动摇，到达最终目的地可能会被延迟甚至无限期推迟。在规划和执行阶段都是如此。

<!-- English original
The key question to answer during the planning phase is why. Since most complex projects fall apart if they don’t have a clearly articulable purpose, it’s best if an SLO implementation project is tied to business objectives. For some sectors—finance, healthcare, retail—reliability improvements have an obvious positive effect, often felt on a day-by-day basis if not a second-by-second one. Companies in highly regulated industries often like having formal programs with targets, measurements, and so on that they can attach to organizational priorities everyone knows about. Sometimes you might even be in a position where a recent outage, or spate of outages, makes it easy to get the project going. “Never waste a good crisis,” as they say. Be warned, however: if the problems quiet down, so too, can the organizational momentum behind them. Another potential stumbling block is when an SLO adoption program is a firm organizational priority for every team, with milestones defined years out, but the rollout stalls on a particularly critical team or system where the effort is seen as a failure. Once SLOs become associated with a failed implementation on a critical team—perhaps due to a hastier or more haphazard rollout than usual—they can quickly acquire a reputation for failure. That association may be unfair, but it often persists regardless.
-->

规划阶段需要回答的关键问题是为什么。大部分复杂项目如果没有明显的可人化目的，就会崩溃，SLO 执行项目与业务目标挂钩。对于某些部门——金融、保健、零售——的可靠性改善显然具有积极的影响，即使不是二乘而后，也常常每天都有这种影响。高度监管行业的公司往往喜欢有正式的方案，并有目标、测量，等等，以便它们能把组织优先事项放在人人都知道的地方。有时你甚至可能处于一个近年服务中断，或者说一阵服务中断，使得项目容易进行的位置。”他们说过，“永远不要浪费一场好的危机”。然而，应警告：如果问题平静下来，那么问题背后的组织势头也能平静下来。另一个潜在的绊脚石是当一个 采用 SLO方案是每个团队的坚定的组织优先事项，里程碑被确定为多年，但推出的绊脚石却在被视为失败的特别重要的团队或系统中搁浅。一旦 SLO 与关键团队的失败执行有关——可能因为推出的仓促或更无序——他们就能很快获得失败的声誉。该协会可能不公平，但无论如何，它往往持续存在。

<!-- English original
Of course, these risks exist alongside other common organizational pitfalls, such as being overly failure-shy and hence not making progress. Our recommendation for all these situations is the same: take an iterative approach, capture and communicate your successes, and spread credit relentlessly. This may be hard within your current culture, but we believe these actions are at the root of success. Fear of failure and reluctance to address entrenched attitudes can be addressed through an emergent culture of innovation, championed by leaders and driven by practitioners. Sometimes the easiest thing to do is speak about this explicitly as a leader, giving your people clear permission to try something new.
-->

当然，这些风险与其他组织的常见错误一道存在，例如过于失败，因此没有取得进展。我们对所有这些情况的建议是一样的：采取反复的方法，抓住和传达你们的成功，并无情地传播信用。在你们目前的文化中，这可能很难做到，但我们认为这些行动是成功的根源。可以通过由领导人倡导和从业人员推动的新兴创新文化来解决对失败和不愿解决根深蒂固的态度的恐惧。有时候最容易的一件事是以领袖的身份明确谈论这件事让你的人民明白地尝试一些新的事物

<!-- English original
Even if teams embrace SLO adoption, the early challenges of SLI selection, target setting, or even simply identifying “good” and “bad” events may slow down the effort. This difficulty can prolong the initial dip in productivity (referred to as the [J-curve](https://oreil.ly/ieRlt)) and hinder progress if not addressed quickly. Fortunately, based on our experience, we can offer a few suggestions for avoiding common pitfalls in SLO adoption within larger organizations.
-->

即使团队接受 SLO 的通过，SLI 选择、设定目标、甚至简单地确定“好”和“坏”事件的早期挑战也可能减缓努力。这种困难可能延长生产力的初始下降（称为[J- 曲线](https://oreil.ly/ieRlt)），如果不迅速解决，就会阻碍进展。幸运的是，根据我们的经验，我们可以提出一些建议，避免在 SLO 大组织内通过时出现共同的陷阱。

<!-- English original
The first of <a id="ref-id1571"></a>these is that the program manager should have an explicit goal of making it easier for teams to start taking the key steps involved in implementing SLOs. This includes deciding what matters for the business in this particular system, looking at existing metrics, selecting SLIs, and measuring reliability. As with many things, the software aspect is often the easiest part; in many organizations, the software needed for SLO monitoring, alerting, and reporting (whether homegrown, custom, or commercial) is already available or easy to get hold of. If you’re doing any monitoring at all, you almost certainly already have much of this in place. Generally speaking, it’s the non-software aspects that are more difficult. Producing reusable templates, providing clearly written and widely accessible guidance, and making practitioners available to assist teams is always useful and will reduce confusion during implementation (see [Chapter 4](04-The-Cultural-Context-of-SRE.md#ref-ch04)).
-->

<a id="ref-id1571"></a>其中的第一个是，程序管理员应当有一个明确的目标，让团队开始采取参与执行的关键步骤 SLO。这包括决定该特定系统中的业务重要性，审视现有衡量标准，选择 SLI，以及衡量可靠性。与许多事情一样，软件方面往往是最容易的部分；在许多组织中，SLO 监控、告警和汇报（无论是本土、定制还是商业）所需的软件已经可以使用或易于使用。也几乎可以肯定，一般来说，非软件方面比较困难。制作可重复使用的模板，提供清晰的书面和广泛可获取的指导，并让从业人员协助团队，这些总是有用的，并将减少实施过程中的混乱（见[第 4 章](04-the-cultural-context-of-sre.md#ref-ch04)）。

<!-- English original
A key component of this is engineering support from SREs, where possible. Direct SRE support for teams facing challenges, or for business-critical services, can make it easier to adopt production SLOs. Mandates without enough resources to implement them are generally seen as burdens. SLO requirements that come with engineering assistance are far more welcome and generally more successful.
-->

其中的一个关键组成部分是来自 SRE 的工程支持，尽可能。直接 SRE 支持面临挑战的团队，或支持业务关键服务，可以更容易地采用生产 SLO。缺乏足够资源来执行这些任务，一般被视为负担。SLO 工程援助带来的要求更受欢迎，而且普遍更成功。

<!-- English original
Another pitfall can be the complexity around inter-service dependencies and extended hierarchies. These can make drafting the initial SLIs/SLOs seem intractable. One approach to make the task more manageable is the “eat from both ends” strategy: start with SLOs focused on the end user *and* SLOs for the most commonly used core system components. Teams typically feel more comfortable adopting SLOs within their own domains, so you start with the narrower scope and work toward the middle, negotiating boundaries and targets along the way.
-->

另一个陷阱可能是服务间依赖性和扩展等级的复杂性。这使得最初的 SLI/SLO 的起草显得难以为继。使任务更易于管理的一种方法是“从两端吃”战略：从 SLO 开始，侧重于最常用的核心系统组件的最终用户*财务报告和已审计财务报表*SLO。团队通常会觉得在自己的领域内更舒服地通过 SLO，所以你们从范围更窄开始，努力在中途，谈判边界和前进过程中的目标。

<!-- English original
Sometimes, there’s a “chicken and egg” effect. This happens when teams lack the telemetry for the SLO effort, and in order to produce that telemetry they need to understand what services they need to observe. Frameworks like *RED*, which assesses the performance of user-facing services by observing Request rate, Error rate, and Duration, and *USE*, which monitors the health of underlying hardware resources by observing their Utilization, Saturation, and Errors, can give you a place to start. However, we recommend cheerfully discarding these if and when product teams identify better metrics based on a deeper understanding of user reliability needs.
-->

也有些时候，这发生在团队缺乏遥测 SLO 努力时，为了制作这种遥测，他们需要了解需要观察哪些服务。框架如*RED*，通过观察请求率，误差率，和持续时间来评估用户的变换服务性能，以及*USE*，通过观察其利用，饱和度，和误差来监控基础硬件资源的健康，可以给你一个开始的地方。然而，我们建议，如果产品团队根据对用户可靠性需要的更深入了解，确定更好的衡量标准，就应欣然放弃这些指标。

<!-- English original
Finally, on implementation: like most things, iteration time on SLI/SLO design typically reduces significantly after you’ve done it a few times, and once the organizational muscle for rapid observability development is trained, it tends to get used <a id="ref-id1572"></a>continually and be a benefit to more or less everybody.
-->

最后，关于实施：与大多数事情一样，在 SLI/SLO 上重复的时间通常在完成几次之后会大大减少，一旦组织用于快速可观测性发展的肌肉得到训练，它往往会不断被使用<a id="ref-id1572"></a>，并成为对每个人的多少好处。

<!-- English original
In the next sections, we’ll explore some more advanced SLO topics.
-->

接下来的章节，我们将探讨一些更先进的 SLO 主题。

<!-- English original
<a id="sec-7"></a>
-->

<a id="sec-7"></a>

<!-- English original
## Critical User Journeys
-->

## 关键用户路径

<!-- English original
CUJs extend <a id="ref-id1573"></a><a id="ref-id1574"></a>the concept of SLOs in the user experience domain by helping define the workflows that matter most to end users. The basic idea is that when a user interacts with a product, they are effectively making “journeys” to do the things they want to do with the software. Login, checkout, and search are examples in an ecommerce context. Some of these journeys are more important than others (hence “critical”), but the key thing is that they must be defined from the user’s point of view.
-->

CUJs 扩展<a id="ref-id1573"></a> <a id="ref-id1574"></a>用户体验域中 SLO 的概念，帮助定义对终端用户最为重要的工作流程。基本的想法是，当用户与产品互动时，他们正在有效地制作“旅程”，以做他们想做的东西。登录、检查和搜索是电子商务背景下的例子。其中一些旅程比其他旅程更重要（因此 " 关键 " ），但关键是必须从用户的角度来界定。

<!-- English original
One way the SLO process can go wrong is if it’s driven completely or almost completely by SREs with primary responsibility for backend systems, which is a very common situation for SREs. As a result, the SLOs chosen will reflect primarily backend concerns, leading to a strong focus on, say, storage latency for subsystem X, end-to-end ingestion time for the recommendation pipeline, and so on. This is fine so far as it goes, but it’s a siloed, not a holistic, approach, and it misses a crucial aspect of truly being user-focused: that it’s always a cross-cutting effort involving multiple systems. To provide meaningful SLOs that work reliably and enable the business to succeed, the frontend, backend, and every intermediate layer must be considered together. The absence of frontend SLOs is a characteristic flaw of an SLO process driven exclusively by SREs.
-->

其中一个方式 SLO 过程可能出错，是由 SRE 驱动的，由 SRE 负起后端系统的主要责任。因此，所选的 SLO 将主要反映后端的担忧，导致强烈关注，比如，子系统 X 的存储延迟，推荐管道的端到端摄入时间等。这一点虽然如此，但其实是好的，但这是一个孤立的方法，而不是整体的方法，它忽略了真正以用户为中心的一个关键方面：它总是涉及多个系统的交叉努力。为了提供有意义的 SLO，可靠地工作，并使企业成功，必须把前端，后端和每一个中间层一起考虑。前端 SLO 的缺失是 SLO 过程的一个特征缺陷，完全由 SRE 驱动。

<!-- English original
An SLO for a CUJ is defined in terms of the overall success and performance of that journey. For example, you might define an “Add to cart” availability SLO of 99.9%, as measured by tracing successful requests through the frontend. This user-centric approach provides a much more accurate measure of <a id="ref-id1575"></a>reliability as experienced by the user and helps to focus engineering efforts on what matters most. Another key practice is supplementing the usual backend traffic measurement with client-side SLIs and associated instrumentation (see [“Client-Side SLOs”](#ref-ch08_client_side_slos)) and using synthetic monitoring (i.e., “fake” requests) to exercise the entire CUJ. The latter is particularly important: if your fake request only does the equivalent of a `GET /`, you are testing only a subset of the things that matter in the CUJ. You need to fully test the entire code path.

> **Case Study: Catching Breakages with User-Centric SLOs**
>
> Google uses an [access proxy](https://oreil.ly/c1qsQ) to enforce zero-trust security policies by proxying every internal request for every employee across the world. Historically, it had a single, service-centric 99.99% availability SLO using an SLI based on a synthetic probe that made an HTTP request to a static backend. A combination of SLO-based and internal monitoring caught most outages; in several outages, however, users encountered issues as monitoring and SLOs erroneously stayed green. The access proxy supports many request protocols and destination types, and postmortems revealed that several of these use cases were small enough that a complete breakage was not significant enough for either the SLO-based or internal-monitoring alerting to fire.
>
> To remediate this issue, we switched to a user-centric model of performance measurement. We defined individual CUJs as each combination of protocol and destination type, then built synthetic monitoring for each CUJ to serve as new user-centric SLIs. At the time of writing, SLO-based alerting has caught every significant access proxy outage since.
-->

SLO 对 CUJ 的定义是该旅程的整体成功和表现。例如，您可以将“添加推车”可用性 SLO 定义为 99.9%，通过前端跟踪成功请求来衡量。这种以用户为中心的方法为用户体验的可靠性提供了更准确的<a id="ref-id1575"></a>测量标准，并有助于工程工作将重点集中在最重要的方面。另一种关键做法是用客户端 SLI 和相关仪器（见[“冷却-Side SLO ”](#ref-ch08_client_side_slos)）来补充通常的后端流量测量，并利用合成监控（即“假”请求）来进行整个 CUJ。后者特别重要：如果你的假请求只相当于`GET /`，那么你只是在测试 CUJ 中重要的事物的子集。你需要测试整个代码路径。

> **案例研究：用用户-儿童学来抓断裂 SLO**
>
> Google 使用一个[访问代理](https://oreil.ly/c1qsQ)，通过代理全球每个员工的每一个内部请求来强制实施零信任安全政策。历史上，它有一个单一的，以服务为中心的 99.99% 可用性 SLO 使用基于合成探测器的 SLI ，向静态后端提出了 HTTP 请求。多数情况下，基于 SLO-和内部监控的组合服务中断；然而，在几个服务中断中，用户遇到监控问题，SLO 错误地保持绿色。访问代理支持许多请求协议和目的地类型，事后复盘透露，其中几件使用案例都小到完全断裂不足以使基于 SLO-或内部监控告警发布。
>
> 为了补救这个问题，我们改用以用户为中心的业绩计量模式。我们定义个人 CUJs 为协议和目的地类型的每一组合，然后为每个 CUJ 构建合成监控，以作为新的以用户为中心的 SLI。在撰写时，SLO-基于告警已经捕捉到每个显著的接入代理服务中断，此后。

<!-- English original
<a id="sec-8"></a>
-->

<a id="sec-8"></a>

<!-- English original
## Per-Customer SLOs
-->

## 每个客户的 SLO

<!-- English original
Traditionally, SLO best <a id="ref-slo_percust"></a><a id="ref-percustslo"></a>practices have advised against highly granular, per-customer monitoring, particularly in business-to-consumer (B2C) environments where you might have millions or even billions of users. There have been two reasons for this: first, one of the original motivations for SLOs is the ability to discard information you decide is unimportant, so as to preserve your organization’s attention and the user experience; second, the sheer volume of users has often made it impractical to monitor each customer’s individual experience. Given that, product-wide CUJ-based SLOs, combined with service-wide metrics and alerts, have usually been regarded as sufficient.
-->

传统上，SLO 最佳<a id="ref-slo_percust"></a> <a id="ref-percustslo"></a> 做法建议不要高度颗粒化，按客户进行监控，特别是在企业对消费者（B2C）环境中，因为那里可能有数百万甚至数十亿用户。原因有两个：第一，SLO 的最初动机之一是你决定的信息被丢弃的能力不重要，这样可以保持你的组织的关注和用户体验；第二，用户的庞大数量往往使得监控每个客户的个人体验不切实际。鉴于这一点，通常认为基于全产品 CUJ-的 SLO，加上全服务度量衡和告警，就足够了。

<!-- English original
While SLOs have proved useful across multiple domains, their expanding application has highlighted a new challenge: the need to define nuanced metrics that treat subsets of a measured population differently. This is most sharply relevant when the importance of customers adheres to a [Pareto distribution](https://oreil.ly/fefn7). In this model, a small percentage of customers can account for a significant portion of revenue, or pose substantial reputational risk. For instance, in enterprise contexts a single customer might represent a double-digit percentage of your company’s revenue. When such critical relationships exist, continuing to treat all customers identically becomes an untenable luxury—failures for these customers might not trigger a broad, product-wide SLO alert but still cause them pain and hurt their business.
-->

虽然 SLO 已证明在多个领域都是有益的，但它们的扩大应用突出了新的挑战：需要界定细微的度量标准，对所计量的人口的子集给予不同的对待。当客户遵守[帕雷托分布](https://oreil.ly/fefn7)时，这一点最为重要。在这个模式中，一小部分的客户可以占收入的相当一部分，或者构成很大的声誉风险。例如，在企业中，单一客户可能代表您公司收入的两位数百分比。当存在这种关键关系时，继续对所有客户一视同仁就成为无法维持的奢侈品——对这些客户来说，失败可能不会引发广泛、全产品 SLO 告警，但仍会给他们带来痛苦和伤害。

<!-- English original
As a result, organizations have a choice to make: either support their most valuable customers, accepting the increased cost, overhead, and complexity, or rely on existing mechanisms and accept their limitations.<sup><a id="ref-id1576-marker"></a>[4](#ref-id1576)</sup> In our opinion, this evolution of monitoring strategies is a journey that B2B providers should consider, and it’s one that Google Cloud has already embarked upon. Our experience indicates that operationalizing per-customer SLOs for even a small percentage of your most critical customers can be worth it, but it requires ongoing maintenance and regular reevaluation of whether the high operational cost is worth the results.
-->

因此，各组织可以做出选择：要么支持其最有价值的客户，接受增加的成本、间接费用和复杂性，要么依靠现有机制并接受其局限性。<sup><a id="ref-id1576-marker"></a>[4](#ref-id1576)</sup> 我们认为，监控战略的这种演变是 B2B 提供者应当考虑的旅程，而 Google Cloud 已经开始了。我们的经验表明，每个客户的 SLO 的操作甚至对少数最关键的客户来说都是值得的，但需要不断维护，并定期重新评估高昂的运营成本是否值得取得结果。

<!-- English original
Definitionally, per-customer SLOs are the same as ordinary SLOs; it’s just that you maintain (and vary) them on a per-customer basis. In some cases, you can implement this using tags with the customer name on the same underlying metric. In others, you may need separately named metrics or even entirely different metric groups that exist only for a given customer—though of course that creates some scaling <a id="ref-id1577"></a><a id="ref-id1578"></a>difficulties as the number of customers grows.
-->

定义上，每个客户的 SLO 与普通 SLO 相同；只是你按每个客户维持（并更改）它们。在某些情况下，您可以使用同一基本度量上带有客户名的标记来实施此功能。在另一些情况下，你可能需要单独命名的计量标准，甚至完全不同的计量标准组，这些计量标准组只针对某一客户，当然，随着客户数量的增加，这会造成一定的分级<a id="ref-id1577"></a><a id="ref-id1578"></a> 困难。

<!-- English original
<a id="sec-9"></a>
-->

<a id="sec-9"></a>

<!-- English original
### The Motivation for Per-Customer Reliability
-->

### 为什么要衡量单个客户体验到的可靠性

<!-- English original
Per-customer SLOs, and <a id="ref-slo_percustben"></a><a id="ref-percustsloben"></a>their associated monitoring, yield many benefits. One particularly useful one is proactive incident detection. Prior to per-customer SLOs, if a customer didn’t detect their own issue, the business- or service-wide SLOs almost certainly wouldn’t either (because SLOs, by design, discard failure information not reaching a certain threshold). But with per-customer SLOs, a service provider can sometimes be in the happy position of being able to alert a customer to a problem before they notice it. At Google Cloud, this proactive approach, primarily utilizing <a id="ref-id1579"></a><a id="ref-id1580"></a><a id="ref-id1581"></a>customer-centric alerting, has led to numerous instances of early incident detection and mitigation, often before customers formally reported the issue. (Never forget the huge value of communicating early and often with your customers!) Consider that aggregating signals makes it impossible to distinguish if an average error budget burn rate of 10 comes from a single customer with a burn rate of 10; or one customer at 100 and nine customers at 0; or 20 customers all experiencing a burn rate of 10. This limitation means that even severe “practical outages” for a top customer could go unnoticed in broader service-wide metrics.
-->

每个客户的 SLO，以及<a id="ref-slo_percustben"></a>，<a id="ref-percustsloben"></a>他们相关的监控，产生许多好处。一个特别有用的问题是主动发现事件。而在每个客户的 SLO 之前，如果客户没有发现自己的问题，那么整个企业或服务 SLO 几乎肯定也不会（因为 SLO 通过设计，丢弃故障信息，达不到一定的门槛）。但随着每个客户的 SLO，服务商有时可以处于一个快乐的地位，在发现问题之前，能够告警让客户面对问题。Google Cloud，积极的做法，主要使用 <a id="ref-id1579"></a><a id="ref-id1580"></a><a id="ref-id1581"></a> 以客户为中心的告警，导致发生许多早期发现和减轻事件，（永远不要忘记早点和经常与客户沟通的巨大价值！） 考虑汇总信号使得无法区分平均错误预算消耗速率 10 来自一个错误预算消耗速率 10 的单一客户。，或一名客户 100，九名客户 0，或 20 个客户都经历错误预算消耗速率 10。这一限制意味着，对于一个顶级客户来说，即使是严重的“实践服务中断”也可能在更广泛的服务范围衡量标准中不被注意。

<!-- English original
Additionally, a (timely) per-customer alert enables faster communication and mitigation. Instead of starting from a general alert that overall performance has some problem, and having to investigate across a potentially much wider field of possibilities, a per-customer SLO violation gives you a much better place to start. At Google Cloud, before the customer notifies us, the alert has already made us aware of the workload being impacted, which helps us quickly narrow down the contributing factors. Immediate notification is sent to the relevant teams allowing for faster mobilization of support, SRE, or product development on-call teams. This facilitates improved, more tailored communication with the affected customer. Additionally, shared understanding of the problem space accelerates troubleshooting and resolution.
-->

此外，（及时）按客户计告警，可以更快地进行沟通和缓解。而不是从一个将军告警开始，总体表现有一些问题，必须调查一个可能涉及范围更广的可能性领域，一个每个客户的 SLO 的违反行为会给你一个更好的开始地点。Google Cloud，在顾客通知我们之前，告警已经让我们意识到受到的影响的工作量，这帮助我们迅速缩小了促成因素。立即通知有关团队，以便更快地调动支持 SRE，或产品开发值班团队。这有利于改善与受影响客户的交流，使其更符合需要。此外，对问题空间的共同理解加快了解决问题和解决问题的速度。

<!-- English original
Finally, per-customer SLOs allow for additional care on workloads the customer has deemed critical. Instead of relying solely on aggregated service-wide metrics, which might mask single-customer outages, this approach targets the specific workloads and SLOs that matter most to individual top customers. This granularity enables teams to identify and respond to practical outages that disproportionately affect a high-value customer, even if the overall service appears to be operating within SLO for the broader user base.
-->

最后，每个客户的 SLO 允许对客户认为至关重要的工作量进行额外照顾。这种办法不仅依靠整个服务范围的总的衡量标准，这可能掩盖单一客户服务中断，而是针对具体工作量，SLO 对个别主要客户而言最为重要。这种颗粒性使团队能够识别并应对对高价值客户影响过大的实际服务中断，即使整体服务似乎在 SLO 范围内为更广泛的用户群运作。

<!-- English original
<a id="sec-10"></a>
-->

<a id="sec-10"></a>

<!-- English original
### How to Implement Per-Customer SLOs
-->

### 如何为单个客户实施 SLO

<!-- English original
Implementing granular, <a id="ref-slo_percustimp"></a><a id="ref-percustsloimp"></a>per-customer SLOs typically involves deliberate choices regarding coverage, thresholds, and alerting mechanisms, for both efficiency and manageable operational burdens.<sup><a id="ref-id1582-marker"></a>[5](#ref-id1582)</sup> We provide a few best practices here.
-->

实施颗粒法，<a id="ref-slo_percustimp"></a><a id="ref-percustsloimp"></a> 每个客户的 SLO 通常涉及在覆盖面、阈值和告警机制方面作出周密的选择，既要提高效率，又要承担可管理的业务负担。<sup><a id="ref-id1582-marker"></a>[5](#ref-id1582)</sup> 我们在此提供一些最佳做法。

<!-- English original
<a id="sec-11"></a>
-->

<a id="sec-11"></a>

<!-- English original
#### Scope: Selecting workloads and SLIs
-->

#### 范围：选择工作负载与 SLI

<!-- English original
Avoid measuring all SLIs for every customer. Instead:
-->

避免为每个客户测量全部 SLI。取而代之的是：

<!-- English original
**Focus on importance**
-->

**重视重要性**

<!-- English original
Prioritize monitoring and alerting coverage for the customer’s critical workloads. Ideally, the customer tells you what is most important. This focus often requires maintaining a central repository of customer metadata (see [“Operationalizing Per-Customer SLOs”](#ref-ch08_operationalizing_per_customer_slos)) detailing the critical workloads and associated projects.
-->

优先监控客户的关键工作量，并告警 覆盖客户。最好由顾客告诉你最重要的是什么这一重点往往需要维持一个客户元数据中央存储库（见[“使每个客户投入运营 SLO”](#ref-ch08_operationalizing_per_customer_slos)），详细列出关键的工作量和相关项目。

<!-- English original
**Use deemed/proxy SLIs**
-->

**考虑使用/代用 SLI**

<!-- English original
If you can’t get the customer to tell you what’s most important (or perhaps there isn’t a single answer internally), you may have to guess. Select existing SLIs that are deemed a good representation of the customer’s user experience for that workload, or at least that are not a bad proxy. Industry peers often have been there before you and may have useful ideas that can be recycled in your case.
-->

可能要猜一下。可能你无法让顾客告诉你最重要的（或也许内部没有单一的答案），选择现有的 SLI，这些可以被视为很好地反映客户的用户体验，从而完成这一工作量，或者至少不是一种坏的代名词。行业同行在你们之前经常有，可能也有有用的想法，可以回收用在你们身上。

<!-- English original
**The exception**
-->

**例外**

<!-- English original
While ideally the focus is on curated critical data, if you can’t get the data you need from the customer, you may just have to monitor their workload. Useful signals include what projects they spend time on, what has the most support tickets logged against it, and what gets the most traffic. See [“Operationalizing Per-Customer SLOs”](#ref-ch08_operationalizing_per_customer_slos) for more details.
-->

最好关注整理关键数据，如果你无法从客户那里获得所需数据，你可能只需要监视他们的工作量。有用的信号包括他们花时间的项目，记录的票最多，以及流量最多。详情见[“使每个客户投入运营 SLO”](#ref-ch08_operationalizing_per_customer_slos)。

<!-- English original
<a id="sec-12"></a>
-->

<a id="sec-12"></a>

<!-- English original
#### SLO thresholds and burn rate
-->

#### SLO 阈值与错误预算消耗速率

<!-- English original
For alerting noise to be manageable at all, we must define alerts that reflect when a customer’s workload is truly down, rather than just slightly degraded. There are a few ways to determine this:
-->

若要告警 噪音得到控制，我们必须界定告警，以反映客户工作量真正下降而不是只是略有下降。确定这一点有几种方法：

<!-- English original
**Custom thresholds**
-->

**自定义阈值**

<!-- English original
Per-customer SLOs may require manually tuned thresholds, though of course this contributes to the maintenance burden. You can use generic thresholds to start with, but custom tuning is often necessary for high-value customers.
-->

每个客户的 SLO 可能要求手动调制阈值，尽管这当然会加重维护负担。可以使用通用阈值作为开头，但定制调谐对高价值客户来说往往是必要的。

<!-- English original
**Leveraging burn rate**
-->

**利用错误预算消耗速率**

<!-- English original
Burn rates are typically used for alerting. This can be done in the per-customer SLO case too, with the minor caveat that the customers need to be big or generate enough signal for statistically typical small variations not to <a id="ref-id1583"></a><a id="ref-id1584"></a>create too much burn rate alerting noise.
-->

错误预算消耗速率一般用于告警。在每个客户的 SLO 的情况下也可以做到这一点，但小提示是客户需要大或者产生足够的信号，以便统计上典型的小变化不会产生<a id="ref-id1583"></a><a id="ref-id1584"></a>产生过多的错误预算消耗速率告警噪声。

<!-- English original
<a id="ref-ch08_operationalizing_per_customer_slos"></a>
-->

<a id="ref-ch08_operationalizing_per_customer_slos"></a>

<!-- English original
<a id="sec-13"></a>
-->

<a id="sec-13"></a>

<!-- English original
### Operationalizing Per-Customer SLOs
-->

### 将单个客户的 SLO 用于日常运维

<!-- English original
Operationalizing <a id="ref-id1585"></a><a id="ref-id1586"></a>per-customer SLOs requires careful management across several domains. First, a robust system for managing workload information is essential, typically involving a central repository of customer metadata, critical workloads, and resources for prioritization—you have to know what the customer is running in order to have a good-quality SLO for it. A generic model-based approach might be good enough if curated data is unavailable. Second, handling sensitive data correctly is critical, since per-customer monitoring can expose personally identifiable information (PII) and proprietary data. Monitoring systems must ensure compliance by using protections like anonymized identifiers. Third, maintaining alert fidelity is crucial since alerts quickly become stale or noisy due to individual customer workload changes; high-quality, actionable alerts are necessary to avoid toil. Fourth, tying per-customer SLOs to consequences differs from internal error budget policies. When a per-customer SLO is violated, the service provider should avoid interfering with the customer’s internal business decisions—the response should rely on negotiation and relationship management.
-->

操作<a id="ref-id1585"></a><a id="ref-id1586"></a> 每个客户的 SLO 需要在若干领域进行认真的管理。首先，必须有一个健全的工作量信息管理系统，通常包括客户元数据、关键工作量和确定优先次序的资源的中央储存库，你必须知道客户在运行什么，才能有高质量的 SLO。如果无法提供整理数据，则基于模型的通用方法可能就足够了。第二，正确处理敏感数据至关重要，因为每个客户的监控可以暴露个人可识别的信息（PII）和专有数据。监控系统必须利用匿名识别码等保护手段，确保合规。第三，保持告警忠诚至关重要，因为告警由于个别客户工作量的变化而迅速变得僵化或吵闹；高质量，可操作告警是避免琐务的必要条件。第四，将每个客户的 SLO 与后果与内部错误预算政策不同。当每个客户的 SLO 被违反时，服务供应商应避免干扰客户的内部商业决定——反应应依赖于谈判和关系管理。

<!-- English original
Additional challenges include data granularity, latency of metric availability, securing customer engagement, and ensuring organizational alignment with executive support. Long-term sustainability demands continuous investment in tooling and automation.
-->

其他挑战包括：数据颗粒性，延迟 度量 可用性，确保客户参与，确保组织与行政支助保持一致。长期可持续性要求在工具和自动化方面不断投资。

<!-- English original
<a id="ref-ch08_implicit_slos"></a>
-->

<a id="ref-ch08_implicit_slos"></a>

<!-- English original
<a id="sec-14"></a>
-->

<a id="sec-14"></a>

<!-- English original
## Implicit SLOs
-->

## 隐式 SLO

<!-- English original
SLOs, as you know <a id="ref-slo_impimp"></a><a id="ref-ompslo_imp"></a>by now, have a dual nature: they are both organizational and technical. We’ve spent a lot of time talking about the technical aspects, but just as much as you use failure counts and worry about error budgets and exhaustion rates and so on, you are also using SLOs to *signal* to various audiences about your service.
-->

SLO，你们知道<a id="ref-slo_impimp"></a><a id="ref-ompslo_imp"></a>，现在具有双重性质：它们既组织又技术。我们花了很多时间谈论技术问题，错误预算和疲劳率等等，您也使用 SLO 改为：*信号*向不同观众介绍你的服务

<!-- English original
Like most human communications, these signals can be confused or misunderstood. For example, teams may think that a demanding SLO means a service is important, and because their service is important (of course), it must have a demanding SLO.
-->

和大多数人类通信一样，这些信号也可能被混淆或误解。例如，团队可能认为要求 SLO 意味着服务很重要，而由于其服务很重要（当然），它必须有一个要求 SLO。

<!-- English original
However, there’s one kind of signaling and one kind of audience where the communication is actually very hard to misinterpret. That communication is *the service level you’ve been offering already*, and the audience is *the existing users of the service*.
-->

也有一种听众，传播方式很难被误解。交流是*您已经提供的服务级别*，观众是*服务的现有用户*。

<!-- English original
Think of it from the point of view of your own experience with computers. When you use something—an API, a web service, or an app—you build in your mind an idea of how useful and reliable it is, and you modify your behavior accordingly. If it never fails, you probably use it every time you want something the service provides. If it’s powerful or generally applicable enough, you probably even use it over other services that aren’t as reliable.
-->

从你自己在计算机方面的经验的角度来思考。当你使用某种东西——一个 API，一个网络服务，或者一个应用——你脑中就形成了一个想法，即它是多么有用和可靠，你相应修改你的行为。如果它从未失败，你可能每次想要服务提供的东西时都会使用它。如果它足够强大或普遍适用，你甚至可能用它来代替其他不那么可靠的服务。

<!-- English original
The historical performance of your service is what we call the *implicit SLO*. People, over time, come to expect that what you’ve been doing previously will continue into the future. The danger is when you change your behavior and violate people’s expectations.
-->

服务的历史表现是我们称之为*隐式 SLO*。人们开始期待你以前所做的一切会持续到未来。危险在于改变行为，

<!-- English original
Let’s think about the simplest case. If you implement SLOs for something previously unblighted by measurement, and your implicit and explicit SLOs end up at the same level, no one gets upset because no one can tell the difference. Your users are receiving the same level of service as before; maybe the actual performance turns up in some org-wide report whereas it didn’t previously, but otherwise the universe is mostly unperturbed.
-->

更是更简单。如果你执行 SLO 对于以前没有被测量所破坏的东西，而你的隐含和明示 SLO 最终处于同一水平，没有人会因为没有人能分辨区别而感到不快。用户得到的服务等级与以前相同； 可能实际表现出现在一些全奥尔格报告，而以前没有，但否则宇宙大多没有扰动。

<!-- English original
It’s when things change, in *either* direction, that life can get tricky.
-->

事情变了，*或一个*方向，生活会变得棘手。

<!-- English original
Let’s consider another example, where you’ve been delivering two nines and all of a sudden it’s decided that you’ll now do five nines. That’s an inherently implausible change, but let’s say you accomplish it. Certainly, some users will be happier as a result—but strangely, you also stand a decent chance of annoying others. Why? Well, let’s say you have some service consumers who made the two nines work by building a set of infrastructure around the service so it worked for their use case—caching, fancy error handling, lots of retries, a close relationship with customer service, and so on. Thanks to the new performance level, all of that gets used about a thousand times less—but it’s roughly as costly to run and maintain, removing it would take effort, and implementing it in the first place was arguably a waste. This is even worse if the transition happens without communicating it’s happening in advance.
-->

也决定现在要做五件九件。改变是天生不可思议的，也有机会让其他用户感到烦恼。为什么？假设你有一些服务消费者，他们通过在服务周围建立一套基础设施，来完成这二个九点的工作，这样它就为他们的工作效劳了，包括寻找、花哨的错误处理、大量的复读、与客户服务的密切关系等等。再加上新的性能水平，所有这一切都比现在少了一千倍，但运行和维护成本大致相同，移除它需要努力，如果过渡发生时没有事先通知，情况就更糟了。

<!-- English original
In essence, whenever the cost profile changes sharply *in either direction*, users may legitimately feel unfairly treated, and when it changes gradually, they may still feel left out. There is also a relationship with the [Jevons paradox](https://oreil.ly/H81tN) in economics here; it states, in essence, that if you make something more efficient to use, people will use more of it, and that usually consumes the resource buffer you thought you’d create by making it more efficient. In the SLO/online service world, if you make something significantly more reliable, your downstream users may well decide that your increased reliability means they’ll consume way more of your service than they were previously, which could have a destabilizing effect.
-->

本质上，每当成本配置发生剧烈变化*无论是哪一个方向*，用户可能合法地感到受到不公平的待遇，当它逐渐改变时，他们可能仍然感到被排除在外。经济学中也存在与[捷冯斯悖论](https://oreil.ly/H81tN)的关系；它本质上说，如果你使某种东西更有效率使用，人们就会使用更多的东西，而通常消耗你认为通过提高它的效率而创造的资源缓冲。进 SLO 网络服务界，如果你能让某些东西更加可靠，你的下游用户很可能决定，你可靠性的提高意味着他们会消耗你比以前更多的服务，

<!-- English original
However, it’s the converse case that really annoys people: a significant relaxation of the observed performance. You were at five nines, you had to do some cost-cutting or reprioritization, and now you’re at (say) three nines. Even if you smoothly manage the transition—which is unlikely—if you fail 100× more often than you did previously, people are going to notice. They might feel they have to build additional infrastructure to make your new SLO levels tolerable, and that you’re effectively passing the consequences of your cost-saving efforts on to them. They’re right.
-->

也让人们感到很烦恼：观察的成绩明显放松。也不得不削减成本或重新确定重点，即使你顺利地处理过渡问题，这不太可能，如果你比以前更频繁地失败 100x，人们也会注意到。他们可能觉得他们必须建造更多的基础设施来制造新的 SLO 以及你正在有效地将你节省成本的努力的后果传给他们。也说得没错。

<!-- English original
This idea of violated expectations is key to understanding the shock, and in some cases outrage, that accompanied the publication of the [Chubby story in the first edition of this book](https://sre.google/sre-book/service-level-objectives). Chubby was a very important service and had a high SLO, which was generally exceeded. But SRE deliberately took actions to implement regular controlled outages in order to keep the reliability “at SLO” rather than exceeding it. As we’ve discussed, if you give people an implicit SLO of X, it doesn’t really matter if you say it’s not X; it’s behaving like it’s X, and that’s what they’ll remember. (It should be noted that the “at SLO” project was very successful in preventing barnacle-style accumulated and hidden dependencies that would have added reliability friction to production services as a whole.)
-->

这种违背期望的想法是理解冲击的关键，在某些情况下，是伴随"[这本书第一版的胖子故事](https://sre.google/sre-book/service-level-objectives)"的出版而来的愤怒。胖子是一个非常重要的服务，并且拥有很高 SLO，这被普遍超越。但 SRE 故意采取行动实施常规控制服务中断，以保持可靠性"在 SLO"而不是超过。正如我们所讨论的，如果你给人们一个 X 的隐式 SLO，那么如果你说它不是 X，它就真的不重要；它的行为就像它 X，这就是他们会记得的。（应当指出，“at SLO”项目非常成功地防止了谷仓式的积累和隐藏依赖，这本来会给整个生产服务增加可靠性摩擦。）

<!-- English original
Another way to think of implicit SLOs relates to a former Googler, [Hyrum Wright](https://www.hyrumwright.org), and [his eponymous law](https://www.hyrumslaw.com):

> **Hyrum’s law:** With a <a id="ref-id1587"></a><a id="ref-id1588"></a>sufficient number of users of an API, it does not matter what you promise in the contract: all observable behaviors of your system will be depended on by somebody.
-->

另一种认为隐式 SLO 的方法与前谷歌家[Hyrum Wright](https://www.hyrumwright.org)和[他的名词法则](https://www.hyrumslaw.com)有关：

> **赫鲁姆的法律：** 拥有<a id="ref-id1587"></a><a id="ref-id1588"></a>个 API 的足够用户数量，这与你在合同中的承诺无关：你系统的所有可观察行为都将由某人来决定。

<!-- English original
We’d like to discuss a corollary from<a id="ref-id1589"></a> Alex Hidalgo, a noted SLO expert:

> **Hidalgo’s corollary to Hyrum’s law:** It turns <a id="ref-id1590"></a>out that the reliability level is also an observable behavior of the system.
-->

Alex Hidalgo（<a id="ref-id1589"></a> Alex Hidalgo）是一位知名的 SLO 专家，

> **依达尔戈对海伦律法的推论：** 它使<a id="ref-id1590"></a>出乎意料，可靠性水平也是系统可观察到的行为。

<!-- English original
So, over time, people come to depend on your implicit SLO, and the *more* implicit you are about it, the worse it is when you have to change it. Be careful about this. The antidote to implicitness is explicitness. Overcommunicate, particularly during transitions, and pay regular attention to how actual performance and the SLO are being perceived, and you’re likely to get through without too much difficulty.<sup><a id="ref-id1591-marker"></a>[6](#ref-id1591)</sup> But if your organization finds communication distasteful, implicit SLOs are likely to be serious booby traps for <a id="ref-id1592"></a><a id="ref-id1593"></a>both you and your customers.
-->

因此，随着时间的推移，人们会来依赖你的隐式 SLO，*更多* 隐含的你对此，当你必须改变它时，情况会更糟。小心点解脱隐性是显性。过度传播，特别是在过渡期间，并经常关注实际表现和 SLO 是如何被感知的，而你很可能不会遇到太多困难。<sup><a id="ref-id1591-marker"></a>[6](#ref-id1591)</sup> 但如果你的组织发现沟通令人厌恶，暗含 SLO 很可能是<a id="ref-id1592"></a><a id="ref-id1593"></a>你和你的客户的严重诱杀陷阱。

<!-- English original
<a id="ref-ch08_client_side_slos"></a>
-->

<a id="ref-ch08_client_side_slos"></a>

<!-- English original
<a id="sec-15"></a>
-->

<a id="sec-15"></a>

<!-- English original
## Client-Side SLOs
-->

## 客户侧 SLO

<!-- English original
Another update to the <a id="ref-id1594"></a><a id="ref-id1595"></a>classic SLO model is client-side SLOs. These are a class of SLOs that are defined on SLIs sourced from clients (also known as end user devices, or applications on those devices; for example, the Google Maps application on a user’s phone). These SLIs capture important health signals not visible to backend telemetry, such as application crashes, network connectivity drops, rendering issues, and broken user flows. For more information about how to develop these SLIs, see [“Client-Side Telemetry”](09-Observability-and-Monitoring.md#ref-ch09_client_side_telemetry) and [“Customer-Centric Monitoring”](09-Observability-and-Monitoring.md#ref-ch09_customer_centric_monitoring).
-->

<a id="ref-id1594"></a> <a id="ref-id1595"></a>经典 SLO 模式的另一更新是客户侧 SLO。这些是 SLO 的一类，定义于来自客户端的 SLI（也称为终端用户设备，或这些设备上的应用程序；例如用户手机上的 Google 地图应用程序）。这些 SLI 捕捉到后端遥测无法看到的重要健康信号，如应用程序崩溃，网络连接下降，渲染问题，以及用户流量中断。关于如何开发这些 SLI 的更多信息，见[“光线-单边遥测”](09-observability-and-monitoring.md#ref-ch09_client_side_telemetry)和[“海关-儿童监控”](09-observability-and-monitoring.md#ref-ch09_customer_centric_monitoring)。

<!-- English original
Assuming you have the basics of client-side telemetry in place, turning that telemetry into accurate and actionable SLIs requires addressing the following additional challenges.
-->

假设你具备了客户端遥测的基本原理，那么将遥测转换成准确和可操作性 SLI，就需要解决以下额外的挑战。

<!-- English original
<a id="sec-16"></a>
-->

<a id="sec-16"></a>

<!-- English original
### Complex Instrumentation
-->

### 复杂的监测埋点

<!-- English original
Large chains or <a id="ref-id1596"></a><a id="ref-id1597"></a>cascades of asynchronous events, which are common in client-side programming, make it particularly difficult to reason about what’s going on. Given that the standard backend/server-side approach doesn’t easily translate to this context, a different approach is required.
-->

大连锁或<a id="ref-id1596"></a><a id="ref-id1597"></a>同步事件的级联，在客户端编程中很常见，使得对正在发生的事情特别难以解释。需要一种不同的方法。

<!-- English original
One potential solution is to use an instrumentation model that requires explicitly instrumenting the start and end of interactions, enabling you to understand the percentage of those interactions that reach a definitive end state (success or failure). If application code fails to capture an error path, causing instrumentation to not terminate an active interaction, this omission would manifest as reduced interaction “completeness.” Establishing an explicit policy for instrumentation quality assures stakeholders that reported performance numbers are reliable and accurately represent the overall user experience.
-->

一个潜在的解决方案是使用一个仪器模型，它要求明确将相互作用的始末用仪器，使你能够了解这些相互作用达到确定结束状态（成败）的百分比。如果应用程序代码无法捕捉出一个错误路径，导致仪器不终止主动交互，那么这一省略将表现为交互力下降的“完成性 ”。制定明确的仪器质量政策可以保证利益相关方 所报的性能数字是可靠的，准确反映总体用户体验。

<!-- English original
<a id="sec-17"></a>
-->

<a id="sec-17"></a>

<!-- English original
### High Noise Floor
-->

### 背景噪声过高

<!-- English original
A significant <a id="ref-slo_clsd_nfc"></a><a id="ref-csslo_nfc"></a>challenge when defining SLOs is the presence of a high noise floor—the baseline level of unavoidable <a id="ref-err_csslo"></a>errors or disruptions in a system. This noise level is particularly problematic in client-side metrics, where network failures and the inherent unreliability of older or lower-tier devices can drastically inflate observed error rates. While server-side operations can often achieve a near-zero error state, in practice this state is not observed on the client side. This fundamental divergence between client and server expectations profoundly impacts the concept of error budgets. For classical server-side SLOs, where the noise floor is minimal, most of the error budget is typically consumed during genuine outages. However, for client-side SLOs, a substantial portion of the error budget is allocated to these expected background errors, which are a constant presence. This discrepancy often necessitates very loose SLOs, expressed with fewer nines of reliability, thereby invalidating common assumptions about how these SLOs should be used (such as for setting alert thresholds). Very loose SLOs can create a situation where it is impossible to trigger a paging fast burn alert.
-->

<a id="ref-slo_clsd_nfc"></a> <a id="ref-csslo_nfc"></a> 在定义 SLO 时面临的一个重大挑战是存在高噪音地板——一个系统中不可避免的<a id="ref-err_csslo"></a>错误或中断的基准水平。这种噪音水平在客户端的度量标准中尤其成问题，因为网络故障和旧的或低级设备的内在不可靠性可大幅提升观察到的误差率。虽然服务器侧操作往往可以实现近零的错误状态，但实际上客户端并没有观察到这种状态。客户端和服务器期望之间的这种根本差异深刻地影响了错误预算的概念。对于古典服务器侧 SLO，噪音地板最小，错误预算大多一般在真 服务中断 期间消耗。然而，对于客户侧 SLO，错误预算中很大一部分被分配到这些预期的背景错误，这些错误是常存在。这种差异往往需要非常松散 SLO，其表达可靠性为 9s，从而否定了关于这些 SLO 应如何使用的共同假设（例如用于设定告警阈值）。非常松 SLO 可能形成无法触发呼声快速燃烧告警的情况。

<!-- English original
An additional concern is that the normal response to elevated client-side errors—pushing a new version—is usually managed by the client-side device software provider, and it can often take much longer than any period relevant to two-nines SLOs or above. (Sometimes, a server-side intervention can buy you some time for the client-side push to happen.)
-->

另一个担心是，对于客户端错误升高的正常反应—— 推出新版本—— 通常由客户端设备软件提供商管理，并且它往往比任何与 2. 9s SLO 或以上相关的时期需要更长的时间。（有时，服务器端的干预可以为你购买一些时间，以便实现客户端的推力。）

<!-- English original
One potential solution is to eliminate or account for the noise. In certain services, the noise floor can exhibit significant variability, often stemming from customer- or query-specific performance characteristics or other system attributes. This variability introduces mix effects, where observed performance shifts are frequently a consequence of changes in traffic composition. For strategies to manage such variations, see [“Variation-Based Monitoring and Statistics”](09-Observability-and-Monitoring.md#ref-ch09_variation_based_monitoring_and_statistics).
-->

一个潜在的解决方案是消除或说明噪音。在某些服务中，噪音层可以表现出显著的变异性，这往往源于客户或查询特定的性能特征或其他系统属性。这种变化带来了混合效应，所观察到的性能变化往往是交通构成变化的结果。关于管理这种变化的战略，见[“基于变量的监控和统计”](09-observability-and-monitoring.md#ref-ch09_variation_based_monitoring_and_statistics)。

<!-- English original
However, should the<a id="ref-id1598"></a> noise floor prove relatively stable, let’s say at around a 5% error rate, it becomes feasible to factor this noise into the SLO definition through the *bad minute* model. In <a id="ref-id1599"></a>this approach, service performance is assessed in one-minute intervals. The SLO owner establishes a threshold for what constitutes a “bad” minute—for example, more than a 6% error rate—and the SLO budget is then set as the permissible number of such bad minutes: let’s say 43 within a given 30-day reporting period. By positioning the bad minute threshold just above the observed noise floor, you can define tighter SLOs, which prove more effective at detecting acute performance changes that might otherwise be obscured by a simpler error budget. One example would be 99.9% of good minutes, versus the otherwise<a id="ref-id1600"></a><a id="ref-id1601"></a> maximum possible &lt;95% of successful requests.
-->

然而，如果<a id="ref-id1598"></a>噪音底线证明相对稳定，比如说，在 5%左右的误差率下，通过*不好的一分钟*模型将这种噪音纳入 SLO 定义就变得可行了。<a id="ref-id1599"></a> 这种方法中，服务业绩每隔一分钟进行评估。SLO 所有人为“坏”分钟设定了门槛，例如，误差率超过 6%，然后将 SLO 预算定为允许的这种坏分钟数：在规定的 30 天报告期内，就说 43 分钟。通过将坏分钟阈值定位在观测到的噪音底层上方，可以更精确地定义 SLO，这证明在检测出可能因简单错误预算而模糊的急性性能变化时更为有效。一个例子是 99.9%的好分钟，而其他的则有<a id="ref-id1600"></a><a id="ref-id1601"></a> 最大可能 &lt;95%的成功请求。

<!-- English original
<a id="sec-18"></a>
-->

<a id="sec-18"></a>

<!-- English original
### Undefined Denominators
-->

### 分母未定义

<!-- English original
Some client events, such as <a id="ref-slo_clsd_undenom"></a><a id="ref-csslo_undenom"></a>clicks or crashes, serve as strong indicators of service health. An increase in crashes or a decrease in clicks on popular features often signals <a id="ref-id1602"></a>service disruptions. While these metrics provide clear health signals, converting them into an SLI typically requires a relevant denominator, which can be hard to determine for client-side SLOs. Without one, the number of opportunities for failure are unclear, and you’re left with static thresholds—for example, fewer than X crashes per day—that demand constant adjustment as service usage fluctuates.
-->

一些客户事件，如<a id="ref-slo_clsd_undenom"></a><a id="ref-csslo_undenom"></a>点击或崩溃，成为服务健康强烈的指标。撞车次数增加或点击流行特性次数减少，往往会发出信号<a id="ref-id1602"></a>服务中断。虽然这些测量值提供了明确的健康信号，但将其转换成 SLI 通常需要一个相关的分母，对于客户端来说，这可能很难确定 SLO。没有一条，失败机会的数量就不清楚，而你被留下了静态的门槛值——例如每天的碰撞次数少于 X，随着服务使用率的波动，需要不断调整。

<!-- English original
A solution used by many teams at Google is to address undefined denominators by using a sessionization approach, defining the SLI as the “percentage of sessions (i.e., users) who experienced an `$event` during a `$period`.” This `$event` refers to any observable client-side occurrence, such as app crashes, Application Not Responding (ANR) errors, empty home pages, or error prompts. This SLI formulation can be expanded to encompass complex combinations of events, leading to product-wide SLIs like “percentage of sessions with a critical failure.” This high-level metric provides valuable abstraction by concealing underlying product and technical complexities that would otherwise be excluded or complicate the resulting metric. Teams adopting this formulation should carefully ensure that the events within these cohorts are of comparable severity to avoid confusing consumers of the SLI or inviting equivocation when regressions are observed. If simply measuring when the service is running and available to do useful work doesn’t adequately capture the user’s reliability <a id="ref-id1603"></a><a id="ref-id1604"></a>experience, this approach is useful (but specialized).
-->

Google 的许多团队用会话划分法处理分母未定义的问题，将 SLI 定义为“在 `$period` 这段时间内经历过 `$event` 的会话（即用户）所占的百分比”。这里的 `$event` 可以是客户端上任何可观察到的事件，例如应用崩溃、应用无响应（ANR）错误、首页空白或错误提示。这种 SLI 定义可以扩展到复杂的事件组合，从而得到覆盖整个产品的 SLI，例如“发生严重故障的会话占比”。这种高层指标提供了一种有用的抽象，隐藏了底层产品和技术的复杂性。否则，这些细节要么无法纳入指标，要么会让指标变得复杂。采用这种定义的团队应仔细确认同一组事件的严重程度相当，以免让使用 SLI 的人产生误解，或在发现性能退化时引发歧义。如果只衡量服务是否在运行且能完成有用的工作，无法充分反映用户的可靠性<a id="ref-id1603"></a><a id="ref-id1604"></a>体验，那么这种针对性较强的方法会很有用。

<!-- English original
<a id="sec-19"></a>
-->

<a id="sec-19"></a>

<!-- English original
### Trustworthy SLIs
-->

### 可信的 SLI

<!-- English original
The inherent complexity of <a id="ref-id1605"></a>client-side SLIs can naturally lead to confusion about precisely what is being monitored. This confusion, in turn, can erode trust in the SLI, ultimately limiting the utility of the corresponding SLO. For example, an SLI designed to measure feature rendering might not account for critical details such as whether the feature was visible “above the fold” (i.e., immediately visible without scrolling), or the relative importance of that feature compared to other elements on the page. While such factors are often crucial for a true understanding of user experience, incorporating them adds a lot of complexity to the metric definition. This increased complexity by itself can make the SLI harder to explain to stakeholders and create uncertainty about how much to trust the reported reliability numbers, as it becomes less clear what is actually being represented.
-->

<a id="ref-id1605"></a>客户端的固有复杂性 SLI 自然会导致对正被监控的准确性产生混淆。这种混淆反过来会侵蚀对 SLI 的信任，最终限制对应 SLO 的效用。例如，SLI 旨在测量特征渲染的功能可能不考虑关键细节，如该特征是否可见“叠叠之上”（即不滚动即刻可见），或该特征相对于页面上其他元素的相对重要性。虽然这些因素对于真正了解用户的经验往往至关重要，但将它们纳入其中，使衡量定义更加复杂。这种日益复杂的情况本身就可能使 SLI 更难向利益相关方解释，并造成对所报可靠性数字的多少信任的不确定性，因为实际代表的是什么已变得不太清楚。

<!-- English original
To avoid this, it’s essential to establish clear standards and guidelines for SLI definitions. This process involves defining common terminology, creating consistent methodologies for data collection and aggregation, and providing well-documented examples of effective SLIs. Standardizing metric definitions helps reduce ambiguity, ensures all stakeholders understand what’s being measured, and ultimately builds greater trust in reliability data.
-->

为了避免这种情况，必须为 SLI 定义制定明确的标准和准则。这一过程涉及界定共同术语，为数据收集和汇总建立一致的方法，并提供有效文件的详尽实例 SLI。将衡量定义标准化有助于减少模糊性，确保所有利益相关方人了解所测量的是什么，并最终建立对可靠性数据的更大信任。

<!-- English original
Moreover, a standardized approach to SLI definitions can foster alignment among stakeholders regarding the interpretation of SLO performance results. Such standards should ensure that definitions include sufficient metadata to clarify the specific product functionality being measured, the methodology of measurement, and any pertinent caveats for consumers of these metrics. Effective implementation of this standardization will ensure that SLO violations prompt immediate discussions on resource allocation to resolve the issue, rather than necessitating further investigation to rejustify whether a problem exists.
-->

此外，对 SLI 定义采取标准化方法，可促进利益相关方在解释 SLO 绩效结果方面的一致性。这些标准应确保定义包括足够的元数据，以澄清所计量的具体产品功能、计量方法，以及对计量标准消费者的任何相关告诫。有效实施这种标准化将确保 SLO 违反规定的行为立即引发关于资源分配的讨论，以解决这一问题，而不是需要进一步调查，以重新说明是否存在问题的理由。

<!-- English original
<a id="sec-20"></a>
-->

<a id="sec-20"></a>

<!-- English original
## SLO Tooling and Support Mechanisms
-->

## SLO 工具与支持机制

<!-- English original
Given the <a id="ref-slo_tolsup"></a><a id="ref-tol_slo"></a>growing need to define and manage SLOs, every major cloud provider and practically every major application monitoring service prominently advocates for the use of SLOs. Dedicated services can even take monitoring data from these application monitors and layer SLO best practices on top of it. There is of course no single guaranteed approach to success, and SLO tool providers have offerings that are very different from each other. Despite conceptual overlap on core SLO ideas, the different observability providers also have their own time-series databases and query languages to query the time-series data that underlies SLO definitions. The main differences in SLOs often stem from the differences between the underlying storage and processing. There are many similarities, such as the consensus with regard to alerting on burn rate, but there are also subtle differences among providers. Experienced readers will not be surprised to hear that having a plethora of options causes some teams to create their own SLO management platforms rather than spending time assessing others.
-->

鉴于<a id="ref-slo_tolsup"></a><a id="ref-tol_slo"></a> 越来越需要定义和管理 SLO，每个主要的云提供商和实际上每个主要的应用监控服务都大力倡导使用 SLO。专门服务甚至可以从这些应用显示器中获取监控数据，并层层 SLO，上面还包含最佳做法。当然，对于成功，没有单一的保证办法，SLO 工具提供者提供的条件彼此迥异。尽管在核心 SLO 想法上存在概念上的重叠，不同的可观测性提供者也有自己的时间序列数据库和查询语言，以查询作为 SLO 定义基础的时间序列数据。SLO 主要的区别往往源于基础存储和加工之间的区别。有很多相似之处，例如关于错误预算消耗速率的告警共识，但提供方之间也有微妙的差别。有经验的读者不会惊讶地听到，由于选择过多，导致一些团队创建自己的 SLO 管理平台，而不是花时间评估其他平台。

<!-- English original
While there may be no single best SLO tool, it is vitally important that you at least *have* an SLO tool. Centralizing and standardizing on tooling early in your journey will save considerable headaches later, as the work of integrating multiple disparate systems only gets more complex and costly as the quantity of data in them grows. Google’s internal tool, “SLO Repository,” is centrally funded software permitting self-service definition of SLIs and SLOs that can be based on metrics or logs analysis. It offers varying levels of ease-versus-complexity trade-off, from basic RPC service SLOs derived from a request/error metric pair to sophisticated user journey monitoring for complex consumer products like Gmail. As engineers change teams, teams are reorganized, or engineers collaborate on matters such as postmortem investigations, all participants can use a single common set of tools.
-->

虽然可能没有单一的最好的 SLO 工具，但重要的是，至少要有一个*有过*个 SLO 工具。早期工具的集中和标准化将节省相当多头痛，因为随着数据数量的增长，整合多个不同系统的工作只会变得更加复杂和昂贵。Google 内部工具 " SLO Repository，" 是中央资助的软件，允许基于度量或日志分析的 SLI 和 SLO 的自助定义。它提供了不同程度的易与复杂权衡，从基本 RPC 服务 SLO 从请求/误差的一对计量标准到对 Gmail 等复杂消费品的复杂的用户行程监控。随着工程师换人团队，团队重组，或者工程师在诸如事后复盘调查等事项上合作，所有参与者都可以使用一套单一的通用工具。

<!-- English original
If every service team set up its own SLO solution, each would have its own set of features, bugs, and idiosyncrasies, greatly reducing the capacity for engineers to collaborate across service boundaries. Instead, aligned with the value of convergence (aka platform standardization) discussed elsewhere in this book (see [Chapter 18](18-Platform-Engineering-in-SRE.md#ref-ch18)), we recommend teams consolidate their<a id="ref-id1606"></a><a id="ref-id1607"></a> choice of SLO tooling to avoid fragmentation and facilitate collaboration.
-->

如果每个服务团队都建立自己的 SLO 解决方案，每个团队都会有自己的一套特征，bug，和 ichocrassies，大大降低了工程师跨服务界限合作的能力。相反，我们建议团队结合本书其他部分讨论的趋同（aka 平台标准化）的价值（见[第 18 章](18-platform-engineering-in-sre.md#ref-ch18)），整合其<a id="ref-id1606"></a><a id="ref-id1607"></a>选择 SLO 工具，以避免支离破碎，促进协作。

<!-- English original
<a id="sec-21"></a>
-->

<a id="sec-21"></a>

<!-- English original
### Automatic Alert Configurations on SLOs
-->

### 基于 SLO 自动配置告警

<!-- English original
With all the <a id="ref-slo_tolsup_aac"></a><a id="ref-tol_slo_aac"></a><a id="ref-id1608"></a>considerations that come with defining a good SLO, it may seem daunting to have to figure out alerting rules for each SLO you define. In fact, it may be natural to wonder if an SLO intrinsically describes the appropriate alert rules. After all, an SLO already consists of an SLI and threshold, and *The Site Reliability Workbook* has a whole chapter ([Chapter 5](https://sre.google/workbook/alerting-on-slos)) discussing the intricacies of setting up robust alert policies.
-->

加上<a id="ref-slo_tolsup_aac"></a> <a id="ref-tol_slo_aac"></a> <a id="ref-id1608"></a>的所有考虑，加上对 SLO 的界定，可能很难为您定义的每个 SLO 找出告警规则。事实上，人们可能自然会怀疑 SLO 是否内在地描述了适当的告警规则。毕竟，一个 SLO 已经包含一个 SLI 和阈值，*网站可靠性工作手册*有一个完整的章节（[第 5 章](https://sre.google/workbook/alerting-on-slos)），讨论制定强力告警政策的复杂性。

<!-- English original
Since the workbook’s publication, Google has converged around many practices in that chapter, such as the multiwindow, multiburn rate alert for SLOs. We’ve built a <a id="ref-cacs"></a>centralized alert configuration service that takes an SLO definition and deterministically creates a <a id="ref-sba"></a><a id="ref-fba"></a>slow burn alert, which creates a ticket, and a fast burn alert, which pages the on-call. The definitions of slow burn rates and fast burn rates are roughly similar to those in the workbook: fast burn alerts fire when your SLO has burned through 2% of its error budget within an hour, and slow burn alerts fire when your SLO has burned through 10% of its error budget within a three-day window (and the overall SLO window is 30 days). The generated alert rule also contains many different windowed computations described in [“Multiwindow, Multi-Burn-Rate Alerts” in Chapter 5 of *The Site Reliability Workbook*](https://sre.google/workbook/alerting-on-slos/#6-multiwindow-multi-burn-rate-alerts), which allows the alert signal to recover when the underlying service recovers. The combination of these techniques produces alert configurations with many dozens of conditions organized with various conjunctions and<a id="ref-id1609"></a><a id="ref-id1610"></a> disjunctions.
-->

自该工作手册出版以来，Google 围绕该章的许多做法，如多窗口，多错误预算消耗速率告警对 SLO。我们已建造了一个<a id="ref-cacs"></a>集中式告警配置服务，它需要 SLO 的定义，并定型地创建了<a id="ref-sba"></a> <a id="ref-fba"></a>慢烧的告警，它创造了一张票，以及快速烧的告警，它为值班页。慢错误预算消耗速率和快错误预算消耗速率的定义大致与工本中的定义相似：快烧告警火，因为您 SLO 在 1 小时内通过它的错误预算的 2%燃烧，慢烧告警火，因为您 SLO 在 3 天窗口内通过它的错误预算的 10%燃烧（而总体 SLO 窗口是 30 天）。生成告警规则还包含许多[*网站可靠性工作手册* 第 5 章中的“多窗口，多燃烧-雷特告警”](https://sre.google/workbook/alerting-on-slos/#6-multiwindow-multi-burn-rate-alerts)中描述的不同的窗口计算，这使得告警信号在基础服务恢复时能够恢复。这些技术的组合产生告警配置，其中包含许多与各种联结组织起来的条件，以及<a id="ref-id1609"></a><a id="ref-id1610"></a>解开。

<!-- English original
The alerting techniques described in the workbook are generalizable enough to automatically, deterministically create alert rules for many SLOs at Google. If you are looking for a place to get started, we expect you could successfully apply some of those approaches in your own situation.
-->

告警 工作手册中描述的技巧是可概括的，足以自动，决定性地为许多人 SLO 在 Google 创造告警规则。如果你想找个地方开始，我们期望你能够成功地在自己的处境中应用其中一些方法。

<!-- English original
One large improvement to the published practices is better handling of low-traffic services, such as a service that handles fewer than 100 requests an hour (although this approach can still provide benefits for services somewhat above that traffic level).
-->

公布做法的一个重大改进是更好地处理低流量服务，例如每小时处理不到 100 个请求的服务（虽然这种方法仍能为略高于这一流量的服务提供好处）。

<!-- English original
Low-traffic services are a <a id="ref-id1611"></a>class of problems that the workbook previously identified, and the centralized alert configuration service at Google has a novel technique to handle this: using a binomial test to measure our confidence level that the service will fail to meet its SLO in low-traffic conditions. We can intuit that low traffic is equivalent to a small sample size, and the smaller the sample size, the harder it is to make strong conclusions about the data. Prior to the centralized alert configuration service, some manually configured alert rules worked from this intuition and approximated a binomial test by having different buckets of traffic levels with looser burn measurements for the buckets with less traffic. Version control history of these alert rule configurations reveals that these buckets changed over time, presumably to try to avoid false positives (noisy alerts) and false negatives (missing alerts) that the SLO owner encountered. A binomial test like [the Wilson score interval](https://oreil.ly/Du0bX) (discussed in the following sidebar) makes this intuition more rigorous and is now standard practice for SLO alerts at Google, since the use of the centralized alert configuration service is also <a id="ref-id1612"></a><a id="ref-id1613"></a><a id="ref-id1614"></a>standard practice.

> <a id="ref-ch08_using_binomial_testing"></a>
>
> **Using Binomial Testing**
>
> We can avoid some<a id="ref-id1615"></a><a id="ref-id1616"></a> hardcoded and high-maintenance ways of defining an appropriate threshold to fire an alert at every level of traffic by more elegantly choosing alert thresholds with a binomial test. Instead of defining different thresholds, we can use the lower bound of the Wilson score interval as our alert condition:
>
> $$
> \mathrm{TRIGGER\_ERROR\_RATE} = P + \left(\frac{Z}{N} \times \sqrt{\left(N \times P \times (1-P)\right)}\right)
> $$
>
> Say you want to be very confident before firing an alert: for a confidence level of 99%, look up the *z*-score for 0.99 in the standard (two-tailed) normal distribution, and set *Z* accordingly (in this case, 2.575). *P* is the error rate you want to be confident to detect, even in low-traffic conditions (i.e., small sample sizes).
>
> Using the example in [Chapter 5 of *The Site Reliability Workbook*](https://sre.google/workbook/alerting-on-slos), you could try to detect a 14.4 burn rate within a given one-hour window, and if you had a 99% SLO, you would want to try to alert when *P* = 14.4%. Within any one-hour window, you may measure different sample sizes of events, but if *N* = 1,000, the lower bound of the Wilson score interval gives a concrete number of failure events to be 99% confident that the true error rate is greater than or equal to 14.4%. That concrete number is 17.3%, or 173 failure events out of 1,000 events. What if only 200 events were measured within a one-hour window? You’d be looking for 42 failure events. If only 100 events were measured, you’d be looking for 24 failure events before firing that alert.
>
> This approach gives a rigorous method to detect dangers to an SLO across the range of low-traffic conditions, and you can tune the confidence level for different circumstances. For example, you can lower the confidence level and the *z*-score in the alert configuration, increasing the alert sensitivity by allowing lower-confidence alerts to fire.
-->

低流量服务是工作手册之前确定的<a id="ref-id1611"></a>类问题，集中告警配置服务在 Google 有处理这个新颖的技术：使用二元测试来测量我们对于服务在低流量条件下无法满足其 SLO 的信心水平。我们可以直观地说，低流量相当于一个小的样本大小，而样本大小越小，就越难对数据作出强烈的结论。在集中告警配置服务之前，一些手动配置告警的规则从这种直觉中起作用，并用不同的行车量桶进行近似二元测试，对行车流量较少的行车量桶进行较松散的烧伤测量。这些告警规则配置的版本控制历史显示，这些桶随时间而变化，大概是为了试图避免 SLO 所有者遇到的假阳性（噪音告警）和假阴性（缺失告警）。类似[Wilson 得分间隔](https://oreil.ly/Du0bX)（在下面的侧边栏中讨论）的二元测试使得这种直觉更加严格，现在成为 SLO 告警在 Google 的标准实践，因为使用集中的告警配置服务也是<a id="ref-id1612"></a><a id="ref-id1613"></a><a id="ref-id1614"></a>标准实践。

> <a id="ref-ch08_using_binomial_testing"></a>
>
> **使用二分位测试**
>
> 我们可以避免一些<a id="ref-id1615"></a><a id="ref-id1616"></a> 硬码和高维护的方法，通过更优雅的选择告警 阈值，加上二元测试，在每一流量水平上确定一个适当的阈值以发布告警。与其定义不同的阈值，我们可以使用 Wilson 得分间隔的下限作为我们的告警条件：
>
> $$
> \mathrm{TRIGGER\_ERROR\_RATE} = P + \left(\frac{Z}{N} \times \sqrt{\left(N \times P \times (1-P)\right)}\right)
> $$
>
> 表示在发布一个告警前，你想非常自信：对于 99%的置信水平，在标准（双尾）正常分布中，将*编号*-0.99 的得分上调，并相应设置*Z*（在此情况下，为 2.575）。*P*是您想要自信地检测出的错误率，即使在低流量条件下（即样本尺寸小）也是如此。
>
> 使用[*网站可靠性工作手册* 第 5 章国家](https://sre.google/workbook/alerting-on-slos)中的例子，你可以尝试在给定的 1 小时窗口内检测出 14.4 的错误预算消耗速率，如果有 99%SLO，那么在*P*=14.4%时，你就会想尝试告警。在任何一小时的窗口内，你都可以测量不同的事件样本大小，但如果*N*=1000，Wilson 分数间隔的下限让具体数量的失败事件有 99%的把握，即真实错误率大于或等于 14.4%。具体数字为 17.3%，即 1000 件事故中的 173 件失败事件。如果在一个一小时的窗口里只测量了 200 个事件呢？将寻找 42 个失败事件。发布告警之前，将会寻找 24 个失败事件。
>
> 这种方法提供了一种严格的方法，在低流量条件下检测到一个 SLO 的危险，你可以调和不同情况下的信心水平。例如，可以在告警配置中降低信心水平和*编号* - 得分，通过允许低自信告警开火来提高告警的敏感性。

<!-- English original
<a id="sec-22"></a>
-->

<a id="sec-22"></a>

<!-- English original
### SLO Taxonomy
-->

### SLO 分类

<!-- English original
As the use of SLOs <a id="ref-slo_lab"></a><a id="ref-tax_slo"></a><a id="ref-lab_slo"></a>scaled at Google, so did Google’s need to organize all of its SLOs. Google has thousands of teams, each of which may have tens or hundreds of SLOs of varying importance. As a result, it’s hard to get a holistic view of production health, especially for leaders with many teams under their responsibility, or business units with many products and many leaders.
-->

由于 SLO<a id="ref-slo_lab"></a><a id="ref-tax_slo"></a><a id="ref-lab_slo"></a>的使用被缩放到 Google，因此 Google 需要组织它的全部 SLO。Google 拥有数千支团队，每支团队可能拥有数万或数百支 SLO，其重要性各不相同。因此，很难从整体上看待生产健康，特别是对于许多团队由其负责的领导人，或者对于拥有许多产品和许多领导人的企业单位而言。

<!-- English original
We addressed this by using *labels*. Labels are tags you add to SLO definitions indicating the organizational ownership for an SLO and its lifecycle. They’re a powerful building block for organizing SLOs. For example, a product area (such as Google Cloud) may have many products, a product (such as BigQuery) may have many feature areas, a feature area (such as Cloud Storage) may have many feature teams, and a feature team will have SLOs that the features and services it builds need to uphold (such as 99.9% availability in each region for requests making streaming writes). SLOs are labeled by their feature team, feature area, product, and product area, and this setup gives leaders a bird’s-eye view of the SLOs at their organizational level. This labeling has been useful to determine the criticality across organizations of certain failure types, such as a degradation of a common dependency, and to assess the impact of these shared root causes and the blast radius of different failures as measured by SLOs. It is a convenient way to treat a lot of data in the aggregate.
-->

我们用*标签* 来解决了这个问题。标签是您在 SLO 定义中添加的标签，表示一个 SLO 的组织所有权及其生命周期。也成为组织起来的强大基石 SLO。例如，一个产品区（如 Google Cloud）可能拥有许多产品，一个产品（如大查询）可能拥有许多特色区域，一个特色区域（如云存储）可能拥有许多特色团队，一个特色团队将拥有 SLO 它所建立的特点和服务需要维护（如每个区域 99.9%可用性用于编写流线写作的请求）。SLO 被他们的特色团队，特色区域，产品，和产品区域标注，这个设置让领导者在组织层面对 SLO 人有了鸟眼观。这种标签对于确定某些故障类型组织之间的临界度，如共同依赖性降解，以及评估这些共享根本原因的影响和 SLO 测量的不同故障的影响范围，都是有益的。这是一种方便的方法，可以处理大量的数据。

<!-- English original
We have also found explicit tagging of SLO lifecycles to be useful. For example, SLO definitions can be *experimental*, *aspirational*, *committed*, or *deprecated*. Labeling SLOs as experimental helps inform stakeholders that the underlying SLI or chosen target is still being refined. A committed SLO communicates the level of service the team feels is achievable and defensible—a team’s error budget policy might apply only to committed SLOs. For levels of service that may be valuable to achieve but that teams are not yet ready to defend, teams can define additional aspirational SLOs to track the next set of performance and reliability milestones. While these aspirational SLOs are not suited for and should not drive alerting, they are critical for validating the feasibility and value of stricter SLOs. By sorting SLOs in terms of gaps, stakeholders can identify progress or regressions in service levels even if<a id="ref-id1618"></a><a id="ref-id1619"></a><a id="ref-id1620"></a> the service still complies with the committed SLOs.
-->

我们还发现，明确标记 SLO 生命周期是有益的。例如，SLO 定义可以是*实验*，*愿望*，*承诺*，或*已贬值*。标签 SLO 作为实验性帮助告知利益相关方，基础 SLI 或选择的目标仍在精炼中。承诺 SLO 传达团队认为可以实现和可辩护的服务等级——团队错误预算政策可能只适用于承诺 SLO。对于可能具有价值但团队尚未准备好防守的服务等级，团队可以定义额外的渴望 SLO，以跟踪下一组性能和可靠性里程碑。虽然这些愿望 SLO 并不适合也不应驱动告警，但它们对于验证更严格 SLO 的可行性和价值至关重要。通过排序 SLO 在缺口方面，利益相关方即使<a id="ref-id1618"></a><a id="ref-id1619"></a><a id="ref-id1620"></a>服务仍然符合承诺的 SLO，也可以识别服务等级的进步或倒退。

<!-- English original
<a id="sec-23"></a>
-->

<a id="sec-23"></a>

<!-- English original
## Measuring SLO Failure Concentration
-->

## 衡量 SLO 未达标情况的集中程度

<!-- English original
One of the <a id="ref-slo_avalrep_falcon"></a><a id="ref-avarep_slo"></a>weaknesses of SLO availability reporting is that one number isn’t enough to capture detail that matters for high cardinalities.
-->

<a id="ref-slo_avalrep_falcon"></a><a id="ref-avarep_slo"></a> SLO 可用性 报告的一个弱点是，一个数字不足以捕捉对重要人物至关重要的细节。

<!-- English original
Let’s consider an example. Once your user population goes above a certain threshold, perfect adherence to a three- or four-nines SLO doesn’t tell you anything meaningful about who or what specifically is being affected by outages. Trivially, once you have a large enough user population or underlying service volume, a potentially significant number of customers or queries can be affected by an outage, and this won’t trigger an SLO violation. Indeed, whether something is a “widespread” violation or not depends on the size of the user population, *not on the SLO.*
-->

以身作则。用户一旦超过一定的门槛，完全遵守三四九 SLO 并不能告诉你哪些人或哪些人受到服务中断 的影响。可能有很多客户或查询会受到服务中断的影响，也不会引发 SLO 违规事件。事实上，某事是否是“广泛”的违反取决于用户人数，*而不是在 SLO 上。*

<!-- English original
More importantly, one-number SLO reporting doesn’t allow for understanding the *distribution* of the failures. If some particular narrow subset of your user population is affected by an outage, perhaps even repeatedly, one-number SLO reporting doesn’t allow you to discover this. Of course, any particular cohort that is systematically punished is likely to exhibit much higher churn. (There is an argument that SLOs alone won’t help fix this, but for the purposes of this discussion we are going to presume you want to try to keep things in the SLO domain as much as possible.)
-->

更何况，单数 SLO 报告无法理解*分发*失败。如果用户群中某个特定的狭义子集受到服务中断的影响，甚至可能重复，一个数字 SLO 的报告不允许你发现这一点。当然，任何被系统惩罚的人群都有可能表现出更高的风险。（有观点认为，单靠 SLO 不会帮助解决这个问题，但为了本次讨论的目的，我们将假设你想尽量将事情留在 SLO 领域。）

<!-- English original
We previously discussed per-customer SLOs, which partially address this issue. Another possible approach is to have a way to measure the degree of concentration of the failures that can be displayed in a simple numerical format, alongside a standard one-number SLO compliance figure. This will allow the viewer to immediately understand how concentrated the failures are. Consider the example of standard deviation, a statistical metric designed to capture the degree of variance from a mean in a normally distributed population. Without retreading well-understood material in excessive detail, an example might help. The average height of men in Europe is 178 cm, with a standard deviation of 7 cm. This means that 68% of men’s heights range between 171 cm and 185 cm, with 95% falling within 164 cm and 192 cm. The ability to say precisely this flows from the specific properties of the normal distribution. In this example, if the standard deviation was much larger, you would expect to see much more variation in heights; conversely, if it was smaller, you would expect to see less. In some respects, it is therefore a measure of concentration.
-->

我们之前讨论过每个客户的 SLO，其中部分地涉及这个问题。另一种可能的方法是，在标准一号 SLO 遵守数字的同时，采用简单数字格式衡量故障的集中程度。这将使观众能够立即了解失败的集中程度。考虑标准偏差的例子，这个统计衡量标准旨在记录通常分布人群中与平均值的差异程度。不必过于详细地重读人们所了解的材料，举例来说，或许会有所帮助。在欧洲，男子的平均身高为 178 厘米，标准偏差为 7 厘米。这意味着男子的高度有 68%在 171 厘米至 185 厘米之间，95%在 164 厘米至 192 厘米之内。准确说出这一点的能力来自正常分布的特定属性。在这个例子中，如果标准偏差大得多，你就会期望看到高度的变异多得多；反之，如果偏差较小，你就会期望看到更少。因此，在某些方面，这是集中程度的衡量标准。

<!-- English original
Implementing this for online services rather than heights relies heavily on having labeled metrics—in other words, monitoring data in which each observation is tagged with one or more separately identifiable labels or attributes. This allows you to create cohorts or groupings in the data, permitting you to measure how concentrated the failures are across those cohorts.
-->

将这一点用于在线服务而不是高度在很大程度上取决于是否有标记的衡量标准，换言之，监控数据，其中每项观测都用一个或多个单独可识别的标记或属性标记。这样您就可以在数据中创建组群或组群，从而可以衡量这些组群的失败程度。

<!-- English original
Using a Prometheus-based example, let’s say we have a metric that has labels associated with it—browser-requested language, source IP address, hosted region, and so on. Naively, we could calculate concentration across such labels by looking at how evenly distributed across each label the data points are, but this will fail for low-cardinality data (for instance, if you support only one or two languages, or all your traffic appears to originate from a restricted set of load balancers). Instead, you need labels with high cardinality and ideally an underlying metric with (potentially) high variation—for example, latency. This allows you to detect concentration more effectively because you have a higher number of potential partitions to detect it in.
-->

使用一个基于普罗米修斯的例，让我们假设我们有一个标尺，它有与之相关的标签——浏览者要求的语言，源 IP 地址，主机区域等等。自然，我们可以通过观察数据点在每一标签之间如何均衡分布来计算这种标签之间的浓度，但低基数数据（例如，如果您只支持一种或两种语言，或者您的所有流量似乎都来自一组受限制的负载均衡）将失败。相反，你需要具有高基数的标签，理想的是一个具有（潜在）高度差异的衡量标准——例如延迟。这使得你能够更有效地检测浓度，因为你拥有更多的潜在分区来检测它。

<!-- English original
The clearest way to implement this is to use *entropy loss*. This is illustrated in detail in the [twinslo repository](https://oreil.ly/D3Slh), but we can use decision trees—specifically in this example, the [`DecisionTreeClassifier` method](https://oreil.ly/1-dV-) of the [scikit-learn module](https://oreil.ly/GbE24)—to compare the distribution of the failures (technically, it measures log loss, but the overall effect is the same). This can also be used to stack-rank the various contributors to loss, as well as to surface a specific one if there is one that stands out.
-->

实施此方案最清晰的方法是使用*损失*。这一点在[双胞胎存储器](https://oreil.ly/D3Slh)中作了详细说明，但我们可以使用决策树——具体地说，在这个例子中，[sikit- learn 模块](https://oreil.ly/GbE24)中的[`DecisionTreeClassifier` 方法](https://oreil.ly/1-dV-)——来比较故障的分布（从技术上说，它衡量日志损失，但总体效果是一样的）。这也可以用来堆叠各种损失的促成因素，如果有突出因素，也可以用来表面确定具体因素。

<!-- English original
Another way to think of it is to assume we have a collection of data labeled with categories, and the classifier takes new, unlabeled data and tries to predict the category, while the regressor tries to predict the value. As per classic ML/data science approaches, the training data is partitioned into two sets: set A, where *f*<sub>1</sub> ≥ *x*, and set B, where *f*<sub>1</sub> &gt; *x*. The classifier selects the feature (*f*<sub>1</sub>) and threshold (*x*) that minimize either entropy or squared loss. Ultimately, no partition of your dataset should have a large decrease in entropy—or, less precisely but maybe more intuitively, no split should surprise you. If it does, that means one of the features is acting very differently from the others and is therefore appropriate for surfacing as the contributor to outages. For example, if you have a `DecisionTreeClassifier` trained on `region`, `browser`, and `user_type`, and one split gives you an 80% error rate on (say) `browser = 'Firefox'`, while another split with `user_type = 'Enterprise'` and `browser = 'Firefox'` gives you a 95% error rate for the cohort, then the model has uncovered a strong interaction between<a id="ref-id1621"></a><a id="ref-id1622"></a> those features.
-->

另一种思考方法是假设我们有一组与分类标签的数据，分类器会采集新的，没有标签的数据，并尝试预测该分类，而递减器则试图预测该数值。根据经典的 ML/数据科学方法，培训数据分为两套：A 组，其中*f 时尚* <sub>1</sub> → *ưμ㼯 A* ；B 组，其中*f 时尚* <sub>1</sub> & gt； *ưμ㼯 A*。分类者选择将 Entropy 或平方损失最小化的特性（*f 时尚*<sub>1</sub>）和阈值（*ưμ㼯 A*）。最终，您的数据集的分区不应该有很大的反演减幅—— 或者，更准确但也许更直观的反演，任何分裂都不应该令你感到惊讶。如果确实如此，这意味着其中一个特征的行为与其他特征非常不同，因此适合作为贡献者上浮服务中断。例如，如果在`region`，`browser`，`user_type`上训练了`DecisionTreeClassifier`，而一个拆分给在（say）`browser = 'Firefox'`上误差率 80%，而另一个拆分给`user_type = 'Enterprise'`和`browser = 'Firefox'`给在组别上误差率 95%，那么模型就发现了<a id="ref-id1621"></a><a id="ref-id1622"></a>这些特性之间的强烈相互作用。

<!-- English original
<a id="sec-24"></a>
-->

<a id="sec-24"></a>

<!-- English original
## Weaknesses of the SLO Model
-->

## SLO 模型的局限

<!-- English original
Like any model, the SLO model <a id="ref-slo_wknss"></a>discards complexity observed in the real world in order to make simpler something that is typically useful for some particular goal. In a notable parallel, SLOs themselves are rather radical in the extent to which they recommend discarding information to focus on what matters. The great thing is that most of the time, this works out, and over time, we’ve been able to come up with approaches for things that didn’t previously work well. However, sometimes the features of the world that your model discarded in the service of making something tractable turn out to matter.
-->

与任何模型一样，SLO 模型<a id="ref-slo_wknss"></a>抛弃了在现实世界中观察到的复杂性，以便让一些对某个特定目标一般有用的东西变得简单。与此相对应，SLO 本身在建议弃置信息以专注于什么重要方面相当激进。伟大的事情是，大部分时间，这都奏效了，随着时间的推移，我们终于能够提出一些办法，解决以前不起作用的问题。然而，有时，世界的特征你的模型放弃了服务于使一些可调用的东西最终会变得重要。

<!-- English original
In the case of SLOs, one core, explicit assumption underlies the model: the thing being measured can be counted (i.e., it consists of discrete events) and classified as either a success or a failure. A related implicit assumption is that those measurements can drive a useful response. This is fine if you are an ecommerce webshop using the HTTP protocol, but less fine if you are running a continuous computational process like flight control, or dynamic systems more generally. The relevant layer of abstraction there is not protocol operations but differential equations. This doesn’t prevent you from writing an SLO, but it does make it difficult to have supporting metrics that you acquire by counting events.
-->

在 SLO 的情况下，一个核心，明确的假设是模型的基础：被测量的东西可以被计算（即它由离散事件组成），并被归类为成败。一个相关的隐含假设是，这些测量可以推动有用的反应。如果你是使用 HTTP 协议的电子商务网络商店，这很好，但是如果你运行一个连续的计算过程，比如飞行控制，或者更普遍的动态系统，那么就更不好了。相关的抽象层不存在协议操作，而是微分方程。这并不妨碍您写 SLO ，但很难通过计算事件获得辅助性指标。

<!-- English original
Some situations also call into question even the categories of success and failure. For example, if you are running an AI model where a “success” means the model returned a response to the user, the protocol layer might happily count it as a success even if that response is wrong, unacceptable, or actively harmful, but the application layer might not. Again, it is possible to apply the model nonetheless, but the abstraction framework is at a different layer, and the membership of events in particular categories is not necessarily stable.
-->

有些情况甚至对成功和失败的类别也提出了质疑。例如，如果运行一个 AI 模型，其中“成功”意味着该模型返回了回复给用户，那么协议层可能会高兴地将它算作成功，即使该响应是错误的，不可接受的，或者积极有害，但应用层可能不会。尽管如此，还是可以适用这一模式，但抽象框架处于不同的层次，特定类别中的活动成员不一定稳定。

<!-- English original
Setting aside how to *define* SLOs, some assumptions on the *response* side—that is, what happens when an SLO is violated—can occasionally be problematic. For a start, there’s little evidence that measuring reliability with percentages of repeating nines is meaningful to humans. There’s no natural boundary that suggests 4 minutes and 23 seconds of downtime a month—i.e., four-nines availability—corresponds to any human-perceivable threshold. Nevertheless, this convention is now standard across the bulk of the industry and is effectively impossible to displace.
-->

撇开如何*定义*SLO，*回应*方面的一些假设——即当一个 SLO 被违反时会发生什么——偶尔会成问题。以九分之数的重复百分比来衡量可靠性对人类来说是有意义的。没有任何自然边界表明每月 4 分 23 秒停机时间——即 4-9 可用性——相当于任何人类能感知的阈值。然而，这一公约现在已成为整个行业中大多数行业的标准，实际上不可能取代。

<!-- English original
For all the complexity of CUJ modeling and SLI/aggregate selection, the response side is much simpler. There is basically one threshold that matters, and that is whether or not human response is possible (or even wanted). Everything else is in the realm of automation. If you had in mind that SLOs would give you a way to have a graduated or proportional response to tail risk, the most common implementation will not help you achieve that. It is Boolean in nature: things are bad, all/some hands on deck, or things are fine, no hands on deck. As a result, we have a framework that institutionalizes a sawtooth model of organizational response, and while this might be fine for “everything is down” scenarios, it doesn’t effectively capture the usefulness of intermediate responses, or prevention.
-->

对于 CUJ 模型和 SLI/综合选择的所有复杂之处，反应方面要简单得多。基本上有一个临界点很重要，那就是人类的反应是否可能（甚至是否想要）。其他一切皆在自动化范畴。如果你想到 SLO 会给你一个方法，对尾巴风险做出一个渐进或比例化的反应，那么最常见的执行不会帮助你实现这一目标。事情是糟糕的，全部/某些手在甲板上，或者事情是好的，没有手在甲板上。因此，我们有一个框架，将组织反应的锯齿模型制度化，虽然这对“一切已经倒下去”的情况可能很好，但它并没有有效地抓住中间反应或预防的用处。

<!-- English original
Finally, the error budget <a id="ref-id1623"></a>feature of the SLO model, organizationally useful for risk communication and stakeholder alignment, has one key weakness: if you exceed your error budget by a very large amount, there’s always the question about how you handle that. For example, we’ve seen teams that exceeded their *yearly* error budget in January; it is not realistic to presume that the rest of the year will go without feature launches. Neither can there be no consequences to a big reliability blowout, since then the organization is effectively saying the user experience doesn’t matter. One organizationally cheap mechanism we’ve seen work well is scoping the error budget refresh to the month, so it resets regardless of how bad it’s been. However, projects to fix the underlying issues—and in particular, the buy-in from product and product engineering to support them—can continue over the month boundary in order to address the risk of recurrence. If your organization can support it, a wide array of other responses are of course possible, including [Code Yellows](https://oreil.ly/8ZVtk),<sup><a id="ref-id1624-marker"></a>[7](#ref-id1624)</sup> reactive or preventative programs generally (of course, sometimes you need to react, but preventative is usually a better theme for programs related to critical reliability problems), or burndown-style “process a long list of to-do items in some<a id="ref-id1625"></a> reasonable order” programs.<sup><a id="ref-id1626-marker"></a>[8](#ref-id1626)</sup>
-->

最后，SLO 模型的错误预算 <a id="ref-id1623"></a>特性在组织上对风险沟通和利益相关方对齐有用，它有一个关键弱点：如果你超过你的错误预算，那么你如何处理这个问题总是有的。以一月为例，我们看到队伍超过*每年*错误预算；也不可能对大可靠性吹嘘产生任何后果，将错误预算 重新限定为一个月，所以不管它有多糟糕，然而，解决根本问题的项目，特别是支持这些项目的产品和产品工程的买入项目，可在月内继续进行，以便解决再次发生的风险。如果你的组织能支持，当然，还有各种各样的其他答复是可能的。，包括[代码黄色](https://oreil.ly/8ZVtk)、<sup><a id="ref-id1624-marker"></a>[7](#ref-id1624)</sup> 反应性或预防性方案（当然），有时你需要反应，与关键可靠性问题有关的程序通常比较好的主题），或烧焦式“处理一些<a id="ref-id1625"></a> 合理顺序的长长待办项目列表”。<sup><a id="ref-id1626-marker"></a>[8](#ref-id1626)</sup>

<!-- English original
<a id="sec-25"></a>
-->

<a id="sec-25"></a>

<!-- English original
## Additional Resources
-->

## 延伸阅读

<!-- English original
If you want to find out more about SLOs, the best comprehensive guide is Alex Hidalgo’s [*Implementing Service Level Objectives*](https://www.oreilly.com/library/view/implementing-service-level/9781492076803/), also published by O’Reilly. The wider community has also written and spoken extensively on the topic and furthered our collective understanding. There are too many examples to list here, but two community-maintained aggregations of SRE resources, many pertaining to SLOs, are the [Awesome Site Reliability Engineering list](https://oreil.ly/nUB16) and [*How They SRE*](https://oreil.ly/JuCDc).
-->

如果你想多了解一点 SLO 最好的综合指南是 Alex Hidalgo[*执行服务等级目标*](https://www.oreilly.com/library/view/implementing-service-level/9781492076803/)，也由 O ' Reilly 出版。广大社区也就此专题撰写了文章并广泛发表了讲话，促进了我们的集体理解。这里列举的例子太多，但两个社区维护的 SRE 资源集合，很多与 SLO 有关，是[真棒 站点可靠性工程 列表](https://oreil.ly/nUB16)和[*如何让他们 SRE*](https://oreil.ly/JuCDc)。

<!-- English original
Obviously, Google also has many resources on the topic, particularly on the mechanics of SLOs. *The Site Reliability Workbook* has an implementation-focused chapter—[Chapter 2](https://sre.google/workbook/implementing-slos)—and is available in print and for free online. For self-directed individual learning, a Creative Commons–licensed workshop for large groups—[“The Art of SLOs”](https://sre.google/resources/practices-and-processes/art-of-slos)—provides a comprehensive introduction to using SLIs and SLOs that anyone may use directly or remix as desired to upskill an entire organization. If you prefer podcasts, the *Google Cloud Platform Podcast* has [an episode covering SLOs](https://oreil.ly/9xKQm), the [*SRE Prodcast*](https://sre.google/prodcast) (yes, additional “r” intended) has many related episodes, and the same topics are covered in greater detail in a three-episode series on the [*Conversations about Software Engineering (CaSE)* podcast](https://www.case-podcast.org). Finally, the [*CRE Life Lessons* blog](https://oreil.ly/FNXIE) contains an archive of more detailed case studies of specific SLO use cases.
-->

显然，Google 也拥有许多关于这个专题的资源，特别是 SLO 的力学。*网站可靠性工作手册* 设有一个注重执行的章节——[第 2 章](https://sre.google/workbook/implementing-slos)——并且有印刷本和免费在线。对于自导自演的个人学习，一个创作常识——大型团体的许可讲习班——[“SLO 的艺术......”](https://sre.google/resources/practices-and-processes/art-of-slos)——提供了使用 SLI 和 SLO 的全面介绍，任何人都可以直接使用或重新混合，以便提升整个组织的能力。如果你喜欢播客，*Google 云平台播报*有[覆盖 SLO 的一集](https://oreil.ly/9xKQm)，[*SRE 播客*](https://sre.google/prodcast)（是，额外的"r"意图）有多个相关节目，同样的话题在[*关于软件工程的谈话（CASE）* 播客](https://www.case-podcast.org)上的三集系列中更详细地被涵盖。最后，[*CRE 生活教训* 博客](https://oreil.ly/FNXIE)包含一个更详尽的关于具体 SLO 案例的案例研究档案。

<!-- English original
<a id="sec-26"></a>
-->

<a id="sec-26"></a>

<!-- English original
## Conclusion
-->

## 小结

<!-- English original
SLOs are a means to an end: services with a level of reliability that balances the user expectations and business needs. They are not an end in themselves.
-->

SLO 是达到目的的手段：具有一定可靠性的服务，能够平衡用户的期望和业务需求。这些目标本身并不是目的。

<!-- English original
It’s easy to get carried away and attempt to place SLOs on every API in sight, or every user interaction in an app—but not everything needs an SLO, and not every SLO needs an alert. Remember that the goal of these efforts is not to have SLOs but rather to have a tool that enables organizational agreement on acceptable performance and to mobilize engineering resources to improve that performance when needed. Thus, the best SLO is not the one that adheres dogmatically to some rigid structure; rather, it’s the one that best models the needs of both the user and the business.
-->

很容易被冲动和试图放置 SLO 时间 API 或每个用户在应用中的交互作用，SLO，而不是每个 SLO 需要一个告警。记住，这些努力的目标不是要 SLO，而是要有一个工具，使组织能够就可接受的业绩达成协议，并在需要时调动工程资源来改进这种业绩。最好 SLO 的不是教条性地坚持某种僵硬结构；而是最佳地模拟用户和企业的需求。

<!-- English original
In the 10 years since the release of the first edition of this book, we’ve come to consider some aspects of SLOs differently. But one aspect remains constant: the power of SLOs lies in their ability to foster a shared understanding of success between engineering, operations, product development, and the business. When thoughtfully designed, consistently applied with appropriate consequences, and regularly updated, SLOs become a powerful tool for prioritizing engineering efforts and ensuring that engineering resources are directed toward the most meaningful reliability improvements, serving both the user and the business.
-->

也开始思考 SLO 的一些方面。但有一个方面仍然不变：SLO 的力量在于他们能够促进工程，操作，产品开发，以及企业之间对成功的共同理解。如果设计周密，应用一致，并有适当后果，并定期更新，SLO 成为确定工程工作优先次序和确保工程资源用于最有意义的可靠性改进的有力工具，既为用户服务，也为企业服务。

<!-- English original
## Notes
-->

## 注释

<!-- English original
<a id="ref-id1546"></a>
<sup>[1](#ref-id1546-marker)</sup> SLOs are only part of the framework but are often used to implicitly refer to the whole.
-->

<a id="ref-id1546"></a>
<sup>[1](#ref-id1546-marker)</sup> SLO 只是框架的一部分，但经常被用来暗示指整个。

<!-- English original
<a id="ref-id1556"></a>
<sup>[2](#ref-id1556-marker)</sup> See [Chapter 5 of *The Site Reliability Workbook*](https://sre.google/workbook/alerting-on-slos) for a lot more detail on this.
-->

<a id="ref-id1556"></a>
<sup>[2](#ref-id1556-marker)</sup> 关于这一点，详见[*网站可靠性工作手册* 第 5 章国家](https://sre.google/workbook/alerting-on-slos)。

<!-- English original
<a id="ref-id1558"></a>
<sup>[3](#ref-id1558-marker)</sup> In general, prefer fewer SLOs to more, since attention and leverage are more effective when concentrated on a smaller surface area. However, there are occasions <a id="ref-id1627"></a>where large numbers can be managed successfully, as we’ll see later in this chapter.
-->

<a id="ref-id1558"></a>
<sup>[3](#ref-id1558-marker)</sup> 一般来说，更倾向于少 SLO，因为注意力和杠杆集中在较小的表面积时，效果会更好。不过，有时<a id="ref-id1627"></a>许多人能够成功管理，

<!-- English original
<a id="ref-id1576"></a>
<sup>[4](#ref-id1576-marker)</sup> One additional argument is that a system constructed to do this for a small handful of more important customers can often be extended to others at a proportionally much smaller cost. In other words, if you’re doing it for some, it may not take too much effort to benefit your entire user base.
-->

<a id="ref-id1576"></a>
<sup>[4](#ref-id1576-marker)</sup> 还有一个论点是，为少数更重要的客户建造的系统往往可以按比例以更小的成本推广到其他人。换句话说，如果你是为一些人这样做，也许不需要付出太多的努力来惠及整个用户群体。

<!-- English original
<a id="ref-id1582"></a>
<sup>[5](#ref-id1582-marker)</sup> One useful resource for operationalization is Alex Palcuie’s [SRECon 2022 talk “Going from 30 to 3 Million SLOs”](https://oreil.ly/YtHl-).
-->

<a id="ref-id1582"></a>
<sup>[5](#ref-id1582-marker)</sup> 运行的一个有用的资源是 Alex Palcuie 的[SRECON 2022 谈话“从 3000 万到 300 万 SLO”](https://oreil.ly/YtHl-)。

<!-- English original
<a id="ref-id1591"></a>
<sup>[6](#ref-id1591-marker)</sup> [Ex-Googler John Looney](https://oreil.ly/ciCpe) (personal communication) says that he<a id="ref-id1628"></a> checked in with his service’s consumers every one to two quarters to ask questions like “Are you steadily getting annoyed with the SLO?” and make the occasional remark to the effect of “You do realize that we are frequently better than the stated SLO. Don’t get too comfortable.”
-->

<a id="ref-id1591"></a>
<sup>[6](#ref-id1591-marker)</sup>[前高格勒·John Looney](https://oreil.ly/ciCpe) （个人交流）说，他<a id="ref-id1628"></a>每 1 到 2 个季度就与服务对象的消费者一起询问诸如“你是否对 SLO 持续感到烦恼？” 之类的问题，并偶尔发表大意为“你确实意识到我们经常比所陈述的 SLO 更好一些的评论。也不要太自在。

<!-- English original
<a id="ref-id1624"></a>
<sup>[7](#ref-id1624-marker)</sup> A Code Yellow at Google is the second highest priority code for problems. When such an event occurs, we immediately halt feature development work and form a temporary team to tackle the issue.
-->

<a id="ref-id1624"></a>
<sup>[7](#ref-id1624-marker)</sup> A Code Yellow at Google 是问题第二高优先级代码。当发生这种情况时，我们立即停止了开发工作，并组成一个临时团队来处理这一问题。

<!-- English original
<a id="ref-id1626"></a>
<sup>[8](#ref-id1626-marker)</sup> For example, [the Meltdown and Spectre remediation program](https://oreil.ly/YXeoD) at Microsoft.
-->

<a id="ref-id1626"></a>
<sup>[8](#ref-id1626-marker)</sup> 例如，在微软的[熔融和斯佩克特补救程序](https://oreil.ly/YXeoD)。

<!-- English original
---

[← Previous](08-00-Part-III-Situational-Awareness-and-Continuous-Preparedness.md) · [Contents](00-00-Contents.md) · [Next →](09-Observability-and-Monitoring.md)
-->
