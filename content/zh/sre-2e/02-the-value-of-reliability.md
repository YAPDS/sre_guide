{
  "title": "第 2 章　可靠性的价值",
  "heading": "第 2 章　可靠性的价值",
  "weight": 10,
  "translationKey": "sre-2e/02-the-value-of-reliability",
  "original": false,
  "math": false,
  "previous": "01-introduction-modeling-what-we-do-and-why",
  "following": "03-trends-in-production"
}

> **机器翻译**：本页为机器翻译初稿，部分内容已校订。 [参与人工审校](https://github.com/YAPDS/sre_guide/issues/10)

<!-- English original
# Chapter 2. The Value of Reliability
-->


<!-- English original
<a id="ref-ch02"></a>
-->

<a id="ref-ch02"></a>

<!-- English original
*By Ben McCormack, Brian Kudzia, David Huska, and Jose Andrade<br> with Garrett Holthaus*
-->

*作者：Ben McCormack、Brian Kudzia、David Huska、Jose Andrade<br>协作者：Garrett Holthaus*

<!-- English original
The smooth and consistent operation of technology services isn’t discretionary; it’s a critical factor for business success. This chapter discusses Site Reliability Engineering from a perspective that often isn’t considered: as a business *investment* for the organization. While there are certainly business costs associated with implementing SRE, the measurable return on that investment can be substantial. We’ll examine how SRE principles—such as managing risk, setting service performance goals, reducing repetitive tasks, improving system visibility, and automating processes—not only prevent expensive service disruptions but also drive efficiency and foster innovation throughout the organization.
-->

技术服务的顺利和一贯运作并不是自由裁量的；它是商业成功的关键因素。本章从经常不考虑的视角讨论站点可靠性工程：作为该组织的业务*投资*。虽然执行 SRE 肯定有商业成本，但这种投资的可衡量收益可能很大。我们将审查 SRE 原则——例如管理风险、确定服务业绩目标、减少重复性任务、提高系统的能见度和自动化过程——如何不仅防止昂贵的服务中断，而且还推动整个组织的效率并促进创新。

<!-- English original
<a id="sec-1"></a>
-->

<a id="sec-1"></a>

<!-- English original
## Why SRE Is Right for Google
-->

## 为什么 SRE 适合 Google

<!-- English original
Traditionally, engineering <a id="ref-gogl_sreappr"></a>teams were organized by separating software development from operations. This usually resulted in suboptimal outcomes because there was poor alignment between operational and software teams to balance stability and feature velocity. This organizational structure led to code being “thrown over the wall” and both teams blaming each other when failures occurred. Additionally, operations teams often fell into the trap of having humans doing repetitive tasks over and over again, which is both unrewarding for the individuals and inefficient for the business.
-->

传统上，工程<a id="ref-gogl_sreappr"></a>团队是通过将软件开发与操作分离来组织的。这通常导致结果不理想，因为业务团队和软件团队之间没有很好地协调，难以平衡稳定性和特性速度。这种组织结构导致“把守则扔到墙上”，在出现失败时，两个团队相互指责。此外，各行动团队往往陷入让人类反复重复执行任务的陷阱，这不仅对个人没有回报，而且对企业效率低下。

<!-- English original
Over the past two decades, practices like DevOps and SRE have emerged to improve this situation. We believe these are superior approaches to developing and running systems compared to traditional operations teams.
-->

在过去二十年中，出现了 DevOps 和 SRE 等做法来改善这种情况。我们认为，这些是比传统行动队更完善的开发和运行系统方法。

<!-- English original
At Google—a company rooted in a strong engineering culture—we view the challenge of running systems at scale through a software-first lens. Solving large-scale operational challenges with engineering rigor and automation is central to our philosophy.
-->

在 Google 这个植根于强大工程文化的公司，我们通过软件第一镜头来看待大规模运行系统的挑战。解决工程精密和自动化的大规模操作挑战，是我们哲学的核心。

<!-- English original
It’s worth acknowledging that not every system at Google is under the management of an SRE team; some are run and managed by the Software Engineering (SWE) teams (see [Chapter 7](07-SRE-Engagement-Models.md#ref-ch07)). When it comes to mission-critical services, however, we use an SRE approach. We’ll return to how and why SRE is right for Google throughout this book, but to sum it up succinctly, it is because SRE treats operational management as a software problem rather than a human one. Historically, managing growth meant hiring more people to handle an ever-growing list of manual, repetitive tasks. SRE recognizes that the engineering of reliability, availability, and scalability at scale is a distinct specialization, which, when done well, allows the organization to move past these limitations.
-->

值得承认的是，并非每个系统 Google 都由一个 SRE 个团队管理；有些则由软件工程（SWE）团队管理（见[第 7 章](07-sre-engagement-models.md#ref-ch07)）。然而，在涉及关键任务服务时，我们采用 SRE 办法。将回到如何和为什么 SRE 正确，对 Google 这本书的全文，但简洁地总结一下，这是因为 SRE 将操作管理视为软件问题，而不是人的问题。历史上，管理增长意味着雇用更多的人来处理越来越多的重复的手工任务。SRE 认识到可靠性工程可用性，规模可扩展性是一个独特的专业，一旦做得好，组织就可以越过这些限制。

<!-- English original
Furthermore, SRE provides a rewarding career path for engineers interested in reliability and scalability. Its focus on software engineering naturally leads to a high level of automation by software rather than humans needing to manually intervene. This fosters deep expertise in systems design and helps engineers understand how to optimize large-scale systems and their architecture. While other approaches leave individual teams to “self-select” less toil, which can lead to burned-out software teams, SRE specifically recognizes, measures, and manages toil (see [Chapter 13](13-Automation-and-Tooling.md#ref-ch13)). (SRE defines <a id="ref-id1071"></a>toil as work that is manual, repetitive, automatable, tactical, and often having limited enduring value—put simply, it’s work that is unrewarding for humans and better served by a software-based solution.)
-->

此外，SRE 为对可靠性和可伸缩性感兴趣的工程师提供了一条值得奖励的职业生涯道路。其专注于软件工程自然会导致软件而不是人类高度自动化，需要人工干预。这培养了系统设计的深层专业知识，帮助工程师了解如何优化大型系统及其架构。虽然其他办法让个别团队 " 自选 " 较少，而琐务则会导致软件团队被烧毁，SRE 则具体承认、衡量和管理琐务（见[第 13 章](13-automation-and-tooling.md#ref-ch13)）。（SRE 将<a id="ref-id1071"></a> 琐务定义为手动、重复、可自动、战术性的工作，而且往往具有有限的持久价值 -- -- 产出简单而言，是对人类不给予报酬的工作，而软件解决方案则能更好地服务。）

<!-- English original
Optimization is another key reason why SRE is such a strong part of the organizational strategy at Google. SRE has allowed us to centralize key operational functions and standardize tools across teams. This shared foundation promotes efficiency and enables all teams to benefit from best practices developed and <a id="ref-id1072"></a>refined by other SRE teams.

> **Note**
>
> To learn more about SRE’s role in the design, deployment, and maintenance of critical large-scale systems, listen to the [DNS](https://sre.google/prodcast/#season3-episode8) or [Maglev](https://sre.google/prodcast/#season3-episode10) episodes of *Prodcast*, Google’s SRE Podcast.
-->

优化是 SRE 成为 Google 组织战略的有力组成部分的另一个关键原因。SRE 使我们能够集中关键业务职能，并使各团队的工具标准化。这个共同的基础可以提高效率，使所有团队都能受益于其他 SRE 团队制定和完善的最佳做法<a id="ref-id1072"></a>。

> **注意**
>
> 为了更多地了解 SRE 在设计，部署，以及关键大型系统维护中的作用，聆听*播客（ 播客）*，Google 的 SRE Podcast 的[DNS](https://sre.google/prodcast/#season3-episode8)或[马格廖夫](https://sre.google/prodcast/#season3-episode10)剧集。

<!-- English original
<a id="sec-2"></a>
-->

<a id="sec-2"></a>

<!-- English original
## The Value of SRE
-->

## SRE 的价值

<!-- English original
Adopting SRE as an <a id="ref-sre_val"></a>approach for the ongoing management of technical environments is a large commitment. For many organizations, it requires changing how work is done, which leads to changes to team structures and practices. Before undertaking such a large shift, it’s important to consider the diverse stakeholders you’ll need to engage with and to clearly understand the value of SRE. These stakeholders range from your customers to your chief financial officer (CFO) and include all of the other internal teams that interface with reliability-focused teams (see also [Chapter 7](07-SRE-Engagement-Models.md#ref-ch07)).
-->

采用 SRE 作为<a id="ref-sre_val"></a>方法，持续管理技术环境是一项重大承诺。对许多组织来说，这要求改变工作方式，从而导致改变团队的结构和做法。需要与不同族群利益相关方进行接触，并明确理解 SRE 的价值。这些利益相关方从你的客户到你的首席财务官（CFO），包括所有其他与可靠性重点团队接触的内部团队（另见[第 7 章](07-sre-engagement-models.md#ref-ch07).）。

<!-- English original
SRE’s engineering-driven approach and focus on efficiency enable organizations to scale services and their supporting operations such that costs grow more slowly than the services themselves. We call this<a id="ref-id1073"></a> a *sublinear scaling* model. Teams begin to adopt core SRE tactics, such as protecting error budgets, which often leads to an intrinsic regulation of service reliability rather than one imposed from outside the team. Over time, this helps reduce operational toil, which frees up time to work on the next big objective. As teams learn and mature, this can reduce people management toil as well. Leadership and engineering can then spend less time dealing with recurring issues that arise from repetitive work and instead focus on more valuable tasks to move the organization forward.
-->

SRE 的工程驱动办法和注重效率使各组织能够扩大服务及其支助业务的规模，从而使成本的增长比服务本身慢。我们称这<a id="ref-id1073"></a>为*子线性缩放*型号。团队开始采用核心 SRE 战术，例如保护错误预算，这往往导致服务可靠性的内在规范，而不是团队外强加的规范。随着时间的推移，这有助于减少运行中的琐务，它腾出时间来完成下一个大目标。随着团队的学习和成熟，这也能够减少人员管理琐务。领导才能和工程人员可以减少处理重复工作引起的反复出现问题的时间，而应集中精力执行更有价值的任务，推动本组织向前发展。

<!-- English original
Let’s dig a bit deeper <a id="ref-id1074"></a>into the key differences between a classic ops team and SRE. An ops team is generally incentivized primarily by stability, often at the expense of change velocity. SREs, on the other hand, use error budgets to balance reliability with feature investments, aligning both SRE and development teams on common goals. SREs own product success and help break down the proverbial walls that might exist between traditional business, operations, and development teams. While ops teams historically focused on the sysadmin skill set, SREs are additionally software engineers who apply engineering principles to operational problems. This tends to lead to strong collaborative relationships between SRE and development teams, with shared ownership and mutual goals.
-->

让我们更深入地挖掘<a id="ref-id1074"></a> 一个经典的作战团队和 SRE 之间的关键区别。行动组一般主要依靠稳定性来激励，往往以牺牲变化速度为代价。另一方面，SRE 则使用错误预算来平衡可靠性与特色投资，使 SRE 和开发团队都配合到共同目标上。SRE 拥有产品成功，帮助打破传统商业、业务和发展团队之间可能存在的谚语墙。虽然各行动组历史上都专注于赛季敏技能集，但 SRE 还是另外的软件工程师，他们将工程原理应用于操作问题。这往往导致 SRE 与发展团队之间形成强有力的合作关系，并有共同的自主权和共同的目标。

<!-- English original
In the remainder of this chapter, we’ll discuss how the value realized by SRE accrues to the different stakeholders within an organization, and how this value tends to differ between organizations at different stages of development.
-->

在本章的其余部分，我们将讨论 SRE 实现的价值如何累积到一个组织内不同的利益相关方，以及这一价值如何在处于不同发展阶段的各组织之间趋向于不同。

<!-- English original
<a id="sec-3"></a>
-->

<a id="sec-3"></a>

<!-- English original
### To Customers
-->

### 对客户的价值

<!-- English original
Customers <a id="ref-cust_sre_valto"></a>want a system that is not just reliable to use but that evolves and is updated to meet their current and future needs. The key SRE principles of *embracing risk* while *balancing risk against business objectives* provide a mature approach to managing these often conflicting needs.
-->

客户<a id="ref-cust_sre_valto"></a>希望有一个不仅可靠而且不断发展并更新的系统，以满足其当前和未来的需求。*承担风险*的关键 SRE 原则，而*平衡风险与业务目标*则为管理这些经常相互冲突的需求提供了成熟的方法。

<!-- English original
As engineers, we can sometimes get lost in exact definitions: Is this a service level agreement (SLA) or a service level objective (SLO)? Do we operate primarily with SRE or DevOps principles?
-->

作为工程师，我们有时会迷失在准确的定义中：这是服务等级协议（SLA）还是服务等级目标（SLO）？我们主要以 SRE 或 DevOps 原则运作？

<!-- English original
While defining the specifics is helpful, it sometimes distracts us from the most important thing for any team responsible for running and delivering a production service: providing a service to others. It is in this capacity that SRE can play an integral role in balancing the features your users want with system stability.

> **Focus on the User and All Else Will Follow**
>
> In 2001, three years after being incorporated, Google was going through hypergrowth. Larry Page and Sergey Brin wrote an engineering-first rulebook to anchor the company’s culture and guide decisions during the intense organizational scaling. The following was, and still is, rule number 1:
>
> > Since the beginning, we’ve focused on providing the best user experience possible. Whether we’re designing a new internet browser or a new tweak to the look of the homepage, *we take great care to ensure that they will ultimately serve you*, rather than our own internal goal or bottom line. Our homepage interface is clear and simple, and pages load instantly. Placement in search results is never sold to anyone, and advertising is not only clearly marked as such, it offers relevant content and is not distracting. And when we build new tools and applications, we believe they should work so well you don’t have to consider how they might have been designed differently.
> >
> > Google, [“Ten Things We Know to Be True”](https://oreil.ly/i_RL9) (emphasis added)
-->

虽然定义具体内容有帮助，但有时它会分散我们对负责运行和提供生产服务的任何团队最重要的事情的注意力：向其他人提供服务。SRE 正是以此身份在平衡用户想要的特性与系统稳定性方面起到不可或缺的作用。

> **关注用户和所有其它的意志**
>
> 2001 年，Google 成立三年，正经历高速增长。Larry Page 和 Sergey Brin 写下了一套以工程为先的准则，为公司文化奠定基础，也为组织迅速扩张时的决策提供指引。下面这条当时是第一条，现在也是：
>
> > 一开始我们一直专注于提供尽可能最好的用户体验。无论是设计新的互联网浏览器，还是在网页*我们非常小心地确保他们最终会为你服务*的外观上，我们的主页界面清晰而简单，页面即时加载。搜索结果的放置从未出售给任何人，广告不仅有明显的标识，而且还提供了相关内容，而且不会分散注意力。并且当我们建造新的工具与应用，我们认为它们应该如此有效，
> >
> > Google，[“我们所知道的十件事是真实的”](https://oreil.ly/i_RL9)（着重号为后加）

<!-- English original
Meeting this goal starts with the availability of an application or service—if an application is unavailable, then it is not able to perform its function and is not serving its customers or users. Other qualities of a reliable service, such as operating quickly and correctly, likewise affect users’ perception of value.
-->

实现这一目标始于应用程序或服务的可用性——如果应用程序没有，则无法发挥其功能，并且不能为客户或用户服务。可靠服务的其他品质，如快速和正确运行，同样影响到用户对价值的看法。

<!-- English original
This means the reliability of the service is not an optional feature or a cost to be reduced as much as possible. Reliability is a critical feature and should be treated as such. It doesn’t matter what other features or capabilities your product has: when the system is down, users can’t use them! Broadly speaking, reliability is the core feature that everything is built upon.
-->

这意味着服务的可靠性不是可选特征，也不是尽可能降低成本。可靠性是一个关键特征，应作为关键特征对待。系统崩溃后用户无法使用这些功能。广义上，可靠性是一切事物所立足的核心特征。

<!-- English original
Running a reliable system should never be confused with trying to achieve 100% uptime, which is almost always the wrong target. A key function of SRE is to define and deliver an appropriate level of reliability for each system. Extreme reliability comes at a cost: maximizing stability limits how fast new features can be developed and how quickly products can be delivered to users. It also dramatically increases their cost, which in turn reduces the number of features a team can afford to offer. SRE seeks to balance the risk of poor reliability with the goals of rapid innovation and efficient service operations, so that users’ overall happiness—with features, service, and performance—is optimized.
-->

运行一个可靠的系统绝不应该与试图实现 100%的上升时间混淆起来，这几乎总是错误的目标。SRE 的一个关键功能是定义和提供每个系统的适当程度的可靠性。极端可靠性带来代价：最大限度地稳定限制了开发新特性的速度，限制了产品能够如何快速交付给用户。也大大增加了他们的费用，反过来又减少了一个团队能够提供的特点的数量。SRE 力求在可靠性差的风险与快速创新和高效服务运作的目标之间取得平衡，使用户整体幸福——具有特征、服务和性能——得到优化。

<!-- English original
The customers of established businesses typically have expectations about the reliability of the services they offer. Even without having a specific SLO in mind, customers generally expect services to be available when needed and to operate smoothly and correctly. When they don’t, it results in measurable dissatisfaction reflected by instruments like Customer Satisfaction (CSAT) and Net Promoter Scores, and of course customer spend. All the SRE practices outlined in this book will support the high reliability expected by customers, and because they’re so important, we’ve dedicated an entire chapter ([Chapter 8](08-Service-Level-Objectives.md#ref-ch08)) to SLOs. There, we cover how to define good SLOs to identify and quantify customer <a id="ref-id1076"></a>expectations and make them central to the engineering process.
-->

已建立企业的客户通常对其提供的服务的可靠性抱有期望。即使没有考虑到具体的 SLO，客户一般期望在需要时能够提供服务，并且能够顺利和正确地运作。消费者满意（CSAT）和净促进者得分，当然还有顾客花费，这本书中概述的所有 SRE 做法将支持顾客所期望的高可靠性，而且由于它们如此重要，我们用整整一章（[第 8 章](08-service-level-objectives.md#ref-ch08)）来表示 SLO。在那里，我们谈到如何定义良好的 SLO，以识别和量化客户<a id="ref-id1076"></a>的期望，并使之成为工程过程的核心。

<!-- English original
<a id="sec-4"></a>
-->

<a id="sec-4"></a>

<!-- English original
### To the CFO
-->

### 对首席财务官的价值

<!-- English original
Cost within a<a id="ref-id1077"></a> business is a carefully managed and controlled activity. In a growing business, the CFO aims to increase expenses at a slower rate than top-line revenue. In a steady-state business, the focus shifts to optimizing cost over time.
-->

<a id="ref-id1077"></a> 业务内部的成本是一项经过认真管理和控制的活动。在日益壮大的事业中，CFO 旨在以比上线收入更慢的速度增加支出。在稳态的经营中，重点转移到随着时间的推移优化成本。

<!-- English original
Central to SRE philosophy is that machines are fast and inexpensive, while people are slower but far more valuable because of their creativity and problem-solving abilities. SRE’s focus on automating repetitive manual tasks and streamlining tools and processes is key to supporting scale far in excess of the cost of achieving it—that is, sublinear scaling.
-->

SRE 哲学的核心是机器速度快，价格低廉，而人们由于创造力和解决问题的能力而速度慢得多，但价值远大。SRE 注重使重复的手工任务自动化，精简工具和流程，是支持规模的关键，远远超出完成规模的成本——即线下规模。

<!-- English original
Software is one of the most powerful financial leverage tools we have. Code that is well designed, maintained, and deployed can be run again and again with minimal incremental cost. The key SRE principles of *eliminating toil* and *automation* reduce the cost to run and manage technical systems. Used correctly, this delivers strategic financial value to organizations by enabling sublinear scaling, which is crucial for any business wishing to grow sustainably.
-->

软件是我们最强大的金融杠杆工具之一。设计良好、维护良好、部署良好的守则可以以最低的增量成本反复运行。*消除 琐务*和*自动化*的关键 SRE 原则降低了技术系统的运行和管理成本。正确使用这种方法，通过使分线规模化，为各组织带来战略财政价值，这对于任何希望可持续增长的企业都至关重要。

<!-- English original
The centralization of SRE services at Google has also allowed all teams to benefit from improvements in services used by multiple applications. Load balancing is a great example of this, with the vast majority of Google services that people know and use—Search, Maps, YouTube, etc.—all benefiting from a single global Load Balancing platform that is run and managed by SRE. To put it simply, efficiency gains are shared by everyone.
-->

SRE 服务集中到 Google 也使得所有团队都能从多应用程序使用的服务的改进中获益。负载均衡就是这方面的一个伟大例子，人们所知道和使用的大多数 Google 服务——搜索，地图，YouTube 等——都受益于 SRE 运行和管理的单一全球负载均衡平台。简单地说，效率提高是每个人的共同利益。

<!-- English original
<a id="sec-5"></a>
-->

<a id="sec-5"></a>

<!-- English original
### To Other Internal Technical Teams
-->

### 对其他内部技术团队的价值

<!-- English original
SRE teams don’t <a id="ref-inttechtms_sre_valto"></a>function in isolation within an organization; they partner with many other teams, including product, security, customer service, and more (see [Chapter 7](07-SRE-Engagement-Models.md#ref-ch07)).
-->

SRE 团队并不是在组织内孤立地运作<a id="ref-inttechtms_sre_valto"></a>；他们与许多其他团队合作，包括产品，安全，客户服务等（见[第 7 章](07-sre-engagement-models.md#ref-ch07) ）。

<!-- English original
The implementation of objective measures of success, such as SLOs, can better align product development and infrastructure teams. SRE often works with product owners to turn business goals into explicit reliability objectives, advising on the risks and viability of different options when balancing requirements and trade-offs. The [DevOps Research and Assessment (DORA) report from 2021](https://oreil.ly/CieQT) found evidence that “teams who excel at modern operational practices are 1.4 times more likely to report greater software delivery and operational (SDO) performance, and 1.8 times more likely to report better business outcomes.”<sup><a id="ref-id1078-marker"></a>[1](#ref-id1078)</sup>
-->

执行 SLO 等客观的成功衡量标准，可以更好地使产品开发和基础设施团队保持一致。SRE 经常与产品所有人合作，将业务目标转化为明确的可靠性目标，在平衡要求和权衡时，就不同选择的风险和可行性提供咨询。电话[DevOps 2021 年研究与评估（DORA）报告](https://oreil.ly/CieQT)发现有证据表明，“在现代业务做法方面表现突出的团队报告软件交付和操作的可能性比报告增加 1.4 倍（第 2 段）。SDO 业绩，以及报告更好的业务成果的可能性为 1.8 倍。”<sup><a id="ref-id1078-marker"></a>[1](#ref-id1078)</sup>

<!-- English original
With enhanced communication, organizations can better understand business objectives and provide more realistic and achievable outcomes. This can not only lead to faster velocity, which keeps your developers happy, but also help establish better alignment with your business goals and—ultimately—increase customer happiness. It can also reduce risk and outage severity, which keeps your operators happy. In turn, achieving your reliability goals and desired outcomes helps shape the business and keep it on track. You can think of SRE as a way to unite your entire organization on the principle of reliability.
-->

通过加强沟通，各组织可以更好地了解业务目标，提供更现实和更可实现的成果。这不仅可以导致更快的速度，让你的开发者们快乐，并且有助于建立更好的与您的商业目标的配合，也可以降低风险和服务中断严重性，这可以令操作员高兴。反过来，实现你的可靠性目标和预期结果，有助于塑造企业，使其走上正轨。你可以把 SRE 看作是一个在可靠性原则上统一整个组织的方法。

<!-- English original
Better communication and a clearer focus on production outcomes can lead to gains in efficiency and efficacy. SRE provides deep production expertise—more than development teams would reasonably be able to build up—which helps make those teams more successful. They don’t need to worry so much about production and how to hit their reliability targets, which reduces cognitive load and allows them to use their time more effectively. Having<a id="ref-id1079"></a> more room to focus on business logic allows them to deliver higher-quality products and meet more rigorous standards with less toil.
-->

更好的沟通和更明确地注重生产成果，可提高效率和效力。SRE 提供深入的生产专门知识——比开发团队能够合理建立起来的还要多——这有助于这些团队更成功。也不必担心生产如何能达到可靠性目标，<a id="ref-id1079"></a>拥有更多关注商业逻辑的空间，让他们能够提供质量更高的产品，并满足更严格的标准，而琐务更少。

<!-- English original
<a id="sec-6"></a>
-->

<a id="sec-6"></a>

<!-- English original
### To Organizational Culture
-->

### 对组织文化的价值

<!-- English original
One of the most<a id="ref-orgcultr_sre_valto"></a> important components of SRE is its culture, which exists within the broader organizational culture. SRE culture tends to influence that broader culture positively along measures such as how people perform at their jobs and the tenure employees have at the organization (see [Chapter 4](04-The-Cultural-Context-of-SRE.md#ref-ch04)).
-->

SRE 最重要的<a id="ref-orgcultr_sre_valto"></a>组成部分之一是其文化，这种文化存在于更广泛的组织文化中。SRE 文化倾向于通过人们如何在自己的工作上表现以及雇员在组织中的任期等措施，对更广泛的文化产生积极影响（见[第 4 章](04-the-cultural-context-of-sre.md#ref-ch04)）。

<!-- English original
The decision to implement SRE in an organization *will* influence the overall culture. Certain components of SRE practice, such as emergency response, observability, change management, capacity planning, and cross-team alignment, might be new to the organization. And the influence extends beyond engineering. For example, it’s important for sales and marketing to communicate when planned campaigns may impact the number of users, as significantly increased utilization often requires additional compute power.
-->

在一个组织中执行 SRE 的决定*将*影响整个文化。SRE 实践的某些组成部分，如应急，可观测性，改革管理，容量规划，跨团队协调，对于组织来说可能是新的。而影响则超越了工程。例如，在计划开展的运动可能影响用户人数时，销售和营销必须进行沟通，因为大大提高利用率往往需要额外的计算能力。

<!-- English original
Creating an environment where psychological safety is prioritized is required to implement SRE properly. For example, holding blameless retrospectives will empower team members to learn from incidents so the next time something similar arises, they can fix the issue before it becomes a major problem. This mindset will bring benefits to the organization, and over time, the reliability of the systems will improve. However, those decisions cannot be made without full leadership buy-in.
-->

创造将心理安全感列为优先事项的环境，以正确执行 SRE。例如，举行无责的回顾会使团队成员能够从事件中吸取教训，因此，一旦出现类似情况，他们就可以在问题成为重大问题之前解决问题。这种心态将给本组织带来好处，随着时间的推移，系统的可靠性将得到改善。然而，如果没有领导层的完全支持，这些决定是不能作出的。

<!-- English original
An assessment of the existing organizational culture can be helpful when deciding to implement SRE—especially if approached with an open mind and excitement about the opportunities. Once implemented, the culture of SRE will continue to bring benefits in the form of improved communication, faster decision making, clear rules, and improved reliability of systems, which is the main goal overall.
-->

对现有组织文化的评估在决定实施 SRE 时会有所帮助，特别是如果以开放的心态和对机会的兴奋态度对待的话。SRE 文化一旦实施，将继续带来改善沟通，更快决策，明确规则，提高系统可靠性等好处，这是总体的主要目标。

<!-- English original
Leaders who understand the value of SRE, are supportive of engineering decisions based on data, and are able to influence teams not directly under their control are essential for the successful implementation and maintenance of a<a id="ref-id1080"></a> culture of reliability.
-->

了解 SRE 的价值，支持基于数据的工程决策，并能影响不受其直接控制的团队的领导人，对于成功实施和维持<a id="ref-id1080"></a>的可靠性文化至关重要。

<!-- English original
<a id="sec-7"></a>
-->

<a id="sec-7"></a>

<!-- English original
### To Business Growth
-->

### 对业务增长的价值

<!-- English original
SRE directly <a id="ref-id1081"></a>contributes to business growth by ensuring the reliability of revenue-generating services. Scalable systems and agile operations are essential to supporting rapid business growth even in unexpected or extraordinary circumstances. Consider the example of Google Meet during the COVID-19 pandemic. Video conferencing became a vital tool to help users work and stay connected. The volume of video calls handled by Meet exploded during the early stages of the lockdown. The resulting increase in needed resources was unplanned, but Google was able to accommodate its users thanks in large part to the reliability strategy that underlies its products. This was a big win for both Google and users of Meet, and it illustrates that a ready reliability strategy makes it possible to enhance critical time-to-market efforts through accelerated development and deployment processes. This can be a significant competitive advantage (see [“Case Study: Throwing the Plan out the Window (Google Meet During COVID-19)”](15-Capacity-Planning.md#ref-ch15_case_study_throwing_the_plan_out_the_window_google_meet_during_covid_19)).
-->

SRE 直接通过确保创收服务的可靠性，<a id="ref-id1081"></a>为商业增长做出贡献。即使在意外或非常情况下，可扩展系统和灵活操作对于支持快速商业增长也是必不可少的。请考虑 Google 在 COVID-19 大流行期间的“见一见一”。视频会议成为帮助用户工作和保持连接的重要工具。Met 处理的视频通话量在封锁初期爆炸。由此增加的所需资源是计划外的，但 Google 在很大程度上得益于其产品所依据的可靠性战略，能够容纳用户。这对 Google 和 Met 用户来说都是一个大赢家，它表明，随时可采取的可靠性战略能够通过加速发展和部署进程加强关键的时间到市场努力。这可成为重大的竞争优势（见[“案例研究：将计划抛出窗口（Google 在 COVID-19 期间见面）”](15-capacity-planning.md#ref-ch15_case_study_throwing_the_plan_out_the_window_google_meet_during_covid_19) .）。

<!-- English original
This example illustrates SRE’s core value: ensuring critical systems remain reliable and usable, even under pressure. For customer-facing services, success can be measured in happy customers who continue to use and even recommend the service. For internal applications that might not directly generate revenue, reliability is still crucial if the service is essential to core business operations.
-->

这个例子说明了 SRE 的核心价值：确保关键系统仍然可靠和可用，即使在压力下也是如此。对于客户服务，成功可以衡量在继续使用甚至推荐服务的快乐客户身上。对于可能无法直接产生收入的内部应用来说，如果服务是核心业务业务所必不可少的，那么可靠性仍然至关重要。

<!-- English original
SRE’s reliability targets are directly correlated to the expectations of users. Therefore, it’s important to understand the cost of not meeting these expectations in terms of lost revenue, reputation, etc. Having a firm understanding of users’ expectations allows SREs to put the correct amount of effort into assuring the reliability of the system, and it can also be used as a data point for SRE to prove its own value. Defining SLOs will help your teams translate these system expectations into meaningful workflows (see [Chapter 8](08-Service-Level-Objectives.md#ref-ch08)).
-->

SRE 的可靠性目标与用户的期望直接相关。因此，重要的是要了解在收入损失、声誉等方面未能达到这些期望的代价。深入了解用户的期望，SRE 就可以将正确的努力投入到确保系统可靠性上，它也可以作为 SRE 证明自身价值的数据点。定义 SLO 将帮助您的团队将这些系统期望转化为有意义的工作流程（见 [第 8 章](08-service-level-objectives.md#ref-ch08) ）。

<!-- English original
<a id="sec-8"></a>
-->

<a id="sec-8"></a>

<!-- English original
### Within the SRE Team
-->

### 对 SRE 团队自身的价值

<!-- English original
One of the most <a id="ref-id1082"></a><a id="ref-id1083"></a>important things to consider is the impact that poor service quality has on employee and team morale. Being woken up in the middle of the night for the third time in a week is not fun for anyone; it has a real human impact on both individuals and teams. In SRE culture, people are considered the most important resource. When systems fail, the burden of remedying the problem falls on a small set of employees. Having to manually restart a process for the tenth time this week is another simple example of toil that can be a significant drain on a team. An important part of SRE is measuring and quantifying toil. Once identified, a significant portion of an SRE’s time is spent automating it away (as mentioned previously, at Google, we aim to dedicate *at least* 50% of SRE time to engineering work; for more details, see [“On-Call Considerations”](06-Organizational-Structures-for-SRE.md#ref-ch06_on_call_considerations)). Reducing toil reduces overhead and repeated mistakes and improves team culture, leading to less burnout, better morale, and higher productivity (see [Chapter 4](04-The-Cultural-Context-of-SRE.md#ref-ch04)).
-->

需要考虑的<a id="ref-id1082"></a> <a id="ref-id1083"></a>最重要的一件事是服务质量差对员工和团队士气的影响。一周内第三次半夜醒来，对任何人都不好玩；这对个人和团队都产生了真正的人的影响。在 SRE 文化中，人们被认为是最重要的资源。当系统失效时，解决问题的负担落在少数雇员身上。本周要手动重启一个过程 10 次，是琐务的另一个简单例子，它可以是一个团队的一大耗尽。SRE 的一个重要部分是测量和量化琐务。发现后，SRE 的很大一部分时间被自动化（如前所述，在 Google，我们的目标是将*至少可以这样*50%的 SRE 时间用于工程工作；详情见[“值班考虑”](06-organizational-structures-for-sre.md#ref-ch06_on_call_considerations) ）。减少琐务会减少间接费用和反复的错误，改善团队文化，从而减少疲劳，提高士气，提高生产率（见[第 4 章](04-the-cultural-context-of-sre.md#ref-ch04)。

<!-- English original
At Google, SRE can push back on a development team if its application consistently fails to meet SLOs. If incident alerts (or “pages”<sup><a id="ref-id1084-marker"></a>[2](#ref-id1084)</sup>) are going to the on-call engineer so often that it affects the team’s health and operation, the SREs can hand the “pager” back to the development team. This is a powerful lever to align development and operations on agreed-upon levels of service reliability.
-->

Google，SRE 如果应用始终未能与 SLO 相遇，则可以推回开发团队。如果事件告警（或 " 页面 " <sup><a id="ref-id1084-marker"></a>[2](#ref-id1084)</sup>）经常向值班工程师报告，从而影响团队的健康和运作，SRE 可以将"页面"交给开发团队。这是一项强有力的杠杆，可以使发展和业务在商定的服务可靠性水平上保持一致。

<!-- English original
<a id="sec-9"></a>
-->

<a id="sec-9"></a>

<!-- English original
## The Cost of Unreliable Systems
-->

## 系统不可靠的代价

<!-- English original
Quantifying the value of problems that don’t happen can be difficult. How many power outages and vehicle breakdowns did you *not* experience last year, and what was their aggregate cost that you *didn’t* incur? The cost of degraded reliability varies by industry and by the size and maturity of an organization, but we can state general truths about it.
-->

将问题的价值量化为不发生的可能性可能很困难。你*不详*去年经历了多少次动力服务中断和车辆故障，*并没有，*引起的总成本是什么？可靠性退化的代价因行业以及组织的规模和成熟程度而异，但我们可以说明有关它的一般真相。

<!-- English original
Reliability is crucial because it reflects user expectations for a service—a service is perceived as reliable only if it meets those expectations. Failure to do so breaks trust, which is fragile and difficult to regain once lost. Meanwhile, inside an organization, even a moderate outage can drive feature development to zero as engineers focus on mitigation and repair. These two consequences alone will place an enterprise at a competitive disadvantage. Think of this section as a study of the cost of *not* having a reliable system.
-->

可靠性至关重要，因为它反映了用户对某项服务的期望——只有满足这些期望，这项服务才被认为可靠。如果不能这样做，就破坏了信任，而信任是脆弱的，一旦失去，就很难恢复。同时，在一个组织内部，即使是一个温和的服务中断也能驱动特性开发到零，因为工程师专注于缓解和修复。仅这两个后果就将使企业处于竞争劣势。将这一节视为对*不详*拥有可靠系统成本的研究。

<!-- English original
<a id="sec-10"></a>
-->

<a id="sec-10"></a>

<!-- English original
### Direct Costs
-->

### 直接成本

<!-- English original
Reliability failures have direct acute and chronic financial consequences for a business: lost revenue due to goods and services that aren’t sold, additional expenditures to fix the problem, damage to reputation, etc. These vary by industry, business, and potentially even time of year or day.
-->

可靠性的失败对企业有直接的、严重的和长期的财务后果：由于货物和服务未出售而损失的收入、解决问题的额外开支、声誉受损等等。这些变化因行业、企业、甚至可能因年或日而异。

<!-- English original
What’s more, in a competitive environment, customers have a choice, and if your service is unavailable or not performing as expected, they may simply go to a competitor. You are likely to lose not only the sale at that point in time but also future business from those customers. This is referred <a id="ref-id1085"></a>to as *churn*.

> **Note**
>
> [Google research](https://oreil.ly/BRecP) shows that 53% of visitors will abandon a task if they have to wait longer than three seconds for a page to load.
-->

更何况，在竞争环境中，顾客有选择权，如果你的服务无法提供或没有按预期进行，他们可能只是去竞争对手那里。你不仅可能失去那个时间点的销售也有可能失去那些客户的未来生意此处转引自<a id="ref-id1085"></a>，简称*转动*。

> **注意**
>
> [Google 研究](https://oreil.ly/BRecP)显示，53%的访客如果需要等待超过 3 秒的时间才能加载一个页面，就会放弃任务。

<!-- English original
<a id="sec-11"></a>
-->

<a id="sec-11"></a>

<!-- English original
### Opportunity Costs
-->

### 机会成本

<!-- English original
Not investing<a id="ref-id1086"></a> in reliability means that engineering resources may be spent on reactive work fixing outages and incidents rather than developing new features or operational tools. This hinders proactive improvement and leads to a culture of reactionary work.
-->

不在可靠性方面投资<a id="ref-id1086"></a>意味着工程资源可能用于被动工作，修复服务中断和事故，而不是开发新的功能或操作工具。这阻碍了主动的改进，导致了反动工作文化的形成。

<!-- English original
If you are providing an internal service to your business and it is unavailable, there may be hundreds or thousands of employees who are unable to do their work.

> **The High Cost of Downtime: A Real-World Example**
>
> A Googler who used to run and <a id="ref-id1088"></a>manage an enterprise resource planning (ERP)/finance system at another company relates this story:
>
> > One day we had a serious outage with our main finance system. Due to a failed backup script, the system was unavailable for two days. As a direct result of this, we had to send around 400 finance employees home for the period of the outage, as the system they used to do their jobs was not available.
>
> A rough calculation shows the direct costs of the outage:
>
> - Lost productivity: 400 × 2 = 800 days
> - Employee cost per day (fully loaded): $325
> - Direct cost of outage (lost productivity): $260,000
>
> *Note: This is only a calculation of direct captured costs; it does not account for the extra work the finance team needed to do to catch up, etc.*
-->

如果你为您的企业提供内部服务，而这种服务是无法提供的，那么可能就有上千名员工无法工作。

> **停机时间 的高昂成本：一个真实世界的例子**
>
> 曾运行和<a id="ref-id1088"></a>管理另一家公司的企业资源规划系统（ERP）/财务系统的谷歌用户将此事联系起来：
>
> > 有一天我们有一个严肃的服务中断 与我们的主要财务系统。由于备份脚本失败，系统无法使用两天。直接由于这个原因，我们不得不在服务中断时期将大约 400 名金融雇员送回家，因为他们以前的工作系统是不存在的。
>
> 粗略计算显示服务中断的直接费用：
>
> - 生产力损失：400×2=800 天
> - 雇员每日费用（满载）：325 美元
> - 服务中断 （生产力损失）：260 000 美元
>
> *注：这只是直接捕获成本的计算；它不计算财务团队为赶超等而需要完成的额外工作。*

<!-- English original
<a id="sec-12"></a>
-->

<a id="sec-12"></a>

<!-- English original
### Increased Toil
-->

### 琐务增加

<!-- English original
Without SRE’s focus <a id="ref-id1089"></a>on eliminating manual and repetitive tasks through automation, operations becomes a steady stream of burdensome and time-consuming tasks for engineers. When people are doing work that could be done more quickly and accurately by machines—such as deploying and configuring new infrastructure and services, routine capacity planning, or log maintenance—this is valuable engineering time wasted on ad hoc and single-use solutions.
-->

SRE 没有<a id="ref-id1089"></a>的焦点通过自动化来消除手工和重复的任务，业务就成为工程师们繁琐和耗时的恒流任务。当人们正在从事能够由机器更快和更准确地完成的工作时——例如部署和配置新的基础设施和服务、例行容量规划或日志维护——这是浪费在临时和单一用途解决办法上的宝贵工程时间。

<!-- English original
<a id="sec-13"></a>
-->

<a id="sec-13"></a>

<!-- English original
### Reduced Velocity
-->

### 交付速度下降

<!-- English original
People are valuable<a id="ref-id1090"></a> and machines are cheap. SRE recognizes this principle and encourages engineers to focus on creative tasks such as software design and, where necessary, handling outages. If engineers are continually being pulled into operational tasks, their valuable creativity is unavailable for new solutions in tooling, automation, and other system improvements. This slows launches and, in turn, feature velocity.
-->

人都是有价值的<a id="ref-id1090"></a>，机器也是便宜的。SRE 承认这一原则，并鼓励工程师们专注于软件设计等创造性任务，并在必要时处理服务中断。如果工程师继续被拉入业务任务，他们的宝贵创造力就无法用于工具化、自动化和其他系统改进方面的新解决方案。这又会减缓发布速度，进而减缓速度。

<!-- English original
<a id="sec-14"></a>
-->

<a id="sec-14"></a>

<!-- English original
### Retrofitting
-->

### 事后改造

<!-- English original
The costs of <a id="ref-id1091"></a>reliability failures are typically more apparent when a service or system is in widespread use and has grown large and complex. As a result, organizations often become motivated to retrofit reliability once it has become unwieldy. This is possible, but it’s considerably more complex and costly than building it in from the start. SRE’s focus on reliability engineering seeks to avoid the compounding effects of early operational and architectural decisions before they become endemic and more difficult and disruptive to correct. Involving SRE in the early development and architectural decisions of critical services can reduce the long-term cost of implementing best practices.
-->

当某项服务或系统广泛使用并且已经变得庞大和复杂时，<a id="ref-id1091"></a>可靠性故障的代价通常会更加明显。因此，一旦可靠性变得不易操作，各组织往往会积极进行改装。与从一开始开始建造相比，SRE 对可靠性工程的重视，力求避免早期操作和建筑决定的复合效应，以免这些决定成为地方性决定，更难纠正，更具有破坏性。让 SRE 参与关键服务的早期发展和建筑决定，可以降低实施最佳做法的长期成本。

<!-- English original
<a id="sec-15"></a>
-->

<a id="sec-15"></a>

<!-- English original
### Penalties
-->

### 违约处罚

<!-- English original
Most software<a id="ref-id1092"></a> as a service (SaaS) offerings require providers to compensate customers if they fail to meet their contractual commitments. The [service level agreement (SLA)](https://oreil.ly/NmWvQ) offered by Google Cloud Services is an example. This means there is often a direct financial impact if a customer-facing service is not meeting its SLAs.
-->

大部分作为服务（SAAS）的软件<a id="ref-id1092"></a>要求供应商在客户未能履行合同承诺时给予补偿。Google Cloud 服务公司提供的[服务等级协议 (SLA)](https://oreil.ly/NmWvQ)就是一个例子。这意味着，如果客户服务达不到 SLA，则往往会产生直接的财务影响。

<!-- English original
Underneath the external SLAs that Google commits to are internal service level objectives (SLOs). These are measured targets of reliability that are set and adjusted according to business requirements. See [Chapter 8](08-Service-Level-Objectives.md#ref-ch08) to learn how SLOs are designed, implemented, and used.
-->

内在的外部 SLA，Google 承诺是内 服务等级目标 （SLO）。这些是根据业务要求确定和调整的可靠性指标。见[第 8 章](08-service-level-objectives.md#ref-ch08)，学习 SLO 的设计，执行和使用。

<!-- English original
<a id="sec-16"></a>
-->

<a id="sec-16"></a>

<!-- English original
### Cost to Manage
-->

### 管理成本

<!-- English original
Readers with <a id="ref-id1093"></a>experience running and managing services will know about the overall cost of managing unavailability. The authors’ collective experience indicates that downtime has a fanout cost in the range of 100× to 1000×—that is, 1 hour of downtime on a major system can incur a management cost of 100 to 1,000 hours. [Table 2-1](#ref-ch02_table_01) gives an example breakdown.
-->

有<a id="ref-id1093"></a>服务运行和管理经验的读者，想必了解处理服务不可用问题的总体代价。根据作者们的共同经验，停机造成的连带成本约为停机时长的 100 至 1,000 倍。也就是说，一个重要系统停机 1 小时，可能需要投入 100 至 1,000 个工时来处理。[表 2-1](#ref-ch02_table_01) 给出了一个成本明细示例。

<!-- English original
<a id="ref-ch02_table_01"></a>
-->

<a id="ref-ch02_table_01"></a>

<!-- English original
**Table 2-1. Example cost in hours to manage one hour of downtime**

| **Management actions** | **Cost (engineer hours)** |
| --- | --- |
| Operations team directly managing the outage | 5–10 |
| Post-incident review, timeline analysis, remediation actions (tracking bugs) | 10–20 |
| Internal communication, presentation and discussion of outage | 20–50 |
| Remediation of repair items | 100 |
| Customer communications | 100 |
-->

**表 2-1. 管理一小时的小时数的举例成本 停机时间**

| **管理行动** | **费用（工程师小时）** |
| --- | --- |
| 业务团队直接管理服务中断 | 5–10 |
| 事故后审查、时间分析、补救行动（跟踪错误） | 10–20 |
| 内部交流、介绍和讨论服务中断 | 20–50 |
| 修理物品的补救 | 100 |
| 客户通信 | 100 |

<!-- English original
There are other follow-on costs in addition to those listed in the table. For instance, most companies will usually slow down software rollouts after major downtime, which impacts the product roadmap.
-->

除了表中所列的费用外，还有其他后续费用。例如，大多数公司通常会在主要停机时间之后放慢软件的推出速度，这影响到产品路线图。

<!-- English original
<a id="sec-17"></a>
-->

<a id="sec-17"></a>

<!-- English original
### System Atrophy over Time
-->

### 系统随时间退化

<!-- English original
No application<a id="ref-id1094"></a> is an island, and the environment in which it operates does not stand still. Changes to services are required, and therefore outages and remediation are part of life and to be expected.
-->

任何申请<a id="ref-id1094"></a>都是岛屿，其运作环境也并非静止不变。需要改变服务，因此服务中断和补救是生活的一部分，也是预期的一部分。

<!-- English original
If we don’t invest in and improve our systems, everything starts to atrophy over time. What was a small bug fix last year is now a major project, as the simple fix now requires updates in multiple other systems. SRE is deliberate in its identification and prioritization of these latent risks in the context of overall business goals.
-->

如果我们不投资改善我们的系统，去年的小错误修复现在是一个重大项目，因为简单的修复现在需要其他多个系统更新。SRE 正在根据总体业务目标，认真确定和确定这些潜在风险的优先次序。

<!-- English original
In complex systems, when engineers try to make a change and it fails in unexpected ways, it can come as a shock. In the worst case, engineers start to become afraid of the applications. As a result, they don’t make changes, and the whole problem gets worse. The system ends up in a downward spiral (see the following sidebar for insight from the authors’ experience).

> **The Cumulative Damage of Technical Debt**
>
> A SaaS startup had grown very quickly <a id="ref-id1096"></a>over a period of three or four years. It realized 200% year-on-year growth in revenue and prioritized growing the business over backend hygiene, patching, etc.
>
> But there came a point where the drip, drip, drip of downtime started to wear on customers. The startup began to get a reputation for being unreliable.
>
> The fix turned out to be “all hands on deck” for 12 months as the whole operations team systematically worked through every system and caught up on basic hygiene. As a result of these efforts, global uptime improved from 99.84% to 99.999% (from one hour of downtime per month to seconds per month).
>
> When engineering presented the plan to the CEO to approve the amount of scheduled maintenance needed to address the issues, the following conversation took place:
>
> > *CEO:* This looks like a reasonable plan; we finish at phase Z.<br> *Ops lead:* Sorry, we ran out of letters in the alphabet to represent the phases of this get-well plan.
-->

在复杂的系统中，当工程师试图做出改变，并且以出乎意料的方式失败时，它会作为冲击而来。最糟糕的情况是，工程师开始对应用感到恐惧。也因此导致问题恶化。系统最终呈下行螺旋形（从作者的经验中可参见以下侧栏）。

> **技术债务的累计损害**
>
> 萨阿斯的启动在三四年的时间里发展得很快，<a id="ref-id1096"></a>。其收入年增长 200%，并将企业的成长置于后端卫生、补丁等优先位置。
>
> 但有一个点，停机时间的滴，滴，滴开始穿在顾客身上。启动开始以不可靠而获得声誉。
>
> 整个行动队系统地通过每个系统，并赶上基本卫生，因此，整顿工作 12 个月来“全副武装”。由于这些努力，全球的营业时间从 99.84%提高到 99.99%（从每月 1 小时的停机时间提高到每月 2 秒钟）。
>
> 工程团队把计划提交给首席执行官，希望获批解决这些问题所需的计划维护时长。双方展开了如下对话：
>
> > *CEO:* 这看起来是一个合理的计划； 我们结束在 Z 阶段。<br> *行动线索 ：* 对不起，我们用完了字母表里的字母来代表这个 Get-well 计划的各个阶段。

<!-- English original
System atrophy often manifests either as an increase in manual workarounds or a higher than expected level of downtime or performance degradation. SRE, with its focus on SLOs and reduction of toil, will generally look to improve or fix these situations over time, reducing costs and improving quality of service.
-->

系统萎缩往往表现为人工操作的改进或停机时间的较高水平或性能退化。SRE 以 SLO 和减少琐务为重点，一般会期望随着时间的推移改善或纠正这些情况，降低成本，提高服务质量。

<!-- English original
<a id="sec-18"></a>
-->

<a id="sec-18"></a>

<!-- English original
## Patterns of SRE for Different Organizations
-->

## 不同组织的 SRE 实践模式

<!-- English original
How much reliability do you need? SLOs and other measures of expected reliability are effective planning and operational tools only if this question has first been answered well. The answer is unique to your organization and will change over time with internal and external factors, but it will continue to be a measure of value: the benefit of building and maintaining reliable systems balanced against their cost.
-->

你需要多少可靠性？只有在这个问题得到妥善答复的情况下，SLO 和其他预期可靠性措施才有效规划和操作工具。答案是你们组织独有的，随着时间推移，会随着内部和外部因素而变化，但它将继续是衡量价值的尺度：建立和维持可靠系统的好处与成本的平衡。

<!-- English original
There is no one-size-fits-all quantitative model for determining the value of reliability; no two organizations value business risk and operational costs exactly alike. But organizations in similar sectors and at similar stages of development tend to evaluate reliability in similar ways due to their exposure to similar internal and external market and technical forces.
-->

确定可靠性价值的量化模式没有一刀切；没有两个组织对业务风险和业务费用的估价完全相同。但是，类似部门和处于类似发展阶段的组织，由于接触类似的内部和外部市场和技术力量，往往以类似方式评价可靠性。

<!-- English original
<a id="sec-19"></a>
-->

<a id="sec-19"></a>

<!-- English original
### Early-Stage and Smaller Organizations
-->

### 初创组织与小型组织

<!-- English original
Reliability should<a id="ref-smlorgs_sreprct"></a><a id="ref-esorgs_sreprct"></a><a id="ref-orgs_matorg_sreprct"></a> ideally be considered from the beginning of an organization’s development and operational lifecycle and integrated early into its processes. It is far less costly and disruptive to expand an existing reliability structure later on than it is to introduce one that is not present.
-->

最好从一个组织的发展和业务生命周期开始就考虑<a id="ref-smlorgs_sreprct"></a> <a id="ref-esorgs_sreprct"></a> <a id="ref-orgs_matorg_sreprct"></a>的可靠性，并尽早将其纳入其进程。稍后扩大现有可靠性结构的费用和破坏性远低于引进不存在的可靠性结构。

<!-- English original
Small and early-stage organizations often have limited resources, and they may defer reliability (and other concerns, such as security) to focus on fast and early development. The rationale is tempting: focus all efforts on getting a product to market and worry about reliability later. But it is exactly at this stage that small investments in SRE practices are least costly to implement and return the most value over time.
-->

小型和早期组织往往资源有限，它们可能推迟可靠性（以及诸如安全等其他关切），以侧重于快速和早期发展。其理由令人诱人：集中一切力量将产品投放市场，以后担心可靠性。但是，正是在现阶段，对 SRE 做法的小额投资在实施和回报方面成本最低。

<!-- English original
The following SRE practices are relatively simple and inexpensive to implement, yet they provide immediate improvements to system reliability and enable sustained velocity over time by keeping feature releases smooth, frequent, and predictable.
-->

以下 SRE 做法相对简单，执行成本较低，但可立即改进系统可靠性，通过保持特性释放的平稳、频繁和可预测，使持续速度随时间推移而得以持续。

<!-- English original
<a id="sec-20"></a>
-->

<a id="sec-20"></a>

<!-- English original
#### Automated unit and integration test coverage
-->

#### 自动化单元测试与集成测试覆盖率

<!-- English original
The earlier a bug is detected, the less costly it is to fix and the less damage it can do. The cost of fixing a bug detected by automated tests on a developer’s workstation can be near zero. Once that same bug reaches production, the resulting cost of outages, data corruption, and other issues it causes can be painfully high.
-->

检测到的虫子越早，修复的成本就越低，破坏力也就越小。开发者工作站上自动测试检测到的 bug 修复费用可接近零。一旦同样的错误进入生产阶段，服务中断、数据腐败及其引起的其他问题的成本就会高得令人痛心。

<!-- English original
<a id="sec-21"></a>
-->

<a id="sec-21"></a>

<!-- English original
#### Automated continuous integration/continuous deployment pipeline
-->

#### 自动化持续集成与持续部署流水线

<!-- English original
Making all the steps between writing and deploying software automatic, repeatable, and deterministic significantly reduces the risk of introducing a problematic change to production (see [Chapter 18](18-Platform-Engineering-in-SRE.md#ref-ch18)). Changes introduced to production represent the largest category of outage triggers at Google. Manual deployment to production (aside from being prohibitively time-consuming) is unacceptably error-prone. CI/CD generally encourages many of the best practices discussed in this section by enforcing them or making them available by default, and making it simple to integrate them as part of all software development and deployment.
-->

将软件从写作到部署自动、可重复和确定性之间的所有步骤都大大降低了对生产进行有问题改变的风险（见[第 18 章](18-platform-engineering-in-sre.md#ref-ch18) ）。生产方面的变化是 Google 最大的服务中断触发器。手动部署到生产（除了令人无法接受的耗时外）容易出错，令人无法接受。CI / CD 通常鼓励本节讨论的许多最佳做法，方法是执行这些做法或默认提供这些做法，并简化将它们作为所有软件开发和部署的一部分加以整合。

<!-- English original
<a id="sec-22"></a>
-->

<a id="sec-22"></a>

<!-- English original
#### Observability
-->

#### 可观测性

<!-- English original
Quality monitoring of a service can be relatively expensive to implement, but it is necessary to remain aware of problems your users are experiencing and to act effectively during an outage. Having good instrumentation across your service is important for debugging and troubleshooting, but the goal isn’t to have engineers continually looking at dashboards. Let the machines watch the service and alert a valuable engineer only when there’s a problem. Choose alerts that are actionable and that reflect a poor user experience, so that when an engineer is alerted, their time is well spent. Good monitoring paired with well-chosen indicators of service reliability are the foundation for SLOs, allowing informed decisions about where to invest engineering resources. See [Chapter 9](09-Observability-and-Monitoring.md#ref-ch09).
-->

服务质量监控的实施可能比较昂贵，但必须始终了解用户遇到的问题，并在服务中断期间有效采取行动。拥有良好的仪器对调试和故障排除很重要，但目标不是让工程师们不断查看仪表板。只有在有问题时，让机器和告警来做一个有价值的工程师。选择可操作且反映用户体验不佳的告警，这样当工程师被提醒时，他们的时间就花得相当长。良好的监控与服务可靠性的精良指标搭配是 SLO 的基础，允许在知情的情况下决定投资工程资源的地点。见[第 9 章](09-observability-and-monitoring.md#ref-ch09)。

<!-- English original
<a id="sec-23"></a>
-->

<a id="sec-23"></a>

<!-- English original
#### Incident response process
-->

#### 事件响应流程

<!-- English original
Maintaining an effective incident response system within your organization is a best practice that clearly demonstrates its worth. The cost of an outage grows with every minute, so a simple and practiced system that reduces the length and severity of outages will return immediate measurable value to the organization. The response system doesn’t have to be complex. Any system that has clear responder roles, mitigates outages effectively, and captures critical information about the outage (enabling engineering to prevent a repeat of the same failure mode) is sufficient. A blameless postmortem culture that drives incremental engineering improvements after the outage is resolved is also vital. See [Chapter 10](10-Incident-Management-and-On-Call.md#ref-ch10).
-->

在贵组织内维持有效的事件响应系统是明确显示其价值的最佳做法。服务中断的成本随时间而增加，因此，一个简单而实用的系统，减少服务中断的长度和严重性，将立即将可衡量的价值归还给本组织。反应系统不必复杂。任何具有明确响应者角色，有效缓解服务中断，并获取服务中断（授权工程以防止重复同样的故障模式）关键信息的系统都足够了。在服务中断解决后推动工程逐步改进的无责复盘文化也是至关重要的。见[第 10 章](10-incident-management-and-on-call.md#ref-ch10)。

<!-- English original
<a id="sec-24"></a>
-->

<a id="sec-24"></a>

<!-- English original
#### Design review
-->

#### 设计评审

<!-- English original
A design review focusing on reliability doesn’t have to be an onerous process that slows releases. The goal is in fact the opposite: catch problems early while they are quick and inexpensive to correct, in order to maintain release velocity over time. The process can be as simple as spending a few minutes during a regular engineering meeting analyzing and discussing proposed service changes, specifically looking for potential reliability risks. Taking time to consider best practices such as the separation of failure domains, redundancy, rate limiting, rollbacks, and data recovery at this stage addresses common sources of early failure and technical debt, and it returns that investment many <a id="ref-id1097"></a><a id="ref-id1098"></a>times over through more consistent release velocity and fewer, less severe outages.
-->

设计审查关注可靠性，不一定是一个会延缓释放的繁琐过程。目标事实上恰恰相反：及早发现问题，同时迅速和廉价地加以纠正，以便随着时间的推移保持释放速度。这一过程可以像在一次定期的工程会议期间花几分钟分析和讨论拟议的服务变化一样简单，具体来说是寻找潜在的可靠性风险。需要时间来考虑一些最佳做法，如在现阶段分离故障域、冗余、限制费率、回滚和数据恢复，解决早期故障和技术债务的常见来源，它通过更一致的释放速度和更少、更不严重的服务中断，使<a id="ref-id1097"></a> <a id="ref-id1098"></a>的很多时间得到超过。

<!-- English original
<a id="sec-25"></a>
-->

<a id="sec-25"></a>

<!-- English original
### Growing and Mature Organizations
-->

### 成长型与成熟型组织

<!-- English original
All of the benefits to <a id="ref-grwlorgs_sreprct"></a><a id="ref-matorgs_sreprct"></a>small and early-stage organizations that we just covered also accrue to more established ones, where sustained scale and efficient resource management become more important. The following are some reasons to continue to develop SRE within your organization as it grows.
-->

我们刚刚涵盖的<a id="ref-grwlorgs_sreprct"></a> <a id="ref-matorgs_sreprct"></a>小型和早期组织的所有好处也都累积到更成熟的组织，在这些组织中，持续的规模和高效的资源管理变得更加重要。以下是贵组织内部随着发展而继续发展 SRE 的一些原因。

<!-- English original
<a id="sec-26"></a>
-->

<a id="sec-26"></a>

<!-- English original
#### Strategic engineering decisions
-->

#### 战略性工程决策

<!-- English original
SLOs are more than targets representing the user’s reliability expectations for a service: they are a communication tool. SLOs represent a common agreement between different parts of the organization with different incentives, and so are key to making strategic decisions about how the organization should invest engineering time and resources. For a mature organization with many services, SLOs provide the necessary data to prioritize work effectively, ensuring engineers focus on the most important characteristics of the most business-critical services. Some services warrant the higher cost of increased reliability, while others can serve their purpose adequately at a less costly level of reliability. This deliberate allocation of resources optimizes your engineering budget, preventing wasted effort on less impactful areas, and allows the organization to grow beyond the limitations imposed by a reactive approach to outages and engineering.
-->

SLO 不仅仅是代表用户对某项服务的可靠性期望的目标：它们是一个通信工具。SLO 代表着组织不同部门之间以不同激励方式达成的共同协议，对于组织如何投入工程时间和资源做出战略决策也是至关重要的。对于一个拥有许多服务的成熟组织，SLO 提供了必要的数据，以有效确定工作的轻重缓急，确保工程师们关注最关键的商业服务的最重要特征。有些服务需要提高可靠性的较高成本，而另一些服务则可以以较低的可靠性水平充分达到目的。这种有意分配资源的做法优化了你的工程预算，防止了在影响较小的领域浪费精力，使组织能够超越对服务中断和工程的被动处理方法所施加的限制。

<!-- English original
<a id="sec-27"></a>
-->

<a id="sec-27"></a>

<!-- English original
#### Managing complexity
-->

#### 管理复杂性

<!-- English original
Mature systems accumulate complexity over time, and with it an increased risk of outages due to latent bugs, obsolete dependencies, and stale configurations. These issues are certainly capable of causing spectacular outages, but complexity also tends to increase and magnify the small problems that—when compounded—strain engineering resources and drive up operational costs. SRE actively works to prevent and reduce this damaging technical debt through standardization and automation, making systems more manageable, easier to reason about, and ultimately less expensive to operate and maintain.
-->

成熟系统随着时间的推移积累复杂性，因此由于潜在的 bug，过时的依赖性，以及 Stale 配置，服务中断的风险增加。这些问题肯定能够引起惊人的服务中断，但复杂性也往往会增加和放大小问题，这些问题在复杂时会加剧有限的工程资源和增加业务费用。SRE 通过标准化和自动化积极致力于预防和减少这种破坏性技术债务，使系统更容易管理，更方便理性，最终降低运行和维护的成本。

<!-- English original
<a id="sec-28"></a>
-->

<a id="sec-28"></a>

<!-- English original
#### Incident response
-->

#### 事件响应

<!-- English original
An efficient and effective incident response offers particular value to large and mature organizations. The most obvious reason is that these organizations typically process larger and higher-value transactions, so the per-second cost of an outage is simply higher. Established organizations also are generally more in the media spotlight and held to a higher standard of reliability than a startup, so the bad press surrounding an outage tends to be amplified. Probably the most underappreciated benefit of effective incident response to large organizations is the smooth handling of outages, enabled by clearly defined roles. With size and scale comes complexity. An unorganized response marked by ad hoc action and communication easily becomes chaotic and impedes service restoration. See [Chapter 10](10-Incident-Management-and-On-Call.md#ref-ch10).
-->

高效率和高效力的事件响应为大型和成熟的组织提供了特别的价值。最明显的原因是这些组织通常处理更大和更高价值的交易，因此服务中断的每秒成本只是更高而已。已建立的组织一般也更在媒体的焦点中，并且坚持比起起步时更高的可靠性标准，因此围绕服务中断的不良新闻往往被放大。有效的事件响应对大型组织最不甚受重视的惠益可能是，在明确界定的作用下，服务中断的顺利操作。大小和规模都带来复杂性。以临时行动和通信为特征的无组织反应很容易变得混乱，并妨碍服务恢复。见[第 10 章](10-incident-management-and-on-call.md#ref-ch10)。

<!-- English original
<a id="sec-29"></a>
-->

<a id="sec-29"></a>

<!-- English original
#### Centrally maintained tools
-->

#### 集中维护的工具

<!-- English original
In larger organizations (like Google), SRE automation may evolve into the development of centralized infrastructure, or platforms, that provide standard, reliable solutions for common infrastructure needs across many or all of the organization’s engineering teams. These allow development teams to focus on their respective business solutions, increasing overall organizational efficiency. This standardization also improves incident response, as responders across the organization are already familiar with the relevant infrastructure—which may not be the case when different areas of the<a id="ref-id1099"></a><a id="ref-id1100"></a><a id="ref-id1101"></a> organization maintain different tooling.
-->

在较大的组织（如 Google）中，SRE 自动化可能演变为中央基础设施或平台的发展，为本组织许多或所有工程团队的共同基础设施需求提供标准可靠的解决办法。这些使得发展团队能够集中力量解决各自的业务问题，提高整体组织效率。这种标准化也改善了事件响应，因为整个组织的响应者已经熟悉了相关的基础设施——当<a id="ref-id1099"></a> <a id="ref-id1100"></a> <a id="ref-id1101"></a>组织的不同领域保持不同的工具时，情况可能并非如此。

<!-- English original
<a id="sec-30"></a>
-->

<a id="sec-30"></a>

<!-- English original
## What to Consider When Adopting SRE
-->

## 引入 SRE 时需要考虑的问题

<!-- English original
Large or small, every <a id="ref-sre_adopt"></a>organization’s approach and journey to SRE will be different. Everyone starts from a different place, and people have different priorities and desired end points. In light of this, there are a few key questions to ask yourself as you plan your SRE journey:
-->

不论大小，每个<a id="ref-sre_adopt"></a>组织的方法和前往 SRE 的旅程都会有所不同。每个人都从不同的地方开始，人们有不同的优先事项和期望的终点。鉴此，在计划 SRE 之旅时，有一些关键的问题要问你自己：

<!-- English original
**What are your biggest operational challenges?**
-->

**你最大的行动挑战是什么？**

<!-- English original
Adopting SRE (or any other practice) as a “hammer” in hopes of resolving a large number of issues without first understanding or at least identifying them is unlikely to be successful. Take time to identify a few top culprits over the previous quarter or two. Frequent or severe outages? Deployments that are slow to roll out or need to be rolled back? Unaddressed backlogs due to high toil? Low motivation or burnout? Practices that are unsustainable at scale? Not meeting customer expectations for reliability and performance? The following chapters describe best practices to help address these issues.
-->

采用 SRE（或任何其他做法）作为“威胁”，希望不经初步理解解决大量问题，或至少查明这些问题，不太可能成功。花时间找出几个前一个季度或两个季度的罪魁祸首频繁或严重的服务中断？慢速推出的部署还是需要回滚的？高琐务导致的积压未处理？动机低还是焦急？规模上不可持续的做法？客户对可靠性和性能的期望没有达到？以下各章介绍有助于解决这些问题的最佳做法。

<!-- English original
**What are your available resources?**
-->

**你有哪些资源？**

<!-- English original
Having engineers with a blend of software engineering and operational skills is a foundation of SRE. If you don’t have them already, are you prepared to hire and/or train them? Do you have a culture that will revert back to reflexive quick fixes when pressure mounts, or are you willing to dedicate the required engineering time and resources to build tooling and automation and address the causes of outages identified by postmortems?
-->

拥有具有软件工程和操作技能的工程师是 SRE 的基础。是否准备好雇用和/或训练他们？您是否拥有一种在压力升起时会恢复回反射速决的文化，还是您愿意将所需的工程时间和资源用于建立工具和自动化，并解决事后复盘所查明的服务中断的原因？

<!-- English original
**Can you start small?**
-->

**你能开始小点吗？**

<!-- English original
It isn’t necessary to convert your entire organization to SRE practices at once. Implementing basic practices such as SLOs, actionable alerting, and toil reduction on even a single critical service—or one that would benefit most—can serve as a proving ground to gain greater traction within your organization.
-->

不需要立刻将整个组织转变为 SRE。实施一些基本做法，例如 SLO、可操作告警、甚至减少哪怕一项关键服务（或最有利服务）的琐务，可以作为在你组织内获得更大动力的证明。

<!-- English original
**What is at stake?**
-->

**关乎什么？**

<!-- English original
To establish risk, you must quantify the business cost of poor service reliability. Every service, whether streaming video, providing retail transactions, or supporting medical operations, has users who expect a certain level of reliability from it. Understanding and quantifying those expectations, and what to do when the service falls short or exceeds them, is the subject of [Chapter 8](08-Service-Level-Objectives.md#ref-ch08).
-->

确定风险，您必须量化贫穷 服务可靠性 的经营成本。每个服务，无论是流媒体视频，提供零售交易，还是支持医疗业务，都有用户期望从中获得一定的可靠性。了解和量化这些期望，以及服务不足或超过这些期望时应做什么，是[第 8 章](08-service-level-objectives.md#ref-ch08).的主题。

<!-- English original
**What is the nature of your user interactions?**
-->

**您的用户互动的性质是什么 ？**

<!-- English original
Is a user interaction such as a query or a purchase permanently lost if the system is unavailable? Or will the user or downstream client simply try again? Very short outages are usually far less damaging than longer ones, even if they are relatively frequent. This is because most users will just try again (though this isn’t always true, for example in the case of impulse buys or flash sales). Retry attempts tend to decrease as the length of an outage increases, so the cost of an outage grows over time.
-->

如果系统无法使用，诸如查询或购买等用户交互是否永久丢失？或者用户或下游客户端会再试一次吗？极短服务中断的破坏力通常远低于更长的，即使它们相对频繁。这是因为大多数用户会再次尝试（尽管这并非总是真实的，重试尝试往往随着服务中断的长度增加而减少，因此服务中断的成本随时间而增加。

<!-- English original
In situations where demand is very high and supply is very low, such as concert ticket sales and “door-crasher” sales, there is likely sufficient demand to ensure that all items are eventually sold despite service outages. While there may be no immediate financial loss to the business, the reputational damage due to upset customers who feel they were denied an opportunity can be significant.
-->

在需求非常高，供应非常低的情况下，如音乐会售票和“门锁”销售，可能有足够的需求确保所有物品最终都能出售，尽管服务服务中断.。虽然企业可能不会立即遭受财务损失，但因感到自己被剥夺了机会的心烦意乱的客户而带来的名誉损害可能相当严重。

<!-- English original
**Is timing a factor?**
-->

**时机是因素吗？**

<!-- English original
For organizations that have annual, monthly, or even daily business-critical periods, the value of reliability increases dramatically at these times. This is when failure has the highest financial or reputational impact. Keeping critical services running without issues during these periods is paramount for the organization. In the worst case, should the service fail, restoring <a id="ref-id1102"></a>it as quickly as possible becomes the top priority.
-->

对于有年度、月度甚至每日业务关键期的组织来说，可靠性的价值在这些时候会急剧增加。失败在财务或声誉方面的影响最大。在此期间，关键服务在不出现任何问题的情况下继续运行，对本组织至关重要。最糟糕的情况是，如果服务失败，尽快恢复<a id="ref-id1102"></a>就成为最高优先事项。

<!-- English original
<a id="sec-31"></a>
-->

<a id="sec-31"></a>

<!-- English original
## Conclusion
-->

## 小结

<!-- English original
The principles and practices of Site Reliability Engineering can offer measurable benefit to organizations of different sizes and stages of growth. Adopting SRE practices can translate directly to improved financial performance by minimizing the costly consequences of system downtime, but the extended business advantages are less obvious. By applying engineering principles to operations, SRE enables services to scale efficiently, reducing the need for constant and costly manual intervention and thus freeing up valuable engineering time. This allows technical teams to focus on innovative solutions delivered on a predictable schedule, rather than being consumed by fixes and outages. SRE should be viewed as a business investment—one that optimizes operational spending and strengthens the foundation of operations and infrastructure—to support the strategic goals of the organization.
-->

站点可靠性工程的原则和做法可以为规模和增长阶段不同的组织提供可衡量的好处。采用 SRE 做法可以直接通过尽量减少系统停机时间的昂贵后果而转化为财务业绩的改善，但扩展的业务优势并不那么明显。SRE 通过将工程原理应用于业务，使服务能够高效地规模化，减少不断进行昂贵的人工干预的需要，从而腾出宝贵的工程时间。这使技术团队能够侧重于在可预测的时间表下提供的创新解决办法，而不是被修正和服务中断所消耗。应将 SRE 视为一种商业投资——一种优化业务开支和加强业务基础和基础设施的投资——以支持本组织的战略目标。

<!-- English original
## Notes
-->

## 注释

<!-- English original
<a id="ref-id1078"></a>
<sup>[1](#ref-id1078-marker)</sup> Dustin Smith, [“2021 Accelerate State of DevOps Report Addresses Burnout, Team Performance”](https://oreil.ly/1StXt), Google Cloud blog (2021).
-->

<a id="ref-id1078"></a>
<sup>[1](#ref-id1078-marker)</sup> Dustin Smith，[“2021 加速 DevOps 报告地址：燃烧，团队业绩”](https://oreil.ly/1StXt) ，Google Cloud 博客 （2021）。

<!-- English original
<a id="ref-id1084"></a>
<sup>[2](#ref-id1084-marker)</sup> Incident alerts at Google today are received on an engineer’s mobile device, but originally they went to physical pagers, and the name has stuck.
-->

<a id="ref-id1084"></a>
现今 Google 的<sup>[2](#ref-id1084-marker)</sup>事件告警通过工程师的移动设备接收，但最初他们去物理寻呼机，名字卡住了。

<!-- English original
---

[← Previous](01-Introduction-Modeling-What-We-Do-and-Why.md) · [Contents](00-00-Contents.md) · [Next →](03-Trends-in-Production.md)
-->
