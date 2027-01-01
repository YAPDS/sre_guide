{
  "title": "第 16 章 金丝雀发布",
  "heading": "第 16 章 金丝雀发布",
  "weight": 25,
  "translationKey": "sre-workbook/16-canarying-releases",
  "source": "https://learning.oreilly.com/library/view/the-site-reliability/9781492029496/ch16.html",
  "previous": "15-configuration-specifics",
  "following": "17-00-part-iii-processes"
}

> **机器翻译**：本页为机器翻译初稿，部分内容已校订。

<!-- English original
# Chapter 16. Canarying Releases
-->

<!-- English original
<a id="ref-canarying_releases"></a>
-->

<a id="ref-canarying_releases"></a>

<!-- English original
<em>By Alec Warner and Štěpán Davidovič<br> with Alex Hidalgo, Betsy Beyer, Kyle Smith, and Matt Duftler</em>
-->

<em>作者：Alec Warner and Štěpán Davidovič<br> 协作：Alex Hidalgo, Betsy Beyer, Kyle Smith, and Matt Duftler</em>

<!-- English original
<em>Release engineering</em> is a term we use to describe all the processes and artifacts related to getting code from a repository into a running production system.<a id="ref-ix_canrel"></a><a id="ref-idm140087953365040"></a> Automating releases can help avoid many of the traditional pitfalls associated with release engineering: the toil of repetitive and manual tasks, the inconsistency of a nonautomated process, the inability of knowing the exact state of a rollout, and the difficulty of rolling back. <a id="ref-idm140087953364032"></a>The automation of release engineering has been well covered in other literature—for example, books on continuous integration and continuous delivery (CI/CD).<sup><a id="ref-ch16fn1-marker"></a>[1](#ref-ch16fn1)</sup>
-->

<em>发布工程</em> 是我们用来描述与从存储库获取代码到正在运行的生产系统相关的所有过程和工件的术语。<a id="ref-ix_canrel"></a><a id="ref-idm140087953365040"></a> 自动化发布可以帮助避免与发布工程相关的许多传统陷阱：重复和手动任务的重构、非自动化过程的不一致、无法知道发布的确切状态以及回滚的困难。<a id="ref-idm140087953364032"></a>其他文献中很好地涵盖了释放工程的自动化——例如，关于持续集成和持续交付的书籍（CI/CD）。<sup><a id="ref-ch16fn1-marker"></a>[1](#ref-ch16fn1)</sup>

<!-- English original
We define <em>canarying</em> as a partial and time-limited deployment of a change in a service and its evaluation. This evaluation helps us decide whether or not to proceed with the rollout. The part of the service that receives the change is “the canary,” and the remainder of the service is “the control.” The logic underpinning this approach is that usually the canary deployment is performed on a <em>much</em> smaller subset of production, or affects a much smaller subset of the user base than the control portion. Canarying is effectively an A/B testing process.<a id="ref-idm140087953358016"></a>
-->

我们把<em>金丝雀发布</em>定义为在限定时间内只对部分服务实例部署变更，并评估变更的效果。评估结果帮助我们决定是否继续发布。应用变更的部分称为“金丝雀组”，其余部分称为“对照组”。采用这种方法的依据是，金丝雀组通常只占生产环境中<em>很小</em>的一部分，或者影响的用户远少于对照组。金丝雀发布实质上是一种 A/B 测试。<a id="ref-idm140087953358016"></a>

<!-- English original
We’ll first cover the basics of release engineering and the benefits of automating releases to establish a shared vocabulary.
-->

我们将首先介绍发布工程的基础知识以及自动化发布以建立共享词汇的好处。

<!-- English original
<a id="ref-release_engineering_principles"></a>
-->

<a id="ref-release_engineering_principles"></a>

<!-- English original
<a id="sec-1"></a>
-->

<a id="sec-1"></a>

<!-- English original
## Release Engineering Principles
-->

## 发布工程原则

<!-- English original
The basic principles of release engineering <a id="ref-ix_relengr"></a>are as <a id="ref-ix_canrelreprin"></a>follows:
-->

释放工程的基本原理<a id="ref-ix_relengr"></a>如下<a id="ref-ix_canrelreprin"></a>如下：

<!-- English original
**Reproducible builds**
-->

**可重复的构建**

<!-- English original
The build system should be able to take the build inputs (source code, assets, and so on) and produce repeatable artifacts. <a id="ref-idm140087953345888"></a>The code built from the same inputs last week should produce the same output this week.
-->

构建系统应该能够获取构建输入（源代码、资产等）并产生可重复的工件。<a id="ref-idm140087953345888"></a>上周由相同输入构建的代码应该在本周产生相同的输出。

<!-- English original
**Automated builds**
-->

**自动化构建**

<!-- English original
Once code is checked in, automation should produce build artifacts and upload them to a storage system.<a id="ref-idm140087953340976"></a>
-->

签入代码后，自动化应生成构建工件并将其上传到存储系统。<a id="ref-idm140087953340976"></a>

<!-- English original
**Automated tests**
-->

**自动化测试**

<!-- English original
Once the automated build system builds artifacts, a test suite of some kind should ensure they function.<a id="ref-idm140087953340464"></a>
-->

一旦自动化构建系统构建了工件，某种测试套件就应该确保它们的功能。<a id="ref-idm140087953340464"></a>

<!-- English original
**Automated deployments**
-->

**自动化部署**

<!-- English original
Deployments should be performed by computers, not humans.<a id="ref-idm140087953336496"></a>
-->

部署应该由计算机而不是人类执行。<a id="ref-idm140087953336496"></a>

<!-- English original
**Small deployments**
-->

**小部署**

<!-- English original
Build artifacts should contain small, self-contained changes.<a id="ref-idm140087953333696"></a>
-->

构建工件应包含小的、自包含的更改。<a id="ref-idm140087953333696"></a>

<!-- English original
These principles provide specific benefits to operators:
-->

这些原则为运营商提供了具体的好处：

<!-- English original
- Reducing operational load on engineers by removing manual and repetitive tasks.<a id="ref-idm140087953330336"></a>
- Enforcing peer review and version control, since automation is generally code-based.
- Establishing consistent, repeatable, automated processes, resulting in fewer mistakes.
- Enabling monitoring of the release pipeline, allowing for measurement and continuous improvement <a id="ref-idm140087953324048"></a>by addressing questions like:

  - How long does it take a release to reach production?
  - How often are releases successful? A successful release is a release made available to customers with no severe defects or SLO violations.
  - What changes can be made to catch defects as early in the pipeline as possible?
  - Which steps can be parallelized or further optimized?
-->

- 通过移除手动和重复性任务来减少工程师的操作负荷。<a id="ref-idm140087953330336"></a>
- 执行同行评审和版本控制，因为自动化通常是基于代码的。
- 建立一致的、可重复的、自动化的流程，从而减少错误。
- 支持对发布流水线进行监控，通过解决以下问题来实现测量和持续改进 <a id="ref-idm140087953324048"></a>：

  - 发布需要多长时间才能实现生产？
  - 发布成功的频率是多少？成功发布是向没有严重缺陷或 SLO 违规的客户提供的版本。
  - 可以进行哪些更改以尽早发现缺陷？
  - 哪些步骤可以并行化或进一步优化？

<!-- English original
CI/CD coupled with release automation <a id="ref-idm140087953318080"></a>can deliver continuous improvements to the development cycle, as shown in [Figure 16-1](#ref-virtuous_cycle_of_cisoliduscd). When releases are automated, you can release more often. For software with a nontrivial rate of change, releasing more often means fewer changes are bundled in any given release artifact. Smaller, self-contained release artifacts make it cheaper and easier to roll back any given release artifact in the event of a bug. Quicker release cadences mean that bug fixes reach users faster.
-->

CI/CD 与发布自动化 <a id="ref-idm140087953318080"></a> 相结合，可以持续改进开发周期，如 [图 16-1](#ref-virtuous_cycle_of_cisoliduscd) 所示。当版本自动化时，你可以更频繁地发布。对于具有非平凡变化率的软件，发布更频繁意味着在任何给定的发布工件中捆绑的更改较少。更小的、自包含的释放工件使其在发生错误时更便宜、更容易回滚任何给定的释放工件。更快的发布节奏意味着错误修复更快地到达用户。

<!-- English original
<a id="ref-virtuous_cycle_of_cisoliduscd"></a>
-->

<a id="ref-virtuous_cycle_of_cisoliduscd"></a>

<!-- English original
![The virtuous cycle of CI/CD](assets/tsrw_1601.png)
-->

![CI/CD 的良性循环](assets/tsrw_1601.png)

<!-- English original
<em>Figure 16-1. The virtuous cycle of CI/CD</em>
-->

<em>图 16-1　CI/CD 的良性循环</em>

<!-- English original
<a id="ref-balancing_release_velocity_and_reliabilit"></a>
-->

<a id="ref-balancing_release_velocity_and_reliabilit"></a>

<!-- English original
<a id="sec-2"></a>
-->

<a id="sec-2"></a>

<!-- English original
## Balancing Release Velocity and Reliability
-->

## 平衡发布速度与可靠性

<!-- English original
Release velocity (hereafter called “shipping”) and <a id="ref-idm140087953311248"></a>reliability<a id="ref-idm140087953311616"></a> are often treated as opposing goals.<a id="ref-idm140087953307920"></a><a id="ref-idm140087953306512"></a> The business wants to ship new features and product improvements as quickly as possible with 100% reliability! While that goal is not achievable (as 100% is never the right target for reliability; see [Chapter 2](02-implementing-slos.md#ref-implementing_slos)), it is possible to ship as quickly as possible while meeting specific reliability goals for a given product.
-->

释放速度（以下称为“运输”）和 <a id="ref-idm140087953311248"></a> 可靠性<a id="ref-idm140087953311616"></a> 通常被视为相反的目标。<a id="ref-idm140087953307920"></a><a id="ref-idm140087953306512"></a> 该企业希望以 100% 的可靠性尽快发布新功能和产品改进！虽然该目标无法实现（因为 100% 永远不是可靠性的正确目标；参见 [第 2](02-implementing-slos.md#ref-implementing_slos) 章），但在满足特定产品的特定可靠性目标的同时，可以尽快发货。

<!-- English original
The first step toward this goal is understanding the impact of shipping on software reliability. In Google’s experience, a majority of incidents are triggered by binary or configuration pushes (see [Appendix C](appendix-c-results-of-postmortem-analysis.md#ref-results_of_postmortem_analysis)). Many kinds of software changes can result in a system failure—for example, changes in the behavior of an underlying component, changes in the behavior of a dependency (such as an API), or a change in configuration like DNS.
-->

实现这一目标的第一步是了解运输对软件可靠性的影响。根据 Google 的经验，大多数事件都是由二进制或配置推送触发的（参见 [附录 C](appendix-c-results-of-postmortem-analysis.md#ref-results_of_postmortem_analysis)）。许多类型的软件更改都可能导致系统故障——例如，底层组件的行为发生变化、依赖项行为的变化（例如 API），或者像 DNS 这样的配置更改。

<!-- English original
Despite the risk inherent in making changes to software, these changes—bug fixes, security patches, and new features—are necessary for the business to succeed. Instead of advocating against change, you can use the concept of SLOs and error budgets to measure the impact of releases on your reliability. Your goal should be to ship software as quickly as possible while meeting the reliability targets your users expect. The following section discusses how you can use a canary process to achieve these goals.
-->

尽管对软件进行更改具有固有的风险，但这些更改（错误修复、安全补丁和新功能）对于企业成功是必要的。你可以使用 SLO 和错误预算的概念来衡量发布对可靠性的影响，而不是倡导改变。你的目标应该是尽快交付软件，同时满足用户期望的可靠性目标。以下部分讨论如何使用金丝雀流程来实现这些目标。

<!-- English original
> <a id="ref-separating_components_that_change_at_diff"></a>
>
> **Separating Components That Change at Different Rates**
>
> Your services are composed of multiple components with different rates of change: binaries or code, environments such as JVM, kernel/OS, libraries, service config or flags, feature/experiment config, and user config.<a id="ref-idm140087953300992"></a><a id="ref-idm140087953295456"></a> If you have only one way to deploy changes, actually allowing these components to change independently may be difficult.
>
> Feature flag or experiment frameworks like [Gertrude](http://bit.ly/2H9ofW9), [Feature](http://bit.ly/2LNpu0B), and [PlanOut](https://sreworkbook.page.link/XfKZ) allow you to separate feature launches from binary releases.<a id="ref-idm140087953290336"></a> If a binary release includes multiple features, you can enable them one at a time by changing the experiment configuration. That way, you don’t have to batch all of these changes into one big change or perform an individual release for each feature. More importantly, if only some of the new features don’t behave as expected, you can selectively disable those features until the next build/release cycle can deploy a new binary.
>
> You can apply the principles of feature flags/experiments to any type of change to your service, not just software releases.
-->

> <a id="ref-separating_components_that_change_at_diff"></a>
>
> **分隔不同速率变化的组件**
>
> 你的服务由多个具有不同变化率的组件组成：二进制文件或代码、JVM、内核/操作系统、库、服务配置或标志、功能/实验配置和用户配置等环境。<a id="ref-idm140087953300992"></a><a id="ref-idm140087953295456"></a> 如果你只有一种方法来部署更改，那么实际上允许这些组件独立更改可能很困难。
>
> 功能标志或实验框架，如 [Gertrude](http://bit.ly/2H9ofW9)、[Feature](http://bit.ly/2LNpu0B) 和 [PLANOUT](https://sreworkbook.page.link/XfKZ) 允许你将功能启动与二进制版本分开。<a id="ref-idm140087953290336"></a> 如果二进制版本包含多个功能，你可以通过更改实验配置一次启用它们。这样，你不必将所有这些更改批量批量更改为一项重大更改或对每个功能执行单独的版本。更重要的是，如果只有一些新功能没有按预期运行，你可以选择性地禁用这些功能，直到下一个构建/发布周期可以部署新的二进制文件。
>
> 你可以将功能标志/实验的原理应用于你的服务的任何类型的更改，而不仅仅是软件版本。

<!-- English original
<a id="ref-what_is_canaryingquestion_mark"></a>
-->

<a id="ref-what_is_canaryingquestion_mark"></a>

<!-- English original
<a id="sec-3"></a>
-->

<a id="sec-3"></a>

<!-- English original
## What Is Canarying?
-->

## 什么是金丝雀发布？

<!-- English original
The term <em>canarying</em> refers to the [practice of bringing canaries into coal mines to determine if the mine is safe for humans](http://bit.ly/2kIwYWw). Because the birds are smaller and breathe faster than humans, they are intoxicated by dangerous gases faster than their human handlers.<a id="ref-idm140087953285744"></a>
-->

术语 <em>金丝雀部署</em>是指将金丝雀带入煤矿的[实践，以确定该矿是否对人类安全](http://bit.ly/2kIwYWw)。因为这些鸟比人类更小，呼吸更快，它们比人类的处理者更快地被危险气体陶醉。<a id="ref-idm140087953285744"></a>

<!-- English original
Even if your release pipeline is fully automated, you won’t be able to detect all release-related defects until real traffic is hitting the service. By the time a release is ready to be deployed to production, your testing strategy should instill reasonable confidence that the release is safe and works as intended. However, your test environments aren’t 100% identical to production, and your tests probably don’t cover 100% of possible scenarios. Some defects will reach production. If a release deploys instantly everywhere, any defects will deploy in the same way.
-->

即使你的发布流水线是完全自动化的，在真正的流量到达服务之前，你也无法检测到所有与发布相关的缺陷。当发布准备好部署到生产环境时，你的测试策略应该会对发布的安全性和按预期工作灌输合理的信心。但是，你的测试环境与生产的 100% 相同，你的测试可能不会涵盖 100% 的可能场景。一些缺陷将达到生产。如果一个版本立即部署到任何地方，任何缺陷都将以同样的方式部署。

<!-- English original
This scenario might be acceptable if you can detect and resolve the defects quickly. However, you have a safer alternative: initially expose just some of your production traffic to the new release using a canary. Canarying allows the deployment pipeline to detect defects as quickly as possible with as little impact to your service as possible.
-->

如果你可以快速检测并解决缺陷，这种情况可能是可以接受的。但是，你有一个更安全的替代方案：最初使用金丝雀将部分生产流量暴露给新版本。金丝雀部署允许部署流水线尽可能快地检测缺陷，而对你的服务影响尽可能小。

<!-- English original
<a id="ref-release_engineering_and_canarying"></a>
-->

<a id="ref-release_engineering_and_canarying"></a>

<!-- English original
<a id="sec-4"></a>
-->

<a id="sec-4"></a>

<!-- English original
## Release Engineering and Canarying
-->

## 发布工程与金丝雀发布

<!-- English original
When deploying a new version of a system or its key components (such as configuration or data), we bundle changes—changes that typically have not been exposed to real-world inputs, such as user-facing traffic or batch processing of user-supplied data.<a id="ref-idm140087953286464"></a><a id="ref-idm140087953279904"></a> Changes bring new features and capabilities, but they also bring risk that is exposed at the time of deployment. Our goal is to mitigate this risk by testing each change on a small portion of traffic to gain confidence that it has no ill effects. We will discuss evaluation processes later in this chapter.
-->

当部署系统的新版本或其关键组件（例如配置或数据）时，我们捆绑了通常未公开的更改，这些更改通常未暴露给真实世界的输入，例如面向用户的流量或用户提供的数据的批处理。<a id="ref-idm140087953286464"></a><a id="ref-idm140087953279904"></a> 更改带来了新的功能和功能，但它们也带来了在部署时暴露的风险。我们的目标是通过在一小部分流量上测试每个变化来降低这种风险，以获得对它没有不良影响的信心。我们将在本章后面讨论评估过程。

<!-- English original
The canary process also lets us gain confidence in our change as we expose it to larger and larger amounts of traffic. Introducing the change to actual production traffic also enables us to identify problems that might not be visible in testing frameworks like unit testing or load testing, which are often more artificial.
-->

金丝雀流程还让我们在将其暴露给越来越多的流量时对我们的变化充满信心。将更改引入实际生产流量还使我们能够识别在测试框架中可能不可见的问题，例如单元测试或负载测试，这些问题通常是人为的。

<!-- English original
We will examine the process of canarying and its evaluation using a worked example, while steering clear of a deep dive into statistics. Instead, we focus on the process as a whole and typical practical considerations. We use a simple application on App Engine to illustrate various aspects of the rollout.
-->

我们将使用一个工作示例来检查金丝雀部署的过程及其评估，同时避免深入研究统计数据。相反，我们专注于整个过程和典型的实际考虑因素。我们在 App Engine 上使用一个简单的应用程序来说明发布的各个方面。

<!-- English original
<a id="ref-requirements_of_a_canary_process"></a>
-->

<a id="ref-requirements_of_a_canary_process"></a>

<!-- English original
<a id="sec-5"></a>
-->

<a id="sec-5"></a>

<!-- English original
### Requirements of a Canary Process
-->

### 金丝雀发布流程的要求

<!-- English original
Canarying for a given service requires <a id="ref-idm140087953270848"></a>specific capabilities:
-->

给定服务的金丝雀部署需要 <a id="ref-idm140087953270848"></a> 特定功能：

<!-- English original
- A method to deploy the canary change to a subset of the population of the service.<sup><a id="ref-ch16fn2-marker"></a>[2](#ref-ch16fn2)</sup>
- An evaluation process to evaluate if the canaried change is “good” or “bad.”
- Integration of the canary evaluations into the release process.
-->

- 一种将金丝雀更改部署到服务人口的子集的方法。<sup><a id="ref-ch16fn2-marker"></a>[2](#ref-ch16fn2)</sup>
- 一个评估过程，用于评估 Canary 的变化是“好”还是“坏”。
- 将金丝雀评估集成到发布过程中。

<!-- English original
Ultimately, the canary process demonstrates value when canaries detect bad release candidates with high confidence, and identify good releases without false positives.
-->

最终，当金丝雀以高置信度检测到不良释放候选者并识别出没有误报的良好释放时，金丝雀过程证明了价值。

<!-- English original
<a id="ref-our_example_setup"></a>
-->

<a id="ref-our_example_setup"></a>

<!-- English original
<a id="sec-6"></a>
-->

<a id="sec-6"></a>

<!-- English original
### Our Example Setup
-->

### 示例环境

<!-- English original
We’ll use a simple frontend web service application to illustrate some canarying concepts. <a id="ref-idm140087953261504"></a>The application offers an HTTP-based API that consumers can use to manipulate various data (simple information like the price of a product). The example application has some tunable parameters that we can use to simulate various production symptoms, to be evaluated by the canary process. For example, we can make the application return errors for 20% of requests, or we can stipulate that 5% of requests take at least two seconds.
-->

我们将使用一个简单的前端 Web 服务应用程序来说明一些金丝雀部署概念。<a id="ref-idm140087953261504"></a>该应用程序提供了一个基于 HTTP 的 API，消费者可以使用它来处理各种数据（简单的信息，例如产品的价格）。示例应用程序有一些可调参数，我们可以使用这些参数来模拟各种生产症状，以通过金丝雀工艺进行评估。例如，我们可以对 20% 的请求进行应用程序返回错误，或者我们可以规定 5% 的请求至少需要两秒钟。

<!-- English original
We illustrate the canary process using an application deployed on Google App Engine, but the principles apply to any environment. While the example application is fairly contrived, in real-world scenarios, similar applications share common signals with our example that can be used in a canary process.
-->

我们使用部署在 Google App Engine 上的应用程序来说明金丝雀流程，但这些原则适用于任何环境。虽然示例应用程序是相当人为的，但在现实世界中，类似的应用程序与我们的示例共享共同信号，这些示例可以在金丝雀过程中使用。

<!-- English original
Our example service has two potential versions: <em>live</em> and <em>release candidate</em>. The live version is the version currently deployed in production, and the release candidate is a newly built version. <a id="ref-idm140087953255424"></a><a id="ref-idm140087953260736"></a>We use these versions to illustrate various rollout concepts and how to implement canaries to make the rollout process safer.
-->

我们的示例服务有两个潜在版本：<em>Live</em> 和 <em>Release Candidate</em>。实时版本是当前部署在生产中的版本，候选版本是新构建的版本。<a id="ref-idm140087953255424"></a><a id="ref-idm140087953260736"></a>我们使用这些版本来说明各种发布概念以及如何实现金丝雀以使发布过程更安全。

<!-- English original
<a id="ref-roll_forward_deployment_versus_a_simple_c"></a>
-->

<a id="ref-roll_forward_deployment_versus_a_simple_c"></a>

<!-- English original
<a id="sec-7"></a>
-->

<a id="sec-7"></a>

<!-- English original
## A Roll Forward Deployment Versus a Simple Canary Deployment
-->

## 对比前向部署和简单的金丝雀部署

<!-- English original
Let’s first look at a deployment with no canary process, so we can later compare it to a canaried deployment in terms of error budget savings and general impact when a breakage occurs. <a id="ref-ix_canrelrollfwd"></a><a id="ref-ix_rollfwd"></a><a id="ref-ix_deployrfcan"></a>Our deployment process features a development environment. Once we feel the code is working in the development environment, we deploy that version in the production environment.
-->

让我们先来看看没有金丝雀流程的部署，以便稍后我们可以将其与金丝雀 ed 部署进行比较，以节省错误预算和发生损坏时的一般影响。<a id="ref-ix_canrelrollfwd"></a><a id="ref-ix_rollfwd"></a><a id="ref-ix_deployrfcan"></a>我们的部署流程具有开发环境。一旦我们感觉到代码在开发环境中工作，我们就会在生产环境中部署该版本。

<!-- English original
Shortly after our deployment, our monitoring starts reporting a high rate of errors (see [Figure 16-2](#ref-high_rate_of_errors_after_deployment), where we intentionally configured our sample application to fail 20% of requests to simulate a defect in the example service). For the sake of this example, let’s say that our deployment process doesn’t provide us the option to roll back to a previously known good configuration. Our best option to fix the errors is to find defects in the production version, patch them, and deploy a new version during the outage. This course of action will almost certainly prolong the user impact of the bug.
-->

部署后不久，我们的监控开始报告高错误率（参见 [图 16-2](#ref-high_rate_of_errors_after_deployment)，其中我们有意将示例应用程序配置为失败 20% 的请求以模拟示例服务中的缺陷）。为了这个例子，假设我们的部署过程没有为我们提供回滚到以前已知的良好配置的选项。修复错误的最佳选择是在生产版本中查找缺陷，修补它们，并在中断期间部署新版本。这种做法几乎肯定会延长用户对错误的影响。

<!-- English original
<a id="ref-high_rate_of_errors_after_deployment"></a>
-->

<a id="ref-high_rate_of_errors_after_deployment"></a>

<!-- English original
![High rate of errors after deployment](assets/tsrw_1602.png)
-->

![部署后的高错误率](assets/tsrw_1602.png)

<!-- English original
<em>Figure 16-2. High rate of errors after deployment</em>
-->

<em>图 16-2　部署后的高错误率</em>

<!-- English original
To improve upon this initial deployment process, we can utilize canaries in our rollout strategy to reduce the impact of a bad code push. Instead of deploying to production all at once, we need a way to create a small segment of production that runs our release candidate. Then we can send a small portion of the traffic to that segment of production (the canary) and compare it against the other segment (the control). Using this method, we can spot defects in the release candidate before all of production is affected.
-->

为了改进这个初始部署过程，我们可以在发布策略中利用金丝雀来减少不良代码推送的影响。我们需要一种方法来创建运行我们的发布候选的一小部分生产的方法，而不是一次全部部署到生产环境中。然后，我们可以将一小部分流量发送到该生产部分（金丝雀），并将其与其他部分（控件）进行比较。使用这种方法，我们可以在所有生产受到影响之前发现候选版本中的缺陷。

<!-- English original
The simple canary deployment in our App Engine example [splits traffic](http://bit.ly/2syNcVx) between specific labeled versions of our application. You can split traffic using App Engine, or any number of other methods, such as backend weights on a load balancer, proxy configurations, or round-robin DNS records.
-->

我们的 App Engine 示例 [中的简单金丝雀部署在我们应用程序的特定标记版本之间拆分了流量](http://bit.ly/2syNcVx)。你可以使用 App Engine 或任意数量的其他方法（例如负载均衡器上的后端权重、代理配置或循环 DNS 记录）拆分流量。

<!-- English original
[Figure 16-3](#ref-error_rate_of_canary_deploymentsemicolon) shows that the impact of the change is greatly reduced when we use a canary; in fact, the errors are barely visible! This raises an interesting issue: the canary evaluation is difficult to see and track compared to the overall traffic trend.
-->

[图 16-3](#ref-error_rate_of_canary_deploymentsemicolon) 表明，当我们使用金丝雀时，变化的影响大大减少；事实上，这些错误几乎看不到！这提出了一个有趣的问题：与整体流量趋势相比，金丝雀的评估很难看到和跟踪。

<!-- English original
<a id="ref-error_rate_of_canary_deploymentsemicolon"></a>
-->

<a id="ref-error_rate_of_canary_deploymentsemicolon"></a>

<!-- English original
![Error rate of canary deployment; because the canary population is a small subset of production, the overall error rate is reduced](assets/tsrw_1603.png)
-->

![金丝雀部署错误率；因为金丝雀种群是一个小的生产子集，所以总的错误率降低了](assets/tsrw_1603.png)

<!-- English original
<em>Figure 16-3. Error rate of canary deployment; because the canary population is a small subset of production, the overall error rate is reduced</em>
-->

<em>图 16-3　金丝雀部署错误率；因为金丝雀种群是一个小的生产子集，所以总的错误率降低了</em>

<!-- English original
To get a clearer picture of the errors we need to track at a reasonable scale, we can look at our key metric (HTTP response codes) by App Engine application version, as shown in [Figure 16-4](#ref-http_response_codes_by_app_engine_version). When we look at per-version breakdown, we can plainly see the errors the new version introduces. We can also observe from [Figure 16-4](#ref-http_response_codes_by_app_engine_version) that the live version is serving very few errors.
-->

为了更清楚地了解我们需要以合理的规模跟踪错误，我们可以通过 App Engine 应用程序版本查看我们的关键指标（HTTP 响应代码），如 [图 16-4](#ref-http_response_codes_by_app_engine_version) 所示。当我们查看每个版本的细分时，我们可以清楚地看到新版本引入的错误。我们还可以从 [图 16-4](#ref-http_response_codes_by_app_engine_version) 中观察到，实时版本服务的错误很少。

<!-- English original
We can now tune our deployment to automatically react based on the HTTP error rate by App Engine version. If the error rate of the canary metric is too far from the control error rate, this signals the canary deployment is “bad.” In response, we should pause and roll back the deployment, or perhaps contact a human to help troubleshoot the issue. If the error ratios are similar, we can proceed with the deployment as normal. In the case of [Figure 16-4](#ref-http_response_codes_by_app_engine_version), our canary deployment is clearly bad and we should roll it back.
-->

我们现在可以根据 App Engine 版本调整部署以自动响应 HTTP 错误率。如果金丝雀度量的错误率与控制错误率相差太远，则表明金丝雀部署“不好”。作为回应，我们应该暂停并回滚部署，或者联系人员以帮助解决问题。如果错误比率相似，我们可以正常进行部署。在 [图 16-4](#ref-http_response_codes_by_app_engine_version) 的情况下，我们的金丝雀部署显然很糟糕，我们应该将其回滚。

<!-- English original
<a id="ref-http_response_codes_by_app_engine_version"></a>
-->

<a id="ref-http_response_codes_by_app_engine_version"></a>

<!-- English original
![HTTP response codes by App Engine version; the release candidate serves the vast majority of the errors, while the live version produces a low number of errors at a steady state (note: the graph uses a base-10 log scale)](assets/tsrw_1604.png)
-->

![App Engine 版本的 HTTP 响应代码；发布候选版本服务于绝大多数错误，而实时版本在稳态下产生少量错误（注意：图表使用 base-10 对数刻度）](assets/tsrw_1604.png)

<!-- English original
<em>Figure 16-4. HTTP response codes by App Engine version; the release candidate serves the vast majority of the errors, while the live version produces a low number of errors at a steady state (note: the graph uses a base-10 log scale)</em>
-->

<em>图 16-4　App Engine 版本的 HTTP 响应代码；发布候选版本服务于绝大多数错误，而实时版本在稳态下产生少量错误（注意：图表使用 base-10 对数刻度）</em>

<!-- English original
<a id="ref-canary_implementation"></a>
-->

<a id="ref-canary_implementation"></a>

<!-- English original
<a id="sec-8"></a>
-->

<a id="sec-8"></a>

<!-- English original
## Canary Implementation
-->

## 实现金丝雀发布

<!-- English original
Now that we’ve seen <a id="ref-idm140087953233200"></a>a fairly <a id="ref-idm140087953231360"></a>trivial canary <a id="ref-idm140087953226208"></a>deployment implementation, let’s dig deeper into the parameters that we need to understand for a successful canary process.<a id="ref-ix_canrelimpl"></a>
-->

既然我们已经看到了 <a id="ref-idm140087953233200"></a> 一个相当 <a id="ref-idm140087953231360"></a> 微不足道的金丝雀 <a id="ref-idm140087953226208"></a>部署实现，让我们深入研究成功的金丝雀流程所需的参数。<a id="ref-ix_canrelimpl"></a>

<!-- English original
<a id="ref-minimizing_risk_to_slos_and_the_error_bud"></a>
-->

<a id="ref-minimizing_risk_to_slos_and_the_error_bud"></a>

<!-- English original
<a id="sec-9"></a>
-->

<a id="sec-9"></a>

<!-- English original
### Minimizing Risk to SLOs and the Error Budget
-->

### 尽量降低违反 SLO 和耗尽错误预算的风险

<!-- English original
[Chapter 2](02-implementing-slos.md#ref-implementing_slos) discusses how SLOs reflect business requirements around service availability. <a id="ref-idm140087953217872"></a><a id="ref-idm140087953218896"></a>These requirements also apply to canary implementations. The canary process risks only a small fragment of our error budget, which is limited by time and the size of the canary population.
-->

[第 2 章](02-implementing-slos.md#ref-implementing_slos) 讨论了 SLO 如何反映围绕服务可用性的业务需求。<a id="ref-idm140087953217872"></a><a id="ref-idm140087953218896"></a>这些要求也适用于金丝雀的实现。金丝雀工艺仅面临我们错误预算的一小部分的风险，该预算受时间和金丝雀种群规模的限制。

<!-- English original
Global deployment can place the SLO at risk fairly quickly. If we deploy the candidate from our trivial example, we would risk failing 20% of requests.<a id="ref-idm140087953212736"></a> If we instead use a canary population of 5%, we serve 20% errors for 5% of traffic, resulting in a 1% overall error rate (as seen earlier in [Figure 16-3](#ref-error_rate_of_canary_deploymentsemicolon)). This strategy allows us to conserve our error budget—impact on the budget is directly proportional to the amount of traffic exposed to defects. We can assume that detection and rollback take about the same time for both the naive deployment and the canary deployment, but when we integrate a canary process into our deployment, we learn valuable information about our new version at a much lower cost to our system.
-->

全球部署可以相当快地将 SLO 置于危险之中。如果我们从琐碎的例子中部署候选人，我们将面临 20% 的请求失败的风险。<a id="ref-idm140087953212736"></a> 如果我们改用 5% 的金丝雀种群，我们会为 5% 的流量提供 20% 的错误，从而导致 1% 的总体错误率（如前面在 [图 16-3](#ref-error_rate_of_canary_deploymentsemicolon) 中所见）。这种策略允许我们节省错误预算——对预算的影响与暴露于缺陷的流量成正比。我们可以假设检测和回滚对于天真的部署和金丝雀部署都需要大约相同的时间，但是当我们将金丝雀流程集成到部署中时，我们会以更低的成本学习有关新版本的有价值信息。

<!-- English original
This is a very simple model that assumes uniform load.<a id="ref-idm140087953211168"></a> It also assumes that we can spend our entire error budget (beyond what we’ve already included in the organic measurement of current availability) on canaries. Rather than <em>actual</em> availability, here we consider only unavailability introduced by new releases. Our model also assumes a 100% failure rate because this is a worst-case scenario.<sup><a id="ref-ch16fn3-marker"></a>[3](#ref-ch16fn3)</sup> It is likely that defects in the canary deployment will not affect 100% of system usage. We also allow overall system availability to go below SLO for the duration of the canary deployment.<sup><a id="ref-ch16fn4-marker"></a>[4](#ref-ch16fn4)</sup>
-->

这是一个非常简单的模型，假设均匀负载。<a id="ref-idm140087953211168"></a> 它还假设我们可以将整个错误预算（超出我们已经包含在当前可用性的有机测量中）花费在金丝雀上。而不是 <em>实际</em> 可用性，这里我们只考虑新版本引入的不可用性。我们的模型还假设 100% 的故障率，因为这是最坏的情况。<sup><a id="ref-ch16fn3-marker"></a>[3](#ref-ch16fn3)</sup> 金丝雀部署中的缺陷很可能不会影响 100% 的系统使用情况。在金丝雀部署期间，我们还允许整体系统可用性低于 SLO。<sup><a id="ref-ch16fn4-marker"></a>[4](#ref-ch16fn4)</sup>

<!-- English original
This model has clear flaws, but is a solid starting point that you can adjust to match business needs.<sup><a id="ref-ch16fn5-marker"></a>[5](#ref-ch16fn5)</sup> We recommend using the simplest model that meets your technical and business objectives. In our experience, focusing on making the model as technically correct as possible often leads to overinvestment in modeling. For services with high rates of complexity, overly complex models can lead to incessant model tuning for no real benefit.
-->

该模型有明显的缺陷，但你可以调整以适应业务需求。<sup><a id="ref-ch16fn5-marker"></a>[5](#ref-ch16fn5)</sup> 我们建议使用符合你的技术和业务目标的最简单的模型。根据我们的经验，专注于使模型在技术上尽可能正确通常会导致过度投资建模。对于复杂率高的服务，过于复杂的模型可能会导致不断的模型调优，没有真正的好处。

<!-- English original
<a id="ref-choosing_a_canary_population_and_duration"></a>
-->

<a id="ref-choosing_a_canary_population_and_duration"></a>

<!-- English original
<a id="sec-10"></a>
-->

<a id="sec-10"></a>

<!-- English original
### Choosing a Canary Population and Duration
-->

### 选择金丝雀发布的对象和持续时间

<!-- English original
When choosing an appropriate canary duration, you need to factor in development velocity.<a id="ref-idm140087953202496"></a> If you release daily, you can’t let your canary last for a week while running only one canary deployment at a time. If you deploy weekly, you have time to perform fairly long canaries. If you deploy continuously (for example, 20 times in a day), your canary duration must be significantly shorter. On a related note, while we can run multiple canary deployments simultaneously, doing so adds significant mental effort to track system state. This can become problematic during any nonstandard circumstances, when reasoning about the system’s state quickly is important. Running simultaneous canaries also increases the risk of signal contamination if the canaries overlap. We strongly advise running only one canary deployment at a time.
-->

在选择适当的金丝雀持续时间时，你需要考虑发育速度。<a id="ref-idm140087953202496"></a> 如果你每天发布，你不能让你的金丝雀持续一周，而一次只能运行一个金丝雀部署。如果你每周部署，你有时间执行相当长的金丝雀。如果你连续部署（例如，一天 20 次），你的金丝雀持续时间必须明显缩短。与此相关的是，虽然我们可以同时运行多个金丝雀部署，但这样做会增加大量的脑力工作来跟踪系统状态。在任何非标准情况下，当快速推理系统状态很重要时，这可能会成为问题。如果金丝雀重叠，同时运行金丝雀也会增加信号污染的风险。我们强烈建议一次只运行一个金丝雀部署。

<!-- English original
For basic evaluation, we do not need a terribly large canary population in order to detect key critical conditions.<sup><a id="ref-ch16fn6-marker"></a>[6](#ref-ch16fn6)</sup> However, a representative canary process requires decisions across many dimensions:
-->

对于基本评估，我们不需要非常大的金丝雀种群来检测关键的关键条件。<sup><a id="ref-ch16fn6-marker"></a>[6](#ref-ch16fn6)</sup> 然而，一个有代表性的金丝雀流程需要跨多个维度的决策：

<!-- English original
**Size and duration**
-->

**大小和持续时间**

<!-- English original
It should be sizeable and last long enough to be representative of the overall deployment. Terminating a canary deployment after receiving just a handful of queries doesn’t provide a useful signal for systems characterized by diverse queries with varied functionality. The higher the processing rate, the less time is required to get a representative sample in order to ensure the observed behavior is actually attributable to the canaried change, and not just a random artifact.
-->

它应该是相当大的并且持续时间足够长，以代表整体部署。在仅接收到少数查询后终止金丝雀部署并不能为具有不同功能的不同查询的系统提供有用的信号。处理率越高，获得代表性样本所需的时间越少，以确保观察到的行为实际上归因于金丝雀的变化，而不仅仅是随机的伪影。

<!-- English original
**Traffic volume**
-->

**流量**

<!-- English original
We need to receive enough traffic on the system to ensure it has handled a representative sample, and that the system has a chance to react negatively to the inputs. Typically, the more homogeneous the requests, the less traffic volume you need.
-->

我们需要在系统上接收足够的流量，以确保它处理了一个有代表性的样本，并且系统有机会对输入做出负面反应。通常，请求越同质，你需要的流量就越少。

<!-- English original
**Time of day**
-->

**一天中的时间**

<!-- English original
Performance defects typically manifest only under heavy load,<sup><a id="ref-ch16fn7-marker"></a>[7](#ref-ch16fn7)</sup> so deploying at an off-peak time likely wouldn’t trigger performance-related defects.
-->

性能缺陷通常仅在重负荷下出现，<sup><a id="ref-ch16fn7-marker"></a>[7](#ref-ch16fn7)</sup> 因此在非高峰时间部署可能不会触发与性能相关的缺陷。

<!-- English original
**Metrics to evaluate**
-->

**评估的指标**

<!-- English original
The representativeness of a canary is tightly connected to the metrics we choose to evaluate (which we’ll discuss later in this chapter). We can evaluate trivial metrics like query success quickly, but other metrics (such as queue depth) may need more time or a large canary population to provide a clear signal.
-->

金丝雀的代表性与我们选择评估的指标紧密相关（我们将在本章后面讨论）。我们可以快速评估诸如查询成功之类的琐碎指标，但其他指标（例如队列深度）可能需要更多时间或大量金丝雀数量来提供清晰的信号。

<!-- English original
Frustratingly, these requirements can be mutually at odds. Canarying is a balancing act, informed both by cold analysis of worst-case scenarios and the past realistic track record of a system. Once you’ve gathered metrics from past canaries, you can choose canary parameters based upon typical canary evaluation failure rates rather than hypothetical worst-case scenarios.<a id="ref-idm140087953197440"></a>
-->

令人沮丧的是，这些要求可能相互矛盾。金丝雀部署是一种平衡行为，它通过对最坏情况的冷分析和系统过去的现实记录进行了冷冻分析。一旦你从过去的金丝雀中收集了指标，你就可以根据典型的金丝雀评估失败率而不是假设的最坏情况选择金丝雀参数。<a id="ref-idm140087953197440"></a>

<!-- English original
<a id="ref-selecting_and_evaluating_metrics"></a>
-->

<a id="ref-selecting_and_evaluating_metrics"></a>

<!-- English original
<a id="sec-11"></a>
-->

<a id="sec-11"></a>

<!-- English original
## Selecting and Evaluating Metrics
-->

## 选择和评估指标

<!-- English original
So far, we have been looking at the success ratio, a very clear and obvious metric for canary evaluation.<a id="ref-ix_mtrccan"></a><a id="ref-ix_canrelmtr"></a> But intuitively, we know this single metric is not sufficient for a meaningful canary process. If we serve all requests at 10 times the latency, or use 10 times as much memory while doing so, we might also have a problem. Not all metrics are good candidates for evaluating a canary. What properties of metrics are best suited for evaluating whether a canary is good or bad?
-->

到目前为止，我们一直在研究成功率，这是一个非常清晰和明显的金丝雀评估指标。<a id="ref-ix_mtrccan"></a><a id="ref-ix_canrelmtr"></a> 但直观地说，我们知道这个单一的指标不足以进行有意义的金丝雀过程。如果我们以延迟的 10 倍服务所有请求，或者在这样做的同时使用 10 倍的内存，我们也可能会遇到问题。并非所有指标都适合评估金丝雀。指标的哪些属性最适合评估金丝雀的好坏？

<!-- English original
<a id="ref-metrics_should_indicate_problems"></a>
-->

<a id="ref-metrics_should_indicate_problems"></a>

<!-- English original
<a id="sec-12"></a>
-->

<a id="sec-12"></a>

<!-- English original
### Metrics Should Indicate Problems
-->

### 指标应能揭示问题

<!-- English original
First and foremost, the metric needs to be able to indicate problems<a id="ref-idm140087953177584"></a> in the service. This is tricky because what constitutes a “problem” isn’t always objective. We can probably consider a failed user request problematic.<sup><a id="ref-ch16fn8-marker"></a>[8](#ref-ch16fn8)</sup> But what if a request takes 10% longer, or the system requires 10% more memory? We typically recommend using SLIs as a place to start thinking about canary metrics. Good SLIs <a id="ref-idm140087953174400"></a>tend to have strong attribution to service health. If SLIs are already being measured to drive SLO compliance, we can reuse that work.
-->

首先，指标需要能够在服务中指示问题<a id="ref-idm140087953177584"></a>。这很棘手，因为构成“问题”的东西并不总是客观的。我们可能会认为失败的用户请求有问题。<sup><a id="ref-ch16fn8-marker"></a>[8](#ref-ch16fn8)</sup> 但是，如果一个请求的时间延长了 10%，或者系统需要 10% 的内存怎么办？我们通常建议使用 SLI 作为开始考虑金丝雀指标的地方。良好的 SLI <a id="ref-idm140087953174400"></a> 倾向于对服务健康有很强的归属感。如果 SLI 已经被测量以推动 SLO 合规性，我们可以重复使用该工作。

<!-- English original
Almost any metric can be problematic when taken to the extreme, but there’s also a cost to adding too many metrics to your canary process. We need to correctly define a notion of acceptable behavior for each of the metrics. If the idea of acceptable behavior is overly strict, we will get lots of false positives; that is, we will think a canary deployment is bad, even though it isn’t. Conversely, if a definition of acceptable behavior is too loose, we will be more likely to let a bad canary deployment go undetected. Choosing what’s acceptable behavior correctly can be an expensive process—it’s time-consuming and requires analysis. When it’s done poorly, however, your results can completely mislead you. Also, you need to reevaluate expectations on a regular basis as the service, its feature set, and its behavior evolve.
-->

几乎任何指标在极端情况下都可能存在问题，但在你的金丝雀流程中添加太多指标也需要付出代价。我们需要为每个指标正确定义可接受行为的概念。如果可接受行为的想法过于严格，我们将得到很多误报；也就是说，我们会认为金丝雀部署不好，即使不是。相反，如果可接受行为的定义太松散，我们将更有可能让糟糕的金丝雀部署未被发现。正确选择可接受的行为可能是一个昂贵的过程——这很耗时并且需要分析。然而，当它做得不好时，你的结果会完全误导你。此外，你需要定期重新评估服务、其功能集及其行为的期望。

<!-- English original
We should stack-rank the metrics we want to evaluate based on our opinion of how well they indicate actual user-perceivable problems in the system. Select the top few metrics to use in canary evaluations (perhaps no more than a dozen). Too many metrics can bring diminishing returns, and at some point, the returns are outweighed by the cost of maintaining them, or the negative impact on trust in the release process if they are not maintained.
-->

我们应该根据我们对系统中实际用户可感知问题的程度的看法对我们想要评估的指标进行堆栈排名。选择用于金丝雀评估的前几个指标（可能不超过十几个）。太多的指标会带来收益递减，在某些时候，维持它们的成本或如果不维持它们对释放过程中的信任的负面影响，就会超过回报。

<!-- English original
To make this guideline more tangible, let’s look at our example service. It has many metrics we might evaluate: CPU usage, memory footprint, HTTP return codes (200s, 300s, etc.), latency of response, correctness, and so on. In this case, our best metrics are likely the HTTP return codes and latency of response because their degradation most closely maps to an actual problem that impacts users. In this scenario, metrics for CPU usage aren’t as useful: an increase in resource usage doesn’t necessarily impact a service and may result in a flaky or noisy canary process. This can result in the canary process being disabled or ignored by operators, which can defeat the point of having a canary process in the first place. In the case of frontend services, we intuitively know that being slower or failing to respond are typically reliable signals that there are problems in the service.
-->

为了使本指南更有形，让我们看看我们的示例服务。它有许多我们可以评估的指标：CPU 使用率、内存占用、HTTP 返回代码（200s、300s 等）、响应延迟、正确性等。在这种情况下，我们最好的指标可能是 HTTP 返回代码和响应的延迟，因为它们的退化最接近影响用户的实际问题。在这种情况下，CPU 使用率的指标没有那么有用：资源使用的增加不一定会影响服务，并且可能会导致金丝雀片状或嘈杂的过程。这可能会导致操作员禁用或忽略金丝雀进程，这可能首先破坏拥有金丝雀工艺的点。在前端服务的情况下，我们直观地知道速度较慢或无法响应通常是服务中存在问题的可靠信号。

<!-- English original
HTTP return codes contain interesting tricky cases, such as code 404, which tells us the resource was not found. This could happen because users get the wrong URL (imagine a broken URL getting shared on a popular discussion board), or because the server incorrectly stops serving a resource. Often we can work around problems like this by excluding 400-level codes from our canary evaluation and adding black-box monitoring to test for the presence of a particular URL. We can then include the black-box data as part of our canary analysis to help isolate our canary process from odd user behaviors.
-->

HTTP 返回代码包含有趣的棘手情况，例如代码 404，它告诉我们找不到资源。这可能是因为用户得到了错误的 URL（想象一个损坏的 URL 在流行的讨论板上共享），或者因为服务器错误地停止提供资源。通常，我们可以通过从金丝雀评估中排除 400 级代码并添加黑盒监控来测试特定 URL 的存在来解决此类问题。然后，我们可以将黑匣子数据作为我们金丝雀分析的一部分，以帮助将我们的金丝雀过程与奇怪的用户行为隔离开来。

<!-- English original
<a id="ref-metrics_should_be_representative_and_attr"></a>
-->

<a id="ref-metrics_should_be_representative_and_attr"></a>

<!-- English original
<a id="sec-13"></a>
-->

<a id="sec-13"></a>

<!-- English original
### Metrics Should Be Representative and Attributable
-->

### 指标应具有代表性且能用于归因

<!-- English original
The source of changes in the observed metrics should be clearly attributable to the change we are canarying, and should not be influenced by external factors.<a id="ref-idm140087953154384"></a>
-->

观察到的指标的变化来源应清楚地归因于我们是金丝雀部署的变化，不应受到外部因素的影响。<a id="ref-idm140087953154384"></a>

<!-- English original
In a large population (for example, many servers or many containers), we are likely to have outliers—oversubscribed machines, machines running different kernels with different performance characteristics, or machines on an overloaded segment of the network. The difference between the canary population and the control is just as much a function of the change we have deployed as the difference between the two infrastructures on which we deploy.
-->

在大量人口（例如，许多服务器或许多容器）中，我们可能有离群值——超额订阅的机器、运行不同性能特征的不同内核的机器，或者网络上超载的部分上的机器。金丝雀种群和控制权之间的差异与我们部署的两个基础设施之间的差异一样，是我们部署的变化的一个功能。

<!-- English original
Managing canaries is a balancing act between a number of forces. Increasing the size of the canary population is one way to decrease impact of this problem (as discussed earlier). When we reach what we consider a reasonable canary population size for our system, we need to consider whether the metrics we have chosen could show high variance.
-->

管理金丝雀是多种力量之间的平衡行为。增加金丝雀种群的规模是减少这个问题影响的一种方法（如前所述）。当我们达到我们认为合理的金丝雀种群规模时，我们需要考虑我们选择的指标是否可以显示出高方差。

<!-- English original
We should also be aware of shared failure domains between our canary and control environments; a bad canary could negatively impact the control, while bad behavior in the system might lead us to incorrectly evaluate the canary. Similarly, make sure that your metrics are well isolated. Consider a system that runs both our application and other processes. A dramatic increase in CPU usage of the system as a whole would make for a poor metric, as other processes in the system (database load, log rotation, etc.) might be causing that increase. A better metric would be CPU time spent as the process served the request. An even better metric would be CPU time spent serving the request over the window of time the serving process was actually scheduled on a CPU. While a heavily oversubscribed machine colocated with our process is obviously a problem (and monitoring should catch it!), it isn’t caused by the change we’re canarying, so it should not be flagged as a canary deployment failure.
-->

我们还应该了解我们的金丝雀和控制环境之间的共享故障域；糟糕的金丝雀可能会对控制产生负面影响，而系统中的不良行为可能会导致我们错误地评估金丝雀。同样，请确保你的指标是隔离的。考虑一个运行我们的应用程序和其他进程的系统。整个系统的 CPU 使用率的急剧增加会导致一个糟糕的指标，因为系统中的其他进程（数据库负载、日志旋转等）可能会导致这种增加。一个更好的指标是在处理请求时花费的 CPU 时间。一个更好的指标是在服务进程实际调度在 CPU 上的时间窗口内为请求提供的 CPU 时间。虽然与我们的流程位于同一位置的大量超额订阅的机器显然是一个问题（并且监控应该抓住它！），这不是由我们是金丝雀部署的更改引起的，因此不应将其标记为金丝雀部署失败。

<!-- English original
Canaries also need to be attributable; that is, you should also be able to tie the canary metric to SLIs. If a metric can change wildly with no impact to service, it’s unlikely to make a good canary metric.
-->

金丝雀也需要归因；也就是说，你还应该能够将金丝雀度量与 SLI 绑定。如果一个指标可以在不影响服务的情况下发生巨大变化，那么它不太可能成为一个好的金丝雀指标。

<!-- English original
<a id="ref-beforesolidusafter_evaluation_is_risky"></a>
-->

<a id="ref-beforesolidusafter_evaluation_is_risky"></a>

<!-- English original
<a id="sec-14"></a>
-->

<a id="sec-14"></a>

<!-- English original
### Before/After Evaluation Is Risky
-->

### 对比变更前后的指标有风险

<!-- English original
A before/after canary process is an extension of the attribution problem. In this process, the old system is fully <a id="ref-idm140087953166592"></a>replaced by the new system, and your canary evaluation compares system behavior before and after the change over a set period of time. One might call this process a “canary deployment in time-space,” where you choose the A/B groups by segmenting time instead of segmenting the population by machines, cookies, or other means. Because time is one of the biggest sources of change in observed metrics, it is difficult to assess degradation of performance with before/after evaluation.
-->

之前/之后的金丝雀过程是归因问题的扩展。在这个过程中，旧系统被新系统完全 <a id="ref-idm140087953166592"></a> 取代，你的金丝雀评估比较了在一段时间内更改前后的系统行为。可以将此过程称为“时空中的金丝雀部署”，你可以通过分割时间而不是按机器、cookie 或其他方式对人口进行分割来选择 A/B 组。因为时间是观测指标变化的最大来源之一，因此很难评估性能下降的前/后评估。

<!-- English original
While the canary deployment might have caused the degradation, the degradation may very well have happened in the control system too. This scenario becomes even more problematic if we attempt to run a canary deployment over a longer period of time. For example, if we perform a release on Monday, we may be comparing behavior during a business day to behavior during a weekend, introducing a large amount of noise. In this example, users may use the service very differently over the weekend, thereby introducing noise in the canary process.
-->

虽然金丝雀部署可能导致退化，但在控制系统中也可能发生了退化。如果我们尝试在更长的时间内运行金丝雀部署，这种情况会变得更加成问题。例如，如果我们在周一执行发布，我们可能会将工作日期间的行为与周末的行为进行比较，从而引入大量噪音。在这个例子中，用户可能在周末使用该服务的方式非常不同，从而在金丝雀过程中引入噪声。

<!-- English original
The before/after process itself introduces a question of whether a big error spike (as introduced by a before/after evaluation) is better than a small but possibly longer rate of errors (as introduced by a small canary). If the new release is completely broken, how quickly can we detect and revert? A before/after canary may detect the problem faster, but the overall time to recovery may still be quite substantial and similar to a smaller canary. During that time, users suffer.
-->

之前/之后的过程本身会带来一个问题，即一个大误差峰值（如之前/之后评估）是否优于小但可能较长的误差率（由小金丝雀引入）。如果新版本完全被破坏，我们可以多快检测和恢复？金丝雀之前/之后可能会更快地检测到问题，但整体恢复时间可能仍然相当大，类似于较小的金丝雀。在此期间，用户受苦。

<!-- English original
<a id="ref-use_a_gradual_canary_for_better_metric_se"></a>
-->

<a id="ref-use_a_gradual_canary_for_better_metric_se"></a>

<!-- English original
<a id="sec-15"></a>
-->

<a id="sec-15"></a>

<!-- English original
### Use a Gradual Canary for Better Metric Selection
-->

### 通过渐进式金丝雀发布改进指标选择

<!-- English original
Metrics that don’t meet our ideal properties may still bring great value. We can introduce these metrics by using a more nuanced canary process.<a id="ref-idm140087953144608"></a>
-->

不符合我们理想属性的指标可能仍会带来巨大的价值。我们可以通过使用更细微的金丝雀流程来介绍这些指标。<a id="ref-idm140087953144608"></a>

<!-- English original
Instead of simply evaluating a single canary stage, we can use a canary containing multiple stages that reflect our ability to reason about the metrics. In the first stage, we have no confidence or knowledge about the behavior of this release. We therefore want to use a small stage in order to minimize negative impact. In a small canary, we prefer metrics that are the clearest indication of a problem—application crashes, request failures, and the like. Once this stage passes successfully, the next stage will have a larger canary population to increase confidence in our analysis of the impact of the changes.<a id="ref-idm140087953150688"></a><a id="ref-idm140087953148384"></a>
-->

我们可以使用包含多个阶段的金丝雀来反映我们对指标进行推理的能力，而不是简单地评估单个金丝雀阶段。在第一阶段，我们对此版本的行为没有信心或知识。因此，我们希望使用一个小阶段来尽量减少负面影响。在一个小的金丝雀中，我们更喜欢那些最清楚地表明问题的指标——应用程序崩溃、请求失败等。一旦这个阶段成功通过，下一阶段将拥有更大的金丝雀种群，以增加对我们分析变化影响的信心。<a id="ref-idm140087953150688"></a><a id="ref-idm140087953148384"></a>

<!-- English original
<a id="ref-dependencies_and_isolation"></a>
-->

<a id="ref-dependencies_and_isolation"></a>

<!-- English original
<a id="sec-16"></a>
-->

<a id="sec-16"></a>

<!-- English original
## Dependencies and Isolation
-->

## 依赖关系与隔离

<!-- English original
The system being tested will not operate in a complete vacuum.<a id="ref-idm140087953139904"></a> For practical reasons, the canary population and the control may share backends, frontends, networks, data stores, and other infrastructure.<a id="ref-idm140087953137280"></a> There may even be extremely nonobvious interactions with the client. For example, imagine two consecutive requests sent by a single client. The first request may be handled by the canary deployment. The response by the canary may change the content of the second request, which may land on the control, altering the control’s behavior.
-->

正在测试的系统不会在完全真空中运行。<a id="ref-idm140087953139904"></a> 出于实际原因，金丝雀种群和控制可能共享后端、前端、网络、数据存储和其他基础设施。<a id="ref-idm140087953137280"></a> 甚至可能与客户进行极其不明显的互动。例如，想象一个客户端发送的两个连续请求。第一个请求可以由金丝雀部署处理。金丝雀的响应可能会改变第二个请求的内容，这可能会落在控制上，从而改变控制的行为。

<!-- English original
Imperfect isolation has several consequences. <a id="ref-idm140087953135120"></a>Most importantly, we need to be aware that if the canarying process provides results that indicate we should stop a production change and investigate the situation, the canary deployment isn’t necessarily at fault. This fact is true of canarying in general, but in practice, it’s frequently enforced by isolation issues.
-->

不完美的隔离有几个后果。<a id="ref-idm140087953135120"></a>最重要的是，我们需要意识到，如果金丝雀部署过程提供的结果表明我们应该停止生产变化并调查情况，那么金丝雀的部署不一定是有问题的。一般来说，金丝雀部署是正确的，但实际上，它经常被隔离问题强制执行。

<!-- English original
Additionally, imperfect isolation means that bad behavior of the canary deployment can also negatively impact the control. Canarying is an A/B comparison, and it’s possible that both A and B can change in tandem; this may cause confusion in the canary evaluation. It is important to also use absolute measures, such as defined SLOs, to ensure the system is operating correctly.
-->

此外，不完美的隔离意味着金丝雀部署的不良行为也会对控制产生负面影响。金丝雀部署是 A/B 比较，A 和 B 都可以同时改变；这可能会导致金丝雀评估混乱。同样重要的是使用绝对措施，例如定义的 SLO，以确保系统正常运行。

<!-- English original
<a id="ref-canarying_in_noninteractive_systems"></a>
-->

<a id="ref-canarying_in_noninteractive_systems"></a>

<!-- English original
<a id="sec-17"></a>
-->

<a id="sec-17"></a>

<!-- English original
## Canarying in Noninteractive Systems
-->

## 非交互式系统中的金丝雀发布

<!-- English original
The chapter has focused on an interactive request/response system, which in many ways is the simplest and most commonly discussed system design.<a id="ref-idm140087953161712"></a><a id="ref-idm140087953132944"></a> Other systems, such as asynchronous processing pipelines, are equally important, but have different canarying considerations, which we’ll enumerate briefly. For more information on canarying as related to data processing pipelines, see [Chapter 13](13-data-processing-pipelines.md#ref-data_processing_pipelines).
-->

本章的重点是一个交互式请求/响应系统，它在许多方面是最简单和最常讨论的系统设计。<a id="ref-idm140087953161712"></a><a id="ref-idm140087953132944"></a> 其他系统，例如异步处理流水线，同样重要，但有不同的金丝雀部署考虑，我们将简要列举。有关与数据处理流水线相关的金丝雀部署的更多信息，请参阅 [第 13 章](13-data-processing-pipelines.md#ref-data_processing_pipelines)。

<!-- English original
First and foremost, the duration and deployment of the canary inherently depends on the duration of work unit processing. We’ve ignored this factor when it comes to interactive systems, assuming work unit processing will take no more than a few seconds, which is shorter than the canary duration. Work unit processing in noninteractive systems, such as rendering pipelines or video encoding, can take much longer. Accordingly, make sure the canary duration at minimum spans the duration of a single work unit.
-->

首先，金丝雀的持续时间和部署本质上取决于工作单元处理的持续时间。在交互系统方面，我们忽略了这个因素，假设工作单元处理时间不超过几秒钟，这比金丝雀持续时间短。非交互式系统中的工作单元处理，例如渲染流水线或视频编码，可能需要更长的时间。因此，确保最小的金丝雀持续时间跨越单个工作单元的持续时间。

<!-- English original
Isolation can become more complex for noninteractive systems.<a id="ref-idm140087953122576"></a> Many pipeline systems have a single work assigner and a fleet of workers with the application code. In multistage pipelines, a work unit is processed by a worker, then returned to the pool for the same or another worker to perform the next stage of processing. It is helpful for canary analysis to ensure that the workers processing a particular unit of work are always pulled from the same pool of workers—either the canary pool or the control pool. Otherwise, the signals get increasingly mixed (for more about the need to untangle signals, see [“Requirements on Monitoring Data”](#ref-requirements_on_monitoring_data)).
-->

对于非交互式系统，隔离会变得更加复杂。<a id="ref-idm140087953122576"></a> 许多流水线系统有一个工作分配器和一个具有应用程序代码的工作人员队列。在多阶段流水线中，工作单元由工人处理，然后返回池中进行相同或其他工作人员以执行下一阶段的处理。金丝雀分析有助于确保处理特定工作单元的工人始终从相同的工人池中拉出——无论是金丝雀池还是控制池。否则，信号会越来越多地混合（有关解除信号的更多信息，请参见 [“监测数据的要求”](#ref-requirements_on_monitoring_data)）。

<!-- English original
Finally, metric selection can be more complicated.<a id="ref-idm140087953119568"></a> We may be interested in end-to-end time to process the work unit (similar to latency in interactive systems), as well as quality of the processing itself (which is, of course, completely application-specific).
-->

最后，指标选择可能更复杂。<a id="ref-idm140087953119568"></a> 我们可能对处理工作单元的端到端时间感兴趣（类似于交互式系统中的延迟），以及处理本身的质量（当然，完全特定于应用程序）。

<!-- English original
Given these caveats, the general concept of canarying remains viable, and the same high-level principles apply.
-->

鉴于这些警告，金丝雀部署的一般概念仍然可行，并且适用相同的高级原则。

<!-- English original
<a id="ref-requirements_on_monitoring_data"></a>
-->

<a id="ref-requirements_on_monitoring_data"></a>

<!-- English original
<a id="sec-18"></a>
-->

<a id="sec-18"></a>

<!-- English original
## Requirements on Monitoring Data
-->

## 对监控数据的要求

<!-- English original
When conducting canary evaluation, you must be able to compare the canary signals to the control signals.<a id="ref-idm140087953160112"></a><a id="ref-idm140087953127200"></a> Often, this requires some care in structuring the monitoring system—effective comparisons are straightforward and produce meaningful results.
-->

在进行金丝雀评估时，你必须能够将金丝雀信号与控制信号进行比较。<a id="ref-idm140087953160112"></a><a id="ref-idm140087953127200"></a> 通常，这需要在构建监控系统时需要注意一些——有效的比较是简单的，并产生有意义的结果。

<!-- English original
Consider our earlier example of a canary deployment to 5% of the population that runs at a 20% error rate. Because monitoring likely looks at the system as a whole, it will detect an overall error rate of only 1%. Depending on the system, this signal might be indistinguishable from other sources of errors (see [Figure 16-3](#ref-error_rate_of_canary_deploymentsemicolon)).
-->

考虑我们之前将金丝雀部署到 5% 以 20% 错误率运行的人口的示例。因为监控可能会将整个系统视为一个整体，因此它将检测到整体错误率仅为 1%。根据系统的不同，此信号可能与其他错误来源无法区分（参见 [图 16-3](#ref-error_rate_of_canary_deploymentsemicolon)）。

<!-- English original
If we break down metrics by population servicing the request (the canary versus the control), we can observe the separate metrics (see [Figure 16-4](#ref-http_response_codes_by_app_engine_version)). We can plainly see the error rate in the control versus the canary, a stark illustration of what a full deployment would bring. Here we see that monitoring that reasons well about an entire service isn’t sufficient to analyze our canary. When collecting monitoring data, it is important to be able to perform fine-grained breakdowns that enable you to differentiate metrics between the canary and control populations.
-->

如果我们通过服务请求（金丝雀与对照）来分解指标，我们可以观察单独的指标（参见 [图 16-4](#ref-http_response_codes_by_app_engine_version)）。我们可以清楚地看到控件中的错误率与金丝雀，这是全面部署将带来什么的鲜明说明。在这里，我们看到监控整个服务的原因不足以分析我们的金丝雀。在收集监控数据时，重要的是能够执行细粒度故障，使你能够区分金丝雀和对照种群之间的指标。

<!-- English original
Another challenge with collecting metrics is that canary deployments are time-limited by design.<a id="ref-idm140087953113760"></a> This can cause problems when metrics are aggregated over specific periods. <a id="ref-idm140087953107904"></a>Consider the metric <em>errors per hour</em>. We can calculate this metric by summing the requests over the past hour. If we use this metric to evaluate our canary, we might encounter problems, as described in the following timeline:
-->

收集指标的另一个挑战是金丝雀部署受设计时间限制。<a id="ref-idm140087953113760"></a> 当指标在特定时间段内聚合时，这可能会导致问题。<a id="ref-idm140087953107904"></a>考虑指标 <em>每小时误差</em>。我们可以通过对过去一小时内的请求求和来计算此指标。如果我们使用此指标来评估我们的金丝雀，我们可能会遇到问题，如下面的时间线所述：

<!-- English original
1. An unrelated event causes some errors to occur.
2. A canary is deployed to 5% of the population; the canary duration is 30 minutes.
3. The canary system starts to watch the errors-per-hour metric to see if the deployment is good or bad.
4. The deployment is detected as bad because the errors-per-hour metric is significantly different from the errors per hour of the control population.
-->

1. 不相关的事件会导致一些错误发生。
2. 金丝雀部署到 5% 的人口；金丝雀持续时间为 30 分钟。
3. 金丝雀系统开始观察每小时错误度量，以查看部署是好是坏。
4. 部署被检测为错误，因为每小时错误度量与控制总体中的每小时错误显着不同。

<!-- English original
This scenario is a result of using a metric that is computed hourly to evaluate a deployment that is only 30 minutes long. As a result, the canary process provides a very muddied signal. When using metrics to evaluate canary success, make sure the intervals of your metrics are either the same as or less than your canary duration.
-->

此方案是使用每小时计算的指标来评估仅 30 分钟长的部署的结果。结果，金丝雀工艺提供了一个非常混浊的信号。使用指标评估金丝雀成功时，请确保指标的间隔与金丝雀持续时间相同或短。

<!-- English original
<a id="ref-related_concepts"></a>
-->

<a id="ref-related_concepts"></a>

<!-- English original
<a id="sec-19"></a>
-->

<a id="sec-19"></a>

<!-- English original
## Related Concepts
-->

## 相关概念

<!-- English original
Often, our conversations with customers touch upon using blue/green deployment, artificial load generation, and/or traffic teeing in production.<a id="ref-idm140087953104112"></a> These concepts are similar to canarying, so while they’re not strictly canary processes, they might be used as such.
-->

通常，我们与客户的对话涉及在生产中使用蓝/绿部署、人工负载生成和/或流量流量。<a id="ref-idm140087953104112"></a> 这些概念类似于金丝雀部署，因此虽然它们不是严格意义上的金丝雀流程，但它们可能会被使用。

<!-- English original
<a id="ref-bluesolidusgreen_deployment"></a>
-->

<a id="ref-bluesolidusgreen_deployment"></a>

<!-- English original
<a id="sec-20"></a>
-->

<a id="sec-20"></a>

<!-- English original
### Blue/Green Deployment
-->

### 蓝绿部署

<!-- English original
Blue/green deployment maintains two instances of a system: one that is serving traffic (green), and another that is ready to serve traffic (blue). <a id="ref-idm140087953102160"></a><a id="ref-idm140087953098432"></a><a id="ref-idm140087953096832"></a>After deploying a new release in the blue environment, you can then move traffic to it. The cutover doesn’t require downtime, and rollback is a trivial reversal of the router change. One downside is that this setup uses twice as many resources as a more “traditional” deployment. In this setup, you are effectively performing a before/after canary (discussed earlier).
-->

Blue/Green 部署维护两个系统实例：一种是服务流量（绿色），另一种是准备好服务流量（蓝色）。<a id="ref-idm140087953102160"></a><a id="ref-idm140087953098432"></a><a id="ref-idm140087953096832"></a>在蓝色环境中部署新版本后，你可以将流量移动到它。切换不需要停机，回滚是路由器更改的微不足道的逆转。一个缺点是这种设置使用的资源是更“传统”的部署的两倍。在此设置中，你有效地执行了之前/之后的金丝雀（前面讨论过）。

<!-- English original
You can use blue/green deployments more or less as normal canaries by utilizing both blue and green deployments simultaneously (rather than independently). In this strategy, you can deploy the canary to the blue (standby) instance and slowly split traffic between green and blue environments. Both your evaluations and the metrics that compare the blue environment to the green environment should be tied to traffic control. This setup resembles an A/B canary, where the green environment is the control, the blue environment is the canary deployment, and the canary population is controlled by the amount of traffic sent to each.
-->

通过同时使用蓝色和绿色部署（而不是独立），你可以或多或少地将蓝/绿部署用作普通金丝雀。在此策略中，你可以将金丝雀部署到蓝色（备用）实例，并在绿色和蓝色环境之间慢慢拆分流量。你的评估和将蓝色环境与绿色环境进行比较的指标都应与流量控制挂钩。这种设置类似于 A/B 金丝雀，其中绿色环境是控制，蓝色环境是金丝雀部署，金丝雀人口由发送到每个人的流量控制。

<!-- English original
<a id="ref-artificial_load_generation"></a>
-->

<a id="ref-artificial_load_generation"></a>

<!-- English original
<a id="sec-21"></a>
-->

<a id="sec-21"></a>

<!-- English original
### Artificial Load Generation
-->

### 生成模拟负载

<!-- English original
Instead of exposing live user traffic to a canary deployment, it may be tempting to err on the side of safety and use artificial load generation.<a id="ref-idm140087953091264"></a><a id="ref-idm140087953093072"></a><a id="ref-idm140087953091536"></a> Often, you can run load tests in multiple deployment stages (QA, preproduction, and even in production). While these activities don’t qualify as canarying according to our definition, they are still viable approaches to finding defects with some caveats.
-->

而不是将实时用户流量暴露给金丝雀部署，它可能很容易在安全方面犯错并使用人工负载生成。<a id="ref-idm140087953091264"></a><a id="ref-idm140087953093072"></a><a id="ref-idm140087953091536"></a> 通常，你可以在多个部署阶段（QA、预生产甚至生产中）运行负载测试。虽然根据我们的定义，这些活动不符合金丝雀部署的条件，但它们仍然是寻找缺陷的可行方法，并带有一些警告。

<!-- English original
Testing with synthetic load does a good job of maximizing code coverage, but doesn’t provide good state coverage. It can be especially hard to artificially simulate load in mutable systems (systems with caches, cookies, request affinity, etc.). Artificial load also might not accurately model organic traffic shifts that happen in a real system. Some regressions may manifest only during events not included in the artificial load, leading to gaps in coverage.
-->

使用合成负载进行测试可以很好地最大化代码覆盖率，但不能提供良好的状态覆盖。在可变系统（具有缓存、cookie、请求亲和力等）中人工模拟负载可能特别困难。人工负载也可能无法准确地模拟真实系统中发生的自然流量变化。一些回归可能仅在未包括在人工负荷中的事件中出现，导致覆盖范围的差距。

<!-- English original
Artificial load also works poorly in mutable systems. For example, it may be downright dangerous to attempt to generate artificial load on a billing system: the system might start sending callouts to credit card providers, which would then start actively charging customers. While we can avoid testing dangerous code paths, the lack of testing on these paths reduces our test coverage.
-->

人工负载在可变系统中也很糟糕。例如，尝试在计费系统上生成人工负载可能是非常危险的：系统可能会开始向信用卡提供商发送标注，然后开始主动向客户收费。虽然我们可以避免测试危险的代码路径，但在这些路径上缺乏测试会降低我们的测试覆盖率。

<!-- English original
<a id="ref-traffic_teeing"></a>
-->

<a id="ref-traffic_teeing"></a>

<!-- English original
<a id="sec-22"></a>
-->

<a id="sec-22"></a>

<!-- English original
### Traffic Teeing
-->

### 流量镜像

<!-- English original
If artificial load is not representative, we could copy the traffic and send it to both the production system and the system in the test environment.<a id="ref-idm140087953080656"></a> This technique is referred to as <em>teeing</em>.<a id="ref-idm140087953078960"></a> While the production system serves the actual traffic and delivers responses to users, the canary deployment serves the copy and discards the responses. You might even compare the canary responses to the actual responses and run further analysis.
-->

如果人工负载不具有代表性，我们可以复制流量并将其发送到测试环境中的生产系统和系统。<a id="ref-idm140087953080656"></a> 这种技术被称为<em>Teeing</em>.<a id="ref-idm140087953078960"></a>。虽然生产系统服务于实际流量并为用户提供响应，但金丝雀部署服务于副本并丢弃响应。你甚至可以将金丝雀响应与实际响应进行比较并进行进一步分析。

<!-- English original
This strategy can provide representative traffic, but is often more complicated to set up than a more straightforward canary process.<a id="ref-idm140087953088032"></a> Traffic teeing also doesn’t adequately identify risk in stateful systems; copies of traffic may introduce unexpected influences between the seemingly independent deployments. For example, if the canary deployment and production systems share a cache, an artificially inflated cache hit rate would invalidate performance measurements for the canary metrics.
-->

这种策略可以提供具有代表性的流量，但通常比更直接的金丝雀工艺更复杂。<a id="ref-idm140087953088032"></a> 流量开球也不能充分识别有状态系统中的风险；流量副本可能会在看似独立的部署之间引入意想不到的影响。例如，如果金丝雀部署和生产系统共享缓存，则人为夸大的缓存命中率将使金丝雀指标的性能测量无效。

<!-- English original
<a id="ref-conclusion-id00080"></a>
-->

<a id="ref-conclusion-id00080"></a>

<!-- English original
<a id="sec-23"></a>
-->

<a id="sec-23"></a>

<!-- English original
## Conclusion
-->

## 结语

<!-- English original
You can use a number of tools and approaches to automate your releases and introduce canarying into your pipeline. No single testing methodology is a panacea, and testing strategies should be informed by the requirements and behavior of the system. Canarying can be a simple, robust, and easily integratable way to supplement testing. When you catch system defects early, users are minimally impacted. Canarying can also provide confidence in frequent releases and improve development velocity. Just as testing methodology must evolve alongside system requirements and design, so must canarying.<a id="ref-idm140087953071216"></a>
-->

你可以使用许多工具和方法来自动化你的版本，并将金丝雀部署引入你的流水线。没有单一的测试方法是灵丹妙药，测试策略应由系统的要求和行为告知。金丝雀部署可以是一种简单、强大且易于集成的补充测试方式。当你及早发现系统缺陷时，用户的影响最小。金丝雀部署还可以为频繁发布提供信心并提高开发速度。正如测试方法必须与系统要求和设计一起发展一样，金丝雀的部署也必须如此。<a id="ref-idm140087953071216"></a>

<!-- English original
## Notes
-->

## 注释

<!-- English original
<a id="ref-ch16fn1"></a><sup>[1](#ref-ch16fn1-marker)</sup> The authors of this chapter are fans of Jez Humble and David Farley’s book <em>Continuous Delivery: Reliable Software Releases Through Build, Test, and Deployment Automation</em> (Boston: Pearson, 2011).
-->

<a id="ref-ch16fn1"></a><sup>[1](#ref-ch16fn1-marker)</sup> 本章的作者是 Jez Humble 和 David Farley 的书的粉丝 <em>连续交付：通过构建、测试和部署自动化进行的可靠软件版本</em>（波士顿：Pearson，2011）。

<!-- English original
<a id="ref-ch16fn2"></a><sup>[2](#ref-ch16fn2-marker)</sup> The fraction of total service load you run on the canary should be proportional to the size of the canary population.
-->

<a id="ref-ch16fn2"></a><sup>[2](#ref-ch16fn2-marker)</sup> 你在金丝雀上运行的总服务负载的比例应与金丝雀种群的大小成正比。

<!-- English original
<a id="ref-ch16fn3"></a><sup>[3](#ref-ch16fn3-marker)</sup> At least as far as availability is concerned. This analysis obviously does not cover the impact of incidents, such as a data leak.
-->

<a id="ref-ch16fn3"></a><sup>[3](#ref-ch16fn3-marker)</sup> 至少就可用性而言。这种分析显然没有涵盖事件的影响，例如数据泄漏。

<!-- English original
<a id="ref-ch16fn4"></a><sup>[4](#ref-ch16fn4-marker)</sup> For a sufficiently small canary, where the fraction of service equals the difference between actual availability and SLO, we can canary nonstop with confidence. This is our use of the error budget.
-->

<a id="ref-ch16fn4"></a><sup>[4](#ref-ch16fn4-marker)</sup> 对于一个足够小的金丝雀，其中服务的比例等于实际可用性和 SLO 之间的差异，我们可以有信心地不间断地不间断地。这是我们对错误预算的使用。

<!-- English original
<a id="ref-ch16fn5"></a><sup>[5](#ref-ch16fn5-marker)</sup> As British statistician George Box said, “Essentially, all models are wrong, but some are useful.” George E. P. Box and Norman R. Draper, <em>Empirical Model-Building and Response Surfaces</em> (New York: John Wiley and Sons, 1987).
-->

<a id="ref-ch16fn5"></a><sup>[5](#ref-ch16fn5-marker)</sup> 正如英国统计学家 George Box 所说，“基本上，所有模型都是错误的，但有些是有用的。” George E. P. Box 和 Norman R. Draper，<em>经验模型构建和响应表面</em>（纽约：John Wiley and Sons，1987 年）。

<!-- English original
<a id="ref-ch16fn6"></a><sup>[6](#ref-ch16fn6-marker)</sup> See a discussion of real-world outages at [<em>http://bit.ly/2LgorFz</em>](http://bit.ly/2LgorFz).
-->

<a id="ref-ch16fn6"></a><sup>[6](#ref-ch16fn6-marker)</sup> 请参阅 [<em>http://bit.ly/2LgorFz</em>](http://bit.ly/2LgorFz) 对现实世界中断的讨论。

<!-- English original
<a id="ref-ch16fn7"></a><sup>[7](#ref-ch16fn7-marker)</sup> For example, consider resource contention problems, such as database write conflicts or locking in multithreaded applications.
-->

<a id="ref-ch16fn7"></a><sup>[7](#ref-ch16fn7-marker)</sup> 例如，考虑资源争用问题，例如多线程应用程序中的数据库写入冲突或锁定。

<!-- English original
<a id="ref-ch16fn8"></a><sup>[8](#ref-ch16fn8-marker)</sup> A failed user request isn’t necessarily problematic. User requests can fail because the user requested something unreasonable, such as accessing a nonexistent URL. We need to be disciplined in distinguishing errors like these from problems in the systems.
-->

<a id="ref-ch16fn8"></a><sup>[8](#ref-ch16fn8-marker)</sup> 失败的用户请求不一定有问题。用户请求可能会失败，因为用户请求了一些不合理的东西，例如访问不存在的 URL。我们需要有纪律地将这些错误与系统中的问题区分开来。
