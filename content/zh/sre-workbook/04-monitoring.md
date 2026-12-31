{
  "title": "第 4 章 监控",
  "heading": "第 4 章 监控",
  "weight": 12,
  "translationKey": "sre-workbook/04-monitoring",
  "source": "https://learning.oreilly.com/library/view/the-site-reliability/9781492029496/ch04.html",
  "previous": "03-slo-engineering-case-studies",
  "following": "05-alerting-on-slos"
}

> **机器翻译**：本页为机器翻译初稿，部分内容已校订。

<!-- English original
# Chapter 4. Monitoring
-->

<!-- English original
<a id="ref-monitoring"></a>
-->

<a id="ref-monitoring"></a>

<!-- English original
<em>By Jess Frame, Anthony Lenton, Steven Thurgood,<br> Anton Tolchanov, and Nejc Trdin<br> with Carmela Quinito</em>
-->

<em>作者：Jess Frame, Anthony Lenton, Steven Thurgood,<br> Anton Tolchanov, and Nejc Trdin<br> 协作：Carmela Quinito</em>

<!-- English original
Monitoring can include many types of data, including metrics, text logging, structured event logging, distributed tracing, <a id="ref-ix_mon"></a>and event introspection. While all of these approaches are useful in their own right, this chapter mostly addresses metrics and structured logging. In our experience, these two data sources are best suited to SRE’s fundamental monitoring needs.
-->

监控可以利用多种数据，包括指标、文本日志、结构化事件日志、分布式追踪<a id="ref-ix_mon"></a>和事件自省信息。这些方法各有用处，本章主要讨论指标和结构化日志。根据我们的经验，这两类数据最适合满足 SRE 的基本监控需求。

<!-- English original
At the most basic level, monitoring allows you to gain visibility into a system, which is a core requirement for judging service health and diagnosing your service when things go wrong. [Chapter 6](http://bit.ly/2KNCD9F) in the first SRE book provides some basic monitoring definitions and explains that SREs monitor their systems in order to:
-->

在最基本的层面上，监控允许你获得对系统的可见性，这是判断服务健康状况和在出现问题时诊断你的服务的核心要求。[第 6](http://bit.ly/2KNCD9F) 章 SRE 书中提供了一些基本的监控定义，并解释了 SRE 监控其系统的目的，以便：

<!-- English original
- Alert on conditions that require attention.
- Investigate and diagnose those issues.
- Display information about the system visually.
- Gain insight into trends in resource usage or service health for long-term planning.
- Compare the behavior of the system before and after a change, or between two groups in an experiment.
-->

- 警惕需要注意的条件。
- 调查和诊断这些问题。
- 直观地显示有关系统的信息。
- 深入了解资源使用或服务健康的趋势，以进行长期规划。
- 比较更改前后系统的行为，或实验中两组之间的行为。

<!-- English original
The relative importance of these use cases might lead you to make tradeoffs when selecting or building a monitoring system.
-->

这些用例的相对重要性可能会导致你在选择或构建监控系统时做出权衡。

<!-- English original
This chapter talks about how Google manages monitoring systems and provides some guidelines for questions that may arise when you’re choosing and running a monitoring system.
-->

本章讨论 Google 如何管理监控系统，并为你选择和运行监控系统时可能出现的问题提供一些指导方针。

<!-- English original
<a id="ref-desirable_features_of_a_monitoring_strate"></a>
-->

<a id="ref-desirable_features_of_a_monitoring_strate"></a>

<!-- English original
<a id="sec-1"></a>
-->

<a id="sec-1"></a>

<!-- English original
## Desirable Features of a Monitoring Strategy
-->

## 监控策略应具备的特性

<!-- English original
When choosing a monitoring system, it is important to understand and prioritize the features that matter to you.<a id="ref-ix_monfeat"></a> If you’re evaluating different monitoring systems, the attributes in this section can help guide your thinking about which solution(s) best suits your needs. If you already have a monitoring strategy, you might consider using some additional capabilities of your current solution. Depending on your needs, one monitoring system may address all of your use cases, or you may want to use a combination of systems.
-->

在选择监控系统时，重要的是要了解和确定对你很重要的功能。<a id="ref-ix_monfeat"></a> 如果你正在评估不同的监控系统，本节中的属性可以帮助你思考哪种解决方案最适合你的需求。如果你已经有了监控策略，你可能会考虑使用当前解决方案的一些其他功能。根据你的需要，一种监控系统可能会解决你的所有用例，或者你可能希望使用系统组合。

<!-- English original
<a id="ref-speed"></a>
-->

<a id="ref-speed"></a>

<!-- English original
<a id="sec-2"></a>
-->

<a id="sec-2"></a>

<!-- English original
### Speed
-->

### 速度

<!-- English original
Different organizations will have different needs when it comes to the <em>freshness of data</em> and <a id="ref-idm140087958226848"></a>the <em>speed of data retrieval</em>.<a id="ref-idm140087958231984"></a>
-->

不同的组织在<em>数据的新鲜度</em>和<a id="ref-idm140087958226848"></a>数据检索的<em>速度</em>的速度方面会有不同的需求。<a id="ref-idm140087958231984"></a>

<!-- English original
Data should be available when you need it: freshness impacts how <a id="ref-idm140087958228832"></a>long it will take your monitoring system to page you when something goes wrong. Additionally, slow data might lead you to accidentally act on incorrect data. For example, during incident response, if the time between cause (taking an action) and effect (seeing that action reflected in your monitoring) is too long, you might assume a change had no effect or deduce a false correlation between cause and effect. Data more than four to five minutes stale might significantly impact how quickly you can respond to an incident.
-->

数据应该在你需要时可用：新鲜度会影响 <a id="ref-idm140087958228832"></a>当出现问题时你的监控系统将如何呼叫你的时间。此外，缓慢的数据可能会导致你意外地对不正确的数据采取行动。例如，在事件响应期间，如果原因（采取行动）和效果（看到你监控中反映的行动）之间的时间过长，你可能会假设更改没有效果或推断因果关系之间的错误相关性。超过 4 到 5 分钟的数据可能会显着影响你对事件的响应速度。

<!-- English original
If you’re selecting a monitoring system based upon this criteria, you need to figure out your speed requirements ahead of time. Speed of data retrieval is mostly a problem when you’re querying vast amounts of data. It might take some time for a graph to load if it has to tally up a lot of data from many monitored systems. To speed up your slower graphs, it’s helpful if the monitoring system can create and store new time series based on incoming data; then it can precompute answers to common queries.
-->

如果你根据此标准选择监控系统，则需要提前确定你的速度要求。当你查询大量数据时，数据检索速度主要是一个问题。如果图表必须统计来自许多受监控系统的大量数据，则可能需要一些时间来加载图表。为了加快你较慢的图表，如果监控系统可以根据传入数据创建和存储新的时间序列，这将很有帮助；然后它可以预先计算常见查询的答案。

<!-- English original
<a id="ref-calculations"></a>
-->

<a id="ref-calculations"></a>

<!-- English original
<a id="sec-3"></a>
-->

<a id="sec-3"></a>

<!-- English original
### Calculations
-->

### 计算能力

<!-- English original
Support for calculations can span a variety of use cases, across a range of complexities.<a id="ref-idm140087958215392"></a><a id="ref-idm140087958216080"></a> At a minimum, you’ll probably want your system to <em>retain data over a multimonth time frame</em>. Without a long-term view of your data, you cannot analyze long-term trends like system growth. In terms of granularity, <em>summary data</em> (i.e., aggregated data that you can’t drill down into) is sufficient to facilitate growth planning. <em>Retaining all detailed individual metrics</em> may help with answering questions like, “Has this unusual behavior happened before?” However, the data might be expensive to store or impractical to retrieve.
-->

支持计算可以跨越各种复杂性的各种用例。<a id="ref-idm140087958215392"></a><a id="ref-idm140087958216080"></a> 至少，你可能希望你的系统 <em>在多个月的时间范围内保留数据</em>。如果没有对你的数据的长期看法，你将无法分析系统增长等长期趋势。就粒度而言，<em>摘要数据</em>（即，你无法深入研究的汇总数据）足以促进增长规划。<em>保留所有详细的个人指标</em>可能有助于回答诸如“这种不寻常的行为以前发生过吗？”之类的问题。但是，数据的存储成本可能昂贵或无法检索。

<!-- English original
The metrics you retain about events or resource consumption should ideally be monotonically incrementing counters.<a id="ref-idm140087958225248"></a> Using counters, your monitoring system can calculate windowed functions over time—for example, to report the rate of requests per second from that counter. Computing these rates over a longer window (up to a month) allows you to implement the building blocks for SLO burn-based alerting (see [Chapter 5](05-alerting-on-slos.md#ref-alerting_on_slos)).
-->

理想情况下，你保留的有关事件或资源消耗的指标应该是单调递增的计数器。<a id="ref-idm140087958225248"></a> 使用计数器，你的监控系统可以随着时间的推移计算窗口化的功能，例如，报告该计数器的每秒请求率。在更长的窗口（长达一个月）中计算这些速率允许你实现基于 SLO 燃烧告警的构建块（参见 [第 5](05-alerting-on-slos.md#ref-alerting_on_slos) 章）。

<!-- English original
Finally, support for a more complete range of statistical functions can be useful because trivial operations may mask bad behavior. A monitoring system that supports computing percentiles (i.e., 50th, 95th, 99th percentiles) when recording latency will let you see if 50%, 5%, or 1% of your requests are too slow, whereas the arithmetic mean can only tell you—without specifics—that the request time is slower. Alternatively, if your system doesn’t support computing percentiles directly, you can achieve this by:
-->

最后，支持更完整的统计函数范围可能很有用，因为琐碎的操作可能会掩盖不良行为。支持计算百分位数（即第 50、第 95、第 99 个百分位数）的监控系统将让你查看 50%、5% 或 1% 的请求是否太慢，而算术平均值只能告诉你（没有具体情况）请求时间较慢。或者，如果你的系统不直接支持计算百分位数，你可以通过以下方式实现：

<!-- English original
- Obtaining a mean value by summing the seconds spent in requests and dividing by the number of requests
- Logging every request and computing the percentile values by scanning or sampling the log entries
-->

- 通过对请求中花费的秒数求和并除以请求数来获得平均值
- 通过扫描或采样日志条目记录每个请求并计算百分位值

<!-- English original
You might want to record your raw metric data in a separate system for offline analysis—for example, to use in weekly or monthly reports, or to perform more intricate calculations that are too difficult to compute in your monitoring system.
-->

你可能希望将原始指标数据记录在单独的系统中进行脱机分析，例如，在每周或每月报告中使用，或者执行更复杂的计算，这些计算在你的监控系统中难以计算。

<!-- English original
<a id="ref-interfaces"></a>
-->

<a id="ref-interfaces"></a>

<!-- English original
<a id="sec-4"></a>
-->

<a id="sec-4"></a>

<!-- English original
### Interfaces
-->

### 接口

<!-- English original
A robust monitoring system should allow you to concisely display time-series data in graphs, and also to structure data in tables or a range of chart styles.<a id="ref-idm140087958208256"></a> Your dashboards will be primary interfaces for displaying monitoring, so it’s important that you choose formats that most clearly display the data you care about. Some options include heatmaps, histograms, and logarithmic scale graphs.
-->

一个强大的监控系统应该允许你在图表中简洁地显示时间序列数据，并在表格或一系列图表样式中构建数据。<a id="ref-idm140087958208256"></a> 你的仪表盘将是显示监控的主要界面，因此选择最清晰显示你关心的数据的格式非常重要。一些选项包括热图、直方图和对数比例图。

<!-- English original
You’ll likely need to offer different views of the same data based upon audience; high-level management may want to view quite different information than SREs. Be specific about creating dashboards that make sense to the people consuming the content. For each set of dashboards, displaying the same types of data consistently is valuable for communication.
-->

你可能需要根据受众提供相同数据的不同视图；高级管理人员可能希望查看与 SRE 截然不同的信息。具体要创建对消费内容的用户有意义的仪表盘。对于每组仪表盘，一致地显示相同类型的数据对于通信很有价值。

<!-- English original
You might need to graph information across different aggregations of a metric—such as machine type, server version, or request type—in real time. It’s a good idea for your team to be comfortable with performing ad hoc drill-downs on your data. By slicing your data according to a variety of metrics, you can look for correlations and patterns in the data when you need it.
-->

你可能需要实时绘制跨度量的不同聚合（例如机器类型、服务器版本或请求类型）的信息。对于你的团队来说，对你的数据进行临时深入了解是一个好主意。通过根据各种指标对数据进行切割，你可以在需要时查找数据中的相关性和模式。

<!-- English original
<a id="ref-alerts"></a>
-->

<a id="ref-alerts"></a>

<!-- English original
<a id="sec-5"></a>
-->

<a id="sec-5"></a>

<!-- English original
### Alerts
-->

### 告警

<!-- English original
It’s helpful to be able to classify alerts: multiple categories of alerts allow for proportional responses. <a id="ref-idm140087958212560"></a><a id="ref-idm140087958207248"></a>The ability to set different severity levels for different alerts is also useful: you might file a ticket to investigate a low rate of errors that lasts more than an hour, while a 100% error rate is an emergency that deserves immediate response.
-->

能够对告警进行分类会很有帮助：多种告警类别允许按比例响应。<a id="ref-idm140087958212560"></a><a id="ref-idm140087958207248"></a>为不同告警设置不同严重程度的能力也很有用：你可以提交一张罚单以调查持续超过一个小时的低错误率，而 100% 的错误率是值得立即响应的紧急情况。

<!-- English original
<em>Alert suppression</em> functionality lets you avoid unnecessary noise from distracting on-call engineers.<a id="ref-idm140087958197232"></a> For example:
-->

<em>告警抑制</em> 功能可让你避免分散注意力的值班工程师的不必要的噪音。<a id="ref-idm140087958197232"></a> 例如：

<!-- English original
- When all nodes are experiencing the same high rate of errors, you can alert just once for the global error rate instead of sending an individual alert for every single node.
- When one of your service dependencies has a firing alert (e.g., a slow backend), you don’t need to alert for error rates of your service.
-->

- 当所有节点都遇到相同的高错误率时，你可以只提醒一次全局错误率，而不是为每个节点发送单独的告警。
- 当你的服务依赖项之一有触发告警（例如，后端缓慢）时，你不需要告警服务的错误率。

<!-- English original
You also need to be able to ensure alerts are no longer suppressed once the event is over.
-->

你还需要能够确保事件结束后不再禁止告警。

<!-- English original
The level of control you require over your system will dictate whether you use a third-party monitoring service or deploy and run your own monitoring system. Google developed its own monitoring system in-house, but there are plenty of open source and commercial monitoring systems available.<a id="ref-idm140087958194544"></a>
-->

你对系统所需的控制级别将决定你是使用第三方监控服务还是部署和运行自己的监控系统。Google 在内部开发了自己的监控系统，但有大量的开源和商业监控系统可用。<a id="ref-idm140087958194544"></a>

<!-- English original
<a id="ref-sources_of_monitoring_data"></a>
-->

<a id="ref-sources_of_monitoring_data"></a>

<!-- English original
<a id="sec-6"></a>
-->

<a id="sec-6"></a>

<!-- English original
## Sources of Monitoring Data
-->

## 监控数据来源

<!-- English original
Your choice of monitoring system(s) will be informed by the specific sources of monitoring data you’ll use.<a id="ref-idm140087958189664"></a> This section discusses two common sources of monitoring data: logs and metrics. There are other valuable monitoring sources that we won’t cover here, like [distributed tracing](http://bit.ly/2syvpOw) and runtime introspection.
-->

你选择的监控系统将由你将使用的特定监控数据来源通知。<a id="ref-idm140087958189664"></a> 本节讨论两个常见的监控数据来源：日志和指标。还有其他有价值的监控源，我们不会在这里介绍，例如 [分布式追踪](http://bit.ly/2syvpOw) 和运行时内省。

<!-- English original
<em>Metrics</em> are numerical measurements <a id="ref-idm140087958186208"></a>representing attributes and events, typically harvested via many data points at regular time intervals. <em>Logs</em> are an append-only record of events.<a id="ref-idm140087958184016"></a> This chapter’s discussion focuses on structured logs that enable rich query and aggregation tools as opposed to plain-text logs.
-->

<em>度量</em> 是数值测量<a id="ref-idm140087958186208"></a>表示属性和事件，通常通过定期时间间隔通过许多数据点收集。<em>logs</em> 是事件的附加记录。<a id="ref-idm140087958184016"></a> 本章的讨论侧重于结构化日志，这些日志支持丰富的查询和聚合工具，而不是纯文本日志。

<!-- English original
Google’s logs-based systems process large volumes of <a id="ref-idm140087958182784"></a>highly granular data. There’s some inherent delay between when an event occurs and when it is visible in logs. For analysis that’s not time-sensitive, these logs can be processed with a batch system, interrogated with ad hoc queries, and visualized with dashboards. An example of this workflow would be using [Cloud Dataflow](https://cloud.google.com/dataflow/) to process logs, [BigQuery](https://cloud.google.com/bigquery/) for ad hoc queries, and [Data Studio](https://datastudio.google.com/) for the dashboards.
-->

Google 基于日志的系统处理大量 <a id="ref-idm140087958182784"></a> 高度粒度的数据。事件发生和日志中可见之间存在一些固有的延迟。对于不敏感的分析，这些日志可以使用批处理系统进行处理，使用临时查询进行询问，并使用仪表盘进行可视化。此工作流程的一个示例是使用 [Cloud Dataflow](https://cloud.google.com/dataflow/) 来处理日志，[BigQuery](https://cloud.google.com/bigquery/) 用于临时查询，以及 [Data Studio](https://datastudio.google.com/) 用于仪表盘。

<!-- English original
By contrast, our metrics-based monitoring system,<a id="ref-idm140087958177024"></a> which collects a large number of metrics from every service at Google, provides much less granular information, but in near real time. These characteristics are fairly typical of other logs- and metrics-based monitoring systems, although there are exceptions, such as real-time logs systems or high-cardinality metrics.
-->

相比之下，我们基于指标的监控系统<a id="ref-idm140087958177024"></a>从 Google 的每项服务中收集大量指标，提供的粒度要少得多，但几乎是实时的。这些特征是其他基于日志和指标的监控系统的典型特征，尽管也有例外，例如实时日志系统或高基数指标。

<!-- English original
Our alerts and dashboards typically use metrics. The real-time nature of our metrics-based monitoring system means that engineers can be notified of problems very rapidly. We tend to use logs to find the root cause of an issue, as the information we need is often not available as a metric.
-->

我们的告警和仪表盘通常使用指标。我们基于指标的监控系统的实时性意味着工程师可以很快收到有关问题的通知。我们倾向于使用日志来找到问题的根本原因，因为我们需要的信息通常不能作为指标提供。

<!-- English original
When reporting isn’t time-sensitive, we often generate detailed reports using logs processing systems because logs will nearly always produce more accurate data than metrics.
-->

当报告不敏感时，我们经常使用日志处理系统生成详细的报告，因为日志几乎总是会产生比指标更准确的数据。

<!-- English original
If you’re<a id="ref-idm140087958177488"></a> alerting based on metrics, it might be tempting to add more alerting based on logs—for example, if you need to be notified when even a single exceptional event happens. We still recommend metrics-based alerting in such cases: you can increment a counter metric when a particular event happens, and configure an alert based on that metric’s value. This strategy keeps all alert configuration in one place, making it easier to manage (see [“Managing Your Monitoring System”](#ref-managing_your_monitoring_system)).
-->

如果你<a id="ref-idm140087958177488"></a> 基于指标发出告警，则可能会根据日志添加更多告警，例如，如果你需要在单个异常事件发生时收到通知。在这种情况下，我们仍然推荐基于指标的告警：你可以在特定事件发生时增加计数器指标，并根据该指标的值配置告警。此策略将所有告警配置保持在一处，使其更易于管理（请参阅 [“管理你的监控系统”](#ref-managing_your_monitoring_system)）。

<!-- English original
<a id="ref-examples"></a>
-->

<a id="ref-examples"></a>

<!-- English original
<a id="sec-7"></a>
-->

<a id="sec-7"></a>

<!-- English original
### Examples
-->

### 示例

<!-- English original
The following real-world<a id="ref-idm140087958170752"></a> examples illustrate how to reason through the process of choosing between monitoring systems.
-->

下面的真实世界<a id="ref-idm140087958170752"></a> 示例说明了如何通过在监控系统之间进行选择的过程进行推理。

<!-- English original
<a id="ref-move_information_from_logs_to_metrics"></a>
-->

<a id="ref-move_information_from_logs_to_metrics"></a>

<!-- English original
<a id="sec-8"></a>
-->

<a id="sec-8"></a>

<!-- English original
#### Move information from logs to metrics
-->

#### 把日志中的信息转化为指标

<!-- English original
<a id="ref-problem"></a>
-->

<a id="ref-problem"></a>

<!-- English original
<a id="sec-9"></a>
-->

<a id="sec-9"></a>

<!-- English original
##### Problem
-->

##### 问题

<!-- English original
The HTTP status code is an important<a id="ref-idm140087958164928"></a> signal to App Engine customers debugging their errors. <a id="ref-idm140087958160384"></a><a id="ref-idm140087958161104"></a>This information<a id="ref-idm140087958158320"></a> was available in logs, but not in metrics.<a id="ref-idm140087958155840"></a> The metrics dashboard could provide only a global rate of all errors, and did not include any information about the exact error code or the cause of the error. As a result, the workflow to debug an issue involved:
-->

HTTP 状态代码是一个重要的 <a id="ref-idm140087958164928"></a> 信号，向 App Engine 客户调试他们的错误。<a id="ref-idm140087958160384"></a> <a id="ref-idm140087958161104"></a> 此信息<a id="ref-idm140087958158320"></a>在日志中可用，但在指标中没有。<a id="ref-idm140087958155840"></a> 度量仪表盘只能提供所有错误的全局速率，并且不包含有关确切错误代码或错误原因的任何信息。因此，调试问题的工作流：

<!-- English original
1. Looking at the global error graph to find a time when an error occurred.
2. Reading log files to look for lines containing an error.
3. Attempting to correlate errors in the log file to the graph.
-->

1. 查看全局错误图以查找发生错误的时间。
2. 读取日志文件以查找包含错误的行。
3. 尝试将日志文件中的错误与图表相关联。

<!-- English original
The logging tools did not give a sense of scale, making it hard to know if an error seen in one log line was occurring frequently. The logs also contained many other irrelevant lines, making it hard to track down the root cause.
-->

日志记录工具没有给人一种规模感，因此很难知道在一条日志行中是否经常出现错误。这些日志还包含许多其他不相关的线路，因此很难追踪根本原因。

<!-- English original
<a id="ref-proposed_solution"></a>
-->

<a id="ref-proposed_solution"></a>

<!-- English original
<a id="sec-10"></a>
-->

<a id="sec-10"></a>

<!-- English original
##### Proposed solution
-->

##### 解决方案

<!-- English original
The App Engine dev team chose to export the HTTP status code as a label on the metric (e.g., `requests_total{status=404}` versus `requests_total​{status=500}`). Because the number of different HTTP status codes is relatively limited, this did not increase the volume of metric data to an impractical size, but did make the most pertinent data available for graphing and alerting.<a id="ref-idm140087958149504"></a>
-->

App Engine 开发团队选择将 HTTP 状态代码作为指标（例如，`requests_total{status=404}` 与 `requests_total​{status=500}`）的标签导出。由于不同 HTTP 状态代码的数量相对有限，这并没有将度量数据的数量增加到不切实际的大小，而是使最相关的数据用于绘图和告警。<a id="ref-idm140087958149504"></a>

<!-- English original
<a id="ref-outcome"></a>
-->

<a id="ref-outcome"></a>

<!-- English original
<a id="sec-11"></a>
-->

<a id="sec-11"></a>

<!-- English original
##### Outcome
-->

##### 结果

<!-- English original
This new label meant the team could upgrade the graphs to show separate lines for different error categories and types. Customers could now quickly form conjectures about possible problems based on the exposed error codes. We could now also set different alerting thresholds for client and server errors, making the alerts trigger more accurately.
-->

这个新标签意味着团队可以升级图表以显示不同错误类别和类型的单独行。客户现在可以根据暴露的错误代码快速形成关于可能问题的猜想。我们现在还可以为客户端和服务器错误设置不同的告警阈值，使告警更准确地触发。

<!-- English original
<a id="ref-improve_both_logs_and_metrics"></a>
-->

<a id="ref-improve_both_logs_and_metrics"></a>

<!-- English original
<a id="sec-12"></a>
-->

<a id="sec-12"></a>

<!-- English original
#### Improve both logs and metrics
-->

#### 同时改进日志和指标

<!-- English original
<a id="ref-problem-id00006"></a>
-->

<a id="ref-problem-id00006"></a>

<!-- English original
<a id="sec-13"></a>
-->

<a id="sec-13"></a>

<!-- English original
##### Problem
-->

##### 问题

<!-- English original
One Ads SRE team maintained ~50 services, which were written in a number of different languages and frameworks. The team used logs as the canonical source of truth for SLO compliance. To calculate the error budget, each service used a logs processing script with many service-specific special cases. Here’s an example script to process a log entry for a single service:
-->

一个广告 SRE 团队维护了约 50 种服务，这些服务是用多种不同的语言和框架编写的。该团队使用日志作为 SLO 合规性的规范来源。为了计算错误预算，每个服务都使用了一个日志处理脚本，其中包含许多服务特定的特殊情况。以下是处理单个服务日志条目的示例脚本：

<!-- English original
~~~
If the HTTP status code was in the range (500, 599)
AND the 'SERVER ERROR' field of the log is populated
AND DEBUG cookie was not set as part of the request
AND the url did not contain '/reports'
AND the 'exception' field did not contain 'com.google.ads.PasswordException'
THEN increment the error counter by 1
~~~
-->

~~~
If the HTTP status code was in the range (500, 599)
AND the 'SERVER ERROR' field of the log is populated
AND DEBUG cookie was not set as part of the request
AND the url did not contain '/reports'
AND the 'exception' field did not contain 'com.google.ads.PasswordException'
THEN increment the error counter by 1
~~~

<!-- English original
These scripts were hard to maintain and also used data that wasn’t available to the metrics-based monitoring system. Because metrics drove alerts, sometimes the alerts would not correspond to user-facing errors. Every alert required an explicit triage step to determine if it was user-facing, which slowed down response time.
-->

这些脚本很难维护，并且还使用了基于指标的监控系统无法获得的数据。因为指标驱动告警，有时告警不会对应于面向用户的错误。每个告警都需要一个明确的分类步骤来确定它是否面向用户，这减慢了响应时间。

<!-- English original
<a id="ref-proposed_solution-id00007"></a>
-->

<a id="ref-proposed_solution-id00007"></a>

<!-- English original
<a id="sec-14"></a>
-->

<a id="sec-14"></a>

<!-- English original
##### Proposed solution
-->

##### 解决方案

<!-- English original
The team created a library that hooked into the logic of the framework languages of each application. The library decided if the error was impacting users at request time. The instrumentation wrote this decision in logs and exported it as a metric at the same time, improving consistency. If the metric showed that the service had returned an error, the logs contained the exact error, along with request-related data to help reproduce and debug the issue. Correspondingly, any SLO-impacting error that manifested in the logs also changed the SLI metrics, which the team could then alert on.
-->

该团队创建了一个连接到每个应用程序框架语言逻辑的库。库在请求时决定错误是否影响用户。该仪器在日志中编写了这个决定，并将其作为一个指标导出，从而提高了一致性。如果该指标显示服务返回了错误，则日志包含确切的错误，以及与请求相关的数据，以帮助重现和调试问题。相应地，在日志中表现出来的任何影响 SLO 的错误也会改变 SLI 指标，然后团队可以对其进行告警。

<!-- English original
<a id="ref-outcome-id00008"></a>
-->

<a id="ref-outcome-id00008"></a>

<!-- English original
<a id="sec-15"></a>
-->

<a id="sec-15"></a>

<!-- English original
##### Outcome
-->

##### 结果

<!-- English original
By introducing a uniform control surface across multiple services, the team reused tooling and alerting logic instead of implementing multiple custom solutions. All services benefited from removing the complicated, service-specific logs processing code, which resulted in increased scalability. Once alerts were directly tied to SLOs, they were more clearly actionable, so the false-positive rate decreased significantly.
-->

通过在多个服务中引入统一的控制面，团队重复使用了工具和告警逻辑，而不是实现多种定制解决方案。所有服务都受益于删除复杂的、特定于服务的日志处理代码，从而提高了可扩展性。一旦告警与 SLO 直接相关联，它们的可操作性就更加清晰，因此假阳性率显着降低。

<!-- English original
<a id="ref-keep_logs_as_the_data_source"></a>
-->

<a id="ref-keep_logs_as_the_data_source"></a>

<!-- English original
<a id="sec-16"></a>
-->

<a id="sec-16"></a>

<!-- English original
#### Keep logs as the data source
-->

#### 继续使用日志作为数据源

<!-- English original
<a id="ref-problem-id00009"></a>
-->

<a id="ref-problem-id00009"></a>

<!-- English original
<a id="sec-17"></a>
-->

<a id="sec-17"></a>

<!-- English original
##### Problem
-->

##### 问题

<!-- English original
While investigating production issues, one SRE team would often look at the affected entity IDs to determine user impact and root cause. As with the earlier App Engine example, this investigation required data that was available only in logs. The team had to perform one-off log queries for this while they were responding to incidents. This step added time to incident recovery: a few minutes to correctly put together the query, plus the time to query the logs.
-->

在调查生产问题时，一个 SRE 团队经常会查看受影响的实体 ID，以确定用户影响和根本原因。与早期的 App Engine 示例一样，此调查需要仅在日志中可用的数据。当他们响应事件时，团队必须为此执行一次性日志查询。这一步增加了事件恢复的时间：几分钟的时间将查询正确组合起来，再加上查询日志的时间。

<!-- English original
<a id="ref-proposed_solution-id00010"></a>
-->

<a id="ref-proposed_solution-id00010"></a>

<!-- English original
<a id="sec-18"></a>
-->

<a id="sec-18"></a>

<!-- English original
##### Proposed solution
-->

##### 解决方案

<!-- English original
The team initially debated whether a metric should replace their log tools. Unlike in the App Engine example, the entity ID could take on millions of different values, so it would not be practical as a metric label.
-->

该团队最初争论一个指标是否应该替换他们的日志工具。与 App Engine 示例不同，实体 ID 可能具有数百万种不同的值，因此它作为指标标签是不切实际的。

<!-- English original
Ultimately, the team decided to write a script to perform the one-off log queries they needed, and documented which script to run in the alert emails. They could then copy the command directly into a terminal if necessary.
-->

最终，团队决定编写一个脚本来执行他们需要的一次性日志查询，并记录在告警电子邮件中运行哪个脚本。然后，如果需要，他们可以将命令直接复制到终端中。

<!-- English original
<a id="ref-outcome-id00011"></a>
-->

<a id="ref-outcome-id00011"></a>

<!-- English original
<a id="sec-19"></a>
-->

<a id="sec-19"></a>

<!-- English original
##### Outcome
-->

##### 结果

<!-- English original
The team no longer had the cognitive load of managing the correct one-off log query. Accordingly, they could get the results they needed faster (although not as quickly as a metrics-based approach). They also had a backup plan: they could run the script automatically as soon as an alert triggered, and use a small server to query the logs at regular intervals to constantly retrieve semifresh data.
-->

该团队不再具有管理正确的一次性日志查询的认知负荷。因此，他们可以更快地获得所需的结果（尽管不如基于指标的方法那么快）。他们也有一个备份计划：他们可以在告警触发后立即自动运行脚本，并使用小型服务器定期查询日志以不断检索半新鲜数据。

<!-- English original
<a id="ref-managing_your_monitoring_system"></a>
-->

<a id="ref-managing_your_monitoring_system"></a>

<!-- English original
<a id="sec-20"></a>
-->

<a id="sec-20"></a>

<!-- English original
## Managing Your Monitoring System
-->

## 管理监控系统

<!-- English original
Your monitoring system is as important as any other service you run. <a id="ref-ix_monmg"></a>As such, it should be treated with the appropriate level of care and attention.
-->

你的监控系统与你运行的任何其他服务一样重要。<a id="ref-ix_monmg"></a>因此，应以适当的护理和关注水平对待它。

<!-- English original
<a id="ref-treat_your_configuration_as_code"></a>
-->

<a id="ref-treat_your_configuration_as_code"></a>

<!-- English original
<a id="sec-21"></a>
-->

<a id="sec-21"></a>

<!-- English original
### Treat Your Configuration as Code
-->

### 像管理代码一样管理配置

<!-- English original
Treating system configuration as code and storing it in the revision control system are <a id="ref-idm140087958116416"></a>common practices <a id="ref-idm140087958118720"></a>that<a id="ref-idm140087958115312"></a> provide some obvious benefits: change history, links from specific changes to your task tracking system, easier rollbacks and linting checks,<sup><a id="ref-ch04fn1-marker"></a>[1](#ref-ch04fn1)</sup> and enforced code review procedures.
-->

将系统配置视为代码并将其存储在修订控制系统中的<a id="ref-idm140087958116416"></a>常见做法<a id="ref-idm140087958118720"></a><a id="ref-idm140087958115312"></a>提供了一些明显的好处：更改历史记录，从特定更改到任务跟踪系统的链接，更轻松的回滚和 linting 检查，<sup><a id="ref-ch04fn1-marker"></a>[1](#ref-ch04fn1)</sup>和强制执行代码审查程序。

<!-- English original
We strongly recommend also treating monitoring configuration as code (for more on configuration, see [Chapter 14](14-configuration-design-and-best-practices.md#ref-configuration_design_and_best_practices)). A monitoring system that supports intent-based configuration is preferable to systems<a id="ref-idm140087958110576"></a> that only provide web UIs or [CRUD-style](http://bit.ly/1G4WdV1) APIs. <a id="ref-idm140087958107536"></a>This configuration approach is standard for many open source binaries that only read a configuration file. Some third-party solutions like [grafanalib](http://bit.ly/2so5Wrx) enable this approach for components that are traditionally configured with a UI.
-->

我们强烈建议将监控配置视为代码（有关配置的更多信息，请参阅[第 14 章](14-configuration-design-and-best-practices.md#ref-configuration_design_and_best_practices))。支持基于意图的配置的监控系统优于系统<a id="ref-idm140087958110576"></a>仅提供 Web UI 或[粗糙风格](http://bit.ly/1G4WdV1)阿普斯。<a id="ref-idm140087958107536"></a>这种配置方法是许多仅读取配置文件的开源二进制文件的标准配置方法。一些第三方解决方案，例如[格拉法尼布](http://bit.ly/2so5Wrx)对传统上使用 UI 配置的组件启用此方法。

<!-- English original
<a id="ref-encourage_consistency"></a>
-->

<a id="ref-encourage_consistency"></a>

<!-- English original
<a id="sec-22"></a>
-->

<a id="sec-22"></a>

<!-- English original
### Encourage Consistency
-->

### 提高一致性

<!-- English original
Large companies with multiple engineering teams who use monitoring need to strike a fine balance: <a id="ref-idm140087958101856"></a>a centralized approach provides consistency, but on the other hand, individual teams may want full control over the design of their configuration.
-->

拥有多个工程团队并使用监控的大型公司需要取得良好的平衡：<a id="ref-idm140087958101856"></a>集中式方法提供了一致性，但另一方面，单个团队可能希望完全控制其配置的设计。

<!-- English original
The right solution depends on your organization. Google’s approach has evolved over time toward convergence on a single framework run centrally as a service. This solution works well for us for a few reasons. A single framework enables engineers to ramp up faster when they switch teams, and makes collaboration during debugging easier.<a id="ref-idm140087958103328"></a> We also have a centralized dashboarding service, where each team’s dashboards are discoverable and accessible. If you easily understand another team’s dashboard, you can debug both your issues and theirs more quickly.
-->

正确的解决方案取决于你的组织。随着时间的推移，Google 的方法已经在集中即服务的单一框架上融合。由于几个原因，此解决方案对我们很有效。单个框架使工程师在切换团队时更快地加速，并使调试期间的协作更容易。<a id="ref-idm140087958103328"></a> 我们还有一个集中的仪表盘服务，每个团队的仪表盘都可以被发现和访问。如果你轻松了解另一个团队的仪表盘，你可以更快地调试你的问题和他们的问题。

<!-- English original
If possible, make basic monitoring coverage effortless. If all your services<sup><a id="ref-ch04fn2-marker"></a>[2](#ref-ch04fn2)</sup> export a consistent set of basic metrics, you can automatically collect those metrics across your entire organization and provide a consistent set of dashboards. This approach means that any new component you launch automatically has basic monitoring. Many teams across your company—even nonengineering teams—can use this monitoring data.
-->

如果可能的话，使基本监控覆盖变得轻松。如果你的所有服务<sup><a id="ref-ch04fn2-marker"></a>[2](#ref-ch04fn2)</sup> 导出一组一致的基本指标，你可以在整个组织中自动收集这些指标并提供一致的仪表盘集。这种方法意味着你自动启动的任何新组件都具有基本监控。贵公司的许多团队——甚至是非工程团队——都可以使用这些监控数据。

<!-- English original
<a id="ref-prefer_loose_coupling"></a>
-->

<a id="ref-prefer_loose_coupling"></a>

<!-- English original
<a id="sec-23"></a>
-->

<a id="sec-23"></a>

<!-- English original
### Prefer Loose Coupling
-->

### 优先采用松耦合设计

<!-- English original
Business requirements change, and your production system will look different a year from now.<a id="ref-idm140087958092384"></a> Similarly, your monitoring system needs to evolve over time as the services it monitors evolve through different patterns of failure.
-->

业务需求发生变化，你的生产系统将在一年后看起来不同。<a id="ref-idm140087958092384"></a> 同样，你的监控系统需要随着时间的推移而发展，因为它监控的服务会通过不同的故障模式发展。

<!-- English original
We recommend keeping the components of your monitoring system loosely coupled. You should have stable interfaces for configuring each component and passing monitoring data. Separate components should be in charge of collecting, storing, alerting, and visualizing your monitoring. Stable interfaces make it easier to swap out any given component for a better alternative.
-->

我们建议将监控系统的组件松散耦合。你应该有稳定的接口来配置每个组件和传递监控数据。单独的组件应负责收集、存储、告警和可视化你的监控。稳定的接口使任何给定的组件更容易交换，以获得更好的替代方案。

<!-- English original
Splitting functionality into individual components is becoming popular in the open source world. A decade ago, monitoring systems like [Zabbix](https://www.zabbix.com/) combined all functions into a single component.<a id="ref-idm140087958091552"></a> Modern design usually involves separating collection and rule evaluation (with a solution like [Prometheus server](https://prometheus.io/)), long-term time series storage ([InfluxDB](https://www.influxdata.com/)), alert aggregation ([Alertmanager](http://bit.ly/2soB22b)), and dashboarding ([Grafana](https://grafana.com/)).
-->

在开源世界中，将功能拆分成各个组件正变得流行起来。十年前，[Zabbix](https://www.zabbix.com/) 等监控系统将所有功能组合成一个组件。<a id="ref-idm140087958091552"></a> 现代设计通常涉及分离集合和规则评估（使用[Prometheus 服务器](https://prometheus.io/)），长期时间序列存储（[influxdb](https://www.influxdata.com/)），告警聚合 （[AlertManager](http://bit.ly/2soB22b)）和仪表盘（[Grafana](https://grafana.com/)）。

<!-- English original
As of this writing, there are at least two popular open standards for instrumenting your software and exposing metrics:
-->

在撰写本文时，至少有两个流行的开放标准来检测你的软件和公开指标：

<!-- English original
**<dfn>[statsd](https://github.com/etsy/statsd)</dfn>**
-->

**<dfn>[统计数据](https://github.com/etsy/statsd)</dfn>**

<!-- English original
The metric aggregation daemon initially written by Etsy and now ported to a majority of programming languages.<a id="ref-idm140087958083248"></a>
-->

最初由 Etsy 编写的指标聚合守护程序，现在移植到大多数编程语言。<a id="ref-idm140087958083248"></a>

<!-- English original
**<dfn>Prometheus</dfn>**
-->

**<dfn>Prometheus</dfn>**

<!-- English original
An open source monitoring solution with a flexible data model, support for metric labels, and robust histogram functionality.<a id="ref-idm140087958081120"></a> Other systems are now adopting the Prometheus format, and it is being standardized as [OpenMetrics](https://openmetrics.io/).
-->

具有灵活数据模型、支持度量标签和强大直方图功能的开源监控解决方案。<a id="ref-idm140087958081120"></a> 其他系统现在采用 Prometheus 格式，它被标准化为 [OpenMetrics](https://openmetrics.io/)。

<!-- English original
A separate dashboarding system<a id="ref-idm140087958078784"></a> that can use multiple data sources provides a central and unified overview of your service. Google recently saw this benefit in practice: our legacy monitoring system (Borgmon<sup><a id="ref-ch04fn3-marker"></a>[3](#ref-ch04fn3)</sup>) combined dashboards in the same configuration as alerting rules. While migrating to a new system ([Monarch](https://youtu.be/LlvJdK1xsl4)), we decided to move dashboarding into a separate service ([Viceroy](http://bit.ly/2sqRwad)). Because Viceroy was not a component of Borgmon or Monarch, Monarch had fewer functional requirements. Since users could use Viceroy to display graphs based on data from both monitoring systems, <a id="ref-idm140087958073856"></a>they could gradually migrate from Borgmon to Monarch.
-->

可以使用多个数据源的单独仪表盘系统<a id="ref-idm140087958078784"></a> 提供了对你的服务的集中和统一的概述。Google 最近在实践中看到了这一优势：我们的遗留监控系统（Borgmon<sup><a id="ref-ch04fn3-marker"></a>[3](#ref-ch04fn3)</sup>） 将仪表盘与告警规则配置在相同的配置中。在迁移到新系统（[Monarch](https://youtu.be/LlvJdK1xsl4)）时，我们决定将仪表盘移动到一个单独的服务中（[Viceroy](http://bit.ly/2sqRwad)）。因为总督不是 Borg 蒙或君主的组成部分，所以君主的功能要求较少。由于用户可以使用 Viceroy 显示基于两个监控系统的数据的图表，<a id="ref-idm140087958073856"></a>他们可以逐渐从 Borgmon 迁移到 Monarch。

<!-- English original
<a id="ref-metrics_with_purpose"></a>
-->

<a id="ref-metrics_with_purpose"></a>

<!-- English original
<a id="sec-24"></a>
-->

<a id="sec-24"></a>

<!-- English original
## Metrics with Purpose
-->

## 明确指标的用途

<!-- English original
[Chapter 5](05-alerting-on-slos.md#ref-alerting_on_slos) covers how to monitor and alert using SLI metrics when a system’s error budget is under threat. SLI metrics are the first metrics you want to check when SLO-based alerts trigger. <a id="ref-ix_monmet"></a><a id="ref-ix_metricvisuse"></a>These metrics should appear prominently in your service’s dashboard, ideally on its landing page.
-->

[第 5 章](05-alerting-on-slos.md#ref-alerting_on_slos) 介绍了如何在系统的错误预算受到威胁时使用 SLI 指标监控和告警。SLI 指标是你要在基于 SLO 的告警触发时检查的第一个指标。<a id="ref-ix_monmet"></a><a id="ref-ix_metricvisuse"></a>这些指标应该出现在你服务的仪表盘中，最好是在其着陆页上。

<!-- English original
When investigating the cause of an SLO violation, you will most likely not get enough information from the SLO dashboards. These dashboards show that you are violating the SLO, but not necessarily why. What other data should the monitoring dashboards display?
-->

在调查 SLO 违规原因时，你很可能无法从 SLO 仪表盘中获得足够的信息。这些仪表盘表明你违反了 SLO，但不一定是为什么。监控仪表盘应该显示哪些其他数据？

<!-- English original
We’ve found the following guidelines helpful in implementing metrics. These metrics should provide reasonable monitoring that allows you to investigate production issues and also provide a broad range of information about your service.
-->

我们发现以下指南有助于实现指标。这些指标应提供合理的监控，使你能够调查生产问题，并提供有关你的服务的广泛信息。

<!-- English original
<a id="ref-intended_changes"></a>
-->

<a id="ref-intended_changes"></a>

<!-- English original
<a id="sec-25"></a>
-->

<a id="sec-25"></a>

<!-- English original
### Intended Changes
-->

### 计划内变更

<!-- English original
When diagnosing an SLO-based alert, you need to be able to move from alerting metrics that notify you of user-impacting issues to metrics that tell you what is causing these issues.<a id="ref-idm140087958057536"></a><a id="ref-idm140087958060960"></a> Recent intended changes to your service might be at fault. Add monitoring that informs you of any changes in production.<sup><a id="ref-ch04fn4-marker"></a>[4](#ref-ch04fn4)</sup> To determine the trigger, we recommend the following:
-->

在诊断基于 SLO 的告警时，你需要能够从通知你的用户影响问题的告警指标转变为告诉你导致这些问题的原因的指标。<a id="ref-idm140087958057536"></a><a id="ref-idm140087958060960"></a> 最近对你的服务的预期更改可能有问题。添加监控，通知你生产的任何变化。<sup><a id="ref-ch04fn4-marker"></a>[4](#ref-ch04fn4)</sup> 要确定触发器，我们建议以下事项：

<!-- English original
- Monitor the version of the binary.
- Monitor the command-line flags, especially when you use these flags to enable and disable features of the service.
- If configuration data is pushed to your service dynamically, monitor the version of this dynamic configuration.
-->

- 监控二进制版本。
- 监控命令行标志，尤其是在使用这些标志来启用和禁用服务功能时。
- 如果将配置数据动态推送到你的服务，请监控此动态配置的版本。

<!-- English original
If any of these pieces of the system aren’t versioned, you should be able to monitor the timestamp at which it was last built or packaged.
-->

如果系统中的任何这些部分没有版本化，你应该能够监控上次构建或打包的时间戳。

<!-- English original
When you’re trying to correlate an outage with a rollout, it’s much easier to look at a graph/dashboard linked from your alert than to trawl through your CI/CD (continuous integration/continuous delivery) system logs after the fact.
-->

当你尝试将中断与卷展相关联时，从告警中查看链接的图表/仪表盘比在事后浏览你的 CI/CD（连续集成/连续交付）系统日志要容易得多。

<!-- English original
<a id="ref-dependencies"></a>
-->

<a id="ref-dependencies"></a>

<!-- English original
<a id="sec-26"></a>
-->

<a id="sec-26"></a>

<!-- English original
### Dependencies
-->

### 依赖项

<!-- English original
Even if your service didn’t change, any of its dependencies might change or have problems, so <a id="ref-idm140087958051600"></a>you should also <a id="ref-idm140087958047888"></a>monitor <a id="ref-idm140087958045008"></a>responses coming from direct dependencies.
-->

即使你的服务没有改变，它的任何依赖项都可能发生变化或有问题，因此 <a id="ref-idm140087958051600"></a>你还应该 <a id="ref-idm140087958047888"></a>monitor <a id="ref-idm140087958045008"></a> 来自直接依赖项的响应。

<!-- English original
It’s reasonable to export the request and response size in bytes, latency, and response codes for each dependency. When choosing the metrics to graph, keep the four [golden signals](http://bit.ly/2LSLpDQ) in mind.<a id="ref-idm140087958042448"></a><a id="ref-idm140087958040736"></a> You can use additional labels on the metrics to break them down by response code, RPC (remote procedure call) method name, and peer job name.<a id="ref-idm140087958040000"></a>
-->

以字节、延迟和每个依赖项的响应代码导出请求和响应大小是合理的。在选择要绘制的指标时，请记住四个 [金色信号](http://bit.ly/2LSLpDQ)。<a id="ref-idm140087958042448"></a><a id="ref-idm140087958040736"></a> 你可以在指标上使用其他标签，按响应代码、RPC（远程过程调用）方法名称和对等作业名称分解它们。<a id="ref-idm140087958040000"></a>

<!-- English original
Ideally, you can instrument the lower-level RPC client library to export these metrics once, instead of asking each RPC client library to export them.<sup><a id="ref-ch04fn5-marker"></a>[5](#ref-ch04fn5)</sup> Instrumenting the client library provides more consistency and allows you to monitor new dependencies for free.
-->

理想情况下，你可以检测到较低级别的 RPC 客户端库以导出这些指标一次，而不是要求每个 RPC 客户端库导出它们。<sup><a id="ref-ch04fn5-marker"></a>[5](#ref-ch04fn5)</sup> 检测客户端库提供了更高的一致性，并允许你免费监控新的依赖关系。

<!-- English original
You will sometimes come across dependencies that offer a very narrow API, where all functionality is available via a single RPC called <em>Get</em>, <em>Query</em>, or something equally unhelpful, and the actual command is specified as arguments to this RPC. A single instrumentation point in the client library falls short with this type of dependency: you will observe a high variance in latency and some percentage of errors that may or may not indicate that some part of this opaque API is failing entirely. If this dependency is critical, you have a couple of options to monitor it well:
-->

你有时会遇到提供非常窄的 API 的依赖项，其中所有功能都可以通过一个名为 <em>get</em>、<em>query</em> 或同样无用的 RPC 获得，并且实际命令被指定为参数 RPC。客户端库中的单个仪器点与这种依赖关系存在不足：你将观察到延迟的高差异以及可能表明此不透明 API 的某些部分完全失败的错误百分比。如果此依赖关系很关键，你可以通过几个选项来很好地监控它：

<!-- English original
- Export separate metrics to tailor for the dependency, so that the metrics can unpack requests they receive to get at the actual signal.
- Ask the dependency owners to perform a rewrite to export a broader API that supports separate functionality split across separate RPC services and methods.
-->

- 导出单独的度量以定制依赖关系，以便这些指标可以解压他们收到的请求以获取实际信号。
- 要求依赖关系所有者执行重写以导出更广泛的 API，该 API 支持在单独的 RPC 服务和方法之间拆分的单独功能。

<!-- English original
<a id="ref-saturation"></a>
-->

<a id="ref-saturation"></a>

<!-- English original
<a id="sec-27"></a>
-->

<a id="sec-27"></a>

<!-- English original
### Saturation
-->

### 饱和度

<!-- English original
Aim to monitor and track the usage of every resource the service relies upon. <a id="ref-idm140087958027856"></a>Some resources have hard limits you cannot exceed, like RAM, disk, or CPU quota allocated to your application. <a id="ref-idm140087958026880"></a><a id="ref-idm140087958025376"></a><a id="ref-idm140087958023904"></a>Other resources—like open file descriptors, active threads in any thread pools, waiting times in queues, or the volume of written logs—may not have a clear hard limit but still require management.
-->

旨在监控和跟踪服务所依赖的每种资源的使用情况。<a id="ref-idm140087958027856"></a> 有些资源有你不能超过的硬限制，比如分配给应用程序的 RAM、磁盘或 CPU 配额。<a id="ref-idm140087958026880"></a><a id="ref-idm140087958025376"></a><a id="ref-idm140087958023904"></a>其他资源——如打开文件描述符、任何线程池中的活动线程、队列中的等待时间或写入日志的量——可能没有明确的硬限制，但仍需要管理。

<!-- English original
Depending on the programming language in use, you should monitor additional resources:
-->

根据使用的编程语言，你应该监控其他资源：

<!-- English original
- In Java: The heap and [metaspace](http://bit.ly/2J9g3Ha) size, and more specific metrics depending on what type of garbage collection you’re using
- In Go: The number of goroutines
-->

- 在 Java 中：堆和 [metaspace](http://bit.ly/2J9g3Ha) 大小，以及更具体的指标，具体取决于你使用的垃圾收集类型
- 在 Go: goroutines 的数量

<!-- English original
The languages themselves provide varying support to track these resources.
-->

语言本身提供了不同的支持来跟踪这些资源。

<!-- English original
In addition to alerting on significant events as described in [Chapter 5](05-alerting-on-slos.md#ref-alerting_on_slos) you might also need to set up alerting that fires when you approach exhaustion for specific resources, such as:
-->

除了像[第 5 章](05-alerting-on-slos.md#ref-alerting_on_slos)所述那样针对重大事件发出告警，你可能还需要在某些资源即将耗尽时触发告警，例如：

<!-- English original
- When the resource has a hard limit
- When crossing a usage threshold causes performance degradation
-->

- 当资源有硬限制时
- 当跨越使用阈值导致性能下降时

<!-- English original
You should have monitoring metrics to track all resources—even resources that the service manages well. These metrics are vital in capacity and resource planning.
-->

你应该有监控指标来跟踪所有资源——甚至是服务很好地管理的资源。这些指标对容量和资源规划至关重要。

<!-- English original
<a id="ref-status_of_served_traffic"></a>
-->

<a id="ref-status_of_served_traffic"></a>

<!-- English original
<a id="sec-28"></a>
-->

<a id="sec-28"></a>

<!-- English original
### Status of Served Traffic
-->

### 服务流量的处理状态

<!-- English original
It’s a good idea to add metrics or metric labels that allow the dashboards to break down served traffic <a id="ref-idm140087958011536"></a><a id="ref-idm140087958010384"></a>by status code (unless the metrics your service uses for SLI purposes already include this information).<a id="ref-idm140087958010768"></a> Here are some recommendations:
-->

最好添加指标或指标标签，以允许仪表盘按状态代码分解服务流量 <a id="ref-idm140087958011536"></a><a id="ref-idm140087958010384"></a>（除非你的服务用于 SLI 目的的指标已经包含此信息）。<a id="ref-idm140087958010768"></a> 以下是一些建议：

<!-- English original
- For HTTP traffic, monitor all response codes, even if they don’t provide enough signal for alerting, because some can be triggered by incorrect client behavior.
- If you apply rate limits or quota limits to your users, monitor aggregates of how many requests were denied due to lack of quota.
-->

- 对于 HTTP 流量，监控所有响应代码，即使它们没有提供足够的告警信号，因为它们可能会被错误的客户端行为触发。
- 如果你对用户应用费率限制或配额限制，请监控因缺少配额而被拒绝的请求数量的聚合。

<!-- English original
Graphs of this data can help you identify when the volume of errors changes noticeably during a production change.
-->

此数据的图表可以帮助你确定在生产更改期间错误量的显着变化。

<!-- English original
<a id="ref-implementing_purposeful_metrics"></a>
-->

<a id="ref-implementing_purposeful_metrics"></a>

<!-- English original
<a id="sec-29"></a>
-->

<a id="sec-29"></a>

<!-- English original
### Implementing Purposeful Metrics
-->

### 按用途设计指标

<!-- English original
Each exposed metric should serve a purpose. <a id="ref-idm140087958000224"></a><a id="ref-idm140087958000672"></a>Resist the temptation of exporting a handful of metrics just because they are easy to generate. Instead, think about how these metrics will be used. Metric design, or lack thereof, has implications.
-->

每个暴露的指标都应该有一个目的。<a id="ref-idm140087958000224"></a><a id="ref-idm140087958000672"></a>仅仅因为它们很容易生成，就抵制了导出少数指标的诱惑。相反，考虑如何使用这些指标。度量设计或缺乏度量设计具有影响。

<!-- English original
Ideally, metric values used for alerting change dramatically only when the system enters a problem state, and don’t change when a system is operating normally. On the other hand, <a id="ref-idm140087957997936"></a>metrics for debugging don’t have these requirements—they’re intended to provide insight about what is happening when alerts are triggered. Good debugging metrics will point at some aspect of the system that’s potentially causing the issues. When you write a postmortem, think about which additional metrics would have allowed you to diagnose the issue faster.<a id="ref-idm140087957997248"></a><a id="ref-idm140087957996192"></a>
-->

理想情况下，仅当系统进入问题状态时，用于告警的指标值会发生巨大变化，而在系统正常运行时不会发生变化。另一方面，<a id="ref-idm140087957997936"></a> 调试度量没有这些要求——它们旨在提供有关触发告警时发生的情况的见解。良好的调试指标将指向系统的某些可能导致问题的方面。当你编写事后复盘时，请考虑哪些其他指标可以让你更快地诊断问题。<a id="ref-idm140087957997248"></a><a id="ref-idm140087957996192"></a>

<!-- English original
<a id="ref-testing_alerting_logic"></a>
-->

<a id="ref-testing_alerting_logic"></a>

<!-- English original
<a id="sec-30"></a>
-->

<a id="sec-30"></a>

<!-- English original
## Testing Alerting Logic
-->

## 测试告警逻辑

<!-- English original
In an ideal world, monitoring and alerting code should be subject to the same testing standards as code development.<a id="ref-idm140087958002864"></a><a id="ref-idm140087957988000"></a><a id="ref-idm140087957986704"></a> While Prometheus developers are [discussing developing unit tests for monitoring](http://bit.ly/2JcobXe), there is currently no broadly adopted system that allows you to do this.
-->

在理想的世界中，监控和告警代码应遵循与代码开发相同的测试标准。<a id="ref-idm140087958002864"></a> <a id="ref-idm140087957988000"></a> <a id="ref-idm140087957986704"></a> 虽然 Prometheus 开发人员是 [讨论开发用于监控的单元测试](http://bit.ly/2JcobXe)，目前没有广泛采用的系统，允许你执行此操作。

<!-- English original
At Google, we test our monitoring and alerting using a domain-specific language that allows us to create synthetic time series. We then write assertions based upon the values in a derived time series, or the firing status and label presence of specific alerts.
-->

在 Google 中，我们使用特定于域的语言来测试我们的监控和告警，该语言允许我们创建合成时间序列。然后，我们根据派生时间序列中的值或特定告警的触发状态和标签存在编写断言。

<!-- English original
Monitoring and alerting is often a multistage process, which therefore calls for multiple families of unit tests. While this area remains largely underdeveloped, should you want to implement monitoring testing at some point, we recommend a three-tiered approach, as shown in [Figure 4-1](#ref-monitoring_testing_environment_tiers).
-->

监控和告警通常是一个多阶段的过程，因此需要多个单元测试系列。虽然这个领域在很大程度上仍然不发达，但如果你想在某个时候实施监测测试，我们建议采用三层方法，如 [图 4-1](#ref-monitoring_testing_environment_tiers) 所示。

<!-- English original
<a id="ref-monitoring_testing_environment_tiers"></a>
-->

<a id="ref-monitoring_testing_environment_tiers"></a>

<!-- English original
![Monitoring testing environment tiers](assets/tsrw_0401.png)
-->

![监控测试环境层](assets/tsrw_0401.png)

<!-- English original
<em>Figure 4-1. Monitoring testing environment tiers</em>
-->

<em>图 4-1　监控测试环境层</em>

<!-- English original
1. <strong>Binary reporting:</strong> Check that the exported metric variables change in value under certain conditions as expected.
2. <strong>Monitoring configurations:</strong> Make sure that rule evaluation produces expected results, and that specific conditions produce the expected alerts.
3. <strong>Alerting configurations:</strong> Test that generated alerts are routed to a predetermined destination, based on alert label values.
-->

1. <strong>二进制报告：</strong> 检查导出的度量变量在某些条件下的值是否按预期变化。
2. <strong>监控配置：</strong> 确保规则评估产生预期结果，并且特定条件产生预期告警。
3. <strong>告警配置：</strong> 基于告警标签值将生成告警的测试路由到预定目的地。

<!-- English original
If you can’t test your monitoring via synthetic means, or there’s a stage of your monitoring you simply can’t test, consider creating a running system that exports well-known metrics, like number of requests and errors. You can use this system to validate derived time series and alerts. It’s very likely that your alerting rules will not fire for months or years after you configure them, and you need to have confidence that when the metric passes a certain threshold, the correct engineers will be alerted with notifications that make sense.
-->

如果你无法通过综合方法测试你的监控，或者你根本无法测试的监控阶段，请考虑创建一个导出众所周知指标的运行系统，例如请求和错误的数量。你可以使用此系统验证派生的时间序列和告警。你的告警规则很可能在你配置它们后的数月或数年内不会触发，并且你需要有信心，当指标超过某个阈值时，正确的工程师将收到有意义的通知。

<!-- English original
<a id="ref-conclusion-id00012"></a>
-->

<a id="ref-conclusion-id00012"></a>

<!-- English original
<a id="sec-31"></a>
-->

<a id="sec-31"></a>

<!-- English original
## Conclusion
-->

## 结语

<!-- English original
Because the SRE role is responsible for the reliability of systems in production, SREs are often required to be intimately familiar with a service’s monitoring system and its features. Without this knowledge, SREs might not know where to look, how to identify abnormal behavior, or how to find the information they need during an emergency.
-->

由于 SRE 角色负责生产系统在生产中的可靠性，因此通常需要 SRE 熟悉服务的监控系统及其功能。没有这些知识，SRE 可能不知道在哪里看，如何识别异常行为，或者如何在紧急情况下找到他们需要的信息。

<!-- English original
We hope that by pointing out monitoring system features we find useful and why, we can help you evaluate how well your monitoring strategy fits your needs, explore some additional features you might be able to leverage, and consider changes you might want to make. You’ll probably find it useful to combine some source of metrics and logging in your monitoring strategy; the exact mix you need is highly context-dependent. Make sure to collect metrics that serve a particular purpose. That purpose may be to enable better capacity planning, assist in debugging, or directly notify you about problems.
-->

我们希望通过指出我们发现有用的监控系统功能以及为什么，我们可以帮助你评估你的监控策略是否适合你的需求，探索一些你可能能够利用的其他功能，并考虑你可能想要做出的更改。你可能会发现在监控策略中结合一些指标来源和日志记录很有用；你需要的确切组合高度依赖于上下文。确保收集服务于特定目的的指标。该目的可能是为了实现更好的容量规划、协助调试或直接通知你问题。

<!-- English original
Once you have monitoring in place, it needs to be visible and useful. To this end, we also recommend testing your monitoring setup. A good monitoring system pays dividends. It is well worth the investment to put substantial thought into what solutions best meet your needs, and to iterate until you get it right.<a id="ref-idm140087957964320"></a>
-->

一旦你有了监控，它就需要可见和有用。为此，我们还建议测试你的监控设置。一个好的监控系统会带来红利。投入大量思考最能满足你需求的解决方案并进行迭代直到你做对为止是非常值得的。<a id="ref-idm140087957964320"></a>

<!-- English original
## Notes
-->

## 注释

<!-- English original
<a id="ref-ch04fn1"></a><sup>[1](#ref-ch04fn1-marker)</sup> For example, using promtool to verify that your Prometheus config is syntactically correct.
-->

<a id="ref-ch04fn1"></a><sup>[1](#ref-ch04fn1-marker)</sup> 例如，使用 PromTool 验证你的 Prometheus 配置在语法上是否正确。

<!-- English original
<a id="ref-ch04fn2"></a><sup>[2](#ref-ch04fn2-marker)</sup> You can export basic metrics via a common library: an instrumentation framework like [OpenCensus](https://opencensus.io/), or a service mesh like [Istio](https://istio.io/).
-->

<a id="ref-ch04fn2"></a><sup>[2](#ref-ch04fn2-marker)</sup> 你可以通过通用库导出基本指标：如 [OpenCensus](https://opencensus.io/) 的仪器框架或 [istio](https://istio.io/) 之类的服务网格。

<!-- English original
<a id="ref-ch04fn3"></a><sup>[3](#ref-ch04fn3-marker)</sup> See [Chapter 10](http://bit.ly/2svQKYN) of <em>Site Reliability Engineering</em> for Borgmon’s concepts and structure.
-->

<a id="ref-ch04fn3"></a><sup>[3](#ref-ch04fn3-marker)</sup> 有关 Borgmon 的概念和结构，请参见 [第 10 章](http://bit.ly/2svQKYN)，见《<em>站点可靠性工程》</em>。

<!-- English original
<a id="ref-ch04fn4"></a><sup>[4](#ref-ch04fn4-marker)</sup> This is one case where monitoring via logs is appealing, particularly because production changes are relatively infrequent. Whether you use logs or metrics, these changes should be surfaced in your dashboards so they’re easily accessible for debugging production issues.
-->

<a id="ref-ch04fn4"></a><sup>[4](#ref-ch04fn4-marker)</sup> 这是一种通过日志监控很有吸引力的情况，特别是因为生产变化相对较少。无论你使用日志还是指标，这些更改都应该在你的仪表盘中显示，以便可以轻松访问它们以调试生产问题。

<!-- English original
<a id="ref-ch04fn5"></a><sup>[5](#ref-ch04fn5-marker)</sup> See [<em>https://opencensus.io/</em>](https://opencensus.io/) for a set of libraries that provides this.
-->

<a id="ref-ch04fn5"></a><sup>[5](#ref-ch04fn5-marker)</sup> 有关提供此功能的一组库，请参阅 [<em>https://opencensus.io/</em>](https://opencensus.io/)。
