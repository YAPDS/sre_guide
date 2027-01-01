{
  "title": "第 21 章　服务等级目标的艺术与科学",
  "heading": "第 21 章　服务等级目标的艺术与科学",
  "weight": 29,
  "translationKey": "seeking-sre/21-the-art-and-science-of-the-service-level-objective",
  "source": "https://learning.oreilly.com/library/view/seeking-sre/9781491978856/ch21.html",
  "previous": "20-active-teaching-and-learning",
  "following": "22-sre-as-a-success-culture"
}

> **机器翻译**：本页为机器翻译初稿，部分内容已校订。

<!-- English original
# Chapter 21. The Art and Science of the Service-Level Objective
-->

<!-- English original
<a id="ref-art_and_science_of_the_service-level_obje"></a>
-->

<a id="ref-art_and_science_of_the_service-level_obje"></a>

<!-- English original
<em>Theo Schlossnagle, Circonus</em>
-->

<em>Theo Schlossnagle，赛尔科努斯</em>

<!-- English original
<a id="ref-ch21.html0"></a><a id="ref-ch21.html1"></a>You can’t meet or exceed expectations if no one agrees what the expectations are. In every job, you must understand your objectives to measure your success. In this chapter, we learn what it looks like when an SRE sets goals.
-->

<a id="ref-ch21.html0"></a><a id="ref-ch21.html1"></a>如果大家连预期是什么都没有共识，就无从谈起达到或超出预期。无论做哪项工作，要判断做得好不好，都得先明白目标是什么。本章介绍 SRE 工程师如何设定目标。

<!-- English original
<a id="ref-why_set_goalsquestion_mark"></a>
-->

<a id="ref-why_set_goalsquestion_mark"></a>

<!-- English original
## Why Set Goals?
-->

## 为什么要设定目标？

<!-- English original
<a id="ref-idm45637751183336"></a>The main objective of an SRE is to maintain the reliability of systems. Service-Level Objectives (SLOs) are the primary mechanism used by SREs to determine success in this objective. I’m sure you can see that it is difficult to “do your job well” without clearly defining “well.” SLOs provide the language we need to define “well.”
-->

<a id="ref-idm45637751183336"></a>SRE 工程师的主要目标是维持系统的可靠性。他们主要靠服务等级目标（SLO）来衡量这个目标达成得如何。如果连“做得好”都没有明确定义，要做好这份工作想必很难。SLO 给了我们一种表达“做得好”的方式。

<!-- English original
<a id="ref-idm45637751181272"></a>You might be more familiar with Service-Level Agreements (SLAs), so let’s begin there. SLAs are thought of by some as the heart of darkness, and by others as the light of redemption. Why the disparity? I believe it’s because of how they are defined. They can be defined in a way that enables producers and consumers to level-set their expectations, or they can be tool for despair, false assurances, or exposing one to dangerous financial liability. Let’s not spend too much time in the darkness.
-->

<a id="ref-idm45637751181272"></a>你可能更熟悉服务等级协议（SLA），我们就从这里讲起。有人视它为灾难，也有人把它当作救星。为什么看法如此悬殊？我认为取决于协议怎么定义。好的协议能帮助服务提供方和使用方对齐各自的预期。定义不当的协议可能让人束手无策，带来虚假的安全感，甚至使一方承担巨大的财务责任。后面我们少谈这些糟糕的情况。

<!-- English original
> Oftentimes today, the term SLO is used, and for the purposes of this text, an SLA is simply an SLO that two or more parties have “agreed” to. SLO and SLA are used fairly interchangeably herein, but we make an effort to consider SLAs as “external” multiparty agreements and SLOs as “internal” single-party goals.
-->

> 通常在今天，使用 SLO 一词，并且出于本文的目的，SLA 只是两个或多个政党“同意”的 SLO。SLO 和 SLA 在这里可以互换使用，但我们努力将 SLA 视为“外部”多方协议，并将 SLO 视为“内部”单方目标。

<!-- English original
Although the concept of an SLA is quite generic and it simply outlines in clear terms how a service will be delivered to a consumer, at least in the world of computing, they tend to focus on two specific criteria: availability and <a id="ref-idm45637751178040"></a>quality of service (QoS). Now, QoS can and should mean different things depending on the type of service. Note that <em>producer</em> and <em>consumer</em> ultimately means <em>business</em> and <em>customer</em>, respectively, but oftentimes, as we define the SLO between components in an architecture, it can mean <em>producing component</em> and <em>consuming component</em>. Examples of a producing component would be a network accessible block storage system and an authorization microservice API; each would have many disparate customers and make promises to those other services about availability, performance, and sometimes even safety.
-->

尽管 SLA 的概念非常通用，并且它简单地概述了服务将如何交付给消费者，至少在计算领域，它们倾向于关注两个特定标准：可用性和 <a id="ref-idm45637751178040"></a> 服务质量 (QoS)。现在，QoS 可以而且应该意味着不同的东西，具体取决于服务的类型。请注意，<em>producer</em> 和 <em>Consumer</em> 最终意味着 <em>business</em> 和 <em>customer</em> 在架构中的组件之间，它可能意味着<em>生产组件</em>和<em>消费组件</em>。生产组件的示例是网络可访问的块存储系统和授权微服务 API；每个人都会有许多不同的客户，并就可用性、性能甚至有时甚至安全性向其他服务做出承诺。

<!-- English original
SLAs are actually quite simple in that you aim to limit your risk by not over-promising and appeal to customers by providing assurances that make them feel comfortable consuming your services. The devil is in the details; while the concept is straightforward, there is art in choosing what to promise and science in quantifying how to promise it.
-->

SLA 实际上非常简单，因为您的目标是通过提供保证让客户感到自在地消费您的服务时不过度承诺和吸引客户来限制您的风险。魔鬼在细节中；虽然这个概念很简单，但在选择什么承诺和科学来量化如何承诺方面是有艺术的。

<!-- English original
In an SLA, you’re always promising something over time. This time is often monthly, sometimes daily. The time period over which you promise tends to align with your standard billing cycles but matches your refund policy perfectly. This last part is important. If you are promising something over the course of a day and fail to deliver, you are likely going to back up that promise with a refund for that day’s service. The implications are quite clear when that promise is for a month.
-->

在 SLA 中，随着时间的推移，您总是承诺一些事情。这个时间通常是每月，有时是每天。您承诺的时间段往往与您的标准计费周期保持一致，但完全符合您的退款政策。最后一部分很重要。如果您在一天内承诺某事并且未能兑现，您可能会通过当天的服务退款来支持该承诺。当这个承诺持续一个月时，影响是非常清楚的。

<!-- English original
Obviously, many SLAs use multiple time windows to provide a balance between exposure and assurance. For example, if the SLA is violated for 1 minute in a given day, that day will be refunded, and if the SLA is violated for 1 hour in a given month, the entire bill for that month is forfeit. I will talk no more of the ramifications of SLA violation in terms of refunds, but instead of just violation. How you choose to recompense for a broken promise is out of the scope of this book; good luck.
-->

显然，许多 SLA 使用多个时间窗口来提供曝光和保证之间的平衡。例如，如果在某一天违反了 SLA 1 分钟，则将退还该天，如果 SLA 在给定月份内违反 1 小时，则该月的全部账单将被没收。我将不再谈论退款方面违反 SLA 的后果，而不仅仅是违规。你如何选择报答破碎的承诺超出了本书的范围；祝你好运。

<!-- English original
<a id="ref-idm45637751160072"></a>The takeaway here is that SLAs make sense only when considered in fixed timeframes, which are called <em>assurance windows</em>. Given how services are trending today and how major service providers disclose their outages (a simplified term for SLA violations), I’ll assume that we use a daily context. All the concepts herein can be applied if that window is different, but do the math and understand your exposure when changing that assurance window.
-->

<a id="ref-idm45637751160072"></a>这里的要点是 SLA 仅在考虑固定时间框架时才有意义，称为 <em>保证窗口</em>。鉴于当今服务的趋势以及主要服务提供商如何披露其中断（SLA 违规的简化术语），我将假设我们使用日常环境。如果该窗口不同，则可以应用此处的所有概念，但在更改保证窗口时进行数学运算并了解您的曝光。

<!-- English original
Now, let’s look at this in context instead of the abstract. I’ll tackle availability before QoS because that’s easier to reason about.
-->

现在，让我们在上下文而不是抽象中看这个。我将在 QoS 之前讨论可用性，因为这更容易推理。

<!-- English original
<a id="ref-availability"></a>
-->

<a id="ref-availability"></a>

<!-- English original
## Availability
-->

## 可用性

<!-- English original
<a id="ref-ch21.html2"></a><a id="ref-ch21.html3"></a>Availability simply means that your service is available to consume. It functions in only the most basic sense of the word. It does not mean that consumers get the answers they expect when they expect them. I’ll give a few examples of availability that might help illustrate the point.
-->

<a id="ref-ch21.html2"></a><a id="ref-ch21.html3"></a>可用性只是意味着您的服务可供消费。它仅在单词的最基本意义上发挥作用。这并不意味着消费者在期望时得到他们期望的答案。我将给出一些可用性的例子，这可能有助于说明这一点。

<!-- English original
If you send a package via a major carrier, I would consider it available if the driver comes and picks up your package and it is delivered to the destination. The driver could show up late to pick it up, the contents could be exposed to extreme temperature and thus be damaged, and it could show up three weeks later instead of two days, as requested. It’s available, but utterly unsatisfying. Imagine for a moment the opposite assurance: your package would be delivered on time in pristine condition every time it shipped, but the carrier never showed up to take the package. Now we have perfect QoS, but an utterly unsatisfying experience because it is unavailable.
-->

如果您通过主要承运人发送包裹，如果司机来接您的包裹并将其运送到目的地，我会认为它可用。司机可能会在很晚的时候出现，内容可能会暴露在极端温度下，因此可能会损坏，并且可能会在三周后而不是两天后出现，按要求出现。它是可用的，但完全不令人满意。想象一下相反的保证：您的包裹每次发货时都会按时交付，但承运人从未出现过要领取包裹。现在我们有了完美的 QoS，但却是完全不令人满意的体验，因为它不可用。

<!-- English original
Availability in computing systems seems like it would be simple to quantify, but there are many different ways to measure availability, and if you articulate them incorrectly, you are either exposed horribly or effectively promising nothing to the consumer. The latter might sound great, but you’ll eventually face the music: higher standards lead to success and consumers are smart.
-->

计算系统中的可用性似乎很容易量化，但有许多不同的方法来衡量可用性，如果你错误地表达了它们，你要么被暴露出来，要么有效地向消费者提出了任何承诺。后者可能听起来很棒，但你最终会面对音乐：更高的标准会导致成功，消费者很聪明。

<!-- English original
The most common ways to measure availability are the marking of time quanta or counting failures. The classic SLA language of “99.9% uptime” can put into these terms.
-->

衡量可用性的最常见方法是时间量化或计数故障的标记。“99.9% 正常运行时间”的经典 SLA 语言可以用这些术语。

<!-- English original
<a id="ref-time_quanta"></a>
-->

<a id="ref-time_quanta"></a>

<!-- English original
### Time Quanta
-->

### 时间分段

<!-- English original
<a id="ref-idm45637751154728"></a><a id="ref-idm45637751157752"></a>The idea of time quanta is to take your assurance window (one day) and split it up into pieces. If we were to choose minutes, we’d end up with 1,440 time quanta in that day (unless it is a daylight saving time shift that leads you to question why you work in this field and how, given our bad ideas, humans are still alive at all).
-->

<a id="ref-idm45637751154728"></a><a id="ref-idm45637751157752"></a>时间 Quanta 的想法是拿你的保证窗口（一天）并将其分成几块。如果我们选择分钟，我们最终会在当天获得 1,440 次 Quanta（除非它是夏令时的时间转变，这会导致您质疑您为什么在该领域工作以及考虑到我们的坏主意，人类还活着）。

<!-- English original
Within each of those time quanta, you can measure for failure. If any failures are detected, the specific time quantum is marked as bad. At the end of the day, your availability is simply the unmarked (good) time quanta over the total (1,440): 1,439/1,440 = 99.930% and 1,438/1,440 = 99.861%. So, with a 99.9% uptime guarantee, you are allowed 1 minute of downtime in that day, but 2 and you’ve violated your SLA.
-->

在每个时间 Quanta 中，您可以测量失败。如果检测到任何故障，则将特定时间量子标记为不良。归根结底，您的可用性只是总数（1,440）的未标记（良好）时间量子：1,439/1,440 = 99.930% 和 1,438/1,440 = 99.861%。因此，有了 99.9% 的正常运行时间保证，您可以在当天停机 1 分钟，但 2 次并且您违反了 SLA。

<!-- English original
This seems simple enough, but it has some flaws that can expose you unnecessarily or provide no acceptable assurance to your consumers—or both. I’m going to use an API service to articulate how this is. Let’s assume that we have a shipping-calculator API service that takes package weight, source, and destination postal code and provides a price.
-->

这似乎很简单，但它有一些缺陷，可以不必要地暴露您或无法为您的消费者或两者提供可接受的保证。我将使用 API 服务来阐明这是怎么回事。假设我们有一个运输计算器 API 服务，它采用包裹重量、来源和目标邮政代码并提供价格。

<!-- English original
If we do 100 million transactions per day, that would average to almost 70,000 per minute. If we failed to service one each minute, we’d violate every time quantum of our SLA and have 100% downtime. At the same time, we’ve only failed 1,440 out of 100 million transactions, which is a success rate of 99.998%. Unfair!
-->

如果我们每天进行 1 亿笔交易，平均每分钟将接近 70,000 笔交易。如果我们每分钟未能服务一分钟，我们就会违反 SLA 的每次 Quantity 并有 100% 的停机时间。与此同时，我们在 1 亿笔交易中只失败了 1,440 笔，成功率为 99.998%。不公平!

<!-- English original
On the flipside, if the consumers really use the app only between 10 AM and 10:30 AM when they’re scheduling all of their packages for delivery, we fail every single transaction from 10:20 to 10:21 and still meet our SLA. From the customer perspective this is doubly bad. First, we’ve met our SLA and disappointed more consumers (3,333,333 failed transactions versus 1,440) and we’ve had an effective uptime of 1 minute out of the 30 that is important to them: a perceived uptime of only 96.666%.
-->

另一方面，如果消费者在安排所有包裹进行交付时仅在上午 10 点到上午 10:30 之间使用该应用程序，那么我们会在 10:20 到 10:21 之间的每笔交易失败，并且仍然符合我们的 SLA。从客户的角度来看，这是双重的。首先，我们遇到了我们的 SLA 并让更多的消费者失望（3,333,333 次失败的交易对 1,440 笔交易），我们的有效运行时间为 30 次中的 1 分钟，这对他们很重要：96.666%。

<!-- English original
If your usage is spread evenly throughout the day, this approach can work and be simple to understand. Most services do not have an even distribution of transactions throughout a day, and, while simplicity is fantastic in SLAs, this method is too flawed to use.
-->

如果您的用法在一天中均匀分布，这种方法可以工作并且易于理解。大多数服务在一天中没有均匀分布的交易，虽然 SLA 中的简单性非常出色，但这种方法存在缺陷无法使用。

<!-- English original
<a id="ref-transactions"></a>
-->

<a id="ref-transactions"></a>

<!-- English original
### Transactions
-->

### 交易

<!-- English original
<a id="ref-idm45637751144344"></a><a id="ref-idm45637751150648"></a>Another common method is to use the raw transactions themselves. Over the course of our assurance window, we simply need to count all of the attempted transactions and the number successfully performed. In many ways, this provides a much stronger assurance to a client because it clearly articulates the probability for which they should expect to receive service.
-->

<a id="ref-idm45637751144344"></a><a id="ref-idm45637751150648"></a>另一种常见的方法是使用原始事务本身。在我们的保证窗口过程中，我们只需要计算所有尝试的交易和成功执行的数量。在许多方面，这为客户提供了更强大的保证，因为它清楚地说明了他们应该获得服务的概率。

<!-- English original
Following the earlier example, if we have 100 million transactions and have a 99.9% uptime guarantee, we can fail to service 100,000 without breaking our SLA. Keep in mind that this might sound like a lot, but at an average 70,000 per minute, that is identical to a continuous 2-minute outage resulting in an SLA violation. The big advantage should be obvious; it allows us to absorb aberrant behavior that affects a very small set of consumers over the course of our entire assurance window without violating the SLA (mutual best interest).
-->

按照前面的示例，如果我们有 1 亿笔交易并且有 99.9% 的正常运行时间保证，我们可能无法在不破坏 SLA 的情况下提供 100,000 笔交易。请记住，这听起来可能很多，但平均每分钟 70,000 次，这与连续 2 分钟的中断导致 SLA 违规相同。大优势应该是显而易见的；它允许我们在整个保证窗口的过程中吸收影响非常小的消费者的异常行为，而不会违反 SLA（相互最大利益）。

<!-- English original
One significant challenge is that it requires you to be able to measure attempted transactions. In the network realm, this is impossible: if packets don’t show up, how would we know they were ever sent? Regarding online services, they are all connected by a network that could potentially fail. This means that it is impossible for us to actually measure attempted transactions. Wow. So, even though this is clearly an elegant solution, it allows for too much deniability on the part of the producer to provide strong assurances to the consumer. How can we fix this?
-->

一项重大挑战是它要求您能够衡量尝试的交易。在网络领域，这是不可能的：如果数据包没有出现，我们怎么知道它们曾经被发送过？关于在线服务，它们都是通过可能失败的网络连接的。这意味着我们无法实际衡量尝试的交易。哇。因此，尽管这显然是一个优雅的解决方案，但它允许生产者过多地否认，无法为消费者提供有力的保证。我们如何解决这个问题？

<!-- English original
<a id="ref-transactions_over_time_quanta"></a>
-->

<a id="ref-transactions_over_time_quanta"></a>

<!-- English original
### Transactions over Time Quanta
-->

### 按时间分段统计交易

<!-- English original
<a id="ref-idm45637751140136"></a>The best marriages expose the strengths of the partners and compensate for their weaknesses. This is certainly the case for the marriage of the previous two approaches. I like to call this “Quantiles over Quantums” just because it sounds catchy.
-->

<a id="ref-idm45637751140136"></a>最好的婚姻暴露了伴侣的优势并弥补了他们的弱点。这当然是前两种方法的结合的情况。我喜欢将其称为“量子超过量子”，只是因为它听起来很吸引人。

<!-- English original
By reintroducing the time quantum into transactional analysis, we compromise in the true sense of the word. We remove the fatal flaw of transactional quantification in that if the “system is down” and attempted transactions cannot even be counted, we can mark a quantum as failed. This tightly bounds the transaction method’s fatal flaw. On the flip side, the elegance of the transactional method allowing insignificant failures throughout the entire assurance window is reduced in effectiveness (precisely by the number of time quanta in the assurance window).
-->

通过将时间量子重新引入交易分析，我们在这个词的真实意义上妥协。我们消除了交易量化的致命缺陷，即如果“系统停机”和尝试的交易甚至无法计算，我们可以将量子标记为失败。这紧紧地限制了交易方法的致命缺陷。另一方面，交易方法的优雅允许在整个保证窗口中进行微不足道的故障（精确地是保证窗口中的时间 Quanta 的数量）。

<!-- English original
Now, in our previous example of 100 million transactions per day, instead of allowing for up to 100,000 failures throughout the day, we now have an additional constraint that can’t have more than 69 per minute (assuming that we preserve the 99.9% to apply to the time quantum transaction assurance).
-->

接着看前面每天处理 1 亿笔交易的例子。如果对每个时间分段也应用 99.9% 的交易成功率目标，就多了一项限制。除了全天失败交易不得超过 100,000 笔，每分钟的失败交易也不得超过 69 笔。

<!-- English original
The articulation of this SLA would be as follows:
-->

本 SLA 的表达如下：

<!-- English original
> The service will be available and accept requests 99.9% of the minutes (1,439 of 1,440) of each day. Availability is measured each minute and is achieved by servicing a minimum of 99.9% of the attempted transactions. If a system outage (within our control) causes the inability to measure attempted transaction, the minute is considered unavailable.
-->

> 该服务将可用并接受每天 99.9% 的分钟数（1,440 次中的 1,439 个）的请求。可用性是每分钟测量的，并通过为至少 99.9% 的尝试交易提供服务来实现。如果系统中断（在我们的控制范围内）导致无法测量尝试的交易，则认为分钟不可用。

<!-- English original
All of this is just a balancing act; this is the art of SLAs. Although it is more difficult to achieve this SLA, when you do miss, you can feasibly make statements like, “We were in violation for 8 minutes,” instead of, “We violated the SLA for Wednesday.” Calling an entire day a failure is bad for business and bad for morale. SLAs do a lot to inspire confidence in consumers, but don’t forget they also serve to inspire staff to deliver amazing service.
-->

所有这一切都只是一种平衡行为；这是 SLA 的艺术。虽然要实现这个 SLA 更难，但当你错过时，你可以做出这样的声明，比如“我们违反了 8 分钟”，而不是“我们违反了周三的 SLA”。将一整天称为失败对商业不利，对士气不利。SLA 做了很多工作来激发对消费者的信心，但不要忘记它们也有助于激励员工提供出色的服务。

<!-- English original
For many years, we’ve established that “down” doesn’t mean “unavailable.” The mantra “slow is the new down” is very apt. Most good SLAs now consider service times slower than a specific threshold to be “in violation.” All of the previously discussed methods still apply, but a second parameter dictating “too slow” is required.<a id="ref-idm45637751128136"></a><a id="ref-idm45637751129368"></a>
-->

多年来，我们已经确定“下降”并不意味着“不可用”。“慢是新的”的口头禅非常贴切。大多数优秀的 SLA 现在认为服务时间比特定阈值慢，以“违反”。之前讨论的所有方法仍然适用，但需要第二个参数来指示“太慢”。<a id="ref-idm45637751128136"></a><a id="ref-idm45637751129368"></a>

<!-- English original
<a id="ref-on_evaluating_slos"></a>
-->

<a id="ref-on_evaluating_slos"></a>

<!-- English original
## On Evaluating SLOs
-->

## 在评估 SLO 时

<!-- English original
<a id="ref-idm45637751134856"></a>The first and most important rule of improving anything is that you cannot improve what you cannot measure; at least, you cannot show that you’ve improved it.
-->

<a id="ref-idm45637751134856"></a>改进任何事情的第一个也是最重要的规则是你无法改进你无法衡量的东西；至少，你不能证明你已经改进了它。

<!-- English original
We’ve talked about the premise of how SLOs should be designed. I’m in the “Quantiles of Quantums” camp of SLO design because I think it fairly balances risk. The challenge is how to quantitatively set SLOs. SLAs are data-driven measurements, and the formation of an SLO should be an objective, data-driven exercise as well. Too often, I see percentiles and thresholds plucked from thin air (or less savory places) and aggressively managed too; this approach is fundamentally flawed.
-->

我们已经讨论了如何设计 SLO 的前提。我在 SLO 设计的“量子量子”阵营中，因为我认为它相当平衡了风险。挑战是如何定量设置 SLO。SLA 是数据驱动的测量，SLO 的形成也应该是一个客观的、数据驱动的练习。很多时候，我会看到从稀薄的空气（或不那么咸味的地方）中提取的百分位数和阈值，并且还积极地管理；这种方法从根本上是有缺陷的。

<!-- English original
It turns out that quite a bit of math (and largely statistics) is required to really understand and guide SLOs—too much math, in fact, to dive into in a single overview chapter. That said, I’ll try to give the tersest summary of the required math.
-->

事实证明，需要相当多的数学（主要是统计数据）才能真正理解和指导 SLO——事实上，太多的数学，无法在一个单一的概述章节中深入研究。也就是说，我将尝试对所需的数学进行最简洁的总结。

<!-- English original
<a id="ref-idm45637751123128"></a>First, a Probability Density Function (PDF) is a function that takes a measurement as input and a probability that a given sample has that measurement as an output. In our systems these “functions” are really empirical sets of measurements. As an example, if I took the latency of 100,000 API requests against an endpoint, I could use that data to answer an estimation to the question: “What’s the probability that the next request will have a latency of 1.2 ms?” The PDF answers that question.
-->

<a id="ref-idm45637751123128"></a>首先，概率密度函数（PDF）是将测量作为输入的函数，并且给定样本具有该测量作为输出的概率。在我们的系统中，这些“函数”实际上是经验测量集。例如，如果我对端点进行了 100,000 个 API 请求的延迟，我可以使用该数据来回答以下问题的估计：“下一个请求的延迟为 1.2 毫秒的概率是多少？” PDF 回答了这个问题。

<!-- English original
A close dancing partner of the PDF is the Cumulative Density Function (CDF). It is simply the integral (hence the name “cumulative”) of the PDF. The CDF can answer the question: “What’s the probability that the next request will have a latency <em>less than (or greater than)</em> 1.2 ms?”
-->

PDF 的一个亲密舞伴是累积密度函数 (CDF)。它只是 PDF 的积分（因此称为“累积”）。CDF 可以回答以下问题：“下一个请求的延迟 <em>小于（或大于）</em> 1.2 毫秒的概率是多少？”

<!-- English original
Probabilities range from 0 (nope) to 1 (certainly), just as percentages range from 0% to 100%. Percentiles (like 99th percentile) use percentages as their terms; “quantiles” are the same thing, but they use probabilities as their terms. The 99th percentile is the 0.99 quantile or <em>q(0.99)</em>. The quantile function is simply a mapping to the CDF; in a typical graph representation of a CDF, we ask what is the x-axis value when the y-axis value is 0.99? In [Figure 21-1](#ref-cdf_functiondot_0dot99_left_parenthesisy), <em>q(0.99)</em> (or the 99th percentile) is about 270.
-->

概率范围从 0（NOPE）到 1（当然），就像百分比范围从 0% 到 100% 之间。百分位数（如第 99 个百分位数）使用百分比作为其术语；“量子”是同一件事，但它们使用概率作为它们的术语。第 99 个百分位数是 0.99 分位数或 <em>q(0.99)</em>。分位数函数只是与 CDF 的映射；在 CDF 的典型图表表示中，我们询问当 y 轴值为 0.99 时的 x 轴值是多少？在 [图 21-1](#ref-cdf_functiondot_0dot99_left_parenthesisy) 中，<em>q(0.99)</em>（或第 99 个百分位数）约为 270。

<!-- English original
<a id="ref-cdf_functiondot_0dot99_left_parenthesisy"></a>
-->

<a id="ref-cdf_functiondot_0dot99_left_parenthesisy"></a>

<!-- English original
![CDF function. 0.99 (y-axis) 270 (x-axis)](assets/ssre_2101.png)
-->

![CDF 功能。0.99 (Y 轴) 270 (X 轴)](assets/ssre_2101.png)

<!-- English original
<em>Figure 21-1. CDF function, 0.99 (y-axis) 270 (x-axis)</em>
-->

<em>图 21-1　CDF 功能，0.99（Y 轴）270（X 轴）</em>

<!-- English original
<a id="ref-idm45637751120056"></a><a id="ref-idm45637751116408"></a>Oftentimes in computing, you’ll hear <em>normal</em> or <em>Pareto</em> or <em>gamma</em> distributions, which are different mathematical models that indicate how you expect your measurement samples to be distributed ([Figure 21-2](#ref-common_pdfs_and_cdfs)). The hard truth is that you will almost never see a normal distribution from a real-world computing system; it just doesn’t happen. Things sometimes look like gamma distributions, but computers and systems of computers are complex systems and most sample distributions are actually a composition of several different distribution models. More important, your model is often less important than the actual data.
-->

<a id="ref-idm45637751120056"></a><a id="ref-idm45637751116408"></a>通常在计算中，您会听到 <em>Normal</em> 或 <em>Pareto</em> 或 <em>Gamma</em> 分布，这些分布是不同的数学模型，表明您希望测量样本的分布情况 （[图 21-2](#ref-common_pdfs_and_cdfs)）。艰难的事实是，您几乎永远不会看到现实世界计算系统的正态分布；它只是没有发生。有时看起来像伽马分布，但计算机和计算机系统是复杂的系统，大多数样本分布实际上是几种不同分布模型的组成。更重要的是，您的模型通常不如实际数据重要。

<!-- English original
<a id="ref-common_pdfs_and_cdfs"></a>
-->

<a id="ref-common_pdfs_and_cdfs"></a>

<!-- English original
![Common PDFs and CDFs](assets/ssre_2102.png)
-->

![常见的 PDF 和 CDF](assets/ssre_2102.png)

<!-- English original
<em>Figure 21-2. Common PDFs and CDFs</em>
-->

<em>图 21-2　常见的 PDF 和 CDF</em>

<!-- English original
<a id="ref-idm45637751112120"></a>Pareto distributions model things like hard disk error rates and file size distributions. In my experience, because slow is also considered down, most SLAs and SLOs are articulated in terms of latency expectations. We track the latencies on services to both inform the definition of external SLAs as well as assess our performance to our internal SLOs.
-->

<a id="ref-idm45637751112120"></a>Pareto 发行版对硬盘错误率和文件大小分布进行了建模。根据我的经验，因为慢速也被认为是下降的，所以大多数 SLA 和 SLO 都是根据延迟预期来表达的。我们跟踪服务的延迟，以告知外部 SLA 的定义以及评估我们对内部 SLO 的绩效。

<!-- English original
<a id="ref-histograms"></a>
-->

<a id="ref-histograms"></a>

<!-- English original
## Histograms
-->

## 直方图

<!-- English original
<a id="ref-ch21.html4"></a><a id="ref-ch21.html5"></a>Histograms allow us to compress a wealth of dense information (latency measurements) into a reasonably small amount of space informationally while maintaining the ability to interrogate important aspects of the distribution of data (such as approximating quantile values).
-->

<a id="ref-ch21.html4"></a><a id="ref-ch21.html5"></a>直方图允许我们将大量密集信息（延迟测量）压缩到相当少的空间中，同时保持询问数据分布的重要方面（例如近似分位数值）的能力。

<!-- English original
In [Figure 21-3](#ref-example_latency_histogram_for_data_servic), we see what represents the seconds of latency under real-world usage. The x-axis is in seconds, so the measurements of 1.0 m and 1.5 m are in milli-units (in this case milliseconds). The y-axis represents the number of samples. The area of each bar represents a set of samples that fall into the latency range depicted by boundaries of the bar on x-axis. Just underneath the x-axis, we can see markers indicating “quantile boxing” showing the <em>q(0)</em> (the minimum), <em>q(0.25)</em> (the 25th percentile), <em>q(0.5)</em> (the median), and <em>q(0.75)</em> (the 75th percentile). The <em>q(1)</em> (the maximum) isn’t visible on the graph, as much of the long tail of the distribution is outside the right side of the viewport of the graph. The vertical line (m) indicates the arithmetic average (mean) of the distribution. The graph in [Figure 21-3](#ref-example_latency_histogram_for_data_servic) packs a punch! There’s a wealth of information in there.
-->

在 [图 21-3](#ref-example_latency_histogram_for_data_servic) 中，我们看到了现实世界使用下的延迟秒数。x 轴以秒为单位，因此 1.0 m 和 1.5 m 的测量值是毫秒（在本例中为毫秒）。y 轴表示样品的数量。每个条形的面积代表一组样品，这些样本落入由 x 轴上条形图的边界所描绘的等待时间范围。就在 x 轴下方，我们可以看到显示<em>q(0)</em>（最小值），<em>q(0.25)</em>（第 25 个百分位数）的标记“分位数拳击”的标记，<em>Q(0.5)</em>（中位数）和 <em>Q(0.75)</em>（第 75 个百分位数）。<em>q(1)</em>（最大值）在图表上不可见，因为分布的长尾大部分位于图表视区的右侧之外。垂直线（m）表示分布的算术平均值（平均值）。[图 21-3](#ref-example_latency_histogram_for_data_servic) 中的图表包含了冲击力！里面有丰富的信息。

<!-- English original
<a id="ref-example_latency_histogram_for_data_servic"></a>
-->

<a id="ref-example_latency_histogram_for_data_servic"></a>

<!-- English original
![An example latency histogram for data service requests](assets/ssre_2103.png)
-->

![数据服务请求的示例延迟直方图](assets/ssre_2103.png)

<!-- English original
<em>Figure 21-3. An example latency histogram for data service requests</em>
-->

<em>图 21-3　数据服务请求的示例延迟直方图</em>

<!-- English original
On the left side of the histogram, we see a spike (A), called a mode, that represents services that were served fast (likely entirely from cache) and the distribution between (A) and 1.0 ms looks composed of several different behaviors (B), (C), and (D). If you refer to the gamma distribution PDF graph, this looks a bit like several of those graphs stacked atop one another. The largest samples in this histogram are actually “off the graph” to the right in part of the distribution’s long tail (LT), but the blue underbox indicates that <em>p(100)</em> (our “maximum”) is 120 ms. It’s important to recognize that most real-world distributions have complex cumulative patterns and long-tail distributions, making simple statistical aggregates like min, max, median, average, and so on result in a poor understanding of the underlying data.
-->

在直方图的左侧，我们看到一个称为模式的尖峰（a），称为模式，表示服务快速（可能完全来自缓存），并且（a）和 1.0 毫秒之间的分布看起来由几种不同的行为（b）、（c）和（d）组成。如果您参考 Gamma 分布 PDF 图表，这看起来有点像叠加在一起的几个图表。该直方图中最大的样本实际上是分布在分布的长尾部分 (LT) 的右侧，但蓝色底盒表明 <em>p(100)</em>（我们的“最大”）为 120 毫秒。重要的是要认识到大多数现实世界的分布具有复杂的累积模式和长尾分布，使得最小、最大、中位数、平均值等简单的统计聚合导致对基础数据的理解不佳。

<!-- English original
Given the data that is used to draw this histogram (bins and sample counts), we can estimate arbitrary quantiles (and inverse quantiles) and more advanced characteristics of the workload such as modal cardinality (the number of bumps in a histogram).
-->

鉴于用于绘制此直方图（bin 和样本计数）的数据，我们可以估计任意分位数（和逆分位数）和工作负载的更高级特征，例如模态基数（直方图中的凸起数量）。

<!-- English original
In addition to some typical 99th percentile SLA, we might also want to establish internal SLOs that state 75% or more of the requests against this service should complete in 1 ms or less. The histogram in [Figure 21-3](#ref-example_latency_histogram_for_data_servic) happens to comprise samples over a 1-second period and contains more than 60,000 samples. If you’ve been looking at “averages” (which happens to be vertical indicator line) of your data over time, this visualization of 1 second’s worth of data should be a wake-up call to the reality of your system behavior.
-->

除了一些典型的第 99 个百分位 SLA 之外，我们还可能希望建立内部 SLO，说明针对该服务的 75% 或更多请求应在 1 毫秒或更短的时间内完成。[图 21-3](#ref-example_latency_histogram_for_data_servic) 中的直方图恰好包含 1 秒周期内的样品，包含超过 60,000 个样品。如果您一直在查看数据的“平均值”（恰好是垂直指示线），那么 1 秒的数据的可视化应该是对系统行为现实的警钟。

<!-- English original
The more challenging question in setting an SLO around this service is “how fast should it be for most consumers?” The graph should inform us whether we’re succeeding, but the business and technical requirements around the service should be the driver for the answer to that question. In this particular case, this is a data-retrieval API and the applications that it powers have negotiated that 99% of the requests they make should be services within 5 ms. Doing analysis on the data, the previous example has a <em>q(0.99)</em> = 3.37 ms. Yay!
-->

围绕这项服务设置 SLO 更具挑战性的问题是“对大多数消费者来说应该有多快？” 该图表应该告诉我们我们是否成功，但服务周围的业务和技术要求应该是这个问题答案的驱动力。在这种特殊情况下，这是一个数据检索 API，它所支持的应用程序已经协商了 99% 的请求应该是 5 毫秒以内的服务。对数据进行分析，前面的例子有一个 <em>q(0.99)</em> = 3.37 ms。耶!

<!-- English original
<a id="ref-where_percentiles_fall_down_left_parenthe"></a>
-->

<a id="ref-where_percentiles_fall_down_left_parenthe"></a>

<!-- English original
## Where Percentiles Fall Down (and Histograms Step Up)
-->

## 百分位数的局限与直方图的优势

<!-- English original
<a id="ref-idm45637751095608"></a><a id="ref-idm45637751088216"></a><a id="ref-idm45637751087144"></a>Knowing that our <em>q(0.99)</em> is 3.37 ms, we’re currently “exceeding” our SLO of 5 ms at 99%. But, how close are we to the edge? A percentile grants no insight into this. The first sample slower than the 99th percentile sample could be 10 ms or (more likely) could be less than 5 ms, but we don’t know. Also, we don’t know what percentage of our consumers are suffering from “slow” performance.
-->

<a id="ref-idm45637751095608"></a><a id="ref-idm45637751088216"></a><a id="ref-idm45637751087144"></a>知道我们的 <em>Q(0.99)</em> 为 3.37 毫秒，我们目前以 99% 的速度“超过”我们的 5 毫秒 SLO。但是，我们离边缘有多近？百分位数不提供对此的洞察力。第一个比第 99 个百分位数样本慢的样本可能是 10 毫秒或（更可能）小于 5 毫秒，但我们不知道。此外，我们不知道我们的消费者中有多少百分比受到“缓慢”的影响。

<!-- English original
Enter the power of histograms, given the whole histogram to work with, we can actually count the precise number of samples that exceeded our 5-ms contract. Although you can’t tell from the visualization alone, with the underlying data we can calculate that 99.4597% of the population is faster than 5 ms, leaving 0.5403% with unsatisfying service, or 324 of our roughly 60,000 samples. Further, we can investigate the distribution and sprawl of those “outlier” samples. This is the power of going beyond averages, minimum, maximums, and even arbitrary percentiles. You cannot understand the true behavior of your systems and think intelligently about them without measuring how they behave. Histograms are perhaps the single most powerful tool in your arsenal.<a id="ref-idm45637751077032"></a><a id="ref-idm45637751078888"></a>
-->

输入直方图的功效，给定整个直方图，我们实际上可以计算超过 5 毫秒合同的精确样本数量。尽管仅从可视化中无法分辨，但使用基础数据，我们可以计算出 99.4597% 的人口比 5 毫秒快，剩下的 0.5403% 的服务不满意，或我们大致的 324% 60,000 个样本。此外，我们可以研究这些“异常值”样本的分布和蔓延。这是超越平均值、最小值、最大值甚至任意百分位数的力量。您无法在不衡量它们的行为方式的情况下了解系统的真实行为并智能地思考它们。直方图可能是您武器库中最强大的工具。<a id="ref-idm45637751077032"></a><a id="ref-idm45637751078888"></a>

<!-- English original
<a id="ref-parting_thought_looking_at_slos_upside_do"></a>
-->

<a id="ref-parting_thought_looking_at_slos_upside_do"></a>

<!-- English original
## Parting Thought: Looking at SLOs Upside Down
-->

## 结语：换个方向理解 SLO

<!-- English original
<a id="ref-idm45637751082440"></a>As an industry, we have arbitrarily selected both the percentile and the performance for which we set our SLOs. There should be more reason to it than that. If you are measuring at <em>q(0.99)</em>, is that really because it is satisfactory that 1% of your consumers can receive a substandard experience? This is something to think about and debate within your team and organization as a whole.
-->

<a id="ref-idm45637751082440"></a>作为一个行业，我们任意选择了设置 SLO 的百分位数和性能。应该有更多的理由。如果您在 <em>Q(0.99)</em> 进行测量，这真的是因为您的 1% 的消费者可以获得不合标准的体验是令人满意的吗？这是在您的团队和整个组织中思考和辩论的事情。

<!-- English original
It has also been standard to measure a specific quantile and construct the SLO around the latency at that specific quantile. Here is where I believe the industry might consider looking at this problem upside down. What is special about that 1% of consumers that they can receive worse than desirable performance? Would it be better if it were 0.5% or 0.1%? Of course it would. Now, what is special about your performance criteria? Is it the 5 ms in our data retrieval example (or perhaps 250 ms in a user experience example)? Would it be better if it were faster? The answer to this is not so obvious? Who would notice?
-->

测量特定分位数并围绕该特定分位数构建 SLO 也是标准的。在这里，我相信行业可能会考虑将这个问题颠倒过来。1% 的消费者可以获得比理想性能更差的消费者有什么特别之处？如果是 0.5% 还是 0.1% 会更好吗？当然会。现在，您的性能标准有什么特别之处？是我们的数据检索示例中的 5 毫秒（或者在用户体验示例中可能为 250 毫秒）？如果更快会更好吗？答案不是那么明显吗？谁会注意到？

<!-- English original
Given this, instead of establishing SLOs around the <em>q(0.99)</em> latency, we should be establishing SLOs around 5 ms and analyze the inverse quantile: <em>q–1(5 ms)</em>? The output of this function is much more insightful. The first just tells us how slow the 99th percentile is, while the latter indicates what percentage of the population is meeting or exceeding our performance target.
-->

鉴于此，我们应该在 5 ms 左右建立 SLO 并分析逆分位数，而不是围绕 <em>Q(0.99)</em> 延迟建立 SLO 并分析逆分位数：<em>Q–1(5 ms)</em>？这个函数的输出更有洞察力。第一个只是告诉我们第 99 个百分位的速度有多慢，而后者则表明有多少人口达到或超过了我们的绩效目标。

<!-- English original
Ultimately, SLOs should align with how you and your potential consumers would expect the service to behave. SLOs are simply the precise way you and your team can articulate these expectations. Make SLOs match you, your services, and your customers; another organization’s SLOs likely make no sense at all for you.
-->

最终，SLO 应与您和您的潜在消费者期望服务的表现保持一致。SLO 只是您和您的团队表达这些期望的精确方式。使 SLO 与您、您的服务和您的客户相匹配；另一个组织的 SLO 可能对你来说毫无意义。

<!-- English original
Another advantage of SLOs is that by exceeding your SLOs they quantitatively play into your budgets for taking risk. When you’re close to violating an SLO, you turn the risk dial down; if you have a lot of headroom, turn the risk dial up and move faster or innovate!<a id="ref-idm45637751068840"></a><a id="ref-idm45637751068008"></a>
-->

SLO 的另一个优点是，通过超越您的 SLO，它们会在数量上发挥您的风险预算。当您接近违反 SLO 时，您会调低风险拨盘；如果您有很大的空间，请打开风险拨盘并更快地移动或创新！<a id="ref-idm45637751068840"></a><a id="ref-idm45637751068008"></a>

<!-- English original
<a id="ref-recommended_reading-id00006"></a>
-->

<a id="ref-recommended_reading-id00006"></a>

<!-- English original
## Further Reading
-->

## 延伸阅读

<!-- English original
- Navidi, William. (2009). <em>Statistics for Engineers and Scientists</em>. New York: McGraw-Hill Education.
- Limoncelli, Thomas A., et al. (2014). The Practice of Cloud System Administration: DevOps and SRE Practices for Web Services, Vol. 2. Boston: Addison-Wesley Professional.
-->

- 纳维迪，威廉。（2009）。<em>工程师和科学家的统计学</em>。纽约：麦格劳-希尔教育。
- 利蒙切利、托马斯 A. 等人。（2014）。云系统管理的实践：Web 服务的 DevOps 和 SRE 实践，卷。2. 波士顿：Addison-Wesley Professional。

<!-- English original
<a id="ref-idm45637751065336"></a>
-->

<a id="ref-idm45637751065336"></a>

<!-- English original
## Contributor Bio
-->

## 贡献者经历

<!-- English original
Theo Schlossnagle has been architecting, coding, building, and operating scalable systems for 20 years. As a serial entrepreneur, he has founded four companies and helped grow countless engineering organizations. Theo has had about 200 speaking engagements on software, operations, and many meta issues related to the tech industry.
-->

Theo Schlossnagle 20 年来一直致力于构建、编码、构建和运营可扩展系统。作为一名连续创业者，他创立了四家公司，帮助发展了无数的工程组织。Theo 已经就科技行业的软件、运营和许多元问题进行了大约 200 次演讲。
