{
  "title": "第 1 章　引言：如何描述我们的工作及其目的",
  "heading": "第 1 章　引言：如何描述我们的工作及其目的",
  "weight": 9,
  "translationKey": "sre-2e/01-introduction-modeling-what-we-do-and-why",
  "original": false,
  "math": false,
  "previous": "01-00-part-i-sre-in-context",
  "following": "02-the-value-of-reliability"
}

> **机器翻译**：本页为机器翻译初稿，部分内容已校订。 [参与人工审校](https://github.com/YAPDS/sre_guide/issues/9)

<!-- English original
# Chapter 1. Introduction: Modeling What We Do and Why
-->


<!-- English original
<a id="ref-ch01"></a>
-->

<a id="ref-ch01"></a>

<!-- English original
*By Christof Leng<br> with Carmela Quinito*
-->

*作者：Christof Leng<br>协作者：Carmela Quinito*

<!-- English original
No matter how feature-rich a software product is, it is ultimately useless to the user if it is down, unusably slow, or inaccurate. To solve this fundamental problem and ensure businesses can reliably deliver their services, Site Reliability Engineering (SRE) has evolved into a broad industry movement. But what exactly is SRE?

> **Note**
>
> The term SRE can be used to describe the field as a whole (Site Reliability Engineering), the individual doing the job (Site Reliability Engineer), and the team that individual is part of (the SRE team). Please keep this context in mind as you read the book. While most of the time in this chapter SRE refers to the field, there are cases where we are talking about individuals and teams.
-->

无论软件产品的功能多么丰富，一旦服务中断、响应慢到无法使用，或是给出的结果不准确，它对用户来说就失去了价值。为了解决这个根本问题，让企业能够可靠地提供服务，站点可靠性工程（SRE）逐渐发展成一场广泛的行业运动。那么，SRE 究竟是什么？

> **注意**
>
> SRE 这个缩写既可以指站点可靠性工程（Site Reliability Engineering）这门学科，也可以指从事这项工作的站点可靠性工程师（Site Reliability Engineer），还可以指工程师所在的团队（SRE 团队）。阅读本书时，请根据上下文加以区分。本章大多数时候用 SRE 指代这门学科，有时也指个人或团队。

<!-- English original
At first glance, the name may seem a bit odd, but each word has a deeper meaning—and together, they give a pretty good high-level description of what SRE is about:
-->

乍看之下，这个名字或许有些奇怪。其实，每个词都有更深一层的含义，合在一起就能很好地概括 SRE 的工作。

<!-- English original
**Site: The why**
-->

**Site（站点）：为何要做**

<!-- English original
The first word in the name may be the most confusing one. It is much easier to understand when you know the origins of SRE. When the SRE function was established at Google in 2003, its mission was straightforward: “Keep the site (*google.com*) up.” Today, of course, the role of SRE teams across the industry is much more nuanced. But the core value remains: a direct connection to business impact. Enabling users to use the company’s products and services is why SRE exists. The dedication to the user is at the very core of SRE (see [Chapter 4](04-The-Cultural-Context-of-SRE.md#ref-ch04) for more details).
-->

名字里的第一个词或许最让人困惑。了解 SRE 的起源后，就容易理解了。2003 年 Google 设立 SRE 岗位时，任务很简单：“让网站（*google.com*）保持运行。”如今，业界各个 SRE 团队的职责当然要复杂得多，但其核心价值始终与业务成效直接相关。让用户能够使用公司的产品和服务，就是 SRE 存在的理由。全心全意为用户服务是 SRE 的核心理念（详见[第 4 章](04-the-cultural-context-of-sre.md#ref-ch04)）。

<!-- English original
**Reliability: The what**
-->

**Reliability（可靠性）：做什么**

<!-- English original
SRE has a very specific role in the development and operation of software products: reliability.<sup><a id="ref-id997-marker"></a>[1](#ref-id997)</sup> This very clear focus is a key strength. It enables SREs to develop unique expertise and drive improvements that generalist software engineers could not deliver with the same quality or efficiency. Reliability is the purpose of SRE.
-->

SRE 在软件产品的开发与运行中有一项十分明确的职责：保障可靠性。<sup><a id="ref-id997-marker"></a>[1](#ref-id997)</sup> 目标明确是一项关键优势。它使 SRE 能够积累独特的专业知识，推动改进，并在质量和效率上达到通才型软件工程师难以企及的水平。可靠性就是 SRE 的工作目标。

<!-- English original
**Engineering: The how**
-->

**Engineering（工程）：如何做**

<!-- English original
Engineering is the approach that SRE takes to deliver reliability for the business. It’s not heroics, superpowers, or dark magic. It’s using the software engineering mindset to solve reliability problems. This may sound like a technicality, but it’s what makes SRE game-changing. Engineering enables SRE work to be repeatable, scalable, efficient, and transferable. It is a core principle.
-->

SRE 用工程方法为业务提供可靠性保障。这靠的是运用软件工程思维解决可靠性问题，无须个人英雄主义、超能力或黑魔法。这听起来也许只是个技术细节，却是 SRE 能够改变工作方式的关键。工程方法让 SRE 的工作可以重复、扩大规模、高效执行，还能迁移到其他场景。这是 SRE 的一条核心原则。

<!-- English original
Reminding ourselves of the meaning of SRE helps us determine if a given project is SRE work:

- Does it align with the business goals?
- Does it improve reliability?
- Does it take an engineering approach?
-->

回顾 SRE 这个名字的含义，可以帮助我们判断某个项目是否属于 SRE 工作：

- 它是否符合业务目标？
- 它是否提高了可靠性？
- 它是否采用了工程方法？

<!-- English original
You can use these values as a north star on your SRE journey.
-->

在实践 SRE 的过程中，你可以用这些原则来指引方向。

<!-- English original
<a id="sec-1"></a>
-->

<a id="sec-1"></a>

<!-- English original
## SRE Is a Dedicated Voice for Reliability
-->

## SRE 专注于为可靠性发声

<!-- English original
It’s important to note that SRE is not just a set of skills. It is a specific role. It’s hard to be a part-time SRE while handling completely unrelated work.<sup><a id="ref-id998-marker"></a>[2](#ref-id998)</sup> SRE’s strength is bundling the expertise for reliable production systems in a specific function. This specialization requires dedicated time and the support of a community of experts. If SRE work is not your primary job responsibility, it’s hard to consistently make time for it. It’s always at risk of dropping below the cutoff line of your priorities. Additionally, not having a team of SREs around you makes it much harder to build a community in which to learn and grow your SRE skills.
-->

需要注意的是，SRE 除了代表一组技能，还代表一个有明确职责的岗位。一边从事毫不相关的工作，一边兼任 SRE，是很困难的。<sup><a id="ref-id998-marker"></a>[2](#ref-id998)</sup> SRE 的优势在于把保障生产系统可靠运行所需的专业知识集中在一项职能中。这种专业化需要专门投入时间，也需要专家群体的支持。如果 SRE 工作不是你的主要职责，你很难始终为它留出时间。每当任务按优先级排序时，它都有可能排到本轮计划之外。此外，如果身边没有一群 SRE 同事，就更难形成一个能让大家相互学习、提高 SRE 技能的社群。

<!-- English original
SRE is a *specialized role* to solve problems where the knowledge of a generalist software engineer would typically be insufficient. SRE expertise is both deep and broad. The role is specialized because it focuses on a specific aspect of software engineering: production systems and their reliability. SRE expertise is deep because SREs can focus on the intricacies of complex production systems. They get more practice troubleshooting and designing production systems than a generalist software engineer does. SRE expertise is also broad because SREs tend to be responsible for many more systems than a typical product developer. This puts them in a position to be able to see across system boundaries, equipping them to solve end-to-end user experience problems that transcend those boundaries. They can also transfer experience gained from one system to another and thus drive horizontal improvements across the system landscape.
-->

SRE 是一个*专业岗位*，负责解决仅凭通才型软件工程师的知识通常难以应对的问题。SRE 的专业知识既有深度，也有广度。说它专业，是因为它专注于软件工程的一个特定方面，也就是生产系统及其可靠性。说它有深度，是因为 SRE 能够专心钻研复杂生产系统的细节，在生产系统的故障排查与设计方面也比通才型软件工程师有更多实践机会。说它有广度，是因为 SRE 负责的系统通常远多于一般的产品开发人员。因此，他们能够跨越系统边界观察问题，解决涉及多个系统的端到端用户体验问题。他们还能把在一个系统上积累的经验应用到另一个系统，进而推动各个系统共同改进。

<!-- English original
SRE is a *dedicated voice* for reliability. Just as reliability is at the core of the term SRE, it’s also at the core of the ethos behind the role. Reliability isn’t just one of many things SREs have to juggle; it’s their mission. This dedication is important, because reliability is a long-term investment that can easily be overridden by short-term needs, like the next big launch. Always having a voice at the table that seeks to balance these investments and that keeps working on reliability in the background helps keep the software ecosystem healthy.
-->

SRE *专门为可靠性发声*。可靠性既是 SRE 名称中的核心词，也是这个岗位的核心理念。对 SRE 而言，可靠性是使命，绝非众多待办事项中的普通一项。这样的专注意义重大，因为可靠性是一项长期投资，很容易让位于下一次重要发布之类的短期需求。让决策桌上始终有人为平衡长短期投入而发声，并在日常工作中持续改善可靠性，有助于维护软件生态系统的健康。

<!-- English original
Consciously investing in reliability is important for the business, because reliability is one of the most essential features of any software product. Nonfunctional requirements like availability, response times, scalability, efficiency, etc. are easily overlooked, but research shows that this can be costly to businesses large and small.<sup><a id="ref-id999-marker"></a>[3](#ref-id999)</sup> The attention is almost always on the functional requirements, such as what features the software has to offer. However, when your product is down or unusably slow, it doesn’t matter to the user what functionality the software would offer if it worked. Similarly, a luxurious car with many niceties may be wonderful, but only if it runs. If it’s undrivable most of the time, most people would probably prefer a more basic car that just works. See [Chapter 2](02-The-Value-of-Reliability.md#ref-ch02) for more on the value of reliability.
-->

对企业来说，有意识地投入资源提升可靠性十分重要，因为可靠性是任何软件产品最基本的特性之一。可用性、响应时间、可扩展性和效率等非功能性需求很容易被忽视，但研究表明，无论企业规模大小，忽视它们都可能付出高昂代价。<sup><a id="ref-id999-marker"></a>[3](#ref-id999)</sup> 人们几乎总是关注功能性需求，比如软件提供哪些功能。然而，当产品无法运行或慢到无法使用时，用户根本不会在意它正常运行时能做什么。就像一辆配置齐全的豪华汽车，能开才有意义。如果大部分时间都开不了，大多数人可能宁愿选择一辆配置简单但能正常行驶的车。关于可靠性的价值，详见[第 2 章](02-the-value-of-reliability.md#ref-ch02)。

<!-- English original
SRE is an inherently *collaborative function* that seeks to bridge the organizational <a id="ref-id1000"></a>gap between development and operations. Therefore, SRE must never be antagonistic to its product development partners. It’s important that SREs function as enablers rather than gatekeepers. Operating and maintaining a reliable production environment helps developer productivity. It’s a virtuous cycle: healthy development practices enable healthy production systems. See Chapters [6](06-Organizational-Structures-for-SRE.md#ref-ch06) and [7](07-SRE-Engagement-Models.md#ref-ch07) to explore how SREs and product developers collaborate.
-->

SRE 是一种内在的*协作功能*，寻求弥合组织<a id="ref-id1000"></a>发展与业务之间的差距。因此，SRE 决不能对其产品发展伙伴产生敌意。关键在于 SRE 发挥辅助作用而不是守门员的作用。运行和维护可靠的生产环境有助于开发者生产力。健康发展实践可以促进健康的生产系统。参见[6](06-organizational-structures-for-sre.md#ref-ch06)和[7](07-sre-engagement-models.md#ref-ch07)章，探索 SRE 和产品开发商如何合作。

<!-- English original
Creating a dedicated SRE function, let alone funding entire SRE teams, is resource-intensive. Not every organization, particularly a small company, is in the position to do so. However, it’s still possible to benefit from leveraging SRE methods. The<a id="ref-id1001"></a> cultural principles of SRE techniques like service level objectives (SLOs), incident management, postmortems, and risk management can—and should—be applied outside of SRE. It is sometimes harder to establish and maintain them without the specialization and dedication of an explicit SRE function, but the DevOps movement is proof that it is very much possible. As long as the software ecosystem is not too complex, a generalist software engineer can maintain the necessary operational knowledge and understanding of SRE best practices to keep things running efficiently.
-->

创建一个专门的 SRE 功能，更不要说为 SRE 整个团队提供资金了，是资源密集型的。并不是每个组织，特别是一家小公司，都有能力这样做。也有可能从 SRE 方法中获益。<a id="ref-id1001"></a> 诸如服务等级目标（SLO）、事件管理、事后复盘等技术的 SRE 文化原理以及风险管理可以而且应该适用于 SRE 之外。有时，如果没有明确 SRE 功能的专业化和奉献性，建立和维护这些功能会更加困难，但 DevOps 运动证明这非常有可能。只要软件生态系统不过于复杂，通用软件工程师就可以保持对 SRE 最佳做法的必要操作知识和理解，使事物高效运行。

<!-- English original
<a id="sec-2"></a>
-->

<a id="sec-2"></a>

<!-- English original
## A Software Engineering Approach to Operations
-->

## 用软件工程方法解决运维问题

<!-- English original
SRE<a id="ref-sftwreng_aprops"></a><a id="ref-ops_sreappch"></a> owes much to the software engineering mindset. The phrase “SRE is what happens when you treat operations as a software problem” is probably the clearest way to meaningfully understand the field. SREs seek an algorithmic understanding of production problems and aim to solve them through the design, implementation, and modification of software and processes. This approach has three important advantages over a traditional model of operations.
-->

SRE <a id="ref-sftwreng_aprops"></a> <a id="ref-ops_sreappch"></a>在很大程度上归功于软件工程的心态。“SRE”一词是将操作视为软件问题时发生的情况，可能是有意义地了解这个领域最清楚的方法。SRE 寻求对生产问题的算法理解，并旨在通过软件和工艺的设计，实施和修改来解决。这种方法比传统的行动模式有三大优势。

<!-- English original
The first advantage is gaining a *fundamental understanding* of production systems and operational processes, which enables SREs to get to the bottom of things. SRE attempts to make production health objectively measurable through mechanisms such as SLOs and observability. It aims to define operational processes like incident management from first principles. It seeks to provide a clear analysis of problems through processes such as blameless postmortems and risk management methods such as STPA and CAST (see [Chapter 12](12-Safety-Engineering-for-SRE-with-STPA-and-CAST.md#ref-ch12)). This rigor makes success repeatable and transferable while preserving the necessary flexibility and holistic view that highly mechanical IT operations processes may not have.
-->

第一个优势是获得生产系统和操作过程的*基本谅解*，这使得 SRE 能够到达事物的底部。SRE 试图通过 SLO 和可观测性等机制客观地衡量生产健康。它旨在从第一原则中界定事件管理等业务程序。报告试图通过无责复盘等进程和 STPA 和 CAST 等风险管理方法（见[第 12 章](12-safety-engineering-for-sre-with-stpa-and-cast.md#ref-ch12)），对问题进行明确分析。这种严格度使成功可以重复和可转让，同时保持高度机械化的 IT 操作程序可能不具备的必要灵活性和整体观点。

<!-- English original
The second advantage of the software engineering mindset is the tendency toward *automation* (see [Chapter 13](13-Automation-and-Tooling.md#ref-ch13)). Software encodes a task in a form that can<a id="ref-id1002"></a> be executed by a computer. Automating operational tasks has two advantages:
-->

软件工程思维的第二个优点是倾向于*自动化*（见[第 13 章](13-automation-and-tooling.md#ref-ch13)。软件将一个任务编码为可以由计算机执行的形态<a id="ref-id1002"></a>。自动化操作任务有两个优点：

<!-- English original
**Efficiency**
-->

**效率**

<!-- English original
The <a id="ref-id1003"></a>intuitive advantage. An automated task requires little or no human involvement to complete, freeing up time for other engineering work. Given that most software systems continually grow in complexity and scale, efficiency enables the SRE team to keep up with the workload. A core SRE principle states that you should work on automating yourself out of your current job, because otherwise you won’t have the capacity for taking on additional opportunities and the work they require.
-->

<a id="ref-id1003"></a>的直觉优势。自动化任务需要很少或根本没有人参与才能完成，从而腾出时间进行其他工程工作。鉴于大多数软件系统在复杂性和规模上持续增长，效率使 SRE 团队能够跟上工作量。一项核心的 SRE 原则规定，你应该努力使自己自动退出你目前的工作，因为否则你将没有能力承担更多的机会和他们需要的工作。

<!-- English original
**Consistency**
-->

**一致性**

<!-- English original
The less <a id="ref-id1004"></a>obvious advantage. Code formalizes the execution of a task. There is no room for human error or accidental variation. Automation avoids small inconsistencies and issues sneaking into production. It can also drive simplification of production systems, although often the most complex tasks remain. While humans are good at improvising, handling edge cases is much more difficult in automation. Automation creates an incentive to simplify processes so that there are fewer edge cases.
-->

<a id="ref-id1004"></a>的明显优势越小。守则正式规定任务的执行。人类的失误和意外变化是没有空间的。自动化避免了小的不一致，问题悄悄地进入生产。也可以推动生产系统的简化，尽管往往最复杂的任务依然存在。虽然人类擅长即兴表演，但处理边框案件在自动化方面要困难得多。自动化为简化进程提供了动力，这样边框案例就会减少。

<!-- English original
Finally, the software engineering mindset promotes the *integration of development and operations*. SREs bridge the gap between product development and operations, because they speak the same language as the coders. They understand what software is capable of and what it isn’t capable of. They understand the software design and development process. They can provide an effective feedback loop from production back into the development process and translate the issues and concepts for the product developers.
-->

最后，软件工程 心态促进*将发展与业务结合起来*。SRE 弥合了产品开发与操作之间的差距，因为其语言与编码器相同。他们明白软件能做什么，他们理解软件设计和开发过程。它们可以提供从生产返回到开发过程的有效反馈循环，并将问题和概念转化为产品开发者。

<!-- English original
To be fully effective, every SRE should be able to write code, even if it’s as simple as a monitoring config. Not every SRE needs to be a full-blown software engineer. SREs also need solid understanding of production systems, including operating systems, operational tooling, computer networks, databases, and distributed systems. Ideally, an SRE has a mix of software <a id="ref-id1005"></a><a id="ref-id1006"></a>engineering and system engineering skills. See [Chapter 5](05-SRE-Hiring-Training-and-Career-Management.md#ref-ch05) for more details.
-->

每一个 SRE 应该能够写代码，即使它像一个监视配置一样简单。并不是每个 SRE 都需要成为全方位的软件工程师。SRE 还需要对生产系统，包括操作系统，操作工具，计算机网络，数据库，和分布式系统 的扎实了解。理想的是，SRE 拥有软件<a id="ref-id1005"></a> <a id="ref-id1006"></a>工程和系统工程技能的组合。详情见[第 5 章](05-sre-hiring-training-and-career-management.md#ref-ch05)。

<!-- English original
<a id="sec-3"></a>
-->

<a id="sec-3"></a>

<!-- English original
## What Do SREs Do?
-->

## SRE 的工作是什么？

<!-- English original
The methods and concepts of SRE are constantly evolving. This is intentional and stems from a culture of continuous improvement and learning inherent to the field (see [Chapter 4](04-The-Cultural-Context-of-SRE.md#ref-ch04)). Still, it is helpful to provide a snapshot of the scope and practices that define SRE. One of the earliest attempts to do this was the hierarchy of service <a id="ref-id1007"></a>reliability [defined by Mikey Dickerson in 2013](https://sre.google/sre-book/part-III-practices) (see [Figure 1-1](#ref-ch01_fig01)). It is inspired by Maslow’s hierarchy of needs.<sup><a id="ref-id1008-marker"></a>[4](#ref-id1008)</sup>
-->

SRE 的方法和概念在不断演变。这是有意的，源于外地固有的不断改进和学习的文化（见[第 4 章](04-the-cultural-context-of-sre.md#ref-ch04) ）。提供界定 SRE 的范围和做法的简况仍然很有帮助。最早的尝试之一是服务<a id="ref-id1007"></a>可靠性[由 Mikey Dickerson 在 2013 年定义](https://sre.google/sre-book/part-III-practices)的等级（见[图 1-1](#ref-ch01_fig01)。其灵感来自 Maslow 的需求等级。<sup><a id="ref-id1008-marker"></a>[4](#ref-id1008)</sup>

<!-- English original
<a id="ref-ch01_fig01"></a>
![Diagram illustrating Dickerson's hierarchy of service reliability, starting with Monitoring as the base layer and culminating with Product at the top.](assets/sre2_0101.png)
-->

<a id="ref-ch01_fig01"></a>
![图表说明了迪克森的服务可靠性等级，从 Monitor 作为基层开始，最后产品在顶端。](assets/sre2_0101.png)

<!-- English original
**Figure 1-1. Dickerson’s hierarchy of service reliability**
-->

**图 1-1. 迪克森的服务可靠性等级**

<!-- English original
Dickerson’s<a id="ref-dichosr"></a> hierarchy includes the following layers:
-->

迪克森的<a id="ref-dichosr"></a>等级包括以下几层：

<!-- English original
**Monitoring**
-->

**监控**

<!-- English original
The base <a id="ref-id1009"></a>layer. If you don’t know whether the service is working or not, you cannot target your work effectively.
-->

基座<a id="ref-id1009"></a>层。若您不知道服务是否有效，您无法有效锁定工作目标。

<!-- English original
**Incident response**
-->

**事件响应**

<!-- English original
The <a id="ref-id1010"></a>goal of incident response is to stop the bleeding, because your users expect your service to work.
-->

事件响应的<a id="ref-id1010"></a>目标就是止血，因为您的用户期望你的服务能奏效。

<!-- English original
**Postmortem/root cause analysis**
-->

**事后复盘 / 根因分析**

<!-- English original
It’s <a id="ref-id1011"></a><a id="ref-id1012"></a>important to review what happened during an incident to learn from the event and prevent recurrence.
-->

说到这里<a id="ref-id1011"></a><a id="ref-id1012"></a>有必要回顾事件期间发生的情况，从事件中吸取教训，防止事件再次发生。

<!-- English original
**Testing and release procedures**
-->

**测试和释放程序**

<!-- English original
Lessons<a id="ref-id1013"></a><a id="ref-id1014"></a> learned should be captured in code and processes to actively prevent future outages.
-->

应在守则和程序中吸取<a id="ref-id1013"></a> <a id="ref-id1014"></a>的经验教训，以积极防止今后的服务中断。

<!-- English original
**Capacity planning**
-->

**容量规划**

<!-- English original
Plan <a id="ref-id1015"></a>for demand outpacing capacity and traffic spikes by making the service efficient and robust against externally triggered outages.
-->

计划<a id="ref-id1015"></a>通过使服务高效有力，以抵御外部引发的服务中断，满足需求，超出能力速度和交通高峰。

<!-- English original
**Development**
-->

**发展**

<!-- English original
Improve <a id="ref-id1016"></a>the service’s infrastructure through software. This includes automation scripts, backup and restore systems, and data processing pipelines, among many other solutions.
-->

<a id="ref-id1016"></a> 通过软件改善服务基础设施。这包括自动化脚本、备份和恢复系统、数据处理管道等许多其它解决方案。

<!-- English original
**Product**
-->

**产品**

<!-- English original
The <a id="ref-id1017"></a>top layer of the pyramid. The goal is to design and implement systems that deliver a reliable user experience from day zero.
-->

金字塔的<a id="ref-id1017"></a>顶层。目标是设计和实施从零日起提供可靠用户体验的系统。

<!-- English original
The Dickerson hierarchy makes a lot of sense, because the lower layers are force multipliers for the higher layers. Without monitoring, you won’t even know if your system is up, and your incident response will be random and slow. Without postmortems, you will have a hard time prioritizing the most critical <a id="ref-id1018"></a>development work.
-->

狄克森等级结构有很多意义，因为下层是高层的力乘法。无法观察，你甚至不知道你的系统是否正常，事件响应将随机而缓慢。没有事后复盘，你将很难确定<a id="ref-id1018"></a>最关键的开发工作的优先次序。

<!-- English original
However, the hierarchy no longer captures the full breadth of production health today. Some topics like capacity planning are very prominent while other, equally important topics like data integrity get lumped under the development layer. Additionally, the lower three (and visually biggest) layers can be perceived as mainly reactive and operational, whereas the proactive engineering approach plays a smaller role.
-->

然而，等级制度已经无法掌握当今生产健康的全部广度。容量规划等一些话题非常突出，而数据完整性等其他同样重要的议题则在开发层下被拼凑起来。此外，低三层（和视最大）层可被视为主要反应性和可操作性，而主动性的工程方法的作用较小。

<!-- English original
Today, the focus <a id="ref-hierprodhlth"></a>of production health has shifted more toward design and preparedness instead of crisis management. IT operations function as a sociotechnical system whose health is defined not only by what you do but also by how you do it. Organizational culture is implicit within Dickerson’s hierarchy, but this is a fundamental factor for success. Given these limitations, we propose a revised hierarchy of production health, shown in [Figure 1-2](#ref-ch01_fig02).
-->

今天，生产保健的重点<a id="ref-hierprodhlth"></a>已更多地转向设计和准备，而不是危机管理。IT 操作功能为社会技术系统，其健康不仅由你做什么，也由你怎么做来定义。组织文化隐含在迪克森的等级体系中，但这却是成功的根本因素。鉴于这些限制，我们提议修改生产保健的等级，如[图 1-2](#ref-ch01_fig02)所示。

<!-- English original
<a id="ref-ch01_fig02"></a>
![Diagram illustrating a modern hierarchy of production health with layers from sociotechnical foundations at the base to emergent reliability at the top.](assets/sre2_0102.png)
-->

<a id="ref-ch01_fig02"></a>
![图表说明生产健康现代层次，底部有社会技术基层，顶端有涌现的可靠性。](assets/sre2_0102.png)

<!-- English original
**Figure 1-2. A modern hierarchy of production health**
-->

**图 1-2. 现代生产卫生等级**

<!-- English original
The layers of the revised hierarchy, from most basic to most advanced, are as follows:
-->

经修订的等级从最基本的到最先进的层次如下：

<!-- English original
**Sociotechnical foundations**
-->

**社会技术基金会**

<!-- English original
A working <a id="ref-soctech_prodhlth"></a>organizational culture, based upon psychological safety and continuous improvement, is essential for production health. It is a key enabler for all layers above it.
-->

以心理安全感和不断改进为基础的工作<a id="ref-soctech_prodhlth"></a>组织文化对生产健康至关重要。它是它上面所有层的关键助推器。

<!-- English original
**Situational awareness**
-->

**了解情况**

<!-- English original
Monitoring <a id="ref-id1019"></a>is only one of many tools in the SRE’s toolbox to guide their actions. Observability provides a much broader view into production systems. Awareness of operational workload and business goal alignment are important, too.
-->

监控<a id="ref-id1019"></a>只是 SRE 工具箱中许多工具之一，用以指导他们的行动。可观测性为生产系统提供了更广阔的视野。了解业务工作量和业务目标的一致性也很重要。

<!-- English original
**Continuous preparedness**
-->

**持续准备**

<!-- English original
Incident<a id="ref-id1020"></a> management and postmortems are part of a bigger effort to minimize the impact of outages and prevent similar outages in the future, or even whole classes of similar problems. Training and documentation are other tools for making emergency preparedness more proactive.
-->

事件<a id="ref-id1020"></a>管理和事后复盘是更大努力的一部分，目的是最大限度地减少服务中断的影响，防止将来出现类似的服务中断，甚至防止出现所有类的类似问题。培训和文件是使应急准备更加积极主动的其他工具。

<!-- English original
**Infrastructure design**
-->

**基础设施设计**

<!-- English original
Engineering the <a id="ref-id1021"></a>environment the service operates in is a powerful tool to improve production health. Infrastructure is a broad field that includes release procedures (continuous integration and deployment), testing, data integrity, capacity planning, automation, and much more.
-->

工程设计服务所运行的<a id="ref-id1021"></a>环境是改善生产健康的一个有力工具。基础设施是一个广泛的领域，包括发布程序（连续集成和部署），测试，数据完整性，容量规划，自动化等等。

<!-- English original
**Resilient products**
-->

**耐力产品**

<!-- English original
Production <a id="ref-id1022"></a>health starts at the very beginning of the software development lifecycle, during requirements gathering and design. Delivery of resilient, working products is the fundamental goal of production health.
-->

生产<a id="ref-id1022"></a>的健康始于软件开发生命周期的开始，在要求收集和设计期间。提供有复原力的、工作的产品是生产健康的基本目标。

<!-- English original
**Emergent reliability**
-->

**涌现的可靠性**

<!-- English original
The ultimate<a id="ref-id1023"></a> aim is to make production health inherent to all infrastructure, development, processes, and culture. Software then becomes reliable by default, and the effort spent on the lower layers is greatly reduced.
-->

最终<a id="ref-id1023"></a>目标是让基础设施、开发实践、流程和文化共同支撑生产系统的健康运行。这样，软件默认就能可靠运行，团队在下层投入的精力也会大幅减少。

<!-- English original
The following sections <a id="ref-id1024"></a>discuss each layer in more detail, and many chapters of this book explore the specific topics that make up these layers.

> **Warning**
>
> It is important to note that you don’t need to fully complete a layer before moving on to the next. In fact, you will probably never be completely done with any of the layers. However, reaching a certain level of maturity at a lower layer will make progress in the higher layers substantially easier to achieve. Try making your pyramid broader and taller in parallel, but avoid an inverted pyramid. It is likely that you’re wasting energy when you don’t have sufficient foundations.
-->

以下各节<a id="ref-id1024"></a>更详细地讨论每一层，本书的许多章节探讨了构成这些层的具体专题。

> **警告**
>
> 需要注意的是，你不需要在进入下一个阶段之前完成一个层次。事实上，你可能永远不会完全完成任何一层。然而，在较低层达到一定的成熟程度，将使较高层的进展变得容易得多。试着把你的金字塔扩大，并列高，但避免倒置金字塔。可能你没有足够的基础，

<!-- English original
<a id="sec-4"></a>
-->

<a id="sec-4"></a>

<!-- English original
### Sociotechnical Foundations
-->

### 社会技术基础

<!-- English original
A quote commonly (mis)attributed to <a id="ref-id1025"></a>Peter Drucker is that “culture eats strategy for breakfast.”<sup><a id="ref-id1026-marker"></a>[5](#ref-id1026)</sup> No matter how brilliant your strategic initiative, it will most likely fail if <a id="ref-prodhlth_soctecfnd"></a><a id="ref-id1027"></a><a id="ref-id1028"></a>it is at odds with your organization’s <a id="ref-id1029"></a><a id="ref-id1030"></a>culture. The shared norms, core values, and behavioral patterns of the organization are an enormous background force that is hard to work against. Changing culture may seem like a daunting task, but it is doable when you focus on actions and behavioral patterns. Start small by improving processes opportunistically, as behavior shapes culture over time.
-->

通常，一个写给<a id="ref-id1025"></a> Peter Drucker 的（错误）引文是“文化吃早餐战略 ”。<sup><a id="ref-id1026-marker"></a>[5](#ref-id1026)</sup>不管你的战略举措多么辉煌，如果<a id="ref-prodhlth_soctecfnd"></a> <a id="ref-id1027"></a> <a id="ref-id1028"></a>与你的组织<a id="ref-id1029"></a> <a id="ref-id1030"></a>文化相悖，它很可能失败。该组织的共同规范，核心价值观，行为模式，是难以克服的巨大背景力量。改变文化可能看起来是一项艰巨的任务，但当你专注于行动和行为模式时，它是可以实现的。开始小过程的机会性改进，因为行为塑造文化随着时间的推移。

<!-- English original
The most important <a id="ref-id1031"></a>cultural tenets for production health are psychological safety, <a id="ref-id1032"></a>blamelessness, and <a id="ref-id1033"></a>trust. If engineers are afraid to speak up, fear retaliation when flagging problems, or expect blame games, they will be reluctant to take risks and take on production problems. Trust is essential for cross-functional collaboration between operations and development and cross-organizational collaboration between teams responsible for different systems that depend on each other. For more information about psychological safety and effective teams, check out Google’s [Project Aristotle](https://oreil.ly/1An6x).
-->

生产健康最重要的<a id="ref-id1031"></a>文化信条是心理安全感，<a id="ref-id1032"></a>无责，以及<a id="ref-id1033"></a>信任。如果工程师害怕大话大说，害怕在标榜问题时遭到报复，或者期望指责游戏，他们就会不愿冒险，承担生产问题。信任对于业务与发展之间的跨职能协作以及负责不同系统、相互依存的团队之间的跨组织协作至关重要。有关心理安全感及有效团队的更多信息，请查看 Google 的[亚里士多德项目](https://oreil.ly/1An6x)。

<!-- English original
A shared culture of continuous improvement and learning is essential to keep the momentum going and make change sustainable. When a team does not believe that things need to improve and that everyone is willing to do their part, any change will require a lot of effort, and the team may ignore or even actively push back against it. A focus on the user helps rally the team behind necessary changes. A culture of excellence helps continuously push the boundaries and challenge the status quo. Short feedback loops, similar to what is common in Agile development,<sup><a id="ref-id1034-marker"></a>[6](#ref-id1034)</sup> make improvements timely and keep the organizational overhead manageable.
-->

持续改进和学习的共同文化对于保持势头和使变革可持续至关重要。当一个团队认为事情需要改善，每个人都愿意尽自己的一份力量时，任何改变都需要付出很大努力，团队可能忽略甚至积极推后。关注用户有助于团队在必要修改后凝聚力量。优秀文化有助于不断推进边界，挑战现状。短反馈循环，类似于 Agile 开发中常见的循环，<sup><a id="ref-id1034-marker"></a>[6](#ref-id1034)</sup>使改进及时，并保持组织管理费的可控性。

<!-- English original
Employees also need to feel empowered and encouraged to take action. Organizational silos and a lack of a shared feeling of responsibility impede attempts to bridge the gap between development and operations. Production experts need to feel seen in the development process, and product developers should not feel that the operations team is always getting in the way. It is important to align incentives and reward employees for taking action to improve production health.
-->

雇员还需要感到自己有权采取行动，并鼓励他们采取行动。组织孤立和缺乏共同的责任感阻碍了缩小发展与业务之间差距的努力。生产专家要感受到开发过程中的面貌，产品开发人员不应感到操作团队总是在阻碍。必须调整奖励措施，奖励采取行动改善生产健康的雇员。

<!-- English original
While here we describe the ideal state of organizational culture, we also acknowledge that perfect can be the enemy of good. The important aspect is to acknowledge the value of this foundation and work to continuously improve it over time. Read more about how culture enables SRE’s success in [Chapter 4](04-The-Cultural-Context-of-SRE.md#ref-ch04).
-->

我们在这里描述组织文化的理想状态的同时，我们也承认完美可以是善的敌人。重要的方面是承认这一基础的价值，并努力不断加以改进。更多关于文化如何能 SRE 成功[第 4 章](04-the-cultural-context-of-sre.md#ref-ch04)。

<!-- English original
An SRE function can play a crucial role in shaping the organizational culture around IT operations. SREs serve as custodians of reliability culture in the broader organization and evangelize reliability principles among their partners. However, SRE never aims for absolute reliability at all costs. The SRE mission is to help product developers deliver better products to users. Better means both reliable and feature-rich. SRE can scale its impact by helping product developers gain a deeper understanding of production systems. For example, gradual rollouts allow for deploying risky changes with little negative impact, while gaining confidence in the system. “Teaching to fish instead of providing fish” creates a production health culture far beyond the direct sphere of the SRE team. See [Chapter 7](07-SRE-Engagement-Models.md#ref-ch07) for more details on the collaboration between SRE and product development.
-->

SRE 功能在围绕 IT 业务塑造组织文化方面可以发挥关键作用。SRE 充当更广泛的组织中可靠性文化的守护者，并在合作伙伴中宣传可靠性原则。然而，SRE 从未不惜一切代价地追求绝对的可靠性。SRE 任务旨在帮助产品开发者向用户提供更好的产品。更好的意味着可靠和丰富的特征。SRE 可以通过帮助产品开发者更深入地了解生产系统来扩大其影响。例如，逐步推出可以进行风险变化，但影响不大，同时对系统赢得信心。“训练捕鱼而不是提供鱼”创造了一种生产保健文化，远远超出了 SRE 团队的直接范围。有关 SRE 与产品开发合作的更多细节，见[第 7 章](07-sre-engagement-models.md#ref-ch07)。

<!-- English original
Getting started is <a id="ref-id1035"></a><a id="ref-id1036"></a>often the hardest part. For practical tips on how to begin your SRE journey and chart your own unique path through the production health hierarchy, check out the advice in [“Practical Considerations”](04-The-Cultural-Context-of-SRE.md#ref-ch04_practical_considerations). In addition, the *Enterprise Roadmap to SRE* report<sup><a id="ref-id1037-marker"></a>[7](#ref-id1037)</sup> dives deeper into the specific challenges engineers face when adopting SRE in their organization.
-->

开始是<a id="ref-id1035"></a> <a id="ref-id1036"></a> 经常是最难的。如何开始 SRE 旅程，如何通过生产健康等级来规划自己独特的路径，请查看[“实际考虑”](04-the-cultural-context-of-sre.md#ref-ch04_practical_considerations)中的建议。此外，*企业路线图至 SRE*报告<sup><a id="ref-id1037-marker"></a>[7](#ref-id1037)</sup>更深入地深入到工程师在组织中采用 SRE 时所面临的具体挑战。

<!-- English original
<a id="ref-ch01_situational_awareness"></a>
-->

<a id="ref-ch01_situational_awareness"></a>

<!-- English original
<a id="sec-5"></a>
-->

<a id="sec-5"></a>

<!-- English original
### Situational Awareness
-->

### 态势感知

<!-- English original
You can <a id="ref-sitawr_prodhlth"></a><a id="ref-prodhlth_sitawr"></a>improve production health only when you understand what is actually broken. Without clear information, actions will be random and ineffective. Guessing what needs to be improved leads to premature optimization, which leads to unnecessary complexity. When you don’t have visibility into production health and don’t get automatically notified of issues, you will be caught off guard and doomed to reactive firefighting. Ideally, you should become aware of production issues before your users notice them.
-->

只有在你明白什么是实际破损的时，<a id="ref-sitawr_prodhlth"></a> <a id="ref-prodhlth_sitawr"></a>才能改善生产健康。没有明确的信息，行动将是随机的，也是无效的。猜测需要改进的是什么导致过早优化，这导致不必要的复杂性。将无法自觉地控制，并注定会引发火灾。理想的情况是，在用户注意到制作问题之前，您应该先意识到这些问题。

<!-- English original
Many foundational SRE methods aim to improve situational awareness. Observability <a id="ref-id1038"></a>provides monitoring of relevant production metrics, logs of system activity, and traces of execution paths through systems. These are essential for troubleshooting production issues and determining the factors that contribute to outages. See [Chapter 9](09-Observability-and-Monitoring.md#ref-ch09) for more information. SLOs <a id="ref-id1039"></a>are a powerful mechanism for transforming user happiness from an abstract value into something measurable in your production systems. They are discussed in [Chapter 8](08-Service-Level-Objectives.md#ref-ch08), but it’s worth mentioning alerting and dashboards here. Alerting notifies you automatically of SLO violations and other critical metric changes. Dashboards let you slice and dice the data to gain a deeper understanding of the situation.
-->

许多基本 SRE 方法旨在提高对情况的认识。可观测性 <a id="ref-id1038"></a>通过系统对相关的生产指标，系统活动日志，以及执行路径的痕迹进行监控。这对于解决生产问题和确定造成服务中断的因素至关重要。更多信息请参见[第 9 章](09-observability-and-monitoring.md#ref-ch09)。SLO <a id="ref-id1039"></a>是将用户幸福从抽象值转化为在你的制作系统中可以测量的东西的强大机制。讨论内容如下：[第 8 章](08-service-level-objectives.md#ref-ch08)，但值得一提的是，告警和仪表板在这里。告警自动通知您 SLO 违规情况和其他重要度量变化。盘子让你切片和骰子数据来加深对情况的理解。

<!-- English original
Aside from keeping an eye on the health of systems, you also need to keep track of toil. Toil <a id="ref-id1040"></a>is the kind of work tied to running a production service that tends to be manual, repetitive, automatable, tactical, and devoid of enduring value, and it scales linearly as a service grows. Operational overload<a id="ref-id1041"></a> can trigger a chain reaction that undermines production health and is bad for the team that is being overloaded. To ensure enough time for engineering work, Google SRE sets a threshold of no more than 50% operational work, though in practice we aim for much lower, as it’s a threshold and not a target. Operational overload can take many forms. The most obvious are on-call (pager alerts) and on-duty (processing system tickets), but manual release management, maintenance, and service turn-up or migration can also cause substantial toil. Getting an exact number for time spent on toil is practically impossible, but having at least some metrics—such as number of outages, ticket throughput, and a coarse approximation of maintenance work—is important for situational awareness. Otherwise, there is a significant risk that threats to team health will not be detected in time.
-->

除了注意系统的健康，你还需要注意琐务的追踪。琐务 <a id="ref-id1040"></a>是一类与经营一种生产服务相关的工作，这种生产服务往往具有手工，重复性，可自动，战术性，没有持久价值，随着服务的增长，它会线性地进行规模化。操作超载<a id="ref-id1041"></a>可以引发链式反应，破坏生产健康，对被超载的团队不利。以保障工程工程工作足够时间，Google SRE 设定了不超过 50%的操作工作门槛，尽管实际上我们的目标是要低得多，因为它是一个门槛而不是目标。操作超载可采取多种形式。最明显的是值班（页码告警）和值班（处理系统票），但人工发布管理，维护，服务转机或迁移也会导致大量琐务。获取琐务所用时间的确切数字实际上是不可能的，但至少要用一些衡量标准——例如服务中断的数量、票价、以及粗略的维修工作近似值——对于了解情况很重要。否则，将出现无法及时发现对团队健康的威胁的重大风险。

<!-- English original
However, keeping systems healthy and ensuring that the team is not overloaded are not the only concerns. Situational awareness also means having a clear understanding of business priorities, which requires close collaboration between SRE and its partners in product development and product management. Common tools are shared objectives and key results (OKRs), a healthy cadence of sync meetings, and shared projects. SLOs also can help align stakeholders on which reliability levels the business needs. Additionally, measuring feature velocity helps clarify whether SRE is an enabler for developer productivity. If the SRE team does not understand the business priorities and act accordingly, it may quickly become sidelined, making it irrelevant to the business.
-->

然而，保持系统健康并确保团队不超负荷并非唯一的关切。了解情况还意味着要明确了解业务优先事项，这需要 SRE 与其合作伙伴在产品开发和产品管理方面进行密切合作。共同的工具是共同目标和关键成果（OKRs）、同步会议的健康密集性和共享项目。SLO 还可以帮助调整利益相关方，在它上可靠性能达到业务需要的水平。此外，测量特性速度有助于澄清 SRE 是否是开发者生产力的促进因素。如果 SRE 团队不了解业务重点并相应采取行动，则可能会很快被置之不理，使其与业务无关。

<!-- English original
Overall, situational <a id="ref-id1042"></a><a id="ref-id1043"></a>awareness is a foundation that informs what actions are the most important and useful. Investing in situational awareness can be existential. Without it, the team—or the product it is supporting—is at substantial risk of complete failure.
-->

总体而言，对情况<a id="ref-id1042"></a> <a id="ref-id1043"></a>的认识是了解哪些行动最重要和最有用的基础。投资于对情况的认识可以是存在的。如果没有这种机制，团队——或其支持的产品——就很有可能完全失败。

<!-- English original
<a id="sec-6"></a>
-->

<a id="sec-6"></a>

<!-- English original
### Continuous Preparedness
-->

### 持续准备

<!-- English original
Minimizing the <a id="ref-conprep_prodhlth"></a><a id="ref-prodhlth_conprep"></a>impact of incidents on user happiness is at the core of the SRE mission. The impact can be reduced along three dimensions: the length, frequency, and scope of the incident. The length of an incident can be minimized through quick detection (see [“Situational Awareness”](#ref-ch01_situational_awareness)) and quick mitigation. For the latter, a fast and effective incident management strategy is key. Preparedness means that the on-call engineers are properly trained (see [Chapter 5](05-SRE-Hiring-Training-and-Career-Management.md#ref-ch05)) and there are clear processes and roles (see [Chapter 10](10-Incident-Management-and-On-Call.md#ref-ch10)). A well-prepared incident response <a id="ref-id1044"></a>can dramatically reduce the duration of the impact on users.
-->

尽量减少事件对用户幸福的<a id="ref-conprep_prodhlth"></a> <a id="ref-prodhlth_conprep"></a>影响是 SRE 任务的核心。影响可以沿着三个维度来减小：事件的长度，频率和范围。通过快速探测（见[“了解情况”](#ref-ch01_situational_awareness)）和快速减缓，可以将事件长度降到最低。对后者而言，快速有效的事件管理战略是关键。准备意味着值班工程师得到适当的培训（见[第 5 章](05-sre-hiring-training-and-career-management.md#ref-ch05)），并且有明确的流程和作用（见[第 10 章](10-incident-management-and-on-call.md#ref-ch10)。准备良好的事件响应 <a id="ref-id1044"></a>可以大幅缩短对用户的影响时间。

<!-- English original
However, the SRE work does not stop there. The real work begins with understanding the reasons for the outage and identifying contributing factors. Writing a postmortem and defining actions to improve the service help prevent recurrence of the same type of outage (see [Chapter 11](11-Learning-from-Incidents.md#ref-ch11)). A well-coordinated follow-up to incidents reduces the frequency of future outages. Additionally, it can lead to changes in system design, like introducing additional failure domains or supporting the graceful degradation of nonessential features, that also reduce the scope of an outage. If only a subset of the user base is affected by an outage or only a subset of the functionality becomes unavailable, then user impact is smaller.
-->

然而，SRE 的工作并没有就此停止。真正的工作首先要了解服务中断的原因，并找出促成因素。写一个事后复盘，定义改进服务的行动有助于防止同类型服务中断的重现（见[第 11 章](11-learning-from-incidents.md#ref-ch11)。对事件采取协调良好的后续行动，减少了未来服务中断的频率。此外，它还可能导致系统设计的变化，例如引入额外的故障域或支持非基本特性的优雅降级，从而也缩小服务中断的范围。如果用户基础中只有子集受到服务中断的影响，或者只有子集功能变得无法使用，那么用户影响就较小了。

<!-- English original
Finally, proactive risk management <a id="ref-id1045"></a>enables engineering to identify and control risks in the application. A systematic analysis of the control flows can uncover corner cases that break the application. STPA and CAST are methodologies that enable SREs to uncover such faults in the application logic. See [Chapter 12](12-Safety-Engineering-for-SRE-with-STPA-and-CAST.md#ref-ch12) for more details.
-->

最后，主动风险管理<a id="ref-id1045"></a>使工程能够识别和控制应用程序中的风险。对控制流动进行系统分析，可以发现打破应用的角落案例。STPA 和 CAST 是使 SRE 能够发现应用逻辑中这种缺陷的方法。详情见[第 12 章](12-safety-engineering-for-sre-with-stpa-and-cast.md#ref-ch12)。

<!-- English original
Continuous preparedness is a great illustration of how SRE combines operations and engineering. Being on-call is not the purpose of SRE. It is a means to an end that enables SRE to improve the long-term reliability of the service. SRE’s operational work informs engineering and design work, amplifying SRE’s impact. It becomes a continuous element in the <a id="ref-id1046"></a><a id="ref-id1047"></a>software development lifecycle. That is why continuous preparedness is an important layer in the hierarchy.
-->

持续准备是 SRE 如何将操作和工程结合起来的有力例证。成为值班不是 SRE 的目的。这是一种实现目的的手段，使 SRE 能够提高服务的长期可靠性。SRE 的业务工作为工程和设计工作提供了信息，扩大了 SRE 的影响。它成为<a id="ref-id1046"></a> <a id="ref-id1047"></a>软件开发生命周期中的一个连续元素。这就是为什么持续的准备是等级制度的重要一层。

<!-- English original
<a id="sec-7"></a>
-->

<a id="sec-7"></a>

<!-- English original
### Infrastructure Design
-->

### 基础设施设计

<!-- English original
The layers below <a id="ref-infrdsgn_prodhlth"></a><a id="ref-prodhlth_infrdsgn"></a>infrastructure design enable SRE teams to understand what is wrong and apply mitigation strategies. The real virtuous cycle starts when this understanding is turned into engineering efforts. The best starting point is to improve the infrastructure of the service. Modern production environments are complex ecosystems in themselves (see [Chapter 3](03-Trends-in-Production.md#ref-ch03)). The production environment of a service may include infrastructure like Kubernetes for container orchestration and many other components that enable the service to run reliably, efficiently, and scalably.
-->

<a id="ref-infrdsgn_prodhlth"></a> <a id="ref-prodhlth_infrdsgn"></a>基础设施设计下面的层层使 SRE 团队能够了解什么是错的，并应用缓解策略。真正的良性循环始于这种理解转化为工程努力。最好的起点是改善服务基础设施。现代生产环境本身是复杂的生态系统（见[第 3 章](03-trends-in-production.md#ref-ch03).）。服务生产环境可能包括诸如 Kubernetes 等用于集装箱管弦的基础设施以及使服务能够可靠、高效和可扩展运行的许多其他组件。

<!-- English original
A well-designed infrastructure is key to making a service operable. The opportunities to improve the infrastructure through engineering are numerous, but we’ve found the following to be the most important:
-->

设计良好的基础设施是服务可操作性的关键。改善基础设施的机会很多，但我们发现以下是最重要的：

<!-- English original
**Release management**
-->

**发行管理**

<!-- English original
Changes <a id="ref-id1048"></a>are often named as the number one reason for outages. A robust release mechanism can minimize this risk. Using modern continuous integration/continuous deployment (CI/CD) practices and incremental rollouts that start with a small fraction of the service’s capacity and validate the release before continuing the rollout reduces the toil of rollouts and helps detect faults before a full-scale outage occurs. Trunk-based development reduces the complexity of release management. Many small releases not only improve feature velocity but make each release less risky.
-->

变化 <a id="ref-id1048"></a> 经常被命名为 服务中断 的第一个原因。强有力的释放机制可以将这一风险降到最低。采用现代连续集成/连续部署（CI/CD）做法和渐进式推出，从服务能力的一小部分开始，并在继续推出前验证发行，减少推出的琐务，帮助在全面服务中断出现前检测断层。以特伦克为基础的开发降低了发行管理的复杂性。许多小的释放不仅改善了特征速度，而且使每次释放的风险都降低。

<!-- English original
**Config management**
-->

**配置管理**

<!-- English original
Config <a id="ref-id1049"></a>changes can cause outages as easily as binary releases. Version control and code reviews for configuration data (so-called GitOps<sup><a id="ref-id1050-marker"></a>[8](#ref-id1050)</sup>) ensure that configuration data benefits from the same mechanisms that are commonly used for application code. Feature flags that can enable and disable new feature code help decouple feature development from the rollout.
-->

配置 <a id="ref-id1049"></a> 变化可以像二进制释放一样容易地导致 服务中断。版本控制和配置数据代码审查（即所谓的 GitOps <sup><a id="ref-id1050-marker"></a>[8](#ref-id1050)</sup>）确保配置数据从通常用于应用代码的相同机制中受益。能够启用和禁用新功能代码的特性旗有助于将特性开发从推出中解开。

<!-- English original
**Data management**
-->

**数据管理**

<!-- English original
The <a id="ref-id1051"></a>irrecoverable loss or corruption of user data can result in immense reputational damage and financial loss, or even be fatal for products. Monitoring data integrity problems and being able to restore data from backups are essential for any service that deals with valuable user data. See [Chapter 16](16-Data-Management.md#ref-ch16) for details.
-->

<a id="ref-id1051"></a>无法挽回的用户数据丢失或腐败，可能造成巨大的声誉损害和财务损失，甚至对产品来说都是致命的。监控数据完整性问题和能够从备份中恢复数据，对于处理宝贵的用户数据的任何服务都至关重要。详情见[第 16 章](16-data-management.md#ref-ch16)。

<!-- English original
**Capacity management**
-->

**能力管理**

<!-- English original
As a <a id="ref-id1052"></a>service scales, the management of machine resources becomes important. Sufficient capacity is a prerequisite for running reliably. Just-enough capacity is critical for running efficiently. For bigger services, capacity management often requires planning ahead. Additional infrastructure helps make the best use of the available resources: load balancing minimizes hotspots, throttling reduces the impact of heavy users, denial-of-service (DoS) protection defends against attacks that aim to overload the service. See [Chapter 15](15-Capacity-Planning.md#ref-ch15) for details.
-->

作为<a id="ref-id1052"></a>服务规模，机器资源管理变得重要。足够的能力是可靠运行的先决条件。足够能力对于高效率地运作至关重要。对于更大的服务，能力管理往往需要提前规划。额外的基础设施有助于最佳利用现有资源：负载均衡将热点降到最低，节流会减少重用户的影响，拒绝服务（DoS）保护可以防御旨在超载服务的攻击。详情见[第 15 章](15-capacity-planning.md#ref-ch15)。

<!-- English original
**Production testing**
-->

**生产测试**

<!-- English original
Testing <a id="ref-id1053"></a><a id="ref-id1054"></a>mechanisms enable the system operators to discover issues before the users do. In addition to classic unit and integration tests, tests in production in the form of probers or fault-injection testing (known as chaos engineering<sup><a id="ref-id1055-marker"></a>[9](#ref-id1055)</sup>) can find problems in the service systematically. Load testing helps inform capacity planning about the scalability limits of the service. See [Chapter 14](14-Testing.md#ref-ch14) for details.
-->

测试<a id="ref-id1053"></a> <a id="ref-id1054"></a>机制使得系统操作员能够在用户之前发现问题。除了经典的单元和集成测试外，在生产中以探针或故障注入测试（称为混沌工程<sup><a id="ref-id1055-marker"></a>[9](#ref-id1055)</sup>）的形式进行的测试，可以在服务中系统地发现问题。负载测试有助于让容量规划了解服务的可扩展性限制。详情见[第 14 章](14-testing.md#ref-ch14)。

<!-- English original
**Observability**
-->

**可观测性**

<!-- English original
Strictly <a id="ref-id1056"></a>speaking, observability is already covered in the situational awareness layer. However, it is worth mentioning that the observability tooling is part of the infrastructure and should receive the same design attention and engineering as the other topics discussed here.
-->

严格地说<a id="ref-id1056"></a>，可观测性已经覆盖在情境意识层中。然而，值得一提的是，可观测性工具化是基础设施的一部分，应当与本文讨论的其他专题一样，得到同样的设计和工程关注。

<!-- English original
Ideally, infrastructure design goes hand in hand with the design of the application itself. While it is possible to retrofit better infrastructure to an existing service, shifting the infrastructure left in the <a id="ref-id1057"></a>software development lifecycle leads to better outcomes, fewer complications, and less firefighting later.
-->

理想的情况是，基础设施设计与应用程序本身的设计同时进行。虽然可以将更好的基础设施改造为现有的服务，但将<a id="ref-id1057"></a>软件开发生命周期中留下的基础设施转换为其他基础设施，可以带来更好的成果，减少复杂情况，减少以后的消防工作。

<!-- English original
Infrastructure benefits immensely from <a id="ref-id1058"></a>automation. Traditional operations require significant human toil due to the lack of automation. Aside from the cost of labor, this blocks other benefits. For example, if every release requires a day of work, it is impractical to do daily releases. Additionally, automation is much more consistent than manual operations, which helps avoid human errors that lead to outages.
-->

基础设施从<a id="ref-id1058"></a>自动化中大有裨益。传统操作由于缺乏自动化，需要大量的人类琐务。除了劳动成本之外，这还阻碍了其他福利。例如，如果每次释放都需要一天的工作，那么每天释放是不切实际的。此外，自动化比手工操作要一致得多，这有助于避免导致服务中断的人为错误。

<!-- English original
Sometimes it makes sense to evolve simple automation scripts to actual production tools. This is especially the case when the same automation is applicable across many services. See [Chapter 13](13-Automation-and-Tooling.md#ref-ch13) for more details.
-->

有时将简单的自动化脚本演化为实际制作工具也是有道理的。当许多服务都适用同样的自动化时，情况尤其如此。详情见[第 13 章](13-automation-and-tooling.md#ref-ch13)。

<!-- English original
Good infrastructure <a id="ref-id1059"></a><a id="ref-id1060"></a>design simplifies the ecosystem instead of adding complexity. It standardizes the infrastructure across services. Well-designed infrastructure should not be a burden for developers and operators; instead, it should help accelerate their work and make the service more robust.
-->

良好的基础设施<a id="ref-id1059"></a> <a id="ref-id1060"></a>设计简化了生态系统，而不是增加了复杂性。它将各服务部门的基础设施标准化。设计良好的基础设施不应成为开发者和运营者的负担；相反，它应有助于加快他们的工作，使服务更加健全。

<!-- English original
<a id="sec-8"></a>
-->

<a id="sec-8"></a>

<!-- English original
### Resilient Products
-->

### 有韧性的产品

<!-- English original
Great infrastructure <a id="ref-id1061"></a><a id="ref-id1062"></a>can be a huge advantage, but it has limits. Some hurdles can only be overcome in the application code itself. When a service already has a decent infrastructure, redesigning aspects of the application code or architecture can achieve transformational improvements.
-->

伟大的基础设施<a id="ref-id1061"></a> <a id="ref-id1062"></a>可以是一个巨大的优势，但它有限度。某些障碍只能通过应用代码本身来克服。当某项服务已经拥有了体面的基础设施时，重新设计应用代码或架构的方面可以实现转型改进。

<!-- English original
A service that is designed to be inherently resilient can achieve much higher levels of availability, performance, scalability, and efficiency. However, this goal requires close collaboration between the SREs, the application developers, and the service’s architects. Sometimes the necessary changes can be done incrementally, and sometimes it is better to engage early in the design of a new service or a major revamp of the application. Either way, the specific improvements and designs are typically highly application-specific.
-->

设计成具有内在复原力的服务可以实现更高水平的可用性，性能，可伸缩性和效率。然而，这一目标需要 SRE，应用程序开发者，以及服务的设计师之间的密切合作。有时可以逐步进行必要的修改，有时更应该及早参与新服务的设计或应用程序的重大改造。无论哪种方式，具体的改进和设计通常都高度针对应用。

<!-- English original
One opportunity is to reduce the blast radius of service disruptions in terms of users impacted, downtime, and functionality lost. Splitting the service into multiple independent failure domains reduces the risk of global outages. When only a single cloud region is down, only the users of that region are affected by the outage. Horizontal scaling across many servers can mask the impact of individual servers failing through automated failover. Graceful degradation, where noncritical features are disabled instead of the service failing completely, is another useful technique. For example, when the profile picture service in a social media application is broken, pages could still load, just without the profile pictures.
-->

一个机会是减少服务中断的影响范围，即用户受到影响、停机时间和功能丧失。将服务拆分为多个独立故障域，可以降低全球服务中断的风险。 。当只有一个云区下降时，只有该地区的用户受到服务中断的影响。横向放大跨越许多服务器，可以通过自动故障来掩盖单个服务器故障的影响。另一种有用的技术是，在非关键特性被禁用而不是服务完全失败的情况下，退化是极其严重的。例如，当社交媒体应用程序中的配置图片服务被打破时，页面仍然可以加载，只是没有配置图片。

<!-- English original
Another opportunity is the simplification of the service. Complexity in terms of architecture, technical debt, and dependencies (even worse: circular dependencies) not only increases the risk of outages but also makes it harder to debug and mitigate them. Unnecessary dependencies on upstream services are especially prone to increasing the complexity and risk to the service.
-->

另一个机会是简化服务。建筑，技术债务的复杂度，以及依赖性（甚至更糟糕的是：循环依赖性）不仅增加了服务中断的风险，而且使得调试和减轻它们更加困难。对上游服务的不必要依赖特别容易增加服务的复杂性和风险。

<!-- English original
See [Chapter 17](17-Designing-for-Resilience.md#ref-ch17) for an in-depth discussion of resilience principles.
-->

关于韧性原则的深入讨论，见[第 17 章](17-designing-for-resilience.md#ref-ch17)。

<!-- English original
<a id="sec-9"></a>
-->

<a id="sec-9"></a>

<!-- English original
### Emergent Reliability
-->

### 涌现的可靠性

<!-- English original
Good coverage of <a id="ref-id1063"></a><a id="ref-id1064"></a><a id="ref-id1065"></a>the layers up to and including resilient products yields highly reliable products and smooth operations. However, these outcomes require continued conscious effort. When focus and discipline wane, the situation will likely deteriorate. The ultimate goal is to establish an ecosystem that is reliable by default.
-->

<a id="ref-id1063"></a> <a id="ref-id1064"></a> <a id="ref-id1065"></a>的覆盖范围很广，包括具有弹性的产品，其产品可产生高度可靠的产品，并能够顺利运作。然而，这些成果需要继续作出有意识的努力。当焦点和纪律松懈时，情况可能恶化。最终目标是建立一个默认可靠的生态系统。

<!-- English original
In some cases this goal can be achieved on a technical level. Production platforms that make it easy to design, build, and operate reliable software without custom solutions reduce the burden on engineering teams. If the platform makes a certain class of failures impossible, developers no longer need to worry about it. A well-designed production infrastructure can enforce many best practices (see [Chapter 18](18-Platform-Engineering-in-SRE.md#ref-ch18)).
-->

在某些情况下，这一目标可以在技术一级实现。生产平台使得设计，建造，操作不需自定义解决方案的可靠软件变得容易，减轻了工程团队的负担。如果平台使得某类故障无法实现，开发者就不再需要担心了。设计良好的生产基础设施可以实施许多最佳做法（见[第 18 章](18-platform-engineering-in-sre.md#ref-ch18) ）。

<!-- English original
When it is not possible to completely eliminate a failure class, it is often possible to at least monitor that the systems comply with best practices. For example, it may not always be possible to enforce incremental rollouts, but a global update may be identifiable from the production logs. Typically, teams do not violate best practices intentionally. They either don’t know about them or don’t realize that they aren’t compliant.
-->

如果无法完全消除一个故障类别，往往至少可以监控这些系统是否符合最佳做法。例如，可能并不总是能够逐步推广，但可从生产日志中找到全球更新。通常，团队不会故意违反最佳做法。或不知道自己是否遵守。

<!-- English original
Another important angle is to empower product developers to do the right thing. SREs cannot be everywhere all the time. It is much more powerful to educate developers than to actively drive all of the reliability work. As the saying goes, “Give a man a fish and you feed him for a day. Teach a man to fish and you feed him for a lifetime.” There will always be situations where a production expert is needed, but developers can solve many day-to-day challenges themselves. A basic understanding of production systems is as much part of a modern software engineer’s responsibilities as fundamental knowledge of testing, security, and user experience.
-->

另一个重要角度是赋予产品开发者做正确事情的能力。SRE 不可能无处不在教育开发者比积极推动所有可靠性工作要强大得多。俗话说：“给一个人一条鱼，你喂他一天。教育一个人钓鱼，你喂他一辈子。” 总会有需要生产专家的情况，但开发者自己可以解决许多日常挑战。基本了解生产系统与了解测试、安全和用户体验一样，也是现代软件工程师责任的一部分。

<!-- English original
Emergent reliability cannot be efficiently achieved in the scope of a single service or product in isolation. Rather, it often requires organizational transformation and collaboration to establish the culture, infrastructure, education, and best practices that enable reliability to flow effortlessly across the organization’s full product portfolio. For example, such a transformation could include establishing a platform engineering team, defining and enforcing organization-wide production policies, or setting up organization-wide training programs.
-->

单靠一个服务或产品独立改进，很难高效实现涌现的可靠性。通常需要组织变革和跨团队协作，共同建设可靠性文化、基础设施和培训体系，并推广最佳实践，才能让组织旗下的所有产品都能顺畅地用上这些能力。例如，可以组建平台工程团队，制定并落实全组织的生产环境规范，或开展面向整个组织的培训。

<!-- English original
<a id="sec-10"></a>
-->

<a id="sec-10"></a>

<!-- English original
### AI and SRE
-->

### AI 与 SRE

<!-- English original
Artificial intelligence (AI) and <a id="ref-id1066"></a><a id="ref-id1067"></a>machine learning (ML) are notably absent from the production health hierarchy. This isn’t because they’re not important. They are already fundamentally changing the production landscape and how systems are operated. However, these are cross-cutting concerns that touch upon almost every aspect of production health.
-->

人工智能（AI）和<a id="ref-id1066"></a> <a id="ref-id1067"></a> 机器学习（ML）明显不在生产卫生等级中。这并不是因为他们不重要。它们已经在从根本上改变生产环境和系统的运作方式。然而，这些是贯穿各领域的问题，几乎涉及生产保健的每一个方面。

<!-- English original
On the one hand, large-scale AI systems pose new challenges and pitfalls for software operations, from deployment complexity to new hardware paradigms that complicate capacity management, novel infrastructure building blocks, and new approaches to observability. [Chapter 20](20-How-SRE-Supports-AI.md#ref-ch20) provides more information on how SRE can help make AI applications successful and reliable.
-->

一方面，大规模 AI 系统对软件操作构成新的挑战和陷阱，从部署的复杂性到使能力管理复杂化的新硬件范式，新的基础设施构件，以及可观测性的新方式。[第 20 章](20-how-sre-supports-ai.md#ref-ch20)提供更多关于 SRE 如何帮助 AI 应用成功和可靠的信息。

<!-- English original
On the other hand, AI also changes how we operate software. AI excels at navigating complex datasets and answering highly ambiguous questions—key skills in modern software ecosystems. It can help make sense of complex production data, enabling engineers to get to the bottom of nasty production outages more quickly, and it can help automate complicated tasks where traditional tools were not applicable. The full potential of AI-powered production systems will only become clear in the coming years. See Chapters [19](19-SRE-at-the-Tipping-Point.md#ref-ch19), [21](21-How-AI-Supports-SRE.md#ref-ch21), and [23](23-Future-of-SRE.md#ref-ch23) for further discussion of how SRE will evolve.
-->

另一方面，AI 也改变我们如何操作软件。AI 擅长导航复杂的数据集并回答非常模糊的问题——现代软件生态系统的关键技能。它有助于理解复杂的生产数据，使工程师能够更快地到达恶心生产服务中断的底部，在传统工具不适用的情况下，它可以帮助实现复杂任务的自动化。AI-动力生产系统的全部潜力只有在今后几年才会变得明确。参看[19](19-sre-at-the-tipping-point.md#ref-ch19)，[21](21-how-ai-supports-sre.md#ref-ch21)，[23](23-future-of-sre.md#ref-ch23)章，进一步讨论 SRE 将如何演变。

<!-- English original
<a id="sec-11"></a>
-->

<a id="sec-11"></a>

<!-- English original
## Conclusion
-->

## 小结

<!-- English original
SRE offers a principled and systematic approach to operations. By applying SRE practices, organizations can deliver more reliable software products and run operations more smoothly and efficiently. However, each SRE journey is different. The needs of every organization are unique, and so are the solutions to those needs.
-->

SRE 行动提供了原则性和系统性的方法。通过应用 SRE 做法，各组织可以提供更可靠的软件产品，并更顺利和高效地运行业务。然而，每一次 SRE 的旅程都是不同的。每个组织的需求都是独特的，解决这些需求的办法也是独特的。

<!-- English original
It’s important to remember that SRE is not a static set of rules and procedures. It is a mindset and philosophy that is adapted to ever-changing environments. A resilient culture enables resilient operations. By following the core principles of SRE, IT operations can be turned from a cost center into an opportunity to elevate the business.
-->

也不应该忘记 SRE 不是一套静态的规则和程序。它是一种适应不断变化的环境的心态和哲学。具有复原力的文化能够使行动具有复原力。通过遵循 SRE 的核心原则，IT 业务可以从成本中心转变为提升业务的机会。

<!-- English original
## Notes
-->

## 注释

<!-- English original
<a id="ref-id997"></a>
<sup>[1](#ref-id997-marker)</sup> Reliability in this context means that the software will perform its intended function without failures with a high probability. The exact probability needed depends on the intended usage of a given software product.
-->

<a id="ref-id997"></a>
<sup>[1](#ref-id997-marker)</sup>在这方面的可靠性意味着软件将履行其预期功能，而不会发生很高的故障。所需确切概率取决于特定软件产品的预期使用。

<!-- English original
<a id="ref-id998"></a>
<sup>[2](#ref-id998-marker)</sup> But you can leverage many SRE best practices and the overall SRE philosophy even if you’re not a full-time SRE. The DevOps <a id="ref-id1069"></a>mindset encourages breaking down silos between development and operations and can have a large impact on software reliability. SRE best practices are helpful in such generalist setups. However, the full potential of SRE is best unlocked through a dedicated function. For more on how SRE relates to DevOps, see [Chapter 1 of *The Site Reliability Workbook*](https://sre.google/workbook/how-sre-relates).
-->

<a id="ref-id998"></a>
<sup>[2](#ref-id998-marker)</sup> 但即使你不是全职 SRE，你也可以利用许多 SRE 最佳做法和总体 SRE 哲学。DevOps <a id="ref-id1069"></a>的思维模式鼓励在开发与操作之间打破隔板，并对软件的可靠性产生很大影响。SRE 最佳做法有助于这种笼统的设置。然而，SRE 的全部潜力最好通过专用功能解锁。关于 SRE 与 DevOps 的关系，详见[*网站可靠性工作手册* 第一章国家](https://sre.google/workbook/how-sre-relates)。

<!-- English original
<a id="ref-id999"></a>
<sup>[3](#ref-id999-marker)</sup> Mark Stevens, [*The Cost of IT Downtime for Small Businesses in the U.S.*](https://oreil.ly/r3Epe) (Corporate Technologies, 2026).
-->

<a id="ref-id999"></a>
<sup>[3](#ref-id999-marker)</sup> Mark Stevens，[*美国小企业 IT 停机时间成本。*](https://oreil.ly/r3Epe)（公司技术，2026 年）。

<!-- English original
<a id="ref-id1008"></a>
<sup>[4](#ref-id1008-marker)</sup> According to [Wikipedia](https://oreil.ly/RpvbV), “Maslow’s hierarchy of needs is <a id="ref-id1070"></a>a conceptualization of the needs (or goals) that motivate human behaviour, which was proposed by the American psychologist Abraham Maslow.” Maslow’s hierarchy starts with a base layer of physiological needs such as air and food and builds up to psychological needs such as self-actualization.
-->

<a id="ref-id1008"></a>
<sup>[4](#ref-id1008-marker)</sup> [维基百科](https://oreil.ly/RpvbV) 认为，"马斯劳的需求等级是<a id="ref-id1070"></a> 激励人类行为的需要（或目标）的概念化，这是美国心理学家 Abraham Maslow 提出的。 ” 马斯劳的等级从空气和食物等生理需求基层开始，并积累到自我实现等心理需求。

<!-- English original
<a id="ref-id1026"></a>
<sup>[5](#ref-id1026-marker)</sup> For more on the misattribution, see [this 2025 Medium article](https://oreil.ly/iRShZ) by Dean Foust.
-->

<a id="ref-id1026"></a>
<sup>[5](#ref-id1026-marker)</sup>关于误位的更多内容，参见 Dean Foust 的[中篇文章](https://oreil.ly/iRShZ)。

<!-- English original
<a id="ref-id1034"></a>
<sup>[6](#ref-id1034-marker)</sup> For more on the business value of Agile development, see Nicole Forsgren, Jez Humble, and Gene Kim’s *Accelerate: The Science of Lean Software and DevOps* (IT Revolution, 2018).
-->

<a id="ref-id1034"></a>
<sup>[6](#ref-id1034-marker)</sup> 更多关于 Agile 开发的商业价值，参见 Nicole Forsgren，Jez Humble，和 Gene Kim 的*加速：精益软件和 DevOps 的科学*（IT 革命，2018 年）。

<!-- English original
<a id="ref-id1037"></a>
<sup>[7](#ref-id1037-marker)</sup> James Brookbank and Steve McGhee, [*Enterprise Roadmap to SRE*](https://sre.google/resources/practices-and-processes/enterprise-roadmap-to-sre) (O’Reilly, 2022).
-->

<a id="ref-id1037"></a>
<sup>[7](#ref-id1037-marker)</sup> James Brookbank 和 Steve McGhee，[*企业路线图至 SRE*](https://sre.google/resources/practices-and-processes/enterprise-roadmap-to-sre)（O ' Reilly，2022 年）。

<!-- English original
<a id="ref-id1050"></a>
<sup>[8](#ref-id1050-marker)</sup> See Alexis Richardson, [“GitOps—Operations by Pull Request”](https://oreil.ly/YxloN), Weaveworks Blog, September 28, 2018.
-->

<a id="ref-id1050"></a>
<sup>[8](#ref-id1050-marker)</sup> See Alexis Richardson，[" 吉他-拉动请求的行动 "](https://oreil.ly/YxloN) ，"织造工作博客"，2018 年 9 月 28 日。

<!-- English original
<a id="ref-id1055"></a>
<sup>[9](#ref-id1055-marker)</sup> See Casey Rosenthal and Nora Jones, [*Chaos Engineering: System Resiliency in Practice*](https://learning.oreilly.com/library/view/chaos-engineering/9781492043850/) (O’Reilly, 2020).
-->

<a id="ref-id1055"></a>
<sup>[9](#ref-id1055-marker)</sup> 见 Casey Rosenthal 和 Nora Jones，[*混沌工程：系统抗御力实践*](https://learning.oreilly.com/library/view/chaos-engineering/9781492043850/)（O'Reilly，2020）。

<!-- English original
---

[← Previous](01-00-Part-I-SRE-in-Context.md) · [Contents](00-00-Contents.md) · [Next →](02-The-Value-of-Reliability.md)
-->
