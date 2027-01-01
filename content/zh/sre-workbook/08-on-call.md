{
  "title": "第 8 章 值班",
  "heading": "第 8 章 值班",
  "weight": 17,
  "translationKey": "sre-workbook/08-on-call",
  "source": "https://learning.oreilly.com/library/view/the-site-reliability/9781492029496/ch08.html",
  "previous": "08-00-part-ii-practices",
  "following": "09-incident-response"
}

> **机器翻译**：本页为机器翻译初稿，部分内容已校订。

<!-- English original
# Chapter 8. On-Call
-->

<!-- English original
<a id="ref-on_call"></a>
-->

<a id="ref-on_call"></a>

<!-- English original
<em>By Ollie Cook, Sara Smollett, Andrea Spadaccini,<br> Cara Donnelly, Jian Ma, and Garrett Plasky (Evernote)<br> with Stephen Thorne and Jessie Yang</em>
-->

<em>作者：Ollie Cook, Sara Smollett, Andrea Spadaccini,<br> Cara Donnelly, Jian Ma, and Garrett Plasky (Evernote)<br> 协作：Stephen Thorne and Jessie Yang</em>

<!-- English original
Being on-call means being available during a set period of time, and being ready to respond to production incidents during that time with appropriate urgency. <em>Site Reliability Engineers</em> (SREs) are often required to take part in on-call rotations.<a id="ref-ix_onc"></a> During on-call shifts, SREs diagnose, mitigate, fix, or escalate incidents as needed. In addition, SREs are regularly responsible for nonurgent production duties.<a id="ref-idm140087956826976"></a>
-->

值班意味着在指定时段内保持联络畅通，随时准备根据生产事件的紧急程度及时响应。<em>站点可靠性工程师</em>（SRE）通常需要参加轮值。<a id="ref-ix_onc"></a>当班期间，SRE 工程师按需诊断问题、采取止血措施、修复故障或升级处理。此外，他们还要定期承担非紧急的生产运维工作。<a id="ref-idm140087956826976"></a>

<!-- English original
At Google, being on-call is one of the defining characteristics of SRE. SRE teams mitigate incidents, repair production problems, and automate operational tasks. Since most of our SRE teams have not yet fully automated all their operational tasks, escalations need human points of contact—on-call engineers. Depending on how critical the supported systems are, or the state of development the systems are in, not all SRE teams may need to be on-call. In our experience, most SRE teams staff on-call shifts.
-->

在 Google，值班是 SRE 工作的一大特点。SRE 团队负责在事件发生时止血、修复生产问题，并将运维任务自动化。大多数 SRE 团队还没有实现全部运维任务的自动化，所以遇到需要升级处理的问题时，仍要有人接手，这就是值班工程师。一个团队是否需要值班，取决于所支持系统的重要程度和开发阶段。根据我们的经验，大多数 SRE 团队都会安排值班。

<!-- English original
On-call is a large and complex topic, saddled with many constraints and a limited margin for trial and error. [Chapter 11](http://bit.ly/2JgUBU7) of our first book (<em>Site Reliability Engineering</em>), “Being On-Call,” already explored this topic. This chapter addresses specific feedback and questions we received about that chapter. These include the following:
-->

值班是一个庞大而复杂的话题，背负着许多约束和有限的反复试验。[第 11 章](http://bit.ly/2JgUBU7) 在我们的第一本书（<em>SRE</em>）中，“值班”，已经探讨过这个话题。本章讨论了我们收到的有关该章节的具体反馈和问题。其中包括以下内容：

<!-- English original
- “We are not Google; we’re much smaller. We don’t have as many people in the rotation, and we don’t have sites in different time zones. What you described in your first book is irrelevant to me.”
- “We have a mixture of developers and DevOps for on-call rotation. What’s the best way to organize them? Split the responsibilities?”
- “Our on-call engineer gets paged about a hundred times in a typical 24-hour shift. A lot of pages get ignored, while the real problems are buried under the pile. Where should we start?”
- “We have a high turnover rate for on-call rotations. How do you address the knowledge gap within the team?”
- “We want to reorg our DevOps team into SRE.<sup><a id="ref-ch08fn1-marker"></a>[1](#ref-ch08fn1)</sup> What’s the difference between SRE on-call, DevOps on-call, and developers on-call? Please be specific, because the DevOps team is very concerned about this.”
-->

- “我们不是 Google，我们的规模要小得多。轮值中没有那么多人，也没有不同时区的网站。你在第一本书中描述的内容与我无关。”
- “我们有开发人员和 DevOps 的组合来进行值班轮值。组织它们的最佳方式是什么？将责任分开？”
- “我们的值班工程师在一个典型的 24 小时轮班中值班了大约 100 次。很多值班告警被忽略，而真正的问题却被埋在堆里。我们应该从哪里开始？”
- “我们的值班轮值的周转率很高。你如何解决团队内部的知识差距？”
- “我们希望将我们的 DevOps 团队重新组织到 SRE 中。<sup><a id="ref-ch08fn1-marker"></a>[1](#ref-ch08fn1)</sup> SRE 值班、DevOps 值班和开发人员值班之间有什么区别？请具体说明，因为 DevOps 团队非常关注这一点。”

<!-- English original
We offer practical advice for these situations. Google is a large company with a mature SRE organization, but much of what we’ve learned over the years can be applied to any company or organization, regardless of size or maturity. Google has hundreds of on-call rotations across services of all sizes, and various on-call setups from simple to complicated. On-call is not exclusively an SRE function: many developer teams are directly on-call for their service. Each on-call setup meets the need of a particular service.
-->

我们为这些情况提供实用建议。Google 是一家拥有成熟 SRE 组织的大公司，但我们多年来学到的大部分内容都可以应用于任何公司或组织，无论规模或成熟度如何。Google 在各种规模的服务中有数百个值班轮值，以及从简单到复杂的各种值班设置。值班不仅是 SRE 功能：许多开发人员团队直接为其服务提供服务。每个值班设置都可以满足特定服务的需求。

<!-- English original
This chapter describes on-call setups both within Google and outside of Google. While your setup and situation will likely differ from our specific examples, the essential concepts we cover are widely applicable.
-->

本章介绍 Google 和 Google 外部的值班设置。虽然你的设置和情况可能与我们的具体示例不同，但我们涵盖的基本概念已广泛适用。

<!-- English original
We then delve into the anatomy of pager load, explaining what causes pager load. We suggest strategies to optimize on-call setup and minimize that load.
-->

然后我们深入研究值班告警负荷的解剖结构，解释导致值班告警负荷的原因。我们建议优化值班设置并最大限度地减少负载的策略。

<!-- English original
Finally, we share two examples of practices inside Google: on-call flexibility and on-call team dynamics. These practices show that no matter how mathematically sound an on-call setup is, you cannot solely rely on logistics of the on-call setup. Incentives and human nature play an important role, and should also be taken into account.
-->

最后，我们分享了 Google 内部实践的两个例子：值班灵活性和值班团队动态。这些实践表明，无论在数学上如何进行值班设置，你都不能仅依赖值班设置的物流。激励和人性起着重要作用，也应该考虑到。

<!-- English original
<a id="ref-recap_of_quotation_markbeing_on_callquota"></a>
-->

<a id="ref-recap_of_quotation_markbeing_on_callquota"></a>

<!-- English original
<a id="sec-1"></a>
-->

<a id="sec-1"></a>

<!-- English original
## Recap of “Being On-Call” Chapter of First SRE Book
-->

## 回顾《站点可靠性工程》中的值班一章

<!-- English original
<em>Site Reliability Engineering</em>, in [“Being On-Call”](http://bit.ly/2JgUBU7), explains the principles behind on-call rotations at Google. This section discusses the main points of that chapter.
-->

<em>SRE</em>，在 [“ Being 值班”](http://bit.ly/2JgUBU7) 中解释了 Google 值班轮值背后的原理。本节讨论该章节的要点。

<!-- English original
At Google, the overall goal of being on-call is to provide coverage for critical services, while making sure that we never achieve reliability at the expense of an on-call engineer’s health.<a id="ref-idm140087956799200"></a> As a result, SRE teams strive for <em>balance</em>. SRE work should be a healthy mix of duties: on-call and project work.<a id="ref-idm140087956795328"></a> Specifying that SREs spend at least 50% of their time on project work means that teams have time to tackle the projects required to strategically address any problems found in production. Team staffing must be adequate to ensure time for project work.
-->

在 Google，值班的总体目标是为关键服务提供覆盖范围，同时确保我们永远不会以值班工程师的健康为代价实现可靠性。<a id="ref-idm140087956799200"></a> 因此，SRE 团队争取 <em>平衡</em>。SRE 工作应该是一个健康的职责组合：值班和项目工作。<a id="ref-idm140087956795328"></a> 指定 SRE 将至少 50% 的时间用于项目工作意味着团队有时间处理战略性地解决生产中发现的任何问题所需的项目。团队人员配置必须足以确保项目工作时间。

<!-- English original
We target a maximum of two incidents per on-call shift,<sup><a id="ref-ch08fn2-marker"></a>[2](#ref-ch08fn2)</sup> to ensure adequate time for follow-up. If the pager load gets too high, corrective action is warranted. (We explore pager load later in this chapter.)
-->

我们针对每个值班班次最多发生两次事件，<sup><a id="ref-ch08fn2-marker"></a>[2](#ref-ch08fn2)</sup> 以确保有足够的时间进行跟进。如果值班告警负荷过高，则需要采取纠正措施。（我们在本章后面探讨值班告警负荷。）

<!-- English original
<em>Psychological safety</em><sup><a id="ref-ch08fn3-marker"></a>[3](#ref-ch08fn3)</sup> is vital for effective on-call rotations. Since being on-call can be daunting and highly stressful, on-call engineers should be fully supported by a series of procedures and escalation paths to make their lives easier.<a id="ref-idm140087956790192"></a>
-->

<em>心理安全</em><sup><a id="ref-ch08fn3-marker"></a>[3](#ref-ch08fn3)</sup>对于有效的呼叫轮值至关重要。由于值班可能令人生畏且压力很大，因此值班工程师应该得到一系列程序和升级路径的充分支持，以使他们的生活更轻松。<a id="ref-idm140087956790192"></a>

<!-- English original
On-call usually implies some amount of out-of-hours work. We believe this work should be compensated. While different companies may choose to handle this in different ways, Google offers time-off-in-lieu or cash compensation, capped at some proportion of the overall salary. The compensation scheme provides an incentive for being part of on-call, and ensures that engineers do not take on too many on-call shifts for economic reasons.
-->

值班通常意味着一些非工作时间的工作。我们认为这项工作应该得到补偿。虽然不同的公司可能会选择以不同的方式处理这个问题，但 Google 提供了休假或现金补偿，这些薪酬限制在整体工资的一定比例上。薪酬计划为成为值班的一部分提供了动力，并确保工程师不会因经济原因承担太多的值班班次。

<!-- English original
<a id="ref-example_on_call_setups_within_google_and"></a>
-->

<a id="ref-example_on_call_setups_within_google_and"></a>

<!-- English original
<a id="sec-2"></a>
-->

<a id="sec-2"></a>

<!-- English original
## Example On-Call Setups Within Google and Outside Google
-->

## Google 内外的值班安排示例

<!-- English original
This section describes real-world examples of on-call setups at Google and Evernote, a California company that develops a cross-platform app that helps individuals and teams create, assemble, and share information.<a id="ref-ix_oncexG"></a> For each company, we explore the reasoning behind on-call setups, general on-call philosophy, and on-call practices.
-->

本节描述了 Google 和 Evernote 的值班设置的真实示例，该公司开发了一个跨平台应用程序，帮助个人和团队创建、组装和共享信息。<a id="ref-ix_oncexG"></a> 对于每家公司，我们都将探讨值班设置、一般值班理念和值班实践背后的推理。

<!-- English original
<a id="ref-google_forming_a_new_team"></a>
-->

<a id="ref-google_forming_a_new_team"></a>

<!-- English original
<a id="sec-3"></a>
-->

<a id="sec-3"></a>

<!-- English original
### Google: Forming a New Team
-->

### Google：组建新团队

<!-- English original
<a id="ref-initial_scenario"></a>
-->

<a id="ref-initial_scenario"></a>

<!-- English original
<a id="sec-4"></a>
-->

<a id="sec-4"></a>

<!-- English original
#### Initial scenario
-->

#### 初始情况

<!-- English original
A few years ago, Sara, an SRE at Google Mountain View, started a new SRE team that needed to be on-call within three months.<a id="ref-ix_SREteam"></a><a id="ref-idm140087956776256"></a> To put this in perspective, most SRE teams at Google do not expect new hires to be ready for on-call before three to nine months. The new Mountain View SRE team would support three Google Apps services that were previously supported by an SRE team in Kirkland, Washington (a two-hour flight from Mountain View). The Kirkland team had a sister SRE team in London, which would continue to support these services alongside the new Mountain View SRE team, and distributed product development teams.<sup><a id="ref-ch08fn4-marker"></a>[4](#ref-ch08fn4)</sup>
-->

几年前，Google Mountain View 的 SRE SARA 成立了一个新的 SRE 团队，需要在三个月内进行值班。<a id="ref-ix_SREteam"></a><a id="ref-idm140087956776256"></a> 从这个角度来看，Google 的大多数 SRE 团队都不希望在三到九个月之前为值班做好准备。新的 Mountain View SRE 团队将支持之前在华盛顿州柯克兰的 SRE 团队支持的三项 Google Apps 服务（距离 Mountain View 的两小时航班）。Kirkland 团队在伦敦有一个姐妹 SRE 团队，该团队将继续与新的 Mountain View SRE 团队一起支持这些服务，并分发产品开发团队。<sup><a id="ref-ch08fn4-marker"></a>[4](#ref-ch08fn4)</sup>

<!-- English original
The new Mountain View SRE team came together quickly, assembling seven people:
-->

新山景 SRE 团队迅速聚集了七人：

<!-- English original
- Sara, an SRE tech lead
- Mike, an experienced SRE from another SRE team
- A transfer from a product development team who was new to SRE
- Four new hires (“Nooglers”)
-->

- Sara，SRE 技术负责人
- Mike，来自另一个 SRE 团队的经验丰富的 SRE
- SRE 新手产品开发团队的转移
- 四名新员工（“Nooglers”）

<!-- English original
Even when a team is mature, going on-call for new services is always challenging, and the new Mountain View SRE team was a relatively junior team. Nonetheless, the new team was able to onboard the services without sacrificing service quality or project velocity. They made immediate improvements to the services, including lowering machine costs by 40%, and fully automating release rollouts with canarying and other safety checks. The new team also continued to deliver reliable services, targeting 99.98% availability, or roughly 26 minutes of downtime per quarter.
-->

即使在一个团队成熟时，值班寻求新的服务总是具有挑战性，而新的 Mountain View SRE 团队是一支相对较小的团队。尽管如此，新团队能够在不牺牲服务质量或项目速度的情况下加入服务。他们立即改进了服务，包括降低了 40% 的机器成本，以及通过金丝雀部署和其他安全检查完全自动化发布部署。新团队还继续提供可靠的服务，目标是 99.98% 的可用性，或每季度大约 26 分钟的停机时间。

<!-- English original
How did the new SRE team bootstrap themselves to accomplish so much? Through starter projects, mentoring, and training.
-->

新的 SRE 团队是如何引导自己取得如此多的成就的？通过初学者项目、指导和培训。

<!-- English original
<a id="ref-training_roadmap"></a>
-->

<a id="ref-training_roadmap"></a>

<!-- English original
<a id="sec-5"></a>
-->

<a id="sec-5"></a>

<!-- English original
#### Training roadmap
-->

#### 培训计划

<!-- English original
Although the new SRE team didn’t know much about their services, Sara and Mike were familiar with Google’s production environment and SRE. <a id="ref-idm140087956764256"></a><a id="ref-idm140087956763552"></a>As the four Nooglers completed company orientation, Sara and Mike compiled a<a id="ref-idm140087956760944"></a> checklist of two dozen focus areas for people to practice before going on-call, such as:
-->

尽管新的 SRE 团队对他们的服务了解不多，但 Sara 和 Mike 熟悉 Google 的生产环境和 SRE。<a id="ref-idm140087956764256"></a><a id="ref-idm140087956763552"></a>由于四名 Nooglers 完成了公司定位，Sara 和 Mike 编制了两打重点领域的<a id="ref-idm140087956760944"></a>清单，供人们在值班前练习，例如：

<!-- English original
- Administering production jobs
- Understanding debugging info
- “Draining” traffic away from a cluster
- Rolling back a bad software push
- Blocking or rate-limiting unwanted traffic
- Bringing up additional serving capacity
- Using the monitoring systems (for alerting and dashboards)
- Describing the architecture, various components, and dependencies of the services
-->

- 管理生产工作
- 了解调试信息
- 将流量从集群中移走
- 回滚一个糟糕的软件推送
- 阻止或限速限制不需要的流量
- 提高额外的服务能力
- 使用监控系统（用于告警和仪表盘）
- 描述服务的架构、各种组件和依赖关系

<!-- English original
The Nooglers found some of this information on their own by researching existing documentation and <em>codelabs</em> (guided, hands-on coding tutorials) and gained understanding on relevant topics by working on their starter projects.<a id="ref-idm140087956751776"></a> When a team member learned about specific topics relevant to the Nooglers’ starter projects, that person led a short, impromptu session to share that information with the rest of the team. Sara and Mike covered the remaining topics. The team also held lab sessions to perform common debugging and mitigation tasks to help everyone build muscle memory and gain confidence in their abilities.
-->

新入职的 Google 员工通过查阅现有文档和 <em>Codelab</em>（带有操作指导的编程实训教程）自行找到了部分资料，又通过入门项目加深了对相关主题的理解。<a id="ref-idm140087956751776"></a>团队成员一旦掌握了与入门项目相关的知识，就会临时组织一次简短的分享会，向其他人介绍所学内容。其余主题由 Sara 和 Mike 讲解。团队还安排了实操课，让大家反复练习常见的调试和止血操作，形成肌肉记忆，增强信心。

<!-- English original
In addition to the checklist, the new SRE team ran a series of “deep dives” to dig into their services. The team browsed monitoring consoles, identified running jobs, and tried debugging recent pages. Sara and Mike explained that an engineer <em>didn’t</em> need years of expertise with each of the services to become reasonably proficient. They coached the team to explore a service from first principles, and encouraged Nooglers to become familiar with the services. They were open about the limits of their knowledge, and taught others when to ask for help.
-->

除了清单之外，新的 SRE 团队还进行了一系列“深入潜水”来挖掘他们的服务。该团队浏览了监控控制台，确定了正在运行的作业，并尝试调试最近的值班告警。Sara 和 Mike 解释说，工程师 <em>不需要</em> 需要多年的专业知识才能变得相当熟练。他们指导团队探索第一原则的服务，并鼓励 Nooglers 熟悉这些服务。他们对自己知识的局限性持开放态度，并教导他人何时寻求帮助。

<!-- English original
Throughout the ramp-up, the new SRE team wasn’t alone. Sara and Mike traveled to meet the other SRE teams and product developers and learn from them. The new SRE team met with the Kirkland and London teams by holding video conferences, exchanging email, and chatting over IRC. In addition, the team attended weekly production meetings, read daily on-call handoffs and postmortems, and browsed existing service documentation. A Kirkland SRE visited to give talks and answer questions. A London SRE put together a thorough set of disaster scenarios and ran them during Google’s disaster recovery training week (see the section [“Preparedness and Disaster Testing”](http://bit.ly/2JiPfaV) in <em>Site Reliability Engineering</em>, Chapter 33).
-->

在整个升级过程中，新的 SRE 团队并不孤单。Sara 和 Mike 前往与其他 SRE 团队和产品开发人员会面并向他们学习。新的 SRE 团队通过举办视频会议、交换电子邮件和通过 IRC 聊天与 Kirkland 和 London 团队会面。此外，该团队还参加了每周生产会议，每天阅读值班切换和事后复盘，并浏览现有的服务文档。Kirkland SRE 访问了会谈和回答问题。伦敦 SRE 汇集了一组详尽的灾难场景，并在 Google 的灾难恢复培训周期间运行它们（参见[“准备和灾害测试”](http://bit.ly/2JiPfaV) 中的<em>SRE</em>，第 33 章）。

<!-- English original
The team also practiced being on-call through “Wheel of Misfortune” training exercises (see the section [“Disaster Role Playing”](http://bit.ly/2Hb8ONg) in <em>Site Reliability Engineering</em>, Chapter 28), where they role-played recent incidents to practice debugging production problems. During these sessions, all SREs were encouraged to offer suggestions on how to resolve mock production failures. After everyone ramped up, the team still held these sessions, rotating through each team member as the session leader. The team recorded these for future reference.
-->

该团队还通过“不幸之轮”训练练习进行值班练习（参见 [部分“灾难角色扮演”](http://bit.ly/2Hb8ONg)，见《<em>站点可靠性工程》</em>，第 28 章），他们在其中角色扮演最近发生的事件以练习调试生产问题。在这些会议期间，鼓励所有 SRE 就如何解决模拟生产故障提供建议。在每个人都加速之后，团队仍然举行这些会议，轮流通过每个团队成员作为会议负责人。该团队记录了这些以供将来参考。

<!-- English original
Before going on-call, the team reviewed precise guidelines about the responsibilities of on-call engineers. For example:
-->

在值班之前，该团队审查了有关值班工程师职责的精确指南。例如：

<!-- English original
- At the start of each shift, the on-call engineer reads the handoff from the previous shift.
- The on-call engineer minimizes user impact first, then makes sure the issues are fully addressed.
- At the end of the shift, the on-call engineer sends a handoff email to the next engineer on-call.
-->

- 在每个班次开始时，值班工程师从上一个班次中读取交接。
- 值班工程师首先最大限度地减少用户影响，然后确保问题得到充分解决。
- 在轮班结束时，值班工程师向下一位工程师发送一封交接电子邮件。

<!-- English original
The guidelines also specified when to escalate to others, and how to write postmortems for large incidents.
-->

该指南还规定了何时升级到他人，以及如何为大型事件编写事后复盘。

<!-- English original
Finally, the team read and updated on-call <em>playbooks</em>. Playbooks contain high-level instructions on how to respond to automated alerts. They explain the severity and impact of the alert, and include debugging suggestions and possible actions to take to mitigate impact and fully resolve the alert. In SRE, whenever an alert is created, a corresponding playbook entry is usually created.<a id="ref-idm140087956741440"></a> These guides reduce stress, the mean time to repair (MTTR), and the risk of human error.
-->

最后，团队通读并更新了值班<em>操作手册</em>。手册给出了响应自动告警的一般步骤，说明告警的严重程度和影响，提供调试建议，并列出可用于止血和彻底解决问题的措施。SRE 团队每创建一条告警，通常都会在手册里添加对应的条目。<a id="ref-idm140087956741440"></a>这些指南有助于减轻值班压力、缩短平均修复时间（MTTR），并降低人为失误的风险。

<!-- English original
> <a id="ref-maintaining_playbooks"></a>
>
> **Maintaining Playbooks**
>
> Details in playbooks go out of date at the same rate as production environment changes. <a id="ref-idm140087956732176"></a>For daily releases, playbooks might need an update on any given day. Writing good documentation, like any form of communication, is hard. So how do you maintain playbooks?
>
> Some SREs at Google advocate keeping playbook entries general so they change slowly. For example, they may have just one entry for all “RPC Errors High” alerts, for a trained on-call engineer to read, in conjunction with an architecture diagram for the currently alerting service. Other SREs advocate for step-by-step playbooks to reduce human variability and drive down MTTR. If your team has conflicting views about playbook content, the playbooks might get pulled in many directions.
>
> This is a contentious topic. If you agree on nothing else, at least decide with your team what minimal, structured details your playbooks must have, and try to notice when your playbooks have accumulated a lot of information beyond these structured details. Pencil in a project to turn new, hard-won, production knowledge into automation or monitoring consoles. If your playbooks are a deterministic list of commands that the on-call engineer runs every time a particular alert fires, we recommend implementing automation.
-->

> <a id="ref-maintaining_playbooks"></a>
>
> **维护剧本**
>
> 剧本中的详细信息以与生产环境变化相同的速度过时。<a id="ref-idm140087956732176"></a>对于每日发布，Playbooks 可能需要在任何一天进行更新。像任何形式的交流一样，编写好的文档是很困难的。那么如何维护剧本呢？
>
> Google 的一些 SRE 提倡将剧本条目保持一般，因此它们变化缓慢。例如，它们可能只有一个条目用于所有“RPC 错误高”告警，让训练有素的值班工程师与当前告警服务的架构图结合使用。其他 SRE 倡导逐步的剧本以减少人类的可变性和降低 MTTR。如果你的团队对 Playbook 内容有相互矛盾的看法，PlayBooks 可能会被拉向多个方向。
>
> 这是一个有争议的话题。如果你不同意其他任何意见，至少与你的团队决定你的剧本必须具备哪些最少的结构化细节，并尝试在你的剧本何时积累了许多超出这些结构化细节的信息。在一个项目中使用铅笔将新的、来之不易的生产知识转化为自动化或监控控制台。如果你的剧本是值班工程师每次触发特定告警时运行的命令的确定性列表，我们建议实现自动化。

<!-- English original
After two months, Sara, Mike, and the SRE transfer shadowed the on-call shifts of the outgoing Kirkland SRE team. At three months, they became the primary on-call, with the Kirkland SREs as backup. That way, they could easily escalate to the Kirkland SREs if needed. Next, the Nooglers shadowed the more experienced, local SREs and joined the rotation.
-->

两个月后，Sara、Mike 和 SRE 的转会掩盖了即将离任的 Kirkland SRE 团队的值班转变。三个月后，他们成为主要的值班，Kirkland SRE 作为替补。这样，如果需要，他们可以轻松升级到 Kirkland SRE。接下来，Nooglers 跟踪更有经验的本地 SRE 并加入了轮值。

<!-- English original
Good documentation and the various strategies discussed earlier all helped the team form a solid foundation and ramp up quickly. Although on-call can be stressful, the teams’ confidence grew enough to take action without second-guessing themselves. There was psychological safety in knowing that their responses were based on the team’s collective knowledge, and that even when they escalated, the on-call engineers were still regarded as competent engineers.
-->

良好的文档和前面讨论的各种策略都帮助团队形成了坚实的基础并迅速发展。尽管值班可能会带来压力，但团队的信心增长到足以采取行动，而不会事后猜测自己。知道他们的反应是基于团队的集体知识，心理安全是有心理安全的，即使他们升级，值班工程师仍然被视为称职的工程师。

<!-- English original
<a id="ref-afterword"></a>
-->

<a id="ref-afterword"></a>

<!-- English original
<a id="sec-6"></a>
-->

<a id="sec-6"></a>

<!-- English original
#### Afterword
-->

#### 后记

<!-- English original
While the Mountain View SREs were ramping up, they learned that their experienced, sister SRE team in<a id="ref-idm140087956722048"></a> London would be moving on to a new project, and a new team was being formed in Zürich to support the services previously supported by the London SRE team. For this second transition, the same basic approach the Mountain View SREs used proved successful. The previous investment by Mountain View SREs in developing onboarding and training materials helped the new Zürich SRE team ramp up.
-->

当山景城 SRE 正在加速发展时，他们了解到他们经验丰富的 SRE 团队在 <a id="ref-idm140087956722048"></a> 伦敦将继续进行一个新项目，并且在苏黎世成立了一个新团队，以支持伦敦 SRE 团队以前支持的服务。对于第二次过渡，山景 SRE 使用的基本方法被证明是成功的。Mountain View SRE 之前在开发入门和培训材料方面的投资帮助新的苏黎世 SRE 团队加快了发展。

<!-- English original
While the approach used by the Mountain View SREs made sense when a cohort of SREs were becoming a team, they needed a more lightweight approach when only one person joined the team at a given time. In anticipation of future turnover, the SREs created service architecture diagrams and formalized the basic training checklist into a series of exercises that could be completed semi-independently with minimal involvement from a mentor. These exercises included describing the storage layer, performing capacity increases, and reviewing how HTTP requests are routed.<a id="ref-idm140087956726928"></a><a id="ref-idm140087956722496"></a>
-->

虽然 Mountain View SRE 使用的方法在一群 SRE 成为一个团队时是有意义的，但当在给定的时间只有一个人加入团队时，他们需要一种更轻量级的方法。针对未来的营业额，SRE 创建了服务架构图表并将基本培训清单正式化为一系列练习，这些练习可以在导师的最小参与下半独立完成。这些练习包括描述存储层、执行容量增加以及回顾 HTTP 请求的路由方式。<a id="ref-idm140087956726928"></a><a id="ref-idm140087956722496"></a>

<!-- English original
<a id="ref-evernote_finding_our_feet_in_the_cloud"></a>
-->

<a id="ref-evernote_finding_our_feet_in_the_cloud"></a>

<!-- English original
<a id="sec-7"></a>
-->

<a id="sec-7"></a>

<!-- English original
### Evernote: Finding Our Feet in the Cloud
-->

### Evernote：在云端站稳脚跟

<!-- English original
<a id="ref-moving_our_on_prem_infrastructure_to_the"></a>
-->

<a id="ref-moving_our_on_prem_infrastructure_to_the"></a>

<!-- English original
<a id="sec-8"></a>
-->

<a id="sec-8"></a>

<!-- English original
#### Moving our on-prem infrastructure to the cloud
-->

#### 将本地基础设施迁至云端

<!-- English original
We didn’t set out to reengineer our on-call process, but as with many things in life, necessity is the mother of invention. <a id="ref-ix_oncexEv"></a><a id="ref-ix_cloudEv"></a> Prior to December 2016, Evernote ran only on on-prem datacenters, built to support our monolithic application. Our network and servers were designed with a specific architecture and data flow in mind. This, combined with a host of other constraints, meant we lacked the flexibility needed to support a horizontal architecture.<a id="ref-idm140087956712832"></a> Google Cloud Platform (GCP) provided a concrete solution to our problem. However, we still had one major hurdle to surmount: migrating all our production and supporting infrastructure to GCP. Fast-forward 70 days. Through a Herculean effort and many remarkable feats (for example, moving thousands of servers and 3.5 PB of data), we were happily settled in our new home. At this point, though, our job still wasn’t done: how were we going to monitor, alert, and—most importantly—respond to issues in our new environment?
-->

我们并没有打算重新设计我们的值班过程，但与生活中的许多事情一样，必要性是发明之母。<a id="ref-ix_oncexEv"></a><a id="ref-ix_cloudEv"></a> 在 2016 年 12 月之前，Evernote 仅在本地数据中心上运行，该数据中心是为支持我们的单片应用而构建的。我们的网络和服务器的设计考虑了特定的架构和数据流。这与许多其他限制相结合，意味着我们缺乏支持水平架构所需的灵活性。<a id="ref-idm140087956712832"></a> Google Cloud Platform (GCP) 为我们的问题提供了具体的解决方案。然而，我们仍然有一个主要障碍要克服：将我们所有的生产和配套基础设施迁移到 GCP。快进 70 天。通过艰巨的努力和许多非凡的壮举（例如，移动数千台服务器和 3.5 PB 的数据），我们很高兴地在新家安顿下来。不过，在这一点上，我们的工作还没有完成：我们将如何监控、告警，以及——最重要的是——应对我们新环境中的问题？

<!-- English original
<a id="ref-adjusting_our_on_call_policies_and_proces"></a>
-->

<a id="ref-adjusting_our_on_call_policies_and_proces"></a>

<!-- English original
<a id="sec-9"></a>
-->

<a id="sec-9"></a>

<!-- English original
#### Adjusting our on-call policies and processes
-->

#### 调整值班政策与流程

<!-- English original
The move to the cloud unleashed the potential for our infrastructure to grow rapidly, but our on-call policies and processes were not yet set up to handle such growth. Once the migration wrapped up, we set out to remedy the problem. In our previous physical datacenter, we built redundancy into nearly every component. This meant that while component failure was common given our size, generally no individual component was capable of negatively impacting users. The infrastructure was very stable because we controlled it—any small bump would inevitably be due to a failure somewhere in the system. Our alerting policies were structured with that in mind: a few dropped packets, resulting in a JDBC (Java Database Connectivity) connection exception, invariably meant that a VM (virtual machine) host was on the verge of failing, or that the control plane on one of our switches was on the fritz. Even before our first day in the cloud, we realized that this type of alert/response system was not tenable going forward. In a world of live migrations and network latency, we needed to take a much more holistic approach to monitoring.
-->

向云迁移释放了我们的基础设施快速增长的潜力，但我们的值班政策和流程尚未建立来处理这种增长。迁移结束后，我们着手解决问题。在我们之前的物理数据中心中，我们几乎在每个组件中都构建了冗余。这意味着虽然考虑到我们的规模，但组件故障很常见，但通常没有一个组件能够对用户产生负面影响。基础设施非常稳定，因为我们控制了它——任何小的颠簸都不可避免地是由于系统某处的故障。我们的告警策略是考虑到这一点的：一些丢弃的数据包，导致 JDBC（Java 数据库连接）连接异常，总是意味着 VM（虚拟机）主机处于失败的边缘，或者我们的一个交换机上的控制平面在弗里茨。甚至在我们在云端的第一天之前，我们就意识到这种类型的告警/响应系统在未来是站不住脚的。在实时迁移和网络延迟的世界中，我们需要采取更全面的监控方法。

<!-- English original
Reframing paging events in terms of first principles, and writing these principles down as our explicit SLOs (service level objectives), helped give the team clarity regarding what was important to alert on and allowed us to trim the fat from our monitoring infrastructure. Our focus on higher-level indicators such as API responsiveness, rather than lower-level infrastructure such as InnoDB row lock waits in MySQL, meant we could focus more time on the real pain our users experience during an outage. For our team, this meant less time spent chasing transient problems. This translated into more sleep, effectiveness, and ultimately, job satisfaction.
-->

根据第一原则重新构建呼叫事件，并将这些原则写下来作为我们明确的 SLO（服务等级目标），有助于团队清楚地了解什么是重要的告警，并允许我们从监控基础设施中减少脂肪。我们专注于 API 响应等更高级别的指标，而不是 MySQL 中的 InnoDB 行锁等较低级别的基础设施，这意味着我们可以将更多时间集中在用户在中断期间所经历的真正痛苦上。对于我们的团队来说，这意味着花在追逐瞬态问题上的时间更少。这转化为更多的睡眠、有效性，并最终转化为工作满意度。

<!-- English original
<a id="ref-restructuring_our_monitoring_and_metrics"></a>
-->

<a id="ref-restructuring_our_monitoring_and_metrics"></a>

<!-- English original
<a id="sec-10"></a>
-->

<a id="sec-10"></a>

<!-- English original
#### Restructuring our monitoring and metrics
-->

#### 重构监控体系和指标

<!-- English original
Our primary on-call rotation is staffed by a small but scrappy team of engineers who are responsible for our production<a id="ref-idm140087956708016"></a> infrastructure and a handful of other business systems (for example, staging and build pipeline infrastructure). We have a weekly, 24/7 schedule with a well-oiled handoff procedure, alongside a morning review of incidents at a daily stand-up. Our small team size and comparatively large scope of responsibility necessitates that we make every effort to keep the process burden light, and focus on closing the alert/triage/remediation/analysis loop as quickly as possible. One of the ways we achieve this is to keep our signal-to-noise ratio low by maintaining simple but effective alerting SLAs (service level agreements). We classify any <a id="ref-idm140087956694224"></a>event generated by our metrics or monitoring infrastructure into three categories:
-->

我们的主要值班轮值由一小部分但斗志旺盛的工程师组成，他们负责我们的生产<a id="ref-idm140087956708016"></a> 基础设施和少数其他业务系统（例如，分期和构建流水线基础设施）。我们有一个每周 24/7 的时间表，带有一个运转良好的交接程序，以及对每日站立事件的上午回顾。我们的小团队规模和相对较大的责任范围需要我们尽一切努力保持流程负担，并专注于尽快关闭告警/分类/修复/分析循环。我们实现这一目标的方法之一是通过保持简单但有效的告警 SLA（服务等级协议）来保持信噪比较低。我们将我们的指标或监控基础设施生成的任何 <a id="ref-idm140087956694224"></a> 事件分为三类：

<!-- English original
**P1: Deal with immediately**
-->

**P1：立即处理**

<!-- English original
- Should be immediately actionable
- Pages the on-call
- Leads to event triage
- Is SLO-impacting
-->

- 应立即采取行动
- 寻呼机提醒值班
- 导致事件分类
- 对 SLO 有影响

<!-- English original
**P2: Deal with the next business day**
-->

**P2：处理下一个工作日**

<!-- English original
- Generally is not customer-facing, or is very limited in scope
- Sends an email to team and notifies event stream channel
-->

- 通常不面向客户，或者范围非常有限
- 向团队发送电子邮件并通知事件流频道

<!-- English original
**P3: Event is informational only**
-->

**P3：事件仅供参考**

<!-- English original
- Information is gathered in dashboards, passive email, and the like
- Includes capacity planning–related information
-->

- 信息收集在仪表盘、被动电子邮件等中
- 包括容量规划相关信息

<!-- English original
Any P1 or P2 event has an incident ticket attached to it. The ticket is used for obvious tasks like event triage and tracking remediation actions, as well as for SLO impact, number of occurrences, and postmortem doc links, where applicable.
-->

任何 P1 或 P2 事件都附有事件工单。该工单用于事件分类和跟踪补救措施等明显任务，以及适用的 SLO 影响、出现次数和事后复盘文档链接。

<!-- English original
When an event pages (category P1), the on-call is tasked with assessing the impact to users. Incidents are triaged into severities from 1 to 3. For severity 1 (Sev 1) incidents, we maintain a finite set of criteria to make the escalation decision as straightforward as possible for the responder. Once the event is escalated, we assemble an incident team and begin our incident management process. The incident manager is paged, a scribe and communications lead is elected, and our communication channels open. After the incident is resolved, we conduct an automatic postmortem and share the results far and wide within the company. For events rating Sev 2 or Sev 3, the on-call responder handles the incident lifecycle, including an abbreviated postmortem for incident review.
-->

一旦事件触发值班告警（P1 类），值班人员就要评估对用户的影响。我们按严重程度将事件分为三级。对于一级事件（Sev 1），我们列出了明确的判定标准，方便响应人员快速决定是否升级处理。一旦升级，我们会组建事件响应团队，启动事件管理流程，呼叫事件经理，选出记录员和沟通负责人，并开通沟通渠道。事件解决后，我们会按惯例开展事后复盘，在全公司广泛分享结果。对于二级或三级事件（Sev 2 或 Sev 3），值班响应人员负责处理事件的全过程，包括在事件评审时做一次简要复盘。

<!-- English original
One of the benefits of keeping our process lightweight is that we can explicitly free the on-call from any expectations of project work. This empowers and encourages the on-call to take immediate follow-up action, and also to identify any major gaps in tooling or process after completing the post-incident review. In this way, we achieve a constant cycle of improvement and flexibility during every on-call shift, keeping pace with the rapid rate of change in our environment. The goal is to make every on-call shift better than the last.
-->

保持流程轻量化的好处之一是我们可以明确地将值班免于对项目工作的任何期望。这授权并鼓励值班立即采取后续行动，并在完成事后审查后确定工具或流程中的任何重大差距。通过这种方式，我们在每次值班换档过程中实现了恒定的改进和灵活性循环，与环境中的快速变化速度保持同步。目标是让每一次值班的转变都比上一个更好。

<!-- English original
<a id="ref-tracking_our_performance_over_time"></a>
-->

<a id="ref-tracking_our_performance_over_time"></a>

<!-- English original
<a id="sec-11"></a>
-->

<a id="sec-11"></a>

<!-- English original
#### Tracking our performance over time
-->

#### 持续跟踪表现

<!-- English original
With the introduction of SLOs, we wanted to track performance over time, and share that information with stakeholders within the company.<a id="ref-idm140087956675264"></a> We implemented a monthly service review meeting, open to anyone who’s interested, to review and discuss the previous month of the service. We have also used this forum to review our on-call burden as a barometer of team health, and discuss remediation actions when we exceed our pager budget. This forum has the dual purpose of spreading the importance of SLOs within the company and keeping the technical organization accountable for maintaining the health and wellness of our service and team.
-->

随着 SLO 的引入，我们希望随着时间的推移跟踪绩效，并与公司内的利益相关方分享这些信息。<a id="ref-idm140087956675264"></a> 我们实施了每月一次的服务审查会议，向任何有兴趣的人开放，以审查和讨论上个月的服务。我们还使用这个论坛来审查我们作为团队健康的晴雨表的值班负担，并在我们超出值班告警预算时讨论补救措施。该论坛的双重目的是在公司内传播 SLO 的重要性，并让技术组织对维护我们服务和团队的健康和健康负责。

<!-- English original
<a id="ref-engaging_with_cre"></a>
-->

<a id="ref-engaging_with_cre"></a>

<!-- English original
<a id="sec-12"></a>
-->

<a id="sec-12"></a>

<!-- English original
#### Engaging with CRE
-->

#### 与客户可靠性工程团队（CRE）合作

<!-- English original
Expressing our objectives in terms of SLOs provides a basis for engaging with Google’s Customer Reliability Engineering (CRE) team. <a id="ref-idm140087956685968"></a><a id="ref-idm140087956684848"></a>After we discussed our SLOs with CRE to see if they were realistic and measurable, both teams decided CRE would be paged alongside our own engineers for SLO-impacting events. It can be difficult to pinpoint root causes that are hidden behind layers of cloud abstraction, so having a Googler at our side take the guesswork out of black-box event triaging was helpful. More importantly, this exercise further reduced our MTTR, which is ultimately what our users care about.
-->

在 SLO 方面表达我们的目标为与 Google 的客户可靠性工程（CRE） 团队互动提供了基础。<a id="ref-idm140087956685968"></a><a id="ref-idm140087956684848"></a>在我们与 CRE 讨论了我们的 SLO 以查看它们是否现实且可衡量之后，两支团队都决定将 CRE 与我们自己的工程师一起发送，以进行 SLO 影响事件。找出隐藏在云抽象层后面的根本原因可能很困难，因此让 Google 人在我们身边消除黑盒事件分类的猜测是有帮助的。更重要的是，这个练习进一步减少了我们的 MTTR，这最终是我们的用户关心的。

<!-- English original
<a id="ref-sustaining_a_self_perpetuating_cycle"></a>
-->

<a id="ref-sustaining_a_self_perpetuating_cycle"></a>

<!-- English original
<a id="sec-13"></a>
-->

<a id="sec-13"></a>

<!-- English original
#### Sustaining a self-perpetuating cycle
-->

#### 维持良性循环

<!-- English original
Rather than spending all our time in the triage/root-cause analysis/postmortem cycle, we now have more time as a team to think about how we move the business forward. Specifically, this translates into projects such as improving our microservices platform and establishing production readiness criteria for our product development teams. The latter includes many of the principles we followed in restructuring our on-call, which is particularly helpful for teams in their first “carry the pager” rodeo. Thus, we perpetuate the cycle of improving on-call for everyone.
-->

我们现在有更多的时间作为一个团队来思考我们如何推动业务向前发展，而不是将所有时间都花在分类/根因分析/事后复盘周期中。具体来说，这转化为项目，例如改进我们的微服务平台和为我们的产品开发团队建立生产准备标准。后者包括我们在重组值班时遵循的许多原则，这对团队的第一次“携带值班告警”牛仔竞技表演特别有帮助。因此，我们延续了每个人改进值班的循环。

<!-- English original
<a id="ref-prac_impl_details"></a>
-->

<a id="ref-prac_impl_details"></a>

<!-- English original
<a id="sec-14"></a>
-->

<a id="sec-14"></a>

<!-- English original
## Practical Implementation Details
-->

## 具体实施细节

<!-- English original
So far, we’ve discussed details about on-call setups, both within Google and outside of Google. But what about specific considerations of being on-call? The following sections discuss these implementation details in more depth:
-->

到目前为止，我们已经讨论了有关值班设置的详细信息，无论是在 Google 还是 Google 之外。但是值班的具体考虑因素呢？以下部分更深入地讨论了这些实现细节：

<!-- English original
- Pager load—what it is, how it works, and how to manage it
- How to factor flexibility into on-call scheduling to create a healthier work/life balance for SREs
- Strategies for improving team dynamics, both within a given SRE team, and with partner <a id="ref-idm140087956668192"></a>teams <a id="ref-idm140087956669520"></a>
-->

- 值班告警负荷——它是什么，它是如何工作的，以及如何管理它
- 如何将灵活性纳入值班调度，为 SRE 创造更健康的工作/生活平衡
- 改善团队动态的策略，无论是在给定的 SRE 团队中还是与合作伙伴 <a id="ref-idm140087956668192"></a>团队 <a id="ref-idm140087956669520"></a>

<!-- English original
<a id="ref-anatomy_of_pager_load"></a>
-->

<a id="ref-anatomy_of_pager_load"></a>

<!-- English original
<a id="sec-15"></a>
-->

<a id="sec-15"></a>

<!-- English original
### Anatomy of Pager Load
-->

### 分析值班告警负荷

<!-- English original
Your pager is noisy and it’s making your team unhappy.<a id="ref-ix_oncpager"></a><a id="ref-ix_pager"></a> You’ve read through [Chapter 31](http://bit.ly/2sqRwad) in <em>Site Reliability Engineering</em>, and run regular production meetings, both with your team and the developer teams you support. Now everyone <em>knows</em> that your on-call engineers are unhappy. What next?
-->

你的值班告警嘈杂，使你的团队不满意。<a id="ref-ix_oncpager"></a><a id="ref-ix_pager"></a> 你已通读 [第 31 章](http://bit.ly/2sqRwad) 中的 <em>SRE</em> 并运行与你的团队和你支持的开发人员团队定期举行生产会议。现在每个人<em>都知道</em>你的值班工程师不满意。接下来是什么？

<!-- English original
<em>Pager load</em> is the number of paging incidents that an on-call engineer receives over a typical shift length (such as per day or per week). An incident may involve more than one page. Here, we’ll walk through the impact of various factors on pager load, and suggest techniques for minimizing future pager load.<a id="ref-idm140087956657104"></a>
-->

<em>值班告警负荷</em>是指值班工程师在一个典型班次内（如一天或一周）收到告警的事件数。一次事件可能触发多条值班告警。下面我们将分析影响告警负荷的各种因素，并介绍如何尽量减轻今后的告警负荷。<a id="ref-idm140087956657104"></a>

<!-- English original
> <a id="ref-appropriate_response_times"></a>
>
> **Appropriate Response Times**
>
> Engineers shouldn’t have to be at a computer and working on a problem within minutes of receiving a page unless there is a very good reason to do so. <a id="ref-idm140087956651328"></a><a id="ref-idm140087956653408"></a>While a complete outage of a customer-facing, revenue-generating service typically requires an immediate response, you can deal with less severe issues (for example, failing backups) within a few hours.
>
> We recommend checking your current paging setup to see if you actually <em>should</em> be paged for everything that currently triggers a page. You may be paging for issues that would be better served by automated repair (as it’s generally better for a computer to fix a problem than requiring a human to fix it) or a ticket (if it’s not actually high priority). [Table 8-1](#ref-example_realistic_response_times) shows some sample events and appropriate responses.
-->

> <a id="ref-appropriate_response_times"></a>
>
> **适当的响应时间**
>
> 除非有充分的理由这样做，否则工程师不必在计算机上并在接收值班告警的几分钟内解决问题。<a id="ref-idm140087956651328"></a><a id="ref-idm140087956653408"></a>虽然面向客户的完全中断、创收服务通常需要立即响应，但你可以在几个小时内处理不太严重的问题（例如，备份失败）。
>
> 我们建议检查你当前的发送值班告警设置，以查看你是否真的 <em>应该</em> 对当前触发值班告警的所有内容进行发送值班告警。你可能正在呼叫自动维修会更好地解决问题（因为计算机通常比要求人工修复问题更好）或工单（如果它实际上不是很高的优先级）。[表 8-1](#ref-example_realistic_response_times) 显示了一些样本事件和适当的响应。

<!-- English original
<table class="border" id="ref-example_realistic_response_times">
<caption>Table 8-1. Examples of realistic response times</caption>
<thead>
<tr>
<th><strong>Incident description</strong></th>
<th><strong>Response time</strong></th>
<th><strong>SRE impact</strong></th>
</tr>
</thead>
<tbody>
<tr>
<td>Revenue-impacting network outage</td>
<td>5 minutes</td>
<td>SRE needs to be within arm’s reach of a charged and authenticated laptop with network access at all times; cannot travel; must heavily coordinate with secondary at all times</td>
</tr>
<tr>
<td>Customer order batch processing system stuck</td>
<td>30 minutes</td>
<td>SRE can leave their home for a quick errand or short commute; secondary does not need to provide coverage during this time</td>
</tr>
<tr>
<td>Backups of a database for a pre-launch service are failing</td>
<td>Ticket (response during work hours)</td>
<td>None</td>
</tr>
</tbody>
</table>
-->

<table class="border" id="ref-example_realistic_response_times">
<caption>表 8-1　现实响应时间示例</caption>
<thead>
<tr>
<th><strong>事件描述</strong></th>
<th><strong>回应时间</strong></th>
<th><strong>SRE 影响</strong></th>
</tr>
</thead>
<tbody>
<tr>
<td>影响收入的网络中断</td>
<td>5 分钟</td>
<td>SRE 需要始终处于充电且经过身份验证的笔记本电脑的范围内；不能旅行；必须始终与二级协调</td>
</tr>
<tr>
<td>客户订单批处理系统卡住</td>
<td>30 分钟</td>
<td>SRE 可以离开家中进行快速或短途通勤；次级不需要在这段时间内提供覆盖</td>
</tr>
<tr>
<td>针对启动前服务的数据库备份失败</td>
<td>工单（工作时间内回复）</td>
<td>没有</td>
</tr>
</tbody>
</table>

<!-- English original
<a id="ref-scenario_a_team_in_overload"></a>
-->

<a id="ref-scenario_a_team_in_overload"></a>

<!-- English original
<a id="sec-16"></a>
-->

<a id="sec-16"></a>

<!-- English original
#### Scenario: A team in overload
-->

#### 情景：团队不堪重负

<!-- English original
The (hypothetical) Connection SRE Team, responsible for frontend load balancing and terminating<a id="ref-idm140087956634000"></a> end-user connections, found<a id="ref-idm140087956635088"></a> itself in a position of high pager load. They had an established pager budget of two paging incidents per shift, but for the past year they had regularly been receiving five paging incidents per shift. Analysis revealed that fully one-third of shifts were exceeding their pager budget. Members of the team heroically responded to the daily onslaught of pages but couldn’t keep up; there simply was not enough time in the day to find the root cause and properly fix the incoming issues. Some engineers left the team to join less operationally burdened teams. High-quality incident follow-up was rare, since on-call engineers only had time to mitigate immediate problems.
-->

假设有一个负责前端负载均衡和终止<a id="ref-idm140087956634000"></a>终端用户连接的 Connection SRE 团队，他们发现<a id="ref-idm140087956635088"></a>值班告警负担很重。团队原本规定每班最多处理两起触发值班告警的事件，过去一年却经常一班遇到五起。分析表明，足足有三分之一的班次超出了告警预算。尽管团队成员每天都竭尽全力应对接连不断的告警，还是忙不过来，根本没有足够的时间查明根因、妥善解决问题。有些工程师离开了团队，转去运维负担较轻的团队。值班工程师只来得及为眼前的问题止血，事件结束后很少能做深入的跟进。

<!-- English original
The team’s horizon wasn’t entirely bleak: they had a mature monitoring infrastructure that followed SRE best practices. Alerting thresholds were set to align with their SLO, and paging alerts were symptom-based in nature, meaning they fired only when customers were impacted. When senior management were approached with all of this information, they agreed that the team was in operational overload and reviewed the project plan to bring the team back to a healthy state.
-->

团队的视野并不完全黯淡：他们拥有成熟的监控基础设施，遵循 SRE 最佳实践。告警阈值设置为与其 SLO 一致，值班告警本质上是基于症状的，这意味着它们仅在客户受到影响时才会触发。当与高级管理人员联系到所有这些信息时，他们同意该团队处于运营超负荷状态，并审查了项目计划，以使团队恢复健康状态。

<!-- English original
In less positive news, over time the Connection team had taken ownership of software components from more than 10 developer teams and had hard dependencies on Google’s customer-facing edge and backbone networks. The large number of intergroup relationships was complex and had quietly grown difficult to manage.
-->

在不太积极的消息中，随着时间的推移，Connection 团队从 10 多个开发人员团队中获得了软件组件的所有权，并且对 Google 面向客户的边缘和骨干网络有着严重的依赖关系。大量的群体间关系是复杂的，并且已经变得难以管理。

<!-- English original
Despite the team following best practices in structuring their monitoring, many of the pages that they faced were outside their direct control. For example, a black-box probe may have failed due to congestion in the network, causing packet loss. The only action the team could take to mitigate congestion in the backbone was to escalate to the team directly responsible for that network.
-->

尽管团队在构建监控方面遵循了最佳实践，但他们面临的许多值班告警都超出了他们的直接控制范围。例如，由于网络拥塞，黑盒探测器可能发生故障，导致数据包丢失。团队可以采取的唯一措施来缓解骨干网的拥堵，就是升级到直接负责该网络的团队。

<!-- English original
On top of their operational burden, the team needed to deliver new features to the frontend systems, which would be used by all Google services. To make matters worse, their infrastructure was being migrated from a 10-year-old legacy framework and cluster management system to a better-supported replacement. The team’s services were subject to an unprecedented rate of change, and the changes themselves caused a significant portion of the on-call load.
-->

除了运营负担之外，该团队还需要将新功能交付给前端系统，所有 Google 服务都将使用这些功能。更糟糕的是，他们的基础设施正在从一个有 10 年历史的传统框架和集群管理系统迁移到支持更好的替换。团队的服务受到前所未有的变化率的影响，这些变化本身造成了很大一部分值班负载。

<!-- English original
The team clearly needed to combat this excessive pager load using a variety of techniques. The technical program manager and the people manager of the team approached senior management with a project proposal, which senior management reviewed and approved. The team turned their full attention to reducing their pager load, and learned some valuable lessons along the way.
-->

该团队显然需要使用各种技术来对抗这种过多的值班告警负荷。技术项目经理和团队人事经理向高级管理层提出了一项项目提案，高级管理层审查并批准了该项目。该团队将全部注意力转向减少值班告警负荷，并在此过程中学到了一些宝贵的经验教训。

<!-- English original
<a id="ref-pager_load_inputs"></a>
-->

<a id="ref-pager_load_inputs"></a>

<!-- English original
<a id="sec-17"></a>
-->

<a id="sec-17"></a>

<!-- English original
#### Pager load inputs
-->

#### 影响告警负荷的因素

<!-- English original
The first step in tackling high pager load is to determine what is causing it.<a id="ref-idm140087956624992"></a><a id="ref-idm140087956625248"></a> Pager load is influenced by three main factors: bugs<sup><a id="ref-ch08fn5-marker"></a>[5](#ref-ch08fn5)</sup> in production, alerting, and human processes. Each of these factors has several inputs, some of which we discuss in more detail in this section.
-->

解决高值班告警负荷的第一步是确定导致它的原因。<a id="ref-idm140087956624992"></a><a id="ref-idm140087956625248"></a> 值班告警负荷受三个主要因素的影响：生产、告警和人工过程中的错误<sup><a id="ref-ch08fn5-marker"></a>[5](#ref-ch08fn5)</sup>。这些因素中的每一个都有几个输入，我们将在本节中更详细地讨论其中的一些。

<!-- English original
For production:
-->

生产：

<!-- English original
- The number <a id="ref-idm140087956616240"></a>of existing bugs in production
- The introduction of new bugs into production
- The speed with which newly introduced bugs are identified
- The speed with which bugs are mitigated and removed from production
-->

- 生产中现有错误的数量<a id="ref-idm140087956616240"></a>
- 将新的错误引入生产
- 识别新引入的错误的速度
- 发生故障后，团队能多快止血并从生产环境中消除缺陷

<!-- English original
For alerting:
-->

用于告警：

<!-- English original
- The alerting thresholds <a id="ref-idm140087956613104"></a>that trigger a paging alert
- The introduction of new paging alerts
- The alignment of a service’s SLO with the SLOs of the services upon which it depends
-->

- 触发值班告警的告警阈值 <a id="ref-idm140087956613104"></a>
- 引入新的值班告警
- 服务 SLO 与其所依赖的服务 SLO 的对齐

<!-- English original
For human processes:
-->

对于人工流程：

<!-- English original
- The rigor of fixes and <a id="ref-idm140087956607424"></a>follow-up on bugs
- The quality of data collected about paging alerts
- The attention paid to pager load trends
- Human-actuated changes to production
-->

- 修复和 <a id="ref-idm140087956607424"></a> 的严格性
- 收集的有关值班告警的数据质量
- 对值班告警负荷趋势的关注
- 人为生产的改变

<!-- English original
<a id="ref-preexisting_bugs"></a>
-->

<a id="ref-preexisting_bugs"></a>

<!-- English original
<a id="sec-18"></a>
-->

<a id="sec-18"></a>

<!-- English original
##### Preexisting bugs
-->

##### 已有缺陷

<!-- English original
No system is perfect.<a id="ref-idm140087956601376"></a> There will always<a id="ref-idm140087956599808"></a> be bugs <a id="ref-idm140087956598128"></a>in production: in your own code, the software and libraries that you build upon, or the interfaces between them. The bugs may not be causing paging alerts right now, but they are definitely present. You can use a few techniques to identify or prevent bugs that haven’t yet caused paging alerts:
-->

没有系统是完美的。<a id="ref-idm140087956601376"></a> 总会有<a id="ref-idm140087956599808"></a> 生产中的错误 <a id="ref-idm140087956598128"></a>：在你自己的代码中，你构建的软件和库，或它们之间的接口。这些错误现在可能不会导致值班告警，但它们肯定存在。你可以使用一些技术来识别或防止尚未引起值班告警的错误：

<!-- English original
- Ensure systems are as complicated as they need to be, and no more (see [Chapter 7](07-simplicity.md#ref-simplicity)).
- Regularly update the software or libraries that your system is built upon to take advantage of bug fixes (however, see the next section about new bugs).
- Perform regular destructive <a id="ref-idm140087956592672"></a>testing <a id="ref-idm140087956591408"></a>or fuzzing (for example, using Netflix’s [Chaos Monkey](https://github.com/Netflix/chaosmonkey)).
- Perform regular load testing in addition <a id="ref-idm140087956586288"></a>to integration and unit testing.
-->

- 确保系统尽可能复杂，仅此而已（参见 [第 7](07-simplicity.md#ref-simplicity) 章）。
- 定期更新你的系统所建立的软件或库以利用错误修复（但是，请参阅下一节关于新错误）。
- 执行常规破坏性 <a id="ref-idm140087956592672"></a> 测试 <a id="ref-idm140087956591408"></a> 或模糊处理（例如，使用 Netflix 的 [Chaos Monkey](https://github.com/Netflix/chaosmonkey)）。
- 此外，还要进行常规负载测试 <a id="ref-idm140087956586288"></a> 进行集成和单元测试。

<!-- English original
<a id="ref-new_bugs"></a>
-->

<a id="ref-new_bugs"></a>

<!-- English original
<a id="sec-19"></a>
-->

<a id="sec-19"></a>

<!-- English original
##### New bugs
-->

##### 新增缺陷

<!-- English original
Ideally, the SRE team and its partner developer teams should detect new bugs before they even make<a id="ref-idm140087956581472"></a> it into production.<a id="ref-idm140087956582512"></a> In reality, automated testing misses many bugs, which are then launched to production.
-->

理想情况下，SRE 团队及其合作伙伴开发团队应该在将 <a id="ref-idm140087956581472"></a> IT 投入生产之前检测到新的错误。<a id="ref-idm140087956582512"></a> 在现实中，自动化测试错过了许多错误，然后投入生产。

<!-- English original
Software testing is a large topic well covered elsewhere (e.g., [Martin Fowler on Testing](https://martinfowler.com/tags/testing.html)). However, software testing techniques are particularly useful in reducing the number of bugs that reach production,<a id="ref-idm140087956578752"></a> and the amount of time they remain in production:
-->

软件测试是一个很好的主题（例如，[Martin Fowler on Testing](https://martinfowler.com/tags/testing.html)）。但是，软件测试技术在减少到达生产的错误数量方面特别有用，<a id="ref-idm140087956578752"></a> 以及它们在生产中的停留时间：

<!-- English original
- Improve testing over time. In particular, for each bug you discover in production, ask “How could we have detected this bug preproduction?” Make sure the necessary engineering follow-up occurs (see [“Rigor of follow-up”](#ref-rigor_of_follow_up)).
- Don’t ignore load testing, which is often treated as lower priority than functional testing. Many bugs manifest only under particular load conditions or with a particular mix of requests.
- Run staging (testing with production-like but synthetic traffic) in a production-like environment.<a id="ref-idm140087956570528"></a> We briefly discuss generating synthetic traffic in [Chapter 5](05-alerting-on-slos.md#ref-alerting_on_slos) of this book.
- Perform canarying ([Chapter 16](16-canarying-releases.md#ref-canarying_releases)) in a production environment.
- Have a low tolerance to new bugs.<a id="ref-idm140087956567072"></a> Follow a “detect, roll back, fix, and roll forward” strategy rather than a “detect, continue to roll forward despite identifying the bug, fix, and roll forward again” strategy. (See [“Mitigation delay”](#ref-mitigation_delay) for more details.)
-->

- 随着时间的推移改进测试。特别是，对于你在生产中发现的每个错误，请询问“我们如何检测到这个错误的预生产？” 确保进行必要的工程跟进（参见 [“跟进的严格性”](#ref-rigor_of_follow_up)）。
- 不要忽视负载测试，这通常被视为低于功能测试的优先级。许多错误仅在特定负载条件或特定组合请求中出现。
- 在类似生产的环境中运行分期（使用类似生产但合成的流量进行测试）。<a id="ref-idm140087956570528"></a> 我们在本书的[第 5 章](05-alerting-on-slos.md#ref-alerting_on_slos) 中简要讨论生成合成流量。
- 在生产环境中执行金丝雀部署（[第 16](16-canarying-releases.md#ref-canarying_releases) 章）。
- 对新引入的缺陷要尽量零容忍。<a id="ref-idm140087956567072"></a>一旦发现缺陷，应该先回滚，修复后再发布新版本。明知存在缺陷却仍继续发布，等修复后再发布一次，只会增加风险。详见[“止血耗时”](#ref-mitigation_delay)。

<!-- English original
This kind of rollback strategy requires predictable and frequent releases so that the cost of rolling back any one release is small. We discuss this and related topics in <em>Site Reliability Engineering</em>, in [“Release Engineering”](http://bit.ly/2xyT9aK).
-->

这种回滚策略需要可预测和频繁的发布，因此回滚任何一个版本的成本都很小。我们在<em>SRE</em>、[“释放工程”](http://bit.ly/2xyT9aK)中讨论了这个和相关主题。

<!-- English original
Some bugs may manifest only as the result of <a id="ref-idm140087956564144"></a>changing client behavior. For example:
-->

一些错误可能仅表现为 <a id="ref-idm140087956564144"></a> 改变客户端行为的结果。例如：

<!-- English original
- Bugs that manifest only under<a id="ref-idm140087956559744"></a> specific levels of load—for example, September back-to-school traffic, Black Friday, Cyber Monday, or that week of the year when Daylight Saving Time means Europe and North America are one hour closer, meaning more of your users are awake and online simultaneously.
- Bugs that manifest only <a id="ref-idm140087956557280"></a>with a particular mix of requests—for example, servers closer to Asia experiencing a more expensive traffic mix due to language encodings for Asian character sets.
- Bugs that manifest only when users <a id="ref-idm140087956555440"></a>exercise the system in unexpected ways—for example, Calendar being used by an airline reservation system! Therefore, it is important to expand your testing regimen to test behaviors that do not occur every day.
-->

- 仅在 <a id="ref-idm140087956559744"></a> 特定负载水平下表现出来的错误——例如，九月返校流量、黑色星期五、网络星期一或当年的那一周，欧洲和北美距离意味着欧洲和北美更接近一小时，这意味着更多的用户同时处于清醒和在线状态。
- 仅通过特定组合请求出现的错误 <a id="ref-idm140087956557280"></a>，例如，由于亚洲字符集的语言编码，靠近亚洲的服务器经历了更昂贵的流量组合。
- 仅当用户 <a id="ref-idm140087956555440"></a>以意想不到的方式运行系统时才会出现的错误——例如，航空公司预订系统使用的日历！因此，扩展测试方案以测试并非每天都发生的行为非常重要。

<!-- English original
When a production system is plagued by several concurrent bugs, it’s much more difficult to identify if a given page is for an <em>existing</em> or <em>new</em> bug. Minimizing the number of bugs in production not only reduces pager load, it also makes identifying and classifying new bugs easier. Therefore, it is critical to remove production bugs from your systems as quickly as possible. Prioritize fixing existing bugs above delivering new features; if this requires cross-team collaboration, see [Chapter 18](18-sre-engagement-model.md#ref-sre_engagement_model).
-->

当一个生产系统受到几个并发错误的困扰时，要确定某个值班告警是针对 <em>存在的</em> 或 <em>新的</em> 错误，会更加困难。最大限度地减少生产中的错误数量不仅可以减少值班告警负荷，还可以更轻松地识别和分类新错误。因此，尽快从你的系统中删除生产错误至关重要。在提供新功能之前优先修复现有错误；如果这需要跨团队合作，请参见 [第 18 章](18-sre-engagement-model.md#ref-sre_engagement_model)。

<!-- English original
Architectural or procedural problems, <a id="ref-idm140087956549952"></a>such as automated <a id="ref-idm140087956548560"></a>health checking, self-healing,<a id="ref-idm140087956547200"></a> and load shedding, may<a id="ref-idm140087956545952"></a> need significant engineering work to resolve. Remember, for simplicity’s sake we’ll consider these problems “bugs,” even if their size, their complexity, or the effort required to resolve them is significant.
-->

架构或程序问题，<a id="ref-idm140087956549952"></a>，如自动 <a id="ref-idm140087956548560"></a> 健康检查、自我修复、<a id="ref-idm140087956547200"></a> 和减载，可能<a id="ref-idm140087956545952"></a> 需要大量的工程工作来解决。请记住，为了简单起见，我们会将这些问题视为“错误”，即使它们的规模、复杂性或解决这些问题所需的努力都很大。

<!-- English original
[Chapter 3](http://bit.ly/2so6uOc) of <em>Site Reliability Engineering</em> describes how error budgets are a useful way to manage the rate at which new bugs are released to production. For example, when a service’s SLO violations exceed a certain fraction of its total quarterly error budget—typically agreed in advance between the developer and SRE teams—new feature development and feature-related rollouts can be halted temporarily to focus on stabilizing the system and reducing the frequency of pages.
-->

[第 3 章](http://bit.ly/2so6uOc)（见《<em>站点可靠性工程</em>》）介绍了如何利用错误预算控制新缺陷进入生产环境的速度。例如，如果未达到 SLO 所消耗的预算超过季度错误预算总额的一定比例，就可以暂停新功能开发和相关发布，集中精力稳定系统，减少值班告警。这个比例通常由开发团队与 SRE 团队事先商定。

<!-- English original
The Connection team from our example adopted a strict policy requiring every outage to have a tracking bug.<a id="ref-idm140087956542784"></a> This enabled the team’s technical program manager to examine the root cause of their new bugs in aggregate. <a id="ref-idm140087956542144"></a>This data revealed that human error was the second most common cause of new bugs in production.
-->

我们示例中的连接团队采用了严格的策略，要求每次中断都有跟踪错误。<a id="ref-idm140087956542784"></a> 这使团队的技术项目经理能够总体上检查其新错误的根本原因。<a id="ref-idm140087956542144"></a>该数据表明，人为错误是生产中新的错误的第二个最常见的原因。

<!-- English original
Because humans are error-prone, it’s better if all changes made to production systems are made by automation informed by (human-developed) intent configuration. Before you make a change to production, automation can perform additional testing that humans cannot. The Connection team was making complex changes to production semimanually. Not surprisingly, the team’s manual changes went wrong sometimes; the team introduced new bugs, which caused pages. Automated systems making the same changes would have determined that the changes were not safe before they entered production and became paging events. The technical program manager took this data to the team and convinced them to prioritize automation projects.
-->

因为人类容易出错，所以如果对生产系统进行的所有更改都是通过（人工开发的）意图配置的自动化通知进行的，那就更好了。在你对生产进行更改之前，自动化可以执行人类无法进行的额外测试。连接团队正在半手动地对生产进行复杂的更改。毫不奇怪，团队的手动更改有时会出错。该团队引入了新的错误，导致值班告警。进行相同更改的自动化系统将确定这些更改在进入生产并成为呼叫事件之前是不安全的。技术项目经理将这些数据交给团队，并说服他们优先考虑自动化项目。

<!-- English original
<a id="ref-identification_delay"></a>
-->

<a id="ref-identification_delay"></a>

<!-- English original
<a id="sec-20"></a>
-->

<a id="sec-20"></a>

<!-- English original
##### Identification delay
-->

##### 识别耗时

<!-- English original
It’s important to promptly identify the cause(s) of alerts because the longer it takes to identify the root cause of a page, the more opportunity it has to recur and page again.<a id="ref-idm140087956540912"></a><a id="ref-idm140087956535152"></a> For example, given a page that manifests only under high load, say at daily peak, if the problematic code or configuration is not identified before the next daily peak, it is likely that the problem will happen again. There are several techniques you might use to reduce identification delays:
-->

及时确定告警的原因非常重要，因为确定值班告警的根本原因需要时间越长，它就有更多的机会再次出现和翻页。<a id="ref-idm140087956540912"></a><a id="ref-idm140087956535152"></a> 例如，给定一个仅在高负荷下表现出来的值班告警，例如在每日峰值时，如果在下一个每日高峰之前未识别有问题的代码或配置，那么问题很可能会再次发生。你可以使用几种技术来减少识别延迟：

<!-- English original
**<dfn>Use good alerts and consoles</dfn>**
-->

**<dfn>使用良好的告警和控制台</dfn>**

<!-- English original
Ensure pages link to relevant monitoring consoles, and that consoles highlight where the system is operating out of specification.<a id="ref-idm140087956525008"></a> In the console, correlate black-box and white-box paging alerts together, and do the same with their associated graphs. Make sure playbooks are up to date with advice on responding to each type of alert. On-call engineers should update the playbook with fresh information when the corresponding page fires.
-->

确保值班告警链接到相关监控控制台，并确保控制台突出显示系统运行超出规格的位置。<a id="ref-idm140087956525008"></a> 在控制台中，将黑盒和白盒值班告警关联在一起，并对其关联的图表执行相同的操作。确保剧本是最新的，并提供有关响应每种类型告警的建议。值班工程师应在相应值班告警触发时更新 Playbook 中的新信息。

<!-- English original
**<dfn>Practice emergency response</dfn>**
-->

**<dfn>练习应急响应</dfn>**

<!-- English original
Run [“Wheel of Misfortune” exercises](http://bit.ly/2JnX5Qp) (described in <em>Site Reliability Engineering</em>) to share general and service-specific debugging techniques with your colleagues.<a id="ref-idm140087956533104"></a>
-->

运行 [“不幸之轮”练习](http://bit.ly/2JnX5Qp)（在 <em>SRE</em> 中描述）与你的同事分享一般和服务特定的调试技术。<a id="ref-idm140087956533104"></a>

<!-- English original
**<dfn>Perform small releases</dfn>**
-->

**<dfn>执行小版本</dfn>**

<!-- English original
If you perform frequent, smaller releases instead of infrequent monolithic changes, correlating bugs<a id="ref-idm140087956521856"></a> with the corresponding change that introduced them is easier.<a id="ref-idm140087956520928"></a> Canarying releases, described in [Chapter 16](16-canarying-releases.md#ref-canarying_releases) gives a strong signal about whether a new bug is due to a new release.
-->

如果你执行频繁、较小的版本而不是不频繁的单一更改，则将错误<a id="ref-idm140087956521856"></a>与引入它们的相应更改相关联。<a id="ref-idm140087956520928"></a> 金丝雀 Deployment Releases，如[第 16](16-canarying-releases.md#ref-canarying_releases) 章所述，给出了一个新的错误是否归因于新版本的强烈信号。

<!-- English original
**<dfn>Log changes</dfn>**
-->

**<dfn>日志更改</dfn>**

<!-- English original
Aggregating change information into a searchable timeline makes it simpler (and hopefully quicker) to correlate new bugs with the corresponding change that introduced them.<a id="ref-idm140087956518640"></a> Tools like [the Slack plug-in for Jenkins](http://bit.ly/2sAgzqJ) can be helpful.
-->

将变更信息聚合到可搜索的时间线中，将新的错误与引入它们的相应更改相关联变得更简单（并且希望更快）。<a id="ref-idm140087956518640"></a> 像 [Jenkins](http://bit.ly/2sAgzqJ) 的 Slack 插件这样的工具可能会有所帮助。

<!-- English original
**<dfn>Ask for help</dfn>**
-->

**<dfn>请求帮忙</dfn>**

<!-- English original
In <em>Site Reliability Engineering</em>, [“Managing Incidents”](http://bit.ly/2J7G0qt), we talked about working together to manage large outages.<a id="ref-idm140087956512592"></a> The on-call engineer is never alone; encourage your team to feel safe when asking for help.
-->

在 <em>SRE</em>、[“管理事件”](http://bit.ly/2J7G0qt) 中，我们讨论了共同管理大型中断的工作。<a id="ref-idm140087956512592"></a> 值班工程师永远不会孤单。鼓励你的团队在寻求帮助时感到安全。

<!-- English original
<a id="ref-mitigation_delay"></a>
-->

<a id="ref-mitigation_delay"></a>

<!-- English original
<a id="sec-21"></a>
-->

<a id="sec-21"></a>

<!-- English original
##### Mitigation delay
-->

##### 止血耗时

<!-- English original
The longer it takes to mitigate a bug once it’s identified, the more opportunity it has to recur and page again. <a id="ref-idm140087956511008"></a><a id="ref-idm140087956509952"></a>Consider these techniques for reducing mitigation delays:
-->

发现缺陷后，止血耗时越长，同一问题就越有可能再次发生，重新触发值班告警。<a id="ref-idm140087956511008"></a><a id="ref-idm140087956509952"></a>以下做法有助于缩短止血时间。

<!-- English original
**Roll back changes**
-->

**回滚更改**

<!-- English original
- If the bug was introduced in a recent code or configuration rollout, promptly remove the bug from production with a rollback,<a id="ref-idm140087956505280"></a> if safe and appropriate (a rollback alone may be necessary but is not sufficient if the bug caused data corruption, for example).<a id="ref-idm140087956503824"></a> Remember that even a “quick fix” needs time to be tested, built, and rolled out. Testing is vital to making sure the quick fix actually fixes the bug, and that it doesn’t introduce additional bugs or other unintended consequences. Generally, it is better to “roll back, fix, and roll forward” rather than “roll forward, fix, and roll forward again.”
- If you aim for 99.99% availability, you have approximately 15 minutes of error budget per quarter.<a id="ref-idm140087956500400"></a> The build step of rolling forward may take much longer than 15 minutes, so rolling back impacts your users much less.

  (99.999% availability affords an error budget of 80 seconds per quarter. At this point, systems may need self-healing properties, which is out of scope for this chapter.)
- If at all possible, avoid changes that can’t be rolled back, such as API-incompatible changes and lockstep releases.<a id="ref-idm140087956495568"></a>
-->

- 如果缺陷由最近一次代码或配置发布引入，在安全且适宜的前提下，应尽快回滚，<a id="ref-idm140087956505280"></a>从生产环境中移除这一缺陷。例如，如果缺陷已经造成数据损坏，回滚可能是必要的，但单靠回滚还不够。<a id="ref-idm140087956503824"></a>即使是“快速修复”，也要花时间测试、构建和发布。测试至关重要，既要确认修复确实有效，也要确保没有引入新缺陷或其他意外后果。通常，先回滚、再修复、然后发布修复版本，要比继续发布有缺陷的版本、等修好后再发布一次更稳妥。
- 如果可用性目标是 99.99%，每季度的错误预算大约只有 15 分钟。<a id="ref-idm140087956500400"></a>要发布修复版本，光是构建这一步就可能远超 15 分钟，因此先回滚对用户的影响要小得多。

  （99.999% 可用性提供每季度 80 秒的错误预算。此时，系统可能需要自我修复属性，这超出了本章的范围。）
- 如果可能，请避免无法回滚的更改，例如 API 不兼容的更改和 Lockstep 版本。<a id="ref-idm140087956495568"></a>

<!-- English original
**Use feature isolation**
-->

**使用特征隔离**

<!-- English original
- Design your system so that if feature X goes wrong, you can disable it via, for example, a feature flag without affecting feature Y.<a id="ref-idm140087956493696"></a> This strategy also improves release velocity, and makes disabling feature X a much simpler decision—you don’t need to check that your product managers are comfortable with also disabling feature Y.
-->

- 设计你的系统，以便如果功能 X 出错，你可以通过例如功能标志禁用它，而不会影响特征 Y。<a id="ref-idm140087956493696"></a> 此策略还提高了发布速度，并使禁用功能 x 成为一个更简单的决定——你无需检查你的产品经理是否对也禁用功能 y 感到满意。

<!-- English original
**Drain requests away**
-->

**将请求转移到其他组件**

<!-- English original
- Drain requests (i.e., redirect customer requests) away from the elements of your system that exhibit the bug.<a id="ref-idm140087956490080"></a> For example, if the bug is the result of a code or config rollout, and you roll out to production gradually, you may have the opportunity to drain the elements of your infrastructure that have received the update. This allows you to mitigate the customer impact in seconds, rather than rolling back, which may take minutes or longer.
-->

- 把请求从出现故障的系统组件上移走，也就是将客户请求重定向到其他组件。<a id="ref-idm140087956490080"></a>例如，如果问题出在代码或配置发布上，而你采用的是渐进式发布，就有机会把流量从已经更新的那部分基础设施上移走。这样只需几秒钟就能止血，减轻对客户的影响，回滚则可能需要几分钟甚至更久。

<!-- English original
<a id="ref-alerting"></a>
-->

<a id="ref-alerting"></a>

<!-- English original
<a id="sec-22"></a>
-->

<a id="sec-22"></a>

<!-- English original
##### Alerting
-->

##### 告警

<!-- English original
Google SRE’s maximum of two distinct incidents per 12-hour shift encourages us to be thoughtful and cautious about how we configure paging <a id="ref-idm140087956485456"></a>alerts<a id="ref-idm140087956484368"></a> and how we introduce new ones. <em>Site Reliability Engineering</em>, [“Monitoring Distributed Systems”](http://bit.ly/2KNCD9F), describes Google’s approach to defining the thresholds for paging alerts. Strictly observing these guidelines is critical to maintaining a healthy on-call rotation.
-->

Google SRE 每 12 小时班次最多有两个不同的事件鼓励我们对如何配置呼叫 <a id="ref-idm140087956485456"></a> 告警 <a id="ref-idm140087956484368"></a> 以及我们如何引入新事件保持周到和谨慎。<em>SRE</em>，[“监控分布式系统”](http://bit.ly/2KNCD9F)，描述了 Google 定义值班告警阈值的方法。严格遵守这些指南对于保持健康的值班轮值至关重要。

<!-- English original
It is worth highlighting some key elements discussed in that chapter:
-->

值得强调的是该章中讨论的一些关键要素：

<!-- English original
- All alerts should be immediately actionable. There should be an action we expect a human to take immediately after they receive the page that the system is unable to take itself. The signal-to-noise ratio should be high to ensure few false positives; a low signal-to-noise ratio raises the risk for on-call engineers to develop alert fatigue.<a id="ref-idm140087956477760"></a>
- If a team fully subscribes to SLO-based alerting, or paging only when error budget is burned (see the section [“Black-Box Versus White-Box”](http://bit.ly/2J4YrjR) in <em>Site Reliability Engineering</em>), it is critical that all teams involved in developing and maintaining the service agree about the importance of meeting the SLO and prioritize their work accordingly.
- If a team fully subscribes to SLO-based and symptom-based alerting, relaxing alert thresholds is rarely an appropriate response to being paged.
- Just like new code, new alerts should be thoroughly and thoughtfully reviewed. Each alert should have a corresponding playbook entry.
-->

- 所有告警都应立即采取行动。应该有一个人在收到系统无法自己执行的值班告警后立即采取的行动。信噪比应该很高，以确保很少有误报；低信噪比增加了值班工程师产生告警疲劳的风险。<a id="ref-idm140087956477760"></a>
- 如果团队完全订阅基于 SLO 的告警，或者仅在错误预算被烧毁时才进行呼叫（请参阅部分[“黑盒与白盒”](http://bit.ly/2J4YrjR)在<em>斯雷</em>)，所有参与开发和维护服务的团队都同意满足 SLO 的重要性并相应地确定他们的工作优先级，这一点至关重要。
- 如果一个团队完全订阅基于 SLO 和基于症状的告警，放松告警阈值很少是对被呼叫的适当反应。
- 就像新代码一样，新的告警应该经过彻底和深思熟虑的审查。每个告警都应该有一个相应的剧本条目。

<!-- English original
Receiving a page creates a negative psychological impact. To minimize that impact, only introduce new paging alerts when you really need them. Anyone on the team can write a new alert, but the whole team reviews proposed alert additions and can suggest alternatives. Thoroughly test new alerts in production to vet false positives before they are upgraded to paging alerts. For example, you might email the alert’s author when the alert fires, rather than paging the on-call engineer.
-->

接收值班告警会产生负面的心理影响。为了最大限度地减少这种影响，仅在你真正需要时引入新的值班告警。团队中的任何人都可以编写新的告警，但整个团队都会审查建议的告警添加，并可以提出替代方案。彻底测试生产中的新告警，以在将其升级为值班告警之前检查它们。例如，当告警触发时，你可能会向告警的作者发送电子邮件，而不是呼叫值班工程师。

<!-- English original
New alerts may find problems in production that you weren’t aware of. After you address these production bugs, alerting will only page on <em>new</em> bugs, effectively functioning like regression tests.
-->

新告警可能会发现你不知道的生产中的问题。在你解决这些生产错误后，告警只会在 <em>new</em> 错误上值班告警，有效地像回归测试一样运行。

<!-- English original
Be sure to run the new alerts in test mode long enough to experience typical periodic production conditions, such as regular software rollouts, maintenance events by your Cloud provider, weekly load peaks, and so on. A week of testing is probably about right. However, this appropriate window depends on the alert and the system.
-->

确保在测试模式下运行足够长的时间以体验典型的周期性生产条件，例如常规软件部署、云提供商的维护事件、每周负载峰值等。一周的测试可能是正确的。但是，这个适当的窗口取决于告警和系统。

<!-- English original
Finally, use the alert’s trigger rate during the testing period to predict the expected consumption of your pager budget as a result of the new alert. Explicitly approve or disallow the new alert as a team. If introducing a new paging alert causes your service to exceed its paging budget, the stability of the system needs additional attention.
-->

最后，在测试期间使用告警的触发率来预测新告警的值班告警预算的预期消耗。明确批准或禁止新告警作为一个团队。如果引入新的值班告警导致你的服务超出其呼叫预算，系统的稳定性需要额外的关注。

<!-- English original
<a id="ref-rigor_of_follow_up"></a>
-->

<a id="ref-rigor_of_follow_up"></a>

<!-- English original
<a id="sec-23"></a>
-->

<a id="sec-23"></a>

<!-- English original
##### Rigor of follow-up
-->

##### 后续跟进是否到位

<!-- English original
Aim to identify the root cause of every page. “Root causes” extend out of the machine and into the team’s processes.<a id="ref-idm140087956469600"></a><a id="ref-idm140087956465328"></a> Was an outage caused by a bug that would have been caught by a unit test? The root cause might not be a bug in the code, but rather a bug in the team’s processes around code review.
-->

旨在确定每个值班告警的根本原因。“根本原因”延伸到机器并进入团队的流程中。<a id="ref-idm140087956469600"></a><a id="ref-idm140087956465328"></a> 中断是否是由单元测试捕获的错误引起的？根本原因可能不是代码中的错误，而是团队围绕代码审查的流程中的错误。

<!-- English original
If you know the root cause, you can fix and prevent it from ever bothering you or your colleagues again. If your team cannot figure out the root cause, add monitoring and/or logging that will help you find the root cause of the page the next time it occurs. If you don’t have enough information to identify the bug, you can always do <em>something</em> to help debug the page further next time. You should rarely conclude that a page is triggered by “cause unknown.” Remember that as an on-call engineer, you are never alone, so ask a colleague to review your findings and see if there’s anything you missed. Typically, it’s easiest to find the root cause of an alert soon after the alert has triggered and fresh evidence is available.
-->

如果你知道根本原因，你可以修复并防止它再次困扰你或你的同事。如果你的团队无法找出根本原因，请添加监控和/或日志记录，以帮助你在下次发生值班告警时找到该值班告警的根本原因。如果你没有足够的信息来识别错误，你可以随时做 <em>Something</em> 以帮助下次进一步调试值班告警。你很少应该断定值班告警是由“原因未知”触发的。请记住，作为值班工程师，你永远不会孤单，因此请让同事回顾你的发现，看看你是否错过了任何东西。通常，在告警触发并获得新的证据后，最容易找到告警的根本原因。

<!-- English original
Explaining away a page as “transient,” or taking no action because the system “fixed itself” or the bug inexplicably “went away,” invites the bug to happen again and cause another page, which causes trouble for the next on-call engineer.
-->

将值班告警解释为“瞬态”或不采取任何措施，因为系统“修复了自己”或错误地“消失”了，会导致错误再次发生并导致另一个值班告警，这会给下一个值班工程师带来麻烦。

<!-- English original
Simply fixing the immediate bug (or making a “point” fix) misses a golden opportunity to prevent similar alerts in the future. <a id="ref-idm140087956461808"></a>Use the paging alert as an chance to surface engineering work that improves the system and obviates an entire class of possible future bugs. Do this by filing a project bug in your team’s production component, and advocate to prioritize its implementation by gathering data about how many individual bugs and pages this project would remove. If your proposal will take 3 working weeks or 120 working hours to implement, and a page costs on average 4 working hours to properly handle, there’s a clear break-even point after 30 pages.
-->

简单地修复即时错误（或提出“点”修复）错过了防止未来出现类似告警的绝佳机会。<a id="ref-idm140087956461808"></a>使用值班告警作为表面工程工作的机会，以改进系统并消除一整类可能的未来错误。通过在团队的生产组件中提交项目错误来做到这一点，并通过收集有关此项目将删除的单个错误和值班告警的数据来提倡优先实现其实施。如果你的提案需要 3 个工作周或 120 个工作小时才能实施，并且值班告警平均花费 4 个工作小时才能正确处理，那么在 30 次值班告警后会有一个明显的盈亏平衡点。

<!-- English original
For example, imagine a situation where there are too many servers on the same failure domain, such as a switch in a datacenter, causing regular multiple simultaneous failures:
-->

例如，想象一下在同一故障域上有太多服务器的情况，例如数据中心中的交换机，导致常规的多个同时故障：

<!-- English original
**<dfn>Point fix</dfn>**
-->

**<dfn>点修复</dfn>**

<!-- English original
Rebalance your current footprint across more failure domains and stop there.
-->

在更多故障域中重新平衡你当前的足迹并停止。

<!-- English original
**<dfn>Systemic fix</dfn>**
-->

**<dfn>系统性修复</dfn>**

<!-- English original
Use automation to ensure that this type of server, and all other similar servers, are always spread across sufficient failure domains, and that they rebalance automatically when necessary.<a id="ref-idm140087956450688"></a>
-->

使用自动化来确保这种类型的服务器和所有其他类似的服务器始终分布在足够多的故障域中，并在必要时自动重新平衡。<a id="ref-idm140087956450688"></a>

<!-- English original
**<dfn>Monitoring (or prevention) fix</dfn>**
-->

**<dfn>监控（或预防）修复</dfn>**

<!-- English original
Alert preemptively when the failure domain diversity is below the expected level, but not yet service-impacting. <a id="ref-idm140087956457584"></a>Ideally, the alert would be a ticket alert, not a page, since it doesn’t require an immediate response. The system is still serving happily, albeit at a lower level of redundancy.
-->

当故障域多样性低于预期水平但尚未影响对服务的影响时，抢先告警。<a id="ref-idm140087956457584"></a>理想情况下，告警将是工单告警，而不是值班告警，因为它不需要立即响应。尽管冗余程度较低，但该系统仍在愉快地服务。

<!-- English original
To make sure you’re thorough in your follow-up to paging alerts, consider the following questions:
-->

为确保你对值班告警的后续工作是彻底的，请考虑以下问题：

<!-- English original
- How can I prevent this specific bug from happening again?
- How can I prevent bugs like this from happening again, both for this system and other systems I’m responsible for?
- What tests could have prevented this bug from being released to production?
- What ticket alerts could have triggered action to prevent the bug from becoming critical before it paged?
- What informational alerts could have surfaced the bug on a console before it became critical?
- Have I maximized the impact of the fixes I’m making?
-->

- 如何防止此特定错误再次发生？
- 对于这个系统和我负责的其他系统，我如何才能防止这样的错误再次发生？
- 哪些测试可以阻止此错误发布到生产中？
- 哪些工单告警可能会触发操作以防止错误在发送值班告警之前变得严重？
- 哪些信息告警可能会在控制台上出现该错误变得严重之前浮出水面？
- 我是否最大限度地发挥了我正在进行的修复的影响？

<!-- English original
Of course, it’s not enough for an on-call engineer to just file bugs related to the pages that occur on their shift. It’s incredibly important that bugs identified by the SRE team are dealt with swiftly, to reduce the possibility of them recurring. Make sure resource planning for both the SRE and developer teams consider the effort required to respond to bugs.
-->

当然，对于值班工程师来说，仅仅提交与轮班时发生的值班告警相关的错误是不够的。快速处理 SRE 团队发现的错误非常重要，以减少它们再次发生的可能性。确保 SRE 和开发人员团队的资源规划考虑了应对错误所需的努力。

<!-- English original
We recommend reserving a fraction of SRE and developer team time for responding to production bugs as they arise. For example, a Google on-caller typically doesn’t work on projects during their on-call shift. Instead, they work on bugs that improve the health of the system. Make sure that your team routinely prioritizes production bugs above other project work. SRE managers and tech leads should make sure that production bugs are promptly dealt with, and escalate to the developer team decision makers when necessary.
-->

我们建议预留一小部分 SRE 和开发人员团队的时间来响应生产漏洞的出现。例如，Google On-Caller 通常不会在值班轮班期间处理项目。相反，他们处理改善系统健康状况的错误。确保你的团队经常将生产错误置于其他项目工作之上。SRE 经理和技术负责人应确保及时处理生产错误，并在必要时升级给开发人员团队决策者。

<!-- English original
When a paging event is serious enough to warrant a postmortem, it’s even more important to follow this methodology to catalog and track follow-up action items. (See [Chapter 10](10-postmortem-culture-learning-from-failure.md#ref-postmortem_culture_learning_from_failure) for more details.)
-->

当呼叫事件严重到足以保证事后复盘时，更重要的是遵循这种方法对后续行动项进行编目和跟踪。（参见[第 10](10-postmortem-culture-learning-from-failure.md#ref-postmortem_culture_learning_from_failure)章了解更多详情。）

<!-- English original
<a id="ref-data_quality"></a>
-->

<a id="ref-data_quality"></a>

<!-- English original
<a id="sec-24"></a>
-->

<a id="sec-24"></a>

<!-- English original
##### Data quality
-->

##### 数据质量

<!-- English original
Once you identify bugs in your<a id="ref-idm140087956433920"></a> system that <a id="ref-idm140087956432688"></a>caused pages,<a id="ref-idm140087956442176"></a> a number of questions naturally arise:
-->

一旦你在<a id="ref-idm140087956433920"></a>系统中发现了<a id="ref-idm140087956432688"></a>引起值班告警的错误，<a id="ref-idm140087956442176"></a>自然会出现一些问题：

<!-- English original
- How do you know which bug to fix first?
- How do you know which component in your system caused most of your pages?
- How do you determine what repetitive, manual action on-call engineers are taking to resolve the pages?
- How do you tell how many alerts with unidentified root causes remain?
- How do you tell which bugs are <em>truly</em>, not just anecdotally, the worst?
-->

- 你怎么知道首先修复哪个错误？
- 你如何知道系统中的哪个组件引起了大多数值班告警？
- 你如何确定值班工程师正在采取哪些重复的手动操作来解决值班告警？
- 你如何判断仍有多少具有不明根本原因的告警？
- 你如何判断哪些错误是 <em>真正</em>，而不仅仅是轶事，最糟糕的？

<!-- English original
The answer is simple: collect data!
-->

答案很简单：收集数据！

<!-- English original
When building up your data collection processes, you might track and monitor the patterns in on-call load, but this effort doesn’t scale.<a id="ref-idm140087956427328"></a> It’s far more sustainable to file a placeholder bug for each paging alert in your bug tracking system (e.g., Jira, [IssueTracker](http://bit.ly/2syxEBq)), and for the on-call engineer to create a link between the paging alerts from your monitoring system and the relevant bug in the bug tracking system, as and when they realize that each alert is symptomatic of a preexisting issue. You will end up with a list of as-yet-not-understood bugs in one column, and a list of all of the pages that each bug is believed to have caused in the next.
-->

在构建数据收集流程时，你可能会跟踪和监控值班负载中的模式，但这种努力不会扩大规模。<a id="ref-idm140087956427328"></a> 为你的错误跟踪系统中的每个值班告警（例如，JIRA，[IssueTracker](http://bit.ly/2syxEBq)）提交占位符错误更可持续，并让值班工程师在你的监控系统的值班告警和系统之间创建链接。错误跟踪系统中的相关错误，当他们意识到每个告警都是预先存在的问题的症状时。你最终将在一列中列出一个尚未理解的错误列表，以及每个错误被认为在下一列中引起的所有值班告警的列表。

<!-- English original
Once you have structured data about the causes of the pages, you can begin to analyze that data and produce reports. Those reports can answer questions such as:
-->

一旦你掌握了有关值班告警原因的数据结构，你就可以开始分析这些数据并生成报告。这些报告可以回答以下问题：

<!-- English original
- Which bugs cause the most pages? Ideally we’d roll back and fix bugs immediately, but sometimes, finding the root cause and deploying the fix takes a long time, and sometimes silencing key alerts isn’t a reasonable option. For example, the aforementioned Connection SRE Team might experience ongoing network congestion that isn’t immediately resolvable but still needs to be tracked. Collecting data on which production issues are causing the most pages and stress to the team supports data-driven conversations about prioritizing your engineering effort systematically.
- Which component of the system is the cause of most pages (payments gateway, authentication microservice, etc.)?
- When correlated with your other monitoring data, do particular pages correspond to other signals (peaks in request rate, number of concurrent customer sessions, number of signups, number of withdrawals, etc.)?
-->

- 哪些错误导致值班告警最多？理想情况下，我们会立即回滚并修复错误，但有时，找到根本原因并部署修复需要很长时间，有时保持关键告警并不是一个合理的选择。例如，上述 Connection SRE 团队可能会遇到无法立即解决但仍需要跟踪的持续网络拥塞。收集有关哪些生产问题导致团队向团队发送最多值班告警和压力的数据支持数据驱动的对话，系统地确定工程工作的优先级。
- 系统的哪个组件是大多数值班告警（支付网关、身份验证微服务等）的原因？
- 当与你的其他监控数据相关时，特定的值班告警是否与其他信号（请求率的峰值、并发客户会话次数、注册次数、提款次数等）相对应？

<!-- English original
Tying structured data to bugs and the root causes of your pages has other benefits:
-->

将结构化数据绑定到错误和值班告警的根本原因还有其他好处：

<!-- English original
- You can automatically populate a list of existing bugs (that is, known issues), which may be useful for your support team.
- You can automatically prioritize fixing bugs based on the number of pages each bug causes.
-->

- 你可以自动填充现有错误列表（即已知问题），这可能对你的支持团队有用。
- 你可以根据每个错误导致的值班告警数量自动优先修复错误。

<!-- English original
The quality of the data you collect will determine the quality of the decisions either humans or automata can make. To ensure high-quality data, consider the following techniques:
-->

你收集的数据的质量将决定人类或自动机可以做出的决策的质量。为确保高质量数据，请考虑以下技术：

<!-- English original
- Define and document your team’s policy and expectations on data collection for pages.
- Set up nonpaging alerts from the monitoring system to highlight where pages were not handled according to those expectations. Managers and tech leads should make sure that the expectations are met.
- Teammates should follow up with each other when handoffs don’t adhere to expectations. Positive comments such as, “Maybe this could be related to bug 123,” “I’ve filed a bug with your findings so we can follow up in more detail,” or “This looks a lot like what happened on my shift last Wednesday: &lt;link to page, bug>” powerfully reinforce the expected behaviors and ensure that you maximize opportunities for improvement. No one wants to be paged for the same issue that paged their teammate in the previous shift.
-->

- 定义并记录你的团队对值班告警数据收集的政策和期望。
- 从监控系统设置非寻呼告警，以突出显示未按照这些预期处理值班告警的位置。经理和技术负责人应确保满足期望。
- 当交接不符合期望时，队友应该互相跟进。正面评论，例如“这可能与错误 123”、“我已经提交了一个错误和你的发现，以便我们可以更详细地跟进”，或者“这看起来很像我上周三轮班时发生的事情：&lt;链接到值班告警，错误>”强化了预期行为并确保你最大限度地提高改进机会。没有人愿意为与上一班中的队友发送值班告警相同的问题进行呼叫。

<!-- English original
<a id="ref-vigilance"></a>
-->

<a id="ref-vigilance"></a>

<!-- English original
<a id="sec-25"></a>
-->

<a id="sec-25"></a>

<!-- English original
##### Vigilance
-->

##### 警觉性

<!-- English original
All too often, teams fall into operational overload by a thousand cuts.<a id="ref-idm140087956409744"></a> To avoid [boiling the frog](http://bit.ly/2kFMYIL), it is important to pay attention to the health of on-call engineers over time, and ensure that production health is consistently and continuously prioritized by both SRE and developer teams.<a id="ref-idm140087956413568"></a>
-->

很多时候，团队会以一千次裁员的身份陷入运营超负荷。<a id="ref-idm140087956409744"></a> 为了避免 [沸腾青蛙](http://bit.ly/2kFMYIL)，重要的是要关注值班工程师的健康状况，并确保 SRE 和开发人员团队始终保持生产健康的优先级。<a id="ref-idm140087956413568"></a>

<!-- English original
The following techniques can help a team keep a watchful eye on pager load:
-->

以下技术可以帮助团队密切关注值班告警负荷：

<!-- English original
- At production meetings (see the section [“Communications: Production Meetings”](http://bit.ly/2LNbtjs) in <em>Site Reliability Engineering</em>, Chapter 31), regularly talk about trends in pager load based on the structured data collected. We’ve found a 21-day trailing average to be useful.
- Set up ticket alerts, possibly targeted at tech leads or managers, for when pager load crosses a “warning” threshold that your team agrees on beforehand.
- Hold regular meetings between the SRE team and developer team to discuss the current state of production and the outstanding production bugs that are paging SRE.<a id="ref-idm140087956399184"></a><a id="ref-idm140087956399584"></a>
-->

- 在生产会议上（参见 [“通信：生产会议”](http://bit.ly/2LNbtjs) 中的 <em>SRE</em>，第 31 章），根据收集到的结构化数据，定期讨论值班告警负荷的趋势。我们发现 21 天的追踪平均值很有用。
- 设置工单告警，可能针对技术负责人或经理，以便在值班告警负荷超过你的团队事先同意的“警告”阈值时。
- SRE 团队和开发人员团队定期召开会议，讨论当前的生产状态和正在呼叫 SRE 的出色生产错误。<a id="ref-idm140087956399184"></a><a id="ref-idm140087956399584"></a>

<!-- English original
<a id="ref-on_call_flexibility"></a>
-->

<a id="ref-on_call_flexibility"></a>

<!-- English original
<a id="sec-26"></a>
-->

<a id="sec-26"></a>

<!-- English original
### On-Call Flexibility
-->

### 灵活安排值班

<!-- English original
> <a id="ref-shift_length"></a>
>
> **Shift Length**
>
> An on-call rotation that has to handle one or more pages per day must be structured in a <a id="ref-idm140087956393280"></a>sustainable way: we recommend<a id="ref-ix_schedonc"></a> limiting shift lengths to 12 hours. <a id="ref-ix_oncflex"></a>Shorter shifts are better for the mental health of your engineers. Team members run the risk of exhaustion when shifts run long, and when people are tired, they make mistakes. Most humans simply can’t produce high-quality work if they’re on-call continuously. Many countries have laws about maximum working hours, breaks, and working conditions.
>
> While spreading on-call shifts across a team’s daylight hours is ideal, a 12-hour shift system doesn’t necessitate a globally distributed team. Being on-call overnight for 12 hours is preferable to being on-call for 24 hours or more. You can make 12-hour shifts work even in a single location. For example, instead of asking a single engineer to be on-call for 24 hours a day across an entire week-long shift, it would be better for two engineers to split a week of on-call, with one person on-call during the day and one on-call overnight.
>
> In our experience, 24 hours of on-call duty without reprieve isn’t a sustainable setup. While not ideal, occasional overnight 12-hour shifts at least ensure breaks for your engineers. Another option is to shorten shifts to last less than a week—something like 3 days on, 4 days off.
-->

> <a id="ref-shift_length"></a>
>
> **移位长度**
>
> 必须以 <a id="ref-idm140087956393280"></a> 可持续的方式处理每天处理一个或多个值班告警的值班轮值：我们建议将 <a id="ref-ix_schedonc"></a> 将班次长度限制在 12 小时。<a id="ref-ix_oncflex"></a> 更短的班次更有利于工程师的心理健康。当轮班时间很长时，团队成员冒着筋疲力尽的风险，当人们感到疲倦时，他们会犯错误。如果他们不断值班，大多数人根本无法制作出高质量的作品。许多国家有关于最长工作时间、休息时间和工作条件的法律。
>
> 虽然在团队的白天时间传播值班班次是理想的，但 12 小时轮班系统并不需要全球分布的团队。值班过夜 12 小时比值班 24 小时或更长时间更可取。即使在一个地方，你也可以让 12 小时轮班工作。例如，与要求一名工程师在整个为期一周的轮班中每天 24 小时值班，不如让两名工程师分开一周的值班，一天中一个人值班，一名通话一夜之间。
>
> 根据我们的经验，24 小时无缓刑的值班值班不是可持续的设置。虽然不理想，但偶尔的夜间 12 小时轮班至少可确保你的工程师休息。另一种选择是将班次缩短到持续不到一周的时间——比如 3 天，休息 4 天。

<!-- English original
<a id="ref-scenario_a_change_in_personal_circumstanc"></a>
-->

<a id="ref-scenario_a_change_in_personal_circumstanc"></a>

<!-- English original
<a id="sec-27"></a>
-->

<a id="sec-27"></a>

<!-- English original
#### Scenario: A change in personal circumstances
-->

#### 情景：个人情况发生变化

<!-- English original
Imagine you are a member of an on-call team for a large service that has a 24/7 follow-the-sun model split across two sites.<a id="ref-ix_oncflexscen"></a><a id="ref-ix_schedoncscen"></a> The arrangement works well for you. While you’re not thrilled about the possibility of a 6 a.m. page, you are happy with the work you and the team are doing to keep the operational load manageable while improving the reliability of the service.
-->

想象一下，你是大型服务的值班团队的成员，该服务具有 24/7 的跟随太阳模型，在两个站点之间拆分。<a id="ref-ix_oncflexscen"></a><a id="ref-ix_schedoncscen"></a> 这种安排对你很有效。虽然你对早上 6 点值班告警的可能性并不感到兴奋，但你对你和团队所做的工作感到满意，以保持运营负载的可管理性，同时提高服务的可靠性。

<!-- English original
All is well…until one day you realize that the on-call schedule and the demands of your personal life are starting to clash. There are many potential reasons why—for example, becoming a parent, needing to travel on short notice and take a leave from work, or illness.
-->

一切都很好……直到有一天你意识到值班时间表和你个人生活的需求开始发生冲突。有很多潜在的原因——例如，成为父母，需要在短时间内旅行并请假或生病。

<!-- English original
You need your on-call duties to coexist with your new personal schedule.
-->

你需要你的值班职责与你的新个人日程并存。

<!-- English original
Many teams and organizations face this challenge as they mature. People’s needs change over time, and maintaining a healthy balance of diverse teammate backgrounds leads to an on-call rotation characterized by diverse needs. The key to keeping a healthy, fair, and equitable balance of on-call work and personal life is flexibility.
-->

许多团队和组织在成熟时面临这一挑战。人们的需求会随着时间的推移而变化，保持不同队友背景的健康平衡会导致以不同需求为特征的值班轮值。保持值班工作和个人生活的健康、公平和公平平衡的关键是灵活性。

<!-- English original
There are a number of ways that you can apply flexibility to on-call rotations to meet the needs of team members while still ensuring coverage for your services or products. It is impossible to write down a comprehensive, one-size-fits-all set of guidelines. We encourage embracing flexibility as a <em>principle</em> rather than simply adopting the examples listed here.
-->

你可以通过多种方式将灵活性应用于值班轮值，以满足团队成员的需求，同时仍确保你的服务或产品的覆盖范围。写下一套全面的、一刀切的指南是不可能的。我们鼓励将灵活性作为<em>原则</em>，而不是简单地采用此处列出的示例。

<!-- English original
<a id="ref-automate_on_call_scheduling"></a>
-->

<a id="ref-automate_on_call_scheduling"></a>

<!-- English original
<a id="sec-28"></a>
-->

<a id="sec-28"></a>

<!-- English original
##### Automate on-call scheduling
-->

##### 自动排班

<!-- English original
As teams grow, accounting for scheduling constraints—vacation plans, distribution of on-call weekdays versus weekends, individual preferences, religious requirements, and so on—becomes increasingly difficult.<a id="ref-idm140087956373328"></a> You can’t manage this task manually; it’s hard to find any solution at all, much less a fair one.
-->

随着团队的发展，考虑日程安排限制——假期计划、接听工作日与周末的分布、个人偏好、宗教要求等变得越来越困难。<a id="ref-idm140087956373328"></a> 你无法手动管理此任务；很难找到任何解决方案，更不用说公平了。

<!-- English original
“Fairness” doesn’t mean a completely uniform distribution of each type of shift across team members. Different people have different needs and different preferences. Therefore, it’s important for the team to share those preferences and try to meet them in an intelligent way. Team composition and preferences dictate whether your team prefers a uniform distribution, or a more customized way of meeting scheduling preferences.
-->

“公平”并不意味着每种类型的跨团队成员的转变的完全统一的分布。不同的人有不同的需求和不同的喜好。因此，团队分享这些偏好并尝试以聪明的方式满足他们非常重要。团队组成和偏好决定你的团队是否更喜欢统一的分布，或者更定制的方式来满足日程安排偏好。

<!-- English original
Using an automated tool to schedule on-call shifts makes this task much easier. This tool should have a few basic characteristics:
-->

使用自动化工具来安排值班班次使这项任务变得更加容易。这个工具应该有几个基本特征：

<!-- English original
- It should rearrange on-call shifts to accommodate the changing needs of team members.
- It should automatically rebalance on-call load in response to any changes.
- It should do its best to ensure fairness by factoring in personal preferences such as “no primary during weekends in April,” as well as historical information such as recent on-call load per engineer.
- So that on-call engineers can plan around their on-call shifts, it must never change an already generated schedule.
-->

- 它应该重新排列值班班次，以适应团队成员不断变化的需求。
- 它应该自动重新平衡值班负载以响应任何更改。
- 它应该尽最大努力通过考虑个人偏好，例如“四月周末没有主要内容”以及历史信息，例如最近的每位工程师的值班负载等历史信息，以确保公平。
- 为了让值班工程师可以围绕他们的值班班次进行计划，它绝不能改变已经生成的时间表。

<!-- English original
Schedule generation can be either fully automated or scheduled by a human. Likewise, some teams prefer to have members explicitly sign off on the schedule, while others are comfortable with a fully automated process. You might opt to develop your own tool in-house if your needs are complex, but there are a number of commercial and open source software packages that can aid in automating on-call scheduling.
-->

时间表生成可以是完全自动化的，也可以由人类进行调度。同样，一些团队更喜欢让成员在时间表上明确签字，而另一些团队则对完全自动化的流程感到满意。如果你的需求很复杂，你可能会选择在内部开发自己的工具，但是有许多商业和开源软件包可以帮助自动呼叫调度。

<!-- English original
<a id="ref-plan_for_short_term_swaps"></a>
-->

<a id="ref-plan_for_short_term_swaps"></a>

<!-- English original
<a id="sec-29"></a>
-->

<a id="sec-29"></a>

<!-- English original
##### Plan for short-term swaps
-->

##### 为临时换班做好准备

<!-- English original
Requests for short-term changes in the on-call schedule happen frequently.<a id="ref-idm140087956364224"></a> No one can promise on Monday that they won’t have the flu on Thursday.<a id="ref-idm140087956362928"></a> Or you might need to run an unforeseen urgent errand in the middle of your on-call shift.
-->

值班时间表中的短期更改请求经常发生。<a id="ref-idm140087956364224"></a> 周一没有人可以保证他们不会在周四感染流感。<a id="ref-idm140087956362928"></a> 或者，你可能需要在接听班次中进行不可预见的紧急差事。

<!-- English original
You may also want to facilitate on-call swaps for nonurgent reasons—for example, to allow on-callers to attend sports training sessions. In this situation, team members can swap a subset of the on-call day (for example, half of Sunday). Nonurgent swaps are typically best-effort.
-->

你可能还希望出于非紧急原因促进值班的交换，例如，允许值班的人参加体育训练课程。在这种情况下，团队成员可以交换值班日的一个子集（例如，星期天的一半）。非紧急掉期通常是最努力的。

<!-- English original
Teams with a strict pager response SLO need to take commute coverage into account. If your pager response SLO is 5 minutes, and your commute is 30 minutes, you need to make sure that someone else can respond to emergencies while you get to work.
-->

具有严格值班告警响应 SLO 的团队需要考虑通勤覆盖范围。如果你的值班告警响应 SLO 为 5 分钟，而你的通勤时间为 30 分钟，你需要确保其他人可以在上班时应对紧急情况。

<!-- English original
To achieve these goals in flexibility, we recommend giving team members the ability to update the on-call rotation. Also, have a documented policy in place describing how swaps should work. Decentralization options range from a fully centralized policy, where only the manager can change the schedule, to a fully decentralized one, where any team member can change the policy independently. In our experience, instituting peer review of changes provides a good tradeoff between safety and flexibility.
-->

为了实现这些目标的灵活性，我们建议让团队成员能够更新值班轮值。此外，制定一份记录在案的政策，描述交换应该如何运作。去中心化选项的范围从完全集中的政策，只有经理可以更改时间表，到完全分散的政策，任何团队成员都可以独立更改政策。根据我们的经验，对变更进行同行评审可以在安全性和灵活性之间进行良好的权衡。

<!-- English original
<a id="ref-plan_for_long_term_breaks"></a>
-->

<a id="ref-plan_for_long_term_breaks"></a>

<!-- English original
<a id="sec-30"></a>
-->

<a id="sec-30"></a>

<!-- English original
##### Plan for long-term breaks
-->

##### 为长期休假做好准备

<!-- English original
Sometimes team members need to stop serving in the on-call rotation because of changes in personal circumstances or burnout.<a id="ref-idm140087956355568"></a><a id="ref-idm140087956357888"></a> It’s important that teams are structured to allow on-callers to temporarily leave the rotation.
-->

有时，由于个人情况的变化或倦怠，团队成员需要停止在值班轮值中服务。<a id="ref-idm140087956355568"></a><a id="ref-idm140087956357888"></a> 重要的是，团队的结构允许接线员暂时离开轮值。

<!-- English original
Ideally, team size should allow for a (temporary) staff reduction without causing the rest of the team to suffer too much operational load. In our experience, you need a bare minimum of five people per site to sustain on-call in a multisite, 24/7 configuration, and eight people in a single-site, 24/7 configuration. Therefore, it is safe to assume each site will need one extra engineer as protection against staff reduction, bringing the minimum staffing to six engineers per site (multisite) or nine per site (single-site).
-->

理想情况下，团队规模应允许（临时）人员减少，而不会导致团队的其他成员承受过多的操作负荷。根据我们的经验，你需要每个站点至少有 5 人来维持多站点、24/7 配置的值班，在单站点 24/7 配置中保持 8 人。因此，可以安全地假设每个站点需要一名额外的工程师来防止人员减少，从而为每个站点的六名工程师（多站点）或每个站点的 9 名（单站点）提供至少 9 名人员。

<!-- English original
<a id="ref-plan_for_part_time_work_schedules"></a>
-->

<a id="ref-plan_for_part_time_work_schedules"></a>

<!-- English original
<a id="sec-31"></a>
-->

<a id="sec-31"></a>

<!-- English original
##### Plan for part-time work schedules
-->

##### 兼顾兼职工作安排

<!-- English original
Being on-call with part-time working schedules may seem incompatible, but we’ve found that on-call and part-time work arrangements <em>are</em> compatible if you take certain precautions.<a id="ref-idm140087956348976"></a><a id="ref-idm140087956349808"></a> The following discussion assumes that if a member of your on-call rotation works part-time, they’ll be unavailable for on-call shifts outside of their part-time working week.
-->

值班兼职工作时间表似乎不兼容，但我们发现值班和兼职工作安排 <em>是</em> 兼容的，如果你采取了某些预防措施。<a id="ref-idm140087956348976"></a><a id="ref-idm140087956349808"></a> 以下讨论假设如果你的值班轮值成员兼职工作，他们将无法在兼职工作周之外进行值班班次。

<!-- English original
There are two main models of part-time working:
-->

兼职工作有两种主要模式：

<!-- English original
- Working a reduced amount of full days per week—for example, four 8-hour days a week, instead of five
- Working a reduced amount of time each day—for example, 6 hours a day, instead of 8 hours a day
-->

- 每周减少一整天的工作量——例如，每周 4 个 8 小时的工作，而不是 5 天
- 每天减少工作时间——例如，每天 6 小时，而不是每天 8 小时

<!-- English original
Both models are compatible with on-call work, but require different adjustments to on-call scheduling.
-->

两种型号都与值班工作兼容，但需要对值班调度进行不同的调整。

<!-- English original
The first model easily coexists with on-call work, especially if the nonworking day(s) are constant over time. In response, you can adopt an on-call shift length of fewer than seven days a week (for example, Monday through Thursday, or Friday through Sunday) and configure the automated scheduler not to schedule the part-time engineer(s) to be on-call on the days they don’t work.
-->

第一个模型很容易与值班工作共存，特别是在非工作日随时间恒定的情况下。作为回应，你可以每周采用少于 7 天的值班班次（例如，周一至周四或周五至周日），并配置自动调度程序不将兼职工程师安排为在他们不工作的日子进行值班。

<!-- English original
The second model is possible in a couple ways:
-->

第二种模型有几种可能：

<!-- English original
- Split on-call hours with another engineer, so that no one is on-call when they are not supposed to be. For example, if an on-call engineer needs to work from 9 a.m. to 4 p.m., you can assign the first half of the shift (9 a.m. to 3 p.m.) to them. Rotate the second half (3 p.m. to 9 p.m.) within the team the same way you rotate other on-call shifts.
- The part-time engineer can work full hours on their on-call days, which may be feasible if the on-call shift is not too frequent.
-->

- 与另一位工程师分开值班时间，以便在不应该的情况下没有人值班。例如，如果值班工程师需要从上午 9 点到下午 4 点工作，你可以将班次的前半部分（上午 9 点到下午 3 点）分配给他们。在团队中旋转下半部分（下午 3 点至晚上 9 点），就像你旋转其他值班班次一样。
- 兼职工程师可以在他们的值班天工作全小时，如果值班班次不太频繁，这可能是可行的。

<!-- English original
As mentioned in [Chapter 11](http://bit.ly/2JgUBU7) of <em>Site Reliability Engineering</em>, Google SRE compensates support outside of regular hours with a reduced hourly rate of pay or time off, according to local labor law and regulations. Take a part-time engineer’s reduced schedule into account when determining on-call compensation.
-->

如 [第 11 章](http://bit.ly/2JgUBU7)，见《<em>站点可靠性工程》</em> 中所述，Google SRE 以减少的小时费率补偿正常工作时间以外的支持根据当地劳动法律法规，支付或休假。在确定值班薪酬时，请考虑兼职工程师减少的时间表。

<!-- English original
In order to maintain a proper balance between project time and on-call time, engineers working reduced hours should receive a proportionately smaller amount of on-call work. Larger teams absorb this additional on-call load more easily than smaller teams.<a id="ref-idm140087956332240"></a><a id="ref-idm140087956333680"></a><a id="ref-idm140087956339136"></a><a id="ref-idm140087956331696"></a>
-->

为了在项目时间和呼叫时间之间保持适当的平衡，减少工作时间的工程师应获得比例较少的值班工作量。较大的团队比小型团队更容易吸收这种额外的值班负载。<a id="ref-idm140087956332240"></a><a id="ref-idm140087956333680"></a><a id="ref-idm140087956339136"></a><a id="ref-idm140087956331696"></a>

<!-- English original
<a id="ref-on_call_team_dynamics"></a>
-->

<a id="ref-on_call_team_dynamics"></a>

<!-- English original
<a id="sec-32"></a>
-->

<a id="sec-32"></a>

<!-- English original
### On-Call Team Dynamics
-->

### 值班团队的协作方式

<!-- English original
Our first book touched upon how stress factors like high pager load and time pressure can force on-call engineers <a id="ref-ix_oncteamdyn"></a>to adopt decision strategies based on intuition and heuristics rather than reason and data (see the section “Feeling Safe” in [Chapter 11](http://bit.ly/2JgUBU7) of that book). Working from this discussion of team psychology, how do you go about building a team with positive dynamics? Consider an on-call team with the following set of hypothetical problems.
-->

我们的第一本书谈到了高值班告警负荷和时间压力等压力因素如何迫使值班工程师 <a id="ref-ix_oncteamdyn"></a> 采用基于直觉和启发式的决策策略而不是理性和数据（参见 [章节中的“感觉安全”一节那本书的 11](http://bit.ly/2JgUBU7)）。通过对团队心理学的讨论，你如何建立一个具有积极动态的团队？考虑一个有以下假设问题的值班团队。

<!-- English original
<a id="ref-scenario_a_culture_of_quotation_marksurvi"></a>
-->

<a id="ref-scenario_a_culture_of_quotation_marksurvi"></a>

<!-- English original
<a id="sec-33"></a>
-->

<a id="sec-33"></a>

<!-- English original
#### Scenario: A culture of “survive the week”
-->

#### 情景：“熬过这一周”的文化

<!-- English original
A company begins with a couple of founders and a handful of employees, all feature developers.<a id="ref-ix_oncteamdynsur"></a><a id="ref-ix_surv"></a><a id="ref-ix_SREteamonc"></a> Everyone knows everyone else, and everyone takes pagers.
-->

一家公司从几个创始人和少数员工开始，所有功能开发人员。<a id="ref-ix_oncteamdynsur"></a><a id="ref-ix_surv"></a><a id="ref-ix_SREteamonc"></a> 每个人都认识其他人，每个人都接受寻呼机。

<!-- English original
The company grows bigger. On-call duty is limited to a smaller set of more experienced feature developers who know the system better.
-->

公司规模越来越大。值班 Duty 仅限于更有经验的更有经验的功能开发人员，他们更了解系统。

<!-- English original
The company grows even bigger. They add an ops role to tackle reliability. This team is responsible for production health, and the job role is focused on operations, not coding. The on-call becomes a joint rotation between feature developers and ops. Feature developers have the final say in maintaining the service, and ops input is limited to operational tasks. By this time, there are 30 engineers in the on-call rotation: 25 feature developers and 5 ops, all located at the same site.
-->

公司规模更大。他们增加了一个操作角色来解决可靠性。这个团队负责生产健康，工作角色侧重于运营，而不是编码。值班成为功能开发人员和 Ops 之间的联合旋转。功能开发人员在维护服务方面拥有最终决定权，而 OPS 输入仅限于运营任务。到这个时候，值班轮值中有 30 名工程师：25 名功能开发人员和 5 名操作员，都位于同一地点。

<!-- English original
The team is plagued by high pager volume. Despite following the recommendations described earlier in this chapter to minimize pager load, the team is suffering from low morale. Because the feature developers prioritize developing new features, on-call follow-up takes a long time to implement.
-->

该团队受到高值班告警数量的困扰。尽管遵循本章前面描述的建议以最大限度地减少值班告警负荷，但该团队的士气低落。由于功能开发人员优先开发新功能，值班后续工作需要很长时间才能实现。

<!-- English original
To make matters worse, the feature developers are concerned about their own subsystem’s health. One feature developer insists on paging by error rate rather than error ratio for their mission-critical module, despite complaints from others on the team. These alerts are noisy, and return many false positives or unactionable pages.
-->

更糟糕的是，功能开发人员担心自己的子系统的健康状况。尽管团队中其他人抱怨，但一位功能开发人员坚持按错误率而不是其关键任务模块的错误率进行呼叫。这些告警是嘈杂的，并返回许多误报或无法操作的值班告警。

<!-- English original
Other members of the on-call rotation aren’t especially bothered by the high pager volume. Sure, there are a lot of pages, but most of them don’t take much time to resolve. As one on-call engineer puts it: “I take a quick look at the page subject and know they are duplicates. So I just ignore them.”
-->

值班轮值的其他成员并不特别为高值班告警音量而烦恼。当然，有很多值班告警，但它们中的大多数都不需要太多时间来解决。正如一位值班工程师所说：“我快速浏览一下值班告警主题，知道它们是重复的。所以我只是忽略它们。”

<!-- English original
Sound familiar?
-->

听起来很熟悉？

<!-- English original
Some Google teams experienced similar problems during their earlier days of maturity. If not handled carefully, these problems have the potential to tear the feature developer and ops teams apart and hinder on-call operation. There’s no silver bullet to solve these problems, but we found a couple of approaches particularly helpful. While your methodology may differ, your overall goal should be the same: build positive team dynamics, and carefully avoid tailspin.
-->

一些 Google 团队在其成熟的早期经历了类似的问题。如果不小心处理，这些问题有可能将功能开发人员和运维团队分开并阻碍值班操作。解决这些问题没有灵丹妙药，但我们发现有几种方法特别有用。虽然你的方法可能有所不同，但你的总体目标应该是相同的：建立积极的团队动力，并小心避免混乱。

<!-- English original
<a id="ref-proposal_one_empower_your_ops_engineers"></a>
-->

<a id="ref-proposal_one_empower_your_ops_engineers"></a>

<!-- English original
<a id="sec-34"></a>
-->

<a id="sec-34"></a>

<!-- English original
##### Proposal one: Empower your ops engineers
-->

##### 建议一：给运维工程师充分授权

<!-- English original
You can remodel the operations organization according to the guidelines outlined in this book and <em>Site Reliability Engineering</em>, perhaps even including a change of name (SRE, or similar) to indicate the change of role. <a id="ref-idm140087956309936"></a><a id="ref-idm140087956314432"></a>Simply retitling your ops organization is not a panacea, but it can be helpful in communicating an <em>actual</em> change in responsibilities away from the old ops-centric model. Make it clear to the team and the entire company that SREs own the site operation. This includes defining a shared roadmap for reliability, driving the full resolution of issues, maintaining monitoring rules, and so on. Feature developers are necessary collaborators but don’t own these endeavors.
-->

你可以根据本书和 <em>SRE</em> 中概述的指南对运营组织进行改造，甚至可能包括更改名称（SRE 或类似物）以指示角色的变化。<a id="ref-idm140087956309936"></a><a id="ref-idm140087956314432"></a>简单地重新命名你的 OPS 组织不是灵丹妙药，但它有助于传达 <em>实际</em> 职责的变化，摆脱以旧的 OPS 为中心的模式。让 SRE 拥有现场运营的团队和整个公司清楚地了解它。这包括为可靠性定义共享路线图、推动问题的全面解决、维护监控规则等。功能开发人员是必要的合作者，但不拥有这些努力。

<!-- English original
To return to our hypothetical team, this announcement ushered in the following operational changes:
-->

为了回到我们假设的团队，本公告带来了以下运营变更：

<!-- English original
- Action items are assigned only to the five DevOps engineers—who are now SREs. SREs work with subject experts—many of them feature developers—to accomplish these tasks. SREs take on the previously mentioned “error rate versus error ratio” debate by negotiating a change in alerting with the feature developers.
- SREs are encouraged to dive into the code to make the changes themselves, if possible. They send code reviews to the subject experts. This has the benefit of building a sense of ownership among SREs, as well as upgrading their skills and authority for future occasions.
-->

- 操作项目仅分配给现在 SRE 的五名 DevOps 工程师。SRE 与主题专家（其中许多是功能开发人员）合作来完成这些任务。SRE 通过与功能开发人员协商改变告警来应对前面提到的“错误率与错误率”的辩论。
- 如果可能的话，鼓励 SRE 深入研究代码以自己进行更改。他们将代码审查发送给主题专家。这有利于在 SRE 之间建立主人翁意识，并在未来的场合提高他们的技能和权威。

<!-- English original
With this arrangement, feature developers are explicit collaborators on reliability features, and SREs are given the responsibility to own and improve the site.
-->

通过这种安排，功能开发人员是可靠性功能的明确合作者，SRE 有责任拥有和改进网站。

<!-- English original
<a id="ref-proposal_two_improve_team_relations"></a>
-->

<a id="ref-proposal_two_improve_team_relations"></a>

<!-- English original
<a id="sec-35"></a>
-->

<a id="sec-35"></a>

<!-- English original
##### Proposal two: Improve team relations
-->

##### 建议二：改善团队关系

<!-- English original
Another possible solution is to build stronger team bonds between team members. Google designates a “fun budget” specifically for organizing offsite activities to strengthen team bonds.<a id="ref-idm140087956304064"></a>
-->

另一个可能的解决方案是在团队成员之间建立更强大的团队联系。Google 指定了一个“有趣的预算”，专门用于组织异地活动以加强团队纽带。<a id="ref-idm140087956304064"></a>

<!-- English original
We’ve found that more robust team relationships create a spirit of increased understanding and collaboration among teammates. As a result, engineers are more likely to fix bugs, finish action items, and help out their colleagues. For example, say you turned off a nightly pipeline job, but forgot to turn off the monitoring that checked if the pipeline ran successfully. As a result, you accidentally page a colleague at 3 a.m. If you’ve spent a little time with that colleague, you’d feel much worse about what happened, and strive to be considerate by being more careful in the future. The mentality of “I protect my colleagues” translates to a more productive work atmosphere.
-->

我们发现，更强大的团队关系创造了增强队友之间理解和协作的精神。因此，工程师更有可能修复错误、完成操作项目并帮助他们的同事。例如，假设你关闭了每晚的流水线作业，但忘记关闭检查流水线是否成功运行的监控。结果，你在凌晨 3 点不小心打了一位同事。如果你花了一点时间和那个同事在一起，你会对所发生的事情感觉更糟，并努力通过在未来更加小心来努力体贴。“我保护我的同事”的心态转化为更有成效的工作氛围。

<!-- English original
We’ve also found that making all members of the on-call rotation sit together, regardless of job title and function area, helps improve team relations tremendously. Encourage teams to eat lunch with each other. Don’t underestimate the power of relatively straightforward changes like these. It plays directly into team dynamics.<a id="ref-idm140087956298464"></a><a id="ref-idm140087956292640"></a><a id="ref-idm140087956296384"></a><a id="ref-idm140087956294512"></a>
-->

我们还发现，无论职位和职能领域如何，让值班轮值的所有成员坐在一起，有助于极大地改善团队关系。鼓励团队互相吃午饭。不要低估像这样相对简单的变化的力量。它直接影响团队动态。<a id="ref-idm140087956298464"></a><a id="ref-idm140087956292640"></a><a id="ref-idm140087956296384"></a><a id="ref-idm140087956294512"></a>

<!-- English original
<a id="ref-conclusion-id00038"></a>
-->

<a id="ref-conclusion-id00038"></a>

<!-- English original
<a id="sec-36"></a>
-->

<a id="sec-36"></a>

<!-- English original
## Conclusion
-->

## 结语

<!-- English original
SRE on-call is different than traditional ops roles. Rather than focusing solely on day-to-day operations, SRE fully owns the production environment, and seeks to better it through defining appropriate reliability thresholds, developing automation, and undertaking strategic engineering projects. On-call is critical for site operations, and handling it right is crucial to the company’s bottom line.
-->

SRE 值班不同于传统的 OPS 角色。SRE 不是只专注于日常运营，而是完全拥有生产环境，并寻求通过定义适当的可靠性阈值、开发自动化和开展战略工程项目来改善 IT。值班对现场运营至关重要，正确处理它对公司的底线至关重要。

<!-- English original
On-call is a source of much tension, both individually and collectively. But if you’ve stared into the eyes of the monster long enough, there is wisdom to be found. This chapter illustrates some of the lessons about on-call that we learned the hard way; we hope that our experience can help others avoid or tackle similar issues.
-->

值班是个人和集体紧张的根源。但如果你已经盯着怪物的眼睛足够长的时间，就有智慧可以找到。本章说明了我们艰难地学到的一些关于值班的教训；我们希望我们的经验可以帮助其他人避免或解决类似的问题。

<!-- English original
If your on-call team is drowning in endless alerts, we recommend taking a step back to observe the situation from a higher level. Compare notes with other SRE and partner teams. Once you’ve gathered the necessary information, address the problems in a systematic way. Thoughtfully structuring on-call is time well spent for on-call engineers, on-call teams, and the whole company.<a id="ref-idm140087956282352"></a>
-->

如果你的值班团队沉浸在无休止的告警中，我们建议你退后一步，从更高的层次观察情况。与其他 SRE 和合作伙伴团队进行比较。收集到必要的信息后，系统地解决问题。对于值班工程师、值班团队和整个公司来说，精心构建值班的时间是值得的。<a id="ref-idm140087956282352"></a>

<!-- English original
## Notes
-->

## 注释

<!-- English original
<a id="ref-ch08fn1"></a><sup>[1](#ref-ch08fn1-marker)</sup> Note that this example is often a red flag situation for organizations that aren’t actually practicing DevOps, in which case, a name change won’t fix more structural problems.
-->

<a id="ref-ch08fn1"></a><sup>[1](#ref-ch08fn1-marker)</sup> 请注意，对于那些实际上并没有实践 DevOps 的组织来说，这个例子通常是一个危险信号情况，在这种情况下，更名不会解决更多的结构性问题。

<!-- English original
<a id="ref-ch08fn2"></a><sup>[2](#ref-ch08fn2-marker)</sup> One “incident” is defined as one “problem,” no matter how many alerts have been fired for the same “problem.” One shift is 12 hours.
-->

<a id="ref-ch08fn2"></a><sup>[2](#ref-ch08fn2-marker)</sup> 一种“事件”被定义为一个“问题”，无论针对同一个“问题”发出多少告警。一班是 12 小时。

<!-- English original
<a id="ref-ch08fn3"></a><sup>[3](#ref-ch08fn3-marker)</sup> There is more on this topic in [<em>Seeking SRE</em>](https://oreil.ly/2kIawNe) by David Blank-Edelman (O’Reilly).
-->

<a id="ref-ch08fn3"></a><sup>[3](#ref-ch08fn3-marker)</sup> 在 [<em>Seeking SRE</em>](https://oreil.ly/2kIawNe) 中有更多关于这个主题的信息，作者是 David Blank-Edelman (O'Reilly)。

<!-- English original
<a id="ref-ch08fn4"></a><sup>[4](#ref-ch08fn4-marker)</sup> SRE teams at Google are paired across time zones for service continuity.
-->

<a id="ref-ch08fn4"></a><sup>[4](#ref-ch08fn4-marker)</sup> Google 的 SRE 团队跨时区配对服务连续性。

<!-- English original
<a id="ref-ch08fn5"></a><sup>[5](#ref-ch08fn5-marker)</sup> A “bug” in this context is any undesirable system behavior resulting from software or configuration error. Logic errors in code, incorrect configuration of a binary, incorrect capacity planning, misconfigured load balancers, or newly discovered vulnerabilities are all valid examples of “production bugs” that contribute to pager load.
-->

<a id="ref-ch08fn5"></a><sup>[5](#ref-ch08fn5-marker)</sup> 在这种情况下的“错误”是软件或配置错误导致的任何不良系统行为。代码中的逻辑错误、二进制配置不正确、容量规划不正确、配置错误的负载均衡器或新发现的漏洞都是导致值班告警负荷的“生产错误”的有效示例。
