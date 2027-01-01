{
  "title": "第 9 章　从系统管理员到 SRE：8,963 字的历程",
  "heading": "第 9 章　从系统管理员到 SRE：8,963 字的历程",
  "weight": 15,
  "translationKey": "seeking-sre/09-from-sysadmin-to-sre-in-8-963-words",
  "source": "https://learning.oreilly.com/library/view/seeking-sre/9781491978856/ch09.html",
  "previous": "08-introducing-sre-in-large-enterprises",
  "following": "10-clearing-the-way-for-sre-in-the-enterprise"
}

> **机器翻译**：本页为机器翻译初稿，部分内容已校订。

<!-- English original
# Chapter 9. From SysAdmin to SRE in 8,963 Words
-->

<!-- English original
<a id="ref-from_sysadmin_to_sre_in_8comma963_words"></a>
-->

<a id="ref-from_sysadmin_to_sre_in_8comma963_words"></a>

<!-- English original
<em>Vladimir Legeza, Amazon Japan</em>
-->

<em>Vladimir Legeza，亚马逊日本</em>

<!-- English original
> <a id="ref-idm45637754244008"></a><em>If you cannot measure it, you cannot improve it.</em>
>
> William Thomson, Lord Kelvin
-->

> <a id="ref-idm45637754244008"></a><em>如果你不能测量它，你就无法改进它。</em>
>
> William Thomson，开尔文勋爵

<!-- English original
<a id="ref-ch09.html0"></a><a id="ref-ch09.html1"></a>Over the past 10 years, <em>Site Reliability Engineering</em> has become a well-recognized term among many tech companies and the SysAdmins community. In many cases, it stands as a synonym for a new, advanced way of computer systems management tightly coupled with such keywords as <em>distributed systems</em> and <em>containerization</em>, representing a set of practices that allow a variety of companies to run and support systems at large scale efficiently and cost effectively.
-->

<a id="ref-ch09.html0"></a><a id="ref-ch09.html1"></a>在过去的 10 年中，<em>SRE</em> 已成为许多科技公司和系统管理员社区中公认的术语。在许多情况下，它是一种新的、先进的计算机系统管理方式的同义词，这些关键字与<em>分布式系统</em>和<em>容器化</em>等关键字紧密结合在一起，代表了一组允许各种实践的实践公司大规模运行和支持系统，高效且具有成本效益。

<!-- English original
<a id="ref-idm45637754236312"></a>The fundamental property that differentiates Site Reliability Engineers (SREs) and traditional System Administrators is the point of view. The conventional approach is to make sure that the system does not produce errors or become overloaded. SRE, on the other hand, defines the desired system state in terms of business needs.
-->

<a id="ref-idm45637754236312"></a>区分 SRE 工程师 (SRE) 和传统系统管理员的基本属性是观点。传统的方法是确保系统不会产生错误或过载。另一方面，SRE 根据业务需求定义了所需的系统状态。

<!-- English original
Both approaches use myriad metrics that monitor service from every angle, from individual CPU core temperature to the stack traces of a high-level application. However, the same metrics will lead the two approaches to very different conclusions. From the SysAdmin point of view, latency growth of a couple of milliseconds might not seem significant compared to a large number of errors. An SRE, on the other hand, might be led to an entirely opposite conclusion: an error might happen, but if the end users have not been affected, the service is fine. Of course, if even a negligible latency increase causes difficulties for customers, now we are dealing with a severe issue.
-->

这两种方法都使用从各个角度监控服务的无数指标，从单个 CPU 内核温度到高级应用程序的堆栈跟踪。然而，相同的指标将导致两种方法得出截然不同的结论。从系统管理员的角度来看，与大量错误相比，几毫秒的延迟增长似乎并不显着。另一方面，SRE 可能会导致一个完全相反的结论：可能会发生错误，但如果最终用户没有受到影响，该服务就可以了。当然，即使延迟增加甚至会给客户带来困难，现在我们正在处理一个严重的问题。

<!-- English original
Let’s take a closer look at where this difference is getting its roots through the following short example.
-->

通过以下简短的示例，让我们仔细看看这种差异在哪里起源。

<!-- English original
Suppose that a manager asked us to create a small new service: “A sort of a simplified web crawler. It has to receive a base URL, download its content, and find and return a list of all URLs retrieved from that page with the status of whether it is valid and accessible or not.” This task is more or less straightforward. An average software developer can immediately begin the implementation using a small number of lines of high-level code. An experienced SysAdmin given the same task will, with high probability, try to understand the technical aspects of the project. For instance, they might ask questions like, “Does the project have an SLA \[Service-Level Agreement\]?” and “What load should we expect, and what kind of outages do we need to survive?” At that point, prerequisites might be as simple as, “The load will be no more than 10 requests per second, and we expect that responses will take no longer than 10 seconds for a single URL request.”
-->

假设一位经理要求我们创建一个小型新服务：“一种简化的网络抓取工具。它必须接收基本 URL、下载其内容，并查找并返回从该页面检索的所有 URL 的列表，状态是否有效且可访问。” 这项任务或多或少是简单的。普通的软件开发人员可以立即使用少量的高层代码行开始实现。一个有经验的系统管理员将很可能尝试了解项目的技术方面。例如，他们可能会问诸如“项目是否有 SLA \[ 服务等级协议 \]？”之类的问题？“我们应该期待什么负担，我们需要什么样的中断才能生存？” 到那时，先决条件可能很简单，“负载将不超过每秒 10 个请求，我们预计单个 URL 请求的响应时间不会超过 10 秒。”

<!-- English original
Now let’s invite an SRE to the conversation. One of their first questions would be something like, “Who are our customers? And why is getting the response in 10 seconds important for them?” Despite the fact that these questions came primarily from the business perspective, the information questions like these reveal can change the game dramatically. What if this service is for an “information retrieval” development team whose purpose is to address the necessity of content validation on the search engine results page, to make sure that the new index serves only live links? And what if we download a page with a million links on it?
-->

现在让我们邀请一个 SRE 参加对话。他们的第一个问题是“我们的客户是谁？为什么在 10 秒内获得响应对他们很重要？” 尽管这些问题主要来自商业角度，但这些信息揭示的信息可以极大地改变游戏规则。如果此服务用于“信息检索”开发团队，其目的是解决搜索引擎结果页面上的内容验证的必要性，以确保新索引仅提供实时链接怎么办？如果我们下载一个包含一百万个链接的页面怎么办？

<!-- English original
Now we can see the conflict between the priorities in the SLA and those of the service’s purposes. The SLA stated that the response time is crucial, but the service is intended to verify data, with accuracy as the most vital aspect of the service for the end user. We therefore need to adjust project requirements to meet business necessities. There are lots of ways to solve this difficulty: wait until all million links are checked, check only the first hundred links, or architect our service so that it can handle a large number of URLs in a reasonable time. The last solution is highly unlikely, and the SLA should therefore be modified to reflect real demands.
-->

现在我们可以看到 SLA 中的优先事项与服务目的的冲突。SLA 表示响应时间至关重要，但该服务旨在验证数据，准确性是最终用户服务中最重要的方面。因此，我们需要调整项目要求以满足业务需求。有很多方法可以解决这个难题：等到所有百万链接都被检查，只检查前一百个链接，或者架构我们的服务，以便它可以在合理的时间内处理大量的 URL。最后一种解决方案极不可能，因此应修改 SLA 以反映实际需求。

<!-- English original
What we’ve just done is to raise the discussion to a new level—the business level. We started with the customer and worked backward. We understood the service’s use cases, identified its key aspects, and established and adjusted the SLA. Only now can we begin to architect the solution. This is the exact meaning of the first of [Amazon’s leadership principles](https://www.amazon.jobs/principles): “Customer Obsession—Leaders start with the customer and work backwards.” Absolutely the same idea appears in the first of [Google’s “Ten Things” philosophy](https://www.google.com/intl/en/about/philosophy.html): “Focus on the user and all else will follow.”
-->

我们刚刚做的是将讨论提升到一个新的水平——业务层面。我们从客户开始并向后工作。我们了解该服务的用例，确定其关键方面，并建立和调整了 SLA。直到现在，我们才能开始构建解决方案。这就是[亚马逊领导力原则](https://www.amazon.jobs/principles)中第一个的确切含义：“客户痴迷——领导者从客户开始，向后工作。” 同样的想法出现在[Google 的“十件事”哲学](https://www.google.com/intl/en/about/philosophy.html)中的第一个：“关注用户，其他一切都会随之而来。”

<!-- English original
<a id="ref-clarifying_terminology"></a>
-->

<a id="ref-clarifying_terminology"></a>

<!-- English original
## Clarifying Terminology
-->

## 澄清术语

<!-- English original
<a id="ref-ch09.html2"></a>At this point, I want to present a short, three-character terminology clarification to avoid confusion or uncertainty. We will use these terms in the same way as they were introduced in [Chapter 4](http://bit.ly/2vsjlzP) of Google’s <em>Site Reliability Engineering</em> book.
-->

<a id="ref-ch09.html2"></a>在这一点上，我想提出一个简短的三字符术语澄清，以避免混淆或不确定性。我们将以与它们引入的相同方式使用这些术语[第 4 章](http://bit.ly/2vsjlzP)Google 的<em>斯雷</em>书。

<!-- English original
<a id="ref-service_level_indicator"></a>
-->

<a id="ref-service_level_indicator"></a>

<!-- English original
### Service-Level Indicator
-->

### 服务等级指标

<!-- English original
<a id="ref-idm45637754217816"></a><a id="ref-idm45637754223768"></a>Service-Level Indicator (SLI) is a single, measurable metric related to service behavior that is carefully chosen with a deep understanding of its value’s meaning. Every indicator covers one specific aspect of the service. We can measure every aspect on its own terms and conditions; however, the rule of thumb is that every indicator must be meaningful.
-->

<a id="ref-idm45637754217816"></a><a id="ref-idm45637754223768"></a>服务等级指标 (SLI) 是一个与服务行为相关的单一、可衡量的指标，经过深入了解其价值的含义。每个指标都涵盖了服务的一个特定方面。我们可以根据自己的条款和条件来衡量每个方面；然而，经验法则是每个指标都必须是有意义的。

<!-- English original
Example list of SLIs:
-->

SLI 示例列表：

<!-- English original
- Availability (% of requests per calendar year)<sup><a id="ref-ch09fn1-marker"></a>[1](#ref-ch09fn1)</sup>
- Response time (milliseconds)
-->

- 可用性（每个日历年的请求百分比）<sup><a id="ref-ch09fn1-marker"></a>[1](#ref-ch09fn1)</sup>
- 响应时间（毫秒）

<!-- English original
<a id="ref-sla"></a>
-->

<a id="ref-sla"></a>

<!-- English original
### SLA
-->

### SLA

<!-- English original
<a id="ref-idm45637754213704"></a><a id="ref-idm45637754216376"></a>SLA is a combined set of SLIs that defines the overall behavior of what users should expect from the service. Every indicator gets its own particular value or a range of values. Every possible value should be clearly defined as “good” or “bad.” Also, all barrier values that turn “good” to “bad,” and vice versa, should be precisely specified. A good SLA not only represents a list of guarantees, but also contains all possible limitations and actions that might take place in specific circumstances; for instance, graceful degradation in a case of primary data center outage, or what happens if a certain limit is exhausted.
-->

<a id="ref-idm45637754213704"></a><a id="ref-idm45637754216376"></a>SLA 是一组 SLI 的组合集，它定义了用户应该从服务中期望的整体行为。每个指标都有自己的特定值或一系列值。每一个可能的值都应该明确定义为“好”或“坏”。此外，所有将“好”变为“坏”的障碍值，反之亦然，应精确指定。一个好的 SLA 不仅代表保证列表，而且包含在特定情况下可能发生的所有可能的限制和行动；例如，在主要数据中心中断的情况下，或者如果某个限制耗尽会发生什么情况，会发生什么情况。

<!-- English original
Example SLA: “99% of all requests per one calendar year should be served in 200 ms A request should contain 10 chunks at maximum with no more than 2 megabytes of payload per chunk. All requests that exceed the limit will be served on a best-effort basis or entirely rejected.”
-->

示例 SLA：“每一个日历年的 99% 的请求应以 200 毫秒的速度提供服务请求应包含最多 10 个块，每块不超过 2 兆字节的有效负载。所有超过限制的请求都将以尽力或全部服务拒绝了。”

<!-- English original
This agreement contains four SLIs, namely:
-->

本协议包含四个 SLI，即：

<!-- English original
- Availability (% of requests per calendar year)
- Response time (milliseconds)
- Data chunk size limit (megabytes)
- Limit of the number of chunks (chunks per request)
-->

- 可用性（每个日历年的请求百分比）
- 响应时间（毫秒）
- 数据块大小限制（兆字节）
- 块数的限制（每个请求的块）

<!-- English original
<a id="ref-service_level_objective"></a>
-->

<a id="ref-service_level_objective"></a>

<!-- English original
### Service-Level Objective
-->

### 服务等级目标

<!-- English original
<a id="ref-idm45637754201768"></a><a id="ref-idm45637754200392"></a>Service-Level Objective (SLO) is absolutely the same set of SLIs that an SLA has but is much less strict and usually raises the bar of the existing SLA. The SLO is not what we need to have, but what we want to have.
-->

<a id="ref-idm45637754201768"></a><a id="ref-idm45637754200392"></a>服务等级目标 (SLO) 与 SLA 具有的 SLI 集绝对相同，但不太严格，并且通常会提高现有 SLA 的标准。SLO 不是我们需要拥有的，而是我们想要拥有的。

<!-- English original
Example: For the previously mentioned SLA, the availability indicator is set to 99%. For the SLO we might raise this value to 99.9%, and definition will look something like “99.9% of all requests per one calendar year should be served in 200 ms.”
-->

示例：对于前面提到的 SLA，可用性指标设置为 99%。对于 SLO，我们可能将此值提高到 99.9%，定义看起来像“每一年的 99.9% 的请求应该在 200 毫秒内完成。”

<!-- English original
The difference between SLA and SLO lies only in the strength of restrictions. Here we will use only the SLA term for simplicity; however, all the facts that we discuss further are also correct to the SLO term. We can use them interchangeably, except cases for which the difference is explicitly mentioned.
-->

SLA 和 SLO 之间的区别仅在于限制的强度。在这里，我们将仅使用 SLA 术语来简化；然而，我们进一步讨论的所有事实也符合 SLO 术语。我们可以互换使用它们，除了明确提及差异的情况。

<!-- English original
The principle that the user’s perspective is fundamental is very powerful and leads us to the understanding of vital service aspects. Knowing what is valuable for the customer provides a precise set of expectations that must be finally reflected in the SLA. And by being carefully crafted, the SLA can shed light on many dark corners of a project, predicting and preventing difficulties and obstacles.
-->

用户的观点是基本的原则是非常强大的，并引导我们了解重要的服务方面。了解对客户有价值的是一组精确的期望，最终必须反映在 SLA 中。通过精心设计，SLA 可以揭示项目的许多黑暗角落，预测和预防困难和障碍。

<!-- English original
<a id="ref-idm45637754198520"></a>But first, the SLA is designated as a reference point to understand how well a service is performing. Let’s distinguish which indicators we should use to form an agreement that serves that purpose. There might be hundreds of metrics that reflect a service’s state, but not all of them are appropriate for an SLA. Although the number of SLIs tends to be as minimal as possible, the final list of SLIs should cover all major user necessities.
-->

<a id="ref-idm45637754198520"></a>但首先，SLA 被指定为参考点，以了解服务的执行情况。让我们区分我们应该使用哪些指标来形成符合该目的的协议。可能有数百个反映服务状态的指标，但并非所有指标都适合 SLA。尽管 SLI 的数量往往尽可能少，但 SLI 的最终列表应涵盖所有主要用户必需品。

<!-- English original
Only two relatively simple questions should be answered positively to indicate that an investigated metric is a good candidate to be chosen or, otherwise, should definitely not be.
-->

只有两个相对简单的问题应该被肯定地回答，以表明一个被调查的指标是一个可以选择的好候选者，否则，绝对不应该是。

<!-- English original
- Is this metric visible to the user?
- Is this metric important enough to the user (and from their perspective as a service customer) that it needs to be at a certain level or inside a particular range?
-->

- 该指标对用户是否可见？
- 这个指标对用户（以及他们作为服务客户的角度）是否足够重要，以至于它需要处于特定水平或在特定范围内？

<!-- English original
When we add a metric to an SLA, we also need to be sure that the metric, as we express it, has the same meaning for both sides—that is, for the service owner and for the customer.
-->

当我们向 SLA 添加一个指标时，我们还需要确保该指标对双方具有相同的含义——即服务所有者和客户。

<!-- English original
If it seems impossible to stabilize initial SLA values due to frequent project changes, we might consider revisiting the list of included SLIs to verify that all indicators are not exposed internal specifics and measurable by the user.
-->

如果由于频繁的项目更改而无法稳定初始 SLA 值，我们可能会考虑重新访问包含的 SLI 列表，以验证所有指标都不是公开的，用户可以测量。

<!-- English original
For example, the SLA defined as the following:
-->

例如，SLA 定义如下：

<!-- English original
> 99.9% of all requests per one calendar year should be served in 200 ms with no more than 1,000 requests per second.
-->

> 每一年的所有请求中，99.9% 的请求应以 200 毫秒的速度提供服务，每秒不超过 1,000 个请求。

<!-- English original
At first glance, this is all correct: we have both guarantees and limitations. In reality, this limitation (or the Throughput SLI) has a fundamental difficulty: it has more than one interpretation that can lead to agreement misunderstanding, the disclosure of internal metrics, and frequent value changes.
-->

乍一看，这一切都是正确的：我们有保证和限制。实际上，这种限制（或吞吐量 SLI）有一个根本的困难：它有不止一种解释，可能导致协议误解、内部指标的披露和频繁的价值变化。

<!-- English original
For the end user, the only case for which this throughput statement is meaningful is when the service is used by this customer exclusively. So they might understand this limitation as meaning that designated throughput is the one that is provisioned for them personally. But the SLA does not state this explicitly, and a user can only guess whether their understanding is correct.
-->

对于最终用户，此吞吐量声明有意义的唯一情况是该客户仅使用该服务。因此，他们可能会将此限制理解为指定的吞吐量是为他们个人提供的。但 SLA 没有明确说明这一点，用户只能猜测他们的理解是否正确。

<!-- English original
Another interpretation of 1,000 RPS (requests per second) is the “required amount of overall service capacity,” which might be meaningful for engineers who will design and support this service but is useless for the users, because a user will never know how much capacity is being used by others and how much of the 1,000 RPS is available for them.
-->

1,000 RPS（每秒请求）的另一种解释是“所需的整体服务容量”，这对于设计和支持此服务但对用户无用的工程师来说可能是有意义的，因为用户永远不会知道其他人使用了多少容量以及有多少 1,000 RPS 可供他们使用。

<!-- English original
Finally, the 1,000 RPS can be treated as a value that shows the current service capacity. And if the performance of the service or hardware is changed, the value in the SLA will be updated accordingly.
-->

最后，1,000 RPS 可以被视为显示当前服务容量的值。如果服务或硬件的性能发生变化，SLA 中的值将相应更新。

<!-- English original
If we want to clearly express that we want to limit the amount of incoming traffic, we can slightly adjust the SLA and say that every customer is provided with its dedicated throughput capacity:
-->

如果我们想清楚地表达我们想要限制传入流量，我们可以稍微调整 SLA 并说每个客户都获得了其专用的吞吐量容量：

<!-- English original
> 99.9% of all requests per one calendar year should be served in 200 ms with no more than 1,000 requests per second from a single user account.
-->

> 每一个日历年的所有请求中有 99.9% 应在 200 毫秒内处理，每秒不超过 1,000 次来自单个用户帐户的请求。

<!-- English original
Now, this number is measurable on the user side and independent from the hardware and software capabilities. We can calculate how many users we can serve and are able to add more capacity and change software without touching the SLA.<a id="ref-idm45637754178424"></a>
-->

现在，这个数字在用户方面是可以测量的，并且独立于硬件和软件的功能。我们可以计算出我们可以服务多少用户，并且能够在不触及 SLA 的情况下添加更多容量和更改软件。<a id="ref-idm45637754178424"></a>

<!-- English original
<a id="ref-establishing_slas_for_internal_components"></a>
-->

<a id="ref-establishing_slas_for_internal_components"></a>

<!-- English original
## Establishing SLAs for Internal Components
-->

## 为内部组件建立 SLA

<!-- English original
<a id="ref-ch09.html3"></a><a id="ref-ch09.html4"></a>What if the service is not an end-customer-facing one. Should it have its own SLA, too? To clarify the “Yes” answer, let’s play with an imaginary message distribution service (see [Figure 9-1](#ref-message_distribution_service_components_r)) that consists of the following four main components:
-->

<a id="ref-ch09.html3"></a><a id="ref-ch09.html4"></a>如果该服务不是面向最终客户的服务，该怎么办。它也应该有自己的 SLA 吗？为了澄清“是”的答案，让我们玩一个虚构的消息分发服务（参见 [图 9-1](#ref-message_distribution_service_components_r)），该服务由以下四个主要组件组成：

<!-- English original
**Data receiver**
-->

**数据接收器**

<!-- English original
Accepting and registering messages
-->

接受和注册消息

<!-- English original
**Data transformer**
-->

**数据变压器**

<!-- English original
Adjusting message content with data from separate external sources
-->

使用来自单独外部来源的数据调整消息内容

<!-- English original
**Distributor**
-->

**分销商**

<!-- English original
Delivering messages to multiple endpoints
-->

将消息传递到多个端点

<!-- English original
**Consumer**
-->

**消费者**

<!-- English original
Receiving data from the endpoint over a “publisher–subscriber” model
-->

通过“发布者-订阅者”模型从端点接收数据

<!-- English original
<a id="ref-message_distribution_service_components_r"></a>
-->

<a id="ref-message_distribution_service_components_r"></a>

<!-- English original
![Message distribution service components relationship](assets/ssre_0901.png)
-->

![消息分发服务组件关系](assets/ssre_0901.png)

<!-- English original
<em>Figure 9-1. Message distribution service components relationship</em>
-->

<em>图 9-1　消息分发服务组件关系</em>

<!-- English original
At the moment, this system is working fine: no errors, no alarms.
-->

目前，该系统工作正常：没有错误，没有告警。

<!-- English original
One day, one of the top project managers comes to us and poses the following: “One of the projects we are working on now uses the ‘message distribution service.’ From time to time, we will need to send a huge amount of data in a short time period. Can we use this service as it is, or how should we adjust its capacity in order to handle the new traffic?
-->

有一天，一位顶级项目经理来找我们并提出以下问题：我们应该如何调整其容量以处理新的流量？

<!-- English original
Let’s work this out gradually. Having an actual number for the data amount is handy. Let’s say that the forecasted traffic will be three times higher than the maximum known peak-time value. However, this knowledge will not provide us with a clear understanding of whether we will be able to handle such growth. The reason is simple: even if we know how much data is managed by the service right now during peak times, we would still need to know the <a id="ref-idm45637754167048"></a>breakpoint at which we reach the service’s capacity limit to be able to compare it with the forecast.
-->

让我们逐步解决这个问题。拥有数据量的实际数字非常方便。假设预测的流量将是已知的最大峰值时间值的三倍。然而，这些知识并不能让我们清楚地了解我们是否能够处理这种增长。原因很简单：即使我们知道在高峰时段现在由服务管理了多少数据，我们仍然需要知道 <a id="ref-idm45637754167048"></a> 达到服务容量极限的断点才能将其与预测进行比较。

<!-- English original
Our message distribution service has several components. The slowest component is the one that dictates overall service capacity: the “strength of the chain is determined by the weakest link.” So now we need to spend some time to establish a performance-testing environment and identify breakpoints<sup><a id="ref-ch09fn2-marker"></a>[2](#ref-ch09fn2)</sup> for every component separately and determine which component is the bottleneck.
-->

我们的消息分发服务有几个组件。最慢的组件是决定整体服务能力的一个组成部分：“链条的强度是由最薄弱的环节决定的”。所以现在我们需要花一些时间来建立一个性能测试环境，并分别为每个组件确定断点<sup><a id="ref-ch09fn2-marker"></a>[2](#ref-ch09fn2)</sup>，并确定哪个组件是瓶颈。

<!-- English original
So far, we have data that will tell us about traffic-handling possibilities: the number of messages that can be consumed without errors. And if it is fine, we are ready to go on to announce that no changes are required. That would be a great scenario if we had planned such growth in advance. Otherwise, if we can serve three times more traffic without rescaling, and service consists of more than one host (undividable resource unit), it might mean that up until now two-thirds of all allocated resources were never used, which might raise a question about cost efficiency. But that is a different story, and hopefully it is not the case.
-->

到目前为止，我们有数据可以告诉我们流量处理的可能性：可以无错误地使用的消息的数量。如果没问题，我们准备继续宣布不需要更改。如果我们提前计划了这样的增长，那将是一个很好的场景。否则，如果我们可以在不重新扩展的情况下提供三倍多的流量，并且服务包含多个主机（不可分割的资源单元），则可能意味着到目前为止，所有已分配资源的三分之二从未使用过，这可能会引发有关成本效率的问题。但这是一个不同的故事，希望情况并非如此。

<!-- English original
Comparison of the test results and the forecast reveals that we can deal only with half of the expected growth. And we now, as per the new request, need to at least double throughput.
-->

测试结果和预测的比较表明，我们只能处理预期增长的一半。而我们现在，根据新的要求，至少需要将吞吐量加倍。

<!-- English original
This is a relatively simple task. Traditionally, to solve such a problem SysAdmins determine the critical system resource—like CPU, memory, disk, network I/O, and so on—that is used the most, and that is the one that actually needs to be doubled. Then, they accordingly request new hardware to cover necessity. And there is nothing wrong with this approach. However, there is something else that is lying outside of its scope and hence not counted.
-->

这是一个相对简单的任务。传统上，为了解决这样的问题，系统管理员确定了使用最多的关键系统资源（如 CPU、内存、磁盘、网络 I/O 等）。然后，他们相应地要求新的硬件来涵盖必要性。这种方法没有任何问题。然而，还有一些东西在它的范围之外，因此不被计算在内。

<!-- English original
From the SRE point of view, we were missing additional service-specific restrictions without which we cannot scale our service accurately.
-->

从 SRE 的角度来看，我们缺少额外的服务特定限制，没有这些限制，我们就无法准确地扩展我们的服务。

<!-- English original
For our imaginary service, the goal is to pass a number of messages throughout from the entry point to the final consumer in a reasonable amount of time. Each component has only a limited time that it can stay inside each component before it will be sent to the next component. And this is our specific restriction: the time limit per component. Without such a limitation, during the traffic growth, some messages can be delayed or stuck for a very long time somewhere in the middle. This problem would not be visible; delayed messages are not marked as problematic because they do not raise any errors. They don’t raise errors just because we don’t know what duration is “good” and what isn’t.
-->

对于我们想象的服务，目标是在合理的时间内将一系列消息从入口点传递到最终消费者。每个组件只有有限的时间，它可以留在每个组件内部，然后将其发送到下一个组件。这是我们的具体限制：每个组件的时间限制。没有这样的限制，在流量增长的过程中，一些消息可能会在中间的某个地方延迟或卡住很长时间。这个问题不可见；延迟消息不会被标记为有问题，因为它们不会引发任何错误。他们不会仅仅因为我们不知道什么持续时间是“好”和什么不知道而引发错误。

<!-- English original
To overcome this inconvenience, we should express the overall delivery time in a particular time value. Then, we should assign the portion of it to the specific component and, again, define it in the exact time value. Here, we are correcting the meaning of a breakpoint for the performance testing procedure. What we need is not the number of messages that we can receive without errors, but how many messages this component is able to pass through such that every message been processed for no longer than the defined time limit. Establishing these limits usually decreases the previously calculated capacity even further.
-->

为了克服这种不便，我们应该在特定时间值中表达总交货时间。然后，我们应该将其部分分配给特定组件，并再次以确切的时间值定义它。在这里，我们正在纠正性能测试程序断点的含义。我们需要的不是我们可以毫无错误地接收到的消息的数量，而是该组件能够通过多少消息，使得每条消息的处理时间都不超过定义的时间限制。建立这些限制通常会进一步降低先前计算的容量。

<!-- English original
Time constraint per component is nothing but another SLI (“Passing time”) and its value is determined for every component individually. Also, each component has other valuable indicators such as “Availability” and “Response time.” When combined they form a per-component SLA.
-->

每个组件的时间限制只不过是另一个 SLI（“经过时间”），并且它的值是为每个组件单独确定的。此外，每个组件还有其他有价值的指标，例如“可用性”和“响应时间”。当组合时，它们形成每个组件的 SLA。

<!-- English original
Now we have an SLA of two natures. The first is the one that we mentioned earlier, which covers the entire service and is exposed to the services’ customers. We will use it to observe the overall service behavior.
-->

现在我们有两个性质的 SLA。第一个是我们之前提到的，它涵盖了整个服务并暴露给服务的客户。我们将使用它来观察整体的服务行为。

<!-- English original
The other one is the per-component SLA. It is not presented to the services’ end users; however, it allows us to determine the relationship between components, helps to identify quickly which component caused difficulties to the overall service, and is used to precisely scale the component. Its SLI’s values can (and should) be used during performance testing as limits to identify the correct breakpoint.
-->

另一种是每个组件的 SLA。它不提供给服务的最终用户；但是，它使我们能够确定组件之间的关系，帮助快速确定哪个组件对整个服务造成了困难，并用于精确缩放组件。它的 SLI 值可以（并且应该）在性能测试期间用作确定正确断点的限制。

<!-- English original
For our toy service, the breakpoint will be identified as a maximum throughput at which a component will meet the following demands:
-->

对于我们的玩具服务，断点将被识别为组件满足以下需求的最大吞吐量：

<!-- English original
- 100% of requests get responses faster than the certain limit.
- No errors occurred.
- 100% of messages are sent to the next component such that every message met its time limitations.
-->

- 100% 的请求比特定限制更快地获得响应。
- 没有发生错误。
- 100% 的消息被发送到下一个组件，以便每条消息都符合其时间限制。

<!-- English original
Keep in mind that all three criteria must be verified simultaneously, because receiving messages and sending them further might be done asynchronously by different processes, and the good condition of one metric does not mean the same status of the other.
-->

请记住，所有三个标准都必须同时验证，因为接收消息并进一步发送它们可能会通过不同的进程异步完成，而一个指标的良好条件并不意味着另一个指标的相同状态。

<!-- English original
Back to our scaling. We previously said that we need to double the throughput. Now, this statement needs to be revised because we changed the testing procedure by appending new requirements, and the results might not be the same as before.
-->

回到我们的缩放。我们之前说过我们需要将吞吐量翻倍。现在，需要修改此语句，因为我们通过附加新要求更改了测试程序，结果可能与以前不同。

<!-- English original
The forecasted input will be received by the first “Data receiver” component. Knowing particular values of expected traffic and component performance metrics, we can finally estimate required capacity adjustments. We can calculate the potential maximum capacity we have now, the required capacity that can handle the maximum traffic expected, and then find the delta between the two. But this will be true only to the “Data receiver” because the forecasted input defines the size for this component only.
-->

预测的输入将由第一个“数据接收器”组件接收。了解预期流量和组件性能指标的特定值，我们最终可以估计所需的容量调整。我们可以计算出我们现在拥有的潜在最大容量，可以处理预期最大流量的所需容量，然后找到两者之间的增量。但这仅适用于“数据接收器”，因为预测的输入仅定义此组件的大小。

<!-- English original
Do not forget that, for instance, doubling the throughput for a component does not necessarily mean that we need to double its fleet. Not all components scale linearly, so for some of them, it will be enough to add only a few machines. For others, it might require adding much more than double the number of hosts.
-->

不要忘记，例如，将组件的吞吐量翻倍并不一定意味着我们需要将其队列翻倍。并非所有组件都线性扩展，因此对于其中一些组件，只需添加几台机器就足够了。对于其他人来说，它可能需要增加两倍以上的主机数量。

<!-- English original
But what about the next component? In the same way, we can calculate its current capacity, but we don’t know how much data it will receive from the previous one. We can assume that its traffic will increase according to the growth of the previous component’s input, but this would be only an assumption, which might have nothing to do with reality.
-->

但是下一个组件呢？同样，我们可以计算它的当前容量，但我们不知道它将从上一个数据中获得多少数据。我们可以假设它的流量会根据前面组件输入的增长而增加，但这只是一个假设，这可能与现实无关。

<!-- English original
Knowing what a component does, we can perform a set of experiments that will establish a ratio between the input and output of the component.
-->

了解组件的作用，我们可以执行一组实验，以确定组件的输入和输出之间的比率。

<!-- English original
Now we can approximate the amount of input data for every individual component from the originally forecasted amount. For example, if the input/output ratio for the “Data transformation” component is 1:2, and 1:1 for the “Data receiver,” it means that for every original megabyte of messages, the “Distributor” will get two.
-->

现在我们可以从最初预测的数量中近似每个组件的输入数据量。例如，如果“数据转换”组件的输入/输出比率为 1:2，而“数据接收器”为 1:1，则表示对于每兆字节的消息，“分发者”将获得两个。

<!-- English original
<a id="ref-idm45637754154744"></a>Before we move on, we should say a few more words about the bottleneck component. We keep track of it for a single reason: the bottleneck is the first component that will experience difficulties in case of traffic growth. In other words, if this component is overloaded, the entire service has a problem. Why do bottlenecks exist if we scale every component to the maximum performance and throughput needed?
-->

<a id="ref-idm45637754154744"></a>在我们继续之前，我们应该再说几句关于瓶颈组件的话。我们跟踪它的原因是：瓶颈是在交通增长的情况下会遇到困难的第一个组成部分。换句话说，如果这个组件超载，整个服务就会出现问题。如果我们将每个组件扩展到所需的最大性能和吞吐量，为什么会存在瓶颈？

<!-- English original
There are two factors. The first is that some components will be a bit overscaled. For example, if a single host can handle 1 million messages per minute, but the traffic is 1.1 million, adding the second host will leave 90% of its capacity (or 45% overall) unused. And this component will be fine until traffic reaches the 2 million messages per minute rate. But the other part of the service, in contrast, may already utilize its capacity up to 95% processing the same 1.1 million messages. The second factor is the input/output ratio. If for the first component the growth of incoming traffic is small but the rate is high, the input to the next component might increase significantly and might require our attention.
-->

有两个因素。首先是一些组件会有点过大。例如，如果单个主机每分钟可以处理 100 万条消息，但流量为 110 万条，则添加第二台主机将保留其 90% 的容量（或整体 45%）未使用。在流量达到每分钟 200 万条消息速率之前，此组件将很好。但相比之下，服务的另一部分可能已经利用其处理相同 110 万条消息的容量高达 95%。第二个因素是输入/输出比率。如果对于第一个组件，传入流量的增长很小，但速度很高，则下一个组件的输入可能会显着增加，可能需要我们的关注。

<!-- English original
The bottleneck is the component that in comparison with others has minimal difference between current load and maximum available capacity, is very sensitive to traffic changes, and is the first that will be overloaded.
-->

瓶颈是与其他组件相比，当前负载和最大可用容量之间差异最小的组件，对流量变化非常敏感，并且是第一个将超载的组件。

<!-- English original
Returning to our story, to illustrate how the bottleneck identification works, let’s imagine that the forecasted load peak is 1,000 RPS; the components’ capacity after rescaling is as follows:
-->

回到我们的故事，说明瓶颈识别的工作原理，让我们想象一下预测的负载峰值是 1,000 rps；重新缩放后的组件容量如下：

<!-- English original
- Data receiver: 1,300 RPS
- Data transformer: 1,250 RPS
- Distributor: 1,100 RPS
-->

- 数据接收器：1,300 rps
- 数据变压器：1,250 rps
- 分销商：1,100 rps

<!-- English original
With this information, we now have located a bottleneck; it is the Distributor because its performance is closest to the forecasted peak and, in spite of the Data receiver capabilities service, will work fine only until the load is less than 1,100 RPS. The next bottleneck is the Data transformer because it is the closest component to the current bottleneck, and so on.
-->

有了这些信息，我们现在已经找到了瓶颈；它是分销商，因为它的性能最接近预测的峰值，尽管具有数据接收功能服务，但只有在负载小于 1,100 rps 之前才能正常工作。下一个瓶颈是数据转换器，因为它是最接近当前瓶颈的组件，依此类推。

<!-- English original
So far, we know the following:
-->

到目前为止，我们知道以下几点：

<!-- English original
- Where the bottleneck is. And we can predict where the bottleneck will relocate from where it is now (literally this means that now we know the next slowest component, the next after that one, and so on).
- Expectations for every component (number of messages that can be processed by a single application instance and the expected amount of time that message can spend inside this component—literally an SLA).
- Per-component incoming/outgoing traffic ratio. We can predict the traffic volume between components and fit capacities accordingly.
- The overall and per-component capacity and how much of it is actually in use. We are also able to predict capacity drops in case of a variety of outages and make resource reservations accordingly.<sup><a id="ref-ch09fn3-marker"></a>[3](#ref-ch09fn3)</sup>
-->

- 瓶颈在哪里。我们可以预测瓶颈将从现在的位置重新定位（字面意思是现在我们知道下一个最慢的组件，下一个组件，等等）。
- 对每个组件的期望（可以由单个应用程序实例处理的消息数量以及该消息在该组件内花费的预期时间量——字面意思是 SLA）。
- 每组件传入/传出流量比。我们可以相应地预测组件之间的流量和拟合容量。
- 整体和每组件容量以及实际使用量。我们还能够在各种中断情况下预测容量下降，并相应地进行资源预留。<sup><a id="ref-ch09fn3-marker"></a>[3](#ref-ch09fn3)</sup>

<!-- English original
Our scaling calculations are based on the forecasted values. Keep in mind that the real traffic can have different characteristics. Continuously tracking available capacity along with the knowledge of whether all components stay within their SLAs will clearly tell us how “good” our service is doing.
-->

我们的缩放计算基于预测值。请记住，实际流量可能具有不同的特征。持续跟踪可用容量以及了解所有组件是否留在其 SLA 中的知识将清楚地告诉我们我们的服务有多“好”。

<!-- English original
The real-world scenario can become more complicated. There might be more than one SLA per service because we might have several data types, and each of them might need to be treated differently ([Figure 9-2](#ref-components_relationship_in_terms_of_slas)). In our case, different messages might have different priorities and processing-time restraints. Without an individual SLA for each priority, it would be tough to say what we should do if there is a growth in the load from only one of the data types even though this might affect the others.
-->

现实世界的场景可能会变得更加复杂。每个服务可能有不止一种 SLA，因为我们可能有几种数据类型，而且它们中的每一种都可能需要以不同的方式处理（[图 9-2](#ref-components_relationship_in_terms_of_slas)）。在我们的案例中，不同的消息可能具有不同的优先级和处理时间限制。如果没有每个优先级的单独 SLA，很难说如果只有一种数据类型的负载增加，即使这可能会影响其他数据类型，我们应该怎么做。

<!-- English original
<a id="ref-components_relationship_in_terms_of_slas"></a>
-->

<a id="ref-components_relationship_in_terms_of_slas"></a>

<!-- English original
![Components relationship in terms of SLAs and traffic patterns for two message types.](assets/ssre_0902.png)
-->

![两种消息类型的 SLA 和流量模式方面的组件关系。](assets/ssre_0902.png)

<!-- English original
<em>Figure 9-2. Components relationship in terms of SLAs and traffic patterns for two message types</em>
-->

<em>图 9-2　两种消息类型的 SLA 和流量模式中的组件关系</em>

<!-- English original
Here’s a short example: due to high load spikes in high-priority messages, other message deliveries will be slowed down from a few seconds to several minutes. The key question then is, is a delay of several minutes acceptable?” By applying the “divide and conquer” principle, we declare specific criteria for every type separately, and if we know exact barrier values and can quickly identify “good” and “bad” values, there will be no problem taking the right action. Otherwise, we will fall into a state of not knowing and can only guess what to do or whether we should do anything at all.
-->

这是一个简短的例子：由于高优先级消息中的高负载峰值，其他消息传递将从几秒钟减慢到几分钟。那么关键的问题是，几分钟的延迟可以接受吗？” 通过应用“分而治之”原理，我们分别为每种类型声明特定的标准，如果我们知道确切的障碍值并快速识别出“好”和“坏”的值，就不会有任何问题采取正确的行动，否则，我们将陷入不知道的状态，只能猜测到什么做或我们是否应该做任何事情。

<!-- English original
Establishing SLAs for internal components helps to clarify the relationship between them and precisely coordinate their interaction. This is true not just across components but also across big services. SREs mostly focus on service efficiency and quality tracking what matters to the user. Service architecture and particular applications used are secondary, at least until a service delivers results according to a user’s expectations.
-->

为内部组件建立 SLA 有助于阐明它们之间的关系并精确地协调它们的交互。这不仅是跨组件的，而且在大型服务中也是如此。SRE 主要关注服务效率和质量跟踪对用户来说重要的事情。服务架构和使用的特定应用程序是次要的，至少在服务根据用户的期望提供结果之前。

<!-- English original
And this is still not the end of the story!<a id="ref-idm45637754128264"></a><a id="ref-idm45637754127176"></a>
-->

而这还不是故事的结局！<a id="ref-idm45637754128264"></a><a id="ref-idm45637754127176"></a>

<!-- English original
<a id="ref-understanding_external_dependencies"></a>
-->

<a id="ref-understanding_external_dependencies"></a>

<!-- English original
## Understanding External Dependencies
-->

## 了解外部依赖

<!-- English original
<a id="ref-ch09.html5"></a><a id="ref-ch09.html6"></a>As you might recall, the “Data transformer” component in the course of its work adjusts messages’ content with information from separate external sources. These sources are called external dependencies. The difference between a dependency and the services’ components we have been discussing up to this point is that as opposed to a component, we cannot control a dependency and its behavior. Here, “Data transformer” is playing the role of a customer, and these external services are just a set of “black boxes.”
-->

<a id="ref-ch09.html5"></a><a id="ref-ch09.html6"></a>您可能还记得，“Data Transformer”组件在其工作过程中使用来自不同外部来源的信息调整消息的内容。这些源称为外部依赖项。到目前为止，我们一直在讨论的依赖性和服务组件之间的区别在于，与组件相反，我们无法控制依赖项及其行为。在这里，“数据转换器”扮演着客户的角色，而这些外部服务只是一组“黑匣子”。

<!-- English original
From this perspective, the question is, “What capacity can these external services provide and how will their limitations affect our component’s performance and scalability?” We want to know what we can expect, and, technically, we are asking for an SLA. We need this to understand whether we can use the service as a dependency, or we need to look around to find another solution for our task. The provided SLA will give us a clue about available limitations (like request size), performance (like response time), and availability, but still, how is our component performance affected by this and does it suit our needs?
-->

从这个角度来看，问题是“这些外部服务可以提供什么能力，它们的限制将如何影响我们组件的性能和可扩展性？” 我们想知道我们可以期待什么，而且，从技术上讲，我们正在要求 SLA。我们需要这个来理解我们是否可以将服务用作依赖项，或者我们需要环顾四周，为我们的任务找到另一个解决方案。提供的 SLA 将为我们提供有关可用限制（如请求大小）、性能（如响应时间）和可用性的线索，但是，我们的组件性能如何受此影响以及它是否适合我们的需求？

<!-- English original
If we imagine that we are SysAdmins who care mostly about service health and load and have nothing to do with SLAs—which, by the way, may not exist at all—the question we asked will be very tough to answer. However, knowing precise requirements for our own service (while we change our point of view closer to an SRE perspective), we can easily compare the values between SLAs that will direct us to the answer. Let’s see. If, for example, the requirement to pass a message through the Data transformer component is 50 ms and we spend half of this time on internal manipulations only, we have 25 more milliseconds that we can designate to requesting data from the external source. By having an SLA for that source that states the response time should be less than 20 ms, we can confidently say that it is safe to use this service as a dependency.
-->

如果我们想象我们是主要关心服务健康和负载并且与 SLA 无关的系统管理员——顺便说一句，我们提出的问题可能根本不存在——我们提出的问题将很难回答。但是，了解我们自己服务的精确要求（虽然我们将我们的观点更接近 SRE 观点），我们可以轻松比较将我们引向答案的 SLA 之间的值。让我们看看。例如，如果通过数据转换器组件传递消息的要求是 50 毫秒，而我们仅将一半时间用于内部操作，我们可以指定用于从外部源请求数据的 25 毫秒。通过为该源说明响应时间应少于 20 毫秒的 SLA，我们可以自信地说将此服务用作依赖项是安全的。

<!-- English original
As another example, it might be a stated capacity limitation that the dependency could serve only 900 RPS per customer account, and if the previously discussed 1,000 RPS of the forecasted peak value is still applied, we will either need to ask to raise the limit or to look for another solution.
-->

作为另一个例子，依赖关系可能每个客户帐户只能提供 900 RPS 的容量限制，如果之前讨论的 1,000 RPS 的预测峰值仍然应用，我们要么需要提高限制，要么需要寻找另一种解决方案。

<!-- English original
The final case worth mentioning is when the performance of the dependency dictates our own component throughput. Suppose that without dependency the Data transformer can process 2,000 requests per second. If the performance of the external source is 1,100 RPS, the Data transformer will be limited by its performance to the same amount of 1,100 RPS. We’re definitely able to use this service as it is, but we should keep in mind that the performance of our component is limited not by its own performance or capacity, but by the external dependency capabilities. This is a very important point because if we, someday, will need to scale up throughput of the Data transformer higher than 1,100 RPS, changes on its capacity will not make sense.
-->

最后一个值得一提的情况是，依赖的性能决定了我们自己的组件吞吐量。假设没有依赖关系，数据转换器每秒可以处理 2,000 个请求。如果外部源的性能为 1,100 RPS，则数据变压器将受其性能限制为 1,100 RPS 的相同量。我们绝对能够按原样使用此服务，但我们应该记住，我们组件的性能不受其自身性能或容量的限制，而在于外部依赖功能。这是一个非常重要的点，因为如果有一天我们需要将数据转换器的吞吐量扩大到 1,100 rps 以上，其容量的变化就没有意义了。

<!-- English original
As is demonstrated here, we now can not only say whether we can use this service, but we’re also able to predict whether we will reach the dependency’s limits and if so, in what circumstances it would happen.
-->

正如这里所展示的，我们现在不仅可以说我们是否可以使用这项服务，而且我们还能够预测我们是否会达到依赖的极限，如果可以，它会在什么情况下发生。

<!-- English original
Another aspect of the external dependency is the tightness of a relationship between our component and this service—in other words, how an external service outage will reflect on our component performance and availability. To demonstrate the meaning of tightness, let’s look at a couple of examples.
-->

外部依赖性的另一个方面是我们的组件和服务之间的关系的紧密性——换句话说，外部服务中断将如何反映我们的组件性能和可用性。为了证明紧绷的含义，让我们看几个例子。

<!-- English original
<a id="ref-idm45637754122472"></a>The most widely used external dependency is Domain Name System (DNS). If a component is frequently resolving domain names, an outage of the DNS might paralyze it completely and the entire service will be affected. The less expected scenario is when only a part of the service experiences difficulties. The entire service can also be affected, but this time it might be a bit more difficult to trace the source of a problem.
-->

<a id="ref-idm45637754122472"></a>最广泛使用的外部依赖是域名系统（DNS）。如果组件经常解析域名，DNS 的中断可能会完全瘫痪，整个服务将受到影响。不太预期的情况是只有一部分服务遇到困难。整个服务也可能受到影响，但这一次可能会更难追踪问题的根源。

<!-- English original
<a id="ref-idm45637754121048"></a>For the second example, we will discuss a less frequently used service called Lightweight Directory Access Protocol (LDAP). If we assume that the service calls LDAP only a few times during the start, the only moment during which our component can potentially be affected is while the service is starting or restarting.
-->

<a id="ref-idm45637754121048"></a>对于第二个示例，我们将讨论一个不太常用的服务，称为轻量级目录访问协议 (LDAP)。如果我们假设服务在启动期间只调用 LDAP 几次，那么我们的组件可能会受到影响的唯一时刻是服务正在启动或重新启动。

<!-- English original
Overall, the tightness of the relationship between the component and LDAP service is very low compared to the one between the component and DNS. Both services can affect their dependents, but the severity of a failure event is significantly different.
-->

总体而言，与组件和 DNS 之间的关系相比，组件和 LDAP 服务之间关系的紧密性非常低。这两种服务都可以影响其家属，但故障事件的严重程度存在显着差异。

<!-- English original
To visualize a dependency relationship, let’s make a list of all of the external services we are using along with their SLAs and potential outage effects. Having it readily at hand in an emergency such as a fire could be critical. It could save you many priceless minutes that otherwise would be wasted figuring out influences on the fly. You should update it every time you add a new major feature or a new dependency.
-->

为了可视化依赖关系，让我们列出我们正在使用的所有外部服务及其 SLA 和潜在的中断效应。在火灾等紧急情况下随时准备好它可能是至关重要的。它可以为您节省许多无价的时间，否则将浪费在飞行中弄清楚影响。每次添加新的主要功能或新的依赖时，都应该更新它。

<!-- English original
From the SLA perspective, we need to make sure that our service’s promised level of reliability is not higher than the lowest level among all direct dependencies. If we noticed that this might be the case, we need to either downgrade the SLA or find a technical solution to mitigate the difference. For that purpose, in some cases, we might develop a thin intermediate layer with, for example, caching or replication. Keep in mind that we may compare only directly related dependencies and that the service is depending not only on software, but also on hardware, power supplies, a network provider, and so forth, and they all have their own availability limitations that can affect us.
-->

从 SLA 的角度来看，我们需要确保我们的服务承诺的可靠性水平不高于所有直接依赖项中的最低水平。如果我们注意到可能是这种情况，我们需要降级 SLA 或找到技术解决方案来减轻差异。为此，在某些情况下，我们可能会开发一个薄的中间层，例如缓存或复制。请记住，我们可能仅比较直接相关的依赖关系，并且该服务不仅取决于软件，还取决于硬件、电源、网络提供商等，它们都有自己的可用性限制，可能会影响我们。

<!-- English original
Even at this point, the understanding of whether the service is okay heavily depends on a personal point of view. The outage of a single dependency that blocks part of the service will be treated as a big problem by the classic SysAdmin role, but for SREs this service might appear to be only partially affected or even totally fine. For our messaging case, an outage of the “Data transformation” dependency might block this component entirely (service outage for SysAdmins). But even if we still can receive new messages and store them for a while, the high-priority messages would be affected immediately in terms of delivery timing. However, the low-priority traffic might not be affected at all (for SRE, service is only partially affected). Moreover, if there is no high-priority traffic at the moment, the service is totally fine (unless we are not breaching delivery time limits for the low-priority messages).
-->

即使在这一点上，对服务是否正常的理解在很大程度上取决于个人的观点。阻止部分服务的单个依赖项的中断将被经典的 sysadmin 角色视为一个大问题，但对于 SRE，此服务似乎只是部分受影响甚至完全正常。对于我们的消息传递案例，“数据转换”依赖项的中断可能会完全阻止此组件（系统管理员的服务中断）。但即使我们仍然可以接收新消息并存储一段时间，高优先级消息也会立即受到影响的交付时间。但是，低优先级流量可能根本不会受到影响（对于 SRE，服务仅受到部分影响）。此外，如果目前没有高优先级流量，则服务完全正常（除非我们没有违反低优先级消息的交付时间限制）。

<!-- English original
Now we see how the new viewpoint can dramatically change the way we understand the current service condition. Interestingly, when we actually write down the ideas of what we expect from a service and begin to collect related data to measure what we have in reality, it usually turns out that the service is not doing as well as we believed it was doing.
-->

现在我们看到新观点如何极大地改变我们理解当前服务条件的方式。有趣的是，当我们真正写下我们对服务的期望并开始收集相关数据以衡量我们在现实中所拥有的东西时，通常会发现该服务的功能不如我们认为的那样。

<!-- English original
Measured results are different because, without an SLA, we can count only these problems that somebody complained about. And in our mind, the service is doing well because there were only a few complaints in the past that appear to have been successfully resolved. The problem is that we did not receive complaints about all of the issues we actually have and, in reality, there might be a thousand cases in which end users just leave silently with a bad taste in their mouth.<a id="ref-idm45637754109800"></a><a id="ref-idm45637754100840"></a>
-->

测量结果是不同的，因为没有 SLA，我们只能计算有人抱怨的这些问题。在我们看来，这项服务做得很好，因为过去只有少数投诉似乎已成功解决。问题是我们没有收到关于我们实际存在的所有问题的投诉，实际上，最终用户可能会默默地离开，嘴里带着不好的味道。<a id="ref-idm45637754109800"></a><a id="ref-idm45637754100840"></a>

<!-- English original
<a id="ref-nontechnical_solutions"></a>
-->

<a id="ref-nontechnical_solutions"></a>

<!-- English original
## Nontechnical Solutions
-->

## 非技术解决方案

<!-- English original
<a id="ref-idm45637754112136"></a><a id="ref-idm45637754114952"></a>Technical solutions are not the limit of an SLA’s potential. SLAs will give you a hand in other fields as well. The SLA determines, for instance, the right time to hand a new service over to the SRE team to support. This can be as simple as, “If a product meets expectations (i.e., does not violate an SLA), the product is ready; otherwise, it is not.”
-->

<a id="ref-idm45637754112136"></a><a id="ref-idm45637754114952"></a>技术解决方案不是 SLA 潜力的限制。SLA 也会在其他领域为您提供帮助。例如，SLA 确定将新服务交给 SRE 团队进行支持的正确时间。这可以很简单，“如果产品符合预期（即，不违反 SLA），产品就准备好了；否则，它不是。”

<!-- English original
When we talk about the handover procedures, the first thing that comes to mind is a big checklist with dozens of bullet points. It covers all possible aspects of the service, from architecture decisions and comprehensive administration documentation to monitoring alarms and troubleshooting runbooks. However, having all these bullets checked hardly gives you a strong sense of confidence that it is ready to be taken over. Unless you are freezing all activities except transition preparations, that is a very unusual thing to do; you will never be 100% sure that there will be no unpleasant surprises.
-->

当我们谈论切换程序时，首先想到的是一个包含数十个要点的大清单。它涵盖了服务的所有可能方面，从架构决策和全面的管理文档到监控告警和故障排查运行手册。然而，检查所有这些子弹几乎不会给你一种强烈的信心，即它已经准备好被接管。除非你冻结了除过渡准备之外的所有活动，否则这是一件非常不寻常的事情；你永远不会 100% 确定不会有不愉快的惊喜。

<!-- English original
Consider the following. All new software projects will have some prerequisites long before they pass architecture review and a couple of proof-of-concept models have been built. When it is believed that an application is ready to be officially launched and begin serving live production traffic, both SLA and SLO counters are reset<sup><a id="ref-ch09fn4-marker"></a>[4](#ref-ch09fn4)</sup> and start to collect the real data. This is the starting point for the service condition measure. Because the SLA defines statements over time (the frequently used period is one calendar year), the project should last in this state a significant portion of this time (several months or a quarter) to collect enough data points that confirm that the service is stable enough and that there are no agreement violation risks.
-->

考虑以下几点。所有新的软件项目在通过架构审查之前就有一些先决条件，并且已经构建了几个概念验证模型。当相信应用程序已准备好正式启动并开始提供实时生产流量时，SLA 和 SLO 计数器都被重置<sup><a id="ref-ch09fn4-marker"></a>[4](#ref-ch09fn4)</sup> 并开始收集真实数据。这是服务条件测量的起点。由于 SLA 定义了随时间推移的声明（经常使用的时间段是一个日历年），因此该项目应在该状态下持续大部分时间（几个月或一个季度）以收集足够的数据点，以确认服务足够稳定且没有违反协议的风险。

<!-- English original
If we add an “expectations reaching” goal as an additional checklist point along with the alarms limitations (amount of alarms for a service during the time period; e.g., “No more than one alarm per two weeks”), we will be much more confident that service was not on fire for long enough before, that it is not on fire now, and that the developers team is able to maintain this state and it will not throw you a curveball.
-->

如果我们将“期望达到”目标与告警限制（在时间段内的服务告警量）相加，例如“每两周不超过一个告警”，我们将更有信心服务没有持续时间足够长的时间以前，它现在没有着火，开发人员团队能够保持这种状态，它不会给你一个曲线球。

<!-- English original
Similar to this example, you might put any task or idea through the SLA prism to see how impactful it is for your customer and treat it accordingly. This understanding will guide you not only about the points that need to be improved, but also about where further improvements are unnecessary and therefore you can switch your attention to something else. As an example, if your SLA stated the requirement of 99.9% availability, but for the last quarter the service is running as good as 99.999%, you do not need to do any more work on that service.
-->

与此示例类似，您可以通过 SLA Prism 将任何任务或想法放在 SLA Prism 中，以了解它对您的客户的影响力并相应地对待它。这种理解不仅会指导您需要改进的要点，还可以指导您需要进一步改进的地方，因此您可以将注意力转移到其他事情上。例如，如果您的 SLA 声明了 99.9% 可用性的要求，但在最后一个季度服务运行的好到 99.999%，您就不需要在该服务上做更多的工作。

<!-- English original
Now, let’s see how theory meets with practice.
-->

现在，让我们看看理论如何与实践相遇。

<!-- English original
<a id="ref-tracking_availability_level"></a>
-->

<a id="ref-tracking_availability_level"></a>

<!-- English original
## Tracking Availability Level
-->

## 跟踪可用性级别

<!-- English original
<a id="ref-ch09.html7"></a><a id="ref-ch09.html8"></a><a id="ref-ch09.html9"></a>All right, so let’s assume that we’ve successfully defined an SLA. But from a practical perspective, how should we track all of these numbers and percentiles?
-->

<a id="ref-ch09.html7"></a><a id="ref-ch09.html8"></a><a id="ref-ch09.html9"></a>好吧，假设我们已经成功定义了 SLA。但从实际的角度来看，我们应该如何跟踪所有这些数字和百分位数呢？

<!-- English original
Before jumping into the arithmetic, let’s clarify some meanings first.
-->

在跳入算术之前，让我们先澄清一些含义。

<!-- English original
Here, we need a list of all agreement violation conditions to take them all into account. Let’s name these conditions as “failures” to distinguish them from the “errors” we have been using previously. This separation is necessary to stress that we will not use these two terms interchangeably. Failures will contain not only errors, but also a variety of other events that, one way or the other, affect the availability metric. Moreover, the spectrum of included errors also needs to be restricted, because the “404 Not Found” HTTP error, for example, is more of notification rather than an actual error caused by service internals and hence should be removed from the list.
-->

在这里，我们需要一份所有违反协议条件的清单，以将它们全部考虑在内。让我们将这些条件命名为“失败”，无法将它们与我们之前使用的“错误”区分开来。这种分离对于强调我们不会互换使用这两个术语是必要的。失败不仅包含错误，还包含各种其他事件，这些事件以一种或另一种方式影响可用性指标。此外，包含错误的范围也需要限制，因为“404 未找到”HTTP 错误更多的是通知而不是服务内部引起的实际错误，因此应该从列表中删除。

<!-- English original
To return to our previous example, let’s say that for the high-priority traffic for the “Data receiver” component of the “Messaging bus” service the SLA is defined as follows:
-->

回到我们之前的例子，假设对于“消息总线”服务的“数据接收器”组件的高优先级流量，SLA 的定义如下：

<!-- English original
> We will process all messages marked with the high-priority flag within 10 ms in 99.9% of cases over a calendar year.
-->

> 在一个日历年中，我们将在 99.9% 的情况下处理所有标有高优先级标志的消息在 10 毫秒内。

<!-- English original
The list of failures, in this case, will contain the following:
-->

在这种情况下，故障列表将包含以下内容：

<!-- English original
- Messages that took longer to process than 10 ms.
- Messages unable to be processed due to internal service problems but not caused by incorrect incoming requests.
-->

- 处理时间超过 10 毫秒的消息。
- 由于内部服务问题而无法处理的消息，但不会由错误的传入请求引起。

<!-- English original
To track the ongoing availability level, we need to subtract the number of failures from the total amount of messages received.
-->

要跟踪持续可用性级别，我们需要从接收到的消息总量中减去失败的数量。

<!-- English original
> Here we are dealing with a single component and not with the entire “Message-passing bus.” As a result, we need to count the total messages locally from the component perspective even if we have a set of load balancers in front of it. You should use the data from load balancers to track the overall “Message-passing bus” SLA.
>
> The same is true for the error counters. Collecting error counters from the load balancers will definitely depict the real customer’s impact; however, at the same time, it will hide the actual errors amount happening in the component level and prevent us from reacting to them before they become visible from the outside.
-->

> 在这里，我们处理的是单个组件，而不是整个“消息传递总线”。因此，即使我们前面有一组负载均衡器，我们也需要从组件的角度在本地计算总消息。您应该使用来自负载均衡器的数据来跟踪整个“消息传递总线”SLA。
>
> 错误计数器也是如此。从负载均衡器收集错误计数器肯定会描述真实客户的影响；但是，与此同时，它将隐藏组件级别中发生的实际错误量，并防止我们在它们从外部变得可见之前对它们做出反应。

<!-- English original
So, let’s run the math. Our initial availability is equal to 100%. After the first 24 hours, we will collect all metrics, calculate a number of failures, and finally get the new availability value to start the next day with it.
-->

所以，让我们运行数学。我们的初始可用性等于 100%。在前 24 小时之后，我们将收集所有指标，计算一些故障，最终获得新的可用性值以开始第二天。

<!-- English original
If for the last day we receive 1 million messages and 200 of them were marked as failures for whatever reason, the availability would be reduced to 99.98%, calculated as follows:
-->

如果在最后一天我们收到 100 万条消息，其中 200 条由于某种原因被标记为失败，可用性将减少到 99.98%，计算如下：

<!-- English original
> 100% – (200 / 1,000,0000 × 100) = 99.98%
-->

> 100% – (200 / 1,000,0000 × 100) = 99.98%

<!-- English original
This calculation method will work fine to a certain extent, but it does have a few problems. The first one is that availability level changes in only one direction and once decreased will never recover.
-->

这种计算方法在一定程度上可以正常工作，但确实有一些问题。第一个是可用性水平仅在一个方向上发生变化，一旦降低就永远不会恢复。

<!-- English original
The second is that we do not take the “over time” distribution into account, which can lead to dramatic drops where it is not expected at all. For instance, suppose the traffic is served by two hosts fronted by a load balancer and there was a very quiet time period during which only 10 messages were sent for an entire day. What would happen to the statistics if one of the hosts begins producing errors for every received message? If all 10 messages were sent back to back, they were equally spread between the hosts and half of them failed. The load balancer resent them to the other host and finally all 10 were successfully delivered. From the calculation perspective, it would be a huge availability drop:
-->

第二个是我们没有考虑“随着时间的推移”分布，这可能会导致根本无法预期的大幅下降。例如，假设流量由两台主机提供服务，并且有一个非常安静的时间段，在此期间只有 10 条消息被发送了一整天。如果其中一台主机开始为收到的每条消息产生错误，统计信息会发生什么？如果所有 10 条消息都被背靠背发送，它们同样分布在主机之间，其中一半的消息失败。负载均衡器将它们重新发送给另一个主机，最终所有 10 个都成功交付。从计算的角度来看，这将是一个巨大的可用性下降：

<!-- English original
> 100% – (5 / 15 × 100) = 66.67%
-->

> 100% – (5 / 15 × 100) = 66.67%

<!-- English original
A 33.33% drop without any customer impact!
-->

33.33% 的下降，没有任何客户影响！

<!-- English original
The last obvious constraint is that we are unable to plan maintenance that requires downtime because it is unclear how to integrate this intentional downtime from the messages amount perspective.
-->

最后一个明显的限制是我们无法计划需要停机的维护，因为目前尚不清楚如何从消息数量的角度整合这种有意停机时间。

<!-- English original
This leads us to another difficulty: unsafe update rollouts. Any rollout with massive changes can potentially end up counting as an entire service outage regardless of the number of tests and <a id="ref-idm45637754066232"></a><em>canary</em><sup><a id="ref-ch09fn5-marker"></a>[5](#ref-ch09fn5)</sup> <em>stages</em> the software passed. The problem is not the outage by itself; the problem is our inability to predict in advance whether such events will break the SLA. Even if we know how much time we need to detect an issue and perform a rollback, it is still unclear how to compare this time with the available 0.1% of cases that are left apart from that 99.9 % that we agreed to serve correctly.
-->

这就引出了另一个难题：发布更新可能不安全。无论软件通过了多少项测试和多少个<a id="ref-idm45637754066232"></a><em>金丝雀发布</em><sup><a id="ref-ch09fn5-marker"></a>[5](#ref-ch09fn5)</sup><em>阶段</em>，改动范围很大的发布仍可能导致整个服务中断。真正棘手的是无法预先判断中断是否会导致违反 SLA。即使知道发现问题和执行回滚需要多久，也很难将这段时间换算成受影响的请求比例，再判断它是否在允许出错的 0.1% 以内。我们承诺的是正确处理 99.9% 的请求。

<!-- English original
The solution is hidden in the interpretation of the “99.9% cases per year” statement. The “year” is a value of time, and thus 99.9% can also be treated as a time value.
-->

该解决方案隐藏在“每年 99.9% 的案例”声明中的解释中。“年”是时间的值，因此 99.9% 也可以被视为时间值。

<!-- English original
According to this statement, we can count how much time per year we have left for failures and maintenance. A single year consists of 525,600 minutes. The 0.1% that is left beyond the SLA level is equal to almost 526 minutes. Google gives this value a unique name, the <a id="ref-idm45637754055768"></a><em>error budget</em>. The percentage of time that service worked correctly over the year is usually referred to as a service’s “uptime,” and “99.9%” specified in the SLA is the acceptable level of this metric.
-->

根据此声明，我们可以计算每年为故障和维护剩余的时间。一年由 525,600 分钟组成。超出 SLA 水平的 0.1% 等于近 526 分钟。Google 给这个值一个唯一的名字，<a id="ref-idm45637754055768"></a><em>错误预算</em>。服务在一年中正常工作的时间百分比通常称为服务的“正常运行时间”，而 SLA 中指定的“99.9%”是该指标的可接受水平。

<!-- English original
Literally, we can interpret the error budget as follows: if the service does not produce even a single failure for the last 365 days, we can shut it down completely for about 8 hours and 45 minutes without violating the SLA.
-->

从字面上看，我们可以将错误预算解释如下：如果服务在过去 365 天内甚至没有产生一次故障，我们可以将其完全关闭约 8 小时 45 分钟，而不会违反 SLA。

<!-- English original
Now we are able to compare rollback timing requirements against such a budget to see whether the next rollout will put availability levels at risk.
-->

现在，我们可以将回滚时序要求与这样的预算进行比较，以查看下一次推出是否会使可用性水平处于危险之中。

<!-- English original
Also, availability level (uptime) now becomes recoverable. Previously, we were able only to decrease the uptime value, but the new method allows us to restore it over time up to the original 100% mark. Because “a year” is a constant duration value, every new minute of operation appends new metric values into the head of a year timeline and discards the same amount of data from its tail. If we calculate availability on a daily basis, every time we will work with 1,440 minutes of data. By subtracting all of the failure time from 1,440 daily minutes, we get a “daily uptime.” To calculate new overall service availability, we need to subtract daily uptime as it was a year ago from the previous overall availability value and append it with today’s uptime. For example, if we have the following:
-->

此外，可用性级别（正常运行时间）现在变得可恢复。以前，我们只能减少正常运行时间值，但新方法允许我们随着时间的推移将其恢复到原始 100% 的标记。因为“一年”是一个恒定的持续时间值，所以每一分钟的操作都将新的指标值附加到一年的时间轴中，并从其尾部丢弃相同数量的数据。如果我们每天计算可用性，每次我们都会处理 1,440 分钟的数据。通过从每日 1,440 分钟中减去所有故障时间，我们可以获得“每日正常运行时间”。要计算新的整体服务可用性，我们需要从上一年前的整体可用性值中减去每日正常运行时间，并将其与今天的正常运行时间相加。例如，如果我们有以下情况：

<!-- English original
- Yesterday’s service availability level: 525,400 (99.9619%)
- Error budget size: 326 minutes
- Daily availability for the same day last year: 1,400 minutes
- Today’s failures: 5 minutes
-->

- 昨天的服务可用性级别：525,400 (99.9619%)
- 错误预算大小：326 分钟
- 去年同一天的每日可用性：1,400 分钟
- 今天的失败：5 分钟

<!-- English original
Today’s overall uptime is as follows:
-->

今天的整体正常运行时间如下：

<!-- English original
> Uptime = “Yesterday’s uptime” – “Last year’s daily uptime” + “Today’s daily uptime”
>
> 525,400 – 1,400 + (1440 – 5) = 525,435 (99.9686%)
-->

> 正常运行时间=“昨天的正常运行时间”–“去年的每日正常运行时间”+“今天的每日正常运行时间”
>
> 525,400 – 1,400 + (1440 – 5) = 525,435 (99.9686%)

<!-- English original
Here is the current error budget calculated as a difference in minutes between the current overall uptime and the SLA level:
-->

以下是当前总正常运行时间和 SLA 级别之间的分钟差值计算的当前错误预算：

<!-- English original
> 525,435 – (525,600 – 526) = 361
-->

> 525,435 – (525,600 – 526) = 361

<!-- English original
As we can see, last year we had only 1,400 minutes of correct operation, which means that the 40 remaining minutes were used by failures and cut off from the error budget. After a year, these 40 minutes can be returned to the budget because the period when they were encountered is moved beyond the one-calendar-year period (our current availability scope; see [Figure 9-3](#ref-daily_availability_calculation_scope)). So, by today, the budget increased by 40 minutes and decreased back by 5 minutes used by today’s failures.
-->

正如我们所看到的，去年我们只有 1,400 分钟的正确操作，这意味着剩余的 40 分钟被故障使用并与错误预算截断。一年后，这 40 分钟可以返回到预算，因为它们遇到的时间段超出了一年的时间周期（我们当前的可用性范围；参见 [图 9-3](#ref-daily_availability_calculation_scope)）。因此，到今天，预算增加了 40 分钟，并减少了今天的失败使用的 5 分钟。

<!-- English original
<a id="ref-daily_availability_calculation_scope"></a>
-->

<a id="ref-daily_availability_calculation_scope"></a>

<!-- English original
![Daily availability calculation scope](assets/ssre_0903.png)
-->

![每日可用性计算范围](assets/ssre_0903.png)

<!-- English original
<em>Figure 9-3. Daily availability calculation scope</em>
-->

<em>图 9-3　每日可用性计算范围</em>

<!-- English original
Finally, the last thing we need to do is establish a way to convert our service’s failure counts into error budget amounts.
-->

最后，我们需要做的最后一件事是建立一种将我们服务的故障计数转换为错误预算金额的方法。

<!-- English original
To avoid the previous problem in which a very few messages reflected on availability as a 33.33% drop, we will calculate day values, not as a single data set, but gradually by the smallest possible duration between available data points. For instance, if statistics are collected once a minute, we also can analyze the data on a per-minute basis.
-->

为了避免前面的问题，很少有消息反映为 33.33% 的可用性，我们将计算日值，而不是作为单个数据集，而是逐步通过可用数据点之间的最小可能持续时间来计算。例如，如果每分钟收集一次统计数据，我们也可以每分钟分析一次数据。

<!-- English original
The conversion itself is very simple. For every analyzed minute interval, we know the number of messages and the number of failures. One interval represents 100% of the time, and the total message amount is also treated as the 100% value. From this we can derive the failures fraction and extract the same amount from the time interval.
-->

转换本身非常简单。对于每个分析的分钟间隔，我们知道消息的数量和故障的次数。1 间隔表示时间的 100%，总消息量也被视为 100% 值。由此我们可以得出故障分数并从时间间隔中提取相同的量。

<!-- English original
The sum of all converted failure times should be used to adjust current uptime and error budget values.
-->

应使用所有转换故障时间的总和来调整当前运行时间和错误预算值。

<!-- English original
Let’s see how all that will work on the “Data receiver” example. For this component we have two types of failures:
-->

让我们看看“数据接收器”示例中的所有这些将如何工作。对于此组件，我们有两种类型的故障：

<!-- English original
- An error occurred, and we lost the message.
- The message is stuck somewhere for more than 10 ms.
-->

- 发生错误，我们丢失了消息。
- 消息在某处停留了 10 毫秒以上。

<!-- English original
We collect metrics on a per-minute basis, and we also produce all zero values (if there were no errors, we would produce a metric that explicitly says that “Errors=0.”). We also recalculate availability once every 24 hours.
-->

我们每分钟收集指标，我们还会产生所有零值（如果没有错误，我们将生成一个明确表示“errors=0”的指标）。我们还每 24 小时重新计算一次可用性。

<!-- English original
For every minute interval, we have three data buckets:
-->

对于每分钟的间隔，我们有三个数据桶：

<!-- English original
- Number of messages processed
- Timers for every message
- Number of errors
-->

- 处理的消息数
- 每条消息的计时器
- 错误数量

<!-- English original
If the timers bucket is missing a data point, we don’t know what exactly happened with that message and we mark it as a failure. Similarly, we do this with the number of processed messages and number of errors buckets, and if one of them is empty, we mark the entire minute as a failure.
-->

如果计时器存储桶缺少一个数据点，我们不知道该消息到底发生了什么，我们将其标记为失败。同样，我们使用处理过的消息的数量和错误的桶数来执行此操作，如果其中之一是空的，我们将整个分钟标记为失败。

<!-- English original
Let’s recalculate our original example with 2 hosts and 10 messages and imagine that incident happened across a minute border and that was the only 10 messages for the entire 24-hour period. Here’s the calculation:
-->

让我们用 2 个主机和 10 条消息重新计算我们最初的示例，并想象事件发生在一分钟的边界上，这是整个 24 小时内唯一的 10 条消息。以下是计算：

<!-- English original
Minute 1
-->

第 1 分钟

<!-- English original
- Messages: 10
- Delays: 0
- Errors: 5
-->

- 消息：10
- 延迟：0
- 错误：5

<!-- English original
Minute 2
-->

第 2 分钟

<!-- English original
- Messages: 5
- Delays: 0
- Errors: 0
-->

- 消息：5
- 延迟：0
- 错误：0

<!-- English original
The uptime for the first minute is 0.5 minutes (50%), and 1 minute (100%) for the second minute. Overall, it is 0.5 minutes of downtime. Overall daily availability would be 1,439.5 minutes (1,440 – 0.5 = 1,439.5). In a worst-case scenario, if this incident were to spread over a longer time period and all messages happened to be delayed, we will lose only 20 minutes<sup><a id="ref-ch09fn6-marker"></a>[6](#ref-ch09fn6)</sup> of a budget, which is quite different from the 33.33% we saw earlier.
-->

第一分钟的正常运行时间为 0.5 分钟 (50%)，第二分钟为 1 分钟 (100%)。总的来说，它是 0.5 分钟的停机时间。总每日可用性为 1,439.5 分钟（1,440 – 0.5 = 1,439.5）。在最坏的情况下，如果此事件传播的时间更长并且所有消息恰好延迟，我们将仅损失 20 分钟<sup><a id="ref-ch09fn6-marker"></a>[6](#ref-ch09fn6)</sup> 的预算，这与我们之前看到的 33.33% 完全不同。

<!-- English original
Do not be surprised if a freshly established error budget drains out very quickly even from tiny incidents and the real availability level is much lower than you thought initially. We were establishing the SLA primarily to reveal this difference.
-->

如果新建立的错误预算即使从微小的事件中迅速耗尽，而且实际可用性水平远低于您最初想象的水平，请不要感到惊讶。我们建立 SLA 主要是为了揭示这种差异。

<!-- English original
At this point, we are able to derive failures from other events; we know that they are not errors only. Also, we can convert these failures into the SLA-related values to track changes in the services’ availability level. And finally, we know how to calculate and use the error budget to plan time for experiments and to perform maintenance procedures without putting at risk agreements with our customers.
-->

在这一点上，我们能够从其他事件中获得失败；我们知道它们不仅仅是错误。此外，我们可以将这些故障转换为与 SLA 相关的值，以跟踪服务可用性级别的变化。最后，我们知道如何计算和使用错误预算来计划实验时间，并在不与客户达成风险协议的情况下执行维护程序。

<!-- English original
Now, let’s see what else we should keep in mind while working with SLAs.<a id="ref-idm45637754027096"></a><a id="ref-idm45637754027512"></a><a id="ref-idm45637754029768"></a>
-->

现在，让我们看看在使用 SLA 时还应该记住什么。<a id="ref-idm45637754027096"></a><a id="ref-idm45637754027512"></a><a id="ref-idm45637754029768"></a>

<!-- English original
<a id="ref-dealing_with_corner_cases"></a>
-->

<a id="ref-dealing_with_corner_cases"></a>

<!-- English original
## Dealing with Corner Cases
-->

## 处理角落情况

<!-- English original
<a id="ref-ch09.html10"></a><a id="ref-ch09.html11"></a>To avoid the impression that involving SRE and establishing SLAs is a simple and straightforward way to address various difficulties and is only beneficial, here is a brief overview of a couple of notable corner cases when SLA by itself introduces a bit of additional complexity.
-->

<a id="ref-ch09.html10"></a><a id="ref-ch09.html11"></a>为了避免涉及 SRE 和建立 SLA 是解决各种困难的简单直接方法的印象，并且仅是有益的，以下是 SLA 本身引入一些额外复杂性时的几个值得注意的角落情况的简要概述。

<!-- English original
An SLA is not a constant, and to bring significant benefits, it should be well maintained and sometimes needs to be changed. On the other hand, the SLA should not be violated (by design). Moreover, not all projects need to have a strict SLA or involve SRE to maintain it.
-->

SLA 不是一个常数，为了带来显着的好处，它应该得到很好的维护，有时需要改变。另一方面，SLA 不应被违反（按设计）。此外，并非所有项目都需要严格的 SLA 或涉及 SRE 来维护它。

<!-- English original
An SLA is an agreement not only with the user, but also among developers, SREs, and management that are all committed to supporting this availability level. This means that “the level, as it is set, is the one that is needed.” An SLA violation is a severe incident, and to avoid it they all will need to interrupt their regular duties and put as much effort as needed to get the service back on track.
-->

SLA 不仅是与用户的协议，也是与开发人员、SRE 和管理层之间的协议，他们都致力于支持此可用性级别。也就是说，“层次上的层次，就是需要的层次”。SLA 违规是一个严重的事件，为了避免这种情况，他们都需要中断他们的常规职责，并尽可能多地努力让服务重回正轨。

<!-- English original
Not all agreements-related difficulties are introduced by errors and outages. Some of them are accumulated over the time span little by little. For example, take a case in which for the preceding six months the response latency gradually doubled and drew very close to the SLA limit. There might not be a single commit to the code that was responsible for that regression, but thousands of small modifications, each of which introduced its own few nanoseconds’ delay, can eventually double the original value. There would be no single developer or a team responsible for that. However, it is clear that we cannot leave this situation in place.
-->

并非所有与协议相关的困难都是由错误和中断引入的。其中一些是在时间跨度上一点一点地积累的。例如，以一个在前六个月的响应延迟逐渐加倍并接近 SLA 限制的情况下进行。可能没有一个对代码的单一承诺负责该回归，但数千次小的修改，每个修改都引入了自己的几纳秒延迟，最终可以将原始值加倍。没有一个开发人员或团队对此负责。然而，很明显，我们不能把这种情况留在原地。

<!-- English original
There are only two ways to deal with the situation at that point: adjust expectations (i.e., the list of indicators included into the SLA or the values that are related to one or several of these SLIs), or get under the hood and optimize the service.
-->

在这一点上处理这种情况的方法只有两种：调整预期（即，包含在 SLA 中的指标列表或与这些 SLI 中的一个或多个相关的值），或者进入引擎盖并优化服务。

<!-- English original
For the first way, if it somehow turns out that the problem is not severe enough to pay additional attention to it, it means that we set our SLA incorrectly and need to make corrections. This case is the most typical for startup companies. Many small organizations have a certain period of growth when releasing new features is much more important than any other metric. The number of users at that time is very small, and minor inconveniences will be forgiven in favor of new functionality. If this describes your circumstances, the recommendation will be to downgrade your SLA to the status of an SLO and return to strict requirements later when the company gains a critical mass of customers. Another possibility is that we overestimated customer needs or, even more surprisingly, there might be an aspect of a service’s behavior that we previously treated as a minor one that over time became an exciting feature and a crucial part of the service.
-->

第一种方式，如果发现问题不够严重，无法额外注意，这意味着我们设置了 SLA 错误，需要进行更正。这种情况是初创公司最典型的情况。许多小型组织在发布新功能比任何其他指标更重要时都有一定的增长期。当时的用户数量非常少，并且会忽略新功能的轻微不便。如果这描述了您的情况，建议将您的 SLA 降级为 SLO 的状态，并在公司获得大量客户时恢复到严格的要求。另一种可能性是，我们高估了客户需求，或者更令人惊讶的是，我们以前将服务行为的某个方面视为次要的，随着时间的推移，这些行为会成为一项令人兴奋的功能和服务的重要组成部分。

<!-- English original
For the second way, we need to deal with the issue from the technical perspective. The team should have a goal to return the problematic metric closer to its original state. To be clear, the goal is not to prevent latency growth caused by further product development; the goal is to reduce and keep the latency within a specified limit. We might introduce a bit of latency with a new feature, but at the same time it might be possible to decrease it again by refactoring an old component. Practically, we might dedicate one or two people to work on the optimization, while the rest of the team will continue working on ongoing projects. After a while (two weeks or a month), swap the people working on optimization with two other team members, similar to an on-call rotation.
-->

对于第二种方式，我们需要从技术角度处理问题。团队应该有一个目标，即将有问题的指标返回到更接近其原始状态。需要明确的是，目标不是防止因产品进一步开发而导致的延迟增长；目标是减少并将延迟保持在指定的限制内。我们可能会引入一些新功能的延迟，但同时可以通过重构旧组件来再次减少它。实际上，我们可能会专门让一两个人进行优化，而团队的其他成员将继续进行正在进行的项目。一段时间后（两周或一个月），与其他两个团队成员交换进行优化的人员，类似于值班轮换。

<!-- English original
> Choosing the exact way to go is not a technical decision but a managerial one. <a id="ref-idm45637754018344"></a>Changes in an SLA are a change in business priorities. And changes in business priorities can lead a company to rapid growth or immediate death. The SRE’s job here is to provide management with a clear overview of the current situation and resolution possibilities to help with making the right decision.
-->

> 选择确切的方式不是技术决定，而是管理决策。<a id="ref-idm45637754018344"></a>SLA 的变化是业务优先级的变化。业务优先级的变化可能导致公司快速增长或立即死亡。这里的 SRE 工作是为管理层提供对当前情况的清晰概述和解决方案的可能性，以帮助做出正确的决定。

<!-- English original
Finally, it would be a mistake to say that every project needs to have an SRE onboard. Consider what would happen if we were involved with a project that does not require a high availability level. What if a maintained service was down for an entire weekend until developers brought it back online at the next business day and there was no negative impact at all? At the least, it would become a conflict of priorities because SREs and developers do not share the same availability goals and will drive the project in opposite directions. The number one priority for the developers might be to deliver new features as fast as they can, regardless of service availability, and the SREs will work hard to slow them down to, at least a little bit, stabilize the product. For such a project, having a SysAdmin who can help with system-level duties like initial configuration and supplementary software maintenance would be more than enough. So, before trying to apply SRE approaches to a particular service, we have to make sure that we do it in the right place. Otherwise, we will waste a lot of time and energy.<a id="ref-idm45637754015624"></a><a id="ref-idm45637753998552"></a>
-->

最后，说每个项目都需要有一个 SRE 板，那将是一个错误。考虑如果我们参与了一个不需要高可用性级别的项目会发生什么。如果在下一个工作日将其恢复到上线并且根本没有负面影响之前，维护服务整个周末都关闭了怎么办？至少，这将成为优先级冲突，因为 SRE 和开发人员不共享相同的可用性目标，并将推动项目朝相反的方向发展。开发人员的第一要务可能是尽可能快地交付新功能，无论服务可用性如何，SRE 将努力减慢它们的速度，至少可以稳定产品。对于这样的项目，拥有一个可以帮助完成系统级职责（如初始配置和补充软件维护）的系统管理员就足够了。因此，在尝试将 SRE 方法应用于特定服务之前，我们必须确保在正确的位置进行操作。否则，我们将浪费大量时间和精力。<a id="ref-idm45637754015624"></a><a id="ref-idm45637753998552"></a>

<!-- English original
<a id="ref-conclusion_ch09"></a>
-->

<a id="ref-conclusion_ch09"></a>

<!-- English original
## Conclusion
-->

## 小结

<!-- English original
The SRE philosophy differs from that of the SysAdmin just by the point of view.<sup><a id="ref-ch09fn7-marker"></a>[7](#ref-ch09fn7)</sup> The SRE philosophy was developed based on a simple, data-driven principle: look at the problem from the user and business perspectives, where the user perspective focuses on “take care of product quality,” the business perspective pays attention to “managing product cases and efficiency,” and “data-driven” signifies “not allowing assumptions.”<sup><a id="ref-ch09fn8-marker"></a>[8](#ref-ch09fn8)</sup> Identify, measure, and compare all that is important. Everything else is the result of this. This is the core of all SRE practices.
-->

SRE 哲学与 Sysadmin 的哲学不同，仅从角度来看。<sup><a id="ref-ch09fn7-marker"></a>[7](#ref-ch09fn7)</sup> SRE 理念是基于一个简单的、数据驱动的原则来发展的：从用户和业务的角度来看问题，用户的视角关注“照顾产品质量”，业务视角关注“管理产品案例和效率”，“数据驱动”表示“不允许假设。”<sup><a id="ref-ch09fn8-marker"></a>[8](#ref-ch09fn8)</sup> 识别、衡量和比较所有重要的事情。其他一切都是由此产生的。这是所有 SRE 实践的核心。

<!-- English original
<a id="ref-idm45637754007128"></a>If this all sounds very difficult and complicated, start with the following short list of instructions and summarized potential outcomes, applying it step by step to the smallest service component you have:
-->

<a id="ref-idm45637754007128"></a>如果这一切听起来非常困难和复杂，请从以下简短的指令列表和总结的潜在结果开始，逐步将其应用到您拥有的最小服务组件：

<!-- English original
1. Begin a new project with the following quote: “Start with the customer and work backward.”
2. Divide large services into a set of components and treat each component as an individual service. That will help us to identify problematic spots easily.
3. List the vital service indicators (SLIs) that will provide us with a better understanding of what we should care about the most. Of course, we may not rely only on our beliefs and need to keep an eye on actual customers’ experience.
4. Indicators being aggregated to a complete SLO will explicitly express the meaning of a “good” and “bad” service state.
5. If the service you’re working with is already serving production traffic, try to pick values for the initial SLO such that they reflect the current service availability as close as possible. Work from that. This kind of SLO will not create an immediate necessity to change the service to match the desired level. We can raise the bar as the next step.
6. Start with a 100% uptime. Compute an error budget and make a list of all “failure” conditions that will reduce its size. It will help you track how much time is left for issues, maintenance, and experiments.
7. Enumerate all dependencies and their influence. This will be an important indicator of issue sources or performance regressions. You will need to consider whether an issue is caused by a problem with the service itself or due to a service with which it communicates.
8. Test service performance against SLO barrier values. That will indicate the relationship between traffic and required capacity.
9. During the test, measure not only how much incoming traffic the application is able to handle, but also how much additional load to external services it will generate. This will approximate the ratio between input and output (for every service separately), and precisely estimate requirements for dependent services. Repeat tests periodically, track changes in trends, and adjust capacity accordingly. Over time, an SLO will display the effective service reliability level, indicate regressions, and draw attention to problematic conditions.
10. Evaluate necessities and priorities for all technical and nontechnical decisions against the SLO and from a customer perspective.
11. Promote the SLO to SLA and establish a new objectives level; then move on to your next service.
-->

1. 用以下报价开始一个新项目：“从客户开始，向后工作。”
2. 将大型服务分成一组组件，并将每个组件视为单独的服务。这将有助于我们轻松识别有问题的地方。
3. 列出重要的服务指标 (SLI)，这将使我们更好地了解我们应该最关心什么。当然，我们可能不仅仅依赖于我们的信念，需要关注实际客户的体验。
4. 汇总到完整 SLO 的指标将明确表达“好”和“坏”服务状态的含义。
5. 如果您正在使用的服务已经为生产流量提供服务，请尝试为初始 SLO 挑选值，以便它们尽可能反映当前服务的可用性。由此工作。这种 SLO 不会立即创建更改服务以匹配所需级别的必要性。作为下一步，我们可以提高标准。
6. 从 100% 的正常运行时间开始。计算错误预算并列出所有将缩小其大小的“故障”条件。它将帮助您跟踪问题、维护和实验还剩多少时间。
7. 列举所有依赖及其影响。这将是问题来源或绩效回归的重要指标。您需要考虑问题是由服务本身的问题还是由于与之通信的服务造成的。
8. 根据 SLO 屏障值测试服务性能。这将表明流量与所需容量之间的关系。
9. 在测试过程中，不仅要测量应用程序能够处理的传入流量，还要测量它将产生多少额外的外部服务的负载。这将近似于输入和输出之间的比率（单独针对每个服务），并精确估计依赖服务的要求。定期重复测试，跟踪趋势变化，并相应调整容量。随着时间的推移，SLO 将显示有效的服务可靠性水平，指示回归，并引起人们对有问题的条件的关注。
10. 根据 SLO 和客户的角度评估所有技术和非技术决策的必要性和优先级。
11. 将 SLO 推广到 SLA 并建立新的目标级别；然后继续您的下一个服务。

<!-- English original
Now, you can control your systems more accurately and can precisely know when, what, why, and how they should be adjusted. Following the “Focus on the user and all else will follow” principle, you can develop and enrich a set of your own best practices to gain efficiency, enjoy lower costs, and raise the bar for an overall positive customer experience.<a id="ref-idm45637753988104"></a><a id="ref-idm45637753989448"></a>
-->

现在，您可以更准确地控制您的系统，并且可以准确地知道何时、什么、为什么以及如何调整它们。遵循“关注用户和其他一切将遵循”原则，您可以开发和丰富您自己的最佳实践，以提高效率，享受更低的成本，并提高整体积极的客户体验的标准。<a id="ref-idm45637753988104"></a><a id="ref-idm45637753989448"></a>

<!-- English original
<a id="ref-idm45637753990664"></a>
-->

<a id="ref-idm45637753990664"></a>

<!-- English original
## Contributor Bio
-->

## 贡献者经历

<!-- English original
Vladimir Legeza is a site reliability engineer in the Search Operations team at Amazon Japan. For the last few decades, he has worked for various companies in a variety of sizes and business spheres such as business consulting, web portals development, online gaming, and TV broadcasting. Since 2010, Vladimir has primarily focused on large-scale, high-performance solutions. Before Amazon, he worked on search services and platform infrastructure at Yandex.
-->

Vladimir Legeza 是 Amazon Japan 搜索运营团队的 SRE 工程师。在过去的几十年里，他曾为各种规模和商业领域的公司工作，例如商业咨询、门户网站开发、在线游戏和电视广播。自 2010 年以来，Vladimir 主要专注于大规模、高性能的解决方案。在亚马逊之前，他在 Yandex 从事搜索服务和平台基础设施工作。

<!-- English original
## Notes
-->

## 注释

<!-- English original
<a id="ref-ch09fn1"></a><sup>[1](#ref-ch09fn1-marker)</sup> All percentile values (99.9%) and evaluation cycle periods (“per calendar year”) used in examples within this chapter are conditional and presented for demonstration purposes only. Real services might have stricter requirements, such as 99.999%, and/or shorter period, such as “per quarter.”
-->

<a id="ref-ch09fn1"></a><sup>[1](#ref-ch09fn1-marker)</sup> 本章示例中使用的所有百分位值 (99.9%) 和评估周期 (“每个日历年”) 都是有条件的，仅用于演示目的。实际服务可能有更严格的要求，例如 99.999% 和/或更短的周期，例如“每季度”。

<!-- English original
<a id="ref-ch09fn2"></a><sup>[2](#ref-ch09fn2-marker)</sup> During performance testing, we gradually increase the traffic. The breakpoint is the amount after which the quality of responses falls lower than prescribed by requirements. Service begins to respond slower or even start producing errors.
-->

<a id="ref-ch09fn2"></a><sup>[2](#ref-ch09fn2-marker)</sup> 在性能测试中，我们逐渐增加流量。断点是响应质量低于要求规定的数量。服务开始响应较慢甚至开始产生错误。

<!-- English original
<a id="ref-ch09fn3"></a><sup>[3](#ref-ch09fn3-marker)</sup> Every host in a fleet represents a portion of a service capacity. The outage of a single host will decrease overall capacity by the amount represented by this host. Depending on the outage type that we need to sustain, we can add a number of hosts in advance so that during such an outage the overall service capacity will stay reasonable to deal with the traffic. For example, if 100% of required capacity is six hosts, but we need to withstand a data center outage, as one of the possible solutions, we will need to have nine hosts in three data centers. The disruption of any of these data centers will decrease overall capacity by three hosts, but we will still have a sufficient amount of six in the other two data centers.
-->

<a id="ref-ch09fn3"></a><sup>[3](#ref-ch09fn3-marker)</sup> 舰队中的每个主机都代表了服务能力的一部分。单个主机的中断将减少该主机所代表的总容量。根据我们需要维持的中断类型，我们可以提前添加许多主机，以便在这种中断期间，整体服务容量将保持合理以处理流量。例如，如果 100% 的容量是六台主机，但我们需要承受数据中心的中断，作为可能的解决方案之一，我们将需要在三个数据中心拥有九台主机。这些数据中心中的任何一个的中断将降低三个主机的整体容量，但我们在其他两个数据中心仍将有足够的六个。

<!-- English original
<a id="ref-ch09fn4"></a><sup>[4](#ref-ch09fn4-marker)</sup> You can set SLAs and SLOs for all environments (dev/test/prod), but they all will show the condition of the particular environment each. The metric might be the same for every environment, but values will be unique. When we launch a service, we reset all counters so that we avoid influences from the prelaunch data.
-->

<a id="ref-ch09fn4"></a><sup>[4](#ref-ch09fn4-marker)</sup> 您可以为所有环境（dev/test/prod）设置 SLA 和 SLO，但它们都将显示特定环境的条件。每个环境的指标可能相同，但值将是唯一的。当我们启动服务时，我们重置所有计数器，以避免对启动前数据产生影响。

<!-- English original
<a id="ref-ch09fn5"></a><sup>[5](#ref-ch09fn5-marker)</sup> “Canary” rollout is a method wherein we gradually deploy new software over several stages that begin with a tiny portion of a fleet at first and increase distribution wired up to 100%. At every stage, the new product must perform as expected for some time before it will be pushed forward to the next stage.
-->

<a id="ref-ch09fn5"></a><sup>[5](#ref-ch09fn5-marker)</sup> “Canary”推出是一种方法，我们在几个阶段逐步部署新软件，这些阶段首先从一小部分车队开始，并将分发增加到 100%。在每个阶段，新产品都必须按预期执行一段时间，然后才能将其推向下一阶段。

<!-- English original
<a id="ref-ch09fn6"></a><sup>[6](#ref-ch09fn6-marker)</sup> If 10 messages at first attempt will be landed to a bad host and retransmitted to a good one only by the next minute, every one of them will drive the entire minute to be counted as a 100% failure. Next, if all retries will be delayed, they will score another 10 minutes as 100% failures. Finally, because all of these events don’t share one-minute intervals, that day will be finalized with 20 minutes of downtime.
-->

<a id="ref-ch09fn6"></a><sup>[6](#ref-ch09fn6-marker)</sup> 如果第一次尝试将 10 条消息降落到坏主机并仅在下一分钟重新传输到一个好消息，它们中的每一个都将驱动整个分钟被计为 100% 的故障。接下来，如果所有重试都将延迟，它们将以 100% 的失败率再获得 10 分钟。最后，因为所有这些事件都没有共享一分钟的间隔，所以那一天将以 20 分钟的停机时间完成。

<!-- English original
<a id="ref-ch09fn7"></a><sup>[7](#ref-ch09fn7-marker)</sup> This philosophy differs “just by the point of view” and not by practices because, having originated from this point of view, the set of SRE practices can be shared among SREs and SysAdmins. However, the successful adoption of a practice does not immediately make an SRE from a SysAdmin.
-->

<a id="ref-ch09fn7"></a><sup>[7](#ref-ch09fn7-marker)</sup> 这种哲学“只是从角度来看”而不是实践，因为从这个角度来看，SRE 实践的集合可以在 SRE 和系统管理员之间共享。然而，成功采用一种做法并不能立即使系统管理员获得 SRE。

<!-- English original
<a id="ref-ch09fn8"></a><sup>[8](#ref-ch09fn8-marker)</sup> Having assumptions is fine. However, the assumption cannot be stated as true unless it is supported by data. For example, if it is believed that a service is working fine, it cannot be stated that it is fine unless there is a known measurable meaning of the word “fine,” and a collection of data that supports this “fine” statement assumption.
-->

<a id="ref-ch09fn8"></a><sup>[8](#ref-ch09fn8-marker)</sup> 有假设是好的。但是，除非有数据支持，否则不能将其表示为真。例如，如果认为服务工作正常，则不能说“罚款”一词有已知的可衡量含义，以及支持这种“罚款”陈述假设的数据集合。
