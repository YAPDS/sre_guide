{
  "title": "第三部分　态势感知与持续准备",
  "heading": "第三部分　态势感知与持续准备",
  "weight": 17,
  "translationKey": "sre-2e/08-00-part-iii-situational-awareness-and-continuous-preparedness",
  "original": false,
  "math": false,
  "previous": "07-sre-engagement-models",
  "following": "08-service-level-objectives"
}

> **机器翻译**：本页为机器翻译初稿，部分内容已校订。 [参与人工审校](https://github.com/YAPDS/sre_guide/issues/17)

<!-- English original
# Part III. Situational Awareness and Continuous Preparedness
-->


<!-- English original
<a id="ref-partiii"></a>
-->

<a id="ref-partiii"></a>

<!-- English original
This section shifts our focus from SRE culture and organizing principles to the operational realities of running reliable services. It explores how teams build deep visibility into their systems and establish and evolve practices for managing and learning from inevitable failures.
-->

本节将我们的工作重点从 SRE 文化和组织原则转移到运行可靠服务的业务现实。报告探讨了团队如何在其系统中建立深刻的能见度，并确立和演变管理和学习不可避免的失败的做法。

<!-- English original
The foundation of situational awareness is understanding what “broken” actually means. In [Chapter 8, “Service Level Objectives”](08-Service-Level-Objectives.md#ref-ch08), we update the SLO framework provided in the first edition of this book. This chapter moves beyond SLO basics to describe advanced implementations, such as defining SLOs based on CUJs, handling per-customer SLOs in business-to-business (B2B) environments, and the importance of gathering client-side telemetry.
-->

了解情况的基础在于了解“断裂”的实际意义。在[第 8 章《服务等级目标》](08-service-level-objectives.md#ref-ch08)中，我们更新了本书第一版提供的 SLO 框架。本章超越 SLO 基本描述先进实施，如基于 CUJs 的定义 SLO，在企业对企业（B2B）环境中处理每个客户的 SLO，以及收集客户端遥测的重要性。

<!-- English original
With reliability targets established, teams need the right telemetry to see if they are meeting those targets. [Chapter 9, “Observability and Monitoring”](09-Observability-and-Monitoring.md#ref-ch09), details the industry shift from traditional metrics-focused monitoring to comprehensive observability. It explores how integrating time-series data, logs, traces, and continuous profiling helps manage the exponential complexity of microservices, as well as how intelligent alerting, machine learning, and dynamically generated dashboards can reduce toil and speed up time to mitigation.
-->

随着可靠性目标的确定，各团队需要正确的遥测方法来判断它们是否达到了这些目标。[第 9 章《可观测性与监控》](09-observability-and-monitoring.md#ref-ch09)，详细介绍行业从传统的以衡量为重点的监控转向全面的可观测性。它探索了整合时间序列数据，日志，痕迹，以及连续剖面分析如何帮助管理微服务指数复杂度，以及智能化告警，机器学习，动态生成的仪表板如何可以减少琐务，加快时间到缓解。

<!-- English original
When preventative measures fail and alerts fire, human responders must take control. [Chapter 10, “Incident Management and On-Call”](10-Incident-Management-and-On-Call.md#ref-ch10), describes how to structure sustainable on-call rotations and organize effective incident response. It emphasizes that successful incident management relies not just on technical expertise but on clear coordination roles, structured triage, and effective communication and collaboration. We also touch on how AI is evolving the incident response space.
-->

当预防措施失败和告警火灾时，人类的应变者必须控制。[第 10 章《事件管理与值班》](10-incident-management-and-on-call.md#ref-ch10)，描述如何构建可持续轮值，组织有效事件响应。它强调，成功事件管理不仅取决于技术专长，而且取决于明确的协调作用、结构化的划分以及有效的沟通与合作。我们还谈到 AI 是如何演化事件响应空间的。

<!-- English original
Incident response does not end when the system recovers; outages are learning opportunities. [Chapter 11, “Learning from Incidents”](11-Learning-from-Incidents.md#ref-ch11), revisits core SRE tenets of blameless postmortems and psychological safety, while discussing how these practices have matured over the last decade. It covers topics such as deeper sociotechnical system analysis, customer-centric reviews, and layered assessments that ensure lessons are shared widely across the organization rather than siloed within individual teams.
-->

事件响应 系统恢复后不会结束；服务中断是学习机会。[第 11 章《从事件中学习》](11-learning-from-incidents.md#ref-ch11)，重温核心 SRE 无责复盘和心理安全感的原则，同时讨论过去十年中这些做法如何成熟。报告涵盖诸如更深入的社会技术系统分析、以客户为中心的审查以及层次分明的评估等专题，以确保在全组织广泛分享经验教训，而不是在单个团队内部孤立地分享经验教训。

<!-- English original
Finally, [Chapter 12, “Safety Engineering for SRE with STPA and CAST”](12-Safety-Engineering-for-SRE-with-STPA-and-CAST.md#ref-ch12), challenges the software industry’s traditional reliance on linear root cause analyses and chains of events. This chapter explains how to use Causal Analysis based on Systems Theory (CAST) for retrospective learning, and System-Theoretic Process Analysis (STPA) to proactively identify and eliminate design flaws before an incident occurs. By moving from reactive firefighting to proactive safety engineering, organizations can design systems that safely constrain behaviors and prevent complex failures.
-->

最后，[第 12 章《运用 STPA 和 CAST 开展 SRE 安全工程》](12-safety-engineering-for-sre-with-stpa-and-cast.md#ref-ch12)，挑战软件行业对线性根因分析和事件链的传统依赖。本章解释如何利用基于系统理论（CAST）的 Causal Analysis（英语：Systems Theory （film））进行追溯学习，以及系统理论过程分析（STPA），在事件发生前主动地识别并消除设计缺陷。通过从被动消防转向主动的安全工程，各组织可以设计安全约束行为和防止复杂故障的系统。

<!-- English original
---

[← Previous](07-SRE-Engagement-Models.md) · [Contents](00-00-Contents.md) · [Next →](08-Service-Level-Objectives.md)
-->
