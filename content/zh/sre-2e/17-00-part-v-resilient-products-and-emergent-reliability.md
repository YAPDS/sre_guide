{
  "title": "第五部分　产品韧性与可靠性的涌现",
  "heading": "第五部分　产品韧性与可靠性的涌现",
  "weight": 28,
  "translationKey": "sre-2e/17-00-part-v-resilient-products-and-emergent-reliability",
  "original": false,
  "math": false,
  "previous": "16-data-management",
  "following": "17-designing-for-resilience"
}

> **机器翻译**：本页为机器翻译初稿，部分内容已校订。 [参与人工审校](https://github.com/YAPDS/sre_guide/issues/28)

<!-- English original
# Part V. Resilient Products and Emergent Reliability
-->


<!-- English original
<a id="ref-partv"></a>
-->

<a id="ref-partv"></a>

<!-- English original
While the previous sections focused on establishing healthy teams, maintaining situational awareness, and designing and building infrastructure, this section shifts to the ultimate goal: ensuring that the products we deliver can withstand the unexpected, and that reliability becomes an inherent, automatic property of the systems we build. Drawing heavily on the core philosophy that operations should be treated as a software engineering problem, this part emphasizes that designing for failure and building opinionated platforms are the keys to scaling services securely and efficiently.
-->

前几节的重点是建立健康团队、保持对情况的认识以及设计和建设基础设施，本节则转向最终目标：确保我们交付的产品能够承受意外，可靠性成为我们所建设的系统固有的自动财产。这一部分大量借鉴了业务应作为一个软件工程问题对待的核心哲学，强调设计失败和建设有意见的平台是安全高效地扩大服务的关键。

<!-- English original
We begin with [Chapter 17, “Designing for Resilience”](17-Designing-for-Resilience.md#ref-ch17). While a reliable service consistently meets its SLOs under normal conditions, a *resilient* service is deliberately built to survive and recover from severe, unanticipated adverse conditions. This chapter provides a framework for proactive risk management and system architecture. It explores Google’s core resilience principles, emphasizing the necessity of isolating systems into independent failure domains, managing complex dependencies and fallbacks, and protecting against bad data through strict input validation. It also highlights the operational importance of having generic mitigations readily available—such as traffic drains, version rollbacks, capacity upsizing, and graceful degradation—which equip responders with safe, immediate actions to stabilize an overloaded or failing system without needing to deeply understand the root cause first.
-->

我们从[第 17 章《面向韧性的设计》](17-designing-for-resilience.md#ref-ch17)开始。虽然在正常条件下可靠服务始终满足 SLO，但故意建造*弹性*服务，以生存和从严重，意料之外的不利条件中恢复。本章为积极主动的风险管理和系统架构提供了一个框架。它探索 Google 的核心韧性原则，强调将系统隔离到独立的故障域，管理复杂的依赖性和倒置性，并通过严格的输入验证来防范不良数据的必要性。它还强调了易于获得的通用缓解措施——例如交通排水、回滚版、能力提升和优雅降级——在业务上的重要性，这使反应者能够立即采取安全的行动，稳定超载或失效的系统，而无需深刻理解根本原因第一。

<!-- English original
Building on these architectural principles, [Chapter 18, “Platform Engineering in SRE”](18-Platform-Engineering-in-SRE.md#ref-ch18), details how organizations can scale these best practices. Rather than relying on human gatekeepers, manual reviews, and written policies to ensure reliability, SRE teams build and maintain opinionated production platforms that act as a unified abstraction layer for infrastructure. By providing developers with golden paths—standardized workflows that come with integrated monitoring, safe deployment pipelines, and security guardrails baked in—platforms significantly reduce cognitive load and prevent engineers from reinventing the wheel. This chapter introduces the concept of moving complex reliability capabilities out of individual applications and instead embedding them directly into the shared platform. Ultimately, this approach leads to emergent reliability, ensuring that new systems are reliable, compliant, and secure by default, allowing the business to maximize feature velocity without sacrificing operational stability.
-->

在这些架构原则的基础上，[第 18 章《SRE 中的平台工程》](18-platform-engineering-in-sre.md#ref-ch18)介绍如何在整个组织内推广这些最佳实践。SRE 团队构建并维护一套提供明确约定的生产平台，作为基础设施的统一抽象层，让可靠性逐步落实在平台里，减少对人工审批、手动审查和书面政策的依赖。平台为开发人员提供「黄金路径」，也就是内置监控、安全部署流水线和安全防护措施的标准工作流程。这能减轻开发人员的认知负担，也能避免各团队重复建设。本章介绍怎样把复杂的可靠性能力从各个应用移到共享平台。借助共享平台，新系统默认就能可靠运行，并且满足合规和安全要求。这正体现了涌现的可靠性，也让企业能在维持运维稳定的同时加快功能交付。

<!-- English original
In addition to the material in this part, Google’s SRE website, [*sre.google*](https://sre.google), offers a wealth of resources for building resilient products.
-->

除了这一部分的材料，Google 的 SRE 网站[*SRE.Google*](https://sre.google)为建设具有抗御力的产品提供了丰富的资源。

<!-- English original
---

[← Previous](16-Data-Management.md) · [Contents](00-00-Contents.md) · [Next →](17-Designing-for-Resilience.md)
-->
