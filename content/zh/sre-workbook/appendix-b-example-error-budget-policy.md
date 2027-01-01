{
  "title": "附录 B　错误预算策略示例",
  "heading": "附录 B　错误预算策略示例",
  "weight": 34,
  "translationKey": "sre-workbook/appendix-b-example-error-budget-policy",
  "source": "https://learning.oreilly.com/library/view/the-site-reliability/9781492029496/app02.html",
  "previous": "appendix-a-example-slo-document",
  "following": "appendix-c-results-of-postmortem-analysis"
}

> **机器翻译**：本页为机器翻译初稿，部分内容已校订。

<!-- English original
# Appendix B. Example Error Budget Policy
-->

<!-- English original
<a id="ref-example_error_budget_policy"></a>
-->

<a id="ref-example_error_budget_policy"></a>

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
<td>Approval date</td>
<td>2018-02-20</td>
</tr>
<tr>
<td>Revisit date</td>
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
<td>复审日期</td>
<td>2019-02-01</td>
</tr>
</tbody>
</table>

<!-- English original
<a id="ref-service_overview-id000104"></a>
-->

<a id="ref-service_overview-id000104"></a>

<!-- English original
<a id="sec-1"></a>
-->

<a id="sec-1"></a>

<!-- English original
## Service Overview
-->

## 服务概览

<!-- English original
The <em>Example Game Service</em> allows Android and <a id="ref-ix_errbudex"></a>iPhone users to play a game with each other. New releases of the backend code are pushed daily. New releases of clients are pushed weekly. This policy applies both to backend and client releases.
-->

<em>示例游戏服务</em>允许 Android 和<a id="ref-ix_errbudex"></a> iPhone 用户相互对战。后端代码每天发布新版本，客户端每周发布新版本。本策略同时适用于后端和客户端的发布。

<!-- English original
<a id="ref-goals"></a>
-->

<a id="ref-goals"></a>

<!-- English original
<a id="sec-2"></a>
-->

<a id="sec-2"></a>

<!-- English original
## Goals
-->

## 目标

<!-- English original
The goals of this policy are to:
-->

本策略有两个目标：

<!-- English original
- Protect customers from repeated SLO misses
- Provide an incentive to balance reliability with other features
-->

- 避免客户反复受到服务未达 SLO 的影响。
- 鼓励团队平衡可靠性与其他功能的投入。

<!-- English original
<a id="ref-non_goals"></a>
-->

<a id="ref-non_goals"></a>

<!-- English original
<a id="sec-3"></a>
-->

<a id="sec-3"></a>

<!-- English original
## Non-Goals
-->

## 非目标

<!-- English original
This policy is not intended to serve as a punishment for missing SLOs. Halting change is undesirable; this policy gives teams permission to focus exclusively on reliability when data indicates that reliability is more important than other product features.
-->

制定本策略并非为了惩罚未达到 SLO 的团队。暂停变更并非我们所愿，但当数据表明可靠性比其他产品功能更重要时，本策略允许团队集中全部精力改善可靠性。

<!-- English original
<a id="ref-slo_miss_policy"></a>
-->

<a id="ref-slo_miss_policy"></a>

<!-- English original
<a id="sec-4"></a>
-->

<a id="sec-4"></a>

<!-- English original
## SLO Miss Policy
-->

## 未达到 SLO 时的处理策略

<!-- English original
If the service is performing at or above its SLO, then releases (including data changes) will proceed according to the release policy.
-->

如果服务达到或超过 SLO，发布工作（包括数据变更）就按发布策略继续进行。

<!-- English original
If the service has exceeded its error budget for the preceding four-week window, we will halt all changes and releases other than P0<sup><a id="ref-appbfn1-marker"></a>[1](#ref-appbfn1)</sup> issues or security fixes until the service is back within its SLO.
-->

如果服务在过去四周的窗口内超出了错误预算，除了处理 P0<sup><a id="ref-appbfn1-marker"></a>[1](#ref-appbfn1)</sup> 问题和修复安全漏洞外，我们将暂停所有变更和发布，直到服务重新达到 SLO。

<!-- English original
Depending upon the cause of the SLO miss, the team may devote additional resources to working on reliability instead of feature work.
-->

团队可以根据未达到 SLO 的原因，把原本用于功能开发的部分资源转投入可靠性工作。

<!-- English original
The team <em>must</em> work on reliability if:
-->

出现以下任一情况时，团队<em>必须</em>开展可靠性工作：

<!-- English original
- A code bug or procedural error caused the service itself to exceed the error budget.
- A postmortem reveals an opportunity to soften a hard dependency.
- Miscategorized errors fail to consume budget that would have caused the service to miss its SLO.
-->

- 服务本身的代码缺陷或流程错误导致错误预算超支。
- 事后复盘发现，可以把某项强依赖改为弱依赖。
- 部分错误因分类不当而未计入预算。如果正确计入，服务就无法达到 SLO。

<!-- English original
The team <em>may</em> continue to work on non-reliability features if:
-->

出现以下情况时，团队<em>可以</em>继续开发与可靠性无关的功能：

<!-- English original
- The outage was caused by a company-wide networking problem.
- The outage was caused by a service maintained by another team, who have themselves frozen releases to address their reliability issues.
- The error budget was consumed by users out of scope for the SLO (e.g., load tests or penetration testers).
- Miscategorized errors consume budget even though no users were impacted.
-->

- 服务中断源于全公司范围的网络问题。
- 服务中断源于其他团队维护的服务，且该团队已冻结发布，着手解决自身的可靠性问题。
- 消耗错误预算的用户不在 SLO 覆盖范围内，例如负载测试或渗透测试人员。
- 部分错误因分类不当而计入预算，实际上没有用户受到影响。

<!-- English original
<a id="ref-outage_policy"></a>
-->

<a id="ref-outage_policy"></a>

<!-- English original
<a id="sec-5"></a>
-->

<a id="sec-5"></a>

<!-- English original
## Outage Policy
-->

## 服务中断处理策略

<!-- English original
If a single incident consumes more than 20% of error budget over four weeks, then the team must conduct a postmortem. The postmortem must contain at least one P0 action item to address the root cause.
-->

如果一次事件消耗了超过 20% 的四周错误预算，团队必须进行事后复盘。复盘报告必须至少包含一项解决根本原因的 P0 行动项。

<!-- English original
If a single class of outage consumes more than 20% of error budget over a quarter, the team must have a P0 item on their quarterly planning document<sup><a id="ref-appbfn2-marker"></a>[2](#ref-appbfn2)</sup> to address the issues in the following quarter.
-->

如果同一类服务中断在一个季度内消耗了超过 20% 的错误预算，团队必须在季度计划文档<sup><a id="ref-appbfn2-marker"></a>[2](#ref-appbfn2)</sup>中列入一项 P0 任务，在下一季度解决这些问题。

<!-- English original
<a id="ref-escalation_policy"></a>
-->

<a id="ref-escalation_policy"></a>

<!-- English original
<a id="sec-6"></a>
-->

<a id="sec-6"></a>

<!-- English original
## Escalation Policy
-->

## 升级处理策略

<!-- English original
In the event of a disagreement between parties regarding the calculation of the error budget or the specific actions it defines, the issue should be escalated to the CTO to make a decision.
-->

如果各方就错误预算的计算方式或策略规定的具体行动存在分歧，应提交给首席技术官（CTO）裁决。

<!-- English original
<a id="ref-background-id000105"></a>
-->

<a id="ref-background-id000105"></a>

<!-- English original
<a id="sec-7"></a>
-->

<a id="sec-7"></a>

<!-- English original
## Background
-->

## 背景

<!-- English original
> **Note**
>
> This section is boilerplate, intended to give a succinct overview of error budgets to those unfamiliar with them.
-->

> **注意**
>
> 本节为通用说明，旨在帮助不熟悉错误预算的读者快速了解这一概念。

<!-- English original
Error budgets are the tool SRE uses to balance service reliability with the pace of innovation. Changes are a major source of instability, representing roughly 70% of our outages, and development work for features competes with development work for stability. The error budget forms a control mechanism for diverting attention to stability as needed.
-->

SRE 借助错误预算平衡服务可靠性与创新速度。变更是系统不稳定的主要来源，我们约 70% 的服务中断都由变更引起。功能开发和稳定性改进又会争夺同一批开发资源。错误预算提供了一种调节机制，让团队在必要时把重心转向稳定性。

<!-- English original
An error budget is 1 minus the SLO of the service. A 99.9% SLO service has a 0.1% error budget.
-->

错误预算等于 1 减去服务的 SLO。如果 SLO 是 99.9%，错误预算就是 0.1%。

<!-- English original
If our service receives 1,000,000 requests in four weeks, a 99.9% availability SLO gives us a budget of 1,000 errors over that period.<a id="ref-idm140087951389280"></a>
-->

如果服务在四周内收到 1,000,000 个请求，99.9% 的可用性 SLO 就意味着这段时间的错误预算为 1,000 次错误。<a id="ref-idm140087951389280"></a>

<!-- English original
## Notes
-->

## 注释

<!-- English original
<a id="ref-appbfn1"></a><sup>[1](#ref-appbfn1-marker)</sup> P0 is the highest priority of bug: all hands on deck; drop everything else until this is fixed.
-->

<a id="ref-appbfn1"></a><sup>[1](#ref-appbfn1-marker)</sup> P0 是缺陷的最高优先级。所有人都要放下手头的其他工作，直到问题解决。

<!-- English original
<a id="ref-appbfn2"></a><sup>[2](#ref-appbfn2-marker)</sup> At Google, quarterly planning is public, and teams are held accountable to their plans.
-->

<a id="ref-appbfn2"></a><sup>[2](#ref-appbfn2-marker)</sup> 在 Google，季度计划对内部公开，各团队要对自己的计划负责。
