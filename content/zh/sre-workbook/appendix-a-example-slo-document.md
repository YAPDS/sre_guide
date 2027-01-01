{
  "title": "附录 A　SLO 文档示例",
  "heading": "附录 A　SLO 文档示例",
  "weight": 33,
  "translationKey": "sre-workbook/appendix-a-example-slo-document",
  "source": "https://learning.oreilly.com/library/view/the-site-reliability/9781492029496/app01.html",
  "previous": "22-conclusion",
  "following": "appendix-b-example-error-budget-policy"
}

> **机器翻译**：本页为机器翻译初稿，部分内容已校订。

<!-- English original
# Appendix A. Example SLO Document
-->

<!-- English original
<a id="ref-example_slo_document"></a>
-->

<a id="ref-example_slo_document"></a>

<!-- English original
This document describes the SLOs for the<a id="ref-ix_SLOsex"></a> Example Game Service.
-->

本文档描述了 <a id="ref-ix_SLOsex"></a> 示例游戏服务的 SLO。

<!-- English original
<table>
<thead>
<tr>
<th><strong>Status</strong></th>
<th><strong>Published</strong></th>
</tr>
</thead>
<tbody>
<tr>
<td>Author</td>
<td>Steven Thurgood</td>
</tr>
<tr>
<td>Date</td>
<td>2018-02-19</td>
</tr>
<tr>
<td>Reviewers</td>
<td>David Ferguson</td>
</tr>
<tr>
<td>Approvers</td>
<td>Betsy Beyer</td>
</tr>
<tr>
<td>Approval Date</td>
<td>2018-02-20</td>
</tr>
<tr>
<td>Revisit Date</td>
<td>2019-02-01</td>
</tr>
</tbody>
</table>
-->

<table>
<thead>
<tr>
<th><strong>状态</strong></th>
<th><strong>发表</strong></th>
</tr>
</thead>
<tbody>
<tr>
<td>作者</td>
<td>Steven Thurgood</td>
</tr>
<tr>
<td>日期</td>
<td>2018-02-19</td>
</tr>
<tr>
<td>审稿人</td>
<td>David 弗格森</td>
</tr>
<tr>
<td>批准人</td>
<td>Betsy Beyer</td>
</tr>
<tr>
<td>批准日期</td>
<td>2018-02-20</td>
</tr>
<tr>
<td>重访日期</td>
<td>2019-02-01</td>
</tr>
</tbody>
</table>

<!-- English original
<a id="ref-service_overview"></a>
-->

<a id="ref-service_overview"></a>

<!-- English original
<a id="sec-1"></a>
-->

<a id="sec-1"></a>

<!-- English original
## Service Overview
-->

## 服务概览

<!-- English original
The <em>Example Game Service</em> allows Android and iPhone users to play a game with each other. The app runs on users’ phones, and moves are sent back to the <em>API</em> via a REST API. The <em>data store</em> contains the states of all current and previous games. A <em>score pipeline</em> reads this table and generates up-to-date league tables for today, this week, and all time. League table results are available in the app, via the API, and also on a public <em>HTTP server</em>.
-->

<em>示例游戏服务</em>允许 Android 和 iPhone 用户相互对战。应用在用户的手机上运行，通过 REST API 将玩家的操作发回<em>接口服务</em>。<em>数据存储系统</em>记录了当前及以往所有对局的状态。<em>积分流水线</em>读取这张表，生成最新的日榜、周榜和总榜。用户可以通过应用、API 或公开的 <em>HTTP 服务器</em>查看排行榜。

<!-- English original
The SLO uses a four-week rolling window.
-->

SLO 采用为期四周的滚动窗口。

<!-- English original
<a id="ref-slis_and_slos"></a>
-->

<a id="ref-slis_and_slos"></a>

<!-- English original
<a id="sec-2"></a>
-->

<a id="sec-2"></a>

<!-- English original
## SLIs and SLOs
-->

## SLI 与 SLO

<!-- English original
<table>
<thead>
<tr>
<th><strong>Category</strong></th>
<th><strong>SLI</strong></th>
<th><strong>SLO</strong></th>
</tr>
</thead>
<tbody>
<tr>
<td colspan="3"><strong>API</strong></td>
</tr>
<tr>
<td>Availability</td>
<td>
<p>The proportion of successful requests, as measured from the load balancer metrics.<a id="ref-idm140087951486560"></a></p>
<p>Any HTTP status other than 500–599 is considered successful.</p>
<pre>
count of "api" http_requests which
do not have a 5XX status code
divided by
count of all "api" http_requests
</pre>
</td>
<td>97% success</td>
</tr>
<tr>
<td>Latency</td>
<td>
<p>The proportion of sufficiently fast requests, as measured from the load balancer metrics.</p>
<p>“Sufficiently fast” is defined as &lt; 400 ms, or &lt; 850 ms.</p>
<pre>
count of "api" http_requests with
a duration less than or equal to
"0.4" seconds
divided by
count of all "api" http_requests
&#10;count of "api" http_requests with
a duration less than or equal to
"0.85" seconds
divided by
count of all "api" http_requests
</pre>
</td>
<td>
<p>90% of requests &lt; 400 ms</p>
<p>99% of requests &lt; 850 ms</p>
</td>
</tr>
<tr>
<td colspan="3"><strong>HTTP server</strong></td>
</tr>
<tr>
<td>Availability</td>
<td>
<p>The proportion of successful requests, as measured from the load balancer metrics.</p>
<p>Any HTTP status other than 500–599 is considered successful.</p>
<pre>
count of "web" http_requests which
do not have a 5XX status code
divided by
count of all "web" http_requests
</pre>
</td>
<td>99%</td>
</tr>
<tr>
<td>Latency</td>
<td>
<p>The proportion of sufficiently fast requests, as measured from the load balancer metrics.</p>
<p>“Sufficiently fast” is defined as &lt; 200 ms, or &lt; 1,000 ms.</p>
<pre>
count of "web" http_requests with
a duration less than or equal to
"0.2" seconds
divided by
count of all "web" http_requests
&#10;count of "web" http_requests with
a duration less than or equal to
"1.0" seconds
divided by
count of all "web" http_requests
</pre>
</td>
<td>
<p>90% of requests &lt; 200 ms</p>
<p>99% of requests &lt; 1,000 ms</p>
</td>
</tr>
<tr>
<td colspan="3"><strong>Score pipeline</strong></td>
</tr>
<tr>
<td>Freshness</td>
<td>
<p>The proportion of records read from the league table that were updated recently.</p>
<p>“Recently” is defined as within 1 minute, or within 10 minutes.</p>
<p>Uses metrics from the API and HTTP server:</p>
<pre>
count of all data_requests for
"api" and "web" with freshness
less than or equal to 1 minute
divided by
count of all data_requests
&#10;count of all data_requests for
"api" and "web" with freshness
less than or equal to 10 minutes
divided by
count of all data_requests
</pre>
</td>
<td>
<p>90% of reads use data written within the previous 1 minute.</p>
<p>99% of reads use data written within the previous 10 minutes.</p>
</td>
</tr>
<tr>
<td>Correctness</td>
<td>
<p>The proportion of records injected into the state table by a correctness prober that result in the correct data being read from the league table.</p>
<p>A correctness prober injects synthetic data, with known correct outcomes, and exports a success metric:</p>
<pre>
count of all data_requests which
were correct
divided by
count of all data_requests
</pre>
</td>
<td>99.99999% of records injected by the prober result in the correct output.</td>
</tr>
<tr>
<td>Completeness</td>
<td>
<p>The proportion of hours in which 100% of the games in the data store were processed (no records were skipped).</p>
<p>Uses metrics exported by the score pipeline:</p>
<pre>
count of all pipeline runs that
processed 100% of the records
divided by
count of all pipeline runs
</pre>
</td>
<td>99% of pipeline runs cover 100% of the data.</td>
</tr>
</tbody>
</table>
-->

<table>
<thead>
<tr>
<th><strong>类别</strong></th>
<th><strong>SLI</strong></th>
<th><strong>SLO</strong></th>
</tr>
</thead>
<tbody>
<tr>
<td colspan="3"><strong>API</strong></td>
</tr>
<tr>
<td>可用性</td>
<td>
<p>根据负载均衡器的指标计算成功请求占全部请求的比例。<a id="ref-idm140087951486560"></a></p>
<p>HTTP 状态码在 500～599 范围之外的请求均视为成功。</p>
<pre>
count of "api" http_requests which
do not have a 5XX status code
divided by
count of all "api" http_requests
</pre>
</td>
<td>成功率为 97%</td>
</tr>
<tr>
<td>延迟</td>
<td>
<p>根据负载均衡器的指标计算响应速度足够快的请求占比。</p>
<p>这里的“足够快”指延迟低于 400 毫秒或 850 毫秒。</p>
<pre>
count of "api" http_requests with
a duration less than or equal to
"0.4" seconds
divided by
count of all "api" http_requests
&#10;count of "api" http_requests with
a duration less than or equal to
"0.85" seconds
divided by
count of all "api" http_requests
</pre>
</td>
<td>
<p>90% 的请求延迟低于 400 毫秒</p>
<p>99% 的请求延迟低于 850 毫秒</p>
</td>
</tr>
<tr>
<td colspan="3"><strong>HTTP 服务器</strong></td>
</tr>
<tr>
<td>可用性</td>
<td>
<p>根据负载均衡器的指标计算成功请求占全部请求的比例。</p>
<p>HTTP 状态码在 500～599 范围之外的请求均视为成功。</p>
<pre>
count of "web" http_requests which
do not have a 5XX status code
divided by
count of all "web" http_requests
</pre>
</td>
<td>99%</td>
</tr>
<tr>
<td>延迟</td>
<td>
<p>根据负载均衡器的指标计算响应速度足够快的请求占比。</p>
<p>这里的“足够快”指延迟低于 200 毫秒或 1,000 毫秒。</p>
<pre>
count of "web" http_requests with
a duration less than or equal to
"0.2" seconds
divided by
count of all "web" http_requests
&#10;count of "web" http_requests with
a duration less than or equal to
"1.0" seconds
divided by
count of all "web" http_requests
</pre>
</td>
<td>
<p>90% 的请求延迟低于 200 毫秒</p>
<p>99% 的请求延迟低于 1,000 毫秒</p>
</td>
</tr>
<tr>
<td colspan="3"><strong>积分流水线</strong></td>
</tr>
<tr>
<td>新鲜</td>
<td>
<p>从排行榜中读取的记录中，最近更新过的记录所占的比例。</p>
<p>这里的“最近”指过去 1 分钟或过去 10 分钟。</p>
<p>使用 API 和 HTTP 服务器的指标：</p>
<pre>
count of all data_requests for
"api" and "web" with freshness
less than or equal to 1 minute
divided by
count of all data_requests
&#10;count of all data_requests for
"api" and "web" with freshness
less than or equal to 10 minutes
divided by
count of all data_requests
</pre>
</td>
<td>
<p>90% 的读取操作使用过去 1 分钟内写入的数据。</p>
<p>99% 的读取操作使用过去 10 分钟内写入的数据。</p>
</td>
</tr>
<tr>
<td>精密</td>
<td>
<p>正确性探测程序向状态表注入记录后，能从排行榜中读到正确结果的记录占比。</p>
<p>正确性探测程序注入已知预期结果的模拟数据，并导出成功指标：</p>
<pre>
count of all data_requests which
were correct
divided by
count of all data_requests
</pre>
</td>
<td>探测程序注入的记录中，99.99999% 能得到正确的输出。</td>
</tr>
<tr>
<td>完整性</td>
<td>
<p>按小时统计，完整处理了数据存储系统中 100% 的对局、未跳过任何记录的小时数占比。</p>
<p>使用积分流水线导出的指标：</p>
<pre>
count of all pipeline runs that
processed 100% of the records
divided by
count of all pipeline runs
</pre>
</td>
<td>99% 的流水线运行能覆盖 100% 的数据。</td>
</tr>
</tbody>
</table>

<!-- English original
<a id="ref-rationale"></a>
-->

<a id="ref-rationale"></a>

<!-- English original
<a id="sec-3"></a>
-->

<a id="sec-3"></a>

<!-- English original
## Rationale
-->

## 制定依据

<!-- English original
Availability and latency SLIs were based on measurement over the period 2018-01-01 to 2018-01-28. Availability SLOs were rounded down to the nearest 1% and latency SLO timings were rounded up to the nearest 50 ms. All other numbers were picked by the author and the services were verified to be running at or above those levels.
-->

可用性和延迟 SLI 来自 2018 年 1 月 1 日至 28 日的测量结果。设定可用性 SLO 时，按 1 个百分点向下取整。设定延迟 SLO 时，按 50 毫秒向上取整。其他数值均由作者选定，并已核实服务达到或超过了相应水平。

<!-- English original
No attempt has yet been made to verify that these numbers correlate strongly with user experience.<sup><a id="ref-appafn1-marker"></a>[1](#ref-appafn1)</sup>
-->

我们尚未验证这些数值与用户体验是否高度相关。<sup><a id="ref-appafn1-marker"></a>[1](#ref-appafn1)</sup>

<!-- English original
<a id="ref-error_budget"></a>
-->

<a id="ref-error_budget"></a>

<!-- English original
<a id="sec-4"></a>
-->

<a id="sec-4"></a>

<!-- English original
## Error Budget
-->

## 错误预算

<!-- English original
Each objective has a separate error budget, defined as 100% minus (–) the goal for that objective. <a id="ref-idm140087951449376"></a>For example, if there have been 1,000,000 requests to the API server in the previous four weeks, the API availability error budget is 3% (100% – 97%) of 1,000,000: 30,000 errors.
-->

每个目标都有独立的错误预算，等于 100% 减去目标值。<a id="ref-idm140087951449376"></a>例如，如果 API 服务器在过去四周收到了 1,000,000 个请求，API 可用性的错误预算就是 1,000,000 的 3%（100% − 97%），即允许出现 30,000 次错误。

<!-- English original
We will enact the error budget policy (see [Appendix B](appendix-b-example-error-budget-policy.md#ref-example_error_budget_policy)) when any of our objectives has exhausted its error budget.
-->

只要有一项目标耗尽错误预算，我们就会执行错误预算策略（参见[附录 B](appendix-b-example-error-budget-policy.md#ref-example_error_budget_policy)）。

<!-- English original
<a id="ref-clarifications_and_caveats"></a>
-->

<a id="ref-clarifications_and_caveats"></a>

<!-- English original
<a id="sec-5"></a>
-->

<a id="sec-5"></a>

<!-- English original
## Clarifications and Caveats
-->

## 补充说明与注意事项

<!-- English original
- Request metrics are measured at the load balancer. This measurement may fail to accurately measure cases where user requests didn’t reach the load balancer.
- We only count HTTP 5XX status messages<a id="ref-idm140087951442960"></a> as error codes; everything else is counted as success.
- The test data used by the correctness prober contains approximately 200 tests, which are injected every 1s.<a id="ref-idm140087951443408"></a> Our error budget is 48 errors every four weeks.
-->

- 请求指标在负载均衡器上测量。对于未能到达负载均衡器的用户请求，这种方法可能无法准确反映实际情况。
- 我们只把 HTTP 5XX 状态码<a id="ref-idm140087951442960"></a>计为错误，其余均计为成功。
- 正确性探测程序使用的测试数据包含约 200 个测试用例，每秒注入一次。<a id="ref-idm140087951443408"></a>我们的错误预算为每四周 48 次错误。

<!-- English original
## Notes
-->

## 注释

<!-- English original
<a id="ref-appafn1"></a><sup>[1](#ref-appafn1-marker)</sup> Even if the numbers in the SLO are not strongly evidence-based, it is necessary to document this so that future readers can understand this fact, and make their decisions appropriately. They may decide that it is worth the investment to collect more evidence.
-->

<a id="ref-appafn1"></a><sup>[1](#ref-appafn1-marker)</sup> 即使 SLO 中的数值缺乏充分依据，也必须如实记录，方便今后的读者据此做出判断。他们可能会认为值得投入资源收集更多证据。
