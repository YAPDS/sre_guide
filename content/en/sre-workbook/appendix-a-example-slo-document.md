{
  "title": "Appendix A. Example SLO Document",
  "heading": "Appendix A. Example SLO Document",
  "weight": 33,
  "translationKey": "sre-workbook/appendix-a-example-slo-document",
  "source": "https://learning.oreilly.com/library/view/the-site-reliability/9781492029496/app01.html",
  "previous": "22-conclusion",
  "following": "appendix-b-example-error-budget-policy"
}

<a id="ref-example_slo_document"></a>

This document describes the SLOs for the<a id="ref-ix_SLOsex"></a> Example Game Service.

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

<a id="ref-service_overview"></a>

<a id="sec-1"></a>

## Service Overview

The <em>Example Game Service</em> allows Android and iPhone users to play a game with each other. The app runs on users’ phones, and moves are sent back to the <em>API</em> via a REST API. The <em>data store</em> contains the states of all current and previous games. A <em>score pipeline</em> reads this table and generates up-to-date league tables for today, this week, and all time. League table results are available in the app, via the API, and also on a public <em>HTTP server</em>.

The SLO uses a four-week rolling window.

<a id="ref-slis_and_slos"></a>

<a id="sec-2"></a>

## SLIs and SLOs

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

<a id="ref-rationale"></a>

<a id="sec-3"></a>

## Rationale

Availability and latency SLIs were based on measurement over the period 2018-01-01 to 2018-01-28. Availability SLOs were rounded down to the nearest 1% and latency SLO timings were rounded up to the nearest 50 ms. All other numbers were picked by the author and the services were verified to be running at or above those levels.

No attempt has yet been made to verify that these numbers correlate strongly with user experience.<sup><a id="ref-appafn1-marker"></a>[1](#ref-appafn1)</sup>

<a id="ref-error_budget"></a>

<a id="sec-4"></a>

## Error Budget

Each objective has a separate error budget, defined as 100% minus (–) the goal for that objective. <a id="ref-idm140087951449376"></a>For example, if there have been 1,000,000 requests to the API server in the previous four weeks, the API availability error budget is 3% (100% – 97%) of 1,000,000: 30,000 errors.

We will enact the error budget policy (see [Appendix B](appendix-b-example-error-budget-policy.md#ref-example_error_budget_policy)) when any of our objectives has exhausted its error budget.

<a id="ref-clarifications_and_caveats"></a>

<a id="sec-5"></a>

## Clarifications and Caveats

- Request metrics are measured at the load balancer. This measurement may fail to accurately measure cases where user requests didn’t reach the load balancer.
- We only count HTTP 5XX status messages<a id="ref-idm140087951442960"></a> as error codes; everything else is counted as success.
- The test data used by the correctness prober contains approximately 200 tests, which are injected every 1s.<a id="ref-idm140087951443408"></a> Our error budget is 48 errors every four weeks.

## Notes

<a id="ref-appafn1"></a><sup>[1](#ref-appafn1-marker)</sup> Even if the numbers in the SLO are not strongly evidence-based, it is necessary to document this so that future readers can understand this fact, and make their decisions appropriately. They may decide that it is worth the investment to collect more evidence.
