{
  "title": "Appendix D. Example Postmortem",
  "heading": "Appendix D. Example Postmortem",
  "slug": "example-postmortem",
  "weight": 46,
  "source": "https://sre.google/sre-book/example-postmortem/",
  "license": "CC BY-NC-ND 4.0",
  "previous": "35-c-example-incident-state-document",
  "following": "35-e-launch-coordination-checklist"
}

<a id="appendix_postmortem-culture_template"></a>

<a id="shakespeare-sonnet-postmortem"></a>

### Shakespeare Sonnet++ Postmortem (incident #465) {#section-1}

<strong>Date</strong>: 2015-10-21

<strong>Authors</strong>: jennifer, martym, agoogler

<strong>Status</strong>: Complete, action items in progress

<strong>Summary</strong>: Shakespeare Search down for 66 minutes during period of very high interest in Shakespeare due to discovery of a new sonnet.

<strong>Impact</strong>:<sup><a id="id-gA2uwFdcDB-marker"></a>[163](#id-gA2uwFdcDB)</sup> Estimated 1.21B queries lost, no revenue impact.

<strong>Root Causes</strong>:<sup><a id="id-YAJuMt7iQW-marker"></a>[164](#id-YAJuMt7iQW)</sup> Cascading failure due to combination of exceptionally high load and a resource leak when searches failed due to terms not being in the Shakespeare corpus. The newly discovered sonnet used a word that had never before appeared in one of Shakespeare’s works, which happened to be the term users searched for. Under normal circumstances, the rate of task failures due to resource leaks is low enough to be unnoticed.

<strong>Trigger</strong>: Latent bug triggered by sudden increase in traffic.

<strong>Resolution</strong>: Directed traffic to sacrificial cluster and added 10x capacity to mitigate cascading failure. Updated index deployed, resolving interaction with latent bug. Maintaining extra capacity until surge in public interest in new sonnet passes. Resource leak identified and fix deployed.

<strong>Detection</strong>: Borgmon detected high level of HTTP 500s and paged on-call.

<strong>Action Items</strong>:<sup><a id="id-lM2ulFwsKD-marker"></a>[165](#id-lM2ulFwsKD)</sup>

<table class="postmorten-table">
<thead>
<tr>
<th>Action Item</th>
<th>Type</th>
<th>Owner</th>
<th>Bug</th>
</tr>
</thead>
<tbody>
<tr>
<td><p>Update playbook with instructions for responding to cascading failure</p></td>
<td><p>mitigate</p></td>
<td><p>jennifer</p></td>
<td><p>n/a <strong>DONE</strong></p></td>
</tr>
<tr>
<td><p>Use flux capacitor to balance load between clusters</p></td>
<td><p>prevent</p></td>
<td><p>martym</p></td>
<td><p>Bug 5554823 <strong>TODO</strong></p></td>
</tr>
<tr>
<td><p>Schedule cascading failure test during next DiRT</p></td>
<td><p>process</p></td>
<td><p>docbrown</p></td>
<td><p>n/a <strong>TODO</strong></p></td>
</tr>
<tr>
<td><p>Investigate running index MR/fusion continuously</p></td>
<td><p>prevent</p></td>
<td><p>jennifer</p></td>
<td><p>Bug 5554824 <strong>TODO</strong></p></td>
</tr>
<tr>
<td><p>Plug file descriptor leak in search ranking subsystem</p></td>
<td><p>prevent</p></td>
<td><p>agoogler</p></td>
<td><p>Bug 5554825 <strong>DONE</strong></p></td>
</tr>
<tr>
<td><p>Add load shedding capabilities to Shakespeare search</p></td>
<td><p>prevent</p></td>
<td><p>agoogler</p></td>
<td><p>Bug 5554826 <strong>TODO</strong></p></td>
</tr>
<tr>
<td><p>Build regression tests to ensure servers respond sanely to queries of death</p></td>
<td><p>prevent</p></td>
<td><p>clarac</p></td>
<td><p>Bug 5554827 <strong>TODO</strong></p></td>
</tr>
<tr>
<td><p>Deploy updated search ranking subsystem to prod</p></td>
<td><p>prevent</p></td>
<td><p>jennifer</p></td>
<td><p>n/a <strong>DONE</strong></p></td>
</tr>
<tr>
<td><p>Freeze production until 2015-11-20 due to error budget exhaustion, or seek exception due to grotesque, unbelievable, bizarre, and unprecedented circumstances</p></td>
<td><p>other</p></td>
<td><p>docbrown</p></td>
<td><p>n/a <strong>TODO</strong></p></td>
</tr>
</tbody>
</table>

<a id="lessons-learned-2ksGfja"></a>

### Lessons Learned {#section-2}

<a id="what-went-well-pWsqFrfMm"></a>

<strong>What went well</strong>

- Monitoring quickly alerted us to high rate (reaching \~100%) of HTTP 500s
- Rapidly distributed updated Shakespeare corpus to all clusters

<a id="what-went-wrong-o8seIOf9z"></a>

<strong>What went wrong</strong>

- We’re out of practice in responding to cascading failure
- We exceeded our availability error budget (by several orders of magnitude) due to the exceptional surge of traffic that essentially all resulted in failures

<a id="where-we-got-luckythis-section-is-really-for-near-misses-eg-the-goat-teleporter-was-available-for-emergency-use-with-other-animals-despite-lack-of-certification-g0s1tvfDB"></a>

<strong>Where we got lucky<sup><a id="id-mX2uoSWSotMfzG-marker"></a>[166](#id-mX2uoSWSotMfzG)</sup></strong>

- Mailing list of Shakespeare aficionados had a copy of new sonnet available
- Server logs had stack traces pointing to file descriptor exhaustion as cause for crash
- Query-of-death was resolved by pushing new index containing popular search term

<a id="timelinea-screenplay-of-the-incident-use-the-incident-timeline-from-the-incident-management-document-to-start-filling-in-the-postmortems-timeline-then-supplement-with-other-relevant-entries-pWsQSj2"></a>

### Timeline<sup><a id="id-N1KFnSNSAS9a-marker"></a>[167](#id-N1KFnSNSAS9a)</sup> {#section-3}

2015-10-21 <em>(all times UTC)</em>

- 14:51 News reports that a new Shakespearean sonnet has been discovered in a Delorean’s glove compartment
- 14:53 Traffic to Shakespeare search increases by 88x after post to <em>/r/shakespeare</em> points to Shakespeare search engine as place to find new sonnet (except we don’t have the sonnet yet)
- 14:54 <strong>OUTAGE BEGINS</strong> — Search backends start melting down under load
- 14:55 docbrown receives pager storm, <code>ManyHttp500s</code> from all clusters
- 14:57 All traffic to Shakespeare search is failing: see <em>https://monitor</em>
- 14:58 docbrown starts investigating, finds backend crash rate very high
- 15:01 <strong>INCIDENT BEGINS</strong> docbrown declares incident #465 due to cascading failure, coordination on <code>#shakespeare</code>, names jennifer incident commander
- 15:02 someone coincidentally sends email to <em>shakespeare-discuss@</em> re sonnet discovery, which happens to be at top of martym’s inbox
- 15:03 jennifer notifies <em>shakespeare-incidents@</em> list of the incident
- 15:04 martym tracks down text of new sonnet and looks for documentation on corpus update
- 15:06 docbrown finds that crash symptoms identical across all tasks in all clusters, investigating cause based on application logs
- 15:07 martym finds documentation, starts prep work for corpus update
- 15:10 martym adds sonnet to Shakespeare’s known works, starts indexing job
- 15:12 docbrown contacts clarac &amp; agoogler (from Shakespeare dev team) to help with examining codebase for possible causes
- 15:18 clarac finds smoking gun in logs pointing to file descriptor exhaustion, confirms against code that leak exists if term not in corpus is searched for
- 15:20 martym’s index MapReduce job completes
- 15:21 jennifer and docbrown decide to increase instance count enough to drop load on instances that they’re able to do appreciable work before dying and being restarted
- 15:23 docbrown load balances all traffic to USA-2 cluster, permitting instance count increase in other clusters without servers failing immediately
- 15:25 martym starts replicating new index to all clusters
- 15:28 docbrown starts 2x instance count increase
- 15:32 jennifer changes load balancing to increase traffic to nonsacrificial clusters
- 15:33 tasks in nonsacrificial clusters start failing, same symptoms as before
- 15:34 found order-of-magnitude error in whiteboard calculations for instance count increase
- 15:36 jennifer reverts load balancing to resacrifice USA-2 cluster in preparation for additional global 5x instance count increase (to a total of 10x initial capacity)
- 15:36 <strong>OUTAGE MITIGATED</strong>, updated index replicated to all clusters
- 15:39 docbrown starts second wave of instance count increase to 10x initial capacity
- 15:41 jennifer reinstates load balancing across all clusters for 1% of traffic
- 15:43 nonsacrificial clusters’ HTTP 500 rates at nominal rates, task failures intermittent at low levels
- 15:45 jennifer balances 10% of traffic across nonsacrificial clusters
- 15:47 nonsacrificial clusters’ HTTP 500 rates remain within SLO, no task failures observed
- 15:50 30% of traffic balanced across nonsacrificial clusters
- 15:55 50% of traffic balanced across nonsacrificial clusters
- 16:00 <strong>OUTAGE ENDS</strong>, all traffic balanced across all clusters
- 16:30 <strong>INCIDENT ENDS</strong>, reached exit criterion of 30 minutes’ nominal performance

<a id="supporting-informationuseful-information-links-logs-screenshots-graphs-irc-logs-im-logs-etc-o8sYFXG"></a>

### Supporting information:<sup><a id="id-8ZQumS0SqFvo-marker"></a>[168](#id-8ZQumS0SqFvo)</sup> {#section-4}

- Monitoring dashboard,

  https://monitor/shakespeare?end\_time=20151021T160000<br>&amp;duration=7200

## Footnotes {#footnotes}

<a id="id-gA2uwFdcDB"></a>

<sup>[163](#id-gA2uwFdcDB-marker)</sup>Impact is the effect on users, revenue, etc.

<a id="id-YAJuMt7iQW"></a>

<sup>[164](#id-YAJuMt7iQW-marker)</sup>An explanation of the circumstances in which this incident happened. It’s often helpful to use a technique such as the 5 Whys [\[Ohn88\]](36-Bibliography.md#Ohn88) to understand the contributing factors.

<a id="id-lM2ulFwsKD"></a>

<sup>[165](#id-lM2ulFwsKD-marker)</sup>"Knee-jerk" AIs often turn out to be too extreme or costly to implement, and judgment may be needed to re-scope them in a larger context. There’s a risk of over-optimizing for a particular issue, such as adding specific monitoring/alerting when reliable mechanisms like unit tests can catch problems much earlier in the development process.

<a id="id-mX2uoSWSotMfzG"></a>

<sup>[166](#id-mX2uoSWSotMfzG-marker)</sup>This section is really for near misses, e.g., “The goat teleporter was available for emergency use with other animals despite lack of certification.”

<a id="id-N1KFnSNSAS9a"></a>

<sup>[167](#id-N1KFnSNSAS9a-marker)</sup>A “screenplay” of the incident; use the incident timeline from the Incident Management document to start filling in the postmortem’s timeline, then supplement with other relevant entries.

<a id="id-8ZQumS0SqFvo"></a>

<sup>[168](#id-8ZQumS0SqFvo-marker)</sup>Useful information, links, logs, screenshots, graphs, IRC logs, IM logs, etc.

---

[Source · Google SRE, Appendix D. Example Postmortem](https://sre.google/sre-book/example-postmortem/)

Copyright © 2017 Google, Inc. Published by O'Reilly Media, Inc. Licensed under [CC BY-NC-ND 4.0](https://creativecommons.org/licenses/by-nc-nd/4.0/)
