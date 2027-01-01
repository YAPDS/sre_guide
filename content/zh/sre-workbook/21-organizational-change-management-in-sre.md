{
  "title": "第 21 章 SRE 中的组织变革管理",
  "heading": "第 21 章 SRE 中的组织变革管理",
  "weight": 31,
  "translationKey": "sre-workbook/21-organizational-change-management-in-sre",
  "source": "https://learning.oreilly.com/library/view/the-site-reliability/9781492029496/ch21.html",
  "previous": "20-sre-team-lifecycles",
  "following": "22-conclusion"
}

> **机器翻译**：本页为机器翻译初稿，部分内容已校订。

<!-- English original
# Chapter 21. Organizational Change Management in SRE
-->

<!-- English original
<a id="ref-organizational_change_management_in_sre"></a>
-->

<a id="ref-organizational_change_management_in_sre"></a>

<!-- English original
<em>By Alex Bramley, Ben Lutch, Michelle Duffy, and Nir Tarcic<br> with Betsy Beyer</em>
-->

<em>作者：Alex Bramley, Ben Lutch, Michelle Duffy, and Nir Tarcic<br> 协作：Betsy Beyer</em>

<!-- English original
In the [introduction to the first SRE Book](http://bit.ly/2xCtP3S), Ben Treynor Sloss <a id="ref-ix_orgchg"></a>describes SRE teams as “characterized by both rapid innovation and a large acceptance of change,” and specifies organizational change management as a core responsibility of an SRE team. This chapter examines how theory can apply in practice across SRE teams. After reviewing some key change management theories, we explore two case studies that demonstrate how different styles of change management have played out in concrete ways at Google.<a id="ref-ix_chgmgorg"></a>
-->

在[第一本 SRE 著作的引言](http://bit.ly/2xCtP3S)中，Ben Treynor Sloss <a id="ref-ix_orgchg"></a>指出，SRE 团队的特点是“创新迅速，对变化的接受程度也很高”。他把组织变革管理列为 SRE 团队的一项核心职责。本章探讨如何把理论用于 SRE 团队的日常实践。我们会先回顾几种重要的变革管理理论，再通过两个案例，看看 Google 在实际工作中如何采用不同方式管理变革。<a id="ref-ix_chgmgorg"></a>

<!-- English original
Note that the term <em>change management</em> has two interpretations: organizational change management and change control. <a id="ref-idm140087951775056"></a>This chapter examines change management as a collective term for all approaches to preparing and supporting individuals, teams, and business units in making organizational change. We do not discuss this term within a project management context, where it may be used to refer to change control processes, such as change review or versioning.
-->

请注意，术语 <em>变更管理</em> 有两种解释：组织变革管理和变更控制。<a id="ref-idm140087951775056"></a>本章将变革管理作为准备和支持个人、团队和业务部门进行组织变革的所有方法的集体术语。我们不在项目管理环境中讨论这个术语，它可以用来指代变更控制流程，例如变更审查或版本控制。

<!-- English original
<a id="ref-sre_embraces_change"></a>
-->

<a id="ref-sre_embraces_change"></a>

<!-- English original
<a id="sec-1"></a>
-->

<a id="sec-1"></a>

<!-- English original
## SRE <em>Embraces</em> Change
-->

## SRE <em>拥抱</em>变化

<!-- English original
More than 2,000 years ago, the Greek philosopher Heraclitus claimed change is the only constant.<a id="ref-idm140087951781328"></a> This axiom<a id="ref-idm140087951782944"></a> still holds true today—especially in regards to technology, and particularly in rapidly evolving internet and cloud sectors.
-->

2000 多年前，希腊哲学家赫拉克利特声称变化是唯一不变的。<a id="ref-idm140087951781328"></a> 这个公理<a id="ref-idm140087951782944"></a>在今天仍然适用——尤其是在技术方面，特别是在快速发展的互联网和云领域。

<!-- English original
Product teams exist to build products, ship features, and delight customers. At Google, most change is fast-paced, following a “launch and iterate” approach. Executing on such change typically requires coordination across systems, products, and globally distributed teams. Site Reliability Engineers are frequently in the middle of this complicated and rapidly shifting landscape, responsible for balancing the risks inherent in change with product reliability and availability. Error budgets (see [Chapter 2](02-implementing-slos.md#ref-implementing_slos)) are a primary mechanism for achieving this balance.
-->

产品团队的存在是为了构建产品、运送功能和取悦客户。在 Google，大多数变化是快节奏的，遵循“启动和迭代”的方法。执行此类更改通常需要跨系统、产品和全球分布的团队进行协调。SRE 工程师经常处于这种复杂且快速变化的环境中，负责平衡变化中固有的风险与产品的可靠性和可用性。错误预算（参见 [第 2](02-implementing-slos.md#ref-implementing_slos) 章）是实现这一平衡的主要机制。

<!-- English original
<a id="ref-introduction_to_change_management"></a>
-->

<a id="ref-introduction_to_change_management"></a>

<!-- English original
<a id="sec-2"></a>
-->

<a id="sec-2"></a>

<!-- English original
## Introduction to Change Management
-->

## 变革管理简介

<!-- English original
Change management as an area of study and practice has grown since foundational work in the field by Kurt Lewin in the 1940s.<a id="ref-ix_orgchgintro"></a> Theories primarily focus on developing frameworks for managing organizational change. In-depth analysis of particular theories is beyond the scope of this book, but to contextualize them within the realm of SRE, we briefly describe some common theories and how each might be applicable in an SRE-type organization. While the formal processes implicit in these theoretical frameworks have not been applied by SRE at Google, considering SRE activities through the lens of these frameworks has helped us refine our approach to managing change. Following this discussion, we will introduce some case studies that demonstrate how elements of some of these theories apply to change management activities led by Google SRE.
-->

自 1940 年代 Kurt Lewin 在该领域的基础工作以来，作为学习和实践领域的变革管理已经发展壮大。<a id="ref-ix_orgchgintro"></a> 理论主要集中在开发管理组织变革的框架上。对特定理论的深入分析超出了本书的范围，但为了将它们置于 SRE 领域，我们简要描述了一些常见的理论以及每种理论如何适用于 SRE 类型的组织。虽然这些理论框架中隐含的正式流程尚未被 Google 应用到 SRE，但考虑到通过这些框架的镜头进行的 SRE 活动有助于我们完善管理变革的方法。在此讨论之后，我们将介绍一些案例研究，展示其中一些理论的元素如何应用于由 Google SRE 主导的变更管理活动。

<!-- English original
<a id="ref-lewinapostrophes_three_stage_model"></a>
-->

<a id="ref-lewinapostrophes_three_stage_model"></a>

<!-- English original
<a id="sec-3"></a>
-->

<a id="sec-3"></a>

<!-- English original
### Lewin’s Three-Stage Model
-->

### 勒温的三阶段模型

<!-- English original
[Kurt Lewin’s “unfreeze–change–freeze” model](http://bit.ly/2Jj4aSr) for managing change is the oldest of the relevant theories in this field.<a id="ref-idm140087951762736"></a><a id="ref-idm140087951764096"></a><a id="ref-idm140087951758784"></a> This simple three-stage model is a tool for managing process review and the resulting changes in group dynamics. Stage 1 entails persuading a group that change is necessary. Once they are amenable to the idea of change, Stage 2 executes that change. Finally, when the change is broadly complete, Stage 3 institutionalizes the new patterns of behavior and thought. The model’s core principle posits the group as the primary dynamic instrument, arguing that individual and group interactions should be examined as a system when the group is planning, executing, and completing any period of change. Accordingly, Lewin’s work is most useful for planning organizational change at the macro level.
-->

[Kurt Lewin 的“解冻-变化-冻结”模型](http://bit.ly/2Jj4aSr) 用于管理变革是该领域中最古老的相关理论。<a id="ref-idm140087951762736"></a><a id="ref-idm140087951764096"></a><a id="ref-idm140087951758784"></a> 这个简单的三阶段模型是管理流程审查和由此产生的群体动态变化的工具。第 1 阶段需要说服一个群体，改变是必要的。一旦他们接受了改变的想法，第 2 阶段就会执行这种变化。最后，当变化大致完成时，第 3 阶段将新的行为和思维模式制度化。该模型的核心原则将群体作为主要的动态工具，认为当群体计划、执行和完成任何变革时期时，应将个人和群体互动作为一个系统进行检查。因此，Lewin 的工作对宏观层面的组织变革最有用。

<!-- English original
<a id="ref-mckinseyapostrophes_7_s_model"></a>
-->

<a id="ref-mckinseyapostrophes_7_s_model"></a>

<!-- English original
<a id="sec-4"></a>
-->

<a id="sec-4"></a>

<!-- English original
### McKinsey’s 7-S Model
-->

### 麦肯锡 7S 模型

<!-- English original
[McKinsey’s seven S’s](https://mck.co/2JqEweE) stand for structure, strategy, systems, skills, style, staff, and shared values.<a id="ref-idm140087951749264"></a><a id="ref-idm140087951750288"></a><a id="ref-idm140087951747280"></a> Similar to Lewin’s work, this framework is also a toolset for planned organizational change. While Lewin’s framework is generic, 7-S has an explicit goal of improving organizational effectiveness. Application of both theories begins with an analysis of current purpose and processes. However, 7-S also explicitly covers both business elements (structure, strategy, systems) and people-management elements (shared values, skills, style, staff). This model could be useful for a team considering change from a traditional systems administration focus to the more holistic Site Reliability Engineering approach.
-->

[麦肯锡的七个 S](https://mck.co/2JqEweE) 代表结构、战略、系统、技能、风格、员工和共同价值观。<a id="ref-idm140087951749264"></a><a id="ref-idm140087951750288"></a><a id="ref-idm140087951747280"></a> 与 Lewin 的工作类似，该框架也是计划组织变革的工具集。虽然 Lewin 的框架是通用的，但 7-S 的目标是提高组织效率。这两种理论的应用都始于对当前目的和过程的分析。然而，7-S 还明确涵盖了业务要素（结构、战略、系统）和人员管理要素（共享价值观、技能、风格、员工）。该模型对于考虑从传统系统管理重点转变为更全面的 SRE 方法的团队可能很有用。

<!-- English original
<a id="ref-kotterapostrophes_eight_step_process_for"></a>
-->

<a id="ref-kotterapostrophes_eight_step_process_for"></a>

<!-- English original
<a id="sec-5"></a>
-->

<a id="sec-5"></a>

<!-- English original
### Kotter’s Eight-Step Process for Leading Change
-->

### 科特领导变革的八步法

<!-- English original
<em>Time</em> magazine named John P. Kotter’s 1996 book <em>Leading Change</em> (Harvard Business School Press) one of the [Top 25 Most Influential Business Management Books of all time](https://ti.me/2kIspvq). [Figure 21-1](#ref-kotterapostrophes_model_of_change_managem) depicts <a id="ref-idm140087951739856"></a>the eight <a id="ref-idm140087951756512"></a>steps in Kotter’s change<a id="ref-idm140087951754576"></a> management process.
-->

<em>《时代》</em>杂志将 John P. Kotter 于 1996 年出版的《<em>领导变革</em>》（哈佛商学院出版社）评为[史上最具影响力的 25 部商业管理著作之一](https://ti.me/2kIspvq)。[图 21-1](#ref-kotterapostrophes_model_of_change_managem) 展示了<a id="ref-idm140087951739856"></a>科特变革管理流程的八个<a id="ref-idm140087951756512"></a>步骤<a id="ref-idm140087951754576"></a>。

<!-- English original
<a id="ref-kotterapostrophes_model_of_change_managem"></a>
-->

<a id="ref-kotterapostrophes_model_of_change_managem"></a>

<!-- English original
![Kotter’s model of change management](assets/tsrw_2101.png)
-->

![科特的变革管理模式](assets/tsrw_2101.png)

<!-- English original
<em>Figure 21-1. Kotter’s model of change management (source: [<em>https://www.kotterinc.com/8-steps-process-for-leading-change/</em>](https://www.kotterinc.com/8-steps-process-for-leading-change/))</em>
-->

<em>图 21-1　科特的变更管理模式（来源：[<em>https://www.kotterinc.com/8-steps-process-for-leading-change/</em>](https://www.kotterinc.com/8-steps-process-for-leading-change/)）</em>

<!-- English original
Kotter’s process is particularly relevant to SRE teams and organizations, with one small exception: in many cases (e.g., the upcoming Waze case study), there’s no need to <em>create</em> a sense of urgency. SRE teams supporting products and systems with accelerating growth are frequently faced with urgent scaling, reliability, and operational challenges. The component systems are often owned by multiple development teams, which may span several organizational units; scaling issues may also require coordination with teams ranging from physical infrastructure to product management. Because SRE is often on the front line when problems occur, it is uniquely motivated to lead the change needed to ensure products are available 24/7/365. Much of SRE work (implicitly) embraces Kotter’s process to ensure the continued availability of supported products.
-->

Kotter 的流程与 SRE 团队和组织特别相关，除了一个小例外：在许多情况下（例如，即将到来的 Waze 案例研究），没有必要 <em>创建</em> 的紧迫感。SRE 团队支持加速增长的产品和系统，经常面临着紧迫的扩展、可靠性和运营挑战。组件系统通常由多个开发团队拥有，这些团队可能跨越多个组织单位；扩展问题可能还需要与从物理基础设施到产品管理的团队进行协调。由于 SRE 经常在出现问题时处于第一线，因此它具有独特的动机，以确保产品在 24/7/365 可用所需的变革。许多 SRE 工作（隐式地）包含 Kotter 的流程，以确保受支持产品的持续可用性。

<!-- English original
<a id="ref-prosci_adkar_model"></a>
-->

<a id="ref-prosci_adkar_model"></a>

<!-- English original
<a id="sec-6"></a>
-->

<a id="sec-6"></a>

<!-- English original
### The Prosci ADKAR Model
-->

### Prosci ADKAR 模型

<!-- English original
The [Prosci ADKAR model](https://www.prosci.com/adkar/adkar-model) focuses on balancing both the business and people aspects of change management.<a id="ref-idm140087951730144"></a> ADKAR is<a id="ref-idm140087951731168"></a> an acronym <a id="ref-idm140087951728304"></a>for the goals individuals must achieve for successful organizational change: awareness, desire, knowledge, ability, and reinforcement.<a id="ref-idm140087951728816"></a>
-->

[Prosci Adkar 模型](https://www.prosci.com/adkar/adkar-model) 专注于平衡变革管理的业务和人员方面。<a id="ref-idm140087951730144"></a> Adkar 是 <a id="ref-idm140087951731168"></a> 个人成功实现组织变革的首字母缩写词 <a id="ref-idm140087951728304"></a>：意识、欲望、知识、能力和强化。<a id="ref-idm140087951728816"></a>

<!-- English original
In principle, ADKAR provides a useful, thoughtful, people-centric framework. However, its applicability to SRE is limited because operational responsibilities quite often impose considerable time constraints. Proceeding iteratively through ADKAR’s stages and providing the necessary training or coaching requires pacing and investment in communication, which are difficult to implement in the context of globally distributed, operationally focused teams. That said, Google has successfully used ADKAR-style processes for introducing and building support for high-level changes—for example, introducing global organizational change to the SRE management team while preserving local autonomy for implementation details.
-->

原则上，Adkar 提供了一个有用、深思熟虑、以人为本的框架。然而，它对 SRE 的适用性是有限的，因为运营责任经常施加相当大的时间限制。通过 Adkar 的阶段迭代地进行并提供必要的培训或指导，需要在沟通中进行节奏和投资，这在全球分布式、以运营为重点的团队的背景下很难实施。也就是说，Google 已经成功地使用 Adkar 风格的流程来引入和构建对高层次变更的支持——例如，向 SRE 管理团队引入全球组织变革，同时保留本地自主性以获取实施细节。

<!-- English original
<a id="ref-emotion_based_models"></a>
-->

<a id="ref-emotion_based_models"></a>

<!-- English original
<a id="sec-7"></a>
-->

<a id="sec-7"></a>

<!-- English original
### Emotion-Based Models
-->

### 基于情绪的模型

<!-- English original
The [Bridges Transition Model](http://bit.ly/2J2ssRc) describes people’s <a id="ref-idm140087951711568"></a>emotional<a id="ref-idm140087951723200"></a> reactions <a id="ref-idm140087951721904"></a>to change. While a useful management tool<a id="ref-idm140087951719296"></a> for people managers, it’s not a framework or process for change management.<a id="ref-idm140087951716912"></a> Similarly, the Kübler-Ross Change Curve describes ranges of emotions people may feel when faced with change. Developed from Elisabeth Kübler-Ross’s research on death and dying,<sup><a id="ref-ch21fn1-marker"></a>[1](#ref-ch21fn1)</sup> it has been applied to understanding and anticipating employee reactions to organizational change. Both models can be useful in maintaining high employee productivity throughout periods of change, since unhappy people are rarely productive.
-->

[桥梁过渡模型](http://bit.ly/2J2ssRc) 描述了人们的 <a id="ref-idm140087951711568"></a>情感<a id="ref-idm140087951723200"></a> 反应 <a id="ref-idm140087951721904"></a> 的变化。虽然是人事经理的有用管理工具<a id="ref-idm140087951719296"></a>，但它不是变革管理的框架或流程。<a id="ref-idm140087951716912"></a> 同样，Kübler-Ross 变化曲线描述了人们在面对变化时可能感受到的情绪范围。它源于 Elisabeth Kübler-Ross 对死亡和死亡的研究，<sup><a id="ref-ch21fn1-marker"></a>[1](#ref-ch21fn1)</sup> 已应用于理解和预测员工对组织变革的反应。这两种模式都有助于在整个变革时期保持高员工的生产力，因为不快乐的人很少有生产力。

<!-- English original
<a id="ref-deming_cycle"></a>
-->

<a id="ref-deming_cycle"></a>

<!-- English original
<a id="sec-8"></a>
-->

<a id="sec-8"></a>

<!-- English original
### The Deming Cycle
-->

### 戴明循环

<!-- English original
Also known as the Plan-Do-Check-Act (or PDCA) Cycle, this<a id="ref-idm140087951708544"></a> process from statistician<a id="ref-idm140087951709424"></a> Edward W. Deming is commonly <a id="ref-idm140087951706368"></a>used in DevOps environments for process improvements—for example, adoption of continuous integration/continuous delivery techniques. It is not suited to organizational change management because it does not cover the human side of change, including motivations and leadership styles. Deming’s focus is to take existing processes (mechanical, automated, or workflow) and cyclically apply continuous improvements. The case studies we refer to in this chapter deal with larger, organizational changes where iteration is counterproductive: frequent, wrenching org-chart changes can sap employee confidence and negatively impact company culture.
-->

也被称为计划-执行-检查-AC(或 PDCA)循环，这个<a id="ref-idm140087951708544"></a>过程来自统计学家<a id="ref-idm140087951709424"></a> Edward W. Deming 通常<a id="ref-idm140087951706368"></a>用于 DevOps 环境中进行流程改进，例如，采用连续集成/连续交付技术。它不适合组织变革管理，因为它不包括变革的人性化一面，包括动机和领导风格。戴明的重点是采用现有流程（机械、自动化或工作流程）并循环应用持续改进。我们在本章中提到的案例研究涉及更大的组织变化，迭代会适得其反：频繁、令人费解的组织结构变化会削弱员工的信心并对公司文化产生负面影响。

<!-- English original
<a id="ref-how_these_theories_apply_to_sre"></a>
-->

<a id="ref-how_these_theories_apply_to_sre"></a>

<!-- English original
<a id="sec-9"></a>
-->

<a id="sec-9"></a>

<!-- English original
### How These Theories Apply to SRE
-->

### 这些理论如何应用于 SRE

<!-- English original
No change management model is universally applicable to every situation, so it’s not surprising that Google SRE hasn’t exclusively <a id="ref-idm140087951704912"></a>standardized <a id="ref-idm140087951702784"></a>on one model. That said, here’s how we like to think about applying these models to common change management scenarios in SRE:
-->

没有任何变更管理模式普遍适用于每种情况，因此 Google SRE 并没有完全 <a id="ref-idm140087951704912"></a> 标准化 <a id="ref-idm140087951702784"></a> 对一种模型进行标准化，这并不奇怪。也就是说，这是我们想如何将这些模型应用于 SRE 中的常见变更管理方案的想法：

<!-- English original
- <em>Kotter’s Eight-Step Process</em> is a<a id="ref-idm140087951700032"></a> change management model for SRE teams who necessarily embrace change as a core responsibility.
- The <em>Prosci ADKAR model</em> is a framework that SRE management may<a id="ref-idm140087951696096"></a> want to consider to coordinate change across globally distributed teams.
- All individual SRE managers will<a id="ref-idm140087951691376"></a> benefit from familiarity with both the <em>Bridges Transition Model</em> and the <em>Kübler-Ross Change Curve</em>, which provide tools to support employees in times of organizational change.<a id="ref-idm140087951688096"></a>
-->

- <em>Kotter 的八步流程</em> 是一个 <a id="ref-idm140087951700032"></a> 变更管理模式，适用于必须将变革视为核心责任的 SRE 团队。
- <em>Prosci Adkar 模型</em> 是 SRE 管理层可能<a id="ref-idm140087951696096"></a> 希望考虑协调全球分布式团队之间的变化的框架。
- 所有 SRE 管理者都将 <a id="ref-idm140087951691376"></a> 受益于熟悉 <em>桥梁过渡模型</em> 和 <em>Kübler-Ross 变化曲线</em>，这些管理人员将在组织变革时期为员工提供支持。<a id="ref-idm140087951688096"></a>

<!-- English original
Now that we’ve introduced the theories, let’s look at two case studies that show how change management has played out at Google.<a id="ref-idm140087951687584"></a>
-->

既然我们已经介绍了这些理论，让我们看看两个案例研究，这些案例研究表明变革管理在 Google 上的表现如何。<a id="ref-idm140087951687584"></a>

<!-- English original
<a id="ref-case_study_1_scaling_wazeem_dashfrom_ad_h"></a>
-->

<a id="ref-case_study_1_scaling_wazeem_dashfrom_ad_h"></a>

<!-- English original
<a id="sec-10"></a>
-->

<a id="sec-10"></a>

<!-- English original
## Case Study 1: Scaling Waze—From Ad Hoc to Planned Change
-->

## 案例一：Waze 扩展之路——从临时应变到有计划地变革

<!-- English original
<a id="ref-background-id00095"></a>
-->

<a id="ref-background-id00095"></a>

<!-- English original
<a id="sec-11"></a>
-->

<a id="sec-11"></a>

<!-- English original
### Background
-->

### 背景

<!-- English original
Waze is a community-based navigation app<a id="ref-ix_chgmgorgcs"></a> acquired by Google in 2013.<a id="ref-ix_orgchgcs"></a> After the acquisition,<a id="ref-ix_Wazecs"></a> Waze <a id="ref-ix_scaleWaze"></a>entered a period of significant growth in active users, engineering staff, and computing infrastructure, but continued to operate relatively autonomously within Google. The growth introduced many challenges, both technical and organizational.
-->

Waze 是 Google 于 2013 年收购的基于社区的导航应用程序 <a id="ref-ix_chgmgorgcs"></a>。<a id="ref-ix_orgchgcs"></a> 收购后，<a id="ref-ix_Wazecs"></a> Waze <a id="ref-ix_scaleWaze"></a> 进入了活跃用户、工程人员和计算基础设施的显着增长时期，但继续在 Google 中相对自主地运行。增长带来了许多技术和组织方面的挑战。

<!-- English original
Waze’s autonomy and startup ethos led them to meet these challenges with a grassroots technical response from small groups of engineers, rather than management-led, structured organizational change as implied by the formal models discussed in the previous section. Nevertheless, their approach to propagating changes throughout the organization and infrastructure significantly resembles Kotter’s model of change management. <a id="ref-idm140087951675792"></a>This case study examines how Kotter’s process (which we apply retroactively) aptly describes a sequence of technical and organizational challenges Waze faced as they grew post-acquisition.
-->

Waze 的自主和创业精神使他们通过小小组工程师的基层技术反应来应对这些挑战，而不是上一节讨论的正式模型所暗示的管理主导的结构化组织变革。尽管如此，他们在整个组织和基础设施中传播变革的方法与科特的变革管理模式非常相似。<a id="ref-idm140087951675792"></a>本案例研究考察了 Kotter 的过程（我们追溯应用）如何恰如其分地描述了 Waze 在收购后成长时面临的一系列技术和组织挑战。

<!-- English original
<a id="ref-messaging_queue_replacing_a_system_while"></a>
-->

<a id="ref-messaging_queue_replacing_a_system_while"></a>

<!-- English original
<a id="sec-12"></a>
-->

<a id="sec-12"></a>

<!-- English original
### The Messaging Queue: Replacing a System While Maintaining Reliability
-->

### 消息队列：在保障可靠性的同时替换系统

<!-- English original
Kotter’s model begins the cycle of change with a <em>sense of urgency</em>. Waze’s SRE team needed to act quickly and decisively when the reliability of Waze’s message queueing system regressed badly, leading to increasingly frequent and severe outages. As shown in [Figure 21-2](#ref-communication_paths_between_waze_componen), the message queueing system was critical to operations because every component of Waze (real time, geocoding, routing, etc.) used it to communicate with other components internally.
-->

Kotter 的模型以 <em>紧迫感</em> 开始了变化的循环。当 Waze 的消息排队系统的可靠性严重倒退时，Waze 的 SRE 团队需要迅速果断地采取行动，导致越来越频繁和严重的中断。如[图 21-2](#ref-communication_paths_between_waze_componen)所示，消息队列系统对操作至关重要，因为 Waze 的每个组件（实时、地理编码、路由等）都使用它与内部其他组件进行通信。

<!-- English original
<a id="ref-communication_paths_between_waze_componen"></a>
-->

<a id="ref-communication_paths_between_waze_componen"></a>

<!-- English original
![Communication paths between Waze components](assets/tsrw_2102.png)
-->

![Waze 组件之间的通信路径](assets/tsrw_2102.png)

<!-- English original
<em>Figure 21-2. Communication paths between Waze components</em>
-->

<em>图 21-2　Waze 组件之间的通信路径</em>

<!-- English original
As throughput on the message queue grew significantly, the system simply couldn’t cope with the ever-increasing demands. SREs needed to manually intervene to preserve system stability at shorter and shorter intervals. At its worst, the entire Waze SRE team spent most of a two-week period firefighting 24/7, eventually resorting to restarting some components of the message queue hourly to keep messages flowing and tens of millions of users happy.
-->

随着消息队列上的吞吐量显着增长，系统根本无法应对不断增长的需求。SRE 需要手动干预，以以越来越短的间隔保持系统稳定性。在最坏的情况下，整个 Waze SRE 团队在两周内的大部分时间都在 24/7 全天候进行了消防工作，最终求助于每小时重新启动消息队列的一些组件，以保持消息的流动和数千万用户的满意度。

<!-- English original
Because SRE was also responsible for building and releasing all of Waze’s software, this operational load had a noticeable impact on feature velocity—when SREs spent all of their time fighting fires, they hardly had time to support new feature rollouts. By highlighting the severity of the situation, engineers convinced Waze’s leadership to reevaluate priorities and dedicate some engineering time to reliability work. A <em>guiding coalition</em> of two SREs and a senior engineer came together to form a <em>strategic vision</em> of a future where SRE toil was no longer necessary to keep messages flowing. This small team evaluated off-the-shelf message queue products, but quickly decided that they could only meet Waze’s scaling and reliability requirements with a custom-built solution.
-->

由于 SRE 还负责构建和释放 Waze 的所有软件，因此这种操作负载对功能速度产生了明显的影响——当 SRE 花费所有时间扑灭火灾时，他们几乎没有时间支持新的功能发布。通过强调情况的严重性，工程师说服 Waze 的领导层重新评估优先事项，并将一些工程时间用于可靠性工作。两个 SRE 的 <em>指导联盟</em> 和一名高级工程师齐聚一堂，形成了 <em>战略愿景</em>，其中琐碎事务不再需要保持信息的流动。这个小团队评估了现成的消息队列产品，但很快就决定，它们只能通过定制的解决方案满足 Waze 的扩展和可靠性要求。

<!-- English original
Developing this message queue in-house would be impossible without some way to maintain operations in the meantime. The coalition removed this <em>barrier to action</em> by enlisting a <em>volunteer army</em> of developers from the teams who used the current messaging queue. Each team reviewed the codebase for their service to identify ways to cut the volume of messages they published. Trimming unnecessary messages and rolling out a compression layer on top of the old queue reduced some load on the system. The team also gained some more operational breathing room by building a dedicated messaging queue for one particular component that was responsible for over 30% of system traffic. These measures yielded enough of a temporary operational reprieve to allow for a two-month window to assemble and test a prototype of the new messaging system.
-->

如果没有某种方法来维护内部操作，就不可能在内部开发此消息队列。联盟删除了这个<em>行动障碍</em>通过招募<em>志愿军</em>来自使用当前消息队列的团队的开发人员。每个团队都审查了代码库的服务，以确定减少他们发布的消息量的方法。修剪不必要的消息并在旧队列顶部发布压缩层减少了系统的一些负载。该团队还通过为一个特定的组件建立一个专门的消息队列，该组件占系统流量的 30% 以上，从而获得了更多的操作空间。这些措施产生了足够的临时操作缓刑，允许两个月的窗口组装和测试新消息系统的原型。

<!-- English original
Migrating a message queue system that handles tens of thousands of messages per second is a daunting task even without the pressure of imminent service meltdown. But gradually reducing the load on the old system would relieve some of this pressure, affording the team a longer time window to complete the migration. To this end, Waze SRE rebuilt the client libraries for the message queue so they could publish and receive messages using either or both systems, using a centralized control surface to switch the traffic over.
-->

即使没有迫在眉睫的服务崩溃压力，迁移每秒处理数万条消息的消息队列系统也是一项艰巨的任务。但逐渐减轻旧系统的负荷将减轻这种压力，为团队提供更长的时间窗口来完成迁移。为此，Waze SRE 为消息队列重建了客户端库，以便它们可以使用一个或两个系统来发布和接收消息，使用集中的控制表面来切换流量。

<!-- English original
Once the new system was proven to work, SRE began the first phase of the migration: they identified some low-traffic, high-importance message flows for which messaging outages were catastrophic. For these flows, writing to both messaging systems would provide a backup path. A couple of near misses, where the backup path kept core Waze services operating while the old system faltered, provided the <em>short-term wins</em> that justified the initial investment.
-->

一旦新系统被证明有效，SRE 就开始了迁移的第一阶段：他们确定了一些低流量、高重要性的消息流，因为这些消息流中断是灾难性的。对于这些流程，写入两个消息系统将提供备份路径。一些未遂事件，在旧系统步履蹒跚的情况下，备份路径使核心 Waze 服务保持运行，提供了 <em>短期胜利</em> 证明了初始投资的合理性。

<!-- English original
Mass migration to the new system required SRE to work closely with the teams who use it. The team needed to figure out both how to best support their use cases and how to coordinate the traffic switch. As the SRE team automated the process of migrating traffic and the new system supported more use cases by default, the rate of migrations <em>accelerated significantly</em>.
-->

大规模迁移到新系统需要 SRE 与使用它的团队密切合作。该团队需要弄清楚如何最好地支持他们的用例以及如何协调流量交换。随着 SRE 团队自动化迁移流量的过程，新系统默认支持更多的用例，迁移率 <em>显着加速</em>。

<!-- English original
Kotter’s change management process ends with <em>instituting change</em>. Eventually, with enough momentum behind the adoption of the new system, the SRE team could declare the old system deprecated and no longer supported. They migrated the last stragglers a few quarters later. Today, the new system handles more than 1000 times the load of the previous one, and requires little manual intervention from SREs for ongoing support and maintenance.
-->

Kotter 的变更管理过程以 <em>实施变革结束</em>。最终，在采用新系统的势头有足够的动力时，SRE 团队可以宣布旧系统已被弃用，不再受支持。几个季度后，他们迁移了最后的落后者。如今，新系统处理的负载是上一个系统的 1000 倍以上，并且几乎不需要 SRE 的手动干预来进行持续的支持和维护。

<!-- English original
<a id="ref-next_cycle_of_change_improving_the_deploy"></a>
-->

<a id="ref-next_cycle_of_change_improving_the_deploy"></a>

<!-- English original
<a id="sec-13"></a>
-->

<a id="sec-13"></a>

<!-- English original
### The Next Cycle of Change: Improving the Deployment Process
-->

### 下一轮变革：改进部署流程

<!-- English original
The process of change as a <em>cycle</em> was one of Kotter’s key insights. The cyclical nature of meaningful change is particularly apparent when it comes to the types of technical changes that face SRE. Eliminating one bottleneck in a system often highlights another one. As each change cycle is completed, the resulting improvements, standardization, and automation free up engineering time. Engineering teams now have the space to more closely examine their systems and identify more pain points, triggering the next cycle of change.
-->

作为 <em>循环</em> 的变化过程是 Kotter 的关键见解之一。当涉及到 SRE 面临的技术变化类型时，有意义的变化的周期性特别明显。消除系统中的一个瓶颈通常会突出显示另一个瓶颈。随着每个更改周期的完成，由此产生的改进、标准化和自动化可以节省工程时间。工程团队现在有空间更仔细地检查他们的系统并识别更多的痛点，触发下一个变化循环。

<!-- English original
When Waze SRE could finally take a step back from firefighting problems related to the messaging system, a new bottleneck emerged, bringing with it a renewed <em>sense of urgency</em>: SRE’s sole ownership of releases was noticeably and seriously hindering development velocity. The manual nature of releases required a significant amount of SRE time. To exacerbate an already suboptimal situation, system components were large, and because releases were costly, they were relatively infrequent. As a result, each release represented a large delta, significantly increasing the possibility that a major defect would necessitate a rollback.
-->

当 Waze SRE 终于可以从与消息系统相关的消防问题中退后一步时，出现了新的瓶颈，带来了新的 <em>紧迫感</em> 的发布速度明显且严重阻碍了开发速度。手动发布的性质需要大量的 SRE 时间。为了加剧已经不理想的情况，系统组件很大，而且由于发布成本高昂，因此它们相对较少。因此，每个版本都代表了一个大的增量，大大增加了主要缺陷需要回滚的可能性。

<!-- English original
Improvements toward a better release process happened incrementally, as Waze SRE didn’t have a master plan from square one. To slim down system components so the team could iterate each more rapidly, one of the senior Waze developers created a framework for building microservices. This provided a standard “batteries included” platform that made it easy for the engineering organization to start breaking their components apart. SRE worked with this developer to include some reliability-focused features—for example, a common control surface and a set of behaviors that were amenable to automation. As a result, SRE could develop a suite of tools to manage the previously costly parts of the release process. One of these tools incentivized adoption by bundling all of the steps needed to create a new microservice with the framework.
-->

由于 Waze SRE 没有 Square One 的总体规划，因此逐步进行了对更好发布过程的改进。为了缩小系统组件，以便团队可以更快地迭代每个组件，其中一位高级 Waze 开发人员创建了一个用于构建微服务的框架。这提供了一个标准的“包括电池”平台，使工程组织很容易开始将其组件分开。SRE 与该开发人员合作，包括一些以可靠性为重点的功能——例如，一个通用的控制表面和一组适合自动化的行为。因此，SRE 可以开发一套工具来管理发布过程中以前昂贵的部分。这些工具之一通过捆绑创建新的微服务与框架所需的所有步骤来激励采用。

<!-- English original
These tools were quick-and-dirty at first—the initial prototypes were built by one SRE over the course of several days. As the team cleaved more microservices from their parent components, the value of the SRE-developed tools quickly became apparent to the wider organization. SRE was spending less time shepherding the slimmed-down components into production, and the new microservices were much less costly to release individually.
-->

这些工具起初是快速和肮脏的——最初的原型是由一个 SRE 在几天内制造的。随着团队从其父组件中分离出更多的微服务，SRE 开发的工具的价值很快对更广泛的组织变得显而易见。SRE 花费更少的时间将精简的组件投入生产，而新的微服务的单独发布成本要低得多。

<!-- English original
While the release process was already much improved, the proliferation of new microservices meant that SRE’s overall burden was still concerning. Engineering leadership was unwilling to assume responsibility for the release process until releases were less burdensome.
-->

虽然发布过程已经有了很大的改进，但新微服务的普及意味着 SRE 的整体负担仍然令人担忧。工程领导不愿意为释放过程承担责任，直到发布不那么繁重。

<!-- English original
In response, a small <em>coalition</em> of SREs and developers sketched out a <em>strategic vision</em> to shift to a continuous deployment strategy using [Spinnaker](http://spinnaker.io/), an open source, multicloud, continuous delivery platform for building and executing deployment workflows. With the time saved by our bootstrap tooling, the team now was able to engineer this new system to enable one-click builds and deployments of hundreds or thousands of microservices. The new system was technically superior to the previous system in every way, but SRE still couldn’t persuade development teams to make the switch. This reluctance was driven by two factors: the obvious disincentive of having to push their own releases to production, plus change aversion driven by poor visibility into the release process.
-->

作为回应，一小部分 <em>联盟</em> 和开发人员制定了 <em>战略愿景</em>，使用 [Spinnaker](http://spinnaker.io/) 的开源，转向持续部署策略，用于构建和执行部署工作流的多云、持续交付平台。凭借我们的引导工具节省的时间，该团队现在能够对这个新系统进行设计，以实现数百或数千个微服务的一键构建和部署。新系统在技术上在各个方面都优于以前的系统，但 SRE 仍然无法说服开发团队进行转换。这种不情愿是由两个因素驱动的：明显不希望将自己的版本推向生产，以及因低能见度对发布过程的可见性而引起的变革厌恶。

<!-- English original
Waze SRE tore down these <em>barriers to adoption</em> by showing how the new process added value. The team built a centralized dashboard that displayed the release status of binaries and a number of standard metrics exported by the microservice framework. Development teams could easily link their releases to changes in those metrics, which gave them confidence that deployments were successful. SRE worked closely with a few <em>volunteer</em> systems-oriented development teams to move services to Spinnaker. These <em>wins</em> proved that the new system could not only fulfill its requirements, but also add value beyond the original release process. At this point, engineering leadership set a goal for all teams to perform releases using the new Spinnaker deployment pipelines.
-->

Waze SRE 通过展示新工艺如何增加价值来拆除这些 <em>障碍的障碍</em>。该团队构建了一个集中式仪表盘，显示了微服务框架导出的二进制文件的发布状态和许多标准指标。开发团队可以轻松地将他们的版本与这些指标的变化联系起来，这让他们有信心部署成功。SRE 与一些 <em>Volunteer</em> 面向系统的开发团队密切合作，将服务转移到 Spinnaker。这些 <em>WINS</em> 证明了新系统不仅可以满足其要求，而且还可以增加原始发布过程之外的价值。此时，工程领导力为所有团队设定了使用新 Spinnaker 部署流水线执行版本的目标。

<!-- English original
To facilitate the migration, Waze SRE provided organization-wide Spinnaker training sessions and consulting sessions for teams with complex requirements. When early adopters became familiar with the new system, their positive experiences sparked a chain reaction of <em>accelerating adoption</em>. They found the new process faster and less painful than waiting for SRE to push their releases. Now, engineers began to put pressure on dependencies that had not moved, as <em>they</em> were the impediment to faster development velocity—not the SRE team!
-->

为了促进迁移，Waze SRE 为有复杂需求的团队提供了全组织范围的 Spinnaker 培训课程和咨询课程。当早期采用者熟悉新系统时，他们的积极经历引发了 <em>加速采用的连锁反应</em>。他们发现新流程比等待 SRE 推送他们的版本更快且痛苦。现在，工程师开始对没有移动的依赖项施加压力，因为 <em>他们</em> 是更快开发速度的障碍，而不是 SRE 团队！

<!-- English original
Today, more than 95% of Waze’s services use Spinnaker for continuous deployment, and changes can be pushed to production with very little human involvement. While Spinnaker isn’t a one-size-fits-all solution, configuring a release pipeline is trivial if a new service is built using the microservices framework, so new services have a strong incentive to standardize on this solution.
-->

如今，Waze 95% 以上的服务使用 Spinnaker 进行持续部署，并且可以在很少的人工参与下将更改推向生产。虽然 Spinnaker 不是一种万能的解决方案，但如果使用微服务框架构建新服务，配置发布流水线是微不足道的，因此新服务有强烈的动力来标准化此解决方案。

<!-- English original
<a id="ref-lessons_learned-id00096"></a>
-->

<a id="ref-lessons_learned-id00096"></a>

<!-- English original
<a id="sec-14"></a>
-->

<a id="sec-14"></a>

<!-- English original
### Lessons Learned
-->

### 经验教训

<!-- English original
Waze’s experience in removing bottlenecks to technical change contains a number of useful lessons for other teams attempting engineering-led technical or organizational change. To begin with, change management theory is not a waste of time! Viewing this development and migration process through the lens of Kotter’s process demonstrates the model’s applicability. A more formal application of Kotter’s model at the time could have helped streamline and guide the process of change.
-->

Waze 在消除技术变革瓶颈方面的经验为其他尝试工程主导的技术或组织变革的团队提供了一些有用的经验教训。首先，变革管理理论不是浪费时间！通过 Kotter 流程的视角查看这一发展和迁移过程，展示了该模型的适用性。当时对 Kotter 模型的更正式应用可能有助于简化和指导变革过程。

<!-- English original
Change instigated from the grass roots requires close collaboration between SRE and development, as well as support from executive leadership. Creating a small, focused group with members from all parts of the organization—SRE, developers, and management—was key to the team’s success. A similar collaboration was vital to instituting the change. Over time, these ad hoc groups can and should evolve into more formal and structured cooperation, where SREs are automatically involved in design discussions and can advise on best practices for building and deploying robust applications in a production environment throughout the entire product lifecycle.
-->

从基层引发的变革需要 SRE 与发展之间的密切合作，以及行政领导的支持。创建一个由组织所有部分（SRE、开发人员和管理）的成员组成的小型、专注的团队是团队成功的关键。类似的合作对于实现变革至关重要。随着时间的推移，这些特设小组可以而且应该演变成更正式和结构化的合作，SRE 会自动参与设计讨论，并就在整个产品生命周期中在生产环境中构建和部署强大应用程序提供建议的最佳实践。

<!-- English original
Incremental change is much easier to manage. Jumping straight to the “perfect” solution is too large a step to take all at once (not to mention probably infeasible if your system is about to collapse), and the concept of “perfect” will likely evolve as new information comes to light during the change process. An iterative approach can demonstrate early wins that help an organization buy into the vision of change and justify further investment. On the other hand, if early iterations don’t demonstrate value, you’ll waste less time and fewer resources when you inevitably abandon the change. Because incremental change doesn’t happen all at once, having a master plan is invaluable. Describe the goals in broad terms, be flexible, and ensure that each iteration moves toward them.
-->

增量更改更容易管理。直接跳到“完美”的解决方案是太大的步骤，无法一次性完成（更不用说如果你的系统即将崩溃，可能是不可行的），并且随着新信息在变革过程中的出现，“完美”的概念可能会随着新信息的出现而演变。迭代方法可以证明早期的胜利有助于组织接受变革的愿景并证明进一步的投资是合理的。另一方面，如果早期迭代没有显示价值，当你不可避免地放弃改变时，你将浪费更少的时间和更少的资源。因为增量变化不会一次性发生，因此拥有总体规划是无价的。从广义上描述目标，灵活，并确保每次迭代都朝着它们移动。

<!-- English original
Finally, sometimes your current solutions can’t support the requirements of your strategic vision. Building something new has a large engineering cost, but can be worthwhile if the project pushes you out of a local maxima and enables long-term growth. As a thought experiment, figure out where bottlenecks might arise in your systems and tooling as your business and organization grow over the next few years. If you suspect any elements don’t scale horizontally, or have superlinear (or worse, exponential) growth with respect to a core business metric such as daily active users, you may need to consider redesigning or replacing them.
-->

最后，有时你当前的解决方案无法支持你的战略愿景的要求。建造新的东西有很大的工程成本，但如果项目将你赶出当地的最大值并实现长期增长可能是值得的。作为一个思想实验，找出随着你的业务和组织在未来几年的发展，你的系统和工具中可能会出现瓶颈。如果你怀疑任何元素没有水平扩展，或者相对于日常活跃用户等核心业务指标具有超线性（或更糟的指数）增长，你可能需要考虑重新设计或替换它们。

<!-- English original
Waze’s development of a new in-house message queue system shows that it is possible for small groups of determined engineers to institute change that moves the needle toward greater service reliability. Mapping Kotter’s model onto the change shows that some consideration of change management strategy can help provide a formula for success even in small, engineering-led organizations. And, as the next case study also demonstrates, when changes promote standardizing technology and processes, the organization as a <a id="ref-idm140087951637936"></a>whole can reap <a id="ref-idm140087951635808"></a>considerable <a id="ref-idm140087951630128"></a>efficiency gains.<a id="ref-idm140087951660560"></a>
-->

Waze 开发了一种新的内部消息队列系统，表明一小群坚定的工程师有可能进行变革，从而将针头转向更高的服务可靠性。将 Kotter 的模型映射到变革中表明，即使在小型工程主导的组织中，对变更管理策略的一些考虑也有助于为成功提供成功的公式。而且，正如下一个案例研究还表明的那样，当变化促进标准化技术和流程时，组织作为一个 <a id="ref-idm140087951637936"></a> 整体可以收获 <a id="ref-idm140087951635808"></a>相当大的 <a id="ref-idm140087951630128"></a> 效率。<a id="ref-idm140087951660560"></a>

<!-- English original
<a id="ref-case_study_2_common_tooling_adoption_in_s"></a>
-->

<a id="ref-case_study_2_common_tooling_adoption_in_s"></a>

<!-- English original
<a id="sec-15"></a>
-->

<a id="sec-15"></a>

<!-- English original
## Case Study 2: Common Tooling Adoption in SRE
-->

## 案例二：在 SRE 团队中推广通用工具

<!-- English original
<a id="ref-background-id00097"></a>
-->

<a id="ref-background-id00097"></a>

<!-- English original
<a id="sec-16"></a>
-->

<a id="sec-16"></a>

<!-- English original
### Background
-->

### 背景

<!-- English original
SREs are opinionated about the software they can and should use to manage production.<a id="ref-ix_chgmgorgcs2"></a><a id="ref-ix_orgchgcs2"></a><a id="ref-ix_toolscs"></a> Years of experience, observing what goes well and what doesn’t, and examining the past through the lens of the postmortem, have given SREs a deep background coupled with strong instincts. Specifying, building, and implementing software to automate this year’s job away is a core value in SRE. In particular, Google SRE recently focused our efforts on horizontal software. Adoption of the same solution by a critical mass of users and developers creates a virtuous cycle and reduces reinvention of wheels. Teams who otherwise might not interact share practices and policies that are automated using the same software.
-->

SRE 对他们可以而且应该用来管理生产的软件持看法。<a id="ref-ix_chgmgorgcs2"></a><a id="ref-ix_orgchgcs2"></a><a id="ref-ix_toolscs"></a> 多年的经验，观察什么进展顺利，什么不顺利，通过事后复盘的镜头审视过去，赋予了 SRE 一个深厚的背景和强烈的本能。指定、构建和实施软件以自动化今年的工作是 SRE 的核心价值。特别是，Google SRE 最近将我们的精力集中在横向软件上。大量用户和开发人员采用相同的解决方案创造了一个良性循环，并减少了车轮的改造。否则可能无法进行交互的团队共享使用相同软件自动化的实践和策略。

<!-- English original
This case study is based on an organizational evolution, not a response to a systems scaling or reliability issue (as discussed in the Waze case study).<a id="ref-idm140087951618640"></a> Hence, <a id="ref-idm140087951608592"></a>the Prosci ADKAR model (shown in [Figure 21-3](#ref-prosci_adkar_model_of_change_management)) is a better fit than Kotter’s model, as it recognizes both explicit organizational/people management characteristics and technical considerations during the change.
-->

本案例研究基于组织进化，而不是对系统扩展或可靠性问题的响应（如 Waze 案例研究中所述）。<a id="ref-idm140087951618640"></a> 因此，<a id="ref-idm140087951608592"></a>Prosci Adkar 模型（如图 [图所示） 21-3](#ref-prosci_adkar_model_of_change_management)) 比 Kotter 的模型更适合，因为它既承认变革期间明确的组织/人员管理特征和技术考虑因素。

<!-- English original
<a id="ref-prosci_adkar_model_of_change_management"></a>
-->

<a id="ref-prosci_adkar_model_of_change_management"></a>

<!-- English original
![Prosci ADKAR model of change management](assets/tsrw_2103.png)
-->

![Prosci Adkar 变更管理模型](assets/tsrw_2103.png)

<!-- English original
<em>Figure 21-3. Prosci ADKAR model of change management</em>
-->

<em>图 21-3　Prosci Adkar 变更管理模型</em>

<!-- English original
<a id="ref-problem_statement-id00098"></a>
-->

<a id="ref-problem_statement-id00098"></a>

<!-- English original
<a id="sec-17"></a>
-->

<a id="sec-17"></a>

<!-- English original
### Problem Statement
-->

### 问题描述

<!-- English original
A few years ago, Google SRE found itself using multiple independent software solutions for approximately the same problem across multiple problem spaces: monitoring, releases and rollouts, incident response, capacity management, and so on.
-->

几年前，Google SRE 发现自己在多个问题空间中使用多个独立软件解决方案来解决大致相同的问题：监控、发布和发布、事件响应、容量管理等。

<!-- English original
This end state arose in part because the people building tools for SRE were dissociated from their users and their requirements. The tool developers didn’t always have a current view of the problem statement or the overall production landscape—the production environment changes very rapidly and in new ways as new software, hardware, and use cases are brought to life almost daily. Additionally, the consumers of tools were varied, sometimes with orthogonal needs (“this rollout has to be fast; approximate is fine” versus “this rollout has to be 100% correct; okay for it to go slowly”).
-->

这种最终状态的出现部分是因为为 SRE 构建工具的人与他们的用户和他们的要求分离。工具开发人员并不总是对问题陈述或整个生产环境有一个当前的看法——生产环境的变化非常迅速，并且随着新软件、硬件和用例几乎每天都在使用新的方式，以新的方式发生变化。此外，工具的使用者是多种多样的，有时需要正交的需求（“这个发布必须快速；近似值是正常的”与“此发布必须 100% 正确；可以慢慢进行”）。

<!-- English original
As a result, none of these long-term projects fully addressed anyone’s needs, and each was characterized by varying levels of development effort, feature completeness, and ongoing support. Those waiting for the big use case—a nonspecific, singing-and-dancing solution of the future—waited a long time, got frustrated, and used their own software engineering skills to create their own niche solution. Those who had smaller, specific needs were loath to adopt a broader solution that wasn’t as tailored to them. The long-term, technical, and organizational benefits of more universal solutions were clear, but customers, services, and teams were not staffed or rewarded for waiting. To compound this scenario, requirements of both large and small customer teams changed over time.
-->

因此，这些长期项目都没有完全满足任何人的需求，而且每个项目的特点都是不同程度的开发工作、功能完整性和持续的支持。那些等待大用例的人——一个对未来的非特定的、唱歌和跳舞的解决方案——等待了很长时间，感到沮丧，并使用自己的软件工程技能来创建自己的利基解决方案。那些有较小、特定需求的人不愿采用不适合他们的更广泛的解决方案。更通用的解决方案的长期、技术和组织优势是显而易见的，但客户、服务和团队没有人员或奖励等待。为了加剧这种情况，大型和小型客户团队的要求都随着时间的推移而变化。

<!-- English original
<a id="ref-what_we_decided_to_do-id00099"></a>
-->

<a id="ref-what_we_decided_to_do-id00099"></a>

<!-- English original
<a id="sec-18"></a>
-->

<a id="sec-18"></a>

<!-- English original
### What We Decided to Do
-->

### 我们的方案

<!-- English original
To scope this scenario as one concrete problem space, we asked ourselves: What if all Google SREs could use a common monitoring engine and set of dashboards, which were easy to use and supported a wide variety of use cases without requiring customization?
-->

为了将此场景作为一个具体问题空间的范围，我们问自己：如果所有 Google SRE 都可以使用一个通用的监控引擎和一组仪表盘，它们易于使用并支持各种各样的用例而无需定制？

<!-- English original
Likewise, we could extend this model of thinking to releases and rollouts, incident response, capacity management, and beyond. If the initial configuration of a product captured a wide representation of approaches to address the majority of our functional needs, our general and well-informed solutions would become inevitable over time. At some point, the critical mass of engineers who interact with production would outgrow whatever solution they were using and self-select to migrate to a common, well-supported set of tools and automation, abandoning their custom-built tools and their associated maintenance costs.
-->

同样，我们可以将这种思维模式扩展到发布和发布、事件响应、容量管理等。如果产品的初始配置捕捉到了解决我们大部分功能需求的广泛方法，我们的通用和消息灵通的解决方案将随着时间的推移变得不可避免。在某些时候，与生产交互的关键工程师数量将超出他们使用的任何解决方案，并自我选择迁移到一套通用的、支持良好的工具和自动化，从而放弃他们定制的工具和相关的维护成本。

<!-- English original
SRE at Google is fortunate that many of its engineers have software engineering backgrounds and experience. It seemed like a natural first step to encourage engineers who were experts and opinionated about specific problems—from load balancing to rollout tooling to incident management and response—to work as a virtual team, self-selected by a common long-term vision. These engineers would translate their vision into working, real software that would eventually be adopted across all of SRE, and then all of Google, as the basic functions of production.
-->

Google 的 SRE 很幸运，它的许多工程师都有软件工程背景和经验。这似乎是一个自然的第一步，鼓励那些专家和对特定问题有意见的工程师——从负载均衡到部署工具到事件管理和响应——到作为一个虚拟团队工作，由共同的长期愿景自我选择。这些工程师将他们的愿景转化为真正的软件，这些软件最终将被所有 SRE 和整个 Google 采用，作为生产的基本功能。

<!-- English original
To return to the ADKAR model for change management,<a id="ref-idm140087951596720"></a> the steps discussed so far—identifying a problem and acknowledging an opportunity—are textbook examples of ADKAR’s initiating <em>awareness</em> step. The Google SRE leadership team agreed on the need (<em>desire</em>) and had sufficient <em>knowledge</em> and <em>ability</em> to move to designing solutions fairly quickly.
-->

为了回到 Adkar 模型进行变更管理，<a id="ref-idm140087951596720"></a> 到目前为止讨论的步骤——识别问题并承认机会——是 Adkar 发起 <em>意识</em> 步骤的教科书示例。Google SRE 领导团队同意了这一需求（<em>Desire</em>），并且有足够的 <em>Knowledge</em> 和 <em>能力</em> 能够相当快地设计解决方案。

<!-- English original
<a id="ref-design-id000100"></a>
-->

<a id="ref-design-id000100"></a>

<!-- English original
<a id="sec-19"></a>
-->

<a id="sec-19"></a>

<!-- English original
### Design
-->

### 设计

<!-- English original
Our first task was to converge upon a number of topics that we agreed were central, and that would benefit greatly from a consistent vision: to deliver solutions and adoption plans that fit most use cases. Starting from a list of 65+ proposed projects, we spent multiple months collecting customer requirements, verifying roadmaps, and performing market analysis, ultimately scoping our efforts toward a handful of vetted topics.
-->

我们的第一个任务是集中在一些我们同意的核心主题上，这将大大受益于一致的愿景：提供适合大多数用例的解决方案和采用计划。从 65 个以上的提议项目列表开始，我们花了几个月的时间收集客户需求、验证路线图和执行市场分析，最终将我们的努力范围扩大到少数几个经过审查的主题。

<!-- English original
Our initial design created a virtual team of SRE experts around these topics. This virtual team would contribute a significant percentage of their time, around 80%, to these horizontal projects. The idea behind 80% time and a virtual team was to ensure we did not design or build solutions without constant contact with production. However, we (maybe predictably) discovered a few pain points with this approach:
-->

我们最初的设计围绕这些主题创建了一个由 SRE 专家组成的虚拟团队。这个虚拟团队将为这些横向项目贡献了相当大比例的时间，大约 80%。80% 时间和虚拟团队背后的想法是确保我们没有设计或构建没有持续接触生产的解决方案。然而，我们（也许可以预见地）通过这种方法发现了一些痛点：

<!-- English original
- Coordinating a virtual team—whose focus was broken by being on-call regularly, across multiple time zones—was very difficult. There was a lot of state to be swapped between running a service and building a serious piece of software.
- Everything from gathering consensus to code reviews was affected by the lack of a central location and common time.
- Headcount for horizontal projects initially had to come from existing teams, who now had fewer engineering resources to tackle their own projects. Even at Google, there’s tension between delegating headcount to support the system as is versus delegating headcount to build future-looking infrastructure.
-->

- 协调一个虚拟团队——他们的重点因定期在多个时区的值班而被打破——非常困难。在运行服务和构建严肃的软件之间有很多状态需要交换。
- 从达成共识到代码审查的一切都受到缺乏中心位置和公共时间的影响。
- 横向项目的人数最初必须来自现有团队，他们现在处理自己的项目的工程资源越来越少。即使在 Google，委派员工支持该系统与委派员工以建立未来的基础设施之间也存在紧张关系。

<!-- English original
With enough data in hand, we realized we needed to redesign our approach, and settled on the more familiar centralized model. Most significantly, we removed the requirement that team members split their time 80/20 between project work and on-call duties. Most SRE software development is now done by small groups of senior engineers with plenty of on-call experience, but who are heads-down focused on building software based on those experiences. We also physically centralized many of these teams by recruiting or moving engineers. Small group (6–10 people) development is simply more efficient within one room (however, this argument doesn’t apply to all groups—for example, remote SRE teams). We can still meet our goal of collecting requirements and perspectives across the entire Google engineering organization via videoconference, email, and good old-fashioned travel.
-->

有了足够的数据，我们意识到我们需要重新设计我们的方法，并确定更熟悉的中心化模型。最重要的是，我们取消了团队成员在项目工作和值班职责之间分配时间 80/20 的要求。大多数 SRE 软件开发现在由具有丰富值班经验的一小群高级工程师完成，但他们专注于基于这些经验构建软件。我们还通过招募或移动工程师将这些团队中的许多团队集中起来。小组（6-10 人）的发展在一个房间内更有效率（但是，这个论点并不适用于所有小组——例如，远程 SRE 团队）。我们仍然可以通过视频会议、电子邮件和良好的老式旅行来实现整个 Google 工程组织的要求和观点的目标。

<!-- English original
So our evolution of design actually ended up in a familiar place—small, agile, mostly local, fast-moving teams—but with the added emphasis on selecting and building automation and tools for adoption by 60% of Google engineers (the figure we decided was a reasonable interpretation of the goal of “<em>almost</em> everyone at Google”). Success means most of Google is using what SRE has built to manage their production environment.
-->

因此，我们的设计进化实际上最终落在了一个熟悉的地方——小型、敏捷、主要是本地的、快速移动的团队——但加上了 60% 的 Google 工程师的选择和构建自动化和工具的重点（我们认为这个数字是对目标的合理解释 “<em>几乎</em>Google 的每个人”）。成功意味着大部分 Google 都在使用 SRE 构建的产品来管理他们的生产环境。

<!-- English original
The ADKAR model maps the <em>implementation</em> phase of the change project between the people-centric stages of <em>knowledge</em> and <em>ability</em>. This <a id="ref-idm140087951586176"></a>case study bears out that mapping. We had many engaged, talented, and knowledgeable engineers, but we were asking people who had been focused on SRE concerns to act like product software development engineers by focusing on customer requirements, product roadmaps, and delivery commitments. We needed to revisit the implementation of this change to enable engineers to demonstrate their abilities with respect to these new attributes.
-->

Adkar 模型映射 <em>实现</em> 变更项目的阶段 <em>知识</em>和 <em>能力</em>。这个 <a id="ref-idm140087951586176"></a> 案例研究证实了这一映射。我们有很多敬业、有才华和知识渊博的工程师，但我们要求那些专注于 SRE 关注点的人像产品软件开发工程师一样，专注于客户需求、产品路线图和交付承诺。我们需要重新审视这一变化的实施，以使工程师能够展示他们在这些新属性方面的能力。

<!-- English original
<a id="ref-implementation_monitoring"></a>
-->

<a id="ref-implementation_monitoring"></a>

<!-- English original
<a id="sec-20"></a>
-->

<a id="sec-20"></a>

<!-- English original
### Implementation: Monitoring
-->

### 实施：监控

<!-- English original
To return to the monitoring space mentioned in the previous section, [Chapter 31](http://bit.ly/2sqRwad) in the first SRE book described how<a id="ref-idm140087951578160"></a> Viceroy—Google SRE’s effort to create a single monitoring dashboard solution suitable for everyone—addressed the problem of disparate custom solutions. Several SRE teams worked together to create and run the initial iteration, and as Viceroy grew to become the de facto monitoring and dashboarding solution at Google, a dedicated centralized SRE development team assumed ownership of the project.
-->

为了回到上一节中提到的监控空间，[第 31 章](http://bit.ly/2sqRwad) 在第一本 SRE 书中描述了 <a id="ref-idm140087951578160"></a> Viceroy — Google SRE 努力创建适合所有人的单一监控仪表盘解决方案 - 解决了以下问题不同的定制解决方案。几个 SRE 团队一起创建和运行初始迭代，随着 Viceroy 逐渐成为 Google 的实际监控和仪表盘解决方案，一个专门的集中式 SRE 开发团队承担了该项目的所有权。

<!-- English original
But even when the Viceroy framework united SRE under a common framework, there was a lot of duplicated effort as teams built complex custom dashboards specific to their services. While Viceroy provided a standard hosted method to design and build visual displays of data, it still required each team to decide what data to display and how to organize it.
-->

但即使在总督框架下联合 SRE 在一个通用框架下，当团队构建特定于其服务的复杂自定义仪表盘时，仍有很多重复的工作。虽然 Viceroy 提供了一种标准的托管方法来设计和构建数据的可视化显示，但它仍然需要每个团队决定要显示哪些数据以及如何组织数据。

<!-- English original
The now-centralized software development team began a second parallel effort to provide common dashboards, building an opinionated zero-config system on top of the lower-level “custom” system. This zero-config system provided a standard set of comprehensive monitoring displays based on the assumption that a given service was organized in one of a handful of popular styles. Over time, most services migrated to using these standard dashboards instead of investing in custom layouts. Very large, unique, or otherwise special services can still deploy custom views in the hosted system if they need to.
-->

现在集中的软件开发团队开始了第二次并行工作，以提供通用仪表盘，在较低级别的“自定义”系统之上构建一个固有的零配置系统。这个零配置系统提供了一套标准的综合监控显示，假设给定的服务是以少数流行的风格之一组织的。随着时间的推移，大多数服务迁移到使用这些标准仪表盘，而不是投资于自定义布局。如果需要，非常大、独特或其他特殊服务仍可以在托管系统中部署自定义视图。

<!-- English original
Returning to the ADKAR model, the consolidation of monitoring tools at Google began as a grassroots effort, and the resulting improvements in operational efficiencies provided a quantifiable basis (<em>awareness</em> and <em>desire</em>) to initiate a broader effort: SRE self-funded a software development team to build production management tooling for all of Google.
-->

回到 Adkar 模型，Google 监控工具的整合始于一项基层工作，由此产生的运营效率改进提供了一个可量化的基础（<em>意识</em>和 <em>Desire</em>) 发起更广泛的努力：SRE 为所有 Google 建立了一个软件开发团队，为所有 Google 构建了生产管理工具。

<!-- English original
<a id="ref-lessons_learned-id000101"></a>
-->

<a id="ref-lessons_learned-id000101"></a>

<!-- English original
<a id="sec-21"></a>
-->

<a id="sec-21"></a>

<!-- English original
### Lessons Learned
-->

### 经验教训

<!-- English original
Designing a migration of interdependent pieces is often more complicated than a blank-sheet design. But in real life, the hardest engineering work ends up being the evolution of many small/constrained systems into fewer, more general systems—without disturbing already running services that many customers depend on. In the meantime, alongside the existing systems, new small systems are added—some of which eventually surprise us by growing into large systems. There is an intellectual attraction to starting anew with the big design, only backing into constraints that are really necessary, but the migration of systems and teams turns out to be the most difficult work <em>by far.</em>
-->

设计相互依赖的作品的迁移通常比空白片设计更复杂。但在现实生活中，最艰难的工程工作最终是将许多小型/受限系统演变成更少、更通用的系统——而不会干扰许多客户所依赖的已经运行的服务。与此同时，除了现有系统外，还添加了新的小型系统——其中一些最终会因成长为大型系统而感到惊讶。从大设计重新开始有一种智力上的吸引力，只是回到真正必要的限制中，但系统和团队的迁移被证明是迄今为止最困难的工作 <em>。</em>

<!-- English original
Designing horizontal software requires a lot of listening to prospective end users, and, in many ways, the tasks of building and adoption look much like the role of a product manager. In order for this effort to achieve success, we had to make sure that we absorbed and prioritized priorities. Meeting customer needs—of both SREs and other production users—was also a critical element of success. It is important to acknowledge that the move toward common tooling is still a work in progress. We iterated on the structure and staffing of the teams building our shared technologies to better enable meeting customer needs, and we added product management and user experience talent (addressing missing <em>knowledge</em>).
-->

设计横向软件需要大量倾听潜在的最终用户，而且在许多方面，构建和采用的任务看起来很像产品经理的角色。为了取得成功，我们必须确保我们吸收并优先考虑优先事项。满足 SRE 和其他生产用户的客户需求也是成功的关键因素。重要的是要承认，向通用工具的转变仍在进行中。我们迭代了构建共享技术的团队的结构和人员配置，以更好地满足客户需求，我们增加了产品管理和用户体验人才（解决缺失<em>知识</em>）。

<!-- English original
In the past year or two, we have seen uptake of these SRE-designed and -built products across a broad swath of teams at Google. We have learned that to achieve success, the cost of migration (from older, fragmented but specialized solutions) needs to be small relative to the net benefits of the new common solution. Otherwise, the migration itself becomes a barrier to adoption. We continue to work with the individual teams building these products to <em>reinforce</em> the behaviors needed to delight customers with the common solutions the teams are delivering.
-->

在过去的一两年里，我们在 Google 的广泛团队中看到了这些 SRE 设计和构建的产品的采用率。我们已经了解到，要取得成功，迁移的成本（来自较旧、分散但专业的解决方案）需要相对于新通用解决方案的净收益来说是很小的。否则，迁移本身成为采用的障碍。我们继续与构建这些产品的各个团队合作，以 <em>强化</em> 利用团队提供的通用解决方案来取悦客户所需的行为。

<!-- English original
One common theme we discovered across horizontal software development projects was that no matter how good new software and products were, the cost of migration—away from something that was already working to something new—was always <em>perceived</em> as very high. Despite the allure of easier management and less specific deep knowledge, the costs of migrating away from the familiar (with all its warts and toil) were generally a barrier. In addition, individual engineers often had a similar internal monologue: “I’m not improving or changing the system; I’m swapping out one working piece for another working piece.” ADKAR describes this resistance as the “knowledge-to-ability gap.” On the human side, in order to recognize and embrace change, people need time, coaching, and training in new tools and skills. On the technical side, implementing change requires understanding adoption costs and including work to minimize these costs as part of the launch process.
-->

我们在横向软件开发项目中发现的一个共同主题是，无论新软件和产品有多好，迁移的成本——远离已经在工作的东西——总是 <em>被认为</em> 非常高。尽管管理更容易和更深入的知识有吸引力，但从熟悉的（及其所有疣和琐碎事务）迁移的成本通常是一个障碍。此外，个别工程师通常有类似的内部独白：“我没有改进或改变系统；我正在将一个工作部件换成另一件工作部件。” Adkar 将这种阻力描述为“知识到能力差距”。在人性方面，为了识别和拥抱变化，人们需要时间、指导和培训新工具和技能。在技术方面，实施变革需要了解采用成本，并包括将这些成本作为发射过程的一部分最小化的工作。

<!-- English original
As a result, migration costs need to be nearly zero (“just recompile and you pick up new &#36;thing”) and the benefits need to be clear (“now you’re protected from &#36;foo vulnerability”) to the team, to individuals, and to the company.
-->

因此，迁移成本需要几乎为零（“只需重新编译并获得新的 &#36;thing”），并且需要明确的好处（“现在你可以免受 &#36;foo 脆弱性”）对团队、个人和公司的好处。

<!-- English original
SRE commonly used to build products that we committed to in a “best effort” way, meaning that the amount of time we gave the product fit into the cracks between everything else we were doing (managing primary services, capacity planning, dealing with outages, etc.). As a result, our execution was not very reliable; it was impossible to predict when a feature or service would be available. By extension, consumers of our products had less trust in the end result since it felt perpetually delayed and was staffed by a rotating cast of product managers and individual engineers. When individual SREs or SRE teams built tools for their own use, the focus was on solving individual problems to reduce the cost of maintaining SLOs for supported systems. In endeavoring to build common tooling for most use cases at Google, we needed to shift the focus to measuring the success of this effort in terms of product adoption.
-->

SRE 通常用于构建我们承诺以“最大努力”的方式构建产品，这意味着我们为产品提供的时间适合我们所做的一切之间的裂缝（管理主要服务、容量规划、处理中断等）。因此，我们的执行不是很可靠。无法预测何时可以使用功能或服务。通过扩展，我们产品的消费者对最终结果的信任度较低，因为它感觉永远延迟，并且由轮值的产品经理和个人工程师组成。当个别 SRE 或 SRE 团队为自己使用构建工具时，重点是解决单个问题以降低支持系统的 SLO 维护成本。为了在 Google 的大多数用例中构建通用工具，我们需要将重点转移到衡量产品采用方面的成功。

<!-- English original
Owing to both our organizational culture and our wealth of resources, we approached this project in a bottom-up, rather than top-down, fashion. Instead of mandating that users migrated to our new monitoring system, we sought to win over users by demonstrating that our new offering was better than existing solutions.
-->

由于我们的组织文化和丰富的资源，我们以自下而上而不是自上而下的方式处理了这个项目。我们没有强制用户迁移到我们的新监控系统，而是通过证明我们的新产品优于现有解决方案来赢得用户的支持。

<!-- English original
Over time, we learned that how we conducted our development process would inform how potential internal users perceived the end result. These projects gained real traction only when staffed by production-experienced engineers 100% dedicated to building software, with schedules and support identical to the rest of Google’s software development. Building common software transparently, like clockwork, with great communication (“We’ll have X done by Y date”), greatly improved the speed of migration to the new system. People already trusted the new system because they could observe how it was developed from an early stage. <em>Perceptions of how the sausage is made turned out to be more important than we anticipated from the get-go.</em> Our initial thought that “if you build something great, people will naturally flock to it” didn’t hold true. Rather, these projects had to be clearly defined, well advertised in advance, evaluated against a multitude of user cases (targeted to the grumpiest adopters first), leaps and bounds better than existing options, and adoptable with little to no effort.
-->

随着时间的推移，我们了解到我们如何进行开发过程将告知潜在的内部用户如何看待最终结果。这些项目只有在生产经验丰富的工程师 100% 致力于构建软件时才获得真正的吸引力，其时间表和支持与 Google 的其他软件开发相同。像发条一样透明地构建通用软件（“我们将在 Y 日期之前完成 X”），大大提高了迁移到新系统的速度。人们已经信任新系统，因为他们可以从早期阶段观察到它是如何开发的。<em>对如何制作香肠的看法比我们从一开始就预期的要重要。</em> 我们最初的想法是“如果你建造了伟大的东西，人们自然会蜂拥而至”是不成立的。相反，这些项目必须被明确定义，提前做好宣传，针对众多用户案例（首先针对最脾气暴躁的采用者）进行评估，比现有选项更好地跳跃和范围，并且几乎没有努力采用。

<!-- English original
The more consumers you have for common tooling and adoption, the more time you actually have to spend doing things other than writing code. This may sound obvious in retrospect, but clear end goals, believable dates, regular updates, and constant contact with consumers is paramount. Often skeptical consumers will ask, “If my current one-off shell script works okay, do I really need this?” Adoption of common software or processes is analogous to reliability as a feature—you may build the best thing in the world, but if people don’t adopt it (or can’t use it if it’s not reliable), it’s not useful to anyone. Having a plan for adoption—from champions to beta testers to executive sponsors to dedicated engineers who understand the importance of minimizing barriers to adoption—is both the end goal and the starting point when it comes to building and adopting common tools and practices.
-->

你拥有的普通工具和采用的消费者越多，你实际上需要花费更多的时间来做而不是编写代码。回想起来，这听起来可能很明显，但明确的最终目标、可信的日期、定期更新和与消费者的持续联系至关重要。经常持怀疑态度的消费者会问：“如果我目前的一次性外壳脚本工作正常，我真的需要这个吗？” 通用软件或流程的采用类似于作为一项功能的可靠性——你可以构建世界上最好的东西，但如果人们不采用它（或者如果它不可靠就不能使用它），它对任何人都没有用。制定收养计划——从冠军到贝塔测试人员，再到执行赞助商，再到了解采用障碍的重要性的敬业工程师——既是最终目标，也是构建和采用通用工具和实践的起点。

<!-- English original
This is because adoption drives a network effect: as the scale and reach of common software tools increases, incremental improvements to those tools are more valuable to the organization. As the value of the tools increases, development effort dedicated to them also tends to increase. Some of this development effort naturally goes toward further reducing migration costs, incentivizing greater adoption. Broad adoption encourages building organization-wide improvements in a consistent, product-like fashion, and justifies staffing full teams to support the tools for the long term. These tools should be characterized by rapid development, feature stability, common control surfaces, and automatable APIs.
-->

这是因为采用推动了网络效应：随着通用软件工具的规模和范围的增加，对这些工具的增量改进对组织更有价值。随着工具价值的增加，专门针对它们的开发工作也趋于增加。其中一些开发工作自然会进一步降低迁移成本，从而激励更多的采用。广泛采用鼓励以一致的、类似产品的方式在组织范围内进行改进，并证明为完整的团队配备人员以长期支持工具的合理性。这些工具的特点是快速开发、功能稳定性、通用控制面和可自动化的 API。

<!-- English original
When it comes to measuring the impact of such efforts, we can ask questions similar to the following:
-->

在衡量这些努力的影响时，我们可以提出类似于以下问题的问题：

<!-- English original
- How quickly can a new product developer build and manage a world-scale service?
- Enabled by common tools and practices, how easily can an SRE in one domain move to another domain?
- How many services can be managed with the same primitives, as end-to-end user experiences versus separate services?
-->

- 新产品开发人员可以多快构建和管理世界规模的服务？
- 由常用工具和实践支持，一个域中的 SRE 可以轻松地移动到另一个域？
- 有多少服务可以像端到端的用户体验与单独的服务一样使用相同的原语来管理？

<!-- English original
These are all possible and highly valuable ways to measure impact, but our first measurement must be adoption.<a id="ref-idm140087951550880"></a><a id="ref-idm140087951551776"></a><a id="ref-idm140087951583024"></a>
-->

这些都是衡量影响的可能且非常有价值的方法，但我们的第一个衡量标准必须是采用。<a id="ref-idm140087951550880"></a><a id="ref-idm140087951551776"></a><a id="ref-idm140087951583024"></a>

<!-- English original
<a id="ref-conclusion-id000102"></a>
-->

<a id="ref-conclusion-id000102"></a>

<!-- English original
<a id="sec-22"></a>
-->

<a id="sec-22"></a>

<!-- English original
## Conclusion
-->

## 结语

<!-- English original
As demonstrated by the Waze and horizontal software case studies, even within a single company, SRE change management may need to tackle a variety of problem spaces and organizational context. As a result, there’s likely no single formal model of change management that will neatly apply to the spectrum of changes any given organization may tackle. However, these frameworks, particularly Kotter’s eight-step process and the Prosci ADKAR model, can provide useful insights for approaching change. One commonality across any change necessary in an environment as dynamic as SRE is constant reevaluation and iteration. While many changes may start organically in a grassroots fashion, most can benefit from structured coordination and planning as the changes mature.<a id="ref-idm140087951538080"></a><a id="ref-idm140087951536464"></a>
-->

正如 Waze 和横向软件案例研究所证明的那样，即使在一家公司内部，SRE 变更管理也可能需要解决各种问题空间和组织环境。因此，可能没有单一的变革管理正式模型可以很好地适用于任何给定组织可能解决的变化范围。然而，这些框架，特别是 Kotter 的八步流程和 Prosci Adkar 模型，可以为接近变革提供有用的见解。像 SRE 这样动态的环境中任何必要的变化的一种共同点是不断的重新评估和迭代。虽然许多变化可能以基层的方式有机地开始，但随着变化的成熟，大多数变化可以从结构化的协调和计划中受益。<a id="ref-idm140087951538080"></a><a id="ref-idm140087951536464"></a>

<!-- English original
## Notes
-->

## 注释

<!-- English original
<a id="ref-ch21fn1"></a><sup>[1](#ref-ch21fn1-marker)</sup> Elisabeth Kübler-Ross, <em>On Death and Dying: What the Dying Have to Teach Doctors, Nurses, Clergy and Their Own Families</em> (New York: Scribner, 1969).
-->

<a id="ref-ch21fn1"></a><sup>[1](#ref-ch21fn1-marker)</sup> Elisabeth Kübler-Ross，<em>关于死亡和死亡：垂死者必须教导医生、护士、神职人员和他们自己的家庭的内容</em>（纽约：斯克里布纳，1969 年）。
