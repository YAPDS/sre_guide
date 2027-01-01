{
  "title": "第 3 章　生产环境的发展趋势",
  "heading": "第 3 章　生产环境的发展趋势",
  "weight": 11,
  "translationKey": "sre-2e/03-trends-in-production",
  "original": false,
  "math": false,
  "previous": "02-the-value-of-reliability",
  "following": "04-00-part-ii-sociotechnical-foundations"
}

> **机器翻译**：本页为机器翻译初稿，部分内容已校订。 [参与人工审校](https://github.com/YAPDS/sre_guide/issues/11)

<!-- English original
# Chapter 3. Trends in Production
-->


<!-- English original
<a id="ref-ch03"></a>
-->

<a id="ref-ch03"></a>

<!-- English original
*By Derek Remund, Garrett Plasky, and Roman Seibel<br> with David Grizzanti, Faraz Khan, Nick Soda, Oleg Klyudt, Pereira Braga, Pim van Pelt, Saurabh Phaltane, Garrett Holthaus, and Carmela Quinito*
-->

*作者：Derek Remund、Garrett Plasky、Roman Seibel<br>协作者：David Grizzanti、Faraz Khan、Nick Soda、Oleg Klyudt、Pereira Braga、Pim van Pelt、Saurabh Phaltane、Garrett Holthaus、Carmela Quinito*

<!-- English original
When the first edition of this book was published in 2016, production infrastructure at Google differed significantly from that of other businesses. We provided an examination of production at Google and discussed trends appearing in the industry at large. Since then, concepts like pervasive containerization, user-centric observability, and universal production platforms have led to widespread fundamental changes in the table stakes for running modern software at scale.
-->

本书第一版于 2016 年出版时，Google 的生产基础设施与其他企业有很大不同。我们审查了 Google 的生产情况，并讨论了整个行业中出现的趋势。此后，普遍集装箱化，用户中心可观测性，通用生产平台等概念，导致在台标上广泛根本性地改变大规模运行现代软件的利害关系。

<!-- English original
The timing of Google’s founding and its subsequent growth rate may have led the company to be a first mover in developing many technologies and patterns that have since become widely adopted, or at least accepted as useful methods. However, much of this sea change should be credited to the efforts of myriad engineers across industries and the globe. It’s worth recognizing that evolution, both as a checkpoint in how far we’ve come and as a bellwether of where we’re headed.
-->

Google 的创立时间和随后的增长率可能已经使公司成为开发许多技术和模式的第一推动者，这些技术和模式后来被广泛采用，或者至少被接受为有用的方法。然而，这一海洋变化的大部分应归功于各行业和全球众多工程师的努力。值得一提的是，既作为我们所走的路程的检查站，也作为我们所要前往的地方的钟声。

<!-- English original
<a id="sec-1"></a>
-->

<a id="sec-1"></a>

<!-- English original
## The Cloud Computing Era
-->

## 云计算时代

<!-- English original
Cloud computing is<a id="ref-cldcomp"></a> here to stay; that much is certain. For organizations that have made the shift, cloud computing has eliminated traditional headaches like server procurement lead times, locally available energy, and the zero-sum negotiations for limited hardware resources. However, this transition from physical to logical constraints is not a panacea. Instead, it introduces new operational challenges, including the translation of capacity planning into financial engineering, the upward shift of abstraction boundaries via managed services, and the necessity of shared state.
-->

云计算是<a id="ref-cldcomp"></a>在这里留下的，这很确定。对于已经转变的组织，云计算已经消除了服务器采购前期，本地可用的能量等传统头痛，以及有限硬件资源的零和谈判。然而，从物理限制向逻辑限制的这种过渡并不是万灵药。相反，它提出了新的业务挑战，包括将容量规划转化为金融工程，通过管理服务向上转移抽象边界，以及共享状态的必要性。

<!-- English original
While the elasticity of the public cloud has enabled organizations to scale at a velocity that was previously infeasible, successfully navigating this paradigm shift requires more than just moving workloads; it requires adapting the core SRE toolkit to a world of variable costs and externalized control planes. Although Google predates cloud computing as we know it today, the organization has arguably had a cloud computing mindset from the beginning.
-->

虽然公共云的弹性使得各组织能够以以前不可行的速度规模化，但成功导航这种范式转变需要的不仅仅是转移工作量；它需要使核心 SRE 工具包适应可变成本和外部化控制飞机的世界。虽然 Google 早于今天的云计算，但该组织从一开始就具有云计算思维。

<!-- English original
The challenges of managing large, distributed systems are common across industries and verticals, even as the failure modes have changed—shifting from localized hardware faults to complex, emergent failures in shared state and global control planes. Despite this, the core SRE mission of ensuring reliable, scalable systems <a id="ref-id1103"></a>remains the same.
-->

管理大型分布式系统的挑战在不同的行业和纵向是常见的，即使失败模式已经改变——从局部硬件断层转变为在共享状态和全球控制平面中出现的复杂故障。尽管如此，确保可靠，可扩展的系统<a id="ref-id1103"></a>的核心 SRE 任务依然不变。

<!-- English original
<a id="sec-2"></a>
-->

<a id="sec-2"></a>

<!-- English original
### Capacity Management 2.0
-->

### 容量管理 2.0

<!-- English original
The nature of <a id="ref-id1104"></a><a id="ref-id1105"></a><a id="ref-id1106"></a>capacity planning has evolved from a hardware procurement waterfall into a continuous exercise in financial engineering. Long-term planning is no longer about physical arrival dates but about judicious spending—ensuring just-in-time (JIT) elasticity for known spikes (such as Black Friday/Cyber Monday) rather than carrying idle capital expenditure (CapEx)<a id="ref-id1107"></a> for the remaining 51 weeks of the year.
-->

<a id="ref-id1104"></a> <a id="ref-id1105"></a> <a id="ref-id1106"></a> 容量规划的性质已经从硬件采购瀑布演变成金融工程的连续演练。长期规划不再涉及实际抵达日期，而是涉及明智的开支——确保及时（JIT）对已知的高峰（如黑色星期五/周一）具有弹性，而不是在当年剩下的 51 周内承担闲置资本支出（CapEx）<a id="ref-id1107"></a>。

<!-- English original
Without careful management, organizations often find they have merely traded predictable CapEx for highly volatile <a id="ref-id1108"></a><a id="ref-id1109"></a>operating expenditure (OpEx). This has given rise to<a id="ref-id1110"></a> FinOps,<sup><a id="ref-id1111-marker"></a>[1](#ref-id1111)</sup> a discipline that applies SRE concepts—such as automation and customer-centric monitoring—to the intersection of reliability, capacity, and cost. Within this framework, SREs manage capacity through explicit cost versus availability trade-offs, balancing the stability of long-term commitments against the high-discount but inherently ephemeral nature of spot instances.
-->

各组织如果没有认真的管理，往往发现它们只是交易了可预见 CapEx，以支付高度波动的<a id="ref-id1108"></a> <a id="ref-id1109"></a>业务支出（OpEx）。这导致<a id="ref-id1110"></a> FinOps，<sup><a id="ref-id1111-marker"></a>[1](#ref-id1111)</sup>是一个学科，应用 SRE 概念——例如自动化和以客户为中心的监控——来交叉可靠性、能力和成本。在这一框架内，SRE 通过明确的成本与可用性的权衡来管理能力，平衡长期承诺的稳定性与现场事件高贴现但固有的短暂性。

<!-- English original
<a id="sec-3"></a>
-->

<a id="sec-3"></a>

<!-- English original
### Managed Services and Open Standards
-->

### 托管服务与开放标准

<!-- English original
The proliferation<a id="ref-id1112"></a><a id="ref-id1113"></a> of managed services—including but not limited to infrastructure as a service (IaaS), platform as a service (PaaS), function as a service (FaaS), and database as a service (DBaaS) offerings—has shifted the boundary of abstraction upward. SREs can now delegate the operational lifecycle of infrastructure primitives such as disk firmware, hypervisor patching, or base database engines to their cloud provider. This allows teams to refocus their engineering effort on higher-order reliability concerns, architectural robustness, and complex failure modes that are unique to their business logic.
-->

<a id="ref-id1112"></a> <a id="ref-id1113"></a> 管理服务的扩散——包括但不限于基础设施作为一种服务（IaaS）、平台作为一种服务（PaaS）、功能作为服务（FaaS）和数据库作为一种服务（DbaaS）——已经将抽象的界限向上转移。SRE 现在可以将软盘固件，超视星等原始基础设施的操作寿命周期，或基础数据库引擎委托给它们的云端提供者。这使得团队能够重新将工程工作重心放在更高的排序可靠性问题，建筑坚固性，以及复杂的故障模式上，这些模式是其业务逻辑所特有的。

<!-- English original
This acceleration is bolstered by <a id="ref-cldcmp_opstnd"></a><a id="ref-opstnds"></a>open standards like Kubernetes and OpenTelemetry, which have brought the industry closer to the “write once, run anywhere” dream. By adhering to these standards, SREs can mitigate some of the risks of vendor lock-in, maintaining the flexibility to move workloads across providers and products as cost or reliability requirements <a id="ref-id1114"></a><a id="ref-id1115"></a>shift.
-->

这种加速得到了<a id="ref-cldcmp_opstnd"></a> <a id="ref-opstnds"></a>等开放标准的支持，如 Kubernetes 和 OpenTeleometry 使业界更接近于“写一次，跑到任何地方”的梦想。SRE 遵守这些标准，可以减轻供应商锁定的某些风险，保持灵活性，随着成本或可靠性要求<a id="ref-id1114"></a> <a id="ref-id1115"></a>的转移，在供应商和产品之间转移工作量。

<!-- English original
<a id="sec-4"></a>
-->

<a id="sec-4"></a>

<!-- English original
### Shared State
-->

### 共享状态

<!-- English original
Cloud native<a id="ref-id1116"></a><a id="ref-id1117"></a><a id="ref-id1118"></a> necessitates a new mental model for troubleshooting: shared state. When a service<a id="ref-id1119"></a> fails, the immediate question is no longer just “What changed in my code?” but “Is it you or is it me?” Navigating this shift requires organizations to treat vendors as partners, where service level agreements (SLAs) are merely the starting point. Successful partnerships prioritize integrated operations, relying on shared context between organizations and their cloud providers. While the specifics of this partnership vary, shared state via customer-specific service health dashboards and integrated telemetry are just a few of the burgeoning trends. The cloud provider’s control plane effectively becomes an extension of the organizations’ own infrastructure, making transparency and state sharing—unnecessary in more traditional vendor relationships—more important.
-->

Cloud 本土<a id="ref-id1116"></a> <a id="ref-id1117"></a> <a id="ref-id1118"></a>需要一个新的排除故障的心理模型：共享状态。当服务<a id="ref-id1119"></a>失败时，眼前的问题不再是“我的代码有什么变化？” 而是“是你还是是我？”。指导这一转变需要各组织将供应商视为伙伴，服务等级协议（SLA）只是起点。成功的伙伴关系将综合业务列为优先事项，依靠各组织与其云层提供者之间的共同环境。虽然这种伙伴关系的具体细节各不相同，但通过客户特定服务保健仪表板和综合遥测技术共享状态只是一些新兴趋势。云层提供者的控制飞机实际上成为各组织本身基础设施的延伸，使透明度和国家共享成为较传统的供应商关系中不必要的，因而更为重要。

<!-- English original
<a id="sec-5"></a>
-->

<a id="sec-5"></a>

<!-- English original
## Infrastructure Trends
-->

## 基础设施的发展趋势

<!-- English original
A decade ago, <a id="ref-infrstr_trnds"></a>production was a “virtual machine–first” world. While the industry was <a id="ref-id1120"></a><a id="ref-id1121"></a>beginning to consider containers, the primary unit of compute remained the virtual machine (VM)—often managed as a pet-like entity with a long lifespan.<sup><a id="ref-id1122-marker"></a>[2](#ref-id1122)</sup> Infrastructure was a rigid fortress. Provisioning was achieved through convoluted configuration management scripts that sought to bring order to a collection of discrete virtual boxes. Reliability was intrinsically tied to the health of these boxes and their connecting pipes—static firewalls and load balancers that required manual coordination.
-->

十年前，<a id="ref-infrstr_trnds"></a>生产是一个“虚拟机器第一”世界。虽然该行业是<a id="ref-id1120"></a> <a id="ref-id1121"></a>开始考虑集装箱，但计算的主要单位仍然是虚拟机（VM）——通常作为一个寿命较长的宠物类实体管理。 <sup><a id="ref-id1122-marker"></a>[2](#ref-id1122)</sup>基础设施是一个僵硬的堡垒。提供是通过曲折的配置管理脚本实现的，这些脚本力求给一组离散的虚拟盒带来秩序。可靠性与这些箱及其连接管道的健康状况——需要人工协调的静态防火墙和负载均衡——有着内在的联系。

<!-- English original
Consider the typical enterprise deployment of 2016: an application lived on a specific set of VMs, with storage locally attached or mapped via a complex storage area network (SAN). These were proprietary, vendor-specific subsystems run by specialized roles with limited functional overlap and a tendency to lack holistic ownership of the entire production system. Issues with network, storage, or compute required dedicated attention from people with the requisite skills. If the underlying hardware failed, the proverbial fortress crumbled. The operations engineer’s primary battle was against configuration drift and the fragility of long-lived, stateful instances, with rather basic tools for understanding and troubleshooting failures in low-observability environments.
-->

考虑 2016 年的典型企业部署：一个应用程序生活在一个特定的 VMs 集上，通过复杂的存储区域网络（SAN）将存储器局部附着或映射。这些系统是专有的、供应商特有的子系统，由职能重叠有限的专门作用管理，而且整个生产系统往往缺乏整体所有权。网络、存储或计算方面的问题需要具备必要技能的人给予专门关注。如果基础硬件失败，谚语中的堡垒就崩溃了。操作工程师的主要战斗是对抗配置漂移和长期状态事件的脆弱性，在低可观测性的环境中，有相当基本的理解和排除故障的工具。

<!-- English original
The last 10 years marked a fundamental transition from *server-centric* to *workload-centric* architectures. The rise of cloud computing enabled—or some may say necessitated—this transition. We moved away from the fortress model toward a more fluid, decomposed system, with the standard unit of production shifting from VMs toward containerized microservices and ephemeral functions. This was not just a change in packaging; it was a shift in the unit of reliability.
-->

过去十年标志着从*以服务器为中心的*到*以工作量为中心的*建筑的根本过渡。云计算能力的上升——或者有些人可以说是必需的——这种转变。我们从堡垒模式转向更流畅、更腐烂的系统，标准生产单位从 VMs 转向集装箱化的微服务和电平功能。这不仅仅是包装的变化，而是可靠性单位的变化。

<!-- English original
This decade saw three critical architectural decouplings:
-->

这十年中，发生了三个关键的建筑脱钩：

<!-- English original
**Compute abstraction**
-->

**计算抽象**

<!-- English original
Orchestrators<a id="ref-id1123"></a> moved the focus from “where the server is” to “what the workload needs.” Infrastructure became a (seemingly) elastic resource pool. For example, a modern streaming service no longer manages a video encoder server; it manages a pool of encoding tasks that burst across thousands of temporary containers that shrink or even disappear the moment the work is done or demand has declined, without manual intervention.
-->

运行器<a id="ref-id1123"></a>将焦点从“服务器所在”转移到“工作量需求 ”。基础设施变成了（似乎）弹性资源库。基础设施的功能是“在服务器所在的地方 ”。例如，现代的流线服务不再管理视频编码器服务器；它管理着一串在工作完成或需求下降时会冲破数千个临时容器的编码任务，这些任务会缩小甚至消失，而无需人工干预。

<!-- English original
**Storage-compute separation**
-->

**储存计算分离**

<!-- English original
The tether<a id="ref-id1124"></a> between processing power and data persistence broke. Traditional monolithic databases are increasingly being replaced by distributed, globally consistent systems, with widespread adoption of architectures where data lives independently of the engines that query it. Modern data warehouses exemplify this: you can scale your compute to scan a petabyte of data in seconds, then shut it down completely while the data remains cost-effectively deposited in an underlying object storage layer. This decoupling removed the preallocation tax that plagued earlier production systems, where engineers had to actively plan storage sizes for certain applications and battle underutilization and out-of-space scenarios that could paralyze entire services.
-->

处理功率和数据持久性之间的<a id="ref-id1124"></a>系断。传统的单一数据库正越来越多地被分布式全球一致的系统所取代，广泛采用数据独立于查询引擎的架构。现代数据仓库可以说明这一点：你可以按比例计算，以几秒钟扫描一个微字节的数据，然后完全关闭，而数据则仍然以成本效益高的方式存入一个隐藏在下面的物体存储层中。这种脱钩取消了困扰早期生产系统的预分配税，工程师必须积极计划某些应用的存储大小，并打击使用不足和空间外可能使整个服务瘫痪的情况。

<!-- English original
**Software-defined connectivity**
-->

**软件定义的连通性**

<!-- English original
Networking <a id="ref-id1125"></a>evolved from static IP-based routing to identity-driven and software-defined data planes. Advancements in kernel-level extensibility transformed the operating system from a black box into an instrumentable environment. High-scale platforms now use these advancements to perform sophisticated packet filtering and observability directly within the host’s privileged execution layer, allowing faster and more secure deployment cycles and avoiding the overhead of traditional networking stacks and dependency on vendor or OS-level patches while gaining centralized control. The network is no longer just “plumbing”; it is an active, observable, and policy-enforcing layer of the application itself.
-->

网络<a id="ref-id1125"></a>从基于静态 IP-的路由演变为身份驱动和软件定义的数据平面。内核级扩展性的进步将操作系统从黑盒转变为可仪器的环境。高尺度平台现在利用这些进步，直接在主机的特权执行层内进行精密的包过滤和可观测性，从而可以更快更安全的部署循环，避免传统网络堆栈的间接费用，避免依赖供应商或 OS-级补丁，同时获得集中控制。该网络不再仅仅是“发光”的，而是应用本身的一个活跃、可观察和政策强化的层。

<!-- English original
As we look to the coming years, we anticipate a further decoupling of the application from its execution environment. The industry is moving toward universal runtimes—portable, sandboxed, and highly efficient code that can run across a continuum of execution environments, from massive datacenters to personal devices and low-resource edge hardware. This execution model relies on standardized interfaces for isolated compute with a minimal footprint, extending the principles and benefits of containers.
-->

在我们展望今后几年时，我们预计该申请将进一步与其执行环境脱钩。业界正走向普遍运行的便携式、沙盒式和高效的代码，这些代码可以贯穿一系列的执行环境，从大规模数据中心到个人装置和低资源边缘硬件。这种执行模式依赖于标准化的接口，用于最小足迹的孤立计算，扩展了容器的原则和好处。

<!-- English original
This technological shift is being shaped by two emerging constraints:
-->

这种技术转变正受到两个新出现的制约因素的影响：

<!-- English original
**Digital sovereignty**
-->

**数字主权**

<!-- English original
Workloads <a id="ref-id1126"></a>are increasingly subject to *geopatriation*—the dynamic <a id="ref-id1127"></a>partitioning of systems across regional zones to satisfy complex regulatory and residency requirements. For SRE, this means managing a fragmented global landscape where a single service might exist in 10 different jurisdictions, each with its own local compliance and residency requirements.
-->

<a id="ref-id1126"></a>的工作量越来越受到*地理分布*的制约——在跨区域区间对系统进行动态<a id="ref-id1127"></a>分拆，以满足复杂的监管和居住要求。SRE，这意味着管理一个零散的全球格局，在 10 个不同的管辖区可能存在单一服务，每个管辖区都有自己的当地遵守和居住要求。

<!-- English original
**Autonomous self-optimization**
-->

**自主自我优化**

<!-- English original
We’re seeing <a id="ref-id1128"></a>the start of a move toward resource-aware systems, and we expect future production systems to utilize reasoning control loops to interpret high-level intent. Instead of an SRE consciously tuning a scaling policy, the system will balance application performance against real-time variables like energy availability and other unit economics. A system might automatically migrate nonurgent background tasks to a datacenter with abundant resources, or throttle performance to stay within a specific financial budget.
-->

我们正看到<a id="ref-id1128"></a>开始向资源意识系统移动，我们期望未来的生产系统利用推理控制循环来解释高层意图。系统将不但没有自觉调整一个 SRE 缩放政策，反而会平衡应用性能与能源可用性等实时变量和其他单位经济学。系统可能自动将非紧急背景任务转移到资源丰富的数据中心，或节流性能，以保持在具体的财务预算范围内。

<!-- English original
For the next generation of SREs, the <a id="ref-id1129"></a>challenge will shift from resource allocation to policy governance. The role is no longer about keeping the fortress standing but about defining the high-level constraints that allow a self-optimizing, geodistributed system to maintain its own equilibrium.
-->

对于下一代 SRE，<a id="ref-id1129"></a>的挑战将从资源分配转向政策治理。其作用不再是要塞的固定状态，而是确定高层次的制约因素，使一个自我优化的地理分布系统能够维持自身的平衡。

<!-- English original
<a id="sec-6"></a>
-->

<a id="sec-6"></a>

<!-- English original
## The Evolution of Production Platforms
-->

## 生产平台的演变

<!-- English original
Previously, the interface <a id="ref-id1130"></a><a id="ref-id1131"></a>between development and production was largely defined by human-mediated gates. Production was a protected territory, accessed primarily through ticket-based requests and manual handovers. Platforms, where they existed, were often fragmented collections of bespoke scripts and static documentation. To an engineer in 2010, provisioning a service often meant entering a request into a service desk queue and waiting days—or weeks—for a specialized operations team to manually configure a virtual slice of hardware.
-->

此前，开发与生产之间的<a id="ref-id1130"></a> <a id="ref-id1131"></a>接口主要是由人媒的门来定义的。生产是受保护的领土，主要通过票务申请和人工移交进入。存在平台的地方往往零散地收集了有发言的文字和静态文件。2010 年，对一名工程师来说，提供服务往往意味着将请求输入服务台排队和等待日（或数周），以便专门操作团队手动配置虚拟硬件。

<!-- English original
In that era, the platform was not a product developers could use to bring their features into production—that was a complex and lengthy process involving physical runbooks and serious operational friction. The operations-focused roles often functioned as a human bridge, manually compensating for the lack of standardized tooling to ensure that software survived the transition to production. This created a “wall of confusion” where developers understood the code and operators understood the environment, but neither had a unified view of the system’s health.
-->

在那个时代，该平台不是一个产品开发者可以用来将自己的特性带入生产过程——这是一个复杂而漫长的过程，涉及物理的运行本和严重的操作摩擦。以业务为重点的作用往往发挥人与人之间的桥梁作用，人工弥补了缺乏标准化工具，以确保软件在向生产过渡期间幸存下来。这造成了“混乱墙”，使开发人员理解代码，操作人员理解环境，但两者对系统的健康都没有统一的看法。

<!-- English original
<a id="sec-7"></a>
-->

<a id="sec-7"></a>

<!-- English original
### The Rise of the Self-Service Ecosystem (2016–2026)
-->

### 自助服务生态系统的兴起（2016—2026 年）

<!-- English original
The subsequent decade saw the platform transform into a comprehensive system that could be used as a product that took inputs, such as (compiled) code and configuration instructions, and placed them into production environments. As systems grew in complexity, it became clear that “you build it, you run it” was unsustainable if every developer had to be an expert in the entire infrastructure stack. To combat this rising cognitive load, organizations moved toward internal developer platforms.
-->

随后的十年中，该平台转变成一个综合系统，可用作一种利用（编译）代码和配置指令等投入的产品，并将其投入生产环境。随着系统日益复杂，显然，如果每个开发者都必须是整个基础设施堆积的专家，那么“你建造，你运行”是不可持续的。为了对抗这种不断上升的认知负荷，组织向内部开发商平台移动。

<!-- English original
This shift represented a <a id="ref-id1132"></a><a id="ref-id1133"></a>move toward the *golden path*—a standardized, automated workflow that abstracts away underlying complexity while providing built-in safety, inherent documentation, and robustness to unintentional errors like typos or misspellings. Instead of a ticket, the developer’s primary interface became a self-service portal or a set of unified APIs. Consider the mental picture of a vending machine: the developer selects a preconfigured template (an operating system, a web server, a runtime environment, an application framework, and a database), and the platform dispenses a production-ready instance that includes monitoring, security logging, and backup policies by default.
-->

这一转变代表了<a id="ref-id1132"></a> <a id="ref-id1133"></a>向*黄金路径*的转变——一种标准化的自动化工作流程，它既可以消除基本的复杂性，同时又能为诸如打字或打错拼等无意错误提供内在的安全、内在文件以及坚固性。开发商的主界面不是一张票而是一个自助门户或一套统一的 API。考虑自动售票机的心理图：开发者选择一个预配置模板（操作系统，网络服务器，运行时环境，应用程序框架，以及数据库），平台会默认地放出一个生产准备实例，包括监控，安全记录，以及备份政策。

<!-- English original
This era marked a shift in the unit of governance. We moved away from auditing individual human actions toward building systemic guardrails. Operational roles transformed into what we understand as the SRE role today and rescoped to platform architecture, focusing on embedding reliability and security directly into the shared substrate. By *shifting left* these operational concerns, platforms allowed developers to move faster without increasing the risk of a catastrophic failure. Reliability was no longer checked at the end of a release cycle; it became a baseline property of the platform itself.
-->

这一时代标志着治理单位的转变。我们不再审计个人行为，而是建立系统的警戒设施。业务角色转变成我们今天所理解的 SRE 角色，并重新被看穿到平台架构，专注于将可靠性和安全性直接嵌入共享的底物中。由*左转*这些操作关注，平台允许开发者在不增加灾难性故障风险的情况下更快移动。发布周期结束时不再检查可靠性；它成为平台本身的基准属性。

<!-- English original
<a id="sec-8"></a>
-->

<a id="sec-8"></a>

<!-- English original
### The Trend Toward Intent-Based Coordination Systems
-->

### 向基于意图的协调系统演进

<!-- English original
As we look<a id="ref-prodplat_evolv_inbsd"></a> toward the immediate horizon—the next few years after the publication of this book—we observe early movements to evolve the platform from a collection of “vending machine” services into a more integrated coordination layer. The industry is beginning to experiment with intent-based patterns, where the emphasis shifts from selecting specific implementation details to declaring a desired state. In this model, rather than manually configuring individual scaling policies or database types, an engineer might define broader objectives, such as latency targets for a specific region or strict budgetary constraints. The platform then reconciles these goals with the available infrastructure via mechanisms like tier selection, resource isolation, or workload migration and performance throttling.
-->

当我们展望<a id="ref-prodplat_evolv_inbsd"></a>走向眼前——这本书出版后的今后几年——时，我们看到早期的动向，即从收集的“售货机”服务演变成一个更加综合的协调层。业界开始尝试基于意图的模式，其重点从选择具体实施细节转向宣布理想状态。在这个模式中，工程师可能不是手工配置个人的缩放政策或数据库类型，而是界定更广泛的目标，例如针对特定区域的延迟目标或严格的预算限制。平台然后通过分级选择、资源隔离、工作量迁移和业绩限制等机制，将这些目标与现有基础设施相协调。

<!-- English original
This transition is currently being shaped by three emerging areas of focus:
-->

目前，这一过渡正由三个新出现的重点领域决定：

<!-- English original
**Adaptive signal filtering**
-->

**适应性信号过滤**

<!-- English original
To combat the <a id="ref-id1134"></a>overwhelming noise of modern telemetry, there is an increasing effort to move away from static dashboards toward interfaces that prioritize information based on the current operational context, like context-aware debuggers and analysis tools. The goal is to surface only the most critical signals of a system’s state required for human decision making at any given moment, and thus further minimize time to diagnosis.
-->

为了打击现代遥测法的<a id="ref-id1134"></a>压倒性噪音，人们日益努力从静态仪表板转向基于当前操作背景的信息优先化的界面，如上下文知解调器和分析工具。目的是在任何特定时刻只显示一个系统状态的最关键信号，以作出人类决策，从而进一步减少诊断的时间。

<!-- English original
**Embedded regulatory logic**
-->

**嵌入式监管逻辑**

<!-- English original
As the <a id="ref-id1135"></a><a id="ref-id1136"></a>global landscape fragments, future platforms are expected to incorporate compliance and data residency rules directly into the deployment workflow. This treats legal and geographic constraints not as an afterthought but as a foundational part of the system’s intent.
-->

由于<a id="ref-id1135"></a> <a id="ref-id1136"></a>全球景观碎片，预计未来的平台将直接将遵守规则和数据驻留规则纳入部署工作流程。这不把法律和地域限制当作是事后考虑，而是作为系统意图的基础部分。

<!-- English original
**Resource and sustainability constraints**
-->

**资源和可持续性方面的制约因素**

<!-- English original
We see <a id="ref-id1137"></a><a id="ref-id1138"></a>an emerging trend where carbon intensity, energy costs, and availability are treated as primary engineering constraints. This suggests a future where platforms might assist in rebalancing workloads based on the availability of energy or shifting regional power costs.
-->

我们认为<a id="ref-id1137"></a> <a id="ref-id1138"></a>是一个新兴趋势，即碳强度、能源成本和可用性被视为主要工程限制。这表明，今后平台可以帮助根据能源的可用性调整工作量，或改变区域电力成本。

<!-- English original
This suggests that the SRE role may soon evolve from building golden paths to defining the constraints and objective functions that guide the platform’s decision making—in other words, toward high-level policy governance. In this view, success is less about the uptime of individual components and more about the platform’s ability to maintain a stable equilibrium, balancing performance, cost, and compliance in an increasingly <a id="ref-id1139"></a>variable global environment.
-->

这表明，SRE 的作用可能很快从建立黄金道路演变为界定制约和客观职能，指导平台的决策，换句话说，转向高层政策治理。如此看来，成功与其说是单个部件的成熟时间，不如说是平台在日益变化不定的全球<a id="ref-id1139"></a>环境中维持稳定平衡、平衡性、成本和遵守的能力。

<!-- English original
<a id="sec-9"></a>
-->

<a id="sec-9"></a>

<!-- English original
## From Components to Context
-->

## 从组件到使用场景

<!-- English original
The delegation of infrastructure to <a id="ref-id1140"></a>public cloud providers naturally changes the diagnostic surface area of a system. When the underlying primitives are no longer owned by the enterprise, the focus of observability shifts from the internal health of individual components to the observable interactions between distributed services. Successful organizations acknowledge this shift, pivoting the way they think about their observability tools, processes, and even culture.
-->

将基础设施下放给<a id="ref-id1140"></a>公共云提供商，自然会改变一个系统的诊断表面积。当基础原始物不再为企业所有时，可观测性的焦点从单个组件的内部健康转移到分布式服务之间的可观察到的相互作用。成功的组织承认这一转变，并引导他们思考可观测性工具、进程甚至文化的方式。

<!-- English original
<a id="sec-10"></a>
-->

<a id="sec-10"></a>

<!-- English original
### The Mythical Single Pane of Glass
-->

### 单一监控界面的迷思

<!-- English original
The “single pane of glass”—one tool <a id="ref-id1141"></a><a id="ref-id1142"></a>to rule them all—continues to elude most organizations. The reality is that a multivendor, multicloud landscape necessitates multiple specialized views. The trend has shifted from finding a single tool to adopting open data standards such as OpenTelemetry that allow telemetry of all types to flow across various “panes of glass” without loss of context. However, these standards are still relatively new, and while they are helping make this problem easier to solve, a loss of context between platforms nevertheless persists.
-->

“单一玻璃板”——一个统治这些玻璃板的工具<a id="ref-id1141"></a> <a id="ref-id1142"></a>——继续避开大多数组织。现实是，多 vendor，多云的景观需要多种专业观点。这一趋势已从找到单一工具转向采用开放数据标准，如 OpenTelemetery，允许所有类型的遥测在不丧失上下文的情况下流过各种“玻璃板”。然而，这些标准仍然相对较新，虽然它们有助于使这一问题更容易解决，但平台之间仍然存在着背景上的缺失。

<!-- English original
<a id="sec-11"></a>
-->

<a id="sec-11"></a>

<!-- English original
### Distributed Tracing as a Critical Primitive
-->

### 分布式追踪这一关键基础能力

<!-- English original
In a cloud native<a id="ref-id1143"></a><a id="ref-id1144"></a><a id="ref-id1145"></a> world, even a simple three-tier application may see a single request flow through a dozen distinct service boundaries. As a result, distributed request tracing is becoming a foundational requirement rather than an advanced feature. Identifying what triggered a request to fail in such a distributed system is significantly more difficult without traces and context propagation.
-->

在云原生<a id="ref-id1143"></a> <a id="ref-id1144"></a> <a id="ref-id1145"></a>世界中，即使是简单的三级应用也可能看到单项请求流经过十几个不同的服务界限。因此，分布式请求追查正在成为一种基础要求，而不是一种先进的特征。如果没有痕迹和背景的传播，就更难确定在这种分布式系统中导致失败的要求。

<!-- English original
<a id="sec-12"></a>
-->

<a id="sec-12"></a>

<!-- English original
### Quality over Quantity
-->

### 重质不重量

<!-- English original
The ease of cloud-scale ingestion <a id="ref-id1146"></a><a id="ref-id1147"></a><a id="ref-id1148"></a>has led to a common pitfall: the assumption that a higher volume of metrics leads to better outcomes. As production systems grow more complex, in many ways the systems that monitor them have to as well. It’s easy for engineers to get lost in a sea of signals if they aren’t focused on a more holistic understanding of the system. Modern observability strategies therefore prioritize SLOs as the primary signal for system health, diving into more detailed metrics only as needed to diagnose an objective violation.
-->

云尺度摄入<a id="ref-id1146"></a> <a id="ref-id1147"></a> <a id="ref-id1148"></a>的易性导致常见的陷阱：假设量值较高会导致更好的结果。随着生产系统日益复杂，监控这些系统的系统在许多方面也必须如此。工程师若不专注于更全面了解系统，因此，现代可观测性战略将 SLO 作为系统健康的主要信号列为优先事项，只根据需要潜入更详细的计量标准，以诊断客观违规情况。

<!-- English original
While modern observability platforms have addressed throughput and storage challenges similarly to how cloud computing solved infrastructure scaling, the management of <a id="ref-id1149"></a><a id="ref-id1150"></a>high-cardinality data<sup><a id="ref-id1151-marker"></a>[3](#ref-id1151)</sup> remains a critical discipline. Scaling time-series databases (TSDBs) has gotten easier, but unmanaged cardinality can lead to costly surprises, misunderstandings, and/or degraded user experiences, necessitating continued investment in these platforms.
-->

虽然现代可观测性平台已经解决了与云计算如何解决基础设施规模化类似的吞吐量和存储挑战，但<a id="ref-id1149"></a> <a id="ref-id1150"></a>高基数数据<sup><a id="ref-id1151-marker"></a>[3](#ref-id1151)</sup>的管理仍然是一个关键学科。扩大时间序列数据库（TSDBs）已变得更加容易，但不受管理的核心可导致代价高昂的惊喜、误解和/或用户经历的退化，因此需要继续投资于这些平台。

<!-- English original
<a id="sec-13"></a>
-->

<a id="sec-13"></a>

<!-- English original
### Democratization of Access
-->

### 让更多人能够访问数据

<!-- English original
Today, developers, product managers, and even business analysts can use the same telemetry to make informed <a id="ref-id1152"></a><a id="ref-id1153"></a>decisions. One could even say observability is in its democratization era, thanks in no small part to self-service platforms and cloud computing. Conversely, siloing access to telemetry continues to be a stubborn antipattern that has evolved from previous sociotechnical norms. Silos erected around observability data create an information asymmetry that typically leads to lower-performing teams. While risk-averse security policies may have necessitated these boundaries in the past, the ubiquity of modern identity-aware access controls allows for a more open approach to visibility without compromising security.
-->

如今，开发者，产品管理者，甚至商业分析师都可以使用同样的遥测技术来做出知情的<a id="ref-id1152"></a> <a id="ref-id1153"></a>决定。可以说可观测性正处于民主化时代，这在很大程度上归功于自助平台和云计算。反过来，隔离遥测的获取权仍然是一种顽固的反派，它已经从以前的社会技术规范中演化出来。围绕可观测性数据竖立的 Silos 创造了信息不对称，通常导致表现较低的队伍。虽然过去规避风险的安全政策可能要求有这些界限，但现代身份意识访问控制普遍存在，因此在不损害安全的情况下，可以采取更加开放的可见性方法。

<!-- English original
<a id="sec-14"></a>
-->

<a id="sec-14"></a>

<!-- English original
## Organizations Rethinking Reliability
-->

## 组织如何重新思考可靠性

<!-- English original
For decades, the <a id="ref-met_defrel"></a>gravitational center of reliability in the traditional enterprise was the infrastructure itself. The prevailing philosophy was straightforward: if the servers were up, the network pipes were clear, and the databases were responding, then the system was reliable. We built massive redundancy into hardware layers, obsessed over “five nines” of component availability, and defined success by the uptime of individual boxes.
-->

几十年来，传统企业中的<a id="ref-met_defrel"></a>引力可靠性中心是基础设施本身。流行的哲学是直截了当的：如果服务器上架，网络管线清晰，数据库也响应，那么系统是可靠的。我们把大量冗余制成硬件层，迷恋可用性组件的“五九”，并以单个盒的起动时间来界定成功。

<!-- English original
As earlier sections have explored, this infrastructure-centric view is obsolete at best, actively harmful at worst. Enterprise organizations are accelerating away from focusing solely on the resilience of underlying infrastructure and toward measuring the quality of the actual user experience. This isn’t just a semantic adjustment; it’s a practical necessity driven by the complexity of modern distributed architectures (often simply due to the impacts of internet scale, not just arbitrary design decisions), and it has become the norm rather than the exception. Over the past decade, the call to evolve has been heeded.
-->

正如前面各节所探讨的那样，这种以基础设施为中心的观点充其量已经过时，最坏情况下却非常有害。企业组织正在加速从仅仅注重基本基础设施的韧性到衡量实际用户体验的质量。不仅只是语义上的调整，也是现代分布式建筑复杂（往往只是因为互联网规模的影响，过去十年来，人们一直注意要求发展的呼吁。

<!-- English original
This shift in perspective demands a rigorous reevaluation of the metrics that organizations use to define reliability. Historically, reliability discussions in the enterprise were dominated by two acronyms inherited from the world <a id="ref-id1154"></a><a id="ref-id1155"></a>of business continuity and disaster recovery (BC/DR):
-->

这种观点的转变要求严格重新评估各组织用来确定可靠性的衡量标准。从历史上看，企业中可靠性的讨论主要有两个从世界继承来的缩略语<a id="ref-id1154"></a><a id="ref-id1155"></a> 业务连续性和灾后恢复（BC/DR）：

<!-- English original
**Recovery Time Objective (RTO)**
-->

**恢复时间目标（RTO）**

<!-- English original
How quickly <a id="ref-id1156"></a><a id="ref-id1157"></a>must the system be restored after a failure?
-->

<a id="ref-id1156"></a> <a id="ref-id1157"></a>在失败后必须恢复系统有多快？

<!-- English original
**Recovery Point Objective (RPO)**
-->

**恢复点目标（RPO）**

<!-- English original
How much <a id="ref-id1158"></a>data loss is acceptable during a failure?
-->

失败时 <a id="ref-id1158"></a> 数据损失可接受多少？

<!-- English original
RTO and RPO are crucial metrics for catastrophic scenarios—if an entire datacenter is incinerated, you absolutely need to know your RPO. However, RTO and RPO are increasingly inadequate as primary indicators of operational reliability in modern software systems. These traditional metrics assume binary failure states: the system is either “up” or “down,” and “down” is a disaster requiring recovery. Modern distributed systems rarely fail in a binary fashion. They suffer from *gray failures*: temporary <a id="ref-id1160"></a><a id="ref-id1161"></a>degradation, high-percentile latency spikes, or brownouts where only specific functionality is impaired. RTO has no vocabulary for a system that is 30% slower for 10% of users.
-->

RTO 和 RPO 是灾难性情景的关键衡量标准——如果一个完整的数据中心被焚毁，你绝对需要了解你的 RPO。然而，RTO 和 RPO 作为现代软件系统中操作可靠性的主要指标越来越不足。这些传统的衡量标准假定二元故障是：系统要么是“上”要么是“下”，“下”是一种需要恢复的灾害。现代分布式系统很少以二进制的方式失败。其受*灰色失败*的影响：<a id="ref-id1160"></a> <a id="ref-id1161"></a>暂时退化、高百分率的延迟尖锐或褐色断裂，只有特定的功能受损。RTO 对于一个系统没有词汇，对于 10%的用户来说，这个系统慢了 30%。

<!-- English original
These older approaches are also reactive, not proactive. RTO is a stopwatch that only starts ticking once disaster has struck. It measures how good the organization is at firefighting. Modern SRE seeks to move left, using error budgets to manage risks before they become incidents that require recovery. To do this, we cannot rely on metrics that are divorced from user intent. RTO and RPO act as aggregate metrics for the business but give us little insight into whether we are meeting users’ implicit and explicit expectations. They are often determined by history and organizational politics, rather than through the joint efforts of product, engineering, and operations teams.
-->

这些老办法也是被动的，而不是主动的。RTO 是一种停止观察，它只有在灾难发生时才开始滴答。它衡量了该组织在消防方面的表现。现代 SRE 寻求左移，在风险成为需要恢复的事件之前使用错误预算来管理风险。要做到这一点，我们不能依赖脱离用户意图的衡量标准。RTO 和 RPO 是企业的总尺度，但让我们很少了解我们是否达到了用户的隐含和明确期望。它们往往由历史和组织政治决定，而不是通过产品、工程和作业团队的共同努力。

<!-- English original
This transition is challenging. It requires SREs to deeply understand the business domain, collaborate closely with product owners to identify what actually matters to the user, and implement more sophisticated instrumentation. However, the payoff is immense. By aligning reliability metrics with user experience rather than infrastructure resilience, SRE teams can go beyond defending infrastructure and start defending the business value those systems are meant to provide. Organizations are waking up to this reality, and the trend is accelerating. The ability to measure and report on SLOs has become a <a id="ref-id1162"></a>fundamental expectation of modern production platforms.
-->

这一过渡具有挑战性。它要求 SRE 深刻理解业务领域，与产品所有人密切合作，确定对用户实际重要的，并实施更复杂的仪器化。然而，回报是巨大的。SRE 团队通过将可靠性指标与用户体验而不是基础设施韧性相匹配，可以超越保护基础设施，开始为这些系统打算提供的业务价值进行辩护。各组织正在觉醒，正朝着这一现实前进，这一趋势正在加速。测量和报告 SLO 的能力已经成为<a id="ref-id1162"></a>对现代生产平台的基本期望。

<!-- English original
<a id="ref-ch03_google_s_production_environment"></a>
-->

<a id="ref-ch03_google_s_production_environment"></a>

<!-- English original
<a id="sec-15"></a>
-->

<a id="sec-15"></a>

<!-- English original
## Google’s Production Environment
-->

## Google 的生产环境

<!-- English original
When Google’s <a id="ref-infrs"></a><a id="ref-gogl_infrastr"></a>production environment was originally designed, it was a radical departure from traditional hardware management. It treats a vast fleet of heterogeneous machines as a single, unified pool of compute resources. As shown in [Figure 3-1](#ref-ch03_fig01), at the heart of this warehouse-scale computer <a id="ref-id1163"></a><a id="ref-id1164"></a>is *Borg*,<sup><a id="ref-id1165-marker"></a>[4](#ref-id1165)</sup> a cluster operating system that abstracts away individual machines. Instead of dedicated hardware for specific tasks, Borg manages *jobs* composed of multiple *tasks* handling scheduling, resource allocation, and failure recovery automatically.
-->

Google 的<a id="ref-infrs"></a> <a id="ref-gogl_infrastr"></a> 生产环境最初设计时，彻底背离了传统的硬件管理。它把庞大的千差万别机器群当作一个单一，统一的计算资源集合。如[图 3-1](#ref-ch03_fig01) 所示，在这种仓库规模计算机<a id="ref-id1163"></a> <a id="ref-id1164"></a>的核心是*博尔格语 Name*，<sup><a id="ref-id1165-marker"></a>[4](#ref-id1165)</sup>是一个集束操作系统，它将单个机器都摘要化。Borg 公司不为特定任务提供专用硬件，而是管理由多个*任务*处理调度，资源分配，故障回收自动组成的*任务*。

<!-- English original
This abstraction extends to storage and networking, where systems<a id="ref-id1166"></a><a id="ref-id1167"></a> like *Colossus*<sup><a id="ref-id1168-marker"></a>[5](#ref-id1168)</sup> (a cluster-level filesystem) <a id="ref-id1169"></a><a id="ref-id1170"></a>and *Spanner*<sup><a id="ref-id1171-marker"></a>[6](#ref-id1171)</sup> (a globally consistent database) provide high-level APIs that mask the underlying complexity of physical disk failures and data replication across a globe-spanning network. To handle<a id="ref-id1172"></a><a id="ref-id1173"></a> structured data at massive scale, Google employs *Bigtable*,<sup><a id="ref-id1174-marker"></a>[7](#ref-id1174)</sup> a distributed, multidimensional sorted map designed to handle petabytes of data across thousands of commodity servers with low latency. For large, immutable binary objects, engineers <a id="ref-id1175"></a>utilize *Blobstore*, which offers a simplified interface for storing and retrieving unstructured data—such as images or videos—by leveraging the underlying efficiency of the cluster’s storage layer.
-->

这个抽象延伸至存储和网络，其<a id="ref-id1166"></a> <a id="ref-id1167"></a>等系统*连环画* <sup><a id="ref-id1168-marker"></a>[5](#ref-id1168)</sup>（一个集群级文件系统）<a id="ref-id1169"></a> <a id="ref-id1170"></a>和*宽板* <sup><a id="ref-id1171-marker"></a>[6](#ref-id1171)</sup>（一个全球一致的数据库）提供了高水平的 API，掩盖了物理磁盘故障和数据复制在全地球拓宽网络中的潜在复杂性。为了大规模处理<a id="ref-id1172"></a> <a id="ref-id1173"></a>结构化数据，Google 使用*大小变化*，<sup><a id="ref-id1174-marker"></a>[7](#ref-id1174)</sup>一种分布式，多维排序的地图，设计处理数千个商品服务器上的数据的 Petabytes，且延迟低。对于大型的、不可变的二进制物体，工程师<a id="ref-id1175"></a>利用*块状结构*，通过利用集群存储层的基本效率，为存储和检索非结构化数据（如图像或视频）提供了简化的接口。

<!-- English original
<a id="ref-ch03_fig01"></a>
![Diagram illustrating the core components of the Google storage stack, showing how Blobstore, Spanner, and Bigtable interact with Colossus for byte storage.](assets/sre2_0301.png)
-->

<a id="ref-ch03_fig01"></a>
![图表说明 Google 存储堆栈的核心组件，显示 Blobstore，Spanner，和 Bigtable 如何与 Colosus 交互用于字节存储。](assets/sre2_0301.png)

<!-- English original
**Figure 3-1. Core components of the Google storage stack**
-->

**图 3-1. Google 存储堆栈的核心组件**

<!-- English original
To navigate this fluid environment, SREs rely on a robust service-oriented architecture<a id="ref-id1176"></a> held together by a sophisticated networking stack. Because tasks can move between machines at any time, communication is standardized through<a id="ref-id1177"></a><a id="ref-id1178"></a> [*gRPC*](https://grpc.io) and [*Protocol Buffers*](https://protobuf.dev), ensuring efficient, language-agnostic data exchange. To maintain performance<a id="ref-id1179"></a><a id="ref-id1180"></a> at scale, the *Global Software Load Balancer* (GSLB)<sup><a id="ref-id1181-marker"></a>[8](#ref-id1181)</sup> directs traffic across three levels—geographic DNS, service level, and remote procedure call (RPC) level—ensuring that user requests are handled by the nearest available datacenter while preventing any single cluster from becoming overwhelmed.
-->

为了导航这种流体环境，SRE 依赖于一个精密的网络堆栈所支撑的以服务为导向的强力架构<a id="ref-id1176"></a>。由于任务可以随时在机器之间移动，所以通过<a id="ref-id1177"></a> <a id="ref-id1178"></a> [*革马特*](https://grpc.io)和[*协议缓冲*](https://protobuf.dev)实现通信标准化，确保了高效，语言不可知的数据交换。为了保持性能<a id="ref-id1179"></a> <a id="ref-id1180"></a>的规模，*全球软件负载均衡*（GSLB） <sup><a id="ref-id1181-marker"></a>[8](#ref-id1181)</sup>引导跨越三个层次的流量——地理 DNS，服务级别，远程程序呼叫（RPC）级别——确保用户请求由最近可用的数据中心处理，同时防止任何单个集群变得不堪重负。

<!-- English original
This infrastructure is supported <a id="ref-id1182"></a>by *Piper*,<sup><a id="ref-id1183-marker"></a>[9](#ref-id1183)</sup> a “monorepo” source code versioning system that emphasizes velocity and consistency. Engineers work from a shared codebase, where every change undergoes rigorous automated testing and peer review before deployment. Infrastructure and service configuration files are stored in Piper alongside the services’ source code, utilizing the infrastructure-as-code philosophy.<sup><a id="ref-id1184-marker"></a>[10](#ref-id1184)</sup>
-->

这套基础设施由*笛手*，<sup><a id="ref-id1183-marker"></a>[9](#ref-id1183)</sup>支持<a id="ref-id1182"></a>，这是一个强调速度和一致性的“monorepo”源代码版本系统。工程师们在一个共享的代码库工作，在其中，每次更改都要经过严格的自动化测试和同行评审，然后才能部署。基础设施和服务配置文件与服务源代码一起，使用基础设施-即时代码哲学，在 Piper 中存储。<sup><a id="ref-id1184-marker"></a>[10](#ref-id1184)</sup>

<!-- English original
Continuous integration pipelines<a id="ref-id1185"></a> utilize the massive compute power of the production clusters to run tests in parallel, often enabling push-on-green deployments. By combining this standardized development lifecycle with deep observability <a id="ref-id1186"></a>through *Monarch*,<sup><a id="ref-id1187-marker"></a>[11](#ref-id1187)</sup> a planet-scale monitoring system, SREs can manage thousands of services with high reliability, treating individual hardware failures as routine events rather than emergencies.
-->

<a id="ref-id1185"></a>利用生产集群的巨大计算力进行平行试验，常常使部署能够推向绿色。通过将这种标准化的开发生命周期与深可观测性 <a id="ref-id1186"></a>通过*君主制*，<sup><a id="ref-id1187-marker"></a>[11](#ref-id1187)</sup>结合，一个行星尺度的监控系统，SRE 可以以高度的可靠性管理上千种服务，将单个硬件故障视为例行事件而非紧急情况。

<!-- English original
For a more detailed discussion of Google’s production infrastructure, see [Chapter 2 of the first edition of this book](https://sre.google/sre-book/production-environment). Here, we will focus on how Google production has evolved as a case study illustrating the trends we’ve described throughout this chapter. While the broader industry has rapidly adopted cloud computing and container orchestration over the last decade, Google’s own production environment has undergone a parallel, organic evolution. Many of the industry-wide trends—from the rise of internal developer platforms to the demands of digital sovereignty—are directly reflected<a id="ref-id1188"></a><a id="ref-id1189"></a> in the changing realities of operating systems at Google’s scale.
-->

关于 Google 生产基础设施的更详细讨论，见[本书第一版第二章上册。](https://sre.google/sre-book/production-environment)。本文将重点阐述 Google 生产如何演变为个案研究，虽然在过去十年中，更广泛的行业迅速采用了云计算和集装箱管弦法，但 Google 自己的生产环境也经历了一个平行的有机演变。整个工业的许多趋势——从内部开发商平台的兴起到数字主权的要求——直接反映在<a id="ref-id1188"></a> <a id="ref-id1189"></a>在 Google 规模下操作系统不断变化的现实中。

<!-- English original
<a id="sec-16"></a>
-->

<a id="sec-16"></a>

<!-- English original
### Platformization
-->

### 平台化

<!-- English original
Much <a id="ref-id1190"></a><a id="ref-id1191"></a>as the industry has shifted toward self-service ecosystems ([Chapter 18](18-Platform-Engineering-in-SRE.md#ref-ch18)), Google has largely moved away from bespoke architectures that differed from product to product. Today, the majority of Google production runs on standardized platforms. To overcome the limitations of managing a vast array of unique, disconnected systems, Google <a id="ref-id1192"></a>introduced *P2020*, a platform program that aims to bring together different siloed operations into standardized initiatives. By enforcing a consistent level of standards for critical functions like CI/CD and observability, P2020 creates common patterns that allow SREs to support a much greater number of systems than previously possible.
-->

<a id="ref-id1190"></a> <a id="ref-id1191"></a> 随着工业向自助生态系统的转变（[第 18 章](18-platform-engineering-in-sre.md#ref-ch18)），Google 在很大程度上已经远离了不同产品不同的有名建筑。如今，Google 生产的绝大部分都在标准化平台上运行。为了克服管理大量独特，互不连接的系统的种种局限性，Google <a id="ref-id1192"></a>引入了*P2020*，这个平台程序旨在将不同的分仓操作整合到标准化举措中。通过对 CI / CD 和 可观测性 等关键功能执行一致的标准，P2020 创造了共同的模式，使得 SRE 能够比以前支持更多的系统。

<!-- English original
Working hand-in-hand with these standards are platforms such <a id="ref-id1193"></a><a id="ref-id1194"></a>as *Boq*, which acts as a comprehensive internal developer platform to automate the configuration and deployment of Borg applications. Boq covers the end-to-end server lifecycle, including service design, development, testing, and maintenance in production. By enforcing a strict set of conformance requirements for how to develop a service, it significantly speeds up development while rigorously adhering to established best practices.
-->

与这些标准并肩工作是<a id="ref-id1193"></a> <a id="ref-id1194"></a>等平台，如*鲍克*，它充当了 Borg 应用程序配置和部署自动化的综合内部开发者平台。Boq 覆盖端到端服务器生命周期，包括服务设计，开发，测试，以及生产中的维护。通过对如何发展服务实施一套严格的合规要求，它大大加快了发展，同时严格遵循既定的最佳做法。

<!-- English original
While gRPC and Protocol Buffers remain the foundational plumbing for these distributed microservices, platforms like Boq and P2020 abstract away this complexity by providing hooks for common operational concerns such as overload management, retries, and caching, providing the golden paths that allow developers to move faster without compromising reliability.
-->

GRPC 和协议缓冲仍然是这些分布式微服务的基础管道，而 Boq 和 P2020 等平台则通过为超载管理，重置，缓存等共同操作关切提供钩子，为开发者提供快速移动而不损害可靠性的黄金路径，从而抽象地消除了这种复杂性。

<!-- English original
<a id="sec-17"></a>
-->

<a id="sec-17"></a>

<!-- English original
### Digital Sovereignty and Embedded Compliance
-->

### 数字主权与内嵌式合规

<!-- English original
The industry-wide trend toward <a id="ref-id1195"></a><a id="ref-id1196"></a><a id="ref-id1197"></a><a id="ref-id1198"></a>geopatriation and strict regulatory compliance, including regulations such as the General Data Protection Regulation (GDPR), the Digital Services Act (DSA), the Digital Markets Act (DMA), and evolving [sovereign cloud requirements](https://oreil.ly/7thtc), has <a id="ref-id1199"></a>necessitated substantial changes in how Google manages its production environments. These regulations demand not only strict physical and logical data separation but also enhanced auditing capabilities and stringent content moderation controls. To manage this, compliance has been shifted left directly into the deployment pipeline.
-->

全行业走向<a id="ref-id1195"></a> <a id="ref-id1196"></a> <a id="ref-id1197"></a> <a id="ref-id1198"></a>地理定位和严格监管的倾向。，包括一般数据保护条例等条例 （GDPR），数字服务法（DSA），数字市场法（DMA），和正在演变的[主权云要求](https://oreil.ly/7thtc)，<a id="ref-id1199"></a> 需要对 Google 管理其生产环境的方式进行实质性改革。这些条例不仅要求严格物理和逻辑数据分离，而且要求提高审计能力和严格的内容节制控制。为了管理这一点，遵守规定的情况已直接转移到部署管道。

<!-- English original
Operations teams now rely heavily on policy-as-code and observability tools to help ensure that the legal and geographic constraints are treated as foundational system intent. The policy-as-code mechanisms automatically validate infrastructure definitions, and the observability tools monitor adherence to the policy frameworks. These adaptations are critical: they allow Google to demonstrate compliance while maintaining user trust and data integrity across services.
-->

业务团队现在严重依赖政策即时守则和可观测性工具，以帮助确保法律和地域限制被视为基本系统意图。政策化码机制自动验证基础设施定义，可观测性工具监控政策框架的遵守情况。这些修改至关重要：它们使 Google 能够展示遵守，同时保持用户的信任和整个服务的数据完整性。

<!-- English original
Concurrently, the dissolution of traditional network boundaries has cemented identity as the primary security perimeter, leading to the widespread adoption of zero-trust architectures across systems, as described in Google’s [BeyondCorp series of publications](https://oreil.ly/jh61E).
-->

同时，传统网络边界的解体巩固了作为主要安全周边的特性，导致广泛采用零信任结构，如 Google 的[博爱公司系列出版物](https://oreil.ly/jh61E)所述。

<!-- English original
<a id="sec-18"></a>
-->

<a id="sec-18"></a>

<!-- English original
### The AI Infrastructure Explosion
-->

### AI 基础设施的爆发式增长

<!-- English original
Perhaps the most<a id="ref-ai_intinf"></a><a id="ref-infrst_integr"></a><a id="ref-prodinf_aiintgrt"></a> dramatic shift in modern production is the pervasive integration of artificial intelligence ([Chapter 20](20-How-SRE-Supports-AI.md#ref-ch20)). Driven by the unprecedented adoption of generative AI, Google’s infrastructure is managing unparalleled demand, processing over 3.2 quadrillion AI tokens per month across all of Google’s AI surfaces as of mid-2026. AI accelerator usage surged 15× in a 24-month period, forcing datacenters to adapt to the rapid, multigenerational lifecycles of TPUs and GPUs while simultaneously preparing for a strategic pivot toward edge computing with Neural Processing Units (NPUs).<sup><a id="ref-id1200-marker"></a>[12](#ref-id1200)</sup>
-->

也许现代生产中最<a id="ref-ai_intinf"></a> <a id="ref-infrst_integr"></a> <a id="ref-prodinf_aiintgrt"></a>的戏剧性转变是人工智能（[第 20 章](20-how-sre-supports-ai.md#ref-ch20)）的普及融合。由於基因 AI 的史无前例的采用，Google 的基础设施正在管理无与伦比的需求，从 2026 年中期开始，在 Google 的所有 AI 表面每月处理超过 3.2 四倍的 AI 令牌。AI 加速器的使用在 24 个月内猛增了 15×，迫使数据中心适应 TPUs 和 GPUs 的快速，多代生命周期，同时准备向与神经处理单元（NPUs ）的边缘计算（<sup><a id="ref-id1200-marker"></a>[12](#ref-id1200)</sup>）的战略中枢。

<!-- English original
Of course, AI is not just a workload *on* the infrastructure; it has become an operator *of* the infrastructure ([Chapter 21](21-How-AI-Supports-SRE.md#ref-ch21)). Google utilizes ML models to predict impending hardware failures via massive telemetry analysis, to optimize hardware resource allocation, and to detect zero-day exploits, while DeepMind AI continuously fine-tunes datacenter chiller units and server fan speeds to optimize energy efficiency<sup><a id="ref-id1201-marker"></a>[13](#ref-id1201)</sup> and reduce carbon footprints.<sup><a id="ref-id1202-marker"></a>[14](#ref-id1202)</sup>
-->

当然，AI 不仅仅是基础设施*打开*的工作量；它已经成为基础设施*备注*（[第 21 章](21-how-ai-supports-sre.md#ref-ch21)）的运营商。Google 利用 ML 模型通过大规模遥测分析预测即将发生的硬件故障，优化硬件资源分配，并检测零日开发，而 DeepMind AI 则不断微调数据中心冷却器单元和服务器风扇速度，以优化能效<sup><a id="ref-id1201-marker"></a>[13](#ref-id1201)</sup>，减少碳足迹。 <sup><a id="ref-id1202-marker"></a>[14](#ref-id1202)</sup>。

<!-- English original
Google’s production environment not only uses AI internally but also supports developing, deploying, and managing AI/ML models via our <a id="ref-ai_prodpip_stgs"></a><a id="ref-id1203"></a>AI production pipeline. This pipeline is crucial for efficiency and delivering AI-powered services. It has the following stages:
-->

Google 的生产环境不仅在内部使用 AI，而且通过我们的<a id="ref-ai_prodpip_stgs"></a> <a id="ref-id1203"></a> AI 生产管道支持 AI/ML 模型的开发，部署和管理。这一管道对于提高效率和提供 AI-供电服务至关重要。其阶段如下：

<!-- English original
**Data ingestion and processing**
-->

**数据摄入和处理**

<!-- English original
Robust<a id="ref-id1204"></a><a id="ref-id1205"></a> pipelines collect, cleanse, and transform diverse datasets for ML training. Data quality and volume are critical, requiring advanced validation, de-duplication, and feature engineering for petabytes of information.
-->

强大的<a id="ref-id1204"></a> <a id="ref-id1205"></a>输油管为 ML 培训收集、净化和转换各种数据集。数据质量和数量都至关重要，需要先进的验证、去重复和对信息元件的特征工程。

<!-- English original
**Model training and experimentation**
-->

**示范培训和试验**

<!-- English original
Leveraging<a id="ref-id1206"></a> distributed computing, this stage uses frameworks like TensorFlow and JAX for training complex ML models. It involves iterative hyperparameter tuning, neural architecture search (e.g., [AutoML](https://oreil.ly/ZEc6E)), and A/B testing to optimize performance before deployment.
-->

利用<a id="ref-id1206"></a>分布式计算，这个阶段使用 TensorFlow 和 JAX 等框架来训练复杂的 ML 模型。它涉及迭代超参数调试，神经架构搜索（如[自动 ML](https://oreil.ly/ZEc6E)），以及 A/B 测试，以便在部署.前优化性能。

<!-- English original
**Model deployment and serving**
-->

**型号部署和正在服役**

<!-- English original
Trained<a id="ref-id1207"></a><a id="ref-id1208"></a> models are deployed using efficient infrastructure for low-latency predictions at scale. Key practices include model versioning, live A/B testing, and canary deployments to ensure reliability and minimal disruption.
-->

使用高效基础设施，大规模进行低延迟预测，从而部署经过训练的<a id="ref-id1207"></a> <a id="ref-id1208"></a>模型。主要做法包括模型版化，活 A/B 测试，以及金丝雀部署，以确保可靠性和最小的中断。

<!-- English original
**Observability and maintenance**
-->

**可观测性 和维修**

<!-- English original
Continuous<a id="ref-id1209"></a><a id="ref-id1210"></a> monitoring of deployed AI models detects anomalies such as data drift or model decay. Automated systems trigger alerts and retraining, ensuring continuous accuracy and adaptability.
-->

<a id="ref-id1209"></a> <a id="ref-id1210"></a>持续监控部署的 AI 模型检测出数据漂移或模型衰变等异常。自动化系统触发告警和再培训，确保持续准确性和适应性。

<!-- English original
These stages form the operational<a id="ref-id1211"></a><a id="ref-id1212"></a><a id="ref-id1213"></a> backbone that allows Google to scale AI reliably from experimentation to production-ready.
-->

这些阶段构成了可操作的<a id="ref-id1211"></a> <a id="ref-id1212"></a> <a id="ref-id1213"></a>主干线，使 Google 能够可靠地将 AI 从实验规模扩大到生产准备。

<!-- English original
<a id="sec-19"></a>
-->

<a id="sec-19"></a>

<!-- English original
## Conclusion
-->

## 小结

<!-- English original
The trends discussed in this chapter have played a part in supercharging technological evolution. Whether it’s intent-based control loops, internal developer platforms, pervasive observability, or proactive reliability risk management, production looks a lot different than it did just 10 short years ago. While some organizations are just getting started on their journey, many more have already evolved their production environments by embracing these trends.
-->

本章讨论的趋势在超充电技术演进中起到了一定的作用。无论是基于意图的控制循环，内部开发者平台，普遍化可观测性，还是主动的可靠性风险管理，生产看起来都与十年前大不相同。虽然有些组织刚刚开始其旅程，但更多的组织已经通过接受这些趋势而发展了它们生产环境。

<!-- English original
Faced with unique, but not dissimilar, challenges, many organizations have ultimately converged on common patterns to address the demands of scale, complexity, and continuous change. As with evolution (and production outages), it’s difficult to attribute this phenomenon to any single factor, but there are certainly elements—such as the first edition of this book—that played a significant part. This convergence, and ultimately this book, are the story of SRE’s second decade.
-->

面对独特但并非不同的挑战，许多组织最终就共同模式达成共识，以应对规模、复杂性和持续变化等需求。与进化（和生产服务中断）一样，很难将这种现象归结为任何单一因素，但肯定有一些要素——如这本书的第一版——发挥了重要的作用。这场融合，最终也是这本书，是 SRE 第二个十年的故事。

<!-- English original
## Notes
-->

## 注释

<!-- English original
<a id="ref-id1111"></a>
<sup>[1](#ref-id1111-marker)</sup> FinOps is an operational framework and cultural shift that brings technology, finance, and business together.
-->

<a id="ref-id1111"></a>
<sup>[1](#ref-id1111-marker)</sup> FinOps 是一个将技术，资金，商业融为一体的操作框架和文化转变。

<!-- English original
<a id="ref-id1122"></a>
<sup>[2](#ref-id1122-marker)</sup> See Betsy Beyer et al., [“Invent More, Toil Less”](https://oreil.ly/ftqYs), *;login:* 41, no. 3 (2016): 44–48.
-->

<a id="ref-id1122"></a>
<sup>[2](#ref-id1122-marker)</sup> 见 Betsy Beyer 等人，[“创造更多，琐务 减”](https://oreil.ly/ftqYs)，*； 登录 ：* 41，第 3 期（2016 年）：44–48。

<!-- English original
<a id="ref-id1151"></a>
<sup>[3](#ref-id1151-marker)</sup> In observability, high-cardinality data refers to fields with a large and potentially unbounded number of unique values—such as distinct user or request IDs.
-->

<a id="ref-id1151"></a>
<sup>[3](#ref-id1151-marker)</sup> 在可观测性中，高基数数据是指拥有大量且可能未限定的独特值的字段——如不同的用户或请求 IDs。

<!-- English original
<a id="ref-id1165"></a>
<sup>[4](#ref-id1165-marker)</sup> Abhishek Verma et al., [“Large-Scale Cluster Management at Google with Borg”](https://oreil.ly/eBiRL), in *Proceedings of the 10th European Conference on Computer Systems (EuroSys)*, 2015.
-->

<a id="ref-id1165"></a>
<sup>[4](#ref-id1165-marker)</sup> Abhishek Verma et al.，[“大型集群管理，与博格 Google”](https://oreil.ly/eBiRL)，in *第十届欧洲计算机系统会议记录（欧洲系统）*，2015。

<!-- English original
<a id="ref-id1168"></a>
<sup>[5](#ref-id1168-marker)</sup> Eric Ma, [“Colossus: Google’s Next-Generation Distributed File System”](https://oreil.ly/ZAFf3), *SysTutorials*, November 29, 2012.
-->

<a id="ref-id1168"></a>
<sup>[5](#ref-id1168-marker)</sup> Eric Ma，[" Colossus：Google 下一代分布式文件系统"](https://oreil.ly/ZAFf3)，*关系*，2012 年 11 月 29 日。

<!-- English original
<a id="ref-id1171"></a>
<sup>[6](#ref-id1171-marker)</sup> James C. Corbett et al., [“Spanner: Google’s Globally-Distributed Database”](https://oreil.ly/eXVRE), *ACM Transactions on Computer Systems (TOCS)* 31, no. 3 (2013): 1–22.
-->

<a id="ref-id1171"></a>
<sup>[6](#ref-id1171-marker)</sup> 詹姆斯·C。Corbett et al.，[" 拓扑器：Google 其全球分布数据库 "](https://oreil.ly/eXVRE)，*ACM 计算机系统交易（TOCS）* 31，No. 3 （2013）：1–22。

<!-- English original
<a id="ref-id1174"></a>
<sup>[7](#ref-id1174-marker)</sup> Fay Chang et al., [“Bigtable: A Distributed Storage System for Structured Data”](https://oreil.ly/i9Slo), in *Proceedings of the 7th Symposium on Operating Systems Design and Implementation (OSDI)*, 2006.
-->

<a id="ref-id1174"></a>
<sup>[7](#ref-id1174-marker)</sup> Fay Chang et al.，[“大表：结构数据分布式存储系统”](https://oreil.ly/i9Slo)，in *操作系统设计和实施问题第七次专题讨论会会议记录（OSDI）*，2006。

<!-- English original
<a id="ref-id1181"></a>
<sup>[8](#ref-id1181-marker)</sup> Danielle E. Eisenbud et al., [“Maglev: A Fast and Reliable Software Network Load Balancer”](https://oreil.ly/wUsC7), in *Proceedings of the 13th USENIX Symposium on Networked Systems Design and Implementation (NSDI)*, 2016.
-->

<a id="ref-id1181"></a>
<sup>[8](#ref-id1181-marker)</sup> 丹妮尔·E。Eisenbud et al.，[“马格列夫：快速可靠的软件网络负载均衡 ”](https://oreil.ly/wUsC7)，in *第 13 届 USENIX 网络系统设计与实施专题讨论会记录（NSDI）*，2016。

<!-- English original
<a id="ref-id1183"></a>
<sup>[9](#ref-id1183-marker)</sup> Rachel Potvin and Josh Levenberg, [“Why Google Stores Billions of Lines of Code in a Single Repository”](https://oreil.ly/4e4Dl), *Communications of the ACM* 59, no. 7 (2016): 78–87.
-->

<a id="ref-id1183"></a>
<sup>[9](#ref-id1183-marker)</sup> Rachel Potvin 和 Josh Levenberg，[“为什么 Google 将数十亿条准则储存在单一仓库中”](https://oreil.ly/4e4Dl)，*来文 ACM* 59，No. 7 （2016）：78–87。

<!-- English original
<a id="ref-id1184"></a>
<sup>[10](#ref-id1184-marker)</sup> Kief Morris, [*Infrastructure as Code*](https://www.oreilly.com/library/view/infrastructure-as-code/9781098114664/), 2nd ed. (O’Reilly, 2020).
-->

<a id="ref-id1184"></a>
<sup>[10](#ref-id1184-marker)</sup> Kief Morris，[*基础设施作为代码*](https://www.oreilly.com/library/view/infrastructure-as-code/9781098114664/)，第 2 版 （O 'Reilly，2020）。

<!-- English original
<a id="ref-id1187"></a>
<sup>[11](#ref-id1187-marker)</sup> Colin Adams et al., [“Monarch: Google’s Planet-Scale In-Memory Time Series Database”](https://oreil.ly/j2xq7), in *Proceedings of the VLDB Endowment*, 2020.
-->

<a id="ref-id1187"></a>
<sup>[11](#ref-id1187-marker)</sup> Colin Adams et al.，[" 管理：Google 行星-记忆中的时间序列数据库 "](https://oreil.ly/j2xq7)，in *VLDB 捐赠会会议记录*，2020。

<!-- English original
<a id="ref-id1200"></a>
<sup>[12](#ref-id1200-marker)</sup> Parthasarathy Ranganathan and Amin Vahdat, [“Agile AI Architectures: A Fungible Data Center for the Intelligent Era”](https://oreil.ly/DKQX0), *Google Cloud Blog*, October 14, 2025.
-->

<a id="ref-id1200"></a>
<sup>[12](#ref-id1200-marker)</sup> Parthasarathy Ranganathan and Amin Vahdat，[“迅速 AI 建筑：智能时代的胜利数据中心”](https://oreil.ly/DKQX0)，*Google Cloud 博客*，2025 年 10 月 14 日。

<!-- English original
<a id="ref-id1201"></a>
<sup>[13](#ref-id1201-marker)</sup> Varun Mehra and Raiden Hasegawa, [“Supporting Power Grids with Demand Response at Google Data Centers”](https://oreil.ly/ifQpo), *Google Cloud Blog*, October 4, 2023.
-->

<a id="ref-id1201"></a>
<sup>[13](#ref-id1201-marker)</sup> Varun Mehra 和 Raiden Hasegawa，[“在 Google 数据中心 支持有需求反应的电网”](https://oreil.ly/ifQpo)，*Google Cloud 博客*，2023 年 10 月 4 日。

<!-- English original
<a id="ref-id1202"></a>
<sup>[14](#ref-id1202-marker)</sup> Amin Vahdat and Jeff Dean, [“How Much Energy Does Google’s AI Use? We Did the Math”](https://oreil.ly/oMxG9), *Google Cloud Blog*, August 21, 2025.
-->

<a id="ref-id1202"></a>
<sup>[14](#ref-id1202-marker)</sup> Amin Vahdat and Jeff Dean，[" Google 的 AI 使用多少能量？我们做了数学。](https://oreil.ly/oMxG9)，*Google Cloud 博客*，8 月 21 日，2025。

<!-- English original
---

[← Previous](02-The-Value-of-Reliability.md) · [Contents](00-00-Contents.md) · [Next →](04-00-Part-II-Sociotechnical-Foundations.md)
-->
