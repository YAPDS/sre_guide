{
  "title": "第 12 章　运用 STPA 和 CAST 开展 SRE 安全工程",
  "heading": "第 12 章　运用 STPA 和 CAST 开展 SRE 安全工程",
  "weight": 22,
  "translationKey": "sre-2e/12-safety-engineering-for-sre-with-stpa-and-cast",
  "original": false,
  "math": false,
  "previous": "11-learning-from-incidents",
  "following": "13-00-part-iv-infrastructure-design"
}

> **机器翻译**：本页为机器翻译初稿，部分内容已校订。 [参与人工审校](https://github.com/YAPDS/sre_guide/issues/22)

<!-- English original
# Chapter 12. Safety Engineering for SRE with STPA and CAST
-->


<!-- English original
<a id="ref-ch12"></a>
-->

<a id="ref-ch12"></a>

<!-- English original
*By Garrett Holthaus, Ruben Barroso, and Tim Falzone<br> with Theo Klein*
-->

*作者：Garrett Holthaus、Ruben Barroso、Tim Falzone<br>协作者：Theo Klein*

<!-- English original
Traditional incident response focuses on fixing what broke. But what happens when a major outage occurs without a single component failing? This chapter explores how [Google is adopting systems thinking and safety engineering](https://sre.google/resources/practices-and-processes/stpa) to provide a proactive approach to reliability, helping to anticipate and prevent incidents before they occur.
-->

传统事件响应专注于修复什么破碎。但当一个主 服务中断 发生时，一个组件没有失败，会发生什么？本章探索了如何[Google 正在采用系统思维和安全工程](https://sre.google/resources/practices-and-processes/stpa)提供一种主动的可靠性方法，帮助预测和预防事件发生之前。

<!-- English original
On one eventful day in 2019, if you went to Google Maps to search for places in Japan, you likely<a id="ref-pstmrt-shrtc"></a> couldn’t find them. As with other outages, SRE was paged and collaborated with product developers to mitigate the incident. We wrote a postmortem once the issue was resolved and Maps in Japan was back to normal. As postmortems go, this was a very good one. It was thoroughly researched and provided a clear and complete explanation of the underlying problems and the sequence of events that led up to the incident. The postmortem included some discussion of how human decision-making contributed to the incident, without blaming anyone. It identified and prioritized action items, and multiple engineering teams—including SRE—started projects to prevent this kind of problem from occurring again.
-->

2019 年的一天，如果你去 Google 地图搜索日本的某个地方，你可能<a id="ref-pstmrt-shrtc"></a>找不到它们。与其他服务中断一样，SRE 被呼上，并与产品开发商合作缓解事件。问题解决后，日本地图局写了一篇事后复盘，这篇报道已经恢复正常。事后复盘 说到这里，这是个非常好的作品。调查经过彻底研究，对导致该事件的根本问题和事件的先后顺序作了明确而完整的解释。事后复盘 包括了对人类决策如何促成事件的一些讨论，没有责备任何人。它确定行动项目并排定其优先次序，多个工程团队——包括 SRE——开始项目，以防止此类问题再次发生。

<!-- English original
While we’re never happy when something like this happens, so far this sounds like a successful incident response and learning outcome for the organization. Still, a few people had lingering doubts. Despite the thorough postmortem, the SRE lead and the product development director responsible for the system didn’t feel the problems were well enough understood to prevent the same thing happening again. There was something intractable about the extremely complex decision making that led to the Google Maps incident, and they wanted to take a closer look. A particular concern was the way in which the incident occurred without any of the software breaking. There were no failures or errors anywhere in the system leading up to the incident. Beyond some process changes and a general push to develop better mitigations, the postmortem didn’t have much<a id="ref-id1939"></a> to recommend.
-->

似乎这听起来像是事件响应的成功结果，然而，有些人仍然存有疑虑。尽管事后复盘经过了彻底的检查，SRE 的领头人和负责系统的产品开发总监觉得问题不够清楚，导致 Google 地图事件的决策极其复杂，对此有些棘手，他们想仔细研究。特别令人关切的是，该事件的发生方式没有出现任何软件故障。系统没有导致事故的任何地方出现故障或错误。除了一些过程变化和普遍推动发展更好的缓解措施外，事后复盘人没有太多建议<a id="ref-id1939"></a>。

<!-- English original
This incident exposed the limits of traditional, reactive approaches such as postmortems, production readiness reviews, and unit and integration testing. These approaches are necessary, but they’re insufficient to anticipate complex software incidents. It would be easy to simply blame the humans involved for making mistakes, but we know that response is both weak and harmful. The limits <a id="ref-id1940"></a><a id="ref-id1941"></a>of reactive approaches have much to do with *accident causality models*, or *causality models* for short. A causality model is a set of beliefs about why accidents occur. As we’ll see later in this chapter, we used a new causality model to gain significant insights about the Google Maps incident in Japan, which led to important improvements in the system.
-->

这一事件暴露了传统，被动方法的局限性，如事后复盘，生产就绪评审，以及单位和整合测试。但这些方法是必要的，但不足以预测复杂的软件事件。简单地指责有关人类犯了错误是很容易的，但我们知道，反应既软弱又有害。反应方法的限制<a id="ref-id1940"></a><a id="ref-id1941"></a>与*事故因果关系模型*，或*因果关系模型*的短篇关系很大。因果关系模型是一套关于事故发生原因的信念。正如我们在本章晚些时候所看到的，我们用一种新的因果关系模型来获得对日本 Google 地图事件的重要见解，

<!-- English original
It’s helpful to note that in other industries, the term *accident* means “event resulting in a loss” and *incident* means “undesired state but no loss.” By contrast, the software industry frequently uses incident for the former and near miss for the latter. In this chapter, we use the software industry’s definition of incident.
-->

值得注意的是，在其他行业中，*事故*一词的意思是“导致损失的事件 ” ，*事件* 的意思是“不受欢迎但无损失 ”。相反，软件行业经常使用前者的事件，后者则几乎失之门。在本章中，我们使用软件行业对事件的定义。

<!-- English original
<a id="sec-1"></a>
-->

<a id="sec-1"></a>

<!-- English original
## Limits of Traditional Causality Models
-->

## 传统因果模型的局限

<!-- English original
The causality model that <a id="ref-causmod_lce"></a><a id="ref-lcecausmod"></a>predominates in the software industry is the *linear chain of events*, a model that was first defined almost a hundred years ago. In this model, the cause of incidents is a sequence of component failures (events), with each event resulting in a subsequent event. In [Figure 12-1](#ref-ch12_fig01), a hypothetical production service incident is divided into a sequence of events meant to explain why the incident happened. [Figure 12-1](#ref-ch12_fig01) also shows measures for preventing each failure event, a strategy commonly known<a id="ref-id1942"></a> as *defense in depth*.
-->

<a id="ref-causmod_lce"></a> <a id="ref-lcecausmod"></a> 在软件行业占主导地位的因果关系模型是*线性事件链*，这个模型在近百年前就首次被定义了。在这个模型中，事件的原因是一系列组件故障（events），每起事件都导致随后的事件。[图 12-1](#ref-ch12_fig01)，一个假设的生产服务事件被分为一系列事件，旨在解释事件发生的原因。[图 12-1](#ref-ch12_fig01) 也显示了预防每一次故障事件的措施，这种策略通常被称为<a id="ref-id1942"></a> ，称为*深度防御 ：*。

<!-- English original
<a id="ref-ch12_fig01"></a>
![Diagram showing a linear sequence of events in a hypothetical production service incident, illustrating each event with corresponding preventive measures.](assets/sre2_1201.png)
-->

<a id="ref-ch12_fig01"></a>
![图表显示在假想生产服务事件中事件的线性序列，用相应的预防措施来说明每个事件。](assets/sre2_1201.png)

<!-- English original
**Figure 12-1. A sequence of events in a hypothetical production service incident, along with their preventive measures (defense in depth)**
-->

**图 12-1 假设生产服务事故的系列事件及其预防措施（深入防卫）**

<!-- English original
The first event in the causal chain is typically designated the *root cause*. Thus, the root cause of this production service incident is the introduction of a bug in the code. As we’ll show later, this assignment of root cause is somewhat arbitrary, and it’s almost always possible to continue the causal chain farther back in time—although sometimes this leads to causes that can’t easily be classified as events. The focus of postmortems based on a chain of events causality model is on identifying which components behaved “incorrectly.” It follows that preventing future recurrences of the incident requires implementing measures that “break” this causal chain.

> **Root Causes or Contributing Factors?**
>
> *Root cause* is a widely <a id="ref-rcanasis"></a>used term for describing the factors that ultimately caused an outage. However, [parts of the SRE community prefer other terms](https://oreil.ly/joB0O), like *contributing factors* or *precipitating factors*, because they feel that the term root cause is misleading, especially when used in its singular form.
>
> In complex distributed sociotechnical systems, there is rarely a single root cause for any given problem. Many factors contribute to adverse outcomes. You typically need to find and address all of them to prevent recurrence of the problem. If you stop root causing when you have found the first relevant incident trigger, you will miss other contributing factors. Even worse, in some organizational cultures, the alleged single root cause is found quickly: human error.<sup><a id="ref-id1944-marker"></a>[1](#ref-id1944)</sup> As SREs, we know that blaming individuals is not going to solve the problem.
>
> After lengthy discussion, we decided to use the term *root cause* and the verb *root causing* in this chapter, despite the outlined issues, to reduce the overhead of introducing new terminology. We don’t believe that renaming will solve the actual organizational culture problem. We stress that there are almost always multiple contributing factors to an incident, just as a weed often has a complex root system. However, as we’ll show in this chapter, we can gain even deeper insights into system design flaws by adopting a new set of beliefs about why incidents occur.
-->

因果链中的第一个事件一般被指定为*根本原因*。因此，这一生产服务事件的根本原因就是在代码中引入一个 bug。稍后我们就会看到，根本原因也几乎总是有可能将因果链更往前延续下去，事后复盘基于一系列事件因果关系模型的焦点在于确定哪些部分的行为“不当 ”。因此，防止事件今后再次发生需要执行“打破”这一因果关系链的措施。

> **根本原因 还是促成因素？**
>
> *根本原因*是一个被广泛使用的<a id="ref-rcanasis"></a>术语，用来描述最终导致服务中断的因素。然而，[SRE 社区更喜欢其他术语](https://oreil.ly/joB0O)，如*促成因素*或*突发因素*，因为他们觉得根本原因一词具有误导性，特别是在其单数形式使用时。
>
> 在复杂分布式社会技术系统中，对于任何特定的问题，很少有单 根本原因。许多因素造成了不利结果。你通常需要找到并解决所有问题，以防止问题再次发生。如果你发现第一个相关事件触发器时停止了根引发，你就会错过其他促成因素。更糟糕的是，在一些组织文化中，被指称的单曲根本原因被迅速发现：人为错误。<sup><a id="ref-id1944-marker"></a>[1](#ref-id1944)</sup> 作为 SRE，我们知道指责个人不会解决问题。
>
> 经过长时间的讨论，我们决定在本章中使用*根本原因*一词和动词*根导致*，尽管有概述的问题，以减少引入新术语的间接费用。我们不相信改名会解决实际的组织文化问题。我们强调，几乎总是有多种因素造成事故，就像杂草往往有复杂的根系一样。透过对事件原因的一套新信念，我们就能更深入地了解系统设计上的缺陷。

<!-- English original
When the assigned root cause for a chain of events involves a human’s actions (or lack of action), root cause analysis can be tricky. Even in a blameless culture, avoiding individual blame should not hinder us from understanding the reasons for individual actions. Our learning is not complete if we stop at “change containing a bug is submitted.” The effectiveness of our corrective actions is the true measure of our learning. Therefore, we should ask a more precise question: will a simple measure, like ensuring a test catches a specific bug, prevent similar future incidents?
-->

当被指派的根本原因 连锁事件涉及人类的行为（或缺乏行动）时，根因分析可能很棘手。即使在一种无责的文化中，避免个人的指责也不应该妨碍我们理解个人行动的原因。如果我们停止“提出含有错误的改变 ” ，我们的学习是不完整的。我们纠正行动的有效性是我们学习的真正衡量标准。因此，我们应该提出一个更精确的问题：一个简单的措施，如确保测试捕获到特定的虫子，是否能够防止今后发生类似的事件？

<!-- English original
The primary limitation of the chain of events model is its flawed assumption that a sequential order of events implies a causal relationship. In complex systems, eliminating a preceding event is not sufficient to prevent the subsequent event, as there may be other ways in which that event can happen. Additionally, while a timeline describes what happened, it fails to explain the *causal factors* behind the events. Causality in complex incidents is more nuanced than simply identifying which event came before another.
-->

事件链模型的主要局限性在于其错误的假设，即事件顺序意味着因果关系。在复杂的系统中，消除前一种事件不足以防止随后的事件，因为可能还有其他方法可以发生该事件。也未能解释事件背后的*因果关系*。复杂事件的原因比简单地确定哪个事件发生在另一个事件之前要细微。

<!-- English original
For example: why did the engineer submit code that contained a bug? It could be due to a combination of factors, such as:

- The engineer’s coding skills
- The engineer’s mental model (i.e., their perception of how the system works, including the release and rollout process)
- The software development practices used in the company (e.g., testing, code reviews)
- The software development tools used in the company
- The complexity of the code
- Environmental pressures, such as launch deadlines or workplace stress
-->

例如：工程师为什么提交包含错误的代码？这可能是由以下因素共同造成的：

- 工程师的编码技能
- 工程师的心理模型（即他们对系统如何运作的看法，包括发布和推出过程）
- 公司采用的软件开发做法（如测试，代码审查）
- 公司使用的软件开发工具
- 代码的复杂性
- 环境压力，如发布期限或工作场所压力

<!-- English original
Analyses based on chain of events causality rarely ask these questions, because their primary purpose is simply to identify the root cause or causes. This reflects the human impulse to find simple explanations for <a id="ref-id1945"></a>complex incidents, sometimes referred to as *root cause seduction*.<sup><a id="ref-id1946-marker"></a>[2](#ref-id1946)</sup> The flaw <a id="ref-id1947"></a><a id="ref-id1948"></a>in this way of thinking is that causal factors often cannot be arranged into a linear chain.
-->

基于事件连锁因果关系的分析很少问这些问题，因为其主要目的只是识别根本原因或原因。这反映了人类为<a id="ref-id1945"></a>复杂事件寻找简单解释的冲动，有时被称为*根本原因 诱骗*. <sup><a id="ref-id1946-marker"></a>[2](#ref-id1946)</sup> 这种思维方式的缺陷<a id="ref-id1947"></a><a id="ref-id1948"></a>是，因果因素往往不能排列成线性链。

<!-- English original
We will now explore an alternative model for understanding why accidents or incidents occur.
-->

我们现在将探讨一种替代模式，以了解事故或事件为何发生。

<!-- English original
<a id="sec-2"></a>
-->

<a id="sec-2"></a>

<!-- English original
## STAMP: A Modern Causality Model for Complex Systems
-->

## STAMP：适用于复杂系统的现代因果模型

<!-- English original
As we’ve established, the chain of events causality model is insufficient to analyze today’s highly complex systems—particularly software, which can consist of billions of lines of code. We need a modern causality model—and we have an effective one based on systems theory.
-->

事件因果模型不足以分析当今高度复杂的系统，特别是软件，我们需要一个现代的因果关系模型——我们有一个基于系统理论的有效模型。

<!-- English original
The field of <a id="ref-id1949"></a>systems theory gained traction starting in the 1950s, when people realized that it was impossible to fully analyze the properties of increasingly complex systems by breaking them down into component parts. System properties that emerge from the interaction of many components, such as services, products, infrastructure, and the humans who interact with them in a software company, are often referred <a id="ref-id1950"></a>to as *emergent properties*. These properties can only be understood by analyzing the system as a whole, not the individual components. Importantly, *safety is an emergent property*. For example, given the specification for an API, it’s impossible to tell whether it is safe without understanding the system around the API and how the API will be used in that system. In other words, to truly anticipate the incidents that might occur with the API, you need to look at it in the context of the whole system.
-->

<a id="ref-id1949"></a>系统理论领域从 1950 年代开始获得牵引力，当时人们意识到不可能通过将系统细分为组件来充分分析日益复杂的系统的性质。系统属性从许多组件的相互作用中产生，例如服务，产品，基础设施，以及软件公司中与它们互动的人，经常被提及。<a id="ref-id1950"></a>改为：*出现属性*。这些属性只能通过分析整个系统而不是单个组件来理解。重要，*安全是一股新兴财产*。例如，鉴于 API 的规格，如果不了解 API 周围的系统以及 API 如何在该系统中使用，就无法确定它是否安全。换句话说，为了真正预见到与 API 人可能发生的事件，你需要从整个系统的角度来看待它。

<!-- English original
[*System-Theoretic Accident Model and Processes* (STAMP)](https://oreil.ly/QkYqB), is a <a id="ref-stampcausmod"></a><a id="ref-scausmod"></a><a id="ref-causmods_stmp"></a>modern causality model that attributes incidents not to a chain of events but to a system design that doesn’t safely constrain its components’ behaviors. In STAMP, an event results from multiple causal factors influencing a component’s behavior. A *causal factor* is an <a id="ref-cslfact"></a>element within the system’s design that can lead to unsafe behavior—either by humans or by automation—and possibly to an incident. STAMP fundamentally rejects the notion of a single root cause. Instead, it recognizes that incidents are rarely caused by a single human mistake or a single component failure. More often, they are caused by system design flaws that allow unsafe behaviors to emerge. Human and software errors are therefore symptoms, not causes, and preventing these requires a focus on the larger system in which people and software operate.
-->

[*系统理论事故模型与过程* (STAMP)](https://oreil.ly/QkYqB)，是一个<a id="ref-stampcausmod"></a><a id="ref-scausmod"></a><a id="ref-causmods_stmp"></a>现代因果关系模型，它将事件不归结于一连串事件，而归结于一个不能安全约束其组件行为的系统设计。STAMP，一个事件是由影响一个组件行为的多种因果因素造成的。A*因果关系*是系统设计中的一种<a id="ref-cslfact"></a>元素，它可以导致不安全的行为——无论是人类还是自动化——并可能引发事件。STAMP 从根本上否定了单项的概念根本原因。相反，它承认，事件很少是由人类的单一错误或单一组件故障造成的。更常见的是，它们是由系统设计缺陷造成的，这些缺陷使得不安全的行为得以出现。因此，人类和软件错误是症状，而不是原因，要防止这些错误，就必须注重人和软件运行的较大系统。

<!-- English original
[Figure 12-2](#ref-ch12_fig02) illustrates this with the hypothetical production service incident we introduced previously.
-->

[图 12-2](#ref-ch12_fig02) 用我们之前介绍的假设生产服务事件来说明这一点。

<!-- English original
<a id="ref-ch12_fig02"></a>
![Diagram illustrating a hypothetical production service incident, showing the influence of various causal factors on component behaviors in STAMP, relevant to understanding event sequences without assuming causality.](assets/sre2_1202.png)
-->

<a id="ref-ch12_fig02"></a>
![图表说明假想生产服务事件，显示各种因子对 STAMP 中组件行为的影响，与理解事件序列相关，而不假定因果关系。](assets/sre2_1202.png)

<!-- English original
**Figure 12-2. Using STAMP to identify causal factors affecting component behaviors that lead to adverse events**
-->

**图 12-2. 使用 STAMP 识别影响导致不利事件的成分行为的各种因果因素。**

<!-- English original
Any event can be assigned a timestamp, allowing for chronological ordering. However, it’s important to note that this ordering does not imply a causal relationship between events, unlike a linear chain of events.
-->

任何事件都可以被分配时间戳，允许按时间顺序排列。与线性事件链不同，命令并不意味事件之间的因果关系。

<!-- English original
What are some possible causal factors that could lead to rolling out a buggy release in the hypothetical production service incident? Under the STAMP model, the engineers’ decision was not a causal factor. Rather, the system design enabled causal factors to influence their decision. Examples of causal factors might include:

- Missing tests prevented the engineers from discovering the bug.
- The bug went unnoticed because the reviewers couldn’t effectively assess the service’s behavioral changes due to the complexity of the codebase.
- Global rollouts prevented the engineers from learning about the bug’s effects until it was too late.
- Management pushed for an aggressive launch schedule for a new feature.
-->

有哪些可能的原因会导致在假想的生产服务事件中推出窃听器？在 STAMP 模型下，工程师的决定不是一个因果因素。相反，系统设计使得因果因素能够影响其决定。因果关系的例子可包括：

- 缺失的测试使得工程师无法发现虫子。
- 也因为审核人员无法有效评估服务因密码库复杂而导致的行为变化，
- 全球推广使得工程师无法了解虫子的影响，
- 管理层推动推出一个具有积极性的新功能。

<!-- English original
These causal factors explain why the decision<a id="ref-id1951"></a><a id="ref-id1952"></a><a id="ref-id1953"></a><a id="ref-id1954"></a> to proceed with the rollout, while in hindsight unsafe, appeared reasonable to the engineers at the time.
-->

这些因果因素解释了为什么当时工程师们认为决定<a id="ref-id1951"></a><a id="ref-id1952"></a><a id="ref-id1953"></a><a id="ref-id1954"></a>展开时虽然后看不安全，但似乎是合理的。

<!-- English original
<a id="sec-3"></a>
-->

<a id="sec-3"></a>

<!-- English original
## STPA and CAST: Analysis Methods Based on STAMP
-->

## STPA 和 CAST：基于 STAMP 的分析方法

<!-- English original
Now that we have a causality model that’s better suited for today’s complex software-based systems, we need methods for analyzing system safety based on this model. There are two approaches to<a id="ref-hazanalys"></a><a id="ref-accidanals"></a><a id="ref-causmod_analysmeth"></a> take here. *Hazard analysis* is forward-looking, focusing on trying to figure out all the ways an accident or incident can happen for a given system design. *Accident analysis* is backward-looking, aiming to figure out why an accident or incident occurred.
-->

现在我们有了更适合当今复杂的软件系统的因果关系模型，我们需要基于这个模型分析系统安全性的方法。<a id="ref-hazanalys"></a> <a id="ref-accidanals"></a> <a id="ref-causmod_analysmeth"></a> 取此有两种方法。*危害分析*是前瞻性的，专注于试图找出某一系统设计中发生事故或事件的所有方式。*事故分析*是后视，旨在找出事故或事件发生的原因。

<!-- English original
<a id="sec-4"></a>
-->

<a id="sec-4"></a>

<!-- English original
### STPA: Forward-Looking Hazard Analysis
-->

### STPA：面向未来的危险分析

<!-- English original
The forward-looking method <a id="ref-stpahaz"></a>based on STAMP is System-Theoretic Process Analysis (STPA). STPA is a top-down hazard analysis method that identifies systemic flaws, not just component failures. As defined by STAMP, the core idea is that accidents happen due to inadequate control over the way interactions occur in a complex system. Consider the hypothetical production service incident: there were many interactions between humans and software, and then internally between large software systems, that enabled the incident to occur. At each of those interaction points, the system design could have applied a constraint that prevented further damage. The key idea in STPA is that you can carefully study those interactions to identify and apply the proper constraints before anything bad happens.
-->

基于 STAMP 的前瞻性方法<a id="ref-stpahaz"></a>是系统理论过程分析（STPA）。STPA 是一种自上而下的危险分析方法，它能识别系统性缺陷，而不仅仅是组件故障。STAMP 定义，核心思想是，由于在一个复杂的系统中对相互作用方式的控制不足，事故发生。想想假设的生产服务事件：人类和软件之间有许多相互作用，然后是大型软件系统内部相互作用，使得事件得以发生。在每一个互动点，系统设计本来可以施加一种制约，防止进一步损害。STPA 中的关键想法是，你可以仔细研究这些相互作用，在任何不良事件发生之前，识别和应用适当的制约。

<!-- English original
As a proactive method for assessing system safety, STPA is unique in that you can run it when all you have is a design on paper. A robust system design prevents an unacceptable outcome even if the engineers try to submit code containing a bug.
-->

作为评估系统安全性的一种主动方法，STPA 是独一无二的，因为当你拥有的只是纸面上的设计时，你可以运行它。强力系统设计可以防止不可接受的结果，即使工程师试图提交包含错误的代码。

<!-- English original
<a id="sec-5"></a>
-->

<a id="sec-5"></a>

<!-- English original
### CAST: Backward-Looking Accident Analysis
-->

### CAST：回溯事故分析

<!-- English original
The backward-looking method based on STAMP is Causal Analysis based on Systems Theory (CAST). CAST <a id="ref-id1956"></a>refocuses the goal of accident analysis (or postmortems) from a search for failures to identifying why the system as a whole didn’t prevent the incident from occurring. CAST differs from other postmortem methods in three important ways:

- It aims to understand why system design enabled unsafe behavior, seeing causality as a complex process arising from interactions among components, not a linear chain.
- It explains incidents by focusing on why decisions made sense at the time, rather than blaming individuals. CAST aligns with a blameless postmortem culture.
- It focuses on system design, viewing human error as a symptom of flawed design, not the root cause of an incident.
-->

基于 STAMP 的后视法是基于系统理论的因果分析 （CAST）。CAST <a id="ref-id1956"></a> 将事故分析（或事后复盘）的目标从寻找失败重新定位到识别整个系统为何未能阻止事故发生。CAST 与其他事后复盘方法在三个重要方面有所不同：

- 其目的是理解系统设计为何能促成不安全的行为，将因果关系视为由各组成部分之间相互作用产生的复杂过程，而不是线性链条。
- 它通过集中说明当时的决定为何合理而不是责备个人来解释事件。CAST 与无咎文化相配 事后复盘。
- 它专注于系统设计，将人的错误视为设计缺陷的症状，而不是事件根本原因。

<!-- English original
CAST enables a deep understanding of causal factors, which allows us to redesign systems to change or eliminate the behavior that led to the incident.
-->

CAST 能够深刻理解因果关系，这使我们能够重新设计系统，改变或消除导致事件的行为。

<!-- English original
[Table 12-1](#ref-ch12_table_01) summarizes the differences between the STPA and CAST methods. The following sections dive deeper into each one <a id="ref-id1957"></a><a id="ref-id1958"></a><a id="ref-id1959"></a>and walk through examples of their use.
-->

[表 12-1](#ref-ch12_table_01)总结了 STPA 和 CAST 方法之间的差异。以下各节更深入地潜入每个节<a id="ref-id1957"></a><a id="ref-id1958"></a><a id="ref-id1959"></a>，并走过其使用的例子。

<!-- English original
<a id="ref-ch12_table_01"></a>
-->

<a id="ref-ch12_table_01"></a>

<!-- English original
**Table 12-1. Comparison between STPA and CAST**

|  | **STPA** | **CAST** |
| --- | --- | --- |
| **Focus of the analysis** | Hazard analysis method | Accident analysis method |
| **Forward- or backward-looking** | Forward-looking: anticipate incidents before they occur | Backward-looking: analyze the causes of an incident that occurred |
| **Who is involved** | During the analysis, work with system owners (subject matter experts) | During the analysis, work with people involved in the incident, including owners of systems involved |
| **Scope** | Existing production systems and proposed system designs | System as it was during the incident |
-->

**表 12-1. STPA 与 CAST 的比较**

|| **STPA** | **CAST** |
| --- | --- | --- |
| **分析的重点** | 危险分析方法 | 事故分析方法 |
| **向前或向后看** | 前瞻性：在事件发生前进行预测 | 后视力：分析发生事件的原因 |
| **谁参与其中** | 在分析期间，与系统所有人（专题专家）合作 | 在分析期间，与事件所涉人员合作，包括涉及系统的所有人 |
| **范围** | 现有生产系统和拟议的系统设计 | 事件期间的系统 |

<!-- English original
<a id="sec-6"></a>
-->

<a id="sec-6"></a>

<!-- English original
## STPA: A Method for Anticipating Incidents
-->

## STPA：预判事件的方法

<!-- English original
Here, we present a <a id="ref-hazana_stpa"></a>high-level overview of the four steps of STPA. We’ll use the hypothetical production service incident to illustrate some parts of the process.
-->

在此，我们介绍<a id="ref-hazana_stpa"></a>对 STPA 四个步骤的高级别概述。以说明生产过程的某些部分。

<!-- English original
<a id="sec-7"></a>
-->

<a id="sec-7"></a>

<!-- English original
### Step 1: Scope the Analysis
-->

### 步骤 1：界定分析范围

<!-- English original
In step 1, we<a id="ref-id1960"></a> scope the analysis and define the unacceptable outcomes the system must avoid. Scoping the analysis involves identifying the stakeholders who are invested in the system, including SREs, developers, the company, customers, users, and so on. These stakeholders then define the overall goals of the system, and the *losses*, or unacceptable outcomes, they want to avoid. For many software products, these are high-level business outcomes such as loss of the ability to meet the goal of the system—we typically call this a *loss of mission*. An example loss of mission would be if a Google Maps user loses the ability to navigate in the real world. Other losses include loss of revenue, loss of brand trust, etc.
-->

在步骤 1 中，我们<a id="ref-id1960"></a>将分析范围扩大，并界定了系统必须避免的不可接受的结果。范围分析涉及识别利益相关方在系统上投资的人物，包括 SRE，开发者，公司，客户，用户等。这些利益相关方然后定义了系统的总体目标，*损失*，或不可接受的结果，他们希望避免。对于许多软件产品来说，这些都是高层次的商业成果，例如丧失实现系统目标的能力——我们通常称之为*任务损失*。任务损失的一个例子是，如果一个 Google 地图用户失去了在现实世界中导航的能力。其他损失包括收入损失，品牌信任损失等。

<!-- English original
The next part of this step is the <a id="ref-id1961"></a>identification of *hazard states*. A hazard state is a detectable system state that could lead to losses under worst-case conditions. For Google Maps, one hazard state is when the published map is inconsistent with the real world. This state doesn’t necessarily lead to a loss—for example, if we catch it quickly and correct it before it impacts users—but as time goes on, the chances of negative effects increase. (For more on hazard states and why they are so useful for SREs, see <a id="ref-id1962"></a><a id="ref-id1963"></a>Tim Falzone and Ben Treynor Sloss’s *;login:* article [“The Evolution of SRE at Google”](https://oreil.ly/OLrkl).)
-->

此步骤的下一部分是<a id="ref-id1961"></a>识别*危险状态*。危险状态是指在最坏情况下可能导致损失的可探测系统状态。Google 对于地图，一个危险状态是，所发表的地图与真实世界不一致。如此状态并不一定会导致损失 — — 例如，如果我们在影响用户之前迅速抓住并纠正它 — — 但随着时间的流逝，负面影响的可能性会增加。（关于危害状态的更多情况以及它们为何对 SRE 如此有用，参见<a id="ref-id1962"></a> <a id="ref-id1963"></a> Tim Falzone 和 Ben Treynor Sloss 的*； 登录 ：*条[“Google 的 SRE 演变”](https://oreil.ly/OLrkl)。）

<!-- English original
<a id="sec-8"></a>
-->

<a id="sec-8"></a>

<!-- English original
### Step 2: Model the System
-->

### 步骤 2：建立系统模型

<!-- English original
In step 2, we build a *hierarchical control structure*, or *control structure* for short, which models *functional* behavior in a system. This is a key <a id="ref-stpafuncbehav"></a><a id="ref-hcsm"></a>difference from other kinds of models that are common in software engineering contexts. Typically, the types of models SREs create and work with are *structural models* of the system—they describe class hierarchies or data flows between network-connected services. In contrast, an abstract functional model captures behavior, grouping different structural elements that serve a common behavioral purpose. There might be five different teams that can all deploy updates to a running server. Functionally, we can group them together into a single abstracted entity that deploys updates, even though they may be organized very differently, use different mechanisms, and receive different feedback.
-->

在第二步中，我们构建一个*等级控制结构*，或*控制结构*为短，哪个模型*功能*在一个系统中的行为。这是关键 <a id="ref-stpafuncbehav"></a><a id="ref-hcsm"></a> 与软件工程 上下文常见的其他类型的模型的区别。典型的，模型 SRE 的创建和与之合作的类型是系统*结构模型*——它们描述的是类等级或网络连接服务之间的数据流。相比之下，抽象的功能模型可以捕捉行为，将不同的结构元素分组，这些元素服务于共同的行为目的。可能有五个不同的团队可以全部向运行中的服务器部署更新。从功能上来说，我们可以将它们组合成一个单一的抽象实体来部署更新，尽管它们可能组织得非常不同，使用不同的机制，并接收不同的反馈。

<!-- English original
STPA calls these abstracted functional entities *controllers*. Each controller has responsibilities intended to prevent some of the hazard states. For example, there must be a controller in Google Maps with the responsibility of ensuring the published map is consistent with the real world. To decide what actions to take, software and hardware controllers have a *control algorithm*—e.g., how to update the published model—and humans perform *decision making*. Controllers also have a current belief about the state of the system, called a *process model* (or, for humans, a *mental model*)—e.g., believing that the published model is currently consistent with the real world. Note that this belief might at times be incorrect!
-->

STPA 称这些抽象的功能实体*控制器*。每个控制员都有责任防止某些危险状态。例如，Google 地图中必须有一个控制器，负责确保所出版的地图与真实世界一致。要决定要采取什么行动，软件和硬件控制器有一个*控制算法*——例如如何更新已公布的模型——人类表现*决策*。控制者们对系统状态也有一个目前的信念，称为*进程模型*（或对人类来说，a*心理模式*）——例如认为公布的模型目前与现实世界一致。请注意，这种信念有时可能不正确！

<!-- English original
Each controller takes actions—referred to as *control actions* in STPA—to meet its responsibilities. These actions are taken based on the control algorithm and mental or process model (correct or not), which is updated by *feedback*. The safety of a decision comes down to the correctness of the control algorithm or the decision making and the accuracy of the mental or process model as compared to the true system state. This accuracy depends on the feedback that updates that model (i.e., whether it is correct, complete, and timely).

> **Managing Complexity with Hierarchical Control Structures**
>
> Typical software systems are so complex that it is almost impossible for humans to understand them deeply enough to reason about possible design issues. Hierarchical control structures, through their use of abstraction and control–feedback loops, enable complex systems to be represented by a small number of controllers. We typically see Google analyses with 5–10 boxes—this is in contrast to a dataflow diagram, which might have 10 times as many boxes and arrows, and doesn’t typically include the humans in the system. We find that the act of bringing together SREs and product developers from several different teams to build a control structure frequently results in a deeper shared understanding of the system among all involved. The control structure then becomes a common language when considering further changes or feature additions, reducing the possibility of design issues due to separate teams understanding the system differently.
-->

每个控制员都采取行动——STPA 中称为*控制动作*——以履行其职责。这些行动都是根据控制算法和精神或过程模型（正确与否）采取的，这些模型由*反馈*更新。决策的安全性，从控制算法或决策的正确性，以及相对于真实系统状态而言，精神或过程模型的准确性，就降格为。这种准确性取决于更新该模型的反馈（即它是否正确，是否完整，是否及时）。

> **管理与分级控制结构的复杂性**
>
> 典型的软件系统如此复杂，几乎不可能让人类深刻理解它们，以对可能的设计问题提出理由。等级控制结构通过使用抽象和控制-feedback 循环，使得复杂的系统能够由少量控制器来代表。我们通常看到 Google 分析，有 5 到 10 个框，这与数据流图形成对比，数据流图可能有 10 倍的框和箭头，一般不包括系统中的人类。我们发现，将来自几个不同团队的 SRE 和产品开发者聚集在一起建立控制结构的行为，经常导致所有相关各方对系统有更深层次的共同理解。然后，在考虑进一步修改或增加功能时，控制结构成为共同语言，由于不同的团队对系统的理解不同，减少了设计问题的可能性。

<!-- English original
Using the hypothetical production service incident as an example, let’s look at the fundamental building block of a control structure: a single control–feedback loop (shown in [Figure 12-3](#ref-ch12_fig03)). Specifically, we’ll examine the decision of whether to roll back the production service to the previous software version, after the release version containing the bug was rolled out.
-->

以假想的生产服务事件为例，让我们看看控制结构的基本构件：单一的控制-反馈循环（shown in [图 12-3](#ref-ch12_fig03) ）。具体地说，我们将审查是否在包含错误的发行版本推出后，将制作服务回滚到以前的软件版本。

<!-- English original
<a id="ref-ch12_fig03"></a>
![Diagram illustrating a basic control–feedback loop, showing engineers as decision-makers who manage a production service process.](assets/sre2_1203.png)
-->

<a id="ref-ch12_fig03"></a>
![图表说明一个基本的控制-反馈循环，显示工程师是管理生产服务过程的决策者。](assets/sre2_1203.png)

<!-- English original
**Figure 12-3. The basic control–feedback loop used to model systems in STPA**
-->

**图 12-3. STPA 用于建模系统的基本控制-反馈循环**

<!-- English original
This simple loop, including a human <a id="ref-id1966"></a>decision maker (the “engineers” controller) that controls a part of the system (the “production service” controlled process), is all you need to analyze. A typical control structure is made up of multiple such control–feedback loops. In this simple example, the engineers (who could be a product development team, SREs, or both) follow a decision-making process about when to roll back to a previous version. For example:

- *IF* I see a combination of alerts and customer escalations indicating production service unhealthiness, followed by a quick correlation between the issue’s onset and a recent version rollout
- *THEN* I roll back the recent version because I believe it will mitigate the incident.
-->

这个简单的循环，包括一个人类<a id="ref-id1966"></a>决策者（即控制系统一部分的“引擎”控制器（“生产服务”）控制过程），是你们需要分析的。典型的控制结构是由多个这样的控制-feedback 循环组成的。在这个简单的例子中，工程师（他们可以是一个产品开发团队，SRE，或者两者都）遵循一个决定何时回滚到之前的版本的过程。例如：

- *IF* 我看到告警和客户升级表明生产服务不健康，之后快速关联问题开始和最近的版本推出
- *THEN* 我将最近版本的翻回，因为我相信这可以缓解事件。

<!-- English original
Later, in step 3, we will thoroughly analyze the contexts in which this decision to roll back can lead to the system entering the hazard states defined in step 1. But just from this simple model, we can see that the safety of the decision depends on what the engineers believe the state of the production service to be—in other words, their mental model. This mental model is informed by feedback coming from production itself, including error responses and customer escalations. The choice of whether to roll back is also guided by whatever they rely on in the decision-making process (e.g., procedures, playbooks, expert knowledge), and it is directly influenced by their responsibility to maintain service performance goals (availability, latency, etc.). A rollback is often the required response when these goals are compromised by the current state of the production service.
-->

稍后，我们将在步骤 3 中透彻分析这种倒退决定可能导致系统进入步骤 1 中界定的危险状态的背景。但是，我们从这个简单的模型中可以看到，决定的安全性取决于工程师们认为生产服务状态是什么——换句话说，就是他们的心理模型。这种精神模型的参考来源于生产本身的反馈，包括错误反应和客户升级。是否退缩的选择也遵循他们在决策过程中所依赖的任何条件（如程序，游戏本，专家知识），并且直接受到他们维持服务绩效目标的责任的影响（可用性，延迟等）。A 回滚 通常在这些目标受到生产服务现状影响时，需要做出响应。

<!-- English original
Let’s say our production service implements an API. The primary goal of this system can be summarized as “API request fulfillment.” This requires the production service to meet certain criteria: responding to all incoming client requests within the specified latency limits, ensuring all responses conform to the API specification, maintaining a low rate of server-side error codes, ensuring the correctness and freshness of data in the response, and so on.
-->

以我们生产服务为例，API。该系统的主要目标可以概括为“API 请求实现”。这需要制作服务满足某些标准：在规定的延迟限制范围内对所有收到的客户请求作出回应，确保所有答复符合 API 规格，保持服务器侧错误代码的低率，确保答复中数据的正确性和新鲜性等等。

<!-- English original
Without an engineer *controlling* the production service, the goals of the system could be violated for any number of reasons—a software bug, an environmental condition (e.g., a networking or hardware disruption), a pathological request (e.g., an overly large request, an unauthorized request), etc. We can think of this as the controller *constraining* the behavior of the controlled process to ensure the system meets its goals. As well as goals of its own that it seeks to achieve or maintain, the controller has a responsibility in the system, and it takes actions to constrain the controlled process in order to fulfill that responsibility. In this example, the engineers have a responsibility to ensure the production service returns error-free responses to incoming requests. To fulfill this responsibility, the engineers constrain the behavior of the production service to keep it from entering an unsafe state. One way they do that is by rolling back the erroring production service to a previous version.
-->

没有工程师*控制*生产服务，系统的目标可能会因任何原因被侵犯——一个软件 bug，一个环境条件（例如网络或硬件中断），一个病理请求（例如要求过多，未经授权的请求）等等。我们可以把这看作是控制器*约束* 控制过程的行为，以确保系统实现其目标。控制者除了追求或维持自身的目标外，在系统中也有责任，并且采取行动限制控制的过程，以履行这一责任。在这个例子中，工程师有责任确保生产服务对收到的请求作出无错误的回复。为了履行这一责任，工程师们制约了生产服务的行为，以免它进入不安全的状态。他们这样做的一种方法是将错误的制作服务回滚到之前的版本。

<!-- English original
Even without<a id="ref-id1967"></a> taking the STPA analysis further, this model contains rich information that is missing from a structural network model. The dynamic feedback loop helps us think about *why* a rollback might occur. We can compare this abstract functional model to the real system and ask questions like:

- Who in the system has the responsibility to roll back? Is it more than one person or team?
- Do each of those entities use the same decision-making process?
- Do they take into account the same criteria to decide to roll back?
- Do they receive the same feedback?
-->

即使没有<a id="ref-id1967"></a>，这个模型也进一步地将 STPA 分析，这个模型包含了结构网络模型中缺失的丰富信息。动态反馈循环帮助我们思考*为什么* a 回滚可能发生。我们可以把这个抽象的功能模型与真正的系统进行比较，并提出如下问题：

- 系统里谁有责任退缩？不止一个人或团队吗？
- 这些实体是否都采用同样的决策过程？
- 它们是否考虑到决定退步的同样标准？
- 他们收到同样的反馈吗？

<!-- English original
<a id="sec-9"></a>
-->

<a id="sec-9"></a>

<!-- English original
### Step 3: Identify Unsafe Control Actions
-->

### 步骤 3：识别不安全的控制行为

<!-- English original
Step 3 uses <a id="ref-id1968"></a><a id="ref-id1969"></a>this kind of questioning and formally explores all the possible ways the decision making can go wrong. We analyze each control action (decision) in the model, one by one. Context is critical—control actions can be safe or unsafe depending on their context. STPA focuses only on the contexts in which the control action can lead to one or more of the hazard states identified in step 1. It calls these *unsafe control actions* (UCAs).
-->

步骤 3 使用<a id="ref-id1968"></a><a id="ref-id1969"></a>这种质疑方式，正式探索所有可能的决策方式会出错。我们分析模型中的每个控制动作（决定），一个一个地分析。环境是关键的——控制行动可能因背景而安全或不安全。STPA 仅侧重于控制行动可导致步骤 1 中所确定的一个或多个危险状态的背景。它称这些为*不安全控制动作* （UCAs）。

<!-- English original
By itself, the decision to roll back or not roll back the production service to a previous version is neither safe nor unsafe. However, not rolling back the production service to a previous version *when the current version is causing errors in excess of acceptable levels* (the all-important context) causes a hazard and violates the API request fulfillment goal of the system. The timing of a control action should also be considered. Depending on the context, performing an action too early or too late (or for the wrong duration) could also be unsafe.
-->

将生产服务回滚或不回滚到以前版本的决定本身既不安全，也不不安全。然而，不将生产服务回滚到以前的版本*当当前版本导致错误超过可接受水平时*（最重要的上下文）会造成危险，并违反 API 要求实现系统的目标。还应考虑采取控制行动的时间。视具体情况而定，采取行动太早或太晚（或时间过短）也可能不安全。

<!-- English original
By studying all the control actions in the system, we can anticipate other UCAs that can contribute to an incident.
-->

通过研究系统内的所有控制动作，我们可以预料到其他 UCAs 能够促成事件。

<!-- English original
<a id="sec-10"></a>
-->

<a id="sec-10"></a>

<!-- English original
### Step 4: Build Causal Scenarios
-->

### 步骤 4：构建因果场景

<!-- English original
Finally, in step 4, we <a id="ref-id1970"></a>come up <a id="ref-id1971"></a>with *causal scenarios*. Why might a software controller or human in the system take an unsafe control action identified in step 3? Did they get bad feedback, or was the feedback they needed to make a safe decision missing completely? Did they have an inaccurate process or mental model about the current state of the system? If so, why? Did they try to do the right thing, but their safe action was overridden or lost due to a breakdown in communication? Or maybe they did the right thing, but the system reacted in an unexpected, unsafe way.
-->

最后，在第四步中，我们<a id="ref-id1970"></a> 与*因果关系假设*一起上 <a id="ref-id1971"></a>。为什么软件控制器或系统里的人类会采取第 3 步中确定的不安全的控制行动？他们得到坏的反馈，还是他们需要的反馈作出一个安全的决定完全缺失？他们对系统的现状有不准确的程序或精神模型吗？如果有，为什么？他们是否试图做正确的事情，但他们的安全行动被推翻或由于通信中断而失去？也许他们做了正确的事情，但系统的反应是意外的，不安全的。

<!-- English original
For the hypothetical production service incident, we identified an example UCA:

- Engineer does not roll back service to previous version when the service is serving errors in excess of acceptable levels.
-->

以 UCA 为例：

- 当服务错误超过可接受的水平时，工程师不会将服务回滚到以前的版本。

<!-- English original
The engineer might or might not know about the errors, but for this example, let’s assume they do. So, the general scenario is that the engineer does not roll back the service in spite of knowing there are errors. Now, we can present this scenario to the system experts and brainstorm why this might happen. Here are several possible reasons (but this list is not exhaustive):

- The engineer defaults to debugging the issue, which takes an indeterminate amount of time, instead of reflexively performing the rollback and debugging later.
- The engineer is aware of changes in the system that make the previous version incompatible. Their only option is to roll forward a fix, which takes time.
- The engineer does not have the necessary permissions to roll back the production service to the previous version.
- The release system was launched recently, and the engineer is not familiar with the new way to roll back production services.
-->

工程师可能知道也可能不知道错误，但就这个例子而言，让我们假设它们确实知道。所以，一般的假设是，工程师不会因为知道有错误就退缩服务。现在，我们可以向系统专家介绍这个情景，并集思广益，为什么会发生这种情况。以下是几个可能的原因（但这一清单并非详尽无遗）：

- 工程师默认调试问题，这需要一定的时间，而不是反射性地进行回滚，而后调试。
- 工程师知道系统的变化使得之前的版本不兼容。他们唯一的选择就是推出一个固定的，这需要时间。
- 工程师没有将生产服务回滚到前一个版本的必要权限。
- 发行系统最近推出，工程师对回滚生产服务的新方式并不熟悉。

<!-- English original
These causal scenarios anticipate exactly how an incident can occur. Armed with a list of these scenarios, we can now prioritize them, engineer solutions that efficiently cover the scenario space to prevent broad categories of incidents, and make thoughtful decisions about which scenarios we can simply detect and resolve manually. The ultimate goal is to ensure the system doesn’t incur one of the losses we listed in step 1.
-->

这些因果关系设想了事件究竟如何发生的。有了这些设想的清单，我们现在可以确定这些设想的优先顺序，设计出有效涵盖设想空间的解决方案，以防止广泛的事件，并周密地决定我们仅能人工发现和解决哪些设想。最终目标是确保该系统不会发生我们第 1 步所列损失之一。

<!-- English original
Next, we’ll walk through a real-world example of how this model can be applied to incident analysis.
-->

接下来我们将通过一个真实世界的例子，

<!-- English original
<a id="ref-ch12_stpa_maps_data_updates_approval_process"></a>
-->

<a id="ref-ch12_stpa_maps_data_updates_approval_process"></a>

<!-- English original
<a id="sec-11"></a>
-->

<a id="sec-11"></a>

<!-- English original
## Applying STPA to the Maps Data Updates Approval Process
-->

## 将 STPA 用于地图数据更新审批流程

<!-- English original
Following a major<a id="ref-id1972"></a><a id="ref-gog_mduainc"></a> incident, retrospective <a id="ref-id1973"></a>CAST is the typical analysis choice in fast-paced tech environments due to its speed and lower cost. Factors influencing this include:
-->

在一次重大<a id="ref-id1972"></a><a id="ref-gog_mduainc"></a>事件之后，由于速度快，成本低，追溯<a id="ref-id1973"></a>CAST 是快速技术环境中的典型分析选择。影响这一点的因素包括：

<!-- English original
**Limited participation**
-->

**有限参与**

<!-- English original
CAST requires only subject matter experts (SMEs) with direct knowledge of the incident or the involved systems, minimizing the number of participants. STPA, conversely, often requires broader representation across different teams and roles, raising the bar for leadership approval.
-->

CAST 只需要直接了解事件或相关系统的主题专家（SMEs），尽量减少参与者人数。STPA 相反，往往需要不同团队和角色更广泛的代表性，提高领导批准资格。

<!-- English original
**Restricted scope**
-->

**限制范围**

<!-- English original
CAST focuses narrowly on the specific decisions that contributed to the incident (depth analysis). STPA is a depth and breadth analysis of all decisions that could cause hazards.
-->

CAST 狭隘地关注促成事件的具体决定（深入分析）。STPA 是对可能造成危害的所有决定的深度和广度分析。

<!-- English original
However, for the incident we discuss here, the team chose to run STPA. They wanted to see if STPA could find the same flaws that the postmortem did—and, importantly, whether they could gain these insights from a forward-looking method that could be applied proactively, before an incident happens. In addition, the team wanted to more deeply understand the hazards involved in the incident, which they thought might help them identify other hazards and causal scenarios and potentially enable them to prevent future incidents. They engaged [Dr. John Thomas](https://oreil.ly/wdA39) an STPA expert and the executive director of MIT’s Partnership for Systems Approaches to Safety and Security, to guide their effort. They then spent a few weeks learning and executing STPA.
-->

然而，对于我们在这里讨论的事件，团队选择了跑 STPA。他们想看看 STPA 是否能找到与事后复盘 相同的缺陷—— 并且重要的是，他们是否能够从一个前瞻性的方法中获得这些见解，在事件发生之前，可以主动地应用这种方法。此外，团队希望更深入地了解事件所涉的危险，他们认为，这可能有助于他们确定其他危险和因果关系，并有可能使他们能够防止今后发生事件。他们聘请了[约翰·托马斯博士](https://oreil.ly/wdA39)的一名 STPA 专家以及 MIT 的系统方法安全与安保伙伴关系的执行主任指导他们的工作。之后他们花了几周学习和处决 STPA。

<!-- English original
<a id="sec-12"></a>
-->

<a id="sec-12"></a>

<!-- English original
### The Google Maps Incident in Japan
-->

### Google 地图在日本发生的事件

<!-- English original
Before giving an <a id="ref-id1974"></a>overview of the Maps data updates approval STPA, let’s review what happened in the incident.
-->

给一个<a id="ref-id1974"></a>地图数据更新核准情况概述 STPA 并审查这起事件中发生的事情。

<!-- English original
In 2019, Google embarked on an effort to shift from using third-party data to using Google intellectual property for the map of Japan. On the surface, the Maps incident appeared to have been caused when Google made a large update to map features representing Japan’s internal administrative divisions (e.g., prefectures, municipal divisions). These geographical features are a nested set of polygons containing all the other features in Japan. That is, every other feature on the map—schools, roads, parks, office buildings, etc.—has relationships to these administrative features. We use these relationships during searches to ensure we return the correct result. For example, a map feature might be in Chūō Ward, which is in Osaka Prefecture, which is in the Kansai Region of Japan. The incident occurred when all of the connections between places and their administrative divisions were dropped. Without these relationships, search results were confusing at best and totally wrong in the worst cases.
-->

2019 年 Google 开始努力从使用第三方数据转向使用 Google 日本地图的知识产权。表面上，地图事件似乎是在 Google 对代表日本内部行政区划（如都道府县，市辖区）的地貌进行了大规模更新后引起的。这些地理特征是一组嵌入着日本其他所有特征的多边形。即地图上的其他所有特征——学校、道路、公园、办公楼等——都与这些行政特征有关系。我们在搜寻时利用这些关系确保我们回回正确的结果例如，地图特征可能出现在位于日本关西地区的大阪县的 Cháço Ward。事件发生在各地与其行政区划的所有联系被撤销时。没有这些关系，搜索结果最多只能令人困惑，在最坏的情况下完全错误。

<!-- English original
The data process that updates Maps data is dynamic. After features are updated, a daily repair pipeline takes a snapshot of the current state of Maps, verifying and, if necessary, adding, removing, or updating connections between features. In the incident, the humans updating Japan’s administrative divisions *intentionally* dropped all existing connections between geographical features (such as schools, roads, etc.) and their associated administrative features. The rationale was sound: given the scale of the update, it seemed safer to clear all connections and rely on the repair pipeline to re-create them rather than to attempt to re-create them manually. The team knew some features would temporarily lack administrative associations, meaning they would no longer appear in searches. However, they assumed the daily repair pipeline would execute immediately and reinstate these connections. From the team’s perspective, the updated features looked correct. The incident occurred because:

- Due to dependencies in the data, the update was broken down into smaller sets of changes, which were serialized and submitted independently. This caused dashboards to show a gradual decline in consistency, which was insufficient to bring attention to the problem.
- The first set of updates was applied right after the daily repair process had finished. This meant the dropped connections would not be repaired until the following day, leaving<a id="ref-id1975"></a> search functionality impaired.
-->

更新地图数据的数据过程是动态的。在更新特性后，每日的修理管道要对地图的现状进行一览，核查并在必要时，增加、删除或更新特性之间的联系。事件中，更新日本行政区划的人类*故意行为* 放弃了地理特征（如学校，道路等）及其相关行政特征之间的所有现有联系。其原理是合理的：鉴于更新的规模，清理所有连接，依靠修复管道来重新创建，而不是试图手动再创建，似乎更安全。团队知道，有些特征暂时缺乏行政协会，这意味着它们不再出现在搜索中。然而，他们认为，每日修理管道将立即执行并恢复这些连接。从团队的角度来看，更新的特征看起来是正确的。事件发生的原因是：

- 由于数据依赖性，更新后被细分为较小的几组更改，这些更改是按序列排列的，独立提交的。这导致仪表板显示一致性逐渐下降，不足以引起对这一问题的关注。
- 第一批更新在日常修复过程完成后立即应用。这意味着空投的连接直到第二天才会修复，从而留下<a id="ref-id1975"></a>搜索功能受损。

<!-- English original
<a id="sec-13"></a>
-->

<a id="sec-13"></a>

<!-- English original
### Applying STPA
-->

### 应用 STPA

<!-- English original
Let’s now examine how<a id="ref-stpa_gmi_procdesc"></a><a id="ref-gogmap_appstpa"></a> the team used STPA to more deeply examine the Maps data updates approval process and discover additional causal scenarios. The following account is from the perspective of the STPA analysis team.
-->

让我们来研究一下如何<a id="ref-stpa_gmi_procdesc"></a><a id="ref-gogmap_appstpa"></a>团队使用的 STPA 更深入地审查地图数据更新批准程序，并发现更多的因果假设。以下叙述从 STPA 分析组的角度。

<!-- English original
<a id="sec-14"></a>
-->

<a id="sec-14"></a>

<!-- English original
#### Step 1
-->

#### 步骤 1

<!-- English original
In step 1, we identified the following hazard:

> The published map is inconsistent with the real world.
-->

在步骤 1 中，我们确定了以下危险：

> 出版的地图与现实世界不一致。

<!-- English original
When the batch of updates that dropped all administrative connections was applied, the Maps data updates approval process entered this hazard state. Again, this hazard will lead to a loss only under certain conditions—in this case, if users try to search for features in Japan that don’t have connections to their administrative divisions. We can design our system to prevent this hazard state, or, if this isn’t practical, we can at least ensure that we can detect the hazard and quickly mitigate it.

> **Success Story: Measuring Inconsistency**
>
> To understand this success story, it is important to know that Google Maps uses an eventually consistent data model to build a “digital twin” of the real world. This data model is periodically (and frequently) published to Google’s search index. The design-time assumption was that any inconsistency in the data model—and therefore the hazard—would be localized in both time and space, with processes constantly running to repair inconsistencies. While interviewing the system experts, the STPA analysis team realized that no one had ever tried to validate this design assumption. Among the many insights the STPA process produced, one of the biggest surprises was that both parts of it turned out to be wrong: inconsistencies affected very large numbers of features, sometimes for periods lasting multiple weeks. One of the recommendations that emerged from the process was to build a simple heuristic to measure inconsistency levels in real time.
-->

当批次的删除所有行政连接的更新被应用时，地图数据更新程序进入了这个危险状态。只有在一定条件下，用户才会发现与行政分区无关的功能，我们可以设计我们的系统来预防这种危险状态，或者，如果这不实际的话，至少我们可以确保我们能发现危险并迅速减轻危险。

> **成功故事：衡量不一致**
>
> 要了解这个成功的故事，重要的是要知道 Google 地图使用最终一致的数据模型来构建现实世界的"数字双胞胎"。这个数据模型定期（并经常）发布到 Google 的搜索索引。设计时间的假设是，数据模型中的任何不一致之处——因此危险——都将在时间和空间上加以定位，各种过程不断运行，以修复不一致之处。在采访系统专家时，STPA 分析组意识到，从未有人试图验证这一设计假设。在 STPA 过程产生的许多见解中，最大的一个惊喜是，它的两个部分都证明是错误的：不一致影响了非常多的特征，有时持续了数周。该进程产生的建议之一是建立一个简单的热度系统，实时衡量不一致的程度。

<!-- English original
<a id="sec-15"></a>
-->

<a id="sec-15"></a>

<!-- English original
#### Step 2
-->

#### 步骤 2

<!-- English original
In step 2, we created a control structure for the system. We modeled the key software and human control–feedback loops. As with many complex systems, humans were making important decisions at the perimeter of the system design. [Figure 12-4](#ref-ch12_fig04) shows a section of the control structure that models the human Maps data updates approval process.
-->

在第二步中，我们为系统建立了一个控制结构。我们模拟了关键软件和人的控制 —— 反馈循环。如同许多复杂的系统一样，人类在系统设计的周边做出了重要决定。[图 12-4](#ref-ch12_fig04) 显示控制结构中一个部分，用于模拟人马图数据更新审批程序。

<!-- English original
<a id="ref-ch12_fig04"></a>
![Diagram depicting the human Maps data updates approval process, highlighting roles of Geospatial Data Specialists, Approvers, and SMEs.](assets/sre2_1204.png)
-->

<a id="ref-ch12_fig04"></a>
![描绘人类地图数据图更新审批程序，突出地理空间数据专家，审批人的角色，以及 SMEs。](assets/sre2_1204.png)

<!-- English original
**Figure 12-4. Control structure for the human Maps data updates approval process**
-->

**图 12-4. 人地地图数据控制结构更新审批程序。**

<!-- English original
Complex Maps data updates go through a review and approval process involving several teams of people. First, a geospatial data specialist prepares the change. Once the change is ready, they submit it to a team of reviewers. This team consists of two groups: approvers and SMEs. The approvers are ultimately responsible for the decision to publish the change. They often work with local SMEs in the geographical areas included in the update, to ensure the changes are correct.
-->

复杂地图数据更新经过了由若干团队参与的审查和批准过程。首先，地理空间数据专家负责准备修改。一旦修改完成，他们就会提交给一个审查组。这个团队由两组组成：批准人和 SMEs。审批人最终要对公布变更的决定负责。他们经常在更新中包含的地理区域与当地 SMEs 合作，以确保修改正确。

<!-- English original
Human geospatial data specialists handle particularly tricky, often very large-scale changes that need to be carefully prepared and evaluated. As we mentioned earlier, one such change was updating all of the administrative divisions in Japan. The geospatial data specialists performed many rounds of data evaluation to verify that the update would result in a correct map in Japan. Once they believed the change was ready to submit, they followed the normal procedure of getting the data update approved for publication by the team of reviewers. Those reviewers in turn reached out to SMEs based in Japan to help them verify the correctness of the changes. This crucial set of interactions between the geospatial data specialists, the approvers, and the SMEs had never been modeled before and was not analyzed as part of the postmortem following the incident. However, we did analyze these interactions with STPA.
-->

人类地理空间数据专家处理特别棘手的、往往是非常大规模的变化，需要认真准备和评估。正如我们早些时候提到的那样，这种变化之一是更新日本所有行政区划。地理空间数据专家进行了多轮数据评价，以核实更新后在日本将产生正确的地图。一旦他们认为已准备好提交修改，他们就遵循了获得审查团队批准公布的数据更新的正常程序。这些审查人员又联系了设在日本的 SMEs ，帮助他们核实这些变化是否正确。这组关键的互动地理空间数据专家，批准者，和 SMEs 之间从未被模拟过，也没有作为事件后事后复盘的一部分进行分析。然而，我们确实分析了这些与 STPA 的互动。

<!-- English original
<a id="sec-16"></a>
-->

<a id="sec-16"></a>

<!-- English original
#### Step 3
-->

#### 步骤 3

<!-- English original
To analyze this small part of the control structure, we examined each of the control actions (the downward arrows in the model). For each control action, we wrote down contexts in which the action would lead to a hazard state, coming up with a list of unsafe control actions.
-->

为了分析控制结构的这个小部分，我们检查了每个控制动作（模型中的向下箭头）。对于每个控制行动，我们写下导致危险状态的操作环境，并列出一系列不安全的控制行动。

<!-- English original
One example of a UCA we generated for the “Approval” action was:

> The review team approver provides approval when the data update is *not* approved by the SMEs.
-->

我们为“核准”行动生成的 UCA 一个例子是：

> 审查组批准人当数据更新*不详*得到 SMEs 批准时提供批准。

<!-- English original
It’s unsafe for the review team to approve changes for publication if the SMEs haven’t approved the changes. This UCA could lead to the hazard state of Maps being inconsistent with the real world.
-->

由 SMEs 批准更改，这 UCA 可能导致地图的危害状态与现实世界不一致。

<!-- English original
When we wrote this UCA, it didn’t seem very plausible. Why would the review team ever do this? However, when we asked this question in step 4, we got some interesting responses.
-->

写这篇 UCA 时，为何审查团队会这样做？然而，当我们在第四步中问到这个问题时，我们得到了一些有趣的答复。

<!-- English original
<a id="sec-17"></a>
-->

<a id="sec-17"></a>

<!-- English original
#### Step 4
-->

#### 步骤 4

<!-- English original
In step 4, we went through each of the UCAs, building specific causal scenarios that explained how the UCAs might occur. The annotated control structure in [Figure 12-5](#ref-ch12_fig05) shows how STPA enables us to methodically generate questions that often lead to the discovery of system gaps or vulnerabilities. In this case, we can ask questions about the approval process (e.g., What does the reviewer need to know before granting approval?) and questions about the feedback from the SMEs (e.g., What if the feedback is late or incomplete?). [Figure 12-5](#ref-ch12_fig05) shows how the control structure helps us organize and ask questions about various aspects of the dynamic process for approving updates.
-->

在第四步，我们逐一研究 UCAs，构建具体因果假设，解释 UCAs 可能发生的因果。[图 12-5](#ref-ch12_fig05)中附加说明的控制结构表明，STPA 如何使我们能够有条不紊地产生问题，这些问题往往导致发现系统漏洞或弱点。在这种情况下，我们可以问关于批准程序的问题（例如，审查者在批准前需要知道什么？）和关于 SMEs 的反馈的问题（例如，如果反馈是迟到的还是不完整的呢？）。[图 12-5](#ref-ch12_fig05) 显示控制结构如何帮助我们组织起来，并询问动态过程的各个方面，以批准更新。

<!-- English original
<a id="ref-ch12_fig05"></a>
![Diagram illustrating the data update approval process, highlighting questions about the review team’s decision-making and the timing of feedback from SMEs.](assets/sre2_1205.png)
-->

<a id="ref-ch12_fig05"></a>
![图表说明数据更新审批程序，突出审查团队决策和反馈时间的问题 SMEs。](assets/sre2_1205.png)

<!-- English original
**Figure 12-5. Using the control structure to generate questions about the Maps data updates approval process**
-->

**图 12-5. 利用控制结构生成关于地图数据更新核准程序的问题**

<!-- English original
In developing these causal scenarios, we met with a member of the review team to ask about the approval process. We asked whether there were any circumstances in which the review team would grant approval to publish a data update without an explicit approval from the SME. The answer was very surprising. The review team had an unwritten but established procedure: they aimed to gather feedback on changes within 24 hours. If no concerns were raised during this period, the change was approved. They explained that this procedure had developed over time in response to pressure to improve the freshness of data on the map.
-->

在制定这些因果关系假设时，我们会见了审查组的一名成员，询问批准程序。我们问，在何种情况下审查团队将批准在未经 SME 明确批准的情况下公布数据更新。答案是令人惊讶的。审查团队有一个不成文但已确立的程序：它们的目标是在 24 小时内收集对变化的反馈。如果在此期间没有提出关切，则批准这一修改。他们解释说，这一程序是随着时间的推移而发展起来的，因为有人施加压力，要求改进地图上的数据的新鲜性。

<!-- English original
As we kept digging, we learned that the review team was also operating with some important assumptions. One assumption, mentioned in step 1, was that any issues that did come up could be quickly identified and corrected. Another was that any new data added to the map probably resulted in a net improvement in data quality. Each of these assumptions was incorrect to some degree, as they were not in sync with the capabilities of the system. The product development teams also held incorrect assumptions about the degree of validation and vetting done on big data updates; these led them to falsely believe that the set of defensive checks at the time was sufficient to handle any problematic data updates.
-->

在我们不断挖掘时，我们得知审查团队也根据一些重要的假设开展工作。步骤 1 提到的一个假设是，任何确实出现的问题都可以迅速查明和纠正。另一个因素是，在地图上添加任何新数据都可能导致数据质量的净改善。每一种假设都在某种程度上是不正确的，因为它们与系统的能力不同步。产品开发团队对大数据更新的验证和审查程度也持有错误的假设；这些假设导致他们错误地认为当时的一套防御性检查足以处理任何有问题的数据更新。

<!-- English original
These findings were a surprise to us, but they helped explain what had happened during the Maps incident. Applying STPA gave us a more detailed understanding of the causal factors. The geospatial data specialist prepared and evaluated the large update to Japan’s features, which they later sent to the review team for approval. The review team in turn sent a request to a subject matter expert in Japan for help in reviewing the update. However, the US-based reviewer sent the request on a Thursday, and the request arrived in Japan on Friday, which happened to be a holiday. The SME didn’t see the request until the next week. When they reviewed the changes on Monday morning, they immediately replied that the update should not be submitted. Their experience indicated that the automated repair of missing connections might take a few days. This directly contradicted the initial assumption made by the review team and the geospatial data specialist, which was that the connections would be fixed quickly after the data updates were applied.
-->

这些发现令我们感到惊讶，但它们帮助解释了地图事件期间发生的事情。应用 STPA 让我们更详细地了解了因果因素。地理空间数据专家编写并评价了日本特色的大规模更新，随后他们将更新结果送交审查团队批准。审议组随后向日本的一位专题专家发出了请求，请其协助审查最新情况。然而，US- 总部的审查员在星期四发出请求，请求于星期五抵达日本，这恰好是一个节日。SME 直到下周才看到这个请求。星期一上午他们审查变动时，立即答复说，不应提交最新情况。他们的经验表明，对缺失的连接进行自动化修复可能需要几天时间。这与审查团队和地理空间数据专家最初作出的假设直接矛盾，即数据更新应用后将迅速确定连接。

<!-- English original
However, back in the United States the 24 hours had elapsed, and the review team had already approved the update. By the time the feedback from the expert in Japan reached the review team, the geospatial data specialists had already started submitting the changes, and the system had been in the hazard state for some time.
-->

然而，在美国，24 小时过去了，审查团队已经批准了更新。到了日本专家的反馈到达审查团队时，地理空间数据专家已经开始提交修改，系统已经处于危险状态一段时间了。

<!-- English original
This was clearly the wrong outcome, and in hindsight it’s easy to see how this decision making was flawed. However, no one had ever documented any of this. These questions had never been asked until we decided to run STPA. Although clearly we need to make the software as robust and resilient as possible, we are working at a significant disadvantage if the human decision-making process is unsafe. Starting with the review process, we were able to determine several ways to strengthen it. Adding these to all the other system improvements STPA led us to make (e.g., implementing monitoring and alerting for data inconsistency) resulted in an overall system design that was <a id="ref-id1977"></a><a id="ref-id1978"></a>much safer than before the analysis.
-->

也很容易看出决策有缺陷。然而，没有人记录过这些事情。直到我们决定跑 STPA ，这些问题从未被问到。虽然我们显然需要使软件尽可能强大和具有复原力，但如果人的决策过程不安全，我们的工作处于严重不利的地位。从审查进程开始，我们得以确定加强该进程的几种方法。将 STPA 纳入所有其他系统改进工作，使我们得以作出（例如，实施监控以及告警处理数据不一致问题），从而形成一个比分析前安全得多的<a id="ref-id1977"></a> <a id="ref-id1978"></a>系统总体设计。

<!-- English original
<a id="sec-18"></a>
-->

<a id="sec-18"></a>

<!-- English original
#### Results and return on investment
-->

#### 成果与投资回报率

<!-- English original
The entire STPA process was<a id="ref-id1979"></a><a id="ref-id1980"></a> carried out by two engineers, who worked on the analysis part-time for five weeks with support from an expert. We analyzed more than 30 major software subsystems and studied the interactions among over a dozen different teams of engineers. STPA identified 56 causal scenarios that demonstrated gaps in the system. We compared those gaps with past events, especially the Maps incident in Japan that had occurred several months earlier. STPA identified almost all of the defects found in the postmortem. The additional defects it uncovered could have led to at least four other major incidents (and many other moderate or minor incidents).
-->

整个 STPA 过程是<a id="ref-id1979"></a><a id="ref-id1980"></a>由两位工程师完成的，他们在一位专家的支持下兼职从事了 5 周的分析工作。我们分析了 30 多个主要的软件子系统，研究了十多个不同的工程师团队之间的相互作用。STPA 确定了显示系统存在漏洞的 56 个因果关系假设。我们把这些差距与过去的事件，特别是几个月前在日本发生的地图事件相比较。STPA 识别了事后复盘中发现的几乎所有缺陷。它发现的其他缺陷可能至少导致另外四起重大事件（以及许多其他中小事件）。

<!-- English original
Because STPA identified so many scenarios, it produced many more recommendations to improve the Maps data updates approval process—34, compared to only 7 from the postmortem. This enabled the product developers to design effective solutions that covered a much larger portion of the scenario space. By contrast, spending a similar amount of effort addressing the relatively small number of defects identified in the postmortem could have left many of the STPA scenarios unmitigated.
-->

因为 STPA 确定了如此多的情景，它提出了更多改进地图数据更新批准程序的建议——34，而事后复盘则只有 7 个。这使得产品开发者能够设计涵盖设想空间更大部分的有效解决方案。相比之下，花费同样多的努力来解决事后复盘中发现的相对较少的缺陷，可能使许多 STPA 的情景得不到缓解。

<!-- English original
For a relatively small investment, the rate of return was terrific. This was also one of the *slowest* STPA projects we’ve ever conducted, because we had to learn the method as we went. Since then, we’ve seen even better rates of return as we have gained experience with STPA and streamlined the process. More importantly, we’ve been able to proactively identify and remediate design flaws in complex <a id="ref-id1981"></a>software systems before they led to incidents.
-->

对于一个相对较小的投资来说，回报率是惊人的。这也是我们所执行的项目之一 *慢点*STPA ，因为我们在走的时候必须学习这种方法。之后，我们从经验中看到回报率更高，STPA 并精简了程序。更重要的是，我们已能主动发现并补救复杂软件系统<a id="ref-id1981"></a>的设计缺陷，以免导致事故。

<!-- English original
<a id="sec-19"></a>
-->

<a id="sec-19"></a>

<!-- English original
## CAST: A New Method for Postmortems
-->

## CAST：一种新的复盘方法

<!-- English original
Postmortems have <a id="ref-id1982"></a><a id="ref-id1983"></a>long been a core part of Google’s SRE culture.<sup><a id="ref-id1984-marker"></a>[3](#ref-id1984)</sup> Any software company that runs postmortems has ample opportunities to learn from incidents, and in systems involving both technology and humans, the causes leading to an incident can be very complex. Even with the significant time and effort that many companies spend on postmortems, incidents continue to happen. This can create a feeling that we are constantly addressing individual symptoms without addressing the underlying causes.
-->

事后复盘拥有<a id="ref-id1982"></a> <a id="ref-id1983"></a>长期是 Google 的 SRE 文化的核心部分。<sup><a id="ref-id1984-marker"></a>[3](#ref-id1984)</sup> 任何运行事后复盘的软件公司都有从事件中学习的充分机会，在涉及技术和人类的系统中，导致事件的原因可能非常复杂。即使许多公司花费了相当长的时间和精力事后复盘，事件仍然在继续发生。这可以造成一种感觉，即我们不断处理个别症状，而不处理根本原因。

<!-- English original
This situation doesn’t stem from technical incompetence or an unwillingness to dig deep. Rather, it results from using an inadequate accident causality model, such as the chain of events model. If we believe that incidents happen because one event leads to another in a linear chain, our analysis will focus solely on identifying why the chain was not stopped, and we’ll ignore other causes that can’t be represented as events. An inadequate accident causality model limits our analysis, which in turn hinders our learning. As a consequence, we may confidently generate improvement plans that treat only symptoms, not the actual causes of the incident.
-->

并非因为技术不合格或不愿深挖。相反，它产生于使用不适当的事故因果关系模型，例如事件链模型。分析将只注重找出为何连锁事件没有停止，忽略无法作为事件表达的其他原因。事故因果关系模型不足限制了我们的分析，这反过来又阻碍了我们的学习。因此，我们可能有信心地制定只治疗症状，而不是事件实际原因的改进计划。

<!-- English original
As we discussed earlier, the STAMP causality model is better suited to highly complex systems such as modern software ecosystems. CAST is a retrospective accident analysis (postmortem) method based on STAMP. It refocuses the goal of postmortem analysis from a search for failures to an exploration of why the system as a whole did not prevent the incident from occurring.
-->

正如我们之前讨论的那样，STAMP 因果关系模型更适合现代软件生态系统等高度复杂的系统。CAST 是一种基于 STAMP 的追溯性事故分析（事后复盘）方法。它将事后复盘分析的目标从寻找失败转向探索整个系统为何不能阻止事件发生。

<!-- English original
In this section, we describe our application of CAST to a different Google Maps incident.
-->

本节中，我们描述我们 CAST 对不同 Google 地图事件的适用。

<!-- English original
<a id="sec-20"></a>
-->

<a id="sec-20"></a>

<!-- English original
### The Case of the Misnamed Cities
-->

### 城市名称标注错误案例

<!-- English original
One day in 2024, we <a id="ref-id1985"></a><a id="ref-id1986"></a>began receiving user reports about US city names being displayed incorrectly in Google Maps, with some additional text appended. For example, instead of simply “Louisville” or “Indianapolis,” users were seeing “Louisville/Jefferson County metro government (balance)” and “Indianapolis city (balance).”
-->

2024 年的一天，我们<a id="ref-id1985"></a><a id="ref-id1986"></a>开始收到用户报告，关于 US 城市名称在 Google 地图中被错误显示，并附上了一些附加文本。而非简单的“路易维尔”或“印第安纳波利斯 ” ，用户看到的是“路易维尔/杰弗森县地铁政府（平衡）”和“印第安纳波利斯市（平衡） ”。

<!-- English original
SRE responded to the incident, and after everything was resolved, the engineers conducted a postmortem. As discussed in the previous case study, Google Maps maintains accuracy by having internal geospatial data specialists evaluate all incoming data, from both internal and external sources, before it’s imported. The postmortem found that the “(balance)” tags came from a US Census Bureau dataset that we imported into Google Maps. [Figure 12-6](#ref-ch12_fig06) graphically represents the traditional chain of events model used in this postmortem, illustrating the events both leading up to and following the incident.
-->

SRE 对事件做出回应，在一切解决后，工程师们进行了一场事后复盘。如前一个案例研究所述，Google 地图通过让内部地理空间数据专家在输入之前评价所有来自内部和外部的数据，保持准确性。事后复盘发现，“平衡”标记来自 US 人口普查局的一套数据，我们输入 Google 地图。[图 12-6](#ref-ch12_fig06) 图形化地代表了这个事后复盘中使用的传统事件链模型，说明了事件前后的事件。

<!-- English original
<a id="ref-ch12_fig06"></a>
![Diagram showing the chain-of-events model for the misnamed cities incident, highlighting steps before and after the dataset import from the US Census Bureau to Google Maps.](assets/sre2_1206.png)
-->

<a id="ref-ch12_fig06"></a>
![显示错误命名城市事件链条模型的图表，突出数据集导入前后的步骤从 US 人口普查局到 Google 地图。](assets/sre2_1206.png)

<!-- English original
**Figure 12-6. The order of events for the misnamed cities incident**
-->

**图 12-6. 误名城市事件事件先后顺序。**

<!-- English original
The postmortem described the individual events in detail:

- The Census Bureau published a new dataset containing US city names.
- The geospatial data specialists evaluated and approved the dataset for publication.
- Users began reporting the misnamed cities, triggering our incident response.
- We initiated a data rollback of the entire dataset.
- All misnamed cities were eventually fixed.
-->

事后复盘 详细描述了个别事件：

- 人口调查局公布的新数据集包含 US 个城市名称。
- 地理空间数据专家评价和批准了数据集供公布。
- 用户开始举报误名城市，引发了我们的事件响应。
- 我们启动了一个数据 回滚 整个数据集。
- 所有被误命名的城市最终都得到了修复。

<!-- English original
It identified<a id="ref-gogmci_rtcs"></a><a id="ref-cast_gmmnci_rtcs"></a> two root causes, the first being imperfect data sampling. Because a full manual review was not feasible due to the immense volume of data, the geospatial data specialists limited their review to four states where they had local expertise (WA, CA, TX, and NY). This sample did not include any of the six states with misnamed cities (MT, KS, IN, KY, TN, and GA), as shown in [Figure 12-7](#ref-ch12_fig07).
-->

它确定了<a id="ref-gogmci_rtcs"></a><a id="ref-cast_gmmnci_rtcs"></a>两个根本原因，第一个是不完善的数据采样。由于数据量巨大，无法进行全面的人工审查，地理空间数据专家将其审查限于四个具有当地专门知识的州（WA、CA、TX 和 NY）。本样本不包括有误名城市的六个州中的任何州（MT，KS，IN，KY，TN，GA），如[图 12-7](#ref-ch12_fig07)所示。

<!-- English original
<a id="ref-ch12_fig07"></a>
![Map highlighting the six states with misnamed cities in orange (MT, KS, IN, KY, TN, GA) and the four states sampled for evaluation in blue (WA, CA, TX, NY), showing no overlap between the two groups.](assets/sre2_1207.png)
-->

<a id="ref-ch12_fig07"></a>
![地图突出显示六个城市名称误用橙色（MT，KS，IN，KY，TN，GA），四个州被抽样评价的蓝色（WA，CA，TX，NY），显示这两个州组之间没有重叠。](assets/sre2_1207.png)

<!-- English original
**Figure 12-7. Of the 50 US states, 6 contained misnamed cities (striped shading). The 4 states sampled for evaluation (solid shading) did not overlap with any of the states that contained misnamed cities. \[Adapted from an image generated at mapchart.net and licensed under CC-BY-SA 4.0\]**
-->

**图 12-7　美国 50 个州中，有 6 个州存在城市名称标注错误（斜线阴影）。抽样评估的 4 个州（实色阴影）恰好都不在这 6 个州之内。\[改编自 mapchart.net 生成的图像，采用 CC-BY-SA 4.0 许可协议。\]**

<!-- English original
The second root cause the postmortem identified was inadequate evaluation tooling. The internal tools used by the geospatial data specialists to detect problems in datasets were not designed to detect incorrect city names.
-->

事后复盘 所确定的第二个根本原因是评价工具不足。地理空间数据专家用来检测数据集问题的内部工具并非用来检测不正确的城市名称。

<!-- English original
The postmortem produced the following recommendations:

- Automate the detection of incorrect city names within the evaluation tooling.
- Implement programmatic checks to prevent storing invalid city names in the database.
- Write clear instructions for enabling specific checks in the tooling, such as flagging special characters like `/` or `(`.
-->

事后复盘 提出了以下建议：

- 自动检测评价工具中不正确的城市名称。
- 实施程序检查，防止将无效城市名称存储在数据库中。
- 写出明确的指令，在工具中允许特定检查，例如标注像`/`或`(`这样的特殊字符。

<!-- English original
The recommendations from the postmortem directly addressed the identified root causes. However, as with the STPA example described in [“Applying STPA to the Maps Data Updates Approval Process”](#ref-ch12_stpa_maps_data_updates_approval_process), the team hypothesized that further analysis would identify additional causal factors and opportunities for design improvement not found <a id="ref-id1987"></a><a id="ref-id1988"></a>in the postmortem. In this case, they decided to do a CAST analysis.
-->

事后复盘 提出的建议直接针对已查明的根本原因。然而，与[“将 STPA 应用到地图数据更新核准程序”](#ref-ch12_stpa_maps_data_updates_approval_process)中描述的 STPA 例一样，团队假设进一步分析将找出其他因果因素和在事后复盘中找不到的设计改进机会<a id="ref-id1987"></a><a id="ref-id1988"></a>。在这种情况下，他们决定进行一次 CAST 分析。

<!-- English original
<a id="sec-21"></a>
-->

<a id="sec-21"></a>

<!-- English original
### Applying CAST
-->

### 应用 CAST

<!-- English original
This section analyzes <a id="ref-gogmci_cast"></a><a id="ref-cast_gmmnci_aproc"></a>the misnamed cities incident as a case study to demonstrate how each step in CAST is applied.
-->

本节分析<a id="ref-gogmci_cast"></a> <a id="ref-cast_gmmnci_aproc"></a> 误名城市事件作为案例研究，以展示 CAST 中的每个步骤是如何应用的。

<!-- English original
<a id="sec-22"></a>
-->

<a id="sec-22"></a>

<!-- English original
#### Step 1: Assemble basic information
-->

#### 步骤 1：收集基本信息

<!-- English original
The first step of CAST involves gathering basic information about the incident to establish the scope of the analysis. As with STPA, there are two key outputs:
-->

CAST 的第一步涉及收集事件的基本信息，以确定分析范围。与 STPA 一样，有两项关键产出：

<!-- English original
**Losses**
-->

**损失**

<!-- English original
Unacceptable outcomes realized during the incident
-->

事件期间取得的不可接受的结果

<!-- English original
**Hazards**
-->

**危害**

<!-- English original
System states that can lead to losses under worst-case conditions
-->

系统状态，在最坏的情况下可能导致损失

<!-- English original
During this step, an initial chronological timeline of incident events is compiled and then used as the basis for asking general questions about the events. We avoid assigning responsibility.
-->

在这一步骤中，汇编了事件事件的最初时间顺序，然后作为提出有关事件的一般性问题的基础。我们避免分配责任。

<!-- English original
Similar to the postmortem, the CAST analysis produced a timeline of key incident events and several initial questions, such as:

- Why evaluate only four states, and how were they chosen?
- Why was this problem not detected internally?
- How confident were the responders that all incorrect city names were fixed?
-->

与事后复盘类似，CAST 分析得出了关键事件和几个初步问题的时间表，例如：

- 为什么只评价四个州，如何选择它们？
- 为什么这个问题没有在内部发现？
- 回答者对所有不正确的城市名称都固定了有多么自信？

<!-- English original
More detailed questions were developed in later stages.
-->

以后阶段提出了更详细的问题。

<!-- English original
In this incident, the hazard was the same as for the previous STPA example:

> The published map is inconsistent with the real world.
-->

此次事故中，危害程度与前一次相同 STPA 的例子：

> 出版的地图与现实世界不一致。

<!-- English original
As we’ll see, however, the causal factors for this incident were different.
-->

造成这一事件的原因不同。

<!-- English original
<a id="sec-23"></a>
-->

<a id="sec-23"></a>

<!-- English original
#### Step 2: Model the control structure
-->

#### 步骤 2：建立控制结构模型

<!-- English original
As we’ve seen, STAMP views complex incidents as a result of an ineffective control structure. In CAST, we model the system’s control structure at the time of the incident, focusing on the responsibilities of the controllers. Confusion or inconsistencies in these responsibilities often point to critical causal factors.
-->

也曾出现过，STAMP 认为由于控制结构无效，复杂事件是可能发生的。CAST，我们模拟了系统在事件发生时的控制结构，专注于控制者的责任。这些责任的混淆或不一致往往指向关键的因果关系。

<!-- English original
The control structure at the time of the misnamed cities incident is shown in [Figure 12-8](#ref-ch12_fig08).
-->

误名城市事件发生时的控制结构显示于[图 12-8](#ref-ch12_fig08)。

<!-- English original
<a id="ref-ch12_fig08"></a>
![Diagram illustrating the control structure during the misnamed cities incident, showing hierarchical relationships and control–feedback loops among the Dataset Import Team, Engineering, Geospatial Data Specialists, and Maps Database.](assets/sre2_1208.png)
-->

<a id="ref-ch12_fig08"></a>
![显示数据集导入团队、工程、地理空间数据专家以及地图数据库之间的分级关系和控制回路。](assets/sre2_1208.png)

<!-- English original
**Figure 12-8. The control structure at the time of the misnamed cities incident**
-->

**图 12-8. 误名城市事件发生时的控制结构。**

<!-- English original
Our STPA example showed one part of the associated control structure, a single control–feedback loop. Here you can see that a full control structure consists of several control–feedback loops and often multiple levels of hierarchy. In a control structure, authority increases as you move up, so the dataset import team and engineering controllers have the most authority.
-->

我们 STPA 的例子显示了关联控制结构的一部分，一个单一的控制-feedback 循环。在这里，你可以看到一个完整的控制结构包含几个控制-feedback 循环，并且常常是多个层次的层次。在控制结构中，权威随着上移而增加，因此数据集导入团队和工程控制器拥有最权威。

<!-- English original
In CAST, it’s important to specify the responsibilities of each controller that are relevant to the incident. Here’s what this looks like for the misnamed cities incident:
-->

在 CAST 中，必须具体列明每个控制员与事件有关的责任。城市事件情况如下：

<!-- English original
**Maps database**
-->

**地图数据库**

<!-- English original
The Google Maps model of the real world serves as the controlled process. Our analysis primarily investigated why this model was updated with incorrect city names, leading to a hazardous state. For this purpose, the Maps database is considered to contain all relevant city data, irrespective of its underlying storage mechanisms.
-->

Google 真实世界的地图模型充当了控制的过程。我们的分析主要调查了为什么这个模型被更新城市名称不正确，导致危险状态。为此目的，地图数据库被认为包含所有相关的城市数据，而不论其基本存储机制如何。

<!-- English original
**Geospatial data specialists**
-->

**地理空间数据专家**

<!-- English original
The team of geospatial data specialists is responsible for identifying and reporting problems in candidate datasets before import into the Maps database, using its evaluation policies and tools.
-->

地理空间数据专家团队负责在地图数据库输入之前，利用评价政策和工具，查明并报告候选数据集的问题。

<!-- English original
**Dataset import team**
-->

**数据集导入团队**

<!-- English original
The dataset import team is responsible for setting the import policy. It owns the tools and authorizes dataset imports based on evaluations by the geospatial data specialists.
-->

数据集进口团队负责制定进口政策。它拥有这些工具，并根据地理空间数据专家的评价授权数据集的进口。

<!-- English original
**Engineering**
-->

**工程**

<!-- English original
The engineers are responsible for managing the data ingestion infrastructure and reverting datasets. They advised the dataset import team on data correction while the incident was ongoing.
-->

工程师负责管理数据摄入基础设施，并返回数据集。他们向数据集导入团队建议在事件进行期间进行数据更正。

<!-- English original
<a id="sec-24"></a>
-->

<a id="sec-24"></a>

<!-- English original
#### Step 3: Analyze contributions of each controller
-->

#### 步骤 3：分析各控制器的影响

<!-- English original
We assume it made sense for each controller, whether human or software, to behave the way they or it did. This avoids hindsight bias and blame, which impedes learning. As Nancy Leveson famously said, “Blame is the enemy of safety.”<sup><a id="ref-id1989-marker"></a>[4](#ref-id1989)</sup> Blaming human controllers, directing them to avoid mistakes, or replacing them with someone else are not effective ways to prevent a future incident; the same system that made the original decision seem reasonable will likely lead someone else to make the same choice.
-->

我们假设每个控制器，无论是人还是软件，都能够按他们或软件的动作来做，是合情合理的。这避免了后视偏差和责备，这阻碍了学习。正如南希·勒维森（Nancy Leveson）所著名的"Blame 是安全的敌人"<sup><a id="ref-id1989-marker"></a>[4](#ref-id1989)</sup> 将人类控制者布拉姆（Blame），引导他们避免错误，或者用别人来代替他们，并不是防止未来事件的有效方法；作出最初决定的同一系统看起来是合理的，很可能导致其他人做出同样的选择。

<!-- English original
Understanding the causal factors behind unsafe behavior allows us to create more effective recommendations. Rather than simply telling people to “stick to the instructions,” we can redesign the control structure—and therefore the system—to help them make safer decisions.
-->

了解不安全行为背后的因果因素，使我们能够提出更有效的建议。而不是简单地叫人们“坚持指示”，我们可以重新设计控制结构——因此也是系统——帮助他们作出更安全的决定。

<!-- English original
The first part of the individual controller analysis establishes what happened by examining the controller’s responsibilities and how the controller’s actions or inactions contributed to the incident. The contributions are described neutrally, avoiding subjective or judgmental words like “should have” or “failed to,” which introduce hindsight bias.
-->

个别控制者分析的第一部分通过审查控制者的责任以及控制者的行动或不行动如何促成事件，确定了所发生的情况。发言的描述是中立的，避免了主观或判断性的话语，如“本应”或“未能”造成后视偏颇。

<!-- English original
The second part of the analysis explains why the behavior occurred, focusing on the mental model gaps and other contextual causal factors. The gaps in mental models, such as incorrect beliefs about the system, lead to unsafe decisions. These models are often shaped by contextual factors such as delayed feedback, misaligned incentives, ineffective training, limited resources, or conflicting goals.
-->

分析的第二部分解释了行为发生的原因，侧重于精神模型差距和其他背景因子。心理模型的漏洞，例如对系统的不正确信念，导致不安全的决定。这些模式往往由下列背景因素决定：反馈延迟、奖励措施不统一、培训不力、资源有限或目标冲突。

<!-- English original
When the controller is software, explaining its behavior requires examining the software’s design and the designers’ assumptions about how that design would ensure safe behavior, which in hindsight were incorrect.
-->

当控制器是软件时，解释其行为需要检查软件的设计以及设计者对于该设计如何确保安全行为的假设，事后看来这是错误的。

<!-- English original
The CAST analysis of the misnamed cities incident provided a more complete explanation of the causal factors than the postmortem. The following sidebar shows some of the findings from the individual controller analysis of the dataset import team.

> **Dataset Import Team’s Contributions to the Incident and Their Causal Factors**
>
> **What happened**
>
> Responsibilities:
>
> - Manage the entire dataset import process, including prioritization, policy setting, and authorization.
> - Supervise the geospatial data specialists to ensure data and tooling issues are identified and addressed.
> - Oversee post-import reviews and handle escalations.
>
> Contributions to the incident:
>
> - Established a data import policy primarily focused on detecting large-scale problems in the US Census dataset
> - Imported the US Census dataset that contained the misnamed cities
>
> **Why? (Causal factors)**
>
> Mental model gaps:
>
> - Believed the import policy the geospatial data specialists followed to evaluate the US Census dataset was effective
> - Believed the dataset was ready to be imported
>
> Contextual factors:
>
> - The US Census Bureau is a trusted data source, a belief strengthened by the team’s successful import of its past datasets.
> - The team’s assumption that a small sample would be representative, based on a history of uniformly distributed problems, led to a sampling plan that missed all six states with misnamed cities. This resulted in the false conclusion that the entire dataset was problem-free.
> - The import policy’s evaluation tool detected only large-scale data problems, missing combined small-scale, high-impact issues.
-->

CAST 对误名城市事件的分析，提供了比事后复盘更完整的因果解释。以下侧边栏显示数据集导入团队的单个控制器分析得出的部分结果。

> **数据集进口团队对事件的贡献及其原因**
>
> **发生了什么事**
>
> 职责：
>
> - 管理整个数据集导入过程，包括优先次序、政策制定和授权。
> - 监督地理空间数据专家，确保查明和解决数据和工具问题。
> - 监督进口后审查，处理升级问题。
>
> 事件原因：
>
> - 制定数据输入政策，主要侧重于发现普查数据集中的大规模问题 US
> - 导入包含错误名称城市的人口普查数据集 US
>
> **为什么？ （考斯因数）**
>
> 心理模式差距：
>
> - 相信地理空间数据专家为评价 US 人口普查数据集而遵循的进口政策是有效的
> - 相信数据集已经准备好导入
>
> 背景因素：
>
> - US 人口普查局是一个值得信赖的数据来源，这一信念由于该队成功导入了过去的数据集而得到加强。
> - 团队根据分布一致的问题的历史假设，一个小样本将是有代表性的，导致一个抽样计划，错过了所有六个城市名称错误的州。这导致了整个数据集没有问题的错误结论。
> - 进口政策的评价工具只发现大规模数据问题，缺失的小型、高影响问题。

<!-- English original
Notice the findings on the dataset import team’s beliefs and assumptions at the time of the incident. This information, which wasn’t present in the postmortem, is crucial for learning and for proposing recommendations to truly address the systemic issues. Other causal factors not identified in the postmortem included:

- The import policy lacked centralized documentation for optional tools, making it difficult for geospatial data specialists to know when to use them. They were unaware of a tool that could have detected the special character issue, since its use wasn’t part of the policy.
- Lack of tooling search support for cities with “(balanced)” in their names required creating ad hoc scripts during the incident response.
-->

通知关于数据输入团队在事件发生时的信念和假设的调查结果。这些信息并不存在于事后复盘，对于学习和提出真正解决系统性问题的建议至关重要。事后复盘 未查明的其他因果因素包括：

- 进口政策缺乏可选工具的集中文件，使地理空间数据专家难以知道何时使用这些工具。因为他们不知道一个工具能发现特殊性格问题，
- 缺乏对城市的“平衡”搜索支持，需要在事件响应期间创建临时脚本。

<!-- English original
CAST is a teachable and repeatable method—many people have successfully used it to discover causal factors that are often missed in a traditional postmortem. While it’s possible that these causal factors could have been found in a traditional postmortem, the discovery relies heavily on the learned experience of the postmortem authors.
-->

CAST 是一种可教可重复的方法——许多人都成功地利用它来发现在传统事后复盘中经常被忽略的因果因素。虽然这些因果因素有可能在传统事后复盘中找到，但发现在很大程度上依赖于事后复盘作者的学习经验。

<!-- English original
<a id="sec-25"></a>
-->

<a id="sec-25"></a>

<!-- English original
#### Step 4: Identify control structure flaws
-->

#### 步骤 4：发现控制结构的缺陷

<!-- English original
The next step in CAST is to analyze the control structure as a whole. The goal in this step is to identify the *systemic factors* that influenced the behavior of *all* controllers, ultimately causing the system to enter the hazard state and resulting in a loss. This leads to stronger recommendations that go beyond individual unsafe controller behaviors. This analysis step can be guided by common categories of systemic factors.<sup><a id="ref-id1990-marker"></a>[5](#ref-id1990)</sup> [Table 12-2](#ref-ch12_table_02) lists some of these factors and their descriptions.
-->

CAST 下一步是分析整个控制结构。这一步骤的目标是识别影响*全部*控制器行为的*系统性因素*，最终导致系统进入危险状态并导致损失。这导致提出超越个人不安全控制者行为的更强有力的建议。这一分析步骤可以遵循系统性因素的常见类别。 <sup><a id="ref-id1990-marker"></a>[5](#ref-id1990)</sup> [表 12-2](#ref-ch12_table_02) 列出了其中一些因素及其描述。

<!-- English original
<a id="ref-ch12_table_02"></a>
-->

<a id="ref-ch12_table_02"></a>

<!-- English original
**Table 12-2. Some common categories of systemic factors**

| **Systemic factor** | **Description** |
| --- | --- |
| Safety culture | Examine underlying values and cultural assumptions from top management that influenced decisions contributing to the incident. |
| Communication and coordination | Analyze how the coordination and communication links among system components led to inconsistent, inadequate, or missing actions. |
| Management of change | Investigate why existing policies for planned changes were ineffective in preventing the incident. |
| Safety information system | Determine if controllers had complete and readily available safety-critical information required for their responsibilities. |
| Changes in the environment | Evaluate uncontrolled environmental changes that contributed to the incident. |
-->

**表 12-2. 系统因素的一些常见类别**

| **系统因素** | **说明** |
| --- | --- |
| 安全文化 | 审查最高管理层影响促成该事件的决定的基本价值观和文化假设。 |
| 沟通和协调 | 分析系统各组成部分之间的协调和沟通联系如何导致行动不一致、不充分或缺失。 |
| 改革的管理 | 调查为何现有计划变革政策在防止这一事件方面没有效力。 |
| 安全信息系统 | 确定控制员是否掌握了责任所需的完整和随时可得到的安全关键信息。 |
| 环境的变化 | 评价造成这一事件的无节制环境变化。 |

<!-- English original
[Figure 12-9](#ref-ch12_fig09) illustrates a layered incident model, highlighting the critical influence of systemic factors in incident occurrence. At its core, an incident begins with adverse events, which are encircled by the behaviors of all controllers—both human and software—that produced these events. Moving outward, the next layer encompasses the causal factors that shaped the behaviors of these controllers. Finally, the outermost layer reveals the systemic factors, which create the conditions for these causal factors to exist.
-->

[图 12-9](#ref-ch12_fig09) 说明了一个分层的事件模型，突出了系统因素在事件发生中的关键影响。事件的核心是不良事件，由所有控制者的行为所包围，包括人和软件，向外移动，下一层包含决定这些控制器行为的因果因素。最后，最外层揭示了系统因素，从而创造了这些因果因素存在的条件。

<!-- English original
<a id="ref-ch12_fig09"></a>
![Diagram showing a layered incident model where adverse events are surrounded by controllers' behaviors, influenced by causal factors, with systemic factors forming the outer layer.](assets/sre2_1209.png)
-->

<a id="ref-ch12_fig09"></a>
![图表显示一种层层事件模型，不良事件被控制者的行为包围，受到因果因素的影响，系统因素形成外层。](assets/sre2_1209.png)

<!-- English original
**Figure 12-9. A layered model of incidents (adapted from Leveson, Engineering a Safer World, 30)**
-->

**图 12-9. 分层事件模型（改编自 Leveson，“一个更安全的世界的工程”，30）**

<!-- English original
So far the CAST analysis has followed this layered model, starting with the incident events and then individual controller behaviors. However, analyzing each controller individually is insufficient. While that might prevent unsafe behavior in a single part of the system from causing an incident, systemic factors can adversely affect the behavior of all controllers at once.
-->

迄今为止 CAST 分析遵循了这种分层模型，从事件事件开始，然后是单个控制者的行为。然而，对每个控制器进行单独分析是不够的。虽然这可能会防止系统某一部分的不安全行为引发事件，但系统性因素会同时对全体控制者的行为产生不利影响。

<!-- English original
By identifying these systemic factors, we gain a wider view of causality and can implement more effective measures that prevent a range of future incidents, not just the one being analyzed. For example, fixing a single causal factor—like reducing the technical debt in the part of the codebase where a bug was introduced—won’t address the systemic factor of prioritizing development speed over product stability. Systemic factors like this one can manifest in other unsafe behaviors across the organization, such as superficial design reviews or neglected testing.
-->

通过查明这些系统性因素，我们从更广泛的角度看待因果关系，并能够采取更有效的措施，防止今后发生一系列事件，而不仅仅是正在分析的事件。例如，确定一个单一的因果因素——比如在引入错误的编码库部分减少技术债务——将无法解决优先开发速度而不是产品稳定性的系统性因素。类似这种系统因素可以表现在整个组织内的其他不安全行为，如表面设计审查或忽略测试。

<!-- English original
CAST’s focus on systemic factors is the reason it is particularly well suited to finding emergent flaws due to complex component interactions. Because postmortems often trace a chain of events, they rarely identify the top-level systemic factors that CAST is designed to uncover.
-->

CAST 关注系统性因素是它特别适合发现由于复杂的组件相互作用而出现的缺陷的原因。因为事后复盘经常追踪一连串事件，所以很少识别 CAST 设计用来发现的顶级系统因素。

<!-- English original
The CAST analysis of the misnamed cities identified several systemic factors, with environmental changes being the most critical.
-->

CAST 对误名城市的分析确定了几个系统性因素，其中环境变化最为关键。

<!-- English original
Incidents often happen after a change. In this case, the primary systemic factor was an unplanned, gradual increase in the size of the external datasets the team received over several years. As the datasets grew, the control structure that had previously handled them effectively migrated to a higher-risk state, gradually rendering all the existing controls less effective and causing ripple effects across the entire system. [Figure 12-10](#ref-ch12_fig10) illustrates this effect.
-->

事件经常在变化后发生。在这种情况下，主要系统因素是，团队几年来收到的外部数据集规模在无计划的情况下逐步增加。随着数据集的不断增长，之前处理过它们的控制结构有效地迁移到风险较高的状态，逐渐使所有现有的控制效果降低，并在整个系统造成连锁效应。[图 12-10](#ref-ch12_fig10) 说明这种效果。

<!-- English original
<a id="ref-ch12_fig10"></a>
![Diagram showing how increased dataset sizes lead to data problems and ineffective import policies, impacting the dataset import team, geospatial data specialists, and engineering, with connections to a maps database.](assets/sre2_1210.png)
-->

<a id="ref-ch12_fig10"></a>
![图表显示数据集大小的增加如何导致数据问题和无效的导入政策，影响数据集导入团队、地理空间数据专家和工程，并与地图数据库连接。](assets/sre2_1210.png)

<!-- English original
**Figure 12-10. How a gradual environmental change (the increase in dataset sizes) rendered the control structure less effective and allowed unsafe behavior to occur**
-->

**图 12-10. 环境的逐渐变化（数据集大小的增加）如何使控制结构变得不那么有效，并允许发生不安全的行为**

<!-- English original
Here are two examples of how the existing controls became ineffective:

- Growing datasets outpaced the geospatial data specialists’ import policies, which lacked clear sampling rules. The large US Census dataset could not be fully evaluated, leading to a departure from established procedures and a reliance on error-prone manual inspections.
- Outdated requirements for the geospatial data specialists’ evaluation tools meant they could not effectively handle growing datasets during import policy execution. Splitting the US Census data into state-level datasets resulted in a tool designed for large-scale regressions incorrectly classifying each as “small.” A “large” classification would have triggered a side-by-side evaluation, which could have detected the city name issues.
-->

以下是两个现行控制如何变得无效的例子：

- 不断增长的数据集超过了地理空间数据专家的进口政策，而这些政策缺乏明确的取样规则。大型 US 人口普查数据集无法得到充分评价，导致偏离既定程序，依赖容易出错的人工检查。
- 地理空间数据专家评价工具的要求已经过时，这意味着在进口政策执行期间，它们无法有效地处理日益增多的数据集。将 US 人口普查数据分为州级数据集，产生了一个工具，用于大规模回归，错误地将每个数据归为“小”类。“大”分类将引发一个并列评价，而这种评价本可以发现城市名称问题。

<!-- English original
Over time, the assumption that the system design could handle datasets of any size was proven invalid. To prevent control degradation, design assumptions must be continuously monitored and revisited as the system and its environment change.
-->

随着时间的推移，系统设计能够处理任何大小的数据集的假设被证明无效。为防止控制退化，设计假设必须随着系统及其环境的变化不断监控和重新审视。

<!-- English original
<a id="sec-26"></a>
-->

<a id="sec-26"></a>

<!-- English original
#### Step 5: Create an improvement plan
-->

#### 步骤 5：制定改进计划

<!-- English original
With a comprehensive understanding of the incident’s causal and systemic factors, the objective is to formulate recommendations for safe behavior at both the component and control structure levels. This approach provides several key benefits:

- All identified factors are addressed by the recommendations.
- Clear traceability is established from the implemented recommendations back to the causal and systemic factors.
- Recommendations can be prioritized based on the urgency of the factors they address or other criteria, such as cost.
-->

全面了解事件的因果和系统性因素，目标是为在组成部分和管制结构两级的安全行为提出建议。这种办法提供若干主要好处：

- 建议涉及所有已查明的因素。
- 从已执行的建议到因果因素和系统性因素，可以明确追溯。
- 可根据建议所涉及的因素的紧迫性或其他标准，如费用，确定建议的优先次序。

<!-- English original
To prevent a class of incidents caused by the increasing external dataset size, CAST recommendations focused on the entire dataset import system (the control structure) rather than individual behaviors. Therefore, the CAST recommendations were more numerous and impactful than the postmortem recommendations, and each could be traced back to the causal and systemic factors it addressed. The recommendations included:

- Redesign data import policy to manage increasing volumes using structured sampling based on churn/change rates, rather than random sampling. This requires establishing methods to determine these rates.
- Create individual probe alerts for frequently rendered map entities (not just cities) to provide rapid notifications of changes in otherwise stable data.
- Implement a policy to notify data providers (e.g., US Census Bureau) of incorrect data and recommend fixes. This, despite the initial cost, improves data quality and coverage for recurring imports like the US Census dataset, benefiting all <a id="ref-id1991"></a><a id="ref-id1992"></a>users of these public datasets.
-->

为了防止外部数据集大小越来越大导致的一类事件，CAST 建议侧重于整个数据集导入系统（控制结构）而不是个人行为。因此，CAST 项建议比事后复盘项建议更多，效果更大，而且每一项建议都可以追溯到它所涉及的因果因素和系统性因素。这些建议包括：

- 重新设计数据导入政策，以根据 churn/change 率，而不是随机抽样，采用结构化抽样管理不断增加的量。这就需要制定确定这些费率的方法。
- 为频繁渲染的地图实体（不仅仅是城市）创建单个探测器告警，以提供对原本稳定的数据变化的快速通知。
- 实施政策，将不正确的数据通知数据提供者（如 US 人口普查局），并提出纠正意见。尽管最初成本很高，但这种成本提高了数据质量，提高了 US 人口普查数据集等经常性进口的覆盖面，使这些公共数据集的所有<a id="ref-id1991"></a><a id="ref-id1992"></a>用户都受益。

<!-- English original
<a id="sec-27"></a>
-->

<a id="sec-27"></a>

<!-- English original
## Why Systems Theory and Safety Engineering Matters for SRE
-->

## 系统理论和安全工程对 SRE 的重要性

<!-- English original
As every SRE learns, we <a id="ref-id1993"></a><a id="ref-id1994"></a>are only as good as our last major incident. A corollary to this is that it is difficult to talk about the value of ensuring that nothing breaks. Successful SRE teams avoid purely reactive engagements. We don’t wait for things to happen before we do our jobs. At the same time, we have measures of reliability—for example, cumulative bad customer hours, or a count of the unique users that received an error during some time period—that provide a high-level view of system reliability from the user’s perspective. When we meet our goals for these measures of reliability, one of the hardest questions to answer is, “How do you know that you weren’t just lucky?” How can we connect the engineering work that SRE does back to the outcomes that the business cares about? As SREs, we are always happy to benefit from luck. But we also know that “hope is not a strategy.” We spend significant effort on careful and impactful engineering, designing our systems to prevent problems from ever reaching the user, and—where possible—to prevent problems from happening in the first place.
-->

正如每个人 SRE 所学，我们<a id="ref-id1993"></a><a id="ref-id1994"></a>只是和我们上次的重大事件一样好。由此得出的一个必然结果是，很难谈论确保任何事物都打破的价值。SRE 成功团队避免纯粹被动的接战。也不愿在工作前等待事情的发生。同时，我们也有可靠性的衡量标准——例如累积不良的客户时数，或计算在一段时间内收到错误的独特用户数——从用户的角度提供系统可靠性的高水平观点。当我们达到这些可靠性衡量标准的目标时，最难回答的问题之一是“你怎么知道你不仅仅是幸运的？ ”我们如何把工程工作 SRE 与企业所关心的结果联系起来？和 SRE 一样，我们总是很高兴从运气中获益。但我们也知道，“希望不是战略。” 我们花费大量精力进行谨慎和有影响的工程，设计我们的系统以防止问题永远到达用户手中，并尽可能防止问题首先发生。

<!-- English original
The practical challenge of safety engineering—or, if you like, “proactive reliability engineering”—in production systems is their massive complexity. By the time SREs are involved, the system is likely to have anywhere from tens to thousands of engineers working on all parts of it. The design is constantly being updated. The operational environment is changing and evolving. Products are launching, customers are using them in unexpected ways, and engineers are redeploying all of it as fast as possible.
-->

安全工程——或者，如果你喜欢的话，" 主动可靠性工程 " ——在生产系统中的实际挑战是其巨大的复杂性。到 SRE 参与的时候，系统很可能有从数万到数千名工程师在它的所有部分上下工作。设计不断更新。业务环境正在发生变化和演变。产品正在推出，客户在以意想不到的方式使用，工程师们也尽可能快地重新部署所有产品。

<!-- English original
<a id="sec-28"></a>
-->

<a id="sec-28"></a>

<!-- English original
### Why STPA?
-->

### 为什么选择 STPA？

<!-- English original
Imagine if you could travel to the future to explore the different kinds of incidents a system might experience, and then travel back to the present to prevent those failures. With a well-defined set of possible failure scenarios, you could redesign the system to eliminate most of them. The ones that remained would likely be unavoidable, due to conditions outside your control, but you would be able to design effective mitigations to limit the harm they might cause, along with feedback channels that would help humans and automation recognize exactly what mitigations were needed in context. You could ensure that if the system did start to fail in some way, all the subsequent actions would be designed to minimize the fallout from that failure. You would know exactly what to monitor, which alerts should fire and at what thresholds, and which tests to run to verify assumptions about how the system should behave.
-->

想象一下，如果你可以去未来探索一个系统可能经历的不同种类的事件，然后回到现在去防止这些失败。有了一套定义明确的可能失败的情景，你可以重新设计系统，以消灭大部分的失败。剩下的那些可能无法避免，因为你无法控制的情况，但你将能够设计有效的缓解措施，限制其可能造成的伤害，同时提供反馈渠道，帮助人类和自动化人员确切地认识到在背景方面需要何种缓解措施。你可以确保如果系统真的以某种方式开始失败，那么所有随后的行动都将被设计为最大限度地减少这种失败的后果。确切的说，你知道应该监控什么，哪些告警应该开火，哪些阈值，哪些测试可以运行来验证关于系统应如何操作的假设。

<!-- English original
All that may sound like impossible science fiction. It is, however, close to what you get from a thorough <a id="ref-haza_stpa_advs"></a><a id="ref-stpa_advant"></a>hazard analysis with STPA. While no method is perfect, we’ve seen that STPA can identify significantly more system flaws than other methods—especially those involving complex system interactions.
-->

所有那些听起来像是不可能的科幻小说然而，它与你从一次彻底的<a id="ref-haza_stpa_advs"></a><a id="ref-stpa_advant"></a> 危险分析中得到的 STPA 接近。虽然没有方法是完美的，但我们已经看到 STPA 能够比其他方法——尤其是那些涉及复杂系统相互作用的方法——发现更多的系统缺陷。

<!-- English original
Hazard analysis fills gaps that exist in the other techniques that SREs use to engineer reliability into the system. It is a useful complement to these techniques, not a replacement for them. In fact, using them in combination is immensely powerful. Take Disaster Resilience Testing<a id="ref-id1995"></a> (see [“Training and Development”](10-Incident-Management-and-On-Call.md#ref-ch10_training_and_practice)), for example. A well-designed test provides actionable information about how a system responds when failures occur. SREs can see the repercussions of a violated assumption like “the database will always be available” or “the system will fail open when the quota manager is down.”
-->

危害分析填补了 SRE 用于将可靠性工程引入系统的其他技术中存在的空白。这是对这些技术的有益补充，而不是替代。事实上，综合使用这些技术是极为有力的。采取灾难韧性测试<a id="ref-id1995"></a>（参见[“培训和发展”](10-incident-management-and-on-call.md#ref-ch10_training_and_practice)），例如。设计良好的测试提供了系统在出现故障时如何反应的可操作信息。SRE 可以看到违反假设的后果，如“数据库将永远可用”或“配额管理者倒闭后系统将无法打开”。

<!-- English original
The first limitation on DiRT test effectiveness is our imagination. Coming up with testable scenarios and knowing which ones to execute is more art than science. We often realize that a test would be useful in the aftermath of a bad incident—one in which our assumptions about how the system should behave were violated in a way that maximized surprise. Of course, the old maxim that “the best time to run a DiRT test is before the incident happens, and the next best time is right now” holds true. However, using a hazard analysis technique like STPA will *uncover the assumptions in the system design* and give you all the information you need to design and execute a DiRT test without the incident actually occurring. STPA produces the details you need to execute complex sequences of actions that could lead to failures, including multistep actions, coordination between multiple controllers, feedback-driven initiation, and *n*th-order indirect effects. This rich dataset replaces the open-ended imagination process in DiRT test design with something more rigorous and comprehensive.
-->

DIRT 测试有效性的第一个限制就是我们的想象力。接下来是可验证的情景以及知道哪些是执行的更多的艺术而不是科学。我们经常认识到，在一次坏事件之后，一个测试是有用的——在这个事件中，我们对系统应如何行事的假设被违反，其方式会给人带来最大的惊喜。当然，“进行 DIRT 测试的最佳时机是事件发生之前，而下一个最佳时机是现在”这一老道理是真实的。然而，使用像 STPA 这样的危险分析技术，将会*发现系统设计中的假设*，并给你所有你需要的信息，以便在没有实际发生事故的情况下设计和实施 DIRT 测试。STPA 产生你需要执行可能导致失败的复杂动作序列的细节，包括多步骤动作，多控制器之间的协调，反馈驱动启动，以及*n 时*th 顺序间接效应。这个丰富的数据集用更严格和全面的东西取代了 DIRT 测试设计中开放式的想象过程。

<!-- English original
Another reason to add hazard analysis to the SRE discipline is that most other techniques can be applied only after a system has been built (or at least after the development process). There is no way to DiRT test a design document or to run fault injection on a design. In contrast, we can run STPA on a design that exists on paper, modeling the system as a control structure and looking for unsafe behavior just as we would in a fully implemented system.
-->

将危害分析添加到 SRE 学科的另一个原因是，大多数其他技术只能在系统建成（或至少是在开发过程之后）后才能应用。无法测试设计文件或对设计进行故障注入。相比之下，我们可以运行 STPA 在一个纸面上存在的设计上，将系统模拟为一个控制结构，并像我们完全执行的系统那样寻找不安全的行为。

<!-- English original
The cost-effectiveness<a id="ref-id1996"></a> of catching problems during the design phase is obvious and well supported in the data. The cost of identifying and fixing a design flaw in the operational phase of a project—when the system is already running in production—is orders of magnitude higher than during the requirements or design phases. For example, a flaw that might take a team of engineers a full month to understand, fix, and deploy in a production system might take just one engineer one afternoon to fix in a design document. However, SRE has few tools that can be applied to design documents, aside from relying on experience to spot problems.

> **Replicating the Ability to Find Issues in Design Documents**
>
> A Googler relates this story:
>
> > As lead of a Google Docs SRE team, I worked with a senior engineer who had incredible foresight with designs. Whenever a team had a large new design, they would ask this person to be included in the review process. Without fail, the engineer would spot some significant weakness in the design. They could see when a requirement had been missed, or when the design would fail in a way that thwarted easy mitigation. This skill was valuable and much sought after, and the engineer was constantly asked to teach the skill to other SREs. They tried again and again, in design doc reading clubs and trainings. In the end, no one could come close. STPA, on the other hand, is something that anyone can learn. It’s a repeatable method that can be taught and replicated across an entire organization. At Google, we’ve found that after we teach engineers how to do STPA, they use systems thinking to spot design issues even when they aren’t doing a formal analysis.
-->

设计阶段的捕捉问题的成本效益<a id="ref-id1996"></a>是显而易见的，数据也得到了很好的支持。在项目运行阶段——当系统已经在生产时——查明和确定设计缺陷的费用比要求或设计阶段的金额要高。例如，一个缺陷可能要一组工程师一个月才能理解、修复和部署在生产系统中，而一个缺陷可能只需要一个工程师下午就可以在设计文件中修复。然而，SRE 除了依靠经验发现问题之外，几乎没有工具可以应用于设计文件。

> **复制设计文档中的问题查找能力**
>
> 博客亦提到：
>
> > 作为 Google Docs SRE 团队的领头人，我与一位拥有令人难以置信的远见的设计的高级工程师合作。当一个团队有了新的大型设计时，他们会要求这个人参与审查过程。工程师不会失败，就会发现设计中存在一些重大缺陷。他们可以看到，何时没有达到要求，或者设计失败的方式会妨碍缓解。这一技能是有价值的，之后也有很多追求，工程师不断被要求将技能传授给其他人 SRE。他们一次又一次尝试，在设计博士阅读俱乐部和培训中。最终，没有人能接近。STPA，另一方面，这是任何人都能学习的东西。这是一种可以反复学习的方法，时 Google 教授工程师如何做后，STPA 即便没有进行正式分析，

<!-- English original
Another aspect of most SRE techniques that’s so obvious it’s easy to miss is that traditional techniques *all start with a failure*. Wheel of Misfortune trainings, fault injection, DiRT tests—these all start with something that fails or is in an abnormal state. This is so obvious that it hardly seems worth pointing out. However, if we really want to anticipate all the ways a system can fail, we have to include scenarios where no component fails but the system still can’t meet its goals. This is exactly how the Google Maps incident played out. No one component failure led to the problem—the people making the update followed established procedure, and the software ran as normal, but the incident occurred anyway. A good top-down hazard analysis technique like STPA can identify cases where components work as designed but interact in a way that results in a loss.
-->

大部分 SRE 技术的另一个方面是传统技术*全部从失败开始*，错误的轮子训练、错注、DIRT 测试-这些都从失败或异常状态的东西开始。这很明显，似乎不值得指出。系统无法实现目标。未来，Google 地图事件就是这样发生的没有哪个组件故障导致问题——更新的人遵循既定程序，软件运行正常，但事件无论如何都会发生。一种良好的自上而下的危险分析技术，如 STPA 可以识别组件在设计上起作用但相互作用的方式导致损失的情况。

<!-- English original
Finally, SREs need techniques to analyze <a id="ref-humact_hazana"></a>human actions. Humans are some of the most complex components in a system. As designers, we often try to push them out to the margins. It’s common to see an action item in a postmortem to replace a human’s manual action with automation. However, we have not fully removed humans from the loop in any of our system designs—at least, not yet! In mature production systems where we’ve gone through many years of automating manual interventions, the remaining human actions are all either highly abstracted (e.g., an engineer makes a tiny change to a high-level configuration, which gets transformed and expanded into a complex sequence of actions taken across the system) or exceptional (e.g., the system is in an abnormal state, and we involve humans to restore system function). In both cases, we put the humans under immense pressure:

- In the normal case (changing the high-level configuration), we ask people to reason about complex *n*th-order effects stemming from seemingly trivial changes. The system design has everything to do with how successful their actions will be.
- In the exceptional case (humans must fix an abnormal system state), we ask them to think fast about how to restore the system. Again, the system design will have everything to do with how successful they are.
-->

最后，SRE 需要技术来分析<a id="ref-humact_hazana"></a>人类行动。人类是系统最复杂的部分之一。作为设计师我们经常试图把他们推到边缘通常在事后复盘中看到动作项目，用自动化代替人类的人工动作。但是，我们还没有完全把人类从任何系统设计中的循环中移除——至少还没有！在成熟的生产系统中，我们经过多年的人工干预自动化，剩下的人类行动要么都是高度抽象的（例如工程师对高层次的配置做了微小的改变，而高层次的配置被转化和扩展成整个系统采取的复杂系列行动），要么是异常的（例如系统处于异常状态，我们让人类参与恢复系统功能）。在这两种情况下，我们都会给人类带来巨大的压力：

- 通常情况下（改变高层配置），我们要求人们对复杂*n 时* 由看似微不足道的改变产生的 th-order 效应进行理性分析。系统设计与他们的行动会有多成功有关。
- 在例外的情况下（人类必须修复一个异常的系统状态），我们请他们快速思考如何恢复系统。系统设计同样会和它们的成功程度有关系。

<!-- English original
We know observability is a key part of <a id="ref-id1998"></a>good system design. What remains difficult is determining exactly what a human needs to know to operate the system safely. With STPA, we can methodically explore what people need to know about the state of the system in order to make safe decisions.

> **What “Obvious” Questions Don’t Get Asked?**
>
> We used STPA to analyze a design involving a significant change to Google’s Remote Procedure Call (RPC) <a id="ref-id2001"></a>system. The change had not yet been implemented. One of the goals of the new design was to allow interoperability between all language runtimes, and between separate internal production environments. Early in the analysis, we came up with a key question: “What should happen if the system is in a state where it can’t maintain interoperability?” Perhaps a change to one of the runtime libraries or a networking change leads to some part of the interoperable mesh getting cut off. The design didn’t address this state. Continuing the STPA process, we raised the question of what observability channels and hedging actions needed to exist to restore full interoperability. While it might seem obvious now, as you’re reading about it, this question had not previously been asked in the design process.
-->

我们知道可观测性是<a id="ref-id1998"></a>系统设计良好的关键部分。仍然难以确定的是，人类需要知道什么才能安全地操作该系统。有了 STPA，我们可以有条不紊地探索人们需要了解的系统状态，以便做出安全的决定。

> **为何“显然”问题不被问及？**
>
> 我们用 STPA 分析一个设计，其中涉及对 Google 的远程程序调用（RPC）<a id="ref-id2001"></a>系统的重大修改。这一变化尚未实施。新设计的目标之一是允许所有语言运行时间之间以及独立的内部之间互操作性生产环境。在分析初期，我们提出了一个关键问题：“如果系统处于无法维持互操作性的状态，那么会发生什么？ ”也许，一个运行时的库或网络的改变会导致一些互操作网格被切断。设计没有针对这个状态。继续 STPA 进程，我们提出了一个问题，即需要存在哪些可观测性渠道和对冲请求行动，以恢复完全的互操作性。这个问题在设计过程中从未提出。

<!-- English original
STPA makes problems so obvious that they often seem like they would have been trivial to find without it. Yet we know from hard-earned production experience that we deploy <a id="ref-id2002"></a><a id="ref-id2003"></a>systems every day where the obvious questions haven’t been asked.
-->

STPA 使问题变得如此明显，以至于往往似乎没有它就微不足道了。却从辛勤生产经验中得知，每天在人们尚未提出明显问题的系统上部署<a id="ref-id2002"></a><a id="ref-id2003"></a>。

<!-- English original
<a id="sec-29"></a>
-->

<a id="sec-29"></a>

<!-- English original
### Why CAST?
-->

### 为什么选择 CAST？

<!-- English original
While retrospective<a id="ref-castadvant"></a><a id="ref-accana_cast_advant"></a> CAST is proven in traditional safety-critical industries for maximizing learning after major incidents, applying it to our extremely complex software systems was initially challenging. At the time of our internal evaluation, there was little external literature regarding its application to software-intensive systems. This left us without tailored guidance, despite the successful applications in other domains.
-->

虽然在传统的安全关键行业中证明在重大事件后最大限度地学习<a id="ref-castadvant"></a> <a id="ref-accana_cast_advant"></a> CAST，但将它应用于我们极其复杂的软件系统最初是具有挑战性的。在我们进行内部评价时，关于将其应用于软件密集型系统，几乎没有外部文献。尽管在其他领域应用成功，但这使得我们没有有针对性的指导。

<!-- English original
However, after gaining experience using CAST to analyze several incidents, we’ve concluded the method is well suited to uncovering the causal factors underlying unexpected behavior in complex software systems like ours. The findings of CAST are consistently more complete than those of traditional postmortems due to two fundamental differences.
-->

然而，在获得经验后，CAST 分析几起事件，我们的结论是，这种方法非常适合发现造成意外行为的因果，CAST 的发现始终比传统事后复盘的发现更为完整，因为存在两个根本的区别。

<!-- English original
First, traditional postmortems based on linear causality result in a superficial analysis focused on event chains and root causes. CAST, which is based on the underlying STAMP causality model, moves beyond this to examine the causal and systemic factors that shaped the decisions and led to those events.
-->

首先，传统事后复盘基于线性因果关系，导致以事件链和根本原因为重点的肤浅分析。CAST，基于基础 STAMP 因果关系模型，超越了这个范围，去研究决定和导致这些事件的因果关系和系统性因素。

<!-- English original
Second, because of the focus on systemic factors, CAST-driven improvement plans directly reflect the systemic and organizational nature of the findings. It’s common to see recommendations that address decision making at the top of the control structure—the high-level design and policy decisions made by management and leadership, which provide the greatest leverage for controlling the system behavior. Examples of these may include:

- Completely overhauling an internal process. For example, the misnamed cities incident required a full redesign of the existing dataset evaluation process. Other examples include overhauling the end-to-end development lifecycle, improving how SRE and product development teams work together, or revising the hiring rubric.
- Restaffing and clarification of team responsibilities. For example, CAST sometimes reveals that responsibilities were misaligned or inadequately fulfilled following a previous internal restructuring.
- Measuring the impact and completeness of post-incident improvement plans across the company. For example, you might want to measure whether improvements are actually implemented and whether they are effective.
-->

第二，由于注重系统性因素，CAST-驱动的改进计划直接反映了调查结果的系统性和组织性。通常可以看到一些建议，解决控制结构的高层决策问题，管理层和领导阶层做出的高级别设计和政策决定，这方面的例子可包括：

- 彻底整顿内部程序例如，误名城市事件要求全面重新设计现有数据集评价程序。其他例子包括彻底修改端到端开发生命周期，改进 SRE 和产品开发团队合作的方式，或修改雇用标题。
- 重新配置和明确团队责任。例如，CAST 有时会揭示，在之前的内部重组后，责任被错配或未得到充分履行。
- 衡量公司内事故后改进计划的影响和完整性。例如，你不妨衡量改进是否实际得到实施，以及是否有效。

<!-- English original
In contrast, traditional postmortems based on linear causality often produce recommendations focused narrowly on treating the symptoms of individual events. While these localized improvements are necessary, they are insufficient on their own because they fail to address the underlying systemic factors. Examples of such postmortem recommendations typically include:

- Adding missing tests to prevent bug reintroduction—but what about the development practices that allowed the bug in the first place?
- Transferring on-call support to a new team to ensure service availability response—but what about the company-level support model that allows understaffed teams to inherit business-critical services?
- Fixing the performance regression that increased API latency—but what about the production readiness evaluation that fails to enforce performance targets for a public API launch?
-->

相比之下，传统事后复盘基于线性因果关系往往产生一些建议，狭隘地侧重于治疗个别事件的症状。虽然这些局部性改进是必要的，但它们本身是不够的，因为它们未能解决潜在的系统性因素。事后复盘 此类建议的例子通常包括：

- 添加缺失的测试来防止错误的重新引入- 但允许错误的开发做法呢？
- 将值班 支持转移到一个新的团队，以确保服务可用性 回应——但公司级支持模式如何，允许人员不足的团队继承业务关键服务？
- 修正增加 API 延迟的性能回归——但是未能强制实施公开发布的性能指标的生产准备状态评价呢 API？

<!-- English original
Incident postmortems allow you to inspect the spills and shattered glass on the table’s surface. The focus is on cleaning up the mess (fixing the events) and applying a fresh protective coat to that specific area, hoping the same mess won’t happen again.
-->

事件事后复盘允许您检查桌子表面的溢出和碎碎玻璃。重点是清理混乱（修复事件），并给特定地区穿上新的防护衣，希望同样的混乱不会再发生。

<!-- English original
CAST not only notes the spills and shattered glass of the surface, but it also forces you to look under the table and examine its structural foundation. CAST asks: “Why is the table wobbly? Why were the supporting legs (the control structure) misaligned? Why did we design a table where spills were inevitable?”
-->

CAST 不仅注意到表面的溢出和碎碎的玻璃，而且还迫使你查看桌子下面，检查其结构基础。CAST 问道："桌子为什么摇摆？为什么支撑腿（控制结构）的排列不正确？为什么我们设计一个不可避免溢出之处的桌子？”

<!-- English original
In short: postmortems often <a id="ref-id2004"></a><a id="ref-id2005"></a>only fix the symptoms of a wobbly table; CAST ensures a better design for the next table.
-->

简言之：事后复盘经常<a id="ref-id2004"></a><a id="ref-id2005"></a>只修补摇摆的表的症状；CAST 确保下一张表的更好设计。

<!-- English original
<a id="sec-30"></a>
-->

<a id="sec-30"></a>

<!-- English original
### Contrasting Traditional SRE Methods with STPA/CAST
-->

### 传统 SRE 方法与 STPA、CAST 的对比

<!-- English original
To conclude <a id="ref-id2006"></a><a id="ref-id2007"></a><a id="ref-id2008"></a>this section, [Table 12-3](#ref-ch12_table_03) summarizes, based on our experience, how safety engineering, STPA, and CAST differ from traditional SRE methods.
-->

最后<a id="ref-id2006"></a><a id="ref-id2007"></a><a id="ref-id2008"></a> 本节[表 12-3](#ref-ch12_table_03)根据我们的经验，总结了安全工程，STPA，CAST 与传统 SRE 方法的区别。

<!-- English original
<a id="ref-ch12_table_03"></a>
-->

<a id="ref-ch12_table_03"></a>

<!-- English original
**Table 12-3. Traditional SRE methods versus safety engineering (STPA/CAST)**

| **Traditional SRE methods** | **Safety engineering (STPA/CAST)** |
| --- | --- |
| Incidents are inevitable—invest in monitoring, tooling, and training to quickly detect and mitigate incidents when they happen. | Anticipate incidents by using STPA to identify system flaws, then prioritize and fix the worst flaws before they can cause incidents. |
| Do postmortems and follow up on the findings—often, we are “treating the symptoms” (reactive). | Look at the system as a whole, and identify and fix the causal factors that could lead to an incident before it happens (proactive). |
| Design systems according to tried and true best practices and production principles, which we know from experience reduce incidents. | Perform hazard analysis on designs and identify missing requirements/gaps that must be addressed to ensure safe system behavior. |
| Identify problems from the bottom up, using discrete events to identify the general class of problem across a system. | Identify problems from the top down, starting with what must be true for the system to operate correctly and finding all aspects of system behavior where this is not the case. |
| Address all the root causes identified in the postmortem—hopefully, this is sufficient to prevent recurrences of the incident. | Apply CAST to identify the causal factors and systemic factors that contributed to the decisions made in the incident—addressing those factors will prevent whole classes of incidents. |
| A blameless postmortem culture establishes psychological safety and thus maximizes learning. | Implement an *effective* postmortem culture that is both blameless and analytical—don’t judge individuals for their actions, and use CAST to identify the factors that influenced their decisions. |
-->

**表 12-3. 传统 SRE 方法与安全工程 （STPA/CAST）**

| **传统方法 SRE** | **安全工程 （STPA / CAST）。** |
| --- | --- |
| 事件是不可避免的——投资于监控、工具化和培训，以便在发生事件时迅速发现和减轻事件。 | 预言事件通过使用 STPA 识别系统缺陷，然后在引发事件之前优先处理和纠正最糟糕的缺陷。 |
| 做事后复盘，并跟踪调查结果——我们通常在“治疗症状”（反应）。 | 将整个系统看一看，找出并解决可能导致事故发生前的因果关系（主动）。 |
| 根据经过考验和真正的最佳做法和生产原则设计系统，我们从经验中知道，这些系统减少了事故。 | 对设计进行危险分析，并找出必须处理的缺失要求/差距，以确保系统行为安全。 |
| 从下到上找出问题，利用离散事件来识别整个系统的一般问题类别。 | 从上到下地找出问题，从系统正确运行必须真实开始，在情况并非如此的地方找出系统行为的各个方面。 |
| 处理事后复盘中所有确认的根本原因——希望这足以防止事件再次发生。 | 应用 CAST 来确认促成事件所作决定的因果因素和系统性因素——处理这些因素将防止整个各类事件。 |
| 无责复盘文化建立心理安全感，从而最大限度地提高学习水平。 | 实施*有效* 事后复盘文化，既无责又无分析，不要对个人的行为进行评判，并使用 CAST 来确定影响其决定的因素。 |

<!-- English original
<a id="sec-31"></a>
-->

<a id="sec-31"></a>

<!-- English original
## Driving Adoption of STPA and CAST
-->

## 推动 STPA 和 CAST 的应用

<!-- English original
In this section, we present some lessons we’ve learned as we have introduced forward-looking STPA and retrospective CAST to Google SREs. More than just introducing techniques, this involves a fundamental shift to systems thinking that, in many cases, changes how engineers look at a production system or design—even if they only participate in a single analysis.
-->

本文介绍我们所汲取的一些教训，STPA 和回顾 CAST 改为：GoogleSRE。这不仅仅是引进技术，而是从根本上转向系统，认为在许多情况下，工程师们会改变对生产系统或设计的看法，即使他们只参与一次分析。

<!-- English original
<a id="sec-32"></a>
-->

<a id="sec-32"></a>

<!-- English original
### Introducing STPA to Your Organization
-->

### 在组织中引入 STPA

<!-- English original
Google has <a id="ref-id2009"></a>seen significant benefit from applying STPA, even in a limited capacity. The Google Maps analysis after the incident in Japan is one of many success stories. Since introducing STPA at Google, we’ve worked to increase awareness, build training, find sponsors, and convince people that it is an effective tool for proactively anticipating software incidents, with high return on investment. We’ve also learned about challenges and effective strategies for STPA adoption from proponents in other industries and academia.
-->

Google 已经<a id="ref-id2009"></a>应用可带来重大利益 STPA，即使以有限的能力。Google 日本事件后地图分析是众多成功故事之一。介绍以来 STPA 时间 Google 并说服人们，认为这是一个有效的工具，以主动预测软件事件，也从其他行业及学术界的支持者那里了解到有关 STPA 收养的挑战与有效战略。

<!-- English original
One of the biggest challenges with pitching STPA to your organization is that its value is not immediately clear or easy to grasp. The value of STPA is diverse and nuanced—it includes the new perspective gained from systems thinking, a new way to model software systems that enables deeper understanding, a method to thoroughly explore the space of unknown unknowns, and more. For someone involved in making decisions about resources and funding who sees many project proposals in a given planning period, a 15-minute pitch on STPA might initially make it sound like a miracle cure, leading to skepticism. We have encountered many industry stories of STPA advocates working for years to convince their organizations to adopt it—this is not an isolated challenge.
-->

投球对贵组织的最大挑战之一 STPA 是其价值不是立即明确或容易把握。STPA 的价值是多样的，细微的——它包括从系统思维中获得的新视角，一种能够使更深刻理解的软件系统模型化的新方式，一种彻底探索未知未知的空间的方法，等等。对于参与决定资源和资金的人来说，如果在某个规划期间看到许多项目提案，那么在 STPA 上投 15 分钟的投球，一开始可能会使它听起来像奇迹般的治愈，导致怀疑。我们曾遇到许多行业故事 STPA 多年来为说服其组织采纳这些故事而努力的倡导者，这不是一个孤立的挑战。

<!-- English original
Starting from <a id="ref-stpa_intorg_cst"></a>the top, one crucial selling point for adopting STPA is the immense return on investment achieved by applying it during the design phase. Leaders universally recognize that learning from incidents is inherently expensive, with costs manifesting in two ways: the direct impact cost (lost revenue, damaged customer trust, regulatory exposure) and the often more significant opportunity cost as engineering bandwidth is diverted from feature development to implementing postmortem remediation tasks. This illustrates the hidden cost of incidents: the cost of design flaws increases exponentially over time. [Figure 12-11](#ref-ch12_fig11) visually confirms this principle, demonstrating qualitatively how the opportunity cost of fixes increases as flaw discovery shifts later in the development cycle.
-->

从<a id="ref-stpa_intorg_cst"></a>顶部，一个关键的销售点收养 STPA 是指在设计阶段应用它而实现的巨大投资回报。领导人普遍认识到，从事故中学习本身成本高昂，成本表现在两个方面：直接冲击成本（损失收入，受损客户信任，监管风险）和随着工程带宽从特性开发转向实施事后复盘补救任务，往往更为重大的机会成本。这说明事故的隐性成本：设计缺陷的成本随时间推移而成指数增长。[图 12-11](#ref-ch12_fig11) 视觉上确认了这一原则，从质的方面证明了修复的机会成本如何随着开发周期后期缺陷发现的转变而增加。

<!-- English original
<a id="ref-ch12_fig11"></a>
![Diagram illustrating how the cost and complexity of fixing design flaws increase as they are discovered later in the development cycle, emphasizing higher opportunity costs in production.](assets/sre2_1211.png)
-->

<a id="ref-ch12_fig11"></a>
![图表说明在开发周期晚些时候发现设计缺陷时，修复缺陷的成本和复杂性如何增加，强调生产机会成本较高。](assets/sre2_1211.png)

<!-- English original
**Figure 12-11. The hidden cost of incidents (coarse approximation, adapted for Google from John Thomas’s “System Safety and STPA” class materials \[2021\] based on data from the 2018 SEI report “ROI Analysis of the System Architecture Virtual Integration Initiative”)**
-->

**图 12-11　事件的隐性成本（粗略估算。根据 John Thomas 的“系统安全与 STPA”课程材料\[2021 年\]，结合 Google 的情况改编。数据源自 SEI 于 2018 年发布的《系统架构虚拟集成计划投资回报率分析》报告。）**

<!-- English original
So here’s the challenge: if a postmortem teaches us where we have gaps or flaws in our system design, can we move that learning earlier in the product lifecycle so that it happens at the cheapest possible point? Or at the very least, can we move the learning up so that it occurs before an outage happens, allowing us to avoid the crisis engineering mode?
-->

因此，我们面临的挑战是：如果一个事后复盘告诉我们我们的系统设计存在漏洞或缺陷，我们能否在产品生命周期中更早地将学习移到最便宜的地方？或者至少，我们能否把学习推向上，让它在服务中断发生之前发生，从而使我们能够避免危机工程模式？

<!-- English original
By leveraging STPA to anticipate incidents during the design phase, we minimize opportunity cost—a concept illustrated qualitatively in [Figure 12-12](#ref-ch12_fig12). We can demonstrate to leaders that the marginal investment in applying STPA during design (slightly increased opportunity cost) yields a substantial ROI over time. By preemptively preventing future incident costs, we ensure engineering resources (otherwise spent on postmortem fixes) are immediately redirected to core feature development. In the end, STPA allows us to <a id="ref-id2010"></a>trade fewer incidents for more features.
-->

通过利用 STPA 来预测设计阶段的事故，我们最大限度地降低机会成本——这一概念在[图 12-12](#ref-ch12_fig12)中得到了定性说明。我们可以向领导人证明，设计期间对应用的边际投资 STPA（略微增加的机会成本）在一段时间内会产生可观的 ROI。通过先发制人地防止未来事故成本，我们确保工程资源（另作选择用于事后复盘修复）立即被重新用于核心特征开发。最后 STPA 让我们可以<a id="ref-id2010"></a>少交换事件，以获得更多的特色。

<!-- English original
<a id="ref-ch12_fig12"></a>
![Diagram illustrating how STPA shifts the discovery of design flaws to earlier stages in the software lifecycle, reducing the opportunity cost of production fixes.](assets/sre2_1212.png)
-->

<a id="ref-ch12_fig12"></a>
![图表说明 STPA 如何将发现的设计缺陷转移到软件生命周期的早期阶段，降低了生产修复的机会成本。](assets/sre2_1212.png)

<!-- English original
**Figure 12-12. By shifting design flaw discovery to the earliest stages of the software lifecycle, STPA minimizes the opportunity cost of production fixes**
-->

**图 12-12. 通过将设计缺陷发现转移到软件生命周期的最初阶段，STPA 将生产成本的修复降到最低**

<!-- English original
In our <a id="ref-id2011"></a>experience, we’ve also achieved success from the bottom up: working with individual contributors who see the value of STPA, are willing to try it out, and later promote its effectiveness to their peers and managers. Rather than pitching STPA and trying to explain how it works, we’ve had more success presenting a successful analysis and a significant finding that nobody had discovered previously. After the impact of this presentation, we then add, “By the way, we found this using a new technique that’s really good at anticipating incidents due to complex system interactions.” As more teams hear about STPA and run successful analyses, and the demand for STPA grows, it becomes easier to find sponsors. As you start introducing STPA to your organization, identify the innovators—people who immediately see value and potential, and want to learn more or try it out on their own systems.
-->

在我们<a id="ref-id2011"></a>与那些认为自己有价值的个人贡献者合作，STPA，愿意尝试，后来又向同行和管理人员推广其效力。而非投出 STPA，以及试图解释它是如何运作的，我们取得了更多的成功，提出了成功的分析和一个重大的结论，在这次演讲的影响之后，我们接着补充一句，“顺便说一句，我们发现这使用了一种新技术，这种技术在预测复杂系统互动导致的事件方面非常出色。”随着更多团队听到 STPA 并进行成功的分析，对 STPA 的需求也有所增加，找到赞助商变得更容易。当你开始将 STPA 引入你的组织时，找出创新者—— 立即看到价值和潜力的人，想要学习更多，或者尝试用自己的系统。

<!-- English original
As you talk to others about STPA, you’ll encounter people who have heard or read something about why it doesn’t work or is impractical. While there is certainly a learning curve and it takes effort to learn how to apply STPA successfully to software systems, you’ll also encounter some common misconceptions, and it helps to have some context when you hear these arguments. Importantly, many of these misconceptions are based on truths *in other industries*. Companies that design safety-critical systems, such as aircraft or manufacturing equipment, are often required by law to perform extensive safety engineering and fault analysis. These companies can afford to, for example, spend a year exhaustively analyzing and certifying an aircraft that will then be in service for many years. In contrast, the software industry is notorious for its fast pace of feature development and releases. The good news is that those of us in the software industry can still achieve tremendous benefit from applying STPA, even in a reduced fashion. With this background in mind, we present several<a id="ref-stpa_intorg_misconcpt"></a> misconceptions and their associated clarifications:
-->

也有人会听到或读到一些关于为何 STPA 不可行或不切实际的讯息。学习曲线当然存在，学习如何成功应用 STPA 软件系统需要努力，重要的是，这些误解中有许多是基于真理*其他行业*。设计安全关键系统如飞机或制造设备的公司，往往被法律要求进行广泛的安全工程和故障分析。例如，这些公司可以花费一年的时间，详尽地分析和认证飞机，然后该飞机将使用多年。相比之下，软件产业因其快速的特色开发和发布而臭名昭著。好消息是，我们软件行业的人仍然能够从应用中获得巨大的好处 STPA，即使以减速的方式实现。考虑到这一背景，我们提出若干<a id="ref-stpa_intorg_misconcpt"></a>项误解及其相关的澄清：

<!-- English original
**Misconception: An STPA project requires weeks or months of investment from many engineers.**
-->

**误解：一个 STPA 项目需要许多工程师的几周或几个月的投资。**

<!-- English original
This misconception likely comes from STPA’s original application to safety-critical systems, such as in the aerospace and nuclear power industries. In these industries, where design flaws can lead to loss of life, there are strict requirements for safety analysis, and months of exhaustive analysis are justified. Outside of these requirements, the duration of an STPA project is primarily governed by scope and SME availability. For noncritical software and human systems, you can reduce the time required to run STPA by narrowing the scope of the analysis—for example, by prioritizing only the most critical UCAs. At Google, thanks to investment in training a few STPA experts and increased efficiency through experience, we have successfully completed limited-scope STPAs in less than a week, with only one or two SMEs.
-->

这种误解可能来自 STPA 最初对安全关键系统的应用，例如在航空航天和核动力工业中。在这些行业，设计缺陷可能导致人员伤亡，因此严格要求进行安全分析，几个月的详尽分析是合理的。除这些要求外，STPA 项目的期限主要受范围管辖，SME 可用性。对于非临界软件和人机系统，可以通过缩小分析范围——例如，只优先处理最关键者 UCAs——来缩短运行所需的时间 STPA。Google，由于对培养少数 STPA 专家的投资，并通过经验提高了效率，我们成功完成了有限范围 STPAs，不到一周，只有一两个 SMEs。

<!-- English original
**Misconception: STPA does not identify novel design flaws.**
-->

**误解：STPA 没有识别新颖设计缺陷。**

<!-- English original
When we run STPA, domain experts outside the analysis often look at the results and say that the identified design flaws are obvious. This is another example of hindsight bias. Our experience shows that when SMEs participate in STPA and model their systems using control–feedback loops, they frequently find design problems that were previously unknown. This method is effective for two main reasons. First, it shifts the focus from data flow (what the system does to achieve its goals) to inadequate control (what the system is not doing to prevent incidents). This is a helpful contrast to traditional analyses that focus only on how data moves through the system. Second, STPA allows for the analysis of interactions between *people* and software, in contrast to traditional analyses that focus on just the software parts. These human factors analyses are a significant source of novel design flaw discoveries.
-->

当我们运行 STPA 时，分析以外的域专家经常查看结果，并说所发现的设计缺陷是显而易见的。这是后视偏偏的另一例。我们的经验表明，当 SMEs 参与 STPA 并使用控制-反馈循环模拟他们的系统时，他们经常发现以前未知的设计问题。这种方法之所以有效，主要有两点原因。首先，它把重点从数据流动（系统为实现其目标而做的）转移到控制不足（系统没有为预防事件而做）。这与仅侧重于数据如何通过系统的传统分析形成有益的对比。第二，STPA 允许分析*人员*和软件之间的相互作用，与仅注重软件零件的传统分析形成对比。这些人的因素分析是新设计缺陷发现的重要来源。

<!-- English original
**Misconception: If I run STPA, I’ll end up with a huge list of issues and vulnerabilities. My backlog is filled with fixes for things I already know about, so it will be difficult or impossible to justify addressing all those issues.**
-->

**错误观念：如果我运行 STPA，我最终会遇到一系列巨大的问题和弱点。我积压的这些东西已经得到了我所知道的补救，因此很难或不可能证明解决所有这些问题是合理的。**

<!-- English original
Again, you don’t necessarily have to run an exhaustive STPA. You might end up with only a few findings, but those findings might involve significant risks! However, there’s a more subtle argument here: suppose you do end up with a long list of findings. While seeing so many vulnerabilities listed together might be scary, it’s also really powerful—you might realize that the known risk you’ve been spending significant resources to mitigate pales in comparison to a newly discovered risk. Even more impactful, we often discover patterns in STPA results where a single mitigation eliminates an entire class of vulnerabilities.
-->

也不必详尽无遗 STPA。你只可能只得出一些结论，但这些结论可能涉及重大风险！也有些人认为，与新发现的风险相比，如此众多的弱点可能令人害怕，但也非常强大，你可能意识到你花费大量资源来缓解苍白。更具有影响力的是，我们常常在 STPA 结果中发现模式，即单一的缓解可以消除整个一类的脆弱性。

<!-- English original
Additionally, applying STPA during the design phase can produce a list of design flaws that are often simple to resolve, sometimes requiring only minor edits to the design document or diagrams. Making these simple fixes at this stage represents the most economical use of engineering resources, compared to more costly incident response and post-incident remediation efforts.
-->

此外，在设计阶段应用 STPA 可以生成一份设计缺陷清单，这些缺陷往往易于解决，有时只需要对设计文件或图表进行小编辑。在现阶段作出这些简单的补救是工程资源最经济的利用，而费用则更高事件响应和事故后补救努力。

<!-- English original
Finally, consider the core objective of your analysis: is the goal to maximize learning about the system, or merely to minimize the number of required mitigations? If the objective is learning, then a comprehensive list of causal factors and associated required mitigations is expected. Moreover, not all required mitigations need immediate action; some will be quick wins, while others will be long-term projects. Therefore, the outputs of STPA are useful for organizing your plans and allocating resources.
-->

最后，考虑一下你分析的核心目标：是最大限度地了解系统，还是仅仅尽量减少所需缓解措施的数量？如果目标是学习，那么，预计将有一份综合的因果因素清单以及所需的相关缓解措施。此外，并非所有必要的缓解措施都需要立即采取行动；有些措施将是速赢的，而另一些措施将是长期项目。因此，STPA 的产出对于安排你们的计划并分配资源是有用的。

<!-- English original
**Misconception: To lead an analysis using STPA, you need years of formal training.**
-->

**误解：要用 STPA 来领导分析，你需要多年的正式训练。**

<!-- English original
While it’s true that you can’t learn to run a maximally efficient and effective STPA process from a single tutorial or class, you can still achieve benefits from your first efforts to apply STPA. The Maps data updates approval STPA, described earlier in this chapter, is an example of an early STPA we ran. The Googlers running the analysis had little experience with STPA, and although it took longer than it might have with an experienced team, the analysis was still successful. When you’re in the early stages of learning STPA, it’s important to seek expert guidance (e.g., the courses and certification from the [STAMP Institute](https://home.stamp-institute.com)) to ensure that you are following the methodology correctly. In our case, this initial success provided the momentum to keep going with additional STPA projects in other areas. Since these initial analyses, we have gained enough experience to run STPA on our own, and we are continually improving our efficiency and <a id="ref-id2012"></a>effectiveness.
-->

虽说无法从单一的教程或班级学习如何运行一个最大效率和效果的过程 STPA，但您仍能从首次应用中获取好处 STPA。本章前面描述的地图数据更新了批准 STPA，是早期 STPA 我们跑的一个例子。主持分析的谷歌人几乎没有 STPA 的经验，虽然比经验丰富的团队需要更长的时间，但分析还是很成功。学习初期 STPA，寻求专家指导（例如课程和[STAMP 研究所](https://home.stamp-institute.com)认证）以确保你正确遵循方法，这一点很重要。就我们而言，这一初步成功为继续推进其他领域的 STPA 个额外项目提供了动力。自这些初步分析以来，我们已获得足够的经验，可以自行运行 STPA，我们正在不断提高效率和<a id="ref-id2012"></a>效力。

<!-- English original
You’ve seen some of the common<a id="ref-id2013"></a> friction points and arguments against STPA, and you’re ready with counterarguments. Now you’re ready to try it for yourself to hopefully get some results you can use to convince others. There are two important points to keep in mind: choose the system to analyze wisely, and fail fast.
-->

也曾见过一些常见的<a id="ref-id2013"></a>摩擦点和反对论点 STPA，你准备反证。也希望能取得一些结果，有两个重要点需要记住：选择系统来明智地分析，而失败的速度快。

<!-- English original
Choosing a system and scope for your first STPA analysis can mean the difference between impactful results and frustration. Here are a few suggestions based on our experience:

- Don’t choose a system that’s so simple and/or so well understood that the outcome of STPA (or any risk analysis, for that matter) will be obvious.
- Instead, choose a system that has previously demonstrated unexpected behavior or unanticipated complex interactions, and is likely to do so again—STPA excels at analyzing this kind of complexity.
- To maximize impact, identify system areas of concern. Choose areas with high-consequence problems, like risky phases of operation, or systems where you suspect there are many “unknown unknowns.”
- Choose a system that includes human interaction with automated controls—this often leads to interesting outcomes.
- Optionally, choose a system in the conception or early design phase. STPA is a powerful tool for identifying safety risks and design issues before a system has been built, and it makes a big impression when you can eliminate incidents just by changing a few sentences in a design document!
-->

选择你第一次 STPA 分析的系统与范围，可以指影响结果与挫折感之间的区别。以下是根据我们的经验提出的一些建议：

- 也不要选择一个如此简单和/或如此明白 STPA（或任何风险分析，
- 相反，选择一个以前曾表现出意想不到的行为或意想不到的复杂互动，并且可能再次出现这样的系统——STPA 分析这种复杂性的优异。
- 为了最大限度地发挥影响，确定系统关切领域。选择有高连带问题的地区，如危险操作阶段，或者你怀疑有许多“未知”的系统。
- 选择一个包含人类与自动化控制交互作用的系统——这往往会导致有趣的结果。
- 选择在构思或早期设计阶段的系统。STPA 是系统建成前识别安全风险和设计问题的有力工具，它给人留下了巨大的印象，当你只需在设计文件中修改几句即可消除事件！

<!-- English original
When getting started with STPA, also keep the <a id="ref-id2014"></a>principle of “fail fast” in mind. Start small, with a limited analysis and two or three participants. If the first analysis doesn’t produce interesting results, you can quickly run another one. Once you have gained experience and are consistently discovering new risks and system vulnerabilities, you can start running larger analyses. It’s better to fail fast after a day or two than to spend a few weeks running your first STPA with 10 or more engineers, only to have little to show for it—that kind of experience can significantly set back STPA adoption.
-->

在开始 STPA 时，也铭记<a id="ref-id2014"></a>“失败快”原则。开始小，进行有限的分析，并有两三个参与者。如果第一次分析没有产生有趣的结果，你就可以迅速进行另一次分析。一旦你获得了经验，并且不断发现新的风险和系统弱点，你可以开始进行更大的分析。不如花几星期来做你的第一个工作。STPA10 个或 10 个以上工程师，只能证明这些经验，STPA 收养。

<!-- English original
<a id="sec-33"></a>
-->

<a id="sec-33"></a>

<!-- English original
### Adopting CAST: Overcoming Tradition
-->

### 采用 CAST：突破传统做法

<!-- English original
Having established the <a id="ref-cast_introrg_demonst"></a>value of CAST over traditional postmortems, the next step is introducing it to an organization. This can be challenging in companies that have a long tradition of postmortems and because of the organizational costs of adopting a new analysis paradigm.
-->

确定了 CAST 的<a id="ref-cast_introrg_demonst"></a>值，而不是传统事后复盘，下一步是把它引入一个组织。这在具有长期传统事后复盘的公司中可能具有挑战性，并且因为采用新的分析模式的组织成本很大。

<!-- English original
One way to encourage the early adoption of CAST is by demonstrating the method’s value in three key areas: impact, scalability, and efficiency.
-->

一种鼓励尽早采用 CAST 的方法是展示该方法在三个关键领域的价值：影响、可扩展性和效率。

<!-- English original
<a id="sec-34"></a>
-->

<a id="sec-34"></a>

<!-- English original
#### Impact
-->

#### 影响

<!-- English original
There are two key ways to demonstrate that CAST produces more significant improvements than a traditional postmortem based on linear causality:
-->

有两种关键方法可以证明 CAST 比传统事后复盘基于线性因果关系产生更显著的改进：

<!-- English original
**Tangible engineering projects**
-->

**有形工程项目**

<!-- English original
CAST analyses identify actionable engineering projects to reduce system risk. Leadership buy-in and resources are essential to implement recommendations, as insights are useless without action.
-->

CAST 分析确定可操作工程项目，以减少系统风险。领导接受建议和提供资源对于执行建议至关重要，因为没有行动，洞察力是无用的。

<!-- English original
**Side-by-side comparisons**
-->

**逐一比较**

<!-- English original
Comparing CAST and postmortem results highlights CAST’s ability to reveal deeper insights and generate more impactful recommendations.
-->

比较 CAST 和事后复盘的结果，突出了 CAST 揭示更深刻的见解和产生更有影响的建议的能力。

<!-- English original
<a id="sec-35"></a>
-->

<a id="sec-35"></a>

<!-- English original
#### Scalability
-->

#### 可扩展性

<!-- English original
Leaders often question whether CAST is scalable enough for complex sociotechnical systems. We’ve demonstrated its scalability by successfully applying it to incidents involving hundreds of software and human components. We maintain a portfolio of these successful analyses as supporting evidence.
-->

领导人经常质疑 CAST 是否足以扩展复杂社会技术系统。也成功应用到数百个软件和人文组件的事件上。我们保留了这些成功分析作为佐证。

<!-- English original
<a id="sec-36"></a>
-->

<a id="sec-36"></a>

<!-- English original
#### Efficiency
-->

#### 效率

<!-- English original
Leaders also want to know if CAST can be executed quickly in a fast-paced environment. Although CAST can take longer than a traditional postmortem, we mitigate this by sharing the findings and recommendations as they are produced. This provides rapid insights without waiting for a final report. We also provide descriptive statistics on the effort required for CAST and postmortems to illustrate the return on investment of both methods over time.
-->

领导人还想知道 CAST 能否在快速节奏的环境中快速执行。虽然 CAST 比传统事后复盘需要更长的时间，但我们通过分享调查结果和建议来减轻这种影响。这提供了快速的洞察力，无需等待最后报告。我们还提供了说明性统计数字，说明 CAST 和事后复盘所需努力，以说明这两种方法在一段时间内的投资回报。

<!-- English original
The CAST analysis of the misnamed cities incident described earlier showed that CAST is more expensive in terms of time, but it provides many more insights than a traditional postmortem (see [Table 12-4](#ref-ch12_table_04)). In addition, the insights from CAST are broader in scope than what we find when we look at the software components alone. CAST identified much deeper systemic issues that contributed to the incident, enabling us to see system-wide flaws and<a id="ref-id2015"></a> longer-term issues.
-->

CAST 对之前描述的误名城市事件的分析表明，CAST 在时间上更昂贵，但比传统事后复盘（见[表 12-4](#ref-ch12_table_04)）提供了更多的洞察力。此外，CAST 的见解范围比我们单独看软件组件时发现的要广泛。CAST 查明了更深层次的系统性问题，这些问题促成了这一事件，使我们能够看到全系统的缺陷和<a id="ref-id2015"></a>长期问题。

<!-- English original
<a id="ref-ch12_table_04"></a>
-->

<a id="ref-ch12_table_04"></a>

<!-- English original
**Table 12-4. Resource cost-benefit comparison of CAST and postmortems**

|  | **Postmortem** | **CAST** |
| --- | --- | --- |
| **Number of people** | 3 | 5 |
| **Total hours** | 16 | 81 |
| **Number of findings** | 6 | 7 |
| **Number of recommendations** | 8 | 22 |
-->

**表 12-4. CAST 和事后复盘的资源成本效益比较**

|| **事后复盘** | **CAST** |
| --- | --- | --- |
| **人数** | 3 | 5 |
| **小时共计** | 16 | 81 |
| **调查结果数目** | 6 | 7 |
| **建议数目** | 8 | 22 |

<!-- English original
<a id="sec-37"></a>
-->

<a id="sec-37"></a>

<!-- English original
## Conclusion
-->

## 小结

<!-- English original
This chapter provided an overview of how forward-looking STPA and retrospective CAST work, and why SREs should be interested. We showed the impact these methods can have through real-world examples, and we discussed some of the challenges to adopting STPA and CAST in an organization along with ways to address these challenges. We can’t teach you how to run STPA or CAST in a single chapter, but there are many online resources that can help you build knowledge and even achieve certification. For more information, see the [MIT Partnership for Systems Approaches to Safety and Security](https://oreil.ly/V6OrQ).
-->

本章概述了前瞻性 STPA 和回顾性 CAST 的工作，以及为何 SRE 应感兴趣。我们通过现实世界的例子显示了这些方法可能产生的影响，我们在一个组织中讨论了采用 STPA 和 CAST 的一些挑战，以及应对这些挑战的方法。无法教你如何在某一章中运行 STPA 或 CAST，详情请参见 The [MIT 安全和安保系统办法伙伴关系](https://oreil.ly/V6OrQ)。

<!-- English original
STPA and CAST have the potential to transform Site Reliability Engineering. As Ben Treynor Sloss discussed in [season 3, episode 3 of *The Prodcast*](https://sre.google/prodcast/#season3-episode3), STPA shifts proactive reliability toward pure engineering:

> The idea of, “I can tell you all of the outages that you’re going to have before they happen, and then you can decide how many of them you want to fix and how many of them you want to live with” as sort of an engineering choice, that’s incredibly interesting!
-->

STPA 和 CAST 有变换的潜力站点可靠性工程。正如本·特雷诺·斯洛斯在[*播客（ 播客）*第 3 季第 3 集剧情：](https://sre.google/prodcast/#season3-episode3)中讨论的那样，STPA 主动的可靠性转向纯工程：

> ”这个想法是，“我可以告诉你们所有的服务中断，说在它们发生之前，你将会拥有，然后你可以决定你要修复的其中有多少，以及你要与其中多少人一起生活” ，这是一种工程选择，这令人难以置信的有趣！

<!-- English original
We encourage you to learn more about STPA and CAST and try them out—even starting small, you can make an impact through greater understanding of your complex systems and gaining the opportunity to fix system issues before they cause incidents.
-->

我们鼓励你们更多地了解 STPA 和 CAST，并尝试这些方法——即使开始很小，也能够通过更好地了解你们的复杂系统并获得解决系统问题的机会，在系统问题引起事件之前，产生影响。

<!-- English original
## Notes
-->

## 注释

<!-- English original
<a id="ref-id1944"></a>
<sup>[1](#ref-id1944-marker)</sup> Sidney Dekker, *The Field Guide to Understanding “Human Error”*, 3rd ed. (Ashgate, 2014).
-->

<a id="ref-id1944"></a>
<sup>[1](#ref-id1944-marker)</sup> Sidney Dekker，*了解“人类错误”的实地指南*，第 3 版 （Ashgate，2014）。

<!-- English original
<a id="ref-id1946"></a>
<sup>[2](#ref-id1946-marker)</sup> Nancy G. Leveson, [*CAST Handbook: How to Learn More from Incidents and Accidents*](https://oreil.ly/PSOfw), 2019.
-->

<a id="ref-id1946"></a>
<sup>[2](#ref-id1946-marker)</sup> 南希·G。Leveson，[*CAST 手册：如何从事故和事故中吸取更多教训*](https://oreil.ly/PSOfw)，2019 （英语）。

<!-- English original
<a id="ref-id1984"></a>
<sup>[3](#ref-id1984-marker)</sup> Betsy Beyer et al., *Site Reliability Engineering: How Google Runs Production Systems*, 1st ed. (O’Reilly, 2016), 169.
-->

<a id="ref-id1984"></a>
<sup>[3](#ref-id1984-marker)</sup> Betsy Beyer et al.，*站点可靠性工程：如何运行生产系统 Google*，第 1 版 （O 'Reilly，2016），169。

<!-- English original
<a id="ref-id1989"></a>
<sup>[4](#ref-id1989-marker)</sup> Nancy G. Leveson, *Engineering a Safer World: Systems Thinking Applied to Safety* (MIT Press, 2011), 18.
-->

<a id="ref-id1989"></a>
<sup>[4](#ref-id1989-marker)</sup> 南希·G。莱维森，*建设一个更安全的世界：对安全应用的系统思考* （MIT Press，2011），18。

<!-- English original
<a id="ref-id1990"></a>
<sup>[5](#ref-id1990-marker)</sup> Nancy G. Leveson, *An Introduction to System Safety Engineering* (MIT Press, 2023), 79.
-->

<a id="ref-id1990"></a>
<sup>[5](#ref-id1990-marker)</sup> 南希·G。利维森，*系统安全工程简介* （MIT） 出版社，2023， 79。

<!-- English original
---

[← Previous](11-Learning-from-Incidents.md) · [Contents](00-00-Contents.md) · [Next →](13-00-Part-IV-Infrastructure-Design.md)
-->
