{
  "title": "第 11 章　从事件中学习",
  "heading": "第 11 章　从事件中学习",
  "weight": 21,
  "translationKey": "sre-2e/11-learning-from-incidents",
  "original": false,
  "math": false,
  "previous": "10-incident-management-and-on-call",
  "following": "12-safety-engineering-for-sre-with-stpa-and-cast"
}

> **机器翻译**：本页为机器翻译初稿，部分内容已校订。 [参与人工审校](https://github.com/YAPDS/sre_guide/issues/21)

<!-- English original
# Chapter 11. Learning from Incidents
-->


<!-- English original
<a id="ref-ch11"></a>
-->

<a id="ref-ch11"></a>

<!-- English original
*By James Brookbank, Michelle Brush, Sue Lueder, and Tim Falzone<br> with Garrett Holthaus*
-->

*作者：James Brookbank、Michelle Brush、Sue Lueder、Tim Falzone<br>协作者：Garrett Holthaus*

<!-- English original
When the goal is reliable systems operating at scale, outages are more than disruptions to be resolved effectively; they are invaluable learning opportunities. For over a decade, the practices and culture of Site Reliability Engineering at Google have supported continual and iterative learning from our observed and narrowly avoided system failures. This fundamental aspect of SRE emphasizes blameless postmortems, psychological safety, collaboration, and executive support in order to understand what happened and improve the overall system, obtaining maximum benefit from each outage.
-->

当目标为可大规模运作的可靠系统时，服务中断 不仅仅是要有效解决的中断；它们是宝贵的学习机会。十多年来，站点可靠性工程在 Google 的做法和文化支持我们不断反复学习我们观察到的、狭隘地避免的系统故障。SRE 这一根本方面强调无责复盘，心理安全感，合作，以及行政支持，以了解发生的事情，改善整体体系，从每个服务中断获得最大利益。

<!-- English original
This chapter covers these enduring core tenets of incident analysis and delves into how our understanding and application of them have evolved over the past 10 years. You’ll discover how we’ve refined our practices, leveraged advanced tooling, and deepened our appreciation for the human element, allowing us to learn from incidents to build more resilient and robust services.
-->

本章涵盖这些持久的事件分析核心原则，并探讨我们如何在过去十年中理解和应用这些原则。也让我们从事件中吸取教训，以建立更坚韧、更强健的服务。

<!-- English original
<a id="sec-1"></a>
-->

<a id="sec-1"></a>

<!-- English original
## Principles and Practices
-->

## 原则与实践

<!-- English original
The original [SRE Book](https://sre.google/sre-book) and [Chapter 10 of *The Site Reliability Workbook*](https://sre.google/workbook/postmortem-culture) covered key principles and practices for <a id="ref-id1867"></a><a id="ref-id1868"></a><a id="ref-id1869"></a>learning from incidents through the deeply ingrained blameless postmortem culture at Google. Ten years on, the need to learn from failure remains central to building and operating resilient systems. This section walks through those foundational lessons on incident analysis and postmortems, including practices for operationalizing them. Building upon that base, we will then explore the evolution and advancements in our practices, tools, and understanding over the past decade, sharing how our approach to turning incidents into invaluable lessons has matured.
-->

[本书第一版](https://sre.google/sre-book)和[*《网站可靠性工作手册》* 第 10 章](https://sre.google/workbook/postmortem-culture)结合 Google 根深蒂固的无责复盘文化，介绍了<a id="ref-id1867"></a><a id="ref-id1868"></a><a id="ref-id1869"></a>从事件中学习的关键原则和实践。十年过去，从失败中学习仍是构建和运行韧性系统的核心。本节先回顾事件分析与复盘的基础知识，以及如何在日常工作中落实这些原则。随后，我们会探讨过去十年实践、工具和认识上的变化与进步，分享如何逐渐完善从事件中提炼宝贵经验的方法。

<!-- English original
<a id="sec-2"></a>
-->

<a id="sec-2"></a>

<!-- English original
### Foundations
-->

### 基础原则

<!-- English original
[Chapter 15](https://sre.google/sre-book/postmortem-culture) in the first edition of this book covered the principled foundations of a blameless postmortem culture. The following foundational concepts are still relevant today:
-->

[第 15 章](https://sre.google/sre-book/postmortem-culture) 本书第一版涵盖了无咎文化的原则基础事后复盘。以下基本概念今天仍然适用：

<!-- English original
**Prioritizing learning from failure**
-->

**优先学习失败**

<!-- English original
The main goal of<a id="ref-id1870"></a><a id="ref-id1871"></a><a id="ref-id1872"></a> postmortems is to maximize the value of an incident by capturing key lessons that feed forward to the organization. Any incident worthy of remediation provides an opportunity to learn, whether due to the impact, duration, monitoring failures, or cascading side effects. To this end, the most essential components of a postmortem are:

- *Key facts* about the incident, like the timeline, activities, and personnel involved
- *Impact analysis* covering which customers, users, or systems experienced degradation due to the incident
- *Contributing causes* (deviations, activities, or data) that led to the incident
- *Lessons learned* that synthesize the events with subject matter experts’ analysis
-->

<a id="ref-id1870"></a> <a id="ref-id1871"></a> <a id="ref-id1872"></a> 事后复盘 的主要目标是通过获取向组织提供的重要经验教训，最大限度地发挥事件的价值。任何值得补救的事件都提供了一个了解的机会，无论是由于影响、持续时间、监控失败还是连带副作用。为此，事后复盘 的最基本组成部分是：

- *主要事实* 关于事件，如时间表，活动和所涉人员
- *影响分析* 涵盖客户、用户或系统因事故而退化的情况
- *促成原因* （导致该事件的缓解、活动或数据）
- *经验教训* 将事件与主题专家的分析结合起来

<!-- English original
Together, these capture the return on the unplanned investment made in the incident and inform action plans to improve resilience.
-->

共同收获了事件意外投资的回报，并告知改善行动计划韧性。

<!-- English original
**Emphasizing blamelessness**
-->

**强调无责**

<!-- English original
A core principle of Google’s postmortem culture is blamelessness. It is essential that incident reviews focus on understanding systemic causes rather than assigning blame to individuals. This approach is foundational to psychological safety and effective learning. For a detailed exploration of blameless culture, see [Chapter 4](04-The-Cultural-Context-of-SRE.md#ref-ch04).
-->

Google 文化的核心原则事后复盘是责无旁贷。事件审查必须侧重于了解系统性原因，而不是将责任归咎于个人。这种方法是心理安全感和有效学习的基础。关于无责文化的详细探索，参见[第 4 章](04-the-cultural-context-of-sre.md#ref-ch04)。

<!-- English original
**Collaboration and teamwork**
-->

**协作与协作**

<!-- English original
Complex systems are the product of large, interdependent teams. When they fail in unexpected ways, teams must work together to identify the many contributing factors and jointly design corrective actions. This collaboration throughout the postmortem process is a driver of future resilience, as the teamwork itself makes the team more resilient in future incidents.
-->

复杂的系统是大型的，相互依存的团队的产物。当他们以出人意料的方式失败时，各团队必须共同努力，查明许多促成因素，共同设计纠正行动。在整个事后复盘过程中的这种协作是未来的驱动力韧性，因为团队合作本身使团队在未来事件中更具弹性。

<!-- English original
**Executive support, visibility, and incentives**
-->

**行政支助、知名度和奖励**

<!-- English original
Leaders set the tone and priorities for the organization. When leaders model blamelessness and support, and raise the visibility of postmortems and learning-from-incidents programs, individuals and teams prioritize these activities over business as usual, leading to increased system resilience. Creating structural incentives around writing postmortems and closing out the prioritized action items further highlights the impact and importance of this work.
-->

领导人为本组织确定了基调和优先事项。当领导者树立无责和支持的模型，提高事后复盘和从事件中学习的节目的知名度时，个人和团队将这些活动排在了一切正常的优先地位，从而导致系统增加韧性。围绕写作事后复盘和结束优先行动项目建立结构性激励机制，进一步突出了这项工作的影响和重要性。

<!-- English original
<a id="sec-3"></a>
-->

<a id="sec-3"></a>

<!-- English original
### Operationalizing the Principles
-->

### 将原则付诸实践

<!-- English original
*The Site Reliability Workbook* highlights specific activities and behaviors that operationalize a blameless postmortem <a id="ref-id1873"></a><a id="ref-id1874"></a><a id="ref-id1875"></a>and learning culture. These include:
-->

*网站可靠性工作手册* 突出具体活动和行为，将无责操作事后复盘 <a id="ref-id1873"></a> <a id="ref-id1874"></a> <a id="ref-id1875"></a> 和学习文化。其中包括：

<!-- English original
**Thorough incident study**
-->

**彻底事件研究**

<!-- English original
Due to the complexity of the systems in question, it is crucial to capture logs, events, and activities associated with an incident. A detailed timeline enables us to identify the earliest possible opportunities for detecting and preventing future incidents. In addition, incidents often have multiple contributing causes. Identifying these—including the social structures and behaviors that shaped both the events leading up to the incident and the incident response itself—is essential for developing effective corrective actions.
-->

由于有关系统的复杂性，必须记录与事件有关的日志、事件和活动。详细的时间表使我们能够尽早查明发现和防止今后发生的事件。此外，事件往往有多种原因。确定这些——包括导致事件和事件响应事件本身的社会结构和行为——对于制定有效的纠正行动至关重要。

<!-- English original
**Avoidance of judgment**
-->

**撤销判决**

<!-- English original
Humans are ultimately driving these postmortem practices, and it’s critical to address any behaviors and communication styles that erode psychological safety. Keeping questions open-ended and devoid of judgment leads to better analysis. For example, avoid asking questions like “Why did you think it was okay to deploy this code?” that might cause people to put up their defenses. Instead, ask “What about the situation made deploying the code seem like the best course of action?” This gives the person the opportunity to talk about the characteristics of the system or organization that influenced their decision.
-->

人类最终正在推动这些事后复盘实践，解决任何侵蚀心理安全感的行为和沟通风格至关重要。使问题不限名额和缺乏判断，有助于更好地进行分析。例如，避免提出“你为什么认为部署这个代码是好的？” 这样的问题，因为这可能会使人们提出他们的防卫。相反，问“部署守则的情况看来是最佳行动方式？” 这让当事人有机会谈论影响其决定的系统或组织的特点。

<!-- English original
**Incident mitigation and prevention**
-->

**事件缓解和预防**

<!-- English original
Quick or temporary fixes on top of unstable systems are sometimes necessary to buy time to build the right set of fixes and tools. However, left in place too long, they may breed even worse fragility, defects, and incidents. A robust action plan after an incident not only considers ways to prevent, detect, or mitigate future incidents of that variety, but it also looks at impact mitigation or deeper interventions that could build more resilience into the system.
-->

快速或临时的修复在不稳定的系统之上，有时是需要时间来购买时间来建造正确的一组修复和工具。然而，如果长期存在，它们可能会滋生更严重的脆弱、缺陷和事件。事件发生后的一项强有力的行动计划不仅考虑预防、检测或减轻今后此类事件的方法，而且还考虑减轻影响或更深入的干预，从而将更多的韧性纳入系统。

<!-- English original
**Action item closeout**
-->

**行动项目结束**

<!-- English original
Reliably executing the mitigation and prevention plans not only ensures a more stable and resilient system but also instills confidence in the overall postmortem process. Owners should be clearly identified and incentivized to prioritize closing out action items. Ensuring teams have adequate capacity to implement these changes is also critical. This will ensure fixes are robust and do not breed further fragility through hastily applied patches.
-->

可靠地执行减缓和预防计划不仅确保了更稳定和更具复原力的系统，而且提高了对整个进程的信心事后复盘。应明确业主身份，鼓励其优先安排关闭行动项目。确保各团队具备实施这些变革的充分能力也至关重要。这将确保修复措施有力，不会通过仓促施放补丁而造成进一步的脆弱性。

<!-- English original
**Socialization**
-->

**社会化**

<!-- English original
Making postmortems and subsequent action plans visible and easily accessible can increase their impact beyond the immediate teams involved. Google sends out curated weekly outage reports and a biannual company-wide newsletter called *Google’s Greatest Hits*. These reports include links to the postmortems and ensure the learning Google acquires through this work reaches well beyond the SRE team.
-->

使事后复盘及其后的行动计划能够明显可见和容易获取，可以使其影响超出所涉的直接团队。Google 发出被整理的每周服务中断份报告和半年一次的全公司通讯，称为*Google 最好的打击*。这些报告包括与事后复盘的链接，并确保通过这项工作获得的学习 Google 远远超出 SRE 团队。

<!-- English original
These measurable and observable activities are what bring the foundational principles into focus and ensure they persist within engineering teams as they evolve and grow.
-->

这些可衡量和可观察的活动使基本原则得到重视，并确保在工程队内随着其不断发展和发展而持续存在。

<!-- English original
<a id="ref-ch11_evolving_the_learning_from_incident_practices"></a>
-->

<a id="ref-ch11_evolving_the_learning_from_incident_practices"></a>

<!-- English original
<a id="sec-4"></a>
-->

<a id="sec-4"></a>

<!-- English original
### Evolving the Learning from Incident Practices
-->

### 改进从事件中学习的实践

<!-- English original
The principles and <a id="ref-incid_pstmrt_sts"></a><a id="ref-pstmrt_inc_sts"></a><a id="ref-lrn_incpst_sts"></a><a id="ref-sts_inc"></a>practices of blameless postmortem culture and learning from incidents created the underpinnings for the continuous learning that happens across Google SRE today. Thanks to this stable foundation, teams are continuously adapting and evolving to improve coverage and efficiency. In this section, we detail some of these advancements. Many of them stem from the increasing awareness that improving reliability involves not only software and hardware but also the humans who are part of the system. We use the term *sociotechnical system* to include the human component when studying incidents. In practice, this translates to an emphasis on the following:
-->

原则以及<a id="ref-incid_pstmrt_sts"></a> <a id="ref-pstmrt_inc_sts"></a> <a id="ref-lrn_incpst_sts"></a> <a id="ref-sts_inc"></a>无责复盘文化和从事件中学习的做法为目前 Google SRE 的不断学习奠定了基础。由于这一稳定的基础，各团队不断调整和演变，以提高覆盖面和效率。在本节中，我们详细介绍了其中一些进展。其中许多来源于人们日益认识到，提高可靠性不仅涉及软件和硬件，而且涉及系统的一部分人类。我们用*社会技术 系统*这个术语来研究事件时包括人的因素。在实践中，这说明强调以下几点：

<!-- English original
**Deeper sociotechnical system analysis and learning**
-->

**深层 社会技术 系统分析和学习**

<!-- English original
SRE at Google has evolved to incorporate the practical application of safety science and systems and control theory.<sup><a id="ref-id1876-marker"></a>[1](#ref-id1876)</sup> This systems thinking allows us to embrace the inherent complexity of our systems, from software servers and client applications to datacenter, networking, and capacity systems. It is supported by a range of complementary methods and practices, including:

- System-Theoretic Process Analysis (STPA)<sup><a id="ref-id1877-marker"></a>[2](#ref-id1877)</sup>
- Causal Analysis based on Systems Theory (CAST)<sup><a id="ref-id1878-marker"></a>[3](#ref-id1878)</sup>
- Capturing the incident “story” and unlocking the power of storytelling as a vehicle for learning
- Capturing and analyzing detailed communication logs
- Facilitating open discussions with incident responders to understand their mental models and decision-making processes
-->

SRE at Google 已经演化，以纳入安全科学及系统和控制理论的实际应用。 <sup><a id="ref-id1876-marker"></a>[1](#ref-id1876)</sup> 这种系统思维使我们能够拥抱我们系统固有的复杂性，从软件服务器和客户端应用到数据中心，联网，以及能力系统。其支持有一系列互补的方法和做法，包括：

- 系统理论过程分析 （STPA） <sup><a id="ref-id1877-marker"></a>[2](#ref-id1877)</sup>
- 基于系统理论的因果关系分析 （CAST） <sup><a id="ref-id1878-marker"></a>[3](#ref-id1878)</sup>
- 抓住事件“故事”并释放讲故事的力量，作为学习工具
- 掌握和分析详细的通信记录
- 促进与事件应对者进行公开讨论，以了解他们的精神模式和决策进程

<!-- English original
**Independent and holistic assessments**
-->

**独立和整体评估**

<!-- English original
Many teams <a id="ref-id1879"></a>appoint an independent postmortem lead (who did not participate in the incident) to conduct an impartial analysis. This individual is responsible for gathering information, facilitating the analysis, and ensuring the incident is reviewed in a holistic manner. This often involves conducting interviews with the people who participated in the decisions leading up to and during the outage. The objective of this comprehensive analysis is to identify the contributing factors for all aspects of the incident, including decisions made during hardware or software development, system operations, and incident detection and response. Rather than singling out decisions as mistakes, the lead takes a blameless approach of capturing what made them seem like the right ones at the time. To be successful, they must pay careful attention to avoiding both outcome bias (the tendency to judge a decision based on its outcomes rather than the soundness of the reasoning that went into it) and hindsight bias (the tendency to assume that things that were obvious only in retrospect could have been known earlier in time). The postmortem lead also looks at what went right and identifies ways to make sure the right things will happen consistently in the future.
-->

许多团队<a id="ref-id1879"></a>任命独立事后复盘领队（未参与事件）进行公正分析。此人负责收集信息，协助分析，并确保以整体方式审查事件。这往往涉及与参与导致和在服务中断期间的决定的人进行面谈。本次全面分析的目的是找出事件各个方面的促成因素，包括硬件或软件开发，系统操作，以及事件检测和反应过程中作出的决定。领导者不把决定当作错误来挑出来，而是采取无责的做法，抓住当时看来正确的决定。要取得成功，他们必须认真注意避免结果偏差（根据结果而不是所进入的推理的正确性判断决定的倾向）和事后偏差（假定只有回顾才能发现的事情才能在较早的时间中知道的趋势）。事后复盘 主角还审视了什么是正确，并确定了确保正确的事情在未来持续发生的方法。

<!-- English original
**Balance of blamelessness and accountability**
-->

**责任与问责制的平衡**

<!-- English original
During the <a id="ref-id1880"></a>postmortem process, Google works to make sure that the people closest to the decisions and circumstances leading up to the incident are part of the analysis and remediation. More importantly, the people involved in the decisions contributing to the incident are *enlisted* and *empowered* to identify opportunities for improvement and own delivering the solutions. This removes blame and accusations from the learning discussion and emphasizes the criticality of the human participants in making the systems more resilient. This approach, where people are asked to participate in the work to make the system better rather than being punished for their perceived mistakes, is sometimes referred to as [*restorative accountability*](https://oreil.ly/89N63). It’s essential to real learning and improvement and helps create a culture of accountability without sacrificing psychological safety.<sup><a id="ref-id1881-marker"></a>[4](#ref-id1881)</sup>
-->

在<a id="ref-id1880"></a>事后复盘过程中，Google 努力确保最接近导致该事件的决定和情况的人成为分析和补救的一部分。更重要的是，参与促成事件的决定的人是*参军*和*授权*，以确定改进的机会，并自行提供解决办法。这消除了学习讨论中的指责和指责，并强调了人类参与者在使系统更具复原力方面的批评性。这种方法，人们被要求参与工作，使系统更好而不是因为所感知的错误而受到惩罚，有时被称为[*恢复性问责制*](https://oreil.ly/89N63)。并创造问责文化，<sup><a id="ref-id1881-marker"></a>[4](#ref-id1881)</sup>

<!-- English original
**Customer centricity**
-->

**客户中心化**

<!-- English original
Over the last 10 years, Google Cloud has emerged as a key Google business, making customer success a central consideration in learning from incidents. Postmortems capture thorough customer impact analyses, document customer communications during the incident, analyze whether customers had any workarounds, and identify opportunities to improve the overall customer experience. Remediation <a id="ref-id1882"></a><a id="ref-id1883"></a>plans address how to better measure, prevent, and reduce customer impacts and/or improve customer communication and confidence. This has instilled higher confidence in Google Cloud’s reliability and better business outcomes for our customers. This approach is illustrated in [“Case Study: Paris Data Center Outage”](#ref-ch11_case_studies).
-->

在过去十年中，Google Cloud 已经成为一个关键 Google 业务，使得客户的成功成为从事件中学习的一个中心考虑因素。事后复盘 抓取对客户影响的全面分析，记录客户在事件中的通信，分析客户是否有工作变通，并找出改善总体客户经验的机会。<a id="ref-id1882"></a> <a id="ref-id1883"></a> 计划涉及如何更好地衡量、预防和减少客户影响和/或改善客户的沟通和信心。这使我们的客户对 Google Cloud 的可靠性和更好的商业结果有了更高的信心。这种方法在[“案例研究：巴黎数据中心 服务中断 ”](#ref-ch11_case_studies)中有所说明。

<!-- English original
**Layered reviews**
-->

**分层审查**

<!-- English original
Organizational <a id="ref-id1884"></a>learning goes deeper when incident postmortem reviews occur at multiple levels of the organization. Google teams prioritize the following best practices:

- *Peer reviews*: Independent reviewers assess postmortems to ensure lessons learned and action plans will reduce future impacts, such as how to detect issues sooner, or mitigate impacts, or communicate more smoothly.
- *Team reviews*: Teams review postmortems to address areas of complexity that could be reduced through broader refactoring or better design practices.
- *Organizational socialization*: Sharing postmortems and best practices across the organization increases knowledge of adjacent systems’ behaviors and improves reliability.
- *Executive reviews*: Senior leaders continuously and blamelessly review reliability trends, high-profile incidents, and successful launches to monitor the sociotechnical system and model the behaviors that reinforce safety culture.
-->

<a id="ref-id1884"></a> 当组织多层次发生事件事后复盘审查时，学习会更深入。Google 团队优先安排以下最佳做法：

- *同行审议*：独立审查员评估事后复盘，以确保经验教训和行动计划将减少未来的影响，例如如何更早地发现问题，或减轻影响，或更顺利地沟通。
- *团队审查*：团队审查事后复盘，以解决可以通过更广泛的重构或更好的设计做法来减少的复杂领域。
- *组织社会化*：全组织共享事后复盘和最佳做法，增加对相邻系统行为的了解，提高可靠性。
- *执行审查*：高层领导不断无责地审查可靠性趋势，高调事件，成功发布监控社会技术系统，模拟强化安全文化的行为。

<!-- English original
**Improved postmortem automation**
-->

**改进事后复盘自动化**

<!-- English original
Over the <a id="ref-id1885"></a>last 10 years, the systems SRE teams use to manage and study incidents have become more sophisticated, connected, and automated, while continuing to emphasize deeper, human-driven discussion and study of the patterns and antipatterns that emerge during incident response and mitigation. These advancements allow SREs to gather critical data on complex system behavior and combine it with insights into human behavior. In turn, this enables broader sociotechnical system analysis, leading to deeper insights and more durable mitigation plans. Google’s AI tools, such as Gemini Notebook, have also unlocked new capabilities and automation that enhance learning from incidents. For example, you can seed a Gemini Notebook instance with a large number of postmortem documents, and then ask the AI whether a proposed design change would have prevented some of<a id="ref-id1886"></a><a id="ref-id1887"></a><a id="ref-id1888"></a><a id="ref-id1889"></a> the incidents.
-->

<a id="ref-id1885"></a> 在过去 10 年中，SRE 团队用来管理和研究事故的系统变得更加精密，连接，自动化，同时继续强调更深入，由人驱动的讨论和研究在事件响应和缓解过程中出现的规律和反标。这些进步使得 SRE 能够收集复杂系统行为的关键数据，并将其与对人类行为的洞察结合起来。反过来，这又有利于更广泛的社会技术系统分析，从而导致更深入的见解和更持久的缓解计划。Google 的 AI 工具，如双子座笔记本，也解锁了新的能力和自动化，可以增强对事件的学习。例如，你可以用大量事后复盘文件来种子一个双子座 Notebook 实例，然后问 AI，一个拟议的设计改变是否会阻止部分<a id="ref-id1886"></a> <a id="ref-id1887"></a> <a id="ref-id1888"></a> <a id="ref-id1889"></a>事件。

<!-- English original
<a id="sec-5"></a>
-->

<a id="sec-5"></a>

<!-- English original
## Theoretical Research in the Field of Safety Science
-->

## 安全科学领域的理论研究

<!-- English original
Google has a historically <a id="ref-lrn_applrninc"></a><a id="ref-incid_applrn"></a>strong resilience engineering approach.<sup><a id="ref-id1890-marker"></a>[5](#ref-id1890)</sup> However, this is largely based on experiential learning and practical discovery. When situations arise that need a different approach, we often look to outside researchers to articulate the underlying theory of why things are done a certain way, and what might be done differently for a particular team or context. It’s important to note that these ideas are not universally applied across Google SRE. Rather, teams use the theories that best address each situation based on the specific circumstances and needs. This reflects the thinking that “All models are wrong, but some are useful.”<sup><a id="ref-id1891-marker"></a>[6](#ref-id1891)</sup>
-->

Google 有一个历史上<a id="ref-lrn_applrninc"></a> <a id="ref-incid_applrn"></a>强韧性的工程方法。 <sup><a id="ref-id1890-marker"></a>[5](#ref-id1890)</sup> 然而，这在很大程度上是基于经验学习和实际发现。当出现需要不同方法的情况时，我们常常要依靠外部研究人员来阐明为什么事情以某种方式发生，以及对于某个团队或背景可能采取不同做法的基本理论。需要指出的是，这些想法并没有在 Google SRE 的全局中普遍适用。相反，各团队根据具体情况和需要，采用最能处理每个情况的理论。这反映了“所有模式都是错误的，但有些模式是有用的”的想法。<sup><a id="ref-id1891-marker"></a>[6](#ref-id1891)</sup>

<!-- English original
For simple systems, learning from incidents involves breaking apart and understanding individual components and their failure states. But at a certain scale, our systems move beyond these simple linear chains to something more complex. New, emergent, often unpredictable system-wide behaviors arise because of the interactions between components, and these interactions can cause outages even when all component parts are working exactly as intended. The concept of a *complex adaptive system* (CAS) helps <a id="ref-id1893"></a>us reason about these interactions. A CAS is composed of many interconnected and interacting components and agents (including software, hardware, and human elements), adapting their behavior in response to each other and the environment. To deal with complex and emergent behaviors,<a id="ref-id1894"></a><a id="ref-id1895"></a><a id="ref-id1896"></a> we need to adopt a systems thinking perspective.<sup><a id="ref-id1897-marker"></a>[7](#ref-id1897)</sup>
-->

就简单的系统而言，从事件中学习需要分离和了解各个组成部分及其故障状态。但是在一定的尺度上，我们的系统超越了简单的线性链，变成了更复杂的。新的，新兴的，常常无法预测的全系统行为，因为组件之间的相互作用而产生，这些相互作用可以引起服务中断，即使所有组件都如预期一样工作。a*复杂的适应系统* （CAS）的概念帮助<a id="ref-id1893"></a>我们对这些相互作用的理性。A CAS 由许多互联互通的组件和智能体（包括软件，硬件，以及人文元素）组成，根据彼此和环境的对应来调整他们的行为。为了应对复杂和新出现的行为，<a id="ref-id1894"></a><a id="ref-id1895"></a><a id="ref-id1896"></a>我们需要采用系统思维视角。 <sup><a id="ref-id1897-marker"></a>[7](#ref-id1897)</sup>

<!-- English original
The following sections give a sampling of relevant scientific studies, models, and frameworks that SRE teams use at Google. As mentioned, teams decide which concepts to apply based on their specific contexts and needs.
-->

以下各节提供了 SRE 团队在 Google 使用的相关科学研究，模型和框架的样本。如上所述，各团队根据其具体情况和需要决定适用哪些概念。

<!-- English original
<a id="sec-6"></a>
-->

<a id="sec-6"></a>

<!-- English original
### The Swiss Cheese Model
-->

### 瑞士奶酪模型

<!-- English original
One of the oldest concepts<a id="ref-id1898"></a><a id="ref-id1899"></a> used in <a id="ref-id1900"></a>CAS incident analysis is the Swiss cheese model, formulated by<a id="ref-id1901"></a> James T. Reason, which explains how combinations of active and latent failures can interact to produce the emergent conditions that lead to an outage.<sup><a id="ref-id1902-marker"></a>[8](#ref-id1902)</sup> This is also popular with some of Google’s security teams as a<a id="ref-id1903"></a> defense-in-depth concept. Importantly, the individual “cheese slices” are a mixture of technical and human components. Using this model for incident detection also provides near-miss coverage, for example where only one slice is left, or the impact was low for an unrelated reason. In postmortems we don’t just look for what goes right or wrong, but also where we got lucky. Just like in fields such as aviation, near-miss analysis and proactive improvements help us prioritize actions to take before similar incidents occur.
-->

<a id="ref-id1900"></a> CAS 事件分析中使用的最古老的概念<a id="ref-id1898"></a> <a id="ref-id1899"></a>是瑞士奶酪模型，由<a id="ref-id1901"></a> James T 配制。理性，这解释了积极和潜在失败的组合如何相互作用，以产生导致服务中断的突发条件。<sup><a id="ref-id1902-marker"></a>[8](#ref-id1902)</sup> 这在 Google 部分安全团队中也作为<a id="ref-id1903"></a>个防御深入的概念而流行。重要的是，单个“芝士片”是技术和人成分的混合体。使用这个模型进行事件探测也提供了近乎误差的覆盖，例如，只有一块残片留下，或者由于无关的原因撞击率较低。内事后复盘我们不仅寻找对错，与航空等领域一样，近乎缺失的分析和积极主动的改进有助于我们确定在类似事件发生之前应采取的行动的优先次序。

<!-- English original
<a id="sec-7"></a>
-->

<a id="sec-7"></a>

<!-- English original
### Risk Management in a Dynamic Society
-->

### 动态社会中的风险管理

<!-- English original
In <a id="ref-id1904"></a>Jens Rasmussen’s risk management model, a continuous<a id="ref-id1905"></a><a id="ref-id1906"></a> flow of economic and reliability pressures combine to form a steady flow state instead of a stable one.<sup><a id="ref-id1907-marker"></a>[9](#ref-id1907)</sup>
-->

<a id="ref-id1904"></a> 在 Jens Rasmussen 的风险管理模型中，经济压力和可靠性压力的连续<a id="ref-id1905"></a><a id="ref-id1906"></a> 流动结合形成稳定的流动状态而不是稳定的流动状态。 <sup><a id="ref-id1907-marker"></a>[9](#ref-id1907)</sup>

<!-- English original
![Diagram illustrating Jens Rasmussen's risk management model, showing how pressures toward efficiency and least effort push performance toward the boundary of acceptable performance, creating 'Brownian movements.'](assets/sre2_1101.png)
-->

![说明 Jens Rasmussen 的风险管理模式说明效率压力和最小努力如何把业绩推向可接受的性能创造出“布朗式运动”](assets/sre2_1101.png)

<!-- English original
**Figure 11-1. In the presence of strong gradients, behavior will very likely migrate toward the boundary of acceptable performance**
-->

**图 11-1. 在出现强烈梯度的情况下，行为很可能向可接受的性能界限迁移**

<!-- English original
Under this model, incidents occur at the boundary of acceptable performance (plus or minus the error margin). By the time incidents occur, we are at the “firefighting” stage. “Fire prevention” is continuously needed to push against the boundary. To improve safety culture, SRE uses postmortems alongside proactive tools such as STPA (discussed in [Chapter 12](12-Safety-Engineering-for-SRE-with-STPA-and-CAST.md#ref-ch12)), which can anticipate system failures before they occur.<sup><a id="ref-id1908-marker"></a>[10](#ref-id1908)</sup>
-->

根据这一模式，事故发生在可接受的性能边界（加或减误差值）上。事件发生时，我们正处于“消防”阶段。不断需要“防火”，以推进边界。为改善安全文化，SRE 使用事后复盘与诸如以下积极工具一起 STPA（讨论于[第 12 章](12-safety-engineering-for-sre-with-stpa-and-cast.md#ref-ch12)），它可以预见系统故障发生前。<sup><a id="ref-id1908-marker"></a>[10](#ref-id1908)</sup>

<!-- English original
<a id="sec-8"></a>
-->

<a id="sec-8"></a>

<!-- English original
### A Tale of Two Safeties
-->

### 两种安全观

<!-- English original
Another key way of looking at<a id="ref-lrn_app_safiii"></a><a id="ref-inc_app_safiii"></a><a id="ref-sfti"></a><a id="ref-safii"></a> sociotechnical systems is to better differentiate between how systems operate in theory versus practice. <a id="ref-id1909"></a>Erik Hollnagel [proposes](https://oreil.ly/vcENY) that people can imagine many theoretical ways to prevent things from going wrong. In practice, however, they still go wrong, despite all of the planned defenses. It’s then that individuals have to provide the adaptability and flexibility to keep the system running. This contrast is often talked about externally as part of a *Safety II* (versus Safety I) approach. Safety I focuses on trying to prevent bad things from happening. Safety II involves looking at the normal functioning of our systems as a combination of technical components and ever-changing human interventions. It shifts the mindset from examining why things went wrong to ensuring that the right things are more likely to happen.<sup><a id="ref-id1910-marker"></a>[11](#ref-id1910)</sup>
-->

另一种审视<a id="ref-lrn_app_safiii"></a> <a id="ref-inc_app_safiii"></a> <a id="ref-sfti"></a> <a id="ref-safii"></a> 社会技术 系统的关键方式是更好地区分系统在理论中的运作方式与实践。<a id="ref-id1909"></a> Erik Hollnagel [提议](https://oreil.ly/vcENY)，人们可以想象许多理论方法来防止事情发生错误。然而，实际上，尽管所有计划防御，他们仍然走错了路。个人必须提供适应性和灵活性，这种对比经常作为*安全 II*（相对于安全一）方法的一部分对外谈论。安全我专注于防止坏事发生 II 安全性涉及将我们的系统的正常运行视为技术组件和不断变化的人类干预的结合。将思维方式从审查事情为什么会出错转向确保更可能发生正确的事情。<sup><a id="ref-id1910-marker"></a>[11](#ref-id1910)</sup>

<!-- English original
Local human expertise is essential to this process. As such, a good default at Google worth highlighting is that our teams both build and run the services they manage, accumulating practical local expertise in their systems. Our systems perform reliably because people are flexible and continuously adapt to change, not because they have been perfectly designed to prevent failures. We’ve talked about proactive approaches such as STPA, but other obvious areas, such as Disaster Resilience Testing (DiRT), contribute to Google getting better at ensuring systems work effectively rather than responding reactively to incidents. Another example of this proactive approach is our investment in building generic mitigations, which<a id="ref-id1911"></a><a id="ref-id1912"></a><a id="ref-id1913"></a><a id="ref-id1914"></a> address common failure modes.
-->

当地人才对这一进程至关重要。因此，一个值得强调的好的缺省 Google 就是我们的团队既建立又管理他们管理的服务，积累了他们系统中实用的当地专门知识。我们的系统运行可靠，因为人们灵活，不断适应变化，而不是因为它们的设计完美，能够防止失败。我们讨论过 STPA 等主动积极的方法，但其他明显领域，如灾难韧性测试（DIRT），有助于 Google 更好地确保系统有效运行，而不是对事件做出反应。这种主动方法的另一个例子是我们对建立通用缓解措施的投资，<a id="ref-id1911"></a><a id="ref-id1912"></a><a id="ref-id1913"></a><a id="ref-id1914"></a> 解决常见的失败模式。

<!-- English original
<a id="sec-9"></a>
-->

<a id="sec-9"></a>

<!-- English original
### How Complex Systems Fail
-->

### 复杂系统如何失效

<!-- English original
Richard Cook <a id="ref-id1915"></a><a id="ref-cas_fcons"></a><a id="ref-lrn_app_fics"></a><a id="ref-inc_app_fics"></a>has argued that a CAS fails differently than a simple system.<sup><a id="ref-id1916-marker"></a>[12](#ref-id1916)</sup> It’s worth highlighting a few key observations from his work that are especially relevant to SREs. Notably:
-->

Richard Cook<a id="ref-id1915"></a> <a id="ref-cas_fcons"></a> <a id="ref-lrn_app_fics"></a> <a id="ref-inc_app_fics"></a> 认为一个 CAS 失败与简单的系统不同。 <sup><a id="ref-id1916-marker"></a>[12](#ref-id1916)</sup> 值得强调他作品中与 SRE 特别相关的几个关键观察。特别是：

<!-- English original
**Complex systems run in degraded modes and have multiple resilience layers.**
-->

**复杂系统以退化模式运行，并有多个韧性层。**

<!-- English original
Because of Google’s size and scale, it’s safe to assume that at any given moment, some components of our systems are operating in degraded states. For example, [Colossus](https://oreil.ly/MRGB-) hosts exabytes of disks. At any moment, some have failed and are waiting for replacement, and others are on the verge of failure. As this illustrates, complex system failure modes are not binary but rather exist on a continuum. Since degradation is the norm, resilience mechanisms work in tandem to prevent overall system failure.
-->

以 Google 的大小和规模，可以认为我们系统的某些部分在退化状态下运行。例如[连环画](https://oreil.ly/MRGB-)主机磁盘的 exabytes。在任何时候，有些人失败了，正在等待替换，另一些人则处于失败的边缘。由此可见，复杂的系统故障模式不是二进制，而是存在于连续体上。由于退化是规范，韧性机制协同工作，防止系统整体故障。

<!-- English original
**Continuous change increases system complexity.**
-->

**持续的变化增加了系统的复杂性。**

<!-- English original
Large-scale systems are inherently hazardous because changes to individual components can combine to form unexpected emergent properties.<sup><a id="ref-id1917-marker"></a>[13](#ref-id1917)</sup> These systems undergo continuous changes while under continuous usage, making it impossible to isolate system components in either space or time. For example, at any point in time, Google’s systems are continuously reconciling the production environment with the current state of the monorepo.<sup><a id="ref-id1918-marker"></a>[14](#ref-id1918)</sup>
-->

大规模系统本身就存在危险，因为不同组件的变更相互作用，可能产生意料之外的涌现属性。<sup><a id="ref-id1917-marker"></a>[13](#ref-id1917)</sup> 系统在持续运行的同时不断变化，很难在空间或时间上将各组件隔开。例如，Google 的系统持续将生产环境与单体代码库的当前状态同步。<sup><a id="ref-id1918-marker"></a>[14](#ref-id1918)</sup>

<!-- English original
**Reliability and other quality attributes (e.g., performance, security) are a high priority.**
-->

**可靠性和其他质量属性（如性能，安全性）是高度优先事项。**

<!-- English original
Because of the high impact of system failures and the high expectations for system quality, our systems have multiple defenses against failure and many automated interventions. As a result, multiple system component failures are needed to cause a catastrophic failure. However, because there is no stable system state, these failures are always feasible. This makes investing in quality a high priority, but one where it’s inherently not possible to predict the return on investment. As such, investing in these efforts is <a id="ref-id1919"></a><a id="ref-id1920"></a><a id="ref-id1921"></a>more about managing risks than achieving specific outcomes.
-->

由于系统故障影响很大，对系统质量的期望很高，因此我们的系统有多重防御故障和许多自动化干预。因此，需要多个系统组件故障才能造成灾难性故障。然而，由于系统状态没有稳定，这些故障总是可行的。这使得对质量的投资成为了高度优先事项，但从本质上讲，无法预测投资回报。因此，对这些努力的投资是<a id="ref-id1919"></a><a id="ref-id1920"></a><a id="ref-id1921"></a> 更多的风险管理而不是实现具体成果。

<!-- English original
<a id="sec-10"></a>
-->

<a id="sec-10"></a>

<!-- English original
### Four Concepts for Resilience
-->

### 关于韧性的四个概念

<!-- English original
One of the underpinnings <a id="ref-cas_resil"></a><a id="ref-lrn_app_resil"></a><a id="ref-inc_app_resil"></a>of our approach to CAS systems management is the Safety II view of how to think differently about complex systems. One way of describing this is David Woods’s concept of “graceful extensibility” or “sustained adaptability.”<sup><a id="ref-id1922-marker"></a>[15](#ref-id1922)</sup> This perspective emphasizes that we should not just focus on making systems more redundant or robust.
-->

我们 CAS 系统管理方法的根基之一<a id="ref-cas_resil"></a><a id="ref-lrn_app_resil"></a><a id="ref-inc_app_resil"></a>是安全 II 如何对复杂系统作不同思考的观点。David Woods 的“可扩展性”或“可持续适应性”概念就是描述这一点的一种方式。<sup><a id="ref-id1922-marker"></a>[15](#ref-id1922)</sup> 这种观点强调，我们不应仅仅专注于使系统更多余或更强健。

<!-- English original
As we stated previously, many of our systems are constantly in a degraded state, so we explicitly design for the graceful degradation of these systems. Done well, this means systems can stretch to cover unexpected failure modes, which aligns with the graceful extensibility concept. However, this can also result in rapid decompensation or cascading system failures. Multiple individual component failures can be tolerated for a while without triggering an outage, then suddenly overwhelm the system. Network outages often follow this pattern: individual Points of Presence (PoPs) can go offline, and traffic will be rerouted to maintain service; however, once a critical number is reached, a single additional failure can cause the global network to suddenly go offline.
-->

正如我们先前所说，我们的许多系统处于不断退化的状态，因此我们明确设计这些系统的优雅降级。做得好，这意味着系统可以伸展到覆盖出乎意料的失败模式，这与优雅的扩展性概念是一致的。然而，这也可能导致快速的解赔或连锁系统故障。多个单个组件故障可以暂时容忍而不触发一个服务中断，然后突然压倒系统。Network 服务中断 经常遵循这种模式：单个存在点（PoPs）可以下线，流量会被重新调整以维持服务；然而，一旦达到临界数，一个额外的失败会使得全球网络突然下线。

<!-- English original
Since many of our platforms need to support a multitude of both known existing and unknown future use cases, they need to have a level of sustained adaptability. Our core compute platform, Borg, has continuously evolved over 20+ years, its sociotechnical structure adapting to new challenges well beyond its original design. We didn’t set out with this principle in mind, but the approach we took closely aligns with the concept of sustained adaptability: assumptions and contexts of use are both unknown and unknowable, people adapt to shortfalls as they occur, and the system is constantly adjusting<a id="ref-id1923"></a><a id="ref-id1924"></a><a id="ref-id1925"></a> to other connected systems across the wider ecosystem.
-->

由于我们的许多平台需要支持众多已知的现有和未知的未来使用案例，它们需要具有一定程度的持续适应能力。我们的核心计算平台博格在 20 年以上持续演变，其社会技术结构适应新的挑战，远远超出了其最初的设计。我们并没有考虑到这一原则，但我们所采取的方法与持续适应性的概念紧密地一致：使用假设和背景既未知又不可知，人们在出现缺陷时适应，系统不断调整<a id="ref-id1923"></a><a id="ref-id1924"></a><a id="ref-id1925"></a>，以适应整个生态系统的其他连接系统。

<!-- English original
<a id="sec-11"></a>
-->

<a id="sec-11"></a>

<!-- English original
### Engineering a Safer World
-->

### 用工程方法构建更安全的世界

<!-- English original
For complex sociotechnical systems, traditional accident causality models based on a linear chain of events can be inadequate. An alternative approach is to use systems theory, as in <a id="ref-id1926"></a>Nancy Leveson’s<a id="ref-id1927"></a><a id="ref-id1928"></a> Systems-Theoretic Accident Model and Processes (STAMP) causality model.<sup><a id="ref-id1929-marker"></a>[16](#ref-id1929)</sup> STAMP provides techniques for deeper system analysis, such as CAST,<sup><a id="ref-id1930-marker"></a>[17](#ref-id1930)</sup> for retrospective incident analysis and STPA<sup><a id="ref-id1931-marker"></a>[18](#ref-id1931)</sup> for proactive hazard analysis. We discuss STAMP, STPA, and CAST in more detail, with real-life examples, in [Chapter 12](12-Safety-Engineering-for-SRE-with-STPA-and-CAST.md#ref-ch12).
-->

对于复杂的社会技术系统，基于线性事件链的传统事故因果模型可能不够完善。另一种思路是运用系统理论，例如 <a id="ref-id1926"></a>Nancy Leveson 提出的<a id="ref-id1927"></a><a id="ref-id1928"></a>系统理论事故模型与过程（STAMP）因果模型。<sup><a id="ref-id1929-marker"></a>[16](#ref-id1929)</sup> STAMP 提供了深入分析系统的技术，例如用于回顾性事件分析的 CAST<sup><a id="ref-id1930-marker"></a>[17](#ref-id1930)</sup> 和用于开展前瞻性危害分析的 STPA<sup><a id="ref-id1931-marker"></a>[18](#ref-id1931)</sup>。我们将在[第 12 章](12-safety-engineering-for-sre-with-stpa-and-cast.md#ref-ch12)结合真实案例详细讨论 STAMP、STPA 和 CAST。

<!-- English original
<a id="ref-ch11_case_studies"></a>
-->

<a id="ref-ch11_case_studies"></a>

<!-- English original
<a id="sec-12"></a>
-->

<a id="sec-12"></a>

<!-- English original
## Case Study: Paris Data Center Outage
-->

## 案例研究：巴黎数据中心服务中断

<!-- English original
Earlier in this chapter, we <a id="ref-lrn_app_pdco"></a><a id="ref-inc_app_pdco"></a><a id="ref-pdco"></a><a id="ref-out_pdco"></a>outlined the best practices Google promotes across SRE. The case study described here provides a real-world example of these practices in action, to illustrate the impacts across our own sociotechnical systems.
-->

在本章的早些时候，我们<a id="ref-lrn_app_pdco"></a><a id="ref-inc_app_pdco"></a><a id="ref-pdco"></a><a id="ref-out_pdco"></a>概述了推广跨 SRE 的最佳做法 Google。这里介绍的案例研究提供了这些实际做法的一个现实世界实例，以说明我们自己的社会技术系统的影响。

<!-- English original
In April 2023, Google experienced a large, day-long outage impacting most of Google Cloud, stemming from a water leak in a cooling pipe in the Paris datacenter,<sup><a id="ref-id1932-marker"></a>[19](#ref-id1932)</sup> which supports the Google Cloud region europe-west9. This incident provided a significant opportunity for learning, not just about addressing and preventing water leaks, but also about how each Cloud product could improve its overall response to datacenter events. In this case study, we’ll look at how we approached learning about the incident from a customer communication and incident response perspective, with a focus on the impact and response for the Google Compute Engine product.
-->

2023 年 4 月 Google 经历一个大，日长的服务中断撞击大部分 Google Cloud，源于巴黎数据中心冷却管的水漏，<sup><a id="ref-id1932-marker"></a>[19](#ref-id1932)</sup>支持 Google Cloud 区欧-西 9。这一事件为学习提供了重要的机会，不仅涉及到解决和防止水泄漏，而且涉及到每个云产品如何改进其对数据中心事件的总体反应。研究如何从客户的沟通和事件响应角度了解此事，并关注 Google 计算引擎产品的影响和反应。

<!-- English original
The postmortem for the incident was started immediately following mitigation. To ensure that the incident analysis was blameless, fast, and thorough, we assigned the postmortem author lead role to a senior technical leader who had not been part of the response but who knew the relevant organizations and systems well. This choice also gave the responders a much-needed break. The lead was given access to all chat rooms, working documents, monitoring dashboards, and incident notes so they could do a comprehensive analysis. They also interviewed responders, customer support engineers, and technical leaders.
-->

事后复盘事件在缓解后立即开始。为了保证事件分析无咎，快速，彻底，我们指派事后复盘作者担任领导角色，由一位高级技术领导负责，他虽然没有参与应对，但非常了解相关组织和系统。这一选择也给了应答者一个急需的休息时间。领导人员可以进入所有聊天室、工作文件、监控仪表板和事件说明，以便进行全面分析。他们还约谈了应答者、客户支助工程师和技术领导人。

<!-- English original
To better understand the customer and responder experiences, the lead first compiled the timeline of events, capturing when we first detected the water leak, when we brought in various experts, when different mitigations were applied, and when we communicated with external customers. This timeline was used to facilitate discussions with responders and customer support engineers around what went well, what went wrong, and where we got lucky.
-->

为了更好地理解客户和回应者的经验，主角首先汇编了事件的时间安排，捕捉到我们第一次发现水漏，我们引进各种专家，应用不同的缓解措施，以及我们与外部客户沟通时。这个时间线被用来促进与回应者和客户支持工程师的讨论，讨论什么进展顺利，什么出错，以及我们在哪里获得幸运。

<!-- English original
<a id="sec-13"></a>
-->

<a id="sec-13"></a>

<!-- English original
### Timeline
-->

### 时间线

<!-- English original
Times are in US Pacific Time (PT).
-->

时报在 US 太平洋时间（PT）。

<!-- English original
<a id="sec-14"></a>
-->

<a id="sec-14"></a>

<!-- English original
#### Tuesday, 25 April 2023
-->

#### 2023 年 4 月 25 日，星期二

<!-- English original
16:46 — Water leak began above europe-west9-a zone.
-->

16:46 — 水漏开始于欧洲西部 9-a 区上空。

<!-- English original
17:25 — First automated alert fired, signaling that some machines in the affected area were going offline. Engineers acknowledged the alert within minutes and began investigating.
-->

17:25 — 第一自动 告警 发布，信号显示灾区部分机器下线。工程师们在几分钟内承认了告警，并开始调查。

<!-- English original
17:31 — Datacenter operations detected and alerted engineers about the water leak in the room, which would critically impact one cluster supporting our europe-west9-a zone. (A “cluster” represents a collection of servers along with their supporting equipment for networking, power, and cooling.)
-->

17:31 — 数据中心操作检测到并提醒工程师注意室内的漏水，这将严重影响一个支持欧洲-西-西-A 区的集群。（“集群”是指一系列服务器及其辅助设备，用于联网、电力和冷却。）

<!-- English original
18:30 — Google gradually brought down Google Compute Engine (GCE) virtual machine instances from this cluster to prevent the water from interrupting customer workloads in an uncontrolled manner.
-->

18:30 — Google 从这个集群中逐渐将 Google 计算引擎（GCE）虚拟机例降下来，以防止水以不受控制的方式中断客户工作量。

<!-- English original
18:37 — As a preventative measure, engineers preemptively powered down all networking, storage, and other equipment supporting the cluster.
-->

18:37 — 作为预防措施，工程师先发制人地将所有网络，存储，以及支持集群的其他设备都停用。

<!-- English original
19:00 — Google posted a vague external incident summary to the Cloud status dashboard: “We are investigating an issue affecting multiple Cloud services in the europe-west9-a zone.”
-->

19:00—Google 在云态仪表板上贴出了模糊的外部事件摘要：“我们正在调查一个影响欧洲西 9-a 区多个云态服务的问题。”

<!-- English original
19:14 — Smoke was detected in the building with the water leakage.
-->

19:14——大楼内发现烟雾与水漏。

<!-- English original
19:17 — Google responders paged in a Cloud product communications lead—someone whose role is product-specific customer communication during outages—to make sure future communication with customers would be more detailed and timely.
-->

19:17 — Google 呼唤在云产品通信领先中——在服务中断期间，其作用是针对特定产品的客户通信——以确保未来与客户的通信更加详细及时。

<!-- English original
19:42 — Google responders completed a remote power down of the impacted cluster.
-->

19:42 — Google 响应者完成了一个受撞击集群的远程电源下调。

<!-- English original
19:45 — The local fire department was called.
-->

19:45——当地消防队被叫来。

<!-- English original
20:00 — The fire department arrived on-site and took over incident command of the building fire.
-->

20:00——消防队赶到现场，接管了建筑火灾事故指挥权。

<!-- English original
20:08 — Google responders were informed of the battery room fire. Responders realized that it was likely that the fire department would shut down building power (including backup power) to safely extinguish the fire.
-->

20:08 — Google 回应者被告知电池室火灾。救援人员意识到，消防部门很可能会关闭建筑动力（包括备用动力），以安全灭火。

<!-- English original
20:16 — Google responders assessed that regional impact was likely if power to the building was lost. The incident commander decided to move some critical services out of the building. Responders begin preparing and executing the necessary steps.
-->

20:16 — Google 回应者评估认为，如果失去对建筑的动力，可能会产生区域影响。事件指挥官决定将一些关键服务搬出大楼。反应者开始准备和实施必要的步骤。

<!-- English original
22:45 — The building’s fire suppression system water supply ran out. The fire department ordered building power shut down. At this time, SREs learned they were out of time to move all critical services out of the building. They discussed alternative mitigations with additional experts.
-->

22:45 — 该建筑的灭火系统供水中断。消防队下令关闭建筑供电系统。此时 SRE 得知他们已经没有时间将所有关键服务搬出大楼。他们与更多专家讨论了其他缓解措施。

<!-- English original
23:04 — Emergency shutdown commenced for one of the three buildings in europe-west9 on order of the fire marshal. At this time, our regional Spanner lost quorum. (Spanner<sup><a id="ref-id1933-marker"></a>[20](#ref-id1933)</sup> is Google’s globally distributed database. Compute Engine uses Spanner to store data for each cloud region.) This meant services could no longer read or write data in the region.
-->

23:04 — 欧洲西部 9 的三座建筑之一的紧急关闭开始，由消防队长下令。此时，我们区域 Spanner 失去了法定人数。（Spanner <sup><a id="ref-id1933-marker"></a>[20](#ref-id1933)</sup>是 Google 的全球分布数据库。）计算引擎使用 Spanner 存储每个云区的数据。 ） 这意味着服务无法再读或写区域内的数据。

<!-- English original
Due to a software design flaw, this then triggered a global outage for some API methods that fan out and perform multiregional queries.
-->

由于软件设计缺陷，这随后引发了全球服务中断，用于一些 API 方法，这些方法会发出并进行多区域查询。

<!-- English original
23:37 — Responders attempted a known generic mitigation to address the issue with the API methods. The attempt did not succeed.
-->

23:37 — Respoanders 试图用已知的通用缓解方法来解决这个问题 API 方法。尝试没有成功。

<!-- English original
23:46 — Responders brainstormed a list of potential mitigations. They assessed that only three could be safely implemented and tested in a matter of hours. The incident commander asked three responders to split off and work on implementing each of these ideas in parallel.
-->

23:46 — 响应者集思广益潜在缓解措施列表。他们评估说，只有三个项目能够在几个小时内安全实施和测试。事件指挥官要求三个响应者分开，并努力同时执行其中的每一个想法。

<!-- English original
<a id="sec-15"></a>
-->

<a id="sec-15"></a>

<!-- English original
#### Wednesday, 26 April 2023
-->

#### 2023 年 4 月 26 日，星期三

<!-- English original
00:52 — The battery room fire suppression system was restored.
-->

00:52 — 电池室灭火系统恢复。

<!-- English original
03:10 — The first of the newly implemented mitigations was ready. Responders deployed it. Work on the other two ideas continued as backup options in case the first did not succeed.
-->

03:10——新实施的首个缓解措施已经就绪。反应器部署它。继续就另外两个想法开展工作，作为备用方案，以防第一个办法没有成功。

<!-- English original
03:23 — The second of the newly implemented mitigations was now ready. Responders prepared to deploy it in case the previous mitigation did not work.
-->

03:23 — 新实施的第二个缓解措施现已就绪。准备部署该装置的救援人员以防先前的缓解措施没有奏效。

<!-- English original
03:38 — The deployed mitigation was successful, resolving the global issue with unavailable API methods. This meant the outage’s impact was confined to a single region.
-->

03:38 — 部署的缓解措施成功，以无法使用的方法解决了全球问题 API。这意味着服务中断的影响仅限于一个地区。

<!-- English original
03:46 — Google posted a detailed description of the incident to its Cloud status dashboard.
-->

03:46 — Google 在其云态仪表板上贴出了关于事件的详细说明。

<!-- English original
04:11 — The battery room fire was reported to be extinguished.
-->

04:11 — 据报电池室火灾被扑灭。

<!-- English original
04:17 — Datacenter operations started incrementally powering back on the clusters in the building that were not impacted by the fire or water leak. This allowed service teams to start their service recovery efforts.
-->

04:17 — Datacenter 操作开始在建筑中未受火灾或水漏影响的集群上增量回电。这使服务团队能够开始恢复服务的努力。

<!-- English original
04:40 — First cluster was fully powered on.
-->

04:40 — 第一组全线开通。

<!-- English original
07:24 — Second cluster was fully powered on.
-->

07:24 — 第二组全线开通。

<!-- English original
At this point, Compute Engine waited for all of its dependencies to come online.
-->

此时，计算引擎等待着它的所有依赖性上线。

<!-- English original
12:47 — Regional Spanner quorum was restored and internal Spanner operations resumed. Services were able to read and write to regional data stores.
-->

12:47 — 恢复区域 Spanner 法定人数，恢复 Spanner 内部业务。服务能够向区域数据储存库读写。

<!-- English original
13:00 — The fire department confirmed the battery temperatures were stabilized, and the majority of the fire crew departed.
-->

下午 1:00 - 消防部门确认电池温度稳定，大多数消防人员离开。

<!-- English original
14:42 — The last Compute Engine dependency came back online. Compute Engine responders initiated its playbook to power on all of its services.
-->

14:42 — 最后的计算引擎依赖性重新上线。计算引擎响应器启动其游戏本，以对其所有服务产生动力。

<!-- English original
19:00 — Google Compute Engine control plane services were restored across all zones in the region. For the clusters in europe-west9-a that were not affected by the water leak, everything was back up and running. The cluster in europe-west9-a that was affected by the water leak had smoke damage, so it could not be powered on. The severity of the smoke damage led to the whole cluster being decommissioned. Before decommissioning the cluster, we cleaned it and fully recovered all zonal data.
-->

19:00 — Google 计算引擎控制飞机服务在全区所有地区恢复。对于欧洲西部 9-a 的集群，没有受到水泄漏的影响，一切都恢复了运行。受水漏影响的欧洲西 9-a 的集群有烟雾损坏，因此无法供电。烟雾破坏的严重程度导致整个集群退役。在解除集群之前，我们清理了它，并完全恢复了所有的区数据。

<!-- English original
<a id="sec-16"></a>
-->

<a id="sec-16"></a>

<!-- English original
### Interviews
-->

### 访谈

<!-- English original
To fully capture the experience, the postmortem lead reached out to various people involved in the incident to get their perspectives. This included customer representatives, as well as the engineers who had joined the incident response.
-->

为了充分把握经验，事后复盘 线索联系了参与事件的各种人士，以获得他们的观点。其中包括客户代表以及加入事件响应的工程师。

<!-- English original
From the customer’s perspective, the two most frustrating aspects of the outage were the lengthy recovery time after power restoration (nearly 12 hours, from 07:24 to 19:00) and the slow and unhelpful customer communication. While customers appreciated that Google was transparent about the situation, they felt that communication could have been faster, more proactive, and more accurate. The product communications lead also remarked that they felt balancing accuracy, precision, and speed was a challenge. At this stage in the outage, information was limited and the responders’ understanding was constantly evolving; it was hard to keep track of what we knew for certain and what were only hypotheses. As an example, during the outage, the product communications lead used the phrase “water intrusion.” This later became a distraction and a source of amusement for various news sources and social media users.
-->

从客户的角度来看，服务中断最令人沮丧的两个方面是恢复电力后漫长的恢复时间（近 12 小时，从 07:24 到 19:00）和缓慢和无益的客户沟通。虽然顾客们赞赏 Google 对情况是透明的，但他们觉得沟通本来可以更快，更主动，更准确。产品通信领先者还表示，他们认为平衡准确性、精确性和速度是一项挑战。而在目前阶段服务中断，信息有限，而反应者的理解也在不断演变；我们很难追踪我们所知道的某些东西，以及什么只是假设。例如，在服务中断年，产品传播领先者使用了“水入侵”一词。这后来成为了各种新闻来源和社交媒体用户的分心和娱乐来源。

<!-- English original
Responders felt they had limited mitigation options, and the ones they had were too slow. This necessitated developing solutions during the high-stakes incident, increasing stress. Responders noted that the size and complexity of the response stretched the limits of the current incident management structures. The overall incident commander was responsible for the whole of the outage, from the datacenter operations to the multitude of Google Cloud products that were impacted. They lacked the context to make per-product decisions and often didn’t know who the correct product decision makers were.
-->

反应者认为，他们有有限的缓解选择，而那些选择太慢。这就需要在高压事件期间制定解决办法，压力越来越大。响应者指出，响应的大小和复杂性超过了当前事件管理结构的极限。总体事件指挥官负责整个服务中断，从数据中心操作到受到影响的 Google Cloud 产品数量不等。他们缺乏做产品决策的背景，

<!-- English original
<a id="sec-17"></a>
-->

<a id="sec-17"></a>

<!-- English original
### Analysis
-->

### 分析

<!-- English original
The postmortem lead identified three key areas for improvement specific to Compute Engine:<sup><a id="ref-id1934-marker"></a>[21](#ref-id1934)</sup> the response structures, customer communication, and generic mitigations.
-->

事后复盘 领先者确定了与计算引擎具体相关的三个有待改进的关键领域：<sup><a id="ref-id1934-marker"></a>[21](#ref-id1934)</sup> 反应结构，客户通信，以及通用的缓解。

<!-- English original
When structuring the response, the biggest gap was that Google systems are so complex that even single products have multiple on-call rotations. During an outage, many of the rotations are gradually paged into the response as they are needed. For example, Compute Engine has on-call rotations for its control plane, data plane, and hardware, as they each require different expertise. In this outage, due to the complexity, all three responders were needed, but it was unclear who should make decisions for the product as a whole. A role was missing.
-->

在构建反应时，最大的缺口是 Google 系统如此复杂，甚至单产品都有多个轮值。a 服务中断期间，许多旋转会根据需要逐渐被呼入响应中。例如，计算引擎对其控制平面，数据平面，以及硬件都有轮值，因为每个都需要不同的专业知识。在服务中断中，由于复杂，需要所有三个响应者，但不清楚由谁为整个产品做出决定。缺少一个角色。

<!-- English original
For customer communication, the time it took to gather specifics, fact-check the information, and review the language delayed us getting information to our customers. Additionally, reviews did not catch obvious errors. For example, our public-facing status dashboard at one point said us-east1 was impacted when it was not. On top of that, when we tried to proactively reach out to customers to help them execute workarounds (like failing over to another region or restoring their workloads in a new zone), we realized we had no existing processes for large-scale customer outreach and had to invent them in the middle of the outage.
-->

对于客户沟通，收集具体信息，查实信息，审查语言需要的时间，延误了我们向客户获取信息的时间。此外，审查没有发现明显的错误。例如，我们的公众宣传状态仪表板一度说，我们东面 1 在不受影响时受到影响。更何况，当我们试图主动接触客户，帮助他们实施工作轮廓（如在另一个区域失败或在新区恢复工作量）时，我们意识到我们没有大规模客户外联的现有流程，不得不在中间发明服务中断。

<!-- English original
Finally, in terms of generic mitigations, several existing options turned out to be ill-suited for this particular outage. Additionally, the generic mitigations we did have were slower than we would have liked, taking several hours when we needed them to be effective in minutes. The responders were scrappy and came up with many ideas on the spot. However, developing and testing mitigations during such an outage is slow.
-->

最后，就一般缓解而言，一些现有备选办法对这个特定方案而言不合适服务中断。此外，我们所做的一般性缓解行动比我们所希望的要慢，需要几分钟时间才能生效。反应者们很烂，并当场提出了许多想法。然而，在这种情况下减缓和测试减缓是缓慢的服务中断。

<!-- English original
All that being said, learning from incidents is about more than identifying what went wrong during an outage; it’s also crucial to identify *what went right* so we can make sure those things continue to happen. For example, paging in the product communications lead to assist with communication really helped our customer communications move from being vague, slow, and mostly unhelpful to specific and more timely. Additionally, at several points during the outage, experienced incident responders stepped up and made hard decisions when needed.
-->

不仅在于找出在 1 年服务中断中出错的事物，也在于找出*发生什么了*，例如，在产品通信中呼救，有助于通信，确实有助于我们的客户通信从模糊、缓慢和大多无益转向具体和更及时。此外，在服务中断期间的几个时刻，有经验的事件应对者加紧行动，并在需要时作出艰难的决定。

<!-- English original
<a id="sec-18"></a>
-->

<a id="sec-18"></a>

<!-- English original
### Action Items
-->

### 行动项

<!-- English original
The postmortem lead worked with the different teams to craft actions to address the challenges. For example, in large-scale outages, it makes sense to designate product-level incident commanders to manage the overall response for each product, even if there is a central incident commander for the incident as a whole. Immediately following the outage, Compute Engine designated a product-level incident response on-call rotation of the most experienced SREs that would be brought in to manage larger outages.
-->

事后复盘 领头人与不同的团队合作，共同制定行动以应对挑战。例如，在大规模服务中断中，指定产品级事件指挥官来管理每个产品的总体响应是有意义的，即使整个事件有一个中心事件指挥官。紧接服务中断之后，计算引擎指定了最有经验的 SRE 的产品级事件响应轮值，用于管理更大的服务中断。

<!-- English original
Additionally, several actions were taken to improve our generic mitigations. We reduced the time it takes to bring down and then restore a cluster during a significant power event. One of the generic mitigations that was implemented during the outage (hiding the region) was implemented as a safe and repeatable tool. Finally, the teams analyzed the generic mitigations that didn’t work and improved them so that they would work for situations like the Paris event and more. We also recognized that for these mitigations to be effective, we needed to regularly test scenarios where they might be needed. As a result, we expanded our collection of disaster recovery exercises to include more scenarios that would involve these mitigations.
-->

此外，还采取了一些行动，改进我们的一般性缓解措施。我们缩短了降水的时间，然后在一次重大电力事件中恢复一个星团。在服务中断（隐藏该地区）期间实施的通用缓解措施之一，作为安全和可重复的工具得以实施。最终，团队分析了没有奏效的通用缓解措施，并改进了这些措施，以便它们能为巴黎事件等情况工作。我们还认识到，要使这些缓解措施切实有效，我们需要定期测试可能需要的情景。因此，我们扩大了灾后恢复演习的收集范围，将更多涉及这些减灾的情景纳入其中。

<!-- English original
Since bringing in a product communications lead was something we felt went right, we decided to make it something that we always do. We automated paging in the product communications lead for all significant outages to make sure we have someone handling public-facing communication as soon as possible. We also created a playbook and template communication to make sure we can move faster and be less vague. Finally, we formalized the customer outreach process to make sure we can execute it again if needed.
-->

由于带进一个产品通信线索是我们认为正确的事情，我们决定把它做成我们总是做的东西。我们自动在产品通信中呼救所有重要服务中断 确保有人尽快处理公共通信。我们还创建了游戏本和模板通信，以确保我们能更快地移动，并减少模糊。最后，我们正式确定了客户外联进程，以确保必要时能够再次实施。

<!-- English original
<a id="sec-19"></a>
-->

<a id="sec-19"></a>

<!-- English original
### Outcome
-->

### 结果

<!-- English original
At Google’s scale, cluster-level failures happen more regularly than we’d like. All the work we did to learn from the Paris outage has paid dividends, including:

- Shrinking the blast radius for these types of outages
- Reducing the time to bring down and restore a cluster
- Improving the speed and quality of communication
-->

以 Google 的尺度，集群级的失败比我们所希望的更经常发生。我们为学习巴黎服务中断所做的一切工作都带来了红利，包括：

- 冲刷这些类型的影响范围 服务中断
- 减少和恢复集群的时间
- 提高通信速度和质量

<!-- English original
In March 2025, a cluster in us-east5-c lost power. This time, we avoided global or even regional impact. Also, it took the teams a total of 6 hours and 10 minutes to respond, triage, investigate, and resolve the outage—a huge improvement over the Paris outage, which took over 11 hours. Responders reported feeling a lot less stress and a lot more agency. Google has a culture of continuous improvement, so as we acknowledge we want to do even better, we still celebrate the incremental wins.
-->

2025 年 3 月，我们东 5-c 的一组电力断电。这次，我们避免了全球乃至区域影响。另外，各队总共用了 6 小时 10 分钟的时间来回应，分门别类，调查，并解决了服务中断——比巴黎服务中断号有了巨大的改进，这需要 11 个小时。反应者报告说，压力小得多，代理机构多得多。Google 有着不断改进的文化，因此我们承认我们想做得更好，我们仍然庆祝增量赢家。

<!-- English original
Most importantly, learning from the Paris outage taught us that people being empowered to do the right thing at the right time (and it working) is key to reliability. Rather than solely focusing on failure prevention, we considered solutions that would reduce impact and create resilience by giving agency to <a id="ref-id1935"></a><a id="ref-id1936"></a><a id="ref-id1937"></a><a id="ref-id1938"></a>those involved.
-->

最重要的是，从巴黎学习服务中断告诉我们，人们被赋予在适当时间做正确事情的能力（并且它起作用）是可靠性的关键。我们考虑的不是仅仅注重预防失败，而是通过向<a id="ref-id1935"></a><a id="ref-id1936"></a><a id="ref-id1937"></a><a id="ref-id1938"></a> 参与者提供代理，减少影响和创造韧性的解决办法。

<!-- English original
<a id="sec-20"></a>
-->

<a id="sec-20"></a>

<!-- English original
## Conclusion
-->

## 小结

<!-- English original
Google continuously evolves its blameless postmortem practices, incorporating insights from internal experiences and leveraging industry findings. Over the years, we have expanded our approach to include more analysis of the communication and response. We also strongly encourage folks to examine the broader sociotechnical system and understand what about that system made decisions seem like the right ones at the time. Through this holistic approach, we have been able to identify surprising opportunities for improvement in our software development practices, communication processes, and response structures. To ensure that we’re continuously improving how we learn from incidents, we encourage teams to experiment with different approaches in areas like safety science, complexity theory, and resilience engineering. Because leadership is supportive and invested in this practice, teams are afforded the time to do the analysis and to implement the proposed remediations.
-->

Google 不断演变其无责做法事后复盘，吸收内部经验的洞察力，发挥行业发现的杠杆作用。多年来，我们扩大了我们的方法，增加了对沟通和反应的更多分析。我们还大力鼓励人们审查更广泛的社会技术系统，并了解该系统有何内容，当时所作的决定似乎是正确的。通过这一整体办法，我们得以找出改进软件开发做法、通信程序和反应结构的令人惊讶的机会。为了保证我们不断改进从事件中吸取教训的方式，我们鼓励团队在安全科学，复杂性理论和韧性工程等领域尝试不同的方法。由于领导力支持并投入到这一实践中，因此团队有时间进行分析并实施拟议的补救。

<!-- English original
Regardless of the specific approach adopted by teams, the focus on actually *learning* from incidents (rather than simply fixing what went wrong) is the most critical ingredient that contributes to a healthy SRE culture.
-->

无论团队采取何种具体做法，从事件（而不是简单地纠正错误）中注重实际*学习*，是有助于健康 SRE 文化的最关键因素。

<!-- English original
## Notes
-->

## 注释

<!-- English original
<a id="ref-id1876"></a>
<sup>[1](#ref-id1876-marker)</sup> Tim Falzone and Ben Treynor Sloss, [“The Evolution of SRE at Google: Using STAMP to Improve Resilience in Google Production Systems”](https://oreil.ly/OLrkl), in *;login:*, December 2024.
-->

<a id="ref-id1876"></a>
<sup>[1](#ref-id1876-marker)</sup> Tim Falzone 和 Ben Treynor Sloss，[“SRE 的演变，载于 Google：在 Google 生产系统中使用 STAMP 来改进韧性”](https://oreil.ly/OLrkl)，在*； 登录 ：*，2024 年 12 月。

<!-- English original
<a id="ref-id1877"></a>
<sup>[2](#ref-id1877-marker)</sup> Nancy G. Leveson and John P. Thomas, [*STPA Handbook*](https://oreil.ly/AcM1f), 2018.
-->

<a id="ref-id1877"></a>
<sup>[2](#ref-id1877-marker)</sup> 南希·G。莱维森和约翰·P。Thomas，[*STPA 手册*](https://oreil.ly/AcM1f)，2018 （英语）。

<!-- English original
<a id="ref-id1878"></a>
<sup>[3](#ref-id1878-marker)</sup> Nancy G. Leveson, [*CAST Handbook: How to Learn More from Incidents and Accidents*](https://oreil.ly/PSOfw), 2019.
-->

<a id="ref-id1878"></a>
<sup>[3](#ref-id1878-marker)</sup> 南希·G。Leveson，[*CAST 手册：如何从事故和事故中吸取更多教训*](https://oreil.ly/PSOfw)，2019 （英语）。

<!-- English original
<a id="ref-id1881"></a>
<sup>[4](#ref-id1881-marker)</sup> This concept of “restorative accountability” is very similar to ideas Sidney Dekker covered in his book *Just Culture: Balancing Safety and Accountability* (CRC Press, 2007).
-->

<a id="ref-id1881"></a>
<sup>[4](#ref-id1881-marker)</sup> 这种"恢复性问责制"的概念与他著作*Just Culture：平衡安全与问责*（CRC Press，2007）中涵盖的Sidney Dekker的想法非常相似。

<!-- English original
<a id="ref-id1890"></a>
<sup>[5](#ref-id1890-marker)</sup> Erik Hollnagel, David D. Woods, and Nancy Leveson (eds.), *Resilience Engineering: Concepts and Precepts* (CRC Press, 2007).
-->

<a id="ref-id1890"></a>
<sup>[5](#ref-id1890-marker)</sup> Erik Hollnagel，David D. （英语）。Woods，and Nancy Leveson （编），*韧性 工程：概念和观念* （CRC 出版社，2007）。

<!-- English original
<a id="ref-id1891"></a>
<sup>[6](#ref-id1891-marker)</sup> From George E. P. Box, [“Science and Statistics”](https://oreil.ly/4Om3h), *Journal of the American Statistical Association* 71, no. 356 (1976): 791–99.
-->

<a id="ref-id1891"></a>
<sup>[6](#ref-id1891-marker)</sup>来自乔治·E。P.Box，[“科学和统计”](https://oreil.ly/4Om3h)，*美国统计协会期刊* 71，no. 356 （1976）：791–99。

<!-- English original
<a id="ref-id1897"></a>
<sup>[7](#ref-id1897-marker)</sup> For more on systems thinking, see *Thinking in Systems: A Primer*, by Donella Meadows (Chelsea Green Publishing, 2008).
-->

<a id="ref-id1897"></a>
<sup>[7](#ref-id1897-marker)</sup> 关于系统思维的更多内容，见*系统思维：一个初级*，Donella Meadows 著（Chelsea Green Publishing，2008 年）。

<!-- English original
<a id="ref-id1902"></a>
<sup>[8](#ref-id1902-marker)</sup> J. Reason, [“The Contribution of Latent Human Failures to the Breakdown of Complex Systems”](https://oreil.ly/rAF01), *Philosophical Transactions of the Royal Society of London*, Series B, Biological Sciences, Vol. 327, No. 1241, Human Factors in Hazardous Situations (Apr. 12, 1990), pp. 475–484.
-->

<a id="ref-id1902"></a>
<sup>[8](#ref-id1902-marker)</sup> （中文（简体） ）。理由，[“后人失败对复杂系统崩溃的贡献”](https://oreil.ly/rAF01)，*伦敦皇家学会的哲学交易*，B 辑，生物科学，第 327 卷，第 1241 号，《危险情况中的人的因素》（1990 年 4 月 12 日），第 475 至 484 页。

<!-- English original
<a id="ref-id1907"></a>
<sup>[9](#ref-id1907-marker)</sup> Jens Rasmussen, [“Risk Management in a Dynamic Society: A Modelling Problem”](https://oreil.ly/c7osQ), *Safety Science*, 27, no. 2–3 (1997): 183–213.
-->

<a id="ref-id1907"></a>
<sup>[9](#ref-id1907-marker)</sup> Jens Rasmussen，[“动态社会中的风险管理：模拟问题”](https://oreil.ly/c7osQ)，*安全科学*，27，no. 2–3（1997）：183–213。

<!-- English original
<a id="ref-id1908"></a>
<sup>[10](#ref-id1908-marker)</sup> Nancy G. Leveson and John P. Thomas, [*STPA Handbook*](https://oreil.ly/AcM1f), 2018.
-->

<a id="ref-id1908"></a>
<sup>[10](#ref-id1908-marker)</sup> 南希·G。莱维森和约翰·P。Thomas，[*STPA 手册*](https://oreil.ly/AcM1f)，2018 （英语）。

<!-- English original
<a id="ref-id1910"></a>
<sup>[11](#ref-id1910-marker)</sup> Erik Hollnagel et al., [“From Safety-I to Safety-II: A White Paper”](https://oreil.ly/HznNU), 2015.
-->

<a id="ref-id1910"></a>
<sup>[11](#ref-id1910-marker)</sup> Erik Hollnagel et al.，[“从安全一到安全——II：白皮书”](https://oreil.ly/HznNU) ，2015。

<!-- English original
<a id="ref-id1916"></a>
<sup>[12](#ref-id1916-marker)</sup> Richard I. Cook, [“How Complex Systems Fail”](https://oreil.ly/YPCOI), University of Chicago, 1998.
-->

<a id="ref-id1916"></a>
<sup>[12](#ref-id1916-marker)</sup> 理查德一世 （英语）。Cook，[“复杂的系统如何失败”](https://oreil.ly/YPCOI)，芝加哥大学，1998 年。

<!-- English original
<a id="ref-id1917"></a>
<sup>[13](#ref-id1917-marker)</sup> See also [the fallacy of composition](https://oreil.ly/LcZnk).
-->

<a id="ref-id1917"></a>
<sup>[13](#ref-id1917-marker)</sup> 另见[构成的谬误](https://oreil.ly/LcZnk)。

<!-- English original
<a id="ref-id1918"></a>
<sup>[14](#ref-id1918-marker)</sup> See Rachel Potvin and Josh Levenberg, [“Why Google Stores Billions of Lines of Code in a Single Repository”](https://oreil.ly/Zc5hQ), *Communications of the ACM* 59, no. 7 (2016): 78–87.
-->

<a id="ref-id1918"></a>
<sup>[14](#ref-id1918-marker)</sup> 见 Rachel Potvin 和 Josh Levenberg，[“为什么 Google 将数十亿条准则储存在单一仓库中”](https://oreil.ly/Zc5hQ)，*来文 ACM* 59，No. 7 （2016）：78–87。

<!-- English original
<a id="ref-id1922"></a>
<sup>[15](#ref-id1922-marker)</sup> David D. Woods, [“Four Concepts for Resilience and the Implications for the Future of Resilience Engineering”](https://oreil.ly/n6ZHe), *Reliability Engineering and System Safety*, 2015.
-->

<a id="ref-id1922"></a>
<sup>[15](#ref-id1922-marker)</sup> 大卫·D。Woods，[“韧性的四个概念和对韧性工程未来的影响”](https://oreil.ly/n6ZHe)，*可靠性工程和系统安全*，2015。

<!-- English original
<a id="ref-id1929"></a>
<sup>[16](#ref-id1929-marker)</sup> Nancy Leveson, *Engineering a Safer World: Systems Thinking Applied to Safety*, The MIT Press, 2011.
-->

<a id="ref-id1929"></a>
<sup>[16](#ref-id1929-marker)</sup> Nancy Leveson，*建设一个更安全的世界：对安全应用的系统思考*，The MIT Press，2011。

<!-- English original
<a id="ref-id1930"></a>
<sup>[17](#ref-id1930-marker)</sup> Nancy G. Leveson, [*CAST Handbook: How to Learn More from Incidents and Accidents*](https://oreil.ly/PSOfw), 2019.
-->

<a id="ref-id1930"></a>
<sup>[17](#ref-id1930-marker)</sup> 南希·G。Leveson，[*CAST 手册：如何从事故和事故中吸取更多教训*](https://oreil.ly/PSOfw)，2019 （英语）。

<!-- English original
<a id="ref-id1931"></a>
<sup>[18](#ref-id1931-marker)</sup> Nancy G. Leveson and John P. Thomas, [*STPA Handbook*](https://oreil.ly/AcM1f), 2018.
-->

<a id="ref-id1931"></a>
<sup>[18](#ref-id1931-marker)</sup> 南希·G。莱维森和约翰·P。Thomas，[*STPA 手册*](https://oreil.ly/AcM1f)，2018 （英语）。

<!-- English original
<a id="ref-id1932"></a>
<sup>[19](#ref-id1932-marker)</sup> See the official external [incident report](https://oreil.ly/HQmun) for complete details.
-->

<a id="ref-id1932"></a>
<sup>[19](#ref-id1932-marker)</sup> 完整细节参见官方外部[事件报告](https://oreil.ly/HQmun)。

<!-- English original
<a id="ref-id1933"></a>
<sup>[20](#ref-id1933-marker)</sup> James C. Corbett et al., [“Spanner: Google’s Globally-Distributed Database”](https://oreil.ly/V6Xb1), in *ACM Transactions on Computer Systems (TOCS)*, 2013.
-->

<a id="ref-id1933"></a>
<sup>[20](#ref-id1933-marker)</sup> 詹姆斯·C。Corbett et al.，[" 拓扑器：Google 其全球分布数据库 "](https://oreil.ly/V6Xb1)，in *ACM 计算机系统交易（TOCS）*，2013。

<!-- English original
<a id="ref-id1934"></a>
<sup>[21](#ref-id1934-marker)</sup> The overall outage had many areas, including some specifically covering the datacenter factors.
-->

<a id="ref-id1934"></a>
<sup>[21](#ref-id1934-marker)</sup> 总体服务中断有许多领域，包括一些具体涵盖数据中心因素的领域。

<!-- English original
---

[← Previous](10-Incident-Management-and-On-Call.md) · [Contents](00-00-Contents.md) · [Next →](12-Safety-Engineering-for-SRE-with-STPA-and-CAST.md)
-->
