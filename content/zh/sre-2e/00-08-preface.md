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

> **机器翻译**：本页机器翻译已经人工审校。 [参与人工审校](https://github.com/YAPDS/sre_guide/issues/7)

<!-- English original
# Preface
-->


<!-- English original
Ten years ago, the first edition of *Site Reliability Engineering* set out to explain what Site Reliability Engineering (SRE) is and how Site Reliability Engineers (SREs) do it at Google. In the subsequent years, the role has become widespread beyond Google, and the approach we described has become broadly accepted in the industry. Meanwhile, the technology underpinning running large-scale distributed computing systems has become much more standardized and commoditized: unless you have very specific needs, you’re unlikely to build your own [load balancer](https://sre.google/sre-book/load-balancing-frontend) or your own [distributed consensus system with Paxos](https://sre.google/sre-book/managing-critical-state)—you’re probably either buying it as a service from a cloud provider or running an instance of open source software.
-->

十年前，《*站点可靠性工程*》第一版想回答两个问题。什么是 SRE？Google 的 SRE 工程师如何开展这项工作？此后，SRE 岗位逐渐普及到 Google 以外的组织，书中介绍的方法也得到业界的广泛认可。与此同时，运行大规模分布式计算系统所需的技术日益标准化，很多能力已经可以直接获取。除非有非常特殊的需求，你大概用不着自己开发[负载均衡器](https://sre.google/sre-book/load-balancing-frontend)，或[用 Paxos 构建分布式共识系统](https://sre.google/sre-book/managing-critical-state)。更常见的做法是向云服务商购买相应的服务，或者自行部署开源软件。

<!-- English original
Furthermore, as we write this, AI is in the process of radically accelerating change in our field, as well as many others. We have no crystal ball to forecast what the future of running production environments will be like in another 10 years—or even, quite possibly, 10 *months*.<sup><a id="ref-id995-marker"></a>[1](#ref-id995)</sup>
-->

我们写这本书时，人工智能（AI）正在迅速加快 SRE 以及许多其他领域的变革。我们无法预知十年后会怎样运行生产环境，甚至可能连 *十个月* 后的情形都难以预测。<sup><a id="ref-id995-marker"></a>[1](#ref-id995)</sup>

<!-- English original
But what hasn’t changed? The fundamentals: SREs continue to be *engineers*, focusing on system *reliability*, for large-scale distributed computing *services*.
-->

基本职责依旧如故。SRE 工程师从事的是*工程工作*，关注的是大规模分布式计算*服务*的系统*可靠性*。

<!-- English original
All of those trends, combined with what we know has stayed the same, have caused us to shift the focus of this edition toward the things we didn’t address in much detail the first time around—things that support well-functioning teams: the sociotechnical aspects of SRE. As a result, you’ll see more on understanding the value of what we do and how to provide that value and represent it within an organization—which was important 10 years ago but is even more important now. Something we also learned since the first edition is just how widespread this work—managing the whole lifecycle of software—is, and by how many different names it is called. We wrote in [*The Site Reliability Workbook*](https://sre.google/books) about the relationship between [DevOps and SRE](https://sre.google/workbook/how-sre-relates), but platform engineering has emerged since, and staff engineers often have that combination of deep expertise and holistic responsibility that is the hallmark of SRE. Regardless of what the role is called, though, we hope the material in the book will be of relevance to those who care about production.
-->

这些变化和沿用至今的基本原则，让我们把这一版的重点放在第一版着墨不多的内容上，也就是帮助团队有效运作的 SRE 社会技术实践。因此，本书会更深入地讨论如何理解 SRE 工作的价值、为组织创造价值，并让组织内部了解这些贡献。十年前这些事就很重要，今天更加重要。第一版问世以后，我们也逐渐认识到，管理软件整个生命周期的工作远比我们以为的普遍，而且有许多不同的叫法。我们曾在[《*SRE 实践手册*》](https://sre.google/books)中讨论 [DevOps 与 SRE 的关系](https://sre.google/workbook/how-sre-relates)。此后平台工程兴起，资深工程师（Staff Engineer）也常常兼具深厚的专业知识，并承担全局责任。这两点正是 SRE 的特点。无论岗位叫什么，我们都希望本书能帮助每一位关心生产环境的人。

<!-- English original
In the first edition, we used the metaphor of the work before and after the birth of a system being akin to labor and parenting. We believe this analogy still holds, especially in our current situation (see [Chapter 19](19-SRE-at-the-Tipping-Point.md#ref-ch19)), where birthing a system has gotten easier but it’s not yet clear that parenting or housework has. So much of software engineering is the question of what you can successfully ignore, and the fact that there *is* a whole lifecycle cannot be ignored.
-->

第一版把系统诞生前后的工作比作分娩和养育。我们认为这个比喻今天依然适用。如今构建新系统变得容易了，可长期维护系统、做好日常运维有没有一起变轻松，还很难说。详见[第 19 章](19-sre-at-the-tipping-point.md#ref-ch19)。做软件工程，很大一部分功夫在于判断哪些事可以放心略过。系统有完整的生命周期，这件事得始终放在心上。

<!-- English original
However, another concept from the software engineering discourse has gained prominence in the decade since our first edition: <a id="ref-id996"></a>technical debt. This is the term we use to capture the uneasy scenario we arrive at unintentionally when we have built the software on top of itself too much, and everything becomes difficult. Abstractions are stretched to their breaking point; pushing to production feels like trying to hammer a cube through a round hole, where the hammer occasionally bounces off and hits you in the knee. Eventually, you just want to stop and break apart the blocks of what you’ve built.
-->

第一版问世后的十年里，软件工程界越来越重视另一个概念，<a id="ref-id996"></a>技术债务。在已有代码上不断叠加新代码，叠得太多，就可能不知不觉陷入做什么都费劲的境地。抽象层快撑不住了，往生产环境部署也像是拿锤子把方块硬塞进圆孔，锤子偶尔还会弹回来砸到膝盖。到最后，人只想停下来，把自己搭起来的东西拆开重做。

<!-- English original
We draw a comparison here to technical debt because, despite its ubiquity in software systems, it is often dismissed as only a source of developer sadness. But for those of us who care about production, technical debt is a leading indicator of something important: unreliability.
-->

借用债务这个比喻，是因为技术债务在软件系统里随处可见，却常被当成只是让开发人员头疼的小事。对关心生产环境的人来说，技术债务是系统可靠性下降的先行指标。

<!-- English original
In the financial world, debt is not inherently bad. It is a leverage tool. You borrow capital to accelerate growth and invest in the future, accepting that you will pay it back with interest. In software, we do the same. We borrow from our future stability to ship a feature today, trading perhaps a robust architecture or the comprehensive testing that would have required more time and effort for speed to market.
-->

在金融领域，债务本身就是一种杠杆。借入资金可以加快增长、投资未来，你也得接受日后要连本带息偿还。做软件同样如此。为了让一项功能尽早上市，我们可能暂时放弃更稳健的架构，或省去耗时费力的全面测试，相当于拿未来的稳定性换今天的交付速度。

<!-- English original
But software debt, like financial debt, always demands repayment, with interest.
-->

软件里的债务和金融债务一样，终究要连本带息偿还。

<!-- English original
In production, that interest is paid in complexity, friction, and fragile systems. Every shortcut shrinks our margin for error. If we ignore the debt, the interest compounds silently. Eventually, if left unchecked, we face reliability bankruptcy. This isn’t just a slowdown in feature delivery; it is the outage that destroys user trust, or the codebase that’s so brittle that no one wants to work on it, much less deploy it.
-->

在生产环境里，系统变得更复杂、更难操作、更脆弱，就是我们在付利息。每抄一次近路，容错余地就小一点。债务长期不处理，利息会悄悄累积，最终可能导致「可靠性破产」。功能交付会放慢，严重时还会发生足以摧毁用户信任的服务中断，或者让代码库脆弱到没人愿意碰，更不用说部署了。

<!-- English original
SRE is not a crusade for zero technical debt—a state that is both economically foolish and practically impossible for any system that is actually useful. Instead, SRE is the discipline of managing this risk portfolio. We are both engineers and production advisors, helping the organization decide when to borrow safely and when we must pay down the principal according to our agreed-upon risk ceilings, temporarily halting feature development to invest in repayment.
-->

对任何实际有用的系统来说，清零技术债务都不划算，也做不到。SRE 要管好的是这一整套风险。我们既是工程师，也是生产环境的顾问，帮助组织判断何时可以安全地借债，又该何时按事先约定的风险上限偿还本金，暂缓开发新功能，把精力投入还债。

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

本版讨论的就是如何把握这种取舍。第一版问世以来的十年里，我们运行的许多系统和采用的方法都变了。可靠性始终需要持续维护，在系统复杂度和业务需求之间的取舍也要不断调整。接下来的章节会介绍 Google 用什么工具、文化和实践应对这些复杂性，并持续提供可靠的服务。

> **如何阅读此书**
>
> 与第一版一样，本书收录了 Google SRE 部门的现任和前任成员撰写的文章。这一版还邀请了与 Google Cloud 客户合作的 Google 内部伙伴团队参与写作，并收录了迪士尼、Etsy、微软和 Spotify 的案例。全书的形式更接近会议论文集，参与的作者也比一般的单人或少数人合著作品多得多。各章合起来是一个整体，也可以挑自己感兴趣的主题阅读。遇到可供参照或延伸阅读的章节和小节，我们会标出相应链接。
>
> [本书第一版](https://sre.google/books)介绍了 SRE 的基本原则和实践，这一版进一步探讨它们在过去十年里如何发展、成熟。我们也纳入了一些新主题，包括 STPA 和 CAST（[第 12 章](12-safety-engineering-for-sre-with-stpa-and-cast.md#ref-ch12)），以及 AI 对 SRE 职业的影响（[第 19 章](19-sre-at-the-tipping-point.md#ref-ch19)、[第 20 章](20-how-sre-supports-ai.md#ref-ch20)和[第 22 章](22-sre-in-diverse-environments.md#ref-ch22)）。第一版已经充分讨论过、至今仍然适用的主题，这一版就不再展开。因此，两版的章节并不一一对应，可以把这一版当作第一版的补充来读。
>
> 本书可以按任意顺序阅读。我们建议先读[第 1 章](01-introduction-modeling-what-we-do-and-why.md#ref-ch01)、[第 2 章](02-the-value-of-reliability.md#ref-ch02)和[第 4 章](04-the-cultural-context-of-sre.md#ref-ch04)。从头读到尾也有收获。全书按主题分为六部分，依次为[第一部分《理解 SRE 的背景》](01-00-part-i-sre-in-context.md#ref-parti)、[第二部分《社会技术基础》](04-00-part-ii-sociotechnical-foundations.md#ref-partii)、[第三部分《态势感知与持续准备》](08-00-part-iii-situational-awareness-and-continuous-preparedness.md#ref-partiii)、[第四部分《基础设施设计》](13-00-part-iv-infrastructure-design.md#ref-partiv)、[第五部分《产品韧性与可靠性的涌现》](17-00-part-v-resilient-products-and-emergent-reliability.md#ref-partv)和[第六部分《展望》](19-00-part-vi-outlook.md#ref-partvi)。每部分开头都简要介绍了各章的内容。
>
> 我们编写这本书时觉得很有收获，也乐在其中。希望你读起来也有同样的感受。
>
> ——编者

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

写这本书时，我们把读者大致分为以下三类，据此确定写作重点。

<!-- English original
**Aspiring SREs**
-->

**有志成为 SRE 工程师的读者**

<!-- English original
Individuals who are new to core SRE concepts, such as recent graduates or those transitioning into SRE from another discipline
-->

刚接触 SRE 核心概念的人，例如应届毕业生，或打算从其他领域转入 SRE 的工程师。

<!-- English original
**Practitioners**
-->

**一线实践者**

<!-- English original
Seasoned technical engineers who are actively working hands-on in the SRE space
-->

正在一线从事 SRE 工作、已有丰富实践经验的工程师。

<!-- English original
**Leaders**
-->

**管理者**

<!-- English original
Executives, managers, and C-suite individuals who need to understand the strategic, organizational, and business value of SRE
-->

需要了解 SRE 在战略、组织和业务方面有何价值的管理人员和高管。

<!-- English original
While no grouping or reading guide is perfect or perfectly comprehensive, here are some groupings of content you might find particularly helpful based upon which of these categories you fall into.
-->

这种分类很难涵盖每位读者的情况。可以参考对应类别下的建议，先读对自己最有帮助的内容。

<!-- English original
<a id="sec-2"></a>
-->

<a id="sec-2"></a>

<!-- English original
### Aspiring SREs: Context and Overviews
-->

### 有志成为 SRE 工程师的读者：背景与概览

<!-- English original
We recommend the following resources for aspiring SREs:
-->

想入门 SRE，可以从这些资料读起。

<!-- English original
**The [first edition of this book](https://sre.google/books)**
-->

**[本书第一版](https://sre.google/books)**

<!-- English original
Covers the foundational principles and practices of SRE.
-->

涵盖 SRE 的基本原则和做法。

<!-- English original
**The [Foreword](00-07-Foreword.md#ref-foreword)**
-->

**[序言](00-07-foreword.md#ref-foreword)**

<!-- English original
Sets the historical stage for this book, reflecting on the last decade of SRE and introducing overarching concepts like “reliability by default.”
-->

交代本书的历史背景，回顾 SRE 过去十年的发展，并引出「默认就能可靠运行」等贯穿全书的概念。

<!-- English original
**Introductions to each of the six parts**
-->

**全书六个部分的导言**

<!-- English original
Help orient newcomers to the themes, definitions, and upcoming technical concepts of each major section of the book.
-->

介绍各部分的主题、术语和接下来会讲到的技术概念，帮助初次接触 SRE 的读者建立整体认识。

<!-- English original
**[Chapter 1, “Introduction: Modeling What We Do and Why”](01-Introduction-Modeling-What-We-Do-and-Why.md#ref-ch01)**
-->

**[第 1 章《引言：如何描述我们的工作及其目的》](01-introduction-modeling-what-we-do-and-why.md#ref-ch01)**

<!-- English original
Serves as a structural roadmap to orient the reader to the landscape of SRE concepts covered in this book.
-->

梳理本书涉及的 SRE 概念，帮助读者了解各主题之间的关系。

<!-- English original
**[Chapter 3, “Trends in Production”](03-Trends-in-Production.md#ref-ch03)**
-->

**[第 3 章《生产环境的发展趋势》](03-trends-in-production.md#ref-ch03)**

<!-- English original
Explains how modern production ecosystems have evolved, in addition to the broad industry shifts (CapEx to OpEx, virtual machines to containers, FinOps) that establish the parameters of modern production.
-->

介绍现代生产环境如何演变，并解释哪些行业变化塑造了今天的生产环境，例如支出从资本支出（CapEx）转向运营支出（OpEx）、基础设施从虚拟机转向容器，以及 FinOps 的兴起。

<!-- English original
**[Chapter 10, “Incident Management and On-Call”](10-Incident-Management-and-On-Call.md#ref-ch10)**
-->

**[第 10 章《事件管理与值班》](10-incident-management-and-on-call.md#ref-ch10)**

<!-- English original
Discusses setting up on-call rotations, establishing incident response teams (IRTs), and mitigating live outages.
-->

介绍如何安排轮值、组建事件响应团队（IRT），以及如何在服务中断时止血。

<!-- English original
**[Enterprise Roadmap to SRE](https://goo.gle/enterprise-roadmap-to-sre)**
-->

**[企业落地 SRE 路线图](https://goo.gle/enterprise-roadmap-to-sre)**

<!-- English original
Provides a step-by-step approach for integrating the SRE function into an organization.
-->

逐步介绍如何把 SRE 职能纳入组织。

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

建议一线实践者阅读以下资料。

<!-- English original
**[Chapter 1, “Introduction: Modeling What We Do and Why”](01-Introduction-Modeling-What-We-Do-and-Why.md#ref-ch01)**
-->

**[第 1 章《引言：如何描述我们的工作及其目的》](01-introduction-modeling-what-we-do-and-why.md#ref-ch01)**

<!-- English original
Serves as a structural roadmap to orient the reader to the landscape of SRE concepts covered in this book.
-->

梳理本书涉及的 SRE 概念，帮助读者了解各主题之间的关系。

<!-- English original
**[Chapter 8, “Service Level Objectives”](08-Service-Level-Objectives.md#ref-ch08)**
-->

**[第 8 章《服务等级目标》](08-service-level-objectives.md#ref-ch08)**

<!-- English original
Provides practical advice for defining service level indicators (SLIs), setting error budgets, writing alerting rules, and implementing client-side/per-customer monitoring.
-->

提供实用建议，涵盖定义服务等级指标（SLI）、设定错误预算、编写告警规则，以及在客户侧和分别针对每个客户实施监控。

<!-- English original
**[Chapter 9, “Observability and Monitoring”](09-Observability-and-Monitoring.md#ref-ch09)**
-->

**[第 9 章《可观测性与监控》](09-observability-and-monitoring.md#ref-ch09)**

<!-- English original
Provides architectural guidance for building observability platforms, using OpenTelemetry, and instrumenting client-side telemetry.
-->

从架构角度介绍如何构建可观测性平台、使用 OpenTelemetry，以及如何在客户侧埋点并采集遥测数据。

<!-- English original
**[Chapter 10, “Incident Management and On-Call”](10-Incident-Management-and-On-Call.md#ref-ch10)**
-->

**[第 10 章《事件管理与值班》](10-incident-management-and-on-call.md#ref-ch10)**

<!-- English original
Discusses setting up on-call rotations, establishing IRTs, and mitigating live outages.
-->

介绍如何安排轮值、组建事件响应团队，以及如何在服务中断时止血。

<!-- English original
**[Chapter 11, “Learning from Incidents”](11-Learning-from-Incidents.md#ref-ch11)**
-->

**[第 11 章《从事件中学习》](11-learning-from-incidents.md#ref-ch11)**

<!-- English original
Outlines the hands-on process of conducting blameless postmortems, layered reviews, and integrating systems thinking into daily operations.
-->

介绍如何开展无责复盘和分层评审，以及如何把系统思维融入日常运维。

<!-- English original
**[Chapter 12, “Safety Engineering for SRE with STPA and CAST”](12-Safety-Engineering-for-SRE-with-STPA-and-CAST.md#ref-ch12)**
-->

**[第 12 章《运用 STPA 和 CAST 开展 SRE 安全工程》](12-safety-engineering-for-sre-with-stpa-and-cast.md#ref-ch12)**

<!-- English original
Takes a deep dive into applying the STAMP, STPA, and CAST frameworks for proactive hazard analysis and complex root-causing.
-->

深入介绍如何应用 STAMP、STPA 和 CAST 框架开展前瞻性危害分析，并对复杂问题开展根因分析。

<!-- English original
**[Chapter 13, “Automation and Tooling”](13-Automation-and-Tooling.md#ref-ch13)**
-->

**[第 13 章《自动化与工具》](13-automation-and-tooling.md#ref-ch13)**

<!-- English original
Provides tactical frameworks for when and how to write automation, evaluating technical debt, and avoiding the “ironies of automation.”
-->

提供实用框架，帮助判断何时该做自动化、如何实现自动化、怎样评估技术债务，以及如何应对「自动化的反讽」。

<!-- English original
**[Chapter 14, “Testing”](14-Testing.md#ref-ch14)**
-->

**[第 14 章《测试》](14-testing.md#ref-ch14)**

<!-- English original
Provides a roadmap for transforming testing from a mere pre-deployment gate into a proactive operational strategy, leveraging advanced techniques like testing in production, fault injection, and formal methods.
-->

说明如何把测试从部署前的一道关卡拓展为主动运维策略，并介绍生产环境测试、故障注入和形式化方法等技术。

<!-- English original
**[Chapter 15, “Capacity Planning”](15-Capacity-Planning.md#ref-ch15)**
-->

**[第 15 章《容量规划》](15-capacity-planning.md#ref-ch15)**

<!-- English original
Offers technical guidance on load shedding, managing failure domains, resource pooling, and the mathematics of capacity efficiency.
-->

介绍负载卸载、故障域管理、资源池化，以及如何量化容量利用效率。

<!-- English original
**[Chapter 16, “Data Management”](16-Data-Management.md#ref-ch16)**
-->

**[第 16 章《数据管理》](16-data-management.md#ref-ch16)**

<!-- English original
Details specific strategies for data replication, differential versus incremental backups, checksumming, and restoring corrupted data.
-->

详述数据复制、差异备份与增量备份、校验和计算，以及恢复受损数据的具体策略。

<!-- English original
**[Chapter 17, “Designing for Resilience”](17-Designing-for-Resilience.md#ref-ch17)**
-->

**[第 17 章《面向韧性的设计》](17-designing-for-resilience.md#ref-ch17)**

<!-- English original
Provides a technical view on implementing architectural failure domains, graceful degradation, adaptive throttling, and fallback mechanisms.
-->

从技术角度说明如何在架构中划分故障域，以及如何实现优雅降级、自适应限流和回退机制。

<!-- English original
**[Chapter 18, “Platform Engineering in SRE”](18-Platform-Engineering-in-SRE.md#ref-ch18)**
-->

**[第 18 章《SRE 中的平台工程》](18-platform-engineering-in-sre.md#ref-ch18)**

<!-- English original
Outlines how platform engineering in SRE can reduce cognitive load and improve reliability by shifting infrastructure complexity into “golden paths,” standardized policies, and curated self-service solutions.
-->

介绍 SRE 如何通过「黄金路径」、标准化策略和经过设计的自助工具，让平台承担基础设施的复杂性，减轻使用者的认知负担并提高可靠性。

<!-- English original
**[Chapter 20, “How SRE Supports AI”](20-How-SRE-Supports-AI.md#ref-ch20)**
-->

**[第 20 章《SRE 如何支持 AI》](20-how-sre-supports-ai.md#ref-ch20)**

<!-- English original
Focuses on the technical challenges of managing ML/AI workloads, such as TPU capacity planning, ML goodput, and building model qualification pipelines.
-->

聚焦管理机器学习和 AI 工作负载时的技术难题，例如 TPU 容量规划、机器学习有效计算时间占比（ML goodput），以及如何构建模型验证流水线。

<!-- English original
**[Chapter 21, “How AI Supports SRE”](21-How-AI-Supports-SRE.md#ref-ch21)**
-->

**[第 21 章《AI 如何支持 SRE》](21-how-ai-supports-sre.md#ref-ch21)**

<!-- English original
Provides a framework for transitioning from deterministic automation to probabilistic “SRE AI,” while ensuring autonomous agents safely manage large-scale system complexity.
-->

提供一个框架，说明如何从确定性自动化过渡到基于概率的「SRE AI」，让自主智能体能够安全地管理复杂的大规模系统。

<!-- English original
**[Chapter 22, “SRE in Diverse Environments”](22-SRE-in-Diverse-Environments.md#ref-ch22)**
-->

**[第 22 章《不同环境中的 SRE》](22-sre-in-diverse-environments.md#ref-ch22)**

<!-- English original
Offers pragmatic guides for solo SREs at startups and engineers navigating constrained, legacy, or heavily regulated environments.
-->

为初创公司里独自承担 SRE 工作的人，以及在资源受限、依赖遗留系统或受到严格监管的环境中工作的工程师提供实用指导。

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

建议管理者阅读以下资料。

<!-- English original
**[Chapter 1, “Introduction: Modeling What We Do and Why”](01-Introduction-Modeling-What-We-Do-and-Why.md#ref-ch01)**
-->

**[第 1 章《引言：如何描述我们的工作及其目的》](01-introduction-modeling-what-we-do-and-why.md#ref-ch01)**

<!-- English original
Serves as a structural roadmap to orient the reader to the landscape of SRE concepts covered in this book.
-->

梳理本书涉及的 SRE 概念，帮助读者了解各主题之间的关系。

<!-- English original
**[Chapter 2, “The Value of Reliability”](02-The-Value-of-Reliability.md#ref-ch02)**
-->

**[第 2 章《可靠性的价值》](02-the-value-of-reliability.md#ref-ch02)**

<!-- English original
Focuses on the business case for SRE, covering sublinear scaling, FinOps, and the financial/opportunity costs of unreliable systems.
-->

从业务角度说明为什么值得投入 SRE，并讨论次线性扩展、FinOps，以及系统不可靠带来的财务成本和机会成本。

<!-- English original
**[Chapter 4, “The Cultural Context of SRE”](04-The-Cultural-Context-of-SRE.md#ref-ch04)**
-->

**[第 4 章《SRE 的文化背景》](04-the-cultural-context-of-sre.md#ref-ch04)**

<!-- English original
Discusses some of the research behind adoption of SRE practices, in addition to psychological safety and how to foster a generative culture of learning and continuous improvement.
-->

介绍有关采用 SRE 实践的研究，讨论心理安全感，以及如何营造鼓励学习和持续改进的创生型文化。

<!-- English original
**[Chapter 5, “SRE Hiring, Training, and Career Management”](05-SRE-Hiring-Training-and-Career-Management.md#ref-ch05)**
-->

**[第 5 章《SRE 的招聘、培训与职业发展》](05-sre-hiring-training-and-career-management.md#ref-ch05)**

<!-- English original
Provides guidance for recruiting, creating hiring pipelines, building onboarding programs, and managing retention.
-->

介绍如何招募人才、建立招聘流程、设计入职培训计划并留住员工。

<!-- English original
**[Chapter 6, “Organizational Structures for SRE”](06-Organizational-Structures-for-SRE.md#ref-ch06)**
-->

**[第 6 章《SRE 的组织结构》](06-organizational-structures-for-sre.md#ref-ch06)**

<!-- English original
Explores the strategic design of teams (centralized versus decentralized), maturity matrices, and how scorecards can factor into governing SRE performance.
-->

探讨如何从战略层面设计集中式或分散式团队，如何使用成熟度矩阵，以及如何借助评分卡管理 SRE 绩效。

<!-- English original
**[Chapter 7, “SRE Engagement Models”](07-SRE-Engagement-Models.md#ref-ch07)**
-->

**[第 7 章《SRE 协作模式》](07-sre-engagement-models.md#ref-ch07)**

<!-- English original
Details the strategic frameworks for how SRE teams interface with product development and how to negotiate those operational boundaries.
-->

介绍 SRE 团队与产品开发团队协作的框架，以及双方如何协商运维职责的边界。

<!-- English original
**[Chapter 19, “SRE at the Tipping Point”](19-SRE-at-the-Tipping-Point.md#ref-ch19)**
-->

**[第 19 章《处于转折点的 SRE》](19-sre-at-the-tipping-point.md#ref-ch19)**

<!-- English original
Reflects on how AI is compressing the traditional software development lifecycle (SDLC) and what that means.
-->

探讨 AI 如何缩短传统的软件开发生命周期（SDLC），以及这一变化意味着什么。

<!-- English original
**[Chapter 21, “How AI Supports SRE”](21-How-AI-Supports-SRE.md#ref-ch21)**
-->

**[第 21 章《AI 如何支持 SRE》](21-how-ai-supports-sre.md#ref-ch21)**

<!-- English original
Presents a strategic vision for integrating AI into workflows, emphasizing maturity models, governance, and the organizational shift required for AI adoption.
-->

从战略角度介绍如何把 AI 融入工作流程，重点讨论成熟度模型、治理和采用 AI 所需的组织变革。

<!-- English original
**[Chapter 23, “Future of SRE”](23-Future-of-SRE.md#ref-ch23)**
-->

**[第 23 章《SRE 的未来》](23-future-of-sre.md#ref-ch23)**

<!-- English original
Examines industry-wide strategic shifts, such as “shifting down” to platforms, treating risk as a leading indicator, and the evolving role of SREs in the era of AI.
-->

探讨行业层面的战略变化，包括把基础设施和运维责任下沉到底层平台，把风险视为先行指标，以及 SRE 工程师的职责如何随 AI 时代的到来而变化。

<!-- English original
We’ve put thought into learning paths for each of these audiences—please visit [*https://sre.google*](https://sre.google) to see them.
-->

我们为这三类读者分别规划了学习路径，可到 [*https://sre.google*](https://sre.google) 查看。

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

本书使用以下排版约定。

<!-- English original
***Italic***
-->

***斜体***

<!-- English original
Indicates new terms, URLs, email addresses, filenames, and file extensions
-->

用于标示新术语、网址、电子邮件地址、文件名和文件扩展名。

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

用于排印代码清单，也用于在正文中标示变量名、函数名、数据库、数据类型、环境变量、语句和关键字等程序元素。

> **提示**
>
> 此处给出实用提示或建议。

> **说明**
>
> 此处提供一般性说明。

> **警告**
>
> 此处提醒读者留意风险或谨慎操作。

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

代码示例、练习等补充材料可在 [*https://sre.google*](https://sre.google) 下载。本书也依据「知识共享署名—非商业性使用—禁止演绎 4.0 国际公共许可协议」（CC BY-NC-ND 4.0）提供。

<!-- English original
If you have a technical question or a problem using the code examples, please email *support@oreilly.com*.
-->

如果对示例代码有技术疑问，或在使用中遇到问题，请发邮件至 *support@oreilly.com*。

<!-- English original
This book is here to help you get your job done. In general, if example code is offered with this book, you may use it in your programs and documentation. You do not need to contact us for permission unless you’re reproducing a significant portion of the code. For example, writing a program that uses several chunks of code from this book does not require permission. Selling or distributing examples from O’Reilly books does require permission. Answering a question by citing this book and quoting example code does not require permission. Incorporating a significant amount of example code from this book into your product’s documentation does require permission.
-->

本书旨在帮助你完成实际工作。一般来说，本书提供的示例代码可用于你的程序和文档。只有在复制其中相当一部分代码时，才需要联系我们取得许可。例如，在程序中使用本书的几段代码，无须取得许可。出售或分发 O’Reilly 图书中的示例，则需要取得许可。回答问题时引用本书及其中的示例代码，无须取得许可。在产品文档中纳入本书的大量示例代码，则需要取得许可。

<!-- English original
We appreciate, but generally do not require, attribution. An attribution usually includes the title, author, publisher, and ISBN. For example: “*Site Reliability Engineering*, 2nd ed., edited by Betsy Beyer, Chris Jones, Christof Leng, David Huska, Jennifer Petoff, and Niall Richard Murphy (O’Reilly). Copyright 2026 Google LLC and Niall Murphy, 979-8-341-60768-2.”
-->

我们欢迎读者注明出处，通常由读者自行决定。注明出处时，一般列出书名、作者、出版方和 ISBN，例如「《*站点可靠性工程*》第二版，Betsy Beyer、Chris Jones、Christof Leng、David Huska、Jennifer Petoff 和 Niall Richard Murphy 编，O’Reilly 出版。© 2026 Google LLC 和 Niall Murphy，ISBN 979-8-341-60768-2。」

<!-- English original
If you feel your use of code examples falls outside fair use or the permission given above, feel free to contact us at *permissions@oreilly.com*.
-->

如果你认为自己的用法超出了合理使用或上述许可的范围，欢迎发邮件至 *permissions@oreilly.com* 联系我们。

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

> **说明**
>
> 40 多年来，[O’Reilly Media](https://oreilly.com) 一直提供技术和商业培训、专业知识和见解，帮助企业取得成功。

<!-- English original
Our unique network of experts and innovators share their knowledge and expertise through books, articles, and our online learning platform. O’Reilly’s online learning platform gives you on-demand access to live training courses, in-depth learning paths, interactive coding environments, and a vast collection of text and video from O’Reilly and 200+ other publishers. For more information, visit [*https://oreilly.com*](https://oreilly.com).
-->

我们汇聚了众多专家和创新者，他们通过图书、文章和在线学习平台分享知识和经验。你可以按需使用 O’Reilly 在线学习平台的资源，包括直播培训课程、深入的学习路径、交互式编程环境，以及来自 O’Reilly 和其他 200 多家出版方的大量文字和视频资料。详情请访问 [*https://oreilly.com*](https://oreilly.com)。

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

有关本书的意见或问题，请联系出版方。

- O’Reilly Media, Inc.
- 141 Stony Circle, Suite 195
- Santa Rosa, CA 95401
- 800-889-8969（美国或加拿大）
- 707-827-7019（国际或当地）
- 707-829-0104（传真）
- *support@oreilly.com*
- [*https://oreilly.com/about/contact.html*](https://oreilly.com/about/contact.html)

<!-- English original
We have a web page for this book, where we list errata and any additional information. You can access this page at *[*https://oreil.ly/SRE-2e*](https://oreil.ly/SRE-2e)*.
-->

本书的勘误和补充信息见 [*https://oreil.ly/SRE-2e*](https://oreil.ly/SRE-2e)。

<!-- English original
For news and information about our books and courses, visit *[*https://oreilly.com*](https://oreilly.com)*.
-->

图书和课程的最新消息及详细信息见 [*https://oreilly.com*](https://oreilly.com)。

<!-- English original
Find us on LinkedIn: *[*https://linkedin.com/company/oreilly*](https://linkedin.com/company/oreilly)*.
-->

欢迎在 LinkedIn 关注我们，访问 [*https://linkedin.com/company/oreilly*](https://linkedin.com/company/oreilly)。

<!-- English original
Watch us on YouTube: *[*https://youtube.com/oreillymedia*](https://youtube.com/oreillymedia)*.
-->

也欢迎在 YouTube 观看我们的视频，访问 [*https://youtube.com/oreillymedia*](https://youtube.com/oreillymedia)。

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

本书得以面世，离不开作者、技术写作者和审阅者的不懈努力。Matt Zelesko、Kesh Subramanian 和 Jenn Petoff 在 Google 内部为本书提供了支持。他们对这个项目抱有信心，也相信分享大规模服务的运维经验有价值。这份支持对本书的出版至关重要。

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

各章已分别列出作者和技术写作者。我们也要感谢为各章提供意见、参与讨论和审阅的人。以下名单按章节顺序排列。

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

我们衷心感谢收到的细致而深入的外部反馈，审阅者包括 Daria Barteneva、David Blank-Edelman、Matt Brown、Shilpa Daga、Chris Devers、Noah Gift、David Hixson、Laura Nolan、John O’Connor、Matt Olson、Lipi Deepaakshi Patnaik、J. Paul Reed、Vishwesh Ravi Shrimali、Andrea Spadaccini、Todd Underwood 和 Jesse van Herk。也感谢 Randall Munroe 允许我们使用他的 xkcd 漫画《值得花这些时间吗？》。

<!-- English original
We would like to extend special thanks to Shylaja Nukala, who generously gave of the time of her technical writers and supported their necessary and valued efforts wholeheartedly. Henry Faulkner has been instrumental in making all the logistics of our working sessions magically “just work.” A big thanks to Amanda Corey for her timely and thoughtful review of large swaths of this book.
-->

特别感谢 Shylaja Nukala 慷慨地让团队里的技术写作者抽出时间参与本书，并全力支持这项不可或缺的工作。多亏 Henry Faulkner，我们每次工作会议的组织安排都像变魔术一样顺利。也诚挚感谢 Amanda Corey 及时审阅了本书的大量内容，并给出了细致的反馈。

<!-- English original
The editors would also like to personally thank the following people:
-->

编者们也想分别向以下人士致谢。

<!-- English original
*Betsy Beyer:* To Jenn and Kesh, for their incredible mentorship and on-the-ground support in getting this project over the line. To Polly, Trudy, Gregg, and Mary for always inspiring me to put my best foot forward. To Elliott, the Beyers, the Simpsons and Todds, and my grandparents for existential happiness.
-->

*Betsy Beyer*：感谢 Jenn 和 Kesh 一路悉心指导、亲自帮忙，让这个项目顺利完成。感谢 Polly、Trudy、Gregg 和 Mary 总是激励我尽力做到最好。感谢 Elliott、Beyer 一家、Simpson 一家、Todd 一家和我的祖父母，是你们让我由衷地感到幸福。

<!-- English original
*Chris Jones:* To everyone I’ve worked with and learnt from over the years. To Betsy, Christof, David, Jenn, and Niall, who made this project a joy. And to Sally, Sprout, and my family, for everything.
-->

*Chris Jones*：感谢多年来一起共事、让我有所学习的每一个人。感谢 Betsy、Christof、David、Jenn 和 Niall，让这个项目充满乐趣。还要感谢 Sally、Sprout 和我的家人，谢谢你们为我做的一切。

<!-- English original
*Christof Leng:* To my wife Vera and our sons Samson, Adam, and Joshua. You are my life. To my mother and siblings for helping me become who I am. To all the great people at Google I have worked with and who helped me learn and grow. To Betsy, Chris, David, Jenn, and Niall for letting me tag along. It’s an incredible honor.
-->

*Christof Leng*：感谢我的妻子 Vera，以及我们的儿子 Samson、Adam 和 Joshua。你们是我的生命。感谢母亲和兄弟姐妹，是你们成就了今天的我。感谢在 Google 共事过的许多优秀同事，你们帮助我学习和成长。也感谢 Betsy、Chris、David、Jenn 和 Niall 让我加入。这是莫大的荣幸。

<!-- English original
*David Huska:* To my parents. To all the engineers whose imagination and reason I stand on every day. To my coauthors, whose experience and skill made this book a reality. And to anyone who’s ever learned they were on-call for a service by receiving a page for it.
-->

*David Huska*：感谢我的父母。感谢所有工程师，我每天的工作都受益于你们的想象力和判断力。感谢各位合作者，是你们的经验和本领让这本书成为现实。也向每一位收到某项服务的告警才知道自己在为它值班的人致意。

<!-- English original
*Jennifer Petoff:* To Betsy—who knew that the SRE Book would be the start of a decade of collaboration and friendship? To Niall, for bringing me on board to program manage his passion project to write a book about SRE—which became the coolest thing that I worked on in almost two decades at Google. So grateful that we got to get the band back together (and even added a couple of new members!) to write this second edition. To my husband Scott, for being so supportive of all my SRE-fueled adventures and for coming along for the ride.
-->

*Jennifer Petoff*：感谢 Betsy。谁能想到，第一本 SRE 书竟开启了我们十年的合作与友谊？感谢 Niall 邀请我加入，负责统筹他一直想做的事，也就是写一本 SRE 的书。那成了我在 Google 工作近 20 年里做过最酷的事。很感激我们能召回老班底，还添了几位新成员，一起写出第二版。谢谢我的丈夫 Scott，一直支持我在 SRE 路上的种种冒险，也一路陪我走来。

<!-- English original
*Niall Richard Murphy:* To Léan, Oisín, and Fiachra, the reasons I do all this. To Kay, forever and endlessly. To the Grays (yes, all of you). To Paul, in a sun-dappled glade. To Todd, without artifice. To Cian, amiably and lovably intransigent. To this weird thing, whatever it is, that I do, that I’d previously never heard of and I’m still not quite sure I understand, but that remains fascinating 20 years on. To the elegiac future.
-->

*Niall Richard Murphy*：献给 Léan、Oisín 和 Fiachra，你们是我做这一切的理由。献给 Kay，直到永远。献给 Gray 一家（没错，你们每个人）。献给 Paul，在阳光斑驳的林间空地。献给 Todd，毫无矫饰地。献给 Cian，友善可爱，又固执得很。也献给我做的这件怪事，无论它究竟是什么。我从前从没听说过它，现在也说不准自己是否真的懂它，可二十年过去了，它依然让我着迷。献给那带着一丝哀愁的未来。

<!-- English original
## Notes
-->

## 注释

<!-- English original
<a id="ref-id995"></a>
<sup>[1](#ref-id995-marker)</sup> But see [Chapter 19](19-SRE-at-the-Tipping-Point.md#ref-ch19) for some thoughts!
-->

<a id="ref-id995"></a>
<sup>[1](#ref-id995-marker)</sup> 不过，[第 19 章](19-sre-at-the-tipping-point.md#ref-ch19)还是谈了一些这方面的想法。

<!-- English original
---

[← Previous](00-07-Foreword.md) · [Contents](00-00-Contents.md) · [Next →](01-00-Part-I-SRE-in-Context.md)
-->
