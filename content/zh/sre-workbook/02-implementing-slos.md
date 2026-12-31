{
  "title": "第 2 章 落实 SLO",
  "heading": "第 2 章 落实 SLO",
  "weight": 10,
  "translationKey": "sre-workbook/02-implementing-slos",
  "source": "https://learning.oreilly.com/library/view/the-site-reliability/9781492029496/ch02.html",
  "previous": "02-00-part-i-foundations",
  "following": "03-slo-engineering-case-studies"
}

> **机器翻译**：本页为机器翻译初稿，部分内容已校订。

<!-- English original
# Chapter 2. Implementing SLOs
-->

<!-- English original
<a id="ref-implementing_slos"></a>
-->

<a id="ref-implementing_slos"></a>

<!-- English original
<em>By Steven Thurgood and David Ferguson<br> with Alex Hidalgo and Betsy Beyer</em>
-->

<em>作者：Steven Thurgood and David Ferguson<br> 协作：Alex Hidalgo and Betsy Beyer</em>

<!-- English original
<em>Service level objectives</em> (SLOs) specify a target level for the reliability<a id="ref-ix_SLO"></a> of your service. Because SLOs are key to making data-driven decisions about reliability, they’re at the core of SRE practices. In many ways, this is the most important chapter in this book.<a id="ref-idm140087959110960"></a>
-->

<em>服务等级目标</em>（SLO）规定了服务的可靠性<a id="ref-ix_SLO"></a>应达到什么水平。要根据数据做出可靠性决策，SLO 至关重要，因此它也是 SRE 实践的核心。从许多方面看，本章是全书最重要的一章。<a id="ref-idm140087959110960"></a>

<!-- English original
Once you’re equipped with a few guidelines, setting up initial SLOs and a process for refining them can be straightforward. [Chapter 4](http://bit.ly/2szBKsK) in our first book introduced the topic of SLOs and SLIs (service level indicators), and gave some advice on how to use them.<a id="ref-idm140087959104960"></a><a id="ref-idm140087959107488"></a>
-->

掌握几条基本原则之后，设定初始 SLO 并建立持续改进的流程并不难。我们在第一本书的[第 4 章](http://bit.ly/2szBKsK)介绍了 SLO 和服务等级指标（SLI），并给出了使用建议。<a id="ref-idm140087959104960"></a><a id="ref-idm140087959107488"></a>

<!-- English original
After discussing the motivation behind SLOs and error budgets, this chapter provides a step-by-step recipe to get you started thinking about SLOs, and also some advice about how to iterate from there. We’ll then cover how to use SLOs to make effective business decisions, and explore some advanced topics. Finally, we’ll give you some examples of SLOs for different types of services and some pointers on how to create more sophisticated SLOs in specific situations.<sup><a id="ref-ch02fn1-marker"></a>[1](#ref-ch02fn1)</sup>
-->

本章先说明为什么需要 SLO 和错误预算，再逐步介绍如何着手制定 SLO、如何持续改进。随后，我们会讨论如何利用 SLO 做出有效的业务决策，并探讨一些进阶主题。最后，我们会列举不同类型服务的 SLO，并介绍如何针对特定场景制定更精细的 SLO。<sup><a id="ref-ch02fn1-marker"></a>[1](#ref-ch02fn1)</sup>

<!-- English original
<a id="ref-why_sres_need_slos"></a>
-->

<a id="ref-why_sres_need_slos"></a>

<!-- English original
<a id="sec-1"></a>
-->

<a id="sec-1"></a>

<!-- English original
## Why SREs Need SLOs
-->

## SRE 为什么需要 SLO

<!-- English original
Engineers are a scarce resource at even the largest organizations.<a id="ref-idm140087959101984"></a> Engineering time should be <a id="ref-idm140087959102336"></a>invested in the most important characteristics of the most important services.<a id="ref-idm140087959097280"></a> Striking the right balance between investing in functionality that will win new customers or retain current ones, versus investing in the reliability and scalability that will keep those customers happy, is difficult. At Google, we’ve learned that a well-thought-out and adopted SLO is key to making data-informed decisions about the opportunity cost of reliability work, and to determining how to appropriately prioritize that work.
-->

即便在规模最大的组织中，工程师也是稀缺资源。<a id="ref-idm140087959101984"></a>工程团队应该<a id="ref-idm140087959102336"></a>把时间用在最重要的服务及其最关键的特性上。<a id="ref-idm140087959097280"></a>开发新功能能吸引新客户、留住老客户，提高可靠性和可扩展性则能让这些客户用得满意。如何平衡两方面的投入并不容易。Google 的经验表明，只有认真制定 SLO 并付诸实践，才能根据数据评估可靠性工作的机会成本，合理安排优先级。

<!-- English original
SREs’ core responsibilities aren’t merely to automate “all the things” and hold the pager. Their day-to-day tasks and projects are driven by SLOs: ensuring that SLOs are defended in the short term and that they can be maintained in the medium to long term. One could even claim that without SLOs, there is no need for SREs.
-->

SRE 工程师的核心职责远不止“把一切都自动化”和接听值班告警。他们根据 SLO 安排日常工作和项目，既要在短期内守住目标，也要保证中长期能持续达标。甚至可以说，没有 SLO，也就不需要 SRE 工程师了。

<!-- English original
SLOs are a tool to help determine what engineering work to prioritize. For example, consider the engineering tradeoffs for two reliability projects: automating rollbacks and moving to a replicated data store. By calculating the estimated impact on our error budget, we can determine which project is most beneficial to our users. See the section [“Decision Making Using SLOs and Error Budgets”](#ref-decision_making_using_slos_and_error_budg) for more detail on this, and [“Managing Risk”](http://bit.ly/2xzGm83) in <em>Site Reliability Engineering</em>.
-->

SLO 能帮助我们决定优先开展哪些工程工作。假设有两个提高可靠性的项目，一个要实现自动回滚，另一个要迁移到支持数据复制的存储系统。只要估算各自对错误预算的影响，就能判断哪个项目对用户更有益。详情见本章的[“利用 SLO 和错误预算做决策”](#ref-decision_making_using_slos_and_error_budg)，以及[“管理风险”](http://bit.ly/2xzGm83)一节，后者出自《<em>站点可靠性工程</em>》。

<!-- English original
<a id="ref-getting_started"></a>
-->

<a id="ref-getting_started"></a>

<!-- English original
<a id="sec-2"></a>
-->

<a id="sec-2"></a>

<!-- English original
## Getting Started
-->

## 如何起步

<!-- English original
As a starting point for establishing a basic set of SLOs, let’s assume that your service is some form of code that <a id="ref-ix_SLOstart"></a>has been compiled and released and is running on networked infrastructure that users access via the web. Your system’s maturity level might be <a id="ref-idm140087959088560"></a>one of the following:
-->

作为建立基本 SLO 集的起点，假设你的服务是某种形式的代码，<a id="ref-ix_SLOstart"></a> 已编译和发布，并在用户通过 Web 访问的网络基础设施上运行。你的系统的成熟度级别可能是 <a id="ref-idm140087959088560"></a> 以下之一：

<!-- English original
- A greenfield development, with nothing currently deployed
- A system in production with some monitoring to notify you when things go awry, but no formal objectives, no concept of an error budget, and an unspoken goal of 100% uptime
- A running deployment with an SLO below 100%, but without a common understanding about its importance or how to leverage it to make continuous improvement choices—in other words, an SLO without teeth
-->

- 绿地开发，目前没有部署
- 一个生产系统，有一些监控，可以在出现问题时通知你，但没有正式的目标，没有错误预算的概念，以及 100% 正常运行时间的未说出口的目标
- SLO 的运行部署低于 100%，但没有对其重要性或如何利用 IT 进行持续改进选择的共同理解 - 换句话说，没有牙齿的 SLO

<!-- English original
In order to adopt<a id="ref-idm140087959078960"></a> an error budget-based approach to Site Reliability Engineering, you need to reach a state where the following hold true:
-->

为了采用<a id="ref-idm140087959078960"></a>基于错误预算的 SRE 方法，你需要达到以下状态的状态：

<!-- English original
- There are SLOs that all stakeholders in the organization have approved as being fit for the product.
- The people responsible for ensuring that the service meets its SLO have agreed that it is possible to meet this SLO under normal circumstances.
- The organization has committed to using the error budget for decision making and prioritizing. This commitment is formalized in an error budget policy.
- There is a process in place for refining the SLO.
-->

- 组织中的所有利益相关方都批准了适合该产品的 SLO。
- 负责确保服务符合其 SLO 的人员已同意在正常情况下可以满足此 SLO。
- 该组织已承诺将错误预算用于决策和优先级。该承诺在错误预算策略中正式确定。
- SLO 有一个适当的过程。

<!-- English original
Otherwise, you won’t be able to adopt an error budget–based approach to reliability. SLO compliance will simply be another KPI (key performance indicator) or reporting metric, rather than a decision-making tool.<a id="ref-idm140087959075440"></a>
-->

否则，你将无法采用基于错误预算的方法来实现可靠性。SLO 合规性将只是另一个 KPI（关键绩效指标）或报告指标，而不是决策工具。<a id="ref-idm140087959075440"></a>

<!-- English original
<a id="ref-reliability_targets_and_error_budgets"></a>
-->

<a id="ref-reliability_targets_and_error_budgets"></a>

<!-- English original
<a id="sec-3"></a>
-->

<a id="sec-3"></a>

<!-- English original
### Reliability Targets and Error Budgets
-->

### 可靠性目标与错误预算

<!-- English original
The first step <a id="ref-idm140087959071424"></a>in formulating appropriate SLOs is to talk about what an SLO should be, and what it should cover.<a id="ref-idm140087959067648"></a>
-->

制定适当 SLO 的第一步 <a id="ref-idm140087959071424"></a> 是讨论 SLO 应该是什么以及它应该涵盖的内容。<a id="ref-idm140087959067648"></a>

<!-- English original
An SLO sets a target level of reliability for the service’s customers. Above this threshold, almost all users should be happy with your service (assuming they are otherwise happy with the utility of the service).<sup><a id="ref-ch02fn2-marker"></a>[2](#ref-ch02fn2)</sup> Below this threshold, users are likely to start complaining or to stop using the service. Ultimately, user happiness is what matters—happy users use the service, generate revenue for your organization, place low demands on your customer support teams, and recommend the service to their friends. We keep our services reliable to keep our customers happy.
-->

SLO 为服务的客户设定了目标可靠性水平。高于此阈值，几乎所有用户都应该对你的服务感到满意（假设他们对服务的实用性感到满意）。<sup><a id="ref-ch02fn2-marker"></a>[2](#ref-ch02fn2)</sup> 低于此阈值，用户可能会开始抱怨或停止使用该服务。最终，用户的幸福感是重要的——快乐的用户使用该服务，为你的组织创造收入，对客户支持团队提出低要求，并将服务推荐给他们的朋友。我们保持我们的服务可靠，让我们的客户满意。

<!-- English original
Customer happiness is a rather fuzzy concept; we can’t measure it precisely. Often we have very little visibility into it at all, so how do we begin? What do we use for our first SLO?
-->

客户幸福是一个相当模糊的概念；我们无法准确测量它。通常我们对它的可见性很少，那么我们如何开始呢？我们的第一个 SLO 使用什么？

<!-- English original
Our experience has shown that 100% reliability is the wrong target:
-->

我们的经验表明，100%的可靠性是错误的目标：

<!-- English original
- If your SLO is aligned with customer satisfaction, 100% is not a reasonable goal. Even with redundant components, automated health checking, and fast failover, there is a nonzero probability that one or more components will fail simultaneously, resulting in less than 100% availability.<a id="ref-idm140087959059888"></a>
- Even if you could achieve 100% reliability within your system, your customers would not experience 100% reliability. The chain of systems between you and your customers is often long and complex, and any of these components can fail.<sup><a id="ref-ch02fn3-marker"></a>[3](#ref-ch02fn3)</sup> This also means that as you go from 99% to 99.9% to 99.99% reliability, each extra nine comes at an increased cost, but the marginal utility to your customers steadily approaches zero.
- If you do manage to create an experience that is 100% reliable for your customers, and want to maintain that level of reliability, you can never update or improve your service.<a id="ref-idm140087959053360"></a> The number one source of outages is change: pushing new features, applying security patches, deploying new hardware, and scaling up to meet customer demand will impact that 100% target. Sooner or later, your service will stagnate and your customers will go elsewhere, which is not great for anyone’s bottom line.
- An SLO of 100% means you only have time to be reactive. You literally cannot do anything other than react to &lt; 100% availability, which is guaranteed to happen. Reliability of 100% is not an engineering culture SLO—it’s an operations team SLO.
-->

- 如果你的 SLO 符合客户满意度，100% 不是一个合理的目标。即使使用冗余组件、自动健康检查和快速故障转移，一个或多个组件同时失效的可能性也很小，导致可用性低于 100%。<a id="ref-idm140087959059888"></a>
- 即使你可以在系统中实现 100% 的可靠性，你的客户也不会体验到 100% 的可靠性。你和你的客户之间的系统链通常是冗长而复杂的，这些组件中的任何一个都可能失败。<sup><a id="ref-ch02fn3-marker"></a>[3](#ref-ch02fn3)</sup> 这也意味着，当你从 99% 到 99.9% 到 99.99% 的可靠性时，每额外的 9 个成本会增加，但对客户的边际效用稳步接近于零。
- 如果你确实设法为你的客户创造了 100% 可靠的体验，并且希望保持这种可靠性水平，你将永远无法更新或改进你的服务。<a id="ref-idm140087959053360"></a> 中断的第一大来源是变化：推送新功能、应用安全补丁、部署新硬件以及扩展以满足客户需求将影响该 100% 目标。迟早，你的服务将停滞不前，你的客户将去其他地方，这对任何人的底线都不利。
- 如果把 SLO 设为 100%，你就只能被动应付问题。可用性迟早会跌破 100%，你除了应对这种情况，根本无暇做别的事。这样的目标适合只负责运维的团队，却无法培养工程文化。

<!-- English original
Once you have an SLO target below 100%, it needs to be owned by someone in the organization who is empowered to make tradeoffs between feature velocity and reliability. In a small organization, this may be the CTO; in larger organizations, this is normally the product owner (or product manager).
-->

一旦把 SLO 设在 100% 以下，组织中就得有人对它负责。这个人必须有权在功能开发和可靠性工作之间做取舍。

<!-- English original
<a id="ref-what_to_measure_using_slis"></a>
-->

<a id="ref-what_to_measure_using_slis"></a>

<!-- English original
<a id="sec-4"></a>
-->

<a id="sec-4"></a>

<!-- English original
### What to Measure: Using SLIs
-->

### 用 SLI 确定度量对象

<!-- English original
Once you agree that 100% is the wrong number, how do you determine the right number? And what are you measuring, anyway? <a id="ref-ix_SLOstartmeas"></a><a id="ref-idm140087959052048"></a><a id="ref-idm140087959049792"></a>Here, service level indicators come into play: an SLI is an <em>indicator</em> of the level of service that you are providing.
-->

一旦你同意 100% 是错误的数字，你如何确定正确的数字？无论如何，你在测量什么？<a id="ref-ix_SLOstartmeas"></a><a id="ref-idm140087959052048"></a><a id="ref-idm140087959049792"></a>在这里，服务等级指标发挥作用：SLI 是你提供的服务水平的 <em>指标</em>。

<!-- English original
While many numbers can function as an SLI, we generally recommend treating the SLI as the ratio of two numbers: the number of good events divided by the total number of events. <a id="ref-idm140087959044464"></a>For example:
-->

虽然许多数字可以用作 SLI，但我们通常建议将 SLI 视为两个数字的比率：好事件的数量除以事件的总数。<a id="ref-idm140087959044464"></a>例如：

<!-- English original
- Number of successful HTTP requests / total HTTP requests (success rate)
- Number of gRPC calls that completed successfully in &lt; 100 ms / total gRPC requests
- Number of search results that used the entire corpus / total number of search results, including those that degraded gracefully
- Number of “stock check count” requests from product searches that used stock data fresher than 10 minutes / total number of stock check requests
- Number of “good user minutes” according to some extended list of criteria for that metric / total number of user minutes
-->

- 成功的 HTTP 请求数 / HTTP 请求总数（成功率）
- 不到 100 毫秒就成功完成的 gRPC 调用数 / gRPC 请求总数
- 使用整个语料库的搜索结果数/搜索结果的总数，包括那些优雅降级的搜索结果
- 商品搜索发起的库存查询中，使用了距今不足 10 分钟的库存数据的请求数 / 库存查询请求总数
- 按该指标的一系列标准判定为“良好”的用户分钟数 / 用户总分钟数

<!-- English original
SLIs of this form have a couple of particularly useful properties. The SLI ranges from 0% to 100%, where 0% means nothing works, and 100% means nothing is broken. We have found this scale intuitive, and this style lends itself easily to the concept of an error budget: the SLO is a target percentage and the error budget is 100% minus the SLO.<a id="ref-idm140087959037664"></a> For example, if you have a 99.9% success ratio SLO, then a service that receives 3 million requests over a four-week period had a budget of 3,000 (0.1%) errors over that period. If a single outage is responsible for 1,500 errors, that error costs 50% of the error budget.<sup><a id="ref-ch02fn4-marker"></a>[4](#ref-ch02fn4)</sup>
-->

这种形式的 SLI 有几个实用的特性。它的取值范围是 0% 到 100%，0% 表示完全不可用，100% 表示一切正常。这个尺度直观易懂，也很容易引出错误预算的概念。SLO 是目标百分比，错误预算就是 100% 减去 SLO。<a id="ref-idm140087959037664"></a>例如，假设成功率的 SLO 是 99.9%，服务在四周内收到了 300 万次请求，那么这段时间允许出现 3,000 次错误（0.1%）。如果一次服务中断就造成了 1,500 次错误，它就消耗了 50% 的错误预算。<sup><a id="ref-ch02fn4-marker"></a>[4](#ref-ch02fn4)</sup>

<!-- English original
In addition, making all of your SLIs follow a consistent style allows you to take better advantage of tooling: you can write alerting logic, SLO analysis tools, error budget calculation, and reports to expect the same inputs: numerator, denominator, and threshold. Simplification is a bonus here.
-->

此外，使所有 SLI 都遵循一致的风格，你可以更好地利用工具：你可以编写告警逻辑、SLO 分析工具、错误预算计算和报告以期望相同的输入：分子、分母和阈值。简化在这里是一个奖励。

<!-- English original
When attempting to formulate SLIs for the first time, you might find it useful to further divide SLIs into <em>SLI specification</em> and <em>SLI implementation</em>:
-->

第一次尝试制定 SLI 时，你可能会发现将 SLI 进一步划分为 <em>SLI 规范</em> 和 <em>SLI 实现</em> 很有用：

<!-- English original
**<dfn>SLI specification</dfn>**
-->

**<dfn>SLI 规范</dfn>**

<!-- English original
The assessment<a id="ref-idm140087959033056"></a> of service outcome that you think matters to users, independent of how it is measured.
-->

你认为对用户很重要的服务结果的评估<a id="ref-idm140087959033056"></a>，与衡量它的方式无关。

<!-- English original
For example: Ratio of home page requests that loaded in &lt; 100 ms
-->

例如，首页加载时间少于 100 毫秒的请求所占的比例。

<!-- English original
**<dfn>SLI implementation</dfn>**
-->

**<dfn>SLI 实现</dfn>**

<!-- English original
The SLI specification <a id="ref-idm140087959024224"></a>and a way to measure it.
-->

SLI 规范 <a id="ref-idm140087959024224"></a> 以及测量它的方法。

<!-- English original
For example:
-->

例如：

<!-- English original
- Ratio of home page requests that loaded in &lt; 100 ms, as measured from the Latency column of the server log. This measurement will miss requests that fail to reach the backend.
- Ratio of home page requests that loaded in &lt; 100 ms, as measured by probers <a id="ref-idm140087959019488"></a>that execute JavaScript in a browser running in a virtual machine. This measurement will catch errors when requests cannot reach our network, but may miss issues that affect only a subset of users.
- Ratio of home page requests that loaded in &lt; 100 ms, as measured by instrumentation in the JavaScript on the home page itself, and reported back to a dedicated telemetry recording service. This measurement will more accurately capture the user experience, although we now need to modify the code to capture this information and build the infrastructure to record it—a specification that has its own reliability requirements.
-->

- 根据服务器日志中的 Latency 列，计算首页加载时间少于 100 毫秒的请求占比。这种度量方式会漏掉未能到达后端的请求。
- 使用探测程序<a id="ref-idm140087959019488"></a>在虚拟机的浏览器中执行 JavaScript，测量首页加载时间少于 100 毫秒的请求占比。这种方法可以发现请求无法到达我们网络的错误，但可能漏掉只影响部分用户的问题。
- 在首页的 JavaScript 代码中埋点，测量首页加载时间少于 100 毫秒的请求占比，并将结果上报给专门的遥测数据记录服务。这种方式能更准确地反映用户体验，但需要修改代码来采集信息，还要搭建记录数据的基础设施。后者本身也有可靠性要求。

<!-- English original
As you can see, a single SLI specification might have multiple SLI implementations, each with its own set of pros and cons in terms of quality (how accurately they capture the experience of a customer), coverage (how well they capture the experience of all customers), and cost.
-->

如你所见，单个 SLI 规范可能具有多个 SLI 实现，每个实现在质量（它们捕获客户体验的准确度）、覆盖范围（他们捕获所有客户的体验的程度）和成本方面都有自己的优缺点。

<!-- English original
Your first attempt at an SLI and SLO doesn’t have to be correct; the most important goal is to get something in place and measured, and to set up a feedback loop so you can improve. (We dive deeper into this topic in [“Continuous Improvement of SLO Targets”](#ref-continuous_improvement_of_slo_targets).)
-->

你对 SLI 和 SLO 的第一次尝试并不一定是正确的；最重要的目标是让一些东西到位和测量，并建立一个反馈循环，以便你可以改进。（我们在[“SLO 目标的持续改进”中深入探讨了这个主题](#ref-continuous_improvement_of_slo_targets)。）

<!-- English original
In [our first book](http://bit.ly/2kIcNYM), we advise against picking an SLO based upon current performance, because this can commit you to unnecessarily strict SLOs.<a id="ref-idm140087959018208"></a> While that advice is true, your current performance can be a good place to start if you don’t have any other information, and if you have a good process for iterating in place (which we’ll cover later). However, don’t let current performance limit you as you refine your SLO: your customers will also come to expect your service to perform at its SLO, so if your service returns successful requests 99.999% of the time in less than 10 ms, any significant regression from that baseline may make them unhappy.
-->

在[我们的第一本书](http://bit.ly/2kIcNYM)中，我们建议不要根据当前的表现选择 SLO，因为这可能会使你对 SLO 进行不必要的严格限制。<a id="ref-idm140087959018208"></a> 虽然该建议是正确的，但如果你没有任何其他信息，并且你有一个很好的迭代流程（我们稍后将介绍），你当前的表现可能是一个很好的起点。但是，不要让当前的性能限制你，因为你完善了你的 SLO：你的客户也将期望你的服务在其 SLO 中执行，因此如果你的服务在 99.999% 的时间内成功返回请求，那么在 10 毫秒的时间内，任何显着的回归都可能使他们不开心。

<!-- English original
To create your first set of SLOs, you need to decide upon a few key SLI specifications that matter to your service. Availability and latency SLOs are pretty common; freshness, durability, correctness, quality, and coverage SLOs also have their place (we’ll talk more about those later).
-->

要创建你的第一组 SLO，你需要确定对你的服务很重要的一些关键 SLI 规范。可用性和延迟 SLO 很常见；新鲜度、耐用性、正确性、质量和覆盖范围也有其位置（我们稍后会详细讨论）。

<!-- English original
If you are having trouble figuring out what sort of SLIs to start with, it helps to start simple:
-->

如果你无法弄清楚从哪种 SLI 开始，这有助于简单地开始：

<!-- English original
- Choose one application for which you want to define SLOs. If your product comprises many applications, you can add those later.
- Decide clearly who the “users” are in this situation. These are the people whose happiness you are optimizing.
- Consider the common ways your users interact with your system—common tasks and critical activities.
- Draw a high-level architecture diagram of your system; show the key components, the request flow, the data flow, and the critical dependencies. Group these components into categories listed in the following section (there may be some overlap and ambiguity; use your intuition and don’t let perfect be the enemy of the good).
-->

- 选择你要为其定义 SLO 的一种应用程序。如果你的产品包含许多应用程序，你可以稍后添加这些应用程序。
- 明确在这个场景中谁是“用户”。你要改善的正是这些人的体验。
- 考虑你的用户与你的系统交互的常见方式——常见任务和关键活动。
- 绘制系统的高级架构图；显示关键组件、请求流、数据流和关键依赖关系。将这些组件分为下一节中列出的类别（可能存在一些重叠和歧义；使用你的直觉，不要让完美成为善的敌人）。

<!-- English original
You should think carefully about exactly what you select as your SLIs, but you also shouldn’t overcomplicate things. Especially if you’re just starting your SLI journey, pick an aspect of your system that’s relevant but easy to measure—you can always iterate and refine later.
-->

你应该仔细考虑你选择的 SLI 是什么，但你也不应该让事情变得过于复杂。特别是如果你刚刚开始你的 SLI 之旅，请选择系统中相关但易于衡量的方面——你可以随时迭代和改进。

<!-- English original
<a id="ref-types_of_components"></a>
-->

<a id="ref-types_of_components"></a>

<!-- English original
<a id="sec-5"></a>
-->

<a id="sec-5"></a>

<!-- English original
#### Types of components
-->

#### 组件类型

<!-- English original
The easiest way to get started with setting SLIs is to abstract your system into a few common types of components.<a id="ref-idm140087959000768"></a> You can then use our list of suggested SLIs for each component to choose the ones most relevant to your service:<a id="ref-idm140087958999968"></a>
-->

开始设置 SLI 的最简单方法是将你的系统抽象为几种常见的组件类型。<a id="ref-idm140087959000768"></a> 然后，你可以使用我们建议的每个组件的 SLI 列表来选择与你的服务最相关的组件：<a id="ref-idm140087958999968"></a>

<!-- English original
**<dfn>Request-driven</dfn>**
-->

**<dfn>请求驱动</dfn>**

<!-- English original
The user creates some type of event and expects a response.<a id="ref-idm140087958997008"></a> For example, this could be an HTTP service where the user interacts with a browser or an API for a mobile application.
-->

用户创建某种类型的事件并期望得到响应。<a id="ref-idm140087958997008"></a> 例如，这可以是用户与浏览器或移动应用程序的 API 交互的 HTTP 服务。

<!-- English original
**<dfn>Pipeline</dfn>**
-->

**<dfn>流水线</dfn>**

<!-- English original
A system that takes records as input, mutates them, and places the output somewhere else.<a id="ref-idm140087958995040"></a> This might be a simple process that runs on a single instance in real time, or a multistage batch process that takes many hours. Examples include:
-->

一个将记录作为输入、改变它们并将输出放在其他地方的系统。<a id="ref-idm140087958995040"></a> 这可能是一个在单个实例上实时运行的简单过程，或者是需要数小时的多阶段批处理过程。示例包括：

<!-- English original
- A system that periodically reads data from a relational database and writes it into a distributed hash table for optimized serving
- A video processing service that converts video from one format to another
- A system that reads in log files from many sources to generate reports
- A monitoring system that pulls metrics from remote servers and generates time series and alerts
-->

- 定期从关系数据库中读取数据并将其写入分布式哈希表以优化服务的系统
- 一种视频处理服务，将视频从一种格式转换为另一种格式
- 一个从多个来源读取日志文件以生成报告的系统
- 一种从远程服务器中提取指标并生成时间序列和告警的监控系统

<!-- English original
**<dfn>Storage</dfn>**
-->

**<dfn>储存器</dfn>**

<!-- English original
A system <a id="ref-idm140087958988464"></a>that accepts data (e.g., bytes, records, files, videos) and makes it available to be retrieved at a later date.<a id="ref-idm140087958987232"></a><a id="ref-idm140087958986064"></a>
-->

一个接受数据（例如，字节、记录、文件、视频）的系统 <a id="ref-idm140087958988464"></a>，并使其可在以后检索。<a id="ref-idm140087958987232"></a><a id="ref-idm140087958986064"></a>

<!-- English original
<a id="ref-worked_example"></a>
-->

<a id="ref-worked_example"></a>

<!-- English original
<a id="sec-6"></a>
-->

<a id="sec-6"></a>

<!-- English original
## A Worked Example
-->

## 完整示例

<!-- English original
Consider a simplified architecture for a mobile phone<a id="ref-ix_SLIarch"></a> game, <a id="ref-ix_SLOimpl"></a>shown in [Figure 2-1](#ref-architecture_for_an_example_mobile_phone).
-->

考虑手机 <a id="ref-ix_SLIarch"></a> 游戏的简化架构，<a id="ref-ix_SLOimpl"></a>如图 [图 2-1](#ref-architecture_for_an_example_mobile_phone) 所示。

<!-- English original
<a id="ref-architecture_for_an_example_mobile_phone"></a>
-->

<a id="ref-architecture_for_an_example_mobile_phone"></a>

<!-- English original
![Architecture for an example mobile phone game](assets/tsrw_0201.png)
-->

![示例手机游戏的架构](assets/tsrw_0201.png)

<!-- English original
<em>Figure 2-1. Architecture for an example mobile phone game</em>
-->

<em>图 2-1　示例手机游戏的架构</em>

<!-- English original
The app running on the user’s phone interacts with an HTTP API running in the cloud. The API writes state changes to a permanent storage system. A pipeline periodically runs over this data to generate league tables that provide high scores for today, this week, and all time. This data is written to a separate league table data store, and the results are available via the mobile app (for in-game scores) and a website. Users can upload custom avatars, which are used both in-game via the API and in the high score website, to the User Data table.
-->

在用户手机上运行的应用程序与在云中运行的 HTTP API 进行交互。API 将状态更改写入永久存储系统。流水线定期运行这些数据以生成排行榜，为今天、本周和所有时间提供高分。此数据写入单独的联赛表数据存储，结果可通过移动应用程序（用于游戏内分数）和网站获得。用户可以将通过 API 和高分网站在游戏中使用的自定义头像上传到用户数据表。

<!-- English original
Given this setup, we can start thinking about how users interact with the system, and what sort of SLIs would measure the various aspects of a user’s experience.
-->

鉴于此设置，我们可以开始思考用户如何与系统交互，以及什么样的 SLI 将衡量用户体验的各个方面。

<!-- English original
Some of these SLIs may overlap: a request-driven service may have a correctness SLI, a pipeline may have an availability SLI, and durability SLIs might be viewed as a variant on correctness SLIs. We recommend choosing a small number (five or fewer) of SLI types that represent the most critical functionality to your customers.
-->

其中一些 SLI 可能会重叠：请求驱动的服务可能具有正确性 SLI，流水线可能具有可用性 SLI，而持久性 SLI 可能被视为正确性 SLI 的变体。我们建议选择少数（五个或更少）的 SLI 类型，这些类型代表对你的客户最关键的功能。

<!-- English original
In order to capture both the typical user experience and the long tail, we also recommend using multiple grades of SLOs for some types of SLIs. For example, if 90% of users’ requests return within 100 ms, but the remaining 10% take 10 seconds, many users will be unhappy. A latency SLO can capture this user base by setting multiple thresholds: 90% of requests are faster than 100 ms, and 99% of requests are faster than 400 ms. This principle applies to all SLIs with parameters that measure user unhappiness.<a id="ref-idm140087958963344"></a>
-->

为了捕捉典型的用户体验和长尾，我们还建议对某些类型的 SLI 使用多个等级的 SLO。例如，如果 90% 的用户请求在 100 毫秒内退货，但其余 10% 需要 10 秒，许多用户将不满意。延迟 SLO 可以通过设置多个阈值来捕获此用户群：90% 的请求比 100 毫秒快，99% 的请求快于 400 毫秒。该原理适用于所有具有测量用户不快乐的参数的 SLI。<a id="ref-idm140087958963344"></a>

<!-- English original
[Table 2-1](#ref-potential_slis_for_different_types_of_com) provides some common SLIs for different types of services.<a id="ref-idm140087958971728"></a><a id="ref-idm140087958972768"></a>
-->

[表 2-1](#ref-potential_slis_for_different_types_of_com) 为不同类型的服务提供了一些常见的 SLI。<a id="ref-idm140087958971728"></a><a id="ref-idm140087958972768"></a>

<!-- English original
<table class="border" id="ref-potential_slis_for_different_types_of_com">
<caption>Table 2-1. Potential SLIs for different types of components</caption>
<thead>
<tr>
<th><strong>Type of service</strong></th>
<th><strong>Type of SLI</strong></th>
<th><strong>Description</strong></th>
</tr>
</thead>
<tbody>
<tr>
<td>Request-driven</td>
<td>Availability</td>
<td>The proportion of requests that resulted in a successful response.</td>
</tr>
<tr>
<td>Request-driven</td>
<td>Latency</td>
<td>The proportion of requests that were faster than some threshold.</td>
</tr>
<tr>
<td>Request-driven</td>
<td>Quality</td>
<td>If the service degrades gracefully when overloaded or when backends are unavailable, you need to measure the proportion of responses that were served in an undegraded state. For example, if the User Data store is unavailable, the game is still playable but uses generic imagery.<a id="ref-idm140087958956032"></a></td>
</tr>
<tr>
<td>Pipeline</td>
<td>Freshness</td>
<td>The proportion of the data that was updated more recently than some time threshold. Ideally this metric counts how many times a user accessed the data, so that it most accurately reflects the user experience.<a id="ref-idm140087958951008"></a></td>
</tr>
<tr>
<td>Pipeline</td>
<td>Correctness</td>
<td>The proportion of records coming into the pipeline that resulted in the correct value coming out.<a id="ref-idm140087958947840"></a></td>
</tr>
<tr>
<td>Pipeline</td>
<td>Coverage</td>
<td>For batch processing, the proportion of jobs that processed above some target amount of data.<a id="ref-idm140087958944816"></a><br/>
			For streaming processing, the proportion of incoming records that were successfully processed within some time window.</td>
</tr>
<tr>
<td>Storage</td>
<td>Durability</td>
<td>The proportion of records written that can be successfully read. Take particular care<a id="ref-idm140087958941984"></a> with durability SLIs: the data that the user wants may be only a small portion of the data that is stored. For example, if you have 1 billion records for the previous 10 years, but the user wants only the records from today (which are unavailable), then they will be unhappy even though almost all of their data is readable.</td>
</tr>
</tbody>
</table>
-->

<table class="border" id="ref-potential_slis_for_different_types_of_com">
<caption>表 2-1　不同类型组件的潜在 SLI</caption>
<thead>
<tr>
<th><strong>服务类型</strong></th>
<th><strong>SLI 的类型</strong></th>
<th><strong>描述</strong></th>
</tr>
</thead>
<tbody>
<tr>
<td>请求驱动</td>
<td>可用性</td>
<td>导致成功响应的请求比例。</td>
</tr>
<tr>
<td>请求驱动</td>
<td>延迟</td>
<td>比某个阈值快的请求比例。</td>
</tr>
<tr>
<td>请求驱动</td>
<td>质量</td>
<td>如果服务在超载或后端不可用时优雅地降级，则需要测量在未降级状态下服务的响应比例。例如，如果用户数据存储不可用，游戏仍然可以玩，但使用通用图像。<a id="ref-idm140087958956032"></a></td>
</tr>
<tr>
<td>流水线</td>
<td>新鲜</td>
<td>最近更新的数据的比例超过了某个时间阈值。理想情况下，此指标计算用户访问数据的次数，以便最准确地反映用户体验。<a id="ref-idm140087958951008"></a></td>
</tr>
<tr>
<td>流水线</td>
<td>精密</td>
<td>流水线接收的记录中，输出值正确的记录所占的比例。<a id="ref-idm140087958947840"></a></td>
</tr>
<tr>
<td>流水线</td>
<td>覆盖范围</td>
<td>对于批处理，处理了高于目标数据量的作业比例。<a id="ref-idm140087958944816"></a><br/>
			对于流式处理，在某个时间窗口内成功处理的传入记录的比例。</td>
</tr>
<tr>
<td>储存器</td>
<td>续航力</td>
<td>已写入的记录中能够成功读取的比例。选择持久性 SLI 时要格外谨慎<a id="ref-idm140087958941984"></a>，因为用户需要的数据可能只占全部存储数据的一小部分。例如，过去 10 年你存储了 10 亿条记录，用户却只想看今天的记录。如果今天的记录不可用，即使几乎所有其他数据都能读取，用户也不会满意。</td>
</tr>
</tbody>
</table>

<!-- English original
<a id="ref-moving_from_sli_specification_to_sli_impl"></a>
-->

<a id="ref-moving_from_sli_specification_to_sli_impl"></a>

<!-- English original
<a id="sec-7"></a>
-->

<a id="sec-7"></a>

<!-- English original
### Moving from SLI Specification to SLI Implementation
-->

### 从定义 SLI 到实现 SLI

<!-- English original
Now that we know our SLI specifications, we need to start thinking about how to implement them.<a id="ref-ix_SLOimplSLIsp"></a><a id="ref-idm140087958938992"></a>
-->

既然我们知道了我们的 SLI 规范，我们需要开始思考如何实现它们。<a id="ref-ix_SLOimplSLIsp"></a><a id="ref-idm140087958938992"></a>

<!-- English original
For your first SLIs, <a id="ref-idm140087958935312"></a>choose something that requires a minimum of engineering work. If your web server logs are already available, but setting up probes would take weeks and instrumenting your JavaScript would take months, use the logs.
-->

对于你的第一个 SLI，<a id="ref-idm140087958935312"></a>选择需要最少工程工作的东西。如果你的 Web 服务器日志已经可用，但设置探测需要数周时间，并且你的 JavaScript 需要数月的时间，请使用日志。

<!-- English original
You need enough information to measure the SLI: for availability, you need the success/failure status; for slow requests, you need the time taken to serve the request. You may need to reconfigure your web server to record this information. If you’re using a cloud-based service, some of this information may already be available in a monitoring dashboard.
-->

你需要足够的信息来衡量 SLI：对于可用性，你需要成功/失败状态；对于慢速请求，你需要为请求提供服务所需的时间。你可能需要重新配置你的 Web 服务器以记录此信息。如果你使用的是基于云的服务，其中一些信息可能已经在监控仪表盘中可用。

<!-- English original
There are various options for SLI implementations for our example architecture, each with its own pros and cons. The following sections detail SLIs for the three types of components in our system.
-->

我们的示例架构有各种 SLI 实现选项，每个选项都有自己的优缺点。以下部分详细介绍了我们系统中三种类型的组件的 SLI。

<!-- English original
<a id="ref-api_and_http_server_availability_and_late"></a>
-->

<a id="ref-api_and_http_server_availability_and_late"></a>

<!-- English original
<a id="sec-8"></a>
-->

<a id="sec-8"></a>

<!-- English original
#### API and HTTP server availability and latency
-->

#### API 和 HTTP 服务器的可用性与延迟

<!-- English original
For all of the considered SLI implementations, we base the response success on the HTTP status code.<a id="ref-idm140087958932800"></a><a id="ref-idm140087958927920"></a><a id="ref-idm140087958931792"></a> 5XX responses count against SLO, while all other requests are considered successful.<a id="ref-idm140087958924576"></a><a id="ref-idm140087958925616"></a> Our availability SLI is the proportion of successful requests, and our latency SLIs are the proportion of requests that are faster than defined thresholds.
-->

对于所有考虑的 SLI 实现，我们基于 HTTP 状态代码的响应成功。<a id="ref-idm140087958932800"></a><a id="ref-idm140087958927920"></a><a id="ref-idm140087958931792"></a> 5xx 响应计数 SLO，而所有其他请求都被认为是成功的。<a id="ref-idm140087958924576"></a><a id="ref-idm140087958925616"></a> 我们的可用性 SLI 是成功请求的比例，而我们的延迟 SLI 是请求快于定义的阈值的比例。

<!-- English original
Your SLIs should be specific and measurable. To summarize the list of potential candidates provided in [“What to Measure: Using SLIs”](#ref-what_to_measure_using_slis), your SLIs can use one or more of<a id="ref-idm140087958922608"></a><a id="ref-idm140087958919856"></a> the following sources:
-->

你的 SLI 应该是具体且可衡量的。要总结 [“测量什么：使用 SLI”](#ref-what_to_measure_using_slis) 中提供的潜在候选人列表，你的 SLI 可以使用 <a id="ref-idm140087958922608"></a> <a id="ref-idm140087958919856"></a>中的一项或多项以下来源：

<!-- English original
- Application server logs
- Load balancer monitoring
- Black-box monitoring
- Client-side instrumentation
-->

- 应用程序服务器日志
- 负载均衡器监控
- 黑盒监控
- 客户端仪器

<!-- English original
Our example uses the load balancer monitoring, as the metrics are already available and provide SLIs that are closer to the user’s experience than those from the application server’s logs.
-->

我们的示例使用负载均衡器监控，因为这些指标已经可用，并提供比应用程序服务器日志中更接近用户体验的 SLI。

<!-- English original
<a id="ref-pipeline_freshnesscomma_coveragecomma_and"></a>
-->

<a id="ref-pipeline_freshnesscomma_coveragecomma_and"></a>

<!-- English original
<a id="sec-9"></a>
-->

<a id="sec-9"></a>

<!-- English original
#### Pipeline freshness, coverage, and correctness
-->

#### 数据流水线的新鲜度、覆盖率和正确性

<!-- English original
When our pipeline updates the league table, it records a watermark containing the timestamp of <a id="ref-idm140087958909520"></a>when the data was updated.<a id="ref-idm140087958910976"></a> Some<a id="ref-idm140087958908144"></a> example SLI<a id="ref-idm140087958906640"></a> implementations:
-->

当我们的流水线更新排队表时，它会记录一个水印，其中包含更新数据时 <a id="ref-idm140087958909520"></a> 的时间戳。<a id="ref-idm140087958910976"></a> some<a id="ref-idm140087958908144"></a> 示例 SLI<a id="ref-idm140087958906640"></a> 实现：

<!-- English original
- Run a periodic query across the league table, counting the total number of fresh records and the total number of records. This will treat each stale record as equally important, regardless of how many users saw the data.
- Make all clients of the league table check the watermark when they request fresh data and increment a metric counter saying that data was requested. Increment another counter if the data was fresher than a predefined threshold.
-->

- 在排行榜上运行一个周期性的查询，计算新记录的总数和记录的总数。无论用户有多少人看到数据，这都会将每个陈旧的记录视为同样重要。
- 让排队的所有客户端在请求新数据时检查水印，并增加一个指标计数器，说明请求数据。如果数据比预定义的阈值更新鲜，请增加另一个计数器。

<!-- English original
From these two options, our example uses the client-side implementation, as it gives SLIs that are much more closely correlated with user experience and are straightforward to add.
-->

从这两个选项中，我们的示例使用客户端实现，因为它为 SLI 提供了与用户体验更密切相关且易于添加的 SLI。

<!-- English original
To calculate our coverage SLI, our <a id="ref-idm140087958902864"></a>pipeline exports the number of records that it should have processed and the number of records that it successfully processed. This metric may miss records that our pipeline did not know about due to misconfiguration.
-->

为了计算我们的覆盖 SLI，我们的 <a id="ref-idm140087958902864"></a> 流水线导出了它应该处理的记录数量和它成功处理的记录数量。此指标可能会因配置错误而错过我们的流水线不知道的记录。

<!-- English original
We have a couple potential approaches to measure correctness:
-->

我们有几种潜在的方法来衡量正确性：

<!-- English original
- Inject data with known outputs into the system, and count the proportion of times that the output matches our expectations.
- Use a method to calculate correct output based on input that is distinct from our pipeline itself (and likely more expensive, and therefore not suitable for our pipeline). Use this to sample input/output pairs, and count the proportion of correct output records. This methodology assumes that creating such a system is both possible and practical.
-->

- 将已知输出的数据注入系统中，并计算输出与我们预期的输出的比例。
- 使用一种与我们的流水线本身不同的输入（可能更昂贵，因此不适合我们的流水线）来计算正确的输出的方法。用它来采样输入/输出对，并计算正确输出记录的比例。这种方法假设创建这样的系统是可能的和实用的。

<!-- English original
Our example bases its correctness SLI on some manually curated data in the game state database, with known good outputs that are tested every time the pipeline runs. Our SLI is the proportion of correct entries for our test data. In order for this SLI to be representative of the actual user experience, we need to make sure that our manually curated data is representative of real-world data.
-->

我们的示例将其正确性 SLI 基于游戏状态数据库中的一些手动策划的数据，已知良好的输出，每次流水线运行时都会进行测试。我们的 SLI 是我们测试数据的正确条目的比例。为了使这个 SLI 能够代表实际的用户体验，我们需要确保我们手动策划的数据代表真实世界的数据。

<!-- English original
<a id="ref-measuring_the_slis"></a>
-->

<a id="ref-measuring_the_slis"></a>

<!-- English original
<a id="sec-10"></a>
-->

<a id="sec-10"></a>

<!-- English original
### Measuring the SLIs
-->

### 度量 SLI

<!-- English original
[Figure 2-2](#ref-how_our_monitoring_system_collects_sli_me) shows how our <a id="ref-ix_measSLI"></a>white-box monitoring <a id="ref-ix_SLImeas"></a>system collects <a id="ref-ix_SLOimplmeas"></a>metrics from the various components of the example application.
-->

[图 2-2](#ref-how_our_monitoring_system_collects_sli_me) 显示了我们的 <a id="ref-ix_measSLI"></a>白盒监控 <a id="ref-ix_SLImeas"></a>系统如何从示例应用程序的各个组件中收集 <a id="ref-ix_SLOimplmeas"></a> 度量。

<!-- English original
<a id="ref-how_our_monitoring_system_collects_sli_me"></a>
-->

<a id="ref-how_our_monitoring_system_collects_sli_me"></a>

<!-- English original
![How our monitoring system collects SLI metrics](assets/tsrw_0202.png)
-->

![我们的监控系统如何收集 SLI 指标](assets/tsrw_0202.png)

<!-- English original
<em>Figure 2-2. How our monitoring system collects SLI metrics</em>
-->

<em>图 2-2　我们的监控系统如何收集 SLI 指标</em>

<!-- English original
Let’s walk through an example of using metrics from our monitoring system to calculate our starter SLOs. While our example uses availability and latency metrics, the same principles apply to all other potential SLOs. For a full list of the metrics that our system uses, see [Appendix A](appendix-a-example-slo-document.md#ref-example_slo_document). All of our examples use [Prometheus notation](https://prometheus.io/).
-->

让我们来看看使用我们监控系统的指标来计算我们的 Starter SLO 的示例。虽然我们的示例使用可用性和延迟性指标，但相同的原则适用于所有其他潜在 SLO。有关我们系统使用的指标的完整列表，请参阅 [附录 A](appendix-a-example-slo-document.md#ref-example_slo_document)。我们所有的例子都使用[Prometheus 符号](https://prometheus.io/)。

<!-- English original
<a id="ref-load_balancer_metrics"></a>
-->

<a id="ref-load_balancer_metrics"></a>

<!-- English original
<a id="sec-11"></a>
-->

<a id="sec-11"></a>

<!-- English original
#### Load balancer metrics
-->

#### 负载均衡器指标

<!-- English original
Total requests by backend (`"api"` or `"web"`) and response code:
-->

后端（`"api"` 或 `"web"`）的请求总数和响应代码：

<!-- English original
~~~
http_requests_total{host="api", status="500"}
~~~
-->

~~~
http_requests_total{host="api", status="500"}
~~~

<!-- English original
Total latency, as a cumulative histogram; each bucket counts the number of requests that took less than or equal to that time:
-->

总潜伏期，作为累积直方图；每个存储桶计算少于或等于该时间的请求数：

<!-- English original
~~~
http_request_duration_seconds{host="api", le="0.1"}
http_request_duration_seconds{host="api", le="0.2"}
http_request_duration_seconds{host="api", le="0.4"}
~~~
-->

~~~
http_request_duration_seconds{host="api", le="0.1"}
http_request_duration_seconds{host="api", le="0.2"}
http_request_duration_seconds{host="api", le="0.4"}
~~~

<!-- English original
Generally speaking, it is better to count the slow requests than to approximate them with a histogram. But, because that information isn’t available, we use the histogram provided by our monitoring system. Another approach would be to base explicit slow request counts on the various slowness thresholds in the load balancer’s configuration (e.g., for thresholds of 100 ms and 500 ms). This strategy would provide more accurate numbers but require more configuration, which makes changing the thresholds retroactively harder.
-->

一般来说，计算慢速请求比用直方图来近似它们要好。但是，由于这些信息不可用，我们使用监控系统提供的直方图。另一种方法是将明确的慢速请求计数基于负载均衡器配置中的各种慢速阈值（例如，对于 100 毫秒和 500 毫秒的阈值）。这种策略会提供更准确的数字，但需要更多的配置，这使得追溯改变阈值变得更加困难。

<!-- English original
~~~
http_request_duration_seconds{host="api", le="0.1"}
http_request_duration_seconds{host="api", le="0.5"}
~~~
-->

~~~
http_request_duration_seconds{host="api", le="0.1"}
http_request_duration_seconds{host="api", le="0.5"}
~~~

<!-- English original
<a id="ref-calculating_the_slis"></a>
-->

<a id="ref-calculating_the_slis"></a>

<!-- English original
<a id="sec-12"></a>
-->

<a id="sec-12"></a>

<!-- English original
#### Calculating the SLIs
-->

#### 计算 SLI

<!-- English original
Using the preceding metrics, <a id="ref-idm140087958875936"></a>we can calculate our current SLIs over the previous seven days, as shown in [Table 2-2](#ref-calculations_for_slis_over_the_previous_s).
-->

使用前面的指标，<a id="ref-idm140087958875936"></a>我们可以计算过去 7 天的当前 SLI，如 [表 2-2](#ref-calculations_for_slis_over_the_previous_s) 所示。

<!-- English original
<table class="border" id="ref-calculations_for_slis_over_the_previous_s">
<caption>Table 2-2. Calculations for SLIs over the previous seven days</caption>
<thead>
<tr>
<th> </th>
<th> </th>
</tr>
</thead>
<tbody>
<tr>
<td>Availability</td>
<td>
<pre>
sum(rate(http_requests_total{host="api", status!~"5.."}[7d]))
/
sum(rate(http_requests_total{host="api"}[7d])
</pre>
</td>
</tr>
<tr>
<td>Latency</td>
<td>
<pre>
histogram_quantile(0.9, rate(http_request_duration_seconds_bucket[7d]))
histogram_quantile(0.99, rate(http_request_duration_seconds_bucket[7d]))
</pre>
</td>
</tr>
</tbody>
</table>
-->

<table class="border" id="ref-calculations_for_slis_over_the_previous_s">
<caption>表 2-2　过去 7 天 SLI 的计算</caption>
<thead>
<tr>
<th> </th>
<th> </th>
</tr>
</thead>
<tbody>
<tr>
<td>可用性</td>
<td>
<pre>
sum(rate(http_requests_total{host="api", status!~"5.."}[7d]))
/
sum(rate(http_requests_total{host="api"}[7d])
</pre>
</td>
</tr>
<tr>
<td>延迟</td>
<td>
<pre>
histogram_quantile(0.9, rate(http_request_duration_seconds_bucket[7d]))
histogram_quantile(0.99, rate(http_request_duration_seconds_bucket[7d]))
</pre>
</td>
</tr>
</tbody>
</table>

<!-- English original
<a id="ref-using_the_slis_to_calculate_starter_slos"></a>
-->

<a id="ref-using_the_slis_to_calculate_starter_slos"></a>

<!-- English original
<a id="sec-13"></a>
-->

<a id="sec-13"></a>

<!-- English original
### Using the SLIs to Calculate Starter SLOs
-->

### 根据 SLI 设定初始 SLO

<!-- English original
We can <a id="ref-idm140087958860768"></a>round <a id="ref-idm140087958858352"></a>down <a id="ref-idm140087958856640"></a>these SLIs to manageable <a id="ref-idm140087958854688"></a>numbers (e.g., two significant figures of availability, or up to 50 ms<sup><a id="ref-ch02fn5-marker"></a>[5](#ref-ch02fn5)</sup> of latency) to<a id="ref-idm140087958853040"></a> obtain our starting SLOs.
-->

我们可以 <a id="ref-idm140087958860768"></a> 将 <a id="ref-idm140087958858352"></a> 向下 <a id="ref-idm140087958856640"></a>这些 SLI 设置为可管理的 <a id="ref-idm140087958854688"></a> 数字（例如，两个有效数字，或高达 50 ms<sup><a id="ref-ch02fn5-marker"></a>[5](#ref-ch02fn5)</sup> 的延迟）到 <a id="ref-idm140087958853040"></a> 获得我们的起始 SLO。

<!-- English original
For example, over four weeks, the API metrics show:
-->

例如，在四个星期内，API 指标显示：

<!-- English original
- Total requests: 3,663,253
- Total successful requests: 3,557,865 (97.123%)
- 90th percentile latency: 432 ms
- 99th percentile latency: 891 ms
-->

- 总请求：3,663,253
- 成功申请总数：3,557,865 (97.123%)
- 第 90 个百分比延迟：432 毫秒
- 第 99 个百分位延迟：891 毫秒

<!-- English original
We repeat this process for the other SLIs, and<a id="ref-idm140087958844192"></a> create a proposed SLO for the API, shown in [Table 2-3](#ref-proposed_slos_for_the_api).
-->

我们对其他 SLI 重复此过程，<a id="ref-idm140087958844192"></a> 为 API 创建了一个建议的 SLO，如 [表 2-3](#ref-proposed_slos_for_the_api) 所示。

<!-- English original
<table class="border pagebreak-before" id="ref-proposed_slos_for_the_api">
<caption>Table 2-3. Proposed SLOs for the API</caption>
<thead>
<tr>
<th><strong>SLO type</strong></th>
<th><strong>Objective</strong></th>
</tr>
</thead>
<tbody>
<tr>
<td>Availability</td>
<td>97%</td>
</tr>
<tr>
<td>Latency</td>
<td>90% of requests &lt; 450 ms</td>
</tr>
<tr>
<td>Latency</td>
<td>99% of requests &lt; 900 ms</td>
</tr>
</tbody>
</table>
-->

<table class="border pagebreak-before" id="ref-proposed_slos_for_the_api">
<caption>表 2-3　API 的拟议 SLO</caption>
<thead>
<tr>
<th><strong>SLO 类型</strong></th>
<th><strong>目标</strong></th>
</tr>
</thead>
<tbody>
<tr>
<td>可用性</td>
<td>97%</td>
</tr>
<tr>
<td>延迟</td>
<td>90% 的请求延迟低于 450 毫秒</td>
</tr>
<tr>
<td>延迟</td>
<td>99% 的请求延迟低于 900 毫秒</td>
</tr>
</tbody>
</table>

<!-- English original
[Appendix A](appendix-a-example-slo-document.md#ref-example_slo_document) provides a full example of an SLO document. This document includes SLI implementations, which we omitted here for brevity.
-->

[附录 A](appendix-a-example-slo-document.md#ref-example_slo_document) 提供了 SLO 文档的完整示例。本文档包括 SLI 实现，为了简洁起见，我们在此省略了这些实现。

<!-- English original
Based upon this proposed SLI, we can calculate our error budget over those four weeks, as shown in [Table 2-4](#ref-error_budget_over_four_weeks).
-->

基于这个提议的 SLI，我们可以计算这四个星期的错误预算，如 [表 2-4](#ref-error_budget_over_four_weeks) 所示。

<!-- English original
<table class="border" id="ref-error_budget_over_four_weeks">
<caption>Table 2-4. Error budget over four weeks</caption>
<thead>
<tr>
<th><strong>SLO</strong></th>
<th><strong>Allowed failures</strong></th>
</tr>
</thead>
<tbody>
<tr>
<td>97% availability</td>
<td>109,897</td>
</tr>
<tr>
<td>90% of requests faster than 450 ms</td>
<td>366,325</td>
</tr>
<tr>
<td>99% of requests faster than 900 ms</td>
<td>36,632</td>
</tr>
</tbody>
</table>
-->

<table class="border" id="ref-error_budget_over_four_weeks">
<caption>表 2-4　四个星期的错误预算</caption>
<thead>
<tr>
<th><strong>SLO</strong></th>
<th><strong>允许的失败</strong></th>
</tr>
</thead>
<tbody>
<tr>
<td>97% 可用性</td>
<td>109,897</td>
</tr>
<tr>
<td>90% 的请求速度超过 450 毫秒</td>
<td>366,325</td>
</tr>
<tr>
<td>99% 的请求速度超过 900 毫秒</td>
<td>36,632</td>
</tr>
</tbody>
</table>

<!-- English original
<a id="ref-choosing_an_appropriate_time_window"></a>
-->

<a id="ref-choosing_an_appropriate_time_window"></a>

<!-- English original
<a id="sec-14"></a>
-->

<a id="sec-14"></a>

<!-- English original
## Choosing an Appropriate Time Window
-->

## 选择合适的时间窗口

<!-- English original
SLOs can be defined over various time intervals, and can use either a rolling window or a calendar-aligned window (e.g., a month).<a id="ref-idm140087958821904"></a><a id="ref-idm140087958820080"></a> There are several factors you need to account for when choosing the window.
-->

SLO 可以在不同的时间间隔内定义，并且可以使用滚动窗口或日历对齐的窗口（例如，一个月）。<a id="ref-idm140087958821904"></a><a id="ref-idm140087958820080"></a> 选择窗口时，你需要考虑几个因素。

<!-- English original
Rolling windows are more closely aligned with user experience: if you have a large outage on the final day of a month, your user doesn’t suddenly forget about it on the first day of the following month. We recommend defining this period as an integral number of weeks so it always contains the same number of weekends. For example, if you use a 30-day window, some periods might include four weekends while others include five weekends. If weekend traffic differs significantly from weekday traffic, your SLIs may vary for uninteresting reasons.
-->

滚动的窗口与用户体验更紧密地对齐：如果你在一个月的最后一天出现大中断，你的用户不会在下个月的第一天突然忘记它。我们建议将此时间段定义为整数周数，因此它始终包含相同数量的周末。例如，如果你使用 30 天的窗口期，某些时间段可能包括四个周末，而其他时间则包括五个周末。如果周末流量与平日流量有很大差异，你的 SLI 可能会因无趣的原因而有所不同。

<!-- English original
Calendar windows are more closely aligned with business planning and project work. For example, you might evaluate your SLOs every quarter to determine where to focus the next quarter’s project headcount. Calendar windows also introduce some element of uncertainty: in the middle of the quarter, it is impossible to know how many requests you will receive for the rest of the quarter. Therefore, decisions made mid-quarter must speculate as to how much error budget you’ll spend in the remainder of the quarter.
-->

日历窗口与业务规划和项目工作更紧密地保持一致。例如，你可能会每个季度评估你的 SLO，以确定下一季度的项目人数。日历窗口还引入了一些不确定因素：在本季度中期，你将无法知道你将在本季度剩余时间内收到多少请求。因此，季度中做出的决定必须推测你将在本季度剩余时间内花费多少错误预算。

<!-- English original
Shorter time windows allow you to make decisions more quickly: if you missed your SLO for the previous week, then small course corrections—prioritizing relevant bugs, for example—can help avoid SLO violations in future weeks.
-->

较短的时间窗口可以让你更快地做出决定：如果你错过了上周的 SLO，那么小的课程更正——例如，优先考虑相关错误——可以帮助避免未来几周的 SLO 违规行为。

<!-- English original
Longer time periods are better for more strategic decisions: for example, if you could choose only one of three large projects, would you be better off moving to a high-availability distributed database, automating your rollout and rollback procedure, or deploying a duplicate stack in another zone? You need more than a week’s worth of data to evaluate large multiquarter projects; the amount of data required is roughly commensurate with the amount of engineering work being proposed to fix it.
-->

更长的时间段更适合更具战略性的决策：例如，如果你只能选择三个大型项目中的一个，那么你最好迁移到高可用性分布式数据库、自动化展开和回滚过程，还是在另一个区域中部署重复的堆栈？你需要超过一周的数据来评估大型多季度项目；所需的数据量与拟议的工程工作量大致相称。

<!-- English original
We have found a four-week rolling window to be a good general-purpose interval. We complement this time frame with weekly summaries for task prioritization and quarterly summarized reports for project planning.
-->

我们发现一个四个星期的滚动窗口是一个很好的通用间隔。我们用任务优先级的每周摘要和项目规划的季度汇总报告来补充这个时间框架。

<!-- English original
If the data source allows, you can then use this proposed SLO to calculate your actual SLO performance over that interval: if you set your initial SLO based on actual measurements, by design, you met your SLO. But we can also gather interesting information about the distribution. Were there any days during the past four weeks when our service did not meet its SLO? Do these days correlate with actual incidents? Was there (or should there have been) some action taken on those days in response to incidents?
-->

如果数据源允许，你可以使用此建议的 SLO 计算你在该间隔内的实际 SLO 性能：如果你根据实际测量值设置初始 SLO，则按设计满足你的 SLO。但我们也可以收集有关分布的有趣信息。在过去的四个星期里，我们的服务没有达到 SLO 的情况吗？这些天是否与实际事件相关？在那些日子里，是否有（或应该有）采取一些行动来应对事件？

<!-- English original
If you do not have logs, metrics, or any other source of historical performance, you need to configure a data source. For example, as a low-fidelity solution for HTTP services, you can set up a remote monitoring service that performs some kind of periodic health check on the service (a ping or an HTTP GET) and reports back the number of successful requests. A number of online services can easily implement this solution.
-->

如果你没有日志、指标或任何其他历史性能来源，则需要配置数据源。例如，作为 HTTP 服务的低保真解决方案，你可以设置远程监控服务，对服务进行某种定期健康检查（ping 或 HTTP GET）并报告成功请求的数量。许多在线服务可以轻松实现此解决方案。

<!-- English original
<a id="ref-getting_stakeholder_agreement"></a>
-->

<a id="ref-getting_stakeholder_agreement"></a>

<!-- English original
<a id="sec-15"></a>
-->

<a id="sec-15"></a>

<!-- English original
## Getting Stakeholder Agreement
-->

## 与利益相关方达成共识

<!-- English original
In order for a proposed SLO to be useful and effective, <a id="ref-idm140087958805648"></a>you will need to get all stakeholders <a id="ref-idm140087958811984"></a>to agree to it:
-->

为了使提议的 SLO 有用且有效，<a id="ref-idm140087958805648"></a>你需要让所有利益相关方 <a id="ref-idm140087958811984"></a> 同意：

<!-- English original
- The product managers have to agree that this threshold is good enough for users—performance below this value is unacceptably low and worth spending engineering time to fix.
- The product developers need to agree that if the error budget has been exhausted, they will take some steps to reduce risk to users until the service is back in budget (as discussed in [“Establishing an Error Budget Policy”](#ref-establishing_an_error_budget_policy)).
- The team responsible for the production environment who are tasked with defending this SLO have agreed that it is defensible without Herculean effort, excessive toil, and burnout—all of which are damaging to the long-term health of the team and service.
-->

- 产品经理必须同意这个门槛对用户来说已经足够好了——低于这个值的性能是不可接受的低，值得花费工程时间来修复。
- 产品开发人员需要同意，如果错误预算已经用尽，他们将采取一些措施来降低用户的风险，直到服务恢复到预算中（如 [“制定错误预算策略”](#ref-establishing_an_error_budget_policy)）。
- 负责为这个 SLO 辩护的负责生产环境的团队同意，如果没有巨大的努力、过度的琐碎事务和倦怠，所有这些都损害了团队的长期健康和服务。

<!-- English original
Once all of these points are agreed upon, the hard part is done.<sup><a id="ref-ch02fn6-marker"></a>[6](#ref-ch02fn6)</sup> You have started your SLO journey, and the remaining steps entail iterating from this starting point.
-->

一旦所有这些观点达成一致，困难的部分就完成了。<sup><a id="ref-ch02fn6-marker"></a>[6](#ref-ch02fn6)</sup> 你已经开始了你的 SLO 之旅，其余的步骤需要从这个起点进行迭代。

<!-- English original
To defend your SLO you will need to set up monitoring and alerting (see [Chapter 5](05-alerting-on-slos.md#ref-alerting_on_slos)) so that engineers receive timely notifications of threats to the error budget before those threats become deficits.
-->

为了捍卫你的 SLO，你需要设置监控和告警（参见 [第 5](05-alerting-on-slos.md#ref-alerting_on_slos) 章），以便工程师在这些威胁成为赤字之前及时收到有关错误预算威胁的通知。

<!-- English original
<a id="ref-establishing_an_error_budget_policy"></a>
-->

<a id="ref-establishing_an_error_budget_policy"></a>

<!-- English original
<a id="sec-16"></a>
-->

<a id="sec-16"></a>

<!-- English original
### Establishing an Error Budget Policy
-->

### 制定错误预算策略

<!-- English original
Once you have an SLO, you can use the SLO to derive an error budget.<a id="ref-idm140087958796336"></a> In order to use this error budget, you need a policy outlining what to do when your service runs out of budget.<a id="ref-idm140087958798912"></a>
-->

一旦你有了 SLO，你就可以使用 SLO 来推导错误预算。<a id="ref-idm140087958796336"></a> 为了使用此错误预算，你需要一份政策，概述你的服务预算用完时该怎么做。<a id="ref-idm140087958798912"></a>

<!-- English original
Getting the error budget policy approved by all key stakeholders—the product manager, the development team, and the SREs—is a good test for whether the SLOs are fit for purpose:
-->

获得所有主要利益相关方（产品经理、开发团队和 SRE）批准的错误预算策略是 SLO 是否适合目的的良好测试：

<!-- English original
- If the SREs feel that the SLO is not defensible without undue amounts of toil, they can make a case for relaxing some of the objectives.
- If the development team and product manager feel that the increased resources they’ll have to devote to fixing reliability will cause feature release velocity to fall below acceptable levels, then they can also argue for relaxing objectives. Remember that lowering the SLOs also lowers the number of situations to which the SREs will respond; the product manager needs to understand this tradeoff.
- If the product manager feels that the SLO will result in a bad experience for a significant number of users before the error budget policy prompts anyone to address an issue, the SLOs are likely not tight enough.
-->

- 如果 SRE 认为 SLO 在没有过多的琐碎事务的情况下是不可辩护的，他们可以为放松一些目标提供理由。
- 如果开发团队和产品经理认为他们必须投入更多的资源来确定可靠性将导致功能发布速度低于可接受的水平，那么他们也可以争论放松目标。请记住，降低 SLO 还可以降低 SRE 响应的情况数量；产品经理需要了解这种权衡。
- 如果产品经理认为 SLO 会在错误预算策略提示任何人解决问题之前给大量用户带来不良体验，那么 SLO 可能不够紧。

<!-- English original
If all three parties do not agree to enforce the error budget policy, you need to iterate on the SLIs and SLOs until all stakeholders are happy. Decide how to move forward and what you need to make the decision: more data, more resources, or a change to the SLI or SLO?
-->

如果所有三个方都不同意执行错误预算策略，你需要迭代 SLI 和 SLO，直到所有利益相关方都满意为止。决定如何前进以及做出决定需要什么：更多数据、更多资源或更改 SLI 或 SLO？

<!-- English original
When we talk about enforcing an error budget, we mean that once you exhaust your error budget (or come close to exhausting it), you should do something in order to restore stability to your system.
-->

当我们谈到执行错误预算时，我们的意思是一旦你用完了错误预算（或接近耗尽它），你应该做一些事情来恢复系统的稳定性。

<!-- English original
To make error budget enforcement decisions, you need to start with a written policy. This policy should cover the specific actions that must be taken when a service has consumed its entire error budget for a given period of time, and specify who will take them. Common owners and actions might include:
-->

要做出错误预算执行决定，你需要从书面政策开始。本政策应涵盖服务在给定时间段内消耗其整个错误预算时必须采取的具体操作，并指定将采取哪些措施。共同所有者和行动可能包括：

<!-- English original
- The development team gives top priority to bugs relating to reliability issues over the past four weeks.
- The development team focuses exclusively on reliability issues until the system is within SLO. This responsibility comes with high-level approval to push back on external feature requests and mandates.
- To reduce the risk of more outages, a production freeze halts certain changes to the system until there is sufficient error budget to resume changes.
-->

- 在过去的四个星期里，开发团队对与可靠性问题有关的错误给予了重视。
- 开发团队专注于可靠性问题，直到系统在 SLO 中。这一责任伴随着对外部功能请求和授权的高级别批准。
- 为了降低更多中断的风险，生产冻结停止对系统的某些更改，直到有足够的错误预算来恢复更改。

<!-- English original
Sometimes a service consumes the entirety of its error budget, but not all stakeholders agree that enacting the error budget policy is appropriate. If this happens, you need to return to the error budget policy approval stage.
-->

有时，一项服务会消耗其全部错误预算，但并非所有利益相关方都同意制定错误预算策略是合适的。如果发生这种情况，你需要返回到错误预算策略审批阶段。

<!-- English original
<a id="ref-documenting_the_slo_and_error_budget_poli"></a>
-->

<a id="ref-documenting_the_slo_and_error_budget_poli"></a>

<!-- English original
<a id="sec-17"></a>
-->

<a id="sec-17"></a>

<!-- English original
### Documenting the SLO and Error Budget Policy
-->

### 记录 SLO 和错误预算策略

<!-- English original
An appropriately defined SLO should be documented in a prominent location where other teams and stakeholders can review it.<a id="ref-idm140087958786896"></a><a id="ref-idm140087958780176"></a> This documentation should include the following information:
-->

适当定义的 SLO 应记录在其他团队和利益相关方可以对其进行审查的显着位置。<a id="ref-idm140087958786896"></a><a id="ref-idm140087958780176"></a> 本文档应包括以下信息：

<!-- English original
- The authors of the SLO, the reviewers (who checked it for technical accuracy), and the approvers (who made the business decision about whether it is the right SLO).
- The date on which it was approved, and the date when it should next be reviewed.
- A brief description of the service to give the reader context.
- The details of the SLO: the objectives and the SLI implementations.
- The details of how the error budget is calculated and consumed.
- The rationale behind the numbers, and whether they were derived from experimental or observational data. Even if the SLOs are totally ad hoc, this fact should be documented so that future engineers reading the document don’t make bad decisions based upon ad hoc data.
-->

- SLO 的作者、审稿人（他们检查了技术准确性）和批准者（他们做出了关于是否是正确 SLO 的商业决定）的作者。
- 批准的日期和下次审查的日期。
- 简要说明服务，以提供读者上下文。
- SLO 的详细信息：目标和 SLI 实现。
- 错误预算的计算和消耗的详细信息。
- 数字背后的基本原理，以及它们是否来自实验或观察数据。即使 SLO 完全是临时的，也应该记录这一事实，以便未来阅读文档的工程师不会根据临时数据做出错误的决定。

<!-- English original
How often you review an SLO document depends on the maturity of your SLO culture. When starting out, you should probably review the SLO frequently—perhaps every month. Once the appropriateness of the SLO becomes more established, you can likely reduce reviews to happen quarterly or even less frequently.
-->

你查看 SLO 文件的频率取决于你的 SLO 文化的成熟度。开始时，你可能应该经常查看 SLO——也许每个月。一旦 SLO 的适当性变得更加成熟，你可能会将评论减少到每季度甚至更少的情况。

<!-- English original
The error budget policy should also be documented, and should include the following information:
-->

还应记录错误预算策略，并应包括以下信息：

<!-- English original
- The policy authors, reviewers, and approvers
- The date on which it was approved, and the date when it should next be reviewed
- A brief description of the service to give the reader context
- The actions to be taken in response to budget exhaustion
- A clear escalation path to follow if there is disagreement on the calculation or whether the agreed-upon actions are appropriate in the circumstances
- Depending upon the audience’s level of error budget experience and expertise, it may be beneficial to include an overview of error budgets.
-->

- 政策作者、审稿人和批准人
- 批准的日期和下次审查的日期
- 为读者提供上下文的服务的简要说明
- 应对预算用尽采取的行动
- 如果在计算上存在分歧或商定的行动是否适合在这种情况下，应遵循明确的升级路径
- 根据受众的错误预算经验和专业知识水平，包括对错误预算的概述可能是有益的。

<!-- English original
See [Appendix A](appendix-a-example-slo-document.md#ref-example_slo_document) for an example of an SLO document and an error budget policy.
-->

有关 SLO 文档和错误预算策略的示例，请参见 [附录 A](appendix-a-example-slo-document.md#ref-example_slo_document)。

<!-- English original
<a id="ref-dashboards_and_reports"></a>
-->

<a id="ref-dashboards_and_reports"></a>

<!-- English original
<a id="sec-18"></a>
-->

<a id="sec-18"></a>

<!-- English original
### Dashboards and Reports
-->

### 仪表盘与报告

<!-- English original
In addition to the published SLO and error budget policy documents, it is useful to have reports and dashboards<a id="ref-idm140087958760432"></a> that provide <a id="ref-idm140087958759344"></a>in-time snapshots of the SLO compliance of your services, for communicating with other teams and for spotting problematic areas.<a id="ref-idm140087958757440"></a>
-->

除了已发布的 SLO 和错误预算策略文档外，还可以提供报表和仪表盘 <a id="ref-idm140087958760432"></a> 以提供服务 SLO 合规性的 <a id="ref-idm140087958759344"></a> 时间快照，以便与其他团队进行通信和发现有问题的区域。<a id="ref-idm140087958757440"></a>

<!-- English original
The report in [Figure 2-3](#ref-slo_compliance_report) shows the overall <a id="ref-idm140087958754144"></a>compliance of several services: whether they met all of their quarterly SLOs for the previous year (the numbers in parentheses indicate the number of objectives that were met, and the total number of objectives), and whether their SLIs were trending upward or downward in relation to the previous quarter and the same quarter last year.
-->

[图 2-3](#ref-slo_compliance_report) 中的报告显示了几项服务的整体 <a id="ref-idm140087958754144"></a> 合规性：他们是否满足了上一年的所有季度 SLO（括号中的数字表示所达到的目标数量，以及总数目标），以及他们的 SLI 是与上一季度和去年同一季度的上涨还是下降趋势。

<!-- English original
<a id="ref-slo_compliance_report"></a>
-->

<a id="ref-slo_compliance_report"></a>

<!-- English original
![SLO compliance report](assets/tsrw_0203.png)
-->

![SLO 合规性报告](assets/tsrw_0203.png)

<!-- English original
<em>Figure 2-3. SLO compliance report</em>
-->

<em>图 2-3　SLO 合规性报告</em>

<!-- English original
It is also useful to have dashboards showing SLI trends. <a id="ref-idm140087958749520"></a><a id="ref-idm140087958750320"></a>These dashboards indicate if you are consuming budget at a higher-than-usual rate, or if there are patterns or trends you need to be aware of.
-->

有显示 SLI 趋势的仪表盘也很有用。<a id="ref-idm140087958749520"></a><a id="ref-idm140087958750320"></a>这些仪表盘可指示你是否以高于平常的速度消耗预算，或者是否有你需要了解的模式或趋势。

<!-- English original
The dashboard in [Figure 2-4](#ref-error_budget_dashboard) shows the error budget for a single quarter, midway through that quarter. <a id="ref-idm140087958744400"></a>Here we see that a single event consumed around 15% of the error budget over the course of two days.
-->

[图 2-4](#ref-error_budget_dashboard) 中的仪表盘显示了该季度中期单个季度的错误预算。<a id="ref-idm140087958744400"></a>在这里，我们看到单个事件在两天内消耗了大约 15% 的错误预算。

<!-- English original
<a id="ref-error_budget_dashboard"></a>
-->

<a id="ref-error_budget_dashboard"></a>

<!-- English original
![Error budget dashboard](assets/tsrw_0204.png)
-->

![错误预算仪表盘](assets/tsrw_0204.png)

<!-- English original
<em>Figure 2-4. Error budget dashboard</em>
-->

<em>图 2-4　错误预算仪表盘</em>

<!-- English original
Error budgets can be useful for quantifying these events—for example, “this outage consumed 30% of my quarterly error budget,” or “these are the top three incidents this quarter, ordered by how much error<a id="ref-idm140087958741712"></a> budget they consumed.”
-->

错误预算可用于量化这些事件——例如，“这次中断消耗了我季度错误预算的 30%”，或者“这些是本季度的三大事件，按他们消耗的错误 <a id="ref-idm140087958741712"></a> 预算排序。”

<!-- English original
<a id="ref-continuous_improvement_of_slo_targets"></a>
-->

<a id="ref-continuous_improvement_of_slo_targets"></a>

<!-- English original
<a id="sec-19"></a>
-->

<a id="sec-19"></a>

<!-- English original
## Continuous Improvement of SLO Targets
-->

## 持续改进 SLO

<!-- English original
Every service can benefit from continuous improvement. This is one of the central service goals in [ITIL](https://en.wikipedia.org/wiki/ITIL), for example.<a id="ref-ix_SLOCI"></a>
-->

每项服务都可以从持续改进中受益。例如，这是 [ITIL](https://en.wikipedia.org/wiki/ITIL) 中的核心服务目标之一。<a id="ref-ix_SLOCI"></a>

<!-- English original
Before you can improve your SLO targets, you need a source of information about user satisfaction with your service. There are a huge range of options:
-->

在你改进 SLO 目标之前，你需要有关用户对你的服务的满意度的信息来源。有很多选择：

<!-- English original
- You can count outages that were discovered manually, posts on public forums, support tickets, and calls to customer service.
- You can attempt to measure user sentiment on social media.
- You can add code to your system to periodically sample user happiness.
- You can conduct face-to-face user surveys and samples.
-->

- 你可以计算手动发现的中断、公共论坛上的帖子、支持工单和致电客户服务的电话。
- 你可以尝试在社交媒体上衡量用户情绪。
- 你可以将代码添加到你的系统中，以定期对用户的幸福感进行采样。
- 你可以进行面对面的用户调查和样本。

<!-- English original
The possibilities are endless, and the optimal method depends on your service. We recommend starting with a measurement that’s cheap to collect and iterating from that starting point. Asking your product manager to include reliability into their existing discussions with customers about pricing and functionality is an excellent place to start.
-->

可能性是无穷无尽的，最佳方法取决于你的服务。我们建议从一个便宜的测量开始，并从该起点进行迭代。要求你的产品经理在他们与客户的现有讨论中包含可靠性，这是一个很好的起点。

<!-- English original
<a id="ref-improving_the_quality_of_your_slo"></a>
-->

<a id="ref-improving_the_quality_of_your_slo"></a>

<!-- English original
<a id="sec-20"></a>
-->

<a id="sec-20"></a>

<!-- English original
### Improving the Quality of Your SLO
-->

### 提高 SLO 的质量

<!-- English original
Count your manually detected outages. If you have support tickets, count those too. Look at periods when you had a known outage or incident.<a id="ref-idm140087958729200"></a> Check that these periods correlate with steep drops in error budget. Likewise, look at times when your SLIs indicate an issue, or your service fell out of SLO. Do these time periods correlate with known outages or an increase in support tickets? If you are familiar with statistical analysis, [Spearman’s rank correlation coefficient](http://bit.ly/1RhdJzE) can be a useful way to quantify this relationship.
-->

计算你手动检测到的中断。如果你有支持工单，也可以数一数。查看你已知中断或事件的时期。<a id="ref-idm140087958729200"></a> 检查这些时间段是否与错误预算的急剧下降相关。同样，请查看 SLI 指示问题或你的服务脱离 SLO 的时间。这些时间段是否与已知中断或支持工单增加相关？如果你熟悉统计分析，[Spearman 的秩相关系数](http://bit.ly/1RhdJzE) 可以是量化这种关系的有用方法。

<!-- English original
[Figure 2-5](#ref-graph_showing_the_number_of_support_ticke) shows a graph of the number of support tickets raised per day versus the measured loss in our error budget on that day. <a id="ref-idm140087958726576"></a>While not all tickets are related to reliability issues, there is a correlation between tickets and error budget loss. We see two outliers: one day with only 5 tickets, where we lost 10% of our error budget, and one day with 40 tickets, on which we lost no error budget. Both warrant closer investigation.
-->

[图 2-5](#ref-graph_showing_the_number_of_support_ticke) 显示了每天筹集的支持工单数与当天错误预算中测量的损失的图表。<a id="ref-idm140087958726576"></a>虽然并非所有工单都与可靠性问题有关，但工单与错误预算损失之间存在相关性。我们看到两个异常值：一天只有 5 张罚单，我们损失了 10% 的错误预算，一天有 40 张罚单，我们没有损失预算。两者都需要更仔细的调查。

<!-- English original
<a id="ref-graph_showing_the_number_of_support_ticke"></a>
-->

<a id="ref-graph_showing_the_number_of_support_ticke"></a>

<!-- English original
![Graph showing the number of support tickets per day versus the budget loss on that day](assets/tsrw_0205.png)
-->

![显示每天支持工单数与当天预算损失的图表](assets/tsrw_0205.png)

<!-- English original
<em>Figure 2-5. Graph showing the number of support tickets per day versus the budget loss on that day</em>
-->

<em>图 2-5　显示每天支持工单数与当天预算损失的图表</em>

<!-- English original
If some of your outages and ticket spikes are not captured in any SLI or SLO, or if you have SLI dips and SLO misses that don’t map to user-facing issues, this is a strong sign that your SLO lacks coverage. <a id="ref-idm140087958714992"></a>This situation is totally normal and should be expected. Your SLIs and SLOs should change over time as realities about the service they represent change. Don’t be afraid to examine and refine them over time!
-->

如果你的某些中断和工单峰值没有在任何 SLI 或 SLO 中捕获，或者如果你有无法映射到面向用户的问题的 SLI 下降和 SLO 未命中，这表明你的 SLO 缺乏覆盖范围。<a id="ref-idm140087958714992"></a>这种情况是完全正常的，应该是可以预料的。你的 SLI 和 SLO 应该会随着时间的推移而改变，因为它们所代表的服务的实际变化。不要害怕随着时间的推移检查和完善它们！

<!-- English original
There are several courses of action you can take if your SLO lacks coverage:
-->

如果你的 SLO 缺乏覆盖范围，你可以采取几种行动方案：

<!-- English original
**Change your SLO**
-->

**更改你的 SLO**

<!-- English original
If your SLIs indicated a problem, but your SLOs didn’t prompt anyone to notice or respond, you may need to tighten your SLO.
-->

如果你的 SLI 表明有问题，但你的 SLO 没有提示任何人注意或回应，你可能需要收紧你的 SLO。

<!-- English original
- If the incident on that date was large enough that it needs to be addressed, look at the SLI values during the periods of interest. Calculate what SLO would have resulted in a notification on those dates. Apply that SLO to your historic SLIs, and see what other events this adjustment would have captured. It’s pointless to improve the recall of your system if you lower the precision such that the team must constantly respond to unimportant events.<sup><a id="ref-ch02fn7-marker"></a>[7](#ref-ch02fn7)</sup>
- Likewise, for false-positive days, consider relaxing the SLO.
-->

- 如果该日期的事件足够大以至于需要解决，请查看感兴趣期间的 SLI 值。计算哪些 SLO 会导致这些日期的通知。将该 SLO 应用于你的历史 SLI，并查看此调整会捕获哪些其他事件。如果你降低精度以使团队必须不断响应不重要的事件，那么提高系统召回率是没有意义的。<sup><a id="ref-ch02fn7-marker"></a>[7](#ref-ch02fn7)</sup>
- 同样，对于假阳性的日子，请考虑放松 SLO。

<!-- English original
If changing the SLO in either direction results in too many false positives or false negatives, then you also need to improve the SLI implementation.
-->

如果在任一方向上改变 SLO 会导致太多的误报或误报，那么你还需要改进 SLI 实现。

<!-- English original
**Change your SLI implementation**
-->

**更改你的 SLI 实现**

<!-- English original
There <a id="ref-idm140087958706288"></a>are two ways to change your SLI implementation: either move the measurement closer to the user to improve the quality of the metric, or improve coverage so you capture a higher percentage of user interactions. For example:
-->

<a id="ref-idm140087958706288"></a> 有两种方法可以改变你的 SLI 实现：要么将度量移到更接近用户的位置以提高度量的质量，要么提高覆盖率，以便你捕获更高的用户交互百分比。例如：

<!-- English original
- Instead of measuring success/latency at the server, measure it at the load balancer or on the client.
- Instead of measuring availability with a simple HTTP GET request, use a health-checking handler that exercises more functionality of the system, or a test that executes all of the client-side JavaScript.<a id="ref-idm140087958703408"></a>
-->

- 不是在服务器上测量成功/延迟，而是在负载均衡器或客户端上测量它。
- 与使用简单的 HTTP GET 请求来衡量可用性，不如使用运行系统更多功能的健康检查处理程序，或执行所有客户端 JavaScript 的测试。<a id="ref-idm140087958703408"></a>

<!-- English original
**Institute an aspirational SLO**
-->

**建立一个有抱负的 SLO**

<!-- English original
Sometimes you determine that you need a tighter SLO to make your users happy, but improving your product to meet that SLO will take some time.<a id="ref-idm140087958701136"></a> If you implement the tighter SLO, you’ll be permanently out of SLO and subject to your error budget policy. In this situation, you can make the refined SLO an <em>aspirational SLO</em>—measured and tracked alongside your current SLO, but explicitly called out in your error budget policy as not requiring action. This way you can track your progress toward meeting the aspirational SLO, but you won’t be in a perpetual state of emergency.
-->

有时你确定你需要更严格的 SLO 来让你的用户满意，但改进你的产品以满足该 SLO 需要一些时间。<a id="ref-idm140087958701136"></a> 如果你实施更严格的 SLO，你将永久退出 SLO 并遵守你的错误预算策略。在这种情况下，你可以使精炼 SLO 成为 <em>Aspirational SLO</em>——与你当前的 SLO 一起测量和跟踪，但在你的错误预算策略中明确指出，不需要采取行动。通过这种方式，你可以跟踪你在实现有抱负的 SLO 方面的进展，但你不会处于永久的紧急状态。

<!-- English original
**Iterate**
-->

**重复**

<!-- English original
There are many different ways to iterate, and your review sessions will identify many potential improvements. <a id="ref-idm140087958697920"></a>Pick the option that’s most likely to give the highest return on investment. Especially during the first few iterations, err on the side of quicker and cheaper; doing so reduces the uncertainty in your metrics and helps you determine if you need more expensive metrics. Iterate as many times as you need to.
-->

有许多不同的方法可以迭代，你的审查会话将识别出许多潜在的改进。<a id="ref-idm140087958697920"></a>选择最有可能带来最高投资回报的选项。尤其是在最初的几次迭代中，在更快、更便宜的一边犯错；这样做可以减少指标的不确定性，并帮助你确定是否需要更昂贵的指标。根据需要进行多次迭代。

<!-- English original
<a id="ref-decision_making_using_slos_and_error_budg"></a>
-->

<a id="ref-decision_making_using_slos_and_error_budg"></a>

<!-- English original
<a id="sec-21"></a>
-->

<a id="sec-21"></a>

<!-- English original
## Decision Making Using SLOs and Error Budgets
-->

## 利用 SLO 和错误预算做决策

<!-- English original
Once you<a id="ref-idm140087958693680"></a> have SLOs, you can start using them for decision making.<a id="ref-ix_SLOdec"></a>
-->

一旦你<a id="ref-idm140087958693680"></a>获得 SLO，你就可以开始使用它们进行决策。<a id="ref-ix_SLOdec"></a>

<!-- English original
The obvious decisions start from what to do when you’re not meeting your SLO—that is, when you’ve exhausted your error budget.<a id="ref-ix_errbudec"></a> As already discussed, the appropriate course of action when you exhaust your error budget should be covered by the error budget policy. Common policies include stopping feature launches until the service is once again within SLO or devoting some or all engineering time to working on reliability-related bugs.
-->

显而易见的决定始于当你没有满足 SLO 时该怎么做——也就是说，当你耗尽错误预算时。<a id="ref-ix_errbudec"></a> 如前所述，当你用尽错误预算时，应在错误预算策略中涵盖适当的行动方案。常见的策略包括停止功能启动，直到服务再次在 SLO 中或将部分或全部工程时间用于处理与可靠性相关的错误。

<!-- English original
In extreme circumstances, a team can declare an emergency with high-level approval to deprioritize all external demands (requests from other teams, for example) until the service meets exit criteria—typically that the service is within SLO and that you’ve taken steps to decrease the chances of a subsequent SLO miss. These steps may include improving monitoring, improving testing, removing dangerous dependencies, or rearchitecting the system to remove known failure types.
-->

在极端情况下，团队可以在高级别批准的情况下宣布紧急情况，以取消所有外部需求的优先级（例如，来自其他团队的请求），直到服务符合退出标准 - 通常情况下服务处于 SLO 中，并且你已采取措施减少后续的机会斯洛小姐。这些步骤可能包括改进监控、改进测试、消除危险的依赖性，或重新构建系统以删除已知的故障类型。

<!-- English original
You can determine the scale of the incident according to the proportion of the error budget it consumed, and use this data to identify the most critical incidents that merit closer investigation.
-->

你可以根据其消耗的错误预算比例确定事件的规模，并使用此数据来确定需要更仔细调查的最关键事件。

<!-- English original
For example, imagine a release of a new API version causes 100% `NullPointerException`s until the system can be reverted four hours later.<sup><a id="ref-ch02fn8-marker"></a>[8](#ref-ch02fn8)</sup> Inspecting the raw server logs indicates that the issue caused 14,066 errors. Using the numbers from our 97% SLO earlier, and our budget of 109,897 errors, this single event used 13% of our error budget.
-->

例如，想象一个新的 API 版本的发布会导致 100% `NullPointerException`s，直到四个小时后系统可以恢复。<sup><a id="ref-ch02fn8-marker"></a>[8](#ref-ch02fn8)</sup> 检查原始服务器日志表明该问题导致了 14,066 个错误。使用我们之前 97% SLO 的数字以及我们 109,897 个错误预算，这个单一事件使用了我们错误预算的 13%。

<!-- English original
Or perhaps the server on which our singly homed state database is stored fails, and restoring from backups takes 20 hours. We estimate (based upon historical traffic over that period) that this outage caused us 72,000 errors, or 65% of our error budget.
-->

或者，存储我们的单宿主状态数据库的服务器失败，从备份中恢复需要 20 小时。我们估计（基于该时期的历史流量）这次中断导致我们 72,000 错误，即我们错误预算的 65%。

<!-- English original
Imagine that our example company had only one server failure in five years, but typically experiences two or three bad releases that require rollbacks per year. We can estimate that, on average, bad pushes cost twice as much error budget as database failures. The numbers prove that addressing the release problem provides much more benefit than investing resources in investigating the server failure.
-->

想象一下，我们的示例公司在五年内只有一台服务器故障，但通常会遇到每年需要回滚的两到三个错误版本。我们可以估计，平均而言，糟糕的推送花费的错误预算是数据库故障的两倍。这些数字证明了解决发布问题比投资资源来调查服务器故障提供了更多的好处。

<!-- English original
If the service is running flawlessly and needs little oversight, then it may be time to move the service to a less hands-on tier of support. You might continue to provide incident response management and high-level oversight, but you no longer need to be as closely involved with the product on a day-to-day basis. Therefore, you can focus your efforts on other systems that need more SRE support.
-->

如果服务运行完美且几乎不需要监督，那么可能是时候将服务转移到较少的动手支持层了。你可能会继续提供事件响应管理和高级别监督，但你不再需要在日常基础上与产品密切相关。因此，你可以将精力集中在需要更多 SRE 支持的其他系统上。

<!-- English original
[Table 2-5](#ref-slo_decision_matrix) provides suggested courses of action based on three key dimensions:
-->

[表 2-5](#ref-slo_decision_matrix) 提供了基于三个关键维度的建议行动方案：

<!-- English original
- Performance against SLO
- The amount of toil required to operate the service
- The level of customer satisfaction with the service
-->

- 对 SLO 的表现
- 运营服务所需的琐碎事务数量
- 客户对服务的满意度

<!-- English original
<table class="border" id="ref-slo_decision_matrix">
<caption>Table 2-5. SLO decision matrix</caption>
<thead>
<tr>
<th><strong>SLOs</strong></th>
<th><strong>Toil</strong></th>
<th><strong>Customer satisfaction</strong></th>
<th><strong>Action</strong></th>
</tr>
</thead>
<tbody>
<tr>
<td>Met</td>
<td>Low</td>
<td>High</td>
<td>Choose to (a) relax release and deployment processes and increase velocity, or (b) step back from the engagement and focus engineering time on services that need more reliability.</td>
</tr>
<tr>
<td>Met</td>
<td>Low</td>
<td>Low</td>
<td>Tighten SLO.</td>
</tr>
<tr>
<td>Met</td>
<td>High</td>
<td>High</td>
<td>If alerting is generating false positives, reduce sensitivity. Otherwise, temporarily loosen the SLOs (or offload toil) and fix product and/or improve automated fault mitigation.</td>
</tr>
<tr>
<td>Met</td>
<td>High</td>
<td>Low</td>
<td>Tighten SLO.</td>
</tr>
<tr>
<td>Missed</td>
<td>Low</td>
<td>High</td>
<td>Loosen SLO.</td>
</tr>
<tr>
<td>Missed</td>
<td>Low</td>
<td>Low</td>
<td>Increase alerting sensitivity.</td>
</tr>
<tr>
<td>Missed</td>
<td>High</td>
<td>High</td>
<td>Loosen SLO.</td>
</tr>
<tr>
<td>Missed</td>
<td>High</td>
<td>Low</td>
<td>Offload toil and fix product and/or improve automated fault mitigation.</td>
</tr>
</tbody>
</table>
-->

<table class="border" id="ref-slo_decision_matrix">
<caption>表 2-5　SLO 决策矩阵</caption>
<thead>
<tr>
<th><strong>斯洛</strong></th>
<th><strong>琐碎事务</strong></th>
<th><strong>顾客满意度</strong></th>
<th><strong>行动</strong></th>
</tr>
</thead>
<tbody>
<tr>
<td>遇见</td>
<td>低</td>
<td>高</td>
<td>选择（a） 放宽释放和部署流程并提高速度，或（b） 退出参与和专注于需要更可靠的服务的工程时间。</td>
</tr>
<tr>
<td>遇见</td>
<td>低</td>
<td>低</td>
<td>收紧 SLO。</td>
</tr>
<tr>
<td>遇见</td>
<td>高</td>
<td>高</td>
<td>如果经常出现误报，就降低告警的灵敏度。否则，可以暂时放宽 SLO（或分担琐碎事务），同时修复产品缺陷、改进自动止血机制，或两者并举。</td>
</tr>
<tr>
<td>遇见</td>
<td>高</td>
<td>低</td>
<td>收紧 SLO。</td>
</tr>
<tr>
<td>错过了</td>
<td>低</td>
<td>高</td>
<td>松开 SLO。</td>
</tr>
<tr>
<td>错过了</td>
<td>低</td>
<td>低</td>
<td>提高告警灵敏度。</td>
</tr>
<tr>
<td>错过了</td>
<td>高</td>
<td>高</td>
<td>松开 SLO。</td>
</tr>
<tr>
<td>错过了</td>
<td>高</td>
<td>低</td>
<td>分担琐碎事务，同时修复产品缺陷、改进自动止血机制，或两者并举。</td>
</tr>
</tbody>
</table>

<!-- English original
<a id="ref-advanced_topics"></a>
-->

<a id="ref-advanced_topics"></a>

<!-- English original
<a id="sec-22"></a>
-->

<a id="sec-22"></a>

<!-- English original
## Advanced Topics
-->

## 进阶主题

<!-- English original
Once you have a healthy and mature SLO and error budget <a id="ref-idm140087958649904"></a>culture,<a id="ref-idm140087958650736"></a> you can continue to improve and refine how you measure and discuss the reliability of your services.
-->

一旦你拥有健康和成熟的 SLO 和错误预算 <a id="ref-idm140087958649904"></a> 文化，<a id="ref-idm140087958650736"></a>，你可以继续改进和完善你衡量和讨论服务可靠性的方式。

<!-- English original
<a id="ref-modeling_user_journeys"></a>
-->

<a id="ref-modeling_user_journeys"></a>

<!-- English original
<a id="sec-23"></a>
-->

<a id="sec-23"></a>

<!-- English original
### Modeling User Journeys
-->

### 用户路径建模

<!-- English original
While all of the techniques discussed in this chapter will be beneficial to your organization, ultimately SLOs should center on improving the customer experience. Therefore, you should write SLOs in terms of user-centric actions.<a id="ref-idm140087958645392"></a>
-->

虽然本章中讨论的所有技术对你的组织都有益，但最终 SLO 应侧重于改善客户体验。因此，你应该根据以用户为中心的操作编写 SLO。<a id="ref-idm140087958645392"></a>

<!-- English original
You can use <em>critical user journeys</em> to help <a id="ref-idm140087958642720"></a>capture the experience of your customers. A critical user journey is a sequence of tasks that is a core part of a given user’s experience and an essential aspect of the service. For example, for an online shopping experience, critical user journeys might include:
-->

你可以使用 <em>Critical User Journeys</em> 来帮助 <a id="ref-idm140087958642720"></a> 捕捉客户的体验。关键用户路径是一系列任务，它是给定用户体验的核心部分，也是服务的一个重要方面。例如，对于在线购物体验，关键用户路径可能包括：

<!-- English original
- Searching for a product
- Adding a product to a shopping cart
- Completing a purchase
-->

- 寻找产品
- 将产品添加到购物车
- 完成购买

<!-- English original
These tasks will almost certainly not map well to your existing SLIs; each task requires multiple complex steps that can fail at any point, and inferring the success (or failure) of these actions from logs can be extremely difficult. (For example, how do you determine if the user failed at the third step, or if they simply got distracted by cat videos in another tab?) However, we need to identify what matters to the user before we can start making sure that aspect of the service is reliable.
-->

这些任务几乎肯定不会很好地映射到你现有的 SLI；每个任务都需要多个复杂的步骤，这些步骤在任何时候都可能失败，从日志中推断这些操作的成功（或失败）可能非常困难。（例如，你如何确定用户在第三步是否失败，或者他们是否只是被另一个选项卡中的 Cat 视频分心？）但是，我们需要在开始确保服务的该方面可靠之前确定对用户来说重要的事情。

<!-- English original
Once you identify user-centric events, you can solve the problem of measuring them. You might measure them by joining distinct log events together, using advanced JavaScript probing, using client-side instrumentation, or using some other process. Once you can measure an event, it becomes just another SLI, which you can track alongside your existing SLIs and SLOs. Critical user journeys can improve your recall without affecting your precision.
-->

一旦确定了以用户为中心的事件，就可以解决测量它们的问题。你可以通过将不同的日志事件连接在一起、使用高级 JavaScript 探测、使用客户端检测或使用其他进程来衡量它们。一旦你可以测量一个事件，它就变成了另一个 SLI，你可以和你现有的 SLI 和 SLO 一起跟踪它。关键用户路径可以在不影响你的精度的情况下提高你的召回率。

<!-- English original
<a id="ref-grading_interaction_importance"></a>
-->

<a id="ref-grading_interaction_importance"></a>

<!-- English original
<a id="sec-24"></a>
-->

<a id="sec-24"></a>

<!-- English original
### Grading Interaction Importance
-->

### 按重要性划分交互等级

<!-- English original
Not all requests are considered equal. The HTTP request from a mobile <a id="ref-idm140087958634176"></a>app that checks for account notifications (where notifications are generated by a daily pipeline) is important to your user, but is not as important as a billing-related request by your advertiser.<a id="ref-idm140087958635072"></a>
-->

并非所有请求都被认为是平等的。来自移动 <a id="ref-idm140087958634176"></a> 应用程序的 HTTP 请求，用于检查帐户通知（通知由日常流水线生成）对你的用户很重要，但不如你的广告商与计费相关的请求那么重要。<a id="ref-idm140087958635072"></a>

<!-- English original
We need a way to distinguish certain classes of requests from others.<a id="ref-idm140087958631520"></a> You can use <em>bucketing</em> to accomplish this—that is, adding more labels to your SLIs, and then applying different SLOs to those different labels. [Table 2-6](#ref-bucketing_by_tier) shows an example.
-->

我们需要一种方法来区分某些类别的请求和其他请求。<a id="ref-idm140087958631520"></a> 你可以使用 <em>bucketing</em> 来完成此操作——即向 SLI 添加更多标签，然后将不同的 SLO 应用于这些不同的标签。[表 2-6](#ref-bucketing_by_tier) 显示了一个示例。

<!-- English original
<table class="border" id="ref-bucketing_by_tier">
<caption>Table 2-6. Bucketing by tier</caption>
<thead>
<tr>
<th><strong>Customer tier</strong></th>
<th><strong>Availability SLO</strong></th>
</tr>
</thead>
<tbody>
<tr>
<td>Premium</td>
<td>99.99%</td>
</tr>
<tr>
<td>Free</td>
<td>99.9%</td>
</tr>
</tbody>
</table>
-->

<table class="border" id="ref-bucketing_by_tier">
<caption>表 2-6　按层次分桶</caption>
<thead>
<tr>
<th><strong>客户层</strong></th>
<th><strong>可用性 SLO</strong></th>
</tr>
</thead>
<tbody>
<tr>
<td>额外费用</td>
<td>99.99%</td>
</tr>
<tr>
<td>自由</td>
<td>99.9%</td>
</tr>
</tbody>
</table>

<!-- English original
You can split requests by expected responsiveness, as shown in [Table 2-7](#ref-bucketing_by_expected_responsiveness).
-->

你可以通过预期的响应性来拆分请求，如 [表 2-7](#ref-bucketing_by_expected_responsiveness) 所示。

<!-- English original
<table class="border" id="ref-bucketing_by_expected_responsiveness">
<caption>Table 2-7. Bucketing by expected responsiveness</caption>
<thead>
<tr>
<th><strong>Responsiveness</strong></th>
<th><strong>Latency SLO</strong></th>
</tr>
</thead>
<tbody>
<tr>
<td>Interactive (i.e., requests that block page load)</td>
<td>90% of requests complete in 100 ms</td>
</tr>
<tr>
<td>CSV download</td>
<td>90% of downloads start within 5 s</td>
</tr>
</tbody>
</table>
-->

<table class="border" id="ref-bucketing_by_expected_responsiveness">
<caption>表 2-7　按预期响应能力分桶</caption>
<thead>
<tr>
<th><strong>响应性</strong></th>
<th><strong>延迟 SLO</strong></th>
</tr>
</thead>
<tbody>
<tr>
<td>交互式请求（即阻塞页面加载的请求）</td>
<td>90% 的请求在 100 毫秒内完成</td>
</tr>
<tr>
<td>CSV 下载</td>
<td>90% 的下载量在 5 秒内开始</td>
</tr>
</tbody>
</table>

<!-- English original
If you have the data available to apply your SLO to each customer independently, you can track the number of customers who are in SLO at any given time. Note that this number can be highly variable—customers who send a very low number of requests will have either 100% availability (because they were lucky enough to experience no failures) or very low availability (because the one failure they experienced was a significant percentage of their requests). Individual customers can fail to meet their SLO for uninteresting reasons, but in aggregate, tracking problems that affect a wide number of customers’ SLO compliance can be a useful signal.
-->

如果你有可用的数据可用于将你的 SLO 独立地应用到每个客户，你可以在任何给定时间跟踪处于 SLO 中的客户数量。请注意，这个数字可能是高度可变的——发送非常少的请求的客户将有 100% 的可用性（因为他们很幸运地没有遇到任何故障）或非常低的可用性（因为他们遇到的一次失败是他们请求的很大一部分）。个人客户可能因无趣的原因未能满足他们的 SLO，但总的来说，跟踪影响大量客户 SLO 合规性的问题可能是一个有用的信号。

<!-- English original
<a id="ref-modeling_dependencies"></a>
-->

<a id="ref-modeling_dependencies"></a>

<!-- English original
<a id="sec-25"></a>
-->

<a id="sec-25"></a>

<!-- English original
### Modeling Dependencies
-->

### 依赖关系建模

<!-- English original
Large systems have many components. A single system may have a presentation layer, an application <a id="ref-idm140087958599840"></a>layer, a <a id="ref-idm140087958610944"></a>business logic layer, and a data persistence layer. Each of these layers may consist of many services or microservices.
-->

大型系统有许多组件。单个系统可以具有表示层、应用程序<a id="ref-idm140087958599840"></a>层、<a id="ref-idm140087958610944"></a>业务逻辑层和数据持久层。这些层中的每一层都可以由许多服务或微服务组成。

<!-- English original
While your prime concern is implementing a user-centric SLO that covers the entire stack, SLOs can also be a useful way to coordinate and implement reliability requirements between different components in the stack.
-->

虽然你最关心的是实现覆盖整个堆栈的以用户为中心的 SLO，但 SLO 也可以成为协调和实现堆栈中不同组件之间的可靠性要求的有用方法。

<!-- English original
For example, if a single component is a critical dependency<sup><a id="ref-ch02fn9-marker"></a>[9](#ref-ch02fn9)</sup> for a particularly high-value interaction, its reliability guarantee should be at least as high as the reliability guarantee of the dependent action. The team that runs that particular component needs to own and manage its service’s SLO in the same way as the overarching product SLO.
-->

例如，如果单个组件是一个特殊的高价值交互的关键依赖<sup><a id="ref-ch02fn9-marker"></a>[9](#ref-ch02fn9)</sup>，则其可靠性保证至少与依赖动作的可靠性保证一样高。运行该特定组件的团队需要以与总体产品 SLO 相同的方式拥有和管理其服务 SLO。

<!-- English original
If a particular component has inherent reliability limitations, the SLO can communicate that limitation. If the user journey that depends upon it needs a higher level of availability than that component can reasonably provide, you need to engineer around that condition. You can either use a different component or add sufficient defenses (caching, offline store-and-forward processing, graceful degradation, etc.) to handle failures in that component.
-->

如果特定组件具有固有的可靠性限制，SLO 可以传达该限制。如果依赖于它的用户路径需要比该组件合理提供的更高级别的可用性，你需要围绕该条件进行设计。你可以使用不同的组件或添加足够的防御（缓存、离线存储和转发、优雅降级等）来处理该组件中的故障。

<!-- English original
It can be tempting to try to math your way out of these problems. If you have a service that offers 99.9% availability in a single zone, and you need 99.95% availability, simply deploying the service in two zones should solve that requirement. The probability that both services will experience an outage at the same time is so low that two zones should provide 99.9999% availability. However, this reasoning assumes that both services are wholly independent, which is almost never the case. The two instances of your app will have common dependencies, common failure domains, shared fate, and global control planes—all of which can cause an outage in both systems, no matter how carefully it is designed and managed. Unless each of these dependencies and failure patterns is carefully enumerated and accounted for, any such calculations will be deceptive.
-->

尝试通过计算摆脱这些问题的方式可能会很诱人。如果你的服务在单个区域中提供 99.9% 的可用性，并且你需要 99.95% 的可用性，那么只需在两个区域中部署该服务就可以解决该要求。两种服务同时出现中断的概率如此之低，以至于两个区域应提供 99.9999% 的可用性。然而，这种推理假设两种服务都是完全独立的，几乎从来没有。你的应用的两个实例将具有共同的依赖关系、共同的故障域、共享的命运和全局控制平面——无论设计和管理多么谨慎，这两个系统都可能导致这两个系统中断。除非仔细列举和计算这些依赖和失败模式中的每一个，否则任何此类计算都是欺骗性的。

<!-- English original
There are two schools of thought<a id="ref-idm140087958605392"></a> regarding how an error budget policy should address a missed SLO when the failure is caused by a dependency that’s handled by another team:
-->

当失败是由另一个团队处理的依赖引起的，有两种思想流派<a id="ref-idm140087958605392"></a>关于错误预算策略应该如何解决错过的 SLO：

<!-- English original
- Your team should not halt releases or devote more time to reliability, as your system didn’t cause the issue.
- You should enact a change freeze in order to minimize the chances of future outages, regardless of the cause of that outage.
-->

- 你的团队不应停止发布或将更多时间用于可靠性，因为你的系统不会导致问题。
- 无论此次服务中断的原因是什么，都应冻结变更，尽量降低再次发生中断的风险。

<!-- English original
The second approach will make your users happier. You have some flexibility in how you apply this principle. Depending on the nature of the outage and dependency, freezing changes may not be practical. Decide what is most appropriate for your service and its dependencies, and record that decision for posterity in your documented error budget. For an example of how this might work in practice, see the example error budget policy in [Appendix B](appendix-b-example-error-budget-policy.md#ref-example_error_budget_policy).
-->

第二种做法会让用户更满意。具体执行时可以灵活一些。视服务中断的性质和依赖关系而定，冻结变更未必可行。请根据你的服务及其依赖项选择最合适的做法，并把决定写入错误预算文档，供日后查阅。实际做法可参考[附录 B](appendix-b-example-error-budget-policy.md#ref-example_error_budget_policy) 中的错误预算策略示例。

<!-- English original
<a id="ref-experimenting_with_relaxing_your_slos"></a>
-->

<a id="ref-experimenting_with_relaxing_your_slos"></a>

<!-- English original
<a id="sec-26"></a>
-->

<a id="sec-26"></a>

<!-- English original
### Experimenting with Relaxing Your SLOs
-->

### 尝试放宽 SLO

<!-- English original
You may want to experiment with the reliability of your application and measure which changes<a id="ref-idm140087958591440"></a> in reliability (e.g., adding latency into page load times) have a measurably adverse impact on user behavior (e.g., percentage of users completing a purchase). <a id="ref-idm140087958594288"></a>We recommend performing this sort of analysis only if you are confident that you have error budget to burn. There are many subtle interactions between latency, availability, customers, business domains, and competition (or lack thereof). To make a choice to deliberately lower the perceived customer experience is a Rubicon to be crossed extremely thoughtfully, if at all.
-->

你可以通过实验了解应用可靠性的哪些变化<a id="ref-idm140087958591440"></a>会对用户行为产生可测量的负面影响。例如，增加页面加载延迟，观察完成购买的用户比例是否下降。<a id="ref-idm140087958594288"></a>我们建议只有在确信错误预算充足时才开展这类分析。延迟、可用性、客户、业务领域和市场竞争状况之间存在许多微妙的相互作用。主动降低客户感知到的服务质量，可能带来难以挽回的后果。即使确有必要，也要慎之又慎。

<!-- English original
While this exercise might seem scary (nobody wants to lose sales!), the knowledge you can gain by performing such experiments will allow you to improve your service in ways that could lead to even better performance (and higher sales!) in the future. This process may allow you to mathematically identify a relationship between a key business metric (e.g., sales) and a measurable technical metric (e.g., latency). If it does, you have gained a very valuable piece of data you can use to make important engineering decisions for your service going forward.
-->

虽然这个练习可能看起来很可怕（没有人想失去销售额！），但通过进行此类实验可以获得的知识将使你能够以可能在未来提高性能（和更高的销售额！）的方式改进你的服务。此过程可以允许你在数学上识别关键业务指标（例如，销售）和可测量的技术指标（例如，延迟）之间的关系。如果是这样，你已经获得了非常有价值的数据，可用于为你的服务做出重要的工程决策。

<!-- English original
This exercise should not be a one-time activity. As your service evolves, so will your customers’ expectations. Make sure you regularly review the ongoing validity of the relationship.
-->

这个练习不应该是一次性的活动。随着你的服务不断发展，你的客户的期望也会随之发展。确保你定期查看关系的持续有效性。

<!-- English original
This sort of analysis is also risky because you can misinterpret the data you get. For example, if you artificially slow your pages down by 50 ms and notice that no corresponding loss in conversions occurs, you might conclude that your latency SLO is too strict. However, your users might be unhappy, but simply lacking an alternative to your service at the moment. As soon as a competitor comes along, your users will leave. Be sure you are measuring the correct indicators, and take appropriate precautions.
-->

这类分析还有一个风险，就是容易误读数据。例如，你刻意让页面加载慢 50 毫秒，发现转化率没有随之下降，于是认定延迟 SLO 过于严格。但也许用户已经很不满意，只是一时没有别的选择。一旦出现竞争对手，他们就会离开。因此务必要选对指标，并采取适当的预防措施。

<!-- English original
<a id="ref-conclusion-id00003"></a>
-->

<a id="ref-conclusion-id00003"></a>

<!-- English original
<a id="sec-27"></a>
-->

<a id="sec-27"></a>

<!-- English original
## Conclusion
-->

## 结语

<!-- English original
Every topic covered in this book can be tied back to SLOs. Now that you’ve read this chapter, we hope you’ll agree that even partly formalized SLOs (which clearly state your promises to users) offer a framework to discuss system behavior with greater clarity, and can help with pinpointing actionable remedies when services fail to meet expectations.
-->

本书中涵盖的每个主题都可以与 SLO 联系起来。既然你已经阅读了本章，我们希望你同意即使部分正式的 SLO（清楚地表明你对用户的承诺）提供了一个框架来更清晰地讨论系统行为，并且可以帮助在服务未能达到预期时确定可行的补救措施。

<!-- English original
To summarize:
-->

总结：

<!-- English original
- SLOs are the tool by which you measure your service’s reliability.
- Error budgets are a tool for balancing reliability with other engineering work, and a great way to decide which projects will have the most impact.
- You should start using SLOs and error budgets today.
-->

- SLO 是衡量服务可靠性的工具。
- 错误预算是平衡可靠性与其他工程工作的工具，也是决定哪些项目的影响最大的好方法。
- 你应该立即开始使用 SLO 和错误预算。

<!-- English original
For an example SLO document<a id="ref-idm140087958581136"></a> and an example error budget policy, see Appendixes [A](appendix-a-example-slo-document.md#ref-example_slo_document) and [B](appendix-b-example-error-budget-policy.md#ref-example_error_budget_policy).
-->

有关 SLO 文档 <a id="ref-idm140087958581136"></a> 和示例错误预算策略的示例，请参见附录 [A](appendix-a-example-slo-document.md#ref-example_slo_document) 和 [B](appendix-b-example-error-budget-policy.md#ref-example_error_budget_policy)。

<!-- English original
## Notes
-->

## 注释

<!-- English original
<a id="ref-ch02fn1"></a><sup>[1](#ref-ch02fn1-marker)</sup> A note on terminology: throughout this chapter, we use the word <em>reliability</em> to talk about how a service is performing with regard to all of its SLIs. This could be indicative of many things, such as availability or latency.
-->

<a id="ref-ch02fn1"></a><sup>[1](#ref-ch02fn1-marker)</sup> 关于术语的注释：在本章中，我们使用 <em>reliability</em> 一词来讨论服务在其所有 SLI 方面的表现。这可能表明许多事情，例如可用性或延迟。

<!-- English original
<a id="ref-ch02fn2"></a><sup>[2](#ref-ch02fn2-marker)</sup> This is distinct from a <em>service level agreement</em> (SLA), which is a business contract that comes into effect when your users are so unhappy you have to compensate them in some fashion.
-->

<a id="ref-ch02fn2"></a><sup>[2](#ref-ch02fn2-marker)</sup> 这与 <em>服务等级协议</em> (SLA) 不同，这是一份业务合同，当你的用户如此不满意时，你必须以某种方式补偿他们。

<!-- English original
<a id="ref-ch02fn3"></a><sup>[3](#ref-ch02fn3-marker)</sup> For more details about factoring dependencies into your service’s reliability, see Ben Treynor, Mike Dahlin, Vivek Rau, and Betsy Beyer, “The Calculus of Service Availability,” <em>ACM Queue</em> 15, no. 2 (2017), [<em>https://queue.acm.org/detail.cfm?id=3096459</em>](https://queue.acm.org/detail.cfm?id=3096459).
-->

<a id="ref-ch02fn3"></a><sup>[3](#ref-ch02fn3-marker)</sup> 有关将依赖关系纳入服务可靠性的更多详细信息，请参阅 Ben Treynor、Mike Dahlin、Vivek Rau 和 Betsy Beyer，“服务可用性的计算”，<em>ACM Queue</em> 15，第 1 期。2 (2017), [<em>https://queue.acm.org/detail.cfm?id=3096459</em>](https://queue.acm.org/detail.cfm?id=3096459)。

<!-- English original
<a id="ref-ch02fn4"></a><sup>[4](#ref-ch02fn4-marker)</sup> If you measure your SLO over a calendar period, such as a quarter-year, then you may not know how big your budget will be at the end of the quarter if it’s based upon unpredictable metrics such as traffic. See [“Choosing an Appropriate Time Window”](#ref-choosing_an_appropriate_time_window) for more discussion about reporting periods.
-->

<a id="ref-ch02fn4"></a><sup>[4](#ref-ch02fn4-marker)</sup> 如果你在一个日历期间（例如四分之一年）衡量你的 SLO，那么你可能不知道如果基于流量等不可预测的指标，你的预算在本季度末会有多大。有关报告期间的更多讨论，请参阅 [“选择适当的时间窗口”](#ref-choosing_an_appropriate_time_window)。

<!-- English original
<a id="ref-ch02fn5"></a><sup>[5](#ref-ch02fn5-marker)</sup> 50 ms because users are unlikely to perceive a 50 ms change in latency, but the appropriate window obviously depends on the service and the users. A reporting service will be different from a real-time game.
-->

<a id="ref-ch02fn5"></a><sup>[5](#ref-ch02fn5-marker)</sup> 50 毫秒，因为用户不太可能察觉到 50 毫秒的延迟变化，但适当的窗口显然取决于服务和用户。报告服务将不同于实时游戏。

<!-- English original
<a id="ref-ch02fn6"></a><sup>[6](#ref-ch02fn6-marker)</sup> Disclaimer: there may be more difficult tasks in your future.
-->

<a id="ref-ch02fn6"></a><sup>[6](#ref-ch02fn6-marker)</sup> 免责声明：你的未来可能会有更困难的任务。

<!-- English original
<a id="ref-ch02fn7"></a><sup>[7](#ref-ch02fn7-marker)</sup> <em>Recall</em> is the proportion of significantly user-impacting events that the SLI captures. <em>Precision</em> is the proportion of events captured by the SLI that were significantly user-impacting.
-->

<a id="ref-ch02fn7"></a><sup>[7](#ref-ch02fn7-marker)</sup> <em>Recall</em> 是 SLI 捕获的显着影响用户的事件的比例。<em>Precision</em> 是 SLI 捕获的事件的比例，这些事件对用户的影响显着。

<!-- English original
<a id="ref-ch02fn8"></a><sup>[8](#ref-ch02fn8-marker)</sup> It is worth reiterating here that an error budget is an approximation of user satisfaction. A four-hour outage every 30 days would probably result in fewer unhappy users than four separate one-hour outages every 30 days, which in turn would cause fewer unhappy users than a constant error rate of 0.5%, but our error budget treats them the same. These thresholds will vary between services.
-->

<a id="ref-ch02fn8"></a><sup>[8](#ref-ch02fn8-marker)</sup> 值得重申的是，错误预算是用户满意度的近似值。每 30 天 4 小时的中断可能会导致不愉快的用户比每 30 天 4 次单独的 1 小时中断更少，这反过来会导致比 0.5% 的恒定错误率更少的用户不满意，但我们的错误预算对待它们。这些阈值将因服务而异。

<!-- English original
<a id="ref-ch02fn9"></a><sup>[9](#ref-ch02fn9-marker)</sup> A dependency is critical if its unavailability means that your service is also unavailable.
-->

<a id="ref-ch02fn9"></a><sup>[9](#ref-ch02fn9-marker)</sup> 如果依赖项不可用意味着你的服务也不可用，则依赖关系至关重要。
