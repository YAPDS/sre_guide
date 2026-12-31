{
  "title": "Appendix B. Example Error Budget Policy",
  "heading": "Appendix B. Example Error Budget Policy",
  "weight": 34,
  "translationKey": "sre-workbook/appendix-b-example-error-budget-policy",
  "source": "https://learning.oreilly.com/library/view/the-site-reliability/9781492029496/app02.html",
  "previous": "appendix-a-example-slo-document",
  "following": "appendix-c-results-of-postmortem-analysis"
}

<a id="ref-example_error_budget_policy"></a>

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

<a id="ref-service_overview-id000104"></a>

<a id="sec-1"></a>

## Service Overview

The <em>Example Game Service</em> allows Android and <a id="ref-ix_errbudex"></a>iPhone users to play a game with each other. New releases of the backend code are pushed daily. New releases of clients are pushed weekly. This policy applies both to backend and client releases.

<a id="ref-goals"></a>

<a id="sec-2"></a>

## Goals

The goals of this policy are to:

- Protect customers from repeated SLO misses
- Provide an incentive to balance reliability with other features

<a id="ref-non_goals"></a>

<a id="sec-3"></a>

## Non-Goals

This policy is not intended to serve as a punishment for missing SLOs. Halting change is undesirable; this policy gives teams permission to focus exclusively on reliability when data indicates that reliability is more important than other product features.

<a id="ref-slo_miss_policy"></a>

<a id="sec-4"></a>

## SLO Miss Policy

If the service is performing at or above its SLO, then releases (including data changes) will proceed according to the release policy.

If the service has exceeded its error budget for the preceding four-week window, we will halt all changes and releases other than P0<sup><a id="ref-appbfn1-marker"></a>[1](#ref-appbfn1)</sup> issues or security fixes until the service is back within its SLO.

Depending upon the cause of the SLO miss, the team may devote additional resources to working on reliability instead of feature work.

The team <em>must</em> work on reliability if:

- A code bug or procedural error caused the service itself to exceed the error budget.
- A postmortem reveals an opportunity to soften a hard dependency.
- Miscategorized errors fail to consume budget that would have caused the service to miss its SLO.

The team <em>may</em> continue to work on non-reliability features if:

- The outage was caused by a company-wide networking problem.
- The outage was caused by a service maintained by another team, who have themselves frozen releases to address their reliability issues.
- The error budget was consumed by users out of scope for the SLO (e.g., load tests or penetration testers).
- Miscategorized errors consume budget even though no users were impacted.

<a id="ref-outage_policy"></a>

<a id="sec-5"></a>

## Outage Policy

If a single incident consumes more than 20% of error budget over four weeks, then the team must conduct a postmortem. The postmortem must contain at least one P0 action item to address the root cause.

If a single class of outage consumes more than 20% of error budget over a quarter, the team must have a P0 item on their quarterly planning document<sup><a id="ref-appbfn2-marker"></a>[2](#ref-appbfn2)</sup> to address the issues in the following quarter.

<a id="ref-escalation_policy"></a>

<a id="sec-6"></a>

## Escalation Policy

In the event of a disagreement between parties regarding the calculation of the error budget or the specific actions it defines, the issue should be escalated to the CTO to make a decision.

<a id="ref-background-id000105"></a>

<a id="sec-7"></a>

## Background

> **Note**
>
> This section is boilerplate, intended to give a succinct overview of error budgets to those unfamiliar with them.

Error budgets are the tool SRE uses to balance service reliability with the pace of innovation. Changes are a major source of instability, representing roughly 70% of our outages, and development work for features competes with development work for stability. The error budget forms a control mechanism for diverting attention to stability as needed.

An error budget is 1 minus the SLO of the service. A 99.9% SLO service has a 0.1% error budget.

If our service receives 1,000,000 requests in four weeks, a 99.9% availability SLO gives us a budget of 1,000 errors over that period.<a id="ref-idm140087951389280"></a>

## Notes

<a id="ref-appbfn1"></a><sup>[1](#ref-appbfn1-marker)</sup> P0 is the highest priority of bug: all hands on deck; drop everything else until this is fixed.

<a id="ref-appbfn2"></a><sup>[2](#ref-appbfn2-marker)</sup> At Google, quarterly planning is public, and teams are held accountable to their plans.
