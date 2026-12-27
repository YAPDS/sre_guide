{
  "title": "第 17 章　面向韧性的设计",
  "heading": "第 17 章　面向韧性的设计",
  "weight": 29,
  "translationKey": "sre-2e/17-designing-for-resilience",
  "original": false,
  "math": false,
  "previous": "17-00-part-v-resilient-products-and-emergent-reliability",
  "following": "18-platform-engineering-in-sre"
}

> **机器翻译**：本页为机器翻译初稿，部分内容已校订。 [参与人工审校](https://github.com/YAPDS/sre_guide/issues/29)

<!-- English original
# Chapter 17. Designing for Resilience
-->


<!-- English original
<a id="ref-ch17"></a>
-->

<a id="ref-ch17"></a>

<!-- English original
*By Vitaliy Shipitsyn<br> with Christof Leng, Garrett Holthaus, and Kieran Broadfoot*
-->

*作者：Vitaliy Shipitsyn<br>协作者：Christof Leng、Garrett Holthaus、Kieran Broadfoot*

<!-- English original
Resilience enhances reliability. *Reliability* is a system’s ability to consistently operate within designed norms, meeting both functional and nonfunctional requirements. *Resilience*, on <a id="ref-resil"></a>the other hand, is a system’s ability to detect and diagnose active failure patterns automatically or with the help of trained people or AI agents. A resilient system uses predefined response plans to reduce the impact of failures, even for novel failures that were not anticipated during system design.
-->

韧性 增强可靠性。*可靠性* 是一个系统在设计规范内持续运行的能力，既满足功能要求，又满足非功能要求。*韧性*，在<a id="ref-resil"></a>方面，是系统自动发现和诊断主动故障模式的能力，或在受过训练的人或 AI 智能体的帮助下。弹性系统使用预先设定的应对计划来减少故障的影响，即使是对于系统设计过程中没有预料到的新故障也是如此。

<!-- English original
Resilience provides business continuity for the users who rely on your systems. A reliable system may consistently meet its SLO targets under normal conditions, but a resilient system maintains high levels of reliability in more adverse conditions. When a predefined response isn’t prepared, that alone might burn through your system’s error budgets. A lasting outage without a rebounding clean recovery can have an existential impact on business survivability. If you lose all of your users’ data and cannot restore it, this may put your entire business at risk.
-->

韧性 为依赖您的系统的用户提供业务连续性。可靠的系统在正常条件下可能始终达到 SLO 目标，但弹性系统在更不利的条件下保持高度的可靠性。预设的响应没有准备好，单是这个系统可能会被烧掉错误预算。持久服务中断，没有反弹的清洁恢复，对企业生存能力可以产生存在性影响。用户数据丢失，无法恢复，则会危及您的整个业务。

<!-- English original
Your challenge is to anticipate unusual circumstances that stress systems beyond their original design expectations, testing their robustness. A system’s availability, security, integrity, or performance characteristics might fail—independently or simultaneously, partially or fully, for benign or malicious reasons. The open-ended nature of this challenge highlights that resilience is also about engendering flexibility in people, processes, and technologies that support your systems.
-->

你的挑战就是预测异常的情况系统的压力超过他们最初的设计预期测试它们的坚固性系统的可用性、安全、完整性或性能特征可能因良性或恶意原因而失效 -- -- 独立或同时、部分或全部失效。这一挑战的开放式突出显示韧性还涉及在支持你们系统的人、工艺和技术中创造灵活性。

<!-- English original
In this chapter, we discuss a principled approach to understanding the failure modes that threaten the reliability of systems and designing resilience capabilities that support fulfilling user expectations. When you have a clear understanding of goals and risks, building mechanisms to control these risks becomes a structured engineering practice that adds durable resilience capabilities to complement, or gracefully extend, the reliability of your systems and teams.
-->

在本章中，我们讨论了一种原则性的方法，用以理解威胁系统可靠性的故障模式，并设计韧性支持满足用户期望的能力。当您清楚地了解目标和风险时，建立控制这些风险的机制就成为一种结构化的工程实践，增加了持久的韧性能力，以补充或优雅地扩展您的系统和团队的可靠性。

<!-- English original
Resilience can be built into:

- The *system itself*, so that it can automatically recover not only from unexpected failures but also from well-understood scenarios such as overload, failing dependencies, bad data, or parts of the system becoming unavailable
- The *operational workflows* supporting the system, so that on-callers are prepared for incident management, lending or borrowing expertise, and handling scenarios *not* fully covered by automated responses, such as rollbacks, drains, or throttling
- The *business continuity* of your organization’s mission, through defense-in-depth mechanisms
-->

韧性可以被构建为：

- *系统本身*，这样它不仅可以从意外的失败中自动恢复，还可以从诸如超载，衰竭依赖，数据差或者系统部分变得无法使用等人们所熟知的情景中自动恢复。
- *业务工作流程* 支持该系统，以便待命人员为事件管理、借出或借出专门知识以及处理*不详* 完全由自动响应涵盖，如回滚、排水或节流
- *业务连续性* 通过深入防卫机制完成的贵组织使命

<!-- English original
Of course, no one can anticipate and prepare for handling all failures. As you read, remember that every design choice you make is ultimately a cost-benefit trade-off—part of sustainable adaptability to changing conditions after considering the threat landscape for your systems, teams, and organizations.
-->

当然，没有人能够预见和准备处理所有失败。记住，你所做的每一个设计选择最终都是一种成本效益的权衡，也就是在考虑你系统、团队和组织所面临的威胁后，适应不断变化的条件。

<!-- English original
<a id="sec-1"></a>
-->

<a id="sec-1"></a>

<!-- English original
## The Importance of Resilience
-->

## 韧性的重要性

<!-- English original
Resilience is the ability to handle severe failures that warrant some form of response, whether technical or human-led, as conditions worsen.
-->

韧性 是指能够处理严重故障，随着条件的恶化，需要某种形式的反应，无论是技术反应还是人主导的反应。

<!-- English original
In practical terms, resilience means that failures are handled well enough that users do not experience a perceptible degradation of functionality, or, if degradation is unavoidable, the reduced functionality is clearly and unambiguously explained to the users.
-->

实际操作上韧性意味着故障处理得足够好，用户不会经历可察觉的功能退化，或者，如果退化是不可避免的，那么功能下降会向用户清楚而明确地解释。

<!-- English original
In technical terms, resilience means maintaining adequate service quality while the application or its underlying infrastructure is experiencing some type of failure, even if that failure was not anticipated<a id="ref-id2427"></a> during system design.
-->

在技术方面，韧性是指在应用程序或其基础基础设施出现某种故障时保持适当的服务质量，即使系统设计过程中没有预料到这种故障<a id="ref-id2427"></a>。

<!-- English original
<a id="sec-2"></a>
-->

<a id="sec-2"></a>

<!-- English original
### Emerging Reliability
-->

### 可靠性如何涌现

<!-- English original
Let’s consider<a id="ref-resil_creliab"></a> how resilience enhances reliability over system lifetime.
-->

让我们考虑<a id="ref-resil_creliab"></a>，韧性如何在系统寿命期间增强可靠性。

<!-- English original
Reliable systems deliver the promised reliability as long as the operating conditions are within designed or measured limits, but they could break outside those ranges (e.g., excessive traffic, invalid input, insufficient resources). You might discover or test some of the limits, for example with load testing or chaos engineering. *Resilient* systems, however, are prepared for conditions beyond the expected operating limits and tested to respond in a manner you define as appropriate.
-->

只要操作条件在设计或测量的限度内，可靠系统就能够提供所承诺的可靠性，但它们可能突破这些范围（例如流量过高、输入无效、资源不足）。你可能会发现或测试一些极限，例如负载测试或混沌工程。*耐力* 然而，系统是针对超出预期操作限度的条件而准备的，并经过测试，以您酌情定义的方式作出反应。

<!-- English original
Designing for resilience is the practice of prioritizing failures, extrapolating to novel conditions or combinations of failures, reducing their impact, and demonstrating mitigations throughout the lifecycle of the system. When your findings and mitigations fuse into system designs, the system’s reliability grows, and you can <a id="ref-id2428"></a>push the resilience frontier further.
-->

韧性的设计是优先处理故障，推断出新条件或故障组合，减少其影响，以及在整个系统生命周期中展示缓解的实践。当发现和缓解将系统设计引向了系统设计时，系统的可靠性就会增强，你可以<a id="ref-id2428"></a>将韧性的前沿推得更远。

<!-- English original
<a id="ref-ch17_higher_and_lower_probability"></a>
-->

<a id="ref-ch17_higher_and_lower_probability"></a>

<!-- English original
<a id="sec-3"></a>
-->

<a id="sec-3"></a>

<!-- English original
### Higher and Lower Probability
-->

### 概率的高低

<!-- English original
Resilience is actionable<a id="ref-resil_invst"></a> in three distinct ways: correctly and cost-effectively handling all higher-probability failures, prioritizing higher-impact (severity) failures first, and adequately handling the most impactful lower-probability failures. It can be tempting to focus on higher-probability failures and defer the lower-probability cases, but both require deliberate attention and commensurate investments.
-->

韧性可以以三种不同的方式采取行动<a id="ref-resil_invst"></a>：正确和成本效益高地处理所有高概率故障，优先处理高影响（严重）故障，并适当处理影响最大的低概率故障。可能诱人的是，应注重高概率的失败，推迟低概率的案件，但两者都需要认真关注和相应的投资。

<!-- English original
Every resilience improvement has a cost and a point at which its benefits are realized. If those benefits are highly unlikely to ever be realized, it may be difficult to justify investing heavily in the improvement. Let’s summarize how engineering investment often works in practice when what you want is less obvious than for higher-probability failures:
-->

韧性 每一次改进都有成本和实现效益的点。如果这些好处极不可能实现，那么就可能很难为大力投资改善这些好处。不如说，工程投资在实际中如何运作，

<!-- English original
**Lower-probability failures**
-->

**低概率故障**

<!-- English original
Typically, reliability work in complex systems focuses on maximizing service availability at a high level of quality for an acceptable cost. For many organizations, a five-nines (99.999%) SLO is a practical upper limit (especially if users access the services through a lower-SLO system, such as the internet). Investing to close the remaining failures (~0.001%), especially when addressing them has a disproportionately high cost. Unfortunately, some of these failures could burn decades of error budget. If you don’t consider them at all, you may overlook even cheap solutions. You don’t always need the kind of high-quality solutions you design for higher-probability failures, but you should at least consider whether a low-cost mitigation—even if it only partially reduces the impact—is feasible.
-->

通常情况下，复杂系统的可靠性工作侧重于以可接受的成本在高质量水平上最大限度地提供服务可用性。对许多组织来说，五九（99.999 %）SLO 是一个实用的上限（特别是如果用户通过互联网等下-SLO 系统获取服务）。投资解决剩余的失败（~0.001%），特别是解决这些失败的成本过高。可惜，其中一些失败可能燃烧数十年错误预算 。即便廉价的解决方案，也不应该总是需要你为高概率故障设计出那种高质量的解决方案，但至少你应该考虑一下，

<!-- English original
**Not worth the effort**
-->

**值得我们付出很多努力**

<!-- English original
After assessing low-probability and high-impact risks, you might conclude that any form of investment in them makes little sense because the available mitigation options don’t sufficiently reduce the risk. That may be the right conclusion. However, consider periodically revisiting these deferred risks to reassess new options in the ever-changing technical landscape.
-->

在评估低概率和高影响风险之后，你可能会得出结论，对风险的任何投资形式都毫无意义，因为现有的缓解方案不足以降低风险。这可能是一个正确的结论。然而，考虑定期重新审查这些递延风险，重新评估不断变化的技术格局中的新备选方案。

<!-- English original
Importantly, investment in resilience may not always result in a technical implementation; instead, it might involve changes to processes or training for incident responders. In practice, teams design a range of solutions to handle specific failure classes and reduce the frequency and duration of outages. Resilience <a id="ref-id2429"></a>improvements might be:
-->

重要的是，投资韧性不一定能导致技术执行；相反，它可能涉及改变程序或对事件应对者进行培训。在实践中，团队设计了一系列解决方案来处理具体的故障类，并减少频率和持续时间服务中断。韧性 <a id="ref-id2429"></a> 改进方式可以是：

<!-- English original
**Manual**
-->

**手动**

<!-- English original
Reactive activities performed by people (or AI agents) for novel, complex, or infrequent failures or threats.
-->

由人们（或 AI 智能体）为新颖，复杂，或少见的失败或威胁而执行的反动活动。

<!-- English original
**Automated**
-->

**自动**

<!-- English original
Reactive behaviors that are built into the system, correctly configured, and activated automatically to handle *recurring* failures that warrant investment in automation.
-->

系统内建的反动行为，正确配置，并自动启动处理*经常性* 故障，需要投资自动化。

<!-- English original
**Architectural**
-->

**建筑**

<!-- English original
Proactive changes that reduce or eliminate the need for reactive actions (automated or manual) by addressing<a id="ref-id2430"></a> the underlying issue.
-->

主动变化，通过解决<a id="ref-id2430"></a>基本问题，减少或消除采取反应行动（自动化或人工）的必要性。

<!-- English original
<a id="sec-4"></a>
-->

<a id="sec-4"></a>

<!-- English original
### User Expectations
-->

### 用户期望

<!-- English original
When making design <a id="ref-id2431"></a>decisions, remember that your system’s users (e.g., clients of servers, not only the end users of those clients) have reliability and resilience expectations, and they also want to easily understand and manage the actions the system expects of its users.<sup><a id="ref-id2432-marker"></a>[1](#ref-id2432)</sup> This means that *you* should understand those expectations and plan accordingly, weighing what’s required to meet them. Achieving this might necessitate cross-organizational work involving engineering, product, and sales teams. Ideally, you become the voice of the user, advocating for sound trade-offs within those teams and with leadership. This means you’ll need to be informed about the risks, which teams or technologies can help address them, how much to invest, and when to stop.
-->

在做出设计<a id="ref-id2431"></a>决定时，记住你的系统的用户（例如服务器的客户，不仅仅是这些客户的终端用户）具有可靠性和韧性期望，他们也希望能够轻松理解和管理系统期望用户采取的行动。<sup><a id="ref-id2432-marker"></a>[1](#ref-id2432)</sup> 这意味着*来，你来*应该理解这些期望并做出相应的计划，权衡满足这些期望所需要的条件。实现这一目标可能需要跨组织的工作，涉及工程、产品和销售团队。理想的情况是，你成为用户的声音，倡导在这些团队内部和在领导层中作出合理的权衡。需要了解风险、哪些团队或技术能帮助应对风险、投资多少、何时停止。

<!-- English original
With so much potential complexity to consider and manage, a principled approach is needed.
-->

需要考虑和管理如此复杂的问题，需要采取一种原则性办法。

<!-- English original
<a id="ref-ch17_google_s_principles_for_reliability_and_resilience"></a>
-->

<a id="ref-ch17_google_s_principles_for_reliability_and_resilience"></a>

<!-- English original
<a id="sec-5"></a>
-->

<a id="sec-5"></a>

<!-- English original
## Google’s Principles for Reliability and Resilience
-->

## Google 的可靠性与韧性原则

<!-- English original
Google SRE has formalized key lessons learned <a id="ref-gog_resilareliabprinc"></a><a id="ref-resil_princ"></a>(based on experience gained over the years) into a set of principles supporting reliability and resilience. These principles outline a high-level philosophy and provide essential definitions of what is expected from reliable and resilient systems.
-->

Google SRE 已经将关键的经验教训<a id="ref-gog_resilareliabprinc"></a> <a id="ref-resil_princ"></a> （基于这些年来取得的经验）正式化为一套支持可靠性的原则，韧性。这些原则概述了一种高级别的哲学，并为对可靠和有复原力系统的预期提供了基本定义。

<!-- English original
While the principles for *reliability* aim to provide reliable systems by assessing failures and controlling their impact on expected interactions, the principles for *resilience* aim to ensure reliable operation and recovery during failures outside the system’s design parameters. Think of the adaptability of on-call teams or compute resources to address capacity shortages during outages, the effectiveness and continuity of recovery actions, preventing or limiting the duration of outages across multiple services, and controlling the risk of catastrophic loss to ensure business survivability.
-->

*可靠性*的原则旨在通过评估故障和控制其对预期相互作用的影响来提供可靠的系统，而*韧性*的原则则旨在确保在系统设计参数以外的故障中可靠运行和恢复。想想值班团队的适应性或计算资源以解决服务中断期间的能力短缺，恢复行动的有效性和连续性，防止或限制服务中断跨多个服务的持续时间，控制灾难性损失的风险，以确保业务的存活能力。

<!-- English original
The principles cover:
-->

这些原则包括：

<!-- English original
**Risk management**
-->

**风险管理**

<!-- English original
Having actionable data that provides situational and historical awareness about the health of systems and teams, and their capacity to handle failures and meet user demand
-->

掌握可操作的数据，提供对系统和团队的健康及其处理故障和满足用户需求的能力的情景和历史认识

<!-- English original
**Change management**
-->

**改革管理**

<!-- English original
Balancing the velocity of system changes against their size to maintain control over system complexity and minimize potential disruption to users
-->

平衡系统变化的速度与规模，以保持对系统复杂性的控制，并尽量减少对用户的潜在干扰

<!-- English original
**Dependency management**
-->

**扶养管理**

<!-- English original
Building system representations to help understand and control how systems depend on each other and work around failures
-->

构建系统表达方式，帮助理解和控制系统如何相互依存，如何围绕故障开展工作

<!-- English original
**Failure domains**
-->

**故障域**

<!-- English original
Deploying systems into independent failure domains to reduce the risk of global outages and enable recovery after failures affecting one or more domains
-->

将系统部署到独立的故障域，以减少全球服务中断的风险，并在一个或多个域发生故障后恢复

<!-- English original
**Overload management**
-->

**超载管理**

<!-- English original
Enabling systems to preserve the most valuable functionality during temporary or sustained excessive traffic and recover fully afterward
-->

使系统能够在临时或持续过度通行期间保持最宝贵的功能，并在其后完全恢复

<!-- English original
**Input validation**
-->

**输入验证**

<!-- English original
Hardening how systems accept data from external sources
-->

系统如何接受外部来源的数据

<!-- English original
**Data resilience**
-->

**数据 韧性**

<!-- English original
Protecting systems from corruption or loss of critical data, preventing system failures, and safeguarding users from data loss
-->

保护系统免遭腐败或重要数据丢失，防止系统故障，保护用户免遭数据丢失

<!-- English original
**Qualification**
-->

**资格验证**

<!-- English original
Expecting systems to validate their resilience properties under realistic conditions and in appropriate environments
-->

期望在现实条件下和适当环境中验证其韧性属性的系统

<!-- English original
**Emergency mode**
-->

**紧急模式**

<!-- English original
Ensuring systems and teams can maintain operational control and recover from failures during outages of core services and infrastructure
-->

确保系统和团队能够维持业务控制，并从服务中断核心服务和基础设施的故障中恢复

<!-- English original
We defined these principles because we wanted to focus our organization’s engineering energy. Through Google’s standardized production platform, compliance with many of the principles works by default. As a result, we were able to deprecate an ever-growing number of bespoke solutions and tools.
-->

我们之所以确定这些原则，是因为我们希望集中我们的组织的工程能量。通过 Google 标准化的生产平台，遵守许多原则默认有效。因此，我们得以贬低越来越多的有发言权的解决办法和工具。

<!-- English original
A principles-based approach like Google’s can work for organizations of various sizes. You are in the best position to determine which risks matter most to your internal and external users, customers, or business partners. Use that understanding to influence your take on the principles.
-->

类似 Google 这样的基于原则的做法可以对各种规模的组织有效。您最能确定哪些风险对您的内部和外部用户、客户或商业伙伴最为重要。用这种理解来影响你对原则的接受。

<!-- English original
Defining your own set of principles (and supporting guidance) for resilience and reliability will enable you to focus more of your engineering effort on categorizing common risks, prioritizing them by impact, and selecting actionable remediation strategies. The following sections will help you understand <a id="ref-id2433"></a><a id="ref-id2434"></a>how to apply them.
-->

界定自己的一套原则（和支持性指导）韧性和可靠性将使你能够更多地集中精力于对共同风险进行分类，按影响来排列风险的优先次序，并选择可采取行动的补救战略。以下章节将帮助您理解<a id="ref-id2433"></a><a id="ref-id2434"></a>如何应用。

<!-- English original
<a id="sec-6"></a>
-->

<a id="sec-6"></a>

<!-- English original
### Enforcement Through Technology
-->

### 通过技术手段强制执行

<!-- English original
Because resilience <a id="ref-resil_princ_conf"></a>is everyone’s responsibility, these principles should be incorporated into the design of a system and throughout its lifecycle. The text of a policy or a standard will get you only so far. The resulting resilience should be made testable and validated wherever practical (see [Chapter 14](14-Testing.md#ref-ch14)).
-->

因为韧性 <a id="ref-resil_princ_conf"></a>是每个人的责任，这些原则应该纳入一个系统的设计中，并贯穿整个生命周期。政策或标准文本只能让你得到目前为止。由此产生的韧性应可验证，并在可行时予以验证（见[第 14 章](14-testing.md#ref-ch14)）。

<!-- English original
You might be asking yourself, how do we ensure conformance to these principles? A simplistic answer is to define a rule to follow (a policy), then provide supporting instructions for how to do that (a standard). This kind of documentation is important, but it’s insufficient. The amount of awareness required to build a compliant service is likely to keep increasing. The constant evolution of technology and regulations, combined with shifting and conflicting goals and constraints, can contribute to cognitive overload for your engineers.
-->

你可能问自己，我们如何确保这些原则得到遵守？一个简单化的答案是定义一条遵循的规则（政策），然后提供如何遵循的辅助指示（标准）。此类文件很重要，但还不够。建立合规服务所需的认识量可能不断增加。技术和规章的不断演变，加上不断变化的和相互冲突的目标和限制，可以促使你的工程师认知过重。

<!-- English original
Technological solutions can help keep resilience expectations—and the decisions made to resolve conflicts—organized and applied by default (where practical), ideally without a human in the loop. Adding measurements, platform defaults, and programmatic enforcement to support your policies helps make your resilience goals more tractable.
-->

技术解决办法可以帮助保持韧性期望——以及解决冲突的决定——在（实际可行的情况下）默认情况下组织和适用，最好是没有人参与。添加测量，平台默认，以及支持您政策的程序执行，有助于使您的韧性目标更便于引导。

<!-- English original
At a very high level, you should:
-->

在一个非常高的水平上，你应该：

<!-- English original
**Understand the risks.**
-->

**了解风险。**

<!-- English original
Understand your reliability targets and error budgets, and assess how investments in resilience might affect your ability to stay within those limits. Consider what may help you avoid reaching those limits, and what solutions might be needed if they are exceeded.
-->

了解你的可靠性目标和错误预算，并评估对韧性的投资会如何影响你保持这些限度内的能力。考虑哪些措施可以帮助你避免达到这些限度，如果超过这些限度，可能需要什么解决办法。

<!-- English original
**Use common solutions.**
-->

**使用共同的解决方案。**

<!-- English original
Prioritize migrating to common solutions provided by your organization that offer desirable functionality out of the box.
-->

优先转向贵组织提供的共同解决方案，这些解决方案提供理想的功能。

<!-- English original
**Seek exceptions when common solutions aren’t sufficient.**
-->

**寻求共同解决方案不足的例外。**

<!-- English original
If common solutions don’t support your system’s or team’s needs, seek exceptions from the standards and policy owners to implement a custom solution that meets their expectations. This covers impactful edge cases or novel situations where the better approach is a new approach or a variation of an existing solution.
-->

如果共同的解决方案不能满足您系统或团队的需求，请寻求标准和政策所有者的例外，以实施符合其期望的定制解决方案。这包括影响深远的边缘情况或新情况，即更好的办法是新的办法或现有解决办法的变异。

<!-- English original
**Escalate remaining unacceptable risks.**
-->

**不断加大仍然存在的不可接受的风险。**

<!-- English original
If the cost of a solution substantially exceeds its potential rewards, escalate the issue to leadership so they can decide whether to accept the risk or prioritize additional engineering investment.
-->

如果解决方案的成本大大超过其潜在回报，那么，这一问题就升级为领导，以便他们可以决定是否接受风险或优先进行更多的工程投资。

<!-- English original
When you can provide easy-to-use infrastructure and building blocks that seamlessly enforce the underlying principles, you get something much more effective and efficient, with<a id="ref-id2435"></a> benefits that are:
-->

当您能够提供方便使用的基础设施和构件，以无缝地执行基本原则时，您可以得到更有成效和高效的事物，其<a id="ref-id2435"></a>的好处是：

<!-- English original
**Durable**
-->

**持久性**

<!-- English original
You’re probably familiar with the “superpower” of platforms—effective platforms hide technical complexity, offering users a smaller set of useful and safe controls. Even without a platform, defining and providing standalone solutions for the principles you’ve prioritized will improve the velocity and cost of achieving and maintaining conformance. To ensure durability, you must continue measuring the effectiveness of those solutions (e.g., through metrics such as usage, time to completion, and rates of complaints or praise) as feedback signals for ongoing investment. As your base of standalone solutions grows, you may eventually choose to build your own platform to host your reliability, resilience, and security practices.
-->

提供更小的一套有用和安全的控制。即便没有平台，定义和提供独立解决方案，以落实和保持合规性，为确保持久性，你必须继续衡量这些解决方案的有效性（例如，通过使用、完成时间和投诉或赞扬率等衡量标准），作为持续投资的反馈信号。随着你独立解决方案基础的不断增长，你最终可能选择建立自己的平台来主机运行你的可靠性，韧性，以及安全实践。

<!-- English original
**Compounding**
-->

**复合**

<!-- English original
An organization’s production practices naturally evolve over time. When those practices are codified in technology, changes are less costly and less disruptive. Complete components or layers of the technical stack can be replaced safely, with excellent cost-benefit ratios. Contrast that with changing policies or instructions and waiting for people to notice, adjust their thinking, and go through a process of trial and error to reach a new steady state. Such changes are slower and reduce the cognitive capacity engineers have available for top-of-mind priorities—or, more realistically, the top-of-mind priorities perpetually delay your ability to effect policy changes.
-->

一个组织的生产做法自然而然地随着时间演变。如果将这些做法编入技术，变化的成本就会降低，破坏性也会降低。技术堆栈的完整部件或层可以安全地更换，并具有出色的成本效益比率。与改变政策或指示，等待人们注意，调整思想，经历试验和错误的过程，以达到一个新的稳定状态，相矛盾。这样的改变比较慢，减少了那些可以用于最优先的认知能力工程师们，或者更现实地说，最优先的认知能力永远拖延了你们实现政策变化的能力。

<!-- English original
The concepts defined here are critical to keeping resilience agile. Threats emerge quickly, and their impact may be either tolerable or not deferrable. Therefore, the organizational capability to make changes fast (both proactive and reactive) is also part of being resilient. Using technology can effectively build that flexibility into your organization’s resilience norms and practices. Implementing resilience expectations as code or procedures makes resilience durable, discoverable, and reusable for greater effect. Changes to these implementations can be rolled out quickly, while ensuring everyone learns about updates to familiar<a id="ref-id2436"></a> procedures.
-->

此处定义的概念对于保持韧性敏捷性至关重要。威胁迅速出现，其影响可能是可以容忍的，也可能是不可推延的。因此，组织迅速（主动和被动）变革的能力也是复原力的一部分。运用技术可以有效地将这种灵活性纳入贵组织的韧性规范和做法中。执行韧性期望作为代码或程序使韧性持久，可发现，可重复使用，以产生更大的效果。对这些执行的修改可以迅速推出，同时确保每个人都了解对熟悉的程序的更新<a id="ref-id2436"></a>。

<!-- English original
<a id="sec-7"></a>
-->

<a id="sec-7"></a>

<!-- English original
### The Role of Uniformity
-->

### 统一性的作用

<!-- English original
Solutions for <a id="ref-id2437"></a>resilience should be simple wherever possible. Complex plans or methods might work, but resilience *must* work. Simpler systems and interactions are easier to understand, build, verify, debug, and maintain.
-->

<a id="ref-id2437"></a> 韧性 解决方案应尽可能简单。复杂的计划或方法可能可行，但韧性 *必须* 可行。较简单的系统和相互作用更容易理解，构建，验证，调试和维护。

<!-- English original
Uniformity can help reduce complexity. Increased uniformity of tooling, standards, and policies across production reduces cognitive load and improves cost efficiencies. However, forcing <a id="ref-id2438"></a>standardization could undo those savings if it ignores the nuanced requirements of different applications. It’s important to recognize when a specific application requirement merits a bespoke solution, as well as to allow developer teams to compensate in bespoke ways.
-->

统一性有助于减少复杂性。提高工具、标准和整个生产政策的统一性，可减少认知负担，提高成本效益。然而，如果强制<a id="ref-id2438"></a>标准化忽略不同应用的细微要求，那么就可能抵消这些节省。以及让开发团队以言语方式进行补偿。

<!-- English original
It takes intent to find and maintain the right level of uniformity. A combination of empathy and rigor is needed to eliminate unnecessary complexity without making developers’ lives unnecessarily hard. We recommend ongoing discussions on how the needs of different organizational units align, how organizational units converge on practices and tooling choices locally, and how lessons learned are shared globally.
-->

它需要找到并保持适当的统一水平。需要将同情和严谨结合起来，以消除不必要的复杂性，而不会使开发商的生活变得不必要的困难。我们建议继续讨论不同组织单位的需要如何协调，组织单位如何就当地的做法和工具选择达成共识，以及全球如何分享经验教训。

<!-- English original
A related consideration <a id="ref-id2439"></a><a id="ref-id2440"></a>is the difference in uniformity between new (greenfield) and existing (brownfield) systems. With new systems, you have the opportunity to design and enable all applicable solutions before they go into production. Existing systems, however, must be changed carefully to adopt those same solutions, taking into account each system’s unique requirements, as well as the risks and costs of modifying production systems. With this in mind, you’ll need to choose your focus carefully. Making solutions easier to adopt in greenfield systems will limit the expansion of the number of brownfield systems that don’t have them. You can then focus on implementing solutions in the most critical brownfield systems first. The resulting simpler, more uniform production environment will deliver greater resilience at lower cost while helping your technical ecosystem become more reliable by default.
-->

一个相关的考虑因素<a id="ref-id2439"></a><a id="ref-id2440"></a>是新（绿地）和现有（褐地）系统在统一上的区别。有了新系统，你有机会在一切适用解决方案投入生产之前，设计和启用这些解决方案。然而，必须仔细修改现有的系统，以便采用同样的解决办法，同时考虑到每个系统的独特要求以及修改生产系统的风险和成本。需要仔细选择重点。将限制没有棕色的棕色的系统数量。然后，你可以首先在最关键的棕色地系统集中实施解决方案。由此而来的更简单，更统一的生产环境将以更低的成本提供更大的韧性，同时帮助你的技术生态系统默认变得更加可靠。

<!-- English original
<a id="ref-ch17_risk_management"></a>
-->

<a id="ref-ch17_risk_management"></a>

<!-- English original
<a id="sec-8"></a>
-->

<a id="sec-8"></a>

<!-- English original
## Risk Management
-->

## 风险管理

<!-- English original
Risk management can <a id="ref-rskman"></a><a id="ref-resil_riskman"></a>directly influence technical investment strategies. Clearly articulated risks help an organization determine which risks to prioritize, and teams and leadership play distinct roles in enabling effective and accurate comparisons between them. One key goal is assessing the probability and impact of risks, although this can be nonscientific and subjective. Another is assessing the feasibility and cost of robust and durable remediations.
-->

风险管理可以<a id="ref-rskman"></a><a id="ref-resil_riskman"></a>直接影响技术投资战略。明确阐述的风险有助于一个组织确定哪些风险需要优先处理，团队和领导在促成有效、准确的相互比较方面发挥着不同的作用。一项关键目标是评估风险的概率和影响，尽管这可能是非科学和主观的。另一个是评估可靠和持久的补救的可行性和成本。

<!-- English original
To help make risk decisions actionable, system designs should enable the collection of data about failures that have already happened or could happen. This data should be gathered across all systems and all layers of the production stack. Each part of the organization should contribute what it observes, using a common framework for expressing risk attributes. For example, methods such as STPA and CAST (discussed in [Chapter 12](12-Safety-Engineering-for-SRE-with-STPA-and-CAST.md#ref-ch12)) and Disaster Resilience Testing (discussed in [“Disaster Recovery and Resilience”](14-Testing.md#ref-ch14_disaster_recovery_and_resilience)) provide structured ways for systems and teams to identify risks
-->

为了帮助风险决策能够付诸行动，系统设计应能够收集已经发生或可能发生的故障的数据。这些数据应收集到所有系统和生产堆栈的所有层。组织的每一部分都应利用一个共同框架来表达风险属性，作出自己所观察到的贡献。例如，STPA 和 CAST（在[第 12 章](12-safety-engineering-for-sre-with-stpa-and-cast.md#ref-ch12)中讨论）和灾害韧性测试（在[“灾后恢复和韧性”](14-testing.md#ref-ch14_disaster_recovery_and_resilience)中讨论）等方法为系统和团队识别风险提供了结构化方法。

<!-- English original
Armed with this data, the organization can decide whether to accept a given risk or invest in appropriate <a id="ref-id2441"></a><a id="ref-id2442"></a>changes to architecture, automation, or operational responses.
-->

与这些数据结合，组织可以决定是否接受特定的风险，或者投资适当的<a id="ref-id2441"></a><a id="ref-id2442"></a> 改变架构，自动化，或者操作响应。

<!-- English original
<a id="sec-9"></a>
-->

<a id="sec-9"></a>

<!-- English original
### The Role of Teams
-->

### 团队的作用

<!-- English original
Teams need actionable<a id="ref-id2443"></a><a id="ref-id2444"></a><a id="ref-id2445"></a> data to make informed decisions on risks within the technical stack of the systems they develop or maintain. This is the *vertical* view of<a id="ref-id2446"></a> the ecosystem risks. Risk-finding methodologies such as STPA and CAST uncover risks and shine light on patterns and opportunities, but that’s not *data*. Data is what lets us quantify our reliability and resilience posture or confirm risk hypotheses. It can serve as further input for those methodologies.
-->

团队需要可操作 <a id="ref-id2443"></a><a id="ref-id2444"></a><a id="ref-id2445"></a>数据，以便在开发或维护的系统的技术堆积中就风险作出知情的决定。这是*垂直*观点<a id="ref-id2446"></a>生态系统风险。风险调查方法，如 STPA 和 CAST 揭示风险，并照亮模式和机会，但这并不是*数据*。数据让我们能量化我们的可靠性和韧性姿态或确认风险假设。它可以作为这些方法的进一步投入。

<!-- English original
For example, teams are expected to record the impact and contributing factors of outages and act on this data to ensure the expectations of end users, customers, or <a id="ref-id2447"></a>business partners are met.
-->

例如，团队要记录服务中断的影响和促成因素，并根据这些数据采取行动，以确保满足最终用户，客户或<a id="ref-id2447"></a>商业伙伴的期望。

<!-- English original
For consistent results:

- *Reactively*, teams should track resolution of contributing factors of outages, known architectural weaknesses, rate of change, efficiency of alerting and supervision, and system degradation before the degradation becomes user-visible.
- *Proactively*, teams should focus on the criticality and cross-dependencies of components, system degradation from which full recovery may not be possible, and anything else that can lead to products being unable to restart after failure.
-->

取得一致成果：

- *反应*，团队应跟踪导致服务中断的成因解析，已知的建筑缺陷，变化率，告警的效率和监督，以及系统退化后才能被用户所察觉。
- *主动*，团队应注重组件的临界性和交叉依赖性，系统退化，从中可能无法完全恢复，以及可能导致产品在故障后无法重启的其他任何因素。

<!-- English original
This data enables teams to adjust engineering investment based on cost versus risk, test coverage and results, demonstrated track record, and remaining error budgets, helping reduce or eliminate repeat outages and avoid or shorten novel outages.
-->

这些数据使各团队能够根据成本与风险，测试覆盖范围和结果，显示的成绩记录，以及剩余错误预算来调整工程投资，帮助减少或消除重复服务中断，避免或缩短新颖服务中断。

<!-- English original
Teams are expected to take end-to-end responsibility for the resilience of all interactions by their systems. This includes how failures affect clients (users or other systems), operations, preparedness for recovery, and failure containment, in addition to the factors mentioned previously. Assessments must be proactive, especially for lower-probability, higher-impact failures with little or no observed history.
-->

团队预计将承担对其系统所有互动的端对端责任韧性。这包括失败如何影响客户（用户或其他系统）、业务、恢复准备和失败控制，以及前面提到的因素。评估必须积极主动，特别是针对低概率、高影响、很少或没有观察到历史的失败。

<!-- English original
If data shows that interactions between systems cause outages, the teams that own those systems must cooperate. Organizational leadership is responsible for identifying and addressing gaps in ownership and the bystander effect (when no one responds because everyone assumes someone else will).
-->

如果数据显示系统之间的相互作用导致服务中断，拥有这些系统的团队必须合作。组织领导负责查明和解决所有权方面的差距和旁观者效应（因为每个人都认为别人会这样做）。

<!-- English original
<a id="sec-10"></a>
-->

<a id="sec-10"></a>

<!-- English original
### The Role of Leadership
-->

### 领导层的作用

<!-- English original
The data from <a id="ref-id2448"></a><a id="ref-id2449"></a><a id="ref-id2450"></a>individual teams can be recorded and aggregated across entire organizational areas, to enable broader analysis. As a result, standards and guidance can be developed (think back to uniformity), allowing teams to prioritize reliability and resilience issues using central guidance so their systems don’t lag behind minimum standards. The goal is to shape the local optimizations teams make to improve overall reliability and resilience. This<a id="ref-id2451"></a> is the *horizontal* view of the ecosystem risks.
-->

<a id="ref-id2448"></a> <a id="ref-id2449"></a> <a id="ref-id2450"></a> 各个团队的数据可以记录和汇总到整个组织领域，以便进行更广泛的分析。因此，可以制定标准和指导（回想统一性），允许团队利用中央指导来优先处理可靠性和韧性问题，以便他们的系统不会落后于最低标准。目标是塑造本地优化团队制作的提高整体可靠性和韧性。这<a id="ref-id2451"></a>是生态系统风险的*水平*观点。

<!-- English original
One example of central guidance is that observability data should be collected before, during, and after failures. The combined insights from this data cover the full failure lifecycle (from good state to bad state and back again), supporting analysis and helping meet the observability objectives described in [“Observability and Monitoring”](19-SRE-at-the-Tipping-Point.md#ref-ch19_observability_and_monitoring). This matters in production and during development. For example, you can use failure injection to observe system behavior both when it is introduced and when the failure is removed, after varying durations (see [“Fault Injection Testing”](14-Testing.md#ref-ch14_fault_injection_testing)). The first part targets response to the failure, while the second part targets recovery after the failure—is recovery automated or manual, partial or complete, slow or fast? In addition, how closely does observability match the changes in behavior? It also allows you to observe whether the behavior is stable or varies with time (perhaps unexpected side effects kick in).
-->

中央指导的一个例子是可观测性数据应在失败之前、期间和之后收集。这些数据的综合见解涵盖了全故障生命周期（从好状态到坏状态再回到），支持分析并帮助实现[“可观测性和监控”](19-sre-at-the-tipping-point.md#ref-ch19_observability_and_monitoring)中所述的可观测性目标。这在生产和开发过程中都很重要。例如，可以在引入系统时和在移除系统时，在经过不同持续时间后，使用故障注入来观察系统行为（见[“注射错误测试”](14-testing.md#ref-ch14_fault_injection_testing)）。第一部分针对故障的反应，第二部分针对故障后的恢复——是恢复自动化或人工的、部分或完整的、缓慢的或快速的？此外，可观测性与行为变化的对应程度有多高？这也允许您观察行为是否稳定，或者随时间而变化（可能意外副作用踢入）。

<!-- English original
When evaluating risk and performance horizontally across the organization, leadership should pose the same risk questions to all critical product, system, and development/ops teams. This can be done through any suitable means, such as making data queries, building novel observability data, or simply talking to individuals (e.g., technical leads or advisory boards). The answers, representing *new and actionable* data on reliability or resilience, can then become part of the organization’s aggregate knowledge (e.g., reports) presented to the relevant stakeholders.
-->

在全组织横向评价风险和业绩时，领导应向所有关键产品、系统和发展/业务团队提出同样的风险问题。这可以通过任何适当的手段实现，例如进行数据查询，构建新颖可观测性数据，或者简单地与个人交谈（例如技术领导或咨询委员会）。答复代表*新的和可采取行动的*关于可靠性的数据或韧性，然后可以成为该组织向有关利益相关方提供的总知识（例如报告）的一部分。

<!-- English original
<a id="sec-11"></a>
-->

<a id="sec-11"></a>

<!-- English original
### Probabilities
-->

### 概率

<!-- English original
Accuracy in risk <a id="ref-rskman_failprob"></a><a id="ref-res_rskman_failprob_rskman"></a><a id="ref-failprob_rskman"></a>assessment can be quite challenging. The classic risk formula—multiplying likelihood by impact—doesn’t provide useful values when either probability or impact is very low. This is fine for low-impact failures, because mishandling them has a natural upper limit on consequences. But resilience is more concerned with the low-probability failures with high impact, because these failures can have consequences that affect business survivability (and most organizations target maximum survivability). Therefore, failure probability guides the design for resilience. This<a id="ref-id2452"></a> is the *cost-based* view of ecosystem risks.
-->

准确的风险<a id="ref-rskman_failprob"></a><a id="ref-res_rskman_failprob_rskman"></a><a id="ref-failprob_rskman"></a>评估可能相当具有挑战性。典型的风险公式 -- -- 乘以撞击的可能性 -- -- 在概率或影响非常低的情况下，没有提供有用的价值。低影响故障则无妨，因为处理不当对后果有自然的上限。但韧性更关注影响较大的低概率故障，因为这些故障可能带来影响企业生存能力的后果（大多数组织都瞄准最大生存能力）。因此，故障概率指导设计韧性。这<a id="ref-id2452"></a>是*成本计算*对生态系统风险的看法。

<!-- English original
For high- and medium-probability failures, regardless of impact, we recommend developing and handling scenarios that are low cost to execute and maintain. These mitigations should be enabled by default or be trivial and safe to actuate manually. Start with failures that can be resolved easily, completely, and across the largest possible portion of your infrastructure. Self-healing practices are preferred, so that issues are resolved more quickly and engineers get paged less. Server throttling, rate limiting, and rollout blocks are examples of mechanisms that contain (limit) failures. Continuous probing of required behaviors against a server instance where all optional dependencies are disabled (via failure injection) is one way to validate resilient behaviors.
-->

对于高中概率的失败，无论影响如何，我们建议制定和处理成本低的情景，以便执行和保持。这些缓解措施应默认允许，或微不足道，而且可以手动启动。开始于失败，这些失败可以轻易地，完全地，并且跨越你们基础设施中最大的部分。更喜欢自我治疗的做法，这样问题就能够更快地得到解决，工程师的呼号也更少。服务器节流、限制速度和推出块是包含（限制）故障的机制的例子。持续针对所有可选依赖性都禁用（通过失败注入）的服务器实例进行所需行为的检测，是验证弹性行为的一种方式。

<!-- English original
For lower-probability failures with *low* impact, explicitly accept the risk—defer all work, but keep the items in your backlogs or risk registers.<sup><a id="ref-id2453-marker"></a>[2](#ref-id2453)</sup>
-->

对于具有*低级*影响的低概率故障，明确接受风险——推迟所有工作，但将项目保留在积压或风险登记册中。<sup><a id="ref-id2453-marker"></a>[2](#ref-id2453)</sup>

<!-- English original
For lower-probability failures with *high* impact, we recommend a different strategy. First, prepare a plan for how you would handle such failures today. If you aren’t satisfied with the predicted outcome or the robustness of that plan, you have work to do. For each failure’s plan, estimate the costs of implementing a reliable solution. Then, you’re ready to define the order in which engineering should churn through them, and how many months or years it will take. Don’t try to put engineering solutions in place to remediate all risks right away; instead, focus on addressing a few risks fully first, then move on to the next-highest-value risks. Here’s a rough guideline to prioritize the risks, from highest to lowest:

1. Your system has already experienced the failure (e.g., accidentally deleting data).
2. Your system hasn’t experienced the failure, but others have (e.g., unrecoverable backups).
3. No one in your organization has experienced the failure, but most recognize its realism (e.g., in-flight data corruption).
4. All the rest (known unknowns).
-->

对于具有*高档*影响的低概率故障，我们建议采用不同的策略。首先，你准备一个计划如何处理今天的失败。如果你对计划预期的结果或力度不满意，对于每个失败的计划，估计执行可靠解决办法的费用。工程工程需要经过多少个月或几年。而不是试图立即出台工程解决方案来补救所有风险；而是首先专注于解决少数风险，然后转向价值最高的风险。以下是从最高到最低的风险排序的粗略准则：

1. 您的系统已经经历过失败（ 例如，不小心删除数据）。
2. 系统没有经历失败，但其他系统（如无法恢复的备份）也有。
3. 贵组织中没有人经历过失败，但大多数人都承认其现实主义（如飞行中的数据腐败）。
4. 余皆（已知无名）。

<!-- English original
All scenarios (plans and behaviors) need regular testing. For more information on appropriate methods, refer to [Chapter 14](14-Testing.md#ref-ch14).
-->

所有情景（计划和行为）都需要定期测试。关于适当方法的更多信息，请参见[第 14 章](14-testing.md#ref-ch14)。

<!-- English original
In summary, risk management should “shift left” the key decisions needed to deliver the appropriate amount of resilience, moving them toward the earlier stages of the software development lifecycle. This can be done by using a combination of data about risks and performance in the face of failures, fed through distributed teams to central leadership, and prioritized by probability, impact, and<a id="ref-id2454"></a><a id="ref-id2455"></a><a id="ref-id2456"></a> engineering feasibility.
-->

总之，风险管理应“转移”交付适当数量韧性所需的关键决定，使之进入软件开发生命周期的早期阶段。可以通过综合使用关于面对失败的风险和表现的数据，通过分布的团队向中央领导层提供，并按照概率，影响，以及<a id="ref-id2454"></a><a id="ref-id2455"></a><a id="ref-id2456"></a>工程可行性确定优先顺序来完成这项工作。

<!-- English original
<a id="ref-ch17_change_management"></a>
-->

<a id="ref-ch17_change_management"></a>

<!-- English original
<a id="sec-12"></a>
-->

<a id="sec-12"></a>

<!-- English original
## Change Management
-->

## 变更管理

<!-- English original
While necessary,<a id="ref-rskman_chngman"></a><a id="ref-res_chngman"></a><a id="ref-chngman_rskman"></a> technology changes are a continuous source of risk. The larger the scope of a change, the larger the area potentially affected, necessitating greater safety considerations before, during, and after the change. In addition, changes compound across all systems, teams, and workflows involved in production and operations.
-->

虽然有必要，但<a id="ref-rskman_chngman"></a><a id="ref-res_chngman"></a><a id="ref-chngman_rskman"></a>技术变化是持续的风险源。变化的范围越大，可能受影响的地区就越大，因此有必要在变化之前、期间和之后进行更多的安全考虑。此外，涉及生产和业务的所有系统、团队和工作流程都存在变化。

<!-- English original
Google avoids changing too many things in production too quickly. This includes making a single update to too many components and making multiple updates to the same component. The core issue is the tension between the need for development velocity and the need for understandable, manageable systems. As systems are becoming more complex and evolving more rapidly, especially in the AI era, the following points are becoming increasingly evident:
-->

Google 避免生产中改变太多的东西太快。这包括对太多组件进行单一更新，并对同一组件进行多次更新。核心问题是发展速度的需要和可理解、可管理系统的必要性之间的紧张关系。随着系统越来越复杂，发展越来越迅速，特别是在 AI 时代，以下几点越来越明显：系统在发展过程中，在发展过程中，系统在发展过程中越来越迅速，在发展过程中，在形成一个系统的过程中，系统在发展过程中，系统越来越复杂，在发展过程中越来越迅速。

<!-- English original
**Velocity is crucial.**
-->

**速度至关重要。**

<!-- English original
Rapid development is essential to keep pace with the demands of the business and to respond to failures.
-->

迅速发展对跟上企业的要求和应对失败至关重要。

<!-- English original
**Small changes are necessary.**
-->

**需要小幅改变。**

<!-- English original
Changes must be small and manageable to allow for easier reasoning about the system’s behavior, especially when the complexity of interactions between systems grows superlinearly.
-->

变化必须是小的，可以管理，以便更容易地推理系统的行为，特别是在系统之间互动的复杂性超线性增长的情况下。

<!-- English original
**Balance is key.**
-->

**平衡是关键。**

<!-- English original
If changes are too small, the rate of development slows. If changes are too large, the impact on systems becomes too complex to reason about, leading to reliability issues.
-->

如果变化太小，发展速度就会放慢。如果变化太大，对系统的影响变得过于复杂，无法解释，导致可靠性问题。

<!-- English original
Google’s change management policies and standards help engineers understand and manage the risks inherent to changes of any scale. In this section, we’ll cover some practices that build resilience to changes throughout<a id="ref-id2457"></a><a id="ref-id2458"></a><a id="ref-id2459"></a> a system’s lifecycle.
-->

Google 变革管理政策和标准帮助工程师理解和管理任何规模的变化所固有的风险。将报导一些将韧性 构建成整个<a id="ref-id2457"></a><a id="ref-id2458"></a><a id="ref-id2459"></a>系统生命周期的变化的做法。

<!-- English original
<a id="sec-13"></a>
-->

<a id="sec-13"></a>

<!-- English original
### Progressive Rollout
-->

### 渐进式发布

<!-- English original
Changes of all <a id="ref-rskman_chngman_progrol"></a><a id="ref-res_chngman_progrol"></a><a id="ref-chngman_rskman_progrol"></a>types (e.g., to binaries, data, or configuration, or when running experiments) should be made with progressively increasing scope and at rates that allow for failure detection in the earliest rollout phases. Detection must occur early enough to mitigate impact and establish confidence that SLOs won’t be affected in the subsequent rollout phases. A simple goal here is to identify unexpected behaviors before they can affect a large proportion of serving capacity and burn an uncomfortable portion of the error budget.
-->

所有<a id="ref-rskman_chngman_progrol"></a><a id="ref-res_chngman_progrol"></a><a id="ref-chngman_rskman_progrol"></a>类型（例如，对二进制，数据或配置，或运行实验时）的改变，应逐步扩大范围，并达到允许在最早的推出阶段发现故障的速度。探测必须及早进行，以减缓影响，并建立信任，即：SLO 未来推出阶段不会受到影响。这里一个简单的目标就是在无法识别出意料的行为之前，先识别出它们可以影响很大一部分服务容量，并燃烧其中不适的部分错误预算。

<!-- English original
Changes to data <a id="ref-id2460"></a>used across multiple failure domains contain a special risk. This category of risk includes global data, where there’s the expectation of consistency in every failure domain, and therefore changes must be made in multiple places at once. Global data must be specifically identified, and progressive rollouts shouldn’t be skipped for either the data itself or the systems serving it. For example, consider using versioning for database schema and metadata changes, with activation by fast data pushes.
-->

跨多个故障域使用的数据变化<a id="ref-id2460"></a>包含特殊风险。这一类风险包括全球数据，每个故障域都期望一致，因此必须同时在多个地方进行改变。数据本身或服务系统都不应该忽略渐进式发布。例如，考虑使用版本化来进行数据库的图案和元数据变化，同时通过快速数据推力激活。

<!-- English original
When dealing with globally consistent *bad* data, the probability of failures increases in inverse proportion to the time allocated for change supervision (covered in [“Change Supervision”](#ref-ch17_change_supervision)). To compensate for this probability, clients of global data should improve their resilience when handling both expected and unexpected bad data, in a fail-open or fail-closed mode as appropriate for the<a id="ref-id2461"></a><a id="ref-id2462"></a><a id="ref-id2463"></a> use case. We cover this in [“Input Validation”](#ref-ch17_input_validation).
-->

在处理全球一致*不好，你觉得呢？*数据时，失败概率与分配给变革监督的时间（涵盖在[“变化监督”](#ref-ch17_change_supervision)）成反比增加。为了补偿这一概率，全球数据的客户在处理预期和意外不良数据时，应当改善其韧性，酌情采用故障打开或故障关闭模式处理<a id="ref-id2461"></a> <a id="ref-id2462"></a> <a id="ref-id2463"></a> 使用案例。我们用[“投入审定”](#ref-ch17_input_validation)来掩盖这件事。

<!-- English original
<a id="ref-ch17_change_concurrency"></a>
-->

<a id="ref-ch17_change_concurrency"></a>

<!-- English original
<a id="sec-14"></a>
-->

<a id="sec-14"></a>

<!-- English original
### Change Concurrency
-->

### 并发变更

<!-- English original
Avoid making multiple <a id="ref-id2464"></a><a id="ref-id2465"></a><a id="ref-id2466"></a>changes in a single rollout until they have been proven safe individually. For example, updating the binary and the data used by a system are better done independently, as otherwise it might not be clear which change caused the system to behave unexpectedly. Also, don’t start to update your system in multiple zones at the same time; instead, update only one zone in the first stage of your progressive rollout. Wait for subsequent stages to update two zones at the same time, then more than two.
-->

避免在一次推出中进行多次<a id="ref-id2464"></a><a id="ref-id2465"></a><a id="ref-id2466"></a>的更改，直到被证明是单独安全。例如，更新二进制和系统使用的数据比较独立，因为否则可能不清楚是哪个变化导致系统出乎意料地行为。也不要同时在多个区域更新系统，等待后续阶段同时更新两个区，然后超过两个区。

<!-- English original
Any time we change multiple behaviors in a system at the same time, we increase the time, cost, and risk of undoing those changes if necessary. When the effects and side effects of multiple changes interact, failures may take more time to materialize, compound (making the eventual outage worse), and be harder to trace back to the changes responsible for them.
-->

每当我们同时改变一个系统中的多种行为时，我们都会增加时间，成本，以及必要时可能撤销这些改变的风险。当多个变化的影响和副作用相互作用时，失败可能需要更多的时间来实现，复合（使最终服务中断更糟糕），更难追溯到导致这些变化的改变。

<!-- English original
In complex environments like Google’s, changes can be happening in multiple layers of the production stack at the same time. When it’s not possible to serialize all changes, and you’re forced to parallelize changes during a time window, you should avoid changing components that interact with each other. For example, while you are updating an application’s server code, avoid updating the application’s clients or database schema. However, it might be okay to update the network firmware or OS packages of that application’s node. Always serialize changes to the interactions between the application’s client code and server code.
-->

在像 Google 这样的复杂环境中，变化可以同时发生在生产堆栈的多层中。当无法串行所有更改时，并且您被迫在一个时间窗口中同步更改时，您应该避免改变相互相互作用的组件。例如，您在更新应用程序服务器代码时，避免更新应用程序的客户端或数据库计划。或 OS 软件包的节点。总是将应用程序客户端代码和服务器代码之间的交互变化序列化。

<!-- English original
<a id="ref-ch17_change_supervision"></a>
-->

<a id="ref-ch17_change_supervision"></a>

<!-- English original
<a id="sec-15"></a>
-->

<a id="sec-15"></a>

<!-- English original
### Change Supervision
-->

### 变更监管

<!-- English original
Changes should be <a id="ref-rskman_chngman_supv"></a><a id="ref-res_chngman_supv"></a><a id="ref-chngman_rskman_supv"></a>supervised (e.g., using automated guardrails) to detect unexpected behaviors introduced to the system, using end-to-end observability signals as close as practical to the system’s end users. Google’s Canary Analysis Service (CAS) can automatically monitor the health of each replica undergoing a change and wait to mark the updated version as live until multiple replicas (canaries) demonstrate the change is safe. For example, CAS will use observability metrics, many of which are already engineered into Google’s production platforms, for CPU/memory usage growth, errors/exceptions, process crashes, prober results, etc. A simpler solution is having monitoring alerts reference a playbook describing how to pause the rollout, investigate whether alerts are related to the change, and resume or roll back.
-->

更改应该由<a id="ref-rskman_chngman_supv"></a><a id="ref-res_chngman_supv"></a><a id="ref-chngman_rskman_supv"></a>监督（例如使用自动护栏），以检测引入系统的意外行为，使用端对端可观测性信号，尽可能接近系统的终端用户。Google 其加那利分析服务（CAS）可以自动监控每个正在经历变化的复制品的健康，并等待将更新的版本标为活的，直到多个复制品（canaris）证明变化是安全的。例如，CAS 将使用可观测性 度量衡，其中许多已经设计成 Google 生产平台，用于 CPU / 记忆用量增长，错误/例外，过程崩溃，prober 结果等。一个简单的解决方案是，有监控告警 参考一本游戏手册，描述如何暂停推出，调查告警 是否与变化有关，并恢复或回滚。

<!-- English original
You might want stronger supervision for systems in the highest criticality tier, such as infrastructure providers or any systems that are required dependencies for many other systems. It’s good practice to understand and observe the health metrics of higher-level clients (clients of the dependents of the changing system). Practically, even though your system looks healthy during a rollout, failures in multiple systems that interact with yours can give sufficient justification to pause and investigate. To codify this supervision, you could include health signals from the <a id="ref-id2467"></a><a id="ref-id2468"></a><a id="ref-id2469"></a>dependents as a signal of your system’s health.
-->

你可能需要对处于最高临界级的系统进行更严格的监督，例如基础设施供应商或许多其他系统需要依赖的任何系统。了解和观察更高层次客户（变化中系统受抚养人的客户）的健康指标是好的做法。几乎，尽管你的系统在推出期间看起来很健康，但是与你的系统相互作用的多个系统的失败，可以提供足够的理由来暂停和调查。需要了解健康情况，包括来自<a id="ref-id2467"></a><a id="ref-id2468"></a><a id="ref-id2469"></a> 的病情信号，

<!-- English original
<a id="ref-ch17_safe_mitigations"></a>
-->

<a id="ref-ch17_safe_mitigations"></a>

<!-- English original
<a id="sec-16"></a>
-->

<a id="sec-16"></a>

<!-- English original
### Safe Mitigations
-->

### 安全的缓解措施

<!-- English original
Teams should know <a id="ref-rskman_chngman_rev"></a><a id="ref-res_chngman_rev"></a><a id="ref-chngman_rskman_rev"></a><a id="ref-mit_revsyschng"></a>what changed in their system and be able to safely revert those changes, using generic or specific mitigations. Some [generic mitigations](https://oreil.ly/F334I) are:
-->

团队应该知道<a id="ref-rskman_chngman_rev"></a><a id="ref-res_chngman_rev"></a><a id="ref-chngman_rskman_rev"></a><a id="ref-mit_revsyschng"></a>他们的系统有什么变化，并且能够安全地恢复这些变化，使用通用或特定的缓解。部分[一般性缓解措施](https://oreil.ly/F334I)为：

<!-- English original
**Drain**
-->

**排水沟**

<!-- English original
Move traffic to other places not showing signs of failure.
-->

将交通移至没有显示故障迹象的其他地方。

<!-- English original
**Roll back**
-->

**退后，退后，退后退后，退下**

<!-- English original
Revert your system to a known-good state. Most commonly, this is your binary (e.g. , if there’s a bug in the code) or your data (e.g., if pipelines built new data incorrectly).
-->

把你的系统还给一个已知的好状态最常见的是，这是您的二进制（例如，如果代码中存在错误）或您的数据（例如，如果管道错误地构建了新数据）。

<!-- English original
**Upsize**
-->

**扩大大小**

<!-- English original
Manage overload or higher serving costs by adding more capacity (e.g., replicas, quotas). This can be expensive and temporary, to buy time for more permanent solutions to scale the system.
-->

通过增加容量（如复制品，配额）来管理超载或更高的服务成本。这可能很昂贵，也是暂时的，为更永久的系统规模解决方案争取时间。

<!-- English original
**Degrade**
-->

**有辱人格**

<!-- English original
Manage overload or other specific conditions by reducing functionality to stay up rather than crash.
-->

通过降低功能来管理超载或其他特定条件，以保持状态而不是崩溃。

<!-- English original
**Block**
-->

**块**

<!-- English original
If you encounter a new “query of death” that consumes excessive resources, or any other client behavior that affects the entire system, have a mechanism to block it.
-->

如果遇到新的“死亡之火”，消耗过多的资源，或影响整个系统的任何其他客户行为，则有阻止这种暴力的机制。

<!-- English original
Using a rollback to revert your system can be a preferable safe mitigation (for binaries, configuration, and data), because you have higher confidence that the previous version will still work (although that’s not always true, for example if the new logic has already changed data in a way that’s incompatible with the old logic). If a rollback isn’t helping (e.g., because the old state can’t be made valid anymore), being prepared to safely complete a roll forward is prudent, too.
-->

使用一个回滚来返回您的系统可以是一种更理想的安全缓解（对于二进制，配置，和数据），因为您对上一个版本仍然会起作用（尽管这并不总是真实的，比如，如果新的逻辑已经以与旧逻辑不兼容的方式改变了数据）有更高的信心。如果回滚没有帮助（例如，旧状态不再有效），准备安全完成前行也是谨慎的。

<!-- English original
You should establish processes to ensure that relevant mitigations are available when needed, routinely tested to work correctly (i.e., make the expected change without unintended side effects), and practiced to ensure people know how to use them and feel comfortable activating them. For example, you may think you can do a rollback but discover during an outage that you can’t. Practice and validate ahead of time.
-->

国家应建立程序，确保在需要时提供相关的缓解措施，定期测试以正确工作（即，在不产生意外副作用的情况下作出预期的变化），并进行实践，以确保人们知道如何使用这些措施，并感到能够自在地激活这些措施。以你为例，你可能认为你可以做一个回滚，但在一个服务中断期间发现你做不到。提前练习和验证。

<!-- English original
Finally, mitigations should still comply with all change management principles: progressive rollouts, concurrency, and supervision. If your system state was changed such that the rollback only creates a new broken state, help yourself<a id="ref-id2470"></a><a id="ref-id2471"></a><a id="ref-id2472"></a><a id="ref-id2473"></a> catch that early.
-->

最后，减缓措施仍应符合所有改革管理原则：渐进式发布、货币化和监督。如果你的系统状态被改变，以至于回滚只创造了一个新的破碎状态，请自便<a id="ref-id2470"></a><a id="ref-id2471"></a><a id="ref-id2472"></a><a id="ref-id2473"></a> 抓住那个早期。

<!-- English original
<a id="ref-ch17_risk_tolerance"></a>
-->

<a id="ref-ch17_risk_tolerance"></a>

<!-- English original
<a id="sec-17"></a>
-->

<a id="sec-17"></a>

<!-- English original
### Risk Tolerance
-->

### 风险承受能力

<!-- English original
There may be <a id="ref-id2474"></a><a id="ref-id2475"></a><a id="ref-id2476"></a>times when your system or organization has unusually low risk tolerance. Changes during these sensitive times require additional scrutiny. Before an important event, you might want to reduce the rate of changes or increase supervision to lessen the probability of an outage. Strategies might include more change progressiveness, less change concurrency, and postponing changes. Which systems are affected, for how long, and to what extent all depend on the situation.
-->

当您的系统或组织的风险承受力异常低时，可能存在<a id="ref-id2474"></a><a id="ref-id2475"></a><a id="ref-id2476"></a>倍。在这些敏感时期的变化需要更多的审查。在一件重要事件之前，你可能想要降低变化率或增加监督，以减少一个服务中断的概率。战略可能包括更渐进的改变、较少的货币变化和推迟改变。哪些系统受到影响，影响时间有多长，以及在多大程度上所有系统都取决于情况。

<!-- English original
Due to heightened sensitivity and the potential for outages, Google has defined and regularly activates operational periods that allow only minimal production changes. During these periods, nonessential code deployments to production systems are paused, to ensure stability and reliability. Several intermediate levels have also been defined to accommodate less sensitive and more routine production situations. Here’s a brief summary of the levels:
-->

由于敏感性提高，并有可能服务中断，Google 已经确定并定期激活了只允许最小生产变化的运行期。在这些时期，生产系统非基本代码部署暂停，以确保稳定性和可靠性。几个中间水平也已经确定，以适应不太敏感和更常规的生产情况。以下是各级别简略：

<!-- English original
**Normal sensitivity**
-->

**正常的敏感性**

<!-- English original
Proceed with feature development and rollouts according to standard production practices.
-->

继续按照标准生产做法进行特色开发和推出。

<!-- English original
**Medium sensitivity**
-->

**中等敏感度**

<!-- English original
Proceed as usual with routine builds and rollouts, but postpone changes deemed high risk by the team.
-->

照常进行例行建设和推出，但推迟了团队认为高风险的变更。

<!-- English original
**High sensitivity**
-->

**高度敏感性**

<!-- English original
Reduce rollouts to only change types considered low-scope or high-value: break fixes, routine quota changes, location-isolated infrastructure turnups, or critical security fixes.
-->

将推出范围缩小到仅被视为低范围或高价值的更改类型：断开修正、例行配额变更、位置隔离的基础设施转接或关键安全修复。

<!-- English original
**Highest sensitivity**
-->

**最高的敏感性**

<!-- English original
Pause all elective production changes and any in-flight rollouts; only break fixes and critical security fixes may continue.
-->

暂停所有选用生产改变和任何飞行中推出；只有断裂修正和关键安全修正才能继续进行。

<!-- English original
You could develop and follow a similar practice to apply, for example, during high-traffic holiday periods when staff levels are lower, or when your company is preparing for an important launch and wants to minimize the possibility of disruptions.
-->

你可以制定并遵循类似的做法，例如在工作人员级别较低的高交通假日，或当你的公司正在准备一个重要的启动，并想尽量减少中断的可能性时。

<!-- English original
<a id="sec-18"></a>
-->

<a id="sec-18"></a>

<!-- English original
### Defense in Depth
-->

### 纵深防御

<!-- English original
As a general <a id="ref-id2477"></a><a id="ref-id2478"></a><a id="ref-id2479"></a><a id="ref-id2480"></a>principle, problems should be detected as early as possible throughout the software development lifecycle and during change management. Ideally, you would want all changes to production, manual and automated, to be implemented so that they can be proactively blocked when unforeseen extraordinary circumstances warrant it. Remember that for any breaking change that is caught by tests and blocked from rolling out, or detected by the application during a data push, your application shows resilience by avoiding the need for incident responders to apply mitigations. We can offer two examples of Google’s approaches: feature flags and emergency stops.
-->

作为一般<a id="ref-id2477"></a><a id="ref-id2478"></a><a id="ref-id2479"></a><a id="ref-id2480"></a>原则，在整个软件开发生命周期和变革管理期间，应尽早发现问题。理想的情况是，你希望对生产、手工和自动化的所有改动都得到实施，以便在意外非常情况需要时，能够主动加以阻止。记住，对于任何被测试所抓住并被阻挡于推出的突破性变化，或在数据推力过程中被应用程序检测到的，您的应用程序通过避免事件响应者应用缓解的必要性来显示韧性。以 Google 为例：特写旗和紧急停机。

<!-- English original
A *feature flag* is a coding practice where changes with potentially high impact are fully implemented but disabled until a configuration flag is changed from the default “disabled” to “enabled.” This can be used when introducing incompatible behaviors or changes to global data or systems that generate such data. This solution makes the rollback a matter of a simple configuration change, without concurrent unrelated changes. Feature flags generally have fewer dependencies than a binary rollback: they don’t require fetching binaries, modifying the filesystem, or rebuilding containers. If disabling a behavior is safe, using feature flags can shorten outages. For maximum value, developers should consistently follow the guidance for adequately implementing them (e.g., including feature flags for all current features and maintaining flag hygiene, so flags are easy to reason about and use safely).
-->

A *特性旗* 是一种编码做法，在其中，潜在影响较大的变化被完全执行，但被禁用，直到配置旗从默认的“残疾”改为“启用”为止。这可用于引入不兼容的行为或改变生成此类数据的全球数据或系统。这个解决方案使得回滚是一个简单的配置改变问题，没有同时发生的不相关的改变。特性旗的依赖性一般比二进制要少回滚：它们不需要获取二进制，修改文件系统，或重建容器。如果解除行为能力是安全的，使用特征旗可以缩短服务中断。为了达到最大价值，开发者应当始终如一地遵循指南，以充分加以实施（例如，包括所有当前特性的特征旗帜，并保持旗帜卫生，因此旗帜容易被合理解释和安全使用）。

<!-- English original
An *emergency stop* tells the system to stop its activities or to change its behaviors, in some predefined and inherently safe ways. That safety is necessary for reliability, but it also plays into psychological safety when deciding to activate a mitigation. For example, Google has a system that updates the kernel and firmware on machines. It’s possible to pause changes to some or all machines if we’re seeing unexpected behaviors and don’t yet understand the contributing factors. Because activating this emergency stop can be highly visible, people need confidence that it won’t introduce new failures and that the rollout can be resumed if another more critical migration is being delayed.
-->

An *紧急停车站* 告诉系统停止活动或改变行为，以某种预先定义和内在安全的方式。这种安全对于可靠性是必要的，但在决定启动缓解时，它也起到心理安全感的作用。例如 Google 有一个系统，在机器上更新内核和固件。可能暂停某些或所有机器的改变，民众需要信心，相信这不会带来新的失败，并且如果再推迟更关键的移民，还会恢复推出。

<!-- English original
In summary, a set of independent systems should monitor the overall health of a system’s software stack and its runtime environment, slowing down or stopping ongoing changes if disruptions are detected. Signals from the system’s clients can provide situational awareness that helps assess the health of systems undergoing change. If you can alert when more outages are being declared compared to a recent baseline, teams can be proactively prompted to look for contributing factors outside their systems, making incident response more effective.
-->

总之，一套独立的系统应监控一个系统的软件堆的总体健康状况及其运行时间环境，如果发现中断，则减缓或停止正在进行的变化。来自系统客户的信号可以提供情况意识，帮助评估正在发生变化的系统的健康情况。如果可以告警，当比起最近的基线，更多服务中断被宣布时，可以主动地促使各团队寻找系统外的促成因素，使事件响应更加有效。

<!-- English original
<a id="ref-ch17_dependency_management"></a>
-->

<a id="ref-ch17_dependency_management"></a>

<!-- English original
<a id="sec-19"></a>
-->

<a id="sec-19"></a>

<!-- English original
## Dependency Management
-->

## 依赖管理

<!-- English original
Dependency management<a id="ref-id2481"></a><a id="ref-id2482"></a><a id="ref-id2483"></a> is about how your system depends on other systems and how you enable other systems to safely depend on yours. This also applies at the level of components and assets that make up a system.
-->

<a id="ref-id2481"></a> <a id="ref-id2482"></a> <a id="ref-id2483"></a> 依赖性管理是指你的系统如何依赖于其他系统，以及如何使其他系统安全依赖你的系统。这也适用于构成一个系统的组件和资产。

<!-- English original
Teams should actively manage their dependencies and avoid dependencies on systems that do not have appropriate reliability targets to support the system’s reliability needs. When you understand how system parts (e.g., RPC-based microservices, databases) and supply chains (e.g., software libraries, firmware, hardware) affect the overall functions expected by your users, you can more effectively apply engineering effort and manage risks. And when you regularly review dependencies, you can actively respond to changes—for example, you might notice when a small piece of business logic becomes critical but is found to be operating without sufficient reliability for such a dependency.
-->

各团队应积极管理其依赖性，避免依赖没有适当可靠性指标的系统来支持系统的可靠性需要。当理解系统部件（如 RPC-基于微服务，数据库）和供应链（如软件库，固件，硬件）如何影响用户预期的整体功能时，可以更有效地应用工程努力和管理风险。当你定期审查依赖性时，你可以积极响应变化——例如，你可能会注意到，当一个小块商业逻辑变得关键，但被发现在运行时，这种依赖性没有足够的可靠性。

<!-- English original
The more layers in a function’s dependency tree, the more opportunities there are for a single failure to have unintended consequences. Dependency loops (cyclic dependencies) or fragile dependencies can result in a risk of deadlocks or cascading failures at runtime, which could lead to local or global outages. Supply chain failures (external dependencies) can disrupt build pipelines, which could delay outage recovery or business growth. Designing for resilience needs to account for these possibilities.
-->

函数依赖树的层层越多，就越有可能出现一次失败，造成意外后果。依赖性循环（cyclec dependents）或脆弱的依赖性可能导致运行时间出现僵局或连锁故障的风险，这可能导致局部或全球服务中断。供应链的失败（外部依赖性）会干扰管道的建设，这可能会延误服务中断恢复或商业增长。为韧性设计需要考虑这些可能性。

<!-- English original
System developers and operators should be able to:

- *Describe the composition* of the system, so that everyone can have a consistent understanding of how it’s put together and the nature of its dependencies.
- *Document the dependencies* of the system, so that these relationships can be monitored (and optionally enforced), both statically and in real time, according to criticality.
- *Define usage scenarios* for the system, so that its users can understand the safe and predictable ways of depending on it.
- *Declare failure scenarios* handled or not handled by the system, so that its users can make informed decisions about additional resilience they might need to build.
- *Understand the users’ use cases* indirectly supported by the system, so that this signal can influence the prioritization of risk burndown and any relevant compliance efforts.
-->

系统开发者和操作者应能够：

- 系统*描述构成情况*，让每个人都能一致地理解它是如何组合的，以及它的依赖性的性质。
- *文档依赖关系* 系统，这样这些关系就可以被监控（和可选地执行），无论是静态还是实时，根据临界度。
- *定义使用设想方案* 对于系统，使其用户能够理解依赖它的安全而可预测的方式。
- *宣布失败情况* 系统处理或未处理，以便其用户能够就额外韧性做出知情的决定，他们可能需要建立。
- *了解用户的使用大小写* 间接得到系统的支持，这样这个信号就可以影响风险燃烧的轻重缓急和任何相关的遵守努力。

<!-- English original
Combined, these capabilities will help ensure that your organization can analyze, monitor, audit, and enforce interdependencies between systems, to identify and manage resilience risks.
-->

综合起来，这些能力将有助于确保贵组织能够分析、监控、审计和执行系统之间的相互依存关系，以查明和管理韧性风险。

<!-- English original
<a id="sec-20"></a>
-->

<a id="sec-20"></a>

<!-- English original
### Representations and Controls
-->

### 表示方式与控制措施

<!-- English original
Useful dependency <a id="ref-rskman_depman_sysrep"></a><a id="ref-rsil_depman_sysrep"></a><a id="ref-depman_sysrep"></a>management includes processes and tools for two complementary outcomes: representing your systems correctly and having controls for maintaining expectations for the dependencies.
-->

<a id="ref-rskman_depman_sysrep"></a> <a id="ref-rsil_depman_sysrep"></a> <a id="ref-depman_sysrep"></a> 管理包括两个互补结果的流程和工具：正确代表你的系统，并控制维持对依赖的预期。

<!-- English original
Representing your system correctly is the first milestone. You need to account for the full set of production assets that belong to the system, categorized into components and annotated with metadata about environment and type. Production assets include application processes, databases, nodes, and any other resources that allow the system to be built, started, and run in production. Include the most important details for each, and increase granularity where it makes sense.
-->

正确代表你的系统是第一个里程碑。您需要计算属于系统的全部生产资产，分为组件，并附加关于环境和类型的元数据。生产资产包括应用程序、数据库、节点以及任何能够使系统建设、启动和运行投入生产的其他资源。包括每个最重要的细节，并在有道理的地方增加颗粒性。

<!-- English original
Dependency management <a id="ref-id2484"></a><a id="ref-id2485"></a><a id="ref-id2486"></a>controls are your next milestone. First, you need mechanisms to lock down which dependencies a component is allowed—for example, by checking compiled-in libraries or allowed RPC endpoints against defined ACLs at build, configuration, startup, or runtime, as appropriate. Second, set up alerts for violations, which notify you if unwanted dependencies are introduced. Finally, ensure that your system representation remains up-to-date, and make changes to your system definition to correct missing or wrong data.

> **Modeling a Dependency**
>
> To model <a id="ref-depmod"></a><a id="ref-mod_depmod"></a>dependencies, it can be helpful to define the essential attributes of a system and its dependency relationships.
>
> In many cases, a system representation can be generated automatically with a reasonable degree of accuracy. To create a more accurate representation, you can provide a system definition: a configuration file that specifies how the technical assets making up a system should be categorized when constructing the system representation.
>
> A *system definition* <a id="ref-id2487"></a>can include the following concepts:
>
> **System**
>
> Represents a set of production assets grouped together based on their ownership, implementation, functionality, and responsibilities.
>
> **Component**
>
> Groups production assets that provide the same functionality. Those assets might operate in different regions, release stages, or other organizational units.
>
> **Component type**
>
> Describes the core purpose of the component (e.g., serving user traffic, performing batch processing, monitoring, or executing operational changes).
>
> **Environment**
>
> Represents the context in which production assets fulfill business goals and enables consistent but isolated system deployments across environments. Components in “prod” affect users more directly than those in “staging,” but “staging” versions of systems must still behave similarly to the “prod” versions. Importantly, production systems should not depend on non-production assets.
>
> A *dependency relationship* <a id="ref-id2488"></a>can include the following attributes:
>
> **Mechanism**
>
> How the dependency is technically realized. This can take the form of:
>
> - *Configuration*: When system operating parameters change in response to factors external to the system (e.g., configuration or data pushes define which addresses and timeout values the system uses for backends or caches)
> - *Execution*: When parts of the system logic are provided and configured by a component in a separate execution environment (e.g., via RPC) or technology stack layer (e.g., via operating system modules)
> - *Physical*: When systems need tangible resources, such as machines and the power and cooling required for datacenter operations
>
> **Criticality**
>
> The consequences to the system if the dependency fails. How much to prepare for a dependency’s failure is guided by the criticality of the functionality that dependency provides. Failures in the functionality required for a critical user journey can have impacts that users care strongly about. Dependencies can be classified as:
>
> - *Optional*: When failures can be tolerated without loss of critical functionality. The system is fault-tolerant to this dependency and should fail open when appropriate.
> - *Required*: When failures disrupt critical functionality. The system is not fault-tolerant to this dependency and might fail closed or fail secure when a sufficient fallback isn’t available to substitute for it.
>
> **Conditions**
>
> The stage of the system lifecycle during which the dependency is required. The stages include:
>
> - *Build*: Required to build the system (e.g., compile or install it)
> - *Startup*: Required for the system to begin serving the functionality users expect
> - *Runtime*: Required for the<a id="ref-id2489"></a><a id="ref-id2490"></a><a id="ref-id2491"></a><a id="ref-id2492"></a><a id="ref-id2493"></a> running system to perform its expected behavior
-->

依赖性管理 <a id="ref-id2484"></a><a id="ref-id2485"></a><a id="ref-id2486"></a> 控制是您的下一个里程碑。首先，您需要一些机制来锁定允许哪个依赖性组件——例如，通过检查编译的库或允许 RPC 在构建、配置、启动或运行时间时，与定义的 ACLs 相对应。二，设立告警违法违纪行为，如引入不良依存关系，应通知本人。最后，确保您的系统表达方式保持最新，并修改您的系统定义以纠正缺失或错误的数据。

> **模拟依赖性**
>
> 对于模型<a id="ref-depmod"></a> <a id="ref-mod_depmod"></a>依赖关系，定义一个系统的基本属性及其依赖关系可能有所帮助。
>
> 在许多情况下，系统代表可以自动生成，并具有合理的准确性。为了建立更准确的表示，你可以提供系统定义：一个配置文件，其中具体规定在构建系统表示时，构成系统的技术资产应如何分类。
>
> *系统定义* <a id="ref-id2487"></a>可以包括以下概念：一种可被使用或使用的一种可使用或可使用或使用的一种可采用或可使用的一种可使用或使用的一种或多种可使用或可使用的一种可采用或使用的一种可使用的方法。
>
> **系统**
>
> 代表一套按所有权、执行、功能和责任分类的生产资产。
>
> **构成部分**
>
> 将提供相同功能的生产资产分组。这些资产可能在不同的区域、发布阶段或其他组织单位运作。
>
> **构成部分类型**
>
> 描述该组件的核心目的（例如服务用户流量，进行批量处理，监控，或执行操作变化）。
>
> **环境**
>
> 说明生产资产实现商业目标并实现一致但孤立的系统的背景部署。“prod”中的组成部分比“stiging”中的用户更直接地影响用户，但“stiging"版本的系统仍必须象“prod”版本那样运作。重要的是，生产系统不应依赖非生产资产。
>
> A *抚养关系* <a id="ref-id2488"></a> 可以包含以下属性：属性 ：
>
> **机制**
>
> 依赖性是如何在技术上实现的。其形式可以是：
>
> - *配置*：系统操作参数因系统外部因素而变化时（例如配置或数据推力定义了系统用于后端或缓存的地址和超时值）
> - *执行*：当系统逻辑的部件在单独的执行环境中（例如通过 RPC）或技术堆积层（例如通过操作系统模块）提供和配置时。
> - *物理*：当系统需要有形资源时，如机器以及数据中心操作所需的动力和冷却。
>
> **关键度**
>
> 如果依赖失败，会对系统产生后果。依赖性所提供的功能至关重要，这为依赖性失败作何准备。关键用户路径所需的功能失败，可能会对用户强烈关心的影响。附属物可分为：
>
> - *可选*：当失败可以容忍而不失去关键功能时。该系统对这种依赖性是可容错的，应酌情开放。
> - *所需*：当故障中断关键功能时。系统无法容忍这种依赖性，可能无法关闭或安全，
>
> **条件**
>
> 系统生命周期的阶段，需要依赖。阶段包括：
>
> - *构建*：需要构建系统（例如编译或安装）。
> - *启动*：系统开始服务功能用户所期望的所需
> - *运行时间*：要求<a id="ref-id2489"></a> <a id="ref-id2490"></a> <a id="ref-id2491"></a> <a id="ref-id2492"></a> <a id="ref-id2493"></a> 运行系统进行预期行为。

<!-- English original
<a id="sec-21"></a>
-->

<a id="sec-21"></a>

<!-- English original
### Resilience to Dependency Failures
-->

### 应对依赖项故障的韧性

<!-- English original
To improve resilience<a id="ref-id2494"></a><a id="ref-id2495"></a><a id="ref-id2496"></a> to unexpected behavior in dependencies, focus first on broad categories of failure, then expand to the failure categories that occur most frequently. When analyzing failure scenarios, focus on direct dependencies but also consider indirect ones.
-->

将韧性 <a id="ref-id2494"></a> <a id="ref-id2495"></a> <a id="ref-id2496"></a> 改进为依赖性中出乎意料的行为，首先注重失败的大致类别，然后扩展为最频繁发生的失败类别。在分析失败情景时，注重直接依赖性，但也考虑间接依赖性。

<!-- English original
Regularly demonstrate that optional dependencies are indeed optional. If you inject failures into every dependency marked as optional (fault-tolerant) in your system representation, your system’s observability should not report new failures in any critical functions. If you get alerts, find and address the gaps. If you can’t confirm a dependency is optional, it should be considered a required dependency.
-->

定期证明可选依赖性确实是可选的。如果您在系统表达式中将失败注入了每个被标记为可选（不容许过失）的依赖，则系统的可观测性 不应该报告任何关键功能的新失败。如果得到告警，则查找并解决缺口。无法确认依赖性是可选的，应将其视为必要的依赖性。

<!-- English original
For required dependencies, plan what you expect to happen during failures, and regularly demonstrate that those plans work. When you inject failures for one required dependency, the alerts you get should be for the specific functions and nothing else. Also, those alerts should automatically stop after you stop injecting failures, indicating that the system recovers on its own. If what you observe in practice differs, find and address the gaps. For more on this, see [“Testing Dependencies”](14-Testing.md#ref-ch14_testing_dependencies).
-->

对于必要的依赖，规划你预期在失败时会发生什么，并定期证明这些计划是有效的。当您为一个需要的依赖性注入失败时，告警 您得到的应该是用于特定函数，而不是其他功能。另外，这些告警在停止注射失败后应该自动停止，表明系统会自行恢复。如果实际观察的不同，则寻找并弥补差距。更多关于此内容，参见[“试验依赖”](14-testing.md#ref-ch14_testing_dependencies)。

<!-- English original
When investigating and validating the fault tolerance of dependencies, you may use any failure injection mechanism appropriate for the specific production asset type. Use systems in a non-production environment, such as “staging” or “dev,” to observe how the system reacts, and improve it until it matches the expected behaviors. Consider injecting occasional failures into production as well, to confirm that the expected resilience is maintained while staying within acceptable error budgets.
-->

在调查和验证依赖关系的错失容性时，您可以使用任何适合特定生产资产类型的故障注射机制。在非生产环境中使用系统，如“stage”或“dev”，来观察系统的反应，并改进它直至它与预期行为相匹配。考虑将偶尔的失败注入生产，确认预期韧性在维持在可接受的范围内错误预算。

<!-- English original
<a id="sec-22"></a>
-->

<a id="sec-22"></a>

<!-- English original
### Defense of Dependents
-->

### 保护下游使用方

<!-- English original
The inverse <a id="ref-rskman_protdep"></a><a id="ref-rsil_protdep"></a><a id="ref-dep_rskmanag"></a>of a *dependency* is a *dependent*—something that depends on your system. In this relationship, your system is another system’s dependency.
-->

*抚养*的反差<a id="ref-rskman_protdep"></a><a id="ref-rsil_protdep"></a><a id="ref-dep_rskmanag"></a>是*依赖*——某种取决于你系统的事物。家庭、家庭、家庭、家庭及家庭，若您在家庭、家庭、家庭或家庭内生活，则需接受家庭、家庭、家庭以及家庭的抚养。

<!-- English original
You should consider how changes to (and failures in) your system affect its dependents, especially mission-critical ones. Beyond direct dependents, also think about effects on the broader ecosystem surrounding your system: business uses, operator habits, operations playbooks, cross-system interactions, and recovery procedures.
-->

考虑一下系统的变化（和失败）如何影响其依附者，特别是任务关键者。除了直接的依赖者之外，还考虑对围绕你系统的更广泛的生态系统的影响：商业用途、操作者习惯、操作游戏本、跨系统互动以及恢复程序。

<!-- English original
Imagine that an outage puts multiple systems in a degraded state because their required dependency failed. The incident responders must decide how to allocate their efforts and limited time across all affected systems.
-->

想象一下，一个服务中断将多个系统置于退化状态，因为其所需的依赖性失败了。事件应对人员必须决定如何在所有受影响系统中分配自己的努力和有限的时间。

<!-- English original
If your dependency management platform helps discover a failed system’s *dependents* and their criticality, CUJs, and locations:

- *Incident responders* can identify and prioritize restoring the functionality that the critical dependents require. The longer the recovery takes—from minutes to hours—the more this matters.
- *Planners of maintenance* or other disruptive changes (“controlled outages”; see [“Implicit SLOs”](08-Service-Level-Objectives.md#ref-ch08_implicit_slos)) can help the affected dependents prepare for whatever might potentially go wrong or can start changes first in the locations with the least critical dependents.
- *Engineers building automation* can determine where outages will have the greatest impact on dependents and prioritize safe automated failure handling—on the order of seconds—for those CUJs first.
-->

如果您的依赖管理平台帮助发现一个失败的系统*受抚养人*及其临界值，CUJs 和位置：

- *事件应对人员*可以确定和优先恢复关键依附者所需要的功能。恢复所需时间越长，从几分钟到几个小时，这一点就越重要。
- *维修规划员* 或其他破坏性变化（“控制 服务中断）；见[“非法 SLO”](08-service-level-objectives.md#ref-ch08_implicit_slos) ，可以帮助受影响的受抚养人为可能发生的任何错误做好准备，或者在最不关键的受抚养人所在位置首先开始改变。
- *工程人员大楼自动化* 可以确定哪服务中断对受抚养人产生最大影响，并优先为 CUJs 人确定安全自动故障处理顺序。

<!-- English original
If your change management system helps systems declare and make discoverable their current risk tolerance, then it becomes possible for your dependency management system to find systems affected by an outage and ask them to adopt (or enforce) a higher level of change scrutiny. Incident responders or automated maintenance processes can then take action to:
-->

如果您的更改管理系统帮助系统宣布并使它们能够发现当前的风险承受能力，那么您的依赖管理系统就有可能找到受服务中断影响的系统，并要求它们采取（或强制实施）更高层次的更改审查。事件应对器或自动维护程序可采取行动：

<!-- English original
**Protect remaining dependencies**
-->

**保护剩余的依赖关系**

<!-- English original
Whenever your system enters a degraded mode, you might want to protect its remaining functionality by asking healthy dependencies to pause changes, for example by setting their risk tolerance to “highest sensitivity” (see [“Risk Tolerance”](#ref-ch17_risk_tolerance)). This can be especially valuable for mission-critical systems or while rolling out organization-wide critical changes, to minimize risk from simultaneous lower-priority changes.
-->

当系统进入退化模式时，您可能希望通过要求健康的依赖性暂停变化来保护其剩余功能，例如，通过将风险承受力设定为“最高敏感性”（见[“危险的容忍”](#ref-ch17_risk_tolerance)）。这对特派团关键系统或在整个组织范围内推出关键变革，以尽量减少同时进行的低优先级变革的风险，可能特别有价值。

<!-- English original
**Protect fallback capabilities**
-->

**保护倒置能力**

<!-- English original
Similarly, you might want to lower the risk tolerance of your system’s fallback mechanisms (see [“Managing Fallbacks”](#ref-ch17_managing_fallbacks)) or operational capabilities (such as incident response and recovery systems). This helps avoid unrelated new outages affecting<a id="ref-id2497"></a><a id="ref-id2498"></a><a id="ref-id2499"></a> your already degraded system’s recovery.
-->

类似地，您可能想要降低系统倒置机制（见[“管理退缩”](#ref-ch17_managing_fallbacks)）或操作能力（如事件响应和回收系统）的风险承受力。这有助于避免无关的新服务中断影响<a id="ref-id2497"></a> <a id="ref-id2498"></a> <a id="ref-id2499"></a> 你已经退化的系统恢复。

<!-- English original
<a id="ref-ch17_managing_fallbacks"></a>
-->

<a id="ref-ch17_managing_fallbacks"></a>

<!-- English original
<a id="sec-23"></a>
-->

<a id="sec-23"></a>

<!-- English original
### Managing Fallbacks
-->

### 管理回退方案

<!-- English original
Teams should<a id="ref-id2500"></a><a id="ref-id2501"></a><a id="ref-id2502"></a> assess the availability of alternatives (fallbacks) for required dependencies, whenever failure of those dependencies could violate SLOs beyond acceptable margins. Outage duration can often be reduced if you can “switch” the affected system to an alternative version of a damaged or defective dependency.
-->

团队应<a id="ref-id2500"></a><a id="ref-id2501"></a><a id="ref-id2502"></a>评估所需依赖的可用性个替代品（倒计时），只要这些依赖的失败可能违反 SLO 个可接受的边际。服务中断 如果能够将受影响的系统“切换”到受损或有缺陷依赖的替代版本，那么时间往往可以缩短。

<!-- English original
For example, you could build and maintain an earlier version of your system or a completely distinct implementation with a low-dependency architecture and/or fewer features. Google uses both approaches sparingly for situations where the main system’s functionality is especially valuable to justify the inevitable added costs. Each has its strengths and weaknesses:

- It’s easy to keep earlier versions (just use older releases) running in a separate environment or failure domain (covered in the next section). The downside is that the revisions will share many parts with the main system, and failures in those parts aren’t covered by this “fallback.”
- It’s much more costly to build a full alternative, because it needs to stay compatible or interchangeable with the existing implementation. The upside is you can create a fully distinct stack with little shared fate and thus very few failure types capable of disabling the primary system and the fallback.
-->

例如，你可以建立和维护一个较早的系统，或者一个具有低依赖性架构和/或较少特性的完全独立的执行。Google 两种方法都很少用于主要系统的功能特别有价值的情况，以证明不可避免的额外费用是合理的。每一个组织都有其长处和弱点：

- 更早的版本（只是使用旧版本）在单独的环境或故障域（下一节涵盖）运行，缺点是修改会与主要系统共享许多部分，而这些部分的失败并没有被这种“倒退”所覆盖。
- 建造一个完整的替代品成本要高得多，因为它需要与现有的执行保持一致或可互换。颠倒的是，你可以建立一个完全独特的堆栈，几乎没有共同的命运，因此很少有能使主系统和倒置器失去功能的失败类型。

<!-- English original
To support this, systems with many dependents should take responsibility for providing their own fallbacks (e.g., earlier versions, low-dependency implementations, etc). The need to provide these alternatives varies with the criticality of the system—for example, systems that are critical to managing production warrant stronger fallback options. For optional dependencies, the cost of managing fallbacks might not be worth it.
-->

为了支持这一点，拥有许多依附者的系统应该负责提供自己的倒置（例如，早期版本，低依赖性执行等）。提供这些替代品的必要性随系统的关键程度而不同——例如，对于管理生产至关重要的系统，需要更强有力的回落选择。对于可选的依赖性，管理倒计时的成本可能不值得。

<!-- English original
<a id="sec-24"></a>
-->

<a id="sec-24"></a>

<!-- English original
## Failure Domains
-->

## 故障域

<!-- English original
Splitting your service <a id="ref-rskman_fluredom"></a><a id="ref-faildoms"></a><a id="ref-res_faildom"></a><a id="ref-srvs_fluredoms"></a>into multiple independent failure domains reduces the risk of broader and global outages of that service, but only if done correctly. Otherwise, you might have only an illusion of safety. If your failure domains are not fully independent, a single failure domain being down can lead to outages in others, potentially taking down the entire system.
-->

将您的服务<a id="ref-rskman_fluredom"></a> <a id="ref-faildoms"></a> <a id="ref-res_faildom"></a> <a id="ref-srvs_fluredoms"></a> 分成多个独立的故障域，可以降低该服务更广泛和全球性服务中断的风险，但只有在正确完成时才可能。否则，你可能只会对安全产生幻觉。如果故障域不完全独立，一个故障域会下降，导致服务中断在其它域，有可能使整个系统倒下。

<!-- English original
To take full advantage of redundancies designed into your system, it’s important to limit how many service instances could be disrupted by a single failure (or by a set of related failures). This requires assessing the application’s serving path (from clients to backends), the internal dependencies (interactions among components and with upstream services), and what failure domains the upstream infrastructure can guarantee (e.g., cloud regions as units of logical and/or physical isolation).
-->

需要限制一次失败（或一系列相关失败）可能中断多少次服务。这需要评估应用程序的服务路径（从客户端到后端）、内部依赖性（组件之间以及与上游服务的互动）以及上游基础设施能够保证的故障域（例如云区作为逻辑和/或物理隔离的单位）。

<!-- English original
When considering failures, distinguish what you control versus what your infrastructure promises. Once you’ve determined which failures you must handle, plan for the occasions when the infrastructure might fail to deliver on *its* promises. As discussed earlier, you will plan and prepare differently for higher-probability and lower-probability failures.
-->

考虑失败时区分你控制的东西和你的基础设施承诺的东西计划基础设施可能无法兑现*编号*承诺。如前所述，你们将针对更高概率和较低概率的失败作出不同的规划和准备。

<!-- English original
Your goal is to ensure that failures in one domain (e.g., cluster, partition, region) don’t disrupt other domains beyond what can be managed practically and cost-efficiently. Determine where isolation and colocation are most critical, and aim for an architecture and a deployment strategy that enable the application to be subdivided into self-sufficient parts. Each part should contain all the dependencies it needs (with the exception of allowed global upstream systems or data) and be able to grow its capacity or be repaired independently of other parts, to address local bottlenecks due to usage changes or failures. The simplest strategy is for the entire stack to run locally, but even then you have several <a id="ref-id2503"></a><a id="ref-id2504"></a><a id="ref-id2505"></a><a id="ref-id2506"></a>options to consider and optimize for.
-->

以实际和成本效益的方式管理。校对：Soup 确定隔离和合用同一地点最关键之处，并着眼于构建一个架构和部署战略，使应用程序能够细分为自给自足的部分。每个部分应包含其所需的所有依赖性（除了允许的全球上游系统或数据），并能增强自身的能力或独立于其他部分进行修复，以解决因使用变化或故障造成的局部瓶颈。最简单的策略是让整个堆栈在当地运行，但即使那时你还有几种<a id="ref-id2503"></a><a id="ref-id2504"></a><a id="ref-id2505"></a><a id="ref-id2506"></a>选项来考虑和优化。

<!-- English original
<a id="sec-25"></a>
-->

<a id="sec-25"></a>

<!-- English original
### Type of Failures and Domains
-->

### 故障类型与故障域

<!-- English original
How to break <a id="ref-rskman_fluredom_tps"></a><a id="ref-faildoms_tps"></a><a id="ref-res_faildom_tps"></a><a id="ref-srvs_fluredoms_typs"></a>up a system into failure domains often depends on the nature of the expected failures. Broadly speaking, application failures can originate due to:

- *Client activities* (e.g., a “query of death”)
- *Application component* behaviors and interactions (e.g., a required dependency starting to crash after a recent rollout or data push)
- *Upstream infrastructure* outages (e.g., an outage of a cloud provider’s APIs)
- *Physical infrastructure* outages (e.g., a datacenter cooling outage causing multiple machines in a zone to be shut down)
-->

如何打破<a id="ref-rskman_fluredom_tps"></a> <a id="ref-faildoms_tps"></a> <a id="ref-res_faildom_tps"></a> <a id="ref-srvs_fluredoms_typs"></a> 一个系统向故障域的延伸往往取决于预期失败的性质。一般而言，应用程序失败可能源于：

- *客户活动* （例如，“死亡之声”）
- *应用程序组件* 行为和互动（例如，在最近推出或数据推后，需要的依赖开始崩溃）
- *上游基础设施* 服务中断 （例如云供养者 API 的服务中断）。
- *有形基础设施* 服务中断 （例如，一个数据中心冷却服务中断导致一个区中的多个机器关闭）

<!-- English original
The nature of the failure often determines what failure scopes are applicable, which in turn helps you make “isolation walls” within your system’s architecture. At Google, we’ve found the following types of isolation helpful for developers when defining failure domains:

- *Logical geographic isolation*: Isolation of regions, zones, and nodes containing the system.
- *Logical functional isolation*: Isolation of system functions based on which clients are allowed to use them.
- *Infrastructure isolation*: Isolation across hardware racks and network infrastructure.
- *Operational isolation*: Isolation of operators and automation, with sufficient credentials and capabilities to change systems.
-->

失败的性质往往决定了哪些失败范围是适用的，这反过来又有助于您在系统结构中制造“隔离墙”。在 Google，我们发现下列类型的隔离对于开发者定义故障域有帮助：

- *逻辑地理隔离*：包含系统的区域，区和节点的隔离。
- *逻辑功能隔离*：系统功能的隔离，据此允许客户使用。
- *基础设施隔离*：跨越硬件架和网络基础设施的孤立。
- *行动隔离*：操作员的隔离和自动化，具有足够的证书和能力来改变系统。

<!-- English original
Logical geographic isolation is a common way of defining failure domains (e.g., zones and regions in cloud deployments). If global outages are not acceptable for a particular application, deploy it to multiple zones within a region, and to multiple regions. This provides you with protection from certain common physical failures, as well as software failures or rollouts within your individual systems. If you choose a conservative footprint, to reduce costs, prepare clear and regularly tested plans for quick turnup in a new region.
-->

逻辑地理隔离是定义故障域（如云中的区和区域部署）的常见方法。如果一个特定应用不能接受全球服务中断，则将其部署在一个区域内的多个区域，以及多个区域。这为您提供了保护，防止某些常见的物理故障，以及软件故障或个人系统内的推出。如果你选择保守的足迹，为了降低成本，制定清晰的，定期测试的计划，以便在新的地区快速出现。

<!-- English original
Logical functional isolation can be achieved by running application stacks dedicated to particular functionality (logical partitioning) or sets of users (user sharding). For example, certain functions or distinct populations of users may need different shapes of compute resources or customized compute containers, each of which could become its own failure domain.
-->

逻辑功能隔离可以通过运行专门用于特定功能的应用程序堆栈（逻辑分割）或用户集（用户 sharding）来实现。例如，某些功能或用户的不同群可能需要不同的计算资源形状或定制的计算容器，每个容器都可能成为自己的故障域。

<!-- English original
Infrastructure isolation ensures that you don’t end up with all servers running in a single rack or reachable via a single networking domain (whether the racks and networks are logical or physical). Your visibility into and control over these failure domains may be a feature of your available infrastructure, ideally enforced by default. If you experience such failures, you might need to develop your own mitigations.
-->

基础设施隔离可确保您不会最终在单个网域（无论网架和网络是否合乎逻辑或物理）中运行所有服务器。您对这些故障域的能见度和控制可能是您可用基础设施的一个特征，最好是默认执行。如果你遇到这样的失败，你可能需要开发自己的缓解。

<!-- English original
Operational isolation focuses on avoiding loss of the operational capabilities required for the system to keep functioning and evolving to meet user demand, including normal updates or repairs after failures, while still following change management principles. For example, you need on-callers who understand the system well enough to change it quickly and safely, and those on-callers need appropriate playbooks and tools. Google typically partitions on-call teams into two shards that serve on-call at different times, and assigns two on-callers (primary and secondary) from each shard to the same system. As a result, the current on-caller has one local fallback person and two more from the remote fallback team, so the system is resilient to on-callers becoming unavailable during their shift. In addition, Google provides more than one way of making playbooks available to on-callers, in case the normal playbook server is affected by an outage. As a result, operational capabilities are also isolated from upstream infrastructure outages.
-->

业务隔离的重点是避免丧失系统持续运作和演变以满足用户需求所需的业务能力，包括故障后正常更新或修理，同时仍然遵循变革管理原则。例如，你需要那些非常了解这个系统，能够迅速和安全地改变它的待命人员，而那些待命人员需要适当的游戏本和工具。Google 通常将值班队分成两个在不同的时间服务值班的硬盘，从每个硬盘中指派两个待命（初级和二级）员到同一个系统。因此，目前的待命人员有一个本地的倒计时人员，还有两个来自远程倒计时团队，因此该系统能够抵御在值班期间无法使用的待命人员。此外，Google 提供了不止一种方式，使游乐簿可供随叫随到的观众使用，以防普通游乐簿服务器受到服务中断的影响。因此，业务能力也与上游基础设施隔离服务中断。

<!-- English original
Decide which failure domain categories you want to prepare for first, and iterate to handle the rest. At the organizational level, define an appropriate failure domain taxonomy that considers your product requirements and business needs, and guides developers and SREs in what to prioritize and<a id="ref-id2507"></a><a id="ref-id2508"></a><a id="ref-id2509"></a><a id="ref-id2510"></a> how to implement it.
-->

决定您要为哪些故障域分类进行第一准备，并使用斜体处理其它的。在组织层面，定义一个适当的故障域分类，考虑你的产品要求和业务需求，指导开发商和 SRE 如何排列先后顺序和<a id="ref-id2507"></a> <a id="ref-id2508"></a> <a id="ref-id2509"></a> <a id="ref-id2510"></a> 如何执行。

<!-- English original
<a id="ref-ch17_aligning_failure_domains"></a>
-->

<a id="ref-ch17_aligning_failure_domains"></a>

<!-- English original
<a id="sec-26"></a>
-->

<a id="sec-26"></a>

<!-- English original
### Aligning Failure Domains
-->

### 对齐故障域

<!-- English original
Aligning <a id="ref-rskman_fluredom_algndep"></a><a id="ref-faildoms_algndeps"></a><a id="ref-res_faildom_algndeps"></a><a id="ref-srvs_fluredoms_algndep"></a>your system deployments to failure domains is the core of resilience design, ensuring that a single failure—of hardware, network, or coding logic—doesn’t disrupt more of your system than you expect. Well-aligned deployments improve your organization’s ability to operate, recover, and plan capacity.
-->

将<a id="ref-rskman_fluredom_algndep"></a><a id="ref-faildoms_algndeps"></a><a id="ref-res_faildom_algndeps"></a><a id="ref-srvs_fluredoms_algndep"></a> 系统 部署 与故障域对齐是韧性设计的核心，确保硬件、网络或编码逻辑的单一失败不会比预期破坏更多的系统。良好协调部署 提高你们组织的运作、恢复和规划能力。

<!-- English original
When you align your system’s architecture to the boundaries of physical and logical domains, no group of components should reside in only one failure domain if you aren’t ready to lose that entire group at once. Check that each group spans multiple failure domains for every applicable type of failure domain (e.g., region, zone, device, network fabric, etc.).
-->

当系统架构与物理和逻辑域的界限一致时，任何一组组件都不应该只存在于一个故障域中，如果你不准备同时失去整个组。请检查每个组为每个适用的故障域（如区域，区，设备，网络织物等）跨多个故障域。

<!-- English original
Consider [Figure 17-1](#ref-ch17_fig01). Any given node will reside in some zone and region. If your system is distributed evenly across two regions, with two zones per region and nodes distributed evenly across those zones, the loss of a single zone will result in the loss of at most 25% of your global capacity. If instead you used only one zone per region and ignored anti-affinity measures,<sup><a id="ref-id2511-marker"></a>[3](#ref-id2511)</sup> you could risk losing 50% of your global capacity.
-->

考虑[图 17-1](#ref-ch17_fig01)。任何特定节点将居住在某些地区和地区。如果您的系统分布在两个区域，每个区域有两个区，而节点分布在这些区域之间，那么失去一个区将造成你全球能力的损失，最多达 25%。如果你每个地区只使用一个区域，而忽略了反富集度措施，<sup><a id="ref-id2511-marker"></a>[3](#ref-id2511)</sup> 你可能会冒失去 50%的全球能力的风险。

<!-- English original
<a id="ref-ch17_fig01"></a>
![Diagram illustrating a global deployment split evenly across two regions and four zones, each hosting nodes for application instances.](assets/sre2_1701.png)
-->

<a id="ref-ch17_fig01"></a>
![图表显示一个全球部署，在两个区域和四个区域均匀分布，每个区域都托管用于应用实例的节点。](assets/sre2_1701.png)

<!-- English original
**Figure 17-1. Global deployment example**
-->

**图 17-1. 全球部署**

<!-- English original
You might not know if common dependencies exist in the lower layers of your system’s production stack. From [Figure 17-1](#ref-ch17_fig01), those nodes will also be located in a datacenter rack within a cluster assigned to some zone. The infrastructure teams (or cloud service providers) that own those layers should be aligning failure domains, too.
-->

您可能不知道系统生产堆栈的下层是否有共同的依赖关系。从[图 17-1](#ref-ch17_fig01)，这些节点也会位于指定给某些区域的集群内的数据中心架中。拥有这些层的基础设施团队（或云服务供应商）也应该调整故障域。

<!-- English original
Another antipattern to avoid is distributing system components too widely. This may reduce resilience. If a system has two interacting components that reside in separate network fabrics, this may seem like a good idea (network diversity), but only if each network fabric has replicas of each component that are configured to prioritize interactions with their local counterparts. Otherwise, the moment either network fabric fails, the system loses that interaction.
-->

另一个避免的反派式是系统组件分布太广。这可能会减少韧性。如果一个系统有两个相互作用的组件，它们分别存在于网络织件中，这似乎是一个好主意（网络多样性），但前提是每个网络织件都有每个组件的复制品，这些复制品被配置成优先与本地对应方进行互动。否则，一旦网络布料失败，系统就会失去这种相互作用。

<!-- English original
Finally, you should manage the size of failure domain instances. For example, as traffic increases and your capacity needs expand to match, consider adding more zones (rather than growing the existing zones) to ensure the size of any given zone you might lose stays within your comfort level. This type of scaling strategy not only gives you more growth options but also lowers the risk of failure domains becoming “too large to fail” or causing cascading failures due to the thundering herd effect (when a large failure domain fails, its traffic can overwhelm smaller alternative failure domains, as well as the large domain itself when it restarts). Any time a larger failure domain fails, a generic mitigation such as draining that segment might stop being safe because of the resulting increase in load on the remaining domains. In such cases, it may be better to manage the<a id="ref-id2512"></a><a id="ref-id2513"></a><a id="ref-id2514"></a><a id="ref-id2515"></a> resulting side effects by limiting traffic shifts.
-->

最后，您应该管理故障域大小的大小。例如，随着交通量的增加和你的容量需求扩大以适应需要，考虑增加更多的区（而不是增加现有的区），以确保任何特定区的规模，你可能会失去在舒适水平范围内的停留。这种类型的缩放策略不仅会给你更多的生长选择，而且会降低故障域因雷鸣群效应而变得"太大到不能失败"或导致连锁故障的风险（当一个大故障域失败时，其流量可以超过较小的替代故障域，以及当它重启时大域本身）。大型故障域一旦失效，如排干该段等一般性缓解措施可能不再安全，因为造成剩余域的负载增加。在这种情况下，通过限制交通班次来管理<a id="ref-id2512"></a><a id="ref-id2513"></a><a id="ref-id2514"></a><a id="ref-id2515"></a>产生的副作用可能更好。

<!-- English original
<a id="ref-ch17_recovering_failure_domains"></a>
-->

<a id="ref-ch17_recovering_failure_domains"></a>

<!-- English original
<a id="sec-27"></a>
-->

<a id="sec-27"></a>

<!-- English original
### Recovering Failure Domains
-->

### 恢复故障域

<!-- English original
We’ve already <a id="ref-rskman_fluredom_recvr"></a><a id="ref-faildoms_recvr"></a><a id="ref-res_faildom_recvr"></a>established the importance of containing small failures and not allowing them to turn into widespread outages. The minimal expectation for aligning failure domains is that all required dependencies are available within the local failure domain (regardless of how many remote failure domains also offer the same dependencies). This should be true for as many types of failure domains as possible, within the limits of cost effectiveness and reason for each specific system.
-->

已经是了<a id="ref-rskman_fluredom_recvr"></a><a id="ref-faildoms_recvr"></a><a id="ref-res_faildom_recvr"></a>确定必须遏制小的失败，不要让这些失败变成普遍失败。服务中断。对故障域进行对齐的最小期望是，所有所需的依赖性都存在于本地故障域内（无论有多少远程故障域也提供同样的依赖性）。在成本效益和每个具体系统的理由范围内，尽可能多的故障域也应如此。

<!-- English original
However, it’s still important to design for resilience to multiple failure domains, or failures that take so long to mitigate that multiple failure domains fail. In other words, you need a strategy for when all failure domains fail. Incident responders can attempt to contain the spread by applying safe mitigations, activating broader mitigations, and enabling the “highest sensitivity” change mode. But when the spread of the failure is eventually stopped, some proportion of your capacity may remain disrupted or unusable. In some situations, a fix must be repeated across many failure domains.
-->

不过，为韧性或需要很长时间才能减轻多重故障域的失败。换句话说，你需要一个策略当所有故障域都失败时。事件应对人员可以尝试通过采用安全减缓、激活更广泛的减缓以及使“最敏感”的改变模式得以控制扩散。但是，当故障的传播最终被阻止时，你的一部分能力可能仍然被中断或无法使用。在某些情况下，许多故障域必须重复一个固定。

<!-- English original
Suppose your system has an RTO of 24 hours. (RTOs, along with RPOs and RWOs, are covered in [“SLOs”](16-Data-Management.md#ref-ch16_slos)). This means you must have a validated method of restoring service within 24 hours. If you can’t close the capacity gap and restore the required functionality within that time frame, your promise is broken. If your system is critical, and users expect a near-zero RTO, this implies near-instantaneous failover to a healthy replica, which may require critical data to be written to multiple replicas in real time. If an outage is disrupting too many replicas, the key to preventing substantial SLO violations is recovering disrupted replicas to full functionality faster than the failure spreads.
-->

假设你的系统有 RTO24 小时。RTOs，连同 RPOs 和 RWOs，[“SLO”](16-data-management.md#ref-ch16_slos)覆盖。也就是说，您必须在 24 小时内拥有有效的恢复服务的方法。无法在时间范围内弥合能力缺口，恢复所需的功能，如果你的系统是关键的，用户期望一个近乎零 RTO，这意味着一个健康的复制品几乎瞬间失效，这可能要求关键数据实时写成多个复制品。如果一个服务中断干扰过多的复制品，防止重大 SLO 违规的关键在于恢复中断复制品的功能，速度快于失败扩散。

<!-- English original
To stop the spread of failures across multiple failure domains and recover your application, your operations teams need a small set of capabilities. Teams should know how to perform the following steps:

1. *Isolate* a system’s affected failure domain. Stop the components in that failure domain from serving clients and influencing (“poisoning”) unaffected failure domains by effectively removing them from those domains’ decision making and execution paths.
2. *Repair* the system there. Fix the system inside the isolated failure domain, without relying on other domains. Using other failure domains may be acceptable for expediency, but if this is the only possible way, it increases survivability risks.
3. *Reassemble* the system from repaired isolated domains. This replenishes system capacity lost with failure domains and enables full recovery (survivability) if all failure domains were lost.
4. *Reach* into nonlocal failure domains. This capability enables repeating steps 1 through 3 as many times as needed, each time returning one failed domain into service, all from a single healthy failure domain (such as the “pristine” system copy we cover in [“Preventing Loss”](#ref-ch17_preventing_loss)).
-->

为了阻止失败在多个故障域的传播，并恢复你的应用，你的操作团队需要一套小的能力。各团队应知道如何采取下列步骤：

1. *隔离* 一个系统受影响的故障域。阻止该故障域中的组件为客户服务，并影响（ " poisoning " ）未受影响的故障域，方法是有效地从这些域的决策和执行路径中移除这些域。
2. *修理* 系统在那里。将系统固定在孤立的故障域内，而不依赖于其他域。使用其他故障域对于权宜性可能是可以接受的，但如果这是唯一可能的办法，则会增加生存风险。
3. *重新组装*系统来自修复的孤立域。这会补充因故障域而丧失的系统能力，如果所有故障域都丢失，则能够完全恢复（生存能力）。
4. *到达* 进入非本地故障域。这种能力使得能够按需要重复步骤 1 至步骤 3，每次将一个故障域恢复到服务状态，都从一个单一的健康故障域（如我们在[“预防损失”](#ref-ch17_preventing_loss)中覆盖的“原始”系统复制件）恢复。

<!-- English original
The most expedient option is to “seed” the recovery from existing functioning replicas, but this option doesn’t suffice if you seek maximum survivability, because it doesn’t account for having no functioning replicas your application can reach (e.g., due to a network failure or a latent bug in global data). Prioritizing recovering a local failure domain in isolation from other parts of the system helps make it more resilient to large-scale loss, for the lower-probability but imaginable cases where all replicas have been disrupted.
-->

最权宜的选择是“种子”从现有功能复制品中回收，但如果您寻求最大限度的存活能力，这个选择是不够的，因为它并不说明您的应用无法达到功能复制品（例如，由于网络故障或全球数据中的潜在缺陷 ）。优先回收一个与系统其他部分隔离的局部故障域有助于使其更能抵御大规模损失，因为所有复制品都中断了，这种情形可能性较小，但可想象。

<!-- English original
Expediency also matters because systems in a broken or stranded state degrade your organization until they are returned to a usable state. Any components you put “in repair” are not getting regular updates, which includes security and compatibility changes. Keep in mind that when you bring components back online, you might have data consistency and logic consistency issues to resolve as part of reassembling the previously isolated failure domain.
-->

急迫性也很重要，因为系统处于崩溃或搁浅状态，使你的组织退化，直到它们恢复到可用状态。你放“修理”的任何组件都得不到定期更新，其中包括安全和兼容性变化。记住，当你将组件带回在线时，你可能会有数据一致性和逻辑一致性问题作为重新组装之前孤立的故障域的一部分来解决。

<!-- English original
Miscellaneous pitfalls to keep in mind:

- Recovery of nonlocal failure domains must include checks and balances to mitigate the risks of having one actor make changes across multiple (or even all) failure domains. This follows the change management principle of avoiding situations where fixing one thing breaks another.
- Recovery capabilities with inherently global powers must run only in locations selected for their safety. This helps reduce the risk of these capabilities becoming unavailable due to an outage or being compromised and abused. The principle is similar to using safes rather than laptops to store security keys used during fleet-wide recovery efforts, as safes are more secure.
-->

各种陷阱，需要记住：

- 非本地故障域的恢复必须包括制衡，以减少一个行为体在多个（甚至所有）故障域中作出改变的风险。这遵循了变革管理原则，即避免出现一种修复方式会打破另一种方式的情况。
- 拥有固有全球力量的恢复能力必须只在为其安全而选定的地点运作。这有助于减少由于服务中断个原因或由于受到损害和滥用而失去这些能力的风险。该原则类似于使用保险箱而不是笔记本电脑来存储全舰队回收工作中使用的安全钥匙，因为保险箱更加安全。

<!-- English original
Your application might also need to customize how it distributes traffic among failure domains. For geographic isolation, using load balancers is standard practice, for example based on client-to-server proximity. For functional isolation, load balancers need a way to differentiate which shards of users are served by which backend groups, which may require per-user naming and supporting logic in the application backends. For physical failure domains, no action is needed, as the necessary infrastructure is usually part of domain design. You just select which machines in which racks to use, assuming the racks are interconnected so all <a id="ref-id2516"></a><a id="ref-id2517"></a><a id="ref-id2518"></a>machines can reach each other.
-->

您的应用程序可能还需要定制它如何在故障域间分配流量。对于地理隔离，使用负载均衡是标准做法，例如基于客户端对服务器的接近。对于功能隔离，负载均衡需要一种方法来区分哪些用户的硬体服务于哪些后端组，这可能需要在应用程序后端中每个用户命名和支持逻辑。对于物理故障域，不需要任何动作，因为必要的基础设施通常是域设计的一部分。你只要选择哪台机器可以使用架子，假设架子是互相连接的，这样所有<a id="ref-id2516"></a><a id="ref-id2517"></a><a id="ref-id2518"></a>机器就可以互相联系。

<!-- English original
<a id="ref-ch17_preventing_loss"></a>
-->

<a id="ref-ch17_preventing_loss"></a>

<!-- English original
<a id="sec-28"></a>
-->

<a id="sec-28"></a>

<!-- English original
### Preventing Loss
-->

### 防止损失

<!-- English original
How failure <a id="ref-id2519"></a><a id="ref-id2520"></a><a id="ref-id2521"></a>domains can help prevent the loss of global state—a condition that can limit your ability to return systems to a correct and/or usable known state—deserves some attention. Global state is often unavoidable, and managing it requires special care because failures can easily cause global disruptions that are difficult or even impossible to repair.
-->

<a id="ref-id2519"></a> <a id="ref-id2520"></a> <a id="ref-id2521"></a> 域如何有助于防止全球状态的丧失——这种条件可以限制你将系统返回到正确和/或可使用已知状态的能力——保留一些注意力。全球状态往往是不可避免的，管理它需要特别的照顾，因为失败很容易造成全球混乱，而这种混乱很难或甚至无法修复。

<!-- English original
An example of global state is globally replicated metadata used to find all the places where a system stores the distributed data it serves to users. It might be possible to rebuild such information given enough time, but recovery could take a very long time and success might not be certain. In some cases, you can avoid the need for rebuilding altogether by statically compiling and distributing the global data. Where practical, this is usually a better option.
-->

全球状况的一个例子是全球复制的元数据，用来查找一个系统存储其服务于用户的分布数据的所有地点。可能有足够的时间重建这种信息，但恢复可能需要很长时间，而且可能无法确定成功。在某些情况下，通过静态汇编和分发全球数据，可以避免完全重建的需要。在实际可行的情况下，这通常是一个更好的选择。

<!-- English original
As a general principle, all inherently global components and functions should be designed to preserve, within at least one failure domain, their pristine, known-good state (data, configuration, and binaries). While it’s critical to back up data, that’s not enough. You must also be able to restore your system’s components to a functioning state (by correctly configuring and starting its binaries) so that the system can load the previously backed-up data.
-->

作为一项一般原则，所有固有的全球组成部分和功能的设计都应至少在一个故障域内保持其原始的、已知的良好状态（数据、配置和二进制）。数据备份至关重要，但还不够。您还必须能够将您的系统组件恢复到一个功能状态（通过正确配置和启动其二进制），以便系统可以加载先前备份的数据。

<!-- English original
Failure domains can help prevent loss by preserving copies of your system’s global state, but in practice this is more challenging than you might expect. You could designate a small number of failure domains to hold the “pristine” fallback copies of your system, adding an extra layer of isolation to minimize propagation of failures that could damage or destroy those copies. Failures resulting from accidental or malicious errors in software logic, in real time or delayed (“time bombs”), could be reduced if changes happen in these failure domains last and the rate of change is substantially reduced. For example, a system that uses logical partitions (e.g., for user or traffic isolation) could create a “pristine” partition where rollouts are delayed by multiple versions or weeks, emergency rollouts are prohibited, and only monitoring traffic is allowed. Such failure domains can’t necessarily serve as “warm standbys”; they are used not to serve emergency traffic but only to recover other failure domains using the preserved global state.
-->

故障域可以通过保存您的系统的全球状态副本来帮助防止丢失，但实际上这比您预期的要更具挑战性。您可以指定少数故障域来保存您的系统的“ Pristine” 倒数副本，并增加一层隔离，以尽量减少可能损坏或销毁这些副本的失败的传播。如果这些故障域最后发生改变，而且改变的速度大幅度降低，那么由于软件逻辑、实时或延迟（“定时炸弹”）的意外或恶意错误而造成的失败可以减少。例如，一个使用逻辑分区（如用户或交通隔离）的系统可以创建一个"原始"分区，在其中，推出被多个版本或几周延迟，紧急推出被禁止，并且只允许监控流量。如此故障域不一定能成为“温床”； 它们不用于紧急交通，也只用于利用保存的全球状态来恢复其他故障域。

<!-- English original
There are a few questions to consider in determining whether this is a worthy investment for your organization, and, if so, how to implement it. How many failure domains should you designate to recover all functionality before risk of total loss becomes high? Is the data needed to recover the functionality available, and can it be used in that failure domain? Could security protections block recovery because the protections were designed to fail closed during disruptions?
-->

在确定这对贵组织是否值得投资时，还有几个问题需要考虑，如果需要，如何执行。在完全损失的风险高之前，您应该指定多少个故障域来回收所有功能 ？恢复功能需要数据吗？ 数据能否用于这个故障域？安全保护能否阻碍恢复，因为保护的设计是在中断期间无法关闭的？

<!-- English original
Defense in depth can alleviate some of the risks, especially with regard to handling overload from expected and unexpected causes. We’ll cover that next.
-->

深入防御可以减轻一些风险，特别是在处理预期和意外原因造成的超载方面。接下来我们再谈。

<!-- English original
<a id="ref-ch17_overload_management"></a>
-->

<a id="ref-ch17_overload_management"></a>

<!-- English original
<a id="sec-29"></a>
-->

<a id="sec-29"></a>

<!-- English original
## Overload Management
-->

## 过载管理

<!-- English original
Load balancing <a id="ref-rskman_ovrldman"></a><a id="ref-res_ovrldman"></a><a id="ref-ovrldman"></a><a id="ref-trafman_ovrldman"></a>across failure domains, combined with horizontal scaling or upsizing of failure domains, can go a long way toward avoiding overloading parts of your system. However, it won’t address edge cases like when demand spikes too quickly (e.g., due to external factors or a query of death) or because it’s impossible to shift demand elsewhere (e.g., due to traffic-specific factors or all other failure domains are already disrupted). You need a complementary capability to keep compute resources useful when overload is unavoidable.
-->

负载均衡 <a id="ref-rskman_ovrldman"></a> <a id="ref-res_ovrldman"></a> <a id="ref-ovrldman"></a> <a id="ref-trafman_ovrldman"></a> 跨故障域，结合故障域的横向缩放或升级，可以大大避免你系统中部分部分超载。也因为无法将需求转移到别处（例如交通特殊因素或其他所有故障域已经中断 ）。需要具备辅助能力，在无法避免超载时，可以保持计算资源有用。

<!-- English original
Overload can become widely damaging when systems start to crash and stop handling traffic altogether. Systems receiving excessive traffic (whether total or per client, transient or sustained) should not fail in a way that’s disproportionate to the overload or require manual intervention to recover once the overload ends. For example, a system provisioned for X but receiving 10X instead should continue to serve close to X instead of close to 0, and should return to serving X without manual intervention once the overload subsides.
-->

当系统开始崩溃和完全停止处理交通时，超载可能变得具有广泛的破坏力。接收过多流量的系统（无论是总流量还是每个客户流量，都是瞬间或持续）不应以与超载不成比例的方式故障，或需要人工干预，以便在超载结束后恢复。例如，为 X 提供但接收 10X 的系统应该继续服务于 X 接近而不是接近 0，一旦超载减弱，就应该恢复服务于 X，无需人工干预。

<!-- English original
A reduction in steady-state reliability is often unavoidable during overload, but that’s an appropriate resilience trade-off. Broadly speaking, three approaches can be taken here:
-->

稳定状态可靠性的降低在超载时往往不可避免，但这是适当的韧性权衡。广义上说，这里可以采取三种方法：

<!-- English original
**Server choosing which requests to prioritize or ignore**
-->

**服务器选择要优先排序或忽略哪一个请求**

<!-- English original
Reducing the compute resources allocated to lower-priority traffic, even to zero, may be appropriate. This will result in lower-priority traffic receiving a high percentage of errors (up to 100%), even though it has “done nothing wrong.”
-->

将分配给低优先流量的计算资源甚至减少至零也许是适当的。此举将导致低优先流量收到高比例（高达 100%）的错误，尽管它“没有错。”

<!-- English original
**Server providing lower-quality responses**
-->

**服务器提供质量较低的响应**

<!-- English original
Results could be served using stale cache entries or with fewer interactions with dependencies. This is a valid option if, for example, 80% of the response quality can be achieved with 20% of the computation.
-->

可以通过陈旧的缓存条目或较少与依赖关系的互动来达到结果。如果例如，通过 20%的计算可以达到 80%的响应质量，则这是一个有效的选项。

<!-- English original
**Client reducing demand on the server**
-->

**客户端降低服务器需求**

<!-- English original
When the server starts to signal overload, clients can adjust their request rates, prioritizing the most useful, lowest-cost requests.
-->

当服务器开始信号超载时，客户端可以调整其请求率，优先处理最有用，成本最低的请求。

<!-- English original
You should design your systems with a combination of autoscaling, load balancing, overload shedding, per-client or per-user soft and hard quotas, and so on, and regularly verify the effectiveness of overload management procedures. Client code should be designed to reduce demand when the server is overloaded, using client-side adaptive throttling, exponential backoff retry logic, and traffic labeling by cost and criticality. All of these reduce reliability loss during overload.
-->

设计系统时，应当结合自动缩放，负载均衡，超载套装，每个客户或每个用户软配额和硬配额等，并定期核实超载管理程序的有效性。客户端代码的设计应旨在降低服务器超载时的需求，使用客户端的适应性节流，指数回流重试逻辑，以及按成本和临界度进行流量标签。所有这些都减少了超载时的可靠性损失。

<!-- English original
To test the system’s resilience to overload, you can incrementally increase traffic until the observed goodput stabilizes. Goodput represents the effective throughput of a system, specifically measuring the work successfully completed to fulfill client requests (not including failed requests or retries). The stable goodput indicates the amount of useful work your system can reliably perform under any level of overload.
-->

测试系统韧性的超载，可以逐步增加流量，直到观测到的良好产出稳定。Goodput 代表一个系统的有效吞吐量，具体衡量成功完成的工作，以完成客户端请求（不包括失败的请求或复试）。稳定良好产出表示，在任何超载水平下，你的系统能够可靠地完成大量有用的工作。

<!-- English original
The overall goal is to continue performing useful work during overload. Success is determined by the extent to which the system is able to keep handling its highest-value operations. If that capability drops to zero, the system is effectively broken. A resilient <a id="ref-id2522"></a><a id="ref-id2523"></a><a id="ref-id2524"></a><a id="ref-id2525"></a>system keeps it above zero for as long as possible and enables rapid recovery if it does drop to zero.
-->

总的目标是在超负荷工作期间继续开展有益的工作。成功与否取决于该系统在多大程度上能够持续处理其最高价值的业务。如果能力降至零，系统就实际上被打破。弹性<a id="ref-id2522"></a> <a id="ref-id2523"></a> <a id="ref-id2524"></a> <a id="ref-id2525"></a> 系统尽可能保持在零以上，如果确实降至零，则能够快速恢复。

<!-- English original
<a id="sec-30"></a>
-->

<a id="sec-30"></a>

<!-- English original
### Avoiding Cascading Failures
-->

### 避免级联故障

<!-- English original
Cascading failures are<a id="ref-id2526"></a><a id="ref-id2527"></a><a id="ref-id2528"></a><a id="ref-id2529"></a> dangerous because they can easily lead to global outages. The “cascade,” or “domino effect,” occurs when a failure damages one part of the system, reducing its capacity and causing damage to other parts. This reduces capacity further, creating a positive feedback loop that soon spirals out of control.
-->

连锁故障是<a id="ref-id2526"></a><a id="ref-id2527"></a><a id="ref-id2528"></a><a id="ref-id2529"></a>危险的，因为它们可以轻易导致全球服务中断。“损害”或“多米诺效应”是指系统的一部分受损，能力下降，其他部分受损。这进一步降低了能力，创造了一个很快会螺旋失控的正反馈循环。

<!-- English original
Overload results in resource shortages. Shortages in CPU, memory, threads, file descriptors, or network bandwidth can manifest in various secondary effects that snowball into failures. Examples include:
-->

超负荷造成资源短缺。短音在 CPU，内存，线程，文件描述符，或网络带宽可以表现为雪球成为失败的各种副作用。实例包括：

<!-- English original
**Long queues of requests**
-->

**请求的长队列**

<!-- English original
Requests pile up as the CPU is unable to process the inflow, and the resources allocated to each request are not released.
-->

由于 CPU 无法处理流入，分配给每个请求的资源不释放，请求堆积起来。

<!-- English original
**Request deadline misses**
-->

**请求截止日期误差**

<!-- English original
As request latency increases, RPC deadlines expire, leading to repeat requests and wasted resources.
-->

随着请求延迟的增加，RPC 期限到期，导致重复请求和资源浪费。

<!-- English original
**Container restarts**
-->

**集装箱重启**

<!-- English original
Containers can get restarted or evicted for exceeding allocated limits or not responding in time to health checks, including because of thread pool or file descriptor exhaustion.
-->

集装箱可因超过分配的限度而重启或被逐出，或因线程池或文件描述器耗尽等原因无法及时对健康检查作出反应。

<!-- English original
**Cache invalidation**
-->

**缓存无效**

<!-- English original
Processes in the restarted containers have empty caches that must be repopulated, placing extra load on the computation and storage subsystems.
-->

重启的容器中的流程有空缓存，必须重新聚集，将额外负荷放在计算和存储子系统中。

<!-- English original
To avoid cascading failures caused by overload, you need mechanisms that can lower the amount of traffic to a level the system can bear without failing and enable recovery efforts for the already failed capacity.
-->

为了避免因超载而导致的连锁故障，您需要能够将流量降低到系统能够承受的水平的机制，同时能够使已经失效的能力恢复工作得以进行。

<!-- English original
<a id="sec-31"></a>
-->

<a id="sec-31"></a>

<!-- English original
### Server-Side Controls
-->

### 服务端控制措施

<!-- English original
A system resilient to<a id="ref-id2530"></a><a id="ref-id2531"></a><a id="ref-id2532"></a><a id="ref-id2533"></a><a id="ref-id2534"></a> overload is designed and configured with two capabilities: to reject requests when overloaded and to fulfill the remaining requests sufficiently, even if partially. You might know these capabilities as load shedding and graceful degradation, respectively.
-->

设计并配置了一个系统，能够适应<a id="ref-id2530"></a> <a id="ref-id2531"></a> <a id="ref-id2532"></a> <a id="ref-id2533"></a> <a id="ref-id2534"></a>超载，具备两种能力：在超载时拒绝请求，并充分满足其余请求，即使部分满足。你可能知道这些能力分别是负载卸载和优雅降级。

<!-- English original
*Load shedding* avoids spending compute resources on some requests by rejecting them from the start, rather than waiting until overload conditions force them to fail. Any resources that would have been wasted partially processing those requests are instead made available to serve other requests fully.
-->

*负载卸载* 避免从一开始就拒绝某些请求，而只是等待超载条件迫使其失败，从而将资源计算用于某些请求。本来会浪费部分处理这些请求的任何资源，则全部用于其他请求。

<!-- English original
Design expectations include:

- The system should be able to detect when it’s overloaded, using a combination of objective indicators such as request queue lengths, memory, available threads, etc.
- The system should have traffic labeling for requests (e.g., RPC service and method names and parameters), indicating when it’s okay to drop them (e.g., under moderate, severe, or extreme overload levels) based on cost and criticality.
- The system should return an error status clearly indicating the overload condition and whether the client should retry (e.g., “overloaded,” which may trigger a retry, or “overloaded; don’t retry”).
-->

设计预期包括：

- 系统应该能够检测它超载时，使用各种客观指标的组合，如请求队列长度，内存，可用的线程等。
- 系统应该对请求进行流量标签（例如 RPC 服务和方法名称及参数），根据成本和临界度，说明何时可以放下请求（例如，在中等、严重或极端超载水平下）。
- 系统应返回一个错误状态，明确显示超载状况以及客户端是否应该重新尝试（例如，“超载，”可能触发重试，或“超载，不要重试”）。

<!-- English original
*Graceful degradation* reduces the compute resources spent on accepted requests. By serving degraded responses, you provide some value instead of zero value, as is the case with requests rejected due to load shedding. Clients get responses that are less accurate or contain less data than normal but are cheaper to compute.
-->

*优雅降级* 减少用于接受请求的计算资源。通过提供退化的响应，您提供了一些值而不是零值，例如由于负载卸载而被拒绝的请求。客户得到的答复不准确或包含的数据比正常少，但计算费用却比较便宜。

<!-- English original
Design expectations include:

- The system should have clear degradation options for each supported request type, so that responses remain valid (e.g., how stale cache entries can be before serving them becomes unsafe, or what percentage of searched data can be skipped before returning partial search results).
- The system should add optional quality indicators to response metadata (such as different status codes for success), for use in resilience validation (whether expected degradation occurred) and to help clients discover and react to degraded service. For example, you might include cache staleness timestamps or the percentage of data or backend queries ignored when responding (as long as these indicators are not accidentally exposed to external end users).
-->

设计预期包括：

- 系统应该对每个支持的请求类型有明确的降解选项，这样回复就依然有效（例如，在服务到不安全时，如何可以 stale 缓存条目，或者在返回部分搜索结果之前，可以跳过多少百分比的搜索数据）。
- 系统应该在响应元数据（如不同的状态代码以备成功）中添加可选的质量指标，用于韧性验证（是否发生预期的退化），并帮助客户发现退化的服务并作出反应。例如，您可能包含缓存的 staleness timettamps 或数据或后端查询的百分比在回复时被忽略（只要这些指标不会意外暴露给外部终端用户）。

<!-- English original
<a id="sec-32"></a>
-->

<a id="sec-32"></a>

<!-- English original
### Client-Side Controls
-->

### 客户端控制措施

<!-- English original
A resilient system enables its clients to proactively reduce demand on an overloaded server by using client-side *retry logic* and *adaptive throttling*. Such clients can react similarly when a server resumes after a full failure. (Note that this applies only to clients over which the system has influence, for example because they are part of the system’s end-to-end architecture, and it assumes that the system or organization specifies a standard for client-side controls.)
-->

弹性系统通过使用客户端*重试逻辑*和*适应性节流*，使其客户端能够主动减少对超载服务器的需求。当服务器在完全失败后恢复时，这种客户端可以做出类似的反应。（注意这只适用于系统对其有影响的客户端，例如，因为它们是系统端到端架构的一部分，它假设系统或组织为客户端控制指定了标准）

<!-- English original
*Retry logic* determines<a id="ref-id2535"></a><a id="ref-id2536"></a><a id="ref-id2537"></a><a id="ref-id2538"></a> how a client proceeds when a request fails. If the status code indicates an ephemeral (retriable) error, the client might retry the request. Your design goal is to set expectations for *how* to retry and to enable all systems to easily follow that standard.
-->

*重试逻辑*确定<a id="ref-id2535"></a> <a id="ref-id2536"></a> <a id="ref-id2537"></a> <a id="ref-id2538"></a> 当请求失败时客户如何进行。如果状态代码显示有电流（可修复）错误，客户端可能会重试请求。你的设计目标是设定对*怎么样*的期望，以重试，并使所有系统都能轻松地遵循这个标准。

<!-- English original
Design expectations include:

- The client should use exponential backoff, which reduces server load and the need for load shedding.
- The client should randomize the exponential backoff (introduce jitter), which minimizes load spikes from multiple clients affected by server load shedding within the same small time window. This may be especially relevant for infrastructure systems, which typically have many clients.
- The client should carefully retry when a large volume of work gets queued up while the server is unavailable, which avoids exacerbating the likely overload conditions during server restarts. These retries should be limited to a single level of clients, so that clients of clients don’t create a cascade of retries.
-->

设计预期包括：

- 客户端应当使用指数回放，这样可以减少服务器的负载和负载卸载的需要。
- 客户端应该随机进行指数反转（indrude jitter），这将受服务器在同一个小时间窗口内排出负荷影响的多个客户端的负载突升降到最小。这对基础设施系统可能特别相关，因为基础设施系统通常有许多客户。
- 当大量工作在服务器无法使用时排队时，客户端应当谨慎地重试，这样可以避免服务器重启时可能超载的条件加剧。这些复试应限于单一的客户级别，这样客户的客户就不会产生连锁复试。

<!-- English original
*Adaptive throttling* dynamically <a id="ref-rskman_olod_adthr"></a><a id="ref-tisl_olod_adthr"></a><a id="ref-olod_adthr"></a><a id="ref-adthr_olodman"></a>adjusts client requests based on success rates and reduces traffic to avoid wasting server resources when the likelihood of errors is high. When a client observes that many recent requests have failed, it can choose to stop sending new requests (assuming they would fail, too) and apply retry logic only to the most important failed requests. This can substantially reduce server-side overload.
-->

*适应性节奏*动态 <a id="ref-rskman_olod_adthr"></a> <a id="ref-tisl_olod_adthr"></a> <a id="ref-olod_adthr"></a> <a id="ref-adthr_olodman"></a> 根据成功率调整客户端请求，并减少流量，以避免在错误可能性高时浪费服务器资源。当客户端观察到许多最近的请求失败时，它可以选择停止发送新的请求（假设它们也会失败），并且只对最重要的失败请求应用重试逻辑。这可以大大减少服务器侧超载。

<!-- English original
Design expectations include:

- The client should understand the error categories for requests and the likely recovery time for each, so that skipping the requests can be timed accordingly.
- The client should self-regulate by calculating the probability of getting an error based on the recent history of request failures in each category. As the number of failed requests increases, so does the calculated probability, causing the client to further reduce its load on the server.
- The client should consider criticality information (e.g., from the dependency management system’s specification) when calculating that probability. For lower-criticality workflows, lower error thresholds may be sufficient.
-->

设计预期包括：

- 客户端应当了解请求的错误类别和每个请求可能的恢复时间，这样可以相应对跳过请求的时间进行定时。
- 客户端应当通过根据每个类别中请求失败的最近历史计算出获得错误的概率来进行自我调节。随着失败请求数量的增加，计算概率也随之增加，导致客户端进一步减少其在服务器上的负载。
- 客户在计算这一概率时应考虑关键度信息（例如，来自依赖管理系统的规格）。对于临界度较低的工作流程，较低的错误阈值可能足够了。

<!-- English original
Systems don’t always control client code, so specifying behavioral guidelines (e.g., in published specifications) is key to informing potential clients. For clients that your system *can* control or influence, providing a default implementation via a client library is even better. Such a client library can be included in API gateways in front of HTTP-based services, or directly into user applications. At Google, we often use standardized client libraries that include client-side controls and <a id="ref-id2539"></a><a id="ref-id2540"></a><a id="ref-id2541"></a><a id="ref-id2542"></a>integrate them with our production platform.
-->

系统并不总是控制客户端代码，因此，具体指明行为指南（如公布的规格）是告知潜在客户的关键。对于您系统*能够*所控制或影响的客户端，通过客户端库提供默认执行更佳。这样的一个客户端库可以包含在 HTTP-基于服务前面的 API 网关中，或者直接输入用户应用程序。在 Google，我们经常使用包括客户端控制在内的标准化客户端库，以及<a id="ref-id2539"></a> <a id="ref-id2540"></a> <a id="ref-id2541"></a> <a id="ref-id2542"></a> 将它们与我们的制作平台整合。

<!-- English original
<a id="sec-33"></a>
-->

<a id="sec-33"></a>

<!-- English original
### Isolating Overload
-->

### 隔离过载

<!-- English original
When your system is<a id="ref-rskman_olod_isoflrs"></a><a id="ref-tisl_olod_isoflrs"></a><a id="ref-olod_isoflrs"></a> overloaded, it is ideal to isolate failures (error responses) only to the clients that are causing the overload, so other clients are unaffected.
-->

当您的系统<a id="ref-rskman_olod_isoflrs"></a><a id="ref-tisl_olod_isoflrs"></a><a id="ref-olod_isoflrs"></a>超载时，理想的做法是只将故障（错误反应）隔离给导致超载的客户端，所以其他客户端不会受到影响。

<!-- English original
The server-side and client-side controls covered in the previous sections can be applied on a per-user basis. If user isolation is valuable for your system, you may want to consider capacity provisioning with usage commitments and *per-user quotas* based on those commitments. You can then reuse these resource quotas when designing per-user budgets and parameters controlling each specific overload mechanism (load shedding, graceful degradation, retry logic, adaptive throttling, etc.)
-->

前几节所覆盖的服务器侧和客户端控制可以按每个用户应用。如果用户隔离对您的系统有价值，你可能希望考虑以使用承诺提供能力，并基于这些承诺*用户配额*。然后，在设计每个用户的预算和控制每个特定超载机制的参数（负载卸载、优雅降级、重试逻辑、适应性节流等）时，可以重新使用这些资源配额。

<!-- English original
For a system that’s entering overload, the goal is to react quickly whenever any per-user quota is exceeded, and even more quickly when the excessive traffic is directly linkable to overload symptoms. For example, during CPU overload, all per-user thresholds for requests with high CPU costs might be *adjusted proportionally* and become *strictly enforced*. As a result, each affected user will experience X% more load shedding and Y% fewer retries, proportional to that user’s quota.
-->

进入超载状态的系统，目标是在超过每个用户配额时迅速作出反应，在超载状态直接与超载症状相连时，反应更快。例如，在 CPU 超载期间，每个用户对高 CPU 成本的请求的所有阈值可能都是*按比例调整*，成为*严格执行*。受此影响的每一用户都会经历更多负载的挤压，

<!-- English original
For a client interacting with an overloaded server, errors specific to overload should aim at informing the user of actionable changes in behavior that could help relieve the overloaded resources. Client retry budgets can be defined to control how long to keep retrying before informing the user of the overload (e.g., with a status message such as “pause sending more requests for now”). On the server side, errors specific to overload should aim at relieving the overloaded resources.
-->

对于与超载服务器互动的客户端，特指超载的错误应当旨在告知用户行为上可操作的变化，这些变化有助于缓解超载资源。客户端重试预算可以被定义，以控制在将超载信息告知用户之前持续重试的时间（例如，有“暂停发送更多现在的请求”）。在服务器方面，具体超载错误应旨在减少超载资源。

<!-- English original
Design expectations include:

- The server should implement a per-request retry budget. After the same kind of request fails X times, propagate the failure to the client via an overload error because the system’s backends are likely overloaded, which indicates a more durable condition within the system or its dependencies.
- The client should implement a per-service retry budget. If the retry ratio exceeds Y% across all requests the client sends to a server, propagate the failures to the user. This limits retry attempts across failure domains of the system, but only when many of those failure domains are overloaded.
-->

设计预期包括：

- 服务器应当执行每个请求重试预算。在同样类型的请求失败 X 次后，通过超载错误向客户传播失败，因为系统的后端可能超载，这表明系统内部或依赖性更持久。
- 客户应当实施每一次服务重试预算。如果重试比例超过 Y%，客户端会向服务器发送，则向用户传播失败。这限制了整个系统故障域的重试尝试，但只有在很多故障域超载时才进行。

<!-- English original
In summary, even in a well-designed environment your users probably expect the occasional overload, and they may also expect to be informed if they can do anything about it, whether or not they contributed to the condition. Servers and clients should be designed to manage overload internally by detecting overload conditions and taking actions to <a id="ref-id2543"></a><a id="ref-id2544"></a><a id="ref-id2545"></a>reduce load where possible.
-->

简而言之，即使在设计良好的环境中，你的用户也可能会预料偶尔会超载，他们也可能期望得到消息，如果他们能对此有所作为，无论是否造成这种情况。服务器和客户端的设计应能够通过检测超载条件，并采取行动尽可能减少负载，从而管理内部超载。 <a id="ref-id2543"></a><a id="ref-id2544"></a><a id="ref-id2545"></a>。

<!-- English original
<a id="sec-34"></a>
-->

<a id="sec-34"></a>

<!-- English original
### Actionable Mitigations
-->

### 可执行的缓解措施

<!-- English original
When the overload response configured <a id="ref-id2546"></a><a id="ref-id2547"></a><a id="ref-id2548"></a>for your system doesn’t suffice and you are facing a cascading failure or another outage, some emergency actions can help:
-->

当为您的系统配置的超载响应<a id="ref-id2546"></a><a id="ref-id2547"></a><a id="ref-id2548"></a>还不够，而您正面临连锁故障或另一服务中断，一些紧急行动可以帮助：

<!-- English original
**Block sources of excessive demand**
-->

**需求过多的块状来源**

<!-- English original
You can remove certain sources of traffic by denying them network access to the system. If the system is subject to queries of death and can identify and block those queries, this might be the first action to take.
-->

你可以通过拒绝他们进入系统网络来清除某些交通来源。如果该系统受到死亡询问，能够识别和阻止这些询问，这可能是首先采取的行动。

<!-- English original
**Provision additional resources**
-->

**提供额外资源**

<!-- English original
Before too many fail domains or required dependencies are disrupted by overload, causing your system to collapse, try increasing resource quotas in the existing failure domains, adjusting load-balancing for better utilization across failure domains, or turning up new replicas of system components, until adding resources is no longer enough to stabilize the system.
-->

在过多的故障域或所需依赖性被超载干扰之前，导致您的系统崩溃，尝试增加现有故障域的资源配额，调整负载平衡以更好地跨故障域利用，或者翻出系统组件的新复制品，直到追加资源不足以稳定系统。

<!-- English original
**Prevent server restarts**
-->

**防止服务器重启**

<!-- English original
Disable any production automation that might be trying to reset components that have stopped responding to infrastructure health checks. Overloaded systems are more likely to exhibit those symptoms, but restarting them will definitely remove capacity.
-->

禁用可能试图重置已停止对基础设施健康检查作出反应的组件的生产自动化。超载系统更有可能出现这些症状，但重启这些系统肯定会消除能力。

<!-- English original
**Expedite server restarts**
-->

**快速服务器重启**

<!-- English original
If you determine that overloaded servers are not producing goodput, restarting them in a controlled way may enable you to restore lost capacity.
-->

如果您确定服务器超载不产生良好产出，以控制方式重启服务器可能会使您恢复失去的能力。

<!-- English original
You should also have a plan for a cold start of your system while users are impatiently trying to reload clients, as they check whether the service has recovered. A possible side effect of client restarts is the “thundering herd” problem mentioned in [“Aligning Failure Domains”](#ref-ch17_aligning_failure_domains). Clients sending too many retries can severely hamper recovery because the system might never achieve a good enough state to actually respond to incoming requests.
-->

您还应该有一个系统冷却启动的计划，同时用户在检查服务是否恢复时，正在不耐烦地尝试重新装入客户端。客户端重启的一个可能的副作用是[“校正故障域”](#ref-ch17_aligning_failure_domains)中提到的“突围群”问题。客户端发送过多的复试会严重妨碍恢复，因为系统可能永远无法达到一个足以实际回应收到的请求的好状态。

<!-- English original
<a id="ref-ch17_input_validation"></a>
-->

<a id="ref-ch17_input_validation"></a>

<!-- English original
<a id="sec-35"></a>
-->

<a id="sec-35"></a>

<!-- English original
## Input Validation
-->

## 输入校验

<!-- English original
Data is another <a id="ref-id2549"></a><a id="ref-id2550"></a>source of resilience adventures. Input to your system might come from sources with varying degrees of quality or security controls. The [robustness principle](https://oreil.ly/9lT7W) in computing, which can be expressed as “be conservative in what you send, be liberal in what you accept,” applies to how your system should handle all inputs. We might want users interacting with our systems to follow rules, but we should still expect accidental (or malicious) bad inputs. Systems should fail safe in a way that preserves functionality after encountering bad data.
-->

Data 是另一个<a id="ref-id2549"></a><a id="ref-id2550"></a>来源韧性冒险。输入系统可能来自质量或安全控制程度不同的来源。[稳健性原则](https://oreil.ly/9lT7W) 在计算中，可以表示“在发送时要保守，在接受时要自由”，适用于你的系统应如何处理所有输入。我们或许希望用户与我们的系统互动，系统在遇到坏数据后，应能够保持功能，从而安全地失效。

<!-- English original
Your system should expect and be prepared to handle bad data anywhere defects could have been introduced, including data originating outside the system, data provided by a dependency, and data read from storage. The diligence in handling input failures before they hurt your users or your missions will pay off.
-->

该系统应预期并准备处理可能已经引入的缺陷，包括来自系统外的数据、依赖性提供的数据以及从存储中读取的数据。在输入故障发生之前勤奋处理故障或您的任务将会得到回报

<!-- English original
<a id="sec-36"></a>
-->

<a id="sec-36"></a>

<!-- English original
### Validation Outcomes
-->

### 校验结果

<!-- English original
As engineers and organizational leaders, you want to minimize the risk of bad inputs leading to outages. Inputs such as configuration and code are controls; they can change execution logic and trigger various failures. Don’t let them!
-->

作为工程师和组织领导人，你想要最大限度地减少导致不良投入的风险服务中断。配置和代码等输入是控制；它们可以改变执行逻辑并触发各种失败。也不要让他们去！

<!-- English original
Design expectations include:

- Suspected bad configs and bad user content should be detected quickly, accurately, and automatically before causing significant impact. Engineering focuses on helping teams recognize sources of input risk and maintaining a set of recommended response strategies and implementations. Use applicable algorithms to detect all relevant types of bad input.
- It should be possible to mitigate outages caused by bad data within a defined and reasonable time (minutes, not hours) after determining the right corrective action. Engineering focuses on identifying and preparing corrective actions (safe or broad mitigations) for known and potential scenarios, such as implementing data rollbacks and revising allowlists or denylists, as well as on-caller responses for manual corrective actions. The goal is defense in depth for when bad data detection might fail or experience a regression.
-->

设计预期包括：

- 疑似不良配置和不良用户内容，应当迅速，准确，自动检测，方可造成重大影响。工程的重点是帮助各团队确认投入风险的来源，并维持一套建议的反应战略和执行情况。使用适用的算法来检测所有相关类型的不良输入。
- 在确定正确的纠正行动之后，在规定和合理的时间内（分钟，而不是小时），应能够减轻服务中断因数据差造成的损失。工程侧重于为已知和潜在的情景确定和准备纠正行动（安全或广泛的缓解），例如执行数据回滚和修订允许列表或否定列表，以及针对人工纠正行动的待命反应。目标是在数据检测不善可能失败或出现倒退时进行深入的防御。

<!-- English original
Note that here we’re focusing on resilience to changes during the system’s execution, as opposed to changes during the software development lifecycle; those are covered in [“Change Management”](#ref-ch17_change_management).
-->

请注意，我们在此集中研究韧性系统执行期间的变化，而不是软件开发生命周期期间的变化；这些变化在[“变化管理”](#ref-ch17_change_management)中涵盖。

<!-- English original
<a id="sec-37"></a>
-->

<a id="sec-37"></a>

<!-- English original
### Types of Bad Input
-->

### 错误输入的类型

<!-- English original
How your system<a id="ref-id2551"></a><a id="ref-id2552"></a> reacts to bad data will depend on the nature of the input. Bad inputs include:
-->

<a id="ref-id2551"></a> <a id="ref-id2552"></a> 您的系统如何对不良数据作出反应将取决于输入的性质。坏投入包括：

<!-- English original
**Empty updates**
-->

**空更新**

<!-- English original
Replacing existing data with an empty update can amount to deletion. The consequences can be huge—for example, locking people out of systems when the ACL becomes empty, or servers crashing upon finding the set of critical backends empty due to a file permissions error. Always check if the input is empty, and assess if that’s a valid possibility.
-->

用空更新取代已有数据可等于删除。后果可能是巨大的——例如当 ACL 变成空时将人从系统中锁出，或者服务器在发现一组关键后端时由于文件权限错误而出现空亡。总是检查输入是否为空，并评估是否为有效的可能性。

<!-- English original
**Partial updates**
-->

**部分更新**

<!-- English original
Similar to empty updates, truncated updates can amount to partial deletion. If an error occurs during a streaming RPC, the system may know it has received only a partial update. But data truncated by the code that generated it can be harder to detect with precision and to diagnose later if it goes undetected. For example, how can the system confirm that the data push was meant to be 10% shorter that usual? Check for extra information that could validate data integrity.
-->

与空更新类似，截断更新可以相当于部分删除。如果在流线化过程中发生错误 RPC，系统可能知道它只收到部分更新。但是，通过生成的代码截断的数据，如果被不被发现，就可能更难精确地检测，并在以后诊断。例如，系统如何能证实数据推力的本意是比通常的短 10%？检查额外信息，以验证数据完整性。

<!-- English original
**Corrupted updates**
-->

**更新内容有损坏**

<!-- English original
For the smallest data elements (e.g., bytes or bits), error detection mechanisms such as checksums are required. These can be applied at every layer of data transfer and storage protocols (many do this by default). For example, integrity checks can detect bits corrupted by a faulty a network cable, as discussed in the sidebar [“Case Study: File Corrupted During Replication”](16-Data-Management.md#ref-ch16_case_study_file_corrupted_during_replication).
-->

对于最小的数据元素（如字节或比特），需要检查和等错误检测机制。这些可以应用到数据传输和存储协议的每个层次（许多都是默认的）。例如，诚信检查可以检测被网络电缆故障损坏的位元，如侧边栏[“案例研究：复制期间被损坏的文件”](16-data-management.md#ref-ch16_case_study_file_corrupted_during_replication)中所讨论的。

<!-- English original
**New wrong data**
-->

**新建错误的数据**

<!-- English original
If the acceptable formats (what is “good,” or the allowlist) aren’t fully specified in the application logic, the data you accept might fail further along in the execution stream. For example, edge cases could be missed if the system attempts to define only what is “bad” (a denylist).
-->

如果应用程序逻辑中没有完全指定可接受的格式（什么是“好”或允许列表），那么您接受的数据在执行流程中可能会进一步失效。例如，如果系统试图只定义“坏”的事物（否定列表），边框情况就可能错过。

<!-- English original
**Expired existing data**
-->

**过期的现有数据**

<!-- English original
If fresh versions of the data don’t arrive, existing data can become stale and the system may have to degrade gracefully. For example, cached information stops being valuable when the referenced objects change quickly, such as the addresses of healthy backends.
-->

数据若没有新版本，现有数据可能就会变得陈旧，例如，当被引用对象迅速改变时，缓存信息就停止了价值，例如健康后端的地址。

<!-- English original
Your systems should test for, detect, and correctly reject all bad inputs. You should also regularly test your system’s handling of bad inputs, including the effectiveness of its prevention and mitigation mechanisms.
-->

你的系统应该测试、检测和正确拒绝所有不良输入。您还应定期测试您的系统对不良投入的处理方式，包括其预防和缓解机制的有效性。

<!-- English original
<a id="sec-38"></a>
-->

<a id="sec-38"></a>

<!-- English original
### Actionable Hardening
-->

### 可执行的加固措施

<!-- English original
When your<a id="ref-id2553"></a><a id="ref-id2554"></a> systems are hardened to bad data, they respond to implausible inputs by continuing to operate in the previous state or resorting to error handling techniques (covered in [“Overload Management”](#ref-ch17_overload_management)). This resilience complements preparations for the failure scenarios covered in [Chapter 16](16-Data-Management.md#ref-ch16).
-->

当您的<a id="ref-id2553"></a><a id="ref-id2554"></a>系统被硬化到坏数据时，它们通过在之前状态下继续运行或诉诸错误处理技术（覆盖在[“超载管理”](#ref-ch17_overload_management)）来响应不可信的输入。韧性 补充了[第 16 章](16-data-management.md#ref-ch16) 所述失败情景的准备工作。

<!-- English original
In several outages Google has experienced internally, if the system had simply continued doing what it was doing before and ignored new suspicious instructions from the control plane, the outage would have been averted.
-->

在数个服务中断 Google 中，内部经历了，如果系统只是继续做它以前所做的，而忽略了控制飞机的新可疑指示，那么服务中断号就应该被避免了。

<!-- English original
Design expectations include:

- *Diff too large*: Design the system to recognize when the diff between the old and new data is unusually large, to perform additional checks on that diff, and to reject it if there’s any doubt. For example, if quota limits or authorized user lists shrink or grow substantially, it may be safer to require additional indicators that the change is intentional.
- *Partial updates*: Design the input to make data completeness easy to verify by providing redundant information. For example, a data structure with a set of permitted identities could include a field with the expected size of that set.
- *New wrong data*: Design the input so that there’s only one correct format, making it practical to define what “good” looks like and avoiding trying to define “bad.” For example, use stable ordering for repeated fields and prohibit duplicates where appropriate.
- *Keep good data*: Design the system not to discard good data until necessary for reclaiming system resources or for compliance with data handling policies. For example, keep the previous version of data in memory so you can roll back to it with the change of a memory pointer rather than retrieving it from the original stable storage (presuming the older version even remains readable).
-->

设计预期包括：

- *diff 太大了 ！ 来！*：设计系统以识别新旧数据之间的 diff 异常大时，对 diff 进行额外检查，如果有任何疑问，则拒绝。例如，如果配额限制或授权用户名单缩小或大幅度增长，要求增加有关改变是有意的指数可能更安全。
- *部分更新*：设计输入，通过提供冗余信息，使数据完整性易于核实。例如，具有一套允许身份的数据结构可以包括一个具有该套预期规模的字段。
- *新建错误的数据*：设计输入时只使用一种正确的格式，从而可以确定“好”的外形，避免试图定义“坏 ”。比如，对重复字段使用稳定的订单，并酌情禁止重复。
- *保存好数据*：系统设计在为回收系统资源或遵守数据处理政策所必需之前，不得丢弃良好数据。例如，将先前的数据版本保留在内存中，这样就可以随着内存指针的改变而滚回它，而不是从原来的稳定存储中检索到它（假设旧版本甚至仍然可以读取）。

<!-- English original
Hardened systems should also alert on the receipt of bad input. This should happen not only when manual action is needed but also to collect actionable data about trends and patterns in handling failures, to improve risk management.
-->

硬化系统在接收不良输入时也应告警。这不仅应在需要采取人工行动时发生，而且还应收集关于处理失败的趋势和模式的可操作数据，以改进风险管理。

<!-- English original
<a id="sec-39"></a>
-->

<a id="sec-39"></a>

<!-- English original
## Data Resilience
-->

## 数据韧性

<!-- English original
Resilience in data management <a id="ref-rskman_datres"></a><a id="ref-resil_datres"></a>is critical because data failures are categorically different from other types of failure. [Chapter 16](16-Data-Management.md#ref-ch16) covered how remediation can be much harder—or impossible—when data is lost and what your systems should do to reduce opportunities for data loss from many higher-probability failures. In this chapter, we focus on the higher-layer problem of data loss due to unexpected interactions or gaps between cooperating systems.
-->

韧性 在数据管理 <a id="ref-rskman_datres"></a> <a id="ref-resil_datres"></a> 中，由于数据故障与其他类型的故障有着绝对的不同，因此是关键。[第 16 章](16-data-management.md#ref-ch16) 涵盖了数据丢失时补救可能更加困难或不可能的情况，以及你们的系统应如何减少许多较高概率故障造成的数据损失的机会。在本章中，我们着重谈到由于合作系统之间意外的相互作用或差距而造成的更高层次的数据丢失问题。

<!-- English original
Your organization and systems probably manage user and infrastructure data using multiple storage systems, including physical storage, raw logical storage, distribution databases, and pipelines for derived data. Even with redundancy designed into every layer, you should prepare for some systemic risks of permanent loss of user data or your organization’s data.
-->

您的组织和系统可能使用多种存储系统管理用户和基础设施数据，包括物理存储、原始逻辑存储、分配数据库和衍生数据的管道。即使设计了每一层的冗余，你还是应该准备应付永久丢失用户数据或组织数据的某些系统性风险。

<!-- English original
Here are some theoretical examples of lower-probability high-impact scenarios you should plan for:

- *Recovery of metadata loss* within a storage system—e.g., the knowledge of where the redundant data is and its criticality in enabling access to encrypted data bytes.
- *Recovery of encryption keys*, such as the data encryption keys (DEKs) or key encryption keys (KEKs) that implement the security controls safeguarding data bytes from unprivileged use. Even data restore processes require these.
- *Unintentional destruction of data* due to secondary effects of routine operations by lower-layer storage systems—e.g., when database or storage device replicas are removed from service without the semantic context that those are the copies for a mission-critical system.
- *Recovery of failures in data management controls* meant to limit data losses—e.g., when a “write-once” storage system loses the capability to block data overwrites.
-->

以下是一些理论例子，说明您应当规划的低概率高影响情景：

- *元数据损失的追回* 存储系统内部——例如，对冗余数据所在位置的了解及其在允许访问加密数据字节中的临界性。
- *加密密钥的回收*，例如执行安全控制，保护数据字节不被非特权使用的数据加密密钥（DEKs）或密钥加密密钥（KEKs）。即使是数据恢复过程也需要这些。
- *无意销毁数据* 由于下层存储系统常规操作的副作用——例如，数据库或存储设备复制件在不使用语义上下文的情况下被移除，即这些复制件是用于任务关键系统的复制件。
- *恢复数据管理控制方面的故障* 意在限制数据损失——例如当“写入”存储系统丧失封存数据的能力时。

<!-- English original
The velocity of reaction to these failure scenarios is critical because of their potentially global breaking impact. Implementing all the relevant advice from [Chapter 16](16-Data-Management.md#ref-ch16) can significantly improve reaction time and lower the overall cost of cross-system data management risks.
-->

对这些失败情况的反应速度至关重要，因为它们有可能对全球造成破坏。执行[第 16 章](16-data-management.md#ref-ch16)的所有相关建议，可以大大改善反应时间，降低跨系统数据管理风险的总体成本。

<!-- English original
This section presents recommendations <a id="ref-id2555"></a><a id="ref-id2556"></a>that can help reduce the risk of data loss or delays in data recovery.
-->

本节提出<a id="ref-id2555"></a><a id="ref-id2556"></a>条建议，这些建议有助于减少数据丢失或数据恢复延误的风险。

<!-- English original
<a id="sec-40"></a>
-->

<a id="sec-40"></a>

<!-- English original
### Deglobalize Data Loss
-->

### 限制数据丢失的影响范围

<!-- English original
Any action on<a id="ref-rskman_datres_deglob"></a><a id="ref-resil_datres_deglob"></a> data—especially when humans are involved—should be considered a major threat to system integrity, which could manifest through potentially unintended global changes. Deglobalization of data operations is one way to limit impact. If you can build structural security barriers that restrict management actions on storage systems, then only smaller parts of the production environment can be updated at any time. This makes it virtually impossible for a single error or action by a human operator or an AI agent to cause an instantaneous, fleet-wide data disruption.
-->

<a id="ref-rskman_datres_deglob"></a> <a id="ref-resil_datres_deglob"></a> 数据方面的任何行动——特别是在涉及人类时——都应被视为对系统完整性的重大威胁，这可以通过潜在的意外全球变化来表现出来。数据操作的去全球化是限制影响的一种方式。如果可以建立结构安全屏障，限制存储系统的管理动作，那么只有小部分生产环境可以随时更新。这使得人类操作员或 AI 智能体的单一错误或行动几乎不可能造成瞬间，全舰的数据中断。

<!-- English original
Here are some ways change management can help deglobalize data loss:

- *Rollouts for configuration and binaries* for storage systems (e.g., block storage nodes) should be restricted to a scope that prevents bad rollouts from affecting the entire fleet.
- *Mutating operations on nodes and devices* used by storage systems (e.g., OS upgrades, device upgrades) should be paused if global redundancy of datasets affected by the operation is insufficient.
- *Mutating operations on stored data* (e.g., immediate deletion of data blobs) should be limited in scope and ideally reversible.
-->

以下是变革管理有助于数据损失去全球化的一些方法：

- *配置和二进制的推出* 对于存储系统（如块存储节点），应限制在范围，防止糟糕的推出影响整个舰队。
- *节点和装置的变换操作* 如果受操作影响的数据集的全球冗余不足，存储系统（如 OS 升级，设备升级）所使用的数据应当暂停。
- *改变存储数据上的操作* （例如，立即删除数据 blobs） 的范围应当受到限制，而且最好可以逆转。

<!-- English original
More than one of these categories could coincide, so it’s also important to manage change concurrency (see [“Change Concurrency”](#ref-ch17_change_concurrency)).
-->

超过一个类别可能吻合，因此管理改变货币也非常重要（见[“变化货币”](#ref-ch17_change_concurrency)）。

<!-- English original
Once you define what you want to pursue, enforcement can progress in stages:

1. Provide observability into risky operations, to know how quickly they land across the global scope and if the expected safeguards are being used.
2. Deglobalize automation and operators, because those could repeat locally scoped operations many times, maybe without supervision, to effectively bypass deglobalization objectives.
3. Harden against elevated privileges, which can be inherently global and bypass any deglobalization constraints.
-->

一旦你定义了想要追求的目标，执法工作可以分阶段进行：

1. 提供可观测性 用于风险操作，了解它们在全球范围降落的速度，以及预期的保障措施是否正在得到使用。
2. 自动化和操作员的全球化，因为这些操作员可以多次重复本地范围的业务，也许没有监督，从而有效地绕过非全球化目标。
3. Harden 对抗高贵的特权，这些特权可以本质上是全球性的，并绕过任何非全球化的限制。

<!-- English original
These scope reductions may introduce inefficiencies elsewhere, so you’ll have to decide what’s acceptable. For example, schema changes in the higher-level storage components may require substantially more storage in the lower-level storage <a id="ref-id2557"></a><a id="ref-id2558"></a>systems, albeit intermittently.
-->

减少范围可能会在其他地方造成效率低下，例如，更高层存储组件的变换可能要求低层存储<a id="ref-id2557"></a><a id="ref-id2558"></a>系统中的存储量大大增加，尽管这种变换是间歇性的。

<!-- English original
<a id="sec-41"></a>
-->

<a id="sec-41"></a>

<!-- English original
### Delete and Undelete Data Correctly
-->

### 正确删除与恢复数据

<!-- English original
Make data deletion <a id="ref-rskman_datres_delres"></a><a id="ref-resil_datres_delres"></a>resilient by allowing only staged deletions, with built-in grace periods (like the “move to trash” function) that are not bypassable, except through completely separate, well-guarded processes dedicated to express requests by data owners or to your organization’s specific needs.
-->

使数据删除<a id="ref-rskman_datres_delres"></a><a id="ref-resil_datres_delres"></a>具有弹性，只允许分阶段删除，内置的宽限期（如“移到垃圾”功能）是不可绕行的，除非通过完全独立的、精心保护的、专门用来表达数据所有者请求或满足贵组织具体需要的程序。

<!-- English original
Ensure that critical data management systems implement safety features, with safe defaults, to protect against accidental data loss caused by users. For example, critical deleted data could be kept for at least X days (within the retention commitments to data owners)—the opposite of setting a default expiration TTL for automatically deleting ephemeral data. Note that there is a risk of accidentally setting a TTL on critical data; such situations should be detectable for confirmation of intent, or prohibited via code logic if appropriate (see [“Input Validation”](#ref-ch17_input_validation)).
-->

确保关键数据管理系统实施安全功能，安全默认，防止用户造成意外数据损失。例如，关键删除的数据至少可以保存 X 天（在对数据所有者的留存承诺范围内）——与自动删除电平数据设定默认过期 TTL 相反。请注意，在关键数据上存在意外设置 TTL 的风险；这种情况应当可以探测到，以便确认意图，或者酌情通过代码逻辑加以禁止（见[“投入审定”](#ref-ch17_input_validation)）。

<!-- English original
Design expectations include:

- Mechanisms to prevent unintended data loss should be implemented, ranging from impact warnings for user actions to configurable and automated deletion protections at appropriate layers of the application and the storage infrastructure.
- Rapid data recovery should be supported through default soft-deletion mechanisms (“undelete”), extended retention windows for critical assets, and hardened protections that prevent the manual purging of deleted data until the system-managed recovery window expires.
- Systems should enable data recovery with minimal dependencies, ranging from basic integrated restore features to deletion-resistant backups and support for per-user or per-system reinsertion of restored data into live databases.
-->

设计预期包括：

- 应当实施防止意外数据损失的机制，从对用户行动的撞击警告到应用程序和存储基础设施的适当层的可配置和自动删除保护。
- 应通过默认的软删除机制（“不删除”）、关键资产的延长保留窗口以及硬化保护来支持快速数据恢复，防止人工清理被删除的数据，直到系统管理的恢复窗口到期。
- 系统应使数据恢复具有最低限度的依赖性，从基本的综合恢复功能到耐删除的备份，以及支持将恢复的数据重新输入每个用户或每个系统的实际数据库。

<!-- English original
For the design expectations valuable for your organization, you can progress in stages:
-->

对于对你的组织有价值的设计期望，你可以分阶段地取得进展：

<!-- English original
**1. Define deletion safety guidelines.**
-->

**1. 界定删除安全准则。**

<!-- English original
At the organizational level, determine the safety measures appropriate for the data storage systems in broad use. Not all expectations will apply universally; guidance should be specific to each system, considering its nuanced purposes and constraints. Audit the available features regularly to adjust system-specific data protection policies and refine the general guidelines. Future data storage systems should follow the guidelines and be included in the audit.
-->

在组织一级，确定适用于广泛使用的数据储存系统的安全措施。并非所有期望都普遍适用；考虑到每个系统有细微的用途和限制，指导应当针对每个系统。定期审计现有功能，调整系统特定数据保护政策，完善总体指导思想。未来的数据储存系统应当遵循准则，并纳入审计。

<!-- English original
**2. Remediate gaps with safety guidelines.**
-->

**2. 弥补安全准则方面的漏洞。**

<!-- English original
Systems should develop the missing safety features and/or change the defaults to enable data resilience, as well as provide observability into feature usage across datasets. Your organization can then apply broad mitigations (covered in [“Safe Mitigations”](#ref-ch17_safe_mitigations)) to identify production assets that need attention.
-->

系统应开发缺失的安全特性和/或改变默认功能，以便数据韧性，以及提供可观测性作为整个数据集的特性使用。接下来，你的组织可以应用广泛的缓解（涵盖在[“安全缓解”](#ref-ch17_safe_mitigations)）来识别需要关注的生产资产。

<!-- English original
Resilient data deletion can mean higher storage costs to accommodate the extra bytes staying around <a id="ref-id2559"></a><a id="ref-id2560"></a>for longer. You should pick the most valuable places to introduce these overheads.
-->

耐力数据删除可以指：更高的存储成本，以容纳额外字节停留在<a id="ref-id2559"></a><a id="ref-id2560"></a>周围更长的时间。你应该选最有价值的地方来介绍这些高管

<!-- English original
<a id="sec-42"></a>
-->

<a id="sec-42"></a>

<!-- English original
### Independent Fallbacks for Critical Data
-->

### 为关键数据提供独立的回退方案

<!-- English original
Loss of system <a id="ref-rskman_datres_crtdatflbk"></a><a id="ref-resil_datres_crtdatflbk"></a>metadata can be catastrophic if that system, as a result, cannot be reassembled to resume its critical functions. That’s why this type of data—critical data—requires defense in depth.
-->

如果系统因此无法重新组装以恢复其关键功能，系统的损失<a id="ref-rskman_datres_crtdatflbk"></a> <a id="ref-resil_datres_crtdatflbk"></a>元数据就可能灾难性。因此，这类数据——关键数据——需要深入防御。

<!-- English original
If critical data uses backups, there should be no common dependencies (shared fate) between the systems using that data and the processes for restoring it. If common dependencies exist, there’s a chance that it won’t be possible to complete a restore when needed because both the system and its recovery are affected by the same failure. See [“Dependency Management”](#ref-ch17_dependency_management) and [“Failure domains”](15-Capacity-Planning.md#ref-ch15_failure_domains) for more on this topic.
-->

如果关键数据使用备份，使用这些数据的系统与恢复数据的程序之间不应有共同的依赖关系（共享命运）。也有可能无法完成修复工作，因为系统及其恢复都受到同样失败的影响。关于这一专题的更多信息，请参见[“扶养管理”](#ref-ch17_dependency_management)和[“故障域”](15-capacity-planning.md#ref-ch15_failure_domains)。

<!-- English original
Let’s consider two alternatives for recovering from storage metadata corruption:
-->

让我们考虑从存储元数据腐败中恢复的两种选择：

<!-- English original
**Recovery via underlying storage backups**
-->

**通过基本的存储备份进行回收**

<!-- English original
If storage system X loses its metadata, and X relies on storage system Y for its underlying storage, restoring system X’s metadata requires system Y’s metadata to be intact. If system Y was also damaged, you might recursively have to recover system Y’s metadata first, hoping that the system’s underlying storage (perhaps in storage system Z) is intact and has data restores configured and tested. This might work, but it will take a long time, which might be unacceptable in the midst of a global outage.
-->

如果存储系统 X 丢失了它的元数据，X 依赖存储系统 Y 进行基础存储，恢复系统 QQs 元数据需要系统 Y 的元数据完整。如果系统 Y 也受损，您可能要先回收系统 Y 的元数据，希望系统的基础存储（ 可能是在存储系统 Z ） 完好无损，并有配置和测试的数据恢复。这可能可行，但需要很长时间，这在全球范围内可能是不可接受的服务中断。

<!-- English original
**Recovering from independent fallback backups**
-->

**从独立的倒计时备份中回收**

<!-- English original
The shortcut (when faced with that lower-probability combination of misfortunes) is to back up metadata to an independent storage system whose entire stack is independent of the primary storage system. As we covered in [“Managing Fallbacks”](#ref-ch17_managing_fallbacks), you can choose the appropriate degree of independence. For example, a system using PostgreSQL databases could store its database metadata in a separate PostgreSQL instance, or in a different database management system that is architecturally and organizationally distinct from PostgreSQL.
-->

捷径（当面临这种可能性较低的不幸组合时）是将元数据备份到一个独立的存储系统，其整个堆栈独立于主存储系统。因为我们在[“管理退缩”](#ref-ch17_managing_fallbacks)中覆盖，你可以选择适当的独立程度。例如，使用 PostgreSQL 数据库的系统可以将其数据库元数据存储在单独的 PostgreSqL 实例中，或者存储在与 PostgreSKL 在建筑和组织上不同的不同的数据库管理系统中。

<!-- English original
Both approaches have pros and cons. Where the trade-offs are justified for the system being designed, ideally you’ll use both for maximum resilience.
-->

这两种方法都有利弊。最好你都能用两者来达到最大韧性。

<!-- English original
Fallback backup systems can potentially be reused for various cross-system resilience needs. For example, encryption keys and related data verification mechanics must not be susceptible to complete loss, as that would cause permanent data loss. With sufficient security precautions, you could preserve the decryption keys needed to recover backup data and the encryption keys needed to re-encrypt the restored data so that it is readable only by its intended system.
-->

退后备份系统有可能被重新用于各种跨系统韧性需要。例如，加密密钥和相关的数据验证力学决不能完全丢失，因为这会造成永久数据丢失。在足够的安全防范下，您可以保存恢复备份数据所需的解密密钥和重新加密恢复的数据所需的加密密钥，以便它只能通过它预定的系统才能读取。

<!-- English original
Fallback backup systems should have appropriate protections, so you can rely on their resilience. For example, read-only backup systems should ensure that any read-write capabilities<a id="ref-id2561"></a><a id="ref-id2562"></a> cannot destroy the backed-up data.
-->

退后备份系统应该有适当的保护，这样你就可以依靠它们韧性。例如，只读备份系统应确保任何读写能力<a id="ref-id2561"></a><a id="ref-id2562"></a>不能破坏备份数据。

<!-- English original
<a id="sec-43"></a>
-->

<a id="sec-43"></a>

<!-- English original
### Recover Fast from Data Loss
-->

### 数据丢失后快速恢复

<!-- English original
Some of the scariest imaginable<a id="ref-rskman_datres_recov"></a><a id="ref-resil_datres_recov"></a> disasters occur when both data and metadata are lost, or when multiple storage layers are severely disrupted. This can apply across block-level and file-level storage systems, databases, and higher-level specialized data stores.
-->

某些最可怕的可想象 <a id="ref-rskman_datres_recov"></a> <a id="ref-resil_datres_recov"></a> 灾害发生于数据和元数据都丢失，或者多个存储层严重中断时。这可以适用于区块级和文件级的存储系统，数据库，以及更高层次的专门数据存储。

<!-- English original
If there’s even a recovery plan to execute, recovery speed becomes critical. This can be a matter of organizational survivability, and failure to recover can have a significant impact on users.
-->

恢复速度变得至关重要。这可以是一个组织生存的问题，而无法恢复可能对用户产生重大影响。

<!-- English original
Design expectations include:

- Storage systems should define a plan to be able to recover, at a minimum, enough that users’ data can start being restored from backups. The plan’s feasibility should be validated for at least one failure domain (see [“Recovering Failure Domains”](#ref-ch17_recovering_failure_domains)).
- Storage systems should estimate the time required to recover to the point where most user data can be restored, especially for systems that provide users with native backup solutions. Validation of this should already be covered by storage systems, but if not, remember that practicing recovery can uncover surprising roadblocks, such as struggling to obtain sufficient resource quotas for all user data.
- Storage systems should be designed with a clear strategy for whether to begin responding with no user data (while at least having the opportunity to explain the situation and possibly restore and reconcile later) or to remain unavailable until the full dataset has been recovered.
-->

设计预期包括：

- 存储系统应确定一项计划，以便至少能够恢复到用户数据从备份开始恢复的程度。该计划的可行性至少应有一个故障域（见[“追回故障域”](#ref-ch17_recovering_failure_domains)）加以验证。
- 存储系统应估计恢复到大多数用户数据可以恢复的地步所需的时间，特别是对于为用户提供本土备份解决方案的系统。储存系统应该已经对此加以验证，但如果不是，请记住，进行恢复可能会发现令人吃惊的路障，例如，努力争取获得所有用户数据的足够资源配额。
- 储存系统的设计应有一个明确的战略，即是开始没有用户数据（至少有机会解释情况，并可能在以后恢复和调节）作出反应，还是在全部数据集被收回之前一直无法使用。

<!-- English original
Because data loss can have unexpected secondary effects on operational capabilities, the risk of recovery plans failing or RPO/RTO/RWO targets (discussed in [“SLOs”](16-Data-Management.md#ref-ch16_slos)) not being met is elevated. This is expected, and the one definitive way to discover and mitigate those risks ahead of time is through qualification in <a id="ref-id2563"></a><a id="ref-id2564"></a>a realistic setting.
-->

由于数据丢失可能对操作能力产生意想不到的二次影响，因此回收计划失败或 RPO/RTO/RWO 目标（讨论于[“SLO”](16-data-management.md#ref-ch16_slos)）未实现的风险会增加。预计将如此，提前发现和减轻这些风险的一个明确途径是<a id="ref-id2563"></a><a id="ref-id2564"></a> 作出限定，以形成一个现实的环境。

<!-- English original
<a id="sec-44"></a>
-->

<a id="sec-44"></a>

<!-- English original
## Qualification
-->

## 资格验证

<!-- English original
As teams continue development, they <a id="ref-rskman_valres"></a><a id="ref-resil_valres"></a>need to ensure that changes continue to meet requirements and remain backward compatible. Qualification of resilience is critical to achieving this. You can think of qualification as validating your ability to maintain and grow users’ faith in your organization’s products and mission. Here are some areas of focus:
-->

随着团队的继续发展，他们<a id="ref-rskman_valres"></a><a id="ref-resil_valres"></a>需要确保变革继续满足要求，保持落后的兼容性。韧性的资格对于实现这一目标至关重要。获取资格证明可以维持并增强用户对组织产品和使命的信心。以下是一些重点领域：

<!-- English original
**Freshness**
-->

**新鲜度**

<!-- English original
Tests should be updated over time, as requirements change in response to lessons learned during outages. This applies to all testing categories and mechanisms covered in [Chapter 14](14-Testing.md#ref-ch14) and is applicable to resilience designs implemented by your systems and organization.
-->

测试应随着时间推移而更新，因为随着在服务中断期间吸取经验教训后，需求发生变化。这适用于[第 14 章](14-testing.md#ref-ch14)中涵盖的所有测试类别和机制，适用于由您的系统和组织实施的韧性设计。

<!-- English original
**Realism**
-->

**现实主义**

<!-- English original
Validation of resilience focuses on observing systems and teams in sufficiently realistic yet still controlled circumstances. To break this down further, you want to cover workflows within and across systems and teams when they are operating in normal, emergency, and even disaster modes (covered in [“Incident Modes”](#ref-ch17_incident_modes)). As mentioned in earlier chapters, resilience cannot be assumed if the expected behaviors haven’t been validated *realistically* and *recently enough*. Appropriately, use a mix of pre-production and in-production environments.
-->

韧性的验证侧重于在足够现实但依然受控制的情况下的观测系统和观测队。为了进一步细分，您想要覆盖系统内部和跨系统的工作流程，当它们运行在正常的，紧急的，甚至灾难模式（覆盖在[“事件模式”](#ref-ch17_incident_modes)中）时。先前各章提到，韧性 如果预期的行为没有得到验证*现实*和*最近已经够了*，则不能假定。适当采用预生产与内-生产环境混合使用。

<!-- English original
**Theoretical**
-->

**理论**

<!-- English original
Where practical validation is infeasible, theoretical exercises can still provide substantial value. For example, performing a realistic test of recovery from global data loss can subject your organization to existential risk. Instead, you can conduct a scenario-based “pretend” test (see “Disaster Role Playing” in [Chapter 28 of the first edition of this book](https://sre.google/sre-book/accelerating-sre-on-call)) that runs through all the relevant interactions and activities, leaving out the dangerous operations. It’s a bit like *Dungeons &amp; Dragons*, except players also know the “magical” IMAG protocol (discussed in [“Incident management”](07-SRE-Engagement-Models.md#ref-ch07_incident_management)). Then, following the theoretical exercise, the “players” can practice further by running safer variants of commands that surfaced during that exercise.
-->

在实际论证不可行的情况下，理论演练仍能提供实质价值。例如，对从全球数据损失中回收的进行现实的测试，可能会使你的组织面临存在风险。相反，你可以进行基于情景的“预设”测试（见[本书第一版第 28 章](https://sre.google/sre-book/accelerating-sre-on-call)中的“灾难角色扮演”），测试将所有相关的相互作用和活动都贯穿，而排除危险操作。也与*邓珍（ P） ； 龙*一样，除了玩家也懂得“魔法”IMAG 协议（讨论于[“事件管理”](07-sre-engagement-models.md#ref-ch07_incident_management)）之外。然后，在理论练习之后，“玩家”可以通过操作在演习期间浮出水面的更安全的指令变体来进一步练习。

<!-- English original
**Participation**
-->

**参与**

<!-- English original
If qualification activities are optional, they likely won’t be sustained. Instead, aim for what can be made cheap, repeatable, and automated, so that the qualification process is in place and focused on both discovery of novel failures and validation of remediated risks. Where appropriate, automate the scheduling of qualification activities, as well as reporting on their regularity and results. Automate all activities that don’t require human involvement. Where there are cross-team dependencies for qualification, ownership and responsibilities should be clear <a id="ref-id2565"></a><a id="ref-id2566"></a>and acknowledged.
-->

如果资格活动是可选的，那么这些活动很可能不会持续。相反，目标是能够使哪些东西变得便宜、可重复和自动化，以便资格审查程序到位，并侧重于发现新故障和验证补救风险。酌情使资格活动安排自动化，并报告其定期性和结果。将不需要人参与的所有活动自动化。在资格有跨团队依赖的情况下，所有权和责任应当明确<a id="ref-id2565"></a><a id="ref-id2566"></a>并得到承认。

<!-- English original
<a id="sec-45"></a>
-->

<a id="sec-45"></a>

<!-- English original
### Environments and Shifting Left
-->

### 环境与左移

<!-- English original
Teams should <a id="ref-rskman_valres_tstenv"></a><a id="ref-resil_valres_tstenv"></a>maintain environments for all key reliability and resilience test types to ensure adequate coverage of their systems. The organization should typically make provisioning these environments part of the testing strategy for all developers.
-->

团队应<a id="ref-rskman_valres_tstenv"></a><a id="ref-resil_valres_tstenv"></a>保持所有关键可靠性的环境，并韧性测试类型，以确保充分覆盖其系统。本组织通常应使这些环境成为所有开发者测试战略的一部分。

<!-- English original
System owners should then adapt each qualification activity to the appropriate environment. By using multiple environments, you balance safe risk allocation with gradual confidence building:

- Not all defects can be caught in earlier qualification phases (e.g., integration tests), because the fidelity of the systems under test is usually insufficiently representative of the system’s realistic (“lived”) experience. However, the more defects you catch early, the fewer escape to the later phases of qualification, where environments are larger and debugging is more expensive due to many changes being tested together.
- Defects can be caught more quickly after they are introduced in the qualification phases where testing can run more frequently. This happens more in the earlier phases than in the later phases, because testing is cheaper there (e.g., unit tests).
- Defects found in later phases of qualification should be mostly novel discoveries or surprise regressions not caught in earlier phases, with the majority of tests passing as a realistic confirmation of behaviors tested earlier.
-->

然后，系统所有人应当使每项资格活动适应适当的环境。通过使用多种环境，在安全风险分配与逐步建立信任之间取得平衡：

- 并非所有缺陷都可能出现在较早的资格审查阶段（例如，综合测试），因为所测试的系统的可靠性通常不足以代表系统的现实性（ " 寿命 " ）经验。然而，你早期发现的缺陷越多，越少逃到资格审查的后期，因为当时环境变大，调试由于许多变化被一起测试，因此成本更高。
- 缺陷者在进入资格审查阶段后，可以更快地被捕获，因为在那里，测试可以更频繁地进行。这在较早阶段比后期发生得更多，因为在那里的测试更便宜（例如单位测试）。
- 在资格审查的后期发现的缺陷，大多应当是新发现或未在前期发现的意外倒退，大多数测试都通过，作为对前期测试的行为的现实确认。

<!-- English original
After you reach a steady state of qualification coverage, the point of expensive tests in more realistic environments is to confirm that the cheaper tests in less realistic environments continue to represent and successfully qualify all important resilience behaviors. More realistic environments can also be used to validate human response plans, ensuring that operators can perform the appropriate actions when the system ends up outside its designed norms. It’s important to discover novel failure scenarios.
-->

在你达到资格覆盖的稳定状态后，在更现实的环境中昂贵的测试点是确认在更不现实的环境中更便宜的测试继续代表并成功认证所有重要韧性行为。还可以利用更现实的环境验证人类的应对计划，确保当系统最终超出其设计规范时操作者可以进行适当的行动。发现新式失败情景很重要。

<!-- English original
To reach that steady state, use only pre-production environments to test expected resilience behaviors that don’t require the full complexity of live production. This will help you establish a safety track record for the tests, which reduces <a id="ref-id2567"></a><a id="ref-id2568"></a>the probability that the same tests will cause outages if they’re repeated in production.
-->

使用前生产环境测试预期韧性不需要现场制作全部复杂的行为。这将帮助您为测试建立安全记录，降低 <a id="ref-id2567"></a><a id="ref-id2568"></a> 如果在生产中重复进行同样的测试，导致 服务中断 的概率。

<!-- English original
<a id="sec-46"></a>
-->

<a id="sec-46"></a>

<!-- English original
### Realistic Environments
-->

### 贴近真实情况的环境

<!-- English original
Qualification of resilience<a id="ref-id2569"></a><a id="ref-id2570"></a> should at some point use a test environment permitting setup of real and complete conditions for targeted failure scenarios. We’ll provide a few examples here, but it’s up to you to define what that looks like. Qualifications performed outside of these defined conditions are insufficient for building trust in the system’s resilience capabilities.
-->

韧性<a id="ref-id2569"></a><a id="ref-id2570"></a>的资格在某一时刻应当使用一种试验环境，允许为目标故障情景设定真实和完整的条件。由你来决定这看起来是什么样子。在这些确定的条件之外进行的资格不足以建立对系统韧性能力的信任。

<!-- English original
For example, to confirm user-visible recovery after the loss of several table rows, you must observe that your live system instance—the one that’s currently serving errors to users—resumes its functions after you restore a backup or snapshot and copy the missing table rows from there into the live database. By actually deleting table rows in such a test, you definitively exercise many parts of the expected recovery workflow. Make sure that the test succeeds regularly in non-production environments before repeating it in production, and that it uses test data created and added in production specifically for this purpose.
-->

例如，为了确认在丢失了几个表格行之后的用户可见恢复，您必须注意，您当前为用户提供错误服务的系统实例，即您恢复备份或快照，并将缺失的表格行复制到实时数据库后，恢复了它的功能。通过在这样的测试中实际删除表格行，你肯定会行使预期的回收工作流程的许多部分。确保试验在生产中重复之前经常在非生产环境中成功，并且使用生产中专门为此而创造和添加的试验数据。

<!-- English original
As another example, to qualify a “rollback” of a production router by reinstalling and reconfiguring its OS over its standard out-of-band network interface, ensure that your network isolates that router such that it cannot communicate with anything using its normal network ports. Then, after the qualification procedure completes, deisolate the router and confirm it resumes normal functions.
-->

另一个例子是，通过重新组合和重新配置其 OS 于其标准频段外网络接口，对生产路由器的“回滚”进行限定，确保您的网络隔离该路由器，使其无法使用其正常的网络端口与任何内容进行通信。然后，在资格程序完成后，将路由器解离，确认它恢复正常功能。

<!-- English original
It can be expensive to build and maintain environments for realistic testing. At Google, we find multiple uses for these environments, which increases our ROI. Building and testing system resilience in these environments helps offset the costs of the physical resources and operational toil of maintaining extra instances of every system that makes up the ecosystem whose resilience we test.
-->

建立和维护现实测试环境可能很昂贵。而在 Google，我们发现这些环境的多种用途，这增加了我们的 ROI。在这些环境中建造和测试系统韧性有助于抵消实际资源的成本和运行中的琐务的成本，即维持构成我们测试的韧性生态系统的每一个系统的额外实例。

<!-- English original
<a id="sec-47"></a>
-->

<a id="sec-47"></a>

<!-- English original
### Practical Validation
-->

### 切实可行的验证

<!-- English original
Regardless of the <a id="ref-rskman_valdescons"></a><a id="ref-resil_valdescons"></a>test environment you select, or whether the exercise is theoretical, validation should be performed regularly, at a frequency commensurate with the value and costs in each specific case. It can be achieved through a single test or a combination of multiple tests, but only the end-to-end aggregate workflows that accomplish recovery outcomes count as practical validation.
-->

无论您选择的<a id="ref-rskman_valdescons"></a><a id="ref-resil_valdescons"></a>测试环境，或练习是否是理论性的，验证应当定期进行，频率与每个具体案例的价值和成本相称。可以通过单一测试或多个测试的组合实现，但只有完成回收结果的端到端聚合工作流程算作实际验证。

<!-- English original
Design expectations include:

- Resilient behaviors (expected reactions and recovery actions in response to changing production conditions) should be observed in practice. The more critical system components and/or interactions there are, the more coverage and realism their validation deserves. Realism includes setting the conditions that would evoke a resilience response from a real system or its high-fidelity copy, and confirming that the response meets expectations.
- Teams should validate their operational abilities in all modes of operational disruption (see [“Incident Modes”](#ref-ch17_incident_modes)) applicable to their systems, prioritized commensurately with tracked risk assessments. This includes setting up the work environment (workstation, shell or browser access to tools, etc.), locating and accessing relevant standard operating procedures (playbooks), and executing actions that investigate or modify a realistic instance of the system.
-->

设计预期包括：

- 在实践中应注意耐力行为（针对不断变化的生产条件的预期反应和恢复行动）。系统组件和/或互动越重要，其验证范围就越广，就越具有现实性。现实主义包括设定条件，从一个真正的系统或高度的诚实副本中引起韧性个响应，并证实响应符合预期。
- 各团队应验证其业务能力，其运作方式应适用于其系统（见[“事件模式”](#ref-ch17_incident_modes)），其优先顺序应与跟踪风险评估相称。这包括建立工作环境（工作站、软件或浏览器访问工具等），查找和访问相关标准作业程序（游戏本），以及执行调查或修改系统现实实例的行动。

<!-- English original
For example, Google’s resilience engineering team would prepare a realistic environment that simulates disaster conditions, tuned for practically validating a large set of disaster recovery scenarios, as well as testing operations continuity across incident responders. Within this environment, we would isolate systems from the rest of production (e.g., making DNS and load balancing unavailable, among many other critical dependencies), setting the stage for uniquely valuable DiRT tests (see [“Disaster Recovery and Resilience”](14-Testing.md#ref-ch14_disaster_recovery_and_resilience)). The on-callers participating in those tests could then practice recovery procedures in conditions matching the outage conditions they wanted to validate against. In tests simulating a substantial network outage, for example, this might enable the discovery of localized cyclic dependencies and behaviors that made certain systems completely unusable (and were easy to fix).
-->

例如，Google 的韧性工程团队将准备一个模拟灾害条件的现实环境，用于实际验证一大批灾后恢复情景，以及测试事件应对者之间的运行连续性。在这种环境中，我们将把系统与其他生产部分隔离开来（例如，使 DNS 和负载均衡无法使用，以及许多其他关键依赖），为具有独特价值的 DIRT 测试创造条件（见[“灾后恢复和韧性”](14-testing.md#ref-ch14_disaster_recovery_and_resilience)）。参加这些测试的待命人员随后可以在符合服务中断他们希望验证的条件的条件下实施恢复程序。例如，在模拟一个实质性网络的测试中服务中断，这可能使得能够发现局部的循环依赖性和行为，使得某些系统完全无法使用（并且易于修复）。

<!-- English original
As another example, Google’s teams occasionally handle imminent power loss in datacenters. In these situations, emergency power-off procedures for affected clusters rely on the safe shutdown of local infrastructure systems. Joint emergency training for datacenter and SRE teams involves real cluster reboots, under controlled but absolutely real conditions.
-->

另一个例子是 Google 的团队偶尔在数据中心处理即将发生的断电。在这种情况下，受影响集群的紧急停电程序依赖于当地基础设施系统的安全关闭。为数据中心 SRE 团队联合进行应急培训，涉及在控制但绝对真实的条件下，真正的集群复发。

<!-- English original
These examples are meant to show how, due to the complexity of Google’s technical stack, systems and teams cannot rely solely on designs or theoretical exercises. Instead, we aim to develop maturity demonstrated through continuous validation of resilience capabilities. That maturity can be represented by an expanding set of clear statements in the form: “Workflow X is resilient to failure Y, as measured by Z.”
-->

这些例子意在表明，由于 Google 技术堆栈的复杂性，系统和团队无法完全依靠设计或理论练习。相反，我们的目标是通过持续验证韧性能力来发展成熟度。这种成熟性可以用一系列扩大的明确声明来表示：“工作流 X 对失败 Y 具有弹性，以 Z 来衡量。”

<!-- English original
*What to validate* (the sets of X, Y, and Z) can be defined when systems proactively and regularly perform resilience scenario analysis, triage identified gaps (using approaches such as STPA and CAST), and select which of them need coverage, even in <a id="ref-id2571"></a><a id="ref-id2572"></a>emergency mode.
-->

*验证什么* （X，Y，和 Z 的套件）可以在系统主动和定期进行韧性情景分析时定义，分解识别差距（使用 STPA 和 CAST 等方法），并选择其中哪些需要覆盖，甚至在<a id="ref-id2571"></a> <a id="ref-id2572"></a>应急模式中。

<!-- English original
<a id="sec-48"></a>
-->

<a id="sec-48"></a>

<!-- English original
## Emergency Mode
-->

## 应急模式

<!-- English original
Incident response, <a id="ref-id2573"></a><a id="ref-id2574"></a><a id="ref-id2575"></a>covered in [Chapter 10](10-Incident-Management-and-On-Call.md#ref-ch10), focuses on mitigating failures. But if failures begin to inhibit incident response itself, things stop being normal for responders. At Google, we call these conditions *emergency mode*. To prepare for these conditions, rather than trying to anticipate every possible permutation of failures, we’ve designed a set of flexible response capabilities that have broad applicability.
-->

事件响应，<a id="ref-id2573"></a> <a id="ref-id2574"></a> <a id="ref-id2575"></a> 涵盖[第 10 章](10-incident-management-and-on-call.md#ref-ch10)，侧重于减轻失误。但如果失败开始抑制事件响应本身，事情就不再是反应者所常态。以 Google，我们称之为这些条件*紧急模式*。为了准备这些条件，我们设计了一套具有广泛应用性的灵活反应能力，而不是试图预测各种可能的失败。

<!-- English original
For example, a responder typically uses security credentials, network access, authorization proxies, communications, incident management software, and other tools to triage outages and execute mitigations (e.g., expedited rollbacks or data pushes). When some of these components break (e.g., issuing new credentials), parts of the incident response break, too. The affected responders then need alternative ways to carry out their operational tasks. These responders are now in emergency mode.
-->

例如，一个响应者通常使用安全证书，网络访问，授权代理，通信，事件管理软件，以及其他工具来进行分解服务中断并执行缓解（例如快速回滚或数据推。当部分这些组件断裂（如发布新证书）时，部分事件响应中断，也。受影响的应对人员随后需要其他方式来履行其行动任务。这些响应者现在处于紧急状态。

<!-- English original
The overall objective is to ensure incident response can continue, even when core services and infrastructure—including the tools for recovery—are failing, thereby preventing a complete lockout. This can be achieved by creating distinct, highly resilient fallback mechanisms for critical capabilities such as access, communications, approvals, and other response CUJs.
-->

总的目标是确保事件响应能够继续下去，即使核心服务和基础设施——包括恢复工具——失败，从而防止完全关闭。可以通过为准入、通信、批准和其他反应等关键能力建立独特、具有高度复原力的后退机制来实现这一目标 CUJs。

<!-- English original
Designing for emergency mode involves organization-wide and system-specific investments. Generally, the larger the outage, the less infrastructure remains available to support incident response, the more responders are forced into emergency mode, and the more effectively they need to collaborate to mitigate that outage. In these conditions, responders need clear and composable solutions for common parts of incident response CUJs.
-->

应急模式的设计涉及全组织和系统具体投资。一般来说，规模越大服务中断，支持的基础设施仍然较少事件响应，反应者被迫进入应急状态，他们越需要更有效地合作来缓解服务中断。在这些条件下，反应者需要针对事件响应 CUJs 中共同部分的明确和可堆叠的解决方案。

<!-- English original
<a id="ref-ch17_incident_modes"></a>
-->

<a id="ref-ch17_incident_modes"></a>

<!-- English original
<a id="sec-49"></a>
-->

<a id="sec-49"></a>

<!-- English original
### Incident Modes
-->

### 事件模式

<!-- English original
Incident <a id="ref-res_incres_incmod"></a><a id="ref-incres_incmod"></a><a id="ref-ememod_incmod"></a>modes are a tiered approach to incident response that categorizes operational circumstances based on the severity of a failure ([Figure 17-2](#ref-ch17_fig02)). A key consideration is how that failure affects the tools and infrastructure used to manage the incident itself ([Table 17-1](#ref-ch17_table_01)).
-->

事件<a id="ref-res_incres_incmod"></a><a id="ref-incres_incmod"></a><a id="ref-ememod_incmod"></a>模式是针对事件响应的一种分级方法，根据故障的严重程度对操作环境进行分类（[图 17-2](#ref-ch17_fig02)）。一个关键的考虑因素是，这一失败如何影响用于管理事件本身的工具和基础设施（[表 17-1](#ref-ch17_table_01)）。

<!-- English original
<a id="ref-ch17_fig02"></a>
![Diagram illustrating the escalation of incident severity from Normal mode to Emergency and Disaster modes.](assets/sre2_1702.png)
-->

<a id="ref-ch17_fig02"></a>
![图表说明事件严重性从正常模式升级到紧急情况和灾害模式。](assets/sre2_1702.png)

<!-- English original
**Figure 17-2. Incident severity usually grows as incident mode degrades toward disasters**
-->

**图 17-2. 事件严重程度通常随着事件模式向灾害的退化而增加**

<!-- English original
<a id="ref-ch17_table_01"></a>
-->

<a id="ref-ch17_table_01"></a>

<!-- English original
**Table 17-1. Comparison of incident modes**

| **Mode** | **Key characteristics** | **Dependencies and tools** | **Target responders** |
| --- | --- | --- | --- |
| Normal | The standard mode of operations for everyday incidents, used when failures are routine and do not stop the incident response process. | Uses high-dependency systems, standard interfaces, and rich features. | Everyone, most of the time. |
| Emergency | Failures inhibit the use of normal incident response tools, but it’s possible to anticipate and plan for these failures by building robust fallbacks that allow responders to more or less follow the standard incident response process. | Uses low-dependency fallback systems, which may maintain the same standard interfaces familiar to responders. | Everyone, most of the time, but with possible capacity or security restrictions (most responders who operate in normal mode can switch to emergency mode fallbacks with minimal training and usually on the spot). |
| Disaster | The last-resort mode for catastrophic events, where responders rely on specialized skills and tools in the absence of fundamental distributed services (e.g., global network failure). | Uses zero-dependency components and adapts available interfaces to work together (e.g., command-line tools, direct network access). | Small specialized operations teams with rigorous training for required highly technical skills. |
-->

**表 17-1. 事件模式比较**

| **模式** | **主要特点** | **依赖性和工具** | **目标响应者** |
| --- | --- | --- | --- |
| 普通类 | 日常事件的标准操作模式，当故障为常规时使用，不停止事件响应过程。 | 使用高依赖性系统，标准接口，以及丰富的特性。 | 大家，大多数时候。 |
| 紧急情况 | 故障会抑制正常事件响应工具的使用，但通过建立强力的倒置，让响应者或多或少遵循标准事件响应过程，可以对这些故障进行预测和计划。 | 使用低依赖性倒置系统，这些系统可能保持响应者熟悉的相同标准接口。 | 每个人，大部分时间，但都有可能的能力或安全限制（大多数在正常模式下运行的响应者可以在训练最少的情况下，并通常在现场进行切换，改为应急模式后退）。 |
| 灾害 | 灾难事件的最后手段模式，即因应者在没有基本的分布式服务（如全球网络故障）的情况下依赖专门技能和工具。 | 使用零依赖性组件，并调整可用的接口，以协同工作（例如命令行工具，直接网络访问）。 | 小型专门行动队，接受严格训练，具备所需的高技术技能。 |

<!-- English original
This chapter focuses primarily on emergency mode, because emergencies have much higher probability than disasters and deserve priority in engineering investment. As mentioned earlier, you should still make plans for disasters and allocate sufficient engineering capacity to manage them.
-->

本章主要侧重于应急模式，因为应急的概率远高于灾害，在工程投资方面值得优先。如前所述，你仍应制定灾害计划，并分配足够的工程能力来管理灾害。

<!-- English original
Incident modes can provide distinct roadmaps for both system developers and incident responders, helping them maintain operational capacity during failures. For leadership, understanding incident modes can help sustain investment in those roadmaps, ensuring <a id="ref-id2576"></a><a id="ref-id2577"></a><a id="ref-id2578"></a>they remain effective over time.
-->

事件模式可以为系统开发者和事件应对者提供独特的路线图，帮助他们在故障时保持操作能力。对于领导者来说，了解事件模式有助于维持对这些路线图的投资，确保<a id="ref-id2576"></a><a id="ref-id2577"></a><a id="ref-id2578"></a>它们随着时间的推移继续有效。

<!-- English original
<a id="sec-50"></a>
-->

<a id="sec-50"></a>

<!-- English original
### For System Developers
-->

### 面向系统开发人员

<!-- English original
Emergency mode preparedness <a id="ref-res_ememod_sysdev"></a><a id="ref-ememod_sysdev"></a>guides system design to ensure resilience by creating layered, low-dependency fallbacks. System developers should:
-->

紧急模式准备 <a id="ref-res_ememod_sysdev"></a> <a id="ref-ememod_sysdev"></a> 指导系统设计，通过创建层化，低依赖性回落来保证韧性。系统开发人员应当：

<!-- English original
**Design for low dependency.**
-->

**低依赖性的设计。**

<!-- English original
Create simplified versions of systems expected to still work in emergency mode, using the smallest set of required dependencies spread across the smallest set of failure domains. For example, it’s ideal if the whole system (with dependencies) fits onto one machine and doesn’t have RPC dependencies outside that machine. Not every system needs such a fallback, given the implementation constraints. Prioritize the smallest number of critical systems necessary for bootstrapping your organization’s technical stack to the point where the majority of engineers can play a role in recovering the totality of your systems.
-->

使用分布在最小的故障域的最小的一组所需依赖关系，创建预计仍在紧急模式下运行的系统简化版本。以一个机器为例，如果整个系统（有依赖性）适合一台机器，而没有 RPC 该机器以外的依赖性，那就很理想了。并不是每个系统都需要这种倒退，因为执行受到制约。优先安排最小数量的关键性系统，将组织的技术堆栈拖到大多数工程师在恢复整个系统的过程中能够发挥作用的程度。

<!-- English original
**Maintain interface consistency.**
-->

**保持接口的一致性。**

<!-- English original
Ensure that normal and emergency mode components use compatible interfaces, to optimize transitions for responders. For example, to switch to a fallback system, the responder will need to change the address of the system they use but shouldn’t need to change the core elements of their workflow.
-->

确保正常模式和应急模式组件使用兼容接口，优化响应器的过渡。例如，要切换到倒置系统，应答者需要改变他们使用的系统的地址，但不需要改变他们工作流程的核心要素。

<!-- English original
**Define fallback capabilities.**
-->

**定义倒置能力。**

<!-- English original
Contribute documentation modules for fallbacks available for the system’s functions and indicate how to correctly activate low-dependency features in the adopted fallback solutions.
-->

提供系统功能可用的倒置文件模块，并说明如何正确激活所采用的倒置解决方案中的低依赖性特性。

<!-- English original
**Support mode transitions.**
-->

**支持模式过渡。**

<!-- English original
Systems should be able to detect failure, suggest to the user how to activate fallbacks or low-dependency modes, and show clear indicators when they are operating in emergency mode. For example, error messages could include actionable guidance for switching to a fallback. This can substantially reduce cognitive load on responders.
-->

系统应能够检测故障，向用户建议如何激活倒置模式或低依赖模式，并在紧急模式下运行时显示清晰的指标。例如，错误信息可以包括可操作的转换为倒置的指南。这可以大大减少反应器的认知负荷。

<!-- English original
**Retain usability during failures.**
-->

**失败时保留可用性。**

<!-- English original
Systems should remain stable during failures that disable features (e.g., through graceful degradation of GUI or CLI behaviors). Avoiding complete user interface failure and reducing responders’ cognitive load improves incident management efficiency at scale over time.
-->

在功能失效的故障（例如通过优雅降级 GUI 或 CLI 行为）时，系统应该保持稳定。避免用户界面完全失效，减少应答者的认知负荷，可以提高事件管理 随时间推移而达到规模的效率。

<!-- English original
**Retain security posture.**
-->

**保持安全态势。**

<!-- English original
The security posture of system components *must not degrade* as you move from normal to emergency to disaster mode. This discourages attempts to <a id="ref-id2579"></a><a id="ref-id2580"></a>bypass security by intentionally breaking normal systems.
-->

系统组件的安全态势*不得贬低*，随着你从正常状态向紧急状态转向灾难模式。这阻止了通过故意突破正常系统绕过安全性的尝试<a id="ref-id2579"></a><a id="ref-id2580"></a>。

<!-- English original
<a id="sec-51"></a>
-->

<a id="sec-51"></a>

<!-- English original
### For Incident Responders
-->

### 面向事件响应人员

<!-- English original
The tiered incident <a id="ref-res_ememod_increspz"></a><a id="ref-ememod_incresp"></a>modes can serve as a framework for cognitive simplification, providing responders with a structured decision tree to navigate complex outages. Incident responders should:
-->

分层事件<a id="ref-res_ememod_increspz"></a><a id="ref-ememod_incresp"></a>模式可以作为一个认知简化的框架，为应答者提供结构化的决策树来导航复杂服务中断。事件应对人员应当：

<!-- English original
**Follow decision flow.**
-->

**随决定流。**

<!-- English original
Upon incident activation, responders should evaluate the situation through a principled sequence to determine the appropriate operational mode:

1. Is the normal workflow available? (This evaluation happens implicitly.)

   - *Yes*: Remain in *normal* mode and focus on mitigating failures.
   - *No*: Proceed to the next evaluative step.
2. Is the system or procedure providing guidance to use emergency fallbacks?

   - *Yes*: Transition to *emergency* mode by substituting the specified fallbacks into the familiar workflows.
   - *No*: Wait for workflow owners to fix it, or, if you cannot wait, transition to *disaster* mode by coordinating a specialized response team of available production experts with the most relevant experience and knowledge.
-->

事件启动后，应对人员应通过原则序列评估情况，以确定适当的操作模式：

1. 正常的工作流程是否可用？ （这一评价是隐含的。）

   - *是*：保留在*常规*模式中，并注重减轻故障。
   - *否*：继续下一步评价。
2. 该系统或程序是否为使用紧急退缩器提供指导？

   - *是*：通过将指定的倒计时器替换到熟悉的工作流程中，向*紧急*模式过渡。
   - *否*：等待工作流程所有者修复，或者，如果你不能等待，通过协调一个由拥有最相关经验和知识的可用生产专家组成的专门响应团队，向*灾难*模式过渡。

<!-- English original
**Embrace fallbacks.**
-->

**拥抱倒背。**

<!-- English original
Responders should view mode transitions as a simplified, binary choice to switch to fallbacks. This mindset ensures efficacy during even the most extreme failure scenarios.
-->

响应者应当将模式过渡视为一个简化的二进制选择，以切换到倒置。这种心态确保了即使在最极端的失败情况下的功效。

<!-- English original
**Prefer guidance over automation.**
-->

**优先指导于自动化。**

<!-- English original
During an outage, automated systems might not see the full system state or the potential hazardous side effects of their actions. Systems should favor providing actionable guidance to human responders rather than fully automating response. Responders should validate recommendations before acting on them.
-->

在服务中断期间，自动化系统可能看不到其行动的全部系统状态或潜在的危险副作用。系统应倾向于为人类应对者提供可采取行动的指导，而不是使应对完全自动化。答复者在对建议采取行动之前，应先予以确认。

<!-- English original
**Anticipate mixed modes.**
-->

**预想混合模式。**

<!-- English original
Production environments are complex; responders may operate in multiple modes simultaneously, as individual tools and workflows transition based on the degradation of their specific dependency chains. For example, to mitigate outages of Google Chat, responders need to use secondary communication tools as fallbacks, but all other response capabilities might still be in normal mode.
-->

生产环境是复杂的；响应者可能同时以多种模式运行，作为单个工具和工作流程的转换，基于其特定的依赖链的退化。例如，为了缓解 Google Chat 中的服务中断，响应者需要使用次级通信工具作为回落，但所有其他响应能力可能仍然处于正常模式。

<!-- English original
Consider procedures for an emergency rollback or an emergency upsize of capacity. These are generic safe mitigations critical to preventing and mitigating outages, used to expedite changes when time is of essence. Normally, these actions might work with a few simple actions in a management app or a web interface (this is true at Google). However, in emergency mode, the responder might see an error message leading them to documentation for crafting an equivalent CLI command and running it in the appropriate environment. While the CLI differs from the app, the process remains conceptually standard and familiar to the responder. The responder can follow that guidance, and with <a id="ref-id2581"></a><a id="ref-id2582"></a>a little extra delay, initiate the emergency action.
-->

考虑紧急情况回滚或能力紧急提升的程序。这些都是对预防和缓解至关重要的一般安全缓解措施服务中断，在时间紧要时用于加速变化。通常，这些行动可能与管理 app 或网络界面中的一些简单动作（这在 Google 中是真实的）一起工作。然而，在应急模式下，响应者可能会看到一个错误消息引导他们到文档中来设计等效的 CLI 命令，并在适当的环境下运行。虽然 CLI 与应用不同，但过程在概念上仍为标准，且为响应者所熟悉。反应者可以遵循该指导，加时<a id="ref-id2581"></a><a id="ref-id2582"></a>，启动紧急行动。

<!-- English original
<a id="sec-52"></a>
-->

<a id="sec-52"></a>

<!-- English original
### For Leadership
-->

### 面向领导层

<!-- English original
Understanding <a id="ref-id2583"></a><a id="ref-id2584"></a>emergency mode can help organizational leadership prepare for risks during complex outages and sustain that preparedness over time. Leaders should focus on:
-->

理解<a id="ref-id2583"></a><a id="ref-id2584"></a> 应急模式可以帮助组织领导在复杂时期做好风险准备服务中断，并随着时间的推移保持这种准备。领导人应注重：

<!-- English original
**Broad mitigations**
-->

**广泛缓解措施**

<!-- English original
Teams should be able to perform relevant mitigations already prepared for normal mode in affected critical components, and in a timely manner. For example, following a large-scale disruption, systems might need to move quickly into healthy failure domains, and subsequently to fully recover the vacated failure domains (e.g., to avoid data loss or reclaim lost capacity).
-->

各团队应能够及时开展已经为受影响关键部件的正常模式准备的相关缓解工作。例如，在出现大规模中断后，系统可能需要迅速进入健康的故障域，随后完全恢复空出的故障域（例如避免数据丢失或恢复丧失的能力）。

<!-- English original
**Resilient workflows**
-->

**耐力工作流程**

<!-- English original
Teams and systems should identify and fix regressions or gaps in their workflows for emergency mode, and report gaps in how other teams integrate and document these workflows. A common regression is when low-dependency fallbacks develop cyclic dependencies on their main systems (for which they are the fallback), so the fallbacks become unreliable. For example, when upgrading a system’s dependency to a new technology, teams might configure both the main and the fallback with the same new backends, forgetting that the fallback requires a distinct low-dependency variant. These changes must be detected and undone promptly.
-->

各团队和系统应查明并弥补其应急模式工作流程中的回归或漏洞，并报告其他团队如何整合和记录这些工作流程方面的漏洞。一个常见的回归是低依赖性后退发展出对自身主要系统的循环依赖（对于这些系统，它们就是后退），因此后退变得不可靠。例如，在将系统的依赖性提升到新技术时，团队可能同时配置主机和倒置机，配置相同的新后端，而忘记倒置机需要一个明显的低依赖性变体。必须迅速发现并消除这些变化。

<!-- English original
**Response CUJs**
-->

**事件响应中的关键用户路径**

<!-- English original
Leadership should define, select, and pursue CUJs essential for incident response in emergency mode. As a result, teams and systems should be able to participate effectively—and on a short timeline—in mitigations up to company-wide scale during prolonged or permanent failures of the underlying infrastructure.
-->

领导者应在紧急情况下界定、选择和追求 CUJs 对事件响应至关重要。因此，在基础基础设施长期或永久失效期间，各团队和系统应能够有效地——并在很短的时间内——参与到全公司规模的缓解措施中。

<!-- English original
Another role of leadership is to compensate with discipline (e.g., policies and conformance checks) for the natural tendency of people to deprioritize lower-probability risks, even if their impact is perceived as high.
-->

领导的另一个作用是用纪律（如政策和合规检查）来补偿人们自然地倾向于将低概率风险从优先级中去除，即使其影响被认为很高。

<!-- English original
<a id="sec-53"></a>
-->

<a id="sec-53"></a>

<!-- English original
### Response CUJs
-->

### 事件响应中的关键用户路径

<!-- English original
You can think <a id="ref-res_incrsp_rspcuj"></a><a id="ref-incresp_rspcuj"></a><a id="ref-cuj_incres"></a><a id="ref-respcujp"></a>about incident response in terms of two high-level influences:

- What people need to do
- What systems supporting people can do
-->

你可以认为<a id="ref-res_incrsp_rspcuj"></a><a id="ref-incresp_rspcuj"></a><a id="ref-cuj_incres"></a><a id="ref-respcujp"></a> 大约事件响应 两种高层影响：

- 人需要做的事人需要做的是人需要做的是人需要做的
- 支持人们的系统能做什么

<!-- English original
Together, these determine a minimal set of *response CUJs* that are high-level, sufficient, and practical. Response CUJs must be composable, to enable arbitrary response paths toward mitigation and dependable and redundant, to prevent response lockouts. Each CUJ must be translated into one or more variants, implemented by concrete procedures and systems and with minimal divergence from what responders normally do.
-->

这些共同决定了一套最基本*回应 CUJs*，是高层次，足够，实用的。CUJs 反应必须是可调和的，以便能通过任意的反应途径实现缓解，并做到可靠和多余，防止反应中断。每种 CUJ 必须转化为一种或多种变体，通过具体的程序和系统加以实施，与答复者通常的做法差别最小。

<!-- English original
For example, during an outage, responders might need to provide quick internal updates to executives. That ability could be constrained if the primary or secondary internal communication tools are down, or if responders are not able to quickly figure out the outage’s impact. Therefore, we should have multiple solutions for the following CUJs: inspecting the production state of components affected by the outage, and communicating and collaborating among responders and with executives. Those solutions might include systems for inspecting production state and documented workflows for performing the inspections in emergency mode.
-->

例如，在服务中断期间，回应者可能需要向高管提供快速的内部更新。如果主要或次要内部通信工具被关闭，或者反应者无法迅速找出服务中断的影响，这种能力就可能受到限制。因此，我们应该有多种解决方案，用于以下 CUJs：检查受服务中断影响的组件的生产状态，在反应方之间以及同执行官进行沟通与合作。这些解决办法可包括检查生产状态的系统以及记录的应急检查工作流程。

<!-- English original
[Table 17-2](#ref-ch17_table_02) shows categories of response CUJs we consider valuable in emergency mode. The prefixes can be used when creating IDs for the response CUJs.
-->

[表 17-2](#ref-ch17_table_02) 显示反应的类别 CUJs 我们认为在紧急情况模式中很有价值。前缀可以在创建 IDs 时用于响应 CUJs。

<!-- English original
<a id="ref-ch17_table_02"></a>
-->

<a id="ref-ch17_table_02"></a>

<!-- English original
**Table 17-2. Categories of response CUJs**

| **Prefix** | **Category** | **Description** |
| --- | --- | --- |
| comms | Establishing communications | Responders can connect and coordinate with each other, even when normal tools like Chat/Meet are down. |
| imag | Coordinating response | Responders can manage the incident lifecycle (declaration, roles, tracking, handoff) using the IMAG protocol. |
| dash | Informing stakeholders | Responders can provide timely updates internally (to executives) or externally (to customers). |
| reach | Accessing systems | Responders can reach system components (hardware devices, service endpoints) that need fixing or have tools for incident response or recovery, even if normal network/office paths are unavailable. |
| doc | Accessing documentation | Responders can access critical documentation (procedures, guides), even if standard Google Docs or Markdown access is disrupted. |
| priv | Activating permissions | Responders can gain the necessary production privileges to modify systems, including mode-appropriate multiparty authorization flows if needed. |
| dbg | Debugging systems | Responders can investigate system behavior, view monitoring data, and read logs to diagnose issues during an outage. |
| fix | Modifying systems | Responders can make production changes, including rollbacks, resource adjustments, configuration changes, and load-balancing changes. |
-->

**表 17-2. 反应类别 CUJs**

| **前缀** | **类别** | **说明** |
| --- | --- | --- |
| 通讯 | 建立通信 | 响应器可以互相连接和协调，即使像 Chat/Meet 这样的普通工具已经下架。 |
| 图像 | 协调反应 | 响应者可以使用 IMAG 协议来管理事件生命周期（声明，角色，跟踪，交接）。 |
| 破折号 | 通知利益相关方 | 响应者可以及时提供内部（向高管）或外部（向客户）的更新。 |
| 到达 | 进入系统 | 响应器可以到达需要修补或有工具的系统组件（硬件设备，服务端点）事件响应或恢复，即使没有正常的网络/办公路径。 |
| 医生 | 查阅文件 | 响应者可以访问关键文档（程序，向导），即使标准 Google Docs 或 Markdown 访问中断。 |
| 简化 | 激活权限 | 响应者可以获得必要的生产特权来修改系统，包括在需要时采用适合模式的多方授权流。 |
| 数据 | 调试系统 | 响应者可以调查系统行为，查看监控数据，并读取日志来诊断一个期间的问题服务中断。 |
| 固定 | 修改系统 | responders 可以进行生产改变，包括回滚，资源调整，配置改变，以及负载平衡改变。 |

<!-- English original
Within each CUJ category, you can define actual response CUJs and their essential capabilities and attributes, including which systems implement them. Here’s a short example showing two actual CUJs for the establishing communications (“comms”) category:

- *CUJs*:

  - Real-time text messages among responders (“comms-text”).
  - Real-time audio/video conversations among responders (“comms-av”).
- *Normal systems*: Google Chat, Google Meet, Gmail
- *Fallback systems*: IRC, direct phone calls (cellular)
-->

在每一个 CUJ 类中，可以定义实际反应 CUJs 及其基本能力和属性，包括哪些系统执行这些反应。以下是一个简单的例子，其中显示两个实际 CUJs 用于建立通信类别（comms）：

- *CUJs*:

  - 答复者之间的实时短信（“comms-text”）。
  - 答复者之间的实时音频/视频对话（“comms-av”）。
- *普通系统*：Google 聊天，Google 相遇，Gmail
- *退缩系统*：IRC，直通电话（手机）。

<!-- English original
It can be helpful to map the response CUJs to systems and procedures and the supported incident modes (N for normal, E for emergency). Tables [17-3](#ref-ch17_table_03), [17-4](#ref-ch17_table_04), and [17-5](#ref-ch17_table_05) are examples of what this might look like at Google. For brevity, we’ve included only three systems (the columns to the right in those tables); in reality, the number of systems can vary. The systems shown in these examples are:
-->

将反应 CUJs 映射到系统和程序以及所支持的事件模式（N 为正常，E 为紧急）上可以有所帮助。表[17-3](#ref-ch17_table_03)，[17-4](#ref-ch17_table_04)，[17-5](#ref-ch17_table_05)是这在 Google 可能看起来的例证。简言之，我们只包括三个系统（这些表格右侧的栏）；实际上，系统的数量可能有所不同。例子显示的系统如下：

<!-- English original
**Chat**
-->

**聊天**

<!-- English original
Google Chat, used for communications using text and images
-->

Google 聊天，用于使用文本和图像进行通信

<!-- English original
**Meet**
-->

**相见**

<!-- English original
Google Meet, used for voice and video communications
-->

Google 见面，用于语音和视频通信

<!-- English original
**Fallback**
-->

**倒车**

<!-- English original
Represents our lower-dependency solutions designed for emergency mode
-->

代表我们为紧急模式设计的低依赖性解决方案

<!-- English original
**IRM**
-->

**IRM**

<!-- English original
Google’s internal incident response management system for the outage lifecycle
-->

Google 内部事件响应 生命周期管理制度服务中断

<!-- English original
**Docs**
-->

**文档**

<!-- English original
Google Docs, used for collaborating on dynamic unstructured information
-->

Google Docs，用于在动态无结构信息上的合作

<!-- English original
**GCS**
-->

**GCS**

<!-- English original
Google’s public [Cloud Status site](https://oreil.ly/7pPao)
-->

Google 大众 [云态网站](https://oreil.ly/7pPao)

<!-- English original
**PSH**
-->

**PSH**

<!-- English original
Google’s public [Personalized Service Health site](https://oreil.ly/W572P)
-->

Google 大众 [个性化服务保健站点](https://oreil.ly/W572P)

<!-- English original
<a id="ref-ch17_table_03"></a>
-->

<a id="ref-ch17_table_03"></a>

<!-- English original
**Table 17-3. Response CUJs for communications**

| **CUJ ID** | **Description** | **Chat** | **Meet** | **Fallback** |
| --- | --- | --- | --- | --- |
| comms-text | Real-time text messages among responders. | N |  | E |
| comms-av | Real-time audio/video conversations among responders. |  | N |  |
-->

**表 17-3. 来文的答复 CUJs**

| **CUJ ID** | **说明** | **聊天** | **相见** | **倒车** |
| --- | --- | --- | --- | --- |
| 通讯文本 | 答者间实时短信。 | N || E |
| 通讯 | 回应者之间的实时音频/视频对话。 || N ||

<!-- English original
<a id="ref-ch17_table_04"></a>
-->

<a id="ref-ch17_table_04"></a>

<!-- English original
**Table 17-4. Response CUJs for incident management**

| **CUJ ID** | **Description** | **IRM** | **Docs** | **Fallback** |
| --- | --- | --- | --- | --- |
| imag-declare | Declare an incident and escalate it appropriately. | N |  | E |
| imag-handoff | Transfer roles and context to incoming responders. | N | N | E |
-->

**表 17-4. 事件管理的响应 CUJs**

| **CUJ ID** | **说明** | **IRM** | **文档** | **倒车** |
| --- | --- | --- | --- | --- |
| 离子声明 | 宣布事件，并适当升级。 | N || E |
| 麻木手动 | 向即将到来的应答者转移角色和上下文。 | N | N | E |

<!-- English original
<a id="ref-ch17_table_05"></a>
-->

<a id="ref-ch17_table_05"></a>

<!-- English original
**Table 17-5. Response CUJs for informing stakeholders**

| **CUJ ID** | **Description** | **IRM** | **GCS** | **PSH** |
| --- | --- | --- | --- | --- |
| dash-internal | Broadcast status updates to affected internal teams. | N |  |  |
| dash-external | Update external users about incident status. |  | N | N |
-->

**表 17-5. 通知答复 CUJs 利益相关方**

| **CUJ ID** | **说明** | **IRM** | **GCS** | **PSH** |
| --- | --- | --- | --- | --- |
| 破折叠内部 | 向受影响的内部团队提供广播状态更新。 | N |||
| 外部破损 | 向外部用户更新事件状态。 || N | N |

<!-- English original
How to implement these (and other) CUJs for emergency mode is up to you. For example, you could decide to use telephone calls for high-bandwidth discussions, IRC channel messages to publish current IMAG role assignments, and an external company’s workspace services for keeping notes.
-->

如何执行这些（和其他）CUJs 紧急模式由你决定。例如，你可以决定使用电话进行高频宽讨论，IRC 频道消息发布当前 IMAG 角色任务，以及一个外部公司的工作空间服务来保存笔记。

<!-- English original
The best-case scenario is that your normal tooling continues to support these CUJs. However, you may need to do significant engineering work to ensure resilience when “everything is down.” You’ll need to decide how much to invest in additional robustness for <a id="ref-id2585"></a><a id="ref-id2586"></a><a id="ref-id2587"></a>each response CUJ.
-->

最好的方案是，你的正常工具继续支持这些 CUJs。然而，你可能需要做大量的工程工作，以确保在“一切都在下降”时韧性。你将需要决定投资多少，用于<a id="ref-id2585"></a><a id="ref-id2586"></a><a id="ref-id2587"></a> 每项响应 CUJ 的更多强性。

<!-- English original
<a id="sec-54"></a>
-->

<a id="sec-54"></a>

<!-- English original
### Training and Practicing
-->

### 培训与演练

<!-- English original
People should <a id="ref-res_incrsp_rspcujtrn"></a><a id="ref-incresp_rspcuj_trn"></a><a id="ref-cuj_incres_trn"></a>practice their ability to use response CUJs in emergency mode. While the following considerations apply in any incident mode, emergency and disaster modes leave much less margin for error. Because people rarely encounter emergency mode, their ability to respond might not develop naturally and will degrade over time. Therefore, you should pay attention to how prepared your incident responders are.
-->

人们应该<a id="ref-res_incrsp_rspcujtrn"></a><a id="ref-incresp_rspcuj_trn"></a><a id="ref-cuj_incres_trn"></a>在紧急情况下实践使用响应 CUJs 的能力。虽然下列考虑适用于任何事件模式，但紧急情况和灾害模式留下的误差余地要小得多。由于人们很少遇到紧急情况，他们的应对能力可能不会自然发展，并将随着时间的推移而退化。因此，你应该注意你的事故应对人员是如何准备的。

<!-- English original
Teams should be prepared to respond to incidents outside of normal conditions. Procedures and system behaviors might differ, for example because fallback implementations often limit capabilities to only the most critical ones. When we know that on-callers can access a broken system even if the central login or proxy systems are unavailable, we can expect outages to have shorter mean time to mitigation (MTTM).
-->

各团队应做好准备，应对正常情况下以外的事件。程序和系统行为可能有所不同，例如，背对背的执行往往将能力限制在最关键的能力。当我们知道待命人员即使无法使用中央登录或代理系统也能访问一个中断的系统时，我们可以期望服务中断 得到更短的平时来缓解（MTTM）。

<!-- English original
Additionally, teams should maintain sufficient collective expertise for their systems to compensate for individuals changing projects or teams or going on vacation, office-wide local personnel outages, etc. For example, if only two people have in-depth knowledge of critical technical nuances, what will happen if one goes on vacation and the other gets sick? Considering such possibilities is part of your risk management efforts.
-->

此外，各团队应保持其系统足够的集体专门知识，以补偿个人改变项目或团队或去度假、全办事处的当地人员服务中断等。例如，如果只有两个人对关键技术细微差别有深入的了解，那么如果一个人度假而另一个人生病，会怎样呢？考虑这种可能性是你们风险管理工作的一部分。

<!-- English original
As you prepare your team, it’s important to understand the distinction between training and practicing. For example:

- *Training* gives you an *understanding* of what CUJs are available and how they work.
- *Practicing* gives you *experience* performing CUJs before you need to use them during outages.
- *Not all training involves practicing*—e.g., online courses always offer training but only sometimes offer practicing.
- *Not all practicing requires training*—e.g., a workflow could encapsulate all necessary understanding but still require practicing to rule out person-specific setup risks.
-->

训练与练习的区别很重要。例如：

- *培训* 给您一个*谅解* 哪些 CUJs 是可用的，以及它们是如何工作的。
- *练习* 给您*经历* 表演 CUJs，然后需要使用在服务中断 。
- *并非所有培训都涉及练习*——例如，在线课程总是提供培训，但有时只提供练习。
- *并不是所有练习都需要训练*——例如，一个工作流程可以囊括所有必要的理解，但仍需要练习排除特定人物设置的风险。

<!-- English original
Training and practicing for emergency mode have a higher cost-value ratio (this is natural). Therefore, you should prioritize response CUJs that are the most frequent and deviate the most from their normal mode variants. Here are some ideas for when to pay those costs.
-->

应急模式的培训和实践成本-价值比率较高（这是自然的）。因此，你应该优先处理最频繁的响应 CUJs，并且最偏离其正常模式变体。以下是关于何时支付这些费用的一些想法。

<!-- English original
Training may be needed when:

- New tools are introduced, replacing parts of everyone’s normal response processes.
- Whole new processes are introduced, changing everyone’s starting point.
- There is evidence that responders are insufficiently trained on the existing procedures and tools.
-->

在下列情况下可能需要培训：

- 采用了新的工具，取代了每个人正常反应过程的部分内容。
- 整个新过程被引入，改变了每个人的起点。
- 有证据表明，答复者对现有程序和工具的培训不足。

<!-- English original
Practicing might be prioritized as follows (across all categories of response CUJs):

1. Core actions prerequisite to fix production (“reach,” “comms,” “priv,” “doc,” “imag”)
2. Common actions required to fix production (“dash,” “dbg,” “fix”)
3. Bespoke actions specifically developed to fix only your system
-->

实践的优先顺序如下（在所有类别的响应中 CUJs）：

1. 确定生产（“达到”、“comms”、“priv”、“doc”、“imag”）的核心行动的先决条件
2. 固定生产所需的共同行动（“dash，”dbg，“fix”）
3. 专门用来修复系统的命令

<!-- English original
For example, it should be easy to see that to investigate, debug, and fix a server in production, we first need to reach into production, assess the incident state, communicate among responders, obtain sufficient privileges, and access contextual documentation. Therefore, those core actions should be practiced first, to provide a solid foundation.
-->

例如，在生产过程中，应该很容易看到，要调查、调试和修复服务器，我们首先需要接触到生产中，评估事件状态，在响应者之间进行沟通，获得足够的特权，并访问背景文件。因此，应首先采取这些核心行动，以奠定坚实的基础。

<!-- English original
It can be hard to make practicing sustainable until it can be made cheap and frictionless. It will help if responders who routinely demonstrate their ability to perform certain emergency mode actions aren’t required to train on and practice those actions. Instead, they should focus on response CUJs that are becoming stale or <a id="ref-id2588"></a><a id="ref-id2589"></a><a id="ref-id2590"></a><a id="ref-id2591"></a>have never been touched.
-->

在它变得便宜和无摩擦之前，练习可能很难做到可持续。通常显示有能力执行某些紧急模式行动的响应者若不需要训练并实践这些行动，相反，它们应该侧重于正在变得僵化或<a id="ref-id2588"></a> <a id="ref-id2589"></a> <a id="ref-id2590"></a> <a id="ref-id2591"></a>从未被触动的反应 CUJs。

<!-- English original
<a id="sec-55"></a>
-->

<a id="sec-55"></a>

<!-- English original
## Outlook
-->

## 展望

<!-- English original
We’ve covered a lot of ground in this chapter. Before we wrap up, we want to provide you with a few helpful pointers.
-->

也曾提到许多问题，在结束之前，我们想给你一些有用的指针。

<!-- English original
<a id="sec-56"></a>
-->

<a id="sec-56"></a>

<!-- English original
### Drivers and Costs
-->

### 驱动因素与成本

<!-- English original
Delivering resilient <a id="ref-id2592"></a>systems can be an expensive undertaking, and the act of negating future threats to these systems may make resilience improvements difficult to demonstrate (you’re [proving a negative](https://oreil.ly/QudSV)). However, don’t let this dissuade you from action.
-->

提供具有弹性的<a id="ref-id2592"></a>系统可能是一项昂贵的工作，而否认未来对这些系统的威胁的行为可能使韧性改进难以证明（你[证明为负数](https://oreil.ly/QudSV)。也不要让这让大家停止行动。

<!-- English original
In [“Higher and Lower Probability”](#ref-ch17_higher_and_lower_probability), we discussed prioritizing higher-probability and lower-probability failures. Focusing on higher-probability failures first generates improvements that are easier to demonstrate (e.g., by reducing or eliminating the impact of those failures), which can increase your organization’s willingness to invest in addressing lower-probability but still impactful threats. As a general guide:

- First, address the failures you’ve been encountering frequently and for which you can estimate the associated costs.
- Then, identify the lower-probability scenarios that you absolutely cannot afford to experience, and make plans that can “move the needle.”
-->

[“较高和较低的可能性”](#ref-ch17_higher_and_lower_probability)，我们讨论了优先处理高概率和低概率故障。注重高概率失败首先会产生易于证明的改进（例如，通过减少或消除这些失败的影响），这可以提高贵组织在解决低概率但仍然有影响的威胁方面进行投资的意愿。作为一般指南：

- 解决你经常遇到的失败，
- 然后，找出你绝对无法承受的低概率情景，并做出可以“移动针头”的计划。

<!-- English original
Don’t be surprised if resilience initiatives compete for prioritization with your organization’s other priorities, including business growth, user satisfaction, and security improvements.
-->

韧性计划是否与您的组织其他优先事项（包括业务增长、用户满意度及安全改善）争夺优先级，

<!-- English original
If your organization is subject to industry regulations, you may find that business continuity and resilience requirements oblige you to demonstrate resilience. These regulatory requirements need to be translated into concrete expectations for resilience. Once you’ve clarified those expectations, the ideas in this and other chapters can help you identify appropriate approaches.
-->

如果贵组织受行业条例约束，你可能会发现业务连续性和韧性要求要求你必须证明韧性。这些监管要求需要转化为对韧性的具体期望。也帮助你找出合适的方法。

<!-- English original
<a id="sec-57"></a>
-->

<a id="sec-57"></a>

<!-- English original
### Taking a Snapshot
-->

### 创建快照

<!-- English original
To make resilience <a id="ref-id2593"></a>practical, start by taking a snapshot of the resilience you already have and then defining your resilience strategy going forward.
-->

要使韧性<a id="ref-id2593"></a>实用，首先要先对您已经掌握的韧性进行一幕的快照，然后确定您的韧性战略前进。

<!-- English original
Ask yourself these questions:

1. How does the understanding of resilience differ across people on my teams? Are we all aligned on resilience well enough to make consistent choices effectively?
2. In what ways does our system’s current resilience posture match or mismatch user expectations about failures?
3. What is our strategy for selecting which resilience improvements to prioritize?
-->

问自己这些问题：

1. 我队中的人对韧性的理解如何不同？。我们是否都同意韧性，以便有效地作出一致的选择？
2. 我们系统目前的韧性姿态如何与用户对失败的期望相匹配或不匹配？
3. 我们选择哪些韧性改进以优先排序的战略是什么？

<!-- English original
Check that your resilience strategy covers the following areas:

1. Mission-critical goals the system must support
2. Failure scenarios most likely to disrupt those mission-critical goals
3. Technical solutions for handling failures at acceptable costs
4. Validation plans for the durability of failure-handling solutions
-->

请检查你的韧性策略是否覆盖以下方面：

1. 系统必须支持的特派团关键目标
2. 出现最可能破坏这些关键任务目标的失败情况
3. 以可接受的成本处理故障的技术解决办法
4. 故障处理解决方案持久性审定计划。

<!-- English original
Once your engineers and leadership are equipped with these details, you can start to iterate through practical improvements.
-->

一旦你的工程师和领导者配备了这些细节，你可以开始通过实际的改进来进行运动。

<!-- English original
<a id="sec-58"></a>
-->

<a id="sec-58"></a>

<!-- English original
### Making It Practical
-->

### 付诸实践

<!-- English original
You’ll need a systematic <a id="ref-id2594"></a> approach to exploring the expected behaviors of your organization’s systems and users, then deciding whether to adjust those expectations or the behaviors themselves:

1. Define a rubric for what could go awry, so that expected behaviors can be evaluated and prioritized according to the dimensions in this rubric. For example:

   - Global versus localized impact of failure
   - Fail-open or fail-closed reaction to failure
2. Start with areas where you have the least justification for not having expected behaviors that could prevent users from being impacted.
3. Check for dependencies that cannot be removed by system designers; the impact of failures in those dependencies cannot be ignored.
4. Check for alignment with business advantage, for the business or competitive edge, or existential protection.
5. Check for differences in improvement strategies between greenfield and brownfield systems, as the approaches might differ.
-->

需要系统化的<a id="ref-id2594"></a>方法来探索你组织的系统和用户的预期行为，然后决定是否调整这些期望或行为本身：

1. 定义一个标题，用于哪些可能发生错误，这样可以按照这个标题中的尺寸来评价和排列预期的行为。例如：

   - 失败的全球影响与局部影响
   - 失败的打开或关闭反应
2. 开始于您对不预期行为有最小理由，可能防止用户受到影响的地区。
3. 检查系统设计者无法删除的依赖性；这些依赖性中失败的影响不能忽略。
4. 检查与商业优势的一致，检查商业或竞争优势，或是否存在保护。
5. 检查绿地和棕地系统在改进战略上的差异，因为方法可能有所不同。

<!-- English original
After you stack-rank the findings, don’t ignore any dimension entirely. Even for categories where you assess the ROI of resilience improvements as lower, make sure to confirm that through a small sample of engagements with systems in those categories.
-->

将发现排在后面，即使对于您评估韧性改进程度较低 ROI 的类别，也要通过与这些类别中系统进行少量接触，确认这一点。

<!-- English original
<a id="sec-59"></a>
-->

<a id="sec-59"></a>

<!-- English original
### Failures Without People
-->

### 无人参与的故障

<!-- English original
One ambitious goal <a id="ref-id2595"></a><a id="ref-id2596"></a> for the future of resilience is removing engineers from the loop of handling routine failures in live systems. This has several valuable effects:

- For outages, it typically speeds up mitigation by enabling faster execution, fewer mistakes, and more predictable outcomes.
- For engineers, it typically reduces toil represented by failure scenarios that are simple enough and consistent enough to be safely automated.
- For reliability and resilience, it keeps investments aligned toward innovation.
-->

韧性的未来有一个宏伟的目标<a id="ref-id2595"></a> <a id="ref-id2596"></a>，就是把工程师从处理活系统例行故障的循环中移除。这产生了若干宝贵影响：

- 服务中断，一般通过使执行更快，错少，结果更可预测，从而加速缓解。
- 对于工程师来说，它通常会减少琐务，其表现是故障情景足够简单，一致，足以安全自动化。
- 为了可靠性和韧性，它使投资与创新保持一致。

<!-- English original
With advancements in AI, agents can start to apply safe mitigations, and perhaps mature to assist with more complex outages. This would free up engineers to focus their time and attention on the most critical and creative work: handling new design challenges, novel outages, and failure combinations we haven’t seen before, allowing our engineering expertise to continue to evolve and enabling us to further develop, enhance, and mature AI.
-->

随着 AI 的进步，剂可以开始应用安全缓解，也许成熟来协助更复杂的服务中断。这使得工程师们可以腾出时间和注意力，专注于最关键和最有创意的工作：处理新的设计挑战，新颖服务中断，以及我们以前从未见过的失败组合，让我们的工程专业知识继续发展，使我们能够进一步发展、增强和成熟 AI。

<!-- English original
<a id="sec-60"></a>
-->

<a id="sec-60"></a>

<!-- English original
## Conclusion
-->

## 小结

<!-- English original
Remember that user expectations of reliability and resilience are ultimately what matter. If your system does not demonstrate viability after failures, users might work around its limitations…or switch to a more competitive alternative.
-->

记住用户对可靠性的期望和韧性 最终是最重要的。如果系统在失败后无法显示可行性，用户可能会绕着它的局限性工作... 或者转换到更具竞争力的选项。

<!-- English original
Every resilience improvement has costs but only *potential* future benefits. Your challenge is to prioritize the most valuable resilience efforts and determine when progress is sufficient to stop investing in one area and move on to the next. Keep in mind that:

- Every change you implement to help systems stay reliable beyond their current operating parameters can be a small but durable structural improvement.
- As new resilience behaviors get integrated into systems, those systems become more reliable. You can then identify the next resilience risks worth mitigating permanently, and the cycle continues.
-->

韧性 每一改进都有成本，但只有*潜力* 未来的好处。你的挑战在于确定最有价值的韧性努力的优先次序，并确定何时进展足以停止在一个领域投资，并走向下一个领域。铭记：

- 你为了帮助系统保持可靠而实施的每一个改变都可能是一个小但持久的结构改进。
- 随着新的韧性行为被集成到系统中，这些系统变得更加可靠。然后可以识别下一个韧性值得永久减轻的风险，循环继续。

<!-- English original
Every resilience improvement counts; small steps add up. That’s how investing in resilience advances your organization’s reliability frontier.
-->

每韧性个改进都算数；小步加起来。投资的韧性 如此提升了你们组织的可靠性。

<!-- English original
## Notes
-->

## 注释

<!-- English original
<a id="ref-id2432"></a>
<sup>[1](#ref-id2432-marker)</sup> In terms of what users can assume will be handled versus what they are expected to act on in possible system failures.
-->

<a id="ref-id2432"></a>
<sup>[1](#ref-id2432-marker)</sup> 关于用户可以假定会处理什么，相对于在可能发生的系统故障中预期会采取的行动。

<!-- English original
<a id="ref-id2453"></a>
<sup>[2](#ref-id2453-marker)</sup> A [risk register](https://oreil.ly/amAbe) is a document recording the probability, potential impact, risk owner, and mitigation strategies for each tracked risk.
-->

<a id="ref-id2453"></a>
<sup>[2](#ref-id2453-marker)</sup> A[风险登记册](https://oreil.ly/amAbe)是记录每个跟踪风险的概率，潜在影响，风险所有人，以及缓解策略的文件。

<!-- English original
<a id="ref-id2511"></a>
<sup>[3](#ref-id2511-marker)</sup> Anti-affinity is the strategy of keeping components separated to maximize fault tolerance and limit blast radius (e.g., not putting two database replicas in the same rack, or even the same datacenter).
-->

<a id="ref-id2511"></a>
<sup>[3](#ref-id2511-marker)</sup> 反潜是将组件分离以达到最大容断层和限制影响范围（例如不将两个数据库复制件放在同一架，甚至同一个数据中心）的策略。

<!-- English original
---

[← Previous](17-00-Part-V-Resilient-Products-and-Emergent-Reliability.md) · [Contents](00-00-Contents.md) · [Next →](18-Platform-Engineering-in-SRE.md)
-->
