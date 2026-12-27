{
  "title": "第 14 章　测试",
  "heading": "第 14 章　测试",
  "weight": 25,
  "translationKey": "sre-2e/14-testing",
  "original": false,
  "math": false,
  "previous": "13-automation-and-tooling",
  "following": "15-capacity-planning"
}

> **机器翻译**：本页为机器翻译初稿，部分内容已校订。 [参与人工审校](https://github.com/YAPDS/sre_guide/issues/25)

<!-- English original
# Chapter 14. Testing
-->


<!-- English original
<a id="ref-ch14"></a>
-->

<a id="ref-ch14"></a>

<!-- English original
*By Aman Shaikh, Elliot Williams, Forrest Seiwald, Joanna Wijntjes, Joon Lee, Niall Richard Murphy, Nicholas Crespi, Thomas C. Hubschman, and Yuri Grinshteyn<br> with Alex Perry, Max Luebbe, and Carmela Quinito*
-->

*作者：Aman Shaikh、Elliot Williams、Forrest Seiwald、Joanna Wijntjes、Joon Lee、Niall Richard Murphy、Nicholas Crespi、Thomas C. Hubschman、Yuri Grinshteyn<br>协作者：Alex Perry、Max Luebbe、Carmela Quinito*

<!-- English original
In 1882, Benjamin Brewster<a id="ref-id2094"></a> wrote in a Yale student magazine: “In theory, theory and practice are the same; in practice, they are not.” This is as good a one-sentence summary of why testing exists as there is. It is also a clue about why testing is more important than ever in today’s era of massive distributed systems, complex production environments, and rapidly expanding deployment of AI-authored or AI-related software, none of which would be possible without it.
-->

1882 年，本杰明·布鲁斯特<a id="ref-id2094"></a>在耶鲁大学学生杂志上写道："在理论上，理论和实践是相同的；在实际上，它们是相同的". 这是对为什么存在测试的一判决式总结，和现在一样好。也说明为何在当今大规模分布式系统，复杂生产环境，以及 AI-作者或 AI-相关软件的迅速扩张部署，没有它，测试就无从谈起。

<!-- English original
You’ve probably mostly encountered testing in the context of the software development lifecycle (SDLC), where it’s the phase before deployment and, as a result, before the new software gets put in front of users. This traditional role of <a id="ref-id2095"></a>testing is *probably* still the most common way it’s used today, though that’s changing fast. Conventionally, there’s some kind of procedure, sometimes manual, sometimes automatic, and often it’s a gating procedure: you have to pass the tests before software gets deployed. The tests are understood to provide some assurance that the software works, and there’s some evidence to suggest that the sooner you catch an error, the “cheaper” it is to fix, and the better for customers.<sup><a id="ref-id2096-marker"></a>[1](#ref-id2096)</sup> Similarly, it’s understood that having fixed the error, the tests pass, the software is released (or escapes) into production, and everyone can relax. Well, needless to say, it’s more complicated than that.
-->

软件开发生命周期（SDLC），也就是部署之前的阶段，也因此在新软件被放在用户面前之前。传统角色<a id="ref-id2095"></a>测试*可能吧可能吧可能*至今仍是当今最常用的方式，通常，有些程序，有时是人工的，有时是自动的，而且常常是一个调味程序：在软件被部署之前，你必须经过测试。测试被理解为提供了软件起作用的某种保证，并且有一些证据表明，越早发现错误，“便宜”它就越能修复，对客户来说也越好。<sup><a id="ref-id2096-marker"></a>[1](#ref-id2096)</sup> 同样，人们也理解，已经修好了错误，测试通过，软件被放出（或逃出）生产，每个人都可以放松。更复杂的是，

<!-- English original
The reason we opened this chapter with Brewster’s quote is because one key idea underlying testing doesn’t really receive enough attention, and it provides a useful framework for understanding testing as a whole: *testing is a substitute for a fully accurate world model*. If we had a fully accurate simulation of the world where we just had to set it up and let it run to establish whether or not the software was safe, testing would be superfluous. As a result, testing can be thought of as the process by which you establish the degree to which your model of the world—primarily mental, but also systemic—is inaccurate. Obviously, whether or not the software has bugs is part of that world model, but for the larger software systems we’re working with today, the assumptions that your software makes are part of how your software breaks.
-->

我们用布鲁斯特的引文打开这一章的原因是，测试背后的关键理念并没有得到足够的关注，并为理解测试整体提供了一个有用的框架：*测试取代了完全准确的世界模型*。如果我们能完全准确地模拟一下我们刚刚必须建立的世界让它运行起来来确定软件是否安全，测试将是多余的。因此，可以认为，测试是确定你的世界模式——主要是精神模式，但也包括系统模式——在多大程度上不准确的过程。显然，无论软件是否有错误，都是世界模型的一部分，但是对于我们今天正在合作的更大的软件系统，你的软件制造的假设是软件如何破裂的一部分。

<!-- English original
<a id="sec-1"></a>
-->

<a id="sec-1"></a>

<!-- English original
## Testing Basics
-->

## 测试基础

<!-- English original
Testing is obviously<a id="ref-id2097"></a> a very broad field of activity, and we can’t treat it exhaustively here, for many reasons. There are, however, certain basics it makes sense to cover.
-->

测试显然<a id="ref-id2097"></a>是一个非常广泛的活动领域，然而，它也有一些基本内容，值得加以说明。

<!-- English original
First, nomenclature. There are different types of testing; not all of them enjoy a firm definition, and they sometimes overlap, but it’s useful to be able to distinguish them regardless. [Table 14-1](#ref-ch14_table_01) outlines the types we will talk about. There are, of course, *many* others.
-->

首先，术语。测试有不同类型；并非所有测试都享有坚定的定义，有时它们重叠，但不管怎样，都有必要加以区分。[表 14-1](#ref-ch14_table_01) 概述了我们将讨论的类型。当然还有*数量*其他的。

<!-- English original
<a id="ref-ch14_table_01"></a>
-->

<a id="ref-ch14_table_01"></a>

<!-- English original
**Table 14-1. Basic test types**

| **Test type** | **Domain** | **Purpose** |
| --- | --- | --- |
| Unit tests | Functions in the same codebase | Test your assumptions about how your own functions work, within function scope. |
| Integration tests | Across a codebase | Test the mutual interactions between classes or long execution chains that might have been written by different organizations (with different models of the world). |
| System tests | Across other software systems | Test the complexity of multiple interacting software systems. |
| Fault injection, resilience testing, and chaos engineering | Across subcomponents or external dependencies | Test how a system responds to failure of a component, subcomponent, assumption, etc. |
| Production tests | Production (runtime tests) | Test how a system responds to actual problems in production at runtime. A more general case of the previous table entry. |
| Agentic testing | Software authoring agents | Improve and guide agentic software development. |
-->

**表 14-1. 基本测试类型**

| **测试类型** | **域名** | **目的** |
| --- | --- | --- |
| 单元测试 | 同一编码库中的函数 | 测试您关于您自身功能如何运行的假设，属于函数范畴。 |
| 集成测试 | 穿过一个密码库 | 测试不同组织（与世界不同模式）可能书写的各阶级或长执行链之间的相互互动。 |
| 系统测试 | 跨越其他软件系统 | 测试多种交互软件系统的复杂性。 |
| 错注，韧性测试，和混乱工程 | 跨子组件或外部依赖 | 测试一个系统如何响应一个组件，子组件，假设等的失败。 |
| 生产环境测试 | 生产（运行时间测试） | 测试系统如何在运行时间对生产中的实际问题作出反应。上一个表格条目的更一般的案例。 |
| 智能体测试 | 软件作者智能体 | 完善和指导智能体辅助的软件开发。 |

<!-- English original
Some test types apply closer to the code level, and some apply at the system or environment level. While SRE encounters both ends of the spectrum, we usually concern ourselves with testing toward the system/environment end. Another dimension is how close to production the testing takes place. Many organizations today use a staging or <a id="ref-tstng_env"></a><a id="ref-env_tst"></a>quality assurance (QA) environment for testing, to prevent failures from affecting real users. All of the test types described in [Table 14-1](#ref-ch14_table_01) *can* take place in staging/QA environments or similar, though fault injection is more usefully done in production itself.
-->

一些测试类型应用更接近代码级别，有些应用在系统或环境级别。SRE 遇到两端的频谱，我们通常关心的是系统/环境端的测试。另一个方面是测试的进行程度与生产程度有多近。许多组织今天使用一个中转或<a id="ref-tstng_env"></a><a id="ref-env_tst"></a>质量保证（QA）环境进行测试，以防止故障影响真正的用户。[表 14-1](#ref-ch14_table_01)*能够*所述的所有试验类型都发生在中转/QA 环境或类似环境中，尽管在生产本身中，错投更有用。

<!-- English original
That said, there is a hugely important movement that advocates for testing in production (TiP)<a id="ref-id2098"></a><a id="ref-id2099"></a> instead, acknowledging that if most of these testing approaches are, in some sense, proxies for the real world, and sometimes they are ineffective proxies, the best way to get closer to the real world is to test in production. According to this view, one just pushes to production directly, but in a specifically controlled way, so the damage to users is limited<a id="ref-id2100"></a><a id="ref-id2101"></a> and you get good feedback on what your push resulted in.
-->

尽管如此，还是有一场巨大的重要运动，主张在生产中进行测试（TiP）<a id="ref-id2098"></a><a id="ref-id2099"></a>，而承认如果这些测试方法大多在某种程度上是真实世界的代名词，有时是无效代名词，那么接近真实世界的最佳方式就是在生产中进行测试。根据这一观点，一个人只是直接推向生产，但以特定控制的方式，所以对用户的破坏是有限的<a id="ref-id2100"></a><a id="ref-id2101"></a>，而你得到的对于你推力所导致结果的好反馈。

<!-- English original
We’ll cover all this in more detail later, but we wanted to note up front that testing is a phase of the SDLC that SRE, or production engineering more broadly, is deeply involved in. We might not be doing test-driven development (TDD) for feature development (though some of us are), but we’re often found writing tests, running tests, worrying about and fixing gaps in test coverage, thinking about how to run a staging environment effectively, and in general using testing as one of our most powerful techniques for protecting users. We also use tests to develop a broader understanding of the types of failure that a system can undergo, which provides a sense of the system’s resilience. By analogy with another TDD, this is test-driven deployment!
-->

测试是试验阶段。SDLC 说 SRE 或生产工程更广义地说，深入参与。我们可能不会为特性开发（尽管我们有些人是）进行测试驱动开发（TDD），但我们经常发现我们进行写作测试，进行测试，担心和弥补测试覆盖面的空白，考虑如何有效地运行一个中转环境，并且一般将测试作为我们保护用户的最强技术之一。我们还利用测试来对系统可能发生的故障类型形成更广泛的理解，这提供了系统感韧性。与另一个 TDD 类推，这是测试驱动的部署！

<!-- English original
The rest of this chapter describes how Google SRE thinks about testing and aims to help inform your own approach to testing.
-->

本章的其余部分描述了 GoogleSRE 如何思考测试，并旨在帮助您了解自己的测试方法。

<!-- English original
<a id="sec-2"></a>
-->

<a id="sec-2"></a>

<!-- English original
### Models of Testing
-->

### 测试模型

<!-- English original
It can be useful to start your <a id="ref-tst_mod_hiertst"></a><a id="ref-hiertst"></a><a id="ref-mods_hiertsts"></a>testing journey with a simplified mental model ([Figure 14-1](#ref-ch14_fig01)). In this “testing pyramid” framework, traditional software testing begins with unit tests. Testing of more complex functionality is then layered on top in stages. In that sense, this model represents the spectrum of testing from function-local to system-wide, and we introduce complexity gradually.
-->

以简化的心理模型（[图 14-1](#ref-ch14_fig01)）开始你的<a id="ref-tst_mod_hiertst"></a><a id="ref-hiertst"></a><a id="ref-mods_hiertsts"></a>测试旅程是有用的。在这个“测试金字塔”框架内，传统的软件测试首先要进行单位测试。然后，对更复杂的功能进行测试，然后在顶端分层进行。从这个意义上讲，这个模型代表了从功能-局部到全系统的测试范围，我们逐渐引入复杂性。

<!-- English original
<a id="ref-ch14_fig01"></a>
![A hierarchical diagram representing the spectrum of software testing from unit tests at the base to fault injection at the top, illustrating the gradual introduction of complexity.](assets/sre2_1401.png)
-->

<a id="ref-ch14_fig01"></a>
![分级图，代表软件测试的频谱，从基部的单位测试到顶部的断层注入，说明了复杂性的逐渐引入。](assets/sre2_1401.png)

<!-- English original
**Figure 14-1. The hierarchy of tests**
-->

**图 14-1. 测试的等级**

<!-- English original
Though this model is a useful conceptual guide, it has important weaknesses. In particular, the hierarchy is a hierarchy of *dependency*, not of *value*, and is silent on TiP versus other methods. More modern models, such as the [“testing trophy”](https://oreil.ly/5CMpq), tend to place greater value on integration testing than unit testing and emphasize TiP, with canary testing being a particularly important practice. Additionally, resilience testing, though it has unique characteristics, could also be understood as a system test. Finally, although unit tests usually dominate in number, wall-clock time and general resource usage usually go further up the hierarchy. In that sense, surface area is<a id="ref-id2102"></a><a id="ref-id2103"></a><a id="ref-id2104"></a> an inverse proxy for complexity.
-->

虽然这一模式是一个有用的概念指南，但它有重要的弱点。特别是，等级是*抚养*的等级，而不是*价值*的等级，对 TiP 相对于其他方法保持沉默。更现代的模型，如[“试验奖杯”](https://oreil.ly/5CMpq)，往往比单位测试更重视整合测试，并强调 TiP，金丝雀测试是特别重要的做法。此外，韧性测试虽然具有独特的特性，但也可以理解为系统测试。最后，虽然单位测试通常在数量上占主导地位，但墙点时间和一般资源使用通常更进一步地提升等级。从这个意义上讲，表面积是<a id="ref-id2102"></a><a id="ref-id2103"></a><a id="ref-id2104"></a>一个反式的代称，以表示复杂性。

<!-- English original
<a id="sec-3"></a>
-->

<a id="sec-3"></a>

<!-- English original
### Test Types Defined
-->

### 测试类型的定义

<!-- English original
This section expands on <a id="ref-tsts_typs"></a>some of the terms we’ve introduced, to ensure a common understanding for the discussions that follow. While every aspect of testing is important, in this chapter we will focus on those most particularly relevant to SRE. This means we’ll breeze past topics that could fill entire books in their own right; we hope the rationale for doing so is clear.
-->

本节扩充如下：<a id="ref-tsts_typs"></a>以让大家对接下来的讨论有共同的理解。虽然测试的每个方面都很重要，但我们将在本章中着重阐述与 SRE 最相关的方面。也希望这样做的理由清楚。

<!-- English original
<a id="sec-4"></a>
-->

<a id="sec-4"></a>

<!-- English original
#### Unit tests
-->

#### 单元测试

<!-- English original
The smallest <a id="ref-id2105"></a>and simplest form of software testing is a unit test. It assesses a separable unit of software, such as a class or function, independent of anything larger that contains it. These tests are very simple, numerous, and ideally very fast to run, so you can run them quickly after every change made.
-->

最小的<a id="ref-id2105"></a>和最简单的软件测试形式是单位测试。它评估一个可分离的软件单位，如类或函数，独立于包含它的更大的任何部分。这些测试非常简单，数量众多，而且最理想的运行速度非常快，所以每次修改后，你都可以快速运行。

<!-- English original
<a id="sec-5"></a>
-->

<a id="sec-5"></a>

<!-- English original
#### Integration tests
-->

#### 集成测试

<!-- English original
Software components <a id="ref-id2106"></a>assembled into larger components are themselves tested for verification. This can cover a very wide range of behavior, from a class hierarchy, to multiple cooperating hierarchies, and even interactions with external dependencies. At this stage, tests often need to integrate with complex components such as stateful databases. Rather than bring in a full external system, it’s common to use *dependency injection*, performed with tools such as [Dagger](https://dagger.dev), and replace external calls with lightweight mocks with precisely specified (and limited) behavior.
-->

软件组件<a id="ref-id2106"></a>组装成更大的组件，本身就经过测试以进行核查。这可以涵盖非常广泛的行为，从阶级等级，到多个合作等级，甚至与外部依赖的互动。在现阶段，测试往往需要与诸如状态数据库等复杂的组件融合。使用*依赖性注射*，用诸如[刀锋](https://dagger.dev)之类的工具来表演，用精确指定（和有限的）行为代替轻量级模拟器。

<!-- English original
Integration tests provide a lot of value with less complexity than system-level tests, but they’re more complex than unit tests.
-->

整合测试提供了比系统层面测试更复杂，但比单位测试更复杂的很多价值。

<!-- English original
<a id="sec-6"></a>
-->

<a id="sec-6"></a>

<!-- English original
#### System tests
-->

#### 系统测试

<!-- English original
A system test is a <a id="ref-systst_typ"></a>large-scale test that brings together everything belonging to a specific component, such as a server that has already passed integration tests, and verifies its end-to-end functionality. Subtypes include:
-->

系统测试是<a id="ref-systst_typ"></a>一个大型测试，将属于特定组件的一切内容，如已经通过集成测试的服务器，集合在一起，验证其端到端的功能。子类型包括：

<!-- English original
<a id="sec-7"></a>
-->

<a id="sec-7"></a>

<!-- English original
##### Smoke tests
-->

##### 冒烟测试

<!-- English original
Smoke tests <a id="ref-id2107"></a>verify the simplest “happy path” end-to-end operation of a system. For example, can the user log in? Does the main page render? The name derives from hardware testing, where the simplest test is of course to turn it on and see if the [magic smoke](https://oreil.ly/nP5Iv) escapes. A smoke test isn’t intended to be comprehensive, just a quick pass/fail. If it fails, it gives you a smaller set of call chains or systems to investigate. These tests are often used to test critical user journeys (CUJs), discussed in [Chapter 8](08-Service-Level-Objectives.md#ref-ch08).
-->

烟雾测试<a id="ref-id2107"></a>验证一个系统的最简单的“幸福路径”端到端运行。例如，用户可以登录吗？主页会渲染吗？这个名字来源于硬件测试，在那里最简单的测试当然是打开它，看看是否[魔法烟](https://oreil.ly/nP5Iv)逃脱。烟雾测试并非全面，如果失败，它会给你一些较小的呼叫链或系统来调查。这些测试常用于测试关键用户路径（CUJs），讨论于[第 8 章](08-service-level-objectives.md#ref-ch08)。

<!-- English original
<a id="sec-8"></a>
-->

<a id="sec-8"></a>

<!-- English original
##### Performance tests
-->

##### 性能测试

<!-- English original
Once basic correctness <a id="ref-id2108"></a>is established, a common next step is to verify that the performance of the system stays within acceptable limits over its lifecycle. Software changes, software dependencies change, and resource requirements change, so a system needs to be tested to make sure incremental degradation has not been introduced. It’s very common to lose a few milliseconds here and there with every release, so something that took 50 ms to respond at the start of the year might take 250 ms by the end of the year.
-->

一旦基本正确性<a id="ref-id2108"></a>得到确立，一个共同的下一步就是验证系统在生命周期内的表现是否保持在可接受的限度内。软件的改变，软件依赖性的变化，以及资源需求的变化，所以需要测试一个系统，以确保没有引入递增退化。通常每一次发布都会损失几毫秒，所以年初需要 50 毫秒反应的量，到年底可能要 250 毫秒。

<!-- English original
Performance testing (and, indeed, other types of testing) can also happen at the unit test level rather than the system test level, but we won’t go into that here.
-->

性能测试（以及其它类型的测试）也可以在单位测试级别上进行，而不是在系统测试级别上进行，但我们不会进入这个阶段。

<!-- English original
<a id="sec-9"></a>
-->

<a id="sec-9"></a>

<!-- English original
##### Regression tests
-->

##### 回归测试

<!-- English original
Regression tests<a id="ref-id2109"></a> aim to prevent bugs from sneaking back into the codebase. This requires keeping a record of previously encountered bugs and writing tests for them. It’s often done in business domains, where the nature of the problem leads developers to fall into common traps—for example, the order in which discounts are applied in <a id="ref-id2110"></a>ecommerce (10% versus $10).
-->

退缩测试<a id="ref-id2109"></a>旨在防止 bugs 潜回密码库。这需要保存以前遇到的 bug 的记录，并为它们写作测试。通常在商业领域进行，问题的性质导致开发者陷入共同陷阱，例如，<a id="ref-id2110"></a> 电子商务中实行折扣的顺序（ 10%对 10 美元 ）。

<!-- English original
<a id="sec-10"></a>
-->

<a id="sec-10"></a>

<!-- English original
#### Resilience tests
-->

#### 韧性测试

<!-- English original
Resilience tests <a id="ref-id2111"></a><a id="ref-id2112"></a>directly simulate failures in infrastructure or code. These tests are designed to validate that a system can withstand losses of compute, network, storage, and other critical requirements like data dependencies. Sometimes described as chaos engineering, they test the holistic operation of the system, generally in a production environment. Fault injection tests are a type of resilience test.
-->

韧性测试 <a id="ref-id2111"></a> <a id="ref-id2112"></a> 直接模拟基础设施或代码的故障。这些测试旨在验证一个系统能够承受计算，网络，存储等关键要求的损失，以及数据依赖性等其他关键要求。有时被描述为混沌工程，它们测试系统的整体操作，一般在 a 生产环境中。故障注入测试是韧性的一种测试。

<!-- English original
<a id="sec-11"></a>
-->

<a id="sec-11"></a>

<!-- English original
#### Production tests
-->

#### 生产环境测试

<!-- English original
“Production testing” doesn’t <a id="ref-prodtst"></a>mean running your unit tests in production (though you might well be physically or logically able to). It means testing some aspect of your software in the production environment. In general, other forms of testing assume or benefit strongly from [hermetic testing](https://oreil.ly/0qst5), meaning they are deliberately sealed off from the actual runtime environment and customers. There are trade-offs to this approach, but the main advantage is that a completely reproducible testing environment produces deterministic outcomes, which helps with debugging. Production testing is deliberately the opposite. Rather than testing an idealized flow with carefully controlled inputs and outputs, you’re testing something much closer to—if not identical to—the full complexity of serving.
-->

" 生产试验 " 并不<a id="ref-prodtst"></a>指在生产中进行单位测试（虽然你很可能在身体上或逻辑上能够进行）。这意味着测试你软件的某些方面 生产环境。一般来说，其他形式的测试假设或从[乳房检测](https://oreil.ly/0qst5)中强力受益，这意味着它们被故意从实际运行时间环境和客户中封闭。这种方法有权衡，但主要优点是完全可复制的测试环境会产生决定性的结果，这有助于调试。生产试验是故意相反的。而不是用精心控制的投入和产出来测试理想化的流量，你正在测试某种更接近（如果不是完全相同的话）服务的全部复杂性的东西。

<!-- English original
Production tests interact with a live production system, as opposed to a system in a hermetic testing environment. Many techniques could fall under this umbrella (notably, live chaos engineering), but the default is probably something closer to black-box monitoring (discussed in [Chapter 6 of the first edition of this book](https://sre.google/sre-book/monitoring-distributed-systems)). Production tests are essential to running a reliable production service, and because they live and run in production (unlike, say, unit tests), they are generally of special concern to SREs.
-->

生产试验与活性生产系统相互作用，而不是在乳房试验环境中的制度。许多技术可能属于这种伞式（尤其是活的混沌工程），但默认可能是更接近黑盒监控（讨论于[本书第一版第六章](https://sre.google/sre-book/monitoring-distributed-systems)）的东西。生产试验对于经营可靠的生产服务至关重要，由于它们生活和运行在生产中（与单位试验不同），它们一般是特别关心的 SRE。

<!-- English original
Canary tests <a id="ref-id2113"></a>are a very important type of production test and probably the most common. We discuss them in more detail in [“Advanced Testing”](#ref-ch14_advanced_testing).
-->

加那利测试<a id="ref-id2113"></a>是生产测试中非常重要的一类，可能是最常见的。更详细讨论这些议题[“高级测试”](#ref-ch14_advanced_testing)。

<!-- English original
<a id="sec-12"></a>
-->

<a id="sec-12"></a>

<!-- English original
#### Other kinds of tests
-->

#### 其他类型的测试

<!-- English original
We mentioned earlier that there are a large number of other test types that we won’t cover in detail. We’ll briefly introduce a few of them here so you’re familiar with the terms.
-->

我们先前提到，还有其他许多测试类型，我们不会详细加以说明。也请各位熟悉这些条件。

<!-- English original
*Fuzzing* involves supplying <a id="ref-id2114"></a>deliberately malformed or random input to a system to check that the system handles input safely. This type of testing should generally not be performed in production for systems that process personal identifiable information, since mixing test data with PII complicates any situation immensely. Google makes its fuzz testing platform, [OSS-Fuzz](https://oreil.ly/1IRCu), publicly available, if you want to learn more.
-->

*模糊* 涉及向一个系统提供<a id="ref-id2114"></a>故意的不正确或随机输入，以检查系统是否安全地处理输入。这种类型的测试一般不应在生产处理个人可识别信息的系统时进行，因为将测试数据与 PII 混合在一起，使任何情况都极为复杂。Google 使其模糊测试平台[OSS- 模糊](https://oreil.ly/1IRCu)，公开，如果你想多学习。

<!-- English original
*Property testing* is closely <a id="ref-id2115"></a>related to the formal methods we talk about later (see [“Formal Methods”](#ref-ch14_formal_methods)). Instead of specifying expected outputs for individual inputs, you specify general properties that should hold for all inputs, and the testing framework generates lots of cases to verify them. For example, rather than a unit test checking that the list `[3, 1, 2]` is sorted into `[1, 2, 3]`, you might specify that the output is sorted and is a permutation of the input.
-->

*财产测试*与我们后来讨论的形式化方法密切相关<a id="ref-id2115"></a>（见[“方法”](#ref-ch14_formal_methods)。您没有指定单个输入的预期输出，而是指定了所有输入应持有的一般属性，测试框架生成大量实例来验证它们。例如，与其进行单位测试检查，以确定列表`[3, 1, 2]`被排序为`[1, 2, 3]`，你可能指定输出被排序，是输入的通路。

<!-- English original
*Mutation testing* deliberately <a id="ref-id2116"></a>mutates small portions of the code (e.g., replacing `==` with `!=`) to check that the test cases detect the resulting faults.
-->

*突变测试* 故意<a id="ref-id2116"></a> 将代码的小部分变异（例如，将`==`替换为`!=`），以检查测试案例是否检测到由此产生的断层。

<!-- English original
Various approaches for testing the correctness of language-specific properties such as memory safety, concurrency, and runtime isolation also exist, including deadlock detection and static analysis. However, a growing set of developers are attempting to avoid these problems entirely by using languages with built-in features that make it impossible for errors to even happen, echoing Yaron Minsky’s mantra to [“make illegal states unrepresentable”](https://oreil.ly/RF__u). A systems-level example of the same trend is Peter Sperl’s [“Caching Entire Systems Without Invalidation”](https://oreil.ly/oPP4k), which divides components into stateful and stateless or read-only, reducing the size of the testing surface and making reasoning <a id="ref-id2117"></a>about the overall system easier.
-->

测试语言特定属性的正确性的各种方法，如内存安全，货币，运行时隔离，也存在，包括僵局检测和静态分析。使用内置功能语言，连错误都不可能发生，呼应 Yaron Minski 的口述至[“使非法国家无法代表”](https://oreil.ly/RF__u)。同一趋势的一个系统级例子是彼得·斯珀尔的[“不作废的全程系统”](https://oreil.ly/oPP4k)，将组件分为状态和无国籍或只读，缩小了测试表面的大小，使关于整个系统的推理<a id="ref-id2117"></a>变得更容易。

<!-- English original
<a id="sec-13"></a>
-->

<a id="sec-13"></a>

<!-- English original
### Getting Started with Testing
-->

### 测试入门

<!-- English original
If you’re trying to understand how to begin testing, or begin testing in a specific way you haven’t before, this section is for you. If you want to dig deeper, [*Software Engineering at Google*](https://learning.oreilly.com/library/view/software-engineering-at/9781492082781/) by <a id="ref-id2118"></a>Hyrum Wright, <a id="ref-id2119"></a>Titus Winters, and <a id="ref-id2120"></a>Tom Manshreck (O’Reilly, 2020) provides a comprehensive discussion about how we do testing. You can also check out [*How Google Tests Software*](https://learning.oreilly.com/library/view/how-google-tests/9780132851572/) by <a id="ref-id2121"></a>James A. Whittaker, <a id="ref-id2122"></a>Jason Arbon, and <a id="ref-id2123"></a>Jeff Carollo (Addison-Wesley Professional, 2012), although it’s substantially older.
-->

如果你想要了解如何开始测试，或者开始测试，以你以前没有过的具体方式，如果你想挖得更深，<a id="ref-id2118"></a> Hyrum Wright 的[*软件工程 at Google （中文（简体） ）。*](https://learning.oreilly.com/library/view/software-engineering-at/9781492082781/)，<a id="ref-id2119"></a> Titus Winters，以及<a id="ref-id2120"></a> Tom Manshreck（O ' Reilly，2020），都提供了我们如何进行测试的全面讨论。也可以通过<a id="ref-id2121"></a> James A 检查出[*Google 如何测试软件*](https://learning.oreilly.com/library/view/how-google-tests/9780132851572/)。维特克，<a id="ref-id2122"></a> 杰森·阿本，和 <a id="ref-id2123"></a> 杰夫·卡罗洛（Addison-Wesley Professional，2012），尽管它已经大大老化了。

<!-- English original
<a id="sec-14"></a>
-->

<a id="sec-14"></a>

<!-- English original
#### Test infrastructure and best practices
-->

#### 测试基础设施与最佳实践

<!-- English original
Testing infrastructure <a id="ref-id2124"></a><a id="ref-id2125"></a>is necessary for anything more complicated than pure unit tests, and of course requires versioned source code control. Once source control is in place, best practice suggests that a continuous build system is a good next step—you can build the software and run tests every time code is submitted.
-->

测试基础设施<a id="ref-id2124"></a> <a id="ref-id2125"></a>对于比纯单位测试更复杂的任何事物都是必要的，当然还需要版本的源代码控制。一旦源控制到位，最佳做法就表明，连续构建系统是下一步的好步骤——每次提交代码时，你都可以构建软件并运行测试。

<!-- English original
There are many <a id="ref-id2126"></a>advantages to doing this in a centralized—or at least easily reproducible—way. Among other things, it facilitates treating test failures as a first-order concern. At Google, our development practice of [working at head with a monorepo](https://oreil.ly/DnZ-l) means it’s optimal to notify engineers when something is broken and make fixing it a priority; other environments probably have different constraints. We do strongly recommend taking failing tests seriously, for a large number of reasons (good software engineering discipline of course being one of them), but from a production point of view, a quick and clean rebuild is often required during a production incident, a security problem, or similar. Being able to build and ship to production quickly is a worthwhile capability.
-->

<a id="ref-id2126"></a> 在集中-或至少容易复制-方式中这样做有许多好处。除其他外，它有助于将试验失败视为第一顺序问题。”在 Google，我们[头部用单簧管工作](https://oreil.ly/DnZ-l)的发展实践意味着当某事被打破时通知工程师并将其作为优先工作是最佳的；其他环境可能也有不同的制约。我们确实强烈建议认真对待失败的测试，因为很多原因（好的软件工程当然是其中之一的纪律），但是从生产的角度来说，在生产事件中，安全的问题，或类似的问题，往往需要快速而干净的重建。能够迅速建造和运送到生产上，是一种值得的能力。

<!-- English original
Another best practice is to run most tests in a hermetic environment to ensure that tests can be executed both with a stable set of dependencies and without risk of side effects.<sup><a id="ref-id2127-marker"></a>[2](#ref-id2127)</sup> A truly hermetic environment would involve making no network calls, having fully deterministic inputs (and generally deterministic outputs, but that’s not always guaranteed), a controlled set of dependencies, and so on. Not every test can be run like this, or should be—for example, tests against actual production state—but it’s a useful technique for minimizing frustration and confusion when you are debugging and improving reproducibility.
-->

另一种最佳做法是在一个隐蔽环境中进行大多数测试，以确保测试既能有稳定的依赖性又不会产生副作用的风险。<sup><a id="ref-id2127-marker"></a>[2](#ref-id2127)</sup> 一个真正的隐蔽环境将不涉及网络呼叫，拥有完全的决定性投入（以及一般的决定性产出，但并非总能保证），一个可控的依赖性等。并不是每个测试都能这样进行，或者应该进行实际生产状态的测试，但是，这是在调试和提高可复制性时尽量减少挫折和混乱的有用方法。

<!-- English original
<a id="sec-15"></a>
-->

<a id="sec-15"></a>

<!-- English original
#### Configuration basics
-->

#### 配置基础

<!-- English original
You may already be an experienced <a id="ref-conf_tstcons"></a><a id="ref-tst_configcons"></a>practitioner of [config as code](https://oreil.ly/_MEjt), the <a id="ref-id2128"></a>approach that configuration warrants the same treatment as code—but it bears repeating that configuration is every bit as dangerous as code when it comes to contributing to outages, and in certain contexts, more so. One example is creating or altering production environments, where a single misstep can wipe out an entire environment. Code often has `if` statements gating dangerous or new code paths, whereas a quick `terraform apply` can apply infrastructure changes immediately. Many configuration-related outages at Google have been described in public SRE-related materials, including the [satellite disk erasure](https://sre.google/workbook/postmortem-culture) outage, the [entire web-as-malware](https://oreil.ly/Dy4Vm) problem, and the [2020 OAuth outage](https://oreil.ly/RxW8o), the [2021 networking outage](https://oreil.ly/qDnk6), to give just a few examples.
-->

你可能已经是一个有经验的 <a id="ref-conf_tstcons"></a><a id="ref-tst_configcons"></a> 实践者 [配置为代码](https://oreil.ly/_MEjt)，<a id="ref-id2128"></a> 配置方法值得与代码一样的待遇——但值得重复的是，在为服务中断做出贡献时，配置与代码一样危险，在某些情况下，更危险。一个例子是创建或改变生产环境，其中单一的失误可以消灭整个环境。代码往往有`if`语句指向危险或新的代码路径，而快速`terraform apply`则可以立即应用基础设施的改变。公共 SRE-相关材料中描述了 Google 中许多与配置有关的服务中断，包括[卫星磁盘擦除](https://sre.google/workbook/postmortem-culture) 服务中断，[整个网络- 以马来语](https://oreil.ly/Dy4Vm)问题，以及[2020 OAuth 服务中断 （中文（简体） ）。](https://oreil.ly/RxW8o)，[2021 网络 服务中断](https://oreil.ly/qDnk6)，仅举几个例子。

<!-- English original
Having established that configuration requires at least as much care as code, we introduce the four invariants of configuration, which we call the <a id="ref-id2129"></a>VOIS framework:
-->

我们建立了这种配置至少需要与代码同等的谨慎，我们引入了四个配置的不变量，我们称之为<a id="ref-id2129"></a>VOIS 框架：

<!-- English original
**Versioned**
-->

**已版本**

<!-- English original
Configuration must be <a id="ref-id2130"></a>versioned and source-controlled. It should be possible to identify a particular version and move back and forth between versions fluidly.
-->

配置必须<a id="ref-id2130"></a>版本并控制源。应该能够识别某一版本，并可以流畅地在版本之间移动。

<!-- English original
**Observable**
-->

**可观察**

<!-- English original
Configuration must be <a id="ref-id2131"></a>observable. It should be possible to know what version is running in a given environment or context, ideally without inspecting the text of the configuration.
-->

配置必须<a id="ref-id2131"></a>可观察。应该能够知道在特定环境或上下文中运行的版本，最好是不检查配置的文本。

<!-- English original
**Independent**
-->

**独立**

<!-- English original
Configuration must be capable of changing independently of code. Configuration and code should be separable, and different versions of each should be testable against each other.
-->

配置必须能够独立于代码进行更改。配置和代码应该可以分离，每个版本的不同版本应该互相检验。

<!-- English original
**Safe**
-->

**安全（ 安全） Name**

<!-- English original
Safe defaults must be explicit. The default version of the configuration should be known to be safe (though perhaps only with a particular binary version).
-->

安全默认必须明确。配置的默认版本应该知道是安全的（尽管也许只有特定的二进制版本）。

<!-- English original
Together, these principles both enable behaviors that any steward of a production system would want and prevent behaviors they wouldn’t. Specifically, if you *can’t* version configuration, you are going to be continually confused about what is running and why, and you will inevitably be forced to improvise a configuration at the worst possible time. If you can’t observe configuration, you can’t do the simplest step of establishing whether a specific trigger of a bad condition is in production, and can only update production as a whole. This is usually a recipe for further outages. If you can’t change configuration independently of binaries, you can’t test subsets of behavior, soft launch new features, and so on. And if you don’t have safe defaults, you can’t do a safe, cheap thing (à la [generic mitigations](https://oreil.ly/F334I)) when you’re under serious cognitive or time pressure—and that is a really useful capability to have.
-->

这些原则共同促成了生产系统的任何管理者想要的行为，具体来说，如果你*无法*版本配置，你将会不断被混淆在运行中和为何运行，并且不可避免地被迫在最糟糕的时间内即兴配置。如果你无法观察配置，你无法做最简单的步骤，确定一个不良条件的具体触发器是否在生产，这通常是一种供进一步使用 服务中断 的配方。如果你不能独立地改变配置，你就不能测试行为子集，软发布新功能等等。并且如果你没有安全的默认，当你在严重的认知或时间压力下，你无法做一个安全、廉价的事情（ à la [一般性缓解措施](https://oreil.ly/F334I)） — — 这是真正有用的能力。

<!-- English original
Though it’s rare these days to be starting *completely* from nothing, even if you are, there are many widely available ways to get the benefits of a versioned, observable, independent, and safe system. Anything based on [GitOps](https://oreil.ly/YC3qr) and minimally using CI/CD and version control will give you the first two attributes, though you will have to use an observability tool to make the configuration observable without textual inspection. The third and fourth attributes are more a matter of internal discipline. Your software needs to be written to treat configuration sensibly and react in a measured fashion if things the code expects are not present—for example, if backends are unreachable due to an old version of the config inadvertently being used to launch the binary. Keeping the head (or some other nominated branch) safe in both binary and configuration also means<a id="ref-id2132"></a><a id="ref-id2133"></a> it’s quick to restore service.
-->

尽管现在很少*完全没有*从无到有开始，即使你确实如此，但有许多可以广泛获得版本、可观察、独立和安全系统好处的方法。任何基于[图形](https://oreil.ly/YC3qr)，并且最少使用 CI/CD 和版本控制都会给你前两个属性，尽管你需要使用可观测性工具来使配置不进行文字检查而可观察。第三和第四属性更是内部纪律问题。您的软件需要被写入来以敏捷的方式处理配置，并进行量度的反应，如果代码所期望的东西不存在的话—— 例如，如果后端由于一个旧版本的配置被无意中用于启动二进制而无法到达。保持头部（或其他被提名的分支）在二进制和配置上的安全，也意味着<a id="ref-id2132"></a><a id="ref-id2133"></a> 它很快恢复服务。

<!-- English original
<a id="sec-16"></a>
-->

<a id="sec-16"></a>

<!-- English original
##### Configuration tests
-->

##### 配置测试

<!-- English original
All that being said, you <a id="ref-id2134"></a><a id="ref-id2135"></a>may be thinking about how and what to test, independently of the principles of configuration. Similar to the model hierarchy at the start of this chapter, there is a rough hierarchy of testing that can be applied to configuration as well:

- *Syntax testing* is generally <a id="ref-id2136"></a>quick, relatively cheap, and especially valuable in emergency situations, when syntactic correctness is not uppermost in your mind. Most formats have some kind of existing validation tool, such as *yamllint*, *jsonlint,* and many others. A nuance here is where that check is done. If it runs entirely pre-merge, it’ll catch the bulk of situations; however, it might not catch emergency changes, since the pre-merge check is often skipped in those situations. One possible approach is to have an emergency push tool that provides minimal interference with the act of pushing but still enforces useful things like syntax checking, logging, and so on.
- *Semantic testing* is more <a id="ref-id2137"></a>complicated, and therefore costly, than syntax testing, but it is valuable precisely because it catches things syntax-only checks won’t. We’ve found it useful to check boundary conditions: What has been set to zero that wasn’t previously? Is something now 300× what it was? Are new services or ports exposed? Some of this can be hard to achieve with existing configuration methods, particularly those with a long inheritance or processing chain. This has led to the practice of expressing policy in a “neutral” language and then reifying it into whatever specific language is required by the managed systems. One system we’ve seen used for this purpose is Open Policy Agent, though there are many homegrown examples as well—arguably Terraform serves a similar impulse.
- *Dynamic testing* is akin <a id="ref-id2138"></a>to integration or system testing. Here, we are pulling the wider dependency stack into the test. Unfortunately, the solutions are more of a patchwork. Some tools support, say, the equivalent of `--dry-run`, where the configuration is parsed and every step taken except making it live, but plenty don’t. If your tool doesn’t support this, one approach is to construct a hermetic environment in which to launch the tool with the new configuration and exercise a few end-to-end probes (doing the equivalent of `GET` / or `SELECT 1+1`). For these tests to provide more value than an isolated run of, for example, `terraform plan -detailed-exitcode`, the wider system should play a role. Performing them in a staging environment—essentially the opposite of hermetic testing—is another feasible approach. Many organizations test directly in production instead, to avoid the maintenance cost of separate test environments.
-->

说到这些，你<a id="ref-id2134"></a><a id="ref-id2135"></a> 可能考虑如何测试和测试什么，独立于配置原理。与本章开头的模型等级相似，也有粗略的等级测试，也可以应用于配置：。

- *语法测试*一般<a id="ref-id2136"></a>快速，相对便宜，在紧急情况下特别有价值，当时的合成正确性在你的脑海里并不最高。大多数格式都有某种现有的验证工具，如*扬姆林特*，*强森林特*和许多其他。检查是在这里进行的可能无法应付紧急变化，因为在发生这种情况时，预先检查往往会被跳过。一种可能的方法是有一个紧急推力工具，对推力行为提供最小的干扰，但仍执行诸如语法检查，记录等有用的东西。
- *语义测试*更简单<a id="ref-id2137"></a>与语法测试相比，它复杂且成本高昂，但之所以有价值，正是因为它只捕捉到语法检查不会。我们发现检查边界条件很有益：什么被设定为以前没有的零？是什么东西现在 300×是什么？新的服务或港口是否暴露？其中一些可能难以用现有的配置方法实现，特别是那些继承或处理链很长的配置方法。这导致以“中立”语言表达政策，然后将其重新编入管理系统所要求的任何具体语言的做法。也有许多本地例子，也似可证明 Terraform 也提供类似动力。
- *动态测试*是类似<a id="ref-id2138"></a>到集成或系统测试。在这里，我们把更广泛的依赖堆放到测试中。不幸的是，解决办法更是零散的。某些工具支持，例如等同`--dry-run`，即配置被解析，如果您的工具不支持这一点，一种方法是构建一个内存环境，以新配置启动工具，并进行一些端到端的探测（ 相当于 `GET` / 或 `SELECT 1+1` ）。为了提供比孤立的一连串更有价值的测试，例如`terraform plan -detailed-exitcode`，更广泛的系统应该发挥作用。在中转环境中进行试验——基本上是与乳房检验相反——是另一种可行的办法。许多组织直接在生产中进行测试，以避免单独测试环境的维护费用。

<!-- English original
<a id="sec-17"></a>
-->

<a id="sec-17"></a>

<!-- English original
##### Configuration drift
-->

##### 配置漂移

<!-- English original
One significant<a id="ref-id2139"></a> danger in fast-moving production environments is configuration drift. This is what happens when the production state is different from the committed state. It’s a significant danger because it violates the Safe component of the VOIS framework—in other words, because we have a disjunction between what’s live and what’s stored, we no longer know with certainty which state is correct. It’s distinctly possible that what is in production now is not in fact safe; you just haven’t found that out yet. (It’s also possible that what’s been committed is not safe; you just haven’t found that out yet.)
-->

<a id="ref-id2139"></a>快速移动中的一种显著危险生产环境是配置漂移。当生产状态与承诺状态不同时，情况就会是这样。因为它违反了 VOIS 框架的安全部分，换句话说，因为我们在生活和储存之间有分歧，我们不再肯定哪个状态是正确的。生产中的东西实际上并不安全，但现在却还不清楚。（同样可能的是，已经承诺的东西并不安全，你只是还没有发现。）

<!-- English original
There are many possibilities for how to handle this. One starting point, which could work well for smaller teams that are solely focused on executing to a narrow (often shipping-related) goal, or for teams where coordination is very expensive, is to defer the moment of separation of configuration and code and bundle them together for some period. Although we don’t recommend this—for the reasons outlined previously as well as the technical debt it incurs—it is a genuine way of preventing production drift. If you have more capabilities in-house, another approach is to alert when differences between production and committed state emerge, though most working environments will at some stage accrete the configuration equivalent of flaky tests, which we view as a risky situation to develop studied ignorance of.
-->

如何处理这个问题有很多可能性。仅仅着眼于实现狭隘（往往与航运有关）目标的小型团队或协调费用非常昂贵的团队，一个起点是推迟组合和编码分离的时刻，将它们捆绑一段时间，这样可以发挥很好的作用。虽然我们不建议这样做，但出于上述原因以及技术债务，如果你内部能力增强，另一种方法是告警 当生产与承诺状态之间出现差异时，尽管大多数工作环境会在某个阶段将相当于片面测试的配置吸收起来，我们视之为一种风险状况，以发展研究性无知。

<!-- English original
One thing that can be both a hindrance and a help is the state of your tooling. If you have immature or poor observability tooling, implementing even the simplest detection mechanism (e.g., `--dry-run`-style command-line flags implemented via CI/CD, pre-merge tests, Terraform plans, and so on) gives you *some* observability as opposed to none. Finally, at the upper range of capability, you can have an automatic reconciliation system that pushes updates rather than alerting on differences. Google’s configuration management system is sufficiently complex that this is a net win, despite the usual problems of pushing broken state directly to production globally. Many GitOps-style systems can handle the act of pushing—e.g., ArgoCD—but to bring the conversation back to testing, ensuring that the change is safe generally depends on pre-merge rather than post-merge testing.
-->

一种既能阻碍又能帮助的东西就是工具的状态如果有不成熟或差 可观测性 工具，甚至实施最简单的检测机制（例如`--dry-run` - 命令线旗通过 CI/CD 执行，预置测试，Terraform 计划等等），则会给予你*有点*可观测性而不是无。最后，在能力上方，可以有一个自动调节系统，推动更新而不是告警在差异上。Google 配置管理系统足够复杂，因此这是净赢，尽管通常将破碎状态直接推向全球生产的问题。许多 GitOps 式系统可以处理推动（例如 ArgoCD）的行为，但可以使对话回到测试，确保改变是安全的，一般取决于前置而不是后置测试。

<!-- English original
<a id="sec-18"></a>
-->

<a id="sec-18"></a>

<!-- English original
#### What to prioritize
-->

#### 优先考虑哪些事项

<!-- English original
SREs don’t often<a id="ref-tst_prior"></a> get to help from the very beginning. How should we prioritize our ideas about what’s best to test when there’s code already, whether it’s a prototype or in production? Here are a few questions to consider:

- Can you stack-rank portions of the codebase or components of the system you’re testing by any measure of importance?
- Are particular functions or classes mission-critical? For example, code that involves billing is usually required to work, and such code is also often cleanly separable from the rest of the system.
- Which APIs are other teams integrating against?
- Which APIs are you integrating against?
-->

SRE 往往不会<a id="ref-tst_prior"></a>从一开始就得到帮助。如何优先考虑在有代码的情况下，需要考虑的几个问题如下：

- 能否用任何重要尺度来对您正在测试的系统代码库或组件进行堆放排序？
- 特定职能或类别对特派团至关重要吗？例如，通常需要使用涉及计费的代码才能工作，而这种代码也常常与系统的其他部分清洁地分离。
- API 其他队伍的整合与对手？
- API 你和哪个人合并？

<!-- English original
Rather than spending a lot of time trying to decide what to test, it’s generally better to just get going. Almost any kind of non-unit test will end up testing various system interactions, so it’s often possible to get bang for your buck more quickly <a id="ref-id2140"></a>than you might expect.
-->

与其花很多时间去决定测试什么，几乎任何非单位测试都会最终测试各种系统互动，因此，你往往可以更快地为自己的大块块<a id="ref-id2140"></a>。

<!-- English original
<a id="sec-19"></a>
-->

<a id="sec-19"></a>

<!-- English original
#### Testing by exception
-->

#### 按例外情况测试

<!-- English original
One way <a id="ref-id2141"></a>to establish a strong testing culture<sup><a id="ref-id2142-marker"></a>[3](#ref-id2142)</sup> is to create a test case for every reported bug whose fix can be verified through testing. With this approach, each new test will initially fail because the bug hasn’t yet been fixed. Once the bug is fixed, the test passes, and you’re on the road to developing a comprehensive regression test suite.
-->

一种方法<a id="ref-id2141"></a>建立强测试培养<sup><a id="ref-id2142-marker"></a>[3](#ref-id2142)</sup>，就是为每个被报道的虫子创建一个测试案例，其固定点可以通过测试来验证。使用这种方法，每个新测试一开始都会失败，因为错误尚未固定。一旦虫子被修复，测试就会通过，你正在开发一个全面的回归测试套件。

<!-- English original
<a id="sec-20"></a>
-->

<a id="sec-20"></a>

<!-- English original
#### Monitoring pre-production
-->

#### 监控预生产环境

<!-- English original
Passing a test <a id="ref-id2143"></a>or a series of tests doesn’t necessarily prove everything works, but a test that fails does prove that not everything works.
-->

测试的通过<a id="ref-id2143"></a>或一系列测试并不一定证明一切可行，但失败的测试却证明并非一切可行。

<!-- English original
A monitoring system can uncover bugs, but only as quickly as the reporting pipeline can react. Another way to think of testing is as monitoring, but for pre-production. To get started with figuring out what tests to create, look at the set of conditions that your monitoring looks for and attempt to translate them into tests (typically integration or system-level tests). This is less about looking for the test equivalent of zero requests per second, and more about simulating the conditions that give rise to the alert.
-->

一个监控系统可以发现虫子，但只有报告管道能够反应时才能迅速发现虫子。另一种认为测试的方法是作为监控，但用于预产。开始想出要创造什么样的测试，看看您监控所寻找的一组条件，并尝试将它们转化为测试（典型的整合或系统层面测试）。这更不是指寻找每秒 0 个请求的测试等效，更是指模拟产生告警的条件。

<!-- English original
For example, if your monitoring watches for some first- or third-party API’s error rates rising above some threshold, a useful integration test would mock that same API and artificially respond at that rate in order to demonstrate that the system will still respond reasonably. If it doesn’t, well, you’ve just seen one of the benefits of moving testing earlier. The other is that if that test is in place *and* the alert fires, you can get a head start on a hypothesis by investigating what the test does.
-->

例如，如果您监视到某一或第三方 API 的错误率高于某一阈值，那么一个有用的整合测试会嘲讽同样的 API，并人为地按该率响应，以表明系统仍将做出合理的响应。更早移动测试的好处之一。另一个是，如果测试已经到位*财务报告和已审计财务报表* 告警 火灾，可以通过调查测试的作为，在假设上获得一个头条。

<!-- English original
<a id="ref-ch14_advanced_testing"></a>
-->

<a id="ref-ch14_advanced_testing"></a>

<!-- English original
<a id="sec-21"></a>
-->

<a id="sec-21"></a>

<!-- English original
## Advanced Testing
-->

## 高级测试

<!-- English original
The following sections discuss types of testing beyond the basics. Many of these are more complex, more demanding, or otherwise more difficult to do than a simple unit test (and in some cases, than complex system-level tests), but they provide reliability confidence about things for which the simplest kinds of tests are simply not useful. In particular, we cover an increasingly important subtype of TiP called canarying, but we also touch on Google’s approach to disaster recovery, fault injection or resilience testing, client-focused testing, and the formal methods that are increasing in importance and applicability. We also briefly touch on agentic testing, very much an emerging discipline but potentially hugely important in a universe where AI software development can build unreliably (in both senses).
-->

以下各节讨论超出基础的测试类型。其中许多比简单的单元测试（有时也比复杂的系统级测试）更复杂，更要求，或者更难完成，但它们为最简单的测试根本无用的东西提供了可靠性信心。我们特别涉及一种越来越重要的 TiP 子类型，称为金丝雀，但我们也触及 Google 的灾后恢复方法、断层注射或韧性测试、以客户为重点的测试以及重要性和适用性日益提高的形式化方法。我们还简要地谈到代理测试，这是一个非常新兴的学科，但在一个 AI 软件开发无法（在两种意义上）建立起来的宇宙中，它可能具有巨大的重要性。

<!-- English original
<a id="sec-22"></a>
-->

<a id="sec-22"></a>

<!-- English original
### Canaries
-->

### 金丝雀测试

<!-- English original
The term canary <a id="ref-cantst"></a><a id="ref-tsts_canars"></a>comes from the phrase “canary in a coal mine” and refers to the historical practice of using a live bird to detect toxic gases before they poisoned the humans working underground. A canary needs effort (and oxygen) to sing; if it stopped singing, the miners would leave quickly, taking the bird with them.
-->

金丝雀<a id="ref-cantst"></a><a id="ref-tsts_canars"></a>一词来源于"煤矿中的金丝雀"这一短语，指的是在毒害地下工作的人类之前，使用活鸟探测有毒气体的历史惯例。金丝雀需要努力（和氧气）才能唱歌；如果停止唱歌，矿工会迅速离开，带着鸟儿一起走。

<!-- English original
In a canary test, a subset of servers is upgraded to a new version or configuration and then left in *incubation*—a period during which they are exposed to production traffic but undergo detailed monitoring. Should no unexpected variances occur, the rollout continues and the rest of the servers are upgraded progressively.<sup><a id="ref-id2144-marker"></a>[4](#ref-id2144)</sup> Should anything go awry, the modified servers can be quickly reverted to a known good state. Google calls this incubation period “baking the binary.” A canary test can also be understood as low-bar user rejection testing, or a controlled experiment akin to A/B testing, as it is a production test that looks for consistency between versions (rather than within a version).
-->

在金丝雀测试中，一个子集服务器升级为新版本或配置，然后留在*孵化*——这段时期它们暴露在生产流量中，但接受详细监控。如果没有意外差异，推出工作将继续进行，其余服务器将逐步升级。<sup><a id="ref-id2144-marker"></a>[4](#ref-id2144)</sup> 如果出现任何错误，修改后的服务器可以迅速恢复到已知的良好状态。Google 将这一孵化期称为“将二进制”。金丝雀测试也可以理解为低杠用户拒绝测试，或者类似于 A/B 测试的控制实验，因为它是一种生产测试，它寻求版本之间的一致性（而不是一个版本内部）。

<!-- English original
<a id="sec-23"></a>
-->

<a id="sec-23"></a>

<!-- English original
#### Where canaries are particularly valuable
-->

#### 金丝雀测试尤其有价值的场景

<!-- English original
Since canarying is testing in <a id="ref-prodtst_canrtst"></a>production, it provides different insights than hermetic tests, which<a id="ref-id2145"></a> are mostly focused on the post-code-change period. Whereas unit, integration, and system tests confirm that a specific property applies across a certain set of software, a canary test relies on the fact that running in production is a probabilistic exposure of your software to conditions you may not have accounted for in your model. Some of those conditions are software dependencies, but the most important ones are those associated with user behavior, for which no effective hermetic substitute is possible. This is particularly true for anything involving user-facing machine learning, since user behavior can both be influenced by and influence the model; canary testing is especially vital in those cases.
-->

由于金丝雀在<a id="ref-prodtst_canrtst"></a>生产中是测试，因此它提供了不同于隐形测试的不同见解，<a id="ref-id2145"></a>这些测试大多集中在代码更改后的时期。单位，集成，系统测试证实特定属性适用于某一套软件，而金丝雀测试则依赖于这样一个事实，即运行在生产中是您的软件在您模型中可能没有说明的条件上的概率暴露。其中一些条件是软件依赖性，但最重要的条件是与用户行为相关的条件，对此无法有效进行隐含替代。对于涉及用户造型的任何事物来说，这尤其适用机器学习，因为用户的行为既可以受到模型的影响，也可以影响模型；金丝雀测试在那些情况下尤为重要。

<!-- English original
While production configuration is commonly kept in a source control repository, it is often stored separately from the developer’s source code. As a result, software testing infrastructure often has no visibility into the production configuration. Even if the two are located in the same repository, changes for configuration management are made in branches or a segregated directory tree that test automation usually ignores. This means that if a canary environment exists, it is effectively the first integration test between the two, and it is both a higher risk and an excellent place to <a id="ref-id2146"></a>test from.
-->

虽然生产配置通常保存在一个源控制存储器中，但经常与开发者的源代码分开存储。因此，软件测试基础设施在生产配置中往往没有可见度。即使两者位于同一个寄存器，但配置管理上的修改是在分支或一个隔离目录树中进行，测试自动化通常会忽略。这意味着如果金丝雀环境存在，它实际上就是两者之间的第一个融合测试，它既是更高的风险，也是从<a id="ref-id2146"></a>测试的极佳地点。

<!-- English original
In [Chapter 17 of the first edition of this book](https://sre.google/sre-book/testing-reliability), you’ll find a mathematical treatment of canary testing that you might find useful to consult. Additional detail is also provided in [Chapter 16 of *The Site Reliability Workbook*](https://sre.google/workbook/canarying-releases).
-->

[本书第一版第 17 章](https://sre.google/sre-book/testing-reliability)从数学角度分析了金丝雀测试，值得参考。[*《网站可靠性工作手册》* 第 16 章](https://sre.google/workbook/canarying-releases)也提供了更多细节。

<!-- English original
<a id="sec-24"></a>
-->

<a id="sec-24"></a>

<!-- English original
#### Canary analysis
-->

#### 金丝雀分析

<!-- English original
Canarying aims to reduce the number of bad rollouts by programmatically analyzing changes in production. It is not a monitoring tool; rather, you can think of it as an A/B comparison tool that compares two populations and detects regressions in specific metrics.
-->

加那利兴公司旨在通过对生产变化进行方案分析，减少不良推出的次数。它不是一个监控工具；相反，你可以把它看作是一种 A/B 比较工具，用来比较两个群体，并检测特定度量中的回归。

<!-- English original
Canarying is a continual process: all requests and tasks processed are fed into an evaluation mechanism that runs statistical tests on the aggregated data. In that sense, every request is an input into a later evaluation of whether the new version appears to be no worse than the status quo.
-->

加那利宁是一个持续的过程：处理的所有请求和任务都输入一个评价机制，该机制对汇总数据进行统计测试。从这个意义上讲，每一项请求都是对后来对新版本是否似乎不比现状更糟糕的评价的投入。

<!-- English original
Google’s system provides out-of-the-box default testing functionality and looks for common problems such as crashing or RPC errors. These defaults cover the most common risks and improve rollout safety with minimal cost to the user and throughput.<sup><a id="ref-id2147-marker"></a>[5](#ref-id2147)</sup> We integrate this functionality with other tools, like our rollout software, so we cover as many of the standard software release processes as possible. Additionally, SREs and developers augment the default analysis <a id="ref-id2148"></a><a id="ref-id2149"></a>to evaluate service-specific behaviors.
-->

Google 其系统提供箱外默认测试功能，并寻找常见的问题，如崩溃或 RPC 错误。这些默认涵盖最常见的风险，并用最小的成本来提高推出安全性，给用户和吞吐量带来最小的成本。 <sup><a id="ref-id2147-marker"></a>[5](#ref-id2147)</sup> 我们把这个功能与其他工具整合，比如我们的推出软件，因此我们尽可能覆盖更多的标准软件发布程序。此外，SRE 和开发者还扩充了默认分析<a id="ref-id2148"></a> <a id="ref-id2149"></a>，以评价服务特定的行为。

<!-- English original
<a id="sec-25"></a>
-->

<a id="sec-25"></a>

<!-- English original
### Testing for Emergency Rollouts
-->

### 紧急发布测试

<!-- English original
Historically, the industry has sometimes resisted testing because it was seen <a id="ref-tsts_ovrcmgrst"></a>as placing an inflexible process between development teams and changes in production.<sup><a id="ref-id2150-marker"></a>[6](#ref-id2150)</sup> There are many ways to address this, a common option being a kind of “break-glass” mechanism that bypasses release testing so you can get new builds out to production more quickly (this is often done for outage mitigation).
-->

历史上，该行业有时抵制测试，因为它被视为<a id="ref-tsts_ovrcmgrst"></a>将一个不灵活的过程放在开发团队和生产变化之间。<sup><a id="ref-id2150-marker"></a>[6](#ref-id2150)</sup> 解决这个问题有许多方法，一个常见的选择是一种“破玻璃”机制，它绕过释放测试，从而可以更快地获得新的建材（这常常是为了服务中断缓解）。

<!-- English original
Of course, the downside of such workarounds is that the mistakes that sometimes happen as a result of moving fast may not become apparent until they affect real users and are detected by production monitoring. For example, in large codebases [a fix for a problem can sometimes introduce another problem](https://oreil.ly/S1F8m), which [sometimes requires another rapidly pushed fix](https://oreil.ly/ipWhX), and so on. One way of coping with this, if your testing infrastructure supports it, is to just leave the tests running, associate the early push event with the pending testing event, and back-annotate the push with any broken tests as soon as possible. This way, a flawed manual push can be quickly followed by another, hopefully less flawed, manual push. If you find yourself doing a lot of manual pushes, you could consider having the break-glass mechanism automatically perform some relevant subset of release tests so you don’t get into an endless cycle of <a id="ref-id2151"></a>untested manual pushes provoking untested manual pushes.
-->

当然，这种绕行的缺点是，有时由于移动速度而发生的错误，在影响真正的用户并通过生产监控发现之前，可能不会变得明显。例如，在大型代码库[解决问题有时会引发另一个问题](https://oreil.ly/S1F8m)，即[有时需要另一个快速推进的固定](https://oreil.ly/ipWhX)，等等。处理这个的方法之一，如果你的测试基础设施支持它，就是让测试运行，将早期的推力事件与待定的测试事件联系起来，并尽快将推力与任何破碎的测试进行后退通知。这样，一个有缺陷的手动推力可以很快地被另一个，希望没有缺陷的手动推势所继而出现。如果你发现自己做了很多手工推，你可以考虑让破镜机制自动进行一些相关的释放测试子集，这样你就不会进入无尽的循环<a id="ref-id2151"></a>未经测试的手工推力引发未经测试的手工推。

<!-- English original
<a id="ref-ch14_disaster_recovery_and_resilience"></a>
-->

<a id="ref-ch14_disaster_recovery_and_resilience"></a>

<!-- English original
<a id="sec-26"></a>
-->

<a id="sec-26"></a>

<!-- English original
### Disaster Recovery and Resilience
-->

### 灾难恢复与韧性

<!-- English original
Much of the rest of the chapter is devoted to relatively small-scale testing, in either a pre-merge software context (i.e., unit tests) or a post-merge production context (i.e., canaries). But one very important category of testing is neither of those things: disaster recovery.
-->

本章其余大部分内容都用于相对小规模的测试，无论是在前置软件背景（即单位测试）还是后置生产背景（即金丝雀）中。但其中一种测试非常重要，都不是这些测试：灾难恢复。

<!-- English original
<a id="sec-27"></a>
-->

<a id="sec-27"></a>

<!-- English original
#### Introduction to DiRT
-->

#### DiRT 简介

<!-- English original
Google’s DiRT program, which [Kripa Krishnan wrote about in *ACM Queue* in 2012](https://oreil.ly/IXB0K), is a business continuity, risk management, and disaster recovery program <a id="ref-dirtovrvw"></a><a id="ref-tstng_dirt"></a>distinguished by its strong focus on practical actions and verification in production. Many other business continuity and disaster recovery (BC/DR) programs<a id="ref-id2152"></a><a id="ref-id2153"></a> focus, not unreasonably, on itemizing, measuring, and aggregating risks, in itself a difficult job with substantial compliance-related as well as organizational value. DiRT does that as well but couples it with a relentless focus on verification.
-->

Google 其 DIRT 方案[克里帕·克里希南在 2012 年写到*ACM 队列*](https://oreil.ly/IXB0K)，是一个业务连续性，风险管理，以及灾难恢复方案<a id="ref-dirtovrvw"></a> <a id="ref-tstng_dirt"></a>，因其在生产中强烈注重实际行动和核查而有所区别。许多其他业务连续性和灾后恢复（BC/DR）方案<a id="ref-id2152"></a><a id="ref-id2153"></a>注重而不是不合理地注重逐项列出、衡量和汇总风险，这本身是一项困难的工作，具有实质性的合规性以及组织价值。迪特也这么做但夫妻俩却不惜一切代价全力以赴地核查

<!-- English original
In the early period, DiRT was a yearly event scoped to a week, which was probably the right size for a company-wide event testing critical business continuity. It didn’t always happen on the same week, and the actual week selected was not widely known in advance. This was intentional, to preserve some small aspect of the element of surprise likely to accompany a real disaster event.
-->

在早期，DIRT 是每年一次的活动，范围为一周，对于测试关键业务连续性的全公司活动来说，规模可能合适。通常不会在同一周发生，这是有意的，目的是保留一个可能伴随一个真正的灾害事件的意外因素的一小部分。

<!-- English original
The program had both a top-down and a bottom-up component. In the early period, the top-down component had overarching themes that attempted to investigate specific capabilities. A given team would mix top-down priorities with its own bottom-up specifics to produce a plan for what tests would be run. The tests themselves would range across the spectrum from mostly theoretical (“what would you do if…”) to highly practical (“tear down production deployment in datacenter X and re-create it in datacenter Y with no downtime”). Usually, the team was divided according to some natural boundary, like time zone or the systems it was responsible for, and each “side” would proctor tests for the other. The test results were collated and used to drive priorities on both a team level and an overall company level. Often, a top-down theme test would end up uncovering something unexpected, so it wasn’t always predictable what the post-DiRT priorities would be.
-->

程序既包括自上而下的内容，也包括自下而上的内容。在早期，自上而下的组成部分有试图调查具体能力的总主题。某一团队将把自上而下的优先事项与自下而上的具体细节混为一谈，以制定计划，说明将进行何种测试。试验本身将涵盖范围从大部分理论（“如果......）到高度实用（“在数据中心 X 中减少生产部署，并在数据中心 Y 中重新创建，没有停机时间”）。通常，团队按一些自然界限划分，如时区或它负责的系统，每个“侧”都为对方进行试验。测试结果经过整理，用于推动团队一级和公司一级的整体优先事项。通常，自上而下的主题测试最终会发现出乎意料的事情，因此，DIRT 之后的优先事项并不总是可以预测的。

<!-- English original
Overall, the program did a good job of rooting out and at least partially addressing the kinds of accumulated dependencies that can sink the practical ability to run a company after a major disaster: systems that were entangled and failure-correlated and shouldn’t have been, restoration plans that were not implementable, and core workflows relying on single engineers’ workstations in Mountain View, CA. After a few years in operation, DiRT’s impact broadened. As a measure of success, Google was able to run itself successfully for a week from Dublin, with Mountain View being almost completely absent from continuity decision-making. (As the company grew significantly later on, however, that became much harder to do.)
-->

总体来说，该方案在根除并至少部分解决了在重大灾难后可能削弱公司经营实际能力的累积依赖性方面做了很好的工作：那些被缠绕和失败相关且不应该是的系统，那些无法实施的恢复计划，以及依赖于 Mountain View 中单个工程师工作站的核心工作流程，CA。也开始使用这些工具，作为衡量成功与否的一种标准，Google 能够从都柏林成功运行了一个星期，而 Mountain View 几乎完全没有参与连续性决策。（然而，随着该公司后来大幅增长，这变得困难得多。）

<!-- English original
Simplifying considerably, DiRT did three things that made disaster recovery and resilience testing<a id="ref-id2154"></a> tractable and relevant:

1. It treated it not just as an exercise in compliance but as an activity that resulted in inherently better systems, both technical and organizational.
2. It connected to per-team priorities, rather than being driven entirely from the top down.
3. It motivated people with broad-based internal marketing and a message that continually emphasized the value of reliability.
-->

DIRT 做了三件事，使灾难恢复和韧性测试<a id="ref-id2154"></a> 易拉性和相关：

1. 它不仅把它视为一项遵守措施，而且把它视为一项导致内在的技术和组织系统更好的活动。
2. 它与每个团队的优先事项有关，而不是完全从上而下地驱动。
3. 它激励人们广泛进行内部营销，并传递信息，不断强调可靠性的价值。

<!-- English original
Eventually, DiRT migrated away from big-bang-style events held once a year and toward a continual program, but it is still a core part of how Google works. Lessons from the program continue to influence how Google ensures it grows without diluting key aspects of reliability. It also influences how Google Cloud thinks of reliability for its customers and the infrastructure they depend on.
-->

最终，DIRT 从一年一度的大型爆炸式活动转移到一个持续方案，但它仍然是如何运作的核心部分 Google。从该方案中吸取的经验教训继续影响 Google 如何确保它不会削弱可靠性的关键方面。这也影响了 Google Cloud 如何看待其客户的可靠性和他们赖以生存的基础设施。

<!-- English original
If you were interested in putting a toe in the water of large-scale disaster recovery testing, you could do worse than start off with a program containing similar elements: top-down *and* bottom-up, end teams doing a mix of exercises but definitely including “live fire” somewhere, and internal<a id="ref-id2155"></a><a id="ref-id2156"></a> marketing emphasizing the value of the achievement.
-->

若要在大规模灾难恢复测试的水中放置脚趾，你可能比开始一个包含类似内容的程序更糟糕：上下 *财务报告和已审计财务报表* 下上，结束团队进行混合练习，但肯定包括“活火” 某处，以及内部<a id="ref-id2155"></a><a id="ref-id2156"></a> 市场营销强调成就的价值。

<!-- English original
<a id="sec-28"></a>
-->

<a id="sec-28"></a>

<!-- English original
#### Modeling service-level tests
-->

#### 为服务级测试建模

<!-- English original
One of the things DiRT gave us was a framework for understanding how and what to test at the level of entire services or systems, rather than, say, unit tests.
-->

DIRT 给我们的其中一个东西是一个了解如何和如何测试整个服务或系统的框架，而不是，比如说，单位测试。

<!-- English original
It can be challenging to figure out where to start in such circumstances. [Table 14-2](#ref-ch14_table_03), which we use to <a id="ref-dirt_serlevres"></a><a id="ref-servlvltst"></a><a id="ref-tstng_servlvlresil"></a>test service-level resilience and model test categorization, may be a useful list for inspiration. It outlines the various dimensions of reliability involved in running a system and illustrates some concrete tests you could perform to verify that particular dimension. (For a more in-depth treatment of resilience engineering in general, see [Chapter 17](17-Designing-for-Resilience.md#ref-ch17).)
-->

确定在这种情况下从哪里开始可能很困难。[表 14-2](#ref-ch14_table_03)，我们用到<a id="ref-dirt_serlevres"></a> <a id="ref-servlvltst"></a> <a id="ref-tstng_servlvlresil"></a>测试服务级别韧性和模型测试分类，可能是启发的有用列表。它概述了运行一个系统所涉及的可靠性的各个方面，并说明了一些具体测试，你可以进行这些测试来验证这一特定方面。（关于韧性 工程的一般更深入的处理，见[第 17 章](17-designing-for-resilience.md#ref-ch17)。）

<!-- English original
<a id="ref-ch14_table_03"></a>
-->

<a id="ref-ch14_table_03"></a>

<!-- English original
**Table 14-2. Service-level resilience tests**

| **Dimension** | **Subdimension** | **Test description** |
| --- | --- | --- |
| **Capacity and stability resilience** | Capacity changes | Tests how the system responds to loss of serving nodes, cold starts, and emergency resizes/turnups |
| Overload/load shedding | Tests the load-shedding mechanisms under stress |
| **Data resilience** | Backup and restore | Verifies the ability to recover data from backups |
| Data corruption identification and recovery | Tests the processes for identifying and recovering lost or corrupted data |
| Replication/consistency testing | Verifies that data replication across regions/zones works correctly and meets consistency requirements |
| **Infrastructure resilience** | Network degradation | Simulates degraded network conditions (high latency, jitter, packet loss, DNS issues) between components or regions |
| Network isolation/partitioning | Simulates network isolation between zones or regions, or within a zone. |
| DC outages/cooling/access | Performs drills related to the testing of physical datacenters, including cooling, access, and power |
| Hardware depletion | Simulates scenarios where critical physical resources (CPU, RAM, disk I/O, disk space, available hardware) are not available to maintain the production systems (e.g., a pandemic or embargo) |
| **Dependency resilience** | Third-party vendor dependencies | Tests resilience to failures or performance degradation of external APIs, SaaS providers, or vendor services, including testing of timeouts, retries, and circuit breakers |
| Dependency failure | Verifies the system’s behavior when noncritical dependencies fail (or that the system fails/degrades nicely when required dependencies fail) |
| Degraded dependencies | Tests that the system can meet its performance goals even when the servers and systems it depends on are experiencing degraded performance and/or operating at their SLO threshold |
| Run at SLO to validate client performance | Tests that when our system is performing very close to defined SLOs, the client systems consuming its services can also achieve their performance targets |
| **Failure handling and recovery** | System SPOF/failover | Simulates failures of components identified as potential “single points of failure” to confirm mitigation strategies (redundancy, failover) work |
| Rollback | Tests the ability to safely and quickly revert application binaries and configurations or infrastructure changes to a previous known-good state |
| Error and invalid data tolerance | Tests the system’s ability to handle injected errors, bad data, or fuzz tests |
| **Operational resilience** | Incident management drills | Simulates incidents to test the team’s response process, communication, escalation paths, and use of tools |
| System-specific emergency operations | Tests specific procedures for handling known system-level emergencies |
| Playbook execution and validation | Tests the clarity, accuracy, and effectiveness of documented operational procedures |
| **Configuration and change resilience** | Emergency config changes | Tests the process (approval, execution, validation, rollback) for making configuration changes |
| Release and change management | Tests processes around canary releases and feature flag rollouts, and the ability to detect and quickly react to issues introduced by changes |
| **Business continuity** | Business processes | Tests the impact of system failures on critical business processes and the ability to continue operations |
| Team resilience/staff SPOF | Tests the resilience to the absence of key personnel (cross-training, on-call rotation testing) |
| **Observability and tooling resilience** | Broken tooling | Tests operational capability when primary monitoring, alerting, deployment, or management tools are unavailable |
| Monitoring and alerting | Verifies that the appropriate alerts are fired and that appropriate data points are being monitored |
| **Security resilience** | Malicious outage | Tests risks regarding malicious knowledgeable parties |
-->

**表 14-2. 服务级别韧性测试**

| **尺寸** | **子化剂** | **测试说明** |
| --- | --- | --- |
| **能力和稳定性 韧性** | 能力变化 | 测试系统如何应对服务节点丢失、冷起伏和紧急调整大小/转场 |
| 超载/超载 | 测试压力下负载卸载机制 |
| **数据 韧性** | 备份和恢复 | 验证从备份中恢复数据的能力 |
| 数据腐败的识别和追回 | 测试查找和回收丢失或损坏数据的程序 |
| 复制/一致性测试 | 核实跨区域/区域的数据复制工作是否正确，并符合一致性要求 |
| **基础设施 韧性** | 网络退化 | 模拟组件或区域之间退化的网络条件（高延迟，焦急，包损失，DNS 问题） |
| 网络隔离/分区 | 模拟区域或区域之间或一个区域内部的网络隔离。 |
| DC 服务中断 /冷却/进入 | 进行与物理数据中心测试有关的钻探，包括冷却、存取和动力 |
| 硬件耗尽 | 模拟无法维护生产系统（例如大流行病或禁运）的关键物理资源（CPU，RAM，磁盘 I/O，磁盘空间，可用硬件）的情景 |
| **依赖性 韧性** | 第三方供应商依赖关系 | 韧性 测试外部 API、SaaS 供应商或供应商服务的故障或性能退化，包括测试超时、复试和断路器 |
| 依赖失败 | 在非关键依赖性失败时验证系统的行为（或当需要依赖性失败时系统失败/降级） |
| 退化的依赖性 | 测试系统即使依赖的服务器和系统在运行时性能下降和/或运行在 SLO 阈值，也能达到性能目标 |
| 运行于 SLO 以验证客户端的性能 | 测试当我们的系统运行非常接近定义 SLO 时，消费其服务的客户系统也可以实现它们的性能目标 |
| **处理和追回失败** | 系统 SPOF/失效 | 模拟被确定为可能确认缓解战略（冗余、故障）的“单一故障点”的组成部分的故障 |
| 回滚 | 测试将应用程序二进制和配置或基础设施的改变安全快速地回归到先前已知良好状态的能力 |
| 错误和无效的数据容性 | 测试系统处理注入错误、数据差或模糊测试的能力 |
| **运营 韧性** | 事件管理 钻 | 模拟事件，测试团队的反应过程、沟通、升级路径和使用工具 |
| 系统专用紧急行动 | 测试处理已知系统一级紧急情况的具体程序 |
| 游戏本执行和验证 | 检验有文件记载的业务程序是否明确、准确和有效 |
| **配置和更改 韧性** | 紧急配置更改 | 测试进行配置修改的过程（ 批准、执行、验证、回滚 ） |
| 发布和改革管理 | 测试金丝雀释放和特征旗的推出过程，以及检测和迅速应对变化带来的问题的能力 |
| **业务连续性** | 业务流程 | 测试系统故障对关键业务流程的影响以及继续运行的能力 |
| 团队 韧性/工作人员 SPOF | 测试 韧性 关键人员缺位（交叉培训，轮值测试） |
| **可观测性 和工具 韧性** | 工具损坏 | 在没有初级监控告警、部署或管理工具时测试业务能力 |
| 监控和告警 | 核实是否发布了适当的告警，是否监控了适当的数据点 |
| **安全 韧性** | 恶意 服务中断 | 测试恶意知情方的风险 |

<!-- English original
A frequent takeaway whenever DiRT tests have been run is that not enough monitoring is in place to discover the consequent problems—which means the “Monitoring and alerting” section of “Observability and tooling resilience” has almost always been a fruitful source of investigations. Other notable tests in the past have included disabling the internal incident management system, including during a period when access to it was arguably more important than ever. Googlers adapted to this surprisingly well. By contrast, a test that disabled the internal document rendering and update service was only able to run for a few hours before it had to be restored. Most people probably would have expected the opposite, so once again DiRT delivered valuable lessons at a relatively low cost.
-->

每当进行 DIT 测试时，经常会外出，因为没有足够的监控来发现随之而来的问题，这意味着 " 可观测性 和工具韧性 " 中的 " 监控和告警 " 一节几乎一直是调查的一个富有成果的来源。过去其他值得注意的测试包括使内部事件管理系统瘫痪，包括在可以论证进入该系统比以往任何时候更重要的时期。谷歌用户对这个反应很出色相比之下，一个禁用内部文件渲染和更新服务的测试，在必须恢复之前，只能运行几个小时。大多数人可能预料到情况会相反，因此，DIRT 再次以相对低廉的成本提供了宝贵的经验教训。

<!-- English original
[Table 14-2](#ref-ch14_table_03) can be read together with [Appendix B from the first edition of this book](https://sre.google/sre-book/service-best-practices) to help brainstorm ideas for testing. It’s almost certain that with this type of testing, you will discover something that you didn’t already know. The question is how to manage the risks, scale the program, <a id="ref-id2157"></a><a id="ref-id2158"></a><a id="ref-id2159"></a>and devise a structured way of responding to those lessons.
-->

[表 14-2](#ref-ch14_table_03)可以和[本书第一版附录 B](https://sre.google/sre-book/service-best-practices)一起阅读，以帮助脑暴想法进行测试。几乎可以肯定的是，通过这种测试，你会发现一些你不知道的东西。问题是如何管理风险，规模化方案，<a id="ref-id2157"></a><a id="ref-id2158"></a><a id="ref-id2159"></a>，并设计出一种应对这些经验教训的结构化方法。

<!-- English original
<a id="sec-29"></a>
-->

<a id="sec-29"></a>

<!-- English original
## Client-Focused Change Supervision
-->

## 以客户端为中心的变更监管

<!-- English original
One of the issues we <a id="ref-id2160"></a><a id="ref-id2161"></a>encounter in distributed systems at Google is when a binary or config rollout causes dependent services in the call chain to experience regressions. This class of issues is not easily caught in traditional canary analysis–based rollout supervision, as the regression is evident only in upstream or downstream services.
-->

我们<a id="ref-id2160"></a> <a id="ref-id2161"></a>在 Google 的分布式系统遇到的问题之一是二进制或配置推出导致呼叫链中的依赖服务体验回归。这种类型的问题不容易被传统的金丝雀分析----基于推出的监督所抓住，因为倒退只在上游或下游服务业中明显可见。

<!-- English original
To enable canary analysis across the stack, we’ve built a system called client-focused change supervision. This section describes how it works.
-->

以改变监管客户。本节叙述其运作方式。

<!-- English original
<a id="sec-30"></a>
-->

<a id="sec-30"></a>

<!-- English original
### An Example Rollout
-->

### 发布示例

<!-- English original
Consider a <a id="ref-cfcs_rolotex"></a><a id="ref-tst_cfcs_roex"></a><a id="ref-cantst_rolutex"></a>simple service composed of a frontend and a backend job, where a bad binary version (222) is being canaried on a backend job task, as seen in [Figure 14-2](#ref-ch14_fig02).
-->

考虑一个<a id="ref-cfcs_rolotex"></a><a id="ref-tst_cfcs_roex"></a><a id="ref-cantst_rolutex"></a> 由前端和后端工作组成的简单服务，其中一个糟糕的二进制版本（222）正在一个后端工作任务上被卡纳里化，见[图 14-2](#ref-ch14_fig02)。

<!-- English original
<a id="ref-ch14_fig02"></a>
![Diagram showing a service with one frontend connecting to two backend tasks, where task 0 runs a canaried bad binary version 222 and task 1 runs version 111.](assets/sre2_1402.png)
-->

<a id="ref-ch14_fig02"></a>
![图表显示一个服务，有一个前端连接两个后端任务，其中任务 0 运行一个卡纳里德坏二进制版本 222，任务 1 运行 111 版本。](assets/sre2_1402.png)

<!-- English original
**Figure 14-2. An example of a service with a bad version on the backend**
-->

**图 14-2. 后端版本不善的服务实例**

<!-- English original
Currently, the backend is midway through a rollout (from version 111 to version 222), but the frontend hasn’t been updated to handle the new data.
-->

目前，后端通过推出（从 111 版到 222 版）在中途，但前端还没有更新处理新数据。

<!-- English original
The first time a user makes a request to the frontend, the request gets routed to version 222. The frontend fails to understand the data and returns an error to the user, so they try again. This time they get routed to version 111, and everything works as expected. [Figure 14-3](#ref-ch14_fig03) shows this flow.
-->

用户第一次向前端提出请求，请求会被路由到 222 版本。前端无法理解数据，并将一个错误返回给用户，所以他们再次尝试。这次他们被传送到 111 版本，一切都如预期的那样奏效。[图 14-3](#ref-ch14_fig03) 显示这种流。

<!-- English original
<a id="ref-ch14_fig03"></a>
![Diagram illustrating the flow of requests from a frontend to two backend tasks with different binary versions, showing successful and failed routes.](assets/sre2_1403.png)
-->

<a id="ref-ch14_fig03"></a>
![图表说明请求从前端到两个后端任务，具有不同的二进制版本，显示成功和失败的路线。](assets/sre2_1403.png)

<!-- English original
**Figure 14-3. The request flow using client-focused change supervision**
-->

**图 14-3. 利用以客户为重点的改革监督程序进行的请求流程**

<!-- English original
The frontend already has metrics for RPC error counts, as shown in [Table 14-3](#ref-ch14_table_04).
-->

前端已经有 RPC 错误计数的度量衡，如[表 14-3](#ref-ch14_table_04)所示。

<!-- English original
<a id="ref-ch14_table_04"></a>
-->

<a id="ref-ch14_table_04"></a>

<!-- English original
**Table 14-3. RPC metric counts for the example frontend**

| **Metric name** | **Value** |
| --- | --- |
| `/rpc/count` | `2` |
| `/rpc/error_count` | `1` |
-->

**表 14-3. RPC 前端示例的计量**

| **计量名称** | **数值** |
| --- | --- |
| `/rpc/count` | `2` |
| `/rpc/error_count` | `1` |

<!-- English original
The backend service is returning successfully, so it doesn’t see any issue with continuing the rollout. The frontend is reporting errors in its metrics, but those errors are not correlated with any recent changes to the frontend service. Ironically, if the backend is following best practices with a gradually expanding rollout, the initial error rate is also likely to be very low across the overall request population. As a result, the problem may not be detected until the rollout has progressed much further, increasing both the impact and the time to detection and remediation.
-->

后端服务正在成功回归，前端是报告其计量错误，但这些错误与前端服务最近的任何变化没有关联。具有讽刺意味的是，如果后端采用最佳做法，逐步扩大推出，那么在整个请求人群中，初始误差率也可能非常低。因此，在推出工作取得更大进展之前，可能无法发现这一问题，从而增加了影响和探测及补救的时间。

<!-- English original
Now imagine if the metrics also reported the version of the backend each request passed through, as shown in [Table 14-4](#ref-ch14_table_05).
-->

现在想象一下，如果测量标准也报告每个请求通过后端的版本，如[表 14-4](#ref-ch14_table_05)所示。

<!-- English original
<a id="ref-ch14_table_05"></a>
-->

<a id="ref-ch14_table_05"></a>

<!-- English original
**Table 14-4. RPC metric counts with backend versions**

| **Metric Name** | **Service** | **Binary Version** | **Value** |
| --- | --- | --- | --- |
| `/rpc/attributed_count` | `backend` | `111` | `1` |
| `/rpc/attributed_error_count` | `backend` | `111` | `0` |
| `/rpc/attributed_count` | `backend` | `222` | `1` |
| `/rpc/attributed_error_count` | `backend` | `222` | `1` |
-->

**表 14-4. RPC 带有后端版本的计量计数**

| **计量名称** | **服务** | **二进制版本** | **数值** |
| --- | --- | --- | --- |
| `/rpc/attributed_count` | `backend` | `111` | `1` |
| `/rpc/attributed_error_count` | `backend` | `111` | `0` |
| `/rpc/attributed_count` | `backend` | `222` | `1` |
| `/rpc/attributed_error_count` | `backend` | `222` | `1` |

<!-- English original
Now the problem will be detected quickly, as the error rate for version 222 is high. Debugging is also easier, as the clear separation between versions allows for quick identification of where the issue is.
-->

现在这个问题会很快被检测出来，因为 222 版本的误差率很高。调试也比较容易，因为各版本之间的明确区分使得能够快速识别问题所在。

<!-- English original
Adding version metadata to the RPC response is all that’s needed in this case. But what happens when there are multiple server hops before the problem surfaces, or when the frontend is not the only consumer of the backend? And how do you do all of this without having to reinvent the wheel each time? Client-focused change supervision allows you to meet these challenges <a id="ref-id2162"></a><a id="ref-id2163"></a><a id="ref-id2164"></a>in a scalable way.
-->

将版本元数据添加到 RPC 响应中是本案所需要的全部。但是，当问题出现之前有多个服务器跳跃，或者前端不是后端的唯一消费者时，会发生什么？你怎么做到这些的，不用每次都重塑车轮？以客户为主的变革监管允许您以可扩展的方式应对这些挑战<a id="ref-id2162"></a><a id="ref-id2163"></a><a id="ref-id2164"></a>。

<!-- English original
<a id="sec-31"></a>
-->

<a id="sec-31"></a>

<!-- English original
### Implementation
-->

### 实现方式

<!-- English original
Depending on the scope of services you wish to cover, the implementation of client-focused change supervision may be more or less complex. This section explains how version metadata can be attributed to <a id="ref-rpc_resp_expvrsmetdat"></a>RPC responses and exported by clients.
-->

根据您希望涵盖的服务范围，实施以客户为重点的改革监督可能或多或少地复杂。本节解释版本元数据如何可以归结到<a id="ref-rpc_resp_expvrsmetdat"></a>RPC 回复和客户端输出。

<!-- English original
<a id="sec-32"></a>
-->

<a id="sec-32"></a>

<!-- English original
#### The simple approach
-->

#### 简单方法

<!-- English original
The first step<a id="ref-id2165"></a><a id="ref-id2166"></a> is to surface version information (covering both binaries and consumed data or configuration) alongside the RPC response. The easiest but least generic way to accomplish this would be to change all the interfaces (RPC requests and responses) to explicitly include the metadata in the message body. This is a pretty heavy lift, as it requires updating all the interface definitions, but it can work. A more scalable and generic approach would be to rely on side-channel metadata (e.g., gRPC metadata<sup><a id="ref-id2167-marker"></a>[7](#ref-id2167)</sup>) to pass version metadata along with the response. This is actually quite straightforward and requires few, if any, changes to clients or servers. It’s the approach we took.
-->

第一步<a id="ref-id2165"></a> <a id="ref-id2166"></a>是将版本信息（既包括二进制数据，也包括消耗的数据或配置）与 RPC 响应一同表面。实现这一点的最简单但最不通用的方法是改变所有接口（RPC 请求和答复），以明确将元数据纳入信件正文。这是一个相当沉重的升降机，因为它需要更新所有接口定义，但它可以工作。一个更可扩展和通用的方法是依靠侧通道元数据（如 GRPC 元数据<sup><a id="ref-id2167-marker"></a>[7](#ref-id2167)</sup>）随响应一起通过版本元数据。这实际上相当直截了当，而且客户端或服务器的改动即使有，也很少。也正是我们所采取方法。

<!-- English original
The server-side change is straightforward: have all jobs add version metadata to RPC responses. On the client side, track the outbound RPCs and extract the version metadata from the responses. For every outbound request, record the information and increment the relevant metrics.
-->

服务器侧的更改是直截了当的：所有任务都添加版本元数据到 RPC 响应中。在客户端方面，跟踪出局 RPCs，并从回复中提取版本元数据。对于每一份出入境请求，都要记录信息，并增加相关衡量标准。

<!-- English original
To make sure this setup was usable across Google, we implemented both the server- and client-side modifications as RPC interceptors. Similar approaches are possible if you can intercept the traffic or control it via Envoy or equivalent software. Now any service can include these interceptors and immediately export metrics that can be used to gate rollouts.
-->

为了保证这个设置可以在整个 Google 之间使用，我们同时实施了服务器和客户端的修改作为 RPC 截取器。也可以采取类似办法，如果可以通过特使或同等软件拦截或控制交通。现在任何服务都可以包括这些拦截器和立即导出可用于门面推出的度量衡。

<!-- English original
<a id="sec-33"></a>
-->

<a id="sec-33"></a>

<!-- English original
#### Handling multiple hops
-->

#### 处理多跳请求

<!-- English original
At Google, it’s rare<a id="ref-id2168"></a><a id="ref-id2169"></a> that a service is as simple as a single frontend and backend. Often, the service that is actually failing is several hops away from the change surface, and we need a way to ensure the metadata is propagated to wherever it needs to be. There are a few different approaches to solving this problem.
-->

在 Google，一个服务像一个单一的前端和后端一样简单，这是罕见的<a id="ref-id2168"></a> <a id="ref-id2169"></a>。通常，实际失败的服务是数个跳跃，远离变化的表面，我们需要一个方法来确保元数据传播到它需要的地方。解决这一问题有几种不同的做法。

<!-- English original
The first option is simple: for each inbound RPC, track the associated outbound RPCs it generates. You’ll need a way to track what outbound RPCs correlate to an inbound RPC and append their attributed metadata alongside the server’s. This approach allows you to track the versions of every dependency a request passed through before returning to the client. Be careful when using this method, however, as each hop causes the response extension to grow.
-->

第一个选项很简单：对于每个进站 RPC，跟踪其生成的相关出站 RPCs。需要追踪与入境 RPC 相关的出入境 RPCs，这种方法允许您在返回客户端之前跟踪每个依赖请求的版本。然而，在使用这种方法时要小心，因为每次跳动都会使反应扩展增加。

<!-- English original
You can extend this solution by adding a time-to-live (TTL) field. Each server now decides for itself how far up the stack metadata should be propagated. Every time an outbound RPC completes, the server decrements the TTL of each version in the response extension by one. When the TTL reaches zero, prune the metadata. This solution is often good enough, though it does require manually configuring each server.
-->

您可以通过添加一个时间到时间（ TTL） 字段来扩展此解决方案。每个服务器现在决定了堆积元数据传播到多远。每次出局 RPC 完成，服务器都会将响应扩展中每个版本的 TTL 减少一个。当 TTL 达到零时，将元数据推到微分。这个解决方案往往足够好，尽管它确实需要手动配置每个服务器。

<!-- English original
A more robust approach is to implement logical groupings of services. By attaching metadata to each request identifying what service the server belongs to, you can ensure that version metadata is retained until it leaves the service and reaches clients. Once again, this solution requires some configuration and knowledge of your servers, but with fewer magic numbers.
-->

更强有力的办法是实施合理的服务分类。通过在每项请求中附加元数据，识别服务器属于何种服务，可以确保版本元数据被保留到它离开服务并到达客户端。再一次，这个解决方案需要您服务器的某些配置和知识，但魔法数字较少。

<!-- English original
<a id="sec-34"></a>
-->

<a id="sec-34"></a>

<!-- English original
#### Attribution metrics
-->

#### 归因指标

<!-- English original
Consider which metrics you want to measure. Google’s approach to this process is generalized, so the focus is on globally useful data such as RPC error rate and latency. These metrics are offered out of the box.
-->

考虑一下你想测量的尺度。Google 对这一过程的方法是泛泛的，因此重点集中在全球有用的数据上，如 RPC 错误率和延迟。这些衡量标准都是从盒子里提供的。

<!-- English original
Part of the usefulness of the interceptor approach is that it’s extensible. While we have focused on generally applicable metrics, it’s reasonably straightforward to extend the<a id="ref-id2170"></a> interceptor to export custom metrics based on this data.
-->

截击器方法的有用性之一是它可以延伸。将<a id="ref-id2170"></a>拦截器扩展至基于这些数据的自定义计量器，

<!-- English original
<a id="sec-35"></a>
-->

<a id="sec-35"></a>

<!-- English original
### Using This Data
-->

### 使用这些数据

<!-- English original
After implementing <a id="ref-id2171"></a><a id="ref-id2172"></a>client-focused change supervision, your clients are now exporting the metrics you want to use for canarying your services. The next challenge is discoverability: how do you ensure that the backend server’s rollout can find and use the relevant metrics?
-->

在实施 <a id="ref-id2171"></a><a id="ref-id2172"></a> 客户端关注的变革监管后，您的客户现在正在输出您想要用于金丝雀服务的标准。下一个挑战是可发现性：如何确保后端服务器的推出能够找到和使用相关的度量衡？

<!-- English original
The naive solution is to configure all known clients manually. This works in small environments but becomes cumbersome to maintain when services have many dependents (as ours tend to) or when there is not a strict process for configuring new dependents (e.g., client registration).
-->

天真的解决办法是手动配置所有已知客户端。这在小环境中起作用，但当服务有许多依赖者（如我们倾向于的）或者没有严格程序配置新的依赖者（如客户注册）时，就变得繁琐而难以维持。

<!-- English original
In these cases, we need a solution that reduces the human maintenance burden. Ideally, a system would be in place to discover these metrics automatically and include them in the canary rollout config.
-->

在这种情况下，我们需要一种减轻人类维持负担的解决办法。理想的情况是，将有一个系统自动发现这些度量衡，并将它们纳入金丝雀的推出配置。

<!-- English original
Our solution leveraged the fact that we collect all our metric data in Monarch,<sup><a id="ref-id2173-marker"></a>[8](#ref-id2173)</sup> Google’s monitoring time-series database, and that these metrics by nature include what service they came from. We run a daily pipeline that generates the appropriate server–client mappings, which can then be automatically used to generate checks for canary analysis. Similar setups can be built with publicly available monitoring systems such as Prometheus. More advanced techniques might involve, for example, using OpenTelemetry data to construct the call graph hop by hop on demand.
-->

我们的解决方案利用了这样一个事实，即我们收集了我们所有在君主数据库中的所有度量数据<sup><a id="ref-id2173-marker"></a>[8](#ref-id2173)</sup>Google，这些度量数据自然包括它们来自什么服务。我们每天运行一个管道，生成适当的服务器客户映射，然后可以自动用于生成金丝雀分析的检查。类似的设置可以使用公开的监控系统如普罗米修斯来建立。例如，更先进的技术可能涉及利用 OpenTelemeterys 数据按要求通过 hop 构建调用图跳。

<!-- English original
<a id="sec-36"></a>
-->

<a id="sec-36"></a>

<!-- English original
### Challenges with This Approach
-->

### 这种方法面临的挑战

<!-- English original
We’ve determined that, <a id="ref-id2174"></a><a id="ref-id2175"></a>for Google, client-focused change supervision’s reliability benefits outweigh its added costs. However, it’s important to remember that it does have a cost. You are adding metadata to every RPC request, which may be minor overhead or a major addition. You’re also adding an interceptor that runs for every request, which can be quite expensive if you’re not careful.
-->

我们确定，Google 的<a id="ref-id2174"></a> <a id="ref-id2175"></a>，以客户为重点的变化监督的可靠性效益超过其增加的成本。也值得记住，您正在添加元数据到每个请求 RPC，这可能是小的间接费用或一个大添加。也添加一个拦截器，

<!-- English original
Finally, you will be creating metrics with potentially very high cardinality (i.e., a large number of unique combinations of metric labels). In some of our services, we frequently exceed 5,000 unique entries per metric. This is not unexpected, because we’re tracking all downstream services and their versions in each attributed metric. As the cardinality increases, so do the memory requirements for storing these metrics, as well as the time and processing power spent collecting them. You can mitigate this by being judicious in your selection of metric labels and by monitoring cardinality as your service grows.
-->

最后，你们将创造具有潜在极高的临界度的度量衡（即大量独特的度量标签组合）。我们的一些服务经常超过每公吨 5,000 个独特的条目。也并非意外，因为我们正在追踪下游所有服务，随着核心值的增加，存储这些度量衡的内存要求以及收集这些度量衡的时间和处理功率也随之增加。可以通过明智地选择标语标签，并通过随着服务的增长而监控基本性来缓解这种情况。

<!-- English original
<a id="sec-37"></a>
-->

<a id="sec-37"></a>

<!-- English original
### Benefits Realized by Google
-->

### Google 获得的收益

<!-- English original
It used to be<a id="ref-id2176"></a><a id="ref-id2177"></a> that rollout failures taking out dependent or depending services would only get attention in a postmortem. Now, we have a dashboard to track releases successfully blocked by change supervision. One of the places we’ve had success is our content safety platform.
-->

曾经<a id="ref-id2176"></a><a id="ref-id2177"></a>，推出失败导致依赖性或依赖性服务，只会在事后复盘中引起注意。现在，我们有一个仪表板追踪成功被改变监督阻止的释放。内容安全平台是成功的地方之一。

<!-- English original
That system serves many clients with many different needs, and definitions of success vary wildly across teams. Instead of alerting every client to every release, we’ve allowed them to define their own attributed metrics and integrated them into the canarying process for our releases. Now when a change accidentally affects the client’s integration, we can block the release before it spreads too far.
-->

该系统为许多客户服务，需求各不相同，各团队的成功定义也大不相同。而不是告警每个客户发布，我们允许他们定义自己的自定义度量衡，改变不慎影响客户整合，

<!-- English original
Recently, we caught a rollout in one of our backend services that would have caused one of our client integrations to mark 99% of that client’s content as violative, up from 1%. With a combination of change supervision and canary analysis, we were able to block the rollout before it affected many users.
-->

最近，我们发现我们的一个后端服务推出，这会导致我们的一个客户集成将 99%的客户内容标为违宪，比 1%有所增加。通过变革监督和金丝雀分析相结合，我们得以在影响许多用户之前阻止推出。

<!-- English original
<a id="ref-ch14_fault_injection_testing"></a>
-->

<a id="ref-ch14_fault_injection_testing"></a>

<!-- English original
<a id="sec-38"></a>
-->

<a id="sec-38"></a>

<!-- English original
## Fault Injection Testing
-->

## 故障注入测试

<!-- English original
If our systems <a id="ref-id2178"></a><a id="ref-id2179"></a>must occasionally fail—and as far as we know, they must, and do—then one of the best things we can do about that fact is take those lessons and improve the situation for the systems and people involved. [Chapter 11](11-Learning-from-Incidents.md#ref-ch11) talks about this in great detail, and it is a key aspect of SRE practice.
-->

如果我们的系统<a id="ref-id2178"></a><a id="ref-id2179"></a>有时必须失败——就我们所知，它们必须而且必须这样做——那么，我们在这方面能够做的最好的事情之一是吸取这些教训，改善有关系统和人员的状况。[第 11 章](11-learning-from-incidents.md#ref-ch11) 详细谈论了这一点，这是 SRE 实践的一个关键方面。

<!-- English original
A well-developed post-incident review process takes key lessons from incidents, does some preventative work based on their key contributing factors, and, as a result, increases the resilience of the systems and the capability of the staff. In fact, in some notional idealized world, if we did nothing but this over time, we would remove the underlying contributing factors behind an increasing number of outages and asymptotically approach perfect reliability.
-->

事件后审查过程的完善从事件中吸取关键教训，根据主要促成因素开展一些预防工作，从而增加韧性系统和工作人员的能力。事实上，在一些名义上的理想化世界里，如果我们只是随着时间的推移而做，我们将消除造成数量不断增加服务中断的根本原因，并非同寻常地处理完全的可靠性问题。

<!-- English original
In practice, most systems are changing too fast for this type of review to be practical, and it also has the disadvantage of being primarily reactive; even though one of the outputs is preventative work, the preventative work generally happens after we discover something bad about our systems that we didn’t know about beforehand. Fault injection—also known as chaos engineering or resilience engineering, among other names—is a way to attempt to be proactive about this. By deliberately subjecting our systems to faults in a controlled way, we can explore the failure space in advance and help our systems get better without waiting for production to tell us how.<sup><a id="ref-id2180-marker"></a>[9](#ref-id2180)</sup>
-->

在实践中，大多数系统变化太快，无法做到这种审查，而且它也有缺点，主要是被动反应；尽管其中一项产出是预防性工作，但预防性工作一般是在我们发现我们系统的一些不祥之处之后发生的，而我们事先不知道这些事情。错注——也称为混沌工程或韧性工程，等等——是试图对此采取主动的方法。通过故意以控制的方式将我们的系统置于故障之下，我们可以提前探索故障空间，帮助我们的系统在不等待生产的情况下更好，告诉我们如何运行。 <sup><a id="ref-id2180-marker"></a>[9](#ref-id2180)</sup>

<!-- English original
One way of testing improvements and testing our systems more broadly involves subjecting the systems to faults—that is, problems in underlying infrastructure or dependencies—and observing their behavior.
-->

测试改进和测试我们系统的方法之一，是使系统受到缺陷——即基本基础设施或依赖性的问题——并观察它们的行为。

<!-- English original
<a id="sec-39"></a>
-->

<a id="sec-39"></a>

<!-- English original
### Limits of Traditional Testing
-->

### 传统测试的局限

<!-- English original
Production systems <a id="ref-id2181"></a>have seemingly endless failure points. They operate on distributed infrastructure, rely on myriad external services, and are subject to an endless array of potential disruptions: network latencies, server outages, disk failures, corrupted data, misconfigurations, hotspotting, queries of death, and other assorted cascading failures. Traditional tests aren’t designed to proactively expose how a system reacts when these unexpected faults occur. They might tell you if your system works when everything is fine, but they don’t tell you how resilient it is when problems arise. This gap leaves critical vulnerabilities undiscovered until a real incident occurs, leading to costly downtime and potential loss of reputation.
-->

生产系统<a id="ref-id2181"></a>似乎有无尽的故障点。它们运行在分布式基础设施上，依赖无数的外部服务，并受到无尽一系列潜在干扰：网络延迟，服务器服务中断，磁盘故障，损坏的数据，错位，热点，死亡查询，以及其他各种串联故障。传统测试并不是要主动揭露系统在意外断层发生时的反应。可能告诉你，当一切正常时，你的系统是否正常，但当问题出现时，系统是否恢复力如何，这一缺口使得关键弱点在实际事件发生之前无法发现，导致代价高昂停机时间，并可能丧失声誉。

<!-- English original
SREs are tasked with testing a system’s ability to withstand external outages and ensuring its ongoing health—because even in carefully designed systems, failure is always a possibility, and in sufficiently large or complex systems, it’s an eventual certainty. Fault injection testing is an important element of testing that production readiness.
-->

SRE 负责测试一个系统承受外部服务中断的能力，并确保其持续的健康——因为即使在精心设计的系统中，失败总是一种可能性，在足够大或复杂的系统中，它最终是一种确定性。故障注入测试是测试这种生产准备状态的一个重要因素。

<!-- English original
<a id="sec-40"></a>
-->

<a id="sec-40"></a>

<!-- English original
### Why Fault Injection?
-->

### 为什么要注入故障？

<!-- English original
Fault injection<a id="ref-id2182"></a><a id="ref-id2183"></a> testing is a deliberate attempt to break things in a safe, controlled way, to learn lessons in advance of an actual outage and make the system more resilient. Instead of waiting for an incident to reveal a weakness, fault injection testing allows us to simulate various failure scenarios—from network blackouts and high latency to resource exhaustion and process crashes—and then analyze how the system responds.
-->

错注<a id="ref-id2182"></a> <a id="ref-id2183"></a>测试是一种故意尝试以安全，可控的方式打破事物，在实际服务中断之前吸取教训，使系统更具有弹性。而不是等待事件暴露弱点，错误注射测试让我们可以模拟各种故障情况，从网络断电和高延迟到资源耗尽和处理崩溃，

<!-- English original
It’s particularly useful to SRE teams because it can help them find hidden problems missed by traditional testing, such as race conditions, and validate that recovery works as intended. For instance, many Google services benefit from a generic spellcheck service that assists users in writing well-formed text. This should be an optional soft dependency to client services; if the spellcheck service drops offline, documents should still be saved and read successfully without spellcheck results. The owning SRE team made sure that the spellcheck service stayed a soft dependency by writing a test that ran nightly, inserting errors and high latency in RPCs to the service. It verified that the timeouts and errors were handled properly (in this case, ensuring the document was saved within latency constraints without spellchecking). Everything was reverted when the test finished so we didn’t accumulate detritus every night.
-->

尤其对 SRE 因为它能帮助他们发现传统测试所忽略的隐藏问题，例如种族条件，并验证恢复的预期效果。例如，许多 Google 服务受益于一个通用拼写检查服务，它帮助用户写出成型良好的文本。这应该是客户端服务的可选软依赖性；如果拼写检查服务下线，文档仍应保存并顺利阅读，而不检查拼写结果。拥有 SRE 的团队通过写一个夜间运行的测试，在 RPCs 中插入错误和高延迟到服务中，确保拼写检查服务保持了软依赖。检查核实了超时和错误是否得到妥善处理（在这种情况下，确保文档在延迟限制内保存，而不进行拼写检查）。测试结束后，

<!-- English original
In this way, testing via automatic fault injection verifies that consumers of the service successfully operate in both ordinary and fault-injected situations.
-->

这样，通过自动断层注射进行测试，可以验证服务消费者在普通和断层注射情况下都成功运作。

<!-- English original
<a id="sec-41"></a>
-->

<a id="sec-41"></a>

<!-- English original
### Getting Started with Fault Injection Testing
-->

### 故障注入测试入门

<!-- English original
When planning fault<a id="ref-fit_tstdsgn"></a><a id="ref-tst_fltinj_desgn"></a> injection testing for your service, one useful way to start is to use the “workflow X is resilient to fault Y as measured by Z” approach, where:

- X is the user journey, process, or interaction whose reliability you are looking to test.
- Y is the specific fault you are going to introduce—for example, network packet loss, database latency, or an infrastructure outage.
- Z is the measure of reliability you will use—for example, user-facing error rate, latency, or data freshness.
-->

在为您服务进行计划故障<a id="ref-fit_tstdsgn"></a><a id="ref-tst_fltinj_desgn"></a>注射测试时，一个有用的开始方法是使用“工作流程 X 对以 Z 测量的故障 Y 具有弹性”方法，即：

- X 是您要测试的用户行程，进程或交互。
- Y 是您要引入的具体错误—— 例如网络包丢失、数据库延迟 或基础设施服务中断。
- Z 是您将使用的可靠性的衡量标准——例如用户的显示错误率延迟，或者数据新鲜度。

<!-- English original
This approach provides you with specific areas to consider and questions to answer as you build your test plan. Consider the specific aspects of reliability you want to evaluate—that is, what experience your users should have if and when a fault occurs in production. Ideally, they will not notice at all, but your system may not yet be sufficiently resilient to achieve that goal. Choose your target carefully, focusing on a single noncritical component with known dependencies. Then inject errors or latency, and monitor the results. If you’re looking to build experience, you could start your testing in a staging or development environment, but given the hugely increased value of testing in production, you should plan on moving there. This will enable you to identify issues that affect actual users. Of course, when testing in production, always prioritize safety and implement safeguards to minimize risk.
-->

这种方法为您提供了在您制定测试计划时需要考虑的具体领域和问题答案。考虑一下您想要评价的可靠性的具体方面——即，如果生产时出现故障，用户应该有什么样的经验。理想的情况是，他们根本不会注意到，但你们的系统可能还没有足够具有达到这一目标的复原力。仔细选择目标，专注于一个已知依赖性的单一非关键组件。然后注射错误或延迟，并监控结果。若要积累经验，你可以在中转或开发环境中开始测试，但鉴于测试在生产中的价值大大增加，你应该计划去到那里。这将使得您能够识别影响实际用户的问题。当然，在生产过程中进行测试时，始终将安全放在优先地位，并落实保障措施，以尽量减少风险。

<!-- English original
When designing your tests, you can get ideas from previous outages or incidents. For instance, if you had an outage where your service did not correctly handle a database connection loss, and you have remedied that with new redundancy, you can build a test to see if the improvement solves the problem in the way you anticipated. Other common options for faults are network outages, resource exhaustion, and service dependency degradation. You don’t need fancy tools to get started. Even shell scripts to manually stop a service or block network traffic can be immensely useful in the beginning. Over time, invest in automation and tooling, but if you’re just starting out, reducing network capacity while monitoring the performance of the system can be sufficient.
-->

在设计测试时，可以从先前服务中断或事故中获取想法。例如，如果你有一个服务中断，而你的服务没有正确处理数据库连接损失，并且你用新的冗余来补救，你可以建立一个测试，看看改进是否以你预期的方式解决问题。其他常见的断层选择有网络服务中断，资源耗竭，服务依赖性退化。开始不需要花哨的工具。甚至手动停止某项服务的 shell 脚本或屏蔽网络流量在开始阶段都可能非常有用。随着时间的推移，投资自动化和工具化，但如果你刚刚开始，在监控系统性能的同时降低网络能力就足够了。

<!-- English original
Plan your test carefully. Document what you want to test, what you want to accomplish, how you will conduct the test, how you will monitor the results, and how you will know if the test is successful. It’s also important to include a detailed plan for backing out of your test. While a skilled engineer should write the plan, anyone on the team should be able to easily execute the rollback to a steady state—you don’t want to struggle to return your service to a healthy state! If you’re doing this in staging as opposed to production, service restoration can be looser, but our experience is that testing everything in staging first adds a lot of overhead and complicates restoration protocols. It’s generally best kept for getting started, as described earlier, or for really key or dangerous tests. Finally, ensure thorough review: get your plan and any scripts you intend to run against your service peer-reviewed, including by owners of your downstream dependencies and business stakeholders, as appropriate.
-->

仔细计划测试记录您想要测试什么，想要完成什么，您将如何进行测试，您将如何监控测试结果，以及您将如何知道测试是否成功。也有必要包括一个详细的计划，团队中任何人都应该能够轻松执行回滚 ，稳健的状态，服务恢复可能更加松散，但我们的经验是，测试一切在运行中首先会增加许多高空，并增加恢复协议的复杂性。通常最好能像前文所述那样，最后，确保彻底审查：获取您的计划和任何您打算运行的脚本与您的服务相对应的同行审查，包括您的下游依赖和企业的所有人利益相关方 酌情审查。

<!-- English original
When you’re ready, run your test and document the results. Especially when you’re just getting started, there may not be a lot to see, and often the test won’t work the way you expect. If your service has a low queries-per-second (QPS) rate, injecting a fault may not have much impact, and if you’re running the test in a staging environment rather than production, you may not have enough traffic to get an interesting result. Treat the first few tests as information gathering for your next try. Once you’ve run a series of tests and have the results, get together with your team and figure out next steps. If your test goes badly—i.e., if it causes an outage or doesn’t do what you expect—don’t sweep the results under a convenient carpet.<sup><a id="ref-id2184-marker"></a>[10](#ref-id2184)</sup> Instead, broadcast them along with the improvements you’ve identified and, where appropriate, the designs for the architectural changes that will be made to address the issues. Send a periodic report showing all the tests run, the results, and<a id="ref-id2185"></a><a id="ref-id2186"></a> the improvements, and congratulate your team.
-->

准备好之后，进行测试并记录结果。特别是当你刚刚开始的时候，可能没有太多东西可以看，并且常常测试会无法按你预期的方式进行。服务若每秒（QPS）的查询率低，注射断层可能不会产生多大影响，如果你在中转环境中进行测试，而不是生产，你可能没有足够的流量来获得有趣的结果。将前几次测试作为下次尝试的信息收集。与团队一起寻找下一步。如果你的测试失败了—— 即如果它导致服务中断 或没有做你预期的— 不要在方便的地毯下扫清结果。<sup><a id="ref-id2184-marker"></a>[10](#ref-id2184)</sup> 相反，在您确定的改进的同时，播放这些结果，并酌情播放为解决这些问题而将进行的建筑改造的设计。发送定期报告，显示所有测试，结果，以及<a id="ref-id2185"></a><a id="ref-id2186"></a>改进情况，并祝贺您的团队。

<!-- English original
<a id="sec-42"></a>
-->

<a id="sec-42"></a>

<!-- English original
### Testing Infrastructure
-->

### 测试基础设施

<!-- English original
One way to adequately <a id="ref-id2187"></a><a id="ref-id2188"></a>test environmental isolation, and thereby verify that each environment can work independently, is through <a id="ref-id2189"></a>network segmentation. Network segmentation is a catch-all term to describe network disruptions that negatively impact a service; one example would be a fiber cut that results in a service in London being unable to reach a database in Dublin.
-->

一种充分的方法<a id="ref-id2187"></a><a id="ref-id2188"></a>测试环境隔离，从而验证每个环境能够独立工作，就是通过<a id="ref-id2189"></a>网络分割。网络分割是一个囊括一切的术语，用来描述对某项服务产生不利影响的网络中断；一个例子是纤维切削，导致伦敦的某项服务无法到达都柏林的数据库。

<!-- English original
There are many ways to isolate network segments and many tools that help. Whichever you choose, make sure, before starting, that you can always revert your changes. (This might require, for example, tools that will revert packet filtration after some guaranteed period of time has elapsed, in case the filtration is a little too zealous.) One generally available fault injection option that doesn’t require access to special tools is adding a highly restrictive firewall rule that will allow only a small amount of traffic to reach the target.
-->

有许多方法可以隔离网络段和许多帮助的工具。无论您选择哪一个，在开始前确保您总是可以返回您的修改。（例如，这可能需要在一定的一段时间过后恢复包过滤的工具，以防过滤有点过于狂热。） 一个一般可以使用的不需要使用特殊工具的断层注射方案增加了一个高度限制性的防火墙规则，只能让少量流量到达目标。

<!-- English original
Another flavor of fault injection testing that can tell you how your system is performing is <a id="ref-id2190"></a>resource exhaustion: how your service behaves when there is a shortage of a critical resource. Start by identifying the target, possibly by identifying the part of the service that interacts with a hard drive, such as a database write function. Then inject the fault, either by using a tool for that purpose or by writing a script that intercepts the call, causes it to fail, and returns an error. A healthy service should not crash under these circumstances; an error message that correctly indicates the problem (e.g., “disk full”) should appear, the end user should get a “database-level write failed” message, and monitoring should indicate the impending SLO violation at a suitable level of urgency.
-->

另一种能告诉你系统如何运行的故障注入测试的味道是<a id="ref-id2190"></a>资源耗尽：在关键资源短缺时，你的服务表现如何。开始识别目标，可能识别服务中与硬盘交互的部分，如数据库写入功能。然后通过为此使用工具或写一个截取呼叫的脚本来注入断层，导致其失败，并返回一个错误。健康服务不应在这种情况下崩溃；应出现正确显示问题的错误信息（如“盘满”），最终用户应获得“数据库级的写不成功”信息，监控应在适当紧急级别上显示即将发生的 SLO 违规行为。

<!-- English original
<a id="ref-ch14_testing_dependencies"></a>
-->

<a id="ref-ch14_testing_dependencies"></a>

<!-- English original
<a id="sec-43"></a>
-->

<a id="sec-43"></a>

<!-- English original
### Testing Dependencies
-->

### 测试依赖项

<!-- English original
Outages may be caused <a id="ref-id2191"></a><a id="ref-id2192"></a>by the service itself (e.g., if a bug made it to production), but they can also be caused by the service’s dependencies. Your service may have good regional or datacenter isolation, but if you have dependencies that don’t, and one of them has a global outage, is your service ready to gracefully handle the error? You can approach this kind of testing as you do testing in your own service, by identifying the potential issues and designing tests to mimic the failure conditions under safe circumstances. Since you have access to your service but potentially not to services it depends on, a good option is to do some core-level fault injection,<sup><a id="ref-id2193-marker"></a>[11](#ref-id2193)</sup> basically modifying your service to introduce a failure point. This might involve creating a mock object for the dependency that returns an error or timeout. Another option is to return a predefined error response, like a `504`, to simulate a dependency timing out.
-->

服务中断可能由服务本身引起<a id="ref-id2191"></a><a id="ref-id2192"></a>（例如，如果一个 bug 使它生产出来），但也可能由服务依赖性引起。您的服务可能具有良好的区域或数据中心隔离，但如果您有不依赖，其中之一具有全球服务中断，您的服务是否准备好优雅地处理错误？可以通过识别潜在的问题，设计测试来模仿安全条件下的故障条件，在自己服务中进行测试时，可以进行这种测试。由于您可以使用服务，但可能无法使用它所依赖的服务，因此一个好的选择是做一些核心层面的断层注射，<sup><a id="ref-id2193-marker"></a>[11](#ref-id2193)</sup> 基本上修改您的服务，引入一个故障点。这可能需要为返回错误或超时的依赖性创建一个模拟对象。另一个选项是返回一个预定义的错误响应，比如`504`，模拟依赖时间的终止。

<!-- English original
If this testing reveals that the broken dependency prevents the core service from meeting its SLO, you’ll need to implement an appropriate mitigation (see [Chapter 17](17-Designing-for-Resilience.md#ref-ch17) for more on this topic). Solutions vary depending on the services in question, but one common example would be serving image placeholders if a storage backend is unavailable. Note that in some scenarios mitigation is impractical, extremely costly, or simply not possible. In these cases, a detailed discussion between SREs, product engineers, and business stakeholders is required to figure out the right thing to do.
-->

如果测试显示，中断的依赖性阻碍了核心服务满足 SLO，您需要实施适当的缓解（ 更多关于这个话题，请参看 [第 17 章](17-designing-for-resilience.md#ref-ch17) ）。解决方案因服务的不同而不同，但一个常见的例子就是，如果存储后端不存在，将为图像占位符服务。请注意，在某些假设情况下，缓解是不切实际的、代价极高的，或者根本不可能。在这种情况下，需要在 SRE，产品工程师，和企业利益相关方之间进行详细的讨论，以找出正确的方法。

<!-- English original
<a id="sec-44"></a>
-->

<a id="sec-44"></a>

<!-- English original
### Modeling Large-Scale Outages
-->

### 模拟大规模服务中断

<!-- English original
Google SREs often use an internal tool,<sup><a id="ref-id2194-marker"></a>[12](#ref-id2194)</sup> Catzilla, for small-scale <a id="ref-id2195"></a><a id="ref-id2196"></a><a id="ref-id2197"></a>fault-tolerance scenarios. Catzilla injects RPC errors and delays into service dependencies by taking a set of target services that support fault injection and instructing them to return RPC errors or simulate delayed RPC calls.
-->

Google SRE 经常使用内部工具，<sup><a id="ref-id2194-marker"></a>[12](#ref-id2194)</sup> Catzilla，用于小规模的<a id="ref-id2195"></a> <a id="ref-id2196"></a> <a id="ref-id2197"></a> 过失容忍假想。Catzilla 通过采取一组支持断层注入的目标服务，并指示它们返回 RPC 错误或模拟延迟的 RPC 呼叫，从而向服务依赖注入 RPC 错误和延迟。

<!-- English original
In the case of large-scale events like a datacenter outage simulation, however, using Catzilla is insufficient—it’s too difficult to identify all the services in a datacenter, and missing even one service may invalidate the test scenario.
-->

然而，在数据中心服务中断模拟等大规模事件中，使用 Catzilla 是不够的，在数据中心内确定所有服务太困难，甚至缺失一项服务都可能使测试方案失效。

<!-- English original
To perform higher-fidelity, larger-scale disaster simulations than Catzilla allows, we use a special system daemon that manages network configurations to drop network packets for certain destinations. All machines in specific datacenters have this daemon, so we can reliably simulate an entire datacenter being offline. We can also perform the simulation on a per-service level, affecting only specifically targeted services rather than all services present in the datacenter. This technique can be used to derisk a “full” network disconnect, by testing and fixing individual services first, or to address observed impact by disconnecting only services where issues were found, allowing much faster and cheaper iteration.
-->

为了进行比 Catzilla 允许的更高真实度，更大的灾难模拟，我们使用一个特殊的系统守护进程，管理网络配置，为某些目的地放下网络包。所有在特定的数据中心中的机器都有这个守护进程，所以我们可以可靠地模拟整个数据中心离线。我们还可以在每服务一级进行模拟，只影响特定目标服务，而不是数据中心中的所有服务。这一技术可以用来消除“完全”网络断开的风险，首先测试和确定个别服务，或者通过仅在发现问题时断开服务来解决观察到的影响，从而能够更快、更便宜地进行迭代。

<!-- English original
<a id="ref-ch14_formal_methods"></a>
-->

<a id="ref-ch14_formal_methods"></a>

<!-- English original
<a id="sec-45"></a>
-->

<a id="sec-45"></a>

<!-- English original
## Formal Methods
-->

## 形式化方法

<!-- English original
Formal testing methods <a id="ref-id2198"></a><a id="ref-id2199"></a>are a collection of mathematically rigorous techniques and tools used for the specification, development, analysis, and verification of software and hardware systems. The core principle of formal methods is the use of mathematics and logic to model system behavior, moving beyond the inherent imprecision of natural language descriptions and diagrams. Unlike traditional testing, which typically examines only a finite subset of a system’s possible behaviors and struggles to reproduce unanticipated edge cases, formal methods provide a means to symbolically analyze the entire state space of a design. This ability lets you establish various important properties that can be proven to be true for all possible inputs and under all conditions, providing a mathematical safety net for critical systems.
-->

正式测试方法<a id="ref-id2198"></a> <a id="ref-id2199"></a>是一套数学严谨的技术和工具的集合，用于软件和硬件系统的规格，开发，分析和验证。形式化方法的核心原理是使用数学和逻辑来模型系统行为，超越自然语言描述和图的固有不精确性。传统的测试通常只检查一个系统可能的行为和斗争的有限子集，以复制意外的边缘案例，而正规的方法则不同，它提供了一种象征性地分析设计整个状态空间的手段。这种能力可以使你建立各种重要属性，这些属性可以被证明是所有可能的投入和在一切条件下都是真的，为关键系统提供数学安全网。

<!-- English original
<a id="ref-ch14_using_formal_methods"></a>
-->

<a id="ref-ch14_using_formal_methods"></a>

<!-- English original
<a id="sec-46"></a>
-->

<a id="sec-46"></a>

<!-- English original
### Using Formal Methods
-->

### 使用形式化方法

<!-- English original
One way of<a id="ref-tst_frmthd"></a><a id="ref-frmthd"></a><a id="ref-tst_lsfts_frmthd"></a><a id="ref-tlapls"></a> understanding what you can do with these methods is to look at an example. Suppose we’re looking at two processes attempting to obtain a mutex—a well-known distributed systems primitive that provides mutually exclusive access to a resource. In our initial approach, we decide that each process will do this by checking if the other process’s flag is free, and if so setting its own flag and acquiring the resource.
-->

<a id="ref-tst_frmthd"></a> <a id="ref-frmthd"></a> <a id="ref-tst_lsfts_frmthd"></a> <a id="ref-tlapls"></a> 一种理解这些方法所能做的是看一看例。假设我们正研究两个过程，分布式系统原始的，提供相互排斥的资源获取。我们决定每个过程都这样做，

<!-- English original
To assess this approach for <a id="ref-tol_tlaplus"></a>correctness, we can use a formal methods tool called TLA+.<sup><a id="ref-id2200-marker"></a>[13](#ref-id2200)</sup> TLA+ is founded on simple mathematics (primarily [Zermelo–Fraenkel set theory](https://oreil.ly/Lcpwl)) and a specialized logic known as the <a id="ref-id2201"></a><a id="ref-id2202"></a>Temporal Logic of Actions (TLA). A TLA+ specification defines a system as a state machine. It consists of a formula describing the set of valid initial states and a next-state relation that specifies all possible atomic steps (transitions) the system can take. A behavior, or execution, of the system is an infinite sequence of states that starts in an initial state and where each consecutive pair of states is related by the next-state relation. Temporal logic operators, such as `[]` (always) and `<>` (eventually), are used to specify properties that must hold over all possible behaviors.
-->

为了评估这一方法<a id="ref-tol_tlaplus"></a>正确性，我们可以使用一种形式化方法工具，称为 TLA+. <sup><a id="ref-id2200-marker"></a>[13](#ref-id2200)</sup> TLA+基于简单的数学（主要是[泽尔梅洛-弗赖昂克尔套装理论](https://oreil.ly/Lcpwl)），以及一种被称为<a id="ref-id2201"></a> <a id="ref-id2202"></a> 动作的时序逻辑（TLA）。ATLA+规格定义一个系统为状态机器。它包括一个公式，描述一组有效的初始状态和一个指定系统可以采取的所有可能的原子步骤（过渡）的邻态关系。系统的行为，或执行，是从初始状态开始的无限状态序列，其中每对连续的状态都与下一个状态关系有关。时态逻辑操作符，如`[]`（总是）和`<>`（最终），被用于指定必须持有所有可能行为属性。

<!-- English original
This is our attempt to implement the core approach in TLA+ specification form:
-->

这是我们试图在 TLA+规格表格中实施核心方法：

<!-- English original
```tla
---- MODULE NaiveMutex ----
  EXTENDS Integers
  VARIABLES processState, flag
  vars == <<processState, flag>>
  Processes == {0, 1}
  Other(i) == 1 - i
  Init ==
      /\ processState = [i \in Processes |-> "idle"]
      /\ flag = [i \in Processes |-> FALSE]

  \* Step 1: check if the other process's flag is free
  Check(i) ==
      /\ processState[i] = "idle"
      /\ flag[Other(i)] = FALSE
      /\ processState' = [processState EXCEPT ![i] = "set"]
      /\ UNCHANGED <<flag>>

  \* Step 2: set our own flag
  Set(i) ==
      /\ processState[i] = "set"
      /\ flag' = [flag EXCEPT ![i] = TRUE]
      /\ processState' = [processState EXCEPT ![i] = "cs"]

  \* Step 3: leave critical section
  Exit(i) ==
      /\ processState[i] = "cs"
      /\ flag' = [flag EXCEPT ![i] = FALSE]
      /\ processState' = [processState EXCEPT ![i] = "idle"]
  Next ==
      \E i \in Processes: Check(i) \/ Set(i) \/ Exit(i)
  Spec == Init /\ [][Next]_vars

  \* INVARIANT: at most one process in the critical section
  MutualExclusion ==
      ~(processState[0] = "cs" /\ processState[1] = "cs")
====
```
-->

```tla
---- MODULE NaiveMutex ----
  EXTENDS Integers
  VARIABLES processState, flag
  vars == <<processState, flag>>
  Processes == {0, 1}
  Other(i) == 1 - i
  Init ==
      /\ processState = [i \in Processes |-> "idle"]
      /\ flag = [i \in Processes |-> FALSE]

  \* Step 1: check if the other process's flag is free
  Check(i) ==
      /\ processState[i] = "idle"
      /\ flag[Other(i)] = FALSE
      /\ processState' = [processState EXCEPT ![i] = "set"]
      /\ UNCHANGED <<flag>>

  \* Step 2: set our own flag
  Set(i) ==
      /\ processState[i] = "set"
      /\ flag' = [flag EXCEPT ![i] = TRUE]
      /\ processState' = [processState EXCEPT ![i] = "cs"]

  \* Step 3: leave critical section
  Exit(i) ==
      /\ processState[i] = "cs"
      /\ flag' = [flag EXCEPT ![i] = FALSE]
      /\ processState' = [processState EXCEPT ![i] = "idle"]
  Next ==
      \E i \in Processes: Check(i) \/ Set(i) \/ Exit(i)
  Spec == Init /\ [][Next]_vars

  \* INVARIANT: at most one process in the critical section
  MutualExclusion ==
      ~(processState[0] = "cs" /\ processState[1] = "cs")
====
```

<!-- English original
Here is a human-readable restatement of this specification:

- We start off in the `Init` state with two processes (0, 1). The process states are represented in the `processState` and `flag` variables. They are both `"idle"`, and neither of them wants to acquire the mutex—each has its `flag` variable set to `FALSE`.
- Rules for how things can change are:

  - When a process is in the `"idle"` state, it checks that the other process’s `flag` is `FALSE` and, if so, moves to the `"set"` state.
  - When a process is in the `"set"` state, it sets its own `flag` to `TRUE`, then enters the critical section (`"cs"`) state.
  - When a process is in the `"cs"` state, it resets its flag and goes back to `"idle"`.
- Every step of the simulation involves some process taking some action (defined as `Next`), and we always start in `Init` and then loop around on `Next`.
- The key line is the `MutualExclusion` invariant—we never want both processes to be in the critical section at the same time. It’s possible to specify quite sophisticated constraints here, but we’ll keep it simple for now.
-->

以下是这个规格的可读重述：

- 我们从`Init`状态开始有两个过程（0,1）。过程状态在`processState`和`flag`变量中都有体现。两者都是`"idle"`，而且他们都不愿意获得变异物——每个变异物的`flag`被设定为`FALSE`。
- 如何改变的规则是：

  - 当一个过程处于`"idle"`状态时，它会检查另一个过程的`flag`是`FALSE`，如果是的话，它会移动到`"set"`状态。
  - 当一个过程处于`"set"`状态时，它会设定自己的`flag`至`TRUE`，然后进入临界部分（`"cs"`）状态。
  - 当一个过程处于`"cs"`状态时，它会重新调整它的旗帜，并回到`"idle"`。
- 模拟的每一个步骤都涉及一些过程采取一些动作（定义为`Next`），我们总是从`Init`开始，然后绕着`Next`绕圈。
- 关键线是`MutualExclusion` 的不变量——我们从来不希望这两个过程同时出现在关键部分。可能在这里明确相当复杂的限制，

<!-- English original
We won’t outline TLA+ syntax here—online resources are probably best for that—but the following Python code produces similar output and provides a taste of what the TLA+ is doing:
-->

我们不会在这里概括 TLA+语法——在线资源可能最适合这样做——但以下的 Python 代码会产生类似的输出，并提供 TLA+正在做的品味：

<!-- English original
```python
import random

class NaiveMutex:
    def __init__(self):
        self.Procs = {0, 1}
        self.processState = {i: "idle" for i in self.Procs}
        self.flag = {i: False for i in self.Procs}

    def other(self, i):
        return 1 - i

    # Step 1: Check
    def check(self, i):
        if self.processState[i] == "idle" and not self.flag[self.other(i)]:
            self.processState[i] = "set"
            return True
        return False

    # Step 2: Set
    def set_flag(self, i):
        if self.processState[i] == "set":
            self.flag[i] = True
            self.processState[i] = "cs"
            return True
        return False

    # Step 3: Exit
    def exit(self, i):
        if self.processState[i] == "cs":
            self.flag[i] = False
            self.processState[i] = "idle"
            return True
        return False

    # One nondeterministic step (like Next)
    def step(self):
        i = random.choice(list(self.Procs))
        actions = [self.check, self.set_flag, self.exit]
        random.shuffle(actions)

        for action in actions:
            if action(i):
                return (i, action.__name__)
        return None

    # Invariant: Mutual exclusion
    def mutual_exclusion_holds(self):
        return not (
            self.processState[0] == "cs" and
            self.processState[1] == "cs"
        )

m = NaiveMutex()

for step in range(50):
    action = m.step()
    print(step, action, m.processState, m.flag)

    if not m.mutual_exclusion_holds():
        print("Violation!")
        break
```
-->

```python
import random

class NaiveMutex:
    def __init__(self):
        self.Procs = {0, 1}
        self.processState = {i: "idle" for i in self.Procs}
        self.flag = {i: False for i in self.Procs}

    def other(self, i):
        return 1 - i

    # Step 1: Check
    def check(self, i):
        if self.processState[i] == "idle" and not self.flag[self.other(i)]:
            self.processState[i] = "set"
            return True
        return False

    # Step 2: Set
    def set_flag(self, i):
        if self.processState[i] == "set":
            self.flag[i] = True
            self.processState[i] = "cs"
            return True
        return False

    # Step 3: Exit
    def exit(self, i):
        if self.processState[i] == "cs":
            self.flag[i] = False
            self.processState[i] = "idle"
            return True
        return False

    # One nondeterministic step (like Next)
    def step(self):
        i = random.choice(list(self.Procs))
        actions = [self.check, self.set_flag, self.exit]
        random.shuffle(actions)

        for action in actions:
            if action(i):
                return (i, action.__name__)
        return None

    # Invariant: Mutual exclusion
    def mutual_exclusion_holds(self):
        return not (
            self.processState[0] == "cs" and
            self.processState[1] == "cs"
        )

m = NaiveMutex()

for step in range(50):
    action = m.step()
    print(step, action, m.processState, m.flag)

    if not m.mutual_exclusion_holds():
        print("Violation!")
        break
```

<!-- English original
Given this description of how the system operates, the <a id="ref-id2203"></a>TLC model checker—which is part of the TLA+ toolchain—can verify expected invariants. This is a useful and practical technique for writing down how you expect your system to work and seeing how it actually works. When an invariant is violated, TLC stops its state exploration and provides the sequence of states the system went through at the time of violation. This trace allows you to determine why the invariant was violated and fix the problems with the spec by (for example) updating variables, transition definitions, etc.
-->

鉴于对系统如何运行的这种描述，<a id="ref-id2203"></a>TLC 模型检查器——它是 TLA+工具链的一部分——可以验证预期的变异物。这是一个实用的实用技术，用来记录你如何期望你的系统运作，并查看它的实际运作。当一个不变量被侵犯时，TLC 停止其状态探索，并提供系统在违反时所经历的状态的序列。这个跟踪可以让您确定为什么不变量被违反，并通过（例如）更新变量，过渡定义等来解决与该谱的问题。

<!-- English original
In this case, when we run the TLC checker, it informs us that the invariant is violated and prints out the set of steps that led to the invariant violation:
-->

这么说来，当我们运行 TLC 并打印出导致不常违纪的一组步骤：

<!-- English original
```text
Error: Invariant MutualExclusion is violated.
Error: The behavior up to this point is:
State 1: <Initial predicate>
/\ flag = (0 :> FALSE @@ 1 :> FALSE)
/\ pc = (0 :> "idle" @@ 1 :> "idle")
State 2: <Check line 12, col 7 to line 15, col 21 of module NaiveMutex>
/\ flag = (0 :> FALSE @@ 1 :> FALSE)
/\ pc = (0 :> "set" @@ 1 :> "idle")
State 3: <Check line 12, col 7 to line 15, col 21 of module NaiveMutex>
/\ flag = (0 :> FALSE @@ 1 :> FALSE)
/\ pc = (0 :> "set" @@ 1 :> "set")
State 4: <Set line 18, col 7 to line 20, col 38 of module NaiveMutex>
/\ flag = (0 :> TRUE @@ 1 :> FALSE)
/\ pc = (0 :> "cs" @@ 1 :> "set")
State 5: <Set line 18, col 7 to line 20, col 38 of module NaiveMutex>
/\ flag = (0 :> TRUE @@ 1 :> TRUE)
/\ pc = (0 :> "cs" @@ 1 :> "cs")
13 states generated, 9 distinct states found, 1 states left on queue.
The depth of the complete state graph search is 5.
The average outdegree of the complete state graph is 1
(minimum is 0, the maximum 2 and the 95th percentile is 2).
```
-->

```text
Error: Invariant MutualExclusion is violated.
Error: The behavior up to this point is:
State 1: <Initial predicate>
/\ flag = (0 :> FALSE @@ 1 :> FALSE)
/\ pc = (0 :> "idle" @@ 1 :> "idle")
State 2: <Check line 12, col 7 to line 15, col 21 of module NaiveMutex>
/\ flag = (0 :> FALSE @@ 1 :> FALSE)
/\ pc = (0 :> "set" @@ 1 :> "idle")
State 3: <Check line 12, col 7 to line 15, col 21 of module NaiveMutex>
/\ flag = (0 :> FALSE @@ 1 :> FALSE)
/\ pc = (0 :> "set" @@ 1 :> "set")
State 4: <Set line 18, col 7 to line 20, col 38 of module NaiveMutex>
/\ flag = (0 :> TRUE @@ 1 :> FALSE)
/\ pc = (0 :> "cs" @@ 1 :> "set")
State 5: <Set line 18, col 7 to line 20, col 38 of module NaiveMutex>
/\ flag = (0 :> TRUE @@ 1 :> TRUE)
/\ pc = (0 :> "cs" @@ 1 :> "cs")
13 states generated, 9 distinct states found, 1 states left on queue.
The depth of the complete state graph search is 5.
The average outdegree of the complete state graph is 1
(minimum is 0, the maximum 2 and the 95th percentile is 2).
```

<!-- English original
The first line is the most important one: our expected invariant is wrong. TLC has shown us that our proposed design has a race condition because of its nonatomic check-and-set behavior. It describes what happens as follows: in state 1, both processes start out as `'idle'`, not wanting the lock. In state 2, process 0 checks that process 1’s flag is `FALSE` and moves to `"set"`. Then, process 1 does the same thing in state 3. In state 4, process 0 moves into the critical section and sets its flag. Finally, in state 5, both of the processes are in the critical section and both flags are set, at which point the invariant is violated.
-->

第一行是最重要的一条：我们期望的无变体是错误的。TLC 向我们表明，我们提出的设计由于其非原子检查和设置行为而具有了竞赛条件。它描述发生的情况如下：在状态 1 中，两个过程都以`'idle'`开头，而不是想要锁。州 2 流程 0 检查流程 1 的旗帜`FALSE`移动到`"set"`。然后，流程 1 在状态 3 中做同样的事情。在第四状态，过程 0 移动到关键部分并设定其旗帜。最后，在第 5 州，这两个过程都处于关键部分，两面旗帜都设置好，此时不变量被侵犯。

<!-- English original
Creating representative TLA+ specifications for existing software is difficult, but generative AI tools can help, meaning that it is now becoming practical to formally verify even large software systems. Starting a complex greenfield software project with formal guardrails like this is a huge help for reliability and can flow naturally from the kind of <a id="ref-id2204"></a><a id="ref-id2205"></a><a id="ref-id2206"></a><a id="ref-id2207"></a><a id="ref-id2208"></a>whiteboard session you often have at the beginning of a project.
-->

创建代表性 TLA+现有软件的规格是困难的，但基因化 AI 工具可以有所帮助，这意味着现在正式验证甚至大型软件系统也变得实用。启动一个复杂的绿地软件项目，配备这样的正式的护栏，对于可靠性是一个巨大的帮助，并且可以自然地从项目开始时你经常拥有的<a id="ref-id2204"></a> <a id="ref-id2205"></a> <a id="ref-id2206"></a> <a id="ref-id2207"></a> <a id="ref-id2208"></a> 白板会话中流出来。

<!-- English original
<a id="sec-47"></a>
-->

<a id="sec-47"></a>

<!-- English original
### Two Classes of Formal Verifiers
-->

### 两类形式化验证器

<!-- English original
A variety of formal verification tools exist, each with its own strengths and limitations. At a high level, these verifiers can be grouped into two classes: model checkers and theorem provers. Understanding their complementary strengths and weaknesses is key to selecting the right approach for a given problem.
-->

现有各种正式核查工具，每个工具都有其优点和局限性。在高水平上，这些验证器可以分为两个类别：模型检查器和定理证明器。了解它们相辅相成的长处和弱点是选择正确办法解决特定问题的关键。

<!-- English original
<a id="sec-48"></a>
-->

<a id="sec-48"></a>

<!-- English original
#### Model checking
-->

#### 模型检查

<!-- English original
As we saw in [“Using Formal Methods”](#ref-ch14_using_formal_methods), model checking is an automated, algorithmic technique that works <a id="ref-id2209"></a><a id="ref-id2210"></a><a id="ref-id2211"></a>by exhaustively exploring the state space of a system model. TLA+’s TLC is an example of a model checker. These verifiers describe a system using a finite state model and one or more properties expressed in a temporal logic such as linear temporal logic (LTL) or computation tree logic (CTL).
-->

正如我们在[“使用形式化方法”](#ref-ch14_using_formal_methods)中看到的，模型检查是一种自动化的，算法技术，通过详尽探索一个系统模型的状态空间，可以奏效<a id="ref-id2209"></a> <a id="ref-id2210"></a> <a id="ref-id2211"></a>。TLA QQs TLC 是模型检查器的一个例子。这些验证者描述了一个使用有限状态模型的系统，以及一个时间逻辑中表达的一个或多个属性，如线性时间逻辑（LTL）或计算树逻辑（CTL）。

<!-- English original
The greatest strength of model checking lies in its <a id="ref-id2212"></a>automation: once the model and properties are defined, the verification process is typically a “push-button” affair. The primary output when a property fails is a counterexample, a specific execution trace that demonstrates the problem with the model, which is invaluable for debugging. Model-checking’s greatest weakness is the state space explosion problem—the number of states in a model typically grows exponentially with the number of variables and concurrent components, which can quickly overwhelm the available resources of the checker. This weakness fundamentally limits model checking to “small” models of the system under test, but it is typically enough to validate core or important algorithmic aspects of how the systems run.
-->

模型检查的最大优势在于其<a id="ref-id2212"></a>自动化：一旦模型和属性被定义，核查过程一般是"按键"事件。当一个属性失败时，主输出是一个反例，一个具体的执行追踪，可以显示模型的问题，这对调试是十分宝贵的。模型检查的最大弱点是状态空间爆炸问题——模型中的状态数量通常随变量和并行组件的数量成指数增长，这可以很快地压倒检查器的现有资源。这一弱点从根本上限制了模型检查到正在测试的系统“小”模型，但通常足以验证系统运行的核心或重要的算法方面。

<!-- English original
<a id="sec-49"></a>
-->

<a id="sec-49"></a>

<!-- English original
#### Theorem proving
-->

#### 定理证明

<!-- English original
Theorem <a id="ref-ver_tp"></a><a id="ref-tpv"></a>proving, in contrast, is a deductive and typically interactive process. It involves representing the system and its properties using a highly expressive formal logic, such as higher-order logic (HOL) or the Calculus of Inductive Constructions (CIC). You then guide the theorem prover to construct a formal, mathematical proof that the system’s specification implies the desired properties. Because it relies on mathematical proof techniques such as induction, theorem proving is not limited by the size of the state space and can be used to verify systems with infinite states (e.g., systems with unbounded data structures or parameters). The logic used is also far more expressive, capable of representing complex mathematical concepts. The trade-off is a significant loss of automation. Constructing proofs requires substantial human effort and deep expertise in logic and the specific theorem prover being used, although AI assistance has the potential to make this process considerably less labor-intensive.
-->

<a id="ref-ver_tp"></a> <a id="ref-tpv"></a> 相对地，证明是一个推理和典型的交互过程。它涉及使用高度表达式的形式逻辑来代表系统及其属性，如更高阶逻辑（HOL）或导引构造的计算（CIC）。然后引导定理验证员构建一个正式的数学证明，证明系统规格意味着所期望的属性。由于它依赖于诱导等数学证明技术，定理证明不受状态空间大小的限制，可以用来验证无穷状态的系统（例如，具有无约束数据结构或参数的系统）。所使用的逻辑也更加具有表达性，能够代表复杂的数学概念。权衡是自动化的重大损失。构建证明需要大量人力努力和在逻辑和具体定理证明方面的深入专业知识，尽管 AI 援助有可能使这一过程大大降低劳动密集型。

<!-- English original
Here’s an example specification that shows how the native mutex we looked at earlier can be checked using the theorem-proving system [Rocq](https://oreil.ly/-a9o3):
-->

说明如何使用定理验证系统来检查我们先前所看到的本地的变种[罗克](https://oreil.ly/-a9o3)：

<!-- English original
```coq
(* ========================= *)
(* 1. Processes and States   *)
(* ========================= *)

Inductive Proc : Type :=
| P0
| P1.

Definition other (p : Proc) : Proc :=
  match p with
  | P0 => P1
  | P1 => P0
  end.

Inductive PC : Type :=
| Idle
| Want
| CS.

Record State : Type := {
  processState : Proc -> PC;
  flag : Proc -> bool
}.

(* ========================= *)
(* 2. Initial State          *)
(* ========================= *)

Definition init : State :=
  {|
    processState := fun _ => Idle;
    flag := fun _ => false
  |}.

(* ========================= *)
(* 3. Functional Update      *)
(* ========================= *)

Definition update_proc
  {A : Type}
  (f : Proc -> A)
  (p : Proc)
  (v : A)
  : Proc -> A :=
  fun q =>
    match q, p with
    | P0, P0 => v
    | P1, P1 => v
    | _, _ => f q
    end.

(* ========================= *)
(* 4. Actions / Transitions  *)
(* ========================= *)

Definition Check (i : Proc) (s s' : State) : Prop :=
  processState s i = Idle /\
  flag s (other i) = false /\
  processState s' =
    update_proc (processState s) i Want /\
  flag s' = flag s.

Definition SetFlag (i : Proc) (s s' : State) : Prop :=
  processState s i = Want /\
  flag s' =
    update_proc (flag s) i true /\
  processState s' =
    update_proc (processState s) i CS.

Definition Exit (i : Proc) (s s' : State) : Prop :=
  processState s i = CS /\
  flag s' =
    update_proc (flag s) i false /\
  processState s' =
    update_proc (processState s) i Idle.

(* ========================= *)
(* 5. Next-State Relation    *)
(* ========================= *)

Definition Next (s s' : State) : Prop :=
  (exists i, Check i s s') \/
  (exists i, SetFlag i s s') \/
  (exists i, Exit i s s').

(* ========================= *)
(* 6. Mutual Exclusion       *)
(* ========================= *)

Definition MutualExclusion (s : State) : Prop :=
  ~ (
    processState s P0 = CS /\
    processState s P1 = CS
  ).

Definition bad_state : State :=
  {|
    processState :=
      fun p =>
        match p with
        | P0 => CS
        | P1 => CS
        end;

    flag := fun _ => true
  |}.

(* ========================= *)
(* 7. Example Theorem        *)
(* ========================= *)

Theorem bad_state_violates :
  ~ MutualExclusion bad_state.
Proof.
  unfold MutualExclusion.
  simpl.
  intro H.
  apply H.
  split; reflexivity.
Qed.

Print bad_state.
Check bad_state_violates
```
-->

```coq
(* ========================= *)
(* 1. Processes and States   *)
(* ========================= *)

Inductive Proc : Type :=
| P0
| P1.

Definition other (p : Proc) : Proc :=
  match p with
  | P0 => P1
  | P1 => P0
  end.

Inductive PC : Type :=
| Idle
| Want
| CS.

Record State : Type := {
  processState : Proc -> PC;
  flag : Proc -> bool
}.

(* ========================= *)
(* 2. Initial State          *)
(* ========================= *)

Definition init : State :=
  {|
    processState := fun _ => Idle;
    flag := fun _ => false
  |}.

(* ========================= *)
(* 3. Functional Update      *)
(* ========================= *)

Definition update_proc
  {A : Type}
  (f : Proc -> A)
  (p : Proc)
  (v : A)
  : Proc -> A :=
  fun q =>
    match q, p with
    | P0, P0 => v
    | P1, P1 => v
    | _, _ => f q
    end.

(* ========================= *)
(* 4. Actions / Transitions  *)
(* ========================= *)

Definition Check (i : Proc) (s s' : State) : Prop :=
  processState s i = Idle /\
  flag s (other i) = false /\
  processState s' =
    update_proc (processState s) i Want /\
  flag s' = flag s.

Definition SetFlag (i : Proc) (s s' : State) : Prop :=
  processState s i = Want /\
  flag s' =
    update_proc (flag s) i true /\
  processState s' =
    update_proc (processState s) i CS.

Definition Exit (i : Proc) (s s' : State) : Prop :=
  processState s i = CS /\
  flag s' =
    update_proc (flag s) i false /\
  processState s' =
    update_proc (processState s) i Idle.

(* ========================= *)
(* 5. Next-State Relation    *)
(* ========================= *)

Definition Next (s s' : State) : Prop :=
  (exists i, Check i s s') \/
  (exists i, SetFlag i s s') \/
  (exists i, Exit i s s').

(* ========================= *)
(* 6. Mutual Exclusion       *)
(* ========================= *)

Definition MutualExclusion (s : State) : Prop :=
  ~ (
    processState s P0 = CS /\
    processState s P1 = CS
  ).

Definition bad_state : State :=
  {|
    processState :=
      fun p =>
        match p with
        | P0 => CS
        | P1 => CS
        end;

    flag := fun _ => true
  |}.

(* ========================= *)
(* 7. Example Theorem        *)
(* ========================= *)

Theorem bad_state_violates :
  ~ MutualExclusion bad_state.
Proof.
  unfold MutualExclusion.
  simpl.
  intro H.
  apply H.
  split; reflexivity.
Qed.

Print bad_state.
Check bad_state_violates
```

<!-- English original
The properties to be verified are stated as theorems, and you write the proof, while Rocq checks each step. As a result, you don’t see the output that you see with TLC, where you have given the system some description of how it works and are effectively exploring the possibilities of the moves allowed by the state machine and seeing if the invariants are violated. Instead, you are constructing a proof that the state machine is operating according to expectations, and if you can’t prove it, Rocq complains. What follows is the output of the Rocq theorem checker on the previous example:
-->

所要核实的属性被写成定理，你写出证据，而 Rocq 检查每个步骤。由此，你看不到你所看到的输出 TLC，你给系统描述了它是如何工作的，并正在有效探索国家机器允许的动作的可能性，以及是否侵犯不变量。而不是在制造一个证明，证明国家机器按照预期运行，下面是 Rocq 定理检查器在前一个例子上的输出：

<!-- English original
```text
% rocq compile ./badmutex.v
bad_state =
{|
  processState := fun p : Proc => match p with
                                  | P0 | _ => CS
                                  end;
  flag := fun _ : Proc => true
|}
     : State
bad_state_violates
     : ~ MutualExclusion bad_state
%
```
-->

```text
% rocq compile ./badmutex.v
bad_state =
{|
  processState := fun p : Proc => match p with
                                  | P0 | _ => CS
                                  end;
  flag := fun _ : Proc => true
|}
     : State
bad_state_violates
     : ~ MutualExclusion bad_state
%
```

<!-- English original
As you can see, it tells us that the `MutualExclusion` proof is violated by `bad_state`. This is a much more complicated piece of work, but <a id="ref-id2213"></a><a id="ref-id2214"></a>it is correspondingly more powerful.
-->

可见，它告诉我们`MutualExclusion`证据被`bad_state`违反。这部作品的制作难度要大得多，但<a id="ref-id2213"></a><a id="ref-id2214"></a>它相应的更强大。

<!-- English original
<a id="sec-50"></a>
-->

<a id="sec-50"></a>

<!-- English original
### Comparing the Two Approaches
-->

### 两种方法的比较

<!-- English original
[Table 14-5](#ref-ch14_table_06) provides <a id="ref-id2215"></a><a id="ref-id2216"></a><a id="ref-id2217"></a>a concise comparison of these two paradigms.
-->

[表 14-5](#ref-ch14_table_06)提供了<a id="ref-id2215"></a> <a id="ref-id2216"></a> <a id="ref-id2217"></a> 对这两个范式的简明比较。

<!-- English original
<a id="ref-ch14_table_06"></a>
-->

<a id="ref-ch14_table_06"></a>

<!-- English original
**Table 14-5. Model checking versus theorem proving**

| **Characteristic** | **Model checking** | **Theorem proving** |
| --- | --- | --- |
| Degree of automation | Fully automatic | Interactive, user-guided |
| State space handling | Finite state; suffers from state space explosion | Infinite state; uses mathematical induction |
| Expressiveness of properties | Propositional temporal logics (e.g., LTL, CTL) | Higher-order logic, dependent type theory |
| User expertise required | Lower; accessible to engineers | Higher |
| Primary result of property violation | Concrete counterexample (for debugging) | Failed proof attempt (can be ambiguous) |
| Primary result of success | Confirmation that property holds for the model | Reusable mathematical proof of correctness |
-->

**表 14-5. 模型核对与定理的证明**

| **特征** | **模型检查** | **定理证明** |
| --- | --- | --- |
| 自动化程度 | 全自动 | 交互式、用户指导 |
| 国家空间处理 | 有限状态；遭受国家空间爆炸 | 无限状态； 使用数学诱导 |
| 属性的表达性 | 提议时间逻辑（如 LTL，CTL）。 | 更高顺序逻辑，依附类型理论 |
| 需要用户专门知识 | 更低； 工程师可访问 | 高点 |
| 财产侵犯的主要后果 | 混凝土反比对（ 用于调试） | 尝试验证失败（ 可模糊） |
| 成功的主要结果 | 确认该模型的财产持有 | 可重复使用的数学正确性证明 |

<!-- English original
While the theoretical distinction between model checking and theorem proving is clear, the practical reality is that modern verification tools are increasingly hybrid systems that blur these lines. This convergence is driven by the complementary nature of the two approaches: the weaknesses of one are the strengths of the other, resulting in a powerful synergy where the automation of model checking is combined with the expressive power of theorem proving. For example, modern interactive theorem provers like [Isabelle](https://isabelle.in.tum.de) and [PVS](https://pvs.csl.sri.com) incorporate powerful automated reasoning tools called decision procedures and tactics. Conversely, traditional model checkers like TLA+ incorporate some form of theorem proving, like [TLAPS](https://oreil.ly/sH2YJ).
-->

虽然模型检查和定理证明之间的理论区分是明确的，但实际是现代核查工具越来越是混合系统，模糊了这些线条。这种趋同是由两种方法的互补性所驱动的：一种方法的弱点是另一种方法的优点，从而产生了强大的协同效应，即模型检查自动化与定理证明的表达力相结合。例如，现代交互定理证明器如[伊莎贝尔](https://isabelle.in.tum.de)和[PVS](https://pvs.csl.sri.com)包含强大的自动化推理工具，称为决策程序和战术。反之，传统的模型检查器如 TLA+包含某种形式的定理证明，如[TLAPS](https://oreil.ly/sH2YJ)。

<!-- English original
<a id="sec-51"></a>
-->

<a id="sec-51"></a>

<!-- English original
#### Formal methods for testing
-->

#### 用于测试的形式化方法

<!-- English original
A formal specification provides an objective and machine-readable description of a system’s required behavior. This description resolves the [oracle problem](https://oreil.ly/_2SYd) in testing, <a id="ref-id2218"></a><a id="ref-id2219"></a>where it can be difficult to determine if the output of a test is correct or not. With a formal model, the expected outcome for any given input can be precisely determined.
-->

正式的规格可以客观和机器可读地描述一个系统所要求的行为。这种描述解决了测试中的[甲骨文问题](https://oreil.ly/_2SYd)，<a id="ref-id2218"></a><a id="ref-id2219"></a>，其中可能难以确定测试输出是否正确。有了正式模式，就可以准确地确定任何投入的预期成果。

<!-- English original
This synergy has given rise to the field of <a id="ref-id2220"></a><a id="ref-id2221"></a>model-based testing (MBT). In MBT, test cases are not written manually but are algorithmically generated from a formal model of the system.<sup><a id="ref-id2222-marker"></a>[14](#ref-id2222)</sup> As a result, you can automatically create large test suites that systematically cover various aspects of the system’s behavior, based on criteria such as state coverage, transition coverage, or data flow coverage. This automated generation [can significantly improve testing efficiency and coverage](https://oreil.ly/7KnYi) compared to manual test design.
-->

这种协同效应产生了<a id="ref-id2220"></a><a id="ref-id2221"></a>模型测试（MBT）的领域。MBT，测试案例不是手工写作，而是从系统的正式模型中算法生成的。 <sup><a id="ref-id2222-marker"></a>[14](#ref-id2222)</sup> 因此，你可以根据状态覆盖，过渡覆盖，或数据流覆盖等标准，自动创建大型测试套件，系统覆盖系统行为的各个方面。这个自动化的生成[能够大大提高测试效率和覆盖面](https://oreil.ly/7KnYi)与手动测试设计相比。

<!-- English original
<a id="sec-52"></a>
-->

<a id="sec-52"></a>

<!-- English original
### Use of Formal Methods at Google
-->

### Google 对形式化方法的应用

<!-- English original
While the traditional <a id="ref-tst_fmthd_google"></a><a id="ref-ftmthds_google"></a>academic application of formal methods is often characterized by an all-or-nothing approach suitable only for safety-critical domains such as avionics, we use a more pragmatic and highly scalable approach to formal verification. This approach does not seek to prove properties about the entirety of Google’s infrastructure, products, and services, since doing so is computationally and practically infeasible. Rather, we apply formal methods to specific subcomponents. In this way, though the full purity of the formal methods approach is somewhat diluted, we obtain a much stronger guarantee of behavior than testing of any other kind, including testing in production, can provide.
-->

虽然传统的<a id="ref-tst_fmthd_google"></a> <a id="ref-ftmthds_google"></a> 形式化方法的学术应用往往具有一种仅适合航空等安全关键领域或无所适从的方法的特点，但我们在正式核查方面采用了一种更加务实和高度可扩展的方法。这种方法并不试图证明 Google 全部基础设施、产品和服务的属性，因为这样做是计算不可行的。相反，我们对具体的子组成部分采用形式化方法。这样，虽然形式化方法方法的完全纯度被一些淡化，但我们的行为保证比其他任何种类的测试，包括生产中的测试，都强得多。

<!-- English original
In this section, we describe some examples of how we have leveraged formal methods.
-->

在本节中，我们描述了我们如何利用形式化方法的一些例子。

<!-- English original
<a id="sec-53"></a>
-->

<a id="sec-53"></a>

<!-- English original
#### Verifying behavior of network switches using P4-BAR
-->

#### 使用 P4-BAR 验证网络交换机行为

<!-- English original
Google uses [P4](https://oreil.ly/Sy8zf), a domain-specific<a id="ref-id2223"></a><a id="ref-id2224"></a> networking language, as a way to automatically verify the behavior of software-defined networking (SDN) switches. This machine-readable specification language is part of the P4-Based Automated Reasoning (P4-BAR) framework.<sup><a id="ref-id2225-marker"></a>[15](#ref-id2225)</sup> Using P4-BAR allows us to meet the challenge of balancing feature velocity and reliability in network switches.
-->

Google 使用[P4](https://oreil.ly/Sy8zf)，一种域名特异性<a id="ref-id2223"></a> <a id="ref-id2224"></a> 网络语言，作为自动验证软件定义的网络（SDN）交换机行为的一种方法。这种机器可读的规格语言是 P4-基于自动化理性（P4-BAR）框架的一部分。 <sup><a id="ref-id2225-marker"></a>[15](#ref-id2225)</sup> 使用 P4-BAR 使我们得以应对在网络开关中平衡特性速度和可靠性的挑战。

<!-- English original
The process underlying P4-BAR involves three key steps:
-->

P4-BAR 基本过程涉及三个关键步骤：

<!-- English original
**Modeling**
-->

**建模**

<!-- English original
Use of P4 as a specification language to model the desired switch forwarding API and its intended behavior
-->

使用 P4 作为规格语言，用于模拟期望的开关转发 API 及其预期行为

<!-- English original
**Model-based test input generation**
-->

**基于模型的测试输入生成**

<!-- English original
Use of symbolic execution and fuzzing of a P4 program to automatically generate a comprehensive set of test inputs for the switches
-->

使用符号执行和模糊一个 P4 程序，自动生成一套全面的开关测试输入

<!-- English original
**Differential testing against a simulation**
-->

**对照模拟进行差别测试**

<!-- English original
Running generated test inputs on an actual switch and comparing the switch’s output against a simulation of the P4 program
-->

在实际开关上运行生成的测试输入，并将开关的输出与模拟程序比对 P4

<!-- English original
Treating the P4 program as the specification makes P4-BAR very effective at finding bugs and ensuring the switch behaves as expected. Since 2020, we have found over 300 unique forwarding bugs as a result, thereby helping to improve both reliability and feature velocity.
-->

将 P4 程序视为规格，使得 P4-BAR 在发现 bug 并确保开关行为上非常有效。自 2020 年以来，我们由此发现了 300 多个独特的转发错误，从而帮助提高了可靠性和特性速度。

<!-- English original
<a id="sec-54"></a>
-->

<a id="sec-54"></a>

<!-- English original
#### Formal verification in hardware design
-->

#### 硬件设计中的形式化验证

<!-- English original
Google uses formal <a id="ref-id2226"></a>analysis techniques in the design of its custom hardware, such as Tensor Processing Units (TPUs). By applying formal verification methods early in the design cycle, engineering teams can ensure that hardware implementations comply with their architectural and microarchitectural specifications. This proactive approach helps identify critical issues like protocol violations, deadlocks, and other corner-case functional violations before they reach the physical implementation stage, ensuring a high degree of reliability and performance in Google’s infrastructure.
-->

Google 在设计其定制硬件时使用形式<a id="ref-id2226"></a>分析技术，如 Tensor 处理单元（TPUs）。通过在设计周期早期应用正式的核查方法，工程组可以确保硬件的实现符合其建筑和微结构规格。此举有助于在违反协议、僵局和其他角落式功能性违法行为到达实际执行阶段之前，查明关键问题，确保 Google 基础设施的高度可靠性和性能。

<!-- English original
<a id="sec-55"></a>
-->

<a id="sec-55"></a>

<!-- English original
#### Fiat Cryptography and BoringSSL
-->

#### Fiat Cryptography 与 BoringSSL

<!-- English original
[BoringSSL](https://oreil.ly/Ifaq8), an open source fork of OpenSSL that Google <a id="ref-id2227"></a><a id="ref-id2228"></a><a id="ref-id2229"></a>created to meet its internal needs, secures the majority of connections in the Google Chrome browser and on Android. BoringSSL includes cryptographic code that has been formally verified, meaning that it has been mathematically proven to be free of implementation vulnerabilities. This code was developed using [Fiat Cryptography](https://oreil.ly/UaH4K), a system developed by MIT researchers that automates the generation of highly optimized and secure cryptographic code, which is traditionally written by hand. The manual approach is not only labor-intensive but also prone to introducing subtle bugs and performance issues, especially when adapting code for different hardware architectures. Fiat Cryptography addresses this by creating a system that can automatically produce code for complex algorithms, such as those used in elliptical curve cryptography (ECC), that matches the performance of the best handwritten code.
-->

[无聊的 SSL](https://oreil.ly/Ifaq8)，OpenSSL 的一个开源叉，Google <a id="ref-id2227"></a> <a id="ref-id2228"></a> <a id="ref-id2229"></a> 为满足内部需要而创建，在 GoogleChrome 浏览器和 Android 上保证了大多数连接。BoringSSL 包括已正式核实的密码编码，即已数学上证明它不存在执行弱点。这个代码是使用[菲亚特密码学](https://oreil.ly/UaH4K)开发的，这个系统是由 MIT 研究者开发的，可以自动生成高度优化和安全的密码码，传统上是手工写成的。人工操作方法不仅劳动密集型，而且容易引入微妙的 bug 和性能问题，特别是在为不同的硬件架构修改代码时。菲亚特密码学通过创建一个能够自动生成复杂算法代码的系统来解决这一点，例如椭圆曲线密码学（ECC）中使用的密码，它与最佳手写代码的性能相符。

<!-- English original
Fiat Cryptography’s use of formal methods guarantees the correctness of the code it generates. The system (one of several based on formal methods to produce secure cryptographic code) doesn’t just write code; it simultaneously proves that the code is mathematically correct, effectively eliminating a major source of security vulnerabilities.
-->

Fiat Cryptography 使用形式化方法，保证了它生成的代码的正确性。系统（基于形式化方法生成安全密码码的系统之一）并不只是写代码；它同时证明代码在数学上是正确的，有效地消除了安全漏洞的一个主要来源。

<!-- English original
This approach represents a significant advancement in building secure systems. By automating not only the construction of the code but also the proof of its correctness, researchers have taken a process that previously existed only in the minds of a few experts and made it systematic and verifiable. The adoption of this verified cryptography in major software projects like BoringSSL signals a broader industry shift toward using formally verified software for critical infrastructure, reducing the risks posed by insecure code and making the web safer for everyone.
-->

这种做法是建立安全系统方面的一个重大进展。通过不仅使规范的构建自动化，而且证明它的正确性，研究人员采取了以前只存在于少数专家脑海里的过程，使它成为系统化和可核查的。在 BoringSSL 等主要软件项目中采用这种经过核实的密码法，标志着更广泛的行业转变，即采用经过正式核实的软件来建设关键基础设施，减少不安全的密码所构成的风险，并使网络对所有人更加安全。

<!-- English original
<a id="sec-56"></a>
-->

<a id="sec-56"></a>

<!-- English original
#### Analysis of C++ code via Tricorder, Clang-Tidy, and Clang Static Analyzer
-->

#### 通过 Tricorder、Clang-Tidy 和 Clang 静态分析器分析 C++ 代码

<!-- English original
[Tricorder](https://oreil.ly/-OnAf) is an internal static <a id="ref-id2230"></a><a id="ref-id2231"></a>analysis platform that automatically runs a wide array of analyzers on code within Google’s source code repository. It integrates with the developer workflow, most notably by displaying findings directly during code reviews, as well as in the integrated development environment (IDE) and our code search tool. The primary goal of Tricorder is to improve code quality by catching potential bugs, style issues, and deviations from best practices early in the development cycle. It executes hundreds of different analyzers, ranging from simple linters to more in-depth code analysis tools, and can be configured per project.
-->

[三进制](https://oreil.ly/-OnAf)是一个内部静态 <a id="ref-id2230"></a><a id="ref-id2231"></a> 分析平台，在 Google 的源代码寄存器内自动运行大量分析器。它与开发者的工作流程融合，最显著的是在代码审查期间直接显示发现，以及集成开发环境（IDE）和我们的代码搜索工具。Tricorder 的首要目标是通过捕捉潜在的 bug，风格问题，以及偏离开发周期早期的最佳做法来提高代码质量。它执行数百种不同的分析器，从简单的 linters 到更深入的代码分析工具，每个项目都可以配置。

<!-- English original
[Clang-Tidy](https://oreil.ly/ym_c3) is an <a id="ref-id2232"></a><a id="ref-id2233"></a>open source, Clang-based C++ “linter” tool designed to diagnose and fix typical programming errors. It covers style violations, interface misuse, and bugs detectable through static analysis. Clang-Tidy works by analyzing the abstract syntax tree (AST), allowing its checks to be much more precise than those of regex-based linters. Its findings, including suggested fixes, are displayed during the code review stage through the Tricorder pipeline. Projects can customize the set of Clang-Tidy checks run on their codebase.
-->

[姜蒂迪姜蒂迪陈蒂迪](https://oreil.ly/ym_c3)是一个<a id="ref-id2232"></a> <a id="ref-id2233"></a>开源，Clang-based C++"linter"工具，旨在诊断和修复典型编程错误。它涵盖了风格违规，界面滥用，以及通过静态分析可探测到的 bug。Clang-Tidy 通过分析抽象语法树（AST）来工作，使其检查比基于 regex 的 linters 的检查要精确得多。其调查结果，包括建议的修补方法，在代码审查阶段通过 Tricorder 管道展示。工程可以自定义在他们的代码库运行的 Clang-Tidy 检查的套件。

<!-- English original
The [Clang Static Analyzer](https://clang-analyzer.llvm.org) is a tool integrated with the Clang <a id="ref-id2234"></a><a id="ref-id2235"></a>project that performs more in-depth, path-sensitive analysis to find deeper bugs in C++ code. Unlike typical linters or many Clang-Tidy checks that focus on local patterns, the Clang Static Analyzer explores program execution paths to identify issues such as null pointer dereferences, use-after-free errors, and other logical errors. Its results are also often presented as Clang-Tidy warnings and thus surface within Tricorder. The tool employs formal methods to achieve this deeper analysis. Specifically, it uses symbolic execution to explore program paths, treating input values as symbols rather than concrete values. This allows it to reason about many possible inputs at once. It also uses abstract interpretation, a theory of sound approximation of program semantics, to model the state of the program and check for invariants or violations. By simulating execution paths and tracking constraints on symbolic values, the analyzer can uncover bugs that are not apparent from just looking at the code structure locally.
-->

[Clang 静态分析器](https://clang-analyzer.llvm.org)是 Clang <a id="ref-id2234"></a> <a id="ref-id2235"></a> 项目整合的一个工具，它进行更深入，路径敏感的分析，以发现 C++代码中的更深层的 bug。与典型的 linters 或许多关注本地图案的 Clang-Tidy 检查不同，Clang 静态分析器探索程序执行路径，以识别诸如无指针调试，免用错误，以及其他逻辑错误等问题。其结果也常被作为 Clang-Tidy 警告提出，从而在 Tricorder 内表面。该工具采用形式化方法进行这种更深入的分析。具体来说，它使用符号执行来探索程序路径，将输入值作为符号而不是具体值。这使它能够同时对许多可能的投入进行推理。它还使用抽象解释，一种音近程序语义的理论，来模拟程序状态，并检查不变量或违反。通过模拟执行路径和跟踪对符号值的限制，分析器可以从局部仅仅查看代码结构中发现不明显的 bug。

<!-- English original
<a id="sec-57"></a>
-->

<a id="sec-57"></a>

<!-- English original
### Agentic Testing
-->

### 智能体测试

<!-- English original
We should <a id="ref-tstg_agntc"></a><a id="ref-agnttstng"></a><a id="ref-aignt_agntst"></a>briefly mention the emerging field of agentic software development and what role testing could play. Because the details are likely to change, we’ll keep this coverage brief. Agentic software development involves using AI agents (at the time of writing, typically LLMs) to write software. There is a wide spectrum of ways this can be done, from personally validating each agent-generated change in an interactive loop to orchestrating a fleet of agents given only the loosest definition of a business goal, with the agents themselves coordinating the research needed to determine the goal and its corresponding implementation.
-->

我们应该<a id="ref-tstg_agntc"></a><a id="ref-agnttstng"></a><a id="ref-aignt_agntst"></a>简要提及智能体辅助的软件开发的新兴领域以及测试可以起到什么作用。将报导内容简短，智能体辅助的软件开发涉及使用 AI 智能体（在写作时，一般为大语言模型）来写软件。这样做的方法多种多样，从个人验证每个智能体产生的互动循环变化，到召集一批智能体，只给商业目标下最宽松的定义，智能体自己协调确定目标及其相应执行所需的研究。

<!-- English original
Given how quickly things are changing, it is hard to write recommendations that are likely to remain relevant beyond the day they are written, never mind over the medium or long term. But many of the problems that agentic development is currently wrestling with are precisely what testing is designed to address: establishing acceptable and unacceptable boundaries of behavior and providing clear signals when things go wrong. As a result, we think testing will continue to be an extremely useful way to manage risk, compare world models, and prevent problems in agentic software development, as well as safely extend brownfield codebases.
-->

鉴于情况变化的迅速，很难写出在写作之日后仍然具有相关性的建议，从中长期来看，也不要介意。但目前智能体辅助的软件开发中遇到的许多问题恰恰是测试所要解决的：建立可接受的和不可接受的行为界限并在发生错误时提供清晰的信号。因此，我们认为测试将继续是管理风险，比较世界模型，防止智能体辅助的软件开发中出现问题，以及安全延伸棕田密码库的极有用方式。

<!-- English original
One key aspect of testing in the world of <a id="ref-id2236"></a>models is the use of *evals*, short for *evaluations*. A very rough analogy to the classical world of deterministic software would be that evals are like a wide array of unit and integration tests. A key difference, however, is that unit tests are small and are designed to test extremely narrow pieces of functionality. Evals are usually much larger, and not all of them have objectively correct answers that can be checked automatically via software. In fact, some evals *require* human oversight. However, the basic idea is generally the same: successful evals gate further progress. (There is an important exception for the kind of evals that require users to interact directly with the software, à la testing-in-production, where the question of “does it work?” is settled by the user response.)
-->

<a id="ref-id2236"></a>模型世界测试的一个关键方面是使用*evals 电子计算器*，简写为*评价*。与古典世界的决定性软件相比，一个非常粗略的类比是，evals 就像一系列广泛的单位和集成测试。然而，一个关键区别是单元测试很小，旨在测试极其狭窄的功能片段。Evals 通常要大得多，并非所有的 Evals 都有客观正确的答案，可以通过软件自动检查。事实上，一些 evals *需要的软件* 人类监督。然而，基本的想法一般是相同的：成功的 evals gate 取得进一步进展。（要求用户与软件直接互动的 evals，à la testing-in-production，用户的反应解决了“它是否起作用？” 的问题，这是一个重要的例外。）

<!-- English original
Our instinct as SREs, particularly in a universe of potentially uncontrolled software development, is to practice a tiered testing approach that looks something like this:

- Level 1: Classic software authoring
- Level 2: Agents generating code, data, content, etc.
- Level 3: Agentic tool use
-->

我们的本能 SRE，特别是在一个潜在的无控制软件开发的宇宙中，是实践一种分层测试方法，这种方法看起来是这样的：

- 第 1 级：经典软件的编写
- 二级：智能体生成代码，数据，内容等。
- 第 3 级：使用智能体工具

<!-- English original
We’ll briefly walk through each of the levels here, along with test types and guidelines. Given the relatively immature state of the field, there is a lot of detail in these descriptions that may not apply to you, or for which reusable solutions are not yet available—this implies a lot of special-case software, not necessarily a great contributor to reliability. However, testing may help to provide some boundaries on risk in this case.
-->

并附上测试类型及指南。鉴于这个领域相对不成熟，这些描述中有许多细节可能不适用于你，或者还没有可重复使用的解决办法——这意味着很多特殊案例软件，并不一定是可靠性的一大贡献。然而，测试可能有助于为本案的风险提供一些界限。

<!-- English original
<a id="sec-58"></a>
-->

<a id="sec-58"></a>

<!-- English original
#### “Classic” software authoring (level 1)
-->

#### 传统软件编写方式（第 1 级）

<!-- English original
Level 1 of agentic testing <a id="ref-tstg_agntc_sftath"></a><a id="ref-agnttstng_sftath"></a>is standard testing, but from the perspective of ensuring that software and configuration are as safe as is practical. For agentic software, it’s particularly useful to have some kind of formal verification of the core algorithm, control loop, and so on; this ensures that if the agent changes the software in a way that breaks the core algorithm, it is immediately noticed and reverted (the proof or other verification method will fail, providing a clear signal that both agents and testing software can react to easily). As a result, whatever the core loop is should not be brittle against the semi-random mutations that extended agentic development is likely to produce.
-->

智能体测试的一级<a id="ref-tstg_agntc_sftath"></a><a id="ref-agnttstng_sftath"></a>是标准测试，但从确保软件和配置安全与实际一样的角度来看。对于智能体软件，对核心算法，控制循环等进行某种正式的验证特别有用；这保证了如果智能体以打破核心算法的方式改变软件，它立即被注意并被退回（证明或其他验证方法将失败，提供一种明确信号，使智能体和测试软件都能轻易反应）。因此，无论核心循环是什么，都不应该对扩展的智能体发展可能产生的半随机突变产生不适。

<!-- English original
Testing at this level might involve:
-->

这方面的测试可能涉及：

<!-- English original
**Software**
-->

**软件**

<!-- English original
Type checking, unit testing, fuzzing, integration testing, etc.
-->

类型检查，单位检验，模糊，集成检验等。

<!-- English original
**Configuration**
-->

**配置**

<!-- English original
Schema testing, syntactic validation, etc.
-->

施马测试，综合验证等。

<!-- English original
**Data**
-->

**数据**

<!-- English original
Schema testing, provenance tracing, etc.
-->

施氏检验，出处追踪等。

<!-- English original
**Formal methods**
-->

**形式化方法**

<!-- English original
E.g., TLA+, model checking, theorem proving, and static analysis
-->

例如，TLA+，模型检查，定理证明，以及静态分析

<!-- English original
More effort will probably be spent on<a id="ref-id2237"></a><a id="ref-id2238"></a> data considerations in this context than in non-ML systems.
-->

与非 ML 系统相比，在这方面，可能要花更多的精力来考虑数据<a id="ref-id2237"></a><a id="ref-id2238"></a>。

<!-- English original
<a id="sec-59"></a>
-->

<a id="sec-59"></a>

<!-- English original
#### Agents generating code, data, content, etc. (level 2)
-->

#### 智能体生成代码、数据和内容等（第 2 级）

<!-- English original
This is the first step in <a id="ref-tstg_agntc_cdgen"></a><a id="ref-agnttstng_cdgen"></a>introducing agents as code generators. At this stage, prompts and models emerge as separate artifacts.
-->

这是第一步<a id="ref-tstg_agntc_cdgen"></a><a id="ref-agnttstng_cdgen"></a>引入智能体作为代码生成器。在现阶段，导体和模型作为单独的文物出现。

<!-- English original
It’s (still) possible to perform deterministic testing of model output by keeping the temperature, prompts, source data, and so on stable, and testing the resulting output. Most other testing is probabilistic—for example, content testing against rubrics (did it mention all the things that should be mentioned, and none of the things that shouldn’t?), profanity or extreme emotion detection, PII detection, and so on.
-->

可以通过保持温度、提示、源数据等稳定，以及测试结果，来对模型输出进行决定性的测试。多数其他测试都是概率测试，例如内容测试针对主题（是否提到应该提及的所有事物，以及不应该提及的任何事物？），亵渎或极端情感检测，PII 检测等等。

<!-- English original
Sometimes we use LLMs to evaluate the output of other LLMs. In that case, we should use multiple LLMs to reduce the risk of inappropriate agreement—that is, situations where the agents end up agreeing with each other for reasons other than it being correct to do so. We also need to continually check the quality of what’s been produced, especially in production, since much of this applies to pre-production.
-->

有时我们用大语言模型来评价其他大语言模型的输出。在这种情况下，我们应该使用多种大语言模型来减少不适当的协议的风险——即智能体最终出于非正确原因相互同意的情况。也须不断检查生产品的质量，

<!-- English original
At this stage, now that we have agents doing things, we should start to track the cost incurred, and their latency and reliability. This might superficially seem like a meta-concern, but it is actually critically important, particularly if token consumption from a remote provider is a key part of how your agents operate today.
-->

在现阶段，既然我们有智能体在做事情，我们应该开始追踪所发生的费用，以及他们的延迟和可靠性。这表面上可能看起来是一个元问题，但实际上这是非常重要的，特别是如果从远程供应商的象征性消费是今天你智能体运作的关键部分。

<!-- English original
An emerging danger at this point is drift: reality and the LLM environment, data, prompts, and so on may gradually drift apart. A closely related danger is that different models can have a distinct propensity to respond in particular ways (e.g., sycophancy) that systematically change their output, quite apart from any other randomness in the process.
-->

此时新出现的危险是漂移：现实与大语言模型环境，数据，电符等可能逐渐飘移。一个密切相关的危险是，不同的模型可以有独特的倾向，以特定的方式（如：sycophancy）来响应，这些方式除了在过程中的任何其他随机性之外，还系统地改变其输出。

<!-- English original
As for types and guidelines for level 2 agentic testing, consider the following:
-->

关于二级剂试验的类型和准则，考虑如下：

<!-- English original
**Prompts**
-->

**提示**

<!-- English original
Prompt tracking (version-controlled), length, forbidden or mandatory clauses. Check whether prompt changes cause quality regressions on the golden evaluation set.
-->

迅速跟踪（版本控制）、长度、禁止或强制条款。检查是否迅速更改会在金色评价集中引起质量回归。

<!-- English original
**Models**
-->

**模型**

<!-- English original
Model tracking (version-controlled), version (insofar as this can be assured, if you’re not the model owner), temperature, and seed. Small-scope deterministic testing. Use Cohen’s kappa, a statistical measure of agreement between raters, to keep judges aligned.
-->

模式追踪（版本控制）、版本（只要这可以保证，如果你不是模式所有人的话）、温度和种子。小型定型测试。使用 Cohen 的 kappa 来衡量评分者之间的一致，

<!-- English original
**Observability**
-->

**可观测性**

<!-- English original
Detect model response version versus model request version. Track model versions. Familiarize yourself with [the OpenTelemetry GenAI guidelines](https://oreil.ly/RGlik); make sure that any OpenTelemetry attributes are correct.
-->

检测模型响应版本相对于模型请求版本。轨迹模型版本。熟悉自己[开阔远程图形 GenAI 指南](https://oreil.ly/RGlik)；确保任何开放的遥测属性正确。

<!-- English original
**Security**
-->

**警卫**

<!-- English original
PII leakage, screened via an array of techniques from regular expressions to ML models recognizing common formats—usually, hybrid systems produce the best results.
-->

PII 渗漏，通过一系列技术筛选，从正则表达式到 ML 模型，确认通用格式——通常是混合系统产生最佳效果。

<!-- English original
**Cost, latency, etc.**
-->

**成本，延迟 等。**

<!-- English original
Budget model—daily and/or per-request budgets. Decide whether to fail open or fail closed, and test enforcement. Similarly, a latency budget and associated policy could involve failing over to another (e.g., local) model—testing failover is essential.
-->

预算模式——每日和/或按要求编制预算。决定是否关闭或关闭失败，并测试执行。同样，延迟 预算和相关政策可能涉及失败到另一个模式（例如当地）——测试失败至关重要。

<!-- English original
**Drift**
-->

**漂流**

<!-- English original
Run golden evals frequently to catch both drift and propensity changes (strong model versioning is needed here).
-->

经常运行金质的 evals 来捕捉漂移和倾向性的变化（这里需要强模型的版本）。

<!-- English original
**Quality monitoring**
-->

**质量监控**

<!-- English original
Run against evals but also monitor production. Consider SLIs for success/failure on quality assessments, and even for <a id="ref-id2239"></a><a id="ref-id2240"></a>burn-rate alerts.
-->

运行与 evals，但也监控生产。考虑 SLI 在质量评估上的成功/失败，甚至对于<a id="ref-id2239"></a><a id="ref-id2240"></a>错误预算消耗速率告警。

<!-- English original
<a id="sec-60"></a>
-->

<a id="sec-60"></a>

<!-- English original
#### Agentic tool use (level 3)
-->

#### 智能体使用工具（第 3 级）

<!-- English original
Level 3 represents the<a id="ref-tstg_agntc_agntol"></a><a id="ref-agnttstng_agntol"></a> first level of indirection—agents using tools to do work (and those tools might themselves generate software). As a result, tool use itself needs to be specified, guarded, tracked, and monitored. Just as tools that humans might use should be subjected to testing, fault injection, etc., these tools should be too.
-->

第三级代表<a id="ref-tstg_agntc_agntol"></a><a id="ref-agnttstng_agntol"></a>一级间接——使用工具开展工作的智能体（而这些工具本身可能生成软件）。因此，工具本身需要具体化，有看管，有跟踪，有监控。正如人类可能使用的工具应该经过测试，断层注射等，这些工具也应该是。

<!-- English original
Here, the internal agent state starts to matter more because of its relationship with tool use, so testing whether the agent will make progress (also known as *trajectory*) is relevant, as well as tracking how much it’s costing to do so. It also becomes important to consider how an agent will terminate, testing the circumstances under which it should do so, as well as its ability to supply a graceful incomplete answer.
-->

内部智能体状态之所以开始重要，是因为它与工具使用的关系，因此测试智能体是否会取得进展（又称*轨迹*）是相关的，同时也跟踪它为此付出的代价。还必须考虑智能体如何终止，检验其应终止的情况，以及其提供优雅的不完整答复的能力。

<!-- English original
Security, which is always and everywhere important, takes on a new focus here because tool use makes certain aspects of what’s called the [*lethal trifecta*](https://oreil.ly/xZ4UF)—access to private data, untrusted content, and external communication—potentially much easier.
-->

安全总是重要，它在这里占据了新的重点，因为工具的使用使得所谓的[*致命的三重感染 a*](https://oreil.ly/xZ4UF)的某些方面——获取私人数据、不可信内容和对外通信——可能更容易。

<!-- English original
Testing at this level typically falls into the following categories:
-->

测试通常分为以下几类：

<!-- English original
**Tools**
-->

**工具型**

<!-- English original
Tool specification tracking and tests. Whether tool specification changes cause quality regressions on the golden evaluation set. Detection of naming collisions and tool description overlap, argument testing, fault injection for tools, behavior under overload (e.g., HTTP `429` responses), behavior under malformed tool responses.
-->

工具规格跟踪和测试。工具规格的改变是否在金色评价集中引起质量回归。检测命名碰撞和工具描述重叠，论证测试，工具的错注，超载下的行为（如 HTTP`429` 回复），工具异常错乱下的行为。

<!-- English original
**Trajectory**
-->

**轨迹**

<!-- English original
Trajectory budget. Replaying old scenarios against a static environment while measuring repetition, number of steps taken, and token consumption rates. Graceful degradation at threshold behavior.
-->

轨道预算。对照静态环境重现旧情景，同时衡量重复、采取的步骤数量和象征性消费率。极限行为时的优雅降级

<!-- English original
**Termination**
-->

**终止**

<!-- English original
By analogy with trajectory, setting a policy for agent termination, escalation (if possible) to humans, and graceful degradation.
-->

与轨迹类比，制定终止智能体的政策，（如果可能）使人类升级，以及优雅降级。

<!-- English original
**Security**
-->

**警卫**

<!-- English original
Lethal trifecta concerns. Generate capability set from configuration, compare with trifecta. Enforcement by simplest possible measures (non-AI if possible). Tool invocation policy layer, wrapper checking, prompt injection or adversarial input checking.
-->

致命的三重感染症由配置生成能力设定，与三元化比较。以尽可能简单的措施执行（如有可能，不执行 AI）。工具引用政策层，包装检查，即时注射或对抗性输入检查。

<!-- English original
The core idea here is that each level of testing requires the previous one. Failures at level *N*+1 are, in general, difficult to detect using the approaches of level *N*. For example, excessive sycophancy in a new model is hard to detect with classic unit tests, and a regression in a tool that ends up changing the runtime security of a model’s capabilities is hard to detect with evals. Both are dangerous, regardless of how easy <a id="ref-id2241"></a><a id="ref-id2242"></a><a id="ref-id2243"></a><a id="ref-id2244"></a><a id="ref-id2245"></a>they are to spot.
-->

这里的核心思想是，每个测试级别都需要前一个级别。一级*N*+1 的失败，一般难以使用一级*N*的处理方法来检测。例如，在新模型中过度的节奏很难用经典单元测试来检测，在工具中的一种回归，最终会改变模型能力的运行时安全性，用 evals 来检测。两者都是危险的，无论他们有多容易<a id="ref-id2241"></a><a id="ref-id2242"></a><a id="ref-id2243"></a><a id="ref-id2244"></a><a id="ref-id2245"></a>被发现。

<!-- English original
<a id="sec-61"></a>
-->

<a id="sec-61"></a>

<!-- English original
## Conclusion
-->

## 小结

<!-- English original
Testing is a critical part of building and operating resilient and reliable software systems. In this chapter, we’ve discussed how SREs at Google think about testing, starting with foundational concepts. At scale, testing becomes increasingly complex, requiring a sophisticated, tiered approach. Understanding the trade-offs in terms of investment in safety and velocity involves understanding the ways they are not in tension as well as the ways they are, and judiciously selecting the right approach for the situation, acknowledging that both may change.
-->

测试是建设和操作具有复原力和可靠性的软件系统的关键部分。”在本章中，我们讨论了 SRE 在 Google 如何思考测试，从基础概念开始。规模上，测试越来越复杂，需要一种精密的分层方法。理解在安全和速度投资方面的权衡，需要了解它们不紧张的方式以及它们是如何存在的，并明智地选择正确的办法处理这种情况，同时承认这两种情况都可能改变。

<!-- English original
The advent of generative AI is not going to make testing less important. We are going to see a lot more software in the future, and regardless of what generates the software, it still needs to be tested. In fact, at the time of writing, it seems likely that agent-generated code may need testing in excess of general industry levels. Formal methods can play a useful supporting role here.
-->

基因的出现 AI 不会使测试变得不那么重要。我们将会看到更多的软件将来，无论软件是怎样产生的，它仍然需要测试。事实上，在编写本报告时，智能体生成的代码似乎可能需要测试，超出一般行业水平。形式化方法可以在这方面发挥有益的支持作用。

<!-- English original
Testing in production is an approach that’s growing in importance, and as we ship more code into production for which no human has built a mental model, testing against reality in a controlled fashion has a good shot of becoming our primary testing method. It is, in some ways, the ultimate test. There are still plenty of ways to scale up testing prior to a full production test: simple programs can be fuzzed; errors or latency can be induced between running binaries; faults can be injected into an individual dependency. Having built confidence in the operation of the system as a whole, we can then go on to tackle the much larger scale of simulating the disappearance of a network link, or even an entire datacenter.
-->

生产测试是越来越重要的方法，当我们把更多的密码运入生产中，人类没有为此建立精神模型，以控制的方式进行现实测试，很有可能成为我们的主要测试方法。在某些方面，这是最终的考验。在全面生产测试之前，仍然有很多方法可以扩大测试范围：简单的程序可以模糊；错误或延迟在运行的二进制之间可以诱发；断层可以注入到个人依赖中。在建立了对整个系统运作的信心之后，我们就可以继续处理一个网络链路甚至整个数据中心消失的更大的模拟规模。

<!-- English original
Regardless of the scale you start at, or the scale you end up at, testing is an absolutely fundamental part of the SRE toolkit when it comes to building reliable systems and minimizing the uncertainty incurred by continuous change.
-->

无论你从什么规模开始，或者你最后的尺度，测试都是 SRE 工具包中一个绝对基本的部分，当它涉及到建立可靠的系统，并最大限度地减少持续变化所带来的不确定性时。

<!-- English original
## Notes
-->

## 注释

<!-- English original
<a id="ref-id2096"></a>
<sup>[1](#ref-id2096-marker)</sup> It turns out there’s a surprising amount of nuance around this adage when you go looking; [Forrest Shull et al.’s paper from 2002](https://oreil.ly/KyNRb) suggests 100:1 costs for severe defects encountered in post-deployment, for example, but puts the cost for non-severe defects at around 2:1, whereas a [2017 paper](https://oreil.ly/nn6m7) by <a id="ref-id2246"></a>Tim Menzies et al. suggests the effect disappears in the 150+ projects from 2006 to 2014 that they looked at.
-->

<a id="ref-id2096"></a>
<sup>[1](#ref-id2096-marker)</sup> 原来你去找时，这句格言的细微差别是惊人的，[福雷斯·舒尔等人 2002 年论文](https://oreil.ly/KyNRb) 建议 100:1 后期严重缺陷的费用 部署，举例来说，，但将非严重缺陷的成本定在 2:1 左右，而由<a id="ref-id2246"></a> Tim Menzies 等人撰写的一则[2017 年纸](https://oreil.ly/nn6m7)则暗示，在他们所研究的 2006 年至 2014 年 150+项目中，这种效应已消失。

<!-- English original
<a id="ref-id2127"></a>
<sup>[2](#ref-id2127-marker)</sup> See Chaitali Narla and Diego Salas, [“Hermetic Servers”](https://oreil.ly/FchlY), Google Testing Blog, October 23, 2012.
-->

<a id="ref-id2127"></a>
<sup>[2](#ref-id2127-marker)</sup> 见 Chaitali Narla 和 Diego Salas，[“电子服务器”](https://oreil.ly/FchlY)，Google Testing Blog，2012 年 10 月 23 日。

<!-- English original
<a id="ref-id2142"></a>
<sup>[3](#ref-id2142-marker)</sup> For more on this topic, we highly recommend Mike Bland’s June 2014 [“Goto Fail, Heartbleed, and Unit Testing Culture” blog post](https://oreil.ly/5kb_D).
-->

<a id="ref-id2142"></a>
<sup>[3](#ref-id2142-marker)</sup> 对于这个话题，我们高度推荐迈克·布兰德 2014 年 6 月[博客文章“Goto fault，](https://oreil.ly/5kb_D)。

<!-- English original
<a id="ref-id2144"></a>
<sup>[4](#ref-id2144-marker)</sup> One rule of thumb is to start by having the release impact 0.1% of user traffic and then scaling by orders of magnitude every 24 hours while varying the geographic location of servers being upgraded, but many choose to ramp up quickly at the low end (e.g., 0.1% → 1%) and slowly at the high end (e.g., 10% - &gt;50% → 80% → 100% rather than 10% → 100%). If the traffic is heterogeneous (e.g., you have enterprise customers who have very different traffic patterns), you will need a more sophisticated strategy.
-->

<a id="ref-id2144"></a>
<sup>[4](#ref-id2144-marker)</sup> 拇指的一个规则是首先对用户流量产生 0.1%的发布影响，然后每 24 小时按数量级进行放大，同时改变正在升级的服务器的地理位置，但许多人选择在低端快速提升（如 0.1%~1%），在高端缓慢提升（如 10%~&gt;50%~80%~100%而不是 10%~100%）。如果流量是千差万别（例如，有企业客户的流量模式非常不同），则需要更复杂的策略。

<!-- English original
<a id="ref-id2147"></a>
<sup>[5](#ref-id2147-marker)</sup> For details on our specific system, see Štěpán Davidovič and Betsy Beyer, [“Canary Analysis Service”](https://oreil.ly/i3Nwt), *Communications of the ACM* 61, no. 5 (2018): 54–62.
-->

<a id="ref-id2147"></a>
<sup>[5](#ref-id2147-marker)</sup>关于我们具体系统的详细情况，见Štpán Davidovič和 Betsy Beyer，[“金刚石分析处”](https://oreil.ly/i3Nwt)，*来文 ACM*61，第 5 期 （2018 年）：54–62. 。

<!-- English original
<a id="ref-id2150"></a>
<sup>[6](#ref-id2150-marker)</sup> See Diego Lo Giudice, [“Why Agile Development Races Ahead of Traditional Testing”](https://oreil.ly/M2d-w), in *ComputerWeekly.com* (2013); Lisa Crispin, [“How Testing Processes Should Change When You Shift Left”](https://oreil.ly/iEpMA), in *mabl* (2019).
-->

<a id="ref-id2150"></a>
<sup>[6](#ref-id2150-marker)</sup> 见迭戈·洛·吉乌迪斯，[“为什么在传统测试之前就急于发展种族”](https://oreil.ly/M2d-w)，*ComputerWeekly.com* （2013）；丽莎·克里斯平，[“在您左移时测试过程应如何改变”](https://oreil.ly/iEpMA)，*mabl 调制解析器* （2019）。

<!-- English original
<a id="ref-id2167"></a>
<sup>[7](#ref-id2167-marker)</sup> See [the gRPC guide](https://oreil.ly/FLumk).
-->

<a id="ref-id2167"></a>
<sup>[7](#ref-id2167-marker)</sup> 见[GRPC 指南](https://oreil.ly/FLumk)。

<!-- English original
<a id="ref-id2173"></a>
<sup>[8](#ref-id2173-marker)</sup> The [Monarch paper](https://oreil.ly/tTcaV) has more details.
-->

<a id="ref-id2173"></a>
<sup>[8](#ref-id2173-marker)</sup> [君主制纸](https://oreil.ly/tTcaV) 更详细。

<!-- English original
<a id="ref-id2180"></a>
<sup>[9](#ref-id2180-marker)</sup> An important caveat: these improvements should be tested to confirm that they would prevent the problem from recurring and don’t themselves introduce new problems.
-->

<a id="ref-id2180"></a>
<sup>[9](#ref-id2180-marker)</sup> 一个重要的警告：这些改进应该经过检验，以证实它们会防止问题再次发生，而不会自己带来新的问题。

<!-- English original
<a id="ref-id2184"></a>
<sup>[10](#ref-id2184-marker)</sup> See [“Negative Results Are Magic” in Chapter 12 of the first edition](https://sre.google/sre-book/effective-troubleshooting/#xref_troubleshooting_negative-results).
-->

<a id="ref-id2184"></a>
<sup>[10](#ref-id2184-marker)</sup> 见[第一版第 12 章中的“负结果是魔法”](https://sre.google/sre-book/effective-troubleshooting/#xref_troubleshooting_negative-results)。

<!-- English original
<a id="ref-id2193"></a>
<sup>[11](#ref-id2193-marker)</sup> An example is [Envoy Gateway’s fault injection](https://oreil.ly/EKkPU).
-->

<a id="ref-id2193"></a>
<sup>[11](#ref-id2193-marker)</sup> 一个例子是[特使网关的错注](https://oreil.ly/EKkPU)。

<!-- English original
<a id="ref-id2194"></a>
<sup>[12](#ref-id2194-marker)</sup> There are many open source and commercial fault injection tools; the best-known is likely Netflix’s [Chaos Monkey](https://oreil.ly/XJ1-d).
-->

<a id="ref-id2194"></a>
<sup>[12](#ref-id2194-marker)</sup> 有许多开源和商业断层注射工具；最著名的可能是 Netflix 的[乱七八糟的猴子](https://oreil.ly/XJ1-d)。

<!-- English original
<a id="ref-id2200"></a>
<sup>[13](#ref-id2200-marker)</sup> The TLA+ tools are available on [GitHub](https://oreil.ly/aOaBK). Learn more about TLA+ with a [tutorial](https://learntla.com).
-->

<a id="ref-id2200"></a>
<sup>[13](#ref-id2200-marker)</sup> TLA + 工具在[基图](https://oreil.ly/aOaBK)上可以找到。更多了解 TLA+用 a[教程](https://learntla.com)。

<!-- English original
<a id="ref-id2222"></a>
<sup>[14](#ref-id2222-marker)</sup> MBT is closely related to property-based testing, but it generates tests from a model rather than from invariants.
-->

<a id="ref-id2222"></a>
<sup>[14](#ref-id2222-marker)</sup> MBT 与基于属性的测试密切相关，但它生成来自模型而不是来自不变量的测试。

<!-- English original
<a id="ref-id2225"></a>
<sup>[15](#ref-id2225-marker)</sup> See Jonathan DiLorenzo’s LDI 2025 presentation [“P4-Based Automated Reasoning (P4-BAR) Using Symbolic Execution at Google”](https://oreil.ly/WGaxA) and Kinan Dak Albab et al., [“SwitchV: Automated SDN Switch Validation with P4 Models”](https://oreil.ly/Yr8QP), *Proceedings of the ACM SIGCOMM 2022 Conference* (2022): 365–79.
-->

<a id="ref-id2225"></a>
<sup>[15](#ref-id2225-marker)</sup> 见乔纳森·迪洛伦佐的 LDI2025 介绍 [“P4- 基于自动化理由（P4-BAR），使用符号执行，在 Google......”](https://oreil.ly/WGaxA)和基南·达克·阿尔巴布等人，[“交换机：自动 SDN 开关验证，并配有 P4 型号”](https://oreil.ly/Yr8QP)，*ACM SIGCOMM 2022 年会议记录* （2022）：365–79。

<!-- English original
---

[← Previous](13-Automation-and-Tooling.md) · [Contents](00-00-Contents.md) · [Next →](15-Capacity-Planning.md)
-->
