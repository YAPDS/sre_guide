{
  "title": "第 18 章　SRE 中的平台工程",
  "heading": "第 18 章　SRE 中的平台工程",
  "weight": 30,
  "translationKey": "sre-2e/18-platform-engineering-in-sre",
  "original": false,
  "math": false,
  "previous": "17-designing-for-resilience",
  "following": "19-00-part-vi-outlook"
}

> **机器翻译**：本页为机器翻译初稿，部分内容已校订。 [参与人工审校](https://github.com/YAPDS/sre_guide/issues/30)

<!-- English original
# Chapter 18. Platform Engineering in SRE
-->


<!-- English original
<a id="ref-ch18"></a>
-->

<a id="ref-ch18"></a>

<!-- English original
*By Chris Jones and Christof Leng<br> with David Grizzanti and James Brookbank*
-->

*作者：Chris Jones、Christof Leng<br>协作者：David Grizzanti、James Brookbank*

<!-- English original
A system’s lifecycle—from conception to retirement—occurs in an ecosystem, not in a vacuum: it communicates with other systems, runs on top of another system, is monitored by a system, and so on.<sup><a id="ref-id2597-marker"></a>[1](#ref-id2597)</sup> Indeed, understanding and changing the *relationships* between systems, and even the connections within each system, is a large part of an SRE’s work.<sup><a id="ref-id2598-marker"></a>[2](#ref-id2598)</sup>
-->

系统的生命周期 -- -- 从受孕到退休 -- -- 在一个生态系统中，而不是在真空中：它与其他系统进行交流，运行在另一个系统之上，由一个系统监控等等。<sup><a id="ref-id2597-marker"></a>[1](#ref-id2597)</sup> 事实上，了解和改变系统之间的*关系*，甚至每个系统内部的联系，是 SRE 个工作的一大部分。<sup><a id="ref-id2598-marker"></a>[2](#ref-id2598)</sup>

<!-- English original
A production platform<a id="ref-prodplat_imp"></a> is an organization’s abstraction layer for its collection of infrastructure: intersystem communication, CI/CD, observability, orchestration, capacity management, load balancing, and storage systems, to name a few. It often also includes shared operational tools, and it provides the context for using these building blocks, sometimes with an opinionated approach.
-->

一个生产平台<a id="ref-prodplat_imp"></a>是一个组织收集基础设施的抽象层：系统间通信，CI/CD，可观测性，管弦乐，能力管理，负载均衡，以及存储系统，仅举几个例子。该系统还常常包括共享的业务工具，它为使用这些构件提供了背景，有时还采用有意见的方法。

<!-- English original
A well-designed production platform turns infrastructure into an easy-to-use self-service product for developers and operators; a poorly designed (or even undesigned) platform can easily become a confusing mess. One organization’s production platform might be very simple: each service runs on a shared physical machine, with manual releases done by copying the source code, compiling it on the VM, and restarting the binary, and with ad hoc monitoring performed by an operator SSHing in as needed to run `top` and tail text logs. Another organization’s could be much more complex: source code stored in Git with automatic CI/CD to an immutable Kubernetes pod for each new commit, with incoming traffic automatically cut over from one pod to the next. We’ve described much of Google’s production platform elsewhere in this book (see [Chapter 3](03-Trends-in-Production.md#ref-ch03)) and in [the previous edition](https://sre.google/sre-book/production-environment).
-->

一个设计良好的生产平台将基础设施转变为开发商和运营商易于使用的自助产品；设计不良（甚至没有设计）的平台很容易成为混乱的混乱。一个组织的生产平台可能非常简单：每个服务运行在一台共享物理机器上，通过复制源代码，编译在 VM 上，重启二进制，以及由运行需要的操作员 SSH 进行临时监控来完成手动发布，运行`top`和尾文本日志。另一个组织可能更复杂：源代码存储在 Git 中，每一次新任务都使用自动 CI/CD 到一个不可改变的 Kubernetes 舱，而进入的流量会自动从一个舱切到下一个舱。我们描述过很多 Google 这本书其他部分的制作平台（见[第 3 章](03-trends-in-production.md#ref-ch03)）和在[上一版的编辑](https://sre.google/sre-book/production-environment)。

<!-- English original
While the need for ecosystem coherence increases with organizational size and complexity, it’s generally worth thinking through how to make your platform’s components work together sensibly regardless of your organization’s scale. Ideally, a production platform enforces policy through technology, reducing the cognitive overhead for the engineers dealing with the infrastructure. The resulting reliability by default helps prevent classes of known outages at scale. A production platform also enables reliability best practices to be <a id="ref-id2599"></a>implemented centrally rather than manually in each individual system.
-->

虽然生态系统一致性的需求随着组织规模和复杂性的增加而增加，但一般值得思考如何使平台的组件在敏感的情况下运作，而不论组织的规模如何。理想的情况是，生产平台通过技术执行政策，减少处理基础设施的工程师的认知间接费用。由此产生的可靠性在规模上有助于防止已知的服务中断类。一个生产平台还使可靠性最佳做法得以<a id="ref-id2599"></a>在每一个系统中集中实施，而不是人工实施。

<!-- English original
<a id="ref-ch18_platform_engineering"></a>
-->

<a id="ref-ch18_platform_engineering"></a>

<!-- English original
<a id="sec-1"></a>
-->

<a id="sec-1"></a>

<!-- English original
## Platform Engineering
-->

## 平台工程

<!-- English original
Platform <a id="ref-id2600"></a>engineering is the process of designing, building, maintaining, and evolving that ecosystem, over time, ideally with intent and foresight.<sup><a id="ref-id2601-marker"></a>[3](#ref-id2601)</sup> Sometimes this work is done by—or directed by—a dedicated team, and sometimes it emerges organically from the aggregate decisions made over time by groups that were each thinking about their own parts of the platform without considering the whole—perhaps due to [*bounded rationality*](https://oreil.ly/Rua7B) or [*local rationality*](https://oreil.ly/w7-yk). (And sometimes, the whole is too large and complex to treat as a single entity!)
-->

<a id="ref-id2600"></a>平台工程是设计过程，大楼，维持，生态系统的演进，随时间演变，<sup><a id="ref-id2601-marker"></a>[3](#ref-id2601)</sup> 有时这项工作是由一个专职团队完成的或由该团队指导的。，有时它从各个团体长期以来作出的综合决定中有机地出现，这些团体在考虑各自在平台中所占部分时，没有考虑整个问题——也许是因为[*界限合理性*](https://oreil.ly/Rua7B)或[*局部理性*](https://oreil.ly/w7-yk)。（有时甚至考虑到这些决定），整体太庞大和复杂，不能当作一个单一实体对待！）

<!-- English original
SREs are often found on both sides of a production platform. On one side, they are customers of the platform, running services within that ecosystem, which may be internally facing, externally facing, or both. These may be product SREs who own one or a handful of closely related services that often have multiple layers from the frontend to the backend,<sup><a id="ref-id2602-marker"></a>[4](#ref-id2602)</sup> or infrastructure SREs who operate some or all of the production platform’s shared infrastructure, such as storage, networking, or observability. Both types tend to develop deep expertise in their services, often bearing a large part of the development load.
-->

SRE 经常出现在一个生产平台的两侧。一方面，他们是平台的客户，在生态系统内运行服务，而生态系统内部可能面临，外部可能面临，或者两者兼而有之。这些可能就是产品 SRE 拥有一、少数紧密相关的服务，这些服务往往有从前端到后端的多个层次，<sup><a id="ref-id2602-marker"></a>[4](#ref-id2602)</sup> 或基础设施 SRE，它们运营生产平台的一些或全部共享基础设施，如存储、联网或可观测性。这两种类型的服务往往都具有深厚的专门知识，往往承担着大部分的发展负担。

<!-- English original
A third archetype is the *horizontal* SRE team, which provides advice and consulting support to an entire product organization for incident management and system design, operates shared tools and services, and may set standards for how the organization builds and operates its services. Because they support many more distinct services,<sup><a id="ref-id2603-marker"></a>[5](#ref-id2603)</sup> horizontal teams often engage less deeply with each of their services; instead, the primary production responsibility typically remains with the developers of those services. Such horizontal SRE teams tend to be primarily engaged in platform engineering.
-->

第三个典型型是*水平*SRE 团队，为整个产品组织提供事件管理和系统设计方面的咨询和咨询支持，操作共享的工具和服务，并可能为组织如何建立和运行服务设定标准。由于其支持许多更独特的服务，<sup><a id="ref-id2603-marker"></a>[5](#ref-id2603)</sup>横向团队往往较少深入地参与其每一项服务；相反，主要生产责任通常仍然在于这些服务的开发者。这样的横向 SRE 团队往往主要投入平台工程。

<!-- English original
In addition to the technical components of a <a id="ref-id2604"></a><a id="ref-id2605"></a>platform, there are also policy and sociotechnical decisions to make. Questions that can help frame these decisions include:

- How do systems gain access to the platform? Do they need special permissions to do so? Do they need to reserve capacity ahead of time?
- How many instances of a system should we run—and where? How can we tell if that’s right or if we need to change it?
- If we want our system to depend on another system, do we need to get permission to access it? Will there be quota limits, and if so, how are they set? What can we expect for performance?
- Do services that depend on others need to pay for their usage? If so, how are they billed, and does that become actual usable revenue for those services or is it simply an accounting instrument?
- Should we have common standards for, say, how to monitor systems or how to move data between them, or are teams free to make their own choices? Do we want to limit which languages are used in production?
- Who can access control planes for debugging or changing settings?
- Should we encourage (or even require) teams to reuse what’s already been built, or should they be free to reimplement or replace those pieces?
- Do we want to make it hard to get things wrong, or do we want to make it easy to try new things even if they don’t work out?
-->

除了一个<a id="ref-id2604"></a><a id="ref-id2605"></a>平台的技术组件外，还有政策和社会技术决定要作出。有助于制定这些决定的问题包括：

- 系统如何进入平台？他们是否需要特别许可才能这样做？它们是否需要提前保留能力？
- 我们应运行多少个系统实例？我们如何判断这是否正确，
- 如果我们想要我们的系统依赖于另一个系统，我们是否需要获得访问它的许可？是否将实行配额限制，如果是，如何确定配额？我们期望什么才能表现？
- 依赖他人的服务是否需要支付使用费？如果有，如何开具账单，这是否成为这些服务的实际可用收入，还是仅仅是一种会计工具？
- 我们应制定共同的标准，例如如何监控系统，或如何在系统之间移动数据，还是各团队可以自由作出自己的选择？我们是否想限制在制作中使用哪些语言？
- 谁可以访问控制飞机进行调试或更改设置？
- 我们是否应该鼓励（甚至要求）团队重新使用已经建成的东西，还是应该让他们可以自由重新使用或替换这些部件？
- 是否想让事情变得难办，还是想让新事物即使不成功，

<!-- English original
There are, of course, a wide range of possible answers to each of these questions, and the answers that are appropriate will vary among organizations—and quite possibly even within an organization over time—based on risk tolerance, technical capabilities, budgetary and organizational considerations, and outright path dependency.
-->

当然，对这些问题的回答可能多种多样，各组织的答案可能各不相同——甚至有可能在一个组织内随时间推移而有所不同——所依据的是风险承受力、技术能力、预算和组织因素以及直接的依赖路径。

<!-- English original
In defining a platform policy through documentation and code, you’re not only specifying how your platform will behave but also shaping how its users will approach and interact with it, and creating conditions and incentives that will influence its future evolution. Some of these effects will be obvious, predictable, and desired; others will emerge from the platform’s design, its explicit rules, its written and unwritten conventions, and the beliefs (correct or not) that its users hold about how it behaves.<sup><a id="ref-id2606-marker"></a>[6](#ref-id2606)</sup>
-->

不仅要说明平台将如何运作，还要塑造其用户如何接近并互动，并创造影响未来演变的条件与激励。其中一些效果是显而易见、可以预测和期望的；其他效果则来自平台的设计、其明确规则、其书面和不成文的公约以及用户对其行为方式所持的信念（正确与否）。<sup><a id="ref-id2606-marker"></a>[6](#ref-id2606)</sup>

<!-- English original
<a id="sec-2"></a>
-->

<a id="sec-2"></a>

<!-- English original
### What Is a Platform?
-->

### 什么是平台？

<!-- English original
A good platform <a id="ref-id2607"></a><a id="ref-id2608"></a>bears the responsibility for ensuring that infrastructure is reliable: interprocess coordination, task scheduling and orchestration, capacity management, and more fine-grained details such as message retries and access control. It provides developers with a consistent, principled approach to communication, extensibility, observability, supportability, and graceful degradation. The design decisions that are made, broad and fine, reflect both the lived experiences of the platform’s users and the technical opinions of its designers.
-->

一个好的平台<a id="ref-id2607"></a><a id="ref-id2608"></a>负责确保基础设施的可靠性：进程间协调，任务调度和管弦，能力管理，以及更精细的细节，如消息重试和访问控制。它为开发者提供一种一致、原则性沟通、扩展性、可观测性、可支持性和优雅降级。所作的设计决定既广泛又精细，既反映了平台用户的生机经验，也反映了平台设计者的技术意见。

<!-- English original
When most (or all!) application developers in an organization share the same platform, reliability is likely to be high—after all, everyone is depending on it and is, therefore, incentivized to make it succeed, setting the stage for a virtuous cycle. A single change to scheduling or resource management at the platform layer can affect every application that runs on it, for better or worse. Good SRE practices mitigate risk while enabling feature development velocity.
-->

当一个组织的大多数（或所有！）应用程序开发者共用同一个平台时，可靠性可能很高——毕竟，每个人都依赖它，因此，鼓励它取得成功，为良性循环创造条件。平台层对调度或资源管理的一次改变，会影响运行在它的每一个应用程序，无论好坏。SRE 良好做法在减少风险的同时，使开发速度具有优势。

<!-- English original
So, then, what is a production platform? In short, it’s the set of infrastructure and utilities that your systems are built on and the organizational culture that enables them.
-->

那么，生产平台是什么？简言之，你们所建立的制度是一套基础设施和公用事业，而组织文化则使这些系统得以发展。

<!-- English original
<a id="sec-3"></a>
-->

<a id="sec-3"></a>

<!-- English original
### Curating Solutions
-->

### 筛选解决方案

<!-- English original
At Google, we codify<a id="ref-tols_dev_cuat"></a> our reliability principles directly into the software SREs and feature developers use every day: an approved deployment system, for example, will have automated canary analysis, progressive rollouts, and integrated SLO monitoring built in. This approach strikes a critical balance between autonomy and standardization, thereby reducing cognitive overhead, accelerating onboarding, and ensuring a consistent baseline of reliability across the entire organization.
-->

在 Google，我们将<a id="ref-tols_dev_cuat"></a>我们的可靠性原则直接编纂到软件 SRE，特色开发者每天使用：例如，一个经过批准的部署系统将拥有自动的金丝雀分析，渐进式发布，以及内置的集成 SLO 监控。这种方法在自主性和标准化之间达成一种关键的平衡，从而减少认知间接费用，加快入职，并确保整个组织的可靠性基准一致。

<!-- English original
Google’s engineering culture has a long-standing tenet: “Don’t bring me a solution, bring me requirements.” This principle fostered innovation and autonomy, empowering teams to build solutions tailored to their specific needs. In the early days of SRE, the same philosophy was applied to reliability practices. Teams understood the need for their systems to be reliable and were free to build their own monitoring, deployment, and alerting systems to meet that requirement.
-->

Google 工程文化有着一个长期的原则：“不要给我带来解决方案，给我带来要求 ”。这一原则促进了创新和自主，赋予团队力量，以构建适合其具体需要的解决方案。SRE 早期，同样的哲学原理被应用于可靠性实践。工作队理解，需要它们的系统可靠，并可以自由地建立自己的监控系统，部署和告警系统来满足这一要求。

<!-- English original
While effective in siloed environments, this model revealed its limitations as Google’s systems grew in scale, maturity, and interconnectedness. The “requirements only” approach led to significant duplication of effort, with countless teams independently solving the same fundamental problems. SREs moving between teams faced a steep learning curve, needing to master entirely new sets of tools and workflows.
-->

这套模式在孤立的环境中有效，但随着 Google 系统的规模、成熟度和相互关联性的增长，其局限性也暴露出来了。“仅需”的做法导致大量重复工作，无数的团队独立解决同样的根本问题。SRE 各队间移动面临陡峭的学习曲线，需要掌握全新的成套工具和工作流程。

<!-- English original
The growing cost of ad hoc, team-local experimentation prompted a fundamental shift in our governance model: from “requirements only” to “requirements plus curated solutions.” This mandate is not for a single, monolithic toolchain. Rather, it represents a move toward providing a set of vetted, well-supported, and integrated tools that provide guidance and assurance for service operations. We curate solutions for a given problem, which allows teams to choose the best fit for their needs.
-->

临时的、团队-地方实验的成本不断增长，促使我们的治理模式发生了根本性的转变：从“仅要求”转变为“要求加指导性解决方案 ”。这一任务并非只针对单一的工具链。相反，它代表着向提供一套经过审查、得到充分支持和综合的工具，为服务业务提供指导和保证的一步。我们研究解决特定问题的办法，使各团队能够选择最适合其需要的办法。

<!-- English original
Curation, done well, makes<a id="ref-id2609"></a> the *right* way to manage change the *easy* way.
-->

曲解，做得很好，使<a id="ref-id2609"></a>成为管理*轻点*方式的*对*方式。

<!-- English original
<a id="sec-4"></a>
-->

<a id="sec-4"></a>

<!-- English original
### Platform Policies
-->

### 平台策略

<!-- English original
Style guides <a id="ref-plat_pol"></a><a id="ref-pol_plat"></a>are a powerful tool in software engineering to ensure sustainability, consistency, and engineer mobility in complex codebases.<sup><a id="ref-id2610-marker"></a>[7](#ref-id2610)</sup> A platform policy is a style guide for the production environment. It ensures that the use of the infrastructure is consistent across systems. This consistency may restrict the choices available to engineers, but it also enables them to avoid common pitfalls and makes it easier for them to work with systems they are not familiar with. This advantage not only increases the mobility of engineers across projects but is also helpful to SREs, who are often responsible for many different systems and have to work with their upstream and downstream dependencies.
-->

风格指南<a id="ref-plat_pol"></a> <a id="ref-pol_plat"></a>是软件工程中确保复杂编码库中的可持续性，一致性，工程师流动性的有力工具。 <sup><a id="ref-id2610-marker"></a>[7](#ref-id2610)</sup> 平台政策是生产环境的风格指南。它确保各系统对基础设施的利用保持一致。这种一致性可能限制工程师的选择，但也使他们能够避免常见的陷阱，并使他们更容易使用他们不熟悉的系统。这一优势不仅增加了工程师跨项目的流动性，而且对 SRE 也有帮助，他们常常负责许多不同的系统，必须与其上下游的依赖性合作。

<!-- English original
Much like programming language style guides can be enforced through linters, a platform policy can be enforced through<a id="ref-id2611"></a> compliance checkers<sup><a id="ref-id2612-marker"></a>[8](#ref-id2612)</sup> that evaluate the existing infrastructure configuration and usage and flag violations for engineers. This not only helps increase compliance with the policy but also reduces the cognitive load on engineers: instead of needing to remember all the rules and keep track of policy changes, they can rely on the tooling to highlight what needs to be changed, ideally by suggesting a fix right away.
-->

与编程语言风格指南一样，可以通过 linters 执行，通过<a id="ref-id2611"></a>合规检查器执行平台政策<sup><a id="ref-id2612-marker"></a>[8](#ref-id2612)</sup>，评价现有基础设施配置和使用以及工程师的旗舰违规情况。这不仅有助于增强对政策的遵守，而且减少了工程师的认知负担：他们不需要记住所有规则，并跟踪政策变化，而是可以依靠工具来突出需要改变的东西，理想的做法是立即提出固定方案。

<!-- English original
There’s nuance to when and how these checks are applied. Checks can be performed in the editor, during config commit, or at runtime—for instance, suggesting using a better-supported API, or verifying that a newly added dependency declares itself to be sufficiently available for the service to use it safely before the code change is committed. Depending on the rule, these approaches may have different implementation costs. It’s also important to keep in mind how disruptive a check is for the engineers’ workflow. A premature check that causes a lot of noise in the editor can be as frustrating as a runtime check that requires you to redo a complicated rollout when the issue could have been flagged during editing or at commit time.
-->

检查时间和方式都有细微差别。检查可以在编辑器中进行，在配置承诺中进行，或者在运行时间——例如建议使用更好的支持 API，或者核实新添加的依赖性宣布自己足够在代码更改承诺之前安全使用服务。根据规则，这些办法可能具有不同的实施成本。也有必要记住，检查对工程师的工作流程来说有多有干扰。过早的检查在编辑器中引起很多噪音，可能像运行时检查一样令人沮丧，它要求您在编辑或承诺时，当问题可能标出时，重新进行复杂的推出。

<!-- English original
Not everything needs to be checked or enforced. When defining a set of rules, the key question is not “What rules should we have?” but “What goal are we trying to advance?” Introducing a new rule makes sense only if the value of compliance clearly outweighs the added end-to-end overhead.
-->

并不是所有事情都需要检查或强制执行。在界定一套规则时，关键问题不是“我们应当有什么样的规则？” 而是“我们试图推进什么目标？” 引入一条新规则只有在遵守的价值明显超过增加的端到端间接费用时才有意义。

<!-- English original
There are also different levels of enforcement. A checker can issue a warning that the user can override or cause an error that prevents the change. Only use errors when you’re absolutely sure that there is no need for exceptions. Even then, an override mechanism (often referred to as “breaking glass”), perhaps requiring approval from the policy owners, should be in place for unforeseen situations.
-->

强制执行的程度也不同。检查者可以发出警告，提醒用户可以覆盖或导致一个错误，从而阻止更改。只有在绝对确定不需要例外时才会使用错误。即使这样，对于意外情况，仍应建立一种可能需政策所有人批准（通常称为“破碎玻璃”）的推翻机制。

<!-- English original
Ideally, platform policies are implemented through a common production platform. Rather than developers having to understand and remember every detail, leading to approval fatigue and cognitive overload, systems can then simply use the platform defaults and be <a id="ref-id2613"></a><a id="ref-id2614"></a>automatically compliant.
-->

理想的做法是，通过共同生产平台实施平台政策。系统与其说开发者必须理解和记住每一个细节，导致审批疲劳和认知超载，不如说系统可以简单地使用平台默认并自动符合<a id="ref-id2613"></a><a id="ref-id2614"></a>。

<!-- English original
<a id="sec-5"></a>
-->

<a id="sec-5"></a>

<!-- English original
## Platforms as Gardens
-->

## 把平台看作花园

<!-- English original
Let’s consider an analogy. If you were to picture a garden in your mind,<sup><a id="ref-id2615-marker"></a>[9](#ref-id2615)</sup> what would you see? Is it a formal French garden intended to be viewed at a distance, with hedges and pavers and right angles? A desert garden emphasizing succulents? A Japanese garden with gentle curves and a bridge over a koi pond? A raised bed to grow herbs and vegetables? Or perhaps something else entirely?
-->

也请参考一下。如果你在脑海中画一个花园，<sup><a id="ref-id2615-marker"></a>[9](#ref-id2615)</sup> 你会看到什么？是否是一座法国正规的花园，意在远处观赏，有树篱和人行道，有正确的角度？沙漠花园强调苏古兰特？日本花园温柔的曲线和一座桥过一个角塘？养成床来种草药和蔬菜？或者其他的什么完全吗？

<!-- English original
In the same way that all of these are gardens, and the question of what belongs in that garden depends on what the garden is intended to be, so too must the choices that a platform’s maintainers make depend on what the platform is intended to be, do, and make possible for its users to accomplish.
-->

与这些花园一样，花园里属于什么的问题取决于花园的打算，平台维护者的选择也取决于平台的打算、作用和让用户得以实现。

<!-- English original
<a id="sec-6"></a>
-->

<a id="sec-6"></a>

<!-- English original
### Complexity
-->

### 复杂性

<!-- English original
Consider the [Cynefin framework](https://oreil.ly/mPTex), a popular<a id="ref-cynfin_decmkdom"></a> model to think about the complexity of problems and how to take action in different contexts. This framework describes five <a id="ref-decmakdoms"></a>decision-making domains: Clear, Complicated, Complex, Chaotic, and Confusion.
-->

考虑[协作框架](https://oreil.ly/mPTex)，一种流行的<a id="ref-cynfin_decmkdom"></a>模式，思考问题的复杂性以及如何在不同背景下采取行动。本框架描述了五个<a id="ref-decmakdoms"></a>决策领域：清，繁，复杂，复杂，清，和混。

<!-- English original
In the Clear context, established best practices offer an easy-to-follow, step-by-step path to a solution. Complicated contexts require additional expertise and judgment to make a decision. In Complex environments, cause and effect can only be deduced in retrospect; decisions are made through probing. Chaos is on the far end of the spectrum, where cause and effect can no longer be understood at the systemic level; how a decision affects outcomes can only be determined through experimentation. Confusion is at the center of the model, where it isn’t clear which domain the given problem is in.
-->

在明确的背景下，既定的最佳做法提供了一条容易遵循、逐步解决的途径。复杂的情况需要更多的专门知识和判断才能作出决定。在复杂环境下，因果关系只能通过回顾推论推论；决定是通过探究来作出的。混乱处于谱系的极端，系统层面无法再理解因果关系；决定如何影响结果只能通过实验来决定。问题所在领域不明。

<!-- English original
Ideally, we would like our production ecosystems to eventually fall into the Clear domain, or at least, the Complicated domain. However, the plethora of options, the complexity of interactions, and the need to experiment and explore rapidly often put production ecosystems into the Complex and sometimes even the Chaotic domain. Even worse, we often underestimate the inherent complexity of large distributed systems and end up in the Confusion domain.
-->

理想的情况是，我们希望我们的生产生态系统最终会落入 Clear 域，或者至少是复杂域。然而，选择的繁多，相互作用的复杂性，以及迅速进行实验和探索的必要性，往往将生产生态系统置于综合体，有时甚至 Chaotic 域。更糟糕的是，我们常常低估大分布式系统的内在复杂性，最终陷入了混沌领域。

<!-- English original
A goal for a <a id="ref-id2616"></a>production platform, therefore, is to manage and reduce the accidental complexity<sup><a id="ref-id2617-marker"></a>[10](#ref-id2617)</sup> of dealing with production, by moving the problems of interacting with, controlling, observing, and operating the production ecosystem from Chaotic to Complex to Complicated, and finally, to Clear.
-->

因此，一个<a id="ref-id2616"></a>生产平台的一个目标是管理和减少处理生产问题的意外复杂性<sup><a id="ref-id2617-marker"></a>[10](#ref-id2617)</sup>，办法是将生产生态系统的相互作用、控制、观察和操作问题从 Chaotic 转移到 Complex，最后转到 Clear。

<!-- English original
When a platform guides engineers in how to use the production environment, their decision-making process becomes clearer and easier. They can follow established templates and avoid failure-prone experimentation. The decreased need for developers to understand and make choices about how to configure a system in order for it to run effectively in production can sharply increase developer velocity and productivity, allowing developers to concentrate on their subject matter expertise rather than spending their time on what appears to be overhead.
-->

当一个平台指导工程师如何使用生产环境时，他们的决策过程会变得更加清晰和容易。它们可以遵循既定的模板，避免容易发生故障的实验。开发者了解和选择如何配置一个系统以便在生产中有效运行的需要减少，这可以大大提高开发者的速度和生产力，使开发者能够集中精力于主题专门知识，而不是把时间花在看似是间接费用上。

<!-- English original
Moving topics to a simpler domain <a id="ref-id2618"></a><a id="ref-id2619"></a>is a classic 90/10 problem: 10% of the problem accounts for 90% of the work. By moving the straightforward 90% of how to run in production to the Clear domain, we enable engineers to focus their effort on the remaining 10% that requires deep expertise to solve.<sup><a id="ref-id2620-marker"></a>[11](#ref-id2620)</sup>

> **Management Cybernetics and Systems Thinking**
>
> We can apply insights from <a id="ref-id2622"></a><a id="ref-id2623"></a><a id="ref-id2624"></a>management cybernetics<sup><a id="ref-id2625-marker"></a>[12](#ref-id2625)</sup> and systems thinking<sup><a id="ref-id2626-marker"></a>[13](#ref-id2626)</sup>—particularly how feedback loops and recursion affect a system over time—to organizations in order to understand how to more effectively build and change sociotechnical systems, including production platforms. Some topics that are worth exploring include:
>
> - [System dynamics](https://oreil.ly/nmvKw), a technique for modeling a complex system with causal loop diagrams, stock and flow diagrams, and simulations.
> - Meadows’s 12 leverage points to intervene in a system—particularly buffers, structure of stocks and flows, delays, feedback loops, and structure of information flows.<sup><a id="ref-id2627-marker"></a>[14](#ref-id2627)</sup> A system built without these leverage points is likely to be much harder to manage than one with leverage consciously designed.
> - Ashby’s [law of requisite variety](https://oreil.ly/iPb9z), stating that the controller of a system must have at least as many potential states as the system it controls.<sup><a id="ref-id2628-marker"></a>[15](#ref-id2628)</sup> Making a system less complex implies that its management can in turn be simpler, and those interacting with the system can do so more easily.
> - Bainbridge’s observation that, ironically, increased automation can worsen the burden on human operators when things go wrong.<sup><a id="ref-id2629-marker"></a>[16](#ref-id2629)</sup>
-->

将话题移动到一个更简单的域 <a id="ref-id2618"></a> <a id="ref-id2619"></a> 是一个经典的 90/10 问题：问题 10%占作品的 90%。通过将生产中直接运行的 90%的操作权转移到 Clear 域，我们使得工程师能够集中精力解决剩下的 10%需要深层专业知识来解决的问题。 <sup><a id="ref-id2620-marker"></a>[11](#ref-id2620)</sup>

> **网络网络和系统思维管理**
>
> 我们可以将<a id="ref-id2622"></a><a id="ref-id2623"></a><a id="ref-id2624"></a>管理网络内涵<sup><a id="ref-id2625-marker"></a>[12](#ref-id2625)</sup>和思考<sup><a id="ref-id2626-marker"></a>[13](#ref-id2626)</sup>的系统——特别是反馈循环和重复如何影响一个系统随时间推移——的见解应用到各组织，以便了解如何更有效地建立和改变社会技术系统，包括生产平台。值得探讨的一些专题包括：
>
> - [系统动态](https://oreil.ly/nmvKw)，一种以因果循环图，存量和流量图，模拟模拟的复杂系统建模技术。
> - 草原的 12 个杠杆点可以干预一个系统 — — 尤其是缓冲、股票和流量的结构、延迟、反馈循环和信息流量的结构。<sup><a id="ref-id2627-marker"></a>[14](#ref-id2627)</sup> 没有这些杠杆点的系统可能比有意识地设计杠杆的系统更难管理。
> - 阿什比的[必要种类的法律](https://oreil.ly/iPb9z)，他表示系统控制器必须至少拥有与其所控制的系统一样多的潜在状态。<sup><a id="ref-id2628-marker"></a>[15](#ref-id2628)</sup> 使系统更不复杂意味着其管理可以更简单，而那些与系统互动的人可以更容易地做到这一点。
> - Bainbridge 认为，讽刺的是，当事情出错时，自动化的增强会加重人类操作人员的负担。<sup><a id="ref-id2629-marker"></a>[16](#ref-id2629)</sup>

<!-- English original
<a id="ref-ch18_abstractions_and_coupling"></a>
-->

<a id="ref-ch18_abstractions_and_coupling"></a>

<!-- English original
<a id="sec-7"></a>
-->

<a id="sec-7"></a>

<!-- English original
### Abstractions and Coupling
-->

### 抽象与耦合

<!-- English original
Two of the technical tools <a id="ref-id2630"></a><a id="ref-id2631"></a><a id="ref-id2632"></a>we use in building a platform are abstractions and coupling.<sup><a id="ref-id2633-marker"></a>[17](#ref-id2633)</sup> These allow us to build a flexible platform out of simple, well-defined parts put together in coherent ways that make sense for the platform’s users.
-->

建造平台时使用的技术工具有两个<a id="ref-id2630"></a><a id="ref-id2631"></a><a id="ref-id2632"></a>是抽象的和结合的。<sup><a id="ref-id2633-marker"></a>[17](#ref-id2633)</sup> 这些让我们能够用简单、定义清晰的部件来构建一个灵活的平台，这些部件以一致的方式组合起来，使平台的用户有道理。

<!-- English original
*Coupling* refers to how distinct components or systems are connected and interact. Examples include making an RPC call from one service to another, or writing and then reading state from a shared database. This lets us build larger and more complex systems by composing pieces with smaller scope. However, unlimited freedom in coupling leads to systems that are difficult to reason about and have nonobvious relationships between components.
-->

*组合* 指不同的组件或系统是如何连接和相互作用的。例子包括从一个服务到另一个服务进行 RPC 呼叫，或者写作，然后从共享数据库读取状态。这使得我们通过编织范围较小的片段来构建更大和更复杂的系统。然而，在结合中无限的自由导致难以解释且各组成部分之间有非明显关系的系统。

<!-- English original
*Abstractions* help us encapsulate complexity within a system; only those responsible for maintaining the abstraction need to understand what lies behind it. For instance, Google’s Borg cluster operating system handles job scheduling and task placement, so that its users can specify their jobs’ resource and redundancy needs without having to identify specific machines to run on or manually restart tasks if they fail or need to be updated to a new version.<sup><a id="ref-id2634-marker"></a>[18](#ref-id2634)</sup> This abstraction hides the underlying implementation details by default (although users can still see them if needed), simplifying the mental model users must maintain to successfully use the system.
-->

*抽象* 帮助我们将复杂性囊括在一个系统中；只有那些负责保持抽象的人需要了解它背后的内在因素。举个例子，Google Borg 组操作系统处理工作时间安排和任务布置，以便用户可以指定其工作的资源和冗余需求，而无需确定在失败或需要更新到新版本时需要运行或手动重启的特定机器。 <sup><a id="ref-id2634-marker"></a>[18](#ref-id2634)</sup> 此抽象默认隐藏了基本的执行细节（虽然用户在需要时仍可以看到它们），简化心理模型用户必须保持，以便成功使用该系统。

<!-- English original
<a id="sec-8"></a>
-->

<a id="sec-8"></a>

<!-- English original
### Control: Direct and Indirect
-->

### 直接控制与间接控制

<!-- English original
Gardeners can shape what’s in a garden by intervening in two ways:

- Directly, by<a id="ref-id2635"></a> acting on the garden—removing a weed, planting a tree in a precise spot described on the plan, or pruning a hedge
- Indirectly, by creating the conditions for the garden to grow in a particular way—improving the soil, ensuring there’s an adequate water supply, or encouraging pollinators with attractive flowers
-->

园丁可以通过两种方式来塑造花园里的东西：

- 直接通过<a id="ref-id2635"></a>在花园上行动——摘除杂草，在计划中描述的精确位置植树，或者在树篱上修剪树篱。
- 间接地，通过为花园以特定方式生长创造条件——改善土壤，确保有足够的供水，或者鼓励花卉吸引的授粉者。

<!-- English original
The two modes differ in the degrees of precision and effort needed to achieve a given outcome: you can’t guarantee that bees and butterflies will come to your garden, but you can make it more likely that they will do so. Similarly, while you may be able to shape a garden pond more precisely with a child’s sand shovel, it will take much more effort than using a backhoe.
-->

两种模式在达到特定结果所需的精确度和努力度上有所不同：你不能保证蜜蜂和蝴蝶会来到你的花园，但你可以让它们更有可能这样做。类似地，虽然你可能用一个孩子的沙铲来更精确地塑造一个花园池，但比使用回蹄要费很多功夫。

<!-- English original
In the same way, we can both directly and indirectly affect our production platform. For instance, as a direct control, we can configure a service to run with our desired level of task redundancy, and the platform will update it accordingly. Or, as an indirect control, we can write a policy that all services running in production must have a responsible owner with a suitable on-call rotation and record that information in a central database. Over time, though, we’ll inevitably end up with many services for which the information is out of date, due to organizational changes—let alone the services for which it was never entered in the first place, for whatever reason. We can try to remedy this *drift* by periodically auditing the state of production against the database. However, this will require significant manual effort, and once the audit is complete, drifting will start again.
-->

同样，我们也可以直接和间接地影响我们的生产平台。例如，作为一个直接控制，我们可以配置一个服务，以我们所期望的任务冗余水平运行，而平台将相应更新。或者，作为一个间接控制，我们可以写一个政策，所有在生产中运行的服务都必须有一个负责任的拥有者，并有一个合适的轮值，并将这些信息记录在一个中央数据库中。未来，我们必然会因为组织变化而失去许多资讯服务，我们可以通过定期对照数据库对生产状况进行审计来弥补这种情况*漂移（ 漂移 ）*。然而，这将需要大量人工努力，一旦审计完成，漂移将重新开始。

<!-- English original
The obvious, albeit potentially expensive, alternative is to automate. Automatically checking and enforcing a platform’s rules means that we don’t need to intervene directly. We can start by verifying, when we start running a job that receives user-facing traffic, that an on-call rotation exists. We can then check the rotation’s properties: Are there people in the rotation? Does its alert routing and escalation configuration meet our standards? And so on.
-->

显而易见，尽管可能费用高昂，但替代办法是自动化。自动检查和执行平台规则意味着我们不需要直接干预。我们可以从核实开始，当我们开始运行一个接收用户-faced 流量的工作时，来验证一个轮值是否存在。然后我们可以检查旋转的属性：旋转中是否有人？告警 路线和升级配置是否符合我们的标准？及诸众生。

<!-- English original
<a id="sec-9"></a>
-->

<a id="sec-9"></a>

<!-- English original
### Choices and Cognitive Load
-->

### 选择与认知负荷

<!-- English original
Setting strong defaults and <a id="ref-id2636"></a>bounding choices in production reduces cognitive load by reducing the number of decisions users of your production platform need to understand and make. Limiting the acceptable languages and dependencies in your environment, for instance, allows you to concentrate on better supporting the preferred set, increases interoperability between systems, and reduces the degree of unfamiliarity that a developer may encounter when working with a new-to-them service—though at the cost of reducing flexibility. This consistency enables engineer mobility and makes it easier to move services between teams. The latter is especially important to SRE because onboarding a new service that uses very different technical choices from the services SREs already support can quickly lead to cognitive overload.
-->

设定强烈的默认和<a id="ref-id2636"></a> 限定生产选择通过减少你生产平台用户需要理解和做出的决定数量来减少认知负荷。例如，限制环境可接受的语言和依赖性，可以使你集中精力更好地支持首选的套件，增加系统之间的互操作性，并降低开发者在使用新到新服务时可能遇到的不熟悉程度，尽管这样做的代价是降低了灵活性。这种一致性使工程师能够调动，并更容易在各团队之间调动服务。后者对 SRE 尤其重要，因为登上使用与服务截然不同的技术选择的新服务 SRE 已经支持，可以很快导致认知超载。

<!-- English original
Setting and enforcing a policy—ideally automatically—means that less intervention is needed. When every option is on the table, every decision requires a thorough review. This takes time and effort, can lead to unnecessary conflict, and, most importantly, increases cognitive load. When you need to [bikeshed every small choice](https://bikeshed.org), you risk missing the bigger picture. Setting a policy for available options frees up cognitive bandwidth to discuss the more subtle and complex implications specific to the service at hand and its business domain. It can be very valuable to institute a sensible and safe default, so that there’s no need to consult an expert in straightforward cases. Instead of spending time arguing about which monitoring tool should be used and how it should be configured, teams can invest that time in discussing which SLOs make sense for the service and how that impacts its architectural design. Removing unnecessary choices uplevels the work.
-->

制定和执行一项政策——理想地自动地——意味着需要较少的干预。当每个选项都摆在桌面上时，每个决定都需要彻底审查。这需要时间和精力，可能导致不必要的冲突，最重要的是，增加认知负荷。当你需要[骑自行车，每个小选择](https://bikeshed.org)，你冒着错过大局的风险。为现有选项制定政策，释放认知带宽，讨论当前服务及其业务领域特有的更微妙和复杂的影响。建立合理安全的默认机制可能非常有价值，工作队可以花时间讨论 SLO 对服务有何意义，以及它如何影响其建筑设计，而不是花时间争论应使用何种监控工具以及如何配置。移除不必要的选择，提升工作水平。

<!-- English original
Of course, no platform can or should fully eliminate choice. Different systems have different needs, and a one-size-fits-everyone approach will not work for anyone. The goal isn’t to prevent people from making choices altogether; it’s to keep the impact from suboptimal choices at a tolerable level.
-->

当然，任何平台都无法或应当完全取消选择。不同的系统有不同的需要，而一种一刀切的做法对任何人都行不通。目标不是阻止人们作出完全的选择；而是将影响保持在一个可容忍的层面上，不让作出不理想的选择。

<!-- English original
Strong defaults make sense where deep expertise and careful consideration are needed to justify choosing something else—for instance, most services probably want to use your default JVM tuning, but there may be some services with distinct needs that should use other settings. In other cases, presenting a small menu of options is more appropriate—for instance, whether a database should be located within a region, across a continent, or globally. Remove options outright when their downsides heavily outweigh the benefits of offering a choice.
-->

强烈的缺省现象是合理的，因为需要深入的专业知识和仔细的考虑来证明选择其他事物是正当的——例如，大多数服务可能想要使用你的缺省 JVM 调试，但可能有一些具有不同需求的服务应该使用其他设置。在其他情况下，提出一个小的选项菜单更为合适——例如，数据库是应该在某一区域、跨一个大陆还是在全球建立。选择的不利面大大超过提供选择的好处时，直接取消选择。

<!-- English original
<a id="sec-10"></a>
-->

<a id="sec-10"></a>

<!-- English original
### Incentives Rule Everything Around Us
-->

### 激励机制如何影响一切

<!-- English original
Nobody will use your <a id="ref-id2637"></a>production platform or follow your platform policy just because *you* think that it’s a good idea. People are driven by incentives. Your platform needs to align with their incentives, or it won’t be successful.
-->

没人会用你的<a id="ref-id2637"></a>生产平台或遵循平台政策，原因*来，你来*认为这是一个好主意。人们受到激励。也不可能成功。

<!-- English original
A naive approach might be to set a policy and threaten punishment for anyone who doesn’t comply. Avoiding punishment is indeed an incentive, but this strategy usually comes at the cost of organizational pushback or people actively trying to game the system. It’s generally unproductive and unsustainable.
-->

可能天真的做法是制定政策，避免惩罚确实是一种激励，但这种策略通常以组织推倒或人们积极试图玩弄这个系统为代价。通常，

<!-- English original
It’s much better to make it easy and obviously beneficial to follow good production practices. When engineers see clear benefits from following a platform policy or using a platform, such as reduced operational toil or fewer outages, they will do so willingly—especially if it’s straightforward.
-->

更应该让生产方法简单、明显有益。当工程师们看到遵循平台政策或使用平台，如减少运行琐务或更少服务中断，他们就会乐意这样做——特别是如果它直截了当的话。

<!-- English original
If your platform reduces the implementation cost of a service or the cognitive load of dealing with the infrastructure, engineers are much more likely to adopt it. This creates a positive feedback loop: things that are easy to use will be used more often and eventually become the norm, while things that are hard to use will be avoided and eventually abandoned.
-->

如果你的平台降低了服务的执行成本或者降低了处理基础设施的认知负荷工程师们更有可能采用它这创造了一个积极的反馈循环：容易使用的东西会被更多使用并最终成为规范，而难以使用的东西则会被避免并最终被抛弃。

<!-- English original
As Daria Barteneva notes, “SRE’s job is to change the game so the good outcome becomes the rational one.”<sup><a id="ref-id2638-marker"></a>[19](#ref-id2638)</sup>
-->

正如 Daria Barteneva 指出的，“SRE 工作是改变游戏，使好的结果成为理性的结果。” <sup><a id="ref-id2638-marker"></a>[19](#ref-id2638)</sup>

<!-- English original
<a id="sec-11"></a>
-->

<a id="sec-11"></a>

<!-- English original
### Paths and Guardrails
-->

### 路径与防护措施

<!-- English original
Gardens often have paths. Some are paved and easy to follow, intended for getting visitors from one place to another quickly. Others are winding and scenic: perhaps a rough dirt trail they can walk along to enjoy the journey or a view. There might even be paths intended not for visitors but for the garden’s maintainers—for example, to allow them to reach the middle of a large flower bed or to access storage spaces.
-->

花园往往有道路。有些是铺面的，容易跟踪，目的是让游客从一个地方迅速到另一个地方。其他人则风风雨雨，也许是一条粗糙的泥土路，甚至可能不会有道路供游客使用，而是供花园的维护者使用，例如，允许他们到达大花床中间或进入储藏空间。

<!-- English original
A *desire path* is a route that people want to take; it’s often shorter or apparently easier to follow than the officially provided routes. Designers sometimes regularize these informal, user-created routes to make them supported features of the landscape. In a production platform, desire paths often arise as tacit knowledge shared informally by developers and users about how to develop and configure systems. However, platform engineers can create *golden paths*, intended <a id="ref-gldnpthwrkflws"></a>to make it easy and obvious how to do something.
-->

A*欲望路径*是人们想要走的路线；它往往比官方提供的路线短或明显容易走。设计者有时会将这些非正式的，用户创建的路线规范化，使其成为景色的支持特征。在生产平台上，欲望路径常常是开发者和用户非正式分享的关于如何开发和配置系统的隐性知识。然而，平台工程师可以创建*黄金路径*，意图是<a id="ref-gldnpthwrkflws"></a>，以让它容易和明显地如何做一些事情。

<!-- English original
A [golden path](https://oreil.ly/OmOIe) consists of a well-supported template for a common workflow and its supporting documentation. The process to get started is self-service and on-demand. An engineer who wants to use the template can start right away, without seeking permission from others or having to do extensive research.
-->

A [黄金路径](https://oreil.ly/OmOIe) 由一个支持良好的通用工作流程模板及其辅助文件组成。开始的过程是自助和点播。想要使用模板的工程师可以马上开始，无需征求他人许可，或必须进行广泛的研究。

<!-- English original
Golden paths can exist for many use cases. Typical examples include a CI/CD pipeline or monitoring and alerting templates. Because such paths implement an organization’s specific needs and institutional knowledge, no two will look exactly alike.
-->

黄金路径可以存在很多使用的案例。典型的例子包括一个 CI/CD 管道或监控以及告警模板。由于这种途径满足了一个组织的具体需要和机构知识，因此没有两种途径完全相同。

<!-- English original
Golden paths are opinionated: they provide clear instructions on how to complete the task at hand. They reduce the cognitive load on the user by providing an abstraction layer on top of the infrastructure that exposes only the decisions the user actually has to make. That abstraction must always be transparent and not hide the underlying infrastructure, however, because at some point the user may need to fully understand how to maintain, optimize, and debug the infrastructure. The smaller the gap between these two layers, the easier the transition.
-->

金色路径被评论：它们就如何完成手头的任务提供了明确的指示。它们通过在基础设施上提供抽象层来减少用户的认知负荷，这些层只暴露用户实际必须做出的决定。然而，这种抽象必须始终透明，不能掩盖基本的基础设施，因为用户有时可能需要充分了解如何维护、优化和调试基础设施。这两个层间的差距越小，过渡就越容易。

<!-- English original
Golden paths provide clear incentives for developers. They make it a lot easier to get started and reduce the risk of mistakes—doing something wrong in a domain that they may not fully understand—yet they do not impede eventually mastering the infrastructure. Golden paths are also desirable for SREs, because they foster consistency across services, which facilitates onboarding, maintenance, and troubleshooting. They provide an incentive for central governance teams as well, because they provide a central place to update best practice guidance. Additionally, the consistency among services that use golden paths simplifies rolling out large-scale changes across the existing ecosystem when a policy changes.
-->

金色路径为开发者提供了明确的激励。也让错误的发生更容易，黄金路径对于 SRE 也是可取的，因为它们促进各种服务的一致性，这有利于登机、维护和排除故障。它们也鼓励中央治理团队，因为它们为更新最佳做法指导提供了中心位置。此外，使用金色道路的服务的一致性简化了政策改变时在现有的生态系统中展开大规模变化。

<!-- English original
Sometimes you want people *not* to go somewhere in a garden—perhaps it would be unsafe, like at a cliff’s edge, or it would undermine the value of the space (say, if people inadvertently stepped in a flowerbed or eroded the soil). There are a range of tools, from indirect to direct, available for this, including:

- Subtly designing the landscape to draw attention toward certain aspects while deemphasizing others<sup><a id="ref-id2639-marker"></a>[20](#ref-id2639)</sup>
- Posting signs directing users to their next destination or warning against entering off-limits spaces
- Using short ornamental fences to demarcate flowerbeds or tall guardrails to make it clear that going farther is unsafe
-->

有时你希望人们*不详*在花园中某处去，也许这不安全，比如在悬崖边，或者会破坏空间的价值（比如，如果人们无意中踩在花床里或者侵蚀土壤的话 ）。现有各种工具，从间接到直接，可以用于此，包括：

- 暗中设计景观，以引起人们注意某些方面，同时将其他方面视为强调<sup><a id="ref-id2639-marker"></a>[20](#ref-id2639)</sup>
- 张贴指示用户前往下一个目的地的标志或警告不得进入禁区空间
- 利用短的装饰围栏来划定花床或高高的护栏，以表明走远路不安全

<!-- English original
These have clear parallels in a production platform environment, where tools include:

- Golden paths and antipaths (with corresponding documentation)
- Hints and warnings delivered in the IDE as code is being written
- Warnings delivered at compile time or runtime, advising about suboptimal but not unsafe conditions
- Errors delivered at compile time <a id="ref-id2640"></a>or runtime, explicitly preventing unsafe behaviors
-->

这些在生产平台环境中有明显的相似之处，其中的工具包括：

- 黄金路径和反路径（附相应文件）
- IDE 中发出的提示和警告作为代码正在写入中
- 在编译时间或运行时间发出警告，告知不理想但并非不安全的条件
- 编译时<a id="ref-id2640"></a>或运行时交付错误，明确防止不安全行为

<!-- English original
<a id="sec-12"></a>
-->

<a id="sec-12"></a>

<!-- English original
### Exceptions
-->

### 例外情况

<!-- English original
A production platform <a id="ref-prodplat_manexcpts"></a>creates common solutions for common problems. The best ones cover a wide variety of use cases, but none is likely to meet *every* need within an organization. There will always be a long tail of rare and exceptional cases that are entirely justified but fall outside the common case.
-->

一个生产平台<a id="ref-prodplat_manexcpts"></a>为共同的问题创造了共同的解决办法。最好的方案涵盖各种使用情况，但任何方案都不可能满足*每隔一段时间*组织内部的需要。极少数例外案件将永远存在，它们完全有理由，但却不属于普通案件的范围。

<!-- English original
Sometimes an edge case may simply be a use case that the platform designers have overlooked. Sometimes a given service needs advanced features for technical or business reasons that are outside the scope of the platform. Sometimes refactoring an existing service to fully conform with the platform would be prohibitively expensive. Sometimes a new project takes an innovative approach or uses a new technology that the platform does not (yet) support.
-->

有时边框可能只是平台设计者忽略的用途案例。有时，某服务由于技术或业务原因需要高级功能，而这些功能不在平台的范围之内。有时，重新设计现有服务以完全符合平台要求，费用太高，令人望而却步。有时，一个新项目采取创新方法，或使用平台不（仍然）支持的新技术。

<!-- English original
If your platform is not able to accommodate these exceptions, adoption may suffer, undermining its value proposition. And if you compel the organization to use the platform, engineers may be forced to create technical debt to work around its limitations—or, worse, find themselves unable to meet legitimate business needs.
-->

如果您的平台无法适应这些例外，收养可能会受到影响，损害其价值主张。如果你强迫组织使用平台，工程师可能会被迫创建技术债务 来围绕其局限性开展工作，或者更糟的是，发现自己无法满足合法的商业需求。

<!-- English original
Therefore, you need *escape hatches* for <a id="ref-id2641"></a>legitimate use cases that fall outside the platform’s general guidance. In the simplest case, all you need to provide is a mechanism to override platform defaults or access infrastructure features that are usually hidden behind the platform abstraction. In these situations, a transparent platform abstraction that does not obscure the underlying infrastructure is a huge advantage.
-->

因此，对于<a id="ref-id2641"></a> 平台一般指导之外的合法使用案例，您需要*逃生舱门*。最简单的情况下，你只需要提供一种机制来推翻平台默认或访问通常隐藏在平台抽象后面的基础设施特征。在这种情况下，一个透明的平台抽象，不遮掩基本的基础设施，是一个巨大的优势。

<!-- English original
Similarly, you may need to use infrastructure, tools, or technologies that are outside the platform’s scope or recommendations—for example, a different data management system or CI/CD tool. These cases should be rare, but the broader and more complex the business needs of your organization, the more likely it is that these exceptions will come up. A technical need may be driven by the business domain, such as requiring a graph database when your platform only supports relational and NoSQL databases, or the engineers might want to try some new and promising tool or technology, such as a new programming language.
-->

同样，你可能需要使用平台范围或建议之外的基础设施、工具或技术——例如，不同的数据管理系统或 CI/CD 工具。这些情况应该很少见，但贵组织的业务需要越广泛，越复杂，就越有可能出现这些例外。技术需求可能由业务领域驱动，比如当您的平台只支持关系和 NoSQL 数据库时，需要一个图表数据库，或者工程师可能想要尝试一些新的，有希望的工具或技术，比如新的编程语言。

<!-- English original
There’s a fundamental trade-off here. On the one hand, allowing too much variety and too many exceptions creates unnecessary complexity and inconsistency in the form of costly technical debt. On the other hand, a too-restrictive environment impedes developer productivity and business velocity while encouraging a different kind of technical debt in the form of workarounds.
-->

根本的权衡是存在的。一方面，允许过多的种类和过多的例外，造成了不必要的复杂和不连贯，其形式代价高昂技术债务。另一方面，过于限制性的环境阻碍了开发者的生产力和商业速度，同时鼓励另一种类型的技术债务，形式是工作变通。

<!-- English original
The challenge is to distinguish necessary and justified exceptions from unnecessary and potentially damaging deviations. Exceptions that are noncritical and easily reversible, like overriding default configuration settings, should be self-service. For higher-stakes exceptions, like using a new technology that does not integrate with the platform, a human review process is recommended. The approvers for these kinds of exceptions should be chosen by those organizationally responsible for prioritizing and staffing the work needed to address the risks such exceptions could raise, based on the severity of the objection. When the impact is local and limited, the local technical leadership can decide. When the risk to reliability, security, or future cost is substantial, approval from a central team of experts may be required. It is critical to keep an eye on the process overhead this introduces, because in some cases it can outweigh both the value of the exception itself as well as the benefits of consistency the policy seeks to achieve.
-->

挑战在于区分必要和正当的例外与不必要的和可能有害的偏离。非关键且易于逆转的例外，如压倒性的默认配置设置，应该是自我服务。对于高考例外，如使用与平台不融合的新技术，建议采用人文审查程序。此类例外的核准人应由负责优先安排和配备所需人员的组织负责者根据反对的严重程度选择，以处理此类例外可能带来的风险。当影响是局部的，也是有限的，地方技术领导可以决定。如果可靠性、安全性或未来成本的风险很大，可能需要一个中央专家团队的批准。务必要注意由此引起的管理过程，因为在某些情况下，它可能超过例外本身的价值以及政策力求实现的连贯性的好处。

<!-- English original
In any case, you should be able to identify and enumerate existing exceptions. This allows you to understand how widespread a particular type of exception is and to track efforts to migrate unnecessary or excessive exemptions back to compliant usage—for example, through centrally driven large-scale changes. This provides an important feedback loop to identify shortcomings in the platform, detect <a id="ref-id2642"></a>misuse, and guide its future development.
-->

无论如何，你应当能够识别和列举现有的例外情况。这使你能够了解某一类例外是多么广泛，并跟踪为将不必要的或过度的豁免重新回到符合要求的用途而做出的努力——例如通过中央驱动的大规模改变。这为找出平台的缺点，发现<a id="ref-id2642"></a>滥用，以及指导其未来发展提供了重要的反馈循环。

<!-- English original
<a id="sec-13"></a>
-->

<a id="sec-13"></a>

<!-- English original
### Feedback
-->

### 反馈

<!-- English original
Building a production<a id="ref-prodplat_usrpers_manfedbk"></a><a id="ref-fdbk_prodpltusr"></a> platform, at its core, involves treating the production environment like a product. As with any product development, feedback loops are essential to success. There are essentially three different user personas for a platform: the developer, the operator, and the end user.
-->

构建一个生产<a id="ref-prodplat_usrpers_manfedbk"></a><a id="ref-fdbk_prodpltusr"></a>平台，其核心是将生产环境作为产品对待。与任何产品开发一样，反馈循环对于成功至关重要。一个平台基本上有三个不同的用户人物：开发者，操作者，以及终端用户。

<!-- English original
For the developer, ease of adoption, velocity, and maintenance are the most important goals. Adoption (and attrition) are often directly measurable, but they do not necessarily provide good insights into the why. Velocity and maintenance are much harder to measure. Focus groups and surveys can help to bridge these gaps. A combination of quantitative and qualitative measures usually works best. As mentioned in the previous section, counting exceptions is another tool to assess the platform’s internal product-market fit. It’s also important to measure the cost to developers, such as onboarding time or the size and complexity of required boilerplate configuration.
-->

对开发者来说，方便的采用，速度，和维护是最重要的目标。收养（和自然减员）往往可以直接衡量，但不一定能很好地了解原因。速度和维护是衡量困难得多的。重点团队和调查有助于弥补这些差距。定量和定性措施的结合通常最有效。如上一节所述，计算例外是评估平台内部产品市场是否适合的另一个工具。也有必要衡量开发者的成本，如登机时间或所需锅炉板配置的大小和复杂程度。

<!-- English original
If developers are creating their own informal desire paths through your production environment, it’s worth asking why they’re doing so. Which use cases aren’t being fully met by the environment? Is there something you need to add or change?
-->

开发商若透过你创造自己的非正式欲望路径生产环境，环境无法完全满足哪些情况？你需要补充什么还是改变什么？

<!-- English original
For the operators, who could be pure system operators, SREs, or developers, the cognitive load, toil, and operability of the platform are key. Cognitive load is hard to measure, but the amount of training needed or the number of services an operations team can support in parallel are reasonable proxies. Toil can be approximated through metrics such as hours spent on operations, ticket and alert volume, the number of manual operations in production, and the number of manual configuration or infrastructure changes. Self-reported operator satisfaction, for example, through customer satisfaction (CSAT) surveys, is another important metric.
-->

对于操作者来说，他们可能是纯系统操作者，SRE，或开发者，认知负载，琐务，平台的可操作性是关键。认知负荷难以衡量，但需要的培训数量或一个行动队可以并行支持的服务数量是合理的代用。琐务可以通过诸如运行时数，票价和告警量，生产中人工操作的次数，以及人工配置或基础设施变化的次数等计量来进行近似。自我报告的经营者满意度，例如通过客户满意度（CSAT）调查，是另一个重要的衡量标准。

<!-- English original
Both the developer and operator experience are examples of engineering productivity. Google has published its approach to measuring engineering productivity in more detail elsewhere.<sup><a id="ref-id2643-marker"></a>[21](#ref-id2643)</sup>
-->

开发者和运营者的经验都是工程生产力的范例。Google 其他地方也公布了其衡量工程生产力的更详细方法。 <sup><a id="ref-id2643-marker"></a>[21](#ref-id2643)</sup>

<!-- English original
The final persona is the end user (or, more generally, the business side of things). They care about the reliability, velocity, and efficiency of the services that run on the platform. For reliability, SLOs are the tool of choice for most SREs. Sometimes, the number of incidents and total incident time can also be worthwhile metrics;<sup><a id="ref-id2644-marker"></a>[22](#ref-id2644)</sup> it matters how often you get paged and how long you’re firefighting. Velocity can be measured by deployment frequency and lead time for changes, which are part of the widely used [DORA metrics](https://dora.dev). Efficiency is less directly visible to the end user, but it matters because it impacts the machine resource cost, which in turn affects the cost of the service. Unfortunately, it’s very difficult to measure the value of problems and crises averted; use proxies to get reasonable estimates for decision makers.
-->

最终人物 a 是终端用户（或更一般地是事物的商业方面）。他们关心运行在平台上服务的可靠性，速度和效率。对于可靠性来说，SLO 是大多数 SRE 选择的工具。有时，事件数量和事件时间总数也可以是值得衡量的；<sup><a id="ref-id2644-marker"></a>[22](#ref-id2644)</sup> 重要的是你被呼叫的次数和消防时间。速度可以用部署频率和变化的准备时间来测量，这些变化是广泛使用[DORA 度量衡](https://dora.dev)的一部分。最终用户不太能直接看到效率，但效率很重要，因为它影响到机器资源成本，而这又影响到服务成本。不幸的是，很难衡量所避免的问题和危机的价值；用代理人来为决策者获取合理的估计。

<!-- English original
As we know from Agile development, short and frequent feedback loops are critical to building successful products. A great way of infusing firsthand experience from the developer and operator personas into the development of the production platform is to involve SREs, who might either serve as advisors (see [“Spotify’s Distributed Reliability Engagement Model”](06-Organizational-Structures-for-SRE.md#ref-ch06_spotify_s_distributed_reliability_engagement_model)) or become platform engineers themselves. It is important that they know the breadth of platform use cases from the customer’s perspective and that this experience is recent; otherwise, you risk your platform slowly drifting away from the needs of <a id="ref-id2645"></a><a id="ref-id2646"></a>its users.
-->

我们从 Agile 开发中知道，短而频繁的反馈循环对于成功产品建设至关重要。将开发者和操作者个人的第一手经验融入生产平台开发的一个大办法就是让 SRE 参与，他们可能要么担任顾问（见[" 分布式可靠性参与模式 "](06-organizational-structures-for-sre.md#ref-ch06_spotify_s_distributed_reliability_engagement_model)），要么自己成为平台工程师。重要的是，他们要知道从客户角度使用案件的范围，而且这种经历是最近才发生的；否则，你就会冒着你的平台慢慢地偏离其用户<a id="ref-id2645"></a><a id="ref-id2646"></a>的需要的风险。

<!-- English original
<a id="sec-14"></a>
-->

<a id="sec-14"></a>

<!-- English original
### From Gardens to Ecosystems
-->

### 从花园到生态系统

<!-- English original
Some platforms are too large and complex to be likened to small gardens that are capable of being seen and understood in their entirety.<sup><a id="ref-id2647-marker"></a>[23](#ref-id2647)</sup> In fact, we would venture that most production platforms likely fall into this category. Instead, we should think of them as *ecosystems*—too unwieldy and with too many interrelations and interdependencies to be thoroughly *understood* in any sensible meaning of the term. Rather than a gardener, a platform engineer in such an environment is perhaps better likened to a forester or a reclamation scientist: a practitioner with an understanding of many parts of the ecosystem they’re responsible for, and a healthy respect for the emergent properties within it.
-->

一些平台太大，复杂，无法比拟成能够被整体看到和理解的小花园。<sup><a id="ref-id2647-marker"></a>[23](#ref-id2647)</sup> 事实上，我们冒着风险，大多数生产平台都可能属于这一类别。相反，我们应该把它们看作是*生态系统*——太不灵巧，而且相互关系和相互依存性太多，不能完全作为*懂了吗？*这一术语的任何合理含义。与其说是园丁，不如说是这样的环境中的平台工程师，不如说是学前科学家或复垦科学家：了解他们所负责的生态系统许多部分的实践者，以及对其内部新兴特性的健康尊重。

<!-- English original
A critical question is how we can tell whether a garden or an ecosystem—whether botanic or synthetic—is healthy. In a garden, we might look at whether the plants are brown or wilted, whether there are weeds popping up,<sup><a id="ref-id2648-marker"></a>[24](#ref-id2648)</sup> or whether some plants are overgrown and casting too much shade on others.
-->

一个关键问题是，我们如何判断花园或生态系统——无论是植物还是合成——是否健康。在花园里，我们也许可以看看植物是棕色还是枯萎，是否有杂草涌出，<sup><a id="ref-id2648-marker"></a>[24](#ref-id2648)</sup> 或者有些植物是否过度生长，给其他植物投下太多的阴影。

<!-- English original
Think about what <a id="ref-id2649"></a>indicators can tell you whether your users want to use your platform, whether they’re happy doing so, and whether they’re productive in the process. Can you survey your platform’s users to find out how often they need to seek an exception or find that there’s something they want to do that the platform won’t let them do? Can you measure how long it takes them to do routine tasks,<sup><a id="ref-id2650-marker"></a>[25](#ref-id2650)</sup> like starting a job on the platform, and track how those measures change over time as you evolve the platform? Take the data collected from both the platform and its users into account: they are complementary, and you won’t have a full understanding of your platform’s health without both.
-->

想想什么<a id="ref-id2649"></a>指标可以告诉你用户是否想要使用你的平台，他们是否乐意这样做，以及他们是否在进程中有所作为。能否调查一下您的平台用户，以了解他们需要多久寻求例外，或是发现他们想做的事情，你能测量他们做例行工作需要多长时间，<sup><a id="ref-id2650-marker"></a>[25](#ref-id2650)</sup> 比如在平台上开始工作，并跟踪这些措施如何随着时间推移而变化？将平台及其用户收集的数据考虑在内：它们是互补的，没有两者，你就无法充分了解平台的健康。

<!-- English original
<a id="sec-15"></a>
-->

<a id="sec-15"></a>

<!-- English original
## Platforms as Ecosystems
-->

## 把平台看作生态系统

<!-- English original
A key theme in <a id="ref-id2651"></a><a id="ref-id2652"></a>DevOps is “shifting left”<sup><a id="ref-id2653-marker"></a>[26](#ref-id2653)</sup>—addressing quality attributes such as reliability, security, and testability early in the software development lifecycle, to reduce the cost of identifying and remediating issues after a system has been designed and code written or deployed. While this can help lower the total cost of developing and operating a system, it is often the case that those responsible for designing and building the system must become experts in these domains, or at least consult with other domain experts, such as SREs. This introduces a scaling bottleneck that may well be intractable.<sup><a id="ref-id2654-marker"></a>[27](#ref-id2654)</sup>
-->

<a id="ref-id2651"></a> <a id="ref-id2652"></a> DevOps 中的一个关键主题是"左转" <sup><a id="ref-id2653-marker"></a>[26](#ref-id2653)</sup>——在软件开发生命周期早期解决可靠性，安全性和可测试性等质量属性，以减少在系统设计及编成或部署代码后发现和补救问题的成本。虽然这可以帮助降低开发和运行一个系统的总成本，但负责设计和建设该系统的人往往必须成为这些领域的专家，或者至少与其他领域专家协商，例如 SRE。这就带来了一个可能难以克服的缩放瓶颈。<sup><a id="ref-id2654-marker"></a>[27](#ref-id2654)</sup>

<!-- English original
<a id="sec-16"></a>
-->

<a id="sec-16"></a>

<!-- English original
### Shifting Left and Shifting Down
-->

### 左移与下移

<!-- English original
Rather than<a id="ref-id2655"></a> requiring every developer team to become proficient in every domain, we can factor out common design patterns and requirements so that they are addressed by domain experts, and everyone else can reuse those capabilities in their own systems. You can think of this as similar to using shared software libraries instead of having each team write its own string-handling routines. We call the process of embedding capabilities such as reliability into platforms [“shifting down”](https://oreil.ly/ovgbj). As shown in [Figure 18-1](#ref-ch18_fig01), it enables SRE teams to scale their impact across a much wider area.
-->

与其<a id="ref-id2655"></a>要求每个开发团队在每一个领域都具备熟练能力，不如考虑出共同的设计模式和要求，以便由域专家解决，其他人都可以在自己的系统中重新使用这些能力。你可以认为这与使用共享软件库类似，而不是让每个团队自己写出字符串处理程序。我们称将可靠性等能力嵌入平台的过程[“向下转移”](https://oreil.ly/ovgbj)。如[图 18-1](#ref-ch18_fig01)所示，它使 SRE 个团队能够将其影响扩大到一个更广阔的地区。

<!-- English original
<a id="ref-ch18_fig01"></a>
![Diagram illustrating "shifting down" by showing how feature development and quality assurance transition between feature development and platform engineering stages.](assets/sre2_1801.png)
-->

<a id="ref-ch18_fig01"></a>
![图表通过显示特征开发与平台工程阶段之间的特征开发和质量保证过渡，来说明"向下转移"。](assets/sre2_1801.png)

<!-- English original
**Figure 18-1. Shifting down**
-->

**图 18-1. 向下移动**

<!-- English original
Reliability capabilities get built or purchased, then added to over time. Gradually iterating on these features is preferable to trying to build too many of them into the platform all at once.<sup><a id="ref-id2656-marker"></a>[28](#ref-id2656)</sup> As new services are introduced to the platform, they take advantage of these capabilities at greater maturity levels.
-->

可靠性能力得到建立或购买，然后随着时间而增加。逐渐地反复使用这些功能，比一次尝试将太多的功能建设到平台上更可取。 <sup><a id="ref-id2656-marker"></a>[28](#ref-id2656)</sup>随着新的服务引入平台，它们利用这些能力达到更高的成熟水平。

<!-- English original
Shifting left and shifting down are complements rather than competitors: we want to address quality attributes as early as possible *and* do so in a common way. *Abstractions* and *coupling* (discussed briefly in [“Abstractions and Coupling”](#ref-ch18_abstractions_and_coupling)) are tools to do this with well-defined parts coming together in a coherent whole; this topic is addressed in more depth in the upcoming [*Platform Engineering at Google*](https://learning.oreilly.com/library/view/~/9781098169428).
-->

左移和下移是互补而不是竞争对手：我们希望尽早解决质量属性问题*财务报告和已审计财务报表*，以共同的方式这样做。*抽象* 和*组合* （在[“分裂和冲突”](#ref-ch18_abstractions_and_coupling)中简要讨论）是将明确界定的部分集中在一起加以实现的工具；这一问题将在下[*平台工程 at Google （中文（简体） ）。*](https://learning.oreilly.com/library/view/~/9781098169428)中更深入地讨论。

<!-- English original
<a id="sec-17"></a>
-->

<a id="sec-17"></a>

<!-- English original
### Effectiveness
-->

### 有效性

<!-- English original
Leah Hargreaves (speaking as Leah Rivers) and James Brookbank<a id="ref-id2657"></a><a id="ref-id2658"></a><a id="ref-id2659"></a> introduce the concept of<a id="ref-prodplat_relcons"></a> an “ecosystem effectiveness zone,” differentiating ecosystem types along the dimensions of consequence of failure and degree of oversight and assurance for quality attributes.<sup><a id="ref-id2660-marker"></a>[29](#ref-id2660)</sup> They argue that as the consequence of failure increases from minor to catastrophic, so too should the degree of oversight and assurance that a platform provides ([Figure 18-2](#ref-ch18_fig02)).
-->

Leah Hargreaves（Leah Rivers）和 James Brookbank<a id="ref-id2657"></a><a id="ref-id2658"></a><a id="ref-id2659"></a>引入了<a id="ref-prodplat_relcons"></a>“生态系统效能区”的概念，按照失败的后果、对质量属性的监督程度和保证程度对生态系统类型加以区分。<sup><a id="ref-id2660-marker"></a>[29](#ref-id2660)</sup> 他们认为，由于失败的后果从次要的增加到灾难性的。，平台提供的监督和保证程度也应如此（[图 18-2](#ref-ch18_fig02)）。

<!-- English original
<a id="ref-ch18_fig02"></a>
![Diagram displaying the "Ecosystem Effectiveness Zone" where the consequence of failure increases with a higher degree of oversight and assurance, illustrating risks from human error and overly restrictive systems.](assets/sre2_1802.png)
-->

<a id="ref-ch18_fig02"></a>
![图表显示"生态系统效能区"，故障后果在更高程度的监督和保证下增加，说明了人为错误和过度限制性制度的风险。](assets/sre2_1802.png)

<!-- English original
**Figure 18-2. The ecosystem effectiveness zone**
-->

**图 18-2. 生态系统效益区**

<!-- English original
Hargreaves and Brookbank provide a typology ranging from “YOLO” to “Assured” ([Figure 18-3](#ref-ch18_fig03)), depending on the degree of assurance a platform can provide to its users about the platform’s quality attributes.<sup><a id="ref-id2661-marker"></a>[30](#ref-id2661)</sup> This typology is intentionally *not* a maturity model: an Assured platform is by no means necessarily better than a Guided platform. Instead, the idea is that the constraints a platform puts on its use should be matched to how bad the consequences of a failure to meet those constraints would be. For instance, a platform intended to support safety-critical operations should have stronger guarantees, and therefore fewer degrees of freedom, than one that supports purely optional or peripheral activities; the first would likely be “Engineered” or “Assured,” while the second fits “Ad hoc” or perhaps even “YOLO.”
-->

哈格里夫斯和布鲁克银行提供了一种类型，从“YOLO”到“保证”（[图 18-3](#ref-ch18_fig03)），取决于一个平台能够向其用户提供何种程度的关于平台质量属性的保证。<sup><a id="ref-id2661-marker"></a>[30](#ref-id2661)</sup> 这种类型是故意的*不详*：成熟模式：保证平台不一定比有指导平台更好。相反，人们的想法是，一个平台对其使用的制约应与未能满足这些制约的后果相匹配。例如，一个旨在支持安全关键行动的平台应该有更强有力的保障，因此，与支持纯粹可选或外围活动的平台相比，自由程度应该更少；第一个平台可能是“工程”或“保障”，第二个平台则适合“临时”或甚至“YOLO。

<!-- English original
<a id="ref-ch18_fig03"></a>
![Diagram showing typology of platform assurance levels from "YOLO" to "Assured," indicating increasing oversight and assurance based on potential consequences of failure.](assets/sre2_1803.png)
-->

<a id="ref-ch18_fig03"></a>
![显示平台保证水平类型图从"YOLO"到"保证"，表明基于失败的潜在后果，监督和保证在不断增强。](assets/sre2_1803.png)

<!-- English original
**Figure 18-3. A typology for platform assurance**
-->

**图 18-3. 平台保证的类型**

<!-- English original
Google takes a risk-driven approach to the design and building of its development ecosystems.<sup><a id="ref-id2662-marker"></a>[31](#ref-id2662)</sup> Simply put, systems needing more nines of reliability should get more investment. At a deeper design level, this means matching quality attributes that services need (such as reliability for SRE, but also security, performance, etc. for other teams) to the appropriate levels of investment, taking into account the overall ecosystem criticality. Not unexpectedly, the greatest overlap between SRE and platform engineering roles within Google is therefore building reliability capabilities into our platforms as part of the relevant engineering teams. This ensures that while smaller-scale and less critical applications may not have (or need) dedicated SRE teams, they can still take advantage of reliability features built into our ecosystems.
-->

Google 对其发展生态系统的设计和建设采取风险驱动的方法。<sup><a id="ref-id2662-marker"></a>[31](#ref-id2662)</sup> 简而言之，需要更多 9 种可靠性的系统应获得更多的投资。在更深层次的设计上，这意味着将服务所需的质量属性（如可靠性 SRE，但对其他团队而言，还包括安全性，性能等）与适当的投资水平相匹配，同时考虑到整个生态系统的临界性。并非出乎意料的是，SRE 和平台工程角色在 Google 内部最大的重叠之处是，作为相关工程团队的一部分，将可靠性能力建设到我们的平台。这确保了规模较小和不太重要的应用可能没有（或需要）专门的 SRE 团队，但它们仍然可以利用我们生态系统中固有的可靠性特征。

<!-- English original
With Cloud customers, we have seen that a very similar pattern exists for their platform teams.<sup><a id="ref-id2663-marker"></a>[32](#ref-id2663)</sup> Alongside core roles such as product manager and software engineer, there are frequently SREs (or entire SRE teams, depending on scale) working within platform teams. Their responsibilities can span a wide variety of activities—from more obvious SRE work, such as defining and managing services, to less obvious areas, such as cost management—since [sublinear scaling](https://sre.google/sre-book/eliminating-toil) is as important for platforms<a id="ref-id2664"></a><a id="ref-id2665"></a> as it is for SREs.
-->

与 Cloud 客户，我们看到他们的平台团队存在非常相似的模式。 <sup><a id="ref-id2663-marker"></a>[32](#ref-id2663)</sup> 除了产品管理器和软件工程师等核心角色之外，经常有 SRE（或整个 SRE 个团队，视规模而定）在平台团队内部工作。他们的责任可以涵盖广泛的活动——从更明显的 SRE 工作，例如界定和管理服务，到不太明显的领域，例如费用管理——因为[子线性缩放](https://sre.google/sre-book/eliminating-toil)对平台<a id="ref-id2664"></a><a id="ref-id2665"></a>和 SRE 同样重要。

<!-- English original
<a id="sec-18"></a>
-->

<a id="sec-18"></a>

<!-- English original
## Frameworks
-->

## 框架

<!-- English original
Since the first <a id="ref-prodplat_appfrmwrks"></a><a id="ref-appfrmwrks_prodplat"></a>edition of this book was published, Google has spent considerable resources to develop and converge on common *application frameworks* as part of its production platform.<sup><a id="ref-id2666-marker"></a>[33](#ref-id2666)</sup> Rather than developing a server as a blank slate, developers now generally start with a framework and attach their business logic to it. The framework is then responsible for managing the lifecycle of the running binary—initialization, setting up RPC channels to dependencies, authentication and authorization, logging, and the control plane—while developers can focus on the domain they know best.
-->

自这本书的第一<a id="ref-prodplat_appfrmwrks"></a><a id="ref-appfrmwrks_prodplat"></a>版出版以来，Google 花费了大量资源开发并聚合到共同*应用框架*上，作为其制作平台的一部分。 <sup><a id="ref-id2666-marker"></a>[33](#ref-id2666)</sup> 开发者现在一般不是开发一个服务器作为空白的板块，而是从一个框架开始，并将他们的业务逻辑附在其中。该框架随后负责管理运行的二进制-初始化的生命周期，建立 RPC 个频道以依赖性，认证和授权，记录，以及控制平面——而开发者可以专注于他们最熟悉的域。

<!-- English original
Using common frameworks helps us shift capabilities down into shared code and infrastructure. For example, instead of having many teams reinvent exponential backoff with jitter or reimplement request hedging<sup><a id="ref-id2667-marker"></a>[34](#ref-id2667)</sup> with slightly different bugs each time, we can push this into the framework, where experts on the topic can build the definitive implementation so—ideally—nobody else has to worry about it again. If that sounds like libraries, it’s no accident: these are libraries on a larger scale, embodying the domain knowledge that experts in quality attributes like reliability or security have built over the years, so that individual developer teams can simply rely on them without having to first realize that a problem even exists, then figure out how to solve the problem.
-->

使用共同框架有助于我们把能力向下转移到共同的守则和基础设施。而不是让许多团队用紧张或重复执行的套期请求来重新创造指数反转<sup><a id="ref-id2667-marker"></a>[34](#ref-id2667)</sup>，如果这听起来像图书馆，那就不是偶然：这些图书馆的规模更大，体现了可靠性或安全性等质量属性的专家多年来所构建的域知识，这样单个开发团队就可以简单地依靠它们而不必首先意识到甚至存在一个问题，然后找出如何解决问题。

<!-- English original
Google uses a monolithic shared code repository,<sup><a id="ref-id2668-marker"></a>[35](#ref-id2668)</sup> or monorepo, for almost all of its products; being open source, Android and Chrome are the major exceptions. This allows us to share code and not have to worry about drift between versions of a library between products: generally, everyone builds everything using the most recent version—what *Software Engineering at Google* refers to as the [“One-Version Rule”](https://oreil.ly/rpTV9) combined with the [“Live at Head” model](https://oreil.ly/O1wuN). While monorepos aren’t necessarily the right answer for all organizations, tools such as Git submodules can provide many of the One-Version Rule’s benefits without requiring everything to be in one place.<sup><a id="ref-id2669-marker"></a>[36](#ref-id2669)</sup>
-->

Google 几乎其所有产品都使用单立共享代码寄存器，<sup><a id="ref-id2668-marker"></a>[35](#ref-id2668)</sup>或单立集；作为开源，Android 和 Chrome 是主要例外。这使得我们能共享代码，而不必担心一个库的版本在产品之间漂移：一般，每个人都使用最新的版本来构建一切——*软件工程 at Google （中文（简体） ）。*所说的[“一法规则”](https://oreil.ly/rpTV9)与[“头戴头盖头”模式](https://oreil.ly/O1wuN)结合。虽然单一责任人不一定是所有组织的正确答案，但 Git 子模块等工具可以提供"单一责任规则"的许多好处，而不需要所有东西都放在一个位置。<sup><a id="ref-id2669-marker"></a>[36](#ref-id2669)</sup>

<!-- English original
Frameworks are particularly powerful with a monorepo, since you can roll out changes across all the systems that use the framework, often without directly involving each system’s owners. For instance, if there’s a common module that handles user authentication and authorization, you can more easily migrate ACL storage to a new backend by making the necessary changes in the module and waiting for systems to build and deploy new versions containing the updates. If the framework provides visibility into which module versions are running in production (*introspection*, considered in [“Legibility and Introspection”](#ref-ch18_legibility_and_introspection)), it becomes possible to tell when it’s safe to decommission the old ACL storage backend—or help teams deploy newer versions of their systems on a more regular cadence.<sup><a id="ref-id2670-marker"></a>[37](#ref-id2670)</sup> This complements the ability to perform [large-scale changes](https://oreil.ly/3kkvX) across the codebase for global cleanup and migrations.
-->

框架使用单一式框架特别强大，因为您可以在所有使用框架的系统进行变革，而往往不直接涉及每个系统的所有者。例如，如果有一个处理用户认证和授权的通用模块，那么您可以通过对模块进行必要的修改，等待系统构建和部署包含更新内容的新版本，从而更容易地将 ACL 存储迁移到一个新的后端。如果框架能提供可见度，则模块版本将运行在哪个版本中（*内向回顾*），[“可视性和内在性”](#ref-ch18_legibility_and_introspection)中考虑过，有可能知道何时可以安全地解除旧的 ACL 存储后端的功能，或者帮助团队在更普通的管道上部署更新的系统。<sup><a id="ref-id2670-marker"></a>[37](#ref-id2670)</sup> 补充了在整个代码库中执行[大规模变化](https://oreil.ly/3kkvX)的能力，用于全球清理和迁移。

<!-- English original
<a id="sec-19"></a>
-->

<a id="sec-19"></a>

<!-- English original
## Seeing Like a State Machine
-->

## 从状态机的视角看问题

<!-- English original
Once you have a production <a id="ref-id2671"></a><a id="ref-id2672"></a>platform, it’s useful to understand the state of the systems running within it. One aspect of this is building or integrating monitoring and observability tooling into the platform. Another is increasing standardization and uniformity of control and communication surfaces (e.g., common RPC interfaces, overload management, etc.). This creation or imposition of order on a system to make it easier to understand and control is known as, to use James C. Scott’s term,<sup><a id="ref-id2673-marker"></a>[38](#ref-id2673)</sup> making the system *legible*.
-->

一旦你有一个生产<a id="ref-id2671"></a><a id="ref-id2672"></a>平台，了解它内部运行的系统状态就是有益的了。其中一个方面是建立或整合监控以及可观测性工具进入平台。另一个是提高控制和通信表面的标准化和统一性（例如常见的 RPC 接口，超载管理等）。这种对一个系统建立或强制实施命令，以使之更容易理解和控制，被称为，使用詹姆斯·C。Scott 的术语，<sup><a id="ref-id2673-marker"></a>[38](#ref-id2673)</sup> 使系统 *可读*。

<!-- English original
Scott also distinguishes between universal knowledge generally applicable to systems (*techne*) and knowledge applicable to a specific system (*metis*). A fundamental proposition of “shifting down” is that by encoding *techne* about how to run systems in the production environment in the platform itself, we can free up developers’ attention to focus on the *metis* needed for their systems to work.
-->

Scott 还区分了一般适用于系统的普遍知识（*技术*）和适用于特定系统的知识（*甲基*）。“向下转移”的基本主张是，通过编码*技术* 如何在平台本身运行生产环境个系统，我们可以释放开发者的注意力，专注于其系统运作所需的*甲基*个系统。

<!-- English original
<a id="ref-ch18_legibility_and_introspection"></a>
-->

<a id="ref-ch18_legibility_and_introspection"></a>

<!-- English original
<a id="sec-20"></a>
-->

<a id="sec-20"></a>

<!-- English original
### Legibility and Introspection
-->

### 可理解性与自省能力

<!-- English original
Ideally, those who have <a id="ref-id2674"></a><a id="ref-id2675"></a><a id="ref-id2676"></a>responsibility for running systems in an ecosystem develop a great deal of knowledge about how to do so effectively; indeed, that is a large part of the argument for the existence of SRE as a dedicated role. It’s often infeasible for SRE to scale to cover all of an organization’s services with deep engagements and knowledge transfer conducted by individual SREs, because SRE typically comprises a small fraction of the organization’s developers. As a result, one approach to ensuring that the whole organization benefits from the knowledge that SRE has developed over time, both from first principles and through learning from incidents, is to encode that knowledge into policies and best practices that product developers can use and embed in the platform. However, that results in product developers needing to apply mandates whose origins and rationales they are unfamiliar with, or spend significant time and effort becoming experts themselves.
-->

理想的情况是，那些负责生态系统系统运行的<a id="ref-id2674"></a> <a id="ref-id2675"></a> <a id="ref-id2676"></a>的人，可以就如何有效运行系统积累大量知识；事实上，这是 SRE 作为一种专门作用存在的论点的一大部分。SRE 往往无法扩大范围，以涵盖一个组织的所有服务，而 SRE 个人则深入参与和知识转让，因为 SRE 通常只包括该组织开发商的一小部分。因此，确保整个组织从 SRE 从最初原则和从事件中学习而来的知识中获益的一个办法是将知识编码成政策和最佳做法，供产品开发者使用并嵌入平台。然而，这导致产品开发商需要适用他们不熟悉其起源和理由的授权，或花费大量时间和精力成为专家本身。

<!-- English original
We can escape this quagmire by making risk in our production environment *legible* to the organization. We can start by writing down the accumulated knowledge SRE has developed as opinionated *insights* about production<sup><a id="ref-id2677-marker"></a>[39](#ref-id2677)</sup>—for instance, that:

- All customer-facing services and their dependencies should run in at least two points of presence.
- Each such service should have an alerting configuration that sends alerts to an active team rather than into the void.
- Each service should define SLOs.
- On-call teams’ incident load should be below a given threshold.
-->

我们可以通过在组织中冒险来摆脱这种困境生产环境*可读*。我们可以首先写下积累的知识 SRE ，因为大家对生产<sup><a id="ref-id2677-marker"></a>[39](#ref-id2677)</sup>的看法是*见解*——例如：

- 所有客户服务及其附属单位至少应有两处存在。
- 每个这样的服务都应该有一个告警配置，将告警发送到一个活跃的团队，而不是进入空位。
- 每项服务应定义 SLO。
- 值班 团队事故负载应低于规定的阈值。

<!-- English original
By introspecting the production <a id="ref-id2678"></a><a id="ref-id2679"></a>environment and the configuration (as code, checked into a repository) that is running in production, our telemetry can collect data points, or signals, about the state of production systems and use them to derive insights into the types and amount of production risk they face.
-->

通过对生产<a id="ref-id2678"></a><a id="ref-id2679"></a>环境和正在生产中的配置（作为代码，检查到一个寄存器）进行回顾，我们的遥测可以收集生产系统状态的数据点或信号，并利用这些数据点来了解它们所面临的生产风险的类型和数量。

<!-- English original
This process gives an overview of the health of each system in the production environment, so that its owners can easily identify what best practices SRE recommends they adopt. When aggregated and rolled up, it can also provide the organization’s leadership with a view of what known reliability risks that organization’s systems are facing in production. Making reliability risks more legible to leadership enables better-informed choices about what to focus on to reduce the organization’s technical debt—the cost of paying down technical debt isn’t necessarily a problem for leadership, but uncertainty about what technical debt exists, how risky it is, and how hard it will be to pay down makes investment decisions more challenging.
-->

这个过程概括了生产环境中每个系统的健康，这样其所有者就可以容易地确定它们采纳哪些最佳做法 SRE。在汇总和滚动后，还可以使组织的领导了解组织系统在生产方面所面临的已知的可靠性风险。使可靠性风险更易于为领导阶层所辨识，从而能够更知情地选择如何集中力量减少组织技术债务 — — 支付成本技术债务对领导阶层来说不一定是一个问题，但对于什么技术债务存在、风险有多大、支付会有多困难，都不确定，使投资决策更具挑战性。

<!-- English original
<a id="sec-21"></a>
-->

<a id="sec-21"></a>

<!-- English original
### Remediation
-->

### 补救措施

<!-- English original
Having identified <a id="ref-id2680"></a><a id="ref-id2681"></a><a id="ref-id2682"></a>sources of risk in our production environment and cataloged systems against those risks, we can start reducing risk. We can do this through a standard burndown process, filing bugs against each system and asking its developers to take appropriate action. Alternatively, in some cases, we may be able to remediate the issue by proposing changes to the system’s configuration and sending them to its owners for review. AI’s increasing capabilities also make it a potentially powerful tool for doing this.
-->

在查明<a id="ref-id2680"></a><a id="ref-id2681"></a><a id="ref-id2682"></a>我们生产环境的风险来源和对这些风险进行分类的系统之后，我们可以开始减少风险。我们可以通过一个标准的烧灭过程来完成，针对每个系统归档错误，并要求其开发者采取适当行动。或者，在某些情况下，我们也许能够通过提议改变系统配置并将其送交系统所有人审查来补救这一问题。AI 能力不断提高也使它成为了这样做的潜在有力工具。

<!-- English original
If we are sufficiently confident that the proposed changes are correct, we can apply them automatically. For instance, given a policy that every customer-facing service and its transitive dependencies should have overload protection enabled—a feature provided by Google’s platform but not turned on by default for historical reasons—we can identify the services that aren’t protected and apply the corresponding changes across the codebase.
-->

如果我们充分相信所提议的修改是正确的，我们就能够自动应用这些修改。例如，鉴于一项政策，即每个客户服务及其过渡性依赖性都应具备超载保护功能——这是 Google 平台提供的特征，但出于历史原因，不能默认打开——我们可以确定哪些服务不受保护，并在整个代码库中应用相应的修改。

<!-- English original
<a id="sec-22"></a>
-->

<a id="sec-22"></a>

<!-- English original
### Green Fields and Brown Fields
-->

### 新建项目与存量项目

<!-- English original
We can often <a id="ref-prodplat_appbstprct_grnbrn"></a><a id="ref-grnfld_bstprct_limrsk"></a><a id="ref-brnfld_bstprct_limrsk"></a>apply best practices and policies to greenfield systems—that is, new code—with assertions against the systems’ configuration, so that it’s impossible to submit noncompliant changes to the production configuration repository. This prevents replicating the same risk with new systems.
-->

我们经常可以<a id="ref-prodplat_appbstprct_grnbrn"></a><a id="ref-grnfld_bstprct_limrsk"></a><a id="ref-brnfld_bstprct_limrsk"></a>将最佳做法和政策应用于绿地系统——即新的代码——并针对系统配置提出断言，这样就不可能向生产配置存储库提交不符合要求的修改。这防止了新系统重复同样的风险。

<!-- English original
But we often want to treat existing (brownfield) systems differently. We probably don’t want to suddenly stop them from making changes in production as we roll out new best practices and policies. Instead, we’d like to bring them into conformance gradually, at a speed that reflects how important we believe the policy is for reducing risk.
-->

但我们往往希望对现有（褐色）系统区别对待。我们可能不想突然阻止他们改变生产方式，而不是让它们逐渐适应，以反映出我们相信政策对减少风险的重要性。

<!-- English original
When adding a new best practice conformance check, you should probably default to exempting existing systems from being required to comply. Store that exemption in a central place in the configuration repository—for instance, a structured file per system—including a reason for the exemption and when the exemption expires, if applicable. As an example, we might exempt the Shakespeare service from some conformance checks as follows:
-->

在添加新的最佳做法合规检查时，你可能应该默认免除要求现有系统遵守的规定。将豁免存放在配置库的中心位置——例如每个系统的结构化文件——包括豁免的理由和豁免到期的时间（如果适用）。例如，我们可以免除莎士比亚服务公司的一些合规检查，具体如下：

<!-- English original
```json
[
    {
        "exemption":{
            "policy":"//policy/release/schedule/daily-releases",
            "service":[
                "shakespeare/search",
                "shakespeare/frontend"
            ],
            "bug":123456789,
            "validUntil":"2038-01-19 03:14:06 (UTC)",
            "reason":"LEGACY",
            "comments":["Shakespeare is timeless."],
        }
    },
    {
        "exemption":{
            "policy":"//policy/location/colocate-storage-with-serving",
            "service":[
                "shakespeare/storage"
            ],
            "bug":123456789,
            "validUntil":"2030-06-30 00:00:00 (UTC)",
            "reason":"CAPACITY",
            "comments":[]"Frontend cache is currently sufficient for SLO.",
                "No need to replicate on-disk everywhere.  Revisit periodically."
        }
    }
]
```
-->

```json
[
    {
        "exemption":{
            "policy":"//policy/release/schedule/daily-releases",
            "service":[
                "shakespeare/search",
                "shakespeare/frontend"
            ],
            "bug":123456789,
            "validUntil":"2038-01-19 03:14:06 (UTC)",
            "reason":"LEGACY",
            "comments":["Shakespeare is timeless."],
        }
    },
    {
        "exemption":{
            "policy":"//policy/location/colocate-storage-with-serving",
            "service":[
                "shakespeare/storage"
            ],
            "bug":123456789,
            "validUntil":"2030-06-30 00:00:00 (UTC)",
            "reason":"CAPACITY",
            "comments":[]"Frontend cache is currently sufficient for SLO.",
                "No need to replicate on-disk everywhere.  Revisit periodically."
        }
    }
]
```

<!-- English original
This practice reduces the cost of rolling out a policy, because we can defer the cost of becoming compliant until it’s more convenient for the system’s maintainers—perhaps they’d like to simultaneously apply the policy across multiple systems they own, or perhaps they’re busy working on an urgent feature that everyone agrees is more pressing. Platform engineers can tweak the level of permissiveness for brownfield systems depending on how quickly we want the production environment to converge; this is eventual consistency for production best practices. Some options might include:

- Permit noncompliance indefinitely.
- Permit noncompliance with periodic review and acceptance of the risk by leadership.
- Require compliance on any substantive change to the system.
- Require compliance by a deadline.
-->

这种做法降低了推出政策的成本，因为我们可以推迟遵守政策的成本，直到系统维护者更方便时为止，也许他们希望同时在他们拥有的多个系统实施政策，或者他们忙于研究大家都认为更紧迫的紧急特征。平台工程师可以根据我们希望生产环境的聚合速度来调整褐地系统允许程度；这是生产最佳做法的最终一致性。某些选择可能包括：

- 无限期允许不遵守。
- 允许领导单位不定期审核，接受风险。
- 要求对系统进行的任何实质性改变都予以遵守。
- 要求限期遵守。

<!-- English original
These exceptions need to be cataloged and made legible to the organization so that it can make intelligent decisions about the risks posed by existing systems. This helps us determine whether it’s worth investing resources to remediate those risks, or whether to simply let existing nonconformance continue and eventually disappear when systems get replaced.<sup><a id="ref-id2683-marker"></a>[40](#ref-id2683)</sup>
-->

这些例外需要编目，并使本组织能够清楚地看到，以便它能够明智地决定现有系统所构成的风险。这有助于我们确定是否值得投入资源来补救这些风险，或者是否只是让现有的不符合规定现象继续存在，并在系统被替换后最终消失。<sup><a id="ref-id2683-marker"></a>[40](#ref-id2683)</sup>

<!-- English original
<a id="sec-23"></a>
-->

<a id="sec-23"></a>

<!-- English original
## Conclusion
-->

## 小结

<!-- English original
The process of building an effective platform is product management.
-->

建立有效的平台的过程是产品管理。

<!-- English original
Your production environment is a product for anyone who is going to use it. It’s helpful to make your organization’s production ecosystem something you think about and actively manage, rather than letting it become burdened by past choices.
-->

你的生产环境是任何使用它的人的产品。将组织生产生态系统变成你所思考和积极管理的东西，而不是让它成为过去选择的负担，这是有益的。

<!-- English original
For SREs, a well-engineered platform serves as the ultimate lever for scaling their impact across an organization. By “shifting down” core reliability principles directly into the platform, SREs avoid becoming a scaling bottleneck where they have to teach every development team how to implement operational best practices. Instead, the platform provides golden paths that establish consistency across services, drastically reducing the cognitive load on SREs as they onboard, maintain, and troubleshoot unfamiliar systems. This centralized consistency also makes it significantly easier to roll out large-scale reliability updates across the entire ecosystem. Ultimately, production platforms provide baseline reliability by default, freeing SREs from reinventing foundational wheels so they can focus their expertise on complex, domain-specific challenges that drive feature velocity.
-->

SRE，一个设计良好的平台是在整个组织中扩大影响的最终杠杆。通过将核心可靠性原则“向下”直接转移到平台，SRE 避免成为他们必须教导每个发展团队如何实施业务最佳做法的缩水瓶颈。平台则提供黄金路径，建立跨服务的一致性，大幅降低 SRE 在机载，维护，以及故障排除不熟悉的系统上的认知负荷。这种集中一致性也使得在整个生态系统中推广大规模可靠性更新的工作变得容易得多。最终，生产平台默认提供基线可靠性，使 SRE 摆脱了对基础轮的重塑，从而可以将其专业知识集中在驱动特征速度的复杂，特定领域的挑战上。

<!-- English original
## Notes
-->

## 注释

<!-- English original
<a id="ref-id2597"></a>
<sup>[1](#ref-id2597-marker)</sup> It is also a product of a specific organization with its own processes and culture, which is itself a system.
-->

<a id="ref-id2597"></a>
<sup>[1](#ref-id2597-marker)</sup>它也是具有自身过程和文化的特定组织的产物，其本身就是系统。

<!-- English original
<a id="ref-id2598"></a>
<sup>[2](#ref-id2598-marker)</sup> This is particularly true of a breadth-first SRE team; see [“The ‘What’: Impact”](07-SRE-Engagement-Models.md#ref-ch07_the_what_impact).
-->

<a id="ref-id2598"></a>
<sup>[2](#ref-id2598-marker)</sup> 这对一个宽度第一 SRE 的团队来说尤为如此；参见[" 什么 ' ：影响 "](07-sre-engagement-models.md#ref-ch07_the_what_impact)。

<!-- English original
<a id="ref-id2601"></a>
<sup>[3](#ref-id2601-marker)</sup> For an in-depth discussion of Google’s platform engineering practice, see James Brookbank, Leah Hargreaves, and Salim Virji (eds.), [*Platform Engineering at Google*](https://www.oreilly.com/library/view/platform-engineering-at/9781098169428/) (O’Reilly, forthcoming).
-->

<a id="ref-id2601"></a>
<sup>[3](#ref-id2601-marker)</sup> 关于 Google 的平台工程实践的深入讨论，见 James Brookbank，Leah Hargreaves，和 Salim Virji（编），[*平台工程 at Google （中文（简体） ）。*](https://www.oreilly.com/library/view/platform-engineering-at/9781098169428/)（O ' Reilly，即将出版）。

<!-- English original
<a id="ref-id2602"></a>
<sup>[4](#ref-id2602-marker)</sup> For instance, SRE teams supporting external products like Google Search.
-->

<a id="ref-id2602"></a>
<sup>[4](#ref-id2602-marker)</sup> 例如，SRE 团队支持外部产品如 GoogleSearch。

<!-- English original
<a id="ref-id2603"></a>
<sup>[5](#ref-id2603-marker)</sup> It’s common for a horizontal SRE team to support dozens of services, each of which may be composed of many microservices, while providing shared platform services to even more.
-->

<a id="ref-id2603"></a>
<sup>[5](#ref-id2603-marker)</sup> 一个横向 SRE 团队支持数十种服务是常见的，每个服务可能由许多微服务组成，同时为更多的人提供共享平台服务。

<!-- English original
<a id="ref-id2606"></a>
<sup>[6](#ref-id2606-marker)</sup> Recall [Hyrum’s law](https://www.hyrumslaw.com): “With a sufficient number of users of an API, it does not matter what you promise in the contract: all observable behaviors of your system will be depended on by somebody.”
-->

<a id="ref-id2606"></a>
<sup>[6](#ref-id2606-marker)</sup> 回顾[赫鲁姆的法律](https://www.hyrumslaw.com)：“只要一个 API 的用户足够多，那么合同中你的承诺就无关紧要：你系统的所有可观察行为都将由某人来决定。”

<!-- English original
<a id="ref-id2610"></a>
<sup>[7](#ref-id2610-marker)</sup> See [Chapter 8](https://oreil.ly/wpysH) in Hyrum Wright, Titus Winters, and Tom Manshreck (eds.), [*Software Engineering at Google: Lessons Learned from Programming Over Time*](https://www.oreilly.com/library/view/software-engineering-at/9781492082781/) (O’Reilly, 2020).
-->

<a id="ref-id2610"></a>
<sup>[7](#ref-id2610-marker)</sup> 见[第 8 章](https://oreil.ly/wpysH) Hyrum Wright，Titus Winters，and Tom Manshreck （编），[*软件工程 载于 Google：从方案拟订中汲取的教训*](https://www.oreilly.com/library/view/software-engineering-at/9781492082781/) （O'Reilly，2020）。

<!-- English original
<a id="ref-id2612"></a>
<sup>[8](#ref-id2612-marker)</sup> For instance, [Open Policy Agent](https://www.openpolicyagent.org).
-->

<a id="ref-id2612"></a>
<sup>[8](#ref-id2612-marker)</sup> 例如，[打开策略代理](https://www.openpolicyagent.org)。

<!-- English original
<a id="ref-id2615"></a>
<sup>[9](#ref-id2615-marker)</sup> Whether a system should be open or closed to third parties (often referred to as a “walled garden”) is beyond the scope of this chapter.
-->

<a id="ref-id2615"></a>
<sup>[9](#ref-id2615-marker)</sup> 一个系统是否应当向第三方（通常称为“墙花园”）开放或关闭，超出了本章的范围。

<!-- English original
<a id="ref-id2617"></a>
<sup>[10](#ref-id2617-marker)</sup> *Accidental* complexity is the complexity introduced by implementation or tools, as opposed to *essential* complexity, which is irreducible and inherent to the problem to be solved. See Fred Brooks, [“No Silver Bullet—Essence and Accident in Software Engineering”](https://oreil.ly/TWIFD), in *Proceedings of the IFIP Tenth World Computing Conference* (1986): 1069–76; and Ian Duncan, [“Accidental or Essential? Understanding Complexity in Software Design”](https://oreil.ly/eNqRk), Engineering blog, May 26, 2025.
-->

<a id="ref-id2617"></a>
<sup>[10](#ref-id2617-marker)</sup> *意外事故* 复杂性是指实施或工具带来的复杂性，相对于*必要事项* 复杂性，这是不可减少的，也是有待解决的问题所固有的。参见 Fred Brooks，[“无银子弹——事故和事故软件工程”](https://oreil.ly/TWIFD)，in *IFIP 第十届世界电子计算会议议事录* （1986）：1069–76；和 Ian Duncan，[“理解软件设计的复杂性”](https://oreil.ly/eNqRk)，Engineering blog，May 26， 2025。

<!-- English original
<a id="ref-id2620"></a>
<sup>[11](#ref-id2620-marker)</sup> See, for instance, Dan Hon’s observations on [Bluesky](https://oreil.ly/-FJBG).
-->

<a id="ref-id2620"></a>
<sup>[11](#ref-id2620-marker)</sup> 例如，见 Dan Hon 关于[布鲁斯基](https://oreil.ly/-FJBG)的意见。

<!-- English original
<a id="ref-id2625"></a>
<sup>[12](#ref-id2625-marker)</sup> See Stafford Beer, *Brain of the Firm* (Allen Lane, 1972) and *The Heart of Enterprise* (Wiley, 1979).
-->

<a id="ref-id2625"></a>
<sup>[12](#ref-id2625-marker)</sup> 见斯塔福德啤酒，*企业的头脑*（Alllen Lane，1972 年）和*企业之心*（Wiley，1979 年）。

<!-- English original
<a id="ref-id2626"></a>
<sup>[13](#ref-id2626-marker)</sup> See Donella Meadows, *Thinking in Systems* (Chelsea Green Publishing, 2008).
-->

<a id="ref-id2626"></a>
<sup>[13](#ref-id2626-marker)</sup> 见 Donella Meadows，*系统思维* （Chelsea Green Publishing，2008）。

<!-- English original
<a id="ref-id2627"></a>
<sup>[14](#ref-id2627-marker)</sup> Ibid.
-->

<a id="ref-id2627"></a>
<sup>[14](#ref-id2627-marker)</sup> 同上，第 20 页。

<!-- English original
<a id="ref-id2628"></a>
<sup>[15](#ref-id2628-marker)</sup> See W. Ross Ashby, *An Introduction to Cybernetics* (John Wiley and Sons, 1956).
-->

<a id="ref-id2628"></a>
<sup>[15](#ref-id2628-marker)</sup> 见 W. Ross Ashby，*网络电脑学简介* （John Wiley &amp; Sons，1956）。

<!-- English original
<a id="ref-id2629"></a>
<sup>[16](#ref-id2629-marker)</sup> Lisanne Bainbridge, “Ironies of Automation”, *Automatica* 19, no. 6 (1983): 775–79.
-->

<a id="ref-id2629"></a>
<sup>[16](#ref-id2629-marker)</sup> Lisanne Bainbridge，"自动化的日记"，*自动 a* 19，No. 6 （1983）：775–79。

<!-- English original
<a id="ref-id2633"></a>
<sup>[17](#ref-id2633-marker)</sup> These are covered in more detail in James Brookbank, Leah Hargreaves, and Salim Virji’s forthcoming book *Platform Engineering at Google*.
-->

<a id="ref-id2633"></a>
<sup>[17](#ref-id2633-marker)</sup> 这些内容在 James Brookbank，Leah Hargreaves，Salim Virji 即将出版的书*平台工程 at Google （中文（简体） ）。*中都有更详细的论述。

<!-- English original
<a id="ref-id2634"></a>
<sup>[18](#ref-id2634-marker)</sup> Borg is very similar to the open source [Kubernetes system](https://kubernetes.io).
-->

<a id="ref-id2634"></a>
<sup>[18](#ref-id2634-marker)</sup> 博格与开源非常相似[Kubernetes 系统](https://kubernetes.io)。

<!-- English original
<a id="ref-id2638"></a>
<sup>[19](#ref-id2638-marker)</sup> See Daria Barteneva’s talk [“Reliability Equilibrium: The Hidden Playbook Behind SRE Influence”](https://oreil.ly/uSE1b) at SREcon26 Americas.
-->

<a id="ref-id2638"></a>
<sup>[19](#ref-id2638-marker)</sup> 见 Daria Barteneva 在 SREcon26 美洲的演讲[“可靠性平衡：背后隐藏的游戏本 SRE 影响”](https://oreil.ly/uSE1b)。

<!-- English original
<a id="ref-id2639"></a>
<sup>[20](#ref-id2639-marker)</sup> For instance, Disney theme parks use shades of green and blue—“Go Away Green” and “Blending Blue”—to camouflage wiring, utility boxes, and support structures against landscaping and the sky, so that visitors remain immersed in the environment. See John Hench, *Designing Disney: Imagineering and the Art of the Show* (Disney Editions, 2003).
-->

<a id="ref-id2639"></a>
<sup>[20](#ref-id2639-marker)</sup> 例如，迪士尼主题公园使用绿色和蓝色的遮荫——“走开绿色”和“蓝蓝”——来遮盖线路、公共设施箱和支持结构，以对抗景观美化和天空，使游客仍然浸入环境之中。见 John Hench，*设计迪士尼：想象与表演艺术* （Disney Editions，2003）。

<!-- English original
<a id="ref-id2643"></a>
<sup>[21](#ref-id2643-marker)</sup> See [Chapter 7](https://oreil.ly/57CMn) in Wright et al. (eds.), *Software Engineering at Google: Lessons Learned from Programming Over Time*.
-->

<a id="ref-id2643"></a>
<sup>[21](#ref-id2643-marker)</sup> 见[第 7 章](https://oreil.ly/57CMn)，Wright et al. （编），*软件工程 载于 Google：从方案拟订中汲取的教训*。

<!-- English original
<a id="ref-id2644"></a>
<sup>[22](#ref-id2644-marker)</sup> See also Štěpán Davidovič, [*Incident Metrics in SRE: Critically Evaluating MTTR and Friends*](https://sre.google/resources/practices-and-processes/incident-metrics-in-sre) (O’Reilly, 2021).
-->

<a id="ref-id2644"></a>
<sup>[22](#ref-id2644-marker)</sup>另见Štěpán Davidovič，[*SRE 事件计量：关键评价 MTTR 和朋友*](https://sre.google/resources/practices-and-processes/incident-metrics-in-sre)（O ' Reilly，2021） （英语）。

<!-- English original
<a id="ref-id2647"></a>
<sup>[23](#ref-id2647-marker)</sup> Consider, though, whether even a small garden can be *fully* understood.
-->

<a id="ref-id2647"></a>
<sup>[23](#ref-id2647-marker)</sup> 不过，考虑一下，即使是一个小花园，是否也能被*完全删除*理解。

<!-- English original
<a id="ref-id2648"></a>
<sup>[24](#ref-id2648-marker)</sup> A weed, of course, is just a plant where you don’t want it.
-->

<a id="ref-id2648"></a>
<sup>[24](#ref-id2648-marker)</sup> 当然，大麻只是你不希望的植物。

<!-- English original
<a id="ref-id2650"></a>
<sup>[25](#ref-id2650-marker)</sup> Or even to figure out how to do those tasks.
-->

<a id="ref-id2650"></a>
<sup>[25](#ref-id2650-marker)</sup> 甚至想方设法完成这些任务。

<!-- English original
<a id="ref-id2653"></a>
<sup>[26](#ref-id2653-marker)</sup> For more on this, see the [“Shifting Left” section](https://oreil.ly/Ol_cL) in Chapter 1 of Wright et al. (eds.), *Software Engineering at Google*.
-->

<a id="ref-id2653"></a>
<sup>[26](#ref-id2653-marker)</sup> 关于此方面的更多内容，见 Wright 等人的第一章[“左倾”部分](https://oreil.ly/Ol_cL) （编），*软件工程 at Google （中文（简体） ）。*。

<!-- English original
<a id="ref-id2654"></a>
<sup>[27](#ref-id2654-marker)</sup> See the [“Policies That Don’t Scale” section](https://oreil.ly/gXtzw) in Chapter 1 of Wright et al. (eds.), *Software Engineering at Google*.
-->

<a id="ref-id2654"></a>
<sup>[27](#ref-id2654-marker)</sup> 见 Wright 等人的第一章[" 不规模的政策 " 一节](https://oreil.ly/gXtzw) （编），*软件工程 at Google （中文（简体） ）。*。

<!-- English original
<a id="ref-id2656"></a>
<sup>[28](#ref-id2656-marker)</sup> James Brookbank and Steve McGhee, [*Enterprise Roadmap to SRE: How to Build and Sustain an SRE Function*](https://sre.google/resources/practices-and-processes/enterprise-roadmap-to-sre) (O’Reilly, 2022), 31–32.
-->

<a id="ref-id2656"></a>
<sup>[28](#ref-id2656-marker)</sup> James Brookbank 和 Steve McGhee，[*企业路线图至 SRE：如何构建和维持 SRE 个函数*](https://sre.google/resources/practices-and-processes/enterprise-roadmap-to-sre)（O 'Reilly，2022），31–32。

<!-- English original
<a id="ref-id2660"></a>
<sup>[29](#ref-id2660-marker)</sup> Leah Rivers and James Brookbank, [“Shift Down: A Practical Guide to Platform Engineering”](https://oreil.ly/Xd35f) at PlatformCon NYC (2025).
-->

<a id="ref-id2660"></a>
<sup>[29](#ref-id2660-marker)</sup> Leah Rivers 和 James Brookbank，[“向下移动：实用指南平台工程”](https://oreil.ly/Xd35f) at PlatformCon NYC （2025）。

<!-- English original
<a id="ref-id2661"></a>
<sup>[30](#ref-id2661-marker)</sup> These attributes are also often referred to as “nonfunctional,” as distinguished from the functional attributes describing what a system’s business logic is intended to do.
-->

<a id="ref-id2661"></a>
<sup>[30](#ref-id2661-marker)</sup> 这些属性也常被称为"不功能"，区别于描述一个系统的业务逻辑意图的功能属性。

<!-- English original
<a id="ref-id2662"></a>
<sup>[31](#ref-id2662-marker)</sup> See Christoph Kern, [“Developer Ecosystems for Software Safety”](https://oreil.ly/SHtMb), *Communications of the ACM* 67, no. 6 (2024): 52–60.
-->

<a id="ref-id2662"></a>
<sup>[31](#ref-id2662-marker)</sup> 见 Christoph Kern，[“开发生态系统促进软件安全”](https://oreil.ly/SHtMb)，*来文 ACM* 67，No. 6 （2024）：52–60。

<!-- English original
<a id="ref-id2663"></a>
<sup>[32](#ref-id2663-marker)</sup> Per [Team Topologies](https://oreil.ly/VGGIA), a platform team is “a grouping of other team types that provide a compelling internal product to accelerate delivery by developers.”
-->

<a id="ref-id2663"></a>
<sup>[32](#ref-id2663-marker)</sup> Per [团队地形](https://oreil.ly/VGGIA)，平台团队是"一组其他团队类型，提供令人信服的内部产品，以加速开发者交付"。

<!-- English original
<a id="ref-id2666"></a>
<sup>[33](#ref-id2666-marker)</sup> See Chris Nokleberg and Brad Hawkes, [“Best Practice: Application Frameworks”](https://oreil.ly/sS6Vj), *ACM Queue* 18, no. 6 (2021): 52–77.
-->

<a id="ref-id2666"></a>
<sup>[33](#ref-id2666-marker)</sup> 见 Chris Nokleberg 和 Brad Hawkes，[“最佳做法：适用框架”](https://oreil.ly/sS6Vj)，*ACM 队列*18，第 6 期（2021 年）：52–77。

<!-- English original
<a id="ref-id2667"></a>
<sup>[34](#ref-id2667-marker)</sup> See Jeffrey Dean and Luiz André Barroso, [“The Tail at Scale”](https://oreil.ly/vtiUU), *Communications of the ACM* 56, no. 2 (2013): 74-80.
-->

<a id="ref-id2667"></a>
<sup>[34](#ref-id2667-marker)</sup> 见 Jeffrey Dean 和 Luiz André Barroso，[“比例的尾巴”](https://oreil.ly/vtiUU)，*来文 ACM* 56，第 2 期（2013 年）：74-80。

<!-- English original
<a id="ref-id2668"></a>
<sup>[35](#ref-id2668-marker)</sup> See Rachel Potvin and Josh Levenberg, [“Why Google Stores Billions of Lines of Code in a Single Repository”](https://oreil.ly/hUWkc), *Communications of the ACM* 59, no. 7 (2016): 78–87.
-->

<a id="ref-id2668"></a>
<sup>[35](#ref-id2668-marker)</sup> 见 Rachel Potvin 和 Josh Levenberg，[“为什么 Google 将数十亿条准则储存在单一仓库中”](https://oreil.ly/hUWkc)，*来文 ACM* 59，No. 7 （2016）：78–87。

<!-- English original
<a id="ref-id2669"></a>
<sup>[36](#ref-id2669-marker)</sup> See the [discussion of monorepos in Chapter 16](https://oreil.ly/JmDf_) of Wright et al. (eds.), *Software Engineering at Google*.
-->

<a id="ref-id2669"></a>
<sup>[36](#ref-id2669-marker)</sup> 见 Wright et al. [十六章关于单一财产的讨论](https://oreil.ly/JmDf_) （编），*软件工程 at Google （中文（简体） ）。*。

<!-- English original
<a id="ref-id2670"></a>
<sup>[37](#ref-id2670-marker)</sup> A “build horizon” that prevents binaries built before a given date can force the issue, so that migrations become tractable; Google <a id="ref-id2684"></a><a id="ref-id2685"></a>generally uses a six-month horizon.
-->

<a id="ref-id2670"></a>
<sup>[37](#ref-id2670-marker)</sup> 防止在某一日期之前建造二进制的“建设地平线”可以迫使问题发生，从而可以使迁移变得可拉动；Google <a id="ref-id2684"></a> <a id="ref-id2685"></a> 通常使用六个月的地平线。

<!-- English original
<a id="ref-id2673"></a>
<sup>[38](#ref-id2673-marker)</sup> James C. Scott, *Seeing Like a State: How Certain Schemes to Improve the Human Condition Have Failed* (Yale University Press, 1998). See also Laura Nolan, [“Seeing Like an SRE: Site Reliability Engineering as High Modernism”](https://oreil.ly/ld__d), *;login:*, April 28, 2021.
-->

<a id="ref-id2673"></a>
<sup>[38](#ref-id2673-marker)</sup> 詹姆斯·C。Scott，*视国家为国家：改善人类状况的某些计划如何失败* （耶鲁大学出版社，1998）。另见 Laura Nolan，[“视如一 SRE：站点可靠性工程 视如高现代主义”](https://oreil.ly/ld__d)，*； 登录 ：*，2021 年 4 月 28 日。

<!-- English original
<a id="ref-id2677"></a>
<sup>[39](#ref-id2677-marker)</sup> These insights need owners, explanations, and periodic reconsideration; the reasons and trade-offs underlying insights can and do change over time as products, customer expectations, capabilities, and costs evolve.
-->

<a id="ref-id2677"></a>
<sup>[39](#ref-id2677-marker)</sup> 这些见解需要拥有者，解释，以及定期重新考虑；随着产品，客户的期望，能力和成本的演进，这些见解背后的理由和权衡可以并确实随着时间而改变。

<!-- English original
<a id="ref-id2683"></a>
<sup>[40](#ref-id2683-marker)</sup> This means we don’t have to spend any effort on changing the<a id="ref-id2686"></a><a id="ref-id2687"></a><a id="ref-id2688"></a> system to make it compliant, which is frequently attractive.
-->

<a id="ref-id2683"></a>
<sup>[40](#ref-id2683-marker)</sup> 这意味着我们不必费任何精力来改变<a id="ref-id2686"></a><a id="ref-id2687"></a><a id="ref-id2688"></a>系统，使之符合要求，这常常是吸引人的事。

<!-- English original
---

[← Previous](17-Designing-for-Resilience.md) · [Contents](00-00-Contents.md) · [Next →](19-00-Part-VI-Outlook.md)
-->
