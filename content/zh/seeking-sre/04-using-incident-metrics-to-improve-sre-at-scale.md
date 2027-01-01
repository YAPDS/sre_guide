{
  "title": "第 4 章　用事件指标推动大规模 SRE 改进",
  "heading": "第 4 章　用事件指标推动大规模 SRE 改进",
  "weight": 10,
  "translationKey": "seeking-sre/04-using-incident-metrics-to-improve-sre-at-scale",
  "source": "https://learning.oreilly.com/library/view/seeking-sre/9781491978856/ch04.html",
  "previous": "03-so-you-want-to-build-an-sre-team",
  "following": "05-working-with-third-parties-shouldnt-suck"
}

> **机器翻译**：本页为机器翻译初稿，部分内容已校订。

<!-- English original
# Chapter 4. Using Incident Metrics to Improve SRE at Scale
-->

<!-- English original
<a id="ref-using_incident_metrics_to_improve_sre_at"></a>
-->

<a id="ref-using_incident_metrics_to_improve_sre_at"></a>

<!-- English original
<em>Martin Check, Microsoft</em>
-->

<em>Martin Check，Microsoft</em>

<!-- English original
<a id="ref-ch04.html0"></a><a id="ref-ch04.html1"></a><a id="ref-ch04.html2"></a><a id="ref-ch04.html3"></a>Whether your service is looking to add its next dozen users or its next billion users, sooner or later you’ll end up in a conversation about how much to invest in which areas to stay reliable as the service scales up. In this chapter, we take a look how to use incident metrics to focus investments by way of a case study from Microsoft Azure. It applies lessons we’ve learned working on service reliability on a variety of services, ranging from startups to enterprise services all the way to cloud scale. Azure makes a particularly good case study, as the tremendous scale, growth, and diversity of product offerings amplify the typical reliability themes. We show how using data and some innovative techniques to analyze and report on these themes helped us to drive improvements.
-->

<a id="ref-ch04.html0"></a><a id="ref-ch04.html1"></a><a id="ref-ch04.html2"></a><a id="ref-ch04.html3"></a>无论服务准备多接纳十几名用户，还是十亿名用户，迟早都要讨论在哪些方面投入多少资源，才能在规模扩大时维持可靠性。本章以 Microsoft Azure 为例，说明如何用事件指标确定投入重点。我们融合了不同规模和类型服务的可靠性经验，从初创公司、企业服务直到云平台。Azure 的规模、增速和产品多样性，让常见的可靠性问题更加突出，特别适合作为案例。我们将说明如何用数据和新的分析、报告手段推动改进。

<!-- English original
<a id="ref-virtuous_cycle_to_the_rescue_if_you_donap"></a>
-->

<a id="ref-virtuous_cycle_to_the_rescue_if_you_donap"></a>

<!-- English original
## The Virtuous Cycle to the Rescue: If You Don’t Measure It…
-->

## 拯救的良性循环：如果你不测量它……

<!-- English original
<a id="ref-ch04.html4"></a><a id="ref-ch04.html5"></a>As with any problem management effort, we began by looking at the data. However, when we went to do so, it turned out that we had thousands of data sources, service telemetry, incident management metrics, deployment metrics, and on and on. In fact, we had so many data sources to look at that it made deciding what data to look at and in which order to tackle the problems tricky. After looking at the best practices in the industry and consulting with experts, we ultimately landed on a system called <em>the virtuous cycle</em>, shown in [Figure 4-1](#ref-virtuous_cycle), to underpin our improvement efforts. The virtuous cycle created a framework that we could use to see how effective our monitoring was by how quickly we detected outages, how well we were learning from outages by measuring the root-cause analysis (RCA) process and repairs, and how quickly those bugs were getting fixed. We could then look at our code quality and deployment velocity to see how quickly we’d run through the full cycle.
-->

<a id="ref-ch04.html4"></a><a id="ref-ch04.html5"></a>和其他问题管理工作一样，我们从数据着手。结果发现数据源有数千个，既有服务遥测，也有事件管理指标、部署指标等。数据源太多，反而不容易决定先看什么、先处理什么。研究了业内最佳实践并咨询专家后，我们采用了一套名为<em>良性循环</em>的方法，作为改进的基础，见[图 4-1](#ref-virtuous_cycle)。这个框架让我们用检测服务中断的速度衡量监控是否有效，用根因分析（RCA）的流程和修复工作衡量我们有没有从中吸取经验，并跟踪缺陷多久能修好。再结合代码质量与部署速度，就能了解完成一轮循环需要多长时间。

<!-- English original
<a id="ref-virtuous_cycle"></a>
-->

<a id="ref-virtuous_cycle"></a>

<!-- English original
![The virtuous cycle](assets/ssre_0401.png)
-->

![良性循环](assets/ssre_0401.png)

<!-- English original
<em>Figure 4-1. The virtuous cycle</em>
-->

<em>图 4-1　良性循环</em>

<!-- English original
As SREs, we know that every minute of downtime matters, so we began by finding the key metrics that told us how effective we were at responding to and repairing incidents. This meant that first we had to define the metrics that were representative and then get agreement on definitions and start/end times. Let’s dive into the metrics that we picked and why we thought they were so important:
-->

对 SRE 工程师来说，每一分钟停机时间都很重要。我们先找出能反映事件响应和修复成效的关键指标，再就各指标的定义、起止时刻达成一致。下面介绍我们选了哪些指标，以及看重它们的原因。

<!-- English original
**<dfn>Time to Detect (TTD)</dfn>**
-->

**<dfn>检测时间（TTD）</dfn>**

<!-- English original
<a id="ref-idm45637755578456"></a><a id="ref-idm45637755576440"></a>Time to Detect is the time from the impact start to the time that an incident is visible to an operator. We start the counter when impact first becomes visible to the customer, even if our monitoring didn’t detect it. This is often the same as the time that the Service-Level Agreement (SLA) is breached.
-->

<a id="ref-idm45637755578456"></a><a id="ref-idm45637755576440"></a>检测耗时是指从事件开始产生影响，到运维人员能够发现事件之间的时间。计时从客户首次感受到影响时开始，即使监控当时没有发现问题。这个起点往往也就是违反服务等级协议（SLA）的时刻。

<!-- English original
Believe it or not, TTD is the most important metric for incidents that require manual mitigation action. This measure determines the quality and accuracy of your monitoring. If you don’t know about your customer pain, you can’t begin the process of recovery, and you certainly can’t actuate automation to respond or mitigate. Maybe even more important, you can’t communicate to your customers that you know about the problem and are working on it. The challenge with TTD is balancing the monitoring sensitivity such that you find all of the customer issues quickly and accurately, without constantly interrupting your engineers for issues that don’t impact customers.
-->

对需要人工止血的事件来说，检测耗时（TTD）是最重要的指标。它反映了监控的质量和准确性。如果不知道客户已经受到影响，就无法着手恢复，也无法触发自动化响应或止血措施。或许更重要的是，也无法告知客户团队已经发现问题并在处理。设置监控灵敏度时要找到平衡，既要迅速、准确地识别影响客户的问题，又不能让无关问题不断打断工程师。

<!-- English original
**<dfn>Time to Engage (TTE)</dfn>**
-->

**<dfn>参与时间（TTE）</dfn>**

<!-- English original
<a id="ref-idm45637755564584"></a><a id="ref-idm45637755574840"></a>This is the time from detection until the appropriate engineer is engaged. This can be difficult to determine during the event, and sometimes even afterward. It can be hard to look back through the fog of war to pin this down on a single engineer, so it’s OK to approximate with the first engineer on the scene. This metric is very important to look at how effectively we’re able to mobilize the response, and accounts for both the triage time (determining severity and ownership) as well as the time to escalate and mobilize the responders. There are a lot of ways in which you can improve this; automated escalation and paging systems, clear expectations for on-call, follow-the-sun support models, and even improved monitoring can help ensure the alert goes to the right on-call engineer the first time.
-->

<a id="ref-idm45637755564584"></a><a id="ref-idm45637755574840"></a>这是从检测到合适工程师聘用的时间。这在事件期间可能难以确定，有时甚至在之后。很难在战争的迷雾中回顾一下，将其固定在一个工程师身上，因此可以近似于现场的第一个工程师。该指标对于查看我们能够如何有效地调动响应非常重要，并考虑分类时间（确定严重程度和所有权）以及升级和动员响应者的时间。有很多方法可以改进这一点；自动升级和寻呼系统、对值班的明确期望、跟随 Sun 支持模型，甚至改进的监控可以帮助确保告警首次进入正确的值班工程师。

<!-- English original
**<dfn>Time to Fix (TTF)</dfn>**
-->

**<dfn>修复时间（TTF）</dfn>**

<!-- English original
This is the time that it takes the responder to mitigate the issue.
-->

这是响应者缓解问题的时间。

<!-- English original
<a id="ref-idm45637755553256"></a><a id="ref-idm45637755552232"></a>All of these metrics, when added together (TTD + TTE + TTF) are represented by Time to Mitigate (TTM), the full-cycle time through the outage, as represented in [Figure 4-2](#ref-example_of_an_outage_mitigation_time_brea).
-->

<a id="ref-idm45637755553256"></a><a id="ref-idm45637755552232"></a>所有这些指标，当加在一起（TTD + TTE + TTF）时，用时间来表示（TTM），这是整个中断的全周期时间，如[图 4-2](#ref-example_of_an_outage_mitigation_time_brea)。

<!-- English original
<a id="ref-example_of_an_outage_mitigation_time_brea"></a>
-->

<a id="ref-example_of_an_outage_mitigation_time_brea"></a>

<!-- English original
![Example of an outage mitigation time breakdown](assets/ssre_0402.png)
-->

![中断缓解时间故障的示例](assets/ssre_0402.png)

<!-- English original
<em>Figure 4-2. Example of an outage mitigation time breakdown</em>
-->

<em>图 4-2　中断缓解时间故障的示例</em>

<!-- English original
You might have different metrics, definitions, or thresholds, but all that matters is that your group agrees on the common taxonomy and measures. The agreement on taxonomy is particularly important because if the mitigation event is not agreed upon, we can have disconnects, as some teams could try to disengage before the incident is fully resolved. These become especially critical after the incident to ensure a common taxonomy during the incident review meetings to talk about where there are opportunities for improvements.<a id="ref-idm45637755554440"></a><a id="ref-idm45637755556216"></a>
-->

您可能有不同的指标、定义或阈值，但重要的是您的团队同意共同的分类和措施。分类协议特别重要，因为如果缓解事件未达成一致，我们可能会断开连接，因为一些团队可能会在事件完全解决之前尝试脱离。这些在事件发生后变得尤为重要，以确保在事件审查会议期间有一个共同的分类，以讨论在哪里有改进的机会。<a id="ref-idm45637755554440"></a><a id="ref-idm45637755556216"></a>

<!-- English original
<a id="ref-metrics_review_if_a_metric_falls_in_the_f"></a>
-->

<a id="ref-metrics_review_if_a_metric_falls_in_the_f"></a>

<!-- English original
## Metrics Review: If a Metric Falls in the Forest…
-->

## 审视指标：无人关注的指标有用吗？

<!-- English original
<a id="ref-idm45637755549528"></a>After we had these metrics defined, we brought our engineering leaders together to look at the key metrics that we identified as crucial to drive the virtuous cycle. We then could track how we’re progressing and derive insights and create action plans in areas where we weren’t hitting our goals. After defining and agreeing on metrics, we began collecting and reporting on per-service aggregates of the data to determine how we’re doing, find areas and common themes for improvement, and measure the impact of improvements we made. [Figure 4-3](#ref-sre_metrics_dashboard) shows an example of a dashboard to measure incident and deployment metrics. This allowed us to track metrics trends for our incident response cycle and engineer improvements just the way we engineer features into the product.
-->

<a id="ref-idm45637755549528"></a>在我们定义了这些指标后，我们将我们的工程领导者聚集在一起，研究我们认为对推动良性循环至关重要的关键指标。然后，我们可以跟踪我们的进展情况，并在我们没有实现目标的领域制定行动计划。在定义和就指标达成一致后，我们开始收集和报告每项服务的数据聚合，以确定我们的工作方式，找到需要改进的领域和共同主题，并衡量我们所做的改进的影响。[图 4-3](#ref-sre_metrics_dashboard) 显示了测量事件和部署指标的仪表板示例。这使我们能够跟踪事件响应周期的指标趋势，并按照我们将功能设计到产品中的工程师改进。

<!-- English original
<a id="ref-sre_metrics_dashboard"></a>
-->

<a id="ref-sre_metrics_dashboard"></a>

<!-- English original
![SRE metrics dashboard](assets/ssre_0403.png)
-->

![SRE 指标仪表板](assets/ssre_0403.png)

<!-- English original
<em>Figure 4-3. SRE metrics dashboard</em>
-->

<em>图 4-3　SRE 指标仪表板</em>

<!-- English original
Notice that the incident response metrics we discussed earlier show up here: TTD, TTE, TTF, and TTM, trending by time period, and measured against goals that we had set and agreed on with service owners. If we found data was sparse, had high variability, or had major outliers, we would apply percentiles to the data to normalize it enough. We then could look at the outliers to understand them better and drive the percentiles toward 100%.
-->

请注意，我们之前讨论的事件响应指标显示在此处：TTD、TTE、TTF 和 TTM，按时间周期趋势，并根据我们与服务所有者达成并达成的目标进行衡量。如果我们发现数据稀疏、具有高变异性或具有主要异常值，我们将对数据应用百分位数以使其足够正常化。然后，我们可以查看异常值以更好地理解它们，并将百分位数推向 100%。

<!-- English original
<a id="ref-surrogate_metrics"></a>
-->

<a id="ref-surrogate_metrics"></a>

<!-- English original
## Surrogate Metrics
-->

## 替代指标

<!-- English original
<a id="ref-idm45637755536808"></a><a id="ref-idm45637755541992"></a>If you look closely at the SRE metrics dashboard, you’ll notice a few metrics like Directly Responsible Individual (DRI) hops (how many on-call engineers are needed to resolve an incident) and autodetection (how many incidents are detected via monitoring). These are surrogate metrics, which are submetrics related to the top-level “Time to” metric that are more specific and actionable than the high-level metrics, but don’t by themselves indicate success. We found that using surrogate metrics led to faster, more durable improvements because giving engineering managers specific action items and submetrics was a more effective way to drive action than just telling teams to “do better” and “try harder.”
-->

<a id="ref-idm45637755536808"></a><a id="ref-idm45637755541992"></a>如果您仔细查看 SRE 指标仪表板，您会注意到一些指标，例如直接负责的个人 (DRI) 跳（需要多少值班工程师来解决事件）和自动检测（通过监控检测到多少事件）。这些是替代指标，它们是与顶级“时间到”指标相关的子指标，比高级指标更具体和可操作，但本身并不表明成功。我们发现使用代理指标可以带来更快、更持久的改进，因为向工程经理提供特定的行动项和子指标是推动行动的更有效的方式，而不仅仅是告诉团队“做得更好”和“更努力”。

<!-- English original
<a id="ref-idm45637755540952"></a>Exploring your data is a great way to find surrogate metrics. Looking at TTE as an example, as we investigated incidents with long engagement times, we found factors that correlated with or led to high engagement times, such as engaging many engineers to resolve a single incident. This would occur due to knowledge gaps, instrumentation gaps, or even inconsistent expectations for on-call response. To address this, we added the “#DRIs engaged per bridge” submetric, which lets us see how many DRIs are engaged on any given incident. Having fewer DRIs engaged could still result in a long response time, especially if they don’t engage additional resources when they should. However, when taken together with the TTD and TTE, this is a good indication of how effective our monitoring and diagnostics are at getting the alert to the right responder early.
-->

<a id="ref-idm45637755540952"></a>探索您的数据是查找替代指标的好方法。以 TTE 为例，当我们调查参与时间较长的事件时，我们发现与或导致高参与时间相关的因素，例如让许多工程师与许多工程师一起解决单个事件。这将是由于知识差距、仪器差距甚至对值班响应的不一致期望而发生的。为了解决这个问题，我们添加了“#dris per bridge per bridge”子指标，它让我们可以查看在任何给定事件中使用了多少 DRI。减少使用 DRI 可能仍会导致较长的响应时间，特别是如果他们没有使用额外的资源。然而，当与 TTD 和 TTE 一起服用时，这很好地表明了我们的监测和诊断在及早向正确响应者发出告警方面的有效性。

<!-- English original
<a id="ref-idm45637755539672"></a>Similarly, while working to improve TTD, we noticed that it was 10 times higher when the outage was detected by our customers instead of being caught by monitoring. To measure this, we instrumented the autodetect rate as a surrogate metric for TTD. This doesn’t mean that all autodetect incidents have good TTD, but automated detection is required to get good TTD. As is typical for surrogate metrics, automated detection is necessary, but not sufficient to achieve world-class TTD.
-->

<a id="ref-idm45637755539672"></a>同样，在努力改进 TTD 时，我们注意到当我们的客户检测到中断而不是被监控捕获时，它的数量高出 10 倍。为了衡量这一点，我们将自动检测率作为 TTD 的替代指标进行了检测。这并不意味着所有 AutoDetect 事件都具有良好的 TTD，但需要自动检测才能获得良好的 TTD。与替代指标一样，自动检测是必要的，但不足以实现世界一流的 TTD。

<!-- English original
This is not a complete list of surrogate metrics, but just a few examples to get you started.
-->

这不是替代指标的完整列表，而只是一些让您入门的示例。

<!-- English original
<a id="ref-repair_debt"></a>
-->

<a id="ref-repair_debt"></a>

<!-- English original
## Repair Debt
-->

## 修复债务

<!-- English original
<a id="ref-idm45637755520616"></a><a id="ref-idm45637755524440"></a><a id="ref-idm45637755523336"></a>Some of the best insight we derived during the metrics review came from the post-incident review process. There is a lot of great material out there already, so I’m not going to go deep into how to do a good postmortem (see [“Further Reading”](#ref-further_readings) for a few examples). I’ll skip to what matters most to our metric reviews: every time we identify a bug or improvement opportunity, we log it and track it as a repair. Repair items are technology or process fixes that either prevent an outage from recurring or reduce its duration. Typically, these are broken down into short-term items and long-term items. Short-term items should be rolled out quickly (within a week) and might be a process, a script, or a hotfix. Long-term items are more durable fixes, such as more thorough code fixes (i.e., fixing a class of issue versus an instance of an issue, or fixing a class of issue across multiple product lines), creating broader process change (i.e., building and delivering incident management training across multiple organizations), or building tooling like chat bots or autoescalation/mitigation. Repair items are typically tracked in the same work management system you use for tracking product work items, but what matters is that they are recorded and reportable and distinguishable from standard product backlog.
-->

<a id="ref-idm45637755520616"></a><a id="ref-idm45637755524440"></a><a id="ref-idm45637755523336"></a>我们在指标审查期间获得的一些最佳见解来自事后审查过程。已经有很多很棒的材料，所以我不会深入研究如何做一个好的事后复盘（参见 [“进一步阅读”](#ref-further_readings) 的一些例子）。我将跳过对我们的指标评论最重要的内容：每次我们发现错误或改进机会时，我们都会将其记录下来并将其跟踪为维修。维修项目是防止中断重复出现或缩短其持续时间的技术或过程修复。通常，这些被分解为短期项目和长期项目。短期项目应快速推出（一周内），可能是一个过程、一个脚本或一个修补程序。长期项目是更持久的修复程序，例如更彻底的代码修复（即，解决问题类别而不是问题实例，或跨多个产品线修复一类问题），创建更广泛的流程更改（即，跨多个项目构建和交付事件管理培训组织），或构建聊天机器人或自动升级/缓解等工具。维修项目通常在用于跟踪产品工作项目的同一工作管理系统中进行跟踪，但重要的是它们被记录下来并可与标准产品积压进行区分。

<!-- English original
Tracking repair items lets us incorporate operational debt into the standard engineering process and treat it just like feature work. The diagram in [Figure 4-4](#ref-example_repair_debt_graph) is a good example of what happens when we first began tracking repairs. There is usually an initial spike in debt as we start to expose previously unknown or unfocused repair actions. Then, the team adjusts its practices to incorporate repair debt into its normal rhythm of business, and the repair debt comes down. Tracking repair debt is important because these problems always existed, but until they were tracked, measured, and shared, the engineering team couldn’t take action to improve the service. This helps to provide a signal for the team, together with the error budget, for how to prioritize service reliability work against feature work.
-->

跟踪维修项目让我们将运营债务纳入标准工程流程，并将其视为功能工作。[图 4-4](#ref-example_repair_debt_graph) 中的图表是我们第一次开始跟踪维修时会发生什么的一个很好的例子。当我们开始揭露以前未知或不集中的维修行动时，债务通常会出现最初的飙升。然后，该团队调整其实践，将修复债务纳入其正常的业务节奏，修复债务下降。跟踪修复债务很重要，因为这些问题始终存在，但在跟踪、衡量和共享之前，工程团队无法采取行动来改善服务。这有助于为团队提供信号，以及错误预算，用于如何根据功能工作确定服务可靠性工作的优先级。

<!-- English original
<a id="ref-example_repair_debt_graph"></a>
-->

<a id="ref-example_repair_debt_graph"></a>

<!-- English original
![An example repair debt graph](assets/ssre_0404.png)
-->

![修复债务图的示例](assets/ssre_0404.png)

<!-- English original
<em>Figure 4-4. An example repair debt graph</em>
-->

<em>图 4-4　修复债务图的示例</em>

<!-- English original
<a id="ref-virtual_repair_debt_exorcising_the_ghost"></a>
-->

<a id="ref-virtual_repair_debt_exorcising_the_ghost"></a>

<!-- English original
## Virtual Repair Debt: Exorcising the Ghost in the Machine
-->

## 隐性的修复债务：找出积压的隐患

<!-- English original
<a id="ref-idm45637755527256"></a><a id="ref-idm45637755525672"></a>Not every movie has a Hollywood ending, and we found that not every service saw the fruits of repair item rigor. In some cases, even though repair debt was stable, the reliability month over month wasn’t necessarily getting better. For these services that had stable repair debt but weren’t seeing reliability improvements, we were baffled. Why weren’t they improving if the repair debt was stable and appeared well attended? We dug deep into some of the data that we hadn’t yet curated, did our best Sherlock Holmes impression, and found a surprising insight. Some services weren’t doing a thorough RCA, and as a result they had either low RCA completion rates or RCAs without enough repairs. This meant that the repair items never made it into the backlog and the service didn’t have the opportunity to improve.
-->

<a id="ref-idm45637755527256"></a><a id="ref-idm45637755525672"></a>并非每部电影都有好莱坞的结局，我们发现并非每部服务都能看到维修项目严谨的果实。在某些情况下，尽管修复债务稳定，但月度的可靠性不一定会好转。对于这些有稳定修复债务但没有看到可靠性改进的服务，我们感到困惑。如果修复债务稳定并且看似良好，他们为什么不改善呢？我们深入挖掘了一些我们尚未策划的数据，对福尔摩斯的印象最好，并找到了令人惊讶的见解。一些服务没有进行彻底的 RCA，因此它们的 RCA 完成率低或 RCA 没有足够的维修。这意味着维修项目从未进入积压工作，该服务没有机会改进。

<!-- English original
This brought about a new challenge: how do we measure the quality of a postmortem? Not only do we need to measure whether repair items were getting fixed, we also need to measure whether they were getting created in the first place. Most postmortems include a lot of text describing the problem and what was done to mitigate. We could certainly apply some machine learning to the text and try to parse out intent, but that would take a significant investment and would not be deterministic.
-->

这带来了一个新的挑战：我们如何衡量事后复盘的质量？我们不仅需要衡量维修项目是否得到修复，我们还需要衡量它们是否首先被创建。大多数事后复盘包含大量描述问题的文本以及为缓解所做的工作。我们当然可以对文本应用一些机器学习并尝试解析意图，但这需要大量的投资并且不会是确定性的。

<!-- English original
The simplest solution was sitting right in front of us all along in the form of the “Time to” metrics that we attach to every incident and every postmortem. Any incident that missed a time to detect, engage, or mitigate goal should have a corresponding repair item. This meant that we had to have a taxonomy in the repair process to attach engagement, diagnosis, and detection flags so that we could programmatically extract “missed repair items.” We then used all of the missed repair items to measure what we called “virtual repair debt.”
-->

最简单的解决方案是以我们附加到每个事件和每个事后复盘的“时间到”指标的形式出现在我们面前。任何错过检测、参与或减轻目标的时间的事件都应有相应的维修项目。这意味着我们必须在修复过程中进行分类，以附加参与、诊断和检测标志，以便我们可以以编程方式提取“错过的修复项目”。然后，我们使用所有错过的维修项目来衡量我们所谓的“虚拟修复债务”。

<!-- English original
Visualizing virtual repair debt became a powerful tool to drive improvements. As seen in [Figure 4-5](#ref-repair_virtual_debt_graph), the gray line representing repair debt makes it look like the team is keeping up with the repair debt, but when you add the dotted red line that represents missed repairs, the dark-matter repair items that form virtual debt become glaringly obvious. Virtual debt is particularly important because it represents the corpus of repair items that were never logged and will end up hurting the service down the road. When there is virtual debt, the specific TTD and TTM misses will repeat over and over until they are logged and fixed.
-->

可视化虚拟修复债务成为推动改进的强大工具。如[图 4-5](#ref-repair_virtual_debt_graph)所示，代表修复债务的灰线使团队看起来像是在跟上修复债务，但是当您添加代表错过修复的虚线时，形成虚拟债务的暗物质修复项目变得明显很明显。虚拟债务特别重要，因为它代表了从未记录过的维修项目的语料库，最终会损害未来的服务。当存在虚拟债务时，特定的 TTD 和 TTM 未命中将一遍又一遍地重复，直到它们被记录和修复。

<!-- English original
<a id="ref-repair_virtual_debt_graph"></a>
-->

<a id="ref-repair_virtual_debt_graph"></a>

<!-- English original
![Repair virtual debt graph](assets/ssre_0405.png)
-->

![修复虚拟债务图](assets/ssre_0405.png)

<!-- English original
<em>Figure 4-5. Repair virtual debt graph</em>
-->

<em>图 4-5　修复虚拟债务图</em>

<!-- English original
<a id="ref-real-time_dashboards_the_bread_and_butter"></a>
-->

<a id="ref-real-time_dashboards_the_bread_and_butter"></a>

<!-- English original
## Real-Time Dashboards: The Bread and Butter of SRE
-->

## 实时仪表板：SRE 的面包和黄油

<!-- English original
<a id="ref-idm45637755508232"></a><a id="ref-idm45637755506776"></a><a id="ref-idm45637755505496"></a>Possibly the most important part of metrics review is bringing the metrics and insights into real-time dashboards. Looking at the data monthly or even weekly doesn’t help drive change quickly enough. Every service, every component needs to be able to see in real time where they have work to do, where they are doing well, and where they can improve. This meant creating dashboards that can pivot by service, by manager, even down to the individual engineer who owns the work item.
-->

<a id="ref-idm45637755508232"></a><a id="ref-idm45637755506776"></a><a id="ref-idm45637755505496"></a>指标审查中最重要的部分可能是将指标和见解引入实时仪表板。每月甚至每周查看数据并没有帮助推动变革足够快。每个服务，每个组件都需要能够实时查看他们有工作要做的地方，他们在哪里做得很好，在哪里可以改进。这意味着创建可以通过服务、管理者甚至向拥有工作项目的个人工程师进行枢转的仪表板。

<!-- English original
<a id="ref-learnings_tlsemicolondr"></a>
-->

<a id="ref-learnings_tlsemicolondr"></a>

<!-- English original
## Learnings: TL;DR
-->

## 学习：TL;博士

<!-- English original
If you want to simplify everything from this chapter into a sentence, here it is: measure everything, be relentlessly curious, and don’t be afraid to get dirty and wallow in your data to find the right actions to take. In many cases, getting these insights required hand curating a fair bit of data, but after we understood which metrics mattered, we could then instrument and automate them and help bring visibility to metrics that could help the services get better.<a id="ref-idm45637755499176"></a><a id="ref-idm45637755499592"></a><a id="ref-idm45637755493112"></a><a id="ref-idm45637755496712"></a>
-->

如果您想将本章中的所有内容简化为一个句子，这里就是：衡量一切，保持好奇，不要害怕弄脏并在数据中沉迷于寻找正确的行动。在许多情况下，获得这些见解需要掌握大量数据，但在我们了解了哪些指标很重要之后，我们可以对它们进行分析和自动化，并帮助提高对服务的可见性，从而帮助服务变得更好。<a id="ref-idm45637755499176"></a><a id="ref-idm45637755499592"></a><a id="ref-idm45637755493112"></a><a id="ref-idm45637755496712"></a>

<!-- English original
<a id="ref-further_readings"></a>
-->

<a id="ref-further_readings"></a>

<!-- English original
## Further Reading
-->

## 延伸阅读

<!-- English original
Blameless postmortems:
-->

不指责的复盘：

<!-- English original
- [“Blameless PostMortems and a Just Culture”](https://codeascraft.com/2012/05/22/blameless-postmortems/): John Allspaw, Etsy
- [“Postmortem Action Items: Plan the Work and Work the Plan”](https://www.usenix.org/conference/srecon17americas/program/presentation/lueder): Sue Lueder and Betsy Beyer, Google
- [<em>Beyond Blame—Learning from Failure and Success</em>](http://shop.oreilly.com/product/0636920033981.do): Dave Zwieback
-->

- [“无可指责的事后复盘和公正的文化”](https://codeascraft.com/2012/05/22/blameless-postmortems/)：John Allspaw，Etsy
- [“事后复盘行动项：计划工作和工作计划”](https://www.usenix.org/conference/srecon17americas/program/presentation/lueder)：Sue Lueder 和 Betsy Beyer，Google
- [<em>超越指责——从失败和成功中学习</em>](http://shop.oreilly.com/product/0636920033981.do)：Dave Zwieback

<!-- English original
Using data to derive operational insights:
-->

使用数据来获得运营见解：

<!-- English original
- [“Improving Operations Using Data Analytics”](https://www.oreilly.com/ideas/improving-operations-using-data-analytics): Parviz Deyhim and Arti Garg, Datapipe
- [“Incident Analysis”](https://www.usenix.org/conference/srecon15/program/presentation/lueder): Sue Lueder, Google
- [“Measuring the Success of Incident Management at Atlassian”](https://www.usenix.org/conference/srecon17asia/program/presentation/millar): Gerry Millar, Atlassian
- [“PDA: A Tool for Automated Problem Determination”](https://www.usenix.org/legacy/event/lisa07/tech/full_papers/huang/huang_html/index.html): Hai Huang, Raymond Jennings III, Yaoping Ruan, Ramendra Sahoo, Sambit Sahu, and Anees Shaikh, IBM T.J. Watson Research Center
-->

- [“使用数据分析改进运营”](https://www.oreilly.com/ideas/improving-operations-using-data-analytics)：Parviz Deyhim 和 Arti Garg，DataPipe
- [“事件分析”](https://www.usenix.org/conference/srecon15/program/presentation/lueder)：Sue Lueder，Google
- [“衡量 Atlassian 事件管理的成功”](https://www.usenix.org/conference/srecon17asia/program/presentation/millar)：Atlassian 的 Gerry Millar
- [“PDA：自动问题确定工具”](https://www.usenix.org/legacy/event/lisa07/tech/full_papers/huang/huang_html/index.html)：Hai Huang、Raymond Jennings III、Yaoping Ruan、Ramendra Sahoo、Sambit Sahu 和 Anees Shaikh，IBM T.J. 沃森研究中心

<!-- English original
<a id="ref-idm45637755483112"></a>
-->

<a id="ref-idm45637755483112"></a>

<!-- English original
## Contributor Bio
-->

## 贡献者经历

<!-- English original
Martin Check is a site reliability engineering manager on the Microsoft Azure team. He has worked on large-scale services at Microsoft for 14 years in a variety of roles, including service design and implementation, crisis response, problem management, and even leading teams through the DevOps/SRE transition. Martin is currently working as an SRE manager for global SRE teams, where he continues to leverage data insights to drive SRE improvements.
-->

Martin Check 是 Microsoft Azure 团队的 SRE 管理器。他在 Microsoft 从事大规模服务工作 14 年，担任过各种角色，包括服务设计和实施、危机应对、问题管理，甚至通过 DevOps/SRE 过渡领导团队。Martin 目前担任全球 SRE 团队的 SRE 经理，他继续利用数据洞察力推动 SRE 改进。
