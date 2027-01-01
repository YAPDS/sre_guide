{
  "title": "第 22 章　不同环境中的 SRE",
  "heading": "第 22 章　不同环境中的 SRE",
  "weight": 35,
  "translationKey": "sre-2e/22-sre-in-diverse-environments",
  "original": false,
  "math": false,
  "previous": "21-how-ai-supports-sre",
  "following": "23-future-of-sre"
}

> **机器翻译**：本页为机器翻译初稿，部分内容已校订。 [参与人工审校](https://github.com/YAPDS/sre_guide/issues/35)

<!-- English original
# Chapter 22. SRE in Diverse Environments
-->


<!-- English original
<a id="ref-ch22"></a>
-->

<a id="ref-ch22"></a>

<!-- English original
*By Ana Oprea, Chris Jones, Derek Remund, Hannes Eder, Ian Schlesinger, Joanna Wijntjes, and Yuri Grinshteyn<br> with Carmela Quinito*
-->

*作者：Ana Oprea、Chris Jones、Derek Remund、Hannes Eder、Ian Schlesinger、Joanna Wijntjes、Yuri Grinshteyn<br>协作者：Carmela Quinito*

<!-- English original
The SRE approach pioneered at Google—which applies software engineering to production problems—has proven to be sufficiently effective to attract interest from organizations in many industries. We start this chapter by exploring a common situation: What if you’re the first SRE at a small company, or considering hiring one? Where do you start? How do you improve or maintain service reliability without succumbing entirely to operational work and toil?
-->

SRE 方法在 Google ——适用于软件工程生产问题——已证明足够有效，可吸引许多行业组织的兴趣。我们首先探索一个共同的情况：如果你是一家小公司的第一个 SRE，或者考虑雇用一个小公司，那么，你从哪里开始？如何改进或维持服务可靠性而不完全服从业务工作和琐务？

<!-- English original
We then address organizations that struggle to replicate or adapt the SRE model due to technical, organizational, or process constraints. After outlining these common challenges, we suggest approaches to improve reliability practices under such conditions.
-->

然后，我们针对那些由于技术、组织或程序限制而努力复制或修改 SRE 模式的组织。在概述这些共同挑战之后，我们建议在这种条件下改进可靠性做法的办法。

<!-- English original
To make these scenarios more concrete, we discuss real-world examples of applying SRE in various environments: a rapidly scaling B2B startup, a multinational bank, a large-scale mortgage lender, and Google’s autonomous driving company, Waymo. Finally, a section on security and privacy explores how SRE skills apply in a different context. While earlier sections detail how SREs communicate or divide tasks with separate organizational functions, this section explores a technical convergence where role boundaries naturally blur to defend the production environment.
-->

为了让这些情景更加具体，我们讨论了现实世界在各种环境中应用 SRE 的例子：快速规模化 B2B 启动，多国银行，大规模抵押贷款，以及 Google 自主驱动公司 Waymo。最后，关于安全和隐私的一节探讨了 SRE 技能如何在不同的背景中应用。虽然前几节详细介绍了 SRE 如何以单独的组织功能进行沟通或分工任务，但本节探索了一种技术趋同，角色界限自然模糊以捍卫生产环境。

<!-- English original
<a id="sec-1"></a>
-->

<a id="sec-1"></a>

<!-- English original
## SRE When Faced with Staffing and Organizational Constraints
-->

## 面临人员与组织限制时的 SRE 实践

<!-- English original
When reading about SRE, it’s easy to get the impression that an SRE team is always large. SRE books (including ours) commonly describe a follow-the-sun on-call model with engineers who are ready and available to respond to any outage, and incident response teams with a dedicated incident commander, communications lead, and operations lead, overseeing a team of engineers working to debug the problem.
-->

阅读关于 SRE 的内容时，很容易得到一个 SRE 团队总是庞大的印象。SRE 书籍（包括我们的书）通常描述一个后续的太阳值班模型，其中工程师已经准备好并可以对任何服务中断做出回应，事件响应团队则有专注的事件指挥官，通信领头，业务领头，监督一组工程师致力于调试问题。

<!-- English original
This can leave you with the impression that an SRE is always accompanied by a large team of stalwart coworkers. Worse, it can leave you with the impression that you can’t do SRE if you don’t have a large team supporting you. This section outlines some of the challenges that small SRE teams face and offers practical advice on how to maximize your impact with fewer people.
-->

这会让你觉得一个 SRE 总是伴随着一个庞大的 Stalwart 同事团队。更糟糕的是，它会给你留下这样的印象：如果你没有一支庞大的队伍支持你，你就不能这样做 SRE。本节概述了小 SRE 团队面临的一些挑战，并就如何用更少的人来发挥最大影响提供了实用的建议。

<!-- English original
<a id="sec-2"></a>
-->

<a id="sec-2"></a>

<!-- English original
### The Solo SRE: Surviving and Scaling SRE in a Startup or as Part of a New, Small Team
-->

### 独自承担 SRE 工作：在初创公司或新成立的小团队中立足并扩大规模

<!-- English original
Google SRE <a id="ref-sre_smtm_chal"></a><a id="ref-tms_sml_scclchlng"></a><a id="ref-sretms_sm_scalchlng"></a>has been around long enough to see valued coworkers leave and start SRE teams at other companies. We’ve had the opportunity to share SRE practices with engineering teams outside Google, and in doing so we’ve learned how challenging it can be to get started without the many tools and frameworks that are available to us internally. But arriving as the first SRE or being on a small team at a company that wants to start doing SRE can be an exciting opportunity to focus on what’s important and make a really measurable contribution.
-->

Google SRE <a id="ref-sre_smtm_chal"></a> <a id="ref-tms_sml_scclchlng"></a> <a id="ref-sretms_sm_scalchlng"></a> 已经绕了足够长的时间，可以看到有价值的同事离开，并在其他公司开始 SRE 团队。我们有机会与 Google 以外的工程团队分享 SRE 的做法，但作为第一个 SRE 或加入一个小团队，在一个想要开始做 SRE 的公司，

<!-- English original
The decision to hire the first SRE is often a reaction to a painful outage—or worse, a series of painful outages. The platform is fragile, release is manual and dependent on human oversight, finances are limited, and everyone is in firefighting mode. The outages may have become public enough that they are hurting the chances of the company being able to survive at all, and someone decides that having an SRE might help. Another common motivation might be that while no dramatic public outages are happening, all available resources are dedicated to keeping a highly fragile service just barely together so that from the outside it appears mostly reliable. In both scenarios, there is extremely little time available to write and deploy new features.
-->

雇佣第一位 SRE 的决定往往是对痛苦服务中断的反应——或更糟，一系列痛苦服务中断。平台脆弱，发布是人工的，依赖人的监督，资金有限，每个人都处于消防模式。服务中断 可能已经足够公开，以至于他们正在伤害公司生存的机会，有人决定拥有 SRE 可能有所帮助。另一个共同动机可能是，虽然没有发生戏剧性的公众服务中断，但所有可用资源都用于维持一种非常脆弱的服务，只是勉强在一起，因此从外部看，它似乎大多是可靠的。在这两种情况下，编写和部署新功能的时间极为有限。

<!-- English original
The reality is that when you are an organization’s first or only SRE, you have several roles. You are the firefighter who steps in during an outage and leads the team back to a stable position. You are the builder who figures out what needs to be added to prevent the next outage from happening, or at least reduce its impact. And you are the evangelist who starts the process of getting everyone on board with a new way of operating. In a larger organization, you would be able to specialize—for example, in observability, storage, or building new tools. As a solo SRE, you own it all. Your stakeholders are the entire engineering team, the product team, and the founders themselves. You must balance restoring production stability (firefighting) with building the automation necessary to stop the fires in the future (engineering).
-->

现实是，当您是组织的第一个或唯一的 SRE 时，您就有几个角色。你是消防员，在 1 个服务中断期间踩进，带领团队回到稳定的位置。由你来决定需要增加什么来阻止下一个服务中断发生，或者至少减少其影响。你是福音派的传教士，他开始让所有人加入，以一种新的操作方式。在更大的组织中，你将能够专门——例如可观测性，存储，或建造新的工具。作为独唱 SRE，你拥有这一切。利益相关方是整个工程团队，产品团队，也是创始人本身。既要恢复生产稳定（消防），又要建设未来灭火（工程）所需的自动化。

<!-- English original
[Table 22-1](#ref-ch22_table_01) compares different aspects of the role of a solo SRE with that of an SRE in a large company.
-->

[表 22-1](#ref-ch22_table_01) 将独唱角色的不同方面 SRE 与大公司 SRE 的角色不同方面进行比较。

<!-- English original
<a id="ref-ch22_table_01"></a>
-->

<a id="ref-ch22_table_01"></a>

<!-- English original
**Table 22-1. Characteristics of the SRE role in different contexts**

|  | **Large company SRE** | **Solo SRE (startup)** |
| --- | --- | --- |
| **Focus** | Adding automation, reducing toil, building and reviewing designs of large-scale systems | Keeping the service running, empowering developers to be as self-sufficient as possible |
| **Pillars** | SLOs, error budgets | Basic observability and deployment safety |
| **Time allocation** | &lt;50% toil, &gt;50% engineering (note that 50% toil is not the target—the more toil gets removed, the more features can be written) | Aggressive prioritization, targets identified with the assistance of SLOs wherever possible; often starts at 80% toil |
-->

**表 22-1. SRE 不同背景角色的特点**

|| **大公司 SRE** | **独奏 SRE （启动）** |
| --- | --- | --- |
| **焦点** | 增加自动化、减少琐务、建造和审查大型系统的设计 | 保持服务运行，赋予开发者尽可能自给自足的能力 |
| **支柱** | SLO, 错误预算 | 基本可观测性和部署安全 |
| **时间分配** | &lt; 50% 琐务，& gt； 50% 工程（ 注意到 50% 琐务 不是目标—— 越多 琐务 被移除，就可以写得越多） | 优先性强，尽可能在 SLO 的协助下确定目标；往往以 80%琐务开始 |

<!-- English original
Next, we’ll explore some guidelines for the lone SRE. They will also be valuable for the manager of that SRE, or someone contemplating whether to<a id="ref-id2897"></a><a id="ref-id2898"></a><a id="ref-id2899"></a> hire or move someone into their company’s first SRE role.
-->

接下来我们将探讨一些孤独者的准则 SRE。对他们经理来说也很有价值 SRE，或者有人考虑是否<a id="ref-id2897"></a><a id="ref-id2898"></a><a id="ref-id2899"></a>公司第一时间雇佣或调动人员 SRE 角色。

<!-- English original
<a id="sec-3"></a>
-->

<a id="sec-3"></a>

<!-- English original
#### Prioritization is key
-->

#### 关键在于确定优先级

<!-- English original
As the lone or <a id="ref-sre_smtm_prtsk"></a><a id="ref-tms_sml_prtsk"></a><a id="ref-sretms_sm_prtsk"></a>first SRE, it is important to acknowledge to yourself that you cannot fix everything at once. You must prioritize with great efficiency, focusing on the tasks that reduce the highest amount of toil or mitigate the largest amount of risk. Make your priority stack, share it around, consider recommendations, and do not add new material without removing other items. When you have a list of priorities:

1. Make your first targets as specific as possible.
2. Choose one of those targets, and say when you will have a design to address it (if a design is necessary) and when it can be cleared.
3. When you clear the target, update the list and show the improvement.
-->

作为孤独或<a id="ref-sre_smtm_prtsk"></a> <a id="ref-tms_sml_prtsk"></a> <a id="ref-sretms_sm_prtsk"></a> 的第一 SRE，重要的是要承认自己不能一时解决一切。你必须高效地确定轻重缓急，注重减少最大数量琐务或减轻最大风险的任务。将您的优先级堆放，共享，考虑建议，不删除其他项目，不添加新材料。当您有优先级列表时 ：

1. 尽可能地确定你的目标
2. 选择其中的目标之一，并说您何时会有一个解决它的设计（如果需要设计），以及何时可以清除。
3. 清除目标时，更新列表并显示改进。

<!-- English original
The sense of accomplishment you experience will encourage you to continue making progress by moving on to the next item on your list.
-->

成就感将鼓励你继续取得进展，继续讨论你清单上的下一个项目。

<!-- English original
Here is a possible prioritization stack for the solo SRE, from most to least urgent (priority zero, or P0, to P3):
-->

以下是独奏 SRE 的可能的排序堆栈，从最紧急到最紧急（优先级 0，或 P0，至 P3 ：

<!-- English original
**Stop the bleeding (P0)**
-->

**止血 （P0）。**

<!-- English original
Immediately stabilize the worst, most frequent failure modes. If the database crashes twice a week, fixing this issue is your primary task, even if it means putting off feature work. Absolutely everyone hates experiencing the same outage over and over. Getting this kind of repeating problem sorted will be a tremendous relief and help to build confidence in your work.
-->

立即稳定最糟糕，最频繁的失败模式。如果数据库每周崩溃两次，解决这个问题是您的首要任务，即使这意味着推迟特性工作。绝对每个人都讨厌经历同样的服务中断 一遍又一遍。解决这种重复的问题将是一个巨大的解脱并有助于建立对你工作的信心。

<!-- English original
**Establish visibility (P1)**
-->

**建立能见度 （P1）**

<!-- English original
You cannot fix what you cannot see. Implementing basic, end-to-end observability is the foundation of everything else in this stack. Don’t let perfect be the enemy of good; use an out-of-the-box solution or what the company has already to get yourself on the road to having visibility into the services that you are responsible for. You’ll be able to improve on this later, when you have more time or help. Concentrate on these areas:
-->

你无法修复你无法看到的事物。执行基本，端对端可观测性是本堆其他一切的基础。也不要让完美成为善的敌人；以后你有更多时间或帮助，集中关注这些领域：

<!-- English original
**Metrics**
-->

**计量**

<!-- English original
Instrument key business and system metrics (latency, error rate, throughput). Strive to move away from situations where your customers are reporting critical problems to you and toward finding the problems first.
-->

仪器关键业务和系统度量衡（延迟，误差率，吞吐量）。努力摆脱客户向您报告重大问题的局面，并首先找到问题。

<!-- English original
**Alerting**
-->

**告警**

<!-- English original
Focus on symptoms, not causes (e.g., “latency is high,” not “CPU is at 90%”). Ensure your alerts are actionable and low-noise. Test new alerts, or at least enable them at the start of the business day, not when you head home for the night.
-->

关注症状，而不是原因（例如，“延迟是高的，”而不是“CPU 是 90%”）。确保您的告警 是可以行动且低噪声。测试新 告警，或者至少让他们在公事日开始时，而不是当你回家过夜时。

<!-- English original
**Logging**
-->

**日志**

<!-- English original
Make a place for the logs to go and a way for them to get there. This could be an Elastic cluster, or even a single machine when you’re getting started. Logs should be written with a clear structure—JSON is nice because it’s both machine- and human-readable. There are good reasons why engineers still love to add print statements when they’re trying to debug a problem, and you want to make it easy for them.
-->

给木头做个地方让他们去这可能是一个弹性集群，甚至一个机器当你开始的时候。日志应该写得清晰的架构——JSON 不错，因为它既可以机器读，也可以人读。工程师们在试图调试一个问题时，仍然喜欢添加打印语句，

<!-- English original
**Automate the scariest task (P2)**
-->

**自动完成最可怕的任务 （P2）**

<!-- English original
Identify the single process that has been causing your new coworkers the most fear, stress, or errors. This process is usually something in the deployment pipeline. Your first major automation project could be making deployment a one-click, rollback-capable, zero-downtime operation. Of these characteristics, being rollback-capable is usually the most important: this makes people more confident about making changes (because you can always roll back) and makes it less likely that people will try to fix forward—a route that can lead to outage upon outage. Automating this high-visibility task will further build confidence in your work.
-->

找出导致你的新同事恐惧、压力或错误的单一过程这个过程通常是部署管道中的东西。您的第一个主要自动化项目可以是使 部署 一次点击，回滚 - 能够，0 - 停机时间 操作。在这些特征中，作为回滚 - 能力通常是最重要的：这使人们对做出改变更加有信心（因为你总是可以回滚），并且使人们更不可能尝试向前定型——这条路线可以导致服务中断在服务中断上。实现这项高可见度任务的自动化，将进一步树立你的工作信心。

<!-- English original
**Developer self-service (P3)**
-->

**开发者自助服务 （P3）**

<!-- English original
Instead of fixing every developer-raised issue, invest time in creating tools and documentation that allow the development teams to handle routine tasks themselves. This is how you scale your impact without scaling your headcount.
-->

与其解决每个开发者提出的问题，不如投入时间，创造工具和文件，使开发团队能够自己处理日常任务。这就是你如何在不计算人口的情况下扩大你的影响。

<!-- English original
Careful prioritization of the<a id="ref-id2900"></a><a id="ref-id2901"></a><a id="ref-id2902"></a> tasks in this stack will enable you to start tackling some of the deficits of being a one-person SRE team right from the start.
-->

在此堆中仔细排列<a id="ref-id2900"></a><a id="ref-id2901"></a><a id="ref-id2902"></a>的任务，将使您能够从一开始就开始解决成为一人 SRE 团队的一些缺陷。

<!-- English original
<a id="ref-ch22_the_first_ninety_days"></a>
-->

<a id="ref-ch22_the_first_ninety_days"></a>

<!-- English original
<a id="sec-4"></a>
-->

<a id="sec-4"></a>

<!-- English original
#### The first 90 days
-->

#### 最初的 90 天

<!-- English original
Start with <a id="ref-id2903"></a><a id="ref-id2904"></a><a id="ref-id2905"></a>simple, centralized observability. You don’t want or need a million dashboards—what you need are answers to a handful of questions about the service you are responsible for:

- Is it down? Check for pings and health checks.
- Is it slow? Check for latency metrics at the edge.
- Is it broken? Check for error rates or status codes.
- Is it driving users away? Check whether a bug or missing feature is frustrating them.
-->

以<a id="ref-id2903"></a><a id="ref-id2904"></a><a id="ref-id2905"></a>简，集中可观测性开始。需要的只是回答关于你所负责的服务的几个问题：

- 下来了吗？检查一下小便和健康状况
- 慢吗？检查延迟 边边的度量衡。
- 断了吗？检查错误率或状态代码。
- 是驱使用户离开的吗？检查是否有错误或缺失特性会让他们沮丧。

<!-- English original
Use a lightweight integrated toolset (a single-vendor or open source solution is desirable here) that centralizes logs, metrics, and traces. Avoid putting yourself in the position of having to integrate multiple disparate systems—this kind of integration work is toil you can’t afford at this juncture.
-->

使用轻量级集成工具集（此处宜使用单向式或开源式解决方案），集中日志，度量衡和痕迹。避免把自己置于必须整合多个不同系统的地位，这种整合工作是琐务，你目前负担不起。

<!-- English original
<a id="sec-5"></a>
-->

<a id="sec-5"></a>

<!-- English original
#### Leveraging AI for help
-->

#### 借助 AI 获得帮助

<!-- English original
AI-powered <a id="ref-id2906"></a><a id="ref-id2907"></a><a id="ref-id2908"></a>tools can be a great assistant to someone attempting to jump-start a new SRE team. You can use these tools to automatically analyze the centralized logs, metrics, and traces that you are gathering.
-->

AI- 动力 <a id="ref-id2906"></a> <a id="ref-id2907"></a> <a id="ref-id2908"></a> 工具可以成为试图跳跃启动新 SRE 团队的出色助手。你可以使用这些工具来自动分析你正在收集的集中日志，度量衡和痕迹。

<!-- English original
By analyzing historical performance data from your metrics, AI tools can help identify baseline performance for key indicators such as latency and availability. This data-driven approach can provide realistic starting points for SLOs, reflecting actual service behavior and user experience; you can then refine these over time.
-->

通过分析您测量值的历史性能数据，AI 工具可以帮助确定关键指标的基准性能，如延迟和可用性。这种数据驱动的方法可以为 SLO 提供现实的起点，反映实际的服务行为和用户体验；然后可以随着时间的推移加以完善。

<!-- English original
Natural language processing capabilities within AI tools can be applied to user feedback, support tickets, or error message patterns to gauge user frustration (“Is it driving users away?”), offering insights beyond traditional metrics. The goal is to leverage AI to surface actionable answers from your observability data, reducing the need for extensive manual integration, dashboard proliferation, and guesswork in SLO definition.
-->

AI 工具内的自然语言处理能力可以应用于用户反馈，支持票，或错误消息模式，以衡量用户的挫折度（“它是否驱使用户离去？”），提供超出传统度量的见解。目标是利用 AI 从你的可观测性数据中浮出可操作的答案，减少在 SLO 定义中大量人工集成，仪表板扩散，以及猜想工作等需要。

<!-- English original
<a id="sec-6"></a>
-->

<a id="sec-6"></a>

<!-- English original
#### Playbooks
-->

#### 操作手册

<!-- English original
Playbooks can be <a id="ref-sre_smtm_plybks"></a><a id="ref-tms_sml_plybks"></a><a id="ref-sretms_sm_plybks"></a><a id="ref-plyboks"></a>surprisingly controversial, and for some people, the idea of taking time to work on them when there are so many fires to fight seems like a bad use of time. However, well-written playbooks can serve multiple purposes. They help people fix problems when you are away, facilitate new hire onboarding, and can function as pseudocode for future automation—you write down, test, and fix up your playbook, and it becomes version one of the automation needed to address the problem going forward. It can be frustrating to have an outage where you know what mitigation is required, but no one knows how to perform it because the one person who does is on vacation, or is in the hospital, or has left the company. If you have put in the time to ensure that there is a straightforward way to roll your service back to a known good version, you also need to put in the time to ensure that other people know how to do the actual work—possibly at 2 a.m., when they are not at their most alert.
-->

游戏本可以有<a id="ref-sre_smtm_plybks"></a><a id="ref-tms_sml_plybks"></a><a id="ref-sretms_sm_plybks"></a><a id="ref-plyboks"></a>令人惊讶的争议，对有些人来说，在有这么多的火灾需要战斗时花时间来进行游戏的想法似乎是一个对时间的不善利用。然而，写得很好的游戏本可以服务于多种目的。它们帮助人们在您离开时解决问题，方便新聘的上岗，并且可以做为未来的自动化的假码—— 你写下来，测试，并修复您的游戏本，它成为解决未来问题所需的自动化版本之一。拥有一个服务中断你知道需要什么缓解措施，但没有人知道如何执行，因为做这件事的人正在度假，或者在医院里，或者已经离开公司。如果你已经投入时间来确保有直接的方法将你的服务恢复到已知的好版本，你还需要投入时间确保其他人知道如何实际工作——也许在凌晨 2 点，当他们不尽到最大的时候告警。

<!-- English original
Start by creating playbooks for the five most recent outages (e.g., “database reads/writes are too slow,” “API is serving 500s,” or “failed deploy”). Write these playbooks for the non-SRE, because if you are on a small team, it may very well not be an SRE trying to follow the steps. Make the playbook useful to people in different roles who want to help recover the service—say, a developer who has discovered that they introduced a problem, or an operations person who was paged. This playbook is your opportunity to empower developers and other skilled personnel.
-->

首先为最近五本服务中断创建游戏本（例如“读/写数据库太慢，”“API 正在服务 500s，”或“未部署”）。为非 SRE 人写这些剧本，因为如果你在一支小队中，很可能不是 SRE 试图遵循步骤。使游戏手册对不同角色想要帮助恢复服务的人有用——例如，发现他们带来了问题的开发者，或被呼叫的操作人员。这本游戏本是您赋予开发者和其他熟练人员权力的机会。

<!-- English original
One of the first wins you can get from a nicely written playbook is the ability to delegate initial troubleshooting and diagnosis to the larger team: the playbook walks someone from that team through initial checks about the problem. It should also inspire you to create a good usable toolset—if you have a tiny bash script that works on any and all problems you are debugging, productionize the key elements of that script so that other people can share in the work. The team may still need to escalate to you, but when they do, they will have already completed initial troubleshooting, saving you time and effort. Once the outage is resolved, you can make updates that will get the team closer to being able to resolve the problem without needing to escalate to you at all.
-->

游戏手册能给大团队分配初步的故障解析和诊断能力，这是第一个从写得很好的游戏手册中获得的胜利之一：游戏手册通过初步检查问题，将某个人从团队中带出。也可以启发你创造出一个有用的工具，如果你有一个小小的击球脚本，它能解决你正在调试的任何问题，制作那个脚本的关键元素，让其他人可以分享这部作品。团队可能需要升级到你们，但一旦升级，他们就已经完成了初步的故障排除，节省了你们的时间和精力。服务中断一旦解决，就可以进行更新，使团队更接近于解决问题而无需升级到你身上。

<!-- English original
As you learn more about how to operate the service, and as changes are made to the service, playbooks can become outdated. Establish a culture of making small, fast improvements as they are observed, and be sure to solicit feedback on what needs to be made clear. For example, a team might be experiencing a rollout that gets into a failure mode that, while not service-impacting, is frustrating. In this situation, you can create a playbook showing on-callers how to fix the problem, and then iterate and make improvements as different people encounter the problem.
-->

随着你更多地了解如何操作服务，随着服务的变化，游戏本可能过时。建立观察时快速小幅改进的文化，确保征求对需要明确内容的反馈。例如，一个团队可能正经历一个推出，进入失败模式，虽然不会影响服务，但令人沮丧。在这种情况下，你可以创建一本游戏本，显示随叫随到的人如何解决问题，然后随着不同人遇到问题而提拔和改进。

<!-- English original
If you successfully engage the team in creating playbooks, you can leverage an LLM to make them findable and interactive. Retrieval-augmented generation lets you index your playbook library so that when an incident occurs, you don’t have to sift through documents manually; you can ask what the steps are to roll back a specific deployment, effectively transforming your static playbook into a queryable knowledge database and speeding up your incident response.
-->

如果成功让团队参与创建游戏本，可以杠杆作用一个大语言模型，使其可以找到并互动。获取的代代让您索引您的游戏本库，这样当事件发生时，您不必手动筛选文档； 您可以询问将一个特定的 部署 退后的步骤是什么，将您的静态游戏本有效转换为可查询的知识数据库，并加速您的 事件响应。

<!-- English original
The playbooks should become important resources during outages. You’ll want to identify a low-overhead way to ensure the most important information is available even when the service is completely unreachable. There are a number of ways to handle that (GitHub repo, panic package on a local machine, offline compilations). Identify what makes the most sense for your situation and target the most critical information so that<a id="ref-id2909"></a><a id="ref-id2910"></a><a id="ref-id2911"></a><a id="ref-id2912"></a> it is available when you need it.
-->

游戏本应该成为重要资源在服务中断期间。提供最关键的信息，即便服务完全无法提供。有许多方法可以处理（GitHub repo，本地机上的恐慌包，离线编译）。确定什么对您的处境最合理，并瞄准最关键的信息，以便<a id="ref-id2909"></a><a id="ref-id2910"></a><a id="ref-id2911"></a><a id="ref-id2912"></a>在您需要时可以使用。

<!-- English original
<a id="sec-7"></a>
-->

<a id="sec-7"></a>

<!-- English original
#### Scaling yourself
-->

#### 提高个人工作效率

<!-- English original
You are just <a id="ref-sre_smtm_cloab"></a><a id="ref-tms_sml_cloab"></a><a id="ref-sretms_sm_colab"></a><a id="ref-colabor"></a>one person. You don’t have two times six people in an on-call rotation nicely arranged across two time zones.<sup><a id="ref-id2913-marker"></a>[1](#ref-id2913)</sup> You may be the only SRE at a company preparing for an important launch. As discussed previously, it is likely that you were hired after a bad outage, so it’s a high-pressure situation and everyone around you has expectations. In these conditions, it’s going to be really important for you to scale yourself.
-->

你只是<a id="ref-sre_smtm_cloab"></a><a id="ref-tms_sml_cloab"></a><a id="ref-sretms_sm_colab"></a><a id="ref-colabor"></a>一个人。在一个轮值中，你没有两乘六人，他们可以很好地在两个时区进行旋转。<sup><a id="ref-id2913-marker"></a>[1](#ref-id2913)</sup> 你可能是一家公司中唯一一个准备重要发布的 SRE。刚才说到，你可能因为一次大事故被雇用服务中断如此，这才是高压状况，而你周围的每个人都有期望。面对这些条件，你必须自我提升。

<!-- English original
Your initial SLOs and SLIs need to be focused on the most critical user-facing parts of the service. While the core implementation is going to be like that at a much larger company, it will distill down the results into something very focused. To address the priority items outlined in [“The first 90 days”](#ref-ch22_the_first_ninety_days), identify the critical user journeys and set up a prober service to measure important SLIs like availability, latency, throughput, and errors.
-->

您的初始 SLO 和 SLI 需要专注于服务中最关键的用户化部分。核心执行方式在更大的公司中会是这样，它将把结果提炼成一个非常集中的东西。解决[“头 90 天”](#ref-ch22_the_first_ninety_days)中概述的优先项目，确定关键用户路径，并设置一个 Prober 服务，以衡量重要的 SLI 像可用性，延迟，吞吐量，以及错误。

<!-- English original
Once your SLOs are accurately defined, you can use them as a reference to determine whether a filed bug requires immediate action or if the SLO needs adjustment. These checks will provide a foundation that you can refine and improve on and share with your team and partners.
-->

一旦准确定义了您的 SLO，您就可以使用它们作为参考，以确定一个已存档的 bug 是否需要立即行动，或者是否 SLO 需要调整。这些检查将为你完善、改进和分享团队和合作伙伴提供一个基础。

<!-- English original
At a company of any size, it’s important to build a culture of cooperation with the developers. However, this is especially important when you are the single SRE, or an SRE in a small team without round-the-clock coverage, as developers are best positioned to help you improve the reliability of the service. SREs have a reputation for saying “no” a lot, but they also have a reputation for showing up when a confusing and upsetting outage is in progress and doing the work required to create order, apply mitigation, and (eventually) build understanding. Make yourself someone who enables rather than blocks other people, and the team and culture will thrive. Be on the lookout for cleaner, easier solutions and for complexity that might cause problems as the feature evolves. Writing and supporting code at a startup can be a big trade-off game: do we build this time-consuming, robust solution, or do we choose this simpler but much faster solution? Both of these options have value, and if you create a culture of cooperation with the product development team, you can balance the options together and make better choices.
-->

与开发商合作的文化很重要。然而，这在你是单曲 SRE，或者在没有全天候覆盖的小型团队中 SRE，因为开发者最适合帮助你提高服务的可靠性，因此这一点尤为重要。SRE 有许多人说“不”，但他们也有名声，当一个混乱和令人沮丧的服务中断正在发生时，他们也出现了，他们做了创造秩序、实行缓解和（最终）建立理解所需的工作。让自己成为能帮助而不是阻碍他人的人，团队和文化将蓬勃发展。注意更清洁、更简单的解决方案，注意随着特征的发展而可能造成问题的复杂问题。启动时写和辅助代码可以是大权衡游戏：我们是构建这个耗时，稳健的解决方案，还是选择这个简单但更快的解决方案？这两个选项都有价值，如果你与产品开发团队创造合作文化，你就可以将选项结合起来平衡，做出更好的选择。

<!-- English original
You can establish an on-call rotation composed of the development team and yourself. You have the additional goal of collecting information about what fails and making improvements to observability and SLOs, but the product development team is most likely to know that the problem happening today is the result of a bug in the code they wrote the day before. Being part of a shared on-call rotation is a great opportunity to evangelize SRE norms. If there is an outage, you can take on the role of incident manager and demonstrate a calm, effective way to organize the debugging and mitigation. After the outage, you can determine the causal factors, publish the postmortem internally, and get feedback on proposed action items.
-->

可以建立值班由开发团队和自己组成的轮换。你还有额外的目标，即收集失败信息，并对可观测性和 SLO 进行改进，但产品开发团队最有可能知道今天发生的问题，是他们前一天所写代码中的错误的结果。成为共享轮值的一部分，是传福音 SRE 规范的绝佳机会。如果有服务中断，你可以承担事件管理者的角色，并展示一种平静，有效的方法来组织调试和缓解。服务中断之后，可以确定因果因素，在内部公布事后复盘，并获得对拟议行动项目的反馈。

<!-- English original
An important part of collaboration can be reviewing each other’s work. We recommend implementing a code review process even if people do some (or a lot of) initial complaining. A culture of code review is self-reinforcing, getting people accustomed to the idea that having an extra set of eyes on a change is not a drag on velocity but an additional way to spot problems. It’s helpful to point out here that reliability actually *improves* velocity, because developers have fewer outages that demand their time. Buggy code submitted fast that needs to be rolled back is an even greater drag.
-->

协作的一个重要部分是审查彼此的工作。我们建议实施一个代码审查程序，即使人们做了一些（或很多）最初的抱怨。代码审查的文化是自我强化，让人们习惯于对变化多留一副眼球的想法，这并非是拖着速度，而是发现问题的额外方式。可靠性其实是*改进*速度，因为开发者需要时间的服务中断较少。快速提交需要回滚的 Buggy 代码是一个更大的拖曳。

<!-- English original
A review process can be the start of growing an SRE culture, and in the case of the solo SRE, it can be the beginning of growing your team. A review provides the following benefits:

- At least one other person knows about the change that was just introduced, even if they miss the bug that just got written. They’ve signed off on the change, so they share in the responsibility for what happens next.
- Junior engineers learn from reviewing code written by senior engineers, and senior engineers reviewing code written by juniors can provide coaching.
- A reviewer can provide helpful suggestions, such as adding unit tests to the code.
- A reviewer can catch problems, even if it’s only one problem in five pull requests.
-->

审阅过程可以是成长一种 SRE 文化的开始，对于独奏 SRE，也可以是成长你的团队的开始。一项审查提供以下好处：

- 至少还有一个人知道刚刚引入的改变，即使他们错过了刚刚被写入的 bug。也因此分担下个事件的责任。
- 初级工程师从审查高级工程师编写的代码学习，高级工程师审查初级工程师编写的代码可以提供辅导。
- 审查者可以提供有益的建议，比如在代码中添加单位测试。
- 评论员可以抓住问题，

<!-- English original
Many tools and automated checks can identify problems with a pull request before it is submitted. Increasingly, AI can also be leveraged to check for both common and uncommon failures. As the first SRE, or the person starting the SRE team, an important job will be to establish code review norms and get the developers out of a mode where they submit whatever they want, whenever they want, without anyone else looking at it. Instead, SREs and developers should write up change requests with clear descriptions and send them to a peer for review.
-->

许多工具和自动检查可以在提交拉动请求之前识别出问题。AI 也越来越能够利用它来检查常见和不寻常的失败。作为第一个 SRE，或发起 SRE 团队的人，一个重要的工作将是建立代码审查规范，让开发者摆脱一个模式，让他们随时随地提交任何他们想要的东西，而没有人会看。相反，SRE 和开发者应该写出带有清晰描述的更改请求，并把它们送到一个同行审查。

<!-- English original
You can use AI to help vet changes; however, at this stage of your development, make it a goal that all changes are reviewed by at least one other human. This will help catch errors and move you toward a culture of accountability. As you mature your service operations by defining SLOs, integrating them into monitoring, and building trust in consistently meeting them, you can judiciously reduce human oversight, confident that any service<a id="ref-id2914"></a><a id="ref-id2915"></a><a id="ref-id2916"></a><a id="ref-id2917"></a> degradations will be rapidly detected and mitigated.
-->

您可以使用 AI 帮助审查变化；然而，在你的发展的这一阶段，使其成为一个目标，即所有的变化至少由另一个人来审查。这将有助于发现错误，并促使你走向问责文化。随着您通过定义 SLO，整合到监控中，以及建立对持续满足它们的信任来完成服务业务，您可以明智地减少人类监督，相信任何服务<a id="ref-id2914"></a><a id="ref-id2915"></a><a id="ref-id2916"></a><a id="ref-id2917"></a>退化都会被快速检测和缓解。

<!-- English original
<a id="sec-8"></a>
-->

<a id="sec-8"></a>

<!-- English original
### SRE Applied in Hybrid and Legacy Environments
-->

### 混合环境与遗留环境中的 SRE 实践

<!-- English original
In the software industry, “hybrid and legacy” typically refers to siloed <a id="ref-id2918"></a><a id="ref-id2919"></a>environments with a mix of internally developed software and acquired systems or components. As other enterprises—especially those operating in legacy or hybrid environments—attempt to adopt SRE principles and practices, they typically face challenges in two major areas. The first is the constraints imposed by organizational structures, processes, access models, and related requirements. The second is technical and environmental limitations. This section provides suggestions for how to tackle these challenges in your own environment and context.
-->

在软件行业，"hybrid and legision"一般指有内部开发的软件和获得的系统或组件混合的仓储<a id="ref-id2918"></a><a id="ref-id2919"></a>环境。与其他企业——特别是在遗留或混合环境中经营的企业——一样，它们试图采用 SRE 原则和做法，通常在两个主要领域面临挑战。第一是组织结构、程序、准入模式和相关要求造成的限制。第二是技术和环境方面的限制。本节就如何在自己的环境和背景下应对这些挑战提出建议。

<!-- English original
<a id="sec-9"></a>
-->

<a id="sec-9"></a>

<!-- English original
### Organizational, Process, and Access Constraints
-->

### 组织、流程与访问权限限制

<!-- English original
Bridging the gap between <a id="ref-id2920"></a>security requirements and production stability requires thoughtfully constructed operational boundaries. The tension between these priorities becomes most acute during incidents, when rapid mitigation must be balanced with explicit authorization and auditability.
-->

缩小<a id="ref-id2920"></a>安全要求与生产稳定性之间的差距需要精心构建的作业边界。在事件期间，这些优先事项之间的紧张关系最为严重，因为迅速缓解必须与明确的授权和可审计性相平衡。

<!-- English original
<a id="sec-10"></a>
-->

<a id="sec-10"></a>

<!-- English original
#### Access and authority during incidents
-->

#### 事件期间的访问权与决策权

<!-- English original
To accurately and <a id="ref-inc_sreaccauth"></a>effectively detect, triage, and mitigate a production issue, an engineer responding to the issue requires the following:

- Sufficient visibility into the service, its dependencies, and the underlying infrastructure to understand what’s going on
- Sufficient access to make the changes to these systems that are needed to mitigate an ongoing incident
-->

为了准确和<a id="ref-inc_sreaccauth"></a>有效检测，分解，缓解生产问题，工程师对此问题的回应需要以下几点：设计，设计，设计，设计等。

- 服务、依赖性以及基础基础设施中有足够的可见度，
- 有足够的机会对这些系统进行必要改革，以减轻正在发生的事件

<!-- English original
Google SRE on-callers have the access they need to understand the state of the system itself via metrics, logs, traces, and other debugging information without having to ask for permissions or escalate to another team. As a direct result of a years-long technical and cultural investment in a common production platform and set of tools, they can get similar information for dependencies from the same centralized observability systems without needing to ask other teams to provide it. They can then take the actions necessary to restore their own service to a known good state, such as rolling back a bad configuration or code change, or redirecting traffic around physical network or infrastructure issues. They can even take actions for services they don’t own directly by temporarily escalating their own privileges or (more commonly) by preparing a rollback of a bad change and sending it to the service owners. If they make a mistake at any point, they are not personally held responsible for making the outage worse, and therefore they feel safe doing what they deem to be best in the moment.
-->

Google SRE 待命人员可以通过测量，日志，痕迹等调试信息，了解系统本身的状态，而无需请求许可或升级至另一组。由于对共同生产平台和成套工具进行了多年的技术和文化投资，他们可以从同一集中化可观测性系统获得类似依赖性的信息，而无需要求其他团队提供。然后，他们可以采取必要的行动，恢复他们自己的服务，以恢复已知的良好状态，例如将一个不良的配置或代码更改倒转，或者围绕物理网络或基础设施问题调整交通方向。或（更常见的）准备回滚个糟糕的改变，并寄给服务所有者。如果他们在任何时刻都犯了错误，他们不会被个人认为对使服务中断更糟糕负责，因此他们觉得安全地做他们认为是目前最好的一件事。

<!-- English original
We have seen a number of common challenges arising from organizational, legacy, or even regulatory constraints. Incident response personnel in a large network operations center (NOC), for example, may only have permission to inspect the production system at a surface level and may not be able to make changes themselves. The NOC may also be staffed through an outsourcing arrangement, where incident responders are not employees, operate with limited access, and must escalate to in-house teams to gain additional access or make changes.
-->

我们看到组织、遗产、甚至监管方面的限制，产生了一些共同的挑战。事件响应 大型网络操作中心（NOC）的人员，例如可能只有允许在表面水平检查生产系统，可能无法自行进行更改。NOC 还可以通过外包安排配备人员，因为事件应对人员不是员工，行动限制准入，必须升级为内部团队，以获得额外的准入或做出改变。

<!-- English original
In these contexts, SRE principles can improve incident response by formalizing the transition from steady-state operations to active crisis management. One effective approach is to designate an incident commander (IC) with the explicit authority to direct the response, regardless of the organization’s size or existing hierarchy. While the IC may not possess “all-access” technical permissions (the “superpower” to touch every system), they hold the *mandate* to coordinate those who do. For smaller organizations, this may simply mean the IC has the authority to reprioritize the work of any available engineer. To bridge the gap between authority and physical access, define predefined emergency access paths, such as time-bound privilege escalations, that the IC can authorize for responders. Incident commanders bypass organizational silos because the organization grants them full authority for the duration of the incident.
-->

在这种情况下，SRE 原则可以通过正式从稳态行动向积极的危机管理过渡来改进事件响应。一个有效的办法是指定一个事件指挥官 IC（明确有权指示反应，而不论组织的规模或现有的等级）。虽然 IC 人可能没有“所有准入”技术许可（接触每个系统的“超级能力”），但他们持有*任务*来协调那些这样做的人。对于较小的组织来说，这可能只是意味着 IC 有权重新确定任何现有工程师的工作的优先次序。为了弥合权威与实际接触之间的差距，定义预先确定的紧急接触路径，如有时间限制的特权升级，IC 可以授权响应者。事件指挥官 绕过组织仓，因为组织在事件发生期间给予他们全部权力。

<!-- English original
While granting broad system access to engineers accelerates incident resolution, it undeniably introduces a significant attack surface and potential trust problems. To mitigate risks of malice, incompetence, or external coercion, such autonomy must be paired with robust technical guardrails. Organizations can minimize the blast radius of any single individual’s mistakes or malicious actions by implementing least privilege access by default, requiring multiparty authorization (e.g., a two-person rule) for sensitive data access, and maintaining immutable audit logs of all production actions. Create systems that require that every high-level privilege escalation be short-lived, logged, and justified, and use them to empower on-callers to act decisively during outages, while also monitoring and auditing their access to sensitive user data such as chat logs or financial records. At Google, such systems govern, audit, and control all access to production systems, whether during incident response, routine<a id="ref-id2921"></a> troubleshooting, or other operational activities.
-->

虽然允许工程师广泛进入系统可以加速事件解决，但无可否认地带来了重大的攻击表面和潜在的信任问题。为了减少恶意、无能或外部胁迫的风险，这种自主性必须与强大的技术护卫机制相结合。组织可以通过默认实施最少特权访问，要求多方授权（如二人规则）以获取敏感数据，并保持所有生产行动的不可改变的审计记录，从而将任何个人错误或恶意行动的影响范围降到最低。创建系统，要求每个高级特权升级都是短命的，登录的，并且合理，并利用这些系统授权在召唤者在服务中断期间采取果断行动，同时监控和审计他们获取聊天日志或财务记录等敏感的用户数据。Google，此类系统管理，审计，控制所有生产系统的准入，无论是在事件响应，例行<a id="ref-id2921"></a>故障排除，还是其他业务活动期间。

<!-- English original
<a id="sec-11"></a>
-->

<a id="sec-11"></a>

<!-- English original
#### Autonomy and authority to prevent incidents
-->

#### 预防事件所需的自主权与权限

<!-- English original
To improve the reliability <a id="ref-inc_reqrelsup"></a>and supportability of systems over time, engineers who respond to production issues require the following:

- Engineering capacity (time) allocated to postmortems and identifying improvement opportunities. This allocation depends on leadership prioritization.
- Commitment from the teams that own, build, and maintain the service to invest engineering capacity in implementing the resulting action items.
-->

为了提高系统的可靠性<a id="ref-inc_reqrelsup"></a>和随时间推移而支持性，应对生产问题的工程师需要以下内容：技术设计技术设计技术技术工程技术技术设计技术开发技术设计技术应用技术

- 分配给事后复盘的工程能力（时间），并找出改进的机会。这笔拨款取决于领导优先次序。
- 拥有、建设和维持服务的各个团队承诺，将工程能力投入执行由此产生的行动项目。

<!-- English original
In the ideal case, SREs work in partnership with the service owners or developers. They work jointly with product engineers to include reliability considerations in designs and address reliability issues that are uncovered in production. At Google, when this relationship breaks down, SREs are empowered to walk away from the service if they cannot support it while adhering to operational work limits (see [Chapter 7](07-SRE-Engagement-Models.md#ref-ch07)).
-->

在理想的情况下，SRE 与服务所有人或开发商合作。它们与产品工程师合作，将可靠性考虑纳入设计，并解决生产过程中发现的可靠性问题。Google，当这种关系破裂时，SRE 如果在遵守业务工作限制的同时不能支持服务，则有权退出服务（见[第 7 章](07-sre-engagement-models.md#ref-ch07)。

<!-- English original
The ability to walk away may not be possible in your case. In fact, it may be that the engineers charged with production responsibilities are expected to support the service and defend its reliability no matter what happens on the other side of the proverbial fence. One way to improve this scenario can be to run a <a id="ref-id2922"></a>toil audit and use its results to negotiate for time to invest in additional automation. The objective is to quantify the most frustrating and frequent manual tasks. The staff who perform the work can identify and list these tasks, quantify the time savings and other benefits (such as reliability improvements) that might be realized by automating them, and leverage this data with management to budget time for automation work. This approach reframes the issue from a suggestion for change (“we should automate”) or a complaint (“we’re doing too much toil”) to a business justification (“automating X repetitive task gives us Y hours back to work on product features”).
-->

可能你不可能逃脱事实上，无论在谚语围栏的另一边发生什么，负责生产责任的工程师都可望支持这项服务并维护其可靠性。改进这种情景的一种方法是进行<a id="ref-id2922"></a>琐务审计，并利用其结果进行谈判，以便有时间投资增加自动化。目标是量化最令人沮丧和最频繁的人工任务。执行这项工作的工作人员可以确定和列出这些任务，量化时间节省和通过自动化可能实现的其他效益（例如可靠性的提高），并与管理层利用这些数据，为自动化工作编列预算时间。这种办法将问题从改革建议（ " 我们应该自动化 " ）或投诉（ " 我们做得太过分琐务）重新界定为商业理由（ " 自动 X 重复任务使我们有 Y 小时返回产品特性方面的工作 " ）。

<!-- English original
In some cases,<a id="ref-id2923"></a> automation may unlock entirely new use cases that weren’t possible before. Automatically scaling infrastructure to meet user demand is a simple example of what’s possible. Another example is setting up probers to validate application performance and availability—especially while the application is undergoing disaster recovery, chaos testing, or failover testing. Many users perform simple manual validation during a disaster recovery test to confirm that it “worked.” Having reliable SLIs derived from prober traffic against test environments that track application health before, during, and after the test provides a much more complete picture of whether the experiment passed or failed.
-->

某些情况下，<a id="ref-id2923"></a>自动化可能解锁以前不可能的全新使用例。自动缩放基础设施以满足用户需求，另一个例子是设置探测器来验证应用性能和可用性——特别是在应用程序正在进行灾难恢复，混乱测试，或故障测试时。许多用户在灾后恢复测试期间进行简单的人工验证，以确认其“已奏效 ”。可靠 SLI 来源于在测试之前、期间和之后跟踪应用健康情况的测试环境，可以更完整地了解实验是否通过或失败。

<!-- English original
While automation is a core pillar of SRE, it is not a “set and forget” solution that yields immediate time dividends. As noted by Lisanne Bainbridge in her work on the “Ironies of Automation” (see the sidebar [“The Ironies of Automation”](13-Automation-and-Tooling.md#ref-ch13_lessons_from_the_ironies_of_automaton_by_lisanne_bainbridge)), shifting tasks from humans to machines often replaces simple manual work with more complex supervisory and maintenance tasks. Every automated system introduces a new surface area for debugging, integration challenges, and the eventual need for rewrites as the underlying environment evolves. Therefore, the goal of automation isn’t just to eliminate toil but to intentionally trade high-frequency manual labor for the lower-frequency, higher-value work of maintaining the automation itself.
-->

虽然自动化是 SRE 的核心支柱，但这不是一个“设定和遗忘”的解决办法，它会产生即时时间红利。正如 Lisanne Bainbridge 在她关于"自动化的铁冠"（参见侧栏[“自动化的讽刺”](13-automation-and-tooling.md#ref-ch13_lessons_from_the_ironies_of_automaton_by_lisanne_bainbridge)）的作品中所指出的，将任务从人类转移到机器上，往往用更加复杂的监督和维护任务来取代简单的手工工作。每个自动化系统都引入了一个新的表面积来进行调试，集成挑战，以及随着基础环境的演化最终需要重写。自动化的目标不仅仅是消除琐务，而是故意为低频、高价值的工作进行高频人工交易，以维持自动化本身。

<!-- English original
Another approach is to integrate incident responders into the postmortem and action item process. If the support team’s insights fail to translate into system improvements, it is usually because their experiences are not being formalized or recorded as organizational knowledge. This can also occur when the primary responders are disconnected from the product development team and its knowledge. The SRE model uses postmortems as the formal mechanism for closing these gaps and driving systematic change. (See [Chapter 10](10-Incident-Management-and-On-Call.md#ref-ch10) for an in-depth discussion of blameless postmortems.)
-->

另一种方法是将事件应对器整合到事后复盘和行动项目流程中。如果支助组的见解未能转化为系统改进，那通常是因为他们的经验没有正式化或记录为组织知识。当主要响应者与产品开发团队及其知识脱节时，也会发生这种情况。SRE 模式使用事后复盘作为弥补这些差距和推动系统变革的正式机制。（见[第 10 章](10-incident-management-and-on-call.md#ref-ch10)深入讨论无责复盘。

<!-- English original
This focus on learning from incidents in a blameless way gives a formal voice to the responders’ operational reality: their inability to fix a problem or suggest a better playbook becomes an *organizational* failure to be addressed through action items, ensuring the problem is surfaced to leadership and assigned an owner for resolution. Finally, in regulated enterprises accountable to government authorities (such as the US Federal Aviation Administration or Food and Drug Administration), when things go wrong, the postmortem might be used as formal documentation demonstrating that [corrective and preventive action (CAPA)](https://oreil.ly/PKTKt) is being taken. The CAPA itself then becomes a documented regulatory requirement, effectively bypassing routine bureaucracy and elevating the priority of the reliability fix. If you work in such an environment, you’re likely well familiar with these regulations; if not, your local compliance office should be <a id="ref-id2924"></a>able to help.
-->

以无咎的方式从事件中学习，这为回应者的实际行动提供了正式的声音：他们无法解决问题或建议更好的游戏本就成为了一种*组织*无法通过行动项目来解决，确保问题浮现到领导层，并指派一位主人来解决。最后，在对政府当局负责的受监管企业（如 US 联邦航空管理局或食品和药品管理局）中，当情况出现问题时，事后复盘 可能被用作证明[纠正和预防行动 （CAPA）](https://oreil.ly/PKTKt)正在被带走的正式文件。CAPA 本身随后成为了有文件记载的监管要求，有效地绕过了常规官僚主义，提升了可靠性固定的优先地位。如果你在这样的环境下工作，你很可能非常熟悉这些条例；如果不是，你的当地遵守办公室应该<a id="ref-id2924"></a>能够帮助。

<!-- English original
<a id="sec-12"></a>
-->

<a id="sec-12"></a>

<!-- English original
### Technical Constraints and Obstacles
-->

### 技术限制与障碍

<!-- English original
In cases where an organization<a id="ref-id2925"></a> builds all the software it runs, the SRE function has the freedom to write additional software to accomplish its objectives. SREs can also directly modify the code of the services they support to improve scalability, reliability, and efficiency. However, in practice, most enterprises have significant software investments in third-party commercial off-the-shelf (COTS) software, whose code cannot be easily modified, if it can be modified at all. But even when operating in such an environment, there are opportunities to employ SRE practices and principles for improvement.
-->

在一个组织<a id="ref-id2925"></a>构建其运行的所有软件的情况下，SRE 功能可以自由写出额外的软件来实现其目标。SRE 还可以直接修改其支持的服务代码，以提高可扩展性，可靠性和效率。然而，实际上，大多数企业对第三方商业现成（COTS）软件有重大软件投资，其代码如果完全可以修改，则不能轻易修改。但即使在这种环境下运作时，也有机会采用 SRE 做法和改良原则。

<!-- English original
Most enterprises do not build their software stack in-house and instead rely heavily on third-party COTS software. This is true not just for business applications but also for the infrastructure and tooling used to run the environment, such as monitoring, provisioning, and CI/CD pipelines.
-->

大多数企业不内部建软件堆栈，而是严重依赖第三方 COTS 软件。这不仅对商业应用，而且对用于管理环境的基础设施和工具，如监控、供应和 CI/CD 管道来说都是如此。

<!-- English original
Regardless of the software’s origin, the SRE function provides the most value when empowered to develop its own automation and software layers. Even when working with closed systems that cannot be directly modified, SRE teams can identify high-leverage opportunities to build custom wrappers. These tools allow SREs to extend existing capabilities, isolate proprietary systems, and inject the standardized reliability practices necessary to maintain a stable production environment.
-->

无论软件的起源，SRE 功能在被授权开发自己的自动化和软件层时，提供最大的价值。即使与无法直接修改的封闭系统合作，SRE 团队也可以识别高杠杆机会来构建自定义的包装。这些工具允许 SRE 扩展现有能力，隔离专有系统，并注入维持稳定生产环境所必需的标准化可靠性做法。

<!-- English original
<a id="sec-13"></a>
-->

<a id="sec-13"></a>

<!-- English original
#### Closed systems
-->

#### 封闭系统

<!-- English original
When you cannot change <a id="ref-stwdevsre_trdprt"></a>the internal workings of a third-party application, focus on stabilizing the systems and processes that surround that application. Work with what you have, rather than trying to change systems that are “nearly impossible” to run the SRE way. While the core proprietary software cannot be managed via code, the deployment, networking, and operational components that support it can be. Infrastructure-as-code (IaC) tools, such as [Terraform](https://oreil.ly/4dp9K), can provide improved consistency, speed of deployment, and disaster recovery for system infrastructure components. These tools should help you reduce risk without needing access to the source code of the proprietary software itself.
-->

当您不能改变<a id="ref-stwdevsre_trdprt"></a>第三方应用程序的内部运行时，关注稳定该应用程序周围的系统和流程。与你拥有的，而不是试图改变那些“几乎不可能”运行的系统 SRE。虽然核心专有软件无法通过代码进行管理，但支持其的部署，网络，以及操作组件却可以。基础设施即时代码（IaC）工具，如[地形](https://oreil.ly/4dp9K)，可以提供更好的一致性，速度部署，以及系统基础设施组件的灾后恢复。这些工具应该可以帮助你降低风险，而不需要访问专有软件本身的源代码。

<!-- English original
Running third-party systems in production often requires significant operational overhead and manual repetition (i.e., toil). As recommended previously, audit the toil and identify the most frequent, repetitive manual tasks related to supporting the system. Create scripts to handle common mitigations (e.g., restarting failed services or clearing caches after an incident), instead of attempting complex, self-healing automation. Scripts can also help with post-incident cleanup and validation, reducing operational debt and making the system easier to support.
-->

运行生产中的第三方系统往往需要大量的操作管理费和人工重复（即琐务）。如前建议，审计琐务，并查明与支持该系统有关的最频繁、重复的人工任务。创建脚本来处理常见的缓解（例如，在事件发生后重启失败的服务或清除缓存），而不是尝试复杂的，自我康复的自动化。脚本还可以帮助事故后的清理和验证，减少业务债务，使系统更容易支持。

<!-- English original
Beyond managing the infrastructure, SRE can develop a robust internal API or wrapper layer—often referred to as an anticorruption layer. By building this intermediary layer that the organization fully owns, SREs can programmatically control the communication path to the third-party software. This allows the team to inject critical reliability practices that the COTS product may lack out of the box, such as standardized observability, granular rate limiting, and validated configuration management. Rather than simply reacting to the behavior of an opaque system, this architectural approach empowers SREs to proactively govern how the system interacts with the rest of the environment, effectively turning a rigid<a id="ref-id2926"></a> third-party tool into a more predictable and manageable component.
-->

除了管理基础设施外，SRE 还可以开发一个强大的内部 API 或包装层——通常被称为反腐败层。通过构建组织完全拥有的这个中间层，SRE 可以程序上控制通往第三方软件的通信路径。这使得团队可以注入 COTS 产品可能缺乏的关键可靠性做法，如标准化可观测性，颗粒率限制，以及验证的配置管理。这种建筑方法不单单是对不透明系统的行为作出反应，反而赋予 SRE 主动治理系统如何与其它环境互动的能力，有效地将僵化的<a id="ref-id2926"></a>第三方工具变成一个更可预测和可管理的组成部分。

<!-- English original
<a id="sec-14"></a>
-->

<a id="sec-14"></a>

<!-- English original
#### Heterogeneity and silos
-->

#### 异构环境与信息孤岛

<!-- English original
Google’s current standardization<a id="ref-env_het_srepract"></a> on Borg-based infrastructure (see [“Google’s Production Environment”](03-Trends-in-Production.md#ref-ch03_google_s_production_environment)) and associated tooling enables the SRE organization to operate many (but by no means all) services in a uniform way and apply [generic mitigations](https://oreil.ly/F334I).<sup><a id="ref-id2927-marker"></a>[2](#ref-id2927)</sup> But what happens when you’re operating a complex, long-standing, and diverse technical environment, or one that is siloed with multiple distinct technical verticals? How do you apply modern SRE practices in this context?
-->

Google 目前在基于 Borg 的基础设施（见[" Google 其生产环境 。](03-trends-in-production.md#ref-ch03_google_s_production_environment)）和相关工具方面的标准化<a id="ref-env_het_srepract"></a>使 SRE 组织能够以统一的方式运行许多（但绝不是所有）服务并应用[一般性缓解措施](https://oreil.ly/F334I)。<sup><a id="ref-id2927-marker"></a>[2](#ref-id2927)</sup> 但当你运行一个综合体时会发生什么情况。，长期，和各种技术环境，或者一个有多个不同技术垂直的井口？如何在此背景下应用现代 SRE 实践？

<!-- English original
Pragmatism is key. When faced with these constraints, SRE teams should prioritize practical, customized solutions over rigid adherence to a standard framework. To maintain momentum, consider the following approaches:
-->

实用主义是关键。当面临这些限制时，SRE 团队应优先考虑实际的，定制的解决方案，而不是严格地遵守标准框架。为了保持势头，考虑采取以下办法：

<!-- English original
**Focus on generic mitigations**
-->

**注重一般性缓解措施**

<!-- English original
Identify ways to mitigate incidents that can be applied quickly and reliably and do not necessarily require deep system introspection.
-->

找出能够迅速可靠地应用、不一定需要深入系统回顾的减轻事件的方法。

<!-- English original
**Adopt principles incrementally**
-->

**逐步通过原则**

<!-- English original
Instead of a wholesale transformation, introduce SRE concepts in stages (see [“Practical Considerations”](04-The-Cultural-Context-of-SRE.md#ref-ch04_practical_considerations)).
-->

与其说是批发性转变，不如说引入 SRE 阶段性的概念（见[“实际考虑”](04-the-cultural-context-of-sre.md#ref-ch04_practical_considerations)。

<!-- English original
**Focus on limited scope**
-->

**注重有限范围**

<!-- English original
Start within a single vertical or system, tailoring the implementation to “work with what you have” rather than waiting for infrastructure upgrades.
-->

在一个单一的垂直或系统中开始，使实施适应“用你所拥有的东西工作”，而不是等待基础设施的升级。

<!-- English original
**Define context-specific goals**
-->

**确定针对具体情况的目标**

<!-- English original
Set reliability targets that make sense for the individual system’s operational reality rather than pursuing a uniform standard across the entire enterprise.
-->

确定可靠目标，使之符合个别系统的实际运作情况，而不是在整个企业中推行统一标准。

<!-- English original
**Prioritize preparedness for rigid systems**
-->

**优先做好僵硬系统的准备**

<!-- English original
For legacy or third-party systems that are difficult to modify, shift focus toward disaster testing, certifications, and live drills to handle emergencies caused by external factors. Treat highly reliable and redundant systems similarly.
-->

对于难以修改的遗留系统或第三方系统，将重点转向灾害测试，认证，以及现场演练，以应对外部因素造成的紧急情况。类似地对待高度可靠和多余的系统。

<!-- English original
For a real-world example of these practices, see [“Case Study: Large Multinational Investment and Consumer Bank”](#ref-ch22_case_study_large_multinational_investment_and_consumer_bank).
-->

这些做法的一个现实例子，见[“案例研究：大型多国投资和消费者银行”](#ref-ch22_case_study_large_multinational_investment_and_consumer_bank)。

<!-- English original
Next, introduce standardization through the systems that manage and operate the bits you cannot change, rather than the bits themselves. Build a lightweight, standardized toolchain and processes that sit *above* the disparate infrastructure, for example, using IaC and uniform monitoring tools. Tools like Terraform can improve the consistency and speed of deployments and make disaster recovery easier by managing the provisioning and configuration of all new and modernizable infrastructure components. Because this is a complex, time-consuming process involving significant organizational back-and-forth, standardization should be approached incrementally, treating it as a long-term evolution rather than an overnight transformation.
-->

接下来，通过管理和操作无法改变的位数的系统引入标准化，而不是位数本身。构建一个轻量级，标准化的工具链和流程，以覆盖*以上（ 上）* 不同的基础设施，例如，使用 IaC 和统一的监控工具。Terraform 等工具可以提高部署的一致性和速度，通过管理所有新的和现代化的基础设施组件的供给和配置，使灾后恢复变得更容易。由于这是一个复杂、耗时的过程，涉及重大的组织前后工作，标准化应当逐步进行，将其作为一种长期演变，而不是一夜之间的变化。

<!-- English original
Standardization ensures new systems are deployed uniformly and reduces future complexity. To unify monitoring across diverse technical stacks, introduce symptom-based alerting ([Chapter 8](08-Service-Level-Objectives.md#ref-ch08)). Since the heterogeneous systems may have widely varied internal performance metrics, focusing alerts on direct indicators of user happiness (e.g., latency or availability) standardizes the incident response experience. This approach moves the focus from the complex internal details to the measurable impact on <a id="ref-id2928"></a>the business.
-->

标准化确保统一部署新系统，并减少今后的复杂性。为了统一不同技术堆积的监控，引入基于症状告警 （[第 8 章](08-service-level-objectives.md#ref-ch08) ）。由于各式各样的系统可能有着广泛的内部性能衡量标准，因此侧重于告警用户幸福度的直接指标（例如延迟或可用性），使事件响应体验标准化。这种方法将重点从复杂的内部细节转移到对<a id="ref-id2928"></a>业务的可衡量影响。

<!-- English original
<a id="sec-15"></a>
-->

<a id="sec-15"></a>

<!-- English original
#### Humans in the loop
-->

#### 人参与决策

<!-- English original
In some cases, <a id="ref-aut_apsel"></a>manual procedures are preferred or required, or human verification has to precede automated actions. Following the model used in the aviation industry, implement automation selectively, ensuring that core system implementations remain subject to manual inspection and verification. This preserves the benefits from the speed and repeatability of automation, which produces higher-quality standards, and retains the trust of the human decision chain. Consider using automated remediation actions for predefined breaches of SLOs or specific, high-urgency conditions where the risk introduced by fully automated response is lower than the risk inherent in slower human intervention. As a specific example, adding capacity when detecting a substantial increase in inbound traffic could be a good candidate for automated response as a well-understood, acceptable risk.
-->

在某些情况下，<a id="ref-aut_apsel"></a> 人工程序是首选或需要的，或者人核查必须先于自动行动。遵循航空业使用的模型，有选择地实施自动化，确保核心系统实施始终受到人工检查和核查。这保留了自动化速度和可重复性的好处，自动化产生更高的质量标准，并保留了人类决策链的信任。考虑对预先界定的 SLO 或完全自动化反应带来的风险低于人类干预较慢所固有的风险的特定、高紧急程度条件使用自动补救行动。具体地说，在发现入境流量大量增加时增加能力，可以作为自动应对的一种良好选择，因为人们非常了解这种风险，这是可以接受的。

<!-- English original
If automation fails or leads to an incident, use the blameless postmortem process to analyze the systematic failure (e.g., a flaw in the automation tool or configuration) rather than an individual mistake. This process should help build the psychological safety required for engineers to continue proposing and building automation without fear of career repercussions, as well as improving the automations themselves over time.
-->

如果自动化失败或导致事件，使用无责复盘过程来分析系统性的失败（例如自动化工具或配置的一个缺陷），而不是个人的错误。这一过程应有助于建立工程师在不担心职业影响的情况下继续提议和建立自动化所需的心理安全感，并随着时间的推移改进自动化本身。

<!-- English original
In regulated industries such as aviation, finance, and healthcare, trust automation only when verified by a human—failover may be automatic, but core system implementations often require manual inspection. In such environments, you can focus on highly specific, low-risk, high-return automation efforts, while formalizing the human role in the process.
-->

在航空、金融和保健等受管制的行业中，只有在人失败者核实的情况下，信托自动化才可能自动进行，但核心系统的实施往往需要人工检查。在这种环境下，你可以专注于高度具体，低风险，高回报的自动化工作，同时正式确定人在这个过程中的作用。

<!-- English original
Ultimately, even though applying SRE principles to hybrid and legacy environments presents unique technical constraints—including reliance on third-party and legacy infrastructure and dealing with heterogeneous and siloed systems—these challenges can be effectively addressed. The key is to focus your efforts on the surrounding systems and processes, embrace pragmatic and incremental solutions tailored to specific contexts, and implement highly targeted automation for toil reduction—all while leveraging blameless postmortems for continuous improvement.
-->

归根结底，即使将 SRE 原则适用于混合环境和遗留环境，这构成独特的技术制约，包括依赖第三方和遗留基础设施，以及处理各种分散的系统，这些挑战仍可得到有效解决。关键在于将努力集中在周围的系统和进程，采用适合具体情况的务实和渐进的解决办法，并实行高度有针对性的自动化琐务 减少——同时利用无责复盘 不断改进。

<!-- English original
Implementing SRE in hybrid and legacy environments requires a pragmatic balance between ideal reliability practices and the reality of ingrained organizational and technical constraints. While technical debt and siloed access often hinder the speed of incident response, the path forward lies in fostering a culture of accountability and incremental standardization. Empower engineers with greater visibility and the authority to act during outages to begin to dismantle the barriers that lead to high mean time to resolution (MTTR). Seek to adapt core SRE principles—like a blameless culture and a focus on automation to fit your needs—rather than trying to perfectly mimic a cloud native model or “be more like Google.” Aim to transform reliability from a specialized task into a shared responsibility and to enable even the most fragmented systems to achieve modern performance standards. Through persistent advocacy and technical evolution, you can move from mere maintenance toward a sustainable, proactive <a id="ref-id2929"></a>operational future.
-->

在混合环境和遗留环境中实施 SRE，需要在理想的可靠性做法与根深蒂固的组织和技术制约的现实之间实现务实的平衡。虽然技术债务和孤立的准入往往阻碍事件响应的速度，但前进的道路在于培养问责文化和逐步标准化。赋予工程师更大的能见度和在服务中断期间采取行动的权力，以开始拆除导致高平时解决的障碍（MTTR ）。寻求调整核心 SRE 原则——像一种无责的文化，以及注重自动化以满足你的需求——而不是试图完全模仿云原模型或“更像 Google。” 目的是将可靠性从专门任务转变为共同的责任，并使即使是最分散的系统也能达到现代的性能标准。通过持续的宣传和技术演变，你可以从单纯的维护转向可持续的、主动的<a id="ref-id2929"></a> 业务未来。

<!-- English original
<a id="sec-16"></a>
-->

<a id="sec-16"></a>

<!-- English original
## Real-World Examples
-->

## 实际案例

<!-- English original
Even in cases where the SRE adoption effort is well resourced, building a practice in an existing enterprise can come with its own set of challenges. Over the last decade, Google engineers have worked with a variety of customers to assist them in standing up SRE teams and instilling SRE practices, helping them build and run reliable, scalable systems in the cloud. These customers have included large enterprises, well-funded startups, and even public institutions. The case studies that follow describe some of these experiences and illustrate real-world approaches to retrofitting SRE into an existing organizational structure.
-->

即使在 采用 SRE努力资源充足的情况下，在现有企业中建立一种做法也会带来自己的一系列挑战。在过去十年中 Google 工程师与各种客户合作，帮助他们站立 SRE 团队，灌输 SRE 做法，帮助他们在云中建立和运行可靠，可扩展的系统。这些客户包括大型企业、资金充足的初创企业，甚至公共机构。以下的案例研究描述了其中一些经验，并说明了将 SRE 改造成现有组织结构的现实世界方法。

<!-- English original
<a id="sec-17"></a>
-->

<a id="sec-17"></a>

<!-- English original
### Case Study: Rapidly Scaling B2B SaaS Startup
-->

### 案例研究：快速扩张的企业级 SaaS 初创公司

<!-- English original
A recently <a id="ref-btb_retrofit"></a>funded SaaS startup needed to stabilize its platform after experiencing sudden growth that pushed its ad hoc engineering practices to the breaking point.
-->

近期<a id="ref-btb_retrofit"></a> 资助 SaaS 启动需要稳定其平台经历了突然增长将其临时工程实践推向突破点。

<!-- English original
<a id="sec-18"></a>
-->

<a id="sec-18"></a>

<!-- English original
#### The scenario
-->

#### 场景

<!-- English original
Founded two years earlier, the company experienced a massive spike in user traffic once it found product-market fit. The initial two-person engineering team had grown to about 20 developers in response to product demands, but the operational model remained stuck in the “garage” phase: everyone pitches in, everyone wears all hats, everyone focuses on the most recent or prominent problem.
-->

该公司成立于两年前，一旦发现产品市场合适，用户流量就出现了大幅上升。最初的二人工程团队已经发展到大约 20 个开发者，以应对产品需求，但操作模型仍然停留在"衣架"阶段：每个人投球，每个人都戴所有帽子，每个人都专注于最近或突出的问题。

<!-- English original
On top of the cultural issues, deployments were more manual and less well documented than ideal, and outages were frequently discovered through user feedback surfaced to the founders. The core engineering team was thus trapped in a constant state of firefighting, making velocity unpredictable. Leadership identified these issues and brought in a new hire dedicated to “bringing order to the chaos” through SRE.
-->

在文化问题上，部署是手动性强，文献记载较少，不如理想，服务中断经常通过用户反馈向创始人露面而发现。核心工程队因此陷入了持续的消防状态，使得速度难以预测。领导阶层找出了这些问题，并带来了新的雇用，专门“为混乱而发出秩序”至 SRE。

<!-- English original
<a id="sec-19"></a>
-->

<a id="sec-19"></a>

<!-- English original
#### The adoption approach
-->

#### 引入方式

<!-- English original
The new SRE leader faced operational debt and overloaded engineers. Two engineers, one senior and one junior, were tapped to form the core of a new SRE group, bringing their number to three. They sat directly within the engineering group as fully fledged software engineers, but with a focus on the SRE mandate. The SRE group identified four critical priorities to tackle initially:
-->

SRE 新领队面临运营债务和超载工程师。两名工程师，一名高级工程师和一名初级工程师被调用，组成一个新的 SRE 团队的核心，使得他们的数量达到 3 人。他们直接坐在工程组内，担任完全成熟的软件工程师，但专注于 SRE 任务。SRE 该集团确定了四个需要初步解决的关键优先事项：

<!-- English original
**Establish visibility**
-->

**建立知名度**

<!-- English original
They performed an immediate review of observability tooling and established standards for metrics, logs, and traces, which they partnered with the rest of engineering to systematically implement.
-->

他们立即对可观测性工具制定进行了审查，并制定了衡量标准、日志和跟踪标准，他们与工程的其余部分合作，以系统地实施这些标准。

<!-- English original
**Automate the biggest source of toil**
-->

**自动化最大来源 琐务**

<!-- English original
Issues with deployments caused the majority of outages (at least anecdotally, though this was later confirmed by updated data). The SREs focused on cleaning up the deployment automation and introduced “one-click” rollbacks for most rollouts.
-->

部署的问题引起了大多数服务中断（至少是传闻，不过后来更新的数据证实了这一点）。SRE 重点清理了部署自动化，并对大多数推出项目采用了“一击”回滚。

<!-- English original
**Create playbooks**
-->

**创建游戏本**

<!-- English original
They gathered tacit knowledge from the team and wrote playbooks for the top 10 most common failure modes.
-->

他们从团队中收集了隐性知识，并为前十名最常见的失败模式写了游戏本。

<!-- English original
**Implement basic SLOs**
-->

**执行基本 SLO**

<!-- English original
With the updated monitoring in place, they worked with the product manager and the founders to set initial SLOs that reflected user experience expectations. These were imperfect, but they formed the basis for reevaluating reliability from the users’ perspective.
-->

随着更新监控的到位，他们与产品经理和创始人合作设定了反映用户体验预期的初始 SLO。这些都不是完美的，但它们是从用户的角度重新评估可靠性的基础。

<!-- English original
The SRE group also established a formal on-call rotation that included all of the engineering team.
-->

SRE 团队还建立了正式的轮值，包括所有工程团队。

<!-- English original
<a id="sec-20"></a>
-->

<a id="sec-20"></a>

<!-- English original
#### The results
-->

#### 成果

<!-- English original
By focusing on high-impact automation and developer enablement, rather than simply owning on-call and fixing the bug backlog, this initial group of SREs successfully transitioned the company out of the “constant firefighting” phase. Within six months, the following improvements were solidified:
-->

通过注重高影响自动化和开发者赋能，而不是简单地拥有值班和修复 bug 积压，这组 SRE 的初始组合成功地将公司从"恒火"阶段过渡出来。在 6 个月内，巩固了以下改进：

<!-- English original
**Deployment confidence**
-->

**部署 信心**

<!-- English original
Rollouts shifted from high-stress events to routine, frequent operations. Not only did mean time to failure (MTTF) increase, but developers took more risks (which paid off) due to higher confidence in rollbacks.
-->

推出活动从高压活动转向常规，频繁的运营。不仅意味着失败的时间（MTTF）增加，而且开发者也因为对回滚的更高信心而承担了更多的风险（这已经兑现）。

<!-- English original
**Reduced MTTR/MTTD**
-->

**已减少 MTTR / MTTD**

<!-- English original
As use of SLOs proliferated, symptom-based alerting led to reduced mean time to detection (MTTD), while MTTM/MTTR improved via playbook usage and more consistent, less chaotic triage. The team saw an approximate 60% reduction in overall downtime across its identified critical user journeys.
-->

随着 SLO 的使用激增，基于症状的告警导致检测的平均时间缩短（MTTD），而 MTTM/MTTR 则通过游戏本的使用和更加一致，更不混乱的分型得到了改进。在整个所确定的关键用户路径中，团队看到总体减少约 60%停机时间。

<!-- English original
**Culture of collaboration**
-->

**协作文化**

<!-- English original
The inclusion of the full development team in the on-call rotation, and the developers’ enablement by the SREs, ensured that a “throw it over the wall” mentality wouldn’t develop with the growth of the SRE team.
-->

将完整的开发团队纳入轮值，以及开发者由 SRE 的赋能，确保了随着 SRE 团队的成长，“将其推向墙上”的心态不会发展。

<!-- English original
**Data-driven prioritization**
-->

**数据驱动的优先顺序**

<!-- English original
SLOs and a more detailed reliability backlog became primary inputs into the team’s prioritization, allowing for more objective decision making and ultimately increasing product velocity. One major feature was shipped a full 60 days earlier than originally planned.
-->

SLO 和更详细的可靠性积压成为团队优先排序的主要投入，从而可以作出更客观的决策，并最终提高产品速度。其中一个主要功能比原计划提前 60 天全部运出。

<!-- English original
The SRE group has since grown and now operates as a separate team alongside the development team, reporting through the same engineering leadership chain. With product velocity unlocked, the development team has grown as well, and the engineering group has stabilized at roughly a 7:1 developer-to-SRE ratio. Approximately half of SREs are direct hires, while the other half come from the development team. Although SRE ownership of on-call has increased over time, all developers still participate in some on-call rotations. Operational work for developers <a id="ref-id2930"></a>now accounts for about 5% of their time, down from nearly half when the first SREs joined the team.
-->

SRE 集团自此发展壮大，现在与开发团队一起作为一个单独的团队运作，通过相同的工程领导链进行报告。随着产品速度解锁，开发团队也逐渐壮大，工程组也稳定在大约 7:1 开发者对比 SRE。SRE 大约一半是直接雇用，而另一半来自开发团队。虽然 SRE 对值班的所有权随着时间推移而增加，但所有开发者仍然参与一些轮值。开发者的业务工作<a id="ref-id2930"></a>现在占了他们时间的约 5%，比第一支 SRE 加入团队时的近一半有所下降。

<!-- English original
<a id="ref-ch22_case_study_large_multinational_investment_and_consumer_bank"></a>
-->

<a id="ref-ch22_case_study_large_multinational_investment_and_consumer_bank"></a>

<!-- English original
<a id="sec-21"></a>
-->

<a id="sec-21"></a>

<!-- English original
### Case Study: Large Multinational Investment and Consumer Bank
-->

### 案例研究：大型跨国投资与零售银行

<!-- English original
A key financial <a id="ref-bnk_retrofit"></a>institution was seeking to redefine the customer experience for critical products like trades and wire transfers, and looked to SRE to make it possible.
-->

一个关键的金融机构<a id="ref-bnk_retrofit"></a>正在试图重新界定贸易和电汇等关键产品的客户经验，并期望 SRE 使之成为可能。

<!-- English original
<a id="sec-22"></a>
-->

<a id="sec-22"></a>

<!-- English original
#### The scenario
-->

#### 场景

<!-- English original
A storied company with a long technological history, over time the bank had adopted a large variety of infrastructure environments and overlapping tools, each used within one or more silos as a point solution to a particular problem. Many of these choices were driven by a combination of regulatory requirements and the need to interoperate with external organizations, as is the nature of a key player in the global financial system. Similarly, the bank had developed a complex web of internal and outsourced capabilities over the years, so even basic functions such as program management were performed differently by different teams, depending on the business unit.
-->

一家技术历史悠久的老公司，随着时间的推移，银行采用了各种各样的基础设施环境和重叠工具，每个工具都在一个或几个筒仓内使用，作为解决某一特定问题的点。其中许多选择是由监管要求和与外部组织合作的必要性相结合的结果，全球金融体系中的关键角色的性质也是如此。同样，银行多年来也开发了内部和外包能力的复杂网络，因此，即使程序管理等基本职能也由不同的团队不同履行，这取决于业务单位。

<!-- English original
Even the most venerable institutions can recognize a need to improve. After a series of outages across the industry, introspection led the firm to a stark conclusion: it knew where it had problems, and when, but its ability to react to and resolve complex outages was heavily limited by a siloed organization and a culture of blame. These obstacles made navigating the complex environment incredibly difficult.
-->

即使最有信誉的机构也认识到需要改进。经过一系列的行业服务中断，内省导致公司得出了严谨的结论：它知道哪里有问题，什么时候，但是它的反应和解决复杂的能力服务中断受到一个井井有条的组织以及一种责怪文化的严格限制。这些障碍使复杂环境的航行变得极为困难。

<!-- English original
When Google first began working on SRE transformation with this organization, a leader laid out a core issue: the company was composed of several distinct silos, each of which had existed “since before employees had computers on their desks” and acted as a quasi-independent entity, with leaders that expected near-total control and decision-making authority. Any method of building an SRE culture would have to avoid appearing to infringe on the sovereignty of these verticals.
-->

Google 最初与这个组织开始 SRE 的转型工作时，一位领导提出了核心问题：公司是由几个截然不同的仓子组成，每个仓子都存在"从雇员的办公桌上装有计算机之前"，并作为一个准独立的实体行事，领导者期望得到近乎全面的控制和决策权。任何构建 SRE 文化的方法都必须避免似乎侵犯这些垂直体的主权。

<!-- English original
The bank did have some key strengths. Average employee tenure was quite high, which meant domain knowledge was strong. By market necessity, the firm also had a relatively high degree of technical sophistication in some areas. As a financial institution, clear ownership of success and comfort with discussing risk were cultural values that could be leveraged to build an SRE model.
-->

银行的确有一些关键优势。雇员的平均任期相当高，这意味着域知识很强。由于市场需要，该公司在某些领域的技术水平也比较高。作为一个金融机构，对成功的明确所有权以及对讨论风险的安慰是文化价值，可以用来建立一个 SRE 模式。

<!-- English original
<a id="sec-23"></a>
-->

<a id="sec-23"></a>

<!-- English original
#### The adoption approach
-->

#### 引入方式

<!-- English original
A simplistic, universal rollout of SRE practices such as SLOs and role-based incident response was likely to get bogged down in divisive debates. The diversity and sovereignty issues required a capabilities-based approach. We focused on identifying and pursuing specific SRE capabilities within individual verticals to address their unique needs. Standardizing the implementation of those capabilities would follow. This approach could also address the variety of infrastructure environments by building a standard capabilities “surface” that abstracted away their differences. Some of these capabilities could be required as a baseline, while adoption targets could be customized for each vertical, or in some cases even more granularly, allowing the different businesses to maintain a sense of control and ownership.
-->

简单、普遍地推出 SRE 做法，如 SLO 和基于角色事件响应，很可能陷入分裂性辩论中。多样性和主权问题需要一种基于能力的办法。我们侧重于确定和追求个别纵向内部的具体 SRE 能力，以满足其独特的需要。其后将实现这些能力的标准化。这种方法还可以通过建立“表面”标准能力来消除它们之间的分歧，从而解决各种基础设施环境的问题。其中一些能力可以作为一个基线，而采用的目标可以针对每个纵向，或者在某些情况下更具有颗粒性，使不同的企业能够保持控制和所有权的意识。

<!-- English original
In practice, the approach proceeded like this:

1. Work with a vertical to identify existing capabilities and key pain points.
2. Identify reliability targets for key services.
3. Align the combination of pain points and requirements for each vertical to a capabilities map,<sup><a id="ref-id2931-marker"></a>[3](#ref-id2931)</sup> classifying capabilities as “preexisting,” “must have,” “nice to have,” “unneeded,” and “explicitly undesirable.”
4. Identify commonalities between the maps, some of which will exist because of our gentle prodding as coordinators.
5. Establish a subset of the commonalities as baseline requirements for production applications, and have it ratified by the verticals.
6. Work with each vertical to define an order and a timeline for gaining their needed capabilities.
-->

在实践中，这种做法是这样进行的：

1. 与垂直工作，确定现有能力和关键痛点。
2. 确定关键服务的可靠性目标。
3. 将每个垂直的疼痛点和要求与能力图相结合，<sup><a id="ref-id2931-marker"></a>[3](#ref-id2931)</sup> 将能力归类为“已经存在”、“必须”、“最好拥有”、“不需要”和“明显不受欢迎”的能力。
4. 确定地图之间的共同点，其中一些将存在，因为我们作为协调员的温和努力。
5. 将共同之处分门别类地作为生产应用的基准要求，并由纵向机构批准。
6. 与每个垂直单位合作，确定获得其所需能力的顺序和时间表。

<!-- English original
Over the course of two years, SRE teams across several verticals established capabilities such as centralized SLO tracking, role-based incident response, and automated rollback. While they didn’t always act in perfect lockstep, this semicoordinated approach kept objections to a minimum while guiding the process. In the end, they had a consistent approach to SRE in which each vertical retained ownership of its reliability operations while contributing its improvements back to the whole.
-->

在两年的时间里，SRE 跨多个垂直的队伍建立了诸如集中 SLO 跟踪，基于角色事件响应，以及自动化回滚等能力。也让反对者在引导过程的同时，最终，他们对于 SRE 有一贯的做法，即每个垂直保留其可靠性操作的所有权，同时将其改进回溯到整体。

<!-- English original
Two other key strategies, one organizational and one technical, contributed to this success. Organizationally, it was crucial to designate a senior executive to advocate for reliability and the SRE transformation at the highest levels, to maintain momentum over the course of a multiyear change effort. Ideally, the person who takes on this “chief reliability officer” role is someone at or near the C-level who is able to act as a lighthouse, providing consistency, inspiration, and thought leadership as inevitable challenges arise. In this case, given the size of the organization, the role was filled by a managing director. This individual successfully leveraged their seat at the table to present a reliability “meta vertical” of sorts. This was a smart approach, considering the bank’s preexisting organizational patterns: executive leadership understood the concept of a vertical and thus were primed to take in feedback from the owner of this critical reliability effort.
-->

另一项关键战略，即一项组织战略和技术战略，为这一成功作出了贡献。在组织上，关键是要指定一名高级行政人员，在最高一级倡导可靠性和 SRE 转型，以便在多年变革努力中保持势头。理想的情况是，担任这一“主要可靠性官员”角色的人是 C-级别或附近能够充当灯塔的人，他提供一致性、启发性，并思考领导才能，因为不可避免的挑战将出现。在这种情况下，鉴于组织的规模，该角色由一位总经理担任。此人成功地利用了他们在桌边的座位，提出了一种可靠性的“元垂直”类型。考虑到银行原有的组织模式，这是一个明智的做法：行政领导了解纵向的概念，因此愿意接受这一关键可靠性努力的主人的反馈。

<!-- English original
Technically, to deal with the vast landscape of overlapping tools and to minimize early conflicts over ownership, we focused on adopting “meta tools” that could plug into teams’ existing software and processes to the greatest extent possible. These meta tools also helped speed up the process of establishing SRE capabilities. A secondary effort to reduce the tool space would then happen at a later stage. For example, we used dedicated SLO measurement and reporting software (a third-party SaaS product) that could integrate with all the major incumbent metrics and logging systems, so that the success of building initial SLOs didn’t hinge on exactly how individual service teams had built their existing monitoring.
-->

从技术上讲，为了处理各种工具重叠的广阔局面，并尽量减少早期对所有权的冲突，我们把重点放在采用 " 元工具 " 上，尽可能地将各种工具插入各团队现有的软件和进程。这些元工具还有助于加快建立 SRE 能力的进程。然后，在稍后阶段再努力缩小工具空间。例如，我们使用了专门的 SLO 测量和报告软件（第三方 SaaS 产品），可以与所有主要的测量和记录系统结合，这样，最初的 SLO 的建造成功并不取决于各个服务团队是如何建立其现有监控的。

<!-- English original
The adoption of similar SRE practices across verticals did its part to reduce blameful behaviors, but some issues remained, particularly with regard to severe multiservice incidents. This area was targeted directly by building a globally standardized incident response process and then practicing it, often and in depth, through disaster role-playing exercises. During these exercises, we put team members in a variety of roles, including ones outside their typical teams. A standing postmortem review committee, with representation from all SRE-aligned verticals, was established to guard against regressions into assigning blame and to ensure the completeness and actionability of incident records and follow-up action items.
-->

纵向采取类似的 SRE 做法，是减少责难行为的一部分，但仍存在一些问题，特别是在严重多服务事故方面。这一领域直接针对的是建立全球标准化事件响应的进程，然后通过灾害角色扮演练习，经常深入地加以实践。在这些练习中，我们让队员扮演各种角色，包括他们典型的团队以外的角色。设立了一个常设事后复盘审查委员会，由所有 SRE-个垂直组织的代表组成，以防止责任归属的归属倒退，并确保事件记录和后续行动项目的完整性和可操作性。

<!-- English original
<a id="sec-24"></a>
-->

<a id="sec-24"></a>

<!-- English original
#### The results
-->

#### 成果

<!-- English original
The work continues, as this bank is a very large organization, but after nearly two years of efforts, many teams have transformed the way they do business. Some of the largest changes include:

- SLOs that are tracked and reported the same way across verticals, allowing for better coordination between service teams and more confident distribution of resources based on need. MTTR was reduced overall, in part due to increased efficiency in mustering incident response teams.
- Incident response processes that are consistent while still allowing local service teams to have a major hand in resolution, rather than a centralized team dominating incident response and slowing MTTM/MTTR. This contributed to the lower MTTR by reducing escalation steps and decreasing time to console when human intervention is required.
- Fewer layers of service management, requiring less overhead for coordination and unlocking greater velocity per individual. In this case, the total number of personnel didn’t change significantly, but their distribution shifted toward wider, more flexible layers rather than a deep, five-plus-level escalation stack.
- Creation of aspirational service level targets that are seen as valid and useful across verticals, in contrast to the siloed mentality that prevailed before the shift. This led to a flywheel effect of SLO proliferation across the wider business.
- Reduction of postmortem outputs focused on assigning blame and measurable reduction <a id="ref-id2932"></a>in repeat incident frequency.
-->

这项工作仍在继续，因为这个银行是一个非常庞大的组织，但是经过近两年的努力，许多团队改变了他们的经营方式。最大的变化包括：

- SLO 纵横跟踪和报告的方式相同，从而可以更好地协调服务团队，并更有把握地根据需要分配资源。MTTR 整体上被削减，部分原因是集训队效率提高事件响应。
- 事件响应 过程一致，同时仍然允许当地服务团队拥有主要的解析权，而不是集中的团队主导事件响应和减速 MTTM/MTTR。这促成了较低的 MTTR，因为减少了升级步骤，减少了在需要人类干预时安慰的时间。
- 服务管理层次较少，协调需要较少的管理费用，并释放出更大的个人速度。人员总数并没有发生重大变化，但分布转向更宽、更灵活的层次，而不是一个深层、五加级的升级堆。
- 制定被视为有效和有用的纵向服务等级目标，与转移前的排场心态形成对照。这导致了 SLO 扩散在更广泛的企业中产生的飞轮效应。
- 减少事后复盘产出，重点是在重复事件频率方面确定责任和可衡量减少<a id="ref-id2932"></a>。

<!-- English original
<a id="sec-25"></a>
-->

<a id="sec-25"></a>

<!-- English original
### Case Study: Large-Scale Mortgage Lender
-->

### 案例研究：大型抵押贷款机构

<!-- English original
A top mortgage provider <a id="ref-mortlndrs_retrofit"></a>was looking to stand up an SRE practice to help it meet the closing timelines borrowers expect.
-->

一个顶级抵押贷款提供者<a id="ref-mortlndrs_retrofit"></a>正寻求站立 SRE 个做法，以帮助其达到借款人预期的关闭时限。

<!-- English original
<a id="sec-26"></a>
-->

<a id="sec-26"></a>

<!-- English original
#### The scenario
-->

#### 场景

<!-- English original
This lender had chosen to invest heavily in technology, as its market strategy involved working with independent brokers who brought in borrowers primarily based on the ease and consistency of the mortgage experience. It had also decided to grow these capabilities largely in-house, with an engineering staff of thousands building and running the software stack at scale.
-->

该贷款人选择对技术进行大量投资，因为其市场战略是主要根据抵押贷款的便利性和一致性与独立经纪人合作，这些经纪人主要引进借款人。它还决定主要在内部发展这些能力，配备数千名建筑和运行软件堆积的工程人员。

<!-- English original
In its hurry to expand its market, the firm had focused far more on “building” than “running,” with one or two designated individuals acting as de facto on-callers within each software team, or in some cases across multiple teams. While leaders at the top did champion the user experience, there was a disconnect between their measurement of best-case scenarios and the reality for users impacted by outages or performance issues. Reliability might temporarily become a priority following an outage, but the subsequent improvements would be unevenly distributed across teams and often short-lived, as no one really owned production standards and the individual teams’ efforts were uncoordinated.
-->

该公司为了迅速扩大市场，更注重“建设”而不是“运行”，每个软件团队内有一两个被指定的人实际上充当待命人员，有时甚至跨多个团队。虽然顶级领导的确为用户体验的赞誉，但他们对最佳情景的衡量与受服务中断或业绩问题影响的用户的现实之间却脱节。可靠性在服务中断之后可能暂时成为优先事项，但随后的改进将不平均地分布在团队之间，而且往往时间短促，因为没有人真正拥有生产标准，而且各个团队的努力也缺乏协调。

<!-- English original
A few key individuals in the company eventually recognized these efforts as positive but unsustainable, and they sought to build an SRE culture and organization to allow the company to truly practice user-centric engineering.
-->

公司中少数关键人物最终承认这些努力是积极但不可持续的，他们试图建立一个 SRE 文化和组织，让公司真正实践以用户为中心的工程。

<!-- English original
<a id="sec-27"></a>
-->

<a id="sec-27"></a>

<!-- English original
#### The adoption approach
-->

#### 引入方式

<!-- English original
The company began its journey toward SRE by identifying key developers, DevOps engineers, and de facto SREs within a few of its most critical service teams and putting them through an SRE development workshop over the course of about three months. The participants discussed SRE cultural practices, learned and practiced the art of building SLOs, and defined aspirational standards for incident response, postmortems, on-call planning, toil management, and similar functions. The goal was to plant the seed of SRE in their flagship services.
-->

公司开始走向 SRE，在几个最关键的服务团队中，确定关键开发商，DevOps 工程师，以及事实上的 SRE，并在大约三个月的时间里，通过一个 SRE 发展讲习班。与会者讨论了 SRE 文化习俗，学习并实践了建筑艺术 SLO，并确定了事件响应，事后复盘，值班规划，琐务管理以及类似职能的抱负标准。目标是在他们的旗舰服务中栽培 SRE 的种子。

<!-- English original
The next priority was to define an SRE engagement model. Because of the size of the overall organization and the need to prove the concept before mass investment, leaders chose to start with a small centralized SRE team that would engage with service teams in the following ways:<sup><a id="ref-id2933-marker"></a>[4](#ref-id2933)</sup>

- Provide advice, guidance, and assistance as needed through an issue flow.
- Provide time-limited, 90-day engagements with teams to solve specific reliability problems or perform onboarding into the SRE approach.
- For the most critical services, provide one to three designated SREs aligned with those teams and dedicate a certain portion of their time (50–75%) to making reliability improvements for those services.
- Build ongoing reliability capabilities for rollout to all service teams.
- Provide training for new service-level SREs through a three- to six-month rotation on the centralized team.
-->

下一个优先事项是界定 SRE 协作模式。由于整体组织规模大，在大规模投资前需要证明这一概念，领导人们选择从一个小型集中 SRE 的团队开始，该团队将以以下方式与服务团队进行接触：<sup><a id="ref-id2933-marker"></a>[4](#ref-id2933)</sup>。

- 通过问题流，视需要提供咨询、指导和援助。
- 提供与团队的限时，90 天的约定，以解决具体的可靠性问题或进行登机 SRE 方法。
- 对于最关键的服务，提供 1 至 3 个指定 SRE 与这些团队保持一致，并拨出一定时间（50-75%），提高这些服务的可靠性。
- 建设持续可靠能力，向所有服务团队推广。
- 通过集中队伍 3 至 6 个月的轮换，为新的服务级别 SRE 提供培训。

<!-- English original
Initially, this team was staffed mostly by individuals who had participated in the SRE development workshop. Once it had demonstrated value through a few key engagements with product teams, it was time to begin expanding.
-->

最初，这个团队的工作人员大多是曾参加 SRE 发展研讨会的个人。一旦通过同产品团队的几次关键接触，它显示出价值，现在就应该开始扩大。

<!-- English original
The centralized team developed an eight-week, eight-hour-per-week SRE enablement program to prepare service teams for SRE adoption. Participants learned SRE and SLO fundamentals and were exposed to the tooling and standards established by the centralized team. They then took those lessons back to their teams and, where appropriate, engaged further with the centralized team through one or more of the options in the aforementioned engagement model. This program was run multiple times to expand the reach of the nascent SRE practice.
-->

集中团队开发了 8 周，8 小时每周 SRE 的赋能方案，为服务团队做准备，以备 SRE 通过。参与者学习了 SRE 和 SLO 基本原理，并接触到了集中团队制定的工具和标准。然后，他们将这些经验教训带回各自团队，并酌情通过上述接触模式中的一个或多个选项，与集中团队进一步接触。这个程序多次运行，以扩大新生 SRE 实践的覆盖范围。

<!-- English original
<a id="sec-28"></a>
-->

<a id="sec-28"></a>

<!-- English original
#### The results
-->

#### 成果

<!-- English original
The centralized SRE team now sits within a platform and reliability engineering vertical and works with the center of excellence team to develop production standards. More than six dozen practitioners have become SREs or embedded reliability-focused developers within their teams, and they’ve built a slate of SLOs that can now be used to better coordinate incident response and deal with the unsustainable operational load. It is still early in this transformation, but SLO attainment is already trending in the right direction, and teams report a reduction in contradictory management directives.
-->

中央化 SRE 团队现在坐落在平台和可靠性工程垂直内，与英才中心团队合作制定生产标准。超过六十名从业人员成为 SRE 或嵌入的以可靠性为重点的开发人员在其团队中，他们已经构建了一个 SLO 的阵列，现在可以用来更好地协调事件响应，并处理不可持续的操作负载。此次转型还很早，但 SLO 实现趋势已经朝着正确的方向发展，各团队报告矛盾的管理指令有所减少。

<!-- English original
One unforeseen improvement has been a reduction in “weaponized blamelessness,” where the desire not to point fingers leads to an increase in MTTM/MTTR as teams focus on their own responsibilities and use blamelessness defensively to dodge ownership. The spread of clearer SRE culture standards, and the embedding of SRE champions across critical service teams, continues to move the culture toward a truer approach to blamelessness, where the teams can focus on technical and operational realities without fear <a id="ref-id2934"></a>of political fallout.
-->

一个未预见的改进是减少了“武器化的无责无责”，因为不想指手划脚导致增加 MTTM/MTTR，因为团队专注于自己的责任，并用无责无责的防御性来逃避所有权。更清晰的 SRE 文化标准的普及，以及 SRE 关键服务团队的冠军的嵌入，继续推动文化走向更真实的无责方法，团队可以专注于技术和业务现实，而不必担心政治影响<a id="ref-id2934"></a>。

<!-- English original
<a id="ref-ch22_sre_managing_real_world_safety_an_example_with_waymo"></a>
-->

<a id="ref-ch22_sre_managing_real_world_safety_an_example_with_waymo"></a>

<!-- English original
<a id="sec-29"></a>
-->

<a id="sec-29"></a>

<!-- English original
### SRE Managing Real-World Safety: An Example with Waymo
-->

### 利用 SRE 管理现实世界的安全问题：以 Waymo 为例

<!-- English original
The Incident Management<a id="ref-id2935"></a> at Google (IMAG) protocol (discussed in [Chapter 10](10-Incident-Management-and-On-Call.md#ref-ch10)) is fundamental to maintaining consistent reliability for an organization. A core feature of IMAG is establishing an incident response team with clear roles at the outset of an event. These practices did not originate in a vacuum; as Google’s structured approach to incident response quickly evolved beyond the basic “everyone pitches in and helps” model, it drew on a myriad of existing paradigms to develop a unique and effective incident response culture.
-->

事件管理 <a id="ref-id2935"></a>在 Google（IMAG）协议（讨论在[第 10 章](10-incident-management-and-on-call.md#ref-ch10)中）对于维持一个组织的一贯可靠性至关重要。IMAG 的核心特征是建立一个事件响应团队，在活动开始时就明确的角色。这些做法并非源于真空；由于 Google 对事件响应的结构化方法迅速发展，超越了基本的“每个投球”模式，它借鉴了众多现有的范例来发展一种独特和有效的事件响应文化。

<!-- English original
The first edition of this book included a chapter dedicated to [lessons learned from other industries](https://sre.google/sre-book/lessons-learned), which examined high-stakes fields such as nuclear power, aviation, telecommunications, and medicine—environments where failures have immediate real-world safety consequences. The emergencies these industries face can broadly be termed *crises*, and responding to them *crisis management*.
-->

本书第一版包括专门论述[从其他行业吸取的经验教训](https://sre.google/sre-book/lessons-learned)的一章，其中研究了核电，航空，电信，医药等高考领域——失败立即产生现实世界安全后果的环境。这些行业所面临的紧急情况可以被广泛称为*危机*，并对此作出反应*危机管理*。

<!-- English original
Most SREs in the tech industry today are focused on software uptime in a more product-oriented sense and are less directly concerned with safety-critical environments. Software incidents are typically described as outages. Waymo, on the other hand, must balance those same product expectations with additional physical safety standards. This difference is reflected in Waymo’s incident response practices, which we’ll describe in detail here.
-->

当今科技产业中的大部分 SRE 都以更面向产品为理念，注重软件的上架时间，对安全关键环境的直接影响较少。软件事件一般被描述为服务中断。另一方面，Waymo 必须平衡这些相同的产品预期值和额外的人身安全标准。不同之处反映在 Waymo 的事件响应做法中，

<!-- English original
SREs at Google and throughout the tech industry hone IMAG skills as a core responsibility; debugging and resolving major outages is a hallmark of the profession. When SREs are well versed in incident management, these skills can often be applied with surprising ease to nontechnical crises, enabling them to provide effective incident management for company-wide incidents that extend beyond technical issues. In doing so, they can deliver outsized impacts, drawing on the cross-disciplinary roots of IMAG that originated outside Silicon Valley. The following sections examine what this ability means in practice and when an organization should consider leveraging SREs beyond their traditional technical incident response role—as the spearhead of company-wide incidents—through a case study of Waymo SRE’s additional role within the company.

> **Note**
>
> Waymo is a self-driving<a id="ref-id2936"></a> technology company spun out of Google’s X incubator in 2016. It has since deployed the world’s first fully autonomous ride-hailing service to the public in half a dozen major cities (with more to come). As a technology company that utilizes both complex distributed systems in the cloud and cutting-edge technology in the vehicle itself, Waymo is a perfect example of how technology companies can bridge the gap between the digital and physical worlds. This is a useful showcase for how the SRE role can apply principles of reliability, resilience, and safety in nontraditional ways.
-->

SRE at Google 和整个技术产业 hone IMAG 技能作为核心责任；调试和解决主服务中断 是该行业的标志。当 SRE 精通事件管理时，这些技能往往可以令人惊讶地容易地应用于非技术危机，从而使其能够为超出技术问题的全公司事件提供有效的事件管理。通过这样做，它们可以产生超规模的影响，借鉴 IMAG 源于硅谷以外的跨学科根基。以下各节审查这种能力在实践中意味着什么，以及一个组织在传统的技术事件响应作用之外，在全公司事件的先锋作用之外，在对 WaymoSRE 公司内的额外作用进行个案研究时，何时应考虑发挥 SRE。

> **注意**
>
> Waymo 是一家自驾<a id="ref-id2936"></a>技术公司，2016 年从 Google 的 X 孵化器中流出。至今为止，它已经向半个大城市的公众提供了世界上第一个完全自主的骑头服务（还有更多的）。作为利用云端复杂分布式系统和车辆本身尖端技术的技术公司，Waymo 是技术公司如何弥合数字世界和物理世界之间差距的完美范例。这是一个有用的展示，说明 SRE 角色如何以非传统方式应用可靠性、韧性和安全原则。

<!-- English original
<a id="sec-30"></a>
-->

<a id="sec-30"></a>

<!-- English original
#### Traditional role of SRE on-call
-->

#### 值班 SRE 的传统职责

<!-- English original
At many organizations, <a id="ref-id2937"></a><a id="ref-id2938"></a>there are multiple on-call echelons that an SRE might participate in. Every SRE will be on-call for their local team or product (their core rotation). Some SREs may have enough context to jump into any incident within their larger organization. At Google, there is a higher level of on-call rotation: senior SREs with a particular penchant for IMAG have the option to join the engineering-wide on-call rotation called the Tech Incident Response Team (Tech IRT). This is a central team that helps coordinate, mitigate, and/or resolve major service outages for any product at the company.
-->

在许多组织，<a id="ref-id2937"></a><a id="ref-id2938"></a>有一个 SRE 可能参与的多个值班层。每 SRE 个都会是值班个，用于他们的本地团队或产品（他们的核心旋转）。有的 SRE 可能有足够的背景，可以跳入他们更大的组织内的任何事件。Google，有较高水平的轮值：高级 SRE，对 IMAG 有特别的吸引力，可以选择加入全工程轮值，称为技术事件响应队（技术 IRT）。这是一个中心团队，帮助协调、减轻和/或解决公司任何产品的主要服务服务中断。

<!-- English original
At Waymo, the upper-echelon on-call rotation that an SRE can join is similar to Google’s Tech IRT, but with an even broader scope: Waymo IRT is not focused specifically on “tech” at all. Waymo SREs handle outages for their local teams as a typical SRE team would. They also lead the Waymo Incident Management Plan, serving as both coordinators and scribes during major incidents in a role that extends beyond software incident response.
-->

在 Waymo，一个 SRE 可以加入的上层轮值与 Google 的 TechIRT 相似，但范围更宽：WaymoIRT 完全没有专门专注于"技术"。Waymo SRE 为其当地团队负责服务中断，作为典型的 SRE 团队会。他们也领导 Waymo 事件管理计划，在重大事件期间担任协调员和书记，其作用超越软件事件响应。

<!-- English original
As described in [Chapter 10](10-Incident-Management-and-On-Call.md#ref-ch10), incident management in SRE traditionally focuses on troubleshooting, investigation, and mitigation. Waymo emergencies—particularly those that arise on the road or in vehicle depots—present a more physical observability and human information-gathering challenge. Reconciling system states with the real world while coordinating multiple crucial business functions, often in safety-critical situations, requires a higher-level incident management role that oversees not just the incident itself but also the *many independent mitigations that need to proceed simultaneously*. Waymo SRE has, in effect, leveraged reliability engineers to extend the Tech IRT model to encompass not only the broad technical mitigations but also the safety, legal, communications, and operational aspects required to fully resolve crises.
-->

如[第 10 章](10-incident-management-and-on-call.md#ref-ch10)，事件管理在 SRE 中描述的，传统上侧重于排除故障，调查和缓解。Waymo 紧急情况，特别是公路或车辆库发生的紧急情况，对收集人类信息构成更实际的挑战可观测性。调和系统在协调多种关键业务功能的同时，往往在安全危急的情况下，需要更高一级事件管理的角色，不仅监督事件本身，而且监督*需要同时进行的许多独立缓解措施*。Waymo SRE 实际上，利用可靠性工程师将技术 IRT 模型扩大到不仅包括广泛的技术缓解措施，而且还包括充分解决危机所需的安全、法律、通信和业务方面。

<!-- English original
<a id="sec-31"></a>
-->

<a id="sec-31"></a>

<!-- English original
#### SRE coordinating a large-scale crisis
-->

#### SRE 协调大规模危机应对

<!-- English original
The bedrock of Waymo’s <a id="ref-imag_wmirmod"></a><a id="ref-ir_wmod"></a>culture is safety first. When the SRE organization was first established at Waymo, its system reliability roots from Google were merged with Waymo’s hyperfocus on road safety. While Waymo must defend against server outages, it must also prepare for a wide array of operational and safety-related crises. To meet these business needs, Waymo SRE adopted a role unique among SRE teams at Alphabet. For a wide variety of safety-oriented events that are not purely engineering-focused (such as on-road incidents, physical security issues, and location-specific real-world events), Waymo SRE will activate the incident management plan and lead the cross-functional response.
-->

维莫文化的基石<a id="ref-imag_wmirmod"></a><a id="ref-ir_wmod"></a> 文化是安全第一。当 SRE 组织在 Waymo 成立之初，它从 Google 开始的系统可靠性根基与 Waymo 的超焦点道路安全合并。Waymo 必须防御服务器服务中断，它也必须为一系列广泛的操作和安全危机做好准备。为了满足这些业务需求，Waymo SRE 在字母表的 SRE 团队中采用了独特的角色。对于各种不纯粹以工程为主的安全导向的事件（如路边事件，实体安全问题，以及特定地点的实战事件），Waymo SRE 将启动事件管理计划，并领导跨功能反应。

<!-- English original
In this company-wide incident response model, SRE is at the helm but relies on on-callers from legal, safety, ops, communications, policy, product, and any other groups whose involvement might be needed for the specific event. Note that these are not engineering teams, and the types of events escalated in this way range from partially engineering-related to not at all. In these cases, Waymo SRE assumes the role of incident coordinator (described momentarily) and is not responsible for actual mitigations. This is the primary way that Waymo’s IRT differs from traditional SRE on-call rotations during an emergency.
-->

在这种全公司事件响应模式中，SRE 处于主导地位，但依赖来自法律、安全、行动、通信、政策、产品以及任何可能需要参与具体活动的其他团体的电话服务人员。请注意，这些不是工程团队，事件的类型以这种方式升级，从部分与工程有关到根本不有关。在这些案例中，Waymo SRE 承担事件协调员的角色（暂时描述），并不负责实际缓解。这也是 Waymo IRT 与传统 SRE 值班 在紧急情况下旋转的主要方式。

<!-- English original
The core tenet of structured incident response is the establishment of clear roles and expectations, allowing responders to dedicate cognitive power to mitigation rather than figuring out who to call or what they should be doing. In this model, SRE leads and facilitates incident response and resolution through two independent, always-on roles (i.e., not a primary and secondary, but two primary roles that are activated simultaneously):

- The *incident coordinator* is the overall incident and meeting facilitator. They do not mitigate issues on their own, but they know all of the subteams’ roles and when to activate their playbook. The coordinator keeps the group on track and processes the event at a high level, splitting out breakout groups if needed to hammer out details without disrupting the main group. They manage dissenting opinions and ensure that safety and mitigation remain the priorities. They are the *conductor* of the IRT’s symphony: they do not play an instrument themselves, but they direct the musicians.
- The *incident scribe* is the primary recordkeeper and screen presenter during the meeting. They make sure that the current state is well understood and the progression of the event is documented. The scribe calls out potential misalignments (“You just said *foo,* but the latest update from the field was *bar.* Which is correct?”) and requests formal updates when key information is missing from the timeline. This role is especially critical in prolonged events, where accurate information is key to ramping up people who join late and for retracing steps during the inevitable retrospective writeup. Note that despite the name, this role *should not be* just a stenography task. When scribes are doing their jobs well, they are vital partners: multimedia presenters, fact-checkers, and gut-checkers, as well as note takers. They work in tandem with coordinators to keep the incident meeting flowing and effective.
-->

结构化事件响应的核心原则是确立明确的角色和期望，让响应者将认知力量用于缓解，而不是去想出谁该呼叫或应该做什么。在这个模型中，SRE 通过两个独立且始终不渝的角色（即不是主角色和次要角色，而是同时激活的两个主要角色）来引导和推动事件响应和解析：

- *事件协调员*是总体事件和会议主持人。但他们知道副团队的所有角色，协调员使团队保持正轨，并在高级别处理活动，必要时将分组分开，以便确定细节，同时不干扰主要团队。他们管理不同意见，确保安全和缓解仍然是优先事项。它们是 IRT 的交响曲中的*导师*：他们自己不演奏乐器，而是指挥音乐家。
- *事件记录*是会议期间主要记录员和屏幕介绍员。他们确保人们充分了解当前状况，并记录事件的进展。文稿提到可能存在的错位（“你刚才说*，*，但从字段得到的最新更新是*栏中。*，这是正确的？”），并要求在关键信息从时间线上丢失时正式更新。在长期事件中，这一作用特别重要，准确的信息是激起晚期加入的人和在不可避免的追溯性写作期间采取追寻步骤的关键。注意，尽管有这个名字，这个角色*不应该是*只是一个速记任务。当文员工作顺利时，他们是重要的伙伴：多媒体介绍者、事实检查者、检查者以及记录员。他们与协调员合作，使事件会议保持畅通和有效。

<!-- English original
Together, the coordinator and scribe guide the incident response while consulting the assembled on-call experts. They utilize predefined decision matrices and escalation policies, bringing in additional or higher-level stakeholders as needed. Once the incident has been resolved (or at least mitigated), the pair can call an end to the response effort. All that remains are the traditional post-incident tasks, delegated to appropriate owners: cleaning up any temporary incident measures, writing up a retrospective, and implementing action items to prevent <a id="ref-id2939"></a><a id="ref-id2940"></a>similar issues in the future.
-->

协调员和文员共同指导事件响应，同时与集合的专家值班协商。它们利用预先确定的决定矩阵和升级政策，根据需要增加或提高利益相关方。一旦事件得到解决（或至少减轻），对子可以要求结束响应努力。剩下的只是传统的事故后任务，交给适当的业主：清理任何临时事件措施，写出一个回顾，以及实施行动项目以防止<a id="ref-id2939"></a><a id="ref-id2940"></a>今后出现类似问题。

<!-- English original
<a id="sec-32"></a>
-->

<a id="sec-32"></a>

<!-- English original
#### Why SRE can manage a crisis and not just an outage
-->

#### 为什么 SRE 既能处理服务中断，也能管理危机

<!-- English original
Waymo SRE also does<a id="ref-imag_wmirsaf"></a><a id="ref-ir_wmsaft"></a> traditional SRE incident management for distributed systems and customer-facing services, but what differentiates the team are these additional, broader incident management responsibilities. Waymo SRE’s coordinator and scribe have non-engineering responsibilities. Their roles are analogous to the incident commander and communications lead roles from traditional IMAG, but the incidents they handle at Waymo are not limited to software engineering; they may range from injury and property damage to regulatory response or more. So why have reliability *engineers* taken ownership of these roles to solve *non-engineering* problems? There are a number of reasons:

- SREs are a mix of incident responders and engineers. While the coordinator and scribe roles do not require engineering expertise, they are the epitome of pure incident management. Other roles at Waymo may know more about the details of a given event, but none are as continuously trained in incident management. Letting SREs serve as high-level facilitators reuses this unique skillset.
- The role of a coordinator or incident commander is always to ensure the issue is mitigated—*not to resolve it themselves* (see [Chapter 10](10-Incident-Management-and-On-Call.md#ref-ch10)). This positions SREs as experts in the *incident management process* itself, not necessarily as experts in the system involved in the incident.
- SREs *are also* engineers, and at Waymo the SRE team is on-call for the tooling used to escalate and organize an incident-level event. The same is true for several of the key tools frequently used during mitigation. As a result, while the core events are typically not within SRE’s domain of expertise, much of the critical supporting infrastructure and process tooling is.
- On occasion, large company-wide events *are* distributed system issues—in which case one team is trained to handle, communicate, and resolve both the technical and operational aspects seamlessly.
- As discussed throughout this book, SREs focus on process improvement and automation. Incident retrospectives often contain tooling or policy action items that are best owned by SRE. Being tightly integrated with the major event handling process allows SREs to improve organizational processes and tooling through firsthand experience.
- By training an existing SRE team to lead company-wide, nontechnical IRT rotations, the company gains structure and coordination. This leads to shorter outages and reduced severity of issues, without duplicating work or requiring significant additional headcount.
-->

Waymo SRE 也做<a id="ref-imag_wmirsaf"></a> <a id="ref-ir_wmsaft"></a> 传统 SRE 事件管理 的分布式系统和客户-facecing 服务，但区别于团队的这些额外，更广泛的事件管理 责任。Waymo SRE 的协调员和文员负有非工程化的责任。他们的角色类似于事件指挥官和传统 IMAG 的通信领头角色，但他们在 Waymo 处理的事件并不局限于软件工程；它们可能从伤害和财产损失到监管反应或更多。那么为什么可靠性*工程师* 拥有了这些角色的主人翁地位来解决*非工程设计*问题？原因如下：

- SRE 是事件响应者和工程师的混合体。虽然协调员和文员角色不需要工程专业知识，但他们是纯的缩写事件管理。Waymo 的其他角色可能更了解某个特定事件的细节，但没有任何一个角色在事件管理中受到持续训练。Letting SRE 担任高级主持人，重新使用这个独特的技能片。
- 协调员或事件指挥官的作用总是为了确保问题得到缓解——*而不是自己解决*（见[第 10 章](10-incident-management-and-on-call.md#ref-ch10)）。这个职位 SRE 作为*事件管理 进程*本身的专家，不一定是事件所涉系统中的专家。
- SRE *也为* 工程师，在 Waymo，SRE 团队是用来升级和组织事件级活动的工具的值班。在缓解措施期间经常使用的若干关键工具也是如此。因此，虽然核心活动通常不在 SRE 的专门知识范围内，但关键的支持基础设施和流程工具却大多在其中。
- 有时，全公司大型活动*已经*分布式系统的问题——在这种情况下，一个团队接受培训，能够无缝地处理、沟通和解决技术和业务两方面的问题。
- 如本书通篇所讨论，SRE 注重流程的改进和自动化。事件追溯往往包含工具或政策行动项目，这些物品最好为 SRE 所有。与重大事件处理过程紧密结合，使 SRE 能够通过第一手经验改进组织过程和工具化。
- 通过训练一个现有的 SRE 团队来领导全公司，非技术性 IRT 轮替，公司获得了结构和协调。这导致问题缩短服务中断，降低严重程度，不重复工作，也不需要大量额外人数。

<!-- English original
Ultimately, the idea of using incident management for safety-forward, non-engineering emergencies is not new—organizations and governments have been doing so in some form for decades. The novel aspect of Waymo’s approach was reusing an existing specialist engineering role—SRE—to apply its outage management <a id="ref-id2941"></a><a id="ref-id2942"></a>skill set to broader incident management across the company.
-->

最终，利用事件管理进行安全前期、非工程紧急情况的想法并不是新的组织，几十年来，各国政府一直以某种形式这样做。Waymo 的方法的新方面是重新利用现有的专业工程角色——SRE——将其服务中断管理<a id="ref-id2941"></a><a id="ref-id2942"></a> 技能集运用到整个公司的更广泛的事件管理。

<!-- English original
<a id="sec-33"></a>
-->

<a id="sec-33"></a>

<!-- English original
#### When SRE is—and is not—a good fit for crisis coordinator
-->

#### SRE 何时适合担任危机协调员，何时不适合

<!-- English original
SREs owning broad <a id="ref-imag_ccordcons"></a><a id="ref-ir_cordcons"></a>incident management practices does not fit every business or industry. There are, however, simple hallmarks to consider when evaluating this expanded role for SREs: the optimal “Goldilocks” organizational size and the diversity of job functions. If your company meets these criteria, it may achieve better use of human resources and more effective incident management outcomes by opting for the SRE-led incident model.
-->

SRE 拥有广义<a id="ref-imag_ccordcons"></a><a id="ref-ir_cordcons"></a>事件管理的做法并不适合每一个商业或行业。然而，在评价这一扩大作用时，有简单的标志 SRE：最佳的“金刚”组织规模和工作职能的多样性。如果贵公司符合这些标准，则通过选择 SRE-引领事件模式，可以实现人力资源的更好利用和更有效的事件管理结果。

<!-- English original
The first factor to consider is a company’s relative size. Exact sizes will clearly vary, but in general this model is not a good fit for very small companies (such as early startups) or very large companies (5,000+ employees). On the smaller end of the spectrum, most startups will operate in a more ad hoc manner during major emergencies, and it is likely that anyone who can help will be involved in “all hands on deck” events. On the other end, large enough companies will probably have the resources to staff dedicated full-time corporate incident responders, reducing the need for SREs to fill this role. The sweet spot for SRE-led management of major company incident-level events is after “everyone senior hop on the video call” becomes untenable (and it *does* become untenable, sooner than you might expect) and before “we have dedicated teams just to handle these emergencies.”
-->

考虑的第一个因素是公司相对规模。确切的大小会明显不同，但一般来说，这种模式并不适合非常小的公司（如早期的创业公司）或非常大的公司（5,000+员工）。在较小的频谱端，大多数创业企业将在重大紧急情况下以更临时的方式运作，任何能够提供帮助的人都有可能参与“全体靠甲板”的活动。另一方面，足够大的公司可能拥有资源给专职全时公司事件应对人员，从而减少了 SRE 填补这一角色的需要。SRE-领导管理大公司事件级事件的甜点是，“每个高层都上电视”变得站不住脚（*已经*变得站不住脚，比你们可能预期的要快），以及“我们只有专门团队来处理这些紧急情况”之后。

<!-- English original
The second important aspect is the diversity of job roles within the company. SRE managing nontechnical IRTs works best if the nature of the company and the anticipated events require broad cross-functional participation. This is because SREs serving as non-domain-expert incident managers provide the most value when many disparate roles need to work in concert, and SRE can provide incident management value by *coordinating* those efforts. If a company is almost entirely made up of engineers and expects primarily engineering events, a more traditional technical IRT role for SRE is sufficient. On the other hand, if marketing represents 75% of the workforce and SRE is only a small part of operations, it may make more sense for marketing leaders with greater context to serve as IRT leads. The guideline here is that if an SRE-led IRT would continually defer to a <a id="ref-id2943"></a><a id="ref-id2944"></a>single group for most incidents, this model may not be a good fit.
-->

第二个重要方面是公司内部工作角色的多样性。SRE 管理非技术性 IRTs 如果公司的性质和预期的事件需要广泛的跨职能参与，则最有效。这是因为 SRE 作为非域专家事件管理人员，当许多不同角色需要协同工作时，提供的价值最大，SRE 可以通过*协调*这些努力提供事件管理价值。如果一家公司几乎完全由工程师组成，并且主要期望工程事件，那么一个比较传统的技术 IRT 作用 SRE 就足够了。另一方面，如果市场营销代表 75%的劳动力，SRE 只是业务的一小部分，那么对于背景较广的市场营销领导者来说，可能更有意义地充当 IRT 的领头人。这里的准则是，如果 SRE- 带领的 IRT 将持续地服从于<a id="ref-id2943"></a><a id="ref-id2944"></a> 多数事故的单一群体，这种模式可能不合适。

<!-- English original
<a id="sec-34"></a>
-->

<a id="sec-34"></a>

<!-- English original
## SRE for Security and Privacy
-->

## 安全与隐私领域的 SRE

<!-- English original
SRE’s incident<a id="ref-sec_rskidcons"></a><a id="ref-rskman_rskid"></a> management skill set isn’t the only versatile asset that can be used cross-functionally. Successful reliability engineering depends on attitudes of constructive pessimism—that is, looking at a system and understanding where its weak points are, under what conditions and in what ways those weak points might fail, and how they might be reinforced, redesigned, or even removed.<sup><a id="ref-id2945-marker"></a>[5](#ref-id2945)</sup>
-->

SRE 事件<a id="ref-sec_rskidcons"></a> <a id="ref-rskman_rskid"></a> 管理技能集并非唯一能跨功能使用多功能资产。成功的可靠性工程取决于建设性悲观的态度——即审视一个系统，并了解其弱点所在之处、在什么条件下和以何种方式使这些弱点失效，以及如何加强、重新设计甚至消除这些弱点。<sup><a id="ref-id2945-marker"></a>[5](#ref-id2945)</sup>

<!-- English original
SRE is just one discipline that uses these lenses to manage risk within tolerable levels; several other roles, with whom SREs often interact, also share these attitudes—it’s just that the adversary varies. SRE’s adversary is, in some sense, the simple fact that with sufficient scale, even one-in-a-billion chances happen frequently enough to need to be reckoned with. Adjacent roles consider other adversaries: most familiarly, in the security context, someone trying to abuse a system and use it for unintended purposes. Similarly, in the privacy context, an adversary might be attempting to use the system in unanticipated ways to discover information about other users that they shouldn’t be able to know.
-->

SRE 只是一个用这些镜头来管理可容忍级别内风险的学科；其他几个角色，经常与他们 SRE 互动，也分享这些态度——只是对手的差别。SRE 在某种程度上，对手只是一个简单的事实，即只要有足够的规模，甚至十亿分之一的机会就能够经常发生，需要加以考虑。相邻角色考虑其他对手：最熟悉的是，在安全方面，有人试图滥用一个系统，并将其用于无意的目的。类似地，在隐私方面，对手可能试图以意想不到的方式利用这个系统来发现其他用户的信息，而他们不应该知道这些信息。

<!-- English original
Modeling threats to privacy, reliability, and security is a key part of how an effective engineer assesses systems, both as designed and as instantiated.<sup><a id="ref-id2946-marker"></a>[6](#ref-id2946)</sup> While an SRE might identify insufficient capacity as a threat and consider load shedding, diverting traffic to other locations, or degrading the quality of responses as possible mitigations, a privacy engineer might appraise the same system for risk of reidentification and mitigate that with anonymization or strict limits on data access and retention.
-->

模拟对隐私的威胁，可靠性，安全是有效工程师评估系统的关键部分，<sup><a id="ref-id2946-marker"></a>[6](#ref-id2946)</sup> 虽然 SRE 可能将能力不足视为威胁，并考虑卸载。，将交通转向其他地点，或降低应对措施的质量，以尽可能缓解，隐私工程师可以评估同样的系统，以识别和减少重新识别的风险，同时匿名化或严格限制数据的获取和保留。

<!-- English original
Privacy, reliability, and security also share many day-to-day tasks, albeit flavored by their respective domains. Each function:

- Responds to incidents<sup><a id="ref-id2947-marker"></a>[7](#ref-id2947)</sup>
- Tries to learn from incidents and identify mitigations, preventions, or even architectural and structural approaches to make entire classes of failure impossible
- Builds consensus and ideally implements these responses
- Documents what’s been learned for future benefit
-->

隐私、可靠性和安全性也分担许多日常任务，尽管它们各自领域都有其味道。每项职能：

- 对事件的反应<sup><a id="ref-id2947-marker"></a>[7](#ref-id2947)</sup>
- 努力从各种事件中学习，找出缓解措施、预防措施，甚至建筑和结构方法，使所有类别的失败都不可能发生
- 建立共识，最好落实这些对策
- 文件：为未来受益而学到的东西

<!-- English original
When a new vulnerability is discovered, security and SRE teams often work hand in hand to patch it across the fleet as fast as possible, without compromising availability. The following sections describe <a id="ref-id2948"></a><a id="ref-id2949"></a>some events that demonstrate the critical connection between security and reliability.
-->

当发现新的弱点时，保安和 SRE 团队经常携手努力，尽可能快地在舰队中补上，而不妥协可用性。以下各节描述<a id="ref-id2948"></a><a id="ref-id2949"></a>一些事件，表明安全与可靠性之间的关键联系。

<!-- English original
<a id="sec-35"></a>
-->

<a id="sec-35"></a>

<!-- English original
### IT Disruptions After Crowdstrike Software Update
-->

### CrowdStrike 软件更新引发的 IT 服务中断

<!-- English original
On July 19, 2024, businesses <a id="ref-id2950"></a>across the world reported widespread IT disruptions caused by the CrowdStrike Falcon security software (an endpoint protection platform providing a range of security services). The affected organizations spanned a wide range of [industries](https://oreil.ly/tm5dJ). Google Cloud [detected](https://oreil.ly/zU2yl) some customer Windows VMs running on Google Compute Engine (GCE) experiencing blue screens of death and crashloops. The VMs, which were running CrowdStrike Falcon, began to fail after a CrowdStrike software update. CrowdStrike quickly deployed a [fix](https://oreil.ly/C-Hiv), but some customer impact remained.
-->

2024 年 7 月 19 日，全世界企业<a id="ref-id2950"></a>报道，由于 CrowdStrike Falcon 安全软件（一个提供一系列安全服务的端点保护平台）造成的大范围中断 IT。受影响的组织涵盖范围很广[工业](https://oreil.ly/tm5dJ)。Google Cloud [检测](https://oreil.ly/zU2yl) 一些客户 Windows VMs 运行在 Google 计算引擎 （GCE） 经历死亡和崩溃的蓝色屏幕。VMs 运行着"CrowdStrike Falcon"的"The"在 CrowdStrik 软件更新后开始失败。人群冲击很快部署了一个[固定](https://oreil.ly/C-Hiv)，但一些顾客撞击仍然存在。

<!-- English original
As pointed out in [Chapter 15](https://oreil.ly/f2Ds6) of *Building Secure and Reliable Systems*, “Most systems eventually fail. Your ability to investigate a complex system relies on a number of factors: in addition to having access to adequate logs and information sources for debugging, you need proper expertise.” During the CrowdStrike event, Google’s customer support teams received many requests. Their first task was to figure out who could determine contributing factors and fix the issue for customers, which required an understanding of [roles and responsibilities](https://oreil.ly/lE_uA). Even though GCE SRE seemed like the appropriate team to investigate, its scope didn’t include incidents related to guest environment–specific issues; its focus was on the VM infrastructure. The second team support tried to reach was the Guest OS engineering team, who also couldn’t help, as CrowdStrike is third-party software that customers install manually on their VMs and is not shipped as part of Google’s Windows images. Ultimately, support reached out to CrowdStrike, and they collaborated to find a solution.
-->

正如*建立安全和可靠的系统*中的[第 15 章](https://oreil.ly/f2Ds6)指出的，“大多数系统最终都失败了。您调查复杂系统的能力取决于一些因素：除了能够获取足够的日志和调试的信息来源外，您还需要适当的专业知识。” 在人群冲击事件期间，Google 客户支持团队收到了许多请求。他们的第一项任务是找出谁可以确定促成因素，并为客户解决问题，这需要了解[作用和责任](https://oreil.ly/lE_uA)。GCE SRE 似乎是调查的适当团队，但范围不包括与客家环境有关的事件，而侧重于 VM 基础设施。第二支团队支援试图达到的是 Guest OS 工程团队，他们也无奈，因为 CrowdStrike 是第三方软件，客户在他们的 VMs 上手动安装，而不是作为 Google 的 Windows 图像的一部分被运走。最终，支持向人群施特里克，他们合作找到一个解决方案。

<!-- English original
While Google Cloud services were not directly affected, the Google Cloud Team worked closely with CrowdStrike to help our customers resolve any remaining issues (for example, by running commands on a recovery machine in Google Cloud to remediate the affected files—see [GitHub](https://oreil.ly/N_qI8)). Successfully responding to this reliability disruption required customer support teams to work across organizational boundaries, collaborating with both SRE and security teams to identify the root causes of the problem caused by the security software.
-->

Google Cloud 服务没有受到直接影响，但 Google Cloud 团队与 CrowdStrike 密切合作，帮助我们的客户解决任何遗留问题（例如，在 Google Cloud 运行一个恢复机指令，以补救受影响的文件——见[基图](https://oreil.ly/N_qI8)）。成功应对这种可靠性干扰需要客户支助团队跨组织范围开展工作，与 SRE 和安全团队合作，以查明安全软件造成的问题的根本原因。

<!-- English original
<a id="sec-36"></a>
-->

<a id="sec-36"></a>

<!-- English original
### Log4j Vulnerability
-->

### Log4j 漏洞

<!-- English original
Apache Log4j<a id="ref-lg4j_vuln"></a> is an open source, Java-based logging framework that collects and manages information about system activity—an important capability for [investigating issues](https://oreil.ly/zA7Si). Log4j is free, simple to use, and effective in its intended function, making it popular among Java developers, who have embedded it into countless software packages.
-->

Apache Log4j <a id="ref-lg4j_vuln"></a>是一个开源的，基于 Java 的日志框架，它收集和管理系统活动的信息——这是[调查问题](https://oreil.ly/zA7Si)的重要能力。Log4j 是自由的，简单的使用，并且有效实现其预期的功能，使其在 Java 开发者中流行，他们已经嵌入了无数软件包。

<!-- English original
In November 2021, a vulnerability was identified that could allow an attacker to compromise a system running Log4j and execute arbitrary code on the vulnerable server. The National Institute of Standards and Technology (NIST) published a critical CVE (Common Vulnerabilities and Exposures, a system for cataloging vulnerabilities) in the National Vulnerability Database with a severity of 10/10 (the highest level). According to the [Cyber Safety Review Board](https://oreil.ly/6F5RN), the vulnerability could be exploited by sending specially crafted log messages to Log4j. An attacker who could control log messages or their parameters could execute arbitrary code loaded from remote servers when message lookup substitution was enabled (see [“Google Cloud Recommendations for Investigating and Responding to the Apache *Log4j 2* Vulnerability”](https://oreil.ly/QGFx9)).
-->

2021 年 11 月，发现一种易制毒性，可能让攻击者破坏运行 Log4j 的系统，并在易制毒服务器上执行任意代码。国家标准和技术研究所（NIST）在国家脆弱性数据库中发表了一份批评 CVE（共同脆弱性和接触，一种脆弱性分类系统），其严重程度为 10/10（最高水平）。[网络安全审查委员会](https://oreil.ly/6F5RN) 根据，通过向 Log4j 发送专门设计的日志信息，可以利用这种脆弱性。能够控制日志消息或其参数的攻击者可以在消息搜索替换启用时执行从远程服务器上加载的任意代码（参见[“Google 关于调查和应对阿帕奇人脆弱性的云建议*日志 4j 2*”](https://oreil.ly/QGFx9)）。

<!-- English original
As the scope and urgency of the Log4j vulnerability came to light, Google’s central security team engaged with Tech IRT to respond to the issue. Tech IRT activated teams within each department to create scalable response groups to address the issue across the organization. Each response group was required to execute a Code Red.<sup><a id="ref-id2951-marker"></a>[8](#ref-id2951)</sup> The exit criteria of the Code Red included multiple requirements, among which were upgrading all instances of Log4j to a safe version, filing exceptions where upgrading was temporarily not feasible, and documenting the status of each system a team was responsible for. These initial steps were coordinated centrally by SRE and security.
-->

随着 Log4j 脆弱性的范围和紧迫性曝光，Google 与 Tech 合作的中央安全团队 IRT 应对这一问题。Tech IRT 在每个部门内启动团队，以建立可扩展的响应团队，解决整个组织的问题。每个响应组被要求执行一个代码 Red. <sup><a id="ref-id2951-marker"></a>[8](#ref-id2951)</sup>代码 Red 的退出标准包括多个要求，其中包括将 Log4j 的所有实例升级为安全版本，在暂时不可行的情况下归档例外，并记录一个团队负责的每个系统的状况。这些初步步骤由 SRE 和安全部门集中协调。

<!-- English original
As the internal investigations progressed, communication and customer support teams worked on publishing security advisories, sending [Mandatory Service Announcements (MSAs)](https://oreil.ly/eVH2j) when customer action was needed, and sharing relevant information.
-->

随着内部调查的进展，通信和客户支助团队致力于发布安全建议，在需要客户采取行动时发送[强制性服务通知 （MSAs）](https://oreil.ly/eVH2j)，并分享相关信息。

<!-- English original
The large-scale response required collaboration across SRE, security, technical program management, product, support, communications, and legal teams. One thing that went particularly well was defining an end-to-end process flow at the start of the Code Red. Additionally, maintaining an overview of products that had identified a risk and required remediation enabled centralized tracking of progress and code changes without requiring direct communication with a given point of contact. Executive and senior leadership sponsorship, engagement, and prioritization were critical during the response, which took place during the holiday season code freeze. One area for improvement that was identified was the verification process: product teams could have used more specific instructions about how to demonstrate that they had upgraded their systems to a safe version.
-->

大规模应对需要在整个 SRE、安全、技术程序管理、产品、支助、通信和法律团队之间开展合作。特别成功的一个事情是，在"红色代码"开始时定义了端到端流程流。此外，对已查明风险和需要补救的产品进行总体审查，使得能够集中跟踪进展和代码变化，而无需与特定联络点进行直接沟通。行政和高级领导赞助、参与和确定优先次序在节日守则冻结期间采取的应对措施至关重要。查明的一个改进领域是核查过程：产品团队本来可以使用更具体的指示，说明如何证明它们已经将其系统升级为安全版本。

<!-- English original
Aside from the specifics of the Log4j vulnerability event, the broader reason we believe strong collaboration between SRE and security is important is detailed in [Chapter 1 of *Building Secure and Reliable Systems*](https://oreil.ly/9kx2j). Recovering quickly, investigating systems and logs, thorough crisis management following the IMAG protocol, and the organizational structure of Tech IRT all contribute to an effective response to large-scale security incidents.
-->

除了 Log4j 脆弱性事件的具体内容外，我们认为 SRE 与安全之间强有力的协作很重要的更广泛原因在[*建立安全和可靠的系统* 第一章国家](https://oreil.ly/9kx2j)中详细叙述。迅速恢复，调查系统和日志，按照 IMAG 协议进行彻底的危机管理，以及 Tech 的组织结构 IRT 都有助于有效应对大规模安全事件。

<!-- English original
There’s much for practitioners in software quality, privacy, reliability, and security to learn from adjacent disciplines: don’t be afraid to examine what your counterparts have learned over the years and see whether there<a id="ref-id2952"></a> are lessons of value you can bring to bear in your organization.
-->

软件质量、隐私、可靠性和安全性方面，有很多从相邻学科中学习的从业者：不要害怕检查你的同行多年来学到了什么，看看是否有<a id="ref-id2952"></a> 你组织中可以汲取的价值教训。

<!-- English original
<a id="sec-37"></a>
-->

<a id="sec-37"></a>

<!-- English original
## Conclusion
-->

## 小结

<!-- English original
Implementing SRE principles outside of major tech companies requires a cultural shift rather than a simple tooling mandate. The primary challenge is adapting proven reliability principles and practices into a flexible toolkit tailored to your organization. To succeed, you’ll need to select the practices with the greatest impact (such as defining SLOs and SLIs, reducing toil, and encouraging a blameless postmortem culture) that align with your company’s unique scale, budget, business priorities, and regulatory constraints. You and your organization must do the work to define what SRE means for you. Your adoption of SRE may manifest as platform engineering, a specialized on-call rotation, or an enhanced DevOps function. Once that work is done, you need to ensure the new SRE team has the autonomy and management buy-in necessary to enable the engineering work required to elevate your standard of reliability.
-->

执行 SRE 主要技术公司之外的原则需要文化转变而不是简单的工具任务。主要的挑战是如何将经过验证的可靠性原则和做法纳入一个适合贵组织的灵活工具包。要想取得成功，你需要选择影响最大的做法（例如定义 SLO 和 SLI，减少琐务，鼓励无责文化事后复盘），这与你公司的独特规模、预算、业务重点和监管限制相一致。你和你的组织必须做工作，以定义 SRE 对你意味着什么。您的通过 SRE 可能表现为 平台工程，一种专门的 轮值，或者一种增强的 DevOps 函数。一旦完成这项工作，你必须确保新的 SRE 团队拥有必要的自主和管理接受能力，以便能开展提高你可靠性标准所需的工程工作。

<!-- English original
## Notes
-->

## 注释

<!-- English original
<a id="ref-id2913"></a>
<sup>[1](#ref-id2913-marker)</sup> As recommended in [“On-Call Considerations”](06-Organizational-Structures-for-SRE.md#ref-ch06_on_call_considerations).
-->

<a id="ref-id2913"></a>
<sup>[1](#ref-id2913-marker)</sup> 如[“值班考虑”](06-organizational-structures-for-sre.md#ref-ch06_on_call_considerations)中所建议的。

<!-- English original
<a id="ref-id2927"></a>
<sup>[2](#ref-id2927-marker)</sup> Generic mitigations are actions that can reduce the duration or impact of a wide variety of production outages, rather than being tailored to a single, specific failure scenario.
-->

<a id="ref-id2927"></a>
<sup>[2](#ref-id2927-marker)</sup> 一般性缓解是指能够减少多种生产过程的长度或影响服务中断，而不是针对单一，具体的失败情景而专门设定的行动。

<!-- English original
<a id="ref-id2931"></a>
<sup>[3](#ref-id2931-marker)</sup> E.g., [r9y](https://r9y.dev).
-->

<a id="ref-id2931"></a>
<sup>[3](#ref-id2931-marker)</sup> 英格，[r9y （韩语）。](https://r9y.dev)。

<!-- English original
<a id="ref-id2933"></a>
<sup>[4](#ref-id2933-marker)</sup> As described in [“Kitchen Sink”](07-SRE-Engagement-Models.md#ref-ch07_kitchen_sink).
-->

<a id="ref-id2933"></a>
<sup>[4](#ref-id2933-marker)</sup> 如[“Kitchen Sink” （英语）。](07-sre-engagement-models.md#ref-ch07_kitchen_sink) 所述。

<!-- English original
<a id="ref-id2945"></a>
<sup>[5](#ref-id2945-marker)</sup> Todd Underwood’s talk [“PostOps: A Non-Surgical Tale of Software, Fragility, and Reliability”](https://oreil.ly/5ux36) at the 27th Large Installation System Administration Conference (LISA ’13); the slides are also [available](https://oreil.ly/axmmO).
-->

<a id="ref-id2945"></a>
<sup>[5](#ref-id2945-marker)</sup> Todd Underwood 在 27 届大型安装系统管理大会上的讲话[“后 Ops：软件、脆弱性和可靠性的非超自然故事”](https://oreil.ly/5ux36) （LISA13）；幻灯片也是[备有](https://oreil.ly/axmmO)。

<!-- English original
<a id="ref-id2946"></a>
<sup>[6](#ref-id2946-marker)</sup> For an overview of threat modeling, largely in the security context, see [Chapter 14](https://oreil.ly/E2lLz) of Heather Adkins et al.’s *Building Secure and Reliable Systems* (O’Reilly, 2020) and Gayathri Mohan and Jim Gumbley’s [“2025 article “Threat Modeling Guide for Software Teams”](https://oreil.ly/qjF3b). In the privacy context, see Cara Bloom’s PEPR ’22 talk [“Privacy Threat Modeling”](https://oreil.ly/yZOCP). In the reliability context, see [Chapter 12](12-Safety-Engineering-for-SRE-with-STPA-and-CAST.md#ref-ch12).
-->

<a id="ref-id2946"></a>
<sup>[6](#ref-id2946-marker)</sup> 关于威胁模型的概述，主要在安全背景下，参见[第 14 章](https://oreil.ly/E2lLz) Heather Adkins et al.的*建立安全和可靠的系统* （O'Reilly，2020）和 Gayathri Mohan 和 Jim Gumbley 的[“2025 年条款“软件团队威胁示范指南”](https://oreil.ly/qjF3b)。隐私背景，见 Cara Bloom 的 PEPR22 话 [“隐蔽威胁模型”](https://oreil.ly/yZOCP)。可靠性方面，见[第 12 章](12-safety-engineering-for-sre-with-stpa-and-cast.md#ref-ch12)。

<!-- English original
<a id="ref-id2947"></a>
<sup>[7](#ref-id2947-marker)</sup> See Lea Kissner’s presentation [“When Things Go Wrong”](https://oreil.ly/mZat1) at the PEPR Conference (2020) for privacy incident response. For an overview of the (extensive) security response considerations, see Alex Nelson et al.’s [“Incident Response Recommendations and Considerations for Cybersecurity Risk Management”](https://oreil.ly/xAfwD), NIST Special Publication 800-61 Revision 3, 2025; and [Chapter 17 of *Building Secure and Reliable Systems*](https://oreil.ly/CDHo8) by Heather Adkins et al. (O’Reilly, 2020).
-->

<a id="ref-id2947"></a>
<sup>[7](#ref-id2947-marker)</sup> 参见 Lea Kissner 在 PEPR 大会上的发言[“当事情发生错误时”](https://oreil.ly/mZat1) 隐私问题事件响应。关于（广义）安全反应考虑的概述，见 Alex Nelson 等人[“事件响应 网络安全风险管理的建议和考虑”](https://oreil.ly/xAfwD)，NIST 特别出版物 800-61 Review 3， 2025；和[*建立安全和可靠的系统* 第 17 章国家](https://oreil.ly/CDHo8) Heather Adkins 等人（O ' Reilly，2020）。

<!-- English original
<a id="ref-id2951"></a>
<sup>[8](#ref-id2951-marker)</sup> Google uses color codes to denote the severity of different types of emergencies and strategic initiatives. Code Red is the highest priority code, for problems that are already causing major damage or will cause damage in the next 24 to 48 hours. Code Yellow is the second highest, for problems that may cause business issues, or outages, over the next quarter.
-->

<a id="ref-id2951"></a>
<sup>[8](#ref-id2951-marker)</sup> Google 使用颜色代码来表示不同类型的紧急情况和战略举措的严重性。代码 Red 是最高优先代码，用于那些已经造成重大破坏或在未来 24 至 48 小时内将造成损害的问题。代码黄是第二高，对于可能引起商业问题的问题，或者服务中断，在下一季度。

<!-- English original
---

[← Previous](21-How-AI-Supports-SRE.md) · [Contents](00-00-Contents.md) · [Next →](23-Future-of-SRE.md)
-->
