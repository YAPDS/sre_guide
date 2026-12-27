{
  "title": "第 13 章　自动化与工具",
  "heading": "第 13 章　自动化与工具",
  "weight": 24,
  "translationKey": "sre-2e/13-automation-and-tooling",
  "original": false,
  "math": true,
  "previous": "13-00-part-iv-infrastructure-design",
  "following": "14-testing"
}

> **机器翻译**：本页为机器翻译初稿，部分内容已校订。 [参与人工审校](https://github.com/YAPDS/sre_guide/issues/24)

<!-- English original
# Chapter 13. Automation and Tooling
-->


<!-- English original
<a id="ref-ch13"></a>
-->

<a id="ref-ch13"></a>

<!-- English original
*By Alex Chiang, Bharath Modhipalli, Daniel Hobe, Joanna Wijntjes, Michael Harris, Michelle Brush, Robin Roth, and Trevor Mattson-Hamilton<br> with Carmela Quinito*
-->

*作者：Alex Chiang、Bharath Modhipalli、Daniel Hobe、Joanna Wijntjes、Michael Harris、Michelle Brush、Robin Roth、Trevor Mattson-Hamilton<br>协作者：Carmela Quinito*

<!-- English original
Automation is a key aspect of SRE. SREs should strive to engineer the systems they own rather than simply operate them. Many, if not all, operational tasks can be automated.
-->

自动化是 SRE 的关键方面。SRE 应努力为它们所拥有的系统进行工程，而不是简单地操作它们。许多甚至所有的业务任务都可以自动化。

<!-- English original
Reasons to automate include:
-->

自动化的原因包括：

<!-- English original
**Saving time during<a id="ref-aut_advntgs"></a> normal operations**
-->

**<a id="ref-aut_advntgs"></a> 正常操作期间的节省时间**

<!-- English original
The main reason commonly given for automation is to save time. Productivity gurus can point out automatable aspects in practically any aspect of life and work. Any continuously running system comes with maintenance tasks. Daily or weekly tasks are very present to the engineers responsible for performing them, and it’s part of SRE culture to despise repetitive work and consider how to “automate yourself out of your current job.” While these types of tasks are likely the first that come to mind, the frequency or annoyance of a task should not be the sole motivating factor; consider also the three reasons that follow.
-->

通常为自动化给出的主要原因是节省时间。生产力高手可以指出生活和工作实际上任何方面可以自动实现的方面。任何连续运行的系统都伴随着维护任务。日常或每周任务都非常适合负责完成这些任务的工程师，而 SRE 文化中的一部分就是轻视重复性工作，考虑如何“自动退出你目前的工作 ”。尽管这些类型的任务很可能是第一个想到的任务，但任务频率或烦恼性不应是唯一的激励因素；还应考虑随后的三个原因。

<!-- English original
**Saving time in emergencies**
-->

**紧急情况下的节省时间**

<!-- English original
Automation can reduce the time it takes to detect, triage, mitigate, or resolve an incident. While the savings in terms of time might seem small, their business impact can be large. Ensuring that a full outage of a large online shop on Cyber Monday gets mitigated after 5 instead of 15 minutes will likely be more important to the business than cutting an hour from a weekly release qualification process. Some tight SLOs are defendable only through full automation. Automated systems can take action within seconds, whereas human operators typically need many minutes, depending on the complexity of the problem.
-->

自动化可以缩短探测，分解，减轻或解决事件所需的时间。虽然时间方面的节省可能看起来很小，但其商业影响可能很大。确保网络星期一大型网上商店的服务中断在 5 分钟而不是 15 分钟后得到缓解，对企业来说可能比每周一次的发布资格审查程序缩短一小时更重要。一些紧 SLO 只能通过完全自动化进行防御。自动化系统可以在几秒钟内采取行动，而人类操作人员通常需要很多分钟，这取决于问题的复杂性。

<!-- English original
**Consistency**
-->

**一致性**

<!-- English original
Human operators can make mistakes or miss a step, particularly in high-stress situations. Automation improves consistency, making processes more predictable and repeatable while also facilitating monitoring. This consistency is particularly important during incidents, as emergency mitigations often come with elevated privileges and thus increased risk. The stress of dealing with a never-before-seen outage might cause an on-caller to make mistakes, while automation (even if it handles only a subset of the mitigation steps) will stoically move along.
-->

人类操作者可能犯错误或错过一步，特别是在高压情况下。自动化提高了一致性，使过程更加可预测和可重复，同时便利监控。这种一致性在事件期间尤其重要，因为紧急缓解往往具有更高的特权，因而增加了风险。处理永不见 服务中断的压力可能导致待召者犯错误，而自动化（即使它只处理一个子集的缓解步骤）则会逐渐地前进。

<!-- English original
**Scalability**
-->

**可扩展性**

<!-- English original
Once automated, processes can be scaled, either horizontally (e.g., updating 1,000 servers in parallel) or by integrating them into higher-level automation. Eventually, a collection of tools, automation, and opinionated configuration can evolve into a platform, with a central team maintaining capabilities that many downstream teams can use. With a larger user base, the return on investment for automation improves. For example, if automated monitoring of exceptions raised in production systems gains a feature to generate code fixes for common issues, all users of the platform will benefit.
-->

一旦自动化，进程可以进行横向的（例如平行更新 1000 个服务器）或通过将它们整合到更高层次的自动化中来进行规模化。最终，工具集，自动化，和有见解的配置可以演化成一个平台，一个中央团队保持许多下游团队可以使用的能力。随着用户基础的扩大，自动化投资的回报率有所上升。例如，如果对生产系统中提出的例外进行自动监控，从而获得一个功能，为共同问题生成代码修正，平台的所有用户都将受益。

<!-- English original
These reasons should all be <a id="ref-id2016"></a>weighed when considering what to automate. In [“When to Automate and When Not To”](#ref-ch13_when_to_automate_and_when_not_to), we’ll discuss how to decide on concrete projects.
-->

考虑什么是自动化时，这些理由都应该<a id="ref-id2016"></a>权衡。内[“何时自动和何时不自动”](#ref-ch13_when_to_automate_and_when_not_to)讨论如何决定具体项目。

<!-- English original
<a id="sec-1"></a>
-->

<a id="sec-1"></a>

<!-- English original
## Levels of Automation
-->

## 自动化的层次

<!-- English original
Automation evolves and should <a id="ref-aut_lev"></a>always be driven by requirements. This evolution typically goes through the following levels:
-->

自动化不断演变，应当<a id="ref-aut_lev"></a>总是由要求驱动。这种演变通常通过以下几个层次：

<!-- English original
**No automation**
-->

**没有自动化**

<!-- English original
A proof-of-concept <a id="ref-id2017"></a>application does not require automated database migrations, and it might even be fine to push updates manually. Similarly, for a <a id="ref-id2018"></a>service at the end of its lifecycle, it’s likely not worth investing in automating service-specific processes.
-->

概念证明<a id="ref-id2017"></a>应用程序不需要自动数据库迁移，手工推更新甚至可能很好。类似地，对于一个<a id="ref-id2018"></a>在其生命周期结束时的服务，它可能不值得投资实现服务特定流程的自动化。

<!-- English original
**Partial automation**
-->

**部分自动化**

<!-- English original
As cases for automation are identified, they will be implemented progressively. Even partial automation can provide significant benefits, and it may be sufficient for infrequent procedures where fully automating the process would be difficult or infeasible. For example, per-customer customizations of a software product for its initial launch might best be partially automated. In this case, it’s reasonable to retain some manual steps, especially if that means shipping to the first clients a day earlier.
-->

随着自动化案例的确定，将逐步实施。即使部分自动化也能带来重大好处，而且如果程序完全自动化会很困难或不可行，那么就可能就足够不经常的程序了。例如，软件产品首次推出时按客户定制的软件产品，最好能部分自动化。在这种情况下，保留一些人工步骤是合理的，特别是如果这意味着提前一天向第一批客户发货。

<!-- English original
There can be a risk of getting stuck at partial automation (see [“Incremental Automation”](#ref-ch13_incremental_automation)), however, which can prevent the key benefits of consistency and scalability.
-->

然而，可能会有被部分自动化卡住的风险（见[“递增自动化”](#ref-ch13_incremental_automation)），这可以防止一致性和可扩展性的关键好处。

<!-- English original
**Full automation**
-->

**完全自动化**

<!-- English original
Automating all steps lets you reap all the benefits and move on to either automating at a higher level or scaling the system or SRE engagement with these new capabilities. Full automation is the key to *sublinear scaling*, which <a id="ref-id2019"></a>here means increasing business impact faster than the human effort required.
-->

自动化所有步骤可以让你收获所有好处，并进而在更高层次上实现自动化，或者在系统上进行升级，或者 SRE 与这些新能力进行接触。完全自动化是*子线性缩放*的关键，这里<a id="ref-id2019"></a>意味着比人类需要的努力更快地增加业务影响。

<!-- English original
Full automation can take different forms:
-->

完全自动化可以采取不同的形式：

<!-- English original
**Local automation**
-->

**当地自动化**

<!-- English original
As a team builds <a id="ref-id2020"></a>automation, it often starts by automating the operational tasks associated with the services it owns. Only that team benefits from this automation.
-->

随着团队建设<a id="ref-id2020"></a>自动化，它往往从自动化与它拥有的服务相关的操作任务开始。只有那支队伍从这个自动化中得益。

<!-- English original
**Platform automation**
-->

**平台自动化**

<!-- English original
Moving <a id="ref-id2021"></a>automation to a shared platform owned by a central team or offered by an external provider removes the maintenance burden from local teams and allows the benefits of automation to scale.
-->

移动 <a id="ref-id2021"></a> 自动化到中央团队拥有或外部供应商提供的共享平台，可以消除当地团队的维护负担，并允许自动化的好处规模化。

<!-- English original
**Inherent system behavior**
-->

**固有系统行为**

<!-- English original
Some kinds of automation can be made redundant by making them inherent system behavior. For example, a job syncing data between two databases becomes unnecessary if the architecture is changed so that all components access a single source of truth.
-->

某些类型的自动化可以通过将它们变成内在的系统行为而变得多余。例如，如果架构被改变，使所有组件都能访问一个单一的真象源，那么两个数据库之间的工作同步数据就没有必要了。

<!-- English original
If time savings are the only consideration, you can use the famous “Is It Worth the Time?” calculator from [*xkcd.com/1205*](https://xkcd.com/1205), shown in [Figure 13-1](#ref-ch13_fig01). In practice, however, SRE teams should also consider the consistency and scalability benefits discussed<a id="ref-id2022"></a> earlier.
-->

如果时间节省是唯一的考虑，你可以使用来自[*xkcd.com/1205 （英语）。*](https://xkcd.com/1205)的著名的“它值得时间吗？”计算器，在[图 13-1](#ref-ch13_fig01)中显示。然而，在实践中，SRE 团队也应当考虑之前讨论的连贯性和可扩展性效益<a id="ref-id2022"></a>。

<!-- English original
<a id="ref-ch13_fig01"></a>
![A comic-style chart calculating the time it is worthwhile to spend automating tasks based on their frequency and duration saved, emphasizing efficient time management.](assets/sre2_1301.png)
-->

<a id="ref-ch13_fig01"></a>
![漫画式图表，根据所节省的频率和时间计算出值得花费的自动化任务的时间，强调高效的时间管理。](assets/sre2_1301.png)

<!-- English original
**Figure 13-1. The xkcd “Is It Worth the Time?” calculator**
-->

**图 13-1. xkcd “值得时间吗？” 计算器**

<!-- English original
<a id="sec-2"></a>
-->

<a id="sec-2"></a>

<!-- English original
## Scaling Automation
-->

## 扩大自动化规模

<!-- English original
Identifying an <a id="ref-id2023"></a><a id="ref-id2024"></a>automatable flow often creates a strong impulse for engineers to streamline it, and they derive immediate satisfaction from implementing a quick, local solution. This can result in the development of numerous local tools that are far removed from the core business logic and known to only a small number of experts, with high maintenance costs. <a id="ref-id2025"></a>If an issue can be solved at the platform level at only a marginally higher cost than with local automation, directly implementing the long-term solution will yield a greater return on investment. (For more details on this, see [“Incremental Automation”](#ref-ch13_incremental_automation).)
-->

识别一个<a id="ref-id2023"></a><a id="ref-id2024"></a>可自动调节的流量往往为工程师们制造出一种强烈的冲动来精简它，他们通过实施一个快速的，局部的解决方案而获得即时的满意。这可以导致开发出许多远离核心业务逻辑，只有少数专家知道，维护成本高昂的本地工具。<a id="ref-id2025"></a> 如果一个问题能够在平台一级以略高于当地自动化的成本得到解决，直接实施长期解决方案将产生更大的投资回报。（关于这一点的更多细节，见[“递增自动化”](#ref-ch13_incremental_automation)。）

<!-- English original
Maintenance costs of local automation can be reduced by generalizing and sharing solutions. Even if only two teams share an automation solution and alternate feature development, the added attention in review and testing, as well as more frequent use, can make the difference between a brittle tool and a robust one.
-->

局部自动化的维护费用可以通过通用和共享解决方案来降低。即使只有两个团队共享自动化解决方案和备用特性开发，在审查和测试中增加的关注以及更频繁的使用，也能在脆性工具与强性工具之间产生不同。

<!-- English original
Larger organizations often establish central teams to develop shared automation and build platforms to make these capabilities available to everyone.
-->

较大的组织往往建立中央团队来开发共享自动化，并建设平台来让所有人都能获得这些能力。

<!-- English original
<a id="sec-3"></a>
-->

<a id="sec-3"></a>

<!-- English original
### Example: Capacity Provisioning
-->

### 示例：容量配置

<!-- English original
SREs at Google are <a id="ref-auto_scl_capproex"></a><a id="ref-scl_capproex"></a>typically responsible for planning and provisioning the capacity of the services they own (see [Chapter 15](15-Capacity-Planning.md#ref-ch15)). This includes choosing locations and sizing strategies. The <a id="ref-autlifcyc"></a>automation lifecycle often includes these four phases:
-->

SRE at Google 是<a id="ref-auto_scl_capproex"></a><a id="ref-scl_capproex"></a> 通常负责规划和提供他们拥有的服务的能力（见[第 15 章](15-capacity-planning.md#ref-ch15) ）。这包括选择地点和制定战略。<a id="ref-autlifcyc"></a>自动化生命周期往往包括这四个阶段：

<!-- English original
**1. Internal prototype**
-->

**1. 内部原型**

<!-- English original
Services run in a single location with a hardcoded number of replicas.
-->

服务在一个单一的地点运行，并有硬码的复制件数量。

<!-- English original
**2. Beta**
-->

**2. 贝塔**

<!-- English original
Add location redundancy and enable horizontal scaling with automatic sizing.
-->

添加位置冗余，并允许水平缩放自动缩放大小。

<!-- English original
**3. GA**
-->

**3. GA**

<!-- English original
Run services in all relevant geographic locations, estimate inorganic growth at launch, preallocate capacity, and shift sizing from replica numbers to customer usage metrics.
-->

在所有相关地理位置运行服务，估计发布时无机增长，预分配能力，并将复制数字的大小从使用量度转换为使用量度。

<!-- English original
**4. Mature**
-->

**4. 质度**

<!-- English original
Continuously optimize and automate placement and sizing to ensure redundancy while minimizing cost.
-->

持续优化和自动安放和缩小，以确保冗余，同时尽量减少费用。

<!-- English original
As the requirements for capacity provisioning tooling are shared by many services, automation can benefit from being developed at the platform level.
-->

由于许多服务机构都对提供能力工具的要求有共同的认识，因此在平台一级开发自动化可以带来好处。

<!-- English original
Google uses two layers of independent <a id="ref-aut_tolsz"></a><a id="ref-tols_szserv"></a><a id="ref-serv_autolsszserv"></a>automation tools for sizing services on its internal platform:

- At short timescales (minutes to hours), resource limits and replica counts are adjusted based on current usage (similar to horizontal and vertical Pod Autoscaling in Kubernetes).
- For longer timescales (days to months), demand forecasts are combined with expected inorganic demand from launches and matched with existing orderable supply to choose locations and propose sizing.
-->

Google 使用两层独立的<a id="ref-aut_tolsz"></a> <a id="ref-tols_szserv"></a> <a id="ref-serv_autolsszserv"></a> 自动化工具，在其内部平台上对服务进行分级：。

- 在短时间尺度（分钟至小时），资源限制和复制计数根据当前使用量进行调整（类似于水平波德自动缩放 Kubernetes）。
- 对于较长的时间尺度（日-月），需求预测与发布时的预期无机需求相结合，并与现有的有秩序供应相匹配，以选择地点和提出规模。

<!-- English original
These automation tools are developed centrally and are part of Google’s production platform. As such, service owners can get the benefits with minimal effort, and organizations can apply improvements at scale. Given these opportunities, the lifecycle boils down to:
-->

这些自动化工具是集中开发的，是 Google 生产平台的一部分。因此，服务所有人可以尽量少费力地获得好处，各组织可以大规模地加以改进。鉴于这些机会，生命周期的周期可归纳为：

<!-- English original
**1. Internal prototype**
-->

**1. 内部原型**

<!-- English original
Build on the platform. Don’t consider capacity planning; just use defaults.
-->

建于台上。勿考虑容量规划；

<!-- English original
**2. Beta**
-->

**2. 贝塔**

<!-- English original
The defaults are still good enough.
-->

默认仍能善。

<!-- English original
**3. GA**
-->

**3. GA**

<!-- English original
Inorganic growth isn’t modeled in the defaults, but once an estimate for users or requests exists, central tooling can translate it into resource amounts.
-->

无机增长并不是默认的模型，但一旦用户或请求的估计数存在，中央工具化就可以将其转化为资源量。

<!-- English original
**4. Mature**
-->

**4. 质度**

<!-- English original
Small to medium services can run on the defaults and rely on fully automated capacity planning. Large services will often tune their configuration to explicitly balance cost against latency or availability, adjust the speed of resizes, and validate changes. They will also integrate closely with long-term resource planning and<a id="ref-id2026"></a> ordering.
-->

中小型服务可以在默认情况下运行，并依靠完全自动化容量规划。大型服务往往会调整其配置，以明确兼顾成本与延迟或可用性，调整调整大小的速度，验证变化。他们还将密切结合长期资源规划和<a id="ref-id2026"></a>定购。

<!-- English original
In developing these <a id="ref-id2027"></a><a id="ref-id2028"></a><a id="ref-id2029"></a>tools, it’s critical to choose the right abstraction layer. For automation to be generally useful, it needs to be abstract enough to reduce the complexity a human sees but still allow all necessary modifications. Most users won’t need to tune the demand time-series forecast, but they might want to choose whether to plan for mean, 90%, or peak loads, depending on the service characteristics. Similarly, most users won’t care which location is selected, but they might need to configure location flexibility and colocation requirements with dependencies.
-->

在开发这些<a id="ref-id2027"></a><a id="ref-id2028"></a><a id="ref-id2029"></a>工具时，选择正确的抽象层至关重要。自动化要普遍有用，就需要足够抽象，以减少人类所看到的复杂程度，但仍允许一切必要的修改。大部分用户不需要调和需求时间序列预测，但他们可能想根据服务特性选择是计划平均 90%还是高峰负荷。大部分用户也不在乎选择哪个位置，

<!-- English original
The central automation of capacity planning ensures all of the benefits we discussed earlier:
-->

容量规划的中央自动化确保了我们之前讨论的所有好处：

<!-- English original
**Saving time during normal operations**
-->

**正常操作中节省时间**

<!-- English original
Teams responsible for small and medium-sized services don’t have to think about capacity planning. They might get notifications or requests to verify changes, but they don’t have to decide which redundancy level to use or how to correctly forecast their demand. Even for large services, most relevant features exist and the team’s focus can be on configuration rather than writing automation.
-->

负责中小型服务的团队不必考虑容量规划。也不必决定该用到哪个冗余级别，即使对于大型服务，也存在大多数相关的功能，团队的焦点可以放在配置上，而不是写作自动化。

<!-- English original
**Saving time in emergencies**
-->

**紧急情况下的节省时间**

<!-- English original
At scale, rare cases become common, so tools for emergency capacity changes are available and integrated with continuous capacity planning.
-->

规模上，罕见病例变得常见，因此应急能力变化的工具可以提供，并与连续容量规划整合。

<!-- English original
**Consistency**
-->

**一致性**

<!-- English original
Automated capacity planning does not overlook locations or misinterpret graphs. Forecasts about resource consumption rely on consistent and predictable automation. Simulations and A/B tests become reliable predictions when they are built on top of consistent platform-level automation instead of changes to manual processes.
-->

Automatic 容量规划 不忽略位置或错误的图表。对资源消耗的预测依赖于连贯和可预测的自动化。模拟和 A/B 测试在建立于一致的平台级自动化之上而不是修改手动流程时，就成为可靠的预测。

<!-- English original
**Scalability**
-->

**可扩展性**

<!-- English original
Capacity planning at the platform level makes this automation available to all services. At scale, more features are worth implementing, from supporting new resource types to modeling dependencies between <a id="ref-id2030"></a><a id="ref-id2031"></a>compute and storage or automating moves between locations.
-->

容量规划 平台层面的这一自动化向所有服务提供。在规模上，更多的特性值得执行，从支持新的资源类型到模拟<a id="ref-id2030"></a><a id="ref-id2031"></a>计算和存储以及地点之间的自动移动之间的依赖关系。

<!-- English original
<a id="sec-4"></a>
-->

<a id="sec-4"></a>

<!-- English original
### Example: Incident Management
-->

### 示例：事件管理

<!-- English original
On-callers need <a id="ref-auto_scl_incman"></a><a id="ref-scl_capincmanex"></a><a id="ref-incmanlifec"></a>to respond to incidents with a focus on managing them through all stages of the incident lifecycle ([Figure 13-2](#ref-ch13_fig02)). Following this process ensures learnings are translated into system improvements intended to materially reduce the likelihood of the same type of incident <a id="ref-id2032"></a>recurring.
-->

待命人员需要<a id="ref-auto_scl_incman"></a><a id="ref-scl_capincmanex"></a><a id="ref-incmanlifec"></a>应对事件，重点是在事件生命周期的所有阶段对其进行管理（[图 13-2](#ref-ch13_fig02) ）。遵循这个过程，确保学习转化为系统改进，旨在从实质上降低发生同类事件的可能性<a id="ref-id2032"></a>。

<!-- English original
<a id="ref-ch13_fig02"></a>
![Diagram illustrating the incident lifecycle stages: Detect, Triage, Mitigate, Resolve, Learn, and Remediate, emphasizing the feedback loop for system improvement.](assets/sre2_1302.png)
-->

<a id="ref-ch13_fig02"></a>
![图表说明事件生命周期阶段：检测，三重奏，减震，解析，学习，以及补救，强调系统改进的反馈循环。](assets/sre2_1302.png)

<!-- English original
**Figure 13-2. The incident learning feedback loop**
-->

**图 13-2. 事件学习反馈循环**

<!-- English original
Over the past decade, this experience has evolved for <a id="ref-id2033"></a><a id="ref-id2034"></a><a id="ref-id2035"></a>on-callers at Google: we’ve transitioned from using multiple focused tools to using a common Incident Response Management (IRM) platform.
-->

在过去十年中，Google 的<a id="ref-id2033"></a> <a id="ref-id2034"></a> <a id="ref-id2035"></a>待命人员的经验已经发展：我们已从使用多种重点工具过渡到使用共同的事件响应管理平台（IRM）。

<!-- English original
Our IRM platform supports the entire incident lifecycle, making it easier to automate more on-caller journeys with greater awareness of the state of incidents across the company. On-callers benefit from the platform’s guidance during stressful situations—they have to rely less on remembering training nuances, while automation helps simplify their actions. As a result, it’s easier to follow Google’s incident management processes (see [Chapter 10](10-Incident-Management-and-On-Call.md#ref-ch10)). Although effective human response remains a crucial skill, automation assists an on-caller focus by increasing repeatability, expediting processes, ensuring consistency, and improving visibility for stakeholders and customers across the organization.
-->

IRM 我们的平台支持整个事件生命周期，使得更多待命者旅行的自动化更加容易，同时对全公司事件状况有更深入的认识。待命人员在压力很大的情况下受益于平台的指导——他们不得不较少依赖记忆训练上的细微差别，而自动化则有助于简化他们的行动。因此，遵循 Google 的事件管理流程（参见[第 10 章](10-incident-management-and-on-call.md#ref-ch10)）更容易。虽然有效的人类反应仍然是一项关键技能，但自动化有助于加强重复性、加快进程、确保一致性和提高可见度，从而协助待命人员集中力量。利益相关方以及整个组织的客户。

<!-- English original
The following examples illustrate how platform support for extensibility enables automation integrated into incident management journeys:
-->

以下例子说明平台支持扩展可如何使自动化融入事件管理行程：

<!-- English original
**Automating impact analysis and contextual insights**
-->

**影响分析和背景见解自动化**

<!-- English original
Alerts are enriched with correlating signals from all observability sources to flag customer impact, highlight anomalous patterns, and correlate related incidents in system dependencies based on the production knowledge graphs (see [“Observability and Monitoring”](19-SRE-at-the-Tipping-Point.md#ref-ch19_observability_and_monitoring)). This data-driven awareness of the real-time situation, paired with relevant historical context, accelerates triage and reduces the time to effective mitigation.
-->

告警 丰富了所有可观测性来源的关联信号，以标出客户的影响，突出异常模式，以及基于生产知识图的系统依赖性相关事件（见[“可观测性和监控”](19-sre-at-the-tipping-point.md#ref-ch19_observability_and_monitoring)）。这种数据驱动的实时形势意识，结合相关历史背景，加快分解，缩短有效缓解的时间。

<!-- English original
**Facilitating action**
-->

**促进行动**

<!-- English original
To enable effective response to incidents spanning multiple systems or requiring expertise from multiple teams, automation can auto-assign incident roles to assemble the core response team. Automation can also establish dedicated coordination artifacts (shared docs) and communication channels aligned with team and organizational best practices. Additionally, based on the nature of the alert, automation can suggest and trigger appropriate *automatic mitigation* actions (e.g., roll back, shift traffic), thus minimizing time to mitigation (see [“From Investigation to Automatic Mitigation”](09-Observability-and-Monitoring.md#ref-ch09_from_investigation_to_automatic_mitigation)).
-->

为了能够有效应对跨越多个系统的事件或需要多个团队提供专门知识的事件，自动化可以自动指派事件角色来组装核心反应团队。自动化还可以建立与团队和组织最佳做法相一致的专用协调文物（共享文件）和通信渠道。此外，基于告警的性质，自动化可以建议并触发适当的*自动缓解*行动（如回滚，转动流量），从而将时间减少到缓解（见[“从调查到自动减轻”](09-observability-and-monitoring.md#ref-ch09_from_investigation_to_automatic_mitigation) ）。

<!-- English original
**Streamlining communications**
-->

**精简通信**

<!-- English original
Automation supports status updates to leadership, support teams, and other stakeholders to ensure broad, consistent, and timely awareness of the incident’s impact and progress with fewer interruptions for the response team. Customer impact assessment automation aids [emerging incident](https://oreil.ly/_Cb1y) detection to accelerate customer communications.
-->

自动化支持向领导，支援团队等提供状态更新利益相关方，以确保广泛，一致，及时地了解事件的影响和进展，减少救援团队的中断。客户影响评估自动化辅助设备[新出现的事件](https://oreil.ly/_Cb1y)检测，以加快客户通信。

<!-- English original
**Enhancing learning**
-->

**加强学习**

<!-- English original
Automation captures key events—such as impact declarations, mitigation actions, and responder notes—during incidents to autopopulate the postmortem and guide the learning process. This aids postmortem authors in quickly moving beyond documenting what happened to analyzing and understanding the broader sociotechnical system (see [“Evolving the Learning from Incident Practices”](11-Learning-from-Incidents.md#ref-ch11_evolving_the_learning_from_incident_practices)). That way, on-callers can more quickly identify contributing causes and create effective action items that convert lessons learned into concrete preventative measures and system improvements.
-->

自动化能捕捉到一些关键事件，如影响宣言、缓解行动和反应者说明，在事件期间可以自动聚集事后复盘并指导学习过程。这有助于事后复盘作者迅速超越记录发生的事情，分析和了解更广泛的社会技术系统（见[“逐步从事件做法中学习”](11-learning-from-incidents.md#ref-ch11_evolving_the_learning_from_incident_practices) ）。这样，待命人员可以更快地查明促成原因，并创建有效的行动项目，将吸取的经验教训转化为具体的预防措施和系统改进。

<!-- English original
Each of these examples of targeted automation brings direct value to on-callers within their current focus without requiring additional context switching. Requirements and applications for your team may lead to automation showing up differently for you, just as it varies across teams at Google.
-->

每一个有针对性自动化的例子都给待命人员在当前的重点范围内带来直接的价值，而不需要额外的上下文切换。团队的要求和应用程序可能导致自动化出现对你不同，就像各团队在 Google 时不同。

<!-- English original
By automating aspects of incident response, IRM fundamentally alters our work and our workflows and reduces the time spent on rote analysis, comms, and process. As a result, we’re able to focus on areas where human judgment, knowledge, and <a id="ref-id2036"></a><a id="ref-id2037"></a><a id="ref-id2038"></a>collaboration are key.
-->

通过自动化事件响应，IRM 的方面从根本上改变了我们的工作和工作流程，减少了在转子分析，通信，和过程上花费的时间。因此，我们得以专注于人类判断、知识以及<a id="ref-id2036"></a><a id="ref-id2037"></a><a id="ref-id2038"></a>合作的关键领域。

<!-- English original
<a id="ref-ch13_when_to_automate_and_when_not_to"></a>
-->

<a id="ref-ch13_when_to_automate_and_when_not_to"></a>

<!-- English original
<a id="sec-5"></a>
-->

<a id="sec-5"></a>

<!-- English original
## When to Automate and When Not To
-->

## 何时应该自动化，何时不应该

<!-- English original
The previous section<a id="ref-auto_pitf"></a> covered why you should automate. To get a complete picture, however, you must also consider the pitfalls. While the SRE instinct is to automate everything, a disciplined approach is required to select the right tasks. Unchecked, automation can introduce new risks, mask underlying problems, and ultimately create more work than it saves. This section provides a framework for making deliberate, effective automation decisions.

> <a id="ref-ch13_lessons_from_the_ironies_of_automaton_by_lisanne_bainbridge"></a>
>
> **The Ironies of Automation**
>
> Lisanne Bainbridge’s <a id="ref-id2039"></a>paper “Ironies of Automation”<sup><a id="ref-id2040-marker"></a>[1](#ref-id2040)</sup> is critical to understanding how automation impacts organizations and systems. This seminal research paper looked at the impact that automating industrial processes had on the workers who originally performed the work.
>
> Bainbridge found that automating away work creates whole new classes of work that didn’t exist before the automation—notably, monitoring it and repairing it when it breaks. This new work is often harder than the original task that was automated.
>
> Additionally, when work is automated, lack of use can cause operators’ skills to atrophy. This makes system troubleshooting and incident response even more difficult.
>
> The ironies, therefore, are that automation can create new work, cause skill decay, and require organizations to train or hire people with higher-order skills to deal with failures and anomalies. This doesn’t mean you shouldn’t automate; it’s just an additional consideration when deciding whether to automate.
-->

上一节<a id="ref-auto_pitf"></a> 涵盖了你为什么应该自动化。不过，要全面了解情况，你还必须考虑各种陷阱。虽然 SRE 本能是将一切自动化，但需要遵循纪律的方法来选择正确的任务。未经检查，自动化可以引入新的风险，掩盖深层问题，最终创造的工作比节省的工作还要多。本节为作出深思熟虑的、有效的自动化决定提供了一个框架。

> <a id="ref-ch13_lessons_from_the_ironies_of_automaton_by_lisanne_bainbridge"></a>
>
> **自动化的讽刺**
>
> Lisanne Bainbridge 的<a id="ref-id2039"></a>论文“自动化的历程”<sup><a id="ref-id2040-marker"></a>[1](#ref-id2040)</sup>对于了解自动化如何影响组织和系统至关重要。这份具有开创性的研究论文研究了工业工艺自动化对最初从事该工作的工人的影响。
>
> 班布里奇发现，自动调离工作创造了全新的工作类别，而在自动化之前并不存在，这一新的工作往往比原先自动化的任务更困难。
>
> 此外，如果工作自动化，缺乏使用能力会导致操作员的技能萎缩。这使得系统故障的排除和事件响应更加困难。
>
> 因此，讽刺的是自动化可以创造新的工作，造成技能衰败，要求组织培训或雇用有更高层次技能的人，以应对失败和异常。这并不意味着你不应该自动化；这只是决定是否自动化时的附加考虑。

<!-- English original
<a id="sec-6"></a>
-->

<a id="sec-6"></a>

<!-- English original
### The Pitfalls
-->

### 常见陷阱

<!-- English original
As mentioned previously, most operational tasks can be automated, but it’s important to be aware of the potential downsides. Before embarking on an automation project, consider these common traps:
-->

也如前所述，大部分业务任务可以自动化，但必须意识到潜在的不利因素。在启动自动化项目之前，考虑这些常见的陷阱：

<!-- English original
**Dangerous automation**
-->

**危险自动化**

<!-- English original
Automating systems that control mission-critical functions without robust safety controls is a recipe for disaster. Bugs, flawed configurations, or unexpected data can trigger catastrophic failures that a human operator might have prevented. The more powerful the automation, the more sophisticated its safety mechanisms must be. These may include rate limiting, enforceable scope limits, “do no harm” checks, and circuit breakers that halt automation and escalate to a human when predefined safety thresholds are breached. For more on holistically analyzing a system to identify dangerous automation (among other issues), see [Chapter 12](12-Safety-Engineering-for-SRE-with-STPA-and-CAST.md#ref-ch12).
-->

自动化系统在没有强有力的安全控制的情况下控制任务关键功能，是灾难的药方。虫子，缺陷的配置，或意外的数据，可能引发灾难性的故障，而人类操作者可能已经预防了这种故障。自动化越强大，其安全机制就越复杂。这可能包括限制费率、可执行的范围限制、“无害”检查、以及断路器，这些断路器在预定的安全阈值被突破时，会停止自动化并升级为人。关于全面分析一个系统以确定危险的自动化（以及其他问题）的更多信息，见[第 12 章](12-safety-engineering-for-sre-with-stpa-and-cast.md#ref-ch12)。

<!-- English original
**Deskilling operators**
-->

**清除操作员**

<!-- English original
Automation is almost never complete, and automation that is complex but incomplete creates a paradox. It may handle 99% of cases, meaning human operators rarely need to intervene. However, when that rare edge case occurs, operators may have lost the skills and situational awareness required to intervene effectively. This phenomenon, described in the sidebar [“The Ironies of Automation”](#ref-ch13_lessons_from_the_ironies_of_automaton_by_lisanne_bainbridge), is a critical human factors consideration—the less a human does, the less they may be capable of doing when needed most.
-->

自动化几乎永远没有完成，而自动化虽复杂但不完整，造成了一种悖论。它可能处理 99%的案件，这意味着人类操作人员很少需要干预。然而，当发生这种罕见的边缘情况时，操作人员可能已经丧失了有效干预所需的技能和对情况的认识。侧栏[“自动化的讽刺”](#ref-ch13_lessons_from_the_ironies_of_automaton_by_lisanne_bainbridge)中描述的这一现象是关键的人的因素——人类做的越少，在最需要的时候他们可能也就越不能做。

<!-- English original
**Automation surprise**
-->

**自动化惊喜**

<!-- English original
Automated systems do not always do what the operator expects them to do. Therefore, automation does not eliminate human work—rather, it shifts humans from an active role to a supervisory role. Without sufficient observability, automation can surprise the operator with its behavior and make resolving issues extremely difficult.
-->

自动系统并不总是按照操作员的期望来操作。因此，自动化并不能消除人类的工作，而是将人类从发挥积极作用转变为监督作用。缺乏足够的可观测性，自动化可以让操作员对其行为感到惊讶，使问题解决变得极其困难。

<!-- English original
**Automating over a broken foundation**
-->

**在一个已损坏的基础之上自动化**

<!-- English original
Using automation as a bandage for a fundamentally broken system is a common trap. It can extend the lifespan of a flawed architecture by making it *seem* sustainable. While the automation may reduce operator toil, the system’s underlying limitations will eventually block larger business objectives, and the investment in automation will be lost when the system is inevitably replaced.
-->

使用自动化作为基本破损系统的绷带是一种常见的陷阱。它可以通过使其*似乎已经*可持续，延长一个有缺陷的建筑的寿命。虽然自动化可能会减少运营商琐务，但系统的基本局限性最终会阻碍更大的业务目标，当系统不可避免地被取代时，自动化投资就会损失。

<!-- English original
**Automating a moving target**
-->

**自动移动目标**

<!-- English original
Automation delivers value over time. Automating a system with a short lifespan will likely yield a poor return on investment, as will automating a system with low process stability (i.e., one whose implementation or surrounding processes change frequently). The initial engineering cost and the ongoing maintenance required to keep the automation in sync with system changes can easily overwhelm the time saved. Furthermore, this constant change makes the automation brittle, increasing the risk that it will fail unexpectedly—often at the worst possible time.
-->

自动化随时间推移而提供价值。将寿命短的系统自动化，可能会产生低的投资回报，使一个流程稳定性低的系统自动化（即一个其实施或周围流程经常发生变化的系统）也会产生低回报。初期工程成本和保持自动化与系统变化同步所需的持续维护，可以轻易地超过节省的时间。此外，这种不断的变化使自动化变得不易，增加了它意外失败的风险——往往是在最坏的时间内。

<!-- English original
**Automating ambiguity**
-->

**自动模糊**

<!-- English original
In general, automation excels at deterministic tasks. It fails when it must interpret ambiguous signals or make decisions that require nuanced human judgment. As discussed in [Chapter 21](21-How-AI-Supports-SRE.md#ref-ch21), AI is continually pushing the boundary of how much ambiguity automation can handle, but recognizing the limits of the current state of the art is critical. Attempting to automate tasks beyond those limits will result in mistakes, with the toil required to correct them outweighing what was saved by the automation itself. This pitfall is deeply intertwined with the “ironies of automation” discussed in the earlier sidebar, as intervening in a misbehaving automated system is often more complex than performing <a id="ref-id2041"></a>the original manual task.
-->

一般而言，自动化在决定性任务方面是出色的。它在必须解释模糊的信号或作出需要细微的人类判断的决定时失败。正如[第 21 章](21-how-ai-supports-sre.md#ref-ch21)中所讨论的，AI 正在不断推开自动化能处理多少模糊性的界限，但承认目前艺术状态的局限性是关键。试图超越这些限度而使任务自动化，将会产生错误，需要琐务加以纠正，其程度超过了自动化本身所节省的。这一陷阱与前面边栏所讨论的“自动化的空间”密切相关，因为干预一个不端的自动化系统往往比执行最初的手工任务复杂<a id="ref-id2041"></a>。

<!-- English original
<a id="sec-7"></a>
-->

<a id="sec-7"></a>

<!-- English original
### A Framework for Decision-Making
-->

### 决策框架

<!-- English original
Deciding <a id="ref-autom_frmwrkdec"></a>when to automate requires a balanced approach that goes beyond simple time-saving calculations (see [Figure 13-1](#ref-ch13_fig01)). The following framework for making these decisions combines a quantitative analysis with a qualitative evaluation.
-->

决定<a id="ref-autom_frmwrkdec"></a>何时自动化需要一种超越简单节省时间的计算（见[图 13-1](#ref-ch13_fig01)）的平衡方法。以下决定的框架将定量分析与定性评价结合起来。

<!-- English original
<a id="sec-8"></a>
-->

<a id="sec-8"></a>

<!-- English original
#### Quantifiables
-->

#### 可量化因素

<!-- English original
The foundation of any automation decision is a cost-benefit analysis. While the inputs often require estimation, this formula provides a clear starting point:
-->

任何自动化决定的基础都是成本效益分析。虽然投入往往需要估算，但这一公式提供了一个明确的起点：

<!-- English original
$$
\text{Costs} = \text{cost}_{\text{initial}} + \text{cost}_{\text{ongoing}} \times \text{system lifespan}
$$
-->

$$
\text{Costs} = \text{cost}_{\text{initial}} + \text{cost}_{\text{ongoing}} \times \text{system lifespan}
$$

<!-- English original
$$
\text{Savings} = \text{time}_{\text{task}} \times \text{frequency} \times \text{system lifespan}
$$
-->

$$
\text{Savings} = \text{time}_{\text{task}} \times \text{frequency} \times \text{system lifespan}
$$

<!-- English original
While savings exceeding costs is a great initial indicator for the viability of a project, engineers tend to underestimate both initial and ongoing costs—especially the effort needed to adapt automation to evolving systems—so you must take care when performing this estimation. Furthermore, a positive return on investment is not a green light; it is simply an input into the final decision-making process. Not only must you evaluate the nonquantifiables, as described in the next section, but you also must always weigh an automation project against other potential automation projects to ensure the team is tackling the highest-impact work first.
-->

虽然节省的费用超过费用是衡量项目可行性的一个很好的初始指标，但工程师往往低估了初始和持续的费用，特别是使自动化适应不断发展的系统所需的努力，因此，在进行这种估计时，必须小心。此外，投资的正面回报不是绿灯，而仅仅是对最后决策进程的投入。不仅必须评估无法量化的，如下一节所述，而且必须始终将自动化项目与其他潜在的自动化项目权衡，以确保团队首先处理影响最大的工作。

<!-- English original
<a id="sec-9"></a>
-->

<a id="sec-9"></a>

<!-- English original
#### Nonquantifiables
-->

#### 不可量化因素

<!-- English original
A purely quantitative analysis is rarely sufficient. Sound judgment is required to weigh factors that are difficult to model financially, such as:
-->

纯粹的数量分析很少足够。需要健全的判断来权衡在财务上难以模拟的因素，例如：

<!-- English original
**Strategic value (speed and consistency)**
-->

**战略价值（速度和一致性）**

<!-- English original
Sometimes, automation that shows a net-negative return on paper is strategically essential. Consider applying security patches to a large fleet. The financial risk of a data breach from a slow or inconsistent rollout is immense, though difficult to quantify precisely. In these cases, speed and consistency are features in themselves, and automation is the only viable way to achieve them at scale.
-->

有时，表明净负值的纸张回报的自动化在战略上至关重要。考虑对大型舰队施用安全补丁。缓慢或不连贯地推出数据，可能带来巨大的财务风险，尽管难以精确量化。在这种情况下，速度和一致性本身就是特征，自动化是规模化实现这些特征的唯一可行方式。

<!-- English original
**Hidden costs (risk mitigation)**
-->

**隐藏费用（减少风险）**

<!-- English original
When considering automation, you must also price in the cost of mitigating its risks. A powerful system needs robust safety system mechanisms. The cost of designing, building, and maintaining these safeguards is a critical—and often overlooked—part of the total investment.
-->

在考虑自动化时，也必须付出降低其风险的成本。一个强大的系统需要强大的安全系统机制。设计、建造和维持这些保障措施的费用是总投资中的关键部分，而且常常被忽视。

<!-- English original
**The ambiguity factor**
-->

**模糊因素**

<!-- English original
If the automation relies on ambiguous signals, the quantitative model is likely flawed. You will overestimate the frequency with which the automation succeeds (and thus saves time) and underestimate the ongoing maintenance costs of handling its mistakes.<sup><a id="ref-id2042-marker"></a>[2](#ref-id2042)</sup>
-->

如果自动化依赖于模棱两可的信号，则定量模型很可能存在缺陷。你会高估自动化成功的次数（从而节省时间），并低估处理其错误的持续维护费用。<sup><a id="ref-id2042-marker"></a>[2](#ref-id2042)</sup>

<!-- English original
**The annoyance factor**
-->

**烦恼因素**

<!-- English original
A purely quantitative analysis might miss the human cost of certain types of toil (for more on toil, see [“Toil”](#ref-ch13_toil) and [“When to Toil and When Not To”](#ref-ch13_toil_when_to_and_when_not_to)). A task that takes only five minutes but frequently wakes an on-caller in the middle of the night or causes continual context switching during the day has a disproportionately negative impact on morale, focus, and team health. Automating such tasks can provide significant relief, even if the total time saved seems small on paper.
-->

纯粹定量分析可能错过某些类型琐务的人的代价（更多关于琐务，见[“琐务”](#ref-ch13_toil)和[“何时琐务和何时不”](#ref-ch13_toil_when_to_and_when_not_to)。一项任务只用 5 分钟，但经常半夜唤醒一名待命人员，或在白天造成连续的上下文切换，对士气、注意力和团队健康产生不成比例的负面影响。自动化这种任务可以提供重大的缓解，即使纸上节省的总时间似乎很小。

<!-- English original
For more on evaluating<a id="ref-id2043"></a> the benefits of reliability and the factors that contribute to it, see [Chapter 2](02-The-Value-of-Reliability.md#ref-ch02).
-->

更多关于评价<a id="ref-id2043"></a>可靠性的益处和促成可靠性的因素，见[第 2 章](02-the-value-of-reliability.md#ref-ch02)。

<!-- English original
<a id="sec-10"></a>
-->

<a id="sec-10"></a>

<!-- English original
### Automation Examples
-->

### 自动化示例

<!-- English original
Combining the quantifiable and nonquantifiable elements requires experience and judgment. The following examples illustrate this process in practice.
-->

将可量化和不可量化的要素结合起来需要经验和判断。以下例子说明这个过程在实践中。

<!-- English original
<a id="sec-11"></a>
-->

<a id="sec-11"></a>

<!-- English original
#### Automated hardware fault mitigation
-->

#### 自动缓解硬件故障

<!-- English original
Automating <a id="ref-id2044"></a><a id="ref-id2045"></a><a id="ref-id2046"></a>network hardware fault mitigation demonstrates a blend of quantifiable and nonquantifiable analysis. In theory, human operators could react to alerts and apply configuration changes to route traffic around faulty components on the fly. On a small network, this might be feasible.
-->

自动化 <a id="ref-id2044"></a> <a id="ref-id2045"></a> <a id="ref-id2046"></a> 网络硬件故障缓解显示一种可量化和不可量化分析的混合。在理论上，人类运营商可以对告警反应，并将配置变化应用到环绕飞行上有缺陷的组件的路线交通上。在小型网络上，这样做可能是可行的。

<!-- English original
The quantifiable savings of automation are clear (reduced operator time, avoidance of SLA credits). However, the dominant factors are nonquantifiable. First is speed. Every moment a fault goes unmitigated, customers may experience degraded performance or a complete outage, leading to lost revenue (partially quantifiable) and reputational damage (nonquantifiable). For Google’s services, the business case was overwhelmingly positive.
-->

自动化可量化的节省是明确的（减少运营商时间，避免 SLA 信用）。然而，主要因素不可计量。首先是速度。每一分钟的失误都得不到缓解，顾客可能遭遇性能退化或完整服务中断，导致收入损失（部分可量化）和名誉损害（不可量化）。对于 Google 的服务来说，商业案例绝大多数是积极的。

<!-- English original
However, automation <a id="ref-id2047"></a>introduces its own significant risk: a faulty signal (e.g., a detection bug alerting on all hardware in the fleet) could cause the automation to route traffic away from healthy infrastructure. At scale, the automation could trigger an outage far larger than the one it was designed to prevent. Consequently, in our case a core part of the project was a sophisticated safety system that stops the automation and alerts a human if its actions exceed predefined safety thresholds (e.g., “do not drain more than X% of capacity in a region”). Over time, the number of overlapping checks has grown, making it difficult to reason about what operations will be permitted, and the system often unnecessarily prevents capacity from being repaired. Maintaining and debugging the checks represents a huge, ongoing cost that likely would have been overlooked in a superficial analysis.
-->

然而，自动化<a id="ref-id2047"></a>引入了其自身的重大风险：在集群中所有硬件上出现一个错误的信号（例如检测错误告警），可能导致自动化使线路交通远离健康基础设施。规模上，自动化可以触发一个服务中断远大于它设计来防止的。因此，就我们而言，该项目的核心部分是复杂的安全系统，该系统可以阻止自动化，告警如果一个人的行动超过预先确定的安全阈值（例如“在一个区域，其能力不超过......”）。随着时间的推移，重叠检查的次数不断增加，难以解释允许何种操作，而且该系统往往不必要地阻碍能力修复。维持和调试检查是一种巨大的持续费用，在表面分析中可能忽略了这些费用。

<!-- English original
<a id="sec-12"></a>
-->

<a id="sec-12"></a>

<!-- English original
#### Automated regional rollout system
-->

#### 自动化区域发布系统

<!-- English original
<a id="ref-id2048"></a><a id="ref-id2049"></a> Over the past decade, Google has pushed to segregate systems into independently deployable regional copies to limit the blast radius of software and configuration rollouts. Initially, the available deployment automation was highly flexible but required teams to cobble together custom scripts to achieve regionalization. The significant up-front and ongoing maintenance costs meant that only teams managing the highest-risk services could justify the investment. For hundreds of other services, the cost of regionalization was simply too high.
-->

<a id="ref-id2048"></a><a id="ref-id2049"></a> 过去十年，Google 一直在推动将系统拆分为可以独立部署的区域副本，以限制软件和配置发布的影响范围。起初，可用的部署自动化工具非常灵活，但各团队需要自行拼接定制脚本才能实现区域化。由于前期投入和持续维护的成本都很高，只有负责风险最高的服务的团队才值得进行这样的投资。对于其他数百项服务来说，区域化的成本实在太高了。

<!-- English original
At the same time Google was pushing for much higher levels of reliability, a new, more opinionated framework for production deployments, which grew out of a grassroots effort, was gaining traction. This framework was <a id="ref-id2050"></a>called *Production on Demand* (Pod). The convergence of identifying the need for greater levels of automation and consistency across services and the availability of Pod led to transformational changes in how services are deployed at Google.
-->

与此同时，Google 正在推动提高可靠性，一个新的、更有意见的部署生产框架正在获得推动，该框架是在基层努力的基础上形成的。这个框架<a id="ref-id2050"></a>被称为*需求生产* （Pod）。确定各服务部门之间需要更高程度的自动化和一致性的趋同和 Pod 的可用性，导致在 Google 服务部署方式发生了转变。

<!-- English original
Standardizing deployment automation on a single platform enables that single platform to universally provide and maintain drop-in regionalization capabilities. Although this standardization push was costly for existing services, it was pursued as a strategic initiative. The goal of standardization wasn’t just to reduce toil; it was to *change the cost-benefit analysis for every service at Google*. By dramatically lowering the cost of regionalization, standardizing on Pod made it feasible for hundreds of low- and medium-risk services to adopt a more reliable posture. The aggregate reduction in reliability risk across the entire company was substantial, providing a clear strategic justification that transcended any single team’s budget.
-->

将部署在单一平台上的自动化标准化，使该单一平台能够普遍提供并保持降入区域化能力。虽然这种标准化推动对现有服务来说代价高昂，但作为一项战略举措来进行。标准化的目标不仅仅是减少琐务；而是减少*更改每个服务的成本效益分析 Google*。通过大幅度降低区域化成本，使 Pod 标准化，数百个中低风险服务部门可以采取更可靠的姿态。整个公司的可靠性风险总体减少幅度很大，提供了超越任何单一团队预算的明确战略理由。

<!-- English original
<a id="sec-13"></a>
-->

<a id="sec-13"></a>

<!-- English original
#### Automating restarts for a memory leak
-->

#### 针对内存泄漏的自动重启

<!-- English original
A common antipattern <a id="ref-id2051"></a><a id="ref-id2052"></a>involves using automation to mask underlying systemic issues rather than fixing them. Consider a service with a known memory leak. As memory usage climbs, performance degrades until the process crashes. You can implement automation that proactively restarts the service when its memory usage crosses a certain threshold as a solution.
-->

一个常见的反模式<a id="ref-id2051"></a><a id="ref-id2052"></a>涉及使用自动化来掩盖潜在的系统性问题，而不是固定它们。想想一个服务已知的记忆漏水。随着内存使用率的攀升，性能会下降，直到过程崩溃。您可以执行自动化，当存储器使用超过某个阈值时，主动重启服务，将其作为解决方案。

<!-- English original
This approach must be evaluated carefully. If the memory leak is rare and the cost to fix it is high (e.g., requiring months of engineering time), this automation might be a pragmatic, cost-effective solution. However, it becomes a dangerous antipattern when it masks frequent or escalating problems. If the leak requires restarts significantly more frequently than the normal rollout cadence—for example, if the restarts move from daily to hourly—the automation is simply creating technical debt and hiding the urgency of fixing the fundamental problem. The strategic approach is always to fix the underlying causes, but the tactical decision depends on the cost-benefit analysis.
-->

必须认真评价这一办法。如果内存漏漏少，修复成本高（例如需要几个月的工程时间），这种自动化可能是一种实用，成本低效益高的解决方案。然而，当它掩盖经常出现或不断升级的问题时，它就成为一种危险的反模式。如果泄漏需要比正常的推出节奏频繁得多地重启，例如，如果重启从每天的周期转到小时的周期，自动化只是创造技术债务，并掩盖了解决根本问题的紧迫性。战略方法总是要解决根本原因，但战术决定取决于成本效益分析。

<!-- English original
<a id="ref-ch13_incremental_automation"></a>
-->

<a id="ref-ch13_incremental_automation"></a>

<!-- English original
<a id="sec-14"></a>
-->

<a id="sec-14"></a>

<!-- English original
## Incremental Automation
-->

## 渐进式自动化

<!-- English original
Automation is sometimes <a id="ref-aut_incimp_bene"></a>seen as the ultimate solution for improving efficiency and reducing toil. However, we caution against attempting to automate everything all at once. A more effective strategy involves a phased, incremental approach that not only streamlines processes but also builds trust, improves design, and fosters a culture of continuous improvement. This approach can be summarized by the philosophy of “see one, do one, automate one,” where a manual process is observed, executed, and then gradually transformed into a fully automated solution.
-->

自动化有时<a id="ref-aut_incimp_bene"></a>被视为提高效率和减少琐务的最终解决方案。然而，我们告诫不要试图同时实现所有事项的自动化。更有效的战略包括分阶段、渐进的办法，不仅精简程序，而且建立信任，改进设计，培养不断改进的文化。这种方法可以归纳为“见一，做一，自动进行一”的理念，即：观察到并进行人工操作，然后逐渐转变为完全自动化的解决方案。

<!-- English original
<a id="sec-15"></a>
-->

<a id="sec-15"></a>

<!-- English original
### From Toil to Automation: A Practical Framework
-->

### 从琐务到自动化：实用框架

<!-- English original
A foundational step in this journey is the establishment of a structured review process. A regular production meeting (see the sidebar [“Production Meetings”](06-Organizational-Structures-for-SRE.md#ref-ch06_production_meetings)), where teams analyze recurring issues like bugs, pages, and other forms of toil, can provide a crucial feedback loop. By reviewing the pages and interrupts from the previous period (e.g., week, month, or quarter), teams can systematically identify the manual, repetitive tasks and pinpoint prime candidates for automation. This practice ensures that automation efforts are focused on the most significant pain points, rather than on trivial tasks. It’s also an opportunity to do some data collection that ensures you are accurately identifying the most impactful opportunities for improvement from among those tasks. Engineering availability is limited, so careful prioritization (as described in the next section) is vital.
-->

这一进程中的一个基本步骤是建立一个结构化的审查进程。定期的制作会议（参见侧边栏[“会议”](06-organizational-structures-for-sre.md#ref-ch06_production_meetings)），团队分析反复出现的问题如 bug，page，以及其他形式的琐务，可以提供关键的反馈循环。通过审查网页和中断前一时期（例如周、月或季度），各团队可以系统地确定手册、重复的任务和确定自动化的主要候选人。这种做法确保自动化工作侧重于最重要的痛点，而不是微不足道的任务。这也是一次收集数据的机会，以确保您能准确识别这些任务中最有影响的机会。工程可用性是有限的，因此谨慎的排列顺序（如下一节所述）至关重要。

<!-- English original
Once a candidate task is prioritized for improvement, the automation process begins. The first step is to perform the task manually. This initial phase can be an important learning experience, helping engineers gain a deep understanding of its nuances, edge cases, and failure modes. This “see one, do one” stage lays the groundwork for a robust solution. Hands-on knowledge then translates into scripting, where the manual steps are codified into a series of commands. Initially, these scripts might be rough and require manual review or a person to trigger the final action. Over time, they evolve into more sophisticated, integrated solutions, culminating in a fully automated process.
-->

一旦一项候选任务得到优先改进，自动化进程便开始。第一步是人工完成任务。这个初始阶段可以是一种重要的学习经验，帮助工程师深入了解它的细微差别，边缘案例，以及失败模式。这一“见一，做一”阶段为有力的解决办法奠定了基础。手动知识随后翻译为脚本，其中手动步骤被编译为一系列命令。起初，这些脚本可能粗糙，需要人工审查或一个人触发最终行动。随着时间的推移，它们逐渐演变为更精密，综合的解决方案，最终形成一个完全自动化的过程。

<!-- English original
There can be some resistance to testing some of these scenarios. For instance, if the goal is to drain a region in the event of a certain failure, people may not want to actually drain the region as a test of the automation—they rightfully worry about creating an outage as they work to address the automated mitigation for an outage. Another version of this apprehension shows up during DiRT testing (discussed in more depth in [Chapter 33 of the SRE Book](https://sre.google/sre-book/lessons-learned)) when people choose modest, safe targets for their disaster testing because they don’t want to create an actual disaster. This route exchanges a short-term maybe-win for a long-term loss. The automation, and the people involved, need to be able to handle the mitigation (say, draining a region) confidently and consistently, and it’s important to gain this experience outside of a crisis. Do the necessary work to ensure that the test is as safe as possible, but don’t avoid running it because you’re worried about the outcome.
-->

试验其中一些情景可能会有一些阻力。例如，如果目标是在出现某种故障时使一个区域耗尽，人们可能不想将该地区耗尽作为自动化的检验标准——他们理所当然地担心要建立一个服务中断，因为他们正在努力解决服务中断的自动化缓解问题。DIRT 测试期间，出现了另一个版本的担忧（在以下语境中进行了更深入的讨论）[SRE 书第 33 章](https://sre.google/sre-book/lessons-learned)民众选择适度安全的目标进行灾难测试，这条路线交换了短期的也许赢，以换取长期的损失。自动化和有关人员需要能够自信和一致地处理缓解（比如，耗尽一个地区）问题，重要的是在危机之外获得这种经验。做必要的工作以确保测试尽可能安全，

<!-- English original
<a id="sec-16"></a>
-->

<a id="sec-16"></a>

<!-- English original
### Prioritization: The Automation Snowball
-->

### 确定优先级：自动化的滚雪球效应

<!-- English original
When it comes to prioritizing a set of automation projects, a common approach is to look for the highest ROI, or the biggest bottleneck. While logical, this prioritization often leads to tackling the largest, most complex projects first. If a team is already constrained by operational load, it may struggle to find the time to complete a large project, delaying any savings.
-->

在排列一组自动化项目的优先次序时，一个共同的方法就是寻找最高 ROI，或者最大的瓶颈。虽然这种优先安排是合乎逻辑的，但往往导致首先处理最大、最复杂的项目。如果一个团队已经受到操作负荷的限制，它可能难以找到完成一个大型项目的时间，从而拖延任何节省。

<!-- English original
An alternative strategy, often more effective at getting buy-in for automation work, is to gain traction by instead taking a fastest-first approach. Start by tackling quick wins to demonstrate value. Prioritize the automation projects that can be completed the fastest, even if their individual ROI is smaller. This approach delivers immediate value and, more importantly, buys back engineering time. This recovered time can be reinvested into the next automation project, creating an “automation snowball”—a positive feedback loop where capacity gains accelerate over time.
-->

另一种战略往往是通过采取最快的第一办法来获得对自动化工作的接受，这种战略往往更为有效。开始处理速赢来展示价值优先安排可以最快完成的自动化项目，即使其个人 ROI 较小。这种方法可立即产生价值，更重要的是，可以回购工程时间。可将这一恢复的时间重新投入下一个自动化项目，从而形成 " 自动雪球 " ——一个积极的反馈循环，即能力随时间推移而加快。

<!-- English original
<a id="sec-17"></a>
-->

<a id="sec-17"></a>

<!-- English original
### The Benefits of an Incremental Approach
-->

### 渐进式方法的好处

<!-- English original
An incremental approach to automation offers numerous benefits. It delivers value sooner by tackling smaller, manageable pieces of the problem first. This reduces the risk of a large-scale project failing to meet its goals, as each small success builds momentum. It also reduces the risk of skew, ensuring that the final automated solution remains closely aligned with the actual problem. The iterative cycle of manual action, scripting, and refinement allows the team to test assumptions at each stage and adjust as needed, leading to a better design that accounts for real-world complexities.
-->

自动化的渐进方法带来许多好处。它通过首先处理小的、可管理的问题，更快地产生价值。这减少了大规模项目不能实现其目标的风险，因为每项小的成功都创造了势头。它还降低了 skew 的风险，确保最终自动解决方案与实际问题保持紧密一致。人工动作，脚本的迭代周期和精细化使得团队可以在每个阶段测试假设，并根据需要进行调整，从而导致更好的设计，考虑到现实世界的复杂性。

<!-- English original
Perhaps most importantly, gradually introducing automation builds trust and adoption. People are naturally wary of new systems, especially those that take over critical tasks. By gradually introducing automation and proving its reliability at every step, teams can win over skeptics and build confidence. The ultimate goal is to have the automation be so reliable that it becomes the default, trusted method for the task.
-->

也许最重要的是，逐步采用自动化可建立信任和采用。人们自然对新系统，特别是那些接管关键任务的系统，感到警惕。通过逐步引入自动化，并在每一步中证明自动化的可靠性，队伍可以战胜怀疑，建立信任。最终目标是让自动化变得如此可靠，成为任务中默认，可信赖的方法。

<!-- English original
At Google, the benefit of an incremental approach was seen during a significant process migration from a version of software running on every switch in every datacenter to a new control system. The migration was slightly different from one region to the next and involved numerous steps, many of which were both repetitive and finicky—a good opportunity for automation because software would be more accurate than a human. During the early stages of the rollout, the automation would at times open a ticket for the on-caller with instructions on what to check and an action to complete. Marking that task as done restarted the automation. We iteratively added automation to cover many of these manual tasks, and by the time we entered the high-volume phase of the migration, very little manual work remained.
-->

在 Google，在从每个数据中心每个开关运行的软件版本向一个新的控制系统转换的重大过程中，可以看到渐进方法的好处。各地区之间的迁移略有不同，涉及许多步骤，其中许多是重复的和微妙的——这是自动化的好机会，因为软件比人更准确。在推出初期，自动化有时会为待命人员开一张票，上面有检查指示和完成行动。将这项工作标记为已完成的工作，重启了自动化。我们反复增加了自动化，以完成许多人工任务，而当我们进入大量迁移阶段时，手动工作还很少。

<!-- English original
In addition to having many opportunities to observe the benefits of incremental automation, we’ve also had several opportunities to see the risks introduced by automation that impacted many systems in many places at the same time, resulting in serious outages. A number of contributing factors made these outages possible, but one lesson stands out: make sure your defaults do not act on everything.
-->

除了有许多机会观察渐进自动化的好处之外，我们还有一些机会看到自动化带来的风险，这些风险同时影响到许多地方的很多系统，导致严重的服务中断。有一些促成因素使得这些服务中断成为可能，但有一个教训突出：确保你的默认不为一切做事。

<!-- English original
We’ve encountered situations where a system was expecting several variables but received only a subset, or none at all. You might assume that your system will return an error, fail safely, or perhaps retry after determining that it hasn’t received all the expected inputs. Instead, in these outages, the system acted on the variables it had, ignoring the missing ones and producing a surprising result. Rather than taking no action, the default behavior was to act on everything, everywhere. So, as you build automation, or possibly direct your favorite AI agent to build it, ensure that the default behavior is a safe and appropriate failure mode. In particular, verify how the system behaves when an important variable, such as the<a id="ref-id2053"></a> region, is left out.
-->

系统只收到一个子集，您可能认为您的系统会返回错误、安全失败，或者在确定它没有收到所有预期输入后重新尝试。反而在这些服务中断中，系统就它所拥有的变量采取行动，忽略了缺失的变量，并产生了令人惊讶的结果。而不是不采取行动，默认的行为是采取行动的一切，任何地方。因此，随着你构建自动化，或者可能引导你最喜欢的 AI 智能体来构建，确保默认行为是一种安全而适当的失败模式。特别是，当一个重要变量如<a id="ref-id2053"></a>区域被忽略时，验证系统的表现方式。

<!-- English original
<a id="sec-18"></a>
-->

<a id="sec-18"></a>

<!-- English original
### Important Early Considerations
-->

### 初期的重要考虑

<!-- English original
The earliest versions <a id="ref-id2054"></a>of your new automation will require additional safety mechanisms, monitoring, and supervision for best results. For instance, suppose you have a service that reacts to an alert and takes a certain action. A safe first step can consist of correctly and consistently identifying the scenario that you want to automate. Each time a situation arises where the automation would take action, it sends an alert to the engineering team members, who review it and check for false positives or false negatives. An incremental next step is to correctly identify the problem you want the automation to respond to and then suggest (but not do) the action, again notifying the engineering team, who can see if the problem was accurately discovered and if the suggested action was correct. Next, the automation can identify the problem, take the action it determines to be appropriate, and notify the engineering team so they can review the result. Operating in this manner has an additional benefit: even if only one or two engineers are building the new feature, everyone on the team will see these alerts and be able to follow along with the work in progress.
-->

最早的版本<a id="ref-id2054"></a>您新自动化需要额外的安全机制，监控，监督，以取得最佳效果。例如，假设您有对一个告警反应的服务，并采取一定的行动。安全的第一步可以包括正确和一致地识别你想实现自动化的情景。每次出现自动化会采取行动的情况，都会向工程组成员发送告警，由他们审查，并检查假阳性或假阴性。下一步是正确识别您想要自动化响应的问题，然后建议（但不建议）动作，再次通知工程组，谁可以看问题是否被准确发现，以及建议的行动是否正确。接下来，自动化可以识别问题，采取它认定适当的行动，并通知工程组，以便他们审查结果。以这种方式运作还带来额外好处：即使只有一两位工程师在打造新功能，团队中的每个人都会看到这些告警，并且能够跟随进行中的工作。

<!-- English original
<a id="sec-19"></a>
-->

<a id="sec-19"></a>

<!-- English original
### The Final Stretch and Fostering Collaboration
-->

### 收尾工作与促进协作

<!-- English original
A common<a id="ref-id2055"></a> pitfall is the tendency to stop when a task is 90% automated. While it may seem like a great achievement, a partially automated process can be more problematic than a fully manual one. It creates a state of confusion, where team members are unsure whether to trust the automation or revert to the old, manual way. The last 10% of an automation project is often the most challenging, because it’s usually the gnarly bit no one wanted to deal with, or the corner case that’s not well understood—but it’s also often where the most value is unlocked, transforming a good solution into a great one that truly saves time and reduces errors.
-->

常见的<a id="ref-id2055"></a>陷阱是当任务自动化 90%时会停止的倾向。虽然这似乎是一项重大成就，但部分自动化进程比完全手工进程更成问题。造成混乱状态，团队成员不确定是相信自动化还是恢复到老式的手工方式。自动化工程的最后 10%往往最具有挑战性，因为通常没有人想处理的只是粗略的一角，或者说角箱，对此人们并不十分了解，但往往也常常是解锁了最有价值的一个地方，将一个好的解决方案转化为真正节省时间和减少错误的伟大解决方案。

<!-- English original
Furthermore, partially automated systems can increase cognitive load. Operators must understand not only the underlying system but also the automation’s behavior, its limitations, and when it requires intervention. This situation can lead to the scenario discussed in the sidebar [“The Ironies of Automation”](#ref-ch13_lessons_from_the_ironies_of_automaton_by_lisanne_bainbridge), where the automation is complex enough to cause operator deskilling but not reliable enough to be trusted. You can mitigate the effect of this extra cognitive load by creating readable logs and visible dashboards with status pages. For instance, if your automation has successfully identified hardware that was blackholing traffic, and that part of the fabric has been drained, ensure that dashboards showing traffic for that fabric show the new status, ideally with a linkable event where the engineer can learn more.
-->

此外，部分自动化系统可以增加认知负荷。操作员不仅必须了解基本系统，还必须了解自动化的行为、局限性以及何时需要干预。这种情况可能导致侧边栏[“自动化的讽刺”](#ref-ch13_lessons_from_the_ironies_of_automaton_by_lisanne_bainbridge)中讨论的情景，即自动化的复杂程度足以导致操作员脱钩，但可靠性不足以被信任。通过创建可读日志和带有状态页的可见仪表板，可以减轻这种额外的认知负载的影响。例如，如果你的自动化成功识别出黑盖交通的硬件，而部分织物被排尽，确保显示该织物交通流量的仪表板显示新的状态，理想的是，与一个可以连接的事件，工程师可以学习更多的东西。

<!-- English original
Finally, effective automation isn’t just a technical challenge; it can be a social one. If you are going to need contributions from neighboring teams, try to involve them in the goals of the project. They may not have cycles to contribute, but they can provide recommendations based on their own areas of expertise.
-->

有效的自动化不仅仅是技术挑战，如果要需要邻里团队的捐助，请尽量让他们参与项目的目标。它们可能没有周期性的贡献，但可以根据自己的专长领域提出建议。

<!-- English original
It’s been our experience that great automation finds users and contributors. At Google, for example, many services had a requirement for automated testing of their database backup, and a variety of solutions were implemented, with different degrees of usefulness. Through a cross-team effort, from this mix of solutions, an efficient service for testing that backups were valid and mountable was written. As people discovered this service, they adopted it because it did a great job and reduced toil for their teams. There’s never been a mandate to adopt it; it just gets used because it works well.
-->

使用电脑的用户和贡献者，例如，在 Google，许多服务都要求自动测试其数据库备份，并且实施了各种解决方案，其有用程度不同。通过跨团队的努力，从这种混合的解决方案中，写出了一种测试备份是否有效且可挂载的有效服务。随着人们发现这种服务，他们采纳了这种服务，因为这种服务表现的很好，并且为他们团队减少了琐务。从未授权采用，

<!-- English original
<a id="sec-20"></a>
-->

<a id="sec-20"></a>

<!-- English original
## Coevolution of Distributed Systems and Automation at Scale
-->

## 大规模分布式系统与自动化的协同演进

<!-- English original
Traffic Director<a id="ref-trficdir_auto"></a><a id="ref-autom_trfcdir"></a> is a relatively modern<sup><a id="ref-id2056-marker"></a>[3](#ref-id2056)</sup> network infrastructure service that provides a fully managed and highly available control plane for Google Cloud’s load balancing products. The story of its operational evolution is a lesson in how architectural choices can result in surprising interactions with underlying automation platforms that are supposed to just work.
-->

交通总监<a id="ref-trficdir_auto"></a> <a id="ref-autom_trfcdir"></a>是一个相对现代的<sup><a id="ref-id2056-marker"></a>[3](#ref-id2056)</sup>网络基础设施服务，为 Google Cloud 负载均衡产品提供全管理且可大量使用的控制平面。其操作演化的故事是一个教训，说明建筑选择如何能与本应该只是起作用的潜在的自动化平台产生令人惊讶的互动。

<!-- English original
Like many software projects, Traffic Director started life as a monolithic binary. The Traffic Director SRE team ran two separate instances of it, each to support a different tenant, which immediately required them to run separate copies of the rollout system, monitoring stacks, and probing. And like many software projects, the team had to scale it quickly, so they split its functionality into three separate binaries.
-->

与许多软件项目一样，交通总监以单体二进制开始生命。交通总监 SRE 团队单独运行了其中的两个实例，每个实例支持不同的租户，这立即要求他们运行单独的推出系统拷贝，监控堆栈，以及探测。和许多软件项目一样，团队不得不快速地将其规模化，因此将其功能分成三个独立的二进制。

<!-- English original
Over time, other product teams at Google grew interested in adopting Traffic Director, and the Traffic Director SRE team was faced with the problem of replicating everything by an order of magnitude. The Traffic Director product development and SRE teams debated about how to balance the product demands against the operational complexity, with the heart of the argument revolving around whether they should adopt a multitenant architecture or a multi-single-tenant architecture.<sup><a id="ref-id2057-marker"></a>[4](#ref-id2057)</sup>
-->

随着时间的推移，其他 Google 的产品团队逐渐对采用交通总监感兴趣，交通总监 SRE 团队面临以数量级的顺序复制一切的问题。交通总监产品开发与 SRE 团队就如何平衡产品需求与操作复杂度展开辩论，争论的核心围绕是采用多租借建筑还是多租借建筑。 <sup><a id="ref-id2057-marker"></a>[4](#ref-id2057)</sup>

<!-- English original
For a young service like Traffic Director, supporting multitenancy for tenants with different scaling and reliability requirements would have required the team to spend significant effort focusing on resilience and least-common-denominator features rather than maximizing product velocity—a critical consideration when building for Cloud customers. Multi-single-tenant seemed like a better fit for the business requirements but was anticipated to be operationally daunting.
-->

对于交通局长这样的年轻服务，支持对不同规模和可靠性要求的租户实行多租制，需要团队花费大量精力，侧重于韧性和最不常见的分解器特征，而不是最大限度地提高产品速度——这是为云客户建造大楼时的重要考虑。多单一租户似乎更适合业务需求，但预期业务上会很艰巨。

<!-- English original
Enter Pod. Pod, or <a id="ref-pod_trafdir"></a>Production on Demand, is Google’s internal production platform, which promises to deliver seamless integration with the internal Google ecosystem and provide improved automation, reliability, and operational efficiency through standard APIs and developer experience.<sup><a id="ref-id2058-marker"></a>[5](#ref-id2058)</sup> An engineer familiar with running one service on Pod should be able to easily run another service on Pod.
-->

输入波德。Pod，或 <a id="ref-pod_trafdir"></a> Production on Demand，是 Google 的内部生产平台，它保证能与内部 Google 生态系统实现无缝整合，并通过标准 API 和开发者经验提供更好的自动化，可靠性和操作效率。 <sup><a id="ref-id2058-marker"></a>[5](#ref-id2058)</sup> 熟悉在 Pod 上运行一个服务的工程师应该能够轻松运行另一个在 Pod 上运行的服务。

<!-- English original
Pod offered a potential solution for Traffic Director: a single source of truth for configuration that could spawn all of its multi-single-tenant binary deployments. This solution is the SRE holy grail: sublinear complexity for superlinear growth.
-->

Pod 为交通总监提供了潜在的解决方案：一个单一的配置真言源，可以产出其所有多单倍数二进制部署。这个解决方案是 SRE 圣格莱尔：超线性生长的亚线性复杂性。

<!-- English original
And it worked! The Traffic Director SRE team consolidated *N* rollout systems, monitoring configs, and capacity configs down to one. Life was good for a few years. Until it wasn’t.
-->

成功了终于成功了交通总监 SRE 团队整合*N*推出系统，监控配置，容量配置降为 1。生活好几年了，我一直觉得..。直至没有。

<!-- English original
Traffic Director continued to scale across multiple dimensions, including number of tenants supported, global and regional variants, and simply running in every new datacenter that Google built. All of these dimensions (and more) produced a massive cross-product in our single configuration, which made it the single largest configuration at Google.<sup><a id="ref-id2059-marker"></a>[6](#ref-id2059)</sup>
-->

交通总监继续跨越多个层面，包括受支持的租户数量，全球和区域变体，并且只是运行在每座新建的数据中心 Google。所有这些维度（以及更多）在我们单一的配置中产生了巨大的交叉产品，这使它成为了 Google. <sup><a id="ref-id2059-marker"></a>[6](#ref-id2059)</sup> 的单一最大配置。

<!-- English original
Simultaneously, the configuration itself was becoming unmanageable. Tenant-specific flags, all living in the same config and generated with snippets of code, immediately diverged. Sharding might have been enabled for one tenant, while caching was enabled for another. The inconsistency wasn’t just a matter of untidiness; it became a primary source of reliability risk, creating a combinatorial explosion of behaviors that was impossible to reason about.
-->

与此同时，配置本身也变得无法管理。租户特有的旗帜，都生活在同一个配置中，用代码片段生成，立即出现分歧。本来可以让一个租户变硬，而让另一个租户变硬。不一致不仅仅是一个不拘一格的问题；它成为了可靠性风险的一个主要来源，造成了无法解释的行为组合爆炸。

<!-- English original
This debt came due in the form of cascading platform failures. Core automation, the very promise of Pod, began to break because it couldn’t handle our scale. The rollouts got so supremely wedged that we ran a two-month-old binary in production. The resulting postmortem had a section grimly titled “Blood and Toil” that described how engineers had to perform hundreds of manual operations to roll out a single weekly release.
-->

这种债务的产生形式为连锁平台故障。核心自动化，也就是波德的希望，开始崩溃，因为无法应付我们的规模。推出的婚礼非常精彩，以至于我们运行了一个两个月的二进制。由此产生的事后复盘有一个严酷的题为“血与琐务”的章节，描述了工程师如何必须进行数百次人工操作，才能推出每周一次的单元。

<!-- English original
Eventually, the Pod team intervened with a “white glove” program, and the Traffic Director SRE team partnered with them for over 18 months in an expensive, resource-intensive effort to stabilize the service. The Pod team fixed scaling issues in multiple places throughout the platform.<sup><a id="ref-id2060-marker"></a>[7](#ref-id2060)</sup> The Traffic Director SRE team adopted advanced features of Pod, including breaking up the large rollouts into smaller ones, trading complexity for reliability, implementing special settings to reduce the size of the configuration cross-product, and in some cases turning off parts of the automation altogether.<sup><a id="ref-id2061-marker"></a>[8](#ref-id2061)</sup>
-->

最终，波德团队以"白手套"方案介入，交通总监 SRE 团队与他们合作了 18 个多月，付出了昂贵的资源密集型努力来稳定服务。波德团队在整个平台的多个地方固定了缩放问题。 <sup><a id="ref-id2060-marker"></a>[7](#ref-id2060)</sup> 交通总监 SRE 团队采用了波德的先进特征。，包括把大型推广活动分成小型推广活动，可靠性交易的复杂性，执行特殊设置以减少配置跨产品大小，在某些情况下，完全关闭自动化部件。<sup><a id="ref-id2061-marker"></a>[8](#ref-id2061)</sup>

<!-- English original
While these changes improved Traffic Director and Pod stability, they were bandages over underlying issues. The Traffic Director SRE team eventually concluded that Traffic Director needed to evolve to a multitenant architecture, given the scale and scope it now had and the improvements in operational sustainability this would bring. The team also recognized that it needed to continue evolving the automation platform itself, as its systems represent a set of ever-changing requirements.
-->

虽然这些变化改善了交通局长和 Pod 的稳定性，但它们是针对根本问题的绷带。交通总监 SRE 团队最终得出结论，交通总监需要逐步发展到多租房建筑，因为其目前的规模和范围以及业务可持续性的改善将带来这样的改善。团队还认识到，它需要继续发展自动化平台本身，因为其系统代表着一套不断变化的要求。

<!-- English original
So what is the lesson here? Adopting a multi-single-tenant architecture was the correct choice at the time. It allowed the Traffic Director SRE team to maximize product velocity by decoupling tenant-specific features and improve reliability by isolating tenant blast radius. That architecture sufficed for over five years, which is several lifetimes in Cloud! But when the effort of maintaining the old architecture continued to increase, the team was able to realize it was time for a new design. It’s easy to think of revisiting architectural choices as negative, but as this example shows, framing these decisions around SRE principles of automation and toil is a powerful technique that enables you to pursue the right architecture at the right time and identify when it’s time for a change, ensuring efficiency and scalability throughout<a id="ref-id2062"></a><a id="ref-id2063"></a><a id="ref-id2064"></a> the lifetime of a product.
-->

这儿有什么教训？采用多单一租户结构是当时正确的选择。它让交通总监 SRE 团队通过拆解租户特有的特征，通过隔离租户影响范围，提高可靠性，从而最大限度地提高产品速度。五年多来，这建筑就足够了，云里有几条命！但当维持旧建筑的努力继续增加时，团队才意识到现在该是进行新设计的时机。很容易认为重新审视建筑选择是负面的，但正如这个例子所显示的，将这些决定围绕 SRE 自动化原理和琐务来设定，是一种强大的技术，它使您能够在正确的时间追求正确的建筑，并识别何时该进行变革，确保产品寿命期间<a id="ref-id2062"></a><a id="ref-id2063"></a><a id="ref-id2064"></a>的效率和可扩展性。

<!-- English original
<a id="ref-ch13_toil"></a>
-->

<a id="ref-ch13_toil"></a>

<!-- English original
<a id="sec-21"></a>
-->

<a id="sec-21"></a>

<!-- English original
## Toil
-->

## 琐务

<!-- English original
Addressing toil is vital <a id="ref-toiltwo"></a>to sustaining a productive and happy team. Understanding what you are dealing with, and addressing it proactively, will prevent outages, accelerate development time, and ensure engineers’ workloads are more sustainable, even in complex or high-pressure environments. Failing to address toil creates a rapidly accelerating spiral of depreciating return that can quickly lead to poor velocity, increasing strain on the team and, in the worst-case scenario, causing it to implode.
-->

演说琐务对于维持一支富有生产力和幸福的团队至关重要<a id="ref-toiltwo"></a>。了解你正在处理的是什么，并主动地处理，将防止服务中断，加快开发时间，并确保工程师的工作量更可持续，即使在复杂或高压环境中也是如此。未能解决琐务，造成迅速加速的贬值回报螺旋，这会导致速度不快，对团队的压力越来越大，并在最坏的情况下导致团队内爆。

<!-- English original
So what is toil? Toil is manual, repetitive work that scales linearly with your service’s growth and provides limited return on investment. Engineers think of it as work that isn’t an important part of their goals for the quarter and that has no enduring value for the team or product. Common examples of toil include repeatedly rerunning a CI/CD pipeline because of a known flaky test, having to manually verify and restart a process that frequently crashes, or manually testing and validating a database backup process. A common entry point for toil is that it initially seems like a one-off: you have a new service, and to service the service from a new region you log in, allocate some memory or other resource, update, and log out. The entire process took just a few minutes and doesn’t need to happen again until you perform setup in another new region. But the number of regions grows, the service grows, the requirements of the service expand, and it becomes a source of toil that is not providing value to the team or the service itself.
-->

何谓琐务？琐务 是手工的，重复的工作，以线性的方式与您服务的增长相适应，并提供有限的投资回报。工程师们认为这并非他们季度目标的重要组成部分，琐务 常见的例子包括由于已知的片面测试而多次重运行一个 CI/CD 管道，需要手动验证并重启一个经常崩溃的过程，或者手动测试并验证一个数据库备份过程。琐务 一个常见的切入点是，它最初看起来是一次性的：您有新的服务，并且从您登录的新区域为服务，分配一些内存或其他资源，更新，以及登录退出。整个过程仅用了几分钟，但地区数量增长，服务增长，服务需求扩大，成为了琐务不为团队或服务本身提供价值的来源。

<!-- English original
It’s also important to talk about what toil is not: it is not a catch-all term for work a person doesn’t like doing. Having to set up a new company-sanctioned security policy with reduced permissions may be finicky and tricky—but it’s important for security, will show up on goals for the service, and has long-term value. Proposing and developing a bug fix for a recent outage may be challenging, but that doesn’t make it toil. Adding integrated tests after an outage to prevent a problem from happening again may be difficult, but it isn’t toil. This is engineering work—it requires human judgment, provides enduring value, and is an investment in the <a id="ref-id2065"></a>future reliability of the service.
-->

讨论何为琐务也很重要：这不是个人不喜欢的工作的包罗万象的术语。需要制定公司批准的新安全政策，但许可减少，可能既细又棘手，但对于安全很重要，这将会显示服务目标，并具有长期价值。提出并开发最近服务中断的 bug 修复方案可能具有挑战性，但这并不因此琐务。加上服务中断之后的综合测试以防止问题再次发生可能很困难，但并非琐务。这是工程工作——它需要人的判断，提供持久价值，是服务未来可靠性的投资<a id="ref-id2065"></a>。

<!-- English original
<a id="sec-22"></a>
-->

<a id="sec-22"></a>

<!-- English original
### Why Toil Is a Problem
-->

### 为什么琐务是个问题

<!-- English original
Toil wastes your time. You can <a id="ref-id2066"></a>lose an entire day fixing an uncooperative release, getting flaky tests to pass, or ensuring that new features are deployed safely. Toil consumes valuable engineering hours that could be spent on strategic, innovative work. Worse, engineers stuck fixing trivial problems may lose enthusiasm for work generally, or stop looking beyond the daily weeds to see the bigger-picture solutions they should be driving toward. This scenario leads directly to burnout and attrition, which further affects the team’s capacity, creating a vicious cycle. Toil hinders the growth of the service and the company—a team bogged down by toil can’t evolve its services or build new features.
-->

琐务浪费你的时间。<a id="ref-id2066"></a> 可以损失一整天时间来修复不合作的释放，让片状测试通过，或者确保安全部署新的特性。琐务消耗了宝贵的工程时数，这些时数可以用于战略性，创新性的工作。更糟的是，工程师们坚持解决一些小问题，可能会失去对工作的普遍热情，或者不再在日常杂草之外寻找他们应该追求的更大的图片解决方案。这种情形直接导致消耗和减员，进一步影响团队的能力，造成恶性循环。琐务 阻碍服务的增长，公司-一个被琐务困住的团队无法发展其服务或建立新的特征。

<!-- English original
<a id="sec-23"></a>
-->

<a id="sec-23"></a>

<!-- English original
### Measuring Toil and Defining Success
-->

### 衡量琐务并定义成功标准

<!-- English original
To effectively address<a id="ref-id2067"></a> toil,<sup><a id="ref-id2068-marker"></a>[9](#ref-id2068)</sup> you need to quantify it, which unfortunately takes time. Ensuring that time gets allocated for gathering relevant metrics is vital, as the results will help you get to the contributing factors of your toil problems. You have to quantify the problem to know if your tactics are working, and in some cases to decide whether it’s worth addressing at all. Numbers help you determine if you need to rewrite a tool or migrate to a new platform, or if the problem is not worth your attention.
-->

有效解决<a id="ref-id2067"></a> 琐务，<sup><a id="ref-id2068-marker"></a>[9](#ref-id2068)</sup>，你需要量化，这不幸需要时间。确保分配时间收集相关指标至关重要，因为其结果将有助于你解决你琐务问题的各种促成因素。需要量化问题才能知道策略是否有效，数字帮助您确定是否需要重写工具或迁移到新平台，或者问题是否值得您注意。

<!-- English original
<a id="sec-24"></a>
-->

<a id="sec-24"></a>

<!-- English original
### Measuring Operational Workload
-->

### 衡量运维工作量

<!-- English original
Start by measuring <a id="ref-id2069"></a>how much time your team spends on toil—track the time spent on specific tasks or survey the team. This baseline measurement is crucial because it lets you chart improvements over time and prove that your efforts are paying off. However you plan, account for the time when the SRE team is working on toil as well as new features, and track that number over time.
-->

首先衡量<a id="ref-id2069"></a>，你的团队花费多少时间琐务——跟踪用于具体任务的时间或调查团队的时间。这种基线测量至关重要，因为它可以让你规划一段时间的改进，并证明你的努力正在得到回报。然而，你计划，记下 SRE 团队在琐务工作的时间以及新的功能，并跟踪该数字随时间推移。

<!-- English original
Measure unactionable alerts. If <a id="ref-id2070"></a><a id="ref-id2071"></a>you have alerts that are not often actionable, it’s probably because one in 20 identifies a critical outage. Everyone decides that catching that one outage is worth tolerating the other 19 alerts, but realistically, the alert needs to be improved so that the person receiving it has high confidence that it requires action. Review alert metrics regularly to determine what percentage were actionable and what percentage were noise, then track and improve that ratio over time.
-->

不可诉量告警。如果<a id="ref-id2070"></a> <a id="ref-id2071"></a>，你拥有告警，通常不能操作，这可能是因为 20 分之一的人识别了关键的服务中断。每个人决定捕捉到一个服务中断是值得容忍的，另一个是 19 告警，但现实地说，告警需要改进，以便接收者对它需要采取行动抱有高度的信心。告警 定期审查衡量标准，以确定可采取行动的百分比和噪音的百分比，然后跟踪和改进这一比率。

<!-- English original
Some of the most critical services at Google have a very low pager load, following years of work and improvements to monitoring and automation. When these services do page the on-call, it is because there is a noteworthy problem that requires addressing. This means no time is lost to unnecessary investigation and ensures decisive engagement from on-callers, who can have high confidence that a page means a problem and every second counts.
-->

在 Google 的一些最关键的服务中，在经过多年的工作和对监控和自动化的改进后，传呼器的载荷非常低。服务页上值班，是因为有一个值得注意的问题需要解决。这意味着不失时机地进行不必要的调查，并确保待命人员果断参与，他们可以高度相信一页意味着问题，而且每一秒都算数。

<!-- English original
<a id="sec-25"></a>
-->

<a id="sec-25"></a>

<!-- English original
### What Success Looks Like
-->

### 成功的标志

<!-- English original
The goal isn’t to<a id="ref-id2072"></a> eliminate toil entirely, but rather, like with an SLO, to establish a manageable target and stay within it (see [“On-Call Considerations”](06-Organizational-Structures-for-SRE.md#ref-ch06_on_call_considerations)). Success means reducing the amount of time spent on toil to a sustainable level that frees up engineers to work on more valuable projects.
-->

目标不是完全消除<a id="ref-id2072"></a> 琐务，而是像 SLO 一样，建立一个可管理的目标并留在其中（见[“值班考虑”](06-organizational-structures-for-sre.md#ref-ch06_on_call_considerations) ）。成功意味着将花费在琐务上的时间减少到可持续的水平，使工程师们能够自由从事更有价值的项目。

<!-- English original
A foundational SRE principle is that teams should spend the majority of their time (more than 50%) on engineering work. The specific target should be tailored to the team’s context, but the trend should be maximizing engineering time. For example, a good goal might be to reduce toil from 50% of an engineer’s time to 30%. This shift significantly increases the capacity for high-impact work.
-->

基础 SRE 原则是，团队应把大部分时间（超过 50%）花在工程工作上。具体目标应当根据团队的背景量身定做，但趋势应当是最大限度地增加工程时间。例如，一个好的目标可能是将琐务从工程师的 50%时间缩短到 30%。这一转变大大增加了开展高影响工作的能力。

<!-- English original
Beyond the numbers, success feels like relief. It’s the transition from dreading an on-call shift to viewing it as a manageable responsibility. It’s the feeling of empowerment that comes from eliminating a recurring problem rather than just mitigating its symptoms. A successful toil reduction effort improves team morale, reduces burnout, and creates space for innovation.
-->

数字之外，成功感觉就像解脱。由恐惧值班转向视其为可管理的责任。而不是只是缓解其症状。成功的琐务 削减努力提高团队士气，减少疲惫，创造创新空间。

<!-- English original
<a id="ref-ch13_effective_strategies_for_addressing_toil"></a>
-->

<a id="ref-ch13_effective_strategies_for_addressing_toil"></a>

<!-- English original
<a id="sec-26"></a>
-->

<a id="sec-26"></a>

<!-- English original
### Effective Strategies for Addressing Toil
-->

### 有效应对琐务的策略

<!-- English original
Successfully reducing toil <a id="ref-id2073"></a>requires more than just automating immediate pain points; it demands a shift in how the team operates. The strategies described in this section enable a framework for moving from reactive to proactive toil reduction. This involves not only addressing technical debt but also fixing inefficient processes and aligning team incentives to prevent toil from taking root.
-->

成功降低琐务<a id="ref-id2073"></a>需要的不仅仅是使即时疼痛点自动化；它需要改变团队的运作方式。本节所述战略使一个框架能够从被动转向主动琐务。这不仅涉及解决技术债务，而且涉及确定效率低下的程序，调整团队激励机制，以防止琐务扎根。

<!-- English original
<a id="sec-27"></a>
-->

<a id="sec-27"></a>

<!-- English original
#### Identify issues early
-->

#### 尽早发现问题

<!-- English original
Whenever a new<a id="ref-id2074"></a> service is being developed, onboarded, or launched, work to identify and eliminate potential toil *before* it becomes a problem. One way is to establish a checklist so that the teams have a shared picture of expectations. Good questions to ask are: What does the monitoring and alerting look like for the service? How many pageable events were there in the last month? From there, you can map a path to actions: “Before launching this service, we should automate turning up the service in new locations,” or “The service should be deployed on this common framework to make supporting it similar to other services we are on-call for.”
-->

每当开发、登机或启动新的<a id="ref-id2074"></a>服务时，就会产生一个问题，即要查明和消除潜在琐务*之前的*。一种办法是制定一份核对表，以便各团队能够共同了解期望。问得好：监控与告警对服务来说是什么样子？上个月有多少可打的电话？从这里，你可以绘制一条行动的道路：“在启动这项服务之前，我们应该在新的地点自动提供这项服务，”或者“这项服务应在这一共同框架内部署，使之与我们所值班的其他服务相类似。”

<!-- English original
Once the service launches, pay careful attention to the pages and tickets—both the ones you get (Do they need to be tuned? Too sensitive? Not directly relevant?) and the ones you did not get but should have gotten (e.g., if your entire home page was gone, but you were only alerted that your rollout failed). By building automation and robust systems from the start, you can avoid a lot of future toil.
-->

一旦服务启动，就仔细注意网页和门票——你得到的都是这些（需要调校吗？）太敏感了？和那些你没有拿到但应该拿到的（例如，如果你的整个主页都不见了，但你只被提醒你的推出失败了）。通过从一开始就建立自动化和强健的系统，可以避免很多未来琐务。

<!-- English original
<a id="sec-28"></a>
-->

<a id="sec-28"></a>

<!-- English original
#### Reward improvements
-->

#### 奖励改进

<!-- English original
While fixing a <a id="ref-id2075"></a>single ticket is helpful, the most impactful work is fixing an entire class of problems. Reward engineers for addressing the contributing factors of the recurring issues, not just for handling the individual incidents. For example, if a certain type of error causes frequent pages, it’s strategic to figure out how the problem arrived, look at where it was documented (or not documented), examine the code review process where appropriate, and proceed from there. Try to reward implementing solutions that are supported by a thorough understanding of what happens, as opposed to just trying to fix each instance as it occurs.
-->

虽然修 <a id="ref-id2075"></a> 单张票很有帮助，但最有影响的工作是整组问题都修补。奖励工程师解决反复出现问题的各种因素，而不仅仅是处理个别事件。例如，如果某类错误导致频繁的页面，那么，找出问题是如何发生的，看看问题在哪里被记录（或没有记录），酌情检查代码审查过程，然后从那里开始，这是具有战略意义的。尝试奖励那些通过透彻了解所发生事情来支持的实施解决方案，而不是仅仅试图在每次发生时纠正每个实例。

<!-- English original
At Google, this type of work is often rewarded by nominating the SRE for a peer bonus—a small monetary award given by any Googler to another colleague to recognize outstanding contributions—but more strategically, it is also recognized by our performance and promotion criteria and planning process. Work to fix an entire class of problems would be scoped as a project, with success being met with all the same rewards delivering a new feature would be.
-->

在 Google，这类工作往往通过提名 SRE 来奖励同行奖金——任何谷歌公司都向另一名同事颁发小额奖金以表彰杰出贡献——但从战略上讲，我们的业绩和晋升标准以及规划过程也承认了这一点。解决整个一类问题的工作将作为一个项目来进行，取得成功将获得同样的结果，从而产生新的特点。

<!-- English original
<a id="sec-29"></a>
-->

<a id="sec-29"></a>

<!-- English original
#### Recognize the real problem
-->

#### 认清真正的问题

<!-- English original
Sometimes the toil <a id="ref-id2076"></a>isn’t a technical issue but a procedural one. If your team has a policy of writing a detailed document after every incident, but those documents aren’t leading to actionable changes, the toil might be the document itself.
-->

”有时琐务<a id="ref-id2076"></a>不是一个技术性问题，可能琐务本身就是文件本身。

<!-- English original
Another antipattern is a team acting as a relay—just reading notifications and forwarding problems to another team. A key principle for Google SREs is that pages or interrupts should be actionable by the on-caller. If the action is to page another team, that team should take the page directly.
-->

另一支反坦克部队是一支作为中继部队的队伍——只是阅读通知，并向另一支队伍转交问题。Google SRE 的一个关键原则是，网页或中断应当由待命者采取行动。如果动作是用另一组的页面，该组应该直接取下该页面。

<!-- English original
Analyze your processes with the same rigor with which you analyze your systems. If a process is not delivering value commensurate with its cost, eliminate or streamline it.
-->

用同样的刚度分析你的系统如果一个进程没有提供与其成本相称的价值，则取消或精简。

<!-- English original
<a id="sec-30"></a>
-->

<a id="sec-30"></a>

<!-- English original
#### Set realistic long-term goals
-->

#### 设定切实可行的长期目标

<!-- English original
Some toil problems <a id="ref-id2077"></a>are too big to be solved quickly. A major architectural change or a new release framework can’t be built in an engineer’s spare time. For these issues, you need to establish a suitable long-term goal and dedicate the necessary resources to it. Acknowledge that a major solution requires a focused effort and schedule it as project work, with defined goals and targets.
-->

有的琐务问题<a id="ref-id2077"></a>太大，无法迅速解决。无法在工程师的空余时间里建造大型建筑改造或新发行框架。对于这些问题，你需要确定适当的长期目标，并为此投入必要的资源。承认一个主要的解决办法需要集中努力，并安排为项目工作，规定目标和具体目标。

<!-- English original
<a id="sec-31"></a>
-->

<a id="sec-31"></a>

<!-- English original
#### What doesn’t work: Lessons and cautionary tales
-->

#### 哪些做法行不通：经验与警示

<!-- English original
The fact that we <a id="ref-toil_redstrat_leslrn"></a>have written about this topic before and are writing about it again a decade later shows that the issue of toil by engineering teams is not a solved problem. Over time, we have found the previously mentioned suggestions to be effective. We’ve also tried the following strategies that have not worked well but seem to be easy traps to fall into:
-->

我们<a id="ref-toil_redstrat_leslrn"></a>在十年后已经写过这个话题，并且正在再次写过这个话题的事实表明，工程团队琐务的问题不是一个解决的问题。随着时间的推移，我们认为上述建议是有效的。我们尝试了以下策略，

<!-- English original
**“All hands on deck, it’s an emergency!”**
-->

**」“全体人员到甲板上，**

<!-- English original
Declaring toil an emergency doesn’t increase motivation—at least, not sustainably. In fact, it can add another layer of bureaucracy to an already frustrating situation, especially if it piles on urgency without headcount being allocated to actually address the problem. An emergency is an outage where a group of teams work together intensively to solve the problem quickly. Toil is almost never solved on that kind of timescale. Declaring an emergency for something that is going to stretch out for weeks, months, or more is a recipe for failure.
-->

宣布琐务紧急情况不会增加动机，至少不会持续。事实上，它会给已经令人沮丧的局势增加另一层官僚机构，特别是如果它堆积在紧迫性上，而不分配人头来实际解决这一问题。紧急情况是服务中断，一组团队一起密集工作，迅速解决问题。琐务几乎从未在这样的时间尺度上解决。宣布一个紧急事件对于要持续数周，数月，或更长时间的东西，是失败的秘方。

<!-- English original
**“Let’s have everyone add data to some spreadsheets.”**
-->

**“让我们让每个人把数据加入到一些电子表格中。”**

<!-- English original
Creating a spreadsheet for every bad page or bug creates more work. Almost immediately, some people will start skipping the fill-out-the-spreadsheet step, and other people will probably step up and help. The resulting data will be too spotty to be useful, and the additional workload will be inequitable and distracting to what are likely some of your most diligent engineers. You’ve taken your toil and added a layer of toil frosting. Not good.
-->

为每页或错误创建电子表格会创造更多的工作。几乎马上，有些人会开始跳过填表台阶，其他人可能会站出来帮忙。由此产生的数据太零散，无法发挥作用，额外的工作量将不公平，并分散注意力，无法了解你最勤奋的工程师们可能面临的问题。也已经拿了琐务并添加一层琐务霜风。情况不妙

<!-- English original
**“If I pretend it’s not there, it will go away” (also known as ignoring the problem).**
-->

**”（也称忽略问题），**

<!-- English original
Marking all toil as “obsolete” and hoping it won’t return is just wishful thinking. Declaring bug bankruptcy is like deleting everything from your inbox without adding a good spam filter. The underlying issues will eventually resurface, and you still don’t have a plan for fixing any of them.
-->

将所有琐务标为“过时”并希望它不会返回只是一厢情愿的想法。宣告错误破产，就像是删除您收件箱中的所有内容，而不需要添加一个良好的垃圾邮件过滤器。根本问题最终会重新浮现，

<!-- English original
**Designating a “toil expert.”**
-->

**指定一名“琐务专家”。**

<!-- English original
[Chapter 30 in the SRE book](https://sre.google/sre-book/operational-overload) describes a special case where an embedded engineer with sufficient expertise can step in for a measured period of time to help a team that’s in trouble recover, explaining that this strategy can be effective because the team benefits from the outside perspective and decisive help. A common misapplication of this approach that we’ve observed to be problematic is to designate a single person on the team as the “toil expert,” sometimes even routing all toil-type bugs to their queue because that person “is so good at it.” This setup creates a single point of failure, leads to burnout for that individual, and prevents the rest of the team from understanding the underlying problems. If they’re shielded from the operational pain, they lose the context required to design better systems and prioritize toil reduction. Toil is a team problem, not a personal one.
-->

[SRE 书中的第 30 章](https://sre.google/sre-book/operational-overload)描述了一个特殊的情况，一个拥有足够专业知识的嵌入式工程师可以有一定时间的介入，帮助一个陷入困境的团队恢复，解释这个策略可以有效，因为团队从外部角度受益，并且有决定性的帮助。通常我们观察到存在问题的这一方法被错误应用是指定一个团队中的单个人为“琐务专家 ” ，有时甚至会把所有琐务 类型错误排到队列中，因为这个人“非常擅长”这个角色。这一设置造成了一个单一的失败点，导致该个人的疲惫不堪，并阻止团队其他成员理解根本问题。如果它们能避免操作上的疼痛，它们就会失去设计更好的系统并优先排序所需的背景琐务 减少。琐务是团队问题，不是个人问题。

<!-- English original
**“Someone else will take care of it.”**
-->

**“其他人会处理这件事。”**

<!-- English original
Outsourcing toil—creating a team whose job is to take care of the toilsome work, freeing you up to get back to project work—is a tempting strategy, but it often just postpones an eventual reckoning that may take the shape of a serious outage. If your toil is critical to your service’s functioning and you outsource the work to a team that is not on-call for the service, you’ll get paged for problems you now have no control over, and that team will be doing the work with little visibility into the expected outcomes.
-->

外包琐务——建立一个团队，其工作是照顾苦恼的工作，让你腾出时间回到项目工作——是一种诱人的战略，但往往只是推迟一个最终的算盘，而这种算盘可能采取严肃的服务中断。如果你的琐务对你的服务功能至关重要，而你把工作外包给一个不属于值班的团队来提供服务，那么你就会因为你现在无法控制的问题而被呼叫，而这个团队的工作在预期结果中将很少能见度。

<!-- English original
**“But toil is a great way to learn.”**
-->

**“但是琐务是学习的伟大方法。”**

<!-- English original
This strategy is also known as “make it the new person’s problem.” New people joining your team deserve a healthy starter project; giving them your worst toil is more like hazing than onboarding and not a solid foundation for a healthy SRE team. While it’s true that new members can gain valuable insights by tackling some operational tasks, there’s a critical balance to be struck. Overloading newcomers with excessive or undocumented toil can be counterproductive, leading to burnout and preventing them from learning principles that are crucial for their long-term effectiveness. The goal should be to use toil as a teaching tool, not to treat new hires as a dumping <a id="ref-id2078"></a>ground for undesirable work.
-->

这一策略也被称为“让新人的问题成为新人的问题 ”。加入你团队的新人应该有一个健康的创业项目；给他们一个最糟糕的琐务 更像是在玩耍而不是上船，而不是健康 SRE 团队的坚实基础。新的成员通过执行一些业务任务，确实能够获得宝贵的见解，但需要取得关键的平衡。过度或无证地向新人加载琐务可能会适得其反，导致他们疲惫不堪，无法学习对其长期效力至关重要的原则。目标应该是将琐务作为教学工具，而不是将新聘人员当作倾倒<a id="ref-id2078"></a>不理想工作的理由。

<!-- English original
<a id="ref-ch13_toil_when_to_and_when_not_to"></a>
-->

<a id="ref-ch13_toil_when_to_and_when_not_to"></a>

<!-- English original
<a id="sec-32"></a>
-->

<a id="sec-32"></a>

<!-- English original
## When to Toil and When Not To
-->

## 何时值得投入精力处理琐务

<!-- English original
SREs do toil. In fact, toil can be necessary in the short term to bring the system to a better state as fast as possible. Engineering projects and incident response both have operationally shaped work that is similar in execution to toil. What’s important is that the toil an SRE team takes on should be temporary and part of a broader plan to solve the problem that’s causing it or automate it away. Toil that is routine and has no end in sight should be eliminated.
-->

SRE do 琐务 （中文（简体） ）。事实上，琐务在短期内可以使系统达到尽可能快的状态。工程项目和事件响应都具有与琐务相似的操作定型工作。需要的是琐务个 SRE 团队承担的应该是暂时的，并且是解决造成问题或使其自动化的更广泛计划的一部分。琐务 这是例行公事，在望无尽，应该消灭。

<!-- English original
<a id="sec-33"></a>
-->

<a id="sec-33"></a>

<!-- English original
### When to Toil
-->

### 何时值得处理琐务

<!-- English original
Sometimes toil <a id="ref-id2079"></a>can refer to undesirable work, but whether something is toil depends more on the enduring value of the work and how repetitive it is. If it’s work that happens rarely, requires human judgment, and has a high return on investment, then it’s not really toil. For example, architectural migrations often require some level of operational work that feels like toil, but it’s really engineering work. We need to distinguish between work that is necessary but manual, and actual toil.
-->

有时琐务<a id="ref-id2079"></a>可以指：不受欢迎的作品，但某物是否是琐务则更多地取决于作品的持久价值以及其重复性如何。如果说工作很少发生，需要人的判断，投资回报率很高，那就不是真的琐务。例如，建筑迁移往往需要某种程度的操作工作，感觉像琐务，但实际上这是工程工作。我们需要区分需要但手工的工作和实际琐务。

<!-- English original
That being said, sometimes repetitive work with limited long-term value is required as part of being an SRE. Incident response can involve toil. Ultimately, SREs are production experts who make use of their full toolbox of operational expertise and engineering acumen to solve problems. Here are some cases where toiling is necessary.
-->

尽管如此，有时需要重复性的工作，但长期价值有限，作为工作的一部分 SRE。事件响应可以涉及琐务。最终 SRE 是制作专家，他们利用他们完整的业务专门知识和工程精明工具箱解决问题。在一些情况中，需要付出很大代价。

<!-- English original
<a id="sec-34"></a>
-->

<a id="sec-34"></a>

<!-- English original
#### Toiling to mitigate
-->

#### 为了缓解影响而处理琐务

<!-- English original
The most common <a id="ref-id2080"></a><a id="ref-id2081"></a><a id="ref-id2082"></a>example where toil is acceptable is when it’s for incident mitigation. As discussed in [Chapter 10](10-Incident-Management-and-On-Call.md#ref-ch10), the goal of incident management is to understand the problem well enough to identify a generic mitigation that can be applied to get the system working again. For some situations, the generic mitigation takes the form of repeated manual interventions, and they can feel like toil. When this happens, SREs have three choices: fix the underlying system issues to resolve the incident, automate the generic mitigation so that it’s applied without human initiation, or continue to toil until one of the other options can be implemented. Toil in this situation is a viable answer for a handful of days, but if used longer, it becomes a time sink and increases the risk of human error.
-->

最常见的<a id="ref-id2080"></a><a id="ref-id2081"></a><a id="ref-id2082"></a>例中，琐务可以接受的就是当它用于缓解事件时。如[第 10 章](10-incident-management-and-on-call.md#ref-ch10)所述，事件管理的目标是充分理解问题，以便确定一个可应用来使系统再次发挥作用的通用缓解措施。对于某些情况，一般的缓解采取重复人工干预的形式，它们可以感觉像琐务。当这种情况发生时，SRE 有三个选择：解决潜在的系统问题来解决事件，将通用的缓解自动化，使其在不发生人类活动的情况下应用，或者继续琐务，直到可以实施其他选择之一。琐务 在这种情况下，是几日的可行答案，但如果使用时间更长，就成为时间沉积，增加了人为错误的风险。

<!-- English original
Google responders used toil for mitigation during an incident where they found that an issue was caused by a deadlock in one of the services. They suspected the deadlock was due to a recent change, but they needed more time to investigate. In parallel to the investigation efforts, the incident commander asked one of the SREs to monitor and manually restart the service’s jobs when it looked like they were deadlocked. Eventually, the team identified the problematic deployment and rolled it back. The initial toil was needed to mitigate the situation and buy time to investigate.
-->

Google 回应者在发现某服务陷入僵局导致问题的事件中，使用琐务作为缓解。他们怀疑僵局是由于最近的变化，但他们需要更多的时间进行调查。在调查的同时，事件指挥官要求其中一名 SRE 在似乎陷入僵局时，监视并手动重启服务的工作。最终，团队找出了问题部署，并卷回。最初琐务是需要用来缓解局势，并争取时间进行调查的。

<!-- English original
<a id="sec-35"></a>
-->

<a id="sec-35"></a>

<!-- English original
#### Toiling to learn
-->

#### 为了学习而处理琐务

<!-- English original
Many people learn <a id="ref-id2083"></a><a id="ref-id2084"></a>by doing. As such, performing operations manually for a short time is a great way for an SRE to better understand how the system works or to gain confidence in their ability to respond when automation fails. For SREs building automation, going through the process manually at least once helps them understand it. That said, when using toil to learn, people can easily fall into the trap of thinking that the path to automation is to automate exactly the steps they’ve performed manually. The goal is to design a system that eliminates the need for toil, not just to replace the manual steps with a script or command line tool.
-->

许多人通过做来学习<a id="ref-id2083"></a><a id="ref-id2084"></a>。因此，人工操作在短时间内进行，是 SRE 一个更好的了解系统如何运作或获得在自动化失败时应对能力的信心的绝佳方法。对于 SRE 建筑自动化，通过人工操作的过程至少一次帮助他们理解。如此一来，当人们用琐务来学习时，很容易陷入一个陷阱，以为自动化的途径就是完全实现手动完成的步骤自动化。目标是设计一个系统，消除对琐务的需要，而不仅仅是用脚本或命令行工具来取代手动步骤。

<!-- English original
An SRE team at Google used toil for learning when it wanted to automate its database recovery and data reconciliation efforts. Before writing any code, the team went through a full end-to-end recovery exercise, tracking every command required to complete the recovery. However, rather than just automating the commands as executed, the team used the logged commands to identify sets of logical operations that would be useful as generic mitigations for other types of incidents: blocking reads and writes, restoring the database, reconciling state with downstream data stores, and reenabling reads and writes. These logical operations were then designed as standalone automations that could be run independently or combined to perform the full recovery process.
-->

Google 的一队 SRE 在想实现数据库恢复和数据调节自动化时，用琐务来学习。在写出任何代码之前，队伍经过了全面的端到端的恢复练习，跟踪完成恢复所需的每一个命令。然而，团队不仅将执行的命令自动化，还使用已登录的命令来识别一些逻辑操作，这些逻辑操作可作为其他类型事件的通用缓解：屏蔽读写，恢复数据库，调和状态与下游数据存储，以及重新激发读写能力。这些逻辑操作随后被设计为独立自动化，可以独立运行或合并进行全恢复过程。

<!-- English original
<a id="sec-36"></a>
-->

<a id="sec-36"></a>

<!-- English original
#### Toiling to apply human judgment
-->

#### 需要人工判断的琐务

<!-- English original
Some operational<a id="ref-id2085"></a> decisions are so critical that they require a “human in the loop” to verify them before proceeding. Requiring a human to push a button or review a step might be necessary to prevent rogue automation from causing catastrophic damage.
-->

一些可操作的<a id="ref-id2085"></a>决定如此关键，以至于需要“人环绕”在进行之前加以核实。要求人按下按钮或审查一个步骤，可能是防止无赖自动化造成灾难性损害的必要手段。

<!-- English original
In the database recovery and data reconciliation effort mentioned in the previous section, the team ultimately decided not to fully automate the recovery process because they wanted a person to make key decisions like when to initiate recovery. This decision turned out to be the right one, as shortly after the automation was created, a monitoring incident triggered every alert in the system. Had the team fully automated the recovery process, the monitoring glitch would have triggered the recovery automation, causing an unnecessary restore and resulting in recent user updates to the database being lost.
-->

在上一节提到的数据库恢复和数据核对工作中，团队最终决定不完全实现恢复过程的自动化，因为他们希望一个人作出关键决定，如何时开始恢复。这一决定最终是正确的决定，因为自动化创建后不久，一个监控事件就引发了系统中的每一个告警。如果该团队完全自动化回收过程，监控故障就会触发回收自动化，造成不必要的恢复，导致数据库最近用户更新丢失。

<!-- English original
<a id="sec-37"></a>
-->

<a id="sec-37"></a>

<!-- English original
### When Not to Toil
-->

### 何时不应投入精力处理琐务

<!-- English original
Although sometimes toiling is necessary or useful, SRE teams can find themselves doing it for the wrong reasons. These situations often look like they are temporary or part of a bigger plan, meeting the previously mentioned criteria of when to toil. However, in practice, they lead to the team absorbing more and more toil, without a clear end in sight. This section describes some warning signs to watch out for.
-->

虽然有时拖累是必要或有用的，SRE 团队可以发现自己这样做是出于错误的原因。这些情况往往看起来是暂时的或更大的计划的一部分，符合前面提到的何时琐务的标准。然而，实际上它们导致团队吸收了越来越多的琐务，而看不到明显的结束。本节介绍一些警示标志，以备注意。

<!-- English original
<a id="sec-38"></a>
-->

<a id="sec-38"></a>

<!-- English original
#### Toiling to close product gaps
-->

#### 为了弥补产品缺陷而处理琐务

<!-- English original
The tools SREs create<a id="ref-id2086"></a> to mitigate incidents and manage systems are powerful. It can be tempting to use those tools to work around gaps in product design by creating whole features (or fixing poorly designed ones) through operational work. However, SREs should not perform heroics to compensate for product gaps that make human toil a load-bearing and unscalable part of product behavior. Whether it’s a missing feature or a design flaw, the engineering team needs to work quickly to close the gap rather than tolerating toil.
-->

工具 SRE 创建<a id="ref-id2086"></a> 减轻事件和管理系统是强大的。利用这些工具通过业务工作创造整个特点（或修复设计不良的特性），弥补产品设计方面的差距，可能具有诱惑力。然而，SRE 不应该表现英雄气概来弥补产品缺口，使人类琐务成为产品行为中一个负载且无法伸缩的部分。工程团队需要迅速工作来弥补缺口，而不是容忍琐务。

<!-- English original
To illustrate toiling to close product gaps, consider a team defining a reservation feature. The team assumed customers would have no reason to cancel or change a reservation once the reservation period had started, so it didn’t implement a way for customers to modify or delete reservations already in progress. However, within weeks of the feature’s release, the team received numerous requests from customers to do exactly that. To fill the product gap, engineers had to manually modify the reservation metadata. This type of toil should be avoided as much as possible, and where needed, it should be conducted by the team that owns the feature to maintain the incentive to close the gap.
-->

为了说明如何缩小产品差距，考虑成立一个团队，界定保留特征。团队认为，一旦保留期开始，客户就没有理由取消或更改保留，因此没有实施一种方法，让客户修改或删除已在进行的保留。然而，在节目发布后几周内，团队收到了客户提出的许多要求，要求这样做。为了填补产品空白，工程师们不得不手动修改保留元数据。这种琐务型应尽量避免，必要时应由拥有特征的团队来进行，以保持缩小差距的激励力。

<!-- English original
<a id="sec-39"></a>
-->

<a id="sec-39"></a>

<!-- English original
#### Toiling that scales with the system
-->

#### 随系统规模增长的琐务

<!-- English original
SRE teams should always <a id="ref-id2087"></a>be wary of toil that grows faster than the team. Toil that scales per machine, per customer, or even per feature can quickly overwhelm a small SRE team. When SREs run into this type of toil, they have a few options:

- Eliminate or minimize the toil via automation or changes to system design, processes, or new features. This may require first analyzing what is driving the toil and fixing or removing those factors. As an example, if the toil scales per user, the system may need a mechanism to slow user onboarding, like an invitation-based approach.
- Stop doing the toil completely if it’s not necessary. Toil is sometimes added because it has some imagined benefit, such as increased safety or tighter control. However, if evidence shows the benefit is not there, the toil is ineffective and should be stopped.
- Identify a more suitable team that can scale effectively with the toil. This might be the development team, the support team, professional services, or someone else. The key is that if the toil is *necessary* and SRE can’t keep up with it, there needs to be another owner.
-->

SRE 团队应该总是<a id="ref-id2087"></a> 警惕琐务 成长速度比团队快。琐务，每台机器，每台客户，甚至每台特性的尺度可以迅速压倒一个小 SRE 团队。当 SRE 跑进这种类型的琐务时，他们有几种选择：

- 通过自动化或系统设计，流程，或新功能的改变，消除或最小化琐务。这可能需要首先分析驱动琐务 的因素，并确定或消除这些因素。例如，如果每个用户琐务的尺度，系统可能需要一种机制来减缓用户登机的速度，就像一种基于邀请的方法。
- 停止完全停止琐务 如果没有必要的话。琐务有时被添加，因为它有一些想象中的好处，例如安全性增强或控制更紧。然而，如果证据表明没有好处，琐务是无效的，应当停止。
- 确定一个更合适的团队，可以有效与"琐务"进行规模化。这可能是开发团队，支持团队，专业服务，或者别人。关键是如果琐务是*所需数额*和 SRE 不能跟上，就需要另找一个主人。

<!-- English original
Moving the work might seem like a false solution, but it’s sometimes necessary. Companies hire SREs to be reliability experts and engineers. If toil grows to the point that it starves out the engineering work, it’s time to come up with another plan. This plan might be finding a team that can grow to keep up with the work, or finding one that can do the engineering work to eliminate the toil.
-->

搬家可能似乎是一个错误的解决方案，公司聘请 SRE 为可靠性专家和工程师。如果琐务发展到它饿死工程工作的程度，是时候提出另一个计划了。这个计划可能是寻找一个能够成长以跟上工作进度的团队，或者找到一个能够完成工程工作的团队来消灭这支队伍琐务。

<!-- English original
<a id="sec-40"></a>
-->

<a id="sec-40"></a>

<!-- English original
#### Toiling to limit production access
-->

#### 为了限制生产环境访问而产生的琐务

<!-- English original
Occasionally, SRE teams will <a id="ref-id2088"></a>take on toil because the work requires using a tool or permissions that are too dangerous to open up to a broader set of people. However, overpowered tools and broad permissions are dangerous no matter who wields them. Unfortunately, teams have many incentives to create powerful tools that can do too much. These tools are then considered “unsafe” for non-SREs. This scenario is an antipattern and should be avoided.
-->

偶尔，SRE 团队会<a id="ref-id2088"></a>接 琐务，因为作品需要使用一个工具或权限，这些工具或权限太危险，无法向更广泛的人群开放。然而，无论谁掌握这些工具，都具有压倒性的手段和广泛的许可。不幸的是，团队有许多激励措施来创造能够做太多的强大工具。这些工具随后被视为非 SRE 的“不安全”。这种情景是反模式的，应当避免。

<!-- English original
A better approach is to create sets of tools, each with only one responsibility and limited access. This approach reduces the security and reliability risk of operations. In particular, toil involving customer data or root access should be avoided wherever possible; even if most operators work in good faith, open access to these presents a significant security and reliability risk. Every operation should follow the principle of least privilege.
-->

更好的办法是建立一套工具，每套工具只有一个责任，而且获取机会有限。这种做法降低了业务的安全性和可靠性风险。特别是琐务，涉及客户数据或根接入的，应尽可能避免；即使大多数运营商诚信工作，开放接入这些功能也带来很大的安全和可靠性风险。每项行动都应遵循最不享有特权的原则。

<!-- English original
When tooling and the underlying services are designed well, with clear responsibilities and limited access permissions, the work also becomes easier to automate.
-->

当工具化和基础服务设计良好，责任明确，访问权限有限时，工作也更容易自动化。

<!-- English original
<a id="sec-41"></a>
-->

<a id="sec-41"></a>

<!-- English original
## Human Factors in Automation
-->

## 自动化中的人为因素

<!-- English original
The automation you <a id="ref-auto_humcentdesgn"></a>create is part of a sociotechnical system that includes people, software, hardware, and processes. When a process is only partially automated, the automation and the operators form a team. Like in any team, there is a division of labor: the automation performs the parts best suited for computers, and the humans do the work that requires human judgment. For this setup to work effectively, human factors such as skills, limitations, biases, and behaviors must be considered.
-->

你<a id="ref-auto_humcentdesgn"></a>创建的自动化系统是社会技术系统的一部分，它包括人，软件，硬件和流程。当一个过程只是部分自动化时，自动化和操作员组成一个团队。与任何团队一样，都存在分工：自动化完成最适合计算机的部件，人类完成需要人类判断的工作。为了有效发挥作用，必须考虑诸如技能、限制、偏见和行为等人的因素。

<!-- English original
Since humans are part of partially or incrementally automated systems, it is important to take a human-centered design approach when automating, understanding the capabilities and limitations of the operators to improve the user experience.
-->

由于人类是部分或渐进自动化系统的一部分，在自动化，理解操作者的能力和局限性以提高用户体验时，必须采用以人为本的设计方法。

<!-- English original
<a id="sec-42"></a>
-->

<a id="sec-42"></a>

<!-- English original
### User Interface
-->

### 用户界面

<!-- English original
Usability is a reliability <a id="ref-id2089"></a>concern in partially automated systems. When outages are attributed to “operator error,” it is almost always the case that the tools or automation had poorly defined user interfaces. Common pitfalls are bad default values, cryptic identifiers, ambiguous flag names, and confusing error messages. Taking the time to make sure that the automation is easy to understand and operate is essential for reliability. For critical systems, automation should go through some form of user experience testing.
-->

使用性是部分自动化系统中的可靠性<a id="ref-id2089"></a>关切。当服务中断被归结为"操作器错误"时，几乎总是这样，工具或自动化的用户界面定义不严。常见的陷阱是糟糕的默认值，加密标识符，模糊的旗号名称，以及混淆的错误消息。花时间确保自动化易于理解和操作，对可靠性至关重要。对于关键系统，自动化应进行某种形式的用户体验测试。

<!-- English original
<a id="sec-43"></a>
-->

<a id="sec-43"></a>

<!-- English original
### Observability
-->

### 可观测性

<!-- English original
Automation, like any software, requires <a id="ref-id2090"></a>some level of observability. The operators should have the information they need to understand the status of the work, both at a high level and a low level, in case the automation breaks and troubleshooting is needed. Attention to good error messaging, metrics, and logging is key.
-->

自动化与任何软件一样，需要<a id="ref-id2090"></a> 某种程度的可观测性。操作人员应掌握所需的信息，以便了解工作状况，无论是高水平还是低水平，以防需要自动化中断和故障排除。注意良好的错误信息、衡量标准以及记录是关键所在。

<!-- English original
<a id="sec-44"></a>
-->

<a id="sec-44"></a>

<!-- English original
### Speed of Operations
-->

### 操作速度

<!-- English original
One significant limitation <a id="ref-id2091"></a>of humans is that they work much, much more slowly than computers. Thus, a key consideration in human-centered design is whether the speed of the automation will overload the human operators. For example, a common pattern is to have automation offload difficult decisions to a manual queue worked by a human operator. If something changes to cause a significant increase in the rate of decisions routed to the queue, the operators may not be able to keep up.
-->

人类的一大局限<a id="ref-id2091"></a>是他们的工作比计算机慢得多，慢得多。因此，以人为中心的设计中的一个关键考虑因素是自动化的速度是否会使人类操作人员超负荷。例如，一个常见的模式是，自动化卸载困难的决定，由人类操作员进行人工排队。如果有东西变化导致路由队列的决定率大幅上升，操作员可能无法跟上。

<!-- English original
Human slowness can also hide race conditions in complex processes. When automation speeds up one part of the process, it often reveals challenges in another part. Processes and systems may need to be redesigned to work safely again.
-->

人类的慢化也可以在复杂的过程中隐藏种族条件。当自动化加速了过程的某一部分时，它往往揭示了另一部分的挑战。可能需要重新设计各种流程和系统，以便再次安全地工作。

<!-- English original
Google encountered this challenge when it took an iterative approach in automating the process by which new cloud regions are brought up. As more and more parts of the process were automated, automation that had worked previously started failing due to hidden assumptions about the order and timing of the steps in the automation. As a result, the process had to be redesigned.
-->

Google 在采用迭代方法实现新云区创建过程自动化时，遇到了这一挑战。由于越来越多的过程部分是自动化的，由于对自动化步骤的顺序和时间的隐蔽假设，以前运行的自动化开始失败。因此，必须重新设计这一进程。

<!-- English original
<a id="sec-45"></a>
-->

<a id="sec-45"></a>

<!-- English original
### Team Implications
-->

### 对团队的影响

<!-- English original
When building automation, SREs <a id="ref-id2092"></a>need to consider the team’s skill levels, experience, and other relevant factors. Automation that introduces a new technology—whether a new data serialization format for configuration or a new authorization system—requires every team member to learn it. In general, automation that requires extensive training and onboarding is ill-suited to a team that is temporary or has high turnover.
-->

在建设自动化时，SRE<a id="ref-id2092"></a>需要考虑团队的技能水平，经验，以及其他有关因素。引进新技术的自动化——无论是用于配置的新数据序列化格式还是新的授权系统——要求每个团队成员学习。一般来说，需要广泛培训和上岗的自动化不适合一个临时或更替率高的团队。

<!-- English original
Just as automation may force processes and systems to change, it can lead to changes in the makeup of your team and how it interacts. As mentioned in the sidebar [“The Ironies of Automation”](#ref-ch13_lessons_from_the_ironies_of_automaton_by_lisanne_bainbridge), automation creates new work in the form of monitoring and repairing it, so the team must include people with those skills. As automation makes systems more complex, teams may also find that they need clear escalation paths so less experienced engineers can easily <a id="ref-id2093"></a>loop in those with more expertise.
-->

正如自动化可能迫使流程和系统改变一样，它也会导致你团队的构成以及它如何相互作用的变化。如侧边栏[“自动化的讽刺”](#ref-ch13_lessons_from_the_ironies_of_automaton_by_lisanne_bainbridge)所述，自动化以监控和修复的形式创造了新的工作，因此团队必须包括那些有这些技能的人。由于自动化使系统更加复杂，团队也可能发现他们需要清晰的升级路径，这样经验较少的工程师就可以轻松地<a id="ref-id2093"></a>在那些拥有更多专业知识的工程师中循环。

<!-- English original
<a id="sec-46"></a>
-->

<a id="sec-46"></a>

<!-- English original
## Conclusion
-->

## 小结

<!-- English original
In contrast to the first edition, where the chapters on toil and automation focused more on defining the central concepts and guiding philosophies, here we have tried to provide a set of pragmatic considerations to apply while examining your own specific situation. We introduced the nuances that emerge once you incorporate a cost-benefit analysis, including second-order effects such as deskilling and introducing new classes of work. The hallmark of an effective SRE team focused on delivering business value is that it knows *what* tools to reach for *and when*, to best support the business. Thriving in ambiguity is a key cultural value at Google, and even seemingly simple questions such as “Should we automate this?” can lead you down surprising paths.
-->

与第一版琐务和自动化章节更注重于界定中心概念和指导哲学不同，我们在此试图提供一套实用的考虑，在研究你们自己的具体情况时加以应用。我们介绍了一旦你纳入成本效益分析后出现的细微差别，包括二阶效应，如脱钩和引入新的工作类别。一支有效的 SRE 团队专注于提供业务价值的标志是，它知道*什麽* 工具可以达到*何时*，以最佳地支持业务。模糊不清是 Google 的关键文化价值，即使“我们是否应该自动化？”这样的似乎简单的问题也能引导你走上令人惊讶的道路。

<!-- English original
## Notes
-->

## 注释

<!-- English original
<a id="ref-id2040"></a>
<sup>[1](#ref-id2040-marker)</sup> Lisanne Bainbridge, [“Ironies of Automation”](https://oreil.ly/5VSuj), *Automatica* 19, no. 6 (1983): 775–79.
-->

<a id="ref-id2040"></a>
<sup>[1](#ref-id2040-marker)</sup> 李珊·班布里奇，[“自动化的时代”](https://oreil.ly/5VSuj)，*自动 a* 19，第 6 期 （1983）：775–79。

<!-- English original
<a id="ref-id2042"></a>
<sup>[2](#ref-id2042-marker)</sup> There is a mathematical trade-off between false positives and true positives whenever a static threshold is established (which is typical in automation). Therefore, in the face of ambiguous signals, there is a mathematically required increase in manual intervention and system tuning (and thus maintenance). Maintenance costs are rarely properly accounted for in cost-benefit analysis, so any factor that increases maintenance costs will almost always increase hidden costs that were already not properly accounted for. For more information, see Sachidanandam Sakthivel, [“A Critical Review of Cost-Benefit Analysis for Business Software Investments”](https://oreil.ly/inhe_), *American Journal of Business* 38, no. 4 (2023): 229–47.
-->

<a id="ref-id2042"></a>
<sup>[2](#ref-id2042-marker)</sup> 只要确定了静态阈值（在自动化中是典型的），假正值和真正值之间就存在数学上的权衡。因此，面对模糊的信号，在数学上需要增加人工干预和系统调谐（从而维持）。维护费用很少在成本效益分析中得到适当核算，因此，任何增加维护费用的因素，几乎总是增加那些尚未适当核算的隐性费用。更多信息见 Sachidanandam Sakthivel，[“业务软件投资成本收益分析的批判性审查”](https://oreil.ly/inhe_)，*美国商报。* 38，No. 4 （2023）：229–47。

<!-- English original
<a id="ref-id2056"></a>
<sup>[3](#ref-id2056-marker)</sup> In comparison to GFE (2005), GSLB (2008), and Maglev (2009), discussed in [Chapter 11 of *The Site Reliability Workbook*](https://sre.google/workbook/managing-load), which are old enough to drive a car and vote in some jurisdictions.
-->

<a id="ref-id2056"></a>
<sup>[3](#ref-id2056-marker)</sup> 这里是和[*《网站可靠性工作手册》* 第 11 章](https://sre.google/workbook/managing-load)讨论的 GFE（2005 年）、GSLB（2008 年）和 Maglev（2009 年）相比。按某些地区的法律，它们的年纪已经够开车和投票了。

<!-- English original
<a id="ref-id2057"></a>
<sup>[4](#ref-id2057-marker)</sup> For more on multi-single-tenant architecture, see Jennifer Mace, [“Multi-Single-Tenant Architectures in Cloud”](https://oreil.ly/GhGO7), O’Reilly Content, January 7, 2020.
-->

<a id="ref-id2057"></a>
<sup>[4](#ref-id2057-marker)</sup> 关于多层单层建筑的更多内容，参见 Jennifer Mace，[“云中的多边形建筑”](https://oreil.ly/GhGO7)，O'Reilly Content，2020 年 1 月 7 日。

<!-- English original
<a id="ref-id2058"></a>
<sup>[5](#ref-id2058-marker)</sup> Not to be confused with Kubernetes pods. Google is a big place, and naming collisions are unfortunately common. Sorry!
-->

<a id="ref-id2058"></a>
<sup>[5](#ref-id2058-marker)</sup> 不与 Kubernetes pods 混淆。Google 是一个很大的地方，命名碰撞不幸是常见的。对不起！

<!-- English original
<a id="ref-id2059"></a>
<sup>[6](#ref-id2059-marker)</sup> This feat is difficult to accomplish.
-->

<a id="ref-id2059"></a>
<sup>[6](#ref-id2059-marker)</sup> 这一壮举很难实现。

<!-- English original
<a id="ref-id2060"></a>
<sup>[7](#ref-id2060-marker)</sup> A notable example is that the size of our inputs broke our Mixed Integer Programming capacity solver.
-->

<a id="ref-id2060"></a>
<sup>[7](#ref-id2060-marker)</sup> 一个显著的例子是，我们的投入规模打破了我们的混合整数编程能力解析器。

<!-- English original
<a id="ref-id2061"></a>
<sup>[8](#ref-id2061-marker)</sup> For example, Autocap is a tool that is supposed to do automated capacity management, and to this day we have not managed to make it successfully work for us in this context.
-->

<a id="ref-id2061"></a>
<sup>[8](#ref-id2061-marker)</sup> 例如，Autocap 是一种应该进行自动化能力管理的工具，至今我们还没有成功地让它在这种背景下为我们成功工作。

<!-- English original
<a id="ref-id2068"></a>
<sup>[9](#ref-id2068-marker)</sup> For an in-depth discussion of toil, see [Chapter 5 in the first edition of this book](https://sre.google/sre-book/eliminating-toil) and [Chapter 6 in *The Site Reliability Workbook*](https://sre.google/workbook/eliminating-toil).
-->

<a id="ref-id2068"></a>
<sup>[9](#ref-id2068-marker)</sup> 关于琐务的深入讨论，见[本书第一版第五章 。](https://sre.google/sre-book/eliminating-toil)和[*网站可靠性工作手册*中第 6 章（第 1 章）。](https://sre.google/workbook/eliminating-toil)。

<!-- English original
---

[← Previous](13-00-Part-IV-Infrastructure-Design.md) · [Contents](00-00-Contents.md) · [Next →](14-Testing.md)
-->
