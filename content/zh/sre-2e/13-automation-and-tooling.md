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

> **机器翻译**：本页机器翻译已经人工审校。 [参与人工审校](https://github.com/YAPDS/sre_guide/issues/24)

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

自动化是 SRE 的核心实践之一。SRE 工程师应当用工程方法改进自己负责的系统，把工作重心放在系统改进上。系统运维中的许多任务，甚至可能是全部，都可以自动化。

<!-- English original
Reasons to automate include:
-->

自动化能带来以下收益。

<!-- English original
**Saving time during<a id="ref-aut_advntgs"></a> normal operations**
-->

**节省<a id="ref-aut_advntgs"></a>日常运维时间**

<!-- English original
The main reason commonly given for automation is to save time. Productivity gurus can point out automatable aspects in practically any aspect of life and work. Any continuously running system comes with maintenance tasks. Daily or weekly tasks are very present to the engineers responsible for performing them, and it’s part of SRE culture to despise repetitive work and consider how to “automate yourself out of your current job.” While these types of tasks are likely the first that come to mind, the frequency or annoyance of a task should not be the sole motivating factor; consider also the three reasons that follow.
-->

人们最常提到的自动化理由是节省时间。擅长提高效率的人几乎能在工作和生活的每个方面找出可以自动化的环节。持续运行的系统总要维护，负责维护的工程师尤其熟悉这些每天或每周重复的任务。SRE 文化鼓励工程师主动消除重复劳动，思考怎样用自动化让自己手上的例行工作不再需要人工处理。这些任务往往最先被想到。判断是否值得做自动化时，除了任务有多频繁、多烦琐，还应考虑下面三项收益。

<!-- English original
**Saving time in emergencies**
-->

**节省紧急处置时间**

<!-- English original
Automation can reduce the time it takes to detect, triage, mitigate, or resolve an incident. While the savings in terms of time might seem small, their business impact can be large. Ensuring that a full outage of a large online shop on Cyber Monday gets mitigated after 5 instead of 15 minutes will likely be more important to the business than cutting an hour from a weekly release qualification process. Some tight SLOs are defendable only through full automation. Automated systems can take action within seconds, whereas human operators typically need many minutes, depending on the complexity of the problem.
-->

自动化可以缩短发现事件、初步研判、止血或彻底解决问题所需的时间。节省的时间看起来或许不多，对业务的影响却可能很大。例如，在「网络星期一」大型网店全面中断时，把完成止血所需的时间从 15 分钟缩短到 5 分钟，通常比在每周的发布验证中省一小时更有价值。有些严格的服务等级目标（SLO）只有靠全自动化才能保障。自动化系统可以在数秒内采取行动，人通常需要数分钟甚至更久，具体取决于问题的复杂程度。

<!-- English original
**Consistency**
-->

**提高一致性**

<!-- English original
Human operators can make mistakes or miss a step, particularly in high-stress situations. Automation improves consistency, making processes more predictable and repeatable while also facilitating monitoring. This consistency is particularly important during incidents, as emergency mitigations often come with elevated privileges and thus increased risk. The stress of dealing with a never-before-seen outage might cause an on-caller to make mistakes, while automation (even if it handles only a subset of the mitigation steps) will stoically move along.
-->

人可能出错或漏掉步骤，在高度紧张时尤其如此。自动化让流程更可预测、可重复，也更容易监控。事件期间的一致性尤其重要，因为紧急止血措施往往需要更高权限，风险也更大。面对从未见过的服务中断，值班人员可能因压力而出错，自动化程序则仍会按顺序执行，即使它只负责部分止血步骤。

<!-- English original
**Scalability**
-->

**扩大规模**

<!-- English original
Once automated, processes can be scaled, either horizontally (e.g., updating 1,000 servers in parallel) or by integrating them into higher-level automation. Eventually, a collection of tools, automation, and opinionated configuration can evolve into a platform, with a central team maintaining capabilities that many downstream teams can use. With a larger user base, the return on investment for automation improves. For example, if automated monitoring of exceptions raised in production systems gains a feature to generate code fixes for common issues, all users of the platform will benefit.
-->

流程实现自动化后，可以水平扩展，例如并行更新 1,000 台服务器，也可以纳入更高层的自动化。工具、自动化流程和体现统一实践的配置可以逐渐发展成共享平台，由中央团队维护各下游团队都能使用的能力。使用者越多，自动化的投资回报就越高。例如，平台已经能自动监控生产系统中的异常，如果再新增针对常见问题生成代码修复的功能，所有平台用户都能受益。

<!-- English original
These reasons should all be <a id="ref-id2016"></a>weighed when considering what to automate. In [“When to Automate and When Not To”](#ref-ch13_when_to_automate_and_when_not_to), we’ll discuss how to decide on concrete projects.
-->

在决定<a id="ref-id2016"></a>哪些工作应自动化时，要综合考虑上述收益。[何时应该自动化，何时不应该](#ref-ch13_when_to_automate_and_when_not_to)一节介绍如何选择具体项目。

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

自动化会不断演进，<a id="ref-aut_lev"></a>演进方向应由实际需求决定。通常会经历以下几个层次。

<!-- English original
**No automation**
-->

**无自动化**

<!-- English original
A proof-of-concept <a id="ref-id2017"></a>application does not require automated database migrations, and it might even be fine to push updates manually. Similarly, for a <a id="ref-id2018"></a>service at the end of its lifecycle, it’s likely not worth investing in automating service-specific processes.
-->

概念验证<a id="ref-id2017"></a>应用不一定需要自动迁移数据库，手工发布更新可能也足够。同样，对即将结束生命周期的<a id="ref-id2018"></a>服务，通常没必要再投入精力为其专用流程开发自动化。

<!-- English original
**Partial automation**
-->

**部分自动化**

<!-- English original
As cases for automation are identified, they will be implemented progressively. Even partial automation can provide significant benefits, and it may be sufficient for infrequent procedures where fully automating the process would be difficult or infeasible. For example, per-customer customizations of a software product for its initial launch might best be partially automated. In this case, it’s reasonable to retain some manual steps, especially if that means shipping to the first clients a day earlier.
-->

团队发现可以自动化的场景后，可以分阶段实施。部分自动化也能带来显著收益。对于执行不频繁、难以或无法完全自动化的流程，做到这一步可能就够了。例如，产品首次上线时，针对各客户的定制可先实现部分自动化，保留一些人工步骤也合理，特别是这样做能提前一天把产品交付给首批客户时。

<!-- English original
There can be a risk of getting stuck at partial automation (see [“Incremental Automation”](#ref-ch13_incremental_automation)), however, which can prevent the key benefits of consistency and scalability.
-->

要留意长期停在部分自动化阶段的风险，详见[渐进式自动化](#ref-ch13_incremental_automation)。停在这一阶段，可能无法获得一致性和可扩展性方面的主要收益。

<!-- English original
**Full automation**
-->

**完全自动化**

<!-- English original
Automating all steps lets you reap all the benefits and move on to either automating at a higher level or scaling the system or SRE engagement with these new capabilities. Full automation is the key to *sublinear scaling*, which <a id="ref-id2019"></a>here means increasing business impact faster than the human effort required.
-->

所有步骤都自动化后，团队就能充分获得这些收益。接下来可以把自动化推进到更高层次，也可以用新增能力扩大系统的规模或拓展 SRE 协作的范围。完全自动化是实现*次线性扩展*的关键。<a id="ref-id2019"></a>这里指业务影响的增长速度快于所需人力投入的增长速度。

<!-- English original
Full automation can take different forms:
-->

完全自动化可以有多种形式。

<!-- English original
**Local automation**
-->

**团队内自动化**

<!-- English original
As a team builds <a id="ref-id2020"></a>automation, it often starts by automating the operational tasks associated with the services it owns. Only that team benefits from this automation.
-->

团队开始建设<a id="ref-id2020"></a>自动化时，往往先处理所负责服务的运维任务。这类自动化通常只有本团队受益。

<!-- English original
**Platform automation**
-->

**平台级自动化**

<!-- English original
Moving <a id="ref-id2021"></a>automation to a shared platform owned by a central team or offered by an external provider removes the maintenance burden from local teams and allows the benefits of automation to scale.
-->

把自动化<a id="ref-id2021"></a>移到中央团队维护的共享平台，或使用外部提供商的平台，就能减轻各团队的维护负担，也能让更多团队受益。

<!-- English original
**Inherent system behavior**
-->

**系统内建行为**

<!-- English original
Some kinds of automation can be made redundant by making them inherent system behavior. For example, a job syncing data between two databases becomes unnecessary if the architecture is changed so that all components access a single source of truth.
-->

有些自动化可以由系统内建机制取代。例如，改变架构，让所有组件都读取同一个权威数据源，就不再需要在两个数据库之间同步数据的作业。

<!-- English original
If time savings are the only consideration, you can use the famous “Is It Worth the Time?” calculator from [*xkcd.com/1205*](https://xkcd.com/1205), shown in [Figure 13-1](#ref-ch13_fig01). In practice, however, SRE teams should also consider the consistency and scalability benefits discussed<a id="ref-id2022"></a> earlier.
-->

如果只考虑能省多少时间，可以使用 [xkcd《值得花这些时间吗？》](https://xkcd.com/1205)中的计算表，见[图 13-1](#ref-ch13_fig01)。实际决策还应纳入前面提到的<a id="ref-id2022"></a>一致性和可扩展性收益。

<!-- English original
<a id="ref-ch13_fig01"></a>
![A comic-style chart calculating the time it is worthwhile to spend automating tasks based on their frequency and duration saved, emphasizing efficient time management.](assets/sre2_1301.png)
-->

<a id="ref-ch13_fig01"></a>
![漫画式计算表，按任务频率及每次能省下的时长，估算最多值得花多少时间实现自动化。](assets/sre2_1301.png)

<!-- English original
**Figure 13-1. The xkcd “Is It Worth the Time?” calculator**
-->

**图 13-1　xkcd《值得花这些时间吗？》计算表**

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

发现<a id="ref-id2023"></a><a id="ref-id2024"></a>可以自动化的流程时，工程师往往很想立即改进，而快速做出一个团队内方案也会带来立竿见影的成就感。久而久之，团队可能积累许多与核心业务逻辑关系不大的团队内工具，只有少数专家熟悉，维护成本也高。<a id="ref-id2025"></a>如果平台级方案的成本仅略高于团队内方案，直接实现长期方案通常回报更高。更多细节见[渐进式自动化](#ref-ch13_incremental_automation)。

<!-- English original
Maintenance costs of local automation can be reduced by generalizing and sharing solutions. Even if only two teams share an automation solution and alternate feature development, the added attention in review and testing, as well as more frequent use, can make the difference between a brittle tool and a robust one.
-->

把团队内的自动化改造成通用方案并与其他团队共享，可以降低维护成本。即便只有两个团队共享，并轮流开发功能，也能让工具获得更多代码审查、测试和实际使用的机会。原本脆弱的工具可能因此变得稳健。

<!-- English original
Larger organizations often establish central teams to develop shared automation and build platforms to make these capabilities available to everyone.
-->

较大的组织往往会设立中央团队，负责开发共享的自动化能力，并通过平台提供给各团队。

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

Google 的 SRE 工程师通常负责<a id="ref-auto_scl_capproex"></a><a id="ref-scl_capproex"></a>所管服务的容量规划和配置，详见[第 15 章](15-capacity-planning.md#ref-ch15)。这包括选择部署地点和确定资源规模。<a id="ref-autlifcyc"></a>自动化的演进通常经过以下四个阶段。

<!-- English original
**1. Internal prototype**
-->

**1. 内部原型**

<!-- English original
Services run in a single location with a hardcoded number of replicas.
-->

服务只在一处运行，副本数量写死在配置中。

<!-- English original
**2. Beta**
-->

**2. 测试版（Beta）**

<!-- English original
Add location redundancy and enable horizontal scaling with automatic sizing.
-->

增加部署地点的冗余，并通过自动确定资源规模来支持水平扩展。

<!-- English original
**3. GA**
-->

**3. 正式可用（GA）**

<!-- English original
Run services in all relevant geographic locations, estimate inorganic growth at launch, preallocate capacity, and shift sizing from replica numbers to customer usage metrics.
-->

在所有相关地理位置运行服务，估算上线额外带来的需求增长，预先分配容量。衡量容量需求时，从按副本数量估算转向依据客户用量指标。

<!-- English original
**4. Mature**
-->

**4. 成熟阶段**

<!-- English original
Continuously optimize and automate placement and sizing to ensure redundancy while minimizing cost.
-->

持续自动优化部署位置和资源规模，在保障冗余的同时尽量降低成本。

<!-- English original
As the requirements for capacity provisioning tooling are shared by many services, automation can benefit from being developed at the platform level.
-->

许多服务对容量配置工具的需求相同，因此适合在平台层开发自动化。

<!-- English original
Google uses two layers of independent <a id="ref-aut_tolsz"></a><a id="ref-tols_szserv"></a><a id="ref-serv_autolsszserv"></a>automation tools for sizing services on its internal platform:

- At short timescales (minutes to hours), resource limits and replica counts are adjusted based on current usage (similar to horizontal and vertical Pod Autoscaling in Kubernetes).
- For longer timescales (days to months), demand forecasts are combined with expected inorganic demand from launches and matched with existing orderable supply to choose locations and propose sizing.
-->

Google 的内部平台用相互独立的两层<a id="ref-aut_tolsz"></a><a id="ref-tols_szserv"></a><a id="ref-serv_autolsszserv"></a>自动化工具为服务配置容量。

- 短期（几分钟到几小时），根据当前用量调整资源限制和副本数量，类似 Kubernetes 中的 Pod 水平和垂直自动伸缩。
- 较长期（几天到几个月），将常规需求预测与预计由上线带来的额外需求合并，再结合现有可订购的资源，选择部署地点并给出容量建议。

<!-- English original
These automation tools are developed centrally and are part of Google’s production platform. As such, service owners can get the benefits with minimal effort, and organizations can apply improvements at scale. Given these opportunities, the lifecycle boils down to:
-->

这些工具由中央团队开发，是 Google 生产平台的一部分。服务负责人只需很少的投入就能使用，组织也能把每项改进推广到许多服务。使用平台能力后，流程可以简化如下。

<!-- English original
**1. Internal prototype**
-->

**1. 内部原型**

<!-- English original
Build on the platform. Don’t consider capacity planning; just use defaults.
-->

直接基于平台构建服务，用默认配置即可，无需专门规划容量。

<!-- English original
**2. Beta**
-->

**2. 测试版（Beta）**

<!-- English original
The defaults are still good enough.
-->

默认配置仍能满足需求。

<!-- English original
**3. GA**
-->

**3. 正式可用（GA）**

<!-- English original
Inorganic growth isn’t modeled in the defaults, but once an estimate for users or requests exists, central tooling can translate it into resource amounts.
-->

默认模型未考虑上线额外带来的需求增长。团队估算出这部分的用户数或请求量后，共享工具就能换算出所需的资源量。

<!-- English original
**4. Mature**
-->

**4. 成熟阶段**

<!-- English original
Small to medium services can run on the defaults and rely on fully automated capacity planning. Large services will often tune their configuration to explicitly balance cost against latency or availability, adjust the speed of resizes, and validate changes. They will also integrate closely with long-term resource planning and<a id="ref-id2026"></a> ordering.
-->

中小型服务可沿用默认配置，由系统全自动规划容量。大型服务通常会主动调整配置，在成本与延迟或可用性之间做取舍，并控制扩缩容速度、验证变更。大型服务也会与长期资源规划和<a id="ref-id2026"></a>采购紧密配合。

<!-- English original
In developing these <a id="ref-id2027"></a><a id="ref-id2028"></a><a id="ref-id2029"></a>tools, it’s critical to choose the right abstraction layer. For automation to be generally useful, it needs to be abstract enough to reduce the complexity a human sees but still allow all necessary modifications. Most users won’t need to tune the demand time-series forecast, but they might want to choose whether to plan for mean, 90%, or peak loads, depending on the service characteristics. Similarly, most users won’t care which location is selected, but they might need to configure location flexibility and colocation requirements with dependencies.
-->

开发这些<a id="ref-id2027"></a><a id="ref-id2028"></a><a id="ref-id2029"></a>工具时，选对抽象层很重要。通用自动化应隐藏用户无需面对的复杂性，也要允许用户做必要的调整。大多数用户无需调整需求的时间序列预测模型，但可以根据服务特点，选择按平均负载、第 90 百分位负载或峰值负载规划。多数用户也不关心系统选择哪个地点，但可能需要指定地点选择的灵活程度，以及是否必须与依赖服务部署在同一地点。

<!-- English original
The central automation of capacity planning ensures all of the benefits we discussed earlier:
-->

集中实现容量规划，可以带来前面提到的各项收益。

<!-- English original
**Saving time during normal operations**
-->

**节省日常运维时间**

<!-- English original
Teams responsible for small and medium-sized services don’t have to think about capacity planning. They might get notifications or requests to verify changes, but they don’t have to decide which redundancy level to use or how to correctly forecast their demand. Even for large services, most relevant features exist and the team’s focus can be on configuration rather than writing automation.
-->

负责中小型服务的团队无需自行做容量规划。他们可能收到通知或变更验证请求，但不必选择冗余级别，也不用自己预测需求。即使是大型服务，平台通常也已具备大部分所需功能，团队可以把精力放在调整配置上。

<!-- English original
**Saving time in emergencies**
-->

**节省紧急处置时间**

<!-- English original
At scale, rare cases become common, so tools for emergency capacity changes are available and integrated with continuous capacity planning.
-->

规模足够大时，罕见情况也会经常出现。因此，平台提供紧急容量调整工具，并把它纳入持续容量规划流程。

<!-- English original
**Consistency**
-->

**提高一致性**

<!-- English original
Automated capacity planning does not overlook locations or misinterpret graphs. Forecasts about resource consumption rely on consistent and predictable automation. Simulations and A/B tests become reliable predictions when they are built on top of consistent platform-level automation instead of changes to manual processes.
-->

自动容量规划能避免漏掉部署地点或误读图表。预测资源用量，需要一致且可预测的自动化流程。基于统一的平台级自动化开展模拟和 A/B 测试，所得结果才更能反映实际情况。临时改动人工流程所得的结果则很难用来预测。

<!-- English original
**Scalability**
-->

**扩大规模**

<!-- English original
Capacity planning at the platform level makes this automation available to all services. At scale, more features are worth implementing, from supporting new resource types to modeling dependencies between <a id="ref-id2030"></a><a id="ref-id2031"></a>compute and storage or automating moves between locations.
-->

平台级容量规划让所有服务都能使用自动化。规模越大，就越值得开发更多功能，例如支持新的资源类型，为<a id="ref-id2030"></a><a id="ref-id2031"></a>计算与存储的依赖关系建模，或者让服务自动在部署地点之间迁移。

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

值班人员响应事件时，<a id="ref-auto_scl_incman"></a><a id="ref-scl_capincmanex"></a><a id="ref-incmanlifec"></a>要管理事件生命周期的各个阶段，见[图 13-2](#ref-ch13_fig02)。按流程处理，可以把经验转化为系统改进，实质性地降低<a id="ref-id2032"></a>同类事件再次发生的概率。

<!-- English original
<a id="ref-ch13_fig02"></a>
![Diagram illustrating the incident lifecycle stages: Detect, Triage, Mitigate, Resolve, Learn, and Remediate, emphasizing the feedback loop for system improvement.](assets/sre2_1302.png)
-->

<a id="ref-ch13_fig02"></a>
![事件生命周期包括检测、研判、止血、解决、学习和整改，形成改进系统的反馈回路。](assets/sre2_1302.png)

<!-- English original
**Figure 13-2. The incident learning feedback loop**
-->

**图 13-2　从事件中学习的反馈回路**

<!-- English original
Over the past decade, this experience has evolved for <a id="ref-id2033"></a><a id="ref-id2034"></a><a id="ref-id2035"></a>on-callers at Google: we’ve transitioned from using multiple focused tools to using a common Incident Response Management (IRM) platform.
-->

过去十年里，Google 值班人员的<a id="ref-id2033"></a><a id="ref-id2034"></a><a id="ref-id2035"></a>工作方式发生了变化。我们最初使用多个面向特定任务的工具，现在统一使用事件响应管理（IRM）平台。

<!-- English original
Our IRM platform supports the entire incident lifecycle, making it easier to automate more on-caller journeys with greater awareness of the state of incidents across the company. On-callers benefit from the platform’s guidance during stressful situations—they have to rely less on remembering training nuances, while automation helps simplify their actions. As a result, it’s easier to follow Google’s incident management processes (see [Chapter 10](10-Incident-Management-and-On-Call.md#ref-ch10)). Although effective human response remains a crucial skill, automation assists an on-caller focus by increasing repeatability, expediting processes, ensuring consistency, and improving visibility for stakeholders and customers across the organization.
-->

IRM 平台覆盖事件的整个生命周期。借助这个平台，我们能更全面地掌握全公司的事件状态，也更容易将值班流程中的更多环节自动化。紧张时，值班人员可以按平台指引行动，少依赖对培训细节的记忆。自动化也简化了操作。因此，团队更容易遵循 Google 的事件管理流程，详见[第 10 章](10-incident-management-and-on-call.md#ref-ch10)。有效的人工响应仍然是一项重要技能。自动化让流程可重复执行，处理更快、更一致，让值班人员能专注于眼前的事件，也让利益相关方和客户更清楚地了解进展。

<!-- English original
The following examples illustrate how platform support for extensibility enables automation integrated into incident management journeys:
-->

下面的例子说明，可扩展的平台怎样把自动化纳入事件管理流程。

<!-- English original
**Automating impact analysis and contextual insights**
-->

**自动分析影响并补充背景信息**

<!-- English original
Alerts are enriched with correlating signals from all observability sources to flag customer impact, highlight anomalous patterns, and correlate related incidents in system dependencies based on the production knowledge graphs (see [“Observability and Monitoring”](19-SRE-at-the-Tipping-Point.md#ref-ch19_observability_and_monitoring)). This data-driven awareness of the real-time situation, paired with relevant historical context, accelerates triage and reduces the time to effective mitigation.
-->

系统汇集来自各个可观测性数据源的相关信号，为告警补充信息，指出事件对客户的影响，突出异常模式，并根据生产环境知识图谱关联依赖系统中的事件。详见[可观测性与监控](19-sre-at-the-tipping-point.md#ref-ch19_observability_and_monitoring)。把实时数据与有关的历史背景结合起来，可以加快初步研判，更早实现有效止血。

<!-- English original
**Facilitating action**
-->

**协助采取行动**

<!-- English original
To enable effective response to incidents spanning multiple systems or requiring expertise from multiple teams, automation can auto-assign incident roles to assemble the core response team. Automation can also establish dedicated coordination artifacts (shared docs) and communication channels aligned with team and organizational best practices. Additionally, based on the nature of the alert, automation can suggest and trigger appropriate *automatic mitigation* actions (e.g., roll back, shift traffic), thus minimizing time to mitigation (see [“From Investigation to Automatic Mitigation”](09-Observability-and-Monitoring.md#ref-ch09_from_investigation_to_automatic_mitigation)).
-->

如果事件涉及多个系统或需要多个团队的专业知识，自动化可以分派事件角色，组建核心响应团队。它还可以按照团队和组织的最佳实践，自动建立用于协调的共享文档和沟通渠道。系统也可根据告警的性质，建议并触发适当的*自动止血措施*以缩短止血时间，例如回滚或切换流量。详见[从排查到自动止血](09-observability-and-monitoring.md#ref-ch09_from_investigation_to_automatic_mitigation)。

<!-- English original
**Streamlining communications**
-->

**简化沟通**

<!-- English original
Automation supports status updates to leadership, support teams, and other stakeholders to ensure broad, consistent, and timely awareness of the incident’s impact and progress with fewer interruptions for the response team. Customer impact assessment automation aids [emerging incident](https://oreil.ly/_Cb1y) detection to accelerate customer communications.
-->

自动化可以向管理层、支持团队和其他利益相关方发送状态更新，让各方及时收到一致的影响与进展信息，并减少对响应团队的打断。自动评估客户影响还能帮助发现[正在形成的事件](https://oreil.ly/_Cb1y)，以便更快通知客户。

<!-- English original
**Enhancing learning**
-->

**促进复盘和学习**

<!-- English original
Automation captures key events—such as impact declarations, mitigation actions, and responder notes—during incidents to autopopulate the postmortem and guide the learning process. This aids postmortem authors in quickly moving beyond documenting what happened to analyzing and understanding the broader sociotechnical system (see [“Evolving the Learning from Incident Practices”](11-Learning-from-Incidents.md#ref-ch11_evolving_the_learning_from_incident_practices)). That way, on-callers can more quickly identify contributing causes and create effective action items that convert lessons learned into concrete preventative measures and system improvements.
-->

自动化可以在事件期间记录影响声明、止血措施和响应人员备注等关键事项，自动填入事后复盘，并为后续分析提供线索。复盘撰写者可以很快从记录经过转入分析，了解事件所在的更广泛的社会技术系统。详见[从事件中学习的实践如何演进](11-learning-from-incidents.md#ref-ch11_evolving_the_learning_from_incident_practices)。这样，值班人员就能更快识别促成事件的因素，制定有效的行动项，把教训转化为具体的预防措施和系统改进。

<!-- English original
Each of these examples of targeted automation brings direct value to on-callers within their current focus without requiring additional context switching. Requirements and applications for your team may lead to automation showing up differently for you, just as it varies across teams at Google.
-->

这些针对性的自动化都能在当前工作流程中帮助值班人员，无需额外切换上下文。不同团队的需求和应用不一样，自动化的具体形式也会不同。Google 各团队也是如此。

<!-- English original
By automating aspects of incident response, IRM fundamentally alters our work and our workflows and reduces the time spent on rote analysis, comms, and process. As a result, we’re able to focus on areas where human judgment, knowledge, and <a id="ref-id2036"></a><a id="ref-id2037"></a><a id="ref-id2038"></a>collaboration are key.
-->

IRM 通过自动化事件响应的部分环节，改变了我们的工作内容和流程，减少了用于机械分析、例行沟通和流程操作的时间。这样，我们就能专注于真正需要<a id="ref-id2036"></a><a id="ref-id2037"></a><a id="ref-id2038"></a>判断、专业知识和协作的工作。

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

上一节<a id="ref-auto_pitf"></a>介绍了自动化的收益。要做出完整判断，还要考虑它的陷阱。SRE 工程师往往下意识地想把一切都自动化，但需要有一定的章法来选择合适的任务。缺少约束的自动化会引入风险、掩盖深层问题，最后可能让总工作量增加。本节给出一个框架，帮助团队做出审慎、有效的决策。

> <a id="ref-ch13_lessons_from_the_ironies_of_automaton_by_lisanne_bainbridge"></a>
>
> **自动化的反讽**
>
> Lisanne Bainbridge 的<a id="ref-id2039"></a>论文《Ironies of Automation》<sup><a id="ref-id2040-marker"></a>[1](#ref-id2040)</sup>有助于理解自动化如何影响组织与系统。这项开创性研究考察了工业流程自动化给原先负责这些工作的人员带来的影响。
>
> Bainbridge 发现，自动化消除原有工作时，会催生此前不存在的新工作，尤其是监控自动化系统，以及它出问题时的修复工作。这些新工作往往比原任务更难。
>
> 自动化会导致长期不使用已掌握的技能，人长期不用某项技能，熟练程度可能下降，这会让故障排查和事件响应更加棘手。
>
> 因此，自动化有时会增加新的工作、使已掌握的技能退化，也要求组织培训或招聘具备更专业、能够处理故障和异常的人员。决定是否进行自动化时，就需要把这些后果纳入考虑。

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

大部分运维任务都能自动化，但需要留意可能的代价。开展项目之前，先看看下面这些常见陷阱。

<!-- English original
**Dangerous automation**
-->

**缺少安全控制的自动化**

<!-- English original
Automating systems that control mission-critical functions without robust safety controls is a recipe for disaster. Bugs, flawed configurations, or unexpected data can trigger catastrophic failures that a human operator might have prevented. The more powerful the automation, the more sophisticated its safety mechanisms must be. These may include rate limiting, enforceable scope limits, “do no harm” checks, and circuit breakers that halt automation and escalate to a human when predefined safety thresholds are breached. For more on holistically analyzing a system to identify dangerous automation (among other issues), see [Chapter 12](12-Safety-Engineering-for-SRE-with-STPA-and-CAST.md#ref-ch12).
-->

如果系统控制关键业务，却在缺少可靠安全措施时对它执行自动化操作，就可能酿成严重故障。缺陷、错误配置或意外数据都可能触发原本可由操作人员阻止的问题。自动化能力越强，所需的安全机制也越严密。例如，可以设置操作速率限制、可强制执行的作用范围限制和防止扩大损害的检查，也可以设置熔断机制，在操作超出预设安全阈值时停止自动化，交由人工处理。如何从整体上分析系统并识别危险自动化，参见[第 12 章](12-safety-engineering-for-sre-with-stpa-and-cast.md#ref-ch12)。

<!-- English original
**Deskilling operators**
-->

**操作人员的技能退化**

<!-- English original
Automation is almost never complete, and automation that is complex but incomplete creates a paradox. It may handle 99% of cases, meaning human operators rarely need to intervene. However, when that rare edge case occurs, operators may have lost the skills and situational awareness required to intervene effectively. This phenomenon, described in the sidebar [“The Ironies of Automation”](#ref-ch13_lessons_from_the_ironies_of_automaton_by_lisanne_bainbridge), is a critical human factors consideration—the less a human does, the less they may be capable of doing when needed most.
-->

自动化几乎总有覆盖不到的情形。复杂却不完整的自动化可能处理 99% 的情形，使人员很少需要介入。遇到那极少数边缘情况时，他们却可能已失去有效处置所需的技能和态势感知能力。这是[自动化的反讽](#ref-ch13_lessons_from_the_ironies_of_automaton_by_lisanne_bainbridge)介绍的一项重要人为因素。人平时做得越少，在最需要他们时就可能越难接手。

<!-- English original
**Automation surprise**
-->

**自动化行为超出预期**

<!-- English original
Automated systems do not always do what the operator expects them to do. Therefore, automation does not eliminate human work—rather, it shifts humans from an active role to a supervisory role. Without sufficient observability, automation can surprise the operator with its behavior and make resolving issues extremely difficult.
-->

自动化系统有时会做出操作人员意料之外的行为。人的工作随之从直接执行转向监督。可观测性不足时，操作人员很难弄清系统做了什么、为何会做出意料之外的操作，问题也就极难解决。

<!-- English original
**Automating over a broken foundation**
-->

**用自动化掩盖系统缺陷**

<!-- English original
Using automation as a bandage for a fundamentally broken system is a common trap. It can extend the lifespan of a flawed architecture by making it *seem* sustainable. While the automation may reduce operator toil, the system’s underlying limitations will eventually block larger business objectives, and the investment in automation will be lost when the system is inevitably replaced.
-->

用自动化给根基有问题的系统打补丁，是一个常见陷阱。它可能延长有缺陷架构的寿命，使架构*看起来*还能持续运行。虽然能减少操作人员的琐碎事务，但系统的固有限制终将妨碍更大的业务目标。等系统被换掉，自动化投入也会随之失去价值。

<!-- English original
**Automating a moving target**
-->

**对频繁变化的流程做自动化**

<!-- English original
Automation delivers value over time. Automating a system with a short lifespan will likely yield a poor return on investment, as will automating a system with low process stability (i.e., one whose implementation or surrounding processes change frequently). The initial engineering cost and the ongoing maintenance required to keep the automation in sync with system changes can easily overwhelm the time saved. Furthermore, this constant change makes the automation brittle, increasing the risk that it will fail unexpectedly—often at the worst possible time.
-->

自动化需要时间才能收回投入。如果系统剩余寿命很短，或者实现与周边流程经常改变，投资回报通常不高。初期开发成本，加上长期跟进系统变更的维护成本，很容易超过节省的时间。不断追赶变化也会让自动化变得脆弱，增加意外失败的概率，甚至在最需要它时失效。

<!-- English original
**Automating ambiguity**
-->

**自动处理含糊不清的判断**

<!-- English original
In general, automation excels at deterministic tasks. It fails when it must interpret ambiguous signals or make decisions that require nuanced human judgment. As discussed in [Chapter 21](21-How-AI-Supports-SRE.md#ref-ch21), AI is continually pushing the boundary of how much ambiguity automation can handle, but recognizing the limits of the current state of the art is critical. Attempting to automate tasks beyond those limits will result in mistakes, with the toil required to correct them outweighing what was saved by the automation itself. This pitfall is deeply intertwined with the “ironies of automation” discussed in the earlier sidebar, as intervening in a misbehaving automated system is often more complex than performing <a id="ref-id2041"></a>the original manual task.
-->

自动化通常擅长确定性的任务。如果需要解读含义不明确的信号，或作出必须由人仔细权衡的决定，自动化往往会失效。如[第 21 章](21-how-ai-supports-sre.md#ref-ch21)所述，AI 处理这类问题的能力在不断增强，但仍应看清现有技术的能力边界。强行将超出技术能力范围的任务自动化会引入错误，纠正这些错误产生的琐碎事务会超过自动化省下的工作。这也和前面所说的「自动化的反讽」密切相关：纠正行为异常的自动化系统，往往比<a id="ref-id2041"></a>手动完成原来的任务更复杂。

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

决定<a id="ref-autom_frmwrkdec"></a>何时应该自动化，需要综合权衡。如果只计算能节省多少时间（见[图 13-1](#ref-ch13_fig01)），得到的判断并不完整。下面的框架结合定量分析和定性评估。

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

自动化决策首先要分析成本和收益。虽然大多数输入需要估算，下面的公式仍可作为明确的起点。

<!-- English original
$$
\text{Costs} = \text{cost}_{\text{initial}} + \text{cost}_{\text{ongoing}} \times \text{system lifespan}
$$
-->

$$
\text{Costs} = \text{cost}_\mathit{initial} + \text{cost}_\mathit{ongoing} \times \text{system lifespan}
$$

<!-- English original
$$
\text{Savings} = \text{time}_{\text{task}} \times \text{frequency} \times \text{system lifespan}
$$
-->

$$
\text{Savings} = \text{time}_\mathit{task} \times \text{frequency} \times \text{system lifespan}
$$

<!-- English original
While savings exceeding costs is a great initial indicator for the viability of a project, engineers tend to underestimate both initial and ongoing costs—especially the effort needed to adapt automation to evolving systems—so you must take care when performing this estimation. Furthermore, a positive return on investment is not a green light; it is simply an input into the final decision-making process. Not only must you evaluate the nonquantifiables, as described in the next section, but you also must always weigh an automation project against other potential automation projects to ensure the team is tackling the highest-impact work first.
-->

收益超过成本，是项目可能可行的初步信号。工程师往往会低估初始成本和持续成本，尤其容易低估系统变化后改造自动化所需的工作量，因此估算时要格外谨慎。投资回报为正也只是决策依据之一。除了评估下一节所述的难以量化的因素，还要把这个项目与其他候选项目放在一起比较，确保团队优先投入影响最大的工作。

<!-- English original
<a id="sec-9"></a>
-->

<a id="sec-9"></a>

<!-- English original
#### Nonquantifiables
-->

#### 难以量化的因素

<!-- English original
A purely quantitative analysis is rarely sufficient. Sound judgment is required to weigh factors that are difficult to model financially, such as:
-->

仅靠定量分析通常不够。以下因素很难折算成财务指标，需要结合实际情况判断。

<!-- English original
**Strategic value (speed and consistency)**
-->

**战略价值（速度和一致性）**

<!-- English original
Sometimes, automation that shows a net-negative return on paper is strategically essential. Consider applying security patches to a large fleet. The financial risk of a data breach from a slow or inconsistent rollout is immense, though difficult to quantify precisely. In these cases, speed and consistency are features in themselves, and automation is the only viable way to achieve them at scale.
-->

有些自动化项目账面上得不偿失，却有不可忽视的战略价值。以给大批设备打安全补丁为例，补丁发布太慢或覆盖不一致，都可能导致数据泄露，造成难以准确估算的巨大损失。这时，速度和一致性本身就有价值，而自动化是大规模实现这两点的唯一可行方式。

<!-- English original
**Hidden costs (risk mitigation)**
-->

**隐性成本（风险控制）**

<!-- English original
When considering automation, you must also price in the cost of mitigating its risks. A powerful system needs robust safety system mechanisms. The cost of designing, building, and maintaining these safeguards is a critical—and often overlooked—part of the total investment.
-->

评估自动化时，也要把降低自动化风险所需的开销算进去。自动化系统的能力越强，越需要可靠的安全机制。设计、构建和维护这些机制，是总投入中不可忽视、却容易漏算的一部分。

<!-- English original
**The ambiguity factor**
-->

**信号是否明确**

<!-- English original
If the automation relies on ambiguous signals, the quantitative model is likely flawed. You will overestimate the frequency with which the automation succeeds (and thus saves time) and underestimate the ongoing maintenance costs of handling its mistakes.<sup><a id="ref-id2042-marker"></a>[2](#ref-id2042)</sup>
-->

如果自动化依赖含义不明确的信号，定量模型就可能失准。你可能高估自动化成功的频率及其节省的时间，同时低估处理误判所需的持续维护成本。<sup><a id="ref-id2042-marker"></a>[2](#ref-id2042)</sup>

<!-- English original
**The annoyance factor**
-->

**对人的干扰**

<!-- English original
A purely quantitative analysis might miss the human cost of certain types of toil (for more on toil, see [“Toil”](#ref-ch13_toil) and [“When to Toil and When Not To”](#ref-ch13_toil_when_to_and_when_not_to)). A task that takes only five minutes but frequently wakes an on-caller in the middle of the night or causes continual context switching during the day has a disproportionately negative impact on morale, focus, and team health. Automating such tasks can provide significant relief, even if the total time saved seems small on paper.
-->

仅做定量分析，容易忽略某些琐碎事务给人带来的负担。关于琐碎事务，参见[“琐碎事务”](#ref-ch13_toil)和[“何时该做琐碎事务，何时不该做”](#ref-ch13_toil_when_to_and_when_not_to)。一项任务哪怕只需五分钟，如果经常在半夜叫醒值班人员，或者让人白天频繁切换任务，对团队士气、专注力和健康的影响就会远大于任务耗时所显示的负担。即使账面上节省的时间很少，将这类任务自动化也能显著减轻负担。

<!-- English original
For more on evaluating<a id="ref-id2043"></a> the benefits of reliability and the factors that contribute to it, see [Chapter 2](02-The-Value-of-Reliability.md#ref-ch02).
-->

关于如何评估可靠性的<a id="ref-id2043"></a>收益及其影响因素，参见[第 2 章](02-the-value-of-reliability.md#ref-ch02)。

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

综合考虑可量化和难以量化的因素，需要经验和判断。下面用几个实际案例说明。

<!-- English original
<a id="sec-11"></a>
-->

<a id="sec-11"></a>

<!-- English original
#### Automated hardware fault mitigation
-->

#### 硬件故障的自动止血

<!-- English original
Automating <a id="ref-id2044"></a><a id="ref-id2045"></a><a id="ref-id2046"></a>network hardware fault mitigation demonstrates a blend of quantifiable and nonquantifiable analysis. In theory, human operators could react to alerts and apply configuration changes to route traffic around faulty components on the fly. On a small network, this might be feasible.
-->

<a id="ref-id2044"></a><a id="ref-id2045"></a><a id="ref-id2046"></a>将网络硬件故障的止血措施自动化，就需要同时考虑可量化和难以量化的因素。理论上，运维人员可以在收到告警后立即修改配置，让流量绕过故障组件。网络规模较小时，这种做法或许可行。

<!-- English original
The quantifiable savings of automation are clear (reduced operator time, avoidance of SLA credits). However, the dominant factors are nonquantifiable. First is speed. Every moment a fault goes unmitigated, customers may experience degraded performance or a complete outage, leading to lost revenue (partially quantifiable) and reputational damage (nonquantifiable). For Google’s services, the business case was overwhelmingly positive.
-->

自动化能明确节省运维人员的时间，也能避免因未达到服务等级协议（SLA）而向客户赔付。不过，真正左右决策的是难以量化的因素，首当其冲的是响应速度。只要还没完成止血，客户就可能遇到性能下降，甚至服务完全中断。由此造成的营收损失可以部分量化，声誉损失则很难衡量。对 Google 的服务而言，这项自动化的商业价值十分明确。

<!-- English original
However, automation <a id="ref-id2047"></a>introduces its own significant risk: a faulty signal (e.g., a detection bug alerting on all hardware in the fleet) could cause the automation to route traffic away from healthy infrastructure. At scale, the automation could trigger an outage far larger than the one it was designed to prevent. Consequently, in our case a core part of the project was a sophisticated safety system that stops the automation and alerts a human if its actions exceed predefined safety thresholds (e.g., “do not drain more than X% of capacity in a region”). Over time, the number of overlapping checks has grown, making it difficult to reason about what operations will be permitted, and the system often unnecessarily prevents capacity from being repaired. Maintaining and debugging the checks represents a huge, ongoing cost that likely would have been overlooked in a superficial analysis.
-->

<a id="ref-id2047"></a>自动化本身也会带来重大风险。例如，故障检测程序出错，把整批设备都判定为有问题，自动化就可能把流量从正常的基础设施上移走。规模一大，自动化引发的中断可能比它原本要防止的故障严重得多。因此，我们把一套复杂的安全机制作为项目的核心。一旦操作超出预设的安全阈值，例如从某个区域撤下的容量将超过该区域总容量的 X%，系统就停止自动化并通知人员介入。久而久之，相互重叠的检查越来越多，很难判断系统会允许哪些操作。这套机制还常常误拦本可恢复容量的操作。维护和排查这些检查规则是一笔巨大的持续开销，粗略的分析很可能漏掉它。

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

<a id="ref-id2048"></a><a id="ref-id2049"></a>过去十年，Google 一直在推动将系统拆分成可独立部署的区域副本，以限制软件和配置发布的影响范围。最初的部署自动化十分灵活，但各团队必须自行拼装脚本才能按区域部署。由于初始投入和持续维护成本都很高，只有负责风险最高的服务的团队才有足够理由投入。对其他数百项服务来说，按区域部署的成本实在太高。

<!-- English original
At the same time Google was pushing for much higher levels of reliability, a new, more opinionated framework for production deployments, which grew out of a grassroots effort, was gaining traction. This framework was <a id="ref-id2050"></a>called *Production on Demand* (Pod). The convergence of identifying the need for greater levels of automation and consistency across services and the availability of Pod led to transformational changes in how services are deployed at Google.
-->

Google 努力提高可靠性的同时，一套由基层团队自发开发、对生产部署流程有更明确约定的新框架也在逐渐普及。这套框架叫作 <a id="ref-id2050"></a>*Production on Demand*（Pod）。各项服务需要更高程度的自动化和一致性，而 Pod 恰好提供了实现途径。这两方面共同推动了 Google 部署方式的根本转变。

<!-- English original
Standardizing deployment automation on a single platform enables that single platform to universally provide and maintain drop-in regionalization capabilities. Although this standardization push was costly for existing services, it was pursued as a strategic initiative. The goal of standardization wasn’t just to reduce toil; it was to *change the cost-benefit analysis for every service at Google*. By dramatically lowering the cost of regionalization, standardizing on Pod made it feasible for hundreds of low- and medium-risk services to adopt a more reliable posture. The aggregate reduction in reliability risk across the entire company was substantial, providing a clear strategic justification that transcended any single team’s budget.
-->

统一使用一个平台来自动化部署后，平台就能为所有服务提供并维护开箱即用的区域化部署能力。虽然现有服务迁移到统一平台的成本不低，Google 仍将这项工作作为战略举措推进。统一部署的目标除了减少琐碎事务，还包括*改变 Google 每项服务采用区域化部署的成本收益关系*。采用 Pod 大幅降低了区域化部署的成本，让数百项中低风险服务也能采用更可靠的部署方式。这显著降低了整个公司的可靠性风险，这为推行统一部署提供了明确的战略依据，不能以单个团队的投入衡量，而是需要从公司整体的角度来衡量这笔投入。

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

<a id="ref-id2051"></a><a id="ref-id2052"></a>一种常见的反模式是用自动化掩盖系统层面的问题，迟迟不去修复根本问题。例如，某项服务存在已知的内存泄漏。随着内存占用攀升，服务性能不断下降，直到进程崩溃。一种处理方式是设置自动化，让服务在内存占用超过指定阈值时主动重启。

<!-- English original
This approach must be evaluated carefully. If the memory leak is rare and the cost to fix it is high (e.g., requiring months of engineering time), this automation might be a pragmatic, cost-effective solution. However, it becomes a dangerous antipattern when it masks frequent or escalating problems. If the leak requires restarts significantly more frequently than the normal rollout cadence—for example, if the restarts move from daily to hourly—the automation is simply creating technical debt and hiding the urgency of fixing the fundamental problem. The strategic approach is always to fix the underlying causes, but the tactical decision depends on the cost-benefit analysis.
-->

这种做法需要仔细权衡。如果内存泄漏很少发生，修复成本又很高，例如需要投入数月的工程时间，自动重启可能是务实而划算的办法。一旦问题频繁发生或不断恶化，它就会成为危险的反模式。如果因为泄漏需要重启的频率远超正常发布节奏，例如从每天一次增加到每小时一次，自动化重启只会累积技术债务，掩盖修复根本问题的迫切性。从长远看，应当解决根因。眼下如何处理，则取决于成本收益分析。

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

人们有时把<a id="ref-aut_incimp_bene"></a>自动化视为提高效率、减少琐碎事务的最终答案。把一切同时自动化往往事与愿违。分阶段推进更有效，既能简化流程，也能建立信任、改进设计，并培养持续改进的习惯。这套做法可以概括成“先看一遍，亲手做一遍，再自动化”。先观察人工流程，然后亲自执行，最后逐步把它变成全自动流程。

<!-- English original
<a id="sec-15"></a>
-->

<a id="sec-15"></a>

<!-- English original
### From Toil to Automation: A Practical Framework
-->

### 从琐碎事务到自动化：实用框架

<!-- English original
A foundational step in this journey is the establishment of a structured review process. A regular production meeting (see the sidebar [“Production Meetings”](06-Organizational-Structures-for-SRE.md#ref-ch06_production_meetings)), where teams analyze recurring issues like bugs, pages, and other forms of toil, can provide a crucial feedback loop. By reviewing the pages and interrupts from the previous period (e.g., week, month, or quarter), teams can systematically identify the manual, repetitive tasks and pinpoint prime candidates for automation. This practice ensures that automation efforts are focused on the most significant pain points, rather than on trivial tasks. It’s also an opportunity to do some data collection that ensures you are accurately identifying the most impactful opportunities for improvement from among those tasks. Engineering availability is limited, so careful prioritization (as described in the next section) is vital.
-->

第一步是建立一套固定的回顾流程。在定期召开的生产会议上，团队可以分析反复出现的缺陷、值班告警及其他琐碎事务，形成反馈闭环。参见[“生产会议”](06-organizational-structures-for-sre.md#ref-ch06_production_meetings)。回顾过去一周、一个月或一个季度的值班告警，以及其他打断正常工作的事项，可以系统地找出哪些任务需要反复手动执行，进而筛选出最值得自动化的任务。这样既能把精力集中在最棘手的问题上，也能收集数据，确认哪些改进真正能带来最大的收益。工程人力有限，因此必须仔细排序，具体做法见下一节。

<!-- English original
Once a candidate task is prioritized for improvement, the automation process begins. The first step is to perform the task manually. This initial phase can be an important learning experience, helping engineers gain a deep understanding of its nuances, edge cases, and failure modes. This “see one, do one” stage lays the groundwork for a robust solution. Hands-on knowledge then translates into scripting, where the manual steps are codified into a series of commands. Initially, these scripts might be rough and require manual review or a person to trigger the final action. Over time, they evolve into more sophisticated, integrated solutions, culminating in a fully automated process.
-->

确定优先改进哪项任务后，就可以着手自动化了。第一步是亲手完成这项任务。这个过程能帮助工程师理解具体操作、边界情况和故障模式，为可靠的自动化打下基础。掌握实际操作后，再用脚本将手动步骤串成一系列命令。初期的脚本可能还比较粗糙，需要人工审核，或者由人触发最后一步。之后再逐步完善、集成进解决方案中，最终实现端到端自动化。

<!-- English original
There can be some resistance to testing some of these scenarios. For instance, if the goal is to drain a region in the event of a certain failure, people may not want to actually drain the region as a test of the automation—they rightfully worry about creating an outage as they work to address the automated mitigation for an outage. Another version of this apprehension shows up during DiRT testing (discussed in more depth in [Chapter 33 of the SRE Book](https://sre.google/sre-book/lessons-learned)) when people choose modest, safe targets for their disaster testing because they don’t want to create an actual disaster. This route exchanges a short-term maybe-win for a long-term loss. The automation, and the people involved, need to be able to handle the mitigation (say, draining a region) confidently and consistently, and it’s important to gain this experience outside of a crisis. Do the necessary work to ensure that the test is as safe as possible, but don’t avoid running it because you’re worried about the outcome.
-->

有些测试可能遇到阻力。例如，某类故障发生时，自动化应当把流量从一个区域全部移走。要验证自动化是否有效，就得测试它能否真的把流量迁出整个区域。人们担心测试本身会引发服务中断，这种担心合理的，而这套自动化本来就是用来在服务中断时止血的。灾难韧性测试（DiRT）也有类似情况，参与者怕引发真正的灾难，可能只选风险较小、挑战有限的测试目标。参见[《SRE》第一版第 33 章](https://sre.google/sre-book/lessons-learned)。这种做法或许能降低眼下的风险，却会损害长期应对能力。自动化系统和参与人员都要能够有把握、稳定地执行止血措施，例如将流量迁出一个区域。这种经验应当在危机发生前积累。不能因为害怕出问题就不执行测试，尽最大的能力保障测试安全才有意义。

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

给一批自动化项目排序时，人们通常先找投资回报率最高的项目，或者瞄准最大的瓶颈。这个思路有道理，却往往把最大、最复杂的项目排在前面。如果团队已被日常运维占满，就可能迟迟腾不出时间完成大项目，收益也随之推迟。

<!-- English original
An alternative strategy, often more effective at getting buy-in for automation work, is to gain traction by instead taking a fastest-first approach. Start by tackling quick wins to demonstrate value. Prioritize the automation projects that can be completed the fastest, even if their individual ROI is smaller. This approach delivers immediate value and, more importantly, buys back engineering time. This recovered time can be reinvested into the next automation project, creating an “automation snowball”—a positive feedback loop where capacity gains accelerate over time.
-->

还有一种方式更容易为自动化工作争取支持，即先做最快能完成的项目。即使单个项目的投资回报率低一些，能快速见效也能证明自动化的价值，更重要的是能腾出工程时间。把省下来的时间投入下一个项目，就能形成“自动化的滚雪球效应”。团队越有余力，就越能继续做自动化，从而进一步腾出时间。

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

渐进式自动化能让团队先解决小而可控的问题，更早获得收益。每一次小规模的成功都能推动后续工作，降低大项目达不到目标的风险，也能让最终方案始终贴合实际问题。团队在人工操作、编写脚本和改进方案的过程中，可以逐步验证假设，及时调整，让设计充分考虑真实环境的复杂性。

<!-- English original
Perhaps most importantly, gradually introducing automation builds trust and adoption. People are naturally wary of new systems, especially those that take over critical tasks. By gradually introducing automation and proving its reliability at every step, teams can win over skeptics and build confidence. The ultimate goal is to have the automation be so reliable that it becomes the default, trusted method for the task.
-->

更重要的是，逐步引入自动化能建立信任，促进采用。人们对接手关键任务的新系统自然会保持谨慎。循序渐进地引入自动化，在每个阶段证明它可靠，团队才能逐渐赢得信任。最终，自动化应当可靠到成为一项任务的可信任的默认做法。

<!-- English original
At Google, the benefit of an incremental approach was seen during a significant process migration from a version of software running on every switch in every datacenter to a new control system. The migration was slightly different from one region to the next and involved numerous steps, many of which were both repetitive and finicky—a good opportunity for automation because software would be more accurate than a human. During the early stages of the rollout, the automation would at times open a ticket for the on-caller with instructions on what to check and an action to complete. Marking that task as done restarted the automation. We iteratively added automation to cover many of these manual tasks, and by the time we entered the high-volume phase of the migration, very little manual work remained.
-->

Google 曾用一套新的控制系统，升级部署在所有数据中心每台交换机上的软件，这次迁移就体现了渐进式自动化的好处。各区域的迁移流程略有差异，有许多步骤既重复又容易出错，交给软件执行更准确。在发布初期，自动化有时会给值班人员开工单，说明要检查什么以及接下来该怎么操作。值班人员将工单标记为完成后，自动化便会继续。我们陆续把许多手动任务纳入自动化，等到进入大批量迁移阶段，只剩下很少的工作需要手动操作。

<!-- English original
In addition to having many opportunities to observe the benefits of incremental automation, we’ve also had several opportunities to see the risks introduced by automation that impacted many systems in many places at the same time, resulting in serious outages. A number of contributing factors made these outages possible, but one lesson stands out: make sure your defaults do not act on everything.
-->

我们多次看到渐进式自动化的收益，也遇到过自动化同时影响多处多个系统并引发严重中断的情况。这些中断由多种因素共同导致。其中一条教训尤其明确：确保自动化需要显式指定范围，不会默认对所有目标执行操作。

<!-- English original
We’ve encountered situations where a system was expecting several variables but received only a subset, or none at all. You might assume that your system will return an error, fail safely, or perhaps retry after determining that it hasn’t received all the expected inputs. Instead, in these outages, the system acted on the variables it had, ignoring the missing ones and producing a surprising result. Rather than taking no action, the default behavior was to act on everything, everywhere. So, as you build automation, or possibly direct your favorite AI agent to build it, ensure that the default behavior is a safe and appropriate failure mode. In particular, verify how the system behaves when an important variable, such as the<a id="ref-id2053"></a> region, is left out.
-->

有些系统本来需要几个参数才能执行操作，实际却只收到一部分，甚至一个都没收到。你可能以为系统会报错、停止操作以确保安全，或在发现缺少输入后重试。然而在这些中断中，系统用已有的参数继续执行，忽略了缺失的参数，执行后产生了意想不到的后果。缺少限制条件时，系统的默认行为不是停止执行，竟是在所有位置对所有目标都执行操作。无论是自己编写自动化，还是让 AI 智能体来写，都要确保系统采用的默认行为安全且恰当。尤其要验证<a id="ref-id2053"></a>区域等重要参数未输入时，系统会怎么做。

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

一套自动化系统在早期版本中<a id="ref-id2054"></a>需要额外的安全机制、监控和人工监督。假设某项服务要根据告警执行一项操作，可以先验证它能否准确、稳定地识别需要自动处理的情况。第一阶段，每当系统判定应当采取行动，就通知工程团队，由团队复核识别结果，检查是否有误报或漏报。下一步，在识别问题后，让系统只提出处理建议，仍由团队判断问题识别和建议操作是否正确。再往后，系统就可以识别问题，执行它判断为适当的操作，并通知工程团队复核结果。这样做还有一个好处。即使只有一两位工程师负责开发，团队其他人也能通过这些告警了解进展。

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

一项任务自动化到 90% 时就停下来，是个常见的<a id="ref-id2055"></a>陷阱。只实现部分自动化的流程可能比完全手动还难用，因为团队成员往往拿不准该相信自动化，还是该恢复手动操作。最后的 10% 通常最难，可能是大家一直不愿处理的棘手部分，也可能是尚未明确的边缘情况。啃下这块硬骨头往往也最有价值，能让原本还不错的方案真正省时间、少出错。

<!-- English original
Furthermore, partially automated systems can increase cognitive load. Operators must understand not only the underlying system but also the automation’s behavior, its limitations, and when it requires intervention. This situation can lead to the scenario discussed in the sidebar [“The Ironies of Automation”](#ref-ch13_lessons_from_the_ironies_of_automaton_by_lisanne_bainbridge), where the automation is complex enough to cause operator deskilling but not reliable enough to be trusted. You can mitigate the effect of this extra cognitive load by creating readable logs and visible dashboards with status pages. For instance, if your automation has successfully identified hardware that was blackholing traffic, and that part of the fabric has been drained, ensure that dashboards showing traffic for that fabric show the new status, ideally with a linkable event where the engineer can learn more.
-->

部分自动化还会增加认知负担。运维人员既要懂底层系统，也要知道自动化会如何行动、有哪些局限、何时需要人工介入。[“自动化的反讽”](#ref-ch13_lessons_from_the_ironies_of_automaton_by_lisanne_bainbridge)描述了这样的处境：自动化足够复杂，让运维人员的技能会逐渐退化，但自动化自身却还不够可靠及让人可信。清晰易读的日志、容易找到的仪表板和状态页可以减轻这种负担。例如，自动化发现硬件在无声地丢弃流量，随后让流量绕过了这部分网络，就应在流量仪表板上显示最新状态。最好还附上事件链接，方便工程师查阅详情。

<!-- English original
Finally, effective automation isn’t just a technical challenge; it can be a social one. If you are going to need contributions from neighboring teams, try to involve them in the goals of the project. They may not have cycles to contribute, but they can provide recommendations based on their own areas of expertise.
-->

做好自动化有时也需要跨团队协作。如果项目需要其他团队参与，尽早让他们了解项目目标，并参与讨论。即使对方腾不出时间直接参与，也能从自己的专业领域提出建议。

<!-- English original
It’s been our experience that great automation finds users and contributors. At Google, for example, many services had a requirement for automated testing of their database backup, and a variety of solutions were implemented, with different degrees of usefulness. Through a cross-team effort, from this mix of solutions, an efficient service for testing that backups were valid and mountable was written. As people discovered this service, they adopted it because it did a great job and reduced toil for their teams. There’s never been a mandate to adopt it; it just gets used because it works well.
-->

我们的经验是，好用的自动化会吸引用户和贡献者。例如，Google 的许多服务都需要自动测试数据库备份。各团队做了不少方案，实际效果各有不同。后来，几个团队在这些方案的基础上共同做出了一项高效的服务，用来验证备份是否有效、能否挂载。这项服务效果好，也能减少琐碎事务，各团队了解到它之后便自愿采用。Google 从未要求任何团队必须使用它。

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

Traffic Director<a id="ref-trficdir_auto"></a><a id="ref-autom_trfcdir"></a> 是一项相对较新<sup><a id="ref-id2056-marker"></a>[3](#ref-id2056)</sup>的网络基础设施服务，为 Google Cloud 的负载均衡产品提供全托管的高可用控制平面。它的运维演进说明，原本运行良好的自动化平台，因服务采用的架构可能让它在实际运行中出现意料之外的问题。

<!-- English original
Like many software projects, Traffic Director started life as a monolithic binary. The Traffic Director SRE team ran two separate instances of it, each to support a different tenant, which immediately required them to run separate copies of the rollout system, monitoring stacks, and probing. And like many software projects, the team had to scale it quickly, so they split its functionality into three separate binaries.
-->

和许多软件项目一样，Traffic Director 最初是一个单体二进制程序。SRE 团队为两个不同的租户各运行了一个实例，随即就得为它们分别运行发布系统、监控栈和探测系统。为了快速扩展，团队后来又把功能拆成三个独立的二进制程序。

<!-- English original
Over time, other product teams at Google grew interested in adopting Traffic Director, and the Traffic Director SRE team was faced with the problem of replicating everything by an order of magnitude. The Traffic Director product development and SRE teams debated about how to balance the product demands against the operational complexity, with the heart of the argument revolving around whether they should adopt a multitenant architecture or a multi-single-tenant architecture.<sup><a id="ref-id2057-marker"></a>[4](#ref-id2057)</sup>
-->

后来，Google 的其他产品团队也希望采用 Traffic Director。负责它的 SRE 团队面临一个难题：整套组件的部署数量需要增加一个数量级。产品开发团队和 SRE 团队开始讨论如何平衡产品需求与运维复杂度。争论的焦点是采用共享部署的多租户架构，还是采用逐租户独立部署的单租户架构。<sup><a id="ref-id2057-marker"></a>[4](#ref-id2057)</sup>

<!-- English original
For a young service like Traffic Director, supporting multitenancy for tenants with different scaling and reliability requirements would have required the team to spend significant effort focusing on resilience and least-common-denominator features rather than maximizing product velocity—a critical consideration when building for Cloud customers. Multi-single-tenant seemed like a better fit for the business requirements but was anticipated to be operationally daunting.
-->

Traffic Director 当时还处于早期阶段。面对扩展和可靠性要求各不相同的租户，采用多租户架构会让团队投入大量精力来提高韧性，并开发适用于所有租户的基础功能。这会挤占用于产品迭代的时间，而对面向云客户的产品来说，迭代速度至关重要。为每个租户独立部署一套实例似乎更符合业务需求，但这个方案会显著提高运维难度。

<!-- English original
Enter Pod. Pod, or <a id="ref-pod_trafdir"></a>Production on Demand, is Google’s internal production platform, which promises to deliver seamless integration with the internal Google ecosystem and provide improved automation, reliability, and operational efficiency through standard APIs and developer experience.<sup><a id="ref-id2058-marker"></a>[5](#ref-id2058)</sup> An engineer familiar with running one service on Pod should be able to easily run another service on Pod.
-->

Google 的内部生产平台 Pod，全称 <a id="ref-pod_trafdir"></a>Production on Demand，通过标准化的应用程序编程接口（API）和一致的开发体验与 Google 的内部生态集成，提高自动化程度、可靠性和运维效率。<sup><a id="ref-id2058-marker"></a>[5](#ref-id2058)</sup> 工程师在 Pod 上运行过一项服务后，就能轻松上手同一平台上的其他服务。

<!-- English original
Pod offered a potential solution for Traffic Director: a single source of truth for configuration that could spawn all of its multi-single-tenant binary deployments. This solution is the SRE holy grail: sublinear complexity for superlinear growth.
-->

Pod 为 Traffic Director 提供了一个可行的思路。团队只需维护一份权威配置，就能据此为各租户分别部署所需的二进制程序。这正是 SRE 所追求的目标：规模以超线性速度增长，复杂度却只以次线性速度增长。

<!-- English original
And it worked! The Traffic Director SRE team consolidated *N* rollout systems, monitoring configs, and capacity configs down to one. Life was good for a few years. Until it wasn’t.
-->

这个办法起初确实奏效。Traffic Director SRE 团队把 *N* 套发布系统、监控配置和容量配置合为一套。接下来的几年相当顺利，直到问题逐渐显现。

<!-- English original
Traffic Director continued to scale across multiple dimensions, including number of tenants supported, global and regional variants, and simply running in every new datacenter that Google built. All of these dimensions (and more) produced a massive cross-product in our single configuration, which made it the single largest configuration at Google.<sup><a id="ref-id2059-marker"></a>[6](#ref-id2059)</sup>
-->

Traffic Director 继续在多个维度上扩展。它支持的租户越来越多，还要支持全球版和区域版，还要部署到 Google 每个新建的数据中心。只用一份配置就要涵盖这些维度与其他维度的大量组合，使配置规模急剧膨胀，最终成为 Google 规模最大的一份配置。<sup><a id="ref-id2059-marker"></a>[6](#ref-id2059)</sup>

<!-- English original
Simultaneously, the configuration itself was becoming unmanageable. Tenant-specific flags, all living in the same config and generated with snippets of code, immediately diverged. Sharding might have been enabled for one tenant, while caching was enabled for another. The inconsistency wasn’t just a matter of untidiness; it became a primary source of reliability risk, creating a combinatorial explosion of behaviors that was impossible to reason about.
-->

与此同时，这份配置本身也越来越难管理。这份配置里的租户专用参数由代码片段生成，各租户的参数设置很快就出现了分化。一个租户可能启用了分片，另一个租户则启用了缓存。如此多的行为组合让人无从推断系统会怎么运行，配置不一致由此成为主要的可靠性风险。

<!-- English original
This debt came due in the form of cascading platform failures. Core automation, the very promise of Pod, began to break because it couldn’t handle our scale. The rollouts got so supremely wedged that we ran a two-month-old binary in production. The resulting postmortem had a section grimly titled “Blood and Toil” that described how engineers had to perform hundreds of manual operations to roll out a single weekly release.
-->

这些技术债务最终以平台级联故障的形式暴露出来。Pod 承诺的的核心关键流程自动化随着 Traffic Director 规模不断扩张，承受不了，开始出故障。发布流程卡得很严重，以至于生产环境里跑的还是两个月前的二进制程序。那次事后复盘中有一节题为“血泪与琐碎事务”，记录了工程师为了完成一次周度发布，不得不手工执行数百次操作。

<!-- English original
Eventually, the Pod team intervened with a “white glove” program, and the Traffic Director SRE team partnered with them for over 18 months in an expensive, resource-intensive effort to stabilize the service. The Pod team fixed scaling issues in multiple places throughout the platform.<sup><a id="ref-id2060-marker"></a>[7](#ref-id2060)</sup> The Traffic Director SRE team adopted advanced features of Pod, including breaking up the large rollouts into smaller ones, trading complexity for reliability, implementing special settings to reduce the size of the configuration cross-product, and in some cases turning off parts of the automation altogether.<sup><a id="ref-id2061-marker"></a>[8](#ref-id2061)</sup>
-->

最终，Pod 团队启动了一项专人支持计划。Traffic Director SRE 团队与他们合作超过 18 个月，投入大量资源来稳定服务。Pod 团队解决了平台多处扩展性问题。<sup><a id="ref-id2060-marker"></a>[7](#ref-id2060)</sup> Traffic Director SRE 团队则采用了 Pod 的一些高级能力，将大型发布拆成多次小规模发布，以更高的复杂度换取可靠性，启用特定设置来减少配置组合，必要时甚至完全关闭自动化的部分功能。<sup><a id="ref-id2061-marker"></a>[8](#ref-id2061)</sup>

<!-- English original
While these changes improved Traffic Director and Pod stability, they were bandages over underlying issues. The Traffic Director SRE team eventually concluded that Traffic Director needed to evolve to a multitenant architecture, given the scale and scope it now had and the improvements in operational sustainability this would bring. The team also recognized that it needed to continue evolving the automation platform itself, as its systems represent a set of ever-changing requirements.
-->

这些措施提高了 Traffic Director 和 Pod 的稳定性，但只缓解了表面症状。考虑到 Traffic Director 的规模、覆盖范围，以及多租户架构能给长期运维带来的改善，SRE 团队最终认定有必要向多租户架构演进。团队也认识到，系统的需求始终在变，自动化平台本身也必须持续演进。

<!-- English original
So what is the lesson here? Adopting a multi-single-tenant architecture was the correct choice at the time. It allowed the Traffic Director SRE team to maximize product velocity by decoupling tenant-specific features and improve reliability by isolating tenant blast radius. That architecture sufficed for over five years, which is several lifetimes in Cloud! But when the effort of maintaining the old architecture continued to increase, the team was able to realize it was time for a new design. It’s easy to think of revisiting architectural choices as negative, but as this example shows, framing these decisions around SRE principles of automation and toil is a powerful technique that enables you to pursue the right architecture at the right time and identify when it’s time for a change, ensuring efficiency and scalability throughout<a id="ref-id2062"></a><a id="ref-id2063"></a><a id="ref-id2064"></a> the lifetime of a product.
-->

在当时，采用多套单租户实例是正确的选择。团队可以独立开发面向不同租户的功能，加快产品迭代，并把故障的影响范围限制在单个租户内，提高可靠性。这个架构支撑了五年多，在云服务领域已经相当久了。后来，旧架构的维护成本不断上升，团队意识到该重新设计了。重新审视架构选择容易被视为倒退，但这个案例表明，从自动化和琐碎事务两个 SRE 关注点出发，既能在合适的时机选定适合当下的架构，也能判断何时该更换架构，让产品在整个<a id="ref-id2062"></a><a id="ref-id2063"></a><a id="ref-id2064"></a>生命周期内保持效率和扩展性。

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

## 琐碎事务

<!-- English original
Addressing toil is vital <a id="ref-toiltwo"></a>to sustaining a productive and happy team. Understanding what you are dealing with, and addressing it proactively, will prevent outages, accelerate development time, and ensure engineers’ workloads are more sustainable, even in complex or high-pressure environments. Failing to address toil creates a rapidly accelerating spiral of depreciating return that can quickly lead to poor velocity, increasing strain on the team and, in the worst-case scenario, causing it to implode.
-->

主动处理琐碎事务，<a id="ref-toiltwo"></a>团队才能持续高效工作，也愿意继续投入。了解琐碎事务从哪里来并及早处理，有助于避免服务中断、加快开发，也让工程师在复杂或高压的环境中保持可持续的工作负荷。放任琐碎事务累积，团队就会投入越来越多、产出越来越少，开发进度放缓，成员压力进一步上升，严重时甚至可能让团队瓦解。

<!-- English original
So what is toil? Toil is manual, repetitive work that scales linearly with your service’s growth and provides limited return on investment. Engineers think of it as work that isn’t an important part of their goals for the quarter and that has no enduring value for the team or product. Common examples of toil include repeatedly rerunning a CI/CD pipeline because of a known flaky test, having to manually verify and restart a process that frequently crashes, or manually testing and validating a database backup process. A common entry point for toil is that it initially seems like a one-off: you have a new service, and to service the service from a new region you log in, allocate some memory or other resource, update, and log out. The entire process took just a few minutes and doesn’t need to happen again until you perform setup in another new region. But the number of regions grows, the service grows, the requirements of the service expand, and it becomes a source of toil that is not providing value to the team or the service itself.
-->

琐碎事务指需要手动反复执行、随服务规模线性增长、投入回报有限的工作。对工程师而言，这些工作通常无关本季度的重要目标，也不会为团队或产品带来持久价值。常见的例子包括因为已知的不稳定测试反复重跑 CI/CD 流水线，手动检查并重启频繁崩溃的进程，或手动测试和验证数据库备份流程。许多琐碎事务起初看似只需做一次。例如，要在新区域启用一项服务，只需登录、分配一些内存或其他资源、更新配置，再退出。整个过程只有几分钟，到另一个新区域部署服务时才需要再做。随着区域增多、服务变大、需求扩展，这些操作就成了反复出现的琐碎事务，无法为团队或服务带来持久价值。

<!-- English original
It’s also important to talk about what toil is not: it is not a catch-all term for work a person doesn’t like doing. Having to set up a new company-sanctioned security policy with reduced permissions may be finicky and tricky—but it’s important for security, will show up on goals for the service, and has long-term value. Proposing and developing a bug fix for a recent outage may be challenging, but that doesn’t make it toil. Adding integrated tests after an outage to prevent a problem from happening again may be difficult, but it isn’t toil. This is engineering work—it requires human judgment, provides enduring value, and is an investment in the <a id="ref-id2065"></a>future reliability of the service.
-->

工作做起来费劲或让人不愿做，并不足以把它归为琐碎事务。判断时还要看它是否需要反复做，能否带来持久价值。实施一项经公司批准、授予权限更少的新安全策略，操作可能琐细又棘手，但它关乎安全，会列入服务目标，而且能带来长期收益。针对近期的中断提出并实施缺陷修复，或者在事后添加集成测试来防止问题重演，也都需要下功夫。它们属于工程工作，需要人的判断，能带来持久价值，也是对<a id="ref-id2065"></a>服务未来可靠性的投入。

<!-- English original
<a id="sec-22"></a>
-->

<a id="sec-22"></a>

<!-- English original
### Why Toil Is a Problem
-->

### 为什么要减少琐碎事务

<!-- English original
Toil wastes your time. You can <a id="ref-id2066"></a>lose an entire day fixing an uncooperative release, getting flaky tests to pass, or ensuring that new features are deployed safely. Toil consumes valuable engineering hours that could be spent on strategic, innovative work. Worse, engineers stuck fixing trivial problems may lose enthusiasm for work generally, or stop looking beyond the daily weeds to see the bigger-picture solutions they should be driving toward. This scenario leads directly to burnout and attrition, which further affects the team’s capacity, creating a vicious cycle. Toil hinders the growth of the service and the company—a team bogged down by toil can’t evolve its services or build new features.
-->

琐碎事务会吞噬时间。<a id="ref-id2066"></a>修好一次卡住的发布、让不稳定的测试通过，或确认新功能安全部署，都可能耗掉一整天。这些工程时间本可用于更有长远价值或创新性的工作。更糟的是，总被小问题缠住的工程师可能逐渐失去热情，也无暇从日常杂务中抬头，进一步考虑能从根本上改善现状的方案。这会直接导致职业倦怠和人员流失，进一步削弱团队能力，形成恶性循环。被琐碎事务拖住的团队很难改进现有服务或开发新功能，服务和公司的发展也因此受阻。

<!-- English original
<a id="sec-23"></a>
-->

<a id="sec-23"></a>

<!-- English original
### Measuring Toil and Defining Success
-->

### 衡量琐碎事务与设定目标

<!-- English original
To effectively address<a id="ref-id2067"></a> toil,<sup><a id="ref-id2068-marker"></a>[9](#ref-id2068)</sup> you need to quantify it, which unfortunately takes time. Ensuring that time gets allocated for gathering relevant metrics is vital, as the results will help you get to the contributing factors of your toil problems. You have to quantify the problem to know if your tactics are working, and in some cases to decide whether it’s worth addressing at all. Numbers help you determine if you need to rewrite a tool or migrate to a new platform, or if the problem is not worth your attention.
-->

要有效处理<a id="ref-id2067"></a>琐碎事务，<sup><a id="ref-id2068-marker"></a>[9](#ref-id2068)</sup>就得花时间量化它。应当专门安排时间收集相关指标，因为数据能帮助团队找出滋生琐碎事务的因素。量化问题，才能判断措施是否有效，有时也能判断问题值不值得解决。数据可以帮你决定该重写工具、迁移到新平台，还是把精力用在别处。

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

先统计团队花在<a id="ref-id2069"></a>琐碎事务上的时间，可以按任务记录耗时，也可以调查团队成员。建立这条基线，才能看出一段时间内的改善，验证投入是否见效。不论怎样规划工作，都应把 SRE 团队处理琐碎事务和开发新功能的时间纳入考虑，并持续跟踪琐碎事务所占的时间。

<!-- English original
Measure unactionable alerts. If <a id="ref-id2070"></a><a id="ref-id2071"></a>you have alerts that are not often actionable, it’s probably because one in 20 identifies a critical outage. Everyone decides that catching that one outage is worth tolerating the other 19 alerts, but realistically, the alert needs to be improved so that the person receiving it has high confidence that it requires action. Review alert metrics regularly to determine what percentage were actionable and what percentage were noise, then track and improve that ratio over time.
-->

统计无需处置的告警，<a id="ref-id2070"></a><a id="ref-id2071"></a>大部分无需处置的告警可能是由于某条告警规则触发 20 次中有一次指向严重中断。大家或许觉得为了那一次，忍受另外 19 次也值得，但真正应该做的是提高告警质量，让收到告警的人确信需要采取行动。定期审查告警指标，计算需要处置的比例和信噪比，持续跟踪并提高有效告警的比例。

<!-- English original
Some of the most critical services at Google have a very low pager load, following years of work and improvements to monitoring and automation. When these services do page the on-call, it is because there is a noteworthy problem that requires addressing. This means no time is lost to unnecessary investigation and ensures decisive engagement from on-callers, who can have high confidence that a page means a problem and every second counts.
-->

经过多年持续改进监控和自动化，Google 有些最关键的服务很少打扰值班人员。这些服务一旦发出值班告警，就意味着出现了值得重视、需要处理的问题。这意味着没有把时间浪费在无谓排查上，也让值班人员能果断介入。他们确信既告警响了，问题就确实存在，需要争分夺秒。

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

管理<a id="ref-id2072"></a>琐碎事务可以借鉴服务等级目标（SLO）的做法。设定一个可达到的上限，确保处理琐碎事务的时间不超过这个上限。参见[“值班注意事项”](06-organizational-structures-for-sre.md#ref-ch06_on_call_considerations)。只要把耗时降到团队能长期承受的水平，工程师就能腾出时间做更有价值的项目。

<!-- English original
A foundational SRE principle is that teams should spend the majority of their time (more than 50%) on engineering work. The specific target should be tailored to the team’s context, but the trend should be maximizing engineering time. For example, a good goal might be to reduce toil from 50% of an engineer’s time to 30%. This shift significantly increases the capacity for high-impact work.
-->

SRE 的一条基本原则是，团队应把大部分时间，也就是超过 50% 的时间，用在工程工作上。具体目标要结合团队实际情况来定，总方向是尽可能增加工程时间。例如，可以把工程师花在琐碎事务上的时间从 50% 降到 30%。这样就能腾出相当多的时间，投入有更大影响力的工作。

<!-- English original
Beyond the numbers, success feels like relief. It’s the transition from dreading an on-call shift to viewing it as a manageable responsibility. It’s the feeling of empowerment that comes from eliminating a recurring problem rather than just mitigating its symptoms. A successful toil reduction effort improves team morale, reduces burnout, and creates space for innovation.
-->

指标改善之外，团队也会切实感到轻松。值班曾经让人一想到就发愁，现在成了一项能从容承担的职责。彻底解决反复发生的问题，比暂时控制症状更能让团队感到有掌控力。有效减少琐碎事务，能提振士气、缓解职业倦怠，并为创新留出空间。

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

### 有效应对琐碎事务的策略

<!-- English original
Successfully reducing toil <a id="ref-id2073"></a>requires more than just automating immediate pain points; it demands a shift in how the team operates. The strategies described in this section enable a framework for moving from reactive to proactive toil reduction. This involves not only addressing technical debt but also fixing inefficient processes and aligning team incentives to prevent toil from taking root.
-->

要持续减少琐碎事务，<a id="ref-id2073"></a>除了将眼下最棘手的任务自动化，还要改变团队的工作方式。以下做法能帮助团队从被动应付转向主动预防。既要偿还技术债务，也要改进低效流程、调整团队激励，避免不断滋生琐碎事务。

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

每当新服务处于<a id="ref-id2074"></a>开发、接入或上线阶段，都要争取在潜在的琐碎事务*发展成问题之前*识别并消除它。一种做法是建立一份检查清单，统一各团队的预期。可以先问，服务的监控和告警是怎样设计的？上个月有多少事件达需要值班人员处理？根据答案明确下一步。例如，“这项服务上线前，我们应让服务能自动在新的部署地点启用”，或者“这项服务应部署在通用框架上，让值班能套用其他服务处置方式”。

<!-- English original
Once the service launches, pay careful attention to the pages and tickets—both the ones you get (Do they need to be tuned? Too sensitive? Not directly relevant?) and the ones you did not get but should have gotten (e.g., if your entire home page was gone, but you were only alerted that your rollout failed). By building automation and robust systems from the start, you can avoid a lot of future toil.
-->

服务上线后，仔细查看值班告警和工单。对实际收到的告警，要看阈值是否需要调整、触发是否过于敏感、内容是否与问题直接相关。也要检查本该收到却没收到的告警，例如整个首页都打不开了，却只收到发布失败的告警。及早做好自动化、把系统设计得更稳健，可以避免今后的许多琐碎事务。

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

解决<a id="ref-id2075"></a>一张工单当然有用，彻底解决一整类问题的影响更大。除了肯定工程师处理单次事件的努力，也要奖励他们查明并解决反复出现的问题背后的成因。例如，某类错误经常触发值班告警，应先弄清它是怎么出现的、在哪里有记录或缺少记录，必要时检查代码审查流程，再据此采取行动。应鼓励团队在充分理解问题后实施解决方案，而不是每次出现问题才去补救。

<!-- English original
At Google, this type of work is often rewarded by nominating the SRE for a peer bonus—a small monetary award given by any Googler to another colleague to recognize outstanding contributions—but more strategically, it is also recognized by our performance and promotion criteria and planning process. Work to fix an entire class of problems would be scoped as a project, with success being met with all the same rewards delivering a new feature would be.
-->

在 Google，同事经常会提名做出这种贡献的 SRE 工程师领取奖金。这是任何 Google 员工都可以发起的小额奖励，用来认可同事的出色贡献。从长期看，这类工作也纳入绩效评估、晋升标准和规划流程。解决一整类问题可以作为项目立项，完成后获得与交付新功能同等的认可。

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

有些<a id="ref-id2076"></a>琐碎事务源于流程。如果团队要求每次事件后都写一份详尽的文档，而这些文档始终没有推动任何可执行的改进，那么写文档本身就可能成了琐碎事务。

<!-- English original
Another antipattern is a team acting as a relay—just reading notifications and forwarding problems to another team. A key principle for Google SREs is that pages or interrupts should be actionable by the on-caller. If the action is to page another team, that team should take the page directly.
-->

另一个反模式是让团队充当中转站，收到通知后就把问题转给别的团队。对 Google 的 SRE 工程师而言，一条重要原则是，值班告警和其他中断工作的请求，应当是当班人员可以直接处理的。如果值班人员唯一能做的就是呼叫另一个团队，那个团队应该直接接收告警。

<!-- English original
Analyze your processes with the same rigor with which you analyze your systems. If a process is not delivering value commensurate with its cost, eliminate or streamline it.
-->

审视流程时，要像分析系统一样严谨。如果一项流程带来的价值与成本不相称，就取消它或把它简化。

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

有些<a id="ref-id2077"></a>琐碎事务牵涉面太广，无法很快解决。重大架构调整或建立新的发布框架，都无法靠工程师在空闲时间完成。遇到这类问题，要设定合适的长期目标并投入所需资源。把它列为正式项目，明确目标和验收指标，集中精力完成。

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

<a id="ref-toil_redstrat_leslrn"></a>十年前我们就写过琐碎事务，如今还在谈它，可见这仍是工程团队需要解决的问题。实践中，上面的做法确实有效。下面这些很容易被采用的办法我们也试过，但效果不佳。

<!-- English original
**“All hands on deck, it’s an emergency!”**
-->

**“全员出动，这是紧急情况！”**

<!-- English original
Declaring toil an emergency doesn’t increase motivation—at least, not sustainably. In fact, it can add another layer of bureaucracy to an already frustrating situation, especially if it piles on urgency without headcount being allocated to actually address the problem. An emergency is an outage where a group of teams work together intensively to solve the problem quickly. Toil is almost never solved on that kind of timescale. Declaring an emergency for something that is going to stretch out for weeks, months, or more is a recipe for failure.
-->

把琐碎事务宣布为紧急情况，很难长期提振士气。尤其在没有分配人力时，徒增紧迫感只会给原本已令人沮丧的局面再加一层繁琐流程。真正的紧急情况，例如服务中断，需要多个团队集中协作，迅速处理。琐碎事务几乎无法在同样短的时间内解决。如果事情要花上数周、数月甚至更久，以紧急情况的方式推动，往往很难奏效。

<!-- English original
**“Let’s have everyone add data to some spreadsheets.”**
-->

**“让大家都往表格里填数据。”**

<!-- English original
Creating a spreadsheet for every bad page or bug creates more work. Almost immediately, some people will start skipping the fill-out-the-spreadsheet step, and other people will probably step up and help. The resulting data will be too spotty to be useful, and the additional workload will be inequitable and distracting to what are likely some of your most diligent engineers. You’ve taken your toil and added a layer of toil frosting. Not good.
-->

要求为每条无效告警或每个缺陷填表，只会增加工作。有的人很快就会跳过这一步，责任心强的人则会主动补上。最后，数据零零散散，派不上用场，额外的负担却不公平地落在最勤勉的工程师身上，分散他们的注意力。结果只是给琐碎事务又加了一层琐碎事务。

<!-- English original
**“If I pretend it’s not there, it will go away” (also known as ignoring the problem).**
-->

**“假装没看见，它就会自己消失。”**

<!-- English original
Marking all toil as “obsolete” and hoping it won’t return is just wishful thinking. Declaring bug bankruptcy is like deleting everything from your inbox without adding a good spam filter. The underlying issues will eventually resurface, and you still don’t have a plan for fixing any of them.
-->

将所有琐碎事务标记为“已过时”，指望它们从此不再回来，只是一厢情愿。把积压的缺陷一笔勾销，就像清空收件箱，却没装好垃圾邮件过滤器。问题最终还会浮现，到时你仍然没有修复计划。

<!-- English original
**Designating a “toil expert.”**
-->

**指定一位“琐碎事务专家”。**

<!-- English original
[Chapter 30 in the SRE book](https://sre.google/sre-book/operational-overload) describes a special case where an embedded engineer with sufficient expertise can step in for a measured period of time to help a team that’s in trouble recover, explaining that this strategy can be effective because the team benefits from the outside perspective and decisive help. A common misapplication of this approach that we’ve observed to be problematic is to designate a single person on the team as the “toil expert,” sometimes even routing all toil-type bugs to their queue because that person “is so good at it.” This setup creates a single point of failure, leads to burnout for that individual, and prevents the rest of the team from understanding the underlying problems. If they’re shielded from the operational pain, they lose the context required to design better systems and prioritize toil reduction. Toil is a team problem, not a personal one.
-->

[《SRE》第一版第 30 章](https://sre.google/sre-book/operational-overload)介绍了一种特殊情况。由有足够经验的工程师加入陷入困境的团队，在限定的时间内帮助它恢复。这种做法之所以可能有效，是因为团队能获得外部视角和及时有力的帮助。我们见过一种常见的误用：指定某位成员担任“琐碎事务专家”，甚至因为此人“最擅长做这个”，就把所有相关缺陷都分给他。这会造成单点故障，让当事人陷入职业倦怠，也使其他成员无从理解问题的成因。长期不接触运维中的难题，团队就会失去改进系统设计和排列琐碎事务优先级的依据。处理琐碎事务不是某个人的责任而是整个团队的责任。

<!-- English original
**“Someone else will take care of it.”**
-->

**“会有人来处理的。”**

<!-- English original
Outsourcing toil—creating a team whose job is to take care of the toilsome work, freeing you up to get back to project work—is a tempting strategy, but it often just postpones an eventual reckoning that may take the shape of a serious outage. If your toil is critical to your service’s functioning and you outsource the work to a team that is not on-call for the service, you’ll get paged for problems you now have no control over, and that team will be doing the work with little visibility into the expected outcomes.
-->

把琐碎事务外包给专门的团队，让自己回去做项目，乍看很诱人。不过，这往往只是推迟问题爆发的时间，最终甚至可能引发严重中断。如果这些琐碎事务对服务运行至关重要，而承接工作的外包团队又不负责该服务的值班，最终形成的后果是，你收到告警但自己却无法处理的，外包团队也因为缺乏全景而不知道告警处理是否已经达到预期。

<!-- English original
**“But toil is a great way to learn.”**
-->

**“琐碎事务是很好的学习机会。”**

<!-- English original
This strategy is also known as “make it the new person’s problem.” New people joining your team deserve a healthy starter project; giving them your worst toil is more like hazing than onboarding and not a solid foundation for a healthy SRE team. While it’s true that new members can gain valuable insights by tackling some operational tasks, there’s a critical balance to be struck. Overloading newcomers with excessive or undocumented toil can be counterproductive, leading to burnout and preventing them from learning principles that are crucial for their long-term effectiveness. The goal should be to use toil as a teaching tool, not to treat new hires as a dumping <a id="ref-id2078"></a>ground for undesirable work.
-->

这也常被说成“把活儿交给新人”。新成员理应从安排得当的项目入手。把最难熬的琐碎事务全丢给他们，像是在给新人下马威，无助于培养健康的 SRE 团队。处理一些运维任务确实能让新人学到东西，但要把握分寸。让新人承担太多琐碎事务，或者交给他们一堆没有文档的活儿，容易使人倦怠，还会妨碍他们掌握从长远看至关重要的原则。给新人安排这类工作，应有明确的学习目的，避免把大家不愿做的事<a id="ref-id2078"></a>一股脑推给他们。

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

## 何时该做琐碎事务，何时不该做

<!-- English original
SREs do toil. In fact, toil can be necessary in the short term to bring the system to a better state as fast as possible. Engineering projects and incident response both have operationally shaped work that is similar in execution to toil. What’s important is that the toil an SRE team takes on should be temporary and part of a broader plan to solve the problem that’s causing it or automate it away. Toil that is routine and has no end in sight should be eliminated.
-->

SRE 工程师也会处理琐碎事务。为了尽快改善系统状态，短期内甚至有必要这么做。工程项目和事件响应都包含一些运维工作，执行起来与琐碎事务相似。SRE 团队承担这类事务时，应明确它只是暂时的，并把它纳入解决成因或实现自动化的整体计划。对那些反复发生、看不到尽头的琐碎事务，则应设法消除。

<!-- English original
<a id="sec-33"></a>
-->

<a id="sec-33"></a>

<!-- English original
### When to Toil
-->

### 何时该做琐碎事务

<!-- English original
Sometimes toil <a id="ref-id2079"></a>can refer to undesirable work, but whether something is toil depends more on the enduring value of the work and how repetitive it is. If it’s work that happens rarely, requires human judgment, and has a high return on investment, then it’s not really toil. For example, architectural migrations often require some level of operational work that feels like toil, but it’s really engineering work. We need to distinguish between work that is necessary but manual, and actual toil.
-->

有些<a id="ref-id2079"></a>琐碎事务让人不愿做，但更重要的判断依据是它有没有持久价值、是否需要反复做。偶尔才发生、需要人做判断、投入回报又高的工作，通常属于工程工作。例如，架构迁移往往包含一些手动运维操作，做起来像琐碎事务，实际是工程工作的一部分。

<!-- English original
That being said, sometimes repetitive work with limited long-term value is required as part of being an SRE. Incident response can involve toil. Ultimately, SREs are production experts who make use of their full toolbox of operational expertise and engineering acumen to solve problems. Here are some cases where toiling is necessary.
-->

SRE 工程师有时也必须承担一些重复、长期价值有限的工作，事件响应就是一个例子。他们熟悉生产环境，会综合运用运维经验和工程能力解决问题。下面是几种确实需要做琐碎事务的情况。

<!-- English original
<a id="sec-34"></a>
-->

<a id="sec-34"></a>

<!-- English original
#### Toiling to mitigate
-->

#### 为了止血而处理琐碎事务

<!-- English original
The most common <a id="ref-id2080"></a><a id="ref-id2081"></a><a id="ref-id2082"></a>example where toil is acceptable is when it’s for incident mitigation. As discussed in [Chapter 10](10-Incident-Management-and-On-Call.md#ref-ch10), the goal of incident management is to understand the problem well enough to identify a generic mitigation that can be applied to get the system working again. For some situations, the generic mitigation takes the form of repeated manual interventions, and they can feel like toil. When this happens, SREs have three choices: fix the underlying system issues to resolve the incident, automate the generic mitigation so that it’s applied without human initiation, or continue to toil until one of the other options can be implemented. Toil in this situation is a viable answer for a handful of days, but if used longer, it becomes a time sink and increases the risk of human error.
-->

<a id="ref-id2080"></a><a id="ref-id2081"></a><a id="ref-id2082"></a>事件发生后需要止血，这是最常见的可以暂时接受琐碎事务的情况。如[第 10 章](10-incident-management-and-on-call.md#ref-ch10)所述，事件管理的目标是充分了解问题，找出能让系统恢复运行的通用止血措施。有时，这种措施需要反复进行手动干预。遇到这种情况，SRE 工程师可以修复底层问题以解决事件，也可以将通用止血措施自动化，让它无须人工发起，还可以在前两种方案之一准备就绪前暂时维持手动操作等。手动应对几天是可行的，拖得太久就会耗费大量时间，并增加人为失误的风险。

<!-- English original
Google responders used toil for mitigation during an incident where they found that an issue was caused by a deadlock in one of the services. They suspected the deadlock was due to a recent change, but they needed more time to investigate. In parallel to the investigation efforts, the incident commander asked one of the SREs to monitor and manually restart the service’s jobs when it looked like they were deadlocked. Eventually, the team identified the problematic deployment and rolled it back. The initial toil was needed to mitigate the situation and buy time to investigate.
-->

在 Google 的一次事件中，响应人员发现问题源于某项服务的死锁。他们怀疑原因是最近的变更，但还需要时间排查。调查期间，事件指挥官安排一位 SRE 工程师监控这项服务的作业，遇到疑似死锁时就手动重启相应的作业。团队最终找到了有问题的发布并进行了回滚。这些临时的手动操作起到了止血作用，为排查争取了时间。

<!-- English original
<a id="sec-35"></a>
-->

<a id="sec-35"></a>

<!-- English original
#### Toiling to learn
-->

#### 为了学习而处理琐碎事务

<!-- English original
Many people learn <a id="ref-id2083"></a><a id="ref-id2084"></a>by doing. As such, performing operations manually for a short time is a great way for an SRE to better understand how the system works or to gain confidence in their ability to respond when automation fails. For SREs building automation, going through the process manually at least once helps them understand it. That said, when using toil to learn, people can easily fall into the trap of thinking that the path to automation is to automate exactly the steps they’ve performed manually. The goal is to design a system that eliminates the need for toil, not just to replace the manual steps with a script or command line tool.
-->

很多人<a id="ref-id2083"></a><a id="ref-id2084"></a>通过动手实践来学习。短期做一些手动操作，可以帮助 SRE 工程师更好地理解系统，以及在自动化失效时更有把握地应对。开发自动化的 SRE 工程师可以先至少亲手做一遍，熟悉整个流程。不过，动手学习时容易把自动化理解成照搬手工步骤。目标是设计一个系统让这些琐碎事务变得不再必要，而不是仅用脚本或命令行工具照搬人工步骤。

<!-- English original
An SRE team at Google used toil for learning when it wanted to automate its database recovery and data reconciliation efforts. Before writing any code, the team went through a full end-to-end recovery exercise, tracking every command required to complete the recovery. However, rather than just automating the commands as executed, the team used the logged commands to identify sets of logical operations that would be useful as generic mitigations for other types of incidents: blocking reads and writes, restoring the database, reconciling state with downstream data stores, and reenabling reads and writes. These logical operations were then designed as standalone automations that could be run independently or combined to perform the full recovery process.
-->

Google 有个 SRE 团队打算自动化数据库恢复和数据对账，便先通过手动操作来学习。团队在写代码前完整地做了一次端到端恢复演练，记录恢复所需的每条命令。随后，他们利用记录归纳出几组逻辑操作，可作为应对其他类型事件的通用止血措施，包括阻止读写、还原数据库、让恢复后的数据库与下游数据存储重新对齐，以及恢复读写。每组操作都做成独立的自动化，既能单独运行，也能组合起来完成整个恢复流程。

<!-- English original
<a id="sec-36"></a>
-->

<a id="sec-36"></a>

<!-- English original
#### Toiling to apply human judgment
-->

#### 需要人工判断的琐碎事务

<!-- English original
Some operational<a id="ref-id2085"></a> decisions are so critical that they require a “human in the loop” to verify them before proceeding. Requiring a human to push a button or review a step might be necessary to prevent rogue automation from causing catastrophic damage.
-->

有些<a id="ref-id2085"></a>运维决策事关重大，需要人工参与验证后，流程才能继续。要求人工按下按钮或审查某一步，有时是为了防止自动化失控造成灾难性后果。

<!-- English original
In the database recovery and data reconciliation effort mentioned in the previous section, the team ultimately decided not to fully automate the recovery process because they wanted a person to make key decisions like when to initiate recovery. This decision turned out to be the right one, as shortly after the automation was created, a monitoring incident triggered every alert in the system. Had the team fully automated the recovery process, the monitoring glitch would have triggered the recovery automation, causing an unnecessary restore and resulting in recent user updates to the database being lost.
-->

在上一节的数据库恢复和数据对账项目中，团队最终保留了部分人工环节，比如由人决定何时启动恢复。事实证明，这个决定是对的。自动化完成后不久，一次监控故障触发了系统中的所有告警。如果恢复流程完全自动化，监控误报就会触发一次不必要的数据库还原，使数据库丢失最近的用户数据更新。

<!-- English original
<a id="sec-37"></a>
-->

<a id="sec-37"></a>

<!-- English original
### When Not to Toil
-->

### 何时不该做琐碎事务

<!-- English original
Although sometimes toiling is necessary or useful, SRE teams can find themselves doing it for the wrong reasons. These situations often look like they are temporary or part of a bigger plan, meeting the previously mentioned criteria of when to toil. However, in practice, they lead to the team absorbing more and more toil, without a clear end in sight. This section describes some warning signs to watch out for.
-->

琐碎事务有时有必要，也有帮助，但 SRE 团队也可能出于不恰当的理由承担它。乍看之下，这些工作似乎只是暂时的，或是某个更大计划的一环，符合前面所说的条件。实际上，团队承担的事务却会越来越多，而且看不到尽头。下面是几个值得留意的信号。

<!-- English original
<a id="sec-38"></a>
-->

<a id="sec-38"></a>

<!-- English original
#### Toiling to close product gaps
-->

#### 为了弥补产品缺陷而处理琐碎事务

<!-- English original
The tools SREs create<a id="ref-id2086"></a> to mitigate incidents and manage systems are powerful. It can be tempting to use those tools to work around gaps in product design by creating whole features (or fixing poorly designed ones) through operational work. However, SREs should not perform heroics to compensate for product gaps that make human toil a load-bearing and unscalable part of product behavior. Whether it’s a missing feature or a design flaw, the engineering team needs to work quickly to close the gap rather than tolerating toil.
-->

SRE 工程师为<a id="ref-id2086"></a>事件止血和系统管理开发的工具十分强大。人们很容易想用这些工具在运维过程中弥补产品设计的缺口，甚至手工补出一项完整功能，或修补设计不良的功能。一旦产品的正常运行依赖于人工处理琐碎事务，规模扩大后就难以为继。SRE 工程师应避免靠个人救火维持这种局面。无论是缺少功能还是存在设计缺陷，工程团队都应该尽快补上缺口。

<!-- English original
To illustrate toiling to close product gaps, consider a team defining a reservation feature. The team assumed customers would have no reason to cancel or change a reservation once the reservation period had started, so it didn’t implement a way for customers to modify or delete reservations already in progress. However, within weeks of the feature’s release, the team received numerous requests from customers to do exactly that. To fill the product gap, engineers had to manually modify the reservation metadata. This type of toil should be avoided as much as possible, and where needed, it should be conducted by the team that owns the feature to maintain the incentive to close the gap.
-->

例如，某团队在设计预订功能时，认为预订时段开始后，客户不会取消或更改预订，于是没有提供修改或删除进行中预订的功能。然而，上线才过了几周，团队就收到了许多这类请求。为了补上缺口，工程师只得手动修改预订的元数据。应尽量避免这种琐碎事务。如果暂时必须手动处理，应由负责该功能的团队承担，让它有动力把缺口补上。

<!-- English original
<a id="sec-39"></a>
-->

<a id="sec-39"></a>

<!-- English original
#### Toiling that scales with the system
-->

#### 随系统规模增长的琐碎事务

<!-- English original
SRE teams should always <a id="ref-id2087"></a>be wary of toil that grows faster than the team. Toil that scales per machine, per customer, or even per feature can quickly overwhelm a small SRE team. When SREs run into this type of toil, they have a few options:

- Eliminate or minimize the toil via automation or changes to system design, processes, or new features. This may require first analyzing what is driving the toil and fixing or removing those factors. As an example, if the toil scales per user, the system may need a mechanism to slow user onboarding, like an invitation-based approach.
- Stop doing the toil completely if it’s not necessary. Toil is sometimes added because it has some imagined benefit, such as increased safety or tighter control. However, if evidence shows the benefit is not there, the toil is ineffective and should be stopped.
- Identify a more suitable team that can scale effectively with the toil. This might be the development team, the support team, professional services, or someone else. The key is that if the toil is *necessary* and SRE can’t keep up with it, there needs to be another owner.
-->

SRE 团队应警惕<a id="ref-id2087"></a>那些比团队本身增长更快的琐碎事务。随机器、客户乃至功能数量而增长的琐碎事务，很快就可能压垮一个小团队。遇到这种情况，有几种处理办法。

- 通过自动化、改进系统设计或流程，或者新增功能，消除或尽量减少琐碎事务。这可能需要先找出驱动其增长的因素，再修复或消除这些因素。例如，工作量如果随用户数量增长，可以考虑引入邀请机制，放慢新用户接入的速度。
- 对没有必要的琐碎事务，直接停止。有些事务源于设想中的收益，例如提高安全性或加强控制。如果证据表明收益并不存在，就该停止这些无效操作。
- 找到更适合承担此事、能力能随工作量增长的团队，例如开发团队、支持团队或专业服务团队。如果这项工作*必须做*，而 SRE 团队又无法跟上，就需要给它找到新的负责人。

<!-- English original
Moving the work might seem like a false solution, but it’s sometimes necessary. Companies hire SREs to be reliability experts and engineers. If toil grows to the point that it starves out the engineering work, it’s time to come up with another plan. This plan might be finding a team that can grow to keep up with the work, or finding one that can do the engineering work to eliminate the toil.
-->

把工作转交出去看起来像是把问题转给别人，但有时确实有必要。公司聘请 SRE 工程师，是希望他们运用可靠性专长做工程工作。如果琐碎事务已经挤掉了工程时间，就需要另想办法。可以找一个能随工作量增长而扩充能力的团队，也可以找一个能从工程上消除这些事务的团队。

<!-- English original
<a id="sec-40"></a>
-->

<a id="sec-40"></a>

<!-- English original
#### Toiling to limit production access
-->

#### 为了限制生产环境访问而产生的琐碎事务

<!-- English original
Occasionally, SRE teams will <a id="ref-id2088"></a>take on toil because the work requires using a tool or permissions that are too dangerous to open up to a broader set of people. However, overpowered tools and broad permissions are dangerous no matter who wields them. Unfortunately, teams have many incentives to create powerful tools that can do too much. These tools are then considered “unsafe” for non-SREs. This scenario is an antipattern and should be avoided.
-->

有时 SRE 团队承担<a id="ref-id2088"></a>琐碎事务，是因为工作需要使用风险过高的工具或权限，无法向更多人开放。工具能力过强、权限范围过广，谁来操作都可能出事。但团队往往有很多理由把工具做得无所不能，随后又认定别人用起来有风险，只有 SRE 工程师能用。应当避免这种反模式。

<!-- English original
A better approach is to create sets of tools, each with only one responsibility and limited access. This approach reduces the security and reliability risk of operations. In particular, toil involving customer data or root access should be avoided wherever possible; even if most operators work in good faith, open access to these presents a significant security and reliability risk. Every operation should follow the principle of least privilege.
-->

更好的做法是提供一组工具，每个工具只承担一项职责，也只获得执行该职责所需的权限。这样能降低操作的安全和可靠性风险。尤其应尽量避免需要接触客户数据或使用 root 权限的琐碎事务。即使大多数操作人员都是善意的，开放这类权限仍会带来重大的安全和可靠性风险。每项操作都应遵循最小权限原则。

<!-- English original
When tooling and the underlying services are designed well, with clear responsibilities and limited access permissions, the work also becomes easier to automate.
-->

如果工具和底层服务划分清楚了职责，又严格限制访问权限，相关工作也更容易自动化。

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

你构建的<a id="ref-auto_humcentdesgn"></a>自动化，是由人、软件、硬件和流程组成的社会技术系统的一部分。流程只有一部分实现自动化时，系统和操作人员就是一支协作团队。自动化负责适合计算机处理的部分，人负责需要判断的工作。要让这种分工行得通，就要考虑人的技能、局限、偏差和行为。

<!-- English original
Since humans are part of partially or incrementally automated systems, it is important to take a human-centered design approach when automating, understanding the capabilities and limitations of the operators to improve the user experience.
-->

无论是部分自动化还是渐进式自动化，人始终参与其中。因此，设计自动化时要以人为中心，了解操作人员能做什么、有哪些局限，以此改善他们的使用体验。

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

在部分自动化的系统里，易用性事关<a id="ref-id2089"></a>可靠性。被归因于“操作失误”的服务中断，几乎都伴随着设计欠妥的工具或自动化界面。常见问题包括不合理的默认值、难以理解的标识符、含义模糊的参数名和令人困惑的错误信息。花时间让自动化易懂、易用，是保障可靠性的重要一环。关键系统中的自动化应进行某种形式的用户体验测试。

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

自动化和其他软件一样，需要一定的<a id="ref-id2090"></a>可观测性。操作人员既要看得到整体进展，也要能查看具体步骤的状态，以便自动化出故障时排查。清晰的错误信息、恰当的指标和完备的日志都很重要。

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

人的一个重要局限<a id="ref-id2091"></a>是处理速度远低于计算机。以人为中心设计自动化时，要考虑系统运行得太快会不会压垮操作人员。例如，一种常见做法是把难以自动判断的事项放入待办队列，交由操作人员决定。只要进入队列的速率大幅提高，人工处理就可能跟不上。

<!-- English original
Human slowness can also hide race conditions in complex processes. When automation speeds up one part of the process, it often reveals challenges in another part. Processes and systems may need to be redesigned to work safely again.
-->

人工操作较慢，还可能掩盖复杂流程中的竞态条件。把一部分流程加快以后，另一个环节的问题就可能暴露出来。这时可能需要重新设计流程或系统，才能恢复安全运行。

<!-- English original
Google encountered this challenge when it took an iterative approach in automating the process by which new cloud regions are brought up. As more and more parts of the process were automated, automation that had worked previously started failing due to hidden assumptions about the order and timing of the steps in the automation. As a result, the process had to be redesigned.
-->

Google 在逐步自动化新云区域的启用流程时，就遇到了这种问题。随着越来越多的环节实现自动化，原来运行正常的自动化开始失效，因为流程对各步骤的先后顺序和时机有一些隐含假设。为此，团队不得不重新设计整个流程。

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

构建自动化时，SRE 工程师要考虑<a id="ref-id2092"></a>团队的技能水平、经验和其他相关因素。无论采用新的序列化格式来存储配置数据，还是新的授权系统，只要自动化引入了新技术，团队的每位成员都得学习。通常，临时组建或人员变动频繁的团队不适合引入需要大量培训和较长上手时间的自动化。

<!-- English original
Just as automation may force processes and systems to change, it can lead to changes in the makeup of your team and how it interacts. As mentioned in the sidebar [“The Ironies of Automation”](#ref-ch13_lessons_from_the_ironies_of_automaton_by_lisanne_bainbridge), automation creates new work in the form of monitoring and repairing it, so the team must include people with those skills. As automation makes systems more complex, teams may also find that they need clear escalation paths so less experienced engineers can easily <a id="ref-id2093"></a>loop in those with more expertise.
-->

自动化可能迫使流程和系统作出改变，也可能改变团队的人员构成和协作方式。正如[“自动化的反讽”](#ref-ch13_lessons_from_the_ironies_of_automaton_by_lisanne_bainbridge)所说，自动化会带来监控和修复它的新工作，团队需要有人具备相应技能。随着自动化让系统变得更复杂，团队可能还需要明确的问题升级路径，让经验较少的工程师能轻松<a id="ref-id2093"></a>请到更有经验的人参与处理。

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

第一版讨论琐碎事务和自动化时，侧重界定核心概念、阐明指导原则。本章列出了团队评估自身情况时需要权衡的实际因素。把成本收益分析纳入决策时，要留意技能退化、产生新的工作类型等次生影响。一支能为业务创造价值的 SRE 团队，知道*该用什么工具*，也知道*什么时候该用*。在不确定的情况下也能把工作做好，是 Google 重视的一种能力。即使是“这件事应该自动化吗？”这样看似简单的问题，也可能引出意料之外的答案。

<!-- English original
## Notes
-->

## 注释

<!-- English original
<a id="ref-id2040"></a>
<sup>[1](#ref-id2040-marker)</sup> Lisanne Bainbridge, [“Ironies of Automation”](https://oreil.ly/5VSuj), *Automatica* 19, no. 6 (1983): 775–79.
-->

<a id="ref-id2040"></a>
<sup>[1](#ref-id2040-marker)</sup> Lisanne Bainbridge, [“Ironies of Automation”](https://oreil.ly/5VSuj), *Automatica* 19, no. 6 (1983): 775–79.

<!-- English original
<a id="ref-id2042"></a>
<sup>[2](#ref-id2042-marker)</sup> There is a mathematical trade-off between false positives and true positives whenever a static threshold is established (which is typical in automation). Therefore, in the face of ambiguous signals, there is a mathematically required increase in manual intervention and system tuning (and thus maintenance). Maintenance costs are rarely properly accounted for in cost-benefit analysis, so any factor that increases maintenance costs will almost always increase hidden costs that were already not properly accounted for. For more information, see Sachidanandam Sakthivel, [“A Critical Review of Cost-Benefit Analysis for Business Software Investments”](https://oreil.ly/inhe_), *American Journal of Business* 38, no. 4 (2023): 229–47.
-->

<a id="ref-id2042"></a>
<sup>[2](#ref-id2042-marker)</sup> 使用固定阈值时，误报（假阳性）与正确检出（真阳性）之间存在数学上的权衡。自动化往往采用这样的阈值。因此，当信号含义不明确时，从数学上说，所需的人工干预和系统调优必然增多，维护工作量也随之增加。成本收益分析很少充分计入维护成本。因此，凡是使维护更费力的因素，几乎都会增加原本就未计足的隐性成本。详见 Sachidanandam Sakthivel, [“A Critical Review of Cost-Benefit Analysis for Business Software Investments”](https://oreil.ly/inhe_), *American Journal of Business* 38, no. 4 (2023): 229–47.

<!-- English original
<a id="ref-id2056"></a>
<sup>[3](#ref-id2056-marker)</sup> In comparison to GFE (2005), GSLB (2008), and Maglev (2009), discussed in [Chapter 11 of *The Site Reliability Workbook*](https://sre.google/workbook/managing-load), which are old enough to drive a car and vote in some jurisdictions.
-->

<a id="ref-id2056"></a>
<sup>[3](#ref-id2056-marker)</sup> 这里的“较新”是相对于 GFE（2005 年）、GSLB（2008 年）和 Maglev（2009 年）来说的。按有些地区的年龄规定，这些老系统的年龄都已达拿驾照或参与投票的门槛。参见[《SRE 实践手册》第 11 章](https://sre.google/workbook/managing-load)。

<!-- English original
<a id="ref-id2057"></a>
<sup>[4](#ref-id2057-marker)</sup> For more on multi-single-tenant architecture, see Jennifer Mace, [“Multi-Single-Tenant Architectures in Cloud”](https://oreil.ly/GhGO7), O’Reilly Content, January 7, 2020.
-->

<a id="ref-id2057"></a>
<sup>[4](#ref-id2057-marker)</sup> 关于多套单租户实例的架构，参见 Jennifer Mace 的[“Multi-Single-Tenant Architectures in Cloud”](https://oreil.ly/GhGO7)，O’Reilly Content，2020 年 1 月 7 日。

<!-- English original
<a id="ref-id2058"></a>
<sup>[5](#ref-id2058-marker)</sup> Not to be confused with Kubernetes pods. Google is a big place, and naming collisions are unfortunately common. Sorry!
-->

<a id="ref-id2058"></a>
<sup>[5](#ref-id2058-marker)</sup> 请区分这里的 Pod 和 Kubernetes 的 Pod。Google 规模很大，不同的项目难免会用上同一个名字。

<!-- English original
<a id="ref-id2059"></a>
<sup>[6](#ref-id2059-marker)</sup> This feat is difficult to accomplish.
-->

<a id="ref-id2059"></a>
<sup>[6](#ref-id2059-marker)</sup> 要做到这一点可不容易。

<!-- English original
<a id="ref-id2060"></a>
<sup>[7](#ref-id2060-marker)</sup> A notable example is that the size of our inputs broke our Mixed Integer Programming capacity solver.
-->

<a id="ref-id2060"></a>
<sup>[7](#ref-id2060-marker)</sup> 一个典型例子是，输入规模太大，导致我们的混合整数规划容量求解器无法工作。

<!-- English original
<a id="ref-id2061"></a>
<sup>[8](#ref-id2061-marker)</sup> For example, Autocap is a tool that is supposed to do automated capacity management, and to this day we have not managed to make it successfully work for us in this context.
-->

<a id="ref-id2061"></a>
<sup>[8](#ref-id2061-marker)</sup> 例如，Autocap 是用来自动管理容量的工具。直到今天，我们也没能让它在这个场景下正常工作。

<!-- English original
<a id="ref-id2068"></a>
<sup>[9](#ref-id2068-marker)</sup> For an in-depth discussion of toil, see [Chapter 5 in the first edition of this book](https://sre.google/sre-book/eliminating-toil) and [Chapter 6 in *The Site Reliability Workbook*](https://sre.google/workbook/eliminating-toil).
-->

<a id="ref-id2068"></a>
<sup>[9](#ref-id2068-marker)</sup> 关于琐碎事务的深入讨论，参见[本书第一版第 5 章](https://sre.google/sre-book/eliminating-toil)和[《SRE 实践手册》第 6 章](https://sre.google/workbook/eliminating-toil)。

<!-- English original
---

[← Previous](13-00-Part-IV-Infrastructure-Design.md) · [Contents](00-00-Contents.md) · [Next →](14-Testing.md)
-->
