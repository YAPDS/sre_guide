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

> **机器翻译**：本页为机器翻译初稿，部分内容已校订。 [参与人工审校](https://github.com/YAPDS/sre_guide/issues/32)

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

现在可以指示一台机器用口语英语来写代码来完成任意的任务。虽然不完美，但得到的输出一般是可用的，我们期望它只会得到更好的。 <sup><a id="ref-id2689-marker"></a>[1](#ref-id2689)</sup> 这引起了许多问题。

<!-- English original
Given that AI is redefining much of how we understand and approach software development, how is what we currently do in SRE likely to change as a result? As the underlying dynamics of development change, what is likely to happen to how software is built, maintained, and operated? How will nonfunctional requirements such as reliability and security be handled, and in particular, what will happen to production-related work? Or, to put it another way, if the cost of generating semi-useful lines of code becomes marginal, what becomes costly?

> **Note**
>
> Throughout the rest of this chapter, we will use the term “AI dev” to mean AI-driven software development (via CLI tool or editor plug-in, in-stream, or otherwise). This is distinct from “AI SRE,” which we use to mean production engineering activities conducted with the aid of‚ and perhaps sometimes entirely by, AI.
-->

鉴于 AI 正在重新定义我们如何理解和处理软件开发，我们目前 SRE 的工作如何可能因此发生变化？作为发展变化的基本动力，软件的建造、维护和运行可能发生什么？如何处理可靠性和安全性等非功能性要求，特别是生产相关工作将会发生什么？或者，换句话说，如果产生半实用的代码线的成本变得微不足道，那么成本会是什么？

> **注意**
>
> 本章其余部分，我们将使用“AI dev”一词，指 AI-驱动软件开发（通过 CLI 工具或编辑器插件、内流或其他方式）。这与“AISRE”不同，我们以前是指在____的协助下，有时甚至完全由____AI 进行的生产工程活动。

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

软件，在规模上，在开发和应用时，通过生命周期<a id="ref-sdlc"></a>。虽然各组织和项目之间的确切细节各不相同，但大多数软件工程师都熟悉一种将软件开发分为不同阶段的典型模式，大致如下（如[图 19-1](#ref-ch19_fig01)所示）：*计划* → *分析* → *设计* → *构建* → *测试* → *部署* → *维护*。这是一种分阶段或分阶段的软件开发生命周期模型；也有 SDLC 模型不是线性的，当然在实际操作中，阶段往往会重叠。

<!-- English original
<a id="ref-ch19_fig01"></a>
![Diagram illustrating a simple linear software development lifecycle with stages: Plan, Analyze, Design, Build, Test, Deploy, Maintain.](assets/sre2_1901.png)
-->

<a id="ref-ch19_fig01"></a>
![图表说明一个简单的线性软件开发生命周期，包括阶段：计划，分析，设计，构建，测试，部署，维护。](assets/sre2_1901.png)

<!-- English original
**Figure 19-1. A simple linear software development lifecycle**

> **Note**
>
> Although it wasn’t present at the very birth of computing, the concept of a lifecycle model for software construction dates back about 60 years. A defining moment in its development was the famous 1968 NATO conference on software engineering, where the term “software crisis” was first used.<sup><a id="ref-id2691-marker"></a>[2](#ref-id2691)</sup> Simple but reasonable first-take models started to appear after that, probably the best known of them being [Royce’s waterfall model](https://oreil.ly/xA0Q5) (1970).<sup><a id="ref-id2692-marker"></a>[3](#ref-id2692)</sup> A succession of other models emerged over the following decades, including the [spiral model](https://oreil.ly/sqfSe), [Lean software development](https://oreil.ly/I81Dl), [continuous delivery](https://oreil.ly/xVogC), and many others.
-->

**图 19-1. 简单的线性软件开发生命周期**

> **注意**
>
> 软件构建的生命周期模型概念可追溯到 60 年前。1968 年 NATO 年著名的软件工程会议是发展这一条决定性的时刻。，最初使用“软件危机”一词。<sup><a id="ref-id2691-marker"></a>[2](#ref-id2691)</sup> 之后开始出现简单但合理的先入为主的模式，很可能其中最知名的就是[罗伊斯的瀑布模型](https://oreil.ly/xA0Q5)（1970 年）。<sup><a id="ref-id2692-marker"></a>[3](#ref-id2692)</sup> 在随后的几十年中，出现了一系列其他模式。，包括[螺旋模型](https://oreil.ly/sqfSe)，[精益软件开发](https://oreil.ly/I81Dl)，[连续交付](https://oreil.ly/xVogC)，以及许多其他的。

<!-- English original
A model discards some aspects of the world in order to represent a complex thing as a simpler thing that is easier to reason about, allowing us to make and test predictions about the world. Ultimately, the job of an SDLC model is to discard some details about how software gets done in order to give us ways to structure our work. It helps us partition and manage the complexity of a very complex task.
-->

一个模型抛弃了世界的一些方面，以便代表一个复杂的东西，作为比较简单的事物，更容易解释，使我们能够对世界作出和测试预测。最终，一个 SDLC 模型的工作就是丢弃一些关于软件如何做的细节，以便给我们构建我们工作的方式。它帮助我们分治和管理一项非常复杂的任务的复杂性。

<!-- English original
Two simple but powerful ideas to take from the SDLC are:

- Work is approximately *serialized*. There are certain stages that should be done before other stages, separating concerns—i.e., you shouldn’t need to worry about testing while you’re building, or about deployment while you’re designing.
- There will be *loops*. That is, you might go back to certain earlier stages and cycle through them again. This is particularly relevant to the maintenance phase.
-->

有两个简单但强大的想法可以取自 SDLC：

- 工作大约*序列化*。有些阶段应该在其他阶段之前完成，分离关注点，即你不必担心在建房时进行测试，部署设计时，
- 会有*循环*。也就是说，你可能回到一些早期并再次循环。这与维修阶段特别相关。

<!-- English original
Together, these two ideas—though somewhat in tension—describe a good deal of the activity we do in software engineering: figuring out what to do and then how to do<a id="ref-id2693"></a> it, doing it, then going back to the beginning again.
-->

这两种想法——尽管有些紧张——一起描述了我们在软件工程中所从事的大量活动：找出应该做什么，然后如何做<a id="ref-id2693"></a>，再做，然后回到开始。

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

性能，质量，可靠性，安全性，可测试性等都是软件*需要的不起作用*的重要内容，<a id="ref-id2694"></a> <a id="ref-id2695"></a> <a id="ref-id2696"></a>其属性可以通过改变单行代码来销毁。因此，这些特性不能在仅仅一个阶段的范围内得到保证；这项工作必须在许多阶段进行。

<!-- English original
Deciding how reliable something should be is a question of requirements gathering and resource optimization. As with functional requirements, these decisions are made during the Plan, Analyze, and Design stages. Ideally, SRE becomes involved during the Design phase (see [Chapter 7](07-SRE-Engagement-Models.md#ref-ch07)), if not earlier.
-->

决定某样东西应该多么可靠，是一个需要收集和优化资源的问题。与职能要求一样，这些决定是在计划、分析和设计阶段作出的。理想的，SRE 在设计阶段（见[第 7 章](07-sre-engagement-models.md#ref-ch07)）参与，如果不是更早。

<!-- English original
Building a system capable of meeting those reliability targets requires work across the Design, Test, and Deploy phases—phases less central to pure functional concerns. SRE is often heavily involved in testing, and it is inherently and deeply engaged in deployment and maintenance.
-->

建立一个能够达到这些可靠性目标的系统需要在整个设计、测试和部署阶段的工作，而这些阶段对于纯粹的功能问题来说不那么重要。SRE 经常大量参与测试，它本质上和深度地参与部署和维护。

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

<a id="ref-id2697"></a> 排放符合中等规格的编码线的费用似乎正在稳步接近零，排放这些线路的速度也在迅速上升。这些趋势有何影响？

<!-- English original
The SDLC phases can help us think about a world in which lines of code are produced much more quickly and cheaply (with, so far, mixed effects on quality). The phases themselves haven’t changed: the same requirements still need to be met. But the time spent in each phase has shrunk, in some cases dramatically. As a result, the overall process creates much more output.
-->

SDLC 阶段可以帮助我们思考一个更加迅速和廉价地生产代码线（至今对质量的影响好坏参半）的世界。阶段本身没有改变：同样的要求仍需满足。但每个阶段所花费的时间都缩短了，在某些情况下，时间急剧缩短。因此，整个过程创造了更多的产出。

<!-- English original
The increased speed and volume of software delivery are causing great excitement. However, we also discover a paradoxical effect: before AI dev, the work happening in each phase provided more time for incremental adjustment. A build phase lasting two weeks allowed you to make refinements while you were building, but a build phase of two hours doesn’t.
-->

软件交付速度和数量的增加正在引起极大的兴奋。然而，我们也发现了一种矛盾的效果：在 AI dev 之前，每个阶段的工作都为渐进调整提供了更多的时间。建造工期持续两周，使得您可以在建造工期进行精细改造，但两小时的建造工期却不会。

<!-- English original
Getting software in front of customers still helps answer many questions about what actually works, and now this can be done faster than ever before. But this helps primarily with the *functional* requirements, not the nonfunctional ones. The code being produced is currently about as reliable as it ever was—in fact, at the time of writing, there’s some [evidence that AI-generated code is less reliable](https://oreil.ly/uC2d-)—so the historical dynamics around defects ending up in production haven’t changed. In other words, if we don’t make additional changes to the way we work, reliability won’t improve. Things will likely still break, and we’ll still need to fix them.
-->

在顾客面前获得软件仍然有助于回答很多关于实际可行的问题，现在可以比以往更快地做到这一点。但这主要帮助满足*功能*的要求，而不是不起作用的要求。正在制作的代码目前与以往一样可靠，事实上，在撰写本报告时，有一些[证明 AI-生成的代码不可靠](https://oreil.ly/uC2d-)，因此，最终在生产过程中出现的缺陷的历史动态没有改变。换句话说，如果我们不对我们的工作方式作出更多的改变，可靠性就不会改善。事情可能还会破裂，

<!-- English original
Will this continue forever? We can assume that the software emitted by AI will <a id="ref-ai_stwdev"></a>remain imperfect—the code will not encompass all possible features, cover all possible failure scenarios, or implement all security requirements without error. Certainly, superhuman AI coding performance may become available—but programs that execute successfully and produce the desired output aren’t necessarily secure or reliable, and the training corpus probably contains many more examples of software that functions correctly than of software that both functions correctly and is highly reliable in production.
-->

这事会永远继续下去吗？我们可以假定 AI 发布的软件<a id="ref-ai_stwdev"></a>仍然不完善——代码将不包含所有可能的特点，涵盖所有可能的故障情况，或执行所有安全要求而不出错。当然，超人 AI 编码性能可能可以使用，但成功执行和产生预期产出的程序不一定安全可靠，培训大纲中可能包含许多正确运行的软件实例，而不是同时正确运行和在生产中高度可靠的软件实例。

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

SDLC 与有效软件交付一样，"关于<a id="ref-id2698"></a>社会互动和建立共识，描述团队之间的沟通路径。这一点在最初阶段就已经明确了——例如，规划和分析阶段主要是了解一个业务流程、问题或代表用户完成的工作，而且几乎总是涉及与某人交谈。然而，即使是涉及很多机械支持的 SDLC 阶段，如测试，也都具有社会成分。

<!-- English original
[Conway’s law](https://oreil.ly/7SVgy) states <a id="ref-id2699"></a>that communication between humans influences the structure of software. AI dev changes this. Communication no longer *has* to flow between teams or individuals to take software through the entire lifecycle: it is now possible for a single human, with the aid of a single agent, to take a specification all the way to production.
-->

[康威的法律](https://oreil.ly/7SVgy)声明<a id="ref-id2699"></a>人类之间的交流影响软件的结构。AI dev 更改了这个。通信不再*已经*，在团队或个人之间流传，将软件带入整个生命周期：现在，在单一智能体的帮助下，一个人类可以一路带一个规格来生产。

<!-- English original
Although we try to establish an objective framework for definitions of concepts such as security and reliability, nonfunctional work also has a strong social component, relying on how people perceive them and the trade-offs they’re willing to make. Many experienced SREs have sat in a post-incident review meeting discussing whether to prioritize paid over unpaid traffic, and there is no single objectively correct answer to such a question—it’s often a matter of reaching consensus among the people in the room.
-->

尽管我们试图为诸如安全和可靠性等概念的定义建立一个客观的框架，但非功能性的工作也具有很强的社会成分，依赖于人们如何看待这些概念以及他们愿意做出的权衡。许多人 SRE 参加了事件后审查会，讨论是否将支付款项的交通量放在优先位置，而且对于这样一个问题没有单一的客观正确答案，这通常是在会议室里的人之间达成共识的问题。

<!-- English original
Adding AI to this situation *could* change it considerably. For example, in the scenario just described, AI could recommend a prioritization strategy that is itself subject to human approval; the entire prioritization process could be delegated to it (perhaps opaquely, perhaps not); or it could redesign the entire system so that prioritization never has to be done. Where social consensus previously shaped conventions that played out across the SDLC, AI-assisted software engineering will likely change this, including in production work. More of our work is based on conventions and rules of thumb than we often realize, and we should be prepared for AI-assisted software development to expose established ways of working to more rigorous scrutiny than they’ve ever received before.
-->

将 AI 添加到这种情况*能够*，大大改变了它。例如，在刚才描述的情景中，AI 可以建议一项优先次序战略，该战略本身须经人类批准；整个优先次序进程可以委托给它（也许不透明，也许不是）；或者可以重新设计整个系统，以便永远不必进行优先次序。社会共识在此前形成的各种公约中，在 SDLC、AI- 和软件工程之间发挥作用，就有可能改变这种情况，包括在生产工作中。更多工作基于惯例和拇指规则，我们应当做好准备，协助开发 AI- 软件，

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

SRE 特别<a id="ref-id2700"></a><a id="ref-id2701"></a>对从测试到部署的过渡感兴趣。我们期望前部署 SDLC 阶段会越来越压缩，因为 AI dev 使得以前分开的活动更容易混合。例如，长期以来一直被认为是在写新代码后直接运行单元测试的良好做法，许多从业者以测试驱动开发（TDD）发誓，而更全面的测试则留待后来。然而，在基本上持续进行以前昂贵、资源匮乏的全系统测试方面，正在接近于管理 AI 系统的最佳做法。自动化评价对于以这种速度进行的许多进程至关重要，因为人类不再有能力直接监督它们。在这个世界上，建筑和测试会汇合

<!-- English original
Other SDLC phases are likely to converge as well. For example, knowledge gained during building can and should<sup><a id="ref-id2702-marker"></a>[4](#ref-id2702)</sup> influence how both humans and agents design software, rather than design influencing building unidirectionally. Agentic software objects as currently constructed are challenged by the need to strongly separate things, so it seems the direction is toward mixing them up. But the hard boundary imposed by deployment, and the consequences of getting it wrong, are unchanged, even if it’s possible to produce lines of code at an accelerated rate. Organizations still need to deliver a quality user experience, are still exposed to different potential risks, may have certain legal or commercial obligations, want to make money from their software, and so on. The post-deployment world doesn’t really care whether you are AI-ing or not.
-->

其他 SDLC 阶段也有可能趋同。例如，在建筑过程中获得的知识可以并且应该<sup><a id="ref-id2702-marker"></a>[4](#ref-id2702)</sup>对人和智能体设计软件的影响，而不是对建筑单向的影响。智能体软件对象目前构造的功能被强烈分离的需要所挑战所以似乎方向是将它们混合起来但部署 施加的硬边界，以及错误的后果，并没有改变，即使有可能以加速的速度产生代码线。各组织仍然需要提供高质量的用户体验，仍然面临不同的潜在风险，可能承担某些法律或商业义务，希望从其软件中赚钱，等等。后部署世界并不真正关心你是否 AI- ing。

<!-- English original
So if the way we approach production remains unchanged, what does change? Here are our best guesses as to what is likely to happen in this nondeterministic future.
-->

如果我们的制作方式保持不变，那有什么变化？我们最能猜到的是，在这个非决定性的未来会发生什么。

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

AI dev 下，我们将达到<a id="ref-sdlc_ai_spdsd"></a> <a id="ref-aidev_cdchng_prodprbms"></a>一个重要的里程碑：*代码变化的速度达到生产很可能会超过人类时间尺度允许行动。*

<!-- English original
Tactically, this acceleration makes traditional cherry-picking increasingly difficult as a means of resolving production problems. This technique assumes that the development trunk is stable enough to select a subset of changes from which to build a custom binary. However, the trunk may be moving too fast to be considered stable, making this impractical. Rolling forward may become the primary method for changing production, with rollbacks less feasible, whether they are executed by humans or machines—the inverse of traditional SRE preference.
-->

从实际操作上讲，这种加速使传统的选樱作为解决生产问题的手段越来越困难。这种技术假设开发干线足够稳定，可以选择一个子集的改变，从中构建自定义二进制。然而，树干可能移动太快，不能被认为稳定，使得这种不切实际。向前滚动可能成为改变生产的主要方法，回滚 不太可行，无论它们是由人类还是机器执行的——传统 SRE 的反向偏好。

<!-- English original
Critically, if *nothing else changes* but you speed up delivery by 10×, with high probability, you’ll get 10× the incidents, 10× the weird interactions between subsystems, 10× the resource depletion, etc.<sup><a id="ref-id2703-marker"></a>[5](#ref-id2703)</sup> Expect to see more problems more rapidly —and if automation is developed to handle the easy cases, SREs will likely see the complex, difficult cases at approximately the rate they saw the easy ones in the past. (And how will you learn to handle the hard problems without having practiced on easy ones first?)
-->

关键，如果*其它都无变化*，但你加快交付在 10×，高概率，将引发 10 起事件，，10×子系统之间的怪异互动，10× 资源枯竭，等<sup><a id="ref-id2703-marker"></a>[5](#ref-id2703)</sup> 期望更快地看到更多的问题——如果开发自动化处理容易的案件，SRE 很可能看到这个建筑群，困难案件的速度大致与他们过去看到的容易案件的速度相同。（你如何学会处理困难问题而不首先练习容易的问题？ ）

<!-- English original
Of course, AI can help on the preventative side as well. Projects that proactively mine system topologies, source code, post-incident reports, and so on for ideas and practical approaches that can be applied across the board will likely become more common—perhaps in combination with approaches discussed elsewhere in this book, such as STPA. Similarly, we can leverage the stabilizing effects of AI by supplementing human review with test frameworks, eval frameworks, LLM cross-judging, and direct user feedback to<a id="ref-id2704"></a><a id="ref-id2705"></a> help manage risk.
-->

当然，AI 也可以在预防方面有所帮助。主动提出地雷系统地形、源代码、事故后报告等可以全面应用的想法和实用方法的项目，很可能变得更加普遍，也许与本书其他部分讨论的方法相结合，例如 STPA。同样，我们可以通过测试框架，eval 框架，大语言模型交叉判断，以及用户直接反馈<a id="ref-id2704"></a><a id="ref-id2705"></a>来补充人文审查，从而发挥 AI 的稳定效应，帮助管理风险。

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

软件行为产生于服务和系统的互动，它们消耗的数据，以及用户行为。使用更多的软件，我们可能会看到更多的这些突发效应，大多数测试方法都不具备检测这些效应的能力。当今 AI dev <a id="ref-id2706"></a> <a id="ref-id2707"></a> <a id="ref-id2708"></a> 输出的一个关键特征是我们称之为*战略不连贯*的东西：系统能够完成相当复杂的低文本任务，但随着其特征集的不断扩展，其整体一致性往往会退化。一个常见的表现是，特定实施在整个编码库中以略微不同的方式复制（vie the [不要再重复你的原则](https://oreil.ly/KpRhf)），但这种情况既可以在子系统一级发生，也可以在类一级发生。也存在潜在的负面反馈循环：随着重复增加，系统复杂性可能会增加，导致上下文窗口超载，AI dev 无法在这些条件下取得有意义的进展。这样，AIdev 系统就可以成为技术债务的不朽发电机——技术债务经常发生[生产利息付款；](https://oreil.ly/JeWqE)。

<!-- English original
Approaches like specification-driven development are a way to overcome purely local optimization and incremental delivery. It’s the same as in human-driven software engineering: documenting general design principles, system architecture, and so on helps both humans and AI systems stay aligned.
-->

诸如规格驱动的发展等办法，是克服纯粹局部优化和渐进交付的一种方法。与人类驱动的软件工程相同：记录一般设计原理，系统架构等，帮助人类和 AI 系统保持对齐。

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

同样，在*十分喜欢*快速变化<a id="ref-id2709"></a><a id="ref-id2710"></a>应用率，版本作为分割风险的一种方式开始分解。等到你选择了特定版本的事物（API，二进制，线上协议）时，运输已经发生了变化。可能要按要求、按会场或按用户进行版本化。回答“什么是实际运行？” 等问题，依赖稳定版本的生产分辨率技术不太相关。生活在这样一个宇宙是可能的，但它要求很高。

<!-- English original
One approach is revisiting how large-scale production environments were handled in the past. We went from one machine being up or down—a kind of Boolean model—to a production environment composed of hundreds or thousands of machines, some of which are up and some down at any given moment. We might treat the idea of versioning similarly: we don’t need everything to be on one version, and in practice that’s rarely the case anyway, but we do need to control the circumstances under which transitions occur.
-->

一种方法是重新审视过去如何处理大规模生产环境。我们从一台机器上下——一种布尔模型——变成了一个由上千或上千台机器组成的生产环境，其中一些机器在任何特定的时刻上下。我们或许会把版本的理念放在相似的处理方式：我们不需要一切都放在一个版本上，实际上，情况也很少如此，但我们确实需要控制转型发生的环境。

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

扭曲环境<a id="ref-id2711"></a><a id="ref-id2712"></a>也可能挣扎产生有益地代表生产的行为。如果生产规模以及变化的速度和数量（通常随着部署软件总量的增加而增加）都很大，建立和维持这些环境可能变得不可行。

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

生产调试是<a id="ref-id2713"></a><a id="ref-id2714"></a> 被广泛理解为 SRE 的省。如果变化的步伐继续加快，事件解决和资料收集可能需要广泛的工具支持。此外，随着部署软件数量成指数增长，我们不能再依赖人类阅读和审查足够的密码库，以建立生产调试所需的背景。相反，我们需要利用工具（可能丢失或可能丢失的工具）来推断所发生的情况，在苍蝇上建立这种背景。我们还需要推断出苍蝇上预期的行为，很可能在系统继续改变时，向正确的行为发展。

<!-- English original
If the rate of deployment continues to scale indefinitely, it will eventually become too problematic to do this manually at all. However, current tools are not designed to handle that scale either. This might ultimately motivate the construction of a large number of separate production environments, which are automatically deleted and replaced as they fail when automatic recovery attempts are exhausted.
-->

如果部署的速率继续无限地缩放，最终会变得太难于手工完成。然而，目前的工具也并非用来处理这种规模。这最终可能促使大量独立的生产环境的建造，这些部分在自动恢复尝试用尽后失败，因而自动删除并替换。

<!-- English original
Socially and emotionally speaking, there is likely to be some negative impact on SREs, who derive part of their professional identity from being able to figure things out on their own in high-pressure situations. That said, tool-supported investigations may still inspire the same feelings.
-->

社会上和情感上，可能会对 SRE 产生一些负面影响，他们从高压情况下能够自主地解析事物而获得部分职业身份。尽管如此，由工具支持的调查仍可能激发同样的感情。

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

在完全人工通用<a id="ref-id2715"></a><a id="ref-id2716"></a>智能（AGI）可用之前，我们期望人类仍将是防止和应对软件故障所必须的。主要原因是软件故障本质上是不可预测的，而目前的符号预测 AI 技术对于样本外的个案没有很好的效果。任何系统都将继续存在[未知事件类别](https://oreil.ly/DcwDk)，软件或其输入正在发生变化，而两者都一样。

<!-- English original
Current-generation LLMs have a nonzero probability of hallucinating, especially in complex situations, and public-facing outages often demand a certain degree of human accountability and explainability regardless of the capabilities of automated systems.
-->

当代大语言模型有非零的幻觉概率，特别是在复杂的情况下，公交服务中断往往要求一定的人类问责制和解释性，而不管自动化系统的能力如何。

<!-- English original
Incidents themselves are likely to take longer to resolve as well, since greater system complexity can result in longer and more complex causal chains. The old jokes about [production outages being murder mysteries](https://oreil.ly/Efoki) imply that we are heading more toward the world of multiple suspects being involved than lone wolves. Systems that track production changes are therefore likely to become even more important.
-->

事件本身也可能需要更长的时间才能解决，因为系统更加复杂性会增加因果链的长度和复杂性。有关[服务中断 谋杀之谜](https://oreil.ly/Efoki)的老笑话暗示我们正朝着一个与独狼相比，有多个嫌疑人参与的世界前进。因此，跟踪生产变化的系统可能变得更加重要。

<!-- English original
Another potential outcome is that incident response tools become so effective at resolving problems quickly that prevention efforts become underresourced. It’s also possible that if responding to failures becomes cheap enough, organizations may start to place less value on systemic prevention, which is relatively more difficult.
-->

另一个潜在结果是事件响应工具在迅速解决问题方面变得如此有效，以致预防工作资源不足。如果对失败的反应变得足够便宜，各组织可能开始对系统性预防不重视，而系统性预防则比较困难。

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

未练习技能自然丧失<a id="ref-id2717"></a> <a id="ref-id2718"></a> 流利度和相关性随时间推移：我们练习"错失之轮"（见[第 5 章](05-sre-hiring-training-and-career-management.md#ref-ch05)）是有原因的。新的调试工具和更复杂的情景不会改变这一点。

<!-- English original
Similarly, we may struggle with the difficulties inherent in relying on a machine whose suggestions are right only some proportion of the time. It’s definitely easier to just press that button—but sometimes as a result, things fail catastrophically. This risk is amplified because SREs tend to deal with rare and exceptional events at the tail end of the probability distribution. Tools that provide useful answers only for common or moderately uncommon events are not necessarily that useful for those of us who have to deal regularly with highly unusual events.
-->

同样，我们可能要克服依赖一个其建议只是一定时间正确无误的机器所固有的困难。事情会因此灾难性地失败。这种风险被放大是因为 SRE 倾向于处理概率分布尾端的罕见和特殊事件。仅仅为常见或不太常见的事件提供有用答案的工具，不一定对我们中那些必须经常处理非常不寻常的事件的人有用。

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

一个亮点是<a id="ref-id2719"></a><a id="ref-id2720"></a>，引入高质量可观测性的成本很可能大幅下降。将新的计量标准引入代码并遵循到收集、汇总、展示等过程，已经比以往容易了。然而，我们可能看到两个明显的缺点：第一，计量、汇总和仪表板的激增；第二，这些计量的重复，因为 AI dev 系统不可能在源头始终使计量生成发生脱落。相反，AISRE 很可能成为事实上可观测性 的一层，在不断改变的――甚至可能动态生成的――遥测的一组之上。

<!-- English original
The observability of AI systems themselves remains a hugely complex problem. Although it may well get better, there is still considerable work to do before we can reliably understand what agentic systems did, how they did it, and why. The *why* is, unfortunately, critical to establish for production changes, and without that context, the search space for debugging increases dramatically.
-->

AI 系统本身的可观测性仍然是一个极其复杂的问题。虽然情况可能更好，但仍需做大量工作，才能可靠地了解什么是代理系统，它们是如何做的，以及为什么。*为什么* 不幸的是，对于建立生产变化的设定至关重要，没有这种上下文，调试的搜索空间就会急剧增加。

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

另一个亮点是，使用形式化方法<a id="ref-id2721"></a>描述系统行为正在变得越来越容易牵引和高效。以这种方式构建的系统可以对其行为的某些方面提供保障，使其比非系统更可靠（虽然形式化方法仍然需要以全面测试来补充）。我们认为这是一个很有希望的领域，在“我们”中更多地谈论这个问题。[第 14 章](14-testing.md#ref-ch14)。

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

这卷卷卷回<a id="ref-id2722"></a> <a id="ref-id2723"></a> 关于价值的社会构造的问题。清楚的是，我们没有看到任何迹象表明，经营生产的工作将变得不那么重要或不那么困难。但我们确实预计 SRE 将会配备更多的工具来完成他们的工作。没有这些工具，工作就可能无法完成。此外，虽然创新是必要的，但所有这些工具似乎都不可能成功发挥作用，至少在短期内是如此。

<!-- English original
However, we are practitioners, and we naturally have a strong bias toward valuing that activity. It is possible that as the work mix changes, and agentic SRE takes on more of the post-deployment activity, what we do may also change. For example, we have [previously likened](https://oreil.ly/mBz-j) the role of the Google SRE to what the outside world calls a “staff engineer”: someone who is skilled with code but maintains a holistic view of the software and the teams that build and operate it. Perhaps the pre-deployment work of SREs will become even more important.
-->

然而，我们是实践者，我们自然对重视这一活动有强烈的偏见。有可能随着工作组合的变化，代理 SRE 承担了更多的后-部署活动，我们所做的也可能改变。例如，我们[之前的比对](https://oreil.ly/mBz-j) 角色 GoogleSRE 外部世界称之为"员工工程师"：一个具有代码技能但保持软件整体观点以及构建和运行软件的团队。也许 SRE 的前部署 作品将变得更加重要。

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

我们制作软件的方式很可能继续改变，而促使我们如何这样做的制约因素正在变得越来越不切实际。因此，一般的不起作用的要求，具体来说 SRE 最终如何完成它的传统使命，也有可能发生变化。

<!-- English original
In the absence of AGI and perfect pull requests, the constraints of the production domain are likely here to stay. It is meaningful to push something to production. Every time you do so is an opportunity for the world model envisioned by the change to fail, and at the time of writing, AI dev does not have a great world model itself. AI SRE tooling may help with some of that, but there will be more (and more complex) unknown unknowns as the size of the complexity space grows exponentially along with the size of the codebase. Incidents are likely to be the front lines of this conflict, and it seems likely that even excellent-quality agents will be unable to completely avoid creating difficult-to-resolve problems—even our best teams struggle with that today. At the moment, humans as the understanders-of-last-resort is the best approach we have, even if we move from comprehension at the moment of creation to comprehension at the moment of failure.
-->

在没有 AGI 和完美拉力请求的情况下，生产领域的限制可能在这里停留。将某种东西推向生产是有意义的。每次你这样做，都是一个让变革所设想的世界模式失败的机会，在撰写本文时，AI dev 本身没有伟大的世界模式。AI SRE 工具化可能帮助一些，但随着复杂空间的大小与代码库的大小成指数增长，将会有更多的（和更加复杂的）未知数。事件很可能是这场冲突的前线，而且看来即使是优秀的智能体也不可能完全避免造成难以解决的问题——即使我们最好的团队今天也与这个问题作斗争。目前，人类作为最后的求助者，是我们最好的办法，即使我们从创造时的理解转向失败时的理解。

<!-- English original
Just as the SDLC is now ripe for reworking, SRE itself is at a tipping point. The assumptions underlying much of our work are being invalidated, and the way forward is not yet fully clear. But we believe that certain things are not going to change—the constraints of production, in particular—and in a sense, AI SRE is assistance for what has always been very demanding work. If as a result we all become more like staff engineers—i.e., individuals with a holistic approach to a system, people who know it both broadly and deeply—and are still professionals steeped in software, we might even welcome that change.
-->

正如 SDLC 现在已经成熟可以重新工作，SRE 本身就处于一个临界点。我们许多工作所依据的假设正在被取消，前进的道路尚未完全明确。但是，我们认为，某些事情不会改变，特别是生产方面的限制，从某种意义上说，AISRE 帮助了一直非常艰巨的工作。如果因此我们更像工作人员工程师——即对系统采取整体性做法的个人，既广泛又深入地了解系统的人——而且仍然在软件方面具有专业精神，我们甚至可以欢迎这种变化。

<!-- English original
## Notes
-->

## 注释

<!-- English original
<a id="ref-id2689"></a>
<sup>[1](#ref-id2689-marker)</sup> Questions remain about how quickly the quality will improve, which domains it works well and poorly for, and the larger social and environmental effects that are likely to flow from all this; this chapter will not tackle them.
-->

<a id="ref-id2689"></a>
<sup>[1](#ref-id2689-marker)</sup> 问题仍然是质量将如何迅速改善，哪些领域运作良好，效果不佳，以及所有这一切可能造成的更大的社会和环境影响；本章将不处理这些问题。

<!-- English original
<a id="ref-id2691"></a>
<sup>[2](#ref-id2691-marker)</sup> See section 7.1.2 in the [conference notes](https://oreil.ly/5vgH6).
-->

<a id="ref-id2691"></a>
<sup>[2](#ref-id2691-marker)</sup> 参见[会议说明](https://oreil.ly/5vgH6)中的 7.1.2 节。

<!-- English original
<a id="ref-id2692"></a>
<sup>[3](#ref-id2692-marker)</sup> Ironically, given its subsequent widespread adoption, Royce explicitly described the waterfall model as “risky and invit\[ing\] failure,” proposing several other features to mitigate the risks.
-->

<a id="ref-id2692"></a>
<sup>[3](#ref-id2692-marker)</sup> 颇具讽刺意味的是，尽管瀑布模型后来得到广泛采用，Royce 却明确指出这一模型“风险很高，容易导致失败”，并提出了多项降低风险的措施。

<!-- English original
<a id="ref-id2702"></a>
<sup>[4](#ref-id2702-marker)</sup> Royce argued this in the original [waterfall model paper](https://oreil.ly/mR1ch), for example.
-->

<a id="ref-id2702"></a>
<sup>[4](#ref-id2702-marker)</sup> Royce 在原著[瀑布模型纸](https://oreil.ly/mR1ch)中论证了这一点，例如。

<!-- English original
<a id="ref-id2703"></a>
<sup>[5](#ref-id2703-marker)</sup> The relationship might not be fully linear, but it seems unlikely that we’ll get lucky with it being sublinear.
-->

<a id="ref-id2703"></a>
<sup>[5](#ref-id2703-marker)</sup> 关系可能并非完全线性，

<!-- English original
---

[← Previous](19-00-Part-VI-Outlook.md) · [Contents](00-00-Contents.md) · [Next →](20-How-SRE-Supports-AI.md)
-->
