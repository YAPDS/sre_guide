{
  "title": "第一部分　理解 SRE 的背景",
  "heading": "第一部分　理解 SRE 的背景",
  "weight": 8,
  "translationKey": "sre-2e/01-00-part-i-sre-in-context",
  "original": false,
  "math": false,
  "previous": "00-08-preface",
  "following": "01-introduction-modeling-what-we-do-and-why"
}

> **机器翻译**：本页为机器翻译初稿，部分内容已校订。 [参与人工审校](https://github.com/YAPDS/sre_guide/issues/8)

<!-- English original
# Part I. SRE in Context
-->


<!-- English original
<a id="ref-parti"></a>
-->

<a id="ref-parti"></a>

<!-- English original
This section provides the foundational background for understanding Site Reliability Engineering (SRE) as it exists today. In the decade since the first edition of this book was published, SRE has evolved from a largely Google-specific methodology into a widespread, mature industry movement. This part of the book sets the stage by defining what modern SRE is, why it represents a strategic business investment, and how our production environments have fundamentally transformed.
-->

本部分介绍理解当今站点可靠性工程（SRE）所需的背景知识。自第一版出版以来的十年间，SRE 已从主要在 Google 内部使用的一套方法发展成广泛而成熟的行业实践。为了给后续讨论打下基础，我们先来了解现代 SRE 是什么，为什么它是一项战略性业务投资，以及生产环境发生了哪些根本性变化。

<!-- English original
In [Chapter 1, “Introduction: Modeling What We Do and Why”](01-Introduction-Modeling-What-We-Do-and-Why.md#ref-ch01), we break down the very name of the discipline—Site, Reliability, and Engineering—to explain how SREs apply a software engineering mindset to operational problems. We propose a modernized hierarchy of production health—which also serves as organizational framing for this book—that emphasizes psychological safety, continuous improvement, and emergent reliability as the true foundations of healthy production systems.
-->

在[第 1 章《引言：如何描述我们的工作及其目的》](01-introduction-modeling-what-we-do-and-why.md#ref-ch01)中，我们逐一解释这门学科名称里的三个词——站点、可靠性和工程，说明 SRE 如何运用软件工程思维解决运维问题。我们提出了一套更新后的生产系统健康度层次模型，全书的结构也以此为依据。该模型强调，心理安全感、持续改进和涌现的可靠性才是生产系统健康运行的真正基础。

<!-- English original
We then examine the business case for SRE in [Chapter 2, “The Value of Reliability”](02-The-Value-of-Reliability.md#ref-ch02). By treating operational management as a software problem rather than a human one, SRE enables sublinear staff scaling and balances feature velocity with system stability. This chapter explores how SRE practices deliver strategic financial value, align product and infrastructure teams, and mitigate the massive direct and opportunity costs of unreliable systems across organizations of all sizes.
-->

接下来，[第 2 章《可靠性的价值》](02-the-value-of-reliability.md#ref-ch02)从业务角度探讨引入 SRE 的理由。SRE 将运维管理视为可以用软件解决的问题，从而让人员规模的增长速度低于业务规模的增长速度，并在功能交付速度和系统稳定性之间取得平衡。本章探讨 SRE 实践如何创造战略性的财务价值，如何使产品团队与基础设施团队的目标保持一致，以及各种规模的组织如何借此减少系统不可靠带来的巨额直接成本和机会成本。

<!-- English original
Finally, [Chapter 3, “Trends in Production”](03-Trends-in-Production.md#ref-ch03), zooms out to examine the broader industry landscape. It explores how cloud computing, the architectural shift from virtual machines to workload-centric containers, and the rise of internal developer platforms have reshaped the baseline expectations for running modern software at scale. This chapter also highlights the transition from measuring reliability via infrastructure metrics to focusing on the actual user experience. It concludes with an overview of the Google production environment, to provide context for readers for references used throughout the book.
-->

最后，[第 3 章《生产环境的发展趋势》](03-trends-in-production.md#ref-ch03)将视角扩展到整个行业。云计算的普及、从虚拟机向以工作负载为中心的容器架构的转变，以及内部开发者平台的兴起，都改变了人们对大规模运行现代软件的基本要求。本章还介绍可靠性衡量方式的变化，即从关注基础设施指标转向关注真实的用户体验。章末概述 Google 的生产环境，帮助读者理解全书多处提到的相关系统。

<!-- English original
---

[← Previous](00-08-Preface.md) · [Contents](00-00-Contents.md) · [Next →](01-Introduction-Modeling-What-We-Do-and-Why.md)
-->
