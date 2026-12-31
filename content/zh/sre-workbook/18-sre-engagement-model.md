{
  "title": "第 18 章 SRE 协作模式",
  "heading": "第 18 章 SRE 协作模式",
  "weight": 28,
  "translationKey": "sre-workbook/18-sre-engagement-model",
  "source": "https://learning.oreilly.com/library/view/the-site-reliability/9781492029496/ch18.html",
  "previous": "17-identifying-and-recovering-from-overload",
  "following": "19-sre-reaching-beyond-your-walls"
}

> **机器翻译**：本页为机器翻译初稿，部分内容已校订。

<!-- English original
# Chapter 18. SRE Engagement Model
-->

<!-- English original
<a id="ref-sre_engagement_model"></a>
-->

<a id="ref-sre_engagement_model"></a>

<!-- English original
<em>By Michael Wildpaner, Gráinne Sheerin, Daniel Rogers,<br> and Surya Prashanth Sanagavarapu (New York Times)<br> with Adrian Hilton and Shylaja Nukala</em>
-->

<em>作者：Michael Wildpaner, Gráinne Sheerin, Daniel Rogers,<br> and Surya Prashanth Sanagavarapu (New York Times)<br> 协作：Adrian Hilton and Shylaja Nukala</em>

<!-- English original
[Chapter 32](http://bit.ly/2Lc14wG) in our first SRE book describes technical and procedural approaches that an SRE team can take to analyze and improve the reliability of a service. <a id="ref-ix_SREeng"></a>These strategies include Production Readiness Reviews (PRRs), early engagement, and continuous improvement.<a id="ref-idm140087952798496"></a>
-->

[第 32 章](http://bit.ly/2Lc14wG)介绍了 SRE 团队分析和改进服务可靠性时可以采用的技术和流程，详见我们的第一本 SRE 著作。<a id="ref-ix_SREeng"></a>这些方法包括生产就绪评审（PRR）、提前介入和持续改进。<a id="ref-idm140087952798496"></a>

<!-- English original
Simply put, SRE principles aim to maximize the engineering velocity of developer teams while keeping products reliable. This two-fold goal is good for the product users and good for the company. But there’s a limit to how much even the best SRE team can accomplish, and the SRE model is less effective when the domain is too large and overly complex.<a id="ref-idm140087952791552"></a> The current microservices movement makes this dynamic even more acute—a small company can easily have more microservices than a single SRE team can handle. Given a large production landscape, and with the knowledge that they can’t cover every service, an SRE team must decide where to focus their attention to achieve the best results. Product development and SRE teams can collaborate to identify the correct point of focus.
-->

简而言之，SRE 原则旨在最大限度地提高开发人员团队的工程速度，同时保持产品可靠性。这个两个目标对产品用户有好处，对公司也有好处。但是，即使是最好的 SRE 团队也能完成多少，SRE 模型的效果是有限的，当域太大且过于复杂时，SRE 模型的有效性就会降低。<a id="ref-idm140087952791552"></a> 当前的微服务运动使这种动态变得更加敏锐——一家小公司可以轻松拥有比单个 SRE 团队可以处理的更多的微服务。鉴于庞大的生产环境，并且知道他们无法涵盖所有服务，SRE 团队必须决定将注意力集中在哪里以取得最佳效果。产品开发和 SRE 团队可以协作确定正确的焦点。

<!-- English original
This chapter adopts the perspective of an SRE team that’s intending to provide support for a new service. We look at how to engage most effectively with the service, and with the developer and product teams who own it. Although SRE engagement often builds around one or more services, the engagement entails much more than the services themselves—it focuses on understanding the aims of developer and product teams and finding the right way to support them.
-->

本章采用 SRE 团队的视角，该团队打算为新服务提供支持。我们着眼于如何最有效地与服务以及拥有它的开发人员和产品团队互动。尽管 SRE 参与通常围绕一项或多项服务建立，但参与度远不止服务本身——它侧重于了解开发人员和产品团队的目标并找到支持他们的正确方式。

<!-- English original
Most of this discussion is applicable regardless of your organization’s scale. While we use the word <em>team</em> frequently, a team could theoretically start off as a single person (although that person would be quite busy). Regardless of your team’s size, it’s important to proactively define the role of SRE and manage communication and collaboration with product development.
-->

无论你的组织规模如何，此讨论的大部分都适用。虽然我们经常使用 <em>team</em> 这个词，但理论上团队可以从一个人开始（尽管那个人会很忙）。无论你的团队规模如何，重要的是要主动定义 SRE 的作用，并通过产品开发管理沟通和协作。

<!-- English original
<a id="ref-service_lifecycle"></a>
-->

<a id="ref-service_lifecycle"></a>

<!-- English original
<a id="sec-1"></a>
-->

<a id="sec-1"></a>

<!-- English original
## The Service Lifecycle
-->

## 服务生命周期

<!-- English original
As described in the [preface](http://bit.ly/2LexAhJ) to the first SRE book, an SRE team’s contributions to service reliability happen throughout all phases of the service lifecycle.<a id="ref-ix_serlife"></a><a id="ref-ix_SREengserlf"></a> Their application of production knowledge and experience can substantially improve the reliability of a service well before any SRE picks up the pager for the service.
-->

如第一本 SRE 书的 [前言](http://bit.ly/2LexAhJ) 中所述，SRE 团队对服务可靠性的贡献发生在服务生命周期的所有阶段。<a id="ref-ix_serlife"></a><a id="ref-ix_SREengserlf"></a> 他们对生产知识和经验的应用可以在任何 SRE 拿起服务的值班告警之前大幅提高服务的可靠性。

<!-- English original
[Figure 18-1](#ref-level_of_sre_engagement_during_the_servic) shows the ideal levels of SRE engagement over the course of a service’s life. However, an SRE team might begin their engagement with a service at any stage in the lifecycle. For example, if the development team begins planning a replacement service for an SRE-supported service, SRE might be involved in the new service very early on. Alternatively, an SRE team might formally engage with a service once it has been generally available for months or years and is now facing reliability or scaling challenges. This section provides guidance on how SRE teams can effectively contribute at each phase.
-->

[图 18-1](#ref-level_of_sre_engagement_during_the_servic) 显示了在服务生命过程中的理想 SRE 参与水平。但是，SRE 团队可能会在生命周期的任何阶段开始使用服务。例如，如果开发团队开始为 SRE 支持的服务规划替换服务，SRE 可能会在很早的时间内参与新服务。或者，SRE 团队可能会在服务已普遍使用数月或数年后正式参与其中，并且现在面临可靠性或扩展性挑战。本节提供有关 SRE 团队如何在每个阶段有效做出贡献的指南。

<!-- English original
<a id="ref-level_of_sre_engagement_during_the_servic"></a>
-->

<a id="ref-level_of_sre_engagement_during_the_servic"></a>

<!-- English original
![Level of SRE engagement during the service lifecycle](assets/tsrw_1801.png)
-->

![服务生命周期中的 SRE 参与程度](assets/tsrw_1801.png)

<!-- English original
<em>Figure 18-1. Level of SRE engagement during the service lifecycle</em>
-->

<em>图 18-1　服务生命周期中的 SRE 参与程度</em>

<!-- English original
<a id="ref-phase_1_architecture_and_design"></a>
-->

<a id="ref-phase_1_architecture_and_design"></a>

<!-- English original
<a id="sec-2"></a>
-->

<a id="sec-2"></a>

<!-- English original
### Phase 1: Architecture and Design
-->

### 阶段一：架构与设计

<!-- English original
SRE can influence the<a id="ref-idm140087952773984"></a> architecture and design of <a id="ref-idm140087952772480"></a>a software system <a id="ref-idm140087952771248"></a>in different ways:
-->

SRE 可以以不同的方式影响<a id="ref-idm140087952773984"></a>架构和设计<a id="ref-idm140087952772480"></a>A 软件系统<a id="ref-idm140087952771248"></a>的设计：

<!-- English original
- Creating best practices, such as resilience to various single points of failure, that a developer team can employ when building a new product
- Documenting the dos and don’ts of particular infrastructure systems (based upon prior experience) so developers can choose their building blocks wisely, use them correctly, and avoid known pitfalls
- Providing early engagement consulting to discuss specific architectures and design choices in detail, and to help validate assumptions with the help of targeted prototypes
- Joining the developer team and participating in development work
- Codesigning part of the service
-->

- 创建开发团队在构建新产品时可以使用的最佳实践，例如对各种单点故障的恢复能力
- 记录特定基础设施系统的注意事项（基于先前的经验），以便开发人员可以明智地选择他们的构建块，正确使用它们，并避免已知的陷阱
- 提供早期的参与咨询以详细讨论特定的架构和设计选择，并在有针对性的原型的帮助下帮助验证假设
- 加入开发团队并参与开发工作
- 协同设计服务的一部分

<!-- English original
Fixing architectural mistakes becomes more difficult later in the development cycle. Early SRE engagement can help avoid costly redesigns that become necessary when systems interact with real-world users and need to scale in response to service growth.
-->

在开发周期的后期，修复架构错误变得更加困难。早期的 SRE 参与可以帮助避免在系统与现实世界用户交互并需要扩展以响应服务增长时成为必要的昂贵的重新设计。

<!-- English original
<a id="ref-phase_2_active_development"></a>
-->

<a id="ref-phase_2_active_development"></a>

<!-- English original
<a id="sec-3"></a>
-->

<a id="sec-3"></a>

<!-- English original
### Phase 2: Active Development
-->

### 阶段二：积极开发

<!-- English original
As the product takes shape during active<a id="ref-idm140087952761120"></a> development, SREs can <a id="ref-idm140087952761648"></a>start <em>productionizing</em> the service—getting it in shape to be released into production. Productionalization typically includes capacity planning, setting up extra resources for redundancy, planning for spike and overload handling,<a id="ref-idm140087952756752"></a> implementing load balancing, and putting in place sustainable operational practices like monitoring, alerting, and performance tuning.
-->

随着产品在 Active<a id="ref-idm140087952761120"></a> 开发过程中的成形，SRE Can <a id="ref-idm140087952761648"></a>Start <em>Productionizing</em> Service - 将其形状放入生产中。生产性化通常包括容量规划、设置冗余资源、规划峰值和过载处理、<a id="ref-idm140087952756752"></a> 实施负载均衡，以及实施监测、告警和性能调整等可持续运营实践。

<!-- English original
<a id="ref-phase_3_limited_availability"></a>
-->

<a id="ref-phase_3_limited_availability"></a>

<!-- English original
<a id="sec-4"></a>
-->

<a id="sec-4"></a>

<!-- English original
### Phase 3: Limited Availability
-->

### 阶段三：有限开放

<!-- English original
As a service progresses toward Beta, the number of users, variety of use cases, intensity of usage, and availability and performance demands increase.<a id="ref-idm140087952754928"></a><a id="ref-idm140087952753712"></a> At this stage, SRE can help measure and evaluate reliability. <a id="ref-idm140087952751024"></a>We strongly recommend defining SLOs before general availability (GA) so that the service teams have an objective measure of how reliable the service is. The product team still has the option to withdraw a product that can’t meet its target reliability.
-->

随着服务向测试版发展，用户数量、使用情况的多样性、使用强度以及可用性和性能需求都会增加。<a id="ref-idm140087952754928"></a><a id="ref-idm140087952753712"></a> 在这个阶段，SRE 可以帮助测量和评估可靠性。<a id="ref-idm140087952751024"></a>我们强烈建议在一般可用性（GA） 之前定义 SLO，以便服务团队客观地衡量服务的可靠性。产品团队仍然可以选择撤回无法满足其目标可靠性的产品。

<!-- English original
During this phase, the SRE team can also help scale the <a id="ref-idm140087952749136"></a>system by building a capacity model, acquiring resources for upcoming launch phases, and automating turnups and in-place service resizing. SRE can ensure proper monitoring coverage and help create alerts that ideally match the upcoming service SLOs.
-->

在这个阶段，SRE 团队还可以通过构建容量模型、获取即将到来的发射阶段的资源以及自动化轮流和就地调整服务来帮助扩展 <a id="ref-idm140087952749136"></a> 系统。SRE 可以确保适当的监控覆盖范围，并帮助创建与即将到来的服务 SLO 完美匹配的告警。

<!-- English original
While service usage is still changing, the SRE team can expect an increased amount of work during incident response and operational duties because the teams are still learning how the service works and how to manage its failure modes. We recommend sharing this work between the developer and SRE teams. That way, the developer team gains operational experience with the service and the SREs gain experience with the service in general. Operational work and incident management will inform the system changes and updates the service owners need to make before GA.
-->

虽然服务使用仍在变化，但 SRE 团队可以在事件响应和操作职责期间期望更多的工作量，因为团队仍在学习服务的工作方式以及如何管理其故障模式。我们建议在开发人员和 SRE 团队之间共享此工作。这样，开发人员团队就可以获得服务的运营经验，并获得一般服务的 SRE 获得经验。运维工作和事件管理将通知服务所有者在 GA 之前需要进行的系统更改和更新。

<!-- English original
<a id="ref-phase_4_general_availability"></a>
-->

<a id="ref-phase_4_general_availability"></a>

<!-- English original
<a id="sec-5"></a>
-->

<a id="sec-5"></a>

<!-- English original
### Phase 4: General Availability
-->

### 阶段四：全面开放

<!-- English original
In this phase, the service has passed the Production Readiness <a id="ref-idm140087952744768"></a>Review (see [Chapter 32](http://bit.ly/2Lc14wG) in <em>Site Reliability Engineering</em> for more details) and <a id="ref-idm140087952742864"></a>is accepting all users. While SRE typically performs the majority of operational work, the developer team should continue to field a small part of all operational and incident response work so they don’t lose perspective on these aspects of the service. They might permanently include one developer in the on-call rotation to help the developers keep track of operational load.
-->

在此阶段，服务已通过生产准备 <a id="ref-idm140087952744768"></a> 评审（见[第 32 章](http://bit.ly/2Lc14wG)在<em>SRE 中</em> 了解更多详情）和<a id="ref-idm140087952742864"></a>正在接受所有用户。虽然 SRE 通常执行大部分操作工作，但开发人员团队应继续进行所有运营和事件响应工作的一小部分，以免他们对服务的这些方面失去看法。他们可能会永久地将一位开发人员包含在值班轮值中，以帮助开发人员跟踪运营负载。

<!-- English original
In the early phase of GA, as the developer team focuses on maturing the service and launching the first batches of new features, it also needs to stay in the loop to understand system properties under real load. In the later stages of GA, the developer team provides small incremental features and fixes, some of which are informed by operational needs and any production incidents that occur.
-->

在 GA 的早期阶段，由于开发人员团队专注于更新服务并发布第一批新功能，它还需要留在循环中以了解实际负载下的系统属性。在 GA 的后期阶段，开发人员团队提供了一些小的增量功能和修复程序，其中一些由运营需求和发生的任何生产事件告知。

<!-- English original
<a id="ref-phase_5_deprecation"></a>
-->

<a id="ref-phase_5_deprecation"></a>

<!-- English original
<a id="sec-6"></a>
-->

<a id="sec-6"></a>

<!-- English original
### Phase 5: Deprecation
-->

### 阶段五：弃用

<!-- English original
No system runs forever.<a id="ref-idm140087952736576"></a> If and when a better replacement system is available,<a id="ref-idm140087952740688"></a> the existing system is closed for new users and all engineering focuses on transitioning users from the existing system to the new one. SRE operates the existing system mostly without involvement from the developer team, and supports the transition with development and operational work.
-->

没有系统永远运行。<a id="ref-idm140087952736576"></a> 如果有更好的替代系统可用，<a id="ref-idm140087952740688"></a> 现有系统对新用户关闭，所有工程都专注于将用户从现有系统转换为新系统。SRE 主要在没有开发团队参与的情况下运行现有系统，并通过开发和运维工作支持过渡。

<!-- English original
While SRE effort required for the existing system is reduced, SRE is effectively supporting two full systems. Headcount and staffing should be adjusted accordingly.
-->

虽然减少了现有系统所需的 SRE 工作量，但 SRE 有效地支持了两个完整系统。员工人数和人员配置应相应调整。

<!-- English original
<a id="ref-phase_6_abandoned"></a>
-->

<a id="ref-phase_6_abandoned"></a>

<!-- English original
<a id="sec-7"></a>
-->

<a id="sec-7"></a>

<!-- English original
### Phase 6: Abandoned
-->

### 阶段六：停止维护

<!-- English original
Once a service is abandoned, the developer team typically resumes operational support. <a id="ref-idm140087952738672"></a><a id="ref-idm140087952730448"></a>SRE supports service incidents on a best-effort basis. For a service with internal users, SRE hands over service management to any remaining users. This chapter provides two case studies of how SRE can hand back a service to developer teams.
-->

一旦服务被放弃，开发人员团队通常会恢复运营支持。<a id="ref-idm140087952738672"></a><a id="ref-idm140087952730448"></a>SRE 支持尽最大努力的服务事件。对于具有内部用户的服务，SRE 将服务管理交给任何剩余用户。本章提供了两个案例研究 SRE 如何将服务交还给开发人员团队。

<!-- English original
<a id="ref-phase_7_unsupported"></a>
-->

<a id="ref-phase_7_unsupported"></a>

<!-- English original
<a id="sec-8"></a>
-->

<a id="sec-8"></a>

<!-- English original
### Phase 7: Unsupported
-->

### 阶段七：停止支持

<!-- English original
There are no more users, <a id="ref-idm140087952727776"></a>and the service has <a id="ref-idm140087952726448"></a>been shut down. SRE helps to delete references to the service in production configurations and in <a id="ref-idm140087952722656"></a>documentation.<a id="ref-idm140087952723840"></a>
-->

没有更多的用户，<a id="ref-idm140087952727776"></a>和服务已经<a id="ref-idm140087952726448"></a>被关闭了。SRE 有助于在生产配置和 <a id="ref-idm140087952722656"></a> 文档中删除对服务的引用。<a id="ref-idm140087952723840"></a>

<!-- English original
<a id="ref-setting_up_the_relationship"></a>
-->

<a id="ref-setting_up_the_relationship"></a>

<!-- English original
<a id="sec-9"></a>
-->

<a id="sec-9"></a>

<!-- English original
## Setting Up the Relationship
-->

## 建立协作关系

<!-- English original
A service does not exist in a vacuum: the SRE team engages with the developer team that builds the service and the <a id="ref-ix_devSRE"></a>product team that determines<a id="ref-ix_SREengrel"></a> how it should evolve. This section recommends some strategies and tactics for building and maintaining good working relationships with those teams.
-->

服务不存在于真空中：SRE 团队与构建服务的开发人员团队和 <a id="ref-ix_devSRE"></a> 产品团队合作，以确定 <a id="ref-ix_SREengrel"></a> 应如何发展。本节为与这些团队建立和维持良好的工作关系提出了一些策略和策略。

<!-- English original
<a id="ref-communicating_business_and_production_pri"></a>
-->

<a id="ref-communicating_business_and_production_pri"></a>

<!-- English original
<a id="sec-10"></a>
-->

<a id="sec-10"></a>

<!-- English original
### Communicating Business and Production Priorities
-->

### 沟通业务和生产运维的优先事项

<!-- English original
Before you can help someone, you need to understand their needs.<a id="ref-idm140087952712352"></a> To that end, SREs need to understand what the product developers expect the SRE engagement to achieve. <a id="ref-idm140087952712880"></a><a id="ref-idm140087952710768"></a>When engaging with a developer team, SREs should build a deep understanding of the product and business goals. <a id="ref-idm140087952714064"></a>SREs should be able to articulate their role and how SRE engagement can enable developers to execute toward these goals.
-->

在你可以帮助某人之前，你需要了解他们的需求。<a id="ref-idm140087952712352"></a> 为此，SRE 需要了解产品开发人员期望 SRE 参与实现的目标。<a id="ref-idm140087952712880"></a><a id="ref-idm140087952710768"></a>在与开发人员团队互动时，SRE 应该对产品和业务目标有深入的了解。<a id="ref-idm140087952714064"></a>SRE 应该能够阐明他们的角色以及 SRE 参与如何使开发人员能够实现这些目标。

<!-- English original
Teams need to regularly talk with each other about business and production priorities. The SRE and developer leadership teams should ideally work as a unit, meeting regularly and exchanging views about technical and prioritization challenges. Sometimes SRE leads join the product development leadership team.
-->

团队需要定期相互讨论业务和生产优先事项。SRE 和开发人员领导团队应理想地作为一个整体工作，定期开会并就技术和优先级化挑战交换意见。有时 SRE 潜在客户会加入产品开发领导团队。

<!-- English original
<a id="ref-identifying_risks"></a>
-->

<a id="ref-identifying_risks"></a>

<!-- English original
<a id="sec-11"></a>
-->

<a id="sec-11"></a>

<!-- English original
### Identifying Risks
-->

### 识别风险

<!-- English original
Because an SRE team is focused on system reliability, <a id="ref-idm140087952703824"></a>they are well positioned to identify potential risks.<a id="ref-idm140087952701968"></a> Gauging the likelihood and potential impact of those risks as accurately as possible is important, as the cost of disrupting regular development and feature flow is significant to the product and to engineers.
-->

由于 SRE 团队专注于系统可靠性，<a id="ref-idm140087952703824"></a> 他们能够很好地识别潜在风险。<a id="ref-idm140087952701968"></a> 尽可能准确地衡量这些风险的可能性和潜在影响是很重要的，因为破坏常规开发和功能流程的成本对产品和工程师来说都是很重要的。

<!-- English original
<a id="ref-aligning_goals"></a>
-->

<a id="ref-aligning_goals"></a>

<!-- English original
<a id="sec-12"></a>
-->

<a id="sec-12"></a>

<!-- English original
### Aligning Goals
-->

### 统一目标

<!-- English original
The developer and SRE teams both care about reliability, availability, performance, scalability, efficiency, and feature and launch velocity.<a id="ref-ix_devSREalign"></a><a id="ref-ix_goalalgn"></a> However, SRE operates under different incentives, mainly favoring service long-term viability over new feature launches.
-->

开发人员和 SRE 团队都关心可靠性、可用性、性能、可扩展性、效率以及功能和启动速度。<a id="ref-ix_devSREalign"></a><a id="ref-ix_goalalgn"></a> 然而，SRE 在不同的激励下运作，主要是服务的长期生存能力而不是新功能的发布。

<!-- English original
In our experience, developer and SRE teams can strike the right balance here by maintaining their individual foci but also explicitly supporting the goals of the other group. SREs can have an explicit goal to support the developer team’s release velocity and ensure the success of all approved launches. For example, SRE might state, “We will support you in releasing as quickly as is safe,” where “safe” generally implies staying within error budget. Developers should then commit to dedicating a reasonable percentage of engineering time to fixing and preventing the things that are breaking reliability: resolving ongoing service issues at the design and implementation level, paying down technical debt, and including SREs in new feature development early so that they can participate in design conversations.
-->

根据我们的经验，开发人员和 SRE 团队可以在这里通过维护他们的个人焦点来取得适当的平衡，但也明确支持其他团队的目标。SRE 可以有一个明确的目标来支持开发人员团队的发布速度并确保所有批准的发布成功。例如，SRE 可能会说，“我们将支持你尽可能快地发布，”其中“安全”通常意味着保持在错误预算内。然后，开发人员应承诺将合理比例的工程时间用于修复和防止破坏可靠性的问题：在设计和实施层面解决持续存在的服务问题，偿还技术债务，并尽早将 SRE 纳入新功能开发中，以便他们可以参与设计对话。

<!-- English original
> <a id="ref-shared_goals_sre_engagements_at_the_new_y"></a>
>
> **Shared Goals: SRE Engagements at the New York Times**
>
> <em>by Surya Prashanth Sanagavarapu (New York Times)</em>
>
> In our organization, SRE resources are in high demand when it comes to cloud migrations, production ramp-ups, and applications moving toward containers. In addition, SRE teams have their own backlogs to tackle. In the face of limited resources, these competing priorities define success for the SRE team. While hiring SREs is one obvious way to address the demand for SRE time, not every team has the luxury, experience, or time to do so.
>
> The core mission of the SRE function at the <em>New York Times</em> is to <em>empower product development teams</em> with tools and processes to maximize reliability and resilience in applications that support our newsroom, thus enabling distribution of high-quality journalism to readers. We adopted a <em>shared goals model</em> to achieve a balance between reducing the automation backlog and engaging with other teams.
>
> Before engaging with teams, we review our overall backlog for the current quarter/year and clearly define its work items and categories. For instance, our backlog items might include:
>
> - Add automation to set up baseline monitoring and alerting by hitting service status endpoints for applications.
> - Implement more reliable and/or faster build pipelines.
>
> When teams approach SREs for help, one of the factors we consider when prioritizing a request is whether a joint engagement might help reduce our backlog.
>
> <b>Defining the Engagement</b>
>
> Our SREs work with product development teams according to two different models:
>
> - A full-time basis
> - A part-time basis for fairly brief and constrained projects
>
> We define the type of engagement based upon the SRE team’s bandwidth. For full-time engagements, we prefer to embed an SRE in a product development team. This helps provide focus and time to relieve some burden from the product engineering teams. The SRE and product teams have maximum time to learn about each other as the developers ramp up on SRE skills and capabilities. For long-term engagements, we prioritize applications that best fit into our company strategy.
>
> When defining the engagement scope, we attempt to gauge the maturity of the team or the application in relation to SRE practices. We find that various teams are at different levels of maturity when it comes to thinking about SRE practices and principles. We are working on applying an application maturity model to help here.
>
> <b>Setting Shared Goals and Expectations</b>
>
> Setting the right expectations is critical for meeting deadlines and task completion. To this end, we work according to the following principles:
>
> - We emphasize that the application owners, not SREs, are directly responsible for making changes to an application.
> - SRE engagement is for company-wide benefit. Any new automation or tooling should improve common tools and automation used across the company and avoid one-off script development.
> - SREs should give the developer team a heads up about any new processes the engagement might introduce (for example, load testing).
> - The engagements may <a id="ref-idm140087952684464"></a>involve Application Readiness Reviews (ARRs) and Production <a id="ref-idm140087952671120"></a>Readiness Reviews (PRRs), as described in [Chapter 32](http://bit.ly/2Lc14wG) of <em>Site Reliability Engineering</em>. Proposed changes from ARR and PRR must be prioritized jointly by the developers and the SREs.
> - SREs are not traditional operations engineers. They do not support manual work such as running a job for deployment.
>
> When we set shared goals, we write them jointly with the development team and divide the goals into milestones. If you are an Agile-based company, you might write [epics](http://bit.ly/2LOwI4u) or stories. The SRE team can then map those goals into their own backlog.
>
> Our common pattern when setting goals is to:
>
> 1. Define the scope of the engagement.
>
>    - <strong>Example 1:</strong> In the next quarter, I want all members of my team to handle GKE/GAE deployments, become comfortable with production environments, and be able to handle a production outage.
>    - <strong>Example 2:</strong> In the next quarter, I want SRE to work with the dev team to stabilize the app in terms of scaling and monitoring, and to develop runbooks and automation for outages.
> 2. Identify the end result success story, and call it out explicitly.
>
>    - <strong>Example:</strong> After the engagement, the product development team can handle our service outages in Google Kubernetes Engine without escalation.
>
> <b>Sprints and Communication</b>
>
> Any engagement with product development teams begins with a kickoff and planning meeting. Prior to kickoff, our SRE team reviews the application architecture and our shared goal to verify that the expected outcome is realistic within the given time frame. A joint planning meeting that creates epics and stories can be a good starting point for the engagement.
>
> A roadmap for this engagement might be:
>
> 1. Review the application architecture.
> 2. Define shared goals.
> 3. Hold the kickoff and planning session.
> 4. Implement development cycles to reach milestones.
> 5. Set up retrospectives to solicit engagement feedback.
> 6. Conduct Production Readiness Reviews.
> 7. Implement development cycles to reach milestones.
> 8. Plan and execute launches.
>
> We require that the teams define a feedback method and agree on its frequency. Both the SRE and development teams need feedback on what is working and what is not. For these engagements to be successful, we have found that providing a constant feedback loop outside of Agile sprint reviews via an agreed-upon method is useful—for example, setting up a biweekly retrospective or check-in with team managers. If an engagement isn’t working, we expect teams to not shy away from planning for disengagement.
>
> <b>Measuring Impact</b>
>
> We have found it important to measure the impact of the engagement to make sure that SREs are doing high-value work. We also measure the maturity level of each partner team so that the SREs can determine the most effective ways to work with them. One approach we adopted from working with Google’s Customer Reliability Engineering (CRE) team is to conduct a <em>point-in-time assessment</em> with leads of the product engineering team before starting the engagement.
>
> A point-in-time assessment consists of walking through a maturity matrix, gauging the maturity of the service along the various axes of concern to SRE (as described in [Chapter 32](http://bit.ly/2Lc14wG) of <em>Site Reliability Engineering</em>), and agreeing on scores for functional areas such as observability, capacity planning, change management, and incident response. This also helps tailor the engagement more appropriately after we learn more about the team’s strengths, weaknesses, and blind spots.
>
> After the engagement ends and the development team is performing on its own, we perform the assessment again to measure the value SRE added. If we have a maturity model in place, we measure against the model to see if the engagement results in a higher level of maturity. As the engagement comes to an end, we plan for a celebration!<a id="ref-idm140087952647584"></a><a id="ref-idm140087952642560"></a>
-->

> <a id="ref-shared_goals_sre_engagements_at_the_new_y"></a>
>
> **共同目标：纽约时报的 SRE 参与**
>
> <em>by Surya Prashanth Sanagavarapu (New York Times)</em>
>
> 在我们的组织中，SRE 资源在云迁移、生产加速和向容器迁移的应用程序方面需求量很大。此外，SRE 团队有自己的积压工作要处理。面对有限的资源，这些相互竞争的优先事项为 SRE 团队定义了成功。虽然招聘 SRE 是解决 SRE 时间需求的一种明显方式，但并非每个团队都有奢侈、经验或时间去做。
>
> <em>纽约时报</em>的 SRE 职能的核心使命是<em>赋予产品开发团队</em>的工具和流程，以最大限度地提高可靠性和支持我们的新闻编辑室的应用程序的韧性，从而使高质量的新闻向读者分发。我们采用了 <em>共享目标模型</em>来在减少自动化积压和与其他团队互动之间取得平衡。
>
> 在与团队互动之前，我们会查看我们当前季度/年份的整体积压情况，并明确定义其工作项目和类别。例如，我们的积压项目可能包括：
>
> - 添加自动化以通过点击应用程序的服务状态终结点来设置基线监控和告警。
> - 实现更可靠和/或更快的构建流水线。
>
> 当团队向 SRE 寻求帮助时，我们在优先考虑请求时考虑的因素之一是联合参与是否有助于减少我们的积压。
>
> <b>定义参与</b>
>
> 我们的 SRE 根据两种不同的模型与产品开发团队合作：
>
> - 全职基础
> - 相当简短和受约束的项目的兼职基础
>
> 我们根据 SRE 团队的带宽定义参与类型。对于全职参与，我们更喜欢将 SRE 嵌入到产品开发团队中。这有助于提供专注和时间来减轻产品工程团队的一些负担。随着开发人员对 SRE 技能和能力的提升，SRE 和产品团队有最大的时间相互了解。对于长期业务，我们优先考虑最适合我们公司战略的应用程序。
>
> 在定义参与范围时，我们尝试衡量团队或与 SRE 实践相关的应用的成熟度。我们发现，在考虑 SRE 实践和原则时，不同的团队处于不同的成熟水平。我们正在努力应用应用成熟度模型来提供帮助。
>
> <b>设定共同的目标和期望</b>
>
> 设定正确的期望对于满足最后期限和任务完成至关重要。为此，我们按照以下原则工作：
>
> - 我们强调应用程序所有者而不是 SRE 直接负责对应用程序进行更改。
> - SRE 参与是为了全公司的利益。任何新的自动化或工具都应该改进整个公司使用的通用工具和自动化，并避免一次性的脚本开发。
> - SRE 应该让开发人员团队了解参与可能引入的任何新流程（例如，负载测试）。
> - 订婚可能<a id="ref-idm140087952684464"></a>涉及申请准备审查（ARRs）和生产<a id="ref-idm140087952671120"></a>准备情况审查（PRR），如在[第 32 章](http://bit.ly/2Lc14wG)的<em>斯雷</em>。来自 ARR 和 PRR 的建议更改必须由开发人员和 SRE 共同优先考虑。
> - SRE 不是传统的运营工程师。它们不支持手动工作，例如运行作业以进行部署。
>
> 当我们设定共同目标时，我们与开发团队共同编写它们，并将目标划分为里程碑。如果你是一家以敏捷为基础的公司，你可能会写 [Epics](http://bit.ly/2LOwI4u) 或故事。然后，SRE 团队可以将这些目标映射到他们自己的积压中。
>
> 我们在设定目标时的共同模式是：
>
> 1. 定义参与范围。
>
>    - <strong>示例 1：</strong> 在下个季度，我希望我的团队的所有成员都能够处理 GKE/GAE 部署，对生产环境感到自在，并且能够处理生产中断。
>    - <strong>示例 2：</strong> 在下个季度，我希望 SRE 与开发团队合作，在扩展和监控方面稳定应用程序，并开发 Runbooks 和用于中断的自动化。
> 2. 确定最终结果的成功故事，并明确指出。
>
>    - <strong>示例：</strong> 参与后，产品开发团队可以在 Google Kubernetes Engine 中处理我们的服务中断而不会升级。
>
> <b>冲刺和沟通</b>
>
> 与产品开发团队的任何联系都始于启动和计划会议。在开球之前，我们的 SRE 团队审查了应用程序架构和我们的共同目标，以验证预期结果在给定的时间范围内是否真实。创建史诗和故事的联合计划会议可以成为参与的良好起点。
>
> 此参与的路线图可能是：
>
> 1. 查看应用程序架构。
> 2. 定义共享目标。
> 3. 举行开球和计划会议。
> 4. 实施开发周期以达到里程碑。
> 5. 设置追溯以征求参与反馈。
> 6. 进行生产就绪评审。
> 7. 实施开发周期以达到里程碑。
> 8. 计划和执行发射。
>
> 我们要求团队定义反馈方法并就其频率达成一致。SRE 和开发团队都需要关于什么有效，哪些无效的反馈。为了使这些参与成功，我们发现通过商定的方法在敏捷 Sprint 审查之外提供恒定的反馈循环是有用的——例如，设置每两周一次的回顾或与团队经理签到。如果敬业度不起作用，我们希望团队不会回避计划脱离计划。
>
> <b>测量影响</b>
>
> 我们发现衡量参与的影响以确保 SRE 正在做高价值的工作很重要。我们还衡量每个合作伙伴团队的成熟度水平，以便 SRE 可以确定与他们合作的最有效方式。我们与 Google 的客户可靠性工程（CRE） 团队合作采用的一种方法是在开始参与之前与产品工程团队的线索进行 <em>时间点评估</em>。
>
> 时间点评估包括遍历成熟度矩阵，沿着 SRE 的各个关注轴测量服务的成熟度（如 [章节 32](http://bit.ly/2Lc14wG) 中所述 <em>SRE</em>），并就可观测性、容量规划、变更管理和事件响应等功能领域的分数达成一致。在我们更多地了解团队的优势、劣势和盲点后，这也有助于更适当地调整参与度。
>
> 在参与结束并且开发团队自己执行后，我们再次执行评估以衡量 SRE 增加的价值。如果我们有一个成熟度模型，我们会根据模型来衡量，看看参与度是否会导致更高的成熟度。随着订婚的结束，我们计划庆祝！<a id="ref-idm140087952647584"></a><a id="ref-idm140087952642560"></a>

<!-- English original
<a id="ref-setting_ground_rules"></a>
-->

<a id="ref-setting_ground_rules"></a>

<!-- English original
<a id="sec-13"></a>
-->

<a id="sec-13"></a>

<!-- English original
### Setting Ground Rules
-->

### 制定基本规则

<!-- English original
At Google, every SRE team has two<a id="ref-idm140087952638768"></a> major goals:
-->

在 Google，每个 SRE 团队都有两个<a id="ref-idm140087952638768"></a> 主要目标：

<!-- English original
**Short term**
-->

**短期**

<!-- English original
Fulfill the product’s business needs by providing an operationally stable system that is available and scales with demand, with an eye on maintainability.<a id="ref-idm140087952635376"></a>
-->

通过提供一个可使用的稳定的操作系统，满足需求，同时关注可维护性，满足产品的业务需求。<a id="ref-idm140087952635376"></a>

<!-- English original
**Long term**
-->

**长期**

<!-- English original
Optimize service operations to a level where ongoing human work is no longer needed,<a id="ref-idm140087952631280"></a> so the SRE team can move on to work on the next high-value engagement.
-->

将服务运营优化到不再需要持续的人工工作的水平，<a id="ref-idm140087952631280"></a> 以便 SRE 团队可以继续进行下一个高价值的参与。

<!-- English original
To this end, the teams should agree upon some principles of cooperation, such as:
-->

为此，团队应就一些合作原则达成一致，例如：

<!-- English original
- Definitions of (and a hard limit on) operational work.
- An agreed-upon and measured SLO for the service that is used to prioritize engineering work for both the developer and SRE teams. <a id="ref-idm140087952628096"></a>You <em>can</em> start without an SLO in place, but our experience shows that not establishing this context from the beginning of the relationship means you’ll have to backtrack to this step later. For an example of how engineering work proceeds less than ideally in the absence of an SLO, see [“Case Study 1: Scaling Waze—From Ad Hoc to Planned Change”](21-organizational-change-management-in-sre.md#ref-case_study_1_scaling_wazeem_dashfrom_ad_h).
- An agreed-upon quarterly error budget that determines release velocity and other safety parameters, such as excess service capacity to handle unexpected usage growth.<a id="ref-idm140087952624064"></a>
- Developer involvement in daily operations to ensure that ongoing issues are visible, and that fixing their root causes is prioritized.<a id="ref-idm140087952619920"></a>
-->

- 运维工作的定义（和硬限制）。
- 用于服务的商定和测量的 SLO，用于为开发人员和 SRE 团队确定工程工作的优先级。<a id="ref-idm140087952628096"></a>你 <em>可以</em> 在没有 SLO 的情况下开始，但我们的经验表明，从关系开始就没有建立这种上下文意味着你将不得不在以后回溯到这一步。有关在没有 SLO 的情况下工程工作的进展情况的示例，请参见 [“案例研究 1：缩放 Waze——从临时到计划的变化”](21-organizational-change-management-in-sre.md#ref-case_study_1_scaling_wazeem_dashfrom_ad_h)。
- 商定的季度错误预算，确定释放速度和其他安全参数，例如处理意外使用增长的过剩服务能力。<a id="ref-idm140087952624064"></a>
- 开发人员参与日常运营，以确保持续的问题可见，并确定其根本原因的优先顺序。<a id="ref-idm140087952619920"></a>

<!-- English original
<a id="ref-planning_and_executing"></a>
-->

<a id="ref-planning_and_executing"></a>

<!-- English original
<a id="sec-14"></a>
-->

<a id="sec-14"></a>

<!-- English original
### Planning and Executing
-->

### 规划与执行

<!-- English original
Proactive planning and coordinated execution ensure that SRE teams meet expectations and product goals while optimizing operations and reducing operational cost.<a id="ref-idm140087952617504"></a> We suggest <a id="ref-idm140087952615712"></a>planning at two (connected) levels:
-->

积极的计划和协调执行确保 SRE 团队在优化运营和降低运营成本的同时满足期望和产品目标。<a id="ref-idm140087952617504"></a> 我们建议<a id="ref-idm140087952615712"></a>在两个（连接）级别进行规划：

<!-- English original
- With developer leadership, set priorities for products and services and publish yearly roadmaps.
- Review and update roadmaps on a regular basis, <a id="ref-idm140087952610960"></a>and derive goals (quarterly or otherwise) that line up with the roadmap.
-->

- 在开发人员的领导下，确定产品和服务的优先级，并发布年度路线图。
- 定期查看和更新路线图，<a id="ref-idm140087952610960"></a>并得出与路线图一致的目标（季度或其他）。

<!-- English original
Roadmaps ensure that each team has a long-term time horizon of clear, high-impact work. There can be good reasons to forego roadmaps (for example, if the development organization is changing too quickly). However, in a stable environment, the absence of a roadmap may be a signal that the SRE team can merge with another team, move service management work back to the development teams, expand scope, or dissolve.
-->

路线图确保每个团队都有清晰、高影响力的长期工作时间。有充分的理由放弃路线图（例如，如果开发组织变化太快）。但是，在稳定的环境中，没有路线图可能是 SRE 团队可以与另一个团队合并、将服务管理工作移回开发团队、扩大范围或解散的信号。

<!-- English original
Holding ongoing strategy conversations with developer leadership helps to quickly identify shifts in focus, discuss new opportunities for SRE to add value to the business, or stop activities that are not cost-effective for the product.
-->

与开发人员领导进行持续的战略对话有助于快速识别焦点转变，讨论 SRE 为业务增加价值的新机会，或停止对产品不具有成本效益的活动。

<!-- English original
Roadmaps can focus on more than just improving the product. They can also address how to apply and improve common SRE technologies and processes to drive down operational cost.<a id="ref-idm140087952609216"></a><a id="ref-idm140087952604320"></a>
-->

路线图可以关注的不仅仅是改进产品。他们还可以解决如何应用和改进常见的 SRE 技术和流程以降低运营成本。<a id="ref-idm140087952609216"></a><a id="ref-idm140087952604320"></a>

<!-- English original
<a id="ref-sustaining_an_effective_ongoing_relations"></a>
-->

<a id="ref-sustaining_an_effective_ongoing_relations"></a>

<!-- English original
<a id="sec-15"></a>
-->

<a id="sec-15"></a>

<!-- English original
## Sustaining an Effective Ongoing Relationship
-->

## 维持有效的长期协作

<!-- English original
Healthy and effective relationships require ongoing effort.<a id="ref-ix_relsus"></a> The strategies outlined in this section have worked well for us.<a id="ref-ix_devSREsus"></a><a id="ref-ix_SREengrelsus"></a>
-->

健康和有效的关系需要持续的努力。<a id="ref-ix_relsus"></a> 本节概述的策略对我们很有效。<a id="ref-ix_devSREsus"></a><a id="ref-ix_SREengrelsus"></a>

<!-- English original
<a id="ref-investing_time_in_working_better_together"></a>
-->

<a id="ref-investing_time_in_working_better_together"></a>

<!-- English original
<a id="sec-16"></a>
-->

<a id="sec-16"></a>

<!-- English original
### Investing Time in Working Better Together
-->

### 投入时间改进协作方式

<!-- English original
The simple act of spending time with each other helps SREs and developers collaborate more effectively. We recommend that SREs meet regularly with their counterparts for the services they run. It’s also a good idea for SREs to meet periodically with other SRE teams who run services that either send traffic to the service or provide common infrastructure that the service uses. The SRE team can then escalate confidently and quickly during outages or disagreements because the teams know each other and have already set expectations of how escalations should be initiated and managed.
-->

SRE 和开发人员只要多花些时间相处，就能更好地协作。我们建议 SRE 定期与所负责服务的开发人员见面。对于向该服务发送流量的上游服务，以及该服务所依赖的公共基础设施，也值得定期与负责它们的 SRE 团队交流。各团队彼此熟悉，事先约定了如何发起和处理升级请求，遇到服务中断或意见分歧时，SRE 团队就能放心地迅速升级处理。

<!-- English original
<a id="ref-maintaining_an_open_line_of_communication"></a>
-->

<a id="ref-maintaining_an_open_line_of_communication"></a>

<!-- English original
<a id="sec-17"></a>
-->

<a id="sec-17"></a>

<!-- English original
### Maintaining an Open Line of Communication
-->

### 保持沟通渠道畅通

<!-- English original
In addition to the day-to-day communication between teams, we’ve found a couple methods of more formal information exchange to be particularly helpful over the course of the engagement.<a id="ref-idm140087952594528"></a>
-->

除了团队之间的日常交流外，我们还发现一些更正式的信息交换方法在参与过程中特别有帮助。<a id="ref-idm140087952594528"></a>

<!-- English original
SREs can give a quarterly “state of production” talk to product development leadership to help them understand where they should invest resources and how exactly SRE is helping their product or service. In a similar vein, developers can give a periodic “state of the product” talk to the SRE team or involve SRE in the developer team’s executive presentations. This gives the SRE team an overview of what the developer team has accomplished over the last quarter (and lets the SREs see how their own work enabled that). It also provides an update on where the product is going over the next few quarters, and where the product lead sees SRE engaging to make that happen.
-->

SRE 可以与产品开发领导进行季度“生产状态”演讲，以帮助他们了解他们应该在哪里投资资源以及 SRE 究竟如何帮助他们的产品或服务。类似地，开发人员可以定期向 SRE 团队进行“产品状态”演讲，或让 SRE 参与开发人员团队的执行演示。这让 SRE 团队概述了开发人员团队在上个季度取得的成就（并让 SRE 了解他们自己的工作是如何实现的）。它还提供了有关产品在未来几个季度的发展方向以及产品负责人认为 SRE 能够实现这一目标的最新信息。

<!-- English original
<a id="ref-performing_regular_service_reviews"></a>
-->

<a id="ref-performing_regular_service_reviews"></a>

<!-- English original
<a id="sec-18"></a>
-->

<a id="sec-18"></a>

<!-- English original
### Performing Regular Service Reviews
-->

### 定期开展服务评审

<!-- English original
As the decision makers for the service’s future, the SRE and developer team leads responsible for the service should meet face-to-face at least once a year.<a id="ref-idm140087952592640"></a> Meeting more frequently than this can be challenging—for example, because it may involve intercontinental travel. During this meeting, we typically share our roadmaps for the next 12–18 months and discuss new projects and launches.
-->

作为服务未来的决策者，负责该服务的 SRE 和开发人员团队应至少每年面对面一次面对面。<a id="ref-idm140087952592640"></a> 比这更频繁地见面可能具有挑战性——例如，因为它可能涉及洲际旅行。在这次会议上，我们通常会分享未来 12-18 个月的路线图，并讨论新项目和发布。

<!-- English original
SRE teams sometimes facilitate a retrospective exercise, where the leads discuss what the teams want to <em>stop doing</em>, <em>keep doing</em>, and <em>start doing</em>. Items can appear in more than one area, and all opinions are valid. These sessions need active facilitation because the best results come from full-team participation. This is often rated the most useful session in the service meeting because it yields details that can drive significant service changes.
-->

SRE 团队有时会促进回顾性练习，其中负责人讨论团队想要 <em>停止做什么</em>、<em>继续做</em> 和 <em>开始做</em>。项目可以出现在不止一种区域，所有意见都是有效的。这些会议需要积极的促进，因为最好的结果来自全团队的参与。这通常被评为服务会议中最有用的会话，因为它会产生可以推动重大服务更改的详细信息。

<!-- English original
<a id="ref-reassessing_when_ground_rules_start_to_sl"></a>
-->

<a id="ref-reassessing_when_ground_rules_start_to_sl"></a>

<!-- English original
<a id="sec-19"></a>
-->

<a id="sec-19"></a>

<!-- English original
### Reassessing When Ground Rules Start to Slip
-->

### 基本规则逐渐失效时重新评估

<!-- English original
If cooperation in any of the agreed-upon areas (see [“Setting Ground Rules”](#ref-setting_ground_rules)) begins to regress, both developers and SRE need to change priorities to get the service back in shape. We have found that, depending on the urgency, this can mean any of the following:
-->

如果任何商定领域的合作（参见 [“制定基本规则”](#ref-setting_ground_rules)）开始退步，开发商和 SRE 都需要改变优先级以使服务恢复正常。我们发现，根据紧迫性，这可能意味着以下任何一种：

<!-- English original
- The teams identify specific engineers who must drop their lower-priority tasks to focus on the regression.<a id="ref-idm140087952583744"></a>
- Both teams call a “reliability hackathon,” but usual team priorities continue outside of the hackathon days.
- A feature freeze is declared and the majority of both teams focus on resolving the regression.
- Technical leadership determines that the reliability of the product is at acute risk, and the teams call an “all hands on deck” response.
-->

- 这些团队确定了特定的工程师，他们必须放弃低优先级的任务来专注于回归。<a id="ref-idm140087952583744"></a>
- 两个团队都称之为“可靠性黑客马拉松”，但通常的团队优先事项在黑客马拉松日之外继续进行。
- 声明了特征冻结，并且两个团队的大多数都专注于解决回归。
- 技术领导确定产品的可靠性处于严重风险中，团队呼吁“全力以赴”响应。

<!-- English original
<a id="ref-adjusting_priorities_according_to_your_sl"></a>
-->

<a id="ref-adjusting_priorities_according_to_your_sl"></a>

<!-- English original
<a id="sec-20"></a>
-->

<a id="sec-20"></a>

<!-- English original
### Adjusting Priorities According to Your SLOs and Error Budget
-->

### 根据 SLO 和错误预算调整优先级

<!-- English original
The subtle art of crafting a well-defined SLO helps a team prioritize appropriately. If a <a id="ref-idm140087952571600"></a>service is in danger of missing the SLO or has exhausted the error budget, <a id="ref-idm140087952570640"></a>both teams can work with high priority to get the service back into safety. <a id="ref-idm140087952569136"></a>They can address the situation through both tactical measures (for example, overprovisioning to address traffic-related performance regressions) and more strategic software fixes (such as optimizations, caching, and graceful degradation).
-->

制作明确定义的 SLO 的微妙艺术有助于团队适当地确定优先级。如果 <a id="ref-idm140087952571600"></a> 服务有错过 SLO 或耗尽错误预算的危险，<a id="ref-idm140087952570640"></a> 两个团队都可以优先工作以使服务恢复安全。<a id="ref-idm140087952569136"></a>他们可以通过战术措施（例如，过度配置以解决与流量相关的性能回归）和更具战略性的软件修复（例如优化、缓存和优雅降级）来解决这种情况。

<!-- English original
If a service is well within SLO and has ample error budget left, we recommend using the spare error budget to increase feature velocity rather than spending overproportional efforts on service improvements.
-->

如果服务在 SLO 中并且有足够的错误预算，我们建议使用备用错误预算来提高特征速度，而不是将过度比例的精力用于服务改进。

<!-- English original
<a id="ref-handling_mistakes_appropriately"></a>
-->

<a id="ref-handling_mistakes_appropriately"></a>

<!-- English original
<a id="sec-21"></a>
-->

<a id="sec-21"></a>

<!-- English original
### Handling Mistakes Appropriately
-->

### 妥善处理失误

<!-- English original
Humans inevitably make mistakes. <a id="ref-idm140087952566176"></a><a id="ref-idm140087952565328"></a>Consistent with our [postmortem culture](http://bit.ly/2J2Po2W), we don’t blame people, and instead focus on system behavior. Your mileage may vary, but we have had success with the following tactics.
-->

人类不可避免地会犯错误。<a id="ref-idm140087952566176"></a><a id="ref-idm140087952565328"></a>与我们的 [事后复盘文化](http://bit.ly/2J2Po2W) 一致，我们不责怪人，而是专注于系统行为。你的里程可能会有所不同，但我们在以下策略方面取得了成功。

<!-- English original
<a id="ref-sleep_on_it"></a>
-->

<a id="ref-sleep_on_it"></a>

<!-- English original
<a id="sec-22"></a>
-->

<a id="sec-22"></a>

<!-- English original
#### Sleep on it
-->

#### 先冷静一晚

<!-- English original
If possible, don’t conduct follow-up conversations when you’re tired or emotions are high. During high-stress situations, people can easily misinterpret tone in written communication like emails. Readers will remember how the words made them feel, not necessarily what was written. When you’re communicating across locations, it’s often worth the time to set up a video chat so that you can see facial expressions and hear the tone of voice that helps disambiguate words.
-->

如果可能的话，不要在你累了或情绪高涨时进行后续对话。在高压力情况下，人们很容易在电子邮件等书面交流中误解语气。读者会记住这些词的感受，而不一定是所写的。当你在不同地点进行交流时，通常值得花时间设置视频聊天，以便你可以看到面部表情并听到有助于消除单词歧义的语气。

<!-- English original
<a id="ref-meet_in_person_left_parenthesisor_as_clos"></a>
-->

<a id="ref-meet_in_person_left_parenthesisor_as_clos"></a>

<!-- English original
<a id="sec-23"></a>
-->

<a id="sec-23"></a>

<!-- English original
#### Meet in person (or as close to it as possible) to resolve issues
-->

#### 尽量当面解决问题

<!-- English original
Interactions conducted solely via code reviews or documentation can quickly become drawn out and frustrating.<a id="ref-idm140087952553712"></a> When a behavior or decision from another team is at odds with our expectations, we talk with them about our assumptions and ask about missing context.
-->

仅通过代码审查或文档进行的交互会很快变得冗长和令人沮丧。<a id="ref-idm140087952553712"></a> 当另一个团队的行为或决定与我们的期望不一致时，我们会与他们讨论我们的假设并询问缺少的上下文。

<!-- English original
<a id="ref-be_positive"></a>
-->

<a id="ref-be_positive"></a>

<!-- English original
<a id="sec-24"></a>
-->

<a id="sec-24"></a>

<!-- English original
#### Be positive
-->

#### 保持积极态度

<!-- English original
Thank people for their positive behaviors.<a id="ref-idm140087952556416"></a> Doing so can be simple—for example, during code reviews, design reviews, and failure scenario training, we ask engineers to call out what was good and explain why. You might also recognize good code comments or thank people for their time when they invest in a rigorous design review.
-->

感谢人们的积极行为。<a id="ref-idm140087952556416"></a> 这样做很简单——例如，在代码审查、设计审查和故障场景培训期间，我们要求工程师指出什么是好的并解释原因。你可能还会认出良好的代码评论或感谢人们在投资严格的设计审查时所花费的时间。

<!-- English original
<a id="ref-understand_differences_in_communication"></a>
-->

<a id="ref-understand_differences_in_communication"></a>

<!-- English original
<a id="sec-25"></a>
-->

<a id="sec-25"></a>

<!-- English original
#### Understand differences in communication
-->

#### 理解沟通方式的差异

<!-- English original
Different teams have different<a id="ref-idm140087952554912"></a> internal expectations for how information is disseminated.<a id="ref-idm140087952549984"></a> Understanding these <a id="ref-idm140087952551136"></a>differences can help strengthen <a id="ref-idm140087952545904"></a>relationships.
-->

不同的团队对信息传播方式的内部期望不同<a id="ref-idm140087952554912"></a>。<a id="ref-idm140087952549984"></a> 了解这些 <a id="ref-idm140087952551136"></a> 差异有助于加强 <a id="ref-idm140087952545904"></a> 关系。

<!-- English original
<a id="ref-scaling_sre_to_larger_environments"></a>
-->

<a id="ref-scaling_sre_to_larger_environments"></a>

<!-- English original
<a id="sec-26"></a>
-->

<a id="sec-26"></a>

<!-- English original
## Scaling SRE to Larger Environments
-->

## 在更大的环境中推广 SRE

<!-- English original
The scenarios we’ve discussed so far involve a single SRE team, a single developer team, and one service. <a id="ref-ix_scaleSRE"></a><a id="ref-ix_SREengscale"></a>Larger companies, or even small companies that use a microservices model, may need to scale some or all of these numbers.
-->

到目前为止，我们讨论过的场景涉及单个 SRE 团队、一个开发人员团队和一个服务。<a id="ref-ix_scaleSRE"></a><a id="ref-ix_SREengscale"></a>大型公司，甚至使用微服务模型的小公司，可能需要扩展这些数字中的一部分或全部。

<!-- English original
<a id="ref-supporting_multiple_services_with_a_singl"></a>
-->

<a id="ref-supporting_multiple_services_with_a_singl"></a>

<!-- English original
<a id="sec-27"></a>
-->

<a id="sec-27"></a>

<!-- English original
### Supporting Multiple Services with a Single SRE Team
-->

### 由一个 SRE 团队支持多项服务

<!-- English original
Because SREs have specialized skills and are a scarce resource, <a id="ref-idm140087952535408"></a>Google generally maintains an SRE-to-developer ratio of &lt; 10%.<a id="ref-idm140087952533936"></a> Therefore, one SRE team commonly works with multiple developer teams in their product area (PA).<a id="ref-idm140087952531488"></a>
-->

SRE 工程师具备专门技能，人数有限，<a id="ref-idm140087952535408"></a>因此 Google 的 SRE 工程师与开发人员的人数之比通常低于 10%。<a id="ref-idm140087952533936"></a>一个 SRE 团队往往要与同一产品领域（PA）内的多个开发团队合作。<a id="ref-idm140087952531488"></a>

<!-- English original
If SREs are scarce relative to the number of services that merit SRE support, an SRE team can focus their efforts on one service, or on a few services from a small number of developer teams.
-->

如果 SRE 相对于支持 SRE 支持的服务数量很少，则 SRE 团队可以将精力集中在一项服务上，或者来自少数开发团队的一些服务上。

<!-- English original
In our experience, you can scale limited SRE resources to many services if those services have the following characteristics:
-->

根据我们的经验，如果这些服务具有以下特征，你可以将有限的 SRE 资源扩展到许多服务：

<!-- English original
- Services are part of a single product. This provides end-to-end ownership of the user experience and alignment with the user.
- Services are built on similar tech stacks. This minimizes cognitive load and enables effective reuse of technical skills.
- Services are built by the same developer team or a small number of related developer teams. This minimizes the number of relationships and makes it easier to align priorities.
-->

- 服务是单一产品的一部分。这提供了用户体验的端到端所有权并与用户保持一致。
- 服务建立在类似的技术堆栈上。这可以最大限度地减少认知负荷，并能够有效地重用技术技能。
- 服务由同一个开发人员团队或少数相关开发团队构建。这最大限度地减少了关系的数量，使优先级更容易对齐。

<!-- English original
<a id="ref-structuring_a_multiple_sre_team_environme"></a>
-->

<a id="ref-structuring_a_multiple_sre_team_environme"></a>

<!-- English original
<a id="sec-28"></a>
-->

<a id="sec-28"></a>

<!-- English original
### Structuring a Multiple SRE Team Environment
-->

### 组织多个 SRE 团队

<!-- English original
If your company is big enough to have multiple SRE teams, and <a id="ref-idm140087952523888"></a>perhaps multiple products, you need to choose a structure for how SRE and the product groups relate.
-->

如果你的公司足够大，可以拥有多个 SRE 团队，并且 <a id="ref-idm140087952523888"></a> 可能有多个产品，你需要选择 SRE 和产品组的关系结构。

<!-- English original
Within Google, we support a complex developer organization. As shown in [Figure 18-2](#ref-large_scale_dev_to_sre_team_relationships), each PA consists of multiple product groups that each contain multiple products. The SRE organization shadows the developer organization hierarchically, with shared priorities and best practices at each level. This model works when all teams in a group, or all groups in a PA, share the same or similar specific business goals, and when every product group has both a product leader and an SRE lead.
-->

在 Google 中，我们支持复杂的开发人员组织。如[图 18-2](#ref-large_scale_dev_to_sre_team_relationships) 所示，每个 PA 由多个产品组组成，每个产品组包含多个产品。SRE 组织在分层上对开发人员组织进行了分层，并在每个级别上都有共同的优先事项和最佳实践。当组中的所有团队或 PA 中的所有组共享相同或相似的特定业务目标时，以及每个产品组都有产品领导者和 SRE 领导者时，此模型有效。

<!-- English original
<a id="ref-large_scale_dev_to_sre_team_relationships"></a>
-->

<a id="ref-large_scale_dev_to_sre_team_relationships"></a>

<!-- English original
![Large-scale dev-to-SRE team relationships (per product area)](assets/tsrw_1802.png)
-->

![大规模开发到 SRE 的团队关系（每个产品区域）](assets/tsrw_1802.png)

<!-- English original
<em>Figure 18-2. Large-scale developer-to-SRE team relationships (per product area)</em>
-->

<em>图 18-2　大型开发人员与 SRE 团队关系（每个产品区域）</em>

<!-- English original
If your organization has multiple SRE teams, you’ll need to group them in some way. The two main approaches we’ve seen work well are:
-->

如果你的组织有多个 SRE 团队，你需要以某种方式对它们进行分组。我们看到的两种主要方法是：

<!-- English original
- Group the teams within a product, so they don’t have to coordinate with too many different developer teams.
- Group the teams within a technology stack (e.g., “storage” or “networking”).
-->

- 在产品中对团队进行分组，因此他们不必与太多不同的开发人员团队进行协调。
- 将团队分组在技术堆栈中（例如，“存储”或“网络”）。

<!-- English original
To prevent churn in SRE teams during developer reorgs, we recommend organizing SRE teams according to technology rather than developer PA reporting structure. For example, many teams that support storage systems are structured and operate in the same way. Grouping storage systems in technology-focused product groups may make more sense even if they come from different parts of the developer organization.
-->

为了防止在开发人员重组期间 SRE 团队中的流失，我们建议根据技术而不是开发人员 PA 报告结构来组织 SRE 团队。例如，许多支持存储系统的团队的结构和运行方式相同。即使它们来自开发人员组织的不同部分，在以技术为重点的产品组中对存储系统进行分组可能更有意义。

<!-- English original
<a id="ref-adapting_sre_team_structures_to_changing"></a>
-->

<a id="ref-adapting_sre_team_structures_to_changing"></a>

<!-- English original
<a id="sec-29"></a>
-->

<a id="sec-29"></a>

<!-- English original
### Adapting SRE Team Structures to Changing Circumstances
-->

### 根据情况调整 SRE 团队结构

<!-- English original
If you need to modify the structure of your SRE teams to reflect changing <a id="ref-idm140087952512592"></a>PA needs, we recommend creating, splitting (sharding), merging, and dissolving SRE teams based on service needs and engineering and operational load. Each SRE team should have a clear charter that reflects their services, technology, and operations. When a single SRE team has too many services, rather than building new teams from scratch, we prefer to shard the existing team into multiple teams to transfer culture and grow existing leadership. Changes like this are inevitably disruptive to existing teams, so we’d recommend that you restructure teams only when necessary.
-->

如果你需要修改 SRE 团队的结构以反映不断变化的 <a id="ref-idm140087952512592"></a>PA 需求，我们建议根据服务需求、工程和运营负载创建、拆分（分片）、合并和解散 SRE 团队。每个 SRE 团队都应该有一个清晰的章程来反映他们的服务、技术和运营。当一个 SRE 团队拥有太多的服务时，我们宁愿将现有团队分成多个团队，以转移文化并发展现有的领导力。像这样的更改不可避免地会破坏现有团队，因此我们建议你仅在必要时重组团队。

<!-- English original
<a id="ref-running_cohesive_distributed_sre_teams"></a>
-->

<a id="ref-running_cohesive_distributed_sre_teams"></a>

<!-- English original
<a id="sec-30"></a>
-->

<a id="sec-30"></a>

<!-- English original
### Running Cohesive Distributed SRE Teams
-->

### 保持分布式 SRE 团队的凝聚力

<!-- English original
If you need to ensure 24/7 coverage and business continuity, and you have a global presence, it’s worth trying to distribute your SRE teams around the globe to provide even coverage.<a id="ref-idm140087952511472"></a><a id="ref-idm140087952501952"></a> If you have a number of globally distributed teams, we recommend colocating teams based upon adjacency and upon similarity of services and shared technology. We’ve found that singleton teams are generally less effective and more vulnerable to the effects of reorgs outside the team—we create such teams only if clearly defined business needs call for them and we’ve considered all other options.
-->

如果你需要确保 24/7 覆盖范围和业务连续性，并且你拥有全球影响力，那么值得尝试在全球范围内分发你的 SRE 团队以提供均匀的覆盖范围。<a id="ref-idm140087952511472"></a><a id="ref-idm140087952501952"></a> 如果你有多个全球分布的团队，我们建议根据邻接和服务和共享技术的相似性将团队置于同一位置。我们发现，单身团队通常效率较低，更容易受到团队外重组影响的影响——我们只有在明确定义的业务需求需要他们并且我们已经考虑了所有其他选择时才会创建这样的团队。

<!-- English original
Many companies don’t have the resources for full global coverage, but even if you’re split only across buildings (never mind continents), it’s important to create and maintain a two-location arrangement.
-->

许多公司没有资源进行全球覆盖，但即使你只在建筑物之间（更不用说大陆）进行拆分，创建和维护两地安排也很重要。

<!-- English original
It’s also important to create and maintain organizational standards that drive planning and execution and foster and maintain a shared team culture. To this end, we find it useful to gather the entire team in one physical location periodically—for example, at an org-wide summit every 12–18 months.
-->

创建和维护推动计划和执行以及培养和维护共享团队文化的组织标准也很重要。为此，我们发现定期将整个团队聚集在一个物理位置很有用——例如，每 12-18 个月在组织范围内的峰会上。

<!-- English original
Sometimes it doesn’t make sense for everyone on the team to own certain responsibilities—for example, conducting regular test restores from backups or implementing cross-company technical mandates. When balancing these responsibilities between a team’s distributed sites, keep the following strategies in mind:
-->

有时，团队中的每个人都必须承担某些职责是没有意义的——例如，从备份中进行定期测试还原或实施跨公司的技术任务。在团队分布式站点之间平衡这些职责时，请牢记以下策略：

<!-- English original
- Assign individual responsibilities to single locations, but rotate them regularly (e.g., yearly).
- Share every responsibility between locations, making an active effort to balance the involvement and workload.
- Don’t lock a responsibility to a single location for multiple years. We’ve found that the costs of this configuration ultimately outweigh the benefits. Although that location will tend to become really good at executing those responsibilities, this fosters an “us versus them” mentality, hinders distribution of knowledge, and presents a risk for business continuity.
-->

- 将个人职责分配给单个地点，但要定期轮值（例如，每年）。
- 分担地点之间的每一个责任，积极努力平衡参与和工作量。
- 多年内不要将责任锁定在单个位置。我们发现这种配置的成本最终超过了收益。尽管该位置将倾向于真正擅长履行这些责任，但这培养了“我们与他们”的心态，阻碍了知识的分发，并带来了业务连续性的风险。

<!-- English original
All of <a id="ref-idm140087952507072"></a>these strategies require locations to maintain tactical and strategic <a id="ref-idm140087952497280"></a>communication.
-->

所有 <a id="ref-idm140087952507072"></a>这些战略都需要地点来维持战术和战略 <a id="ref-idm140087952497280"></a> 沟通。

<!-- English original
<a id="ref-ending_the_relationship"></a>
-->

<a id="ref-ending_the_relationship"></a>

<!-- English original
<a id="sec-31"></a>
-->

<a id="sec-31"></a>

<!-- English original
## Ending the Relationship
-->

## 结束协作关系

<!-- English original
SRE engagements aren’t necessarily indefinite.<a id="ref-ix_SREengend"></a> SREs provide value by doing impactful engineering work.<a id="ref-ix_endSRE"></a> If the work is no longer impactful (i.e., the value proposition of an SRE engagement goes away), or if the majority of the work is no longer on the engineering (versus operations) side, you may need to revisit the ongoing SRE engagement. In general, individual SREs will move away from toil-heavy teams to teams with more interesting engineering work.
-->

SRE 参与不一定是无限的。<a id="ref-ix_SREengend"></a> SRE 通过做有影响力的工程工作来提供价值。<a id="ref-ix_endSRE"></a> 如果工作不再具有影响力（即 SRE 参与的价值主张消失），或者如果大部分工作不再是工程（与运营）方面，你可能需要重新审视正在进行的 SRE 参与。一般来说，个人 SRE 将从琐碎事务密集的团队转移到具有更有趣工程工作的团队。

<!-- English original
On a team level, you might hand back a service if SRE no longer provides sufficient business value to merit the costs. For example:
-->

在团队层面，如果 SRE 不再提供足够的业务价值来实现成本，你可能会交还服务。例如：

<!-- English original
- If a service has been optimized to a level where ongoing SRE engagement is no longer necessary
- If a service’s importance or relevance has diminished
- If a service is reaching end of life
-->

- 如果一项服务已优化到不再需要持续 SRE 参与的水平
- 如果一项服务的重要性或相关性降低
- 如果一项服务已到达生命尽头

<!-- English original
The following case studies demonstrate how two Google SRE engagement models ended. The first ends with largely positive results, while the other ends with a more nuanced outcome.
-->

以下案例研究展示了两个 Google SRE 参与模型如何结束。第一个以积极的结果结束，而另一个以更微妙的结果结束。

<!-- English original
<a id="ref-case_study_1_ares"></a>
-->

<a id="ref-case_study_1_ares"></a>

<!-- English original
<a id="sec-32"></a>
-->

<a id="sec-32"></a>

<!-- English original
### Case Study 1: Ares
-->

### 案例一：Ares

<!-- English original
Google’s Abuse SRE and Common Abuse Tool (CAT) teams <a id="ref-ix_AbuseSRECAT"></a>provided anti-abuse protection for most Google properties and worked with customer-facing products to keep users safe.<a id="ref-ix_endSREcs"></a> The Abuse SRE team applied engineering work to lower CAT’s operational support burden so that the developers were able to take a direct role in supporting their users. These users were the Googlers operating the properties defended by CAT, who had high expectations about the efficacy of CAT and its response time to problems or new threats.
-->

Google 的滥用 SRE 和常见滥用工具（CAT） 团队 <a id="ref-ix_AbuseSRECAT"></a>为大多数 Google 属性提供了反滥用保护，并与面向客户的产品合作以确保用户安全。<a id="ref-ix_endSREcs"></a> 滥用 SRE 团队应用工程工作来降低 CAT 的运营支持负担，以便开发人员能够直接在支持他们的用户方面发挥作用。这些用户是运营 CAT 保护的房产的 Google 人，他们对 CAT 的功效及其对问题或新威胁的响应时间寄予厚望。

<!-- English original
Efficient abuse fighting requires constant attention, rapid adaptive changes, and nimble flexibility in the face of new threats and attacks. These requirements clashed with the common SRE goals of reliable and planned feature development. CAT teams routinely needed to implement fast development and deploy new protections to properties under attack. However, Abuse SRE pushed back on requested changes, requesting more in-depth analysis of the consequences each new protection would have on the overall production system. Time constraints on consultations between teams and reviews compounded this tension.
-->

在面对新的威胁和攻击时，高效的滥用斗争需要持续的关注、快速的适应性变化和灵活的灵活性。这些要求与可靠和计划功能开发的共同 SRE 目标相冲突。Cat 团队通常需要实施快速开发并为受攻击的属性部署新的保护。然而，滥用 SRE 推迟了请求的更改，要求更深入地分析每种新保护将对整个生产系统产生的影响。团队和审查之间协商的时间限制加剧了这种紧张局势。

<!-- English original
To hopefully improve the situation, Abuse SRE and CAT leadership engaged in a multiyear project to create a dedicated infrastructure team within CAT. The newly formed “Ares” team had a mandate to unify abuse-fighting infrastructure for Google properties. This team was staffed by CAT engineers who had production infrastructure knowledge and experience building and running large services. The teams started an exchange program to transfer production management knowledge from Abuse SRE to the CAT infrastructure team members.
-->

为了有望改善这种情况，滥用 SRE 和 CAT 领导力参与了一个多年的项目，以在 Cat 中创建一个专门的基础设施团队。新成立的“Ares”团队负责统一 Google 物业的滥用基础设施。该团队由具有生产基础设施知识和建立和运行大型服务的经验的 CAT 工程师组成。这些团队启动了一项交换计划，将生产管理知识从滥用 SRE 转移到 Cat 基础设施团队成员。

<!-- English original
Abuse SREs taught the Ares team that the easiest way to launch a new service in production (when you’re already running large distributed services) is to minimize the additional cognitive load that the service imposes. To reduce this cognitive load, systems should be as homogeneous as possible. Deploying and managing a collection of production services together means they can share the same release structure, capacity planning, subservices for accessing storage, and so on. Following this advice, Ares redesigned the whole abuse-fighting stack, applying modularity concepts to shift toward a microservice model. They also built a new layer that provided abstractions for developers so that they didn’t have to worry about lower-level production details like monitoring, logging, and storage.
-->

滥用 SRE 告诉 Ares 团队，在生产中发布新服务的最简单方法（当你已经运行大型分布式服务时）是最大限度地减少服务带来的额外认知负荷。为了减少这种认知负荷，系统应该尽可能同质化。同时部署和管理一系列生产服务意味着它们可以共享相同的发布结构、容量规划、访问存储的子服务等。按照这个建议，Ares 重新设计了整个抗滥用堆栈，应用模块化概念转向微服务模型。他们还构建了一个新层，为开发人员提供抽象，这样他们就不必担心监控、日志记录和存储等低级生产细节。

<!-- English original
At this point, the Ares team started to act more like an SRE team for CAT by administering the new abuse-fighting infrastructure. Meanwhile, Abuse SRE focused on the production deployment and efficient day-to-day operation of the overall abuse-fighting infrastructure.
-->

在这一点上，Ares 团队开始通过管理新的抗滥用基础设施来更像是 CAT 的 SRE 团队。与此同时，滥用 SRE 专注于整个抗滥用基础设施的生产部署和高效的日常运营。

<!-- English original
Collaboration between the Ares engineers and Abuse SRE resulted in the following improvements:
-->

ARES 工程师与 Ass SRE 之间的协作实现了以下改进：

<!-- English original
- Because the CAT team now had “in-house” production experts that were also experts in abuse fighting, Abuse SRE no longer had to vet new feature integration. This greatly reduced time to production for new features. At the same time, the CAT team’s developer velocity increased because the new infrastructure abstracted away production management details.
- The Abuse SRE team now had many fewer requests from the CAT team to launch new features, as most of the requests did not require infrastructure changes. The team also needed less knowledge to evaluate the impact of a new feature, since infrastructure changes were rarely required. When infrastructure changes were necessary, Abuse SRE only needed to clarify the implications on the infrastructure rather than specific feature functionality.
- Products that needed to integrate with abuse-fighting infrastructure had a faster and more predictable turnaround time since a product integration was now equivalent in effort to a feature launch.
-->

- 因为 Cat 团队现在拥有“内部”生产专家，他们也是滥用斗争的专家，Assis SRE 不再需要审查新的功能集成。这大大缩短了生产新功能的时间。与此同时，Cat 团队的开发人员速度增加了，因为新的基础设施抽象出了生产管理的细节。
- 滥用 SRE 团队现在收到 Cat 团队发布新功能的请求要少得多，因为大多数请求都不需要更改基础设施。该团队还需要更少的知识来评估新功能的影响，因为很少需要更改基础设施。当需要更改基础设施时，仅需使用 SRE 来阐明对基础设施的影响，而不是特定的功能功能。
- 由于产品集成现在与功能发布相当，因此需要与滥用打击基础设施集成的产品具有更快、更可预测的周转时间。

<!-- English original
At the end of this project, Abuse SREs disengaged from directly supporting CAT, focusing instead on the underlying infrastructure. This did not compromise CAT’s reliability or overburden the CAT team with additional operational work; instead, it increased CAT’s overall development velocity.
-->

在这个项目结束时，滥用 SRE 与 CAT 直接支持，转而专注于底层基础设施。这并没有损害 Cat 的可靠性，也没有通过额外的操作工作使 Cat 团队负担过重；相反，它增加了 Cat 的整体发展速度。

<!-- English original
Currently, Ares protects users across a large number of Google properties. Since the team’s inception, SREs and product development have partnered to make collaborative decisions on how infrastructure will work in production. This partnership was only possible because the Ares effort created a sense of shared destiny.<a id="ref-idm140087952467152"></a><a id="ref-idm140087952466352"></a>
-->

目前，Ares 可以保护大量 Google 属性中的用户。自团队成立以来，SRE 和产品开发合作就基础设施在生产中的工作方式做出协作决策。这种伙伴关系之所以成为可能，是因为 Ares 的努力创造了一种共同的命运感。<a id="ref-idm140087952467152"></a><a id="ref-idm140087952466352"></a>

<!-- English original
<a id="ref-case_study_2_data_analysis_pipeline"></a>
-->

<a id="ref-case_study_2_data_analysis_pipeline"></a>

<!-- English original
<a id="sec-33"></a>
-->

<a id="sec-33"></a>

<!-- English original
### Case Study 2: Data Analysis Pipeline
-->

### 案例二：数据分析流水线

<!-- English original
Sometimes the cost of maintaining an SRE support relationship is higher than the value (perceived or measured) that SREs provide.<a id="ref-ix_dataanal"></a><a id="ref-idm140087952464000"></a> In these cases, it makes sense to end the relationship by disbanding the SRE team.<sup><a id="ref-ch18fn1-marker"></a>[1](#ref-ch18fn1)</sup>
-->

有时，维持 SRE 支持关系的成本高于 SRE 提供的价值（感知或测量）。<a id="ref-ix_dataanal"></a><a id="ref-idm140087952464000"></a> 在这些情况下，通过解散 SRE 团队来结束这种关系是有意义的。<sup><a id="ref-ch18fn1-marker"></a>[1](#ref-ch18fn1)</sup>

<!-- English original
When the value of a relationship declines over time, it is extremely difficult to identify a point in time when it makes sense to terminate that relationship. Two teams at Google that supported a revenue-critical data analysis pipeline had to face this challenge. Figuring out that a parting of the ways was appropriate was not a trivial task, especially after a decade of cooperation. In retrospect, we were able to identify several patterns within the team interaction that were strong indicators that we needed to reconsider the relationship between the SRE team and the product team.
-->

当关系的价值随着时间的推移而下降时，很难确定终止这种关系的时间点。Google 支持收入关键数据分析流水线的两个团队不得不面对这一挑战。弄清楚分道扬镳不是一项微不足道的任务，尤其是经过十年的合作。回想起来，我们能够识别团队互动中的几种模式，这些模式是我们需要重新考虑 SRE 团队和产品团队之间关系的有力指标。

<!-- English original
<a id="ref-pivot"></a>
-->

<a id="ref-pivot"></a>

<!-- English original
<a id="sec-34"></a>
-->

<a id="sec-34"></a>

<!-- English original
#### The pivot
-->

#### 转向

<!-- English original
Three years before the turndown, all involved parties recognized that their primary data analysis pipeline was running into scaling limitations. At that time, the developer team decided to start planning their new system and dedicated a small number of engineers to the new effort. As that effort began to coalesce, it made sense to deprioritize development of large, complex, or risky features for the existing system in favor of work on the new system. This had two important effects over time:
-->

三年前，所有相关方都认识到他们的主要数据分析流水线遇到了扩展限制。当时，开发团队决定开始计划他们的新系统，并专门为少数工程师提供新的工作。随着这种努力开始合并，将现有系统的大型、复杂或风险特征的开发优先于新系统的工作是有意义的。随着时间的推移，这有两个重要的影响：

<!-- English original
- An informal rule was applied to new projects: if the project’s complexity or the risk involved in modifying the existing system to accommodate the project was sufficiently high, then it was better to make that investment in the new system.
- As resources shifted to developing the new system, even relatively conservative changes to the existing system became more difficult. Nevertheless, usage continued to grow at an extremely high rate.
-->

- 一个非正式的规则适用于新项目：如果项目的复杂性或修改现有系统以适应项目所涉及的风险足够高，那么最好对新系统进行投资。
- 随着资源转向开发新系统，对现有系统的相对保守的变化变得更加困难。然而，使用率继续以极高的速度增长。

<!-- English original
<a id="ref-communication_breakdown"></a>
-->

<a id="ref-communication_breakdown"></a>

<!-- English original
<a id="sec-35"></a>
-->

<a id="sec-35"></a>

<!-- English original
#### Communication breakdown
-->

#### 沟通中断

<!-- English original
Keeping an existing system operational while a replacement system is simultaneously designed, built, and launched is challenging for any engineering team. Stresses naturally build between the people focused on new versus old systems, and teams need to make difficult prioritization decisions. These difficulties can be compounded when the teams are separated organizationally—for example, an SRE team focused on maintaining and operating an existing system and a developer team working on the next-generation system.
-->

在同时设计、构建和发布替换系统的同时，保持现有系统的运行对任何工程团队来说都是具有挑战性的。压力自然而然地建立在专注于新旧系统的人之间，团队需要做出艰难的优先级决策。当团队在组织上分开时，这些困难可能会更加复杂——例如，SRE 团队专注于维护和运营现有系统和开发下一代系统的开发团队。

<!-- English original
Regular, open, and cooperative communication is vital throughout this entire cycle in order to maintain and preserve a good working relationship across teams. In this example, a gap in communication led to a breakdown in the working relationship between teams.
-->

在整个周期中，定期、开放和合作的沟通至关重要，以保持和保持团队之间良好的工作关系。在这个例子中，沟通的差距导致团队之间的工作关系破裂。

<!-- English original
<a id="ref-decommission"></a>
-->

<a id="ref-decommission"></a>

<!-- English original
<a id="sec-36"></a>
-->

<a id="sec-36"></a>

<!-- English original
#### Decommission
-->

#### 下线

<!-- English original
It took some time to realize that the disconnectedness between the SRE and developer teams was insurmountable. Ultimately, the simplest solution was to remove the organizational barrier and give the developer team full control over prioritizing work on old and new systems. The systems were expected to overlap for 18–24 months before the old system was fully phased out.
-->

花了一些时间才意识到 SRE 和开发人员团队之间的脱节是无法克服的。最终，最简单的解决方案是消除组织障碍，让开发人员团队完全控制新旧系统的工作优先级。在旧系统完全淘汰之前，这些系统预计将重叠 18-24 个月。

<!-- English original
Combining SRE and product development functions into a single team allowed upper management to be maximally responsive to their areas of accountability. Meanwhile, the team could decide how to balance operational needs and velocity. Although decommissioning two SRE teams was not a pleasant experience, doing so resolved the continual tension over where to invest engineering effort.
-->

将 SRE 和产品开发功能结合到一个团队中，上层管理人员能够最大限度地响应其责任领域。同时，团队可以决定如何平衡运营需求和速度。尽管退役两个 SRE 团队并不是一次愉快的经历，但这样做解决了在哪里投资工程工作的持续紧张局势。

<!-- English original
Despite the inevitable extra operational load on the developer team, realigning ownership of the old system with people who had greater knowledge of service internals provided the opportunity to more quickly address operational problems. This team also had more insight into potential causes of outages, which generally resulted in more effective troubleshooting and quicker issue resolution. However, there were some unavoidable negative impacts while the developer team learned about the nuances of the operational work needed to support the service in a short amount of time. The SRE team’s final job was to make the transfer of this knowledge as smooth as possible, equipping the developer team to take on the work.
-->

尽管开发人员团队不可避免地面临额外的运营负担，但将旧系统的所有权与对服务内部有更多了解的人重新对齐，为更快地解决运营问题提供了机会。该团队还更深入地了解中断的潜在原因，这通常导致更有效的故障排查和更快的问题解决。然而，当开发团队了解在短时间内支持服务所需的操作工作的细微差别时，存在一些不可避免的负面影响。SRE 团队的最终工作是使这些知识的转移尽可能流畅，使开发人员团队能够承担这项工作。

<!-- English original
It is worth noting that if the working relationship were healthier—with teams working together effectively to solve problems—SRE would have handed production work back to the developer team for a short period of time. After the system was restabilized and hardened for expected growth needs, SRE would normally reassume responsibility of the system. SRE and development teams need to be willing to address issues head on and identify points of tension that need resetting. Part of SRE’s job is to help maintain production excellence in the face of changing business needs, and often this means engaging with developers to find solutions to challenging problems.<a id="ref-idm140087952444592"></a><a id="ref-idm140087952458400"></a><a id="ref-idm140087952441280"></a>
-->

值得注意的是，如果工作关系更健康——团队有效地合作解决问题——SRE 会在短时间内将生产工作交还给开发人员团队。在系统重新稳定和硬化以满足预期的增长需求后，SRE 通常会重新承担系统的责任。SRE 和开发团队需要愿意正面解决问题并确定需要重置的紧张点。SRE 工作的一部分是帮助在面对不断变化的业务需求时保持卓越的生产能力，这通常意味着与开发人员合作寻找具有挑战性的问题的解决方案。<a id="ref-idm140087952444592"></a><a id="ref-idm140087952458400"></a><a id="ref-idm140087952441280"></a>

<!-- English original
<a id="ref-conclusion-id00092"></a>
-->

<a id="ref-conclusion-id00092"></a>

<!-- English original
<a id="sec-37"></a>
-->

<a id="sec-37"></a>

<!-- English original
## Conclusion
-->

## 结语

<!-- English original
The form of an SRE team’s engagement changes over the various phases of a service’s lifecycle. This chapter provided advice specific to each phase. Examples from both the Google and the <em>New York Times</em> SRE teams show that effectively managing the engagement is just as important as making good technical design decisions. Sometimes an SRE engagement should reach a natural conclusion. Case studies from Ares and a data analysis pipeline team provided examples of how this can happen, and how best to end the engagement.
-->

SRE 团队参与的形式在服务生命周期的各个阶段发生变化。本章提供了针对每个阶段的建议。来自 Google 和 <em>New York Times</em> SRE 团队的示例表明，有效管理参与度与做出正确的技术设计决策同样重要。有时，SRE 的参与应该会得出自然的结论。来自 ARES 和数据分析流水线团队的案例研究提供了如何发生这种情况以及如何最好地结束参与的示例。

<!-- English original
When it comes to best practices for setting up an effective relationship between SRE and product development teams, a shared sense of purpose and goals with regular and open communication is key. You can scale an SRE team’s impact in a number of ways, but these principles for relationship management should always hold true. For sustaining the long-term success of an engagement, investing in aligning team goals and understanding each <a id="ref-idm140087952434688"></a>other’s objectives is as important as defending SLOs.
-->

当谈到在 SRE 和产品开发团队之间建立有效关系的最佳实践时，通过定期和开放的沟通建立共同的目标感和目标感是关键。你可以通过多种方式扩展 SRE 团队的影响，但这些关系管理原则应该始终适用。为了保持参与的长期成功，投资于协调团队目标和了解 <a id="ref-idm140087952434688"></a> 其他人的目标与捍卫 SLO 一样重要。

<!-- English original
## Notes
-->

## 注释

<!-- English original
<a id="ref-ch18fn1"></a><sup>[1](#ref-ch18fn1-marker)</sup> Google HR supports employees by finding new opportunities when such transitions occur.
-->

<a id="ref-ch18fn1"></a><sup>[1](#ref-ch18fn1-marker)</sup> Google 人力资源在这种转变发生时通过寻找新的机会来支持员工。
