{
  "title": "第 14 章 配置设计与最佳实践",
  "heading": "第 14 章 配置设计与最佳实践",
  "weight": 23,
  "translationKey": "sre-workbook/14-configuration-design-and-best-practices",
  "source": "https://learning.oreilly.com/library/view/the-site-reliability/9781492029496/ch14.html",
  "previous": "13-data-processing-pipelines",
  "following": "15-configuration-specifics"
}

> **机器翻译**：本页为机器翻译初稿，部分内容已校订。

<!-- English original
# Chapter 14. Configuration Design and Best Practices
-->

<!-- English original
<a id="ref-configuration_design_and_best_practices"></a>
-->

<a id="ref-configuration_design_and_best_practices"></a>

<!-- English original
<em>By Štěpán Davidovič<br> with Niall Richard Murphy, Christophe Kalt, and Betsy Beyer</em>
-->

<em>作者：Štěpán Davidovič<br> 协作：Niall Richard Murphy, Christophe Kalt, and Betsy Beyer</em>

<!-- English original
Configuring systems is a common SRE task everywhere.<a id="ref-ix_cfg"></a> It can be a tiring and frustratingly detailed activity, particularly if the engineer isn’t deeply familiar with the system they’re configuring or the configuration hasn’t been designed with clarity and usability in mind. Most commonly, you perform configuration in one of two scenarios: during initial setup when you have plenty of time, or during an emergency reconfiguration when you need to handle an incident.
-->

无论在哪个组织，配置系统都是 SRE 工程师的常见工作。<a id="ref-ix_cfg"></a>这项工作细节繁多，常让人疲惫又沮丧。如果工程师不熟悉要配置的系统，或配置设计得不够清晰易用，情况就更糟了。我们通常在两种情形下修改配置。一种是在初次搭建系统时，时间充裕。另一种是在处理事件时，必须紧急调整配置。

<!-- English original
This chapter examines configuration from the perspective of someone who designs and maintains an infrastructure system. It describes our experiences and strategies for designing configuration in a safe and sustainable way.
-->

本章从设计和维护基础设施系统的人的角度研究配置。它描述了我们以安全和可持续的方式设计配置的经验和策略。

<!-- English original
<a id="ref-what_is_configurationquestion_mark"></a>
-->

<a id="ref-what_is_configurationquestion_mark"></a>

<!-- English original
<a id="sec-1"></a>
-->

<a id="sec-1"></a>

<!-- English original
## What Is Configuration?
-->

## 什么是配置？

<!-- English original
When we deploy software systems, we do not think of them as fixed and never-changing. <a id="ref-idm140087953951264"></a>Ever-evolving business needs, infrastructure requirements, and other factors mean that systems are constantly in flux. When we need to change system behavior quickly, and the change process requires an expensive, lengthy rebuild and redeployment process, a code change won’t suffice. Instead, configuration—which we can loosely define as a human-computer interface for modifying system behavior—provides a low-overhead way to change system functionality. SREs take advantage of this on a regular basis, when deploying systems and tuning their performance, as well as during incident response.
-->

当我们部署软件系统时，我们不会认为它们是固定的，永不改变的。<a id="ref-idm140087953951264"></a>不断变化的业务需求、基础设施需求和其他因素意味着系统不断变化。当我们需要快速更改系统行为，并且更改过程需要昂贵、冗长的重建和重新部署过程时，代码更改将是不够的。相反，配置——我们可以将其定义为用于修改系统行为的人机接口——提供了一种更改系统功能的低开销方式。SRE 在部署系统和调整其性能时以及在事件响应期间会定期利用这一点。

<!-- English original
We can reason about systems as having three key components:
-->

我们可以将系统推断为具有三个关键组件：

<!-- English original
- The software
- The data set that the system works with
- The system configuration
-->

- 软件
- 系统使用的数据集
- 系统配置

<!-- English original
While we can intuitively identify each of these components, they are often far from clearly separated. <a id="ref-idm140087953947696"></a>For example, many systems use programming languages for configuration, or at least have the capability to reference programming languages. Examples include Apache and modules, such as [mod_lua](http://bit.ly/2HcOqen) and its request hooks, or the window manager XMonad and its [Haskell-based configuration](https://sreworkbook.page.link/YNzL). Similarly, data sets might contain code, such as stored SQL procedures, which can amount to complex applications.
-->

虽然我们可以直观地识别这些组件中的每一个，但它们通常远没有明确分开。<a id="ref-idm140087953947696"></a>例如，许多系统使用编程语言进行配置，或者至少具有引用编程语言的能力。示例包括 Apache 和模块，例如 [mod_lua](http://bit.ly/2HcOqen) 及其请求钩子，或窗口管理器 Xmonad 及其 [基于 Haskell 的配置](https://sreworkbook.page.link/YNzL)。类似地，数据集可能包含代码，例如存储的 SQL 过程，这些程序可能相当于复杂的应用程序。

<!-- English original
A good configuration interface allows quick, confident, and testable configuration changes. When users don’t have a straightforward way to update configuration, mistakes are more likely. Users experience increased cognitive load and a significant learning curve.
-->

良好的配置界面允许快速、自信和可测试的配置更改。当用户没有直接的方式来更新配置时，更有可能出现错误。用户体验到增加的认知负荷和显着的学习曲线。

<!-- English original
<a id="ref-configuration_and_reliability"></a>
-->

<a id="ref-configuration_and_reliability"></a>

<!-- English original
<a id="sec-2"></a>
-->

<a id="sec-2"></a>

<!-- English original
### Configuration and Reliability
-->

### 配置与可靠性

<!-- English original
Because our systems are ultimately managed by humans, humans are responsible for configuration.<a id="ref-idm140087953941328"></a><a id="ref-idm140087953943568"></a> The quality of the human-computer interface of a system’s configuration impacts an organization’s ability to run that system reliably. The impact of a well-crafted (or poorly crafted) configuration interface is similar to the impact of code quality on system maintainability over time.
-->

因为我们的系统最终由人类管理，所以人类负责配置。<a id="ref-idm140087953941328"></a><a id="ref-idm140087953943568"></a> 系统配置的人机界面的质量会影响组织可靠运行该系统的能力。精心设计（或制作不良）的配置界面的影响类似于代码质量随时间对系统可维护性的影响。

<!-- English original
However, configuration tends to differ meaningfully from code in several aspects. Changing a system’s capabilities via code is typically a lengthy and involved process, involving small incremental changes, code reviews, and testing. In contrast, changing a single configuration option can have dramatic changes on functionality—for example, one bad firewall configuration rule may lock you out of your own system. Unlike code, configuration often lives in an untested (or even untestable) environment.
-->

然而，配置在几个方面与代码有意义的不同。通过代码更改系统功能通常是一个冗长且复杂的过程，涉及小的增量更改、代码审查和测试。相比之下，更改单个配置选项可能会对功能进行重大更改——例如，一种糟糕的防火墙配置规则可能会将你锁定在自己的系统之外。与代码不同，配置通常生活在未经测试（甚至无法测试）的环境中。

<!-- English original
System configuration changes may need to be made under significant pressure. During an incident, a configuration system that can be simply and safely adjusted is essential. Consider the interface design of early airplanes: confusing controls and indicators led to accidents. Research at the time showed that operator failures were frequent, regardless of pilot skill or experience.<sup><a id="ref-ch14fn1-marker"></a>[1](#ref-ch14fn1)</sup> The link between usability and reliability translates to computing systems. Consider what happens if we swap a control stick and dial indicators for <em>.conf</em> files and monitoring graphs.
-->

可能需要在巨大压力下进行系统配置更改。在事件中，可以简单安全地调整的配置系统是必不可少的。考虑早期飞机的接口设计：混淆控制和指示器导致事故。当时的研究表明，无论飞行员的技能或经验如何，操作员的故障都很频繁。<sup><a id="ref-ch14fn1-marker"></a>[1](#ref-ch14fn1)</sup> 可用性和可靠性之间的联系转化为计算系统。考虑如果我们将控制杆和拨号指示器用于 <em>.conf</em> 文件和监控图表会发生什么。

<!-- English original
<a id="ref-separating_philosophy_and_mechanics"></a>
-->

<a id="ref-separating_philosophy_and_mechanics"></a>

<!-- English original
<a id="sec-3"></a>
-->

<a id="sec-3"></a>

<!-- English original
### Separating Philosophy and Mechanics
-->

### 区分设计理念与实现机制

<!-- English original
We usually discuss configuration when designing new software or assembling a new system out of existing software components. <a id="ref-idm140087953934480"></a>How will we configure it? How will the configuration load? We’ll separate the overarching topic of configuration into two parts: configuration philosophy and configuration mechanics.
-->

我们通常在设计新软件或从现有软件组件中组装新系统时讨论配置。<a id="ref-idm140087953934480"></a>我们将如何配置它？配置将如何加载？我们将总体配置主题分为两部分：配置理念和配置机制。

<!-- English original
Configuration philosophy pertains to aspects of configuration that are completely independent of the chosen language and other mechanics. Our discussion of philosophy encompasses how to structure the configuration, how to achieve the correct level of abstraction, and how to support diverging use cases seamlessly.
-->

配置理念涉及完全独立于所选语言和其他机制的配置方面。我们对哲学的讨论包括如何构建配置、如何实现正确的抽象级别以及如何无缝支持发散的用例。

<!-- English original
Our discussion of mechanics covers topics like language design, deployment strategies, and interactions with other systems. This chapter focuses less on mechanics, partly because topics like language choice are already being discussed across the industry. Additionally, because a given organization may already have strong outside requirements like preexisting configuration infrastructure, configuration mechanics aren’t easily generalizable. The following chapter on Jsonnet gives a practical example of configuration mechanics—in particular, language design—in existing software.
-->

我们对力学的讨论涵盖了语言设计、部署策略和与其他系统的交互等主题。本章较少关注力学，部分原因是语言选择等主题已经在整个行业中进行讨论。此外，因为给定的组织可能已经具有强大的外部要求，例如预先存在的配置基础设施，因此配置机制不容易推广。下一章关于 Jsonnet 给出了现有软件中配置机制（特别是语言设计）的实际示例。

<!-- English original
Discussing philosophy and mechanics separately allows us to reason more clearly about configuration. In practice, implementation details like configuration language (be it XML or Lua) don’t matter if configuration requires a huge amount of user input that’s difficult to understand. Conversely, even the simplest configuration inputs can cause problems if they must be entered into a very cumbersome interface. Consider the (very) old Linux kernel configuration process: configuration updates had to be made through a command-line terminal that required a sequence of commands to set each parameter. To make even the simplest correction, users had to start the configuration process from scratch.<sup><a id="ref-ch14fn2-marker"></a>[2](#ref-ch14fn2)</sup>
-->

分别讨论哲学和力学可以让我们更清楚地推理配置。实际上，配置语言（无论是 XML 还是 Lua）等实现细节在配置需要大量难以理解的用户输入时并不重要。相反，如果必须将它们输入到一个非常繁琐的接口中，即使是最简单的配置输入也会导致问题。考虑（非常）旧的 Linux 内核配置过程：必须通过命令行终端进行配置更新，该终端需要一系列命令来设置每个参数。为了进行最简单的校正，用户必须从头开始配置过程。<sup><a id="ref-ch14fn2-marker"></a>[2](#ref-ch14fn2)</sup>

<!-- English original
<a id="ref-configuration_philosophy"></a>
-->

<a id="ref-configuration_philosophy"></a>

<!-- English original
<a id="sec-4"></a>
-->

<a id="sec-4"></a>

<!-- English original
## Configuration Philosophy
-->

## 配置的设计理念

<!-- English original
This section discusses aspects of configuration that are completely independent of implementation, so these topics generalize across all implementations.<a id="ref-ix_cfgphil"></a>
-->

本节讨论完全独立于实现的配置方面，因此这些主题在所有实现中进行了概括。<a id="ref-ix_cfgphil"></a>

<!-- English original
In the following philosophy, our ideal configuration is no configuration at all. In this ideal world, the system automatically recognizes the correct configuration based on deployment, workload, or pieces of configuration that already existed when the new system was deployed. Of course, for many systems, this ideal is unlikely to be attainable in practice. However, it highlights the desirable direction of configuration: away from a large number of tunables and toward simplicity.
-->

在下面的理念中，我们的理想配置是根本没有配置。在这个理想的世界中，系统会根据部署、工作负载或部署新系统时已经存在的配置部分自动识别正确的配置。当然，对于许多系统来说，这种理想在实践中不太可能实现。然而，它突出了理想的配置方向：远离大量可调参数和简单。

<!-- English original
Historically, mission-critical systems offered a large amount of controls (which amount to system configuration), but also required significant human operator training. Consider the complex array of operator controls in the NASA spacecraft control center in [Figure 14-1](#ref-control_panel_in_the_nasa_spacecraft_cont). In modern computer systems, such training is no longer feasible for the majority of the industry.
-->

从历史上看，关键任务系统提供了大量的控制（相当于系统配置），但也需要大量的人工操作员培训。考虑 [图 14-1](#ref-control_panel_in_the_nasa_spacecraft_cont) 中 NASA 航天器控制中心中的复杂操作员控制阵列。在现代计算机系统中，这种培训对大多数行业来说不再可行。

<!-- English original
<a id="ref-control_panel_in_the_nasa_spacecraft_cont"></a>
-->

<a id="ref-control_panel_in_the_nasa_spacecraft_cont"></a>

<!-- English original
![Control panel in the NASA spacecraft control center, illustrating possibly very complex configuration](assets/tsrw_1401.png)
-->

![NASA 航天器控制中心的控制面板，说明可能非常复杂的配置](assets/tsrw_1401.png)

<!-- English original
<em>Figure 14-1. Control panel in the NASA spacecraft control center, illustrating possibly very complex configuration</em>
-->

<em>图 14-1　NASA 航天器控制中心的控制面板，说明可能非常复杂的配置</em>

<!-- English original
While this ideal reduces the amount of control we can exercise over a system, it decreases both the surface area for error and cognitive load on the operator. As the complexity of systems grows, operator cognitive load becomes increasingly important.
-->

虽然这个理想减少了我们可以对系统进行的控制量，但它减少了误差的表面积和操作员的认知负荷。随着系统复杂性的增长，操作员的认知负荷变得越来越重要。

<!-- English original
When we’ve applied these principles in practical systems at Google, they typically resulted in easy, broad adoption and low cost for internal user support.
-->

当我们在 Google 的实际系统中应用这些原则时，它们通常会导致内部用户支持的简单、广泛采用和低成本。

<!-- English original
<a id="ref-configuration_asks_users_questions"></a>
-->

<a id="ref-configuration_asks_users_questions"></a>

<!-- English original
<a id="sec-5"></a>
-->

<a id="sec-5"></a>

<!-- English original
### Configuration Asks Users Questions
-->

### 配置向用户提出问题

<!-- English original
Regardless of what you’re configuring and how you’re configuring it, the human-computer interaction ultimately boils down to an interface that asks users questions, requesting inputs on how the system should operate.<a id="ref-idm140087953913104"></a> This model of conceptualization holds true regardless of whether users are editing XML files or using a configuration GUI wizard.
-->

无论你在配置什么以及如何配置它，人机交互最终归结为一个向用户提问的界面，请求有关系统应如何运行的输入。<a id="ref-idm140087953913104"></a> 无论用户是编辑 XML 文件还是使用配置 GUI 向导，这种概念化模型都是正确的。

<!-- English original
In modern software systems, we can approach this model from two different perspectives:
-->

在现代软件系统中，我们可以从两个不同的角度来处理这个模型：

<!-- English original
**<dfn>Infrastructure-centric view</dfn>**
-->

**<dfn>以基础设施为中心的视图</dfn>**

<!-- English original
It’s useful to offer as many configuration knobs as possible. <a id="ref-idm140087953908720"></a>Doing so enables users to tune the system to their exact needs. The more knobs, the better, because the system can be tuned to perfection.
-->

提供尽可能多的配置旋钮很有用。<a id="ref-idm140087953908720"></a>这样做使用户能够根据他们的确切需求调整系统。旋钮越多越好，因为系统可以调到完美。

<!-- English original
**<dfn>User-centric view</dfn>**
-->

**<dfn>以用户为中心的视图</dfn>**

<!-- English original
Configuration asks questions about infrastructure that the user must answer before they can get back to working on their actual business goal.<a id="ref-idm140087953905504"></a> The fewer knobs, the better, because answering configuration questions is a chore.
-->

Configuration 会询问用户必须回答的有关基础设施的问题，然后他们才能重新开始实现其实际业务目标。<a id="ref-idm140087953905504"></a> 旋钮越少越好，因为回答配置问题是一件苦差事。

<!-- English original
Driven by our initial philosophy of minimizing user inputs, we favor the user-centric view.
-->

在我们最小化用户输入的最初理念的推动下，我们倾向于以用户为中心的视图。

<!-- English original
The implications of this software design decision extend beyond configuration. Focusing configuration on the user means that your software needs to be designed with a particular set of use cases for your key audience. This requires user research. In contrast, an infrastructure-centric approach means that your software effectively provides base infrastructure, but turning it into a practical system requires considerable configuration from the user. These models are not in strict conflict, but attempting to reconcile them can be quite difficult. Perhaps counterintuitively, limited configuration options can lead to better adoption than extremely versatile software—onboarding effort is substantially lower because the software mostly works “out of the box.”
-->

该软件设计决策的含义超出了配置范围。将配置集中在用户上意味着你的软件需要为关键受众设计一组特定的用例。这需要用户研究。相比之下，以基础设施为中心的方法意味着你的软件有效地提供了基础基础设施，但将其转变为实用系统需要用户进行大量配置。这些模型不是严格的冲突，但试图调和它们可能非常困难。与极端多功能的软件相比，有限的配置选项可能会带来更好的采用，因为该软件大多是“开箱即用”的，因此入门工作要低得多。

<!-- English original
Systems that begin from an infrastructure-centric view may move toward a more user-centric focus as the system matures, by removing some configuration knobs via various means (some of which are discussed in subsequent sections).
-->

随着系统的成熟，从基础设施中心视图开始的系统可能会随着系统的成熟而转向更以用户为中心的焦点，通过各种方式移除一些配置旋钮（其中一些将在后续部分中讨论）。

<!-- English original
<a id="ref-questions_should_be_close_to_user_goals"></a>
-->

<a id="ref-questions_should_be_close_to_user_goals"></a>

<!-- English original
<a id="sec-6"></a>
-->

<a id="sec-6"></a>

<!-- English original
### Questions Should Be Close to User Goals
-->

### 问题应贴近用户目标

<!-- English original
As we follow the philosophy of user-centric configuration, we want to make sure users can easily relate to the questions we ask.<a id="ref-idm140087953906432"></a><a id="ref-idm140087953891360"></a> We can think of the nature of user inputs on a spectrum: on one end, the user describes their needs in their own terms (fewer configuration options); on the other end, the user describes exactly how the system should implement their needs (more configuration options).
-->

当我们遵循以用户为中心的配置理念时，我们希望确保用户可以轻松地与我们提出的问题联系起来。<a id="ref-idm140087953906432"></a><a id="ref-idm140087953891360"></a> 我们可以在一个频谱上考虑用户输入的性质：一方面，用户用自己的术语描述他们的需求（更少的配置选项）；另一方面，用户准确地描述了系统应该如何实现他们的需求（更多配置选项）。

<!-- English original
Let’s use making tea as an analogy to configuring a system. With fewer configuration options, a user can ask for “hot green tea” and get roughly what they want. On the opposite end of the spectrum, a user can specify the whole process: water volume, boiling temperature, tea brand and flavor, steeping time, tea cup type, and tea volume in the cup. Using more configuration options might be closer to perfection, but the effort required to adhere to such detail might cost more than the marginal benefit of a near-perfect drink.
-->

让我们用泡茶作为配置系统的类比。使用较少的配置选项，用户可以要求“热绿茶”并大致获得他们想要的东西。在光谱的另一端，用户可以指定整个过程：水量、沸点温度、茶叶品牌和风味、浸泡时间、茶杯类型和杯中的茶量。使用更多的配置选项可能更接近完美，但坚持这些细节所需的努力可能比近乎完美的饮料的边际收益更昂贵。

<!-- English original
This analogy is helpful both to the users and the developers who work on the configuration system. When a user specifies exact steps, the system needs to follow them. But when the user instead describes their high-level goals, the system can evolve over time and improve how it implements these goals. A good upfront understanding of user goals for the system is a necessary first step here.
-->

这个类比对用户和在配置系统上工作的开发人员都有帮助。当用户指定确切的步骤时，系统需要遵循它们。但是当用户描述他们的高层目标时，系统可以随着时间的推移而发展，并改进它实现这些目标的方式。对系统的用户目标进行良好的预先了解是这里必要的第一步。

<!-- English original
For a practical illustration of how this spectrum plays out, consider job scheduling. Imagine you have a one-off analytical process to run. Systems like [Kubernetes](https://kubernetes.io/) or [Mesos](http://mesos.apache.org/) enable you to meet your <em>actual</em> goal of running analysis, without burdening you with minute details like deciding which physical machine(s) your analytical process should run on.
-->

有关此频谱如何发挥作用的实际说明，请考虑作业调度。想象一下，你要运行一次性分析过程。像 [Kubernetes](https://kubernetes.io/) 或 [Mesos](http://mesos.apache.org/) 这样的系统使你能够实现 <em>实际</em> 运行分析的目标，而无需为你决定分析过程中的哪台物理机器（例如决定哪台物理机器） 应该继续运行。

<!-- English original
<a id="ref-mandatory_and_optional_questions"></a>
-->

<a id="ref-mandatory_and_optional_questions"></a>

<!-- English original
<a id="sec-7"></a>
-->

<a id="sec-7"></a>

<!-- English original
### Mandatory and Optional Questions
-->

### 必答问题与可选问题

<!-- English original
A given configuration setup might contain two types of questions: mandatory and optional. <a id="ref-idm140087953898656"></a><a id="ref-idm140087953899184"></a>Mandatory questions must be answered for the configuration to provide any functionality at all. One example might be who to charge for an operation. Optional questions don’t dictate core functionality, but answering them can improve the quality of the function—for example, setting a number of worker processes.
-->

给定的配置设置可能包含两种类型的问题：必填和可选。<a id="ref-idm140087953898656"></a><a id="ref-idm140087953899184"></a>必须回答强制性问题才能提供任何功能。一个例子可能是对操作收费的人。可选问题并不决定核心功能，但回答这些问题可以提高功能的质量——例如，设置许多工作流程。

<!-- English original
In order to remain user-centric and easy to adopt, your system should minimize the number of mandatory configuration questions. This is not an easy task, but it’s important. While one might argue that adding one or two small steps incurs little cost, the life of an engineer is often an endless chain of individually small steps. The principled reduction of these small steps can dramatically improve productivity.
-->

为了保持以用户为中心且易于采用，你的系统应尽量减少强制性配置问题的数量。这不是一件容易的事，但很重要。虽然人们可能会争辩说，添加一两个小步骤几乎不会产生任何成本，但工程师的生命通常是一个无穷无尽的小步骤链条。这些小步骤的原则性减少可以显着提高生产力。

<!-- English original
An initial set of mandatory questions often includes the questions you thought about when designing the system. The easiest path to reduce mandatory questions is to convert them to optional questions, which means providing default answers that apply safely and effectively to most, if not all, users. For example, instead of requiring the user to define whether an execution should be dry-run or not, we can simply do dry-run by default.
-->

一组初始的强制性问题通常包括你在设计系统时想到的问题。减少强制性问题的最简单方法是将它们转换为可选问题，这意味着提供安全有效地适用于大多数（如果不是全部）用户的默认答案。例如，与其要求用户定义执行是否应干运行，我们可以简单地默认进行干运行。

<!-- English original
While this default value is often a static, hardcoded value, it doesn’t have to be. It can be dynamically determined based on other properties of the system. Taking advantage of dynamic determination can further simplify your configuration.
-->

虽然这个默认值通常是一个静态的硬编码值，但它不必是。它可以根据系统的其他属性动态确定。利用动态确定可以进一步简化你的配置。

<!-- English original
For context, consider the following examples of dynamic defaults. A computationally intensive system might typically decide how many computation threads to deploy via a configuration control. Its dynamic default deploys as many threads as the system (or container) has execution cores. In this case, a single static default isn’t useful. Dynamic default means we don’t need to ask the user to determine the right number of threads for the system to deploy on a given platform. Similarly, a Java binary deployed alone in a container could automatically adjust its heap limits depending on memory available in the container. These two examples of dynamic defaults reflect common deployments. If you need to restrict resource usage, it’s useful to be able to override dynamic defaults in the configuration.
-->

对于上下文，请考虑以下动态默认值的示例。计算密集型系统通常可以通过配置控件来决定部署多少计算线程。其动态默认部署的线程与系统（或容器）具有执行核心的数量一样多。在这种情况下，单个静态默认值是没有用的。动态默认意味着我们不需要要求用户确定系统在给定平台上部署的正确线程数。同样，单独部署在容器中的 Java 二进制文件可以根据容器中可用的内存自动调整其堆限制。这两个动态默认值示例反映了常见的部署。如果你需要限制资源使用情况，则能够覆盖配置中的动态默认值是很有用的。

<!-- English original
The implemented dynamic defaults might not work out for everyone. Over time, users might prefer different approaches and ask for greater control over the dynamic defaults. If a significant portion of configuration users report problems with dynamic defaults, it’s likely that your decision logic no longer matches the requirements of your current user base. Consider implementing broad improvements that enable your dynamic defaults to run without requiring additional configuration knobs. If only a small fraction of users are unhappy, they may be better off manually setting configuration options. Implementing more complexity in the system creates more work for users (e.g., increased cognitive load to read documentation).
-->

实现的动态默认值可能并不适合所有人。随着时间的推移，用户可能更喜欢不同的方法，并要求对动态默认值进行更好的控制。如果很大一部分配置用户报告动态默认值的问题，那么你的决策逻辑很可能不再符合你当前用户群的要求。考虑实施广泛的改进，使你的动态默认值无需额外的配置旋钮即可运行。如果只有一小部分用户不满意，他们最好手动设置配置选项。在系统中实现更多的复杂性会为用户创造更多的工作（例如，增加阅读文档的认知负荷）。

<!-- English original
When choosing default answers for optional questions, regardless of whether you opt for static or dynamic defaults, think carefully about the impact of your choice. Experience shows that most users will use the default, so this is both a chance and a responsibility. You can subtly nudge people in the right direction, but designating the wrong default will do a lot of harm. For example, consider configuration defaults and their impact outside of computer science. Countries where the default for organ donors is opt-in (and individuals can opt out if they’re so inclined) have [dramatically greater ratios of organ donors](http://bit.ly/2kEGp9c) than countries with an opt-out default.<sup><a id="ref-ch14fn3-marker"></a>[3](#ref-ch14fn3)</sup> Simply selecting a specific default has a profound impact on medical options throughout the entire system.
-->

在为可选问题选择默认答案时，无论你选择静态默认值还是动态默认值，都要仔细考虑你选择的影响。经验表明，大多数用户都会使用默认值，因此这既是机会又是责任。你可以巧妙地将人们推向正确的方向，但指定错误的默认值会造成很大的伤害。例如，考虑配置默认值及其在计算机科学之外的影响。器官捐赠者的默认选择是选择加入的国家（如果个人愿意，可以选择退出），器官捐赠者的比例 [的器官捐赠者比例大大高于选择退出的国家](http://bit.ly/2kEGp9c)。<sup><a id="ref-ch14fn3-marker"></a>[3](#ref-ch14fn3)</sup> 简单地选择一个特定的默认值对整个系统的医疗选项有着深远的影响。

<!-- English original
Some optional questions start without a clear use case. You may want to remove these questions altogether. A large number of optional questions might confuse the user, so you should add configuration knobs only when motivated by a real need. Finally, if your configuration language happens to use the concept of inheritance, it is useful to be able to revert to the default value for any optional question in the leaf configurations.
-->

一些可选问题在没有明确用例的情况下开始。你可能想完全删除这些问题。大量可选问题可能会使用户感到困惑，因此你应该仅在真正需要的动机时添加配置旋钮。最后，如果你的配置语言碰巧使用了继承的概念，那么能够将叶子配置中的任何可选问题还原为默认值是很有用的。

<!-- English original
<a id="ref-escaping_simplicity"></a>
-->

<a id="ref-escaping_simplicity"></a>

<!-- English original
<a id="sec-8"></a>
-->

<a id="sec-8"></a>

<!-- English original
### Escaping Simplicity
-->

### 突破简单配置的限制

<!-- English original
Thus far, we’ve discussed reducing the configuration of a system to its simplest form. <a id="ref-idm140087953880256"></a>However, the configuration system may need to account for power users as well. To return to our tea analogy, what if we really need to steep the tea for a particular duration?<a id="ref-idm140087953872928"></a>
-->

到目前为止，我们已经讨论过将系统的配置减少到最简单的形式。<a id="ref-idm140087953880256"></a>然而，配置系统也可能需要对高级用户进行说明。回到我们的茶叶类比，如果我们真的需要在特定的时间内浸泡茶怎么办？<a id="ref-idm140087953872928"></a>

<!-- English original
One strategy to accommodate power users is to find the lowest common denominator of what regular users and power users require, and settle on that level of complexity as the default. The downside is that this decision impacts everyone; even the simplest use cases now need to be considered in low-level terms.
-->

适应高级用户的一种策略是找到普通用户和高级用户所需的最低公分母，并将复杂程度作为默认值。不利的一面是这个决定会影响每个人。即使是最简单的用例，现在也需要以低级的方式考虑。

<!-- English original
By thinking about configuration in terms of optional overrides of default behavior, the user configures “green tea,” and then adds “steep the tea for five minutes.” In this model, the default configuration is still high-level and close to the user’s goals, but the user can fine-tune low-level aspects. This approach is not novel. We can draw parallels to high-level programming languages like C++ or Java, which enable programmers to include machine (or VM) instructions in code otherwise written in the high-level language. In some consumer software, we see screens with advanced options that can offer more fine-grained control than the typical view.
-->

通过考虑默认行为的可选覆盖来考虑配置，用户配置“绿茶”，然后添加“浸泡茶五分钟”。在这个模型中，默认的配置仍然是高层次的，接近用户的目标，但用户可以微调低级方面。这种方法并不新颖。我们可以与 C++ 或 Java 等高级编程语言平行，这使程序员能够在以高级语言编写的代码中包含机器（或 VM）指令。在一些消费类软件中，我们看到了具有高级选项的屏幕，可以提供比典型视图更细粒度的控制。

<!-- English original
It’s useful to think about optimizing for the sum of hours spent configuring across the organization. Consider not only the act of configuration itself, but also the decision paralysis users might experience when presented with many options, the time it takes to correct the configuration after taking a wrong turn, the slower rate of change due to lower confidence, and more. When you are considering configuration design alternatives, the option that accomplishes a complex configuration in fewer but significantly harder steps may be preferable if it makes supporting the most common use cases significantly easier.
-->

考虑对整个组织中配置的时间总和进行优化是很有用的。不仅要考虑配置本身的行为，还要考虑用户在出现许多选项时可能会遇到的决策麻痹、错误转弯后更正配置所需的时间、由于置信度较低而导致的变化率变慢等等。当你考虑配置设计替代方案时，如果使支持最常见的用例显着更容易，那么以更少但更难的步骤完成复杂配置的选项可能更可取。

<!-- English original
If you find that more than a small subset of your users need a complex configuration, you may have incorrectly identified the common use cases. If so, revisit the initial product assumptions for your system and conduct additional user research.<a id="ref-idm140087953883904"></a>
-->

如果你发现超过一小部分用户需要复杂的配置，你可能错误地识别了常见用例。如果是这样，请重新访问系统的初始产品假设并进行额外的用户研究。<a id="ref-idm140087953883904"></a>

<!-- English original
<a id="ref-mechanics_of_configuration"></a>
-->

<a id="ref-mechanics_of_configuration"></a>

<!-- English original
<a id="sec-9"></a>
-->

<a id="sec-9"></a>

<!-- English original
## Mechanics of Configuration
-->

## 配置的实现机制

<!-- English original
Our discussion up to this point has covered configuration philosophy. <a id="ref-ix_cfgmech"></a>This section shifts focus to the mechanics of how a user interacts with the configuration.
-->

到目前为止，我们的讨论涵盖了配置理念。<a id="ref-ix_cfgmech"></a>本节将重点转移到用户如何与配置交互的机制上。

<!-- English original
<a id="ref-separate_configuration_and_resulting_data"></a>
-->

<a id="ref-separate_configuration_and_resulting_data"></a>

<!-- English original
<a id="sec-10"></a>
-->

<a id="sec-10"></a>

<!-- English original
### Separate Configuration and Resulting Data
-->

### 将配置与生成的数据分开

<!-- English original
Which language to store the configuration in is an inevitable question. You could choose to have pure data like in an INI, YAML, or XML file.<a id="ref-idm140087953863408"></a> Alternatively, the configuration could be stored in a higher-level language that allows for much more flexible configuration.<a id="ref-idm140087953860880"></a>
-->

将配置存储在哪种语言中是一个不可避免的问题。你可以选择像 INI、YAML 或 XML 文件中的纯数据。<a id="ref-idm140087953863408"></a> 或者，配置可以以允许更灵活配置的更高级别语言存储。<a id="ref-idm140087953860880"></a>

<!-- English original
Fundamentally, all questions the user is asked boil down to static information. This may include obviously static answers to questions like “How many threads should be used?” But even “What function should be used for every request?” is just a static reference to a function.
-->

从根本上说，用户被问到的所有问题都归结为静态信息。这可能包括对“应该使用多少线程？”之类的问题的明显静态答案。但即使是“每个请求都应该使用什么功能？” 只是一个函数的静态引用。

<!-- English original
To answer the age-old question of whether configuration<a id="ref-idm140087953858272"></a> is code or data, our experience has shown that having <em>both</em> code and data, but separating the two, is optimal.<a id="ref-idm140087953853088"></a> The system infrastructure should operate on plain static data,<a id="ref-idm140087953851280"></a> which can be in formats like [Protocol Buffers](http://bit.ly/1HhFC5L), [YAML](http://yaml.org/), or [JSON](https://www.json.org/). This choice does not imply that the user needs to actually interact with pure data. Users can interact with a higher-level interface that generates this data. This data format can, however, be used by APIs that allow further stacking of systems and automation.
-->

回答是否配置的古老问题<a id="ref-idm140087953858272"></a>是代码或数据，我们的经验表明，拥有<em>都</em>代码和数据，但将两者分开是最优的。<a id="ref-idm140087953853088"></a>系统基础设施应在普通静态数据上运行<a id="ref-idm140087953851280"></a>可以采用类似的格式[协议缓冲区](http://bit.ly/1HhFC5L), [雅尔](http://yaml.org/)，或[杰森](https://www.json.org/)。这种选择并不意味着用户需要实际与纯数据交互。用户可以与生成这些数据的更高级别的接口进行交互。然而，这种数据格式可以被允许进一步堆叠系统和自动化的 API 使用。

<!-- English original
This high-level interface can be almost anything. It can be a high-level language like Python-based Domain-Specific Language (DSL), Lua, or purpose-built languages, such as Jsonnet (which we will discuss in more detail in [Chapter 15](15-configuration-specifics.md#ref-configuration_specifics)). We can think of such an interface as a compilation, similar to how we treat C++ code.<sup><a id="ref-ch14fn4-marker"></a>[4](#ref-ch14fn4)</sup> The high-level interface might also be no language at all, with the configuration ingested by a web UI.
-->

这个高级接口几乎可以是任何东西。它可以是一种高级语言，如基于 Python 的领域特定语言（DSL）、Lua 或专门构建的语言，例如 Jsonnet（我们将在 [Chapter 15](15-configuration-specifics.md#ref-configuration_specifics) 中更详细地讨论这些语言）。我们可以将这样的接口视为编译，类似于我们处理 C++ 代码的方式。<sup><a id="ref-ch14fn4-marker"></a>[4](#ref-ch14fn4)</sup> 高级界面也可能根本没有语言，配置被 Web UI 摄入。

<!-- English original
Starting with a configuration UI that’s deliberately separated from its static data representation means the system has flexibility for deployment. Various organizations may have different cultural norms or product requirements (such as using specific languages within the company or needing to externalize configuration to end users), and a system this versatile can be adapted to support diverse configuration requirements. Such a system can also effortlessly support multiple languages.<sup><a id="ref-ch14fn5-marker"></a>[5](#ref-ch14fn5)</sup> See [Figure 14-2](#ref-configuration_flow_with_a_separate_config).
-->

从故意与其静态数据表示分离的配置 UI 开始，意味着系统具有部署灵活性。各种组织可能有不同的文化规范或产品要求（例如在公司内部使用特定语言或需要将配置外部化给最终用户），并且这种多功能的系统可以适应各种配置要求。这样的系统还可以毫不费力地支持多种语言。<sup><a id="ref-ch14fn5-marker"></a>[5](#ref-ch14fn5)</sup> 参见 [图 14-2](#ref-configuration_flow_with_a_separate_config)。

<!-- English original
This separation can be completely invisible to the user. The user’s common path may be to edit files in the configuration language while everything else happens behind the scenes. For example, once the user submits changes to the system, the newly stored configuration is automatically compiled into raw data.<sup><a id="ref-ch14fn6-marker"></a>[6](#ref-ch14fn6)</sup>
-->

这种分离对用户来说是完全看不见的。用户的共同路径可能是以配置语言编辑文件，而其他一切都发生在幕后。例如，一旦用户向系统提交更改，新存储的配置将自动编译成原始数据。<sup><a id="ref-ch14fn6-marker"></a>[6](#ref-ch14fn6)</sup>

<!-- English original
<a id="ref-configuration_flow_with_a_separate_config"></a>
-->

<a id="ref-configuration_flow_with_a_separate_config"></a>

<!-- English original
![Configuration flow with a separate configuration interface and configuration data infrastructure. Note the web UI typically also displays the current configuration, making the relationship bidirectional.](assets/tsrw_1402.png)
-->

![具有单独的配置接口和配置数据基础设施的配置流程。注意 Web UI 通常还显示当前配置，使关系双向。](assets/tsrw_1402.png)

<!-- English original
<em>Figure 14-2. Configuration flow with a separate configuration interface and configuration data infrastructure. Note the web UI typically also displays the current configuration, making the relationship bidirectional.</em>
-->

<em>图 14-2　具有单独的配置接口和配置数据基础设施的配置流程。注意 Web UI 通常还显示当前配置，使关系双向。</em>

<!-- English original
Once the static configuration data is obtained, it can also be used in data analysis. For instance, if the generated configuration data <a id="ref-idm140087953837520"></a>is in JSON format, it can be [loaded into PostgreSQL and analyzed with database queries](http://bit.ly/2szj3W3). As the infrastructure owner, you can then quickly and easily query for which configuration parameters are being used and by whom. This query is useful for identifying features you can remove or measuring the impact of a buggy option.
-->

一旦获得了静态配置数据，也可以用于数据分析。例如，如果生成的配置数据 <a id="ref-idm140087953837520"></a> 是 JSON 格式，则可以 [加载到 PostgreSQL 中并使用数据库查询进行分析](http://bit.ly/2szj3W3)。作为基础设施所有者，你可以快速轻松地查询哪些配置参数正在使用以及由谁使用。此查询可用于识别你可以删除或衡量错误选项的影响的功能。

<!-- English original
When consuming the final configuration data, you will find it useful to also store metadata about how the configuration was ingested. <a id="ref-idm140087953831600"></a>For example, if you know the data came from a configuration file in Jsonnet or you have the full path to the original before it was compiled into data, you can track down the configuration authors.
-->

在使用最终配置数据时，你会发现存储有关配置如何提取的元数据很有用。<a id="ref-idm140087953831600"></a>例如，如果你知道数据来自 Jsonnet 中的配置文件，或者你在编译成数据之前拥有原始文件的完整路径，你可以追踪配置作者。

<!-- English original
It is also acceptable for the configuration language to be static data. For example, both your infrastructure and interface might use plain JSON. However, avoid tight coupling between the data format you use as the interface and the data format you use internally. For example, you may use a data structure internally that contains the data structure consumed from configuration. The internal data structure might also contain completely implementation-specific data that never needs to be surfaced outside of the system.
-->

配置语言也可以是静态数据。例如，你的基础设施和接口都可能使用纯 JSON。但是，请避免将用作接口的数据格式与内部使用的数据格式之间的紧密耦合。例如，你可以在内部使用包含从配置中消耗的数据结构的数据结构。内部数据结构也可能包含完全特定于实现的数据，这些数据永远不需要在系统外部浮出水面。

<!-- English original
<a id="ref-importance_of_tooling"></a>
-->

<a id="ref-importance_of_tooling"></a>

<!-- English original
<a id="sec-11"></a>
-->

<a id="sec-11"></a>

<!-- English original
### Importance of Tooling
-->

### 工具的重要性

<!-- English original
Tooling can make the difference between a chaotic nightmare and a sustainable and scalable system, <a id="ref-idm140087953828096"></a>but it is often overlooked when configuration systems are designed.<a id="ref-idm140087953825920"></a> This section discusses the key tools that should be available for an optimal configuration system.
-->

工具可以在混乱的噩梦和可持续和可扩展的系统之间产生差异，<a id="ref-idm140087953828096"></a>但在设计配置系统时经常被忽视。<a id="ref-idm140087953825920"></a> 本节讨论了最佳配置系统应使用的关键工具。

<!-- English original
<a id="ref-semantic_validation"></a>
-->

<a id="ref-semantic_validation"></a>

<!-- English original
<a id="sec-12"></a>
-->

<a id="sec-12"></a>

<!-- English original
#### Semantic validation
-->

#### 语义验证

<!-- English original
While most languages offer syntax validation out of the box, don’t overlook semantic validation. <a id="ref-idm140087953820784"></a><a id="ref-idm140087953821888"></a>Even if your configuration is syntactically valid, is it likely to do useful things? Or did the user reference a nonexistent directory (due to a typo), or need a thousand times more RAM than they actually have (because units aren’t what the user expected)?
-->

虽然大多数语言开箱即用地提供语法验证，但不要忽视语义验证。<a id="ref-idm140087953820784"></a><a id="ref-idm140087953821888"></a>即使你的配置在语法上是有效的，它是否可能会做有用的事情？还是用户引用了一个不存在的目录（由于错字），或者需要比他们实际拥有的 RAM 多一千倍（因为单位不是用户所期望的）？

<!-- English original
Validating that the configuration is semantically meaningful, to the maximum extent possible, can help prevent outages and decrease operational costs. For every possible misconfiguration, we should ask ourselves if we could prevent it at the moment the user commits the configuration, rather than after changes are submitted.
-->

验证配置在最大程度上具有语义意义，可以帮助防止中断和降低运营成本。对于每一个可能的错误配置，我们应该问自己是否可以在用户提交配置的那一刻而不是提交更改后阻止它。

<!-- English original
<a id="ref-configuration_syntax"></a>
-->

<a id="ref-configuration_syntax"></a>

<!-- English original
<a id="sec-13"></a>
-->

<a id="sec-13"></a>

<!-- English original
#### Configuration syntax
-->

#### 配置语法

<!-- English original
While it’s key to ensure that configuration accomplishes what the user wants, it is also important to remove mechanical obstacles.<a id="ref-idm140087953818720"></a><a id="ref-idm140087953816272"></a> From a syntax perspective, the configuration language should offer the following:
-->

虽然确保配置完成用户想要的是关键，但消除机械障碍也很重要。<a id="ref-idm140087953818720"></a><a id="ref-idm140087953816272"></a> 从语法的角度来看，配置语言应提供以下内容：

<!-- English original
**<dfn>Syntax highlighting in editors (used within the company)</dfn>**
-->

**<dfn>编辑器中的语法突出显示（在公司内使用）</dfn>**

<!-- English original
Often, you’ve already solved this by reusing an existing language. However, domain-specific languages may have additional “syntactic sugar” that can benefit from specialized highlighting.
-->

通常，你已经通过重用现有语言来解决此问题。然而，特定领域的语言可能有额外的“语法糖”，可以从专业突出显示中受益。

<!-- English original
**<dfn>Linter</dfn>**
-->

**<dfn>林纳特</dfn>**

<!-- English original
Use a linter to identify common inconsistencies in language use. [Pylint](https://www.pylint.org/) is one popular language example.<a id="ref-idm140087953811184"></a>
-->

使用 linter 识别语言使用中常见的不一致之处。[Pylint](https://www.pylint.org/)是一种流行的语言示例。<a id="ref-idm140087953811184"></a>

<!-- English original
**<dfn>Automatic syntax formatter</dfn>**
-->

**<dfn>自动语法格式化程序</dfn>**

<!-- English original
Built-in standardization minimizes relatively unimportant discussions about formatting and decreases cognitive load as contributors switch projects. Standard formatting may also allow for easier automatic editing, which is helpful in systems used broadly within a large organization. Examples of autoformatters in existing languages include clang-format<sup><a id="ref-ch14fn7-marker"></a>[7](#ref-ch14fn7)</sup> and [autopep8](http://bit.ly/2LdJFDL).
-->

内置标准化最大限度地减少了有关格式化的相对不重要的讨论，并在贡献者切换项目时减少了认知负荷。标准格式还可以允许更容易的自动编辑，这对大型组织内广泛使用的系统很有帮助。现有语言中自动格式化程序的示例包括 clang-format<sup><a id="ref-ch14fn7-marker"></a>[7](#ref-ch14fn7)</sup> 和 [autopep8](http://bit.ly/2LdJFDL)。

<!-- English original
These tools enable users to write and edit configuration with confidence that their syntax is correct.<sup><a id="ref-ch14fn8-marker"></a>[8](#ref-ch14fn8)</sup> Incorrect indentation in whitespace-oriented configs can have potentially great consequences—some of which standard formatting can prevent.
-->

这些工具使用户能够自信地编写和编辑配置，确保其语法正确。<sup><a id="ref-ch14fn8-marker"></a>[8](#ref-ch14fn8)</sup> 面向空白的配置中不正确的缩进可能会产生很大的后果——其中一些标准格式可以防止。

<!-- English original
<a id="ref-ownership_and_change_tracking"></a>
-->

<a id="ref-ownership_and_change_tracking"></a>

<!-- English original
<a id="sec-14"></a>
-->

<a id="sec-14"></a>

<!-- English original
### Ownership and Change Tracking
-->

### 明确负责人并跟踪变更

<!-- English original
Because configuration can potentially impact critical systems of companies and institutions, it’s important to ensure good user isolation, and to understand what changes happened in the system.<a id="ref-idm140087953800848"></a><a id="ref-idm140087953801616"></a> As mentioned in [Chapter 10](10-postmortem-culture-learning-from-failure.md#ref-postmortem_culture_learning_from_failure), an effective postmortem culture avoids blaming individuals. However, it’s helpful both during an incident and while you’re conducting a postmortem to know who changed a configuration, and to understand how the configuration change impacted the system. This holds true whether the incident is due to an accident or a malicious actor.
-->

因为配置可能会影响公司和机构的关键系统，因此确保良好的用户隔离并了解系统中发生的变化非常重要。<a id="ref-idm140087953800848"></a><a id="ref-idm140087953801616"></a> 如[第 10](10-postmortem-culture-learning-from-failure.md#ref-postmortem_culture_learning_from_failure) 章所述，有效的事后复盘文化避免指责个人。但是，在事件期间和在进行事后复盘时，了解谁更改了配置，以及了解配置更改如何影响系统，这很有帮助。无论事件是由于事故还是恶意行为者，这都是正确的。

<!-- English original
Each configuration snippet for the system should have a clear owner. For example, if you use configuration files, their directories might be owned by a single production group. If files in a directory can only have one owner, it’s much easier to track who makes changes.
-->

系统的每个配置片段都应该有一个清晰的所有者。例如，如果你使用配置文件，它们的目录可能归单个生产组所有。如果目录中的文件只能有一个所有者，那么跟踪谁进行更改会容易得多。

<!-- English original
Versioning configuration, <a id="ref-idm140087953796720"></a>regardless of how it is performed, allows you to go back in time to see what the configuration looked like at any given point in time. Checking configuration files into a versioning system, such as Subversion or Git, is a common practice nowadays, but this practice is equally important for configuration ingested by web UI or remote APIs. You may also wish to have tighter coupling between the configuration and the software being configured. By doing so, you can avoid inadvertently configuring features that are either not yet available or no longer supported in the software.
-->

版本化配置，<a id="ref-idm140087953796720"></a>无论如何执行，都可以让你及时返回以查看任何给定时间点的配置的样子。将配置文件检查到版本系统（例如 Subversion 或 Git）中是一种常见的做法，但这种做法对于 Web UI 或远程 API 提取的配置同样重要。你可能还希望在配置和正在配置的软件之间进行更紧密的耦合。通过这样做，你可以避免无意中配置软件中尚不可用或不再支持的功能。

<!-- English original
On a related note, it is useful (and sometimes required) to log both changes to the configuration and the resulting application to the system. <a id="ref-idm140087953791808"></a>The simple act of committing a new version of a configuration does not always mean that the configuration is directly applied (more on that later). When a system configuration change is suspected as the culprit during an incident response, it is useful to be able to quickly determine the full set of configuration edits that went into the change. This enables confident rollbacks, and the ability to notify parties whose configurations were impacted.
-->

在相关说明中，将配置和生成的应用程序的更改记录到系统是有用的（有时是必需的）。<a id="ref-idm140087953791808"></a>提交新版本配置的简单行为并不总是意味着直接应用配置（稍后将详细介绍）。当在事件响应期间怀疑系统配置更改是罪魁祸首时，能够快速确定更改中的完整配置编辑集是有用的。这使自信回滚，并能够通知配置受影响的各方。

<!-- English original
<a id="ref-safe_configuration_change_application"></a>
-->

<a id="ref-safe_configuration_change_application"></a>

<!-- English original
<a id="sec-15"></a>
-->

<a id="sec-15"></a>

<!-- English original
### Safe Configuration Change Application
-->

### 安全地应用配置变更

<!-- English original
As discussed earlier, configuration is an easy way to make large changes to system functionality, but it is often not unit-tested or even easily testable.<a id="ref-idm140087953788464"></a><a id="ref-idm140087953789936"></a> Since we want to avoid reliability incidents, we should inspect what the safe application of a configuration change means.
-->

如前所述，配置是对系统功能进行大量更改的简单方法，但通常无法进行单元测试，甚至无法轻松测试。<a id="ref-idm140087953788464"></a><a id="ref-idm140087953789936"></a> 由于我们想避免可靠性事件，因此我们应该检查配置更改的安全应用意味着什么。

<!-- English original
For a configuration change to be safe, it must have three main properties:
-->

为了使配置更改安全，它必须具有三个主要属性：

<!-- English original
- The ability to be deployed gradually, avoiding an all-or-nothing change
- The ability to roll back the change if it proves dangerous
- Automatic rollback (or at a minimum, the ability to stop progress) if the change leads to loss of operator control
-->

- 逐步部署的能力，避免全有或全无的变化
- 如果它被证明是危险的，则回滚更改的能力
- 如果更改导致操作员失控，则自动回滚（或至少，停止进度的能力）

<!-- English original
When deploying a new configuration, it is important to avoid a global all-at-once push. Instead, push the new configuration out gradually—doing so allows you to detect issues and abort a problematic push before causing a 100% outage. This is one reason why tools such as Kubernetes use a rolling update strategy<a id="ref-idm140087953776912"></a> for updating software or configuration instead of updating every pod all at once. (See [Chapter 16](16-canarying-releases.md#ref-canarying_releases) for related discussions.)
-->

部署新配置时，避免全局全局推送非常重要。相反，逐步发布新配置——这样做可以让你在导致 100% 中断之前检测到问题并中止有问题的推送。这就是为什么 Kubernetes 等工具使用滚动更新策略 <a id="ref-idm140087953776912"></a> 来更新软件或配置的原因之一，而不是一次更新每个 pod。（参见[第 16](16-canarying-releases.md#ref-canarying_releases)章的相关讨论。）

<!-- English original
The ability to roll back is important for decreasing incident duration. <a id="ref-idm140087953778848"></a>Rolling back the offending configuration can mitigate an outage much more quickly than attempting to patch it with a temporary fix—there is inherently lower confidence that a patch will improve things.
-->

回滚能力对缩短事件持续时间至关重要。<a id="ref-idm140087953778848"></a>回滚引发故障的配置，通常比临时打补丁能更快地止血，因为我们很难事先确定补丁是否真能改善状况。

<!-- English original
> **Note**
>
> In order to be able to roll forward and roll back configuration, it must be hermetic. Configuration that requires external resources that can change outside of its hermetic environment can be very hard to roll back. For example, configuration stored in a version control system that references data on a network filesystem is not hermetic.
-->

> **注意**
>
> 要能发布新配置并在需要时回滚，配置就必须自包含。如果配置依赖可能在受控环境之外发生变化的外部资源，回滚就会非常困难。例如，配置即使纳入了版本控制，只要还引用网络文件系统上的数据，就不具备自包含性。

<!-- English original
Last but not least, the system should be especially careful when handling changes that might lead to sudden loss of operator control. On desktop systems, screen resolution changes often prompt a countdown and reset if a user does not confirm changes. This is because an incorrect monitor setting might prevent the user from reverting the change. Similarly, it is common for system admins to accidentally firewall themselves out of the system that they are currently setting up.
-->

最后但并非最不重要的一点是，在处理可能导致操作员突然失去控制的变化时，系统应特别小心。在桌面系统上，如果用户未确认更改，屏幕分辨率更改通常会提示倒计时并重置。这是因为不正确的监视器设置可能会阻止用户恢复更改。同样，系统管理员通常会意外地将自己防火，从而将自己设置的系统排除在外。

<!-- English original
These principles are not unique to configuration and apply to other methods of changing deployed systems, such as upgrading binaries or pushing new data sets.
-->

这些原理不是配置所独有的，适用于更改部署系统的其他方法，例如升级二进制文件或推送新数据集。

<!-- English original
<a id="ref-conclusion-id00074"></a>
-->

<a id="ref-conclusion-id00074"></a>

<!-- English original
<a id="sec-16"></a>
-->

<a id="sec-16"></a>

<!-- English original
## Conclusion
-->

## 结语

<!-- English original
Trivial configuration<a id="ref-idm140087953771264"></a> changes can impact a production system in dramatic ways, so we need to deliberately design configuration to mitigate these risks. Configuration design carries aspects of both API and UI design and should be purposeful—not just a side effect of system implementation. Separating configuration into philosophy and mechanics helps us gain clarity as we design internal systems, and enables us to scope discussion correctly.
-->

微不足道的配置<a id="ref-idm140087953771264"></a> 变化会以戏剧性的方式影响生产系统，因此我们需要有意设计配置以减轻这些风险。配置设计既有 API 和 UI 设计的各个方面，而且应该是有目的的——而不仅仅是系统实现的副作用。在设计内部系统时，将配置分成哲学和机制有助于我们获得清晰的信息，并使我们能够正确地进行讨论。

<!-- English original
Applying these recommendations takes time and diligence.<a id="ref-idm140087953774688"></a> For an example of how we’ve applied these principles in practice, see the [ACM Queue article on Canary Analysis Service](http://bit.ly/2xyjq9f). When designing this practical internal system, we spent about a month trying to reduce mandatory questions and finding good answers for optional questions. Our efforts created a simple configuration system. Because it was easy to use, it was widely adopted internally. We’ve seen little need for user support—since users can easily understand the system, they can make changes with confidence. Of course, we have not eliminated misconfigurations and user support entirely, nor do we ever expect to.<a id="ref-idm140087953765360"></a>
-->

应用这些建议需要时间和勤奋。<a id="ref-idm140087953774688"></a> 有关我们如何在实践中应用这些原则的示例，请参阅金丝雀分析服务上的 [ACM 队列文章](http://bit.ly/2xyjq9f)。在设计这个实用的内部系统时，我们花了大约一个月的时间试图减少强制性问题并为可选问题找到好的答案。我们的努力创造了一个简单的配置系统。因为使用方便，所以在内部被广泛采用。我们几乎没有看到用户支持的需求——因为用户可以轻松理解系统，他们可以自信地做出改变。当然，我们还没有完全消除错误配置和用户支持，我们也没有想到。<a id="ref-idm140087953765360"></a>

<!-- English original
## Notes
-->

## 注释

<!-- English original
<a id="ref-ch14fn1"></a><sup>[1](#ref-ch14fn1-marker)</sup> Kim Vicente, <em>The Human Factor</em> (New York: Routledge, 2006), 71–6.
-->

<a id="ref-ch14fn1"></a><sup>[1](#ref-ch14fn1-marker)</sup> Kim Vicente，<em>人为因素</em>（纽约：Routledge，2006），71-6。

<!-- English original
<a id="ref-ch14fn2"></a><sup>[2](#ref-ch14fn2-marker)</sup> While clearly a hyperbole, a [Reddit thread about the worst volume control interface](http://bit.ly/2J6JA8F) can provide insight into the difference between good and bad mechanics of answering the same question, “What should the volume be?”
-->

<a id="ref-ch14fn2"></a><sup>[2](#ref-ch14fn2-marker)</sup> 虽然显然是夸张的，但 [关于最差音量控制接口的 reddit 线程](http://bit.ly/2J6JA8F) 可以深入了解回答相同问题的好机制和坏问题，“音量应该是多少？”

<!-- English original
<a id="ref-ch14fn3"></a><sup>[3](#ref-ch14fn3-marker)</sup> Full text: [<em>http://www.dangoldstein.com/papers/DefaultsScience.pdf</em>](http://www.dangoldstein.com/papers/DefaultsScience.pdf).
-->

<a id="ref-ch14fn3"></a><sup>[3](#ref-ch14fn3-marker)</sup> 全文：[<em>http://www.dangoldstein.com/papers/DefaultsScience.pdf</em>](http://www.dangoldstein.com/papers/DefaultsScience.pdf)。

<!-- English original
<a id="ref-ch14fn4"></a><sup>[4](#ref-ch14fn4-marker)</sup> Jsonnet is used to compile into Kubernetes YAML, providing a real-world illustration for this parallel. See [<em>http://ksonnet.heptio.com/</em>](http://ksonnet.heptio.com/).
-->

<a id="ref-ch14fn4"></a><sup>[4](#ref-ch14fn4-marker)</sup> Jsonnet 用于编译为 Kubernetes YAML，为这个并行提供了一个真实的插图。见 [<em>http://ksonnet.heptio.com/</em>](http://ksonnet.heptio.com/)。

<!-- English original
<a id="ref-ch14fn5"></a><sup>[5](#ref-ch14fn5-marker)</sup> This can be useful when an organization performs migrations to new technologies, integrates acquisitions, or focuses on shared infrastructure but otherwise has divergent development and system management practices.
-->

<a id="ref-ch14fn5"></a><sup>[5](#ref-ch14fn5-marker)</sup> 当一个组织执行迁移到新技术、整合收购或专注于共享基础设施但有不同的开发和系统管理实践时，这可能很有用。

<!-- English original
<a id="ref-ch14fn6"></a><sup>[6](#ref-ch14fn6-marker)</sup> There are various practical ways to automate compiling a new configuration into raw data. For example, if you store your configuration in a version control system, a post-commit hook can facilitate this. Alternatively, a periodic update process can perform this, at the cost of some delay.
-->

<a id="ref-ch14fn6"></a><sup>[6](#ref-ch14fn6-marker)</sup> 有多种实用方法可以将新配置自动编译为原始数据。例如，如果你将配置存储在版本控制系统中，则提交后挂钩可以促进这一点。或者，周期性更新过程可以以一些延迟为代价执行此操作。

<!-- English original
<a id="ref-ch14fn7"></a><sup>[7](#ref-ch14fn7-marker)</sup> Although C++ is unlikely to be used for configuration, [clang-format](http://bit.ly/2swrrG0) nicely demonstrates that even a language more complex than most languages used for configuration can in fact be fully autoformatted.
-->

<a id="ref-ch14fn7"></a><sup>[7](#ref-ch14fn7-marker)</sup> 尽管 C++ 不太可能用于配置，但 [clang-format](http://bit.ly/2swrrG0) 很好地证明了即使是比用于配置的大多数语言更复杂的语言实际上也可以完全自动格式化。

<!-- English original
<a id="ref-ch14fn8"></a><sup>[8](#ref-ch14fn8-marker)</sup> In very large organizations, it is also useful to be able to annotate pieces of a broadly reused configuration that has been deprecated. When a replacement is available, automatic rewriting tools facilitate centralized changes, helping to avoid legacy issues.
-->

<a id="ref-ch14fn8"></a><sup>[8](#ref-ch14fn8-marker)</sup> 在非常大的组织中，能够对已弃用的广泛重复使用的配置进行注释也是很有用的。当更换可用时，自动重写工具便于集中式更改，有助于避免遗留问题。
