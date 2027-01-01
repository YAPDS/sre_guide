{
  "title": "第 21 章　AI 如何支持 SRE",
  "heading": "第 21 章　AI 如何支持 SRE",
  "weight": 34,
  "translationKey": "sre-2e/21-how-ai-supports-sre",
  "original": false,
  "math": false,
  "previous": "20-how-sre-supports-ai",
  "following": "22-sre-in-diverse-environments"
}

> **机器翻译**：本页为机器翻译初稿，部分内容已校订。 [参与人工审校](https://github.com/YAPDS/sre_guide/issues/34)

<!-- English original
# Chapter 21. How AI Supports SRE
-->


<!-- English original
<a id="ref-ch21"></a>
-->

<a id="ref-ch21"></a>

<!-- English original
*By Boris Arnoux, Chris Wasik, Clément Baïsse, Daniel Marshall, Ioannis Papapanagiotou, Ramón Medrano Llamas, Ruslan Meshenberg, Stevan Malesevic, Thomas C. Hubschman, and William Thurston<br> with Garrett Holthaus*
-->

*作者：Boris Arnoux、Chris Wasik、Clément Baïsse、Daniel Marshall、Ioannis Papapanagiotou、Ramón Medrano Llamas、Ruslan Meshenberg、Stevan Malesevic、Thomas C. Hubschman、William Thurston<br>协作者：Garrett Holthaus*

<!-- English original
The integration of AI into Site Reliability Engineering is a fundamental shift in how we engineer, operate, and build production systems. However, discussing how AI is used in SRE presents a unique challenge: everything is changing so fast, it’s hard to write down anything we’re certain will stay true.
-->

AI 整合到站点可靠性工程，是对我们如何工程师，操作，以及建设生产系统的根本转变。讨论 AI 如何使用 SRE 是一个独特的挑战：一切都在如此迅速的变化，

<!-- English original
As we write this, many organizations are reporting that increasingly large percentages of their new code is written by AI, and agents are beginning to autonomously navigate complex troubleshooting flows. Just a year ago, AI code generation was helpful but required significant human interaction. Two years ago, agentic tool use by language models was unreliable and brittle. The next year is likely to bring similarly large advances in AI capability and deployment, rendering any specific tool or “how-to” guide written today outdated within months.
-->

许多人正在报告，越来越多的新代码由 AI 编写，智能体开始自主地导航复杂的故障排除流程。仅仅一年前 AI 代码生成很有帮助，但需要人类进行大量互动。两年前，语言模型使用的智能体工具不可靠，而且很简洁。明年很可能在 AI 能力和部署方面取得类似的巨大进步，使任何具体工具或“如何”指南今天在几个月内就已经过时。

<!-- English original
Therefore, while this chapter introduces the tools of today, we focus heavily on the durable principles of an AI-first approach. To remain relevant, SRE organizations must prioritize finding opportunities where AI capabilities truly match business problems, and structure teams to adapt as those capabilities evolve.
-->

因此，本章在介绍今天的工具时，我们主要侧重于 AI-第一办法的持久原则。为了保持相关性，SRE 各组织必须优先寻找 AI 能力真正符合业务问题的机会，并组织团队随着这些能力的发展而适应。

<!-- English original
<a id="sec-1"></a>
-->

<a id="sec-1"></a>

<!-- English original
## Complexity, Scale, and Risk
-->

## 复杂性、规模与风险

<!-- English original
To understand how <a id="ref-serv_complex"></a>to apply AI to SRE, we must first appreciate the new pressures bearing down on our systems. Microservice architectures played a key role in scaling our teams and infrastructure, but they came at a cost: interactions between components have become exponentially more complex. Modern services now sprawl across vast geographical topologies, diverse hardware, and an increasingly intricate regulatory landscape. The sheer cognitive load required to understand these systems has become a reliability risk in itself.
-->

为了理解<a id="ref-serv_complex"></a>如何适用 AI 至 SRE，我们必须首先认识到对我们的系统施加的新压力。微观服务架构在扩大我们的团队和基础设施方面发挥了关键作用，但它们付出了代价：各组成部分之间的互动已成指数地变得更加复杂。现代服务现在跨越了广阔的地理地形、多样化的硬件和日益复杂的监管环境。了解这些系统所需要的认知负荷本身就成为可靠性风险。

<!-- English original
This complexity is compounded by an accelerated rate of change. Business demands have long driven a constant stream of updates, but the emergence of AI-driven development has fundamentally altered the equation. Developers can now deliver dramatically more system change, faster than ever before. This velocity is a double-edged sword: as feature delivery accelerates, the rate of failures is likely to as well. We are pushing larger, faster changes into systems that are already difficult to understand.
-->

加速变化的速度使这种复杂性更加复杂。商业需求长期以来推动着不断更新的流，但 AI-驱动的发展的出现从根本上改变了方程式。开发者现在可以提供比以往更快的系统变化。这种速度是双刃剑：随着特征的交付加速，失败率也有可能。我们正在推动更大的、更快的改变进入那些已经难以理解的系统。

<!-- English original
Standard automation—scripts, runbooks, and simple logic—is excellent at executing known tasks, but it is brittle. It frequently fails when faced with the novel, effectively nondeterministic failure modes of complex distributed systems. AI offers a way through this complexity. It can process unstructured signals, infer intent, and navigate complex topologies without rigid rules.
-->

标准的自动化-图书、运行本和简单的逻辑-是执行已知任务的极佳手段，但很简洁。面对新颖的，实际上不具有决定性的复杂失败模式时，它经常失败分布式系统。AI 提供了一条通过这种复杂程度的方法。它可以处理无结构的信号，推断意向，并导航复杂的地形，而无需硬性规则。

<!-- English original
However, this power comes with a fundamental trade-off. Unlike a script that either succeeds or fails with a specific error code, <a id="ref-id2839"></a>AI operates probabilistically. It deals in confidence intervals and best guesses, not deterministic execution trees. When we introduce this probabilistic nature into high-scale, high-speed production environments, we introduce the risk of probabilistic failure at scale. At human interaction scales, ambiguous processes are typically noticed and caught after one or a few deterministic errors. With AI, the scale of interaction can be amplified across all of production, and even a 1% error rate can quickly lead to catastrophic impacts. As a result, we cannot simply sprinkle AI on top of existing processes. Given the magnitude of the change, we must rebuild our approach to reliability from the ground up and prioritize a cultural shift within our teams to manage this new class of risk. Many organizations will need to shift from a culture of verifiable correctness to one comfortable operating within<a id="ref-id2840"></a> a spectrum of quality and safety, embracing nondeterminism.
-->

然而，这种权力伴随着根本的权衡。与一个使用特定错误代码的脚本成功或失败不同，<a id="ref-id2839"></a>AI 运行概率很强。它以信任的间隔和最佳的猜测，而不是决定性的处决树。当我们将这种概率性引入到高尺度，高速生产环境时，我们引入了概率性在规模上失败的风险。在人类互动尺度上，通常会注意到模棱两可的过程，并在一个或几个决定性错误之后被抓住。与 AI，相互作用的规模可以被放大到所有生产中，甚至 1%的误差率也能够很快导致灾难性的影响。因此，我们不能简单地在现有程序之外喷洒 AI。鉴于变化的规模，我们必须从头开始重建我们处理可靠性问题的办法，并优先安排我们团队内部的文化转变，以管理这一新的风险类别。许多组织将需要从可核查的正确性文化转向在<a id="ref-id2840"></a> 质量和安全的范畴内运作，包括非决定性。

<!-- English original
<a id="ref-ch21_structuring_for_evolution"></a>
-->

<a id="ref-ch21_structuring_for_evolution"></a>

<!-- English original
<a id="sec-2"></a>
-->

<a id="sec-2"></a>

<!-- English original
## Structuring for Evolution
-->

## 为演进设计组织结构

<!-- English original
To navigate<a id="ref-serv_complex_capab"></a><a id="ref-ai_infra_capned"></a> this rapid progression, organizations must cultivate three distinct capabilities.
-->

为了导航<a id="ref-serv_complex_capab"></a><a id="ref-ai_infra_capned"></a> 这种快速发展，各组织必须培养三种不同的能力。

<!-- English original
*Experimentation* functions as a discovery and validation mechanism. A dedicated portion of the organization should be asking if current AI capabilities match present needs, and then running experiments to confirm they match. This group tests the bleeding edge of model and agent capabilities with the goal of failing fast and identifying the moment a capability becomes viable. At the current rate of change in AI and model capabilities, a failed AI experiment today may be followed by success in only a few months, so it’s best to regard experimental results as provisional, rather than final.
-->

*实验* 发挥发现和验证机制的作用。组织中应当有一部分专门询问当前 AI 的能力是否符合当前需要，然后进行实验确认它们是否相符。这个组测试模型和剂力的血缘，目的是迅速失败，并找出一种能力何时能够存在。在目前 AI 和模型能力的变化速度下，今天一个失败的 AI 实验可能仅几个月后就获得成功，因此最好把实验结果视为暂时的，而不是最终的。

<!-- English original
Once an experiment completes, the organization must determine if the outcome is ready for *productionization* and broader deployment. When broader deployment is warranted, this involves rigorous engineering to build the guardrails, evaluation pipelines, and integration with existing infrastructure necessary to harden experiments into production-grade reliability tools. Ongoing validation and monitoring of behavior and impact is necessary, as AI capabilities can progress dynamically and unevenly. As an example, a more capable model driving existing processes may take more action than expected in production, leading to undesirable outcomes if not effectively validated and monitored.
-->

一旦实验完成，组织必须确定结果是否为*生产*和更广泛的部署做好准备。当需要扩大部署时，这涉及严格的工程，以建造护栏、评价管道，以及将使实验更加硬化所需的现有基础设施纳入生产级可靠性工具。持续验证和监控行为和影响是必要的，因为 AI 能力可以动态和不均匀地取得进展。例如，一个推动现有进程的能力更强的模式可能会比预期的在生产中采取更多的行动，如果得不到有效的验证和监控，就会导致不良结果。

<!-- English original
Finally, rapid change requires *enablement* and change management. An AI-first transition creates significant human friction, requiring a dedicated focus on training and culture. We must rebuild the intuition of senior engineers accustomed to deterministic systems while upskilling junior engineers who may <a id="ref-id2841"></a><a id="ref-id2842"></a>never triage an incident without an AI assistant.
-->

最后，快速变化需要*启用*和变化管理。A AI- 第一次过渡会产生重大的人类摩擦，需要专注训练和文化。我们必须重建熟悉决定系统高级工程师的直觉，同时提高初级工程师的技能，他们可能<a id="ref-id2841"></a><a id="ref-id2842"></a> 从未在没有 AI 助理的情况下对事故进行分解。

<!-- English original
<a id="sec-3"></a>
-->

<a id="sec-3"></a>

<!-- English original
## The Hierarchy of Production Health
-->

## 生产系统健康度的层次

<!-- English original
We organize our AI strategy <a id="ref-id2843"></a><a id="ref-id2844"></a>around the hierarchy of production health introduced in [Chapter 1](01-Introduction-Modeling-What-We-Do-and-Why.md#ref-ch01). This hierarchy prioritizes the foundational elements that remain constant regardless of how quickly AI progresses and how fast change comes. We will explore AI in SRE by following this hierarchy:
-->

我们组织我们 AI 战略<a id="ref-id2843"></a><a id="ref-id2844"></a> 围绕[第 1 章](01-introduction-modeling-what-we-do-and-why.md#ref-ch01)中引入的生产卫生等级。这种等级排列优先排列了无论进展多快 AI 和变化多快都保持不变的基础元素。我们将遵循这一等级来探索 AI 在 SRE 中：

<!-- English original
**1. Sociotechnical foundations (psychological safety and continuous improvement)**
-->

**1. 社会技术 基础（心理安全感和持续改进）**

<!-- English original
Before we can deploy AI agents to manage production, we must establish the governance, safety, and cultural frameworks that allow humans to trust the resulting changes and be in a good position to suggest improvements.
-->

在部署 AI 智能体管理生产之前，我们必须建立治理、安全和文化框架，让人类相信由此带来的变化，并能够提出改进建议。

<!-- English original
**2. Situational awareness**
-->

**2. 了解情况**

<!-- English original
We move beyond simple monitoring to deep understanding, using AI to perceive intent and impact amid the noise.
-->

我们从简单的监控转向深刻的理解，利用 AI 来感知在噪音中的意图和撞击。

<!-- English original
**3. Continuous preparedness**
-->

**3. 持续备灾**

<!-- English original
When systems fail, AI acts as a partner for incident management, mitigation, and learning.
-->

当系统失败时，AI 充当事件管理，缓解，和学习的合作伙伴。

<!-- English original
**4. Infrastructure design**
-->

**4. 基础设施设计**

<!-- English original
We engineer the environment to be robust, using standardized interfaces, adaptive release engineering, and toil elimination.
-->

我们设计环境要坚固，使用标准化接口，适应性释放工程，和琐务消除。

<!-- English original
**5. Resilient products**
-->

**5. 耐药产品**

<!-- English original
Reliability is baked into the product from day zero through AI-augmented design and testing.
-->

可靠性从零天开始通过 AI-增强设计和测试被烘烤到产品中。

<!-- English original
**6. Emergent reliability**
-->

**6. 涌现的可靠性**

<!-- English original
The ultimate goal is a system that is reliable by default, where autonomy reduces the need for manual interventions.
-->

最终目标是让系统默认就能可靠运行，可以自主完成更多操作，从而减少人工干预。

<!-- English original
<a id="sec-4"></a>
-->

<a id="sec-4"></a>

<!-- English original
## Sociotechnical Foundations
-->

## 社会技术基础

<!-- English original
A crucial<a id="ref-id2845"></a><a id="ref-ai_trst"></a><a id="ref-psysaf_cult"></a> first step in allowing humans to trust AI and improve it is establishing true psychological safety: a blameless environment where engineers are able and willing to take informed risks to advance the state of what’s possible in production.
-->

关键<a id="ref-id2845"></a><a id="ref-ai_trst"></a><a id="ref-psysaf_cult"></a>人类信任的第一步 AI 并且正在改善它，建立真正的心理安全感：一个无咎的环境，工程师能够并愿意承担知情的风险，

<!-- English original
This transformation relies on a positive feedback loop: as we pivot from deterministic automation to probabilistic production management, a strong culture of blamelessness becomes a prerequisite to success. Organizations must avoid the trap of mandating mechanical AI adoption before integrating sufficient safety and governance measures, as doing so undermines both trust and the long-term viability of these practices.
-->

这种转变依赖于积极的反馈循环：在我们从决定自动化到概率生产管理的关键时，强烈的无责文化成为成功的先决条件。各组织必须避免在整合足够的安全和治理措施之前强制采用机械手段 AI 的陷阱，因为这样做既会损害信任，也会损害这些做法的长期可行性。

<!-- English original
<a id="sec-5"></a>
-->

<a id="sec-5"></a>

<!-- English original
### The Role of Humans
-->

### 人的作用

<!-- English original
As AI becomes <a id="ref-hierprodh_soctech_hum"></a><a id="ref-ai_incus_rolhum"></a>the method of choice for reliably and scalably automating workflows traditionally performed by domain experts, concern naturally arises. Engineers worry whether AI will replace them, whether it can match human reliability benchmarks, and whether they can trust nondeterministic architectures during critical outages. These concerns are natural reactions to a radical shift that challenges decades of established reliability best practices. Our current workflows are designed with specific assumptions about human intervention—assumptions that AI often invalidates. To enact such a drastic change, technological evolution is not sufficient; we require sociotechnical change management.
-->

随着 AI 成为<a id="ref-hierprodh_soctech_hum"></a><a id="ref-ai_incus_rolhum"></a>，选择可靠和可扩展地自动处理传统上由域专家完成的工作流程的方法，自然会产生关切。工程师担心 AI 是否会取代他们，是否能够与人类可靠性基准相匹配，以及他们能否在关键时期信任非定型架构服务中断。这些关切是对数十年既定可靠性最佳做法的根本性转变的自然反应。我们目前的工作流程的设计是以关于人类干预的具体假设—— 假设 AI 常常是无效的。要实行如此巨大的变革，技术演变是不够的；我们需要社会技术变革管理。

<!-- English original
In these early days, given the rapid evolution and improvement of state-of-the-art models, there is considerable uncertainty and discussion about the future role of humans. From human in the loop to human over the loop, will humans get *out* of the loop?
-->

在这些早期，鉴于先进模式的迅速演变和改进，对人类未来作用存在相当的不确定性和讨论。从环中的人到环中的人，人类会得到*退出*环中的人吗？

<!-- English original
Our hypothesis, which we ground in history, is that AI will not replace humans in the field of SRE: quite the opposite. Humans possess deep domain expertise and, crucially, judgment. AI augments this with machine-speed response times and always-on coverage. We are already seeing that domain experts armed with AI insight detect issues faster, diagnose them more accurately, and remediate them more thoroughly than their unaided colleagues. Furthermore, operations that were previously too costly to justify—such as large-scale migrations or broad code refactoring—are becoming viable, offering benefits at scale for a fraction of their pre-AI costs.
-->

我们的假设，我们从历史上推论，就是 AI 不会取代人类在 SRE 领域：恰恰相反。人类拥有深层领域的专门知识，而且关键的是判断力。AI 以机器速度响应时间和始终覆盖来增强这个功能。我们已经看到，拥有 AI 洞察力的域专家比他们没有得到援助的同事更快地发现问题，更准确地诊断问题，并更彻底地予以补救。此外，以前成本太高，无法证明合理性的行动——如大规模迁移或广义代码重构——正在变得可行，为它们提供了一定比例的 AI 前成本。

<!-- English original
The demand for production expertise currently outstrips supply. AI assistance helps bridge this gap by enabling more engineers to assume production responsibilities. It allows junior engineers to integrate best practices into their daily work, acting as a training accelerant rather than a threat. The trade-off here is that AI creates yet another level of abstraction, separating engineers from what’s happening on the machine level. AI is fundamentally different from previous shifts in the industry (such as GUIs and IaC). Not only is it a faster-moving transformation, but its impact is not limited to any one practice or industry—we’re seeing AI adoption and the resulting changes proliferating rapidly into every knowledge-based domain.
-->

目前对生产专门知识的需求超过了供应。AI 援助有助于通过使更多的工程师承担生产责任来弥补这一差距。它可以让初级工程师将最佳做法融入日常工作，发挥培训加速器的作用，而不是威胁。权衡的办法是 AI 创造出另一个抽象层次，将工程师与机器层面上正在发生的事情分开。AI 与之前的行业转变（如 GUIs 和 IaC）有着根本的不同。不仅是一种更快的转变，而且其影响并不局限于任何一种做法或行业，我们看到 AI 的采用以及由此产生的变化迅速蔓延到每一个以知识为基础的领域。

<!-- English original
We foresee a dynamic similar to the economic concept of [the Jevons paradox](https://oreil.ly/H81tN), which <a id="ref-id2846"></a>suggests that as technology increases the efficiency with which a resource is used, the total consumption of that resource rises rather than falls. As AI is showing early promises of reducing the cost of reliability for individual services, organizations are unlikely to reduce headcount. Instead, they will likely consume these efficiency gains by either absorbing the growth of the compute and datacenter resources required to power them, or demanding higher reliability across a broader portfolio of services—either way, increasing the total scope of SRE work.
-->

我们预见到一种类似于[Jevons 悖论](https://oreil.ly/H81tN)的经济概念的动态，它<a id="ref-id2846"></a>表示，随着技术提高资源使用效率，资源的总消耗量会上升而不是下降。AI 各组织已显示，它们早就承诺降低个别服务的可靠性成本，因此不大可能减少人数。相反，它们可能会消耗这些效率收益，要么吸收为它们提供动力所需的计算和数据中心资源的增长，要么要求通过更广泛的服务组合提高可靠性，要么扩大 SRE 工作的总范围。

<!-- English original
The role itself, however, will undergo significant changes. Since the creation of the discipline, SREs have been on a relentless quest to automate mundane and repetitive work. AI allows us to make a significant dent in this toil, freeing engineers to focus on the creative aspects of their roles: architecting, designing, and hardening production-grade systems rather than simply operating them. This shift brings SRE closer to its ultimate goal of engineering reliable-by-default systems. Humans will remain essential to mission-critical operations, but instead of executing static playbooks, they will engage primarily at critical junctures where their expertise and judgment are decisive. These human-driven interactions are captured and included in model training and future iterations, ensuring the AI aligns more closely with human judgment. This interaction cycle allows both engineers and AI systems to continuously<a id="ref-id2847"></a><a id="ref-id2848"></a> improve.
-->

然而，这一作用本身将发生重大变化。自学科创立以来，SRE 一直不懈地追求将平庸和重复的工作自动化。AI 允许我们在琐务中做出一个显著的缩影，释放工程师们关注其角色的创造性方面：设计，设计，以及硬化生产级系统，而不是简单地操作它们。这一转变使 SRE 更接近其最终目标，即工程可靠并按违约处理系统。人类仍将是关键任务行动的关键，但人类将主要在他们的专长和判断具有决定性的关键时刻参与，而不是执行静态游戏本。这些人类驱动的相互作用被俘获并纳入模型培训和未来的迭代，确保 AI 更紧密地与人类判断一致。这种交互循环使工程师和 AI 系统都能不断<a id="ref-id2847"></a><a id="ref-id2848"></a>改进。

<!-- English original
<a id="sec-6"></a>
-->

<a id="sec-6"></a>

<!-- English original
### The Safety and Reliability of AI Solutions
-->

### AI 解决方案的安全性与可靠性

<!-- English original
Introducing AI agents <a id="ref-hierprodh_soctech_rsk"></a><a id="ref-ai_sysrsk"></a>into the production environment fundamentally changes the risk profile of our systems. Unlike traditional software that executes deterministic logic, AI agents operate with a degree of nondeterminism and autonomy. The primary challenge in applying this to production management is the absence of a safe execution environment. In software development, a coding agent can safely make a mistake within a local repository; the worst-case scenario is a failed build. In production, however, an agent interacts with live user traffic, real revenue streams, and critical data. A mistake here—like incorrectly identifying a healthy cluster as unhealthy and draining it—causes an immediate, tangible outage.
-->

生产环境 引入 AI 剂 <a id="ref-hierprodh_soctech_rsk"></a> <a id="ref-ai_sysrsk"></a> 从根本上改变了我们系统的风险状况。与执行定型逻辑的传统软件不同，AI 智能体运行时具有一定程度的非定型性和自主性。将这一点应用于生产管理的主要挑战是缺乏安全的执行环境。在软件开发中，编码智能体可以在本地寄存器内安全地犯错；最糟糕的情况是失败的构建。然而，在生产中，一种智能体与用户的实时流量、实际收入流和关键数据相互作用。错误——如错误地将健康的集群确定为不健康并排水——造成立即的、有形的服务中断。

<!-- English original
This risk is compounded by the sheer volume of interaction. As AI accelerates software development, we anticipate a massive increase in the volume of changes heading toward production—potentially orders of magnitude higher than today. We are already seeing SREs in our teams struggle to keep up with this rate of change with their current processes. In response, our SREs are now using AI in production just to keep up with AI in development. The safety <a id="ref-id2849"></a><a id="ref-id2850"></a>of these production agents is paramount.
-->

互动量之大使这一风险更为严重。AI 随着软件开发的加速，我们预计生产方面的变化量将大幅增加——可能比今天更高。我们已经看到 SRE 我们的团队中挣扎着跟上这种变化的速度跟上他们目前的进程。作为回应，我们 SRE 现在正在生产中使用 AI，只是跟上 AI 在发展中的发展。这些生产剂的安全性<a id="ref-id2849"></a><a id="ref-id2850"></a>是至高无上。

<!-- English original
To entrust AI <a id="ref-id2851"></a><a id="ref-id2852"></a>with production access, we require a safety architecture built on three pillars: *transparency, contextual awareness*, and *progressive authorization*.
-->

要委托 AI<a id="ref-id2851"></a><a id="ref-id2852"></a> 生产准入，我们需要一个建立在三个支柱上的安全架构：*透明度、背景意识*，*渐进授权*。

<!-- English original
These pillars do not exist in a vacuum; they are extensions of established SRE practices. For example, AI safety boundaries can be directly tied to error budgets. If a service’s error budget is depleted, the safety architecture can automatically downgrade the AI from autonomous execution back to a human-in-the-loop advisory role until the budget recovers.
-->

这些支柱并不是在真空中存在的；它们是既定做法的延伸 SRE。例如 AI 安全边界可以直接绑定在错误预算上。如果服务错误预算已经耗尽，安全架构可以自动将 AI 从自动执行降级到人行即兴咨询角色，直到预算恢复。

<!-- English original
When implementing this architecture, teams should prioritize foundational controls first: strict least-privilege access for AI agents and dry-run auditing capabilities. Only once these day-zero controls are proven should teams layer on complex, dynamic anomaly detection and automated mitigation capabilities.
-->

团队在实施这一架构时，应首先优先进行基础控制：严格规定 AI 智能体的准入和干线审计能力。只有这些零天控制得到证明，团队才能利用复杂、动态的异常探测和自动减缓能力。

<!-- English original
To entrust an AI agent with production access, first, the AI must be transparent. It is not enough for an agent to execute a mitigation; it must explain its reasoning, the signals it used, and its confidence level. This transparency allows human operators to verify the “why” behind the action in real time. Second, the agent must possess contextual awareness. A specific command might be safe on a Tuesday morning when customer traffic is low but catastrophic during a peak traffic event. Therefore, every action must undergo a real-time risk assessment that considers the surrounding context—including deployment freezes, error budgets, and active incidents—before execution.
-->

要委托一个 AI 剂进行生产准入，首先，AI 剂必须透明。智能体执行缓解措施是不够的；它必须解释其推理、所使用的信号和信心水平。这种透明度使人类经营者能够实时核实行动背后的“原因”。第二，智能体必须具备相关意识。星期二早上，当顾客流量低，但在高峰交通活动中造成灾难性后果时，特定指挥可能安全。因此，每项行动都必须在执行死刑之前进行实时风险评估，考虑到周围情况——包括部署冻结、错误预算和正在发生的事件。

<!-- English original
Finally, we rely on progressive authorization. We do not grant agents root access on day one. Instead, trust is earned. Agents typically begin with read-only access, diagnosing issues without the ability to change state. Only after demonstrating consistent success in evaluation pipelines and real usage do they graduate to proposing actions for human approval, and eventually to autonomous execution for low-risk tasks. This graduated approach reduces the risk that the agent’s autonomy exceeds its proven competence and ensures that mistakes made and the human corrections applied feed into the process of continuous improvement.
-->

最后，我们依靠逐步授权。我们不会在第一天就允许智能体进入相反，赢得了信任。智能体通常从只读访问开始，诊断问题而不具有改变状态的能力。只有在评价管道和真正使用方面表现出持续的成功之后，他们才逐渐提出行动供人类批准，并最终自主执行低风险任务。这种逐步递减的办法减少了智能体的自主性超过其经证明的能力的风险，并确保错误和人性矫正能够纳入不断改进的过程。

<!-- English original
This dynamic evaluation system <a id="ref-ai_servrel"></a><a id="ref-hier_stf_rel"></a>treats AI performance as a service reliability problem. AI helpfulness and accuracy can be tracked using standard SLOs. For example, an AI agent might have an SLO for “mitigation proposal latency,” while safety constraint violations consume an “AI error budget” that, if exceeded, pauses autonomous operations.
-->

这个动态评价系统<a id="ref-ai_servrel"></a><a id="ref-hier_stf_rel"></a>将 AI 性能视为服务可靠性问题。AI 有用性和准确性可以用标准 SLO 进行跟踪。例如，AI 的智能体可能拥有用于“缓解建议延迟”的 SLO，而违反安全限制的智能体则消耗“AI 错误预算”，如果超过，则暂停自主操作。

<!-- English original
Even with mature agents, absolute human control remains essential. We require break-glass mechanisms to immediately block an agent’s access to production if it begins misbehaving. We have found engineers are more able to engage with agents confidently and in a psychologically safe way when they have the ability to quickly stop any actions that are underway or planned.
-->

即使有成熟的药剂，绝对的人类控制仍然至关重要。我们要求破镜机制在一剂开始行为不当时立即阻止其进入生产。我们发现，工程师在有能力迅速制止任何正在进行或计划进行的行动时，更能够以自信和在心理上安全的方式与智能体接触。

<!-- English original
Crucially, we introduce the principle of *reversible operations*: a production action is not taken unless the agent knows how to undo that action. If an agent pushes a configuration change to fix latency, it must immediately monitor the result over an appropriate, context-aware time window. If the service fails to reach expected health thresholds after accounting for normal warmup periods, it must autonomously trigger the inverse operation to restore the previous state. The action, validation, and potential rollback are treated as a single transaction that either succeeds completely or is fully reverted. While the principle of reversible actions is foundational to SRE, in practice—and especially across the broader industry—widespread adoption of the rollback approach remains rare. The industry norm is often to rely on “fixing forward” during crises. Paradoxically, AI agents provide the forcing function to finally implement strict reversibility: because agents lack the human intuition required to safely navigate a fix-forward scenario, the requirement for automated, guaranteed rollbacks becomes absolute.<sup><a id="ref-id2853-marker"></a>[1](#ref-id2853)</sup>
-->

关键是，我们提出*可逆操作*的原则：除非智能体知道如何撤销这一行动，否则不采取生产行动。如果智能体推动配置改变以修复延迟，它必须立即通过一个适当，有上下文意识的时间窗口来监控结果。如果服务在计算正常暖暖期后未能达到预期的健康阈值，则必须自主触发逆向手术，以恢复以前的状态。动作，验证，和潜力回滚被作为单一交易处理，要么完全成功，要么完全恢复。虽然可逆转行动的原则是 SRE 的基础，但实际上，特别是在更广泛的业界中，仍然很少广泛采用回滚 办法。行业规范往往依赖危机期间的“前进”。矛盾的是，AI 智能体提供了最终实施严格可逆性的强制功能：由于智能体缺乏安全导航固定前期情景所需的人类直觉，对自动化，保证的要求成为绝对的回滚. <sup><a id="ref-id2853-marker"></a>[1](#ref-id2853)</sup>

<!-- English original
The reliability of these safety mechanisms depends entirely on the quality of the underlying technical foundations. An agent is only as good as the data it perceives. Therefore, we must ensure high-fidelity access to system topology, dependency maps, service lifecycle events, and historical incident data. This is often managed via real-time retrieval-augmented generation (RAG) platforms, which provide the agent with the immediate state of the world at the time of action. Additionally, agents must interact with the world through clean, standardized interfaces. Tools should be exposed via protocols like the Model Context Protocol (MCP), which allow agents to interact deterministically with infrastructure APIs. As we move toward multi-agent systems, we also require standardized Agent-to-Agent (A2A) communication protocols, allowing specialized agents to coordinate with generalist agents without human mediation. Orchestrating these collections of agents—reliably launching, monitoring and connecting them—emerges as a first-class infrastructure challenge that must be solved to operate safely at scale.
-->

这些安全机制的可靠性完全取决于基本技术基础的质量。智能体只能像它所认为的那样好因此，我们必须确保高可靠性地获得系统地形、依赖性地图、服务生命周期事件和历史事件数据。这经常通过实时检索的生成（RAG）平台进行管理，这些平台为智能体提供了行动时世界的即时状态。此外，智能体必须通过清洁、标准化的接口与世界互动。工具应通过诸如“示范背景协议”等协议（MCP）曝光，使智能体能够确定与基础设施的互动 API。随着我们向多智能体系统迈进，我们也要求标准化的智能体对智能体（A2A）通信协议，允许专门智能体在不进行人类调解的情况下与通论智能体进行协调。对这些物剂的收集加以调节——可靠地发布、监控和连接——是一流的基础设施挑战，必须解决，才能在规模上安全运作。

<!-- English original
Ultimately, we must close the loop between operation and improvement. Ensuring reliability requires moving beyond static test suites to dynamic evaluation systems that assess agents on safety, helpfulness, and accuracy. Just as a traditional service uses an availability SLO (e.g., 99.9% uptime) and an error budget to govern deployment velocity, an AI agent should have a helpfulness SLO (e.g., 95% of suggestions accepted by humans) and a safety SLO. These AI evaluation signals must be integrated into established reliability frameworks. For example, when an AI agent exhausts its safety error budget, it is automatically degraded from autonomous execution back to human-in-the-loop mode, treating AI impact assessment exactly like any other service degradation. This feedback loop (shown in [Figure 21-1](#ref-ch21_fig01)) allows us to retrain models and refine prompts, helping to ensure that our agents become smarter and safer<a id="ref-id2854"></a><a id="ref-id2855"></a> with every incident they assist.
-->

归根结底，我们必须切断行动与改进之间的循环。确保可靠性要求从静态测试套件转向动态评估系统，从安全、帮助和准确性的角度评估智能体。正如传统服务使用可用性 SLO（如 99.9%的上升时间）和错误预算来治理部署速度，AI 剂应该有帮助 SLO（如 95%的建议被人类接受）和安全 SLO。AI 这些评价信号必须纳入既定的可靠性框架。例如，当 AI 剂耗尽安全性错误预算时，自动从自动执行回落人-在-在-在-运行模式下降解，将 AI 影响评估与其他任何服务退化完全一样。这个反馈循环（shown in [图 21-1](#ref-ch21_fig01)）让我们可以重新训练模型并完善提示，帮助确保我们的智能体们在他们协助的每一个事件中变得更聪明，更安全<a id="ref-id2854"></a><a id="ref-id2855"></a>。

<!-- English original
<a id="ref-ch21_fig01"></a>
![Diagram illustrating the AI operations safety architecture and feedback loop, highlighting the process from AI agent proposal to risk assessment and human approval, with pathways for execution and feedback for model refinement.](assets/sre2_2101.png)
-->

<a id="ref-ch21_fig01"></a>
![图表说明 AI 操作安全架构和反馈环路，突出从 AI 智能体提案到风险评估和人类审批的过程，并附有执行途径和反馈，以完善模型。](assets/sre2_2101.png)

<!-- English original
**Figure 21-1. AI operations safety architecture and feedback loop**
-->

**图 21-1. AI 操作安全架构和反馈环**

<!-- English original
With these safety architectures and feedback loops established, we create the psychological safety and continuous improvement necessary for humans to trust the resulting changes. Only then can we move on to utilizing these agents to achieve superior situational awareness of our complex systems.
-->

随着这些安全架构和反馈循环的建立，我们创造了人类相信由此带来的变化所必需的心理安全感和持续改善。只有这样，我们才能继续利用这些智能体，使我们的复杂系统在局势上得到更好的了解。

<!-- English original
<a id="sec-7"></a>
-->

<a id="sec-7"></a>

<!-- English original
## Situational Awareness
-->

## 态势感知

<!-- English original
With the safety foundations in place, the next layer in the hierarchy is knowing what is happening. AI fundamentally changes how we perceive the system, allowing us to move from metrics to meaning. Rather than replacing traditional observability signals, AI synthesizes them, correlating disparate data streams to provide high-level semantic context and actionable insights.
-->

安全基础已经建立，下层层次是知道发生了什么。AI 从根本上改变我们对系统的看法，让我们从度量法走向意义。与其取代传统的可观测性信号，AI 则合成它们，将不同的数据流联系起来，以提供高层次的语义背景和可操作的洞察力。

<!-- English original
<a id="sec-8"></a>
-->

<a id="sec-8"></a>

<!-- English original
### From Metrics to Meaning
-->

### 从指标到实际含义

<!-- English original
Incident detection <a id="ref-hier_sitawar"></a><a id="ref-sitawar_incdet"></a><a id="ref-incdetanal"></a>has traditionally relied on well-established telemetry—metrics, logs, and traces—to identify production issues. While essential, these methods are often blind to issues that are novel, subtle, or emerging, or that primarily manifest as user-perceived problems rather than clear deviations in observability signals. Pre-AI detection systems are typically overbroad or scoped to known failure modes, with alerting logic accumulating reactively over a product’s lifetime. This strategy scales poorly; humans cannot predict every new failure mode before it occurs.
-->

<a id="ref-hier_sitawar"></a> <a id="ref-sitawar_incdet"></a> <a id="ref-incdetanal"></a> 事件探测历来依靠既定的遥测——测量、记录和痕迹——来查明生产问题。这些方法虽然至关重要，但往往对新颖、微妙或新出现的问题视而不见，或主要表现为用户所意识到的问题，而不是可观测性信号中明显的偏差。AI 检测系统通常过于宽泛或范围过大，可被称作故障模式，告警 逻辑在产品寿命期间被动积累。这种策略的尺度不合理；人类无法在每一个新的失败模式发生之前就预测出来。

<!-- English original
Furthermore, what you measure isn’t always what the customer experiences. Without granular knowledge of every customer’s use case, SLOs remain approximations. A 0.1% error rate may seem negligible in aggregate, but for a customer that calls an API 1,000 times per operation, that rate guarantees failure in almost every attempt. There may also be customers whose requests are serviced in a way that leads to much higher error rates than our high-level dashboards reveal. For example, most of a 0.1% error rate might originate from just 1% of customers with a unique usage pattern that fails 10% of the time. It is in these context-dependent gaps—where metrics look green but users are in pain—that AI has the highest potential to revolutionize our situational awareness.
-->

也并非是顾客所体验的。缺乏对每个客户使用情况的颗粒性了解，SLO 仍为近似值。0.1%的误差率在总数中可能看似微不足道，但对于一个叫作“%”的客户来说，API 每次行动 1 000 次，这一比率几乎保证每次行动都失败。也可能有一些客户，其请求得到的服务导致错误率远远高于我们高层次的仪表板显示的误差率。例如，0.1%的错误率大多可能来自只有 1%的客户，其独特的使用模式在 10%的时间里都失败了。依据背景，衡量标准看起来是绿色的，但用户却很痛苦，AI 具有革命性地认识我们情况的最大潜力。

<!-- English original
In [“Implicit SLOs”](08-Service-Level-Objectives.md#ref-ch08_implicit_slos), we discussed how customer expectations anchor around historical performance. Consequently, a great deal of research was applied to anomaly detection using traditional machine learning techniques to close this gap. However, as illustrated in [Figure 21-2](#ref-ch21_fig02), distinguishing benign anomalies from true failures proved difficult in noisy production environments. A new feature launch, a regional traffic migration, or load-shedding mechanisms kicking in can all look, mathematically, like anomalies. These statistical approaches failed to find widespread adoption because they lacked an understanding of user intent—did the user actually get the outcome they were expecting?
-->

[“非法 SLO”](08-service-level-objectives.md#ref-ch08_implicit_slos)，我们讨论了顾客期望如何围绕历史表现而立足。因此，大量研究被应用于利用传统机器学习技术的异常探测，以弥补这一差距。然而，正如[图 21-2](#ref-ch21_fig02)中所表明的，在吵闹中很难区分良性异常和真正的失败生产环境。新的功能启动，区域交通迁移，或者负荷混合机制都能在数学上看出来，就像异常现象。这些统计方法未能得到广泛采用，因为它们缺乏对用户意图的理解，用户是否实际上得到了他们期望的结果？

<!-- English original
<a id="ref-ch21_fig02"></a>
![Diagram comparing network traffic over time between an ideal scenario with a clear anomaly and a reality scenario with dynamic fluctuations caused by events like feature launches and regional traffic migrations.](assets/sre2_2102.png)
-->

<a id="ref-ch21_fig02"></a>
![图表比较了具有明显异常的理想情景和具有地物发布和区域交通迁移等事件造成的动态波动的现实情景之间的网络流量随时间推移。](assets/sre2_2102.png)

<!-- English original
**Figure 21-2. Network traffic over time: ideal versus reality**
-->

**图 21-2. 网络流量随时间演变：理想与现实**

<!-- English original
One often untapped data source aligns well with user intent: written customer feedback. Historically, processing unstructured feedback from support tickets, social media, and forums was too slow to be an operational signal, but language models have fundamentally changed this dynamic. Unlike traditional metrics, this information is rich in context, often taking the form of “I tried to do X, with environment Y, and got outcome Z.”
-->

一个经常未开发的数据来源与用户意图很吻合：书面客户反馈。历史上，处理支持票，社交媒体，论坛的无结构反馈过于缓慢，无法成为操作信号，但语言模型从根本上改变了这一动态。与传统衡量标准不同，这些信息在背景上是丰富的，通常采取的形式是“我尝试在环境 Y 下做 X，并得到了结果 Z。”

<!-- English original
By clustering feedback based on common properties like time range, operation, environment, or region, AI provides a highly reliable signal for emerging outages. The semantic reasoning capabilities of language models allow them to piece together fragmented reports that individually lack sufficient detail but collectively describe a clear failure pattern. These clusters offer distinct advantages over traditional alerts: the volume of the cluster serves as a natural severity signal, and the intrinsic effort required <a id="ref-id2856"></a><a id="ref-id2857"></a>to write feedback acts as a noise filter.
-->

通过基于时间范围，操作，环境或区域等共同属性的反馈分组，AI 为新兴提供了高度可靠的信号服务中断。语言模型的语义推理能力使得它们能够将各自缺乏足够细节但集体描述一个明显的失败模式的零碎报告拼凑在一起。这些集群比传统告警提供了显著的优势：集群的体积充当自然严重性信号，而写回馈所需的内在努力<a id="ref-id2856"></a><a id="ref-id2857"></a>起到噪声过滤的作用。

<!-- English original
<a id="ref-ch21_case_study_detectr"></a>
-->

<a id="ref-ch21_case_study_detectr"></a>

<!-- English original
<a id="sec-9"></a>
-->

<a id="sec-9"></a>

<!-- English original
### Case Study: Detectr
-->

### 案例研究：Detectr

<!-- English original
To illustrate how these<a id="ref-sitawar_incdet_dp"></a><a id="ref-incdetanal_dp"></a> concepts move from theory to production, let’s look at Detectr, Google SRE’s Gemini-powered platform that analyzes and organizes user feedback to detect user-reported outages. This is essential to monitoring modern systems, as many have intermittent failure modes with differential impact affecting only some users and some use cases. As we add AI to these customer-facing systems, they will fail probabilistically and partially. Ultimately, end users are likely to be the first people to detect these targeted, partial failures. Detectr doesn’t just provide a way of addressing user feedback; it harnesses that feedback to allow end-to-end quality measurement with grounding in real human users.
-->

以说明这些<a id="ref-sitawar_incdet_dp"></a><a id="ref-incdetanal_dp"></a>概念如何从理论转向生产，让我们看看探测器，Google SRE 双子座动力平台，这个平台分析和组织用户反馈，以检测用户报告的服务中断。这对监控现代系统至关重要，因为许多系统间歇性故障模式，其影响不同，仅影响一些用户，有些使用情况。当我们在这些客户-客户系统上添加 AI 时，它们就会在概率和部分程度上失败。最终，最终用户很可能是第一个发现这些有针对性和局部失败的人。检测器并不只是解决用户反馈问题的一种方式；它利用这些反馈来进行端到端的质量测量，并让真正的人类用户能够定位。

<!-- English original
Detectr aggregates signals across social media, customer support, product forums, and other human sources. It functions as an important backstop to traditional monitoring and is designed to catch novel issues that slip through the metric-based net. As shown in [Figure 21-3](#ref-ch21_fig03), this is done through a multipass AI pipeline that generates structured outage reports:
-->

探测器汇总了社交媒体、客户支持、产品论坛和其他人类来源的信号。它作为传统监控的重要后盾，旨在抓住通过计量网出现的新问题。如[图 21-3](#ref-ch21_fig03)所示，这是通过多通道 AI 管道完成的，该管道生成结构化的服务中断报告：

<!-- English original
**1. Augment**
-->

**1. 增增**

<!-- English original
Internal information about the system state is attached from the time of the complaint.
-->

有关系统状态的内部资料自投诉之时起即附上。

<!-- English original
**2. LLM filter**
-->

**2. 大语言模型 过滤器**

<!-- English original
Irrelevant posts are removed and data is categorized.
-->

取消了不相关的员额，并对数据进行了分类。

<!-- English original
**3. Embedding cluster**
-->

**3. 嵌入组群**

<!-- English original
Loose embedding clustering is performed to reduce the search space.
-->

进行放任嵌入集群，以减少搜索空间。

<!-- English original
**4. LLM cluster**
-->

**4. 大语言模型 组**

<!-- English original
Related reports are grouped together to identify potential outages.
-->

相关报告被归为一组，以确定潜在服务中断。

<!-- English original
**5. LLM report**
-->

**5. 大语言模型报告**

<!-- English original
A structured report is generated for triage.
-->

为分门别类编写了一份结构化报告。

<!-- English original
**6. Notification**
-->

**6. 通知**

<!-- English original
The report can be delivered through normal mechanisms like email, tickets, or paging.
-->

报告可以通过电子邮件、罚单或呼救等正常机制提供。

<!-- English original
This process transforms messy, unstructured user feedback into structured, actionable outage notifications that can be sent to the appropriate teams.
-->

这个过程将混乱，无结构的用户反馈转化为结构化，可操作性服务中断，可以发送给适当的团队的通知。

<!-- English original
<a id="ref-ch21_fig03"></a>
![Diagram of a data processing pipeline transforming unstructured data through LLM filtering and clustering into actionable alerts.](assets/sre2_2103.png)
-->

<a id="ref-ch21_fig03"></a>
![数据处理管道图通过大语言模型过滤和集群转换无结构数据成为可操作性告警。](assets/sre2_2103.png)

<!-- English original
**Figure 21-3. A pipeline for scalably processing unstructured data**
-->

**图 21-3. 用于可扩展处理非结构化数据的管道**

<!-- English original
In early 2026, Detectr matured from a prototype into core infrastructure. It has been adopted by teams across all major Google products and has successfully served as the primary method of escalation for many outages. We estimate Detectr’s value with measurements taken during Q4 2025 and Q1 2026—it reduced the impact of these events on customers by thousands of cumulative hours, thanks to earlier detection and deeper understanding. As Ruslan Meshenberg, VP of SRE, commented:

> I think Detectr has been one of the most meaningful projects/products under the AI Ops Program this year. \[It’s\] already shown significant business impact for multiple PAs—YouTube, Maps, Ads, GCP \[Google Cloud\]—providing significantly earlier detection for issues/outages and thus allowing SRE/SWE teams to address the issues earlier. The combination of revenue saved and reputation of reliability upheld by virtue of using Detectr cannot be overstated. It’s on a clear trajectory to become used almost universally across all Google PAs. As the executive sponsor of the AI Ops Program, I think it’s becoming one of the biggest breakout hits of 2025.
-->

2026 年初，探测器从原型机成熟成核心基础设施。它已被跨出所有主要 Google 产品的团队采用，并成功成为许多服务中断的主要升级方法。我们估计探测器在 Q4 2025 和 Q12026 年期间测量值——由于早期的探测和更深入的理解，这些事件对客户的影响减少了数千个累积小时。正如 SRE 的 Ruslan Meshenberg VP 所评论的那样：

> 我认为 Detectr 是今年 AI Ops 计划中最有意义的项目或产品之一。它已对 YouTube、地图、广告、GCP（Google Cloud）等多个产品领域产生了显著的业务影响。它能更早发现问题和服务中断，让 SRE 和软件工程团队及早处理。借助 Detectr 挽回的收入和维护的可靠性声誉，其价值怎么强调都不为过。它显然正在走向 Google 几乎所有产品领域。作为 AI Ops 计划的高管支持者，我认为它正成为 2025 年最引人瞩目的成功项目之一。

<!-- English original
This success illustrates the productionization phase of AI adoption we discussed in [“Structuring for Evolution”](#ref-ch21_structuring_for_evolution). Detectr began as an experiment in semantic reasoning, but its value came from rigorous engineering—building the guardrails, filters, and integration pipelines that turned an experiment into a<a id="ref-id2858"></a><a id="ref-id2859"></a> durable reliability tool.
-->

这一成功说明 AI 收养的制作阶段，我们在[“进化的结构”](#ref-ch21_structuring_for_evolution)中讨论过。探测器最初是作为语义推理的实验，但其价值来自严格的工程——建造护栏、过滤器和集成管道，将实验变成<a id="ref-id2858"></a><a id="ref-id2859"></a> 持久的可靠性工具。

<!-- English original
<a id="sec-10"></a>
-->

<a id="sec-10"></a>

<!-- English original
### AI Impact Assessment
-->

### 评估 AI 的影响

<!-- English original
Finally, <a id="ref-id2860"></a><a id="ref-id2861"></a>situational awareness requires understanding the *scope* of the impact. Complexity in modern services often obscures the blast radius of an incident, making targeted customer communication difficult.
-->

最后，<a id="ref-id2860"></a><a id="ref-id2861"></a> 情境意识要求理解*范围*影响。现代服务的复杂性往往掩盖了事件的影响范围，使目标客户难以沟通。

<!-- English original
We use AI to bridge the gap between technical symptoms and customer impact. An AI agent can review an incident summary, map it to the most likely location and service, and correlate it with an asset management system to determine the most likely set of impacted customers. Furthermore, AI-based matching systems can correlate incoming customer cases with active incidents in real time, automatically detecting if a new report is a symptom of a known outage. This moves impact assessment from a post-incident estimate to a real-time operational signal, allowing SREs to communicate clearly with everyone who is affected.
-->

我们用 AI 来弥补技术症状和客户影响之间的差距。AI 智能体可以审查事件摘要，将其映射到最可能的地点和服务，并与资产管理系统联系起来，以确定最可能受影响的客户。此外，AI- 基于匹配系统的系统可以实时将即将出现的客户案件与正在发生的事件联系起来，自动发现新报告是否是已知服务中断的症状。这使得影响评估从事件发生后的估计转移到实时操作信号，使 SRE 能够与所有受到影响的人明确沟通。

<!-- English original
<a id="sec-11"></a>
-->

<a id="sec-11"></a>

<!-- English original
## Continuous Preparedness
-->

## 持续准备

<!-- English original
Once we know the <a id="ref-contprp_incidresp"></a>system is broken, we must fix it. This layer covers the reaction to failure: managing the complexity of the incident, mitigating the impact, and ensuring we learn from the failure to prevent recurrence.
-->

一旦我们知道<a id="ref-contprp_incidresp"></a>系统被打破，我们必须修复它。这个层覆盖了对失败的反应：管理事件的复杂性，减轻影响，确保我们从未能防止再次发生中吸取教训。

<!-- English original
<a id="sec-12"></a>
-->

<a id="sec-12"></a>

<!-- English original
### Managing Incident Complexity
-->

### 管理事件的复杂性

<!-- English original
A well-executed <a id="ref-hier_contprp_inccom"></a><a id="ref-aignts_incspcinsght"></a><a id="ref-incresp_aignt_incspc"></a>incident response is a race against business loss and customer impact. In our most impactful incidents, it is common for the number of responders to grow, and with it the communication overhead. We want everyone involved in an incident to understand their role and concentrate on their assigned task. Reducing overhead and distraction is an important goal, and AI can help significantly here.
-->

执行良好的<a id="ref-hier_contprp_inccom"></a> <a id="ref-aignts_incspcinsght"></a> <a id="ref-incresp_aignt_incspc"></a> 事件响应是一场对抗商业损失和客户影响的比赛。在我们最有影响的事件中，反应者的数目通常会增加，通讯费用也会增加。我们希望参与事件的每一个人都了解自己的作用，集中精力完成他们的任务。减少间接费用和分散注意力是一项重要目标，AI 能够在这方面大有帮助。

<!-- English original
Instead of asking the incident commander to manually summarize the state of the world for new joiners, AI agents monitor the communication surfaces used during the incident, such as traditional incident response tools, chat spaces, videoconferences, and tracking documents. They then consolidate and summarize this stream of information to ensure the right information is shared at the right time. Furthermore, agents support increased context sharing between humans participating in the incident (e.g., during shift changes), preventing context loss and eliminating the toil of manually creating handoff documents.
-->

与其要求事件指挥官手动总结新加入者的世界状况，AI 智能体监视事件期间使用的通信表面，如传统事件响应工具，聊天空间，视频会议，以及跟踪文件。然后，它们合并和总结这一信息流，以确保在适当时间分享正确信息。此外，智能体支持更多参与事件的人类（如在换班期间）之间的上下文共享，防止上下文丢失，并消除手动创建交接文件琐务。

<!-- English original
The need for dynamic, real-time, actionable context extends beyond communication to the tools we use during incident response. Historical monitoring dashboards were often static, displaying a predefined set of metrics based on rules defined months or years previously. This approach does not tailor to specific incidents and rarely provides a single view that responders can use to understand the current state. As a result, the people working on the incident typically needed to open multiple dashboards—each with multiple graphs that might or might not be important—and manually interact with them based on dimensions relevant to the incident, such as location, time, or customer segment.
-->

需要动态、实时、可操作的背景，从交流到我们在事件响应期间使用的工具。历史监控仪表板往往是静止的，显示一套基于数月或数年前确定的规则的预先确定的度量衡。这种方法并不针对具体事件，很少提供一种单一的观点，反应者可以利用这种观点来理解目前的状况。因此，从事事件工作的人通常需要打开多个仪表板——每个仪表板都带有可能或可能不重要的多个图表——并且根据与事件有关的维度，如位置、时间或客户部分，与他们进行人工互动。

<!-- English original
To manage this complexity and speed up understanding during an incident, we use AI to generate incident-specific insights and tailor the set of graphs on the fly. The AI agents use multiple approaches to decide what graphs need to be on the dashboard:
-->

为了管理这种复杂性，在事件期间加快理解，我们用 AI 来产生针对具体事件的见解，并定制苍蝇上的一组图表。AI 智能体使用多种方法来决定仪表板上需要哪些图表：

<!-- English original
**Historical similarity**
-->

**历史相似性**

<!-- English original
Using embeddings on the incident context and comparing distance to historical incidents to find graphs that were useful in the past
-->

利用事件背景的嵌入，将距离与历史事件进行比较，以找到过去有用的图表

<!-- English original
**Playbook context**
-->

**游戏本上下文**

<!-- English original
Extracting graphs mentioned in the playbooks triggered by the alert
-->

解析游戏本中提及的由 The 告警 触发的图表

<!-- English original
**Intent matching**
-->

**意向匹配**

<!-- English original
Selecting graphs that meet the logical intent of the incident description
-->

选择符合事件描述逻辑意图的图表

<!-- English original
Once the agent has created the set of dashboards, the responder is presented with suggestions of relevant dashboards and views that show impact, related systems, and potential early signals of trouble. Because agents can search quickly across many signals and many sources of context, this capability has driven a measurable reduction in the time it takes to mitigate<a id="ref-id2862"></a><a id="ref-id2863"></a><a id="ref-id2864"></a> incidents across Google.
-->

一旦智能体创建了这套仪表盘，就向响应者提出了显示撞击，相关系统，以及潜在早期麻烦信号的相关仪表盘和视图的建议。由于智能体可以快速搜索许多信号和许多上下文来源，这种能力促使缓解<a id="ref-id2862"></a><a id="ref-id2863"></a><a id="ref-id2864"></a>跨 Google 事件所需的时间可以衡量地减少。

<!-- English original
<a id="sec-13"></a>
-->

<a id="sec-13"></a>

<!-- English original
### Mitigation Versus Root Cause Analysis
-->

### 缓解影响与根因分析

<!-- English original
When applying AI to<a id="ref-hier_contprp_incresgls"></a><a id="ref-incresp_aignt_rspgls"></a> incident response, it is important to distinguish between two distinct<a id="ref-id2865"></a><a id="ref-id2866"></a> phases with different goals: *mitigation* of impact and *root cause analysis of contributing factors*, where we search for deeper understanding.
-->

在应用 AI 至<a id="ref-hier_contprp_incresgls"></a><a id="ref-incresp_aignt_rspgls"></a>事件响应时，必须区分两个不同的<a id="ref-id2865"></a><a id="ref-id2866"></a>阶段，目标不同：*缓解*影响和*根本原因 促成因素分析*，我们在此寻求更深入的理解。

<!-- English original
For many services, finding the right mitigation strategy is often a process of selection rather than discovery. At Google, our incident response AI system analyzes alert types, error codes, system metrics, time of day, and system characteristics, and identifies the most appropriate action from a predefined set, such as “rollback,” “drain,” or “upscale.” In this phase, deep understanding is secondary to speed. Determining which mitigation is effective and safe is the primary concern. By presenting a high-confidence recommendation to the human operator, like “95% confidence that a rollback will mitigate,”<sup><a id="ref-id2867-marker"></a>[2](#ref-id2867)</sup> the AI provides a practical path to reducing incident and customer impact while ensuring our human experts apply judgment.
-->

对于许多服务机构来说，寻找正确的缓解战略往往是一个选择的过程，而不是发现的过程。在 Google，我们的事件响应 AI 系统分析告警类型，错误代码，系统度量衡，时间，以及系统特性，并找出一个预先定义的集合中最合适的动作，如“回滚，”“排水”或“升级”等。在这一阶段，深刻的理解是次于速度的。确定哪些缓解措施是有效和安全的，是首要关切。向人类经营者提出“95%相信回滚会减轻”这样的高信心建议，<sup><a id="ref-id2867-marker"></a>[2](#ref-id2867)</sup> ，AI 提供了一条减少事件和客户影响的实际途径，同时确保我们人类专家运用判断。

<!-- English original
In contrast, root cause analysis requires deep investigation. Here, the AI acts as a detective, generating hypotheses based on system topology and dependencies to identify where an incident may have originated. It traces anomalies back through distributed systems to identify the source of errors, automating the tedious work of sifting through logs. To do this effectively, the AI uses observability data to ground the investigation in fact, topology data to establish the domain of the problem, and anomaly detection <a id="ref-id2868"></a><a id="ref-id2869"></a>systems to pinpoint deviations.
-->

相比之下，根因分析需要深入调查。在此，AI 充当侦探，根据系统地形学和依赖性产生假设，以识别事件可能起源于何方。它通过分布式系统追踪异常现象，以识别错误的来源，自动化通过日志筛选的乏味工作。为了有效做到这一点，AI 使用可观测性数据来对调查进行实测，地形数据来建立问题领域，异常探测<a id="ref-id2868"></a><a id="ref-id2869"></a>系统来确定偏差。

<!-- English original
<a id="sec-14"></a>
-->

<a id="sec-14"></a>

<!-- English original
### Learning from Failure
-->

### 从失败中学习

<!-- English original
The final, and <a id="ref-id2870"></a>arguably most important, step of preparedness is ensuring we do not repeat the same mistakes. We leverage rich historical data from incidents to drive continuous improvement and systematically eliminate risk through structured learning.
-->

最终，和<a id="ref-id2870"></a> 可以说最重要的准备步骤是确保我们不重复同样的错误。我们利用事件产生的丰富历史数据，通过有条理的学习，推动不断改进和系统地消除风险。

<!-- English original
This process begins with the incident report. As explained in [Chapter 15](https://sre.google/sre-book/postmortem-culture) of the first edition of this book, incident reports support a culture of learning from failures, but creating them involves the manual toil of collecting timestamps, chat logs, and graphs. We leverage AI to remove this tax on learning by automatically drafting incident reports, tagging risks, and suggesting action items. This ensures that the documents are created faster and follow a consistent structure, enabling humans to spend their time discussing the lessons learned rather than formatting the timeline.
-->

这一进程从事件报告开始。如本书第一版[第 15 章](https://sre.google/sre-book/postmortem-culture)所解释，事件报告支持从失败中学习的文化，但创建它们涉及收集时间戳，聊天日志，和图表的手册琐务。我们利用 AI 来通过自动起草事件报告，标记风险，以及建议行动项目来取消这种学习税。这确保文件的制作速度更快，并遵循一致的结构，使人类能够花时间讨论所吸取的经验教训，而不是格式化时间表。

<!-- English original
We can extend this learning beyond individual documents to the entire corpus of historical data. AI processes historical incidents to derive metainformation such as common root causes, successful mitigations, and violations of production principles. This aggregate view ensures that appropriate risk tagging—which humans can easily miss—always exists, driving smarter engineering investments.
-->

我们可以把这一学习范围扩大到从个别文件到全部历史数据。AI 处理历史事件以获取普通根本原因等元信息，成功缓解，违反生产原则。这种总的看法确保了适当的风险标记——人类很容易错过——永远存在，驱动更聪明的工程投资。

<!-- English original
This intelligence ultimately feeds back into the code and documentation. AI can identify clusters of similar issues to drive effective deduplication, preventing multiple engineers from investigating the same bug, and can even suggest code-level fixes based on similar past resolutions. Taking this insight gathered from data, we optimize our playbooks to ensure our operational knowledge endures. Playbooks often become stale, drifting out of sync with code and topology. To address this drift, AI systems continuously review existing playbooks against real-world usage during incidents. If an incident occurs for which no playbook exists, the system uses the incident data and the human actions taken to autogenerate a draft playbook, ensuring that the next time the pager fires, the on-call engineer is better prepared than the last. Currently, many individual systems are delivering on small portions of the overall pictures, but the end goal is to<a id="ref-id2871"></a> create an autonomous end-to-end experience.
-->

这种情报最终会反馈到密码和文档中。AI 可以识别类似问题的集群，以驱动有效的分解，防止多个工程师调查同一个 bug，甚至可以建议基于类似过去的决议的代码级修正。从数据中收集的这种见解，我们优化了我们的游戏本，以确保我们的操作知识持久存在。游戏本经常变得僵化，漂移出与代码和地形同步。为了解决这种漂移，AI 系统不断对照事件期间的实际情况审查现有的游戏本。如果发生没有游戏本的事件，系统会利用事件数据和人类行动来自动生成游戏本草稿，确保下一次寻呼器起火时，值班工程师比最后的更能做好准备。目前，许多单个系统正在整体图片的一小部分上投放，但最终目标是<a id="ref-id2871"></a>创建一个自主的端到端体验。

<!-- English original
<a id="sec-15"></a>
-->

<a id="sec-15"></a>

<!-- English original
## Infrastructure Design
-->

## 基础设施设计

<!-- English original
This layer is about <a id="ref-id2872"></a><a id="ref-id2873"></a>engineering the environment the service operates in. It is a powerful tool to improve production health, covering release procedures, testing, and the elimination of toil. The approaches shared can be applied independently of each other, and the order in which you pursue them should be driven by your organization’s specific needs and priorities.
-->

这个层大约<a id="ref-id2872"></a> <a id="ref-id2873"></a> 工程化服务运行在其中的环境。这是一种改善生产健康，包括释放程序，测试，以及消除琐务的有力工具。共同采用的方法可以独立地应用，而你们追求这些方法的顺序应该由你们组织的具体需要和优先事项来决定。

<!-- English original
<a id="sec-16"></a>
-->

<a id="sec-16"></a>

<!-- English original
### Adaptive Change Management
-->

### 自适应变更管理

<!-- English original
SRE is commonly <a id="ref-id2874"></a><a id="ref-id2875"></a><a id="ref-id2876"></a>involved in decisions around deployment: choosing locations, provisioning dependencies, and setting initial scaling factors. Historically, these decisions relied on human intuition and static heuristics. Today, we use AI to connect signals from service taxonomy, dependency health, and historical demand to extract optimal deployment values mathematically.
-->

SRE 通常<a id="ref-id2874"></a> <a id="ref-id2875"></a> <a id="ref-id2876"></a> 参与决定左右部署：选择地点，提供依赖，以及设定初始的缩放系数。历史上，这些决定都依赖于人类直觉和静态的休眠论。今天，我们用 AI 将服务分类学，依赖性健康，历史需求中的信号连接起来，从数学上提取最佳部署值。

<!-- English original
This shift extends to the safety of deployments. Minimizing customer impact during a change is a critical SRE responsibility, often managed by static policies like “wait 30 minutes between deployments to different failure domains.” However, static policies are often too slow for urgent fixes, while being too fast to stop subtle regressions. We are seeing success in using AI to correlate signals and adaptively change the speed of a deployment through its own risk judgments, dynamically optimizing the balance between safety and velocity.
-->

这一转变延伸到安全部署。将改变期间的客户影响最小化是一项关键的责任 SRE，通常由静态政策来管理，比如“在部署之间等待 30 分钟到不同的故障域 ”。然而，静态政策往往太慢，无法紧急解决，同时过于快，无法阻止微妙的倒退。我们正看到在使用 AI 连接信号和通过自身的风险判断来适应性地改变部署的速度方面取得成功，动态地优化了安全与速度之间的平衡。

<!-- English original
Once deployed, the environment must be maintained. Modern platforms provide a large amount of diversity in possible configuration options, and demand on our services is often dynamic, making a service’s optimal configuration a moving target. We use AI systems to continuously review running infrastructure against best practices. By interpreting high-level availability policies, these systems can generate and apply code-level configuration changes at scale, ensuring that the fleet does not drift from its intended design.
-->

一旦部署，环境必须维持。现代平台在可能的配置选项上提供了大量多样性，对我们服务的需求往往充满活力，使得服务的最佳配置成为移动的目标。我们利用 AI 系统，对照最佳做法，不断审查运行中的基础设施。通过解释高阶可用性政策，这些系统可以产生并应用代码级配置的大规模变化，确保集群不会从预定的设计中漂移。

<!-- English original
<a id="sec-17"></a>
-->

<a id="sec-17"></a>

<!-- English original
### Eliminating Toil
-->

### 消除琐务

<!-- English original
The [first edition of this book](https://sre.google/sre-book/eliminating-toil) defined toil as work that is manual, repetitive,<a id="ref-hier_infstr_toil"></a><a id="ref-infstr_toil"></a><a id="ref-toil_elim"></a> automatable, tactical, devoid of enduring value, and scales linearly with service growth. While most of this definition continues to hold true, AI now offers us the ability to automate the automation process itself.
-->

[本书第一版](https://sre.google/sre-book/eliminating-toil)将琐务定义为手动，重复，<a id="ref-hier_infstr_toil"></a> <a id="ref-infstr_toil"></a> <a id="ref-toil_elim"></a> 可自动，战术性，没有持久价值，并随着服务增长线性地进行规模化的工作。虽然这个定义的大部分仍然真实存在，但 AI 现在为我们提供了自动化过程本身自动化的能力。

<!-- English original
The first challenge in reducing toil is seeing it clearly. Human identification of toil is prone to recency bias—we remember the annoying task from this morning, not the chronic time sink from last month. We now use AI to perform real-time analysis of ticket streams, reviewing human actions, investigation steps, and mitigation strategies. By clustering this data, the system identifies high-volume areas ripe for automation that humans might miss. Even if you do not have a well-defined system to track tickets and unplanned work, AI is very capable of deriving insights about unplanned work from emails, chats, docs, etc.
-->

减少琐务的第一个挑战是看清它。琐务的人的识别容易出现惯性偏差——我们记得今天上午的烦人任务，而不是上个月的慢性时间沉积。我们现在用 AI 对票流进行实时分析，审查人类行动，调查步骤，以及缓解战略。该系统通过将这些数据分组，确定了人类可能错过的、已成熟的自动化高容量领域。即使你没有一套明确的系统来追踪门票和计划外的工作，AI 也非常能够从电子邮件，聊天，docs 等中得出对计划外工作的深刻见解。

<!-- English original
Simultaneously, we tackle the noise at the source. An AI ticket interceptor reviews incoming issues, finding similar past tickets and calculating the probability of duplication. Aggregating these duplicates improves the quality of handling, giving the human owner better context and drastically reducing the volume of busywork in the queue.
-->

同时，我们处理源头的噪音。A AI 罚单截取器审查进货问题，发现类似的过去罚单，并计算重复的可能性。把这些重复加在一起，可以提高处理质量，使人类主人有更好的环境，并大大减少排队中繁忙的工作量。

<!-- English original
Once a cluster of toil is identified, we move to automation. AI generates playbooks from the successful actions taken by humans in the past. An agent then processes these playbooks, executing the steps needed to address new tickets autonomously. While autonomous execution is powerful, guardrails need to be put in place to determine what actions are allowed to be fully autonomous and when a human in the loop is needed in terms of reviews and approvals. If the agent encounters a novel situation, it falls back to requesting human help.
-->

一旦一个集群琐务被确定，我们便转向自动化。AI 产生游戏本，来自人类过去成功的行动。智能体然后处理这些游戏本，执行自动处理新票所需的步骤。虽然自主执行是强有力的，但需要设置看守设施，以确定允许哪些行动完全自主，以及何时需要人参与审查和批准。如果智能体遇到新情况，则会退回到请求人类帮助。

<!-- English original
Crucially, this system includes a self-tuning loop. If a ticket resolved by an agent is reopened by a human, it enters an evaluation phase. The system analyzes why the automated fix failed and retunes the playbook, ensuring the agent has better context available the next time it takes action.
-->

关键是，这个系统包括一个自调环。智能体解决的票经人重新开票的，进入评票阶段。系统分析自动修补失败的原因，并重新调整游戏本，确保智能体在下次采取行动时有更好的上下文。

<!-- English original
For toil that cannot be fully automated, AI focuses on enrichment. Historical data shows that a significant portion of ticket resolution time is wasted searching for missing information. We have built systems that process historical interactions to understand what context is required for different issue types. When a new ticket arrives, the system intercepts it, checks for necessary information, and immediately asks the submitter to fill in the gaps before transferring ownership to an SRE. This simple step <a id="ref-id2877"></a><a id="ref-id2878"></a><a id="ref-id2879"></a>eliminates the time-consuming back and forth of context gathering.
-->

对于琐务不能完全自动化的，AI 侧重于浓缩。历史数据显示，很大一部分的票证解析时间被浪费在寻找缺失的信息上。我们建立了处理历史互动的系统，以了解不同类型问题需要什么样的背景。新票到时，系统会拦截，检查必要的信息，并立即要求提交者填补空白，然后将所有权转让给一个 SRE。这个简单的步骤<a id="ref-id2877"></a><a id="ref-id2878"></a><a id="ref-id2879"></a>消除了上下文集合的耗时。

<!-- English original
<a id="sec-18"></a>
-->

<a id="sec-18"></a>

<!-- English original
### Verifying Resilience
-->

### 验证韧性

<!-- English original
Finally, <a id="ref-hier_infstr_resil"></a><a id="ref-infstr_resil"></a><a id="ref-resil_verf"></a>infrastructure design requires proving that the system can survive failure. Natural disasters, cyberattacks, power events, and cooling failures are inevitable; survival is engineered against those constraints. AI is transforming how we decide what to test, how we review plans, and how we analyze results.
-->

最后，<a id="ref-hier_infstr_resil"></a> <a id="ref-infstr_resil"></a> <a id="ref-resil_verf"></a> 基础设施设计需要证明系统能够经受住故障。自然灾害、网络攻击、电力事件和冷却失败是不可避免的；生存是针对这些限制而设计的。AI 正在改变我们如何决定测试什么，如何审查计划，如何分析结果。

<!-- English original
We classify resilience tests according to a structured taxonomy of resilience properties, such as datacenter isolation or traffic management. This taxonomy allows us to partition the comprehensive scope of factors required to validate service resilience.
-->

我们根据韧性属性的结构分类法将韧性测试分类，如数据中心隔离或流量管理。这种分类法使我们能够划分验证服务所需的各种因素的全面范围韧性。

<!-- English original
Often, test authors start with an organic idea for a specific failure scenario rather than a formal property, so the specific resilience property they are evaluating may not be immediately apparent. To address this, the AI reviews every draft test plan and suggests the properties best aligned with the specific scenario. By automatically categorizing tests, it saves time for authors and ensures that data accuracy remains high across the entire corpus of resilience tests.
-->

通常，测试作者首先对特定故障情景提出有机想法，而不是正式属性，因此他们正在评价的具体韧性属性可能不会立即显现出来。为了解决这个问题，AI 审查了每个测试计划草案，并提出与具体情景最符合的属性。通过自动分类测试，它为作者节省了时间，并确保数据准确性在整个韧性测试中保持高水平。

<!-- English original
Google employs a rigorous review and approval process so that tests run in production are sufficiently safe. This often involves a series of preliminary tests that seek to incrementally increase the blast radius of a failure. To help onboard new test authors to this process, the AI conducts a preliminary review of all test plans against established safety guidelines and identifies potential deficiencies that might expose systems to unnecessary risk (such as an overly aggressive deployment strategy, insufficient user segmentation, or the lack of lower-risk preliminary tests). This automated preliminary review reduces the burden on expert human reviewers by ensuring that only sufficiently well-formulated test plans are presented for their assessment.
-->

Google 采用严格的审查和批准程序，使在生产过程中进行的试验足够安全。这往往涉及一系列初步试验，力求逐步增加故障的影响范围。为了帮助新的测试作者加入这一过程，AI 对照既定的安全准则对所有测试计划进行初步审查，并查明可能使系统面临不必要的风险的潜在缺陷（如过于激进的部署策略，用户分区不足，或缺乏风险较低的初步测试）。这种自动初步审查通过确保只提出充分成熟的测试计划以供评估，减轻了专家人审查员的负担。

<!-- English original
After tests are run, the AI analyzes the results by performing a comparative analysis between the steady-state behavior of the service and the behavior observed during the test. Depending on the specific resilience property under evaluation, the model selects distinct metrics to validate that the test produced a measurable impact while confirming that the system survived.
-->

在测试运行后，AI 通过对服务的稳定状态行为和测试期间观察到的行为进行比较分析，分析结果。根据评价中的具体韧性财产，模型选择了不同的衡量标准，以验证测试产生了可衡量的影响，同时确认系统存活下来。

<!-- English original
For example, if a test is designed to verify that a system allows for the loss of a whole datacenter, the results must show that traffic served by the downed cluster dropped to zero and that other clusters picked up the resulting load. In this case, while aggregate global traffic metrics might remain constant, the AI verifies the traffic shift across clusters during the execution window. This confirms that the system was resilient to the specific fault introduced.
-->

例如，如果设计测试是为了验证一个系统允许丢失一个完整的数据中心，结果必须表明被降级的集群所服务的流量下降到零，其他集群也接过了由此而来的负担。在这种情况下，虽然全球总流量指标可能保持不变，但 AI 核实执行窗口期间各组组的流量变化。这证实该系统对引入的具体错误具有弹性。

<!-- English original
Perhaps the most powerful application of AI in this space is determining where the largest resilience gaps exist. We <a id="ref-id2880"></a>feed the system recent incident data to identify which resilience properties could have mitigated those specific outages. We then compare this data against the set of recently executed tests to surface gaps in our testing. This identifies precisely where resilience must be engineered and where the incident needs to be replayed with new protections in place.
-->

也许在这个空间中最强大的应用 AI 是确定哪里存在最大的韧性差距。我们<a id="ref-id2880"></a> 提供系统最近的事件数据，以识别哪些韧性属性可以减轻这些特定服务中断。然后，我们把这些数据与最近进行的测试数据进行比较，然后将数据与测试数据中的空白进行表面比较。这明确了韧性必须设计的地方和事件需要重新进行，并设置新的保护的地方。

<!-- English original
In addition to the insights into testing gaps, proposals often come from centrally defined resilience campaigns that seek to scale lessons learned from a single system to the broader organization. Regardless of the source, once models have identified areas for validation, we present these suggestions to teams to target their investments.
-->

除了对测试差距的深刻认识外，提案往往来自中央界定的韧性运动，这些运动力求将从单一系统学到的经验教训推广到更广泛的组织。无论来源如何，一旦模型确定了需要验证的领域，我们就会向各团队提出这些建议，以瞄准其投资目标。

<!-- English original
Prioritizing the verification that past failure scenarios have been remediated alongside centrally directed resilience campaigns is still a largely human-driven exercise. This involves weighing the cost and desired depth of verification, the likelihood of incident recurrence, and impact of the failure. Complex or high-impact failures may warrant larger-scale verification efforts, while smaller incidents may only necessitate more localized testing or verification. We are also experimenting with AI-driven meta-analyses of incidents across teams or larger groups, helping teams focus their testing budgets on the highest-impact verification efforts.
-->

优先核实过去失败情景与集中指导的韧性运动同时得到补救，这在很大程度上仍然是由人驱动的。这涉及权衡核查的成本和所期望的深度、事件再次发生的可能性以及失败的影响。复杂或影响大的情况可能要求进行更大的核查努力，而较小的事件可能只需要进行更多的局部测试或核查。我们还在试验 AI- 由各团队或更大团队驱动的对事件元分析，帮助各团队把测试预算集中在影响最大的核查工作上。

<!-- English original
Finally, we move from identification to generation. Rather than simply asking teams to address a gap, we are experimenting with having AI draft detailed test plans for them to review and execute. As the corpus of available tests and templates grows, models use them as inspiration, leading to higher-quality and <a id="ref-id2881"></a><a id="ref-id2882"></a><a id="ref-id2883"></a>more impactful test plans being validated across the fleet.
-->

最后，我们从身份识别转向一代人。我们正尝试制定 AI 详细测试计划草案，供它们审查和执行，而不是简单地要求各团队解决差距。随着现有测试和模板的集成不断增长，模型将它们用作灵感，从而导致质量更高，<a id="ref-id2881"></a><a id="ref-id2882"></a><a id="ref-id2883"></a>整个舰队都正在验证更具有撞击力的测试计划。

<!-- English original
<a id="sec-19"></a>
-->

<a id="sec-19"></a>

<!-- English original
## Resilient Products
-->

## 有韧性的产品

<!-- English original
Production <a id="ref-id2884"></a><a id="ref-id2885"></a>health starts at the very beginning of software development. Delivery of resilient products is the fundamental goal; the earlier reliability practices are applied, the more effective our efforts become. In practice, this resilience is defined and measured using SLOs that closely track user experience metrics, such as request success rates, latency percentiles, and data freshness. By anchoring design decisions to these concrete SLOs, teams can quantify the impact of architectural choices and ensure that reliability is an engineered property rather than an afterthought.
-->

生产<a id="ref-id2884"></a> <a id="ref-id2885"></a> 健康始于软件开发的最初。交付有复原力的产品是基本目标；采用早期的可靠性做法，我们的努力就越有效。在实践中，这个韧性的定义和测量使用 SLO，该测量方法密切跟踪用户体验度量，如请求成功率，延迟百分位数，以及数据新鲜度。通过将设计决定固定在这些混凝土上 SLO，团队可以量化建筑选择的影响，并确保可靠性是工程化的财产，而不是事后思考。

<!-- English original
<a id="sec-20"></a>
-->

<a id="sec-20"></a>

<!-- English original
### AI as an SRE Force Multiplier
-->

### 用 AI 提高 SRE 工作效率

<!-- English original
AI represents<a id="ref-id2886"></a><a id="ref-id2887"></a> the next step in SRE automation, evolving from basic workflow automation to autonomous systems requiring minimal human intervention. These systems establish a continuous learning loop: post-incident analyses, real-time production metrics, and historical performance data are continuously fed back into the AI models. This ensures that the AI-driven design and review processes are grounded in real-world production realities, helping to prevent the recurrence of known failure modes. However, there is a misconception that the primary goal of AI is simply to eliminate toil. While reducing operational overhead is an important first step, it has a mathematical ceiling, with the earliest wins being the most valuable.
-->

AI 代表<a id="ref-id2886"></a> <a id="ref-id2887"></a>是 SRE 自动化的下一步，从基本的工作流程自动化发展到需要最低限度人力干预的自主系统。这些系统建立了连续学习循环：事件后分析，实时生产量度，以及历史性能数据不断反馈到 AI 模型中。这确保 AI-驱动设计和审查过程以现实世界生产现实为基础，有助于防止已知故障模式的再次发生。然而，有一种误解认为 AI 的首要目标是简单地消灭琐务。虽然减少运营间接费用是重要的第一步，但它有一个数学上限，最早期的赢家是最有价值的。

<!-- English original
Automating toil is often the first application of AI in operations, but measuring its success merely in hours saved fundamentally misunderstands the value of the AI tools. If an SRE team maintains a healthy toil baseline of 25%, even a massive 5× increase in processing that toil will yield only a modest improvement in traditional engineering productivity. Beyond that improvement, AI makes some existing best practices ROI-positive to deploy, leading to increased standardization, security, and reliability. However, the true promise of AI in operations is not about doing the same work with fewer people; rather, it’s about opening up entirely new capabilities. With the ever-growing scale and complexity of SRE-managed systems, AI acts as a cognitive lever allowing SREs to perform the kind of systemic, proactive engineering work that was previously out of reach.
-->

自动化琐务往往是 AI 在操作中的第一个应用，但仅仅在节省的小时内衡量其成功率，从根本上误解了 AI 工具的价值。如果一个 SRE 团队保持 25%的健康琐务基线，即使加工量的 5×大幅增长，琐务只会使传统工程生产率得到适度的提高。除了这一改进，AI 使一些现有的最佳做法 ROI-得到积极应用，从而导致标准化、安全和可靠性的提高。更何况，行动的真正承诺 AI 并不是要用更少的人来做同样的工作，而是要开放全新的能力。随着 SRE-管理系统的规模和复杂性不断增长，AI 充当认知杠杆，使 SRE 能够完成以前无法达到的系统性，主动性的工程工作。

<!-- English original
The logical next step is to tap into the immense opportunity that lies in scaling our ability to design autonomous and reliable systems in the first place. Beyond daily maintenance, the majority of Google SRE work is in developing and transforming large systems. By applying AI to these human-driven tasks—designing new components, managing migrations, and reviewing code—we unlock a force multiplier that far exceeds the gains from simple ticket automation.
-->

下一步合乎逻辑的是利用巨大的机会，即首先扩大我们设计自主和可靠系统的能力。除了日常维护外，大部分 Google SRE 工作是在开发和改造大型系统。通过应用 AI 这些由人驱动的任务——设计新组件，管理迁移，审查代码——我们解锁了一个远远超过简单票务自动化收益的增强力。

<!-- English original
<a id="sec-21"></a>
-->

<a id="sec-21"></a>

<!-- English original
### AI Design and Launch Reviews
-->

### AI 设计与上线评审

<!-- English original
SRE teams <a id="ref-id2888"></a><a id="ref-id2889"></a>play a key role in reviewing design documents to ensure they meet production standards. This process often requires significant human effort, and the quality of the outcome tends to depend heavily on the experience level of the specific reviewer.
-->

SRE 团队 <a id="ref-id2888"></a> <a id="ref-id2889"></a> 在审查设计文件以确保它们达到生产标准方面发挥关键作用。这一过程往往需要大量人力努力，结果的质量往往在很大程度上取决于具体审查者的经验水平。

<!-- English original
To address this, we created an AI design review system. This system is based on a model trained on our internal knowledge base of reliable system designs, as well as specific insights from past incident reports. It scans design documents to check that known production principles are addressed and known risks are avoided. While this approach does not eliminate the need for human judgment, it significantly improves throughput by performing a first-level review. It enables humans to spend less time on basic compliance checks and more time on complex architectural decisions, while ensuring that even low-risk designs meet a minimum bar of quality without requiring a human bottleneck.
-->

为了解决这个问题，我们创建了 AI 设计审查系统。该系统的基础是一个以我们内部可靠系统设计知识库培训的模式，以及过去事件报告的具体见解。它扫描设计文件，检查已知的生产原则是否得到处理，已知的风险是否得到避免。虽然这种方法并不消除对人判断的需要，但通过进行一级审查，它大大提高了吞吐量。它使人类能够减少基本合规检查的时间，增加复杂建筑决策的时间，同时确保即使是低风险的设计也满足最低质量标准，而不需要人类瓶颈。

<!-- English original
Similarly, we augment the launch review process. Compliance for launches is often a tedious task involving checklists and manual verification. We now use AI agents to filter and raise signals from the actual production prototype being considered for launch. By automatically analyzing the prototype’s behavior against reliability standards, the agent makes reviews more thorough and cost-effective, preventing fragile services from ever entering the fleet.
-->

同样，我们加强了启动审查进程。发布遵守要求常常是一项烦琐的任务，涉及核对表和人工核查。我们现在使用 AI 剂过滤和提升来自考虑发布的实际生产原型的信号。通过自动分析原型机的行为与可靠性标准，智能体使审查更彻底，更具有成本效益，防止脆弱的服务进入集群。

<!-- English original
Finally, as models improve, we are moving from reactive review to proactive exploration. We are experimenting with AI systems that autonomously scan large, complex codebases to detect risky patterns and critical weaknesses before they manifest as incidents. This scales the impact of our incident reports: instead of a lesson learned being applied to one service, AI can identify every other service in the fleet that shares the same vulnerability, and proactively open a bug to fix it. This is the beginning of true self-healing design, where the system improves itself based on the collective experience of the entire organization.
-->

最后，随着模式的改进，我们正在从被动审查转向主动探索。我们正在试验 AI 自动扫描大型复杂密码库的系统，以发现风险模式和关键弱点，然后将其显示为事件。这可以衡量我们事件报告的影响：而不是将一个服务应用到一个服务中，AI 可以识别集群中所有与我们有着相同脆弱性的其他服务，并主动打开一个 bug 来修复它。这是真正自我康复设计的开始，系统根据整个组织的集体经验自我改进。

<!-- English original
<a id="sec-22"></a>
-->

<a id="sec-22"></a>

<!-- English original
## Emergent Reliability
-->

## 涌现的可靠性

<!-- English original
The ultimate goal is to make production health inherent to all infrastructure, development, processes, and culture. Software becomes reliable by default.
-->

最终目标是让基础设施、开发实践、流程和文化共同支撑生产系统的健康运行。这样，软件默认就能可靠运行。

<!-- English original
<a id="sec-23"></a>
-->

<a id="sec-23"></a>

<!-- English original
### The Path to Autonomy
-->

### 走向自主运行的路径

<!-- English original
Adopting AI in SRE is <a id="ref-hier_emerrel_auton"></a><a id="ref-emrgnt_auton"></a>not a binary switch; it is a structured journey from standard human-operated tooling to fully autonomous systems. To guide this evolution safely and effectively, we use a maturity model, as illustrated in [Table 21-1](#ref-ch21_table_01). This model helps achieve *emergent reliability*, where systems become more reliable by design, minimizing manual interventions. The levels are defined by the degree of automation across key operational functions: monitoring, investigation, approval, actuation, and self-directed operations.
-->

在 SRE 中采用 AI 是一个循序渐进的过程。<a id="ref-hier_emerrel_auton"></a><a id="ref-emrgnt_auton"></a>团队从人工操作常规工具起步，逐步迈向系统完全自主运行。我们用[表 21-1](#ref-ch21_table_01)中的成熟度模型来规划这一过程，以便安全、有效地推进。这个模型有助于实现*涌现的可靠性*，让系统凭借自身设计变得更可靠，尽量减少人工干预。各等级按关键运维环节的自动化程度划分，涵盖监控、调查、审批、执行操作和自主运行。

<!-- English original
<a id="ref-ch21_table_01"></a>
-->

<a id="ref-ch21_table_01"></a>

<!-- English original
**Table 21-1. Levels of autonomy**

| **Action → Level ↓** | **Monitor** | **Investigate** | **Approve** | **Actuate** | **Self-direct** |
| --- | --- | --- | --- | --- | --- |
| L0: Manual | Automation | Human | Human | Human | Human |
| L1: Assisted | Automation | Automation | Human | Human | Human |
| L2: Partial | Automation | Automation | Human | Automation | Human |
| L3: High | Automation | Automation | Automation | Automation | Human |
| L4: Full | Automation | Automation | Automation | Automation | Automation |
-->

**表 21-1. 自治级别**

| **行动 + 级别 + 级别** | **监视器** | **调查** | **核准** | **启动** | **自导自演** |
| --- | --- | --- | --- | --- | --- |
| L0：手动 | 自动化 | 人类 | 人类 | 人类 | 人类 |
| L1：协助 | 自动化 | 自动化 | 人类 | 人类 | 人类 |
| L2：部分内容 | 自动化 | 自动化 | 人类 | 自动化 | 人类 |
| L3：高 | 自动化 | 自动化 | 自动化 | 自动化 | 人类 |
| L4：满语 | 自动化 | 自动化 | 自动化 | 自动化 | 自动化 |

<!-- English original
The five levels of increasing autonomy are:
-->

五个层次的自治权增加：

<!-- English original
**L0: Manual Execution**
-->

**L0：手动执行**

<!-- English original
All activities are human-driven. Humans must *investigate* alerts, *approve* any course of action, *actuate* the changes, and handle any *operational resolution* that is required.
-->

所有活动都是由人类驱动的。人类必须*调查*告警，*核准*任何行动方针，*激活*变化，并处理任何需要的*执行决议*。

<!-- English original
**L1: Assisted**
-->

**L1：协助**

<!-- English original
Automation extends to *monitoring* and *investigation*. The AI agent can analyze data and provide insights or suggestions (an AI-driven incident hypothesis), but a human is still required to *approve* any action and manually *actuate* it.
-->

自动化延伸至*监控*和*调查*。AI 智能体可以分析数据并提供见解或建议（一种 AI-驱动的事件假说），但人类仍然需要*核准*任何动作并手动*激活*。

<!-- English original
**L2: Partial Autonomy (Human Approval)**
-->

**L2：部分自治（人类批准）。**

<!-- English original
Systems can *monitor*, *investigate*, and even *actuate* changes. However, a human must explicitly *approve* any plan before the system proceeds with an actuation. Partial Autonomy is called for when a safety check fails, or it can be a short-lived safety net as we build trust in the AI system.
-->

系统可以*显示器*，*调查*，甚至*激活*变化。然而，人类必须明确*核准*任何计划，在系统启动之前。当安全检查失败时，要求部分自主，或者在我们建立对 AI 系统的信任时，它可以是短暂的安全网。

<!-- English original
**L3: High Autonomy**
-->

**L3：高度自治权。**

<!-- English original
Automation covers *monitoring*, *investigation*, *approval*, and *actuation* for specific, well-defined scenarios. The AI agent can independently detect, decide, and act within predefined bounds without human approval, though humans are often notified. Humans still handle novel situations requiring *operational resolution*. Safety relies heavily on technical controls and guardrails.
-->

自动化覆盖*监控*，*调查*，*核准*，以及*激活*，用于具体，定义明确的情景。AI 智能体可以独立地检测，决定，并在未经人类批准的情况下在预先确定的界限内行动，尽管人类经常被通知。人类仍然处理需要的新情况*执行决议*。安全严重依赖技术控制和护卫。

<!-- English original
**L4: Full Autonomy**
-->

**L4：完全自治。**

<!-- English original
An AI agent can:

- Devise and execute a sequence of actions to diagnose, mitigate, and resolve incidents—especially those not covered by simple, linear playbooks.
- Continuously monitor the impact of its interventions on the system’s state and performance.
- Adapt its strategy in real time based on the observed outcomes. This includes the ability to attempt alternative mitigations if initial actions are ineffective, or to initiate rollbacks if an action has adverse effects.
- Manage the entire incident lifecycle until the system is confirmed to be back in a stable and desired state, going beyond just the initial trigger and actuation.
-->

AI 智能体可以：

- 制定并实施一系列行动，诊断、减轻和解决事件——特别是那些没有被简单、线性游戏本覆盖的事件。
- 持续监控其干预措施对系统状况和业绩的影响。
- 根据观察到的结果，实时调整其战略。这包括在初始行动无效的情况下尝试其他缓解措施的能力，或在某项行动产生不良影响的情况下启动回滚的能力。
- 管理整个事件生命周期，直到系统被确认恢复到稳定且理想的状态，超越了最初的触发和激活。

<!-- English original
As systems move toward higher levels of autonomy, the potential risks and failure modes associated with autonomous actions, particularly in complex production environments, increase significantly. These risks must be managed through rigorous testing and strict technical guardrails.
-->

随着系统向更高程度的自主发展，与自主行动相关的潜在风险和失败模式，特别是在复杂情况下生产环境，大幅增加。必须通过严格的测试和严格的技术护栏来管理这些风险。

<!-- English original
Moving a system to a higher level of autonomy is a significant decision that must be gated by rigorous evaluation, demonstrated reliability, and robust safety mechanisms. Prerequisites for progressing to higher levels include comprehensive test coverage, well-defined rollback mechanisms, established error budgets, and a history of successful operations at the current level of autonomy. Key safety principles include risk-scaled rigor, thorough evaluations, secure APIs, auditability, and clear human oversight and override capabilities.
-->

将一个系统提升到更高的自主水平是一项重大决定，必须通过严格的评价、证明的可靠性和强有力的安全机制来加以约束。向更高水平推进的前提条件包括全面测试覆盖，定义明确回滚机制，建立错误预算，以及在当前自主水平上成功运行的历史。关键的安全原则包括风险等级严格、彻底评价、安全 API、可审计性、以及明确的人类监督和超载能力。

<!-- English original
It is critical to remember that the goal is not for every system to reach L4. The appropriate level of autonomy depends on the specific context, balancing benefits like increased reliability and reduced toil against potential risks. When determining the appropriate level, consider factors such as system criticality, organizational risk tolerance, operational maturity, and the cost of failure. An AI system at a lower level of autonomy, when properly implemented, can provide substantial value and may be preferable to a higher-level system if the risks outweigh the <a id="ref-id2890"></a><a id="ref-id2891"></a>benefits.
-->

切切要记住，目标并不是每个系统都能达到 L4。适当程度的自主取决于具体情况，在提高可靠性和降低琐务等效益与潜在风险之间保持平衡。在确定适当水平时，考虑系统临界度，组织风险承受能力，业务成熟度，故障成本等因素。AI 自主程度较低的系统，如能适当实施，可提供大量价值，如果风险大于<a id="ref-id2890"></a><a id="ref-id2891"></a> 效益，则可能比较高层次系统更可取。

<!-- English original
<a id="sec-24"></a>
-->

<a id="sec-24"></a>

<!-- English original
### Case Study: AI Operator
-->

### 案例研究：AI Operator

<!-- English original
To better understand <a id="ref-hier_emerrel_aiop"></a><a id="ref-emrgnt_aiop"></a><a id="ref-aiopcs"></a>the journey through SRE autonomy levels, let’s look at AI Operator, an initiative within Google SRE to automate the handling of routine and predictable production incidents. AI-driven operations tools like AI Operator are becoming essential to managing the scale and complexity of modern systems.
-->

为了更好地理解<a id="ref-hier_emerrel_aiop"></a><a id="ref-emrgnt_aiop"></a><a id="ref-aiopcs"></a> 进入 SRE 自主级别的旅程，让我们看看 AI 操作员，GoogleSRE 内部的一项举措，将日常和可预测的生产事故的处理自动化。AI- 驱动的操作工具如 AI 操作器正变得对现代系统的规模和复杂程度的管理至关重要。

<!-- English original
AI Operator functions as an AI agent designed to be the first responder to production alerts. It ingests alert signals and leverages a set of extensible modules to perform multiple investigations. Its reasoning process (as shown in [Figure 21-4](#ref-ch21_fig04)) is guided by examples derived from how human experts have effectively investigated similar past incidents. This allows the agent to form and test hypotheses to perform root cause analysis. Once the analysis is complete, AI Operator can select from a catalog of available mitigation actions. Based on preconfigured permissions, it then executes the chosen mitigation.
-->

AI 操作者作为 AI 剂发挥功能，设计成生产第一反应者告警。它能摄取告警信号，并带动一组可扩展模块来进行多项调查。其推理过程（如[图 21-4](#ref-ch21_fig04)所示）以人类专家如何有效调查类似过去事件所得出的例子为指导。这使得智能体可以形成并测试假说来进行根因分析。一旦分析完成，AI 操作员可以从现有缓解行动目录中选择。根据预配置权限，它然后执行所选的缓解。

<!-- English original
<a id="ref-ch21_fig04"></a>
![Diagram illustrating the AI Operator's workflow for handling production alerts, including tasks such as reading server errors, fetching job details, and investigating task failures.](assets/sre2_2104.png)
-->

<a id="ref-ch21_fig04"></a>
![图表说明 AI 操作员处理生产的工作流程告警，包括读取服务器错误，获取工作细节，调查任务失败等任务。](assets/sre2_2104.png)

<!-- English original
**Figure 21-4. AI Operator chain of thought**
-->

**图 21-4. AI 运营商连锁思维**

<!-- English original
AI Operator’s path through the SRE autonomy levels illustrates a safe and progressive approach to AI adoption in production:
-->

AI 操作员通过 SRE 自主级别的途径，说明了在生产中采用 AI 的安全渐进方法：

<!-- English original
**Level 1: Assisted**
-->

**第 1 级：受援**

<!-- English original
From the outset, AI Operator provides assistive capabilities. It automatically performs *monitoring* and *investigation* on incoming alerts, correlates signals, checks for similar past incidents, and summarizes its findings. This gives human on-callers immediate context and potential diagnostic paths, accelerating their understanding. The on-caller still handles *approval*, *actuation*, and any *complex planning*.
-->

AI 操作员从一开始就提供辅助能力。它自动在收到的告警上执行*监控*和*调查*，将信号联系起来，检查过去类似的事件，并总结其调查结果。这使受召者能够立即了解情况和潜在的诊断途径，加快理解。随叫随到的仍处理*核准*，*激活*，以及任何*复杂规划*。

<!-- English original
**Level 2: Partial Automation**
-->

**二级：部分自动化**

<!-- English original
After its investigation, AI Operator proposes concrete mitigation actions with clear justification. These actions can range from draining network traffic from a cluster to rolling back a software or configuration update. The system handles *monitoring* and *investigation* and can *actuate* the changes, but requires human *approval*. The exact commands and the reasoning are presented to a human SRE, who must review and explicitly approve the action before it is executed. *Complex planning* remains manual. This human-in-the-loop model provides safety while still significantly speeding up mean time to mitigation for common incident patterns.
-->

调查后，AI 运营商提出具体的缓解行动，并有明确的理由。这些行动可以从从集群排水到软件或配置更新的回滚等一系列的网络流量。系统处理*监控*和*调查*，可以*激活*变化，但需要人*核准*。确切的命令和推理被提交给一个人类 SRE，他必须审查并明确批准行动后才能执行。*复杂规划* 仍为手工。这种人行走模式提供了安全，同时大大加快了减缓常见事件模式的平均值。

<!-- English original
**Level 3: High Automation**
-->

**三级：高自动化**

<!-- English original
AI Operator provides Level 3 capabilities for specific, well-understood scenarios. These are low-risk actions where the system handles *monitoring*, *investigation*, *approval*, and *actuation*. Examples include autonomously restarting a single aberrant task within a large job or clearing a specific type of cache known to cause transient issues. Promotion of any action to Level 3 requires rigorous validation in a dedicated evaluation framework, demonstrating a very high success rate and excellent safety record during Level 2 operations. Humans are typically informed of actions taken. *Complex planning* for novel issues remains a human task.
-->

AI 操作员为特定，通晓的情景提供三级能力。这些是系统处理*监控*，*调查*，*核准*，*激活*的低风险动作。例子包括自主地在大任务中重新开始单一的异常任务，或者清除已知引起瞬间问题的特定类型的缓存。将任何行动推广到三级需要在专门的评价框架内进行严格的验证，在二级操作中显示非常高的成功率和出色的安全记录。人类通常了解所采取的行动。*复杂规划* 对于新问题，仍然是人类的任务。

<!-- English original
**Level 4: Full Autonomous**
-->

**4 级：完全自治**

<!-- English original
The long-term vision for AI Operator is to achieve Level 4 autonomy across a wide range of scenarios. This involves enabling the system to autonomously handle complex tasks within its operational domain, such as sophisticated traffic management and multistep mitigations, from end to end. Reaching this state of full automation for advanced use cases is a significant goal, contingent on further advancements in AI reasoning, real-time risk assessment, and provable safety guarantees.
-->

AI 运营商的长期愿景是，实现 4 级自主，涵盖多种情景。这涉及使该系统能够自主地处理其业务领域内的复杂任务，例如从头到尾的复杂的交通管理和多步骤的减缓。达到先进使用案例全自动化状态，是一个重要目标，取决于 AI 推理，实时风险评估，以及可证明的安全保障的进一步进展。

<!-- English original
AI Operator has self-improving capabilities. Through an evaluation framework that analyzes incident metadata and compares automated actions against ideal human responses (referred to as *golden data*), the system can identify areas for improvement. Techniques like [LLM-as-a-judge](https://oreil.ly/tvWcB) help refine its investigation logic and decision making over time, creating a virtuous feedback loop.
-->

AI 运营商拥有自我改进的能力。通过一个分析事件元数据，并将人类理想反应的自动行动进行比较的评价框架（称为*金色数据*），系统可以确定需要改进的领域。技术如[LLM- 作为法官](https://oreil.ly/tvWcB)有助于完善其调查逻辑和随时间推移的决策，形成良性反馈循环。

<!-- English original
[Figure 21-5](#ref-ch21_fig05) shows the evaluation framework in action. On the left side, the agent correctly diagnosed the problem and mitigated it. On the right side, the agent incorrectly diagnosed the problem and therefore failed to mitigate it. Our LLM judge generated a critique and provided a suggestion of how to improve the agent.
-->

[图 21-5](#ref-ch21_fig05) 显示评价框架在行动。左侧，智能体正确诊断出问题并缓解了问题。在右侧，毒剂错误地诊断出问题，因此未能缓解。大语言模型 我们的法官产生了批评，并就如何改进智能体提出了建议。

<!-- English original
<a id="ref-ch21_fig05"></a>
![Diagram comparing two scenarios using LLM-as-a-Judge: one where the AI operator successfully diagnoses and mitigates an issue, and another where both diagnosis and mitigation fail, with critiques for improvement.](assets/sre2_2105.png)
-->

<a id="ref-ch21_fig05"></a>
![图表比较了两种情景，使用 LLM-作为法官：一种是 AI 操作者成功地诊断和缓解了一个问题，另一种是诊断和缓解都失败，并提出了改进意见。](assets/sre2_2105.png)

<!-- English original
**Figure 21-5. Using AI Operator’s LLM-as-a-Judge framework**
-->

**图 21-5. 使用 AI 运营商作为法官的框架 LLM-**

<!-- English original
The impact of AI Operator is already being felt, and it is shifting the very nature of on-call work. Rather than simply acting as a faster set of hands for routine tasks, it serves as an analytical partner capable of instantly synthesizing signals across vast, interconnected infrastructure layers. Delegating the overwhelming volume of data correlation and initial hypothesis testing to AI empowers human engineers to operate at a higher level of abstraction. Teams adopting the tool are resolving incidents more quickly; perhaps more importantly, they are gaining the capacity to tackle novel reliability challenges, design resilient architectures, and safely manage a scale of operations<a id="ref-id2892"></a><a id="ref-id2893"></a><a id="ref-id2894"></a> that would otherwise outstrip human capability.
-->

AI 操作员的影响已经被感觉到，它正在转移值班工作的性质。它不仅仅是作为日常任务的更快的一组人，而是作为一个分析伙伴，能够立即合成跨越广大、相互联系的基础设施层的信号。将压倒性的数据关联量和初步假说测试委托给 AI，使人类工程师能够以更高的抽象水平进行操作。采用这一工具的团队正在更快地解决事件；也许更重要的是，他们正在获得应对新的可靠性挑战、设计具有复原力的架构和安全管理规模的行动的能力<a id="ref-id2892"></a><a id="ref-id2893"></a><a id="ref-id2894"></a>，否则将超过人的能力。

<!-- English original
<a id="sec-25"></a>
-->

<a id="sec-25"></a>

<!-- English original
### The Organizational Shift
-->

### 组织转型

<!-- English original
Achieving emergent <a id="ref-hier_emerrel_bpc"></a><a id="ref-emrgnt_bpc"></a>reliability requires more than just new technology; it requires a fundamental shift in business processes, incentives, and culture. Every journey will be different, as these challenges are deeply rooted in the specifics of an organization. There is no specific framework or recipe that will work universally. To illustrate the magnitude of this challenge, we can look at how Google SRE has been evolving since the first edition of this book was published, and how AI is fundamentally reshaping the organization today while keeping it anchored to its original mission.
-->

要实现<a id="ref-hier_emerrel_bpc"></a><a id="ref-emrgnt_bpc"></a>涌现的可靠性，除了采用新技术，还要从根本上改变业务流程、激励机制和组织文化。各组织遇到的挑战与自身情况密切相关，因此推进路径各不相同。很难有一套框架或做法能普遍适用。要理解这项变革的难度，可以看看第一版出版以来 Google SRE 的演变，以及 AI 如何在延续其原有使命的同时，从根本上改变这个组织。

<!-- English original
Since its inception in 2003, the SRE organization has continually reinvented itself to adjust to the growing scale and complexity of our systems. This evolution was driven by product needs: the early days of Search and Ads forged the premises of error budgets, Gmail introduced the requirement for stateful user data management, the explosion of YouTube pushed the boundaries of networking, and the launch of Google Cloud shifted us from managing internal infrastructure to user-facing B2B solutions.
-->

SRE 自 2003 年成立以来，本组织不断进行自我改造，以适应我们系统日益扩大的规模和复杂性。这一演变是由产品需求驱动的：搜索与广告早期伪造了错误预算的前提，Gmail 引入了对状态用户数据管理的要求，YouTube 的爆炸推开了网络的界限，推出 Google Cloud 将我们从管理内部基础设施转向了用户-faceB2B 解决方案。

<!-- English original
Technological step changes also drove adaptation. The shift to mobile, for example, forced SRE to extend its focus beyond server-centric SLOs to include client-side reliability and to adjust change management strategies for app store release patterns. However, these evolutions were largely organic. The integration of AI represents a unique disruption because it challenges the operating model we have spent the past 10 years perfecting.
-->

技术步骤的改变也推动了适应。例如，转向移动式，迫使 SRE 将其重点扩展到服务器中心以外 SLO，包括客户端可靠性，并调整应用商店发布模式的变更管理策略。然而，这些演变在很大程度上是有机的。AI 的整合代表着独特的干扰，因为它挑战了我们过去 10 年的完善操作模式。

<!-- English original
For the last decade, Google SRE focused heavily on *platform engineering*. We acknowledged the inefficiencies of fragmentation and prioritized standardization, centralization, and aggressive deduplication. We built a culture where standardization was the gold standard.
-->

过去十年来，GoogleSRE 大量关注*平台工程*。我们承认分散化和优先标准化、集中化和激进的分化效率低下。我们建立了一种标准化是金本位的文化。

<!-- English original
AI disrupts this cycle. The transformation is happening toward the end of a normalization cycle, forcing us to pivot when our organizational inertia is pulling toward stability. The pace of technological change is unprecedented: while personal computing performance roughly doubled every two years, the capabilities of applied AI have improved by at least an order of magnitude in the last two years alone. Integrating this superexponential acceleration into a five-year strategy requires us to think very differently about how we organize.
-->

AI 扰乱了这个循环。变革正在走向正常化周期的结束，迫使我们在我们组织惯性向稳定方向推进时，先行发展。技术变革的速度是前所未有的：虽然个人计算性能大约每两年翻一番，但应用 AI 的能力仅在过去两年中至少提高了一个数量级。把这种超责任加速纳入五年战略，需要我们以非常不同的思路思考我们如何组织。

<!-- English original
To find the right product-market fit for AI, we had to encourage individual teams to experiment closer to their specific products. We intentionally sponsored incubator structures and accepted the duplication of solutions—anathema to traditional SRE thinking—to maximize learning velocity. We defined graduation paths to promote local solutions to broader use only after they had proven their value. This decentralized approach allows us to navigate the standardization versus innovation polarity by letting the most effective patterns emerge from the bottom up.
-->

为了找到适合 AI 的正确产品市场，我们不得不鼓励单个团队进行更接近其特定产品的实验。我们有意赞助孵化器结构，并接受与传统 SRE 思想相重复的解决方案，以最大限度地提高学习速度。我们确定了毕业道路，以促进地方解决办法，只有在这些办法证明价值之后，才能更广泛地加以使用。这种分散的办法使我们能够通过让最有效的模式从下而上地出现来引导标准化与创新的两极性。

<!-- English original
This shift creates a significant human challenge. We found that the primary hurdle was not teaching junior engineers to use AI; it was rebuilding the intuition of our senior engineers. In a world where a human mistake can bring a service down, SREs are rightfully conservative. The idea of having fundamentally probabilistic systems interacting with complex production environments is scary.
-->

这一转变对人类构成重大挑战。我们发现，首要障碍不是教初级工程师使用 AI；而是重建我们高级工程师的直觉。在人类的错误可以使服务衰落的世界中，SRE 是正当的保守主义。拥有与复杂体互动的根本性概率系统生产环境的想法是可怕的。

<!-- English original
To overcome this, we had to help some of our most senior engineers learn new habits and techniques. We needed to build trust and confidence iteratively, training people to use the tools of today to build the tools of tomorrow. This is not just about learning to use a model; it is about building confidence in changing daily behaviors, and using a rigorous approach to understand and mitigate any novel risks that are emerging from the new patterns.
-->

为了克服这一点，我们必须帮助一些最高级的工程师学习新的习惯和技术。我们需要反复建立信任和信心，培训人们利用今天的工具来建立明天的工具。这不仅仅是学习使用模型；而是在改变日常行为方面建立信任，并采用严格的方法来理解和减轻从新模式中出现的任何新风险。

<!-- English original
Enabling this transformation involves standard engineering, data pipelines, and integration rather than pure modeling. At Google’s scale, the challenge is meeting users where they are. Rather than building a single, monolithic AI approach, we treat the transformation as a collection of microfeatures integrated into existing workflows.
-->

促成这种转变需要标准工程、数据管道和一体化，而不是纯粹的模型。以 Google 的规模来看，挑战在于与用户在何方见面。我们不但没有建立单一的，单体的 AI 方法，而是把变换视为一个集微地物于一体的集合，融入现有的工作流程。

<!-- English original
One of the main challenges of SRE remains identifying and solving problems that occupy the ideal intersection of being worth the effort and being technically achievable. Just like 10 years ago, the path to success lies in identifying achievable targets and iterating. This pragmatic approach of chipping away at complex problems is better achieved with strong domain expertise. SRE was built on the premise that you hire engineers to do the work, and then to engineer it away. This principle remains true today. AI simply expands<a id="ref-id2895"></a><a id="ref-id2896"></a> the definition of *what* can be engineered away.
-->

SRE 的主要挑战之一仍然是查明和解决那些值得努力和技术上可以实现的理想交汇点。与十年前一样，成功的途径在于确定可实现的目标和延缓。这种处理复杂问题的务实办法，如果有强大的领域专门知识，就更好。SRE 建造的前提是你聘请工程师来完成这项工作，然后把它设计掉。这一原则今天依然适用。AI 只是扩展<a id="ref-id2895"></a><a id="ref-id2896"></a>，*什麽*的定义可以被设计掉。

<!-- English original
<a id="sec-26"></a>
-->

<a id="sec-26"></a>

<!-- English original
## Conclusion
-->

## 小结

<!-- English original
The integration of AI into Site Reliability Engineering marks a fundamental shift, transforming both the practice and the systems we manage. It is a transformation occurring at a velocity that defies our traditional planning cycles, forcing us to rethink how we build and operate software.
-->

AI 整合到站点可靠性工程，标志着一个根本的转变，既改变了我们管理的做法，也改变了我们管理的制度。这是一个以速度发生的转变，它破坏了我们传统的规划周期，迫使我们重新思考我们如何建立和操作软件。

<!-- English original
This chapter describes how we have navigated this shift by organizing our strategy around the hierarchy of production health:
-->

本章介绍我们如何通过围绕生产卫生的等级来组织战略来引导这一转变：

<!-- English original
**Sociotechnical foundations (psychological safety and continuous improvement)**
-->

**社会技术 基础（心理安全感和持续改进）**

<!-- English original
Establishing the governance, technical guardrails, and cultural frameworks necessary to trust AI in the loop
-->

建立必要的治理、技术保护设施和文化框架，以信任 AI

<!-- English original
**Situational awareness**
-->

**了解情况**

<!-- English original
Moving beyond static metrics to true semantic understanding, using tools like Detectr to perceive user intent amid the noise
-->

超越静态度量，实现真正的语义理解，使用检测器等工具，

<!-- English original
**Continuous preparedness**
-->

**持续准备**

<!-- English original
Positioning AI as a partner in incident management, using real-time dashboards to mitigate impact, and transforming root cause analysis from a search problem into a solved problem
-->

定位 AI 作为事件管理中的合作伙伴，使用实时仪表板来减轻影响，并将根因分析从搜索问题转变为解决的问题。

<!-- English original
**Infrastructure design**
-->

**基础设施设计**

<!-- English original
Engineering the environment to be robust by eliminating toil through autonomous agents and verifying resilience through AI-generated testing
-->

通过自主剂消除琐务并通过韧性至 AI-进行核查，使环境变得健全

<!-- English original
**Resilient products**
-->

**耐力产品**

<!-- English original
Baking reliability into the product from day zero by using AI as a force multiplier in design and code review
-->

从零天开始将可靠性用 AI 作为设计中的增强力量和代码审查作为产品

<!-- English original
**Emergent reliability**
-->

**涌现的可靠性**

<!-- English original
The ultimate goal, where autonomy and reliability become inherent properties of the system, reducing the need for manual intervention
-->

最终目标，即自主性和可靠性成为系统固有属性，从而减少人工干预的必要性

<!-- English original
The landscape of AI changes rapidly. By focusing on the enduring principles of human augmentation, measured autonomy, continuous evaluation, and the foundational reliability of the AI systems themselves, this chapter provides a stable framework for SRE teams to navigate this new era and continue to deliver highly reliable services.
-->

AI 的景观变化迅速。通过注重人类增强的持久原则，衡量自主性，持续评价，以及 AI 系统本身的基础可靠性，本章为 SRE 团队导航这个新时代并继续提供高度可靠的服务提供了一个稳定的框架。

<!-- English original
## Notes
-->

## 注释

<!-- English original
<a id="ref-id2853"></a>
<sup>[1](#ref-id2853-marker)</sup> Note that this implies additional work is required in the case of destructive migrations.
-->

<a id="ref-id2853"></a>
<sup>[1](#ref-id2853-marker)</sup> 注意这意味着在破坏性迁移的情况下需要额外工作。

<!-- English original
<a id="ref-id2867"></a>
<sup>[2](#ref-id2867-marker)</sup> If the confidence is below a certain threshold, it’s best to not present the mitigation at all to the on-caller.
-->

<a id="ref-id2867"></a>
<sup>[2](#ref-id2867-marker)</sup> 如果信心低于某一阈值，最好不要向待命者提出缓解措施。

<!-- English original
---

[← Previous](20-How-SRE-Supports-AI.md) · [Contents](00-00-Contents.md) · [Next →](22-SRE-in-Diverse-Environments.md)
-->
