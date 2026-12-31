{
  "title": "第 20 章 SRE 团队的生命周期",
  "heading": "第 20 章 SRE 团队的生命周期",
  "weight": 30,
  "translationKey": "sre-workbook/20-sre-team-lifecycles",
  "source": "https://learning.oreilly.com/library/view/the-site-reliability/9781492029496/ch20.html",
  "previous": "19-sre-reaching-beyond-your-walls",
  "following": "21-organizational-change-management-in-sre"
}

> **机器翻译**：本页为机器翻译初稿，部分内容已校订。

<!-- English original
# Chapter 20. SRE Team Lifecycles
-->

<!-- English original
<a id="ref-sre_team_lifecycles"></a>
-->

<a id="ref-sre_team_lifecycles"></a>

<!-- English original
<em>By David Ferguson and Prashant Labhane<br> with Shylaja Nukala</em>
-->

<em>作者：David Ferguson and Prashant Labhane<br> 协作：Shylaja Nukala</em>

<!-- English original
The [Preface](00-08-preface.md#ref-preface) to this book<a id="ref-ix_SREteamlife"></a> set a goal to “dispel the idea that SRE is implementable only at ‘Google scale’ or in ‘Google culture.’” This chapter lays out a roadmap for maturing an SRE organization from unstaffed but aspirational, through various stages of maturity, to a robust and (potentially) globally distributed set of SRE teams. Regardless of where you are in your journey as an SRE organization, this chapter will help you identify strategies for evolving your SRE organization.
-->

本书[前言](00-08-preface.md#ref-preface)中提出了一个目标<a id="ref-ix_SREteamlife"></a>，即“消除只有具备 Google 的规模或文化才能实施 SRE 的误解”。本章梳理了 SRE 组织从起步到成熟的路径。从最初只有设想、还没有专职人员，到逐步形成一支支运作稳健、甚至可能分布在世界各地的 SRE 团队，组织会经历多个阶段。无论你身处哪个阶段，本章都能帮助你找到适合组织继续发展的策略。

<!-- English original
We discuss the SRE principles that need to be in place at each stage of this journey. While your own journey will vary depending on the size, nature, and geographic distribution of your organization, the path we describe to successfully apply SRE principles and implement SRE practices should be generalizable to many different types of organizations.
-->

我们讨论了在这个旅程的每个阶段需要实施的 SRE 原则。虽然你自己的旅程会因组织的规模、性质和地理分布而有所不同，但我们描述的成功应用 SRE 原则和实施 SRE 实践的路径应该可以推广到许多不同类型的组织。

<!-- English original
<a id="ref-sre_practices_without_sres"></a>
-->

<a id="ref-sre_practices_without_sres"></a>

<!-- English original
<a id="sec-1"></a>
-->

<a id="sec-1"></a>

<!-- English original
## SRE Practices Without SREs
-->

## 没有专职 SRE 工程师时如何实践 SRE

<!-- English original
Even if you don’t have SREs, you can adopt SRE practices by using SLOs.<a id="ref-idm140087952279680"></a> As discussed in [Chapter 2](02-implementing-slos.md#ref-implementing_slos), SLO are<a id="ref-idm140087952278128"></a> the foundations for SRE practices. As such, they inform our first principle of SRE:
-->

即使还没有专职 SRE 工程师，也可以从使用 SLO 开始实践 SRE。<a id="ref-idm140087952279680"></a>如[第 2 章](02-implementing-slos.md#ref-implementing_slos)所述，SLO 是<a id="ref-idm140087952278128"></a> SRE 实践的基础。由此，我们得出了第一条 SRE 原则。

<!-- English original
> <a id="sec-2"></a>
>
> ### Principle #1
>
> SRE needs SLOs with consequences.
-->

> <a id="sec-2"></a>
>
> ### 原则一
>
> SRE 需要 SLO 并产生后果。

<!-- English original
The performance of your service relative to SLOs should guide your business decisions.
-->

相对于 SLO 的服务性能应指导你的业务决策。

<!-- English original
We believe that the following practices—which you can achieve without even having a single SRE—are the crucial steps toward implementing SRE practices:
-->

我们相信，即使没有一个 SRE，你也可以实现以下实践，是实施 SRE 实践的关键步骤：

<!-- English original
- Acknowledge that you don’t want 100% reliability.
- Set a reasonable SLO target. This SLO should measure the reliability that is most important to your users.
- Agree on an error budget policy that will help defend your user experience. Use the error budget to help guide:

  - Tactical actions to mitigate outages or to manage changes that return your system to a reliable state
  - Longer-term prioritization of work to make the system more reliable and use less of the error budget
- Measure the SLO and commit to following the error budget policy. This commitment requires agreement from company leadership.
-->

- 承认你不想要 100% 的可靠性。
- 设定合理的 SLO 目标。此 SLO 应衡量对用户最重要的可靠性。
- 就有助于保护你的用户体验的错误预算策略达成一致。使用错误预算帮助指南：

  - 为服务中断止血，或管理使系统恢复可靠运行的变更所需的具体操作
  - 长期的工作优先级，使系统更可靠，使用更少的错误预算
- 衡量 SLO 并承诺遵循错误预算策略。这一承诺需要公司领导层的同意。

<!-- English original
Even if an organization doesn’t have SRE staff, we believe that it is worthwhile to set SLOs for critical customer applications and to implement an error budget policy, if only because an implicit 100% SLO means a team can only ever be reactive. This SRE principle allows you to make data-informed decisions about how to ensure the reliability of your application.
-->

即使一个组织没有 SRE 员工，我们也相信为关键客户应用程序设置 SLO 并实施错误预算策略是值得的，即使只是因为隐式 100% SLO 意味着团队只能被响应。此 SRE 原则允许你就如何确保应用程序的可靠性做出数据知情决策。

<!-- English original
<a id="ref-starting_an_sre_role"></a>
-->

<a id="ref-starting_an_sre_role"></a>

<!-- English original
<a id="sec-3"></a>
-->

<a id="sec-3"></a>

<!-- English original
## Starting an SRE Role
-->

## 设立 SRE 岗位

<!-- English original
<a id="ref-finding_your_first_sre"></a>
-->

<a id="ref-finding_your_first_sre"></a>

<!-- English original
<a id="sec-4"></a>
-->

<a id="sec-4"></a>

<!-- English original
### Finding Your First SRE
-->

### 物色第一位 SRE 工程师

<!-- English original
It’s possible that your first SRE employees won’t<a id="ref-ix_SREsstart"></a> have explicit experience <a id="ref-ix_SREteamlifestart"></a>as an SRE. <a id="ref-idm140087952254976"></a>We’ve found the following areas to be relevant to the SRE role, and therefore appropriate to cover in interviews:
-->

你的第一批 SRE 员工可能 <a id="ref-ix_SREsstart"></a> 作为 SRE 可能没有明确的经验 <a id="ref-ix_SREteamlifestart"></a>。<a id="ref-idm140087952254976"></a>我们发现以下领域与 SRE 角色相关，因此适合在采访中涵盖：

<!-- English original
**<dfn>Operations</dfn>**
-->

**<dfn>操作</dfn>**

<!-- English original
Running applications in production <a id="ref-idm140087952251008"></a>gives invaluable insights that cannot be easily gained otherwise.
-->

在生产中运行应用程序 <a id="ref-idm140087952251008"></a> 提供了宝贵的见解，否则无法轻易获得。

<!-- English original
**<dfn>Software engineering</dfn>**
-->

**<dfn>软件工程</dfn>**

<!-- English original
SREs need to understand<a id="ref-idm140087952248384"></a> the software they are supporting, and be empowered to improve it.
-->

SRE 需要了解他们所支持的软件<a id="ref-idm140087952248384"></a>，并有权改进它。

<!-- English original
**<dfn>Monitoring systems</dfn>**
-->

**<dfn>监测系统</dfn>**

<!-- English original
SRE principles require SLOs that can <a id="ref-idm140087952245792"></a>be measured and accounted for.
-->

SRE 原则需要可以 <a id="ref-idm140087952245792"></a> 被测量和计算的 SLO。

<!-- English original
**<dfn>Production automation</dfn>**
-->

**<dfn>生产自动化</dfn>**

<!-- English original
Scaling operations requires<a id="ref-idm140087952243008"></a> automation.
-->

扩展操作需要<a id="ref-idm140087952243008"></a> 自动化。

<!-- English original
**<dfn>System architecture</dfn>**
-->

**<dfn>系统架构</dfn>**

<!-- English original
Scaling the application<a id="ref-idm140087952240448"></a> requires good architecture.
-->

扩展应用程序<a id="ref-idm140087952240448"></a> 需要良好的架构。

<!-- English original
Your first SRE will likely occupy a difficult and ambiguous position between velocity and reliability goals. They will need to be resilient and flexible in order to provide the right balance between enabling product development and defending the customer experience.
-->

你的第一个 SRE 可能会在速度和可靠性目标之间占据困难且模棱两可的位置。他们需要有韧性和灵活性，以便在支持产品开发和捍卫客户体验之间提供适当的平衡。

<!-- English original
<a id="ref-placing_your_first_sre"></a>
-->

<a id="ref-placing_your_first_sre"></a>

<!-- English original
<a id="sec-5"></a>
-->

<a id="sec-5"></a>

<!-- English original
### Placing Your First SRE
-->

### 确定第一位 SRE 工程师的归属

<!-- English original
Once you’ve hired your first SRE, you now need to decide where to embed them in your organization.<a id="ref-idm140087952235200"></a> You have three main choices:
-->

雇用你的第一个 SRE 后，你现在需要决定将它们嵌入到你的组织中的位置。<a id="ref-idm140087952235200"></a> 你有三个主要选择：

<!-- English original
- In a product <a id="ref-idm140087952233648"></a>development team
- In an <a id="ref-idm140087952231152"></a>operations team
- In a horizontal role, consulting across a number of teams
-->

- 在产品 <a id="ref-idm140087952233648"></a> 开发团队中
- 在 <a id="ref-idm140087952231152"></a> 运维团队中
- 在横向角色中，跨多个团队进行咨询

<!-- English original
We recommend that you evaluate the pros and cons of each of these three options after reading this chapter, taking into account:
-->

我们建议你在阅读本章后评估这三个选项中的每一个的优缺点：

<!-- English original
**Your own role and sphere of influence.**
-->

**你自己的角色和影响范围。**

<!-- English original
If you’re able to effectively influence product development team(s), then embedding an SRE in operations or horizontal work can help iron out gnarly production issues early.
-->

如果你能够有效地影响产品开发团队，那么在运营或横向工作中嵌入 SRE 可以帮助及早解决粗糙的生产问题。

<!-- English original
**The immediate challenges that you face.**
-->

**你面临的直接挑战。**

<!-- English original
If the challenges require hands-on work to mitigate a technical problem or business risk, then embedding an SRE in an operations or product team can be advantageous. Doing so removes organizational silos and facilitates easy communication between team members.
-->

如果挑战需要动手工作来缓解技术问题或业务风险，那么在运营或产品团队中嵌入 SRE 可能是有利的。这样做可以消除组织孤岛并促进团队成员之间的轻松沟通。

<!-- English original
**The challenges you expect to face in the next 12 months.**
-->

**你预计在未来 12 个月内将面临的挑战。**

<!-- English original
For example, if you’re focusing on launches, embedding the SRE within a product development team might make sense. If you’re focusing on infrastructure changes, embedding the SRE with an operations team might make more sense.
-->

例如，如果你专注于发布，将 SRE 嵌入到产品开发团队中可能是有意义的。如果你专注于基础设施的变化，将 SRE 嵌入到运维团队中可能会更有意义。

<!-- English original
**Your plan for how you want to change your organization.**
-->

**你希望如何改变你的组织的计划。**

<!-- English original
If you plan to move toward a centralized SRE organization, you might not want to embed SREs in product development teams initially—it might be hard to remove them from these teams later.
-->

如果你计划转向集中式 SRE 组织，你可能不希望最初将 SRE 嵌入到产品开发团队中——以后可能很难将它们从这些团队中删除。

<!-- English original
**The person you have identified as your first SRE.**
-->

**你确定为你的第一个 SRE 的人。**

<!-- English original
Decide where this first SRE would be most productive based upon their background and skills.
-->

根据他们的背景和技能，决定第一个 SRE 最有成效的地方。

<!-- English original
It might make sense to experiment with different models as you figure out which approach works best for you. However, we strongly recommend sticking with one stable and coherent model in the long term; otherwise, the instability will undermine the effectiveness of SRE.
-->

当你确定哪种方法最适合你时，尝试不同的模型可能是有意义的。但是，我们强烈建议长期坚持一种稳定和连贯的模型；否则，不稳定将破坏 SRE 的有效性。

<!-- English original
<a id="ref-bootstrapping_your_first_sre"></a>
-->

<a id="ref-bootstrapping_your_first_sre"></a>

<!-- English original
<a id="sec-6"></a>
-->

<a id="sec-6"></a>

<!-- English original
### Bootstrapping Your First SRE
-->

### 帮助第一位 SRE 工程师起步

<!-- English original
Your first SRE’s initial mission is to get up to speed on the service. <a id="ref-idm140087952215552"></a>In order to have a positive impact, an SRE needs to understand the service’s current problems, its required toil (see [Chapter 6](06-eliminating-toil.md#ref-eliminating_toil)) and the engineering required to keep the system within SLOs. If your organization doesn’t already have SLOs and error budgets as per Principle #1, your first SRE needs to perform the engineering required to design and implement these tools. <a id="ref-idm140087952212944"></a>At this point, our second SRE principle comes into play:
-->

你的第一个 SRE 初始任务是加快服务速度。<a id="ref-idm140087952215552"></a>为了产生积极影响，SRE 需要了解服务当前的问题、所需的琐碎事务（参见 [第 6](06-eliminating-toil.md#ref-eliminating_toil) 章）以及将系统保持在 SLO 中所需的工程。如果你的组织还没有按照原则 1 制定 SLO 和错误预算，那么你的第一个 SRE 需要执行设计和实施这些工具所需的工程。<a id="ref-idm140087952212944"></a>此时，我们的第二个 SRE 原则开始发挥作用：

<!-- English original
> <a id="sec-7"></a>
>
> ### Principle #2
>
> SREs must have time to make tomorrow better than today.
-->

> <a id="sec-7"></a>
>
> ### 原则二
>
> SRE 必须有时间让明天变得比今天更好。

<!-- English original
Without this principle, toil will only increase as service usage increases and the system becomes correspondingly larger and more complex. A healthy balance between operational responsibilities and project work is essential—if toil becomes too burdensome, talented engineers will flee the team. For more guidance on how an SRE team might obtain that balance, see [Chapter 17](17-identifying-and-recovering-from-overload.md#ref-identifying_and_recovering_from_overload).
-->

没有这个原理，琐碎事务只会随着服务使用的增加而增加，系统变得相应更大和更复杂。运营责任和项目工作之间的健康平衡是必不可少的——如果琐碎事务变得过于繁重，有才华的工程师将逃离团队。有关 SRE 团队如何获得平衡的更多指导，请参阅 [第 17](17-identifying-and-recovering-from-overload.md#ref-identifying_and_recovering_from_overload) 章。

<!-- English original
Initial project work might focus on one of the following:
-->

最初的项目工作可能集中在以下其中一项上：

<!-- English original
- Improving monitoring so you can better understand the system when things go wrong.
- Addressing any high-priority actions identified in recent postmortems (see [Chapter 10](10-postmortem-culture-learning-from-failure.md#ref-postmortem_culture_learning_from_failure)).
- Implementing automation to reduce a specific element of toil required to run the service.
-->

- 改进监控，以便你在出现问题时更好地了解系统。
- 解决最近事后复盘中确定的任何高优先级行动（参见 [第 10 章](10-postmortem-culture-learning-from-failure.md#ref-postmortem_culture_learning_from_failure)）。
- 实现自动化以减少运行服务所需的琐碎事务的特定元素。

<!-- English original
<em>It is vital that the SRE has a distinctive role and that their projects benefit the whole team</em>. Look out for signs that the SRE work is not going well:
-->

<em>至关重要的是，SRE 具有独特的作用，他们的项目使整个团队受益</em>。注意 SRE 工作进展不顺利的迹象：

<!-- English original
- Their mix of work is indistinguishable from other engineering work.
- If your first SRE is on a product development team, they are doing more than their fair share of operational work, or they are the only person working on service configuration changes.
- The SLOs are not being taken seriously, and the SRE isn’t making progress in measuring and defending the customer experience.
-->

- 他们的工作组合与其他工程工作没有区别。
- 如果你的第一个 SRE 在产品开发团队中，他们所做的工作量超过了他们的公平份额，或者他们是唯一从事服务配置更改的人。
- SLO 没有得到认真对待，SRE 在衡量和捍卫客户体验方面没有取得进展。

<!-- English original
<a id="ref-distributed_sres"></a>
-->

<a id="ref-distributed_sres"></a>

<!-- English original
<a id="sec-8"></a>
-->

<a id="sec-8"></a>

<!-- English original
### Distributed SREs
-->

### 分散在不同团队中的 SRE 工程师

<!-- English original
If your organization doesn’t have (or doesn’t plan to have) a discrete SRE team (or teams), it’s important to construct a community for distributed SREs.<a id="ref-idm140087952194304"></a><a id="ref-idm140087952196496"></a> This community should advocate the SRE’s distinctive role and drive consistent changes in reliability-focused technology or practices across teams. Without a social grouping, individual SREs may feel very isolated.<a id="ref-idm140087952191840"></a><a id="ref-idm140087952195056"></a>
-->

如果你的组织没有（或不打算拥有）离散的 SRE 团队（或多个团队），那么为分布式 SRE 构建社区非常重要。<a id="ref-idm140087952194304"></a><a id="ref-idm140087952196496"></a> 这个社区应该提倡 SRE 独特的作用，并推动团队之间以可靠性为重点的技术或实践的持续变化。如果没有社交分组，个人 SRE 可能会感到非常孤立。<a id="ref-idm140087952191840"></a><a id="ref-idm140087952195056"></a>

<!-- English original
<a id="ref-your_first_sre_team"></a>
-->

<a id="ref-your_first_sre_team"></a>

<!-- English original
<a id="sec-9"></a>
-->

<a id="sec-9"></a>

<!-- English original
## Your First SRE Team
-->

## 第一个 SRE 团队

<!-- English original
You might start an SRE team in a number of ways.<a id="ref-ix_SREteamlifefirst"></a> Approaches we’ve used at Google, from least to most complex, include:
-->

你可以通过多种方式组建 SRE 团队。<a id="ref-ix_SREteamlifefirst"></a> 我们在 Google 上使用过的从最少到最复杂的方法包括：

<!-- English original
- Creating a new team as part of a major project
- Establishing a horizontal SRE team
- Converting an existing team (for example, an operations team)
-->

- 为大型项目组建新团队
- 建立横向 SRE 团队
- 转换现有团队（例如，运维团队）

<!-- English original
The approach that’s best for your organization is highly situational. A team needs enough SREs to handle the operational tasks required to run the service. Addressing that workload brings us to our <a id="ref-idm140087952182848"></a>third principle:
-->

最适合你的组织的方法是高度情境化的。团队需要足够的 SRE 来处理运行服务所需的操作任务。解决这个工作负荷使我们得以<a id="ref-idm140087952182848"></a>第三个原则：

<!-- English original
> <a id="sec-10"></a>
>
> ### Principle #3
>
> SRE teams have the ability to regulate their workload.
-->

> <a id="sec-10"></a>
>
> ### 原则三
>
> SRE 团队有能力规范他们的工作量。

<!-- English original
Outside of a large SRE organization, a team likely can’t embrace this concept from day one. This principle is open to interpretation and can be difficult to put into practice organizationally. It’s also the most subtle of our three principles, and bears some unpacking. The following sections walk through the stages of building a team, using Tuckman’s performance model and stages of <em>forming</em>, <em>storming</em>, <em>norming</em>, and <em>performing</em>.<sup><a id="ref-ch20fn1-marker"></a>[1](#ref-ch20fn1)</sup>
-->

在大型 SRE 组织之外，一个团队可能从第一天就无法接受这个概念。这一原则是开放的，很难在组织上付诸实践。这也是我们三个原则中最微妙的，并且需要一些拆包。以下部分介绍了组建团队的各个阶段，使用 Tuckman 的性能模型和 <em>forming</em>、<em>storming</em>、<em>norming</em> 和 <em>表演</em>。<sup><a id="ref-ch20fn1-marker"></a>[1](#ref-ch20fn1)</sup>

<!-- English original
<a id="ref-forming"></a>
-->

<a id="ref-forming"></a>

<!-- English original
<a id="sec-11"></a>
-->

<a id="sec-11"></a>

<!-- English original
### Forming
-->

### 组建期

<!-- English original
The team you assemble should have combined experience and expertise that includes the <a id="ref-idm140087952170880"></a>following:
-->

你组装的团队应具备以下<a id="ref-idm140087952170880"></a>以下内容的综合经验和专业知识：

<!-- English original
- Making changes to application software to improve reliability and performance.
- Writing software to:

  - Expedite the detection and mitigation of problems in production.
  - Automate manual processes.
- Establishing and using strong software practices and standards to facilitate long-term maintainability.
- Having a methodical and careful approach to making operational changes: be able to describe why certain practices are reliable.
- Understanding system architecture (distributed systems design and operation).
-->

- 对应用软件进行更改以提高可靠性和性能。
- 编写软件到：

  - 更快地发现生产问题并采取止血措施。
  - 自动化手动流程。
- 建立和使用强大的软件实践和标准，以促进长期可维护性。
- 有一个有条不紊和谨慎的方法来进行操作更改：能够描述为什么某些实践是可靠的。
- 了解系统架构（分布式系统设计和操作）。

<!-- English original
Ideally, your team will be ready to adopt a new way of working, and have a balance of skills and established personal relationships with other teams. If possible, we recommend that you seed the team with internal transfers. This can reduce the time it takes your team to get up and running.
-->

理想情况下，你的团队将准备好采用一种新的工作方式，并在技能和与其他团队建立的人际关系方面保持平衡。如果可能，我们建议你为团队播种内部转移。这可以减少你的团队启动和运行所需的时间。

<!-- English original
<a id="ref-creating_a_new_team_as_part_of_a_major_pr"></a>
-->

<a id="ref-creating_a_new_team_as_part_of_a_major_pr"></a>

<!-- English original
<a id="sec-12"></a>
-->

<a id="sec-12"></a>

<!-- English original
#### Creating a new team as part of a major project
-->

#### 为大型项目组建新团队

<!-- English original
You might create a new SRE team for a major project that is large enough to justify new headcount, and for which reliability and operational capability have been identified as project risks. Examples might include the creation of a new service or a substantial change in your technology (e.g., migration to a public cloud).
-->

你可能会为一个大到足以证明新员工人数的重大项目创建一个新的 SRE 团队，并将可靠性和运营能力确定为项目风险。示例可能包括创建新服务或对你的技术进行重大更改（例如，迁移到公共云）。

<!-- English original
<a id="ref-assembling_a_horizontal_sre_team"></a>
-->

<a id="ref-assembling_a_horizontal_sre_team"></a>

<!-- English original
<a id="sec-13"></a>
-->

<a id="sec-13"></a>

<!-- English original
#### Assembling a horizontal SRE team
-->

#### 组建横向 SRE 团队

<!-- English original
In this approach (well documented in [Chapter 27](http://bit.ly/2kGWVWf) of our first book), a small team of SREs consults across a number of teams. <a id="ref-idm140087952156512"></a>This team might also establish best practices and tools for configuration management, monitoring, and alerting.
-->

在这种方法中（详细记录在我们第一本书的 [第 27](http://bit.ly/2kGWVWf) 章中），一个由 SRE 组成的小团队在多个团队中进行咨询。<a id="ref-idm140087952156512"></a>该团队还可能为配置管理、监控和告警建立最佳实践和工具。

<!-- English original
<a id="ref-converting_a_team_in_place"></a>
-->

<a id="ref-converting_a_team_in_place"></a>

<!-- English original
<a id="sec-14"></a>
-->

<a id="sec-14"></a>

<!-- English original
#### Converting a team in place
-->

#### 将现有团队转型为 SRE 团队

<!-- English original
You might be able to convert an existing team into an SRE team. <a id="ref-idm140087952153152"></a>The existing team likely isn’t a product development team; typical candidates include an operations team or a team responsible for managing a popular open source component that your organization uses heavily. Be careful to avoid renaming a team from “Operations” to “SRE” without first applying SRE practices and principles! If your rebranding effort fails, your organization may be poisoned against the entire concept of SRE in the future.
-->

你可能能够将现有团队转换为 SRE 团队。<a id="ref-idm140087952153152"></a>现有团队可能不是产品开发团队；典型的候选人包括运维团队或负责管理你的组织大量使用的流行开源组件的团队。小心避免在没有首先应用 SRE 实践和原则的情况下将团队从“操作”重命名为“SRE”！如果你的品牌重塑工作失败，你的组织将来可能会对 SRE 的整个概念产生影响。

<!-- English original
<a id="ref-storming"></a>
-->

<a id="ref-storming"></a>

<!-- English original
<a id="sec-15"></a>
-->

<a id="sec-15"></a>

<!-- English original
### Storming
-->

### 磨合期

<!-- English original
Once assembled, the team needs to start working collaboratively: the team members need to work well with each other, and also with other teams.<a id="ref-idm140087952151264"></a>
-->

组装完成后，团队需要开始协作：团队成员需要彼此以及其他团队合作。<a id="ref-idm140087952151264"></a>

<!-- English original
You might employ any number of tactics to promote this type of cohesion. At Google, we’ve had success providing a regular forum for learning and discussing SRE practices and reflecting on how the team is performing. For example, you might hold a regular television lunch, where you show a video from SREcon, or a book club, where you all preread some relevant content and then discuss how you can apply it.
-->

你可以使用任何数量的策略来促进这种类型的凝聚力。在 Google，我们已经成功地提供了一个定期论坛来学习和讨论 SRE 实践，并反思团队的表现。例如，你可能会举办定期的电视午餐，在其中展示来自 Srecon 或读书俱乐部的视频，你都在预读一些相关内容，然后讨论如何应用它。

<!-- English original
During this phase, encourage your new SRE team to stretch themselves. Your new SREs should be comfortable speaking out about SRE practices that don’t fit within your organization, and whether it’s worth making the change so they fit.
-->

在这个阶段，鼓励你的新 SRE 团队自我扩展。你的新 SRE 应该可以轻松地谈论不适合你组织的 SRE 实践，以及是否值得做出改变以使其适合。

<!-- English original
<a id="ref-risks_and_mitigations"></a>
-->

<a id="ref-risks_and_mitigations"></a>

<!-- English original
<a id="sec-16"></a>
-->

<a id="sec-16"></a>

<!-- English original
#### Risks and mitigations
-->

#### 风险及应对措施

<!-- English original
During this nascent phase of the SRE journey, there are a number of ways the team might fail. <a id="ref-idm140087952146384"></a>Next we present some risks and possible mitigation strategies, broken down by how the new team formed. You might use one or more of the mitigation strategies for each risk.
-->

在 SRE 旅程的这个新生阶段，团队可能会通过多种方式失败。<a id="ref-idm140087952146384"></a>接下来，我们提出了一些风险和可能的缓解策略，按新团队的形成方式进行了细分。你可以针对每种风险使用一种或多种缓解策略。

<!-- English original
<a id="ref-new_team_as_part_of_a_major_project"></a>
-->

<a id="ref-new_team_as_part_of_a_major_project"></a>

<!-- English original
<a id="sec-17"></a>
-->

<a id="sec-17"></a>

<!-- English original
##### New team as part of a major project
-->

##### 大型项目中的新团队

<!-- English original
**<dfn>Risks</dfn>**
-->

**<dfn>风险</dfn>**

<!-- English original
The team:
-->

团队：

<!-- English original
- Spreads itself too thin by taking responsibility for too many services at once.

  - A team that is constantly firefighting doesn’t have time to address risk in a more permanent way.
- Becomes too introspective trying to understand SRE principles and how to implement them. As a result, it underdelivers.

  - For example, the team might become consumed with developing the perfect SLO definition, neglecting the needs of the service in the meantime.
- Doesn’t examine its work thoroughly. As a result, service management reverts to previous behaviors.

  - The team is paged 100 times a day. Since the pages don’t indicate that immediate intervention is required, they ignore the pages.
- Abandons SRE principles and practices in order to meet product milestones.

  - Reliability improvements to defend the SLO, such as architectural changes, may never be implemented because they set back development timelines.
- Gets distracted by conflict with existing teams that perceive a loss of influence or power as a result of the new SRE team.
- Does not have the necessary breadth of skills, so delivers only part of the necessary improvements.

  - Without the ability to, for example, program, SREs may be unable to instrument the product to measure reliability.
-->

- 通过一次对太多的服务负责，将自己传播得太薄了。

  - 一个不断进行消防的团队没有时间以更永久的方式应对风险。
- 试图理解 SRE 原则以及如何实施这些原则变得过于内省。结果，它的交付不足。

  - 例如，团队可能会投入到开发完美的 SLO 定义中，同时忽略服务的需求。
- 没有彻底检查它的工作。结果，服务管理恢复到以前的行为。

  - 该团队每天的页数为 100 次。由于值班告警不表明需要立即干预，因此它们忽略了值班告警。
- 放弃 SRE 原则和实践，以满足产品里程碑。

  - 保护 SLO 的可靠性改进（例如架构更改）可能永远不会实施，因为它们会延迟开发时间表。
- 由于新的 SRE 团队的影响，与现有团队的冲突或权力丧失而分心。
- 没有必要的技能广度，因此只提供部分必要的改进。

  - 例如，如果没有能力进行编程，SRE 可能无法对产品进行测量以测量可靠性。

<!-- English original
**<dfn>Mitigations</dfn>**
-->

**<dfn>应对措施</dfn>**

<!-- English original
The team:
-->

团队：

<!-- English original
- Engages initially on a single important service.
- Engages as early as possible on the project, ideally at the design stage.
- Has input into the design, with a particular focus on defining SLOs and analyzing reliability risks inherent in the design.
- Partners with the product development team and works on features specific to reliability and integration with existing operational platforms.
- Is not expected to have operational responsibility on day one. Instead, this responsibility initially sits with the product development team or project team. This may be a significant cultural change that needs support from management.
- Has clear agreement on the conditions that a service must meet to be onboarded by SRE (see [Chapter 32](http://bit.ly/2Lc14wG) of <em>Site Reliability Engineering</em>).
-->

- 最初从事一项重要的服务。
- 尽早参与项目，最好是在设计阶段。
- 对设计有投入，特别关注定义 SLO 和分析设计中固有的可靠性风险。
- 与产品开发团队合作，致力于可靠性，并与现有运营平台集成。
- 预计不会在第一天承担运营责任。相反，这个责任最初由产品开发团队或项目团队负责。这可能是需要管理层支持的重大文化变革。
- 对 SRE 必须满足的服务必须满足的条件有明确的同意（参见 [第 32 章](http://bit.ly/2Lc14wG)，见《<em>站点可靠性工程》</em>）。

<!-- English original
In addition:
-->

另外：

<!-- English original
- If the project involves a migration, the team should have a solid understanding of the current and future environments. If you need to recruit team members externally, consider candidates who have knowledge of software engineering and the future environment.
- Continue to keep the number of new hires to less than a third of the team so that the training effort doesn’t overwhelm existing team members.
-->

- 如果项目涉及迁移，团队应该对当前和未来的环境有深入的了解。如果你需要在外部招募团队成员，请考虑对软件工程和未来环境有了解的候选人。
- 继续将新员工的数量保持在不到三分之一的团队，这样培训工作就不会压倒现有的团队成员。

<!-- English original
<a id="ref-horizontal_sre_team"></a>
-->

<a id="ref-horizontal_sre_team"></a>

<!-- English original
<a id="sec-18"></a>
-->

<a id="sec-18"></a>

<!-- English original
##### Horizontal SRE team
-->

##### 横向 SRE 团队

<!-- English original
**<dfn>Risks</dfn>**
-->

**<dfn>风险</dfn>**

<!-- English original
The team is perceived <a id="ref-idm140087952111312"></a>as a new “gating” organization that does no real work or adds no real value.
-->

该团队被认为 <a id="ref-idm140087952111312"></a> 是一个新的“门控”组织，不做任何真正的工作或没有增加真正的价值。

<!-- English original
**<dfn>Mitigations</dfn>**
-->

**<dfn>应对措施</dfn>**

<!-- English original
The team:
-->

团队：

<!-- English original
- Is seeded with respected engineers who have relevant subject matter expertise.
- Undertakes project work that focuses on delivering tools (for monitoring, alerting, rollouts, best practices, checklists). These tools should have a short-term beneficial impact on at least two other teams.
- Communicates successes and benefits. An SRE team that makes an efficiency breakthrough, automates away toil, or permanently eliminates a source of system unreliability should be celebrated.
- Sees themselves as enablers, not gatekeepers. Focus on solutions, not just problems.
-->

- 接种具有相关主题专业知识的受人尊敬的工程师。
- 承担专注于交付工具（用于监控、告警、发布、最佳实践、清单）的项目工作。这些工具应该对至少其他两个团队产生短期的有益影响。
- 传达成功和好处。一个 SRE 团队能够实现效率突破、自动化琐碎事务或永久消除系统不可靠的来源。
- 将自己视为推动者，而不是看门人。专注于解决方案，而不仅仅是问题。

<!-- English original
<a id="ref-team_converted_in_place"></a>
-->

<a id="ref-team_converted_in_place"></a>

<!-- English original
<a id="sec-19"></a>
-->

<a id="sec-19"></a>

<!-- English original
##### A team converted in place
-->

##### 由原团队直接转型的团队

<!-- English original
**<dfn>Risks</dfn>**
-->

**<dfn>风险</dfn>**

<!-- English original
The team:
-->

团队：

<!-- English original
- Perceives that the conversion process <a id="ref-idm140087952097792"></a>is the start of a slow journey to job losses as automation replaces humans.
- Doesn’t support the change to an SRE team.
- Has no slack capacity they can leverage to change the team’s day-to-day activities.
- Sees no benefit to their day-to-day routine after a few months.
- Works with systems that do not support scripting or automation.
- Doesn’t have the software engineering skills to automate their current workload.
- Doesn’t consistently have the skills needed to evolve toward SRE, or an interest in acquiring the skills.
-->

- 认为转换过程 <a id="ref-idm140087952097792"></a> 是自动化取代人类的缓慢旅程的开始。
- 不支持对 SRE 团队的更改。
- 没有他们可以利用的松弛能力来改变团队的日常活动。
- 几个月后，他们的日常生活没有任何好处。
- 适用于不支持脚本或自动化的系统。
- 不具备自动化其当前工作量的软件工程技能。
- 没有始终如一地具备向 SRE 发展所需的技能，或者对获得技能的兴趣。

<!-- English original
**<dfn>Mitigations</dfn>**
-->

**<dfn>应对措施</dfn>**

<!-- English original
The team:
-->

团队：

<!-- English original
- Secures senior leadership support for the change.
- Renegotiates responsibilities to create the slack needed to effect change.
- Manages communication of the change very carefully.
- Has access to robust personal and technical support throughout the transition.
- Deals with the concern about job losses head on. In a lot of environments, automation eliminates portions of work, but not jobs as a whole; while this might be a step on the path to job losses, it does at least have the virtue of freeing up time to do something better (and more sellable to a future employer) than nonautomated toil.
- Can escape operational overload and have more significant impact. If engineers reduce the volume of toil enough to necessitate a smaller team, then their experience should be highly reusable elsewhere in your organization. If their experience can’t be used internally, it should provide an advantage in seeking work elsewhere.
- Receives training to acquire the skills SREs need. Your product development team can provide product training, while SRE orientation can make use of this book and other external resources.
- Changes how performance is evaluated—the metrics that assess both the team and individuals. The former should be aligned with SLOs and adoption of other SRE practices; the latter should be aligned with evidence of SRE skills.
- Adds an experienced SRE or developer to the team.
- Has the freedom (budget or time) to identify and introduce new open source or cloud-based monitoring and alerting systems to enable automation. Determining whether the existing systems are sufficient should be an early priority.
- Regularly reviews progress internally and with stakeholders.
-->

- 为变革获得高级领导支持。
- 重新谈判职责以创造实现变革所需的松懈。
- 非常仔细地管理变更的沟通。
- 在整个过渡过程中，可以获得强大的个人和技术支持。
- 正面处理对失业的担忧。在很多环境中，自动化会消除部分工作，但不是整个工作；虽然这可能是通往失业道路上的一步，但它至少确实具有腾出时间做比非自动化琐碎事务做得更好（并且更容易出售给未来雇主）的事情的优点。
- 可以逃避操作过载并产生更显着的影响。如果工程师减少了足够多的琐碎事务的数量，需要一个较小的团队，那么他们的经验应该在组织中的其他地方高度可重复使用。如果他们的经验不能在内部使用，它应该在其他地方寻找工作提供优势。
- 接受培训以获得 SRE 所需的技能。你的产品开发团队可以提供产品培训，而 SRE Orientation 可以利用本书和其他外部资源。
- 更改绩效评估的方式——评估团队和个人的指标。前者应与 SLO 和采用其他 SRE 实践保持一致；后者应与 SRE 技能的证据保持一致。
- 将经验丰富的 SRE 或开发人员添加到团队中。
- 有自由（预算或时间）来识别和引入新的开源或基于云的监控和告警系统，以实现自动化。确定现有系统是否充分应该是早期优先事项。
- 定期审查内部和利益相关方的进展情况。

<!-- English original
<a id="ref-norming"></a>
-->

<a id="ref-norming"></a>

<!-- English original
<a id="sec-20"></a>
-->

<a id="sec-20"></a>

<!-- English original
### Norming
-->

### 规范期

<!-- English original
Norming entails working past the issues raised in [“Risks and mitigations”](#ref-risks_and_mitigations) and reaching broad agreement on best practices for the organization’s SRE teams. <a id="ref-idm140087952071568"></a>Teams need to agree on an acceptable level of toil, appropriate alerting thresholds, and important and relevant SRE practices. Teams also need to become self-sufficient at proactively identifying the challenges ahead of the service and setting medium- and long-term goals to improve the service.
-->

规范需要处理 [“风险和缓解”](#ref-risks_and_mitigations) 中提出的问题，并就组织的 SRE 团队的最佳实践达成广泛共识。<a id="ref-idm140087952071568"></a>团队需要就可接受的琐碎事务水平、适当的告警阈值以及重要和相关的 SRE 实践达成一致。团队还需要自给自足地主动识别服务之前的挑战，并设定中长期目标以改进服务。

<!-- English original
Teams should reach the following levels of maturity during the norming phase:
-->

在规范阶段，团队应达到以下成熟度：

<!-- English original
- SLOs and error budgets are in place, and the error budget policy is exercised following significant incidents. Leadership is interested in SLO measurements.
- On-call rotations are established and sustainable (see [Chapter 8](08-on-call.md#ref-on_call)). On-call engineers are compensated for their on-call time. There is sufficient tooling, [documentation](http://bit.ly/2LPgubz),<sup><a id="ref-ch20fn2-marker"></a>[2](#ref-ch20fn2)</sup> and training to support any team member during a significant incident.
- Toil is documented, bounded, and managed. As a result, SREs complete impactful projects that improve reliability and efficiency.
- Postmortem culture is well established. (See [Chapter 10](10-postmortem-culture-learning-from-failure.md#ref-postmortem_culture_learning_from_failure).)
- The team exhibits most of the tenets listed in [Chapter 1](01-how-sre-relates-to-devops.md#ref-sre_relates_devops).
- As the team solves initial issues listed in [“Storming”](#ref-storming), they capture what they learned and prevent repeating problems. The team regularly runs training exercises, such as Wheel of Misfortune or DiRT (Disaster Recovery Testing). (For more information on on-call training, see [Chapter 11](http://bit.ly/2JgUBU7) in our first book and [Chapter 18](18-sre-engagement-model.md#ref-sre_engagement_model) in this book.)
- The product development team benefits from remaining involved in the on-call rotation.
- The team produces regular reports (e.g., quarterly) for their stakeholders that cover the highlights, lowlights, and key metrics of the reporting period.
-->

- SLO 和错误预算到位，错误预算策略是在重大事件后执行的。领导对 SLO 测量感兴趣。
- 呼叫轮值是建立和可持续的（参见 [第 8 章](08-on-call.md#ref-on_call)）。值班工程师的值班时间得到了补偿。有足够的工具、[文档](http://bit.ly/2LPgubz)、<sup><a id="ref-ch20fn2-marker"></a>[2](#ref-ch20fn2)</sup>和培训，以在重大事件中支持任何团队成员。
- 琐碎事务被记录、有边界和管理。因此，SRE 完成了提高可靠性和效率的有影响力的项目。
- 事后复盘文化已经确立。（见 [第 10 章](10-postmortem-culture-learning-from-failure.md#ref-postmortem_culture_learning_from_failure)。）
- 该团队展示了[第 1 章](01-how-sre-relates-to-devops.md#ref-sre_relates_devops)中列出的大部分原则。
- 当团队解决[“风暴”](#ref-storming)中列出的初始问题时，他们捕获了所学知识并防止重复出现的问题。该团队定期进行训练练习，例如不幸或污垢之轮（灾难恢复测试）。（有关值班培训的更多信息，请参阅我们的第一本书中的 [第 11](http://bit.ly/2JgUBU7) 章节和本书中的 [第 18](18-sre-engagement-model.md#ref-sre_engagement_model) 章。）
- 产品开发团队受益于继续参与值班轮值。
- 该团队为其利益相关方提供定期报告（例如季度），涵盖报告期的亮点、低点和关键指标。

<!-- English original
> <a id="ref-transforming_an_existing_team_into_an_sre"></a>
>
> **Transforming an Existing Team into an SRE Team**
>
> <em>by Brian Balser, New York Times</em>
>
> When the <em>New York Times</em> formed its Delivery and Site Reliability Engineering department, we assembled SRE teams<a id="ref-idm140087952048976"></a> from engineers who had SRE-type skills, such as building tooling and operating production systems. Some teams were “greenfield”: they were designed with SRE in mind with respect to talent, vision, and responsibility. Other teams had existed for several years, and had ended up running production architecture due to a combination of skill sets, interests, and chance.
>
> <b>Challenges</b>
>
> One of the existing teams transitioning into SRE was in a very challenging position. Over the years, the team had gained ownership and responsibility for managing configurations, change requests, and operations of a core component of our site-wide architecture. They effectively became a service team supporting all of our product development teams. Their work was driven by tickets and production issues, and they were in a continuous reactive mode. They didn’t have time to make improvements, innovate, or do other higher-value strategic work.
>
> While the team had many great ideas, it was overloaded with toil and a number of high-priority “blocker” service requests that were typically tied to product launches. This model was not sustainable, and the team would need to grow linearly with products to keep up with this support burden. To exacerbate this situation, the small team had a wealth of institutional knowledge that had accumulated over the years. A high volume of interrupts from teams who needed that information compounded the team’s overload, and a [bus factor](http://bit.ly/2LQFqiL) loomed over the team.
>
> <b>Working from First Principles</b>
>
> One guiding principle of our SRE organization is to remove ourselves from the critical path and to empower product development teams with self-service solutions. With that in mind, our goal became clear: invert the responsibility model to enable the product development teams to push their own changes. This strategy would both:
>
> - Speed up delivery.
> - Free SREs from managing configuration churn, allowing them to make real improvements to the system as a whole.
>
> <b>Process Improvement</b>
>
> We improved our processes through several stages of change:
>
> 1. We embedded an SRE in the development team to help relieve pressure.
> 2. To enable product development teams to take ownership of their service configuration in isolation, we broke out each service configuration into a team-based repo.
> 3. We migrated each service from the legacy CI system to our standard Drone CI/CD pipeline. The developer-friendly workflow was completely driven by GitHub events.
> 4. We onboarded each of the product teams to the new tooling and workflow so they could submit their own change requests without being blocked by a service ticket.
>
> While these improvements were a big step forward, we hadn’t yet reached our ideal end state. Reviewing pull requests still often required SRE expertise. To make interrupts for time-consuming reviews more manageable, we scheduled daily office hours. This consistent practice allowed us to batch questions and discussions in a more predictive manner, and also provided a venue for sharing knowledge with teams undergoing onboarding.
>
> <b>End Result and Next Steps</b>
>
> The SRE team is now meeting its initial goal of > 50% project work (versus support-related work). The team still has a wealth of institutional knowledge, but that knowledge is now being propagated more broadly, gradually improving the bus factor and reducing interrupts.
>
> Now that we have breathing room for project work, our next steps are to focus on adding more advanced capabilities such as canary deploys, better test tooling, and observability and resilience features. Doing so will give product development teams more confidence in exercising full autonomy over their service configurations without depending on SREs for change management.
-->

> <a id="ref-transforming_an_existing_team_into_an_sre"></a>
>
> **将现有团队转变为 SRE 团队**
>
> <em>by Brian Balser, New York Times</em>
>
> 当 <em>纽约时报</em> 成立其交付和 SRE 部门时，我们从具有 SRE 类型技能的工程师中组建了 SRE 团队 <a id="ref-idm140087952048976"></a>，例如构建工具和操作生产系统。一些团队是“绿地”：他们的设计考虑到了 SRE 在天赋、愿景和责任方面的考虑。其他团队已经存在了几年，并且由于技能组合、兴趣和机会的组合而最终运行了生产架构。
>
> <b>挑战</b>
>
> 过渡到 SRE 的现有团队之一处于非常具有挑战性的位置。多年来，该团队获得了管理我们整个站点架构核心组件的配置、变更请求和运营的所有权和责任。他们有效地成为了支持我们所有产品开发团队的服务团队。他们的工作是由工单和生产问题驱动的，他们处于连续的反应模式。他们没有时间进行改进、创新或进行其他更高价值的战略工作。
>
> 虽然团队有很多很棒的想法，但它被琐碎事务和一些通常与产品发布相关的高优先级“阻塞器”服务请求超载了。这种模式是不可持续的，团队需要与产品线性增长以跟上这种支持负担。为了加剧这种情况，这个小团队拥有丰富的机构知识，这些年来积累起来。需要这些信息的团队中大量的中断加剧了团队的超载，[总线因素](http://bit.ly/2LQFqiL) 笼罩着团队。
>
> <b>从第一原则工作</b>
>
> 我们 SRE 组织的一项指导原则是将自己从关键路径中移除，并为产品开发团队提供自助服务解决方案。考虑到这一点，我们的目标变得明确：倒置责任模型，使产品开发团队能够推动自己的变革。该策略将同时：
>
> - 加快交货速度。
> - 免于管理配置流失，使他们能够对整个系统进行真正的改进。
>
> <b>过程改进</b>
>
> 我们通过几个变化阶段改进了我们的流程：
>
> 1. 我们在开发团队中嵌入了一个 SRE，以帮助缓解压力。
> 2. 为了使产品开发团队能够单独获取其服务配置的所有权，我们将每个服务配置分解为基于团队的存储库。
> 3. 我们将每项服务从传统 CI 系统迁移到我们的标准无人机 CI/CD 流水线。开发人员友好的工作流程完全由 GitHub 事件驱动。
> 4. 我们将每个产品团队都加入了新的工具和工作流程，这样他们就可以提交自己的变更请求，而不会被服务工单阻止。
>
> 虽然这些改进是向前迈出的一大步，但我们还没有达到理想的最终状态。审查拉取请求仍然经常需要 SRE 专业知识。为了使耗时的评论中断更易于管理，我们安排了每天的办公时间。这种一致的做法使我们能够以更具预测性的方式批量提问和讨论，并为与接受入职的团队提供了分享知识的场所。
>
> <b>最终结果和后续步骤</b>
>
> SRE 团队现在正在实现其初始目标 > 50% 的项目工作（与支持相关的工作）。该团队仍然拥有丰富的机构知识，但这种知识现在正在更广泛地传播，逐渐改善总线因素并减少中断。
>
> 现在我们为项目工作提供了喘息的空间，我们的下一步是专注于添加更高级的功能，例如金丝雀部署、更好的测试工具以及可观测性和韧性功能。这样做将使产品开发团队更有信心在不依赖 SRE 进行变更管理的情况下对服务配置行使完全自主权。

<!-- English original
Establishing a healthy relationship with your product development team forms the basis of many of these mitigation strategies. Teams should plan work together per your organization’s planning cycle.
-->

与你的产品开发团队建立健康的关系构成了许多这些缓解策略的基础。团队应根据你组织的计划周期一起计划工作。

<!-- English original
Before moving on to the next step: pause, celebrate this success, and write a retrospective that covers your journey so far.
-->

在继续下一步之前：停下来，庆祝这一成功，并写一篇回顾展，涵盖你迄今为止的旅程。

<!-- English original
<a id="ref-performing"></a>
-->

<a id="ref-performing"></a>

<!-- English original
<a id="sec-21"></a>
-->

<a id="sec-21"></a>

<!-- English original
### Performing
-->

### 高效期

<!-- English original
The SRE team’s experience with production and work up to this point should have earned the respect and attention<a id="ref-idm140087952028128"></a> of the wider organization, and laid the foundation for strategically moving forward. In the final stage of Tuckman’s performance model, performing, you should expect to:
-->

SRE 团队在生产和工作方面的经验应该赢得了更广泛的组织的尊重和关注<a id="ref-idm140087952028128"></a>，并为战略性地向前发展奠定了基础。在塔克曼的表演模型的最后阶段，表演，你应该期望：

<!-- English original
**Partner on all architecture design and change.**
-->

**所有建筑设计和变革的合作伙伴。**

<!-- English original
From the initial design phase onward, SRE should define the patterns for how software is built and structured for reliability.
-->

从最初的设计阶段开始，SRE 应该定义软件如何构建和结构化的模式，以确保可靠性。

<!-- English original
**Have complete workload self-determination.**
-->

**有完整的工作量自决。**

<!-- English original
Teams should <a id="ref-idm140087952034272"></a>consistently apply Principle 3 with a view toward the holistic health of the system.
-->

团队应 <a id="ref-idm140087952034272"></a> 一致地应用原则 3，以实现系统的整体健康状况。

<!-- English original
<a id="ref-partnering_on_architecture"></a>
-->

<a id="ref-partnering_on_architecture"></a>

<!-- English original
<a id="sec-22"></a>
-->

<a id="sec-22"></a>

<!-- English original
#### Partnering on architecture
-->

#### 共同设计架构

<!-- English original
The product development team should start to reach out to its partner SRE team for advice on all significant service changes.<a id="ref-idm140087952021936"></a> The SRE team now has the opportunity to have some of its greatest impact.<a id="ref-idm140087952018752"></a>
-->

产品开发团队应开始与其合作伙伴 SRE 团队联系，就所有重大服务变化提供建议。<a id="ref-idm140087952021936"></a> SRE 团队现在有机会产生一些最大的影响。<a id="ref-idm140087952018752"></a>

<!-- English original
For example, the SRE team might provide early input into the design of new service architecture to reduce the likelihood of high-cost reengineering at a later date. The product development and SRE teams can acknowledge their differences in perspective on architectural decisions to arrive at a good design process. A successful engagement can add value through:
-->

例如，SRE 团队可能会为新服务架构的设计提供早期投入，以减少以后高成本再造的可能性。产品开发和 SRE 团队可以承认他们在架构决策方面的差异，以达到良好的设计过程。成功的参与可以通过以下方式增加价值：

<!-- English original
- Improved reliability, scalability, and operability
- Better reuse of existing patterns
- Simpler migration (if required)
-->

- 提高了可靠性、可扩展性和可操作性
- 更好地重用现有模式
- 更简单的迁移（如果需要）

<!-- English original
<a id="ref-self_regulating_workload"></a>
-->

<a id="ref-self_regulating_workload"></a>

<!-- English original
<a id="sec-23"></a>
-->

<a id="sec-23"></a>

<!-- English original
#### Self-regulating workload
-->

#### 自主调节工作负荷

<!-- English original
Whereas architectural partnerships should emerge somewhat organically over time, an SRE team must clearly assert Principle #3 to its partners. <a id="ref-idm140087952013360"></a><a id="ref-idm140087952012384"></a>Doing so requires strong team leadership and clear, upfront commitment from senior management. The ability to regulate its own workload secures the SRE team’s position as an engineering team that works on the organization’s most important services, equal to its product development team peers.
-->

随着时间的推移，建筑伙伴关系应该在某种程度上有机地出现，但 SRE 团队必须清楚地向其合作伙伴断言 #3 原则。<a id="ref-idm140087952013360"></a><a id="ref-idm140087952012384"></a>这样做需要强大的团队领导能力和高级管理层的明确、前期的承诺。管理自己的工作负载的能力确保了 SRE 团队作为工程团队的地位，该团队致力于组织最重要的服务，与产品开发团队的同行相同。

<!-- English original
In practice, how an SRE team goes about determining its own workload depends on the teams with which SREs interface. At Google, SRE teams most commonly interact with a distinct product development team. In this case, the relationship has the following characteristics:
-->

在实践中，SRE 团队如何确定自己的工作负载取决于 SRE 接口的团队。在 Google，SRE 团队最常与不同的产品开发团队进行交互。在这种情况下，这种关系具有以下特征：

<!-- English original
- An SRE team chooses if and when to onboard a service (see [Chapter 32](http://bit.ly/2Lc14wG) of <em>Site Reliability Engineering</em>).
- In the event of operational overload, the team can reduce toil by:

  - Reducing the SLO
  - Transferring operational work to another team (e.g., a product development team)
- If it becomes impossible to operate a service at SLO within agreed toil constraints, the SRE team can hand back the service to the product development team.
- SRE engagement is not perpetual—it feeds itself by solving problems at scale and improving the reliability of services. If an SRE team has solved all such problems for a service, you need to either:

  - Intentionally consider what other reliability challenges the SRE team needs to tackle.
  - Make an intentional decision to hand back the service to the product development team.

  Otherwise, your team risks attrition as SREs move on to more interesting opportunities. The slow bleed from attrition can put production at risk.
-->

- SRE 团队选择是否以及何时加入服务（参见 [第 32 章](http://bit.ly/2Lc14wG)，见《<em>站点可靠性工程》</em>）。
- 在操作过载的情况下，团队可以通过以下方式减少琐碎事务：

  - 减少 SLO
  - 将运维工作转移到另一个团队（例如，产品开发团队）
- 如果在商定的琐碎事务限制下无法在 SLO 运营服务，SRE 团队可以将服务交还给产品开发团队。
- SRE 的参与不是永久性的——它通过大规模解决问题和提高服务的可靠性来养活自己。如果 SRE 团队已经为某项服务解决了所有此类问题，你需要：

  - 有意考虑 SRE 团队需要解决的其他可靠性挑战。
  - 有意识地决定将服务交还给产品开发团队。

  否则，随着 SRE 继续寻找更有趣的机会，你的团队会冒着减员的风险。减缓的缓慢流血可能会使生产面临风险。

<!-- English original
Not all SRE teams have partner product development teams. <a id="ref-idm140087951996432"></a>Some SRE teams are also responsible for developing the systems they run. Some SRE teams package third-party software, hardware, or services (e.g., open source packages, network equipment, something-as-a-service), and turn those assets into internal services. In this case, you don’t have the option to transfer work back to another team. Instead, consider the following tactics:
-->

并非所有 SRE 团队都有合作伙伴产品开发团队。<a id="ref-idm140087951996432"></a>一些 SRE 团队还负责开发他们运行的系统。一些 SRE 团队打包第三方软件、硬件或服务（例如，开源软件包、网络设备、服务），并将这些资产转化为内部服务。在这种情况下，你无法将工作转移回另一个团队。相反，请考虑以下策略：

<!-- English original
- If the service does not conform to its SLO, stop feature-related project work in favor of reliability-focused project work.
- If it becomes impossible to operate a service at SLO within agreed toil constraints, reduce your SLOs—unless management provides more capacity (people or infrastructure) to deal with the situation.<a id="ref-idm140087951990528"></a>
-->

- 如果服务不符合其 SLO，请停止与功能相关的项目工作，而支持以可靠性为重点的项目工作。
- 如果在商定的琐碎事务限制下无法在 SLO 运营服务，请减少你的 SLO——除非管理提供更多的能力（人员或基础设施）来处理这种情况。<a id="ref-idm140087951990528"></a>

<!-- English original
<a id="ref-making_more_sre_teams"></a>
-->

<a id="ref-making_more_sre_teams"></a>

<!-- English original
<a id="sec-24"></a>
-->

<a id="sec-24"></a>

<!-- English original
## Making More SRE Teams
-->

## 组建更多 SRE 团队

<!-- English original
Once your first SRE team is up and running, you may want to form an additional SRE team. <a id="ref-ix_SREteamlifemore"></a>You might do so for one of the following reasons:
-->

一旦你的第一个 SRE 团队启动并运行，你可能需要组建一个额外的 SRE 团队。<a id="ref-ix_SREteamlifemore"></a>你可能出于以下原因之一这样做：

<!-- English original
**<dfn>Service complexity</dfn>**
-->

**<dfn>服务复杂性</dfn>**

<!-- English original
As a service gains users and features, it becomes more complex and harder for a single SRE team to support effectively. You might want to split the team into subteams that specialize in parts of the service.
-->

随着服务获得用户和功能，单个 SRE 团队更难有效地支持它。你可能希望将团队分成专门从事部分服务的子团队。

<!-- English original
**<dfn>SRE rollout</dfn>**
-->

**<dfn>SRE 发布</dfn>**

<!-- English original
If your first SRE team has been successful and made a clear difference, there may be an organizational interest in adopting this approach across more services.
-->

如果你的第一个 SRE 团队取得了成功并产生了明显的影响，那么在更多服务中采用这种方法可能会产生组织利益。

<!-- English original
**<dfn>Geographically split</dfn>**
-->

**<dfn>地理上分裂</dfn>**

<!-- English original
You want to split the team into two halves in different time zones and move to 12-hour on-call shifts.
-->

你想将团队分成不同时区的两半，然后移动到 12 小时的随叫班次。

<!-- English original
When you’re creating a new SRE team, we recommend that you do the following:
-->

当你创建新的 SRE 团队时，我们建议你执行以下操作：

<!-- English original
- Read any postmortems written after other teams were established. Identify and repeat what went well and fix and explore alternatives for things that didn’t go well.
- Seed the new team with SREs from the existing team—some of your best SREs and highest-potential SREs who can rise to the challenge. In our experience, finding qualified SRE candidates is difficult, so growing a team quickly with new hires often isn’t realistic.
- Standardize the framework for establishing teams and onboarding services (see [Chapter 18](18-sre-engagement-model.md#ref-sre_engagement_model)).
- Make changes to the on-call responsibilities slowly. For example:

  - To avoid a sudden loss of skilled on-call engineers, keep team members on-call for their previous team’s systems for a transitional period.
  - After the teams split, wait three to six months to split the on-call rotations.
-->

- 阅读其他团队建立后所写的任何事后复盘。识别并重复进行的顺利，修复和探索不顺利的替代方案。
- 从现有团队中使用 SRE 为新团队播种 - 一些可以迎接挑战的最佳 SRE 和最高潜力 SRE。根据我们的经验，找到合格的 SRE 候选人很困难，因此在新员工中快速培养团队通常是不现实的。
- 标准化建立团队和入职服务的框架（参见 [第 18 章](18-sre-engagement-model.md#ref-sre_engagement_model)）。
- 慢慢改变值班职责。例如：

  - 为避免熟练的值班工程师突然流失，请让团队成员在过渡时期内为他们以前的团队系统值班。
  - 球队分手后，等待三到六个月的时间来拆分值班轮值。

<!-- English original
<a id="ref-service_complexity"></a>
-->

<a id="ref-service_complexity"></a>

<!-- English original
<a id="sec-25"></a>
-->

<a id="sec-25"></a>

<!-- English original
### Service Complexity
-->

### 服务复杂度

<!-- English original
<a id="ref-where_to_split"></a>
-->

<a id="ref-where_to_split"></a>

<!-- English original
<a id="sec-26"></a>
-->

<a id="sec-26"></a>

<!-- English original
#### Where to split
-->

#### 从哪里拆分

<!-- English original
If a service becomes too complex for a single team to manage, there are a number of ways to split the work.<a id="ref-idm140087951971504"></a> Consider the<a id="ref-idm140087951970640"></a> following options to simplify the cognitive load on team members:
-->

如果一个服务变得太复杂，单个团队无法管理，有多种方法可以拆分工作。<a id="ref-idm140087951971504"></a> 考虑以下<a id="ref-idm140087951970640"></a>选项，以简化团队成员的认知负荷：

<!-- English original
**<dfn>Architectural splits</dfn>**
-->

**<dfn>建筑拆分</dfn>**

<!-- English original
For example, compute, storage, and network; frontend and backend; frontend and database; client and server; frontend and pipelines.
-->

例如，计算、存储和网络；前端和后端；前端和数据库；客户端和服务器；前端和流水线。

<!-- English original
**<dfn>Language splits</dfn>**
-->

**<dfn>语言分裂</dfn>**

<!-- English original
SRE principles are not dependent on programming languages. However, if your SREs are deeply involved in your source code, there may be some benefit in a split along these lines.
-->

SRE 原理不依赖于编程语言。但是，如果你的 SRE 深深地参与到你的源代码中，那么沿着这些思路进行拆分可能会带来一些好处。

<!-- English original
**<dfn>Location splits</dfn>**
-->

**<dfn>位置拆分</dfn>**

<!-- English original
If your organization’s engineering spans multiple offices, you might want to align SRE team placement with application development.
-->

如果你的组织的工程跨越多个办公室，你可能希望将 SRE 团队安置与应用程序开发保持一致。

<!-- English original
<a id="ref-pitfalls"></a>
-->

<a id="ref-pitfalls"></a>

<!-- English original
<a id="sec-27"></a>
-->

<a id="sec-27"></a>

<!-- English original
#### Pitfalls
-->

#### 常见陷阱

<!-- English original
When a team splits, sometimes none of the new teams pick up responsibility for a component owned by the original team.<a id="ref-idm140087951963120"></a> To mitigate this risk, you can:
-->

当一个团队分裂时，有时新团队没有一个新团队负责原始团队拥有的组件。<a id="ref-idm140087951963120"></a> 为了降低这种风险，你可以：

<!-- English original
- Designate one team as responsible for everything not covered in the second team’s charter.
- Appoint a senior SRE to an overarching technical lead role across both teams.
-->

- 指定一个团队对第二团队章程未涵盖的所有内容负责。
- 任命一名高级 SRE 担任两支球队的总体技术领导角色。

<!-- English original
<a id="ref-sre_rollout"></a>
-->

<a id="ref-sre_rollout"></a>

<!-- English original
<a id="sec-28"></a>
-->

<a id="sec-28"></a>

<!-- English original
### SRE Rollout
-->

### 推广 SRE

<!-- English original
If your initial SRE team(s) are successful, your organization may want more of them. We recommend <a id="ref-idm140087951954192"></a>carefully prioritizing <a id="ref-idm140087951955456"></a>the services that receive SRE support. Consider the following points:
-->

如果你最初的 SRE 团队成功，你的组织可能会想要更多。我们建议 <a id="ref-idm140087951954192"></a> 仔细优先考虑 <a id="ref-idm140087951955456"></a> 获得 SRE 支持的服务。考虑以下几点：

<!-- English original
- Prioritize services for which reliability has a high financial or reputational impact. The higher the impact, the higher the priority.
- Define the minimal viable set of services that need to be up in order for the product to function. Prioritize those services and make sure that other services degrade gracefully.
- A service should not be a priority for SRE simply because it’s unreliable. SRE should be applied tactically where it is most relevant for the business. You also don’t want to allow your developers to ignore reliability until after SREs are engaged.
-->

- 优先考虑可靠性对财务或声誉影响很大的服务。影响越大，优先级越高。
- 定义为了使产品运行而需要启动的最小可行服务集。优先考虑这些服务，并确保其他服务优雅地降级。
- 服务不应该仅仅因为它不可靠而成为 SRE 的优先事项。SRE 应在与业务最相关的地方应用。你也不希望让你的开发人员在 SRE 参与之前忽略可靠性。

<!-- English original
<a id="ref-geographical_splits"></a>
-->

<a id="ref-geographical_splits"></a>

<!-- English original
<a id="sec-29"></a>
-->

<a id="sec-29"></a>

<!-- English original
### Geographical Splits
-->

### 按地域拆分

<!-- English original
As described in [Chapter 11](http://bit.ly/2JgUBU7) of our first book, Google commonly staffs sister SRE teams on different continents. <a id="ref-idm140087951945360"></a>We do this for a number of reasons:
-->

正如我们第一本书的 [第 11](http://bit.ly/2JgUBU7) 章所述，Google 通常为不同大陆的姐妹 SRE 团队提供服务。<a id="ref-idm140087951945360"></a>我们这样做的原因有很多：

<!-- English original
**<dfn>Service reliability</dfn>**
-->

**<dfn>服务可靠性</dfn>**

<!-- English original
If a major incident (e.g., natural disaster) prevents one team from operating, the other team can continue to support a service.
-->

如果重大事件（例如，自然灾害）阻止一个团队运营，另一支团队可以继续支持一项服务。

<!-- English original
**<dfn>On-call stress</dfn>**
-->

**<dfn>呼叫压力</dfn>**

<!-- English original
Splitting the pager rotation into 12-hour shifts allows proper breaks for on-call engineers.
-->

将值班告警旋转分成 12 小时的班次可以为值班工程师提供适当的中断。

<!-- English original
**<dfn>Recruiting and retaining talent</dfn>**
-->

**<dfn>招聘和留住人才</dfn>**

<!-- English original
An on-call shift that overlaps the normal working day broadens the base of engineers that we can recruit into SRE roles, and underlines the engineering part of our role.
-->

与正常工作日重叠的值班转移扩大了我们可以招募到 SRE 角色的工程师基础，并强调了我们角色的工程部分。

<!-- English original
**<dfn>Production maturity</dfn>**
-->

**<dfn>生产成熟度</dfn>**

<!-- English original
Splitting service responsibility across two offices tends to lead to an improvement in maturity as the need for documentation, training, and standardization become more important.
-->

随着对文档、培训和标准化的需求变得越来越重要，在两个办公室中分裂服务责任往往会导致成熟度的提高。

<!-- English original
If your organization is lucky enough to already have engineering teams on multiple continents, we recommend staffing multisite SRE teams. It’s possible to have an SRE team in a different office than the development team, but in our experience, colocation provides benefits in the form of a healthy and robust interteam dialog. Otherwise, it’s harder for SREs to understand how the services evolve or how the technical infrastructure is used, and it’s harder for product developers to be optimistic about infrastructure improvements.
-->

如果你的组织有幸已经在多个大陆拥有工程团队，我们建议为多站点 SRE 团队配备人员。可以在与开发团队不同的办公室中拥有一个 SRE 团队，但根据我们的经验，托管以健康和强大的团队间对话的形式提供了好处。否则，SRE 更难了解服务的发展方式或技术基础设施的使用方式，产品开发人员更难对基础设施改进持乐观态度。

<!-- English original
<a id="ref-placement_how_many_time_zones_apart_shoul"></a>
-->

<a id="ref-placement_how_many_time_zones_apart_shoul"></a>

<!-- English original
<a id="sec-30"></a>
-->

<a id="sec-30"></a>

<!-- English original
#### Placement: How many time zones apart should the teams be?
-->

#### 选址：团队之间相隔几个时区合适？

<!-- English original
Assuming you have some choice, time zone separation is an important consideration in deciding where to locate the two teams.<a id="ref-idm140087951935216"></a> Unfortunately, the objectives are mutually exclusive:
-->

假设你有一些选择，时区分离是决定将两个团队定位在哪里的重要考虑因素。<a id="ref-idm140087951935216"></a> 不幸的是，目标是相互排斥的：

<!-- English original
- Minimizing the number of hours that on-callers have to work outside of normal office hours
- Maximizing the overlap time when both teams are online so that they can interact with each other regularly
-->

- 最大限度地减少通话者必须在正常办公时间之外工作的小时数
- 最大化两个团队在线时的重叠时间，以便他们可以定期相互交互

<!-- English original
The situation is complicated by Daylight Saving Time.
-->

夏令时情况复杂。

<!-- English original
In our experience, staffing teams in time zones that are six to eight hours apart works well and avoids 12 a.m. to 6 a.m. on-call shifts. You can use online resources like [<em>https://www.timeanddate.com/worldclock/meeting.html</em>](https://www.timeanddate.com/worldclock/meeting.html) to visualize time zone overlaps for various locations.
-->

根据我们的经验，在相隔 6 到 8 小时的时区人员配备团队运作良好，避免了上午 12 点至早上 6 点的随叫轮班。你可以使用 [<em>https://www.timeanddate.com/worldclock/meeting.html</em>](https://www.timeanddate.com/worldclock/meeting.html) 等在线资源来可视化不同位置的时区重叠。

<!-- English original
<a id="ref-people_and_projects_seeding_the_team"></a>
-->

<a id="ref-people_and_projects_seeding_the_team"></a>

<!-- English original
<a id="sec-31"></a>
-->

<a id="sec-31"></a>

<!-- English original
#### People and projects: Seeding the team
-->

#### 人员与项目：为团队配备骨干

<!-- English original
When you split a team geographically, the first SRE team in a new office will set the norms for future SRE teams.<a id="ref-idm140087951929632"></a> Your likelihood of success will be much higher if you can identify one or more SREs who are willing to relocate from the original site on a temporary or long-term basis to establish SRE practices and recruit and train the new team. The new team should also undertake a high-value project that fosters collaboration within the team and requires interaction with their sister team.
-->

当你在地理上拆分团队时，新办公室中的第一支 SRE 团队将为未来的 SRE 团队设定规范。<a id="ref-idm140087951929632"></a> 如果你能够确定一个或多个愿意暂时或长期从原始站点搬迁以建立 SRE 实践并招募和培训新团队的 SRE，你的成功可能性会更高。新团队还应该承担一个高价值的项目，促进团队内部的协作，并需要与他们的姐妹团队进行互动。

<!-- English original
<a id="ref-parity_distributing_work_between_offices"></a>
-->

<a id="ref-parity_distributing_work_between_offices"></a>

<!-- English original
<a id="sec-32"></a>
-->

<a id="sec-32"></a>

<!-- English original
#### Parity: Distributing Work Between Offices and Avoiding a “Night Shift”
-->

#### 公平分工：在各地办公室之间分配工作，避免一方总值夜班

<!-- English original
Often, one of two sister SRE teams is colocated (or at least in the same time zone) with the product <a id="ref-idm140087951922704"></a>development team (we’ll call this “Office 1”). If this is the case, be vigilant to ensure that the team that is not colocated (“Office 2”) doesn’t become a night shift that has little contact with the product development team, takes more than its fair share of toil, or is assigned only the less interesting or impactful projects.
-->

通常，两个姐妹 SRE 团队之一与产品 <a id="ref-idm140087951922704"></a> 开发团队（我们将其称为“Office 1”）并置（或至少在同一时区）。如果是这种情况，请保持警惕，以确保未被托管的团队（“Office 2”）不会成为与产品开发团队几乎没有联系的夜班，需要超过其公平份额的琐碎事务，或者只分配不那么有趣或有影响力的团队项目。

<!-- English original
The workloads of the<a id="ref-idm140087951923536"></a> two offices will have some natural differences:
-->

<a id="ref-idm140087951923536"></a> 两个办事处的工作量将有一些自然的差异：

<!-- English original
- Your service likely has a daily peak, and one office will be on-call during that peak. As a result, the on-call experience of the two sites will differ.
- Your development process will produce new releases with a particular cadence. One office will likely take more of the burden associated with rollouts and rollbacks.
- Office 1 is more likely to be interrupted during their working day by questions from the product development team.
- It’s easier for Office 1 to undertake project work associated with major releases. Conversely, it’s easier for Office 2 to undertake project work decoupled from immediate product goals.
-->

- 你的服务可能有一个每日高峰，在那个高峰期间将有一个办公室。因此，这两个站点的值班体验会有所不同。
- 你的开发过程将产生具有特定节奏的新版本。一家办公室可能会承担与发布和回滚相关的更多负担。
- Office 1 更有可能在工作日中被产品开发团队的问题打断。
- Office 1 更容易进行与主要版本相关的项目工作。相反，Office 2 更容易进行与直接产品目标分离的项目工作。

<!-- English original
You can help maintain balance by using the following practices:
-->

你可以通过使用以下实践来帮助保持平衡：

<!-- English original
- Balance the on-call load between offices. <a id="ref-idm140087951912096"></a>Designate a higher percentage of tickets to the office that fields the lower percentage of pages.
- Associate development areas with SRE teams in a particular office. This could be short term (e.g., according to project) or longer term (e.g., according to service). Otherwise, the product development team will likely lean on Office 1, and not effectively engage with SREs in Office 2.
- Assign a higher percentage of internal service improvement projects (that are likely to require less involvement with the product development team) to Office 2.
- Spread the most interesting and impactful projects fairly between the two offices.
- Maintain a similar team size and seniority mix between the two offices.
- Split projects across the two sites to deliberately foster interoffice interactions between SREs. While running a major project from a single office might gain some efficiencies, splitting projects across the two sites both helps spread knowledge and builds trust between offices.
- Allow engineers to travel to the other office regularly. This enables creating better rapport and, hence, willingness to do work for the other side.
-->

- 平衡办公室之间的呼叫负载。<a id="ref-idm140087951912096"></a>指定较高比例的工单，以显示较低百分比的值班告警。
- 将开发领域与特定办公室中的 SRE 团队联系起来。这可以是短期（例如，根据项目）或长期（例如，根据服务）。否则，产品开发团队可能会依赖 Office 1，而不会在 Office 2 中有效地与 SRE 互动。
- 将更高比例的内部服务改进项目（可能需要较少的产品开发团队的参与）分配给 Office 2。
- 在两个办公室之间公平地传播最有趣和最具影响力的项目。
- 在两个办公室之间保持相似的团队规模和资历组合。
- 在两个站点之间拆分项目，以故意促进 SRE 之间的办公室间交互。虽然在单个办公室中运行一个重大项目可能会提高一些效率，但在两个站点之间拆分项目既有助于传播知识，也有助于在办公室之间建立信任。
- 允许工程师定期前往另一个办公室。这可以创造更好的融洽关系，因此，愿意为另一方工作。

<!-- English original
<a id="ref-placement_what_about_having_three_shiftsq"></a>
-->

<a id="ref-placement_what_about_having_three_shiftsq"></a>

<!-- English original
<a id="sec-33"></a>
-->

<a id="sec-33"></a>

<!-- English original
#### Placement: What about having three shifts?
-->

#### 选址：能否采用三班制？

<!-- English original
Our attempts at splitting SRE teams across three sites <a id="ref-idm140087951903408"></a>resulted in various issues:
-->

我们尝试在三个站点上拆分 SRE 团队 <a id="ref-idm140087951903408"></a> 导致了各种问题：

<!-- English original
- It is impossible to have an interoffice production meeting that all SREs can attend (see [Chapter 31](http://bit.ly/2sqRwad) of our first book).
- It is harder to ensure parity of knowledge, capability, and operational response across three offices.
- If all on-call duties take place only during office hours, there’s less of an incentive to automate low-level toil and low-value pages. Being the hero that fixes easy problems is fun during office hours. But if it has some amount of personal cost, the motivation to make sure it never happens again is sharp and immediate.
-->

- 不可能召开所有 SRE 都可以参加的办公室间生产会议（参见我们第一本书的 [第 31 章](http://bit.ly/2sqRwad)）。
- 更难确保三个办事处的知识、能力和运营响应相等。
- 如果所有值班职责仅在办公时间进行，那么自动化低级琐碎事务和低价值值班告警的动力就更少了。成为解决简单问题的英雄在办公时间很有趣。但如果它有一定数量的个人成本，那么确保它永远不会再发生的动机是尖锐和直接的。

<!-- English original
<a id="ref-timing_should_both_halves_of_the_team_sta"></a>
-->

<a id="ref-timing_should_both_halves_of_the_team_sta"></a>

<!-- English original
<a id="sec-34"></a>
-->

<a id="sec-34"></a>

<!-- English original
#### Timing: Should both halves of the team start at the same time?
-->

#### 时机：两地团队是否应同时起步？

<!-- English original
You might spin <a id="ref-idm140087951894944"></a>up sister teams using any of the following models:
-->

你可以使用以下任何模型旋转 <a id="ref-idm140087951894944"></a>Up Sister Teams：

<!-- English original
- Both halves start at the same time.
- Set up the site that is colocated with the product development team first. This allows SREs to get involved earlier in the product lifecycle.
- Set up the site that is <em>not</em> colocated with the product development team first or, if a service has been in production for some time, the SRE team and the product development team can share the pager.
- Start making changes according to where the right people are at the right time.
-->

- 两半同时开始。
- 先设置与产品开发团队同位于的站点。这使得 SRE 能够更早地参与产品生命周期。
- 设置<em>NOT</em>的站点首先与产品开发团队同在，或者如果某项服务已经投入生产一段时间，SRE 团队和产品开发团队可以共享值班告警。
- 开始根据合适的人在正确的时间进行更改。

<!-- English original
<a id="ref-finance_travel_budget"></a>
-->

<a id="ref-finance_travel_budget"></a>

<!-- English original
<a id="sec-35"></a>
-->

<a id="sec-35"></a>

<!-- English original
#### Finance: Travel budget
-->

#### 经费：差旅预算

<!-- English original
It is very important to create opportunities for high-quality interactions between the two halves of the team.<a id="ref-idm140087951886320"></a> Despite the effectiveness of video conferencing for day-to-day meetings, we’ve found that regular face-to-face interactions go a long way toward facilitating healthy relationships and trust. We recommend that:
-->

在团队的两半之间创造高质量互动的机会非常重要。<a id="ref-idm140087951886320"></a> 尽管视频会议在日常会议中具有有效性，但我们发现定期的面对面互动对于促进健康的人际关系和信任大有帮助。我们建议：

<!-- English original
- Every SRE, product development manager, and technical lead in Site 1 visit Site 2 annually (at a minimum), and vice versa.
- Every SRE in a management or technical leadership role at Site 1 visit Site 2 at least twice a year, and vice versa.
- All SREs convene at least once a year.
-->

- STEE 1 的每个 SRE、产品开发经理和技术负责人每年（至少）访问站点 2（至少），反之亦然。
- 每个 SRE 在站点 1 中担任管理或技术领导角色访问站点 2 每年至少两次，反之亦然。
- 所有 SRE 每年至少召集一次。

<!-- English original
<a id="ref-leadership_joint_ownership_of_a_service"></a>
-->

<a id="ref-leadership_joint_ownership_of_a_service"></a>

<!-- English original
<a id="sec-36"></a>
-->

<a id="sec-36"></a>

<!-- English original
#### Leadership: Joint ownership of a service
-->

#### 领导职责：共同负责一项服务

<!-- English original
If you have multiple SRE sites, you likely <a id="ref-idm140087951877888"></a>have decision<a id="ref-idm140087951879184"></a> makers in each office. These<a id="ref-idm140087951875680"></a> parties should meet regularly face-to-face and by video conference. Only by establishing a strong personal relationship can they:
-->

如果你有多个 SRE 站点，你可能 <a id="ref-idm140087951877888"></a> 在每个办公室都有决策 <a id="ref-idm140087951879184"></a> 制造商。这些<a id="ref-idm140087951875680"></a> 各方应定期面对面和视频会议。只有建立牢固的个人关系，他们才能：

<!-- English original
- Debate solutions to challenges that the team faces.
- Resolve differences of opinion and agree on a joint path forward.
- Advocate on behalf of each other’s team (to prevent an “us versus them” mentality).
- Support the health of each other’s team.<a id="ref-idm140087951868448"></a>
-->

- 讨论团队面临的挑战的解决方案。
- 解决意见分歧，并就共同的前进道路达成一致。
- 代表彼此的团队进行倡导（以防止“我们与他们”的心态）。
- 支持彼此团队的健康。<a id="ref-idm140087951868448"></a>

<!-- English original
<a id="ref-suggested_practices_for_running_many_team"></a>
-->

<a id="ref-suggested_practices_for_running_many_team"></a>

<!-- English original
<a id="sec-37"></a>
-->

<a id="sec-37"></a>

<!-- English original
## Suggested Practices for Running Many Teams
-->

## 管理多个团队的实践建议

<!-- English original
New challenges arise as your organization accumulates more SREs and SRE teams. For example, <a id="ref-ix_SREteamlifemany"></a>you’ll have to:
-->

随着你的组织积累更多的 SRE 和 SRE 团队，就会出现新的挑战。例如，<a id="ref-ix_SREteamlifemany"></a>你必须：

<!-- English original
- Ensure you provide SREs with the career opportunities they need.
- Encourage consistency of practices and tooling.
- Deal with services that don’t justify a full SRE engagement.
-->

- 确保你为 SRE 提供他们需要的职业机会。
- 鼓励实践和工具的一致性。
- 处理无法证明 SRE 完全参与的服务的服务。

<!-- English original
This section describes a number of the practices that we have adopted at Google to deal with these concerns. Depending on the specifics of your organization, some or many may work for you too.
-->

本节描述了我们在 Google 上为处理这些问题而采取的一些做法。根据你组织的具体情况，有些或许多也可能为你工作。

<!-- English original
<a id="ref-mission_control"></a>
-->

<a id="ref-mission_control"></a>

<!-- English original
<a id="sec-38"></a>
-->

<a id="sec-38"></a>

<!-- English original
### Mission Control
-->

### 任务控制计划（Mission Control）

<!-- English original
Google’s [Mission Control](http://bit.ly/2Jn48sI) program gives engineers from product development teams the opportunity to spend six months embedded in an SRE team.<a id="ref-idm140087951857232"></a> We typically match these engineers to SRE teams working in a distinctly different area from their expertise. The software engineer is trained in production systems and practices and eventually goes on-call for that service. After six months, some engineers decide to stay in SRE; others return to their old teams with a much better appreciation for the production environment and SRE practices. SRE teams benefit from additional engineering resources and gain valuable insight into gaps and inaccuracies in training material and documentation.
-->

Google 的 [任务控制](http://bit.ly/2Jn48sI) 计划让产品开发团队的工程师有机会在 SRE 团队中花费六个月的时间。<a id="ref-idm140087951857232"></a> 我们通常将这些工程师与在与他们的专业知识截然不同的领域工作的 SRE 团队相匹配。软件工程师接受了生产系统和实践方面的培训，并最终为该服务进行了值班。六个月后，一些工程师决定留在 SRE；其他人则会更好地了解生产环境和 SRE 实践，从而更好地了解他们的旧团队。SRE 团队受益于额外的工程资源，并获得了对培训材料和文档中的差距和不准确之处的宝贵见解。

<!-- English original
<a id="ref-sre_exchange"></a>
-->

<a id="ref-sre_exchange"></a>

<!-- English original
<a id="sec-39"></a>
-->

<a id="sec-39"></a>

<!-- English original
### SRE Exchange
-->

### SRE 交流计划

<!-- English original
Google’s SRE Exchange program lets an SRE spend a week<a id="ref-idm140087951852384"></a> working alongside a different SRE team. The visiting SRE observes how the host team works and shares practices from their home team that might be useful to the host team. At the end of the exchange, the visiting SRE writes a trip report describing their week, their observations, and their recommendations for both teams. This program is useful at Google because our SRE teams are highly specialized.
-->

Google 的 SRE Exchange 计划让一个 SRE 花一周时间 <a id="ref-idm140087951852384"></a> 与不同的 SRE 团队一起工作。访问 SRE 观察主持人团队如何工作并分享他们的主队的练习，这些练习可能对主队有用。在交流结束时，来访的 SRE 写了一份旅行报告，描述了他们的一周、他们的观察以及他们对两个团队的建议。该程序在 Google 上很有用，因为我们的 SRE 团队是高度专业化的。

<!-- English original
<a id="ref-training"></a>
-->

<a id="ref-training"></a>

<!-- English original
<a id="sec-40"></a>
-->

<a id="sec-40"></a>

<!-- English original
### Training
-->

### 培训

<!-- English original
Training is critical to SRE’s ability to operate systems.<a id="ref-idm140087951849952"></a> While<a id="ref-idm140087951851296"></a> most of this is delivered in-team (see [“Training roadmap”](08-on-call.md#ref-training_roadmap) in [Chapter 8](08-on-call.md#ref-on_call)), consider establishing a standard training curriculum for all SREs. At Google, all new SREs attend SRE EDU, an immersive weeklong training that introduces key concepts, tooling, and platforms that almost all SREs work with. This provides a baseline level of knowledge across all new SREs, and simplifies team-specific and service-specific training objectives. The SRE EDU team also runs a second series of classes a few months later that covers the common tools and processes that we use for managing major incidents. Our performance management process specifically recognizes SREs who facilitate this training.
-->

培训对于 SRE 操作系统的能力至关重要。<a id="ref-idm140087951849952"></a>而<a id="ref-idm140087951851296"></a>其中大部分是在团队中交付的（见[“培训路线图”](08-on-call.md#ref-training_roadmap)在[第 8 章](08-on-call.md#ref-on_call)) 考虑为所有 SRE 建立标准培训课程。在 Google，所有新的 SRE 都参加了 SRE EDU，这是一项身临其境的为期一周的培训，介绍了几乎所有 SRE 都可以使用的关键概念、工具和平台。这提供了所有新 SRE 的基线知识水平，并简化了团队特定和服务特定的培训目标。几个月后，SRE EDU 团队还运行了第二个系列课程，涵盖了我们用于管理重大事件的常用工具和流程。我们的绩效管理流程专门认可 SRE 为这种培训提供便利。

<!-- English original
<a id="ref-horizontal_projects"></a>
-->

<a id="ref-horizontal_projects"></a>

<!-- English original
<a id="sec-41"></a>
-->

<a id="sec-41"></a>

<!-- English original
### Horizontal Projects
-->

### 横向项目

<!-- English original
Because SRE teams are tightly aligned with a set of services, there is a temptation for teams to build proprietary solutions to deal with the challenges they encounter—for example, monitoring, software rollout, and configuration tools. <a id="ref-idm140087951838608"></a>This can lead to significant duplication of efforts across teams. While there is value in allowing a number of solutions to compete for “market” adoption, at some point, it makes sense to converge upon a standard solution that:
-->

由于 SRE 团队与一组服务紧密配合，团队很容易构建专有解决方案来应对他们遇到的挑战，例如监控、软件部署和配置工具。<a id="ref-idm140087951838608"></a>这可能导致团队之间的大量工作重复。虽然允许多种解决方案竞争“市场”采用是有价值的，但在某些时候，将标准解决方案融合在一起是有意义的：

<!-- English original
- Meets most teams’ requirements
- Provides a stable and scalable platform upon which the next layer of innovation can be built
-->

- 满足大多数团队的要求
- 提供稳定且可扩展的平台，可以在该平台上构建下一层创新

<!-- English original
Google approaches these efforts by using horizontal teams, which are often staffed by experienced SREs. These horizontal teams build and run a standard solution and partner with other SRE teams to ensure smooth adoption. (For more information on horizontal software development, see [“Case Study 2: Common Tooling Adoption in SRE”](21-organizational-change-management-in-sre.md#ref-case_study_2_common_tooling_adoption_in_s) in [Chapter 21](21-organizational-change-management-in-sre.md#ref-organizational_change_management_in_sre).)
-->

Google 通过使用水平团队来处理这些工作，这些团队通常由经验丰富的 SRE 配备。这些横向团队构建并运行标准解决方案并与其他 SRE 团队合作，以确保顺利采用。（有关横向软件开发的更多信息，请参阅 [“案例研究 2：SRE 中的通用工具采用”](21-organizational-change-management-in-sre.md#ref-case_study_2_common_tooling_adoption_in_s) 在 [第 21 章](21-organizational-change-management-in-sre.md#ref-organizational_change_management_in_sre) 中。）

<!-- English original
<a id="ref-sre_mobility"></a>
-->

<a id="ref-sre_mobility"></a>

<!-- English original
<a id="sec-42"></a>
-->

<a id="sec-42"></a>

<!-- English original
### SRE Mobility
-->

### SRE 工程师内部流动

<!-- English original
Google does its best to ensure that engineers actively want to be part of their respective teams.<a id="ref-idm140087951838864"></a><a id="ref-idm140087951839232"></a> To this end, we make sure that SREs are able to (and aware that they’re able to) transfer between teams. Assuming there are no performance issues, SREs are free to transfer to other SRE teams with open headcount. SREs who also passed our hiring bar for software engineer roles are free to transfer to product development teams (see [<em>http://bit.ly/2xyQ4aD</em>](http://bit.ly/2xyQ4aD)).
-->

Google 尽最大努力确保工程师积极希望成为各自团队的一员。<a id="ref-idm140087951838864"></a><a id="ref-idm140087951839232"></a> 为此，我们确保 SRE 能够（并意识到他们能够）在团队之间进行转移。假设没有性能问题，SRE 可以自由转移到其他拥有开放人数的 SRE 团队。SRE 也通过了我们的软件工程师职位招聘栏，可以免费转移到产品开发团队（参见 [<em>http://bit.ly/2xyQ4aD</em>](http://bit.ly/2xyQ4aD)）。

<!-- English original
This level of mobility is very healthy for individuals and teams for a number of reasons:
-->

出于多种原因，这种流动性对个人和团队来说非常健康：

<!-- English original
- Engineers are able to identify and occupy roles of interest.
- If personal circumstances change and on-call responsibilities become impractical, SREs can explore opportunities on teams with less demanding on-call duties. They can obtain this information by talking to other teams and reviewing team on-call stats.
- SREs who move between teams broaden the experience of the teams they join.
- SREs who move between offices help build or maintain cultural consistency between different offices.
- SREs are not compelled to work on services that are unhealthy, or for managers who aren’t supportive of their personal development.
-->

- 工程师能够识别和担任感兴趣的角色。
- 如果个人情况发生变化和值班责任变得不切实际，SRE 可以探索对值班职责要求较低的团队的机会。他们可以通过与其他团队交谈并查看团队值班统计数据来获取此信息。
- 团队之间移动的 SRE 拓宽了他们加入的团队的经验。
- 在办公室之间移动的 SRE 有助于在不同办公室之间建立或保持文化一致性。
- SRE 不会被迫从事不健康的服务或不支持个人发展的管理人员。

<!-- English original
This policy also has the side effect of keeping your SRE managers focused on healthy and happy services and teams.
-->

该政策还具有使你的 SRE 经理专注于健康和快乐的服务和团队的副作用。

<!-- English original
<a id="ref-travel"></a>
-->

<a id="ref-travel"></a>

<!-- English original
<a id="sec-43"></a>
-->

<a id="sec-43"></a>

<!-- English original
### Travel
-->

### 出差

<!-- English original
In addition to the travel required to keep geographically split teams<a id="ref-idm140087951817808"></a> healthy (see the section [“Finance: Travel budget”](#ref-finance_travel_budget)), consider funding for:
-->

除了保持地理上划分的团队<a id="ref-idm140087951817808"></a> 健康所需的旅行之外（参见[“财务：旅行预算”](#ref-finance_travel_budget)），考虑以下资金：

<!-- English original
- Building internal company communities of interest that include SREs from a number of offices. Such groups can largely collaborate via email and video conferencing, but meet face-to-face at least annually.
- Attending and presenting at industry-wide SRE and SRE-related conferences to broaden knowledge, learn how other organizations tackle similar problems, and, hopefully, be inspired and energized.
-->

- 建立包括来自多个办事处的 SRE 在内的公司内部感兴趣的社区。这些团体可以通过电子邮件和视频会议在很大程度上进行协作，但至少每年面对面的会面。
- 出席与行业范围内的 SRE 和 SRE 相关会议和演讲，以拓宽知识，了解其他组织如何解决类似问题，并希望获得灵感和活力。

<!-- English original
<a id="ref-launch_coordination_engineering_teams"></a>
-->

<a id="ref-launch_coordination_engineering_teams"></a>

<!-- English original
<a id="sec-44"></a>
-->

<a id="sec-44"></a>

<!-- English original
### Launch Coordination Engineering Teams
-->

### 上线协调工程团队

<!-- English original
As described in [Chapter 27](http://bit.ly/2kGWVWf) of our first book,<a id="ref-idm140087951812832"></a> a Launch Coordination Engineering (LCE) team can apply SRE principles to a broader set of product development teams—teams that build services that don’t require the level of attention that merits SRE engagement. Just like any other SRE team, an LCE team should be actively engaged in automating its daily operations. For example, developing standard tooling and frameworks enable product development teams to design, build, and launch their service in a production environment.
-->

如[第 27 章](http://bit.ly/2kGWVWf)所描述的，<a id="ref-idm140087951812832"></a> 一个发射协调工程（LCE）团队可以将 SRE 原则应用于更广泛的产品开发团队——团队构建不需要 SRE 参与的关注程度的服务。就像任何其他 SRE 团队一样，LCE 团队应该积极参与自动化其日常运营。例如，开发标准工具和框架使产品开发团队能够在生产环境中设计、构建和发布他们的服务。

<!-- English original
<a id="ref-production_excellence"></a>
-->

<a id="ref-production_excellence"></a>

<!-- English original
<a id="sec-45"></a>
-->

<a id="sec-45"></a>

<!-- English original
### Production Excellence
-->

### 卓越生产

<!-- English original
As the number of SRE teams at your organization grows, a number of best practices will emerge.<a id="ref-idm140087951807904"></a> Every SRE team evolves differently, so evaluating them requires senior SREs with insight into multiple teams.
-->

随着组织中 SRE 团队数量的增长，将出现许多最佳实践。<a id="ref-idm140087951807904"></a> 每个 SRE 团队的发展方式都不同，因此评估它们需要高级 SRE 对多个团队的洞察力。

<!-- English original
At Google, we run a regular service review called Production Excellence. On a regular basis, senior SRE leaders review every SRE team, assessing them on a number of standard measures (e.g., pager load, error budget usage, project completion, bug closure rates). The review both applauds outstanding performance and provides suggestions for underperforming teams.
-->

在 Google，我们定期进行名为“卓越生产”的服务审查。定期，高级 SRE 领导者会审查每个 SRE 团队，根据许多标准措施（例如，值班告警负荷、错误预算使用、项目完成、错误关闭率）评估他们。审查既赞扬了出色的业绩，也为表现不佳的团队提供了建议。

<!-- English original
Experienced SREs are equipped to evaluate nuanced scenarios. For example, it can be challenging to tease out a drop in project completion rate caused by a team merger or split versus genuine team performance issues. If a team is at risk of becoming overwhelmed, the reviewers can and should to use their organizational position to support the team’s leadership in rectifying the situation.
-->

经验丰富的 SRE 能够评估细微的场景。例如，梳理团队合并或拆分与真正的团队绩效问题导致的项目完成率下降可能具有挑战性。如果一个团队有被压倒的风险，审稿人可以而且应该利用他们的组织地位来支持团队在纠正这种情况方面的领导地位。

<!-- English original
<a id="ref-sre_funding_and_hiring"></a>
-->

<a id="ref-sre_funding_and_hiring"></a>

<!-- English original
<a id="sec-46"></a>
-->

<a id="sec-46"></a>

<!-- English original
### SRE Funding and Hiring
-->

### SRE 经费与招聘

<!-- English original
At Google, we use two practices to make<a id="ref-idm140087951808512"></a> sure that <a id="ref-idm140087951799984"></a>every SRE contributes significant value:
-->

在 Google 上，我们使用两种做法来确保 <a id="ref-idm140087951808512"></a> 确保 <a id="ref-idm140087951799984"></a>每个 SRE 都贡献了重大价值：

<!-- English original
- Much of SRE funding comes from the same source as product development team funding. Similar to testing or security, reliability is a core pillar of product development, and is funded as such.
- In our experience, the supply of SREs is always smaller than the demand for them. This dynamic ensures that we regularly review and prioritize the services that receive SRE support.
-->

- 大部分 SRE 资金来自与产品开发团队资金相同的来源。与测试或安全类似，可靠性是产品开发的核心支柱，并因此获得资金。
- 根据我们的经验，SRE 的供应总是小于对它们的需求。这种动态确保我们定期审查和优先考虑获得 SRE 支持的服务。

<!-- English original
In short, you should have fewer SREs than the organization would like, and only enough SREs to accomplish their specialized work.
-->

简而言之，你应该拥有比组织希望的更少的 SRE，并且只有足够的 SRE 来完成他们的专业工作。

<!-- English original
At Google, the ratio of SREs to engineers on product development teams ranges from around 1:5 (e.g., low-level infrastructure services) to around 1:50 (e.g., consumer-facing applications with a large number of microservices built using standard frameworks). Many services fall in the middle of this range, at a ratio of around 1:10.<a id="ref-idm140087951795616"></a>
-->

在 Google，SRE 与产品开发团队工程师的比例范围从 1:5 左右（例如，低级基础设施服务）到 1:50 左右（例如，面向消费者的应用程序具有大量使用标准框架构建的微服务）。许多服务以大约 1:10 的比例落在该范围的中间。<a id="ref-idm140087951795616"></a>

<!-- English original
<a id="ref-conclusion-id00094"></a>
-->

<a id="ref-conclusion-id00094"></a>

<!-- English original
<a id="sec-47"></a>
-->

<a id="sec-47"></a>

<!-- English original
## Conclusion
-->

## 结语

<!-- English original
We believe an organization of any size can implement SRE practices by applying the following three principles:
-->

我们相信任何规模的组织都可以通过应用以下三个原则来实施 SRE 实践：

<!-- English original
- SRE needs SLOs with consequences.
- SREs must have time to make tomorrow better than today.
- SRE teams have the ability to regulate their workload.
-->

- SRE 需要 SLO 并产生后果。
- SRE 必须有时间让明天变得比今天更好。
- SRE 团队有能力规范他们的工作量。

<!-- English original
Since Google started talking publicly about SRE, it has grown from Google-specific production practices into a profession practiced in many companies. These principles have often proven true—both over our years of direct experience at scale, and during our more recent experience of working with our customers to adopt SRE practices. Because we’ve seen these practices work both within and outside of Google, we feel these recommendations should prove useful across a range of organizations of different types and sizes.<a id="ref-idm140087951788432"></a>
-->

自从 Google 开始公开谈论 SRE 以来，它已经从 Google 特定的生产实践发展成为许多公司实践的专业。这些原则经常被证明是正确的——无论是在我们多年的直接经验中，还是在我们最近与客户合作采用 SRE 实践的经验中。因为我们已经看到这些实践在 Google 内外都有效，我们认为这些建议应该在一系列不同类型和规模的组织中证明是有用的。<a id="ref-idm140087951788432"></a>

<!-- English original
## Notes
-->

## 注释

<!-- English original
<a id="ref-ch20fn1"></a><sup>[1](#ref-ch20fn1-marker)</sup> Bruce W. Tuckman, “Developmental Sequence in Small Groups,” <em>Psychological Bulletin</em> 63, no. 6 (1965): 384–99.
-->

<a id="ref-ch20fn1"></a><sup>[1](#ref-ch20fn1-marker)</sup> Bruce W. Tuckman，“小团体的发展序列”，<em>心理学公报</em> 63，第 3 期。6（1965）：384-99。

<!-- English original
<a id="ref-ch20fn2"></a><sup>[2](#ref-ch20fn2-marker)</sup> Shylaja Nukala and Vivek Rau, “Why SRE Documents Matter,” <em>ACM Queue</em> (May–June 2018): forthcoming.
-->

<a id="ref-ch20fn2"></a><sup>[2](#ref-ch20fn2-marker)</sup> Shylaja Nukala 和 Vivek Rau，“为什么 SRE 文件很重要”，<em>ACM Queue</em>（5 月至 2018 年 6 月）：即将出版。
