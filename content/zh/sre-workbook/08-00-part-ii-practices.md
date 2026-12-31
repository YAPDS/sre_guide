{
  "title": "第二部分 实践",
  "heading": "第二部分 实践",
  "weight": 16,
  "translationKey": "sre-workbook/08-00-part-ii-practices",
  "source": "https://learning.oreilly.com/library/view/the-site-reliability/9781492029496/part02.html",
  "previous": "07-simplicity",
  "following": "08-on-call"
}

> **机器翻译**：本页为机器翻译初稿，部分内容已校订。

<!-- English original
# Part II. Practices
-->

<!-- English original
<a id="ref-practices"></a>
-->

<a id="ref-practices"></a>

<!-- English original
Building upon the solid foundation of SRE principles covered in [Part I](02-00-part-i-foundations.md#ref-foundations), Part II dives deep into how to conduct SRE-related activities that Google has found important for operating at scale.
-->

[第一部分](02-00-part-i-foundations.md#ref-foundations)介绍了 SRE 的基本原则。在此基础上，第二部分将深入探讨 Google 在大规模运维中尤为看重的 SRE 实践。

<!-- English original
Some of these topics, such as data processing pipelines and managing load, won’t apply to all organizations. Other topics, such as safely handling changes with configuration and canarying, on-call practices, and what to do when things go wrong, contain valuable lessons for any SRE team.
-->

数据处理流水线和负载管理等主题未必适用于所有组织。另一些主题对任何 SRE 团队都很有参考价值，例如如何通过配置管理和金丝雀发布安全地实施变更，如何安排值班，以及出了问题该怎么办。

<!-- English original
This part also introduces an important SRE skill—Non-Abstract Large System Design (NALSD)—and presents a detailed example of how to practice this design process.
-->

这一部分还会介绍 SRE 工程师需要掌握的一项重要技能——非抽象大规模系统设计（NALSD），并用一个详细的例子说明如何练习这一设计过程。

<!-- English original
As we move from SRE foundations to practices, we wanted to provide a bit more context on the relationship between operational duties and project work, and the engineering it takes to accomplish both strategically.
-->

从基础原则转入具体实践之际，我们想先谈谈运维职责和项目工作的关系，以及如何运用工程手段统筹两者。

<!-- English original
> <a id="ref-defining_operational_work_left_parenthesi"></a>
>
> **Defining Operational Work (Versus Project Work and Overhead)**
>
> Before we move from foundations to practices, we wanted to touch on the difference between operational and project work, and how these two types of work inform each other. The topic is an area of philosophical debate in the SRE community, so this interlude presents how we define the two types of work in the context of this book.
>
> SRE practices apply software engineering solutions to operational problems. Because our SRE teams are responsible for the day-to-day functioning of the systems we support, our engineering work often focuses on tasks that might be operations elsewhere: we automate release processes instead of performing them manually; we implement sharding to make our services more reliable and less demanding of human attention; we utilize algorithmic approaches to capacity planning so that engineers don’t have to perform error-prone manual calculations.
>
> While engineering and operational work do inform each other, we can conceptualize the work any given SRE team performs as two separate categories, as shown in [Figure II-1](#ref-two_categories_of_sre_work). Over the years, we’ve worked toward ways to maximize the efficiency and scalability of each bucket of work.
>
> <a id="ref-two_categories_of_sre_work"></a>
>
> ![The two categories of SRE work](assets/tsrw_03.png)
>
> <em>Figure II-1. The two categories of SRE work</em>
>
> We can break down operational work into four general categories:
>
> - On-call work
> - Customer requests (most commonly, tickets)
> - Incident response
> - Postmortems
>
> Each of these categories receives its own detailed treatment in both our first book ([Chapter 11](http://bit.ly/2JgUBU7); [Chapter 14](http://bit.ly/2J7G0qt); [Chapter 15](http://bit.ly/2J2Po2W)) and this one ([Chapter 6](06-eliminating-toil.md#ref-eliminating_toil); [Chapter 8](08-on-call.md#ref-on_call); [Chapter 9](09-incident-response.md#ref-incident_response); [Chapter 10](10-postmortem-culture-learning-from-failure.md#ref-postmortem_culture_learning_from_failure)). Here, we show how all four are interconnected, and why it’s important to consider these types of work as closely related.
>
> What types of work are not included in operational work? As shown in [Figure II-1](#ref-two_categories_of_sre_work), project work is the other main bucket of SRE work. When a team’s interrupt work is well managed, they have time for longer-term engineering work to achieve stability, reliability, and availability goals. This might include software engineering projects aimed at improving the reliability of a service, or systems engineering projects like safely rolling out a new feature to a globally replicated service.
>
> Also shown in [Figure II-1](#ref-two_categories_of_sre_work), <em>overhead</em> is the administrivia necessary to working at a company: meetings, training, responding to emails, tracking your accomplishments, filling out paperwork, and so on. Overhead isn’t immediately important to the discussion at hand, but all team members spend time on it.
>
> You might notice that we don’t specifically call out documentation as a separate activity. This is because we believe that healthy documentation procedures embed themselves into all of your work. You don’t need to think about documenting code, playbooks, and service features—or even making sure that tickets and bugs contain all of the information they should—as separate from your project or operational tasks. It’s simply another facet of those tasks.
>
> At Google, we specify that SREs should spend at least 50% of their time on project work; anything less makes for unsustainable engineering and burned-out, unhealthy teams. While every team and organization needs to find its own healthy balance, we’ve found that about one-third of time spent on operational tasks and two-thirds of time spent on project work is just about right (this ratio also informs an ideal on-call rotation size, where your engineers are only on-call one-third of the time).
>
> We encourage teams to conduct periodic reviews to track whether you’re striking the appropriate balance between types of work. At Google, we conduct regular Production Excellence (ProdEx) Reviews, which allow senior SRE leadership a view into the state of every SRE team using a clearly defined rubric. You’ll need to determine the appropriate time intervals and rubric according to your own constraints and organizational maturity, but the key here is to generate metrics about team health that you can track over time.
>
> Remember one caveat when finding your ideal balance: a team that spends too little of its time on operational tasks risks operational underload. In this situation, engineers might start to forget crucial aspects of the service they are responsible for. You can counter operational underload by taking more risks and moving faster—for example, shorten your release cycles, push more features per release, or perform more disaster recovery testing. If your team is perpetually underloaded, consider onboarding related services or handing back a service that no longer needs SRE support to the development team (for more discussion of team size, see [Chapter 8](08-on-call.md#ref-on_call)).
>
> <b>The Relationship Between Operational Work and Project Work</b>
>
> While they are different classes of work, operational and project work aren’t entirely separate concerns. In fact, the issues raised in the former should feed into the latter: SRE project work should be strategic initiatives that make the system more efficient, scalable, and reliable, and/or that reduce operational load and toil. As shown in [Figure II-1](#ref-two_categories_of_sre_work), there should be a continuous feedback loop between the sources of operational load and the project work that systematically improves production. This longer-term work might involve moving to more robust storage systems, redesigning frameworks to reduce brittleness or maintenance load, or addressing systemic sources of outages and incidents. These initiatives are developed and implemented via <em>projects</em>, defined as temporary endeavors (with a clear beginning and end) that deliver a specified objective or deliverable.
-->

> <a id="ref-defining_operational_work_left_parenthesi"></a>
>
> **定义运维工作（相对于项目工作和开销）**
>
> 在我们从基础转向实践之前，我们想谈谈运营和项目工作之间的区别，以及这两种类型的工作如何相互影响。该主题是 SRE 社区中哲学辩论的一个领域，因此这段插曲展示了我们如何在本书的背景下定义这两种类型的工作。
>
> SRE 实践将软件工程解决方案应用于操作问题。因为我们的 SRE 团队负责我们支持的系统的日常运行，我们的工程工作通常关注可能是其他地方的操作：我们自动化发布流程而不是手动执行；我们实施分片以使我们的服务更可靠，对人类的关注要求更低；我们利用算法方法进行容量规划，这样工程师就不必执行容易出错的手动计算。
>
> 虽然工程和运维工作确实相互了解，但我们可以将任何给定 SRE 团队执行的工作概念化为两个不同的类别，如 [图 II-1](#ref-two_categories_of_sre_work) 所示。多年来，我们一直致力于最大限度地提高每个工作桶的效率和可扩展性。
>
> <a id="ref-two_categories_of_sre_work"></a>
>
> ![SRE 工作的两类](assets/tsrw_03.png)
>
> <em>图二-1。SRE 工作的两类</em>
>
> 我们可以将运维工作分为四大类：
>
> - 值班
> - 客户请求（最常见的是工单）
> - 事件响应
> - 普雷夫
>
> 这些类别中的每一个都在我们的第一本书中得到了自己的详细处理（[章节 11](http://bit.ly/2JgUBU7)；[第 14](http://bit.ly/2J7G0qt) 章；[第 15](http://bit.ly/2J2Po2W) 章） （[第 6](06-eliminating-toil.md#ref-eliminating_toil)章；[第 8](08-on-call.md#ref-on_call)章；[第 9](09-incident-response.md#ref-incident_response)章；[第 10](10-postmortem-culture-learning-from-failure.md#ref-postmortem_culture_learning_from_failure)章）。在这里，我们展示了所有四个如何相互关联，以及为什么将这些类型的工作视为密切相关的重要性。
>
> 哪些类型的工作不包括在运维工作中？如[图 II-1](#ref-two_categories_of_sre_work) 所示，项目工作是 SRE 工作的另一个主要存储桶。当一个团队的中断工作得到很好的管理时，他们有时间进行长期的工程工作来实现稳定性、可靠性和可用性目标。这可能包括旨在提高服务可靠性的软件工程项目，或系统工程项目，如安全地向全球复制的服务发布新功能。
>
> 也显示在 [图 II-1](#ref-two_categories_of_sre_work)、<em>开销</em> 中，是在公司工作所需的管理：会议、培训、回复电子邮件、跟踪你的成就、填写文书工作等。开销对于手头的讨论并不重要，但所有团队成员都花时间在上面。
>
> 你可能会注意到，我们并没有专门将文档作为单独的活动进行调用。这是因为我们相信健康的文档程序将自己嵌入到你的所有工作中。你无需考虑记录代码、剧本和服务功能，甚至无需考虑与你的项目或运营任务分开的所有信息。这只是这些任务的另一个方面。
>
> 在 Google 上，我们指定 SRE 应将至少 50% 的时间用于项目工作；任何更少的东西都会导致不可持续的工程和精疲力竭、不健康的团队。虽然每个团队和组织都需要找到自己的健康平衡，但我们发现大约三分之一的时间用于运营任务，三分之二的时间花在项目工作上的时间几乎是正确的（这个比率也为理想的值班轮值尺寸提供了帮助，你的工程师只能值班时间）。
>
> 我们鼓励团队进行定期审查，以跟踪你是否在工作类型之间取得了适当的平衡。在 Google，我们定期进行卓越的生产（PRODEX）审查，允许高级 SRE 领导层使用明确定义的量规了解每个 SRE 团队的状态。你需要根据自己的限制和组织成熟度确定适当的时间间隔和量规，但这里的关键是生成有关团队健康状况的指标，你可以随着时间的推移跟踪这些指标。
>
> 在找到理想平衡时，请记住一个警告：一支在运营任务上花费太少时间的团队可能会面临运营负荷的风险。在这种情况下，工程师可能会开始忘记他们负责的服务的关键方面。你可以通过承担更多风险和更快地移动来应对运营不足——例如，缩短发布周期，推送更多功能，或执行更多灾难恢复测试。如果你的团队永久性不足，请考虑将相关服务或交还给开发团队不再需要 SRE 支持的服务（有关团队规模的更多讨论，请参阅 [第 8](08-on-call.md#ref-on_call) 章）。
>
> <b>运维工作与项目工作之间的关系</b>
>
> 虽然它们是不同类别的工作，但运营和项目工作并不是完全独立的问题。事实上，前者提出的问题应该融入后者：SRE 项目工作应该是战略举措，使系统更高效、可扩展和可靠，和/或减少运营负荷和琐碎事务。如[图 II-1](#ref-two_categories_of_sre_work) 所示，运营负荷来源和系统性提高生产的项目工作之间应该有一个连续的反馈回路。这项长期工作可能涉及转向更强大的存储系统，重新设计框架以减少脆弱性或维护负荷，或解决系统中断和事件的根源。这些举措是通过 <em>Projects</em> 开发和实施的，定义为提供特定目标或可交付成果的临时努力（具有明确的开始和结束）。
