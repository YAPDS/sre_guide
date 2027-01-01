{
  "title": "第 10 章 事后复盘文化：从失败中学习",
  "heading": "第 10 章 事后复盘文化：从失败中学习",
  "weight": 19,
  "translationKey": "sre-workbook/10-postmortem-culture-learning-from-failure",
  "source": "https://learning.oreilly.com/library/view/the-site-reliability/9781492029496/ch10.html",
  "previous": "09-incident-response",
  "following": "11-managing-load"
}

> **机器翻译**：本页为机器翻译初稿，部分内容已校订。

<!-- English original
# Chapter 10. Postmortem Culture: Learning from Failure
-->

<!-- English original
<a id="ref-postmortem_culture_learning_from_failure"></a>
-->

<a id="ref-postmortem_culture_learning_from_failure"></a>

<!-- English original
<em>By Daniel Rogers, Murali Suriar, Sue Lueder,<br> Pranjal Deo, and Divya Sudhakar<br> with Gary O’Connor and Dave Rensin</em>
-->

<em>作者：Daniel Rogers, Murali Suriar, Sue Lueder,<br> Pranjal Deo, and Divya Sudhakar<br> 协作：Gary O’Connor and Dave Rensin</em>

<!-- English original
Our experience shows that a truly blameless postmortem culture results in more reliable systems—which is why we believe this practice is important to creating and maintaining a successful SRE<a id="ref-idm140087955941392"></a> organization.<a id="ref-ix_pmrt"></a>
-->

经验表明，真正做到不指责个人的复盘文化，能让系统更加可靠。因此，我们认为，要组建并长期维持一个卓有成效的 SRE<a id="ref-idm140087955941392"></a> 组织，这项实践至关重要。<a id="ref-ix_pmrt"></a>

<!-- English original
Introducing postmortems into an organization is as much a cultural change as it is a technical one. <a id="ref-idm140087955935312"></a>Making such a shift can seem daunting. The key takeaway from this chapter is that making this change is possible, and needn’t seem like an insurmountable challenge. Don’t emerge from an incident hoping that your systems will eventually remedy themselves. You can start small by introducing a very basic postmortem procedure, and then reflect and tune your process to best suit your organization—as with many things, there is no one size that fits all.
-->

将事后复盘引入组织既是一种文化变革，也是一种技术变革。<a id="ref-idm140087955935312"></a>做出这样的转变似乎令人生畏。本章的关键要点是，做出这种改变是可能的，而且看起来不像是一个无法克服的挑战。不要从事件中脱颖而出，希望你的系统最终能够自行解决。你可以通过引入非常基本的事后复盘程序来从小处着手，然后反映和调整你的流程以最适合你的组织——就像许多事情一样，没有一种适合所有人的尺寸。

<!-- English original
When written well, acted upon, and widely shared, postmortems can be a very effective tool for driving positive organizational change and preventing repeat outages. To illustrate the principles of good postmortem writing, this chapter presents a case study of an actual outage that happened at Google. An example of a poorly written postmortem highlights the reasons why “bad” postmortem practices are damaging to an organization that’s trying to create a healthy postmortem culture. We then compare the bad postmortem with the actual postmortem that was written after the incident, highlighting the principles and best practices of a high-quality postmortem.
-->

当写得好、采取行动并广泛分享时，事后复盘可以成为推动积极的组织变革和防止重复中断的非常有效的工具。为了说明良好的事后复盘写作的原理，本章介绍了在 Google 发生的实际中断的案例研究。一个写得不好的事后复盘的例子强调了“糟糕”的事后复盘做法对试图创造健康事后复盘文化的组织造成损害的原因。然后，我们将坏事后复盘与事件后编写的实际事后复盘进行比较，强调高质量事后复盘的原则和最佳实践。

<!-- English original
The second part of this chapter shares what we’ve learned about creating incentives for nurturing of a robust postmortem culture and how to recognize (and remedy) the early signs that the culture is breaking down.
-->

本章的第二部分分享了我们所学到的关于培养强大事后复盘文化的激励措施，以及如何识别（和补救）文化正在崩溃的早期迹象。

<!-- English original
Finally, we provide tools and templates that you can use to bootstrap a postmortem culture.
-->

最后，我们提供了可用于引导事后复盘文化的工具和模板。

<!-- English original
For a comprehensive discussion on blameless postmortem philosophy, see [Chapter 15](http://bit.ly/2J2Po2W) in our first book, <em>Site Reliability Engineering</em>.
-->

有关不指责的复盘哲学的全面讨论，请参阅[第 15 章](http://bit.ly/2J2Po2W)在我们的第一本书中，<em>斯雷</em>.

<!-- English original
<a id="ref-case_study"></a>
-->

<a id="ref-case_study"></a>

<!-- English original
<a id="sec-1"></a>
-->

<a id="sec-1"></a>

<!-- English original
## Case Study
-->

## 案例研究

<!-- English original
This case study features a routine rack decommission that led to an increase in service latency for our users.<a id="ref-ix_pmrtcs"></a> A bug in our maintenance automation, combined with insufficient rate limits, caused thousands of servers carrying production traffic to simultaneously go offline.
-->

本案例研究以常规机架退役为特色，导致我们用户的服务延迟增加。<a id="ref-ix_pmrtcs"></a> 我们维护自动化中的一个错误，加上速率限制，导致数千台承载生产流量的服务器同时下线。

<!-- English original
While the majority of Google’s servers are located in our proprietary datacenters, we also have racks <a id="ref-idm140087955925216"></a>of proxy/cache machines in colocation facilities (or “colos”). Racks in colos that contain our<a id="ref-idm140087955924544"></a> proxy machines are called <em>satellites</em>. Because satellites undergo regular maintenance and upgrades, a number of satellite racks are being installed or decommissioned at any point in time. At Google, these maintenance processes are largely automated.
-->

虽然 Google 的大多数服务器都位于我们专有的数据中心中，但我们在托管设施（或“Colos”）中也有代理/缓存机器的机架 <a id="ref-idm140087955925216"></a>。包含我们的<a id="ref-idm140087955924544"></a>代理机器的 Colos 中的机架称为<em>卫星</em>。由于卫星进行了定期维护和升级，因此在任何时间点都安装或退役了许多卫星机架。在 Google，这些维护流程在很大程度上是自动化的。

<!-- English original
The decommission process overwrites the full content of all drives in the rack using a process we call <em>diskerase</em>. Once<a id="ref-idm140087955933536"></a> a machine is sent to diskerase, the data it once stored is no longer retrievable. The steps for a typical rack decommission are as follows:
-->

退役过程使用我们称之为 <em>Diskerase</em> 的过程覆盖机架中所有驱动器的全部内容。一旦<a id="ref-idm140087955933536"></a> 一台机器被发送到 Diskerase，它曾经存储的数据不再是可检索的。典型的机架停用步骤如下：

<!-- English original
~~~
# Get all active machines in "satellite"
machines = GetMachines(satellite)

# Send all candidate machines matching "filter" to decom
SendToDecom(candidates=GetAllSatelliteMachines(),
            filter=machines)
~~~
-->

~~~
# Get all active machines in "satellite"
machines = GetMachines(satellite)

# Send all candidate machines matching "filter" to decom
SendToDecom(candidates=GetAllSatelliteMachines(),
            filter=machines)
~~~

<!-- English original
Our case study begins with a satellite rack that was marked for decommissioning. The diskerase step of the decommission process finished successfully, but the automation responsible for the remainder of the machine decommission failed. To debug the failure, we retried the decommission process. The second decommission ran as follows:
-->

我们的案例研究从一个被标记为退役的卫星架开始。退役过程的磁盘删除步骤成功完成，但负责机器其余部分的自动化失败。为了调试失败，我们重试了退役过程。第二次退役运行如下：

<!-- English original
~~~
# Get all active machines in "satellite"
machines = GetMachines(satellite)

# "machines" is an empty list, because the decom flow has already run.
# API bug: an empty list is treated as "no filter", rather than "act on no
# machines"

# Send all candidate machines matching "filter" to decom
SendToDecom(candidates=GetAllSatelliteMachines(),
            filter=machines)

# Send all machines in "candidates" to diskerase.
~~~
-->

~~~
# Get all active machines in "satellite"
machines = GetMachines(satellite)

# "machines" is an empty list, because the decom flow has already run.
# API bug: an empty list is treated as "no filter", rather than "act on no
# machines"

# Send all candidate machines matching "filter" to decom
SendToDecom(candidates=GetAllSatelliteMachines(),
            filter=machines)

# Send all machines in "candidates" to diskerase.
~~~

<!-- English original
Within minutes, the disks of all satellite machines, globally, were erased. The machines were rendered inert and could no longer accept connections from users, so subsequent user connections were routed directly to our datacenters. As a result, users experienced a slight increase in latency. Thanks to good capacity planning, very few of our users noticed the issue during the two days it took us to reinstall machines in the affected colo racks. Following the incident, we spent several weeks auditing and adding more sanity checks to our automation to make our decommission workflow idempotent.
-->

几分钟之内，全球所有卫星机器的磁盘都被抹去了。这些机器是惰性的，不能再接受来自用户的连接，因此后续的用户连接被直接路由到我们的数据中心。结果，用户的延迟略有增加。由于良好的容量规划，我们很少有人注意到我们在受影响的 Colo 机架中重新安装机器的两天时间。事件发生后，我们花了几个星期的时间审核并为我们的自动化添加了更多的健全性检查，以使我们的退役工作流幂等。

<!-- English original
Three years after this outage, we experienced a similar incident: a number of satellites were drained, resulting in increased user latency. The action items implemented from the original postmortem dramatically reduced the blast radius and rate of the second incident.
-->

这次中断三年后，我们遇到了类似的事件。多个卫星集群的流量被移走，导致用户请求延迟上升。第一次事后复盘提出的行动项得到落实后，第二次事件的影响范围和发生速率都大幅降低。

<!-- English original
Suppose you were the person responsible for writing the postmortem for this case study. What would you want to know, and what actions would you propose to prevent this outage from happening again?<a id="ref-idm140087955910496"></a>
-->

假设你是为本案例研究编写事后复盘的人。你想知道什么，你会采取哪些措施来防止这种中断再次发生？<a id="ref-idm140087955910496"></a>

<!-- English original
Let’s start with a not-so-great postmortem for this<a id="ref-ix_pmrtbad"></a> incident.
-->

让我们从一个不太好的事后复盘开始 <a id="ref-ix_pmrtbad"></a> 事件。

<!-- English original
<a id="ref-bad_postmortem"></a>
-->

<a id="ref-bad_postmortem"></a>

<!-- English original
<a id="sec-2"></a>
-->

<a id="sec-2"></a>

<!-- English original
## Bad Postmortem
-->

## 反面复盘示例

<!-- English original
> <a id="ref-postmortem_all_satellite_machines_sent_to"></a>
>
> **Postmortem: All Satellite Machines Sent to Diskerase**
>
> <strong>2014-August-11</strong>
>
> <table class="border">
> <tbody>
> <tr>
> <td><strong>Owner:</strong></td>
> <td>maxone@, logantwo@, sydneythree@, dylanfour@</td>
> </tr>
> <tr>
> <td><strong>Shared with:</strong></td>
> <td>satellite-infra-team@</td>
> </tr>
> <tr>
> <td><strong>Status:</strong></td>
> <td>Final</td>
> </tr>
> <tr>
> <td><strong>Incident date:</strong></td>
> <td>2014-August-11</td>
> </tr>
> <tr>
> <td><strong>Published:</strong></td>
> <td>2014-December-30</td>
> </tr>
> </tbody>
> </table>
>
> <b>Executive Summary</b>
>
> <table class="border">
> <tbody>
> <tr>
> <td><strong>Impact:</strong></td>
> <td>All Satellite machines are sent to diskerase, which practically wiped out Google Edge.</td>
> </tr>
> <tr>
> <td><strong>Root cause:</strong></td>
> <td>dylanfour@ ignored the automation setup and ran the cluster turnup logic manually, which triggered an existing bug.</td>
> </tr>
> </tbody>
> </table>
>
> <b>Problem Summary</b>
>
> <table class="border">
> <tbody>
> <tr>
> <td><strong>Duration of problem:</strong></td>
> <td>40min</td>
> </tr>
> <tr>
> <td><strong>Product(s) affected:</strong></td>
> <td>satellite-infra-team</td>
> </tr>
> <tr>
> <td><strong>% of product affected:</strong></td>
> <td>All satellite clusters.</td>
> </tr>
> <tr>
> <td><strong>User impact:</strong></td>
> <td>All queries that normally go to satellites were served from the core instead, causing increased latency.</td>
> </tr>
> <tr>
> <td><strong>Revenue impact:</strong></td>
> <td>Some ads were not served due to the lost queries. Exact revenue impact unknown at this time.</td>
> </tr>
> <tr>
> <td><strong>Detection:</strong></td>
> <td>Monitoring alert.</td>
> </tr>
> <tr>
> <td><strong>Resolution:</strong></td>
> <td>Diverting traffic to core followed by manual repair of edge clusters.</td>
> </tr>
> </tbody>
> </table>
>
> <b>Background (optional)</b>
>
> <b>Impact</b>
>
> **<dfn>User impact</dfn>**
>
> All queries that normally go to satellites were instead served from the core, causing increased latency to user traffic.
>
> **<dfn>Revenue impact</dfn>**
>
> Some ads were not served due to the lost queries.
>
> <b>Root Causes and Trigger</b>
>
> Cluster turnup/turndown automation is not meant to be idempotent. The tool has safeguards to ensure that certain steps cannot be run more than once. Unfortunately, there is nothing to stop someone from running the code manually as many times as they want. None of the documentation mentioned this gotcha. As a result, most team members think it’s okay to run the process multiple times if it doesn’t work.
>
> This is exactly what happened during a routine decommissioning of a rack. The rack was being replaced with a new Iota-based satellite. dylanfour@ completely ignored the fact that the turnup had already executed once and was stuck in the first attempt. Due to careless ignorance, they triggered a bad interaction that assigned all the satellite machines to the diskerase team.
>
> <b>Recovery Efforts</b>
>
> <b>Lessons Learned</b>
>
> Things that went well
>
> - Alerting caught the issue immediately.
> - Incident management went well.
>
> Things that went poorly
>
> - The team (especially maxone@, logantwo@) never wrote any documentation to tell SREs not to run the automation multiple times, which is ridiculous.
> - On-call did not act soon enough to prevent most satellite machines from being erased. This is not the first time that on-call failed to react in time.
>
> Where we got lucky
>
> - Core was able to serve all the traffic that normally would have gone to the Edge. I can’t believe we survived this one!!!
>
> <b>Action Items</b>
>
> <table class="border">
> <thead>
> <tr>
> <th><strong>Action item</strong></th>
> <th><strong>Type</strong></th>
> <th><strong>Priority</strong></th>
> <th><strong>Owner</strong></th>
> <th><strong>Tracking bug</strong></th>
> </tr>
> </thead>
> <tbody>
> <tr>
> <td>Make automation better.</td>
> <td>mitigate</td>
> <td>P2</td>
> <td>logantwo@</td>
> <td> </td>
> </tr>
> <tr>
> <td>Improve paging and alerting.</td>
> <td>detect</td>
> <td>P2</td>
> <td> </td>
> <td> </td>
> </tr>
> <tr>
> <td>sydneythree@ needs to learn proper cross-site handoff protocol so nobody has to work on duplicate issues.</td>
> <td>mitigate</td>
> <td>P2</td>
> <td> </td>
> <td>BUG6789</td>
> </tr>
> <tr>
> <td>Train humans not to run unsafe commands.</td>
> <td>prevent</td>
> <td>P2</td>
> <td> </td>
> <td> </td>
> </tr>
> </tbody>
> </table>
>
> <b>Glossary</b>
-->

> <a id="ref-postmortem_all_satellite_machines_sent_to"></a>
>
> **事后复盘：所有卫星机器被发送到 Diskerase**
>
> <strong>2014-8 月 11 日</strong>
>
> <table class="border">
> <tbody>
> <tr>
> <td><strong>业主：</strong></td>
> <td>maxone@, logantwo@, sydneythree@, dylanfour@</td>
> </tr>
> <tr>
> <td><strong>共享：</strong></td>
> <td>卫星红外队@</td>
> </tr>
> <tr>
> <td><strong>状态：</strong></td>
> <td>最后</td>
> </tr>
> <tr>
> <td><strong>事件日期：</strong></td>
> <td>2014-8 月 11 日</td>
> </tr>
> <tr>
> <td><strong>发表：</strong></td>
> <td>2014-12 月 30 日</td>
> </tr>
> </tbody>
> </table>
>
> <b>执行摘要</b>
>
> <table class="border">
> <tbody>
> <tr>
> <td><strong>影响：</strong></td>
> <td>所有卫星机器都被发送到 Diskerase，这实际上摧毁了 Google Edge。</td>
> </tr>
> <tr>
> <td><strong>根本原因：</strong></td>
> <td>Dylanfour@ 忽略了自动化设置并手动运行了集群启动逻辑，这引发了一个现有的错误。</td>
> </tr>
> </tbody>
> </table>
>
> <b>问题总结</b>
>
> <table class="border">
> <tbody>
> <tr>
> <td><strong>问题持续时间：</strong></td>
> <td>40 分钟</td>
> </tr>
> <tr>
> <td><strong>受影响的产品：</strong></td>
> <td>卫星-infra-team</td>
> </tr>
> <tr>
> <td><strong>受影响的产品百分比：</strong></td>
> <td>所有卫星集群。</td>
> </tr>
> <tr>
> <td><strong>用户影响：</strong></td>
> <td>所有通常发送到卫星的查询都是从核心提供的，导致延迟增加。</td>
> </tr>
> <tr>
> <td><strong>收入影响：</strong></td>
> <td>由于丢失的查询，有些广告没有投放。目前未知的确切收入影响。</td>
> </tr>
> <tr>
> <td><strong>检测：</strong></td>
> <td>监控告警。</td>
> </tr>
> <tr>
> <td><strong>决议：</strong></td>
> <td>将流量转移到核心，然后手动修复边缘集群。</td>
> </tr>
> </tbody>
> </table>
>
> <b>背景（可选）</b>
>
> <b>碰撞</b>
>
> **<dfn>用户影响</dfn>**
>
> 通常发送到卫星的所有查询都来自核心，从而导致用户流量的延迟增加。
>
> **<dfn>收入影响</dfn>**
>
> 由于丢失的查询，有些广告没有投放。
>
> <b>根本原因和触发</b>
>
> 集群调高/倒车自动化并不意味着是幂等的。该工具具有确保某些步骤不能多次运行的保护措施。不幸的是，没有什么可以阻止某人手动运行代码的次数。没有任何文档提到这个问题。因此，大多数团队成员认为，如果它不起作用，可以多次运行该过程。
>
> 这正是在机架的例行退役期间发生的事情。机架正在被新的基于 IOTA 的卫星所取代。Dylanfour@ 完全忽略了 Turnup 已经执行过一次并被卡在第一次尝试中的事实。由于粗心的无知，他们引发了一次不良互动，将所有卫星机器分配给了 Diskerase 团队。
>
> <b>恢复努力</b>
>
> <b>经验教训</b>
>
> 进展顺利的事情
>
> - 告警立即发现了问题。
> - 事件管理进展顺利。
>
> 进展不顺利的事情
>
> - 团队（尤其是 maxone@、logantwo@）从未写过任何文档来告诉 SRE 不要多次运行自动化，这很荒谬。
> - 值班没有尽快采取行动，以防止大多数卫星机器被删除。这不是值班第一次未能及时做出反应。
>
> 我们走运的地方
>
> - Core 能够为所有通常会进入边缘的流量提供服务。我不敢相信我们能活下来！！！
>
> <b>行动项</b>
>
> <table class="border">
> <thead>
> <tr>
> <th><strong>行动项</strong></th>
> <th><strong>类型</strong></th>
> <th><strong>优先</strong></th>
> <th><strong>所有者</strong></th>
> <th><strong>跟踪错误</strong></th>
> </tr>
> </thead>
> <tbody>
> <tr>
> <td>使自动化变得更好。</td>
> <td>止血</td>
> <td>P2</td>
> <td>logantwo@</td>
> <td> </td>
> </tr>
> <tr>
> <td>改进呼叫和告警。</td>
> <td>检测</td>
> <td>P2</td>
> <td> </td>
> <td> </td>
> </tr>
> <tr>
> <td>SydneyThree@ 需要学习适当的跨站点切换协议，因此没有人必须处理重复的问题。</td>
> <td>止血</td>
> <td>P2</td>
> <td> </td>
> <td>BUG6789</td>
> </tr>
> <tr>
> <td>训练人类不要运行不安全的命令。</td>
> <td>预防</td>
> <td>P2</td>
> <td> </td>
> <td> </td>
> </tr>
> </tbody>
> </table>
>
> <b>词汇表</b>

<!-- English original
<a id="ref-why_is_this_postmortem_badquestion_mark"></a>
-->

<a id="ref-why_is_this_postmortem_badquestion_mark"></a>

<!-- English original
<a id="sec-3"></a>
-->

<a id="sec-3"></a>

<!-- English original
### Why Is This Postmortem Bad?
-->

### 这份复盘报告有哪些问题？

<!-- English original
The <a id="ref-idm140087955846096"></a>example “bad” postmortem contains a number of common failure modes that we try to avoid. <a id="ref-ix_pmrtbadwhy"></a>The following sections explain how to improve upon this postmortem.
-->

<a id="ref-idm140087955846096"></a>示例“坏”事后复盘包含了许多我们试图避免的常见故障模式。<a id="ref-ix_pmrtbadwhy"></a>以下部分解释了如何改进此事后复盘。

<!-- English original
<a id="ref-missing_context"></a>
-->

<a id="ref-missing_context"></a>

<!-- English original
<a id="sec-4"></a>
-->

<a id="sec-4"></a>

<!-- English original
#### Missing context
-->

#### 缺少背景信息

<!-- English original
From the outset, our example postmortem introduces terminology that’s specific to traffic serving (e.g., “satellites”) and lower layers of machine <a id="ref-idm140087955837584"></a>management automation at Google (e.g., “diskerase”). If you need to provide additional context as part of the postmortem, use the Background and/or Glossary sections (which can link to longer documents). In this case, both sections were blank.
-->

从一开始，我们的示例事后复盘就引入了特定于流量服务（例如，“卫星”）和 Google <a id="ref-idm140087955837584"></a> 管理自动化的术语（例如，“Diskerase”）。如果你需要在事后复盘中提供额外的上下文，请使用背景和/或词汇表部分（可以链接到更长的文档）。在这种情况下，两个部分都是空白的。

<!-- English original
If you don’t properly contextualize content when writing a postmortem, the document might be misunderstood or even ignored. It’s important to remember that your audience extends beyond the immediate team.
-->

如果你在编写事后复盘时没有正确地将内容置于上下文中，则文档可能会被误解甚至被忽略。重要的是要记住，你的受众超出了直接团队。

<!-- English original
<a id="ref-key_details_omitted"></a>
-->

<a id="ref-key_details_omitted"></a>

<!-- English original
<a id="sec-5"></a>
-->

<a id="sec-5"></a>

<!-- English original
#### Key details omitted
-->

#### 遗漏关键细节

<!-- English original
Multiple sections contain high-level summaries <a id="ref-idm140087955838608"></a>but lacked important details. For example:
-->

多个部分包含高级摘要 <a id="ref-idm140087955838608"></a>，但缺乏重要细节。例如：

<!-- English original
**Problem summary**
-->

**问题总结**

<!-- English original
For outages affecting multiple services,<a id="ref-idm140087955831152"></a> you should present numbers to give a consistent representation of impact. <a id="ref-idm140087955829216"></a>The only numerical data our example provides is the duration of the problem. We don’t have enough details to estimate the size or impact of the outage. Even if there is no concrete data, a well-informed estimate is better than no data at all. After all, if you don’t know how to measure it, then you can’t know it’s fixed!
-->

对于影响多个服务的中断，<a id="ref-idm140087955831152"></a> 你应该提供数字以提供一致的影响。<a id="ref-idm140087955829216"></a>我们的示例提供的唯一数值数据是问题的持续时间。我们没有足够的细节来估计中断的大小或影响。即使没有具体的数据，消息灵通的估计总比没有数据要好。毕竟，如果你不知道如何衡量它，那么你就无法知道它是固定的！

<!-- English original
**Root causes and trigger**
-->

**根本原因和触发**

<!-- English original
Identifying the root causes and trigger is one of the most important reasons to write a postmortem. <a id="ref-idm140087955826992"></a>Our example contains a small paragraph that describes the root causes and trigger, but it doesn’t explore the lower-level details of the issue.
-->

确定根本原因和触发因素是编写事后复盘的最重要原因之一。<a id="ref-idm140087955826992"></a>我们的示例包含一个描述根本原因和触发器的小段落，但它没有探讨问题的底层细节。

<!-- English original
**Recovery efforts**
-->

**恢复努力**

<!-- English original
A postmortem acts as the record of an incident for its readers. A good postmortem will let readers know<a id="ref-idm140087955822464"></a> what happened, how the issue was mitigated, and how users were impacted. The answers to many of these questions are typically found in the Recovery Efforts section, which was left empty in our example.
-->

事后复盘报告为读者记录事件的经过。一份好的报告应该让读者了解<a id="ref-idm140087955822464"></a>发生了什么、团队如何止血，以及用户受到了什么影响。许多问题通常都能在“恢复工作”一节找到答案，而示例中的这一节却是空白的。

<!-- English original
If an outage merits a postmortem, you should also take the time to accurately capture and document the necessary details. The reader should get a complete view of the outage and, more importantly, learn something new.
-->

如果一次服务中断值得做事后复盘，就值得花时间准确记录必要的细节。读者应该能了解服务中断的全貌，更重要的是，还能从中学到新东西。

<!-- English original
<a id="ref-key_action_item_characteristics_missing"></a>
-->

<a id="ref-key_action_item_characteristics_missing"></a>

<!-- English original
<a id="sec-6"></a>
-->

<a id="sec-6"></a>

<!-- English original
#### Key action item characteristics missing
-->

#### 行动项缺少关键信息

<!-- English original
The Action Items (AIs) section of our example is missing the core aspects of an actionable plan to prevent recurrence.<a id="ref-idm140087955825536"></a> For example:
-->

我们示例的行动项（AIS） 部分缺少可操作计划的核心方面，以防止再次发生。<a id="ref-idm140087955825536"></a> 例如：

<!-- English original
- The action items are mostly mitigative. To minimize the likelihood of the outage recurring, you should include some <a id="ref-idm140087955817696"></a>preventative action items and fixes. The one “preventative” action item suggests we “make humans less error-prone.” In general, trying to change human behavior is less reliable than changing automated systems and processes. (Or as Dan Milstein [once quipped](http://bit.ly/2syrmBF): “Let’s plan for a future where we’re all as stupid as we are today.”)
- All of the action items have been tagged with an equal priority. There’s no way to determine which action to tackle first.
- The first two action items in the list use ambiguous phrases like “Improve” and “Make better.” These terms are vague and open to interpretation. Using unclear language makes it difficult to measure and understand success criteria.
- Only one action item was assigned a tracking bug. Without a formal tracking process, action items from postmortems are often forgotten, resulting in outages.
-->

- 行动项大多着眼于止血。为了尽量避免服务再次中断，还应加入一些<a id="ref-idm140087955817696"></a>预防性行动项和修复措施。唯一一项标为“预防”的行动建议我们“让人少犯错”。一般来说，改变自动化系统和流程要比试图改变人的行为更可靠。正如 Dan Milstein [曾经打趣道](http://bit.ly/2syrmBF)：“做计划时，不妨假定未来的我们和今天一样笨。”
- 所有动作项目都以同等优先级标记。没有办法确定首先要解决的行动。
- 列表中的前两个动作项目使用了诸如“改进”和“使更好”这样的模棱两可的短语。这些术语含糊不清，可以解释。使用不清晰的语言使得衡量和理解成功标准变得困难。
- 只有一个动作项目被分配了一个跟踪错误。如果没有正式的跟踪流程，事后复盘的行动项往往会被遗忘，导致中断。

<!-- English original
> **Note**
>
> In the words of Ben Treynor Sloss, Google’s VP for 24/7 Operations: “To our users, a postmortem without subsequent action is indistinguishable from no postmortem. Therefore, all postmortems which follow a user-affecting outage must have at least one P[01] bug associated with them. I personally review exceptions. There are very few exceptions.”
-->

> **注意**
>
> 用 Google 的 24/7 运营副总裁 Ben Treynor Sloss 的话来说：“对于我们的用户来说，没有后续操作的事后复盘与没有事后复盘是无法区分的。因此，所有遵循用户影响中断的事后复盘都必须至少有一个 P[01] 与之相关的错误。我个人审查例外情况。很少有例外。”

<!-- English original
<a id="ref-counterproductive_finger_pointing"></a>
-->

<a id="ref-counterproductive_finger_pointing"></a>

<!-- English original
<a id="sec-7"></a>
-->

<a id="sec-7"></a>

<!-- English original
#### Counterproductive finger pointing
-->

#### 相互指责，适得其反

<!-- English original
Every postmortem has the potential to lapse into a blameful narrative. Let’s take a look at some <a id="ref-idm140087955806400"></a>examples:
-->

每个事后复盘都有可能陷入可指责的叙述中。让我们看一下 <a id="ref-idm140087955806400"></a> 的例子：

<!-- English original
**Things that went poorly**
-->

**进展不顺利的事情**

<!-- English original
The entire team is blamed for the outage, while two members (maxone@ and logantwo@) are specifically called out.
-->

整个团队都因中断而受到指责，而两名成员（maxone@ 和 logantwo@）则被特别召唤。

<!-- English original
**Action items**
-->

**行动项**

<!-- English original
The last item in the list targets sydneythree@ for succumbing to pressure and mismanaging the cross-site handoff.
-->

列表中的最后一个项目是 SydneyThree@ 屈服于压力和管理跨站点切换的错误。

<!-- English original
**Root causes and trigger**
-->

**根本原因和触发**

<!-- English original
dylanfour@ is held solely responsible for the outage.
-->

报告将服务中断的全部责任归咎于 dylanfour@ 一人。

<!-- English original
It may seem like a good idea to highlight individuals in a postmortem. Instead, this practice leads team members to become risk-averse because they’re afraid of being publicly shamed. They may be motivated to cover up facts critical to understanding and preventing recurrence.
-->

在事后复盘中突出显示个人似乎是个好主意。相反，这种做法会导致团队成员变得厌恶风险，因为他们害怕被公开羞辱。他们可能有动机掩盖对理解和防止复发至关重要的事实。

<!-- English original
<a id="ref-animated_language"></a>
-->

<a id="ref-animated_language"></a>

<!-- English original
<a id="sec-8"></a>
-->

<a id="sec-8"></a>

<!-- English original
#### Animated language
-->

#### 措辞情绪化

<!-- English original
A postmortem is a factual artifact that should be free from personal judgments and subjective language.<a id="ref-idm140087955798944"></a><a id="ref-idm140087955798144"></a> It should consider multiple perspectives and be respectful of others. Our example postmortem contains multiple examples of undesirable language:
-->

事后复盘是一种事实工件，应该不受个人判断和主观语言的影响。<a id="ref-idm140087955798944"></a><a id="ref-idm140087955798144"></a> 它应该考虑多种观点并尊重他人。我们的示例事后复盘包含多个不良语言的示例：

<!-- English original
**Root causes and trigger**
-->

**根本原因和触发**

<!-- English original
Superfluous language (e.g., “careless ignorance”)
-->

多余的语言（例如，“粗心的无知”）

<!-- English original
**Things that went poorly**
-->

**进展不顺利的事情**

<!-- English original
Animated text (e.g., “which is ridiculous”)
-->

动画文本（例如，“这很荒谬”）

<!-- English original
**Where we got lucky**
-->

**我们走运的地方**

<!-- English original
An exclamation of disbelief (e.g., “I can’t believe we survived this one!!!”)
-->

一种难以置信的感叹（例如，“我不敢相信我们幸免于难！”）

<!-- English original
Animated language and dramatic descriptions of events distract from the key message and erode psychological safety. Instead, provide verifiable data to justify the severity of a statement.
-->

对事件的动画语言和戏剧性描述分散了关键信息的注意力并侵蚀了心理安全。相反，提供可验证的数据来证明陈述的严重性。

<!-- English original
<a id="ref-missing_ownership"></a>
-->

<a id="ref-missing_ownership"></a>

<!-- English original
<a id="sec-9"></a>
-->

<a id="sec-9"></a>

<!-- English original
#### Missing ownership
-->

#### 责任归属不明

<!-- English original
Declaring official ownership results in accountability, which leads to action. <a id="ref-idm140087955788560"></a>Our example postmortem contains several examples of missing ownership:
-->

宣布正式所有权会导致问责制，从而导致行动。<a id="ref-idm140087955788560"></a>我们的示例事后复盘包含几个缺失所有权的示例：

<!-- English original
- The postmortem lists four owners. Ideally, an owner is a single point of contact who is responsible for the postmortem, follow-up, and completion.
- The Action Items section has little or no ownership for its entries. Actions items without clear owners are less likely to be resolved.
-->

- 事后复盘列出了四个所有者。理想情况下，所有者是负责事后复盘、跟进和完成的单点联系人。
- 操作项目部分对其条目的所有权很少或没有所有权。没有明确所有者的行动项不太可能得到解决。

<!-- English original
It’s better to have a single owner and multiple collaborators.
-->

最好有一个所有者和多个合作者。

<!-- English original
<a id="ref-limited_audience"></a>
-->

<a id="ref-limited_audience"></a>

<!-- English original
<a id="sec-10"></a>
-->

<a id="sec-10"></a>

<!-- English original
#### Limited audience
-->

#### 分享范围有限

<!-- English original
Our example postmortem was shared only among members of the team.<a id="ref-idm140087955781952"></a> By default, the document should have been accessible to everyone at the company. We recommend proactively sharing your postmortem as widely as possible—perhaps even with your customers. The value of a postmortem is proportional to the learning it creates. The more people that can learn from past incidents, the less likely they are to be repeated. A thoughtful and honest postmortem is also a key tool in restoring shaken trust.
-->

我们的示例事后复盘仅在团队成员之间共享。<a id="ref-idm140087955781952"></a> 默认情况下，公司的每个人都应该可以访问该文档。我们建议尽可能广泛地主动共享你的事后复盘——甚至与你的客户一起。事后复盘的值与它创建的学习成正比。从过去事件中吸取教训的人越多，重复的可能性就越小。周到和诚实的事后复盘也是恢复动摇信任的关键工具。

<!-- English original
As your experience and comfort grows, you will also likely expand your “audience” to nonhumans. Mature postmortem cultures often add machine-readable tags (and other metadata) to enable downstream analytics.
-->

随着你的体验和舒适度的增长，你也可能会将你的“观众”扩展到非人类。成熟的事后复盘文化通常会添加机器可读的标签（和其他元数据）来实现下游分析。

<!-- English original
<a id="ref-delayed_publication"></a>
-->

<a id="ref-delayed_publication"></a>

<!-- English original
<a id="sec-11"></a>
-->

<a id="sec-11"></a>

<!-- English original
#### Delayed publication
-->

#### 发布不及时

<!-- English original
Our example postmortem was published four months after the incident.<a id="ref-idm140087955779648"></a> In the interim, had the incident recurred (which in reality, did happen), team members likely would have forgotten key details that a timely postmortem <a id="ref-idm140087955780816"></a>would have captured.
-->

我们的示例事后复盘在事件发生四个月后发布。<a id="ref-idm140087955779648"></a> 在此期间，如果事件再次发生（实际上确实发生了），团队成员可能会忘记及时的事后复盘 <a id="ref-idm140087955780816"></a> 会捕捉到的关键细节。

<!-- English original
<a id="ref-good_postmortem"></a>
-->

<a id="ref-good_postmortem"></a>

<!-- English original
<a id="sec-12"></a>
-->

<a id="sec-12"></a>

<!-- English original
## Good Postmortem
-->

## 正面复盘示例

<!-- English original
> **Note**
>
> This is an actual postmortem. <a id="ref-ix_pmrtgood"></a>In some cases, we fictionalized names of individuals and teams. We also replaced actual values with placeholders to protect sensitive capacity information. In the postmortems that you create for your internal consumption, you should absolutely include specific numbers!
-->

> **注意**
>
> 这是一个实际的事后复盘。<a id="ref-ix_pmrtgood"></a>在某些情况下，我们虚构了个人和团队的名称。我们还用占位符替换了实际值，以保护敏感容量信息。在你为内部消费创建的事后复盘中，你绝对应该包含特定数字！

<!-- English original
> <a id="ref-postmortem_all_satellite_machines-id00048"></a>
>
> **Postmortem: All Satellite Machines Sent to Diskerase**
>
> <strong>2014-August-11</strong>
>
> <table>
> <tbody>
> <tr>
> <td><strong>Owner:</strong></td>
> <td>
> <p>Postmortem: maxone@, logantwo@</p>
> <p>Datacenter Automation: sydneythree@</p>
> <p>Network: dylanfour@</p>
> <p>Server Management: finfive@</p>
> </td>
> </tr>
> <tr>
> <td><strong>Shared with:</strong></td>
> <td><a href="mailto:all_engineering_employees@google.com">all_engineering_employees@google.com</a></td>
> </tr>
> <tr>
> <td><strong>Status:</strong></td>
> <td>Final</td>
> </tr>
> <tr>
> <td><strong>Incident date:</strong></td>
> <td>Mon, August 11, 2014, 17:10 to 17:50 PST8PDT</td>
> </tr>
> <tr>
> <td><strong>Published:</strong></td>
> <td>Fri, August 15, 2014</td>
> </tr>
> </tbody>
> </table>
>
> <b>Executive Summary</b>
>
> <table class="border">
> <tbody>
> <tr>
> <td><strong>Impact:</strong></td>
> <td>
> <p>Frontend queries dropped</p>
> <p>Some ads were not served</p>
> <p>There was a latency increase for all services normally served from satellite for nearly two days</p>
> </td>
> </tr>
> <tr>
> <td><strong>Root cause:</strong></td>
> <td>A bug in turndown automation caused all satellite machines, instead of just one rack of satellite machines, to be sent to diskerase. This resulted in all satellite machines entering the decom workflow, which wiped their disks. The result was a global satellite frontend outage.</td>
> </tr>
> </tbody>
> </table>
>
> <b>Problem Summary</b>
>
> <table class="border">
> <tbody>
> <tr>
> <td><strong>Duration of problem:</strong></td>
> <td>
> <p>Main outage: Mon, August 11, 17:10 to 17:50 PST8PDT</p>
> <p>Reconstruction work and residual pains through Wed, August 13, 07:46 PST8PDT, then the incident was closed.</p>
> </td>
> </tr>
> <tr>
> <td><strong>Product(s) affected:</strong></td>
> <td>Frontend Infrastructure, specifically all satellite locations.</td>
> </tr>
> <tr>
> <td><strong>% of product affected:</strong></td>
> <td>Global—all traffic normally served from satellites (typically 60% of global queries).</td>
> </tr>
> <tr>
> <td><strong>User impact:</strong></td>
> <td>
> <p>[Value redacted] frontend queries dropped over a period of 40 minutes ([value redacted] QPS averaged over the period, [value redacted] % of global traffic).</p>
> <p>Latency increase for all services normally served from satellite for nearly two days.</p>
> </td>
> </tr>
> <tr>
> <td><strong>Revenue impact:</strong></td>
> <td>The exact revenue impact unknown at this time.</td>
> </tr>
> <tr>
> <td><strong>Detection:</strong></td>
> <td>Blackbox alerting: traffic-team was paged with “satellite <code>a12bcd34</code> failing too many HTTP requests” for ~every satellite in the world.</td>
> </tr>
> <tr>
> <td><strong>Resolution:</strong></td>
> <td>The outage itself was rapidly mitigated by moving all of Google’s frontend traffic to core clusters, at the cost of additional latency for user traffic.</td>
> </tr>
> </tbody>
> </table>
>
> <b>Background (optional)</b>
>
> If you’re unfamiliar with frontend traffic serving and the lower layers of serving automation at Google, read the glossary before you continue.
>
> <b>Impact</b>
>
> User impact
>
> - [Value redacted] frontend queries dropped over a period of [value redacted] minutes. [Value redacted] QPS averaged over the period, [value redacted] % of global traffic. Our monitoring suggests a much larger crater; however, the data was unreliable as it ceased monitoring satellites that were still serving, thinking they were turned down. The appendix describes how the above numbers were estimated.
> - There was a latency increase for all services normally served from satellite for nearly two days:
>
>   - [Value redacted] ms RTT spikes for countries near core clusters
>   - Up to+[value redacted] ms for locations relying more heavily on satellites (e.g., Australia, New Zealand, India)
>
> Revenue impact
>
> Some ads were not served due to the lost queries. The exact revenue impact is unknown at this time:
>
> - Display and video: The data has very wide error bars due to day-on-day fluctuations, but we estimate between [value redacted] % and [value redacted] % of revenue loss on the day of the outage.
> - Search: [Value redacted] % to [value redacted] % loss between 17:00 to 18:00, again with wide error bars.
>
> Team impact
>
> - The Traffic team spent ~48 hours with all hands on deck rebuilding satellites.
> - NST had a higher-than-normal interrupt/pager load because they needed to traffic-engineer overloaded peering links.
> - Some services may have seen increased responses served at their frontends due to reduced cache hit rate in the GFEs.
>
>   - For example, see this thread [link] about [cache-dependent service].
>   - [Cache-dependent service] saw their cache hit rate at the GFEs drop from [value redacted ] % to [value redacted] % before slowly recovering.
>
> Incident document
>
> [The link to our incident tracking document has been redacted.]
>
> <b>Root Causes and Trigger</b>
>
> A longstanding input validation bug in the Traffic Admin server was triggered by the manual reexecution of a workflow to decommission the `a12bcd34` satellite. The bug removed the machine constraint on the decom action, sending all satellite machines to decommission.
>
> From there, datacenter automation executed the decom workflow, wiping the hard drives of the majority of satellite machines before this action could be stopped.
>
> The Traffic Admin server provides a `ReleaseSatelliteMachines` RPC. This handler initiates satellite decommission using three MDB API calls:
>
> - Look up the rack name associated with the edge node (e.g., `a12bcd34` -> &lt;rack name>).
> - Look up the machine names associated with the rack (&lt;rack> -> &lt;machine 1>, &lt;machine 2>, etc.).
> - Reassign those machines to diskerase, which indirectly triggers the decommission workflow.
>
> This procedure is not idempotent, due to a known behavior of the MDB API combined with a missing safety check. If a satellite node was previously successfully sent to decom, step 2 above returns an empty list, which is interpreted in step 3 as the absence of a constraint on a machine hostname.
>
> This dangerous behavior has been around for a while, but was hidden by the workflow that invokes the unsafe operation: the workflow step invoking the RPC is marked “run once,” meaning that the workflow engine will not reexecute the RPC once it has succeeded.
>
> However, “run once” semantics don’t apply across multiple instances of a workflow. When the Cluster Turnup team manually started another run of the workflow for `a12bcd34`, this action triggered the `admin_server` bug.
>
> <b>Timeline/Recovery Efforts</b>
>
> [The link to our Timeline log has been elided for book publication. In a real postmortem, this information would always be included.]
>
> <b>Lessons Learned</b>
>
> Things that went well
>
> - Evacuating the edge. GFEs in core are explicitly capacity-planned to allow this to happen, as is the production backbone (aside from peering links; see the Outage list in the next section). This edge evacuation allowed the Traffic team to mitigate promptly without fear.
> - Automatic mitigation of catastrophic satellite failure. Cover routes automatically pull traffic from failing satellites back to core clusters, and satellites drain themselves when abnormal churn is detected.
> - Satellite decom/diskerase worked very effectively and rapidly, albeit as a [confused deputy](http://bit.ly/2syHumz).
> - The outage triggered a quick IMAG response via OMG and the tool proved useful for ongoing incident tracking. The cross-team response was excellent, and OMG further helped keep everyone talking to each other.
>
> Things that went poorly
>
> Outage
>
> - The Traffic Admin server lacked the appropriate sanity checks on the commands it sent to MDB. All commands should be idempotent, or at least fail-safe on repeat invocations.
> - MDB did not object to the missing hostname constraint in the ownership change request.
> - The decom workflow doesn’t cross-check decom requests with other data sources (e.g., planned rack decoms). As a result, there were no objections to the request to trash (many) geographically diverse machines.
> - The decom workflow is not rate-limited. Once the machines entered decom, disk erase and other decom steps proceeded at maximum speed.
> - Some peering links between Google and the world were overloaded as a result of the egress traffic shifting to different locations when satellites stopped serving, and their queries were instead served from core. This resulted in short bursts of congestion to select peers until satellites were restored, and mitigation work by NST to match.
>
> Recovery
>
> - Reinstalls of satellite machines were slow and unreliable. Reinstallations use TFTP to transmit data, which works poorly when transmitting to satellites at the end of high-latency links.
> - The Autoreplacer infrastructure was not able to handle the simultaneous setup of [value redacted] of GFEs at the time of the outage. Matching the velocity of automated setups required the labor of many SREs working in parallel performing manual setups. The factors below contributed to the initial slowness of the automation:
>
>   - Overly strict SSH timeouts prevented reliable Autoreplacer operation on very remote satellites.
>   - A slow kernel upgrade process was executed regardless of whether the machine already had the correct version.
>   - A concurrency regression in Autoreplacer prevented running more than two machine setup tasks per worker machine.
>   - Confusion about the behavior of the Autoreplacer wasted time and effort.
> - The monitoring configuration delta safety checks (25% change) did not trigger when 23% of the targets were removed, but did trigger when the same contents (29% of what remained) were readded. This caused a 30-minute delay in reenabling monitoring of the satellites.
> - “The installer” has limited staffing. As a result, making changes is difficult and slow.
> - Use of superuser powers to claw machines back from diskerase left a lot of zombie state, causing ongoing cleanup pain.
>
> Where we got lucky
>
> - GFEs in core clusters are managed very differently from satellite GFEs. As a result, they were not affected by the decom rampage.
> - Similarly, YouTube’s CDN is run as a distinct piece of infrastructure, so YouTube video serving was not affected. Had this failed, the outage would have been much more severe and prolonged.
>
> <b>Action Items</b>
>
> Due to the wide-reaching nature of this incident, we split action items into five themes:
>
> 1. Prevention/risk education
> 2. Emergency response
> 3. Monitoring/alerting
> 4. Satellite/edge provisioning
> 5. Cleanup/miscellaneous
>
> <table class="border" id="ref-preventionsolidusrisk_education">
> <caption>Table 10-1. Prevention/risk education</caption>
> <thead>
> <tr>
> <th><strong>Action items</strong></th>
> <th><strong>Type</strong></th>
> <th><strong>Priority</strong></th>
> <th><strong>Owner</strong></th>
> <th><strong>Tracking bug</strong></th>
> </tr>
> </thead>
> <tbody>
> <tr>
> <td>Audit all systems capable of turning live servers into paperweights (i.e., not just repairs and diskerase workflow).</td>
> <td>investigate</td>
> <td>P1</td>
> <td>sydneythree@</td>
> <td>BUG1234</td>
> </tr>
> <tr>
> <td>File bugs to track implementation of bad input rejection to all systems identified in BUG1234.</td>
> <td>prevent</td>
> <td>P1</td>
> <td>sydneythree@</td>
> <td>BUG1235</td>
> </tr>
> <tr>
> <td>Disallow any single operation from affecting servers spanning namespace/class boundaries.</td>
> <td>mitigate</td>
> <td>P1</td>
> <td>maxone@</td>
> <td>BUG1236</td>
> </tr>
> <tr>
> <td>Traffic admin server needs a safety check to not operate on more than [value redacted] number of nodes.</td>
> <td>mitigate</td>
> <td>P1</td>
> <td>dylanfour@</td>
> <td>BUG1237</td>
> </tr>
> <tr>
> <td>Traffic admin server should ask &lt;safety check service&gt; to approve destructive work.</td>
> <td>prevent</td>
> <td>P0</td>
> <td>logantwo@</td>
> <td>BUG1238</td>
> </tr>
> <tr>
> <td>MDB should reject operations that do not provide values for an expected-present constraint.</td>
> <td>prevent</td>
> <td>P0</td>
> <td>louseven@</td>
> <td>BUG1239</td>
> </tr>
> </tbody>
> </table>
>
> <table class="border" id="ref-emergency_response">
> <caption>Table 10-2. Emergency response</caption>
> <thead>
> <tr>
> <th><strong>Action items</strong></th>
> <th><strong>Type</strong></th>
> <th><strong>Priority</strong></th>
> <th><strong>Owner</strong></th>
> <th><strong>Tracking bug</strong></th>
> </tr>
> </thead>
> <tbody>
> <tr>
> <td>Ensure that serving from core does not overload egress network links.</td>
> <td>repair</td>
> <td>P2</td>
> <td>rileysix@</td>
> <td>BUG1240</td>
> </tr>
> <tr>
> <td>Ensure decom workflow problems are noted under [the link to our emergency stop doc has been redacted] and [the link to our escalations contact page has been redacted].</td>
> <td>mitigate</td>
> <td>P2</td>
> <td>logantwo@</td>
> <td>BUG1241</td>
> </tr>
> <tr>
> <td>Add a big-red-button<sup><a href="#ref-ch10fn1" id="ref-ch10fn1-marker">a</a></sup> disable approach to decom workflows.</td>
> <td>mitigate</td>
> <td>P0</td>
> <td>maxone@</td>
> <td>BUG1242</td>
> </tr>
> </tbody>
> <tbody><tr><td colspan="5"><p id="ref-ch10fn1"><sup><a href="#ref-ch10fn1-marker">a</a></sup> A general term for a shut-down switch (e.g., an emergency power-off button) to be used in catastrophic circumstances to avert further damage.</p></td></tr></tbody></table>
>
> <table class="border" id="ref-monitoringsolidusalerting">
> <caption>Table 10-3. Monitoring/alerting</caption>
> <thead>
> <tr>
> <th><strong>Action items</strong></th>
> <th><strong>Type</strong></th>
> <th><strong>Priority</strong></th>
> <th><strong>Owner</strong></th>
> <th><strong>Tracking bug</strong></th>
> </tr>
> </thead>
> <tbody>
> <tr>
> <td>Monitoring target safety checks should not allow you to push a change that cannot be rolled back.</td>
> <td>mitigate</td>
> <td>P2</td>
> <td>dylanfour@</td>
> <td>BUG1243</td>
> </tr>
> <tr>
> <td>Add an alert when more than [value redacted] % of our machines have been taken away from us. Machines were taken from satellites at 16:38 while the world started paging only at around 17:10.</td>
> <td>detect</td>
> <td>P1</td>
> <td>rileysix@</td>
> <td>BUG1244</td>
> </tr>
> </tbody>
> </table>
>
> <table class="border" id="ref-satellitesolidusedge_provisioning">
> <caption>Table 10-4. Satellite/edge provisioning</caption>
> <thead>
> <tr>
> <th><strong>Action items</strong></th>
> <th><strong>Type</strong></th>
> <th><strong>Priority</strong></th>
> <th><strong>Owner</strong></th>
> <th><strong>Tracking bug</strong></th>
> </tr>
> </thead>
> <tbody>
> <tr>
> <td>Use iPXE to use HTTPS to make reinstalls more reliable/faster.</td>
> <td>mitigate</td>
> <td>P2</td>
> <td>dylanfour@</td>
> <td>BUG1245</td>
> </tr>
> </tbody>
> </table>
>
> <table class="border" id="ref-cleanupsolidusmiscellaneous">
> <caption>Table 10-5. Cleanup/miscellaneous</caption>
> <thead>
> <tr>
> <th><strong>Action items</strong></th>
> <th><strong>Type</strong></th>
> <th><strong>Priority</strong></th>
> <th><strong>Owner</strong></th>
> <th><strong>Tracking bug</strong></th>
> </tr>
> </thead>
> <tbody>
> <tr>
> <td>Review MDB-related code in our tools and bring the admin server backup to unwedge turnups/turndowns.</td>
> <td>repair</td>
> <td>P2</td>
> <td>rileysix@</td>
> <td>BUG1246</td>
> </tr>
> <tr>
> <td>
> <p>Schedule DiRT tests:</p>
> <ul>
> <li>
> <p>Bring back satellite after diskerase.</p>
> </li>
> <li>
> <p>Do the same for YouTube CDN.</p>
> </li>
> </ul>
> </td>
> <td>mitigate</td>
> <td>P2</td>
> <td>louseven@</td>
> <td>BUG1247</td>
> </tr>
> </tbody>
> </table>
>
> <b>Glossary</b>
>
> **<dfn>Admin server</dfn>**
>
> An RPC server that enables automation to execute privileged operations for frontend serving infrastructure.<a id="ref-idm140087955598800"></a> The automation server is most visibly involved in the implementation of PCRs and cluster turnups/turndowns.
>
> **<dfn>Autoreplacer</dfn>**
>
> A system that moves non-Borgified servers from machine to machine. It’s used to keep services running in the face of machine failures, and also to support forklifts and colo reconfigs.
>
> **<dfn>Borg</dfn>**
>
> A cluster management system designed to manage tasks and machine resources on a massive scale. Borg owns all of the machines in a Borg cell, and assigns tasks to machines that have resources available.
>
> **<dfn>Decom</dfn>**
>
> An abbreviation of <em>decommissioning</em>. Decom of equipment is a process that is relevant to many operational teams.
>
> **<dfn>Diskerase</dfn>**
>
> A process (and associated hardware/software systems) to securely wipe production hard drives before they leave Google datacenters. Diskerase is a step in the decom workflow.
>
> **<dfn>GFE (Google Front End)</dfn>**
>
> The server that the outside world connects to for (almost) all Google services.
>
> **<dfn>IMAG (Incident Management at Google)</dfn>**
>
> A program that establishes a standard, consistent way to handle all types of incidents—from system outages to natural disasters—and organize an effective response.
>
> **<dfn>MDB (Machine Database)</dfn>**
>
> A system that stores all sorts of information about the state of Google machine inventory.
>
> **<dfn>OMG (Outage Management at Google)</dfn>**
>
> An incident management dashboard/tool that serves as a central place for tracking and managing all ongoing incidents at Google.
>
> **<dfn>Satellites</dfn>**
>
> Small, inexpensive racks of machine that serve only nonvideo, frontend traffic from the edge of Google’s network. Almost none of the traditional production cluster infrastructure is available for satellites. Satellites are distinct from the CDN that serves YouTube video content from the edge of Google’s network, and from other places on the wider internet. YouTube CDN was not affected by this incident.
>
> <b>Appendix</b>
>
> **<dfn>Why is `ReleaseSatelliteMachines` not idempotent?</dfn>**
>
> [The response to this question has been elided.]
>
> **<dfn>What happened after the Admin Server assigned all satellites to the diskerase-team?</dfn>**
>
> [The response to this question has been elided.]
>
> **<dfn>What was the true [QPS](http://bit.ly/2JksYtc) loss during the outage?</dfn>**
>
> [The response to this question has been elided.]
>
> **<dfn>IRC logs</dfn>**
>
> [The IRC logs have been elided.]
>
> <b>Graphs</b>
>
> **<dfn>Faster latency statistics—what have satellites ever done for us?</dfn>**
>
> Empirically from this outage, satellites shave [value redacted] ms latency off many locations near core clusters, and up to [value redacted] ms off locations further from our backbone:
>
> [The explanation of the graphs has been elided.]
>
> **<dfn>Core vs. Edge serving load</dfn>**
>
> A nice illustration of the reconstruction effort. Being able to once again serve 50% of traffic from the edge took about 36 hours, and returning to the normal traffic balance took an additional 12 hours (see [Figure 10-1](#ref-core_vsdot_edge_qpsbreakdown) and [Figure 10-2](#ref-core_vsdot_edge_qpsbreakdown_left_parenth)).
>
> **<dfn>Peering strain from traffic shifts</dfn>**
>
> [Graph elided.]
>
> The graph shows packet loss aggregated by network region. There were a few short spikes during the event itself, but the majority of the loss occurred as various regions entered peak with little/no satellite coverage.
>
> **<dfn>Person vs. Machine, the GFE edition</dfn>**
>
> [Graph explanation of human vs. automated machine setup rates elided.]
>
> <a id="ref-core_vsdot_edge_qpsbreakdown"></a>
>
> ![Core vs. Edge QPS breakdown](assets/tsrw_1001.png)
>
> <em>Figure 10-1. Core vs. Edge QPS breakdown</em>
>
> <a id="ref-core_vsdot_edge_qpsbreakdown_left_parenth"></a>
>
> ![Core vs. Edge QPS breakdown (alternate representation)](assets/tsrw_1002.png)
>
> <em>Figure 10-2. Core vs. Edge QPS breakdown (alternate representation)</em>
-->

> <a id="ref-postmortem_all_satellite_machines-id00048"></a>
>
> **事后复盘：所有卫星机器被发送到 Diskerase**
>
> <strong>2014-8 月 11 日</strong>
>
> <table>
> <tbody>
> <tr>
> <td><strong>业主：</strong></td>
> <td>
> <p>事后复盘: maxone@, logantwo@</p>
> <p>数据中心自动化：SydneyThree@</p>
> <p>网络：迪伦福尔@</p>
> <p>服务器管理：finfive@</p>
> </td>
> </tr>
> <tr>
> <td><strong>共享：</strong></td>
> <td><a href="mailto:all_engineering_employees@google.com">all_engineering_employees@google.com</a></td>
> </tr>
> <tr>
> <td><strong>状态：</strong></td>
> <td>最后</td>
> </tr>
> <tr>
> <td><strong>事件日期：</strong></td>
> <td>星期一，2014 年 8 月 11 日，17:10 至 17:50 PST8PDT</td>
> </tr>
> <tr>
> <td><strong>发表：</strong></td>
> <td>星期五，2014 年 8 月 15 日</td>
> </tr>
> </tbody>
> </table>
>
> <b>执行摘要</b>
>
> <table class="border">
> <tbody>
> <tr>
> <td><strong>影响：</strong></td>
> <td>
> <p>前端查询已删除</p>
> <p>一些广告没有投放</p>
> <p>通常通过卫星提供的所有服务的延迟增加了将近两天</p>
> </td>
> </tr>
> <tr>
> <td><strong>根本原因：</strong></td>
> <td>自动调校中的一个错误导致所有卫星机器，而不仅仅是一台卫星机器，被送到 Diskerase。这导致所有卫星机器进入 DECOM 工作流，从而擦除它们的磁盘。结果是全球卫星前端中断。</td>
> </tr>
> </tbody>
> </table>
>
> <b>问题总结</b>
>
> <table class="border">
> <tbody>
> <tr>
> <td><strong>问题持续时间：</strong></td>
> <td>
> <p>主要中断时段为 8 月 11 日（星期一）17:10 至 17:50（PST8PDT）</p>
> <p>重建工作和残余疼痛通过周三，8 月 13 日，07:46 PST8PDT，然后事件被关闭。</p>
> </td>
> </tr>
> <tr>
> <td><strong>受影响的产品：</strong></td>
> <td>前端基础设施，特别是所有卫星位置。</td>
> </tr>
> <tr>
> <td><strong>受影响的产品百分比：</strong></td>
> <td>全局——所有流量通常来自卫星（通常占全球查询的 60%）。</td>
> </tr>
> <tr>
> <td><strong>用户影响：</strong></td>
> <td>
> <p>[值已编辑] 前端查询在 40 分钟内丢失（[值编辑] QPS 在该期间平均，[值编辑] 全球流量的百分比。</p>
> <p>通常通过卫星提供的所有服务的延迟增加将近两天。</p>
> </td>
> </tr>
> <tr>
> <td><strong>收入影响：</strong></td>
> <td>目前未知的确切收入影响。</td>
> </tr>
> <tr>
> <td><strong>检测：</strong></td>
> <td>黑匣子告警：流量团队对世界上的每颗卫星都进行了“卫星 <code>a12bcd34</code> 失败太多的 HTTP 请求”的发送值班告警。</td>
> </tr>
> <tr>
> <td><strong>决议：</strong></td>
> <td>我们把 Google 的全部前端流量转移到核心集群，迅速止住了这次中断的影响，代价是用户请求的延迟有所增加。</td>
> </tr>
> </tbody>
> </table>
>
> <b>背景（可选）</b>
>
> 如果你不熟悉前端流量服务和 Google 的低层服务自动化，请在继续之前阅读词汇表。
>
> <b>碰撞</b>
>
> 用户影响
>
> - [值 redacted] 前端查询在 [value redacted] 分钟内丢弃。[值编辑] QPS 期间平均，[值编辑] 全球流量的百分比。我们的监测表明一个更大的陨石坑；然而，数据不可靠，因为它停止了仍在服务的卫星的监控，认为它们被拒绝了。附录描述了上述数字是如何估计的。
> - 通常通过卫星提供的所有服务的延迟增加了近两天：
>
>   - [价值编辑] 核心集群附近国家的 MS RTT 峰值
>   - 高达+[价值编辑] 更严重地依赖卫星的地点（例如，澳大利亚、新西兰、印度）
>
> 收入影响
>
> 由于丢失的查询，有些广告没有投放。目前的确切收入影响尚不清楚：
>
> - 显示和视频：由于白天的波动，数据的误差线非常宽，但我们估计在 [价值编辑] % 和 [价值编辑] 中断的当天收入损失的百分比。
> - 搜索：[值编辑] % 到 [Value redacted] 17:00 至 18:00 之间的 % 损失，同样具有宽误差条。
>
> 团队影响
>
> - 流量团队花了大约 48 小时的时间在甲板上重建卫星。
> - NST 的中断/值班告警负荷高于正常值，因为它们需要流量工程师过载的对等链接。
> - 由于 GFE 中的缓存命中率降低，某些服务可能在其前端提供了更多的响应。
>
>   - 例如，请参阅此线程 [Link] 关于 [缓存相关服务]。
>   - [缓存相关的服务]在慢慢恢复之前看到他们的缓存命中率从[值编辑] %到[值编辑] % 时的缓存命中率下降。
>
> 事件文件
>
> [我们的事件跟踪文档的链接已被编辑。]
>
> <b>根本原因和触发</b>
>
> 流量管理服务器中长期存在的输入验证错误是由手动重新执行工作流以停用 `a12bcd34` 卫星触发的。该错误消除了对 DECOM 操作的机器约束，使所有卫星机器停用。
>
> 从那里，数据中心自动化执行了 DECOM 工作流程，在停止此操作之前擦除大多数卫星机器的硬盘。
>
> 流量管理服务器提供 `ReleaseSatelliteMachines` RPC。此处理程序使用三个 MDB API 调用启动卫星退役：
>
> - 查找与边缘节点关联的机架名称（例如，`a12bcd34` -> &lt;rack name>）。
> - 查找与机架相关的机器名称（&lt;rack> -> &lt;machine 1>、&lt;machine 2> 等）。
> - 将这些机器重新分配给 Diskerase，这会间接触发退役工作流。
>
> 由于 MDB API 的已知行为与缺少的安全检查相结合，此过程不是幂等的。如果先前已成功将卫星节点发送到 DECOM，则上面的步骤 2 返回一个空列表，在步骤 3 中将其解释为机器主机名上没有约束。
>
> 这种危险行为已经存在了一段时间，但被调用不安全操作的工作流隐藏了：调用 RPC 的工作流步骤被标记为“运行一次”，这意味着工作流引擎一旦成功就不会重新执行 RPC。
>
> 但是，“一次运行”语义不适用于工作流的多个实例。当集群调出团队手动启动 `a12bcd34` 的另一个工作流运行时，此操作触发了 `admin_server` 错误。
>
> <b>时间表/恢复工作</b>
>
> [我们的时间线日志的链接已被省略以供图书出版。在真正的事后复盘中，此信息将始终包含在内。]
>
> <b>经验教训</b>
>
> 进展顺利的事情
>
> - 将流量从边缘节点撤出。核心网络中的 GFE 在容量规划时就为这种情况预留了余量，生产骨干网也是如此（对等互连链路除外，详见下一节的服务中断清单）。正因为可以撤出边缘流量，流量团队才能毫无顾虑地迅速止血。
> - 卫星集群发生灾难性故障时自动止血。覆盖路由会自动将流量从故障卫星集群引回核心集群。卫星集群一旦检测到异常的频繁变动，也会主动排空自身流量。
> - 卫星 DECOM/DISKERASE 工作非常有效和快速，尽管是 [困惑的副手](http://bit.ly/2syHumz)。
> - 中断通过 OMG 触发了快速 imag 响应，该工具被证明对正在进行的事件跟踪很有用。跨团队的反应非常好，OMG 进一步帮助每个人保持交谈。
>
> 进展不顺利的事情
>
> 服务中断
>
> - 流量管理服务器对发送到 MDB 的命令缺乏适当的健全性检查。所有命令都应该是幂等的，或者至少在重复调用时失败安全。
> - MDB 没有反对所有权更改请求中缺少的主机名约束。
> - DECOM 工作流不会与其他数据源（例如，计划的机架式 DECOM）交叉检查 DECOM 请求。因此，没有反对将（许多）地理上多样化的机器丢弃的请求。
> - DECOM 工作流不受速率限制。一旦机器进入 DECOM，磁盘擦除和其他 DECOM 步骤就会以最大速度进行。
> - 卫星集群停止提供服务后，请求转由核心集群处理，出站流量随之转移到其他地点，导致 Google 与外部网络之间的部分对等互连链路过载。在卫星集群恢复之前，通往部分对等网络的链路出现了短暂拥塞，NST 也采取了相应的止血措施。
>
> 复苏
>
> - 卫星机器的重新安装速度缓慢且不可靠。重新安装使用 TFTP 传输数据，在高延迟链路末端传输到卫星时效果不佳。
> - AutoReplaceer 基础设施无法在中断时处理 GFE 的 [Value 已编辑] 的同时设置。匹配自动化设置的速度需要许多 SRE 并行工作的人工进行手动设置。以下因素导致自动化的初始缓慢：
>
>   - 过于严格的 SSH 超时阻止了在非常远程的卫星上可靠的自动更换器操作。
>   - 无论机器是否具有正确的版本，都执行了缓慢的内核升级过程。
>   - Autoreplace 中的并发回归阻止了每台工作机器运行两个以上的机器设置任务。
>   - 对自动更换器的行为的困惑浪费了时间和精力。
> - 当删除 23% 的目标时，监控配置 Delta 安全检查（25% 的变化）没有触发，但会在读取相同内容（剩余内容的 29%）时触发。这导致对卫星的重新启用监测延迟了 30 分钟。
> - “安装人员”的人员配备有限。因此，做出改变既困难又缓慢。
> - 使用超级用户的力量从盘式中抓取机器的力量留下了很多僵尸状态，导致持续的清理疼痛。
>
> 我们走运的地方
>
> - 核心集群中的 GFE 与卫星 GFE 的管理方式截然不同。结果，他们没有受到 DECOM 横冲直撞的影响。
> - 同样，YouTube 的 CDN 也独立运行，因此 YouTube 视频服务没有受到影响。如果它也出了故障，这次中断的影响会严重得多，持续时间也会长得多。
>
> <b>行动项</b>
>
> 由于这一事件的广泛性，我们将行动项分为五个主题：
>
> 1. 预防/风险教育
> 2. 应急响应
> 3. 监控/告警
> 4. 卫星/边缘配置
> 5. 清理/杂项
>
> <table class="border" id="ref-preventionsolidusrisk_education">
> <caption>表 10-1　预防/风险教育</caption>
> <thead>
> <tr>
> <th><strong>行动项</strong></th>
> <th><strong>类型</strong></th>
> <th><strong>优先</strong></th>
> <th><strong>所有者</strong></th>
> <th><strong>跟踪错误</strong></th>
> </tr>
> </thead>
> <tbody>
> <tr>
> <td>审核所有能够将实时服务器变成纸质的系统（即，不仅仅是修复和磁盘删除工作流程）。</td>
> <td>调查</td>
> <td>P1</td>
> <td>悉尼三号@</td>
> <td>BUG1234</td>
> </tr>
> <tr>
> <td>文件错误以跟踪错误输入拒绝对 bug1234 中确定的所有系统的实现。</td>
> <td>预防</td>
> <td>P1</td>
> <td>悉尼三号@</td>
> <td>BUG1235</td>
> </tr>
> <tr>
> <td>禁止任何单一操作影响跨越命名空间/类边界的服务器。</td>
> <td>止血</td>
> <td>P1</td>
> <td>maxone@</td>
> <td>BUG1236</td>
> </tr>
> <tr>
> <td>流量管理服务器需要安全检查以不对超过 [Value redacted] 的节点数进行操作。</td>
> <td>止血</td>
> <td>P1</td>
> <td>迪伦福尔@</td>
> <td>BUG1237</td>
> </tr>
> <tr>
> <td>流量管理服务器应询问 &lt;安全检查服务&gt; 批准破坏性工作。</td>
> <td>预防</td>
> <td>P0</td>
> <td>logantwo@</td>
> <td>BUG1238</td>
> </tr>
> <tr>
> <td>MDB 应拒绝不为预期存在的约束提供值的操作。</td>
> <td>预防</td>
> <td>P0</td>
> <td>卢塞文@</td>
> <td>BUG1239</td>
> </tr>
> </tbody>
> </table>
>
> <table class="border" id="ref-emergency_response">
> <caption>表 10-2　应急响应</caption>
> <thead>
> <tr>
> <th><strong>行动项</strong></th>
> <th><strong>类型</strong></th>
> <th><strong>优先</strong></th>
> <th><strong>所有者</strong></th>
> <th><strong>跟踪错误</strong></th>
> </tr>
> </thead>
> <tbody>
> <tr>
> <td>确保从内核提供服务不会使出口网络链接过载。</td>
> <td>修理</td>
> <td>P2</td>
> <td>莱利西克斯@</td>
> <td>BUG1240</td>
> </tr>
> <tr>
> <td>确保在 [我们的紧急停止文档的链接已被编辑] 和 [链接到我们的升级联系值班告警的链接已被编辑] 下，注意 DECOM 工作流程问题。</td>
> <td>止血</td>
> <td>P2</td>
> <td>logantwo@</td>
> <td>BUG1241</td>
> </tr>
> <tr>
> <td>添加大红色按钮<sup><a href="#ref-ch10fn1" id="ref-ch10fn1-marker">a</a></sup> 禁用 DECOM 工作流的方法。</td>
> <td>止血</td>
> <td>P0</td>
> <td>maxone@</td>
> <td>BUG1242</td>
> </tr>
> </tbody>
> <tbody><tr><td colspan="5"><p id="ref-ch10fn1"><sup><a href="#ref-ch10fn1-marker">a</a></sup> 在灾难性的情况下使用关断开关（例如，紧急关机按钮）以避免进一步损坏的通用术语。</p></td></tr></tbody></table>
>
> <table class="border" id="ref-monitoringsolidusalerting">
> <caption>表 10-3　监控/告警</caption>
> <thead>
> <tr>
> <th><strong>行动项</strong></th>
> <th><strong>类型</strong></th>
> <th><strong>优先</strong></th>
> <th><strong>所有者</strong></th>
> <th><strong>跟踪错误</strong></th>
> </tr>
> </thead>
> <tbody>
> <tr>
> <td>监控目标安全检查不应允许你推动无法回滚的更改。</td>
> <td>止血</td>
> <td>P2</td>
> <td>迪伦福尔@</td>
> <td>BUG1243</td>
> </tr>
> <tr>
> <td>当超过 [Value redacted] % 的机器已从我们身边被带走时，添加告警。机器取自 16:38 的卫星，而世界仅在 17:10 左右开始呼叫。</td>
> <td>检测</td>
> <td>P1</td>
> <td>莱利西克斯@</td>
> <td>BUG1244</td>
> </tr>
> </tbody>
> </table>
>
> <table class="border" id="ref-satellitesolidusedge_provisioning">
> <caption>表 10-4　卫星/边缘配置</caption>
> <thead>
> <tr>
> <th><strong>行动项</strong></th>
> <th><strong>类型</strong></th>
> <th><strong>优先</strong></th>
> <th><strong>所有者</strong></th>
> <th><strong>跟踪错误</strong></th>
> </tr>
> </thead>
> <tbody>
> <tr>
> <td>使用 IPXE 使用 HTTPS 使重新安装更可靠/更快。</td>
> <td>止血</td>
> <td>P2</td>
> <td>迪伦福尔@</td>
> <td>BUG1245</td>
> </tr>
> </tbody>
> </table>
>
> <table class="border" id="ref-cleanupsolidusmiscellaneous">
> <caption>表 10-5　清理/杂项</caption>
> <thead>
> <tr>
> <th><strong>行动项</strong></th>
> <th><strong>类型</strong></th>
> <th><strong>优先</strong></th>
> <th><strong>所有者</strong></th>
> <th><strong>跟踪错误</strong></th>
> </tr>
> </thead>
> <tbody>
> <tr>
> <td>在我们的工具中查看与 MDB 相关的代码，并将 Admin Server 备份用于 Unwedge turnups/turndowns。</td>
> <td>修理</td>
> <td>P2</td>
> <td>莱利西克斯@</td>
> <td>BUG1246</td>
> </tr>
> <tr>
> <td>
> <p>安排污垢测试：</p>
> <ul>
> <li>
> <p>带盘磨损后带回卫星。</p>
> </li>
> <li>
> <p>对 YouTube CDN 做同样的事情。</p>
> </li>
> </ul>
> </td>
> <td>止血</td>
> <td>P2</td>
> <td>卢塞文@</td>
> <td>BUG1247</td>
> </tr>
> </tbody>
> </table>
>
> <b>词汇表</b>
>
> **<dfn>管理服务器</dfn>**
>
> RPC 服务器，使自动化能够为前端服务基础设施执行特权操作。<a id="ref-idm140087955598800"></a> 自动化服务器最明显地参与了 PCR 和集群调频/调低的实施。
>
> **<dfn>自动更换器</dfn>**
>
> 将非 Borgified 服务器从机器移动到机器的系统。它用于在面对机器故障时保持服务运行，还用于支持叉车和科罗拉重配置。
>
> **<dfn>Borg</dfn>**
>
> 一个集群管理系统，旨在大规模管理任务和机器资源。Borg 拥有 Borg 单元中的所有机器，并将任务分配给具有可用资源的机器。
>
> **<dfn>解密</dfn>**
>
> <em>退役的缩写</em>。设备的破损是与许多运维团队相关的过程。
>
> **<dfn>磁盘酶</dfn>**
>
> 在生产硬盘离开 Google 数据中心之前，安全地擦除生产硬盘的流程（以及相关的硬件/软件系统）。Diskerase 是 DECOM 工作流中的一个步骤。
>
> **<dfn>GFE（Google 前端）</dfn>**
>
> 外部世界连接到（几乎）所有 Google 服务的服务器。
>
> **<dfn>IMAG（Google 事件管理）</dfn>**
>
> 一个程序，建立一种标准、一致的方式来处理所有类型的事件——从系统中断到自然灾害——并组织有效的应对。
>
> **<dfn>MDB（机器数据库）</dfn>**
>
> 存储有关 Google 机器库存状态的各种信息的系统。
>
> **<dfn>OMG（Google 中断管理）</dfn>**
>
> 事件管理仪表盘/工具，作为跟踪和管理 Google 中所有正在进行的事件的中心位置。
>
> **<dfn>卫星</dfn>**
>
> 小型、廉价的机器机架，仅服务于来自 Google 网络边缘的非视频、前端流量。几乎没有传统的生产集群基础设施可用于卫星。卫星与服务于 Google 网络边缘的 YouTube 视频内容的 CDN 以及更广泛的互联网上的其他地方不同。YouTube CDN 不受此事件的影响。
>
> <b>附录</b>
>
> **<dfn>为什么 `ReleaseSatelliteMachines` 不是幂等的？</dfn>**
>
> [对这个问题的回答已被省略。]
>
> **<dfn>管理服务器将所有卫星分配给 Diskerase 团队后发生了什么？</dfn>**
>
> [对这个问题的回答已被省略。]
>
> **<dfn>服务中断期间，实际损失了多少 [QPS](http://bit.ly/2JksYtc)？</dfn>**
>
> [对这个问题的回答已被省略。]
>
> **<dfn>IRC 日志</dfn>**
>
> [IRC 日志已被省略。]
>
> <b>图表</b>
>
> **<dfn>更快的延迟统计——卫星曾经为我们做了什么？</dfn>**
>
> 根据这次中断，卫星将 [值编辑] MS 延迟关闭核心集群附近的许多位置，以及高达 [值编辑] 关闭位置的 MS 关闭位置离我们的骨干：
>
> [图表的解释已被省略。]
>
> **<dfn>核心与边缘服务负载</dfn>**
>
> 重建工作的一个很好的例证。能够再次为来自边缘的 50% 的流量提供服务大约需要 36 小时，恢复到正常的流量平衡需要额外的 12 小时（参见 [图 10-1](#ref-core_vsdot_edge_qpsbreakdown) 和 [图 10-2](#ref-core_vsdot_edge_qpsbreakdown_left_parenth)）。
>
> **<dfn>来自流量变化的对等压力</dfn>**
>
> [图省略。]
>
> 该图显示了按网络区域聚合的数据包丢失。事件本身期间有一些短峰值，但大部分损失发生在各个区域进入峰值时很少/没有卫星覆盖。
>
> **<dfn>人与机器，GFE 版</dfn>**
>
> [省略了人类与自动化机器设置率的图表说明。]
>
> <a id="ref-core_vsdot_edge_qpsbreakdown"></a>
>
> ![核心与边缘 QPS 分解](assets/tsrw_1001.png)
>
> <em>图 10-1　核心与边缘 QPS 分解</em>
>
> <a id="ref-core_vsdot_edge_qpsbreakdown_left_parenth"></a>
>
> ![核心与边缘 QPS 击穿（交替表示）](assets/tsrw_1002.png)
>
> <em>图 10-2　核心与边缘 QPS 击穿（交替表示）</em>

<!-- English original
<a id="ref-why_is_this_postmortem_betterquestion_mar"></a>
-->

<a id="ref-why_is_this_postmortem_betterquestion_mar"></a>

<!-- English original
<a id="sec-13"></a>
-->

<a id="sec-13"></a>

<!-- English original
### Why Is This Postmortem Better?
-->

### 这份复盘报告好在哪里？

<!-- English original
This postmortem<a id="ref-idm140087955562544"></a> exemplifies several good<a id="ref-idm140087955560400"></a> writing practices.
-->

这个事后复盘<a id="ref-idm140087955562544"></a> 体现了几个好的<a id="ref-idm140087955560400"></a> 写作实践。

<!-- English original
<a id="ref-clarity"></a>
-->

<a id="ref-clarity"></a>

<!-- English original
<a id="sec-14"></a>
-->

<a id="sec-14"></a>

<!-- English original
#### Clarity
-->

#### 表述清晰

<!-- English original
The postmortem is well organized and <a id="ref-idm140087955556832"></a>explains key terms in sufficient detail. For example:
-->

事后复盘组织良好，<a id="ref-idm140087955556832"></a> 详细解释了关键术语。例如：

<!-- English original
**Glossary**
-->

**词汇表**

<!-- English original
A well-written glossary makes the postmortem accessible and comprehensible to a broad audience.<a id="ref-idm140087955552224"></a>
-->

一个写得很好的词汇表使事后复盘易于广泛的受众理解和理解。<a id="ref-idm140087955552224"></a>

<!-- English original
**Action items**
-->

**行动项**

<!-- English original
This was a large incident with many action items. Grouping action items by theme makes <a id="ref-idm140087955550048"></a>it easier to assign owners and priorities.
-->

这是一个有许多行动项的大事件。按主题对操作项目进行分组使 <a id="ref-idm140087955550048"></a> 更容易分配所有者和优先级。

<!-- English original
**Quantifiable metrics**
-->

**可量化的指标**

<!-- English original
The postmortem presents useful data on the incident, such as cache hit ratios, traffic levels, and duration of the impact.<a id="ref-idm140087955548448"></a> Relevant sections of the data are presented with links back to the original sources. This data transparency removes ambiguity and provides context for the reader.
-->

事后复盘提供有关事件的有用数据，例如缓存命中率、流量水平和影响持续时间。<a id="ref-idm140087955548448"></a> 数据的相关部分提供了返回原始来源的链接。这种数据透明度消除了歧义并为读者提供了上下文。

<!-- English original
<a id="ref-concrete_action_items"></a>
-->

<a id="ref-concrete_action_items"></a>

<!-- English original
<a id="sec-15"></a>
-->

<a id="sec-15"></a>

<!-- English original
#### Concrete action items
-->

#### 行动项具体

<!-- English original
A postmortem with no action items is ineffective. <a id="ref-idm140087955543584"></a>These action items have a few notable characteristics:
-->

没有动作项目的事后复盘是无效的。<a id="ref-idm140087955543584"></a>这些动作项目有几个显着的特点：

<!-- English original
**Ownership**
-->

**所有权**

<!-- English original
All action items have both an owner <a id="ref-idm140087955540352"></a>and a tracking number.
-->

所有操作项都具有所有者 <a id="ref-idm140087955540352"></a> 和跟踪号。

<!-- English original
**Prioritization**
-->

**优先级**

<!-- English original
All action items are assigned a priority level.
-->

所有操作项目都分配了一个优先级。

<!-- English original
**Measurability**
-->

**可测量性**

<!-- English original
The action items have a <a id="ref-idm140087955536048"></a>verifiable end state (e.g., “Add an alert when more than X% of our machines have been taken away from us”).
-->

动作项具有 <a id="ref-idm140087955536048"></a> 可验证的终止状态（例如，“当我们的机器的 x% 以上被带走时添加告警”）。

<!-- English original
**Preventative action**
-->

**预防措施**

<!-- English original
Each action item “theme” has Prevent/Mitigate action items that help avoid outage <a id="ref-idm140087955532096"></a>recurrence (for example, “Disallow any single operation from affecting servers spanning namespace/class boundaries”).
-->

每个行动项“主题”都包含预防或止血措施，有助于避免服务中断<a id="ref-idm140087955532096"></a>再次发生。例如，“禁止任何单次操作同时影响跨越命名空间或类别边界的多台服务器”。

<!-- English original
<a id="ref-blamelessness"></a>
-->

<a id="ref-blamelessness"></a>

<!-- English original
<a id="sec-16"></a>
-->

<a id="sec-16"></a>

<!-- English original
#### Blamelessness
-->

#### 不指责任何人

<!-- English original
The authors focused on the gaps in system design that permitted undesirable failure modes.<a id="ref-idm140087955528272"></a> For example:
-->

作者专注于允许不良故障模式的系统设计中的差距。<a id="ref-idm140087955528272"></a> 例如：

<!-- English original
**Things that went poorly**
-->

**进展不顺利的事情**

<!-- English original
No individual or team is blamed for the incident.
-->

没有个人或团队会为这一事件负责。

<!-- English original
**Root cause and trigger**
-->

**根本原因和触发**

<!-- English original
Focuses on “what” went wrong, not “who” caused the incident.<a id="ref-idm140087955524032"></a>
-->

专注于“什么”出了问题，而不是“谁”造成了这一事件。<a id="ref-idm140087955524032"></a>

<!-- English original
**Action items**
-->

**行动项**

<!-- English original
Are aimed at improving <a id="ref-idm140087955522736"></a>the system instead of improving people.
-->

旨在改进<a id="ref-idm140087955522736"></a>系统而不是改善人。

<!-- English original
<a id="ref-depth"></a>
-->

<a id="ref-depth"></a>

<!-- English original
<a id="sec-17"></a>
-->

<a id="sec-17"></a>

<!-- English original
#### Depth
-->

#### 分析深入

<!-- English original
Rather than only investigating the proximate<a id="ref-idm140087955517952"></a> area of the system failure, the postmortem explores the impact and system flaws across multiple teams. Specifically:
-->

事后复盘不仅调查系统故障的近似<a id="ref-idm140087955517952"></a> 区域，而是探索了多个团队的影响和系统缺陷。具体：

<!-- English original
**Impact**
-->

**碰撞**

<!-- English original
This section contains lots of details from various perspectives, making it balanced and objective.
-->

本节从不同的角度包含许多细节，使其平衡和客观。

<!-- English original
**Root cause and trigger**
-->

**根本原因和触发**

<!-- English original
This section performs a deep dive on the incident and arrives at a root cause and trigger.
-->

本节对事件进行深入探讨，并得出根本原因和触发因素。

<!-- English original
**Data-driven conclusions**
-->

**数据驱动的结论**

<!-- English original
All of the conclusions presented are based on facts and data. Any data used to arrive at a conclusion is linked from the document.
-->

所有的结论都是基于事实和数据。用于得出结论的任何数据都从文档中链接。

<!-- English original
**Additional resources**
-->

**附加资源**

<!-- English original
These present further useful information in the form of graphs. Graphs are explained to give context to readers who aren’t familiar with the system.
-->

这些以图表的形式呈现了进一步的有用信息。解释图表是为不熟悉该系统的读者提供上下文。

<!-- English original
<a id="ref-promptness"></a>
-->

<a id="ref-promptness"></a>

<!-- English original
<a id="sec-18"></a>
-->

<a id="sec-18"></a>

<!-- English original
#### Promptness
-->

#### 及时发布

<!-- English original
The postmortem was written and circulated less than a week after the incident was closed. <a id="ref-idm140087955507312"></a>A prompt postmortem tends to be more accurate because information is fresh in the contributors’ minds. The people who were affected by the outage are waiting for an explanation and some demonstration that you have things under control. The longer you wait, the more they will fill the gap with the products of their imagination. That seldom works in your favor!
-->

事件结束后不到一周，团队就写好并传阅了复盘报告。<a id="ref-idm140087955507312"></a>及时复盘往往更准确，因为参与者对事情的经过还记忆犹新。受到服务中断影响的人都在等一个解释，也希望看到你们已经控制住局面。拖得越久，他们就越容易靠猜测填补信息空白。这对你们很少有好处！

<!-- English original
<a id="ref-conciseness"></a>
-->

<a id="ref-conciseness"></a>

<!-- English original
<a id="sec-19"></a>
-->

<a id="sec-19"></a>

<!-- English original
#### Conciseness
-->

#### 内容简明

<!-- English original
The incident was a global one, impacting multiple systems. <a id="ref-idm140087955506592"></a>As a result, the postmortem recorded and subsequently parsed a lot of data. Lengthy data sources, such as chat transcripts and system logs, were abstracted, with the unedited versions linked from the main document. Overall, the postmortem strikes a balance between verbosity and readability.
-->

该事件是全球性事件，影响多个系统。<a id="ref-idm140087955506592"></a>结果，事后复盘记录并随后解析了大量数据。抽象了冗长的数据源，例如聊天记录和系统日志，其中未经编辑的版本链接了主文档。总体而言，事后复盘在详细性和可读性之间取得了平衡。

<!-- English original
<a id="ref-organizational_incentives"></a>
-->

<a id="ref-organizational_incentives"></a>

<!-- English original
<a id="sec-20"></a>
-->

<a id="sec-20"></a>

<!-- English original
## Organizational Incentives
-->

## 组织激励措施

<!-- English original
Ideally, senior leadership should support and encourage effective postmortems. <a id="ref-ix_pmrtorg"></a>This section describes how an organization can incentivize a healthy postmortem culture. We highlight warning signs that the culture is failing and offer some solutions. We also provide tools and templates to streamline and automate the postmortem process.
-->

理想情况下，高级领导应支持和鼓励有效的事后复盘。<a id="ref-ix_pmrtorg"></a>本节描述了一个组织如何激励健康的事后复盘文化。我们强调文化正在失败的警告信号，并提供了一些解决方案。我们还提供工具和模板来简化和自动化事后复盘流程。

<!-- English original
<a id="ref-model_and_enforce_blameless_behavior"></a>
-->

<a id="ref-model_and_enforce_blameless_behavior"></a>

<!-- English original
<a id="sec-21"></a>
-->

<a id="sec-21"></a>

<!-- English original
### Model and Enforce Blameless Behavior
-->

### 以身作则，落实不指责的原则

<!-- English original
To properly support postmortem culture, engineering leaders should consistently exemplify blameless <a id="ref-idm140087955496704"></a>behavior <a id="ref-idm140087955497232"></a>and encourage blamelessness in every aspect of postmortem discussion. You can use a few concrete strategies to enforce blameless behavior in an organization.
-->

为了正确支持事后复盘文化，工程领导者应始终如一地举例说明不指责的 <a id="ref-idm140087955496704"></a> 行为 <a id="ref-idm140087955497232"></a>，并在事后复盘讨论的各个方面鼓励不指责任何人。你可以使用一些具体的策略在组织中实施不指责的行为。

<!-- English original
<a id="ref-use_blameless_language"></a>
-->

<a id="ref-use_blameless_language"></a>

<!-- English original
<a id="sec-22"></a>
-->

<a id="sec-22"></a>

<!-- English original
#### Use blameless language
-->

#### 措辞避免指责

<!-- English original
Blameful language stifles collaboration between teams. <a id="ref-idm140087955492112"></a>Consider the following scenario:
-->

责备的语言扼杀了团队之间的协作。<a id="ref-idm140087955492112"></a>考虑以下场景：

<!-- English original
> Sandy missed a service Foo training and wasn’t sure how to run a particular update command. The delay ultimately prolonged an outage.
>
> SRE Jesse [to Sandy’s manager]: “You’re the manager; why aren’t you making sure that everyone finishes the training?”
-->

> Sandy 错过了服务 foo 培训，不确定如何运行特定的更新命令。延迟最终延长了中断。
>
> SRE Jesse [致 Sandy 的经理]：“你是经理；你为什么不确保每个人都完成培训？”

<!-- English original
The exchange includes a leading question that will instantly put the recipient on the defensive. A more balanced response would be:
-->

交易所包括一个领先的问题，将立即使接收者处于防御状态。一个更平衡的反应是：

<!-- English original
> SRE Jesse [to Sandy’s manager]: “Reading the postmortem, I see that the on-caller missed an important training that would have allowed them to resolve the outage more quickly. Maybe team members should be required to complete this training before joining the on-call rotation? Or we could remind them that if they get stuck to please quickly escalate. After all, escalation is not a sin—especially if it helps lower customer pain! Long term, we shouldn’t really rely so much on training, as it’s easy to forget in the heat of the moment.”
-->

> SRE Jesse [对 Sandy 的经理说]：“读完复盘报告，我发现值班人员错过了一次重要培训。参加过这次培训的话，或许就能更快地恢复服务。我们是不是可以要求团队成员先完成培训再加入轮值？也可以提醒大家，遇到困难时要尽快升级处理。毕竟，升级处理没什么错，尤其是在能减轻客户痛苦的情况下！从长远看，我们也不该过于依赖培训，因为人在紧急关头很容易把学过的东西忘在脑后。”

<!-- English original
<a id="ref-include_all_incident_participants_in_post"></a>
-->

<a id="ref-include_all_incident_participants_in_post"></a>

<!-- English original
<a id="sec-23"></a>
-->

<a id="sec-23"></a>

<!-- English original
#### Include all incident participants in postmortem authoring
-->

#### 让所有参与事件处理的人共同撰写复盘报告

<!-- English original
It can be easy to overlook key<a id="ref-idm140087955486224"></a> contributing factors to an outage when the postmortem is written in isolation or by a single team.
-->

当事后复盘单独编写或由单个团队编写时，很容易忽略关键因素<a id="ref-idm140087955486224"></a> 导致中断的因素。

<!-- English original
<a id="ref-gather_feedback"></a>
-->

<a id="ref-gather_feedback"></a>

<!-- English original
<a id="sec-24"></a>
-->

<a id="sec-24"></a>

<!-- English original
#### Gather feedback
-->

#### 收集反馈

<!-- English original
A clear review process and communication plan for postmortems can help prevent blameful language and perspectives from propagating within an organization. For a suggested structured review process, see the section [“Postmortem checklist”](#ref-postmortem_checklist).
-->

事后复盘的清晰审查流程和沟通计划有助于防止责备语言和观点在组织内传播。有关建议的结构化审查流程，请参阅 [“事后复盘清单”](#ref-postmortem_checklist) 部分。

<!-- English original
<a id="ref-reward_postmortem_outcomes"></a>
-->

<a id="ref-reward_postmortem_outcomes"></a>

<!-- English original
<a id="sec-25"></a>
-->

<a id="sec-25"></a>

<!-- English original
### Reward Postmortem Outcomes
-->

### 奖励复盘带来的成果

<!-- English original
When well written,<a id="ref-idm140087955481776"></a> acted upon, and widely shared, postmortems are an effective vehicle for driving positive organizational change and preventing repeat outages. Consider the following strategies to incentivize postmortem culture.
-->

当写得很好时，<a id="ref-idm140087955481776"></a> 采取了行动并广泛分享，事后复盘是推动积极的组织变革和防止重复中断的有效工具。考虑以下策略来激励事后复盘文化。

<!-- English original
<a id="ref-reward_action_item_closeout"></a>
-->

<a id="ref-reward_action_item_closeout"></a>

<!-- English original
<a id="sec-26"></a>
-->

<a id="sec-26"></a>

<!-- English original
#### Reward action item closeout
-->

#### 奖励落实行动项的团队和个人

<!-- English original
If you reward engineers for writing postmortems, but not <a id="ref-idm140087955474560"></a>for closing the associated action items, you risk an unvirtuous cycle of unclosed postmortems. Ensure that incentives are balanced between writing the postmortem and successfully implementing its action plan.
-->

如果你奖励编写事后复盘的工程师，但不是 <a id="ref-idm140087955474560"></a> 关闭相关操作项目，你将面临未关闭事后复盘的不良循环。确保在编写事后复盘和成功实施其行动计划之间平衡激励措施。

<!-- English original
<a id="ref-reward_positive_organizational_change"></a>
-->

<a id="ref-reward_positive_organizational_change"></a>

<!-- English original
<a id="sec-27"></a>
-->

<a id="sec-27"></a>

<!-- English original
#### Reward positive organizational change
-->

#### 奖励组织层面的积极变化

<!-- English original
You can incentivize widespread implementation of postmortem lessons by presenting postmortems as an opportunity<a id="ref-idm140087955472000"></a> to expand impact across an organization. Reward this level of impact with peer bonuses, positive performance reviews, promotion, and the like.
-->

你可以通过将事后复盘作为机会 <a id="ref-idm140087955472000"></a> 来扩大对整个组织的影响力来激励事后复盘课程的广泛实施。通过同行奖金、积极的绩效评估、促销活动等奖励这种水平的影响力。

<!-- English original
<a id="ref-highlight_improved_reliability"></a>
-->

<a id="ref-highlight_improved_reliability"></a>

<!-- English original
<a id="sec-28"></a>
-->

<a id="sec-28"></a>

<!-- English original
#### Highlight improved reliability
-->

#### 突出可靠性的改善

<!-- English original
Over time, an effective postmortem culture leads to fewer outages and more reliable systems.<a id="ref-idm140087955466272"></a> As a result, teams can focus on feature velocity instead of infrastructure patching. It’s intrinsically motivating to highlight these improvements in reports, presentations, and performance reviews.
-->

随着时间的推移，有效的事后复盘培养导致更少的中断和更可靠的系统。<a id="ref-idm140087955466272"></a> 因此，团队可以专注于特征速度而不是基础设施修补。强调报告、演示和绩效评估中的这些改进本质上是有动力的。

<!-- English original
<a id="ref-hold_up_postmortem_owners_as_leaders"></a>
-->

<a id="ref-hold_up_postmortem_owners_as_leaders"></a>

<!-- English original
<a id="sec-29"></a>
-->

<a id="sec-29"></a>

<!-- English original
#### Hold up postmortem owners as leaders
-->

#### 让复盘负责人发挥带头作用

<!-- English original
Celebrating postmortems through emails or meetings, or by giving the authors an opportunity to present lessons<a id="ref-idm140087955465152"></a> learned to an audience, can appeal to individuals that appreciate public accolades. Setting up the owner as an “expert” on a type of failure and its avoidance can be rewarding for many engineers who seek peer acknowledgment. For example, you might hear someone say, “Talk to Sara, she’s an expert now. She just coauthored a postmortem where she figured out how to fix that gap!”
-->

通过电子邮件或会议庆祝事后复盘，或让作者有机会向观众展示经验教训<a id="ref-idm140087955465152"></a>，可以吸引欣赏公众赞誉的个人。对于许多寻求同行承认的工程师来说，将所有者设置为“专家”作为一种故障及其回避可能是有益的。例如，你可能会听到有人说：“和 Sara 谈谈，她现在是专家。她只是合着了一个事后复盘，在那里她想出了如何解决这个差距！”

<!-- English original
<a id="ref-gamification"></a>
-->

<a id="ref-gamification"></a>

<!-- English original
<a id="sec-30"></a>
-->

<a id="sec-30"></a>

<!-- English original
#### Gamification
-->

#### 游戏化

<!-- English original
Some individuals are incentivized by a sense of accomplishment and progress toward a larger goal, such as fixing system weaknesses and increasing reliability. For these individuals, a scoreboard or burndown of postmortem action items can be an incentive. <a id="ref-idm140087955456368"></a>At Google, we hold “FixIt” weeks twice a year. SREs who close the most postmortem action items receive small tokens of appreciation and (of course) bragging rights. [Figure 10-3](#ref-postmortem_leaderboard) shows an example of a postmortem leaderboard.
-->

一些人被一种成就感和朝着更大目标的进步所激励，例如修复系统弱点和提高可靠性。对于这些人来说，事后复盘行动项的记分牌或被烧毁可能是一种激励。<a id="ref-idm140087955456368"></a>在 Google，我们每年举办两次“Fixit”周。关闭最多事后复盘行动项的 SRE 会获得小的欣赏和（当然）吹嘘的权利。[图 10-3](#ref-postmortem_leaderboard) 显示了事后复盘排行榜的示例。

<!-- English original
<a id="ref-postmortem_leaderboard"></a>
-->

<a id="ref-postmortem_leaderboard"></a>

<!-- English original
![Postmortem leaderboard](assets/tsrw_1003.png)
-->

![事后复盘排行榜](assets/tsrw_1003.png)

<!-- English original
<em>Figure 10-3. Postmortem leaderboard</em>
-->

<em>图 10-3　事后复盘排行榜</em>

<!-- English original
<a id="ref-share_postmortems_openly"></a>
-->

<a id="ref-share_postmortems_openly"></a>

<!-- English original
<a id="sec-31"></a>
-->

<a id="sec-31"></a>

<!-- English original
### Share Postmortems Openly
-->

### 公开分享复盘报告

<!-- English original
In order to maintain a healthy postmortem culture within an organization, it’s important to share postmortems as widely as possible. <a id="ref-idm140087955454000"></a><a id="ref-idm140087955452640"></a>Implementing even one of the following tactics can help.
-->

为了在组织内保持健康的事后复盘文化，重要的是尽可能广泛地分享事后复盘。<a id="ref-idm140087955454000"></a><a id="ref-idm140087955452640"></a>即使是以下一种策略也能提供帮助。

<!-- English original
<a id="ref-share_announcements_across_the_organizati"></a>
-->

<a id="ref-share_announcements_across_the_organizati"></a>

<!-- English original
<a id="sec-32"></a>
-->

<a id="sec-32"></a>

<!-- English original
#### Share announcements across the organization
-->

#### 在组织内发布通告

<!-- English original
Announce the availability of the postmortem draft on your internal communication channels, email, Slack, and the like. If you have a regular company all-hands, make it a practice to share a recent postmortem of interest.
-->

在你的内部沟通渠道、电子邮件、Slack 等上宣布事后复盘草稿的可用性。如果你有一家普通公司全体员工，请将最近的事后复盘分享为一种做法。

<!-- English original
<a id="ref-conduct_cross_team_reviews"></a>
-->

<a id="ref-conduct_cross_team_reviews"></a>

<!-- English original
<a id="sec-33"></a>
-->

<a id="sec-33"></a>

<!-- English original
#### Conduct cross-team reviews
-->

#### 开展跨团队评审

<!-- English original
Conduct cross-team reviews of postmortems.<a id="ref-idm140087955445984"></a> In these reviews, a team walks though their incident while other teams ask questions and learn vicariously. At Google, several offices have informal Postmortem Reading Clubs that are open to all employees.
-->

对事后复盘进行跨团队审查。<a id="ref-idm140087955445984"></a> 在这些评论中，一个团队在他们的事件中行走，而其他团队则提出问题并替代学习。在 Google，有几个办公室有对所有员工开放的非正式事后复盘阅读俱乐部。

<!-- English original
In addition, a cross-functional group of developers, SREs, and organizational leaders reviews the overall postmortem process. These folks meet monthly to review the effectiveness of the postmortem process and template.
-->

此外，一个由开发人员、SRE 和组织领导者组成的跨职能团队审查整个事后复盘流程。这些人每月会面以审查事后复盘流程和模板的有效性。

<!-- English original
<a id="ref-hold_training_exercises"></a>
-->

<a id="ref-hold_training_exercises"></a>

<!-- English original
<a id="sec-34"></a>
-->

<a id="sec-34"></a>

<!-- English original
#### Hold training exercises
-->

#### 开展培训演练

<!-- English original
Use the [Wheel of Misfortune](http://bit.ly/2JiOazR) when training new engineers: a cast of engineers reenacts a previous postmortem, assuming roles laid out in the postmortem.<a id="ref-idm140087955440320"></a> The original Incident Commander attends to help make the experience as “real” as possible.
-->

在培训新工程师时使用 [不幸之轮](http://bit.ly/2JiOazR)：一群工程师重新制定以前的事后复盘，担任事后复盘中规定的角色。<a id="ref-idm140087955440320"></a> 最初的事件指挥官出席，以帮助使体验尽可能“真实”。

<!-- English original
<a id="ref-report_incidents_and_outages_weekly"></a>
-->

<a id="ref-report_incidents_and_outages_weekly"></a>

<!-- English original
<a id="sec-35"></a>
-->

<a id="sec-35"></a>

<!-- English original
#### Report incidents and outages weekly
-->

#### 每周通报事件和服务中断情况

<!-- English original
Create a weekly outage report containing the incidents and outages from the past seven days.<a id="ref-idm140087955436272"></a><a id="ref-idm140087955437408"></a> Share the report with as wide an audience as possible. From the weekly outages, compile and share a periodic greatest hits report.
-->

编写服务中断周报，汇总过去七天的事件和服务中断情况。<a id="ref-idm140087955436272"></a><a id="ref-idm140087955437408"></a>尽量让更多人读到周报。定期从周报中选出典型案例，汇编成册并分享给大家。

<!-- English original
<a id="ref-respond_to_postmortem_culture_failures"></a>
-->

<a id="ref-respond_to_postmortem_culture_failures"></a>

<!-- English original
<a id="sec-36"></a>
-->

<a id="sec-36"></a>

<!-- English original
### Respond to Postmortem Culture Failures
-->

### 应对复盘文化中的问题

<!-- English original
The breakdown of postmortem<a id="ref-idm140087955432528"></a> culture may not always be obvious. <a id="ref-idm140087955430896"></a>The following are some common failure patterns <a id="ref-idm140087955428512"></a>and recommended solutions.
-->

事后复盘<a id="ref-idm140087955432528"></a> 文化的分解可能并不总是显而易见的。<a id="ref-idm140087955430896"></a>以下是一些常见的故障模式<a id="ref-idm140087955428512"></a>和推荐的解决方案。

<!-- English original
<a id="ref-avoiding_association"></a>
-->

<a id="ref-avoiding_association"></a>

<!-- English original
<a id="sec-37"></a>
-->

<a id="sec-37"></a>

<!-- English original
#### Avoiding association
-->

#### 回避与事件的关联

<!-- English original
Disengaging from the postmortem process is a sign that postmortem culture at an organization is failing. For example, suppose SRE Director Parker overhears the following conversation:
-->

脱离事后复盘流程表明组织中的事后复盘文化正在失败。例如，假设 SRE 主管 Parker 无意中听到以下对话：

<!-- English original
> SWE Sam: Wow, did you hear about that huge blow-up?
>
> SWE Riley: Yeah, it was terrible. They’ll have to write a postmortem now.
>
> SWE Sam: Oh no! I’m so glad I’m not involved with that.
>
> SWE Riley: Yeah, I really wouldn’t want to be in the meeting where that one is discussed.
-->

> Swe Sam：哇，你听说过那个巨大的爆炸吗？
>
> Swe Riley：是的，这太可怕了。他们现在必须写一个事后复盘。
>
> 斯威山姆：哦不！我很高兴我没有参与其中。
>
> Swe Riley：是的，我真的不想参加讨论那个问题的会议。

<!-- English original
Ensuring that high-visibility postmortems are [reviewed](#ref-postmortem_checklist) for blameful prose can help prevent this kind of avoidance. In addition, sharing high-quality examples and discussing how those involved were rewarded can help reengage individuals.
-->

确保高能见度的事后复盘被 [审查](#ref-postmortem_checklist) 的罪恶散文可以帮助防止这种回避。此外，分享高质量的例子并讨论相关人员如何获得奖励可以帮助重新吸引个人。

<!-- English original
<a id="ref-failing_to_reinforce_the_culture"></a>
-->

<a id="ref-failing_to_reinforce_the_culture"></a>

<!-- English original
<a id="sec-38"></a>
-->

<a id="sec-38"></a>

<!-- English original
#### Failing to reinforce the culture
-->

#### 未能持续巩固复盘文化

<!-- English original
Responding when a senior executive <a id="ref-idm140087955418928"></a>uses blameful language can be challenging. Consider the following statement made by senior leadership at a meeting about an outage:
-->

当高级管理人员 <a id="ref-idm140087955418928"></a> 使用责备语言时做出回应可能具有挑战性。考虑高级领导层在一次会议上就停机问题发表的声明：

<!-- English original
> VP Ash: I know we are supposed to be blameless, but this is a safe space. Someone must have known beforehand this was a bad idea, so why didn’t you listen to that person?
-->

> VP Ash：我知道我们应该是不指责的，但这是一个安全的空间。一定有人事先知道这是一个坏主意，那你为什么不听那个人的话呢？

<!-- English original
Mitigate the damage by moving the narrative in a more constructive direction. For example:
-->

通过将叙事向更具建设性的方向移动来减轻损害。例如：

<!-- English original
> SRE Dana: Hmmm, I’m sure everyone had the best intent, so to keep it blameless, maybe we ask generically if there were any warning signs we could have heeded, and why we might have dismissed them.
-->

> SRE Dana：嗯，我相信每个人都有最好的意图，所以为了保持不指责任何人，也许我们一般会问是否有任何警告迹象我们可以注意，以及为什么我们可能会解雇它们。

<!-- English original
Individuals act in good faith and make decisions based on the best information available. Investigating the source of misleading information is much more beneficial to the organization than assigning blame. (If you have encountered Agile principles, this should [be familiar to you](http://bit.ly/2sthid8).)
-->

个人善意行事，并根据可用的最佳信息做出决定。调查误导性信息的来源对组织来说比指责更有益。（如果你遇到敏捷原则，这应该 [你熟悉](http://bit.ly/2sthid8)。）

<!-- English original
<a id="ref-lacking_time_to_write_postmortems"></a>
-->

<a id="ref-lacking_time_to_write_postmortems"></a>

<!-- English original
<a id="sec-39"></a>
-->

<a id="sec-39"></a>

<!-- English original
#### Lacking time to write postmortems
-->

#### 没有时间撰写复盘报告

<!-- English original
Quality postmortems take time to write.<a id="ref-idm140087955411872"></a> When a team is overloaded with other tasks, the quality of postmortems suffers. Subpar postmortems with incomplete action items make a recurrence far more likely. Postmortems are letters you write to future team members: it’s very important to keep a consistent quality bar, lest you accidentally teach future teammates a bad lesson. Prioritize postmortem work, track the postmortem completion and review, and allow teams adequate time to implement the associated action plan. The tooling we discuss in the section [“Tools and Templates”](#ref-tools_and_templates) can help with these activities.
-->

质量事后复盘需要时间来写。<a id="ref-idm140087955411872"></a> 当一个团队在其他任务中超负荷时，事后复盘的质量就会受到影响。不完整的操作项目的 Subpar 事后复盘使复发的可能性更大。事后复盘是你写给未来团队成员的信：保持一致的质量标准非常重要，以免你不小心给未来的队友上了一课。确定事后复盘工作的优先级，跟踪事后复盘完成和审查，并让团队有足够的时间实施相关的行动计划。我们在 [“工具和模板”部分中讨论的工具](#ref-tools_and_templates) 可以帮助这些活动。

<!-- English original
<a id="ref-repeating_incidents"></a>
-->

<a id="ref-repeating_incidents"></a>

<!-- English original
<a id="sec-40"></a>
-->

<a id="sec-40"></a>

<!-- English original
#### Repeating incidents
-->

#### 同类事件反复发生

<!-- English original
If teams are experiencing failures that mirror previous incidents, it’s time to dig deeper. <a id="ref-idm140087955405712"></a><a id="ref-idm140087955407024"></a>Consider asking questions like:
-->

如果团队遇到反映以前事件的故障，是时候深入挖掘了。<a id="ref-idm140087955405712"></a><a id="ref-idm140087955407024"></a>考虑提出以下问题：

<!-- English original
- Are action items taking too long to close?
- Is feature velocity trumping reliability fixes?
- Are the right action items being captured in the first place?
- Is the faulty service overdue for a refactor?
- Are people putting Band-Aids on a more serious problem?
-->

- 操作项目是否需要太长的时间才能关闭？
- 功能速度胜过可靠性修复？
- 是否首先捕获了正确的动作项目？
- 错误的服务是否过期进行重构？
- 人们是否在更严重的问题上使用创可贴？

<!-- English original
If you uncovered a systemic process or technical problem, it’s time to take a step back and consider the overall service health. Bring the postmortem collaborators from each similar incident together to discuss the best course of action to prevent repeats.<a id="ref-idm140087955393040"></a>
-->

如果你发现系统性流程或技术问题，是时候退后一步，考虑整体服务健康状况。将每个类似事件的事后复盘合作者聚集在一起，讨论防止重复的最佳行动方案。<a id="ref-idm140087955393040"></a>

<!-- English original
<a id="ref-tools_and_templates"></a>
-->

<a id="ref-tools_and_templates"></a>

<!-- English original
<a id="sec-41"></a>
-->

<a id="sec-41"></a>

<!-- English original
## Tools and Templates
-->

## 工具与模板

<!-- English original
A set of tools and templates can bootstrap a postmortem culture by making writing postmortems and managing the associated data easier.<a id="ref-idm140087955391840"></a> There are a number of resources from Google and other companies that you can leverage in this space.
-->

一组工具和模板可以通过简化编写事后复盘和管理相关数据来引导事后复盘文化。<a id="ref-idm140087955391840"></a> 你可以在此领域利用 Google 和其他公司提供的许多资源。

<!-- English original
<a id="ref-postmortem_templates"></a>
-->

<a id="ref-postmortem_templates"></a>

<!-- English original
<a id="sec-42"></a>
-->

<a id="sec-42"></a>

<!-- English original
### Postmortem Templates
-->

### 事后复盘模板

<!-- English original
Templates make it easier to write complete postmortems and share them across an organization. <a id="ref-idm140087955387760"></a>Using a standard format makes postmortems more accessible for readers outside the domain. You can customize the template to fit your needs. For example, it may be useful to capture team-specific metadata like hardware make/model for a datacenter team, or Android versions affected for a mobile team. You can then add customizations as the team matures and performs more sophisticated postmortems.
-->

模板使编写完整的事后复盘并在组织中共享它们变得更加容易。<a id="ref-idm140087955387760"></a>使用标准格式使事后复盘更适合域外的读者使用。你可以自定义模板以满足你的需求。例如，为数据中心团队捕获特定于团队的元数据或受影响的移动团队的 Android 版本可能很有用。然后，你可以随着团队的成熟和执行更复杂的事后复盘添加自定义。

<!-- English original
<a id="ref-googleapostrophes_template"></a>
-->

<a id="ref-googleapostrophes_template"></a>

<!-- English original
<a id="sec-43"></a>
-->

<a id="sec-43"></a>

<!-- English original
#### Google’s template
-->

#### Google 的模板

<!-- English original
Google has shared a version of<a id="ref-idm140087955386384"></a> our postmortem <a id="ref-idm140087955384176"></a>template in Google Docs format at [<em>http://g.co/SiteReliabilityWorkbookMaterials</em>](http://g.co/SiteReliabilityWorkbookMaterials). Internally, we primarily use Docs to write postmortems because it facilitates collaboration via shared editing rights and comments. Some of our internal tools prepopulate this template with metadata to make the postmortem easier to write.<a id="ref-idm140087955382240"></a> We leverage [Google Apps Script](https://developers.google.com/apps-script/) to automate parts of the authoring, and capture a lot of the data into specific sections and tables to make it easier for our postmortem repository to parse out data for analysis.
-->

Google 分享了一个版本<a id="ref-idm140087955386384"></a>我们的事后复盘<a id="ref-idm140087955384176"></a>Google 文档格式的模板[<em>http://g.co/SiteReliabilityWorkbookMaterials</em>](http://g.co/SiteReliabilityWorkbookMaterials)。在内部，我们主要使用文档来编写事后复盘，因为它通过共享的编辑权限和评论促进协作。我们的一些内部工具用元数据预填充了这个模板，使事后复盘更容易编写。<a id="ref-idm140087955382240"></a>我们利用[Google 应用程序脚本](https://developers.google.com/apps-script/)自动化部分创作，并将大量数据捕获到特定的部分和表中，以便我们的事后复盘存储库更容易解析出数据进行分析。

<!-- English original
<a id="ref-other_industry_templates"></a>
-->

<a id="ref-other_industry_templates"></a>

<!-- English original
<a id="sec-44"></a>
-->

<a id="sec-44"></a>

<!-- English original
#### Other industry templates
-->

#### 其他业界模板

<!-- English original
Several other companies and individuals have shared their <a id="ref-idm140087955377856"></a>postmortem templates:
-->

其他几家公司和个人分享了他们的 <a id="ref-idm140087955377856"></a>事后复盘模板：

<!-- English original
- [Pager Duty](http://bit.ly/2J6FaP7)
- [An adaptation of the original Google Site Reliability Engineering book template](http://bit.ly/2kIhFNC)
- [A list of four templates hosted on GitHub](http://bit.ly/2svJA7R)
- [GitHub user Julian Dunn](http://bit.ly/2LcOzRy)
- [Server Fault](http://bit.ly/2spHl5P)
-->

- [值班告警职责](http://bit.ly/2J6FaP7)
- [修改原始 Google SRE 书籍模板](http://bit.ly/2kIhFNC)
- [GitHub 上托管的四个模板列表](http://bit.ly/2svJA7R)
- [GitHub 用户 Julian Dunn](http://bit.ly/2LcOzRy)
- [服务器故障](http://bit.ly/2spHl5P)

<!-- English original
<a id="ref-postmortem_tooling"></a>
-->

<a id="ref-postmortem_tooling"></a>

<!-- English original
<a id="sec-45"></a>
-->

<a id="sec-45"></a>

<!-- English original
### Postmortem Tooling
-->

### 事后复盘工具

<!-- English original
As of this writing, Google’s postmortem <a id="ref-idm140087955365360"></a>management <a id="ref-idm140087955366336"></a>tooling is not available for external use (check our [blog](https://cloudplatform.googleblog.com/) for the latest updates). We can, however, explain how our tools facilitate postmortem culture.
-->

在撰写本文时，Google 的事后复盘 <a id="ref-idm140087955365360"></a>管理 <a id="ref-idm140087955366336"></a>工具无法用于外部使用（请查看我们的 [blog](https://cloudplatform.googleblog.com/) 以获取最新更新）。但是，我们可以解释我们的工具如何促进事后复盘文化。

<!-- English original
<a id="ref-postmortem_creation"></a>
-->

<a id="ref-postmortem_creation"></a>

<!-- English original
<a id="sec-46"></a>
-->

<a id="sec-46"></a>

<!-- English original
#### Postmortem creation
-->

#### 创建复盘报告

<!-- English original
Our incident management tooling collects and stores a lot of useful data about an incident and pushes that data automatically into the postmortem.<a id="ref-idm140087955361296"></a> Examples of data we push includes:
-->

我们的事件管理工具收集并存储大量有关事件的有用数据，并将这些数据自动推送到事后复盘中。<a id="ref-idm140087955361296"></a> 我们推送的数据示例包括：

<!-- English original
- Incident Commander and other roles
- Detailed incident timeline and IRC logs
- Services affected and root-cause services
- Incident severity
- Incident detection mechanisms
-->

- 事件指挥官和其他角色
- 详细的事件时间表和 IRC 日志
- 受影响的服务和根本原因的服务
- 事件严重性
- 事件检测机制

<!-- English original
<a id="ref-postmortem_checklist"></a>
-->

<a id="ref-postmortem_checklist"></a>

<!-- English original
<a id="sec-47"></a>
-->

<a id="sec-47"></a>

<!-- English original
#### Postmortem checklist
-->

#### 复盘检查清单

<!-- English original
To help authors ensure a postmortem is properly completed, we provide a postmortem <a id="ref-idm140087955350320"></a>checklist that walks<a id="ref-idm140087955351216"></a> the owner through key steps. Here are just a few example checks on the list:
-->

为了帮助作者确保事后复盘正确完成，我们提供了一个事后复盘 <a id="ref-idm140087955350320"></a> 检查列表，该清单通过关键步骤进行 <a id="ref-idm140087955351216"></a>。以下是列表中的一些示例检查：

<!-- English original
- Perform a complete assessment of incident impact.
- Conduct sufficiently detailed root-cause analysis to drive action item planning.
- Ensure action items are vetted and approved by the technical leads of the service.
- Share the postmortem with the wider organization.
-->

- 对事件影响进行全面评估。
- 进行足够详细的根因分析以推动行动项规划。
- 确保行动项经过该服务的技术负责人审核和批准。
- 与更广泛的组织共享事后复盘。

<!-- English original
The full checklist is available at [<em>http://g.co/SiteReliabilityWorkbookMaterials</em>](http://g.co/SiteReliabilityWorkbookMaterials).
-->

完整的清单可在 [<em>http://g.co/SiteReliabilityWorkbookMaterials</em>](http://g.co/SiteReliabilityWorkbookMaterials) 获得。

<!-- English original
<a id="ref-postmortem_storage"></a>
-->

<a id="ref-postmortem_storage"></a>

<!-- English original
<a id="sec-48"></a>
-->

<a id="sec-48"></a>

<!-- English original
#### Postmortem storage
-->

#### 保存复盘报告

<!-- English original
We store postmortems in a tool called Requiem so it’s easy <a id="ref-idm140087955339760"></a>for any Googler to find them. <a id="ref-idm140087955340256"></a>Our incident management tool automatically pushes all postmortems to Requiem, and anyone in the organization can post their postmortem for all to see. We have thousands of postmortems stored, dating back to 2009. Requiem parses out metadata from individual postmortems and makes it available for searching, analysis, and reporting.
-->

我们将事后复盘存储在一个名为 REQUEM 的工具中，因此任何 Google 人员都可以轻松找到它们 <a id="ref-idm140087955339760"></a>。<a id="ref-idm140087955340256"></a>我们的事件管理工具会自动将所有事后复盘推送到安魂曲，组织中的任何人都可以发布他们的事后复盘供所有人查看。我们存储了数以千计的事后复盘，可追溯到 2009 年。Requiem 从单独的事后复盘中解析出元数据并使其可用于搜索、分析和报告。

<!-- English original
<a id="ref-postmortem_follow_up"></a>
-->

<a id="ref-postmortem_follow_up"></a>

<!-- English original
<a id="sec-49"></a>
-->

<a id="sec-49"></a>

<!-- English original
#### Postmortem follow-up
-->

#### 复盘后续跟进

<!-- English original
Our postmortems are stored in Requiem’s database.<a id="ref-idm140087955335072"></a><a id="ref-idm140087955335888"></a> Any resulting action items are filed as bugs in our centralized bug tracking system. Consequently, we can monitor the closure of action items from each postmortem. With this level of tracking, we can ensure that action items don’t slip through the cracks, leading to increasingly unstable <a id="ref-idm140087955333408"></a>services. [Figure 10-4](#ref-postmortem_action_itemmonitoring) shows a mockup of postmortem action item monitoring enabled by our tooling.
-->

我们的事后复盘存储在 Requem 的数据库中。<a id="ref-idm140087955335072"></a><a id="ref-idm140087955335888"></a> 在我们的集中式错误跟踪系统中，任何生成的操作项目都作为错误归档。因此，我们可以监控每个事后复盘中操作项目的关闭。通过这种程度的跟踪，我们可以确保行动项不会滑过裂缝，从而导致越来越不稳定的 <a id="ref-idm140087955333408"></a> 服务。[图 10-4](#ref-postmortem_action_itemmonitoring) 显示了我们的工具启用的事后复盘操作项目监控模型。

<!-- English original
<a id="ref-postmortem_action_itemmonitoring"></a>
-->

<a id="ref-postmortem_action_itemmonitoring"></a>

<!-- English original
![Postmortem action item monitoring](assets/tsrw_1004.png)
-->

![事后复盘行动项监控](assets/tsrw_1004.png)

<!-- English original
<em>Figure 10-4. Postmortem action item monitoring</em>
-->

<em>图 10-4　事后复盘行动项监控</em>

<!-- English original
<a id="ref-postmortem_analysis"></a>
-->

<a id="ref-postmortem_analysis"></a>

<!-- English original
<a id="sec-50"></a>
-->

<a id="sec-50"></a>

<!-- English original
#### Postmortem analysis
-->

#### 分析复盘报告

<!-- English original
Our postmortem management tool stores<a id="ref-idm140087955325360"></a> its information <a id="ref-idm140087955324416"></a>in a database for analysis. Teams can use the data to write reports about their postmortem trends and identify their most vulnerable systems. This helps us uncover underlying sources of instability or incident management dysfunctions that may otherwise go unnoticed. For example, [Figure 10-5](#ref-postmortem_analysis-id00057) shows charts that were built with our analysis tooling. These charts show us trends like how many postmortems we have per month per organization, incident mean duration, time to detect, time to resolve, and blast radius.
-->

我们的事后复盘管理工具将 <a id="ref-idm140087955325360"></a> 其信息 <a id="ref-idm140087955324416"></a> 存储在数据库中进行分析。团队可以使用这些数据来撰写有关其事后复盘趋势的报告并确定其最脆弱的系统。这有助于我们发现可能被忽视的不稳定或事件管理功能障碍的潜在来源。例如，[图 10-5](#ref-postmortem_analysis-id00057) 显示使用我们的分析工具构建的图表。这些图表向我们展示了每个组织每月有多少事后复盘、事件平均持续时间、检测时间、解决时间和影响范围等趋势。

<!-- English original
<a id="ref-postmortem_analysis-id00057"></a>
-->

<a id="ref-postmortem_analysis-id00057"></a>

<!-- English original
![Postmortem analysis](assets/tsrw_1005.png)
-->

![分析复盘报告](assets/tsrw_1005.png)

<!-- English original
<em>Figure 10-5. Postmortem analysis</em>
-->

<em>图 10-5　事后复盘分析</em>

<!-- English original
<a id="ref-other_industry_tools"></a>
-->

<a id="ref-other_industry_tools"></a>

<!-- English original
<a id="sec-51"></a>
-->

<a id="sec-51"></a>

<!-- English original
#### Other industry tools
-->

#### 其他业界工具

<!-- English original
Here are some third-party tools that can help you<a id="ref-idm140087955316528"></a> create, organize, and analyze postmortems:
-->

以下是一些可以帮助你的第三方工具<a id="ref-idm140087955316528"></a> 创建、组织和分析事后复盘：

<!-- English original
- [Pager Duty Postmortems](http://bit.ly/2xvrCqK)
- [Morgue by Etsy](https://github.com/etsy/morgue)
- [VictorOps](http://bit.ly/2J87dcR)
-->

- [值班告警工作事后复盘](http://bit.ly/2xvrCqK)
- [Etsy 的太平间](https://github.com/etsy/morgue)
- [胜利者](http://bit.ly/2J87dcR)

<!-- English original
Although it’s impossible to fully automate every step of writing postmortems, we’ve found that postmortem templates and tooling make the process run more smoothly. These tools free up time, allowing authors to focus on the critical aspects of the postmortem, such as root-cause analysis and action item planning.
-->

尽管不可能完全自动化编写事后复盘的每一步，但我们发现事后复盘模板和工具使流程运行更加顺畅。这些工具节省了时间，允许作者专注于事后复盘的关键方面，例如根因分析和行动项计划。

<!-- English original
<a id="ref-conclusion-id00058"></a>
-->

<a id="ref-conclusion-id00058"></a>

<!-- English original
<a id="sec-52"></a>
-->

<a id="sec-52"></a>

<!-- English original
## Conclusion
-->

## 结语

<!-- English original
Ongoing investment in cultivating a postmortem culture pays dividends in the form of fewer outages, a better overall experience for users, and more trust from the people that depend on you. Consistent application of these practices results in better system design, less downtime, and more effective and happier engineers. If the worst does happen and an incident recurs, you will suffer less damage and recover faster and have even more data to continue reinforcing production.<a id="ref-idm140087955307088"></a>
-->

持续投入精力培养事后复盘文化，回报是服务中断次数减少、用户的整体体验改善，依赖你们服务的人也会更加信任你们。坚持这些做法能改进系统设计、缩短停机时间，工程师的工作效率和满意度也会提高。即使发生最坏的情况，同类事件再次出现，你们蒙受的损失也会更小，恢复得更快，还能获得更多数据，继续加固生产系统。<a id="ref-idm140087955307088"></a>
