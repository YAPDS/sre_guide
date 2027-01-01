{
  "title": "第 19 章　处于转折点的 SRE",
  "heading": "第 19 章　处于转折点的 SRE",
  "weight": 32,
  "translationKey": "sre-2e/19-sre-at-the-tipping-point",
  "original": false,
  "math": false,
  "previous": "19-00-part-vi-outlook",
  "following": "20-how-sre-supports-ai"
}

> **机器翻译**：本页机器翻译已经人工审校。 [参与人工审校](https://github.com/YAPDS/sre_guide/issues/32)

<!-- English original
# Chapter 19. SRE at the Tipping Point
-->


<!-- English original
<a id="ref-ch19"></a>
-->

<a id="ref-ch19"></a>

<!-- English original
It is now possible to instruct a machine to write code to do an arbitrary task using colloquial English. While not perfect, the output you get is generally usable, and we expect it will only get better.<sup><a id="ref-id2689-marker"></a>[1](#ref-id2689)</sup> This raises many questions.
-->

现在，我们可以用日常英语告诉机器要完成什么任务，让它编写相应的代码。生成的代码还有不足，但通常已经能用，我们预计质量还会提高。<sup><a id="ref-id2689-marker"></a>[1](#ref-id2689)</sup> 这引出了一系列问题。

<!-- English original
Given that AI is redefining much of how we understand and approach software development, how is what we currently do in SRE likely to change as a result? As the underlying dynamics of development change, what is likely to happen to how software is built, maintained, and operated? How will nonfunctional requirements such as reliability and security be handled, and in particular, what will happen to production-related work? Or, to put it another way, if the cost of generating semi-useful lines of code becomes marginal, what becomes costly?

> **Note**
>
> Throughout the rest of this chapter, we will use the term “AI dev” to mean AI-driven software development (via CLI tool or editor plug-in, in-stream, or otherwise). This is distinct from “AI SRE,” which we use to mean production engineering activities conducted with the aid of‚ and perhaps sometimes entirely by, AI.
-->

AI 正在改变人们理解和开展软件开发的方式，SRE 目前的工作会随之发生什么变化？开发方式变了，软件的构建、维护和运行方式会怎么变？可靠性和安全性等非功能性需求要如何满足？尤其是，生产运维会受到什么影响？换句话说，如果生成多少有些用处的代码几乎不再需要成本，什么又会变得昂贵？

> **说明**
>
> 本章后文把通过命令行工具、编辑器插件、嵌入开发流程或其他方式开展的 AI 驱动软件开发称为「AI 辅助开发」（AI dev）。「AI 辅助 SRE」（AI SRE）指借助 AI 开展生产工程工作，其中部分工作也可能完全由 AI 完成。

<!-- English original
<a id="sec-1"></a>
-->

<a id="sec-1"></a>

<!-- English original
## The Software Development Lifecycle
-->

## 软件开发生命周期

<!-- English original
Software, at scale, goes <a id="ref-sdlc"></a>through a lifecycle as it is developed and deployed. While the precise details vary between organizations and projects, most software engineers are familiar with a prototypical model that divides software development into distinct phases, roughly along the following lines (as shown in [Figure 19-1](#ref-ch19_fig01)): *Plan* → *Analyze* → *Design* → *Build* → *Test* → *Deploy* → *Maintain*. This is a staged, or phased, model of the software development lifecycle; there are also SDLC models that are not linear, and of course, in practice, phases tend to overlap.
-->

大规模软件的开发和部署有自己的生命周期。<a id="ref-sdlc"></a> 不同组织和项目的做法各异，但多数软件工程师都熟悉这样一种典型模型。它把软件开发划分为若干阶段（见[图 19-1](#ref-ch19_fig01)），大致依次为*规划*、*分析*、*设计*、*构建*、*测试*、*部署*和*维护*。这是一种分阶段的软件开发生命周期（SDLC）模型。也有非线性的 SDLC 模型，实际工作中的各个阶段也经常重叠。

<!-- English original
<a id="ref-ch19_fig01"></a>
![Diagram illustrating a simple linear software development lifecycle with stages: Plan, Analyze, Design, Build, Test, Deploy, Maintain.](assets/sre2_1901.png)
-->

<a id="ref-ch19_fig01"></a>
![简单的线性软件开发生命周期，依次包括规划、分析、设计、构建、测试、部署和维护。](assets/sre2_1901.png)

<!-- English original
**Figure 19-1. A simple linear software development lifecycle**

> **Note**
>
> Although it wasn’t present at the very birth of computing, the concept of a lifecycle model for software construction dates back about 60 years. A defining moment in its development was the famous 1968 NATO conference on software engineering, where the term “software crisis” was first used.<sup><a id="ref-id2691-marker"></a>[2](#ref-id2691)</sup> Simple but reasonable first-take models started to appear after that, probably the best known of them being [Royce’s waterfall model](https://oreil.ly/xA0Q5) (1970).<sup><a id="ref-id2692-marker"></a>[3](#ref-id2692)</sup> A succession of other models emerged over the following decades, including the [spiral model](https://oreil.ly/sqfSe), [Lean software development](https://oreil.ly/I81Dl), [continuous delivery](https://oreil.ly/xVogC), and many others.
-->

**图 19-1　简单的线性软件开发生命周期**

> **说明**
>
> 软件开发生命周期模型的概念已有约 60 年历史。1968 年北约软件工程会议是其发展过程中的一个重要节点，「软件危机」一词首次在这次会议上使用。<sup><a id="ref-id2691-marker"></a>[2](#ref-id2691)</sup> 此后，逐渐出现了一些简单而合理的早期模型，其中最著名的可能是 1970 年的[罗伊斯瀑布模型](https://oreil.ly/xA0Q5)。<sup><a id="ref-id2692-marker"></a>[3](#ref-id2692)</sup> 接下来的几十年里，陆续出现了[螺旋模型](https://oreil.ly/sqfSe)、[精益软件开发](https://oreil.ly/I81Dl)、[持续交付](https://oreil.ly/xVogC)等方法。

<!-- English original
A model discards some aspects of the world in order to represent a complex thing as a simpler thing that is easier to reason about, allowing us to make and test predictions about the world. Ultimately, the job of an SDLC model is to discard some details about how software gets done in order to give us ways to structure our work. It helps us partition and manage the complexity of a very complex task.
-->

模型会省去现实中的一些细节，用更简单的方式表示复杂事物，方便我们推理、预测和验证。SDLC 模型也是如此。它略去软件开发的部分细节，帮助我们组织工作，把复杂任务拆开管理。

<!-- English original
Two simple but powerful ideas to take from the SDLC are:

- Work is approximately *serialized*. There are certain stages that should be done before other stages, separating concerns—i.e., you shouldn’t need to worry about testing while you’re building, or about deployment while you’re designing.
- There will be *loops*. That is, you might go back to certain earlier stages and cycle through them again. This is particularly relevant to the maintenance phase.
-->

SDLC 模型提供了两个简单却实用的思路。

- 工作大体上*按顺序进行*。某些阶段应先于其他阶段，各阶段各有重点。例如，构建时可以暂不考虑测试，设计时可以暂不考虑部署。
- 工作会*反复迭代*。有时需要回到较早的阶段，再走一遍流程。维护阶段尤其常见。

<!-- English original
Together, these two ideas—though somewhat in tension—describe a good deal of the activity we do in software engineering: figuring out what to do and then how to do<a id="ref-id2693"></a> it, doing it, then going back to the beginning again.
-->

这两个思路有时会相互牵制，却概括了软件工程中的许多工作。我们先弄清要做什么、怎么做<a id="ref-id2693"></a>，然后付诸实施，接着再回到起点。

<!-- English original
<a id="sec-2"></a>
-->

<a id="sec-2"></a>

<!-- English original
### The SDLC and Non-Functional Requirements
-->

### 软件开发生命周期与非功能性需求

<!-- English original
Performance, quality, reliability, security, testability, and so on are all important *nonfunctional requirements* of software, <a id="ref-id2694"></a><a id="ref-id2695"></a><a id="ref-id2696"></a>whose properties can be destroyed by changing a single line of code. As a result, those attributes cannot be ensured within the scope of just one phase; the work must take place across many phases.
-->

性能、质量、可靠性、安全性和可测试性等都是软件的重要*非功能性需求*。<a id="ref-id2694"></a><a id="ref-id2695"></a><a id="ref-id2696"></a> 改动一行代码就可能破坏这些属性。因此，要满足这些需求，需要在多个阶段持续投入。

<!-- English original
Deciding how reliable something should be is a question of requirements gathering and resource optimization. As with functional requirements, these decisions are made during the Plan, Analyze, and Design stages. Ideally, SRE becomes involved during the Design phase (see [Chapter 7](07-SRE-Engagement-Models.md#ref-ch07)), if not earlier.
-->

确定系统应达到怎样的可靠性，需要收集需求并优化资源配置。功能需求也是如此。团队应在规划、分析和设计阶段做这些决定。理想情况下，SRE 团队最晚应在设计阶段介入（见[第 7 章](07-sre-engagement-models.md#ref-ch07)）。

<!-- English original
Building a system capable of meeting those reliability targets requires work across the Design, Test, and Deploy phases—phases less central to pure functional concerns. SRE is often heavily involved in testing, and it is inherently and deeply engaged in deployment and maintenance.
-->

要让系统达到这些可靠性目标，就需要在设计、测试和部署阶段开展相应工作。单从实现功能的角度看，这些阶段的工作相对没那么核心。SRE 团队通常会深入参与测试，部署和维护更是其日常职责的重要部分。

<!-- English original
<a id="sec-3"></a>
-->

<a id="sec-3"></a>

<!-- English original
### The SDLC Under Tension and Transition
-->

### 压力与转型下的软件开发生命周期

<!-- English original
It appears that <a id="ref-id2697"></a>the cost of emitting moderately specification-compliant lines of code is being driven steadily closer to zero, and the speed of emitting those lines is also rising rapidly. What are the implications of these trends?
-->

目前看来，生成基本符合规格的代码，其成本正在稳步趋近于零，速度也在迅速提升。<a id="ref-id2697"></a> 这些趋势意味着什么？

<!-- English original
The SDLC phases can help us think about a world in which lines of code are produced much more quickly and cheaply (with, so far, mixed effects on quality). The phases themselves haven’t changed: the same requirements still need to be met. But the time spent in each phase has shrunk, in some cases dramatically. As a result, the overall process creates much more output.
-->

当代码生成得更快、成本更低，而质量的变化有好有坏时，SDLC 的阶段划分有助于我们理解这种局面。各阶段仍然存在，原有的需求也都要满足。变化在于各阶段花费的时间缩短了，有时缩短得相当明显。整个流程因而能交付更多成果。

<!-- English original
The increased speed and volume of software delivery are causing great excitement. However, we also discover a paradoxical effect: before AI dev, the work happening in each phase provided more time for incremental adjustment. A build phase lasting two weeks allowed you to make refinements while you were building, but a build phase of two hours doesn’t.
-->

软件交付得更快、产出更多，这让人很兴奋。不过，这里有个看似反常的现象。AI 辅助开发普及之前，各阶段耗时较长，团队有更多时间边做边调整。构建需要两周时，可以在构建过程中逐步完善。构建只需两小时，留给调整的时间就少得多。

<!-- English original
Getting software in front of customers still helps answer many questions about what actually works, and now this can be done faster than ever before. But this helps primarily with the *functional* requirements, not the nonfunctional ones. The code being produced is currently about as reliable as it ever was—in fact, at the time of writing, there’s some [evidence that AI-generated code is less reliable](https://oreil.ly/uC2d-)—so the historical dynamics around defects ending up in production haven’t changed. In other words, if we don’t make additional changes to the way we work, reliability won’t improve. Things will likely still break, and we’ll still need to fix them.
-->

把软件交到客户手里，仍有助于弄清哪些做法真正有效，如今这一步可以比以往更快。但它主要帮助我们验证*功能需求*，对非功能性需求的帮助较小。目前生成的代码与以往相比，可靠性大体相当。写作时甚至有一些[证据表明 AI 生成的代码可靠性较低](https://oreil.ly/uC2d-)。因此，缺陷进入生产环境的基本规律并未改变。如果工作方式也不变，可靠性就不会自行提高。系统很可能仍会出故障，团队仍需要修复。

<!-- English original
Will this continue forever? We can assume that the software emitted by AI will <a id="ref-ai_stwdev"></a>remain imperfect—the code will not encompass all possible features, cover all possible failure scenarios, or implement all security requirements without error. Certainly, superhuman AI coding performance may become available—but programs that execute successfully and produce the desired output aren’t necessarily secure or reliable, and the training corpus probably contains many more examples of software that functions correctly than of software that both functions correctly and is highly reliable in production.
-->

这种情况会一直持续下去吗？可以预期，AI 生成的软件仍会有缺陷。<a id="ref-ai_stwdev"></a> 代码很难涵盖所有可能的功能和故障场景，也很难毫无差错地实现所有安全要求。AI 的编程能力未来或许会超过人类，但程序能成功运行并输出预期结果，依然无法保证它的安全性和可靠性。训练语料中，功能正确的代码示例很可能远多于功能正确且在生产环境中高度可靠的示例。

<!-- English original
<a id="sec-4"></a>
-->

<a id="sec-4"></a>

<!-- English original
### The Social SDLC
-->

### 软件开发生命周期中的社会因素

<!-- English original
The SDLC is as much about<a id="ref-id2698"></a> social interaction and consensus building as it is about effective software delivery, describing communication paths between teams. This is explicit in the earliest stages—for example, the planning and analysis phases are mainly about understanding a business process, problem, or job to be done on behalf of a user, and almost always involve talking to someone. However, even the phases of the SDLC that involve a lot of mechanical support, such as testing, have a social component.
-->

SDLC 既关乎高效交付软件，也关乎人与人之间的协作和共识。<a id="ref-id2698"></a> 它体现了团队之间如何沟通。这一点在早期阶段尤为明显。规划和分析通常需要理解某项业务流程、某个问题，或用户希望完成的任务，几乎总要与人交流。即使是测试等高度依赖工具的阶段，也有人与人协作的一面。

<!-- English original
[Conway’s law](https://oreil.ly/7SVgy) states <a id="ref-id2699"></a>that communication between humans influences the structure of software. AI dev changes this. Communication no longer *has* to flow between teams or individuals to take software through the entire lifecycle: it is now possible for a single human, with the aid of a single agent, to take a specification all the way to production.
-->

[Conway 定律](https://oreil.ly/7SVgy)指出，人与人之间的沟通方式会影响软件结构。<a id="ref-id2699"></a> AI 辅助开发改变了这一过程。现在，一个人借助一个智能体，就有可能从规格说明出发，把软件一路做到上线。让软件走完生命周期，已经可以不依赖团队或个人之间逐环节传递信息。

<!-- English original
Although we try to establish an objective framework for definitions of concepts such as security and reliability, nonfunctional work also has a strong social component, relying on how people perceive them and the trade-offs they’re willing to make. Many experienced SREs have sat in a post-incident review meeting discussing whether to prioritize paid over unpaid traffic, and there is no single objectively correct answer to such a question—it’s often a matter of reaching consensus among the people in the room.
-->

我们会尝试用客观的框架界定安全性和可靠性等概念，但非功能性工作依然很依赖人与人之间的判断和协商。人们怎样理解这些要求、愿意接受哪些权衡，都会影响决策。许多有经验的站点可靠性工程师都曾在事后复盘会上讨论过，是否应优先保障付费用户的流量。这个问题往往没有唯一的客观答案，需要与会者达成共识。

<!-- English original
Adding AI to this situation *could* change it considerably. For example, in the scenario just described, AI could recommend a prioritization strategy that is itself subject to human approval; the entire prioritization process could be delegated to it (perhaps opaquely, perhaps not); or it could redesign the entire system so that prioritization never has to be done. Where social consensus previously shaped conventions that played out across the SDLC, AI-assisted software engineering will likely change this, including in production work. More of our work is based on conventions and rules of thumb than we often realize, and we should be prepared for AI-assisted software development to expose established ways of working to more rigorous scrutiny than they’ve ever received before.
-->

在这种场景里，引入 AI *可能*带来很大的变化。以上面的例子来说，AI 可以建议一种流量优先级策略，再由人审批。团队也可以把整个优先级决策交给 AI，其中的决策过程可能透明，也可能不透明。AI 甚至可以重新设计整个系统，从而无需再给流量排优先级。

过去，团队达成的共识会形成贯穿整个 SDLC 的惯例。AI 辅助软件工程很可能改变这一点，生产运维也会受到影响。我们的工作比自己意识到的更依赖惯例和经验法则。我们应该做好准备，AI 辅助开发可能会让这些既有做法受到前所未有的严格检验。

<!-- English original
<a id="sec-5"></a>
-->

<a id="sec-5"></a>

<!-- English original
## Production Work in the Era of AI Dev
-->

## AI 辅助开发时代的生产运维工作

<!-- English original
SRE is particularly <a id="ref-id2700"></a><a id="ref-id2701"></a>interested in the transition from testing to deployment. We expect the pre-deployment SDLC phases to become increasingly compressed as AI dev makes it easier to commingle activities that were previously separate. For example, it has long been considered good practice to run unit tests directly after writing new code, and many practitioners swore by test-driven development (TDD), while more comprehensive testing was left until later. However, running previously expensive, resource-hungry full-system tests essentially continuously is becoming close to best practice for managing AI systems. Automated evaluation is critical to many processes working at this speed, since humans no longer have the capacity to directly supervise them. In this world, building and testing converge.
-->

SRE 团队特别关注从测试到部署的过渡。<a id="ref-id2700"></a><a id="ref-id2701"></a> AI 辅助开发让原本分开的活动更容易结合起来，因此我们预计，部署前各阶段耗费的时间会进一步缩短。例如，写完新代码就运行单元测试，长期以来都是公认的好做法。许多从业者也很推崇测试驱动开发（TDD），而更全面的测试通常留到后面的阶段。

过去，全系统测试既昂贵又消耗资源。如今，在管理 AI 系统时，近乎持续地运行全系统测试正逐渐成为最佳实践。许多流程要跟得上这样的速度，就离不开自动评估，因为人已经无法直接监督每一步。构建和测试由此逐渐融合。

<!-- English original
Other SDLC phases are likely to converge as well. For example, knowledge gained during building can and should<sup><a id="ref-id2702-marker"></a>[4](#ref-id2702)</sup> influence how both humans and agents design software, rather than design influencing building unidirectionally. Agentic software objects as currently constructed are challenged by the need to strongly separate things, so it seems the direction is toward mixing them up. But the hard boundary imposed by deployment, and the consequences of getting it wrong, are unchanged, even if it’s possible to produce lines of code at an accelerated rate. Organizations still need to deliver a quality user experience, are still exposed to different potential risks, may have certain legal or commercial obligations, want to make money from their software, and so on. The post-deployment world doesn’t really care whether you are AI-ing or not.
-->

SDLC 的其他阶段也可能逐渐融合。例如，构建时得到的经验可以、也应该<sup><a id="ref-id2702-marker"></a>[4](#ref-id2702)</sup>反馈到设计中，供人和智能体在设计软件时使用，让设计和构建相互影响。按目前的做法构建的软件智能体很难遵循严格的阶段划分，因此这些活动似乎会越来越多地交织在一起。

不过，部署这道明确的界线依然存在。代码生成得再快，部署出错的后果也没有改变。组织仍需提供良好的用户体验、应对各种潜在风险、履行可能适用的法律或商业义务，并通过软件获得收入。部署之后，这些要求同样适用于用 AI 开发的软件。

<!-- English original
So if the way we approach production remains unchanged, what does change? Here are our best guesses as to what is likely to happen in this nondeterministic future.
-->

如果生产环境的基本要求依然如此，哪些方面会发生变化？面对充满不确定性的未来，以下是我们目前能作出的判断。

<!-- English original
<a id="sec-6"></a>
-->

<a id="sec-6"></a>

<!-- English original
### Rate of Change
-->

### 变更速率

<!-- English original
Under AI dev, we will reach<a id="ref-sdlc_ai_spdsd"></a><a id="ref-aidev_cdchng_prodprbms"></a> an important milestone: *the rate of code changes reaching production will very likely pass the point where human timescales allow for action.*
-->

随着 AI 辅助开发普及，<a id="ref-sdlc_ai_spdsd"></a><a id="ref-aidev_cdchng_prodprbms"></a>我们很可能跨过一个重要临界点。*代码变更进入生产环境的速度，将超过人能及时采取行动的速度。*

<!-- English original
Tactically, this acceleration makes traditional cherry-picking increasingly difficult as a means of resolving production problems. This technique assumes that the development trunk is stable enough to select a subset of changes from which to build a custom binary. However, the trunk may be moving too fast to be considered stable, making this impractical. Rolling forward may become the primary method for changing production, with rollbacks less feasible, whether they are executed by humans or machines—the inverse of traditional SRE preference.
-->

在实际操作中，交付加速会使传统的挑拣提交（cherry-pick）更难用来解决生产问题。这种做法要求开发主干足够稳定，团队才能挑出部分变更，构建一个专门的二进制文件。如果主干变化太快，难以找到足够稳定的版本，这种方法就不太可行了。继续部署修复变更的前向滚动策略，可能成为生产环境中的主要变更方式。无论由人执行还是由机器执行，回滚都可能更难实施。这会改变 SRE 过去优先考虑回滚的做法。

<!-- English original
Critically, if *nothing else changes* but you speed up delivery by 10×, with high probability, you’ll get 10× the incidents, 10× the weird interactions between subsystems, 10× the resource depletion, etc.<sup><a id="ref-id2703-marker"></a>[5](#ref-id2703)</sup> Expect to see more problems more rapidly —and if automation is developed to handle the easy cases, SREs will likely see the complex, difficult cases at approximately the rate they saw the easy ones in the past. (And how will you learn to handle the hard problems without having practiced on easy ones first?)
-->

关键在于，如果*其他条件都不变*，只是把交付速度提高到原来的 10 倍，那么事件数、子系统之间的异常交互和资源耗尽的情况，很可能也会增至原来的 10 倍。<sup><a id="ref-id2703-marker"></a>[5](#ref-id2703)</sup> 问题会更多，也会更快出现。如果用自动化处理简单问题，站点可靠性工程师遇到棘手问题的频率，可能会接近过去遇到简单问题的频率。少了处理简单问题的练习，我们又该怎样学会应付难题？

<!-- English original
Of course, AI can help on the preventative side as well. Projects that proactively mine system topologies, source code, post-incident reports, and so on for ideas and practical approaches that can be applied across the board will likely become more common—perhaps in combination with approaches discussed elsewhere in this book, such as STPA. Similarly, we can leverage the stabilizing effects of AI by supplementing human review with test frameworks, eval frameworks, LLM cross-judging, and direct user feedback to<a id="ref-id2704"></a><a id="ref-id2705"></a> help manage risk.
-->

AI 也能帮助预防问题。未来可能会有更多项目主动分析系统拓扑、源代码和事后复盘报告，从中提炼可广泛采用的思路和办法，也可能结合本书其他章节介绍的系统理论过程分析（STPA）等方法。团队还可以在人工审查之外使用测试框架和评估框架，让大语言模型（LLM）互相评判输出，并收集用户的直接反馈。<a id="ref-id2704"></a><a id="ref-id2705"></a> 这些做法有助于利用 AI 提升稳定性、管理风险。

<!-- English original
<a id="sec-7"></a>
-->

<a id="sec-7"></a>

<!-- English original
### Strategic Incoherence and Technical Debt
-->

### 战略不一致与技术债务

<!-- English original
Software behavior emerges from the interaction of services and systems, the data they consume, and user behavior. With more software, we’ll likely see more of those emergent effects, and most testing approaches are poorly equipped to detect them. A key characteristic of today’s AI dev<a id="ref-id2706"></a><a id="ref-id2707"></a><a id="ref-id2708"></a> output is a thing we call *strategic incoherence*: the systems are capable of performing quite sophisticated low-context tasks, but as their feature sets are extended again and again, their overall coherence tends to degrade. One common manifestation is that particular implementations get reproduced in slightly different ways throughout the codebase (violating the [Don’t Repeat Yourself principle](https://oreil.ly/KpRhf)), but this can occur on a subsystem level as well as a class level. There’s also a potential negative feedback loop here: as duplication increases, system complexity may grow to overload the context window, and AI dev is unable to make meaningful progress under these conditions. In this way, AI dev systems can become tireless generators of technical debt—and technical debt often incurs [an interest payment in production](https://oreil.ly/JeWqE).
-->

软件的实际行为来自服务、系统、它们使用的数据和用户行为之间的相互作用。软件越多，这类由相互作用产生的现象就可能越多，而多数测试方法很难发现它们。

如今 AI 辅助开发生成的软件有一个显著特点，<a id="ref-id2706"></a><a id="ref-id2707"></a><a id="ref-id2708"></a>我们称之为*战略不一致*。系统能完成相当复杂、却只需要少量上下文的任务，但随着功能一再扩充，系统的整体一致性往往会下降。一个常见表现是，同一种实现以略有差异的形式出现在代码库的多个地方，违反了[避免重复原则（DRY）](https://oreil.ly/KpRhf)。这种重复可以出现在类的层面，也可以出现在子系统层面。

这还可能形成自我加剧的恶性循环。重复越多，系统就越复杂，理解系统所需的信息最终可能超出上下文窗口的容量。此时，AI 辅助开发很难再取得实质性进展。这样一来，AI 可以不断累积技术债务，而技术债务的[利息往往要在生产环境中偿还](https://oreil.ly/JeWqE)。

<!-- English original
Approaches like specification-driven development are a way to overcome purely local optimization and incremental delivery. It’s the same as in human-driven software engineering: documenting general design principles, system architecture, and so on helps both humans and AI systems stay aligned.
-->

规格驱动开发等方法有助于解决只顾局部优化、逐步交付时出现的整体一致性问题。这和以人为主导的软件工程一样。把通用设计原则、系统架构等记录下来，有助于人和 AI 遵循同一套要求。

<!-- English original
<a id="sec-8"></a>
-->

<a id="sec-8"></a>

<!-- English original
### Versioning
-->

### 版本管理

<!-- English original
Similarly, at *very* rapid change <a id="ref-id2709"></a><a id="ref-id2710"></a>application rates, versioning as a way of partitioning risk starts to break down. By the time you’ve chosen a particular version of things (APIs, binaries, on-the-wire protocols), what’s shipping already may have changed. There might have to be per-request, per-session, or per-user versioning. Answering questions like “What’s actually running?” becomes nontrivial. Production resolution techniques that relied on stable versioning are less relevant. It is possible to live in such a universe, but it is very demanding.
-->

同样，当变更以*极快*的速度生效时，<a id="ref-id2709"></a><a id="ref-id2710"></a>依靠版本管理隔离风险的办法也会逐渐失效。等你选定某个 API、二进制文件或通信协议的版本时，实际交付的版本可能已经变了。团队也许需要按请求、会话或用户分别管理版本。届时，连「实际运行的是哪个版本？」都不容易回答。依赖稳定版本来解决生产问题的方法也会变得不那么适用。这样的环境可以运行，只是运维难度很高。

<!-- English original
One approach is revisiting how large-scale production environments were handled in the past. We went from one machine being up or down—a kind of Boolean model—to a production environment composed of hundreds or thousands of machines, some of which are up and some down at any given moment. We might treat the idea of versioning similarly: we don’t need everything to be on one version, and in practice that’s rarely the case anyway, but we do need to control the circumstances under which transitions occur.
-->

一种思路是回顾我们过去如何管理大规模生产环境。最初，一台机器要么在运行，要么停机，近似于一个布尔模型。后来，生产环境由成百上千台机器组成，任何时刻都有一些机器在运行，另一些则处于停机状态。版本管理也可以用类似的思路。在实践中，各部分本来就很少同时运行同一个版本。我们需要控制的是每次版本切换的条件。

<!-- English original
<a id="sec-9"></a>
-->

<a id="sec-9"></a>

<!-- English original
### Staging and Test Environments
-->

### 预发布环境与测试环境

<!-- English original
Staging environments <a id="ref-id2711"></a><a id="ref-id2712"></a>may also struggle to produce behavior usefully representative of production. If production scales substantially in size as well as in the rate and volume of changes (common as the total amount of deployed software increases), setting up and maintaining these environments could become infeasible.
-->

预发布环境<a id="ref-id2711"></a><a id="ref-id2712"></a>也可能难以复现足以用于验证的生产行为。生产环境的规模、变更频率和变更数量如果都显著增长，预发布环境的搭建和维护就可能变得不可行。随着已部署软件越来越多，这种情况会更常见。

<!-- English original
<a id="sec-10"></a>
-->

<a id="sec-10"></a>

<!-- English original
### Production Debugging
-->

### 生产环境调试

<!-- English original
Production debugging is <a id="ref-id2713"></a><a id="ref-id2714"></a>widely understood as the province of SRE. If the pace of change continues to accelerate as it has been, incident resolution and information gathering will likely require extensive tooling support. Furthermore, as the amount of deployed software grows exponentially, we can no longer rely on humans having read and reviewed enough of the codebase to build the context needed for production debugging. Instead, we will need to build that context on the fly, using tools (potentially lossy or probabilistic ones) to infer what happened. We will also need to infer the expected behavior on the fly, and most likely roll forward to the right behavior while the system continues to change underneath us.
-->

生产环境调试<a id="ref-id2713"></a><a id="ref-id2714"></a>通常属于 SRE 的职责。如果变更继续加速，收集信息和解决事件很可能需要大量工具支持。随着已部署软件的规模呈指数级增长，我们也无法继续依靠工程师预先阅读和审查足够多的代码，来积累调试所需的背景知识。

我们需要在排查时借助工具临时建立上下文，推断究竟发生了什么。这些工具可能遗漏信息，或者只能给出概率性的判断。我们还需要现场推断系统本应如何运行，并在系统仍不断变化的情况下，通过前向滚动修复把它调整到预期状态。

<!-- English original
If the rate of deployment continues to scale indefinitely, it will eventually become too problematic to do this manually at all. However, current tools are not designed to handle that scale either. This might ultimately motivate the construction of a large number of separate production environments, which are automatically deleted and replaced as they fail when automatic recovery attempts are exhausted.
-->

如果部署频率持续攀升，人工调试最终会变得难以为继，而现有工具也并非为那样的规模设计。这样一来，团队可能会建立大量彼此独立的生产环境。某个环境发生故障，且自动恢复手段全部用尽后，就由系统自动删除并替换它。

<!-- English original
Socially and emotionally speaking, there is likely to be some negative impact on SREs, who derive part of their professional identity from being able to figure things out on their own in high-pressure situations. That said, tool-supported investigations may still inspire the same feelings.
-->

这种变化可能影响工程师的职业认同和工作感受。站点可靠性工程师往往会因为能在高压下独立弄清问题而获得职业成就感。借助工具做出调查结论，有时也能带来同样的感受。

<!-- English original
<a id="sec-11"></a>
-->

<a id="sec-11"></a>

<!-- English original
### Incidents
-->

### 事件

<!-- English original
Until full artificial general <a id="ref-id2715"></a><a id="ref-id2716"></a>intelligence (AGI) is available, we expect that humans will remain necessary to both prevent and respond to software failures. The primary reason is that software failures are inherently unpredictable, and current token-prediction AI techniques do not work well on out-of-sample cases. The [unknown unknown category of incidents](https://oreil.ly/DcwDk) will continue to exist in any system where either the software or its inputs are changing, and that’s doubly true when both are.
-->

在真正的通用人工智能（AGI）出现之前，<a id="ref-id2715"></a><a id="ref-id2716"></a>我们预计预防和应对软件故障都仍需要人参与。原因在于，软件故障本来就难以预测，而目前靠预测词元的 AI 技术不善于处理训练样本之外的情况。只要软件或输入仍在变化，就会继续出现[事先连风险本身都意识不到的事件](https://oreil.ly/DcwDk)。软件和输入都在变化时，这一点尤其明显。

<!-- English original
Current-generation LLMs have a nonzero probability of hallucinating, especially in complex situations, and public-facing outages often demand a certain degree of human accountability and explainability regardless of the capabilities of automated systems.
-->

当前的大语言模型有时会产生幻觉，复杂情形下尤其如此。无论自动化系统有多强，面向公众的服务一旦中断，通常仍需要有人承担责任，并对故障作出可以理解的解释。

<!-- English original
Incidents themselves are likely to take longer to resolve as well, since greater system complexity can result in longer and more complex causal chains. The old jokes about [production outages being murder mysteries](https://oreil.ly/Efoki) imply that we are heading more toward the world of multiple suspects being involved than lone wolves. Systems that track production changes are therefore likely to become even more important.
-->

解决事件本身也可能更耗时。系统越复杂，因果链就可能越长、牵涉的因素越多。人们过去常拿[生产服务中断比作谋杀悬案](https://oreil.ly/Efoki)。如今，一个案件往往越来越像同时涉及多名嫌疑人的情形。有鉴于此，能够追踪生产变更的系统很可能更加重要。

<!-- English original
Another potential outcome is that incident response tools become so effective at resolving problems quickly that prevention efforts become underresourced. It’s also possible that if responding to failures becomes cheap enough, organizations may start to place less value on systemic prevention, which is relatively more difficult.
-->

还有一种可能。事件响应工具变得足够高效，能很快解决问题，组织反而可能减少对预防工作的投入。如果响应故障的成本降得足够低，一些组织对难度更高的系统性预防也可能不再那么重视。

<!-- English original
<a id="sec-12"></a>
-->

<a id="sec-12"></a>

<!-- English original
### Skill Erosion
-->

### 技能退化

<!-- English original
Unexercised skills naturally lose <a id="ref-id2717"></a><a id="ref-id2718"></a>fluency and relevance over time: we practice the Wheel of Misfortune (see [Chapter 5](05-SRE-Hiring-Training-and-Career-Management.md#ref-ch05)) for a reason. New debugging tools and more complex scenarios won’t change this.
-->

技能长期不用，熟练度就会下降，也越来越难适应实际工作。<a id="ref-id2717"></a><a id="ref-id2718"></a> 这正是我们开展「不幸之轮」（Wheel of Misfortune）演练的原因（见[第 5 章](05-sre-hiring-training-and-career-management.md#ref-ch05)）。新调试工具和更复杂的场景都不会改变这一规律。

<!-- English original
Similarly, we may struggle with the difficulties inherent in relying on a machine whose suggestions are right only some proportion of the time. It’s definitely easier to just press that button—but sometimes as a result, things fail catastrophically. This risk is amplified because SREs tend to deal with rare and exceptional events at the tail end of the probability distribution. Tools that provide useful answers only for common or moderately uncommon events are not necessarily that useful for those of us who have to deal regularly with highly unusual events.
-->

同样，依赖一台只能在部分情况下给出正确建议的机器，本身也会带来困难。按一下按钮确实省事，但偶尔也可能引发灾难性故障。站点可靠性工程师往往要处理概率分布尾部的罕见事件，这进一步放大了风险。如果某种工具只在常见或偶尔发生的事件中能给出有用答案，它对经常处理极罕见事件的工程师就未必有多大帮助。

<!-- English original
<a id="ref-ch19_observability_and_monitoring"></a>
-->

<a id="ref-ch19_observability_and_monitoring"></a>

<!-- English original
<a id="sec-13"></a>
-->

<a id="sec-13"></a>

<!-- English original
### Observability and Monitoring
-->

### 可观测性与监控

<!-- English original
A bright spot is<a id="ref-id2719"></a><a id="ref-id2720"></a> that the cost of introducing high-quality observability is likely to drop substantially. It’s already easier than ever to introduce new metrics in code and follow that through to collection, aggregation, display, and so on. However, we are likely to see two obvious downsides from this: first, a proliferation of metrics, aggregations, and dashboards; and second, duplication of those metrics, as AI dev systems are unlikely to consistently deduplicate metric generation at the source. Conversely, AI SRE is very likely to become the de facto observability layer on top of a set of ever-changing—possibly even dynamically generated—telemetry.
-->

一个好消息是，引入高质量可观测性的成本有望大幅下降。<a id="ref-id2719"></a><a id="ref-id2720"></a> 如今，在代码中添加新指标，并完成采集、聚合和展示等后续工作，已经比以往容易得多。不过，这也可能带来两个明显的问题。第一，指标、聚合结果和仪表板会大量增加。第二，AI 辅助开发系统不太可能始终在源头避免生成重复指标。与此同时，遥测数据会不断变化，甚至可能动态生成，而 AI 辅助 SRE 很可能成为这些数据之上的实际可观测性层。

<!-- English original
The observability of AI systems themselves remains a hugely complex problem. Although it may well get better, there is still considerable work to do before we can reliably understand what agentic systems did, how they did it, and why. The *why* is, unfortunately, critical to establish for production changes, and without that context, the search space for debugging increases dramatically.
-->

AI 系统自身的可观测性仍是一个非常复杂的问题。情况有望改善，但要可靠地弄清智能体系统做了什么、怎么做的、为什么这么做，还有许多工作。在生产环境中，追查变更*为什么发生*尤其重要。缺少这个背景，调试就得排查多得多的可能性。

<!-- English original
<a id="sec-14"></a>
-->

<a id="sec-14"></a>

<!-- English original
### Formal Methods
-->

### 形式化方法

<!-- English original
Another bright spot is that using formal methods<a id="ref-id2721"></a> to describe system behavior is becoming increasingly tractable and efficient. Systems that are constructed in this way can provide guarantees about certain aspects of their behavior, making them more reliable than systems that are not (although formal methods will still need to be complemented by comprehensive testing). We regard this as a very promising area and talk about it more in [Chapter 14](14-Testing.md#ref-ch14).
-->

另一个好消息是，用形式化方法<a id="ref-id2721"></a>描述系统行为，正在变得更易实施、更高效。用这种方法构建的系统可以对某些行为作出保证，从而提高可靠性。团队仍需用全面测试来补充形式化方法。我们认为这个方向很有前景，并在[第 14 章](14-testing.md#ref-ch14)中有更详细的讨论。

<!-- English original
<a id="sec-15"></a>
-->

<a id="sec-15"></a>

<!-- English original
### Leadership and the Interpretation of Value
-->

### 领导力与价值解读

<!-- English original
This harks back to <a id="ref-id2722"></a><a id="ref-id2723"></a>questions of the social construction of value. To be clear, we see nothing that indicates to us that the job of running production is going to become less important or less difficult. But we do anticipate that SREs are going to be equipped with many more tools to do their jobs. It might well become impossible to do the job without those tools. Furthermore, while innovation is necessary, it seems unlikely that all of those tools can be successfully agentic, at least in the short term.
-->

这又回到了<a id="ref-id2722"></a><a id="ref-id2723"></a>人们如何共同判断一项工作价值的问题。现有迹象表明，运行生产系统的工作依然重要，也依然困难。我们预计，站点可靠性工程师会拥有更多工具，将来甚至可能离不开这些工具。工具确实需要创新，但至少在短期内，要让所有工具都成功采用智能体方式，可能性不大。

<!-- English original
However, we are practitioners, and we naturally have a strong bias toward valuing that activity. It is possible that as the work mix changes, and agentic SRE takes on more of the post-deployment activity, what we do may also change. For example, we have [previously likened](https://oreil.ly/mBz-j) the role of the Google SRE to what the outside world calls a “staff engineer”: someone who is skilled with code but maintains a holistic view of the software and the teams that build and operate it. Perhaps the pre-deployment work of SREs will become even more important.
-->

作为亲自做生产运维的人，我们自然会格外看重这项工作。随着工作构成变化，由智能体参与的 SRE 系统可能接手更多部署后的工作，我们的职责也可能随之变化。我们曾经[把 Google 的 SRE 岗位比作](https://oreil.ly/mBz-j)业界所说的资深工程师（staff engineer）。这类工程师既擅长编写代码，也能从全局理解软件以及负责构建、运行它的团队。站点可靠性工程师在部署前的工作也许会变得更加重要。

<!-- English original
<a id="sec-16"></a>
-->

<a id="sec-16"></a>

<!-- English original
## Conclusion
-->

## 小结

<!-- English original
The way we make software is likely to continue to change, and the constraints that motivate how we do so are becoming less and less relevant. As a result, nonfunctional requirements in general, and specifically how SRE ends up fulfilling its traditional mission, are also likely to change.
-->

软件开发方式很可能会继续变化，过去决定我们采用何种开发方式的约束正在逐渐失去影响。相应地，团队满足非功能性需求的方式，尤其是 SRE 履行传统使命的方式，也很可能发生变化。

<!-- English original
In the absence of AGI and perfect pull requests, the constraints of the production domain are likely here to stay. It is meaningful to push something to production. Every time you do so is an opportunity for the world model envisioned by the change to fail, and at the time of writing, AI dev does not have a great world model itself. AI SRE tooling may help with some of that, but there will be more (and more complex) unknown unknowns as the size of the complexity space grows exponentially along with the size of the codebase. Incidents are likely to be the front lines of this conflict, and it seems likely that even excellent-quality agents will be unable to completely avoid creating difficult-to-resolve problems—even our best teams struggle with that today. At the moment, humans as the understanders-of-last-resort is the best approach we have, even if we move from comprehension at the moment of creation to comprehension at the moment of failure.
-->

在通用人工智能尚未实现、代码合并请求也仍难十全十美的情况下，生产环境的约束大概会一直存在。把软件部署到生产环境是一个关键动作。每次变更都可能暴露出它所依据的现实假设不成立，而截至写作时，AI 辅助开发工具对现实的理解本身也很有限。AI 辅助 SRE 工具可以提供一些帮助，但随着代码库扩大，可能的系统状态和交互组合会呈指数级增长，事先无法预见的问题也会更多、更复杂。

这些矛盾很可能首先体现在生产事件上。即便是能力很强的智能体，也很难保证不引入难以解决的问题，我们最优秀的团队今天也仍在努力应对这一点。目前，最可行的办法仍是由人最终弄清系统究竟发生了什么。过去，我们可能在创建系统时就理解了它，今后，有时要等系统发生故障才能追查清楚。

<!-- English original
Just as the SDLC is now ripe for reworking, SRE itself is at a tipping point. The assumptions underlying much of our work are being invalidated, and the way forward is not yet fully clear. But we believe that certain things are not going to change—the constraints of production, in particular—and in a sense, AI SRE is assistance for what has always been very demanding work. If as a result we all become more like staff engineers—i.e., individuals with a holistic approach to a system, people who know it both broadly and deeply—and are still professionals steeped in software, we might even welcome that change.
-->

软件开发生命周期到了需要重新审视的时候，SRE 也处在转折点。许多支撑现有工作的假设正在失效，未来的做法还有待明确。不过，我们相信生产环境的约束等基本条件会继续存在。从这个角度说，AI 辅助 SRE 是在帮我们完成一项历来就很有挑战的工作。如果这种变化让我们更接近资深工程师的角色，既能从全局看系统，也对系统有广泛而深入的理解，同时仍保持扎实的软件工程能力，那么我们或许会欢迎这样的变化。

<!-- English original
## Notes
-->

## 注释

<!-- English original
<a id="ref-id2689"></a>
<sup>[1](#ref-id2689-marker)</sup> Questions remain about how quickly the quality will improve, which domains it works well and poorly for, and the larger social and environmental effects that are likely to flow from all this; this chapter will not tackle them.
-->

<a id="ref-id2689"></a>
<sup>[1](#ref-id2689-marker)</sup> 质量能以多快的速度提高、在哪些领域表现好或不好，以及这些变化将给社会和环境带来什么更广泛的影响，都还有待观察，本章暂不展开。

<!-- English original
<a id="ref-id2691"></a>
<sup>[2](#ref-id2691-marker)</sup> See section 7.1.2 in the [conference notes](https://oreil.ly/5vgH6).
-->

<a id="ref-id2691"></a>
<sup>[2](#ref-id2691-marker)</sup> 参见[会议记录](https://oreil.ly/5vgH6)第 7.1.2 节。

<!-- English original
<a id="ref-id2692"></a>
<sup>[3](#ref-id2692-marker)</sup> Ironically, given its subsequent widespread adoption, Royce explicitly described the waterfall model as “risky and invit\[ing\] failure,” proposing several other features to mitigate the risks.
-->

<a id="ref-id2692"></a>
<sup>[3](#ref-id2692-marker)</sup> 颇具讽刺意味的是，瀑布模型后来广为采用，但罗伊斯曾明确指出，这一模型「风险高，容易导致失败」。他提出了多项改进措施来降低风险。

<!-- English original
<a id="ref-id2702"></a>
<sup>[4](#ref-id2702-marker)</sup> Royce argued this in the original [waterfall model paper](https://oreil.ly/mR1ch), for example.
-->

<a id="ref-id2702"></a>
<sup>[4](#ref-id2702-marker)</sup> 例如，罗伊斯在[关于瀑布模型的原始论文](https://oreil.ly/mR1ch)中就提出过这一观点。

<!-- English original
<a id="ref-id2703"></a>
<sup>[5](#ref-id2703-marker)</sup> The relationship might not be fully linear, but it seems unlikely that we’ll get lucky with it being sublinear.
-->

<a id="ref-id2703"></a>
<sup>[5](#ref-id2703-marker)</sup> 两者的关系或许并非严格线性，但也很难指望事件等问题的增长赶不上交付速度的增长。

<!-- English original
---

[← Previous](19-00-Part-VI-Outlook.md) · [Contents](00-00-Contents.md) · [Next →](20-How-SRE-Supports-AI.md)
-->
