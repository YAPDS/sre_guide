{
  "title": "第 9 章　可观测性与监控",
  "heading": "第 9 章　可观测性与监控",
  "weight": 19,
  "translationKey": "sre-2e/09-observability-and-monitoring",
  "original": false,
  "math": false,
  "previous": "08-service-level-objectives",
  "following": "10-incident-management-and-on-call"
}

> **机器翻译**：本页为机器翻译初稿，部分内容已校订。 [参与人工审校](https://github.com/YAPDS/sre_guide/issues/19)

<!-- English original
# Chapter 9. Observability and Monitoring
-->


<!-- English original
<a id="ref-ch09"></a>
-->

<a id="ref-ch09"></a>

<!-- English original
*By Alex Bramley, Amber Hillhouse, Boris Arnoux, Brent Bryan, Brian Kudzia, David Bayer, Josh Suereth, Jose Andrade, Kyusoon Lee, Leland Jefferis, Marcin Brodziak, Micah Lerner, Omer Habas, Parker Roth, Pereira Braga, Qin Jia, Ralf Wildenhues, Raphael Menderico, Stevan Malesevic, Yael Evron Sabag, and Ying Wang<br> with Carmela Quinito*
-->

*作者：Alex Bramley、Amber Hillhouse、Boris Arnoux、Brent Bryan、Brian Kudzia、David Bayer、Josh Suereth、Jose Andrade、Kyusoon Lee、Leland Jefferis、Marcin Brodziak、Micah Lerner、Omer Habas、Parker Roth、Pereira Braga、Qin Jia、Ralf Wildenhues、Raphael Menderico、Stevan Malesevic、Yael Evron Sabag、Ying Wang<br>协作者：Carmela Quinito*

<!-- English original
Monitoring has <a id="ref-mon_trad"></a>undergone a significant transformation in recent years. Historically, the primary objective was to meticulously collect and store state data from various components within distributed systems. These components included a wide array of elements such as client applications, frontend interfaces, backend services, storage solutions, data pipelines, hardware infrastructure, and other interconnected systems.
-->

监控<a id="ref-mon_trad"></a>近年来发生了重大转变。历史上，首要目标是从分布式系统内的各个组件仔细收集和存储状态数据。这些组件包括了广泛的元素，如客户端应用程序，前端接口，后端服务，存储解决方案，数据管道，硬件基础设施，以及其他互联互通的系统。

<!-- English original
The practice of <a id="ref-trbsht_tradmon"></a>troubleshooting production issues with traditional monitoring data was overly dependent on:
-->

<a id="ref-trbsht_tradmon"></a>用传统监控数据解决生产问题的做法过分依赖于：

<!-- English original
**Institutional knowledge transfer**
-->

**机构知识转让**

<!-- English original
Crucial insights and operational nuances were communicated primarily through direct interaction, often from experienced on-call engineers to their more junior counterparts. This method, while valuable for direct mentorship, was inherently inefficient for scaling knowledge across larger teams and posed a risk of knowledge loss if key personnel departed.
-->

关键见解和业务细微差别主要通过直接互动来传达，这些互动往往从有经验的值班工程师到更低级的同行。这种方法虽然对直接指导很有价值，但在扩大大团队的知识方面本无效率，如果关键人员离开，就有可能失去知识。

<!-- English original
**Manual correlation for hypothesis generation**
-->

**假设生成的手动关联**

<!-- English original
When an incident occurred, engineers would manually sift through disparate data points to identify potential correlations and formulate hypotheses about the underlying issues that led to it. This process was time-consuming, cognitively demanding, prone to mistakes, and limited by the sheer volume of data.
-->

当发生事故时，工程师会手动通过不同的数据点进行筛选，以识别潜在的关联性，并对导致事故的根本原因提出假设。这一过程耗时，认知要求高，容易出错，并且受数据量的限制。

<!-- English original
**Manual detection of red herrings to invalidate hypotheses**
-->

**人工检测红色的以无效假说**

<!-- English original
Following hypothesis generation, a further manual step was required to identify and dismiss irrelevant information or “red herrings” that could misleadingly support incorrect hypotheses. This critical filtering process also relied heavily on individual expertise and could prolong investigation times.
-->

在产生假说之后，需要再采取人工步骤，以查明和排除可能误导错误假设的不相关信息或“红”。这一关键的过滤过程也严重依赖个人专门知识，并可能延长调查时间。

<!-- English original
**Conclusion of investigation**
-->

**调查结束**

<!-- English original
The ultimate resolution of an incident often emerged from a laborious, iterative process of manual data analysis, hypothesis testing, and refinement that took considerable time.
-->

事件的最终解决往往产生于一个费时的人工数据分析、假设测试和完善的反复反复过程。

<!-- English original
Underpinning <a id="ref-id1629"></a>these challenges was a limited set of telemetry signals that provided only part of the picture. The emphasis of this telemetry-focused monitoring<a id="ref-id1630"></a> was on time-series data, which involved capturing and analyzing metrics over time to observe trends, identify anomalies, and understand system behavior. While time-series data formed the cornerstone, other crucial forms of telemetry remained isolated and disconnected.
-->

<a id="ref-id1629"></a> 这些挑战是一组有限的遥测信号，只提供了画面的一部分。这种以遥测为重点的监控<a id="ref-id1630"></a>的重点是时间序列数据，这涉及随着时间的推移捕获和分析衡量尺度，以观察趋势，识别异常现象，并了解系统行为。虽然时间序列数据是基石，但其他关键形式的遥测仍然孤立和相互脱节。

<!-- English original
The “four golden signals” of <a id="ref-id1631"></a><a id="ref-id1632"></a>monitoring—latency, traffic, errors, and saturation—are a starting point for investigating production outages. However, while these signals provide a crucial initial dataset, the ultimate insights derived from their interplay and integration with other data across the entire technology stack are paramount. For instance, high latency on a particular system that subsequently causes errors for customers or a downstream system offers valuable information. This data point must be evaluated within the broader context of all available signals across the stack. This comprehensive analysis is essential to pinpoint what factors triggered the problem, determining whether it originated from an upstream dependency, a downstream component, product misuse, or a myriad of other potential scenarios. The true power lies not in the individual signals but in their holistic interpretation to build a complete picture of system health and identify actionable<a id="ref-id1633"></a> solutions.
-->

<a id="ref-id1631"></a> <a id="ref-id1632"></a> 监控延迟、交通、错误和饱和的“四个金色信号”是调查生产服务中断的起点。然而，虽然这些信号提供了关键的初始数据集，但从其与整个技术堆栈中其他数据的相互作用和整合中得出的最终见解至关重要。例如，在某一系统上，如果该系统随后给客户造成错误，或下游系统出现高延迟，则提供宝贵的信息。必须在整个堆栈的所有可用信号的更广泛的范围内评价这一数据点。这一全面分析对于确定引发这一问题的因素、确定它是否源于上游依赖、下游组成部分、产品滥用或多种其他潜在情况至关重要。真正的力量不在于单个信号，而在于其整体解释，以构建完整的系统健康图，并确定可操作性<a id="ref-id1633"></a>解决方案。

<!-- English original
In recent years, both Google and the broader technology <a id="ref-id1634"></a><a id="ref-observ"></a>industry have undergone a significant paradigm shift, transitioning from this traditional monitoring approach to a more advanced concept known as *observability*. [Structured Events](https://oreil.ly/a-2hq) are a great example of this. Observability fundamentally changes how we interact with and understand complex systems. Its core focus is on extracting valuable insights from an exhaustive array of <a id="ref-id1635"></a>data sources. These sources now encompass:
-->

近年来，Google 和更广泛的技术<a id="ref-id1634"></a><a id="ref-observ"></a>都经历了一个重大的范式转变，从这种传统的监控方法过渡到一个更先进的概念，称为*可观测性*。[结构化事件](https://oreil.ly/a-2hq) 这一点就是一个很好的例子。可观测性 从根本上改变了我们如何与复杂系统互动和理解。其核心重点是从详尽无遗的<a id="ref-id1635"></a>数据来源中提取有价值的见解。这些来源现在包括：

<!-- English original
**Time-series data**
-->

**时间序列数据**

<!-- English original
Metrics<a id="ref-id1636"></a> collected over time, providing a quantitative view of system behavior (e.g., CPU utilization, request latency).
-->

量子 <a id="ref-id1636"></a> 收集时间，提供系统行为的定量视角（如 CPU 利用，请求延迟。

<!-- English original
**Logging**
-->

**日志**

<!-- English original
Detailed, <a id="ref-id1637"></a>timestamped records of events<sup><a id="ref-id1638-marker"></a>[1](#ref-id1638)</sup> occurring within a system, offering granular context. This includes [wide structured events](https://oreil.ly/najXW), which at Google are captured through event logging.
-->

详细，<a id="ref-id1637"></a> 在一个系统内发生的事件的时间戳记录 <sup><a id="ref-id1638-marker"></a>[1](#ref-id1638)</sup>，提供了颗粒状上下文。其中包括[大型结构化活动](https://oreil.ly/najXW)，在 Google 时通过事件记录来捕捉。

<!-- English original
**Traces**
-->

**追踪**

<!-- English original
End-to-end <a id="ref-id1639"></a>representations of requests as they traverse distributed systems, illustrating the flow of execution and potential bottlenecks.
-->

<a id="ref-id1639"></a>在穿越分布式系统时对请求的端到端的表述，说明了执行的流量和潜在的瓶颈。

<!-- English original
**Continuous profiling**
-->

**持续概况**

<!-- English original
Real-time <a id="ref-id1640"></a><a id="ref-id1641"></a>analysis of code execution to identify performance bottlenecks and resource consumption patterns.
-->

实时 <a id="ref-id1640"></a> <a id="ref-id1641"></a> 代码执行分析，以找出性能瓶颈和资源消耗模式。

<!-- English original
This rich tapestry of data is typically collected through software instrumentation, facilitated by modern frameworks and standards such as OpenTelemetry and eBPF (see [“Ingestion Evolution”](#ref-ch09_ingestion_evolution)). The key advantage of observability, powered by consistent and comprehensive instrumentation, is its ability to minimize the amount of prior knowledge and deep system understanding required to effectively diagnose and resolve outages. By providing a comprehensive, contextualized view of system internals, it enables engineers to quickly filter through many potential outage hypotheses and reach an accurate conclusion more quickly.
-->

这种丰富的数据挂毯一般通过软件仪器收集，方便于现代框架和标准，如 OpenTeleometry 和 eBPF（见[“摄入演化”](#ref-ch09_ingestion_evolution)）。可观测性的关键优势在于通过连贯和全面的仪器化来推动，它能够最大限度地减少有效诊断和解决服务中断所需的先前知识和深层系统理解量。通过提供系统内部的全面，背景化的视角，它使工程师能够快速过滤通过许多潜在服务中断假设，更快地得出准确的结论。

<!-- English original
Furthermore, the field of observability has continued to evolve beyond merely gathering raw insights. There’s a growing emphasis on transforming these insights into complex conclusions, driven by more sophisticated data processing and analytical techniques. This evolution has leveraged:
-->

此外，可观测性领域继续发展，超越仅仅收集原始的见解。越来越强调将这些见解转化为复杂的结论，由更复杂的数据处理和分析技术推动。这一演变利用了：

<!-- English original
**Production knowledge graphs and asset taxonomies**
-->

**生产知识图和资产分类**

<!-- English original
Common <a id="ref-knowgrph_obs"></a><a id="ref-assettax_obs"></a>views of production topologies with canonical sets of production assets that capture service compositions, dependencies and ownership models ([Figure 9-1](#ref-ch09_fig01)).
-->

<a id="ref-knowgrph_obs"></a> <a id="ref-assettax_obs"></a> 对生产地貌的看法，这些生产地貌具有能够捕捉服务组成，依赖性和所有制模式的犬类组类生产资产（[图 9-1](#ref-ch09_fig01)）。

<!-- English original
**Improved use of data lakes**
-->

**改进数据湖的使用**

<!-- English original
Centralized <a id="ref-id1642"></a>repositories for vast amounts of raw data, allowing for more flexible and powerful analytical queries across diverse assets and datasets.
-->

集中<a id="ref-id1642"></a> 大量原始数据的储存库，允许对各种资产和数据集进行更加灵活和强大的分析查询。

<!-- English original
**AI/ML-assisted incident investigation**
-->

**AI / ML- 协助调查事件**

<!-- English original
Tools to automate and enhance incident investigation <a id="ref-id1643"></a>(see [“From Investigation to Automatic Mitigation”](#ref-ch09_from_investigation_to_automatic_mitigation)), including statistical frameworks like Bayesian models for probabilistic inference and the exploration of large language models (LLMs) for understanding complex observability data, identifying patterns, and suggesting remediation strategies.
-->

用于自动化和加强事件调查的工具<a id="ref-id1643"></a>（见[“从调查到自动减轻”](#ref-ch09_from_investigation_to_automatic_mitigation)），包括诸如巴伊西亚概率推论模型等统计框架，以及用于理解复杂可观测性数据，识别规律，以及提出补救策略的大语言模型（大语言模型）的探索。

<!-- English original
<a id="ref-ch09_fig01"></a>
![Diagram of a knowledge graph showing connections between YouTube product area and product area X, highlighting a server issue impacting YouTube.](assets/sre2_0901.png)
-->

<a id="ref-ch09_fig01"></a>
![显示 YouTube 产品区与产品区 X 之间关联的知识图图，突出显示影响 YouTube 的服务器问题。](assets/sre2_0901.png)

<!-- English original
**Figure 9-1. A knowledge graph intuitively displaying a problem affecting the YouTube product area (PA) caused by a server in product area X**
-->

**图 9-1. 知识图直观显示一个影响 YouTube 产品区的问题（PA），由产品区 X 的服务器造成。**

<!-- English original
Asset taxonomies provide the organizing principles for the knowledge graph. A taxonomy creates a classification hierarchy, allowing you to organize system assets (such as systems, databases, or data pipelines) into broader and narrower categories. For example, a static content server can be classified as a subcategory of a broader “infrastructure systems” category.
-->

资产分类法为知识图提供了组织原则。分类法创建了分类等级，允许您将系统资产（如系统，数据库，或数据管道）组织成更广泛和更窄的类别。例如，静态内容服务器可归类为更广泛的“基础设施系统”类别的子类别。

<!-- English original
A knowledge graph is often built on top of a data lake to provide structure and meaning to what is otherwise raw, undifferentiated data. The knowledge graph acts as a logical layer or a “smart index” over the vast datasets stored in the lake, without being tied to a specific physical storage model.
-->

知识图常建在一个数据湖的顶部，为原本原始的，无差别的数据提供结构和意义。知识图在不与特定的物理存储模型挂钩的情况下，在湖中储存的庞大数据集上起到逻辑层或“智能指数”的作用。

<!-- English original
For observability, the transformation we’ve been describing is powerful because the raw, high-volume data (such as logs, time series, and traces) can reside in the data lake, while the knowledge graph provides the curated, comprehensive view needed to navigate it efficiently. An investigator can use the graph’s clear representation of services and pipelines to quickly derive insights such as where the problem started from and which products are being affected without domain expertise on the intermediary services, dramatically <a id="ref-id1644"></a><a id="ref-id1645"></a>speeding up analysis.
-->

用于可观测性，我们描述的转变是强大的因为原始的，大量的数据（如日志，时间序列，和痕迹）可以栖息于数据湖中，而知识图则提供了高效导航所需的经过整理的，全面的视图。调查员可以利用图表对服务和管道的明确表述来迅速获得一些见解，例如问题从何而来，以及没有中间服务领域专门知识的产品正在受到影响，这非常严重<a id="ref-id1644"></a><a id="ref-id1645"></a> 加快分析。

<!-- English original
This continuous evolution aims to further automate the process of incident response while making it more intelligent, moving beyond human-intensive analysis to more proactive and predictive capabilities, ultimately leading to more resilient and efficient systems. At the same time, the usage of data lakes, knowledge graphs, and asset taxonomies enables AI<sup><a id="ref-id1646-marker"></a>[2](#ref-id1646)</sup> to potentially use those datasets to extend trained models using Model Context Protocol (MCP) interfaces and/or retrieval-augmented generation (RAG).<sup><a id="ref-id1647-marker"></a>[3](#ref-id1647)</sup>
-->

这种持续演化的目的是进一步自动化事件响应的过程，同时使其更加智能化，超越人密集分析，转向更主动和预测的能力，最终导致更具有弹性和效率的系统。同时，使用数据湖、知识图和资产分类法使 AI<sup><a id="ref-id1646-marker"></a>[2](#ref-id1646)</sup>能够利用这些数据集，利用示范背景协议（MCP）接口和/或检索-增强生成（RAG），扩展经过培训的模型。<sup><a id="ref-id1647-marker"></a>[3](#ref-id1647)</sup>

<!-- English original
The evolution of monitoring has led to a shift from service-focused observability to [product-focused observability](https://sre.google/resources/practices-and-processes/product-focused-reliability-for-sre), with an emphasis on understanding signals that directly impact customers. Understanding how customers interact with the product is more important than knowing the exact “nines” of individual service availability (see [“Customer-Centric Monitoring”](#ref-ch09_customer_centric_monitoring)).
-->

监控的演变导致从以服务为重点的可观测性转向[注重产品可观测性](https://sre.google/resources/practices-and-processes/product-focused-reliability-for-sre)，强调了解直接影响客户的信号。了解客户与产品的互动方式比了解个人服务的准确“九”可用性更为重要（见[“海关-儿童监控”](#ref-ch09_customer_centric_monitoring)）。

<!-- English original
Observability, as a discipline, is an ongoing journey of improvement within the realms of systems monitoring and incident response. This progress is often characterized by new trends and iterations, frequently branded as [“Observability 2.0”](https://oreil.ly/B5XFg) and [subsequent versions](https://oreil.ly/rIlWo), signifying advances in techniques and philosophies.
-->

可观测性，作为一个学科，是系统监控领域和事件响应范围内不断改进的旅程。这一进步的特点是新的趋势和迭代，往往被标注为[“可观测性 2.0”](https://oreil.ly/B5XFg)和[后续版本](https://oreil.ly/rIlWo)，表明技术和哲学的进步。

<!-- English original
A critical objective behind these advancements is to provide more effective and sophisticated support for engineers who are on-call. The primary goal in an outage context is to significantly reduce time to mitigation (TTM)<a id="ref-id1648"></a><a id="ref-id1649"></a> by enhancing their ability to understand and diagnose system behavior. This metric, crucial in incident management, represents the duration from the customer-centric detection of an issue (see [“Customer-Centric Monitoring”](#ref-ch09_customer_centric_monitoring)) to its containment or resolution. A secondary goal is to reduce time to detect (TTD)<a id="ref-id1650"></a><a id="ref-id1651"></a><a id="ref-id1652"></a> for incidents, sometimes even preventing customer impact beyond SLAs.
-->

这些进步背后的一个关键目标是为身居工程师提供更有效和更精密的支持值班。在服务中断上下文中的首要目标是通过增强他们理解和诊断系统行为的能力，大幅缩短时间至缓解（TTM）<a id="ref-id1648"></a><a id="ref-id1649"></a>。这一衡量标准在事件管理中至关重要，它代表了从以客户为中心的对某一问题的发现（见[“海关-儿童监控”](#ref-ch09_customer_centric_monitoring)）到其遏制或解决的持续时间。一个次要目标是缩短时间，以发现（TTD<a id="ref-id1650"></a><a id="ref-id1651"></a><a id="ref-id1652"></a>事件，有时甚至防止客户撞击超过 SLA。

<!-- English original
Consequently, a reduction in TTM directly leads to a reduction in <a id="ref-id1653"></a><a id="ref-id1654"></a>time to resolve (TTR). The ultimate benefit of this accelerated resolution is a return to normal operation, where capacity, release cycles, and system health are as expected. In essence, the evolution of observability empowers engineers to ensure business continuity and maintain a high level of customer satisfaction even in the face of system <a id="ref-id1655"></a>disruptions.
-->

因此，减少 TTM 直接导致减少<a id="ref-id1653"></a><a id="ref-id1654"></a>解决的时间（TTR）。这种加速解析的最终好处是恢复正常运行，使能力、释放周期和系统健康都达到预期水平。本质上，可观测性的进化使工程师们有能力确保业务的连续性，即使在面对系统<a id="ref-id1655"></a>中断的情况下也保持高水平的客户满意度。

<!-- English original
<a id="sec-1"></a>
-->

<a id="sec-1"></a>

<!-- English original
## From Monitoring to Observability: A Modern Approach
-->

## 从监控到可观测性：现代方法

<!-- English original
One of the <a id="ref-id1656"></a>key aspects of running a successful SRE practice is the ability to deeply understand how your system works. Reviewing design documents and talking with product development teams is an important part of that at the start, but once the system is running in production, you need something more to identify potential and actual issues. This is where modern observability comes in. These days, observability shouldn’t just tell you if something is broken but also how and why it broke. Modern observability platforms can even be used to predict when the system might break.
-->

<a id="ref-id1656"></a> 运行成功 SRE 做法的关键方面之一是深刻理解你的系统如何运作的能力。审核设计文件并与产品开发团队交谈是其中的一个重要部分，但一旦系统投入生产，你需要更多的东西来识别潜在的和实际的问题。现代可观测性就在这里出现。这些天可观测性也不应该只告诉你，现代可观测性平台甚至可以用来预测系统何时可能破裂。

<!-- English original
This need has become more acute as systems have evolved. In the past, systems were simpler, often consisting of a few large, monolithic components. Setting up monitoring for them involved a fair amount of manual work. For example, you would manually configure a system like Prometheus, specifying which servers to scrape for time series. Then you would manually create dashboards for each component: perhaps one for the database, another for the middleware, and possibly a third for client-side behavior.
-->

随着系统的发展，这种需求变得更加迫切。过去系统比较简单，往往由少数大型的单体组件组成。建立对这些企业的监控需要相当数量的手工工作。例如，您会手动配置类似 Prometheus 的系统，指定要刮掉的服务器 时间序列。然后您会手动为每个组件创建仪表板：也许是数据库的仪表板，中间的软件的仪表板，还有可能是客户端行为的第三个仪表板。

<!-- English original
Modern systems are frequently far more complex, and architectures based on microservices are now common. Microservices offer many advantages, such as decoupled releases, better isolation of concerns, and more straightforward capacity management. However, these systems present a challenge from an observability perspective. Manually configuring dashboards and alerts for hundreds or thousands of services becomes impossibly difficult. As the number of components involved in every request grows, tracing is becoming increasingly valuable. The ability to follow a request through your workloads can help you understand data flow through the system and pinpoint latency bottlenecks and other issues.
-->

现代系统往往要复杂得多，基于微服务的架构现在已很普遍。微观服务提供许多好处，例如解除释放，更好地孤立关切，以及更直接的能力管理。然而，这些系统从可观测性的角度提出了挑战。手动配置仪表板和告警，为数百或数千种服务，变得难以应付。随着每项请求所涉组成部分数量的增加，追查工作正变得越来越有价值。能够通过你的工作量来跟踪请求，可以帮助你了解数据通过系统流，并识别延迟瓶颈和其他问题。

<!-- English original
To manage this complexity, we’ve found that an effective strategy combines three key areas:

- Out-of-the-box dashboards
- Intelligent alerting
- Automatic mitigation
-->

为了处理这种复杂情况，我们发现有效的战略将三个关键领域结合起来：

- 盒外仪表板
- 智能告警 （中文（简体） ）。
- 自动缓解

<!-- English original
Let’s explore how we use these strategies at Google to equip teams with the data they need to fully know their systems.
-->

探索如何运用这些策略 Google，

<!-- English original
<a id="sec-2"></a>
-->

<a id="sec-2"></a>

<!-- English original
### From Manual to Out-of-the-Box Dashboards
-->

### 从手工搭建到开箱即用的仪表盘

<!-- English original
In the days of monoliths, dashboards <a id="ref-ddshtmp"></a><a id="ref-obsrv_dyndshtemp"></a><a id="ref-dshbrdtemp_observ"></a>were king, but their creation and maintenance were a source of toil. In the world of microservices, this toil is prohibitive. To solve this problem, we built a system that automates much of the process of creating dashboards.
-->

在单立时代，仪表板<a id="ref-ddshtmp"></a><a id="ref-obsrv_dyndshtemp"></a><a id="ref-dshbrdtemp_observ"></a>是国王，但其创作和维护是琐务的来源。在微服务的世界中，这个琐务是令人望而却步的。为了解决这个问题，我们建立了一个系统，将创建仪表板的大部分过程自动化。

<!-- English original
Services are automatically discovered by our internal monitoring system, [Monarch](https://oreil.ly/z2gMQ). Because microservices frequently reuse the same libraries (e.g., for RPCs, storage, or authentication), common time series are automatically retained in a way that is consistent across all components. We created dynamic dashboard templates that allow SREs to see various aspects of their services (e.g., an RPC dashboard or a memory usage dashboard) and built a system that automatically discovers which dashboards apply to which services. This dynamism allows dashboards to present a view tailored to the specific context and state of the system the user is exploring. The view allows an SRE to select a service they care about and browse through an automatically generated set of dashboards, all of which are potentially useful. This approach is a key evolution from our earlier thinking, where we emphasized the importance of manually curating a handful of key dashboards for a service.
-->

服务由我们的内部监控系统自动发现，[君主制](https://oreil.ly/z2gMQ)。因为微服务经常重复使用相同的库（如用于 RPCs，存储，或认证），常见的时间序列自动保留的方式在所有组件之间一致。我们创建了动态仪表板模板，允许 SRE 查看其服务的各个方面（例如 RPC 仪表板或内存使用仪表板），并建立了一个系统，自动发现哪些仪表板适用于哪些服务。这种活力使仪表板能够呈现一个适合用户正在探索的系统具体背景和状态的视图。视图允许一个 SRE 选择他们关心的服务，并通过自动生成的一组仪表板浏览，这些都具有潜在的作用。这种方法与我们早先的想法是关键的演变，我们强调手动管理服务的一些关键仪表板的重要性。

<!-- English original
This approach also reduces dashboard duplication and makes it easier to mitigate complex outages. When teams need to collaborate to resolve an outage, they can look at each other’s systems knowing that the data they see will be consistent. This shared understanding avoids situations where client-side and server-side numbers don’t seem to match simply because manually created dashboards use different conventions for how to format the data. Furthermore, maintainers of common libraries can provide dashboards related to those libraries, ensuring that the SREs running services always have access to the best observability data their library exports.
-->

这种方法还减少了仪表板重复，并使得减轻复杂程度更加容易服务中断。当团队需要合作解决一个服务中断时，他们可以互相观察对方的系统，知道他们看到的数据会一致。这种共同理解避免了客户端和服务器端数字似乎不匹配的情况，因为人工创建的仪表板使用不同的常规来格式化数据。此外，共同图书馆的维护者可以提供与这些图书馆有关的仪表板，确保 SRE 运行的服务总是能够获取最佳可观测性数据，其图书馆输出。

<!-- English original
As our observability practices matured, we noticed that the most difficult outages often required breaking down time series along dimensions with extremely high cardinality (i.e., a very large number of unique values—millions to trillions, or even unbounded), for example by username or IP address. This scenario pushed us against the inherent limitations of our monitoring stack. On one hand, our metrics platforms, like Prometheus and Monarch, excel at structured, low-cardinality data but, as we’ll discuss, struggle with the immense volume of high-cardinality time series. On the other hand, our logging systems can capture this level of cardinality but are slower and more costly for the kind of ad hoc analysis needed during an incident. This kind of high-cardinality data is invaluable for pinpointing the precipitating factors of complex failures. The cost and performance impact of forcing it into a metrics model makes it impractical to simply retain everything. This issue remains an active and important challenge, as we explore new ways to get the best of both worlds: the deep insights of high-cardinality data without overwhelming<a id="ref-id1657"></a><a id="ref-id1658"></a><a id="ref-id1659"></a> our core systems (see [“High-Availability Telemetry Versus Analytics Telemetry”](#ref-ch09_high_availability_telemetry_versus_analytics_telemetry)).
-->

随着我们可观测性做法的成熟，我们注意到，最困难的服务中断往往需要沿着极其重要（即大量独特的价值——百万至万亿甚至无限制）的维度分解时间序列，例如，用用户名或 IP 地址分解。这种情景使我们无法克服监控堆积的固有局限性。一方面，我们的衡量平台，如普罗米修斯和君主，擅长于结构化的低基数数据，但是，正如我们将讨论的那样，时间序列。另一方面，我们的伐木系统可以捕捉这种基本程度，但对于事故期间所需的特别分析来说，速度较慢，成本较高。这种高基数数据对于查明复杂失败的催化因素来说是十分宝贵的。迫使它进入一个衡量模型的成本和性能影响使得简单地保留一切是不切实际的。这个问题仍然是积极而重要的挑战，因为我们探索了获得两个世界最佳的新方法：在不压倒性的情况下对高心力数据的深刻见解<a id="ref-id1657"></a><a id="ref-id1658"></a><a id="ref-id1659"></a> 我们的核心系统（见[“高可用性遥测 Versus 分析型遥测”](#ref-ch09_high_availability_telemetry_versus_analytics_telemetry)）。

<!-- English original
<a id="sec-3"></a>
-->

<a id="sec-3"></a>

<!-- English original
### From Static Thresholds to Intelligent Alerting
-->

### 从静态阈值到智能告警

<!-- English original
Having common<a id="ref-obsrv_intalrt"></a><a id="ref-alrt_int"></a><a id="ref-intalrt_obsrv"></a> dashboards is a great start, but what about alerts? The same challenge of manual configuration we saw with dashboards applies here, too. In a world of microservices, configuring alerts independently for each one risks creating blind spots. This risk is especially true for cause-based alerts—for example, for quota and resource usage—which remain useful even as we favor alerts based on SLOs. What if we forget to set up an alert when one microservice is running out of quota?
-->

拥有共同的<a id="ref-obsrv_intalrt"></a><a id="ref-alrt_int"></a><a id="ref-intalrt_obsrv"></a>仪表板是一个伟大的开始，但告警呢？我们用仪表板看到的手动配置挑战也在这里适用。在微服务的世界中，独立配置告警每个都有可能产生盲点。这种风险对基于原因的告警——例如配额和资源使用——尤其适用，尽管我们赞成告警基于 SLO，但这种风险仍然有用。倘若我们忘记设立告警 当一个微服务的配额用完了呢？

<!-- English original
Let’s imagine an example where we have a set of microservices and we want to be alerted when they serve too many RPC errors. We could set a static threshold—say, 0.05% errors—for all services. That threshold is an easy solution, but a blunt one; it doesn’t account for the fact that some services have low traffic while others serve thousands of queries per second. With a static threshold, we risk waking an on-caller for a low-volume service when only a few queries fail, while being too permissive for a high-volume service where even a low error rate can affect many users.
-->

以我们拥有一套微服务为例，RPC 错误。我们可以为所有服务设定一个静态的门槛，即 0.05%的错误。也并非因为有些服务流量低，而其他服务则每秒提供数千次查询。有了静态的门槛，我们冒着在只有几个查询失败时，唤醒一个呼叫员，要求提供低量服务，同时对高量服务过于宽容，即使低误差率也会影响许多用户。

<!-- English original
This example is why we’ve developed systems that use either statistics or machine learning to establish a baseline of a system’s behavior and alert when we observe a deviation from it (see [Appendix G](Appendix-G-Modern-Observability-Statistics-and-ML.md#ref-appg)). Such a solution is more robust and strikes a good balance between a one-size-fits-all approach and creating tailored alerts for each aspect of each system. It moves beyond the simple “alert on symptoms” mantra of the previous edition of this book by adding a layer of intelligence to determine when a symptom is critical, thus significantly reducing alert fatigue. Alerts that we have configured universally for all services at Google now account for almost a fifth of all alerts our SREs handle. This automation frees engineers to focus on what they do best: setting up alerts for unique, complex cases and the novel behaviors of new systems. Meanwhile, the automated observability of common problems has become a standard, essential part of our toolkit.
-->

以这个例子为例，我们开发了系统，使用统计数据或机器学习 来建立系统行为的基线，以及告警 当我们观察到偏离时（见[附录 G](appendix-g-modern-observability-statistics-and-ml.md#ref-appg) ）。这种解决办法更有力，在一刀切的做法与为每个系统的每一方面创造量身定制的告警之间达成良好的平衡。它超越了本书上版的简单"告警关于症状的"口号，增加了一层智能来确定症状何时是临界的，从而显著减轻了告警疲劳。告警，我们为所有服务配置了通用的 Google，现在几乎占了告警我们 SRE 手柄的五分之一。这种自动化让工程师们可以专注于他们最擅长的工作：为独特，复杂的案例和新系统的新行为设置告警。同时，共同问题的自动化可观测性已经成为我们工具包中一个标准的基本部分。

<!-- English original
While company-wide <a id="ref-id1660"></a>horizontal alerts are powerful, we found that this same need exists at a more granular level. Not every service uses a [Tensor Processing Unit (TPU)](https://oreil.ly/DhyoW), but for those that do, a common set of alerts for TPU health is critical. Similarly, many services might rely on a shared authentication library or display map tiles. This insight led us to develop systems for creating horizontal alerts that apply to a specific *subset* of an organization. This setup allows teams that maintain these common components—be they hardware or software—to provide expert-level alerting to all of their users automatically, ensuring consistent and comprehensive monitoring for any service that opts into that ecosystem. While the idea of reusable alert templates has historical precedent (teams developed reusable alert libraries two decades ago), the approach has evolved from an occasional improvement into a standard, centralized, organization-wide strategy.
-->

虽然全公司<a id="ref-id1660"></a>水平告警是强大的，但我们发现这种相同的需要存在于更颗粒的层次上。并非每个服务都使用一个[日用处理股 （TPU）](https://oreil.ly/DhyoW)，但对于做服务的人来说，一个常见的告警集用于 TPU 健康是关键。同样，许多服务可能依赖于共享认证库或显示地图牌。这种见解使我们制定了适用于一个组织特定*子集*的横向告警创建系统。这种设置使维护这些共同组件的团队——无论是硬件还是软件——能够自动向所有用户提供专家级告警，确保选择进入生态系统的任何服务都得到一致和全面的监控。虽然可重复使用告警模板的想法有历史先例（团队在 20 年前开发了可重复使用的告警图书馆），但这一方法已经从偶尔改进演变成标准，集中化，全组织范围的战略。

<!-- English original
Deriving meaningful conclusions before issues become major problems is a cornerstone of modern observability. AI models can be trained on historical data to learn normal behavior. When new data deviates significantly from this learned behavior—even in subtle ways—it’s flagged as an anomaly. This action helps reduce alert noise and enables dynamic thresholds that adjust automatically. Predictive monitoring takes using historical data a step further by using AI to forecast future system behavior (like resource needs or potential failures), which allows teams to proactively address<a id="ref-id1661"></a><a id="ref-id1662"></a><a id="ref-id1663"></a> problems before they occur.
-->

在问题成为重大问题之前得出有意义的结论是现代可观测性的基石。AI 模型可以接受历史数据培训，学习正常行为。当新数据与这种学到的行为大相径庭时，即使以微妙的方式出现，它也被称为异常。这个动作有助于减少告警噪声，并使得能自动调整的动态阈值。预测性监控通过使用 AI 来预测未来的系统行为（如资源需求或潜在故障），将历史数据作为更进一步，这使得团队在问题发生前可以主动解决<a id="ref-id1661"></a><a id="ref-id1662"></a><a id="ref-id1663"></a>。

<!-- English original
<a id="ref-ch09_from_investigation_to_automatic_mitigation"></a>
-->

<a id="ref-ch09_from_investigation_to_automatic_mitigation"></a>

<!-- English original
<a id="sec-4"></a>
-->

<a id="sec-4"></a>

<!-- English original
### From Investigation to Automatic Mitigation
-->

### 从排查问题到自动缓解故障

<!-- English original
In the past, when an alert fired, <a id="ref-id1664"></a><a id="ref-id1665"></a><a id="ref-id1666"></a>an SRE could read through a handful of dashboards to understand what was going on. In a modern microservice architecture, however, an outage might involve dozens of components failing in complex, interrelated ways, making that manual approach much more expensive. Our research shows that SREs follow common investigation patterns and frequently check similar symptoms: this approach has not changed, but the scale has increased dramatically. To manage this increased complexity, we now automate the process of checking for common symptoms when an alert fires.
-->

过去，当一个告警开火时，<a id="ref-id1664"></a> <a id="ref-id1665"></a> <a id="ref-id1666"></a> aSRE 可以通过几台仪表板读取，以了解到底发生了什么。然而，在现代的微观服务架构中，服务中断可能涉及数十个以复杂、相互关联的方式失效的组件，使人工操作方法更加昂贵。我们的研究表明 SRE 遵循了共同的调查模式，并经常检查类似的症状：这种方法没有改变，但规模已经急剧扩大。为了管理这种日益复杂的情况，我们现在将告警火灾时检查常见症状的过程自动化。

<!-- English original
Instead of giving SREs generic dashboards to read through, we are now beginning to create dashboards *in response to an alert*. These dashboards contain summaries of the most common symptoms checked during an outage investigation. Automating these checks, especially if they are performed across hundreds of dependent microservices, leads to noticeable savings in TTM. Instead of starting from an empty page and a playbook, SREs begin with a list of issues we have identified automatically, which gives them a significant head start. If possible, we take that a step further and suggest mitigations that SREs can apply quickly, creating a customized, auto-generated playbook—one that didn’t exist before the alert was fired in that specific context.
-->

而不是给 SRE 通用的仪表板来读取，我们现在开始创建仪表板*告警 答复*。这些仪表板中包含在一次服务中断调查中检查的最常见症状的概要。使这些检查自动化，特别是如果这些检查是在数百个依赖的微观服务中进行的，则在 TTM 中可以节省显著的费用。与其从空页和游戏本开始，SRE 从我们自动确定的问题清单开始，这让他们有一个重要的头条开始。如果可能，我们再进一步，并建议减轻影响，SRE 创建自定义的、自动生成的游戏本 — 即一个在游戏前不存在的游戏本。告警被开除的具体背景。

<!-- English original
Creating dashboards in response to an alert is a direct application of the SRE principle of eliminating toil, which aims to systematically reduce the burden of repetitive operational work. We can even take it a step further and automate [generic mitigations](https://oreil.ly/F334I): preplanned responses that address a wide range of problems without needing to know the specific ones currently at play. While these actions have been a part of the SRE toolkit for a while, the confidence we have in modern monitoring approaches now allows us to automate them.
-->

响应告警而创建仪表板是直接应用 SRE 消除琐务的原则，其目的是系统地减轻重复作业工作的负担。我们甚至可以进一步采取进一步的行动，并实现自动化[一般性缓解措施](https://oreil.ly/F334I)：预先计划的反应，解决广泛的问题，而不需要知道目前正在发挥作用的具体问题。虽然这些行动是 SRE 工具箱的一部分，但我们现在对现代监控方法的信心使我们可以将其自动化。

<!-- English original
If the system detects a statistically significant increase in errors or latency following a new release, it can automatically roll it back. If a service is under heavy load, it can automatically be scaled up. If a cluster shows signs of failure, traffic can be automatically drained away from it.
-->

如果系统在统计学上发现错误的增加或延迟在新发布后，可以自动向后滚动。如果一项服务负载过重，可以自动扩大。如果一个集群显示故障迹象，交通可以自动排出。

<!-- English original
We can enhance this automation further by predicting issues and applying mitigations before they impact users, leading us toward self-healing systems where agents take action to maintain system health instead of restoring it. For example, such an approach could be used to request minor increases in quota in response to an influx of users and an anticipated shortage of resources. This setup frees engineers from the toil of constantly reacting to known issues and allows them to focus on improving the system’s architecture and more fundamental aspects of reliability.
-->

我们可以通过预测问题和在影响用户之前应用缓解措施，进一步加强这种自动化，从而引导我们建立自我康复系统，使智能体采取行动来维持系统的健康，而不是恢复系统的健康。例如，可以采用这种办法，要求针对用户的涌入和预计资源短缺的情况，略微增加配额。这种设置使工程师们摆脱了琐务对已知问题不断作出反应的束缚，让他们能够专注于改善系统的架构和可靠性的更根本的方面。

<!-- English original
<a id="sec-5"></a>
-->

<a id="sec-5"></a>

<!-- English original
### Moving Forward
-->

### 下一步

<!-- English original
Leveraging proactive insights, dynamic data exploration, and intelligent automation helps SREs gain deep visibility into system health and behavior. This combined approach allows us to evaluate if the system works the way we think it does. If it doesn’t, how is it different, and what should we do about it? This evaluation enables immediate, informed action that ultimately leads to more stable and reliable services.
-->

利用主动的洞察力，动态数据探索，以及智能自动化帮助 SRE 深入了解系统健康和行为。这种综合方法使我们能够评估该系统是否按我们所认为的方式运作。如果它不这样做，它有什么不同，我们该怎么办呢？这一评估有助于立即采取知情行动，最终导致更稳定和可靠的服务。

<!-- English original
<a id="ref-ch09_high_availability_telemetry_versus_analytics_telemetry"></a>
-->

<a id="ref-ch09_high_availability_telemetry_versus_analytics_telemetry"></a>

<!-- English original
<a id="sec-6"></a>
-->

<a id="sec-6"></a>

<!-- English original
## High-Availability Telemetry Versus Analytics Telemetry
-->

## 高可用性遥测与分析型遥测

<!-- English original
*Analytics telemetry*, which <a id="ref-id1667"></a><a id="ref-id1668"></a>allows for a tolerable delay (seconds to minutes) in data processing, is the foundation for *observability analytics*—the practice of using comprehensive insights and complex analyses to deliver key observability outcomes, such as a better understanding of how systems are working or failing. In contrast, *high-availability telemetry* focuses on immediate responses to critical events. Both types of telemetry are critical to a system’s lifecycle and response strategy.
-->

*分析型遥测*，<a id="ref-id1667"></a><a id="ref-id1668"></a>允许在数据处理中出现可容忍的延迟（秒到分钟），是*可观测性 分析*的基础——使用全面的洞察力和复杂的分析来提供关键可观测性结果的做法，例如更好地了解系统是如何运作或失败的。相比之下，*高可用性遥测*则侧重于对关键事件的即时反应。这两类遥测对系统生命周期和反应战略至关重要。

<!-- English original
<a id="ref-ch09_high_availability_telemetry"></a>
-->

<a id="ref-ch09_high_availability_telemetry"></a>

<!-- English original
<a id="sec-7"></a>
-->

<a id="sec-7"></a>

<!-- English original
### High-Availability Telemetry
-->

### 高可用性遥测

<!-- English original
The focus of <a id="ref-havtelem"></a><a id="ref-incmit_havtelem"></a><a id="ref-miti_hiavtel"></a>high-availability telemetry is to enable the immediate detection of and response to operational issues by delivering data with minimal delay. This immediacy is critical for maintaining system stability and reliability, as it directly triggers instantaneous alerts and provides the up-to-the-second insights needed for rapid incident mitigation. The primary goal is to facilitate swift, decisive action, making it the backbone of any effective, time-critical operational strategy.
-->

<a id="ref-havtelem"></a> <a id="ref-incmit_havtelem"></a> <a id="ref-miti_hiavtel"></a> 高可用性遥测的焦点在于通过在最小的延迟下提供数据，使能立即发现和应对操作问题。这种即时性对于维持系统稳定性和可靠性至关重要，因为它直接触发瞬间告警，并提供了快速缓解事件所需的最新第二点的见解。首要目标是促进迅速和果断的行动，使其成为任何有效和时间紧迫的业务战略的基础。

<!-- English original
Common use cases for high-availability telemetry include:
-->

高可用性遥测的常用病例包括：

<!-- English original
**Control loops**
-->

**控制环路**

<!-- English original
Controlling systems that require immediate feedback to make high-availability adjustments, such as traffic management, load balancing, and network control
-->

控制需要即时反馈的系统进行高可用性调整，如流量管理，负载均衡，和网络控制

<!-- English original
**Alerting**
-->

**告警**

<!-- English original
Triggering alerts when critical metrics exceed predefined thresholds to enable rapid response
-->

告警 当临界度量超过预先确定的阈值，以促成快速反应时

<!-- English original
**Fault detection**
-->

**错误检测**

<!-- English original
Identifying and mitigating failures as they happen
-->

查明和减轻发生失败的情况

<!-- English original
**Security monitoring**
-->

**安全监控**

<!-- English original
Detecting and responding to security threats in real time to minimize potential damage
-->

实时发现和应对安全威胁，以尽量减少潜在破坏

<!-- English original
**Probers**
-->

**普罗伯斯**

<!-- English original
Using synthetic monitoring to get high-availability feedback on the health of a service by simulating user behavior
-->

使用合成监控来获得高可用性 通过模拟用户行为对服务健康性的反馈

<!-- English original
**Incident handling**
-->

**事故处理**

<!-- English original
Providing low-latency data and alerts that enable rapid mitigation and minimize the impact and duration of the event
-->

提供低延迟个数据和告警个数据，以便迅速缓解并尽量减少事件的影响和持续时间

<!-- English original
The requirements for high-availability telemetry focus on speed and immediate action:
-->

高可用性遥测的要求侧重于速度和立即行动：

<!-- English original
**Low latency**
-->

**低 延迟**

<!-- English original
Data<a id="ref-lat_hiavtel"></a> must be captured and processed with minimal delay, typically subsecond to a few seconds. This is critical for enabling rapid feedback and reactive control of systems.
-->

数据<a id="ref-lat_hiavtel"></a>必须用最小的延迟来捕捉和处理，一般是次秒到几秒。这对于迅速反馈和对系统进行反应控制至关重要。

<!-- English original
**High throughput**
-->

**高吞吐量**

<!-- English original
The system needs to handle a large volume of data continuously and efficiently to keep up with the high-availability flow.
-->

该系统需要持续高效地处理大量数据，以跟上高流可用性。

<!-- English original
**High reliability**
-->

**高度可靠性**

<!-- English original
The data pipeline must be highly reliable to ensure that critical alerts and control signals are not missed.
-->

数据管道必须高度可靠，以确保关键信号告警和控制信号不被错过。

<!-- English original
**Simple processing**
-->

**简单处理**

<!-- English original
The processing should be lightweight and focused on immediate metrics and thresholds to<a id="ref-id1669"></a><a id="ref-id1670"></a><a id="ref-id1671"></a> enable a rapid response to issues.

> **Note**
>
> Ingesting, storing, and querying high-cardinality time series is crucial for low latency and reliability in high-availability systems that aren’t built for metrics with unbounded cardinality, such as systems tied to individual users or requests.
-->

处理应轻量级，并注重即时的度量和阈值到<a id="ref-id1669"></a><a id="ref-id1670"></a><a id="ref-id1671"></a>，以便能够对问题作出迅速反应。

> **注意**
>
> 高基数时间序列的引证、存储和查询对于低延迟和高可用性系统可靠性至关重要，这些系统并非为无约束的临界度的度量而建造，例如与个别用户或请求挂钩的系统。

<!-- English original
<a id="sec-8"></a>
-->

<a id="sec-8"></a>

<!-- English original
### Analytics Telemetry
-->

### 分析型遥测

<!-- English original
Analytics telemetry <a id="ref-anatelem"></a><a id="ref-incinv_anatelem"></a>can tolerate greater delays in data processing, typically ranging from seconds to minutes, or even longer in some cases. This delay is acceptable because this form of telemetry focuses on providing comprehensive insights and supporting complex analyses that inform long-term strategy and incident investigation. This approach allows for more complex computations and data aggregation, with an emphasis on understanding system behavior rather than immediate reaction.
-->

分析型遥测<a id="ref-anatelem"></a><a id="ref-incinv_anatelem"></a>可以容忍数据处理中更大的延迟，一般从秒到分钟不等，有时甚至更长。这种拖延是可以接受的，因为这种遥测形式侧重于提供全面的见解和支持复杂的分析，为长期战略和事件调查提供参考。这种方法可以进行更复杂的计算和数据汇总，重点是了解系统行为而不是即时反应。

<!-- English original
Common use cases for analytics telemetry include:
-->

分析型遥测常用的病例包括：

<!-- English original
**Trend analysis**
-->

**趋势分析**

<!-- English original
Identifying long-term trends and patterns to predict potential future problems
-->

确定长期趋势和模式，预测未来可能出现的问题

<!-- English original
**Performance optimization**
-->

**业绩优化**

<!-- English original
Pinpointing system bottlenecks and areas for improvement over time
-->

确定系统瓶颈和需要逐步改进的领域

<!-- English original
**Capacity planning**
-->

**容量规划**

<!-- English original
Forecasting future resource needs based on historical data and trends
-->

根据历史数据和趋势预测未来资源需求

<!-- English original
**Analysis of incident triggers**
-->

**事件触发因素分析**

<!-- English original
Investigating past incidents by examining detailed, aggregated data to understand the underlying causes
-->

通过审查详细、汇总的数据调查过去的事件，以了解其根本原因

<!-- English original
**Security audits**
-->

**安保审计**

<!-- English original
Analyzing historical data to detect potential security breaches or suspicious activity that may not have been caught in real time
-->

分析历史数据，发现可能未实时发现的安全漏洞或可疑活动

<!-- English original
**Business analytics**
-->

**商业分析**

<!-- English original
Analyzing business time series to understand performance, identify <a id="ref-id1672"></a><a id="ref-id1673"></a>opportunities, and make data-driven decisions
-->

分析业务时间序列 以了解业绩，确定<a id="ref-id1672"></a><a id="ref-id1673"></a>机会，并作出数据驱动的决定

<!-- English original
The requirements for <a id="ref-id1674"></a>analytics telemetry prioritize comprehensive analysis over immediate response:
-->

<a id="ref-id1674"></a> 分析型遥测的要求将综合分析置于优先位置，而不是立即反应：

<!-- English original
**Data aggregation and storage**
-->

**数据汇总和存储**

<!-- English original
The system needs to be able to aggregate and store large volumes of historical data for long-term analysis. This requirement supports tasks like trend analysis and capacity planning.
-->

该系统需要能够汇总和储存大量的历史数据，以供长期分析。这一要求支持趋势分析和容量规划等任务。

<!-- English original
**Complex processing**
-->

**复杂处理**

<!-- English original
The system must feature a flexible data model and query language to enable a wide spectrum of analyses on high-cardinality data, from security audits to performance tuning, including complex computations such as applying machine learning models.
-->

该系统必须具备灵活的数据模型和查询语言，以便能够对高基数数据进行广泛的分析，从安全审计到性能调试，包括应用机器学习模型等复杂的计算。

<!-- English original
**Scalability**
-->

**可扩展性**

<!-- English original
The system must be scalable to handle increasing data volumes over time as more data is collected for historical analysis.
-->

随着收集更多的数据以供历史分析，该系统必须具有可扩展性，以处理随时间推移而增加的数据量。

<!-- English original
**Low cost**
-->

**低费用**

<!-- English original
Low cost is critical, primarily to support the immense volume of data generated by high-cardinality metrics and the desire to store it for longer periods to facilitate historical context and in-depth understanding.
-->

低成本至关重要，主要是为了支持高基数计量法产生的大量数据，以及希望储存数据较长时间，以便利历史背景和深入理解。

<!-- English original
**Data completeness**
-->

**数据完整性**

<!-- English original
For accurate insights and comprehensive offline analysis, ensuring data completeness (the ability to retrieve the entire dataset from the system) often takes precedence over achieving low latency.

> **Note**
>
> Analyzing complex failures often requires breaking down telemetry by dimensions with very “high cardinality” (for example: by customer ID, application version, or session IDs).
-->

为了准确的洞察力和全面离线分析，确保数据完整性（从系统检索整个数据集的能力）往往优先于实现低延迟。

> **注意**
>
> 分析复杂的故障往往需要用“高基数”的维度来破解遥测（例如：客户 ID，应用程序版本，或会话 IDs）。

<!-- English original
<a id="sec-9"></a>
-->

<a id="sec-9"></a>

<!-- English original
### Design Considerations
-->

### 设计注意事项

<!-- English original
The different requirements of high-availability and analytics telemetry outlined in the previous sections necessitate different design considerations when evaluating your monitoring systems as a whole.
-->

上文各节概述的高可用性和分析型遥测的不同要求，在评价整个监控系统时，必须进行不同的设计考虑。

<!-- English original
<a id="sec-10"></a>
-->

<a id="sec-10"></a>

<!-- English original
#### High-availability monitoring systems
-->

#### 高可用性监控系统

<!-- English original
The <a id="ref-id1675"></a><a id="ref-id1676"></a><a id="ref-id1677"></a>high-availability monitoring stack should minimize dependencies as much as possible. For example, every service at Google has a dependency on monitoring. In turn, monitoring systems should avoid depending on these same underlying services as much as possible. Otherwise, when a production service has issues, monitoring is likely to be down at the same time. The open source solution [Prometheus](https://prometheus.io) and Google’s internal system [Monarch](https://oreil.ly/tTcaV) are examples of systems designed for high-availability monitoring.
-->

<a id="ref-id1675"></a> <a id="ref-id1676"></a> <a id="ref-id1677"></a> 高-可用性 监控堆栈应尽量减少依赖性。例如，Google 的每一项服务都依赖于监控。反过来，监控系统应尽量避免依赖这些相同的基本服务。否则，当生产服务出现问题时，监控工作很可能同时减少。开源解决方案[普罗米修斯](https://prometheus.io)和 Google 的内部系统[君主制](https://oreil.ly/tTcaV)是高-可用性监控系统设计的例子。

<!-- English original
High-availability monitoring systems should prioritize the most recent data over older data. The most important question is whether the monitored services are running fine *now*. By prioritizing the freshest data, these systems avoid building a first-in, first-out (FIFO) model for ingested data points. Instead, they can start serving right away with the freshest data. If the monitoring system goes down, designing the system in this way ensures that you can get back online with the most critical data almost instantly.
-->

高可用性监控系统应优先考虑最新数据而不是旧数据。最重要的问题是被监控的服务是否运行良好*现在*。通过优先处理最新数据，这些系统避免为摄取数据点建立先入先出（FIFO）模式。相反，他们可以马上开始服务最新的数据。如果监控系统下沉，那么这样设计系统可以确保您能够以最关键的数据几乎立即返回网上。

<!-- English original
When compromises need to be made, relax the completeness guarantee over high availability. In contrast to traditional database systems, even partial data is super important to help a system operator deal with an emergency.

> **Tip**
>
> For optimal high-availability telemetry with minimal I/O latency, consider memory, SSDs, or tiered memory architectures with low-latency capabilities. Alerting query latency can be further improved by aggressively utilizing indexing, [hedged reads](https://oreil.ly/vtiUU), and materialized views.
-->

当需要做出妥协时，放松完整性保证，而不是高可用性。与传统数据库系统相对，即使是部分数据对于帮助系统操作员处理紧急情况也具有超重要的意义。

> **提示**
>
> 对于最优化的高可用性遥测，最小的 I/O 延迟，考虑内存，SSDs，或低-延迟能力的分层内存架构。告警 问 延迟 可以通过积极利用索引、[套期读取](https://oreil.ly/vtiUU) 和已实现的观点来进一步改进。

<!-- English original
<a id="sec-11"></a>
-->

<a id="sec-11"></a>

<!-- English original
#### Analytics monitoring systems
-->

#### 分析型监控系统

<!-- English original
Analytics telemetry <a id="ref-ams_descons"></a><a id="ref-id1678"></a><a id="ref-id1679"></a>use cases have different trade-offs. Systems built for this purpose often leverage technologies designed for large-scale data warehousing and analysis. For example, within Google Cloud, services like BigQuery are used to analyze large volumes of log data.
-->

分析型遥测<a id="ref-ams_descons"></a><a id="ref-id1678"></a><a id="ref-id1679"></a> 使用案例有不同的权衡。为此而建立的各种系统往往利用为大规模数据储存和分析而设计的技术。例如，在 Google Cloud 内部，大查询等服务被用于分析大量日志数据。

<!-- English original
To achieve an acceptably low cost, analytics telemetry storage is typically built on top of cheap storage systems on disk. Downsampling is often aggressively applied to the time-series data to address cost constraints.
-->

为了实现可接受的低成本，分析型遥测存储通常在磁盘上廉价存储系统之上进行。降雨取样往往被积极应用于时间序列数据，以解决成本限制问题。

<!-- English original
Analytics telemetry use cases usually involve more time-series data and longer data durations, so the processing system needs to be designed to handle data at scale. For example, the data processing engine needs advanced query optimization and planning to improve the scalability of the queries.
-->

分析型遥测使用案例通常涉及更多的时间序列数据和更长的数据持续时间，因此处理系统需要设计成规模处理数据。例如，数据处理引擎需要高级查询优化和规划，以提高查询的可扩展性。

<!-- English original
<a id="sec-12"></a>
-->

<a id="sec-12"></a>

<!-- English original
### Seamless User Experience
-->

### 流畅的用户体验

<!-- English original
While high-availability<a id="ref-id1680"></a><a id="ref-id1681"></a><a id="ref-id1682"></a><a id="ref-id1683"></a> and analytics telemetry have different requirements, the users of these systems should not need to store, configure, and query them differently. An interface that interacts with both systems and provides a unified experience for users is recommended.
-->

虽然高-可用性 <a id="ref-id1680"></a> <a id="ref-id1681"></a> <a id="ref-id1682"></a> <a id="ref-id1683"></a> 和分析型遥测有不同的要求，但这些系统的用户不需要以不同的方式存储，配置和查询。建议采用与两个系统互动并为用户提供统一经验的接口。

<!-- English original
For example, users should need to integrate only a single client library into their monitored applications, and the library should use the same interface to ingest time-series data into these systems. They should be able to configure data retention parameters, alerts, and other settings coherently through the same framework and UI. Users should also need to interact with only a single query endpoint and language for processing their data. The query endpoint should be able to route queries to the corresponding storage systems based on time series characteristics, retention policies, and other metadata.
-->

例如，用户只需要将一个单一的客户端库整合到其被监控的应用程序中，而图书馆应当使用同样的接口来将时间序列数据摄入这些系统。它们应该能够通过同一框架和 UI 一致地配置数据保留参数告警，以及其他设置。用户还应与仅一个查询端点和语言进行互动，以便处理其数据。查询端点应当能够根据时间序列特性，保留政策，以及其他元数据，将查询传递到相应的存储系统。

<!-- English original
Despite their different backend systems and storage strategies, providing a single client ingestion library, a cohesive configuration framework, and a unified query endpoint allows users to interact seamlessly with both types of telemetry. This approach ensures that users can access both the freshest data for immediate insights and the complete historical record for in-depth analysis without needing to manage or toggle between two separate systems.
-->

尽管后端系统和存储策略不同，但提供单一客户端摄入库，一个凝聚力的配置框架，以及统一的查询端点，用户可以与两种类型的遥测进行无缝互动。这种办法确保用户能够获取最新数据，以便立即了解情况，并获得深入分析的完整历史记录，而无需管理或切换两个不同的系统。

<!-- English original
<a id="ref-ch09_ingestion_evolution"></a>
-->

<a id="ref-ch09_ingestion_evolution"></a>

<!-- English original
<a id="sec-13"></a>
-->

<a id="sec-13"></a>

<!-- English original
## Ingestion Evolution
-->

## 数据采集方式的演进

<!-- English original
Observability tooling is a key consideration for any production service, and decisions made have organization-wide implications. This section focuses on a key aspect of that tooling: generating and ingesting observability signals. The capabilities in this area have evolved steadily over the last decade.
-->

可观测性 工具化是任何生产服务的关键考虑因素，作出的决定具有全组织范围的影响。本节重点介绍该工具的关键方面：生成和摄入可观测性信号。过去十年来，这一领域的能力稳步发展。

<!-- English original
<a id="sec-14"></a>
-->

<a id="sec-14"></a>

<!-- English original
### To Standardize or Not to Standardize
-->

### 是否应该标准化

<!-- English original
In Google’s largest <a id="ref-obsrv_tolstndcons"></a><a id="ref-tol_obsrv_stndcons"></a>products (e.g., Google Search, YouTube, Google Cloud) we enforce a level of standardization on observability tooling, due to the normal hierarchical structure of any big organization, the economies of scale it enables, and the lower cognitive load it ensures. We also have several product SRE teams, such as Waze SRE, that work fairly independently and make decisions about their own observability solutions and tooling.<sup><a id="ref-id1684-marker"></a>[4](#ref-id1684)</sup>
-->

在 Google 最大的<a id="ref-obsrv_tolstndcons"></a><a id="ref-tol_obsrv_stndcons"></a>产品（例如 Google 搜索，YouTube，GoogleCloud）中，由于任何大组织正常的等级结构，它所促成的规模经济，以及它所保证的较低的认知负荷，我们在可观测性工具上强制实行一定的标准化。我们还有多个产品 SRE 团队，如 WazeSRE，它们相当独立地工作，并就自己的可观测性解决方案和工具问题作出决定。 <sup><a id="ref-id1684-marker"></a>[4](#ref-id1684)</sup>

<!-- English original
In our work with Google Cloud customers, we are exposed to many different points of view and requirements when implementing observability. Some customers are looking for fully managed solutions that solve specific pain points, while others look for more generic, flexible, and affordable platforms.
-->

在与 Google Cloud 客户的配合中，我们在执行可观测性时暴露出许多不同的观点和要求。一些客户正在寻找解决具体疼痛点的完全管理的解决办法，而另一些客户则在寻找更通用，更灵活，更负担得起的平台。

<!-- English original
These observations have taught us that although advancements in observability products have been rapid, organizations typically cannot afford the constant changes needed to adapt to every new trend. Each change brings the risk of breaking critical monitoring, not to mention the cost of migrating code and reeducating the team. When evaluating a new observability product, some important questions to ask are:

- How well supported is the product? If it is an open source library, does its community have a strong record of maintenance (i.e., fixing bugs, answering questions)? If it is a proprietary SaaS product, is there a strong commitment from providers and an engaged user base?
- Does the product conform to industry standards? Is it endorsed by an industry group, such as the Cloud Native Computing Foundation (CNCF)?
- Can it be used consistently by all platforms in the company (e.g., backend, mobile, and web)?
- What would happen if the new product were not adopted?
-->

这些意见告诉我们，虽然可观测性产品的进展很快，但各组织通常无法承受适应每个新趋势所需的不断变化。每次改变都带来打破关键监控的风险，更不用说迁移代码和减少团队成本了。在评价一种新产品可观测性时，需要问的一些重要问题是：

- 产品的支持程度如何？如果它是开源库，那么其社区是否有强大的维护记录（即修复 bug，回答问题）？如果这是专有的 SaaS 产品，供应商是否作出有力承诺，是否有一个参与的用户基础？
- 产品是否符合行业标准？是否得到云原电子计算基金会（CNCF）等行业团体的认可？
- 公司内所有平台（如后端、移动和网络）能否一致使用？
- 如果新产品不被采纳会怎样？

<!-- English original
In the long run, migrations to new observability products pay off, but the effort and associated risks must be considered carefully.
-->

从长远来看，向新可观测性产品的迁移是有好处的，但必须认真考虑这一努力和相关的风险。

<!-- English original
Based on those questions, a common pattern we’ve seen is requests to implement solutions that follow open standards, use open source software as much as possible, and focus on specific, well-established technologies (e.g., Prometheus). Why? Not only are these technologies widely adopted, but using open systems also provides distinct benefits. The hope is—and this is generally the case—that by adopting open source software built on open standards, users will avoid having to change observability agents (not to be confused with AI agents!) again, in the future. Instead, they can point their existing agent to a backend of their choosing.
-->

基于这些问题，我们所看到的一种共同模式是要求执行符合开放标准的解决办法，尽可能使用开放源码软件，并注重具体、成熟的技术（如普罗米修斯）。为什么？这些技术不仅被广泛采用，而且使用开放系统也提供了显著的效益。希望——而且一般是这样——通过采用建立在开放标准基础上的开源软件，用户今后将避免再次改变可观测性代理（不与 AI 智能体混淆！）。相反，他们可以把自己的现有智能体指向自己选择的后端。

<!-- English original
The next section discusses one such open <a id="ref-id1685"></a><a id="ref-id1686"></a>standard and the benefits it provides.
-->

下一节讨论这样一个开放<a id="ref-id1685"></a><a id="ref-id1686"></a>标准及其提供的利益。

<!-- English original
<a id="sec-15"></a>
-->

<a id="sec-15"></a>

<!-- English original
### The Advent of OpenTelemetry
-->

### OpenTelemetry 的出现

<!-- English original
Many observability <a id="ref-id1687"></a><a id="ref-id1688"></a><a id="ref-opstnd_obsrvsol"></a>systems start in one of two ways: by collecting logs and trying to glean as much value from them as possible, or by undertaking dedicated instrumentation efforts to create and collect time series. Google’s own observability systems started as homegrown, monolithic efforts. We’ve learned that the cost and complexity of generating and ingesting data are among the most challenging and persistent issues in observability. We decided to take the lessons of our internal system, Census, and work with other major observability vendors and open source systems to create a new industry standard, OpenTelemetry.
-->

许多可观测性 <a id="ref-id1687"></a> <a id="ref-id1688"></a> <a id="ref-opstnd_obsrvsol"></a>系统从两个方面开始：通过收集日志并尽量从中汲取价值，或通过专门仪器工作来创建和收集时间序列。Google 自己的可观测性系统开始是本土的，单体的努力。产生和摄取数据的成本和复杂性是可观测性中最具挑战性和持久性的问题之一。我们决定吸取内部系统，人口普查的经验教训，与其他主要可观测性供应商和开源系统合作，打造新的行业标准"OpenTeleometry"。

<!-- English original
OpenTelemetry (OTel) was founded with these key principles in mind:
-->

OpenTelemeter （OTel） 的建立，考虑到了这些关键原则：

<!-- English original
**Open**
-->

**打开**

<!-- English original
Create a data format that is flexible enough to exchange data across observability vendors and existing proprietary solutions.
-->

创建足够灵活的数据格式，以在可观测性供应商之间交换数据，以及现有的专有解决方案。

<!-- English original
**Extensible**
-->

**宽度**

<!-- English original
Existing signals should be able to flow through OpenTelemetry’s protocol and tooling. Anyone should be able to adapt or tweak OpenTelemetry to meet their observability needs.
-->

现有的信号应该能够通过 OpenTelemetery 的协议和工具流出。任何人都应该能够适应或微调 OpenTeleometry 以满足他们的可观测性需要。

<!-- English original
**Correlatable**
-->

**可更正**

<!-- English original
Signals that were traditionally fragmented (traces, time series, logs, etc.) should be easily joined to provide new insights.
-->

传统上支离破碎的信号（追踪、时间序列、日志等）应容易地加入，以提供新的见解。

<!-- English original
**Universal**
-->

**通用**

<!-- English original
All systems need to be observable. OpenTelemetry must be able to scale up and out (or down) to support these systems.
-->

所有系统都需要被观察。OpenTeleometry 必须能够扩大（或缩小）这些系统的支持范围。

<!-- English original
**Loosely coupled**
-->

**松绑**

<!-- English original
Users can pick which components of OpenTelemetry they need; they aren’t locked in to using all of it.
-->

用户可以选择他们需要的“开路测量”组件；

<!-- English original
Today, OpenTelemetry offers <a id="ref-obsrv_otel_comp"></a><a id="ref-otel_comp"></a>four primary components to support telemetry ingestion ([Figure 9-2](#ref-ch09_fig02)): the OpenTelemetry Protocol (OTLP), the OpenTelemetry Collector, the OpenTelemetry APIs, and a set of out-of-the-box instrumentation for major open source components.
-->

如今，OpenTeleometry 提供了<a id="ref-obsrv_otel_comp"></a> <a id="ref-otel_comp"></a>四个主要组件来支持遥测摄入（[图 9-2](#ref-ch09_fig02)）：OpenTelemeterm Protocol（OTLP），OpenTeeleometter 收集器，OpenTeremetery API，以及一套主要开源组件的外置仪器。

<!-- English original
<a id="ref-ch09_fig02"></a>
![Diagram showing OpenTelemetry components: My Application with Instrumentation and API connects to OpenTelemetry Collector, leading to Observability Storage, with a reference to OpenTelemetry Protocol.](assets/sre2_0902.png)
-->

<a id="ref-ch09_fig02"></a>
![显示 OpenTeleometer 组件的图表：我与仪器的应用和 API 连接到 OpenTelemeter 收集器，导致 可观测性 存储，参考 OpenTelemerter 协议。](assets/sre2_0902.png)

<!-- English original
**Figure 9-2. The primary components of OpenTelemetry**
-->

**图 9-2. 开阔遥测的主要组件**

<!-- English original
OLTP supports<a id="ref-id1689"></a><a id="ref-id1690"></a> the open exchange of data between formats. Most major observability vendors and Google Cloud support this protocol for observability data exchange. This exchange is augmented by the OpenTelemetry Collector, a component that is able to create pipelines of observability signals. The Collector acts as a Swiss Army knife for observability, allowing you to interact with existing observability signals like logfiles and Prometheus metrics and convert them into OLTP. You can even write your own conversions. These elements provide the core foundation of OpenTelemetry ingestion. These two components alone provide value in decoupling the source of signals from their destinations.
-->

OLTP 支持<a id="ref-id1689"></a> <a id="ref-id1690"></a>格式间开放数据交换。大多数主要可观测性供应商和 Google Cloud 支持可观测性数据交换的这个协议。这种交换被 OpenTelemetery Collectioner 所增强，这个组件能够创建可观测性信号的管道。收集器作为瑞士陆军的刀可观测性，允许您与现有的可观测性信号进行交互，如日志文件与普罗米修斯度量衡，并转换成 OLTP。你甚至可以写自己的转换。这些元素为 OpenTeleometter 摄入提供了核心基础。仅这两个组成部分就为从目的地分离信号源提供了价值。

<!-- English original
This baseline can be expanded with OpenTelemetry APIs and instrumentation components. They are designed to be included as dependencies when developing applications or, in the case of zero-code instrumentation, to augment existing binaries with correlatable signals, following known conventions. With OpenTelemetry APIs, you can develop your own application and include open observability out of the box.
-->

这种基线可以与 OpenTeleometry API 和仪器组件进行扩展。设计这些功能是为了在开发应用时作为依赖性列入，或者在零码仪器的情况下，按照已知的公约，用可腐蚀信号增强现有的二进制。有了 OpenTelemetery API，可以开发自己的应用程序，并在框外包含打开的可观测性。

<!-- English original
But why would you use <a id="ref-obsrv_otel_ben"></a><a id="ref-otel_ben"></a>OpenTelemetry APIs and instrumentation instead of existing solutions? OpenTelemetry enables correlation of signals across contexts and provides three levels of correlation:
-->

但为什么你会使用<a id="ref-obsrv_otel_ben"></a><a id="ref-otel_ben"></a> OpenTelemetery API 和仪器化而不是现有的解决方案？OpenTeleometry 使各种上下文的信号具有相关性，并提供三个层次的关联性：

<!-- English original
**Runtime**
-->

**运行时间**

<!-- English original
Understanding where signals originate in infrastructure
-->

了解信号来自基础设施的地方

<!-- English original
**Causal**
-->

**因果关系**

<!-- English original
Tracing IDs through signals and events
-->

IDs 通过信号和事件追踪

<!-- English original
**Source**
-->

**来源**

<!-- English original
Understanding where signals originate in code
-->

了解信号来源于代码

<!-- English original
Runtime correlation is provided through OpenTelemetry’s concept of a *resource*. All signals are required to attach to a resource (i.e., the origin of the data). As a result, all signals produced from an API or instrumentation will share a common set of resource attributes (key-value pairs) that can be used to slice and dice data based on this origin.
-->

运行时关联是通过 OpenTeleometter 的 a 概念*资源*提供的。所有信号都必须附加在资源上（即数据的来源）。因此，所有从一个 API 或仪器生成的信号将共享一组共同的资源属性（键值对），可以用来根据这个来源切片和骰子数据。

<!-- English original
Causal correlation is enabled through OpenTelemetry’s context propagation. Trace IDs are attached to logs and time-series metrics, and key-value string labels can also be propagated through the concept of distributed [*baggage*](https://oreil.ly/XmXoG). We use baggage and context to attach labels to time series and events across contexts, like tracking CPU usage per request on an HTTP server, or understanding how an experiment impacts latency.
-->

原因关联通过 OpenTelemeter 的上下文传播实现。Trace IDs 被附加在日志和时间序列的度量衡上，键值字符串标签也可以通过分布的概念[*行李*](https://oreil.ly/XmXoG)来传播。我们使用行李和上下文来附加标签到时间序列和跨上下文的事件，比如跟踪 CPU 在 HTTP 服务器上每个请求的使用，或者理解实验如何影响延迟。

<!-- English original
Source correlation, at least in today’s OpenTelemetry, is mostly done through attaching stack traces and recording the name of libraries or instrumentation code via a concept called an [instrumentation scope](https://oreil.ly/EXIla). We still mostly leverage stack traces to drive correlation between an error and source code as <a id="ref-id1691"></a><a id="ref-id1692"></a>quickly as possible.
-->

源代码关联，至少在今天的 OpenTelemetery 中，大多通过附加堆栈痕迹和通过一个名为[仪器范围](https://oreil.ly/EXIla)的概念记录库或仪器编码的名称来实现。我们仍然大多利用堆栈痕迹来驱动一个错误和源代码之间的关联，作为<a id="ref-id1691"></a><a id="ref-id1692"></a> 尽快。

<!-- English original
<a id="sec-16"></a>
-->

<a id="sec-16"></a>

<!-- English original
### Case Study: Waze Telemetry over Time
-->

### 案例研究：Waze 遥测的演进

<!-- English original
Since its founding in 2008, Waze, <a id="ref-id1693"></a><a id="ref-id1694"></a>the popular driving navigation app, has gone through many iterations of server-side telemetry systems. Early on, Waze engineers wrote an in-house telemetry library for exporting telemetry to the cloud. Later, the OpenCensus library<sup><a id="ref-id1695-marker"></a>[5](#ref-id1695)</sup> made its way into the app, first through third-party libraries like gRPC, and then through Waze engineers eager to adapt it for their application code. Waze is currently shifting its time series to OpenTelemetry, which is now commonly viewed as the modern industry standard. This transition is projected to take more than a year.
-->

自 2008 年创立以来，Waze，<a id="ref-id1693"></a><a id="ref-id1694"></a> 流行的驱动导航应用，经历了服务器侧式遥测系统的许多迭代。早年，瓦兹工程师写了内部遥测图书馆，用于向云出口遥测。后来，OpenCensus 图书馆<sup><a id="ref-id1695-marker"></a>[5](#ref-id1695)</sup>进入了应用，首先通过 gRPC 等第三方图书馆，然后通过 Waze 工程师热切地希望将其用于应用代码。瓦泽目前正在将其时间序列 转向 OpenTeleometry，现在通常认为它属于现代工业标准。预计这一过渡需要一年多的时间。

<!-- English original
Each new phase was driven by changes in scalability needs, app maturity, and the availability of new solutions in the cloud computing space. With each phase, there was excitement about the possibilities of new observability features but also inertia to remain on the old system, since telemetry migrations are tedious and risky. There were also extended periods where Waze had multiple overlapping telemetry systems in use, creating confusion for developers. A recurring question was how conservatively to proceed: whether to avoid breaking alerts and dashboards at all costs, or to move quickly to shorten the pain of the migration period. With migrations of this complexity, the toil cost is extremely high. However, the payoff, once realized, was that developers unlocked more powerful observability features and reduced their maintenance costs appreciably.
-->

每个新阶段都受到云计算空间的可扩展性需求，应用成熟度以及可用性新解决方案的变化的驱动。在每个阶段，人们都对新可观测性特征的可能性感到兴奋，但也对旧系统保持惰性感到不快，因为遥测迁移是乏味的，而且风险很大。瓦泽在使用中还存在多个重叠的遥测系统，这给开发者造成了混乱，也存在较长的时间。一个反复出现的问题是，如何以保守的方式继续：是不惜一切代价避免打破告警和仪表板，还是迅速行动以缩短迁移期的痛苦。由于这种复杂的迁移，琐务成本极高。然而，一旦意识到了这种回报，开发商解锁了更强大的可观测性功能，并显著降低了他们的维护成本。

<!-- English original
These challenges underscore the importance of choosing the correct solution for the long term. If your app is at a point where observability matters a great deal, the choice of an observability product should be treated as a 10-year decision that is not easily reversible. Telemetry migrations are long and difficult; not only is it critical to make a sound technical decision, but you must also get buy-in from your team to coordinate <a id="ref-id1696"></a>and effectively execute on such a large effort.
-->

这些挑战突出表明，必须长期选择正确的解决办法。如果您的应用处于可观测性大有关系的时刻，那么选择可观测性产品应该被视作一个 10 年的决定，而这个决定是不容易逆转的。遥测迁移是漫长而困难的；不仅作出合理的技术决定至关重要，你还必须从你的团队得到接受，以协调<a id="ref-id1696"></a>，并有效地执行如此巨大的努力。

<!-- English original
<a id="sec-17"></a>
-->

<a id="sec-17"></a>

<!-- English original
### Present Challenges and the Future
-->

### 当前挑战与未来方向

<!-- English original
The adoption of open<a id="ref-id1697"></a> standards is just one consideration when selecting observability applications. Changing backends while maintaining the same observability agents sounds easier than it is. For example, each platform, even when ingesting OpenTelemetry, still functions differently, which means that when considering a new backend one has to rearchitect solutions and create entire efforts to migrate assets such as dashboards and alerts in painful, time-consuming, and expensive projects. However, even with these roadblocks and toil, the investment in observability platforms is so important that it is worth the effort. A good observability platform can enable faster TTD and TTR, which in turn saves real money and thus can significantly benefit an organization’s bottom line.
-->

采用开放<a id="ref-id1697"></a>标准只是选择可观测性应用程序时的一个考虑。在保持相同可观测性代理的同时更改后端听起来比它容易。例如，每个平台，即使摄入 OpenTelemetery，仍然功能不同，这意味着在考虑一个新的后端时，必须重新配置解决方案，并创造全部努力，在痛苦，耗时，昂贵的项目中迁移诸如仪表板和告警等资产。然而，即使有了这些路障和琐务，对可观测性平台的投资也非常重要，值得付出努力。一个好的可观测性平台可以更快地 TTD 和 TTR，这反过来又可以节省真正的资金，从而可以大大有利于一个组织的底线。

<!-- English original
Given the rapidly growing interest in OpenTelemetry ([one of the top CNCF projects in 2025](https://oreil.ly/88l2-), alongside Kubernetes) we anticipate continued rapid evolution in observability. We expect the changes will facilitate easier integration, offer more options and flexibility, and enable faster migrations to platforms that provide significant customization as well as cost-effective, out-of-the-box solutions. These advancements will also enable the storage and analysis of ever-increasing amounts of data.
-->

鉴于对 OpenTeleometry 的兴趣迅速增加（[2025 年的顶尖项目之一 CNCF](https://oreil.ly/88l2-)，与 Kubernetes 并列），我们预计可观测性将会持续快速演变。我们期望这些变化将便利更方便的融合，提供更多的选择和灵活性，并能够更快地向提供重大定制以及成本效益高的箱外解决方案的平台迁移。这些进展还将有助于储存和分析不断增加的数据。

<!-- English original
<a id="sec-18"></a>
-->

<a id="sec-18"></a>

<!-- English original
### The Opportunity of eBPF with Observability
-->

### eBPF 为可观测性带来的机会

<!-- English original
[Extended Berkeley Packet Filters (eBPF)](https://ebpf.io) is a technology originally <a id="ref-id1698"></a><a id="ref-id1699"></a><a id="ref-id1700"></a>designed to provide custom programs to the Linux kernel for the purpose of networking. It has since been extended to support a diverse set of uses, including observability. For observability, eBPF provides the hooks needed to observe an application’s internals by leveraging both its interactions with the operating system and the symbols present in its binary. For example, rather than relying on specialized configuration of a MySQL database to enable observability agents to collect and ingest signals, eBPF can attach to the local operating system kernel and collect similar metrics *without changing the application or requiring specialized configuration*.
-->

[扩展伯克利包过滤器（ eBPF）](https://ebpf.io)是一种技术，最初<a id="ref-id1698"></a> <a id="ref-id1699"></a> <a id="ref-id1700"></a> 旨在为 Linux 内核提供自定义程序，以进行网络化。此后，它被扩展至支持一系列不同的用途，包括可观测性。对于可观测性，eBPF 通过杠杆作用于操作系统及其二进制中的符号，提供了观测应用程序内部所需的钩子。例如，eBPF 不依靠一个 MySQL 数据库的专门配置来使可观测性代理能够收集和摄取信号，而是可以附加到本地操作系统内核中，并收集类似的度量衡*无需更改应用程序或需要专门配置*。

<!-- English original
Today, eBPF has shown value in the following observability spaces:

- Extracting logs without needing disk access (projects like Groundcover and Traceable)
- Profiling applications (e.g., Parca, OpenTelemetry profiling)
- Calculating network metrics (e.g., Cilium/Hubble, Grafana Beyla)
- Distributed tracing (e.g., Odigos, DeepFlow)
- Cost attribution via request-level tracing (e.g., Attrib.io)
-->

今天，eBPF 在以下可观测性个空格中显示出了价值：。

- 提取日志，无需磁盘访问（诸如地面覆盖和可追踪项目）
- 剖析应用（如 Parca，OpenTeleometry 剖析）
- 计算网络计量（如 Cilium/Hubble、Grafana Beyla）
- 分布式追踪（例如 Odigos，DeepFlow）
- 通过请求一级的追踪确定成本归属（例如，Attrib.io）

<!-- English original
The most exciting aspect of eBPF-based observability is the possibility of safely observing systems without needing to add instrumentation or configuration to those systems ahead of time. However, make sure to thoroughly compare eBPF observability capabilities with any existing instrumentation before making an adoption decision. There is often a trade-off between the performance and ease of integration offered by eBPF and the flexibility and deep insights provided by existing solutions. Additionally, advanced features such as distributed tracing may require special security permissions, and any eBPF-based collection requires kernel-level permissions to register its hooks.
-->

基于 eBPF 的最为令人兴奋的方面可观测性是有可能安全地观察系统而无需提前在这些系统上添加仪器或配置。然而，在作出收养决定之前，确保将 eBPF 可观测性能力与任何现有的仪器进行彻底的比较。电子企业伙伴关系所提供的一体化业绩和方便与现有解决办法提供的灵活性和深刻见解之间往往有权衡。此外，分布式追踪等先进特性可能需要特殊的安全许可，任何基于 eBPF 的收藏都需要内核级权限才能注册其钩子。

<!-- English original
<a id="sec-19"></a>
-->

<a id="sec-19"></a>

<!-- English original
### The Observability of AI Systems
-->

### AI 系统的可观测性

<!-- English original
It’s hard to <a id="ref-id1701"></a><a id="ref-id1702"></a>predict how the field of AI, in the broadest sense, will evolve over the next few years—or even months. To say things are changing rapidly would be an understatement, but there is a clear, consistent request for more visibility into what AI models and agents are doing. Most current observability platforms don’t cover this need sufficiently. This is why the OpenTelemetry community is organizing itself to solve the problems of AI agent observability, which include properly observing multimodal payloads and the behavior of new protocols like MCP and A2A (see [Chapter 20](20-How-SRE-Supports-AI.md#ref-ch20)).
-->

<a id="ref-id1701"></a> <a id="ref-id1702"></a>很难预测 AI 的领域在最广义上在未来几年甚至几个月内会如何演变。说事情正在迅速变化，将是一个小说，但有一个明确，一致的要求，要让更多的人能够见识到 AI 模型和智能体正在做的事情。多数现有可观测性平台不足以满足这一需求。这就是为什么 OpenTeleometry 社区正在组织起来解决 AI 智能体可观测性的问题，其中包括适当观测多式联运有效载荷和诸如 MCP 和 A2A（见[第 20 章](20-how-sre-supports-ai.md#ref-ch20)）等新协议的行为。

<!-- English original
While traditional traces can answer the question “What was the AI agent prompted for and what was the response?” more information is needed to understand the quality of the provided response. We recommend that you pay close attention to this space as it evolves, as we are likely to see fast and exciting developments across the industry.
-->

虽然传统的痕迹可以回答“AI 智能体是什么动机和反应是什么？” 的问题，但需要更多信息来了解所提供答复的质量。我们建议大家密切关注这个空间的演变，因为我们有可能看到整个行业迅速和令人兴奋的发展。

<!-- English original
<a id="ref-ch09_client_side_telemetry"></a>
-->

<a id="ref-ch09_client_side_telemetry"></a>

<!-- English original
<a id="sec-20"></a>
-->

<a id="sec-20"></a>

<!-- English original
## Client-Side Telemetry
-->

## 客户端遥测

<!-- English original
Client monitoring<a id="ref-cstel"></a> focuses on unpredictable user interactions, unlike service monitoring, which typically concentrates on API requests and the health of containers or binaries. Instrumenting telemetry to capture client-side signals therefore requires new ways to model and instrument critical user activities and system diagnostic data. Event logging is the most common method for capturing user activity, encompassing rendering events such as component and page loads, as well as user engagement through clicks, swipes, and gestures.
-->

客户端监控<a id="ref-cstel"></a> 专注于不可预测的用户互动，不同于服务监控，服务监控通常集中于 API 请求和容器或二进制的健康。因此，为获取客户端信号而进行远程测量，需要采用新的方法，对关键的用户活动和系统诊断数据进行模型化和仪器化。事件记录是捕捉用户活动的最常用方法，包括组件和页面负荷等渲染事件，以及通过点击，刷新，手势等用户参与。

<!-- English original
These foundational elements allow for modeling the health of critical features. For instance, if a user clicks on widget “foo,” it’s expected that widget “bar” will be displayed with content from the corresponding API call. Observing engagement with “foo” without a corresponding display of “bar” provides a crucial indicator of a problem with client functionality.
-->

这些基本因素可以模拟关键特征的健康。例如，如果用户点击部件“ foo ” ，则预计部件“ 栏” 将会显示相应 API 呼叫的内容。观察“foo”的操作，而不显示“bar”，是客户功能问题的关键指标。

<!-- English original
Beyond user activity, client-side telemetry must also capture vital system health signals. These include metrics such as rendering latency, startup time, and battery usage, all of which track the application’s overall health. The combination of user activity data and system health signals empowers operators to detect and debug issues that are not apparent with traditional server-side instrumentation.
-->

除了用户活动外，客户端遥测还必须捕捉重要的系统健康信号。包括渲染延迟、启动时间和电池使用等衡量标准，所有这些都跟踪应用的整体健康状况。用户活动数据和系统健康信号的结合，使操作者能够检测和调试传统服务器侧仪表不明显的问题。

<!-- English original
This section examines how client <a id="ref-id1703"></a>telemetry enhances reliability.

> **Tip**
>
> The same signals indicating error dialog frequency and page load success also prove useful for product analytics. While these product-focused applications fall outside this discussion’s scope, they supplement reliability instrumentation by revealing user engagement with a product and how that engagement evolves, potentially in response to reliability improvements or degradations.
-->

本节审查客户端<a id="ref-id1703"></a>遥测如何增强可靠性。

> **提示**
>
> 显示错误对话框频率和页面装载成功的信号也证明对产品分析有用。虽然这些以产品为重点的应用不属于这一讨论的范围，但它们通过揭示用户与某一产品的接触以及这种接触如何演变，从而补充可靠性仪器，这有可能是针对可靠性的改进或退化。

<!-- English original
<a id="sec-21"></a>
-->

<a id="sec-21"></a>

<!-- English original
### Why Client Monitoring
-->

### 为什么要监控客户端

<!-- English original
While essential for diagnosing<a id="ref-cstel_adv"></a> internal issues, backend monitoring provides an incomplete picture of a service’s reliability as experienced by the user.
-->

虽然对诊断<a id="ref-cstel_adv"></a>内部问题至关重要，但后端监控却不完全反映用户所经历的服务可靠性。

<!-- English original
Client monitoring provides the crucial end-to-end user perspective. It captures factors beyond the direct visibility of your backend systems, such as network conditions, client-side processing, and rendering latency.
-->

客户监控提供了关键的端到端用户视角。它捕捉到超出你后端系统直接可见度的因素，如网络条件，客户端处理，以及渲染延迟。

<!-- English original
This end-to-end perspective provides several critical advantages. Notably, it:
-->

这种端到端视角提供了几个关键优势。值得注意的是：

<!-- English original
**Reveals hidden errors**
-->

**隐藏错误**

<!-- English original
Client monitoring uncovers a class of user-facing failures that are invisible from the backend. Your servers might appear perfectly healthy, while users are experiencing critical issues such as:

- Load balancer or DNS problems
- Expired SSL certificates
- Failures masked by retries (where an operation requires multiple attempts from the user)
- API protocol mismatches, leading to client-side data parsing errors or incorrect content rendering
- Mobile application crashes
-->

客户端监控发现一类从后端看不见的用户端故障。您的服务器可能看起来很健康，而用户正面临如下关键问题：

- 负载均衡 或 DNS 个问题
- 过期 SSL 证书
- 被重试掩盖的失败（ 当操作需要用户多次尝试时）
- API 协议不匹配，导致客户端数据解析错误或内容渲染错误
- 移动应用程序崩溃

<!-- English original
**Measures true user-perceived latency**
-->

**真实用户体验的措施 延迟**

<!-- English original
Client monitoring captures the complete user wait time, including network delays, client-side processing, and the effect of any retries.
-->

客户端监控会捕捉到完整的用户等待时间，包括网络延迟，客户端处理，以及任何复试的效果。

<!-- English original
**Enables safe releases**
-->

**启用安全释放**

<!-- English original
Client monitoring provides direct visibility into the user impact of any change (backend, client, or infrastructure), allowing for immediate validation and early detection of issues.
-->

客户监控可直接发现任何变化（后端、客户端或基础设施）对用户的影响，从而能够立即验证和及早发现问题。

<!-- English original
An example of client monitoring for YouTube came when teams decided to instrument the reliability of video uploads. The traditional server-side metrics consistently reported high API availability, but this view did not align with customer reports and user research. When the teams moved instrumentation from the API layer to the client devices, they discovered an experience that was<a id="ref-id1704"></a> noticeably worse and in need of investment.
-->

YouTube 的客户端监控的一个例子是，各团队决定对视频上传的可靠性进行仪器检测。传统的服务器侧度量衡一直报告很高 API 可用性，但这种观点与客户报告和用户研究不相符。当团队将仪器从 API 层移动到客户端设备时，他们发现了一种<a id="ref-id1704"></a>明显糟糕，需要投资的经验。

<!-- English original
<a id="ref-ch09_implementation"></a>
-->

<a id="ref-ch09_implementation"></a>

<!-- English original
<a id="sec-22"></a>
-->

<a id="sec-22"></a>

<!-- English original
### Implementation
-->

### 实现方式

<!-- English original
The anecdote on YouTube <a id="ref-id1705"></a>uploads in the previous section demonstrates how client monitoring can quickly shift a team’s mindset from “Everything is great” to “What else is broken?” With client monitoring, the remote applications are likely not under your organization’s direct control. Collecting and analyzing data from these applications requires an approach with expanded horizons, with a focus on the holistic user experience.

> **Collection of Client Telemetry Should Prioritize the User’s Overall Experience**
>
> Collecting *server* telemetry is *transparent* to the user experience. However, it can, in some circumstances, take *significant* compute and memory to produce, transmit, and process the telemetry data on a *client* device. Thus, the act of collecting client telemetry can impact the user experience:
>
> - Users like their *battery*-powered devices to continue working for long periods of time without recharging.
> - *Network* connectivity may be present or limited, and users will not want their actively used applications to have to queue behind telemetry traffic.
> - Users are not likely to care about how well an app that they use once a month works if that app is blocking them from capturing a video on the spur of the moment because there is no *storage* space left on their device.
> - The transmission of telemetry data should be consistent with governing *terms of service*.
>
> With the user experience in mind, how can we get the observability that we need to know the service is working well from the users’ perspective without causing them undue annoyance?
-->

YouTube 上的传闻<a id="ref-id1705"></a>上传的上传显示客户监控如何能迅速将团队的心态从“万事皆美”转变为“打破什么？ ”随着客户监控，远程应用程序可能不在你的组织的直接控制之下。收集和分析这些应用程序的数据需要一种扩大视野的方法，重点是整体用户体验。

> **收集客户远程测量应优先考虑用户的总体经验**
>
> 收集*服务器*遥测是*透明*用户体验。然而，在某些情况下，它可以通过*显著*计算和内存来生成，传输，并处理一个*客户端*设备上的遥测数据。因此，收集客户端遥测可以影响用户体验：
>
> - 用户喜欢他们的*电池* - 动力设备，可以长时间地继续工作而不充电。
> - *网络* 连接可能存在或有限，用户不会希望其积极使用的应用程序不得不排在遥测流量之后。
> - 用户不太可能关心他们每月使用一次的应用程序是否有效，如果该应用程序阻止他们拍摄瞬间画面，因为设备上没有*存储* 空格。
> - 遥测数据的传输应符合治理*服务条件*。
>
> 以用户的经验为念，我们如何才能让需要知道可观测性的服务从用户的角度上运作良好，而不会引起他们不必要的恼怒？

<!-- English original
<a id="sec-23"></a>
-->

<a id="sec-23"></a>

<!-- English original
### Client Telemetry Architecture Overview
-->

### 客户端遥测架构概览

<!-- English original
Collecting telemetry <a id="ref-id1707"></a>from devices that are remote from your production network relies on a combination of server-side collection and a public API service, as shown in [Figure 9-3](#ref-ch09_fig03).
-->

从远离你生产网络的设备中收集遥测<a id="ref-id1707"></a>依赖于服务器侧集和公共 API 服务的组合，如[图 9-3](#ref-ch09_fig03)所示。

<!-- English original
<a id="ref-ch09_fig03"></a>
![Diagram illustrating client-side telemetry collection, showing a client device with application instrumentation and uploader communicating via the internet to a public endpoint, then to a telemetry collector service, and finally to observability storage.](assets/sre2_0903.png)
-->

<a id="ref-ch09_fig03"></a>
![图表说明客户端-侧遥测收藏，显示一个客户端设备，并带有应用仪器和上传器通过互联网向公共端点通信，然后到一个遥测收藏服务，最后到可观测性存储。](assets/sre2_0903.png)

<!-- English original
**Figure 9-3. Collecting client-side telemetry**
-->

**图 9-3. 收集客户端遥测数据**

<!-- English original
The client application is instrumented to collect telemetry records that form your signals. The instrumentation library includes an uploader to transmit those records via a public network to a public endpoint for the telemetry collector service. The telemetry collector service can process the records, potentially translating them to new data models, and forward the results to your observability storage systems as needed.
-->

客户端应用程序是收集形成您信号的遥测记录的仪器。仪器库包括一个上传器，通过公共网络将这些记录传送到一个公共终点，供遥测采集器服务使用。遥测采集服务可以处理记录，有可能将其翻译为新的数据模型，并将结果根据需要转发给您的可观测性存储系统。

<!-- English original
<a id="sec-24"></a>
-->

<a id="sec-24"></a>

<!-- English original
#### Device considerations
-->

#### 设备方面的考虑

<!-- English original
The client device <a id="ref-cstel_arch_dev"></a><a id="ref-dev_clntel"></a>can take different forms, each presenting a slightly different set of constraints on a client-side monitoring system that will inform your overall observability system design choices. For example, handheld devices such as mobile phones travel. They may not always have a connection to an unmetered network. They might move in and out of cellular coverage or have all network interfaces turned off entirely. Keeping a cellular or WiFi radio on draws power when that device might not be plugged in. A vehicle may have a sometimes-available cellular network but a constant power source. A kiosk might have both a constant power source and an always-present network. Perhaps your user is accessing your main service via a web page within a browser (on either a mobile device or a desktop with constant power and internet connectivity); while most browsers have APIs to provide durable storage, the increased time to download the code to utilize the storage with each page load may be noticeable to the user. Each type of client presents different challenges, and mitigating those challenges adds complexity to both the instrumentation library and the telemetry collector service.
-->

客户端设备<a id="ref-cstel_arch_dev"></a><a id="ref-dev_clntel"></a>可以采取不同的形式，每个设备在客户端监控系统上呈现出一套略有不同的限制，将告知您总体的可观测性系统设计选择。例如，手机等手持设备会出行。它们可能并不总是与未达到标准的网络有联系。他们可能进出手机覆盖区，或者所有的网络接口全部关闭。保持一个蜂窝或无线无线电在设备可能无法插上时的抽动功率。车辆可能有一个有时可以利用的蜂窝网络，但有一个恒定的电源。亭子可能既拥有恒定的电源，又拥有始终存在的网络。也许您的用户正在通过浏览器内的网页（在移动设备上或具有恒定电源和互联网连接的桌面上）访问您的主要服务；虽然大多数浏览器 API 提供耐久的存储，但用户可能注意到增加下载代码的时间，以便利用每个页面负荷的存储。每种客户都提出了不同的挑战，减轻这些挑战使仪器库和遥测收藏服务更加复杂。

<!-- English original
Monitoring <a id="ref-id1708"></a><a id="ref-id1709"></a>mobile devices, which often rely on intermittent or cellular networks, presents a unique set of challenges. It requires a strategy for buffering data on the device itself, leading to a cascade of design trade-offs:
-->

<a id="ref-id1708"></a> <a id="ref-id1709"></a> 移动设备经常依赖于间歇性或蜂窝网络，这带来了一套独特的挑战。它要求有一个缓冲设备本身数据的战略，从而导致一系列的设计权衡：

<!-- English original
**Buffering for batch uploads**
-->

**批量上传的缓冲**

<!-- English original
To save battery and handle unreliable connections, data is buffered and sent in batches. This setup improves reliability but introduces data latency and a dependency on the device’s clock—which is outside the control of the instrumentation system—for accurate timestamps. Analysis pipelines and incident investigation often rely on these timestamps and need to handle potential skew.
-->

为了节省电池和处理不可靠的连接，数据被缓冲并分批发送。这种设置提高了可靠性，但引入了数据延迟，并且依赖于仪器系统控制之外的设备的时钟，以便准确的加时标。分析管道和事件调查往往依靠这些时间戳，需要处理潜在的 skew。

<!-- English original
**On-device storage impact**
-->

**设备存储撞击**

<!-- English original
The buffer requires storage, which adds to application resource usage.
-->

缓冲需要存储，这增加了应用程序的资源使用。

<!-- English original
**Quotas and inevitable data loss**
-->

**配额和不可避免的数据损失**

<!-- English original
A storage quota is essential to ensure efficient and responsible resource usage. However, when the quota is reached, some data must be dropped.
-->

储存配额对于确保有效和负责任地使用资源至关重要。然而，在达到配额时，必须放弃一些数据。

<!-- English original
**Analysis bias from dropping data**
-->

**数据下降造成的分析偏差**

<!-- English original
The chosen strategy for dropping records can obscure an incident trigger if the oldest records are dropped, or bias analysis away from current events if the newest records are dropped.
-->

如果丢弃最古老的记录，则放弃记录的选定策略可能掩盖事件触发因素，如果丢弃最新记录，则放弃对当前事件的偏差分析。

<!-- English original
**Monitoring data loss**
-->

**监控数据损失**

<!-- English original
Because data loss is an expected outcome, consider having the client telemetry libraries and uploader report counts of records they ingest and upload to establish confidence “error bars” in the final analysis. Including counts of records that the client-side subsystem knows it drops, along with the reasons, will aid in understanding data loss. When combined with the ingested and uploaded counts, the dropped-for-a-reason counts help identify when data is being lost for unexpected reasons.

> **Tip**
>
> Loss of telemetry records is inevitable. Building methods to quantify the loss makes the metrics more useful during analysis, as well as providing actionable signals on the health of the telemetry system.
-->

由于数据丢失是预期的结果，考虑让客户端远程测量图书馆和上传者报告他们摄入和上传的记录的清点，以便在最后分析中建立信心“错误条”。包括客户端子系统知道其下降的数项记录，以及原因，将有助于理解数据损失。当与摄入和上传的计数相结合时，投放的计数有助于确定何时因意外原因丢失数据。

> **提示**
>
> 遥测记录的丢失是不可避免的。建造量化损失的方法使衡量标准在分析过程中更加有用，并且能够提供遥测系统健康的可操作信号。

<!-- English original
Races can occur in the response direction. The Telemetry Collector could have just completed submitting the telemetry data to all observability storage locations and be composing a success response when the client device loses network connectivity, preventing it from receiving the response. If the connection times out, the client is likely to upload the records again, potentially leading to duplicates. Enforcing idempotency at the record level is likely to increase in complexity and compute cost the larger the system grows.
-->

种族可以发生在反应方向。遥测采集器可能刚刚完成将遥测数据提交到所有可观测性存储位置，并在客户端设备失去网络连接时编组成功响应，使其无法接收响应。如果连接时间中断，客户端很可能再次上传记录，可能导致重复。在记录一级实行一能性，很可能会增加复杂性，并造成系统增长越大的费用。

<!-- English original
Each mitigation usually takes a step toward a more positive user experience, and often a half step backward by introducing a new negative consequence. Some improvements have little downside—for example, having the uploader take network availability into consideration before attempting uploads or retries. This has greatly reduced telemetry record loss at Google, with little negative impact on users’ devices.

> **Note**
>
> Collecting client telemetry is an optimization problem of providing users with a better overall experience with as little negative impact as possible.
-->

每一种缓解措施通常都朝着更积极的用户体验迈出一步，往往通过引入新的负面后果而倒退半步。有些改进几乎没有缺点——例如，让上传者在尝试上传或重试之前考虑网络可用性。这大大降低了 Google 的遥测记录损失，对用户设备几乎没有负面影响。

> **注意**
>
> 收集客户端遥测是一个优化问题，为用户提供更好的总体经验，尽可能少产生消极影响。

<!-- English original
Improvements made to the client instrumentation library and uploader can negatively impact the telemetry collector service and analysis pipelines. For example, batching can cause significant delays in event delivery to the analysis system. If a device loses connectivity or powers off, events generated seconds apart might arrive hours apart at the telemetry collector service. This delay can push events into later analysis windows, potentially requiring client telemetry pipelines to run much later than server telemetry.
-->

改进客户端仪器库和上传器可能对遥测采集器服务和分析管道产生不利影响。例如，分批处理可能会造成向分析系统交付的意外情况的重大延误。如果一个设备失去连接或断电，那么，间隔几秒钟的事件可能会在遥测采集服务处到达间隔几小时的时间。这种延迟可以将事件推向后来的分析窗口，可能要求客户端遥测管道运行的时间远晚于服务器遥测。

<!-- English original
While web pages running in a browser may have access to durable storage through browser APIs, app owners might decide not to leverage them as the capability requires extra code and results in a larger library, which takes longer to download and increases page rendering latency. Removing durable storage limits the ability to buffer events and to upload them (including retries) to the lifetime of the displayed page, so such clients need to upload at a higher frequency. More requests to the telemetry collector service drive up request overhead in terms of compute and memory resources. Requests from clients with a lesser guarantee of repeating the request need a higher priority in the telemetry collector service, increasing its complexity. This consideration isn’t limited to browser-encapsulated web pages—command-line utilities often run for short durations with an unknown interval until their next invocation, encouraging deferring upload to the last operation before their termination.
-->

虽然浏览器运行的网页可能可以通过浏览器访问持久存储 API，但应用程序所有者可能会决定不利用它们，因为能力需要额外的代码，结果会形成更大的库，这需要更长的时间来下载，并增加页面渲染延迟。删除持久存储限制了缓冲事件的能力，以及将其上传（包括回覆）到显示页面的寿命，因此这样的客户端需要更高频率的上传。向遥测采集服务提出的更多请求在计算和内存资源方面将请求费推高。客户提出的重复请求的保证程度较低，因此，在遥测采集服务中需要给予更高的优先性，使其更加复杂。此举并不限于浏览器封装的网页，命令线公用事业通常运行时间短，间隔时间不明，

<!-- English original
Referring back to the high-availability versus analytics telemetry distinction, client telemetry has the potential to bridge the two if the number of devices in a population is large enough. Although there might be buffers and randomized staggered uploads, with large numbers, there are likely to be enough of these devices that are nearing their upload interval that failure signals arrive in sufficient quantity to allow real-time alerting. Separating alert telemetry into a separate tier of service in the uploader could potentially improve the freshness of these signals while minimizing the impact on the user experience. However, if an issue affects a small enough <a id="ref-id1711"></a>subset of devices, a different approach may be necessary.
-->

回到高-可用性与分析型遥测区分，如果一个群体中设备数量足够大，客户端遥测就有可能将两者相桥。虽然可能存在缓冲和随机错位上传，数量庞大，但这些设备中接近上传间隔的，故障信号到达的数量可能足够允许实时告警。将告警遥测分解为上传器中单独的一层服务，有可能改善这些信号的新鲜性，同时尽量减少对用户体验的影响。然而，如果一个问题影响到一个足够小的<a id="ref-id1711"></a>子集设备，则可能需要采用不同的方法。

<!-- English original
<a id="sec-25"></a>
-->

<a id="sec-25"></a>

<!-- English original
#### Privacy and security in client telemetry collection
-->

#### 客户端遥测数据采集中的隐私与安全

<!-- English original
The use of a public <a id="ref-id1712"></a><a id="ref-id1713"></a><a id="ref-id1714"></a>endpoint introduces considerations for a public API service. The endpoint is open to the world, including potential malicious actors, and so should have protections. The whole telemetry system could theoretically become a giant distributed denial-of-service (DDoS) cannon pointed at your Telemetry Collector (e.g., if stack traces are collected for crashes and the app has a zero-day bug that causes it to crashloop, globally, on thousands/millions/billions of devices). The system should have the ability to sample or drop slices of traffic as needed to prevent overload. Having sampling capabilities both at the Telemetry Collector Service and that propagate down to the client has proved useful at Google.
-->

使用公众<a id="ref-id1712"></a><a id="ref-id1713"></a><a id="ref-id1714"></a>端点，引入了公众 API 服务的考虑。终点向全世界开放，包括潜在的恶意行为者，因此应当提供保护。整个遥测系统理论上可能成为一个巨大的分布式拒绝服务（DDoS）炮台，瞄准你的遥测收集器（例如如果为撞机收集堆积痕迹，而该应用有一个零天的 bug，导致它在全球以千/百万/十亿个设备崩溃）。该系统应有能力根据需要抽取或减少交通量，以防止超载。遥测采集器服务局的取样能力以及向客户传播的取样能力证明在 Google 方面是有用的。

<!-- English original
Client telemetry has the potential to capture sensitive information, either directly through authentication to the Telemetry Collector (if authentication is employed) or inadvertently through records like stack traces. This collection needs to be planned for and proactively addressed in your approach to client-side monitoring. A later section of the chapter will explore privacy and security considerations more thoroughly.
-->

客户端遥测有可能直接通过对遥测采集器的认证（如果使用认证），或者无意中通过堆栈痕迹等记录获取敏感信息。收集工作需要计划，并在你对客户方监控的方法中主动处理。本章的后面一节将更彻底地探讨隐私和安全考虑。

<!-- English original
Our intentions for collecting telemetry are in the interests of the user, but client telemetry systems must adhere to the bounds defined by the application’s terms of service and other regulatory requirements that pertain to user-generated data.
-->

我们收集遥测的用意符合用户的利益，但客户遥测系统必须坚持应用服务条款和与用户生成的数据有关的其他管理要求所确定的界限。

<!-- English original
<a id="sec-26"></a>
-->

<a id="sec-26"></a>

<!-- English original
#### Scaling
-->

#### 扩展规模

<!-- English original
As the breadth<a id="ref-cstel_scl"></a><a id="ref-scl_clntel"></a> of telemetry increases and the population of devices and users that generate the telemetry expands, the client-side monitoring system benefits from extensibility.
-->

随着遥测的广度<a id="ref-cstel_scl"></a><a id="ref-scl_clntel"></a>增加，生成遥测的装置和用户的数量也增加，客户端监控系统从可扩展性中获益。

<!-- English original
<a id="sec-27"></a>
-->

<a id="sec-27"></a>

<!-- English original
##### Covering different aspects of an application
-->

##### 覆盖应用的不同方面

<!-- English original
As applications grow, telemetry will need to serve different functions (e.g., traces, milestones, latency, crashes). While a common object model is possible, specialization is often implemented. The instrumentation library and uploader must choose between a monolithic object model, parallel uploaders with distinct root objects, or a central uploader that decouples the API/wire protocol from the object model. Partitioning the object model reduces interdependencies but requires coordination. This decoupling improves observability without hindering engineering velocity.
-->

随着应用的不断增长，遥测需要服务于不同的功能（如痕迹，里程碑，延迟，崩溃）。虽然一个共同的对象模型是可能的，但往往会实施专业化。仪器库和上传器必须在单体对象模型，具有鲜明根对象的平行上传器，或者从对象模型中解开 API/线程的中央上传器之间选择。分割对象模型可以减少相互依存，但需要协调。这种脱钩改进可观测性，而不妨碍工程速度。

<!-- English original
<a id="sec-28"></a>
-->

<a id="sec-28"></a>

<!-- English original
##### Covering a user population
-->

##### 覆盖用户群体

<!-- English original
A telemetry collector service typically requires multiple processes and machines for reliability and throughput, especially as user populations grow. Buffering and batching in client telemetry can complicate real-time data extraction and increase costs. Depending on the implementation, batches might split user journeys, or parts of journeys could be lost or duplicated. Designing telemetry records to reduce inter-record dependencies can help but risks missing journeys that do not come to expected completion states.
-->

遥测采集器服务通常需要多种过程和机器才能保证可靠性和吞吐量，特别是在用户数量增加的情况下。客户端遥测的缓冲和分批可能会使实时数据提取复杂化，并增加成本。视实施情况而定，批次可能会分割用户行程，或者部分行程会丢失或重复。设计遥测记录以减少记录之间的依赖性，可能有所帮助，但有可能出现没有达到预期完成状态的缺失行程。

<!-- English original
Signals requiring quick action are usually less interdependent, allowing slower analysis pipelines for stateful processing of the more interdependent records. While most devices upload telemetry regularly, neglecting outliers or requiring stateful processing at the collector can lead to an expensive and low-quality telemetry system.
-->

需要快速行动的信号通常不太相互依存，因此可以使分析程序更慢，以便能对更加相互依存的记录进行状态化处理。虽然大多数设备经常上传遥测，但忽略了外部电源或需要在采集器上进行状态化处理，可能导致一个昂贵且质量低的遥测系统。

<!-- English original
Quantifying log loss becomes harder and more expensive as the Telemetry Collector service scales across processes or locations.
-->

随着远程测量采集器服务跨进程或地点的规模扩大，量化日志损失变得更加困难和昂贵。

<!-- English original
Deploying the telemetry collector service with the main application means its availability mirrors the primary service, risking lost client telemetry if the main service fails (i.e., the services have shared fate). If a separate hostname is needed for client telemetry (e.g., for allowlisting in enterprise environments), a distinct service deployment will have similar connectivity outcomes.
-->

使用主应用部署遥测采集服务意味着其可用性镜像主服务，如果主服务失败，则冒险丢失客户端遥测（即服务共享命运）。如果客户端遥测需要单独的主机名（例如，企业环境中的允许列表），一个独特的服务部署将具有类似的连通性结果。

<!-- English original
<a id="sec-29"></a>
-->

<a id="sec-29"></a>

<!-- English original
##### Scaling to the ecosystem
-->

##### 扩展到整个生态系统

<!-- English original
As the Client Telemetry system increases in scale to many apps, additional concerns arise. On the device, a central process may be desirable to handle durability and uploading across many apps. A key requirement is the ability to install, start, and terminate this background process while an app that uses it is running, which may not be the app that started it. A Telemetry Collector Service should provide isolation and partitioning so one crashlooping app does not eclipse the client telemetry for other apps. If each app has its own set of targeted telemetry object models, with enough apps and/or independent objects, the combined size of object definitions can greatly increase the binary size of each app. To support partitioning objects to the apps that use them, the telemetry wire protocol will have to provide means to let only the object definitions used in a given app be included in said app’s <a id="ref-id1715"></a><a id="ref-id1716"></a>build.
-->

随着客户遥测系统的规模扩大到许多应用，也引起了更多的关注。在设备上，处理耐久性和在许多应用上上传，可能可取的是中央进程。一个关键要求是当一个使用它运行的应用程序运行时，安装，启动和终止这个背景进程的能力，而这个程序可能不是启动它的应用程序。远程测量收集器服务应该提供隔离和分区，这样一个崩溃的应用程序就不会遮盖其他应用程序的客户端远程测量。如果每个 app 都有自己的一组定向遥测对象模型，有足够的 app 和/或独立的对象，那么对象定义的组合大小可以大大提升每个 app 的二进制大小。为了支持对使用它们的应用进行分割的对象，遥测线协议必须提供手段，让特定应用中使用的对象定义只包含在所描述的应用<a id="ref-id1715"></a><a id="ref-id1716"></a>构建中。

<!-- English original
<a id="sec-30"></a>
-->

<a id="sec-30"></a>

<!-- English original
#### A final thought on client devices
-->

#### 关于客户端设备的最后一点思考

<!-- English original
Because the app or service provider typically does not control the client device, releases may be adopted slowly. Some devices may never receive a recent build with updated instrumentation or changes to the wire protocol. Additionally, some devices may have inaccurate clocks, leading to timestamps that are far in the past or future (though this is somewhat correctable if the uploader on the device provides its view of the current time) and may change mid-batch.

> **Tip**
>
> Client telemetry and its analysis are enhanced by metadata about the monitored entity, such as its build version, release channel, and name, as well as the platform on which it runs (OS and version, browser name and version, etc.). This metadata enables analysis of the installation base to understand the scope of issues.
-->

由于应用程序或服务提供商一般不控制客户端设备，发布可能会被缓慢采用。一些设备可能永远不会收到最近安装的有更新的仪器或修改线程的构件。此外，有些设备可能存在不准确的时钟，导致时间戳在过去或未来都远未实现（不过，如果设备上的上传者给出了当前时间的视角，这在某种程度上是可以纠正的），并可能改变中段的夹击。

> **提示**
>
> 客户端遥测及其分析通过关于被监控实体的元数据得到加强，如其构建版本，发布通道，名称，以及运行平台（OS 和版本，浏览器名称和版本等）。这种元数据使得对安装基础的分析能够了解问题的范围。

<!-- English original
Returning to the YouTube uploads example, the team faced and overcame each of the challenges noted in this section. They did not tackle the challenges all at once, but rather did so incrementally, and allowed early and noisy signals to guide prioritization efforts. This process of incrementally improving signal quality to build user trust rather than getting stuck on having the perfect signal is critical for driving acceptance and adoption of client monitoring.
-->

返回 YouTube 上传的例子，团队面对并克服了本节所述的各项挑战。它们并没有同时应对所有挑战，而是逐步应对，并允许早期和吵闹的信号指导确定优先事项的努力。逐步提高信号质量以建立用户信任，而不是坚持拥有完美的信号，对于推动接受和采用客户监控至关重要。

<!-- English original
<a id="ref-ch09_customer_centric_monitoring"></a>
-->

<a id="ref-ch09_customer_centric_monitoring"></a>

<!-- English original
<a id="sec-31"></a>
-->

<a id="sec-31"></a>

<!-- English original
## Customer-Centric Monitoring
-->

## 以客户为中心的监控

<!-- English original
Historically, we used <a id="ref-id1717"></a><a id="ref-id1718"></a>a system-focused monitoring approach (i.e., instrumenting individual services) to measure system reliability at Google. This approach relied on SLIs derived from server-side time series to track how well we were meeting our SLOs. While useful, these time series don’t always fully capture the customer’s actual experience, making them a poor analogue for user “happiness,” a guiding principle proposed for setting SLOs in the previous chapter. A common failure mode of system-focused monitoring is that SLOs derived from server-side time series may show a “healthy” system while it’s actually in a state in which customers are unable to complete critical tasks. For example, an email server may appear to be operating perfectly, but if the “send” button within the application is disabled, traditional server-side time series wouldn’t flag this critical user impact.
-->

历史上，我们使用<a id="ref-id1717"></a><a id="ref-id1718"></a>一种注重系统的监控方法（即仪器单个服务）来测量 Google 的系统可靠性。这种方法依赖于 SLI 来自服务器侧时间序列，以跟踪我们是否很好地满足了我们的 SLO。虽然有用，但这些时间序列并不总是能完全抓住客户的实际经验，使他们成为用户"幸福"的劣质模拟，是上一章中为设置 SLO 而提出的指导原则。系统聚焦监控的一个常见故障模式是 SLO 从服务器侧时间序列衍生出来，它可能显示一个"健康"系统，而实际上它处于客户无法完成关键任务的状态。例如，电子邮件服务器似乎运行得完美，但如果应用程序中的“发送”按钮被禁用，传统的服务器侧时间序列就不会标出这种关键的用户影响。

<!-- English original
<a id="sec-32"></a>
-->

<a id="sec-32"></a>

<!-- English original
### Measuring Experienced Reliability
-->

### 衡量用户实际体验到的可靠性

<!-- English original
This understanding<a id="ref-mon_custcen_rel"></a><a id="ref-custcen_mon_rel"></a> led us to adopt customer-centric SLIs and SLOs: an approach focused on identifying and instrumenting [critical user journeys (CUJs)](https://sre.google/workbook/implementing-slos/#modeling-user-journeys) directly within our applications. By doing so, we developed (and continue to improve) a robust framework that integrates fully with our observability tools and enables us to set SLOs, generate timely alerts, and visualize system health based on what truly matters: our customers’ ability to accomplish their goals.
-->

这种理解<a id="ref-mon_custcen_rel"></a><a id="ref-custcen_mon_rel"></a>使我们采用了以客户为中心的 SLI 和 SLO：一种侧重于直接在我们的应用中识别和仪器[关键用户路径 （CUJs）](https://sre.google/workbook/implementing-slos/#modeling-user-journeys)的方法。藉此，我们开发（并继续改进）一个强有力的框架，将我们的工具可观测性充分整合起来，使我们能够设定 SLO，及时生成告警，并基于真正重要的：我们的客户实现他们目标的能力，将系统健康观化。

<!-- English original
At Google, we use CUJs, <a id="ref-id1719"></a>as shown in [Figure 9-4](#ref-ch09_fig04), [to deeply understand user needs](https://sre.google/resources/practices-and-processes/product-focused-reliability-for-sre). Each CUJ has two primary components: a *goal* and a *task*. The goal represents the deeper, underlying reason a user interacts with a product. It’s a concise, inspiring statement that clearly articulates what the user aims to achieve. A task, on the other hand, describes the specific steps the user takes to achieve their goal, often involving direct interaction with the product. Users take one or more actions to achieve a task, and multiple tasks may be required to complete a goal. This structure creates a rich understanding by connecting a specific user action (task) to a more meaningful user need (goal), moving beyond just analyzing the task in isolation.
-->

at Google，我们使用 CUJs，<a id="ref-id1719"></a>，如[图 9-4](#ref-ch09_fig04)，[深入了解用户需求](https://sre.google/resources/practices-and-processes/product-focused-reliability-for-sre)所示。每个 CUJ 都有两个主要组成部分：a*目标*和 a*任务*。目标代表了用户与产品互动的更深层，根本的原因。也清晰地阐明用户的目标。另一方面，一项任务描述了用户为实现其目标而采取的具体步骤，经常涉及与产品的直接互动。用户采取一项或多项行动实现一个任务，完成一个目标可能需要多个任务。这一结构通过将具体的用户行动（任务）与更有意义的用户需求（目标）联系起来，超越孤立地分析任务，从而产生丰富的理解。

<!-- English original
<a id="ref-ch09_fig04"></a>
![Diagram illustrating the hierarchy of a critical user journey showing how goals like "communicate with friends" connect to tasks such as "send an email" and interactions like "click compose," then link to instrumentation and service level objectives.](assets/sre2_0904.png)
-->

<a id="ref-ch09_fig04"></a>
![图表说明一个关键用户路径的层次，显示"与朋友通信"等目标如何与"发送电子邮件"等任务相连接，以及"点击编曲"等互动，然后与仪器和服务等级目标链接。](assets/sre2_0904.png)

<!-- English original
**Figure 9-4. A practical example illustrating the hierarchy of how actions, tasks, and goals comprise a CUJ**
-->

**图 9-4. 说明行动、任务和目标如何构成一个层次的实用实例 CUJ**

<!-- English original
When defining a CUJ, it’s crucial to aim for simplicity. Avoid making it too narrow, focusing only on the task, or too broad, making it difficult to map to a specific product. The ideal goal captures what the user truly wants to achieve and is directly connected to their experience with the product.
-->

定义一个 CUJ 时，关键是力求简单。避免使其过于狭窄，只注重任务，或过于宽泛，使得难以映射到特定产品。理想的目标捕捉用户真正想要实现的，直接与他们在产品方面的经验相关。

<!-- English original
To effectively link user goals and tasks with the product, we introduce *critical user interactions* (CUIs). CUIs <a id="ref-id1720"></a>are actions that are deemed critical because they are either very common or essential to end users—they’re the ones we simply must get right. CUIs serve as the foundational building blocks of critical user journeys. Within the CUJ framework, a journey defines a type of user, their critical goals, and the tasks they undertake to achieve them. A task, in turn, is typically composed of a sequence of these CUIs, as shown in [Figure 9-4](#ref-ch09_fig04).
-->

为了有效地将用户的目标和任务与产品联系起来，我们引入*关键用户路径* （CUIs）。CUIs <a id="ref-id1720"></a> 被认为是关键的行动，因为它们要么非常常见，要么对最终用户至关重要，而这正是我们必须正确处理的行动。CUIs 成为关键用户路径的基础构件。在 CUJ 框架内，一个旅程定义了一类用户，他们的关键目标，以及他们为实现这些目标而承担的任务。任务反过来一般由这些 CUIs 的序列组成，如[图 9-4](#ref-ch09_fig04)所示。

<!-- English original
However, a significant amount of critical product behavior isn’t user-interactive; instead, it involves the steady-state functionality of the product that may not even require direct user engagement. For example, “As a Google Maps user, I want to hear voice cues like *turn left at the fork* when I’m driving” describes an essential product behavior that doesn’t necessarily involve a direct interaction at the moment of notification. To fully capture the specification of a product’s functionality and complement its list of CUJs, we also use the concepts of *functional requirements* (FRs) <a id="ref-frs"></a><a id="ref-nfrs"></a>and *nonfunctional requirements* (NFRs).
-->

相当一部分关键产品行为并不由用户交互； 相反，它涉及产品的稳定状态功能，甚至不需要用户直接参与。例如，“作为 Google 地图用户，我想听到像*左转叉头*一样的声音提示，当我驾驶时”描述了一种基本的产品行为，而不一定涉及通知时的直接互动。为了充分掌握产品功能的规格，并补充其 CUJs 清单，我们还采用了*职能要求*（FRs）<a id="ref-frs"></a> <a id="ref-nfrs"></a>和*需要的不起作用*（NFRs）的概念。

<!-- English original
FRs can stand alone or be associated with interactive behaviors to further specify the intended outcome of an interaction. For instance, the FR “A query for a route between your location and a real-world point of interest should return results” could be linked to the interaction “Click Enter on the Directions search box” to define the expected outcome. NFRs are assertions about how a system is expected to perform and often serve as the basis for time series that assess system performance (i.e., SLIs). Similar to FRs, NFRs can exist independently or be associated with specific interactions. This flexibility allows product owners to precisely tune the specificity of requirements to the unique needs of their product. Returning to our example of receiving search results by clicking Enter in a search box, an NFR could be tied to that interaction, specifying that <a id="ref-id1721"></a><a id="ref-id1722"></a><a id="ref-id1723"></a><a id="ref-id1724"></a>the route should load within X milliseconds.
-->

FRs 可以单独存在或与互动行为相关联，进一步明确互动的预期结果。例如，FR“在返回结果时，查询您所在位置与现实世界中感兴趣的点之间的路由”可以与“在方向搜索框上点击输入”交互链接，以定义预期结果。NFRs 是关于一个系统如何预期运行的断言，并经常作为时间序列评估系统性能的基础（即 SLI。与 FRs 类似，NFRs 可以独立存在，也可以与特定的相互作用相关。这种灵活性使产品所有人能够准确调整要求的特性，使其符合产品的独特需要。回溯到我们通过点击 Enter 在搜索框中接收搜索结果的例子，一个 NFR 可以与该交互绑定，规定<a id="ref-id1721"></a> <a id="ref-id1722"></a> <a id="ref-id1723"></a> <a id="ref-id1724"></a> 路由应该在 X 毫秒内加载。

<!-- English original
<a id="ref-ch09_defense_in_depth"></a>
-->

<a id="ref-ch09_defense_in_depth"></a>

<!-- English original
<a id="sec-33"></a>
-->

<a id="sec-33"></a>

<!-- English original
### Defense in Depth
-->

### 纵深防御

<!-- English original
After documenting CUJs and their<a id="ref-id1725"></a><a id="ref-id1726"></a> reliability requirements, we recommend capturing telemetry that represents whether the end user experience is working (see [“Implementation”](#ref-ch09_implementation)) and connecting these signals to automated prevention and detection mechanisms that change management actions or alert based on problematic CUJ behavior, as exemplified in the following subsections. We want to avoid CUJ-impacting outages, which are likely to reduce user trust and negatively impact critical business metrics such as engagement, adoption, and retention.
-->

在记录 CUJs 及其<a id="ref-id1725"></a><a id="ref-id1726"></a>可靠性要求之后，我们建议捕捉代表终端用户体验是否有效的遥测（见[“执行”](#ref-ch09_implementation)），并将这些信号与基于问题 CUJ 行为的自动预防和检测机制连接起来，这些自动预防和检测机制会改变管理行动或告警，如下各小节所举例说明。我们想避免 CUJ-影响服务中断，这可能会降低用户的信任，对参与，收养，保留等关键商业衡量标准产生负面影响。

<!-- English original
Investing in automatic CUJ-based change supervision and detection capabilities allows issues to be caught earlier, significantly reducing the number of users impacted and the duration of the impact.
-->

着力建设自动 CUJ-基于变化的监督和检测能力，可以更早发现问题，大大减少了受影响的用户数量和影响持续时间。

<!-- English original
This proactive approach also drastically reduces the cost to fix reliability issues, as problems identified earlier in the software development lifecycle (e.g., during code submission or release) are far less expensive to resolve than those discovered in production. For example, automatically pausing or rolling back a rollout that would impact users if deployed further is much easier than waking up on-callers to respond.
-->

这种积极主动的做法也大大降低了解决可靠性问题的成本，因为软件开发生命周期（例如在提交或发布代码期间）早些时候发现的问题要解决的费用远低于生产过程中发现的问题。例如，如果进一步部署，自动延缓或回滚将影响用户的推出，比唤醒待命人员作出反应容易得多。

<!-- English original
<a id="sec-34"></a>
-->

<a id="sec-34"></a>

<!-- English original
#### Automated CUJ change supervision
-->

#### 自动监管关键用户路径的变化

<!-- English original
Changes are <a id="ref-mon_opdet_autcuj"></a><a id="ref-ccm_opd_acuj"></a><a id="ref-cuj_acs"></a>continuously watched by automated systems to pause them if necessary and alert engineers to imminent breakages. These systems ingest CUJ telemetry to provide automated feedback across the development lifecycle for:

- Server binary releases, where a new version of server code is deployed in the cloud
- Server configuration, where a new set of config values that control a server’s behavior is deployed, independently of the server binary itself
- Mobile application binary releases, where a new version of the application’s code is shipped to a mobile app store (this change vector is particularly challenging if it contains a user-impacting issue, as we can’t roll back a released app in the same way we can a server in the cloud)
- Feature ramps, where testing new features with X% of users can cause issues for subpopulations
- Data updates, where changes to underlying information (like map data) cause a user-facing issue
-->

变化是<a id="ref-mon_opdet_autcuj"></a><a id="ref-ccm_opd_acuj"></a><a id="ref-cuj_acs"></a> 由自动化系统持续监视，必要时暂停，告警工程师即将断裂。这些系统可吸收 CUJ 遥测，在整个开发生命周期为以下人员提供自动反馈：

- 服务器二进制发布，服务器代码的新版本部署在云中
- 服务器配置，将部署控制服务器行为的一组新配置值，独立于服务器二进制本身
- 移动应用程序二进制发布，将应用程序代码的新版本运至移动应用程序商店（ 如果包含影响用户的问题，这个更改向量尤其具有挑战性，因为我们不能以同样的方式将发布过的应用程序卷回，以在云中服务器的方式）。
- 功能坡道，测试用户 QQ 的新功能会对亚人群造成问题。
- 数据更新，其中基础信息的变化（如地图数据）引起用户的发现问题

<!-- English original
In some cases, it’s possible to map the same user flows that you’re monitoring in production to prerelease testing, to shift detection even earlier. Early and automatic detection reduces the “cost to fix” of breakages: automation rolls back the change and files a bug report for on-callers to investigate further, rather than <a id="ref-id1727"></a><a id="ref-id1728"></a><a id="ref-id1729"></a>them being paged for urgent production incidents.
-->

在某些情况下，可以绘制出您正在监控的相同的用户流图，以便进行预释放测试，甚至更早的转移检测。早期和自动检测降低了断裂的“修复费用”：自动化将更改倒计时，并将错误报告归档，供待命人员进一步调查，而不是<a id="ref-id1727"></a><a id="ref-id1728"></a><a id="ref-id1729"></a>他们被呼叫处理紧急生产事件。

<!-- English original
<a id="sec-35"></a>
-->

<a id="sec-35"></a>

<!-- English original
#### CUJ-focused SLOs
-->

#### 以关键用户路径为中心的 SLO

<!-- English original
We also recommend <a id="ref-mon_cujslo"></a><a id="ref-ccm_cujslo"></a><a id="ref-cuj_cujslo"></a>implementing SLO-style monitoring to detect issues that happen beyond the rollout. Occasionally changes outside of our control trigger outages, but we still want to respond quickly to ensure timely mitigation. Applying CUJ concepts to SLOs might sound quite abstract and high-level at first, but mapping them back onto the concepts of SLIs and SLOs introduced in [Chapter 8](08-Service-Level-Objectives.md#ref-ch08) can make them more tractable. The hierarchical nature of CUIs and CUJs means that a CUJ can be associated with an aggregate SLO, while each CUI could contribute to one or more SLOs. The goals are derived from the functional and nonfunctional requirements and the SLIs are based on time series that measure the CUI.
-->

我们还建议<a id="ref-mon_cujslo"></a> <a id="ref-ccm_cujslo"></a> <a id="ref-cuj_cujslo"></a> 实施 SLO- 风格监控，以发现推出后发生的问题。偶尔会发生超出我们控制触发器的改变服务中断，但我们还是希望迅速作出反应，以确保及时缓解。将 CUJ 概念应用到 SLO 一开始听起来可能相当抽象和高层次，但把它们映射回 SLI 和 SLO 在[第 8 章](08-service-level-objectives.md#ref-ch08)中引入的概念上，可以使它们更便于引导。CUIs 和 CUJs 的等级性质意味着一个 CUJ 可以与一个集合 SLO 联系在一起，而每个 CUI 可以促进一个或多个 SLO。目标来自功能性和非功能性要求，SLI 基于时间序列，该量度 CUI。

<!-- English original
Aggregating SLOs can become complex very quickly, but a “bad minute” approach is relatively simple and can work well for understanding the overall reliability of a CUJ with many constituent CUIs. This approach is best illustrated with a worked example, so let’s consider a Google Maps user navigating to a destination in the real world, with real-time information about issues on their route. There are potentially a significant number of interactions here:

- The user must be able to enter a search query and view a list of results that allows them to discover and decide on options.
- The user must be able to pan, click, and zoom on the map in order to understand where each option is, while the app responsively fetches map data.
- After choosing a destination, the user must be able to see options for routes to the destination of their choosing.
- Once a route is selected, the user must be able to click “start navigation” to begin their trip.
-->

聚合 SLO 可以很快变得复杂，但“坏分钟”方法相对简单，能够很好地理解一个 CUJ 与许多组成 CUIs 的总可靠性。以实例来说明这一方法最好，因此让我们考虑一张 Google 用户在真实世界中航行到目的地的地图，并附有关于他们路线上的问题的实时信息。可能存在大量互动：

- 用户必须能够输入搜索查询，查看一个结果列表，使他们能够发现和决定选项。
- 用户必须能够在地图上平面，点击，并缩放，以便了解每个选项的位置，而应用则能响应地获取地图数据。
- 在选择目的地后，用户必须能够看到通往自己选择的目的地的路线的选项。
- 一旦选定了一条路线，用户必须能够点击“开始导航”开始旅行。

<!-- English original
We might choose to cover each of these interactions with availability and end-to-end latency SLOs. We could then define an SLI for the overall CUJ that is considered “bad” when any of its constituent SLIs are “bad” for a given monitoring interval (usually a minute, hence the “bad minute” moniker), and the SLO goal is expressed as a fraction of these intervals that are good.
-->

我们可能选择与可用性和端对端延迟 SLO 的每次互动进行覆盖。然后，我们可以为整个 CUJ 定义一个 SLI，当其任何成分 SLI 在某一监控间隔（通常为一分钟，因此为“坏分钟”moniker）中“坏”时，该定义被认为是“坏的”，SLO 目标被表述为这些间隔中良好的一部分。

<!-- English original
In complex distributed systems, serving even a single CUI may involve requests from multiple services, many of which will only ever talk to other internal services, rather than the end user. Knowledge of what CUI is being served is harder to recover the further a request progresses into the serving stack. At the extreme, how is a database supposed to differentiate one `SELECT` request from another? Google chose to tackle this problem by associating incoming requests with a known CUI/CUJ and propagating this information throughout the serving stack via a trace context communicated through an RPC side channel, as shown in [Figure 9-5](#ref-ch09_fig05).
-->

在复杂分布式系统中，甚至服务单 CUI 也可能涉及多个服务的请求，其中许多服务只会与其他内部服务交谈，而不是最终用户。了解所服务的内容 CUI 更难于再恢复请求会进入服务堆栈。极之，数据库如何区分一个`SELECT`请求和另一个请求？Google 选择通过将收到的请求与已知的 CUI/CUJ 连接起来，并通过 RPC 侧通道传递的微量上下文在整个服务堆栈中传播这些信息来解决这个问题，如[图 9-5](#ref-ch09_fig05)所示。

<!-- English original
This process allows any service to export time series and write logs tagged with CUJ metadata. Measuring in this way means the CUJ is just another dimension to slice <a id="ref-id1730"></a><a id="ref-id1731"></a><a id="ref-id1732"></a>observability data, like “user country” or “frontend serving cluster” might be.
-->

此进程允许任何服务导出时间序列，并写入标记为 CUJ 元数据的日志。这样衡量意味着 CUJ 只是切片<a id="ref-id1730"></a><a id="ref-id1731"></a><a id="ref-id1732"></a>可观测性数据的另一个维度，例如“用户国”或“前端服务组群”可能就是如此。

<!-- English original
<a id="ref-ch09_fig05"></a>
![Diagram showing the anonymized dependencies within the "Search Query Issued" CUI for Google Maps, illustrating the interconnected services and their communication paths.](assets/sre2_0905.png)
-->

<a id="ref-ch09_fig05"></a>
![图表显示"搜索查询发布"CUI 中 Google 地图中的匿名依赖性，说明互联互通的服务及其通信路径。](assets/sre2_0905.png)

<!-- English original
**Figure 9-5. Anonymized dependencies for “search query issued” CUI on Google Maps (Geo)**
-->

**图 9-5. Google 地图上“发布搜索查询”的匿名依赖 CUI（Geo）**

<!-- English original
<a id="sec-36"></a>
-->

<a id="sec-36"></a>

<!-- English original
#### Supporting infrastructure
-->

#### 配套基础设施

<!-- English original
Many of the <a id="ref-mon_supinf"></a><a id="ref-ccm_supinf"></a><a id="ref-inf_ccmon"></a><a id="ref-cuis_supinf"></a><a id="ref-cuj_supinf"></a>innovations in the CUJ framework fundamentally require a centralized system that can act as the single source of truth for teams to store product specifications, including CUJs, CUIs, user goals, and more. This system should be seamlessly integrated with the rest of the observability infrastructure to enable the instrumentation, collection, and visualization of the full journey path. We highly recommend establishing a well-lit adoption pathway in the form of a library or SDK that distributes telemetry and its associations with CUJs, and standardizing tooling and infrastructure across the organization.
-->

CUJ 框架中的许多<a id="ref-mon_supinf"></a> <a id="ref-ccm_supinf"></a> <a id="ref-inf_ccmon"></a> <a id="ref-cuis_supinf"></a> <a id="ref-cuj_supinf"></a>创新从根本上要求有一个集中系统，它可以作为团队存储产品规格的单一的真伪来源，包括 CUJs，CUIs，用户目标等等。该系统应与可观测性其他基础设施无缝地融合，使全程路径的仪器化，收集化，可视化化成为可能。我们强烈建议建立一个精通语言的图书馆或 SDK 形式的收养途径，以分发遥测及其与 CUJs 的联系，并使整个组织的工具和基础设施标准化。

<!-- English original
As we describe in [Chapter 3](03-Trends-in-Production.md#ref-ch03), standardizing infrastructure in this way has a high up-front cost but can unlock significant economies of scale as an organization grows. Teams will still need to do the hard work of defining the CUIs and CUJs for their services and exporting the necessary telemetry to measure the associated SLOs. However, if they all do this work *in the same fashion*, all downstream infrastructure—logging, aggregation, visualization, etc.—can operate on inputs that look roughly the same, and the teams operating and maintaining these services can do so centrally, as a shared platform for the entire organization. New observability features developed for this platform will then become immediately available to all teams using it, making it a valuable force multiplier. Moreover, client teams are then incentivized to contribute to the platform instead of building their own isolated capabilities, which results in a positive network effect over time. These benefits explain why platform engineering (discussed in [Chapter 18](18-Platform-Engineering-in-SRE.md#ref-ch18)) has become so popular in the industry as a whole.
-->

正如我们在[第 3 章](03-trends-in-production.md#ref-ch03)中描述的，以这种方式实现基础设施标准化具有较高的前期成本，但随着组织的发展，可以释放出巨大的规模经济。各团队仍需努力界定其服务的 CUIs 和 CUJs，并出口必要的遥测测量技术，以测量相关的 SLO。然而，如果所有人都做这项工作*以同样方式*，所有下游基础设施——博客、汇总、视觉等——都可以使用大致相同的意见，运营和维护这些服务的团队可以集中运作，作为整个组织的一个共享平台。为这个平台开发的新可观测性功能随后将立即提供给所有使用该平台的团队，使其成为宝贵的增强战斗力的手段。此外，客户团队随后被激励为平台做出贡献，而不是建立自己的孤立能力，这在一段时间内产生了积极的网络效应。这些好处解释了为什么平台工程（在[第 18 章](18-platform-engineering-in-sre.md#ref-ch18)中讨论）在行业整体上变得如此流行。

<!-- English original
The most critical integration for customer-centric monitoring is between the system that tracks CUJs and the tooling that allows people to define, measure, and visualize SLOs. Google’s SLO repository, described in the previous chapter, offers a hierarchical view that reflects the structure of CUJs and their component CUIs and SLOs. In complex systems, most CUJs are built using multiple frameworks and products, often owned by different teams across the organization. Displaying these associations is the critical first step if a CUJ starts to degrade, or, in more severe cases, when an alert is triggered. By leveraging the well-lit path, tools should facilitate a direct association with the correct entry in the telemetry system, which is instrumental in identifying the factors that precipitated a broken CUJ.
-->

以客户为中心的监控最关键的整合是在跟踪 CUJs 的系统与允许人们定义，测量，和可视化 SLO 的工具之间。Google 前一章描述的 SLO 寄存器提供了一种等级观点，反映了 CUJs 及其组成部分 CUIs 和 SLO 的结构。在复杂的系统中，大多数 CUJs 是使用多个框架和产品建造的，通常由全组织不同的团队拥有。如果 CUJ 开始退化，或者在更严重的情况下，当告警被触发，显示这些关联是关键的第一步。工具应利用光线径向，促进与正确输入遥测系统直接关联，这有助于确定导致断裂的因素 CUJ。

<!-- English original
We expect that AI’s evolution will transform SRE, and particularly SLOs, enabling *AI-led optimizations*. These <a id="ref-id1733"></a><a id="ref-id1734"></a>optimizations include AI identifying critical user journeys, setting dynamic SLO thresholds based on system behavior and user experience, and providing more precise, actionable alerts through advanced anomaly detection of specific customer behavior patterns. [“Observability and AI”](#ref-ch09_observability_and_ai) provides more information.
-->

我们期望 AI 的进化将 SRE，特别是 SLO，使*AI- 引导优化*成为可能。这些<a id="ref-id1733"></a> <a id="ref-id1734"></a>优化包括 AI 识别关键用户路径，根据系统行为和用户体验设定动态 SLO 阈值，并通过对特定客户行为模式的高级异常检测提供更精确，可操作的告警。[“可观测性和 AI”](#ref-ch09_observability_and_ai) 提供了更多信息。

<!-- English original
To fully leverage these progressive steps toward truly customer-centric monitoring, a fundamental requirement is a robust telemetry storage system that supports high cardinality (see [“High-Availability Telemetry”](#ref-ch09_high_availability_telemetry)). High cardinality enables the detailed view necessary for AI to analyze user experiences and identify subtle anomalies. Without the ability to store and query highly granular data, the potential of AI in optimizing SLOs and delivering a superior customer experience will be severely limited. Such a system allows for the tracking of anonymized user sessions, interactions, and their corresponding performance metrics, providing the rich dataset that AI algorithms need to accurately model <a id="ref-id1735"></a><a id="ref-id1736"></a><a id="ref-id1737"></a><a id="ref-id1738"></a><a id="ref-id1739"></a>user behavior and detect deviations.
-->

为了充分利用这些逐步步骤，实现真正以客户为中心的监控，一个基本要求是建立一个强大的遥测存储系统，支持高基数（见[“高可用性遥测”](#ref-ch09_high_availability_telemetry)）。高基数使得 AI 分析用户体验和识别微妙异常所必需的详细视图得以实现。如果不能存储和查询高度颗粒化的数据，AI 在优化 SLO 和提供优异的客户经验方面的潜力将受到严重限制。这种系统可以跟踪匿名用户会话，互动，以及相应的性能度量，提供 AI 算法需要的丰富的数据集，以准确模拟<a id="ref-id1735"></a> <a id="ref-id1736"></a> <a id="ref-id1737"></a> <a id="ref-id1738"></a> <a id="ref-id1739"></a>用户行为并检测偏差。

<!-- English original
<a id="sec-37"></a>
-->

<a id="sec-37"></a>

<!-- English original
## How Customer-Centric Monitoring Improves the User Experience: A Google Maps Case Study
-->

## 以客户为中心的监控如何改善用户体验：Google 地图案例研究

<!-- English original
Ensuring a <a id="ref-gog_mpsccmon_cstd"></a>reliable end user experience for a product like Google Maps, which serves over two billion monthly active users across various devices and platforms, presents significant technical challenges. Historically, monitoring on RPC errors and latency often missed subtle yet severe outages that directly impacted the user experience. For example, RPC-based monitoring of errors and latency is unable to catch issues where the server “successfully fails” by returning malformed data that results in no search results in response to a user query, as shown in [Figure 9-6](#ref-ch09_fig06). Customer-centric monitoring covers these situations by measuring whether the invariant “customer sees nonzero, valid results” holds, even if server-side RPC SLOs would have seen this interaction as successful.
-->

确保<a id="ref-gog_mpsccmon_cstd"></a>像 Google 这样的产品有可靠的最终用户体验，为各种设备和平台的 20 亿多个每月活跃用户服务，这带来了重大的技术挑战。历史上，对 RPC 错误和延迟的监控往往错过了直接影响到用户体验的微妙而严重的服务中断。例如 RPC-基于错误的监控，延迟无法通过返回不正确数据来捕捉服务器“成功失败”的问题，这些数据在回应用户查询时没有结果，如[图 9-6](#ref-ch09_fig06)所示。以客户为中心的监控通过衡量不常客“客户是否认为非零有效结果”持有，涵盖这些情况，即使服务器方 RPC SLO 认为这种互动是成功的。

<!-- English original
<a id="ref-ch09_fig06"></a>
![Screenshot of Google Maps displaying a search for "coffee" with no results found, highlighting an issue with the application's ability to return relevant search results despite having location information visible on the right.](assets/sre2_0906.png)
-->

<a id="ref-ch09_fig06"></a>
![Google 的屏幕截图显示搜索"咖啡"，没有找到结果，突出显示一个问题，即尽管右侧有可见的位置信息，但应用程序能够返回相关的搜索结果。](assets/sre2_0906.png)

<!-- English original
**Figure 9-6. No search results in Google Maps**
-->

**图 9-6. Google 地图中无搜索结果**

<!-- English original
Over time, we’ve integrated CUJ reliability into the delivery of critical features for our organization. At the start of our engagement with product teams, new client instrumentation often uncovered issues. Initially, the better detection mechanisms we had developed led to the perception of more outages because they enabled us to catch some very small and subtle issues that might have not have been detected otherwise. These outages also tended to be costly to debug and fix. For zero search results, all of these factors led us to kick off a Code Yellow—an event where we immediately halt feature development work and form a temporary team to tackle an important issue.
-->

随着时间的推移，我们把 CUJ 的可靠性融入了为本组织提供关键特征的范畴。在我们与产品团队接触之初，新的客户仪器往往发现问题。最初，我们所发展起来的更好的探测机制导致人们产生更多的认知服务中断，因为这些机制使我们能够抓住一些非常小和微妙的问题，而这些问题本来可能还没有被察觉到。这些服务中断也往往会花费大量时间调试和修补。以零搜索结果为例，所有这些因素都导致我们启动“黄码”事件，即我们立即停止开发工作，

<!-- English original
A key pillar of this event was building the foundational capabilities described in [“Defense in Depth”](#ref-ch09_defense_in_depth), to gate changes to production based on whether they increased the rate of unexpected search results for users. The defense-in-depth safety mechanisms were successful in stopping the “no search results” problem, shifting detection earlier. As a concrete example, after the Code Yellow, server rollouts that increased the rate of zero search results were automatically paused during the canary process, thus avoiding a more widespread outage. The success of these capabilities was an aha moment for our executive sponsors and ourselves. Automatically catching issues earlier reduced user impact as well as cost to fix because it was clear what change had caused the problem.
-->

本次活动的一个关键支柱是建立[“深度防御”](#ref-ch09_defense_in_depth)中描述的基础能力，即根据是否提高用户意外搜索结果率来对生产进行闸门修改。防御性深入安全机制成功地制止了“无搜索结果”问题，提前改变了探测。具体的例子就是，在代码黄之后，在金丝雀过程中，提高了零搜索结果率的服务器推出自动暂停，从而避免了更普及的服务中断。这些能力的成功对我们的执行赞助者和我们自己来说是一个令人痛心的时刻。自动捕捉问题早先减少了用户的影响，也降低了修复费用，因为很清楚是什么变化造成问题。

<!-- English original
The success of CUJ-based change supervision deployed in the Code Yellow shifted the way we talk about user-centric reliability. When we’re proposing a team invest in customer-centric monitoring around a given feature, we often frame it around delivery and velocity as much as reliability. We’ve found that we get a positive response when we talk about these investments using phrases like “let’s apply the same automated change supervision we <a id="ref-id1740"></a>used in the Code Yellow, but for a new feature.”
-->

CUJ-基于代码黄中部署的变革监督的成功改变了我们谈论以用户为中心的可靠性的方式。当我们提议团队投资以客户为中心的监控围绕特定特性，我们经常围绕交付和速度设定与可靠性。我们发现，当我们谈论这些投资时，我们得到了一个积极的响应，使用“让我们采用我们<a id="ref-id1740"></a>在黄码中使用的同样的自动变化监督，但为了一个新的特征。”

<!-- English original
<a id="sec-38"></a>
-->

<a id="sec-38"></a>

<!-- English original
## Observability Data—Value Versus Cost
-->

## 可观测性数据的价值与成本

<!-- English original
Balancing the<a id="ref-id1741"></a><a id="ref-dat_obsrv_valvcst"></a> value of observability data with the cost of storing it is [a critical challenge](https://oreil.ly/sgFob), especially in large-scale environments. A smart telemetry data retention strategy requires balancing the value of that data against storage costs and system limitations.
-->

平衡可观测性数据的<a id="ref-id1741"></a> <a id="ref-dat_obsrv_valvcst"></a>值与存储成本是[一项重大挑战](https://oreil.ly/sgFob)，特别是在大规模环境中。智能遥测数据保留战略要求平衡数据的价值与存储成本和系统限制。

<!-- English original
Observability data is invaluable for understanding system behavior, but retaining all historical data indefinitely would consume a huge amount of resources, potentially impact query performance, and likely be cost-prohibitive. Retention time is also a key factor in meeting privacy and compliance requirements. Putting policies in place helps achieve the right balance between the usefulness of data and the expense of keeping it.
-->

可观测性数据对于理解系统行为是十分宝贵的，但无限期地保留所有历史数据会消耗大量资源，可能产生影响的查询性能，并且可能具有成本禁令。保留时间也是满足隐私和遵守要求的关键因素。制定政策有助于在数据的有用性和保存数据的费用之间取得适当的平衡。

<!-- English original
<a id="sec-39"></a>
-->

<a id="sec-39"></a>

<!-- English original
### Observability Data Retention
-->

### 可观测性数据的保留

<!-- English original
Resource constraints<a id="ref-id1742"></a> are a key aspect to investigate. Modern systems typically enforce some form of quotas or limits and have chargeback functionality, attributing costs back to the product being monitored. Google Cloud, for example, provides each customer with a set of quotas for each product and service to protect against human error or more nefarious acts (like a bitcoin mining hack). The platform allows customers to attach metadata values (in the form of [labels](https://oreil.ly/ufqO5) or [tags](https://oreil.ly/Ra7Ou)) to resources to account for financial accruals and chargebacks. Such a strategy helps create a direct financial incentive to optimize data retention, and may aid in making decisions about infrastructure costs. Storing data, whether in memory for fast access, on disk, or in object storage (such as Google Cloud Storage) can incur significant costs related to storage, processing power, and network bandwidth, so it’s important to find the right balance.
-->

资源制约<a id="ref-id1742"></a>是调查的一个关键方面。现代系统通常执行某种形式的配额或限制，并具有收费功能，将成本归责于所监控的产品。Google 例如云为每个客户提供每件产品和服务的一套配额，以防范人为错误或更多邪恶行为（如比特币开采黑客）。该平台允许客户将元数据值（以[标签](https://oreil.ly/ufqO5)或[标记](https://oreil.ly/Ra7Ou)的形式）附加到资源中，以核算财务应计和回扣。这项战略有助于创造直接的财政激励，优化数据保留，并可能有助于就基础设施成本作出决定。存储数据，无论是存储器为快速访问，还是存储盘，还是存储对象（如 Google Cloud 存储），都可能引发与存储，处理功率，网络带宽相关的巨大成本，因此找到正确的平衡很重要。

<!-- English original
A technique that aids in finding this balance is determining the data’s utility. The immediate relevance of data decreases over time. As data ages, it can become less useful, especially if it’s difficult to distinguish between normal variations and meaningful anomalies. Real-time incident response typically requires recent, high-resolution data, while long-term trend analysis can use lower-resolution data. Certain systems can provide aggregated or downsampled data, known as *precomputations*, which can be stored for longer periods. Precomputations are “standing queries” that continuously produce aggregated data from raw time series. They reduce the overall data volume while also improving query performance for common analytical needs. As a result, storage costs decrease while essential historical insights are preserved. Other datasets, such as traces and logs, might employ a strategy for retaining data deemed important for longer than other data. Signals for importance could come from prior access to such data or compliance and auditing needs.
-->

有助于找到这种平衡的技术是确定数据的用途。数据的直接相关性随时间推移而减少。随着数据时代的逐渐老化，它可能变得不那么有用，特别是如果很难区分正常的变异和有意义的异常。实时事件响应一般需要最新的高分辨率数据，而长期趋势分析可以使用更低分辨率的数据。某些系统可以提供汇总或下取样的数据，称为*预算*，这些数据可以保存更长的时间。预估是"长期查询"，不断生成原始数据汇总时间序列。它们减少了总的数据量，同时也改善了常见分析需求的查询性能。因此，储存费用减少，同时保存了重要的历史见解。其他数据集，如跟踪和日志，可能采用一种战略，将被认为重要的数据保留到比其他数据更长的时间。重要信号可以来自事先获得这些数据或遵守和审计需要。

<!-- English original
There are also technical limitations to consider. Even large-scale storage systems have finite limits on how much data they can hold and how efficiently they can be queried. It’s important to note that limitations will exist in every system. Querying extremely large datasets can be slow and resource-intensive, which can impact the ability to quickly analyze data during an incident. Systems must also constantly scale to handle ever-increasing data volumes. This is a continuous engineering challenge—for example, time-series databases may require ongoing scalability improvements as monitoring data volumes grow.
-->

还需要考虑技术限制。即使大型储存系统，在它们能持有多少数据以及能够如何有效地询问这些数据方面，也有有限的限制。需要指出的是，每个系统都存在局限性。查询极其庞大的数据集可以缓慢，资源密集，这可能影响事件期间快速分析数据的能力。各种系统还必须不断扩大规模，以处理不断增加的数据量。这是一个持续的工程挑战——例如，随着监控数据量的增加，时间序列数据库可能需要不断的可扩展性改进。

<!-- English original
<a id="sec-40"></a>
-->

<a id="sec-40"></a>

<!-- English original
### Google’s Strategic Approach to Data Retention
-->

### Google 的数据保留策略

<!-- English original
To effectively<a id="ref-dat_gogappret"></a><a id="ref-gog_datretapp"></a> balance these factors, Google employs several techniques. All observability data has a finite horizon. Log retention may be based on importance and, for structured logs, by column. Traces may be downsampled or retained for longer based on access patterns. Time-series retention policies allow the most versatile configuration, defining:
-->

为了有效地<a id="ref-dat_gogappret"></a><a id="ref-gog_datretapp"></a>平衡这些因素，Google 采用了几种技术。可观测性 所有数据都有一定的视野。日志保存可能基于重要性，对于结构化日志，则按栏目分列。根据访问模式，可能下取样或保留更长的时间。时间序列保留政策允许最多功能的配置，界定：

<!-- English original
**The medium**
-->

**媒体**

<!-- English original
Where data is stored
-->

存储数据的地方

<!-- English original
**The horizon and sampling rate**
-->

**地平线和取样率**

<!-- English original
How long data is stored and at what frequency it’s sampled. Raw time series often have a short in-memory horizon, while aggregated data is retained longer on disk at lower frequencies.
-->

数据保存时间和抽样频率。Raw 时间序列 往往具有短的内膜视野，而汇总数据则在较低的频率保留在磁盘上的时间更长。

<!-- English original
**The level of detail in various dimensions**
-->

**各方面的详细程度**

<!-- English original
Aggregated data may be much less voluminous but retain the essential behavior of the systems observed.
-->

汇总的数据可能要少得多，但保留所观测系统的基本行为。

<!-- English original
Data is periodically downsampled, or reduced in frequency, and aggregated over time. Downsampling significantly reduces storage costs while preserving overall trends. We closely monitor sampling frequency. Critical time series used for investigating alerts and SLO violations are collected at a higher frequency, while less critical time series may be sampled less frequently. You might rarely have time series that are evaluated more often than once a minute, but their input data might be collected every second to capture short-lived issues (e.g., a small traffic spike). Measurements being used for SLOs don’t need to be polled at the highest frequency unless analysis of issues or other impacts can’t be derived without more data. In that case, you should collect more frequently so your teams can access the best mitigation or troubleshooting path.
-->

数据定期进行下取样，或减少频率，并随着时间的推移加以汇总。采样工作大大减少了储存费用，同时保持了总体趋势。我们密切监控采样频率。用于调查告警和 SLO 违规行为的临界时间序列收集频率较高，而临界度较低的时间序列则可能较少取样。你可能很少有时间序列，而每分钟评价的次数多于一次，但是他们的输入数据可能每秒收集一次，以捕捉短命问题（例如小流量猛增）。使用测量 SLO 的测量方法不需要在最高频率进行民意测验，除非没有更多数据就无法得出对问题或其他影响的分析。在这种情况下，你应该更频繁地收集，以便你的团队能够进入最佳的缓解或排除故障的途径。

<!-- English original
Teams actively track their costs and quota utilization, set budgets, and look for inefficiencies to reduce spending without compromising observability. A review of retention policies is done periodically to ensure they remain relevant and cost-effective as new system behavior evolves.
-->

各团队积极跟踪成本和配额使用情况，制定预算，并寻找低效，在不妥协的情况下减少支出可观测性。定期对留用政策进行审查，以确保这些政策继续具有相关性，并随着新的系统行为的演变而具有成本效益。

<!-- English original
By implementing these strategies, Google aims to provide engineers with the necessary visibility into system health, allowing for rapid diagnosis and efficient response, all while managing the substantial costs associated with a global-scale <a id="ref-id1743"></a><a id="ref-id1744"></a>observability infrastructure.
-->

通过实施这些战略，Google 旨在为工程师提供必要的能见度，使其在系统健康方面，能够迅速诊断和高效反应，同时管理与全球规模<a id="ref-id1743"></a><a id="ref-id1744"></a>可观测性基础设施有关的大量费用。

<!-- English original
<a id="sec-41"></a>
-->

<a id="sec-41"></a>

<!-- English original
### Horizontal Monitoring Data: A Centralized Approach
-->

### 横向监控数据的集中管理

<!-- English original
At Google, we’ve<a id="ref-obsrv_datvcst_hmd"></a><a id="ref-hmd"></a><a id="ref-hormondat"></a> adopted a horizontal approach to common time series, known as the Horizontal Monitoring Data (HMD). This strategy allows for efficient implementation of best practices while still offering customization for specific service requirements. Essentially, all widely used monitoring time series are centrally collected and retained through managed policies. This approach ensures data availability and reliability for all services, with all associated quotas and resource needs planned and budgeted. As a result, a newly launched service can expect to have most, if not all, of its useful time series already properly collected and retained. This scenario avoids the risk of forgetting to set this up or getting it wrong, leading to costly or unreliable monitoring.
-->

时 Google，我们曾经<a id="ref-obsrv_datvcst_hmd"></a><a id="ref-hmd"></a><a id="ref-hormondat"></a>采用横向方法处理共同问题时间序列，称为水平监控数据（HMD）。这项战略有助于有效地实施最佳做法，同时仍然为具体服务要求提供定制服务。基本上，所有广泛使用的监控时间序列都是通过管理政策集中收集和保留。这一办法确保所有服务的数据可用性和可靠性，并计划所有相关的配额和资源需求并编入预算。因此，新推出的服务可以预期其有用的时间序列大部分，甚至全部，已经妥善收集并保留。这种情景避免了忘记设置或弄错了的风险，导致成本高昂或不可靠的监控。

<!-- English original
In most cases, HMD collects raw time series at minute-level granularity and retains them in memory for a short period (hours), followed by a longer period (weeks) on disk. In-memory storage is the most expensive, but it allows the freshest data to be queried within seconds of being collected. The short time horizon in memory balances the need for efficient evaluation of precomputations based on this raw data, the relative freshness of disk-based data, and the high cost of memory-based storage. The HMD policies may vary depending on the nature of the time series or which entities it is being collected from.
-->

在大多数情况下，HMD 在分钟颗粒性时收集生 时间序列，并保存在存储器中短时期（小时），之后在磁盘上保存更长的时期（周）。内存是最昂贵的，但允许在收集后几秒钟内询问最新数据。内存的短时间范围平衡了根据这种原始数据对预估进行高效评价的需要，基于磁盘的数据相对新鲜，基于内存的存储成本较高。HMD 政策可能因时间序列的性质或从哪些实体收集而有所不同。

<!-- English original
HMD sets up precomputations for collected data. Such precomputations typically aggregate away detail that is not useful outside of incidents, such as which of many tasks of a production job exported the data. This aggregation typically leads to savings of an order of magnitude or more, as well as to significantly more efficient interactive queries. HMD commonly retains precomputed data in memory (hours), on disk at full minute resolution (weeks), and on disk at 30-minute downsampled resolution (years). This retention balances the need for efficient queries for interactive graphs during production incidents, full-resolution data available for researching recent outages and writing postmortems, and the ability to analyze <a id="ref-id1745"></a><a id="ref-id1746"></a><a id="ref-id1747"></a>trends across years.
-->

HMD 设置收集的数据预算。这种预估通常会汇总事故之外无益的离散细节，例如生产工作的许多任务中哪些任务输出数据。这种汇总通常可以节省数量或更多，并大大提高交互查询的效率。HMD 通常保留存储器（小时），全分钟分辨率（周）的磁盘上预计算的数据，以及 30 分钟下采的分辨率（年）的磁盘上预先计算的数据。这种保留平衡了生产事故期间对交互式图表的有效查询需求，可用于研究近期服务中断和写事后复盘的全分辨率数据，以及分析<a id="ref-id1745"></a><a id="ref-id1746"></a><a id="ref-id1747"></a>年趋势的能力。

<!-- English original
<a id="sec-42"></a>
-->

<a id="sec-42"></a>

<!-- English original
### Adapting for the Future
-->

### 适应未来的需求

<!-- English original
Over time, the need to retain some data might change. As software or use cases evolve, new time series may be added (and may be retained horizontally) and other time series may lose importance. HMD maintains statistics on time-series use and phases out time series that are rarely or never used across several months. Time-series owners or stakeholders can ensure crucial but rarely accessed data remains available. As a result, monitoring resources are spent on the most useful data and reclaimed for other uses when not needed any more.
-->

随着时间的推移，保留一些数据的必要性可能会发生变化。随着软件或使用案例的发展，新的时间序列可能会被添加（并且可能横向保留），其他时间序列可能会失去重要性。HMD 保留关于时序使用和淘汰时间序列的统计数据，这些统计在几个月内很少使用或从未使用。时间序列所有者或利益相关方可以确保关键但很少获得的数据仍然可用。因此，监控资源被用在最有用的数据上，在不再需要时再用于其他用途。

<!-- English original
In addition, for services that have more specific needs (e.g., longer retention periods required for compliance), service owners can set up data retention periods themselves. This involves using a domain-specific language (DSL) to configure retention policies for their services. It’s typically done for service-specific time series or, in some cases, to increase temporal resolution or extend the retention horizon. The service owners are in charge of ensuring that they have sufficient monitoring quota available for this data. Without enough quota, the data <a id="ref-id1748"></a>retention horizon might be reduced, or data collection might be suspended entirely.
-->

此外，对于有更具体需要的服务（如合规所需的较长的保留期），服务所有人可以自己设定数据保留期。这涉及使用特定域语言（DSL）来配置其服务的保有政策。通常是为了特定服务时间序列，或者在某些情况下，为了增加时间分辨率或者延长保留范围。服务所有人负责确保为这些数据提供足够的监控配额。如果没有足够的配额，数据<a id="ref-id1748"></a>保留范围可能会缩小，或者数据收集可能完全中止。

<!-- English original
<a id="sec-43"></a>
-->

<a id="sec-43"></a>

<!-- English original
## Observability Data: Privacy, Compliance and Security Concerns
-->

## 可观测性数据涉及的隐私、合规与安全问题

<!-- English original
Managing observability<a id="ref-id1749"></a><a id="ref-id1750"></a> data, especially customer information, requires strict regulatory compliance, robust data categorization, and compliance-by-design principles. This process includes navigating privacy regulations in different jurisdictions around the world, classifying data by sensitivity, and implementing strong access controls. It is also important to ensure end-to-end privacy and security across the observability stack, from in-memory data in workloads to data exported to other systems, while preventing oversharing by enforcing centralized clients and policies.
-->

管理可观测性 <a id="ref-id1749"></a> <a id="ref-id1750"></a> 数据，特别是客户信息，需要严格监管合规，严格数据分类，并逐项设计原则。这一过程包括在世界各地不同管辖区导航隐私条例，按敏感性对数据进行分类，以及实施严格的访问控制。还必须确保端到端的隐私和安全贯穿可观测性堆，从工作量中的内存数据到输出到其他系统的数据，同时通过强制实施集中客户和政策防止过度共享。

<!-- English original
<a id="sec-44"></a>
-->

<a id="sec-44"></a>

<!-- English original
### Compliance with Regulatory Requirements
-->

### 遵守监管要求

<!-- English original
Any data collected from or about customers, including observability data, is subject to security and privacy compliance regulations such as the European Union’s General Data Protection Regulation (GDPR) and the California Consumer Privacy Act (CCPA). User data may also be subject to additional contractual obligations. It is critical that organizations review applicable regulations before collecting any user data, periodically review the regulations, and update data handling policies as needed.
-->

从客户收集或涉及客户的任何数据，包括可观测性数据，都必须遵守安全和隐私遵守条例，如欧洲联盟的一般数据保护条例（GDPR）和加利福尼亚消费者隐私法（CCPA）。用户数据还可能须承担额外的合同义务。各组织在收集用户数据之前审查适用的条例，定期审查条例，并视需要更新数据处理政策，这一点至关重要。

<!-- English original
<a id="sec-45"></a>
-->

<a id="sec-45"></a>

<!-- English original
### Data Categorization
-->

### 数据分类

<!-- English original
Datasets <a id="ref-obs_mandat_cat"></a><a id="ref-dat_cata"></a><a id="ref-custdat_man"></a>should be classified based on their sensitivity level, and this classification should be propagated through all paths where the data can be processed or stored. Applying metadata to data for governance purposes is a foundational practice. Google annotates all data, including observability data, according to whether it contains customer data.
-->

<a id="ref-obs_mandat_cat"></a> <a id="ref-dat_cata"></a> <a id="ref-custdat_man"></a> 数据集应当根据其敏感度进行分类，这种分类应当通过所有可以处理或存储数据的路径进行传播。将元数据应用于数据用于治理是一种基础做法。Google 根据是否包含客户数据，对所有数据进行注释，包括可观测性数据。

<!-- English original
Examples of observability data that can generally be attributed as not containing customer data include:

- Internal job health metrics, such as CPU utilization and RAM utilization
- Incoming/outgoing rates of RPCs between internal jobs
- Error rates of internal jobs
- Availability and latency SLIs
-->

可观测性 通常可归结为不包含客户数据的数据的例子包括：

- 内部工作健康衡量标准，如 CPU 利用率和 RAM 利用率
- 内部工作之间 RPCs 的来/出比率
- 内部工作错误率
- 可用性 和 延迟 SLI

<!-- English original
Examples of observability data that likely contains customer data include:

- Any of the data types listed previously when collected about a customer’s job
- Usage rates of features
- Detailed logs (e.g., error logs, request logs, audit logs, transaction logs)
-->

可观测性 可能包含客户数据的数据的例子包括：

- 以前收集客户工作数据时列出的任何类型
- 特性使用率
- 详细日志（如错误日志、请求日志、审计日志、交易日志）

<!-- English original
When observability data is collected directly from a customer’s input, that data is also considered customer data.
-->

可观测性数据直接从客户输入中收集时，该数据也被视为客户数据。

<!-- English original
Take care when classifying aggregated sets of data based on customer behaviors. Ensure that data collected about aggregated user behaviors is sufficiently anonymous. It may not be enough to simply store the data without customer identifiers. For example, if you are storing “anonymous” usage data per region but have only one customer in a particular region, the data in that region is not anonymous because it can all be attributed to that single customer.
-->

在根据客户行为分类汇总数据集时要注意。确保收集的关于用户行为汇总的数据足够匿名。仅仅储存没有客户识别码的数据可能是不够的。例如，如果按区域存储“匿名”使用数据，但某一区域只有一个客户，则该区域的数据并非匿名，因为所有数据都可能归结于该单一客户。

<!-- English original
However, classifying an entire dataset as sensitive for data governance can be problematic, as it often imposes stringent restrictions based on the most sensitive data present within it. A more granular classification of specific data fields is frequently necessary. For instance, Google currently categorizes its entire telemetry dataset as containing customer data. Yet, this same dataset includes both internal metrics (i.e., telemetry on job performance without customer association) and actual customer data, without a clear differentiation. This categorization forces the entire storage system to be treated with the highest level of customer data classification. Any tools relying on this data, such as those providing alerting for internal systems or offering enhanced monitoring services to partner customers who have granted access to their data, must adhere to the same strict standards as the most sensitive customer data.
-->

然而，将整个数据集归类为对数据治理敏感的数据集可能会有问题，因为数据治理往往根据其中最敏感的数据施加严格的限制。经常需要更精确地对具体数据领域进行分类。例如，Google 目前将其整个遥测数据集归类为包含客户数据。然而，这一数据集既包括内部计量（即没有客户关联的工作业绩遥测），也包括实际客户数据，没有明显的区分。这种分类迫使整个存储系统得到最高水平的客户数据分类处理。任何依靠这些数据的工具，如提供告警内部系统或向已准予查阅其数据的伙伴客户提供强化监控服务的工具，都必须遵守与最敏感的客户数据相同的严格标准。

<!-- English original
Ideally, the observability tool should support fine-grained access control lists (ACLs) that let you control the data governance for specific slices of your dataset. If it doesn’t, consider splitting your dataset manually into separate observability “shards,” each with its own annotation and governance level. Different shards for different data types may be a hard requirement in systems that are required to comply with the EU Digital Markets Act Article 5(2), which prohibits large firms from combining personal data across core platform <a id="ref-id1751"></a><a id="ref-id1752"></a><a id="ref-id1753"></a>services (such as across YouTube and Search).
-->

理想情况下，可观测性工具应该支持精细的访问控制列表（ACLs），允许您控制您数据集特定片段的数据治理。如果它不这样做，考虑将您的数据集手工分割成单独的可观测性 “硬盘 ” ，每一个都有自己的注释和治理水平。不同数据类型的不同硬块可能是遵守 EU 数字市场法第 5（2）条要求的系统的一个硬要求，该条禁止大公司将个人数据跨核心平台<a id="ref-id1751"></a><a id="ref-id1752"></a><a id="ref-id1753"></a>服务（如跨 YouTube 和搜索）进行合并。

<!-- English original
<a id="sec-46"></a>
-->

<a id="sec-46"></a>

<!-- English original
### Compliance by Design
-->

### 在设计中落实合规要求

<!-- English original
Observability data <a id="ref-obs_mandat_regcomp"></a><a id="ref-dat_comp"></a>should be compliant and secure by default and by design, especially when handling customer data. This section will discuss how to proactively incorporate privacy, security, and compliance concerns in the design process to avoid systems that are fundamentally incompatible with data handling needs.
-->

可观测性 数据 <a id="ref-obs_mandat_regcomp"></a> <a id="ref-dat_comp"></a> 默认和设计时应当符合要求和安全，特别是在处理客户数据时。本节将讨论如何在设计过程中主动地将隐私、安全和合规方面的关切纳入，以避免与数据处理需求根本不符的系统。

<!-- English original
<a id="sec-47"></a>
-->

<a id="sec-47"></a>

<!-- English original
#### Data minimization
-->

#### 数据最小化

<!-- English original
Collect only the minimum amount of observability data required for legitimate business purposes. Regularly audit the data being collected and remove signals that are no longer needed. When collecting customer data or PII, apply data redaction to further protect this data during troubleshooting.
-->

只收集合法商业目的所需的最低可观测性数据。定期审核所收集的数据，清除不再需要的信号。在收集客户数据或 PII 时，应用数据编辑功能，在排除故障时进一步保护此数据。

<!-- English original
<a id="sec-48"></a>
-->

<a id="sec-48"></a>

<!-- English original
#### Data locale
-->

#### 数据所在地

<!-- English original
Some jurisdictions require that data written with the intent of being stored in a particular location must stay in that location. Proactively consider how to build in guarantees that the data will stay within its region for its entire lifecycle (at rest, in use, and in transit). As an added benefit, systems that use regional patterns and rollouts across the board are less susceptible to risk vectors that can cause a global outage.
-->

有些法域要求，为储存在某一地点而写成的数据必须留在该地点。积极考虑如何保证数据在整个生命周期（休息、使用和过境）将留在本区域。作为另一个好处，使用区域模式和全面推出的系统较不易受到风险载体的影响，从而造成全球风险服务中断。

<!-- English original
<a id="sec-49"></a>
-->

<a id="sec-49"></a>

<!-- English original
#### Data wipeout
-->

#### 数据清除

<!-- English original
Similar to other storage systems, observability must incorporate mechanisms to delete data that is no longer required for legitimate business purposes. For example, Google Cloud publishes specific [policies for data deletion](https://oreil.ly/n_jvP). In observability, these policies are implemented by imposing maximum retention policies on datasets containing customer data:
-->

与其他存储系统类似，可观测性必须包含删除合法商业目的不再需要的数据的机制。例如 Google Cloud 出版具体[数据删除政策](https://oreil.ly/n_jvP)。可观测性 这些政策的实施是通过对包含客户数据的数据集实行最大限度的保留政策：

<!-- English original
**Traces and text logs**
-->

**追踪和文本日志**

<!-- English original
These represent the most sensitive data, closer to the individual operation being executed, and are immediately deleted after a limited retention period.
-->

这些是最敏感的数据，更接近正在执行的个别行动，在有限的保留期之后立即删除。

<!-- English original
**Structured logs**
-->

**结构化日志**

<!-- English original
These can be retained for longer periods if a proper retention plan justifies their need, subject to per-customer deletion policies, similar to other data.
-->

如果适当的留存计划证明有必要保留这些资产，这些资产可以保留更长的时间，但需遵守与其他数据类似的按客户分列的删除政策。

<!-- English original
**Time series**
-->

**时间序列**

<!-- English original
Multiple policies can apply to time series. Fine-grained data is limited to short retention periods to meet observability needs and other legal requirements. However, aggregated, anonymized data can be retained for longer periods with clear justification for its business purpose.
-->

多种政策可以适用于时间序列。精细的精细数据仅限于短的留存期以满足可观测性需求和其他法律要求。然而，总的、匿名的数据可以保留更长的时间，但明确说明其业务目的。

<!-- English original
<a id="sec-50"></a>
-->

<a id="sec-50"></a>

<!-- English original
#### Access control
-->

#### 访问控制

<!-- English original
Controlling access to <a id="ref-id1754"></a>observability data through ACLs is crucial. An effective observability system must balance data protection with the necessary accessibility for effective observability journeys.
-->

控制对<a id="ref-id1754"></a>可观测性数据到 ACLs 的获取至关重要。一个有效的可观测性系统必须平衡数据保护与有效可观测性旅程的必要无障碍。

<!-- English original
Security by design is a recommended standard for observability systems. This standard involves providing a default set of ACLs based on common patterns and data classification. These ACLs should be adjustable, allowing for stricter controls if data sensitivity requires, or looser controls based on external factors such as customer agreements. For access to more sensitive data, an ACL may require multiparty approvals before access is granted to ensure that the data is accessed only with a valid business justification.
-->

设计上的安全性是可观测性系统的建议标准。这个标准涉及根据共同模式和数据分类提供一套默认 ACLs。这些 ACLs 应该可以调整，如果数据灵敏度需要，允许更严格的控制，或者基于客户协议等外部因素的更松散的控制。对于更敏感的数据的访问，ACL 可能需要多方批准才能获准访问，以确保只有有有效的商业理由才能访问数据。

<!-- English original
Since observability data is often joined across datasets, refactoring large ACLs poses a risk of unintentionally cutting off critical access. Therefore, it’s best practice to design a granular ACL system from the outset. This system should be designed to accommodate an increasing number of ACLs rather than an increasing number of members within a single ACL, thereby minimizing future refactoring risks and complexity.
-->

由于可观测性数据经常跨数据集合并，重构大 ACLs，有无意切断关键访问的风险。因此，从一开始设计一个颗粒体 ACL 系统是最佳的做法。该系统的设计应顾及人数不断增加的 ACLs，而不是在单一 ACL 之内增加成员，从而尽量减少今后产生风险和复杂性。

<!-- English original
<a id="sec-51"></a>
-->

<a id="sec-51"></a>

<!-- English original
#### Encrypted data
-->

#### 加密数据

<!-- English original
It’s essential to <a id="ref-id1755"></a>encrypt sensitive observability data, including logs and traces, with the same security measures as other customer data, since user information can be inferred from telemetry. While cloud providers offer automatic encryption, customer-managed encryption keys (CMEK) give you direct control over your encryption keys. This is important for meeting compliance requirements and improving security. For services with highly sensitive data, it’s recommended to offer CMEK capabilities, allowing <a id="ref-id1756"></a><a id="ref-id1757"></a>customers to manage the keys that encrypt their own telemetry data.
-->

关键是<a id="ref-id1755"></a>加密敏感可观测性数据，包括日志和痕迹，具有与其他客户数据相同的安全措施，因为用户信息可以从遥测中推断出来。虽然云提供商提供自动加密，但客户管理的加密密钥（CMEK）会直接控制你的加密密钥。这对于满足遵守要求和改善安全十分重要。对于具有高度敏感数据的服务，建议提供 CMEK 能力，允许<a id="ref-id1756"></a><a id="ref-id1757"></a>客户管理加密自己遥测数据的密钥。

<!-- English original
<a id="sec-52"></a>
-->

<a id="sec-52"></a>

<!-- English original
### E2E Observability Privacy and Security Considerations
-->

### 端到端可观测性的隐私与安全考虑

<!-- English original
When considering <a id="ref-observ_secpriv_ete"></a><a id="ref-sec_obsrv_ete"></a><a id="ref-priv_obsrv_ete"></a>privacy and security for observability, it is crucial to carefully handle data across all components of the observability stack. Focusing solely on data storage can leave several areas vulnerable:
-->

在考虑<a id="ref-observ_secpriv_ete"></a><a id="ref-sec_obsrv_ete"></a><a id="ref-priv_obsrv_ete"></a> 可观测性的隐私和安全性时，关键是仔细处理可观测性堆栈所有组件的数据。仅仅注重数据存储可能使若干领域处于弱势：

<!-- English original
**In-memory data on local clients**
-->

**当地客户的内存数据**

<!-- English original
Data present in the memory of local clients could be extracted. For instance, OpenTelemetry offers methods for users to fetch in-memory data, which in theory could be used to reconstruct telemetry.
-->

可以提取本地客户记忆中的数据。例如，OpenTeleometry 为用户提供了获取内存数据的方法，理论上可以用来重建遥测。

<!-- English original
**Data routing via collectors**
-->

**通过收集器的数据路径**

<!-- English original
It is technically possible for collectors (such as OTel collectors) to retrieve observability data and route it to additional sources.
-->

收集者（如 OTel 收集者）在技术上可以检索可观测性数据并将其引向其他来源。

<!-- English original
**Oversharing in large organizations**
-->

**大型组织过度分摊**

<!-- English original
While broad sharing of telemetry data can reduce time to mitigation in large organizations, it has the potential to expose data more widely than necessary.
-->

虽然广泛分享遥测数据可以减少大型组织减缓工作的时间，但有可能使数据被更广泛地曝光，而并非必要。

<!-- English original
Some of these risks can be mitigated by having a centralized client for observability, such as the OTel SDK, that dictates policies and supported functionalities across the whole company. Using a single, verifiable SDK offers users the necessary functionality for data annotation while helping enforce data policies. Google additionally utilizes a software supply chain verification mechanism ([Binary Authorization for Borg](https://oreil.ly/156lB), or BAB) to guarantee that production binaries originate from a verifiable source, enabling central teams to verify compliance and implement mechanisms that permit centralized policy enforcement. Ideally, a dedicated team would oversee development of this client company-wide, ensuring the observability code is thoroughly vetted.
-->

其中一些风险可以通过为可观测性设置一个集中客户端来缓解，例如 OTelSDK，它支配了整个公司的政策和支持的功能。使用单一的，可核查的 SDK 为用户提供了数据注释的必要功能，同时帮助执行数据政策。Google 进一步利用软件供应链核查机制（[Borg 的二进制授权](https://oreil.ly/156lB)，或 BAB），保证生产二进制来源于可核查的来源，使中央团队能够核查遵守情况，并实施允许集中政策执行的机制。理想的情况是，专门团队将监督整个公司客户的发展，确保可观测性代码得到彻底审查。

<!-- English original
Centralized policies are helpful to ensure consistent data handling across all clients. These might include:
-->

集中政策有助于确保所有客户持续处理数据。可能包括：

<!-- English original
**Restricted debug endpoint access**
-->

**限制调试端点访问**

<!-- English original
Debug endpoints in each client should be accessible only by the owning team, following the principle of least privilege.
-->

每个客户端的调试端点只能由自有团队访问，遵循最少特权的原则。

<!-- English original
**Encrypted data in transit**
-->

**过境中加密数据**

<!-- English original
Communication channels between clients and centralized observability tooling should be encrypted, preventing unauthorized clients from writing observability data. As with data at rest, consider using CMEK for sensitive data such as logs and traces.
-->

客户端与集中式可观测性工具端之间的通信渠道应当加密，防止未经授权的客户端写入可观测性数据。如同休息时的数据一样，考虑使用 CMEK 来获取诸如日志和痕迹等敏感数据。

<!-- English original
**Artifact verification**
-->

**人工核查**

<!-- English original
Mechanisms like BAB, the Notary Project, and Sigstore provide a paper trail linking a production binary to the code deployed and the changes that led to a particular operation.
-->

诸如 BAB，公证项目，和 Sigstore 等机制提供了一个纸质线索，将生产二进制与部署的代码以及导致特定操作的改变联系起来。

<!-- English original
**Handshake protocol**
-->

**握手协议**

<!-- English original
A handshake protocol between the client and server can improve performance and prevent the client from sending data if the server is not properly configured with the appropriate security protections (avoiding inadvertent data writes).
-->

如果服务器配置不当，没有适当的安全保护（避免无意中写数据），客户端与服务器之间的握手协议可以提高性能，阻止客户端发送数据。

<!-- English original
Despite rigorous controls, accidental exposure of protected data within observability systems is a risk. Therefore, observability solutions should actively monitor written data, detect policy nonconformance, and offer swift mechanisms for data removal. Regular testing of these solutions is crucial to ensure their effectiveness, mirroring practices for backups and other <a id="ref-id1758"></a><a id="ref-id1759"></a><a id="ref-id1760"></a>critical operations.
-->

尽管有严格的控制，但意外暴露在可观测性系统内受保护的数据是一种风险。因此，可观测性解决方案应积极监控书面数据，发现政策不符合规定，并提供快速的数据删除机制。对这些解决方案进行定期测试对于确保其有效性至关重要，可以反映备份和其他<a id="ref-id1758"></a><a id="ref-id1759"></a><a id="ref-id1760"></a>关键操作的做法。

<!-- English original
<a id="ref-ch09_variation_based_monitoring_and_statistics"></a>
-->

<a id="ref-ch09_variation_based_monitoring_and_statistics"></a>

<!-- English original
<a id="sec-53"></a>
-->

<a id="sec-53"></a>

<!-- English original
## Variation-Based Monitoring and Statistics
-->

## 基于变化的监控与统计分析

<!-- English original
Monitoring systems provide an imperfect, sampled view of a service’s health. The data we collect is a stream of discrete measurements that we *hope* accurately represents the continuous, complex reality of a distributed system. Statistics is the formal mathematical framework that allows us to interpret this imperfect data (helping us ensure that [hope is not a strategy](https://sre.google/sre-book/introduction)).
-->

监控系统提供了一个不完善的、抽样的关于服务健康的观点。我们收集的数据是一组离散测量数据，我们*预告*准确代表了一个分布式系统的连续，复杂的现实。统计是正式的数学框架，使我们能够解释这种不完善的数据（帮助我们确保[希望不是战略](https://sre.google/sre-book/introduction)）。

<!-- English original
This section discusses how to think statistically about monitoring data. We will cover the inherent limitations of this data and introduce a robust, statistics-based method for alerting that can significantly improve the signal-to-noise ratio of your paging systems.
-->

本节讨论如何从统计角度思考监控数据。我们将涵盖这些数据的固有局限性，并为告警引入一个强有力的、基于统计的方法，从而可大大改善您的呼声系统的信号与噪音比例。

<!-- English original
<a id="sec-54"></a>
-->

<a id="sec-54"></a>

<!-- English original
### The Imperfect Lens of Monitoring
-->

### 监控视角的局限

<!-- English original
All monitoring data <a id="ref-id1761"></a>is only an imperfect representation of a system’s state. The process of sampling, collecting, and aggregating data necessarily involves information loss.
-->

所有监控数据<a id="ref-id1761"></a>只是系统状态的不完美表现。数据的取样、收集和汇总过程必然涉及信息损失。

<!-- English original
Consider request latency. A service might handle thousands of requests per second. Measuring and storing the exact latency for every single request would be prohibitively expensive. Instead, we typically work with aggregated data. A common practice is to bucket requests by latency to build a histogram. We are trading perfect fidelity for a more compact, tractable representation of the latency distribution.
-->

考虑请求 延迟。服务可能处理每秒数千项请求。衡量和储存每个请求的准确性延迟将极为昂贵。相反，我们通常使用汇总数据。一种常见的做法是用桶式请求延迟来构建直方图。我们以完美的忠诚来换取更紧凑，更能调和的延迟 分配。

<!-- English original
The same is true for temporal aggregation. A metric showing CPU load per second gives a finer-grained view than one showing the per-minute average, but even per-second data smooths over utilization spikes that might occur on a millisecond timescale.

> **Tip**
>
> Monitoring data is a set of clues, not a perfect record of what happened in production. Statistics allows us to reconstruct a likely picture of reality from these clues. This mindset shift is essential for interpreting monitoring data correctly.
-->

时间聚合也是如此。一种度量显示 CPU 每秒载荷比一个显示每分钟平均值的度量显示更细，但即使是每秒数据也会比可能在毫秒时间尺度上发生的利用率峰值平滑。

> **提示**
>
> 监控数据是一组线索，并非生产过程中发生的完美记录。统计让我们能够从这些线索中重新描绘出可能的现实。这种心态的转变对于正确解释监控数据至关重要。

<!-- English original
<a id="sec-55"></a>
-->

<a id="sec-55"></a>

<!-- English original
### Understanding the Limits: Cardinality and Noise
-->

### 理解基数与噪声带来的限制

<!-- English original
As discussed earlier <a id="ref-id1762"></a>in this chapter, one of the most significant challenges in monitoring is managing the sheer volume and dimensionality of data. A desire for granular insight can lead to an explosion in metric cardinality. For example, if you track request errors and break them down by datacenter, cluster, job, RPC method, and client version, the number of time series can become unmanageable. While this level of detail is invaluable for ad hoc debugging, it is a poor foundation for an alerting system.
-->

如本章前述<a id="ref-id1762"></a>，监控方面最重大挑战之一是管理数据的数量和维度。渴望颗粒状的洞察力会导致公制红宝石爆炸。例如，如果跟踪请求错误，并按数据中心，集群，工作，RPC 方法，和客户端版本来细分，则时间序列的数字就可能变得无法管理。虽然这种详细程度对于临时调试来说是宝贵的，但它是一个告警系统的一个薄弱的基础。

<!-- English original
Imagine a simple alerting rule: “Page if the error count for any single client version exceeds 10 per minute.” If you have thousands of client versions, many of which have very low traffic, random fluctuations will regularly trigger this alert. A client that sends only 20 requests in a minute and experiences a single transient network error has a 5% error rate, which might look alarming in isolation. However, this event is likely statistical noise, not a real problem. An engineer paged for this event will quickly learn to ignore it, degrading the value of the entire alerting system.
-->

想象一个简单的告警规则：“如果任何单一客户端版本的错误计数超过每分钟 10 个。” 如果你有成千上万个客户端版本，其中许多版本流量非常低，随机波动将经常触发这个告警。一个在一分钟内只发出 20 个请求，并且经历一个单一瞬间网络错误的客户端有 5%的误差率，这在孤立中可能显得令人震惊。然而，这一事件很可能是统计噪音，而不是一个真正的问题。此次活动的一个工程师呼唤会很快学会忽略它，贬低整个告警系统的价值。

<!-- English original
Statistical thinking becomes critical at this point. Instead of alerting on raw counts for high-cardinality dimensions, you must alert on statistically significant deviations. You need a method that can distinguish between a low-traffic client experiencing a blip and a high-traffic client showing a small but meaningful increase in its baseline error rate.
-->

统计思维此时变得至关重要。而不是告警高基数维度的原始计数，你必须告警统计学上显著的偏差。您需要一种方法，能够区分一个遇到 blip 的低流量客户端和显示其基线错误率有小但有意义的上升的高流量客户端。

<!-- English original
<a id="sec-56"></a>
-->

<a id="sec-56"></a>

<!-- English original
### Alerting with the Binomial Distribution
-->

### 利用二项分布设置告警

<!-- English original
Many of the events you <a id="ref-mon_alrt_bidist"></a><a id="ref-alrt_bidist"></a><a id="ref-binomdist_alrt"></a>monitor can be modeled as a sequence of independent attempts, each with a binary outcome: success or failure. A request either succeeds or fails. A query is either fast or slow (relative to a deadline). This type of <a id="ref-id1763"></a>event is known as a *Bernoulli trial*.
-->

许多事件你<a id="ref-mon_alrt_bidist"></a><a id="ref-alrt_bidist"></a><a id="ref-binomdist_alrt"></a>可以模拟为独立尝试的序列，每个过程都有二进制结果：成败。请求要么成功要么失败。查询要么快速，要么缓慢（与最后期限有关）。这种<a id="ref-id1763"></a>事件被称为*Bernoulli 案的审判*。

<!-- English original
When we observe *n* such trials (e.g., *n* requests in a one-minute window), the total number of failures, *k*, follows a binomial distribution, assuming the probability of failure, *p*, is constant for each trial. A service’s SLO could provide a target value for this probability *p*. For example, an availability SLO of 99.9% implies a target failure probability of *p* = 0.001.
-->

当我们观察*n 时*这样的试验（例如*n 时*在一分钟窗口中的请求）时，失败的总数*克国*，会遵循二元分布，假设失败的概率*页：1*，每一次试验都是不变的。一个服务 SLO 可以为这个概率提供目标值*页：1*。例如，一个可用性 SLO 的 99.9%意味着目标故障概率为*页：1*=0.001。

<!-- English original
This statistical model separates the signal from the noise and limits alerting to situations where you are confident that the number of errors you observe is due to a change in the system’s behavior rather than noise alone. This model is a significant improvement over simple, static thresholds (e.g., “alert if errors &gt; 10”), which are often too noisy.
-->

这个统计模型将信号与噪音区分开来，并将告警限制在您确信观察到的错误数量是由于系统行为改变而不是仅噪音造成的。这种模型比简单的静态阈值（例如“告警 如果错误 & gt； 10”）有显著的改进，因为错误往往太吵。

<!-- English original
In practice, a [binomial proportion confidence interval](https://oreil.ly/PgAky) is a tool you can use to come up with a practical alerting threshold. Based on the number of observed trials (*n*) and failures (*k*), this method calculates a confidence interval for the error probability.
-->

在实践中，一个[二进制置信度间隔](https://oreil.ly/PgAky)是一个工具，可以用来提出一个实用的告警阈值。根据观测到的试验次数（*n 时*）和失败次数（*克国*），这种方法计算出误差概率的置信间隔。

<!-- English original
The alerting logic then becomes:

1. Define your unacceptable error rate, *p<sub>slo</sub>*, based on your SLO.
2. In each time interval, observe the number of requests (*n*) and the number of failures (*k*).
3. Calculate the confidence interval for the true failure rate, *p*.
4. Page only if the *lower bound* of this confidence interval is greater than your unacceptable error rate, *p<sub>slo</sub>*.
-->

告警 逻辑就变成了：

1. 基于您的 SLO 定义您不可接受的错误率 *p <sub>slo</sub> （中文（简体） ）。*。
2. 在每个时间间隔中，观察请求数（*n 时*）和失败数（*克国*）。
3. 计算真实故障率的置信间隔，*页：1*。
4. 页面只当此置信间隔的*下绑定*大于您不可接受的错误率，*p <sub>slo</sub> （中文（简体） ）。* 。

<!-- English original
This logic fires an alert when you are confident that the true error rate is worse than your SLO allows. It automatically accounts for variations in traffic and will eliminate many errors at low traffic rates.
-->

此逻辑在您确信真实错误率比您 SLO 允许的更差时，将发出一个 告警。它将自动说明交通量的变化，并将消除许多低交通率的错误。

<!-- English original
This minimalist example illustrates how you can use statistics to take into account imperfections in the data (in this case, limited sample size) to make an inference about the actual behavior of the system.
-->

这个最小化的例子说明了你如何利用统计来考虑数据中的不完善之处（在此情况下，是有限的样本大小）来推断系统的实际行为。

<!-- English original
[Figure 9-7](#ref-ch09_fig07) illustrates how using tools from statistics can help create a rule that is more resilient to a certain, well-defined category of noise. It shows how an error rate (in blue) can vary and cross an alerting threshold due to noise several times without causing an alert to fire. The alerting is actually driven by the more conservative denoised version of the error rate (in green), calculated with the lower end of a binomial proportion confidence interval. When a statistically significant change in behavior occurs at the dotted vertical line, the denoised binomial signal crosses the alerting threshold and triggers the alert.
-->

[图 9-7](#ref-ch09_fig07) 说明使用来自统计的工具如何有助于创建一条对特定，定义明确的一类噪音具有更强韧性的规则。它显示一个误差率（以蓝色表示）如何因噪音多次而变化并跨越告警阈值，而不会引起告警的射击。告警实际上是由比较保守的去诺化版本的误差率（以绿色表示）驱动，用二元比例置信间隔的下端计算。当点状垂直线上发生统计上显著的行为变化时，去诺化二元信号会越过告警阈值，并触发告警。

<!-- English original
<a id="ref-ch09_fig07"></a>
![Graph showing error rates with observed data in blue and a de-noised signal in green. The graph illustrates how the de-noised signal crosses the alerting threshold at a statistically significant change indicated by a vertical line, triggering an alert.](assets/sre2_0907.png)
-->

<a id="ref-ch09_fig07"></a>
![图表显示的是蓝色和绿色的观测数据误差率，图表显示的是垂直线显示的、在统计上显著变化时，去噪信号如何跨越告警阈值，触发了告警。](assets/sre2_0907.png)

<!-- English original
**Figure 9-7. Alerting with binomial proportion confidence intervals**
-->

**图 9-7. 告警，双方比例置信间隔**

<!-- English original
<a id="sec-57"></a>
-->

<a id="sec-57"></a>

<!-- English original
### Composing SLOs
-->

### 组合 SLO

<!-- English original
The binomial alerting <a id="ref-id1764"></a><a id="ref-id1765"></a><a id="ref-id1766"></a>strategy <a id="ref-slo_compstrat"></a>we just presented focuses on a single service. Here, we’ll explore how similar principles can be applied across different services, and in particular, how one can propose realistic SLOs based on the guarantees provided by their dependencies.
-->

二元告警 <a id="ref-id1764"></a> <a id="ref-id1765"></a> <a id="ref-id1766"></a> 策略<a id="ref-slo_compstrat"></a> 我们刚刚提出的重点就是单一服务。如何在不同的服务中运用类似的原则，尤其是如何根据依赖性提供的保障提出现实的 SLO。

<!-- English original
<a id="sec-58"></a>
-->

<a id="sec-58"></a>

<!-- English original
#### Reasoning about dependencies
-->

#### 分析依赖关系

<!-- English original
When your service calls a dependency, that dependency’s performance directly impacts your ability to meet your own SLOs. To set realistic goals for your service, it is helpful to have a mathematical model to reason about the reliability of your dependencies. A common but flawed shortcut is to simply sum the error budgets of dependencies, but this method is often unrealistic. A more robust model is to understand how your service’s workflow interacts with its dependencies and how their reliability combines to affect your own. The calculations depend on the reliability of the dependencies themselves, and on the correlations between the failure modes of the dependencies.
-->

当服务称为依赖时，该依赖的性能会直接影响您满足自己的能力 SLO。为了为您服务设定现实的目标，有一个数学模型来解释您依赖的可靠性是很有帮助的。一个常见但有缺陷的捷径是简单地将错误预算的依赖性相加，但这种方法往往不现实。更强健的模型是了解您服务的工作流程如何与其依赖关系互动，以及其可靠性如何结合影响您自己的工作流程。计算取决于依赖本身的可靠性，以及依赖性失败模式之间的关联。

<!-- English original
<a id="sec-59"></a>
-->

<a id="sec-59"></a>

<!-- English original
#### Multiple fail-close dependencies
-->

#### 多个故障时关闭的依赖项

<!-- English original
Consider a service that processes a user request by making two sequential calls: first to Service B, and then to Service C. For the user’s request to succeed, the calls to both B and C must succeed. This pattern is common—for instance, in services that read data from one backend and write it to another.
-->

考虑通过进行两个顺序电话处理用户请求的服务：先是服务 B，然后是服务 C。用户的要求要成功，B 和 C 的通话都必须成功。这种模式是常见的，例如，在从一个后端读取数据并写到另一个后端的服务中。

<!-- English original
In this scenario, the availability of your service is *lower* than the availability of any single dependency. Each new service in the chain adds another potential point of failure. If Service B has an 80% availability SLO and Service C has a 90% availability SLO, the best possible availability your service can achieve is only 72% (assuming the services fail independently; see [Appendix E](Appendix-E-The-Mathematics-of-Composing-SLOs.md#ref-appe)). This calculation sets a mathematical ceiling on your own SLO (at least for this simple pattern). Promising an SLO that is higher than what is mathematically possible, given your dependencies, sets your team up for failure. There are, however, methods to potentially improve your SLO by modifying your service’s call pattern. One such case is discussed next.
-->

在这种情景下，您服务的可用性比任何单一依赖的可用性要*下调*。链条中的每一项新服务都增加了另一个潜在的失败点。如果服务 B 有 80%可用性 SLO，服务 C 有 90%可用性 SLO，那么您所能达到的最好可用性是 72%（假设服务独立失败；见[附录 E](appendix-e-the-mathematics-of-composing-slos.md#ref-appe)）。这个计算法为您自己设定了数学上限 SLO（至少是这个简单的图案）。保证一个 SLO，比数学上可能达到的更高，考虑到你的依赖性，为你的团队的失败设置了基础。服务电话的调用模式也有所改变，从而可以改进您的 SLO。接下来将讨论其中一例。

<!-- English original
<a id="sec-60"></a>
-->

<a id="sec-60"></a>

<!-- English original
#### Increasing resilience with hedging
-->

#### 通过对冲请求增强韧性

<!-- English original
Sometimes, dependencies can be composed to improve fault tolerance. A common pattern is request hedging,<sup><a id="ref-id1767-marker"></a>[6](#ref-id1767)</sup> where a service sends the same request to two or more backends at the same time and uses the first successful response.
-->

有时，依赖性可以被组成来提高过失容忍度。一种常见的模式是对冲请求，<sup><a id="ref-id1767-marker"></a>[6](#ref-id1767)</sup>，即服务同时向两个或两个以上的后端发送相同的请求，并使用第一个成功的响应。

<!-- English original
If the overall operation fails only when *both* parallel calls fail, the combined availability can be substantially higher than that of the individual components. Using the previous examples of Service B (80% availability) and Service C (90% availability), a parallel hedging strategy could yield a theoretical availability of 98%. This strategy demonstrates how architectural choices in handling dependencies can have a massive impact on the reliability a service can offer.
-->

如果整个操作只有在*两者*并行调用失败时才会失败，则综合可用性可以大大高于单个组件的调用。利用先前的 Service B（80% 可用性）和服务 C（90% 可用性）的例子，对冲请求策略可以得出 98%的理论可用性。这项战略表明，在处理依赖性方面的建筑选择如何会对服务所能提供的可靠性产生巨大影响。

<!-- English original
<a id="sec-61"></a>
-->

<a id="sec-61"></a>

<!-- English original
#### The important caveat: Correlation
-->

#### 重要的注意事项：相关性

<!-- English original
These calculations rely on a key assumption: that the failures of your dependencies are statistically independent. In many real-world systems, this assumption doesn’t hold. Dependencies might share their own downstream dependencies (like a database or a lock service) or infrastructure (the same network fabric or datacenter). A failure in a shared component could cause both services to fail at the same time. Correlations in the failures play a complex role: they can make reliability worse (limiting the effectiveness of hedging), or improve it (e.g., regionally isolated<a id="ref-id1768"></a> failures leading to containment of failures).
-->

这些计算依赖于一个关键假设：即您依赖的失败在统计学上是独立的。在许多现实世界中，这个假设并不存在。附属单位可能分享自己的下游附属单位（如数据库或锁服务）或基础设施（同一网络结构或数据中心）。共用部分的失败可同时导致两种服务都失败。失败中的关联性起着复杂的作用：它们可以使可靠性更差（限制对冲请求的有效性），或者改进可靠性（例如，区域孤立<a id="ref-id1768"></a> 导致抑制失败的失败）。

<!-- English original
For worked examples of composed SLOs for both serial and parallel (with hedging) cases, see [Appendix E](Appendix-E-The-Mathematics-of-Composing-SLOs.md#ref-appe).
-->

成 SLO 的工件实例，既指系列案例，也指平行（有对冲请求）案例，见[附录 E](appendix-e-the-mathematics-of-composing-slos.md#ref-appe)。

<!-- English original
<a id="sec-62"></a>
-->

<a id="sec-62"></a>

<!-- English original
### Extending Confidence Intervals to Relative Metrics: Alerting on Latencies
-->

### 将置信区间扩展到相对指标：延迟告警

<!-- English original
The statistical methods <a id="ref-id1769"></a><a id="ref-id1770"></a><a id="ref-id1771"></a>discussed so far are powerful for metrics with a clear definition of “good” and “bad,” such as an error rate. But what about metrics like latency? How can we detect slow requests when there is no universal definition of “slow”? The execution time of any given query depends on many factors, such as the size of the data, the complexity of the request, and the overall system load. A one-second latency might be excellent for a simple lookup but terrible for a cached read. A fixed threshold (e.g., “alert on queries longer than eight hours”) is practically useless for detecting meaningful, real-time performance degradations.
-->

迄今讨论的统计方法<a id="ref-id1769"></a><a id="ref-id1770"></a><a id="ref-id1771"></a>对于“好”和“坏”的定义明确的衡量标准来说是强有力的，例如误差率。但衡量标准如何，比如延迟？在“缓慢”没有普遍定义的情况下，我们如何发现缓慢的请求？任何给定查询的执行时间都取决于许多因素，例如数据大小，请求的复杂性，以及整个系统负载。一秒延迟可能对于简单的浏览来说是极好的，但对缓存的读物来说是可怕的。固定阈值（例如，“告警对超过 8 小时的查询”）实际上对检测有意义的实时性能退化毫无用处。

<!-- English original
The solution is to move from absolute thresholds to relative ones. Instead of asking, “Is this query slow?” you should ask, “Is this query slower than it *usually* is?” If a query that has historically taken about six seconds suddenly starts taking longer, you have a strong signal of a potential problem. This approach uses a workload’s own history as a dynamic baseline, creating what is effectively an implicit SLO (see [“Implicit SLOs”](08-Service-Level-Objectives.md#ref-ch08_implicit_slos)).
-->

解决办法是从绝对阈值转向相对阈值。与其问“这个查询是否慢了？” 不如问“这个查询慢了它*通常*是慢了？” 如果一个历史上大约需要六秒钟的查询突然开始花费更长的时间，你就会有一个潜在的问题的强烈信号。这种方法将工作量本身的历史作为动态基线，从而创造了实际上隐含的 SLO（见[“非法 SLO”](08-service-level-objectives.md#ref-ch08_implicit_slos)）。

<!-- English original
To implement this solution at the scale of a large service, we group similar workloads into “cohorts.” A cohort is a cluster of queries that are expected to have similar performance characteristics. For example, we might group queries by RPC method, customer ID, or the general structure of the workload. The goal is to create cohorts that are large enough to provide a stable statistical signal but fine-grained enough to separate workloads with genuinely different behaviors. If a cohort is too small (too few workloads), then it’s likely to have large performance variance and low statistical power. Hence, care must be taken to choose cohorts that are coarse enough to cover the majority of workloads but fine enough to capture performance differences between cohorts.
-->

为了在大型服务的规模上实施这一解决方案，我们把类似的工作量分成“堆积 ”。一组问题是一个组，预期它们具有类似的性能特征。例如，我们可以按照 RPC 方法、客户 ID 或工作量的一般结构来分组查询。目标是建立足够大、能够提供稳定统计信号、但质量细腻、能区分行为真正不同的工作量的组群。如果一个群体太小（工作量太少），那么它就有可能存在巨大的性能差异和较低的统计能力。因此，必须注意选择足够粗糙、能够应付大部分工作量但足以反映各组之间业绩差异的组别。

<!-- English original
Once cohorts are defined, we establish a baseline performance profile for each one using its historical data (e.g., the average and standard deviation of latency over the last 30 days). We can then compare the performance of new incoming queries to the baseline for their respective cohort.
-->

一旦界定了组群，我们利用各自历史数据（例如，过去 30 天的平均差值和标准差延迟），为每个组确定一个基线性能概况。然后，我们可以将新收到的查询与各自组群的基准进行比较。

<!-- English original
This comparison allows us to create a powerful alerting system that detects service regressions by looking for an “excess” of outliers. If we suddenly see a significant fraction of queries in a cohort performing many standard deviations worse than the historical average, it is a strong indicator of a service regression.
-->

这种比较使我们能够建立一个强大的告警系统，通过寻找“过度”的外部源头来检测服务回归。如果我们突然看到一组人中很大一部分的查询，其许多标准差比历史平均水平差，这有力地表明服务倒退。

<!-- English original
Because this method measures a unitless, relative deviation (often called a “*z*-score”), it is directly comparable across different cohorts, and even across different products and services. This approach allows us to build a single, powerful regression detector that is sensitive to subtle but widespread performance degradations, without needing to manually define and maintain thousands of arbitrary latency thresholds.
-->

由于这种方法衡量的是无单位相对偏差（通常称为“*编号*-分数”），因此它在不同组别之间，甚至在不同产品和服务之间，是直接可比较的。这种方法使我们能够建立单一的，强大的回归探测器，对微妙但广泛的性能退化敏感，而不需要人工定义和维持数千个任意延迟阈值。

<!-- English original
For a more detailed discussion of this topic, see [Appendix F](Appendix-F-The-Mathematics-of-Latency-Alerting.md#ref-appf).
-->

关于这一专题的更详细讨论，见[附录 F](appendix-f-the-mathematics-of-latency-alerting.md#ref-appf)。

<!-- English original
<a id="ref-ch09_observability_and_ai"></a>
-->

<a id="ref-ch09_observability_and_ai"></a>

<!-- English original
<a id="sec-63"></a>
-->

<a id="sec-63"></a>

<!-- English original
## Observability and AI
-->

## 可观测性与 AI

<!-- English original
Rapid advancements in artificial <a id="ref-ai_promon"></a><a id="ref-promon_aicons"></a><a id="ref-mon_aicons"></a>intelligence present an opportunity to solve some business use cases that were not easily solvable before. At Google, our observability space is a prime candidate for this opportunity. Our systems are complex, with the interaction mesh growing in multidimensional complexity and increasing dependencies between subsystems. As we enrich our telemetry with more data sources, like logs and traces, the sheer volume of signals is increasing at a rate where traditional monitoring is no longer easily interpreted by humans in a reasonable time frame. At the same time, we need to deliver a higher level of service quality to meet customer needs. The result is an extremely rich and vast observability data lake—an ideal environment to use AI to derive meaningful and actionable insights. Specifically, AI has already proven to be particularly helpful in a few key areas: proactive monitoring through anomaly detection, toil reduction, and the generation of optimization insights.
-->

人工<a id="ref-ai_promon"></a><a id="ref-promon_aicons"></a><a id="ref-mon_aicons"></a>智能的快速进步为解决一些以前不容易溶解的商业使用案例提供了一个机会。Google，我们的可观测性空间是这个机会的主要候选者。我们的系统是复杂的，相互作用网因多层面的复杂性而增加，次级系统之间的依赖性也日益增加。随着我们通过更多的数据来源，如日志和痕迹，丰富我们的遥测，信号量的庞大增加速度，人类在合理的时间框架内不再容易解释传统监控。同时，我们需要提供更高水平的服务质量，以满足客户需求。结果是一个极其丰富和广阔的可观测性数据湖——一个理想的环境，可以使用 AI 来获得有意义和可操作的洞察力。具体而言，AI 已经证明在几个关键领域特别有帮助：通过异常探测进行主动监控，琐务减少，以及产生优化的见解。

<!-- English original
Historically, our approach to observability was reactive. We would create SLIs, define static SLOs, configure alerts, and build dashboards to visualize SLO performance. When an incident occurred, we would use these preconfigured dashboards to manually search for the precipitating factors and potential mitigations. In the best case, we would have playbooks for the issues we could have foreseen or had seen before. AI enables us to shift toward a more proactive model.
-->

从历史上看，我们对待可观测性的方法是被动的。我们将创建 SLI，定义静态 SLO，配置 告警，并构建仪表板，以可视化 SLO 性能。当发生事故时，我们将使用这些预设的仪表板进行人工搜索，以寻找催化因素和潜在的缓解。在最好的情况下，我们将会有关于我们本来可以预见或以前所看到问题的剧本。AI 使我们能够转向更主动的模型。

<!-- English original
<a id="sec-64"></a>
-->

<a id="sec-64"></a>

<!-- English original
### AI Approaches to Proactive Monitoring
-->

### 运用 AI 进行主动监控

<!-- English original
Proactive monitoring is a strategy that focuses on identifying and addressing potential problems before they cause disruptions. It heavily depends on the concept of anomaly detection. In practice, an incident represents a situation where a system deviated from a normal steady state enough to cause disruption. By continuously tracking key performance indicators and analyzing data for anomalies, we can take preventative actions to optimize performance, enhance reliability, and minimize downtime.
-->

主动监控是一项战略，其重点是在潜在问题造成干扰之前查明和解决这些问题。这在很大程度上依赖于异常探测的概念。实际上，一个事件代表着一个系统偏离正常稳定状态，足以造成破坏的情况。通过不断跟踪关键业绩指标和分析异常的数据，我们可以采取预防行动，优化性能，增强可靠性，并尽量减少停机时间。

<!-- English original
Instead of relying on humans to anticipate and preconfigure static dashboards for every possible incident (an impossible task), AI can generate ad hoc queries against different signals, which can then drive context-aware dashboards. Our anomaly detection mechanisms constantly analyze data, identifying subtle changes that might be a problem and surfacing insights to both the SRE team and our alerting systems that point directly to potential triggers. These mechanisms allow us to catch and mitigate incidents in their early stages, often before any significant impact has occurred.
-->

与其依靠人类来预测和预设每一次可能发生的事件（一项不可能的任务）的静态仪表板，AI 还可以针对不同的信号产生临时的查询，然后可以驱动了解上下文的仪表板。我们的异常探测机制不断分析数据，找出可能是一个问题的微妙变化，并向 SRE 团队和我们的告警系统展示直接指向潜在触发点的洞察力。这些机制使我们能够在早期阶段，常常在任何重大影响发生之前，抓住和减轻事件。

<!-- English original
Models are fine-tuned on sequences of system logs because observing one log line at a time does not provide enough context to detect an anomaly. Multimodal capabilities of generative AI models enable us to use screenshots of the monitoring dashboards and send them to the model to help pinpoint an issue or detect anomalies.
-->

模型在系统日志的序列上进行了微调，因为一次观察一个日志线不能提供足够的上下文来检测异常。基因 AI 模型的多模式能力使我们能够使用监控仪表板的截图，并将其送到模型中，以帮助确定一个问题或发现异常。

<!-- English original
Not only does anomaly detection enable us to tackle issues proactively, but it also makes it possible to find the “needle in the haystack”—a small, specific, and often rare piece of information, or something unexpected within a massive dataset. For example, our AI system can detect a subtle but persistent increase in latency for a specific cluster of user tasks in a particular geographic region. This issue may be a leading indicator for a potential outage, and in traditional monitoring systems, it may have been too minor to trigger an alert. When an anomaly is identified, we have the opportunity to correlate it with recent code deployments and surface a directed insight to enable the SRE team to roll back the change and prevent a service disruption.
-->

异常现象的发现不仅使我们能够积极主动地解决问题，而且还使得有可能找到“干草堆中的需要”——一个小的、具体的、往往是罕见的信息，或者一个庞大的数据集中出乎意料的东西。例如，我们的 AI 系统可以发现，在特定地理区域的特定用户任务组中，延迟 的用户任务有微妙但持续的增加。这个问题可能是潜在服务中断的主要指标，在传统监控系统中，触发告警可能太小。当发现异常点时，我们有机会将其与最近的代码部署联系起来，并浮出一个直接的洞察力，使 SRE 团队能够回滚变化，防止服务中断。

<!-- English original
One of the traditional issues in service monitoring is understanding real customer expectations:

- When is a latency increase considered too high from a customer perspective?
- Are the service errors visible to customers given built-in client retries?
- Is the feature used by customers in the way it was designed?
-->

服务监控中的传统问题之一是了解客户的真正期望：

- 从顾客的角度来看，何时延迟增加过高？
- 客户是否看到内置客户端重试的服务错误？
- 顾客在设计时使用的功能是怎样的？

<!-- English original
AI also gives us the ability to analyze customer feedback from support chats, or even track social media for complaints. It is very powerful to have the ability to connect different customer issues to the same underlying problem and to estimate customer sentiment to derive the severity of the issue. This permits deeper insight into potential problems, allowing us to identify and address issues that we couldn’t before. The addition of this new observability signal provides a more customer-centric monitoring approach.
-->

AI 也赋予我们分析客户从支持聊天中得到反馈的能力，甚至追踪社交媒体投诉的能力。有能力将不同的客户问题与同一根本问题联系起来，并估计客户情绪以得出问题的严重性，这非常有力。这使得我们得以更深入地了解潜在的问题，新增这一可观测性信号，提供了更以客户为中心的监控方法。

<!-- English original
Since we are still in the early stages of our AI journey, our machine assistance is currently focused on the investigation stage. This stage keeps a human in the loop, allowing them to apply judgment in a more directed and efficient way. The SRE’s role is shifting from a data detective to a system strategist. They are no longer spending time manually sifting through charts but are instead focused on interpreting summarized insights from the AI system and making higher-level decisions that are much closer to direct customer outcomes. As our models mature and their results improve, we aim to transition to self-healing, allowing AI to automatically detect, investigate, determine the precipitating factors of, and mitigate issues without human intervention. This transition is coupled with work around creating [safe and responsible AI systems](https://saif.google). To make self-healing a reality, we need a very robust and highly reliable solution to prevent the AI model <a id="ref-id1773"></a><a id="ref-id1774"></a><a id="ref-id1775"></a>from making unintended changes.
-->

由于我们仍处于我们 AI 旅程的早期阶段，我们的机器协助目前集中于调查阶段。这一阶段让一个人循环，让他们以更定向和更有效的方式运用判断。SRE 角色由数据侦探转向系统战略家。他们不再花时间人工筛选图表，而是侧重于解释 AI 系统总结的见解，作出更接近直接客户结果的更高层次的决定。随着我们模式的成熟及其结果的改善，我们的目标是向自我康复过渡，允许 AI 自动发现、调查、确定导致问题的因素，并在没有人类干预的情况下减轻问题。与这种过渡同时进行的工作是围绕创建[AI 系统](https://saif.google)。要让自我康复成为现实，我们需要一个非常有力和非常可靠的解决方案，以防止 AI 模型<a id="ref-id1773"></a><a id="ref-id1774"></a><a id="ref-id1775"></a>做出意想不到的改变。

<!-- English original
<a id="sec-65"></a>
-->

<a id="sec-65"></a>

<!-- English original
### AI for Toil Reduction
-->

### 用 AI 减少琐务

<!-- English original
The second <a id="ref-id1776"></a><a id="ref-id1777"></a><a id="ref-id1778"></a>key area where AI is enabling improvements is in toil reduction. The observability space often requires specialized knowledge of different configuration languages, queries, and query optimizations. Similar to other code generation tasks, LLMs can automatically generate configurations and queries. For example, an LLM can now take a natural language prompt like “Show me the average RPC error rate for all tasks in the *foo* job that are running in *us-region1* over the last 24 hours,” and generate the correct, optimized query. This ability not only reduces the toil and cognitive load for users but also leads to higher-quality results.
-->

第二个<a id="ref-id1776"></a><a id="ref-id1777"></a><a id="ref-id1778"></a> 使 AI 能够改进的关键领域是琐务 减少。可观测性空间往往需要不同配置语言，查询，查询优化的专业知识。与其他代码生成任务类似，大语言模型可以自动生成配置和查询。例如，一个大语言模型现在可以使用自然语言的提示，如“给我看**中在过去 24 小时中运行的*区域 1*任务的所有任务的平均 RPC 错误率”，并生成正确、优化的查询。这种能力不仅可以减少用户的琐务和认知负荷，而且可以导致质量更高的结果。

<!-- English original
Furthermore, LLMs are excellent at simplifying complex data using summaries. These summaries can help us quickly understand the current state of an incident, highlight critical errors in the logs, and even provide a head start on postmortem reports by summarizing the actions taken during the incident.

> **Note**
>
> Where are we going with AI in observability? We expect that the traditional monitoring approach where humans interact with time series and log queries via command-line interfaces and dashboards will be replaced with autonomous agents monitoring the system to apply proactive self-healing actions.
-->

此外，大语言模型在使用摘要简化复杂数据方面表现出色。这些摘要可以帮助我们快速了解一个事件的现状，突出日志中的关键错误，甚至通过总结事件期间采取的行动，为报告提供头条事后复盘。

> **注意**
>
> AI 在可观测性中要去哪儿？ ！我们期望人类与时间序列互动的传统监控方法以及通过指令线接口和仪表板记录查询，将被自动监控系统以应用主动的自我治疗行动取代。

<!-- English original
<a id="sec-66"></a>
-->

<a id="sec-66"></a>

<!-- English original
## Conclusion
-->

## 小结

<!-- English original
By embracing the observability principles outlined in this chapter, including instrumenting critical user journeys, investing in client-side telemetry, and applying advanced statistical methods, you can equip engineers to not merely detect what is broken but to understand why, and even to anticipate what might break in the future. This ability ultimately paves the way for more reliable, resilient, and, eventually, self-healing systems that consistently deliver the best possible customer experience.
-->

通过接受本章概述的可观测性原则，包括仪器化关键用户路径，投资客户端遥测，以及应用先进的统计方法，你能够使工程师不仅发现被打破的东西，而且了解原因，甚至可以预见未来可能中断的东西。这种能力最终为更加可靠、更具复原力并最终实现自我康复系统铺平道路，这些系统始终提供尽可能最好的客户经验。

<!-- English original
## Notes
-->

## 注释

<!-- English original
<a id="ref-id1638"></a>
<sup>[1](#ref-id1638-marker)</sup> Events are used by some solutions more broadly to represent all observability data needs, although those focus on augmentation of traces and their spans.
-->

<a id="ref-id1638"></a>
<sup>[1](#ref-id1638-marker)</sup> 事件被一些解决方案更广泛地用来代表所有可观测性数据需求，尽管那些侧重于加长痕迹及其跨度。

<!-- English original
<a id="ref-id1646"></a>
<sup>[2](#ref-id1646-marker)</sup> Throughout this text, the term “AI” is used to represent the full spectrum of artificial intelligence, including machine learning (ML) techniques.
-->

<a id="ref-id1646"></a>
<sup>[2](#ref-id1646-marker)</sup> 在整个本案文中，“AI”一词被用来代表人工智能的全部范围，包括机器学习（ML 技术。

<!-- English original
<a id="ref-id1647"></a>
<sup>[3](#ref-id1647-marker)</sup> RAG is a technique that enables LLMs to retrieve and incorporate new information from external data sources (e.g., search, databases).
-->

<a id="ref-id1647"></a>
<sup>[3](#ref-id1647-marker)</sup> RAG 是一种技术，它使大语言模型能够从外部数据来源（如搜索，数据库）检索和纳入新信息。

<!-- English original
<a id="ref-id1684"></a>
<sup>[4](#ref-id1684-marker)</sup> Waze was acquired by Google in 2013; it had established organizational structures and processes that were maintained post-acquisition.
-->

<a id="ref-id1684"></a>
<sup>[4](#ref-id1684-marker)</sup> Waze 于 2013 年被 Google 收购；它建立了组织结构和程序，在收购后维持下来。

<!-- English original
<a id="ref-id1695"></a>
<sup>[5](#ref-id1695-marker)</sup> OpenCensus was an open source metrics and tracing library that originated from Google’s internal Census system. It later merged with another project called OpenTracing to form OpenTelemetry.
-->

<a id="ref-id1695"></a>
<sup>[5](#ref-id1695-marker)</sup> OpenCensus 是一个开源的度量衡和追踪库，来源于 Google 的内部人口普查系统。它后来与另一个名为 OpenTracing 的项目合并，形成 OpenTelection。

<!-- English original
<a id="ref-id1767"></a>
<sup>[6](#ref-id1767-marker)</sup> Jeffrey Dean and Luiz André Barroso, [“The Tail at Scale”](https://oreil.ly/Iqm7X), *Communications of the ACM* 56, no. 2 (February 2013): 74–80.
-->

<a id="ref-id1767"></a>
<sup>[6](#ref-id1767-marker)</sup> Jeffrey Dean 和 Luiz André Barroso，[“比例的尾巴”](https://oreil.ly/Iqm7X)，*来文 ACM* 56，第 2 期（2013 年 2 月）：74–80。

<!-- English original
---

[← Previous](08-Service-Level-Objectives.md) · [Contents](00-00-Contents.md) · [Next →](10-Incident-Management-and-On-Call.md)
-->
