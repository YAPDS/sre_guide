{
  "title": "前言",
  "heading": "前言",
  "weight": 7,
  "translationKey": "sre-2e/00-08-preface",
  "original": false,
  "math": false,
  "previous": "00-07-foreword",
  "following": "01-00-part-i-sre-in-context"
}

> **机器翻译**：本页为机器翻译初稿，部分内容已校订。 [参与人工审校](https://github.com/YAPDS/sre_guide/issues/7)

<!-- English original
# Preface
-->


<!-- English original
Ten years ago, the first edition of *Site Reliability Engineering* set out to explain what Site Reliability Engineering (SRE) is and how Site Reliability Engineers (SREs) do it at Google. In the subsequent years, the role has become widespread beyond Google, and the approach we described has become broadly accepted in the industry. Meanwhile, the technology underpinning running large-scale distributed computing systems has become much more standardized and commoditized: unless you have very specific needs, you’re unlikely to build your own [load balancer](https://sre.google/sre-book/load-balancing-frontend) or your own [distributed consensus system with Paxos](https://sre.google/sre-book/managing-critical-state)—you’re probably either buying it as a service from a cloud provider or running an instance of open source software.
-->

十年前，*《站点可靠性工程》* 第一版尝试回答两个问题：什么是站点可靠性工程（SRE），Google 的站点可靠性工程师（也简称 SRE）又是如何工作的？此后几年，这个岗位逐渐普及到 Google 以外的公司，书中介绍的方法也得到了业界的广泛认可。与此同时，支撑大规模分布式计算系统运行的技术日趋标准化、商品化。除非需求非常特殊，否则你大概不会自己构建[负载均衡器](https://sre.google/sre-book/load-balancing-frontend)，也不会自己用 Paxos 构建[分布式共识系统](https://sre.google/sre-book/managing-critical-state)。更常见的做法是向云服务商购买相应的服务，或者自己运行开源软件。

<!-- English original
Furthermore, as we write this, AI is in the process of radically accelerating change in our field, as well as many others. We have no crystal ball to forecast what the future of running production environments will be like in another 10 years—or even, quite possibly, 10 *months*.<sup><a id="ref-id995-marker"></a>[1](#ref-id995)</sup>
-->

此外，在我们撰写本书之际，AI 正在大幅加快本领域和许多其他领域的变革。我们没有预知未来的水晶球，无法断言十年后生产环境的运维会是什么样子，甚至可能连十个*月*后的情形都难以预测。<sup><a id="ref-id995-marker"></a>[1](#ref-id995)</sup>

<!-- English original
But what hasn’t changed? The fundamentals: SREs continue to be *engineers*, focusing on system *reliability*, for large-scale distributed computing *services*.
-->

那么，哪些方面依旧如故？最基本的职责没有变。SRE 依然是*工程师*，他们专注于大规模分布式计算*服务*的系统*可靠性*。

<!-- English original
All of those trends, combined with what we know has stayed the same, have caused us to shift the focus of this edition toward the things we didn’t address in much detail the first time around—things that support well-functioning teams: the sociotechnical aspects of SRE. As a result, you’ll see more on understanding the value of what we do and how to provide that value and represent it within an organization—which was important 10 years ago but is even more important now. Something we also learned since the first edition is just how widespread this work—managing the whole lifecycle of software—is, and by how many different names it is called. We wrote in [*The Site Reliability Workbook*](https://sre.google/books) about the relationship between [DevOps and SRE](https://sre.google/workbook/how-sre-relates), but platform engineering has emerged since, and staff engineers often have that combination of deep expertise and holistic responsibility that is the hallmark of SRE. Regardless of what the role is called, though, we hope the material in the book will be of relevance to those who care about production.
-->

综合这些趋势和不变的基本原则，我们把这一版的重点转向了第一版着墨不多却能帮助团队高效运作的内容，也就是 SRE 中人与技术相互作用的方方面面。因此，本书会花更多篇幅讨论如何理解我们工作的价值，如何创造这些价值，以及如何在组织内说明这些价值。十年前这就很重要，今天更是如此。第一版问世后，我们还发现，管理软件整个生命周期的工作极为普遍，而且有各种各样的名称。我们在[*《网站可靠性工作手册》*](https://sre.google/books)中谈过 [DevOps 与 SRE 的关系](https://sre.google/workbook/how-sre-relates)。此后，平台工程兴起，资深工程师（Staff Engineer）也常常兼具深厚的专业知识与全局责任感，这恰恰是 SRE 的标志。无论岗位叫什么，我们都希望本书能帮助每一位关心生产环境的人。

<!-- English original
In the first edition, we used the metaphor of the work before and after the birth of a system being akin to labor and parenting. We believe this analogy still holds, especially in our current situation (see [Chapter 19](19-SRE-at-the-Tipping-Point.md#ref-ch19)), where birthing a system has gotten easier but it’s not yet clear that parenting or housework has. So much of software engineering is the question of what you can successfully ignore, and the fact that there *is* a whole lifecycle cannot be ignored.
-->

在第一版中，我们用了一个系统诞生前后的工作的比喻来表示类似于劳动和养育。特别是目前（见[第 19 章](19-sre-at-the-tipping-point.md#ref-ch19)），生育制度已经变得容易，但父母或家务是否已经存在尚不清楚。软件工程的很多内容是您能够成功忽略什么的问题，而*谓*的整个生命周期是不能忽视的。

<!-- English original
However, another concept from the software engineering discourse has gained prominence in the decade since our first edition: <a id="ref-id996"></a>technical debt. This is the term we use to capture the uneasy scenario we arrive at unintentionally when we have built the software on top of itself too much, and everything becomes difficult. Abstractions are stretched to their breaking point; pushing to production feels like trying to hammer a cube through a round hole, where the hammer occasionally bounces off and hits you in the knee. Eventually, you just want to stop and break apart the blocks of what you’ve built.
-->

然而，自我们第一次发表以来的十年中，软件工程讨论的另一个概念得到了重视：<a id="ref-id996"></a> 技术债务。这是我们用来描述我们无意中所形成的不易的情景的术语当我们在软件上做了太多的，一切都变得困难。抽象到断点； 推动生产感觉像是试图用一个立方体敲打一个圆洞，锤子偶尔会弹出，击中你的膝盖。最终，你只想停下来，打破你所建的建筑的街区。

<!-- English original
We draw a comparison here to technical debt because, despite its ubiquity in software systems, it is often dismissed as only a source of developer sadness. But for those of us who care about production, technical debt is a leading indicator of something important: unreliability.
-->

我们在这里与技术债务作比较，因为尽管它在软件系统中无处不在，但经常被否定为只是开发者的悲伤的来源。但是对于我们这些关心生产的人来说，技术债务是重要事物的引领指标：不可靠性。

<!-- English original
In the financial world, debt is not inherently bad. It is a leverage tool. You borrow capital to accelerate growth and invest in the future, accepting that you will pay it back with interest. In software, we do the same. We borrow from our future stability to ship a feature today, trading perhaps a robust architecture or the comprehensive testing that would have required more time and effort for speed to market.
-->

在金融界，债务本质上并非坏。这是一种杠杆工具。你借资本来加速增长，对未来投资，接受你将以利息还本付息。在软件方面，我们也是这么做的。我们从未来稳定中借出今天的特色，也许交易一个强有力的架构或全面测试，而这种测试需要更多的时间和努力来加快市场。

<!-- English original
But software debt, like financial debt, always demands repayment, with interest.
-->

但是软件债务，如金融债务，总是要求还款，并有利息。

<!-- English original
In production, that interest is paid in complexity, friction, and fragile systems. Every shortcut shrinks our margin for error. If we ignore the debt, the interest compounds silently. Eventually, if left unchecked, we face reliability bankruptcy. This isn’t just a slowdown in feature delivery; it is the outage that destroys user trust, or the codebase that’s so brittle that no one wants to work on it, much less deploy it.
-->

在生产中，这种利益是用于复杂、摩擦和脆弱系统。每个快捷键都会缩小我们的错误范围。如果我们无视债务，利息就会悄悄增加。最终，如果不加控制，我们面临可靠性破产。不仅功能的提供速度放慢，用户信任的破坏者是服务中断，或密码库的功能也变得如此简陋，

<!-- English original
SRE is not a crusade for zero technical debt—a state that is both economically foolish and practically impossible for any system that is actually useful. Instead, SRE is the discipline of managing this risk portfolio. We are both engineers and production advisors, helping the organization decide when to borrow safely and when we must pay down the principal according to our agreed-upon risk ceilings, temporarily halting feature development to invest in repayment.
-->

SRE 并不是零技术债务的奋斗——对于任何实际有用的系统来说，这种状态在经济上都是愚蠢的，实际上是不可能的。相反，SRE 是管理这种风险组合的学科。我们是工程师和生产顾问，帮助本组织决定何时安全借款，何时必须按商定的风险上限支付本金，暂时停止开发，投资于偿还。

<!-- English original
This edition is about how we manage that balance. Many of the systems we run and the approaches we take have changed in the 10 years since the first edition, but this hasn’t: reliability is not a static state to be achieved and forgotten. It is an ongoing negotiation between complexity and business needs. The chapters that follow explore the tools, culture, and practices we use at Google to successfully navigate that complexity to provide reliable services.

> **How to Read This Book**
>
> Like the first edition, this book is a series of essays written by members and alumni of Google’s Site Reliability Engineering organization. This time, we have expanded our view with authors from our Google partner teams who work with Google Cloud customers, and even to case studies from Disney, Etsy, Microsoft, and Spotify. It’s much more like conference proceedings than it is like a standard book by a single author or a small number of authors. Each chapter is intended to be read as part of a coherent whole, but a good deal can be gained by focusing on whatever subject particularly interests you. Where other chapters or sections support or inform the text, we reference them so you can explore accordingly.
>
> While the [first edition of this book](https://sre.google/books) covered the foundational principles and practices of SRE, this edition delves into how these concepts and practices have developed and matured over the past decade. Additionally, we tackle some new topics: STPA and CAST ([Chapter 12](12-Safety-Engineering-for-SRE-with-STPA-and-CAST.md#ref-ch12)), and how AI is changing the SRE profession (Chapters [19](19-SRE-at-the-Tipping-Point.md#ref-ch19), [20](20-How-SRE-Supports-AI.md#ref-ch20), and [22](22-SRE-in-Diverse-Environments.md#ref-ch22)). We chose not to spend much time on topics that are evergreen and were well covered in the previous edition. As a result, you’ll see that the chapters don’t map one to one from the first edition to this one. It’s helpful to think of this work as a supplement to that book, rather than a wholesale replacement.
>
> You don’t need to read the book in any particular order, though we’d suggest at least starting with Chapters [1](01-Introduction-Modeling-What-We-Do-and-Why.md#ref-ch01), [2](02-The-Value-of-Reliability.md#ref-ch02), and [4](04-The-Cultural-Context-of-SRE.md#ref-ch04). Reading cover to cover is, of course, also useful and possible. The chapters are grouped thematically into six parts: [Part I, “SRE in Context”](01-00-Part-I-SRE-in-Context.md#ref-parti); [Part II, “Sociotechnical Foundations”](04-00-Part-II-Sociotechnical-Foundations.md#ref-partii); [Part III, “Situational Awareness and Continuous Preparedness”](08-00-Part-III-Situational-Awareness-and-Continuous-Preparedness.md#ref-partiii); [Part IV, “Infrastructure Design”](13-00-Part-IV-Infrastructure-Design.md#ref-partiv); [Part V, “Resilient Products and Emergent Reliability”](17-00-Part-V-Resilient-Products-and-Emergent-Reliability.md#ref-partv); and [Part VI, “Outlook”](19-00-Part-VI-Outlook.md#ref-partvi). Each part has a small introduction that highlights what the individual chapters are about.
>
> We hope this book will be at least as useful and interesting to you as putting it together was for us.
>
> — The Editors
-->

这本书是关于我们如何管理平衡的。我们运行的许多系统以及我们所采取的方法在第一版以来的十年里已经发生了变化，但这还没有改变：可靠性并不是一个需要实现和忘记的静态状态。这是在复杂程度与业务需求之间不断进行的谈判。以下各章探讨我们 Google 使用的工具、文化和做法，以成功导航这种复杂情况，提供可靠的服务。

> **如何阅读此书**
>
> 与第一版一样，这本书是 Google 的站点可靠性工程组织的成员和校友撰写的一系列散文。这次，我们与来自 Google 合作团队的作者们一起，与 Google Cloud 客户合作，甚至到迪士尼，艾茜，微软，和 Spotify 的案例研究。而非像一本标准书，每一章都是为了作为一个连贯的整体的一部分来解读，但只要专注于你特别感兴趣的任何主题，就可以获得丰厚的回报。在其他章节支持或告知案文的地方，我们参考这些章节，以便你进行相应的探讨。
>
> [本书第一版](https://sre.google/books) 涵盖了 SRE 的基本原则和做法，本版探讨了这些概念和做法在过去十年中是如何发展和成熟的。此外，我们讨论一些新议题：STPA 和 CAST（[第 12 章](12-safety-engineering-for-sre-with-stpa-and-cast.md#ref-ch12)），以及 AI 如何改变 SRE 专业（第[19](19-sre-at-the-tipping-point.md#ref-ch19)、[20](20-how-sre-supports-ai.md#ref-ch20)和[22](22-sre-in-diverse-environments.md#ref-ch22)章）。我们选择不花太多时间讨论那些在上一期中已充分论述的、常青化的主题。由此可见，章节并没有将第一版的一到一映射到这一版。将这部作品视为该书的补充，而不是批发替代，是很有帮助的。
>
> 也不必按特定顺序阅读这本书，但我们建议至少从[1](01-introduction-modeling-what-we-do-and-why.md#ref-ch01)、[2](02-the-value-of-reliability.md#ref-ch02)和[4](04-the-cultural-context-of-sre.md#ref-ch04)等章节开始。当然，阅读封面也是有益的，也是可能的。这些章节按主题分为六个部分：[第一部分《理解 SRE 的背景》](01-00-part-i-sre-in-context.md#ref-parti)、[第二部分《社会技术基础》](04-00-part-ii-sociotechnical-foundations.md#ref-partii)、[第三部分《态势感知与持续准备》](08-00-part-iii-situational-awareness-and-continuous-preparedness.md#ref-partiii)、[第四部分《基础设施设计》](13-00-part-iv-infrastructure-design.md#ref-partiv)、[第五部分《产品韧性与涌现的可靠性》](17-00-part-v-resilient-products-and-emergent-reliability.md#ref-partv)和[第六部分《展望》](19-00-part-vi-outlook.md#ref-partvi)。每部分都有一小段介绍，突出各章的内容。
>
> 我们希望这本书至少能像我们这样对你有用和有趣
>
> ——编辑部。

<!-- English original
<a id="sec-1"></a>
-->

<a id="sec-1"></a>

<!-- English original
## Guidance for Specific Groups of Readers
-->

## 不同读者的阅读建议

<!-- English original
As we approached this book, it was helpful for us to think of broad categories of readers to address. We identified the following three groups to guide our writing:
-->

这本书的作者们，认为读者的种类很广，我们确定了以下三个团队来指导我们写作：

<!-- English original
**Aspiring SREs**
-->

**心跳 SRE 乐视乐团**

<!-- English original
Individuals who are new to core SRE concepts, such as recent graduates or those transitioning into SRE from another discipline
-->

新近进入 SRE 核心概念的个人，如最近毕业或从另一学科过渡到 SRE 的人

<!-- English original
**Practitioners**
-->

**从业人员**

<!-- English original
Seasoned technical engineers who are actively working hands-on in the SRE space
-->

正在 SRE 空间积极工作的技术工程师

<!-- English original
**Leaders**
-->

**领导人**

<!-- English original
Executives, managers, and C-suite individuals who need to understand the strategic, organizational, and business value of SRE
-->

行政人员、管理人员和 C-为需要了解 SRE 的战略、组织和业务价值的个人提供套餐

<!-- English original
While no grouping or reading guide is perfect or perfectly comprehensive, here are some groupings of content you might find particularly helpful based upon which of these categories you fall into.
-->

虽然没有分类或阅读指南是完美或全面的，但这里有些内容分类可能特别有助于你进入哪些类别。

<!-- English original
<a id="sec-2"></a>
-->

<a id="sec-2"></a>

<!-- English original
### Aspiring SREs: Context and Overviews
-->

### 有志成为 SRE 的读者：背景与概览

<!-- English original
We recommend the following resources for aspiring SREs:
-->

我们建议为争取 SRE 提供以下资源：

<!-- English original
**The [first edition of this book](https://sre.google/books)**
-->

**[本书第一版](https://sre.google/books) 车厢**

<!-- English original
Covers the foundational principles and practices of SRE.
-->

涵盖 SRE 的基本原则和做法。

<!-- English original
**The [Foreword](00-07-Foreword.md#ref-foreword)**
-->

**[序言](00-07-foreword.md#ref-foreword) 车厢**

<!-- English original
Sets the historical stage for this book, reflecting on the last decade of SRE and introducing overarching concepts like “reliability by default.”
-->

设定这本书的历史舞台，反思 SRE 的过去十年，并引入了诸如“默认的可靠性”等总括性概念。

<!-- English original
**Introductions to each of the six parts**
-->

**六部分的导言**

<!-- English original
Help orient newcomers to the themes, definitions, and upcoming technical concepts of each major section of the book.
-->

帮助新来者了解本书每个主要章节的主题、定义和即将到来的技术概念。

<!-- English original
**[Chapter 1, “Introduction: Modeling What We Do and Why”](01-Introduction-Modeling-What-We-Do-and-Why.md#ref-ch01)**
-->

**[第 1 章《引言：如何描述我们的工作及其目的》](01-introduction-modeling-what-we-do-and-why.md#ref-ch01)**

<!-- English original
Serves as a structural roadmap to orient the reader to the landscape of SRE concepts covered in this book.
-->

充当了引导读者了解本书所覆盖的 SRE 概念的景观的结构性路线图。

<!-- English original
**[Chapter 3, “Trends in Production”](03-Trends-in-Production.md#ref-ch03)**
-->

**[第 3 章《生产环境的发展趋势》](03-trends-in-production.md#ref-ch03)**

<!-- English original
Explains how modern production ecosystems have evolved, in addition to the broad industry shifts (CapEx to OpEx, virtual machines to containers, FinOps) that establish the parameters of modern production.
-->

解释了现代生产生态系统是如何演变的，除了广泛的行业转移（CapEx to OpEx，虚拟机到容器，FinOps），这些转移确定了现代生产的参数。

<!-- English original
**[Chapter 10, “Incident Management and On-Call”](10-Incident-Management-and-On-Call.md#ref-ch10)**
-->

**[第 10 章《事件管理与值班》](10-incident-management-and-on-call.md#ref-ch10)**

<!-- English original
Discusses setting up on-call rotations, establishing incident response teams (IRTs), and mitigating live outages.
-->

讨论设立轮值，设立事件响应团队（IRTs），并减轻服务中断直播。

<!-- English original
**[Enterprise Roadmap to SRE](https://goo.gle/enterprise-roadmap-to-sre)**
-->

**[企业路线图至 SRE](https://goo.gle/enterprise-roadmap-to-sre)**

<!-- English original
Provides a step-by-step approach for integrating the SRE function into an organization.
-->

提供逐步将 SRE 职能纳入组织的办法。

<!-- English original
<a id="sec-3"></a>
-->

<a id="sec-3"></a>

<!-- English original
### Practitioners: Technical Implementation and Operations
-->

### 一线实践者：技术实现与运维

<!-- English original
We recommend the following resources for practitioners:
-->

我们建议为从业人员提供下列资源：

<!-- English original
**[Chapter 1, “Introduction: Modeling What We Do and Why”](01-Introduction-Modeling-What-We-Do-and-Why.md#ref-ch01)**
-->

**[第 1 章《引言：如何描述我们的工作及其目的》](01-introduction-modeling-what-we-do-and-why.md#ref-ch01)**

<!-- English original
Serves as a structural roadmap to orient the reader to the landscape of SRE concepts covered in this book.
-->

充当了引导读者了解本书所覆盖的 SRE 概念的景观的结构性路线图。

<!-- English original
**[Chapter 8, “Service Level Objectives”](08-Service-Level-Objectives.md#ref-ch08)**
-->

**[第 8 章《服务等级目标》](08-service-level-objectives.md#ref-ch08)**

<!-- English original
Provides practical advice for defining service level indicators (SLIs), setting error budgets, writing alerting rules, and implementing client-side/per-customer monitoring.
-->

提供实用建议，用于定义服务等级指标（SLI），设定错误预算，编写告警规则，以及实施客户端/每个客户端监控。

<!-- English original
**[Chapter 9, “Observability and Monitoring”](09-Observability-and-Monitoring.md#ref-ch09)**
-->

**[第 9 章《可观测性与监控》](09-observability-and-monitoring.md#ref-ch09)**

<!-- English original
Provides architectural guidance for building observability platforms, using OpenTelemetry, and instrumenting client-side telemetry.
-->

为使用 OpenTeleometter 为可观测性平台的建设提供建筑指导，并使用仪器化客户端遥测。

<!-- English original
**[Chapter 10, “Incident Management and On-Call”](10-Incident-Management-and-On-Call.md#ref-ch10)**
-->

**[第 10 章《事件管理与值班》](10-incident-management-and-on-call.md#ref-ch10)**

<!-- English original
Discusses setting up on-call rotations, establishing IRTs, and mitigating live outages.
-->

讨论设置轮值，设置 IRTs，以及减轻服务中断的直播。

<!-- English original
**[Chapter 11, “Learning from Incidents”](11-Learning-from-Incidents.md#ref-ch11)**
-->

**[第 11 章《从事件中学习》](11-learning-from-incidents.md#ref-ch11)**

<!-- English original
Outlines the hands-on process of conducting blameless postmortems, layered reviews, and integrating systems thinking into daily operations.
-->

概述了无责复盘的操作过程，分层审查，以及将系统思维纳入日常业务。

<!-- English original
**[Chapter 12, “Safety Engineering for SRE with STPA and CAST”](12-Safety-Engineering-for-SRE-with-STPA-and-CAST.md#ref-ch12)**
-->

**[第 12 章《运用 STPA 和 CAST 开展 SRE 安全工程》](12-safety-engineering-for-sre-with-stpa-and-cast.md#ref-ch12)**

<!-- English original
Takes a deep dive into applying the STAMP, STPA, and CAST frameworks for proactive hazard analysis and complex root-causing.
-->

深入运用 STAMP、STPA 和 CAST 框架进行主动危险分析和复杂的根致病。

<!-- English original
**[Chapter 13, “Automation and Tooling”](13-Automation-and-Tooling.md#ref-ch13)**
-->

**[第 13 章《自动化与工具》](13-automation-and-tooling.md#ref-ch13)**

<!-- English original
Provides tactical frameworks for when and how to write automation, evaluating technical debt, and avoiding the “ironies of automation.”
-->

提供战术框架，说明何时以及如何写作自动化、评估技术债务和避免“自动化的冷却”。

<!-- English original
**[Chapter 14, “Testing”](14-Testing.md#ref-ch14)**
-->

**[第 14 章《测试》](14-testing.md#ref-ch14)**

<!-- English original
Provides a roadmap for transforming testing from a mere pre-deployment gate into a proactive operational strategy, leveraging advanced techniques like testing in production, fault injection, and formal methods.
-->

提供了将试验从部署门前的门转变为主动行动战略的路线图，利用先进技术，如生产试验、断层注射和形式化方法。

<!-- English original
**[Chapter 15, “Capacity Planning”](15-Capacity-Planning.md#ref-ch15)**
-->

**[第 15 章《容量规划》](15-capacity-planning.md#ref-ch15)**

<!-- English original
Offers technical guidance on load shedding, managing failure domains, resource pooling, and the mathematics of capacity efficiency.
-->

提供关于负载卸载、管理故障域、资源汇集以及能力效率数学的技术指导。

<!-- English original
**[Chapter 16, “Data Management”](16-Data-Management.md#ref-ch16)**
-->

**[第 16 章《数据管理》](16-data-management.md#ref-ch16)**

<!-- English original
Details specific strategies for data replication, differential versus incremental backups, checksumming, and restoring corrupted data.
-->

详细列出数据复制、差分和增量备份、核对和恢复损坏数据的具体战略。

<!-- English original
**[Chapter 17, “Designing for Resilience”](17-Designing-for-Resilience.md#ref-ch17)**
-->

**[第 17 章《面向韧性的设计》](17-designing-for-resilience.md#ref-ch17)**

<!-- English original
Provides a technical view on implementing architectural failure domains, graceful degradation, adaptive throttling, and fallback mechanisms.
-->

提供对建筑故障域、优雅降级、适应性节奏和倒置机制的技术观点。

<!-- English original
**[Chapter 18, “Platform Engineering in SRE”](18-Platform-Engineering-in-SRE.md#ref-ch18)**
-->

**[第 18 章《SRE 中的平台工程》](18-platform-engineering-in-sre.md#ref-ch18)**

<!-- English original
Outlines how platform engineering in SRE can reduce cognitive load and improve reliability by shifting infrastructure complexity into “golden paths,” standardized policies, and curated self-service solutions.
-->

概述 SRE 中的平台工程如何通过将基础设施的复杂性转化为“黄金路径”标准化政策和精心设计的自助解决方案来减少认知负荷和提高可靠性。

<!-- English original
**[Chapter 20, “How SRE Supports AI”](20-How-SRE-Supports-AI.md#ref-ch20)**
-->

**[第 20 章《SRE 如何支持 AI》](20-how-sre-supports-ai.md#ref-ch20)**

<!-- English original
Focuses on the technical challenges of managing ML/AI workloads, such as TPU capacity planning, ML goodput, and building model qualification pipelines.
-->

重点解决 ML/AI 工作量管理的技术难题，如 TPU 容量规划，ML 的好产出，以及建设示范资质管线。

<!-- English original
**[Chapter 21, “How AI Supports SRE”](21-How-AI-Supports-SRE.md#ref-ch21)**
-->

**[第 21 章《AI 如何支持 SRE》](21-how-ai-supports-sre.md#ref-ch21)**

<!-- English original
Provides a framework for transitioning from deterministic automation to probabilistic “SRE AI,” while ensuring autonomous agents safely manage large-scale system complexity.
-->

提供了一个框架，用于从确定自动化过渡到概率“SRE AI”，同时确保自主剂安全管理大规模系统复杂情况。

<!-- English original
**[Chapter 22, “SRE in Diverse Environments”](22-SRE-in-Diverse-Environments.md#ref-ch22)**
-->

**[第 22 章《不同环境中的 SRE》](22-sre-in-diverse-environments.md#ref-ch22)**

<!-- English original
Offers pragmatic guides for solo SREs at startups and engineers navigating constrained, legacy, or heavily regulated environments.
-->

为独奏提供实用指南 SRE，在初创企业和工程师导航受限，遗产，或高度规范的环境。

<!-- English original
<a id="sec-4"></a>
-->

<a id="sec-4"></a>

<!-- English original
### Leaders: Strategy, Culture, and Organization
-->

### 管理者：战略、文化与组织

<!-- English original
We recommend the following resources for leaders:
-->

我们建议为领导人提供下列资源：

<!-- English original
**[Chapter 1, “Introduction: Modeling What We Do and Why”](01-Introduction-Modeling-What-We-Do-and-Why.md#ref-ch01)**
-->

**[第 1 章《引言：如何描述我们的工作及其目的》](01-introduction-modeling-what-we-do-and-why.md#ref-ch01)**

<!-- English original
Serves as a structural roadmap to orient the reader to the landscape of SRE concepts covered in this book.
-->

充当了引导读者了解本书所覆盖的 SRE 概念的景观的结构性路线图。

<!-- English original
**[Chapter 2, “The Value of Reliability”](02-The-Value-of-Reliability.md#ref-ch02)**
-->

**[第 2 章《可靠性的价值》](02-the-value-of-reliability.md#ref-ch02)**

<!-- English original
Focuses on the business case for SRE, covering sublinear scaling, FinOps, and the financial/opportunity costs of unreliable systems.
-->

关注 SRE 的企划案，涵盖子线缩放，FinOps，以及不可靠的系统的财务/机会成本。

<!-- English original
**[Chapter 4, “The Cultural Context of SRE”](04-The-Cultural-Context-of-SRE.md#ref-ch04)**
-->

**[第 4 章《SRE 的文化背景》](04-the-cultural-context-of-sre.md#ref-ch04)**

<!-- English original
Discusses some of the research behind adoption of SRE practices, in addition to psychological safety and how to foster a generative culture of learning and continuous improvement.
-->

讨论了采用 SRE 做法背后的一些研究，此外还讨论了心理安全感以及如何培养一种学习和不断改进的遗传文化。

<!-- English original
**[Chapter 5, “SRE Hiring, Training, and Career Management”](05-SRE-Hiring-Training-and-Career-Management.md#ref-ch05)**
-->

**[第 5 章《SRE 的招聘、培训与职业发展》](05-sre-hiring-training-and-career-management.md#ref-ch05)**

<!-- English original
Provides guidance for recruiting, creating hiring pipelines, building onboarding programs, and managing retention.
-->

指导招聘、创建雇用管道、建立入职方案和管理留用。

<!-- English original
**[Chapter 6, “Organizational Structures for SRE”](06-Organizational-Structures-for-SRE.md#ref-ch06)**
-->

**[第 6 章《SRE 的组织结构》](06-organizational-structures-for-sre.md#ref-ch06)**

<!-- English original
Explores the strategic design of teams (centralized versus decentralized), maturity matrices, and how scorecards can factor into governing SRE performance.
-->

探索团队（集中化与分散化）的战略设计，成熟度矩阵，以及记分卡如何在管理 SRE 业绩时考虑。

<!-- English original
**[Chapter 7, “SRE Engagement Models”](07-SRE-Engagement-Models.md#ref-ch07)**
-->

**[第 7 章《SRE 协作模式》](07-sre-engagement-models.md#ref-ch07)**

<!-- English original
Details the strategic frameworks for how SRE teams interface with product development and how to negotiate those operational boundaries.
-->

详细介绍 SRE 团队如何与产品开发互动以及如何谈判这些业务界限的战略框架。

<!-- English original
**[Chapter 19, “SRE at the Tipping Point”](19-SRE-at-the-Tipping-Point.md#ref-ch19)**
-->

**[第 19 章《处于转折点的 SRE》](19-sre-at-the-tipping-point.md#ref-ch19)**

<!-- English original
Reflects on how AI is compressing the traditional software development lifecycle (SDLC) and what that means.
-->

反思 AI 如何压缩传统软件开发生命周期（SDLC）以及这意味着什么。

<!-- English original
**[Chapter 21, “How AI Supports SRE”](21-How-AI-Supports-SRE.md#ref-ch21)**
-->

**[第 21 章《AI 如何支持 SRE》](21-how-ai-supports-sre.md#ref-ch21)**

<!-- English original
Presents a strategic vision for integrating AI into workflows, emphasizing maturity models, governance, and the organizational shift required for AI adoption.
-->

提出将 AI 纳入工作流程的战略愿景，强调成熟模式、治理和 AI 通过所需的组织转变。

<!-- English original
**[Chapter 23, “Future of SRE”](23-Future-of-SRE.md#ref-ch23)**
-->

**[第 23 章《SRE 的未来》](23-future-of-sre.md#ref-ch23)**

<!-- English original
Examines industry-wide strategic shifts, such as “shifting down” to platforms, treating risk as a leading indicator, and the evolving role of SREs in the era of AI.
-->

审视整个行业的战略转变，如“向平台转移”，将风险作为主要指标，以及 SRE 在 AI 时代不断变化的作用。

<!-- English original
We’ve put thought into learning paths for each of these audiences—please visit [*https://sre.google*](https://sre.google) to see them.
-->

也请访问[*https://sre.google*](https://sre.google)，

<!-- English original
<a id="sec-5"></a>
-->

<a id="sec-5"></a>

<!-- English original
## Conventions Used in This Book
-->

## 本书的排版约定

<!-- English original
The following typographical conventions are used in this book:
-->

本书采用下列印刷惯例：印刷法印刷法印刷学印刷法印刷术印刷法印刷方法印刷法印刷技术印刷法印刷图印刷法印刷工艺印刷法印刷工印刷法印刷机印刷法印刷技法印刷法复制法印刷法使用法印刷法印制法印刷法采用法印刷法应用法印刷法书印刷法印刷印刷法印刷方式印刷法印刷制印刷法印刷

<!-- English original
***Italic***
-->

***斜体***

<!-- English original
Indicates new terms, URLs, email addresses, filenames, and file extensions
-->

指示新术语、URLs、电子邮件地址、文件名和文件扩展名

<!-- English original
**`Constant width`**
-->

**`Constant width`**

<!-- English original
Used for program listings, as well as within paragraphs to refer to program elements such as variable or function names, databases, data types, environment variables, statements, and keywords

> **Tip**
>
> This element signifies a tip or suggestion.

> **Note**
>
> This element signifies a general note.

> **Warning**
>
> This element indicates a warning or caution.
-->

用于程序列表，以及段落中用于指代程序元素，如变量或函数名称，数据库，数据类型，环境变量，报表，和关键词

> **提示**
>
> 这一要素表示提示或建议。

> **注意**
>
> 这一要件表示一般说明。

> **警告**
>
> 此项要件表明警告或警告。

<!-- English original
<a id="sec-6"></a>
-->

<a id="sec-6"></a>

<!-- English original
## Using Code Examples
-->

## 使用示例代码

<!-- English original
Supplemental material (code examples, exercises, etc.) is available for download at [*https://sre.google*](https://sre.google). This book is also available under the Creative Commons Attribution-Noncommercial-No Derivative Works 4.0 International Public License (CC BY-NC-ND 4.0).
-->

辅助材料（代码示例，练习等）可在[*https://sre.google*](https://sre.google).下载。本书也可在"创意公用-非商业-非衍生作品 4.0 国际公共许可证"（CC BY-NC-ND 4.0）下查阅。

<!-- English original
If you have a technical question or a problem using the code examples, please email *support@oreilly.com*.
-->

如果您有使用代码示例的技术问题或问题，请通过电子邮件*support@oreilly.com*。

<!-- English original
This book is here to help you get your job done. In general, if example code is offered with this book, you may use it in your programs and documentation. You do not need to contact us for permission unless you’re reproducing a significant portion of the code. For example, writing a program that uses several chunks of code from this book does not require permission. Selling or distributing examples from O’Reilly books does require permission. Answering a question by citing this book and quoting example code does not require permission. Incorporating a significant amount of example code from this book into your product’s documentation does require permission.
-->

这本书是为了帮助你完成任务一般来说，如果提供本书的示例代码，您可以在您的程序和文档中使用。除非您复制了其中相当一部分代码，例如，写一个使用本书中数块代码的程序，不需要许可。出售或分发 O ' Reilly 书籍中的例子确实需要许可。引用这本书和引用实例代码来回答一个问题并不需要许可。将本书中的大量实例代码纳入您的产品文档需要许可。

<!-- English original
We appreciate, but generally do not require, attribution. An attribution usually includes the title, author, publisher, and ISBN. For example: “*Site Reliability Engineering*, 2nd ed., edited by Betsy Beyer, Chris Jones, Christof Leng, David Huska, Jennifer Petoff, and Niall Richard Murphy (O’Reilly). Copyright 2026 Google LLC and Niall Murphy, 979-8-341-60768-2.”
-->

我们赞赏但一般不要求归属。归属通常包括标题，作者，出版商，以及 ISBN。例如：" *站点可靠性工程*，第 2 版，由贝茜·贝耶，克里斯·琼斯，克里斯托夫·冷，大卫·胡斯卡，珍妮弗·佩托夫，尼尔·理查德·墨菲（英语：Niall Richard Murphy （O ' Reilly））编辑。版权 2026 Google LLC 和 Niall Murphy，979-8-341-60768-2"。

<!-- English original
If you feel your use of code examples falls outside fair use or the permission given above, feel free to contact us at *permissions@oreilly.com*.
-->

如果您觉得您使用代码示例超出了公平使用范围或上述权限范围，请在 *permissions@oreilly.com* 上与我们联系。

<!-- English original
<a id="sec-7"></a>
-->

<a id="sec-7"></a>

<!-- English original
## O’Reilly Online Learning

> **Note**
>
> For more than 40 years, [O’Reilly Media](https://oreilly.com) has provided technology and business training, knowledge, and insight to help companies succeed.
-->

## O’Reilly 在线学习平台

> **注意**
>
> 40 多年来，[奥赖利媒体](https://oreilly.com)提供了技术和商业培训，知识和洞察力，帮助公司取得成功。

<!-- English original
Our unique network of experts and innovators share their knowledge and expertise through books, articles, and our online learning platform. O’Reilly’s online learning platform gives you on-demand access to live training courses, in-depth learning paths, interactive coding environments, and a vast collection of text and video from O’Reilly and 200+ other publishers. For more information, visit [*https://oreilly.com*](https://oreilly.com).
-->

我们独特的专家和创新者网络通过书籍、文章和我们的在线学习平台分享他们的知识和专长。欧赖利的在线学习平台为您提供点播机会，提供现场培训课程，深入学习路径，互动编码环境，以及大量来自欧赖利和其他 200 多家出版商的文字和视频。详情请访问[*https://oreilly.com*](https://oreilly.com)。

<!-- English original
<a id="sec-8"></a>
-->

<a id="sec-8"></a>

<!-- English original
## How to Contact Us
-->

## 如何联系我们

<!-- English original
Please address comments and questions concerning this book to the publisher:

- O’Reilly Media, Inc.
- 141 Stony Circle, Suite 195
- Santa Rosa, CA 95401
- 800-889-8969 (in the United States or Canada)
- 707-827-7019 (international or local)
- 707-829-0104 (fax)
- *support@oreilly.com*
- [*https://oreilly.com/about/contact.html*](https://oreilly.com/about/contact.html)
-->

请向出版商提出有关这本书的评论和问题：

- 欧赖利传媒股份有限公司。
- 141 Stony Circle，195 套房
- 圣罗莎，CA 95401
- 800-889-8969（美国或加拿大）
- 707-827-7019（国际或当地）
- 707-829-0104 （传真）。
- *support@oreilly.com*
- [*https://oreilly.com/about/contact.html*](https://oreilly.com/about/contact.html)

<!-- English original
We have a web page for this book, where we list errata and any additional information. You can access this page at *[*https://oreil.ly/SRE-2e*](https://oreil.ly/SRE-2e)*.
-->

我们为这本书有一个网页，我们在此列出错误和任何其他信息。您可以访问 *[* https://oreil.ly/SRE-2e*](https://oreil.ly/SRE-2e)*. 的此页面

<!-- English original
For news and information about our books and courses, visit *[*https://oreilly.com*](https://oreilly.com)*.
-->

关于我们的书籍和课程的新闻和资料，请访问*[* https://oreilly.com*](https://oreilly.com)*.

<!-- English original
Find us on LinkedIn: *[*https://linkedin.com/company/oreilly*](https://linkedin.com/company/oreilly)*.
-->

找到我们链接：*[* https://linkedin.com/company/oreilly*](https://linkedin.com/company/oreilly)*.

<!-- English original
Watch us on YouTube: *[*https://youtube.com/oreillymedia*](https://youtube.com/oreillymedia)*.
-->

央视 YouTube 上：*[* https://youtube.com/oreillymedia*](https://youtube.com/oreillymedia)*.

<!-- English original
<a id="sec-9"></a>
-->

<a id="sec-9"></a>

<!-- English original
## Acknowledgments
-->

## 致谢

<!-- English original
This book would not have been possible without the tireless efforts of our authors, technical writers, and reviewers. Matt Zelesko, Kesh Subramanian, and Jenn Petoff were this book’s sponsors within Google; their belief in this project and sharing what we’ve learned about running large-scale services was essential to making this book happen.
-->

如果没有作者、技术作者和评论员的不懈努力，这本书是不可能出版的。以及 Jenn Petoff 是此书在 Google 的赞助商； 他们相信这个项目，分享我们所学到的大规模服务，

<!-- English original
While the authors and technical writers are specifically acknowledged in each chapter, we’d like to recognize those who contributed to each chapter by providing thoughtful input, discussion, and review. In chapter order, they are:

- [Chapter 1](01-Introduction-Modeling-What-We-Do-and-Why.md#ref-ch01): JC van Winkel
- [Chapter 2](02-The-Value-of-Reliability.md#ref-ch02): Pereira Braga
- [Chapter 3](03-Trends-in-Production.md#ref-ch03): Alex Matey, Ben Appleton, JC van Winkel, Steve McGhee
- [Chapter 4](04-The-Cultural-Context-of-SRE.md#ref-ch04): James Brookbank, Marcus Mitchell, Preston Yoshioka, Trisha Weir
- [Chapter 5](05-SRE-Hiring-Training-and-Career-Management.md#ref-ch05): Andrew Harvey, Angela Karam, Brad Lipinski, Daniel Crawford, Ed Doyle, JC van Winkel, Jess Der, Josh Kenitzer, Laura Baum, Mallory Rivera, Pim van Pelt, Preston Yoshioka, Roland Hess, Tom Cranitch
- [Chapter 6](06-Organizational-Structures-for-SRE.md#ref-ch06): Hannes Eder
- [Chapter 7](07-SRE-Engagement-Models.md#ref-ch07): Andrew Calman, Sanjay Sha
- [Chapter 8](08-Service-Level-Objectives.md#ref-ch08): Roman Seibel, Stepan Davidovic
- [Chapter 9](09-Observability-and-Monitoring.md#ref-ch09): Alan Antonuk, Andrei Chirila, Brice Arnould, Jake Finnegan, James Maffey, Jeffrey Borwey, Jose Andrade, Julius Plenz, Mary Koes, Peter Balsiger, Robert Lehmann, Rowan Kloti, Sidnei Silva, Stepan Davidovic, Steve McGhee, Sujay Solomon, Summit Tuladhar, Tyler Sanderson
- [Chapter 10](10-Incident-Management-and-On-Call.md#ref-ch10): Nick Soda, Trevor Mattson-Hamilton
- [Chapter 11](11-Learning-from-Incidents.md#ref-ch11): Nick Soda, Trevor Mattson-Hamilton
- [Chapter 12](12-Safety-Engineering-for-SRE-with-STPA-and-CAST.md#ref-ch12): David Ferguson, Theo Klein
- [Chapter 13](13-Automation-and-Tooling.md#ref-ch13): Jessica Hainey, Stephen Ryan
- [Chapter 14](14-Testing.md#ref-ch14): Adriana Maggiore, Alex Perry, Allison Morris, Axel Freyn, Barclay Osborn, Boris Bokowski, Brian Roddy, Chris Wasik, Corinna Cortes, Eric Miller, Hariharasudhan Reghuraman, Jeff Mogul, Kieran Broadfoot, Rich Alimi, Sean Finney, Steffen Smolka, Suruchi Pundir, Thyla van der Merwe, Timon Van Overveldt, Vitaliy Shipitsyn
- [Chapter 15](15-Capacity-Planning.md#ref-ch15): Andrew Calman, Des Keane, Tom Kennedy
- [Chapter 16](16-Data-Management.md#ref-ch16): Andrew Calman, Catalin Nicutar
- [Chapter 17](17-Designing-for-Resilience.md#ref-ch17): Kieran Broadfoot
- [Chapter 18](18-Platform-Engineering-in-SRE.md#ref-ch18): James Brookbank, Salim Virji
- [Chapter 20](20-How-SRE-Supports-AI.md#ref-ch20): Carl Evankovich, Jake Prasad
- [Chapter 21](21-How-AI-Supports-SRE.md#ref-ch21): Ioannis Papapanagiotou
-->

作者和技术作者在每一章中都得到特别的承认，按章次顺序排列，它们是：

- [第 1 章](01-introduction-modeling-what-we-do-and-why.md#ref-ch01)：JC van Winkel
- [第 2 章](02-the-value-of-reliability.md#ref-ch02)：Pereira Braga
- [第 3 章](03-trends-in-production.md#ref-ch03)：Alex Matey、Ben Appleton、JC van Winkel、Steve McGhee
- [第 4 章](04-the-cultural-context-of-sre.md#ref-ch04)：James Brookbank、Marcus Mitchell、Preston Yoshioka、Trisha Weir
- [第 5 章](05-sre-hiring-training-and-career-management.md#ref-ch05)：Andrew Harvey、Angela Karam、Brad Lipinski、Daniel Crawford、Ed Doyle、JC van Winkel、Jess Der、Josh Kenitzer、Laura Baum、Mallory Rivera、Pim van Pelt、Preston Yoshioka、Roland Hess、Tom Cranitch
- [第 6 章](06-organizational-structures-for-sre.md#ref-ch06)：Hannes Eder
- [第 7 章](07-sre-engagement-models.md#ref-ch07)：Andrew Calman、Sanjay Sha
- [第 8 章](08-service-level-objectives.md#ref-ch08)：Roman Seibel、Stepan Davidovic
- [第 9 章](09-observability-and-monitoring.md#ref-ch09)：Alan Antonuk、Andrei Chirila、Brice Arnould、Jake Finnegan、James Maffey、Jeffrey Borwey、Jose Andrade、Julius Plenz、Mary Koes、Peter Balsiger、Robert Lehmann、Rowan Kloti、Sidnei Silva、Stepan Davidovic、Steve McGhee、Sujay Solomon、Summit Tuladhar、Tyler Sanderson
- [第 10 章](10-incident-management-and-on-call.md#ref-ch10)：Nick Soda、Trevor Mattson-Hamilton
- [第 11 章](11-learning-from-incidents.md#ref-ch11)：Nick Soda、Trevor Mattson-Hamilton
- [第 12 章](12-safety-engineering-for-sre-with-stpa-and-cast.md#ref-ch12)：David Ferguson、Theo Klein
- [第 13 章](13-automation-and-tooling.md#ref-ch13)：Jessica Hainey、Stephen Ryan
- [第 14 章](14-testing.md#ref-ch14)：Adriana Maggiore、Alex Perry、Allison Morris、Axel Freyn、Barclay Osborn、Boris Bokowski、Brian Roddy、Chris Wasik、Corinna Cortes、Eric Miller、Hariharasudhan Reghuraman、Jeff Mogul、Kieran Broadfoot、Rich Alimi、Sean Finney、Steffen Smolka、Suruchi Pundir、Thyla van der Merwe、Timon Van Overveldt、Vitaliy Shipitsyn
- [第 15 章](15-capacity-planning.md#ref-ch15)：Andrew Calman、Des Keane、Tom Kennedy
- [第 16 章](16-data-management.md#ref-ch16)：Andrew Calman、Catalin Nicutar
- [第 17 章](17-designing-for-resilience.md#ref-ch17)：Kieran Broadfoot
- [第 18 章](18-platform-engineering-in-sre.md#ref-ch18)：James Brookbank、Salim Virji
- [第 20 章](20-how-sre-supports-ai.md#ref-ch20)：Carl Evankovich、Jake Prasad
- [第 21 章](21-how-ai-supports-sre.md#ref-ch21)：Ioannis Papapanagiotou

<!-- English original
We very much appreciate the thoughtful and in-depth feedback that we received from external reviewers: Daria Barteneva, David Blank-Edelman, Matt Brown, Shilpa Daga, Chris Devers, Noah Gift, David Hixson, Laura Nolan, John O’Connor, Matt Olson, Lipi Deepaakshi Patnaik, J. Paul Reed, Vishwesh Ravi Shrimali, Andrea Spadaccini, Todd Underwood, and Jesse van Herk. Thank you also to Randall Munroe for letting us use his xkcd comic “Is It Worth the Time?”.
-->

我们非常赞赏外部审查者：达里亚·巴尔特内娃、大卫·布兰克-埃德尔曼、马特·布朗、希尔帕·达加、克里斯·德维尔斯、诺亚·吉特、戴维·希克斯森、劳拉·诺兰、约翰·奥康纳、马特·奥尔森、利皮·迪帕克希·帕特纳伊克、J。保罗·里德，维什韦什·拉维·什里马利，安德烈亚·斯帕达奇尼，托德·安德伍德，以及杰西·范·赫克。感谢兰德尔·门罗让我们使用他的 xkcd 漫画“值得吗？

<!-- English original
We would like to extend special thanks to Shylaja Nukala, who generously gave of the time of her technical writers and supported their necessary and valued efforts wholeheartedly. Henry Faulkner has been instrumental in making all the logistics of our working sessions magically “just work.” A big thanks to Amanda Corey for her timely and thoughtful review of large swaths of this book.
-->

我们要特别感谢 Shylaja Nukala，她慷慨地为她的技术作家提供了时间，并全心全意地支持他们所作的必要和宝贵的努力。亨利·福克纳在使我们的工作会议的所有后勤工作都神奇地“只管工作 ”。非常感谢阿曼达·科里及时、深思熟虑地评论了这本书的大片内容。

<!-- English original
The editors would also like to personally thank the following people:
-->

编辑们还亲自感谢以下人士：

<!-- English original
*Betsy Beyer:* To Jenn and Kesh, for their incredible mentorship and on-the-ground support in getting this project over the line. To Polly, Trudy, Gregg, and Mary for always inspiring me to put my best foot forward. To Elliott, the Beyers, the Simpsons and Todds, and my grandparents for existential happiness.
-->

*贝茜贝耶：*敬延和凯什，为他们不可思议的导师和现场支持，使这个项目超越了线。敬波利、特鲁迪、格雷格和玛丽永远激励我向前迈上我最好的一步敬艾略特，贝耶斯，辛普森和托德夫妇还有我的祖父母为了生存的幸福

<!-- English original
*Chris Jones:* To everyone I’ve worked with and learnt from over the years. To Betsy, Christof, David, Jenn, and Niall, who made this project a joy. And to Sally, Sprout, and my family, for everything.
-->

*克里斯·琼斯：* 向多年来我与所有人合作并学习的所有人致敬。敬贝茜，克里斯托夫，大卫，简，和尼尔，他们让这个项目成为了一件喜事。还有莎莉，芽，还有我的家人，为一切。

<!-- English original
*Christof Leng:* To my wife Vera and our sons Samson, Adam, and Joshua. You are my life. To my mother and siblings for helping me become who I am. To all the great people at Google I have worked with and who helped me learn and grow. To Betsy, Chris, David, Jenn, and Niall for letting me tag along. It’s an incredible honor.
-->

*克里斯托夫·冷：克里斯托弗·伦：*敬我妻子薇拉和我们的儿子萨姆森，亚当和约书亚。你是我的生命，你是我的生命，你是我的生活，你是我的生命，我是你的生命，你是我的生命感谢妈妈和兄弟姐妹帮助我成为我敬我和 Google 合作过帮助我学习成长的伟大人民敬贝茜克里斯大卫简尼尔让我跟着你也曾是一位杰出的领袖。

<!-- English original
*David Huska:* To my parents. To all the engineers whose imagination and reason I stand on every day. To my coauthors, whose experience and skill made this book a reality. And to anyone who’s ever learned they were on-call for a service by receiving a page for it.
-->

*大卫·胡斯卡：* 给父母。敬那些我每天都站在这里的工程师们对我的合作者来说，他们的经验和技巧使这本书成为现实。任何知道自己是值班的人，

<!-- English original
*Jennifer Petoff:* To Betsy—who knew that the SRE Book would be the start of a decade of collaboration and friendship? To Niall, for bringing me on board to program manage his passion project to write a book about SRE—which became the coolest thing that I worked on in almost two decades at Google. So grateful that we got to get the band back together (and even added a couple of new members!) to write this second edition. To my husband Scott, for being so supportive of all my SRE-fueled adventures and for coming along for the ride.
-->

*珍妮弗·彼得夫：* To Betsy——谁知道 SRE 书会是十年合作和友谊的开始？尼奥尔，因为让我参与管理他的激情项目写一本关于 SRE 的书，成为我在 Google 公司工作近 20 年的最酷的东西。感谢我们让乐队重新组合起来（甚至增加了几个新成员！）来写第二版。对我的丈夫斯科特，如此支持我所有的 SRE- 刺激的冒险和一起来搭车。

<!-- English original
*Niall Richard Murphy:* To Léan, Oisín, and Fiachra, the reasons I do all this. To Kay, forever and endlessly. To the Grays (yes, all of you). To Paul, in a sun-dappled glade. To Todd, without artifice. To Cian, amiably and lovably intransigent. To this weird thing, whatever it is, that I do, that I’d previously never heard of and I’m still not quite sure I understand, but that remains fascinating 20 years on. To the elegiac future.
-->

*尼尔·理查德·墨菲：* 给莱昂，奥西恩，和菲亚赫拉，我这样做的原因都存在。永远和无尽的敬凯敬格雷夫妇（是的，你们都是），保罗，在太阳的角斗士。敬托德，没有艺术。敬西安，谦逊和可爱的不妥协。也依然不能完全理解，但 20 年来，敬厄莱吉亚克的未来。

<!-- English original
## Notes
-->

## 注释

<!-- English original
<a id="ref-id995"></a>
<sup>[1](#ref-id995-marker)</sup> But see [Chapter 19](19-SRE-at-the-Tipping-Point.md#ref-ch19) for some thoughts!
-->

<a id="ref-id995"></a>
<sup>[1](#ref-id995-marker)</sup>，但请见[第 19 章](19-sre-at-the-tipping-point.md#ref-ch19)一些想法！

<!-- English original
---

[← Previous](00-07-Foreword.md) · [Contents](00-00-Contents.md) · [Next →](01-00-Part-I-SRE-in-Context.md)
-->
