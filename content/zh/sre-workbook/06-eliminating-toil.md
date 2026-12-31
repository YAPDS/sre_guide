{
  "title": "第 6 章 消除琐碎事务",
  "heading": "第 6 章 消除琐碎事务",
  "weight": 14,
  "translationKey": "sre-workbook/06-eliminating-toil",
  "source": "https://learning.oreilly.com/library/view/the-site-reliability/9781492029496/ch06.html",
  "previous": "05-alerting-on-slos",
  "following": "07-simplicity"
}

> **机器翻译**：本页为机器翻译初稿，部分内容已校订。

<!-- English original
# Chapter 6. Eliminating Toil
-->

<!-- English original
<a id="ref-eliminating_toil"></a>
-->

<a id="ref-eliminating_toil"></a>

<!-- English original
<em>By David Challoner, Joanna Wijntjes, David Huska,<br> Matthew Sartwell, Chris Coykendall, Chris Schrier,<br> John Looney, and Vivek Rau<br> with Betsy Beyer, Max Luebbe, Alex Perry, and Murali Suriar</em>
-->

<em>作者：David Challoner, Joanna Wijntjes, David Huska,<br> Matthew Sartwell, Chris Coykendall, Chris Schrier,<br> John Looney, and Vivek Rau<br> 协作：Betsy Beyer, Max Luebbe, Alex Perry, and Murali Suriar</em>

<!-- English original
Google SREs spend much of their time optimizing—squeezing every bit of performance from a system through project work and developer collaboration. <a id="ref-ix_toil"></a>But the scope of optimization isn’t limited to compute resources: it’s also important that SREs optimize how they spend their time. Primarily, we want to avoid performing tasks classified as <em>toil</em>. For a comprehensive discussion of toil, see [Chapter 5](http://bit.ly/2Lg1TEN) in <em>Site Reliability Engineering</em>. For the purposes of this chapter, we’ll define toil as the repetitive, predictable, constant stream of tasks related to maintaining a service.
-->

Google 的 SRE 工程师把大量时间花在优化上。他们开展工程项目，与开发人员协作，尽可能提高系统性能。<a id="ref-ix_toil"></a>除了计算资源，工程师还需要优化自己使用时间的方式。首先要尽量避免的就是<em>琐碎事务</em>。关于这个概念的详细讨论，请参阅[第 5 章](http://bit.ly/2Lg1TEN)（见《<em>站点可靠性工程</em>》）。本章所说的琐碎事务，是指维护服务时不断出现、反复执行且可以预见的任务。

<!-- English original
Toil is seemingly unavoidable for any team that manages a production service. System maintenance inevitably demands a certain amount of rollouts, upgrades, restarts, alert triaging, and so forth. These activities can quickly consume a team if left unchecked and unaccounted for. Google limits the time SRE teams spend on operational work (including both toil- and non-toil-intensive work) at 50% (for more context on why, see [Chapter 5](http://bit.ly/2Lg1TEN) in our first book). While this target may not be appropriate for your organization, there’s still an advantage to placing an upper bound on toil, as identifying and quantifying toil is the first step toward optimizing your team’s time.
-->

对于管理生产服务的任何团队来说，琐碎事务似乎是不可避免的。系统维护不可避免地需要一定数量的部署、升级、重新启动、告警分类等。如果不加以控制和下落不明，这些活动会迅速消耗一个团队。Google 将 SRE 团队花费在运维工作（包括琐碎事务和非琐碎事务密集型工作）上花费的时间限制为 50%（有关原因的更多信息，请参阅我们第一本书中的 [第 5](http://bit.ly/2Lg1TEN) 章）。虽然此目标可能不适合你的组织，但在琐碎事务上设置上限仍然有优势，因为识别和量化琐碎事务是优化团队时间的第一步。

<!-- English original
<a id="ref-what_is_toilquestion_mark"></a>
-->

<a id="ref-what_is_toilquestion_mark"></a>

<!-- English original
<a id="sec-1"></a>
-->

<a id="sec-1"></a>

<!-- English original
## What Is Toil?
-->

## 什么是琐碎事务？

<!-- English original
Toil tends to fall on a spectrum measured by the following characteristics, which are described in our first book.<a id="ref-ix_toildef"></a> Here, we provide a concrete example for each toil characteristic:
-->

琐碎事务倾向于落在由以下特征测量的频谱上，这些特征在我们的第一本书中进行了描述。<a id="ref-ix_toildef"></a> 在这里，我们为每个琐碎事务特性提供了一个具体的例子：

<!-- English original
**<dfn>Manual</dfn>**
-->

**<dfn>手册</dfn>**

<!-- English original
When the <em>tmp</em> directory on a web server reaches 95% utilization, engineer Anne logs in to the server and scours the filesystem for extraneous log files to delete.
-->

当 Web 服务器上的 <em>tmp</em> 目录达到 95% 的利用率时，工程师 Anne 登录到服务器并在文件系统中搜索文件系统以删除多余的日志文件。

<!-- English original
**<dfn>Repetitive</dfn>**
-->

**<dfn>重复</dfn>**

<!-- English original
A full <em>tmp</em> directory is unlikely to be a one-time event, so the task of fixing it is repetitive.
-->

完整的 <em>tmp</em> 目录不太可能是一次性事件，因此修复它的任务是重复的。

<!-- English original
**<dfn>Automatable<sup><a id="ref-ch06fn1-marker"></a>[1](#ref-ch06fn1)</sup></dfn>**
-->

**<dfn>自动化<sup><a id="ref-ch06fn1-marker"></a>[1](#ref-ch06fn1)</sup></dfn>**

<!-- English original
If your team has remediation documents with content like “log in to X, execute this command, check the output, restart Y if you see…,” these instructions are essentially pseudocode to someone with software development skills! In the <em>tmp</em> directory example, the solution has been partially automated. It would be even better to fully automate the problem detection and remediation by not requiring a human to run the script. Better still, submit a patch so that the software no longer breaks in this way.
-->

如果你的团队有“登录到 X，执行此命令，检查输出，如果你看到的话重新启动 Y”等内容的修复文档，这些说明对于具有软件开发技能的人来说本质上是伪代码！在 <em>tmp</em> 目录示例中，该解决方案已部分自动化。通过不需要人工运行脚本来完全自动化问题检测和修复会更好。更好的是，提交一个补丁，这样软件就不再以这种方式中断。

<!-- English original
**<dfn>Nontactical/reactive</dfn>**
-->

**<dfn>非战术/反应性</dfn>**

<!-- English original
When you receive too many alerts along the lines of “disk full” and “server down,” they distract engineers from higher-value engineering and potentially mask other, higher-severity alerts. As a result, the health of the service suffers.
-->

当你收到过多的“磁盘满”和“服务器关闭”的告警时，它们会分散工程师对更高价值工程的注意力，并可能掩盖其他更高严重性的告警。结果，服务的健康受到影响。

<!-- English original
**<dfn>Lacks enduring value</dfn>**
-->

**<dfn>缺乏持久的价值</dfn>**

<!-- English original
Completing a task often brings a satisfying sense of accomplishment, but this repetitive satisfaction isn’t a positive in the long run. For example, closing that alert-generated ticket ensured that the user queries continued to flow and HTTP requests continued to serve with status codes &lt; 400, which is good. However, resolving the ticket today won’t prevent the issue in the future, so the payback has a short duration.
-->

完成一项任务通常会带来令人满意的成就感，但从长远来看，这种重复的满足感并不是积极的。例如，关闭该告警生成的工单可确保用户查询继续流动，而 HTTP 请求继续提供状态代码 &lt; 400，这很好。但是，今天解决工单不会阻止未来的问题，因此回报的持续时间很短。

<!-- English original
**<dfn>Grows at least as fast as its source</dfn>**
-->

**<dfn>至少增长速度与其来源一样快</dfn>**

<!-- English original
Many classes of operational work grow as fast as (or faster than) the size of the underlying infrastructure. For example, you can expect time spent performing hardware repairs to increase in lock-step fashion with the size of a server fleet. Physical repair work may unavoidably scale with the number of machines, but ancillary tasks (for example, making software/configuration changes) doesn’t necessarily have to.
-->

许多类别的运维工作增长速度与底层基础设施的规模一样快（或快）。例如，你可以预计，随着服务器队列的大小，执行硬件维修所花费的时间会以锁步方式增加。物理维修工作可能不可避免地随着机器的数量而扩展，但辅助任务（例如，进行软件/配置更改）不一定必须这样做。

<!-- English original
Sources of toil may not always meet all of these criteria, but remember that toil comes in many forms. In addition to the preceding traits, consider the effect a particular piece of work has on team morale. Do people enjoy doing a task and find it rewarding, or is it the type of work that’s often neglected because it’s viewed as boring or unrewarding?<sup><a id="ref-ch06fn2-marker"></a>[2](#ref-ch06fn2)</sup> Toil can slowly deflate team morale. Time spent working on toil is generally time not spent thinking critically or expressing creativity; reducing toil is an acknowledgment that an engineer’s effort is better utilized in areas where human judgment and expression are possible.
-->

琐碎事务的来源可能并不总是满足所有这些标准，但请记住，琐碎事务有多种形式。除了前面的特质外，还要考虑一项特定的工作对团队士气的影响。人们是否喜欢做一项任务并发现它是有益的，还是因为它被视为无聊或没有回报而经常被忽视的工作类型？<sup><a id="ref-ch06fn2-marker"></a>[2](#ref-ch06fn2)</sup> 琐碎事务可以慢慢降低团队士气。花在琐碎事务上的时间通常不是花在批判性思考或表达创造力的时间上；减少琐碎事务是承认工程师的努力在人类判断和表达是可能的领域得到更好的利用。

<!-- English original
> <a id="ref-example_manual_response_to_toil"></a>
>
> **Example: Manual Response to Toil**
>
> > by John Looney, Production Engineering Manager at Facebook,<br> and always an SRE at heart
>
> It’s not always clear that a certain chunk of work is toil. Sometimes, a “creative” solution—writing a workaround—is not the right call. Ideally, your organization should reward root-cause fixes over fixes that simply mask a problem.
>
> My first assignment after joining Google (April 2005) was to log in to broken machines, investigate why they were broken, then fix them or send them to a hardware technician. This task seemed simple until I realized there were over 20,000 broken machines at any given time!
>
> The first broken machine I investigated had a root filesystem that was completely full with gigabytes of nonsense logs from a Google-patched network driver. I found another thousand broken machines with the same problem. I shared my plan to address the issue with my teammate: I’d write a script to `ssh` into all broken machines and check if the root filesystem was full. If the filesystem was full, the script would truncate any logs larger than a megabyte in <em>/var/log</em> and restart syslog.
>
> My teammate’s less-than-enthusiastic reaction to my plan gave me pause. He pointed out that it’s better to fix root causes when possible. In the medium to long term, writing a script that masked the severity of the problem would waste time (by not fixing the <em>actual</em> problem) and potentially cause more problems later.
>
> Analysis demonstrated that each server probably cost &#36;1 per hour. According to my train of thought, shouldn’t cost be the most important metric? I hadn’t considered that if I fixed the symptom, there would be no incentive to fix the root cause: the kernel team’s release test suite didn’t check the volume of logs these machines produced.
>
> The senior engineer directed me at the kernel source so I could find the offensive line of code and log a bug against the kernel team to improve their test suite. My objective cost/benefit analysis showing that the problem was costing Google &#36;1,000 per hour convinced the devs to fix the problem with my patch.
>
> My patch was turned into a new kernel release that evening, and the next day I rolled it out to the affected machines. The kernel team updated their test suite later the following week. Instead of the short-term endorphin hit of fixing those machines every morning, I now had the more cerebral pleasure of knowing that I’d fixed the problem properly.<a id="ref-idm140087957572704"></a>
-->

> <a id="ref-example_manual_response_to_toil"></a>
>
> **示例：对琐碎事务的手动响应**
>
> > 作者：Facebook 生产工程经理 John Looney，<br> 始终是 SRE 的核心
>
> 有些工作究竟算不算琐碎事务，并不总是显而易见。有时，设计一个“有创意”的绕行方案并非明智之举。理想情况下，组织更应该奖励那些解决了根本问题的人，而非只把问题掩盖起来的人。
>
> 我加入 Google（2005 年 4 月）后的第一个任务是登录损坏的机器，调查它们被损坏的原因，然后修复它们或将它们发送给硬件技术人员。这项任务似乎很简单，直到我意识到在任何时候都有超过 20,000 台破碎的机器！
>
> 我调查的第一台破碎的机器有一个根文件系统，它充满了来自 Google 修补的网络驱动程序的千兆字节的无意义日志。我又发现了一千台破碎的机器，也有同样的问题。我与我的队友分享了解决这个问题的计划：我会在所有损坏的机器中编写一个 `ssh` 的脚本，并检查根文件系统是否已满。如果文件系统已满，则脚本将截断任何大于 <em>/var/log</em> 中兆字节的日志并重新启动 syslog。
>
> 我的队友对我的计划不太热情的反应让我停下来。他指出，最好在可能的情况下解决根本原因。从中长期来看，编写掩盖问题严重性的脚本将浪费时间（不解决<em>实际</em>问题），并可能在以后引起更多问题。
>
> 分析表明，每台服务器可能每小时花费 &#36;1。根据我的思路，成本不应该是最重要的指标吗？我没有考虑过如果我解决了这个症状，就没有动力去解决根本原因：内核团队的发布测试套件没有检查这些机器产生的日志量。
>
> 高级工程师将我指向内核源代码，这样我就可以找到攻击性的代码行，并记录一个针对内核团队的错误，以改进他们的测试套件。我的客观成本/收益分析表明，问题正在花费 Google &#36;1,000 时，说服开发人员用我的补丁解决问题。
>
> 那天晚上我的补丁变成了新的内核版本，第二天我把它发布给受影响的机器。内核团队在下周晚些时候更新了他们的测试套件。与其每天早上修理这些机器的短期内啡肽相比，我现在更高兴地知道我已经正确解决了问题。<a id="ref-idm140087957572704"></a>

<!-- English original
<a id="ref-measuring_toil"></a>
-->

<a id="ref-measuring_toil"></a>

<!-- English original
<a id="sec-2"></a>
-->

<a id="sec-2"></a>

<!-- English original
## Measuring Toil
-->

## 度量琐碎事务

<!-- English original
How do you know how much of your operational work is toil?<a id="ref-ix_meastoil"></a><a id="ref-ix_toilmeas"></a> And once you’ve decided to take action to reduce toil, how do you know if your efforts were successful or justified? Many SRE teams answer these questions with a combination of experience and intuition. While such tactics might produce results, we can improve upon them.
-->

你怎么知道你有多少运维工作是琐碎事务？<a id="ref-ix_meastoil"></a><a id="ref-ix_toilmeas"></a> 一旦你决定采取行动减少琐碎事务，你怎么知道你的努力是成功还是合理？许多 SRE 团队结合经验和直觉来回答这些问题。虽然这种策略可能会产生结果，但我们可以改进它们。

<!-- English original
<em>Experience and intuition are not repeatable, objective, or transferable.</em> Members of the same team or organization often arrive at different conclusions regarding the magnitude of engineering effort lost to toil, and therefore prioritize remediation efforts differently. Furthermore, toil reduction efforts can span quarters or even years (as demonstrated by some of the case studies in this chapter), during which time team priorities and personnel can change. To maintain focus and justify cost over the long term, you need an objective measure of progress. Usually, teams must choose a toil-reduction project from several candidates. An objective measure of toil allows your team to evaluate the severity of the problems and prioritize them to achieve maximum return on engineering investment.
-->

<em>经验和直觉是不可重复的、客观的或可转移的。</em> 同一团队或组织的成员经常对琐碎事务损失的工程努力的规模得出不同的结论，因此以不同的方式优先考虑修复工作。此外，琐碎事务的减少工作可以跨越季度甚至数年（如本章中的一些案例研究所证明的那样），在此期间团队的优先级和人员可能会发生变化。为了保持专注并长期证明成本是合理的，你需要客观地衡量进度。通常，团队必须从多个候选人中选择一个琐碎事务减少项目。一个客观的琐碎事务衡量标准，使你的团队能够评估问题的严重性，并优先考虑它们，以实现工程投资的最大回报。

<!-- English original
Before beginning toil reduction projects, it’s important to analyze cost versus benefit and to confirm that the time saved through eliminating toil will (at minimum) be proportional to the time invested in first developing and then maintaining an automated solution ([Figure 6-1](#ref-estimate_the_amount_of_time_youapostrophe)). Projects that look “unprofitable” from a simplistic comparison of hours saved versus hours invested might still be well worth undertaking because of the many indirect or intangible benefits of automation. Potential benefits could include:
-->

在开始琐碎事务削减项目之前，重要的是要分析成本与收益，并确认通过消除琐碎事务节省的时间（至少）与首先开发和维护自动化解决方案的时间成正比（[图 6-1](#ref-estimate_the_amount_of_time_youapostrophe)）。由于自动化的许多间接或无形的好处，从节省的时间与投入的时间进行简单比较，看起来“无利可图”的项目可能仍然非常值得进行。潜在的好处可能包括：

<!-- English original
- Growth in engineering project work over time, some of which will further reduce toil
- Increased team morale and decreased team attrition and burnout
- Less context switching for interrupts, which raises team productivity
- Increased process clarity and standardization
- Enhanced technical skills and career growth for team members
- Reduced training time
- Fewer outages attributable to human errors
- Improved security
- Shorter response times for user requests
-->

- 随着时间的推移，工程项目工作的增长，其中一些将进一步减少琐碎事务
- 提高团队士气并减少团队流失和倦怠
- 减少中断的上下文切换，从而提高了团队的生产力
- 提高流程清晰度和标准化
- 增强团队成员的技术技能和职业发展
- 缩短了训练时间
- 因人为错误而减少的中断
- 提高了安全性
- 用户请求的响应时间更短

<!-- English original
<a id="ref-estimate_the_amount_of_time_youapostrophe"></a>
-->

<a id="ref-estimate_the_amount_of_time_youapostrophe"></a>

<!-- English original
![Estimate the amount of time you’ll spend on toil reduction efforts, and make sure that the benefits outweigh the cost](assets/tsrw_0601.png)
-->

![估计你将在琐碎事务减少工作上花费的时间，并确保收益超过成本](assets/tsrw_0601.png)

<!-- English original
<em>Figure 6-1. Estimate the amount of time you’ll spend on toil reduction efforts, and make sure that the benefits outweigh the cost (source: [xkcd.com/1319/](http://xkcd.com/1319/))</em>
-->

<em>图 6-1　估计你将在琐碎事务减少工作上花费的时间，并确保收益超过成本（来源：[xkcd.com/1319/](http://xkcd.com/1319/)）</em>

<!-- English original
So how do we recommend you measure toil?
-->

那么我们如何建议你测量琐碎事务呢？

<!-- English original
1. Identify it. [Chapter 5](http://bit.ly/2Lg1TEN) of the first SRE book offers guidelines for identifying the toil in your operations. The people best positioned to identify toil depend upon your organization. Ideally, they will be stakeholders, including those who will perform the actual work.
2. Select an appropriate unit of measure that expresses the amount of <em>human</em> effort applied to this toil. Minutes and hours are a natural choice because they are objective and universally understood. Be sure to account for the cost of context switching. For efforts that are distributed or fragmented, a different well-understood bucket of human effort may be more appropriate. Some examples of units of measure include an applied patch, a completed ticket, a manual production change, a predictable email exchange, or a hardware operation. As long as the unit is objective, consistent, and well understood, it can serve as a measurement of toil.
3. Track these measurements continuously before, during, and after toil reduction efforts. Streamline the measurement process using tools or scripts so that collecting these measurements doesn’t create additional toil!<a id="ref-idm140087957532032"></a><a id="ref-idm140087957532752"></a>
-->

1. 识别它。[第一本 SRE 书的第 5](http://bit.ly/2Lg1TEN) 章提供了识别你的操作中的琐碎事务的指南。最适合识别琐碎事务的人取决于你的组织。理想情况下，他们将是利益相关方，包括那些将执行实际工作的人。
2. 选择一个适当的度量单位，表达应用于此琐碎事务的 <em>人力</em> 的努力量。分钟和小时是自然的选择，因为它们是客观的和普遍理解的。请务必考虑上下文切换的成本。对于分布或分散的努力，不同的人工努力可能更合适。计量单位的一些示例包括应用的补丁、完整的工单、手动生产更改、可预测的电子邮件交换或硬件操作。只要该单元是客观的、一致的和很好的理解，它就可以作为琐碎事务的衡量标准。
3. 在琐碎事务减少工作之前、期间和之后连续跟踪这些测量值。使用工具或脚本简化测量过程，这样收集这些测量值就不会产生额外的琐碎事务！<a id="ref-idm140087957532032"></a><a id="ref-idm140087957532752"></a>

<!-- English original
<a id="ref-toil_taxonomy"></a>
-->

<a id="ref-toil_taxonomy"></a>

<!-- English original
<a id="sec-3"></a>
-->

<a id="sec-3"></a>

<!-- English original
## Toil Taxonomy
-->

## 琐碎事务的分类

<!-- English original
Toil, like a crumbling bridge or a leaky dam, hides in the banal day to day.<a id="ref-ix_toiltax"></a> The categories in this section aren’t exhaustive, but represent some common categories of toil. Many of these categories seem like “normal” engineering work, and they are. It’s helpful to think of toil as a spectrum rather than a binary classification.
-->

琐碎事务就像一座摇摇欲坠的桥梁或一座漏水的大坝，每天都隐藏在平庸的平庸中。<a id="ref-ix_toiltax"></a> 本节中的类别并非详尽无遗，但代表了琐碎事务的一些常见类别。其中许多类别看起来像是“正常”的工程工作，而且确实如此。将琐碎事务视为一个频谱而不是二进制分类会很有帮助。

<!-- English original
<a id="ref-business_processes"></a>
-->

<a id="ref-business_processes"></a>

<!-- English original
<a id="sec-4"></a>
-->

<a id="sec-4"></a>

<!-- English original
### Business Processes
-->

### 业务流程

<!-- English original
This is probably the most common source of toil.<a id="ref-idm140087957525120"></a><a id="ref-idm140087957526208"></a> Maybe your team manages some computing resource—compute, storage, network, load balancers, databases, and so on—along with the hardware that supplies that resource. You deal with onboarding users, configuring and securing their machines, performing software updates, and adding and removing servers to moderate capacity. You also work to minimize cost or waste of that resource. Your team is the human interface to the machine, typically interacting with internal customers who file tickets for their needs. <a id="ref-idm140087957523168"></a>Your organization may even have multiple ticketing systems and work intake systems.
-->

这可能是琐碎事务最常见的来源。<a id="ref-idm140087957525120"></a><a id="ref-idm140087957526208"></a> 也许你的团队与提供该资源的硬件一起管理一些计算资源——计算、存储、网络、负载均衡器、数据库等。你可以处理入职用户、配置和保护他们的机器、执行软件更新以及添加和删除服务器以中等容量。你还致力于最大限度地减少该资源的成本或浪费。你的团队是机器的人机界面，通常与为其需求提交工单的内部客户进行交互。<a id="ref-idm140087957523168"></a>你的组织甚至可能有多个工单系统和工作摄入系统。

<!-- English original
Ticket toil is a bit insidious because ticket-driven business processes usually accomplish their goal. Users get what they want, and because the toil is typically dispersed evenly across the team, the toil doesn’t loudly and obviously call for remediation. Wherever a ticket-driven process exists, there’s a chance that toil is quietly accumulating nearby. Even if you’re not explicitly planning to automate a process, you can still perform process improvement work such as simplification and streamlining—the processes will be easier to automate later, and easier to manage in the meantime.
-->

工单琐碎事务有点阴险，因为工单驱动的业务流程通常会实现他们的目标。用户得到他们想要的东西，而且由于琐碎事务通常在整个团队中均匀分散，因此琐碎事务不会大声，显然需要补救。无论工单驱动的过程在哪里，琐碎事务都有可能在附近悄悄积累。即使你没有明确计划自动化流程，你仍然可以执行流程改进工作，例如简化和简化——这些流程以后更容易自动化，同时也更容易管理。

<!-- English original
<a id="ref-production_interrupts"></a>
-->

<a id="ref-production_interrupts"></a>

<!-- English original
<a id="sec-5"></a>
-->

<a id="sec-5"></a>

<!-- English original
### Production Interrupts
-->

### 生产环境中的临时干扰

<!-- English original
Interrupts are a general class of time-sensitive janitorial tasks that keep systems running.<a id="ref-idm140087957510288"></a><a id="ref-idm140087957510816"></a> For example, you may need to fix an acute shortage of some resource (disk, memory, I/O) by manually freeing up disk space or restarting applications that are leaking memory. You may be filing requests to replace hard drives, “kicking” unresponsive systems, or manually tweaking capacity to meet current or expected loads. Generally, interrupts take attention away from more important work.
-->

中断是一类对时间敏感的清洁任务，可保持系统运行。<a id="ref-idm140087957510288"></a><a id="ref-idm140087957510816"></a> 例如，你可能需要通过手动释放磁盘空间或重新启动正在泄漏内存的应用程序来修复某些资源（磁盘、内存、I/O）的严重短缺问题。你可能会提交请求以更换硬盘驱动器、“踢”无响应系统或手动调整容量以满足当前或预期负载的容量。通常，中断会将注意力从更重要的工作上移开。

<!-- English original
<a id="ref-release_shepherding"></a>
-->

<a id="ref-release_shepherding"></a>

<!-- English original
<a id="sec-6"></a>
-->

<a id="sec-6"></a>

<!-- English original
### Release Shepherding
-->

### 跟进发布

<!-- English original
In many organizations, deployment tools automatically shepherd releases from development to production. <a id="ref-idm140087957508096"></a><a id="ref-idm140087957515248"></a>Even with automation, thorough code coverage, code reviews, and numerous forms of automated testing, this process doesn’t always go smoothly. Depending on the tooling and release cadence, release requests, rollbacks, emergency patches, and repetitive or manual configuration changes, releases may still generate toil.
-->

在许多组织中，部署工具会自动引导从开发到生产的版本。<a id="ref-idm140087957508096"></a><a id="ref-idm140087957515248"></a>即使自动化、全面的代码覆盖、代码审查和多种形式的自动化测试，这个过程也并不总是顺利进行。根据工具和发布节奏、发布请求、回滚、紧急补丁以及重复或手动配置更改，版本可能仍会生成琐碎事务。

<!-- English original
<a id="ref-migrations"></a>
-->

<a id="ref-migrations"></a>

<!-- English original
<a id="sec-7"></a>
-->

<a id="sec-7"></a>

<!-- English original
### Migrations
-->

### 迁移

<!-- English original
You may find yourself frequently migrating from one technology to another.<a id="ref-idm140087957505984"></a><a id="ref-idm140087957506272"></a> You perform this work manually or with limited scripting because, hopefully, you’re only going to move from X to Y once. Migrations come in many forms, but some examples include changes of data stores, cloud vendors, source code control systems, application libraries, and tooling.
-->

你可能会发现自己经常从一种技术迁移到另一种技术。<a id="ref-idm140087957505984"></a><a id="ref-idm140087957506272"></a> 你手动或使用有限的脚本执行此工作，因为希望你只会从 x 移动到 y 一次。迁移有多种形式，但一些示例包括数据存储、云供应商、源代码控制系统、应用程序库和工具的更改。

<!-- English original
If you approach a large-scale migration manually, the migration quite likely involves toil. You may be inclined to execute the migration manually because it’s a one-time effort. While you might even be tempted to view it as “project work” rather than “toil,” migration work can also meet many of the criteria of toil. Technically, modifying backup tooling for one database to work with another is software development, but this work is basically just refactoring code to replace one interface with another. This work is repetitive, and to a large extent, the business value of the backup tooling is the same as before.
-->

如果你手动处理大规模迁移，迁移很可能涉及琐碎事务。你可能倾向于手动执行迁移，因为这是一次性工作。虽然你甚至可能会将其视为“项目工作”而不是“琐碎事务”，但迁移工作也可以满足琐碎事务的许多标准。从技术上讲，为一个数据库修改备份工具以与另一个数据库一起使用是软件开发，但这项工作基本上只是重构代码以将一个接口替换为另一个接口。这项工作是重复的，在很大程度上，备份工具的业务价值与以前相同。

<!-- English original
<a id="ref-cost_engineering_and_capacity_planning"></a>
-->

<a id="ref-cost_engineering_and_capacity_planning"></a>

<!-- English original
<a id="sec-8"></a>
-->

<a id="sec-8"></a>

<!-- English original
### Cost Engineering and Capacity Planning
-->

### 成本工程与容量规划

<!-- English original
Whether you own hardware or use an infrastructure provider (cloud), cost engineering and<a id="ref-idm140087957499840"></a> capacity planning <a id="ref-idm140087957500528"></a>usually entail some associated toil.<a id="ref-idm140087957500736"></a> For example:
-->

无论你是拥有硬件还是使用基础设施提供商（Cloud）、成本工程和 <a id="ref-idm140087957499840"></a> 容量规划 <a id="ref-idm140087957500528"></a>，通常都需要一些相关的琐碎事务。<a id="ref-idm140087957500736"></a> 例如：

<!-- English original
- Ensuring a cost-effective baseline or burstable capability for future needs across resources like compute, memory, or IOPS (input/output operations per second). This may translate into purchase orders, AWS Reserved Instances, or Cloud/Infrastructure as a Service contract negotiation.
- Preparing for (and recovering from) critical high-traffic events like a product launch or holiday.
- Reviewing downstream and upstream service levels/limits.
- Optimizing workload against different footprint configurations. (Do you want to buy one big box, or four smaller boxes?)
- Optimizing applications against the billing specifics of proprietary cloud service offerings (DynamoDB for AWS or Cloud Datastore for GCP).
- Refactoring tooling to make better use of cheaper “spot” or “preemptable” resources.
- Dealing with oversubscribed resources, either upstream with your infrastructure provider or with your downstream customers.
-->

- 确保跨计算、内存或 IOPS（每秒输入/输出操作）的资源的未来需求具有成本效益的基线或可突发功能。这可能会转化为采购订单、AWS 预留实例或云/基础设施作为服务合同谈判。
- 为产品发布或假期等关键高流量事件做准备（和恢复）。
- 查看下游和上游服务水平/限制。
- 根据不同的占地面积配置优化工作负载。（你想买一大盒子还是四个小盒子？）
- 根据专有云服务产品（DynamoDB for AWS 或 Cloud Datastore for GCP）的计费细节优化应用程序。
- 重构工具以更好地利用更便宜的“现货”或“抢占式”资源。
- 处理超额订阅的资源，无论是与你的基础设施提供商还是与你的下游客户一起处理。

<!-- English original
<a id="ref-troubleshooting_for_opaque_architectures"></a>
-->

<a id="ref-troubleshooting_for_opaque_architectures"></a>

<!-- English original
<a id="sec-9"></a>
-->

<a id="sec-9"></a>

<!-- English original
### Troubleshooting for Opaque Architectures
-->

### 在不透明的架构中排查故障

<!-- English original
Distributed microservice architectures are now common, and as systems become more distributed, new failure modes arise. <a id="ref-idm140087957487040"></a><a id="ref-idm140087957485312"></a><a id="ref-idm140087957484240"></a>An organization may not have the resources to build sophisticated distributed tracing, high-fidelity monitoring, or detailed dashboards. Even if the business does have these tools, they might not work with all systems. Troubleshooting may even require logging in to individual systems and writing ad hoc log analytics queries with scripting tools.
-->

分布式微服务架构现在很常见，随着系统变得更加分布式，出现了新的故障模式。<a id="ref-idm140087957487040"></a><a id="ref-idm140087957485312"></a><a id="ref-idm140087957484240"></a>组织可能没有资源来构建复杂的分布式追踪、高保真监控或详细的仪表盘。即使企业确实有这些工具，它们也可能无法与所有系统一起使用。故障排查甚至可能需要登录到各个系统并使用脚本工具编写临时日志分析查询。

<!-- English original
Troubleshooting itself isn’t inherently bad, but you should aim to focus your energy on novel failure modes—not the same type of failure every week caused by brittle system architecture. <a id="ref-idm140087957479664"></a><a id="ref-idm140087957478064"></a>With each new critical upstream dependency of availability P, availability decreases by 1 – P due to the combined chance of failure.<a id="ref-idm140087957476064"></a> A four 9s service that adds nine critical four 9s dependencies is now a three 9s service.<sup><a id="ref-ch06fn3-marker"></a>[3](#ref-ch06fn3)</sup>
-->

故障排查本身并不坏，但你应该将精力集中在新颖的故障模式上——而不是每周由脆弱的系统架构引起的相同类型的故障。<a id="ref-idm140087957479664"></a><a id="ref-idm140087957478064"></a>随着可用性 p 的每个新的关键上游依赖性，可用性降低 1 – p，因为综合失败的机会。<a id="ref-idm140087957476064"></a> 添加九个关键四个 9 的依赖项的四 9 服务现在是一个 3 9s 服务。<sup><a id="ref-ch06fn3-marker"></a>[3](#ref-ch06fn3)</sup>

<!-- English original
<a id="ref-toil_management_strategies"></a>
-->

<a id="ref-toil_management_strategies"></a>

<!-- English original
<a id="sec-10"></a>
-->

<a id="sec-10"></a>

<!-- English original
## Toil Management Strategies
-->

## 管理琐碎事务的策略

<!-- English original
We’ve found that performing toil management is critical if you’re operating a production system of any scale.<a id="ref-ix_toilmgmt"></a> Once you identify and quantify toil, you need a plan for eliminating it. These efforts may take weeks or quarters to accomplish, so it’s important to have a solid overarching strategy.
-->

我们发现，如果你运行任何规模的生产系统，执行琐碎事务管理至关重要。<a id="ref-ix_toilmgmt"></a> 一旦你识别和量化了琐碎事务，你就需要一个消除它的计划。这些努力可能需要数周或数半年才能完成，因此制定可靠的总体战略非常重要。

<!-- English original
Eliminating toil at its source is the optimal solution, but if doing so isn’t possible, then you must handle the toil by other means. Before we dive into the specifics of two in-depth case studies, this section provides some general strategies to consider when you’re planning a toil reduction effort. As you’ll observe across the two stories, the nuances of toil vary from team to team (and from company to company), but regardless of specificity, some common tactics ring true for organizations of any size or flavor. Each of the following patterns is illustrated in a concrete way in at least one of the subsequent case studies.
-->

从源头上消除琐碎事务是最佳解决方案，但如果这样做是不可能的，那么你必须通过其他方式处理琐碎事务。在我们深入了解两个深入案例研究的细节之前，本节提供了一些在你计划减少琐碎事务工作时考虑的一般策略。正如你将在这两个故事中观察到的那样，琐碎事务的细微差别因团队而异（以及因公司而异），但无论具体情况如何，对于任何规模或风味的组织，一些常见的策略都是正确的。在后续案例研究中的至少一个中以具体方式说明了以下每个模式。

<!-- English original
<a id="ref-identify_and_measure_toil"></a>
-->

<a id="ref-identify_and_measure_toil"></a>

<!-- English original
<a id="sec-11"></a>
-->

<a id="sec-11"></a>

<!-- English original
### Identify and Measure Toil
-->

### 识别和度量琐碎事务

<!-- English original
We recommend that you adopt a data-driven approach to identify <a id="ref-idm140087957467088"></a>and compare sources of toil, make objective remedial decisions, and quantify the time saved (return on investment) by toil reduction projects. <a id="ref-idm140087957467456"></a>If your team is experiencing toil overload, treat toil reduction as its own project. Google SRE teams often track toil in bugs and rank toil according to the cost to fix it and the time saved by doing so. See the section [“Measuring Toil”](#ref-measuring_toil) for techniques and guidance.
-->

我们建议你采用数据驱动的方法来识别 <a id="ref-idm140087957467088"></a> 并比较琐碎事务的来源，做出客观的补救决策，并量化琐碎事务减少项目节省的时间（投资回报率）。<a id="ref-idm140087957467456"></a>如果你的团队正在经历琐碎事务超载，请将琐碎事务减少视为自己的项目。Google SRE 团队通常会根据修复成本和这样做节省的时间来跟踪琐碎事务中的错误并对琐碎事务进行排名。有关技术和指导，请参阅 [“测量琐碎事务”](#ref-measuring_toil) 节。

<!-- English original
<a id="ref-engineer_toil_out_of_the_system"></a>
-->

<a id="ref-engineer_toil_out_of_the_system"></a>

<!-- English original
<a id="sec-12"></a>
-->

<a id="sec-12"></a>

<!-- English original
### Engineer Toil Out of the System
-->

### 用工程手段消除系统中的琐碎事务

<!-- English original
The optimal strategy for handling toil is to eliminate it at the source. <a id="ref-idm140087957462432"></a>Before investing effort in managing the toil generated by your existing systems and processes, examine whether you can reduce or eliminate that toil by changing the system.
-->

处理琐碎事务的最佳策略是从源头上消除它。<a id="ref-idm140087957462432"></a>在投资管理现有系统和流程产生的琐碎事务之前，请检查你是否可以通过更改系统来减少或消除琐碎事务。

<!-- English original
A team that runs a system in production has invaluable experience with how that system works. They know the quirks and tedious bits that cause the most amount of toil. An SRE team should apply this knowledge by working with product development teams to develop operationally friendly software that is not only less toilsome, but also more scalable, secure, and resilient.
-->

在生产中运行系统的团队对该系统的工作方式具有宝贵的经验。他们知道导致琐碎事务数量最多的怪癖和乏味的部分。SRE 团队应该通过与产品开发团队合作来应用这些知识来开发操作友好的软件，这些软件不仅不那么辛苦，而且更具可扩展性、安全性和韧性。

<!-- English original
<a id="ref-reject_the_toil"></a>
-->

<a id="ref-reject_the_toil"></a>

<!-- English original
<a id="sec-13"></a>
-->

<a id="sec-13"></a>

<!-- English original
### Reject the Toil
-->

### 拒绝琐碎事务

<!-- English original
A toil-laden team should make data-driven decisions about how best to spend their time and engineering effort.<a id="ref-idm140087957456928"></a> In our experience, while it may seem counterproductive, rejecting a toil-intensive task should be the first option you consider. For a given set of toil, analyze the cost of responding to the toil versus not doing so. Another tactic is to intentionally delay the toil so that tasks accumulate for batch or parallelized processing. Working with toil in larger aggregates reduces interrupts and helps you identify patterns of toil, which you can then target for elimination.
-->

琐碎事务的团队应该就如何最好地花费时间和工程努力做出数据驱动的决定。<a id="ref-idm140087957456928"></a> 根据我们的经验，虽然它看起来适得其反，但拒绝琐碎事务密集型任务应该是你考虑的第一个选择。对于一组给定的琐碎事务，分析响应琐碎事务的成本与不这样做。另一种策略是故意延迟琐碎事务，以便任务累积用于批处理或并行处理。在较大的聚集体中使用琐碎事务可以减少中断并帮助你识别琐碎事务的模式，然后你可以将其定位到消除。

<!-- English original
<a id="ref-use_slos_to_reduce_toil"></a>
-->

<a id="ref-use_slos_to_reduce_toil"></a>

<!-- English original
<a id="sec-14"></a>
-->

<a id="sec-14"></a>

<!-- English original
### Use SLOs to Reduce Toil
-->

### 借助 SLO 减少琐碎事务

<!-- English original
As discussed in [Chapter 2](02-implementing-slos.md#ref-implementing_slos), services<a id="ref-idm140087957449888"></a> should <a id="ref-idm140087957448448"></a>have a [documented service level objective (SLO)](http://bit.ly/2LL02ch). A well-defined SLO enables engineers to make informed decisions. For example, you might ignore certain operational tasks if doing so does not consume or exceed the service’s error budget. An SLO that focuses on overall service health, rather than individual devices, is more flexible and sustainable as the service grows. See [Chapter 2](02-implementing-slos.md#ref-implementing_slos) for guidance on writing effective SLOs.
-->

如[第 2](02-implementing-slos.md#ref-implementing_slos)章所述，服务<a id="ref-idm140087957449888"></a>应该<a id="ref-idm140087957448448"></a>有[记录的服务等级目标（SLO）](http://bit.ly/2LL02ch)。明确定义的 SLO 使工程师能够做出明智的决策。例如，如果这样做没有消耗或超过服务的错误预算，你可能会忽略某些操作任务。随着服务的增长，关注整体服务健康而不是单个设备的 SLO 更加灵活和可持续。有关编写有效 SLO 的指南，请参阅 [第 2](02-implementing-slos.md#ref-implementing_slos) 章。

<!-- English original
<a id="ref-start_with_human_backed_interfaces"></a>
-->

<a id="ref-start_with_human_backed_interfaces"></a>

<!-- English original
<a id="sec-15"></a>
-->

<a id="sec-15"></a>

<!-- English original
### Start with Human-Backed Interfaces
-->

### 从人工处理的接口起步

<!-- English original
If you have a particularly complex business problem with many edge cases or types of requests, consider a partially automated approach as an interim step toward full automation.<a id="ref-idm140087957441008"></a><a id="ref-idm140087957443488"></a><a id="ref-idm140087957442368"></a> In this approach, your service receives structured data—usually via a defined API—but engineers may still handle some of the resulting operations. Even if some manual effort remains, this “engineer behind the curtain” approach allows you to incrementally move toward full automation. Use customer input to progress toward a more uniform way of collecting this data; by decreasing free-form requests, you can move closer to handling all requests programmatically. This approach can save back and forth with customers (who now have clear indicators of the information you need) and save you from overengineering a big-bang solution before you’ve fully mapped and understood the domain.
-->

如果你对许多边缘情况或请求类型有特别复杂的业务问题，请将部分自动化的方法视为实现全面自动化的临时步骤。<a id="ref-idm140087957441008"></a><a id="ref-idm140087957443488"></a><a id="ref-idm140087957442368"></a> 在这种方法中，你的服务通常通过定义的 API 接收结构化数据，但工程师仍可能处理一些由此产生的操作。即使仍然存在一些手动努力，这种“幕后工程师”的方法也可以让你逐步走向全自动化。使用客户输入以更统一的方式收集这些数据；通过减少自由形式的请求，你可以以编程方式更接近处理所有请求。这种方法可以为客户（现在有明确的你需要的信息指标）节省来回节省，并在你完全映射和理解域之前避免过度工程化的大爆炸解决方案。

<!-- English original
<a id="ref-provide_self_service_methods"></a>
-->

<a id="ref-provide_self_service_methods"></a>

<!-- English original
<a id="sec-16"></a>
-->

<a id="sec-16"></a>

<!-- English original
### Provide Self-Service Methods
-->

### 提供自助服务

<!-- English original
Once you’ve defined your service offering via a typed interface (see [“Start with Human-Backed Interfaces”](#ref-start_with_human_backed_interfaces)), move to providing self-service methods for users. <a id="ref-idm140087957434144"></a><a id="ref-idm140087957436432"></a>You can provide a web form, binary or script, API, or even just documentation that tells users how to issue pull requests to your service’s configuration files. For example, rather than asking engineers to file a ticket to provision a new virtual machine for their development work, give them a simple web form or script that triggers the provisioning. Allow the script to gracefully degrade to a ticket for specialized requests or if a failure occurs.<sup><a id="ref-ch06fn4-marker"></a>[4](#ref-ch06fn4)</sup> Human-backed interfaces are a good start in the war against toil, but service owners should always aim to make their offerings self-service where possible.
-->

一旦你通过类型化接口定义了服务产品（请参阅 [“以人工界面开始”](#ref-start_with_human_backed_interfaces)），请转到为用户提供自助服务方法。<a id="ref-idm140087957434144"></a><a id="ref-idm140087957436432"></a>你可以提供 Web 表单、二进制或脚本、API，甚至只是告诉用户如何向服务的配置文件发出拉取请求的文档。例如，与其要求工程师提交工单以为其开发工作提供新的虚拟机，不如给他们一个简单的 Web 表单或脚本来触发配置。允许脚本优雅地降级为特殊请求或发生故障时的工单。<sup><a id="ref-ch06fn4-marker"></a>[4](#ref-ch06fn4)</sup> 人工支持的界面是对抗琐碎事务的良好开端，但服务所有者应始终致力于在可能的情况下使其产品自助服务。

<!-- English original
<a id="ref-get_support_from_management_and_colleague"></a>
-->

<a id="ref-get_support_from_management_and_colleague"></a>

<!-- English original
<a id="sec-17"></a>
-->

<a id="sec-17"></a>

<!-- English original
### Get Support from Management and Colleagues
-->

### 争取管理层和同事的支持

<!-- English original
In the short term, toil reduction projects reduce the staff available to address feature requests, performance improvements, and other operational tasks.<a id="ref-idm140087957430800"></a> But if the toil reduction is successful, in the long term the team will be healthier and happier, and have more time for engineering improvements.
-->

在短期内，琐碎事务削减项目减少了可用于处理功能请求、性能改进和其他运营任务的员工。<a id="ref-idm140087957430800"></a> 但如果琐碎事务的减少成功，从长远来看，团队将更健康、更快乐，并且有更多的时间进行工程改进。

<!-- English original
It is important for everyone in the organization to agree that toil reduction is a worthwhile goal. Manager support is crucial in defending staff from new demands. Use objective metrics about toil to make the case for pushback.
-->

组织中的每个人都必须同意削减琐碎事务是一个有价值的目标，这一点很重要。经理的支持对于保护员工免受新的需求至关重要。使用有关琐碎事务的客观指标来证明推迟。

<!-- English original
<a id="ref-promote_toil_reduction_as_a_feature"></a>
-->

<a id="ref-promote_toil_reduction_as_a_feature"></a>

<!-- English original
<a id="sec-18"></a>
-->

<a id="sec-18"></a>

<!-- English original
### Promote Toil Reduction as a Feature
-->

### 把减少琐碎事务作为一项功能来推广

<!-- English original
To create strong business cases for toil reduction,<a id="ref-idm140087957421680"></a> look for opportunities to couple your strategy with other desirable features or business goals. If a complementary goal—for example, security, scalability, or reliability—is compelling to your customers, they’ll be more willing to give up their current toil-generating systems for shiny new ones that aren’t as toil intentive. Then, reducing toil is just a nice side effect of helping users!
-->

为了创建强有力的商业案例以减少琐碎事务，<a id="ref-idm140087957421680"></a> 寻找机会将你的战略与其他理想的功能或业务目标结合起来。如果一个互补的目标（例如，安全性、可扩展性或可靠性）对你的客户有吸引力，他们将更愿意放弃他们当前的琐碎事务生成系统，用于那些没有像琐碎事务那样有意向的闪亮的新系统。然后，减少琐碎事务只是帮助用户的一个很好的副作用！

<!-- English original
<a id="ref-start_small_and_then_improve"></a>
-->

<a id="ref-start_small_and_then_improve"></a>

<!-- English original
<a id="sec-19"></a>
-->

<a id="sec-19"></a>

<!-- English original
### Start Small and Then Improve
-->

### 从小处着手，逐步改进

<!-- English original
Don’t try to design the perfect system that eliminates all toil.<a id="ref-idm140087957417600"></a> Automate a few high-priority items first, and then improve your solution using the time you gained by eliminating that toil, applying the lessons learned along the way. Pick clear metrics such as MTTR (Mean Time to Repair) to measure your success.
-->

不要试图设计一个消除所有琐碎事务的完美系统。<a id="ref-idm140087957417600"></a> 首先自动化一些高优先级的项目，然后利用你通过消除琐碎事务获得的时间来改进你的解决方案，应用沿途中学到的经验教训。选择清晰的指标，例如 MTTR（平均修复时间）以衡量你的成功。

<!-- English original
<a id="ref-increase_uniformity"></a>
-->

<a id="ref-increase_uniformity"></a>

<!-- English original
<a id="sec-20"></a>
-->

<a id="sec-20"></a>

<!-- English original
### Increase Uniformity
-->

### 提高一致性

<!-- English original
At scale, a diverse production environment becomes exponentially harder to manage. <a id="ref-idm140087957414080"></a><a id="ref-idm140087957414496"></a><a id="ref-idm140087957411120"></a>Special devices require time-consuming and error-prone ongoing management and incident response. <a id="ref-idm140087957407664"></a><a id="ref-idm140087957408944"></a>You can use the “pets versus cattle” approach<sup><a id="ref-ch06fn5-marker"></a>[5](#ref-ch06fn5)</sup> to add redundancy and enforce consistency in your environment. Choosing what to consider cattle depends on the needs and scale of an organization. It may be reasonable to evaluate network links, switches, machines, racks of machines, or even entire clusters as interchangeable units.
-->

在规模上，多样化的生产环境变得越来越难以管理。<a id="ref-idm140087957414080"></a><a id="ref-idm140087957414496"></a><a id="ref-idm140087957411120"></a>特殊设备需要耗时且容易出错的持续管理和事件响应。<a id="ref-idm140087957407664"></a><a id="ref-idm140087957408944"></a>你可以使用“宠物与牛”的方法<sup><a id="ref-ch06fn5-marker"></a>[5](#ref-ch06fn5)</sup> 来增加冗余并在你的环境中强化一致性。选择考虑什么牛取决于组织的需求和规模。将网络链路、交换机、机器、机器机架，甚至整个集群评估为可互换的单元可能是合理的。

<!-- English original
Shifting devices to a cattle philosophy may have a high initial cost, but can reduce the cost of maintenance, disaster recovery, and resource utilization in the medium to long term. Equipping multiple devices with the same interface implies that they have consistent configuration, are interchangeable, and require less maintenance. A consistent interface (to divert traffic, restore traffic, perform a shutdown, etc.) for a variety of devices allows for more flexible and scalable automation.
-->

将设备转移到牛的理念可能具有较高的初始成本，但可以降低中长期维护、灾难恢复和资源利用的成本。配备相同接口的多个设备意味着它们具有一致的配置、可互换且需要较少的维护。一致的接口（用于转移流量、恢复流量、执行关机等）各种设备允许更灵活和可扩展的自动化。

<!-- English original
Google aligns business incentives to encourage engineering teams to unify across our ever-evolving toolkit of internal technologies and tools. Teams are free to choose their own approaches, but they have to own the toil generated by unsupported tools or legacy systems.
-->

Google 调整了业务激励措施，鼓励工程团队在我们不断发展的内部技术和工具工具包中统一。团队可以自由选择自己的方法，但他们必须拥有由不受支持的工具或遗留系统生成的琐碎事务。

<!-- English original
<a id="ref-assess_risk_within_automation"></a>
-->

<a id="ref-assess_risk_within_automation"></a>

<!-- English original
<a id="sec-21"></a>
-->

<a id="sec-21"></a>

<!-- English original
### Assess Risk Within Automation
-->

### 评估自动化风险

<!-- English original
Automation can save countless hours in human labor, but in the wrong circumstances, it can also trigger outages.<a id="ref-idm140087957397936"></a><a id="ref-idm140087957396384"></a> In general, defensive software is always a good idea; when automation wields admin-level powers, defensive software is crucial. Every action should be assessed for its safety before execution. This includes changes that might reduce serving capacity or redundancy. When you’re implementing automation, we recommend the following practices:
-->

自动化可以节省无数人的劳动时间，但在错误的情况下，它也可以引发中断。<a id="ref-idm140087957397936"></a><a id="ref-idm140087957396384"></a> 一般来说，防御软件总是一个好主意；当自动化运用管理层的权力时，防御性软件至关重要。在执行之前，应评估每个行动的安全性。这包括可能减少服务容量或冗余的更改。在实现自动化时，我们建议采用以下实践：

<!-- English original
- Handle user input defensively, even if that input is flowing from upstream systems—that is, be sure to validate the input carefully in context.
- Build in safeguards that are equivalent to the types of indirect alerts that a human operator might receive. Safeguards might be as simple as command timeouts, or might be more sophisticated checks of current system metrics or the number of current outages. For this reason, monitoring, alerting, and instrumentation systems should be consumable by both machine and human operators.
- Be aware that even read operations, naively implemented, can spike device load and trigger outages. As automation scales, these safety checks can eventually dominate workload.
- Minimize the impact of outages caused by incomplete safety checks of automation. Automation should default to human operators if it runs into an unsafe condition.
-->

- 防御性地处理用户输入，即使该输入来自上游系统——也就是说，请务必在上下文中仔细验证输入。
- 内置与人工操作员可能收到的间接告警类型的安全措施。保护措施可能与命令超时一样简单，或者可能是对当前系统指标或当前中断数量的更复杂的检查。为此，机器和人工操作者都应消耗监控、告警和仪表系统。
- 请注意，即使是天真地实现的读取操作，也可能导致设备负载和触发中断。随着自动化的扩展，这些安全检查最终可以主导工作负载。
- 尽量减轻自动化安全检查不完整所引发的服务中断造成的影响。遇到不安全的情况时，自动化系统应默认交由人工接管。

<!-- English original
<a id="ref-automate_toil_response"></a>
-->

<a id="ref-automate_toil_response"></a>

<!-- English original
<a id="sec-22"></a>
-->

<a id="sec-22"></a>

<!-- English original
### Automate Toil Response
-->

### 自动处理琐碎事务

<!-- English original
Once you identify a piece of toil as automatable, it’s worthwhile to consider how to best mirror the human workflow in software.<a id="ref-idm140087957400592"></a><a id="ref-idm140087957390016"></a> You rarely want to literally transcribe a human workflow into a machine workflow. Also note that automation shouldn’t eliminate human understanding of what’s going wrong.
-->

一旦你将琐碎事务确定为可自动化的，就值得考虑如何在软件中最好地反映人工流程。<a id="ref-idm140087957400592"></a><a id="ref-idm140087957390016"></a> 你很少希望将人工工作流转录到机器工作流中。还要注意，自动化不应该消除人类对问题的理解。

<!-- English original
Once your process is thoroughly documented, try to break down the manual work into components that can be implemented separately and used to create a composable software library that other automation projects can reuse later. As the upcoming datacenter repair case study illustrates, automation often provides the opportunity to reevaluate and simplify human workflows.
-->

一旦你的流程被彻底记录下来，请尝试将手动工作分解为可以单独实施的组件，并用于创建其他自动化项目以后可以重复使用的可组合软件库。正如即将到来的数据中心修复案例研究所说明的那样，自动化通常提供了重新评估和简化人工工作流程的机会。

<!-- English original
<a id="ref-use_open_source_and_third_party_tools"></a>
-->

<a id="ref-use_open_source_and_third_party_tools"></a>

<!-- English original
<a id="sec-23"></a>
-->

<a id="sec-23"></a>

<!-- English original
### Use Open Source and Third-Party Tools
-->

### 使用开源工具和第三方工具

<!-- English original
Sometimes you don’t have to do all of the work to reduce toil yourself. <a id="ref-idm140087957383232"></a><a id="ref-idm140087957383488"></a>Many efforts like one-off migrations may not justify building their own bespoke tooling, but you’re probably not the first organization to tread this path. Look for opportunities to use or extend third-party or open source libraries to reduce development costs, or at least to help you transition to partial automation.
-->

有时你不必做所有的工作来减少自己的工作。<a id="ref-idm140087957383232"></a><a id="ref-idm140087957383488"></a>许多像一次性迁移这样的努力可能无法证明构建自己的定制工具是合理的，但你可能不是第一个走这条路的组织。寻找使用或扩展第三方或开源库以降低开发成本的机会，或者至少帮助你过渡到部分自动化。

<!-- English original
<a id="ref-use_feedback_to_improve"></a>
-->

<a id="ref-use_feedback_to_improve"></a>

<!-- English original
<a id="sec-24"></a>
-->

<a id="sec-24"></a>

<!-- English original
### Use Feedback to Improve
-->

### 根据反馈改进

<!-- English original
It’s important to actively seek feedback from other people who interact with your tools, workflows, and automation.<a id="ref-idm140087957379264"></a><a id="ref-idm140087957377280"></a> Your users will make different assumptions about your tools depending on their understanding of the underlying systems. The less familiar your users are with these systems, the more important it is to actively seek feedback from users. Leverage surveys, user experience (UX) studies, and other mechanisms to understand how your tools are used, and integrate this feedback to produce more effective automation in the future.
-->

积极寻求与你的工具、工作流程和自动化交互的其他人的反馈非常重要。<a id="ref-idm140087957379264"></a><a id="ref-idm140087957377280"></a> 你的用户将根据他们对底层系统的理解对你的工具做出不同的假设。你的用户对这些系统的熟悉程度越低，积极寻求用户的反馈就越重要。利用调查、用户体验（UX） 研究和其他机制来了解你的工具是如何使用的，并集成此反馈以在未来产生更有效的自动化。

<!-- English original
Human input is only one dimension of feedback you should consider.<a id="ref-idm140087957374032"></a><a id="ref-idm140087957374528"></a> Also measure the effectiveness of automated tasks according to metrics like latency, error rate, rework rate, and human time saved (across all groups involved in the process). Ideally, find high-level measures you can compare before and after any automation or toil reduction efforts.
-->

人工输入只是你应该考虑的反馈的一维。<a id="ref-idm140087957374032"></a><a id="ref-idm140087957374528"></a> 还要根据延迟、错误率、返工率和节省的人工时间（在整个过程中涉及的所有组中）来衡量自动化任务的有效性。理想情况下，找到你可以在任何自动化或减肥工作之前和之后比较的高级措施。

<!-- English original
> <a id="ref-legacy_systems"></a>
>
> **Legacy Systems**
>
> Most engineers with SRE-like responsibilities have encountered at least one legacy system in their work.<a id="ref-idm140087957371664"></a><a id="ref-idm140087957370032"></a> These older systems often introduce problems with respect to user experience, security, reliability, or scalability. They tend to operate like a magical black box in that they “mostly work,” but few people understand how they work. They’re scary and expensive to modify, and keeping them running often requires a good deal of toilsome operational ritual.
>
> The journey away from a legacy system usually follows this path:
>
> 1. <strong>Avoidance:</strong> There are many reasons to not tackle this problem head on: you may not have the resources to replace this system. You judge the cost and risk to your business as not worth the cost of a replacement. There may not be any substantially better solutions commercially available. Avoidance is effectively choosing to accept technical debt and to move away from SRE principles and toward system administration.
> 2. <strong>Encapsulation/augmentation:</strong> You can bring SREs on board to build a shell of abstracted APIs, automation, configuration management, monitoring, and testing around these legacy systems that will offload work from SAs. The legacy system remains brittle to change, but now you can at least reliably identify misbehavior and roll back when appropriate. This tactic is still avoidance, but is a bit like refinancing high-interest technical debt into low-interest technical debt. It’s usually a stopgap measure to prepare for an incremental replacement.
> 3. <strong>Replacement/refactoring:</strong> Replacing a legacy system can require a vast amount of determination, patience, communication, and documentation. It’s best undertaken incrementally. One approach is to define a common interface that sits in front of and abstracts a legacy system. This strategy helps you [slowly and safely migrate users to alternatives](http://bit.ly/2HbyKbw) using release engineering techniques like canarying or blue-green deployments. Often, the “specification” of a legacy system is really defined only by its historical usage, so it’s helpful to build production-sized data sets of historical expected inputs and outputs to build confidence that new systems aren’t diverging from expected behavior (or are diverging in an expected way).
> 4. <strong>Retirement/custodial ownership:</strong> Eventually the majority of customers or functionality is migrated to one or more alternatives. To align business incentives, stragglers who haven’t migrated can assume custodial ownership of remnants of the legacy system.<a id="ref-idm140087957364848"></a>
-->

> <a id="ref-legacy_systems"></a>
>
> **遗留系统**
>
> 大多数具有类似 SRE 职责的工程师在他们的工作中至少遇到了一种遗留系统。<a id="ref-idm140087957371664"></a><a id="ref-idm140087957370032"></a> 这些较旧的系统通常会在用户体验、安全性、可靠性或可扩展性方面引入问题。它们倾向于像一个神奇的黑匣子一样运作，因为它们“主要工作”，但很少有人了解它们的工作方式。它们很可怕，而且修改起来很昂贵，而且保持它们运行通常需要大量的琐碎事务操作仪式。
>
> 远离传统系统的旅程通常遵循这条道路：
>
> 1. <strong>回避：</strong> 有很多理由不解决这个问题：你可能没有资源来更换这个系统。你判断你的业务的成本和风险不值得更换。市面上可能没有任何更好的解决方案。回避实际上是选择接受技术债务并摆脱 SRE 原则，转向系统管理。
> 2. <strong>封装/增强：</strong> 你可以将 SRE 带入 SRE，围绕这些将从 SAS 卸载工作的遗留系统构建抽象 API、自动化、配置管理、监控和测试。遗留系统仍然脆弱，但现在你至少可以可靠地识别不当行为并在适当时回滚。这种策略仍然是回避，但有点像将高息技术债务再融资为低息技术债务。这通常是准备增量更换的权宜之计。
> 3. <strong>更换/重构：</strong> 更换遗留系统可能需要大量的决心、耐心、沟通和文档。最好是逐步进行的。一种方法是定义一个位于前面并抽象旧系统的通用接口。此策略可以帮助你 [使用金丝雀部署或蓝绿色部署等版本工程技术缓慢且安全地将用户迁移到备选方案](http://bit.ly/2HbyKbw)。通常，遗留系统的“规格”实际上仅由其历史用法来定义，因此构建具有历史预期输入和输出的生产大小的数据集以建立新系统不会偏离预期行为（或以预期方式分歧）的信心是有帮助的。
> 4. <strong>退休/保管所有权：</strong> 最终，大多数客户或功能被迁移到一种或多种替代方案。为了调整业务激励，尚未迁移的落后者可以承担遗留系统遗留物的保管所有权。<a id="ref-idm140087957364848"></a>

<!-- English original
<a id="ref-case_studies"></a>
-->

<a id="ref-case_studies"></a>

<!-- English original
<a id="sec-25"></a>
-->

<a id="sec-25"></a>

<!-- English original
## Case Studies
-->

## 案例研究

<!-- English original
The following case studies illustrate the strategies for toil reduction just discussed. Each story describes an important area of Google’s infrastructure that reached a point at which it could no longer scale sublinearly with human effort; over time, an increasing number of engineer hours resulted in smaller returns on that investment. Much of that effort you’ll now recognize as toil. For each case study, we detail how the engineers identified, assessed, and mitigated that toil. We also discuss the results and the lessons we learned along the way.
-->

以下案例研究说明了刚才讨论的琐碎事务减少策略。每个故事都描述了 Google 基础设施的一个重要领域，该领域达到了它不能再与人力一起进行亚线性扩展的地步；随着时间的推移，越来越多的工程师工时导致该投资的回报较小。你现在将认识到的大部分努力为琐碎事务。对于每个案例研究，我们都详细介绍了工程师如何识别、评估和减轻琐碎事务的情况。我们还讨论了我们在此过程中学到的结果和经验教训。

<!-- English original
In the first case study, Google’s datacenter networking had a scaling problem: we had a massive number of Google-designed components and links to monitor, mitigate, and repair. We needed a strategy to minimize the toilsome nature of this work for datacenter technicians.
-->

第一个案例涉及 Google 数据中心网络面临的规模问题。我们需要监控大量由 Google 自行设计的组件和链路，出故障时还要止血和修复。我们要想办法尽量减少数据中心技术人员在这些工作中承担的琐碎事务。

<!-- English original
The second case study focuses on a team running their own “outlier” specialized hardware to support toil-intensive business processes that had become deeply entrenched within Google. This case study illustrates benefits of reevaluating and replacing operationally expensive business processes. It demonstrates that with a little persistence and perseverance, it’s possible to move to alternatives even when constrained by the institutional inertia of a large organization.
-->

第二个案例研究的重点是一个团队运行他们自己的“离群值”专用硬件，以支持在 Google 中根深蒂固的琐碎事务密集型业务流程。本案例研究说明了重新评估和更换运营成本高昂的业务流程的好处。它表明，只要有一点毅力和毅力，即使受到大型组织的制度惯性的限制，也有可能转向替代方案。

<!-- English original
Taken together, these case studies provide a concrete example of each toil reduction strategy covered earlier. Each case study begins with a list of relevant toil reduction strategies.
-->

总之，这些案例研究为前面介绍的每种琐碎事务减少策略提供了一个具体的例子。每个案例研究都从一份相关的琐碎事务减少策略开始。

<!-- English original
<a id="ref-case_study_1_reducing_toil_in_the_datacen"></a>
-->

<a id="ref-case_study_1_reducing_toil_in_the_datacen"></a>

<!-- English original
<a id="sec-26"></a>
-->

<a id="sec-26"></a>

<!-- English original
## Case Study 1: Reducing Toil in the Datacenter with Automation
-->

## 案例一：通过自动化减少数据中心的琐碎事务

<!-- English original
> **Note**
>
> Toil reduction <a id="ref-ix_toilcase1"></a>strategies<a id="ref-ix_autocase"></a> highlighted <a id="ref-ix_dactrcase"></a>in Case Study 1:
>
> - Engineer toil out of the system
> - Start small and then improve
> - Increase uniformity
> - Use SLOs to reduce toil
> - Assess risk within automation
> - Use feedback to improve
> - Automate toil response
-->

> **注意**
>
> 琐碎事务减少 <a id="ref-ix_toilcase1"></a>战略 <a id="ref-ix_autocase"></a> 在案例研究 1 中突出了 <a id="ref-ix_dactrcase"></a>：
>
> - 用工程手段消除系统中的琐碎事务
> - 从小处着手，然后改进
> - 增加统一性
> - 使用 SLO 减少琐碎事务
> - 评估自动化中的风险
> - 使用反馈改进
> - 自动化琐碎事务响应

<!-- English original
<a id="ref-background"></a>
-->

<a id="ref-background"></a>

<!-- English original
<a id="sec-27"></a>
-->

<a id="sec-27"></a>

<!-- English original
### Background
-->

### 背景

<!-- English original
This case study takes place in Google’s datacenters. <a id="ref-ix_toilcase1bkg"></a>Similar to all datacenters, Google’s machines are connected to switches, which are connected to routers. Traffic flows in and out from these routers via links that in turn connect to other routers on the internet. As Google’s requirements for handling internet traffic grew, the number of machines required to serve that traffic increased dramatically. Our datacenters grew in scope and complexity as we figured out how to serve a large amount of traffic efficiently and economically. This growth changed the nature of datacenter manual repairs from occasional and interesting to frequent and rote—two signals of toil.
-->

本案例研究发生在 Google 的数据中心。<a id="ref-ix_toilcase1bkg"></a>与所有数据中心类似，Google 的机器连接到交换机，这些交换机连接到路由器。流量通过链接从这些路由器流入和流出，这些链路又连接到互联网上的其他路由器。随着 Google 处理互联网流量的要求越来越高，为这些流量提供服务所需的机器数量急剧增加。随着我们想出如何高效且经济地为大量流量提供服务，我们的数据中心的范围和复杂性都在增长。这种增长将数据中心手动维修的性质从偶尔和有趣的方式改变为频繁和死记硬背——琐碎事务的两个信号。

<!-- English original
When Google first began running its own datacenters, each datacenter’s network topology featured a small number of network devices that managed traffic to a large number of machines. A single network device failure could significantly impact network performance, but a relatively small team of engineers could handle troubleshooting the small number of devices. At this early stage, engineers debugged problems and shifted traffic away from failed components manually.
-->

当 Google 第一次开始运行自己的数据中心时，每个数据中心的网络拓扑都具有少数网络设备，这些设备可以管理大量机器的流量。单个网络设备故障可能会显着影响网络性能，但相对较小的工程师团队可以处理少量设备的故障排查。在这个早期阶段，工程师调试了问题，并手动将流量从故障组件转移了出去。

<!-- English original
Our next-generation datacenter had significantly more machines and<a id="ref-idm140087957321728"></a> introduced [software-defined networking (SDN) with a folded Clos topology](https://sreworkbook.page.link/B4tU), which greatly increased <a id="ref-idm140087957331376"></a>the number of switches. [Figure 6-2](#ref-small_clos_networkcomma_which_supports_48) shows the complexity of traffic flow for a small datacenter Clos switch network. This proportionately larger number of devices meant that a larger number of components could now fail. While each individual failure had less impact on network performance than before, the sheer volume of issues began to overwhelm the engineering staff.
-->

我们的下一代数据中心有更多的机器，<a id="ref-idm140087957321728"></a> 引入了 [软件定义的网络（SDN），具有折叠的 CLOS 拓扑](https://sreworkbook.page.link/B4tU)，大大增加了 <a id="ref-idm140087957331376"></a> 交换机的数量。[图 6-2](#ref-small_clos_networkcomma_which_supports_48) 显示了小型数据中心 CLOS 交换机网络的流量复杂性。这种比例较多的设备意味着现在更多的组件可能会发生故障。虽然每个故障对网络性能的影响都比以前少，但大量的问题开始压倒工程人员。

<!-- English original
In addition to introducing a heavy load of new problems to debug, the complex layout was confusing to technicians: Which exact links needed to be checked? Which line card<sup><a id="ref-ch06fn6-marker"></a>[6](#ref-ch06fn6)</sup> did they need to replace? What was a Stage 2 switch, versus a Stage 1 or Stage 3 switch? Would shutting down a switch create problems for users?
-->

除了引入大量新问题来调试之外，复杂的布局让技术人员感到困惑：需要检查哪些确切的链接？他们需要更换哪个线卡<sup><a id="ref-ch06fn6-marker"></a>[6](#ref-ch06fn6)</sup>？与第 1 阶段或第 3 阶段交换机相比，什么是第 2 阶段开关？关闭交换机会给用户带来问题吗？

<!-- English original
<a id="ref-small_clos_networkcomma_which_supports_48"></a>
-->

<a id="ref-small_clos_networkcomma_which_supports_48"></a>

<!-- English original
![A small Clos network, which supports 480 machines attached below Stage 1](assets/tsrw_0602.png)
-->

![一个小型 CLOS 网络，支持在第 1 阶段下连接的 480 台机器](assets/tsrw_0602.png)

<!-- English original
<em>Figure 6-2. A small Clos network, which supports 480 machines attached below Stage 1</em>
-->

<em>图 6-2　一个小型 CLOS 网络，支持在第 1 阶段下连接的 480 台机器</em>

<!-- English original
Repairing failed datacenter line cards was one obvious growing work backlog, so we targeted this task as our first stage of creating datacenter network repair automation. This case study describes how we introduced repair automation for our first generation of line cards (named Saturn). We then discuss the improvements we introduced with the next generation of line cards for Jupiter fabrics.
-->

修复失败的数据中心线卡是一种明显不断增长的工作积压，因此我们将此任务作为创建数据中心网络修复自动化的第一阶段。本案例研究描述了我们如何为我们的第一代线卡（名为 Saturn）引入维修自动化。然后，我们讨论了我们为 Jupiter 织物的下一代线卡引入的改进。

<!-- English original
As shown in [Figure 6-3](#ref-datacenter_left_parenthesissaturnright_pa), before the automation project, each fix in the datacenter line-card repair workflow<a id="ref-idm140087957325616"></a> required an engineer to do the following:
-->

如[图 6-3](#ref-datacenter_left_parenthesissaturnright_pa)所示，在自动化项目之前，数据中心线卡修复工作流程<a id="ref-idm140087957325616"></a>中的每个修复都需要工程师执行以下操作：

<!-- English original
1. Check that it was safe to move traffic from the affected switch.
2. Shift traffic away from the failed device (a “drain” operation).
3. Perform a reboot or repair (such as replacing a line card).
4. Shift traffic back to the device (an “undrain” operation).
-->

1. 检查从受影响的交换机移动流量是否安全。
2. 将流量从故障设备上移走（drain）。
3. 执行重新启动或修复（例如更换线卡）。
4. 将流量切回这台设备（undrain）。

<!-- English original
This unvarying and repetitive work of draining, undraining, and repairing devices is a textbook example of toil. The repetitive nature of the work introduced problems of its own—for example, engineers might multitask by working on a line card while also debugging more challenging problems. As a result, the distracted engineer might accidentally introduce an unconfigured switch back to the network.
-->

移走流量、维修设备、恢复流量，这一成不变、反复执行的流程是琐碎事务的典型例子。重复劳动本身还会带来新的问题。例如，工程师可能一边处理线卡故障，一边排查更棘手的问题。一旦分心，就可能不小心把尚未配置好的交换机接回网络。

<!-- English original
<a id="ref-datacenter_left_parenthesissaturnright_pa"></a>
-->

<a id="ref-datacenter_left_parenthesissaturnright_pa"></a>

<!-- English original
![Datacenter (Saturn) line-card repair workflow before automation: all steps require manual work](assets/tsrw_0603.png)
-->

![自动化前的数据中心（Saturn）线卡修复工作流程：所有步骤都需要手动工作](assets/tsrw_0603.png)

<!-- English original
<em>Figure 6-3. Datacenter (Saturn) line-card repair workflow before automation: all steps require manual work</em>
-->

<em>图 6-3　自动化前的数据中心（Saturn）线卡修复工作流程：所有步骤都需要手动工作</em>

<!-- English original
<a id="ref-problem_statement"></a>
-->

<a id="ref-problem_statement"></a>

<!-- English original
<a id="sec-28"></a>
-->

<a id="sec-28"></a>

<!-- English original
### Problem Statement
-->

### 问题描述

<!-- English original
The datacenter repairs problem<a id="ref-idm140087957309408"></a> space had <a id="ref-idm140087957307744"></a>the following dimensions:
-->

数据中心修复问题<a id="ref-idm140087957309408"></a> 空间具有<a id="ref-idm140087957307744"></a>以下维度：

<!-- English original
- We couldn’t grow the team fast enough to keep up with the volume of failures, and we couldn’t fix problems fast enough to prevent negative impact to the fabric.
- Performing the same steps repeatedly and frequently introduced too many human errors.
- Not all line-card failures had the same impact. We didn’t have a way to prioritize more serious failures.
- Some failures were transient. We wanted the option to restart the line card or reinstall the switch as a first pass at repair. Ideally, we could then programmatically capture the problem if it happened again and flag the device for replacement.
- The new topology required us to manually assess the risk of isolating capacity before we could take action. Every manual risk assessment was an opportunity for human error that could result in an outage. Engineers and technicians on the floor didn’t have a good way to gauge how many devices and links would be impacted by their planned repair.
-->

- 我们无法以足够快的速度发展团队来跟上故障的数量，而且我们无法以足够快的速度解决问题以防止对结构的负面影响。
- 重复执行相同的步骤并经常引入过多的人为错误。
- 并非所有线卡故障都有相同的影响。我们没有办法优先考虑更严重的失败。
- 一些故障是暂时的。我们希望选择重新启动线卡或重新安装交换机作为维修时的第一次通过。理想情况下，如果再次发生问题，我们可以以编程方式捕获问题并标记设备进行更换。
- 新的拓扑结构要求我们在采取行动之前手动评估隔离能力的风险。每次人工风险评估都是人为错误的机会，可能导致中断。地板上的工程师和技术人员没有很好的方法来衡量有多少设备和链接会受到他们计划维修的影响。

<!-- English original
<a id="ref-what_we_decided_to_do"></a>
-->

<a id="ref-what_we_decided_to_do"></a>

<!-- English original
<a id="sec-29"></a>
-->

<a id="sec-29"></a>

<!-- English original
### What We Decided to Do
-->

### 我们的方案

<!-- English original
Instead of assigning every issue to an engineer for risk assessment, drain, undrain, and validation,<a id="ref-idm140087957297328"></a> we decided to create a framework for automation that, when coupled with an on-site technician where appropriate, could support these operations programmatically.
-->

过去每个问题都要交给工程师，由他们评估风险、移走流量、恢复流量并验证结果。<a id="ref-idm140087957297328"></a>我们决定搭建一套自动化框架，用程序执行这些操作，必要时再请现场技术人员配合。

<!-- English original
<a id="ref-design_first_effort_saturn_line_card_repa"></a>
-->

<a id="ref-design_first_effort_saturn_line_card_repa"></a>

<!-- English original
<a id="sec-30"></a>
-->

<a id="sec-30"></a>

<!-- English original
### Design First Effort: Saturn Line-Card Repair
-->

### 第一版设计：维修 Saturn 线卡

<!-- English original
Our high-level goal was to build a system that would respond to problems <a id="ref-idm140087957289184"></a><a id="ref-idm140087957290432"></a>detected on network devices, rather than relying on an engineer to triage and fix these problems. Instead of sending a “line card down” alert to an engineer, we wrote the software to request a drain (to remove traffic) and create a case for a technician. The new system had a few notable features:
-->

我们的总体目标是构建一套系统，让它自行应对网络设备上<a id="ref-idm140087957289184"></a><a id="ref-idm140087957290432"></a>检测到的问题，免去工程师逐一分诊和修复的工作。以线卡下线为例，软件会直接请求移走流量，并为技术人员创建工单，省去了向工程师发告警的步骤。新系统有几个值得一提的特点。

<!-- English original
- We leveraged existing tools where possible. As shown in [Figure 6-3](#ref-datacenter_left_parenthesissaturnright_pa), our alerting could already detect problems on the fabric line cards; we repurposed that alerting to trigger an automated repair. The new workflow also repurposed our ticketing system to support network repairs.
- We built in automated risk assessment to prevent accidental isolation of devices during a drain and to trigger safety mechanisms where required. This eliminated a huge source of human errors.
- We adopted a strike policy that was tracked by software: the first failure (or strike) only rebooted the card and reinstalled the software. A second failure triggered card replacement and full return to the vendor.
-->

- 我们尽可能利用现有工具。如 [图 6-3](#ref-datacenter_left_parenthesissaturnright_pa) 所示，我们的告警已经可以检测到织物线卡上的问题；我们重新使用该告警以触发自动维修。新的工作流程还重新调整了我们的工单系统以支持网络维修。
- 我们内置了自动风险评估功能，防止在移走流量时意外造成设备隔离，并在必要时触发安全机制。这消除了一大类人为失误。
- 我们采用了软件跟踪的罢工政策：第一次故障（或罢工）仅重新启动卡并重新安装了软件。第二次故障触发了卡更换并完全退回给供应商。

<!-- English original
<a id="ref-implementation"></a>
-->

<a id="ref-implementation"></a>

<!-- English original
<a id="sec-31"></a>
-->

<a id="sec-31"></a>

<!-- English original
### Implementation
-->

### 实现

<!-- English original
The new <a id="ref-idm140087957284528"></a>automated <a id="ref-idm140087957278192"></a>workflow (shown in [Figure 6-4](#ref-saturn_line_card_repair_workflow_with_aut)) proceeded as follows:
-->

新的<a id="ref-idm140087957284528"></a>自动化<a id="ref-idm140087957278192"></a>工作流（显示在[图 6-4](#ref-saturn_line_card_repair_workflow_with_aut)) 进行如下操作：

<!-- English original
1. The problematic line card is detected and a symptom is added to a specific component in the database.
2. The repair service picks up the problem and enables repairs on the switch. The service performs a risk assessment to confirm that no capacity will be isolated by the operation, and then:

   1. Drains traffic from the entire switch.
   2. Shuts down the line card.
   3. If this is a first failure, reboots the card and undrains the switch, restoring service to the switch. At this point, the workflow is complete.
   4. If this is the second failure, the workflow proceeds to step 3.
3. The workflow manager detects the new case and sends it to a pool of repair cases for a technician to claim.
4. The technician claims the case, sees a red “stop” in the UI (indicating that the switch needs to be drained before repairs are started), and executes the repair in three steps:

   1. Initiates the chassis drain via a “Prep component” button in the technician UI.
   2. Waits for the red “stop” to clear, indicating that the drain is complete and the case is actionable.
   3. Replaces the card and closes the case.
5. The automated repair system brings the line card up again. After a pause to give the card time to initialize, the workflow manager triggers an operation to restore traffic to the switch and close the repair case.
-->

1. 检测到有问题的线卡，并将症状添加到数据库中的特定组件。
2. 维修服务解决了问题并允许对交换机进行维修。该服务执行风险评估，以确认操作不会被隔离，然后：

   1. 移走整台交换机上的流量。
   2. 关闭线卡。
   3. 如果这是线卡首次出现故障，就重启线卡，再把流量切回交换机，恢复服务。至此，流程结束。
   4. 如果这是第二次失败，则工作流程继续到第 3 步。
3. 工作流管理器检测到新案例并将其发送到维修案例池中供技术人员索赔。
4. 技术人员领取工单后，会在界面上看到红色的“停止”标志，表示维修前必须先移走交换机上的流量。维修分三步进行。

   1. 点击技术人员界面中的“准备组件”（Prep component）按钮，开始移走整个机箱上的流量。
   2. 等待红色的“停止”标志消失。此时流量已全部移走，可以着手处理工单。
   3. 更换卡并关闭外壳。
5. 自动维修系统重新启动线卡。等待一段时间让线卡完成初始化后，工作流管理器会触发后续操作，把流量切回交换机并关闭维修工单。

<!-- English original
<a id="ref-saturn_line_card_repair_workflow_with_aut"></a>
-->

<a id="ref-saturn_line_card_repair_workflow_with_aut"></a>

<!-- English original
![Saturn line-card repair workflow with automation: manual work required only to push a button and replace the line card.](assets/tsrw_0604.png)
-->

![Saturn Line-Card 修复工作流程与自动化：只需按下按钮并更换线卡即可进行手动工作。](assets/tsrw_0604.png)

<!-- English original
<em>Figure 6-4. Saturn line-card repair workflow with automation: manual work required only to push a button and replace the line card</em>
-->

<em>图 6-4　Saturn Line-Card 维修工作流程与自动化：只需按下按钮并更换线卡即可进行手动工作</em>

<!-- English original
The new system freed the engineering team from a large volume of toilsome work, giving them more time to pursue productive projects<a id="ref-idm140087957257408"></a> elsewhere: working on Jupiter, the next-generation <a id="ref-idm140087957256560"></a>Clos topology.
-->

新系统将工程团队从大量辛勤工作中解放出来，让他们有更多时间在其他地方进行富有成效的项目<a id="ref-idm140087957257408"></a>：在下一代 <a id="ref-idm140087957256560"></a>clos 拓扑中工作。

<!-- English original
<a id="ref-design_second_effort_saturn_line_card_rep"></a>
-->

<a id="ref-design_second_effort_saturn_line_card_rep"></a>

<!-- English original
<a id="sec-32"></a>
-->

<a id="sec-32"></a>

<!-- English original
### Design Second Effort: Saturn Line-Card Repair Versus Jupiter Line-Card Repair
-->

### 第二版设计：对比 Saturn 和 Jupiter 线卡的维修流程

<!-- English original
Capacity requirements in the datacenter continued to double almost every 12 months. As a result, our next-generation datacenter fabric, Jupiter, was more than six times larger than any previous Google fabric. The volume of problems was also six times larger. Jupiter presented scaling challenges for repair automation because thousands of fiber links and hundreds of line cards could fail in each layer. Fortunately, the increase in potential failure points was accompanied by far greater redundancy, which meant we could implement more ambitious automation. As shown in [Figure 6-5](#ref-saturn_line_card_down_automation_left_par), we preserved some of the general workflow from Saturn and added a few important modifications:
-->

数据中心的容量需求几乎每 12 个月翻一番。因此，我们的下一代数据中心结构 Jupiter 的规模是之前任何 Google 架构的六倍多。问题的数量也大了六倍。Jupiter 对维修自动化提出了扩展挑战，因为每层数千个光纤链路和数百个线卡可能会出现故障。幸运的是，潜在故障点的增加伴随着更大的冗余，这意味着我们可以实现更雄心勃勃的自动化。如[图 6-5](#ref-saturn_line_card_down_automation_left_par)所示，我们保留了 Saturn 的一些一般工作流程，并添加了一些重要的修改：

<!-- English original
- After an automated drain/reboot cycle determined that we wanted to replace hardware, we sent the hardware to a technician. However, instead of requiring a technician to initiate the drain with the “Push prep button to drain switch,” we automatically drained the entire switch when it failed.
- We added automation for installing and pushing the configuration that engages after component replacement.
- We enabled automation for verifying that the repair was successful before undraining the switch.
- We focused attention on recovering the switch without involving a technician unless absolutely necessary.
-->

- 系统自动移走流量并重启设备，确认需要更换硬件后，我们就把硬件交给技术人员处理。现在，交换机一出故障，系统就会自动移走整台交换机上的流量，技术人员无须再按准备按钮来发起这项操作。
- 我们增加了用于安装和推动组件更换后接合的配置的自动化。
- 在把流量切回交换机之前，系统会自动验证维修是否成功。
- 除非绝对必要，否则我们将注意力集中在不涉及技术人员的情况下恢复交换机。

<!-- English original
<a id="ref-saturn_line_card_down_automation_left_par"></a>
-->

<a id="ref-saturn_line_card_down_automation_left_par"></a>

<!-- English original
![Saturn line-card down automation (left) versus Jupiter automation (right)](assets/tsrw_0605.png)
-->

![Saturn Line-Card Down Automation（左）与 Jupiter Automation（右）](assets/tsrw_0605.png)

<!-- English original
<em>Figure 6-5. Saturn line-card down automation (left) versus Jupiter automation (right)</em>
-->

<em>图 6-5　Saturn Line-Card Down Automation（左）与 Jupiter Automation（右）</em>

<!-- English original
<a id="ref-implementation-id00015"></a>
-->

<a id="ref-implementation-id00015"></a>

<!-- English original
<a id="sec-33"></a>
-->

<a id="sec-33"></a>

<!-- English original
### Implementation
-->

### 实现

<!-- English original
We adopted a simple and uniform workflow <a id="ref-idm140087957242176"></a>for every line-card problem on Jupiter switches: declare the switch down, drain it, and begin a repair.
-->

对于 Jupiter 交换机的所有线卡问题，我们都采用了一套简单统一的流程<a id="ref-idm140087957242176"></a>。先判定交换机故障，再移走流量，然后开始维修。

<!-- English original
The automation carried out the following:
-->

自动化执行了以下操作：

<!-- English original
1. The problem switch-down is detected and a symptom is added to the database.
2. The repair service picks up the problem and enables repairs on the switch: drain the entire switch, and add a drain reason.

   1. If this is the second failure within six months, proceed to step 4.
   2. Otherwise, proceed to step 3.
3. Attempt (via two distinct methods) to power-cycle the switch.

   1. If the power-cycle is successful, run automated verification, then install and configure the switch. Remove the repair reason, clear the problem from the database, and undrain the switch.
   2. If preceding sanity-checking operations fail, send the case to a technician with an instruction message.
4. If this was the second failure, send the case directly to the technician, requesting new hardware. After the hardware change occurs, run automated verification and then install and configure the switch. Remove the repair reason, clear the problem from the database, and undrain the switch.
-->

1. 检测到问题切换并向数据库中添加了症状。
2. 维修服务接手问题，为维修交换机做好准备。它会移走整台交换机上的流量，并记录移走流量的原因。

   1. 如果这是六个月内的第二次故障，请继续执行步骤 4。
   2. 否则，继续执行步骤 3。
3. 尝试（通过两种不同的方法）对交换机进行电源循环。

   1. 如果设备断电重启成功，就运行自动验证程序，然后安装并配置交换机。接着移除维修原因记录，从数据库中清除问题记录，并把流量切回交换机。
   2. 如果之前的健全性检查操作失败，请将案例发送给技术人员并附上说明信息。
4. 如果是第二次故障，就直接把工单交给技术人员，要求更换硬件。更换后先自动验证，再安装并配置交换机。最后移除维修原因记录，从数据库中清除问题记录，并把流量切回交换机。

<!-- English original
This new workflow management was a complete rewrite of the previous repair system. Again, we leveraged existing tools when possible:
-->

这种新的工作流管理是对以前的修复系统的完全重写。同样，我们尽可能利用现有工具：

<!-- English original
- The operations for configuring new switches (install and verify) were the same operations we needed to verify that a switch that had been replaced.
- Deploying new fabrics quickly required the ability to BERT<sup><a id="ref-ch06fn7-marker"></a>[7](#ref-ch06fn7)</sup> and cable-audit<sup><a id="ref-ch06fn8-marker"></a>[8](#ref-ch06fn8)</sup> programmatically. Before restoring traffic, we reused that capability to automatically run test patterns on links that had fallen into repairs. These tests further improved performance by identifying faulty links.
-->

- 配置新交换机（安装和验证）的操作与我们验证已更换的交换机所需的操作相同。
- 快速部署新结构需要能够以编程方式对<sup><a id="ref-ch06fn7-marker"></a>[7](#ref-ch06fn7)</sup> 和电缆审计<sup><a id="ref-ch06fn8-marker"></a>[8](#ref-ch06fn8)</sup> 进行 BERT。在恢复流量之前，我们重新使用了在已进行维修的链接上自动运行测试模式的功能。这些测试通过识别故障链接进一步提高了性能。

<!-- English original
The next logical improvement was to automate mitigation and repair of memory errors on Jupiter switch line cards. As shown in [Figure 6-6](#ref-jupiter_memory_error_repair_workflow_befo), prior to automation, this workflow depended heavily on an engineer to determine if the failure was hardware- or software-related, and then to drain and reboot the switch or arrange a repair if appropriate.
-->

接下来很自然的一步，是让系统在 Jupiter 交换机线卡发生内存错误时自动止血并修复故障。如[图 6-6](#ref-jupiter_memory_error_repair_workflow_befo) 所示，在实现自动化之前，这一流程高度依赖工程师。工程师要先判断故障出在硬件还是软件，再视情况将流量从交换机上移走并重启交换机，或安排维修。

<!-- English original
<a id="ref-jupiter_memory_error_repair_workflow_befo"></a>
-->

<a id="ref-jupiter_memory_error_repair_workflow_befo"></a>

<!-- English original
![Jupiter memory error repair workflow before automation](assets/tsrw_0606.png)
-->

![Jupiter 内存错误自动化之前的修复工作流程](assets/tsrw_0606.png)

<!-- English original
<em>Figure 6-6. Jupiter memory error repair workflow before automation</em>
-->

<em>图 6-6　Jupiter 内存错误自动化之前的修复工作流程</em>

<!-- English original
Our automation simplified the repair workflow by no longer attempting to troubleshoot memory errors (see [“Sometimes imperfect automation is good enough”](#ref-sometimes_imperfect_automation_is_good_en) for why this made sense). Instead, we treated memory errors the same way we handled failed line cards. To extend automation to memory errors, we simply had to add another symptom to a config file to make it act on the new problem type. [Figure 6-7](#ref-jupiter_memory_error_repair_workflow_with) depicts the automated workflow for memory errors.
-->

我们的自动化通过不再尝试解决内存错误来简化修复工作流程（参见 [“有时不完美的自动化就足够好”](#ref-sometimes_imperfect_automation_is_good_en) 了解为什么这有意义）。相反，我们处理失败的线卡的方式与处理内存错误相同。为了将自动化扩展到内存错误，我们只需将另一个症状添加到配置文件中，使其作用于新的问题类型。[图 6-7](#ref-jupiter_memory_error_repair_workflow_with) 描述了内存错误的自动化工作流程。

<!-- English original
<a id="ref-jupiter_memory_error_repair_workflow_with"></a>
-->

<a id="ref-jupiter_memory_error_repair_workflow_with"></a>

<!-- English original
![Jupiter memory error repair workflow with automation](assets/tsrw_0607.png)
-->

![Jupiter 内存错误修复自动化工作流程](assets/tsrw_0607.png)

<!-- English original
<em>Figure 6-7. Jupiter memory error repair workflow with automation</em>
-->

<em>图 6-7　Jupiter 内存错误修复自动化工作流程</em>

<!-- English original
<a id="ref-lessons_learned"></a>
-->

<a id="ref-lessons_learned"></a>

<!-- English original
<a id="sec-34"></a>
-->

<a id="sec-34"></a>

<!-- English original
### Lessons Learned
-->

### 经验教训

<!-- English original
During the several years we worked to automate network repair, we learned a lot of general lessons about how to effectively reduce toil.<a id="ref-ix_toilcase1less"></a>
-->

在我们致力于自动化网络修复的几年中，我们学到了很多关于如何有效减少琐碎事务的一般经验。<a id="ref-ix_toilcase1less"></a>

<!-- English original
<a id="ref-uis_should_not_introduce_overhead_or_comp"></a>
-->

<a id="ref-uis_should_not_introduce_overhead_or_comp"></a>

<!-- English original
<a id="sec-35"></a>
-->

<a id="sec-35"></a>

<!-- English original
#### UIs should not introduce overhead or complexity
-->

#### 用户界面应避免增加开销和复杂性

<!-- English original
For Saturn-based line cards, replacing a line card required draining the entire switch. Draining the entire switch early in the repair process meant losing the working capacity of all line cards on the switch while waiting for replacement parts and a technician. We introduced a button in the UI called “Prep component” that allowed a technician to drain traffic from the entire switch right before they were ready to replace the card, thereby eliminating unnecessary downtime for the rest of the switch (see “Push prep button to drain switch” in [Figure 6-5](#ref-saturn_line_card_down_automation_left_par)).
-->

对于基于 Saturn 的线卡，更换一块线卡就得移走整台交换机上的流量。如果在维修之初就移走所有流量，等待备件和技术人员期间，交换机上所有线卡的容量就都闲置了。我们在界面上增加了“准备组件”（Prep component）按钮，让技术人员等到即将更换线卡时再移走整台交换机上的流量。这样，交换机的其余部分就不必提前停机了（见[图 6-5](#ref-saturn_line_card_down_automation_left_par) 中的“Push prep button to drain switch”）。

<!-- English original
This aspect of the UI and repair workflow introduced a number of unexpected problems:
-->

UI 和修复工作流的这方面引入了许多意外问题：

<!-- English original
- After pressing the button, the technician did not get feedback on drain progress but instead simply had to wait for permission to proceed.
- The button didn’t reliably sync with the actual state of the switch. As a result, sometimes a drained switch did not get repaired, or a technician interrupted traffic by acting upon an undrained switch.
- Components that did not have automation enabled returned a generic “contact engineering” message when a problem arose. Newer technicians did not know the best way to reach someone who could help. Engineers who were contacted were not always immediately available.
-->

- 按下按钮后，技术人员看不到流量迁移的进度，只能等系统允许继续操作。
- 按钮状态和交换机的实际状态并不总是同步。有时交换机上的流量早已移走，却迟迟没人维修。有时技术人员对仍有流量的交换机动手维修，造成了流量中断。
- 未启用自动化的组件在出现问题时会返回通用的“接触工程”消息。较新的技术人员不知道联系可以提供帮助的人的最佳方式。被联系的工程师并不总是立即联系到。

<!-- English original
In response to user reports and problems with regressions caused by the complexity of the feature, we designed future workflows to ensure the switch was safe and ready for repair before the technician arrived at the switch.
-->

为了响应用户报告和由于该功能的复杂性引起的回归问题，我们设计了未来的工作流程，以确保在技术人员到达交换机之前，交换机是安全的并可以进行维修。

<!-- English original
<a id="ref-donapostrophet_rely_on_human_expertise"></a>
-->

<a id="ref-donapostrophet_rely_on_human_expertise"></a>

<!-- English original
<a id="sec-36"></a>
-->

<a id="sec-36"></a>

<!-- English original
#### Don’t rely on human expertise
-->

#### 避免依赖个人经验

<!-- English original
We leaned too heavily on experienced datacenter technicians to identify errors in our system (for example, when the software indicated it was safe to proceed with repairs, but the switch was actually undrained). These technicians also had to perform several tasks manually, without being prompted by automation.
-->

我们过于依赖经验丰富的数据中心技术人员来发现系统中的错误。例如，软件显示已经可以安全维修，实际上交换机上的流量还没移走。此外，有好几项任务需要技术人员自行手动完成，自动化系统也没有给出提示。

<!-- English original
Experience is difficult to replicate. In one particularly high-impact episode, a technician decided to expedite the “press button and wait for results” experience by initiating concurrent drains on every line card waiting for repairs at the datacenter, resulting in network congestion and user-visible packet loss. Our software didn’t anticipate and prevent this action because we didn’t test the automation with new technicians.
-->

经验很难复制。有一次，技术人员为了少花点时间“按下按钮、等待结果”，同时发起了数据中心所有待修线卡的流量迁移操作，结果造成网络拥塞和用户可感知的丢包，影响尤其严重。由于我们没有让新手技术人员参与自动化测试，软件未能预见并阻止这一操作。

<!-- English original
<a id="ref-design_reusable_components"></a>
-->

<a id="ref-design_reusable_components"></a>

<!-- English original
<a id="sec-37"></a>
-->

<a id="sec-37"></a>

<!-- English original
#### Design reusable components
-->

#### 设计可复用的组件

<!-- English original
Where possible, avoid monolithic designs. Build complex automation workflows from separable components, each of which handles a distinct and well-defined task. We could easily reuse or adapt key components of our early Jupiter automation for each successive generation of fabric, and it was easier to add new features when we could build on automation that already existed. Successive variations on Jupiter-type fabrics could leverage work done in earlier iterations.
-->

在可能的情况下，避免整体设计。从可分离的组件构建复杂的自动化工作流，每个组件都处理不同且定义明确的任务。我们可以轻松地为每一代面料重复使用或调整早期 Jupiter 自动化的关键组件，并且当我们可以建立在已经存在的自动化上时，添加新功能变得更加容易。Jupiter 型织物的连续变化可以利用早期迭代中所做的工作。

<!-- English original
<a id="ref-donapostrophet_overthink_the_problem"></a>
-->

<a id="ref-donapostrophet_overthink_the_problem"></a>

<!-- English original
<a id="sec-38"></a>
-->

<a id="sec-38"></a>

<!-- English original
#### Don’t overthink the problem
-->

#### 避免把问题想得过于复杂

<!-- English original
We overanalyzed the memory error problem for Jupiter line cards. In our attempts at precise diagnosis, we sought to distinguish software errors (fixable by reboots) from hardware errors (which required card replacement), and also to identify errors that impacted traffic versus errors that did not. We spent nearly three years (2012–2015) collecting data on over 650 discrete memory error problems before realizing this exercise was probably overkill, or at least shouldn’t block our repair automation project.
-->

我们在分析 Jupiter 线卡的内存错误上花了过多的精力。为了精确诊断，我们既想区分软件错误（重启即可修复）和硬件错误（需要更换线卡），又想弄清哪些错误会影响流量，哪些不会。从 2012 年到 2015 年，我们花了近三年时间，收集了 650 多个独立内存错误的数据，才意识到这可能有些过头了，至少不应该因此拖延维修自动化项目。

<!-- English original
Once we decided to act upon any error we detected, it was straightforward to use our existing repair automation to implement a simple policy of draining, rebooting, and reinstalling switches in response to memory errors. If the problem recurred, we concluded that the failure was likely hardware-based and requested component replacement. We gathered data over the course of a quarter and discovered that most of the errors were transient—most switches recovered after being rebooted and reinstalled. We didn’t need additional data to perform the repair, so the three-year delay in implementing the automation was unnecessary.
-->

一旦决定对检测到的所有错误都采取行动，我们就能很容易地利用现有的维修自动化系统实施一项简单策略。遇到内存错误，先移走流量，再重启交换机并重新安装系统。如果问题再次出现，我们就判定故障很可能出在硬件上，申请更换组件。我们收集了一个季度的数据，发现大多数错误都是暂时的，绝大多数交换机重启并重装系统后就恢复了。维修并不需要额外的数据，因此完全没有必要为此把自动化推迟三年。

<!-- English original
<a id="ref-sometimes_imperfect_automation_is_good_en"></a>
-->

<a id="ref-sometimes_imperfect_automation_is_good_en"></a>

<!-- English original
<a id="sec-39"></a>
-->

<a id="sec-39"></a>

<!-- English original
#### Sometimes imperfect automation is good enough
-->

#### 有时自动化不必尽善尽美

<!-- English original
While the ability to verify links with BERT before undraining them was handy, BERT tooling didn’t support network management links. We added these links into the existing link repair automation with a check that allowed them to skip verification. We were comfortable bypassing verification because the links didn’t carry customer traffic, and we could add this functionality later if verification turned out to be important.
-->

恢复链路流量前，能用 BERT 验证链路固然方便，但 BERT 工具不支持网络管理链路。我们把这类链路纳入现有的链路自动维修流程，并增加了一项检查，允许它们跳过验证。这样做我们也放心，因为这些链路不承载客户流量。如果日后发现验证确实重要，再补上这项功能也来得及。

<!-- English original
<a id="ref-repair_automation_is_not_fire_and_forget"></a>
-->

<a id="ref-repair_automation_is_not_fire_and_forget"></a>

<!-- English original
<a id="sec-40"></a>
-->

<a id="sec-40"></a>

<!-- English original
#### Repair automation is not fire and forget
-->

#### 自动维修仍需持续维护

<!-- English original
Automation can have a very long lifetime, so make sure to plan for project continuity as people leave and join the team. New engineers should be trained on legacy systems so they can fix bugs. Due to parts shortages for Jupiter fabrics, Saturn-based fabrics lived on long after the originally targeted end-of-life date, requiring us to introduce some improvements quite late in Saturn’s overall lifespan.
-->

自动化可以有很长的使用寿命，因此请确保在人们离开并加入团队时计划项目连续性。新工程师应该在旧系统上接受培训，以便他们可以修复错误。由于 Jupiter 织物的零件短缺，Saturn 织物在最初的报废日期之后很长一段时间，要求我们在 Saturn 的整体寿命后期进行一些改进。

<!-- English original
Once adopted, automation may become entrenched for a long time, with positive and negative consequences. When possible, design your automation to evolve in a flexible way. Relying on inflexible automation makes systems brittle to change. Policy-based automation can help by clearly separating intent from a generic implementation engine, allowing automation to evolve more transparently.
-->

一旦被采用，自动化可能会在很长一段时间内变得根深蒂固，产生积极和消极的后果。如果可能的话，设计你的自动化以灵活的方式发展。依靠不灵活的自动化使系统变得脆弱，改变。基于策略的自动化可以通过将意图与通用实现引擎清楚地分开来提供帮助，从而使自动化更透明地发展。

<!-- English original
<a id="ref-build_in_risk_assessment_and_defense_in_d"></a>
-->

<a id="ref-build_in_risk_assessment_and_defense_in_d"></a>

<!-- English original
<a id="sec-41"></a>
-->

<a id="sec-41"></a>

<!-- English original
#### Build in risk assessment and defense in depth
-->

#### 在设计中纳入风险评估和纵深防御

<!-- English original
After building new tools for Jupiter that determined the risk of a drain operation before executing it, the complexity we encountered led us to introduce a secondary check for defense in depth. The second check established an upper limit for the number of impacted links, and another limit for impacted devices. If we exceeded either threshold, a tracking bug to request further investigation opened automatically. We tuned these limits over time to reduce false positives. While we originally considered this a temporary measure until the primary risk assessment stabilized, the secondary check has proven useful for identifying atypical repair rates due to power outages and software bugs (for one example, see [“Automation: Enabling Failure at Scale”](http://bit.ly/2LfMKDh) in <em>Site Reliability Engineering</em>).
-->

我们为 Jupiter 开发了新工具，能在移走流量之前评估操作风险。考虑到实际情况的复杂性，我们又增加了一道检查，形成纵深防御。第二道检查分别为受影响的链路数和设备数设置上限。只要超过其中任一阈值，系统就会自动创建缺陷工单，要求进一步调查。我们持续调整这些阈值，减少误报。原本我们只打算在第一道风险评估稳定之前临时使用这项检查，后来却发现，它能帮助我们识别停电和软件缺陷导致的维修频率异常（相关案例见[“自动化：让故障大规模发生”](http://bit.ly/2LfMKDh)，收录于《<em>站点可靠性工程</em>》）。

<!-- English original
<a id="ref-get_a_failure_budget_and_manager_support"></a>
-->

<a id="ref-get_a_failure_budget_and_manager_support"></a>

<!-- English original
<a id="sec-42"></a>
-->

<a id="sec-42"></a>

<!-- English original
#### Get a failure budget and manager support
-->

#### 争取故障预算和管理者支持

<!-- English original
Repair automation can sometimes fail, especially when first introduced. Management support is crucial in preserving the project and empowering the team to persevere. We recommend establishing an error budget for antitoil automation. You should also explain to external stakeholders that automation is essential despite the risk of failures, and that it enables continuous improvement in reliability and efficiency.
-->

修复自动化有时会失败，尤其是在首次引入时。管理支持对于保护项目和授权团队坚持至关重要。我们建议为 AntiToil 自动化建立错误预算。你还应该向外部利益相关方解释，尽管存在故障风险，但自动化是必不可少的，并且它能够持续提高可靠性和效率。

<!-- English original
<a id="ref-think_holistically"></a>
-->

<a id="ref-think_holistically"></a>

<!-- English original
<a id="sec-43"></a>
-->

<a id="sec-43"></a>

<!-- English original
#### Think holistically
-->

#### 从全局考虑问题

<!-- English original
Ultimately, the complexity of scenarios to be automated is the real hurdle to overcome. Reexamine the system before you work on automating it—can you simplify the system or workflow first?
-->

最终，自动化场景的复杂性是要克服的真正障碍。在你进行自动化之前重新审视系统——你能否首先简化系统或工作流？

<!-- English original
Pay attention to all aspects of the workflow you are automating, not just the aspects that create toil for you personally. Conduct testing with the people directly involved in the work and actively seek their feedback and assistance. If they make mistakes, find out how your UI could be clearer, or what additional safety checks you need. Make sure your automation doesn’t create new toil—for example, by opening unnecessary tickets that need human attention.<a id="ref-idm140087957175648"></a> Creating problems for other teams will increase resistance to future automation endeavors.<a id="ref-idm140087957192448"></a><a id="ref-idm140087957191392"></a><a id="ref-idm140087957178832"></a>
-->

注意你正在自动化的工作流程的各个方面，而不仅仅是为你个人创建琐碎事务的方面。与直接参与工作的人进行测试，并积极寻求反馈和帮助。如果他们犯了错误，请了解你的 UI 如何更清晰，或者你需要哪些额外的安全检查。确保你的自动化不会创建新的琐碎事务，例如，打开需要人工关注的不必要的工单。<a id="ref-idm140087957175648"></a> 为其他团队制造问题将增加对未来自动化工作的抵抗力。<a id="ref-idm140087957192448"></a><a id="ref-idm140087957191392"></a><a id="ref-idm140087957178832"></a>

<!-- English original
<a id="ref-case_study_2_decommissioning_filer_backed"></a>
-->

<a id="ref-case_study_2_decommissioning_filer_backed"></a>

<!-- English original
<a id="sec-44"></a>
-->

<a id="sec-44"></a>

<!-- English original
## Case Study 2: Decommissioning Filer-Backed Home Directories
-->

## 案例二：停用文件服务器上的用户主目录

<!-- English original
> **Note**
>
> Toil reduction strategies <a id="ref-ix_toilcase2"></a>highlighted<a id="ref-ix_legacycs"></a> in Case Study 2:
>
> - Consider decommissioning legacy systems
> - Promote toil reduction as a feature
> - Get support from management and colleagues
> - Reject the toil
> - Start with human-backed interfaces
> - Provide self-service methods
> - Start small and then improve
> - Use feedback to improve
-->

> **注意**
>
> 琐碎事务减少策略 <a id="ref-ix_toilcase2"></a>在案例研究 2 中突出显示 <a id="ref-ix_legacycs"></a>：
>
> - 考虑退役旧系统
> - 促进琐碎事务减少作为一个功能
> - 获得管理层和同事的支持
> - 拒绝琐碎事务
> - 从人工处理的接口起步
> - 提供自助服务方法
> - 从小处着手，然后改进
> - 使用反馈改进

<!-- English original
<a id="ref-background-id00016"></a>
-->

<a id="ref-background-id00016"></a>

<!-- English original
<a id="sec-45"></a>
-->

<a id="sec-45"></a>

<!-- English original
### Background
-->

### 背景

<!-- English original
In the early days of Google, the Corp Data Storage (CDS) SRE team <a id="ref-idm140087957154576"></a>provided home directories to all Googlers. Similar to Active Directory’s Roaming Profiles, common in Enterprise IT, Googlers could use the same home directories across workstations and platforms. The CDS team also offered “Team Shares” for cross-team collaboration in a shared storage space. We provided home directories and Team Shares via a fleet of Netapp Storage Appliances over NFS/CIFS (or “filers”). This storage was operationally expensive but provided a much-needed service to Googlers.<a id="ref-idm140087957155648"></a>
-->

在 Google 的早期，Corp 数据存储（CDS） SRE 团队 <a id="ref-idm140087957154576"></a> 为所有 Google 员工提供了家庭目录。类似于在企业 IT 中常见的 Active Directory 的漫游配置文件，Google 人员可以跨工作站和平台使用相同的主目录。CDS 团队还为共享存储空间中的跨团队协作提供了“团队共享”。我们通过 NFS/CIFS 上的 NetApp 存储设备车队提供了主目录和团队共享。这种存储在操作上很昂贵，但为 Google 员工提供了急需的服务。<a id="ref-idm140087957155648"></a>

<!-- English original
<a id="ref-problem_statement-id00017"></a>
-->

<a id="ref-problem_statement-id00017"></a>

<!-- English original
<a id="sec-46"></a>
-->

<a id="sec-46"></a>

<!-- English original
### Problem Statement
-->

### 问题描述

<!-- English original
As years passed, these filer <a id="ref-idm140087957150432"></a>solutions were mostly deprecated by other, better, storage solutions: our version control systems (Piper<sup><a id="ref-ch06fn9-marker"></a>[9](#ref-ch06fn9)</sup>/Git-on-borg<sup><a id="ref-ch06fn10-marker"></a>[10](#ref-ch06fn10)</sup>), Google Drive, Google Team Drive, Google Cloud Storage, and an internal, shared, globally distributed filesystem called x20. These alternatives were superior for a number of reasons:
-->

随着岁月的流逝，这些文件 <a id="ref-idm140087957150432"></a> 解决方案主要被其他更好的存储解决方案弃用：我们的版本控制系统（Piper<sup><a id="ref-ch06fn9-marker"></a>[9](#ref-ch06fn9)</sup>/git-on-borg<sup><a id="ref-ch06fn10-marker"></a>[10](#ref-ch06fn10)</sup>）、Google Drive、Google Team Drive、Google Cloud Storage 共享的、全局分布的文件系统，称为 X20。这些替代方案因多种原因而优越：

<!-- English original
- NFS/CIFS protocols were never designed to operate over a WAN, so user experience rapidly degraded with even a few tens of milliseconds of latency. This created problems for remote workers or globally distributed teams, as the data could live only in one location.
- Compared to alternatives, these appliances were expensive to run and scale.
- It would have taken significant work to make NFS/CIFS protocols compatible with Google’s <a id="ref-idm140087957139200"></a>Beyond Corp<sup><a id="ref-ch06fn11-marker"></a>[11](#ref-ch06fn11)</sup> network security model.
-->

- NFS/CIFS 协议从未设计用于在 WAN 上运行，因此即使几十毫秒的延迟，用户体验也会迅速下降。这给远程工作人员或全球分布的团队带来了问题，因为数据只能存在于一个位置。
- 与替代品相比，这些设备的运行和扩展成本很高。
- 使 NFS/CIFS 协议与 Google 的 <a id="ref-idm140087957139200"></a> Beyond Corp<sup><a id="ref-ch06fn11-marker"></a>[11](#ref-ch06fn11)</sup> 网络安全模型兼容需要大量工作。

<!-- English original
Most relevant to this chapter, home directories and Team Shares were toil-intensive. Many facets of storage provisioning were ticket-driven. Although these workflows were often partially scripted, they represented a sizable amount of the CDS team’s toil. We spent a lot of time creating and configuring shares, modifying access, troubleshooting end user issues, and performing turnups and turndowns to manage capacity. CDS also managed the provisioning, racking, and cabling processes for this specialized hardware, in addition to their configuration, updates, and backups. Due to latency requirements, we often had to deploy in remote offices instead of Google datacenters—which sometimes required a team member to travel a substantial distance to manage a deployment.
-->

与本章最相关的是，主目录和团队共享是琐碎事务密集型的。存储配置的许多方面都是工单驱动的。尽管这些工作流程通常是部分编写脚本的，但它们代表了相当多的 CDS 团队的琐碎事务。我们花费了大量时间创建和配置共享、修改访问、解决最终用户问题以及执行调整和调整容量以管理容量。除配置、更新和备份外，CDS 还管理此专用硬件的配置、机架和布线流程。由于延迟要求，我们经常不得不在远程办公室而不是 Google 数据中心部署——这有时需要团队成员在相当远的地方进行部署来管理部署。

<!-- English original
<a id="ref-what_we_decided_to_do-id00018"></a>
-->

<a id="ref-what_we_decided_to_do-id00018"></a>

<!-- English original
<a id="sec-47"></a>
-->

<a id="sec-47"></a>

<!-- English original
### What We Decided to Do
-->

### 我们的方案

<!-- English original
First, we gathered data: CDS created a tool called Moonwalk to analyze how employees used our services. <a id="ref-idm140087957136704"></a>We collected traditional business intelligence metrics like daily active users (DAU) and monthly active users (MAU), and asked questions like, “Which job families actually use their home directories?” and “Of the users who use filers every day, what kind of files do they access the most?” Moonwalk, combined with user surveys, validated that the business needs currently served by filers could be better served by alternative solutions that had lower operational overhead and cost. Another compelling business reason led us to move away from filers: if we could migrate most of our filer use cases to G Suite/GCP, then we could use the lessons we learned to improve these products, thereby enabling other large enterprises to migrate to G Suite/GCP.
-->

首先，我们收集数据：CDS 创建了一个名为 Moonwalk 的工具来分析员工如何使用我们的服务。<a id="ref-idm140087957136704"></a>我们收集了传统的商业智能指标，例如每日活跃用户（DAU） 和每月活跃用户（MAU），并询问诸如“哪些工作家庭实际上使用了他们的主目录？”之类的问题。“在每天使用文件的用户中，他们访问的文件类型最多吗？” Moonwalk 与用户调查相结合，证实了文件员目前满足的业务需求可以通过具有更低运营间接费用和成本的替代解决方案得到更好的满足。另一个引人注目的商业原因导致我们摆脱了文件管理器：如果我们可以将大部分文件用例迁移到 G Suite/GCP，那么我们就可以利用我们学到的经验教训来改进这些产品，从而使其他大型企业能够迁移到 G Suite/GCP。

<!-- English original
No single alternative could meet all of the current filer use cases. However, by breaking the problem into smaller addressable components, we found that in aggregate, a handful of alternatives could cover all of our use cases. The alternative solutions were more specialized,<a id="ref-idm140087957135424"></a> but each provided a better user experience than a generalized filer-powered solution. For example:
-->

没有一个替代方案可以满足所有当前的文件管理器用例。然而，通过将问题分解为更小的可寻址组件，我们发现总的来说，少数替代方案可以涵盖我们所有的用例。替代解决方案更专业，<a id="ref-idm140087957135424"></a> 但每种解决方案都提供了比广义文件驱动解决方案更好的用户体验。例如：

<!-- English original
**<dfn>x20<sup><a id="ref-ch06fn12-marker"></a>[12](#ref-ch06fn12)</sup></dfn>**
-->

**<dfn>x20<sup><a id="ref-ch06fn12-marker"></a>[12](#ref-ch06fn12)</sup></dfn>**

<!-- English original
Was a great way for teams to globally<a id="ref-idm140087957132272"></a> share static artifacts like binaries
-->

是团队在全球范围内共享静态工件的好方法<a id="ref-idm140087957132272"></a>

<!-- English original
**<dfn>[G Suite Team Drive](http://bit.ly/2soMbjQ)</dfn>**
-->

**<dfn>[G Suite 团队驱动器](http://bit.ly/2soMbjQ)</dfn>**

<!-- English original
Worked well for office document collaboration, and <a id="ref-idm140087957128448"></a>was much more tolerant of user latency than NFS
-->

适用于 Office 文档协作，<a id="ref-idm140087957128448"></a> 比 NFS 更能容忍用户延迟

<!-- English original
**<dfn>Google’s Colossus File System</dfn>**
-->

**<dfn>Google 的巨像文件系统</dfn>**

<!-- English original
Allowed teams to share large data files more <a id="ref-idm140087957125920"></a>securely and scalably than NFS
-->

允许团队比 NFS 更安全、可扩展地共享大型数据文件 <a id="ref-idm140087957125920"></a>

<!-- English original
**<dfn>Piper/Git-on-Borg</dfn>**
-->

**<dfn>吹笛者/git-on-borg</dfn>**

<!-- English original
Could better<a id="ref-idm140087957124368"></a> sync dotfiles (engineers’ personalized tool preferences)
-->

可以更好<a id="ref-idm140087957124368"></a> 同步点文件（工程师的个性化工具首选项）

<!-- English original
**<dfn>A new history-as-a-service tool</dfn>**
-->

**<dfn>新的历史即服务工具</dfn>**

<!-- English original
Could host cross-workstation command-line history
-->

可以托管跨工作站命令行历史记录

<!-- English original
As we catalogued use cases and found alternatives, the decommissioning plan took shape.
-->

当我们对用例进行分类并找到替代方案时，退役计划就形成了。

<!-- English original
<a id="ref-design_and_implementation"></a>
-->

<a id="ref-design_and_implementation"></a>

<!-- English original
<a id="sec-48"></a>
-->

<a id="sec-48"></a>

<!-- English original
### Design and Implementation
-->

### 设计与实现

<!-- English original
Moving away from filers was an ongoing, iterative, multiyear effort<a id="ref-idm140087957112400"></a> that entailed multiple internal projects:
-->

远离申报者是一项持续的、迭代的、多年的努力<a id="ref-idm140087957112400"></a>，涉及多个内部项目：

<!-- English original
**<dfn>Moira</dfn>**
-->

**<dfn>莫伊拉</dfn>**

<!-- English original
Home directory decommissioning
-->

主目录退役

<!-- English original
**<dfn>Tekmor</dfn>**
-->

**<dfn>泰克莫尔</dfn>**

<!-- English original
Migrating the long tail of home directory users
-->

迁移主目录用户的长尾

<!-- English original
**<dfn>Migra</dfn>**
-->

**<dfn>米格拉</dfn>**

<!-- English original
Team Share decommissioning
-->

团队共享退役

<!-- English original
**<dfn>Azog</dfn>**
-->

**<dfn>阿佐格</dfn>**

<!-- English original
Retiring home directory/share infrastructure and associated hardware
-->

退役家庭目录/共享基础设施和相关硬件

<!-- English original
This case study focuses on the first project, Moira. The subsequent projects built upon what we learned from and created for Moira.
-->

本案例研究的重点是第一个项目 Moira。随后的项目建立在我们为 Moira 学习和创建的基础上。

<!-- English original
As shown in [Figure 6-8](#ref-four_stages_of_project_moira), Moira consisted of four phases.
-->

如[图 6-8](#ref-four_stages_of_project_moira) 所示，莫伊拉由四个相组成。

<!-- English original
<a id="ref-four_stages_of_project_moira"></a>
-->

<a id="ref-four_stages_of_project_moira"></a>

<!-- English original
![The four stages of Project Moira](assets/tsrw_0608.png)
-->

![莫伊拉项目的四个阶段](assets/tsrw_0608.png)

<!-- English original
<em>Figure 6-8. The four stages of Project Moira</em>
-->

<em>图 6-8　莫伊拉项目的四个阶段</em>

<!-- English original
The first step to retiring a legacy system is to stop or (often more realistically) to slow or discourage new adoption. It’s much more painful to take something away from users than never offer it in the first place. Moonwalk data showed that nonengineering Googlers used their shared home directories the least, so our initial phase targeted these users. As the phases grew in scope, so did our confidence in the alternative storage solutions and our migration processes and tooling. Each phase of the project had an associated design document that examined the proposal along dimensions like security, scalability, testing, and launch. We also paid special attention to user experience, expectations, and communication. Our goal was making sure that users affected by each phase understood the reasons for the decommissioning project and the easiest way to archive or migrate their data.
-->

退役遗留系统的第一步是停止或（通常更现实地）以减缓或阻止新的采用。从用户那里拿走一些东西比一开始就提供它要痛苦得多。Moonwalk 的数据显示，非工程 Google 用户使用的共享主目录最少，因此我们的初始阶段针对这些用户。随着阶段的范围扩大，我们对替代存储解决方案以及迁移流程和工具的信心也随之增长。项目的每个阶段都有一个相关的设计文档，可以按照安全性、可扩展性、测试和启动等维度检查提案。我们还特别关注用户体验、期望和沟通。我们的目标是确保受每个阶段影响的用户了解退役项目的原因以及归档或迁移数据的最简单方法。

<!-- English original
<a id="ref-key_components"></a>
-->

<a id="ref-key_components"></a>

<!-- English original
<a id="sec-49"></a>
-->

<a id="sec-49"></a>

<!-- English original
### Key Components
-->

### 关键组件

<!-- English original
<a id="ref-moonwalk"></a>
-->

<a id="ref-moonwalk"></a>

<!-- English original
<a id="sec-50"></a>
-->

<a id="sec-50"></a>

<!-- English original
#### Moonwalk
-->

#### Moonwalk

<!-- English original
While we had basic statistics about our users’ shares (share sizes, for example), we needed to <a id="ref-ix_toilcase2key"></a>understand our users’ workflows to help drive business decisions around the deprecation. <a id="ref-idm140087957097456"></a>We set up a system called Moonwalk to gather and report this information.
-->

虽然我们有关于用户份额的基本统计数据（例如共享大小），但我们需要 <a id="ref-ix_toilcase2key"></a> 了解用户的工作流程，以帮助推动围绕弃用的业务决策。<a id="ref-idm140087957097456"></a>我们建立了一个名为 Moonwalk 的系统来收集和报告这些信息。

<!-- English original
Moonwalk stored the data about who was accessing what files and when in BigQuery, which allowed us to create reports and perform ad hoc queries to understand our users better. Using BigQuery, we summarized access patterns across 2.5 billion files using 300 terabytes of disk space. This data was owned by 60,000 POSIX users in 400 disk volumes on 124 NAS appliances in 60 geographic sites around the world.
-->

Moonwalk 会把谁在何时访问了哪些文件记录到 BigQuery 中。我们由此可以生成报告、按需查询，更好地了解用户。我们用 BigQuery 汇总了 25 亿个文件的访问模式。这些文件占用 300 TB 磁盘空间，分属 60,000 名 POSIX 用户，存放在 400 个磁盘卷上。承载这些卷的 124 台 NAS 设备分布在全球 60 个地点。

<!-- English original
<a id="ref-moira_portal"></a>
-->

<a id="ref-moira_portal"></a>

<!-- English original
<a id="sec-51"></a>
-->

<a id="sec-51"></a>

<!-- English original
#### Moira Portal
-->

#### Moira 门户

<!-- English original
Our large user base made managing the home directory decommissioning effort with a manual ticket-based process untenable. <a id="ref-idm140087957095904"></a>We needed to make the entire process—surveying users, communicating the reasons for the decommissioning project, and walking through either archiving their data or migrating to an alternative—as low-touch as possible. Our final requirements were:
-->

我们庞大的用户群使管理主目录退役工作的手动基于工单的流程变得站不住脚。<a id="ref-idm140087957095904"></a>我们需要使整个过程——调查用户、传达退役项目的原因，以及尽可能少地进行归档或迁移到替代数据。我们的最终要求是：

<!-- English original
- A landing page describing the project
- A continually updated FAQ
- The status and usage information associated with the current user’s share
- Options to request, deactivate, archive, delete, extend, or reactivate a share
-->

- 描述项目的登陆值班告警
- 不断更新的常见问题解答
- 与当前用户共享的状态和使用情况信息
- 用于请求、停用、归档、删除、扩展或重新激活共享的选项

<!-- English original
Our business logic became fairly complicated because we had to account for a number of user scenarios. For example, a user might leave Google, go on a temporary leave, or have data under a litigation hold. [Figure 6-9](#ref-business_logic_based_upon_user_scenarios) provides a sample design doc state diagram illustrating this complexity.
-->

我们的业务逻辑变得相当复杂，因为我们必须考虑许多用户场景。例如，用户可能会离开 Google、暂时休假或在诉讼保留下拥有数据。[图 6-9](#ref-business_logic_based_upon_user_scenarios) 提供了说明这种复杂性的示例设计文档状态图。

<!-- English original
<a id="ref-business_logic_based_upon_user_scenarios"></a>
-->

<a id="ref-business_logic_based_upon_user_scenarios"></a>

<!-- English original
![Business logic based upon user scenarios](assets/tsrw_0609.png)
-->

![基于用户场景的业务逻辑](assets/tsrw_0609.png)

<!-- English original
<em>Figure 6-9. Business logic based upon user scenarios</em>
-->

<em>图 6-9　基于用户场景的业务逻辑</em>

<!-- English original
The technology powering the portal was relatively simple. Written in Python with the Flask framework, it read and wrote to a Bigtable, and used a number of background jobs and schedulers to manage its work.
-->

为门户提供动力的技术相对简单。用 Flask 框架用 Python 编写，它读写到一个 Bigtable，并使用了许多后台作业和调度程序来管理其工作。

<!-- English original
<a id="ref-archiving_and_migration_automation"></a>
-->

<a id="ref-archiving_and_migration_automation"></a>

<!-- English original
<a id="sec-52"></a>
-->

<a id="sec-52"></a>

<!-- English original
#### Archiving and migration automation
-->

#### 自动归档与迁移

<!-- English original
We needed a lot of ancillary tooling to glue the portal and configuration management together, and to query and<a id="ref-idm140087957079584"></a> communicate with users.<a id="ref-idm140087957078896"></a> We also needed to be sure we identified the right users for the right communications. False positives (erroneously reporting action required) or false negatives (failing to notify a user that you were taking something away) were both unacceptable, and errors here would mean extra work in the form of lost credibility and customer service.
-->

我们需要大量的辅助工具来将门户和配置管理粘合在一起，并查询和<a id="ref-idm140087957079584"></a> 与用户通信。<a id="ref-idm140087957078896"></a> 我们还需要确保为正确的通信确定了正确的用户。误报（错误地报告需要采取行动）或假阴性（未能通知用户你拿走了某些东西）都是不可接受的，这里的错误将意味着以丢失可信度和客户服务的形式进行额外的工作。

<!-- English original
We worked with alternative storage system owners to add features to their roadmaps. As a result, less mature alternatives became more suitable for filer use cases as the project progressed. We could also use and extend tooling from other teams. For example, we used another team’s internally developed tool to migrate data from Google Cloud Storage to Google Drive as part of the Portal’s auto-archiving functionality.
-->

我们与替代存储系统所有者合作，为其路线图添加功能。因此，随着项目的进展，不太成熟的替代方案变得更适合 Filer 用例。我们还可以使用和扩展其他团队的工具。例如，我们使用另一个团队内部开发的工具将数据从 Google Cloud Storage 迁移到 Google Drive，作为门户自动归档功能的一部分。

<!-- English original
The effort required substantial software development over the life of the project. We built and iterated upon each component—the Moonwalk reporting pipeline, the portal, and the automation to better manage retiring and archiving shares—in response to the next phase’s requirements and user feedback. We approached a feature-complete state only in phase three (almost two years in); and even then, we needed additional tooling to handle a “long tail” of around 800 users. This low and slow approach had definite benefits. It allowed us to:
-->

这项工作需要在项目的整个生命周期中进行大量的软件开发。我们构建并迭代了每个组件——Moonwalk 报告流水线、门户和自动化，以更好地管理退休和归档共享——以响应下一阶段的要求和用户反馈。我们仅在第三阶段（将近两年的时间）进入特征完整状态；即便如此，我们也需要额外的工具来处理大约 800 名用户的“长尾”。这种低速和缓慢的方法有一定的好处。它允许我们：

<!-- English original
- Maintain a lean team (averaging three CDS team members)
- Reduce the disruption to user workflows
- Limit toil for Techstop (Google’s internal technical support organization)
- Build tools on an as-needed basis to avoid wasted engineering effort
-->

- 保持精益团队（平均三个 CDS 团队成员）
- 减少对用户工作流程的干扰
- TechStop 限制琐碎事务（Google 的内部技术支持组织）
- 根据需要构建工具，以避免浪费工程工作力

<!-- English original
As with all engineering decisions, there were tradeoffs: the project would be long-lived, so the team had to endure filer-related operational toil while engineering these solutions.
-->

与所有工程决策一样，有权衡：该项目将是长寿的，因此该团队在设计这些解决方案时必须忍受与 Filer 相关的运营琐碎事务。

<!-- English original
The program officially completed in 2016. We’ve reduced home directories from 65,000 to around 50 at the time of writing. (The current Azog Project aims to retire these last users and fully decommission the filer hardware.) Our users’ experience has improved, and CDS has retired operationally expensive hardware and processes.<a id="ref-idm140087957062032"></a>
-->

该计划于 2016 年正式完成。在撰写本文时，我们已将家庭目录从 65,000 个减少到 50 个左右。（目前的 AZOG 项目旨在让这些最后的用户退役，并完全停用 Filer 硬件。）我们的用户体验得到了改善，CDS 已经退役了运营上昂贵的硬件和流程。<a id="ref-idm140087957062032"></a>

<!-- English original
<a id="ref-lessons_learned-id00019"></a>
-->

<a id="ref-lessons_learned-id00019"></a>

<!-- English original
<a id="sec-53"></a>
-->

<a id="sec-53"></a>

<!-- English original
### Lessons Learned
-->

### 经验教训

<!-- English original
While no one alternative could replace the filer-backed storage <a id="ref-ix_toilcase2less"></a>that Googlers had used for 14+ years, we didn’t necessarily need a wholesale replacement. By effectively moving up the stack from a generalized but limited filesystem-level solution to multiple application-specific solutions, we traded flexibility for improved scalability, latency tolerance, and security. The Moira team had to anticipate a variety of user journeys and consider alternatives in various stages of maturity. We had to manage expectations around these alternatives: in aggregate, they could provide a better user experience, but getting there wouldn’t be painless. We learned the following lessons about effectively reducing toil along the way.
-->

虽然没有一种替代方案可以取代 Google 员工使用了 14 年以上的 Filer 支持的存储 <a id="ref-ix_toilcase2less"></a>，但我们不一定需要批发替代品。通过有效地将堆栈从通用但有限的文件系统级解决方案转移到多个特定于应用程序的解决方案，我们交换了灵活性，以提高可扩展性、延迟容忍度和安全性。Moira 团队必须预测各种用户路径，并考虑成熟度不同阶段的替代方案。我们必须围绕这些替代方案管理期望：总的来说，它们可以提供更好的用户体验，但到达那里不会无痛。我们学习了以下有关有效减少琐碎事务的经验教训。

<!-- English original
<a id="ref-challenge_assumptions_and_retire_expensiv"></a>
-->

<a id="ref-challenge_assumptions_and_retire_expensiv"></a>

<!-- English original
<a id="sec-54"></a>
-->

<a id="sec-54"></a>

<!-- English original
#### Challenge assumptions and retire expensive business processes
-->

#### 质疑既有假设，淘汰成本高昂的业务流程

<!-- English original
Business requirements drift and new solutions continuously emerge, so it’s worthwhile to periodically question toil-intensive business processes.<a id="ref-idm140087957060976"></a> As we discussed in [“Toil Management Strategies”](#ref-toil_management_strategies), rejecting toil (deciding not to perform toilsome tasks) is often the simplest way to eliminate it, even though this approach isn’t always quick or easy. Shore up your case with user analytics and business justifications beyond mere toil reduction. The primary business justification for filer decommissioning came down to the benefits of a Beyond Corp security model. So, while Moira was a great way to reduce the CDS team’s toil, emphasizing the many security benefits of decommissioning filers made for a more compelling business case.
-->

业务需求漂移和新的解决方案不断涌现，因此值得定期质疑琐碎事务密集型业务流程。<a id="ref-idm140087957060976"></a> 正如我们在 [“琐碎事务管理策略”](#ref-toil_management_strategies) 中所讨论的，拒绝琐碎事务（决定不执行艰巨的任务）通常是消除它的最简单方法，即使这种方法并不总是快速或简单的。除了减少单纯的琐碎事务之外，还可以通过用户分析和业务理由支持你的案例。Filer 退役的主要业务理由归结为超越公司安全模式的好处。因此，虽然 Moira 是减少 CDS 团队的琐碎事务的好方法，但强调退役申报者的许多安全优势将成为更引人注目的商业案例。

<!-- English original
<a id="ref-build_self_service_interfaces"></a>
-->

<a id="ref-build_self_service_interfaces"></a>

<!-- English original
<a id="sec-55"></a>
-->

<a id="sec-55"></a>

<!-- English original
#### Build self-service interfaces
-->

#### 构建自助服务接口

<!-- English original
We built a custom portal for Moira (which was relatively expensive), but there are often easier alternatives. <a id="ref-idm140087957047760"></a>Many teams at Google manage and configure their services using version control, and process organizational requests in the form of pull requests (called <em>changelists</em>, or CLs). This approach requires little or no involvement from the service’s team, but gives us the benefits of code review and continuous deployment processes to validate, test, and deploy internal service configuration changes.
-->

我们为 Moira 构建了一个自定义门户（相对昂贵），但通常有更简单的选择。<a id="ref-idm140087957047760"></a>Google 的许多团队使用版本控制管理和配置他们的服务，并以拉取请求（称为 <em>ChangeLists</em> 或 CLS）的形式处理组织请求。这种方法几乎不需要服务团队的参与，但为我们提供了代码审查和持续部署流程的好处，以验证、测试和部署内部服务配置更改。

<!-- English original
<a id="ref-start_with_human_backed_interface-id00020"></a>
-->

<a id="ref-start_with_human_backed_interface-id00020"></a>

<!-- English original
<a id="sec-56"></a>
-->

<a id="sec-56"></a>

<!-- English original
#### Start with human-backed interfaces
-->

#### 从人工处理的接口起步

<!-- English original
At several points, the Moira team used an “engineer behind the curtain” approach that married automation with manual work by engineers. <a id="ref-idm140087957054656"></a><a id="ref-idm140087957056624"></a>For example, share requests opened tracking bugs, which our automation updated as we processed the requests. The system also assigned end users bugs to remind them to address their shares. Tickets can serve as a quick and dirty GUI for automation: they keep a log of work, update stakeholders, and provide a simple human fallback mechanism if automation goes awry. In our case, if a user needed help with their migration or if automation couldn’t process their request, the bug was automatically routed to a queue that SREs handled manually.
-->

在几个点上，Moira 团队使用了一种“幕后工程师”方法，将自动化与工程师的体力劳动相结合。<a id="ref-idm140087957054656"></a><a id="ref-idm140087957056624"></a>例如，Share 请求打开了跟踪错误，我们的自动化在处理请求时更新了这些错误。系统还分配了最终用户的错误以提醒他们解决他们的份额。工单可以作为自动化的快速和肮脏的 GUI：它们记录工作日志、更新利益相关方，并在自动化出现问题时提供简单的人工回退机制。在我们的案例中，如果用户在迁移方面需要帮助或自动化无法处理他们的请求，则该错误会自动路由到手动处理的队列中。

<!-- English original
<a id="ref-melt_snowflakes"></a>
-->

<a id="ref-melt_snowflakes"></a>

<!-- English original
<a id="sec-57"></a>
-->

<a id="sec-57"></a>

<!-- English original
#### Melt snowflakes
-->

#### 消除特例

<!-- English original
Automation craves conformity. <a id="ref-idm140087957053360"></a>Moira’s engineers chose to retool our automation to either handle share edge cases specifically, or to delete/modify nonconforming shares to match expectations of tooling. This allowed us to approach zero-touch automation for much of the migration processes.
-->

自动化渴望符合性。<a id="ref-idm140087957053360"></a> Moira 的工程师选择重新调整我们的自动化以专门处理共享边缘情况，或删除/修改不合格的共享以匹配对工具的期望。这使我们能够在大部分迁移过程中实现零接触自动化。

<!-- English original
> **Note**
>
> <strong>Fun Fact:</strong> At Google, this practice of changing reality to fit the code rather than the other way around is called “buying the gnome.” This phrase references a legend about Froogle, a shopping search engine from the very early days of the company.
>
> Early in Froogle’s life, a serious search quality bug caused a search for [running shoes] to return a garden gnome (wearing running shoes) as a high-ranking result. After several unsuccessful attempts to fix the bug, someone noticed that the gnome was not a mass-produced item, but a single eBay listing with a Buy It Now option. They purchased the gnome ([Figure 6-10](#ref-garden_gnome_that_wouldnapostrophet_go_aw)).
-->

> **注意**
>
> <strong>有趣的事实：</strong>在 Google，这种改变现实以适应代码而不是相反的做法被称为“购买 GNOME”。这句话引用了公司早期的购物搜索引擎 Froogle 的传说。
>
> 在 Froogle 生命的早期，一个严重的搜索质量错误导致搜索 [跑鞋] 将花园侏儒（穿着跑鞋）作为高级结果返回。在多次尝试修复该错误后，有人注意到 GNOME 不是批量生产的物品，而是一个带有立即购买选项的 eBay 列表。他们购买了 GNOME（[图 6-10](#ref-garden_gnome_that_wouldnapostrophet_go_aw)）。

<!-- English original
<a id="ref-garden_gnome_that_wouldnapostrophet_go_aw"></a>
-->

<a id="ref-garden_gnome_that_wouldnapostrophet_go_aw"></a>

<!-- English original
![The garden gnome that wouldn’t go away](assets/tsrw_0610.png)
-->

![不会消失的花园侏儒](assets/tsrw_0610.png)

<!-- English original
<em>Figure 6-10. The garden gnome that wouldn’t go away</em>
-->

<em>图 6-10　不会消失的花园侏儒</em>

<!-- English original
<a id="ref-employ_organizational_nudges"></a>
-->

<a id="ref-employ_organizational_nudges"></a>

<!-- English original
<a id="sec-58"></a>
-->

<a id="sec-58"></a>

<!-- English original
#### Employ organizational nudges
-->

#### 通过组织措施引导行为

<!-- English original
Look for ways to nudge new users to adopt better (and hopefully less toil-intensive) alternatives. In this vein, Moira required escalations for new share or quota requests and recognized users who retired their shares. It’s also important to provide good documentation around service setup, best practices, and when to use your service. Google teams frequently employ codelabs or cookbooks that teach users how to set up and use their service for common use cases. As a result, most user onboarding doesn’t require help from the team that <a id="ref-idm140087957036384"></a>owns the <a id="ref-idm140087957027728"></a>service.<a id="ref-idm140087957033952"></a>
-->

寻找方法来推动新用户采用更好（并且希望更少的琐碎事务密集型）替代方案。在这方面，Moira 要求对新的股票或配额请求进行升级，并认可退出其股份的用户。提供有关服务设置、最佳实践和何时使用服务的良好文档也很重要。Google 团队经常使用 Codelabs 或 Cookbooks 来教用户如何设置和使用其服务以用于常见用例。因此，大多数用户入职不需要 <a id="ref-idm140087957036384"></a> 拥有 <a id="ref-idm140087957027728"></a> 服务的团队的帮助。<a id="ref-idm140087957033952"></a>

<!-- English original
<a id="ref-conclusion-id00021"></a>
-->

<a id="ref-conclusion-id00021"></a>

<!-- English original
<a id="sec-59"></a>
-->

<a id="sec-59"></a>

<!-- English original
## Conclusion
-->

## 结语

<!-- English original
At minimum, the amount of toil associated with running a production service grows linearly with its complexity and scale. Automation is often the gold standard of toil elimination, and can be combined with a number of other tactics. Even when toil isn’t worth the effort of full automation, you can decrease engineering and operations workloads through strategies like partial automation or changing business processes.
-->

至少，与运行生产服务相关的琐碎事务数量随着其复杂性和规模线性增长。自动化通常是消除琐碎事务的黄金标准，并且可以与许多其他策略相结合。即使琐碎事务不值得完全自动化的努力，你也可以通过部分自动化或更改业务流程等策略来减少工程和运维工作负载。

<!-- English original
The patterns and methods for eliminating toil described in this chapter can be generalized to work for a variety of other large-scale production services. Eliminating toil frees up engineering time to focus on the more enduring aspects of services, and allows teams to keep manual tasks at a minimum as the complexity and scale of modern service architectures continue to increase.
-->

本章中描述的消除琐碎事务的模式和方法可以推广到适用于各种其他大型生产服务。消除琐碎事务可以节省工程时间来专注于更持久的服务方面，并允许团队在现代服务架构的复杂性和规模不断增加的情况下保持手动任务的最低限度。

<!-- English original
It’s important to note that eliminating toil isn’t always the best solution. As mentioned throughout this chapter, you should consider the measurable costs associated with identifying, designing, and implementing processes or automation solutions around toil. Once you identify toil, it’s crucial to determine when toil reduction makes sense, using metrics, return on investment (ROI) analysis, risk assessment, and iterative development.
-->

重要的是要注意，消除琐碎事务并不总是最好的解决方案。正如本章中提到的，你应该考虑与围绕琐碎事务进行流程或自动化解决方案的识别、设计和实施相关的可衡量成本。一旦你确定了琐碎事务，确定琐碎事务减少何时有意义，使用指标、投资回报（ROI） 分析、风险评估和迭代开发至关重要。

<!-- English original
Toil usually starts small, and can rapidly grow to consume an entire team. SRE teams must be relentless in eliminating toil, because even if the task seems daunting, the benefits usually exceed the costs. Each of the projects we described required perseverance and dedication from its respective teams, who sometimes battled skepticism or institutional resistance, and who always faced competing high priorities. We hope these stories encourage you to identify your toil, quantify it, and then work toward eliminating it. Even if you can’t invest in a big project today, you can start with a small proof of concept that can help change your team’s willingness to deal with toil.<a id="ref-idm140087957017664"></a>
-->

琐碎事务通常从很小的开始，并且可以迅速发展以消耗整个团队。SRE 团队在消除琐碎事务方面必须不懈，因为即使任务看起来令人生畏，收益通常也超过成本。我们描述的每个项目都需要各自团队的毅力和奉献精神，他们有时会与怀疑论或制度抵抗作斗争，并且总是面临着相互竞争的优先事项。我们希望这些故事能鼓励你识别你的琐碎事务，量化它，然后努力消除它。即使你今天不能投资一个大项目，你也可以从一个小的概念证明开始，这可以帮助你改变团队应对琐碎事务的意愿。<a id="ref-idm140087957017664"></a>

<!-- English original
## Notes
-->

## 注释

<!-- English original
<a id="ref-ch06fn1"></a><sup>[1](#ref-ch06fn1-marker)</sup> Whether something is automatable is the most subjective characteristic listed here; your perspective will evolve as you gain experience by automating away toil. A problem space that once seemed intractable (or too risky) will become feasible once you get comfortable with “letting the robots do the work.”
-->

<a id="ref-ch06fn1"></a><sup>[1](#ref-ch06fn1-marker)</sup> 某物是否可自动化是此处列出的最主观特征；随着你通过自动化琐碎事务获得经验，你的视角将不断发展。一旦你对“让机器人完成工作”感到舒服，一个曾经看似棘手（或风险太大）的问题空间将变得可行。

<!-- English original
<a id="ref-ch06fn2"></a><sup>[2](#ref-ch06fn2-marker)</sup> Some engineers do not mind working on toil for a prolonged period—not everyone’s tolerance threshold for toil is the same. Over the longer term, toil causes career stagnation while promoting burnout-induced turnover. A certain level of toil is unavoidable, but we recommend reducing it where feasible—for the health of the team, the service, and individuals alike.
-->

<a id="ref-ch06fn2"></a><sup>[2](#ref-ch06fn2-marker)</sup> 一些工程师不介意在琐碎事务上长时间工作——并非每个人对琐碎事务的容忍阈值都是一样的。从长远来看，琐碎事务会导致职业停滞，同时促进倦怠引起的更替。一定程度的琐碎事务是不可避免的，但我们建议在可行的情况下将其减少——对团队、服务和个人的健康状况。

<!-- English original
<a id="ref-ch06fn3"></a><sup>[3](#ref-ch06fn3-marker)</sup> In other words, if a service and its nine dependencies each have 99.99% availability, the aggregate availability of the service will be 0.9999<sup>10</sup> = 99.9%. For further reading on how dependencies factor into service availability, see [“The Calculus of Service Availability”](http://queue.acm.org/detail.cfm?id=3096459).
-->

<a id="ref-ch06fn3"></a><sup>[3](#ref-ch06fn3-marker)</sup> 换句话说，如果一个服务及其九个依赖项各有 99.99% 的可用性，该服务的总可用性将为 0.9999<sup>10</sup> = 99.9%。有关依赖关系如何影响服务可用性的进一步阅读，请参阅 [“服务可用性的计算”](http://queue.acm.org/detail.cfm?id=3096459)。

<!-- English original
<a id="ref-ch06fn4"></a><sup>[4](#ref-ch06fn4-marker)</sup> Of course, you won’t be able to handle some one-off cases via self-service (“you want a VM with <em>how</em> much RAM?”), but aim to cover the majority of use cases. Moving 80–90% of requests to self-service is still a huge reduction in workload!
-->

<a id="ref-ch06fn4"></a><sup>[4](#ref-ch06fn4-marker)</sup> 当然，你将无法通过自助服务处理一些一次性案例（“你想要一个具有 <em>how</em> 内存的 VM？”），但旨在涵盖大多数用例。将 80-90% 的请求转移到自助服务仍然大大减少了工作量！

<!-- English original
<a id="ref-ch06fn5"></a><sup>[5](#ref-ch06fn5-marker)</sup> In short, moving away from individual specialized devices toward a fleet of devices with a common interface. See [“Case Study 1: Reducing Toil in the Datacenter with Automation”](#ref-case_study_1_reducing_toil_in_the_datacen) for a detailed explanation of this analogy.
-->

<a id="ref-ch06fn5"></a><sup>[5](#ref-ch06fn5-marker)</sup> 简而言之，从单独的专用设备转向具有通用接口的设备群。有关此类比的详细说明，请参见 [“案例研究 1：通过自动化减少数据中心中的琐碎事务”](#ref-case_study_1_reducing_toil_in_the_datacen)。

<!-- English original
<a id="ref-ch06fn6"></a><sup>[6](#ref-ch06fn6-marker)</sup> A line card is a modular component that usually provides multiple interfaces to the network. It is seated in the backplane of a chassis along with other line cards and components. Modular network switches consist of a chassis that includes a backplane, power entry modules, control card module, and one or more line cards. Each line card supports network connections either to machines or other line cards (in other switches). As with a USB network interface adapter, you can replace any line card without powering down the whole switch, provided the line card has been “drained,” meaning that the other interfaces have been told to stop sending traffic to it.
-->

<a id="ref-ch06fn6"></a><sup>[6](#ref-ch06fn6-marker)</sup> 线卡是一个模块化组件，通常提供多个网络接口。它和其他线卡及组件一起插在机箱背板上。模块化网络交换机的机箱内装有背板、电源输入模块、控制卡模块以及一块或多块线卡。每块线卡都能连接机器或其他交换机中的线卡。与 USB 网卡一样，只要已经移走线卡上的流量，也就是已通知其他接口停止向它发送流量，就可以更换这块线卡，无须给整台交换机断电。

<!-- English original
<a id="ref-ch06fn7"></a><sup>[7](#ref-ch06fn7-marker)</sup> Bit error rate test: check for unhealthy links before restoring service.
-->

<a id="ref-ch06fn7"></a><sup>[7](#ref-ch06fn7-marker)</sup> 误码率测试：在恢复服务之前检查不健康的链接。

<!-- English original
<a id="ref-ch06fn8"></a><sup>[8](#ref-ch06fn8-marker)</sup> Check for miscabled ports.
-->

<a id="ref-ch06fn8"></a><sup>[8](#ref-ch06fn8-marker)</sup> 检查错误的端口。

<!-- English original
<a id="ref-ch06fn9"></a><sup>[9](#ref-ch06fn9-marker)</sup> Piper is Google’s internal version control system. For more information, see Rachel Potvin and Josh Levenberg, “Why Google Stores Billions of Lines of Code in a Single Repository,” <em>Communications of the ACM</em> 59, no. 7 (2016): 78–87, [<em>http://bit.ly/2J4jgMi</em>](http://bit.ly/2J4jgMi).
-->

<a id="ref-ch06fn9"></a><sup>[9](#ref-ch06fn9-marker)</sup> Piper 是 Google 的内部版本控制系统。有关更多信息，请参阅 Rachel Potvin 和 Josh Levenberg，“为什么 Google 将数十亿行代码存储在单个存储库中”，<em>ACM</em> 59 的通讯。7 (2016): 78–87, [<em>http://bit.ly/2J4jgMi</em>](http://bit.ly/2J4jgMi)。

<!-- English original
<a id="ref-ch06fn10"></a><sup>[10](#ref-ch06fn10-marker)</sup> Google also has scalable self-service Git hosting for code that doesn’t live in Piper.
-->

<a id="ref-ch06fn10"></a><sup>[10](#ref-ch06fn10-marker)</sup> Google 还为不存在于 Piper 的代码提供了可扩展的自助服务 Git 托管。

<!-- English original
<a id="ref-ch06fn11"></a><sup>[11](#ref-ch06fn11-marker)</sup> [Beyond Corp](https://cloud.google.com/beyondcorp/) is an initiative to move from a traditional perimeter-based security model to a cryptographic identity-based model. When a Google laptop connects to an internal Google service, the service verifies trust through a combination of a cryptographic certificate identifying the laptop, a second factor owned by the user (such as a USB security key), the client device config/state, and the user’s credentials.
-->

<a id="ref-ch06fn11"></a><sup>[11](#ref-ch06fn11-marker)</sup> [Beyond Corp](https://cloud.google.com/beyondcorp/) 是一项从传统的基于外围的安全模型转变为基于加密身份的模型的计划。当一台 Google 笔记本电脑连接到内部 Google 服务时，该服务会通过一个识别笔记本电脑的加密证书、用户拥有的第二个因素（例如 USB 安全密钥）、客户端设备配置/状态和用户的凭据来验证信任。

<!-- English original
<a id="ref-ch06fn12"></a><sup>[12](#ref-ch06fn12-marker)</sup> x20 is an internal globally shared, highly available filesystem with POSIX-like filesystem semantics.
-->

<a id="ref-ch06fn12"></a><sup>[12](#ref-ch06fn12-marker)</sup> X20 是一个内部全局共享的高可用性文件系统，具有类似 POSIX 的文件系统语义。
