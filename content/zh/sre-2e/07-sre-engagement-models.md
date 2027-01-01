{
  "title": "第 7 章　SRE 协作模式",
  "heading": "第 7 章　SRE 协作模式",
  "weight": 16,
  "translationKey": "sre-2e/07-sre-engagement-models",
  "original": false,
  "math": false,
  "previous": "06-organizational-structures-for-sre",
  "following": "08-00-part-iii-situational-awareness-and-continuous-preparedness"
}

> **机器翻译**：本页为机器翻译初稿，部分内容已校订。 [参与人工审校](https://github.com/YAPDS/sre_guide/issues/16)

<!-- English original
# Chapter 7. SRE Engagement Models
-->


<!-- English original
<a id="ref-ch07"></a>
-->

<a id="ref-ch07"></a>

<!-- English original
*By Brian Kudzia, Christof Leng, Derek Remund, Michelle Brush, Nevin Lazarus, and Roman Seibel<br> with Carmela Quinito*
-->

*作者：Brian Kudzia、Christof Leng、Derek Remund、Michelle Brush、Nevin Lazarus、Roman Seibel<br>协作者：Carmela Quinito*

<!-- English original
When considering or embarking on the SRE path, it’s paramount to discuss the interactions SRE will have with product development teams. Establishing a clear engagement model with product development teams will not only improve service reliability but will also help foster a healthy collaborative relationship.
-->

考虑或着手执行 SRE 讨论互动关系至关重要 SRE 将拥有产品开发团队。与产品开发团队建立明确的接触模式不仅将改善服务可靠性，而且将帮助促进健康的合作关系。

<!-- English original
This chapter explains:

- What an SRE engagement model is, how to make it successful, and what outcomes to expect
- The various approaches to scoping engagements, the differences between them, and where they might be used
- The differences between SRE for consumer versus enterprise products
- The evolution of SRE engagements at Google, and how we have matured from our previous engagement models to a newer, outcome-focused approach
- The importance of communication and collaboration between SRE and its partners
-->

本章解释：

- SRE 协作模式是什么，如何使其成功，以及预期的结果是什么
- 界定参与范围的各种办法、它们之间的差别以及它们可能用于何处
- SRE 对消费者与企业产品的差异
- SRE 参与在 Google 的演变，以及我们如何从先前的参与模式成熟到更注重成果的新办法
- SRE 与其合作伙伴之间的沟通与合作的重要性

<!-- English original
<a id="ref-ch07_what_is_an_sre_engagement_model"></a>
-->

<a id="ref-ch07_what_is_an_sre_engagement_model"></a>

<!-- English original
<a id="sec-1"></a>
-->

<a id="sec-1"></a>

<!-- English original
## What Is an SRE Engagement Model?
-->

## 什么是 SRE 协作模式？

<!-- English original
An SRE engagement model<a id="ref-sregagmod"></a><a id="ref-engagmods"></a><a id="ref-sitms_engwdevtms"></a><a id="ref-id1446"></a> refers to two things: the process by which SRE teams engage with their partners in product development, and the services SRE teams provide to analyze and improve the reliability of the services those product teams build. In practice, SRE engagement models:

- Define the responsibilities, processes, and principles of the SRE/product development partnership. For SRE to be successful and to fulfill its mission, it is critical to manage expectations on both sides and to provide an interface that optimally supports the work.
- Define how SRE teams decide what to work on. An engagement model that optimally supports this work selection is essential to the success of an SRE function.
- Provide a written reference of these policies to minimize misunderstandings and help resolve conflicts.
-->

一种 SRE 协作模式 <a id="ref-sregagmod"></a> <a id="ref-engagmods"></a> <a id="ref-sitms_engwdevtms"></a> <a id="ref-id1446"></a> 是指两种情况：一种是 SRE 团队与其合作伙伴参与产品开发的过程，另一种是服务 SRE 团队提供，以分析和提高这些产品团队所构建服务的可靠性。实际操作中，SRE 参战模式：

- 界定 SRE/产品开发伙伴关系的责任、进程和原则。为了 SRE 成功并完成任务，必须管理双方的期望，并提供最佳支持工作的接口。
- 定义如何 SRE 团队决定工作内容。最佳支持这项工作选择的接触模式对一个功能的成功至关重要 SRE。
- 提供这些政策的书面参考，以尽量减少误解，帮助解决冲突。

<!-- English original
The SRE engagement model at Google has undergone multiple iterations over the years and continues to evolve to keep pace with changing business needs and lessons learned along the way. This adaptability is critical to maximize SRE’s impact on the business and to keep SRE work as relevant as possible.
-->

SRE 协作模式在 Google 多年来经历了多次迭代，并不断演化，以跟上不断变化的业务需要和沿途汲取的教训。这种适应性对于最大限度地发挥 SRE 对企业的影响，并尽可能保持 SRE 工作的相关性至关重要。

<!-- English original
Regardless of the engagement<a id="ref-id1447"></a><a id="ref-id1448"></a><a id="ref-id1449"></a> model, several principles underpin a successful SRE practice.
-->

不论参与<a id="ref-id1447"></a><a id="ref-id1448"></a><a id="ref-id1449"></a>模式，若干原则都支持成功的 SRE 做法。

<!-- English original
<a id="sec-2"></a>
-->

<a id="sec-2"></a>

<!-- English original
### Shared Understanding of Objectives
-->

### 对目标达成共识

<!-- English original
A successful SRE and development <a id="ref-id1450"></a><a id="ref-id1451"></a><a id="ref-id1452"></a>team partnership starts with a shared understanding of priorities, risks, and trade-offs. Both SRE and development teams care about reliability, performance, and feature velocity, but they play different roles in working toward their common goals. A shared understanding is the foundation for aligning incentives, balancing the viability of short-term and long-term objectives, and ensuring the teams are synchronized in their approach from the beginning.
-->

成功的 SRE 和开发<a id="ref-id1450"></a> <a id="ref-id1451"></a> <a id="ref-id1452"></a>团队伙伴关系始于对优先事项，风险和权衡的共识。SRE 和发展团队都关心可靠性，性能，和特征速度，但它们在努力实现共同目标方面扮演着不同的角色。共同理解是调整奖励措施、平衡短期和长期目标的可行性、确保各团队从一开始就同步行事的基础。

<!-- English original
SRE and product development teams work closely to ensure a deep understanding of the business goals for the product. This partnership helps SRE to effectively engage and articulate how they can help achieve these business outcomes. SREs are well positioned to identify risks to the business. They can help quantify the likelihood and potential impact of those risks, and then work with their development partners to manage and mitigate them.
-->

SRE 和产品开发团队密切合作，确保深入了解产品的商业目标。这种伙伴关系有助于 SRE 有效地参与和阐明它们如何能够帮助实现这些业务成果。SRE 具备识别企业风险的良好条件。它们可以帮助量化这些风险的可能性和潜在影响，然后与发展伙伴合作管理和减轻这些风险。

<!-- English original
<a id="sec-3"></a>
-->

<a id="sec-3"></a>

<!-- English original
### Effective Communication and Collaboration
-->

### 有效沟通与协作

<!-- English original
This<a id="ref-sregagmod_cac"></a><a id="ref-engagmods_cac"></a><a id="ref-sitms_engwdevtms_cac"></a><a id="ref-id1453"></a> close-knit partnership requires effective communication and collaboration. Regular, open channels between SRE, development teams, and leadership are essential. One such channel focuses on formal information exchange, where SREs can talk about the state of the production environment, developers can talk about the state of their applications, and leadership can talk about the state of the business. These types of meetings are vital for increasing awareness of service state and improving operations to help move the organization forward and meet its reliability goals. The information exchange takes place on different timescales, from weekly operations syncs to long-term planning. This partnership model allows engagements to be dynamic and adapt to changing business needs.
-->

这种<a id="ref-sregagmod_cac"></a> <a id="ref-engagmods_cac"></a> <a id="ref-sitms_engwdevtms_cac"></a> <a id="ref-id1453"></a> 紧密的伙伴关系需要有效的沟通与协作。经常的，开放的渠道在 SRE，开发团队，领导之间是必不可少的。其中一条频道主要关注正式的信息交流，SRE 可以谈论生产环境的状态，开发者可以谈论他们的应用状态，领导可以谈论企业状态。此类会议对于提高对服务状态的认识和改善业务，帮助推动本组织前进并实现其可靠性目标至关重要。信息交流在不同的时间范围内进行，从每周业务同步到长期规划。这种伙伴关系模式使参与具有活力，并适应不断变化的业务需要。

<!-- English original
It’s important to note that partnerships are not indefinite and will naturally evolve, concluding when a service has been optimized to a low-maintenance state, its business priority diminishes, or it is decommissioned. An engagement model helps provide clear guidance on how SRE support evolves through the service lifecycle<a id="ref-id1454"></a><a id="ref-id1455"></a><a id="ref-id1456"></a> (design, implementation, launch, operation, deprecation).
-->

需要指出的是，伙伴关系并非无限期，自然会演变，当某项服务被优化到低维护状态时，一种接触模式有助于提供明确的指导，说明 SRE 支持如何通过服务生命周期演变<a id="ref-id1454"></a> <a id="ref-id1455"></a> <a id="ref-id1456"></a>（设计，实施，发布，运行，贬值）。

<!-- English original
<a id="sec-4"></a>
-->

<a id="sec-4"></a>

<!-- English original
### Improved Understanding of Roles
-->

### 加深对角色的理解

<!-- English original
An SRE engagement <a id="ref-id1457"></a><a id="ref-id1458"></a><a id="ref-id1459"></a>model is important for SREs to understand their role, for developers to understand how to work with SRE, and for leadership to understand the purpose and value of SRE. A well-defined engagement model helps SRE be effective and stay true to its mission while reducing organizational friction, ambiguity, and conflict. The clarity provided by a written model can help organizations in the early stages of SRE adoption as well as mature SRE organizations.
-->

SRE 接触 <a id="ref-id1457"></a> <a id="ref-id1458"></a> <a id="ref-id1459"></a>型号对于 SRE 了解其作用，对于开发者了解如何与 SRE 合作，对于领导者了解 SRE 的目的和价值，都很重要。定义明确的参与模式有助于 SRE 有效，并忠实于其任务，同时减少组织摩擦，模糊和冲突。书面模式提供的清晰度有助于各组织在 SRE 通过初期以及成熟的 SRE 组织。

<!-- English original
<a id="sec-5"></a>
-->

<a id="sec-5"></a>

<!-- English original
## The Maturity of SRE Engagements
-->

## SRE 协作的成熟度

<!-- English original
Evolving the way SRE engages is critical to the growing maturity of an SRE organization. There are many aspects to this journey and many ways to assess the health of an engagement. Three dimensions that can be helpful in assessing the maturity of an SRE engagement are intent, impact, and value.
-->

改变参与方式 SRE 对一个 SRE 组织日益成熟至关重要。这场旅程有许多方面，评估参与的健康有许多方法。有助于评估 SRE 项承诺成熟程度的三个层面是意图、影响和价值。

<!-- English original
<a id="sec-6"></a>
-->

<a id="sec-6"></a>

<!-- English original
### The “How”: Intent
-->

### 如何做：意图

<!-- English original
In practice, SRE<a id="ref-sregagmod_mod"></a><a id="ref-engagmods_mod"></a> can be anything from reacting to a constant stream of unexpected crises to proactively establishing long-term reliability practices throughout the development cycle. The mode of engagement that fits best depends on the immediate needs and strategic goals of the organization:
-->

实际上，SRE<a id="ref-sregagmod_mod"></a><a id="ref-engagmods_mod"></a> 从对不断的突发危机作出反应到在整个发展周期内主动建立长期可靠性做法，都可以是任何事情。最适合的参与方式取决于本组织的当前需要和战略目标：

<!-- English original
**Reactive**
-->

**被动响应阶段**

<!-- English original
The primary intent is survival and immediate stability. The focus is on keeping critical systems running. This “firefighting” mode is often a pragmatic and necessary choice for organizations where establishing a baseline of availability is the most crucial, immediate objective.
-->

首要目的是生存和立即稳定。重点是使关键系统持续运行。这种“消防”模式对于确定可用性的基准是最为关键和最直接目标的组织来说，往往是务实和必要的选择。

<!-- English original
**Specialized**
-->

**专业**

<!-- English original
The intent shifts to creating leverage and repeatable success. As the organization grows, it purposefully creates specialized roles and more structured processes. This requires a conscious decision to scale reliability efforts efficiently.
-->

意图转向创造杠杆和可重复的成功。随着本组织的发展，它有意创造专门作用和更结构化的进程。这需要自觉决定如何有效扩大可靠性努力。

<!-- English original
**Integrated**
-->

**综合**

<!-- English original
The intent is to deliver an ecosystem where products are reliable by default as a fundamental business advantage. The organization deliberately integrates SRE principles throughout the entire development lifecycle. The goal moves beyond fixing problems or scaling processes to collaboratively<a id="ref-id1460"></a><a id="ref-id1461"></a> engineering inherently reliable products.
-->

其目的是提供一个生态系统，使产品在默认情况下作为基本商业优势而可靠。该组织在整个发展生命周期中有意将 SRE 原则整合。目标超越了解决问题或缩小进程，而合作<a id="ref-id1460"></a><a id="ref-id1461"></a> 工程本身是可靠的产品。

<!-- English original
<a id="ref-ch07_the_what_impact"></a>
-->

<a id="ref-ch07_the_what_impact"></a>

<!-- English original
<a id="sec-7"></a>
-->

<a id="sec-7"></a>

<!-- English original
### The “What”: Impact
-->

### 做什么：影响

<!-- English original
Most organizations<a id="ref-id1462"></a><a id="ref-id1463"></a> have extremely complex software ecosystems that make gaining a comprehensive understanding of the whole challenging. SRE can deliver significant value by fixing localized problems, but building a company-wide view of the software landscape can unlock new opportunities. SRE should always strive to “look left and right” and deepen its cross-system understanding. This is often harder for product developers, with their highly specialized knowledge of individual systems.
-->

大多数组织<a id="ref-id1462"></a><a id="ref-id1463"></a>拥有极其复杂的软件生态系统，使得全面了解整个软件具有挑战性。SRE 可以通过解决局部问题来提供显著价值，但构建全公司对软件景观的视野可以解锁新的机遇。SRE 应始终努力“看左看右”并加深其跨系统理解。这对于产品开发者来说往往比较困难，因为他们对单个系统具有高度专门化的知识。

<!-- English original
There are two complementary ways for SRE to engage on the impact dimension:
-->

SRE 参与影响层面有两个互补方式：

<!-- English original
**Depth-first**
-->

**深度第一（ 双向）**

<!-- English original
SRE teams focus intensely on the reliability of a single “thing”—a critical service, a specific workflow, or a core piece of infrastructure. Their expertise is deep but narrow.
-->

SRE 各团队集中力量于单一的"某事"——关键服务，特定工作流程，或核心基础设施的可靠性。他们的专长是深厚但狭窄的。

<!-- English original
**Breadth-first**
-->

**面包第一号**

<!-- English original
SRE’s perspective widens to encompass the overall ecosystem. This breadth-first understanding allows teams to identify systemic risks and critical workflows that span multiple components and prioritize addressing the top risks across the product.
-->

SRE 视角拓宽，将整个生态系统都包括在内。这种宽度第一的理解使各团队能够确定涉及多个组成部分的系统性风险和关键工作流程，并优先处理整个产品中的最大风险。

<!-- English original
<a id="sec-8"></a>
-->

<a id="sec-8"></a>

<!-- English original
### The “Why”: Value
-->

### 为何做：价值

<!-- English original
The business value<a id="ref-sregagmod_val"></a><a id="ref-engagmods_val"></a> that SRE delivers can range from a collection of many independent small victories to a broad narrative arc that affects a product or business holistically. We consider three levels here:
-->

SRE 交付的<a id="ref-sregagmod_val"></a> <a id="ref-engagmods_val"></a>的商业价值，从收集许多独立的小胜利到广义的叙述弧，都可以从整体上影响产品或商业。我们在此考虑三个层面：

<!-- English original
**Tactical**
-->

**战术**

<!-- English original
Initially, the business impact is obvious but tactical: “keep the service running.” The justification for SRE is self-evident, especially in smaller organizations.
-->

最初，商业影响是显而易见的，但具有战术性：“保持服务运行 ”。SRE 的理由不言而喻，特别是在较小的组织中。

<!-- English original
**Optimized**
-->

**优化**

<!-- English original
The question shifts to “Where can SRE effort produce the highest business impact?” Achieving this impact drives specialization and focus on the most critical areas.
-->

问题转移到“哪里 SRE 能产生最大的商业影响？” 实现这种影响推动了专业化，并侧重于最关键领域。

<!-- English original
**Strategic**
-->

**战略阶段**

<!-- English original
At the highest level of maturity, SRE aligns directly with business outcomes. The focus moves beyond technical reliability metrics to questions like “How can we ensure that product launches succeed?” or “How can we measure and improve the reliability of the entire customer journey?”
-->

在最成熟的层次上，SRE 直接与业务成果保持一致。重点从技术可靠性衡量标准转移到“我们如何确保产品发布成功？” 或“我们如何衡量和改善整个客户旅程的可靠性？”。

<!-- English original
SRE needs to become a <a id="ref-id1464"></a><a id="ref-id1465"></a>strategically aligned partner to the business to achieve the broadest level of impact.
-->

SRE 需要成为<a id="ref-id1464"></a> <a id="ref-id1465"></a> 与企业的战略结合伙伴，以达到最广泛的影响力水平。

<!-- English original
<a id="ref-ch07_scoping_sre_engagements"></a>
-->

<a id="ref-ch07_scoping_sre_engagements"></a>

<!-- English original
<a id="sec-9"></a>
-->

<a id="sec-9"></a>

<!-- English original
## Scoping SRE Engagements
-->

## 界定 SRE 的协作范围

<!-- English original
In defining an SRE <a id="ref-sregagmod_scp"></a><a id="ref-engagmods_scp"></a>engagement model, the first question to answer is how the following groups communicate and collaborate:

- SREs
- Traditional operators<sup><a id="ref-id1466-marker"></a>[1](#ref-id1466)</sup>
- Developers
- Product managers/owners
-->

在定义 SRE<a id="ref-sregagmod_scp"></a><a id="ref-engagmods_scp"></a> 参与模式时，第一个回答的问题是以下群体如何沟通和协作：

- SRE
- 传统经营者 <sup><a id="ref-id1466-marker"></a>[1](#ref-id1466)</sup>
- 开发者
- 产品经理/所有人

<!-- English original
This will help you determine the scope of an SRE team and which parts of the product development and/or operations organizations it will engage with.
-->

这将有助于您确定一个 SRE 团队的范围，以及它将参与的产品开发和/或业务组织中哪些部分。

<!-- English original
Google’s SRE organization is large and diverse and engages with many different partners. One can find almost every type and scope of SRE engagement at Google. Other organizations have scoped SRE in ways that meet their unique needs. There are a number of [common approaches](https://oreil.ly/WERCB) that can provide a foundation for an SRE practice. Most larger, more mature SRE organizations blend aspects of several of the approaches covered here.

> **Note**
>
> Some of the themes covered in this chapter and [Chapter 6](06-Organizational-Structures-for-SRE.md#ref-ch06)—centralization versus decentralization, SRE/dev collaboration, maturity levels—necessarily overlap. As a mental model to differentiate between the two frameworks:
>
> - Organizational structures <a id="ref-id1467"></a>focus on reporting lines and funding. (Who pays for SRE? Who acts as manager?)
> - Engagement models <a id="ref-id1468"></a>focus on the contract of work. (Does SRE consult? Does SRE take the pager?)
-->

Google 其 SRE 组织规模大，种类繁多，与许多不同的伙伴交往。几乎可以找到 SRE 参与的每一种类型和范围，在 Google。其他组织为满足其独特需要而扩大范围 SRE。有一些[共同办法](https://oreil.ly/WERCB)可以为 SRE 实践提供基础。多数规模较大、更为成熟 SRE 的组织将本文所述若干办法的方面结合起来。

> **注意**
>
> 本章和[第 6 章](06-organizational-structures-for-sre.md#ref-ch06)中涵盖的一些主题——集中化与权力下放，SRE/发展协作，成熟程度——必然重叠。作为区分这两个框架的一种精神模式：
>
> - 组织结构<a id="ref-id1467"></a>侧重于报告关系和供资。（谁支付 SRE？谁是经理？ ）
> - 业务约定模式<a id="ref-id1468"></a> 侧重于工作合同。（SRE 咨询？SRE 是否收听传呼机？。

<!-- English original
<a id="ref-ch07_kitchen_sink"></a>
-->

<a id="ref-ch07_kitchen_sink"></a>

<!-- English original
<a id="sec-10"></a>
-->

<a id="sec-10"></a>

<!-- English original
### Kitchen Sink
-->

### 全包型

<!-- English original
Also known as “everything SRE,” this <a id="ref-id1469"></a><a id="ref-id1470"></a>is often the approach taken by the first or only SRE team in an organization, with an unbounded scope across many services or workflows. That team may act as a unifying force between disparate product development teams and can be a powerful catalyst to shore up lacking standards. However, such a broad scope risks overloading the team and leading to shallow contributions. As demand for SRE outgrows staffing, the kitchen sink approach can become extremely toilsome, causing the team to essentially revert to a traditional operations mode.
-->

也称为“一切 SRE，”这个<a id="ref-id1469"></a><a id="ref-id1470"></a>往往是一个组织的第一个或唯一的 SRE 团队采取的方法，在许多服务或工作流程中都有无限的范围。该团队可作为不同产品开发团队之间的团结力量，并成为支撑缺乏标准的力量催化剂。然而，如此广泛的范围有可能使团队超负荷工作，导致作出浅薄的贡献。由于对 SRE 的需求超过人员配置，厨房水槽方法可能变得极其难以使用，导致团队基本恢复到传统的操作模式。

<!-- English original
Kitchen sink SRE teams are often reactive in nature and may lack strategic impact. They can be breadth-first or depth-first in their scope. A breadth-first approach focuses on high-level contributions across the ecosystem, such as establishing a postmortem process across the company, whereas a depth-first approach focuses on the services that currently have the most issues.
-->

厨房槽 SRE 团队在性质上常常是被动的，可能缺乏战略影响。它们的范围可以是宽度第一，也可以是深度第一。宽度第一办法侧重于整个生态系统的高级别贡献，例如建立全公司事后复盘进程，而深度第一办法侧重于目前存在最多问题的服务。

<!-- English original
<a id="sec-11"></a>
-->

<a id="sec-11"></a>

<!-- English original
### Embedded
-->

### 嵌入型

<!-- English original
SREs can be placed<a id="ref-id1471"></a> directly within product development teams so that they are very hands-on with code and configuration. They may not even hold the title of SRE, but may be developers with a partial or full focus on the reliability dimension of developing and operating the product. This approach enables focused SRE expertise and side-by-side demonstration of SRE practices. Take care to avoid lack of standardization across different teams and make sure to provide opportunities for SREs to mentor their peers.
-->

SRE 可以直接将<a id="ref-id1471"></a>置于产品开发团队内，这样它们就非常亲身操作，具有代码和配置。他们甚至可能不持有 SRE 的名称，但可能是开发者，部分或完全专注于产品的开发和运行的可靠性层面。这种方法使得 SRE 能够有重点地提供专门知识，并边行边示范 SRE 的做法。注意避免不同团队之间缺乏标准化，确保为 SRE 指导同行提供机会。

<!-- English original
This model is useful for starting an SRE function or driving adoption within specific development teams. Embedded SREs are an integrated approach that can drive strategic impact, but they’re inherently depth-first in their scope, which creates the risk of being isolated and not learning about common reliability improvements across the company.
-->

这个模式对于启动一个 SRE 功能或驱动特定开发团队内的采用很有用。嵌入式 SRE 是一种能推动战略影响的综合方法，但它们在范围上具有内在的深度第一，这造成了被孤立的风险，而没有了解整个公司的共同可靠性改进。

<!-- English original
<a id="sec-12"></a>
-->

<a id="sec-12"></a>

<!-- English original
### Product/Application
-->

### 产品或应用型

<!-- English original
A product SRE <a id="ref-id1472"></a>team, one of Google’s more common models, works to improve the reliability of a specific critical product area. This approach provides a clear focus linked directly to business priorities. However, without a unified underlying platform or centralized SRE practice, this structure can lead to duplication of base infrastructure and divergence of practices across product teams as complexity grows, limiting knowledge sharing and mobility. This archetype is often implemented as a specialized team for key user-facing applications with high reliability needs after the foundations of SRE are established. In many cases, embedded SREs from early-stage applications go on to become the founding members of a dedicated SRE team.
-->

一个产品 SRE<a id="ref-id1472"></a>团队，Google 更常见的模型之一，致力于提高特定关键产品领域的可靠性。这种办法明确了与业务优先事项直接相关的重点。然而，如果没有统一的平台或集中 SRE 做法，这一结构可能导致基础基础设施的重复，随着复杂性的增大，限制知识共享和流动性，产品团队的做法也各不相同。这种典型的应用方式常常在 SRE 的基础建立后作为专业团队来实施，用于具有高度可靠性需求的关键用户造型应用。在许多情况下，从早期应用中嵌入 SRE 继续成为一支专注的 SRE 团队的创始成员。

<!-- English original
Scoping SRE around products makes it easier to show direct business value. Product SRE teams typically have cross-system visibility within their product area but can be depth-first silos when viewed from a company-wide perspective.
-->

围绕产品进行范围界定 SRE，使得直接显示业务价值变得更容易。产品 SRE 团队一般在其产品领域内具有跨系统的能见度，但从全公司角度来看，可以成为深度第一的筒仓。

<!-- English original
<a id="sec-13"></a>
-->

<a id="sec-13"></a>

<!-- English original
### Infrastructure
-->

### 基础设施型

<!-- English original
SRE teams that focus <a id="ref-id1473"></a>on underlying infrastructure aim to make other teams’ work faster and easier. In legacy environments, infrastructure SRE may be tightly coupled to an application’s hosting environment, for example through application VMs running on a specific hypervisor platform. The infrastructure provides only a thin abstraction over the underlying hardware. As a result, the team still manages many infrastructure components itself, like a fully configured OS running on a VM. More modern versions of this archetype maintain shared infrastructure services such as Kubernetes clusters along with common components such as CI/CD and monitoring as part of a common production platform.
-->

SRE 团队将<a id="ref-id1473"></a>重点放在基本的基础设施上，目的是使其他团队的工作更快、更容易。在遗留环境中，基础设施 SRE 可能与应用程序的托管环境紧密结合，例如通过应用程序 VMs 运行在特定的超显像平台上。基础设施仅提供细微的抽象，以取代基础硬件。因此，团队仍然自己管理许多基础设施组件，比如一个配置齐全的 OS 运行在 VM 上。这种型号的更现代版本维持共享的基础设施服务，如 Kubernetes 集群，以及共同组件，如 CI/CD，以及作为共同生产平台一部分的监控。

<!-- English original
An infrastructure SRE team that implements a proper platform with a product mindset is effectively a modern platform engineering team, likely made up of both developers and SREs. This approach suits companies with several development teams needing common infrastructure standards. An infrastructure SRE team should reduce the need for SRE staffing elsewhere and provide opinionated solutions that bring best practices to engineering teams. Infrastructure teams help the SRE function to specialize while driving breadth-first impact.
-->

基础设施 SRE 团队执行一个具有产品思维的合适的平台，实际上是一个现代平台工程团队，可能由开发者和 SRE 组成。这种办法适合一些需要共同基础设施标准的开发团队的公司。一个基础设施 SRE 团队应减少在其他地方配置 SRE 人的需要，并提供有意见的解决办法，为工程团队带来最佳做法。基础设施团队帮助 SRE 功能在驱动宽度第一撞击时专门化。

<!-- English original
<a id="sec-14"></a>
-->

<a id="sec-14"></a>

<!-- English original
### Tools
-->

### 工具型

<!-- English original
A tools-focused SRE team<a id="ref-id1474"></a> specializes in building software to help product development counterparts measure, maintain, and improve system reliability, including support and planning systems. If the tools they build are not closely aligned with frontline reliability issues, the team may expend effort solving the wrong problems, potentially increasing toil and overall workload for everyone. A dedicated team with this scope is best suited for organizations requiring highly specialized reliability tooling not readily available as open source or third-party software. In many cases, tool development is completed as part of a shared reliability backlog, not requiring a dedicated team. In larger organizations, a tools-focused SRE team may be tasked with identifying innovations created by individual product SRE teams and then generalizing, building, and supporting them for the business at large. Tools teams help to move away from a reactive mode and establish integrated reliability work throughout the development lifecycle.
-->

一个注重工具的 SRE 团队<a id="ref-id1474"></a>专门建设软件，帮助产品开发对应方测量，维护和提高系统可靠性，包括支持和规划系统。如果它们建立的工具与前线可靠性问题不紧密配合，团队可能会花费精力解决错误的问题，有可能增加琐务和每个人的总体工作量。具有这一范围的专职团队最适合需要高度专业化的可靠性工具的组织，而这种工具并非随时作为公开源码或第三方软件提供。在许多情况下，工具开发是作为共享可靠性积压的一部分完成的，不需要专门的团队。在较大的组织中，一个注重工具的 SRE 团队可能承担着识别单个产品 SRE 团队创造的创新，然后概括，建设，支持这些团队为整个企业服务的任务。工具团队帮助摆脱被动模式，在整个开发生命周期建立综合可靠性工作。

<!-- English original
<a id="sec-15"></a>
-->

<a id="sec-15"></a>

<!-- English original
### Consulting
-->

### 咨询型

<!-- English original
A consulting approach to SRE <a id="ref-id1475"></a>engagement focuses on providing temporary advice and guidance rather than directly changing application code or configuration. It can help scale an existing SRE organization’s positive impact by providing product SRE teams with extra capacity on a temporary basis—perhaps for SLO development, a production readiness review, or to resolve long-running reliability deficits. It may also provide specific niche knowledge or skills that aren’t needed in the long term. This work may be project-based or delivered through an office hours format. A consulting approach is suitable for large, complex companies or for initial part-time staffing. It’s a good way to deliver optimized impact across a broad scope of services and can be proactive or reactive. The main concern with this approach is that consultants may lack sufficient context to offer useful advice, leading to a perception of them being hands-off even when they are capable of significant indirect technical impact.
-->

SRE <a id="ref-id1475"></a> 参与的咨询方法侧重于提供临时建议和指导，而不是直接改变应用代码或配置。它能够帮助扩大一个现有的 SRE 组织的积极效果，为产品 SRE 团队提供临时的额外能力——也许可以用于 SLO 开发，生产就绪评审，或者解决长期存在的可靠性缺陷。也提供长期来说不需要的特长知识或技能。这项工作可能以项目为基础，或以办公时间的形式提供。咨询办法适用于大型、复杂的公司或最初的兼职工作人员。它可以提供最优的影响力，并具有主动或反应性。这种做法的主要关切是，顾问可能缺乏提供有用建议的充分背景，导致人们觉得即使他们能够产生重大的间接技术影响，他们也会被放任不管。

<!-- English original
<a id="sec-16"></a>
-->

<a id="sec-16"></a>

<!-- English original
### Blended
-->

### 混合型

<!-- English original
In reality, many <a id="ref-id1476"></a>organizations benefit from adopting a blended approach in which the type of SRE engagement varies by application or team. In this model, each team’s scope is tailored to the business needs in a particular product area. This approach maximizes collaboration between SRE and its various partners and combines the strengths of the different scoping models. Consider a hypothetical blended example:

- A central SRE function that includes a tools team provides unified production standards, while offering capacity via a consulting model as needed.
- Nascent applications use embedded SREs during development and early production.
- More mature or critical applications rely on dedicated product SRE teams.
- Infrastructure/platform SRE teams own core infrastructure and provide infrastructure SLOs that products can depend on.
- The products use the common infrastructure so that the product SREs can focus on product-specific reliability concerns instead of duplicating infrastructure.
- All SREs enter the company through unified onboarding.
- A chief reliability officer (CRO) advocates for reliability and maintaining standards at<a id="ref-id1477"></a><a id="ref-id1478"></a> the highest level.
-->

实际上，许多<a id="ref-id1476"></a>组织受益于采用混合办法，其中 SRE 参与类型因申请或团队而异。在这个模式中，每个团队的范围都适合特定产品领域的业务需要。这种方法最大限度地加强了 SRE 与其不同伙伴之间的合作，并结合了不同范围界定模型的优势。考虑一个假设的混合例子：

- 包括工具团队在内的一个中心 SRE 功能提供统一的生产标准，同时根据需要通过咨询模式提供能力。
- Nassent 应用在开发及早期生产过程中使用嵌入式 SRE。
- 更成熟或重要的应用依赖于专用产品 SRE 团队。
- 基础设施/平台 SRE 团队拥有核心基础设施，并提供产品可以依赖的基础设施 SLO。
- 产品使用共同基础设施，使产品 SRE 能够专注于针对具体产品的可靠性关切，而不是重复基础设施。
- SRE 全部通过统一上岗进入公司。
- 首席可靠性官（CRO）主张可靠性，并维持最高水平<a id="ref-id1477"></a><a id="ref-id1478"></a>的标准。

<!-- English original
<a id="sec-17"></a>
-->

<a id="sec-17"></a>

<!-- English original
### Scoping Considerations
-->

### 界定范围时的注意事项

<!-- English original
By far the most<a id="ref-sregagmod_scp_impcons"></a><a id="ref-engagmods_scp_impcons"></a> common approach seen in practice<sup><a id="ref-id1479-marker"></a>[2](#ref-id1479)</sup> is the kitchen sink approach, as it can be implemented initially by simply renaming a traditional ops team “SRE.” Sadly, renaming the team is often where the innovation stops. A proper kitchen sink/everything SRE model is actually a logical starting point for organizations looking to leverage their existing knowledgeable people while testing strategies to improve reliability and control toil. However, SREs can end up being on-call for everything and losing their ability to do actual engineering work.
-->

实践<sup><a id="ref-id1479-marker"></a>[2](#ref-id1479)</sup>中最常见的<a id="ref-sregagmod_scp_impcons"></a><a id="ref-engagmods_scp_impcons"></a>是厨房水槽方法，因为最初可以实施的方法是简单地将传统的行动团队改名为“SRE ”。可悲的是，将团队改名为创新停止的地方往往是。适当的厨房水槽/每样东西 SRE 模型实际上是各组织在试图利用他们现有的知识分子的同时测试提高可靠性和控制性的战略琐务的逻辑起点。然而，SRE 最终可能为一切值班，并失去实际从事工程工作的能力。

<!-- English original
The second most common is the embedded approach. Often, the funding and scale do not exist yet to create dedicated application SRE teams for various products, and there is work to be done to resolve toil deficits and implement reliability measurement. Transforming some subset of developers into embedded SREs, possibly with some additional people brought in from outside, such as experienced SREs or engineers new to the discipline who are open-minded, can be a powerful way to start on the path to dedicated SRE while allowing headcount to grow gradually. These embedded SREs likely won’t be the only pager holders for incident response—or at least, they shouldn’t be in order to maintain healthy on-call shifts. The composition of the on-call rotation typically changes as the service moves toward a more dedicated model, often with SRE taking on the bulk of primary incident response while product development teams provide an on-call escalation path for complex business logic issues.
-->

第二个常见的就是嵌入式方法。通常，资金和规模还不足以为各种产品创建专门的应用 SRE 团队，还需要努力解决琐务缺陷，实施可靠性计量。将一些开发者子集转换成嵌入式 SRE，可能还有一些来自外部的额外人员，如经验丰富的 SRE 或学科中新来的工程师，思想开明，可以成为在让人头数逐渐增长的同时，在专用化 SRE 的道路上开始的有力方式。这些嵌入的 SRE 可能不会是唯一一个调用器的事件响应至少他们不应该为了保持健康值班换班。轮值的构成一般随着服务向更专用的模式发展而变化，往往有 SRE 承担了初级事件响应的大部分，而产品开发团队则为复杂的业务逻辑问题提供了值班升级路径。

<!-- English original
A similar rollout strategy based on renaming roles also exists for the infrastructure model, making it another common early approach to implementing SRE. The key to this being effective is to instill a product mindset and focus on the infrastructure through the SRE lens of providing reliable services, not just compute.
-->

基础设施模式也存在基于重命名作用的类似推出战略，使其成为另一种共同的早期实施办法 SRE。这样做有效的关键在于通过 SRE 提供可靠服务，而不仅仅是计算，灌输产品思维，并注重基础设施。

<!-- English original
The nature of the existing service architecture may influence the choice of scoping approach. An organization with a few bespoke, monolithic services may gravitate more toward a vertically integrated product approach, whereas an environment of highly uniform microservices may favor a stronger use of infrastructure teams.
-->

现有服务架构的性质可能影响范围界定办法的选择。一个有少数发言权、单一服务的组织可能更倾向于纵向一体化的产品方法，而高度统一的微观服务环境则可能有利于更多地利用基础设施团队。

<!-- English original
An organization might start out with just one or two archetypes implemented, but the archetypes should evolve over time. SRE is there to serve the business, not the other way around, and the model adopted should reflect both the business priorities and the values of healthy on-call, toil control, blamelessness, and so forth (for more information on these topics, see [Chapter 4](04-The-Cultural-Context-of-SRE.md#ref-ch04)). As the SRE function grows and matures, building a mix of product teams supported by infrastructure or tooling teams makes sense. The product-oriented SRE teams provide the best business alignment, while the other teams mitigate the risk of tool and knowledge silos.
-->

一个组织可能只从一个或两个典型的开始，但典型的形态应该随时间而演变。SRE 是用来为企业服务，而不是相反的，所采用的模式应该既反映企业的优先顺序，又反映健康的值班，琐务控制，无责无咎等价值（关于这些主题的更多信息，见[第 4 章](04-the-cultural-context-of-sre.md#ref-ch04)。随着 SRE 功能的成长和成熟，在基础设施或工具团队的支持下，构建一批产品团队组合是有意义的。面向产品的 SRE 团队提供最佳的业务协调，而其他团队则减轻工具和知识仓的风险。

<!-- English original
Dynamic engagement scoping is preferable to static approaches—otherwise, there is a risk of a drift toward misalignment with product requirements over time. The periodic reevaluation of an SRE engagement allows, and even encourages, the scope to change with an application’s maturity, reliability needs, and level of <a id="ref-id1480"></a><a id="ref-id1481"></a>success.
-->

动态参与范围界定比静态办法更为可取，否则，有可能随着时间的推移而与产品要求不一致。SRE 参与的定期重新评估允许甚至鼓励以应用的成熟度、可靠性需要和<a id="ref-id1480"></a><a id="ref-id1481"></a>成功程度来改变范围。

<!-- English original
<a id="sec-18"></a>
-->

<a id="sec-18"></a>

<!-- English original
## SRE for Consumers Versus Enterprises
-->

## 面向消费者和企业的 SRE 有何不同

<!-- English original
Core SRE principles <a id="ref-id1482"></a><a id="ref-id1483"></a>and practices are applicable to any product, but SREs engage slightly differently depending on whether it is a consumer or enterprise product. Google is active both in the consumer and enterprise spaces and uses its common SRE engagement model for both. However, there are nuances that need to be considered due to the different needs of these user segments. To illustrate how and why, let’s define what we mean by consumer and enterprise:
-->

SRE 核心原则<a id="ref-id1482"></a><a id="ref-id1483"></a>和做法适用于任何产品，但 SRE 因其是消费者产品还是企业产品而略有不同。Google 在消费者和企业空间都活跃，并使用其共同的 SRE 协作模式，两者都使用。然而，由于这些用户部分的不同需求，有些细微之处需要考虑。为了说明如何和为什么，让我们来界定消费者和企业的含义：

<!-- English original
**Consumer**
-->

**消费者**

<!-- English original
Products <a id="ref-con_engmod"></a>that are marketed to individuals directly. The buyer is the user.<sup><a id="ref-id1484-marker"></a>[3](#ref-id1484)</sup>
-->

直接向个人销售的产品<a id="ref-con_engmod"></a>。买方是用户。<sup><a id="ref-id1484-marker"></a>[3](#ref-id1484)</sup>

<!-- English original
**Enterprise**
-->

**企业**

<!-- English original
Products<a id="ref-entprd_engmod"></a> that are marketed to companies or organizations. The buyer is typically a high-level decision maker, like the chief technology officer (CTO) or a committee, not the direct users.<sup><a id="ref-id1485-marker"></a>[4](#ref-id1485)</sup>
-->

产品<a id="ref-entprd_engmod"></a>，向公司或组织销售。买方一般是高级别决策者，如首席技术官员（CTO）或委员会，而不是直接用户。<sup><a id="ref-id1485-marker"></a>[4](#ref-id1485)</sup>

<!-- English original
With consumer products, the users tend to have many choices and the freedom to move to competitors. Customer numbers may be measured in millions or even billions. This level of scale means the business has to optimize for margins and volume. Scalability is an ongoing challenge as user adoption increases.
-->

有了消费品，用户往往有很多选择，有向竞争者移动的自由。客户人数可能以数百万甚至数十亿计。这一规模水平意味着企业必须优化利润率和量。随着用户的采用增加，可扩展性是一个持续的挑战。

<!-- English original
With enterprise products, the buying process is lengthy, involving contract negotiations. The company optimizes its business around large customer deals with a concentration of revenue. As such, growth tends to be more controlled, and the business depends on keeping critical large customers. Relationships and trust are of utmost importance.
-->

与企业产品相比，购买过程很长，涉及合同谈判。公司围绕大客户优化业务，处理收入集中。因此，增长往往受到更多的控制，而企业则依赖于保持重要的大型客户。关系和信任至关重要。

<!-- English original
When SREs are focused on problems at scale, as is often the case with consumer products, they tend to rely on metrics and standard practices to manage system reliability because these approaches provide the greatest return on investment. When SREs are focused on relationships and trust, as is commonly the case with enterprise products, they have to adopt more tailored, customer-specific approaches. This setup changes some aspects of how SREs engage.
-->

SRE 注重规模问题，消费者产品往往如此，往往依靠衡量标准和标准做法来管理系统可靠性，因为这些方法提供了最大的投资收益。SRE 注重关系和信任时，如企业产品通常的情况，它们必须采用更适合客户具体情况的更有针对性的方法。这种设置改变了 SRE 如何参与的一些方面。

<!-- English original
<a id="sec-19"></a>
-->

<a id="sec-19"></a>

<!-- English original
### Engagement Commonalities
-->

### 协作的共同点

<!-- English original
Both enterprise and consumer product SREs engage <a id="ref-id1486"></a>in partnerships with their respective development teams. They drive reliability outcomes and provide foundational offerings such as SLOs and incident management. Both groups share objectives relating to building [generic mitigations](https://oreil.ly/F334I), improving change management practices, and limiting blast radius. However, the specific outcomes and implementations may differ due to differences in how their businesses operate.
-->

企业和消费品 SRE 与<a id="ref-id1486"></a>公司合作，与各自的开发团队合作。它们驱动可靠性结果，并提供基础性供品，如 SLO 和事件管理。两个团队都拥有与建筑物[一般性缓解措施](https://oreil.ly/F334I)、改进变革管理做法和限制影响范围有关的目标。然而，由于企业运作方式的不同，具体结果和执行可能有所不同。

<!-- English original
This doesn’t mean consumer-focused SREs never incorporate the practices from enterprise-focused SREs, or vice versa. They do. However, even the shared practices often vary slightly in implementation.
-->

这并不意味着以消费者为重 SRE 绝不包括以企业为重 SRE 的做法，反之亦然。他们有然而，即使是共同的做法，实施中也往往略有不同。

<!-- English original
Some products are marketed to both consumers and enterprise customers. Videoconferencing, email, file sharing, and messaging products are good examples. In these cases, SREs may use a combination of both approaches to deliver a reliable experience for all customers.
-->

有些产品向消费者和企业客户销售。视频会议、电子邮件、文件共享和通讯产品就是很好的例子。在这种情况下，SRE 可以使用两种方法的组合，为所有客户提供可靠的经验。

<!-- English original
<a id="sec-20"></a>
-->

<a id="sec-20"></a>

<!-- English original
### Engagement Differences
-->

### 协作的差异

<!-- English original
In consumer products, SRE engagements <a id="ref-sit_consvent_diffs"></a>follow the business model, prioritizing outcomes that optimize for margin and volume. The SRE team focuses on the parts of the product where the numbers say it is needed the most. However, in enterprise products, the degree of investment in the long-term relationship means a single customer’s trust is just as critical as any SLO. SREs in enterprise companies must adopt a nuanced understanding of reliability. For example, they may have to respond when customers’ workloads are broken, even when the system is running well within its SLOs. They may also have to design deployment strategies that prevent changes during times that are critical business opportunities for customers: for example, Black Friday for retail customers and New Year’s Eve for social media customers. They may even favor weekend rollouts for traditional nine-to-five businesses. This affects how they approach their SRE offerings and outcomes.
-->

在消费品中，SRE 业务<a id="ref-sit_consvent_diffs"></a> 遵循业务模式，优先注重对利润和数量进行优化的结果。SRE 团队关注产品中数字说最需要的部分。然而，在企业产品中，长期关系的投资程度意味着单一客户的信任与任何客户一样重要 SLO。SRE 企业公司必须对可靠性采取细微理解。例如，当客户工作量被打破时，即使系统运行良好，它们也可能必须做出反应 SLO。可能还要设计部署策略，防止在对客户来说至关重要的商业机会的时期发生改变：例如，零售客户的黑色星期五和社交媒体客户的除夕节。他们甚至可能赞成为传统的 9-5 个企业推出周末产品。这影响到他们如何对待他们 SRE 提议和结果。

<!-- English original
<a id="sec-21"></a>
-->

<a id="sec-21"></a>

<!-- English original
#### SLOs and error budgets
-->

#### SLO 与错误预算

<!-- English original
SLOs and error budgets <a id="ref-slo_consengcons"></a><a id="ref-erbud_consengcons"></a><a id="ref-bud_consengcons"></a>are more effective in consumer environments because the business relies on large volumes of customers interacting with the product. SREs sometimes complement the SLO-based approach with external sentiment analysis, for example using Google search trends or social media posts as a signal to detect customer dissatisfaction.
-->

SLO 和错误预算 <a id="ref-slo_consengcons"></a> <a id="ref-erbud_consengcons"></a> <a id="ref-bud_consengcons"></a> 在消费者环境中更有效，因为企业依赖于大量客户与产品互动。SRE 有时会用外部情绪分析来补充基于 SLO-的方法，例如使用 Google 搜索趋势或社交媒体帖子作为信号来检测客户的不满。

<!-- English original
In enterprise environments, SREs have to respond to some single customer reports the same way as with large outages because the loss of trust from one big customer can have an outsized impact on the business. [Hyrum’s law](https://www.hyrumslaw.com) further complicates the definition of reliability in enterprise products:

> With a sufficient number of users of an API, it does not matter what you promise in the contract: all observable behaviors of your system will be depended on by somebody.
-->

在企业环境中，SRE 必须响应一些单一客户报告的方式与大服务中断相同，因为一个大客户失去信任会对业务产生超大的影响。[赫鲁姆的法律](https://www.hyrumslaw.com) 使企业产品可靠性的定义更加复杂：

> 足够多的用户使用 API，这与你承诺的合同无关：你系统的所有可观察行为都将由某人来决定。

<!-- English original
Customers of an enterprise service often rely on undocumented or implicit guarantees of system performance and product behavior. Enterprise customers care that the system is predictable and dependable. Unfortunately, customer-impacting behavior changes are difficult to detect via traditional SLOs because they require monitoring the business logic, not just system metrics. Additionally, exhaustive monitoring of the business logic is not practical due to the number of possible flows through the code. As such, SREs tend to have to focus on a subset of critical journeys through the system.
-->

企业服务的客户往往依赖系统性能和产品行为的无证或隐含保证。企业客户关心的是，该系统是可以预测的，可靠的。不幸的是，影响客户的行为变化很难通过传统 SLO 来检测，因为它们需要监控业务逻辑，而不仅仅是系统度量。此外，由于代码可能流量很多，因此对业务逻辑进行详尽的监控并不实际。因此，SRE 往往必须专注于通过系统的关键旅程的子集。

<!-- English original
For the most critical product behaviors, probers that generate synthetic traffic and mimic customer behavior can improve issue detection, but they have limitations. Covering the full set of potential behaviors would require covering all possible flows through the system, and since the customer base is smaller in enterprise products, too much synthetic traffic runs the risk of drowning out signals of real customer pain. As such, enterprise SREs often incorporate support cases as an incident<a id="ref-id1487"></a><a id="ref-id1488"></a><a id="ref-id1489"></a> detection signal.
-->

对于最关键的产品行为，产生合成流量和模仿客户行为的探测器可以改进问题检测，但它们有局限性。涵盖所有潜在行为都需要涵盖系统的所有可能流量，由于企业产品中的客户基础较小，过多的合成流量有可能淹没真正客户疼痛的信号。因此，企业 SRE 经常将支持案例作为事件<a id="ref-id1487"></a> <a id="ref-id1488"></a> <a id="ref-id1489"></a> 检测信号纳入其中。

<!-- English original
<a id="ref-ch07_incident_management"></a>
-->

<a id="ref-ch07_incident_management"></a>

<!-- English original
<a id="sec-22"></a>
-->

<a id="sec-22"></a>

<!-- English original
#### Incident management
-->

#### 事件管理

<!-- English original
The incident management <a id="ref-id1490"></a>practices discussed in [Chapter 10](10-Incident-Management-and-On-Call.md#ref-ch10) apply to both enterprise and consumer services. However, in enterprise contexts, trust in the long-term partnership is most essential, whereas in consumer contexts, the speed of mitigation is the most critical concern, because user happiness and retention are tied to service availability. SREs supporting consumer services decide how urgently to respond and how much risk to take to resolve the outage based on numbers: percentage of impacted customers, drops in traffic, or changes in revenue-impacting measurements such as sales or sign-ups. Incident response becomes a “mitigate first, ask questions later” process.
-->

[第 10 章](10-incident-management-and-on-call.md#ref-ch10)所讨论的事件管理 <a id="ref-id1490"></a>做法适用于企业和消费者服务。然而，在企业背景下，对长期伙伴关系的信任是最重要的，而在消费者背景下，减缓速度是最关键的关切，因为用户的幸福和保留与服务是联系在一起的可用性。SRE 支持消费者服务根据以下数字决定如何紧急应对和需要承担多大风险来解决服务中断：受影响客户的百分比、流量下降或销售或注册等影响收入的计量变化。事件响应 成为“先提出问题，后提出问题”的过程。

<!-- English original
With enterprise products, the definition of an outage is more subjective, requiring that on-callers have more business context and understanding of specific customer needs. SREs must triage whether a change in system behavior should be treated like an outage, often even when the system is within its SLOs, and due to the relationship management aspects of enterprise engagements, they typically take a “communicate to the customer first, mitigate second,” approach. In very large companies, this may mean informing customer account managers, support engineers, and even customers directly to support them throughout the outage. Having dedicated responders who own making sure there is clear customer communication is critical. Of course, speed of mitigation is still important, but enterprise customers want to be well informed during the process.
-->

对于企业产品，服务中断的定义比较主观，要求待召人员有较多的商业背景，对特定客户需求有更深的理解。SRE 必须分辨系统行为变化是否应当像服务中断一样对待，即使系统处于 SLO 之内，也常常如此，由于企业业务约定中的关系管理方面，它们通常采取"先向客户传达，后缓解，"的方法。在非常大的公司中，这可能意味着通知客户账户经理，支持工程师，甚至客户在整个过程中直接支持服务中断。拥有专职的应对人员，确保客户有明确的沟通，这一点至关重要。当然，减缓速度仍然很重要，但企业客户希望在这一过程期间了解情况。

<!-- English original
<a id="sec-23"></a>
-->

<a id="sec-23"></a>

<!-- English original
#### Generic mitigations
-->

#### 通用缓解措施

<!-- English original
Enterprise-focused SREs may <a id="ref-id1491"></a>find mitigation is more difficult because the customers’ unique and specific tolerances for risk must be considered. Additionally, as mentioned earlier, enterprise customers may expect behavior-breaking changes to be treated as full-scale outages, making many common generic mitigations ineffective: you can’t restart the job, add more capacity, or migrate the workload to resolve the issue.
-->

以企业为重点的 SRE 可能<a id="ref-id1491"></a>发现缓解更困难，因为必须考虑客户对风险的独特和具体的容忍度。企业客户可能期望行为突破的改变被当作全面服务中断，使得许多通用的缓解措施无效：你不能重新开始工作，增加能力，或转移工作量来解决问题。

<!-- English original
If the change was recent, rolling it back is still the best option, even if the change is working as designed. However, when dealing with a smaller number of very important customers, the behavior-breaking change may go unnoticed for weeks or months before a customer triggers it. At this point, it could be unsafe to roll it back because other customers are now depending on the new behavior. In these cases, SREs must find a quick way to alleviate the pain for the customer experiencing the problem, without causing problems for other customers. This requires a deep understanding of the customers’ needs so that a surgically precise solution can be implemented. One proactive solution is to build the architecture such that large customers are isolated architecturally, allowing safe and tailored mitigations.
-->

如果修改是近期的，那么回滚仍然是最佳的选择，即使修改是按设计效果的。然而，当与数量较少的非常重要的客户打交道时，行为突破的改变可能会在客户触发之前被忽略数周或数月。此时，将它倒回可能不安全，因为其他客户现在都取决于新的行为。在这种情况下，SRE 必须找到快速的方法来缓解遇到问题的客户的痛苦，而不会给其他客户带来问题。这需要深入了解客户的需求，以便实施一个外科精确的解决办法。一个积极主动的解决办法是，建造大型客户在建筑上孤立的建筑，从而能够安全和量身定制地减轻影响。

<!-- English original
<a id="sec-24"></a>
-->

<a id="sec-24"></a>

<!-- English original
#### System design
-->

#### 系统设计

<!-- English original
Both consumer and <a id="ref-id1492"></a>enterprise SREs drive outcomes to improve the overall system design, partnering with development teams to ensure that the architecture contains failure domains that help limit the blast radius and severity of outages. The key difference is that consumer product SRE design decisions tend to focus on sharding by groups of users or gracefully degrading functionality. These architectural decisions are often hidden from customers.
-->

消费者和<a id="ref-id1492"></a>企业 SRE 都推动成果改进整体系统设计，与开发团队合作，确保架构包含有助于限制服务中断影响范围和严重性的各种故障域。关键区别在于消费品 SRE 设计决定往往注重于用户群体磨损或优雅的贬低功能。这些建筑决策往往被客户隐藏。

<!-- English original
In enterprise systems, however, it is often unacceptable for the system to fail for even a single customer. Each customer’s business relies on the system being available, so the stakes are higher than for a typical consumer service. Additionally, enterprise customers might not be tolerant of the graceful degradation of a system behavior if their business depends on that behavior. Because of this, enterprise products often expose customer-facing failure domains, allowing customers more control over how they handle failures. For example, customers may build their own fallback systems. As such, some architecture decisions are driven by reasoning about customers’ resilience <a id="ref-id1493"></a>capabilities.
-->

然而，在企业系统中，即使一个客户也失败，这往往是不可接受的。每个客户的业务都依靠该系统，因此，与典型的消费者服务相比，其利益更大。此外，企业客户如果业务依赖于某一系统行为，可能无法容忍其优雅降级。因此，企业产品往往暴露出客户面前的故障域，让客户对如何处理失败有更多的控制。例如，客户可能建立自己的倒置系统。因此，一些架构决定是由关于客户韧性<a id="ref-id1493"></a>能力的推理驱动的。

<!-- English original
<a id="sec-25"></a>
-->

<a id="sec-25"></a>

<!-- English original
### Organizing Teams
-->

### 团队组织方式

<!-- English original
In consumer products, SRE<a id="ref-id1494"></a><a id="ref-id1495"></a><a id="ref-id1496"></a> teams have some flexibility in how they organize—for example, by customer experience or by service boundaries. Often the engineering work and incident response aligns with the system architecture. Teams can also engage across multiple similar services, assuming they share a common production platform and the engineering challenges are similar.
-->

在消费品方面，SRE<a id="ref-id1494"></a><a id="ref-id1495"></a><a id="ref-id1496"></a>团队在组织方式上有一定的灵活性——例如，根据客户的经验或服务范围。往往工程工程和事件响应与系统架构保持一致。团队也可以参与多个类似服务，前提是他们共享一个共同的生产平台，工程挑战也相似。

<!-- English original
Ultimately, in enterprise environments, SRE spends more time on customer-specific efforts. As such, the teams need to be sufficiently staffed to be able to learn about and address the challenges of key customers. Since customers don’t care about organizational boundaries, enterprise SRE teams generally work best when aligned in a way that reflects how the customer experiences the product, not service boundaries. For example, all services related to authentication and access could be bundled, instead of grouping them by frontend and backend services. This setup allows teams to more quickly address customer-impacting issues with engineering efforts and incident response, and it<a id="ref-id1497"></a><a id="ref-id1498"></a> aligns with how their partners are organized.
-->

最终，在企业环境中 SRE 将更多的时间用于针对客户的努力。因此，这些团队需要有足够的工作人员，以便能够了解和应对关键客户的挑战。由于客户并不关心组织界限，企业 SRE 团队一般在调整时能反映客户体验产品的方式，而不是服务界限，效果最好。例如，所有与认证和访问有关的服务都可以捆绑，而不是通过前端和后端服务将其分组。这种设置使团队能够更快地通过工程努力解决影响客户的问题事件响应，并且它<a id="ref-id1497"></a><a id="ref-id1498"></a>与合作伙伴的组织方式保持一致。

<!-- English original
<a id="ref-ch07_the_evolution_of_google_sre_s_engagement_model"></a>
-->

<a id="ref-ch07_the_evolution_of_google_sre_s_engagement_model"></a>

<!-- English original
<a id="sec-26"></a>
-->

<a id="sec-26"></a>

<!-- English original
## The Evolution of Google SRE’s Engagement Model
-->

## Google SRE 协作模式的演变

<!-- English original
While understanding which <a id="ref-id1499"></a>approach to SRE fits best in a given organization helps to scope the engagement of an SRE team, it is not yet a concrete implementation of an engagement model. In this section, we are going to look at how Google’s SRE engagement evolved to cover the needs of a large organization that uses a common engagement model framework to cover the full spectrum of different scopes.
-->

虽然了解<a id="ref-id1499"></a>对 SRE 的处理方式在某一组织中最适合哪一种，有助于扩大 SRE 团队的参与范围，但目前尚未具体实施参与模式。将研究 Google 的 SRE 参与是如何演变的，以满足一个使用共同参与模式框架涵盖所有不同范围的大型组织的需求。

<!-- English original
SRE originated in Google’s production team in 2003, which consisted of seven engineers at the time. It was essentially a kitchen sink model. The “S” in SRE reflected the team’s straightforward mission: “to keep the site (*google.com*) up.” As discussed previously, this approach can be considered relatively reactive and tactical. As the company grew rapidly and the discipline matured, SRE expanded to dozens and eventually hundreds of teams. Its role diversified, and so did the scope of engagement, extending to product, infrastructure, and tools teams. Some teams began offering consulting services or temporarily embedding SREs in product development as part of their engagement model. Meanwhile, the centralized SRE organization became increasingly specialized, breadth-first, and optimized in its impact. Over the more than two decades of Google SRE’s existence, the engagement model has continued to evolve and mature, striving for a more integrated approach and strategic business impact.
-->

SRE 源于 2003 年的 Google，由当时的 7 名工程师组成的生产团队。基本上是一个厨房水槽模型。“S”在 SRE 中反映了团队的直截了当的任务：“使网站（*google.com*）保持高水平。”如前所述，这一方法可以被视为相对被动和战术性。随着公司迅速发展，学科逐渐成熟，SRE 扩展到数十支，最终达到数百支队伍。其作用是多样化的，参与范围也多样化，扩展到产品、基础设施和工具团队。一些团队开始提供咨询服务或暂时嵌入 SRE 产品开发，作为其参与模式的一部分。与此同时，中央集权 SRE 组织也变得日益专业化，广度第一，并优化了影响。在 GoogleSRE 存在 20 多年的时间里，参与模式不断演变和成熟，努力争取更加综合的方法和战略性的业务影响。

<!-- English original
Google originally used a strict onboarding process for SRE, production readiness reviews (PRRs). This model later evolved to a more nuanced approach with multiple engagement tiers. The third and current iteration of Google SRE’s engagement model shifted the focus to business outcomes instead of services. Each approach has its value and limitations. While Google SRE has moved away from a strict PRR model and tiered engagements, they can still be a great fit for organizations with different needs on their own unique SRE journeys. We’ll discuss all three of them here, as well as why Google SRE changed its approach over time.
-->

Google 最初使用严格的登机流程，用于 SRE，生产就绪评审（PRRs）。这个模式后来演变为一种具有多个参与层次的更细微的处理方式。GoogleSRE 的第三代和目前的迭代模式将重点转移到业务成果而不是服务上。每一种方法都有其价值和局限性。虽然 Google SRE 已经摆脱了严格的 PRR 模式和分级参与，但它们仍然可以非常适合在自己独特的 SRE 旅程中有不同需求的组织。以及为何 GoogleSRE 会随着时间推移而改变其做法。

<!-- English original
<a id="sec-27"></a>
-->

<a id="sec-27"></a>

<!-- English original
### The Early Engagement Model (PRRs)
-->

### 早期协作模式（生产就绪评审）

<!-- English original
Initially, SRE at <a id="ref-sit_prr"></a><a id="ref-prrs"></a><a id="ref-prodrevws"></a>Google offered a binary engagement model: a service was either “SRE-supported” or not. The transition was gated by a production readiness review.<sup><a id="ref-id1500-marker"></a>[5](#ref-id1500)</sup> It was a depth-first approach, without a lot of gray areas. Services without SRE support were designed, implemented, and operated by their development teams—the “you build it, you run it” model. Only the most business-critical services received SRE treatment, and SRE engagement came as a package of many responsibilities: primary on-call, writing postmortems, design support, engineering project work to increase the reliability of the application and its infrastructure, monitoring, automation, release engineering, and capacity planning, among other things.
-->

最初，SRE at <a id="ref-sit_prr"></a><a id="ref-prrs"></a><a id="ref-prodrevws"></a>Google 提供了二进制的接触模式：一种服务要么得到“SRE- 支持，要么得不到支持。过渡通过生产就绪评审入门。 <sup><a id="ref-id1500-marker"></a>[5](#ref-id1500)</sup> 这是一种深度第一的方法，没有很多灰色区域。缺乏 SRE 支持的服务是由他们的开发团队设计、实施和运营的——“你建造，你运行”模式。只有最关键的业务服务得到了 SRE 处理，SRE 参与是作为许多责任的一揽子：初级值班，写事后复盘，设计支持，工程项目工作以提高应用及其基础设施的可靠性，监控，自动化，放行工程，以及容量规划等等。

<!-- English original
All SRE work was grounded in Google SRE’s <a id="ref-id1501"></a><a id="ref-id1502"></a>mission statement:

1. Ensure Google’s products and infrastructure meet their availability targets.
2. Subject to (1), maximize long-term feature velocity.
3. Use software rather than human toil to accomplish (1) and (2).
4. Engage only where it is more efficient for SRE than for product development to do (1) to (3).
-->

所有 SRE 作品都基于 GoogleSRE 的<a id="ref-id1501"></a><a id="ref-id1502"></a>任务说明：

1. 确保 Google 的产品和基础设施达到可用性的目标。
2. 以（1）为限，最大限度地提高长期特征速度。
3. 使用软件而不是人琐务来完成（1）和（2）。
4. 只有在 SRE 比产品开发效率更高的情况下，才参与（1）至（3）。

<!-- English original
The SRE team’s funding was <a id="ref-id1503"></a>directly tied to the services it supported. Each newly supported service typically required a certain amount of headcount being transferred from the development organization to the SRE team. The more complex the management of the service, the higher the headcount requirements. This funding model provides an incentive mechanism for development teams to design simpler and more robust services, to reduce the cost of SRE support—they’re inherently incentivized to minimize the combined cost of better system design and the operational cost, which reduces the total cost of ownership (TCO) for the company.
-->

SRE 团队的资金是<a id="ref-id1503"></a>直接与其支持的服务挂钩。每个新支持的服务通常需要一定数量的人头统计从开发组织转移到 SRE 团队。服务管理越复杂，所需人头数越多。这种供资模式为发展团队设计更简单、更健全的服务提供了一种激励机制，以减少 SRE 支助的费用——它们本身就受到激励，以尽量减少更好的系统设计和运营成本的综合成本，从而减少公司拥有权的总成本（TCO）。

<!-- English original
Any service under consideration for SRE support underwent the PRR process, which often took multiple quarters to complete. Experienced SREs would analyze all the operational aspects of the service and produce a list of things to improve before it could be onboarded to SRE (i.e., before SRE took over primary operational responsibility). Typical action items from a PRR include:

- SLO definition
- Reducing pager/ticket workload
- Delivering better or more complete operational documentation
- Implementing progressive rollouts
- Creating backup and restore plans
- Setting up capacity planning plans
- Defining and defending failure domains
-->

任何为 SRE 支持而考虑的服务都经过了 PRR 个过程，这一过程往往需要多个方面才能完成。经验 SRE 将分析服务的所有业务方面，并编制一份清单，列出在可以上船 SRE 之前（即在 SRE 接管主要业务责任之前）需要改进的事项。PRR 典型的动作项目包括：

- SLO 定义
- 减少传呼机/台式计算机工作量
- 提供更好或更完整的业务文件
- 渐进式发布
- 创建备份和恢复计划
- 建立容量规划计划
- 定义和捍卫故障域

<!-- English original
Many of these changes are minor but have a major impact on service operability and reliability. However, some action items surfaced in a PRR require substantial changes to the service’s architecture or infrastructure. Additionally, the SRE team needs to be trained on the service. Often, it’s viewed as easier and more sustainable to change the service’s infrastructure to align with the SRE team’s existing standards than to train the SREs on an additional set of standards.
-->

许多这些变化是微不足道的，但对服务可操作性和可靠性有重大影响。然而，一些浮现在一个 PRR 中的动作项目需要对服务架构或基础设施进行实质性的改变。此外，SRE 队需要接受服务训练。通常，人们会认为，改变服务基础设施以与 SRE 团队现有标准保持一致比对 SRE 进行额外标准的培训更容易、更可持续。

<!-- English original
The reason behind this careful approach is twofold. First, it’s a unique opportunity to increase the maturity of the service in close collaboration with the development team. Once the service is onboarded, both teams are likely to turn their attention to different projects, and fundamental service improvements may be harder to justify even though the operational burden remains.
-->

这种谨慎做法背后的原因有两个。首先，这是与开发团队密切合作提高服务成熟度的一次独特机会。一旦服务入职，两个团队都有可能把注意力转向不同的项目，即使业务负担依然存在，改善基本服务可能更难。

<!-- English original
Second, onboarding a new service is a substantial risk for the SRE team. Most of the time, this team is much smaller than the development organization it’s working with. As a result, the development organization is often in a better position to absorb operational toil, while a single bad service can derail the SRE team. Not only can a bad service affect the well-being of the team, but it can also have negative side effects on other services the SRE team supports. Of course, operational overload from poorly behaved services can always spill over to development partners (see [Chapter 10](10-Incident-Management-and-On-Call.md#ref-ch10)), but that still means SRE is operating at its toil limit.
-->

第二，搭载新服务对 SRE 团队来说是一个重大风险。大部分时间，这个团队的规模远小于它与之合作的发展组织。因此，开发组织往往更有能力吸收业务琐务，而单一的差劲服务可以让 SRE 团队脱轨。不良服务不仅会影响团队的安康，也会对团队支持的其他服务产生负面的副作用 SRE。当然，由于服务行为不良而导致的运营超载总是会蔓延到发展伙伴身上（见[第 10 章](10-incident-management-and-on-call.md#ref-ch10)），但这仍然意味着 SRE 在运行时处于琐务的极限。

<!-- English original
At Google, this model unintentionally led to SRE engagements that were “sticky.” Once a service was onboarded, it was difficult for SRE to move on to other, more critical service engagements without lengthy discussions around funding and handovers. The value SRE can provide through engineering improvements may diminish over time as services mature, so sticky engagements may lead to an increased share of operational responsibilities for SRE. Additionally, the required knowledge for these tasks stays with the SRE team indefinitely, preventing the development organization from growing its own production understanding and becoming more self-sufficient. The cognitive load from managing all these services also limits the SRE team’s ability to take on new work.
-->

在 Google，这一模式无意中导致 SRE 个“僵硬”的聘用。一旦一项服务被上任，SRE 就很难在不就供资和移交问题进行长时间讨论的情况下，转向其他更为关键的聘用服务。SRE 通过工程改进可以提供的价值可能会随着服务成熟而逐渐减少，因此粘性约定可能导致 SRE 的业务责任份额增加。此外，这些任务所需的知识无限期地留在 SRE 团队，使开发组织无法增强自身的生产理解，并变得更加自给自足。管理所有这些服务的认知负荷也限制了 SRE 团队承担新工作的能力。

<!-- English original
These heavyweight engagements are suitable for only a small number of complex and business-critical services. Most services do not start their lifecycle in this category but grow into it over time. As a result, we found that SRE would typically engage fairly late in the service lifecycle, when it becomes increasingly hard to make substantial changes to the architecture or infrastructure in a cost-effective manner. The appetite for early engagement was outgrowing this engagement model.
-->

这些重量级的聘用仅适合少数复杂和对商业至关重要的服务。大多数服务不是从这一类服务开始，而是随着时间推移而成长。因此，我们发现 SRE 通常在服务周期相当晚，而此时以成本效益高的方式对建筑或基础设施进行实质性改变变得越来越困难。早期接触的胃口超过了这种接触模式。

<!-- English original
Google SRE still practices PRRs for projects where the gained insight is helpful, but they are no longer the center of the SRE engagement model. Instead, they are part of a bigger toolbox that supports both lightweight early engagement for dynamically evolving projects and deep engagement for complex, mature services. This approach has proven to be more scalable and collaborative than the <a id="ref-id1504"></a><a id="ref-id1505"></a><a id="ref-id1506"></a>original PRR-centered model.
-->

Google SRE 对于获得的洞察力有帮助的项目，仍然在练习 PRRs，但已不再是 SRE 协作模式的中心。相反，它们是更大的工具箱的一部分，它既支持轻量级早期参与动态发展的项目，又支持深入参与复杂、成熟的服务。事实证明，这种方法比<a id="ref-id1504"></a><a id="ref-id1505"></a><a id="ref-id1506"></a>原 PRR-中心模型更可扩展，更具有协作性。

<!-- English original
<a id="sec-28"></a>
-->

<a id="sec-28"></a>

<!-- English original
### A Tiered Engagement Model
-->

### 分层协作模式

<!-- English original
Addressing the desire <a id="ref-sit_tred"></a><a id="ref-tired"></a>for early SRE engagement resulted in the development of a tiered engagement model, with SRE offering three tiers:
-->

为了满足<a id="ref-sit_tred"></a> <a id="ref-tired"></a>对早期 SRE 参与的愿望，开发了一个分级参与模式，SRE 提供三个层次：

<!-- English original
**Baseline**
-->

**基线**

<!-- English original
A lightweight approach based on consulting, training, and ad hoc help that does not require dedicated funding
-->

基于咨询、培训和临时帮助的轻量级方法，不需要专门资金

<!-- English original
**Assisted**
-->

**协助**

<!-- English original
A middle tier that encompasses SRE project work without a full SRE onboarding; especially suited for the early development phases of a new service
-->

包含 SRE 个项目工作、但不全 SRE 入职的中层；特别适合新服务的早期发展阶段

<!-- English original
**Full**
-->

**满**

<!-- English original
The full set of SRE capabilities, including project work and operational support; has the highest requirements on service stability and maturity
-->

全套 SRE 能力，包括项目工作和业务支助；对服务稳定性和成熟度的要求最高

<!-- English original
The idea behind this model was to cover more of the service landscape with tailored, breadth-first support and at the same time offer engagement at a lower overall cost. It enabled SRE teams to scale their support and deepen their cross-system, end-to-end view of the service landscape. Additionally, it permitted SRE engagement early in the service lifecycle, when SRE can have the most impact on the long-term health of the service.
-->

这一模式背后的想法是，以量身定制的、宽度第一的支持覆盖更多的服务环境，同时以较低的总成本提供参与。它使 SRE 团队能够扩大支持范围，深化对服务景观的跨系统，端对端的视野。此外，它允许 SRE 在服务周期的早期参与，而 SRE 对服务的长期健康影响最大。

<!-- English original
The baseline tier <a id="ref-id1507"></a>could be implemented in many different ways. Typical elements included SRE-run postmortem reviews, SRE office hours for one-off advice on reliability topics, consulting projects where an SRE guides a group of developers through a production-related project that they execute, and escalation support for developer on-callers during especially demanding incidents. What these items have in common is that they provide flexible, relatively ad hoc SRE engagement within a capped time budget. They also avoid high ramp-up costs and the need to maintain service-specific knowledge in the SRE team. This was Google’s implementation of the consulting model.
-->

基准层级<a id="ref-id1507"></a>可以以多种不同的方式实施。典型的要素包括 SRE-运行事后复盘审查，SRE 就可靠性专题一次性提供咨询的办公时间，咨询项目，其中 SRE 通过他们执行的与生产相关的项目为一组开发者提供指导，以及在特别苛刻的事件期间向开发者待命者提供升级支持。这些项目的共同之处在于，它们在限定时间内提供灵活、相对临时的 SRE 参与。他们还避免了高额的超标成本，以及维持 SRE 团队中特定服务知识的需要。这是 Google 实施咨询模式。

<!-- English original
The assisted tier <a id="ref-id1508"></a>was much more involved. While the participating services usually did not go through a full PRR and not everyone in the SRE team needed to be trained on these services, the time investment was much higher. The work was usually centered around reliability-related engineering projects. Often, one or more SREs would be “embedded” directly into the development team for the duration of the project. While this tier did not include full on-call support, some SRE teams offered a shared on-call model for services that fulfilled a set of criteria. Most notably, the services needed to follow production standards that made it easy for the SREs to understand and manage them.
-->

受援层级<a id="ref-id1508"></a>的参与程度要高得多。虽然参与服务通常没有经过完整的 PRR，而不是 SRE 团队中的每一个人都需要接受这些服务的培训，但时间投资却要高得多。工程通常以可靠性相关工程项目为中心。通常，在项目期间，一个或多个 SRE 将直接“嵌入”开发团队。虽然这一级并不包括完全值班支持，但一些 SRE 个团队为符合一套标准的服务提供了一个共享值班模式。最值得注意的是，需要的服务是遵循生产标准，从而使 SRE 人易于理解和管理。

<!-- English original
Finally, the *full* support <a id="ref-id1509"></a>tier offered the complete set of SRE capabilities, including on-call support and a long-term SRE/product development relationship, not much different from the original SRE engagement model.
-->

最后，*满*支持<a id="ref-id1509"></a>级提供了完整的一套 SRE 能力，包括值班支持和长期 SRE/产品开发关系，与最初的 SRE 协作模式没有什么大区别。

<!-- English original
A goal of the tiered engagement model was to enable services to move more fluidly between the tiers than the old model allowed. Services could leverage baseline support very early in their lifecycle. They could move to the assisted tier without the high onboarding costs or a long-term commitment. Services that actually warranted full support could much more easily transition from the assisted tier. Similarly, when a service no longer qualified for a higher tier, it could be moved more easily to a lower tier without ending the engagement completely.
-->

分级参与模式的一个目标是使服务能够在各层次之间比旧模式允许的更流畅地移动。服务在生命周期初期就可利用基线支助。它们可以转到援助级别，而无需承担高昂的入职费用或长期承诺。实际需要充分支持的服务可以更容易地从受援的级别过渡。同样，当一项服务不再有资格进入更高一级时，它可以更容易地转移到较低一级，而不会完全终止业务约定。

<!-- English original
However, the model did not deliver these results in practice as often as hoped. Moving a service between tiers turned out to be almost as tedious as onboarding and offboarding in the old model. Developers were very hesitant to “give up” a tier they had “earned.” SREs, in turn, were be careful about which services they allowed in each tier, out of concern that the decision would be effectively irreversible later. Additionally, it turned out to be much harder than expected to maintain a deep SRE/product development relationship with a large and ever-changing set of services. This affects the effectiveness of the engineering collaboration and makes it harder to build trust and expertise.
-->

然而，这一模式在实践中并没有如所希望的那样经常取得这些成果。移动一个服务层之间的事实证明几乎一样乏味与上和下旧模型。开发者对于“提高”他们“从中得来的级别非常犹豫。SRE 反过来，他们也注意他们允许的每个级别服务，因为担心该决定在以后实际上不可逆转。此外，事实证明，与一系列不断变化的大型服务保持深 SRE/产品开发关系比预期的要困难得多。这影响了工程合作的有效性，也使建立信任和专门知识变得更加困难。

<!-- English original
The biggest problem with the tiered model was that it was still centered around on-call <a id="ref-id1510"></a>responsibilities: baseline had none, assisted might have some, full had the total set. The implied hierarchy in the tiers (full &gt; assisted &gt; baseline) made it hard for the assisted and baseline tiers to gain and maintain traction. The whole engagement conversation was still framed around “who holds the pager,” with full SRE support being perceived as “best.” Ironically, the model that set out to emphasize SRE’s engineering work<a id="ref-id1511"></a><a id="ref-id1512"></a> reinforced the perception that SRE’s primary function was on-call support.
-->

分级模型的最大问题是，它仍然围绕值班<a id="ref-id1510"></a> 责任：基线没有，援助可能有一些，总的设定是满的。各级（完整 & gt； 援助 & gt； 基线）的暗示等级使得受援和基准等级很难获得和维持牵引力。整个参与对话仍然围绕着“谁掌握传呼机 ” ，并完全 SRE 支持被视作“最佳 ”。具有讽刺意味的是，为强调 SRE 工程工作而提出的模式<a id="ref-id1511"></a> <a id="ref-id1512"></a>强化了 SRE 的主要功能是值班支持的观念。

<!-- English original
<a id="ref-ch07_an_outcome_focused_approach"></a>
-->

<a id="ref-ch07_an_outcome_focused_approach"></a>

<!-- English original
<a id="sec-29"></a>
-->

<a id="sec-29"></a>

<!-- English original
### An Outcome-Focused Approach
-->

### 以结果为导向的方法

<!-- English original
As recently as 2025, Google SRE revised its engagement model again and retired the engagement tiers. The new model attempts to maximize SRE’s strategic business impact<a id="ref-sit_outfoc"></a><a id="ref-outfoc"></a> through durable engineering work. Google SRE continually evolving its engagement model is a good example of SRE’s cultural focus on learning and continuous improvement (see [Chapter 4](04-The-Cultural-Context-of-SRE.md#ref-ch04)).
-->

近至 2025 年，Google SRE 再次修改了接触模式，并退役了接触级。新模式试图通过持久的工程工程来最大限度地发挥 SRE 的战略业务影响<a id="ref-sit_outfoc"></a> <a id="ref-outfoc"></a>。Google SRE 不断演变的接触模式是 SRE 文化上注重学习和不断改进（见[第 4 章](04-the-cultural-context-of-sre.md#ref-ch04)）的良好例子。

<!-- English original
The first change was to look at SRE work in the context of broader *partnerships*. Each partnership<a id="ref-id1513"></a> typically incorporates a Google product area (such as Google Search, YouTube, or Cloud Databases) and the set of SRE teams supporting it. Funding is discussed only at this level, to avoid the sticky, transactional behavior that plagued the previous models. Additionally, the scope and overall reliability strategy for the set of products is defined at the partnership level.
-->

第一项修改是从更广泛的角度审视 SRE 工作*伙伴关系*。每个伙伴关系<a id="ref-id1513"></a>通常都包含一个 Google 产品区（如 Google 搜索，YouTube，或云数据库）以及支持它的 SRE 组。资金问题只在这个级别上讨论，以避免困扰以前模型的粘滞、交易行为。此外，在伙伴关系一级确定了这套产品的范围和总体可靠性战略。

<!-- English original
All services in a given partnership are eligible for <a id="ref-id1514"></a>the *foundational offerings*, which the SRE team always offers regardless of what outcomes SRE is driving. Similar to the offerings in the baseline tier, these are a set of highly scalable capabilities that all services in scope of the partnership can benefit from and are independent of the other reliability work SRE is driving. These offerings usually do not require long-term collaboration or deep service-specific expertise. Examples include postmortem reviews, SRE office hours, and an escalation on-call team for high-impact outages called an incident response team (IRT). Which concrete SRE services are provided is negotiated in the context of each partnership. The foundational offerings enable SRE teams to flexibly engage where needed without risking sticky commitments.
-->

特定合伙企业中的所有服务都有资格获得<a id="ref-id1514"></a> *基础性捐赠*，无论 SRE 驱动的结果如何，SRE 团队总是提供这种服务。与基线层面的提供类似，这些是一组高度可扩展的能力，伙伴关系范围内的所有服务都可以从中获益，独立于其他可靠性工作 SRE 正在驱动。这些提议通常不需要长期合作或针对服务的深度专门知识。例子包括事后复盘评论，SRE 办公时间，以及一个高影响力的值班团队升级服务中断，称为事件响应团队（IRT）。提供哪些具体 SRE 服务是在每个伙伴关系的范围内谈判的。基础性提议使 SRE 团队能够在必要时灵活参与，而不会冒作出粘滞承诺的风险。

<!-- English original
The vast majority of SRE work is organized around outcomes. An *outcome* defines a reliability goal that can be achieved through engineering efforts. An *effort* is a full-fledged software engineering project, and an SRE team should focus on a few in parallel at most. Examples might include “Reduce the operational workload by x%,” “Define and defend user-centric SLOs,” “Design and implement an architecture with multiple failure domains,” or “Design and implement a data integrity and restore plan.” If you are seeing that the same outcomes are needed in many services across many partnerships, such as common tooling for safe rollouts, it is probably a strong indicator that SRE leaders should consider forming an infrastructure SRE team focused on providing a standardized solution. These outcomes then become part of the production platform and do not require additional engineering work from the Google product SRE teams.
-->

SRE 绝大多数工作都是围绕成果来组织的。A *结果* 定义了可以通过工程努力实现的可靠性目标。An *努力*是一个完整的软件工程项目，一个 SRE 团队最多应该同时关注几个项目。例子可包括“将业务工作量减少 x%”“维护和捍卫以用户为中心的 SLO”、“设计和实施一个具有多个故障域的架构”或“设计和实施数据完整性和恢复计划”。，诸如安全推出的常用工具，这可能是一个强有力的指标，即 SRE 领导人应当考虑组建一个基础设施 SRE 团队，侧重于提供标准化的解决办法。这些成果随后成为生产平台的一部分，不需要 Google 产品 SRE 团队的额外工程。

<!-- English original
Only after the outcomes and the supporting efforts have been agreed upon is the required work split between the SRE and development teams. Most efforts require contributions from both sides. Most of SRE’s work will be software engineering, such as building or changing application and infrastructure code, but some of it will be operational, such as being on-call. Often, but not always, being on-call or taking on other operational tasks supports SRE’s engineering work. It can be very hard to improve the reliability of a system without seeing its issues and failures firsthand—an observation that applies just as much to developers as to SREs! But it is important to understand that SREs should go on-call because it helps them gather information for SRE’s outcome-focused engineering work.
-->

只有在成果和支持努力商定之后，所需工作才由 SRE 与发展团队进行分工。大部分努力都需要双方作出贡献。SRE 大部分作品将软件工程，如建设或改变应用和基础设施代码，但部分作品将投入使用，如值班。通常，但并不总是，成为值班或者承担其他业务任务支持 SRE 的工程工作。在一个系统不直接看到其问题和故障的情况下，改善它的可靠性可能非常困难——这种观察对开发者来说同样适用 SRE！但重要的是要理解 SRE 应该走值班，因为它有助于他们为 SRE 成果重点工程收集信息。

<!-- English original
Efforts usually come with a rough timeline, much like any other engineering project, to avoid sticky engagements. When an effort is completed and the desired outcome is achieved, SRE can move on to a different effort or define a follow-up effort where appropriate. The SRE and development leaders for a product area keep a list of potential outcomes ranked by their business priority. Only the efforts that support the highest-priority outcomes get staffed, until the SRE team’s capacity is fully utilized. If the current SRE staffing is too small or too large for the potential priority work, staffing between the SRE and product development teams can be rebalanced by the leaders. The funding is no longer transactional based on individual engagements, but rather takes a strategic long-term view. Headcount is more intentionally reused for new high-priority efforts, instead of being tied to sticky engagements that have outlived their utility.
-->

通常，要避免合同的粘滞，工作时间表很粗糙，这与其他工程项目一样。当一项努力完成并取得预期结果时，SRE 可以转向不同的努力，或酌情确定后续努力。SRE 和产品领域的发展领袖保留一份按业务重点排列的潜在成果清单。只有支持最优先成果的努力才有人员配备，直到 SRE 团队的能力得到充分利用。如果目前的 SRE 人员配置太小或太大，无法开展潜在的优先工作，则 SRE 和产品开发团队之间的人员配置可以由领导者重新平衡。供资不再以个人参与为基础进行交易，而是采取战略性的长期观点。更有意地将人头重新用于新的高度优先工作，而不是与已经失去效用的粘性活动挂钩。

<!-- English original
Leadership periodically reviews and updates the list of desired outcomes. Sometimes, business priorities change or projects are no longer relevant. This process ensures that, at any given time, the SRE team is focused on the outcomes most valued by their development partners and the business.
-->

领导定期对预期成果清单进行审查和更新。有时，业务重点的改变或项目不再相关。这一过程确保了在任何特定时间 SRE 团队都注重其发展伙伴和企业最重视的成果。

<!-- English original
While many aspects of Google’s SRE engagement model have changed over the years—and most likely will keep evolving—the most important principles have stayed the same. As elaborated in [“What Is an SRE Engagement Model?”](#ref-ch07_what_is_an_sre_engagement_model), the purpose of the <a id="ref-id1515"></a>engagement model is to:

- Keep SRE focused on its mission.
- Maximize the value that the work done by SRE provides to the business.
- Provide mechanisms to avoid SRE team overload.
- Enable smooth collaboration between SRE and product development.
-->

虽然 Google 的 SRE 协作模式的许多方面在过去几年中发生了变化，而且很可能继续演变，但最重要的原则保持不变。[“什么是 SRE 交战模式？”](#ref-ch07_what_is_an_sre_engagement_model)中阐述的<a id="ref-id1515"></a>参与模式的目的是：

- 保持 SRE 专注于其使命。
- 最大限度地发挥 SRE 完成的工作为企业提供的价值。
- 提供避免 SRE 团队超载的机制。
- 实现 SRE 与产品开发之间的平稳合作。

<!-- English original
We think it’s important to demonstrate how different organizations—both inside and outside of Google—have mapped reliability into their corporate culture. To that end, we next provide three case studies detailing how engagement models evolved in Google’s Persistent Disk SRE team and the Microsoft Azure and Disney Global SRE<a id="ref-id1516"></a><a id="ref-id1517"></a> organizations.
-->

不论在 Google 内部还是外部，不同的组织如何将可靠性融入它们的公司文化，为此，我们接下来提供三个案例研究，详细介绍参与模式如何在 Google 的 Persistent Disk SRE 团队和微软 Azure 和迪士尼全球 SRE <a id="ref-id1516"></a><a id="ref-id1517"></a> 组织中演变。

<!-- English original
<a id="sec-30"></a>
-->

<a id="sec-30"></a>

<!-- English original
## Case Study: Outcomes-Focused Engagements in Persistent Disk
-->

## 案例研究：Persistent Disk 以结果为导向的协作

<!-- English original
In 2024, the Persistent Disk SRE team<a id="ref-pdsre_outfocex"></a><a id="ref-sit_outfoc_pdsre"></a><a id="ref-outfoc_pdsreex"></a> was one of the first teams at Google to apply the newly evolved engagement model.<sup><a id="ref-id1518-marker"></a>[6](#ref-id1518)</sup> The change was driven by necessity: the team had been struggling with overload and morale issues. Adopting the new model improved the team’s health and productivity, as well as its relationship with its development partners.
-->

2024 年，Persistent Disk SRE 团队<a id="ref-pdsre_outfocex"></a> <a id="ref-sit_outfoc_pdsre"></a> <a id="ref-outfoc_pdsreex"></a>是 Google 最早应用新演化的接触模式的团队之一。 <sup><a id="ref-id1518-marker"></a>[6](#ref-id1518)</sup> 变化是迫不得已的：团队一直苦于超负荷和士气问题。采用新模式，改善了团队的健康和生产力，以及团队与发展伙伴的关系。

<!-- English original
<a id="sec-31"></a>
-->

<a id="sec-31"></a>

<!-- English original
### Old Model
-->

### 旧模式

<!-- English original
In 2023, the Persistent Disk SRE team was following a semi-embedded SRE engagement model. It still reported to the central SRE organization and had SRE managers. The team’s structure was based on the staffing needs of the on-call rotations, since SRE took on most of the operational and on-call work for the product. However, each team member was aligned with a separate product feature team.
-->

2023 年，"Persistent Disk"SRE 团队采用半嵌入式 SRE 协作模式。它仍然向中央 SRE 组织报告，并有 SRE 管理人员。团队的结构基于轮值的人员配置需求，因为 SRE 承担了大部分业务和值班产品的工作。然而，每个团队成员都与一个单独的产品特性团队进行了对接。

<!-- English original
Team members got their engineering work assignments from their partner managers directly, usually operating within a feature development or architectural migration project, adding capabilities like alerting and observability. Since the SRE team was much smaller than the development organization, SREs were embedded in only the most critical engineering efforts. For other efforts, SREs would simply consult, or in some cases, perform the PRR.
-->

团队成员直接从合作伙伴管理人员那里获得工程工作任务，通常在一个特色开发或建筑迁移项目内运作，增加了能力如告警和可观测性。由于 SRE 团队比开发组织小得多，SRE 只嵌入了最关键的工程努力中。对于其他努力，SRE 将只是协商，或在某些情况下，执行 PRR。

<!-- English original
Over time, this model created a number of challenges. For one, it overloaded the SRE tech leads (TLs), as they were the team members most experienced at doing the consulting and PRR work. They also had to provide technical leadership across the various feature efforts where the SRE team was engaged. With the more senior members of the team stretched thin, the less experienced team members didn’t get the guidance and feedback they needed.
-->

随着时间的推移，这一模式带来了一些挑战。其中一个是它使 SRE 技术线索（TLs）超载，因为他们是最有经验的团队成员，在做咨询以及 PRR 工作方面。他们还必须在 SRE 团队参与的各种特色工作中发挥技术领导作用。团队中越资深的队员越是疲惫，经验不足的队员得不到他们所需要的指导和反馈。

<!-- English original
Another challenge was that development partners struggled to understand exactly what SRE owned, largely because the answer varied based on what tasks SREs were assigned at the time. When asked, they might say SRE owned capabilities such as “monitoring,” but the development team would interpret that as meaning “all monitoring,” while the SRE team couldn’t scale to perform all monitoring work across the product. This led to confusion.
-->

另一个挑战是，发展伙伴难以确切理解 SRE 拥有什么，主要是因为答案因当时分配的任务 SRE 而异。当被问及时，他们可能说 SRE 拥有诸如“监控”等能力，但开发团队会将这解释为“所有监控”，而 SRE 团队无法在产品中进行所有监控工作。这导致了混乱。

<!-- English original
The team also reported low morale. They felt like an extension of the dev team, not a team in their own right, and they struggled to see their purpose and mission. Managers were unable to exercise their engineering acumen to help the SREs with their work because their teams were working on too many things. Everyone recognized that something needed to change.
-->

调查队还报告说士气低落。他们觉得自己是德夫团队的延伸，而不是自己一个团队，他们为了看到自己的目的和使命而挣扎。管理人员无法运用他们的工程敏锐帮助 SRE 工作，因为他们的团队工作太多的事情。每个人都认识到，需要改变一些事情。

<!-- English original
<a id="sec-32"></a>
-->

<a id="sec-32"></a>

<!-- English original
### Evolution
-->

### 演变过程

<!-- English original
The SRE managers surveyed their teams to identify the core issues. Using this data, they approached SRE and product development leadership for support in changing how the team engaged.
-->

SRE 管理人员调查了他们的团队，以确定核心问题。利用这些数据，他们与 SRE 和产品开发领导接触，要求支持改变团队的参与方式。

<!-- English original
First, SRE and product development leadership defined the *foundational offerings*, which were the activities that the SRE team would always perform regardless of what outcomes SRE was driving. Both parties agreed that SRE would offer an experienced incident response team for managing outages and would respond to product SLO alerts. SRE also took ownership of geo-expansion, the automation and operational processes required to deploy the Persistent Disk product to new cloud regions and zones.
-->

首先，SRE 和产品开发领导界定了*基础性捐赠*，这是 SRE 团队无论 SRE 驱动的结果如何，总要开展的活动。双方同意 SRE 将提供一个有经验的事件响应团队来管理服务中断，并将对产品 SLO 告警作出回应。SRE 也拥有了地理扩展，将Persistent Disk 产品部署到新的云区和新区所需的自动化和操作流程。

<!-- English original
Then leadership identified the key *outcomes* that SRE should drive:

- Improve customer experience during outages by reducing the time required to detect, triage, communicate, and mitigate incidents.
- Implement and regularly exercise a repeatable disaster recovery strategy for the top product risks.
- Reduce the cost of running the product by eliminating the top sources of operational load.
- Accelerate the rate of feature releases and rollbacks by refactoring software and configuration deployments.
-->

领导者确定*结果* SRE 驱动的关键：

- 通过缩短侦测，分解，沟通，缓解事件所需的时间，改善客户在服务中断期间的经验。
- 针对产品风险最高的环节，实施并定期实施可重复的灾后恢复战略。
- 通过消除运营载荷的顶部来源，降低产品运行成本。
- 通过重构软件和配置部署，加快功能发布速度和回滚。

<!-- English original
The SRE managers organized the SREs into four teams to deliver the outcomes. The TLs wrote technical strategies and roadmaps, framed as engineering efforts, for how they planned to move the needle on each of the areas. Using the strategies and roadmaps, the product development managers and SRE managers renegotiated the operational and on-call load so that the SREs owned only what was necessary to deliver the outcomes and foundational offerings. Since the teams were no longer aligned based on their on-call and operational duties, managers created on-call rotations that were decoupled from team structures.
-->

SRE 管理人员将 SRE 组织成四个团队，以交付结果。TLs 写了技术战略和路线图，作为工程工作，说明他们计划如何在每一个地区移动针头。产品开发管理人员和 SRE 管理人员利用战略和路线图，重新谈判业务和值班载荷，使 SRE 人只拥有交付成果和基本服务所必须的东西。由于各团队不再根据其值班和业务职责进行对接，管理人员创造了值班与团队结构脱钩的轮换。

<!-- English original
Finally, during OKR planning, the teams wrote their OKRs in terms of progress they planned to make on a given outcome.<sup><a id="ref-id1519-marker"></a>[7](#ref-id1519)</sup>
-->

最后，在 OKR 规划期间，各团队根据计划在特定成果上取得的进展写出 OKRs. <sup><a id="ref-id1519-marker"></a>[7](#ref-id1519)</sup>

<!-- English original
<a id="sec-33"></a>
-->

<a id="sec-33"></a>

<!-- English original
### Results
-->

### 成果

<!-- English original
Initially, there was some resistance to the new model. Some of the SREs had built their sense of team identity based on the features they had helped build when they were embedded, and management was asking them to step back and focus on a broader reliability challenge for the product. Some product development teams also struggled with the change, as they had gotten used to their embedded SREs just handling certain problems for them. The most notable problem was setting up alerts. To mitigate this, as part of the transition, SRE took on an engineering effort to make it easier for the development team to create and deploy its own alerts for features.
-->

最初，对新模式有一些阻力。有的 SRE 根据嵌入时帮助构建的特性，构建了团队认同感，管理层要求他们退后，专注于产品更广泛的可靠性挑战。一些产品开发团队也为这一变化而挣扎，因为他们已经习惯了嵌入式 SRE 仅仅为他们处理某些问题。最显著的问题是设置告警。为了缓解这种情况，作为过渡的一部分，SRE 进行了工程努力，使开发团队更容易创建和部署自己的告警功能。

<!-- English original
After some time, people recognized the new model had many benefits. The SRE team reported less overload. The TLs were able to focus, allowing them to provide more direction and feedback to the less experienced SREs. Managers had more visibility into the work of the individual SREs and provided more project-focused coaching and development opportunities. Additionally, the partner relationship improved as teams had a clear understanding of what <a id="ref-id1520"></a><a id="ref-id1521"></a><a id="ref-id1522"></a>they could expect from SRE.
-->

过了一段时间，人们认识到新模式有许多好处。SRE 团队报告超载程度较低。TLs 能够集中精神，让他们向经验较少的人提供更多的方向和反馈 SRE。管理人员在个人工作中的知名度更高 SRE，并提供了更多以项目为重点的辅导和发展机会。此外，随着团队对<a id="ref-id1520"></a><a id="ref-id1521"></a><a id="ref-id1522"></a>他们可以从 SRE 中期待的东西有清楚的理解，伙伴关系也有所改善。

<!-- English original
<a id="sec-34"></a>
-->

<a id="sec-34"></a>

<!-- English original
## Case Study: The Microsoft Azure Model
-->

## 案例研究：Microsoft Azure 模式

<!-- English original
*By Andrea Spadaccini and Richard Clawson*
-->

*作者：Andrea Spadaccini、Richard Clawson*

<!-- English original
Over the years, several Microsoft divisions <a id="ref-msaz_outfocex"></a><a id="ref-sit_outfoc_msaz"></a><a id="ref-outfoc_msaz"></a>have adopted SRE principles and practices, to provide high-quality, high-reliability services to our customers. Microsoft is a large and varied company, and SRE found its way into many areas of the business to varying degrees and in different organizational topologies.
-->

多年来，微软的几个分部<a id="ref-msaz_outfocex"></a><a id="ref-sit_outfoc_msaz"></a><a id="ref-outfoc_msaz"></a>采用了 SRE 原则和做法，为我们客户提供高质量，高可靠性的服务。微软是一个大型且多变的公司，SRE 在不同程度上和不同的组织地形上找到了它进入业务的许多领域。

<!-- English original
In this section, we will cover the history and structure of a centralized SRE model implemented in Azure, Microsoft’s public cloud offering, and how it evolved over time to help Azure meet the very high reliability standards required by our customers while improving organizational efficiency.
-->

微软公开云提供公司 Azure 公司实施的一个集中式 SRE 模式的历史和结构，以及它如何随着时间的推移演变，帮助 Azure 达到客户要求的极高的可靠性标准，同时提高组织效率。

<!-- English original
<a id="sec-35"></a>
-->

<a id="sec-35"></a>

<!-- English original
### Brief History
-->

### 简史

<!-- English original
We can trace the inception of the Azure SRE organization to 2015. At the time, it was an unfamiliar concept and not really aligned with the Azure division’s operating model, which focused primarily on end-to-end product ownership. Operations and development were typically separate teams within the same business unit.
-->

我们可以追溯阿祖尔组织（Azure）的成立 SRE 至 2015 年。当时，这个概念并不熟悉，并不真正符合阿兹雷司的操作模式，它主要侧重于端到端产品所有权。业务和发展通常是在同一业务单位内分开的团队。

<!-- English original
In the early years, several product/application SRE engagements were started, focused on specific Azure products such as Azure Resource Manager and Azure SQL. These were small, mostly independent teams implementing SRE practices in collaboration with product teams. This initial rollout allowed us to learn how the SRE model could be effective in Azure and what a successful implementation could look like, learning from both successes and failures.
-->

早年开始多个产品/应用 SRE 的约定，专注于阿祖尔特定产品，如阿祖尔资源管理器和阿祖尔 SQL。这些团队是小型的，大多是独立的，与产品团队合作实施 SRE 做法。这一初步推出使我们能够学习 SRE 模式在阿苏雷如何有效，以及成功实施可能是什么样子，从成功和失败两方面学习。

<!-- English original
<a id="sec-36"></a>
-->

<a id="sec-36"></a>

<!-- English original
### Azure SRE’s Evolution
-->

### Azure SRE 的演进

<!-- English original
Over time, those growing engagements evolved into an organization where we were able to build up the strength and collective knowledge of a set of teams working on similar problems, but in different domains and layers of the Azure production stack.
-->

随着时间的推移，这些日益增长的参与发展成为一个组织，我们能够在阿苏尔生产堆栈的不同领域和层次上，积累一组团队在类似问题上的力量和集体知识。

<!-- English original
When Azure SRE started, we were roughly 40 people. Not a huge team, but large enough to see collaborating behavior and information sharing begin to emerge. This was when we realized that the whole was greater than the sum of its parts. It marked an inflection point where we started building more structured ways to share knowledge, tools, and solutions across a growing set of SRE teams.
-->

Azure SRE 开始的时候，我们大约是 40 人。不是庞大的团队，但规模足以看到合作行为和信息共享开始出现。那时我们意识到，整个过程比其各部分的总和还要大。报告标志着一个不平凡的点，我们开始建立结构更加合理的方式，在越来越多的国家分享知识、工具和解决办法。SRE 团队。

<!-- English original
Existing collaboration methods tended to rely on shared reporting chains and didn’t cross inter-team barriers very easily. We needed to find something that worked better in the kind of cross-cutting, horizontal mode that SRE is naturally suited to.
-->

现有的合作方法往往依赖共享的报告链，而且不会非常容易地跨越团队间的障碍。我们需要找到在 SRE 自然适合的交叉，横向模式中效果更好的东西。

<!-- English original
The true pivot came in late 2022, when SRE became a founding pillar of the nascent Azure Reliability team. This team was given the goal of making Azure the most reliable cloud provider, standing on the bedrock of the SRE organization but providing broader impact through division-wide quality initiatives such as driving Azure-wide internal post-incident learning systems, identifying company-wide quality objectives and driving their achievement, and identifying opportunities to improve Azure quality horizontally through software systems and collaboration with internal platform teams.
-->

真正的支点出现在 2022 年末，当时 SRE 成为新生的阿兹雷可靠性团队的创始支柱。团队的目标是让阿祖尔成为最可靠的云提供商，SRE 组织的基石，但通过推动全司内部的事故后学习系统等质量举措，提供更广泛的影响，确定全公司质量目标并推动实现这些目标，并找出机会，通过软件系统以及与内部平台团队合作，横向提高 Azure 的质量。

<!-- English original
As this new group started to form, we decided to formalize our SRE approach—taking stock of the Azure SRE organization, its successes, and the lessons learned during its growth—and distilled the hard-won knowledge into the *Azure SRE Playbook and Operating Model*, a structured and opinionated way of running SRE engagements in Azure.
-->

随着这一新团队的形成，我们决定正式确定 SRE 办法——总结 Azure SRE 组织、其成功之处和在成长过程中吸取的经验教训——并将来之不易的知识提炼到*Azure SRE 游戏本和操作模型*中，这是 SRE 在 Azure 进行业务的一种有条理和有见解的方式。

<!-- English original
<a id="sec-37"></a>
-->

<a id="sec-37"></a>

<!-- English original
### The Azure SRE Playbook
-->

### Azure SRE 实践手册

<!-- English original
The SRE Playbook is composed of a set of operating principles; a structured, phased approach to implementing SRE for an Azure service; a set of KPIs to drive execution and measure success; and an evolving set of reusable patterns and practices. The principles can be summarized as follows:

1. We invest, first and foremost, in building healthy, trust-based relationships between the SRE organization and the product teams, to serve as solid foundations for the collaborative activities essential to a successful SRE implementation.
2. We apply a data-driven, opinionated, structured approach to implementing SRE in Azure.
3. We measure our success over metrics signed off by SRE and product executives, aligned with Azure’s top-level quality and reliability goals.
-->

SRE Playbook 由一套操作原则组成；Azure 服务采用结构化，分阶段实施 SRE 的方法；一套 KPIs 驱动执行和衡量成功；一套不断演变的可重复使用的模式和做法。这些原则可概述如下：

1. 我们首先投资在 SRE 组织和产品团队之间建立健康、基于信任的关系，为成功 SRE 执行所必不可少的合作活动奠定坚实的基础。
2. 我们运用了数据驱动，有观点，结构化的方法来执行 SRE 在 Azure。
3. 我们衡量我们的成功程度，以衡量由 SRE 和产品主管签署的衡量标准，

<!-- English original
The operating model we follow is prescriptive and composed of six phases, as shown in [Figure 7-1](#ref-ch07_fig01):
-->

我们遵循的操作模式是规定性的，由六个阶段组成，如[图 7-1](#ref-ch07_fig01)所示：

<!-- English original
**1. Service Fundamentals**
-->

**1. 服务基本原理**

<!-- English original
This is the initial engagement phase, where the SRE team onboards to the service and starts identifying opportunities to improve the reliability, quality, and security posture of the product by looking at service fundamentals, as defined by the company’s [Secure Future Initiative (SFI)](https://oreil.ly/YIxcP) and [Quality Excellence Initiative](https://oreil.ly/yFno8).
-->

这是初始的接触阶段，SRE 团队在其中登机服务，并开始通过查看公司[安全未来倡议（SFI）](https://oreil.ly/YIxcP)和[质量优异倡议](https://oreil.ly/yFno8)定义的服务基本面，寻找机会，改善产品的可靠性，质量和安全态势。

<!-- English original
**2. Service Health and Safe Deployment Practices (SDPs)**
-->

**2. 服务健康和安全部署做法（SDPs）**

<!-- English original
Every engagement is expected to go through this phase, where the SRE team focuses on identifying or refining critical user journeys and the corresponding SLOs, down to instrumenting missing metrics if necessary, and designs and implements improvements to the phased rollout of changes (code, config, data) based on past outages and identified risks.
-->

预计每次接触都将经历这一阶段，SRE 团队侧重于识别或完善关键用户路径和相应的 SLO，必要时下至仪器缺失的度量衡，并设计和实施改进，以过去服务中断为基础，逐步推出变化（代码、配置、数据）和识别风险。

<!-- English original
**3. Operational Efficiency**
-->

**3. 业务效率**

<!-- English original
In Phase 3, the SRE team looks at operational metrics—such as time to mitigate, incident volume, alerting noise, and percentage of alerts routed to the correct on-call queue—and improves them as needed by either reusing approaches that worked in similar contexts or designing and implementing tailored solutions. Teams strongly favor sharing and reusing solutions and approaches, and resort to implementing net-new systems only when there are no alternatives. Time-to-X (TTx) metrics are analyzed at the 75th percentile, to ensure we capture not just the “typical” experience (median or even mean TTx) but also include some of the less optimal behavior (moving right on the TTx distribution, at the third quartile) while still excluding outliers to keep the analysis practical.
-->

在第三阶段，SRE 团队研究业务指标——如减缓时间、事件量、告警噪音和告警百分比，排在正确的值班队列上——并视需要加以改进，要么重新使用在类似情况下行之有效的办法，要么设计和实施有针对性的解决办法。各团队强烈赞成分享和重新使用解决办法和方法，只有在没有替代办法时才采用新净系统。时间到 X（TTx）的度量衡在 75 百分位分析，以确保我们不仅抓住“典型”的经验（中间或甚至指 TTx），而且还包括一些不太理想的行为（移动右侧的 TTx 分布，在第三夸特尔），同时仍然排除外部因素，以保持分析的实用性。

<!-- English original
**4. Release and Change Management**
-->

**4. 发布和改革管理**

<!-- English original
This phase is devoted to improving both the inner and outer development loops. Typically, we look at three of the four DORA metrics (lead time for changes, change failure rate, deployment frequency) and work on improving them based on the impact that improvements in this area would demonstrably bring to customer experience.
-->

这一阶段致力于改善内外部发展循环。通常情况下，我们研究四个 DORA 指标中的三个（变化的领先时间，变化故障率，部署频率），并根据该领域的改进将明显给客户带来的影响，努力加以改进。

<!-- English original
**5. Reliability Risk Reduction**
-->

**5. 降低可靠性风险**

<!-- English original
Azure services regularly undergo risk threat modeling, a process during which we identify and classify risks that could lead to outages. The analysis spans service architecture, infrastructure, dependencies, blast radius, and operational procedures. In Phase 5, SREs focus on proactively mitigating the identified risks, such as single points of failure, failure to contain the blast radius, potential misuse or misconfiguration of redundancy features, and so on.
-->

Azure 服务经常进行风险威胁模型制作，在此期间我们确定并分类可能导致服务中断的风险。分析涉及服务结构、基础设施、依赖性、影响范围和业务程序。在第五阶段 SRE 中，注重主动减轻已识别的风险，如单点故障，未能控制影响范围，可能的误用或配置冗余特性等。

<!-- English original
**6. Scalability and Capacity**
-->

**6. 伸缩性和能力**

<!-- English original
SRE teams working in this area contribute to the scalability model of the system: provide predictive, adaptive capacity plans; and proactively identify possible bottlenecks in order to remove them.
-->

SRE 在这一领域工作的团队为系统的可扩展性模型做出贡献：提供预测性的，适应性的能力计划；并主动地找出可能的瓶颈，以便消除这些瓶颈。

<!-- English original
<a id="ref-ch07_fig01"></a>
![Diagram outlining phases of the Azure SRE Playbook, including Service Fundamentals, Service Health &amp; SOP, Operational Efficiency, Release &amp; Change Management, Reliability Risk Reduction, and Scalability &amp; Capacity, each linked with specific KPIs.](assets/sre2_0701.png)
-->

<a id="ref-ch07_fig01"></a>
![Azure SRE 游戏本的各阶段图，包括服务基础，服务健康与 amp；SOP，操作效率，发布与 amp；变化管理，可靠性风险降低，可扩展性和 amp；容量，每个功能都与特定 KPIs 相关。](assets/sre2_0701.png)

<!-- English original
**Figure 7-1. Azure SRE Playbook operating model phases**
-->

**图 7-1. Azure SRE Playbook 操作模型阶段**

<!-- English original
Typically, an SRE team is mostly operating in one of these areas at any given time. Each phase has a set of KPIs attached to it. This allows us to identify the areas in most need of SRE contributions and to determine when our work is “good enough” in a given area and we can move forward to the next area.
-->

通常情况下，一个 SRE 团队在任何特定时间大多在其中一个地区运作。每阶段都有一套 KPIs 附着在它上。这使得我们可以确定最需要 SRE 贡献的领域，并确定我们何时在某一领域“做得足够好”，我们可推进下一个领域。

<!-- English original
We expect a team to follow the phases sequentially, unless the KPIs (and conversations with the product group team) strongly suggest a different ordering. It is typical for nascent engagements to spend more time in Phases 1 to 3, while more mature engagements typically linger in Phases 5 and 6, where the deepest projects typically take place, while still keeping an eye on the KPIs for the earlier phases.
-->

我们期望一个团队会依次跟踪各阶段，除非 KPIs（以及与产品组的谈话）强烈建议不同的订单。初创的聘用通常在第一至第三阶段花费更多时间，而成熟的聘用则通常在第五和第六阶段停留，其中最深层的项目通常在进行，同时在较早阶段仍注意 KPIs。

<!-- English original
As we execute projects in each phase, we identify problems common to many SRE teams and codify their solutions as *SRE patterns*, reusable project blueprints that have already been executed by more than one team and have proven to positively impact one or more SRE Playbook KPIs.
-->

当我们在每一个阶段执行项目时，我们发现许多 SRE 团队共有的问题，并将其解决方案编纂为*SRE 模式*，可重复使用的项目蓝图，这些蓝图已经由一个以上的团队执行，并且已经证明对一个或多个 SRE Playbook KPIs 产生了积极影响。

<!-- English original
<a id="sec-38"></a>
-->

<a id="sec-38"></a>

<!-- English original
### Scaling SRE in Azure
-->

### 在 Azure 扩大 SRE 的应用规模

<!-- English original
There are limits to the impact of working service by service, and the scale of the Microsoft Cloud requires delivering quality while maintaining sublinear investment in SRE. The Azure SRE team has identified three patterns that allow us to work increasingly broadly:
-->

工作服务按服务的影响有限度，微软云的规模要求提供质量，同时维持子线投资 SRE。Azure SRE 团队确定了三种模式，让我们能够日益广泛开展工作：

<!-- English original
**Scaling SRE through common infrastructure**
-->

**SRE 通过共同基础设施扩大**

<!-- English original
The Azure services mostly follow a few standardized architectural patterns and typically rely on a limited number of underlying compute platforms (such as Azure Kubernetes Service and Service Fabric). We are currently partnering with platform teams to contribute to the intrinsic reliability of these platforms and improve them for everyone.
-->

阿祖尔服务大多遵循少数标准化建筑模式，一般依赖数量有限的基础计算平台（如阿祖尔 Kubernetes 服务和服务法布里克）。我们目前正在与平台团队合作，促进这些平台的内在可靠性，并为所有人改进这些平台。

<!-- English original
**Scaling SRE via horizontal capabilities**
-->

**SRE 通过水平能力**

<!-- English original
We encode SRE experience into internal Azure engineering systems and create patterns that simplify adoption. Some examples include the Service Health SRE team, which works on making SLOs better for all of Azure through software, and the Change SRE team, which aims to make every change to the Microsoft Cloud fundamentally safer.
-->

我们把 SRE 经验编码到内部的 Azure 工程系统，并创造出简化采用的方式。一些例子包括服务健康 SRE 团队通过软件努力让 SLO 为全阿苏尔人更好，以及改变 SRE 团队，其目的是让微软云的每一个改变从根本上更安全。

<!-- English original
**Scaling SRE through standards**
-->

**通过标准扩大 SRE**

<!-- English original
We shift reliability and quality features left, moving them closer to developers, detect outage-triggering patterns in code as it is written, and provide guidance to developers in their inner loop (integrated development environments, continuous integration).
-->

我们转移了剩下的可靠性和质量特性，把它们更接近开发者，检测服务中断 - 编译时的代码触发模式，并在他们的内环（集成开发环境，连续集成）中为开发者提供指导。

<!-- English original
<a id="sec-39"></a>
-->

<a id="sec-39"></a>

<!-- English original
### SRE Return on Investment
-->

### SRE 的投资回报率

<!-- English original
Ultimately, Azure services need to achieve the required quality goals. Whether they leverage SRE to do that or not is a business question, not a technical one.
-->

归根结底，阿祖尔服务需要实现所要求的质量目标。他们是否利用 SRE 来做到这一点是一个商业问题，而不是一个技术问题。

<!-- English original
In the last couple of years, our organization has grown to roughly 200 SREs, a strong indication from the business that it is worth investing in the Azure SRE approach to achieve quality objectives.
-->

在过去几年里，我们的组织已经发展到大约 200SRE，这有力地表明，为了实现质量目标，应该投资于 AzureSRE 方法。

<!-- English original
To assist with the business decisions, we initially developed a structured return on investment framework that tied our outcomes directly to estimates of financial returns. However, we found that reducing SRE’s value to a dollar amount did not fully capture its impact. The more compelling evidence came from Azure’s division-level quality KPIs. Analyzing service performance on these KPIs, we observed that SRE-supported services consistently improved faster in the areas of focus of our SRE teams.
-->

为了协助作出商业决定，我们最初制定了一个结构化的投资回报框架，将我们的成果与财政回报的估计数直接挂钩。然而，我们发现，将 SRE 的价值降低到 1 美元金额并不能充分反映其影响。更令人信服的证据来自阿苏尔的师级质量 KPIs。分析这些 KPIs 的服务业绩，我们观察到 SRE-支持的服务在我们的 SRE 个团队的重点领域持续得到更快的改进。

<!-- English original
There is a distinct benefit in having an entire organization focused on quality and reliability outcomes. Despite the initial onboarding cost of establishing a partnership, our observation is that this model leads to faster, more sustained improvement than asking product teams to address the same areas independently.
-->

使整个组织注重质量和可靠性结果，有明显的好处。尽管建立合作伙伴关系最初的入职成本，但我们观察到，这一模式导致更快、更持久的改进，而不是要求产品团队独立处理同样的领域。

<!-- English original
<a id="sec-40"></a>
-->

<a id="sec-40"></a>

<!-- English original
### Takeaways
-->

### 要点

<!-- English original
This case study describes the evolution of the Azure SRE organization so far, from roughly 40 people in 2015 working on a handful of independent engagements to a cohesive organization of over 200 engineers, deeply embedded in Azure’s reliability strategy.
-->

这个案例研究描述了阿祖尔 SRE 组织迄今的演变，从 2015 年从事少数独立业务的约 40 人发展到由 200 多名工程师组成的团结组织，这深深扎根于阿祖尔的可靠性战略之中。

<!-- English original
Looking back, a few things stand out. First, codifying our learning journey in a written, repeatable, data-driven playbook provided a shared understanding of goals and patterns, accelerating expansion and laying the foundation for SRE engagements.
-->

回首往事，有些事情很突出。首先，用书面的、可重复的、数据驱动的游戏本来编纂我们的学习历程，为目标和模式提供了共同的理解，加快扩展，并为 SRE 参与奠定基础。

<!-- English original
As we grew, we realized that service-by-service growth would not scale across all of Azure. This led to the identification of ways to scale sublinearly, such as investing in platform SRE teams dedicated to common infrastructure, building horizontal capabilities, and shifting left through standards.
-->

随着我们的增长，我们意识到服务逐项增长不会在阿苏尔全境扩大。这导致确定了如何进行分线规模化，例如投资平台 SRE 专门建设共同基础设施的团队，建设水平能力，左转通过标准。

<!-- English original
Finally, we learned that the strongest argument for SRE investment was not cost savings but rather a tangible difference in quality and reliability between SRE-supported and non-SRE-supported services.
-->

最后，我们了解到，SRE 投资的最有力论据不是节省费用，而是 SRE- 得到支助的服务和非 SRE-得到支助的服务在质量和可靠性上的实际差别。

<!-- English original
The model described <a id="ref-id1523"></a><a id="ref-id1524"></a><a id="ref-id1525"></a>here is not in a final state. We continuously evolve our playbook and engagement model, adapting to changes in infrastructure, engineering systems, product portfolios, and customer needs.
-->

描述<a id="ref-id1523"></a> <a id="ref-id1524"></a> <a id="ref-id1525"></a>的模型在此没有处于最终状态。我们不断发展我们的游戏本和接触模式，适应基础设施、工程系统、产品组合和客户需求的变化。

<!-- English original
<a id="sec-41"></a>
-->

<a id="sec-41"></a>

<!-- English original
## Disney Global SRE: Embedding Reliability Across the Magic
-->

## 迪士尼全球 SRE：让可靠性融入每一处体验

<!-- English original
*By Jason Cox*
-->

*作者：Jason Cox*

<!-- English original
Disney’s Global Systems/Site Reliability Engineering organization is a centralized team of reliability experts embedded across business units throughout The Walt Disney Company. Rather<a id="ref-wdc_outfocex"></a><a id="ref-outfoc_wdc"></a> than operating as a traditional shared services or ticket-driven operations group, Global SRE functions as a long-lived reliability partner, aligning engineering effort directly to evolving business outcomes.
-->

迪士尼全球系统/站点可靠性工程组织是一个由整个华特迪士尼公司各个业务单位组成的可靠性专家集中团队。相反<a id="ref-wdc_outfocex"></a> <a id="ref-outfoc_wdc"></a> 而不是作为一个传统的共享服务或由票务驱动的运营集团运作，Global SRE 作为一个长寿的可靠性合作伙伴，直接将工程努力与不断发展的业务结果相配合。

<!-- English original
While some engagements are time-bound, many SRE partnerships persist for years. As business units move from one product to the next, or from one major iteration to another, SRE involvement often pivots rather than ends. This continuity allows SREs to build deep institutional knowledge of the business, its systems, and its operating rhythms, dramatically increasing their effectiveness over time.
-->

虽然有些参与是有时限的，但许多伙伴关系 SRE 持续了多年。随着企业单位从一个产品转移到另一个产品，或者从一个主要迭代转移到另一个产品，SRE 参与往往会比起结束。这种连续性使得 SRE 能够建立关于业务，其系统，以及操作节奏的深层机构知识，随着时间的推移，其有效性大大提高。

<!-- English original
The result is a model that combines centralized leverage, local context, and long-term trust.
-->

结果形成了一种将集中杠杆，地方背景，长期信任相结合的模式。

<!-- English original
<a id="sec-42"></a>
-->

<a id="sec-42"></a>

<!-- English original
### Embedded SRE: From Transactional to Relational
-->

### 嵌入式 SRE：从处理事务转向建立关系

<!-- English original
Historically, centralized operational teams often worked transactionally. Requests flowed through ticket queues, success was measured by throughput, and interaction with business teams happened primarily during outages. While this approach provided structure and measurable output, it often failed to deliver real improvements or innovation, and it created distance and frustration. Business teams had little understanding of the SREs’ role or value and were frequently frustrated by a lack of alignment with their business needs. Conversely, SREs were often disconnected from core business drivers and hindered by slow progress in automating processes or creating more humane operational patterns.
-->

历史上，集中行动团队往往在业务上运作。请求通过票务排队流出，成功通过吞吐量衡量，与商业团队的互动主要发生在服务中断期间。虽然这种方法提供了结构和可衡量的产出，但往往未能带来真正的改进或创新，并造成了距离和挫折感。商业团队对 SRE 的角色或价值了解甚少，经常因与业务需求不协调而感到沮丧。相反，SRE 往往与核心业务驱动力脱节，并受到进程自动化或创造更人道的业务模式进展缓慢的阻碍。

<!-- English original
Disney’s move to embedded SRE fundamentally changed this dynamic.
-->

迪士尼的嵌入式 SRE 从根本上改变了这种动态。

<!-- English original
When Disney began embedding SRE teams within its business and product teams, something remarkable happened. SREs started to truly understand the business. The voice at the other end of a ticket became a colleague and lunch buddy. SREs gained visibility into the entire system: people, culture, technology, business challenges, and wins.<sup><a id="ref-id1526-marker"></a>[8](#ref-id1526)</sup> Meanwhile, the technology and product teams gained empathetic partners who knew the business and could deliver solutions better, faster, safer, and, of course, more happily.
-->

当迪士尼开始在其业务和产品团队内嵌入 SRE 团队时，发生了一些引人注目的事情。SRE 开始真正理解业务。一张票的另一端的声音成为了同事和午餐伙伴。SRE 在整个系统中获得了知名度：人、文化、技术、商业挑战以及胜利。<sup><a id="ref-id1526-marker"></a>[8](#ref-id1526)</sup> 与此同时，技术和产品团队获得了理解企业的热情伙伴，可以提供更好、更快、更安全的解决方案，当然，还可以更快乐地提供解决方案。

<!-- English original
Leveraging their expertise as systems thinkers, SREs could now optimize end-to-end reliability in ways deeply aligned with what the business needed. By working alongside product and engineering teams, SREs gained a firsthand understanding of how systems were built, how they evolved, and how failures affected real people and real experiences. Systems were no longer abstract collections of components; they were sociotechnical ecosystems shaped by culture, people, constraints, and goals.
-->

利用其作为系统思考者的专门知识，SRE 现在可以以与业务需要高度一致的方式优化端到端的可靠性。通过与产品和工程团队合作，SRE 获得了对系统如何构建，如何演变，以及失败如何影响真实人和真实经验的第一手了解。系统不再是抽象的组件集；它们社会技术是由文化、人、制约和目标形成的生态系统。

<!-- English original
Proximity breeds empathy. Empathy builds trust. Trust accelerates velocity.<sup><a id="ref-id1527-marker"></a>[9](#ref-id1527)</sup>
-->

亲近性产生共鸣。爱心建立信心。信任加速速度。<sup><a id="ref-id1527-marker"></a>[9](#ref-id1527)</sup>

<!-- English original
<a id="sec-43"></a>
-->

<a id="sec-43"></a>

<!-- English original
### Aligning SRE with Business Goals
-->

### 让 SRE 与业务目标保持一致

<!-- English original
Alignment begins before technical work starts and continues throughout the lifecycle of the partnership. Global SRE does not accept work as a stream of operational requests. Instead, engagements are framed around business objectives, reliability risks, and desired outcomes.
-->

调整工作在技术工作开始之前开始，并在整个伙伴关系的整个生命周期中继续进行。Global SRE 不接受作为业务请求流的工作。相反，参与是围绕业务目标、可靠性风险和预期成果进行的。

<!-- English original
Embedded SREs participate directly in planning conversations alongside product, engineering, and business leaders. Together, they translate goals—such as protecting guest experience, enabling creative delivery timelines, or ensuring revenue continuity—into concrete reliability targets.<sup><a id="ref-id1528-marker"></a>[10](#ref-id1528)</sup>
-->

嵌入 SRE 与产品，工程，商业领袖一起直接参与规划对话。它们共同将目标——例如保护客人的经验、促成创造性的交付时间表或确保收入的连续性——转化为具体的可靠性目标。<sup><a id="ref-id1528-marker"></a>[10](#ref-id1528)</sup>

<!-- English original
This alignment is typically captured through lightweight engagement agreements that answer a small but critical set of questions:

- What business outcomes are we protecting or enabling *right now*?
- What reliability risks threaten those outcomes?
- What does “reliable enough” mean for this system or event?
- How will success be measured (e.g., SLOs, error budgets, readiness milestones)?
-->

这种调整一般通过轻量级的接触协议来体现，该协议回答的是一小堆但很关键的问题：

- 我们保护或扶持哪些商业成果*现在*？
- 哪些可靠性风险威胁着这些结果？
- “可靠性足够”对这一制度或事件意味着什么？
- 如何衡量成功（例如 SLO、错误预算、准备阶段性目标）？

<!-- English original
Importantly, these agreements are revisited and refreshed as the business evolves. As products mature, retire, or pivot, the SRE focus shifts accordingly, without losing the continuity of context and trust that comes from long-term partnership.
-->

重要的是，随着业务的发展，这些协议将重新审视和刷新。随着产品的成熟，退休，或支点，SRE 重点相应转移，不丧失来自长期伙伴关系的背景和信任的连续性。

<!-- English original
<a id="sec-44"></a>
-->

<a id="sec-44"></a>

<!-- English original
### Centralized SRE: Scaling Reliability Without Losing Context
-->

### 集中式 SRE：在扩大规模的同时保留业务背景

<!-- English original
While embedding builds trust locally, centralization enables scale. Global SRE leadership maintains a cross-enterprise view spanning Disney’s diverse technology landscape, from media and streaming platforms to theme park systems and creative production pipelines.
-->

在嵌入建立地方信任的同时，集中化可以实现规模化。全球 SRE 领导保持跨企业的视野，跨越迪士尼的多样技术景观，从媒体和流媒体平台到主题公园系统和创意生产管道。

<!-- English original
This vantage point allows SREs to:

- Identify patterns across teams.
- Codify best practices.
- Invest in shared tooling and platforms.
- Provide consistent training and career development.
-->

这个有利点允许 SRE：

- 确定各队的格局。
- 编纂最佳做法。
- 投资于共享工具和平台。
- 提供一贯的培训和职业发展。

<!-- English original
A key example was Disney’s transition toward declarative infrastructure and infrastructure as code. Centralized SRE teams developed reference architectures, tooling, and training, while embedded SREs adapted those patterns to local business needs. This enabled them to adapt and refine approaches to managing infrastructure, building CI/CD pipelines, instrumenting applications, and deploying workloads at scale to the public cloud.
-->

迪士尼向作为规范的宣示性基础设施和基础设施过渡就是其中一例。集权 SRE 团队开发了参考架构，工具，和培训，而嵌入 SRE 则将这些模式适应当地商业需求。这使得它们能够调整和完善基础设施管理、CI/CD 管道建设、仪器应用以及规模化地将工作量部署到公众云中的方法。

<!-- English original
An essential goal for SRE leadership is to develop both the functional expertise of embedded SREs and their deep knowledge of the businesses they support. This is a challenge to balance, given high business demands and the scarcity of SRE talent. However, it is possible, as Disney discovered. Solutions have included cross-team forums for sharing best practices, centralized training programs, and proactive rotation of SREs between teams. As an example, SREs moving between business units often learn as much as they contribute, facilitating cross-pollination and elevating Global SRE practices across Disney.
-->

SRE 领导的一个基本目标是既发展嵌入式 SRE 的功能专长，又发展他们对所支持的企业的深刻了解。鉴于业务需求高，人才匮乏 SRE，这是平衡的挑战。然而，正如迪士尼发现的，这是可能的。解决方案包括建立跨团队论坛，以分享最佳做法，实施集中式培训方案，以及积极主动地在各团队之间轮换 SRE。例如，SRE 企业单位之间的移动往往学习其贡献的同样多，促进交叉保值，提升全球 SRE 在迪士尼的实践。

<!-- English original
<a id="sec-45"></a>
-->

<a id="sec-45"></a>

<!-- English original
### Engagements That Pivot, Not End
-->

### 调整协作方向，延续合作

<!-- English original
In practice, most SRE engagements at Disney do not have a hard “end date.”
-->

迪士尼的多数 SRE 人没有难于“结束日期”。

<!-- English original
As one product stabilizes, another emerges. As a platform matures, new integrations, features, or business priorities arise. In these cases, the SRE partnership pivots rather than disengages, shifting focus while preserving continuity.
-->

随着一种产品的稳定，另一种产品出现。随着平台的成熟，出现了新的整合，特征，或商业重点。在这些情况下，SRE 伙伴关系的支点而不是脱离，转移了重点，同时保持了连续性。

<!-- English original
This pivoting model has several advantages:

- Deep understanding of the business reduces ramp-up time.
- Historical context informs better reliability decisions.
- Trust accelerates adoption of new practices.
- SRE effort stays aligned with what matters now, not what mattered last year.
-->

这种支点模式有几种优点：

- 深入了解业务，减少上坡时间。
- 历史背景为更好的可靠性决定提供了依据。
- 信任加速采用新的做法。
- SRE 努力与现在的要紧，而不是去年的要紧，保持一致。

<!-- English original
That said, pivoting is intentional, not automatic. SRE leadership and business partners regularly reassess:

- Is SRE effort still aligned to meaningful outcomes?
- Is the partnership still mutually supported?
- Is this the best use of scarce SRE capacity right now?
-->

也就是说，支点是故意的，而不是自动的。SRE 领导和商业伙伴定期重新评估：

- SRE 努力是否仍然与有意义的结果一致？
- 伙伴关系是否仍然相互支持？
- 这是目前最能利用稀缺能力 SRE 吗？

<!-- English original
When the answer is yes, the engagement evolves. When it is no, SREs redeploy.
-->

当答案是肯定的，约定会演变。当是否时，SRE 调用。

<!-- English original
<a id="sec-46"></a>
-->

<a id="sec-46"></a>

<!-- English original
### How Disney Organizes On-Call
-->

### 迪士尼如何安排值班

<!-- English original
On-call at Disney is treated as a signal of system health, not a burden to absorb.
-->

值班在迪士尼被作为系统健康信号，而不是承担负担。

<!-- English original
The teams that build systems are expected to own their operation. SREs partner with those teams to design humane, sustainable on-call models by improving alert quality, clarifying escalation paths, and aggressively reducing toil.<sup><a id="ref-id1529-marker"></a>[11](#ref-id1529)</sup>
-->

建造系统的团队预计将拥有自己的运营权。SRE 与这些团队合作，通过提高告警质量，澄清升级路径，并大力减少琐务<sup><a id="ref-id1529-marker"></a>[11](#ref-id1529)</sup>，设计人道、可持续的值班模式。

<!-- English original
Because Disney operates many different types of systems, the on-call model adapts to the context. For online products, teams may run joint SRE and developer rotations, page SREs first with developer escalation, or use mixed rotations. In some high-tier or commercial off-the-shelf environments, SRE owns on-call directly while investing heavily in automation so that systems largely run themselves. In theme park attractions, SRE may be engaged to support systems through deployment before local park engineering teams assume operational ownership, reengaging only if issues become chronic. In media content production, SRE may engage to help with platform reliability for the content pipeline, providing their expertise while production teams directly support the show.
-->

由于迪士尼公司运营着许多不同类型的系统，值班模型适应了上下文。对于在线产品，团队可以运行联合 SRE 和开发者旋转，第 SRE 页首先与开发者升级，或者使用混合旋转。在一些高层次或商业的现成环境中，SRE 直接拥有值班，同时大量投资自动化，使系统基本能运行。在主题公园景点中，SRE 可能在当地公园工程团队承担业务所有权之前，通过部署参与支持系统，只有在问题变得长期存在时才能重新出现。在媒体内容制作方面，SRE 可能参与帮助内容管道的平台可靠性，提供其专业知识，同时制作团队直接支持节目。

<!-- English original
Ideally, SREs do not act as a permanent on-call backstop. However, during high-visibility events or periods of elevated risk, they may temporarily participate in on-call rotations or provide dedicated coverage. These engagements are deliberate, with the explicit goal of reducing future operational load through better system design.
-->

理想的，SRE 不作为永久值班的后卫。然而，在高可见度事件或风险高的时期，他们可以临时参与值班轮值或提供专用覆盖。这些参与是精心进行的，明确目标是通过更好的系统设计减少今后的业务负荷。

<!-- English original
If on-call pain persists, it is treated as feedback, not failure.<sup><a id="ref-id1530-marker"></a>[12](#ref-id1530)</sup>
-->

值班如果疼痛持续，则被视为反馈，而不是失败。 <sup><a id="ref-id1530-marker"></a>[12](#ref-id1530)</sup>

<!-- English original
<a id="sec-47"></a>
-->

<a id="sec-47"></a>

<!-- English original
### What We Got Wrong: Leadership Alignment Must Be Ongoing
-->

### 我们的教训：领导层需要持续协调

<!-- English original
One of the most important lessons Disney’s Global SRE organization learned came from a failure.
-->

迪士尼全球 SRE 组织学到的最重要教训之一，就是失败。

<!-- English original
In one engagement, SREs were embedded with a team that initially supported modern reliability practices. Over time, leadership within the business unit changed. The new leadership preferred a more traditional IT operating model, centralized control, heavy process, and transactional delivery.
-->

在一次接触中，SRE 被嵌入了最初支持现代可靠性实践的团队。随着时间的推移，业务单位内部的领导力发生了变化。新领导更倾向于采用更传统的 IT 操作模式，集中控制，重流程，交易交付。

<!-- English original
Rather than recognizing the shift and pivoting or exiting early, the SRE team doubled down, investing additional energy in trying to convince the new leaders to adopt newer ways of working. This created tension, eroded trust, and began to burn out the SREs involved. The engagement eventually ended, but not before unnecessary damage to morale and the partnership.
-->

与其承认这一转变，以及支点或提前退出，SRE 团队翻了一番，投入了额外的精力来试图说服新领导人采取更新的工作方式。这造成了紧张，侵蚀了信任，并开始烧掉所涉及的 SRE。接触最终结束，但不会在对士气和伙伴关系造成不必要的损害之前结束。

<!-- English original
The lesson was clear: SRE partnerships require sustained leadership support. Alignment is not a one-time agreement. It must be continuously renewed.
-->

经验教训是明确的：SRE 伙伴关系需要持续的领导支持。校正不是一次性协议。必须不断更新。

<!-- English original
SRE resources are scarce. There are always other products, platforms, and teams where SREs’ expertise is welcomed and can deliver meaningful impact.
-->

SRE 资源稀缺。总是有其他产品、平台和团队受到欢迎 SRE 的专业知识，并能够产生有意义的影响。

<!-- English original
Don’t go where you are not invited.
-->

也不要去没有邀请你的地方。

<!-- English original
And don’t stay where the invitation has quietly expired.
-->

也不要停留在邀请已悄悄到期的地方。

<!-- English original
Graceful pivots (or exits) protect teams, preserve trust, and ensure SRE effort remains focused on outcomes that matter.
-->

优雅的皮沃茨（或退出）保护团队，保持信任，并确保 SRE 努力仍然侧重于重要的结果。

<!-- English original
<a id="sec-48"></a>
-->

<a id="sec-48"></a>

<!-- English original
### The Results
-->

### 取得的成果

<!-- English original
The combination of centralized coordination, deep embedding, and long-term continuity has delivered meaningful results across Disney. Global SRE has introduced automation, observability, and resilience practices into domains ranging from cloud native platforms to cyber-physical systems supporting attractions and creative production pipelines.
-->

集中协调，深入嵌入，长期连续性的结合，在迪士尼各地都带来了有意义的成果。全球 SRE 将自动化，可观测性，韧性等实践引入了从云原平台到支持吸引和创造性生产管道的网络物理系统等多个领域。

<!-- English original
Reliability is no longer an afterthought. It is a shared responsibility and a core capability that enables Disney to deliver magical experiences at global scale.
-->

可靠性不再是事后考虑。这是一项共同的责任和核心能力，它使迪士尼能够在全球范围提供神奇的经验。

<!-- English original
Business leaders consistently<a id="ref-id1531"></a><a id="ref-id1532"></a> describe Global SRE not as a service provider but as a trusted partner—one that understands the business deeply and evolves alongside it.<sup><a id="ref-id1533-marker"></a>[13](#ref-id1533)</sup>
-->

商业领袖一致<a id="ref-id1531"></a><a id="ref-id1532"></a> 将全球 SRE 描述为不是服务提供者，而是信任的伙伴——一个对企业有深刻理解并与之并存的发展。<sup><a id="ref-id1533-marker"></a>[13](#ref-id1533)</sup>

<!-- English original
<a id="sec-49"></a>
-->

<a id="sec-49"></a>

<!-- English original
## How SRE Collaborates with Its Partners
-->

## SRE 如何与合作方协作

<!-- English original
Effective collaboration <a id="ref-id1534"></a><a id="ref-id1535"></a>is the foundation of any SRE engagement. It’s required to foster a strong partnership between SRE and product development teams that is built on trust, transparency, and continuous improvement. Together, SRE and development teams strive to enhance product reliability, manage risks, and maximize developer velocity.
-->

有效的合作<a id="ref-id1534"></a><a id="ref-id1535"></a>是任何 SRE 个参与的基础。需要促进 SRE 与基于信任、透明度和持续改进的产品开发团队之间的强大伙伴关系。共同 SRE 和开发团队努力提高产品可靠性，管理风险，并最大限度地提高开发者的速度。

<!-- English original
Ideally, SREs engage throughout the entire service lifecycle, starting with the requirements and design phase and continuing throughout the implementation phase. The launch phase is an important one to consider, because it is traditionally perceived as a bottleneck, but it does not have to be.
-->

理想的情况是，SRE 在整个服务周期内参与，从要求和设计阶段开始，并在整个实施阶段继续。发布阶段是重要的一个需要考虑的阶段，因为它传统上被认为是一个瓶颈，但不必是。

<!-- English original
<a id="sec-50"></a>
-->

<a id="sec-50"></a>

<!-- English original
### SRE and Product Management
-->

### SRE 与产品管理

<!-- English original
Most organizations <a id="ref-id1536"></a><a id="ref-id1537"></a>apply some form of product management to steer the strategic direction of their software product portfolio and to ensure that product development is focused on the right priorities. Engaging with product management is an opportunity that SRE should not let slip.
-->

<a id="ref-id1536"></a> <a id="ref-id1537"></a> 大多数组织采用某种形式的产品管理来指导其软件产品组合的战略方向，并确保产品开发侧重于正确的优先事项。参与产品管理是一个不应漏掉的机会 SRE。

<!-- English original
Traditionally, product managers often focus on functional requirements: what features the product has, and what it can do. They identify the features users desire most and attempt to build a convincing overall product out of these.
-->

传统上，产品管理人员往往注重功能要求：产品有什么特征，能做什么。它们确定了用户最渴望的特性，并试图从这些特性中建立一个令人信服的总体产品。

<!-- English original
Nonfunctional requirements often play a secondary role or are overlooked entirely. SRE can be an advocate for reliability-related nonfunctional requirements such as availability, response time, throughput, cost efficiency, data integrity, and so on. Raising awareness of their importance can help get reliability work prioritized appropriately and balance the investment between delivering functional and nonfunctional requirements.
-->

非功能性要求往往起次要作用或完全被忽视。SRE 可以倡导与可靠性相关的非功能性要求，如可用性，响应时间，吞吐量，成本效率，数据完整性等。提高对这些职能重要性的认识，有助于适当确定可靠性工作的优先顺序，并平衡提供功能性要求和非功能性要求之间的投资。

<!-- English original
The most important aspect of this is building a shared understanding of the business relevance of nonfunctional requirements. Quantifying the business impact of an outage or a service that is too slow with appropriate metrics, such as customer attrition or dollars lost, can help build that understanding. The next step is clearly defining the requirements. SLOs (see [Chapter 8](08-Service-Level-Objectives.md#ref-ch08)) are a great way to quantify many nonfunctional requirements; ideally, the product manager can drive the SLO definition using their deep expertise in user needs.
-->

最重要的方面是就非功能性要求的商业相关性形成共同的理解。量化某项服务中断或一项服务在适当计量方面过于缓慢，如客户减员或美元损失等，其业务影响有助于建立这种理解。下一步是明确界定各项要求。SLO （见[第 8 章](08-service-level-objectives.md#ref-ch08)）是量化许多非功能性要求的绝佳方法；理想的做法是，产品管理者可以使用他们在用户需求方面的深层专业知识来驱动 SLO 定义。

<!-- English original
It is important to maintain this awareness of reliability concerns over time. We recommend periodic syncs with product management, where SRE details the user impact of recent outages and other reliability issues, such as general slowness. Postmortems can be a great source of material for these conversations—and writing postmortems with product management as a target audience in mind can help SREs focus on the business impact of an outage.
-->

随着时间的推移，必须保持这种对可靠性关切的认识。我们建议与产品管理定期同步，其中 SRE 详细介绍了近期服务中断的用户影响，以及其他可靠性问题，如一般慢化。事后复盘 可以为这些对话提供大量材料——写作事后复盘，同时牢记产品管理是目标受众，有助于 SRE 专注于服务中断 的商业影响。

<!-- English original
Finally, working with product management supports SRE in maintaining a nuanced view of priorities. Investments in reliability or infrastructure health must always be balanced with feature investments. A deeper shared understanding of business priorities, user needs, and technical constraints across product management, product development, and SRE enables SRE to deliver greater strategic value.
-->

最后，与产品管理合作支持 SRE 保持对优先事项的细微了解。对可靠性或基础设施健康的投资必须始终与特色投资相平衡。加深对企业优先事项、用户需求以及产品管理、产品开发 SRE 的技术制约的共同理解，使 SRE 能够产生更大的战略价值。

<!-- English original
<a id="sec-51"></a>
-->

<a id="sec-51"></a>

<!-- English original
### Service Lifecycle Engagement
-->

### 贯穿服务生命周期的协作

<!-- English original
SRE teams can collaborate<a id="ref-srvlfc_sre"></a><a id="ref-cloab_srvlfeng"></a> with product development teams throughout the service lifecycle through joint engineering projects, integrating their reliability expertise from the earliest stages to service launch and beyond. It is crucial to align SRE efforts and engagements with business priorities and the SRE mission. Importantly, SREs should undertake projects only where their expertise significantly enhances value.
-->

SRE 团队可以通过联合工程项目，在整个服务周期与产品开发团队合作<a id="ref-srvlfc_sre"></a><a id="ref-cloab_srvlfeng"></a>，将他们的可靠性专业知识从最初阶段整合到服务启动及之后。至关重要的是，SRE 努力和参与与业务优先事项和 SRE 任务保持一致。重要的是，SRE 只有在其专门知识能大大提高价值的情况下，才应开展项目。

<!-- English original
SRE engagement is most effective when it begins early in the software development lifecycle, ideally <a id="ref-id1538"></a>during the design phase. Engaging early, before any code is committed, enables SREs to recommend designs that might be more challenging or costly to implement retroactively. SREs’ extensive experience across diverse systems, infrastructure, and tooling, coupled with their exposure to production incidents, uniquely positions them to offer architectural and production insights. Involvement during the development phase, such as coauthoring or reviewing architectural designs, allows them to influence the implementation from an early stage. Participating in implementation helps SRE build familiarity and operational experience before launch, which is particularly advantageous for sustained engagements.
-->

SRE 接触在软件开发生命周期早期开始，理想情况下<a id="ref-id1538"></a>在设计阶段开始，效果最为有效。在任何代码承诺之前尽早参与，使 SRE 能够建议可能更具挑战性或成本更高的设计，以追溯实施。SRE 不同系统、基础设施和工具的广泛经验，加上他们接触生产事件，使他们具有独特的地位，提供建筑和生产方面的见解。开发阶段的参与，如共同编写或审查建筑设计，使它们能从早期阶段就影响实施。参与实施有助于 SRE 在发布前积累熟悉程度和业务经验，这对于持续参与特别有利。

<!-- English original
Defining SLOs <a id="ref-id1539"></a>early is particularly important: a service targeting 99.99% latency under 10 ms requires a fundamentally different design from a service targeting 99% latency under 250 ms. Product managers, developers, and SREs should be iterating on SLOs early in the design of every new feature so that the implementation and running costs of delivering the SLOs can be judged against the value that delivering them brings to users.
-->

定义 SLO <a id="ref-id1539"></a>早期特别重要：针对 10 ms 以下 99.99%延迟的服务需要与针对 250 ms 以下 99%延迟的服务有根本不同的设计。产品管理者，开发者，和 SRE 应该尽早在设计每个新功能时都进行延时 SLO，这样就可以根据交付给用户的价值来判断交付 SLO 的实施和运行成本。

<!-- English original
Throughout the engagement, maintaining regular and open communication channels between SRE and product development teams at both the individual contributor and leadership levels is essential to strengthen collaboration. This often includes weekly sync meetings, where SREs and developers discuss recent incidents, operational work, and upcoming production changes (see the sidebar [“Production Meetings”](06-Organizational-Structures-for-SRE.md#ref-ch06_production_meetings)). These meetings aim to improve operations and increase transparency and alignment between the teams. Beyond team-level meetings, SRE and developer leads should regularly convene to manage the overall engagement strategy. This close collaboration ensures that SRE work is primarily proactive.
-->

在整个参与过程中，保持 SRE 和产品开发团队之间定期和公开的交流渠道，无论是个人贡献者还是领导者，对于加强合作都至关重要。这经常包括每周同步会议，其中 SRE 和开发者讨论最近的事件，操作工作，以及即将到来的制作变化（见侧栏[“会议”](06-organizational-structures-for-sre.md#ref-ch06_production_meetings)。这些会议的目的是改进业务，提高透明度，提高各团队之间的协调。除了团队级会议之外，SRE 和开发者领导应定期召开会议，以管理总体参与战略。这种密切合作确保 SRE 工作主要是主动的。

<!-- English original
SRE teams at Google frequently engage with multiple product development teams or services. When engagement occurs only at the team level, without assigning individual responsibility, it can lead to a diffusion of responsibility where clear ownership is lacking; if everyone’s responsible, then no one’s responsible. However, assigning an individual SRE to a product development team can quickly cause them to become overloaded by the volume of requests.
-->

SRE 团队在 Google 经常与多个产品开发团队或服务进行接触。如果参与只在团队一级进行，而没有指定个人责任，那么，在没有明确所有权的情况下，就会导致责任的分散；如果每个人都负有责任，那么就没有人负有责任。然而，将个人 SRE 分配给一个产品开发团队，会很快导致他们因请求量过大而超负荷。

<!-- English original
Engagements often involve two types of work:
-->

参与往往涉及两类工作：

<!-- English original
**Reactive**
-->

**被动响应阶段**

<!-- English original
Handling interrupts, tickets, design reviews, and questions
-->

处理中断、罚单、设计审查和问题

<!-- English original
**Proactive**
-->

**主动预防阶段**

<!-- English original
Working on engineering projects and roadmapping the future of the engagement
-->

制订工程项目和规划今后参与的路线图

<!-- English original
For reactive work, balancing the load across the SRE and product development teams is important. For proactive work, having a service TL who is accountable for the service to provide technical leadership is useful for SRE. The goal of the service TL is to build a closer relationship with the product development team, collaborate on the technical roadmap, and coordinate the long-term direction of the engagement.

> **Tip**
>
> Centering engagements solely around SRE being on-call is an antipattern. On-call <a id="ref-id1540"></a>is a means to an end, providing developers and SREs with an opportunity to learn more about their services and generate ideas for engineering projects that enhance reliability and reduce operational work.
-->

对于被动工作，平衡整个 SRE 和产品开发团队的负载很重要。对于主动工作，拥有服务 TL 谁负责提供技术领导服务是有用的 SRE。服务 TL 的目标是与产品开发团队建立更紧密的关系，在技术路线图上合作，协调参与的长期方向。

> **提示**
>
> 仅约 SRE 是值班的中心约定是一种反派。值班 <a id="ref-id1540"></a>是达到目的的手段，为开发者和 SRE 提供了更多地了解其服务的机会，并为工程项目产生增强可靠性和减少操作工作的想法。

<!-- English original
It is important that operational and on-call responsibilities are shared between the SRE and product development teams to avoid imbalance. This can take various forms, including:

- SRE and product development teams share a common on-call rotation.
- SRE is primary on-call but can escalate issues to the product development team for additional support, or the other way around.
- SRE is on-call for infrastructure failures, while developers are on-call for application failures.
-->

为了避免不平衡，SRE 和产品开发团队之间必须分担业务和值班责任。其形式多种多样，包括：

- SRE 和产品开发团队共享一个常见的轮值。
- SRE 是初级值班，但可以将问题升级到产品开发团队，以获得额外的支持，或者相反。
- SRE 是针对基础设施故障的值班，而开发者是针对应用程序故障的值班。

<!-- English original
An SRE engagement that no longer aligns with business needs should be reevaluated to ensure that SRE is focusing on the highest priorities. A common antipattern emerges when product development teams move on from a project: SRE, having gone on-call for the service, unfortunately becomes stuck with the responsibility for its production maintenance, often referred to as “holding the pager.” This scenario is problematic because SRE teams are not staffed for ongoing maintenance and operations work. Instead, it would be better to hand back a low-priority service to the product development team and redirect SRE’s focus to more impactful engagements. SRE engagement transitions, including potential operational handovers to product development teams, require a cooperative, planned approach with a clear timeline. This may involve SRE offering extra training to familiarize the product development team with production operations. Of course, even after a<a id="ref-id1541"></a><a id="ref-id1542"></a> handback, SRE will continue to maintain its foundational offerings.
-->

SRE 不再符合业务需要的接触应重新加以评价，以确保 SRE 注重最高优先事项。当产品开发团队从项目中走出去时，就出现了一种常见的反模式：SRE ，已经为服务值班 ，不幸的是，他们被困在生产维护的责任中，通常被称为“持有传呼机 ”。这一情景存在问题，因为 SRE 团队没有为持续的维护和运营工作配备人员。相反，最好将低优先级的服务交给产品开发团队，并重新将 SRE 的重点转向更具有影响力的约定。SRE 参与过渡，包括可能向产品开发团队移交业务，需要采取合作、有计划、有明确时限的办法。这可能需要 SRE 提供额外培训，使产品开发团队熟悉生产业务。当然，即使在一个<a id="ref-id1541"></a><a id="ref-id1542"></a>手回，SRE 将继续维持其基础祭品。

<!-- English original
<a id="sec-52"></a>
-->

<a id="sec-52"></a>

<!-- English original
### Beyond Production Readiness Reviews
-->

### 超越生产就绪评审

<!-- English original
As discussed in [“The Evolution of Google SRE’s Engagement Model”](#ref-ch07_the_evolution_of_google_sre_s_engagement_model), PRRs and launch reviews were<a id="ref-sit_prr_limalt"></a><a id="ref-prrs_limalt"></a><a id="ref-prodrevws_limalt"></a> once the staple of SRE engagements at Google. These reviews can impede developer velocity by making the SRE team a “gatekeeper” for major production changes. They also demand a significant time investment from SRE, growing linearly with features and conflicting with SRE’s objective to scale sublinearly with service expansion. Additionally, since PRRs typically happen shortly before launch, any significant changes identified during the review are likely to be extremely expensive to implement and may delay the launch.
-->

如[" GoogleSRE 协作模式的演变 "](#ref-ch07_the_evolution_of_google_sre_s_engagement_model)，PRRs 和启动审查是<a id="ref-sit_prr_limalt"></a><a id="ref-prrs_limalt"></a><a id="ref-prodrevws_limalt"></a>，一度是 SRE 参与的主干，时间为 Google。这些审查可以使 SRE 团队成为重大生产变革的“守门员”，从而阻碍开发者的速度。也要求从 SRE 进行大量时间投资，随着特征的线性增长，与 SRE 的分线扩张与服务扩展的目标相冲突。此外，由于 PRRs 通常发生在发布前不久，审议期间发现的任何重大变化很可能执行费用极高，并可能推迟发布。

<!-- English original
For many SRE teams, if they did a review for each launch, they’d spend all their time doing reviews! In recent years, SRE teams have shifted away from PRRs and formal launch reviews to more collaborative and scalable methods. This has been achieved through investing more in opinionated production platforms that deliver best practices by default (see [“Platform Engineering”](18-Platform-Engineering-in-SRE.md#ref-ch18_platform_engineering)) and by giving more responsibility to product development teams. For example, SRE initiatives have significantly enhanced rollout safety. These initiatives include automating and standardizing rollouts, implementing horizontal monitoring to detect regressions, and introducing comprehensive change supervision that automatically rolls back changes when regressions are detected. This standardization of launch processes and tooling has reduced the boilerplate and effort required from SRE for most launches. Now, SRE teams can focus on the most complex or risky launches, while for others, they can conduct a lightweight review or, ideally, empower product development teams to take greater responsibility and perform their own production launch reviews. This structural approach, where SRE-supported platforms and frameworks allow codification of best practices, ensures services are production-ready by design.
-->

许多人 SRE 团队若每一次发布都做检讨，近年来，SRE 团队从 PRRs 和正式的发布审查转向更合作和可扩展的方法。实现这一点的途径是，对在默认情况下提供最佳做法的有意见的生产平台进行更多投资（见[“平台工程”](18-platform-engineering-in-sre.md#ref-ch18_platform_engineering)），并赋予产品开发团队更多的责任。例如，SRE 举措大大加强了推广安全。这些举措包括自动化和标准化推出，实施水平监控以检测回归，以及引入全面变革监督，在检测回归时自动回滚变化。这种发布过程和工具的标准化减少了大多数发布 SRE 所需的锅炉板和努力。现在 SRE，团队可以专注于最复杂或最危险的发布，而对于其他人来说，他们可以进行轻量级的审查，或者理想的是，赋予产品开发团队更大的责任，并进行自己的生产发布审查。这种结构方法 SRE-支持的平台和框架允许编纂最佳做法，确保服务按设计做好生产准备。

<!-- English original
While most product development teams can gain value from having some level of SRE involvement, it’s often infeasible for SRE to offer close engagement to all product development teams due to limited bandwidth. Therefore, it is useful for SREs to scale their influence beyond formal engagements to benefit a wider scope of teams and services. Methods to accomplish this include:
-->

虽然大多数产品开发团队可以通过一定程度的 SRE 参与获得价值，但由于带宽有限，SRE 往往无法向所有产品开发团队提供密切的接触。因此，SRE 将其影响扩大到正式参与之外，以惠及更广泛的团队和服务，是有用的。实现这一点的方法包括：

<!-- English original
**Guide with SRE’s production expertise**
-->

**以 SRE 制作专长指导**

<!-- English original
SRE can offer ad hoc guidance on design and implementation by providing consultation or office hours to all product development teams. Closer to launch, a lightweight launch review process is a way to validate that the launch is safe without expending too much SRE effort. These approaches, while less impactful than a formal SRE engagement, demand significantly less effort from SRE while still providing valuable assistance to developers.
-->

SRE 可以通过向所有产品开发团队提供咨询或办公时间，就设计和实施提供特别指导。发布过程更接近于发布，是验证发布安全而无需花费太多精力的一种方法 SRE。这些方法虽然比正式的 SRE 参与效果不大，但要求 SRE 作出的努力却要少得多，同时仍然为开发者提供宝贵的援助。

<!-- English original
**Share production expertise**
-->

**分享生产专门知识**

<!-- English original
Rather than SRE becoming the human abstraction layer for production, SRE teams can train product development teams to understand and take greater ownership of the production aspects of their services. This knowledge sharing must be ongoing, as production constantly evolves, best practices mature, and new hires join the development organization. SRE can host education sessions or provide case studies to upskill product development teams. As a result, the developers gain a deeper understanding of production and require less direct support from SRE.
-->

与其说 SRE 成为生产所需的人类抽象层，SRE 团队可以训练产品开发团队了解和更多地掌握其服务的生产方面。这种知识共享必须持续进行，因为生产不断演变，最佳做法成熟，新雇用人员加入发展组织。SRE 可以主办教育课或为提升产品开发团队提供案例研究。由此，开发者对生产有了更深入的理解，需要较少的直接支持 SRE。

<!-- English original
**Reduce the need for production expertise**
-->

**减少对生产专门知识的需求**

<!-- English original
The ultimate goal is for SRE to minimize the need for product development teams to seek SRE support for low-impact activities such as production questions or launch reviews. While documenting SRE knowledge in a production guide is a good starting point, documentation alone is often insufficient because it lacks the practical enforcement and hands-on guidance needed for widespread adoption. Promoting the simplification of production, converging on standard frameworks and tooling, enforcing policies through automation, and increasing the adoption of best practices are highly scalable approaches to improve the baseline production health of services, thereby reducing the need for SRE engagements.
-->

最终目标是 SRE 尽量减少产品开发团队寻求 SRE 支持低影响活动，如生产问题或启动审查的需要。虽然将 SRE 知识记录在制作指南中是一个良好的起点，但仅凭文件往往是不够的，因为它缺乏广泛采用所需的实际执行和实际操作指导。推动生产简化、统一标准框架和工具、通过自动化执行政策、以及更多地采用最佳做法，都是可高度扩展的办法，可以改善服务基线生产健康，从而减少对 SRE 项参与的需要。

<!-- English original
Investing in platforms and reliability infrastructure to proactively identify and remediate risks automates away traditional SRE responsibilities and makes systems safer by default (see [Chapter 18](18-Platform-Engineering-in-SRE.md#ref-ch18)). A product development team using standard frameworks and tooling is more self-sufficient, requiring less direct engagement from SRE. These are important steps toward an integrated approach where SRE principles become part of the overall organizational culture and best practices. As a result, SRE can dedicate more resources to impactful, outcome-focused engagements that are better aligned with<a id="ref-id1543"></a><a id="ref-id1544"></a><a id="ref-id1545"></a> business priorities.
-->

着力建设平台和可靠性基础设施，主动发现和补救风险，实现传统 SRE 责任自动化，并默认使系统更安全（见[第 18 章](18-platform-engineering-in-sre.md#ref-ch18) ）。使用标准框架和工具的产品开发团队更能自给自足，需要较少的直接介入 SRE。这些是采取综合办法的重要步骤，其中 SRE 项原则成为整体组织文化和最佳做法的一部分。因此，SRE 可以将更多的资源用于影响深远、注重结果的、更符合<a id="ref-id1543"></a><a id="ref-id1544"></a><a id="ref-id1545"></a>业务优先事项的活动。

<!-- English original
<a id="sec-53"></a>
-->

<a id="sec-53"></a>

<!-- English original
## Conclusion
-->

## 小结

<!-- English original
SRE engagements are the cornerstone of SRE work. The SRE engagement model defines what type of work SRE takes on and how it collaborates with its closest partners. A successful engagement model helps:

- Build a shared understanding of priorities, risks, and trade-offs.
- Improve communication and collaboration.
- SREs understand their role in the business.
- Partners understand how to work with SRE.
-->

SRE 参与是 SRE 工作的基石。SRE 协作模式定义了哪些类型的工作 SRE 进行，以及它如何与最亲密的合作伙伴合作。成功的参与模式有助于：

- 建立对优先事项、风险和权衡的共识。
- 改进沟通与合作。
- SRE 了解他们在企业中的作用。
- 合作伙伴理解如何与 SRE 合作。

<!-- English original
The first step toward implementing an engagement model is to define the scope of the SRE team. Approaches range from all-encompassing kitchen sink teams to highly specialized teams responsible for a specific application or piece of infrastructure. More mature SRE organizations often apply a blend of scopes.
-->

实施接触模式的第一步是界定团队的范围 SRE。方法包括：从包罗万象的厨房水槽团队到负责具体应用或基础设施的高度专业化团队。SRE 较成熟的组织往往采用混合范围。

<!-- English original
As the SRE function matures, engagements often move from reactive to proactive, their breadth and depth increase, and the business value they provide grows from tactical to strategic.
-->

随着 SRE 功能的成熟，参与往往从被动性转向主动性，其广度和深度增加，它们所提供的业务价值从战术性增长到战略性增长。

<!-- English original
At Google, as we learned how to maximize SRE’s business impact, we transitioned from a rigid PRR-based engagement model to one that supports more flexible and business outcome–oriented engagements. SREs started to engage earlier in the service lifecycle, proactively addressing production risks in the design phase. The SRE journey is different for every organization, but the key principles presented here should help you build a successful SRE function.
-->

在 Google，当我们学会如何最大限度地发挥 SRE 的业务影响时，我们从僵硬的 PRR-参与模式转变为支持更灵活和面向业务结果的参与模式。SRE 开始早期参与服务生命周期，在设计阶段主动应对生产风险。SRE 历程对每个组织来说都是不同的，但这里介绍的关键原则应该帮助你构建一个成功的 SRE 功能。

<!-- English original
## Notes
-->

## 注释

<!-- English original
<a id="ref-id1466"></a>
<sup>[1](#ref-id1466-marker)</sup> IT operators are engineers who are responsible for operating a service, but who do not usually design, implement, or change these services. They will likely still exist in most companies.
-->

<a id="ref-id1466"></a>
<sup>[1](#ref-id1466-marker)</sup> IT 运营商是负责运营某项服务的工程师，但通常不设计，实施，或改变这些服务。多数公司可能仍然存在这些现象。

<!-- English original
<a id="ref-id1479"></a>
<sup>[2](#ref-id1479-marker)</sup> Based on hundreds of data points from surveys and customer engagement with Google Cloud customers.
-->

<a id="ref-id1479"></a>
<sup>[2](#ref-id1479-marker)</sup> 基于调查及客户与 Google Cloud 客户接触的数百个数据点。

<!-- English original
<a id="ref-id1484"></a>
<sup>[3](#ref-id1484-marker)</sup> “Buyer” here is intended to capture who decides which product to use. The product itself may be free.
-->

<a id="ref-id1484"></a>
<sup>[3](#ref-id1484-marker)</sup> 这里的“Buyer”意在捕捉决定使用哪种产品的谁。产品本身可能是免费的。

<!-- English original
<a id="ref-id1485"></a>
<sup>[4](#ref-id1485-marker)</sup> SRE teams that offer internal infrastructure often balance characteristics of both consumer and enterprise engagements, depending on a variety of organizational factors.
-->

<a id="ref-id1485"></a>
<sup>[4](#ref-id1485-marker)</sup> SRE 提供内部基础设施的团队往往根据各种组织因素平衡消费者和企业的聘用特点。

<!-- English original
<a id="ref-id1500"></a>
<sup>[5](#ref-id1500-marker)</sup> PRRs are discussed in more detail in [Chapter 32 of *The Site Reliability Workbook*](https://sre.google/sre-book/evolving-sre-engagement-model)
-->

<a id="ref-id1500"></a>
<sup>[5](#ref-id1500-marker)</sup> 关于生产就绪评审（PRR）的详细讨论，请参阅[*《网站可靠性工作手册》* 第 32 章](https://sre.google/sre-book/evolving-sre-engagement-model)。

<!-- English original
<a id="ref-id1518"></a>
<sup>[6](#ref-id1518-marker)</sup> While the new SRE engagement model was officially rolled out in 2025, Persistent Disk SRE piloted before that in 2024.
-->

<a id="ref-id1518"></a>
<sup>[6](#ref-id1518-marker)</sup> 虽然 2025 年新 SRE 协作模式正式推出，但"Persistent Disk"SRE 在 2024 年之前试制。

<!-- English original
<a id="ref-id1519"></a>
<sup>[7](#ref-id1519-marker)</sup> For more on objectives and key results, see John Doerr, *Measure What Matters: How Google, Bono, and the Gates Foundation Rock the World with OKRs* (Portfolio, 2018).
-->

<a id="ref-id1519"></a>
<sup>[7](#ref-id1519-marker)</sup> 更多关于目标和关键成果，参见 John Doerr，*衡量什么很重要：如何 Google，Bono，和盖茨基金会摇滚世界与 OKRs* （Portfolio，2018）。

<!-- English original
<a id="ref-id1526"></a>
<sup>[8](#ref-id1526-marker)</sup> Ash Patel, [“Inside Disney’s Site Reliability Engineering Practice”](https://oreil.ly/OZbuq), *SREpath*, April 5, 2023.
-->

<a id="ref-id1526"></a>
<sup>[8](#ref-id1526-marker)</sup> Ash Patel，[" 迪士尼内部站点可靠性工程实践 "](https://oreil.ly/OZbuq)，*红色*，2023 年 4 月 5 日。

<!-- English original
<a id="ref-id1527"></a>
<sup>[9](#ref-id1527-marker)</sup> Shaaron A. Alvares, [“Disney SRE ‘Proximity Powered Engineering’ Culture: Jason Cox at DOES 2022”](https://oreil.ly/gt109), *InfoQ*, October 24, 2022.
-->

<a id="ref-id1527"></a>
<sup>[9](#ref-id1527-marker)</sup> 沙龙 A。Alvares，[" Disney SRE 近似动力工程 ' 文化：Jason Cox at DOES 2022"。](https://oreil.ly/gt109)，*信息 Q 信息 Q*，2022 年 10 月 24 日 （英语）。

<!-- English original
<a id="ref-id1528"></a>
<sup>[10](#ref-id1528-marker)</sup> See Jason Cox at Disney, [“Disney DevOps: Creating Digital Magic”](https://oreil.ly/UwNIN), YouTube, 2021.
-->

<a id="ref-id1528"></a>
<sup>[10](#ref-id1528-marker)</sup> 见 Jason Cox at Disney，[“Disney DevOps：创造数字魔法”](https://oreil.ly/UwNIN)，YouTube，2021。

<!-- English original
<a id="ref-id1529"></a>
<sup>[11](#ref-id1529-marker)</sup> Jason Cox, Brian Scott, and Alexi Varanko, [“Disney Global SRE—Creating Digital Magic”](https://oreil.ly/ppf3M), March 15, 2022.
-->

<a id="ref-id1529"></a>
<sup>[11](#ref-id1529-marker)</sup> Jason Cox，Brian Scott，和 Alexi Varanko，[“迪士尼全球 SRE ——创造数字魔法”](https://oreil.ly/ppf3M)，2022 年 3 月 15 日。

<!-- English original
<a id="ref-id1530"></a>
<sup>[12](#ref-id1530-marker)</sup> See Jason Cox, [“Disney Global SRE—Creating Digital Music”](https://oreil.ly/1L1BN), YouTube, 2024; Jason Cox, Alexi Varanko, and Brian Scott, [“Disney Global SRE: Creating Digital Magic”](https://oreil.ly/XHEi5), *DevOps Enterprise Summit Europe*, YouTube, 2022.
-->

<a id="ref-id1530"></a>
<sup>[12](#ref-id1530-marker)</sup> 见 Jason Cox，[“迪士尼全球 SRE ——创造数字音乐”](https://oreil.ly/1L1BN)，YouTube，2024； Jason Cox，Alexi Varanko，和 Brian Scott，[“迪士尼全球 SRE：创造数字魔法”](https://oreil.ly/XHEi5)，*DevOps 欧洲企业峰会*，YouTuber，2022。

<!-- English original
<a id="ref-id1533"></a>
<sup>[13](#ref-id1533-marker)</sup> Jason Cox and Amy McCain, [“Disney Global SRE—Delivering Shared Service Magic”](https://oreil.ly/ewiqf), Las Vegas 2023.
-->

<a id="ref-id1533"></a>
<sup>[13](#ref-id1533-marker)</sup> Jason Cox 和 Amy McCain，[“迪士尼全球 SRE —— 提供共享服务魔术”](https://oreil.ly/ewiqf)，拉斯维加斯 2023 年。

<!-- English original
---

[← Previous](06-Organizational-Structures-for-SRE.md) · [Contents](00-00-Contents.md) · [Next →](08-00-Part-III-Situational-Awareness-and-Continuous-Preparedness.md)
-->
