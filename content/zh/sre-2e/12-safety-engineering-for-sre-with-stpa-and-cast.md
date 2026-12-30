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

> **机器翻译**：本页机器翻译已经人工审校。 [参与人工审校](https://github.com/YAPDS/sre_guide/issues/22)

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

传统的事件响应着重修复出故障的部分。但如果没有任何组件失效，却发生了严重的服务中断，该怎么办？本章介绍 [Google 如何采用系统思维和安全工程](https://sre.google/resources/practices-and-processes/stpa)，以更主动的方式保障可靠性，在事件发生前预判并防范它们。

<!-- English original
On one eventful day in 2019, if you went to Google Maps to search for places in Japan, you likely<a id="ref-pstmrt-shrtc"></a> couldn’t find them. As with other outages, SRE was paged and collaborated with product developers to mitigate the incident. We wrote a postmortem once the issue was resolved and Maps in Japan was back to normal. As postmortems go, this was a very good one. It was thoroughly researched and provided a clear and complete explanation of the underlying problems and the sequence of events that led up to the incident. The postmortem included some discussion of how human decision-making contributed to the incident, without blaming anyone. It identified and prioritized action items, and multiple engineering teams—including SRE—started projects to prevent this kind of problem from occurring again.
-->

2019 年的一天，如果你用 Google 地图搜索日本境内的地点，很可能<a id="ref-pstmrt-shrtc"></a>什么也找不到。和处理其他服务中断一样，SRE 团队收到值班告警后，与产品开发人员协作止血。问题解决、日本的 Google 地图恢复正常后，我们撰写了事后复盘。这份复盘做得很好。调查很充分，清楚而完整地解释了底层问题和事件发生的经过，也讨论了人的决策如何影响事态，同时避免归咎于个人。团队列出了行动项并排定优先级，随后包括 SRE 在内的多个工程团队都启动了项目，以防止类似问题重演。

<!-- English original
While we’re never happy when something like this happens, so far this sounds like a successful incident response and learning outcome for the organization. Still, a few people had lingering doubts. Despite the thorough postmortem, the SRE lead and the product development director responsible for the system didn’t feel the problems were well enough understood to prevent the same thing happening again. There was something intractable about the extremely complex decision making that led to the Google Maps incident, and they wanted to take a closer look. A particular concern was the way in which the incident occurred without any of the software breaking. There were no failures or errors anywhere in the system leading up to the incident. Beyond some process changes and a general push to develop better mitigations, the postmortem didn’t have much<a id="ref-id1939"></a> to recommend.
-->

这类事件当然令人遗憾，但到这里为止，组织似乎已妥善响应并从中吸取了教训。不过，仍有几个人心存疑虑。即使复盘相当详尽，负责该系统的 SRE 主管和产品开发总监仍觉得，团队对问题的理解还不足以防止它重演。导致这次事件的决策过程非常复杂，有些地方很难解释，他们希望进一步调查。尤其令他们在意的是，事发前没有任何软件失效，系统各处也没有报告故障或错误。除了调整几个流程、笼统地建议改进止血措施，复盘还能给出的<a id="ref-id1939"></a>具体建议很少。

<!-- English original
This incident exposed the limits of traditional, reactive approaches such as postmortems, production readiness reviews, and unit and integration testing. These approaches are necessary, but they’re insufficient to anticipate complex software incidents. It would be easy to simply blame the humans involved for making mistakes, but we know that response is both weak and harmful. The limits <a id="ref-id1940"></a><a id="ref-id1941"></a>of reactive approaches have much to do with *accident causality models*, or *causality models* for short. A causality model is a set of beliefs about why accidents occur. As we’ll see later in this chapter, we used a new causality model to gain significant insights about the Google Maps incident in Japan, which led to important improvements in the system.
-->

这起事件暴露了事后复盘、生产就绪评审以及单元测试和集成测试等传统应对方法的局限。这些方法仍有必要，但仅靠它们很难预判复杂的软件事件。简单归咎于参与者犯错很容易，但效果有限，还可能造成伤害。这些方法的局限<a id="ref-id1940"></a><a id="ref-id1941"></a>与*事故因果模型*（简称*因果模型*）密切相关，也就是我们对事故为什么会发生的基本认识。本章稍后会介绍，我们如何用新的因果模型审视日本的 Google 地图事件，获得重要发现，并据此改进系统。

<!-- English original
It’s helpful to note that in other industries, the term *accident* means “event resulting in a loss” and *incident* means “undesired state but no loss.” By contrast, the software industry frequently uses incident for the former and near miss for the latter. In this chapter, we use the software industry’s definition of incident.
-->

其他行业通常把「造成损失的事件」称为*事故*（accident），把「出现了不希望发生的状态，但未造成损失」称为*事件*（incident）。软件行业通常分别称它们为「事件」和「未遂事件」。本章采用软件行业对「事件」的用法。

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

软件行业常用的<a id="ref-causmod_lce"></a><a id="ref-lcecausmod"></a>因果模型是*线性事件链*，它最早在将近一百年前提出。按这一模型，事件源于一系列组件失效，每个事件都会引发下一个事件。[图 12-1](#ref-ch12_fig01)把一起假设的生产服务事件拆成一连串事件，用来解释它是怎么发生的。[图 12-1](#ref-ch12_fig01)还列出了防止各项失效发生的措施，这种策略通常称为<a id="ref-id1942"></a>*纵深防御*。

<!-- English original
<a id="ref-ch12_fig01"></a>
![Diagram showing a linear sequence of events in a hypothetical production service incident, illustrating each event with corresponding preventive measures.](assets/sre2_1201.png)
-->

<a id="ref-ch12_fig01"></a>
![假设的生产服务事件所包含的线性事件序列，以及针对各项失效的预防措施。](assets/sre2_1201.png)

<!-- English original
**Figure 12-1. A sequence of events in a hypothetical production service incident, along with their preventive measures (defense in depth)**
-->

**图 12-1　一起假设的生产服务事件的事件序列及预防措施（纵深防御）**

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

人们通常将因果链上的第一个事件定为*根本原因*。在这个例子中，根本原因就是代码引入了一个缺陷。稍后我们会看到，在哪里截断这条链多少有些主观。通常总能往更早的时候追溯，只是有时追到的原因很难归为某个事件。采用事件链模型的事后复盘，重点是找出哪些组件的行为出了问题。要避免同类事件重演，就要找办法阻断这条因果链。

> **根本原因还是促成因素？**
>
> *根本原因*<a id="ref-rcanasis"></a>是描述服务中断成因的常用术语。不过，[SRE 社区的一些成员更倾向用其他术语](https://oreil.ly/joB0O)，例如*促成因素*或*诱发因素*。他们认为「根本原因」容易产生误导，尤其是在它指单一原因时。
>
> 在复杂的分布式社会技术系统中，问题很少只有一个根本原因，往往是多个因素共同造成不良后果。通常需要找出并处理所有相关因素，才能防止问题重演。找到第一个诱因便停止根因分析，会遗漏其他促成因素。更糟的是，有些组织很快就会把所谓的单一根本原因定为「人为失误」。<sup><a id="ref-id1944-marker"></a>[1](#ref-id1944)</sup> SRE 工程师都知道，归咎于个人解决不了问题。
>
> 经过充分讨论，本章仍沿用「根本原因」和「根因分析」，以减少读者理解新术语的负担。光改名无法解决组织文化上的问题。我们要强调，多种因素几乎总会共同促成一次事件，就像杂草往往有复杂的根系。本章还会说明，改变对事件成因的看法，可以让我们更深入地发现系统设计缺陷。

<!-- English original
When the assigned root cause for a chain of events involves a human’s actions (or lack of action), root cause analysis can be tricky. Even in a blameless culture, avoiding individual blame should not hinder us from understanding the reasons for individual actions. Our learning is not complete if we stop at “change containing a bug is submitted.” The effectiveness of our corrective actions is the true measure of our learning. Therefore, we should ask a more precise question: will a simple measure, like ensuring a test catches a specific bug, prevent similar future incidents?
-->

如果认定的根本原因涉及某人做了什么或没做什么，根因分析就会比较棘手。在不指责的文化中，我们仍要弄清当事人为什么会那么做。只查到「有人提交了含有缺陷的变更」，分析还没有做完。复盘能学到多少，要看后续的改进措施是否有效。比如，让测试能检出这个缺陷，足以防止同类事件重演吗？

<!-- English original
The primary limitation of the chain of events model is its flawed assumption that a sequential order of events implies a causal relationship. In complex systems, eliminating a preceding event is not sufficient to prevent the subsequent event, as there may be other ways in which that event can happen. Additionally, while a timeline describes what happened, it fails to explain the *causal factors* behind the events. Causality in complex incidents is more nuanced than simply identifying which event came before another.
-->

线性事件链模型的主要局限，在于它将先后顺序当成了因果关系。在复杂系统里，即使消除了某个前序事件，后续事件仍可能通过其他途径发生。时间线能说明发生了什么，却无法解释背后的*因果因素*。要理解复杂事件的成因，只知道哪个事件先发生还远远不够。

<!-- English original
For example: why did the engineer submit code that contained a bug? It could be due to a combination of factors, such as:

- The engineer’s coding skills
- The engineer’s mental model (i.e., their perception of how the system works, including the release and rollout process)
- The software development practices used in the company (e.g., testing, code reviews)
- The software development tools used in the company
- The complexity of the code
- Environmental pressures, such as launch deadlines or workplace stress
-->

例如，工程师为什么会提交含有缺陷的代码？原因可能涉及多个方面。

- 工程师的编程能力
- 工程师的心智模型，包括他们如何理解系统以及发布和部署流程
- 组织采用的软件开发实践，例如测试和代码审查
- 组织使用的软件开发工具
- 代码的复杂程度
- 上线期限、工作压力等环境因素

<!-- English original
Analyses based on chain of events causality rarely ask these questions, because their primary purpose is simply to identify the root cause or causes. This reflects the human impulse to find simple explanations for <a id="ref-id1945"></a>complex incidents, sometimes referred to as *root cause seduction*.<sup><a id="ref-id1946-marker"></a>[2](#ref-id1946)</sup> The flaw <a id="ref-id1947"></a><a id="ref-id1948"></a>in this way of thinking is that causal factors often cannot be arranged into a linear chain.
-->

依据事件链开展的分析很少追问这些问题，因为它主要想找出一个或几个根本原因。这反映了人们总想为<a id="ref-id1945"></a>复杂事件找到一个简单解释，有时称为*根因诱惑*。<sup><a id="ref-id1946-marker"></a>[2](#ref-id1946)</sup> 这种思路的问题在于，<a id="ref-id1947"></a><a id="ref-id1948"></a>因果因素经常无法排成一条线性的链。

<!-- English original
We will now explore an alternative model for understanding why accidents or incidents occur.
-->

接下来，我们考察另一种理解如何导致事故或事件的模型。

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

线性事件链模型不足以分析当今高度复杂的系统，尤其是代码量可能达到数十亿行的软件。系统理论为我们提供了一种适合现代系统的因果模型。

<!-- English original
The field of <a id="ref-id1949"></a>systems theory gained traction starting in the 1950s, when people realized that it was impossible to fully analyze the properties of increasingly complex systems by breaking them down into component parts. System properties that emerge from the interaction of many components, such as services, products, infrastructure, and the humans who interact with them in a software company, are often referred <a id="ref-id1950"></a>to as *emergent properties*. These properties can only be understood by analyzing the system as a whole, not the individual components. Importantly, *safety is an emergent property*. For example, given the specification for an API, it’s impossible to tell whether it is safe without understanding the system around the API and how the API will be used in that system. In other words, to truly anticipate the incidents that might occur with the API, you need to look at it in the context of the whole system.
-->

系统理论<a id="ref-id1949"></a>在 20 世纪 50 年代开始受到重视。当时人们逐渐发现，仅凭拆解和研究单个组件，无法充分解释日益复杂的系统所呈现的属性。在一家软件公司，服务、产品、基础设施以及与它们交互的人共同作用，由此形成的整体属性通常称为<a id="ref-id1950"></a>*涌现属性*。要理解这些属性，必须分析整个系统。重要的是，*安全性就是一种涌现属性*。例如，只看应用程序编程接口（API）的规格，无法判断接口是否安全。还要弄清它处于怎样的系统中，以及这个系统会怎样使用它。把 API 放回整个系统中考察，才能预判实际可能发生的事件。

<!-- English original
[*System-Theoretic Accident Model and Processes* (STAMP)](https://oreil.ly/QkYqB), is a <a id="ref-stampcausmod"></a><a id="ref-scausmod"></a><a id="ref-causmods_stmp"></a>modern causality model that attributes incidents not to a chain of events but to a system design that doesn’t safely constrain its components’ behaviors. In STAMP, an event results from multiple causal factors influencing a component’s behavior. A *causal factor* is an <a id="ref-cslfact"></a>element within the system’s design that can lead to unsafe behavior—either by humans or by automation—and possibly to an incident. STAMP fundamentally rejects the notion of a single root cause. Instead, it recognizes that incidents are rarely caused by a single human mistake or a single component failure. More often, they are caused by system design flaws that allow unsafe behaviors to emerge. Human and software errors are therefore symptoms, not causes, and preventing these requires a focus on the larger system in which people and software operate.
-->

[*系统理论事故模型与过程*（STAMP）](https://oreil.ly/QkYqB)是一种<a id="ref-stampcausmod"></a><a id="ref-scausmod"></a><a id="ref-causmods_stmp"></a>现代因果模型。它从系统设计入手，考察设计为何没能将各组成部分的行为约束在安全范围内。按 STAMP 的观点，多个因果因素可能共同影响某个组成部分的行为，进而引发事件。*因果因素*<a id="ref-cslfact"></a>指系统设计中可能使人或自动化系统采取不安全行为、进而引发事件的因素。STAMP 认为，单个人员的失误或单个组件的失效很少足以解释一次事件。更常见的情况是，系统设计存在缺陷，容许不安全行为出现。人的失误和软件错误因此是设计缺陷的表现。预防这类问题，要关注人与软件所处的整个系统。

<!-- English original
[Figure 12-2](#ref-ch12_fig02) illustrates this with the hypothetical production service incident we introduced previously.
-->

[图 12-2](#ref-ch12_fig02)以先前假设的生产服务事件为例展示了这一点。

<!-- English original
<a id="ref-ch12_fig02"></a>
![Diagram illustrating a hypothetical production service incident, showing the influence of various causal factors on component behaviors in STAMP, relevant to understanding event sequences without assuming causality.](assets/sre2_1202.png)
-->

<a id="ref-ch12_fig02"></a>
![用 STAMP 分析假设的生产服务事件，展示多个因果因素怎样影响组件行为。事件的时间顺序本身不足以证明因果关系。](assets/sre2_1202.png)

<!-- English original
**Figure 12-2. Using STAMP to identify causal factors affecting component behaviors that lead to adverse events**
-->

**图 12-2　用 STAMP 识别影响组件行为并促成不良事件的因果因素**

<!-- English original
Any event can be assigned a timestamp, allowing for chronological ordering. However, it’s important to note that this ordering does not imply a causal relationship between events, unlike a linear chain of events.
-->

任何事件都可以标记发生时间，并按时间排序。在 STAMP 中，排在前面只表明它先发生，不能据此断定它导致了后面的事件。

<!-- English original
What are some possible causal factors that could lead to rolling out a buggy release in the hypothetical production service incident? Under the STAMP model, the engineers’ decision was not a causal factor. Rather, the system design enabled causal factors to influence their decision. Examples of causal factors might include:

- Missing tests prevented the engineers from discovering the bug.
- The bug went unnoticed because the reviewers couldn’t effectively assess the service’s behavioral changes due to the complexity of the codebase.
- Global rollouts prevented the engineers from learning about the bug’s effects until it was too late.
- Management pushed for an aggressive launch schedule for a new feature.
-->

在假设的生产服务事件中，哪些因素可能促使团队部署存在缺陷的版本？按 STAMP 的观点，应该追查系统设计中哪些因素影响了工程师的决定。例如：

- 测试存在遗漏，工程师没能发现缺陷。
- 代码库太复杂，审查者难以准确判断服务行为的变化，因而没能发现缺陷。
- 版本一次性全量发布，工程师发现缺陷的影响时已经太迟。
- 管理层要求尽快上线新功能，排期过于紧张。

<!-- English original
These causal factors explain why the decision<a id="ref-id1951"></a><a id="ref-id1952"></a><a id="ref-id1953"></a><a id="ref-id1954"></a> to proceed with the rollout, while in hindsight unsafe, appeared reasonable to the engineers at the time.
-->

这些因素解释了工程师为什么<a id="ref-id1951"></a><a id="ref-id1952"></a><a id="ref-id1953"></a><a id="ref-id1954"></a>在当时认为继续发布是合理的，即使现在看来这项决定并不安全。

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

有了适合复杂软件系统的因果模型，接下来就要用它来分析系统的安全性。有两种<a id="ref-hazanalys"></a><a id="ref-accidanals"></a><a id="ref-causmod_analysmeth"></a>分析方法。*前瞻性危害分析*考察在既定系统设计下，事故或事件可能怎样发生。*回顾性事故分析*追查已经发生的事故或事件为何发生。

<!-- English original
<a id="sec-4"></a>
-->

<a id="sec-4"></a>

<!-- English original
### STPA: Forward-Looking Hazard Analysis
-->

### STPA：前瞻性危害分析

<!-- English original
The forward-looking method <a id="ref-stpahaz"></a>based on STAMP is System-Theoretic Process Analysis (STPA). STPA is a top-down hazard analysis method that identifies systemic flaws, not just component failures. As defined by STAMP, the core idea is that accidents happen due to inadequate control over the way interactions occur in a complex system. Consider the hypothetical production service incident: there were many interactions between humans and software, and then internally between large software systems, that enabled the incident to occur. At each of those interaction points, the system design could have applied a constraint that prevented further damage. The key idea in STPA is that you can carefully study those interactions to identify and apply the proper constraints before anything bad happens.
-->

基于 STAMP 的前瞻性危害分析方法叫<a id="ref-stpahaz"></a>系统理论过程分析（STPA）。它采用自顶向下的方法识别危害，既考察组件失效，也关注更广泛的系统性缺陷。按 STAMP 的观点，复杂系统之所以发生事故，是因为系统没有充分约束各部分的交互方式。以假设的生产服务事件为例，人与软件之间、大型软件系统之间的多次交互都为事件发生创造了条件。设计者可以在其中任何一个交互点施加约束，限制危害。STPA 的核心是仔细研究这些交互，让团队能事先找出并落实适当的约束。

<!-- English original
As a proactive method for assessing system safety, STPA is unique in that you can run it when all you have is a design on paper. A robust system design prevents an unacceptable outcome even if the engineers try to submit code containing a bug.
-->

STPA 是一种主动评估系统安全的方法。只要有一份纸面设计就可以开始分析。稳健的系统设计即使遇到工程师提交含有缺陷的代码，也能防止不可接受的结果。

<!-- English original
<a id="sec-5"></a>
-->

<a id="sec-5"></a>

<!-- English original
### CAST: Backward-Looking Accident Analysis
-->

### CAST：回顾性事故分析

<!-- English original
The backward-looking method based on STAMP is Causal Analysis based on Systems Theory (CAST). CAST <a id="ref-id1956"></a>refocuses the goal of accident analysis (or postmortems) from a search for failures to identifying why the system as a whole didn’t prevent the incident from occurring. CAST differs from other postmortem methods in three important ways:

- It aims to understand why system design enabled unsafe behavior, seeing causality as a complex process arising from interactions among components, not a linear chain.
- It explains incidents by focusing on why decisions made sense at the time, rather than blaming individuals. CAST aligns with a blameless postmortem culture.
- It focuses on system design, viewing human error as a symptom of flawed design, not the root cause of an incident.
-->

基于 STAMP 的回顾性事故分析方法叫基于系统理论的因果分析（CAST）。CAST <a id="ref-id1956"></a>将事故分析或事后复盘的重点从寻找失效点，转到解释整个系统为什么没能防止事件。CAST 有三个特点。

- 它追问系统设计为何容许不安全行为出现。它通过考察各组成部分如何相互作用来解释事件的成因。
- 它结合事发时的情境，解释当事人为何认为自己的决定合理。这与不指责的复盘所倡导的做法一致。
- 它聚焦系统设计，将人为失误视为设计缺陷的表现。

<!-- English original
CAST enables a deep understanding of causal factors, which allows us to redesign systems to change or eliminate the behavior that led to the incident.
-->

CAST 帮助我们深入理解因果因素，从而有针对性地修改系统设计，改变或消除导致事件的行为。

<!-- English original
[Table 12-1](#ref-ch12_table_01) summarizes the differences between the STPA and CAST methods. The following sections dive deeper into each one <a id="ref-id1957"></a><a id="ref-id1958"></a><a id="ref-id1959"></a>and walk through examples of their use.
-->

[表 12-1](#ref-ch12_table_01)概括了 STPA 和 CAST 的区别。接下来分别介绍两种方法，<a id="ref-id1957"></a><a id="ref-id1958"></a><a id="ref-id1959"></a>并通过实例说明如何使用。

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

**表 12-1　STPA 与 CAST 对照**

|  | **STPA** | **CAST** |
| --- | --- | --- |
| **分析重点** | 危害分析 | 事故分析 |
| **时间方向** | 前瞻，预判可能发生的事件 | 回顾，分析已发生事件的成因 |
| **参与者** | 与熟悉系统的负责人共同分析 | 与事件参与者共同分析，包括涉事系统的负责人 |
| **分析范围** | 现有生产系统和拟采用的系统设计 | 事件发生时的系统 |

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

下面概述 STPA 的<a id="ref-hazana_stpa"></a>四个步骤，并借助前面假设的生产服务事件说明其中几个环节。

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

第一步是<a id="ref-id1960"></a>划定分析范围，明确系统必须避免哪些不可接受的结果。先识别关心这个系统的各方，包括 SRE 工程师、开发人员、公司、客户和用户等。这些利益相关方共同确定系统的总体目标和应避免的*损失*。在许多软件产品中，损失表现为高层业务目标未能实现。例如，系统丧失实现其目标的能力，通常称为*使命丧失*。如果 Google 地图用户无法在现实世界中导航，就是这种损失。其他损失还包括收入下降和品牌信任受损。

<!-- English original
The next part of this step is the <a id="ref-id1961"></a>identification of *hazard states*. A hazard state is a detectable system state that could lead to losses under worst-case conditions. For Google Maps, one hazard state is when the published map is inconsistent with the real world. This state doesn’t necessarily lead to a loss—for example, if we catch it quickly and correct it before it impacts users—but as time goes on, the chances of negative effects increase. (For more on hazard states and why they are so useful for SREs, see <a id="ref-id1962"></a><a id="ref-id1963"></a>Tim Falzone and Ben Treynor Sloss’s *;login:* article [“The Evolution of SRE at Google”](https://oreil.ly/OLrkl).)
-->

接着识别<a id="ref-id1961"></a>*危险状态*，即系统中可以察觉、且在最坏情况下可能导致损失的状态。对 Google 地图来说，已发布地图与现实情况不符，就是一种危险状态。只要在影响用户前及时发现并修正，就可能避免损失。但这种状态持续越久，产生负面影响的可能性就越大。关于危险状态为何对 SRE 工程师有用，可参阅<a id="ref-id1962"></a><a id="ref-id1963"></a> Tim Falzone 和 Ben Treynor Sloss 在 *;login:* 发表的[《SRE 在 Google 的演进》](https://oreil.ly/OLrkl)。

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

第二步是建立*分层控制结构*，简称*控制结构*，用来描述系统的*功能行为*。它与软件工程常见的其他模型存在一个关键区别。<a id="ref-stpafuncbehav"></a><a id="ref-hcsm"></a>SRE 工程师通常建立和使用系统的*结构模型*，例如类的层次结构或联网服务之间的数据流。抽象的功能模型则着重描述行为，把承担同一种行为的结构要素归到一起。假设五个团队都能把更新部署到运行中的服务器。即使组织方式、部署机制和收到的反馈各不相同，仍可将它们归为一个负责发布更新的功能实体。

<!-- English original
STPA calls these abstracted functional entities *controllers*. Each controller has responsibilities intended to prevent some of the hazard states. For example, there must be a controller in Google Maps with the responsibility of ensuring the published map is consistent with the real world. To decide what actions to take, software and hardware controllers have a *control algorithm*—e.g., how to update the published model—and humans perform *decision making*. Controllers also have a current belief about the state of the system, called a *process model* (or, for humans, a *mental model*)—e.g., believing that the published model is currently consistent with the real world. Note that this belief might at times be incorrect!
-->

STPA 称这些抽象的功能实体为*控制器*。每个控制器都承担一定职责，以防止部分危险状态出现。例如，Google 地图中应有控制器负责确保已发布地图与现实一致。软件或硬件控制器依据*控制算法*决定采取什么行动，例如如何更新已发布的地图模型。人则通过*决策*来选择行动。控制器会根据自己掌握的信息判断系统当前的状态。这个判断称为*过程模型*。当控制器是人时，也称为*心智模型*。例如，控制器可能认为已发布的地图目前和现实一致。这项判断有时会错。

<!-- English original
Each controller takes actions—referred to as *control actions* in STPA—to meet its responsibilities. These actions are taken based on the control algorithm and mental or process model (correct or not), which is updated by *feedback*. The safety of a decision comes down to the correctness of the control algorithm or the decision making and the accuracy of the mental or process model as compared to the true system state. This accuracy depends on the feedback that updates that model (i.e., whether it is correct, complete, and timely).

> **Managing Complexity with Hierarchical Control Structures**
>
> Typical software systems are so complex that it is almost impossible for humans to understand them deeply enough to reason about possible design issues. Hierarchical control structures, through their use of abstraction and control–feedback loops, enable complex systems to be represented by a small number of controllers. We typically see Google analyses with 5–10 boxes—this is in contrast to a dataflow diagram, which might have 10 times as many boxes and arrows, and doesn’t typically include the humans in the system. We find that the act of bringing together SREs and product developers from several different teams to build a control structure frequently results in a deeper shared understanding of the system among all involved. The control structure then becomes a common language when considering further changes or feature additions, reducing the possibility of design issues due to separate teams understanding the system differently.
-->

控制器通过采取*控制动作*履行职责。软件或硬件依据控制算法和过程模型采取行动，人依据自身的判断和心智模型采取行动。控制器使用的模型可能有误，需要根据*反馈*更新。决策是否安全，取决于控制算法或人的判断是否正确，以及模型能否准确反映系统的实际状态。这又取决于反馈是否准确、完整、及时。

> **用分层控制结构管理复杂性**
>
> 软件系统通常非常复杂，人很难把所有细节都弄清到足以推断设计问题。分层控制结构利用抽象和控制—反馈回路，用少量控制器来表示复杂系统。在 Google 的分析中，控制结构通常只有 5～10 个方框。数据流图可能有十倍之多的方框和箭头，却通常不表示系统中的人。让来自不同团队的 SRE 工程师和产品开发人员一起构建控制结构，往往能加深大家对系统的共同理解。此后考虑变更或增加功能时，可以用控制结构作为共同语言，减少各团队理解不同所造成的设计问题。

<!-- English original
Using the hypothetical production service incident as an example, let’s look at the fundamental building block of a control structure: a single control–feedback loop (shown in [Figure 12-3](#ref-ch12_fig03)). Specifically, we’ll examine the decision of whether to roll back the production service to the previous software version, after the release version containing the bug was rolled out.
-->

还是以假设的生产服务事件为例。先看控制结构的基本单元，也就是一个控制—反馈回路，见[图 12-3](#ref-ch12_fig03)。这里考察的是，含有缺陷的版本发布后，工程师是否应该将生产服务回滚到上一版本。

<!-- English original
<a id="ref-ch12_fig03"></a>
![Diagram illustrating a basic control–feedback loop, showing engineers as decision-makers who manage a production service process.](assets/sre2_1203.png)
-->

<a id="ref-ch12_fig03"></a>
![基本的控制—反馈回路，工程师作为决策者控制生产服务这一受控过程。](assets/sre2_1203.png)

<!-- English original
**Figure 12-3. The basic control–feedback loop used to model systems in STPA**
-->

**图 12-3　STPA 用来建模的基本控制—反馈回路**

<!-- English original
This simple loop, including a human <a id="ref-id1966"></a>decision maker (the “engineers” controller) that controls a part of the system (the “production service” controlled process), is all you need to analyze. A typical control structure is made up of multiple such control–feedback loops. In this simple example, the engineers (who could be a product development team, SREs, or both) follow a decision-making process about when to roll back to a previous version. For example:

- *IF* I see a combination of alerts and customer escalations indicating production service unhealthiness, followed by a quick correlation between the issue’s onset and a recent version rollout
- *THEN* I roll back the recent version because I believe it will mitigate the incident.
-->

这个简单回路包括一名负责<a id="ref-id1966"></a>作出决策的工程师和系统中受其控制的一部分。这里，控制器是「工程师」，受控过程是「生产服务」。进行这项分析时，只需要这个回路。典型的控制结构由多个这类回路组成。工程师可能来自产品开发团队、SRE 团队或两者，他们按某种流程决定何时回滚，例如：

- *如果*告警和客户升级反馈共同表明生产服务异常，并且很快发现问题首次出现的时间与近期一次版本发布吻合；
- *就*回滚该版本，因为我判断回滚能为这次事件止血。

<!-- English original
Later, in step 3, we will thoroughly analyze the contexts in which this decision to roll back can lead to the system entering the hazard states defined in step 1. But just from this simple model, we can see that the safety of the decision depends on what the engineers believe the state of the production service to be—in other words, their mental model. This mental model is informed by feedback coming from production itself, including error responses and customer escalations. The choice of whether to roll back is also guided by whatever they rely on in the decision-making process (e.g., procedures, playbooks, expert knowledge), and it is directly influenced by their responsibility to maintain service performance goals (availability, latency, etc.). A rollback is often the required response when these goals are compromised by the current state of the production service.
-->

第三步会详细分析在哪些情境下，回滚决定会让系统进入第一步定义的危险状态。从这个简单模型也能看出，决定是否安全，取决于工程师对生产服务当前状态的判断，也就是他们的心智模型。错误响应和客户升级反馈等生产信息会更新这个模型。工程师决定是否回滚时，会参考处置流程、操作手册和专家经验，还要考虑自己是否能履行职责，让服务达到可用性、延迟等目标。如果生产服务的当前状态威胁到这些目标，回滚往往是必要的处置。

<!-- English original
Let’s say our production service implements an API. The primary goal of this system can be summarized as “API request fulfillment.” This requires the production service to meet certain criteria: responding to all incoming client requests within the specified latency limits, ensuring all responses conform to the API specification, maintaining a low rate of server-side error codes, ensuring the correctness and freshness of data in the response, and so on.
-->

假设生产服务实现了一个 API。系统的主要目标可以概括为「正确处理 API 请求」。服务要在规定的延迟范围内响应所有进入的客户端请求，确保响应符合 API 规格，维持较低的服务端错误率，并保证响应中的数据正确、足够新。

<!-- English original
Without an engineer *controlling* the production service, the goals of the system could be violated for any number of reasons—a software bug, an environmental condition (e.g., a networking or hardware disruption), a pathological request (e.g., an overly large request, an unauthorized request), etc. We can think of this as the controller *constraining* the behavior of the controlled process to ensure the system meets its goals. As well as goals of its own that it seeks to achieve or maintain, the controller has a responsibility in the system, and it takes actions to constrain the controlled process in order to fulfill that responsibility. In this example, the engineers have a responsibility to ensure the production service returns error-free responses to incoming requests. To fulfill this responsibility, the engineers constrain the behavior of the production service to keep it from entering an unsafe state. One way they do that is by rolling back the erroring production service to a previous version.
-->

如果没有工程师*控制*生产服务，软件缺陷、运行环境（网络或硬件中断），异常输入（超大请求或未经授权的请求）都会导致系统无法达到目标。在这个模型里，可以认为工程师是控制器，通过*约束*受控过程的行为，确保系统实现目标。控制器除了自身要实现或维持的目标，还承担系统赋予的职责，并据此采取控制动作来达成这个职责。本例中，工程师要确保生产服务正确响应请求。他们可以约束服务行为，避免服务进入不安全状态。例如，把正在返回错误的服务回滚到上一版本。

<!-- English original
Even without<a id="ref-id1967"></a> taking the STPA analysis further, this model contains rich information that is missing from a structural network model. The dynamic feedback loop helps us think about *why* a rollback might occur. We can compare this abstract functional model to the real system and ask questions like:

- Who in the system has the responsibility to roll back? Is it more than one person or team?
- Do each of those entities use the same decision-making process?
- Do they take into account the same criteria to decide to roll back?
- Do they receive the same feedback?
-->

即使不继续<a id="ref-id1967"></a>进行 STPA 分析，上面的模型也提供了结构化网络模型里没有的信息。动态反馈回路有助于思考*为什么*会回滚。我们可以把抽象的功能模型与实际系统对照，提出以下问题。

- 系统中谁负责回滚？是否涉及多个人或团队？
- 各方是否遵循同样的决策流程？
- 他们是否依据同样的标准决定回滚？
- 他们收到的反馈是否相同？

<!-- English original
<a id="sec-9"></a>
-->

<a id="sec-9"></a>

<!-- English original
### Step 3: Identify Unsafe Control Actions
-->

### 步骤 3：识别不安全控制动作

<!-- English original
Step 3 uses <a id="ref-id1968"></a><a id="ref-id1969"></a>this kind of questioning and formally explores all the possible ways the decision making can go wrong. We analyze each control action (decision) in the model, one by one. Context is critical—control actions can be safe or unsafe depending on their context. STPA focuses only on the contexts in which the control action can lead to one or more of the hazard states identified in step 1. It calls these *unsafe control actions* (UCAs).
-->

第三步从这些问题出发，<a id="ref-id1968"></a><a id="ref-id1969"></a>系统地找出决策可能出错的各种方式。我们逐一分析模型中的控制动作。判断一个动作是否安全，必须结合情境。STPA 聚焦那些可能因控制动作而进入第一步已识别危险状态的情境，将其中的动作称为*不安全控制动作*（UCA）。

<!-- English original
By itself, the decision to roll back or not roll back the production service to a previous version is neither safe nor unsafe. However, not rolling back the production service to a previous version *when the current version is causing errors in excess of acceptable levels* (the all-important context) causes a hazard and violates the API request fulfillment goal of the system. The timing of a control action should also be considered. Depending on the context, performing an action too early or too late (or for the wrong duration) could also be unsafe.
-->

单看是否回滚，无法判断这个决定安全与否。关键在于当前情境。如果*当前版本导致的错误超出可接受水平*，工程师此时仍未将服务回滚到上一版本，系统就会进入危险状态，系统也无法实现正确处理 API 请求的目标。还要考虑控制动作的时机和持续时间。视具体情境而定，动作过早、过晚，或持续过久、过短，都可能不安全。

<!-- English original
By studying all the control actions in the system, we can anticipate other UCAs that can contribute to an incident.
-->

逐一检查系统中的控制动作，可以提前识别其他可能促成事件的不安全控制动作。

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

最后，第四步是<a id="ref-id1970"></a>构建<a id="ref-id1971"></a>*因果场景*。系统中的软件控制器或人员为什么可能采取第三步识别出的不安全控制动作？他们是否收到了错误反馈，或根本没收到作出安全决策所需的信息？他们对当前状态的过程模型或心智模型是否失准？如果是，原因是什么？也可能是控制器采取了安全动作，但由于通信中断，动作被覆盖或没有传到。还有一种可能是动作本身正确，系统却作出了意外且不安全的响应。

<!-- English original
For the hypothetical production service incident, we identified an example UCA:

- Engineer does not roll back service to previous version when the service is serving errors in excess of acceptable levels.
-->

在假设的生产服务事件中，我们识别出一个不安全控制动作。

- 服务返回的错误已超过可接受水平，工程师仍未将服务回滚到上一版本。

<!-- English original
The engineer might or might not know about the errors, but for this example, let’s assume they do. So, the general scenario is that the engineer does not roll back the service in spite of knowing there are errors. Now, we can present this scenario to the system experts and brainstorm why this might happen. Here are several possible reasons (but this list is not exhaustive):

- The engineer defaults to debugging the issue, which takes an indeterminate amount of time, instead of reflexively performing the rollback and debugging later.
- The engineer is aware of changes in the system that make the previous version incompatible. Their only option is to roll forward a fix, which takes time.
- The engineer does not have the necessary permissions to roll back the production service to the previous version.
- The release system was launched recently, and the engineer is not familiar with the new way to roll back production services.
-->

工程师可能知道，也可能不知道错误已经超标。本例假定他们知情。要分析的场景是，工程师明知服务在返回大量错误，仍未回滚。我们可以把这一情境交给熟悉系统的人，一起分析可能的原因。例如：

- 工程师习惯先调试问题，排查耗时无法确定，因而没能先回滚、再调试。
- 工程师知道有些系统变更与上一版本不兼容，只能通过「前向滚动」修复，也就是部署后续修复版本，这需要时间。
- 工程师没有将生产服务回滚到上一版本的权限。
- 发布系统上线不久，工程师不熟悉新的生产服务回滚方式。

<!-- English original
These causal scenarios anticipate exactly how an incident can occur. Armed with a list of these scenarios, we can now prioritize them, engineer solutions that efficiently cover the scenario space to prevent broad categories of incidents, and make thoughtful decisions about which scenarios we can simply detect and resolve manually. The ultimate goal is to ensure the system doesn’t incur one of the losses we listed in step 1.
-->

因果场景使我们能具体推演事件如何发生。列出场景后，就可以排定优先级，设计能覆盖多种场景的措施，防止整类事件，也可以判断哪些场景适合先检测、再人工处理。最终目标是避免第一步列出的任何一项损失。

<!-- English original
Next, we’ll walk through a real-world example of how this model can be applied to incident analysis.
-->

接下来，我们用一个真实案例说明怎样将这个模型用于事件分析。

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

发生重大事件<a id="ref-id1972"></a><a id="ref-gog_mduainc"></a>后，在快节奏的技术环境中，团队通常选择回顾性的<a id="ref-id1973"></a>CAST，主要因为 CAST 分析较快，成本也较低。影响选择的因素包括以下两点：

<!-- English original
**Limited participation**
-->

**参与人员较少**

<!-- English original
CAST requires only subject matter experts (SMEs) with direct knowledge of the incident or the involved systems, minimizing the number of participants. STPA, conversely, often requires broader representation across different teams and roles, raising the bar for leadership approval.
-->

CAST 参与的人数很少，只需要直接了解事件和涉事系统的领域专家。STPA 通常需要不同团队和角色派代表参与，因而更难获得管理层批准。

<!-- English original
**Restricted scope**
-->

**分析范围较窄**

<!-- English original
CAST focuses narrowly on the specific decisions that contributed to the incident (depth analysis). STPA is a depth and breadth analysis of all decisions that could cause hazards.
-->

CAST 深入分析促成这次事件的具体决策。STPA 则从广度和深度上分析所有可能造成危险状态的决策。

<!-- English original
However, for the incident we discuss here, the team chose to run STPA. They wanted to see if STPA could find the same flaws that the postmortem did—and, importantly, whether they could gain these insights from a forward-looking method that could be applied proactively, before an incident happens. In addition, the team wanted to more deeply understand the hazards involved in the incident, which they thought might help them identify other hazards and causal scenarios and potentially enable them to prevent future incidents. They engaged [Dr. John Thomas](https://oreil.ly/wdA39) an STPA expert and the executive director of MIT’s Partnership for Systems Approaches to Safety and Security, to guide their effort. They then spent a few weeks learning and executing STPA.
-->

针对本节讨论的事件，团队选择了 STPA。他们想知道，STPA 能否同样找出事后复盘发现的缺陷，更重要的是，这种方法能否在事件发生前就发现问题。团队还想进一步弄清事件涉及的危险状态，以识别其他危险状态和因果场景，预防未来的事件。他们邀请了 STPA 专家、麻省理工学院系统安全与安保合作项目执行主任 [John Thomas 博士](https://oreil.ly/wdA39)指导，随后花了几周学习和开展 STPA。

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

介绍地图数据更新审批流程的<a id="ref-id1974"></a> STPA 之前，先回顾事件经过。

<!-- English original
In 2019, Google embarked on an effort to shift from using third-party data to using Google intellectual property for the map of Japan. On the surface, the Maps incident appeared to have been caused when Google made a large update to map features representing Japan’s internal administrative divisions (e.g., prefectures, municipal divisions). These geographical features are a nested set of polygons containing all the other features in Japan. That is, every other feature on the map—schools, roads, parks, office buildings, etc.—has relationships to these administrative features. We use these relationships during searches to ensure we return the correct result. For example, a map feature might be in Chūō Ward, which is in Osaka Prefecture, which is in the Kansai Region of Japan. The incident occurred when all of the connections between places and their administrative divisions were dropped. Without these relationships, search results were confusing at best and totally wrong in the worst cases.
-->

2019 年，Google 开始把日本地图从第三方数据迁移到自有数据。表面上看，这次事件源自一次大规模更新。当时，Google 更新了代表日本国内行政区划的地图要素，例如都道府县和市町村。行政区划在地图上是一组嵌套的多边形，包含日本的其他地图要素。学校、道路、公园、办公楼等都与相应的行政区划建立了关联。搜索时，我们用这些关系来返回正确结果。例如，某个地点可能位于中央区，中央区属于大阪府，大阪府又位于日本关西地区。当地点与行政区划的关联全部丢失后，搜索结果轻则令人困惑，重则完全错误。

<!-- English original
The data process that updates Maps data is dynamic. After features are updated, a daily repair pipeline takes a snapshot of the current state of Maps, verifying and, if necessary, adding, removing, or updating connections between features. In the incident, the humans updating Japan’s administrative divisions *intentionally* dropped all existing connections between geographical features (such as schools, roads, etc.) and their associated administrative features. The rationale was sound: given the scale of the update, it seemed safer to clear all connections and rely on the repair pipeline to re-create them rather than to attempt to re-create them manually. The team knew some features would temporarily lack administrative associations, meaning they would no longer appear in searches. However, they assumed the daily repair pipeline would execute immediately and reinstate these connections. From the team’s perspective, the updated features looked correct. The incident occurred because:

- Due to dependencies in the data, the update was broken down into smaller sets of changes, which were serialized and submitted independently. This caused dashboards to show a gradual decline in consistency, which was insufficient to bring attention to the problem.
- The first set of updates was applied right after the daily repair process had finished. This meant the dropped connections would not be repaired until the following day, leaving<a id="ref-id1975"></a> search functionality impaired.
-->

Google 地图的数据更新是动态进行的。地图要素更新后，每日修复流水线会为地图的当前状态生成快照，验证要素之间的关联，按需添加、删除或更新它们。这次事件中，负责更新日本行政区划的人员*有意*删除了学校、道路等地理要素与其行政区划之间的所有旧关联。这个决定有合理之处：更新规模很大，先清空关联、再让修复流水线自动重建，看起来比人工重建更稳妥。团队知道，部分要素将暂时失去行政区划关联，也就无法出现在搜索结果中。但他们认为每日修复流水线会立即运行，恢复这些关联。从团队的角度看，更新后的要素本身没有问题。事件发生有两个原因。

- 由于数据间存在依赖，更新被拆成多组小变更，按顺序分别提交。仪表板上的数据一致性缓慢下降，未能引起足够注意。
- 第一组更新恰好在当天的修复任务完成后生效。这意味着关联要到次日才能恢复，<a id="ref-id1975"></a>搜索功能在此期间一直受影响。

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

接下来看看<a id="ref-stpa_gmi_procdesc"></a><a id="ref-gogmap_appstpa"></a>团队怎样通过 STPA 深入分析地图数据更新审批流程，并发现更多因果场景。以下从分析团队的视角叙述。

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

第一步，我们识别出以下危险状态。

> 已发布的地图与现实世界不一致。

<!-- English original
When the batch of updates that dropped all administrative connections was applied, the Maps data updates approval process entered this hazard state. Again, this hazard will lead to a loss only under certain conditions—in this case, if users try to search for features in Japan that don’t have connections to their administrative divisions. We can design our system to prevent this hazard state, or, if this isn’t practical, we can at least ensure that we can detect the hazard and quickly mitigate it.

> **Success Story: Measuring Inconsistency**
>
> To understand this success story, it is important to know that Google Maps uses an eventually consistent data model to build a “digital twin” of the real world. This data model is periodically (and frequently) published to Google’s search index. The design-time assumption was that any inconsistency in the data model—and therefore the hazard—would be localized in both time and space, with processes constantly running to repair inconsistencies. While interviewing the system experts, the STPA analysis team realized that no one had ever tried to validate this design assumption. Among the many insights the STPA process produced, one of the biggest surprises was that both parts of it turned out to be wrong: inconsistencies affected very large numbers of features, sometimes for periods lasting multiple weeks. One of the recommendations that emerged from the process was to build a simple heuristic to measure inconsistency levels in real time.
-->

删去所有行政区划关联的那批更新生效后，地图数据更新审批流程使系统进入了这一危险状态。只有满足特定条件时，它才会造成损失。本例中，用户要搜索的日本地图要素恰好与行政区划失去了关联。我们可以在设计上防止这种危险状态。若做不到，至少要确保能及时发现它，并迅速控制其影响。

> **改进实例：衡量数据不一致的程度**
>
> Google 地图用最终一致的数据模型构建现实世界的「数字孪生」，并定期将它发布到 Google 的搜索索引中，发布较为频繁。设计时的假设是，任何数据不一致及其带来的危险状态，在时间和地理范围上都很有限，因为系统会持续修复不一致。访谈领域专家时，STPA 团队发现从未有人验证过这项假设。更意外的是，假设的两方面都不成立。不一致可能波及大量地图要素，有时会持续数周。分析团队随后建议，开发一种简单的启发式方法，实时衡量不一致的程度。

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

第二步，我们为系统画出控制结构，对关键的软件和人工控制—反馈回路建模。与许多复杂系统一样，系统边界上的一些重要决定由人作出。[图 12-4](#ref-ch12_fig04)展示了控制结构的一部分，对人工审批地图数据更新的流程建模。

<!-- English original
<a id="ref-ch12_fig04"></a>
![Diagram depicting the human Maps data updates approval process, highlighting roles of Geospatial Data Specialists, Approvers, and SMEs.](assets/sre2_1204.png)
-->

<a id="ref-ch12_fig04"></a>
![地图数据更新的人工审批流程，展示地理空间数据专员、审批人和领域专家的职责。](assets/sre2_1204.png)

<!-- English original
**Figure 12-4. Control structure for the human Maps data updates approval process**
-->

**图 12-4　地图数据更新人工审批流程的控制结构**

<!-- English original
Complex Maps data updates go through a review and approval process involving several teams of people. First, a geospatial data specialist prepares the change. Once the change is ready, they submit it to a team of reviewers. This team consists of two groups: approvers and SMEs. The approvers are ultimately responsible for the decision to publish the change. They often work with local SMEs in the geographical areas included in the update, to ensure the changes are correct.
-->

复杂的地图数据更新需要多个团队参与审查和审批。首先由地理空间数据专员准备变更，再提交给由审批人和领域专家组成的审查团队。审批人最终决定是否发布，通常会与更新涉及地区的本地领域专家合作，确认数据变更正确。

<!-- English original
Human geospatial data specialists handle particularly tricky, often very large-scale changes that need to be carefully prepared and evaluated. As we mentioned earlier, one such change was updating all of the administrative divisions in Japan. The geospatial data specialists performed many rounds of data evaluation to verify that the update would result in a correct map in Japan. Once they believed the change was ready to submit, they followed the normal procedure of getting the data update approved for publication by the team of reviewers. Those reviewers in turn reached out to SMEs based in Japan to help them verify the correctness of the changes. This crucial set of interactions between the geospatial data specialists, the approvers, and the SMEs had never been modeled before and was not analyzed as part of the postmortem following the incident. However, we did analyze these interactions with STPA.
-->

地理空间数据专员负责处理棘手的变更。这类变更往往规模很大，需要仔细准备和评估。前面提到的日本全境行政区划更新就是一例。专员做了多轮数据评估，以确认更新后的日本地图正确。准备就绪后，他们按常规流程，将更新提交给审查团队审批。审查团队再联系日本当地的领域专家，协助确认改动无误。此前，团队没有为专员、审批人和专家的这些关键交互建立过模型，事件后的复盘也未分析这些交互。我们用 STPA 对它们进行了分析。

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

为分析控制结构的这一小部分，我们查看了模型中向下箭头代表的各个控制动作。对每个动作，都记下它可能让系统进入危险状态的情境，据此列出不安全控制动作。

<!-- English original
One example of a UCA we generated for the “Approval” action was:

> The review team approver provides approval when the data update is *not* approved by the SMEs.
-->

「批准」动作的一个不安全情境是：

> 领域专家*没有*批准数据更新，审查团队的审批人却同意发布。

<!-- English original
It’s unsafe for the review team to approve changes for publication if the SMEs haven’t approved the changes. This UCA could lead to the hazard state of Maps being inconsistent with the real world.
-->

领域专家未批准时，审查团队就批准发布变更，这并不安全。此举可能使系统进入地图与现实不一致的危险状态。

<!-- English original
When we wrote this UCA, it didn’t seem very plausible. Why would the review team ever do this? However, when we asked this question in step 4, we got some interesting responses.
-->

刚写下这个动作时，我们觉得它不太可能发生。审查团队怎么会这么做？第四步问到这个问题时，我们却得到了颇有启发的答复。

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

第四步，我们逐一分析每个不安全控制动作，构建能解释它如何发生的具体因果场景。[图 12-5](#ref-ch12_fig05)的标注说明了 STPA 如何系统地提出问题，帮助我们发现系统缺口。例如，可以问审批人批准前需要了解什么，也可以问领域专家的反馈迟到或不完整会怎样。[图 12-5](#ref-ch12_fig05)展示了控制结构如何帮助我们围绕动态的更新审批流程组织这些问题。

<!-- English original
<a id="ref-ch12_fig05"></a>
![Diagram illustrating the data update approval process, highlighting questions about the review team’s decision-making and the timing of feedback from SMEs.](assets/sre2_1205.png)
-->

<a id="ref-ch12_fig05"></a>
![地图数据更新审批流程，标注审查团队的决策依据及领域专家反馈的时机。](assets/sre2_1205.png)

<!-- English original
**Figure 12-5. Using the control structure to generate questions about the Maps data updates approval process**
-->

**图 12-5　利用控制结构对地图数据更新审批流程提出问题**

<!-- English original
In developing these causal scenarios, we met with a member of the review team to ask about the approval process. We asked whether there were any circumstances in which the review team would grant approval to publish a data update without an explicit approval from the SME. The answer was very surprising. The review team had an unwritten but established procedure: they aimed to gather feedback on changes within 24 hours. If no concerns were raised during this period, the change was approved. They explained that this procedure had developed over time in response to pressure to improve the freshness of data on the map.
-->

构建因果场景时，我们向一名审查团队成员了解审批流程。我们问，有没有可能在领域专家没有明确同意时，就批准发布数据更新？答复出乎意料。审查团队有一条不成文的惯例，尽量在 24 小时内收集反馈。这段时间内如果无人提出异议，就批准变更。团队解释，这套做法是在提高地图数据新鲜度的压力下逐渐形成的。

<!-- English original
As we kept digging, we learned that the review team was also operating with some important assumptions. One assumption, mentioned in step 1, was that any issues that did come up could be quickly identified and corrected. Another was that any new data added to the map probably resulted in a net improvement in data quality. Each of these assumptions was incorrect to some degree, as they were not in sync with the capabilities of the system. The product development teams also held incorrect assumptions about the degree of validation and vetting done on big data updates; these led them to falsely believe that the set of defensive checks at the time was sufficient to handle any problematic data updates.
-->

进一步调查发现，审查团队还依赖几个关键假设。按第一步所述，他们认为问题即使出现也能迅速发现并纠正。另一个假设是，地图中加入新数据通常会让整体数据质量变好。这两项假设都与系统的实际能力有一定出入。产品开发团队也高估了大批量数据更新会得到多充分的验证和审查，误以为当时的防御性检查能拦下所有有问题的数据更新。

<!-- English original
These findings were a surprise to us, but they helped explain what had happened during the Maps incident. Applying STPA gave us a more detailed understanding of the causal factors. The geospatial data specialist prepared and evaluated the large update to Japan’s features, which they later sent to the review team for approval. The review team in turn sent a request to a subject matter expert in Japan for help in reviewing the update. However, the US-based reviewer sent the request on a Thursday, and the request arrived in Japan on Friday, which happened to be a holiday. The SME didn’t see the request until the next week. When they reviewed the changes on Monday morning, they immediately replied that the update should not be submitted. Their experience indicated that the automated repair of missing connections might take a few days. This directly contradicted the initial assumption made by the review team and the geospatial data specialist, which was that the connections would be fixed quickly after the data updates were applied.
-->

这些发现让我们意外，也解释了地图事件发生的经过。STPA 让我们对因果因素有了更细致的了解。地理空间数据专员准备并评估完日本地图要素的大批量更新后，提交给审查团队。审查团队请日本的领域专家协助复核。美国的审查员在星期四发出请求时，日本已是星期五，恰逢当地假日。专家到下一周才看到请求。星期一上午看完变更后，专家立刻回复说不应当提交。依据过往经验，缺失的关联可能要过几天才能自动修复。这与审查团队和数据专员原先的判断直接矛盾。他们以为更新一生效，关联很快就能恢复。

<!-- English original
However, back in the United States the 24 hours had elapsed, and the review team had already approved the update. By the time the feedback from the expert in Japan reached the review team, the geospatial data specialists had already started submitting the changes, and the system had been in the hazard state for some time.
-->

在美国，24 小时的反馈期限已经过去，审查团队也已批准更新。日本专家的反馈到达时，地理空间数据专员已经开始提交变更，系统也已进入危险状态一段时间。

<!-- English original
This was clearly the wrong outcome, and in hindsight it’s easy to see how this decision making was flawed. However, no one had ever documented any of this. These questions had never been asked until we decided to run STPA. Although clearly we need to make the software as robust and resilient as possible, we are working at a significant disadvantage if the human decision-making process is unsafe. Starting with the review process, we were able to determine several ways to strengthen it. Adding these to all the other system improvements STPA led us to make (e.g., implementing monitoring and alerting for data inconsistency) resulted in an overall system design that was <a id="ref-id1977"></a><a id="ref-id1978"></a>much safer than before the analysis.
-->

这个结果显然不符合预期。事后来看，决策流程的缺陷并不难找，但过去没人把它记录下来，也没人问过这些问题。软件固然应该尽可能稳健并具备韧性，但人工决策流程不安全时，单靠软件很难弥补。我们从审批流程入手，找到了几种加强它的办法。再加上 STPA 促成的其他改进，例如为数据不一致增加监控和告警，系统设计<a id="ref-id1977"></a><a id="ref-id1978"></a>比分析前安全得多。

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

在一位专家的支持下，两名工程师<a id="ref-id1979"></a><a id="ref-id1980"></a>利用部分工作时间，用五周完成了整项 STPA。他们分析了 30 多个主要软件子系统，梳理了十多个工程团队之间的交互。STPA 找到了 56 个暴露系统缺口的因果场景。我们结合过往事件进行对照，特别是几个月前日本的 Google 地图事件。事后复盘发现的缺陷几乎都被 STPA 找到了。此外，它还找出了可能引发至少四起其他重大事件，以及许多中等或轻微事件的缺陷。

<!-- English original
Because STPA identified so many scenarios, it produced many more recommendations to improve the Maps data updates approval process—34, compared to only 7 from the postmortem. This enabled the product developers to design effective solutions that covered a much larger portion of the scenario space. By contrast, spending a similar amount of effort addressing the relatively small number of defects identified in the postmortem could have left many of the STPA scenarios unmitigated.
-->

由于识别出的场景更多，STPA 为地图数据更新审批流程提出了 34 项改进建议，而事后复盘提出了 7 项。产品开发人员因而能设计覆盖更多场景的有效措施。如果把同样的精力都用来解决事后复盘找出的少数缺陷，STPA 识别出的许多场景仍可能缺乏应对措施。

<!-- English original
For a relatively small investment, the rate of return was terrific. This was also one of the *slowest* STPA projects we’ve ever conducted, because we had to learn the method as we went. Since then, we’ve seen even better rates of return as we have gained experience with STPA and streamlined the process. More importantly, we’ve been able to proactively identify and remediate design flaws in complex <a id="ref-id1981"></a>software systems before they led to incidents.
-->

这次分析投入不大，回报却很可观。由于我们一边学一边做，它还是我们开展过的*最慢*的 STPA 项目之一。此后随着经验增加、流程简化，投入回报进一步提高。更重要的是，我们已能在缺陷引发事件之前，主动发现并修正复杂<a id="ref-id1981"></a>软件系统中的设计问题。

<!-- English original
<a id="sec-19"></a>
-->

<a id="sec-19"></a>

<!-- English original
## CAST: A New Method for Postmortems
-->

## CAST：一种新的事后复盘方法

<!-- English original
Postmortems have <a id="ref-id1982"></a><a id="ref-id1983"></a>long been a core part of Google’s SRE culture.<sup><a id="ref-id1984-marker"></a>[3](#ref-id1984)</sup> Any software company that runs postmortems has ample opportunities to learn from incidents, and in systems involving both technology and humans, the causes leading to an incident can be very complex. Even with the significant time and effort that many companies spend on postmortems, incidents continue to happen. This can create a feeling that we are constantly addressing individual symptoms without addressing the underlying causes.
-->

事后复盘<a id="ref-id1982"></a><a id="ref-id1983"></a>一直是 Google SRE 文化的核心。<sup><a id="ref-id1984-marker"></a>[3](#ref-id1984)</sup> 开展事后复盘的软件公司有很多机会从事件中学习。在由技术和人员共同构成的系统里，成因可能很复杂。很多公司投入大量时间和精力做复盘，事件却仍会发生。这容易让人觉得，团队一直在处理单个症状，深层原因却没有得到解决。

<!-- English original
This situation doesn’t stem from technical incompetence or an unwillingness to dig deep. Rather, it results from using an inadequate accident causality model, such as the chain of events model. If we believe that incidents happen because one event leads to another in a linear chain, our analysis will focus solely on identifying why the chain was not stopped, and we’ll ignore other causes that can’t be represented as events. An inadequate accident causality model limits our analysis, which in turn hinders our learning. As a consequence, we may confidently generate improvement plans that treat only symptoms, not the actual causes of the incident.
-->

这种情况常源于采用了不够充分的事故因果模型，例如线性事件链。即使团队技术出色，也愿意深入调查，这种模型仍会限制分析。如果认定事件总是沿一条线性链发生，我们只会追问为什么这条链没被阻断，从而忽略那些无法表示成某个事件的原因。模型不足会限制团队能学到什么。结果，即使我们对改进计划很有信心，计划也可能只处理症状，错过事件的实际成因。

<!-- English original
As we discussed earlier, the STAMP causality model is better suited to highly complex systems such as modern software ecosystems. CAST is a retrospective accident analysis (postmortem) method based on STAMP. It refocuses the goal of postmortem analysis from a search for failures to an exploration of why the system as a whole did not prevent the incident from occurring.
-->

如前所述，STAMP 更适合分析现代软件生态系统等高度复杂的系统。CAST 是基于 STAMP 的回顾性事故分析方法，也可用于事后复盘。它把复盘的重点放在解释整个系统为什么没能阻止事件发生。

<!-- English original
In this section, we describe our application of CAST to a different Google Maps incident.
-->

下面介绍我们如何对另一起 Google 地图事件开展 CAST 分析。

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

2024 年的一天，我们<a id="ref-id1985"></a><a id="ref-id1986"></a>开始收到用户反馈，称 Google 地图为美国部分城市的名称加上了多余文字。比如「Louisville」变成了「Louisville/Jefferson County metro government (balance)」，「Indianapolis」变成了「Indianapolis city (balance)」。

<!-- English original
SRE responded to the incident, and after everything was resolved, the engineers conducted a postmortem. As discussed in the previous case study, Google Maps maintains accuracy by having internal geospatial data specialists evaluate all incoming data, from both internal and external sources, before it’s imported. The postmortem found that the “(balance)” tags came from a US Census Bureau dataset that we imported into Google Maps. [Figure 12-6](#ref-ch12_fig06) graphically represents the traditional chain of events model used in this postmortem, illustrating the events both leading up to and following the incident.
-->

SRE 团队响应了事件，问题解决后，工程师开展了事后复盘。前一个案例提到，为保证地图准确，Google 地图的内部地理空间数据专员会在导入前评估来自内部和外部的所有数据。复盘发现，「(balance)」标签来自一份美国人口普查局的数据集。[图 12-6](#ref-ch12_fig06)用传统的事件链模型展示了这次复盘涉及的事件经过，包括事发前和事发后。

<!-- English original
<a id="ref-ch12_fig06"></a>
![Diagram showing the chain-of-events model for the misnamed cities incident, highlighting steps before and after the dataset import from the US Census Bureau to Google Maps.](assets/sre2_1206.png)
-->

<a id="ref-ch12_fig06"></a>
![城市名称标注错误事件的事件链，展示从导入美国人口普查局数据到发现并修正问题的过程。](assets/sre2_1206.png)

<!-- English original
**Figure 12-6. The order of events for the misnamed cities incident**
-->

**图 12-6　城市名称标注错误事件的时间顺序**

<!-- English original
The postmortem described the individual events in detail:

- The Census Bureau published a new dataset containing US city names.
- The geospatial data specialists evaluated and approved the dataset for publication.
- Users began reporting the misnamed cities, triggering our incident response.
- We initiated a data rollback of the entire dataset.
- All misnamed cities were eventually fixed.
-->

复盘详细记录了各项事件。

- 美国人口普查局发布了一份包含美国城市名称的新数据集。
- 地理空间数据专员评估数据集，并批准发布。
- 用户陆续报告城市名称有误，团队启动事件响应。
- 团队开始回滚整个数据集。
- 所有标注错误的城市名称最终得到纠正。

<!-- English original
It identified<a id="ref-gogmci_rtcs"></a><a id="ref-cast_gmmnci_rtcs"></a> two root causes, the first being imperfect data sampling. Because a full manual review was not feasible due to the immense volume of data, the geospatial data specialists limited their review to four states where they had local expertise (WA, CA, TX, and NY). This sample did not include any of the six states with misnamed cities (MT, KS, IN, KY, TN, and GA), as shown in [Figure 12-7](#ref-ch12_fig07).
-->

复盘找出了<a id="ref-gogmci_rtcs"></a><a id="ref-cast_gmmnci_rtcs"></a>两个根本原因，第一个是数据抽样不充分。由于数据量太大，无法逐条人工检查，地理空间数据专员只审查了有当地生活经验的四个州（WA、CA、TX 和 NY）。如[图 12-7](#ref-ch12_fig07)所示，这些样本未覆盖城市名称出现错误的六个州（MT、KS、IN、KY、TN 和 GA）。

<!-- English original
<a id="ref-ch12_fig07"></a>
![Map highlighting the six states with misnamed cities in orange (MT, KS, IN, KY, TN, GA) and the four states sampled for evaluation in blue (WA, CA, TX, NY), showing no overlap between the two groups.](assets/sre2_1207.png)
-->

<a id="ref-ch12_fig07"></a>
![美国地图用橙色标出城市名称有误的六个州，用蓝色标出参与抽样的四个州。两组没有重叠。](assets/sre2_1207.png)

<!-- English original
**Figure 12-7. Of the 50 US states, 6 contained misnamed cities (striped shading). The 4 states sampled for evaluation (solid shading) did not overlap with any of the states that contained misnamed cities. \[Adapted from an image generated at mapchart.net and licensed under CC-BY-SA 4.0\]**
-->

**图 12-7　美国 50 个州中，有 6 个州出现城市名称错误（斜线阴影）。抽样评估的 4 个州（实色阴影）与它们没有重叠。\[改编自 mapchart.net 生成的图像，采用 CC BY-SA 4.0 许可。\]**

<!-- English original
The second root cause the postmortem identified was inadequate evaluation tooling. The internal tools used by the geospatial data specialists to detect problems in datasets were not designed to detect incorrect city names.
-->

复盘发现的第二个根本原因是评估工具能力不足。地理空间数据专员用于检查数据集的内部工具，没有针对城市名称错误的检测能力。

<!-- English original
The postmortem produced the following recommendations:

- Automate the detection of incorrect city names within the evaluation tooling.
- Implement programmatic checks to prevent storing invalid city names in the database.
- Write clear instructions for enabling specific checks in the tooling, such as flagging special characters like `/` or `(`.
-->

事后复盘提出了以下建议。

- 在评估工具中实现对错误城市名称的自动检测。
- 通过程序检查防止无效城市名称写入数据库。
- 说明如何启用评估工具中的具体检查，例如标记 `/` 或 `(` 等特殊字符。

<!-- English original
The recommendations from the postmortem directly addressed the identified root causes. However, as with the STPA example described in [“Applying STPA to the Maps Data Updates Approval Process”](#ref-ch12_stpa_maps_data_updates_approval_process), the team hypothesized that further analysis would identify additional causal factors and opportunities for design improvement not found <a id="ref-id1987"></a><a id="ref-id1988"></a>in the postmortem. In this case, they decided to do a CAST analysis.
-->

复盘建议直接针对已找出的根本原因。但与[将 STPA 用于地图数据更新审批流程](#ref-ch12_stpa_maps_data_updates_approval_process)的案例一样，团队判断，继续分析可能发现复盘未识别的<a id="ref-id1987"></a><a id="ref-id1988"></a>其他因果因素以及改进设计的机会。这一次，他们决定开展 CAST 分析。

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

本节以<a id="ref-gogmci_cast"></a><a id="ref-cast_gmmnci_aproc"></a>城市名称错误为例，说明 CAST 的各个步骤如何应用。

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

CAST 第一步是收集事件的基本信息，划定分析范围。与 STPA 一样，这一步有两项主要产出。

<!-- English original
**Losses**
-->

**损失**

<!-- English original
Unacceptable outcomes realized during the incident
-->

事件中实际发生的不可接受结果。

<!-- English original
**Hazards**
-->

**危险状态**

<!-- English original
System states that can lead to losses under worst-case conditions
-->

在最坏情况下可能造成损失的系统状态。

<!-- English original
During this step, an initial chronological timeline of incident events is compiled and then used as the basis for asking general questions about the events. We avoid assigning responsibility.
-->

这一步先按发生时间整理初版事件时间线，再以此为基础提出一般性问题，暂不认定责任归属。

<!-- English original
Similar to the postmortem, the CAST analysis produced a timeline of key incident events and several initial questions, such as:

- Why evaluate only four states, and how were they chosen?
- Why was this problem not detected internally?
- How confident were the responders that all incorrect city names were fixed?
-->

与事后复盘一样，CAST 分析梳理了关键事件的时间线，并提出一些初步问题。

- 为什么只评估四个州？是怎样选中它们的？
- 为什么内部没能发现这个问题？
- 响应人员有多大把握确认全部错误名称都已修复？

<!-- English original
More detailed questions were developed in later stages.
-->

后续步骤再提出更具体的问题。

<!-- English original
In this incident, the hazard was the same as for the previous STPA example:

> The published map is inconsistent with the real world.
-->

本次事件的危险状态与前面的 STPA 案例相同。

> 已发布的地图与现实世界不一致。

<!-- English original
As we’ll see, however, the causal factors for this incident were different.
-->

但接下来可以看到，两起事件的因果因素并不相同。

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

STAMP 将复杂事件视为控制结构未能有效发挥作用的结果。开展 CAST 时，我们为事发时的控制结构建模，尤其关注各控制器的职责。职责不清或相互矛盾，往往是关键因果因素的线索。

<!-- English original
The control structure at the time of the misnamed cities incident is shown in [Figure 12-8](#ref-ch12_fig08).
-->

[图 12-8](#ref-ch12_fig08)展示了城市名称标注错误事件发生时的控制结构。

<!-- English original
<a id="ref-ch12_fig08"></a>
![Diagram illustrating the control structure during the misnamed cities incident, showing hierarchical relationships and control–feedback loops among the Dataset Import Team, Engineering, Geospatial Data Specialists, and Maps Database.](assets/sre2_1208.png)
-->

<a id="ref-ch12_fig08"></a>
![事件发生时的控制结构，展示数据集导入团队、工程团队、地理空间数据专员和地图数据库间的层级关系与控制—反馈回路。](assets/sre2_1208.png)

<!-- English original
**Figure 12-8. The control structure at the time of the misnamed cities incident**
-->

**图 12-8　城市名称标注错误事件发生时的控制结构**

<!-- English original
Our STPA example showed one part of the associated control structure, a single control–feedback loop. Here you can see that a full control structure consists of several control–feedback loops and often multiple levels of hierarchy. In a control structure, authority increases as you move up, so the dataset import team and engineering controllers have the most authority.
-->

前面的 STPA 案例只展示了控制结构的一部分，也就是一个控制—反馈回路。完整的控制结构由多个回路组成，往往还有多个层级。层级越高，控制权限越大。在这个例子中，数据集导入团队和工程团队这两个控制器拥有最高权限。

<!-- English original
In CAST, it’s important to specify the responsibilities of each controller that are relevant to the incident. Here’s what this looks like for the misnamed cities incident:
-->

CAST 需要明确各控制器与事件相关的职责。城市名称标注错误事件涉及以下控制器和受控过程。

<!-- English original
**Maps database**
-->

**地图数据库**

<!-- English original
The Google Maps model of the real world serves as the controlled process. Our analysis primarily investigated why this model was updated with incorrect city names, leading to a hazardous state. For this purpose, the Maps database is considered to contain all relevant city data, irrespective of its underlying storage mechanisms.
-->

Google 地图对现实世界的建模结果是受控过程。分析主要追查为什么错误的城市名称进入了模型，造成危险状态。为便于分析，地图数据库代表所有相关的城市数据，底层的具体存储机制可以暂不考虑。

<!-- English original
**Geospatial data specialists**
-->

**地理空间数据专员**

<!-- English original
The team of geospatial data specialists is responsible for identifying and reporting problems in candidate datasets before import into the Maps database, using its evaluation policies and tools.
-->

地理空间数据专员依据评估策略，借助评估工具在候选数据集导入地图数据库之前发现并报告问题。

<!-- English original
**Dataset import team**
-->

**数据集导入团队**

<!-- English original
The dataset import team is responsible for setting the import policy. It owns the tools and authorizes dataset imports based on evaluations by the geospatial data specialists.
-->

数据集导入团队制定导入策略、负责工具，并根据地理空间数据专员的评估结果授权导入。

<!-- English original
**Engineering**
-->

**工程团队**

<!-- English original
The engineers are responsible for managing the data ingestion infrastructure and reverting datasets. They advised the dataset import team on data correction while the incident was ongoing.
-->

工程团队管理数据摄取基础设施，并负责回滚数据集。事件期间，他们为数据集导入团队提供数据修正建议。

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

我们首先假定，无论是人还是软件，控制器在当时都有理由那么做。这样可以减少事后偏见，避免指责个人妨碍团队从事件中学习。正如 Nancy Leveson 所说，「指责是安全的敌人。」<sup><a id="ref-id1989-marker"></a>[4](#ref-id1989)</sup> 指责当事人、要求他们别再犯错，或者换一个人负责，都难以防止事件重演。同一个系统既然让原来的决定看起来合理，也很可能让接替者作出同样的选择。

<!-- English original
Understanding the causal factors behind unsafe behavior allows us to create more effective recommendations. Rather than simply telling people to “stick to the instructions,” we can redesign the control structure—and therefore the system—to help them make safer decisions.
-->

只有了解不安全行为背后的因果因素，才能提出更有效的建议。我们可以重新设计控制结构，让系统帮助人们作出更安全的决定。

<!-- English original
The first part of the individual controller analysis establishes what happened by examining the controller’s responsibilities and how the controller’s actions or inactions contributed to the incident. The contributions are described neutrally, avoiding subjective or judgmental words like “should have” or “failed to,” which introduce hindsight bias.
-->

分析单个控制器时，先弄清发生了什么。回顾控制器的职责，再考察它采取或没有采取的行动怎样影响了事件。描述这些影响时，避免使用「本该」或「未能」等带有评判的措辞，以减少事后偏见。

<!-- English original
The second part of the analysis explains why the behavior occurred, focusing on the mental model gaps and other contextual causal factors. The gaps in mental models, such as incorrect beliefs about the system, lead to unsafe decisions. These models are often shaped by contextual factors such as delayed feedback, misaligned incentives, ineffective training, limited resources, or conflicting goals.
-->

第二部分是解释行为为什么会发生，重点找出心智模型与实际状态之间的偏差，以及其他与情境有关的因果因素。控制器如果误判系统状态，就可能作出不安全的决定。反馈延迟、激励不一致、培训无效、资源有限或目标冲突等，都可能影响人员的心智模型。

<!-- English original
When the controller is software, explaining its behavior requires examining the software’s design and the designers’ assumptions about how that design would ensure safe behavior, which in hindsight were incorrect.
-->

分析软件控制器时，要检查软件设计，弄清设计者当时基于哪些假设判断软件将安全运行，以及这些假设为何不成立。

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

与事后复盘相比，CAST 对城市名称错误事件的因果因素作出了更完整的解释。以下是针对数据集导入团队开展控制器分析的部分发现。

> **数据集导入团队如何促成事件及其因果因素**
>
> **发生了什么**
>
> 职责包括：
>
> - 管理整个数据集导入流程，包括排定优先级、制定策略和授权导入。
> - 督导地理空间数据专员发现并处理数据和工具问题。
> - 监督导入后的审查，并处理升级事项。
>
> 对事件的影响包括：
>
> - 制定的数据导入策略主要在美国人口普查数据集中大范围出现问题时有效。
> - 导入了包含错误城市名称的美国人口普查数据集。
>
> **为什么会这样**
>
> 心智模型的偏差：
>
> - 相信地理空间数据专员使用的导入策略足以有效评估美国人口普查数据集。
> - 认为数据集已准备好导入。
>
> 情境因素：
>
> - 美国人口普查局一直被当作可信数据源，以往成功导入其数据集的经验加强了这种信任。
> - 以往的问题分布较均匀，团队因此认为小样本也有代表性。最终，抽样遗漏了全部六个出错的州，团队误以为整个数据集都没有问题。
> - 导入策略所用的评估工具只能发现大范围的数据问题。多个范围小但影响大的问题同时出现时，工具没有识别出来。

<!-- English original
Notice the findings on the dataset import team’s beliefs and assumptions at the time of the incident. This information, which wasn’t present in the postmortem, is crucial for learning and for proposing recommendations to truly address the systemic issues. Other causal factors not identified in the postmortem included:

- The import policy lacked centralized documentation for optional tools, making it difficult for geospatial data specialists to know when to use them. They were unaware of a tool that could have detected the special character issue, since its use wasn’t part of the policy.
- Lack of tooling search support for cities with “(balanced)” in their names required creating ad hoc scripts during the incident response.
-->

请注意，分析记录了数据集导入团队当时的判断和假设。这些信息没有出现在事后复盘中，却对理解事件和真正解决系统性问题至关重要。CAST 还找到了复盘遗漏的其他因素。

- 导入策略没有集中记录可选工具及其适用条件，地理空间数据专员很难知道什么时候该用哪项工具。有一项工具本来可以发现特殊字符问题，但导入策略没有要求使用，专员也就不知道它。
- 工具无法搜索名称带有「(balanced)」的城市，响应人员只好在事件处理中临时编写脚本。

<!-- English original
CAST is a teachable and repeatable method—many people have successfully used it to discover causal factors that are often missed in a traditional postmortem. While it’s possible that these causal factors could have been found in a traditional postmortem, the discovery relies heavily on the learned experience of the postmortem authors.
-->

CAST 可以教学，也可以重复应用。许多人用它发现了传统事后复盘经常遗漏的因果因素。传统复盘也有可能发现这些因素，不过往往很依赖复盘撰写者的个人经验。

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

CAST 接下来从整体上分析控制结构，找出那些影响*所有*控制器行为的*系统性因素*。这些因素最终使系统进入危险状态并造成损失。识别它们有助于提出覆盖范围更广的建议，改进整个系统的控制，而非只纠正个别动作。可以用几类常见的系统性因素来引导分析。<sup><a id="ref-id1990-marker"></a>[5](#ref-id1990)</sup> [表 12-2](#ref-ch12_table_02)列出了其中一些因素及其含义。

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

**表 12-2　常见的系统性因素**

| **系统性因素** | **分析重点** |
| --- | --- |
| 安全文化 | 高层管理者的价值观和文化假设如何影响促成事件的决策。 |
| 沟通与协调 | 各组成部分的沟通与协调方式如何造成行动不一致、不到位或遗漏。 |
| 变更管理 | 现有的计划变更策略为什么未能防止事件。 |
| 安全信息系统 | 控制器履行职责所需的关键安全信息是否完整、易于获取。 |
| 环境变化 | 哪些未受控制的环境变化促成了事件。 |

<!-- English original
[Figure 12-9](#ref-ch12_fig09) illustrates a layered incident model, highlighting the critical influence of systemic factors in incident occurrence. At its core, an incident begins with adverse events, which are encircled by the behaviors of all controllers—both human and software—that produced these events. Moving outward, the next layer encompasses the causal factors that shaped the behaviors of these controllers. Finally, the outermost layer reveals the systemic factors, which create the conditions for these causal factors to exist.
-->

[图 12-9](#ref-ch12_fig09)展示了一个分层事件模型，突出系统性因素对事件成因的影响。最内层是已经发生的不良事件。外面一层是导致这些事件的所有人工及软件控制器的行为，再往外是影响这些行为的因果因素。最外层则是系统性因素，它们为因果因素创造了存在的条件。

<!-- English original
<a id="ref-ch12_fig09"></a>
![Diagram showing a layered incident model where adverse events are surrounded by controllers' behaviors, influenced by causal factors, with systemic factors forming the outer layer.](assets/sre2_1209.png)
-->

<a id="ref-ch12_fig09"></a>
![分层事件模型，依次展示不良事件、控制器行为、影响这些行为的因果因素和最外层的系统性因素。](assets/sre2_1209.png)

<!-- English original
**Figure 12-9. A layered model of incidents (adapted from Leveson, Engineering a Safer World, 30)**
-->

**图 12-9　分层事件模型（改编自 Leveson 的《Engineering a Safer World》第 30 页）**

<!-- English original
So far the CAST analysis has followed this layered model, starting with the incident events and then individual controller behaviors. However, analyzing each controller individually is insufficient. While that might prevent unsafe behavior in a single part of the system from causing an incident, systemic factors can adversely affect the behavior of all controllers at once.
-->

到目前为止，CAST 分析一直沿着这个分层模型，从事件经过查到单个控制器的行为。但逐一分析控制器还不够。这样的分析也许能防止某一部分的不安全行为引发事件。系统性因素的影响范围更广，可能同时影响所有控制器的行为。

<!-- English original
By identifying these systemic factors, we gain a wider view of causality and can implement more effective measures that prevent a range of future incidents, not just the one being analyzed. For example, fixing a single causal factor—like reducing the technical debt in the part of the codebase where a bug was introduced—won’t address the systemic factor of prioritizing development speed over product stability. Systemic factors like this one can manifest in other unsafe behaviors across the organization, such as superficial design reviews or neglected testing.
-->

识别系统性因素后，我们就能更全面地理解成因，并制定可以预防一系列事件的措施而不是只解决了一个因果因素，如在引入缺陷的那部分代码中减少技术债务。未识别出开发速度置于产品稳定性之上这个系统因素，整个组织还会因为同一个系统性因素导致其他不安全行为，例如设计审查流于形式，或测试被忽视。

<!-- English original
CAST’s focus on systemic factors is the reason it is particularly well suited to finding emergent flaws due to complex component interactions. Because postmortems often trace a chain of events, they rarely identify the top-level systemic factors that CAST is designed to uncover.
-->

CAST 注重系统性因素，因此尤其适合发现组件相互作用时才会显现的缺陷。事后复盘如果主要追踪事件链，就很难找出 CAST 要识别的高层系统性因素。

<!-- English original
The CAST analysis of the misnamed cities identified several systemic factors, with environmental changes being the most critical.
-->

对城市名称错误事件进行 CAST 分析后，我们识别出多个系统性因素，其中最关键的是环境变化。

<!-- English original
Incidents often happen after a change. In this case, the primary systemic factor was an unplanned, gradual increase in the size of the external datasets the team received over several years. As the datasets grew, the control structure that had previously handled them effectively migrated to a higher-risk state, gradually rendering all the existing controls less effective and causing ripple effects across the entire system. [Figure 12-10](#ref-ch12_fig10) illustrates this effect.
-->

事件经常发生在变化之后。本案主要的系统性因素是，团队收到的外部数据集在数年间逐渐增大，而设计并未预计这种变化。随着数据集变大，原本有效的控制结构逐渐进入更高风险的状态。各项既有控制措施逐渐失效，影响扩散到整个系统。见[图 12-10](#ref-ch12_fig10)。

<!-- English original
<a id="ref-ch12_fig10"></a>
![Diagram showing how increased dataset sizes lead to data problems and ineffective import policies, impacting the dataset import team, geospatial data specialists, and engineering, with connections to a maps database.](assets/sre2_1210.png)
-->

<a id="ref-ch12_fig10"></a>
![数据集持续增大引发数据问题和导入策略失效，并影响数据集导入团队、地理空间数据专员、工程团队和地图数据库。](assets/sre2_1210.png)

<!-- English original
**Figure 12-10. How a gradual environmental change (the increase in dataset sizes) rendered the control structure less effective and allowed unsafe behavior to occur**
-->

**图 12-10　数据集逐渐增大这一环境变化削弱了控制结构，使不安全行为得以发生**

<!-- English original
Here are two examples of how the existing controls became ineffective:

- Growing datasets outpaced the geospatial data specialists’ import policies, which lacked clear sampling rules. The large US Census dataset could not be fully evaluated, leading to a departure from established procedures and a reliance on error-prone manual inspections.
- Outdated requirements for the geospatial data specialists’ evaluation tools meant they could not effectively handle growing datasets during import policy execution. Splitting the US Census data into state-level datasets resulted in a tool designed for large-scale regressions incorrectly classifying each as “small.” A “large” classification would have triggered a side-by-side evaluation, which could have detected the city name issues.
-->

下面是既有控制措施失效的两个例子。

- 数据集的增长超出了导入策略的处理能力，策略也没有明确的抽样规则。庞大的美国人口普查数据集无法得到全面评估。地理空间数据专员偏离了既定流程，只能依靠人工检查，但人工检查容易出错。
- 评估工具仍按旧要求设计，地理空间数据专员按导入策略执行评估时，工具无法有效应对变大的数据集。美国人口普查数据拆成州一级的数据集后，原本用于检测大规模数据质量下降的工具误把每份数据都归为「小规模」。如果归为「大规模」，就会触发并排比对，就有机会发现城市名称错误。

<!-- English original
Over time, the assumption that the system design could handle datasets of any size was proven invalid. To prevent control degradation, design assumptions must be continuously monitored and revisited as the system and its environment change.
-->

时间证明，系统设计能应对任意规模数据集的假设并不成立。系统和环境发生变化时，需要持续监测并重新审视设计假设，防止控制措施逐步失效。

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

充分理解事件的因果因素和系统性因素后，就要在组件和控制结构两个层面提出保障安全行为的建议。这样做有几个好处。

- 建议可以覆盖已识别的所有因素。
- 每项已经实施的建议都能追溯到对应的因果因素和系统性因素。
- 可以按照问题的紧迫程度、成本等标准为建议排序。

<!-- English original
To prevent a class of incidents caused by the increasing external dataset size, CAST recommendations focused on the entire dataset import system (the control structure) rather than individual behaviors. Therefore, the CAST recommendations were more numerous and impactful than the postmortem recommendations, and each could be traced back to the causal and systemic factors it addressed. The recommendations included:

- Redesign data import policy to manage increasing volumes using structured sampling based on churn/change rates, rather than random sampling. This requires establishing methods to determine these rates.
- Create individual probe alerts for frequently rendered map entities (not just cities) to provide rapid notifications of changes in otherwise stable data.
- Implement a policy to notify data providers (e.g., US Census Bureau) of incorrect data and recommend fixes. This, despite the initial cost, improves data quality and coverage for recurring imports like the US Census dataset, benefiting all <a id="ref-id1991"></a><a id="ref-id1992"></a>users of these public datasets.
-->

为了防止外部数据集持续变大引发一整类事件，CAST 的建议着眼于整个数据导入系统，也就是它的控制结构。因此，建议比事后复盘更多，影响范围也更广，而且能追溯到相应的因果因素和系统性因素。具体建议包括：

- 重新设计数据导入策略。数据量不断增加时，按数据变更率制定抽样方案，减少对随机抽样的依赖。为此需要先确定如何计算变更率。
- 为经常呈现的地图要素单独设置探测告警，城市以外的要素也要考虑。这样，原本稳定的数据一发生变化，团队就能迅速获知。
- 制定策略，将错误数据告知数据提供方（例如美国人口普查局）并建议修正。这会增加初期成本，但能改善周期性导入的数据质量和覆盖范围，让此类公共数据集的所有<a id="ref-id1991"></a><a id="ref-id1992"></a>使用者受益。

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

每位 SRE 工程师都知道，<a id="ref-id1993"></a><a id="ref-id1994"></a>大家往往通过最近一次重大事件来判断团队的表现，而防止故障的价值很难说清。做得好的 SRE 团队会主动参与可靠性工作。我们也有一些从用户角度反映系统可靠性的指标，例如客户受影响的累计小时数，或某段时间内收到错误的独立用户数。指标达标时，最难回答的问题之一是「怎么知道这不是运气好？」SRE 团队如何把工程工作和业务关心的结果联系起来？SRE 工程师当然乐见好运，但也清楚「希望并不是策略」。我们投入大量精力做有效的工程改进，让系统把问题挡在用户之前，并尽可能让问题在源头上就不发生。

<!-- English original
The practical challenge of safety engineering—or, if you like, “proactive reliability engineering”—in production systems is their massive complexity. By the time SREs are involved, the system is likely to have anywhere from tens to thousands of engineers working on all parts of it. The design is constantly being updated. The operational environment is changing and evolving. Products are launching, customers are using them in unexpected ways, and engineers are redeploying all of it as fast as possible.
-->

在生产系统中开展安全工程，也就是主动的可靠性工程，最大的实际挑战是系统极其复杂。SRE 团队介入时，往往已有几十到几千名工程师分别负责系统各处。设计一直在更新，运维环境不断变化，新产品持续上线。客户用产品的方式也超出预期，而工程团队在尽可能快地反复部署。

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

设想你能先到未来看看一个系统会发生哪些事件，再回到现在防止它们发生。有了一组清楚的故障场景，就能修改系统设计，消除其中的大多数。余下的可能受不可控条件影响，难以完全避免，但你可以事先设计有效的止血措施来限制损害，也可以设计反馈渠道，让人员和自动化系统知道当前情境该用哪项措施。系统以某种方式开始失效时，后续动作也都能以减小影响为目标。你会知道要监控什么、到什么阈值该发出哪种告警，以及该做哪些测试来验证系统行为的假设。

<!-- English original
All that may sound like impossible science fiction. It is, however, close to what you get from a thorough <a id="ref-haza_stpa_advs"></a><a id="ref-stpa_advant"></a>hazard analysis with STPA. While no method is perfect, we’ve seen that STPA can identify significantly more system flaws than other methods—especially those involving complex system interactions.
-->

这听起来像科幻故事，却接近一次充分的<a id="ref-haza_stpa_advs"></a><a id="ref-stpa_advant"></a>STPA 危害分析所能提供的结果。方法总有限制，但我们的经验表明，STPA 可以发现比其他方法更多的系统缺陷，尤其是复杂交互引起的缺陷。

<!-- English original
Hazard analysis fills gaps that exist in the other techniques that SREs use to engineer reliability into the system. It is a useful complement to these techniques, not a replacement for them. In fact, using them in combination is immensely powerful. Take Disaster Resilience Testing<a id="ref-id1995"></a> (see [“Training and Development”](10-Incident-Management-and-On-Call.md#ref-ch10_training_and_practice)), for example. A well-designed test provides actionable information about how a system responds when failures occur. SREs can see the repercussions of a violated assumption like “the database will always be available” or “the system will fail open when the quota manager is down.”
-->

危害分析可以弥补 SRE 工程师在设计可靠系统时所用其他方法的不足。把它们结合起来，效果很好。以灾难韧性测试<a id="ref-id1995"></a>（DiRT）为例，参见[培训与发展](10-incident-management-and-on-call.md#ref-ch10_training_and_practice)。设计良好的测试能提供可据以行动的信息，让团队了解故障发生时系统会怎样响应。SRE 工程师也能看到，当「数据库始终可用」或「配额管理器停机时系统将默认放行」等假设不成立，会发生什么。

<!-- English original
The first limitation on DiRT test effectiveness is our imagination. Coming up with testable scenarios and knowing which ones to execute is more art than science. We often realize that a test would be useful in the aftermath of a bad incident—one in which our assumptions about how the system should behave were violated in a way that maximized surprise. Of course, the old maxim that “the best time to run a DiRT test is before the incident happens, and the next best time is right now” holds true. However, using a hazard analysis technique like STPA will *uncover the assumptions in the system design* and give you all the information you need to design and execute a DiRT test without the incident actually occurring. STPA produces the details you need to execute complex sequences of actions that could lead to failures, including multistep actions, coordination between multiple controllers, feedback-driven initiation, and *n*th-order indirect effects. This rich dataset replaces the open-ended imagination process in DiRT test design with something more rigorous and comprehensive.
-->

DiRT 测试首先受限于我们的想象力。构思可测试的场景、选择值得执行的场景，通常很依赖经验。我们往往在一次严重事件后才意识到某个测试很有用，因为系统以意想不到的方式违背了设计假设。常言道，做 DiRT 测试最好的时候是在事件发生之前，其次就是现在。采用 STPA 等危险分析方法，可以*揭示系统设计中的假设*，让团队无需等到事件真的发生，就能设计并执行 DiRT 测试。STPA 能提供执行复杂动作序列所需的细节，例如多步操作、多控制器协调、由反馈触发的动作，以及多阶间接影响。借助这些信息，DiRT 测试的设计可以更严谨、更全面，也更少依赖开放式的想象。

<!-- English original
Another reason to add hazard analysis to the SRE discipline is that most other techniques can be applied only after a system has been built (or at least after the development process). There is no way to DiRT test a design document or to run fault injection on a design. In contrast, we can run STPA on a design that exists on paper, modeling the system as a control structure and looking for unsafe behavior just as we would in a fully implemented system.
-->

把危害分析纳入 SRE 实践还有一个理由：多数技术要在系统建成后才能运用，至少也要等到开发完成。设计文档无法运行 DiRT 测试，更无法接受故障注入。STPA 则可以分析纸面设计。我们能像分析已实现的系统一样，为设计建立控制结构，查找其中可能出现的不安全行为。

<!-- English original
The cost-effectiveness<a id="ref-id1996"></a> of catching problems during the design phase is obvious and well supported in the data. The cost of identifying and fixing a design flaw in the operational phase of a project—when the system is already running in production—is orders of magnitude higher than during the requirements or design phases. For example, a flaw that might take a team of engineers a full month to understand, fix, and deploy in a production system might take just one engineer one afternoon to fix in a design document. However, SRE has few tools that can be applied to design documents, aside from relying on experience to spot problems.

> **Replicating the Ability to Find Issues in Design Documents**
>
> A Googler relates this story:
>
> > As lead of a Google Docs SRE team, I worked with a senior engineer who had incredible foresight with designs. Whenever a team had a large new design, they would ask this person to be included in the review process. Without fail, the engineer would spot some significant weakness in the design. They could see when a requirement had been missed, or when the design would fail in a way that thwarted easy mitigation. This skill was valuable and much sought after, and the engineer was constantly asked to teach the skill to other SREs. They tried again and again, in design doc reading clubs and trainings. In the end, no one could come close. STPA, on the other hand, is something that anyone can learn. It’s a repeatable method that can be taught and replicated across an entire organization. At Google, we’ve found that after we teach engineers how to do STPA, they use systems thinking to spot design issues even when they aren’t doing a formal analysis.
-->

在设计阶段找出问题<a id="ref-id1996"></a>更经济，数据也支持这一点。系统已在生产环境运行时，识别和修复设计缺陷的成本，可能比在需求或设计阶段高几个数量级。比如，一个团队需要整整一个月才能在生产环境中理解、修复并部署某项改动，而一位工程师在设计文档中修正同一个问题，可能只需要一下午。不过，SRE 团队能直接用于分析设计文档的工具很少，发现问题往往要靠经验。

> **把发现设计缺陷的能力教给更多人**
>
> 一位 Google 员工分享了自己的经历。
>
> > 我担任 Google 文档 SRE 团队负责人时，有位资深工程师特别善于预见设计问题。团队每逢要评审大型新设计，都会邀请这位同事参加。对方总能找出某个明显的薄弱点，例如遗漏的需求，或一种发生后很难控制影响的失效方式。大家很看重这项能力，经常请这位工程师教给其他 SRE 工程师。对方在设计文档读书会和培训中尝试了很多次，最终还是没人能接近对方的水平。STPA 则是一种人人都能学习、也能在整个组织中反复应用的方法。在 Google，我们发现，工程师学会 STPA 后，即使不做正式分析，也会用系统思维发现设计问题。

<!-- English original
Another aspect of most SRE techniques that’s so obvious it’s easy to miss is that traditional techniques *all start with a failure*. Wheel of Misfortune trainings, fault injection, DiRT tests—these all start with something that fails or is in an abnormal state. This is so obvious that it hardly seems worth pointing out. However, if we really want to anticipate all the ways a system can fail, we have to include scenarios where no component fails but the system still can’t meet its goals. This is exactly how the Google Maps incident played out. No one component failure led to the problem—the people making the update followed established procedure, and the software ran as normal, but the incident occurred anyway. A good top-down hazard analysis technique like STPA can identify cases where components work as designed but interact in a way that results in a loss.
-->

大多数传统 SRE 技术有一个很容易被忽视的共同点：*都从失效出发*。不幸之轮演练、故障注入和 DiRT 测试，往往都从某个部分失效或处于异常状态开始。但如果真要预判系统无法达到目标的所有方式，就要考虑各组件都正常运行却仍出问题的情形。Google 地图事件正是如此。人员更新数据时遵循了既有流程，软件也正常运行，事件仍然发生了。STPA 这类自顶向下的危险分析，可以找出各组件都按设计工作、因相互作用却仍造成损失的场景。

<!-- English original
Finally, SREs need techniques to analyze <a id="ref-humact_hazana"></a>human actions. Humans are some of the most complex components in a system. As designers, we often try to push them out to the margins. It’s common to see an action item in a postmortem to replace a human’s manual action with automation. However, we have not fully removed humans from the loop in any of our system designs—at least, not yet! In mature production systems where we’ve gone through many years of automating manual interventions, the remaining human actions are all either highly abstracted (e.g., an engineer makes a tiny change to a high-level configuration, which gets transformed and expanded into a complex sequence of actions taken across the system) or exceptional (e.g., the system is in an abnormal state, and we involve humans to restore system function). In both cases, we put the humans under immense pressure:

- In the normal case (changing the high-level configuration), we ask people to reason about complex *n*th-order effects stemming from seemingly trivial changes. The system design has everything to do with how successful their actions will be.
- In the exceptional case (humans must fix an abnormal system state), we ask them to think fast about how to restore the system. Again, the system design will have everything to do with how successful they are.
-->

最后，SRE 团队也需要分析<a id="ref-humact_hazana"></a>人的行动。人是系统中最复杂的组成部分之一。设计者常设法减少人的介入，事后复盘也常建议用自动化取代手工操作。但到目前为止，我们的设计仍没有让人完全退出控制回路。在历经多年自动化建设的成熟生产系统中，保留下来的人为动作通常要么高度抽象，例如对一项高层配置的微小改动会展开成一系列跨系统操作；要么发生在特殊情况下，例如系统异常，需要人为恢复功能。两种情况都会给人带来很大压力。

- 在常规情况下，我们要求工程师判断一个看似很小的高层配置变更会带来哪些多阶影响。系统设计在很大程度上决定了工程师能否作出正确判断。
- 在异常情况下，我们要求工程师迅速判断怎样恢复系统。系统设计同样在很大程度上决定了恢复能否成功。

<!-- English original
We know observability is a key part of <a id="ref-id1998"></a>good system design. What remains difficult is determining exactly what a human needs to know to operate the system safely. With STPA, we can methodically explore what people need to know about the state of the system in order to make safe decisions.

> **What “Obvious” Questions Don’t Get Asked?**
>
> We used STPA to analyze a design involving a significant change to Google’s Remote Procedure Call (RPC) <a id="ref-id2001"></a>system. The change had not yet been implemented. One of the goals of the new design was to allow interoperability between all language runtimes, and between separate internal production environments. Early in the analysis, we came up with a key question: “What should happen if the system is in a state where it can’t maintain interoperability?” Perhaps a change to one of the runtime libraries or a networking change leads to some part of the interoperable mesh getting cut off. The design didn’t address this state. Continuing the STPA process, we raised the question of what observability channels and hedging actions needed to exist to restore full interoperability. While it might seem obvious now, as you’re reading about it, this question had not previously been asked in the design process.
-->

可观测性是<a id="ref-id1998"></a>良好系统设计的关键组成部分。难处在于，如何准确确定人需要知道哪些信息，才能安全地操作系统。借助 STPA，我们可以系统地检查决策者需要了解哪些系统状态。

> **哪些看似显而易见的问题没人问过？**
>
> 我们曾用 STPA 分析 Google 远程过程调用（RPC）<a id="ref-id2001"></a>系统的一项重大设计变更，当时变更尚未实现。新设计的一个目标是让各种语言运行时能够互操作，也让彼此独立的内部生产环境能够互通。分析刚开始不久，我们就提出了一个关键问题：如果系统无法维持互通，应该怎样处理？运行时程序库的更新或一次网络变更，都可能让原本互通的一部分系统与其他部分断开，而设计没有考虑这种状态。继续分析时，我们问，还需要什么观测渠道和备用措施，才能恢复完整的互操作性？现在读来，这似乎是个显而易见的问题，但此前的设计过程里没人问过。

<!-- English original
STPA makes problems so obvious that they often seem like they would have been trivial to find without it. Yet we know from hard-earned production experience that we deploy <a id="ref-id2002"></a><a id="ref-id2003"></a>systems every day where the obvious questions haven’t been asked.
-->

STPA 会让有些问题显现得如此清楚，以至于人们以为不做分析也能轻松发现它们。但生产经验告诉我们，<a id="ref-id2002"></a><a id="ref-id2003"></a>每天都有系统在这些看似显而易见的问题还没人问过时就被部署了。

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

传统的安全关键行业已证明，回顾性的<a id="ref-castadvant"></a><a id="ref-accana_cast_advant"></a>CAST 有助于从重大事件中尽量多地学习。但我们最初把它应用到极为复杂的软件系统时，并不容易。开展内部评估时，外界关于 CAST 在软件密集型系统中应用的资料很少。其他领域虽已有成功案例，却缺乏适合我们场景的指导。

<!-- English original
However, after gaining experience using CAST to analyze several incidents, we’ve concluded the method is well suited to uncovering the causal factors underlying unexpected behavior in complex software systems like ours. The findings of CAST are consistently more complete than those of traditional postmortems due to two fundamental differences.
-->

积累了几次 CAST 分析的经验后，我们发现，它很适合找出复杂软件系统中意外行为背后的因果因素。CAST 的发现往往比传统事后复盘更完整，主要有两个原因。

<!-- English original
First, traditional postmortems based on linear causality result in a superficial analysis focused on event chains and root causes. CAST, which is based on the underlying STAMP causality model, moves beyond this to examine the causal and systemic factors that shaped the decisions and led to those events.
-->

第一，基于线性因果关系的传统复盘容易把分析停留在表面的事件链和根本原因上。CAST 采用 STAMP 因果模型，还会考察哪些因果因素和系统性因素影响了决策，继而促成这些事件。

<!-- English original
Second, because of the focus on systemic factors, CAST-driven improvement plans directly reflect the systemic and organizational nature of the findings. It’s common to see recommendations that address decision making at the top of the control structure—the high-level design and policy decisions made by management and leadership, which provide the greatest leverage for controlling the system behavior. Examples of these may include:

- Completely overhauling an internal process. For example, the misnamed cities incident required a full redesign of the existing dataset evaluation process. Other examples include overhauling the end-to-end development lifecycle, improving how SRE and product development teams work together, or revising the hiring rubric.
- Restaffing and clarification of team responsibilities. For example, CAST sometimes reveals that responsibilities were misaligned or inadequately fulfilled following a previous internal restructuring.
- Measuring the impact and completeness of post-incident improvement plans across the company. For example, you might want to measure whether improvements are actually implemented and whether they are effective.
-->

第二，由于 CAST 关注系统性因素，基于它提出的改进计划能直接反映问题在系统和组织层面的成因。很多建议都着眼于控制结构顶层的决策，也就是管理层制定的高层设计和策略。这些决策对整个系统行为的影响最大。例如：

- 彻底改造一项内部流程。本案需要重新设计整个数据集评估流程。也可能需要重整端到端的软件开发生命周期、改进 SRE 和产品开发团队的协作方式，或修订招聘评价标准。
- 调整人员配置，明确团队职责。CAST 有时会发现，此前的内部重组造成职责错配，或让某些职责未得到充分履行。
- 衡量公司各处的事件后改进计划是否完整、是否有效。例如，检查改进建议有没有真正实施，以及实施后是否发挥了作用。

<!-- English original
In contrast, traditional postmortems based on linear causality often produce recommendations focused narrowly on treating the symptoms of individual events. While these localized improvements are necessary, they are insufficient on their own because they fail to address the underlying systemic factors. Examples of such postmortem recommendations typically include:

- Adding missing tests to prevent bug reintroduction—but what about the development practices that allowed the bug in the first place?
- Transferring on-call support to a new team to ensure service availability response—but what about the company-level support model that allows understaffed teams to inherit business-critical services?
- Fixing the performance regression that increased API latency—but what about the production readiness evaluation that fails to enforce performance targets for a public API launch?
-->

基于线性因果关系的传统事后复盘，建议往往局限在某个事件的症状上。局部改进依然必要，但单靠这些措施很难解决底层的系统性因素。以下是常见建议及其还可以追问的问题。

- 补齐测试，防止同一种缺陷再次引入。哪些开发实践让缺陷当初进入了系统？
- 把值班交给有能力应对服务可用性问题的新团队。公司层面的支持模式为什么容许人员不足的团队接手业务关键服务？
- 修复导致 API 延迟增加的性能退化。生产就绪评审为什么在公开 API 上线时没有强制落实性能目标？

<!-- English original
Incident postmortems allow you to inspect the spills and shattered glass on the table’s surface. The focus is on cleaning up the mess (fixing the events) and applying a fresh protective coat to that specific area, hoping the same mess won’t happen again.
-->

可以把事件想成桌上洒了水、摔碎了玻璃杯。传统事后复盘往往着重清理桌面、修复事件造成的问题，再为出事的那一小块桌面加一道防护，希望相同的问题不再发生。

<!-- English original
CAST not only notes the spills and shattered glass of the surface, but it also forces you to look under the table and examine its structural foundation. CAST asks: “Why is the table wobbly? Why were the supporting legs (the control structure) misaligned? Why did we design a table where spills were inevitable?”
-->

CAST 会记录桌面的水渍和碎玻璃，还会查看桌子下面，检查支撑结构。它会追问：桌子为什么摇晃？代表控制结构的桌腿为什么没对齐？设计上为什么让杯子这么容易翻倒？

<!-- English original
In short: postmortems often <a id="ref-id2004"></a><a id="ref-id2005"></a>only fix the symptoms of a wobbly table; CAST ensures a better design for the next table.
-->

事后复盘常常<a id="ref-id2004"></a><a id="ref-id2005"></a>着重收拾摇晃的桌子造成的问题，CAST 则帮助我们把下一张桌子设计得更稳。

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

最后，<a id="ref-id2006"></a><a id="ref-id2007"></a><a id="ref-id2008"></a>[表 12-3](#ref-ch12_table_03)根据我们的实践经验，对比传统 SRE 方法与采用 STPA、CAST 的安全工程方法。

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

**表 12-3　传统 SRE 方法与安全工程方法（STPA／CAST）对照**

| **传统 SRE 方法** | **安全工程（STPA／CAST）** |
| --- | --- |
| 事件难以完全避免。投入监控、工具和培训，在事件发生时迅速发现并止血。 | 用 STPA 预判事件，识别系统缺陷，并在事件发生前优先修正最严重的缺陷。 |
| 开展事后复盘并跟进发现的问题。这往往属于事后处理症状。 | 从系统整体出发，在事件发生前找出并处理可能导致事件的因果因素。 |
| 按过往证明能减少事件的最佳实践和生产准则设计系统。 | 对系统设计开展危害分析，找出并补齐保障系统安全运行所需的要求。 |
| 自底向上识别问题，从单个事件推断系统中的共性问题。 | 自顶向下识别问题，先明确系统正确运行必须具备的条件，再找出系统行为不满足这些条件的各处。 |
| 处理复盘找出的所有根本原因，争取避免同类事件再发生。 | 用 CAST 识别影响事发决策的因果因素和系统性因素。处理这些因素，可以预防整类事件。 |
| 不指责的复盘有助于建立心理安全感，让团队尽可能从事件中学习。 | 要建立*有效*的复盘文化，既要避免指责个人，也要深入分析。用 CAST 找出影响当事人决策的因素。 |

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

本节介绍我们在 Google 的 SRE 团队中推广 STPA 前瞻性危害分析和 CAST 回顾性事故分析时积累的经验。采用这些方法也意味着转向系统思维。工程师哪怕只参加一次分析，对生产系统或设计的看法也可能发生改变。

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

在 Google，<a id="ref-id2009"></a>即使缩小范围开展 STPA，也已经取得显著成效。日本 Google 地图事件后的分析是其中一例。引入 STPA 后，我们逐渐扩大认知、建设培训、争取支持者，并用实践说明这是一种能够主动预判软件事件且投入回报很高的方法。我们还从其他行业和学术界的推广者那里了解了采用 STPA 的困难及有效做法。

<!-- English original
One of the biggest challenges with pitching STPA to your organization is that its value is not immediately clear or easy to grasp. The value of STPA is diverse and nuanced—it includes the new perspective gained from systems thinking, a new way to model software systems that enables deeper understanding, a method to thoroughly explore the space of unknown unknowns, and more. For someone involved in making decisions about resources and funding who sees many project proposals in a given planning period, a 15-minute pitch on STPA might initially make it sound like a miracle cure, leading to skepticism. We have encountered many industry stories of STPA advocates working for years to convince their organizations to adopt it—this is not an isolated challenge.
-->

在组织内介绍 STPA 时，一大难点是它的价值难以在短时间内说清。它带来的收益有多个层次，包括系统思维提供的新视角、能加深理解的软件系统建模方法，以及有助于系统查找那些事前连风险本身都意识不到的问题的方法。决策者在一个规划周期里往往要看很多资源和经费相关的提案。仅用 15 分钟介绍 STPA，很容易讲得像在推销一种包治百病的办法，引发质疑。我们听说过多个行业的推广者花了数年才说服组织采用它，这并不是个别情况。

<!-- English original
Starting from <a id="ref-stpa_intorg_cst"></a>the top, one crucial selling point for adopting STPA is the immense return on investment achieved by applying it during the design phase. Leaders universally recognize that learning from incidents is inherently expensive, with costs manifesting in two ways: the direct impact cost (lost revenue, damaged customer trust, regulatory exposure) and the often more significant opportunity cost as engineering bandwidth is diverted from feature development to implementing postmortem remediation tasks. This illustrates the hidden cost of incidents: the cost of design flaws increases exponentially over time. [Figure 12-11](#ref-ch12_fig11) visually confirms this principle, demonstrating qualitatively how the opportunity cost of fixes increases as flaw discovery shifts later in the development cycle.
-->

从管理层推动采用时，<a id="ref-stpa_intorg_cst"></a>一个有说服力的理由是，设计阶段应用 STPA 能带来很高的投资回报。管理者普遍明白，从已经发生的事件中学习代价很高。除了收入损失、客户信任受损和监管风险等直接成本，还要考虑工程人员因此暂停功能开发、转去实施事后改进措施的机会成本，这比直接成本要更高。这就是事件的一项隐性成本，设计缺陷处理得越晚，成本就可能以指数级增长。[图 12-11](#ref-ch12_fig11)定性展示了在开发周期的不同阶段才发现缺陷时，修复的机会成本如何变化。

<!-- English original
<a id="ref-ch12_fig11"></a>
![Diagram illustrating how the cost and complexity of fixing design flaws increase as they are discovered later in the development cycle, emphasizing higher opportunity costs in production.](assets/sre2_1211.png)
-->

<a id="ref-ch12_fig11"></a>
![设计缺陷在开发生命周期中发现得越晚，修复越复杂，成本越高，在生产阶段修复的机会成本尤其高。](assets/sre2_1211.png)

<!-- English original
**Figure 12-11. The hidden cost of incidents (coarse approximation, adapted for Google from John Thomas’s “System Safety and STPA” class materials \[2021\] based on data from the 2018 SEI report “ROI Analysis of the System Architecture Virtual Integration Initiative”)**
-->

**图 12-11　事件的隐性成本。此处仅为粗略估算，资料改编自 John Thomas 的《系统安全与 STPA》课程材料\[2021\]，其数据来自 SEI 2018 年报告《系统架构虚拟集成计划的投资回报分析》。**

<!-- English original
So here’s the challenge: if a postmortem teaches us where we have gaps or flaws in our system design, can we move that learning earlier in the product lifecycle so that it happens at the cheapest possible point? Or at the very least, can we move the learning up so that it occurs before an outage happens, allowing us to avoid the crisis engineering mode?
-->

事后复盘能揭示设计缺口。我们能否把这些学习提前到产品生命周期中成本最低的阶段？至少，能否在服务中断前就发现这些问题，避免团队进入紧急救火状态？

<!-- English original
By leveraging STPA to anticipate incidents during the design phase, we minimize opportunity cost—a concept illustrated qualitatively in [Figure 12-12](#ref-ch12_fig12). We can demonstrate to leaders that the marginal investment in applying STPA during design (slightly increased opportunity cost) yields a substantial ROI over time. By preemptively preventing future incident costs, we ensure engineering resources (otherwise spent on postmortem fixes) are immediately redirected to core feature development. In the end, STPA allows us to <a id="ref-id2010"></a>trade fewer incidents for more features.
-->

在设计阶段用 STPA 预判事件，可以尽量降低机会成本，[图 12-12](#ref-ch12_fig12)对此作了定性说明。我们可以向管理层说明，设计时应用 STPA 所增加的少量投入，长期会产生可观的回报。提前防止事件，也能让原本要用于事后修复的工程资源直接投入核心功能开发。<a id="ref-id2010"></a>最终，团队能减少事件，也能交付更多功能。

<!-- English original
<a id="ref-ch12_fig12"></a>
![Diagram illustrating how STPA shifts the discovery of design flaws to earlier stages in the software lifecycle, reducing the opportunity cost of production fixes.](assets/sre2_1212.png)
-->

<a id="ref-ch12_fig12"></a>
![STPA 将设计缺陷的发现提前到软件生命周期的早期，降低在生产阶段修复缺陷的机会成本。](assets/sre2_1212.png)

<!-- English original
**Figure 12-12. By shifting design flaw discovery to the earliest stages of the software lifecycle, STPA minimizes the opportunity cost of production fixes**
-->

**图 12-12　STPA 让团队更早发现设计缺陷，降低生产阶段修复问题的机会成本**

<!-- English original
In our <a id="ref-id2011"></a>experience, we’ve also achieved success from the bottom up: working with individual contributors who see the value of STPA, are willing to try it out, and later promote its effectiveness to their peers and managers. Rather than pitching STPA and trying to explain how it works, we’ve had more success presenting a successful analysis and a significant finding that nobody had discovered previously. After the impact of this presentation, we then add, “By the way, we found this using a new technique that’s really good at anticipating incidents due to complex system interactions.” As more teams hear about STPA and run successful analyses, and the demand for STPA grows, it becomes easier to find sponsors. As you start introducing STPA to your organization, identify the innovators—people who immediately see value and potential, and want to learn more or try it out on their own systems.
-->

我们的经验是，<a id="ref-id2011"></a>从一线自下而上推动也能成功。可以和看得到价值、愿意尝试的工程师合作，再由他们向同事和管理者介绍成效。我们发现，先展示一项成功分析和此前无人发现的重要问题，比直接介绍 STPA 的原理更容易引起兴趣。听众看见成效后，我们再说明，发现这个问题所用的新方法，擅长预判复杂系统交互引发的事件。了解 STPA 的团队越多，成功分析的案例越多，需求就越大，也更容易争取支持。起步时，可以先找那些看得到价值、想进一步了解或愿在自己系统中尝试的人。

<!-- English original
As you talk to others about STPA, you’ll encounter people who have heard or read something about why it doesn’t work or is impractical. While there is certainly a learning curve and it takes effort to learn how to apply STPA successfully to software systems, you’ll also encounter some common misconceptions, and it helps to have some context when you hear these arguments. Importantly, many of these misconceptions are based on truths *in other industries*. Companies that design safety-critical systems, such as aircraft or manufacturing equipment, are often required by law to perform extensive safety engineering and fault analysis. These companies can afford to, for example, spend a year exhaustively analyzing and certifying an aircraft that will then be in service for many years. In contrast, the software industry is notorious for its fast pace of feature development and releases. The good news is that those of us in the software industry can still achieve tremendous benefit from applying STPA, even in a reduced fashion. With this background in mind, we present several<a id="ref-stpa_intorg_misconcpt"></a> misconceptions and their associated clarifications:
-->

和别人谈起 STPA 时，常有人听说过它不实用或没有效果。把它用到软件系统中确实需要学习和练习，但有些常见顾虑源于*其他行业*的做法。飞机、制造设备等安全关键系统的设计者通常需要依法进行详细的安全工程和故障分析。例如，企业可以花一年彻底分析并认证一架飞机，因为它此后会服役很多年。软件行业的功能开发和发布节奏要快得多。即使缩小分析范围，软件团队也仍能从 STPA 中获益。以下是<a id="ref-stpa_intorg_misconcpt"></a>几个常见误解。

<!-- English original
**Misconception: An STPA project requires weeks or months of investment from many engineers.**
-->

**误解一：一次 STPA 分析需要很多工程师投入数周甚至数月**

<!-- English original
This misconception likely comes from STPA’s original application to safety-critical systems, such as in the aerospace and nuclear power industries. In these industries, where design flaws can lead to loss of life, there are strict requirements for safety analysis, and months of exhaustive analysis are justified. Outside of these requirements, the duration of an STPA project is primarily governed by scope and SME availability. For noncritical software and human systems, you can reduce the time required to run STPA by narrowing the scope of the analysis—for example, by prioritizing only the most critical UCAs. At Google, thanks to investment in training a few STPA experts and increased efficiency through experience, we have successfully completed limited-scope STPAs in less than a week, with only one or two SMEs.
-->

这种印象可能源于 STPA 早期在航空航天、核电等安全关键行业的应用。设计缺陷可能造成人员伤亡，这些行业对安全分析有严格要求，花几个月做充分分析合乎情理。在这些要求之外，分析时间主要取决于范围和领域专家能否参与。对非安全关键的软件和人工系统，可以把范围收窄到最重要的不安全控制动作。Google 培训了一些 STPA 专家，也在实践中提高了效率。我们曾只邀请一两位领域专家，在不到一周的时间里完成有限范围的 STPA 分析。

<!-- English original
**Misconception: STPA does not identify novel design flaws.**
-->

**误解二：STPA 找不出原本未知的设计缺陷**

<!-- English original
When we run STPA, domain experts outside the analysis often look at the results and say that the identified design flaws are obvious. This is another example of hindsight bias. Our experience shows that when SMEs participate in STPA and model their systems using control–feedback loops, they frequently find design problems that were previously unknown. This method is effective for two main reasons. First, it shifts the focus from data flow (what the system does to achieve its goals) to inadequate control (what the system is not doing to prevent incidents). This is a helpful contrast to traditional analyses that focus only on how data moves through the system. Second, STPA allows for the analysis of interactions between *people* and software, in contrast to traditional analyses that focus on just the software parts. These human factors analyses are a significant source of novel design flaw discoveries.
-->

没参与分析的领域专家看了结果，常会觉得这些设计问题很明显。这是事后偏见的一个例子。我们的经验是，领域专家参加分析并用控制—反馈回路建模时，经常发现原先不知道的设计缺陷。原因有两点。首先，STPA 的关注点从「数据怎样流动、系统怎样实现目标」转到了「系统缺少哪些约束、为何没能防止事件」。其次，它能分析*人*和软件之间的交互，范围超过只看软件组件的做法。对人为因素的分析是发现未知设计缺陷的重要来源。

<!-- English original
**Misconception: If I run STPA, I’ll end up with a huge list of issues and vulnerabilities. My backlog is filled with fixes for things I already know about, so it will be difficult or impossible to justify addressing all those issues.**
-->

**误解三：STPA 会找出大量问题，而现有待办任务已经排满，没办法处理这么多新问题**

<!-- English original
Again, you don’t necessarily have to run an exhaustive STPA. You might end up with only a few findings, but those findings might involve significant risks! However, there’s a more subtle argument here: suppose you do end up with a long list of findings. While seeing so many vulnerabilities listed together might be scary, it’s also really powerful—you might realize that the known risk you’ve been spending significant resources to mitigate pales in comparison to a newly discovered risk. Even more impactful, we often discover patterns in STPA results where a single mitigation eliminates an entire class of vulnerabilities.
-->

STPA 可以在有限范围内开展。即使只找到几个问题，也可能涉及重大风险。如果发现确实很多，集中看到这些薄弱点也有价值。团队可能在集中梳理时意识到，自己一直投入大量资源控制的已知风险，其重要性远低于 STPA 新发现的风险。进一步观察还常能发现共性，从而用一项改进措施消除整类薄弱点。

<!-- English original
Additionally, applying STPA during the design phase can produce a list of design flaws that are often simple to resolve, sometimes requiring only minor edits to the design document or diagrams. Making these simple fixes at this stage represents the most economical use of engineering resources, compared to more costly incident response and post-incident remediation efforts.
-->

在设计阶段开展 STPA 时，许多发现通常比较容易修正。有时只要略改设计文档或图示即可。和事件响应及事后整改相比，这时投入工程资源更经济。

<!-- English original
Finally, consider the core objective of your analysis: is the goal to maximize learning about the system, or merely to minimize the number of required mitigations? If the objective is learning, then a comprehensive list of causal factors and associated required mitigations is expected. Moreover, not all required mitigations need immediate action; some will be quick wins, while others will be long-term projects. Therefore, the outputs of STPA are useful for organizing your plans and allocating resources.
-->

最后，先明确分析的主要目标。团队是想充分了解系统，还是只想把必须实施的风险控制措施减到最少？如果目标是学习，那么得到一份完整的因果因素及相应风险控制措施的清单很正常。清单上的措施也可以分期落实，有的可快速完成，有的需要长期项目。STPA 的结果正好能帮助团队安排计划和分配资源。

<!-- English original
**Misconception: To lead an analysis using STPA, you need years of formal training.**
-->

**误解四：主导 STPA 分析需要多年正规培训**

<!-- English original
While it’s true that you can’t learn to run a maximally efficient and effective STPA process from a single tutorial or class, you can still achieve benefits from your first efforts to apply STPA. The Maps data updates approval STPA, described earlier in this chapter, is an example of an early STPA we ran. The Googlers running the analysis had little experience with STPA, and although it took longer than it might have with an experienced team, the analysis was still successful. When you’re in the early stages of learning STPA, it’s important to seek expert guidance (e.g., the courses and certification from the [STAMP Institute](https://home.stamp-institute.com)) to ensure that you are following the methodology correctly. In our case, this initial success provided the momentum to keep going with additional STPA projects in other areas. Since these initial analyses, we have gained enough experience to run STPA on our own, and we are continually improving our efficiency and <a id="ref-id2012"></a>effectiveness.
-->

仅凭一份教程或一堂课，确实很难把 STPA 做得又快又好。但初次尝试也能带来收益。本章前面介绍的地图数据更新审批分析就是我们的早期尝试。参与人员经验很少，花的时间比熟练团队长，但分析依然成功。刚开始学习时，适合请专家指导，例如参加 [STAMP Institute](https://home.stamp-institute.com) 的课程和认证，以确保方法用得正确。第一次的成功鼓励我们在其他领域继续开展分析。如今我们已经能独立开展 STPA，并持续提高效率和<a id="ref-id2012"></a>成效。

<!-- English original
You’ve seen some of the common<a id="ref-id2013"></a> friction points and arguments against STPA, and you’re ready with counterarguments. Now you’re ready to try it for yourself to hopefully get some results you can use to convince others. There are two important points to keep in mind: choose the system to analyze wisely, and fail fast.
-->

了解了<a id="ref-id2013"></a>采用 STPA 常见的阻力和疑虑后，就可以亲自试一试，用实际结果说服其他人。记住两点：选好分析对象，尽早检验这一尝试是否有效。

<!-- English original
Choosing a system and scope for your first STPA analysis can mean the difference between impactful results and frustration. Here are a few suggestions based on our experience:

- Don’t choose a system that’s so simple and/or so well understood that the outcome of STPA (or any risk analysis, for that matter) will be obvious.
- Instead, choose a system that has previously demonstrated unexpected behavior or unanticipated complex interactions, and is likely to do so again—STPA excels at analyzing this kind of complexity.
- To maximize impact, identify system areas of concern. Choose areas with high-consequence problems, like risky phases of operation, or systems where you suspect there are many “unknown unknowns.”
- Choose a system that includes human interaction with automated controls—this often leads to interesting outcomes.
- Optionally, choose a system in the conception or early design phase. STPA is a powerful tool for identifying safety risks and design issues before a system has been built, and it makes a big impression when you can eliminate incidents just by changing a few sentences in a design document!
-->

第一次分析能否取得显著成效，很大程度取决于所选系统及分析范围。以下是我们的经验。

- 避免选择过于简单或大家已经非常熟悉的系统，否则风险分析的结果可能早已清楚。
- 选择曾出现意外行为或复杂交互、今后仍可能发生此类问题的系统。这正是 STPA 擅长分析的情形。
- 为取得更大成效，优先选风险后果严重的环节，例如高风险操作阶段，或存在许多事先无法预见的问题的系统。
- 选择人与自动控制交互的系统。这类分析常能带来新发现。
- 也可以选择正在构思或处于设计早期的系统。STPA 可在系统建成前找到安全风险和设计缺陷。有时只需改动设计文档中的几句话，就能防止事件。

<!-- English original
When getting started with STPA, also keep the <a id="ref-id2014"></a>principle of “fail fast” in mind. Start small, with a limited analysis and two or three participants. If the first analysis doesn’t produce interesting results, you can quickly run another one. Once you have gained experience and are consistently discovering new risks and system vulnerabilities, you can start running larger analyses. It’s better to fail fast after a day or two than to spend a few weeks running your first STPA with 10 or more engineers, only to have little to show for it—that kind of experience can significantly set back STPA adoption.
-->

起步时也要遵循<a id="ref-id2014"></a>「快速失败」原则。先请两三人做一次范围有限的分析。如果没得到有价值的发现，可以很快换个对象再试。等团队积累经验，能够持续发现新风险和系统薄弱点，再扩大规模。一两天内发现第一次试点不合适，比让十多名工程师花几周却没有明显收获要好。后者可能让推广困难许多。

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

确定 CAST 相较于传统复盘的<a id="ref-cast_introrg_demonst"></a>价值后，接下来要把它引入组织。公司可能长期沿用既有复盘方式，改变分析范式也要付出组织成本，因此推广并不容易。

<!-- English original
One way to encourage the early adoption of CAST is by demonstrating the method’s value in three key areas: impact, scalability, and efficiency.
-->

推动早期试用时，可以用三方面体现 CAST 的价值：改进成效、适用规模和分析效率。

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

可以用两种方式说明，相比基于线性因果关系的传统复盘，CAST 能带来更有分量的改进。

<!-- English original
**Tangible engineering projects**
-->

**可实施的工程项目**

<!-- English original
CAST analyses identify actionable engineering projects to reduce system risk. Leadership buy-in and resources are essential to implement recommendations, as insights are useless without action.
-->

CAST 分析可以导出能够真正实施、降低系统风险的工程项目。要落实建议，需要管理层支持并提供资源。分析所得只有落实到行动才有价值。

<!-- English original
**Side-by-side comparisons**
-->

**并排比较分析结果**

<!-- English original
Comparing CAST and postmortem results highlights CAST’s ability to reveal deeper insights and generate more impactful recommendations.
-->

把 CAST 的结果与事后复盘并排比较，有助于说明 CAST 如何获得更深入的发现并提出更有效的建议。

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

管理层往往会问，CAST 能否用于复杂的社会技术系统。我们已把它成功应用于涉及数百个软件组成部分和人员的事件，并整理了这些成功案例作为佐证。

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

管理层也关心 CAST 能否跟上紧凑的工作节奏。CAST 可能比传统复盘耗时，但可以随着分析推进随时分享发现和建议，让团队不用等最终报告就能获得有用信息。我们还汇总两种方法各自所需的投入，以便说明它们的长期投资回报。

<!-- English original
The CAST analysis of the misnamed cities incident described earlier showed that CAST is more expensive in terms of time, but it provides many more insights than a traditional postmortem (see [Table 12-4](#ref-ch12_table_04)). In addition, the insights from CAST are broader in scope than what we find when we look at the software components alone. CAST identified much deeper systemic issues that contributed to the incident, enabling us to see system-wide flaws and<a id="ref-id2015"></a> longer-term issues.
-->

上文的城市名称错误案例表明，CAST 耗时更多，发现也比传统事后复盘多，见[表 12-4](#ref-ch12_table_04)。它的分析范围也超出了软件组件本身。CAST 找到了促成事件的深层系统问题，使我们看到整个系统的设计缺陷，以及<a id="ref-id2015"></a>需要长期解决的问题。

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

**表 12-4　CAST 与事后复盘的投入和产出**

|  | **事后复盘** | **CAST** |
| --- | --- | --- |
| **参与人数** | 3 | 5 |
| **总工时** | 16 | 81 |
| **发现项数量** | 6 | 7 |
| **建议数量** | 8 | 22 |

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

本章介绍了如何用 STPA 开展前瞻性危害分析、如何用 CAST 开展回顾性事故分析，以及这两种方法对 SRE 工程师的价值。我们通过实例展示了两种方法的成效，也讨论了组织采用它们时可能遇到的困难和应对方式。本章只能提供入门概览，网上还有不少资料可以帮助读者深入学习或取得认证。详情可参阅[麻省理工学院系统安全与安保合作项目](https://oreil.ly/V6OrQ)。

<!-- English original
STPA and CAST have the potential to transform Site Reliability Engineering. As Ben Treynor Sloss discussed in [season 3, episode 3 of *The Prodcast*](https://sre.google/prodcast/#season3-episode3), STPA shifts proactive reliability toward pure engineering:

> The idea of, “I can tell you all of the outages that you’re going to have before they happen, and then you can decide how many of them you want to fix and how many of them you want to live with” as sort of an engineering choice, that’s incredibly interesting!
-->

STPA 和 CAST 有望改变站点可靠性工程的实践。Ben Treynor Sloss 在 [*The Prodcast* 第 3 季第 3 集](https://sre.google/prodcast/#season3-episode3)中谈到，STPA 能让主动保障可靠性更多地建立在工程判断上。

> 「如果我能在服务中断之前告诉你可能出现哪些中断，然后由你决定哪些要修、哪些可以接受，这就成了一种工程取舍。这个想法太有意思了。」

<!-- English original
We encourage you to learn more about STPA and CAST and try them out—even starting small, you can make an impact through greater understanding of your complex systems and gaining the opportunity to fix system issues before they cause incidents.
-->

我们鼓励读者继续了解并亲自尝试 STPA 和 CAST。哪怕只从很小的范围做起，也能加深对复杂系统的理解，争取在问题引发事件之前就把它解决。

<!-- English original
## Notes
-->

## 注释

<!-- English original
<a id="ref-id1944"></a>
<sup>[1](#ref-id1944-marker)</sup> Sidney Dekker, *The Field Guide to Understanding “Human Error”*, 3rd ed. (Ashgate, 2014).
-->

<a id="ref-id1944"></a>
<sup>[1](#ref-id1944-marker)</sup> Sidney Dekker，*The Field Guide to Understanding “Human Error”*，第 3 版，Ashgate，2014 年。

<!-- English original
<a id="ref-id1946"></a>
<sup>[2](#ref-id1946-marker)</sup> Nancy G. Leveson, [*CAST Handbook: How to Learn More from Incidents and Accidents*](https://oreil.ly/PSOfw), 2019.
-->

<a id="ref-id1946"></a>
<sup>[2](#ref-id1946-marker)</sup> Nancy G. Leveson，[*CAST Handbook: How to Learn More from Incidents and Accidents*](https://oreil.ly/PSOfw)，2019 年。

<!-- English original
<a id="ref-id1984"></a>
<sup>[3](#ref-id1984-marker)</sup> Betsy Beyer et al., *Site Reliability Engineering: How Google Runs Production Systems*, 1st ed. (O’Reilly, 2016), 169.
-->

<a id="ref-id1984"></a>
<sup>[3](#ref-id1984-marker)</sup> Betsy Beyer 等，*Site Reliability Engineering: How Google Runs Production Systems*，第 1 版，O’Reilly，2016 年，第 169 页。

<!-- English original
<a id="ref-id1989"></a>
<sup>[4](#ref-id1989-marker)</sup> Nancy G. Leveson, *Engineering a Safer World: Systems Thinking Applied to Safety* (MIT Press, 2011), 18.
-->

<a id="ref-id1989"></a>
<sup>[4](#ref-id1989-marker)</sup> Nancy G. Leveson，*Engineering a Safer World: Systems Thinking Applied to Safety*，MIT Press，2011 年，第 18 页。

<!-- English original
<a id="ref-id1990"></a>
<sup>[5](#ref-id1990-marker)</sup> Nancy G. Leveson, *An Introduction to System Safety Engineering* (MIT Press, 2023), 79.
-->

<a id="ref-id1990"></a>
<sup>[5](#ref-id1990-marker)</sup> Nancy G. Leveson，*An Introduction to System Safety Engineering*，MIT Press，2023 年，第 79 页。

<!-- English original
---

[← Previous](11-Learning-from-Incidents.md) · [Contents](00-00-Contents.md) · [Next →](13-00-Part-IV-Infrastructure-Design.md)
-->
