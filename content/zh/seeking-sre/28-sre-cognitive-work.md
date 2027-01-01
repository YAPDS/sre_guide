{
  "title": "第 28 章　SRE 中的认知工作",
  "heading": "第 28 章　SRE 中的认知工作",
  "weight": 37,
  "translationKey": "seeking-sre/28-sre-cognitive-work",
  "source": "https://learning.oreilly.com/library/view/seeking-sre/9781491978856/ch28.html",
  "previous": "27-psychological-safety-in-sre",
  "following": "29-beyond-burnout"
}

> **机器翻译**：本页为机器翻译初稿，部分内容已校订。

<!-- English original
# Chapter 28. SRE Cognitive Work
-->

<!-- English original
<a id="ref-sre_cognitive_work"></a>
-->

<a id="ref-sre_cognitive_work"></a>

<!-- English original
<em>John Allspaw and Richard Cook, Adaptive Capacity Labs</em>
-->

<em>John Allspaw 和 Richard Cook，自适应能力实验室</em>

<!-- English original
> <em><a id="ref-idm45637749739032"></a>…</em><em>irony that the more advanced a control system is, so the more crucial may be the contribution of the human operator.</em>
>
> Bainbridge, 1983.
-->

> <em><a id="ref-idm45637749739032"></a>…</em><em>讽刺的是，一个控制系统越先进，人类操作员的贡献就越重要。</em>
>
> Bainbridge，1983 年。

<!-- English original
<a id="ref-introduction-id00009"></a>
-->

<a id="ref-introduction-id00009"></a>

<!-- English original
## Introduction
-->

## 导论

<!-- English original
<a id="ref-ch28.html0"></a><a id="ref-ch28.html1"></a><a id="ref-ch28.html2"></a><a id="ref-ch28.html3"></a><a id="ref-ch28.html4"></a>The modern “system” is a constantly changing melange of hardware and software embedded in a variable world. Together, the hyperdistribution, fluctuant composition, constantly varying workload, and continuous modification of modern technology assemblies comprises a unique challenge to those who design, maintain, diagnose, and repair them. We are involved in exploring this challenge and trying to understand how people are able to keep our systems working and, in particular, how they make sense out of what is happening around them. What we find is both inspiring and worrisome. Inspiring because the studies reveal highly refined expertise in people and groups along with novel mechanisms for bringing that expertise to bear. Worrisome because the technology and organization are so often poorly configured to make this expertise effective.
-->

<a id="ref-ch28.html0"></a><a id="ref-ch28.html1"></a><a id="ref-ch28.html2"></a><a id="ref-ch28.html3"></a><a id="ref-ch28.html4"></a>现代系统由不断变化的硬件和软件组成，自身所处的环境也在变动。组件高度分散，组合经常变化，工作负载持续波动，系统本身也不断更新。这些特点给设计、维护、诊断和修复系统的人带来了独特的挑战。我们想了解人们如何让系统持续运行，尤其是如何理解周围正在发生的事。研究结果既令人振奋，也令人担忧。个人和团队具备非常细致的专业能力，并发展出了能发挥这些能力的新办法。与此同时，技术或组织的安排经常妨碍这些能力发挥作用。

<!-- English original
Together with our colleagues, we have studied people doing SRE work, the problems they face, the approaches they take, and the issues that arise in the middle. From a distance this work is often imagined as narrowly technical, even mundane. Examining the work as done, in contrast, reveals that SRE work is often stormy and sometimes dangerous.
-->

我们和同事研究了 SRE 工程师在做什么、遇到哪些问题、如何应对，以及过程中还会出现什么困难。从外部看，这似乎只是工作范围很窄的技术活，甚至会让人觉得平淡。但看清实际工作，就会发现它常常充满变数，有时还伴随着危险。

<!-- English original
This chapter gives a brief overview of what we think we now know about modern technology and the work of people who design, maintain, diagnose, and repair it. There are similarities between groups doing SRE work and those in working in other high-consequence domains. We conclude with some general suggestions about ways to better support the work and more specific suggestions about how to better characterize work in this demanding, conflicted environment.
-->

本章简要概述了我们认为我们现在对现代技术的了解以及设计、维护、诊断和维修技术人员的工作。从事 SRE 工作的小组与在其他高后果领域工作的小组之间有相似之处。最后，我们提出了一些关于如何更好地支持工作的一般性建议，以及关于如何在这个苛刻、冲突的环境中更好地描述工作的更具体的建议。

<!-- English original
<a id="ref-what_do_sre_people_doquestion_mark"></a>
-->

<a id="ref-what_do_sre_people_doquestion_mark"></a>

<!-- English original
## What Do SRE People <em>Do</em>?
-->

## SRE 人 <em>做什么</em>？

<!-- English original
<a id="ref-idm45637749721800"></a><a id="ref-idm45637749720168"></a>The names given to physical and virtual places where people congregate to confront incidents<sup><a id="ref-ch28fn1-marker"></a>[1](#ref-ch28fn1)</sup> (e.g., “war room” and “command center”) suggest that incidents sometimes have existential qualities that merit comparison to being at the center of a cyclone. Yet, even in the midst of the cyclone, we find people acting deliberately, thoughtfully, and (at least outwardly) calmly to cope with what is happening. These people are <em>working</em>—doing purposeful things that employ a specific type of expertise and doing them because that is their job. [Table 28-1](#ref-some_activities_of_sres_during_incidents) shows some of the duties of SREs around the time of an incident.
-->

<a id="ref-idm45637749721800"></a><a id="ref-idm45637749720168"></a>人们聚集在一起面对事件的物理和虚拟场所的名称<sup><a id="ref-ch28fn1-marker"></a>[1](#ref-ch28fn1)</sup>（例如，“作战室”和“指挥中心”）表明，事件有时具有与处于旋风中心的中心相比较的生存品质。然而，即使在旋风中，我们也会发现人们故意、深思熟虑地采取行动，并且（至少在表面上）冷静地应对正在发生的事情。这些人正在 <em>工作</em>——做有目的的事情，使用特定类型的专业知识并做这些事情，因为那是他们的工作。[表 28-1](#ref-some_activities_of_sres_during_incidents) 显示了 SRE 在事件发生时的一些职责。

<!-- English original
<table id="ref-some_activities_of_sres_during_incidents">
<caption><span>Table 28-1. </span>Some activities of SREs during incidents</caption>
<thead>
<tr>
<th><strong>Activity</strong></th>
<th><strong>Example</strong></th>
</tr>
</thead>
<tbody>
<tr>
<td>Decoding reports and observed behaviors into meaningful patterns that “explain” the event and its consequences</td>
<td>Some (but not all) locations reporting outage could mean a networking problem or a software version problem</td>
</tr>
<tr>
<td>Acting to keep the technologies working</td>
<td>Adding more compute instances to reduce pressure on connected subsystems or components</td>
</tr>
<tr>
<td>Weighing available courses of action, <em>many of which cannot be rolled back</em></td>
<td>Bouncing the server</td>
</tr>
<tr>
<td>Making decisions to protect the system, often decisions involving sacrifice of one or more goals</td>
<td>Forcing a network partition to allow recovery; killing slow-running database queries until they can be fixed in code</td>
</tr>
<tr>
<td>Gathering and directing resources that are needed or might be needed</td>
<td>Coordinating with SaaS vendor technical staff; traffic shedding or rerouting during a DDOS attack</td>
</tr>
<tr>
<td>Anticipating and avoiding future bottlenecks in the response</td>
<td>Planning on-call shift handoff to rest the working team</td>
</tr>
<tr>
<td>Providing assessments of the immediate situation and its likely and possible future trajectories</td>
<td>Conference call with CIO; public-facing web page updates about the incident</td>
</tr>
</tbody>
</table>
-->

<table id="ref-some_activities_of_sres_during_incidents">
<caption><span>表 28-1　</span> SRE 事件中的一些活动</caption>
<thead>
<tr>
<th><strong>活跃</strong></th>
<th><strong>例</strong></th>
</tr>
</thead>
<tbody>
<tr>
<td>将报告和观察到的行为解码为“解释”事件及其后果的有意义的模式</td>
<td>一些（但不是全部）报告中断的位置可能意味着网络问题或软件版本问题</td>
</tr>
<tr>
<td>采取行动以保持技术运转</td>
<td>添加更多计算实例以减少连接的子系统或组件的压力</td>
</tr>
<tr>
<td>权衡可用的行动方案，<em>其中许多无法回滚</em></td>
<td>弹出服务器</td>
</tr>
<tr>
<td>做出保护系统的决定，通常涉及牺牲一个或多个目标的决策</td>
<td>强制网络分区允许恢复；终止运行缓慢的数据库查询，直到它们可以在代码中修复</td>
</tr>
<tr>
<td>收集和指导需要或可能需要的资源</td>
<td>与 SaaS 供应商技术人员进行协调；DDoS 攻击期间的流量丢失或重新路由</td>
</tr>
<tr>
<td>预测和避免未来的反应瓶颈</td>
<td>计划随叫随到的移交以让工作团队休息</td>
</tr>
<tr>
<td>提供对直接情况及其未来可能和可能的未来轨迹的评估</td>
<td>与 CIO 的电话会议；有关事件的面向公众的网页更新</td>
</tr>
</tbody>
</table>

<!-- English original
Like cyclones, incidents in complex systems reverberate, sometimes for long periods. Repairing the damage, restoring the capacity, and making changes to avoid future incidents can take weeks or even months to complete. Understanding the deep sources of an incident is frequently impossible while the cyclone is raging. Many organizations have both formal and informal methods for incident review intended to surface and identify these deep sources. SREs have duties here as well. Engagement with postmortems and the assignment of action items are examples.
-->

就像旋风一样，复杂系统中的事件会回荡，有时会长时间发生。修复损坏、恢复容量和进行更改以避免将来发生的事件可能需要数周甚至数月才能完成。在飓风肆虐时，了解事件的深层来源通常是不可能的。许多组织都有正式和非正式的事件审查方法，旨在浮出和识别这些深层资源。SRE 在这里也有职责。与事后复盘的互动和行动项的分配就是示例。

<!-- English original
The activities shown in [Table 28-1](#ref-some_activities_of_sres_during_incidents) are <em>cognitive</em> activities. The work is taking place inside the heads of SREs and expressed by their words and actions. To understand the work that they do requires understanding the <em>cognition</em> of the SREs. Understanding human cognition in complex work domains is challenging but possible.
-->

[表 28-1](#ref-some_activities_of_sres_during_incidents) 中显示的活动是 <em>认知</em> 活动。这项工作正在 SRE 的头脑中进行，并通过他们的言行表达。要理解他们所做的工作，需要了解 SRE 的 <em>认知</em>。在复杂的工作领域中了解人类认知具有挑战性，但可能是可能的。

<!-- English original
Useful techniques have been developed in other fields such as aviation, nuclear power, and other intrinsically hazardous domains. It is interesting to note that, although the examples on the right side of [Table 28-1](#ref-some_activities_of_sres_during_incidents) are specific to the network-connected information technology, the left-side activities are more generic. We find similar activities going on in a host of other high-consequence domains, from air traffic control to intensive care units (Nemeth et al., 2004) There are groups of people doing SRE-like cognitive work across a variety of domains.
-->

在航空、核电和其他本质危险领域等其他领域已经开发了有用的技术。有趣的是，虽然 [表 28-1](#ref-some_activities_of_sres_during_incidents) 右侧的示例特定于网络连接的信息技术，但左侧活动更为通用。我们发现在许多其他高后果领域正在进行类似的活动，从空中交通管制到重症监护病房（Nemeth 等人，2004 年），有些人在不同领域进行类似 SRE 的认知工作。

<!-- English original
<a id="ref-why_should_we_care_about_practitioner_cog"></a>
-->

<a id="ref-why_should_we_care_about_practitioner_cog"></a>

<!-- English original
## Why Should We Care About Practitioner Cognition?
-->

## 我们为什么要关心从业者的认知？

<!-- English original
<a id="ref-ch28.html5"></a>It was once thought that systems could be designed and built so that their operation, maintenance, and repair could be reduced to well-defined tasks, capable of being specified in all important aspects. The notion that work can be reduced to a narrowly specified best way was popularized by <a id="ref-idm45637749687128"></a>Fredrick Winslow Taylor (1856–1915). The idea of a well-structured, carefully regulated workplace was best exemplified by the automobile assembly lines of <a id="ref-idm45637749686120"></a>Henry Ford (1863–1947).
-->

<a id="ref-ch28.html5"></a>曾经有人认为，系统的设计和建造可以使它们的操作、维护和维修能够简化为明确的任务，能够在所有重要方面进行指定。<a id="ref-idm45637749687128"></a>Fredrick Winslow Taylor (1856–1915) 推广了工作可以简化为狭义指定的最佳方式的概念。<a id="ref-idm45637749686120"></a>Henry Ford (1863–1947) 的汽车装配线最能体现出结构良好、监管良好的工作场所的想法。

<!-- English original
Experience during the second World War, especially with airplanes, began to undermine deterministic views of human performance. Although some assembly processes might be completely specified, <em>operational</em> situations brought humans into contact with diverse situations and settings that demanded expertise that went beyond written procedure following. In retrospect it is clear that there were very few situations where work could be reduced to a set of unambiguous rules.
-->

第二次世界大战期间的经验，尤其是与飞机一起，开始破坏对人类表现的确定性观点。尽管某些组装过程可能是完全指定的，但 <em>操作</em> 情况使人类接触到需要超出书面程序的专业知识的各种情况和环境。回想起来，很明显，很少有工作可以被简化为一套明确的规则。

<!-- English original
The expertise needed to make things work, to fix them when they are broken, and to manage the consequences of failure is often arcane, subtle, and tacit. Understanding where this expertise comes from, how it is deployed, and how it is sustained in communities of practice (Lave and Wenger, 1991) is inherently the study of cognition in the wild (Hutchins, 1995). As <a id="ref-idm45637749679480"></a>Bainbridge (1986) observed, one of the ironies of automation is that increasing its sophistication and power does not reduce the need for expertise but instead increases it. Building a thorough, grounded understanding of how practitioner cognition works is critical to the operation of modern systems and will only become more so as the complexity and reach of those systems expand.
-->

使事情正常工作、在损坏时修复它们以及管理失败后果所需的专业知识通常是神秘的、微妙的和隐性的。了解这种专业知识的来源、如何部署以及如何在实践社区中维持（Lave 和 Wenger，1991）本质上是对野外认知的研究（Hutchins，1995）。正如 <a id="ref-idm45637749679480"></a> Bainbridge (1986) 所观察到的，自动化的讽刺之一是增加其复杂性和力量不会减少对专业知识的需求，而是增加了专业知识。建立对从业者认知如何运作的彻底、扎实的理解对于现代系统的运作至关重要，并且随着这些系统的复杂性和范围的扩大，才会变得更加重要。

<!-- English original
<a id="ref-critical_decisions_made_under_uncertainty"></a>
-->

<a id="ref-critical_decisions_made_under_uncertainty"></a>

<!-- English original
### Critical Decisions Made Under Uncertainty and Time Pressure Cannot Be Scripted
-->

### 不确定性和时间压力下的关键决策无法预先写成脚本

<!-- English original
<a id="ref-idm45637749677720"></a><a id="ref-idm45637749673144"></a>The modern view of human engagement with complex systems arose from a confluence of ideas and research threads in the 1970s and broke into the open following the nuclear accident at <a id="ref-idm45637749674296"></a>Three Mile Island (TMI) on March 28, 1979. Prior to TMI, it was widely believed that nuclear power plants had invested so heavily in safety that major accidents were virtually impossible. Safety was encoded in design, the automated systems, and the procedures. Plant operations were regarded as simply a matter of following those procedures, which were thought to be objective and completely specified. TMI showed that this idea was fundamentally flawed. Complexity and circumstance could and would combine to create novel situations for which procedures were underspecified and inadequate. These challenging situations would require operators to build understandings of the specific situation, to weigh the risks of different approaches, to track the evolving condition of the plant and revise their understandings, and redirect attention and effort.
-->

<a id="ref-idm45637749677720"></a><a id="ref-idm45637749673144"></a>人类与复杂系统的接触源于 1970 年代的思想和研究线索的汇合，并在 1979 年 3 月 28 日在 <a id="ref-idm45637749674296"></a>三英里岛 (TMI) 发生核事故后突破开阔。人们普遍认为，核电站在安全方面的投入如此之多，以至于几乎不可能发生重大事故。安全性在设计、自动化系统和程序中进行了编码。工厂运营被认为只是遵循这些被认为是客观且完全明确的程序的问题。TMI 表明，这个想法存在根本缺陷。复杂性和情况可以而且将结合起来，创造出新的情况，使程序被指定不足和不充分。这些具有挑战性的情况将需要运营商建立对具体情况的理解，权衡不同方法的风险，跟踪工厂不断变化的状况并修改他们的理解，并重新引导注意力和努力。

<!-- English original
The 15-year period after TMI was one of rich and rancorous debate about safety complexity, automation, and human performance. It spawned multiple, productive research threads that continue to bear fruit today. And the idea of “error” as a discrete type of human performance that could be counted, channeled, and trained away simply collapsed. The approaches we use to study SREs at work were developed in large part because of TMI.
-->

TMI 之后的 15 年是关于安全复杂性、自动化和人类性能的丰富而充满怨恨的辩论之一。它催生了多个高效的研究线索，这些主题今天继续取得成果。将“错误”作为一种可以被计算、引导和训练的离散类型的人类表现的想法简直崩溃了。我们用来研究 SRE 工作的方法很大程度上是因为 TMI。

<!-- English original
What TMI made clear is that engineers, operators, and others involved in the moment-by-moment workings of complex systems need to have the means and opportunity to understand how those systems are working and to predict how actions taken will play out—especially when the systems are breaking or broken. Achieving this depends on being able to understand their cognition in the real world of work.
-->

TMI 明确指出的是，参与复杂系统瞬间工作的工程师、操作员和其他人需要有手段和机会来了解这些系统的工作方式并预测所采取的行动将如何发挥作用——尤其是在系统破裂或破裂时。实现这一点取决于能够在现实的工作世界中理解他们的认知。

<!-- English original
<a id="ref-human_performance_in_modern_complex_syste"></a>
-->

<a id="ref-human_performance_in_modern_complex_syste"></a>

<!-- English original
### Human Performance in Modern Complex Systems: The Main Themes
-->

### 现代复杂系统中的人类表现：主题

<!-- English original
<a id="ref-idm45637749662632"></a><a id="ref-idm45637749675000"></a>There is an extensive literature about human performance in complex systems, the analysis of such systems, and the sources of successful and unsuccessful operations of these systems. There are several main themes that come from this work (see [Table 28-2](#ref-themes_in_human_performance_in_complex_sy)). Some of these have obvious application to SRE work, but even the most promising among them require careful preparation if they are to be made truly useful.
-->

<a id="ref-idm45637749662632"></a><a id="ref-idm45637749675000"></a>有大量关于复杂系统中的人类表现、此类系统的分析以及这些系统成功和不成功操作的来源的大量文献。这项工作有几个主要主题（参见 [表 28-2](#ref-themes_in_human_performance_in_complex_sy)）。其中一些在 SRE 工作中有明显的应用，但即使它们中最有希望的是，如果它们真正有用，也需要仔细准备。

<!-- English original
<table id="ref-themes_in_human_performance_in_complex_sy">
<caption><span>Table 28-2. </span>Themes in human performance in complex systems</caption>
<thead>
<tr>
<th><strong>Theme</strong></th>
<th><strong>Examples</strong></th>
</tr>
</thead>
<tbody>
<tr>
<td>Critical decision</td>
<td>
<ul>
<li>
<p>How does combining uncertainty, high-stakes, and time pressure influence decisions?</p>
</li>
<li>
<p>How do decision makers evaluate alternatives?</p>
</li>
<li>
<p>What makes work hard?</p>
</li>
</ul>
</td>
</tr>
<tr>
<td>Sense making</td>
<td>
<ul>
<li>
<p>How are anomalies recognized?</p>
</li>
<li>
<p>How does troubleshooting work?</p>
</li>
<li>
<p>How do experts keep track of evolving situations?</p>
</li>
</ul>
</td>
</tr>
<tr>
<td>Coordination across multiple agents</td>
<td>
<ul>
<li>
<p>How does cooperation happen?</p>
</li>
<li>
<p>How do people and machines interact?</p>
</li>
<li>
<p>How are the costs of coordination managed?</p>
</li>
</ul>
</td>
</tr>
<tr>
<td>Resilience</td>
<td>
<ul>
<li>
<p>What is needed for adaptation to novel situations?</p>
</li>
<li>
<p>What trade-offs are available?</p>
</li>
<li>
<p>What degrees of freedom are worth sustaining?</p>
</li>
</ul>
</td>
</tr>
</tbody>
</table>
-->

<table id="ref-themes_in_human_performance_in_complex_sy">
<caption><span>表 28-2　</span>复杂系统中人类表现的主题</caption>
<thead>
<tr>
<th><strong>主题</strong></th>
<th><strong>例子</strong></th>
</tr>
</thead>
<tbody>
<tr>
<td>关键决定</td>
<td>
<ul>
<li>
<p>结合不确定性、高风险和时间压力如何影响决策？</p>
</li>
<li>
<p>决策者如何评估替代方案？</p>
</li>
<li>
<p>是什么让工作努力？</p>
</li>
</ul>
</td>
</tr>
<tr>
<td>意义建构</td>
<td>
<ul>
<li>
<p>如何识别异常？</p>
</li>
<li>
<p>故障排查如何工作？</p>
</li>
<li>
<p>专家如何跟踪不断变化的情况？</p>
</li>
</ul>
</td>
</tr>
<tr>
<td>跨多个代理的协调</td>
<td>
<ul>
<li>
<p>合作是如何发生的？</p>
</li>
<li>
<p>人和机器如何互动？</p>
</li>
<li>
<p>如何管理协调成本？</p>
</li>
</ul>
</td>
</tr>
<tr>
<td>弹性</td>
<td>
<ul>
<li>
<p>适应新情况需要什么？</p>
</li>
<li>
<p>有哪些权衡取舍？</p>
</li>
<li>
<p>什么程度的自由值得维持？</p>
</li>
</ul>
</td>
</tr>
</tbody>
</table>

<!-- English original
Although there are general results associated with each theme, these comprise mostly a guide for the further examination of specific work areas. Each work domain is different in ways that matter. An approach that is useful in one domain might be useful in another but will always need careful tailoring to the specifics of the new domain if it is to be helpful. Simply mimicking across domains seldom produces the desired result.
-->

尽管每个主题都有相关的一般结果，但这些主要是进一步检查特定工作领域的指南。每个工作领域在重要的方式上都是不同的。一种在一个领域中有用的方法可能在另一个领域中有用，但如果它有帮助，它总是需要仔细调整新领域的细节。简单地模仿跨域很少产生预期的结果。

<!-- English original
Instead, the research is useful in framing explorations of a new domain and interpreting the results of empirical studies in that domain. The situation is somewhat analogous to the way that “patterns” are useful in software. Patterns are not solutions but frames that allow solutions to be developed.<a id="ref-idm45637749635752"></a>
-->

相反，该研究可用于构建对新领域的探索和解释该领域实证研究的结果。这种情况有点类似于“模式”在软件中有用的方式。模式不是解决方案，而是允许开发解决方案的框架。<a id="ref-idm45637749635752"></a>

<!-- English original
<a id="ref-observations_on_sre_cognitive_work_around"></a>
-->

<a id="ref-observations_on_sre_cognitive_work_around"></a>

<!-- English original
## Observations on SRE Cognitive Work Around Incidents
-->

## 对事件处置中 SRE 认知工作的观察

<!-- English original
<a id="ref-ch28.html6"></a><a id="ref-ch28.html7"></a>Incidents are complex system failures (Cook, 1998; Cook, 2010). They result from the combination of multiple, individually innocuous flaws, each individually incapable of producing an overt failure but, in combination, sufficient to do so. But the theory of complex system failure is too narrow to encompass SRE work, which includes managing the descent into failure, the repair and reassembly of a (sometimes partly) functional system, channeling the immediate aftermath response to limit collateral damage, and constructing meaningful, useful descriptions of what has just happened.
-->

<a id="ref-ch28.html6"></a><a id="ref-ch28.html7"></a>事件是复杂的系统故障（Cook，1998；Cook，2010）。它们是由多个单独无害的缺陷组合而成的，每个缺陷都单独无法产生明显的失败，但总而言之，足以做到这一点。但复杂系统故障的理论太狭隘，无法涵盖 SRE 工作，包括管理下降到故障、修复和重新组装（有时部分）功能系统、引导立即响应以限制附带损害，以及构建有意义的、有用的描述刚刚发生。

<!-- English original
<a id="ref-every_incident_could_have_been_worse"></a>
-->

<a id="ref-every_incident_could_have_been_worse"></a>

<!-- English original
### Every Incident Could Have Been Worse
-->

### 每一个事件都可能更糟

<!-- English original
<a id="ref-idm45637749631304"></a><a id="ref-idm45637749629672"></a>Even when an incident seems to have begun abruptly, a review of its evolution will show many forks. Even when the outcome is terrible, a cursory review will show it might have been worse. Even if they cannot forestall a breakdown, from their vantage point inside the center of the cyclone, SREs might have opportunities to shift the trajectory of the failure so as to preserve useful elements or cushion the blow.
-->

<a id="ref-idm45637749631304"></a><a id="ref-idm45637749629672"></a>即使事件似乎突然开始，对其演变的回顾也会显示出许多分叉。即使结果很糟糕，粗略的评论也会表明它可能更糟。即使他们不能从旋风中心内的有利位置阻止故障，SRE 也可能有机会改变故障的轨迹，以保留有用的元素或缓冲打击。

<!-- English original
Especially for cascading failures, where component failures multiply to expand the area of damage, it is sometimes possible to, for example, disconnect portions of the distributed system to avoid extending the failure. Simply warning those (people and machines) using the system that it is failing can give those agents time to achieve safe shutdown in anticipation of a loss of service.
-->

特别是对于级联故障，在组件失效增加损坏区域的情况下，有时可能会断开分布式系统的部分以避免延长故障。简单地警告使用系统失败的那些（人和机器）可以让这些代理有时间实现安全关闭，以期预期失去服务。

<!-- English original
Guiding a failing system toward a less painful outcome depends on the expertise of SREs and also on the design and implementation of the technology. These events often happen quickly and the window of opportunity might be small, putting additional pressure on those trying to limit the damage.
-->

引导一个失败的系统实现一个不那么痛苦的结果取决于 SRE 的专业知识以及技术的设计和实施。这些事件经常发生得很快，机会之窗可能很小，给那些试图限制损害的人带来了额外的压力。

<!-- English original
Only the most public, high-profile incidents are reviewed in sufficient depth to reveal how the intra-incident choices made things better or worse. Two historical examples are relevant, both involving the nuclear power industry.
-->

只有最公开、最引人注目的事件才会被深入审查，以揭示事件内的选择如何使事情变得更好或更糟。两个历史例子是相关的，都涉及核电行业。

<!-- English original
> <a id="ref-tmi"></a>
>
> ### TMI
>
> <a id="ref-idm45637749621240"></a>During the accident at Three Mile Island, the operators became concerned that the extra cooling water flowing into the reactor would fill the pressurizer and cause the reactor to “go solid”—a catastrophic condition that would result in loss of control. This led them to reduce the water flow, which exposed the reactor core and stopped cooling it, resulting in a meltdown of the core.
-->

> <a id="ref-tmi"></a>
>
> ### TMI
>
> <a id="ref-idm45637749621240"></a>在三英里岛的事故中，操作员开始担心流入反应堆的额外冷却水会填充增压器并导致反应堆“固化”——这是一种可能导致失去控制的灾难性条件。这导致它们减少了水流，从而暴露了反应堆堆芯并停止冷却，导致堆芯熔化。

<!-- English original
> <a id="ref-fukushima"></a>
>
> ### Fukushima
>
> <a id="ref-idm45637749627496"></a>Reactor cooling water is highly purified to prevent corrosion of the reactor piping and parts. During the accident at Fukushima, the power failure stopped cooling water flow over the reactors. An option available to the operators was to pump unpurified water into the reactor, making the reactor forever unusable but avoiding core damage. Operators for one reactor took this option early, bring the reactor to a safe shutdown. Operators of another reactor continued efforts to restart the pure water cooling but were unsuccessful. That reactor core melted, resulting in a major leak of radiation to the environment.
-->

> <a id="ref-fukushima"></a>
>
> ### 福岛
>
> <a id="ref-idm45637749627496"></a>反应器冷却水高度纯化，以防止反应器管道和部件的腐蚀。在福岛事故期间，停电停止了反应堆上方的冷却水流。操作员可用的一种选择是将未纯化的水泵入反应堆，使反应堆永远无法使用，但避免了堆芯损坏。一台反应堆的运营商提前采取了这一选择，使反应堆安全停机。另一个反应堆的运营商继续努力重新启动纯水冷却，但没有成功。该反应堆核心熔化，导致辐射大量泄漏到环境中。

<!-- English original
<a id="ref-sacrifice_decisions_take_place_under_unce"></a>
-->

<a id="ref-sacrifice_decisions_take_place_under_unce"></a>

<!-- English original
### Sacrifice Decisions Take Place Under Uncertainty
-->

### 在不确定性下决定取舍

<!-- English original
<a id="ref-idm45637749618472"></a><a id="ref-idm45637749616808"></a><a id="ref-idm45637749613928"></a>Rarely do incidents arise with clear-cut boundaries, obvious solution pathways, and predictable repair times. In most cases—and in <em>all interesting</em> cases!—the primary feature of an incident is uncertainty. The normal operating system is complex; the breaking or broken one is doubly so. Systemic complexity and uncertainty are closely linked; as complexity increases, uncertainty increases.
-->

<a id="ref-idm45637749618472"></a><a id="ref-idm45637749616808"></a><a id="ref-idm45637749613928"></a>清晰的边界、明显的解决途径和可预测的修复时间很少发生事件。在大多数情况下——在 <em>所有有趣的</em> 情况下！——事件的主要特征是不确定性。正常的操作系统很复杂；破碎或破碎的一是双重的。系统复杂性和不确定性密切相关；随着复杂性的增加，不确定性增加。

<!-- English original
SREs frequently face situations in which there are only bad alternatives. Losses have already been sustained, more losses are accumulating, and cascade to enormous or even catastrophic loss is a real possibility. Although there might be temporizing measures that can reduce or defer consequences (“let’s spin up another instance and see if that helps”), it’s common to confront rather stark, painful sacrifice choices.
-->

SRE 经常面临只有不良替代方案的情况。损失已经持续存在，更多的损失正在积累，并级联到巨大甚至灾难性的损失是真正的可能性。尽管可能有一些临时措施可以减少或推迟后果（“让我们启动另一个例子，看看是否有帮助”），但面对相当严厉、痛苦的牺牲选择是很常见的。

<!-- English original
A sacrifice decision occurs when the decision is made to accept one loss in order to avoid another, more significant one. Typically, sacrifice decisions accept a well-defined loss in order to reduce the possibility of a more severe loss. In almost all cases, the loss that is accepted is better characterized than the loss that is being avoided (Woods, 2006).
-->

当决定接受一项损失以避免另一项更重要的损失时，会发生牺牲决定。通常，牺牲决定接受明确定义的损失，以减少更严重损失的可能性。在几乎所有情况下，被接受的损失都比所避免的损失更好地表征（Woods，2006）。

<!-- English original
Post-incident reviews are good for clarifying sacrifice decisions, but not as good at capturing the uncertainties, pressures, and conflicting data that commonly swirl around such decisions. Ironically, when a sacrifice decision is successful—that is, the bigger, more threatening loss is avoided—there is a strong tendency to be critical of the sacrifice decision. After it is avoided, the bigger loss seems less likely and the decision to accept the sacrifice seems ill-considered. Symmetrically, after a catastrophic failure, the inability to perceive an available sacrifice decision or unwillingness to make it can evoke similar criticism. Let’s take a look at two more examples that demonstrate choosing the sacrifice.
-->

事后审查有助于澄清牺牲决策，但不擅长捕捉通常围绕此类决策旋转的不确定性、压力和相互冲突的数据。具有讽刺意味的是，当牺牲决定成功时——也就是说，避免了更大、更具威胁性的损失——有一种强烈的批评倾向。在避免它之后，更大的损失似乎不太可能，接受牺牲的决定似乎考虑不周。对称地，在灾难性的失败之后，无法感知可用的牺牲决定或不愿做出它会引起类似的批评。让我们看另外两个展示选择牺牲的例子。

<!-- English original
> <a id="ref-new_york_stock_exchange_outage"></a>
>
> ### New York Stock Exchange Outage
>
> <a id="ref-idm45637749609752"></a>On July 8, 2015, the New York Stock Exchange (NYSE) stopped trading for three hours because automated stock quotation processes failed. Although most of the automated exchange was working at the time of the shutdown, NYSE management decided to halt all trading. “It’s not a good day, and I don’t feel good for our customers who are having to deal with the fallout,” NYSE President <a id="ref-idm45637749608904"></a>Thomas Farley said, according to Reuters. NYSE later paid a penalty of &#36;14 million to the Securities and Exchange Commission for this and “similar computer-related problems.”
-->

> <a id="ref-new_york_stock_exchange_outage"></a>
>
> ### 纽约证券交易所服务中断
>
> <a id="ref-idm45637749609752"></a>2015 年 7 月 8 日，纽约证券交易所 (NYSE) 因自动化股票报价流程失败而停止交易三个小时。尽管大部分自动化交易所在关闭时都在工作，但纽约证券交易所管理层决定停止所有交易。据路透社报道，纽约证交所总裁 <a id="ref-idm45637749608904"></a> Thomas Farley 表示：“这不是一个好日子，我对那些不得不应对后果的客户感觉不好。” 纽约证券交易所后来就此和“类似计算机相关的问题”向美国证券交易委员会支付了&#36;14百万的罚款。

<!-- English original
> <a id="ref-knight_capital_collapse"></a>
>
> ### Knight Capital Collapse
>
> <a id="ref-idm45637749611352"></a>On August 1, 2012, the trading firm Knight Capital lost &#36;440 million when newly installed software interacted with testing code already in the system. Initial sudden losses were recognized and concern was raised about the system, but it was allowed to continue running until it had accumulated crippling losses. The company was sold a few weeks later, effectively going out of business.
-->

> <a id="ref-knight_capital_collapse"></a>
>
> ### 骑士资本崩溃
>
> <a id="ref-idm45637749611352"></a>2012 年 8 月 1 日，当新安装的软件与系统中的测试代码交互时，Knight Capital 损失了 &#36;440 百万。最初的突然损失被确认并引起了对该系统的担忧，但它被允许继续运行，直到它累积了严重的损失。几周后，该公司被出售，实际上倒闭了。

<!-- English original
<a id="ref-repairs_to_functional_systems"></a>
-->

<a id="ref-repairs_to_functional_systems"></a>

<!-- English original
### Repairs to Functional Systems
-->

### 修复仍在运行的系统

<!-- English original
<a id="ref-idm45637749596632"></a><a id="ref-idm45637749601480"></a>SRE work in failed and failing systems produces a narrow but deep understanding of how the sources of the failure are related. This understanding is especially important as plans to repair the system are developed. Broken but still-functional systems have properties different than the “nominally working” system. New vulnerabilities and dependencies arise, often with implications for approaches to repair.
-->

<a id="ref-idm45637749596632"></a><a id="ref-idm45637749601480"></a>失败和失败系统中的 SRE 工作产生了对故障源如何相关的狭窄但深入的理解。这种理解在制定修复系统的计划时尤为重要。破碎但仍然功能的系统具有不同于“名义上工作”系统的属性。出现新的漏洞和依赖关系，通常会对修复方法产生影响。

<!-- English original
The complicated problem of rollback illustrates this clearly. Large, highly regulated systems with tight change controls (e.g., financial processors) often implement a group of changes together. When one of these changes breaks some part of the system, there are sometimes debates about the wisdom of reverting that change package. Because the entire change package was subjected to testing, the consequence of reverting a single change puts the system in an untested state. Some organizations require that any rollback include all the changes in the package. What if some changes in a package are urgently needed? More discussion and debate.
-->

回滚的复杂问题清楚地说明了这一点。具有严格变更控制的大型、高度监管的系统（例如，财务处理器）通常会一起实施一组变更。当其中一项更改破坏了系统的某些部分时，有时会发生关于恢复该更改包的智慧的争论。由于整个变更包都经过了测试，因此恢复单个更改的结果使系统处于未经测试的状态。一些组织要求任何回滚都包含包中的所有更改。如果迫切需要对包裹进行一些更改怎么办？更多的讨论和辩论。

<!-- English original
Untangling the skein of changes and effects in large systems can be challenging, especially when an incident has just demonstrated how flawed and incomplete understandings of the system are. We have observed quite vigorous discussions about how the system works \[!\] and about how to proceed with repairs.
-->

解开大型系统中的一系列变化和影响可能具有挑战性，尤其是当事件刚刚证明了对系统的缺陷和不完整的理解时。我们观察到关于系统如何工作的非常有力的讨论 \[!\] 以及如何进行维修。

<!-- English original
Because these issues can have important and even existential consequences, SREs rarely decide them alone. Unlike the situations described in the sections [“Every Incident Could Have Been Worse”](#ref-every_incident_could_have_been_worse) and [“Sacrifice Decisions Take Place Under Uncertainty”](#ref-sacrifice_decisions_take_place_under_unce) earlier in the chapter, repairs have a distinctly lower tempo and broader engagement of stakeholders. SREs are often called upon to examine proposed repair schemes, to critique them, and to explain the workings of the system to stakeholders with authority but who lack the deep technical knowledge of SREs.
-->

因为这些问题可能产生重要甚至存在的后果，SRE 很少单独决定它们。与 [部分中描述的情况不同，“每一个事件都可能更糟”](#ref-every_incident_could_have_been_worse) 和 [“在不确定性下进行的牺牲决策”](#ref-sacrifice_decisions_take_place_under_unce) 在本章前面，维修的节奏明显较低，利益相关方更广泛。SRE 经常被要求检查拟议的维修计划，对它们进行批评，并向有权威但缺乏深厚技术知识的利益相关方解释系统的工作原理。

<!-- English original
We note that the concept of <em>rollback</em> is becoming difficult to sustain. As distributed systems include more external services and elaborate patterns of usage, the possibility of reverting to a “known state” becomes less feasible. Modern distributed system design emphasizes the need to build systems that do not depend on maintaining state. The result is that we now have systems that lack unique state. In such a world, reverting a software change can make the system take on a more familiar appearance, but it might not restore the world to the way it once was.
-->

我们注意到 <em>rollback</em> 的概念变得难以维持。由于分布式系统包括更多的外部服务和复杂的使用模式，恢复到“已知状态”的可能性变得不太可行。现代分布式系统设计强调了构建不依赖于维护状态的系统的需要。结果是我们现在拥有缺乏独特状态的系统。在这样的世界中，恢复软件的更改可以使系统呈现出更熟悉的外观，但它可能无法将世界恢复到以前的状态。

<!-- English original
<a id="ref-special_knowledge_about_complex_systems"></a>
-->

<a id="ref-special_knowledge_about_complex_systems"></a>

<!-- English original
### Special Knowledge About Complex Systems
-->

### 对复杂系统的专门知识

<!-- English original
<a id="ref-idm45637749579448"></a><a id="ref-idm45637749586440"></a><a id="ref-idm45637749581272"></a>The situation facing SREs is seldom simple. The fault-tolerance mechanisms built into the design of distributed systems and related automation handle most problems that arise. Because of this, incidents represent situations that fall outside of the “most problems” boundary. Reasoning about cause and effect here is often challenging.
-->

<a id="ref-idm45637749579448"></a><a id="ref-idm45637749586440"></a><a id="ref-idm45637749581272"></a>SRE 面临的情况很少简单。分布式系统和相关自动化设计中内置的容错机制处理出现的大多数问题。正因为如此，事件代表了超出“大多数问题”边界的情况。在这里推理因果关系通常具有挑战性。

<!-- English original
For example, simply observing that a process is failing does not necessarily mean that fixing that process will resolve the incident. Processes might simply be unable to handle the extreme conditions produced by the failure of other processes. In other cases, actions intended to mitigate or break further propagation of issues can return with results that do more to shed new light on the issues than containing them as intended. Terms like “back pressure”<sup><a id="ref-ch28fn2-marker"></a>[2](#ref-ch28fn2)</sup> strongly suggest that SREs have special, conditional knowledge about system behaviors.
-->

例如，仅仅观察一个进程失败并不一定意味着修复该进程将解决事件。过程可能根本无法处理由其他过程失败产生的极端条件。在其他情况下，旨在减轻或破坏进一步传播问题的行动可能会带来更多的结果，这些结果对问题的帮助比按预期方式更能说明问题。诸如“背压”<sup><a id="ref-ch28fn2-marker"></a>[2](#ref-ch28fn2)</sup> 之类的术语强烈表明 SRE 对系统行为有特殊的、有条件的知识。

<!-- English original
<a id="ref-managing_the_costs_of_coordination"></a>
-->

<a id="ref-managing_the_costs_of_coordination"></a>

<!-- English original
### Managing the Costs of Coordination
-->

### 管理协调成本

<!-- English original
<a id="ref-idm45637749573944"></a><a id="ref-idm45637749592408"></a><a id="ref-idm45637749585176"></a>SREs seldom work alone. Operating and supporting large distributed systems involves many people and activities that have diverse and shifting connections. The course of an incident might engage a handful or hundreds of people acting as information contributors, troubleshooters, consequence limiters, and liaisons (internally, with customers, with regulators, etc.). Garnering and directing resources, coordinating them, tracking the progression of the incident, and coping with the consequences—often while the genesis and further progression of the event remain uncertain—are themselves demanding tasks. Many organizations have sought to “manage” the dense, noisy, intra-incident situation with varying degrees of success.
-->

<a id="ref-idm45637749573944"></a><a id="ref-idm45637749592408"></a><a id="ref-idm45637749585176"></a>SRE 很少独自工作。运营和支持大型分布式系统涉及许多具有多样化和变化的联系的人和活动。事件的过程可能会吸引少数或数百人充当信息贡献者、故障排查者、后果限制者和联络员（内部、与客户、监管机构等）。收集和指导资源，协调它们，跟踪事件的进展，并应对后果——通常情况下，事件的起源和进一步进展仍然不确定——本身就是一项艰巨的任务。许多组织都试图以不同程度的成功“管理”密集、嘈杂、事件内的情况。

<!-- English original
Two popular methods of managing the costs of coordination are the use of classification schemes to parcel out resources and the assignment of formal roles for personnel during the incident.
-->

管理协调成本的两种流行方法是使用分类方案来划分资源以及在事件期间为人员分配正式角色。

<!-- English original
<a id="ref-classification_schemes"></a>
-->

<a id="ref-classification_schemes"></a>

<!-- English original
#### Classification schemes
-->

#### 分类方案

<!-- English original
<a id="ref-idm45637749570104"></a><a id="ref-idm45637749568664"></a>Many incidents have only minor impact on customers or business process. Fewer incidents have major impact. Addressing incidents can be expensive and disruptive. By classifying incidents, organizations seek to manage resource consumption: more important incidents get more resources, while less important ones get fewer. It is sometimes quite difficult, however, to understand the significance of an incident in progress. Severe incidents might initially manifest as mild disturbances. Cascades can propel a minor event into a major one. Ordinal scales (e.g., a 1 to 5 severity scale) are difficult to apply, especially early in the event evolution when resources are being gathered and assigned. A classification scheme based on immediate customer impact might not reflect the importance or difficulty posed by an event.
-->

<a id="ref-idm45637749570104"></a><a id="ref-idm45637749568664"></a>许多事件对客户或业务流程的影响很小。事件较少产生重大影响。处理事件可能是昂贵和破坏性的。通过对事件进行分类，组织寻求管理资源消耗：更重要的事件获得更多资源，而不太重要的事件则获得更少的资源。然而，有时很难理解正在进行的事件的重要性。严重的事件最初可能表现为轻微的干扰。级联可以将一个小事件推向一个重大事件。顺序量表（例如，1 到 5 的严重程度量表）很难应用，尤其是在资源被收集和分配的事件演变的早期。基于直接客户影响的分类方案可能无法反映事件带来的重要性或困难。

<!-- English original
<a id="ref-formal_role_assignments"></a>
-->

<a id="ref-formal_role_assignments"></a>

<!-- English original
#### Formal role assignments
-->

#### 正式的角色分配

<!-- English original
<a id="ref-idm45637749564872"></a><a id="ref-idm45637749562616"></a>Some organizations now use formal assignment of intra-incident roles. Examples are “incident commander,” “communications manager,” and so on. These expedients are intended to delineate authority and responsibility within the group addressing an incident and to allow for smooth coordination across the resources being brought to bear. We have seen this approach work well and also not so well. Experienced groups work well while inexperienced ones struggle, and we note that the success of leaders depends critically on the composition of the work group. One important function of the leader is to be accountable for critical decisions that have operational consequences.
-->

<a id="ref-idm45637749564872"></a><a id="ref-idm45637749562616"></a>一些组织现在使用事件内角色的正式分配。例如“事件指挥官”、“通信经理”等。这些权宜之计旨在划定小组内处理事件的权威和责任，并允许在承担的资源之间进行顺利协调。我们已经看到这种方法运作良好，但也不太好。有经验的团队在没有经验的人挣扎的情况下工作得很好，我们注意到领导者的成功在很大程度上取决于工作组的组成。领导者的一项重要职能是对产生运营后果的关键决策负责。

<!-- English original
These methods of managing the costs of coordination have appeared because incident management is challenging. Very little research has been done to validate their use. The actual effects of these methods is an area ripe for study.
-->

由于事件管理具有挑战性，因此出现了这些管理协调成本的方法。很少有研究来验证它们的使用。这些方法的实际效果是一个成熟的研究领域。

<!-- English original
<a id="ref-sres_are_cognitive_agents_working_in_a_jo"></a>
-->

<a id="ref-sres_are_cognitive_agents_working_in_a_jo"></a>

<!-- English original
### SREs Are Cognitive Agents Working in a Joint Cognitive System
-->

### SRE 工程师是联合认知系统中的行动者

<!-- English original
<a id="ref-idm45637749548104"></a><a id="ref-idm45637749549128"></a><a id="ref-idm45637749559304"></a>SREs’ work is never accomplished without interaction with other people and machines. All these actors—human and machine—function as <em>cognitive agents</em>. It is impossible to adequately describe one actor’s work in isolation. Their interactions are based on each other’s capability, intention, and understanding of the situation. They coordinate, cooperate, and reason about others intentions. Together they form a <em>joint cognitive system</em> (JCS) (Hollnagel and Woods, 2006).
-->

<a id="ref-idm45637749548104"></a><a id="ref-idm45637749549128"></a><a id="ref-idm45637749559304"></a>如果没有与其他人和机器的互动，SRE 的工作就永远不会完成。所有这些参与者——人和机器——都充当 <em>认知代理人</em>。孤立地描述一位演员的作品是不可能的。他们的互动是基于彼此的能力、意图和对情况的理解。他们协调、合作和推理他人的意图。它们一起形成了 <em>关节认知系统</em> (JCS) (Hollnagel 和 Woods, 2006)。

<!-- English original
Much of SRE work during incidents requires reasoning about automation. What is the automation doing? What will it do next? How does it understand the situation? What will happen if we tell it to do <em>this</em> or <em>that</em>? Typically, automation is strong, silent, and hard to direct (Woods, 1997). Efforts to make automation a more useful cognitive “team player” have focused mainly on safety critical systems, such as airplane cockpits (e.g., Billings, 1996) or medical devices (e.g., Nemeth et al., 2005). The growing importance of internet-facing business systems has raised the stakes around automation in this realm.
-->

事件期间的大部分 SRE 工作都需要对自动化进行推理。自动化在做什么？接下来会做什么？它如何理解这种情况？如果我们告诉它 <em>this</em> 或 <em>that</em> 会发生什么？通常，自动化是强大的、沉默的、难以指导的（Woods，1997）。使自动化成为更有用的认知“团队参与者”的努力主要集中在安全关键系统上，例如飞机驾驶舱（例如，Billings，1996 年）或医疗设备（例如，Nemeth 等人，2005）。面向互联网的业务系统的重要性日益增长，这增加了该领域自动化方面的风险。

<!-- English original
SRE stories are filled with examples of automation-related troubles. Anyone who has deployed to production when they meant to deploy to test will have experienced this firsthand! Ironically, people are so used both to balky, awkward automation and to making up for it that they regard it as normal.<sup><a id="ref-ch28fn3-marker"></a>[3](#ref-ch28fn3)</sup>
-->

SRE 故事充满了与自动化相关的问题的例子。任何在打算部署测试时部署到生产中的人都会亲身体验过这一点！具有讽刺意味的是，人们既习惯于犹豫不决，尴尬的自动化，又习惯于弥补，以至于他们认为这是正常的。<sup><a id="ref-ch28fn3-marker"></a>[3](#ref-ch28fn3)</sup>

<!-- English original
When automation is a poor team player, human cognitive agents must make up the deficiency by doing extra cognitive work. When this work is required at already busy times, the automation is “clumsy” (Cook et al., 1991). A lot of automation presently deployed for use during incidents has this quality.
-->

当自动化是一个糟糕的团队参与者时，人类认知代理必须通过额外的认知工作来弥补不足。当在已经繁忙的时间需要这项工作时，自动化是“笨拙的”（Cook 等，1991）。目前在事件中部署的许多自动化具有这种质量。

<!-- English original
Although we know how to make automation a team player (Klein et al., 2004), the effort required and the rapid change of technology make it difficult to accomplish for all but the most critical systems. It is clear, however, that the improving overall performance of a JCS depends on making all the cognitive agents better team players (Klein et al., 2004).<a id="ref-idm45637749545608"></a><a id="ref-idm45637749553192"></a>
-->

尽管我们知道如何使自动化成为团队合作者（Klein 等人，2004 年），但所需的努力和技术的快速变化使得除了最关键的系统之外的所有系统都难以完成。然而，很明显，JCS 的整体性能提高取决于使所有认知代理成为更好的团队参与者（Klein 等，2004）。<a id="ref-idm45637749545608"></a><a id="ref-idm45637749553192"></a>

<!-- English original
<a id="ref-calibration_problem"></a>
-->

<a id="ref-calibration_problem"></a>

<!-- English original
## The Calibration Problem
-->

## 校准问题

<!-- English original
<a id="ref-ch28.html8"></a><a id="ref-ch28.html9"></a><a id="ref-ch28.html10"></a>SRE work depends on knowledge of how things work, how they don’t work, what interventions are available, and the consequences (likely and possible) of these interventions. This will include general knowledge (e.g., about a particular operating system feature), specific knowledge (e.g., how this particular system’s Redis is configured), and quite diverse knowledge (e.g., the code “freeze” scheduled for tomorrow will encourage people to deploy in advance and so today might be more challenging than usual).
-->

<a id="ref-ch28.html8"></a><a id="ref-ch28.html9"></a><a id="ref-ch28.html10"></a>SRE 的工作取决于事物如何运作、它们如何运作、可用的干预措施以及这些干预措施的后果（可能和可能的）。这将包括一般知识（例如，关于特定操作系统功能）、特定知识（例如，该特定系统的 redis 配置方式）和相当多样化的知识（例如，为明天安排的“冻结”代码将鼓励人们提前部署，因此今天可能比平常）。

<!-- English original
How do people know whether this knowledge is current or stale? What triggers a reassessment? In a fast-changing, complex world, no person can have a complete and detailed understanding. How can someone know that their current view is adequate for the immediate work they’re performing? What investments in improving that view are worthwhile?
-->

人们如何知道这些知识是当前的还是陈旧的？是什么触发了重新评估？在一个瞬息万变、复杂的世界中，没有人能有一个完整而详细的理解。有人如何知道他们当前的观点足以满足他们的即时工作？改善这种观点的投资有什么价值？

<!-- English original
<a id="ref-mental_models"></a>
-->

<a id="ref-mental_models"></a>

<!-- English original
### Mental Models
-->

### 心智模型

<!-- English original
<a id="ref-idm45637749537240"></a><a id="ref-idm45637749532664"></a>Researchers often use the term <em>mental model</em> to describe the collected knowledge about how a system works (Gentner and Stevens, 1983; for a discussion, see Cook, 2018). Although general knowledge can age gracefully, rapid change ensures more specific knowledge will quickly become stale. Engineers know this and update their mental models. They compare their understanding of how components, subsystems, networks, and applications connect and interact, and so on, with evidence from a multitude of sources.
-->

<a id="ref-idm45637749537240"></a><a id="ref-idm45637749532664"></a>研究人员经常使用术语 <em>心理模型</em> 来描述有关系统如何工作的收集知识（Gentner 和 Stevens，1983 年；有关讨论，请参见 Cook，2018）。尽管一般知识可以优雅地老化，但快速的变化确保更具体的知识很快就会变得陈旧。工程师知道这一点并更新他们的心理模型。他们将他们对组件、子系统、网络和应用程序如何连接和交互等的理解与来自众多来源的证据进行了比较。

<!-- English original
But this raises an important problem: how do engineers know when their mental models are stale <em>in ways that matter</em>? Modern systems change continuously. New code is deployed, new users stress the system in new ways, outside services stop working as expected, subtle factors combine to generate new interactions. It is impossible for any individual to keep up with all these changes—indeed, the agile paradigm reflects this. Given that so much change is happening and so much of it is taking place out of view, when should an engineer decide to spend time and effort to update their mental model and how should an engineer decide where to focus that attention? This is <em>the calibration problem</em>.
-->

但这引发了一个重要问题：工程师如何知道他们的心智模型何时过时<em>以重要的方式</em>? 现代系统不断变化。部署新代码，新用户以新的方式强调系统，外部服务停止按预期工作，微妙的因素结合起来产生新的交互。任何人都无法跟上所有这些变化——事实上，敏捷范式反映了这一点。鉴于如此多的变化正在发生，而且其中很多事情都在看待，工程师何时决定花时间和精力更新他们的心智模型，工程师应该如何决定将注意力集中在哪里？这是<em>校准问题</em>.

<!-- English original
<a id="ref-idm45637749523176"></a>Woods’ Theorem states: “As the complexity of a system increases, the accuracy of any single agent’s own model of that system decreases rapidly.” No amount of effort will be sufficient to make a mental model accurate and precise for the whole system. Even a partial system model that is “good enough” at one moment becomes stale as the system changes. The best that an individual can do is to attempt to maintain a mental model that is <em>sufficiently</em> accurate and <em>sufficiently</em> precise for the needs of the moment.
-->

<a id="ref-idm45637749523176"></a>伍兹定理指出：“随着系统复杂性的增加，任何单一代理人自己的系统模型的准确性都会迅速降低。” 再多的努力也不足以使整个系统的心智模型准确准确。即使是在某一时刻“足够好”的部分系统模型也会随着系统的变化而变得陈旧。一个人能做的最好的事情是尝试保持一个<em>足够</em>准确和<em>足够</em>满足当下需求的心理模型。

<!-- English original
Each person has a unique mental model, often quite different from the models of others. This is both an asset and a problem. It is an asset because the many different mental models present in an organization provide coverage of more aspects of the system than a single model could possibly give. It is a problem because the models are likely, where they overlap, to be incongruent. It is quite possible for individual mental models to disagree, which, in turn, creates a need to identify and resolve discrepancies across mental models.
-->

每个人都有一个独特的心理模型，通常与其他人的模型截然不同。这既是资产又是问题。它是一种资产，因为组织中存在的许多不同的心理模型提供了系统更多方面的覆盖范围，而不是单个模型所能提供的。这是一个问题，因为模型很可能在它们重叠的地方不一致。个别心理模型很可能存在分歧，这反过来又需要识别和解决心理模型之间的差异。

<!-- English original
This situation is shown schematically in [Figure 28-1](#ref-schematic_drawing_of_a_system_including_e) (see Woods 2018, section 2.3). Significantly, all the interaction with computing technology takes place through display artifacts. Together these create a “line of representation” that provides access and shows images of that technology. We cannot directly perceive the technology itself—the computers, programs, APIs, networks, and so on. Instead, the technology is represented by text and images displayed on screens. People take action on the underlying technology using keyboards, mice, and so forth and assess their impact via the representations. They interpret the responses via their mental models, inferring the composition and function of the underlying technology from these interactions.
-->

这种情况在 [图 28-1](#ref-schematic_drawing_of_a_system_including_e) 中示意性地显示（参见 Woods 2018，第 2.3 节）。重要的是，所有与计算技术的交互都是通过显示器工件进行的。这些共同创造了一条“表示线”，提供访问并显示该技术的图像。我们无法直接感知技术本身——计算机、程序、API、网络等。相反，该技术由屏幕上显示的文本和图像表示。人们使用键盘、鼠标等对底层技术采取行动，并通过表示评估它们的影响。他们通过他们的心理模型来解释反应，从这些相互作用中推断出底层技术的组成和功能。

<!-- English original
Broadly, people work “above the line” of representation, while the technology that they work on is “below the line.”
-->

从广义上讲，人们的工作“超出了代表线”，而他们所从事的技术却“低于界限”。

<!-- English original
<a id="ref-schematic_drawing_of_a_system_including_e"></a>
-->

<a id="ref-schematic_drawing_of_a_system_including_e"></a>

<!-- English original
![Schematic drawing of a system including elements above and below the line of representation. (© 2016 by Richard Cook, used by permission)](assets/ssre_2801.png)
-->

![系统的示意图，包括表示线上方和下方的元素。（© 2016 Richard Cook，经许可使用）](assets/ssre_2801.png)

<!-- English original
<em>Figure 28-1. Schematic drawing of a system including elements above and below the line of representation. (copyright © 2016 by Richard Cook, used by permission)</em>
-->

<em>图 28-1　系统的示意图，包括表示线上方和下方的元素。（版权所有 © 2016 Richard Cook，经许可使用）</em>

<!-- English original
<a id="ref-incidents_trigger_individual_recalibratio"></a>
-->

<a id="ref-incidents_trigger_individual_recalibratio"></a>

<!-- English original
### Incidents Trigger Individual Recalibration
-->

### 事件促使个人重新校准

<!-- English original
<a id="ref-idm45637749529720"></a><a id="ref-idm45637749529016"></a>An incident begins when an individual encounters anomalous behavior and begins exploring its sources and consequences. Incidents are first and foremost <em>anomalies</em>. The difference between what is expected and what is observed is the driver for what happens next. This difference is a signal that the observer’s mental model is out of calibration with <em>this part</em> of the system. That mental model can be either coarse or highly precise, but the anomaly is evidence that it is not accurate.
-->

<a id="ref-idm45637749529720"></a><a id="ref-idm45637749529016"></a>当个人遇到异常行为并开始探索其来源和后果时，事件就开始了。事件首先是<em>异常</em>。预期和观察到的差异是接下来发生的事情的驱动因素。这种差异是观察者的心理模型与系统的 <em>这一部分</em> 无法校准的信号。这种心智模型可以是粗略的，也可以是高度精确的，但异常证明了它不准确。

<!-- English original
Incident response is, in a large sense, a process of recalibrating the observer’s mental model for <em>this part</em> of the system. Searching for a “cause” of the anomaly is driven by the mental model and serves to update it. Note particularly the emphasis on <em>this part</em> of the system. Complexity and change will foil any attempt at broad mental model updating. An observer’s recalibration of their mental model is bounded by the incident and focused by the process of inquiry.
-->

在很大程度上，事件响应是一个重新校准观察者的心理模型的过程，以适应系统的 <em>这一部分</em>。寻找异常的“原因”是由心理模型驱动的，并用于更新它。特别注意系统的<em>这一部分</em>的重点。复杂性和变化将阻碍任何对广泛心理模型更新的尝试。观察者对其心智模型的重新校准受事件的限制，并以探究的过程为重点。

<!-- English original
We hypothesize that experts have fine-grained, accurate mental models of specific parts of the system that they understand are critical or likely to fail. They can exploit these mental models to solve problems quickly and, in solving them, update their mental models in ways that are likely to serve their future needs. Even though novices and less expert practitioners begin with coarser, less accurate mental models, the experience of an incident can allow them to enhance their mental models of <em>this part</em> of the system.
-->

我们假设专家对系统的特定部分进行了细粒度、准确的心理模型，他们理解这些部分是关键的或可能失败的。他们可以利用这些心理模型来快速解决问题，并以可能满足他们未来需求的方式更新他们的心智模型。尽管新手和不太专业的从业者从粗略、不太准确的心理模型开始，但事件的体验可以让他们增强他们对系统的 <em>这部分</em> 的心理模型。

<!-- English original
Incidents also serve as platforms for developing expertise. Significant incident responses are rarely carried out by solo practitioners. Involvement of novices in incident response appears to promote development of expertise. Observing exploration of the anomaly provides novices with opportunities to refine their mental models in tandem with the expert. Incident handling has sharp focus and takes on the complexity of the real world in ways that are seldom matched by more formal training activities.
-->

事件还作为发展专业知识的平台。单身从业者很少进行重大事件响应。新手参与事件响应似乎促进了专业知识的发展。观察异常的探索为新手提供了与专家一起改进他们的心理模型的机会。事件处理具有强烈的重点，并以很少与更正式的培训活动相匹配的方式处理现实世界的复杂性。

<!-- English original
<a id="ref-incidents_are_opportunities_for_collectiv"></a>
-->

<a id="ref-incidents_are_opportunities_for_collectiv"></a>

<!-- English original
### Incidents Are Opportunities for Collective Recalibration
-->

### 事件为团队提供共同校准的机会

<!-- English original
<a id="ref-idm45637749499048"></a><a id="ref-idm45637749509128"></a><a id="ref-idm45637749505896"></a>The problem facing the individual practitioner has a parallel in the larger organization: <em>how can an organization know when its collective understanding of a complex system needs updating?</em> Given the limited resources available, how should an organization devote time and effort to maintaining people’s appreciation for the way that the system really works, what its vulnerabilities are, and what to expect in the future?
-->

<a id="ref-idm45637749499048"></a><a id="ref-idm45637749509128"></a><a id="ref-idm45637749505896"></a>个人从业者面临的问题在较大的组织中有一个相似之处：<em>组织如何知道其对复杂系统的集体理解何时需要更新？</em> 鉴于可用资源有限，组织应该如何投入时间和精力来维持人们对系统真正运作方式的欣赏，它的脆弱性是什么，未来会发生什么？

<!-- English original
We can use incidents to focus attention here as well. Incidents are messages from the underlying system about where trouble lies. Examining these events more broadly can provide useful insights into how the system really works, allowing the individuals involved to update their mental models. Incidents point to parts of the system where trouble has occurred. They are the most relevant indicators of what part of the system is <em>this part</em>.
-->

我们也可以在这里使用事件来集中注意力。事件是来自底层系统的关于麻烦在哪里的消息。更广泛地检查这些事件可以为系统的真正工作方式提供有用的见解，允许相关人员更新他们的心理模型。事件指向系统中发生故障的部分。它们是系统哪个部分的最相关指标<em>这部分</em>。

<!-- English original
The idea that incidents might be broadly useful to the organization is not new. Accident research has long emphasized the value of incidents as pointers (cf. Woods et al., 2010) and quality theory encourages the use of incidents and windows into processes and problems (cf. Deming, 1982). The use of postmortems (Allspaw, 2012) can provide insights into systems and their operations that would not be otherwise available.
-->

事件可能对该组织有用的想法并不新鲜。事故研究长期以来一直强调事件的价值作为指针（参见 Woods 等人，2010 年），质量理论鼓励将事件和窗口使用到过程和问题中（参见 Deming，1982）。使用事后复盘 (Allspaw, 2012) 可以提供对系统及其操作的见解，这些操作将无法获得。

<!-- English original
The key idea here is that complexity and change make broad, generic efforts at “understanding” existing systems relatively inefficient. In contrast, incidents point to specific places where mental models of the system are in need of recalibration. Incidents are timely, relevant information about where effort and attention should go.
-->

这里的关键思想是，复杂性和变化使“理解”现有系统的广泛、通用的努力相对低效。相比之下，事件指向系统的心理模型需要重新校准的特定地方。事件及时、相关信息，说明应付出什么努力和注意力。

<!-- English original
We acknowledge that this view is diametrically opposed to the approaches most often used to manage incidents. In many organizations, incidents are collected, reduced to a database entry, and quickly forgotten. Management “by the numbers” demands swift resolution of incidents and rewards their reduction to a set of categories. This has the effect of ignoring (or at least diminishing) the value of incidents as starting points for deeper and more thorough investigation. It is ironic that such expensively purchased data is so quickly discarded.<a id="ref-idm45637749502328"></a><a id="ref-idm45637749503192"></a><a id="ref-idm45637749494904"></a>
-->

我们承认，这一观点与最常用于管理事件的方法截然相反。在许多组织中，事件被收集起来，归结为数据库条目，并很快被遗忘。“按数字”管理要求迅速解决事件并奖励将其简化为一组类别。这具有忽略（或至少减少）事件价值作为更深入和更彻底调查的起点的效果。具有讽刺意味的是，如此昂贵的购买数据被如此迅速地丢弃。<a id="ref-idm45637749502328"></a><a id="ref-idm45637749503192"></a><a id="ref-idm45637749494904"></a>

<!-- English original
<a id="ref-what_are_the_implications_of_all_thisques"></a>
-->

<a id="ref-what_are_the_implications_of_all_thisques"></a>

<!-- English original
## What Are the Implications of All This?
-->

## 这一切的含义是什么？

<!-- English original
Incidents are remarkably frequent. For many systems the organizationally acknowledged incident rate is one or two <em>per day</em>. We know of some places where the rate is much higher. In many firms, coping with incidents is a constant struggle that consumes resources and attention. It is clear that this will continue and that, as the complexity and significance of systems increase, the consequences of incidents are likely to increase. Because the systems and environment are continuously changing, the loci, character, and impact of incidents will change. However, it’s equally true that incidents are valuable sources of information that can—under the right conditions and with effort—be harvested.
-->

事件非常频繁。对于许多系统，组织上公认的事件发生率为每天一到两个 <em></em>。我们知道一些地方的价格要高得多。在许多公司中，应对事件是消耗资源和注意力的持续斗争。很明显，这种情况将继续下去，随着系统的复杂性和重要性的增加，事件的后果可能会增加。因为系统和环境在不断变化，事件的轨迹、特征和影响会发生变化。然而，同样真实的是，事件是有价值的信息来源，可以在适当的条件下努力收获。

<!-- English original
<a id="ref-incidents_will_continue"></a>
-->

<a id="ref-incidents_will_continue"></a>

<!-- English original
### Incidents Will Continue
-->

### 事件将继续

<!-- English original
<a id="ref-idm45637749479752"></a><a id="ref-idm45637749492856"></a>This situation is not going to get better. Instead it is likely that the problem will become even more difficult. The stakes for system operations are rising as more business functions are embedded into systems and daily business operations become more dependent on them. The complexity of these systems continues to grow. Attempts to tame this complexity have sometimes shifted the locus of human operator attention but have not and will not eliminate the need for operators to make sense of what is happening.
-->

<a id="ref-idm45637749479752"></a><a id="ref-idm45637749492856"></a>这种情况不会好转。相反，问题可能会变得更加困难。随着越来越多的业务功能嵌入到系统中，日常业务运营变得更加依赖它们，系统运营的风险正在上升。这些系统的复杂性不断增长。试图驯服这种复杂性有时会转移人类操作员的注意力，但没有也不会消除操作员理解正在发生的事情的需要。

<!-- English original
As in other industries, technological progress appears to simultaneously reduce the number of major incidents while also <em>increasing</em> their consequences. The result is that major events occur less frequently but, when they do happen, have greater effects than in the past. The connectedness and responsiveness of modern systems makes disturbance propagation faster and more widespread than in the past.
-->

与其他行业一样，技术进步似乎同时减少了重大事件的数量，同时也<em>增加了</em>其后果。结果是重大事件发生的频率较低，但当它们确实发生时，它的影响比过去更大。现代系统的连通性和响应性使得干扰传播比过去更快、更广泛。

<!-- English original
We note that much of the industry dialog around development of large systems implicitly assumes that future systems will be, practically speaking, “incident free.” This is a dangerous technofantasy, an <em>idée fixe</em>. The history of systems of all sorts, and especially that of information technology, does not support this idea. Incidents will continue to occur, to threaten, and to demand attention. Failure to build systems—technical and organizational—with features suitable to incident management is malpractice.
-->

我们注意到，许多围绕大型系统开发的行业对话隐含地假设未来的系统实际上将是“没有事件的”。这是一个危险的技术幻想，一个 <em>IDée fixe</em>。各种系统的历史，尤其是信息技术的历史，并不支持这一想法。事件将继续发生，威胁，并要求关注。未能构建具有适合事件管理功能的系统（技术和组织）是一种不当行为。

<!-- English original
<a id="ref-incidents_will_impose_costs"></a>
-->

<a id="ref-incidents_will_impose_costs"></a>

<!-- English original
### Incidents Will Impose Costs
-->

### 事件将带来成本

<!-- English original
<a id="ref-ch28.html11"></a><a id="ref-ch28.html12"></a>The cost of incidents is difficult to measure but certainly may be large. Back-of-the-envelope calculations suggest that a day’s outage for a major airline can generate losses in excess of &#36;200 million. It is practically impossible to calculate cost of existential events such as the Knight Capital collapse in 2012.
-->

<a id="ref-ch28.html11"></a><a id="ref-ch28.html12"></a>事件的成本很难衡量，但肯定可能很大。信封背后的计算表明，大型航空公司一天的服务中断可能会产生超过 &#36;200 百万的损失。计算 2012 年骑士资本崩溃等生存事件的成本几乎是不可能的。

<!-- English original
The direct costs of incidents include their immediate effects on revenue, costs of response, and so on. [Table 28-3](#ref-some_direct_costs_of_incidents) lists some of these.
-->

事件的直接成本包括它们对收入、响应成本等的直接影响。[表 28-3](#ref-some_direct_costs_of_incidents) 列出了其中的一些。

<!-- English original
<table id="ref-some_direct_costs_of_incidents">
<caption><span>Table 28-3. </span>Some direct costs of incidents</caption>
<thead>
<tr>
<th>Incident</th>
<th>Costs</th>
</tr>
</thead>
<tbody>
<tr>
<td>Downtime</td>
<td>
<ul>
<li>
<p>Revenue loss</p>
</li>
<li>
<p>Service penalty payments</p>
</li>
<li>
<p>Restoration effort</p>
</li>
</ul>
</td>
</tr>
<tr>
<td>Response</td>
<td>
<ul>
<li>
<p>Staff salary for incident response</p>
</li>
<li>
<p>Opportunity cost of diverting staff attention to incidents</p>
</li>
<li>
<p>Cost of implementing post-incident action items</p>
</li>
</ul>
</td>
</tr>
<tr>
<td>Organizational overhead</td>
<td>
<ul>
<li>
<p>Maintaining incident tracking systems</p>
</li>
</ul>
</td>
</tr>
<tr>
<td>Regulatory</td>
<td>
<ul>
<li>
<p>Compliance reporting</p>
</li>
<li>
<p>Financial penalties</p>
</li>
<li>
<p>Regulatory interference in dev/ops</p>
</li>
</ul>
</td>
</tr>
</tbody>
</table>
-->

<table id="ref-some_direct_costs_of_incidents">
<caption><span>表 28-3　</span>一些事件的直接成本</caption>
<thead>
<tr>
<th>事件</th>
<th>成本</th>
</tr>
</thead>
<tbody>
<tr>
<td>停机时间</td>
<td>
<ul>
<li>
<p>收入损失</p>
</li>
<li>
<p>服务罚款支付</p>
</li>
<li>
<p>恢复努力</p>
</li>
</ul>
</td>
</tr>
<tr>
<td>响应</td>
<td>
<ul>
<li>
<p>事件响应的工作人员工资</p>
</li>
<li>
<p>将员工注意力转移到事件中的机会成本</p>
</li>
<li>
<p>实施事后行动项的成本</p>
</li>
</ul>
</td>
</tr>
<tr>
<td>组织开销</td>
<td>
<ul>
<li>
<p>维护事件跟踪系统</p>
</li>
</ul>
</td>
</tr>
<tr>
<td>调控</td>
<td>
<ul>
<li>
<p>合规报告</p>
</li>
<li>
<p>财务处罚</p>
</li>
<li>
<p>开发/运营中的监管干扰</p>
</li>
</ul>
</td>
</tr>
</tbody>
</table>

<!-- English original
Although these costs are certainly significant, the indirect costs of incidents are equally disturbing. [Table 28-4](#ref-some_indirect_costs_of_incidents) shows some of these costs. Reputational injury, distraction, brittleness, and what we call “developmental drag” are not easily quantified. Even so, these indirect costs of incidents have the potential to be crippling. Again, there is an ironic quality here: the importance of the existing code base to successful operations is so great that modifications are shunned for fear of damaging that base. Any incident arising from or related to that code base reinforces that fear. Over time, that base becomes brittle and the number of people left in the organization willing to tackle it decreases.
-->

尽管这些成本肯定很重要，但事件的间接成本同样令人不安。[表 28-4](#ref-some_indirect_costs_of_incidents) 显示了其中一些成本。声誉伤害、分心、脆弱以及我们所谓的“发展阻力”是不容易量化的。即便如此，这些间接事件的成本也有可能造成严重的削弱。同样，这里有一个具有讽刺意味的品质：现有代码库对成功运营的重要性如此之大，以至于修改被回避，以免破坏该基础。由该代码库引起或与之相关的任何事件都加强了这种恐惧。随着时间的推移，该基地变得脆弱，组织中愿意解决它的人数减少了。

<!-- English original
<table id="ref-some_indirect_costs_of_incidents">
<caption><span>Table 28-4. </span>Some indirect costs of incidents</caption>
<thead>
<tr>
<th>Incident</th>
<th>Costs</th>
</tr>
</thead>
<tbody>
<tr>
<td>Reputation injury</td>
<td>
<ul>
<li>
<p>Customers lose confidence in the product and firm</p>
</li>
<li>
<p>Other products and firms gain competitive advantage</p>
</li>
<li>
<p>Downward pressure on pricing</p>
</li>
</ul>
</td>
</tr>
<tr>
<td>Organizational distraction</td>
<td>
<ul>
<li>
<p>Management takes more active role in addressing problems and “handling” events</p>
</li>
<li>
<p>Incidents feed into (and can shape) internal political agendas</p>
</li>
</ul>
</td>
</tr>
<tr>
<td>Increasing brittleness</td>
<td>
<ul>
<li>
<p>Fear of triggering hidden vulnerabilities or introducing new ones creates reluctance to repair/migrate/refactor legacy code or infrastructure</p>
</li>
</ul>
</td>
</tr>
<tr>
<td>Developmental drag</td>
<td>
<ul>
<li>
<p>More uncertainty about cost of adapting to new situations</p>
</li>
<li>
<p>Efforts to control change to prevent failures (CABs, code freezes, etc.) undermine agility</p>
</li>
<li>
<p>Technical staff lose confidence in management, develop covert work practices, or leave the firm</p>
</li>
</ul>
</td>
</tr>
</tbody>
</table>
-->

<table id="ref-some_indirect_costs_of_incidents">
<caption><span>表 28-4　</span>事件的一些间接成本</caption>
<thead>
<tr>
<th>事件</th>
<th>成本</th>
</tr>
</thead>
<tbody>
<tr>
<td>声誉伤害</td>
<td>
<ul>
<li>
<p>客户对产品和公司失去信心</p>
</li>
<li>
<p>其他产品和公司获得竞争优势</p>
</li>
<li>
<p>定价下行压力</p>
</li>
</ul>
</td>
</tr>
<tr>
<td>组织分心</td>
<td>
<ul>
<li>
<p>管理层在解决问题和“处理”事件方面发挥更积极的作用</p>
</li>
<li>
<p>事件进入（并可以塑造）内部政治议程</p>
</li>
</ul>
</td>
</tr>
<tr>
<td>增加脆性</td>
<td>
<ul>
<li>
<p>害怕触发隐藏的漏洞或引入新漏洞会导致不愿修复/迁移/重构遗留代码或基础设施</p>
</li>
</ul>
</td>
</tr>
<tr>
<td>发展阻力</td>
<td>
<ul>
<li>
<p>适应新情况的成本的更多不确定性</p>
</li>
<li>
<p>努力控制变更以防止故障（出租车、代码冻结等）破坏敏捷性</p>
</li>
<li>
<p>技术人员对管理失去信心，发展隐蔽的工作实践，或离开公司</p>
</li>
</ul>
</td>
</tr>
</tbody>
</table>

<!-- English original
Of particular importance is the developmental drag that results from organizations seeking to manage vulnerability. Change “review” or “advisory” boards are an organizational reflection of the desire to avoid future failures. Although this mechanism might indeed forestall some ill-conceived changes, the burden it imposes can be great. Such boards consume valuable resources, generate delays in addressing problems, lead to release clumping, and can even produce covert work systems (Hirschhorn, 1998; p. 61).
-->

特别重要的是组织寻求管理脆弱性的发展阻力。变更“审查”或“咨询”板是避免未来失败的愿望的组织反映。尽管这种机制可能确实可以阻止一些构思不周的变化，但它带来的负担可能很大。这些板消耗宝贵的资源，在解决问题上产生延迟，导致释放结块，甚至可以产生隐蔽的工作系统（Hirschhorn，1998；第 61 页）。

<!-- English original
Even though these costs are real, they are difficult to quantify and can escape from management view.
-->

尽管这些成本是真实的，但它们很难量化，并且可以逃避管理的视野。

<!-- English original
From a management perspective, incidents are best regarded as unplanned investments in system performance. The challenge to managers is to find ways to extract the greatest return on investment (ROI) from incidents.<a id="ref-idm45637749432264"></a><a id="ref-idm45637749423112"></a>
-->

从管理的角度来看，事件最好被视为对系统性能的计划外投资。管理者面临的挑战是找到从事件中获得最大投资回报 (ROI) 的方法。<a id="ref-idm45637749432264"></a><a id="ref-idm45637749423112"></a>

<!-- English original
<a id="ref-incident_patterns_will_change"></a>
-->

<a id="ref-incident_patterns_will_change"></a>

<!-- English original
### Incident Patterns Will Change
-->

### 事件模式将发生变化

<!-- English original
<a id="ref-idm45637749428088"></a><a id="ref-idm45637749426792"></a>The complexity of systems and diversity of the surrounding environment continue to increase. New connections will be made and old ones will be severed. The pattern of incidents will necessarily change, as well; like the financial disclaimer says: “Past performance is no guarantee of future results.”
-->

<a id="ref-idm45637749428088"></a><a id="ref-idm45637749426792"></a>系统的复杂性和周围环境的多样性不断增加。将建立新的连接，旧的连接将被切断。事件的模式也必然会改变；就像财务免责声明说：“过去的表现并不能保证未来的业绩。”

<!-- English original
Although much is invested in incident tracking systems, there is little evidence that these methods predict the locus or nature of future failures. For larger systems the associated administrative bureaucracy produces little of value. Instead, it appears to function largely as a kind of sea anchor—a drag from behind that the captain hopes will keep the organizational bow pointed in a safe direction.
-->

尽管在事件跟踪系统上投入了大量资金，但几乎没有证据表明这些方法可以预测未来故障的轨迹或性质。对于较大的系统，相关的行政官僚机构几乎没有产生任何价值。相反，它似乎在很大程度上充当了一种海锚——船长希望将组织弓保持在安全的方向上。

<!-- English original
<a id="ref-incidents_point_to_specific_calibration_p"></a>
-->

<a id="ref-incidents_point_to_specific_calibration_p"></a>

<!-- English original
### Incidents Point to Specific Calibration Problems and Locations
-->

### 事件能暴露哪里出现了校准偏差

<!-- English original
The calibration problem (see [“The Calibration Problem”](#ref-calibration_problem)) is a fundamental challenge. Successfully troubleshooting, repairing, and modifying a system requires an accurate model of that system. Complexity and change ensure that any system model will become stale. No single agent (human or machine) can maintain an accurate model of such a system. Instead, the need to troubleshoot, repair, and modify a system demands continuous effort to improve the accuracy of the agent’s model.
-->

校准问题（参见 [“校准问题”](#ref-calibration_problem)）是一个基本挑战。成功排除、修复和修改系统需要该系统的准确模型。复杂性和变化确保任何系统模型都将变得陈旧。任何单一的代理（人或机器）都无法保持这种系统的准确模型。相反，需要对系统进行故障排查、修复和修改需要持续努力来提高代理模型的准确性。

<!-- English original
But the sheer scale of modern systems makes any generic effort at maintaining calibration an exercise in futility. No one can possibly read and digest all of the code, all of the manuals, all of the protocols that comprise a modern system. Instead, we need to focus the limited resources available for recalibration on what is most relevant.
-->

但是现代系统的庞大规模使任何用于保持校准的通用努力都是徒劳的。没有人可以阅读和消化所有的代码、所有的手册、所有构成现代系统的协议。相反，我们需要将可用于重新校准的有限资源集中在最相关的内容上。

<!-- English original
Incidents are salient guides to where recalibration is needed. Incidents are the <em>only</em> unambiguous information available about a lack of calibration. They are pointers (albeit <em>untyped</em> pointers) to areas of the system where recalibration is needed (Cook, 2017). Incidents are messages sent from the underlying system about our miscalibration. They are the most efficient means of knowing where to direct efforts at restoring calibration.
-->

事件是需要重新校准的重要指南。事件是<em>仅</em>关于缺乏校准的明确信息。它们是指向需要重新校准的系统区域的指针（尽管 <em>未类型化</em> 指针）（Cook，2017）。事件是从底层系统发送的关于我们错误校准的消息。它们是知道在哪里恢复校准的最有效方法。

<!-- English original
<a id="ref-what_should_happen_nextquestion_mark"></a>
-->

<a id="ref-what_should_happen_nextquestion_mark"></a>

<!-- English original
## What Should Happen Next?
-->

## 接下来应该发生什么？

<!-- English original
<a id="ref-ch28.html13"></a>Harvesting the value of incidents is not easy, but it is possible. Some promising approaches to gleaning and sharing insights from incidents have been identified. Much of the value of incidents comes from comparison and contrast across incidents. The many difficulties of incident management and post-incident reconstruction and analysis are ripe for innovative approaches. The value of incidents as <em>efficient</em> pointers to the need for calibration strongly suggests that learning how to learn from incidents will be crucial to developing the adaptive capacity to weather new forms of challenge and to grasp new opportunities.
-->

<a id="ref-ch28.html13"></a>收获事件的价值并不容易，但这是可能的。已经确定了一些从事件中收集和分享见解的有希望的方法。事件的大部分价值来自事件的比较和对比。事件管理和事后重建和分析的许多困难对于创新方法来说已经成熟。事件的价值<em>效率</em> 表明需要校准的指针强烈表明，学习如何从事件中学习对于培养适应新形式的挑战和抓住新机会的适应能力至关重要。

<!-- English original
<a id="ref-build_a_corpus_of_cases"></a>
-->

<a id="ref-build_a_corpus_of_cases"></a>

<!-- English original
### Build a Corpus of Cases
-->

### 建立案例库

<!-- English original
<a id="ref-idm45637749410040"></a>Through efforts such as the SNAFU Catcher consortium, there is a clear need to identify and build a corpus of cases from modern software organizations. We have experience in doing this in other domains, such as healthcare (e.g., Cook, Woods, MacDonald, 1991). Although it requires effort and expertise, it’s the basis for exploring the settings and challenges of software service worlds.
-->

<a id="ref-idm45637749410040"></a>通过 SNAFU Catcher Consortium 等努力，显然需要从现代软件组织中识别和构建案例语料库。我们在其他领域（例如，Cook, Woods, MacDonald, 1991）方面有这样做的经验。尽管它需要努力和专业知识，但它是探索软件服务世界的设置和挑战的基础。

<!-- English original
There are, of course, many existing case collections. Indeed, every enterprise has large datasets recording many incidents that have occurred. But these collections are mostly mute about the human performance, problem representations, and cognitive processes that took place. The descriptions are, in terms of [Figure 28-1](#ref-schematic_drawing_of_a_system_including_e), about “below the line.” The corpus of cases that is needed now explicitly and in detail characterize “above the line” processes.
-->

当然，有许多现有的案例集。实际上，每个企业都有大型数据集，记录了许多已发生的事件。但这些集合大多是关于人类表现、问题表示和发生的认知过程的沉默。根据[图 28-1](#ref-schematic_drawing_of_a_system_including_e)的描述，关于“线下”的描述。现在明确和详细地描述了“线上”过程的案例语料库。

<!-- English original
A corpus of cases will allow us to see how different types of “incidents” unfold and are managed from multiple perspectives, and allow for asking questions that probe for the similarities and differences between events, organizations, type of business, and so on. Examples of questions include the following:
-->

案例库将使我们能够了解不同类型的“事件”如何展开和从多个角度进行管理，并允许提出问题，探讨事件、组织、业务类型等之间的异同。问题示例包括：

<!-- English original
- How does the flow of attention move and/or migrate as an incident evolves?
- How do different teams of responders describe their vantage point and understand one another?
- What do people <em>actually do</em> during the response to incidents and anomalies that they don’t make explicit? What tricks or shortcuts do they use that others aren’t aware of? What tools are useful? Which ones are distracting?
- What influence does time and consequence pressure have on the management of a given incident? How do structured responses (e.g., incident handling training, assigning authority to specific individuals) work in practice?
- How do teams perceive what parts of their application or systems are “risky” to touch? How did this view arise? How accurate is it?
-->

- 随着事件的发展，注意力的流动如何移动和/或迁移？
- 不同的响应团队如何描述他们的有利位置并相互理解？
- 人们 <em>在回应他们没有明确的事件和异常时实际上做了什么</em>？他们使用了其他人不知道的哪些技巧或快捷方式？哪些工具有用？哪些让人分心？
- 时间和后果压力对给定事件的管理有什么影响？结构化响应（例如，事件处理培训、赋予特定个人的权限）如何在实践中发挥作用？
- 团队如何看待他们的应用程序或系统的哪些部分触摸“风险”？这种观点是如何产生的？它有多准确？

<!-- English original
A corpus of cases does not provide answers. Instead, it helps identify lines of inquiry likely to prove useful.
-->

案例语料库不提供答案。相反，它有助于确定可能证明有用的调查线。

<!-- English original
<a id="ref-focus_on_making_automation_a_team_player"></a>
-->

<a id="ref-focus_on_making_automation_a_team_player"></a>

<!-- English original
### Focus on Making Automation a Team Player in SRE Work
-->

### 让自动化成为 SRE 工程师的协作伙伴

<!-- English original
<a id="ref-idm45637749398168"></a><a id="ref-idm45637749394856"></a>The SRE work world is a <a id="ref-idm45637749393400"></a>JCS, which is composed of cognitive agents, mostly people but, increasingly, automation as well. Making automation a team player in a JCS is challenging (Klein G. et al., 2004).
-->

<a id="ref-idm45637749398168"></a><a id="ref-idm45637749394856"></a>SRE 工作世界是一个 <a id="ref-idm45637749393400"></a>JCS，它由认知代理组成，主要是人，但也越来越多地自动化。在 JCS 中使自动化成为团队合作者具有挑战性（Klein G. et al., 2004）。

<!-- English original
There is already a lot of automation in systems, and SREs (and others) make sense of system behaviors by reasoning about how it works and fails. Load balancers, failovers, rate limiters, alerters, and a host of other automatic processes are essential to making systems work. Some incidents are simply unexpected interactions of these processes. Such incidents can be difficult to understand, especially when the individual processes are “doing” their jobs correctly.
-->

系统中已经有很多自动化，SRE（和其他）通过推理它如何工作和失败来理解系统行为。负载均衡器、故障转移、速率限制器、告警器和许多其他自动流程对于使系统工作至关重要。有些事件只是这些过程的意想不到的交互。此类事件可能难以理解，尤其是当各个流程正确“完成”工作时。

<!-- English original
More recently a new layer has appeared: automation intended to keep track of and direct the automation. When difficulty managing automation spurs the development of new automation, systems become even more difficult for SREs to understand and direct. The situation has an analog in medicine: the widespread use of antibiotics in hospitals promoted development of resistant microorganisms that produce <em>nosocomial</em>—that is, “hospital acquired”—infections that, in turn, led to development of even more potent antibiotics. <a id="ref-idm45637749384840"></a>The term <em>nosocomial automation</em> is sometimes used to describe automation intended to handle the problems caused by automation (Woods and Cook, 1991).
-->

最近出现了一个新层：用于跟踪和指导自动化的自动化。当管理自动化的难度推动新自动化的发展时，系统变得更加难以理解和指导。这种情况在医学上有类似的作用：在医院广泛使用抗生素促进了产生耐药性微生物的发展，这些微生物产生了<em>医院</em>——即“医院获得性”——感染，反过来又导致了更有效的发展抗生素。<a id="ref-idm45637749384840"></a>术语 <em>医院自动化</em> 有时用于描述用于处理自动化引起的问题的自动化（Woods 和 Cook，1991）。

<!-- English original
Ironically, although intended to relieve SREs of work, automation adds to systems’ complexity and can easily make that work even more difficult (Cook and Woods, 1996). This is likely to become an even more challenging issue for SREs as layers of automation (e.g., artificial intelligence) are added to the operational elements of our systems. The need for team play has never been more acute.
-->

具有讽刺意味的是，虽然旨在减轻 SRE 的工作，但自动化增加了系统的复杂性，并且可以轻松地使这项工作变得更加困难（Cook and Woods，1996）。随着自动化层（例如，人工智能）被添加到我们系统的操作元素中，这可能会成为 SRE 更具挑战性的问题。对团队合作的需求从未如此强烈。

<!-- English original
<a id="ref-address_the_calibration_problem"></a>
-->

<a id="ref-address_the_calibration_problem"></a>

<!-- English original
### Address the Calibration Problem
-->

### 解决校准问题

<!-- English original
<a id="ref-idm45637749390152"></a><a id="ref-idm45637749380760"></a>Software engineering teams (SREs as well as others) continually build and calibrate their models of how systems are connected and behave. The need to keep these models up to date extends across the entire organization and is especially acute for SREs. The calibration problem is critical to enterprise success. Support for SRE calibration would promote learning about narrow technical details and also broader relationships that nourish and constrain work above the line.
-->

<a id="ref-idm45637749390152"></a><a id="ref-idm45637749380760"></a>软件工程团队（SRE 以及其他）不断构建和校准他们的系统如何连接和行为的模型。使这些模型保持最新的需求延伸到整个组织，对 SRE 来说尤其紧迫。校准问题对企业成功至关重要。对 SRE 校准的支持将促进了解狭窄的技术细节以及更广泛的关系，这些关系滋养和限制工作线上方的工作。

<!-- English original
Concentrating on SRE calibration alone is unlikely to produce enterprise success. SRE work takes place inside the framework of the enterprise and depends on resources, guidance, and goals the SRE workforce does not control. The problems confronting SREs are intimately connected to development, infrastructure, marketing, and customer support activities.
-->

仅专注于 SRE 校准不太可能产生企业成功。SRE 工作发生在企业的框架内，取决于 SRE 员工无法控制的资源、指导和目标。SRE 面临的问题与开发、基础设施、营销和客户支持活动密切相关。

<!-- English original
We have argued that incidents point to where calibration is needed. This need is not, however, restricted to the SRE workforce. Incidents are the most relevant empirical data about how the system works, what it is capable of, and what is likely in the future. As technical systems become more complex, the need for calibration becomes more acute. Experience with incidents and their meanings needs to be shared across the organization. Building environments that support the development of coherent, relevant descriptions of incidents and their meanings is essential if the “above the line” part of the system is to make progress on the “below the line” part.
-->

我们认为事件指向需要校准的地方。然而，这种需求不仅限于 SRE 劳动力。事件是关于系统如何工作、它的能力以及未来可能发生的最相关的经验数据。随着技术系统变得越来越复杂，校准的需求变得更加尖锐。事件及其意义的经验需要在整个组织中共享。如果系统的“线上”部分要在“线下”部分取得进展，支持发展连贯的事件及其含义的建筑环境是必不可少的。

<!-- English original
Especially when an incident has significant bottom-line consequences, extracting meaning from it is likely to take place in a charged and even acrimonious atmosphere. Efforts to “spin” interpretations of the event become attractive, especially in highly bureaucratic organizations. Internal political strife can lead actors to shape incident stories to their purposes. In such settings, the need for solid, carefully conducted and presented incident investigations takes on even greater organizational significance.
-->

尤其是当事件具有重大的底线后果时，从中提取意义很可能发生在充满激情甚至激烈的氛围中。对活动进行“旋转”解释的努力变得有吸引力，尤其是在高度官僚的组织中。内部的政治冲突会导致行为者按照自己的目的塑造事件故事。在这种情况下，对可靠、精心进行和呈现的事件调查的需求具有更大的组织意义。

<!-- English original
There are opportunities for significant improvements in understanding how people work at the sharp end of practice and how to better support that work, both technically and organizationally. Our studies indicate that the industry is more attuned to the need for calibration than in the past and that experiments that combine organizational and technical components are underway in many firms. The presence of these experiments is encouraging. Capitalizing on these experiments to achieve velocity is hobbled by difficulties in sharing results, the “spin” that seems to follow every effort, and the paucity of tools for extracting the lessons learned from them. More efforts like the SNAFU Catchers consortium will be welcome.
-->

在理解人们在实践的急剧结束时如何工作以及如何更好地支持这些工作，无论是在技术上还是在组织上，都有机会进行重大改进。我们的研究表明，该行业比过去更适应校准的需求，并且许多公司正在进行结合组织和技术组件的实验。这些实验的存在令人鼓舞。利用这些实验来实现速度的困难因共享结果的困难、似乎伴随着一切努力的“旋转”以及从中汲取经验教训的工具的缺乏而陷入困境。欢迎更多像 Snafu Catchers Consortium 这样的努力。

<!-- English original
This chapter was not intended to slay any particular dragons that the SRE world faces; it only sketches them and points to where they sleep.<a id="ref-idm45637749367624"></a>
-->

本章无意杀死 SRE 世界面临的任何特定龙；它只绘制它们并指向它们睡觉的地方。<a id="ref-idm45637749367624"></a>

<!-- English original
<a id="ref-what_can_you_doquestion_mark"></a>
-->

<a id="ref-what_can_you_doquestion_mark"></a>

<!-- English original
## What Can You Do?
-->

## 你能做什么？

<!-- English original
<a id="ref-idm45637749364792"></a>“Incident” is a neutral-sounding word that suggests detachment and a dispassionate analytical stance. But a real “incident” is often accompanied by strong emotion and its aftermath can be devastating for individuals, organizations, or whole firms. As companies become more dependent on technology for their success, disruptions of that technology pose ever-greater threats. Meeting this challenge requires the capacity to not just survive incidents but to exploit them as resources. Doing this requires some practice, some resources, some management buy-in, and some courage, but it is well within the reach of most organizations.
-->

<a id="ref-idm45637749364792"></a>“事件”是一个中性的词，暗示着超然和冷静的分析立场。但真正的“事件”往往伴随着强烈的情感，它的后果可能对个人、组织或整个公司造成毁灭性的影响。随着公司的成功越来越依赖技术，对该技术的破坏构成了越来越大的威胁。应对这一挑战需要不仅能够在事件中幸存下来，还需要将其作为资源利用。这样做需要一些实践、一些资源、一些管理层的支持和一些勇气，但它已经在大多数组织的范围内。

<!-- English original
To start, here are four suggested activities that, experience shows, are likely to provide the early successes that will encourage further work:
-->

首先，经验表明，这里有四项建议的活动可能会提供鼓励进一步工作的早期成功：

<!-- English original
**Build your own internal resources to do incident analysis**
-->

**建立自己的内部资源进行事件分析**

<!-- English original
Expand on the current SRE practice around postmortems to develop this deeper practice of inquiry about cognitive performance. Recognize those who do this work as resources and encourage them to engage with others outside the organization.
-->

扩展事后复盘周围当前的 SRE 实践，以开发这种更深入的认知性能探究实践。将从事这项工作的人视为资源，并鼓励他们与组织外的其他人互动。

<!-- English original
**Select a few incidents for closer and deeper analysis**
-->

**选择一些事件进行更深入和更深入的分析**

<!-- English original
Even a few incidents examined closely can provide great value. Close examination and deep analysis is often easier with medium-value incidents; high-value incidents evoke managerial and regulatory attention that can make exploratory study difficult or even hazardous. <em>Start small</em>. Demonstrate what a more thorough analysis looks like and what insights you can generate by it. Cases that contain elements of surprise, uncertainty, or ambiguity are likely to be particularly rewarding. Try to avoid “filing off the rough edges” in order to build a single, coherent account. Instead, emphasize and capture individual perspectives of responders and participants. Look for a forum for discussion with others in the organization and ask the responders to participate in any discussion.
-->

即使是仔细检查的一些事件也可以提供巨大的价值。对于中值事件，仔细检查和深入分析通常更容易；高价值事件引起管理和监管的关注，使探索性研究变得困难甚至危险。<em>从小处着手</em>。演示更彻底的分析是什么样的，以及您可以通过它产生哪些见解。包含惊喜、不确定性或模棱两可的因素的情况可能特别有益。为了建立一个单一的、连贯的帐户，尽量避免“归档粗糙的边缘”。相反，强调和捕捉响应者和参与者的个人观点。寻找与组织中其他人讨论的论坛，并要求响应者参与任何讨论。

<!-- English original
**Build or adjust tooling to capture data streams from incidents**
-->

**构建或调整工具以捕获事件中的数据流**

<!-- English original
Many data streams are already available to aid post-incident reconstruction of the intra-incident period. Few of these are well configured for post-incident work. Even a small amount of effort directed toward expanding, collating, and capturing these data streams is likely to be useful. Chat transcripts, video calls, database query logs, and other sources can all be useful if the effort needed to wrangle them into a coherent account is not too large. A bigger challenge is to record actions people took that were <em>not</em> explicit during the event, especially those that turned out to be unhelpful. It can be especially valuable to identify and characterize the (ultimately) useless “trips down the rabbit hole.”
-->

许多数据流已经可用来帮助事件内事件后重建。其中很少有针对事件后工作的良好配置。即使是针对扩展、整理和捕获这些数据流的少量努力也可能是有用的。如果将聊天记录、视频通话、数据库查询日志和其他来源争取到一个连贯的帐户所需的努力都不是太大，它们都可能很有用。一个更大的挑战是记录人们在活动期间采取的 <em>not</em> 所采取的行动，尤其是那些被证明无益的行动。识别和表征（最终）无用的“兔子洞”可能特别有价值。

<!-- English original
**Make company-wide postmortem sessions regular events**
-->

**使全公司范围内的事后复盘会议定期活动**

<!-- English original
Incidents are <em>unplanned investments</em>; gaining the full value of these investments should be a business priority. Presentation and discussion of incidents is one way of building a shared mental model of the system and the organization that runs it. Opening post-incident debriefings also emphasizes the organization’s primary commitment to learning.
-->

事件是 <em>计划外投资</em>；获得这些投资的全部价值应该是业务的优先事项。事件的演示和讨论是构建系统和运行它的组织的共享心理模型的一种方式。开场事后汇报还强调了该组织对学习的主要承诺。

<!-- English original
<a id="ref-conclusion-id00010"></a>
-->

<a id="ref-conclusion-id00010"></a>

<!-- English original
## Conclusion
-->

## 小结

<!-- English original
We’re excited about the possibility of understanding SRE cognitive work. Making cognitive work explicit for this group exposes a great deal of the system, both above and below the line. The continuing stream of incidents reminds us that calibration is important and difficult. The attention and effort being lavished on technical and organizational tools to support SREs during and after incidents is testimony to the aspirations of many who understand this.
-->

我们对理解 SRE 认知工作的可能性感到兴奋。为这个群体明确的认知工作暴露了大量的系统，无论是线上还是下方。持续的事件流提醒我们校准是重要和困难的。在事件期间和之后，对支持 SRE 的技术和组织工具的关注和努力证明了许多理解这一点的人的愿望。

<!-- English original
We have confidence that the methods and approaches used in other high-consequence and high-tempo domains are applicable in the SRE world. Applying those methods takes time and skill and is not for the faint-hearted! Even so, there appears to be a growing cadre of practitioners and researchers adopting the mantle of cognitive systems engineer, many of them with direct experience in our industry. This bodes well for our collective future.<a id="ref-idm45637749368456"></a><a id="ref-idm45637749378120"></a><a id="ref-idm45637749376808"></a><a id="ref-idm45637749355144"></a><a id="ref-idm45637749353688"></a>
-->

我们有信心，在其他高后果和高节奏领域中使用的方法和方法适用于 SRE 世界。应用这些方法需要时间和技巧，而不适合胆小的人！即便如此，似乎越来越多的从业者和研究人员采用认知系统工程师的外衣，其中许多人在我们的行业中拥有直接的经验。这对我们的集体未来来说是个好兆头。<a id="ref-idm45637749368456"></a><a id="ref-idm45637749378120"></a><a id="ref-idm45637749376808"></a><a id="ref-idm45637749355144"></a><a id="ref-idm45637749353688"></a>

<!-- English original
<a id="ref-references"></a>
-->

<a id="ref-references"></a>

<!-- English original
## References
-->

## 参考资料

<!-- English original
1. Allspaw, J. (2012). <em>Blameless PostMortems and a Just Culture</em>. (Etsy Code as Craft blog.) [<em>https://codeascraft.com/2012/05/22/blameless-postmortems/</em>](https://codeascraft.com/2012/05/22/blameless-postmortems/), accessed June 18, 2018.
2. Bainbridge, L. (1983). Ironies of Automation. <em>Automatica</em> 19(6): 775–779.
3. Billings, C. E. (1996). <em>Aviation Automation: The Search for a Human-Centered Approach</em>. Boca Raton, FL: CRC Press.
4. Cook, R. I. (2010). How Complex Systems Fail. In Allspaw, J., ed. <em>Web Operations: Keeping the Data On Time.</em> Sebatopol, CA: O’Reilly, 108–116.
5. Cook, R. I. (2017). Medication Reconciliation is a Window into “Ordinary” Work. In Smith, P. J. and Hoffman, R. R., eds., <em>Cognitive Systems Engineering: The Future for a Changing World.</em> Boca Raton, FL: CRC Press, 53–78.
6. Cook, R. I. (2017). <em>Where Complex Systems Fail</em>. (SNAFUcatchers blog.) [<em>https://www.snafucatchers.com/single-post/2017/11/14/void-Incidents-as-Untyped-Pointers</em>](https://www.snafucatchers.com/single-post/2017/11/14/void-Incidents-as-Untyped-Pointers), accessed July 2, 2018.
7. Cook, R. I. (2018). <em>Medication Reconciliation Is a Window into “Ordinary” Work</em>. In Smith, P. J. and Hoffman, R. R., eds. <em>Cognitive Systems Engineering: The Future for a Changing World</em>. Boca Raton, FL: CRC Press, 53–75.
8. Cook, R. I., Woods, D. D., and MacDonald, J. S. (1991). <em>Human Performance in Anesthesia: A Corpus of Cases</em> (Tech. Report CSEL91.003). Columbus, OH: Ohio State University, Cognitive Systems Engineering Laboratory. [<em>https://www.dropbox.com/s/arojonf2q6bcne9/Cook.1991.CorpusOfCases.pdf</em>](https://www.dropbox.com/s/arojonf2q6bcne9/Cook.1991.CorpusOfCases.pdf), accessed May 1, 2018.
9. Cook, R. I., Woods, D. D., McColligan, E., and Howie, M. B. (1991). Cognitive Consequences of Clumsy Automation on High Workload, High Consequence Human Performance. NASA, Lyndon B. Johnson Space Center, <em>Proceedings of the Fourth Annual Workshop on Space Operations Applications and Research</em> (SOAR 90), 543–546, accession number N91-20702. [<em>https://ntrs.nasa.gov/search.jsp?R=19910011398</em>](https://ntrs.nasa.gov/search.jsp?R=19910011398).
10. Cook, R. I. and Woods, D. D. (1996). Implications of Automation Surprises in Aviation for the Future of Total Intravenous Anesthesia (TIVA). <em>Journal of Clinical Anesthesia</em> 8: S29–S37.
11. Deming, W. E. (1982). <em>Out of the Crisis</em>. Cambridge, MA: MIT Press.
12. Gentner, D. and Stevens, A. (1983). <em>Mental Models</em>. Mahwah, NJ: Lawrence Erlbaum Associates.
13. Hirschhorn, L. (1998). <em>Reworking Authority: Leading and Following in the Post-modern Organization</em> (Vol. 12). Cambridge, MA: MIT Press.
14. Hollnagel, E. and Woods, D. D. (2006). <em>Joint Cognitive Systems: Foundations of Cognitive Systems Engineering</em>. Boca Raton, FL: CRC Press. \[ISBN 9780849339332\]
15. Hutchins, E. (1995). <em>Cognition in the Wild</em>. Cambridge, MA: MIT Press.
16. Klein, G., Woods, D. D., Bradshaw, J. M., Hoffman, R. R., and Feltovich, P. J. (2004). Ten Challenges for Making Automation a “Team Player” in Joint Human-Agent Activity. <em>IEEE Intelligent Systems</em> 19(6): 91–95. \[DOI: 10.1109/MIS.2004.74\]
17. Lave, J. and Wenger, E. (1991) <em>Situated Learning: Legitimate Peripheral Participation</em>. Cambridge, UK: University of Cambridge Press.
18. Nemeth, C. P., Cook, R. I., and Woods, D. D. (2004). The Messy Details: Insights from the Study of Technical Work in Healthcare. <em>IEEE Transactions on Systems Man and Cybernetics, Part A: Systems and Humans</em>, <em>34</em>(6), 689–692.
19. Nemeth, C., Nunnally, M., O’Connor, M., Klock, P. A., and Cook, R. (2005). Making Information Technology a Team Player in Safety: The Case of Infusion Devices. In: Henriksen, K., Battles, J. B., Marks, E. S., et al., eds. <em>Advances in Patient Safety: From Research to Implementation (Volume 1: Research Findings)</em>. Rockville, MD: Agency for Healthcare Research and Quality (US). [<em>https://www.ncbi.nlm.nih.gov/books/NBK20467/</em>](https://www.ncbi.nlm.nih.gov/books/NBK20467/).
20. Roth, E. M, DePass, E. P., Scott, R., Truxler, R., Smith, S. F., and Wampler, J. L. (2017). Designing Collaborative Planning Systems: Putting Joint Cognitive Systems Principles into Practice. In Smith, P.J. and Hoffman, R.R., eds., <em>Cognitive Systems Engineering: The Future for a Changing World.</em> Boca Raton, FL: CRC Press: 247–268.
21. Woods, D. D. and Cook, R. I. (1991). Nosocomial Automation: Technology-induced Complexity and Human Performance. <em>Proceedings of the 1991 IEEE International Conference on Systems, Man and Cybernetics,</em> Charlottesville, VA, 13–16 October 1991, Vol 2., 1279–82. [<em>https://ieeexplore.ieee.org/document/169863/</em>](https://ieeexplore.ieee.org/document/169863/).
22. Woods, D. D. (1997). Human-Centered Software Agents: Lessons from Clumsy Automation. In Flanagan, J., Huang, T., Jones, P., and Kasif, S., eds., <em>Human Centered Systems: Information, Interactivity, and Intelligence</em>. Washington, DC: National Science Foundation, 288–293.
23. Woods, D. D. (2006). Essential Characteristics of Resilience. In <em>Resilience Engineering: Concepts and Precepts</em>. Aldershot, UK: Ashgate Publishing, 21–34.
24. Woods, D. D., Dekker, S., Cook, R. I., and Johannsen, L. (2010). <em>Behind Human Error</em>. Boca Raton, FL: CRC Press.
25. Woods, D. D. (2017). <em>STELLA: Report from the SNAFUcatchers Workshop on Coping With Complexity</em>. Columbus, OH: The Ohio State University. [<em>https://snafucatchers.github.io/</em>](https://snafucatchers.github.io/).
-->

1. Allspaw, J. (2012)。<em>无责备的事后复盘和公正的文化</em>。（Etsy 代码作为工艺博客。）[<em>https://codeascraft.com/2012/05/22/blameless-postmortems/</em>](https://codeascraft.com/2012/05/22/blameless-postmortems/)，2018 年 6 月 18 日访问。
2. Bainbridge，L. (1983)。自动化的讽刺。<em>自动</em> 19（6）：775–779。
3. Billings, C. E. (1996)。<em>航空自动化：寻找以人为本的方法</em>。佛罗里达州博卡拉顿：CRC 出版社。
4. Cook, R. I. (2010)。复杂的系统如何失败。在 Allspaw, J. 中，编辑。<em>网络操作：保持数据按时。</em> 加利福尼亚州塞巴托波尔：奥莱利，108-116。
5. Cook, R. I.（2017 年）。药物和解是通往“普通”工作的窗口。在 Smith, P. J. 和 Hoffman, R. R. 编辑，<em>认知系统工程：不断变化的世界的未来。</em> 佛罗里达州博卡拉顿：CRC 出版社，53-78。
6. Cook, R. I.（2017 年）。<em>复杂系统失败的地方</em>。（Snafucatchers 博客。）[<em>https://www.snafucatchers.com/single-post/2017/11/14/void-Incidents-as-Untyped-Pointers</em>](https://www.snafucatchers.com/single-post/2017/11/14/void-Incidents-as-Untyped-Pointers)，2018 年 7 月 2 日访问。
7. Cook, R. I.（2018 年）。<em>药物和解是通往“普通”工作的窗口</em>。在 Smith, P. J. 和 Hoffman, R. R. 中，编辑。<em>认知系统工程：不断变化的世界的未来</em>。佛罗里达州博卡拉顿：CRC 出版社，53-75。
8. Cook, R. I.，Woods, D. D. 和McDonald, J. S.（1991 年）。<em>麻醉中的人类表现：病例语料库</em>（技术报告 CSEL91.003）。俄亥俄州哥伦布市：俄亥俄州立大学认知系统工程实验室。[<em>https://www.dropbox.com/s/arojonf2q6bcne9/Cook.1991.CorpusOfCases.pdf</em>](https://www.dropbox.com/s/arojonf2q6bcne9/Cook.1991.CorpusOfCases.pdf)，2018 年 5 月 1 日访问。
9. Cook, R. I., Woods, D. D., McColligan, E. 和 Howie, M. B. (1991)。笨拙的自动化对高工作量、高后果的人类绩效的认知影响。NASA, Lyndon B. Johnson 航天中心，<em>第四届空间作战应用与研究研讨会论文集</em> (SoAR 90), 543–546, 登录号 N91-20702。[<em>https://ntrs.nasa.gov/search.jsp?R=19910011398</em>](https://ntrs.nasa.gov/search.jsp?R=19910011398)。
10. Cook, R. I. 和Woods, D. D. (1996)。航空业对全静脉全身麻醉 (TIVA) 的未来产生的惊喜的影响。<em>临床麻醉杂志</em> 8：S29–S37。
11. Deming, W. E. (1982)。<em>走出危机</em>。马萨诸塞州剑桥：麻省理工学院出版社。
12. Gentner, D. 和 Stevens, A. (1983)。<em>心理模型</em>。新泽西州 Mahwah：Lawrence Erlbaum Associates。
13. Hirschhorn, L. (1998)。<em>返工权威：在后现代组织中的领导和跟随</em>（第 12 卷）。马萨诸塞州剑桥：麻省理工学院出版社。
14. Hollnagel, E. 和 Woods, D. D. (2006)。<em>联合认知系统：认知系统工程的基础</em>。佛罗里达州博卡拉顿：CRC 出版社。\[ISBN 9780849339332\]
15. Hutchins, E. (1995)。<em>野生认知</em>。马萨诸塞州剑桥：麻省理工学院出版社。
16. Klein, G.、Woods, D. D.、Bradshaw, J. M.、Hoffman, R. R. 和 Feltovich, P. J. (2004)。使自动化成为“团队合作者”的十个挑战，是联合人类代理活动。<em>IEEE 智能系统</em> 19(6): 91–95。\[doi：10.1109/mis.2004.74\]
17. Lave, J. 和 Wenger, E. (1991) <em>情境学习：合法的外围参与</em>。英国剑桥：剑桥大学出版社。
18. Nemeth, C. P.、Cook, R. I. 和 Woods, D. D. (2004)。凌乱的细节：来自医疗保健技术工作研究的见解。<em>IEEE 交易系统人与控制论，A 部分：系统和人类</em>、<em>34</em>(6)、689–692。
19. Nemeth, C., Nunnally, M., O'Connor, M., Klock, P. A. 和 Cook, R. (2005)。使信息技术成为安全的团队合作者：以输液设备为例。在：Henriksen, K., Battles, J. B., Marks, E. S., et al., eds。<em>患者安全的发展：从研究到实施（第 1 卷：研究结果）</em>。马里兰州罗克维尔：医疗保健研究和质量机构（美国）。[<em>https://www.ncbi.nlm.nih.gov/books/NBK20467/</em>](https://www.ncbi.nlm.nih.gov/books/NBK20467/)。
20. Roth, E. M, Depass, E. P., Scott, R., Truxler, R., Smith, S. F. 和 Wampler, J. L. (2017)。设计协作规划系统：将联合认知系统原则付诸实践。在 Smith, P.J. 和 Hoffman, R.R. 编辑，<em>认知系统工程：不断变化的世界的未来。</em> 佛罗里达州博卡拉顿：CRC 出版社：247–268。
21. Woods, D. D. 和Cook, R. I. (1991)。医院自动化：技术引起的复杂性和人性化性能。<em>1991 年 IEEE 系统、人力和控制论国际会议论文集，</em> 弗吉尼亚州夏洛茨维尔，1991 年 10 月 13 日至 16 日，第 2 卷，1279–82。[<em>https://ieeexplore.ieee.org/document/169863/</em>](https://ieeexplore.ieee.org/document/169863/)。
22. Woods, D. D. (1997)。以人为本的软件代理：笨拙自动化的教训。在 Flanagan, J.、Huang, T.、Jones, P. 和 Kasif, S. 编辑，<em>以人类为中心的系统：信息、交互性和智能</em>。华盛顿特区：国家科学基金会，288-293。
23. Woods, D. D. (2006)。复原力的基本特征。在<em>弹性工程：概念和戒律中</em>。英国奥尔德肖特：阿什盖特出版社，21-34。
24. Woods, D. D.、Dekker, S.、Cook, R. I. 和 Johannsen, L. (2010)。<em>人为错误的背后</em>。佛罗里达州博卡拉顿：CRC 出版社。
25. Woods, D. D. (2017)。<em>Stella：来自 SNAFUCATCHERS 研讨会关于应对复杂性的报告</em>。俄亥俄州哥伦布市：俄亥俄州立大学。[<em>https://snafucatchers.github.io/</em>](https://snafucatchers.github.io/)。

<!-- English original
<a id="ref-idm45637749351464"></a>
-->

<a id="ref-idm45637749351464"></a>

<!-- English original
## Contributor Bio
-->

## 贡献者经历

<!-- English original
John Allspaw heads Adaptive Capacity Labs and is the former CTO of Etsy. He is the coauthor, with Jessie Robbins, of <em>Web Operations</em> (O’Reilly, 2010) and <em>The Art of Capacity Planning</em> (O’Reilly, 2017).
-->

John Allspaw 负责 Adaptive Capacity Labs，并且是 Etsy 的前任首席技术官。他是 <em>Web Operations</em> (O'Reilly, 2010) 和 <em>能力规划的艺术</em> (O'Reilly, 2017）。

<!-- English original
Richard Cook is a principal at Adaptive Capacity Labs and a research scientist at Ohio State University. His most often cited paper is “How Complex Systems Fail”.
-->

Richard Cook 是 Adaptive Capacity Labs 的负责人和俄亥俄州立大学的研究科学家。他最常被引用的论文是“复杂的系统如何失败”。

<!-- English original
## Notes
-->

## 注释

<!-- English original
<a id="ref-ch28fn1"></a><sup>[1](#ref-ch28fn1-marker)</sup> <em>A note about terms</em>: Use of terms like <em>anomaly</em>, <em>event</em>, <em>incident</em>, and <em>accident</em> tend to evoke strident debates about their exact meanings. They are used inconsistently in tech and elsewhere. Frustration with their variable interpretation has led some to try to give them crisp definitions. Despite these efforts, <em>none of these terms have fixed meanings</em>. The situation is made even more difficult when word choice has significant consequences. For example, some tech firms have formal processes for handling an <em>incident</em> that do not apply to an <em>event</em> or an <em>anomaly</em>. (We have witnessed extensive discussions during event response about whether that event meets the organization’s threshold criteria for an <em>incident</em>! Declaring an <em>incident</em> would bring additional resources to bear, generate auditable documentary trails, and involve substantial future work.) The situation cannot be resolved by fiat. Instead, we need to pay attention to how these terms are used in context and especially to the consequences of the choice of term. In this chapter, we use the term <em>incident</em> as a pointer to a set of activities, bounded in time, that are related to an undesirable system behavior.
-->

<a id="ref-ch28fn1"></a><sup>[1](#ref-ch28fn1-marker)</sup> <em>关于条款</em>的注释：使用<em>异常</em>、<em>事件</em>、<em>事件</em>和<em>事故</em>）之类的术语倾向于使用引发关于它们确切含义的尖锐辩论。它们在技术和其他地方的使用不一致。对他们可变的解释的挫败感导致一些人试图给他们清晰的定义。尽管有这些努力，<em>这些术语都没有固定的含义</em>。当单词选择产生重大后果时，情况变得更加困难。例如，一些科技公司有处理 <em>事件</em> 的正式流程，该流程不适用于 <em>事件</em> 或 <em>异常</em>。（我们见证了活动响应期间的广泛讨论，即该事件是否符合组织的<em>事件</em>的阈值标准！声明<em>事件</em>将带来额外的资源来承担，生成可审计的文件记录，并涉及大量未来的工作。）这种情况无法通过法定解决。相反，我们需要注意这些术语在上下文中的使用方式，尤其是术语选择的后果。在本章中，我们使用术语 <em>incident</em> 作为指向一组与不希望的系统行为相关的活动的指针。

<!-- English original
<a id="ref-ch28fn2"></a><sup>[2](#ref-ch28fn2-marker)</sup> Originally, the term <a id="ref-idm45637749578168"></a><em>backpressure</em> referred to network traffic faults derived from switch failures. These manifested as growing message queues being accumulated in upstream components. We now use the term more broadly to refer to any disruption of interprocess communication that results in queue growth in the upstream process. Because displays of queue size are ubiquitous, increasing queue size is a conventional signal that a downstream process is failing.
-->

<a id="ref-ch28fn2"></a><sup>[2](#ref-ch28fn2-marker)</sup> 最初，术语 <a id="ref-idm45637749578168"></a><em>backpressure</em> 指的是来自交换机故障的网络流量故障。这些表现为在上游组件中积累的不断增长的消息队列。我们现在更广泛地使用该术语来指代导致上游过程中队列增长的进程间通信的任何中断。因为队列大小的显示无处不在，所以增加队列大小是下游进程失败的常规信号。

<!-- English original
<a id="ref-ch28fn3"></a><sup>[3](#ref-ch28fn3-marker)</sup> The suit joke illustrates this well. A man goes to buy a suit. Trying it on, he notices that the arms are too long. “No problem,” says the salesman, “just bend them at the elbow and hold them out in front of you.” He does but then notices that the jacket is long in back. “Just bend over a bit,” the salesman says. He does but now notices that the right pant leg is too short while the left one is too long. “Just rotate your hips a little,” the salesman says. “There, now you look perfect.” So, the man buys the suit and walks down the street past two old ladies sitting on a bench. “Oh,” says one, “look at that poor man, isn’t it sad that he is so twisted up like that.” “Yes, it is sad” replies the other, “but doesn’t his suit fit well!”
-->

<a id="ref-ch28fn3"></a><sup>[3](#ref-ch28fn3-marker)</sup> 西装笑话很好地说明了这一点。一个男人去买西装。试穿它，他注意到手臂太长了。“没问题，”推销员说，“只要把它们弯曲到肘部，然后把它们放在你面前。” 他做到了，但随后注意到夹克在后面很长。“只是弯腰，”推销员说。他确实这样做了，但现在注意到右裤腿太短，而左侧的裤腿太长。“只需稍微旋转你的臀部，”推销员说。“那里，现在你看起来很完美。” 于是，这名男子买了西装，走在街上，经过两位坐在长凳上的老太太。“哦，”一个人说，“看看那个可怜的人，他就这么扭曲了，这不是很伤心吗？” “是的，很伤心”对方回答，“但他的西装不合身吗！”
