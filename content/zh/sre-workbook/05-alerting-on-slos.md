{
  "title": "第 5 章 基于 SLO 的告警",
  "heading": "第 5 章 基于 SLO 的告警",
  "weight": 13,
  "translationKey": "sre-workbook/05-alerting-on-slos",
  "source": "https://learning.oreilly.com/library/view/the-site-reliability/9781492029496/ch05.html",
  "previous": "04-monitoring",
  "following": "06-eliminating-toil",
  "math": true
}

> **机器翻译**：本页为机器翻译初稿，部分内容已校订。

<!-- English original
# Chapter 5. Alerting on SLOs
-->

<!-- English original
<a id="ref-alerting_on_slos"></a>
-->

<a id="ref-alerting_on_slos"></a>

<!-- English original
<em>By Steven Thurgood<br> with Jess Frame, Anthony Lenton,<br> Carmela Quinito, Anton Tolchanov, and Nejc Trdin</em>
-->

<em>作者：Steven Thurgood<br> 协作：Jess Frame, Anthony Lenton,<br> Carmela Quinito, Anton Tolchanov, and Nejc Trdin</em>

<!-- English original
This chapter explains how to turn your SLOs into actionable alerts on significant events.<a id="ref-ix_alrtSLO"></a><a id="ref-ix_SLOalrt"></a> Both our [first SRE book](http://bit.ly/2kIcNYM) and this book talk about implementing SLOs. We believe that having good SLOs that measure the reliability of your platform, as experienced by your customers, provides the highest-quality indication for when an on-call engineer should respond. Here we give specific guidance on how to turn those SLOs into alerting rules so that you can respond to problems before you consume too much of your error budget.
-->

本章介绍如何利用 SLO 针对重大事件发出需要采取行动的告警。<a id="ref-ix_alrtSLO"></a><a id="ref-ix_SLOalrt"></a>我们的[第一本 SRE 著作](http://bit.ly/2kIcNYM)和本书都讨论了如何落实 SLO。我们认为，如果 SLO 能准确反映客户实际体验到的平台可靠性，就最能帮助值班工程师判断何时需要响应。本章将具体说明如何把这些 SLO 转化为告警规则，以便在消耗过多错误预算之前就着手处理问题。

<!-- English original
Our examples present a series of increasingly complex implementations for alerting metrics and logic; we discuss the utility and shortcomings of each. While our examples use a simple request-driven service and [Prometheus syntax](https://prometheus.io), you can apply this approach in any alerting framework.
-->

我们的示例展示了一系列越来越复杂的用于告警指标和逻辑的实现；我们讨论了每个的实用性和缺点。虽然我们的示例使用简单的请求驱动服务和 [Prometheus 语法](https://prometheus.io)，但你可以在任何告警框架中应用此方法。

<!-- English original
<a id="ref-alerting_considerations"></a>
-->

<a id="ref-alerting_considerations"></a>

<!-- English original
<a id="sec-1"></a>
-->

<a id="sec-1"></a>

<!-- English original
## Alerting Considerations
-->

## 设计告警时的考量

<!-- English original
In order to generate alerts from service level indicators (SLIs) and an error budget, you need<a id="ref-idm140087957955712"></a> a way <a id="ref-idm140087957968992"></a>to combine these two elements into a specific rule. Your goal is to be notified for a <em>significant event</em>: an event that consumes a large fraction of the error budget.
-->

为了从服务等级指标（SLI） 和错误预算生成告警，你需要 <a id="ref-idm140087957955712"></a> 将这两个元素组合到特定规则中的方法 <a id="ref-idm140087957968992"></a>。你的目标是为 <em>重大事件</em> 通知：消耗大部分错误预算的事件。

<!-- English original
Consider the following attributes when evaluating an alerting strategy:
-->

在评估告警策略时考虑以下属性：

<!-- English original
**<dfn>Precision</dfn>**
-->

**<dfn>精确</dfn>**

<!-- English original
The proportion of events detected that were significant. <a id="ref-idm140087957949344"></a>Precision is 100% if every alert corresponds to a significant event. Note that alerting can become particularly sensitive to nonsignificant events during low-traffic periods (discussed in [“Low-Traffic Services and Error Budget Alerting”](#ref-low_traffic_services_and_error_budget_ale)).
-->

检测到的事件的比例显着。<a id="ref-idm140087957949344"></a>如果每个告警对应于一个重大事件，精度为 100%。请注意，告警可能对低流量期间的非显着事件变得特别敏感（在 [“低流量服务和错误预算告警”中讨论”](#ref-low_traffic_services_and_error_budget_ale)）。

<!-- English original
**<dfn>Recall</dfn>**
-->

**<dfn>召回</dfn>**

<!-- English original
The proportion of significant events detected. <a id="ref-idm140087957946000"></a>Recall is 100% if every significant event results in an alert.
-->

检测到的重大事件的比例。<a id="ref-idm140087957946000"></a>如果每个重大事件都会导致告警，则召回率为 100%。

<!-- English original
**<dfn>Detection time</dfn>**
-->

**<dfn>检测时间</dfn>**

<!-- English original
How long it takes to send notifications in various conditions. <a id="ref-idm140087957943008"></a>Long detection times can negatively impact the error budget.
-->

在各种条件下发送通知需要多长时间。<a id="ref-idm140087957943008"></a>长检测时间会对错误预算产生负面影响。

<!-- English original
**<dfn>Reset time</dfn>**
-->

**<dfn>重置时间</dfn>**

<!-- English original
How long alerts fire after an issue is resolved.<a id="ref-idm140087957940752"></a> Long reset times can lead to confusion or to issues being ignored.
-->

问题解决后，告警触发的时间长短。<a id="ref-idm140087957940752"></a> 较长的重置时间可能会导致混淆或被忽略的问题。

<!-- English original
<a id="ref-ways_to_alert_on_significant_events"></a>
-->

<a id="ref-ways_to_alert_on_significant_events"></a>

<!-- English original
<a id="sec-2"></a>
-->

<a id="sec-2"></a>

<!-- English original
## Ways to Alert on Significant Events
-->

## 如何针对重大事件发出告警

<!-- English original
Constructing alert rules for your SLOs can become quite complex.<a id="ref-ix_SLOalrtsig"></a> Here we present six ways to configure alerting on significant events, in order of increasing fidelity, to arrive at an option that offers good control over the four parameters of precision, recall, detection time, and reset time simultaneously. Each of the following approaches addresses a different problem, and some eventually solve multiple problems at the same time. The first three nonviable attempts work toward the latter three viable alerting strategies, with approach 6 being the most viable and most highly recommended option. The first method is simple to implement but inadequate, while the optimal method provides a complete solution to defend an SLO over both the long and the short term.
-->

为你的 SLO 构建告警规则可能会变得相当复杂。<a id="ref-ix_SLOalrtsig"></a> 在这里，我们提出了六种方法来配置重大事件的告警，以提高保真度，以获得对精度、召回、检测时间和复位时间这四个参数的良好控制的选项。以下每种方法都解决了一个不同的问题，有些最终同时解决了多个问题。前三个不可行的尝试致力于后三种可行的告警策略，方法 6 是最可行和最强烈推荐的选择。第一种方法实现简单但不充分，而最优方法为长期和短期内的 SLO 提供了完整的解决方案。

<!-- English original
For the purposes of this discussion, “error budgets” and “error rates” apply to all SLIs, not just those with “error” in their name. In the section [“What to Measure: Using SLIs”](02-implementing-slos.md#ref-what_to_measure_using_slis), we recommend using SLIs that capture the ratio of good events to total events. The error budget gives the number of allowed bad events, and the error rate is the ratio of bad events to total events.
-->

出于本次讨论的目的，“错误预算”和“错误率”适用于所有 SLI，而不仅仅是名称中有“错误”的人。在[“什么测量：使用 SLI”](02-implementing-slos.md#ref-what_to_measure_using_slis)部分中，我们建议使用 SLI 来捕获好事件与总事件的比率。错误预算给出了允许的不良事件的数量，错误率是坏事件与总事件的比率。

<!-- English original
<a id="ref-one_target_error_rate_ge_slo_threshold"></a>
-->

<a id="ref-one_target_error_rate_ge_slo_threshold"></a>

<!-- English original
<a id="sec-3"></a>
-->

<a id="sec-3"></a>

<!-- English original
### 1: Target Error Rate ≥ SLO Threshold
-->

### 方法一：目标错误率 ≥ SLO 阈值

<!-- English original
For the most trivial solution, you can choose a small time window (for example, 10 minutes) and alert if the<a id="ref-idm140087957932880"></a> error rate over that window <a id="ref-idm140087957931136"></a>exceeds the SLO.
-->

对于最简单的解决方案，你可以选择一个小时间窗口（例如，10 分钟）并在<a id="ref-idm140087957932880"></a>该窗口的错误率<a id="ref-idm140087957931136"></a>超过 SLO。

<!-- English original
For example, if the SLO is 99.9% over 30 days, alert if the error rate over the previous 10 minutes is ≥ 0.1%:
-->

例如，如果 SLO 在 30 天内为 99.9%，则在之前 10 分钟的错误率≥ 0.1% 时发出告警：

<!-- English original
~~~
- alert: HighErrorRate
  expr: job:slo_errors_per_request:ratio_rate10m{job="myjob"} >= 0.001
~~~
-->

~~~
- alert: HighErrorRate
  expr: job:slo_errors_per_request:ratio_rate10m{job="myjob"} >= 0.001
~~~

<!-- English original
> **Note**
>
> This 10-minute average is calculated in Prometheus with a Recording rule:
>
> ~~~
> record: job:slo_errors_per_request:ratio_rate10m
> expr:
>   sum(rate(slo_errors[10m])) by (job)
>     /
>   sum(rate(slo_requests[10m])) by (job)
> ~~~
>
> If you don’t export `slo_errors` and `slo_requests` from your job, you can create the time series by renaming a metric:
>
> ~~~
> record: slo_errors
> expr: http_errors
> ~~~
-->

> **注意**
>
> 这个 10 分钟的平均值是在 Prometheus 中计算的，带有记录规则：
>
> ~~~
> record: job:slo_errors_per_request:ratio_rate10m
> expr:
>   sum(rate(slo_errors[10m])) by (job)
>     /
>   sum(rate(slo_requests[10m])) by (job)
> ~~~
>
> 如果你不从作业中导出 `slo_errors` 和 `slo_requests`，则可以通过重命名度量来创建时间序列：
>
> ~~~
> record: slo_errors
> expr: http_errors
> ~~~

<!-- English original
Alerting when the recent error rate is equal to the SLO means that the system detects a budget spend of:
-->

当最近的错误率等于 SLO 时发出告警意味着系统检测到的预算支出：

<!-- English original
$$
\frac{\text{alerting window size}}{\text{reporting period}}
$$
-->

$$
\frac{\text{alerting window size}}{\text{reporting period}}
$$

<!-- English original
[Figure 5-1](#ref-detection_time_for_an_example_service_wit) shows the relationship between detection time and error rate for an example service with an alert window of 10 minutes and a 99.9% SLO.
-->

[图 5-1](#ref-detection_time_for_an_example_service_wit) 显示了告警窗口为 10 分钟和 99.9% SLO 的示例服务的检测时间和错误率之间的关系。

<!-- English original
<a id="ref-detection_time_for_an_example_service_wit"></a>
-->

<a id="ref-detection_time_for_an_example_service_wit"></a>

<!-- English original
![Detection time for an example service with an alert window of 10 minutes and a 99.9% SLO](assets/tsrw_0501.png)
-->

![告警窗口为 10 分钟和 99.9% SLO 的示例服务的检测时间](assets/tsrw_0501.png)

<!-- English original
<em>Figure 5-1. Detection time for an example service with an alert window of 10 minutes and a 99.9% SLO</em>
-->

<em>图 5-1　告警窗口为 10 分钟和 99.9% SLO 的示例服务的检测时间</em>

<!-- English original
[Table 5-1](#ref-pros_and_cons_of_alerting_when_the_immedi) shows the benefits and disadvantages of alerting when the immediate error rate is too high.
-->

[表 5-1](#ref-pros_and_cons_of_alerting_when_the_immedi) 显示了当即时错误率过高时告警的优点和缺点。

<!-- English original
<table class="border" id="ref-pros_and_cons_of_alerting_when_the_immedi">
<caption>Table 5-1. Pros and cons of alerting when the immediate error rate is too high</caption>
<thead>
<tr>
<th><strong>Pros</strong></th>
<th><strong>Cons</strong></th>
</tr>
</thead>
<tbody>
<tr>
<td>
<p>Detection time is good: 0.6 seconds for a total outage.</p>
<p>This alert fires on any event that threatens the SLO, exhibiting good recall.</p>
</td>
<td>
<p>Precision is low: The alert fires on many events that do not threaten the SLO. A 0.1% error rate for 10 minutes would alert, while consuming <em>only 0.02% of the monthly error budget.</em></p>
<p>Taking this example to an extreme, you could receive up to 144 alerts per day every day, not act upon any alerts, and still meet the SLO.</p>
</td>
</tr>
</tbody>
</table>
-->

<table class="border" id="ref-pros_and_cons_of_alerting_when_the_immedi">
<caption>表 5-1　当即时错误率过高时告警的优缺点</caption>
<thead>
<tr>
<th><strong>优点</strong></th>
<th><strong>缺点</strong></th>
</tr>
</thead>
<tbody>
<tr>
<td>
<p>检测速度很快。服务完全中断时，只需 0.6 秒就能检测到。</p>
<p>此告警会对任何威胁 SLO 的事件发出良好的召回。</p>
</td>
<td>
<p>精度低：告警会触发许多不会威胁 SLO 的事件。10 分钟的错误率为 0.1% 的错误率将告警，同时消耗 <em>仅占每月错误预算的 0.02%。</em></p>
<p>以此为例，你每天最多可以收到 144 条告警，而不是对任何告警采取行动，并且仍然符合 SLO。</p>
</td>
</tr>
</tbody>
</table>

<!-- English original
<a id="ref-two_increased_alert_window"></a>
-->

<a id="ref-two_increased_alert_window"></a>

<!-- English original
<a id="sec-4"></a>
-->

<a id="sec-4"></a>

<!-- English original
### 2: Increased Alert Window
-->

### 方法二：延长告警窗口

<!-- English original
We can build upon the preceding example by changing the size of the alert window to improve precision. <a id="ref-idm140087957902672"></a><a id="ref-idm140087957904096"></a>By increasing the window size, you spend a higher budget amount before triggering an alert.
-->

我们可以通过更改告警窗口的大小来提高精度，从而建立在前面的示例中。<a id="ref-idm140087957902672"></a><a id="ref-idm140087957904096"></a>通过增加窗口大小，你在触发告警之前花费了更高的预算金额。

<!-- English original
To keep the [rate of alerts manageable](http://bit.ly/2LQYspl), you decide to be notified only if an event consumes 5% of the 30-day error budget—a 36-hour window:
-->

要保持 [告警率可管理](http://bit.ly/2LQYspl)，你决定仅在事件消耗了 30 天错误预算的 5% 时才通知 - 36 小时窗口：

<!-- English original
~~~
- alert: HighErrorRate
   expr: job:slo_errors_per_request:ratio_rate36h{job="myjob"} > 0.001
~~~
-->

~~~
- alert: HighErrorRate
   expr: job:slo_errors_per_request:ratio_rate36h{job="myjob"} > 0.001
~~~

<!-- English original
Now, the detection time is:
-->

现在，检测时间为：

<!-- English original
$$
\frac{1 - \text{SLO}}{\text{error ratio}} \times \text{alerting window size}
$$
-->

$$
\frac{1 - \text{SLO}}{\text{error ratio}} \times \text{alerting window size}
$$

<!-- English original
[Table 5-2](#ref-pros_and_cons_of_alerting_when_the_error) shows the benefits and disadvantages of alerting when the error rate is too high over a larger window of time.
-->

[表 5-2](#ref-pros_and_cons_of_alerting_when_the_error) 显示了在较大的时间窗口内错误率过高时告警的优点和缺点。

<!-- English original
<table class="border" id="ref-pros_and_cons_of_alerting_when_the_error">
<caption>Table 5-2. Pros and cons of alerting when the error rate is too high over a larger window of time</caption>
<thead>
<tr>
<th><strong>Pros</strong></th>
<th><strong>Cons</strong></th>
</tr>
</thead>
<tbody>
<tr>
<td>
<p>Detection time is still good: 2 minutes and 10 seconds for a complete outage.</p>
<p>Better precision than the previous example: by ensuring that the error rate is sustained for longer, an alert will likely represent a significant threat to the error budget.</p>
</td>
<td>
<p>Very poor reset time: In the case of 100% outage, an alert will fire shortly after 2 minutes, and continue to fire for the next 36 hours.</p>
<p>Calculating rates over longer windows can be expensive in terms of memory or I/O operations, due to the large number of data points.</p>
</td>
</tr>
</tbody>
</table>
-->

<table class="border" id="ref-pros_and_cons_of_alerting_when_the_error">
<caption>表 5-2　当错误率在较大的时间窗口内过高时，告警的利弊</caption>
<thead>
<tr>
<th><strong>优点</strong></th>
<th><strong>缺点</strong></th>
</tr>
</thead>
<tbody>
<tr>
<td>
<p>检测时间仍然良好：完全中断的 2 分 10 秒。</p>
<p>比上一个示例更好的精度：通过确保错误率持续更长时间，告警可能会对错误预算构成重大威胁。</p>
</td>
<td>
<p>非常差的重置时间：在 100% 中断的情况下，告警将在 2 分钟后立即触发，并在接下来的 36 小时内继续触发。</p>
<p>由于大量的数据点，计算较长窗口的速率在内存或 I/O 操作方面可能很昂贵。</p>
</td>
</tr>
</tbody>
</table>

<!-- English original
[Figure 5-2](#ref-error_rate_over_a_36_hour_period) shows that while the error rate over a 36-hour period has fallen to a negligible level, the 36-hour average error rate remains above the threshold.
-->

[图 5-2](#ref-error_rate_over_a_36_hour_period) 显示，虽然 36 小时内的错误率已降至可以忽略的水平，但 36 小时的平均错误率仍高于阈值。

<!-- English original
<a id="ref-error_rate_over_a_36_hour_period"></a>
-->

<a id="ref-error_rate_over_a_36_hour_period"></a>

<!-- English original
![Error rate over a 36-hour period](assets/tsrw_0502.png)
-->

![36 小时内的错误率](assets/tsrw_0502.png)

<!-- English original
<em>Figure 5-2. Error rate over a 36-hour period</em>
-->

<em>图 5-2　36 小时内的错误率</em>

<!-- English original
<a id="ref-three_incrementing_alert_duration"></a>
-->

<a id="ref-three_incrementing_alert_duration"></a>

<!-- English original
<a id="sec-5"></a>
-->

<a id="sec-5"></a>

<!-- English original
### 3: Incrementing Alert Duration
-->

### 方法三：增加触发告警所需的持续时间

<!-- English original
Most monitoring systems allow you to add a duration parameter<a id="ref-idm140087957879584"></a> to the alert criteria so the alert won’t fire unless the <a id="ref-idm140087957878288"></a>value remains above the threshold for some time. You may be tempted to use this parameter as a relatively inexpensive way to add longer windows:
-->

大多数监控系统允许你将持续时间参数 <a id="ref-idm140087957879584"></a> 添加到告警条件，因此告警不会触发，除非 <a id="ref-idm140087957878288"></a> 值在一段时间内保持在阈值以上。你可能会想将此参数用作添加较长窗口的相对便宜的方法：

<!-- English original
~~~
- alert: HighErrorRate
    expr: job:slo_errors_per_request:ratio_rate1m{job="myjob"} > 0.001
    for: 1h
~~~
-->

~~~
- alert: HighErrorRate
    expr: job:slo_errors_per_request:ratio_rate1m{job="myjob"} > 0.001
    for: 1h
~~~

<!-- English original
[Table 5-3](#ref-pros_and_cons_of_using_a_duration_paramet) shows the benefits and disadvantages of using a duration parameter for alerts.
-->

[表 5-3](#ref-pros_and_cons_of_using_a_duration_paramet) 显示了使用持续时间参数进行告警的优点和缺点。

<!-- English original
<table class="border" id="ref-pros_and_cons_of_using_a_duration_paramet">
<caption>Table 5-3. Pros and cons of using a duration parameter for alerts</caption>
<thead>
<tr>
<th><strong>Pros</strong></th>
<th><strong>Cons</strong></th>
</tr>
</thead>
<tbody>
<tr>
<td>Alerts can be higher precision. Requiring a sustained error rate before firing means that alerts are more likely to correspond to a significant event.</td>
<td>
<p>Poor recall and poor detection time: Because the duration does not scale with the severity of the incident, a 100% outage alerts after one hour, the same detection time as a 0.2% outage. The 100% outage would consume 140% of the 30-day budget in that hour.</p>
<p>If the metric even momentarily returns to a level within SLO, the duration timer resets. An SLI that fluctuates between missing SLO and passing SLO may never alert.</p>
</td>
</tr>
</tbody>
</table>
-->

<table class="border" id="ref-pros_and_cons_of_using_a_duration_paramet">
<caption>表 5-3　告警使用持续时间参数的优缺点</caption>
<thead>
<tr>
<th><strong>优点</strong></th>
<th><strong>缺点</strong></th>
</tr>
</thead>
<tbody>
<tr>
<td>告警可以是更高的精度。在触发之前需要持续的错误率意味着告警更有可能对应于重大事件。</td>
<td>
<p>召回不良和检测时间差：由于持续时间不随事件的严重程度而缩放，一小时后出现 100%的中断告警，与 0.2%的中断时间相同。100% 的中断将在该小时内消耗 30 天预算的 140%。</p>
<p>如果度量甚至瞬间恢复到 SLO 内的电平，持续时间计时器将复位。在丢失的 SLO 和通过 SLO 之间波动的 SLI 可能永远不会警觉。</p>
</td>
</tr>
</tbody>
</table>

<!-- English original
For the reasons listed in [Table 5-3](#ref-pros_and_cons_of_using_a_duration_paramet), we do not recommend using durations as part of your SLO-based alerting criteria.<sup><a id="ref-ch05fn1-marker"></a>[1](#ref-ch05fn1)</sup>
-->

由于 [表 5-3](#ref-pros_and_cons_of_using_a_duration_paramet) 中列出的原因，我们不建议将持续时间作为基于 SLO 告警标准的一部分。<sup><a id="ref-ch05fn1-marker"></a>[1](#ref-ch05fn1)</sup>

<!-- English original
[Figure 5-3](#ref-service_with_100percent_error_spikes_ever) shows the average error rate over a 5-minute window of a service with a 10-minute duration before the alert fires. A series of 100% error spikes lasting 5 minutes every 10 minutes never triggers an alert, despite consuming 35% of the error budget.
-->

[图 5-3](#ref-service_with_100percent_error_spikes_ever) 显示了告警触发前 10 分钟持续时间的 5 分钟服务窗口的平均错误率。尽管消耗了 35% 的错误预算，但每 10 分钟持续 5 分钟的一系列 100% 错误峰值永远不会触发告警。

<!-- English original
<a id="ref-service_with_100percent_error_spikes_ever"></a>
-->

<a id="ref-service_with_100percent_error_spikes_ever"></a>

<!-- English original
![A service with 100% error spikes every 10 minutes](assets/tsrw_0503.png)
-->

![每 10 分钟出现 100% 错误峰值的服务](assets/tsrw_0503.png)

<!-- English original
<em>Figure 5-3. A service with 100% error spikes every 10 minutes</em>
-->

<em>图 5-3　每 10 分钟出现 100% 错误峰值的服务</em>

<!-- English original
Each spike consumed almost 12% of the 30-day budget, yet the alert never triggered.
-->

每次飙升消耗了 30 天预算的近 12%，但告警从未触发。

<!-- English original
<a id="ref-four_alert_on_burn_rate"></a>
-->

<a id="ref-four_alert_on_burn_rate"></a>

<!-- English original
<a id="sec-6"></a>
-->

<a id="sec-6"></a>

<!-- English original
### 4: Alert on Burn Rate
-->

### 方法四：按错误预算消耗速率告警

<!-- English original
To improve upon the previous solution, you want to create an alert with good detection time and high precision.<a id="ref-idm140087957860272"></a><a id="ref-idm140087957858896"></a><a id="ref-idm140087957856816"></a> To this end, you can introduce a burn rate to reduce the size of the window while keeping the alert budget spend constant.
-->

为了改进前一种方案，我们希望告警既能迅速发现问题，又有较高的精确率。<a id="ref-idm140087957860272"></a><a id="ref-idm140087957858896"></a><a id="ref-idm140087957856816"></a>为此，可以引入错误预算消耗速率，在保持触发告警所需的预算消耗量不变的情况下缩短窗口。

<!-- English original
<em>Burn rate</em> is how fast, relative to the SLO, the service consumes the error budget. [Figure 5-4](#ref-error_budgets_relative_to_burn_rates) shows the relationship between burn rates and error budgets.
-->

<em>错误预算消耗速率</em> 是相对于 SLO 的速度，服务消耗的错误预算。[图 5-4](#ref-error_budgets_relative_to_burn_rates) 显示了错误预算消耗速率和错误预算之间的关系。

<!-- English original
The example service uses a burn rate of 1, which means that it’s consuming error budget at a rate that leaves you with exactly 0 budget at the end of the SLO’s time window (see [Chapter 4](http://bit.ly/2szBKsK) in our first book). With an SLO of 99.9% over a time window of 30 days, a constant 0.1% error rate uses exactly all of the error budget: a burn rate of 1.
-->

示例服务的错误预算消耗速率为 1。按这个速率消耗，到 SLO 时间窗口结束时，剩余预算恰好为 0（参见第一本书的[第 4 章](http://bit.ly/2szBKsK)）。例如，假设 SLO 为 99.9%，时间窗口为 30 天，错误率一直保持在 0.1% 就会恰好用完全部错误预算，此时消耗速率就是 1。

<!-- English original
<a id="ref-error_budgets_relative_to_burn_rates"></a>
-->

<a id="ref-error_budgets_relative_to_burn_rates"></a>

<!-- English original
![Error budgets relative to burn rates](assets/tsrw_0504.png)
-->

![相对于错误预算消耗速率的错误预算](assets/tsrw_0504.png)

<!-- English original
<em>Figure 5-4. Error budgets relative to burn rates</em>
-->

<em>图 5-4　相对于错误预算消耗速率的错误预算</em>

<!-- English original
[Table 5-4](#ref-burn_rates_and_time_to_complete_budget_ex) shows burn rates, their corresponding error rates, and the time it takes to exhaust the SLO budget.
-->

[表 5-4](#ref-burn_rates_and_time_to_complete_budget_ex) 显示了错误预算消耗速率、相应的错误率以及耗尽 SLO 预算所需的时间。

<!-- English original
<table class="border" id="ref-burn_rates_and_time_to_complete_budget_ex">
<caption>Table 5-4. Burn rates and time to complete budget exhaustion</caption>
<thead>
<tr>
<th><strong>Burn rate</strong></th>
<th><strong>Error rate for a 99.9% SLO</strong></th>
<th><strong>Time to exhaustion</strong></th>
</tr>
</thead>
<tbody>
<tr>
<td>1</td>
<td>0.1%</td>
<td>30 days</td>
</tr>
<tr>
<td>2</td>
<td>0.2%</td>
<td>15 days</td>
</tr>
<tr>
<td>10</td>
<td>1%</td>
<td>3 days</td>
</tr>
<tr>
<td>1,000</td>
<td>100%</td>
<td>43 minutes</td>
</tr>
</tbody>
</table>
-->

<table class="border" id="ref-burn_rates_and_time_to_complete_budget_ex">
<caption>表 5-4　错误预算消耗速率和完成预算耗尽的时间</caption>
<thead>
<tr>
<th><strong>错误预算消耗速率</strong></th>
<th><strong>99.9% SLO 的错误率</strong></th>
<th><strong>筋疲力尽的时间</strong></th>
</tr>
</thead>
<tbody>
<tr>
<td>1</td>
<td>0.1%</td>
<td>30 天</td>
</tr>
<tr>
<td>2</td>
<td>0.2%</td>
<td>15 天</td>
</tr>
<tr>
<td>10</td>
<td>1%</td>
<td>3 天</td>
</tr>
<tr>
<td>1,000</td>
<td>100%</td>
<td>43 分钟</td>
</tr>
</tbody>
</table>

<!-- English original
By keeping the alert window fixed at one hour and deciding that a 5% error budget spend is significant enough to notify someone, you can derive the burn rate to use for the alert.
-->

通过将告警窗口保持在 1 小时并确定 5% 的错误预算支出足以通知某人，你可以得出用于告警的错误预算消耗速率。

<!-- English original
For burn rate–based alerts, the time taken for an alert to fire is:
-->

对于基于错误预算消耗速率的告警，告警触发的时间为：

<!-- English original
$$
\frac{1 - \text{SLO}}{\text{error ratio}} \times \text{alerting window size} \times \text{burn rate}
$$
-->

$$
\frac{1 - \text{SLO}}{\text{error ratio}} \times \text{alerting window size} \times \text{burn rate}
$$

<!-- English original
The error budget consumed by the time the alert fires is:
-->

告警触发时所消耗的错误预算为：

<!-- English original
$$
\frac{\text{burn rate} \times \text{alerting window size}}{\text{period}}
$$
-->

$$
\frac{\text{burn rate} \times \text{alerting window size}}{\text{period}}
$$

<!-- English original
Five percent of a 30-day error budget spend over one hour requires a burn rate of 36. The alerting rule now becomes:
-->

如果一小时内消耗了 30 天错误预算的 5%，消耗速率就是 36。告警规则相应地改为：

<!-- English original
~~~
- alert: HighErrorRate
  expr: job:slo_errors_per_request:ratio_rate1h{job="myjob"} > 36 * 0.001
~~~
-->

~~~
- alert: HighErrorRate
  expr: job:slo_errors_per_request:ratio_rate1h{job="myjob"} > 36 * 0.001
~~~

<!-- English original
[Table 5-5](#ref-pros_and_cons_of_alerting_based_on_burn_r) shows the benefits and limitations of alerting based on burn rate.
-->

[表 5-5](#ref-pros_and_cons_of_alerting_based_on_burn_r) 显示了基于错误预算消耗速率的告警的好处和局限性。

<!-- English original
<table class="border" id="ref-pros_and_cons_of_alerting_based_on_burn_r">
<caption>Table 5-5. Pros and cons of alerting based on burn rate</caption>
<thead>
<tr>
<th><strong>Pros</strong></th>
<th><strong>Cons</strong></th>
</tr>
</thead>
<tbody>
<tr>
<td>
<p>Good precision: This strategy chooses a significant portion of error budget spend upon which to alert.</p>
<p>Shorter time window, which is cheaper to calculate.</p>
<p>Good detection time.</p>
<p>Better reset time: 58 minutes.</p>
</td>
<td>
<p>Low recall: A 35x burn rate never alerts, but consumes all of the 30-day error budget in 20.5 hours.</p>
<p>Reset time: 58 minutes is still too long.</p>
</td>
</tr>
</tbody>
</table>
-->

<table class="border" id="ref-pros_and_cons_of_alerting_based_on_burn_r">
<caption>表 5-5　基于错误预算消耗速率的告警的优缺点</caption>
<thead>
<tr>
<th><strong>优点</strong></th>
<th><strong>缺点</strong></th>
</tr>
</thead>
<tbody>
<tr>
<td>
<p>良好的精确度：此策略选择了很大一部分错误预算支出来提醒。</p>
<p>更短的时间窗口，计算更便宜。</p>
<p>良好的检测时间。</p>
<p>更好的重置时间：58 分钟。</p>
</td>
<td>
<p>召回率低：35 倍的错误预算消耗速率从不提醒，但会在 20.5 小时内消耗掉所有 30 天的错误预算。</p>
<p>重置时间：58 分钟仍然太长。</p>
</td>
</tr>
</tbody>
</table>

<!-- English original
<a id="ref-five_multiple_burn_rate_alerts"></a>
-->

<a id="ref-five_multiple_burn_rate_alerts"></a>

<!-- English original
<a id="sec-7"></a>
-->

<a id="sec-7"></a>

<!-- English original
### 5: Multiple Burn Rate Alerts
-->

### 方法五：按多档消耗速率告警

<!-- English original
Your alerting logic can use multiple burn rates and time windows, and fire alerts when burn rates surpass a specified threshold.<a id="ref-idm140087957813648"></a><a id="ref-idm140087957811888"></a><a id="ref-idm140087957809856"></a> This option retains the benefits of alerting on burn rates and ensures that you don’t overlook lower (but still significant) error rates.
-->

你的告警逻辑可以使用多个错误预算消耗速率和时间窗口，并在错误预算消耗速率超过指定阈值时发出告警。<a id="ref-idm140087957813648"></a><a id="ref-idm140087957811888"></a><a id="ref-idm140087957809856"></a> 此选项保留了提醒错误预算消耗速率的好处，并确保你不会忽视较低（但仍然显着）的错误率。

<!-- English original
It’s also a good idea to set up ticket notifications for incidents that typically go unnoticed but can exhaust your error budget if left unchecked—for example, a 10% budget consumption in three days. This rate of errors catches significant events, but since the rate of budget consumption provides adequate time to address the event, you don’t need to page someone.
-->

为通常不会被注意但如果不选中的情况下会耗尽错误预算的事件，设置工单通知也是一个好主意——例如，在三天内的预算消耗量为 10%。这种错误率会捕捉到重大事件，但由于预算消耗率为解决事件提供了足够的时间，因此你无需呼叫某人。

<!-- English original
We recommend 2% budget consumption in one hour and 5% budget consumption in six hours as reasonable starting numbers for paging, and 10% budget consumption in three days as a good baseline for ticket alerts. The appropriate numbers depend on the service and the baseline page load. For busier services, and depending on on-call responsibilities over weekends and holidays, you may want ticket alerts for the six-hour window.
-->

我们建议先用以下阈值。若一小时内消耗了 2% 的预算，或六小时内消耗了 5% 的预算，就通知值班人员。若三天内消耗了 10% 的预算，则创建工单。具体数值取决于服务本身和平时的值班告警负荷。对于较繁忙的服务，还可以根据周末和节假日的值班安排，考虑把六小时窗口的告警也改为工单。

<!-- English original
[Table 5-6](#ref-recommended_time_windows_and_burn_rates_f) shows the corresponding burn rates and time windows for percentages of SLO budget consumed.
-->

[表 5-6](#ref-recommended_time_windows_and_burn_rates_f) 显示了 SLO 预算消耗百分比的相应错误预算消耗速率和时间窗口。

<!-- English original
<table class="border" id="ref-recommended_time_windows_and_burn_rates_f">
<caption>Table 5-6. Recommended time windows and burn rates for percentages of SLO budget consumed</caption>
<thead>
<tr>
<th><strong>SLO budget consumption</strong></th>
<th><strong>Time window</strong></th>
<th><strong>Burn rate</strong></th>
<th><strong>Notification</strong></th>
</tr>
</thead>
<tbody>
<tr>
<td>2%</td>
<td>1 hour</td>
<td>14.4</td>
<td>Page</td>
</tr>
<tr>
<td>5%</td>
<td>6 hours</td>
<td>6</td>
<td>Page</td>
</tr>
<tr>
<td>10%</td>
<td>3 days</td>
<td>1</td>
<td>Ticket</td>
</tr>
</tbody>
</table>
-->

<table class="border" id="ref-recommended_time_windows_and_burn_rates_f">
<caption>表 5-6　建议的 SLO 预算百分比的时间窗口和错误预算消耗速率</caption>
<thead>
<tr>
<th><strong>SLO 预算消费</strong></th>
<th><strong>时间窗口</strong></th>
<th><strong>错误预算消耗速率</strong></th>
<th><strong>通知</strong></th>
</tr>
</thead>
<tbody>
<tr>
<td>2%</td>
<td>1 小时</td>
<td>14.4</td>
<td>页</td>
</tr>
<tr>
<td>5%</td>
<td>6 小时</td>
<td>6</td>
<td>页</td>
</tr>
<tr>
<td>10%</td>
<td>3 天</td>
<td>1</td>
<td>票</td>
</tr>
</tbody>
</table>

<!-- English original
The alerting configuration may look like something like:
-->

告警配置可能类似于：

<!-- English original
~~~
expr: (
        job:slo_errors_per_request:ratio_rate1h{job="myjob"} > (14.4*0.001)
      or
        job:slo_errors_per_request:ratio_rate6h{job="myjob"} > (6*0.001)
      )
severity: page

expr: job:slo_errors_per_request:ratio_rate3d{job="myjob"} > 0.001
severity: ticket
~~~
-->

~~~
expr: (
        job:slo_errors_per_request:ratio_rate1h{job="myjob"} > (14.4*0.001)
      or
        job:slo_errors_per_request:ratio_rate6h{job="myjob"} > (6*0.001)
      )
severity: page

expr: job:slo_errors_per_request:ratio_rate3d{job="myjob"} > 0.001
severity: ticket
~~~

<!-- English original
[Figure 5-5](#ref-error_ratecomma_detection_timecomma_and_a) shows the detection time and alert type according to the error rate.
-->

[图 5-5](#ref-error_ratecomma_detection_timecomma_and_a) 显示了根据错误率的检测时间和告警类型。

<!-- English original
<a id="ref-error_ratecomma_detection_timecomma_and_a"></a>
-->

<a id="ref-error_ratecomma_detection_timecomma_and_a"></a>

<!-- English original
![Error rate, detection time, and alert notification](assets/tsrw_0505.png)
-->

![错误率、检测时间和告警通知](assets/tsrw_0505.png)

<!-- English original
<em>Figure 5-5. Error rate, detection time, and alert notification</em>
-->

<em>图 5-5　错误率、检测时间和告警通知</em>

<!-- English original
Multiple burn rates allow you to adjust the alert to give appropriate priority based on how quickly you have to respond. If an issue will exhaust the error budget within hours or a few days, sending an active notification is appropriate. Otherwise, a ticket-based notification to address the alert the next working day is more appropriate.<sup><a id="ref-ch05fn2-marker"></a>[2](#ref-ch05fn2)</sup>
-->

多重错误预算消耗速率允许你根据需要响应的速度调整告警以给予适当的优先级。如果某个问题将在数小时或数天内耗尽错误预算，发送主动通知是合适的。否则，在下一个工作日解决告警的基于工单的通知更合适。<sup><a id="ref-ch05fn2-marker"></a>[2](#ref-ch05fn2)</sup>

<!-- English original
[Table 5-7](#ref-pros_and_cons_of_using_multiple_burn_rate) lists the benefits and disadvantages of using multiple burn rates.
-->

[表 5-7](#ref-pros_and_cons_of_using_multiple_burn_rate) 列出了使用多重错误预算消耗速率的优点和缺点。

<!-- English original
<table class="border" id="ref-pros_and_cons_of_using_multiple_burn_rate">
<caption>Table 5-7. Pros and cons of using multiple burn rates</caption>
<thead>
<tr>
<th><strong>Pros</strong></th>
<th><strong>Cons</strong></th>
</tr>
</thead>
<tbody>
<tr>
<td>
<p>Ability to adapt the monitoring configuration to many situations according to criticality: alert quickly if the error rate is high; alert eventually if the error rate is low but sustained.</p>
<p>Good precision, as with all fixed-budget portion alert approaches.</p>
<p>Good recall, because of the three-day window.</p>
<p>Ability to choose the most appropriate alert type based upon how quickly someone has to react to defend the SLO.</p>
</td>
<td>
<p>More numbers, window sizes, and thresholds to manage and reason about.</p>
<p>An even longer reset time, as a result of the three-day window.</p>
<p>To avoid multiple alerts from firing if all conditions are true, you need to implement alert suppression. For example: 10% budget spend in five minutes also means that 5% of the budget was spent in six hours, and 2% of the budget was spent in one hour. This scenario will trigger three notifications unless the monitoring system is smart enough to prevent it from doing so.</p>
</td>
</tr>
</tbody>
</table>
-->

<table class="border" id="ref-pros_and_cons_of_using_multiple_burn_rate">
<caption>表 5-7　使用多重错误预算消耗速率的优缺点</caption>
<thead>
<tr>
<th><strong>优点</strong></th>
<th><strong>缺点</strong></th>
</tr>
</thead>
<tbody>
<tr>
<td>
<p>能够根据关键性调整监控配置的能力：如果错误率高，则快速告警；如果错误率低但持续，则最终告警。</p>
<p>良好的精度，与所有固定预算部分告警方法一样。</p>
<p>好回忆，因为三天的窗口。</p>
<p>能够根据某人为保护 SLO 做出反应的速度选择最合适的告警类型。</p>
</td>
<td>
<p>更多的数字、窗口大小和阈值来管理和推理。</p>
<p>由于三天的窗口，重置时间更长。</p>
<p>如果所有条件都为 true，要避免多个告警触发，你需要实施告警抑制。例如：5 分钟内 10% 的预算支出也意味着 5% 的预算在 6 小时内花费，2% 的预算在 1 小时内花费。除非监控系统足够智能以防止其这样做，否则此方案将触发三个通知。</p>
</td>
</tr>
</tbody>
</table>

<!-- English original
<a id="ref-six_multiwindowcomma_multi_burn_rate_aler"></a>
-->

<a id="ref-six_multiwindowcomma_multi_burn_rate_aler"></a>

<!-- English original
<a id="sec-8"></a>
-->

<a id="sec-8"></a>

<!-- English original
### 6: Multiwindow, Multi-Burn-Rate Alerts
-->

### 方法六：结合多个窗口和多档消耗速率告警

<!-- English original
We can enhance the multi-burn-rate alerts in iteration 5 to notify us only when we’re <em>still</em> actively burning through the budget—thereby reducing the number of false positives.<a id="ref-idm140087957769472"></a><a id="ref-idm140087957771840"></a><a id="ref-idm140087957769744"></a> To do this, we need to add another parameter: a shorter window to check if the error budget is still being consumed as we trigger the alert.
-->

我们可以在迭代 5 中增强多错误预算消耗速率告警，以便仅在我们 <em>仍</em> 仍在积极运行预算时通知我们，从而减少误报的数量。<a id="ref-idm140087957769472"></a><a id="ref-idm140087957771840"></a><a id="ref-idm140087957769744"></a> 为此，我们需要添加另一个参数：在我们触发告警时，一个较短的窗口来检查错误预算是否仍在使用中。

<!-- English original
A good guideline is to make the short window 1/12 the duration of the long window, as shown in [Figure 5-6](#ref-short_and_long_windows_for_alerting). The graph shows both alerting threshold. After experiencing 15% errors for 10 minutes, the short window average goes over the alerting threshold immediately, and the long window average goes over the threshold after 5 minutes, at which point the alert starts firing. The short window average drops below the threshold 5 minutes after the errors stop, at which point the alert stops firing. The long window average drops below the threshold 60 minutes after the errors stop.
-->

一个好的指导方针是使短窗口的 1/12 的长窗持续时间，如 [图 5-6](#ref-short_and_long_windows_for_alerting) 所示。该图显示了两个告警阈值。10 分钟内出现 15%错误后，短窗口平均值会立即超过告警阈值，5 分钟后长窗口平均值越过阈值，此时告警开始触发。错误停止后 5 分钟，短窗口平均值低于阈值，此时告警停止触发。错误停止后 60 分钟，长窗口平均值低于阈值。

<!-- English original
<a id="ref-short_and_long_windows_for_alerting"></a>
-->

<a id="ref-short_and_long_windows_for_alerting"></a>

<!-- English original
![Short and long windows for alerting](assets/tsrw_0506.png)
-->

![用于告警的短和长窗口](assets/tsrw_0506.png)

<!-- English original
<em>Figure 5-6. Short and long windows for alerting</em>
-->

<em>图 5-6　用于告警的短和长窗口</em>

<!-- English original
For example, you can send a page-level alert when you exceed the 14.4x burn rate over both the previous one hour and the previous five minutes. This alert fires only once you’ve consumed 2% of the budget, but exhibits a better reset time by ceasing to fire five minutes later, rather than one hour later:
-->

例如，当过去一小时和过去五分钟两个窗口内的错误预算消耗速率都超过 14.4 倍时，可以向值班人员发出告警。此时仍要消耗 2% 的预算才会触发告警，但告警恢复得更快。问题消失后，只需五分钟就能解除告警，无须等上一小时：

<!-- English original
~~~
expr: (
        job:slo_errors_per_request:ratio_rate1h{job="myjob"} > (14.4*0.001)
      and
        job:slo_errors_per_request:ratio_rate5m{job="myjob"} > (14.4*0.001)
      )
    or
      (
        job:slo_errors_per_request:ratio_rate6h{job="myjob"} > (6*0.001)
      and
        job:slo_errors_per_request:ratio_rate30m{job="myjob"} > (6*0.001)
      )
severity: page

expr: (
        job:slo_errors_per_request:ratio_rate24h{job="myjob"} > (3*0.001)
      and
        job:slo_errors_per_request:ratio_rate2h{job="myjob"} > (3*0.001)
      )
    or
      (
        job:slo_errors_per_request:ratio_rate3d{job="myjob"} > 0.001
      and
        job:slo_errors_per_request:ratio_rate6h{job="myjob"} > 0.001
      )
severity: ticket
~~~
-->

~~~
expr: (
        job:slo_errors_per_request:ratio_rate1h{job="myjob"} > (14.4*0.001)
      and
        job:slo_errors_per_request:ratio_rate5m{job="myjob"} > (14.4*0.001)
      )
    or
      (
        job:slo_errors_per_request:ratio_rate6h{job="myjob"} > (6*0.001)
      and
        job:slo_errors_per_request:ratio_rate30m{job="myjob"} > (6*0.001)
      )
severity: page

expr: (
        job:slo_errors_per_request:ratio_rate24h{job="myjob"} > (3*0.001)
      and
        job:slo_errors_per_request:ratio_rate2h{job="myjob"} > (3*0.001)
      )
    or
      (
        job:slo_errors_per_request:ratio_rate3d{job="myjob"} > 0.001
      and
        job:slo_errors_per_request:ratio_rate6h{job="myjob"} > 0.001
      )
severity: ticket
~~~

<!-- English original
We recommend the parameters listed in [Table 5-8](#ref-recommended_parameters_for_an_slo_based_a) as the starting point for your SLO-based alerting configuration.
-->

我们推荐 [表 5-8](#ref-recommended_parameters_for_an_slo_based_a) 中列出的参数作为基于 SLO 告警配置的起点。

<!-- English original
<table class="border" id="ref-recommended_parameters_for_an_slo_based_a">
<caption>Table 5-8. Recommended parameters for a 99.9% SLO alerting configuration</caption>
<thead>
<tr>
<th><strong>Severity</strong></th>
<th><strong>Long window</strong></th>
<th><strong>Short window</strong></th>
<th><strong>Burn rate</strong></th>
<th><strong>Error budget consumed</strong></th>
</tr>
</thead>
<tbody>
<tr>
<td>Page</td>
<td>1 hour</td>
<td>5 minutes</td>
<td>14.4</td>
<td>2%</td>
</tr>
<tr>
<td>Page</td>
<td>6 hours</td>
<td>30 minutes</td>
<td>6</td>
<td>5%</td>
</tr>
<tr>
<td>Ticket</td>
<td>3 days</td>
<td>6 hours</td>
<td>1</td>
<td>10%</td>
</tr>
</tbody>
</table>
-->

<table class="border" id="ref-recommended_parameters_for_an_slo_based_a">
<caption>表 5-8　99.9% SLO 告警配置的推荐参数</caption>
<thead>
<tr>
<th><strong>严重性</strong></th>
<th><strong>长窗</strong></th>
<th><strong>短窗口</strong></th>
<th><strong>错误预算消耗速率</strong></th>
<th><strong>消耗的错误预算</strong></th>
</tr>
</thead>
<tbody>
<tr>
<td>页</td>
<td>1 小时</td>
<td>5 分钟</td>
<td>14.4</td>
<td>2%</td>
</tr>
<tr>
<td>页</td>
<td>6 小时</td>
<td>30 分钟</td>
<td>6</td>
<td>5%</td>
</tr>
<tr>
<td>票</td>
<td>3 天</td>
<td>6 小时</td>
<td>1</td>
<td>10%</td>
</tr>
</tbody>
</table>

<!-- English original
We have found that alerting based on multiple burn rates is a powerful way to implement SLO-based alerting.
-->

我们发现，基于多重错误预算消耗速率的告警是实现基于 SLO 的告警的强大方法。

<!-- English original
[Table 5-9](#ref-pros_and_cons_of_using_multiple_b-id00013) shows the benefits and limitations of using multiple burn rates and window sizes.
-->

[表 5-9](#ref-pros_and_cons_of_using_multiple_b-id00013) 显示了使用多种错误预算消耗速率和窗口尺寸的优点和局限性。

<!-- English original
<table class="border" id="ref-pros_and_cons_of_using_multiple_b-id00013">
<caption>Table 5-9. Pros and cons of using multiple burn rates and window sizes</caption>
<thead>
<tr>
<th><strong>Pros</strong></th>
<th><strong>Cons</strong></th>
</tr>
</thead>
<tbody>
<tr>
<td>
<p>A flexible alerting framework that allows you to control the type of alert according to the severity of the incident and the requirements of the organization.</p>
<p>Good precision, as with all fixed-budget portion alert approaches.</p>
<p>Good recall, because of the three-day window.</p>
</td>
<td>Lots of parameters to specify, which can make alerting rules hard to manage. For more on managing alerting rules, see <a href="#ref-alerting_at_scale">“Alerting at Scale”</a>.</td>
</tr>
</tbody>
</table>
-->

<table class="border" id="ref-pros_and_cons_of_using_multiple_b-id00013">
<caption>表 5-9　使用多个错误预算消耗速率和窗口大小的优缺点</caption>
<thead>
<tr>
<th><strong>优点</strong></th>
<th><strong>缺点</strong></th>
</tr>
</thead>
<tbody>
<tr>
<td>
<p>一个灵活的告警框架，允许你根据事件的严重程度和组织的要求来控制告警的类型。</p>
<p>良好的精度，与所有固定预算部分告警方法一样。</p>
<p>好回忆，因为三天的窗口。</p>
</td>
<td>许多参数需要指定，这会使告警规则难以管理。有关管理告警规则的更多信息，请参阅 <a href="#ref-alerting_at_scale">“大规模告警”</a>。</td>
</tr>
</tbody>
</table>

<!-- English original
<a id="ref-low_traffic_services_and_error_budget_ale"></a>
-->

<a id="ref-low_traffic_services_and_error_budget_ale"></a>

<!-- English original
<a id="sec-9"></a>
-->

<a id="sec-9"></a>

<!-- English original
## Low-Traffic Services and Error Budget Alerting
-->

## 低流量服务与错误预算告警

<!-- English original
The multiwindow, multi-burn-rate approach just<a id="ref-idm140087957732768"></a> detailed works <a id="ref-ix_SLOalrtlow"></a>well when a sufficiently high rate of incoming requests provides a meaningful signal when an issue arises.<a id="ref-ix_alrtSLOlow"></a><a id="ref-ix_errbudalrt"></a><a id="ref-ix_lowtr"></a> However, these approaches can cause problems for systems that receive a low rate of requests. If a system has either a low number of users or natural low-traffic periods (such as nights and weekends), you may need to alter your approach.
-->

多窗口、多错误预算消耗速率的方法只是<a id="ref-idm140087957732768"></a>详细工作<a id="ref-ix_SLOalrtlow"></a>当出现问题时，足够高的传入请求率提供有意义的信号时。<a id="ref-ix_alrtSLOlow"></a><a id="ref-ix_errbudalrt"></a><a id="ref-ix_lowtr"></a> 但是，这些方法可能会导致接收低请求率的系统出现问题。如果一个系统的用户数量较少或流量自然低（例如夜间和周末），你可能需要改变你的方法。

<!-- English original
It’s harder to automatically distinguish unimportant events in low-traffic services. For example, if a system receives 10 requests per hour, then a single failed request results in an hourly error rate of 10%. For a 99.9% SLO, this request constitutes a 1,000x burn rate and would page immediately, as it consumed 13.9% of the 30-day error budget. This scenario allows for only seven failed requests in 30 days. Single requests can fail for a large number of ephemeral and uninteresting reasons that aren’t necessarily cost-effective to solve in the same way as large systematic outages.
-->

对于低流量服务，自动筛掉无关紧要的事件更难。假设系统每小时收到 10 个请求，只要有一个请求失败，这一小时的错误率就达到 10%。对于 99.9% 的 SLO，书中给出的消耗速率是 1,000 倍。这一次失败就会消耗 30 天错误预算的 13.9%，立即触发值班告警。在这个场景下，30 天内只允许 7 个请求失败。单个请求失败可能源于各种短暂、无须深究的问题。如果像处理大范围系统性中断那样投入资源解决这些问题，成本未必划算。

> 译注：英文原文写的是 1,000 倍。按本章定义，此例的错误预算消耗速率应为 10% ÷ (100% − 99.9%) = 100 倍。每小时 10 个请求，30 天共 7,200 个请求，允许失败 7.2 次。因此，一次失败确实消耗了约 13.9% 的月度错误预算。

<!-- English original
The best solution depends on the nature of the service: what is the impact<sup><a id="ref-ch05fn3-marker"></a>[3](#ref-ch05fn3)</sup> of a single failed request? A high-availability target may be appropriate if failed requests are one-off, high-value requests that aren’t retried. It may make sense from a business perspective to investigate every single failed request. However, in this case, the alerting system notifies you of an error too late.
-->

最好的解决方案取决于服务的性质：单个失败请求的影响<sup><a id="ref-ch05fn3-marker"></a>[3](#ref-ch05fn3)</sup> 是什么？如果失败的请求是一次性的、高价值的请求并未重试，高可用性目标可能是合适的。从业务角度调查每个失败的请求可能是有意义的。但是，在这种情况下，告警系统会将错误通知你为时已晚。

<!-- English original
We recommend a few key options to handle a low-traffic service:
-->

我们推荐几个关键的选项来处理低流量服务：

<!-- English original
- Generate artificial traffic to compensate for the lack of signal from real users.
- Combine smaller services into a larger service for monitoring purposes.
- Modify the product so that either:

  - It takes more requests to qualify a single incident as a failure.
  - The impact of a single failure is lower.
-->

- 生成人工流量以弥补来自真实用户的信号缺失。
- 将较小的服务组合成更大的服务以进行监控。
- 修改产品，使：

  - 将单个事件定为失败需要更多请求。
  - 单次故障的影响较小。

<!-- English original
<a id="ref-generating_artificial_traffic"></a>
-->

<a id="ref-generating_artificial_traffic"></a>

<!-- English original
<a id="sec-10"></a>
-->

<a id="sec-10"></a>

<!-- English original
### Generating Artificial Traffic
-->

### 生成模拟流量

<!-- English original
A system can synthesize user activity to check for potential errors and high-latency requests.<a id="ref-idm140087957709888"></a><a id="ref-idm140087957711008"></a> In the absence of real users, your monitoring system can detect synthetic errors and requests, so your on-call engineers can respond to issues before they impact too many actual users.
-->

系统可以综合用户活动来检查潜在的错误和高延迟请求。<a id="ref-idm140087957709888"></a><a id="ref-idm140087957711008"></a> 在没有真实用户的情况下，你的监控系统可以检测到合成错误和请求，因此你的值班工程师可以在问题影响太多实际用户之前做出响应。

<!-- English original
Artificial traffic provides more signals to work with, and allows you to reuse your existing monitoring logic and SLO values. You may even already have most of the necessary traffic-generating components, such as black-box probers and integration tests.<a id="ref-idm140087957705056"></a>
-->

人工流量提供了更多的信号，并允许你重复使用现有的监控逻辑和 SLO 值。你甚至可能已经拥有大部分必要的流量生成组件，例如黑盒探测器和集成测试。<a id="ref-idm140087957705056"></a>

<!-- English original
Generating artificial load does have some downsides. Most services that warrant SRE support are complex, and have a large system control surface. Ideally, the system should be designed and built for monitoring using artificial traffic. Even for a nontrivial service, you can synthesize only a small portion of the total number of user request types. For a stateful service, the greater number of states exacerbates this problem.
-->

生成人工负载确实有一些缺点。大多数支持 SRE 支持的服务都很复杂，并且具有大型系统控制表面。理想情况下，该系统应设计和构建用于使用人工流量进行监控。即使对于非平凡的服务，你也只能综合用户请求类型总数的一小部分。对于有状态的服务，更多的国家加剧了这个问题。

<!-- English original
Additionally, if an issue affects real users but doesn’t affect artificial traffic, the successful artificial requests hide the real user signal, so you aren’t notified that users see errors.
-->

此外，如果问题影响真实用户但不影响人工流量，成功的人工请求会隐藏真实用户信号，因此不会通知你用户看到错误。

<!-- English original
<a id="ref-combining_services"></a>
-->

<a id="ref-combining_services"></a>

<!-- English original
<a id="sec-11"></a>
-->

<a id="sec-11"></a>

<!-- English original
### Combining Services
-->

### 合并多个服务

<!-- English original
If multiple low-traffic services contribute to one overall function, combining their requests into a single higher-level group can detect significant events more precisely and with fewer false positives.<a id="ref-idm140087957701120"></a><a id="ref-idm140087957699056"></a> For this approach to work, the services must be related in some way—you can combine microservices that form part of the same product, or multiple request types handled by the same binary.<a id="ref-idm140087957698368"></a>
-->

如果多个低流量服务有助于一个整体功能，那么将它们的请求组合到一个更高层次的组中可以更准确地检测重要事件，并且具有更少的误报。<a id="ref-idm140087957701120"></a><a id="ref-idm140087957699056"></a> 对于这种工作方式，服务必须以某种方式相关联——你可以组合构成同一产品一部分的微服务，或由同一二进制处理的多个请求类型。<a id="ref-idm140087957698368"></a>

<!-- English original
A downside to combining services is that a complete failure of an individual service may not count as a significant event. You can increase the likelihood that a failure will affect the group as a whole by choosing services with a shared failure domain, such as a common backend database. You can still use longer-period alerts that eventually catch these 100% failures for individual services.
-->

组合服务的一个缺点是单个服务的完全失败可能不算作重大事件。你可以通过选择具有共享故障域（例如公共后端数据库）的服务来增加故障将影响整个组的可能性。你仍然可以使用更长周期的告警，最终捕获单个服务的这些 100% 故障。

<!-- English original
<a id="ref-making_service_and_infrastructure_changes"></a>
-->

<a id="ref-making_service_and_infrastructure_changes"></a>

<!-- English original
<a id="sec-12"></a>
-->

<a id="sec-12"></a>

<!-- English original
### Making Service and Infrastructure Changes
-->

### 调整服务和基础设施

<!-- English original
Alerting on significant events aims to provide sufficient notice to mitigate problems before they exhaust the entire error budget.<a id="ref-idm140087957696000"></a><a id="ref-idm140087957694656"></a> If you can’t adjust the monitoring to be less sensitive to ephemeral events, and generating synthetic traffic is impractical, you might instead consider changing the service to reduce the user impact of a single failed request. For example, you might:
-->

针对重大事件发出告警，是为了给团队留出足够时间，在问题耗尽全部错误预算之前及时止血。<a id="ref-idm140087957696000"></a><a id="ref-idm140087957694656"></a>如果无法调整监控来降低对短暂事件的敏感度，生成模拟流量也不现实，可以考虑改造服务，减轻单次请求失败对用户的影响。例如，你可以：

<!-- English original
- Modify the client to retry, with exponential backoff and jitter.<sup><a id="ref-ch05fn4-marker"></a>[4](#ref-ch05fn4)</sup>
- Set up fallback paths that capture the request for eventual execution, which can take place on the server or on the client.
-->

- 修改客户端以重试，使用指数回退和抖动。<sup><a id="ref-ch05fn4-marker"></a>[4](#ref-ch05fn4)</sup>
- 设置捕获最终执行请求的后备路径，该请求可以在服务器或客户端上进行。

<!-- English original
These changes are useful for high-traffic systems, but even more so for low-traffic systems: they allow for more failed events in the error budget, more signal from monitoring, and more time to respond to an incident before it becomes significant.
-->

这些更改对高流量系统很有用，但对于低流量系统更是如此：它们允许错误预算中的更多失败事件、更多来自监控的信号，以及在事件变得重要之前有更多时间来响应事件。

<!-- English original
<a id="ref-lowering_the_slo_or_increasing_the_window"></a>
-->

<a id="ref-lowering_the_slo_or_increasing_the_window"></a>

<!-- English original
<a id="sec-13"></a>
-->

<a id="sec-13"></a>

<!-- English original
### Lowering the SLO or Increasing the Window
-->

### 降低 SLO 或延长窗口

<!-- English original
You might also want to reconsider if the impact of a single failure on the error budget accurately reflects its impact on users.<a id="ref-idm140087957682080"></a><a id="ref-idm140087957683056"></a> If a small number of errors causes you to lose error budget, do you really need to page an engineer to fix the issue immediately? If not, users would be equally happy with a lower SLO. With a lower SLO, an engineer is notified only of a larger sustained outage.
-->

你可能还需要重新考虑单个故障对错误预算的影响是否准确反映了其对用户的影响。<a id="ref-idm140087957682080"></a><a id="ref-idm140087957683056"></a> 如果少量错误导致你丢失错误预算，你真的需要向工程师呼叫值班告警以立即解决问题吗？如果没有，用户将对较低的 SLO 感到满意。使用较低的 SLO 时，工程师仅会收到更大的持续中断通知。

<!-- English original
Once you have negotiated lowering the SLO with the service’s stakeholders (for example, lowering the SLO from 99.9% to 99%), implementing the change is very simple: if you already have systems in place for reporting, monitoring, and alerting based upon an SLO threshold, simply add the new SLO value to the relevant systems.
-->

一旦你与服务的利益相关方协商降低 SLO（例如，将 SLO 从 99.9% 降低到 99%），实施更改就非常简单：如果你已经有基于 SLO 阈值报告、监控和告警的系统，只需将新的 SLO 值添加到相关系统中。

<!-- English original
Lowering the SLO does have a downside: it involves a product decision. Changing the SLO affects other aspects of the system, such as expectations around system behavior and when to enact the error budget policy. These other requirements may be more important to the product than avoiding some number of low-signal alerts.
-->

降低 SLO 确实有一个缺点：它涉及产品决策。更改 SLO 会影响系统的其他方面，例如对系统行为的期望以及何时制定错误预算策略。这些其他要求对产品可能比避免一些低信号告警更重要。

<!-- English original
In a similar manner, increasing the time window used for the alerting logic ensures alerts that trigger pages are more significant and worthy of attention.
-->

以类似的方式，增加用于告警逻辑的时间窗口可确保触发值班告警更重要且值得关注的告警。

<!-- English original
In practice, we use some combination of the following methods to alert for low-traffic services:
-->

在实践中，我们使用以下方法的一些组合来告警低流量服务：

<!-- English original
- Generating fake traffic, when doing so is possible and can achieve good coverage
- Modifying clients so that ephemeral failures are less likely to cause user harm
- Aggregating smaller services that share some failure mode
- Setting SLO thresholds commensurate with the actual impact of a failed request
-->

- 产生假流量，这样做是可能的，并且可以实现良好的覆盖范围
- 修改客户端以使短暂的故障不太可能对用户造成伤害
- 聚合共享某些故障模式的较小服务
- 设置 SLO 阈值与失败请求的实际影响相称

<!-- English original
<a id="ref-extreme_availability_goals"></a>
-->

<a id="ref-extreme_availability_goals"></a>

<!-- English original
<a id="sec-14"></a>
-->

<a id="sec-14"></a>

<!-- English original
## Extreme Availability Goals
-->

## 极高的可用性目标

<!-- English original
Services with an extremely low or an extremely <a id="ref-idm140087957672032"></a>high<a id="ref-idm140087957671392"></a> availability<a id="ref-idm140087957667856"></a> goal may require special<a id="ref-idm140087957665776"></a> consideration. For example, consider a service that has a 90% availability<a id="ref-idm140087957663248"></a><a id="ref-idm140087957663968"></a><a id="ref-idm140087957660784"></a> target. [Table 5-8](#ref-recommended_parameters_for_an_slo_based_a) says to page when 2% of the error budget in a single hour is consumed. Because a 100% outage consumes only 1.4% of the budget in that hour, this alert could never fire. If your error budgets are set over long time periods, you may need to tune your alerting parameters.
-->

具有极低或极端 <a id="ref-idm140087957672032"></a> 高 <a id="ref-idm140087957671392"></a> 可用性<a id="ref-idm140087957667856"></a> 目标的服务可能需要特殊 <a id="ref-idm140087957665776"></a> 的考虑。例如，考虑一个 90% 可用性的服务<a id="ref-idm140087957663248"></a><a id="ref-idm140087957663968"></a><a id="ref-idm140087957660784"></a> 目标。[表 5-8](#ref-recommended_parameters_for_an_slo_based_a) 表示在一小时内消耗了 2% 的错误预算时。因为在该小时内，100% 的中断仅消耗了 1.4% 的预算，因此此告警永远不会触发。如果你的错误预算是在很长一段时间内设置的，你可能需要调整告警参数。

<!-- English original
For services with an extremely high availability goal, the time to exhaustion for a 100% outage is extremely small. A 100% outage for a service with a target monthly availability of 99.999% would exhaust its budget in 26 seconds—which is smaller than the metric collection interval of many monitoring services, let alone the end-to-end time to generate an alert and pass it through notification systems like email and SMS. Even if the alert goes straight to an automated resolution system, the issue may entirely consume the error budget before you can mitigate it.
-->

对于可用性目标极高的服务，一旦完全中断，错误预算很快就会耗尽。例如，月度可用性目标为 99.999% 的服务只要完全中断 26 秒，就会耗尽当月的错误预算。许多监控服务采集一次指标的间隔都比这长，更不用说生成告警并通过电子邮件、短信等系统发出通知所需的全部时间。即便直接把告警发给自动修复系统，也可能还没来得及止血，错误预算就已全部耗尽。

<!-- English original
Receiving notifications that you have only 26 seconds of budget left isn’t necessarily a bad strategy; it’s just not useful for defending the SLO. The only way to defend this level of reliability is to design the system so that the chance of a 100% outage is extremely low. That way, you can fix issues before consuming the budget. For example, if you initially roll out that change to only 1% of your users, and burn your error budget at the same rate of 1%, you now have 43 minutes before you exhaust your error budget. See [Chapter 16](16-canarying-releases.md#ref-canarying_releases) for tactics on designing such a system.
-->

收到你只剩下 26 秒预算的通知不一定是一个糟糕的策略；它只是对捍卫 SLO 没有用处。保护这种可靠性水平的唯一方法是设计系统，使 100% 中断的机会极低。这样，你可以在消耗预算之前解决问题。例如，如果你最初将该更改发布到只有 1% 的用户，并以 1% 的相同速率消耗你的错误预算，那么你现在有 43 分钟的时间在用完错误预算之前。有关设计此类系统的策略，请参见 [第 16](16-canarying-releases.md#ref-canarying_releases) 章。

<!-- English original
<a id="ref-alerting_at_scale"></a>
-->

<a id="ref-alerting_at_scale"></a>

<!-- English original
<a id="sec-15"></a>
-->

<a id="sec-15"></a>

<!-- English original
## Alerting at Scale
-->

## 大规模告警管理

<!-- English original
When you scale your service, make sure that your alerting strategy is likewise scalable.<a id="ref-idm140087957656016"></a><a id="ref-idm140087957657552"></a> You might be tempted to specify custom alerting parameters for individual services. If your service comprises 100 microservices (or equivalently, a single service with 100 different request types), this scenario very quickly accumulates toil and cognitive load that does not scale.
-->

当你扩展服务时，请确保你的告警策略同样可扩展。<a id="ref-idm140087957656016"></a><a id="ref-idm140087957657552"></a> 你可能会想为各个服务指定自定义告警参数。如果你的服务包含 100 个微服务（或等效的，具有 100 种不同请求类型的服务），这种情况很快就会累积不扩展的琐碎事务和认知负载。

<!-- English original
In this case, we strongly advise against specifying the alert window and burn rate parameters independently for each service, because doing so quickly becomes overwhelming.<sup><a id="ref-ch05fn5-marker"></a>[5](#ref-ch05fn5)</sup> Once you decide on your alerting parameters, apply them to all your services.
-->

在这种情况下，我们强烈建议不要为每个服务单独指定告警窗口和错误预算消耗速率参数，因为这样做很快就会变得势不可挡。<sup><a id="ref-ch05fn5-marker"></a>[5](#ref-ch05fn5)</sup> 一旦你决定了告警参数，请将它们应用于你的所有服务。

<!-- English original
One technique for managing a large number of SLOs is to group request types into buckets of approximately similar availability requirements.<a id="ref-idm140087957652272"></a><a id="ref-idm140087957650176"></a> For example, for a service with availability and latency SLOs, you can group its request types into the following buckets:
-->

管理大量 SLO 的一种技术是将请求类型分组到具有相似可用性要求的桶中。<a id="ref-idm140087957652272"></a><a id="ref-idm140087957650176"></a> 例如，对于具有可用性和延迟 SLO 的服务，你可以将其请求类型分组到以下存储桶中：

<!-- English original
**<dfn>`CRITICAL`</dfn>**
-->

**<dfn>`CRITICAL`</dfn>**

<!-- English original
For request types that are the most important, such as a request when a user logs in to the service.<a id="ref-idm140087957639856"></a>
-->

对于最重要的请求类型，例如用户登录服务时的请求。<a id="ref-idm140087957639856"></a>

<!-- English original
**<dfn>`HIGH_FAST`</dfn>**
-->

**<dfn>`HIGH_FAST`</dfn>**

<!-- English original
For requests with high availability and low latency requirements. <a id="ref-idm140087957638176"></a>These requests involve core interactive functionality, such as when a user clicks a button to see how much money their advertising inventory has made this month.
-->

对于具有高可用性和低延迟要求的请求。<a id="ref-idm140087957638176"></a>这些请求涉及核心交互功能，例如当用户单击按钮以查看他们的广告库存本月赚了多少钱时。

<!-- English original
**<dfn>`HIGH_SLOW`</dfn>**
-->

**<dfn>`HIGH_SLOW`</dfn>**

<!-- English original
For important but less latency-sensitive functionality, such as when a user clicks a button to generate a report of all advertising campaigns over the past few years, and does not expect the data to return instantly.<a id="ref-idm140087957636784"></a>
-->

对于重要但不那么敏感的功能，例如当用户单击按钮以生成过去几年所有广告活动的报告时，预计数据不会立即返回。<a id="ref-idm140087957636784"></a>

<!-- English original
**<dfn>`LOW`</dfn>**
-->

**<dfn>`LOW`</dfn>**

<!-- English original
For requests that must have some availability, but for which outages are mostly invisible to users—for example, polling handlers for account notifications that can fail for long periods of time with no user impact.<a id="ref-idm140087957631168"></a>
-->

对于必须有一些可用性的请求，但对于用户来说，中断主要是不可见的，例如，轮询可能长时间失败且没有用户影响的帐户通知的处理程序。<a id="ref-idm140087957631168"></a>

<!-- English original
**<dfn>`NO_SLO`</dfn>**
-->

**<dfn>`NO_SLO`</dfn>**

<!-- English original
For functionality that is completely invisible to the user—for example, dark launches or alpha functionality that is explicitly outside of any SLO.<a id="ref-idm140087957629600"></a>
-->

对于用户完全看不见的功能，例如，Dark 启动或明确在任何 SLO 之外的 Alpha 功能。<a id="ref-idm140087957629600"></a>

<!-- English original
By grouping requests rather than placing unique availability and latency objectives on all request types, you can group requests into five buckets, like the example in [Table 5-10](#ref-request_class_buckets_according_to_simila).
-->

通过对请求进行分组而不是在所有请求类型上放置唯一的可用性和延迟目标，你可以将请求分组到五个存储桶中，例如 [表 5-10](#ref-request_class_buckets_according_to_simila) 中的示例。

<!-- English original
<table class="border" id="ref-request_class_buckets_according_to_simila">
<caption>Table 5-10. Request class buckets according to similar availability requirements and thresholds</caption>
<thead>
<tr>
<th><strong>Request class</strong></th>
<th><strong>Availability</strong></th>
<th><strong>Latency @ 90%<sup><a href="#ref-ch05fn6" id="ref-ch05fn6-marker">a</a></sup></strong></th>
<th><strong>Latency @ 99%</strong></th>
</tr>
</thead>
<tbody>
<tr>
<td><code>CRITICAL</code></td>
<td>99.99%</td>
<td>100 ms</td>
<td>200 ms</td>
</tr>
<tr>
<td><code>HIGH_FAST</code></td>
<td>99.9%</td>
<td>100 ms</td>
<td>200 ms</td>
</tr>
<tr>
<td><code>HIGH_SLOW</code></td>
<td>99.9%</td>
<td>1,000 ms</td>
<td>5,000 ms</td>
</tr>
<tr>
<td><code>LOW</code></td>
<td>99%</td>
<td>None</td>
<td>None</td>
</tr>
<tr>
<td><code>NO_SLO</code></td>
<td>None</td>
<td>None</td>
<td>None</td>
</tr>
</tbody>
<tbody><tr><td colspan="4"><p id="ref-ch05fn6"><sup><a href="#ref-ch05fn6-marker">a</a></sup> Ninety percent of requests are <a href="http://bit.ly/2LgeYy1">faster than this threshold</a>.</p></td></tr></tbody></table>
-->

<table class="border" id="ref-request_class_buckets_according_to_simila">
<caption>表 5-10　根据类似的可用性要求和阈值请求类存储区</caption>
<thead>
<tr>
<th><strong>请求类</strong></th>
<th><strong>可用性</strong></th>
<th><strong>延迟 @ 90%<sup><a href="#ref-ch05fn6" id="ref-ch05fn6-marker">a</a></sup></strong></th>
<th><strong>延迟 @ 99%</strong></th>
</tr>
</thead>
<tbody>
<tr>
<td><code>CRITICAL</code></td>
<td>99.99%</td>
<td>100 毫秒</td>
<td>200 毫秒</td>
</tr>
<tr>
<td><code>HIGH_FAST</code></td>
<td>99.9%</td>
<td>100 毫秒</td>
<td>200 毫秒</td>
</tr>
<tr>
<td><code>HIGH_SLOW</code></td>
<td>99.9%</td>
<td>1,000 毫秒</td>
<td>5,000 毫秒</td>
</tr>
<tr>
<td><code>LOW</code></td>
<td>99%</td>
<td>没有</td>
<td>没有</td>
</tr>
<tr>
<td><code>NO_SLO</code></td>
<td>没有</td>
<td>没有</td>
<td>没有</td>
</tr>
</tbody>
<tbody><tr><td colspan="4"><p id="ref-ch05fn6"><sup><a href="#ref-ch05fn6-marker">a</a></sup> 百分之九十的请求比这个阈值<a href="http://bit.ly/2LgeYy1">快</a>。</p></td></tr></tbody></table>

<!-- English original
These buckets provide sufficient fidelity for protecting user happiness, but entail less toil than a system that is more complicated and expensive to manage that <em>probably</em> maps more precisely to the user experience.
-->

这些桶提供了足够的保真度来保护用户的幸福感，但比管理更复杂和更昂贵的系统需要更少的琐碎事务，这可能<em>可能</em>更准确地映射到用户体验。

<!-- English original
<a id="ref-conclusion-id00014"></a>
-->

<a id="ref-conclusion-id00014"></a>

<!-- English original
<a id="sec-16"></a>
-->

<a id="sec-16"></a>

<!-- English original
## Conclusion
-->

## 结语

<!-- English original
If you set SLOs that are meaningful, understood, and represented in metrics, you can configure alerting to notify an on-caller only when there are actionable, specific threats to the error budget.
-->

如果你设置了有意义的、理解的和在指标中表示的 SLO，则可以将告警配置为仅在对错误预算存在可操作的特定威胁时通知呼叫者。

<!-- English original
The techniques for alerting on significant events range from alerting when your error rate goes above your SLO threshold to using multiple levels of burn rate and window sizes. In most cases, we believe that the multiwindow, multi-burn-rate alerting technique is the most appropriate approach to defending your application’s SLOs.
-->

对重大事件进行告警的技术范围从错误率超过 SLO 阈值时的告警到使用多个级别的错误预算消耗速率和窗口大小。在大多数情况下，我们认为多窗口、多错误预算消耗速率告警技术是保护应用程序 SLO 的最合适方法。

<!-- English original
We hope we have given you the context and tools required to make the right configuration decisions<a id="ref-idm140087957604512"></a> for your own <a id="ref-idm140087957605648"></a>application and organization.
-->

我们希望我们为你提供了做出正确配置决策所需的上下文和工具<a id="ref-idm140087957604512"></a>为你自己<a id="ref-idm140087957605648"></a>应用和组织。

<!-- English original
## Notes
-->

## 注释

<!-- English original
<a id="ref-ch05fn1"></a><sup>[1](#ref-ch05fn1-marker)</sup> Duration clauses can occasionally be useful when you are filtering out ephemeral noise over very short durations. However, you still need to be aware of the cons listed in this section.
-->

<a id="ref-ch05fn1"></a><sup>[1](#ref-ch05fn1-marker)</sup> 当你在很短的时间内过滤掉短暂的噪音时，持续时间子句有时会很有用。但是，你仍然需要了解本节中列出的缺点。

<!-- English original
<a id="ref-ch05fn2"></a><sup>[2](#ref-ch05fn2-marker)</sup> As described in the [introduction](http://bit.ly/2xCtP3S) to <em>Site Reliability Engineering</em>, pages and tickets are the only valid ways to get a human to take action.
-->

<a id="ref-ch05fn2"></a><sup>[2](#ref-ch05fn2-marker)</sup> 如[引言](http://bit.ly/2xCtP3S)到<em>SRE</em>中所述，值班告警和工单是让人采取行动的唯一有效方法。

<!-- English original
<a id="ref-ch05fn3"></a><sup>[3](#ref-ch05fn3-marker)</sup> The section [“What to Measure: Using SLIs”](02-implementing-slos.md#ref-what_to_measure_using_slis) recommends a style of SLI that scales according to the impact on the user.
-->

<a id="ref-ch05fn3"></a><sup>[3](#ref-ch05fn3-marker)</sup> [“测量：使用 SLI”](02-implementing-slos.md#ref-what_to_measure_using_slis) 部分推荐了一种根据对用户的影响进行缩放的 SLI 样式。

<!-- English original
<a id="ref-ch05fn4"></a><sup>[4](#ref-ch05fn4-marker)</sup> See [“Overloads and Failure”](http://bit.ly/2J2gqr0) in <em>Site Reliability Engineering</em>.
-->

<a id="ref-ch05fn4"></a><sup>[4](#ref-ch05fn4-marker)</sup> 参见 [“过载和故障”](http://bit.ly/2J2gqr0) in <em>SRE</em>。

<!-- English original
<a id="ref-ch05fn5"></a><sup>[5](#ref-ch05fn5-marker)</sup> With the exception of temporary changes to alerting parameters, which are necessary when you’re fixing an ongoing outage and you don’t need to receive notifications during that period.
-->

<a id="ref-ch05fn5"></a><sup>[5](#ref-ch05fn5-marker)</sup> 除了提醒参数的临时更改之外，当你修复正在进行的中断并且在此期间你不需要接收通知时，这是必要的。
