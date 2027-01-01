{
  "title": "第 4 章　SRE 的文化背景",
  "heading": "第 4 章　SRE 的文化背景",
  "weight": 13,
  "translationKey": "sre-2e/04-the-cultural-context-of-sre",
  "original": false,
  "math": false,
  "previous": "04-00-part-ii-sociotechnical-foundations",
  "following": "05-sre-hiring-training-and-career-management"
}

> **机器翻译**：本页为机器翻译初稿，部分内容已校订。 [参与人工审校](https://github.com/YAPDS/sre_guide/issues/13)

<!-- English original
# Chapter 4. The Cultural Context of SRE
-->


<!-- English original
<a id="ref-ch04"></a>
-->

<a id="ref-ch04"></a>

<!-- English original
*By Ayelet Sachto, Brian Kudzia, Igor Oks, Jennifer Petoff, Luca Cervasio, Nathen Harvey, and Roman Seibel<br> with Garrett Holthaus*
-->

*作者：Ayelet Sachto、Brian Kudzia、Igor Oks、Jennifer Petoff、Luca Cervasio、Nathen Harvey、Roman Seibel<br>协作者：Garrett Holthaus*

<!-- English original
Organizational culture is foundational to the long-term success or failure of an SRE transformation. While SRE relies on technical practices and processes, these are deeply influenced by the environment and people surrounding and implementing them. We aren’t saying that having a conducive culture on day one is a prerequisite, but rather that building a supportive culture is helpful in establishing and maintaining a successful SRE practice. This chapter presents data-driven, research-backed arguments for the critical importance of culture. It will help you identify cultural elements that support SRE, articulate why culture is crucial for SRE success, build a plan to establish and foster a culture of reliability, and recognize and mitigate cultural antipatterns.
-->

组织文化是长期成功或失败 SRE 转变的基础。SRE 依赖技术做法和工艺，但环境及周围的人和加以实施，对技术做法和工艺有着深刻的影响。我们并不是说在第一天就有一个有利的文化是先决条件，而是说建立支持性文化有助于建立和维持一种成功的 SRE 做法。本章介绍了由数据驱动、研究支持的关于文化至关重要性的论点。帮助您确定支持 SRE 的文化要素，阐明文化对于 SRE 成功至关重要的原因，制定建立和培育可靠文化的计划，以及承认和减轻文化反帕特分子。

<!-- English original
<a id="ref-ch04_the_case_for_culture"></a>
-->

<a id="ref-ch04_the_case_for_culture"></a>

<!-- English original
<a id="sec-1"></a>
-->

<a id="sec-1"></a>

<!-- English original
## The Case for Culture

> The fifth nine is people.
>
> Trisha Weir, Google SRE Manager
-->

## 为什么文化很重要

> 第五九为众生。
>
> Trisha Weir，Google SRE 经理

<!-- English original
Let’s start by laying out the case for why culture is a powerful catalyst for achieving high reliability for users, happy engineers, and overall organizational success in technology-driven environments.
-->

让我们首先说明为什么文化是用户、快乐工程师和在技术驱动环境中整体组织成功的一个强大催化剂。

<!-- English original
The “nines” in Weir’s quote refer to the number of nines in a reliability percentage: 99.999% availability <a id="ref-id1215"></a>is referred to as “five nines.” This perspective emphasizes that while you can improve reliability through processes and tools, human behavior, collaboration, and the underlying culture are indispensable for reaching and sustaining elite performance. Organizations that achieve this level of maturity can unlock reliability improvements of up to an order of magnitude. Ben Treynor Sloss, the founder of SRE at Google, views SRE teams’ ability to be a dedicated voice for reliability as critically important, and cultural elements are essential for making SREs effective. Let’s explore this further.
-->

韦尔引文中的“九”指九之数的可靠性百分率：99.999 % 可用性 <a id="ref-id1215"></a> 被称为“五九 ”。这一观点强调，虽然你可以通过过程和工具提高可靠性，但人类的行为、协作和基本文化对于达到和维持精英业绩是不可或缺的。达到这种成熟程度的组织可以解锁达到数量级的可靠性改进。Ben Treynor Sloss 是 Google 的 SRE 创始人，认为 SRE 团队能够成为具有可靠性的专用声音，这一点至关重要，文化因素对于 SRE 的效能至关重要。更进一步探讨这一点。

<!-- English original
<a id="sec-2"></a>
-->

<a id="sec-2"></a>

<!-- English original
### Key Elements of a Reliability-Focused Culture
-->

### 重视可靠性的文化有哪些关键要素

<!-- English original
At its core, SRE applies a software <a id="ref-id1216"></a><a id="ref-id1217"></a><a id="ref-id1218"></a>engineering mindset to managing services in production. This approach fosters structured, strategic, and reproducible improvements, enabling systems to scale sustainably while reducing reliance on manual effort. The engineering mindset forms the bedrock upon which a robust reliability-focused culture thrives.
-->

其核心 SRE 应用软件<a id="ref-id1216"></a><a id="ref-id1217"></a><a id="ref-id1218"></a>工程思维在生产中管理服务。这种办法有助于结构化、战略性和可复制的改进，使系统能够可持续地扩大规模，同时减少对人工努力的依赖。工程思维是牢固的以可靠性为重点的文化蓬勃发展的基石。

<!-- English original
What practical steps are needed to cultivate such a culture and turn these principles into day-to-day reality? A high-performing culture focused on reliability is built upon several key elements that prioritize alignment, learning, collaboration, and user satisfaction. These cultural components are crucial for enabling teams to effectively manage complex systems, respond to incidents, and drive continuous improvement. Together, they create the conditions for SRE practices to thrive and deliver meaningful results.
-->

需要采取哪些实际步骤来培养这种文化，并将这些原则变成日常现实？注重可靠性的高效文化建立在几个关键要素之上，这些要素优先调整、学习、协作和用户满意度。这些文化内容对于使各团队能够有效管理复杂的系统、应对事件和推动不断改进至关重要。它们共同为 SRE 做法兴旺兴旺并产生有意义的结果创造了条件。

<!-- English original
Let’s start with the basics. There are two fundamental aspects of a reliability-focused culture:
-->

以基本知识为起点。注重可靠性的文化有两个基本方面：

<!-- English original
**Focus on the user**
-->

**关注用户**

<!-- English original
SRE is inherently user-centric. It involves a deep understanding of end users’ needs and goals, as well as leveraging their signals to continuously improve products and services. The SRE approach is *not* reliability at any cost. Instead, SRE focuses on balancing the expectations of end users and the business along the reliability–velocity spectrum. Maintaining reliable systems is fundamentally about meeting these expectations, which in turn keeps users happy. This requires measuring system health and performance in a way that closely reflects the user experience.
-->

SRE 本质上是以用户为中心的。它涉及深入了解最终用户的需要和目标，以及利用其信号不断改进产品和服务。SRE 方法是*不详* 可靠性，不惜任何代价。相反，SRE 侧重于在可靠性-高速频谱上平衡最终用户的期望和企业的期望。维持可靠的系统从根本上讲，就是要达到这些期望，这反过来又让用户感到快乐。这要求以密切反映用户体验的方式衡量系统健康和业绩。

<!-- English original
**Reliability as a core value**
-->

**可靠性作为核心值**

<!-- English original
Organizational commitment to reliability is a prerequisite. Reliability is understood not just as a technical goal but as an essential feature of any product or service. It must be valued, recognized, and rewarded across the organization, from engineers to executives, ensuring SRE has a seat at the decision-making table.
-->

组织对可靠性的承诺是一个先决条件。可靠性不仅被理解为技术目标，而且被理解为任何产品或服务的基本特征。它必须在全组织范围内，从工程师到高管，都必须受到重视，承认和奖励，确保 SRE 在决策桌上占有一席之地。

<!-- English original
These concepts underpin everything else, but they must be supported by specific cultural elements and practices.
-->

这些概念是其他一切的基础，但必须辅之以具体的文化要素和做法。

<!-- English original
<a id="sec-3"></a>
-->

<a id="sec-3"></a>

<!-- English original
### Fostering a Reliability-Focused Culture
-->

### 培养重视可靠性的文化

<!-- English original
Seven <a id="ref-id1219"></a>cultural elements support the fundamental tenets outlined in the previous section, as well as the high standards of excellence for which SRE is known. They are:

- A data-driven mindset
- Collaboration and shared responsibility
- Learning and continuous improvement
- Blamelessness
- Psychological safety
- Trust
- Empowerment
-->

七<a id="ref-id1219"></a>文化元素支持上一节概述的基本原则，以及高水平的优秀标准，SRE 是众所周知的。它们是：

- 数据驱动的心态
- 协作与共同责任
- 学习与持续改进
- 失礼
- 心理安全感
- 信任
- 授权

<!-- English original
We’ll explore each of these in this section, looking across several dimensions that represent the elements of a reliability-focused culture. The two fundamental aspects, “reliability as a core value” and “focus on the user,” underpin everything else. Now let’s deep dive into *how* the remaining seven cultural aspects foster these two. We’ll look across the software development lifecycle at how organizations can integrate reliability-focused culture and practices into their business.
-->

将探讨其中的每个方面，两个基本方面，即“可靠性作为核心价值”和“注重用户”，是其他所有问题的基础。下潜到深处去*怎么样*其余七个文化方面促进了这两个方面。将研究各组织如何将注重可靠性的文化和实践融入业务。

<!-- English original
<a id="sec-4"></a>
-->

<a id="sec-4"></a>

<!-- English original
#### Data-driven mindset
-->

#### 数据驱动的思维方式

<!-- English original
SRE requires a data-driven<a id="ref-orgcult-relfoc_ddmndst"></a> approach to effectively prioritize efforts and minimize future incidents. You need to establish a variety of metrics—for example, to measure how well you’re doing against your targets, alert when there is a problem, and debug problems to find root causes. Adopting a *measurement culture* facilitates<a id="ref-mesrcltr"></a> this data-driven approach.
-->

SRE 需要采用数据驱动的<a id="ref-orgcult-relfoc_ddmndst"></a>方法，有效确定工作的优先次序，尽量减少今后发生的事件。需要建立各种衡量标准——比如，衡量你相对于目标的表现如何，告警 当有问题时，调试问题才能找到根本原因。采用*测量文化* 有利于<a id="ref-mesrcltr"></a>这种数据驱动的方法。

<!-- English original
To set the right goals, allow for transparency, and build data-driven decision-making processes, you need to measure *everything important or relevant*—this means you need not only reliability metrics but also toil metrics and data that represents the customer experience. This data helps you identify gaps and prioritize solutions based on business needs and customer expectations. For example, the data from postmortems (also known as post-incident reviews, or PIRs) is crucial for identifying patterns and guiding investments in failure analysis.
-->

要设定正确的目标，允许透明，建立数据驱动的决策过程，你需要衡量*重要或相关的一切*——这意味着你不仅需要可靠性的度量，还需要代表客户经验的琐务度量衡和数据。这些数据帮助您根据业务需求和客户期望，找出差距并优先排序解决方案。例如，来自事后复盘（也称为事件后审查，或 PIRs）的数据对于查明模式和指导对失败分析的投资至关重要。

<!-- English original
SRE was created to address the challenges of operating and scaling large production systems at Google. This scaling required not just technical changes but also organizational and human changes. The organization had to be aligned around a shared goal—happy customers—without hindering innovation. This meant aligning incentives across different organizations: business, development, and operations. Achieving this requires a common language spanning the product lifecycle. In the field of system reliability, that common language is now widely established through concepts such as service level indicators (SLIs) and service level objectives (SLOs). These elements, discussed in [Chapter 8](08-Service-Level-Objectives.md#ref-ch08), form the bedrock of an SRE measurement culture and contextualize our data-driven mindset.
-->

SRE 创建是为了应对 Google 操作和规模化大型生产系统的挑战。这种规模的扩大不仅需要技术变革，还需要组织和人员变革。本组织必须围绕一个共同目标——愉快的客户——进行调整，而不妨碍创新。这意味着在企业、发展和业务等不同组织之间调整激励措施。要做到这一点，就需要一种贯穿产品生命周期的共同语言。在系统可靠性领域，现在这种共同语言通过服务等级指标（SLI）和服务等级目标（SLO 等概念得到广泛确立。这些要素在[第 8 章](08-service-level-objectives.md#ref-ch08)中讨论，构成了 SRE 计量文化的基石，并使我们的数据驱动思维方式具有了内在性。

<!-- English original
To innovate rather than be fully occupied with the unachievable goal of “100% reliability,” we need a way to numerically estimate the risk ceiling and failure tolerance a system can have and still meet user expectations. We express this as an *error budget*—the amount of downtime our users are willing to tolerate (see [Chapter 8](08-Service-Level-Objectives.md#ref-ch08)). We measure how we are doing against our error budget and use this for data-driven processes, decision making, and work planning. For example, we might decide to freeze rollouts, or to temporarily reassign part of a team to reliability work.
-->

为了创新而不是完全以“100%可靠性”为不可实现的目标为重，我们需要一种方法，从数字上估计一个系统能够而且仍然能够满足用户期望的风险上限和故障承受能力。我们把它说成*错误预算*——停机时间的金额，我们的用户愿意容忍（见[第 8 章](08-service-level-objectives.md#ref-ch08)）。我们衡量我们是如何对照我们错误预算 的，并用它来进行数据驱动的进程、决策和工作规划。例如，我们可能决定冻结推出，或者暂时将一个团队的一部分重新指派到可靠工作。

<!-- English original
Measurement culture applies not just to reliability metrics but to every aspect of our business that underpins the high standards of excellence to which we hold ourselves. For example, at Google we have a very strong postmortem <a id="ref-id1220"></a>culture, including detailed reports and tracking of postmortem action items. When we noticed systemic delays in writing the reports and implementing action items, we took a data-driven approach. We collected metrics and set SLOs related to postmortem processes, such as the maximal time to write the first draft and to review and publish it. We also created dashboards, alerts, and management-visible reporting to track adherence to these SLOs. This led to a reduction in report publication time, increased implementation of action items, and a decrease in recurrent “same root cause” incidents.
-->

衡量文化不仅适用于可靠性的衡量标准，而且适用于我们业务中支撑我们自己所坚持的高水平的卓越标准的各个方面。例如，在 Google，我们有一个非常强烈的事后复盘<a id="ref-id1220"></a>文化，包括详细的报告和对事后复盘行动项目的跟踪。当我们注意到在编写报告和执行行动项目方面出现系统性拖延时，我们采取了一种数据驱动的方法。我们收集了与事后复盘过程相关的度量衡和设定 SLO，例如写第一稿并审查和公布稿件的最长时间。我们还创建了仪表板，告警，以及管理可见的报告，以跟踪遵守这些 SLO 的情况。这导致报告出版时间缩短，行动项目的执行增加，经常发生的“根本原因”事件减少。

<!-- English original
Similarly, we introduced SLOs (with reporting and clear expectations) for handling high-priority internal issues, including the time to provide internal status updates and the time to resolve the issue. For incidents, we set and enforce goals for metrics such as:
-->

同样，我们介绍了 SLO（附有报告和明确的预期）处理高度优先的内部问题，包括提供内部状况最新情况的时间和解决问题的时间。对于事件，我们制定并执行了下列衡量标准的目标：

<!-- English original
**Percentage of unactionable incidents**
-->

**不可诉事件的百分比**

<!-- English original
A high rate of unactionable incidents points to noisy or poorly configured monitoring.
-->

无法采取行动的事件发生率很高，这表明监控工作很吵或配置不当。

<!-- English original
**Percentage of manually detected incidents**
-->

**人工发现的事故百分比**

<!-- English original
A high rate of problems first reported by users or other teams suggests incorrectly defined SLIs or inadequate monitoring coverage.
-->

用户或其他团队首先报告的问题比例很高，这表明定义不正确 SLI 或监控覆盖面不足。

<!-- English original
**Page per incident ratio**
-->

**每起事件比率**

<!-- English original
Too many alerts for a single incident might distract an on-caller and make it harder to diagnose what’s going on.
-->

太多告警的一桩事件可能会分散待命人员的注意力，

<!-- English original
We apply the same measurement culture to people operations. To prevent burnout, we track metrics for on-call time. We also track how frequently on-callers have to apply manual changes in production, and we strive to keep this number as close to zero<a id="ref-id1221"></a> as possible.
-->

我们同样在人的行动中运用同样的测量文化。为防止燃烧，我们追踪测量值为值班时间。我们还跟踪待命人员在生产中必须频繁地采用人工改变，我们努力尽可能保持这一数字接近 0 <a id="ref-id1221"></a>。

<!-- English original
Ultimately, a data-driven mindset is the basis for everything SREs do, from measuring performance<a id="ref-id1222"></a> to driving effective prioritization and collaboration.
-->

最终，数据驱动的思维是一切工作的基础 SRE，从衡量业绩<a id="ref-id1222"></a>到推动有效的优先安排和合作。

<!-- English original
<a id="sec-5"></a>
-->

<a id="sec-5"></a>

<!-- English original
#### Collaboration and shared responsibility
-->

#### 协作与共同责任

<!-- English original
The broad scope <a id="ref-orgcult-relfoc_colab"></a>of SRE responsibility requires tight collaboration and alignment, which must occur at all levels: within the SRE team itself, within the larger SRE organization, and with the relevant software development teams.
-->

SRE 责任的广义<a id="ref-orgcult-relfoc_colab"></a>需要紧密的协作和配合，这必须在所有级别上进行：在 SRE 团队内部，在更大的 SRE 组织内部，以及与相关的软件开发团队。

<!-- English original
<a id="sec-6"></a>
-->

<a id="sec-6"></a>

<!-- English original
##### Within a team
-->

##### 团队内部

<!-- English original
We often describe silos<a id="ref-id1223"></a> between functions or organizations, but silos can also exist within teams in the form of isolation of information, expertise, or skills. Common reasons for formation of knowledge silos are hoarding knowledge for job security, ignorance (not understanding why collaboration is beneficial), distrust (not believing that the potential partnership would actually be helpful), or just a lack of time or clear expectations. To overcome a tendency toward siloization, it is important to create a culture where people benefit from sharing information. Learning-focused organizations encourage a growth mindset, investing in continuous improvement rather than expecting people to know everything. At Google, we strive to actively reward collaboration through recognition and promotion. To achieve this, we encourage transparency and broad knowledge sharing through various strategies.
-->

我们经常描述在职能或组织之间的仓位<a id="ref-id1223"></a>，但仓位也可以以信息，专长或技能的隔离形式存在于团队内部。形成知识仓的共同原因是：积累知识以保障就业、无知（不知道为什么合作是有利的）、不信任（不相信潜在的伙伴关系实际上会有所帮助）或缺乏时间或明确的期望。为了克服孤立化的趋势，必须创造一种人们从分享信息中受益的文化。注重学习的组织鼓励一种增长思维，投资于不断改进，而不是期望人们了解一切。Google，我们努力通过表彰和晋升积极奖励合作。为此，我们鼓励通过各种战略提高透明度和广泛分享知识。

<!-- English original
One mechanism to share updates and review reliability issues is a weekly *production meeting* (see [Chapter 6](06-Organizational-Structures-for-SRE.md#ref-ch06)) where <a id="ref-id1224"></a>SRE team members update each other on previous incidents and learnings as well as upcoming production changes, launches, and tests.
-->

分享更新和审查可靠性问题的一个机制是每周*生产会议*（见[第 6 章](06-organizational-structures-for-sre.md#ref-ch06)），其中<a id="ref-id1224"></a> SRE 团队成员相互更新以往的事件和学习以及即将进行的制作变化，发布，测试。

<!-- English original
Another strategy is weekly *training sessions*, where <a id="ref-id1225"></a>different team members present on products, technologies, SRE fundamentals, personal initiatives, and so on. In addition to knowledge sharing, training sessions enable personal growth through teaching, improving on-caller preparation, and encouraging a culture of learning.
-->

另一种策略是周刊*培训班*，其中<a id="ref-id1225"></a>不同团队成员在产品，技术，SRE 基本面，个人主动性等方面进行展示。除了知识共享外，培训课程通过教学、改进待命准备和鼓励学习文化，使个人得以成长。

<!-- English original
A third mechanism for breaking down knowledge silos and sharing expertise is participating in simulations like <a id="ref-id1226"></a>the *Wheel of Misfortune* (see [Chapter 5](05-SRE-Hiring-Training-and-Career-Management.md#ref-ch05)).
-->

打破知识仓和分享专门知识的第三个机制是参与模拟，如<a id="ref-id1226"></a> *不幸之轮* （见[第 5 章](05-sre-hiring-training-and-career-management.md#ref-ch05)）。

<!-- English original
We strive to avoid relying on the [*heroics*](https://sre.google/resources/practices-and-processes/no-heroes) of individuals who, when needed, make extraordinary efforts on their own to solve or prevent complex issues. While often satisfying and subject to praise in the moment, this behavior is bad in the long run and leads to several SRE antipatterns:

- It masks systemic problems, which never get fixed. The team isn’t motivated to set a realistic SLO or to work on long-term systemic improvements.
- It cultivates a team culture that reinforces unrealistic expectations about the work expected from team members.
- It’s unsustainable and leads to burnout.
- It leads to siloing.
-->

我们努力避免依赖[*英雄们*](https://sre.google/resources/practices-and-processes/no-heroes)个人，他们在必要时，自己作出非凡的努力来解决或防止复杂问题。这种行为虽然经常让人满意，但目前受到赞誉，但从长远来看是不好的，并导致数个 SRE 反帕特尔人：

- 掩盖了系统问题，这些问题是永远无法解决的。团队并没有建立现实 SLO 或致力于长期系统性改进的动机。
- 它培养了团队文化，加强了对团队成员所期望的工作的不切实际的期望。
- 也会导致燃烧。
- 引为仓卒。

<!-- English original
<a id="sec-7"></a>
-->

<a id="sec-7"></a>

<!-- English original
##### Within the broader SRE organization
-->

##### 整个 SRE 组织内部

<!-- English original
Junior SREs benefit<a id="ref-id1227"></a> from interacting with more experienced SREs across the organization to learn methodologies and best practices. They can also observe and replicate experienced SREs’ personal and organizational growth strategies. Where possible, geographical colocation positively contributes to this learning.
-->

初级 SRE 使<a id="ref-id1227"></a>从与全组织经验较丰富的 SRE 互动中受益，以学习方法和最佳做法。也能够观察和复制经验丰富的 SRE 个人和组织成长战略。在可能的情况下，地域合用为一，对学习有积极贡献。

<!-- English original
Similar to team-level production meetings, Google has site-wide weekly *production meetings*, where <a id="ref-id1228"></a>teams share on-call challenges and learnings. This includes discussion of previously handled incidents, new project designs, and new automation beneficial to SREs (see the sidebar [“Production Meetings”](06-Organizational-Structures-for-SRE.md#ref-ch06_production_meetings)). In addition, SRE leadership regularly publishes a company-wide report titled “Google’s Greatest Hits and Misses”: a transparent and easily readable quarterly review of the most severe user- or revenue-impacting incidents, aiming to teach engineers how to prevent outages and build reliable systems.
-->

与团队级制作会议类似，Google 每周有全场*生产会议*，其中<a id="ref-id1228"></a>团队共享值班挑战与学习。这包括讨论以前处理的事件，新的项目设计，以及有利于 SRE 的新自动化（见侧边栏[“会议”](06-organizational-structures-for-sre.md#ref-ch06_production_meetings)）。此外，SRE 领导层定期发表一份全公司报告，题为 " Google 最大的点击和大错 " ：对影响用户或收入最严重的事件进行透明和易于阅读的季度审查，目的是教导工程师如何预防服务中断和建立可靠的系统。

<!-- English original
*Tech talks* where subject<a id="ref-id1229"></a> matter experts in one team give a presentation or demo to the broader organization also foster collaboration, shared responsibility, and the exchange of knowledge. We’ll dig into this topic more in [Chapter 5](05-SRE-Hiring-Training-and-Career-Management.md#ref-ch05).
-->

*技术会谈* 主题<a id="ref-id1229"></a> 一个团队中的问题专家向更广泛的组织作介绍或演示，也促进协作、分担责任和知识交流。更深入地探讨这个话题[第 5 章](05-sre-hiring-training-and-career-management.md#ref-ch05)。

<!-- English original
<a id="sec-8"></a>
-->

<a id="sec-8"></a>

<!-- English original
##### Outside SRE
-->

##### SRE 组织以外

<!-- English original
Google intentionally separates<a id="ref-colab_sredev"></a> SRE from the development function, enabling autonomy—SRE teams don’t report to dev leads ([Chapter 6](06-Organizational-Structures-for-SRE.md#ref-ch06)). The goal is to foster close collaboration between SRE and dev as equal partners.
-->

Google 有意将<a id="ref-colab_sredev"></a>SRE 与发展功能分开，使自主——SRE 团队不向 dev 线索（[第 6 章](06-organizational-structures-for-sre.md#ref-ch06)）报告。目标是促进 SRE 和德夫作为平等伙伴之间的密切合作。

<!-- English original
A *user-focused* culture <a id="ref-id1230"></a>provides a common framework for SRE and development to maintain *appropriately reliable* systems, where appropriate reliability is defined by customer needs. Business owners have to define the “right” level of reliability for a given product, and the organizational culture should enable both developers and operators to enforce it.
-->

A*以用户为重点的*文化<a id="ref-id1230"></a>为 SRE 和发展维护*适当可靠*系统提供了一个共同的框架，其中可靠性由客户需求确定。企业所有者必须确定某一产品的“正确”可靠性水平，组织文化应使开发者和运营者能够实施这一水平。

<!-- English original
The SRE and development organizations at Google are intentionally structured to balance two critical priorities: the primary focus of development is to deliver features that contribute to the product’s functionality, and the primary focus of SRE is to deliver reliability (itself a mission-critical feature). Both work toward the common goal of creating a valuable and stable product, and both roles must feel a sense of product ownership and align decisions and priorities to business goals. For example, a well-established product requiring five nines of reliability will have purposely slow rollouts with automatic rollbacks and extensive canarying. Conversely, with new products, customers are often more interested in seeing new features fast and may be more tolerant to outages, so the dev and SRE teams might decide on a lower SLO to shift the balance toward velocity and innovation. However, this doesn’t mean that development can or should unilaterally ignore reliability or brush SRE considerations aside due to the fast-moving nature of the emerging product; instead, they should work together with clear agreement on the trade-offs being made and why.
-->

SRE 和 Google 的发展组织有意在结构上平衡两个关键优先事项：发展的主要重点是提供有助于产品功能的特性，SRE 的主要重点是提供可靠性（其本身是一个任务关键特性）。这两项工作都致力于实现创造宝贵和稳定的产品的共同目标，两者的作用都必须感受到产品所有权的感觉，并使决定和优先事项与商业目标相一致。例如，一种需要五种九重可靠性的成熟产品将有意地以自动回滚和广泛的金丝雀方式缓慢推出。相反，随着新产品，顾客往往更有兴趣看到新特征迅速，并且可能更宽容服务中断，因此 dev 和 SRE 团队可能会决定降低 SLO，将平衡转向速度和创新。但也并非意味着开发可以或应该单方面忽视可靠性或刷新 SRE，而是由于新兴产品的快速移动性质；相反，它们应该与正在做出的权衡和原因的明确协议一起工作。

<!-- English original
SLOs and error budgets allow business, dev, and ops teams to track progress toward agreed-upon business goals. We all want to balance development velocity with reliability in a way that delivers maximum value to our users.
-->

SLO 和错误预算 允许企业、发展组织和行动团队跟踪实现商定的业务目标的进展情况。我们都希望以为我们用户提供最大价值的方式，平衡发展速度和可靠性。

<!-- English original
Collaboration between SREs and developers is further driven by dev participation in production meetings, collaboration on incident and postmortem reviews, and SRE-dev leadership *operational reviews*, where the teams jointly review production metrics and leading indicators.
-->

SRE 与开发者之间的合作进一步受到以下因素的推动：德夫参与生产会议，事件和事后复盘审查方面的合作，以及 SRE-德夫领导*业务审查*，团队在此联合审查生产指标和主要指标。

<!-- English original
A frequent point of contention is how early SRE should be involved in the design of a new product. Late involvement can lead to SRE reviews delaying launches if the risks raised about designs or operations don’t meet reliability standards. As reliability experts, SREs must be able to consult on the reliability and scalability of future products. Also, as production owners, SREs must<a id="ref-id1231"></a><a id="ref-id1232"></a> be aware of new developments ahead of time, to allocate human and compute resources needed for productionization and support.
-->

一个经常争论的焦点是，应如何及早 SRE 参与新产品的设计。延迟参与会导致 SRE 审查，作为可靠性专家，SRE 必须能够就未来产品的可靠性和可扩展性进行协商。此外，作为生产拥有者，SRE 必须<a id="ref-id1231"></a><a id="ref-id1232"></a>提前意识到新的发展，分配生产和支持所需的人力和计算资源。

<!-- English original
<a id="sec-9"></a>
-->

<a id="sec-9"></a>

<!-- English original
#### Learning and continuous improvement

> Never let a good crisis go to waste.
> Widely attributed to Winston Churchill
-->

#### 学习与持续改进

> 绝不让一个好的危机浪费掉。
> Winston Churchill 的恩怨

<!-- English original
Innovation, such as <a id="ref-id1233"></a><a id="ref-id1234"></a>adding new features, inherently involves change and risk, making some level of system failure inevitable. We see outages as valuable opportunities to learn and improve ([Chapter 11](11-Learning-from-Incidents.md#ref-ch11)), but this is possible only if we identify the procedural and/or systematic causes. *Postmortems* are a formalized process for learning from outages. They provide a broad-based mechanism to prevent and reduce recurring incidents, or at least reduce their likelihood and impact. We internally publish a written record of the incident, including mitigation actions, impact, root cause(s), and follow-up actions to prevent recurrence. Additionally, we share postmortems widely to help teams collectively learn from outages, translating lessons into concrete actions for improvement and enabling others to prevent similar incidents in their own systems.
-->

创新，如<a id="ref-id1233"></a><a id="ref-id1234"></a> 增加了新的特征，内在涉及变化和风险，使得某种程度的系统故障不可避免。我们认为服务中断是学习和改进的宝贵机会（[第 11 章](11-learning-from-incidents.md#ref-ch11)），但只有我们查明程序和/或系统的原因，才有可能做到这一点。*事后复盘*是学习服务中断的正式过程。它们提供了一个基础广泛的机制，以防止和减少一再发生的事件，或至少减少其可能性和影响。我们内部公布了事件的书面记录，包括缓解行动，影响，根本原因（s），以及防止再次发生的后续行动。此外，我们广泛分享事后复盘帮助各团队集体学习服务中断，将经验教训转化为具体行动，以利改进，并使其他人能够防止在自己的系统内发生类似事件。

<!-- English original
Good postmortems are blameless, preventing conversations about who’s at fault. Rather than seeking to attribute blame, the focus is on understanding and improvement.
-->

好，你来事后复盘也阻止关于谁的错事的谈话。重点不是要责怪别人，而是要了解和改进。

<!-- English original
The postmortem process is just one example of a mechanism to drive continuous improvement and underpin the high standards of excellence that SRE engenders. At its core, learning and continuous improvement is about leveraging SRE’s data-driven and software engineering mindset to fundamentally improve the systems themselves, to make them more autonomous and help prevent future outages. This thread is woven throughout a number of chapters in this book, including Chapters [5](05-SRE-Hiring-Training-and-Career-Management.md#ref-ch05), [11](11-Learning-from-Incidents.md#ref-ch11), [12](12-Safety-Engineering-for-SRE-with-STPA-and-CAST.md#ref-ch12), and [13](13-Automation-and-Tooling.md#ref-ch13).
-->

事后复盘 过程只是推动不断改进和支撑 SRE 产生的高优异标准的机制的一个实例。其核心是学习和不断改进，是利用 SRE 的数据驱动和软件工程思维，从根本上改善系统本身，使其更加自主，帮助防止未来服务中断。此线条贯穿于本书的一些章节，包括第[5](05-sre-hiring-training-and-career-management.md#ref-ch05)，[11](11-learning-from-incidents.md#ref-ch11)，[12](12-safety-engineering-for-sre-with-stpa-and-cast.md#ref-ch12)，[13](13-automation-and-tooling.md#ref-ch13)章。

<!-- English original
<a id="ref-ch04_blamelessness_and_blame_awareness"></a>
-->

<a id="ref-ch04_blamelessness_and_blame_awareness"></a>

<!-- English original
<a id="sec-10"></a>
-->

<a id="sec-10"></a>

<!-- English original
#### Blamelessness and blame awareness
-->

#### 不追责及对责备行为的认识

<!-- English original
Blameless postmortems <a id="ref-id1235"></a>are one aspect of a blameless culture. Creating a safe environment and fostering a culture of learning requires understanding blame and acknowledging cognitive biases. Blame can be a way to discharge discomfort, as [Brené Brown suggests](https://oreil.ly/UWN5A). It’s crucial to recognize [cognitive biases](https://oreil.ly/AY7oG) such as the fundamental attribution error (where we attribute others’ actions to internal traits and our own to external circumstances) and hindsight bias (the tendency to see past events as predictable).
-->

无责复盘 <a id="ref-id1235"></a>是无责文化的一个方面。创造安全环境和促进学习文化需要理解责难和承认认知偏见。责怪可以是释放不适的方法，如[Brené Brown 建议](https://oreil.ly/UWN5A)。承认[认知偏见](https://oreil.ly/AY7oG)至关重要，例如根本的归属错误（我们把他人的行为归结为内部特征，而我们自己的行为归结为外部环境）和后视偏差（将过去的事件视为可以预测的倾向）。

<!-- English original
*Blamelessness* shifts <a id="ref-id1236"></a>the focus of responsibility from *people* to *systems and processes* after an incident. Finger-pointing leads to risk aversion, fear, and a tendency to hide mistakes, which reduces situational awareness, increases the risk of problems accumulating, and limits the organization’s ability to be proactive—stunting the ability to innovate and improve. A blameless culture instead focuses on identifying and improving the systems and processes that *allowed* the incident to occur. It assumes that individuals act in good faith and make decisions based on the best information available.
-->

*失礼*调换<a id="ref-id1236"></a>责任的焦点*人员*改为：*系统和程序*事发后指点点会导致对风险的厌恶、恐惧和隐藏错误的倾向，从而降低对情况的认识，增加问题累积的风险，并限制组织主动采取行动的能力 -- -- 削弱创新和改进的能力。一种无责文化反而注重于确定和改进事件发生的系统和程序*允许*。它假定个人是本着诚意行事的，并根据现有的最佳信息作出决定。

<!-- English original
*Blame awareness* takes this <a id="ref-id1237"></a>a step further. It acknowledges that blame is a natural human reaction, but instead of ignoring it, it encourages a conscious and curious examination of *why* an action that seems like a mistake made sense to the person who took it at the time. It asks, “Given the circumstances, the available information, and the pressures of the moment, why was this a reasonable thing to do?” This approach seeks to understand the “why” behind the “what,” leading to a deeper understanding of systemic flaws.
-->

*怪罪意识* 将这个<a id="ref-id1237"></a> 更进一步。它承认责怪是人类的自然反应，但并没有忽略它，反而鼓励对*为什么*进行自觉和好奇的检查，这一行动似乎对当时接受它的人来说是一时的错觉。它问，“鉴于当时的情况、现有资料和压力，为什么这样做是合理的？” 这种办法试图理解“什么”背后的“为什么”，从而加深对系统缺陷的理解。

<!-- English original
This shift from blame to understanding, however, should not be treated as zero <a id="ref-id1238"></a>accountability. While postmortems do not focus on human errors committed during an outage, it is important that everyone is held to high engineering standards. We have expectations for everyone in Google engineering, and these are especially critical when working on systems that have a wide scope of impact to Google’s users and its business. Postmortems should assess whether appropriate engineering standards were observed in both code and system operation, and prescribe appropriate follow-ups where deficiencies are discovered.

> **What If an Employee Acts Maliciously?**
>
> A common concern that <a id="ref-id1240"></a>we hear from those aspiring to adopt SRE principles, particularly in finance and regulated industries, is: what if an employee undertakes a malicious action (e.g., stealing)? Isn’t blame or holding people strictly accountable appropriate in that case?
>
> The principles of [*just culture*](https://oreil.ly/qK7RN) can distinguish between honest mistakes, at-risk behavior, reckless conduct, and plain criminal cases. The latter two are rare instances where disciplinary action or legal consequences are appropriate. However, when referring to day-to-day employee actions, we want to avoid blame to encourage appropriate risk taking and innovation. Even in cases that cross a line, it is important to do a postmortem and ask: what can we improve in our systems to make it impossible for someone to cross that line? Are we using the [principle of least privilege](https://oreil.ly/9KgSy)? Do we have auditing enabled on those resources? Do sensitive operations have appropriate review and approval processes?
-->

然而，不应将这种从责难转向理解的做法视为零<a id="ref-id1238"></a> 问责制。虽然事后复盘不专注于在服务中断期间犯下的人类错误，但重要的是，每个人都要被置于高工程标准之下。我们对 Google 工程中的每个人抱有期望，在研究对 Google 用户及其业务具有广泛影响的系统时，这些期望尤其关键。事后复盘 应评估在代码和系统操作中是否遵守了适当的工程标准，并在发现缺陷时规定适当的后续措施。

> **如果员工的行为是恶意的呢？**
>
> 我们从希望采用 SRE 原则的人那里听到一个共同的关注<a id="ref-id1240"></a>，特别是在金融和受监管的行业中，那就是：如果雇员采取恶意行动（例如偷窃）怎么办？指责或严格追究人们的责任是否合适？
>
> [*文化风气*](https://oreil.ly/qK7RN)的原则可以区分诚实错误，风险行为，鲁莽行为，以及普通刑事案件。后两种情况是很少见的纪律行动或法律后果适当的情况。然而，在提到雇员的日常行动时，我们希望避免责备，以鼓励适当的风险承担和创新。即使跨过一条线，做一条线也是很重要的事后复盘，并问：我们系统有什么改进，让一个人无法跨过这条线？我们用的是[最低特权原则](https://oreil.ly/9KgSy)吗？我们是否对这些资源进行了审计？敏感业务是否具有适当的审查和核准程序？

<!-- English original
<a id="ref-ch04_psychological_safety"></a>
-->

<a id="ref-ch04_psychological_safety"></a>

<!-- English original
<a id="sec-11"></a>
-->

<a id="sec-11"></a>

<!-- English original
#### Psychological safety
-->

#### 心理安全感

<!-- English original
[According to Dr. Amy Edmondson](https://oreil.ly/z-Msz), *psychological safety* is the belief that one will not be punished or <a id="ref-id1241"></a><a id="ref-id1242"></a>humiliated for speaking up with ideas, questions, concerns, or mistakes.
-->

[根据 Amy Edmondson 博士的说法](https://oreil.ly/z-Msz)，*心理安全感*是认为一个人不会受到惩罚或<a id="ref-id1241"></a><a id="ref-id1242"></a>因为提出想法，提问，关注，或错误而受辱。

<!-- English original
A blameless culture is crucial for establishing this condition. With psychological safety, people feel comfortable escalating incidents early, reporting problems, asking questions to identify root causes, and sharing information. Without it, the entire incident response lifecycle breaks down—mitigation might be delayed, resolution might take longer, and the critical learning phase will suffer (see [Chapter 10](10-Incident-Management-and-On-Call.md#ref-ch10)).
-->

无咎文化对于建立这一条件至关重要。有了心理安全感，人们觉得很舒服，提前事件升级，报告问题，问问题以辨别根本原因，并分享信息。没有它，整个事件响应生命周期就会崩溃——缓解可能会被拖延，解析可能需要更长的时间，关键学习阶段将会受苦（见[第 10 章](10-incident-management-and-on-call.md#ref-ch10)）。

<!-- English original
Moreover, psychological safety is a critical enabler of a culture of continuous improvement. When team members feel safe, they are empowered to question the status quo and suggest better ways of working, far outside the context of outages and postmortems. This manifests in questions like: “Why do we have to do this toilsome task this way? Does the system architecture make sense? Is it okay that we haven’t tested our backups? What if…?”
-->

此外，心理安全感是不断改善文化的关键推动因素。团队成员感到安全时，有权质疑现状，并提出更好的工作方式，远远超出服务中断和事后复盘的背景。这些问题表明：“我们为什么要这样做这个令人费解的任务？系统架构合理吗？我们没有测试我们的备份，如果... ？" ？ . ！ ！

<!-- English original
Managers and organizations play a key role in creating an environment where people feel safe and empowered to voice ideas. This includes promoting psychological safety by acknowledging one’s own fallibility (e.g., saying “I didn’t understand”), modeling curiosity by asking questions, leading by example, encouraging others, and not discouraging questions from others (e.g., through bad habits like [feigned surprise](https://oreil.ly/xWjmg)). Managers are explicitly responsible for fostering psychological safety by framing work as a learning opportunity and not just an execution problem. People must feel confident that asking questions or requesting help will be rewarded, not punished.
-->

管理人员和组织在创造一个人们感到安全并有权表达想法的环境方面发挥关键作用。包括承认自己有失实性（例如说“我不明白”），通过问问题、以榜样为榜样、鼓励他人、而不是阻止他人提问（例如通过不良习惯如[假装惊讶](https://oreil.ly/xWjmg)）来树立好奇心。管理人员明确负责通过把工作确定为学习机会，而不仅仅是执行问题，促进心理安全感。人们必须相信，提问或请求帮助将会得到奖励，而不是惩罚。

<!-- English original
<a id="sec-12"></a>
-->

<a id="sec-12"></a>

<!-- English original
#### Trust

> Trust is a fragile thing—hard to earn, easy to lose.
> M. J. Arlidge
-->

#### 信任

> 信任是脆弱的，很难挣钱，容易失去。
> M.J.亚利奇

<!-- English original
To freely<a id="ref-orgclt_relfoc_trst"></a><a id="ref-trst"></a> speak up about mistakes, people need *trust* in their team, their manager, and the organization—trust that their input will be used for system improvement, not for blame or punishment.
-->

为了自由<a id="ref-orgclt_relfoc_trst"></a> <a id="ref-trst"></a> 说出错误，人们需要*信任* 在其团队，他们的经理，以及组织——相信他们的投入将被用于系统改进，而不是用于责备或惩罚。

<!-- English original
The following paragraphs describe several strategies that can help leaders establish trust between people in their organizations.
-->

以下段落描述了一些有助于领导人在人民之间建立对其组织的信任的战略。

<!-- English original
One strategy is to create an organization where people choose to operate from the “assume good intentions, where possible” mindset. This enables people to safely assume that their colleagues are competent and trustworthy. Note that fostering a culture that assumes employees are competent and trustworthy doesn’t mean you never address performance issues. However, it does mean that you evaluate performance objectively, without initial assumptions.
-->

一项战略是建立一个组织，人们从“尽可能保持良好意愿”的心态中选择运作。这使人们能够安全地假定他们的同事们是有能力和值得信赖的。培养员工有能力且值得信赖的文化并不代表你永远不解决业绩问题。然而，这确实意味着你客观地评价业绩，没有初步的假设。

<!-- English original
Multiple studies suggest that people need to experience at least five to seven positive exchanges to repair the trust damage that a single tense incident can cause.<sup><a id="ref-id1243-marker"></a>[1](#ref-id1243)</sup> At Google, we try to maximize positive interactions to build the “assume good intentions” mindset, so when a later disagreement or a conflict occurs, people remember their colleagues’ good sides, don’t jump to negative assumptions, and are able to resolve the issue in a healthy and constructive way. For globally distributed SRE teams, targeted in-person meetings (in addition to virtual interactions) can be a crucial investment in this trust reserve (see [Chapter 6](06-Organizational-Structures-for-SRE.md#ref-ch06)).
-->

多项研究表明，人们需要经历至少 5 到 7 次正面的交流，以修复单个紧张事件可能造成的信任损害。 <sup><a id="ref-id1243-marker"></a>[1](#ref-id1243)</sup> at Google，我们尽量扩大积极互动，以建立“良好意愿”的心态。，故当后期的分歧或冲突发生时，人们记得同事的好面子，也不要跳到负面假设上，并且能够以健康和建设性的方式解决这一问题。就全球分布的 SRE 团队而言，有针对性的面对面会议（除了虚拟互动）可以成为对这一信托储备的重要投资（见[第 6 章](06-organizational-structures-for-sre.md#ref-ch06)）。

<!-- English original
Leaders at various levels enable trust by extending it to their reports, acknowledging their own mistakes, and following up with accountability. As mentioned previously, leaders should also model blamelessness, rewarding people for acknowledging and resolving issues. At the team level, managers can build trust and community through collaboration activities and exercises. Effective, work-focused approaches include workshops to define team-specific communication styles and norms, and collaborative exercises like practicing incident response scenarios together. These activities help team members understand how their colleagues approach problems and communicate under pressure, building rapport and mutual respect through shared professional experiences. Such <a id="ref-id1244"></a><a id="ref-id1245"></a>approaches also [improve psychological safety, performance, and retention](https://oreil.ly/ZVIdg).
-->

各级领导人通过将信任扩大到他们的报告、承认他们自己的错误以及问责制来落实信任。如前所述，领导人还应树立无责的榜样，奖励人们承认和解决问题。在团队一级，管理人员可以通过协作活动和练习建立信任和社区。有效的，注重工作的方法包括：为界定团队特定的沟通风格和规范而举办讲习班，以及协作练习，如练习事件响应 情景一起进行。这些活动有助于团队成员了解其同事如何在压力下解决问题和沟通，通过共享专业经验建立关系和相互尊重。<a id="ref-id1244"></a> <a id="ref-id1245"></a> 也采用[提高心理安全感、性能和保留率](https://oreil.ly/ZVIdg)。

<!-- English original
<a id="sec-13"></a>
-->

<a id="sec-13"></a>

<!-- English original
#### Empowerment
-->

#### 授权

<!-- English original
It’s important to <a id="ref-orgclt_relfoc_empwr"></a><a id="ref-empwr"></a>empower SREs to speak up when reliability is threatened by a poor design or launch plan, even before metrics like error budget are impacted. SREs also need to regulate their operational workload. When system performance is not meeting expectations, they must advocate for spending more time on reliability, even if it means slowing down feature releases.
-->

关键是<a id="ref-orgclt_relfoc_empwr"></a><a id="ref-empwr"></a>授权 SRE 在可靠性受到设计或发布计划差的威胁时，甚至比测量标准更准确错误预算受到冲击。SRE 还需要规范其业务工作量。当系统性能达不到预期时，他们必须倡导在可靠性方面花费更多的时间，即使这意味着减缓特性发布的速度。

<!-- English original
To prevent burnout <a id="ref-id1246"></a>from SRE teams getting buried in operational tasks, it’s vital to set dedicated time for reliability work during the development cycle and not treat it as an afterthought. This work helps SREs advance their careers and deliver value to the business.
-->

防止 SRE 团队被埋在作战任务中<a id="ref-id1246"></a>燃烧，必须在开发周期内为可靠性工作设定专门时间，而不是把它当作事后思考。这部作品帮助 SRE 推进他们的职业生涯，为企业带来价值。

<!-- English original
Empowerment goes further than this, however. SREs must be in a position to understand and fix reliability issues in a system. SRE is also a culture of initiative. SREs are not only allowed but also expected to drive continuous improvement.
-->

然而，增强权能比这一点更进一步。SRE 必须能够理解和固定一个系统中的可靠性问题。SRE 也是主动文化。SRE 不仅允许，而且预期会推动不断的改进。

<!-- English original
At Google, one way this empowerment is manifested is through access to the code and the ability to fix things in the codebase. Any member of the team (regardless of role) may propose a code change or fix. Once that change is reviewed by the code’s owner and approved, it is submitted.
-->

Google，这种赋予权力的一种表现方式是通过访问代码和修复代码库中事物的能力。团队的任何成员（无论角色）都可以提议修改或固定代码。一旦该修改由代码的所有人审查并获得批准，即提交。

<!-- English original
One long-time Googler recalls their time as a newly hired SRE. They discovered an issue in the org-wide onboarding checklist on one of their first days. They brought up the issue with their tech lead, who said, “Let me show you where the checklist code resides. You can fix it yourself. This will be your first code submission.”
-->

长期担任谷歌管理员（Googleer）回忆他们作为新聘员工的时间 SRE。他们头一天在 Org 全局的登机核对表上发现了一个问题。他们向技术领导提出这个问题，他们说：“让我告诉你清单编码的位置。汝能自修其义。这是你第一次提交代码。”

<!-- English original
Empowerment also manifests in the culture of learning from failures. SRE teams can request postmortems for any technical (or even organizational) issues, including near misses, and all the involved parties will engage in the investigation to uncover systemic causes. They can also assign follow-up action items to other teams and leaders to ensure the lessons learned lead to concrete improvements and prevent recurrence.
-->

增强权能还体现在学习失败的文化中。SRE 团队可以要求事后复盘处理任何技术（甚至组织）问题，包括近乎失手，所有参与方都将参与调查，以发现系统性原因。他们还可以向其他团队和领导人分配后续行动项目，以确保经验教训导致具体改进，防止再次发生。

<!-- English original
At Google, SRE teams are empowered to manage their own operational workloads as well. If a team is spending too much time on manual, repetitive tasks, the SRE manager can work with the corresponding dev team manager to push back on new feature releases and dedicate time to automation and other reliability improvements. In some extreme cases of service instability, they can also decide to hand the pager back to the development team.
-->

Google，SRE 团队也有权管理自己的业务工作量。如果一个团队在手动，重复的任务上花费太多时间，SRE 管理者可以与相应的 dev 团队管理者合作，推后新的功能发布，并专门投入时间来进行自动化和其他可靠性的改进。在一些服务不稳定的极端情况下，他们也可以决定将寻呼器交给开发团队。

<!-- English original
The goal is to build an organization where people have a sense of ownership over reliability and are empowered by leadership to inquire, respectfully challenge others, and continuously improve the system and related processes. This requires a culture where people are motivated to break down silos, collaborate, speak up about mistakes without fear of punishment, and work on reliability, confident that this work will be recognized as having the same <a id="ref-id1247"></a><a id="ref-id1248"></a>value as a shiny new product feature.
-->

目标是建立一个组织，使人们对可靠性有主人翁感，并获得领导授权，可以向他人提出询问，恭敬地挑战他人，不断改进系统和相关进程。这需要一种文化，人们被激发出打破仓储，合作，不惧惩罚而谈论错误，以及努力可靠性，相信这项工作会被公认为具有同样<a id="ref-id1247"></a><a id="ref-id1248"></a>作为闪亮的新产品特征的价值。

<!-- English original
<a id="ref-ch04_dora_s_findings_on_culture_and_performance"></a>
-->

<a id="ref-ch04_dora_s_findings_on_culture_and_performance"></a>

<!-- English original
<a id="sec-14"></a>
-->

<a id="sec-14"></a>

<!-- English original
## DORA’s Findings on Culture and Performance
-->

## DORA 关于文化与绩效的研究成果

<!-- English original
[DevOps Research and Assessment (DORA)](https://dora.dev) is a <a id="ref-orgcltr_dora"></a><a id="ref-dora"></a>comprehensive research program dedicated to understanding the capabilities that drive success in technology-driven teams and organizations. Through annual global surveys of technical professionals, DORA investigates how technical practices, lean management, cultural norms, and leadership influence IT performance, software delivery, and overall organizational outcomes. A key aspect of DORA’s findings, often framed through the lens of Ron Westrum’s typology of organizational culture, highlights the profound impact of culture on performance. Westrum’s model categorizes cultures into power-oriented (pathological), rule-oriented (bureaucratic), and performance-oriented (generative), demonstrating how information flow and processing within an organization are crucial predictors of safety and success. This systematic, evidence-based approach provides a foundation for identifying the most effective practices for achieving desired results, particularly in relation to SRE practices and <a id="ref-id1249"></a><a id="ref-id1250"></a>high-performing teams.
-->

[DevOps 研究与评估 （DORA）。](https://dora.dev)是一个<a id="ref-orgcltr_dora"></a> <a id="ref-dora"></a> 综合研究方案，致力于了解推动技术驱动的团队和组织取得成功的能力。通过对技术专业人员的年度全球调查，DORA 调查技术做法、精益管理、文化规范和领导如何影响 IT 业绩、软件交付和整体组织成果。通常通过 Ron Westrum 组织文化的典型的视角来描述的 DORA 调查结果的一个关键方面，突出了文化对业绩的深刻影响。韦斯特鲁姆的模式将文化分为以权力为导向的（病理），以规则为导向的（官僚主义）和以业绩为导向的（遗传性），表明一个组织内部的信息流动和处理如何是安全和成功的关键性预测因素。这种系统化的循证方法为确定取得预期结果的最有效做法奠定了基础，特别是在 SRE 做法和<a id="ref-id1249"></a><a id="ref-id1250"></a>表现良好的团队方面。

<!-- English original
<a id="sec-15"></a>
-->

<a id="sec-15"></a>

<!-- English original
### The Empirical Link: Culture and Performance
-->

### 实证研究揭示文化与绩效的关系

<!-- English original
A consistent and crucial <a id="ref-id1251"></a><a id="ref-id1252"></a><a id="ref-id1253"></a>finding throughout DORA’s research is the significant link between organizational culture<sup><a id="ref-id1254-marker"></a>[2](#ref-id1254)</sup> and various performance metrics. Specifically, a reliability-focused culture helps improve performance outcomes. DORA has empirically demonstrated that organizational culture predicts both software delivery and operational performance (collectively known as *SDO performance*) and <a id="ref-id1255"></a>overall organizational performance. A high-trust culture that encourages a climate of learning and collaboration has been identified as one of the clearest predictors of performance. Moreover, DORA’s research correlates high performance with specific cultural aspects such as flexibility, knowledge sharing, and user-centrism.
-->

整个 DORA 研究中一个一致和关键的<a id="ref-id1251"></a><a id="ref-id1252"></a><a id="ref-id1253"></a>发现的组织文化<sup><a id="ref-id1254-marker"></a>[2](#ref-id1254)</sup>与各种业绩衡量标准之间的重要联系。具体而言，注重可靠性的文化有助于改善业绩成果。DORA 经验证明，组织文化既预测软件的交付，又预测业务业绩（统称为*SDO 性能*），又预测<a id="ref-id1255"></a>组织的整体业绩。一种鼓励学习和合作气氛的高度信任文化被确定为最明确的业绩预测因素之一。此外，DORA 研究将高绩效与灵活性、知识共享和用户中心等具体文化方面联系起来。

<!-- English original
Beyond performance metrics, a healthy <a id="ref-orgcult"></a><a id="ref-dora_benhlth"></a>culture contributes to better well-being outcomes, including increased job satisfaction, less burnout, and higher productivity. A healthy organizational culture can also help teams be more successful at implementing technical capabilities associated with improved outcomes.
-->

除了业绩计量，健康<a id="ref-orgcult"></a> <a id="ref-dora_benhlth"></a> 文化有助于改善福利，包括增加工作满意度、减少疲劳和提高生产力。健康的组织文化也有助于各团队更成功地落实与改进成果有关的技术能力。

<!-- English original
In short, research demonstrates that culture is foundational to building technical capabilities, improving technical performance, reaching organizational performance goals, and helping employees succeed.
-->

总之，研究表明，文化对于建设技术能力、提高技术绩效、实现组织绩效目标以及帮助雇员取得成功具有基础性。

<!-- English original
<a id="sec-16"></a>
-->

<a id="sec-16"></a>

<!-- English original
### SRE Practices, Reliability, and Practitioner Well-Being
-->

### SRE 实践、可靠性与从业者福祉

<!-- English original
DORA’s research has shown that teams that excel at modern operational practices, which include SRE, are 1.4 times more likely to report greater SDO performance and 1.8 times more likely to report better business outcomes.<sup><a id="ref-id1256-marker"></a>[3](#ref-id1256)</sup> A shared responsibility model of operations, where developers and operators are jointly empowered, also predicts better reliability outcomes.<sup><a id="ref-id1257-marker"></a>[4](#ref-id1257)</sup> The research indicates a relationship between SRE practices and practitioner well-being as well:

> Beyond improving objective measures of performance, SRE improves technical practitioners’ experience of work. Typically, individuals with a heavy load of operations tasks are prone to burnout, but SRE has a positive effect. We found that the more a team employs SRE practices, the less likely its members are to experience burnout. SRE might also help in optimizing resources: teams that meet their reliability targets through the application of SRE practices report that they spend more time writing code than teams that don’t practice SRE.<sup><a id="ref-id1258-marker"></a>[5](#ref-id1258)</sup>
-->

DORA 研究表明，在现代操作做法方面表现优异的团队，（包括 SRE），报告业绩提高的概率为 1.4 倍 SDO，报告业务成果提高的概率为 1.8 倍。<sup><a id="ref-id1256-marker"></a>[3](#ref-id1256)</sup>，开发者和操作者共同获得授权的地方，<sup><a id="ref-id1257-marker"></a>[4](#ref-id1257)</sup> 研究表明，SRE 做法与从业人员福祉也存在关系。

> 除了改进客观的业绩衡量标准外，SRE 改进了技术从业者的工作经验。通常，操作任务繁重的个人容易被烧掉，但 SRE 有正面效果。我们发现一个团队使用 SRE 做法越多，其成员就越不可能经历疲惫。SRE 也可能有助于优化资源：通过应用 SRE 做法达到可靠性目标的团队报告说，他们花费的时间写作代码比不练习的团队多 SRE. <sup><a id="ref-id1258-marker"></a>[5](#ref-id1258)</sup>。

<!-- English original
Another interesting<a id="ref-id1259"></a><a id="ref-id1260"></a> finding is that teams with quality documentation are 3.5 times more likely to implement SRE practices.<sup><a id="ref-id1261-marker"></a>[6](#ref-id1261)</sup>
-->

另一个有趣的<a id="ref-id1259"></a> <a id="ref-id1260"></a>发现，拥有高质量文件的团队实施 SRE 做法的可能性是 3.5 倍。 <sup><a id="ref-id1261-marker"></a>[6](#ref-id1261)</sup>。

<!-- English original
<a id="sec-17"></a>
-->

<a id="sec-17"></a>

<!-- English original
### Westrum’s Typology of Organizational Culture
-->

### Westrum 的组织文化分类

<!-- English original
As noted in [“The Case for Culture”](#ref-ch04_the_case_for_culture), organizational culture is the bedrock of an SRE practice. DORA’s research utilizes a typology developed by sociologist<a id="ref-id1262"></a><a id="ref-typorgcult"></a> Ron Westrum<sup><a id="ref-id1263-marker"></a>[7](#ref-id1263)</sup> to provide a framework for understanding organizational culture. Westrum’s work examined organizational culture as a predictor of safety, particularly in high-risk domains like healthcare and aviation, highlighting the crucial role of the way organizations process information. DORA adapted this model to study culture in the context of technology-driven organizations.
-->

正如[“文化之争”](#ref-ch04_the_case_for_culture)所述，组织文化是 SRE 个做法的基石。DORA 研究利用社会学家<a id="ref-id1262"></a><a id="ref-typorgcult"></a>Ron Westrum<sup><a id="ref-id1263-marker"></a>[7](#ref-id1263)</sup>开发的一类类型，为理解组织文化提供框架。韦斯特鲁姆的工作研究了组织文化作为安全预测器，特别是在保健和航空等高风险领域，突出了组织处理信息方式的关键作用。DORA 将这一模式改编为在技术驱动的组织背景下研究文化。

<!-- English original
Westrum’s model identifies three primary organizational culture types based on how information flows and is processed (see [Table 4-1](#ref-ch04_table_01)).
-->

Westrum 的模式根据信息流动和处理方式确定了三种主要组织文化类型（见[表 4-1](#ref-ch04_table_01)）。

<!-- English original
<a id="ref-ch04_table_01"></a>
-->

<a id="ref-ch04_table_01"></a>

<!-- English original
**Table 4-1. Characteristics of power-, rule-, and performance-oriented culture**

| **Power-oriented (pathological)** | **Rule-oriented (bureaucratic)** | **Performance-oriented (generative)** |
| --- | --- | --- |
| Low cooperation | Modest cooperation | High cooperation |
| Messengers punished | Messengers neglected | Messengers trained |
| Responsibilities shirked | Narrow responsibilities | Risks are shared |
| Bridging discouraged | Bridging tolerated | Bridging encouraged |
| Failure leads to scapegoating | Failure leads to justice | Failure leads to inquiry |
| Novelty crushed | Novelty leads to problems | Novelty implemented |
| Leader’s focus: personal needs | Leader’s focus: departmental turn | Leader’s focus: the mission |
-->

**表 4-1. 权力、规则和注重业绩的文化特点**

| **以动力为导向的（病理）** | **注重规则（官僚主义）** | **注重业绩（遗传）** |
| --- | --- | --- |
| 低合作度 | 合作不尽人意 | 高水平合作 |
| 信使们被罚 | 被忽略的使者 | 信使接受培训 |
| 推卸的责任 | 责任范围狭窄 | 风险分担 |
| 劝阻缩小范围 | 容忍的桥梁 | 鼓励的桥梁 |
| 失败导致替罪羊 | 失败导致正义 | 失败导致调查 |
| 破碎的小说 | 小说导致问题 | 已执行 |
| 领导人的工作重点：个人需要 | 领导人的焦点：部门转弯 | 领导人的工作重点：任务 |

<!-- English original
Let’s look at some possible responses to an incident in each of the different organizational types. As shown in [Table 4-1](#ref-ch04_table_01), Westrum’s typology defines three <a id="ref-id1264"></a>organizational cultures—power-oriented (pathological), rule-oriented (bureaucratic), and performance-oriented (generative)—based <a id="ref-id1265"></a><a id="ref-id1266"></a><a id="ref-id1267"></a>on how information is processed and cooperation occurs. Suppose our fictitious organization has recently experienced an incident during which customers were unable to complete transactions and the business missed out on significant revenue. A recent change to how the application works was identified as a contributing factor to the incident. Here’s an example of how each type of organization might respond:
-->

让我们看看对每一不同组织类型的事件可能做出的反应。如[表 4-1](#ref-ch04_table_01)所示，Westrum 的类型定义了三种<a id="ref-id1264"></a> 组织文化——以权力为导向（病理），以规则为导向（官僚），以绩效为导向（基因）——基于如何处理信息并开展合作的<a id="ref-id1265"></a><a id="ref-id1266"></a><a id="ref-id1267"></a>。假设我们这个虚构的组织最近经历了一个事件，在事件中，客户无法完成交易，生意损失了可观的收入。最近对申请如何运作作了一次改变，这被认为是造成这一事件的一个因素。以下是每个类型组织可能如何作出反应的例子：

<!-- English original
**Power-oriented (pathological)**
-->

**以动力为导向的（病理）**

<!-- English original
The engineer who led the design of the new feature attempts to shift the blame away from the feature to another area of the application: “My design isn’t flawed; it’s the database performance that caused the incident!”
-->

领导新功能设计的工程师试图将责任从功能转移到应用程序的另一领域："我的设计没有缺陷；造成事件的是数据库性能！

<!-- English original
**Rule-oriented (bureaucratic)**
-->

**注重规则（官僚主义）**

<!-- English original
The engineering manager calls for an audit of all handoffs and documentation to prove that the engineering team followed all prescribed processes and procedures leading up to the incident. The manager then suggests that someone on the database team should be reprimanded.
-->

工程经理要求审计所有交割和单据，以证明工程团队遵守了导致该事件的所有规定流程和程序。经理随后建议，数据库团队中有人应受到训斥。

<!-- English original
**Performance-oriented (generative)**
-->

**注重业绩（遗传）**

<!-- English original
A cross-functional team comes together to better understand the nature of the outage. The team looks for ways to improve the performance of the new feature as well as process improvements that will allow for faster feedback on potential performance bottlenecks.
-->

一个跨功能团队聚集在一起，以更好地理解"The"的性质服务中断。该团队寻找改进新功能业绩的方法以及改进程序，以便能够更快地反馈潜在的业绩瓶颈。

<!-- English original
DORA’s research measures organizational culture by assessing attributes aligned with this typology. The findings consistently highlight a generative culture as being predictive of <a id="ref-id1268"></a>positive outcomes in software delivery and organizational performance.
-->

DORA 研究通过评估与这种类型相一致的属性来衡量组织文化。研究结果始终强调，基因文化可以预测<a id="ref-id1268"></a>软件交付和组织业绩的积极成果。

<!-- English original
<a id="sec-18"></a>
-->

<a id="sec-18"></a>

<!-- English original
### Characteristics of a Generative Culture
-->

### 创生型文化的特点

<!-- English original
DORA’s research<a id="ref-orgcult_gen_chrst"></a><a id="ref-genorgcult_charst"></a> and the Westrum model detail the hallmarks of a generative organization that contribute to its high performance and positive outcomes. These characteristics map closely to the principles that underpin successful SRE practices, as outlined in [Table 4-2](#ref-ch04_table_02).
-->

DORA 研究 <a id="ref-orgcult_gen_chrst"></a> <a id="ref-genorgcult_charst"></a> 和威斯特鲁姆模型详细描述了一个基因组织促进其高性能和积极成果的标志。这些特征与[表 4-2](#ref-ch04_table_02)概述的 SRE 成功做法所遵循的原则密切相近。

<!-- English original
<a id="ref-ch04_table_02"></a>
-->

<a id="ref-ch04_table_02"></a>

<!-- English original
**Table 4-2. Comparison of Westrum’s Generative and Reliability-Focused Cultures**

| **Westrum’s generative culture** | **Key elements of a reliability-focused culture** |
| --- | --- |
| Good information flow (messengers are trained) | Empowerment and trust, a data-driven mindset |
| High cooperation and trust | Collaboration and shared responsibility |
| Bridging between teams | Collaboration and shared responsibility |
| Conscious inquiry (failure leads to inquiry) | Blamelessness, learning and continuous improvement |
| Novelty is implemented | Learning and continuous improvement |
| Risks are shared | Collaboration and shared responsibility |
| Leader’s focus: the mission | Reliability as a core value and focus on the user |
-->

**表 4-2. 韦斯特鲁姆的基因和可靠性文化的比较**

| **韦斯特鲁姆的基因培养** | **注重可靠性的文化的关键要素** |
| --- | --- |
| 良好的信息流动（信使接受培训） | 增强能力和信任，一种以数据为动力的思维方式 |
| 高度合作与信任 | 协作与共同责任 |
| 团队之间的沟通 | 协作与共同责任 |
| 意识调查（失败导致调查） | 失职、学习和不断改进 |
| 已执行小说 | 学习与持续改进 |
| 风险分担 | 协作与共同责任 |
| 领导人的工作重点：任务 | 可靠性作为核心价值并注重用户 |

<!-- English original
Let’s explore each of the items in [Table 4-2](#ref-ch04_table_02) in a bit more detail:
-->

更详细地探讨[表 4-2](#ref-ch04_table_02)中的每个项目：

<!-- English original
**Good information flow (messengers are trained)**
-->

**良好的信息流动（信使接受培训）**

<!-- English original
In a generative culture, information flows freely and is actively sought out. Bad news is not suppressed or punished; instead, messengers are seen as valuable for bringing problems to light so they can be addressed. DORA connects this directly to practices like holding blameless postmortems, where the focus is on understanding system and process failures, not blaming individuals. Removing blame reduces fear, enabling teams to surface and solve problems more effectively.
-->

在遗传文化中，信息自由流通，并积极寻求。坏消息没有被压制或惩罚；相反，信使被视为是揭露问题以便解决问题的有价值的。DORA 将这一点直接与诸如持有无责复盘等做法联系起来，其中重点是理解系统和处理失败，而不是责备个人。消除指责可以减少恐惧，使各团队能够更有效地浮出水面和解决问题。

<!-- English original
**High cooperation and trust**
-->

**高度合作与信任**

<!-- English original
Generative organizations are characterized by high levels of cooperation and trust across teams and functions. This aligns strongly with the SRE emphasis on collaboration between development, quality assurance, operations, and information security. A high-trust culture allows people to experiment freely. DORA’s research has echoed findings from other studies, including Google’s [Project Aristotle](https://oreil.ly/BkbpX), that psychological safety—feeling safe to take risks—is the most important factor for a high-performing team. A culture that values psychological safety, trust, and respect contributes to productivity by allowing employees to focus on solving problems rather than navigating organizational politics.
-->

基因组组织的特点是各团队和职能之间高度合作和信任。这与 SRE 强调发展、质量保证、业务和信息安全之间的协作密切相关。一种高度信任的文化可以让人们自由地进行实验。DORA 研究也重复了其他研究的结论，包括 Google 的[亚里士多德项目](https://oreil.ly/BkbpX)，即心理安全感——感到安全冒险——是表现优异的团队最重要的因素。重视心理安全感、信任和尊重的文化，通过让雇员专注于解决问题而不是引导组织政治，有助于生产力。

<!-- English original
**Bridging between teams**
-->

**团队之间的沟通**

<!-- English original
Generative cultures actively encourage bridging, breaking down silos between different parts of the organization. This can be fostered through creating cross-functional teams, colocating different roles, or including more teams throughout the software development lifecycle. Informal discussions and collaboration between teams can also foster better communication and creative problem-solving.
-->

基因文化积极鼓励桥梁，打破组织不同部门之间的隔间。可以通过建立跨功能团队，组合不同的角色，或者在整个软件开发生命周期中包含更多的团队来推动这一发展。各团队之间的非正式讨论和合作也可促进更好的沟通和创造性的解决问题。

<!-- English original
**Conscious inquiry (failure leads to inquiry)**
-->

**意识调查（失败导致调查）**

<!-- English original
Rather than assigning blame when failures occur, generative organizations see them as opportunities for conscious inquiry. How an organization responds to a failure is crucial; when the response leads to questions about systemic issues and prevention, it strengthens the technical system, processes, and culture. Blameless postmortems are a key practice here, ensuring that learning and improvement, rather than punishment, are the outcomes of incidents. See Chapters [10](10-Incident-Management-and-On-Call.md#ref-ch10) and [11](11-Learning-from-Incidents.md#ref-ch11) for more information.
-->

基因组织认为，它们不是在失败时责备自己，而是将其作为有意识地进行调查的机会。一个组织如何应对失败至关重要；当答复导致出现系统性问题和预防问题时，它会加强技术系统、进程和文化。无责复盘是这里的一个关键做法，确保学习和改进而不是惩罚是事件的结果。详见第[10](10-incident-management-and-on-call.md#ref-ch10)和[11](11-learning-from-incidents.md#ref-ch11)章。

<!-- English original
**Novelty is implemented**
-->

**已执行小说**

<!-- English original
Generative cultures embrace and implement novel ideas, encouraging experimentation and a strong focus on continuous improvement. Giving employees the freedom to explore can lead to innovation and significant value for the organization. This applies not just to new products or features, but also to improvements in processes and collaboration.
-->

基因文化接受并落实新思想，鼓励实验，大力强调不断改进。给予员工探索的自由，可以带来创新，对组织具有重要价值。这不仅适用于新产品或新特征，也适用于工艺和协作的改进。

<!-- English original
**Risks are shared**
-->

**风险分担**

<!-- English original
Responsibility and risks are shared across the organization in a generative culture. Quality, throughput, reliability, and security are seen as everyone’s job. Practices such as developers sharing responsibility for maintaining code in production can improve collaboration and reduce risk. Automation also plays a role in risk reduction. See [Chapter 8](08-Service-Level-Objectives.md#ref-ch08) for more information about how SREs share risks with other teams.
-->

责任和风险在遗传文化中在整个组织中分担。质量、吞吐量、可靠性和安全性被视为每个人的工作。开发者分担维持生产中代码的责任等做法可以改善协作，降低风险。自动化在减少风险方面也发挥作用。关于 SRE 如何与其他团队分担风险的更多信息，请参见[第 8 章](08-service-level-objectives.md#ref-ch08)。

<!-- English original
**Leader’s focus: the mission**
-->

**领导人的工作重点：任务**

<!-- English original
In a generative culture, a leader’s primary focus is a well-defined mission. SRE views SLOs not as arbitrary targets but as a reflection of the underlying mission to make users happy.
-->

在基因文化中，领导者的首要重点是明确的任务。SRE 认为 SLO 不是任意的目标，而是反映了让用户快乐的根本性使命。

<!-- English original
These characteristics align strongly with the ethos of SRE, which emphasizes shared ownership of reliability, learning from incidents through blameless postmortems, cross-functional collaboration, and continuous improvement. DORA’s research validates that a culture exhibiting these traits is not just nice to have; it is a predictor of success in the very areas SRE aims to improve: software delivery speed, stability, organizational<a id="ref-id1269"></a><a id="ref-id1270"></a> performance, and even the well-being of the technical teams. This commitment to continuous learning and adaptation is at the heart of DORA’s philosophy: “Get better at getting better.”
-->

这些特征与 SRE 的特质高度一致，强调可靠性的共同所有权，通过无责复盘从事件中学习，跨功能协作，不断改进。DORA 研究证实，展示这些特征的文化不仅仅是一个不错的文化；它是对 SRE 领域成功的预测，其目的是提高：软件的交付速度、稳定性、组织<a id="ref-id1269"></a><a id="ref-id1270"></a> 业绩，甚至技术团队的福祉。持续学习和适应的这一承诺是 DORA 理念的核心：“更好地提高能力。”

<!-- English original
<a id="sec-19"></a>
-->

<a id="sec-19"></a>

<!-- English original
## How Learning Drives Culture
-->

## 学习如何推动文化发展

<!-- English original
As we saw in the <a id="ref-orgcltr_rellrn"></a><a id="ref-leng_relcult"></a>previous section, SDO performance and organizational performance are intrinsically linked to culture. DORA emphasizes that improving technology, processes, and capabilities alone is insufficient for success without a healthy culture.
-->

正如我们在前一节<a id="ref-orgcltr_rellrn"></a><a id="ref-leng_relcult"></a>中看到的，SDO 业绩和组织业绩与文化有着内在的联系。DORA 强调，没有健康的文化，单靠改进技术，流程和能力不足以取得成功。

<!-- English original
Learning drives culture by catalyzing a chain reaction. *Learning drives confidence, confidence drives behavior, and behavior, repeated over time, drives culture*.
-->

学习通过催化链式反应来推动文化。*学习驱动信心，信心驱动行为，行为，随时间推移而重复，驱动文化*.

<!-- English original
Shifting organizational culture can feel impossible, especially when we think about it in the abstract sense—culture as a state of mind or state of being. As [prominent MIT researcher and industrial anthropologist John Shook put it](https://oreil.ly/B6J2m), “The way to change<a id="ref-id1271"></a> culture is not to first change how people think, but instead to start by changing how people behave—what they do.” Stated another way: it’s easier to act your way to a new way of thinking than think your way to a new way of acting.
-->

转变的组织文化可能感到不可能，特别是当我们从抽象的意义上——文化作为思维状态或状态——来思考的时候。以[MIT 著名研究员和工业人类学家John Shook说：](https://oreil.ly/B6J2m)“改变的方式<a id="ref-id1271"></a>文化不是首先改变人们的思维方式，而是从改变人们的行为方式开始，而改变他们的行为方式。” 另一种方式是：用你的方式去思考新方式比用你的方式去思考新的方式容易。

<!-- English original
*How* people work, what they *do*, is the key to changing culture, which is arguably a more tractable problem to tackle. In turn, confidence, [a measure of self-efficacy or perceived capability](https://oreil.ly/Ap7fi), is a well-researched key to unlocking behavior change.
-->

*怎样* 人们工作，他们*做吗*，是改变文化的关键，可以说这是一个更可处理的问题。反过来，信心，[一种自我效能或感知能力](https://oreil.ly/Ap7fi)，是解锁行为变化的精密研究的关键。

<!-- English original
Training, in the <a id="ref-id1272"></a>context of adult learning, is not about spraying people with a fire hose of information and asking them to drink from it. Training is about *building confidence* and helping to fight imposter syndrome, particularly for individuals new to a team or the practice of SRE. Learning effectively acts as a “confidence engine” that <a id="ref-id1273"></a><a id="ref-id1274"></a>can shift your reliability-focused culture into high gear.
-->

训练，在成人学习<a id="ref-id1272"></a>中，不是用喷雾水管喷洒信息，请他们喝。训练是有关*建立信任*，帮助对抗冒牌货综合症，特别是针对刚加入团队或练习 SRE 的个人。学习有效地起到"自信引擎"的作用，<a id="ref-id1273"></a><a id="ref-id1274"></a>可以将你的以可靠性为重点的文化转移到高档。

<!-- English original
<a id="sec-20"></a>
-->

<a id="sec-20"></a>

<!-- English original
### Benchmarking Culture Through Confidence
-->

### 通过信心评估文化水平

<!-- English original
Measuring and <a id="ref-orgcltr_bnchmconf"></a><a id="ref-conf_asing"></a>evaluating culture is inherently difficult. However, one “low-toil” approach is to benchmark culture by assessing the self-reported confidence of individuals in their ability to perform tasks related to desired cultural traits and technical practices. This can be done through a structured<a id="ref-surv_assconf"></a> four-step process:

1. Defining survey questions
2. Grounding the rating scale
3. Measuring confidence over time
4. Analyzing/comparing results
-->

衡量和<a id="ref-orgcltr_bnchmconf"></a><a id="ref-conf_asing"></a>评价文化本身就很困难。然而，一种“低琐务”办法就是通过评估个人自我报告对完成与所期望的文化特征和技术做法有关的任务的能力的信心来衡量文化。可以通过结构化的<a id="ref-surv_assconf"></a>四步骤过程来实现：

1. 界定调查问题
2. 确定评级等级
3. 长期衡量信心
4. 分析/比较结果

<!-- English original
At Google, for example, the SRE EDU Orientation <a id="ref-id1275"></a><a id="ref-id1276"></a>program uses this method to [measure its effectiveness in moving the needle on confidence](https://oreil.ly/z3_Wz). Reliability culture questions are included in both SRE EDU Orientation and general developer onboarding surveys. These questions ask participants to rate their ability to perform specific tasks related to key SRE cultural attributes, such as:

- Explain the benefits of a blameless postmortem culture (blamelessness).
- Measure my service’s alignment with business goals using SLOs and error budgets (data-driven mindset).
- Use monitoring and alerting to make rational decisions about my service (data-driven mindset).
-->

例如在 Google，SREEDU 方向<a id="ref-id1275"></a><a id="ref-id1276"></a>程序使用这种方法来进行[测量其在打针时的功效](https://oreil.ly/z3_Wz)。SRE EDU 定向和一般开发商登机调查都包含可靠性文化问题。这些问题要求参与者对完成与关键 SRE 文化属性相关的具体任务的能力进行评分，如：。

- 解释无责复盘文化（无耻）。
- 使用 SLO 和错误预算（数据驱动的思维）衡量我的服务与业务目标的一致性。
- 利用监控和告警对我的服务做出理性的决定（数据驱动的心态）。

<!-- English original
The questions are all action-oriented and tied to learning objectives (“A student should be able to…”). We’ll cover this topic in more depth in [Chapter 5](05-SRE-Hiring-Training-and-Career-Management.md#ref-ch05).
-->

这些问题都以行动为导向，与学习目标有关（“学生应当......”）。将更深入地讨论这个话题[第 5 章](05-sre-hiring-training-and-career-management.md#ref-ch05)。

<!-- English original
To ensure that everyone thinks about these questions in the same way and to reduce variability in responses, it’s important to use a grounded rating scale rather than a simple numerical one. A grounded scale provides specific descriptions for each point. Our five-point rating scale is grounded on measures of confidence with the following descriptions:

- No idea where to start
- Could do it with someone’s help
- Could read docs and figure it out myself
- Could do it mostly from memory
- Could teach others mostly from memory
-->

若要让每个人都能以同样的方式思考这些问题，基准比额表为每一点提供了具体说明。我们的五分评级基于以下描述的信任措施：

- 不知道从何开始
- 需要别人帮忙才能做到
- 自己看文件，自己想出来
- 大部分都是从记忆中完成的
- 大部分可以从记忆中教别人

<!-- English original
To understand how <a id="ref-id1277"></a>training impacts confidence over time, these questions are surveyed at multiple points:

1. Pre-orientation
2. Post-orientation
3. One month post-orientation
4. Six months post-orientation
-->

为了了解<a id="ref-id1277"></a>培训如何影响信心，这些问题在多个方面进行了调查：

1. 方向前置
2. 后定向
3. 一个月后定向
4. 6 个月后定向

<!-- English original
In addition, we compare the survey results on self-reported confidence between participants who received training focused on reliability principles (SRE EDU Orientation) and those who went through general developer onboarding—what Google calls engEDU Google Tech Immersion (GTI). engEDU GTI is a foundational curriculum that prioritizes Google’s developer workflow and does not explicitly address reliability-focused concepts in depth. By collaborating with the engEDU team to ask the same three reliability-focused confidence questions at the same intervals, we can gauge how effective our SRE EDU Orientation program is at perpetuating Google’s reliability-focused culture.
-->

此外，我们比较了接受以可靠性原则为重点的培训的学员（SRE EDU 定向）和通过一般开发人员登机培训的学员（Google 称之为 engEDU Google Tech Immersion（GTI））之间关于自报信心的调查结果。engEDU GTI 是一套基础课程，优先安排 Google 开发人员的工作流程，没有在深度中明确涉及以可靠性为重点的概念。通过与 EngEDU 团队合作，在同一间隔时间询问同样的三个以可靠性为重点的信心问题，我们可以衡量我们的 SRE EDU 定向方案在使 Google 的可靠性为重点的文化永久化方面有多有效。

<!-- English original
[Table 4-3](#ref-ch04_table_03) summarizes the results of comparing the fraction of survey respondents who self-reported the highest levels of confidence (“Could do it mostly from memory” and “Could teach others mostly from memory”) across the SRE EDU and engEDU GTI onboarding programs. The survey results demonstrate that SRE EDU participants consistently report higher confidence in reliability-related areas at various points during their ramp-up, compared to their peers who went through general developer onboarding.
-->

[表 4-3](#ref-ch04_table_03) 总结了比较调查答卷人中自报最高信任程度的一小部分（“主要靠记忆完成”和“主要靠记忆完成的教学”）的结果，这些答复者跨越 SREEDU 和登机程序（engEDUGTI）。调查结果表明 SRE EDU 参与者在登机时不断报告，与经过一般开发商登机的同行相比，在不同的点上，对可靠性相关领域的信心更高。

<!-- English original
<a id="ref-ch04_table_03"></a>
-->

<a id="ref-ch04_table_03"></a>

<!-- English original
**Table 4-3. Relative performance of SRE EDU versus developer onboarding: benchmarking reliability culture through confidence**

| **Aspect of reliability culture** | **Post** | **1 month** | **6 months** |
| --- | --- | --- | --- |
| Explain the benefits of a blameless postmortem culture. | +23 pp | +19 pp | +28 pp<sup><a id="ref-id1278-marker"></a>[a](#ref-id1278)</sup> |
| Measure my service’s alignment with business goals. | +27 pp | +15 pp | +34 pp |
| Use monitoring and alerting to make rational decisions about my service. | +49 pp | +26 pp | +43 pp |
| <a id="ref-id1278"></a><br><sup>[a](#ref-id1278-marker)</sup> *pp* stands for percentage points. |
-->

**表 4-3. SRE EDU 相对于在机载上的开发者：通过信任确定可靠性文化的基准的相对表现**

| **可靠性文化的方面** | **员额** | **1 个月** | **6 个月** |
| --- | --- | --- | --- |
| 解释无责复盘文化。 | +23 页 | +19 pp （中文（简体） ）。 | +28 pp <sup><a id="ref-id1278-marker"></a>[a](#ref-id1278)</sup> （中文（简体） ）。 |
| 衡量我的服务与业务目标的一致性。 | +27 页 | +15 页 | +34 页 |
| 利用监控和告警来合理决定我的服务。 | +49 页 | +26 pp 单曲 | +43 页 |
| <a id="ref-id1278"></a><br><sup>[a](#ref-id1278-marker)</sup> *pp* stands for percentage points. |

<!-- English original
This data suggests that emphasizing reliability concepts as we do in SRE EDU Orientation is effective at building confidence on reliability-focused behaviors, which <a id="ref-id1279"></a><a id="ref-id1280"></a><a id="ref-id1281"></a>in turn reinforces our reliability-focused culture.
-->

这些数据表明，像我们在 SRE EDU 方向中那样强调可靠性概念，对于建立对可靠性重点行为的信心是有效的，而<a id="ref-id1279"></a> <a id="ref-id1280"></a> <a id="ref-id1281"></a>反过来又加强了我们以可靠性重点为重的文化。

<!-- English original
<a id="sec-21"></a>
-->

<a id="sec-21"></a>

<!-- English original
### Tailoring Training to Different Audiences
-->

### 为不同受众定制培训

<!-- English original
The previous <a id="ref-orgclt_efttrn"></a><a id="ref-trn_eftorgclt"></a>section shared a research-backed social science approach to tackling culture and demonstrated how training programs can perpetuate a positive culture by focusing on building confidence around a desired set of behaviors.
-->

上一个<a id="ref-orgclt_efttrn"></a><a id="ref-trn_eftorgclt"></a>节分享了研究支持的社会科学方法来处理文化问题，并展示了培训方案如何通过围绕一系列理想的行为而注重建立信任，从而维持一种积极的文化。

<!-- English original
Training programs can also help drive a significant culture shift using the same *learning → confidence → behavior → culture* ladder. Understanding the current state of your organization’s culture is key when designing a training program.<sup><a id="ref-id1282-marker"></a>[8](#ref-id1282)</sup> Tailoring the content and approach based on this organizational context and the characteristics of the individuals being trained is important. Key dimensions to consider include:

1. The organization’s maturity in adopting SRE principles
2. The individuals’ prior experience with SRE practices
3. Team members’ receptiveness to change
-->

培训方案还能够帮助利用同样的*——信心 ——行为 ——文化*阶梯推动文化的重大转变。了解贵组织文化的现状是设计培训方案的关键。<sup><a id="ref-id1282-marker"></a>[8](#ref-id1282)</sup> 调整内容和办法，以这种组织背景和受训人员的特点为基础，是很重要的。应考虑的关键方面包括：

1. 组织在通过 SRE 原则方面的成熟程度
2. 个人以往的 SRE 做法经验
3. 团队成员对变革的接受程度

<!-- English original
For organizations early in their SRE journey (low organizational maturity), addressing fundamental skill gaps is critical. This might involve training on how to use defect tracking systems, project planning models like Agile, version control systems, and shared tool repositories, as well as training on how to write design documents.
-->

对于在 SRE 年初（组织成熟度低）的历程中，解决基本技能差距至关重要。这可能需要就如何使用缺陷跟踪系统、Agile 等项目规划模型、版本控制系统和共享工具存储器进行培训，以及就如何编写设计文件进行培训。

<!-- English original
Understanding the existing team mix is also essential. Individuals can be categorized based on their SRE experience and receptiveness to new ways of working. For example:

- *Change curious* team members are often individuals who are new to the company and have less or no experience with SRE practices. They frequently ask questions like “Why do we do things this way?” and “Why is this process different from what I learned in orientation?” This curiosity can be helpful for driving behavior change across the organization that in turn drives culture change. Ensure that your training program matches the aspirational behavior you are striving toward, even if it hasn’t been universally adopted yet.
- *Change resisters* are employees who are skeptical about the organization’s desire to adopt SRE ways of working. To help them overcome their skepticism, these individuals typically want to know “What’s in it for me?”
- *Change champions* are often individuals who are new to your company but have a high level of SRE experience from elsewhere. Give SRE change champions a platform to share their success stories (e.g., how SRE dramatically reduced instances of being paged in the middle of the night, how eliminating valueless toil gave them more free time to work on more interesting problems, or how they were able to improve the reliability of their services in a way that the business cheered). Storytelling can be a very effective vehicle for driving change and convincing the change resisters that this new SRE way of working is worth buying into.
-->

了解现有的团队组合也至关重要。个人可以根据他们的 SRE 经验和对新工作方式的接受程度进行分类。例如：

- *变换好奇心* 团队成员往往是公司新人，在 SRE 做法方面经验较少或没有经验的个人。他们经常问“我们为什么这样做？”和“为什么这一进程与我在定向中学到的有所不同？” 这种好奇心可以帮助推动整个组织的行为改变，进而推动文化改变。也确保训练计划符合你所追求的渴望行为，
- *改变阻力器*是怀疑该组织希望采用 SRE 工作方式的员工。这些人通常想知道“我有什么好处？
- *更换冠军* 往往是对你们公司来说是新人，但从别处获得高水平 SRE 经验的个人。给 SRE 变革冠军一个平台来分享他们的成功故事（例如，如何 SRE 在深夜中大幅降低被呼呼的事例，如何消除无价值琐务给他们更多的自由时间去研究更有趣的问题，或者如何以商业欢呼的方式提高服务可靠性）。故事讲述可以是一个非常有效的载体，可以驱动变革，并说服抵抗变革者相信这种新的 SRE 工作方法值得被买进。

<!-- English original
Tailoring the format and content to these distinct needs helps ensure the training resonates with each group and maximizes your chances of successfully seeding and growing an <a id="ref-id1283"></a><a id="ref-id1284"></a>effective reliability-focused culture.
-->

使格式和内容适应这些独特的需要有助于确保培训与每个群体产生共鸣，并最大限度地增加成功培育和培育<a id="ref-id1283"></a><a id="ref-id1284"></a> 注重可靠性的有效文化的机会。

<!-- English original
<a id="ref-ch04_practical_considerations"></a>
-->

<a id="ref-ch04_practical_considerations"></a>

<!-- English original
<a id="sec-22"></a>
-->

<a id="sec-22"></a>

<!-- English original
## Practical Considerations
-->

## 实践中的注意事项

<!-- English original
If you are already <a id="ref-sre_adoptcons"></a>working in an environment with a healthy, reliability-focused culture with many or all of the features described previously, you can probably stop reading here and skip ahead to the next chapter. However, if you are actively trying to bring SRE to your organization and bootstrap a reliability-focused culture by targeting positive behaviors, the sections that follow provide some practical advice on how to approach this.
-->

如果你已经<a id="ref-sre_adoptcons"></a>在一个健康，可靠，注重文化，具有前面描述的许多或所有特征的环境中工作，你可能可以在这里停止阅读，并跳过下一章。然而，如果你正积极尝试给组织带来 SRE，并通过针对积极行为来抑制一种注重可靠性的文化，下面的章节会就如何处理这一点提供一些实际的建议。

<!-- English original
The journey toward robust SRE practices and a reliability-focused culture doesn’t always begin with a blank slate or an organization-wide, top-down mandate. More often, it starts with pragmatic, focused efforts within specific contexts. For many organizations, especially those outside the hyperscale world where SRE originated, the full breadth of SRE theory can feel overwhelming. The key is to distill its core principles into actionable, standalone strategies that deliver tangible value quickly, thereby building momentum and fostering cultural change organically. As we discussed in the previous sections, small changes in behavior, repeated over time, can catalyze significant changes in organizational culture.
-->

走向强健的 SRE 实践和注重可靠性的文化并非总能从空白的板块或全组织自上而下的任务开始。更经常的情况是，它从具体情况下的务实、重点突出的努力开始。对于许多组织，特别是起源于 SRE 的超规模世界以外的组织来说，SRE 理论的全广可以感到压倒性。关键是将其核心原则提炼成可操作的独立战略，迅速提供有形价值，从而形成势头，有机地促进文化变革。正如我们在前几节所讨论的，行为上的小变化，随着时间的流逝而反复出现，可以催化组织文化的重大变化。

<!-- English original
Two primary pathways have proven effective for this incremental adoption: evolving reliability within existing “brownfield” systems and instilling it from inception in “greenfield” projects. Both approaches, when executed thoughtfully, can serve as powerful levers for introducing SRE concepts such as SLOs, error budgets, and a learning-oriented culture, even before a formal SRE function exists.
-->

事实证明，这种逐步采用有两个主要途径是有效的：在现有“褐色”系统内逐步提高可靠性，并从一开始就将其注入“绿色”项目。这两种方法，如果经过深思熟虑地执行，可以成为引入 SRE 概念的强大杠杆，如 SLO，错误预算，以及一种注重学习的文化，甚至在正式 SRE 函数存在之前。

<!-- English original
<a id="sec-23"></a>
-->

<a id="sec-23"></a>

<!-- English original
### The Brownfield Evolution: Cultivating Reliability in Existing Systems
-->

### 改造已有系统：逐步提升可靠性

<!-- English original
Most <a id="ref-sre_adoptcons_exbwnsys"></a><a id="ref-brwnfld_relfoccul"></a>organizations have a portfolio of existing services, many of which are critical to the business and have been developed in-house over time. These “brownfield” systems, with their established operational patterns and, often, accumulated technical debt, might seem like challenging candidates around which to build a reliability-focused culture. However, they offer a rich environment for demonstrating the immediate benefits of SRE practices precisely because the impact of improved reliability can be so keenly felt. This helps build momentum. The core idea is to select a suitable existing service and use it as a pilot for SRE principles, working backward from an ideal state that is “reliable enough” given business objectives for current performance and then charting a plan of action to bridge the gap. In completing the steps outlined here, you are also seeding critical cultural elements, which should make additional change easier to achieve.
-->

<a id="ref-sre_adoptcons_exbwnsys"></a> <a id="ref-brwnfld_relfoccul"></a> 大部分组织都有一套现有的服务组合，其中许多服务对业务至关重要，并随着时间的推移在内部得到发展。这些“褐色”系统，其既定的运作模式，而且常常积累技术债务，似乎对建立以可靠性为重点的文化的候选者构成挑战。然而，它们为展示 SRE 做法的直接好处提供了丰富的环境，正是因为可以如此敏锐地感受到提高可靠性的影响。这有助于建立势头。核心思想是选择合适的现有服务，并将其作为 SRE 原则的试点，从理想状态下“可靠”的当前业绩业务目标向后工作，然后制定缩小差距的行动计划。在完成这里概述的步骤时，你们还正在培育关键的文化要素，这将使更多的变革更容易实现。

<!-- English original
<a id="sec-24"></a>
-->

<a id="sec-24"></a>

<!-- English original
#### Educate your stakeholders
-->

#### 向利益相关方普及相关知识

<!-- English original
Before beginning to <a id="ref-id1285"></a>think about implementation, it’s necessary to establish a foundational understanding of key concepts across developers, operators, and business representatives. A joint training, teaching the basics of reliability engineering to relevant stakeholders from all parts of an organization—everyone who is involved in the lifecycle of a service—has proven to be an effective initial step. This type of training also demonstrates learning and continuous improvement.
-->

在开始<a id="ref-id1285"></a>考虑实施之前，有必要建立开发者、运营者和企业代表对关键概念的基本理解。联合培训，向有关组织各部门利益相关方 讲授可靠性工程的基本知识——每个参与服务生命周期的人——已证明是一个有效的初步步骤。这种培训也表明学习和不断改进。

<!-- English original
<a id="sec-25"></a>
-->

<a id="sec-25"></a>

<!-- English original
#### Select your starting point
-->

#### 选择起点

<!-- English original
Choosing the right service to begin your incremental journey <a id="ref-id1286"></a>to SRE is a crucial step. Not all services are created equal for this purpose. Ideal candidates typically exhibit one or more of the following characteristics:
-->

选择正确的服务开始你的渐进旅程<a id="ref-id1286"></a>至 SRE 是一个关键的步骤。并非所有服务都是为此目的而平等设立的。理想候选人通常具有以下一种或多种特征：

<!-- English original
**Business criticality or visible pain**
-->

**商业临界值或可见疼痛**

<!-- English original
Pick a service whose reliability (or lack thereof) matters.
-->

选择一个可靠性（或缺乏可靠性）很重要的服务。

<!-- English original
**A reasonably engaged team**
-->

**合理参与的团队**

<!-- English original
While you don’t need full SRE converts, having development and operations teams (or a DevOps team) willing to experiment and try out new behaviors is beneficial.
-->

需要的不是完全的 SRE 转换，拥有开发与操作团队（或 DevOps 团队）愿意尝试和尝试新的行为是有好处的。

<!-- English original
**Internally developed with code access**
-->

**内部开发，可访问代码**

<!-- English original
The ability to instrument and make code changes to the service is helpful and is one way to model the cultural tenet of empowerment.
-->

能够对服务进行仪器和代码修改是有用的，是树立赋予权力的文化宗旨的一种模式。

<!-- English original
In situations where an organization lacks the ability to instrument code—for example, adding a monitoring or logging library—developing this skill is helpful for building an initial reliability-focused culture because it lays the foundation for the service performance data necessary for informed decision making. This can be achieved through monitoring workshops and by implementing the appropriate tooling to collect application metrics (see [Chapter 9](09-Observability-and-Monitoring.md#ref-ch09)).
-->

在某一组织缺乏仪器编码能力的情况下——例如，增加一个监控或记录库——开发这种技能有助于建立初步的以可靠性为重点的文化，因为它为知情决策所需的服务业绩数据奠定了基础。可以通过监控讲习班和采用收集应用指标的适当工具来实现这一点（见[第 9 章](09-observability-and-monitoring.md#ref-ch09)）。

<!-- English original
<a id="sec-26"></a>
-->

<a id="sec-26"></a>

<!-- English original
#### Assess maturity and discover baseline reliability
-->

#### 评估成熟度并确定可靠性基线

<!-- English original
Before diving <a id="ref-id1287"></a>into specific metrics, it is valuable to assess the service’s broader operational context using a maturity matrix. As detailed in [Chapter 7](07-SRE-Engagement-Models.md#ref-ch07), SRE engagements do not always start with SLOs; sometimes, more prominent operational challenges—such as excessive toil or unmanaged risks—must be addressed first. A maturity matrix allows you to evaluate where the organization stands across dimensions such as operational processes, risk management, and velocity.
-->

在潜入特定度量衡<a id="ref-id1287"></a>之前，使用成熟度矩阵评估服务更广泛的操作环境是有价值的。正如[第 7 章](07-sre-engagement-models.md#ref-ch07)所详述的，SRE 参与并不总是从 SLO 开始；有时，必须首先解决更为突出的业务挑战——例如过度琐务或未经管理的风险。成熟度矩阵使您能够评价本组织在业务进程、风险管理和速度等不同层面所处的位置。

<!-- English original
Identifying whether a team is in a reactive phase (focused on fixing outages) or a proactive phase (managing dependencies and risks) provides the necessary grounding for a clear team charter and roadmap. These documents ensure that the SRE engagement solves the unique challenges relevant to that specific stage of the team’s lifecycle, rather than applying a one-size-fits-all solution.
-->

确定一个团队是否处于被动反应阶段（侧重于确定服务中断），还是处于主动反应阶段（管理依赖性和风险），为明确的团队章程和路线图提供了必要的基础。这些文件确保 SRE 参与解决与团队生命周期这一特定阶段相关的独特挑战，而不是采用一刀切的解决办法。

<!-- English original
Once the maturity level is understood and a promising experimental service is chosen, the next imperative is to understand the service’s specific performance and reliability state. Assumptions and anecdotal evidence are insufficient; you need data. It is here that defining and measuring SLIs directly tied to critical user journeys (CUJs) comes into play, which in turn reinforces the organization’s focus on the user, which underpins the culture you are building.
-->

一旦了解了成熟程度，选择了有希望的实验服务，下一个当务之急就是了解服务的具体性能和可靠性状态。假设和传闻证据不足；你需要数据。定义和衡量 SLI 直接与关键用户路径（CUJs）联系在一起，这反过来又加强了组织对用户的关注，而这种关注是你们正在建设的文化的基础。

<!-- English original
This involves adding code or configuring tools to emit these metrics if it isn’t happening already. Modern application performance monitoring (APM) tools, logging platforms, and time-series databases are invaluable here. For an internally developed service, developers can add custom metrics specific to CUJs or business transactions. For example, for an ecommerce checkout service, an SLI might be the success rate of “order placement” attempts.

> **Warning**
>
> Defining the truly critical user journeys can be difficult, and adding instrumentation that directly measures a CUJ can be hard or impractical. You may have to rely on proxies that minimize the gap between what you can measure and what you wish you could measure.
-->

包括增加代码或配置工具，以释放这些指标，现代应用性能监控（APM）工具，伐木平台，以及时间序列数据库在此都非常宝贵。对于内部开发的服务，开发者可以添加针对 CUJs 或商业交易的定制度量衡。例如，对于电子商务的验收服务来说，SLI 可能是“订单放置”尝试的成功率。

> **警告**
>
> 定义真正关键用户路径可能很困难，而增加直接测量一个 CUJ 的仪器可能很困难或不切实际。你可能必须依靠一些代词，来将你能够测量到的和希望测量到的之间的空隙最小化。

<!-- English original
<a id="sec-27"></a>
-->

<a id="sec-27"></a>

<!-- English original
#### Have the crucial conversation
-->

#### 开展关键对话

<!-- English original
This conversation <a id="ref-id1288"></a>should answer the fundamental question: is our current reliability good enough?
-->

这段谈话<a id="ref-id1288"></a>应该回答一个根本的问题：我们目前的可靠性是否足够好？

<!-- English original
With baseline SLI data accumulating (ideally over a few business cycles to capture typical fluctuations), the next step is to bridge the technical and business domains. This involves presenting the current reliability picture, in SRE-focused terms, to business stakeholders, product owners, and key users of the service. This approach continues to build the organization’s muscle in focusing on the user and gives teams further practice in the behaviors that strengthen collaboration and shared responsibility between all parties.
-->

有了基线 SLI 数据积累（理想的是在几个商业周期内，以捕捉典型的波动），下一步是将技术和商业领域联系起来。这涉及到以 SRE-重点术语向企业利益相关方，产品所有人，以及服务的关键用户介绍当前可靠性图景。这种做法继续培养本组织注重用户的实力，使团队在加强各方协作和分担责任的行为方面进一步实践。

<!-- English original
This isn’t about presenting a wall of dashboards. It’s about a focused conversation: “What is the actual business impact when the service is slower than X, or unavailable for Y minutes, or Z% of transactions fail?”
-->

这并不是要展示一面仪表板墙。讨论焦点话题 ：“ 当服务比 X 慢，或无法使用 Y 分钟，或交易的 Z%失败时，实际业务影响如何？ ”

<!-- English original
Why does this matter? This conversation is foundational: it connects technical performance directly to business value and user satisfaction. It’s also the point where the need for, and the targets for, SLOs emerge naturally. Often, there’s a disconnect between what engineering *thinks* is acceptable and doable (a tendency toward underestimation), what business stakeholders *think* is necessary (a tendency toward overestimation), and what customers *actually* need or expect.
-->

这有什么关系？这种对话是基础性的：它把技术表现直接与业务价值和用户满意度联系起来。也正是这个点，需要，以及目标 SLO 自然出现。通常，在工程*认为*是可以接受的和可以实现的（一种低估的倾向），商业利益相关方*认为（ ）*是必要的（一种高估的倾向），以及客户*其实*需要或期望的之间，存在着脱节。

<!-- English original
While securing leadership buy-in is vital, involving individual engineering and product team members in these crucial reliability conversations empowers them to genuinely value and understand how to prioritize reliability in practice, recognizing it as a paramount system feature that necessitates concrete action and investment of time and energy to achieve. Conducting these conversations helps the organization move away from a deploy-at-any-cost mentality toward a balance between velocity and stability, infusing reliability into the organization’s culture as a core value.
-->

虽然确保领导力的接受至关重要，但让单个工程和产品团队成员参与这些关键的可靠性对话，使他们有能力真正重视和了解如何在实际中优先确定可靠性，认识到这是一个最重要的系统特征，需要采取具体行动，投入时间和精力来实现。进行这些对话有助于本组织摆脱以任何成本部署的心态，转向速度和稳定性之间的平衡，将可靠性作为核心价值纳入本组织的文化。

<!-- English original
<a id="sec-28"></a>
-->

<a id="sec-28"></a>

<!-- English original
#### Define initial SLOs
-->

#### 制定初始 SLO

<!-- English original
The insights <a id="ref-id1289"></a>from the business conversation directly feed into defining your first SLOs (see [Chapter 8](08-Service-Level-Objectives.md#ref-ch08)) for the brownfield service.
-->

商业对话中的见解<a id="ref-id1289"></a>直接为定义你的第 SLO（见[第 8 章](08-service-level-objectives.md#ref-ch08)）为棕田服务提供素材。

<!-- English original
These SLOs represent a shared commitment to the reliability of the service, which should be implicitly or explicitly aligned with user expectations. They are also tied to correlation with other business metrics (e.g., user churn, revenue impact), reinforcing the organization’s focus on the user.
-->

这些 SLO 代表了对服务可靠性的共同承诺，应当以暗示或明确的方式与用户的期望保持一致。它们也与其他商业衡量标准（例如用户的分类、收入影响）的相关性相联系，加强了本组织对用户的关注。

<!-- English original
Some characteristics of good initial SLOs for a brownfield service are:
-->

棕田服务的一些良好初始 SLO 特征是：

<!-- English original
**Simple**
-->

**简单**

<!-- English original
Focus on two or three critical SLIs that emerged as important from the business discussion. Don’t try to boil the ocean. Once the simple SLOs prove their value, you can iterate from there.
-->

专注于从商业讨论中产生的重要内容的两三个关键 SLI。也不要试图煮海。一旦简单 SLO 证明了它们的价值，你可以从那里去除。

<!-- English original
**Realistic**
-->

**现实主义**

<!-- English original
Base them on current performance and what the business deems “good enough” or a reasonable stretch goal. If your current availability is 99.5%, setting an initial SLO of 99.999% is likely setting yourself up for failure. Learning and continuous improvement is key and requires the entire organization to work toward the new target SLO.
-->

依据的是当前业绩以及企业认为“足够好”或合理拉长的目标。如果您当前可用性 是 99.5%，设置一个 99.999 %的初始 SLO 很可能是为自己失败而设。学习和不断改进是关键所在，需要整个组织努力实现新的目标 SLO。

<!-- English original
**Understood and agreed upon**
-->

**理解和同意**

<!-- English original
Both engineering and business stakeholders should understand what the SLO means and agree it’s a worthwhile target. Getting to this agreement again reinforces the collaboration and shared responsibility that underpin a healthy reliability-focused culture.
-->

工程和企业利益相关方都应该明白 SLO 的含义，并认同它是一个值得追求的目标。达成这项协议再次加强了协作和共同责任，而这种合作和责任是健康、以可靠性为重点的文化的基础。

<!-- English original
<a id="sec-29"></a>
-->

<a id="sec-29"></a>

<!-- English original
#### Introduce blameless postmortems
-->

#### 引入无责复盘

<!-- English original
With an SLO in place, any <a id="ref-id1290"></a><a id="ref-id1291"></a><a id="ref-id1292"></a>significant deviation (an SLO breach or a notable incident affecting the service) becomes a prime opportunity to introduce another core element of a reliability-focused culture: blamelessness, which can be channeled explicitly through the action of writing a blameless postmortem.
-->

有了 SLO，任何<a id="ref-id1290"></a><a id="ref-id1291"></a><a id="ref-id1292"></a>重大偏差（一个 SLO 违反或影响服务的重大事件）就成为引入以可靠性为重点的文化的另一个核心要素：无责，可以通过无责复盘。

<!-- English original
After an incident is resolved and the team enters the learning phase (see [Chapter 10](10-Incident-Management-and-On-Call.md#ref-ch10)), the assessment process must model and reinforce psychological safety. The operational goal is to learn and improve the system (see [Chapter 11](11-Learning-from-Incidents.md#ref-ch11)), not to identify individuals to blame. Assume everyone acted with good intentions based on the information they had at the time.
-->

事件解决后，队伍进入学习阶段（参见[第 10 章](10-incident-management-and-on-call.md#ref-ch10)），评估过程必须建模和加强心理安全感。业务目标是学习和改进系统（见[第 11 章](11-learning-from-incidents.md#ref-ch11)），而不是确定要责备的个人。假设每个人都根据当时掌握的信息，有良好的意愿行事。

<!-- English original
<a id="sec-30"></a>
-->

<a id="sec-30"></a>

<!-- English original
#### Spread the word and iterate
-->

#### 分享经验并持续迭代

<!-- English original
As you implement these steps for the brownfield service—measuring SLIs, defining SLOs with business input, and learning from incidents blamelessly—you are not just improving that one service. You are building momentum for your reliability-inspired culture:
-->

”“在为棕田服务执行这些步骤时——衡量 SLI，用商业投入来界定 SLO，从事件中毫无指责地学习——你不仅仅是在改进这一服务。你正在建立动力，你的可靠性激发文化：

<!-- English original
**Showcase wins**
-->

**显示大小写胜负**

<!-- English original
Share the progress. “By making our new latency SLO for service X a priority, we identified and fixed a bottleneck, improving user experience by Y% and reducing complaints by Z%.”
-->

分享进展。“我们把 X 服务的新延迟 SLO 列为优先事项，我们确定并确定了瓶颈，将用户体验提高 Y%，将投诉减少 Z%。”

<!-- English original
**Iterate**
-->

**斜体**

<!-- English original
Revisit SLOs periodically. Are they still the right ones? Are the targets appropriate? As the service evolves, so should its metrics (SLIs) and reliability goals.
-->

SLO 定期重访。他们还是对的吗？目标合适吗？随着服务的发展，其衡量标准（SLI）和可靠性目标也应如此。

<!-- English original
**Expanding the culture**
-->

**扩大文化**

<!-- English original
The success you demonstrate and the structured, data-driven operational approach<a id="ref-id1293"></a><a id="ref-id1294"></a> taken with this pilot service can inspire other teams to ask, “How can we do that for our service?”
-->

你所展示的成功和在这项试点服务中采用的有条理、数据驱动的操作方法<a id="ref-id1293"></a><a id="ref-id1294"></a>可以激励其他团队问：“我们如何为我们的服务这样做？”

<!-- English original
<a id="sec-31"></a>
-->

<a id="sec-31"></a>

<!-- English original
### The Greenfield Design: Engineering Reliability from Day Zero
-->

### 设计全新系统：从第一天起就构建可靠性

<!-- English original
The second <a id="ref-sre_adoptcons_nwgrnfldsys"></a><a id="ref-grnfld_relfoccul"></a>powerful approach to incremental SRE adoption is in “greenfield” projects—designing new systems with reliability as a core nonfunctional requirement from the beginning. This offers a different set of advantages, including the ability to budget for and bake in best practices without battling existing architectural constraints or entrenched operational habits. By building the muscle memory around key behaviors from day zero, you can ensure your reliability-focused culture will grow and scale alongside your greenfield service. This section outlines the steps to follow with this approach.
-->

采用<a id="ref-sre_adoptcons_nwgrnfldsys"></a><a id="ref-grnfld_relfoccul"></a>的第二个强有力的渐进式 SRE 方法是在 " 绿地 " 项目中，即从一开始就设计可靠性为核心不起作用要求的新系统。这提供了不同的优势，包括能够为最佳做法编制预算和烘焙，而不与现有的建筑限制或根深蒂固的业务习惯作斗争。通过从零天开始围绕关键行为构建肌肉记忆，可以确保你的可靠性聚焦文化与你的绿地服务同时增长和规模化。本节概述了采用这一办法应采取的步骤。

<!-- English original
<a id="sec-32"></a>
-->

<a id="sec-32"></a>

<!-- English original
#### Use SLOs as a design input
-->

#### 将 SLO 作为设计依据

<!-- English original
In a greenfield <a id="ref-id1295"></a>scenario, the conversation about SLOs happens *before* any significant code is written or infrastructure is provisioned. This means you can set the stage for embedded reliability as a core value and a strong focus on the user right from the start.
-->

在绿地<a id="ref-id1295"></a>的情景中，关于 SLO 的对话发生*之前的*任何重要的代码都是写成的或提供基础设施的。这意味着你可以为嵌入式可靠性设定一个舞台，作为核心值，并从一开始就强烈关注用户。

<!-- English original
Just as with the brownfield approach, product owners, business stakeholders, and potential users are involved early, practicing collaboration and shared responsibility. The discussion with these stakeholders, however, is forward-looking, asking questions like:

- “For this new service to be successful and make our customers happy, what level of availability will it need?”
- “What are the critical user journeys, and how fast do they need to be?”
- “What level of errors can users tolerate before they lose trust or abandon the service?”
-->

与棕田方法一样，产品所有人，企业利益相关方，潜在用户也参与早期，实践合作，分担责任。与这些利益相关方的讨论是前瞻性的，提出如下问题：

- “为了使这项新服务获得成功，使我们的客户感到高兴，它需要达到何种水平可用性？”
- “关键用户路径是什么，需要多快？”
- “用户在失去信任或放弃服务之前能够容忍何种程度的错误？”

<!-- English original
Additionally, SLOs drive architecture. These co-defined SLOs become fundamental inputs into the system’s design. If a service requires 99.99% availability, this might lead you away from certain single-homed architectures and toward designs incorporating redundancy, automated failover, and advanced incident response. If low latency for a particular API endpoint is critical, this informs choices about caching strategies, database technologies, and data locality. Using SLOs as design inputs brings a data-driven mindset to system design viewed through a reliability-focused lens.
-->

此外，SLO 驱动架构。这些共同定义 SLO 成为系统设计的基本投入。如果服务需要 99.99% 可用性，这可能导致你远离某些单居式建筑，转向包含冗余，自动故障和高级的设计事件响应。如果某一 API 个特定终点的延迟低值是关键，则这为缓存策略、数据库技术和数据位置的选择提供了信息。使用 SLO 作为设计投入，为通过可靠性聚焦镜头查看的系统设计带来了一种数据驱动的思维模式。

<!-- English original
<a id="sec-33"></a>
-->

<a id="sec-33"></a>

<!-- English original
#### Engineer the system to meet the SLOs
-->

#### 设计满足 SLO 的系统

<!-- English original
With SLOs defined, the <a id="ref-id1296"></a>engineering team has clear reliability targets that it is empowered to design and build against. This influences several aspects that ultimately let the team practice behaviors that embed reliability as a core value in the product and organization:
-->

有了 SLO 的定义，<a id="ref-id1296"></a>工程队有明确的可靠性目标，它被授权进行设计和建造以对抗。这使得团队在操作中的行为将可靠性作为产品和组织的核心价值。

<!-- English original
**Technology choices**
-->

**技术选择**

<!-- English original
Selections of databases, messaging queues, load balancers, and even programming languages or frameworks might be influenced by their known reliability characteristics and support for observability.
-->

数据库的选择，消息队列，负载均衡，甚至编程语言或框架也可能受到其已知的可靠性特征和对可观测性的支持的影响。

<!-- English original
**Architectural patterns**
-->

**建筑格局**

<!-- English original
Teams can design for fault isolation (so one component failure doesn’t cascade), redundancy at critical points, and graceful degradation (so noncritical features can be disabled under load to protect core functionality). In such decoupled systems, where retries between components become more common for reliability, idempotent operations—ensuring that requests processed multiple times have the same effect as a single execution—become conscious design choices.
-->

团队可以设计断层隔离（因此一个组件故障不会级联），在临界点冗余，以及优雅降级（因此非关键特性可以在负载下被禁用以保护核心功能）。在这种脱钩系统中，组件之间的重复对可靠性来说更加常见，因此，“独家操作”——确保处理的请求多次具有与单一执行相同的效果——成为自觉的设计选择。

<!-- English original
**Instrumentation as a feature**
-->

**将仪器作为特色**

<!-- English original
SLIs are not an afterthought. Monitoring and observability hooks are built into the service as it’s developed. Dashboards for tracking SLO compliance can be created alongside the features themselves.
-->

SLI 并非事后考虑。监控和可观测性钩子随着开发而建在服务中。跟踪 SLO 的达盘可以和功能本身一起创建。

<!-- English original
**Testing for reliability**
-->

**可靠性测试**

<!-- English original
This includes not just functional testing but also performance testing, load testing to validate that the system behaves as expected, and potentially chaos engineering experiments (on a small scale, initially) to uncover unexpected behavior under stress and failure conditions.
-->

这不仅包括功能测试，还包括性能测试，装入测试以验证系统的行为是否如预期，以及潜在的混乱工程实验（小规模，最初）以揭示压力和故障条件下的意外行为。

<!-- English original
<a id="sec-34"></a>
-->

<a id="sec-34"></a>

<!-- English original
#### Establish operational readiness from the start
-->

#### 从一开始就做好运维准备

<!-- English original
A greenfield project <a id="ref-id1297"></a>also provides the opportunity to establish sound operational practices from day one that strengthen the reliability-focused culture you are building. These include:
-->

绿地项目<a id="ref-id1297"></a>也提供机会，从第一天起就建立健全操作做法，加强你们正在建设的以可靠性为重点的文化。其中包括：

<!-- English original
**Automated deployments**
-->

**自动 部署**

<!-- English original
Implement <a id="ref-id1298"></a><a id="ref-id1299"></a>robust CI/CD pipelines that include automated testing and safe rollback mechanisms.
-->

实施<a id="ref-id1298"></a> <a id="ref-id1299"></a> 坚固 CI/ CD 管道，包括自动测试和安全 回滚 机制。

<!-- English original
**Clear runbooks and playbooks**
-->

**清除运行本和游戏本**

<!-- English original
Document <a id="ref-id1300"></a><a id="ref-id1301"></a><a id="ref-id1302"></a>how to operate the service, diagnose common issues, and respond to alerts. This documentation can be simple at first.
-->

<a id="ref-id1300"></a> <a id="ref-id1301"></a> <a id="ref-id1302"></a>号文件如何操作服务，诊断常见问题，并回复告警。这份文件一开始可以简单。

<!-- English original
**Proactive capacity planning**
-->

**主动性容量规划**

<!-- English original
Make <a id="ref-id1303"></a>initial estimates for resource needs based on expected load and SLOs.

> **Brownfield Versus Greenfield Approaches**
>
> The greenfield approach avoids the “technical archaeology” often required in brownfield projects. There’s less unlearning of old habits and more opportunity to establish good SRE-aligned practices from scratch. However, it can be challenging to accurately predict usage patterns and failure modes for a brand-new service.
-->

根据预期负荷对资源需求作出初步估计<a id="ref-id1303"></a>和 SLO。

> **布朗菲尔德·弗苏斯·格林菲尔德方法**
>
> 绿地方法避免了棕地项目中经常需要的“技术考古学”。也有更多机会建立良好 SRE- 一致的做法。然而，准确预测全新的服务使用模式和失败模式可能具有挑战性。

<!-- English original
By launching a new <a id="ref-id1305"></a><a id="ref-id1306"></a>service that is well-instrumented, has clear reliability targets co-defined with the business, and is designed to meet them, you create a powerful internal showcase of “SRE thinking” in action, which in turn reinforces a robust reliability-focused culture.
-->

通过推出新的<a id="ref-id1305"></a><a id="ref-id1306"></a>服务，这种服务具有良好的手段，具有与企业共同定义的明确可靠性目标，并且旨在满足它们，你创造了一个强大的内部展示“SRE 思维”在行动中，这反过来又强化了一种强大的以可靠性为重点的文化。

<!-- English original
<a id="sec-35"></a>
-->

<a id="sec-35"></a>

<!-- English original
### Error Budgets: SLO-Driven Operations
-->

### 错误预算：以 SLO 驱动运维

<!-- English original
While establishing<a id="ref-id1307"></a><a id="ref-id1308"></a> SLOs for a brownfield service or designing them into a greenfield one is an excellent first step, the concept of an error budget is what makes an SLO actionable and transformative for day-to-day decision making. Error budgets are meant to mediate the collaboration and shared responsibility at the core of a reliability-focused culture by balancing the desire for rapid innovation with the need for stable, reliable services.
-->

虽然建立<a id="ref-id1307"></a><a id="ref-id1308"></a>SLO 棕田服务或设计成绿地服务是极好的第一步，但错误预算的概念使得 SLO 可以采取行动，并成为日常决策的变革性因素。错误预算 意在通过平衡对快速创新的渴望与对稳定可靠服务的需求，在以可靠性为重点的文化的核心中调解合作和分担责任。

<!-- English original
Using the error budget as a decision-making tool can help guide release velocity and prioritization. A healthy budget allows for confident deployments, while a depleted budget signals a need to slow down or halt new feature development to focus on reliability work. Establishing an agreed-upon error budget policy formalizes this approach.
-->

使用错误预算作为决策工具，可以帮助指导发布速度和优先排序。健康的预算可以让人有信心部署，而耗尽的预算则表明需要放慢或停止新的特征开发，以专注于可靠性工作。制定商定错误预算政策使这一办法正式化。

<!-- English original
Implementing error budgets necessitates a cultural shift in how teams allocate time and effort, and as a result it takes time and effort. Regular review of error budget consumption ensures alignment and drives proactive improvement efforts, even when the budget is healthy. This helps establish or reinforce reliability as a core value by embedding reliability work directly into team priorities and daily operations.

> **Warning**
>
> While error budgets can build momentum for a reliability-focused culture, they aren’t a panacea for all things reliability-related. For a more detailed discussion of SLOs and the mechanics and potential pitfalls of error budgets, see [Chapter 8](08-Service-Level-Objectives.md#ref-ch08).
-->

执行错误预算需要在团队分配时间和精力方面进行文化转变，因此需要时间和精力。错误预算 定期审查消费确保了一致性，推动积极主动的改进努力，即使预算是健康的。这有助于将可靠性工作直接纳入团队优先事项和日常业务，从而确立或加强可靠性，将其作为核心价值。

> **警告**
>
> 错误预算能为注重可靠性的文化创造动力，关于 SLO 和错误预算的力学和潜在陷阱的更详细讨论，见[第 8 章](08-service-level-objectives.md#ref-ch08)。

<!-- English original
<a id="sec-36"></a>
-->

<a id="sec-36"></a>

<!-- English original
### Revised Processes: Moving Beyond Cadence and Promises
-->

### 改进流程：超越固定节奏和口头承诺

<!-- English original
The introduction of SLOs and error budgets, through either brownfield evolution or greenfield design, naturally leads to—and in fact, necessitates—a revision of existing operational and development processes. The old ways of working often clash with SRE’s data-driven mindset and emphasis on reliability as a core value. By *changing the way people work* in the ways described here, you can effectively set up a flywheel for a positive shift in organizational culture.
-->

引入 SLO 和错误预算，通过褐色地演变或绿地设计，自然导致——事实上——对现有的业务和发展进程进行修订。旧的工作方式往往与 SRE 的数据驱动思维模式和强调可靠性为核心价值相冲突。*改变人们的工作方式*通过本文描述的方式，可以有效地搭起飞轮，促进组织文化的积极转变。

<!-- English original
<a id="sec-37"></a>
-->

<a id="sec-37"></a>

<!-- English original
#### From cadenced deployments to SLO-gated deployments
-->

#### 从定期部署转向由 SLO 把关的部署

<!-- English original
Many organizations operate on <a id="ref-id1309"></a><a id="ref-id1310"></a><a id="ref-id1311"></a>fixed-cadence deployments (e.g., “we deploy every two weeks on a Tuesday”). While predictable, this model often leads to changes being pushed out regardless of the current stability of the system or the risk appetite defined by an error budget. It also fails to take into account whether the code is ready for production. Business-mandated deployments, driven by feature promises or marketing commitments, can override stability concerns, leading to a “deploy at all costs” mentality. On the flip side, they may slow down development teams capable of a higher release frequency. This approach discourages many aspects of a reliability-focused culture, including collaboration and shared responsibility, empowerment, a data-driven mindset, and learning and continuous improvement.
-->

许多组织在<a id="ref-id1309"></a><a id="ref-id1310"></a><a id="ref-id1311"></a>固定空间部署上运作（例如，“我们每两周在星期二部署一次”）。尽管这一模式是可预测的，但往往导致变革被推掉，而不论系统目前是否稳定，或一个错误预算定义的风险食欲如何。也没有考虑该代码是否已经准备好生产。商业授权部署，由特色承诺或营销承诺推动，可以压倒稳定关切，导致“不惜一切代价部署”心态。在翻转的一侧，它们可能会减慢能够更高放送频率的开发团队。这种方法不利于注重可靠性的文化的许多方面，包括协作和分担责任、增强能力、数据驱动的心态、学习和不断改进。

<!-- English original
With SLOs and error budgets, deployment decisions become more nuanced and reinforce a reliability-focused culture. The central questions before proceeding with a deployment are:

- Is the error budget healthy? If yes, proceed with the deployment, assuming it has passed all other quality gates (data-driven mindset).
- Is the error budget low or exhausted? If so, the default response should be to delay the deployment and focus on restoring the budget (data-driven mindset, collaboration, and shared responsibility).
-->

随着 SLO 和错误预算，部署决定变得更加细微，强化了注重可靠性的文化。进行一项部署之前的中心问题是：

- 错误预算 健康吗？如果有，则继续部署，假设它已经通过了所有其他质量的大门（由数据驱动的思维）。
- 错误预算 低或累吗？如果是这样，默认反应应该是推迟部署，并侧重于恢复预算（由数据驱动的思维、协作和分担责任）。

<!-- English original
This doesn’t mean no features ever get deployed if reliability is shaky, but it forces an explicit, data-informed conversation about risk versus reward. Sometimes a critical bug fix *must* go out, and that’s an accepted use of the (remaining) budget, or we make a conscious decision to go slightly over the budget, understanding the consequences.
-->

这并不表示如果可靠性动摇，任何特性都无法部署，但这迫使人们就风险与回报进行明确、数据知情的对话。有时一个关键的 bug 修补*必须* 出去，这是对预算（剩余）的一种接受的使用，或者我们自觉地决定略微超出预算，了解后果。

<!-- English original
<a id="sec-38"></a>
-->

<a id="sec-38"></a>

<!-- English original
#### Feature promises versus reliability guarantees
-->

#### 功能承诺与可靠性保证

<!-- English original
Product roadmaps <a id="ref-id1312"></a><a id="ref-id1313"></a><a id="ref-id1314"></a>are often built on a series of feature promises with deadlines. Engineering teams are pressured to meet these deadlines, sometimes by cutting corners on testing, nonfunctional requirements, or observability.
-->

产品路线图<a id="ref-id1312"></a><a id="ref-id1313"></a><a id="ref-id1314"></a>往往建立在一系列附有最后期限的特征承诺之上。工程团队受到压力，要达到这些最后期限，有时会通过在测试，非功能要求上切角，或可观测性。

<!-- English original
SLOs are, in effect, reliability guarantees to the users and the business. The error budget provides the mechanism to uphold these guarantees. Product and engineering must work collaboratively so that:

- Product understands that pushing for too many features too quickly can burn the error budget and lead to a (necessary) slowdown to maintain agreed-upon reliability.
- Engineering commits to the SLOs and uses the error budget to communicate when the system needs a “breather” to focus on stability.
-->

SLO 实际上是对用户和企业的可靠性保障。错误预算提供了维护这些保证的机制。产品和工程必须协同工作，以便：

- 产品理解，推动过多的特性太快会燃烧错误预算，并导致（必要的）减速，以保持商定的可靠性。
- 工程学承诺于 SLO，并在系统需要"呼吸器"时使用错误预算来进行交流，以关注稳定性。

<!-- English original
This model also fosters a more dynamic relationship with reliability, as a healthy error budget can empower SREs to embrace experimentation and riskier launches. It helps shift the perception of ops teams from being solely gatekeepers to active enablers of innovation and velocity.
-->

这个模型还有利于与可靠性形成更动态的关系，因为健康的错误预算可以赋予 SRE 接受实验和风险更大的发布的能力。这有助于将行动组的观念从纯粹守门人转变为创新和速度的积极推动者。

<!-- English original
Once again, we see how SLOs and error budgets incentivize the behaviors that lead to a robust reliability-focused culture.
-->

我们再次看到 SLO 和错误预算如何激励导致强烈的可靠性重点文化的行为。

<!-- English original
<a id="sec-39"></a>
-->

<a id="sec-39"></a>

<!-- English original
#### Shifting team focus and effort
-->

#### 调整团队的关注重点和投入

<!-- English original
This new model<a id="ref-id1315"></a> requires a shift in how engineering teams allocate their capacity, which in turn reinforces the collaboration and shared responsibility tenet of a reliability-focused culture. Key considerations are:
-->

这种新模式<a id="ref-id1315"></a>要求工程团队如何分配能力发生转变，这反过来又加强了以可靠性为重点的文化的协作和分担责任的原则。主要考虑因素是：

<!-- English original
**Protected time for reliability**
-->

**可靠性的保护时间**

<!-- English original
When error budgets are low, teams need dedicated time to diagnose issues, implement fixes, improve monitoring, or pay down technical debt that’s contributing to instability. This time must be protected from the constant pressure of new feature development. Some organizations adopt guidelines to ensure a significant portion of engineering capacity is reserved (say, 50%). However, the key is that this reserved capacity is flexible. When error budgets are healthy, this time is invaluable for SRE teams to proactively run projects, enhance automation, and contribute to shipping new features with a reliability mindset. When error budgets are strained, this same protected time is prioritized for restoring stability. Even dedicating a smaller explicit percentage of capacity for such focused SRE work initially (e.g., 20%) can help establish this crucial balance.
-->

当错误预算 低时，团队需要专注时间来分析问题，执行修正，改善监控，或支付造成不稳定的技术债务。这次必须避免新特征开发带来的持续压力。一些组织通过准则，确保保留相当一部分工程能力（例如 50%）。然而，关键是这种保留能力是灵活的。错误预算健康时，这次对于 SRE 团队主动管理项目，增强自动化能力，为以可靠性思维运送新功能作出贡献，是十分宝贵的。错误预算 紧张时，这一相同的受保护时间被优先用于恢复稳定。即使将较小的明显比例的能力用于这种重点工作 SRE，最初（如 20%），也可有助于建立这种关键平衡。

<!-- English original
**A proactive versus reactive approach**
-->

**主动应对办法**

<!-- English original
The goal is to move from a purely reactive mode (fixing things only when they break catastrophically) to a more proactive stance, where potential issues are identified and addressed *before* they cause major SLO breaches. Error budget trends can highlight these leading indicators.
-->

目标是从纯粹的反应模式（只在事情发生灾难性的破裂时才加以固定）转向更加积极主动的立场，即找出并解决潜在的问题*之前的*，这些问题会造成重大的 SLO 违反。错误预算 趋势可以突出这些主要指标。

<!-- English original
By embarking on either the brownfield evolution or the greenfield design path, and by diligently implementing SLOs and respecting error budgets, organizations can make significant strides in improving service reliability.
-->

通过走上棕褐色的地貌进化或绿地设计道路，并通过勤奋地实施 SLO 和尊重错误预算，各组织可以在改进服务可靠性方面取得重大进展。

<!-- English original
These tactical approaches are not just about adopting specific SRE tools or techniques; they are, more importantly, about initiating a profound cultural shift toward data-driven operations, shared responsibility for reliability, and a continuous learning mindset. While the journey is incremental, the cumulative impact on service quality, operational efficiency, and, ultimately, customer satisfaction can be transformative.
-->

这些战术方法不仅仅是要采用具体的 SRE 工具或技术；更重要的是，它们要启动一场深刻的文化转变，转向数据驱动的操作，共同承担可靠性责任，以及一种持续的学习思维。虽然旅程是渐进的，但对服务质量、业务效率以及最终对客户满意度的累积影响可以产生变革性影响。

<!-- English original
<a id="sec-40"></a>
-->

<a id="sec-40"></a>

<!-- English original
## Common SRE Implementation Challenges
-->

## 推行 SRE 的常见挑战

<!-- English original
In this section, we’ll talk about some common SRE implementation challenges and how you might address them as you lay your cultural foundation.
-->

讨论一些常见的 SRE 执行挑战，以及你如何在奠定文化基础时，

<!-- English original
<a id="sec-41"></a>
-->

<a id="sec-41"></a>

<!-- English original
### Getting Executive Support
-->

### 争取高管支持

<!-- English original
Planting the <a id="ref-sre_execsupt"></a><a id="ref-stkhld_sre_exsup"></a>seeds and growing a reliability-focused culture may be viewed as “fluffy” (i.e., unimportant or a waste of time) rather than as an essential tool for reaping the tangible benefits of SRE that we discussed in [Chapter 2](02-The-Value-of-Reliability.md#ref-ch02). Leaders need to be convinced to walk the talk to pave the way for a successful SRE implementation. Simply renaming an existing team to “SRE” without incentivizing behaviors in line with SRE practices and principles can poison the organization against the entire concept of SRE in the future, so it’s extremely important to have buy-in from your leaders.
-->

<a id="ref-sre_execsupt"></a> <a id="ref-stkhld_sre_exsup"></a> 种籽和培育注重可靠性的文化可被视为“浮浮”（即不重要或浪费时间），而不是我们[第 2 章](02-the-value-of-reliability.md#ref-ch02)讨论的收获 SRE 的实际利益的必要工具。领导人要说服大家走好对话的道路，为成功实施 SRE 铺平道路。仅仅将一个现有的团队改名为“SRE ”而不按照 SRE 的做法和原则激励行为，就可以毒害该组织在未来反对 SRE 的整个概念，因此，获得你们领导人的接受至关重要。

<!-- English original
Based on the anecdotal experiences reported by a variety of customers using Google Cloud, without executives driving the culture from the top, it’s much more difficult to build up SRE practices. A culture mismatch between leadership and the teams trying to establish SRE practices can lead to tension and potentially a shift away from SRE. SREs must also be empowered to make decisions. Errors and breakages are inevitable, but if your leaders are still trying to find someone to blame when incidents happen, it could very well inhibit progress. Disempowerment, distrust, and blame are all reliability culture antipatterns, after all.
-->

依据各顾客使用 Google Cloud 的传闻经历，没有高管从顶层推动文化，建立 SRE 做法就困难得多了。领导与团队之间试图建立 SRE 做法的文化不匹配，可能导致紧张，并有可能从 SRE 转向。SRE 还必须授权作出决定。错误和断裂是不可避免的，但是，如果你们领导人仍然试图在事件发生时找到责任人，那很可能会阻碍进展。剥夺权力、不信任和指责毕竟都是可靠性文化的反帕特分子。

<!-- English original
So what can you do to convince your execs to invest in and support organizational cultural improvements? As noted in [“DORA’s Findings on Culture and Performance”](#ref-ch04_dora_s_findings_on_culture_and_performance), DORA provides a research-backed <a id="ref-id1316"></a>and industry-recognized toolkit to help you convince your stakeholders of the value of SRE. Specifically, DORA illustrates how a healthy culture:

- Improves performance outcomes
- Can predict SDO performance
- Results in more job satisfaction, less burnout, and higher productivity
-->

那么，你能够做些什么来说服你的执行官们投资并支持组织文化的改善？正如[" DORA 文化和业绩调查结果 "](#ref-ch04_dora_s_findings_on_culture_and_performance)所指出，DORA 提供了一个研究支持的<a id="ref-id1316"></a>和行业认可的工具包，以帮助你说服你的利益相关方，以相信 SRE 的价值。DORA 具体地说明了健康文化是如何形成的：

- 改进业绩成果
- 能够预测 SDO 性能
- 工作满意度提高、疲劳程度降低和生产率提高

<!-- English original
DORA research has also demonstrated that a healthy organizational culture can help teams be more successful at implementing technical capabilities associated with improved<a id="ref-id1317"></a><a id="ref-id1318"></a> business outcomes.
-->

DORA 研究还表明，健康的组织文化可以帮助团队更成功地实施与改进后的<a id="ref-id1317"></a><a id="ref-id1318"></a>业务成果相关的技术能力。

<!-- English original
<a id="sec-42"></a>
-->

<a id="sec-42"></a>

<!-- English original
### Managing Tooling
-->

### 管理工具

<!-- English original
As we saw earlier in<a id="ref-tolman"></a> this chapter, actions and behavior drive culture. Tooling can heavily influence the practice of Site Reliability Engineering and, more importantly, a reliability-focused culture. Tooling can impede SRE implementations in a variety of ways. Potential traps include:

- Using tools incorrectly (e.g., monitoring the wrong components)
- Using the wrong tools (so you’re not able to collect the right signals)
- Being unable to get funding (so you can’t get the right tools for the job)
- Getting blocked by resistance to change
-->

正如我们在<a id="ref-tolman"></a>本章早些时候所看到的，行动和行为驱动文化。工具化可以对实践产生很大影响站点可靠性工程，更重要的是，可以对可靠性重心的文化产生很大影响。工具化可以以多种方式阻碍 SRE 实施。潜在的陷阱包括：

- 使用工具不正确（例如，监控错误的组件）
- 使用错误的工具（ 所以你无法收集到正确的信号）
- 无法获得资金（因此无法获得合适的工作工具）
- 被阻力阻断

<!-- English original
Every organization is different, but SRE principles remain the same. It’s not necessarily about getting a set of specific tools in place; instead, it’s about using the best tools for your scenario.
-->

每个组织都不同，但 SRE 原则不变。并非是想获得一套具体工具，而是想用最好的工具来做你的情况。

<!-- English original
Changing tools is not a simple process, but there are benefits to using the right tools based on your operating model and goals. Let’s explore why you might consider switching tools as part of your plan for adopting SRE.
-->

改变工具不是一个简单的过程，但是根据你的操作模式和目标使用正确的工具是有益处的。也请探讨为何您会考虑将换用工具作为您采用计划的一部分 SRE。

<!-- English original
New tools can drastically improve efficiency and productivity, leading to significant time savings. This frees up valuable time for more important engineer-focused work driven by an empowered team.
-->

新的工具能够大大提高效率和生产力，从而节省大量时间。这腾出宝贵的时间，让一个有权力的团队能够开展更注重工程师的重要工作。

<!-- English original
A key aspect of cultivating an engineering-driven and reliability-focused culture is the ability to automatically detect and prevent issues as early as possible while minimizing human toil. Selecting the right tooling is critical to reinforcing the behaviors that support that culture. For instance, adopting static analysis tools in CI/CD pipelines can help identify common errors and security vulnerabilities, preventing developers from introducing defects into the system.
-->

培养以工程为动力，以可靠性为重点的文化的一个关键方面是，有能力尽早自动发现和防止问题，同时尽量减少人类琐务。选择正确的工具对于加强支持这种文化的行为至关重要。例如，在 CI/CD 管道中采用静态分析工具，可有助于识别常见的错误和安全弱点，防止开发人员将缺陷引入系统。

<!-- English original
Similarly, a data-driven mindset necessitates having readily available information about SLO compliance at any given point in time. This is another place where good tooling can reinforce a reliability-focused culture. Tools that provide data and structure can help teams make better, data-driven decisions about their SLOs and error budgets.
-->

同样，基于数据的思维方式要求在任何特定时间点具备随时可得到的 SLO 遵约信息。良好的工具可以加强注重可靠性的文化，这是另一个地方。提供数据和结构的工具可以帮助团队做出更好的，数据驱动的关于他们的决定 SLO 和错误预算。

<!-- English original
A reliability-focused culture prioritizes the user and thus values rapid recovery and customer satisfaction. Tools that assist with mitigation during an incident are essential, as they are designed to speed up recovery (leading to happier customers). Tools that enable easier system recovery keep reliability at the forefront of engineers’ minds.
-->

注重可靠性的文化将用户放在优先地位，因此重视迅速恢复和客户满意。有助于在事故期间缓解影响的工具至关重要，因为这些工具旨在加快恢复（导致更幸福的客户）。能够使系统更容易恢复的工具使可靠性处于工程师思想的最前沿。

<!-- English original
Once you find the right tools, standardizing their use across the organization can facilitate better communication and shared understanding between teams, which typically leads to enhanced collaboration and knowledge sharing. This reinforces learning and continuous improvement as part of the organization’s culture. Using consistent tooling across SRE and product development teams is important to avoid divergence and maximize the benefits of tool improvement. It also enables more repeatable processes, noticeably boosting efficiency and often leading to shared practices and policies that support rapid growth and scale.
-->

一旦找到正确的工具，整个组织标准化使用这些工具，可以促进各团队之间的更好的沟通和共同理解，这通常导致加强合作和知识共享。这加强了学习和不断改进，作为本组织文化的一部分。使用一致的工具横跨 SRE 和产品开发团队对于避免分歧和最大限度地提高工具改进的效益十分重要。它还能够使进程更重复，明显提高效率，并经常导致支持快速增长和规模化的共享做法和政策。

<!-- English original
Standardizing tools can also help reduce costs and toil. In cloud environments, scaling options make it easy to throttle resource consumption when demand is low and scale up when it’s required. Even organizations that do not fully standardize can still reduce costs by removing tools with overlapping capabilities. Once tools and processes are standardized, or at least aligned, common issues can be resolved more quickly or automated away, allowing for more frequent deployments and shifting the focus to more important engineering work.
-->

工具标准化也有助于降低成本和琐务。在云层环境中，规模化选项使得在需求低时可以轻松节流资源消耗，即使没有完全标准化的组织，仍然可以通过删除能力重叠的工具来降低成本。一旦工具和流程标准化，或至少是一致的，共同问题可以更快地或自动化地解决，从而可以更频繁地部署，并把重点转移到更重要的工程工作上。

<!-- English original
Although changing tools may feel like a huge undertaking, making the switch as part of the path to SRE adoption can contribute to building a more successful and functional team. Without the ability to track the right signals from your systems, perform fast rollouts and rollbacks, or implement appropriate security controls, it can be difficult to establish the foundations of a reliability-focused culture and meet your reliability goals. The transition may be tough, but the benefits typically outweigh the costs. With standardized tools in place, you can expect to reduce costs and increase velocity. Your teams will be more self-sufficient, feel more empowered, and perhaps be more self-regulating. This, in turn, should <a id="ref-id1319"></a>lead to more achievable reliability targets and happier users.
-->

虽然改变中的工具可能觉得是一个巨大的任务，但将切换作为 SRE 通过之路的一部分，有助于建立一个更成功和功能更强的团队。没有能力跟踪你系统发出的正确信号，进行快速推出和回滚，或实施适当的安全控制，就可能难以建立以可靠性为重点的文化基础，并达到你的可靠性目标。过渡可能很艰难，但好处通常大于代价。随着标准化工具的到位，可以期望降低成本，提高速度。你的团队将更加自给自足，感觉更加强大，也许更自我调节。这反过来应<a id="ref-id1319"></a>导致更可实现的可靠性目标和更幸福的用户。

<!-- English original
<a id="sec-43"></a>
-->

<a id="sec-43"></a>

<!-- English original
### Managing Expectations
-->

### 管理预期

<!-- English original
One last challenge to SRE implementation is managing expectations about what SRE can deliver for an organization and how much effort it will take.
-->

SRE 执行的最后一项挑战是管理对 SRE 可为一个组织提供哪些服务以及需要付出多少努力的期望。

<!-- English original
<a id="sec-44"></a>
-->

<a id="sec-44"></a>

<!-- English original
#### Expecting perfection

> 100% is the wrong reliability target for basically everything.
>
> Ben Treynor Sloss
-->

#### 追求完美

> 100%是错的可靠性目标对于基本上的一切。
>
> Ben Treynor Sloss

<!-- English original
SREs in a well-established <a id="ref-expctman"></a>practice and culture understand that perfection is impossible, or at least cost-prohibitive, to achieve over any appreciable period of time. For organizations just getting started with SRE, leadership may believe the team is striving for perfection and anything less is a failure. This leads to a situation where the team can’t avoid overpromising and underdelivering. Instead, it’s important to educate the organization up front about the fact that SRE is about enabling maximum feature velocity while meeting the reliability needs of users.
-->

SRE 在一种既定的<a id="ref-expctman"></a>实践和文化中，理解完美在任何明显时间内都不可能实现，或者至少是成本禁止的。刚开始的组织 SRE 领导者可能相信团队正在争取完美更糟糕的是失败导致团队无法避免过度承诺和少兑现。更何况，教育组织在前方必须明白，SRE 是要让用户在满足可靠性需求的同时，实现最大特性速度。

<!-- English original
<a id="sec-45"></a>
-->

<a id="sec-45"></a>

<!-- English original
#### Setting arbitrary reliability targets
-->

#### 随意设定可靠性目标

<!-- English original
To achieve the focus on the user that is so foundational to an SRE culture, customer feedback loops are absolutely necessary. Just because a product manager thinks the app should provide 99.99% uptime doesn’t mean your users expect that. User feedback also drives a focus on realistic SLOs. It would be very difficult and expensive to operate every system at four nines of reliability (less than 5 minutes of downtime in a 30-day period). Your users determine your reliability needs, no one else.
-->

为了实现对用户的聚焦，对于一个 SRE 文化如此基础化，客户反馈循环是绝对必要的。也并不表示用户会期待。用户反馈也推动关注现实 SLO。每一个系统在可靠性的 4 个 9 分（在 30 天的时间内不到 5 分钟停机时间）操作会非常困难和昂贵。你的用户决定你的可靠性需要，没有其他人。

<!-- English original
<a id="sec-46"></a>
-->

<a id="sec-46"></a>

<!-- English original
#### Thinking there is an “easy button”
-->

#### 以为有一键解决的办法

<!-- English original
Some organizations assume SRE is easy. The truth is, it’s a very complex undertaking. Often, operations improve somewhat after adopting SRE, but then an incident occurs. People scramble, and an outage may last longer than it should while the organization figures out how to operate in this new paradigm. However, teams learn by doing, and with each successive incident they make steady improvements that accelerate with time. How the organization reacts in these early days can make or break the SRE practice. As engineers practice key SRE behaviors (a form of on-the-job learning), their confidence grows, which in turn helps the reliability-focused culture to “stick” so that the organization can fully reap the benefits of operating in this new way.
-->

一些组织认为 SRE 是容易的。事实是，这是一个非常复杂的任务。通常，在采用 SRE 之后，操作会有所改进，但随后发生事件。人摇摆摆摆摆，一个服务中断可能比它应该持续的时间更长，而组织则想出如何在这个新的范式中运作。然而，团队通过实践来学习，在每次连续发生的事件中，他们都不断改进，并随着时间推移而加快。组织在这些早期的反应如何可以使或打破 SRE 惯例。随着工程师们练习关键 SRE 行为（一种在职学习的形式），他们的信心逐渐增强，这反过来又帮助以可靠性为重点的文化"坚持"，使组织能够从这种新方式的运作中充分收获利益。

<!-- English original
<a id="sec-47"></a>
-->

<a id="sec-47"></a>

<!-- English original
#### Believing it’s one and done
-->

#### 以为可以一劳永逸

<!-- English original
Once established, a high-performing SRE practice and culture must be nurtured. You need to flex the learning and continuous improvement muscles that are at the core of a reliability-focused culture. Make sure you are reviewing your SLOs at least once a year and using the feedback loops you have in place. SLOs may change over time, depending on how your system is being used. Good ideas can come from anywhere—from a brand-new employee to a veteran engineer with decades of experience—so establish forums to listen, collect ideas, and experiment. Although not a requirement, it’s a great idea to rotate engineers in and out of different areas to provide different perspectives and the ability to learn new skills. Know the limits of your tools so you are aware of any blind spots in your systems, and use this knowledge to effect change. If possible, attend public conferences to get a broader sense of where the industry is going. Nothing is set in stone—it can’t be if you want to be functional and successful. Site Reliability <a id="ref-id1320"></a>Engineering must be adaptable.
-->

建立后，必须培育高绩效 SRE 的实践和文化。需要灵活学习和不断提高肌肉，这些肌肉是注重可靠性的文化的核心。确保您每年至少审查一次您的 SLO，并使用您已有的反馈循环。SLO 视系统如何使用，可能会随时间而变化。良好的想法可以从任何地方产生，从全新的雇员到具有几十年经验的老兵工程师，因此建立论坛倾听、收集想法和实验。工程师在不同的领域轮流工作，提供不同的观点，以及学习新技能的能力，虽不是要求，了解工具的极限，从而意识到系统中的任何盲点，并利用这种知识来产生变化。如果可能的话，参加公开会议，以更广泛地了解该行业的走向。任何事物都无法置身于石头之中，站点可靠性<a id="ref-id1320"></a> 工程必须适应性。

<!-- English original
<a id="sec-48"></a>
-->

<a id="sec-48"></a>

<!-- English original
## Conclusion
-->

## 小结

<!-- English original
Organizational culture is foundational to a successful SRE practice. While SRE is an evolving discipline and its implementation naturally varies across organizations, the underlying principles of a reliability-focused culture remain constant. Whether your organization already has a dedicated SRE team, is starting to build one, or is just curious about SRE practices, we encourage you to focus on establishing and nurturing these cultural principles. Continuous improvement and empowerment to drive change are core to a reliability-focused culture, so set up feedback loops and mechanisms for teams to experiment to ensure that your culture continues to grow and evolve. If something isn’t serving your current practice, shift in a direction that serves you better. Remember, learning drives confidence, confidence drives behavior, and behavior repeated over time ensures that your culture will continue to thrive.
-->

组织文化是成功 SRE 实践的基础。SRE 虽然是一个不断发展的学科，其实施在各组织之间自然不同，但注重可靠性的文化的基本原则保持不变。无论你的组织已经有一个专注的 SRE 团队，开始建立一支队伍，还是只是好奇 SRE 做法，我们鼓励你们集中力量建立和培育这些文化原则。不断改进和增强推动变革的能力，是注重可靠性的文化的核心，因此，建立反馈循环和机制，让团队进行实验，确保你的文化继续成长和演变。换个角度来说，记住，学习驱动信心，信心驱动行为，和行为重复时间，确保你的文化继续繁荣。

<!-- English original
## Notes
-->

## 注释

<!-- English original
<a id="ref-id1243"></a>
<sup>[1](#ref-id1243-marker)</sup> John M. Gottman and Robert Levenson, “Marital Processes Predictive of Later Dissolution: Behavior, Physiology, and Health,” *Journal of Personality and Social Psychology* 63, no. 2 (1992): 221–33; Marcial Losada and Emily Heaphy, “The Role of Positivity and Connectivity in the Performance of Business Teams: A Nonlinear Dynamics Model,” *American Behavioral Scientist* 47, no. 6 (2004): 740–65; Christian V. Sabey, Cade Charlton, and Shawn R. Charlton, “The *Magic* Positive-to-Negative Interaction Ratio: Benefits, Applications, Cautions, and Recommendations,” *Journal of Emotional and Behavioral Disorders* 27, no. 3 (2018): 154–64.
-->

<a id="ref-id1243"></a>
<sup>[1](#ref-id1243-marker)</sup> John M. Gottman 和 Robert Levenson，“后来解体的海事过程预测：行为、生理学和健康”，*个人和社会心理学杂志* 63，第 2 期（1992 年）：221–33；Marcial Losada 和 Emily Heaphy，“商业团队业绩中的可能性和连通性的作用：非线性动态模型，” *美国行为科学家* 47，第 6 期（2004 年）：740–65；Christian V. Sabey，Cade Charlton，和 Shawn R. Charlton，" *魔术* 正对负相互作用比率：效益、应用、谨慎和建议 " *情感和行为障碍杂志* 27，第 3 期（2018 年）：154-64。

<!-- English original
<a id="ref-id1254"></a>
<sup>[2](#ref-id1254-marker)</sup> For more on organizational culture, see Nicole Forsgren, Jez Humble, and Gene Kim, *Accelerate: The Science of Lean Software and DevOps* (IT Revolution, 2018), 29–40
-->

<a id="ref-id1254"></a>
<sup>[2](#ref-id1254-marker)</sup> 关于组织文化的更多内容，参见 Nicole Forsgren，Jez Humble，和 Gene Kim，*加速：精益软件和 DevOps 的科学* （IT 革命，2018），29–40

<!-- English original
<a id="ref-id1256"></a>
<sup>[3](#ref-id1256-marker)</sup> Dustin Smith et al., [*Accelerate State of DevOps 2021*](https://oreil.ly/kJau4) (DORA, 2021), 19.
-->

<a id="ref-id1256"></a>
<sup>[3](#ref-id1256-marker)</sup> Dustin Smith et al.，[*2021 年加速状态 DevOps*](https://oreil.ly/kJau4) （DORA，2021），19。

<!-- English original
<a id="ref-id1257"></a>
<sup>[4](#ref-id1257-marker)</sup> Ibid., 20.
-->

<a id="ref-id1257"></a>
<sup>[4](#ref-id1257-marker)</sup> 同上，第 20 页。

<!-- English original
<a id="ref-id1258"></a>
<sup>[5](#ref-id1258-marker)</sup> Ibid.
-->

<a id="ref-id1258"></a>
<sup>[5](#ref-id1258-marker)</sup> 同上，第 20 页。

<!-- English original
<a id="ref-id1261"></a>
<sup>[6](#ref-id1261-marker)</sup> Ibid., 21.
-->

<a id="ref-id1261"></a>
<sup>[6](#ref-id1261-marker)</sup> 同上，第 21 页。

<!-- English original
<a id="ref-id1263"></a>
<sup>[7](#ref-id1263-marker)</sup> Ron Westrum, [“A Typology of Organisational Cultures”](https://oreil.ly/uvy14), *BMJ Quality and Safety* 13, no. 2 (2004): ii22–ii27.
-->

<a id="ref-id1263"></a>
<sup>[7](#ref-id1263-marker)</sup> Ron Westrum，[“组织文化的类别”](https://oreil.ly/uvy14)，*BMJ 质量和安全* 13，no. 2（2004）：ii22–ii27。

<!-- English original
<a id="ref-id1282"></a>
<sup>[8](#ref-id1282-marker)</sup> Jennifer Petoff et al., [*Training Site Reliability Engineers: What Your Organization Needs to Create a Learning Program*](https://sre.google/resources/practices-and-processes/training-site-reliability-engineers) (O’Reilly, 2020).
-->

<a id="ref-id1282"></a>
<sup>[8](#ref-id1282-marker)</sup> Jennifer Petoff et al.，[*站点可靠性工程师：你的组织需要什么来创建学习方案*](https://sre.google/resources/practices-and-processes/training-site-reliability-engineers) （O'Reilly，2020）。

<!-- English original
---

[← Previous](04-00-Part-II-Sociotechnical-Foundations.md) · [Contents](00-00-Contents.md) · [Next →](05-SRE-Hiring-Training-and-Career-Management.md)
-->
