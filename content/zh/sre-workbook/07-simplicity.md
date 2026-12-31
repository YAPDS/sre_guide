{
  "title": "第 7 章 简洁性",
  "heading": "第 7 章 简洁性",
  "weight": 15,
  "translationKey": "sre-workbook/07-simplicity",
  "source": "https://learning.oreilly.com/library/view/the-site-reliability/9781492029496/ch07.html",
  "previous": "06-eliminating-toil",
  "following": "08-00-part-ii-practices"
}

> **机器翻译**：本页为机器翻译初稿，部分内容已校订。

<!-- English original
# Chapter 7. Simplicity
-->

<!-- English original
<a id="ref-simplicity"></a>
-->

<a id="ref-simplicity"></a>

<!-- English original
<em>By John Lunney, Robert van Gent, and Scott Ritchie<br> with Diane Bates and Niall Richard Murphy</em>
-->

<em>作者：John Lunney, Robert van Gent, and Scott Ritchie<br> 协作：Diane Bates and Niall Richard Murphy</em>

<!-- English original
> <em>A complex system that works is invariably found to have evolved from a simple system that worked.</em>
>
> [Gall’s Law](http://bit.ly/2syRTi5)
-->

> <em>凡是运转良好的复杂系统，追根溯源，都是从一个运转良好的简单系统演化而来的。</em>
>
> [加尔定律](http://bit.ly/2syRTi5)

<!-- English original
Simplicity is an important goal for SREs, as it strongly correlates with reliability: simple software breaks less often and is easier and faster to fix when it does break. Simple systems are easier to understand, easier to maintain, and easier to test.
-->

SRE 工程师追求简洁，因为简洁与可靠性密切相关。简单的软件较少出故障，即使出了故障，也更容易、更快修复。简单的系统更容易理解、维护和测试。

<!-- English original
For SREs, simplicity is an end-to-end goal: it should extend beyond the code itself to the system architecture and the tools and processes used to manage the software lifecycle. This chapter explores some examples that demonstrate how SREs can measure, think about, and encourage simplicity.
-->

对于 SRE，简单性是一个端到端的目标：它应该超越代码本身，扩展到系统架构以及用于管理软件生命周期的工具和流程。本章探讨了一些示例，这些示例演示了 SRE 如何衡量、思考和鼓励简单性。

<!-- English original
<a id="ref-measuring_complexity"></a>
-->

<a id="ref-measuring_complexity"></a>

<!-- English original
<a id="sec-1"></a>
-->

<a id="sec-1"></a>

<!-- English original
## Measuring Complexity
-->

## 度量复杂度

<!-- English original
Measuring the complexity of software systems is not an absolute science. <a id="ref-ix_compmea"></a>There are a number of ways to measure software code complexity, most of which are quite objective.<sup><a id="ref-ch07fn1-marker"></a>[1](#ref-ch07fn1)</sup> Perhaps the best-known and most widely available standard is [cyclomatic code complexity](http://bit.ly/1nKIrVc), which measures the number of distinct code paths through a specific set of statements. For example, a block of code with no loops or conditionals has a cyclomatic complexity number (CCN) of 1. <a id="ref-idm140087957014032"></a><a id="ref-idm140087957008240"></a><a id="ref-idm140087957007232"></a>The software community is actually quite good at measuring code complexity, and there are measurement tools for a number of integrated development environments (including Visual Studio, Eclipse, and IntelliJ). We’re less adept at understanding whether the resulting measured complexity is necessary or accidental, how the complexity of one method might influence a larger system, and which approaches are best for refactoring.
-->

衡量软件系统的复杂性并不是一门绝对的科学。<a id="ref-ix_compmea"></a>有多种方法可以衡量软件代码复杂性，其中大部分是非常客观的。<sup><a id="ref-ch07fn1-marker"></a>[1](#ref-ch07fn1)</sup> 也许最著名和最广泛使用的标准是[循环代码复杂性](http://bit.ly/1nKIrVc)，它通过一组特定的语句来衡量不同的代码路径的数量。例如，没有循环或条件的代码块的循环复杂度数（CCN）为 1。<a id="ref-idm140087957014032"></a><a id="ref-idm140087957008240"></a><a id="ref-idm140087957007232"></a>软件社区实际上非常擅长衡量代码复杂性，并且有许多集成开发环境的测量工具（包括 Visual Studio、Eclipse 和 IntelliJ)。我们不太擅长了解由此产生的测量复杂性是必要的还是偶然的，一种方法的复杂性如何影响更大的系统，以及哪些方法最适合重构。

<!-- English original
On the other hand, formal methodologies for measuring system complexity are rare.<sup><a id="ref-ch07fn2-marker"></a>[2](#ref-ch07fn2)</sup> You might be tempted to try a CCN-type approach of counting the number of distinct entities (e.g., microservices) and possible communication paths between them. However, for most sizable systems, that number can grow hopelessly large very quickly.<a id="ref-idm140087957001776"></a>
-->

另一方面，测量系统复杂性的正式方法很少见。<sup><a id="ref-ch07fn2-marker"></a>[2](#ref-ch07fn2)</sup> 你可能很想尝试一种 CCN 类型的方法来计算不同实体（例如微服务）的数量以及它们之间可能的通信路径。然而，对于大多数大型系统来说，这个数字很快就会变得无可救药地增长。<a id="ref-idm140087957001776"></a>

<!-- English original
Some more practical proxies for systems-level complexity include:
-->

系统级复杂性的一些更实用的代理包括：

<!-- English original
**<dfn>Training time</dfn>**
-->

**<dfn>训练时间</dfn>**

<!-- English original
How long does it take a new team member to go on-call? Poor or missing documentation can be a significant source of subjective complexity.
-->

一个新的团队成员需要多长时间才能值班？文件不良或缺失可能是主观复杂性的重要来源。

<!-- English original
**<dfn>Explanation time</dfn>**
-->

**<dfn>解释时间</dfn>**

<!-- English original
How long does it take to explain a comprehensive high-level view of the service to a new team member (e.g., diagram the system architecture on a whiteboard and explain the functionality and dependencies of each component)?
-->

向新团队成员解释服务的综合高级视图需要多长时间（例如，在白板上绘制系统架构并解释每个组件的功能和依赖性）？

<!-- English original
**<dfn>Administrative diversity</dfn>**
-->

**<dfn>行政多样性</dfn>**

<!-- English original
How many ways are there to configure similar settings in different parts of the system? Is configuration stored in a centralized place, or in multiple locations?
-->

在系统的不同部分有多少种方式可以配置类似的设置？配置是存储在一个集中的地方，还是在多个位置？

<!-- English original
**<dfn>Diversity of deployed configurations</dfn>**
-->

**<dfn>部署配置的多样性</dfn>**

<!-- English original
How many unique configurations are deployed in production (including binaries, binary versions, flags, and environments)?
-->

生产中部署了多少独特的配置（包括二进制版本、二进制版本、标志和环境）？

<!-- English original
**<dfn>Age</dfn>**
-->

**<dfn>年龄</dfn>**

<!-- English original
How old is the system? [Hyrum’s Law](http://www.hyrumslaw.com/) states that over time, the users of an API depend on every aspect of its implementation, resulting in fragile and unpredictable behaviors.<a id="ref-idm140087956993728"></a>
-->

系统有多老？[Hyrum 定律](http://www.hyrumslaw.com/) 指出，随着时间的推移，API 的用户依赖于其实现的各个方面，导致脆弱和不可预测的行为。<a id="ref-idm140087956993728"></a>

<!-- English original
While measuring complexity is occasionally worthwhile, it’s difficult. However, there seems to be no serious opposition to the observations that:
-->

虽然衡量复杂性有时是值得的，但这很困难。然而，似乎没有对以下观点提出严重反对：

<!-- English original
- In general, complexity will increase in living software systems unless there is a countervailing effort.
- Providing that effort is a worthwhile thing to do.<a id="ref-idm140087956988432"></a>
-->

- 一般来说，除非有反补贴努力，否则活软件系统的复杂性会增加。
- 提供这种努力是一件值得做的事情。<a id="ref-idm140087956988432"></a>

<!-- English original
<a id="ref-simplicity_is_end_to_endcomma_and_sres_ar"></a>
-->

<a id="ref-simplicity_is_end_to_endcomma_and_sres_ar"></a>

<!-- English original
<a id="sec-2"></a>
-->

<a id="sec-2"></a>

<!-- English original
## Simplicity Is End-to-End, and SREs Are Good for That
-->

## 简洁性贯穿端到端，正是 SRE 的长处

<!-- English original
Generally, production systems are not designed in a holistic fashion; rather, they grow organically.<a id="ref-ix_simpl"></a> They accumulate components and connections over time as teams add new features and launch new products. While a single change might be relatively simple, every change impacts the components around it. Therefore, overall complexity can quickly become overwhelming. For example, adding retries in one component might overload a database and destabilize the whole system, or make it harder to reason about the path a given query follows through the system.
-->

一般来说，生产系统不是以整体方式设计的；相反，它们有机地生长。<a id="ref-ix_simpl"></a> 随着团队添加新功能和发布新产品，它们会随着时间的推移积累组件和连接。虽然单个更改可能相对简单，但每个更改都会影响其周围的组件。因此，整体复杂性很快就会变得不堪重负。例如，在一个组件中添加重试可能会使数据库超载并破坏整个系统的稳定性，或者使给定查询通过系统的路径进行推理变得更加困难。

<!-- English original
Frequently, the cost of complexity does not directly affect the individual, team, or role that introduces it—in economic terms, complexity is an externality. Instead, complexity impacts those who continue to work in and around it. Thus, it is important to have a champion for end-to-end system simplicity.
-->

通常，复杂性的代价不会直接影响引入它的个人、团队或角色——在经济方面，复杂性是外部性。相反，复杂性会影响那些继续在其内外工作的人。因此，拥有端到端系统简单性的拥护者非常重要。

<!-- English original
SREs are a natural fit for this role because their work requires them to treat the system as a whole.<sup><a id="ref-ch07fn3-marker"></a>[3](#ref-ch07fn3)</sup> In addition to supporting their own services, SREs must also have insight into the systems their service interacts with. Google’s product development teams often don’t have visibility on production-wide issues, so they find it valuable to consult SREs for advice on the design and operation of their systems.
-->

SRE 非常适合这个角色，因为他们的工作要求他们将系统视为一个整体。<sup><a id="ref-ch07fn3-marker"></a>[3](#ref-ch07fn3)</sup> 除了支持自己的服务外，SRE 还必须深入了解其服务与之交互的系统。Google 的产品开发团队通常对生产范围的问题没有可见性，因此他们发现咨询 SRE 以获取有关其系统设计和操作的建议很有价值。

<!-- English original
> **Note**
>
> <strong>Reader action:</strong> Before an engineer goes on-call for the first time, encourage them to draw (and redraw) system diagrams. Keep a canonical set of diagrams in your documentation: they’re useful to new engineers and help more experienced engineers keep up with changes.
-->

> **注意**
>
> <strong>读者行动：</strong> 在工程师第一次值班之前，鼓励他们绘制（和重绘）系统图。在你的文档中保留一组规范的图表：它们对新工程师很有用，并帮助更有经验的工程师跟上更改的步伐。

<!-- English original
In our experience, product developers usually end up working in a narrow subsystem or component. <a id="ref-idm140087956980864"></a>As a result, they don’t have a mental model for the overall system, and their teams don’t create system-level architecture diagrams. These diagrams are useful because they help team members visualize system interactions and articulate issues using a common vocabulary. More often than not, we find the SRE team for the service draws the system-level architecture diagrams.
-->

根据我们的经验，产品开发人员通常最终会在狭窄的子系统或组件中工作。<a id="ref-idm140087956980864"></a>因此，他们没有整个系统的心理模型，他们的团队也没有创建系统级架构图。这些图表很有用，因为它们可以帮助团队成员可视化系统交互并使用通用词汇表述问题。通常情况下，我们发现该服务的 SRE 团队绘制了系统级架构图。

<!-- English original
> **Note**
>
> <strong>Reader action:</strong> Ensure that an SRE reviews all major design docs, and that the team documents show how the new design affects the system architecture. If a design adds complexity, the SRE might be able to suggest alternatives that simplify the system.
-->

> **注意**
>
> <strong>读者行动：</strong> 确保 SRE 审查所有主要设计文档，并确保团队文档显示新设计如何影响系统架构。如果设计增加了复杂性，SRE 可能会提出简化系统的替代方案。

<!-- English original
<a id="ref-case_study_1_end_to_end_api_simplicity"></a>
-->

<a id="ref-case_study_1_end_to_end_api_simplicity"></a>

<!-- English original
<a id="sec-3"></a>
-->

<a id="sec-3"></a>

<!-- English original
### Case Study 1: End-to-End API Simplicity
-->

### 案例一：简化端到端 API

<!-- English original
<a id="ref-background-id00022"></a>
-->

<a id="ref-background-id00022"></a>

<!-- English original
<a id="sec-4"></a>
-->

<a id="sec-4"></a>

<!-- English original
#### Background
-->

#### 背景

<!-- English original
In a previous role, one of the chapter authors worked at a startup that used a key/value `bag` data structure in its core libraries. <a id="ref-idm140087956969920"></a><a id="ref-idm140087956976464"></a>RPCs (remote procedure calls) took a `bag` and returned a `bag`; actual parameters were stored as key/value pairs inside the `bag`. The core libraries supported common operations on `bag`s, such as serialization, encryption, and logging. All of the core libraries and APIs were extremely simple and flexible—success, right?
-->

在以前的角色中，其中一位作者在其核心库中使用键/值 `bag` 数据结构的初创公司工作。<a id="ref-idm140087956969920"></a><a id="ref-idm140087956976464"></a>RPCS（远程过程调用）拿了一个 `bag` 并返回了一个 `bag`；实际参数存储为 `bag` 中的键/值对。核心库支持`bag`的常见操作，如序列化、加密和日志记录。所有的核心库和 API 都非常简单和灵活——成功，对吧？

<!-- English original
Sadly, no: the clients of the libraries ended up paying a penalty for the abstract nature of the core APIs. The set of keys and values (and value types) needed to be carefully documented for each service, but usually weren’t. In addition, maintaining backward/forward compatibility became difficult as parameters were added, removed, or changed over time.
-->

可悲的是，不：图书馆的客户最终为核心 API 的抽象性质付出了代价。每项服务都需要仔细记录键和值（以及值类型）的集合，但通常不是。此外，随着参数的添加、删除或更改，保持向后/向前兼容性变得困难。

<!-- English original
<a id="ref-lessons_learned-id00023"></a>
-->

<a id="ref-lessons_learned-id00023"></a>

<!-- English original
<a id="sec-5"></a>
-->

<a id="sec-5"></a>

<!-- English original
#### Lessons learned
-->

#### 经验教训

<!-- English original
Structured data types like [Google’s Protocol Buffers](http://bit.ly/1HhFC5L) or [Apache Thrift](https://thrift.apache.org/) might seem more complex than their abstract general-purpose alternatives, but they result in simpler end-to-end solutions because they force upfront design decisions and documentation.
-->

[Google 的协议缓冲区](http://bit.ly/1HhFC5L)或[Apache Thrift](https://thrift.apache.org/)等结构化数据类型可能看起来比其抽象的通用替代方案更复杂，但它们会导致更简单的端到端解决方案，因为它们强制了前期设计决定和文件。

<!-- English original
<a id="ref-case_study_2_project_lifecycle_complexity"></a>
-->

<a id="ref-case_study_2_project_lifecycle_complexity"></a>

<!-- English original
<a id="sec-6"></a>
-->

<a id="sec-6"></a>

<!-- English original
### Case Study 2: Project Lifecycle Complexity
-->

### 案例二：项目生命周期的复杂性

<!-- English original
When you review the tangled spaghetti of your existing system, it might be tempting to replace it wholesale with a new, clean, simple system that solves the same problem.<a id="ref-idm140087956959584"></a><a id="ref-idm140087956957072"></a><a id="ref-idm140087956955648"></a> Unfortunately, the cost of creating a new system while maintaining the current one might not be worthwhile.
-->

当你查看现有系统的纠结意大利面时，可能会很容易用一个新的、干净的、简单的系统来解决同样的问题。<a id="ref-idm140087956959584"></a><a id="ref-idm140087956957072"></a><a id="ref-idm140087956955648"></a> 不幸的是，在维护当前系统的同时创建新系统的成本可能不值得。

<!-- English original
<a id="ref-background-id00024"></a>
-->

<a id="ref-background-id00024"></a>

<!-- English original
<a id="sec-7"></a>
-->

<a id="sec-7"></a>

<!-- English original
#### Background
-->

#### 背景

<!-- English original
[Borg](http://bit.ly/2LgqcTd) is Google’s internal container management system.<a id="ref-idm140087956950736"></a> It runs huge numbers of Linux containers and has a wide variety of usage patterns: batch versus production, pipelines versus servers, and more. Over the years, Borg and its surrounding ecosystem grew as hardware changed, features were added, and its scale increased.
-->

[Borg](http://bit.ly/2LgqcTd) 是 Google 的内部集装箱管理系统。<a id="ref-idm140087956950736"></a> 它运行大量的 Linux 容器，并具有多种使用模式：批处理与生产，流水线与服务器等。多年来，随着硬件的变化、功能的增加以及其规模的扩大，Borg 及其周围的生态系统不断发展壮大。

<!-- English original
[Omega](http://bit.ly/2HdcFJo) was intended to be a more principled, cleaner version of Borg that supported the same use cases.<a id="ref-idm140087956947504"></a> However, the planned switch from Borg to Omega had a few serious problems:
-->

[Omega](http://bit.ly/2HdcFJo) 旨在成为支持相同用例的更有原则、更清洁的 BORG 版本。<a id="ref-idm140087956947504"></a> 然而，从 Borg 到 Omega 的计划转换有一些严重的问题：

<!-- English original
- Borg continued to evolve as Omega was developed, so Omega was always chasing a moving target.
- Early estimates of the difficulty of improving Borg proved overly pessimistic, while the expectations for Omega proved overly optimistic (in practice, the grass isn’t always greener).
- We didn’t fully appreciate how difficult it would be to migrate from Borg to Omega. Millions of lines of configuration code across thousands of services and many SRE teams meant that the migration would be extremely costly in terms of engineering and calendar time. During the migration period, which would likely take years, we’d have to support and maintain both systems.
-->

- 随着 Omega 的发展，Borg 继续进化，因此 Omega 一直在追逐移动目标。
- 对改善 Borg 的难度的早期估计被证明过于悲观，而对 Omega 的期望被证明过于乐观（在实践中，草并不总是更绿）。
- 我们没有完全意识到从 Borg 迁移到 Omega 的难度。跨越数千个服务和许多 SRE 团队的数百万行配置代码意味着迁移将在工程和日历时间方面付出极大的代价。在可能需要数年时间的迁移期间，我们必须支持和维护这两个系统。

<!-- English original
<a id="ref-what_we_decided_to_do-id00025"></a>
-->

<a id="ref-what_we_decided_to_do-id00025"></a>

<!-- English original
<a id="sec-8"></a>
-->

<a id="sec-8"></a>

<!-- English original
#### What we decided to do
-->

#### 我们的方案

<!-- English original
[Eventually](https://sreworkbook.page.link/6DtX), we fed some of the ideas that emerged while designing Omega back into Borg. We also used many of Omega’s concepts to jump-start [Kubernetes](https://kubernetes.io/), an open source container management system.<a id="ref-idm140087956942416"></a>
-->

[最终](https://sreworkbook.page.link/6DtX)，我们提供了一些在将 Omega 设计回 Borg 时出现的想法。我们还使用了 Omega 的许多概念来快速启动 [Kubernetes](https://kubernetes.io/)，这是一个开源容器管理系统。<a id="ref-idm140087956942416"></a>

<!-- English original
<a id="ref-lessons_learned-id00026"></a>
-->

<a id="ref-lessons_learned-id00026"></a>

<!-- English original
<a id="sec-9"></a>
-->

<a id="sec-9"></a>

<!-- English original
#### Lessons learned
-->

#### 经验教训

<!-- English original
When considering a rewrite, think about the full project lifecycle, including development toward a moving target, a full migration plan, and extra costs you might incur during the migration time window. Wide APIs with lots of users are very hard to migrate. Don’t compare the expected result to your current system. Instead, compare the expected result to what your current system would look like if you invested the same effort in improving it. Sometimes a rewrite is the best way forward, but make sure you’ve weighed the costs and benefits and that you don’t underestimate the costs.
-->

在考虑重写时，请考虑整个项目生命周期，包括针对移动目标的开发、完整的迁移计划以及你在迁移时间窗口期间可能产生的额外成本。拥有大量用户的广泛 API 很难迁移。不要将预期结果与你当前的系统进行比较。相反，将预期的结果与你投入相同努力改进它的当前系统的外观进行比较。有时重写是最好的前进方式，但要确保你已经权衡了成本和收益，并且你不会低估成本。

<!-- English original
<a id="ref-regaining_simplicity"></a>
-->

<a id="ref-regaining_simplicity"></a>

<!-- English original
<a id="sec-10"></a>
-->

<a id="sec-10"></a>

<!-- English original
## Regaining Simplicity
-->

## 重归简洁

<!-- English original
Most simplification work consists of removing elements from a system. Sometimes simplification is direct (e.g., removing a dependency on an unused piece of data fetched from a remote system). Other times, simplification requires redesign. For example, two parts of a system might need access to the same remote data. Rather than fetch it twice, a simpler system might fetch the data once and forward the result.
-->

大多数简化工作包括从系统中删除元素。有时简化是直接的（例如，删除对从远程系统获取的未使用数据的依赖）。其他时候，简化需要重新设计。例如，系统的两个部分可能需要访问相同的远程数据。一个更简单的系统可以获取一次数据并转发结果，而不是获取两次。

<!-- English original
Whatever the work, leadership must ensure that simplification efforts are celebrated and explicitly prioritized. Simplification is efficiency—instead of saving compute or network resources, it saves engineering time and cognitive load. Treat successful simplification projects just as you treat useful feature launches, and measure and celebrate code addition and removal equally.<sup><a id="ref-ch07fn4-marker"></a>[4](#ref-ch07fn4)</sup> For example, Google’s intranet displays a “Zombie Code Slayer” badge for engineers that delete significant amounts of code.
-->

无论工作是什么，领导都必须确保庆祝和明确优先考虑简化工作。简化就是效率——它没有节省计算或网络资源，而是节省了工程时间和认知负荷。对待成功的简化项目，就像你处理有用的功能发布一样，并平等地衡量和庆祝代码添加和删除。<sup><a id="ref-ch07fn4-marker"></a>[4](#ref-ch07fn4)</sup> 例如，Google 的 Intranet 为删除大量代码的工程师显示了一个“Zombie Code Slayer”徽章。

<!-- English original
Simplification is a feature. You need to prioritize and staff simplification projects and reserve time for SREs to work on them. If product developers and SREs do not see simplification projects as beneficial to their careers, they won’t undertake these projects. Consider making simplicity an explicit goal for particularly complex systems or overloaded teams. Create a separate bucket of time to do this work. For example, reserve 10% of engineering project time for “simplicity” projects.<sup><a id="ref-ch07fn5-marker"></a>[5](#ref-ch07fn5)</sup>
-->

简化是一个特征。你需要优先考虑和人员简化项目，并为 SRE 预留时间来处理这些项目。如果产品开发人员和 SRE 不认为简化项目对他们的职业有益，他们就不会承担这些项目。考虑使简单化成为特别复杂的系统或超载团队的明确目标。创建一个单独的时间桶来完成这项工作。例如，为“简单”项目保留 10% 的工程项目时间。<sup><a id="ref-ch07fn5-marker"></a>[5](#ref-ch07fn5)</sup>

<!-- English original
> **Note**
>
> <strong>Reader action:</strong> Have engineers brainstorm known complexities in the system and discuss ideas to reduce them.
-->

> **注意**
>
> <strong>读者行动：</strong> 让工程师集思广益系统中已知的复杂性，并讨论减少它们的想法。

<!-- English original
As a system grows in complexity, there is a temptation to split SRE teams, focusing each new team on smaller parts of the system. While this is sometimes necessary, the reduced scope of the new teams might lessen their motivation or ability to drive larger simplification projects. Consider designating a small rotating group of SREs who maintain working knowledge of the entire stack (likely with less depth), and can push for conformity and simplification across it.
-->

随着系统复杂性的增长，人们很容易将 SRE 团队分开，将每个新团队集中在系统的较小部分上。虽然这有时是必要的，但新团队的缩小范围可能会降低他们推动更大简化项目的动力或能力。考虑指定一个小的旋转组，他们保持整个堆栈的工作知识（可能深度较小），并且可以推动整个堆栈的一致性和简化。

<!-- English original
As previously mentioned, the act of diagramming your system can help you identify deeper design problems that hinder your ability to understand the system and predict its behavior. For example, when diagramming your system, you might look for the following:
-->

如前所述，绘制你的系统的行为可以帮助你识别更深层次的设计问题，这些问题阻碍了你理解系统和预测其行为的能力。例如，在绘制系统时，你可能会查找以下内容：

<!-- English original
**<dfn>Amplification</dfn>**
-->

**<dfn>放大</dfn>**

<!-- English original
When a call returns an error or times out and is retried on several levels, it causes the total number of RPCs to multiply.
-->

当调用返回错误或超时并在多个级别上重试时，它会导致 RPC 的总数相乘。

<!-- English original
**<dfn>Cyclic dependencies</dfn>**
-->

**<dfn>循环依赖</dfn>**

<!-- English original
When a component depends on itself (often indirectly), system integrity can be gravely compromised—in particular, a cold start of the whole system might become impossible.
-->

当一个组件依赖于自身（通常是间接的）时，系统的完整性可能会受到严重损害——特别是整个系统的冷启动可能变得不可能。

<!-- English original
<a id="ref-case_study_3_simplification_of_the_displa"></a>
-->

<a id="ref-case_study_3_simplification_of_the_displa"></a>

<!-- English original
<a id="sec-11"></a>
-->

<a id="sec-11"></a>

<!-- English original
### Case Study 3: Simplification of the Display Ads Spiderweb
-->

### 案例三：理清展示广告系统的复杂关系

<!-- English original
<a id="ref-background-id00027"></a>
-->

<a id="ref-background-id00027"></a>

<!-- English original
<a id="sec-12"></a>
-->

<a id="sec-12"></a>

<!-- English original
#### Background
-->

#### 背景

<!-- English original
Google’s Display Ads business has many related products, including some that originated from acquisitions (DoubleClick, AdMob, Invite Media, etc.).<a id="ref-idm140087956918144"></a><a id="ref-idm140087956917504"></a> These products had to be adapted to work with Google infrastructure and existing products. For example, we wanted a website using DoubleClick for Publishers to be able to show ads chosen by Google’s AdSense; similarly, we wanted bidders using DoubleClick Bid Manager to have access to the real-time auctions run on Google’s Ad Exchange.
-->

Google 的展示广告业务有许多相关产品，包括一些源自收购（DoubleClick、AdMob、邀请媒体等）的产品。<a id="ref-idm140087956918144"></a><a id="ref-idm140087956917504"></a> 这些产品必须适用于与 Google 基础设施和现有产品配合使用。例如，我们希望使用 DoubleClick for Publishers 的网站能够展示由 Google 的 AdSense 选择的广告；同样，我们希望使用 DoubleClick Bid Manager 的投标人能够访问在 Google 的 Ad Exchange 上进行的实时拍卖。

<!-- English original
These independently developed products formed a system of interconnected backends that was difficult to reason about. Observing what happened to traffic as it passed through components was difficult, and provisioning the right amount of capacity for each piece was inconvenient and imprecise. At one point, we added tests to make sure we had removed all infinite loops in the query flow.
-->

这些独立开发的产品形成了一个相互连接的后端系统，很难推理。观察通过组件时发生的流量情况是很困难的，为每件作品提供适量的容量是不方便和不精确的。在某一时刻，我们添加了测试以确保我们删除了查询流中的所有无限循环。

<!-- English original
<a id="ref-what_we_decided_to_do-id00028"></a>
-->

<a id="ref-what_we_decided_to_do-id00028"></a>

<!-- English original
<a id="sec-13"></a>
-->

<a id="sec-13"></a>

<!-- English original
#### What we decided to do
-->

#### 我们的方案

<!-- English original
Ads serving SREs were the natural drivers for standardization: while each component had a specific developer team, SREs were on-call for the entire stack. One of our first undertakings was to draft uniformity standards and work with developer teams to incrementally adopt them. These standards:
-->

服务 SRE 的广告是标准化的自然驱动力：虽然每个组件都有一个特定的开发团队，但整个堆栈的值班都是值班的。我们的首要任务之一是起草统一性标准，并与开发团队合作逐步采用它们。这些标准：

<!-- English original
- Established a single way to copy large data sets
- Established a single way to perform external data lookups
- Provided common templates for monitoring, provisioning, and configuration
-->

- 建立了复制大型数据集的单一方法
- 建立了执行外部数据查找的单一方法
- 提供用于监控、配置和配置的常用模板

<!-- English original
Before this initiative, separate <a id="ref-idm140087956913520"></a>programs provided frontend and auction functionality for each product. As shown in [Figure 7-1](#ref-previouslycomma_an_ad_request_might_hit_b), when an ad request might hit two targeting systems, we rewrote the request to meet the expectations of the second system. This required additional code and processing, and it also opened the possibility of undesirable loops.
-->

在此倡议之前，单独的 <a id="ref-idm140087956913520"></a> 程序为每个产品提供了前端和拍卖功能。如 [图 7-1](#ref-previouslycomma_an_ad_request_might_hit_b) 所示，当一个广告请求可能到达两个定位系统时，我们重写了请求以满足第二个系统的期望。这需要额外的代码和处理，它也开启了不良循环的可能性。

<!-- English original
<a id="ref-previouslycomma_an_ad_request_might_hit_b"></a>
-->

<a id="ref-previouslycomma_an_ad_request_might_hit_b"></a>

<!-- English original
![Previously, an ad request might hit both the AdMob and AdSense systems](assets/tsrw_0701.png)
-->

![以前，广告请求可能会同时访问 AdMob 和 AdSense 系统](assets/tsrw_0701.png)

<!-- English original
<em>Figure 7-1. Previously, an ad request might hit both the AdMob and AdSense systems</em>
-->

<em>图 7-1　以前，广告请求可能会同时访问 AdMob 和 AdSense 系统</em>

<!-- English original
To simplify the system, we added logic to common programs that satisfied all of our use cases, along with flags to guard the programs. Over time, we removed the flags and consolidated the functionality into fewer server backends.
-->

为了简化系统，我们在通用程序中添加了满足我们所有用例的逻辑，以及用于保护程序的标志。随着时间的推移，我们删除了标志并将功能整合到更少的服务器后端。

<!-- English original
Once the servers were unified, the auction server could talk to both targeting servers directly. As shown in [Figure 7-2](#ref-unified_auction_server_now_performs_a_dat), when multiple targeting servers needed data lookups, the lookup needed to happen only once in the unified auction server.
-->

一旦服务器统一，拍卖服务器就可以直接与两个目标服务器通信。如[图 7-2](#ref-unified_auction_server_now_performs_a_dat)所示，当多个定位服务器需要数据查找时，在统一拍卖服务器中只需要进行一次查找。

<!-- English original
<a id="ref-unified_auction_server_now_performs_a_dat"></a>
-->

<a id="ref-unified_auction_server_now_performs_a_dat"></a>

<!-- English original
![The unified auction server now performs a data lookup only once](assets/tsrw_0702.png)
-->

![统一拍卖服务器现在只执行一次数据查找](assets/tsrw_0702.png)

<!-- English original
<em>Figure 7-2. The unified auction server now performs a data lookup only once</em>
-->

<em>图 7-2　统一拍卖服务器现在只执行一次数据查找</em>

<!-- English original
<a id="ref-lessons_learned-id00029"></a>
-->

<a id="ref-lessons_learned-id00029"></a>

<!-- English original
<a id="sec-14"></a>
-->

<a id="sec-14"></a>

<!-- English original
#### Lessons learned
-->

#### 经验教训

<!-- English original
It’s best to integrate an already running system into your own infrastructure incrementally.
-->

最好将已经运行的系统逐步集成到你自己的基础设施中。

<!-- English original
Just as the presence of very similar functions in a single program represents a “code smell” that indicates deeper design problems, redundant lookups in a single request represent a “system smell.”
-->

正如单个程序中非常相似的功能的存在代表了表示更深的设计问题的“代码气味”一样，单个请求中的冗余查找代表了“系统气味”。

<!-- English original
When you create well-defined standards with buy-in from SRE and developers, you can provide a clear blueprint for removing complexity that managers are more likely to endorse and reward.
-->

当你通过 SRE 和开发人员的支持创建明确定义的标准时，你可以提供清晰的蓝图来消除管理人员更有可能认可和奖励的复杂性。

<!-- English original
<a id="ref-case_study_4_running_hundreds_of_microser"></a>
-->

<a id="ref-case_study_4_running_hundreds_of_microser"></a>

<!-- English original
<a id="sec-15"></a>
-->

<a id="sec-15"></a>

<!-- English original
### Case Study 4: Running Hundreds of Microservices on a Shared Platform
-->

### 案例四：在共享平台上运行数百个微服务

<!-- English original
<em>by Mike Curtis</em>
-->

<em>作者：Mike Curtis</em>

<!-- English original
<a id="ref-background-id00030"></a>
-->

<a id="ref-background-id00030"></a>

<!-- English original
<a id="sec-16"></a>
-->

<a id="sec-16"></a>

<!-- English original
#### Background
-->

#### 背景

<!-- English original
Over the past 15 years, Google has developed multiple successful product verticals (Search, Ads, and Gmail, to name a few) and produced a steady stream of new and refactored systems.<a id="ref-idm140087956893568"></a><a id="ref-idm140087956891808"></a> Many of these systems have a dedicated SRE team and a corresponding domain-specific production stack that includes a bespoke development workflow, continuous integration and continuous delivery (CI/CD) software cycles, and monitoring. These unique production stacks incur significant overhead in terms of maintenance, development costs, and independent SRE engagement. They also make it harder to move services (or engineers!) between teams, or to add new services.
-->

在过去的 15 年中，Google 开发了多个成功的垂直产品（搜索、广告和 Gmail 等），并生产了源源不断的新系统和重构系统。<a id="ref-idm140087956893568"></a><a id="ref-idm140087956891808"></a> 许多这些系统都有一个专门的 SRE 团队和一个相应的特定领域的生产堆栈，其中包括定制的开发工作流程、持续集成和连续交付（CI/CD） 软件周期以及监控。这些独特的生产堆栈在维护、开发成本和独立 SRE 参与方面会产生大量开销。它们还使团队之间移动服务（或工程师！）变得更加困难，或添加新服务。

<!-- English original
<a id="ref-what_we_decided_to_do-id00031"></a>
-->

<a id="ref-what_we_decided_to_do-id00031"></a>

<!-- English original
<a id="sec-17"></a>
-->

<a id="sec-17"></a>

<!-- English original
#### What we decided to do
-->

#### 我们的方案

<!-- English original
A set of SRE teams in the social networking space worked to converge the production stacks for their services into a single managed microservices platform, managed by a single group of SREs. The shared platform is compliant with best practices, and it bundles and automatically configures many previously underused features that improve reliability and facilitate debugging. Regardless of their SRE engagement level, new services within the scope of the SRE team were required to use the common platform, and legacy services had to either migrate to the new platform or be phased out.
-->

社交网络领域的一组 SRE 团队致力于将其服务的生产堆栈汇聚成一个由单个 SRE 组管理的托管微服务平台。共享平台符合最佳实践，它捆绑并自动配置许多以前未被使用的功能，以提高可靠性并促进调试。无论他们的 SRE 参与程度如何，SRE 团队范围内的新服务都需要使用公共平台，而遗留服务必须要么迁移到新平台，要么被逐步淘汰。

<!-- English original
After its success in the social network space, the shared platform is gaining adoption with other SRE and non-SRE teams across Google.
-->

在社交网络领域取得成功后，该共享平台正在与 Google 的其他 SRE 和非 SRE 团队一起采用。

<!-- English original
<a id="ref-design"></a>
-->

<a id="ref-design"></a>

<!-- English original
<a id="sec-18"></a>
-->

<a id="sec-18"></a>

<!-- English original
#### Design
-->

#### 设计

<!-- English original
We used microservices so we could quickly update and deploy features—a single monolithic service changes slowly. Services are <em>managed</em>, not <em>hosted</em>: rather than removing control and responsibility from individual teams, we empower them to manage their services effectively themselves. We provide workflow tools that service teams can use to release, monitor, and more.
-->

我们使用了微服务，因此我们可以快速更新和部署功能——单一的单一服务会缓慢变化。服务是 <em>管理的</em>，而不是 <em>托管的</em>：我们没有从各个团队中取消控制和责任，而是授权他们自己有效地管理服务。我们提供服务团队可用于发布、监控等的工作流工具。

<!-- English original
The tools we provide include a UI, API, and a command-line interface that SREs and developers use to interact with their stack. The tools make the developer experience feel unified, even when it involves many underlying systems.
-->

我们提供的工具包括 UI、API 和 SRE 和开发人员用来与其堆栈交互的命令行界面。这些工具使开发人员体验感觉统一，即使它涉及许多底层系统。

<!-- English original
<a id="ref-outcomes"></a>
-->

<a id="ref-outcomes"></a>

<!-- English original
<a id="sec-19"></a>
-->

<a id="sec-19"></a>

<!-- English original
#### Outcomes
-->

#### 成效

<!-- English original
The platform’s high quality and feature set had an unexpected benefit: developer teams can run hundreds of services without any deep SRE engagement.
-->

该平台的高质量和功能集具有意想不到的优势：开发团队可以在没有任何深度 SRE 参与的情况下运行数百种服务。

<!-- English original
The common platform also changed the SRE-developer relationship. As a result, <em>tiered</em> SRE engagement is becoming common at Google.<a id="ref-idm140087956881552"></a> Tiered engagement includes a spectrum of SRE involvement, ranging from light consulting and design reviews to deep engagement (i.e., SREs share on-call duties).
-->

公共平台也改变了 SRE-开发者的关系。因此，<em>分层的</em> SRE 参与在 Google 上变得越来越普遍。<a id="ref-idm140087956881552"></a> 分层参与包括一系列 SRE 参与，从轻型咨询和设计审查到深入参与（即 SRE 共享值班职责）。

<!-- English original
<a id="ref-lessons_learned-id00032"></a>
-->

<a id="ref-lessons_learned-id00032"></a>

<!-- English original
<a id="sec-20"></a>
-->

<a id="sec-20"></a>

<!-- English original
#### Lessons learned
-->

#### 经验教训

<!-- English original
Shifting from sparse or ill-defined standards to a highly standardized platform is a long-term investment. Each step might feel incremental, but ultimately, these steps reduce overhead and make running services at scale possible.
-->

从稀疏或定义不明确的标准转向高度标准化的平台是一项长期投资。每一步都可能让人感到渐进，但最终，这些步骤减少了开销并使大规模运行服务成为可能。

<!-- English original
It’s important that developers see the value in such a transition. Aim for incremental productivity wins that are unlocked at each stage of development. Don’t try to convince people to perform a huge refactor that pays off only at the very end.
-->

开发人员看到这种过渡的价值很重要。争取在每个开发阶段解锁的增量生产力胜利。不要试图说服人们执行一个仅在最后才有回报的巨大重构。

<!-- English original
<a id="ref-case_study_5_pdns_no_longer_depends_on_it"></a>
-->

<a id="ref-case_study_5_pdns_no_longer_depends_on_it"></a>

<!-- English original
<a id="sec-21"></a>
-->

<a id="sec-21"></a>

<!-- English original
### Case Study 5: pDNS No Longer Depends on Itself
-->

### 案例五：消除 pDNS 对自身的依赖

<!-- English original
<a id="ref-background-id00033"></a>
-->

<a id="ref-background-id00033"></a>

<!-- English original
<a id="sec-22"></a>
-->

<a id="sec-22"></a>

<!-- English original
#### Background
-->

#### 背景

<!-- English original
When a client in Google production wants to look up the IP address for a service, it often uses a lookup service called Svelte.<a id="ref-idm140087956870608"></a><a id="ref-idm140087956873616"></a> In the past, to find the IP address for Svelte, the client used a Google naming service called pDNS (Production DNS). The pDNS service is accessed through a load balancer, which looks up the IP addresses for the actual pDNS servers…using Svelte.<a id="ref-idm140087956865248"></a>
-->

当 Google 生产中的客户想要查找服务的 IP 地址时，它通常使用名为 Svelte 的查找服务。<a id="ref-idm140087956870608"></a><a id="ref-idm140087956873616"></a> 过去，为了找到 Svelte 的 IP 地址，客户端使用了名为 PDNS（生产 DNS）的 Google 命名服务。PDNS 服务通过负载均衡器访问，该负载均衡器使用 svelte 查找实际 PDNS 服务器的 IP 地址。<a id="ref-idm140087956865248"></a>

<!-- English original
<a id="ref-problem_statement-id00034"></a>
-->

<a id="ref-problem_statement-id00034"></a>

<!-- English original
<a id="sec-23"></a>
-->

<a id="sec-23"></a>

<!-- English original
#### Problem statement
-->

#### 问题描述

<!-- English original
pDNS had a transitive dependency on itself, which was unintentionally introduced at some point and only later identified as a reliability concern. Lookups normally didn’t run into issues because the pDNS service is replicated, and the data needed to break out of the dependency loop was always available somewhere in Google production. However, a cold start would have been impossible. In the words of one SRE, “We were like cave dwellers who could only light fires by running with a torch lit from the last campfire.”
-->

PDNS 对自身有一个可传递的依赖性，这在某个时候是无意引入的，后来才被确定为可靠性问题。查找通常不会遇到问题，因为 PDNS 服务是复制的，并且突破依赖循环所需的数据始终在 Google 生产中的某个地方可用。然而，冷启动是不可能的。用一个 SRE 的话来说，“我们就像洞穴居民，只能用最后一个篝火上点燃的火炬来点燃火焰。”

<!-- English original
<a id="ref-what_we_decided_to_do-id00035"></a>
-->

<a id="ref-what_we_decided_to_do-id00035"></a>

<!-- English original
<a id="sec-24"></a>
-->

<a id="sec-24"></a>

<!-- English original
#### What we decided to do
-->

#### 我们的方案

<!-- English original
We modified a low-level component in Google production to maintain a list of current IP addresses for nearby Svelte servers in local storage for all Google production machines. In addition to breaking the circular dependency described earlier, this change also eliminated an implicit dependency on pDNS for most other Google services.
-->

我们修改了 Google 生产中的低级组件，以维护所有 Google 生产机器的本地存储中附近 Svelte 服务器的当前 IP 地址列表。除了打破前面描述的循环依赖之外，此更改还消除了大多数其他 Google 服务对 PDN 的隐式依赖。

<!-- English original
To avoid similar issues, we also introduced a method for whitelisting the set of services allowed to communicate with pDNS, and slowly worked to reduce that set. As a result, each service lookup in production now has a simpler and more reliable path through the system.
-->

为了避免类似的问题，我们还引入了一种将允许与 PDNS 通信的服务集列入白名单的方法，并慢慢地减少了该集合。因此，生产中的每个服务查找现在都有一个更简单、更可靠的系统路径。

<!-- English original
<a id="ref-lessons_learned-id00036"></a>
-->

<a id="ref-lessons_learned-id00036"></a>

<!-- English original
<a id="sec-25"></a>
-->

<a id="sec-25"></a>

<!-- English original
#### Lessons learned
-->

#### 经验教训

<!-- English original
Be careful about your service’s dependencies—use an explicit whitelist to prevent accidental additions. Also, be on the lookout for circular dependencies.
-->

小心服务的依赖关系——使用明确的白名单来防止意外添加。另外，要留意循环依赖。

<!-- English original
<a id="ref-conclusion-id00037"></a>
-->

<a id="ref-conclusion-id00037"></a>

<!-- English original
<a id="sec-26"></a>
-->

<a id="sec-26"></a>

<!-- English original
## Conclusion
-->

## 结语

<!-- English original
Simplicity is a natural goal for SREs because simple systems tend to be reliable and easy to run. It’s not easy to quantitatively measure simplicity (or its inverse, complexity) for distributed systems, but there are reasonable proxies, and it’s worth picking some and working to improve them.
-->

简单性是 SRE 的自然目标，因为简单的系统往往可靠且易于运行。对分布式系统进行定量测量简单性（或逆向复杂性）并不容易，但有合理的代理，值得挑选一些并努力改进它们。

<!-- English original
Because of their end-to-end understanding of a system, SREs are in an excellent position to identify, prevent, and fix sources of complexity, whether they are found in software design, system architecture, configuration, deployment processes, or elsewhere. SREs should be involved in design discussions early on to provide their unique perspective about the costs and benefits of alternatives, with a particular eye toward simplicity. SREs can also proactively develop standards to homogenize production.
-->

由于他们对系统的端到端理解，SRE 处于识别、预防和修复复杂性来源的绝佳位置，无论它们是在软件设计、系统架构、配置、部署过程中还是在其他地方找到。SRE 应尽早参与设计讨论，以提供他们对替代品成本和收益的独特视角，特别关注简单性。SRE 还可以主动制定标准以使生产同质化。

<!-- English original
As an SRE, pushing for simplicity is an important part of your job description. We strongly recommend that SRE leadership empower SRE teams to push for simplicity, and to explicitly reward these efforts. Systems inevitably creep toward complexity as they evolve, so the fight for simplicity requires continuous attention and commitment—but it is very much worth pursuing.<a id="ref-idm140087956856864"></a>
-->

作为一个 SRE，推动简单是你工作描述的重要组成部分。我们强烈建议 SRE 领导授权 SRE 团队推动简单化，并明确奖励这些努力。随着系统的发展，系统不可避免地向复杂性蔓延，因此争取简单性需要持续的关注和承诺——但它非常值得追求。<a id="ref-idm140087956856864"></a>

<!-- English original
## Notes
-->

## 注释

<!-- English original
<a id="ref-ch07fn1"></a><sup>[1](#ref-ch07fn1-marker)</sup> If you’re interested in learning more, read this recent [review](https://arxiv.org/abs/1608.01533) of trends in software complexity, or read Horst Zuse, <em>Software Complexity: Measures and Methods</em> (Berlin: Walter de Gruyter, 1991).
-->

<a id="ref-ch07fn1"></a><sup>[1](#ref-ch07fn1-marker)</sup> 如果你有兴趣了解更多信息，请阅读最近的 [评论](https://arxiv.org/abs/1608.01533) 软件复杂性趋势，或阅读 Horst Zuse，<em>软件复杂性：措施和方法</em>（柏林：Walter de Gruyter，1991)。

<!-- English original
<a id="ref-ch07fn2"></a><sup>[2](#ref-ch07fn2-marker)</sup> Although there are examples of it—for example, [“Automated Formal Reasoning about AWS Systems”](http://bit.ly/2spRz6g).
-->

<a id="ref-ch07fn2"></a><sup>[2](#ref-ch07fn2-marker)</sup> 尽管有一些例子——例如，[“关于 AWS 系统的自动化形式推理”](http://bit.ly/2spRz6g)。

<!-- English original
<a id="ref-ch07fn3"></a><sup>[3](#ref-ch07fn3-marker)</sup> As a result, SRE may be a useful investment for product development leads who wish to attack complexity as a proxy for technical debt, but find it hard to justify that work within the scope of their existing team.
-->

<a id="ref-ch07fn3"></a><sup>[3](#ref-ch07fn3-marker)</sup> 因此，SRE 可能是对希望将复杂性作为技术债务的代表来攻击复杂性的产品开发领导者的有用投资，但很难证明其现有团队范围内的工作是合理的。

<!-- English original
<a id="ref-ch07fn4"></a><sup>[4](#ref-ch07fn4-marker)</sup> As Dijkstra [said](http://bit.ly/2xwycxq), “If we wish to count lines of code, we should not regard them as ‘lines produced’ but as ‘lines spent.’”
-->

<a id="ref-ch07fn4"></a><sup>[4](#ref-ch07fn4-marker)</sup> 正如 Dijkstra [说的](http://bit.ly/2xwycxq)，“如果我们希望计算代码行，我们不应该将它们视为‘产生的行’，而是将它们视为‘行驶的线’。”

<!-- English original
<a id="ref-ch07fn5"></a><sup>[5](#ref-ch07fn5-marker)</sup> Reserving some portion of time for simplicity projects (10%, for example) doesn’t mean the team has a green light to introduce complexity with the other 90%. It just means you are setting aside some effort with the specific goal of simplification.
-->

<a id="ref-ch07fn5"></a><sup>[5](#ref-ch07fn5-marker)</sup> 为 Simplicity 项目（例如 10%）保留部分时间并不意味着团队有绿灯来引入其他 90% 的复杂性。这只是意味着你正在为简化的特定目标留出一些努力。
