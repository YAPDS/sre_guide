{
  "title": "附录 D　生产例会纪要示例",
  "heading": "附录 D　生产例会纪要示例",
  "weight": 40,
  "translationKey": "sre-2e/appendix-d-example-production-meeting-minutes",
  "original": false,
  "math": false,
  "previous": "appendix-c-sre-team-charter-team-example",
  "following": "appendix-e-the-mathematics-of-composing-slos"
}

> **机器翻译**：本页为机器翻译初稿，部分内容已校订。 [参与人工审校](https://github.com/YAPDS/sre_guide/issues/40)

<!-- English original
# Appendix D. Example Production Meeting Minutes
-->


<!-- English original
<a id="ref-appc"></a>
-->

<a id="ref-appc"></a>

<!-- English original
**Date:** 2015-10-21<br> **Attendees:** agoogler, clarac, docbrown, jennifer, martym<br> **Announcements:**

- Major outage (#465), blew through error budget
-->

**日期：** 2015-10-21<br> **参会者：** agoogler、clarac、docbrown、jennifer、martym<br> **公告：**

- 少校服务中断（#465），吹过错误预算

<!-- English original
**Previous Action Item Review**

- Certify Goat Teleporter<a id="ref-prodmtg_mins"></a> for use with cattle (bug 1011101)

  - Nonlinearities in mass acceleration now predictable, should be able to target accurately in a few days.
-->

**上一个行动项目审查**

- 认证羊电传导 <a id="ref-prodmtg_mins"></a> 用于牛（bug 101101101）

  - 质量加速的非线性现在可以预测，几天内应能准确瞄准。

<!-- English original
**Outage Review**

- New Sonnet (outage 465)

  - 1.21B queries lost due to cascading failure after interaction between latent bug (leaked file descriptor on searches with no results) + not having new sonnet in corpus + unprecedented &amp; unexpected traffic volume
  - File descriptor leak bug fixed (bug 5554825) and deployed to prod
  - Looking into using flux capacitor for load balancing (bug 5554823) and using load shedding (bug 5554826) to prevent recurrence
  - Annihilated availability error budget; pushes to prod frozen for 1 month unless docbrown can obtain exception on grounds that event was bizarre &amp; unforeseeable (but consensus is that exception is unlikely)
-->

**服务中断 审查**

- 新索内（服务中断 465）

  - 潜在错误（在搜索中被删除的文件描述符，没有结果） + 没有新的子网实体 + 前所未有的 & amp； 意外流量之间相互作用后，导致串联失败导致 1.21B 问询丢失
  - 文件描述器漏出错误固定（ bug 5554825） 并部署到 prod
  - 研究使用通量电容器负载均衡（bug 5554823），并使用负载卸载（bug 555 4826）防止重现
  - 可用性 错误预算 ； 推动将螺旋冻结 1 个月，除非 Docbrown 能够以事件奇怪为由获得例外； 无法预见（ 但协商一致是例外不太可能）

<!-- English original
**Paging Events**

- AnnotationConsistencyTooEventual: paged 5 times this week, likely due to cross-regional replication delay between Bigtables

  - Investigation still ongoing, see bug 4821600
  - No fix expected soon, will raise acceptable consistency threshold to reduce unactionable alerts
-->

**呼号事件**

- 持续时间：本周 5 次，可能是由于 Bigtables 之间的跨区域复制延迟

  - 调查仍在进行中，见 bug 4821600
  - 无法预计很快会提高可接受的一致性阈值，以减少无法提起诉讼的情况 告警

<!-- English original
**Nonpaging Events**

- None
-->

**非插播事件**

- 无

<!-- English original
**Toil Check**

- OK 5 pages this week
- BAD 99 tickets this week

  - Need to analyze what is causing this and what we can do about it
- OK all pages and tickets were addressed within response and resolution time targets
-->

**琐务 检查**

- OK 本周 5 页
- BAD 本周 99 张票

  - 需要分析是什么原因以及我们能做些什么
- OK 所有网页和罚单都按答复和决议时限指标处理

<!-- English original
**Monitoring Changes and/or Silences**

- AnnotationConsistencyTooEventual, acceptable delay threshold raised from 60 s to 180 s, see bug 4821600; TODO (martym)
-->

**监控变化和/或沉默**

- 持续时间平均可接受延迟阈值从 60 秒提高到 180 秒，见 bug 4821600； TODO （martym）

<!-- English original
**Planned Production Changes**

- USA-1 cluster going offline for maintenance between 2015-10-29 and 2015-11-02

  - No response required, traffic will automatically route to other clusters in region
-->

**计划生产变化**

- USA-1 2015-10-29 至 2015-11-02 年间进行维护的组群下线。

  - 无需回复，交通将自动前往区域内其他集群

<!-- English original
**Key Service Metrics**

- OK 99th percentile latency: 88 ms &lt; 100 ms SLO target \[trailing 30 days\]
- BAD availability: 86.95% &lt; 99.99% SLO target \[trailing 30 days\]
-->

**密钥服务计量**

- 正常：第 99 百分位延迟为 88 毫秒，&lt; 100 毫秒的 SLO 目标值\[过去 30 天\]
- 未达标：可用性为 86.95%，&lt; 99.99% 的 SLO 目标值\[过去 30 天\]

<!-- English original
**Resources**

- Borrowed resources to respond to sonnet++ incident, will spin down additional server instances and return resources next week
- Utilization at 60% of CPU, 75% RAM, 44% disk (up from 40%, 70%, 40% last week)
-->

**资源**

- 借来的资源应对 Sonnet++事件，将在下周减少更多服务器实例并返还资源
- 利用率为 60%CPU，75%RAM，44%（上星期比 40%、70%、40%有所增加）

<!-- English original
**Discussion Project Updates**

- Project Molière launching in two weeks
-->

**讨论项目最新情况**

- 两周后启动的莫利埃项目

<!-- English original
**New Action Items**

- TODO (martym): Raise AnnotationConsistencyTooEventual threshold
- TODO (jennifer): Analyze the increased ticket workload
- TODO (docbrown): Return instance <a id="ref-id2965"></a>count to normal and return resources
-->

**新行动项目**

- TODO （martym）：提高注解一致性最终阈值
- TODO （ennifer）：分析票价增加的情况
- TODO （docbrown）：返回实例 <a id="ref-id2965"></a> 计数到正常并返回资源

<!-- English original
---

[← Previous](Appendix-C-SRE-Team-Charter-Team-Example.md) · [Contents](00-00-Contents.md) · [Next →](Appendix-E-The-Mathematics-of-Composing-SLOs.md)
-->
