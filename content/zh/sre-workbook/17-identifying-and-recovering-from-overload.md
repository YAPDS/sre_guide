{
  "title": "第 17 章 识别过载并从中恢复",
  "heading": "第 17 章 识别过载并从中恢复",
  "weight": 27,
  "translationKey": "sre-workbook/17-identifying-and-recovering-from-overload",
  "source": "https://learning.oreilly.com/library/view/the-site-reliability/9781492029496/ch17.html",
  "previous": "17-00-part-iii-processes",
  "following": "18-sre-engagement-model"
}

> **机器翻译**：本页为机器翻译初稿，部分内容已校订。

<!-- English original
# Chapter 17. Identifying and Recovering from Overload
-->

<!-- English original
<a id="ref-identifying_and_recovering_from_overload"></a>
-->

<a id="ref-identifying_and_recovering_from_overload"></a>

<!-- English original
<em>By Maria-Hendrike Peetz, Luis Quesada Torres, and Marilia Melo with Diane Bates</em>
-->

<em>作者：Maria-Hendrike Peetz, Luis Quesada Torres, and Marilia Melo with Diane Bates</em>

<!-- English original
When an SRE team is running smoothly, team members should feel like they can comfortably handle all of their work.<a id="ref-ix_ovrld"></a> They should be able to work on tickets and still have time to work on long-term projects that make it easier to manage the service in the future.<a id="ref-idm140087953065360"></a>
-->

SRE 团队运转顺畅时，成员应当能从容地完成手头的所有工作。<a id="ref-ix_ovrld"></a>除了处理工单，他们还应有时间开展长期项目，让服务日后更易于管理。<a id="ref-idm140087953065360"></a>

<!-- English original
But sometimes circumstances get in the way of a team’s work goals. Team members take time off for long-term illnesses or move to new teams. Organizations hand down new production-wide programs for SRE. Changes to the service or the larger system introduce new technical challenges. As workload increases, team members start working longer hours to handle tickets and pages and spend less time on engineering work. The whole team starts to feel stressed and frustrated as they work harder but don’t feel like they are making progress. Stress, in turn, causes people to make more mistakes, impacting reliability and, ultimately, end users. In short, the team loses its ability to regulate its daily work and effectively manage the service.
-->

但有时情况会妨碍团队的工作目标。团队成员因长期疾病或转移到新团队而休假。组织为 SRE 下达了新的生产范围内的计划。服务或更大系统的更改会带来新的技术挑战。随着工作量的增加，团队成员开始工作更长的时间来处理工单和值班告警，并且在工程工作上花费的时间更少。当他们更加努力地工作时，整个团队开始感到压力和沮丧，但他们没有进步。反过来，压力会导致人们犯更多的错误，影响可靠性，并最终影响最终用户。简而言之，团队失去了规范日常工作和有效管理服务的能力。

<!-- English original
At this point, the team needs to find a way out of this overloaded state. They need to rebalance their workload so that team members can focus on essential engineering work.
-->

此时，团队需要找到摆脱这种超载状态的出路。他们需要重新平衡他们的工作量，以便团队成员可以专注于基本的工程工作。

<!-- English original
<em>Operational load</em> (or <em>operational workload</em>) is a term that <a id="ref-idm140087953049984"></a>describes the ongoing maintenance tasks that keep systems and services running at optimal performance. There are three distinct types of operational load: <em>pages</em>, <em>tickets</em>, and <em>ongoing operational responsibilities</em>. Pages typically require immediate attention, and tickets related to urgent problems can have tight deadlines. Both pages and urgent tickets interrupt SREs from working on engineering projects that support the team’s operational responsibilities.<a id="ref-idm140087953058112"></a> For that reason, we refer to them as <em>interrupts</em>. [Chapter 29](http://bit.ly/2LQYspl) of <em>Site Reliability Engineering</em> discusses techniques to manage the interrupts that naturally arise when a team is maintaining a complex system in a functional state.
-->

<em>操作负荷</em>（或<em>运行工作量</em>）是<a id="ref-idm140087953049984"></a>描述保持系统和服务运行在最佳性能的持续维护任务的术语。有三种不同类型的操作负载：<em>值班告警</em>、<em>工单</em>和<em>正在进行中运营责任</em>。值班告警通常需要立即关注，与紧急问题相关的工单可能会有紧迫的截止日期。值班告警和紧急工单都中断了 SRE 从事支持团队运营职责的工程项目。<a id="ref-idm140087953058112"></a> 出于这个原因，我们将它们称为<em>中断</em>。[第 29 章](http://bit.ly/2LQYspl)，见《<em>站点可靠性工程》</em> 讨论管理团队在功能中维护复杂系统时自然产生的中断的技术状态。

<!-- English original
When operational load outstrips a team’s ability to manage it, the team ends up in a state of <em>operational overload</em> (also called <em>work overload</em>). A<a id="ref-idm140087953059952"></a> team<a id="ref-idm140087953053824"></a> is in a state of operational overload when it can’t make progress toward key priorities because urgent issues continually preempt project work. In addition to detracting from the team’s priorities and service improvements, overload can increase the chance that engineers make errors.<sup><a id="ref-ch17fn1-marker"></a>[1](#ref-ch17fn1)</sup>
-->

当操作负荷超过团队管理能力时，团队最终处于 <em>操作过载</em>（也称为 <em>工作过载</em>）的状态。A<a id="ref-idm140087953059952"></a> 团队<a id="ref-idm140087953053824"></a> 在无法朝着关键优先级取得进展时处于运营超负荷状态，因为紧急问题不断抢占项目工作。除了减少团队的优先级和服务改进外，过载还可以增加工程师犯错误的机会。<sup><a id="ref-ch17fn1-marker"></a>[1](#ref-ch17fn1)</sup>

<!-- English original
The threshold of operational overload can vary from team to team. Google SRE teams cap operational work at 50% of an engineer’s time. A successful SRE team must have confidence that over the long term, they will be able to complete the engineering projects required to reduce the operational load for the services they manage.
-->

操作过载的阈值可能因团队而异。Google SRE 团队将运维工作限制在工程师时间的 50%。成功的 SRE 团队必须有信心，从长远来看，他们将能够完成所需的工程项目，以减少他们管理的服务的运营负担。

<!-- English original
This chapter describes how teams at Google progressed from a difficult situation characterized by operational overload to a well-managed workload. Two case studies show the detrimental effect of operational overload on team health, and how the teams made changes to their daily tasks so they could focus on long-term impactful projects. In Case Study 1, overload results when remaining members on a shrinking team are unable to keep up with the workload. In Case Study 2, a team suffers from <em>perceived overload</em>—a state that has the same effects as operational overload, but starts as a misperception of the real workload.<a id="ref-idm140087953038656"></a>
-->

本章介绍 Google 团队如何从以运营过载为特征的困难局势发展到管理良好的工作负载。两个案例研究显示了运营超负荷对团队健康的不利影响，以及团队如何改变他们的日常任务，以便他们可以专注于长期有影响力的项目。在案例研究 1 中，当一个收缩的团队中的剩余成员无法跟上工作量时，会导致过载。在案例研究 2 中，一个团队遭受了 <em>感知过载</em>——这种状态与操作过载具有相同的影响，但从对实际工作负载的误解开始。<a id="ref-idm140087953038656"></a>

<!-- English original
While these case studies highlight specific actions that worked for two Google SRE teams, the section [“Strategies for Mitigating Overload”](#ref-strategies_for_mitigating_overload) provides practices for identifying and mitigating overload that apply to any company or organization. Therefore, this chapter should be useful to managers of overloaded teams, or any SRE team concerned about overload.
-->

虽然这些案例研究强调了适用于两个 Google SRE 团队的具体行动，但 [部分“减轻过载的策略”](#ref-strategies_for_mitigating_overload) 提供了识别和减轻适用于任何公司或组织的过载的做法。因此，本章对超载团队或任何关注超载的 SRE 团队的管理者有用。

<!-- English original
<a id="ref-from_load_to_overload"></a>
-->

<a id="ref-from_load_to_overload"></a>

<!-- English original
<a id="sec-1"></a>
-->

<a id="sec-1"></a>

<!-- English original
## From Load to Overload
-->

## 从负载到过载

<!-- English original
Regardless of its origin, overload is an occupational stress that can cripple productivity.<a id="ref-ix_ovrldfrom"></a> Left unchecked, [it can cause serious illness](http://bit.ly/2sozmWE). For SRE teams, operational load is typically a combination of cognitively difficult tasks (like debugging memory leaks or segmentation faults) and many small tasks that require frequent context switches (working through quota requests, starting binary rollouts, etc.).
-->

无论起源如何，超负荷都是一种职业压力，可能会削弱生产力。<a id="ref-ix_ovrldfrom"></a> 不加以检查，[会导致严重疾病](http://bit.ly/2sozmWE)。对于 SRE 团队，操作负载通常是认知困难的任务（如调试内存泄漏或分段错误）和许多需要频繁上下文切换（处理配额请求、启动二进制部署等）的小任务的组合。

<!-- English original
Work overload often happens when a team doesn’t have enough time to handle all these tasks—an objective reality when the number of tasks assigned to a team can’t be completed within the given deadline for each task. Perceived overload is more subjective, and happens when individuals on the team <em>feel</em> that they have too much work. This usually happens when several organizational or work changes take place over a short period of time, but the team has little opportunity to communicate with leadership about the changes.
-->

当团队没有足够的时间来处理所有这些任务时，通常会发生工作超负荷——当分配给团队的任务数量无法在每个任务的给定截止日期内完成时，这是一个客观的现实。感知超载更主观，当团队中的个人 <em>觉得他们有太多的工作时会发生</em>。这通常发生在短时间内发生多次组织或工作变化时，但团队几乎没有机会与领导层就这些变化进行沟通。

<!-- English original
It’s never clear what problems will develop when you’re on-call, or what your workload will be. On the one hand, a single, seemingly innocent ticket about running out of disk space might lead to an in-depth investigation of a recurring garbage collection job. On the other hand, a pager storm with 20+ pages might turn out to be a case of bad monitoring. When it’s hard to estimate or predict your workload, you can easily fall victim to cognitive biases and misjudge your workload—for example, you might gauge a ticket queue as too large to finish during your on-call shift.<a id="ref-idm140087953033744"></a> Even if you can finish all the tickets quickly and the actual workload is low, you <em>feel</em> overloaded when you first look at the ticket queue. This perceived overload<sup><a id="ref-ch17fn2-marker"></a>[2](#ref-ch17fn2)</sup> itself has a psychological component that affects your approach and attitude toward your work. If you <em>don’t</em> start your day with the preconception that there’s too much work, you’re more likely to dive in and start working your way through the ticket queue. Perhaps you work all day and don’t finish your workload (thus facing work overload), but you make a lot more progress than if you had started your day feeling overwhelmed.
-->

永远不清楚当你值班时会出现什么问题，或者你的工作量会是什么。一方面，一张关于磁盘空间不足的看似无辜的工单可能会导致对重复出现的垃圾收集工作的深入调查。另一方面，带有 20 多个值班告警的值班告警风暴可能会成为监控不良的情况。当难以估计或预测你的工作量时，你很容易成为认知偏见的受害者并误判你的工作量——例如，你可能会在接听班次期间衡量工单队列太大而无法完成。<a id="ref-idm140087953033744"></a> 即使你可以快速完成所有工单并且实际工作量低，你<em>感觉</em> 首次查看票队时超载。这种感知的超载<sup><a id="ref-ch17fn2-marker"></a>[2](#ref-ch17fn2)</sup>本身具有影响你对工作的态度和态度的心理成分。如果你 <em>不要</em> 以有太多工作的先入为主，你更有可能潜入并开始在工单队列中工作。也许你整天工作并且没有完成你的工作量（因此面临着工作超负荷），但你比你开始一天感到不知所措时取得了更多的进步。

<!-- English original
Accumulating many interrupts can lead to work overload, but it doesn’t have to. But when frequent interruptions are paired with external stress factors, a large workload (or even a small workload) can easily turn into perceived overload.<a id="ref-idm140087953023600"></a> This stress might stem from the fear of disappointing other team members, job insecurity, work-related or personal conflicts, illness, or health-related issues like the lack of sleep or exercise.
-->

累积许多中断会导致工作过载，但不必这样做。但是，当频繁的中断与外部压力因素配对时，较大的工作量（甚至很小的工作量）很容易变成感知到的超负荷。<a id="ref-idm140087953023600"></a> 这种压力可能源于对让其他团队成员失望、工作不安全感、与工作相关或个人冲突、疾病或与健康相关的问题（如缺乏睡眠或锻炼）的恐惧。

<!-- English original
If your work isn’t properly prioritized, every task can seem equally urgent, leading to both actual and perceived overload. In the case of actual overload, the urgency of tickets and alerts might cause team members to work until they resolve the problem, even if doing so means continuous long hours. When a team faces perceived overload, reprioritizing can help decrease the amount of urgent work, creating space for them to tackle the sources of overload through project work.
-->

如果你的工作没有得到适当的优先顺序，每项任务似乎都同样紧迫，导致实际和感知的超载。在实际超载的情况下，工单和告警的紧迫性可能会导致团队成员在他们解决问题之前工作，即使这样做意味着持续长时间的工作。当一个团队面临超负荷时，重新排序有助于减少紧急工作的数量，为他们创造空间，通过项目工作来解决超负荷的来源。

<!-- English original
When analyzing your specific situation, you shouldn’t necessarily assume that the workload itself needs to change. Instead, we recommend first quantifying the work your team faces, and how it has (or hasn’t) changed over time. For example, you might measure workload by the number of tickets and pages the team handles. If your workload hasn’t actually changed over time, the team might feel overloaded simply because they perceive the work as overwhelming. To get a more holistic view of the team’s current workload, you can collect a one-time snapshot by asking every member to list all the work tasks they face. Then take a look at psychological stress factors your team faces, such as organizational changes or reprioritization. Once you’ve done your research, you have a stable basis for making decisions about changing the workload.
-->

在分析你的具体情况时，你不一定假设工作负载本身需要改变。相反，我们建议首先量化你的团队面临的工作，以及它如何随时间变化（或没有）。例如，你可以通过团队处理的工单和值班告警的数量来衡量工作量。如果你的工作量实际上没有随着时间的推移而改变，团队可能会因为他们认为工作不堪重负而感到超负荷。为了更全面地了解团队当前的工作量，你可以通过要求每个成员列出他们面临的所有工作任务来收集一次性快照。然后看看你的团队面临的心理压力因素，例如组织变化或重新排序。一旦你完成了你的研究，你就有一个稳定的基础来做出改变工作量的决定。

<!-- English original
[“Strategies for Mitigating Overload”](#ref-strategies_for_mitigating_overload) talks more about how to identify overload, both real and perceived. First, we present two case studies of teams that recognized that they were in overload and took steps to alleviate it.<a id="ref-idm140087953017632"></a>
-->

[“减轻过载的策略”](#ref-strategies_for_mitigating_overload) 更多地讨论如何识别真实和感知过载。首先，我们展示了两个团队的案例研究，这些研究团队认识到他们处于超负荷状态并采取措施缓解它。<a id="ref-idm140087953017632"></a>

<!-- English original
<a id="ref-case_study_1_work_overload_when_half_a_te"></a>
-->

<a id="ref-case_study_1_work_overload_when_half_a_te"></a>

<!-- English original
<a id="sec-2"></a>
-->

<a id="sec-2"></a>

<!-- English original
## Case Study 1: Work Overload When Half a Team Leaves
-->

## 案例一：团队流失半数成员后工作过载

<!-- English original
<a id="ref-background-id00081"></a>
-->

<a id="ref-background-id00081"></a>

<!-- English original
<a id="sec-3"></a>
-->

<a id="sec-3"></a>

<!-- English original
### Background
-->

### 背景

<!-- English original
One of Google’s internal storage SRE teams was in charge of backends for multiple services, including Gmail, Google Drive, and Google Groups, and many other internal or user-facing services.<a id="ref-ix_ovrldcs1"></a><a id="ref-ix_SREteamovr"></a> We experienced a crisis in mid-2016 when two-thirds of the team—including the most senior engineer (the manager)—transferred to other opportunities within a relatively short window, for genuinely entirely unrelated reasons. This event obviously led to a huge workload management problem: fewer SREs available to cover the same operational and project work quickly resulted in overload. Our work was also bottlenecked because each team member’s expertise was siloed to a different area of production. While the addition of new team members and three interns would improve our workload in the long term, ramping up those engineers would take a serious investment of time and energy.
-->

Google 的内部存储 SRE 团队之一负责多个服务的后端，包括 Gmail、Google Drive 和 Google 群组，以及许多其他内部或面向用户的服务。<a id="ref-ix_ovrldcs1"></a><a id="ref-ix_SREteamovr"></a> 我们在 2016 年年中经历了一场危机，当时三分之二的团队——包括最高级的工程师（经理）——在相对较短的窗口内转移到了其他机会，出于真正完全无关的原因。这一事件显然导致了一个巨大的工作负荷管理问题：可用于覆盖相同运营和项目工作的 SRE 较少导致过载。我们的工作也陷入了瓶颈，因为每个团队成员的专业知识都被孤立在不同的生产领域。虽然从长远来看，增加新的团队成员和三名实习生将改善我们的工作量，但增加这些工程师需要大量的时间和精力。

<!-- English original
<a id="ref-problem_statement-id00082"></a>
-->

<a id="ref-problem_statement-id00082"></a>

<!-- English original
<a id="sec-4"></a>
-->

<a id="sec-4"></a>

<!-- English original
### Problem Statement
-->

### 问题描述

<!-- English original
The preceding factors significantly decreased team productivity.<a id="ref-idm140087953000064"></a> We started to fall behind on project work, and tickets related to the many services we managed began to pile up. We didn’t have the bandwidth to address this backlog, as all of our work was consumed by higher-priority tasks. It wouldn’t be long before we weren’t able to undertake all of the critical and urgent work we needed to. Meanwhile, our team was slated to receive more high-priority work soon.
-->

上述因素显着降低了团队生产力。<a id="ref-idm140087953000064"></a> 我们开始在项目工作上落后，与我们管理的许多服务相关的工单开始堆积如山。我们没有足够的带宽来解决这个积压问题，因为我们所有的工作都被优先级更高的任务消耗掉了。用不了多久，我们就无法承担我们需要做的所有关键和紧迫的工作。与此同时，我们的团队很快就会收到更多优先工作。

<!-- English original
If we didn’t move some work off our plate, it was only a matter of time before we accidentally began to drop important work. However, as soon as we started offloading work, we hit some psychological barriers:
-->

如果我们不把一些工作从我们的盘子上移开，我们不小心开始放弃重要的工作只是时间问题。然而，一旦我们开始卸载工作，我们就遇到了一些心理障碍：

<!-- English original
- Dropping any work that was in progress felt like we had just wasted our efforts. Most of the backlog seemed to be either critical or worth the effort to us, so it just didn’t feel right to cancel or delay projects indefinitely. <a id="ref-idm140087952998336"></a>We didn’t realize we were in the grip of a [sunk cost fallacy](http://bit.ly/2Hdgf6t).
- Putting effort into automating processes or fixing the root cause of the workload was not as critical as immediately dealing with high-priority interrupts. When this work was added to the top of an already huge pile, all of the work felt overwhelming.
-->

- 放弃任何正在进行的工作感觉就像我们刚刚浪费了我们的努力。大多数积压工作似乎对我们来说都是关键的或值得的，因此无限期取消或延迟项目并不合适。<a id="ref-idm140087952998336"></a>我们没有意识到我们处于 [沉没成本谬误的控制中](http://bit.ly/2Hdgf6t)。
- 努力自动化流程或修复工作负载的根本原因并不像立即处理高优先级中断那么重要。当这项工作被添加到已经巨大的堆的顶部时，所有的工作都感到压倒性的。

<!-- English original
<a id="ref-what_we_decided_to_do-id00083"></a>
-->

<a id="ref-what_we_decided_to_do-id00083"></a>

<!-- English original
<a id="sec-5"></a>
-->

<a id="sec-5"></a>

<!-- English original
### What We Decided to Do
-->

### 我们的方案

<!-- English original
We gathered the team in a room and listed all the team’s responsibilities, including project backlog, operational work, and tickets.<a id="ref-idm140087953007152"></a> Then we triaged every list item. Viewing every single one of our work tasks (even though the list barely fit on the whiteboard) helped us identify and redefine our actual priorities. We were then able to find ways to minimize, hand off, or eliminate lower-priority work items.
-->

我们将团队聚集在一个房间中，并列出了团队的所有职责，包括项目积压、运维工作和工单。<a id="ref-idm140087953007152"></a> 然后我们对每个列表项进行了分类。查看我们的每一项工作任务（即使列表几乎不适合白板）有助于我们确定和重新定义我们的实际优先事项。然后，我们能够找到最小化、交接或消除优先级较低的工作项目的方法。

<!-- English original
<a id="ref-implementation-id00084"></a>
-->

<a id="ref-implementation-id00084"></a>

<!-- English original
<a id="sec-6"></a>
-->

<a id="sec-6"></a>

<!-- English original
### Implementation
-->

### 实现

<!-- English original
We identified low-effort automation that, while not critical, would significantly reduce operational load once deployed.<a id="ref-idm140087952989680"></a>
-->

我们确定了低努力的自动化，虽然不是关键，但一旦部署就显着减少运营负荷。<a id="ref-idm140087952989680"></a>

<!-- English original
We also identified common problems that we could document that would enable self-service. Writing the procedures our customers needed didn’t take long, and removed some repetitive work from our queue.
-->

我们还确定了可以记录的常见问题，这些问题将支持自助服务。编写我们的客户所需的程序并没有花费很长时间，并且从我们的队列中删除了一些重复的工作。

<!-- English original
We closed as many of our backlogged tickets as we reasonably could. Most of these tickets turned out to be obsolete, redundant, or not as urgent as they claimed. Some tickets were monitoring artifacts that were nonactionable, so we fixed the relevant monitoring. In some cases, we were actively addressing issues that weren’t critical. We set these issues aside to work on more urgent tickets, but first documented our progress so we wouldn’t lose context before we were able to work on them again.
-->

我们尽可能多地关闭了积压的工单。这些工单中的大多数原来是过时的、多余的，或者没有他们声称的那么紧迫。一些工单正在监控不可操作的伪影，因此我们修复了相关监控。在某些情况下，我们正在积极解决不关键的问题。我们将这些问题放在一边，以处理更紧急的工单，但首先记录了我们的进展，这样我们就不会在能够再次处理它们之前失去上下文。

<!-- English original
When in doubt, we dropped a task, but marked it for a second phase of triage. Once our plates were (almost) empty, we revisited this tentative list to decide what tasks to resume. It turned out that almost none of these tasks were impactful or important enough to resume.
-->

如有疑问，我们放弃了一项任务，但将其标记为第二阶段的分类。一旦我们的盘子（几乎）空了，我们重新审视了这个试探性的清单，以决定恢复哪些任务。事实证明，这些任务几乎没有一个有影响力或重要到可以恢复。

<!-- English original
In two days—one day of intensive triage plus one day of documenting processes and implementing automation—our much smaller team addressed a backlog of several months of interrupts. We could then deal with the few remaining interrupts, which were related to active issues in production.
-->

在两天的时间里——一天的密集分类加上一天的记录流程和实现自动化——我们小得多的团队解决了几个月的积压工作。然后，我们可以处理与生产中的积极问题有关的少数剩余中断。

<!-- English original
<a id="ref-lessons_learned-id00085"></a>
-->

<a id="ref-lessons_learned-id00085"></a>

<!-- English original
<a id="sec-7"></a>
-->

<a id="sec-7"></a>

<!-- English original
### Lessons Learned
-->

### 经验教训

<!-- English original
Our team learned that identifying and scoping overload is the first step toward fixing it. <a id="ref-idm140087952981152"></a>We needed to get everyone in a room and reevaluate the backlog before we could help our team get back to a healthy state.
-->

我们的团队了解到，识别和确定超载是修复它的第一步。<a id="ref-idm140087952981152"></a>我们需要让每个人都进入一个房间并重新评估积压工作，然后我们才能帮助我们的团队恢复健康状态。

<!-- English original
In order to avoid a new pile-up of interrupts, we started triaging interrupts once every two weeks.<a id="ref-idm140087952982912"></a><a id="ref-idm140087952982208"></a> Our technical lead periodically checks the task queue and evaluates whether the team is at risk of becoming overloaded. We decided that each team member should have 10 or fewer open tickets to avoid overload. If the team lead notices that team members have more than 10 tickets, they can do one or some combination of the following:
-->

为了避免新的中断堆积，我们每两周开始对中断进行一次分类。<a id="ref-idm140087952982912"></a><a id="ref-idm140087952982208"></a> 我们的技术负责人会定期检查任务队列，并评估团队是否有超载的风险。我们决定每个团队成员应该有 10 张或更少的未开票，以避免过载。如果团队负责人注意到团队成员有超过 10 张工单，他们可以执行以下一项或以某种方式组合：

<!-- English original
- Remind the team to close out stale tickets.
- Sync with overloaded team members and offload tickets from them.
- Prompt individual team members to address their ticket queue.
- Organize a team-wide one-day ticket fix-it.
- Assign work to fix the sources of tickets, or operational work to reduce future tickets.<a id="ref-idm140087952972080"></a><a id="ref-idm140087952973392"></a>
-->

- 提醒团队关闭陈旧的工单。
- 与超载的团队成员同步并从他们那里卸载工单。
- 提示各个团队成员解决他们的工单队列。
- 组织全队一日票修补。
- 分配工作以修复工单的来源或操作工作以减少未来的工单。<a id="ref-idm140087952972080"></a><a id="ref-idm140087952973392"></a>

<!-- English original
<a id="ref-case_study_2_perceived_overload_after_org"></a>
-->

<a id="ref-case_study_2_perceived_overload_after_org"></a>

<!-- English original
<a id="sec-8"></a>
-->

<a id="sec-8"></a>

<!-- English original
## Case Study 2: Perceived Overload After Organizational and Workload Changes
-->

## 案例二：组织和工作量变化后感受到的过载

<!-- English original
<a id="ref-background-id00086"></a>
-->

<a id="ref-background-id00086"></a>

<!-- English original
<a id="sec-9"></a>
-->

<a id="sec-9"></a>

<!-- English original
### Background
-->

### 背景

<!-- English original
The Google SRE team in this case study was split between two locations, with six or seven on-call engineers<a id="ref-ix_percovr"></a> at each <a id="ref-ix_ovrlcs2"></a>site (for more discussion on team size, see [Chapter 11](http://bit.ly/2JgUBU7) of <em>Site Reliability Engineering</em>. While the Sydney team was operationally healthy, the Zürich team was overloaded.
-->

本案例研究中的 Google SRE 团队分为两个位置，有 6 或 7 名值班工程师<a id="ref-ix_percovr"></a>在每个<a id="ref-ix_ovrlcs2"></a>网站（有关团队规模的更多讨论，请参阅[第 11 章](http://bit.ly/2JgUBU7)的<em>斯雷</em>。虽然悉尼队在运营上很健康，但苏黎世队却超负荷了。

<!-- English original
Before the Zürich team went into overload, we were stable and content. The number of services we managed was relatively stable, and each was varied and high maintenance. While the SLOs of the services we supported were mismatched with the SLOs of their external dependencies, this mismatch hadn’t caused any issues. We were working on a number of projects to improve the services we managed (for example, improving load balancing).
-->

在苏黎世队过载之前，我们很稳定，很满足。我们管理的服务数量相对稳定，每种服务都多样化，维护量很高。虽然我们支持的服务 SLO 与其外部依赖项的 SLO 不匹配，但这种不匹配并没有引起任何问题。我们正在开展许多项目来改进我们管理的服务（例如，改善负载均衡）。

<!-- English original
Simultaneous triggers sent the Zürich team into overload: we started onboarding new services that were noisier and less integrated into Google’s general infrastructure, and the technical lead manager and another team member left our team, leaving it two people short. The combination of the additional workload and knowledge drain triggered more problems:
-->

同时触发器使苏黎世团队陷入超负荷：我们开始使用更嘈杂且集成到 Google 通用基础设施的新服务，技术负责人和另一名团队成员离开了我们的团队，让两个人短缺。额外的工作量和知识消耗的组合引发了更多问题：

<!-- English original
- Untuned monitoring for the new services and the migration-related monitoring resulted in more pages per shift. This buildup was gradual, so we didn’t notice the uptick as it occurred.
- SREs felt relatively helpless with the new services. We didn’t know enough about them to react appropriately, and often needed to ask the development team questions. While the overload perhaps warranted handing a service back to developers, our team had never handed back a service, so we didn’t really consider this a viable option.
- A smaller on-call rotation of five people cut into the hours we normally spent on operational work.
- New ticket alerts were surfacing problems that existed before the recent team changes. While we had simply ignored these problems in the past, we were now required to move ignored email alerts to tickets. Project planning hadn’t taken this new source of technical debt into account.
- A new ticket SLO required us to handle tickets within <a id="ref-idm140087952959888"></a>three days, meaning that on-callers had to resolve tickets created during their on-call shift much sooner.<sup><a id="ref-ch17fn3-marker"></a>[3](#ref-ch17fn3)</sup> The SLO aimed to reduce the number of tickets being added to our (mostly ignored) backlog, but created a side effect that was perhaps even worse. Now SREs felt that they couldn’t get the rest they needed after a shift because they had to immediately tackle follow-up work. The higher priority placed on these tickets also meant that SREs didn’t have enough time for other operational work.
-->

- 对新服务和迁移相关监控的未调整监控导致每个班次的值班告警更多。这种积累是渐进的，所以我们没有注意到它发生的上升。
- SRE 对新服务感到相对无助。我们对它们的了解不够多，无法做出适当的反应，并且经常需要向开发团队提问。虽然超载可能需要将服务交还给开发人员，但我们的团队从未交还过服务，因此我们并没有真正认为这是一个可行的选择。
- 一个由五人组成的较小的值班轮值减少了我们通常在运维工作上花费的时间。
- 在最近的团队变化之前，新的工单告警出现了问题。虽然我们过去只是忽略了这些问题，但我们现在被要求将被忽略的电子邮件告警移动到工单。项目规划没有考虑到这种新的技术债务来源。
- 新的工单 SLO 要求我们在 <a id="ref-idm140087952959888"></a> 三天内处理工单，这意味着值班的人必须更快地解决在他们的接听班次期间创建的工单。<sup><a id="ref-ch17fn3-marker"></a>[3](#ref-ch17fn3)</sup> SLO 旨在减少添加到我们（大部分被忽略的）积压中的工单数量，但产生的副作用可能更糟。现在，SRE 认为他们无法在轮班后获得所需的其余部分，因为他们必须立即处理后续工作。这些罚单的更高优先级也意味着 SRE 没有足够的时间进行其他运维工作。

<!-- English original
During this time, our team was assigned to a new manager who also managed two other teams. The new manager was not part of the on-call rotation and therefore didn’t directly feel the stress team members were experiencing. When the team explained the situation to the manager, nothing changed. Team members felt that they weren’t being heard, which left them feeling distant from the management team.
-->

在此期间，我们的团队被分配到一位新经理，他还管理着另外两支球队。新经理不是值班轮值的一部分，因此没有直接感觉到团队成员正在经历的压力。当团队向经理解释情况时，一切都没有改变。团队成员觉得他们没有被听到，这让他们感到与管理团队疏远。

<!-- English original
The overload from tickets continued for months, making team members grumpy, until a cascade of unhappiness spread across the team.
-->

工单的超载持续了几个月，让团队成员脾气暴躁，直到整个团队中一连串的不快乐蔓延开来。

<!-- English original
<a id="ref-problem_statement-id00087"></a>
-->

<a id="ref-problem_statement-id00087"></a>

<!-- English original
<a id="sec-10"></a>
-->

<a id="sec-10"></a>

<!-- English original
### Problem Statement
-->

### 问题描述

<!-- English original
After losing two people and receiving additional and varied work, our team felt overloaded. <a id="ref-idm140087952945632"></a>When we tried to communicate this feeling to our direct manager, the manager disagreed. As the long hours continued, exhaustion set in. Productivity was declining and tasks started accruing faster than the team could resolve them. The perceived overload now became objective overload, making the situation worse.
-->

在失去两个人并获得额外的多样化工作后，我们的团队感到超负荷。<a id="ref-idm140087952945632"></a>当我们试图将这种感觉传达给我们的直接经理时，经理不同意。随着时间的推移，精力开始下降。生产力正在下降，任务开始累积的速度比团队解决的速度要快。感知的超载现在变成了客观的超载，使情况变得更糟。

<!-- English original
The emotional stress caused by overload was lowering morale and causing some team members to burn out. As individuals dealt with the physical effects from overwork (illness and lower productivity), other people on the team had to pick up more work. The work assigned in weekly team meetings wasn’t getting done.
-->

超负荷引起的情绪压力正在降低士气并导致一些团队成员筋疲力尽。当个人处理过度劳累（疾病和生产力降低）的身体影响时，团队中的其他人不得不接受更多的工作。每周团队会议中分配的工作没有完成。

<!-- English original
We then started assuming we couldn’t depend on other people to get their work done, which eroded feelings of trust and dependability within the team.<a id="ref-idm140087952946704"></a><a id="ref-idm140087952940624"></a> As a result, we did not feel safe about <em>interpersonal risk taking</em>, an important factor in psychological safety (see [Chapter 11](http://bit.ly/2JgUBU7) in <em>Site Reliability Engineering</em>). Team members didn’t feel accepted and respected by other team members, so they didn’t freely collaborate with each other. As psychological safety diminished on the team, collaboration stopped, slowing down information sharing and causing further inefficiencies.
-->

然后我们开始假设我们不能依靠其他人来完成他们的工作，这削弱了团队内部的信任和可靠感。<a id="ref-idm140087952946704"></a><a id="ref-idm140087952940624"></a>结果，我们对<em>人际风险承担</em>，心理安全的一个重要因素（见[第 11 章](http://bit.ly/2JgUBU7)在<em>斯雷</em>)。团队成员没有感到受到其他团队成员的接受和尊重，因此他们没有自由合作。随着团队的心理安全性下降，合作停止，减慢了信息共享的速度并导致进一步的低效率。

<!-- English original
Team surveys also revealed a loss of psychological safety—team members said they didn’t feel like they belonged on the team. They no longer cared about their own career development, and the promotion rate on the team dropped to an all-time low.
-->

团队调查还显示心理安全性丧失——团队成员表示他们不觉得自己属于团队。他们不再关心自己的职业发展，球队的晋升率降至历史最低点。

<!-- English original
We finally hit a breaking point when upper management assigned us new mandatory company-wide projects. At this point, we renewed our conversations with management about overload with renewed vigor. A series of discussions revealed that our unhappy situation wasn’t just a result of too much work—our perceptions of team safety led us to stop trusting and collaborating with each other.
-->

当高层管理人员将新的强制性公司范围内的项目分配给我们时，我们终于达到了临界点。在这一点上，我们与管理层重新讨论了关于超负荷和新活力的对话。一系列讨论表明，我们不愉快的情况不仅仅是因为工作太多——我们对团队安全的看法导致我们停止信任和合作。

<!-- English original
<a id="ref-what_we_decided_to_do-id00088"></a>
-->

<a id="ref-what_we_decided_to_do-id00088"></a>

<!-- English original
<a id="sec-11"></a>
-->

<a id="sec-11"></a>

<!-- English original
### What We Decided to Do
-->

### 我们的方案

<!-- English original
Upper management assigned our team a new manager who wasn’t shared among three teams.<a id="ref-idm140087952947728"></a><a id="ref-idm140087952947984"></a> The new manager used a [participatory management style](http://bit.ly/2kFehmx) to improve psychological safety on the team so that we could once again collaborate. This method empowers team members to actively participate in solving team problems. The entire team, including our direct manager, engaged in a set of simple team-building exercises to improve the effectiveness of our team (some of which were as simple as drinking tea together).<sup><a id="ref-ch17fn4-marker"></a>[4](#ref-ch17fn4)</sup> As a result, we were able to draft a set of goals:
-->

高层管理人员为我们的团队分配了一名新经理，他没有在三个团队之间共享。<a id="ref-idm140087952947728"></a><a id="ref-idm140087952947984"></a> 新经理使用 [参与式管理方式](http://bit.ly/2kFehmx) 来提高团队的心理安全性，以便我们能够再次合作。这种方法使团队成员能够积极参与解决团队问题。整个团队，包括我们的直接经理，都参与了一套简单的团队建设练习，以提高我们团队的效率（其中一些就像一起喝茶一样简单）。<sup><a id="ref-ch17fn4-marker"></a>[4](#ref-ch17fn4)</sup> 结果，我们能够起草一组目标：

<!-- English original
**<dfn>Short term</dfn>**
-->

**<dfn>短期</dfn>**

<!-- English original
Relieve stress and improve psychological safety to establish a healthy work atmosphere.
-->

缓解压力，提高心理安全，营造健康的工作氛围。

<!-- English original
**<dfn>Medium term</dfn>**
-->

**<dfn>中期</dfn>**

<!-- English original
Build confidence of individual team members through training.
-->

通过培训建立个人团队成员的信心。

<!-- English original
Find the root cause of the issues that are causing overload.
-->

找出导致过载的问题的根本原因。

<!-- English original
**<dfn>Long term</dfn>**
-->

**<dfn>长期</dfn>**

<!-- English original
Resolve ongoing problems that contributed to the cascade.
-->

解决导致级联的持续问题。

<!-- English original
In order to set these goals, we had to first achieve some kind of baseline psychological safety within the team. As morale improved, we began to share knowledge and build on each other’s ideas to figure out ways to get our workload under control.
-->

为了设定这些目标，我们必须首先在团队中实现某种基线心理安全。随着士气的提高，我们开始分享知识并建立彼此的想法，以找出控制我们的工作量的方法。

<!-- English original
<a id="ref-implementation-id00089"></a>
-->

<a id="ref-implementation-id00089"></a>

<!-- English original
<a id="sec-12"></a>
-->

<a id="sec-12"></a>

<!-- English original
### Implementation
-->

### 实现

<!-- English original
<a id="ref-short_term_actions"></a>
-->

<a id="ref-short_term_actions"></a>

<!-- English original
<a id="sec-13"></a>
-->

<a id="sec-13"></a>

<!-- English original
#### Short-term actions
-->

#### 短期措施

<!-- English original
Long-term stress, whether caused by <a id="ref-idm140087952922240"></a>overwork or perceptions of team safety, decreases productivity and impacts people’s health. Therefore, our most important short-term action was to provide stress relief and improve trust and psychological safety. Once relieved of some stress, team members could think more clearly and participate in driving the whole team forward. Within a month of identifying the overload, we implemented the following:
-->

长期压力，无论是 <a id="ref-idm140087952922240"></a> 过度劳累还是对团队安全的看法，都会降低生产力并影响人们的健康。因此，我们最重要的短期行动是缓解压力并提高信任和心理安全。一旦缓解了一些压力，团队成员可以更清晰地思考并参与推动整个团队前进。在识别过载的一个月内，我们实现了以下内容：

<!-- English original
- <strong>Started a semiregular round table to discuss issues.</strong> The team released frustration and brainstormed possible causes of the overload.
- <strong>Found a better metric for measuring load.</strong> We decided to improve upon our original metric of number of pages. We auto-assigned tickets to on-callers, and the on-caller was responsible for these tickets even after their shift ended. Our new metric measured how much time an on-caller needed to resolve a ticket after their shift.
- <strong>Audited and removed spamming alerts.</strong> We reviewed alerts and removed the ones that didn’t represent user-facing problems.
- <strong>Silenced alerts generously.</strong> The team deliberately didn’t try to find the source for every single alert, but focused on relieving the stress from being paged and ticketed continuously for issues we already knew about. We used the following strategy:

  - Alerts that surfaced were silenced until they were fixed.
  - Alerts could be silenced only for a limited period of time (typically a day, sometimes up to a week). Otherwise, they might mask outages.
  - Alerts that couldn’t be fixed within a few minutes were assigned to a tracking ticket.
- <strong>Added a direct manager dedicated to a single team.</strong> Making a well-respected team member the new manager reestablished trust in management. Rather than managing three teams, the new manager could focus more time on the individual team and its members.
- <strong>Rebalanced the team.</strong> We introduced a new perspective and on-call relief by adding technically experienced SREs that didn’t have preconceptions about the team or organization. Finding appropriate people was by no means an easy task, but was well worth the effort.
- <strong>Instituted team events like lunches and board game sessions.</strong> Talking about non-work-related topics and laughing together eased tension on the team and improved psychological safety.
-->

- <strong>开始半定期圆桌讨论问题。</strong> 该团队释放了挫败感，并集思广益导致超负荷的可能原因。
- <strong>找到了一个更好的测量负载的指标。</strong> 我们决定改进我们原始的值班告警数量指标。我们将工单自动分配给值班的人，即使在他们的轮班结束后，来电者也对这些工单负责。我们的新指标衡量了接线员在轮班后解决罚单所需的时间。
- <strong>审核和移除垃圾邮件告警。</strong> 我们审查了告警并删除了不代表面向用户的问题的告警。
- <strong>慷慨地沉默告警。</strong> 该团队故意没有试图找到每一个告警的来源，而是专注于缓解压力，因为我们已经知道的问题不断被发送值班告警和罚单。我们使用了以下策略：

  - 浮出水面的告警被静音，直到它们被修复。
  - 告警只能在有限的时间内（通常是一天，有时长达一周）保持静音。否则，它们可能会掩盖中断。
  - 几分钟内无法修复的告警被分配给跟踪单。
- <strong>添加了专门针对单个团队的直接经理。</strong> 成为受人尊敬的团队成员的新经理重新建立了对管理的信任。新经理可以将更多时间集中在单个团队及其成员身上，而不是管理三个团队。
- <strong>重新平衡了团队。</strong> 我们通过添加对团队或组织没有先入之见的技术经验丰富的 SRE 引入了新的视角和值班缓解措施。找到合适的人绝不是一件容易的事，但非常值得付出努力。
- <strong>举办午餐和棋盘游戏等团队活动。</strong> 谈论与工作无关的话题和一起笑可以缓解团队的紧张感，提高了心理安全性。

<!-- English original
<a id="ref-mid_term_actions"></a>
-->

<a id="ref-mid_term_actions"></a>

<!-- English original
<a id="sec-14"></a>
-->

<a id="sec-14"></a>

<!-- English original
#### Mid-term actions
-->

#### 中期措施

<!-- English original
Short-term solutions alone wouldn’t sustain a healthy atmosphere—for example, one of our short-term tactics<a id="ref-idm140087952905216"></a> was to silence alerts without actually fixing the cause. Within three months, we also took the following actions:
-->

单靠短期解决方案无法维持健康的氛围——例如，我们的短期策略之一<a id="ref-idm140087952905216"></a>是在不实际解决原因的情况下保持告警。在三个月内，我们还采取了以下措施：

<!-- English original
- <strong>Limited operational work to on-call time as much as possible</strong> (see [Chapter 29](http://bit.ly/2LQYspl) in <em>Site Reliability Engineering</em>) so the team could concentrate on permanent fixes and project work.
- <strong>Returned responsibility for one service back to its development team.</strong>
- <strong>Trained each other (and new team members).</strong> While training requires<a id="ref-idm140087952896832"></a> an investment of time and energy, disseminating knowledge meant that all team members (and future hires) could troubleshoot and fix issues more quickly in the future. Training coworkers improved our confidence, because we came to realize that we actually knew quite a bit about the services. As they gained knowledge, team members started to find new ways to manage services, improving their reliability and reducing overload.
- <strong>Brought in SREs from the remote team to staff some of our on-call shifts and participate in training.</strong> They noticed the strain on the team and provided some valuable new perspective.
- <strong>Backfilled the two open roles on the team.</strong>
- <strong>Tackled each alert as the silences expired.</strong> We discussed repetitive pages and pages that resulted in no action at length in the weekly production meeting, which led us to tune alerts and/or fix the underlying problems. While these were important (and obvious) actions, we only had the space to analyze and take action once the alert was silenced and not creating constant noise.
- <strong>Organized listening events.</strong> Management (including the skip-level manager and team leads) made a conscious effort to listen to the team’s pain points and to find a team-driven solution.
- <strong>Added perspective.</strong> Hope is not a strategy, but it certainly helps team morale. With the promise of new members joining the on-call rotation, a shift to clearer priorities, and an end to noise-generating projects, the team’s mood improved.
-->

- <strong>尽可能将操作工作限制在尽可能多的时间内</strong>（参见[第 29 章](http://bit.ly/2LQYspl)在<em>SRE 中</em> ) 使团队可以专注于永久性修复和项目工作。
- <strong>将一项服务的责任归还给其开发团队。</strong>
- <strong>互相训练（和新的团队成员）。</strong> 虽然培训需要<a id="ref-idm140087952896832"></a> 投入时间和精力，但传播知识意味着所有团队成员（和未来的员工）都可以在未来更快地解决和解决问题。培训同事提高了我们的信心，因为我们开始意识到我们实际上对这些服务知之甚少。随着他们获得知识，团队成员开始寻找管理服务、提高可靠性和减少过载的新方法。
- <strong>从远程团队引入 SRE 来为我们的一些值班轮班人员提供服务并参与培训。</strong> 他们注意到了团队的压力，并提供了一些有价值的新视角。
- <strong>回填了团队中的两个开放角色。</strong>
- <strong>在静音到期时处理每个告警。</strong> 我们讨论了重复的值班告警和值班告警，这些告警导致每周生产会议没有任何行动，这导致我们调整告警和/或解决潜在问题。虽然这些是重要的（而且很明显的）动作，但我们只有在告警被静音并且没有产生持续噪音的情况下才有分析和采取行动的空间。
- <strong>组织听力活动。</strong> 管理层（包括跳过级经理和团队负责人）有意识地努力倾听团队的痛点并找到团队驱动的解决方案。
- <strong>增加视角。</strong> 希望不是一种策略，但它肯定有助于团队士气。随着新成员加入值班轮值、转向更明确的优先级以及结束噪音产生项目的承诺，团队的情绪得到了改善。

<!-- English original
<a id="ref-long_term_actions"></a>
-->

<a id="ref-long_term_actions"></a>

<!-- English original
<a id="sec-15"></a>
-->

<a id="sec-15"></a>

<!-- English original
#### Long-term actions
-->

#### 长期措施

<!-- English original
To help maintain our newfound stability, we are currently aligning our SLOs with the SLOs of their service backends, and working toward making the services more uniform.<a id="ref-idm140087952884416"></a> Uniformity has a double benefit: it decreases cognitive load for SREs and makes it easier to write automation that can be used across services. We’re also reviewing services that have been around for a long time and updating them to current production standards. For example, some services are operating poorly under load that’s increased significantly over the years. Some services need to be updated per changes to their backend services’ policies. Other services simply haven’t been updated for several years.
-->

为了帮助保持我们新发现的稳定性，我们目前正在将我们的 SLO 与其服务后端的 SLO 保持一致，并努力使服务更加统一。<a id="ref-idm140087952884416"></a> 统一性具有双重优势：它减少了 SRE 的认知负荷，并使编写可跨服务使用的自动化更容易。我们还在审查已经存在很长时间的服务并将其更新到当前的生产标准。例如，一些服务在负载下运行不佳，多年来显着增加。某些服务需要每次更改其后端服务策略时进行更新。其他服务已经好几年没有更新了。

<!-- English original
<a id="ref-effects"></a>
-->

<a id="ref-effects"></a>

<!-- English original
<a id="sec-16"></a>
-->

<a id="sec-16"></a>

<!-- English original
### Effects
-->

### 成效

<!-- English original
A few months after our first brainstorming meeting, results began to surface: on-call shifts became quieter, and our team managed to quickly and efficiently deal with a difficult incident collaboratively as a group.<a id="ref-idm140087952882464"></a> A bit later, new team members arrived. When we discussed psychological safety during a round-table session, the new members said they couldn’t imagine that the team ever had such problems. In fact, they saw our team as a warm and safe place to work. About one year after the original escalation, little of the original overload remained and an anonymous survey showed that team members now felt the team was effective and safe.
-->

在我们第一次集思广益的几个月后，结果开始浮出水面：值班轮班变得更安静，我们的团队设法快速有效地作为一个团队协作处理困难的事件。<a id="ref-idm140087952882464"></a> 过了一会儿，新的团队成员来了。当我们在圆桌会议上讨论心理安全时，新成员说他们无法想象团队曾经遇到过这样的问题。事实上，他们认为我们的团队是一个温暖而安全的工作场所。在最初的升级大约一年后，原始的超载几乎没有，一项匿名调查显示，团队成员现在认为团队是有效和安全的。

<!-- English original
<a id="ref-lessons_learned-id00090"></a>
-->

<a id="ref-lessons_learned-id00090"></a>

<!-- English original
<a id="sec-17"></a>
-->

<a id="sec-17"></a>

<!-- English original
### Lessons Learned
-->

### 经验教训

<!-- English original
Workplace changes can have a psychological impact on the people on the team—after all, your teammates are not machines.<a id="ref-idm140087952876096"></a> You need to attend to the team’s stress levels so that people start trusting each other enough to work together; otherwise, the team can enter a vicious cycle of overload that causes stress, which in turn prevents you from tackling overload.
-->

工作场所的变化会对团队中的人产生心理影响——毕竟，你的队友不是机器。<a id="ref-idm140087952876096"></a> 你需要关注团队的压力水平，以便人们开始相互信任到足以一起工作；否则，团队可能会进入导致压力的超载恶性循环，这反过来又会阻止你应对超负荷。

<!-- English original
Perceived overload <em>is</em>, in fact, overload, and has as much impact to a team as work overload caused by other factors. In our case, our sister team in Sydney didn’t experience the same issues, and the number of pages we fielded didn’t actually change very much compared to previous years. Instead, the loss of two team members, increased cognitive load, increased ticket noise, and a new three-day SLO on tickets led the team to perceive overload. In the end, the difference between objective and perceived overload didn’t matter: the perceived overload of a few team members can very quickly lead to overload for the whole team.<a id="ref-idm140087952871888"></a><a id="ref-idm140087952863984"></a>
-->

感知过载 <em>是</em>，实际上是超载，对团队的影响与其他因素引起的工作过载一样大。在我们的案例中，我们在悉尼的姐妹团队没有遇到同样的问题，而且我们收到的值班告警的数量实际上并没有发生太大的变化。取而代之的是，两名团队成员的流失、认知负荷增加、工单噪音增加以及新的为期三天的工单 SLO 导致团队感知超负荷。最后，客观和感知超载之间的差异并不重要：少数团队成员的感知超载会很快导致整个团队超载。<a id="ref-idm140087952871888"></a><a id="ref-idm140087952863984"></a>

<!-- English original
<a id="ref-strategies_for_mitigating_overload"></a>
-->

<a id="ref-strategies_for_mitigating_overload"></a>

<!-- English original
<a id="sec-18"></a>
-->

<a id="sec-18"></a>

<!-- English original
## Strategies for Mitigating Overload
-->

## 缓解过载的策略

<!-- English original
An outside perspective can sometimes quite easily identify when a team is overloaded.<a id="ref-ix_ovrldmit"></a> Similarly, it’s easy to comment on what actions should have been taken in retrospect. But how do you identify overload when you’re in the middle of experiencing it? The path toward a healthy, friendly, and happy work atmosphere can be hard to visualize when you’re mired in overload. This section describes practices for both identifying and mitigating overload on your team.
-->

外部视角有时可以很容易地识别团队何时超载。<a id="ref-ix_ovrldmit"></a> 同样，很容易评论应该在回顾中采取哪些行动。但是，当你正在体验它时，你如何识别超载？当你陷入超负荷时，通往健康、友好和快乐的工作氛围的道路可能很难想象。本节介绍了在团队中识别和减轻过载的做法。

<!-- English original
<a id="ref-recognizing_the_symptoms_of_overload"></a>
-->

<a id="ref-recognizing_the_symptoms_of_overload"></a>

<!-- English original
<a id="sec-19"></a>
-->

<a id="sec-19"></a>

<!-- English original
### Recognizing the Symptoms of Overload
-->

### 识别过载的迹象

<!-- English original
It’s pretty easy to <a id="ref-idm140087952866640"></a>identify an overloaded team <a id="ref-idm140087952864848"></a>if you know the symptoms of overload:
-->

如果你知道超载的症状，<a id="ref-idm140087952866640"></a>识别超载的团队非常容易 <a id="ref-idm140087952864848"></a>：

<!-- English original
**Decreased team morale**
-->

**团队士气下降**

<!-- English original
Overload might manifest as rants and complaints. Surveys on relevant topics (job conditions, work satisfaction, projects, peers, and managers) usually reflect team morale and yield more negative results when a team is overloaded. Regular active listening sessions with team leaders can surface issues that you weren’t aware of. An essential element of active listening is to listen without judgment.
-->

超载可能表现为咆哮和抱怨。关于相关主题（工作条件、工作满意度、项目、同行和经理）的调查通常反映了团队的士气，并在团队超载时产生更多的负面结果。与团队领导者定期进行积极的聆听会话，可以解决你不知道的问题。积极倾听的一个基本要素是不加判断地倾听。

<!-- English original
**Team members working long hours, and/or working when sick**
-->

**团队成员长时间工作，和/或生病时工作**

<!-- English original
Working overtime without compensation can be a psychosocial stressor. Leaders should set a good example: work contractual hours and stay home when sick.
-->

加班加班可能是社会心理压力。领导应该树立一个很好的榜样：工作合同时间，生病时待在家里。

<!-- English original
**More frequent illness<sup><a id="ref-ch17fn5-marker"></a>[5](#ref-ch17fn5)</sup>**
-->

**更频繁的疾病<sup><a id="ref-ch17fn5-marker"></a>[5](#ref-ch17fn5)</sup>**

<!-- English original
Overworked team members tend to get run down and sick more often.
-->

过度劳累的团队成员往往会更频繁地患病和生病。

<!-- English original
**An unhealthy tasks queue**
-->

**不健康的任务队列**

<!-- English original
We recommend regularly reviewing your team’s tasks queue to see how many tickets are backlogged, who is dealing with which issues, and what tasks can be delayed or dropped. If the team is missing deadlines, or if urgent matters prevent you from performing this review regularly, the team is very likely accumulating interrupts faster than it can attend to them.
-->

我们建议你定期查看你团队的任务队列，以了解积压了多少工单、处理了哪些问题以及哪些任务可以延迟或丢弃。如果团队错过了最后期限，或者如果紧急事项阻止你定期进行此审查，则团队很可能会更快地累积中断，而不是处理这些中断。

<!-- English original
**Imbalanced metrics**
-->

**不平衡的指标**

<!-- English original
A few key <a id="ref-idm140087952857008"></a>metrics might indicate that your team is overloaded:
-->

一些关键的 <a id="ref-idm140087952857008"></a> 指标可能表明你的团队过载：

<!-- English original
- Long time periods to close a single issue
- High proportion of time spent on toil
- Large number of days to close issues originating from an on-call session
-->

- 结束单个问题的长时间段
- 花费在琐碎事务上的高比例
- 大量天数来关闭来自值班会话的问题

<!-- English original
The team should work together to decide what measures to use.<a id="ref-idm140087952844688"></a> There is no one-size-fits-all approach; every team’s overload is reflected in different ways. As a manager, don’t impose a measure on the team without getting an idea of each individual’s workload and work habits. Team members might feel that you don’t understand the work if you insist on using a specific measure. For example, if you’re evaluating load by the number of days it takes to fix an issue, one person might work a full day fixing an issue, while another person might distribute the work across several days, along with other work.
-->

团队应该共同决定使用哪些措施。<a id="ref-idm140087952844688"></a> 没有一种万能的方法；每个团队的超载都以不同的方式反映出来。作为经理，不要在不了解每个人的工作量和工作习惯的情况下对团队施加衡量。如果你坚持使用特定的措施，团队成员可能会觉得你不理解工作。例如，如果你根据解决问题所需的天数来评估负载，则一个人可能会工作一整天来解决问题，而另一个人可能会在几天内分发工作以及其他工作。

<!-- English original
<a id="ref-reducing_overload_and_restoring_team_heal"></a>
-->

<a id="ref-reducing_overload_and_restoring_team_heal"></a>

<!-- English original
<a id="sec-20"></a>
-->

<a id="sec-20"></a>

<!-- English original
### Reducing Overload and Restoring Team Health
-->

### 减轻过载，恢复团队健康

<!-- English original
After reading through the criteria, you might think your team is already overloaded. Don’t despair!<a id="ref-idm140087952836048"></a> This section provides a list of ideas to get your team back to a healthy state.
-->

阅读标准后，你可能会认为你的团队已经超载。不要绝望！<a id="ref-idm140087952836048"></a> 本节提供了让你的团队恢复健康状态的想法列表。

<!-- English original
In general, giving team members more <a id="ref-idm140087952836880"></a>control and power reduces perceived overload.<sup><a id="ref-ch17fn6-marker"></a>[6](#ref-ch17fn6)</sup> While managers might be tempted to resort to micro-management in stressful situations, it’s important to keep the team in the loop and work on prioritization together in order to increase the level of performance and job satisfaction.<sup><a id="ref-ch17fn7-marker"></a>[7](#ref-ch17fn7)</sup> This model assumes a [baseline of a functional team](http://bit.ly/2LPemR2), where you have (at minimum) a somewhat healthy relationship between management and team members, and between team members.<a id="ref-idm140087952830944"></a>
-->

一般来说，给予团队成员更多 <a id="ref-idm140087952836880"></a> 控制和力量可以减少感知到的超载。<sup><a id="ref-ch17fn6-marker"></a>[6](#ref-ch17fn6)</sup> 虽然管理者可能会在压力大的情况下诉诸微观管理，但重要的是要让团队保持在循环中并共同努力，以提高绩效和工作满意度的水平。<sup><a id="ref-ch17fn7-marker"></a>[7](#ref-ch17fn7)</sup> 该模型假设一个功能团队的 [基线](http://bit.ly/2LPemR2)，其中你（至少）在管理层和团队成员之间以及团队成员之间具有某种健康的关系。<a id="ref-idm140087952830944"></a>

<!-- English original
<a id="ref-identify_and_alleviate_psychosocial_stres"></a>
-->

<a id="ref-identify_and_alleviate_psychosocial_stres"></a>

<!-- English original
<a id="sec-21"></a>
-->

<a id="sec-21"></a>

<!-- English original
#### Identify and alleviate psychosocial stressors
-->

#### 识别并缓解心理和社会压力

<!-- English original
When it comes to fixing a dysfunctional team, first and foremost, individual team members need to regain their sense of<a id="ref-idm140087952829680"></a> psychological safety.<a id="ref-idm140087952828544"></a> A team can function only as well as its individual members.
-->

在修复一个功能失调的团队时，首先，个别团队成员需要重新获得他们对<a id="ref-idm140087952829680"></a> 心理安全的认识。<a id="ref-idm140087952828544"></a> 一个团队只能与其个人成员一样发挥作用。

<!-- English original
You can start by identifying and alleviating psychosocial stressors<sup><a id="ref-ch17fn8-marker"></a>[8](#ref-ch17fn8)</sup> for each individual and the team as a whole. Which of these factors do you actually have control over? You can’t control whether or not a team member has a major illness, but you <em>can</em> control the size of your team’s backlog (as seen in Case Study 1) or silence pages (as in Case Study 2).
-->

你可以首先为每个人和整个团队确定和减轻社会心理压力<sup><a id="ref-ch17fn8-marker"></a>[8](#ref-ch17fn8)</sup>。你实际上可以控制哪些因素？你无法控制团队成员是否患有重大疾病，但你 <em>可以</em> 控制团队积压的规模（如案例研究 1 所示）或沉默值班告警（如案例研究 2）。

<!-- English original
Communicate with your partner product developer teams, and let them know your team is overloaded. They might be able to give a helping hand, provide compassion, or even take over entire projects.
-->

与你的合作伙伴产品开发团队进行沟通，让他们知道你的团队超载。他们可能能够帮助、提供同情心，甚至接管整个项目。

<!-- English original
When your team members rely on each other and achieve a certain level of [psychological safety](http://bit.ly/2H9Tssg) (such that they’re able to take interpersonal risks), you can give more responsibility to individual team members<em>.</em> Uncovering areas of expertise and assigning point people and technical leads to specific technologies increases their self-confidence and therefore enables them to take risks.
-->

当你的团队成员相互依赖并达到一定程度的[心理安全](http://bit.ly/2H9Tssg)时（能够承担人际关系风险），你可以将更多的责任交给团队成员<em>。</em> 发现专业领域并为特定技术分配点人员和技术负责人会增加他们的自信心，从而使他们能够承担风险。

<!-- English original
Decision making should be transparent and, if possible, democratic. Each team member should have a feeling of control over the situation. For example, the brainstorming session in Case Study 2 helped the team identify and discuss issues.
-->

决策应该是透明的，如果可能的话，是民主的。每个团队成员都应该对情况有一种控制感。例如，案例研究 2 中的头脑风暴会议帮助团队识别和讨论问题。

<!-- English original
<a id="ref-prioritize_and_triage_within_one_quarter"></a>
-->

<a id="ref-prioritize_and_triage_within_one_quarter"></a>

<!-- English original
<a id="sec-22"></a>
-->

<a id="sec-22"></a>

<!-- English original
#### Prioritize and triage within one quarter
-->

#### 在一个季度内完成任务分类和优先级排序

<!-- English original
A healthy team can prioritize and triage issues. <a id="ref-idm140087952819808"></a>Case Study 1 provides a good example of this exercise: the team sat together in a room and reviewed their backlog. The review helped them realize they were overloaded. They reprioritized their work, and worked on the tasks that would quickly reduce some of the overload. The team in Case Study 2 now meets at the end of each quarter to plan and prioritize existing and future work together.
-->

一个健康的团队可以优先考虑和分类问题。<a id="ref-idm140087952819808"></a>案例研究 1 提供了这个练习的一个很好的例子：团队坐在一个房间里并审查了他们的积压情况。审查帮助他们意识到他们超载了。他们重新确定了工作的优先级，并完成了可以快速减少一些过载的任务。案例研究 2 中的团队现在在每个季度末举行会议，以计划和优先考虑现有和未来的工作。

<!-- English original
If possible, we recommend that SREs schedule <em>interrupt-free time</em> (no on-call) on their calendars, so that they have time to work on qualitatively difficult tasks like developing automation and investigating the root causes of interrupts. In Case Study 2, when the remote team gave the on-call some relief, team members then had precious time to focus on their projects.
-->

如果可能的话，我们建议 SRE 计划 <em>中断时间</em>（没有呼叫）在他们的日历上，这样他们就有时间处理诸如开发自动化和调查中断的根本原因等质量困难的任务。在案例研究 2 中，当远程团队给值班一些缓解时，团队成员有宝贵的时间专注于他们的项目。

<!-- English original
If absolutely <a id="ref-idm140087952818784"></a>necessary, drop work: in Case Study 2, the team dropped on-call support for one of their services by returning this responsibility to the development team.
-->

如果绝对需要 <a id="ref-idm140087952818784"></a>，放弃工作：在案例研究 2 中，团队通过将此责任归还给开发团队来放弃对他们的一项服务的值班支持。

<!-- English original
<a id="ref-protect_yourself_in_the_future"></a>
-->

<a id="ref-protect_yourself_in_the_future"></a>

<!-- English original
<a id="sec-23"></a>
-->

<a id="sec-23"></a>

<!-- English original
#### Protect yourself in the future
-->

#### 避免今后再次过载

<!-- English original
We strongly recommend establishing <a id="ref-idm140087952814256"></a>metrics to evaluate<a id="ref-idm140087952812816"></a> the team’s workload. Regularly review the metrics to make sure they are measuring the right things.
-->

我们强烈建议建立 <a id="ref-idm140087952814256"></a> 度量来评估 <a id="ref-idm140087952812816"></a> 团队的工作量。定期审查指标，以确保它们衡量正确的事物。

<!-- English original
Once your team emerges from overload, you can prevent future overload by taking steps to monitor or resolve the underlying problems. For example, the team in Case Study 1 now maintains a lightweight triage process to detect a growing backlog of tasks. The team in Case Study 2 is currently working on a long-term plan to align backend and service SLOs.
-->

一旦你的团队从过载中解脱出来，你就可以采取措施监控或解决潜在问题，从而防止未来的过载。例如，案例研究 1 中的团队现在维护了一个轻量级分类流程，以检测不断增长的任务。案例研究 2 中的团队目前正在制定一项长期计划，以调整后端和服务 SLO。

<!-- English original
When your team is in overload, prioritize project work that pays down repetitive toil even more than you would if you weren’t overloaded. You will profit in the future.
-->

当你的团队超载时，优先考虑重复性的项目工作，比你没有超载时的重复性更高。你将在未来获利。

<!-- English original
Finally, everyone on the team should feel responsible for the early warning signs (see [“Recognizing the Symptoms of Overload”](#ref-recognizing_the_symptoms_of_overload)) that indicate a possible overload situation. Managers should sit down and talk with team members if they feel that the team is moving toward overload.<a id="ref-idm140087952807696"></a>
-->

最后，团队中的每个人都应该对预警信号（参见 [识别过载症状”](#ref-recognizing_the_symptoms_of_overload)）感到负责，这些迹象表明可能存在超载情况。如果管理者觉得团队正朝着超负荷迈进，他们应该坐下来与团队成员交谈。<a id="ref-idm140087952807696"></a>

<!-- English original
<a id="ref-conclusion-id00091"></a>
-->

<a id="ref-conclusion-id00091"></a>

<!-- English original
<a id="sec-24"></a>
-->

<a id="sec-24"></a>

<!-- English original
## Conclusion
-->

## 结语

<!-- English original
In a perfect world, SRE teams would always be able to manage interrupts with the tactics described in our first book. But we’re only human, and sometimes our teams don’t reach that ideal. This chapter examined some of the ways that overload can consume a team and discussed how to detect and respond when it does.
-->

在一个完美的世界中，SRE 团队总是能够使用我们第一本书中描述的策略来管理中断。但我们只是人类，有时我们的团队没有达到这个理想。本章研究了超载消耗团队的一些方法，并讨论了如何检测和响应。

<!-- English original
Particularly when it comes to operational work, excessive interrupts can very easily cause a team to slip from a normal workload to overload. Frequent interrupts can lead to overload, and overload negatively affects health and productivity. Overload creates psychosocial stressors for team members, which impacts work even further, causing a self-enforcing cycle.
-->

特别是在运维工作方面，过多的中断很容易导致团队从正常工作负载滑落到超负荷。频繁的中断会导致过载，过载会对健康和生产力产生负面影响。超负荷为团队成员创造了心理社会压力源，这会进一步影响工作，从而导致自我强制循环。

<!-- English original
Perceived overload is a special form of overload that can’t be measured by the amount of toil or operational work. It is hard to pinpoint and to eliminate.
-->

感知过载是一种特殊的过载形式，无法通过琐碎事务或操作工作的数量来衡量。很难确定和消除。

<!-- English original
In order to keep a team’s workload in balance, it’s important to constantly monitor (perceived or nonperceived) overload. To better serve your users and do good work, you need to first show respect to yourself and your team. Maintaining a healthy balance in your daily work goes a long way in helping you and your team accomplish that goal.<a id="ref-idm140087952795632"></a>
-->

为了保持团队的工作量平衡，重要的是要不断监控（感知或未感知的）过载。为了更好地为你的用户服务并做好工作，你需要首先尊重你自己和你的团队。在日常工作中保持健康的平衡对于帮助你和你的团队实现这一目标大有帮助。<a id="ref-idm140087952795632"></a>

<!-- English original
## Notes
-->

## 注释

<!-- English original
<a id="ref-ch17fn1"></a><sup>[1](#ref-ch17fn1-marker)</sup> Kara A. Latorella, <em>Investigating Interruptions: Implications for Flightdeck Performance</em> (Hampton, VA: Langley Research Center, 1999), [<em>https://go.nasa.gov/2Jc50Nh</em>](https://go.nasa.gov/2Jc50Nh); NTSB, <em>Aircraft Accident Report: NWA DC-9-82 N312RC, Detroit Metro, 16 August 1987 (No. NTSB/AAR-88/05)</em> (Washington, DC: National Transportation Safety Board, 1988), [<em>http://libraryonline.erau.edu/online-full-text/ntsb/aircraft-accident-reports/AAR88-05.pdf</em>](http://libraryonline.erau.edu/online-full-text/ntsb/aircraft-accident-reports/AAR88-05.pdf).
-->

<a id="ref-ch17fn1"></a><sup>[1](#ref-ch17fn1-marker)</sup> Kara A. Latorella，<em>调查中断：对 FlightDeck 绩效的影响</em>（弗吉尼亚州汉普顿：兰利研究中心，1999 年），[<em>https://go.nasa.gov/2Jc50Nh</em>](https://go.nasa.gov/2Jc50Nh)；NTSB，<em>飞机事故报告：NWA DC-9-82 N312RC，底特律地铁，1987 年 8 月 16 日（编号 NTSB/AAR-88/05）</em>（华盛顿特区：国家运输安全委员会，1988 年，[<em>http://libraryonline.erau.edu/online-full-text/ntsb/aircraft-accident-reports/AAR88-05.pdf</em>](http://libraryonline.erau.edu/online-full-text/ntsb/aircraft-accident-reports/AAR88-05.pdf)。

<!-- English original
<a id="ref-ch17fn2"></a><sup>[2](#ref-ch17fn2-marker)</sup> Emmanuelle Brun and Malgorzata Milczarek, <em>Expert Forecast on Emerging Psychosocial Risks Related to Occupational Safety and Health</em> (Bilbao, Spain: European Agency for Safety and Health at Work, 2007), [<em>https://osha.europa.eu/en/tools-and-publications/publications/reports/7807118</em>](https://osha.europa.eu/en/tools-and-publications/publications/reports/7807118); M. Melchior, I. Niedhammer, L. F. Berkman, and M. Goldberg, “Do Psychosocial Work Factors and Social Relations Exert Independent Effects on Sickness Absence? A Six-Year Prospective Study of the GAZEL Cohort,” <em>Journal of Epidemiology and Community Health</em> 57, no. 4 (2003): 285–93, [<em>http://jech.bmj.com/content/jech/57/4/285.full.pdf</em>](http://jech.bmj.com/content/jech/57/4/285.full.pdf).
-->

<a id="ref-ch17fn2"></a><sup>[2](#ref-ch17fn2-marker)</sup> Emmanuelle Brun 和 Malgorzata Milczarek，<em>关于职业安全与健康相关的新兴心理社会风险的专家预测</em>（西班牙毕尔巴鄂：欧洲安全与健康机构，2007 年），[<em>https://osha.europa.eu/en/tools-and-publications/publications/reports/7807118</em>](https://osha.europa.eu/en/tools-and-publications/publications/reports/7807118)；M. Melchior、I. Niedhammer、L. F. Berkman 和 M. Goldberg，“心理社会工作因素和社会关系对疾病缺失产生独立影响吗？对 Gazel 队列的六年前瞻性研究”，<em>Journal 流行病学和社区健康</em> 57，第 4 (2003): 285–93, [<em>http://jech.bmj.com/content/jech/57/4/285.full.pdf</em>](http://jech.bmj.com/content/jech/57/4/285.full.pdf)。

<!-- English original
<a id="ref-ch17fn3"></a><sup>[3](#ref-ch17fn3-marker)</sup> For context, according to estimates, an SRE needed at least one additional day of ticket follow-up per shift.
-->

<a id="ref-ch17fn3"></a><sup>[3](#ref-ch17fn3-marker)</sup> 就上下文而言，据估计，SRE 至少需要每班额外一天的工单跟进。

<!-- English original
<a id="ref-ch17fn4"></a><sup>[4](#ref-ch17fn4-marker)</sup> We used the Google program based on Project Aristotle: [<em>http://bit.ly/2LPemR2</em>](http://bit.ly/2LPemR2).
-->

<a id="ref-ch17fn4"></a><sup>[4](#ref-ch17fn4-marker)</sup> 我们使用了基于亚里士多德项目的 Google 程序：[<em>http://bit.ly/2LPemR2</em>](http://bit.ly/2LPemR2)。

<!-- English original
<a id="ref-ch17fn5"></a><sup>[5](#ref-ch17fn5-marker)</sup> Kurt G. I. Wahlstedt and Christer Edling, “Organizational Changes at a Postal Sorting Terminal—Their Effects Upon Work Satisfaction, Psychosomatic Complaints and Sick Leave,” <em>Work and Stress</em> 11, no. 3 (1997): 279–91.
-->

<a id="ref-ch17fn5"></a><sup>[5](#ref-ch17fn5-marker)</sup> Kurt G. I. Wahlstedt 和 Christer Edling，“邮政分类终端的组织变化——它们对工作满意度、心身抱怨和病假的影响”，<em>工作和压力</em> 11，第 1 期。3（1997）：279-91。

<!-- English original
<a id="ref-ch17fn6"></a><sup>[6](#ref-ch17fn6-marker)</sup> Robert A. Karasek Jr., “Job Demands, Job Decision Latitude, and Mental Strain—Implications for Job Redesign,” <em>Administrative Science Quarterly</em> 24, no. 2 (1979): 285–308.
-->

<a id="ref-ch17fn6"></a><sup>[6](#ref-ch17fn6-marker)</sup> Robert A. Karasek Jr.，“工作需求、工作决策自由度和精神压力——对工作重新设计的影响”，<em>行政科学季刊</em> 24，第 3 期。2（1979）：285–308。

<!-- English original
<a id="ref-ch17fn7"></a><sup>[7](#ref-ch17fn7-marker)</sup> Frank W. Bond and David Bunce, “Job Control Mediates Change in a Work Reorganization Intervention for Stress Reduction,” <em>Journal of Occupational Health Psychology</em> 6, no. 4 (2001): 290–302; Toby D. Wall, Paul R. Jackson, and Keith Davids, “Operator Work Design and Robotics System Performance: A Serendipitous Field Study,” <em>Journal of Applied Psychology</em> 77, no. 3 (1992): 353–62.
-->

<a id="ref-ch17fn7"></a><sup>[7](#ref-ch17fn7-marker)</sup> Frank W. Bond 和 David Bunce，“工作控制调节工作重组干预以减轻压力”，<em>职业健康心理学杂志</em> 6，第 6 期。4（2001）：290–302；Toby D. Wall、Paul R. Jackson 和 Keith Davids，“运营商工作设计和机器人系统性能：一个偶然的实地研究”，<em>应用心理学杂志</em> 77，第 3 期。3（1992）：353-62。

<!-- English original
<a id="ref-ch17fn8"></a><sup>[8](#ref-ch17fn8-marker)</sup> Brun and Malgorzata, <em>Expert Forecast</em>.
-->

<a id="ref-ch17fn8"></a><sup>[8](#ref-ch17fn8-marker)</sup> Brun 和 Malgorzata，<em>专家预测</em>。
