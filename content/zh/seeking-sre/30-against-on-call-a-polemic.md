{
  "title": "第 30 章　反对值班：一篇论辩",
  "heading": "第 30 章　反对值班：一篇论辩",
  "weight": 39,
  "translationKey": "seeking-sre/30-against-on-call-a-polemic",
  "source": "https://learning.oreilly.com/library/view/seeking-sre/9781491978856/ch30.html",
  "previous": "29-beyond-burnout",
  "following": "31-elegy-for-complex-systems"
}

> **机器翻译**：本页为机器翻译初稿，部分内容已校订。

<!-- English original
# Chapter 30. Against On-Call: A Polemic
-->

<!-- English original
<a id="ref-against_on_call_a_polemic"></a>
-->

<a id="ref-against_on_call_a_polemic"></a>

<!-- English original
<em>Niall Richard Murphy, Microsoft</em>
-->

<em>Niall Richard Murphy，微软</em>

<!-- English original
<a id="ref-ch30.html0"></a><a id="ref-ch30.html1"></a>On-call, as we know it, must end. It is damaging to the people who do it,<sup><a id="ref-ch30fn1-marker"></a>[1](#ref-ch30fn1)</sup> and inefficient as a means of keeping systems running. It is especially galling to see it continuing today given the real potential we have at this historical moment to eliminate it. The time for a reevaluation of what we do when we are on call and, more important, <em>why</em> we do it, is long overdue.
-->

<a id="ref-ch30.html0"></a><a id="ref-ch30.html1"></a>我们熟悉的这种值班方式必须结束。它伤害值班人员，<sup><a id="ref-ch30fn1-marker"></a>[1](#ref-ch30fn1)</sup>维持系统运行的效率也不高。今天我们已经有机会摆脱这种方式，它却仍在延续，尤其令人难以接受。我们早该重新审视值班时做的事，更该重新审视<em>为什么</em>要做这些事。

<!-- English original
How long overdue? I can find evidence of on-call-style activities more than 75 years ago,<sup><a id="ref-ch30fn2-marker"></a>[2](#ref-ch30fn2)</sup> and in truth there have been people tending computers in emergencies for as long as there have been both computers and emergencies. Yet, though there have been huge improvements in computing systems generally since then,<sup><a id="ref-ch30fn3-marker"></a>[3](#ref-ch30fn3)</sup> the practice of out-of-hours, often interrupt-driven support—more generally called on-call—has continued essentially unaltered from the beginning of computing right through to today. Ultimately, however, whether the continuity is literally from the dawn of computing or whether it is merely from the last few decades, we still have fundamental questions to ask about on-call, the most important of which is <em>why</em>? Why are we still doing this? Furthermore, is it good that we are? Finally, is there a genuine alternative to doing this work in this way? Our profession derives a great deal of its sense of mission, urgency, and, frankly, individual self-worth, from incident response and resolving production problems. It is rare to hear us ask if we <em>should</em>, and I think the evidence clearly shows us that we should not and that a genuine alternative is possible.
-->

多久逾期？75 多年前，我可以找到值班式活动的证据，<sup><a id="ref-ch30fn2-marker"></a>[2](#ref-ch30fn2)</sup> 事实上，只要同时出现计算机和紧急情况，人们就在紧急情况下照料计算机。然而，尽管从那时起，计算系统总体上有了巨大的改进，<sup><a id="ref-ch30fn3-marker"></a>[3](#ref-ch30fn3)</sup> 非工作时间的实践，通常被称为中断驱动的支持——更普遍地称为值班——从开始计算到今天基本上没有改变。然而，最终，连续性是从计算的初期开始的，还是仅仅是从过去的几十年来，我们仍然有关于值班的基本问题要问，其中最重要的是 <em>为什么</em>？为什么我们还在这样做？此外，我们是好的吗？最后，以这种方式完成这项工作是否有真正的替代方案？我们的职业从事件响应和解决生产问题中获得了很大的使命感、紧迫性，坦率地说，个人的自我价值。很少听到我们问我们是否应该<em>应该</em>，我认为证据清楚地表明我们不应该，真正的替代方案是可能的。

<!-- English original
But first, let us look at the rationale for doing on-call in the first place.
-->

但首先，让我们首先看看值班的理由。

<!-- English original
<a id="ref-rationale_for_on_call"></a>
-->

<a id="ref-rationale_for_on_call"></a>

<!-- English original
## The Rationale for On-Call
-->

## 安排值班的理由

<!-- English original
<a id="ref-ch30.html2"></a>Many SREs have an intuitive idea of why on-call is necessary: to wit, getting a system working again, and we shall come back to that shortly. However, for a fuller understanding, it is useful to look at the role of on-call in other professions, to focus our idea of what is unique to our case. Let us look at examples from medicine.
-->

<a id="ref-ch30.html2"></a>许多 SRE 直观地了解为什么值班是必要的：说服力，让系统再次工作，我们很快就会回到这一点。然而，为了更全面的理解，看看值班在其他职业中的作用是有用的，集中我们对我们案例独有的想法的关注。让我们看看医学的例子。

<!-- English original
<a id="ref-firstcomma_do_no_harm"></a>
-->

<a id="ref-firstcomma_do_no_harm"></a>

<!-- English original
### First, Do No Harm
-->

### 第一，不要伤害

<!-- English original
<a id="ref-idm45637749023032"></a><a id="ref-idm45637749017800"></a>In a medical context, the person on-call is the person on duty, ready to respond.<sup><a id="ref-ch30fn4-marker"></a>[4](#ref-ch30fn4)</sup> In emergency medicine, the function of the on-call doctor is in some sense to be a portable decision-maker, with appropriate expertise where possible, and the ability to summon it otherwise. The first function is to perform <em>triage</em>, in which the doctor figures out from the signals available whether or not the patient should be in A&amp;E<sup><a id="ref-ch30fn5-marker"></a>[5](#ref-ch30fn5)</sup> in the first place and otherwise attempts to make the patient better. Not necessarily cure them; that is not the domain of emergency medicine. The goal of emergency medicine is to stabilize the situation so the patient can be moved to ward medicine, to manage a cure, the treatment of slow decline, or otherwise non-life-threatening, non-immediate situations.
-->

<a id="ref-idm45637749023032"></a><a id="ref-idm45637749017800"></a>在医疗环境中，值班是值班人员，随时准备做出回应。<sup><a id="ref-ch30fn4-marker"></a>[4](#ref-ch30fn4)</sup> 在急诊医学中，值班医生的功能在某种意义上是一个便携式决策者，在可能的情况下具有适当的专业知识，并且有能力召唤它。第一个功能是执行<em>分类</em>，其中医生从可用的信号中找出患者是否应该首先处于 A&amp;E<sup><a id="ref-ch30fn5-marker"></a>[5](#ref-ch30fn5)</sup>中，或者试图使患者变得更好。不一定能治愈它们；这不是急诊医学的领域。急诊医学的目标是稳定病情，以便患者可以被转移到病房医学，以管理治疗，缓慢下降的治疗，或以其他方式不危及生命的、非直接的情况。

<!-- English original
<a id="ref-parallels_with_sre"></a>
-->

<a id="ref-parallels_with_sre"></a>

<!-- English original
### Parallels with SRE
-->

### 与 SRE 的共同点

<!-- English original
<a id="ref-idm45637749010248"></a>Emergency medicine is strongly interrupt-driven work, and the broad context of bringing people with expertise to fix a problem is exactly the same as with the SRE on-call context. Those are the strongest point of correspondence. Another parallel is the act of triage, which is also performed in the SRE context, although usually by software deciding that some metric has reached an unacceptable threshold and paging rather than manual action.<sup><a id="ref-ch30fn6-marker"></a>[6](#ref-ch30fn6)</sup> A similar act is also performed when an SRE on-call operator decides some alert is not actually important enough to bother with. (Broadly, you could look at the overall emergency medicine challenge as how we can deliver relatively well-understood treatment plans in an efficient way while wrestling with many other simultaneous demands.)
-->

<a id="ref-idm45637749010248"></a>急诊医学是强烈中断驱动的工作，让有专业知识的人解决问题的广泛背景与 SRE 值班环境完全相同。这些是最强的通信点。另一个相似之处是分类行为，它也是在 SRE 上下文中执行的，尽管通常通过软件确定某些指标已达到不可接受的阈值和寻呼而不是手动操作。<sup><a id="ref-ch30fn6-marker"></a>[6](#ref-ch30fn6)</sup> 当 SRE 值班操作员决定某些告警实际上并不重要到足以打扰时，也会执行类似的操作。（广义地说，您可以将整个急诊医学挑战视为我们如何以有效的方式提供相对良好的治疗计划，同时应对许多其他同时需求。）

<!-- English original
Preparations for an on-call shift are similar, too. A demanding—potentially longer than 24-hour—work shift<sup><a id="ref-ch30fn7-marker"></a>[7](#ref-ch30fn7)</sup> requires physiological preparation, and in on-call preparation documents I have also seen the equivalent of an SRE playbook, which is to say, a list of specific, somewhat tactical suggestions, for how to respond to different kinds of known failure in human biological systems.
-->

呼叫班次的准备工作也很相似。一个要求很高的（可能超过 24 小时）的工作轮班<sup><a id="ref-ch30fn7-marker"></a>[7](#ref-ch30fn7)</sup>需要生理准备，在值班准备文件中，我还看到了 SRE 的剧本，也就是说，关于如何应对人类生物系统中不同类型的已知故障的具体、有点战术建议的列表。

<!-- English original
> In the case of <em>On Call Principles and Protocols</em>, sixth edition (Elsevier), for example, the bulk of the chapters are about specific “subsystem” failures (e.g., abdominal pain, chest pain, seizures), with a seemingly strong [Pareto Principle](https://en.wikipedia.org/wiki/Pareto_principle)–style assumption that 80% of cases arise from 20% of the total causes.<sup><a id="ref-ch30fn8-marker"></a>[8](#ref-ch30fn8)</sup>
-->

> 在<em>值班原则和协议</em>，第六版（Elsevier）的情况下，大部分章节都是关于特定的“子系统”故障（例如，腹痛、胸痛、癫痫发作），看似强大的 [帕累托原则](https://en.wikipedia.org/wiki/Pareto_principle)——风格假设 80% 的案例来自总原因的 20%。<sup><a id="ref-ch30fn8-marker"></a>[8](#ref-ch30fn8)</sup>

<!-- English original
Finally, when a system is restored to an everyday working state, but serious cleanup work is necessary, that can be left to a normal daytime activity—or ward work, in other words.
-->

最后，当一个系统恢复到日常工作状态时，但需要认真的清理工作，这可以留给正常的白天活动——或者换句话说。

<!-- English original
<a id="ref-differences_with_sre"></a>
-->

<a id="ref-differences_with_sre"></a>

<!-- English original
### Differences with SRE
-->

### 与 SRE 的不同之处

<!-- English original
<a id="ref-idm45637748994072"></a>Strong though the parallels are, working with software is fundamentally different. In some ways, the frightening thing about SRE on-call is that because so many of the systems we look at are changing so quickly, the act of being on call for a particular system in January is not hugely relevant when it comes to being on call for it in June. This is not the case in A&amp;E, where people’s bodies and the life-threatening traumas that befall them tend to have quite well-understood manifestations and diagnoses, wide genetic variety and environmental factors notwithstanding. Although that rate of change can fluctuate given particular team or industry circumstances, it is almost never zero, and if it is, the software environment itself is almost always changing, too. (An SRE approach enables fast change, so this is to be expected.)
-->

<a id="ref-idm45637748994072"></a>尽管相似之处很强大，但使用软件是根本不同的。在某些方面，关于 SRE 值班的可怕之处在于，因为我们看到的许多系统变化如此之快，因此在 1 月份对特定系统进行呼叫的行为与在 6 月值班并没有太大的关系。A&amp;e 并非如此，尽管人们的身体和面临的危及生命的创伤往往具有相当了解的表现和诊断，尽管有广泛的遗传多样性和环境因素。尽管在特定的团队或行业情况下，这种变化率可能会波动，但它几乎永远不会为零，如果是，软件环境本身也几乎总是在变化。（SRE 方法可以实现快速更改，因此这是意料之中的。）

<!-- English original
A useful analogy would be that SRE on-call is like dealing with entirely new kinds of human beings every A&amp;E shift, in which the patient presents with an additional unexplained internal organ for which someone is still writing the documentation. If medicine had this to cope with, the treatment plan would have to be derived from first principles every time. That unbounded quality—that the causes and extent of the emergency might involve arbitrarily novel situations every time<sup><a id="ref-ch30fn9-marker"></a>[9](#ref-ch30fn9)</sup>—seems to be unique to software.
-->

一个有用的类比是 SRE 值班就像在每次 A&amp;e 转变中与全新的人类打交道，在这种情况下，患者会出现一个额外的无法解释的内部器官，有人仍在为其编写文档。如果药物有这一点，那么治疗计划每次都必须源自第一原则。这种无限的品质——紧急情况的原因和程度可能每次都涉及任意的新情况<sup><a id="ref-ch30fn9-marker"></a>[9](#ref-ch30fn9)</sup>——似乎是软件独有的。

<!-- English original
Of course, despite this, most adjacent shifts, and the problems encountered therein, are quite similar. But the worst-case scenario—that almost everything could have changed since your last shift—can and does happen.
-->

当然，尽管如此，大多数相邻的偏移以及其中遇到的问题都非常相似。但最坏的情况——自你上一次轮班以来，几乎所有事情都可能发生变化——可以而且确实会发生。

<!-- English original
<a id="ref-underlying_assumptions_driving_on_call_fo"></a>
-->

<a id="ref-underlying_assumptions_driving_on_call_fo"></a>

<!-- English original
### Underlying Assumptions Driving On-Call for Engineers
-->

### 工程师值班背后的假设

<!-- English original
<a id="ref-ch30.html3"></a>So, the rationale for on-call in other professions is to bring expertise and resources to a problem as quickly as possible, to resolve that problem, and (often) to prevent a similar or larger problem from developing.<sup><a id="ref-ch30fn10-marker"></a>[10](#ref-ch30fn10)</sup> Today, we place humans in those situations because the complexity of the world remains such that a robot programmed as well as we know how to do it today could not effectively act as, for example, a medic.<sup><a id="ref-ch30fn11-marker"></a>[11](#ref-ch30fn11)</sup>
-->

<a id="ref-ch30.html3"></a>因此，值班在其他专业中的基本原理是尽快将专业知识和资源带到问题上，以解决该问题，并且（通常）防止类似或更大的问题出现。<sup><a id="ref-ch30fn10-marker"></a>[10](#ref-ch30fn10)</sup> 今天，我们将人类置于这些情况下，因为世界的复杂性仍然如此，以至于机器人编程和我们今天知道如何做到这一点，例如，无法有效地充当医生。<sup><a id="ref-ch30fn11-marker"></a>[11](#ref-ch30fn11)</sup>

<!-- English original
However, the highly restricted environment inside a machine or machines, although complicated under certain conditions, is not as complicated as the real world. If the argument is that the real world is complicated enough to need a human doing the on-call, the same argument applied to the datacenter is not as clearly true.
-->

然而，机器或机器内部高度受限的环境，虽然在某些条件下很复杂，但并不像现实世界那么复杂。如果论点是现实世界足够复杂，需要一个人进行值班，那么应用于数据中心的相同论点并不那么明显。

<!-- English original
Yet we continue to put engineers<sup><a id="ref-ch30fn12-marker"></a>[12](#ref-ch30fn12)</sup> on call for services. Why?
-->

然而，我们继续将工程师<sup><a id="ref-ch30fn12-marker"></a>[12](#ref-ch30fn12)</sup> 值班提供服务。为什么？

<!-- English original
Let me be brutally frank, fellow operations engineers: we are sometimes put on call for bad reasons. One well-known bad reason is because <em>it is cheaper than solving the real problem</em>; that is, it is cheaper to pay a human to just react and fix things manually when problems happen, rather than extend the software to do so. Another bad reason would be because <em>on-call work is perceived to be awful</em>. Therefore, product engineers who are not trained for it are very reluctant to do it, and the desire grows to pass this work off to a lower caste: operations engineers. Yet another one is the assumption that mission criticality (however critical that turns out to be), a “keep the site up” mentality, and cultivating a sense of urgency around production state all require being on call. Ultimately, however, these are dogma: firmly and long-held beliefs, which might or might not be useful.
-->

让我残忍地坦率地说，运营工程师：我们有时会因为不好的原因被打电话。一个众所周知的不好的原因是因为 <em>它比解决实际问题便宜</em>；也就是说，当问题发生时，只需手动做出反应和修复问题，而不是将软件扩展到这样做，付钱给人更便宜。另一个不好的原因是因为 <em>值班工作被认为是可怕的</em>。因此，没有接受过培训的产品工程师非常不愿意这样做，并且渴望将这项工作传递给较低的种姓：运营工程师。另一个假设是任务的关键性（无论结果是关键的）、“保持场地”的心态，以及在生产状态周围培养紧迫感的假设都需要被接听。然而，最终，这些是教条：坚定而长期持有的信念，这可能有用也可能无用。

<!-- English original
I take a different approach and use the language of risk management for the purposes of outlining the valid reasons why we are on-call today. This allows us to be focused on matters relating to the impact on the supported systems rather than beliefs that might or might not be true or might change over time.
-->

我采取了不同的方法，并使用风险管理的语言来概述我们今天值班的正当理由。这使我们能够专注于与对受支持系统的影响有关的事项，而不是可能真实或可能不真实或可能随时间变化的信念。

<!-- English original
Let us therefore group the reasons into the following categories:
-->

因此，让我们将原因分为以下几类：

<!-- English original
**Known-knowns**
-->

**已知的已知**

<!-- English original
<a id="ref-idm45637748978312"></a>Consider a system that has known bugs, and the circumstances under which they are triggered are known, their effect is known, and the remediation is known, too. Many on-call professionals today will be familiar with the sensation of being paged for something fitting this description. Of course, the obvious question is then, why are humans fixing this at all? As discussed, sometimes it is cheaper, sometimes not, but it is typically a decision made by business owners that the particular code paths that recover a system should be run partially inside the brains of their staff rather than inside the CPUs of their systems. (I suppose this is [externalizing your call stack](https://queue.acm.org/detail.cfm?id=2956643) with a vengeance.) In this bucket, therefore, engineers are put on call because of <em>cost</em>; in reality, the problem is perfectly resolvable with software.
-->

<a id="ref-idm45637748978312"></a>考虑一个有已知错误的系统，并且它们被触发的情况是已知的，它们的影响是已知的，并且修复是已知的。今天的许多值班专业人士都会熟悉被打字的感觉，以获得适合此描述的内容。当然，显而易见的问题是，为什么人类要解决这个问题？正如所讨论的，有时它更便宜，有时不是，但通常是企业主做出的决定，恢复系统的特定代码路径应该部分运行在员工的大脑中，而不是在他们系统的 CPU 中。（我想这是 [用复仇的方式将您的调用堆栈](https://queue.acm.org/detail.cfm?id=2956643) 外部化。）因此，工程师因 <em>cost</em> 而被调到值班；实际上，这个问题是完全可以通过软件解决的。

<!-- English original
**Known-unknowns**
-->

**已知-未知**

<!-- English original
<a id="ref-idm45637748971928"></a>Many software failures result from external action or interaction of some kind, whether change management, excessive resource usage beyond a quota limit, access control violations, or similar. In general, failures of this kind are definitely foreseeable in principle, particularly after you have some experience under your belt, even if the specific way in which (as an example) quota exhaustion comes into play is not clear in advance. For example, these problems can sometimes be related to rapid spikes in traffic or other exceptional events. Although you can’t necessarily predict why in advance, it’s usually essentially statistically guaranteed that you’ll have a few really big spikes a year. Engineers are therefore put on-call because the correct automation or scaling is not currently available; the problem is again perfectly resolvable.
-->

<a id="ref-idm45637748971928"></a>许多软件故障源于外部操作或某种类型的交互，无论是更改管理、超出配额限制的过多资源使用、访问控制违规或类似情况。一般来说，这种类型的失败原则上是可以预见的，特别是在你有一些经验之后，即使（例如）配额耗尽的具体方式提前还不清楚。例如，这些问题有时可能与交通或其他异常事件的快速飙升有关。尽管您不一定提前预测原因，但通常在统计上可以保证您每年会有一些非常大的峰值。因此，工程师被任命，因为目前没有正确的自动化或缩放；问题又是完全可以解决的。

<!-- English original
**Unknown-unknowns**
-->

**未知-未知**

<!-- English original
<a id="ref-idm45637748969848"></a>Despite theoretical positions to the contrary,<sup><a id="ref-ch30fn13-marker"></a>[13](#ref-ch30fn13)</sup> systems and software do indeed fail. Today, certain kinds of failure can be automatically recovered from or otherwise responded to without human intervention—if not self-healing, then at least non-self-destroying. But there are large classes of failures that aren’t, and, what’s worse, these failures typically change as a system itself changes, its dependency list grows, and so on. In the language of engineering risk management, these are <em>unknown unknowns</em>:<sup><a id="ref-ch30fn14-marker"></a>[14](#ref-ch30fn14)</sup> things that you don’t know that you don’t know, but you do know that you don’t know everything, so you can foresee their theoretical existence. Engineers are therefore put on-call because of the system potentially failing in ways that could not have been seen beforehand and therefore seemingly <em>requires</em> the kind of context-jumping response that only a human can give; the thing that makes this hard to respond to automatically is the complexity of what could have gone wrong.
-->

<a id="ref-idm45637748969848"></a>尽管理论立场相反，<sup><a id="ref-ch30fn13-marker"></a>[13](#ref-ch30fn13)</sup>系统和软件确实失败了。今天，某些类型的失败可以在没有人工干预的情况下自动恢复或以其他方式响应——如果不是自我修复，那么至少是非自我毁灭。但是有大类的故障不是，更糟糕的是，这些故障通常会随着系统本身的变化而变化，它的依赖列表增长，等等。在工程风险管理的语言中，这些是<em>未知未知</em>:<sup><a id="ref-ch30fn14-marker"></a>[14](#ref-ch30fn14)</sup>你不知道的事情，你不知道，但你知道你并不知道一切，所以你可以预见它们的理论存在。因此，由于系统可能以事先无法看到的方式出现故障，因此似乎<em>要求</em>只有人类才能给出的那种上下文跳跃的反应；使这难以自动响应的是可能出错的复杂性。

<!-- English original
**The Wisdom of Production**
-->

**生产的智慧**

<!-- English original
This is conceptually very similar to our first two reasons; the difference is mostly in intention. We choose to put engineers on-call for a system to learn <em>real things</em> about how it behaves in <em>real situations</em>. We might learn unpleasant things about it or we might learn pleasant things, but we are doing it explicitly to gather information and to decide on where to put our effort for how to improve it.
-->

这在概念上与我们的前两个原因非常相似；差异主要在于意图。我们选择让工程师为系统学习 <em>真实事物</em>，了解它在<em>真实情况下的表现</em>。我们可能会学到关于它的不愉快的事情，或者我们可能会学到令人愉快的东西，但我们正在明确地这样做以收集信息并决定在哪里努力改进它。

<!-- English original
It seems clear to me that most of the significant opposition to removing on-call as a job responsibility for SREs is because of the third category: unknown-unknowns.<a id="ref-idm45637748962920"></a>
-->

在我看来，将值班作为 SRE 的工作职责的大多数重大反对意见都是因为第三类：未知未知。<a id="ref-idm45637748962920"></a>

<!-- English original
<a id="ref-on_call_is_emergency_medicine_instead_of"></a>
-->

<a id="ref-on_call_is_emergency_medicine_instead_of"></a>

<!-- English original
### On-Call Is Emergency Medicine Instead of Ward Medicine
-->

### 值班更像急诊，而非病房诊疗

<!-- English original
<a id="ref-ch30.html4"></a>But, actually, the only valid reason to put engineers on-call is the last one: The Wisdom of Production. The other categories are ultimately distractions.
-->

<a id="ref-ch30.html4"></a>但是，实际上，让工程师值班的唯一正当理由是最后一个：生产的智慧。其他类别最终是分心。

<!-- English original
The first category, known-knowns, involves humans executing procedures to fix things that could (by definition) be done perfectly well by machine; it merely happens to be cheaper or simpler for some set of particular humans to do it at that moment. This category is about expediency, cost control, and prioritization, not engineering. There is nothing here preventing a completely automatable approach other than money and time, which are obviously crucial things, but not a barrier in principle. Yet this category persists as a source of outages today, perhaps because of a widely held practice in the industry of treating operations as a cost center, meaning that no business owner will invest it in, because it is not seen as something that can generate revenue for the business, as opposed to simply accumulate costs.<sup><a id="ref-ch30fn15-marker"></a>[15](#ref-ch30fn15)</sup>
-->

第一类，已知的，涉及人执行程序来修复（根据定义）可以通过机器完美完成的事情；对于某些特定的人来说，在那一刻这样做只是更便宜或更简单。此类别是关于权宜之计、成本控制和优先级，而不是工程。除了金钱和时间之外，没有任何东西可以阻止完全自动化的方法，这显然是关键的事情，但原则上不是障碍。然而，这一类别在今天仍然是中断的来源，这可能是因为行业中广泛持有的将运营视为成本中心的做法，这意味着没有企业主会投资，因为它不被视为可以为企业带来收入的东西，而不是简单地累积成本。<sup><a id="ref-ch30fn15-marker"></a>[15](#ref-ch30fn15)</sup>

<!-- English original
For known-unknown problems, the path away from manual action is generally more resources or pausing normal processing in a controlled way, with some buffer of normal operation before more-detailed remediation work is required. Indeed, the conditions in which the full concentration of an on-call engineer are legitimately needed to resolve a known-unknown problem usually involve a flaw in the higher-level system behavior. An application layer problem, such as a query of death<sup><a id="ref-ch30fn16-marker"></a>[16](#ref-ch30fn16)</sup> or resource usage that begins to grow superlinearly with input, is again amenable to programmatic ways of keeping the system running (automatically blocking queries found to be triggering restarts, graceful degradation to a different datacenter where the query is not hitting, etc.). The important questions, then, are how flaws in higher-level systems are introduced and whether there is a meaningful way of working around this.
-->

对于已知的未知问题，远离手动操作的路径通常是更多的资源或以受控的方式暂停正常处理，在需要更详细的修复工作之前有一些正常操作的缓冲区。事实上，在解决已知未知问题的情况下，呼叫工程师完全集中的条件通常涉及更高层次的系统行为中的缺陷。应用层问题，例如死亡查询<sup><a id="ref-ch30fn16-marker"></a>[16](#ref-ch30fn16)</sup>或开始随输入超线性增长的资源使用情况，再次适用于保持系统运行的编程方式（自动阻止发现触发重新启动的查询，优雅地退化到不同的数据中心，查询到的其他数据中心不打等）。那么，重要的问题是如何引入更高层次系统的缺陷以及是否有有意义的方法来解决这个问题。

<!-- English original
The situation is even more dispiriting for, as an example, system-level change-control problems: perhaps a problematic Access Control List (ACL) prevents access to a critical dependency; or maybe a runtime flag changes startup servers to a set that no longer exists or are vastly slower; or possibly a GRANT command accidentally removes access to the systems for the entity performing the GRANT. Although these might seem outside of the domain of automated response, it is <a id="ref-idm45637748939480"></a>canarying,<sup><a id="ref-ch30fn17-marker"></a>[17](#ref-ch30fn17)</sup> which is the actual solution: it allows us to pilot a variety of difficult-to-reason about changes and observe the effects in a systematic way, and it does not require a fundamental rewrite in core systems, merely the ability to partition activity. Yet, instead, we typically pay for humans to make a change and watch a process; perhaps reasoning that if we must have someone around to handle unknown-unknowns, we might as well have them do the other ones, too.
-->

例如，系统级变更控制问题更令人沮丧：可能是有问题的访问控制列表 (ACL) 阻止了对关键依赖的访问；或者运行时标志将启动服务器更改为不再存在或速度大大降低的集合；或者可能的授权命令意外地移除了对执行授权的实体的系统访问。尽管这些可能看起来超出了自动化响应领域的范围，但它是<a id="ref-idm45637748939480"></a>金丝雀部署，<sup><a id="ref-ch30fn17-marker"></a>[17](#ref-ch30fn17)</sup>这是实际的解决方案：它允许我们试行各种关于变化的难以理性的信息，并以系统的方式观察效果，并且不需要在核心中进行基本的重写系统，只是对活动进行划分的能力。然而，相反，我们通常为人类做出改变和观察过程付费。也许是因为如果我们必须有人在身边处理未知的未知数，我们不妨让他们也做其他的。

<!-- English original
<a id="ref-idm45637748942776"></a>So, it really does come down to the problem of unknown-unknowns: what are the lurking unanticipatable problems present in the system that prevent us from turning an emergency situation into plain-old ward medicine? Surely, runs the argument, we can’t know these in advance, and therefore we need a human around in order to be able to observe the system in its entirety and take the correct response?
-->

<a id="ref-idm45637748942776"></a>那么，这确实归结为未知未知的问题：系统中潜伏的不可预料的问题是什么阻止我们将紧急情况变成普通的老病房药？当然，运行论证，我们不能提前知道这些，因此我们需要一个人，以便能够完整地观察系统并采取正确的反应？

<!-- English original
The situation is more nuanced than that, however. Not all problems that could result in outages happen to a system: only some of them will. Not all of the lurking difficulties can be hypothesized in advance, but that’s actually OK because we don’t need to have a solution for every possible problem in advance. Instead, we need to translate problematic states of the system (requiring emergency medicine) into ones requiring business hours intervention (ward medicine). There is a very big difference between solving the general case of all unanticipatable problems and the specific case of constructing software to be much more resilient to unexpected problems within their own domain. Perhaps a little like [the halting problem](https://en.wikipedia.org/wiki/Halting_problem), solving the general case is certainly intractable because modeling program state in order to predict halting is too big; but predicting when a simple FOR loop will halt is trivial. It is absolutely true that there have been many sizeable incidents in which extremely delicate effects have played a part in major outages. However, most people do not ask themselves why those delicate effects emerged in the first place, and this is partially because the state of the industry does not seek to build reliable systems out of well-known building blocks that fail in particularly well-understood ways; instead, unfortunately, the state of the art today is that most successful application layers, whether for startups or for huge multinationals, are reinvented time and time again from the ground up.<sup><a id="ref-ch30fn18-marker"></a>[18](#ref-ch30fn18)</sup>
-->

然而，情况比这更加微妙。并非所有可能导致中断的问题都发生在系统上：只有其中一些会发生。并非所有潜伏的困难都可以提前假设，但这实际上没关系，因为我们不需要提前解决所有可能的问题。相反，我们需要将有问题的系统状态（需要急诊医学）转化为需要工作时间干预（病房医学）的状态。解决所有无法预料的问题的一般情况与构建软件以更适应自己领域内的意外问题之间存在很大差异。也许有点像[停滞问题](https://en.wikipedia.org/wiki/Halting_problem)，解决一般情况肯定是棘手的，因为建模程序状态以预测停机太大；但是预测一个简单的 for 循环何时停止是微不足道的。绝对真实的是，发生了许多重大事件，极其微妙的效果在重大中断中发挥了作用。然而，大多数人不会问自己为什么首先会出现这些微妙的影响，这部分是因为该行业的状况并不寻求从以特别广为人知的方式失败的众所周知的构建块中构建可靠的系统；相反，不幸的是，当今最先进的应用层，无论是创业公司还是大型跨国公司，都是从头开始一次又一次地重新发明的。<sup><a id="ref-ch30fn18-marker"></a>[18](#ref-ch30fn18)</sup>

<!-- English original
This leads to a situation in which a number of building blocks are indeed composed together, typically in some kind of microservice architecture, but because each organization does it from first principles every time, there is no meaningful industry-wide cooperation on a single stack for serving, data processing, and so on that could produce resilient and well-tested software units. It’s as if the construction industry derived bricks from first principles every time it built a house, and a row of houses would only share bricks because the team members happened to sit next to each other at lunch.
-->

这导致了许多构建块确实是组合在一起的情况，通常是在某种微服务架构中，但是因为每个组织每次都基于第一原则，因此在单一堆栈上没有有意义的全行业合作，以产生弹性和测试良好的弹性和良好测试软件单位。就好像建筑行业每次建造房屋时都源自第一原则，一排房屋只会共享砖块，因为团队成员碰巧在午餐时坐在彼此旁边。

<!-- English original
To put it another way, part of the reason we see unknown-unknowns to having bad effects on systems in the first place is because the fine detail in how systems and code interact is poorly understood. And the reason they are poorly understood is not because people are stupid or software is hard (neither of which is <em>necessarily</em> true) but because each team needs to understand things from the beginning. If we had a consolidated set of components that behaved in well-understood ways, we could offset these risks significantly, perhaps completely depending on the domain. Or, putting it in the language of solutions rather than problems, <em>we need a safe cloud stack</em>—or at least cloud components that behave in safe ways.
-->

换句话说，我们看到未知未知对系统产生不良影响的部分原因是因为对系统和代码交互方式的细节知之甚少。他们的理解力不强，不是因为人很愚蠢，或者软件很难（这两者都不是<em>必然</em>），而是因为每个团队都需要从一开始就理解事物。如果我们有一套整合的组件，它们的行为方式很好，我们可以显着抵消这些风险，这可能完全取决于领域。或者，用解决方案而不是问题的语言，<em>我们需要一个安全的云堆栈</em>——或者至少是以安全方式运行的云组件。

<!-- English original
Another way to think about this problem is to think about the set of postmortems you’ve assembled for your service over the years. When you look at the set of root causes and contributing factors over a long enough period, you can ask yourself the questions: what proportion of those outages were genuinely unforeseeable in advance, and what proportion of them would have been remediated if fairly simple protections had been put more consistently in place? My experience suggests that, as per the earlier analysis of the ER, 80% of outages are caused by 20% of root causes; the rest is in the unknown-unknowns bucket. We can attack those in turn by building more resilient systems that fail safely, can allow for canarying, and separate application logic from a solid systems layer.<a id="ref-idm45637748934808"></a>
-->

考虑这个问题的另一种方法是考虑您多年来为您的服务而组装的一组事后复盘。当你在足够长的时间内查看根本原因和促成因素的集合时，你可以问自己一个问题：这些中断中有多少是真正不可预见的，如果相当简单的保护措施得到了更一致的保护，有多少比例会得到修复？我的经验表明，根据早期对 ER 的分析，80% 的中断是由 20% 的根本原因引起的；其余的在未知未知的桶中。我们可以通过构建更具弹性的系统来攻击这些系统，这些系统可以安全故障，允许 Canary 部署，并将应用程序逻辑与实体系统层分开。<a id="ref-idm45637748934808"></a>

<!-- English original
<a id="ref-counterarguments"></a>
-->

<a id="ref-counterarguments"></a>

<!-- English original
### Counterarguments
-->

### 反驳

<!-- English original
<a id="ref-idm45637748944312"></a>An important counterargument is that the previous observations are all very well, but here in the current universe, with bespoke software aplenty and limited budgets, there is no prospect of avoiding unknown-unknowns, and so we are still locked into on-call for the indefinite future.
-->

<a id="ref-idm45637748944312"></a>一个重要的反驳是，以前的观察结果都很好，但在当前的宇宙中，定制软件充足且预算有限，没有避免未知未知的前景，因此我们仍然被锁定在无限期的未来中。

<!-- English original
This might well be true, in the sense of there being lots of software and not enough money, but almost every piece of software everywhere does go through a rewrite cycle at some point. The prospect of adopting key reliability frameworks for cloud consumers, particularly if they are easy to use and cover very common cases (HTTP servers, storage, etc.) is not as far removed as you might think. It will take time, certainly, but it is not impossible.
-->

这很可能是真的，因为有很多软件和没有足够的钱，但几乎所有地方的软件都在某个时候经历了一个重写周期。为云消费者采用关键可靠性框架的前景，特别是如果它们易于使用并涵盖非常常见的情况（HTTP 服务器、存储等），并没有您想象的那么远。当然，这需要时间，但这并非不可能。

<!-- English original
Another counterargument is that this will prevent on-call engineers from understanding and effectively troubleshooting problems when they do arise; therefore, we should continue to do on-call across the industry. Well, as outlined earlier, it is true that one valid reason for doing on-call is the wisdom of production, and electing to do so is perfectly fine. However, if the objection is to the idea of an industry population of SREs that is increasingly feeble at on-call, the idea of this article is to move away from on-call as emergency medicine, and toward on-call as ward medicine, where observation over time and support from colleagues is available. I do not think we will remove every failure from every piece of software ever, just that it is certainly more possible to remove enough of them that we don’t need to suffer the costs of being on-call that we do today.
-->

另一个反驳是，这将阻止值班工程师在出现问题时理解并有效地解决问题；因此，我们应该继续在整个行业进行值班。好吧，如前所述，真正进行值班的一个正当理由是生产的智慧，而选择这样做是完全正确的。然而，如果反对 SRE 的行业人口在值班中越来越虚弱的想法，那么本文的想法是摆脱值班作为急诊医学，转向作为病房医学，随着时间的推移和同事的支持。我不认为我们会从每一个软件中删除每一个失败，只是更有可能删除足够多的软件，我们不需要承受我们今天所做的值班的成本。

<!-- English original
<a id="ref-idm45637748924072"></a>Some commentary states that<sup><a id="ref-ch30fn19-marker"></a>[19](#ref-ch30fn19)</sup> machine learning might be an effective substitute for human on-call. Permit me, for a moment, a more skeptical view. Although I would gladly welcome a piece of software able to cope with anything, in my opinion an arbitrarily complicated unknown-unknowns failure situation would require the machine learning software to fully understand the stacks it is working with, which is not possible today and might never be possible.
-->

<a id="ref-idm45637748924072"></a>一些评论指出，<sup><a id="ref-ch30fn19-marker"></a>[19](#ref-ch30fn19)</sup> 机器学习可能是人类值班的有效替代品。暂时允许我更怀疑的观点。尽管我很乐意欢迎一款能够应对任何事情的软件，但在我看来，任意复杂的未知未知故障情况将需要机器学习软件完全了解它正在使用的堆栈，这在今天是不可能的，而且可能是不可能的。

<!-- English original
Finally, it could be pointed out that building blocks exist today and are being used by engineers everywhere for specific tasks (Kafka, Spark, Redis, etc.), and yet we still have this industry-wide problem. Of course, the adoption of one framework or toolset might help with one class of problem, but there is nothing today that matches the description of a hardened cloud stack with known good choices for each functional element. As many of the use cases must be covered as possible, or too much is left to chance.<a id="ref-idm45637748909720"></a>
-->

最后，可以指出的是，今天存在构建模块，并且被各地的工程师用于特定任务（Kafka、Spark、Redis 等），但我们仍然存在整个行业的问题。当然，采用一种框架或工具集可能有助于解决一类问题，但今天没有什么能与对每个功能元素的已知良好选择的硬化云堆栈的描述相匹配。尽可能多的用例必须被覆盖，否则太多的机会就没有机会了。<a id="ref-idm45637748909720"></a>

<!-- English original
<a id="ref-cost_to_humans_of_doing_on_call"></a>
-->

<a id="ref-cost_to_humans_of_doing_on_call"></a>

<!-- English original
## The Cost to Humans of Doing On-Call
-->

## 值班给人带来的代价

<!-- English original
<a id="ref-ch30.html5"></a><a id="ref-ch30.html6"></a>A more pointed counterargument to SREs performing on-call is perhaps to be found in human factors analysis, cognitive psychology, and the general effect of stress on the human being.
-->

<a id="ref-ch30.html5"></a><a id="ref-ch30.html6"></a>在人为因素分析、认知心理学和压力对人类的一般影响中可以找到对 SRE 执行值班的更尖锐的反驳。

<!-- English original
In general, humans perform quite poorly<sup><a id="ref-ch30fn20-marker"></a>[20](#ref-ch30fn20)</sup> in stressful situations, which is overwhelmingly what on-call is. Not only that, it is extremely costly to the individuals involved. I will cover this in more detail shortly.
-->

一般来说，人类在压力大的情况下表现非常差<sup><a id="ref-ch30fn20-marker"></a>[20](#ref-ch30fn20)</sup>，这绝大多数是值班。不仅如此，这对所涉及的个人来说是极其昂贵的。我将很快详细介绍这一点。

<!-- English original
But the larger picture is that, yes, this matters because of the human toll, but also because it undermines the argument that there is no effective substitute to human on-call. This in turn is because the industry, outside of operations engineers themselves, has very much an incomplete understanding of the costs of doing on-call. Furthermore, because of the rationale underpinning the “necessity” for human on-call—to wit, unknown-unknowns—business owners believe that whatever the cost is, they are committed to paying it because they see no alternative. Precisely because people assume that there is no alternative to human on-call, it is rare to see these costs fully outlined, except at operations conferences and in one-to-one conversations. Which at the very least is a pity, because if we do not know precisely what we are paying, we cannot know if it is worth it.
-->

但更大的图景是，是的，这很重要，因为人类的损失，但也因为它破坏了没有有效替代人类值班的论点。这反过来又是因为行业工程师本身之外，对进行值班的成本有非常不完整的了解。此外，由于支撑人类“必要性”的基本原理——不知名的、未知的——企业主相信无论成本如何，他们都致力于支付它，因为他们没有其他选择。正是因为人们认为除了人类值班之外别无他法，因此很少能看到这些成本完全概述，除了在运营会议和一对一的对话中。这至少是一种遗憾，因为如果我们不确切知道我们支付的是什么，我们就无法知道这是否值得。

<!-- English original
Let us leave the exact definition of “stressful” to one side for a moment, and for the purposes of this paragraph presume the typical properties of SRE on-call fulfill that definition—to wit, out-of-hours requirements to work; potentially large or unbounded financial/reputational impact to the organization as a whole, depending on your individual performance; sleep disrupted, truncated, or in extreme circumstances, impossible for the duration of the incident; and, if in an out-of-hours context, potential difficulty obtaining help from one’s colleagues.
-->

让我们暂时将“压力”的确切定义留给一侧，并且就本段的目的而言，假设 SRE 值班的典型属性满足该定义——即工作，非工作时间要求；取决于您的个人表现，对整个组织的潜在巨大或无限的财务/声誉影响；在事件发生期间，睡眠中断、被截断或在极端情况下是不可能的；而且，如果在非工作时间的情况下，可能难以从同事那里获得帮助。

<!-- English original
Humans are not in fact natural smooth performers in stressful situations. Studies of human error, specifically of stress in the context of on-call, are rare; there are many precedents in similar domains, however, including programming itself, chess, and industrial situations, such as nuclear power plant meltdown situations. Ultimately, of course, most of these are in some way inaccurate proxies for real-world performance, but remain, for the moment, the best that we have. The more generic studies on human error seem to arrive at a background rate of between 0.5% and 10% for various “trivial” activities, including typing, reading a graph, and writing in exams.<sup><a id="ref-idm45637748911800-marker"></a>[21](#ref-idm45637748911800)</sup> Similarly, <em>A Guide to Practical Human Reliability Assessment</em> (Kirwan) shows a table that lists “Stressful complicated non-routine task” as having an error rate of about 30%. Dr. David J. Smith’s <em>Reliability, Maintainability, and Risk</em> states a similar rate, 25%, for complicated tasks, and somewhat depressingly, a 50% error rate for “trivial” things such as noticing that valves are in the wrong position.<sup><a id="ref-ch30fn21-marker"></a>[22](#ref-ch30fn21)</sup> In a paper on the subject,<sup><a id="ref-idm45637748913384-marker"></a>[23](#ref-idm45637748913384)</sup>Microsoft shows that middle-rank chess players double their chance of a serious blunder as they move from 10 seconds to 0 seconds left on their clock, and background error rates for programming—in the absence of any particular stressor—range between &lt;1 and >13% in [this comparison table](http://panko.shidler.hawaii.edu/HumanErr/ProgNorm.htm).
-->

在压力大的情况下，人类实际上并不是天生的平稳表现。对人为错误的研究，特别是在值班背景下的压力研究，很少见；然而，在类似领域中有许多先例，包括编程本身、国际象棋和工业情况，例如核电站熔毁情况。最终，当然，其中大多数在某种程度上是不准确的现实世界性能代理，但目前仍然是我们拥有的最好的。对于各种“琐碎”活动，包括打字、阅读图表和在考试中写作，关于人为错误的更通用的研究似乎达到了 0.5% 到 10% 的背景率。<sup><a id="ref-idm45637748911800-marker"></a>[21](#ref-idm45637748911800)</sup> 同样，<em>实用人类可靠性评估指南</em> (Kirwan) 显示了一个表格，将“压力复杂的非常规任务”列为错误率约为 30% 的表格。David J. Smith 博士 <em>的可靠性、可维护性和风险</em> 指出，对于复杂的任务，25% 的相似率，25%，有些令人沮丧的是，“微不足道”的错误率为 50% 的错误率，例如注意到阀门是在错误的位置。<sup><a id="ref-ch30fn21-marker"></a>[22](#ref-ch30fn21)</sup> 在一篇关于该主题的论文中，<sup><a id="ref-idm45637748913384-marker"></a>[23](#ref-idm45637748913384)</sup>Microsoft 显示，中级国际象棋选手在时钟上剩余 10 秒到 0 秒时出现严重错误的几率加倍，以及编程背景错误率（在没有任何特定压力源的情况下）之间的范围介于 &lt;1 之间 [此对比表中 >13%](http://panko.shidler.hawaii.edu/HumanErr/ProgNorm.htm)。

<!-- English original
Any way you look at it, it is clear that to err is very definitely human.
-->

无论你怎么看，很明显，错误绝对是人类。

<!-- English original
Another potentially large effect on on-call performance is cognitive bias, which (if you accept the overall psychological framework), strongly implies that human beings make errors in stressful situations in very systemic ways. A write-up goes into this in more detail [here](http://hopes-and-strategies.blogspot.de/2018/02/cognitive-bias-in-on-call-evidence-on.html), but suffice to say that if you read <em>Thinking, Fast and Slow</em> and wonder if there’s any evidence SREs are affected by cognitive kinks of some kinds, there is indeed quite a lot of evidence to support it; for example, [anchoring effects](https://en.wikipedia.org/wiki/Anchoring) in the context of time-limited graph interpretation, closely matching the awkward constraints of on-call.
-->

另一个可能对值班表现产生重大影响的是认知偏见，这（如果你接受整体心理框架），强烈暗示人类在压力情况下以非常系统的方式犯错误。更详细地介绍了这一点 [here](http://hopes-and-strategies.blogspot.de/2018/02/cognitive-bias-in-on-call-evidence-on.html)，但可以说，如果您阅读 <em>思考，快速和慢</em>，并想知道是否有任何证据表明 sre 受到某些人的认知扭结的影响就足够了种类，确实有很多证据支持它；例如，[锚定效果](https://en.wikipedia.org/wiki/Anchoring) 在限时图解释的背景下，与值班的尴尬约束密切匹配。

<!-- English original
But most of what we’ve been discussing merely (perhaps loosely) supports what you more or less knew already about the human condition, being human yourself. There is also a subtler effect, which is that the <em>fear</em> of on-call is often enough by itself to radically change people’s behavior. Entire development teams reject outright the notion of going on call, because of the impact on their personal lives, family, and in-hours effectiveness. Many such teams are perfectly happy for operations teams without the authority to actually fix problems to keep things ticking over “during the night shift” as best they can—as long as those developer teams don’t have to do on-call themselves.
-->

但我们一直在讨论的大部分内容（也许是松散地）支持你或多或少地对人类状况的了解，即成为人类自己。还有一个更微妙的效果，即值班的 <em>恐惧</em> 本身往往足以从根本上改变人们的行为。整个开发团队完全拒绝值班的概念，因为它对他们的个人生活、家庭和工作时间的有效性产生了影响。许多这样的团队对于没有权实际解决问题的运营团队感到非常高兴，以尽可能“在夜班期间”出现问题——只要这些开发人员团队不必自己做即可。

<!-- English original
Additionally, diversity and inclusion in SRE therefore suffers as caregivers—of whatever kind, parental or otherwise—deliberately opt out of a situation that promises to place them in direct and certain conflict with their other responsibilities.
-->

此外，SRE 中的多样性和包容性会作为照顾者——无论是父母还是其他方式——故意选择退出承诺将他们置于与其他责任直接和某些冲突的情况下。

<!-- English original
When we turn our attention to the actual <em>effects</em> of serious on-call work on human beings, it makes for similarly, if not more, sobering reading. There is evidence to suggest that even the <em>possibility</em> of being called increases the need for recovery in on-call workers<sup><a id="ref-idm45637748902280-marker"></a>[24](#ref-idm45637748902280)</sup>; sleep deprivation has a long list of negative effects and there is serious evidence suggesting that it shortens life expectancy<sup><a id="ref-idm45637748901752-marker"></a>[25](#ref-idm45637748901752)</sup>; and finally, [this survey of papers](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC539298/) examining the effects of on-call generally suggests excellent evidence that on-call work can and does have a variety of effects on physical health (e.g., gastrointestinal and reproductive) and mental health (e.g., anxiety and depression). There’s simply no meaningful upside for the practitioners.
-->

当我们将注意力转向对人类的严肃随叫随到的实际 <em>影响</em> 时，它使阅读变得相似，如果不是更多的话。有证据表明，即使 <em>被称为的可能性</em> 也增加了值班工作人员的恢复需求<sup><a id="ref-idm45637748902280-marker"></a>[24](#ref-idm45637748902280)</sup>；睡眠不足有一长串的负面影响，有严重的证据表明它可以缩短预期寿命<sup><a id="ref-idm45637748901752-marker"></a>[25](#ref-idm45637748901752)</sup>；最后，[这项对论文的调查](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC539298/) 检查值班的影响通常表明值班工作可以而且确实对身体健康（例如，胃肠和生殖）和心理健康有多种影响 （例如，焦虑和抑郁）。对于从业者来说，根本没有有意义的上升空间。

<!-- English original
All of this is not even to mention the <em>experience</em> of on-call, which is often dispiriting. Not every team looks after their monitoring and alerting as assiduously as they should, so an on-call engineer can be assailed on their shift with noisy alerts, alerts that are mainly or wholly unactionable, monitoring that doesn’t catch actual outages and actual users that do, poor or nonexistent documentation, blame-laden reactions when things inevitably go wrong, a complete lack of training for doing it, and, worst of all, a systemic lack of follow-up to any of the issues discovered, meaning that one braces oneself each shift for the structural unsolved problems that paged one the last shift. And in some companies, you do all of this without either extra financial compensation or time-off-in-lieu.
-->

所有这些都没有提到值班的 <em>经验</em>，这常常令人沮丧。并非每个团队都尽其所能照顾他们的监控和告警，因此值班工程师可能会在轮班时受到噪音告警、主要或完全不可行的告警、无法捕获实际中断和实际用户的监控或不存在的文件，当事情不可避免地出现问题时的责备反应，完全缺乏对所发现的问题的培训，最糟糕的是，系统性地缺乏对发现的任何问题的后续行动，这意味着一个人为结构性未解决的问题做好准备一页是最后一班。在一些公司中，您可以在没有额外的经济补偿或暂停时间的情况下完成所有这些工作。

<!-- English original
Clearly, as a species, we don’t like doing on-call, we’re not terribly good at it, it’s actively harmful for us, and it can often be one of the most unpleasant experiences we have.
-->

显然，作为一个物种，我们不喜欢随叫随到，我们不太擅长它，它对我们有害，而且它通常是我们最不愉快的经历之一。

<!-- English original
Given all that, I ask again: why aren’t we talking about meaningful alternatives?
-->

鉴于所有这些，我再次问：为什么我们不谈论有意义的替代方案？

<!-- English original
<a id="ref-we_donapostrophet_need_another_hero"></a>
-->

<a id="ref-we_donapostrophet_need_another_hero"></a>

<!-- English original
### We don’t need another hero
-->

### 我们不需要另一个英雄

<!-- English original
<a id="ref-idm45637748888984"></a><a id="ref-idm45637748885672"></a>Perhaps part of the reason is us.
-->

<a id="ref-idm45637748888984"></a><a id="ref-idm45637748885672"></a>也许部分原因是我们。

<!-- English original
The mission SRE has—the protection of products in production—mixes well with that cohort of people motivated to “step up” and work hard at resolving production incidents. But throwing oneself relentlessly against a production incident, although in some ways admirable, and in another sense what we are paid for, has at least as many drawbacks as it does merits; in particular, the negative consequences of heroism.
-->

使命 SRE 对生产中的产品进行了保护——与那些有动力“加紧”并努力解决生产事件的人相结合。但是，尽管在某些方面令人钦佩，在另一种意义上，我们的报酬至少与其优点一样多，但无情地将自己投向生产事件；特别是英雄主义的负面后果。

<!-- English original
The bad consequences of heroism are simultaneously subtle and coarse. Many people like the approval of their peers, and also like the satisfaction of knowing that their work has had a direct (even positive) effect on their team, the system they support, their company, and so on. So, there is a direct psychological link between stepping in to be The Hero fixing the problem and the approval one can get from fellow team members, the product development team, one’s manager, and so on. Both explicit and implicit incentives to repeat hero-like behavior can evolve. Perhaps company management comes to expect it; you kept the system going last time in this way, why aren’t you doing it this time? Worse than management in some ways, perhaps your <em>peers</em> come to expect it, particularly in positively oriented cultures like Google where peers can award each other small bonuses at the click of a button.
-->

英雄主义的不良后果同时是微妙而粗鲁的。许多人喜欢同行的认可，也喜欢知道他们的工作对他们的团队、他们支持的系统、他们的公司等产生了直接（甚至是积极）的影响的满足感。因此，介入成为解决问题的英雄与团队成员、产品开发团队、经理等的认可之间存在直接的心理联系。重复类似英雄行为的显性和隐性激励都可以演变。也许公司管理层开始期待它；上次你一直以这种方式运行系统，你为什么不这样做？在某些方面比管理更糟糕的是，也许您的 <em>同行</em> 会期待它，尤其是在像 Google 这样的积极导向的文化中，点击按钮可以互相奖励小奖金。

<!-- English original
But worse than that in turn, when a heroine steps up and fills a particular role, often out of hours or in demanding circumstances, this means they’re not doing work they’d otherwise been scheduled to do. Therefore, a replacement heroine is required to do the things that wouldn’t otherwise get done, and another in turn, and so on. Granted, a team often must make do with what it can, but a long-running production incident has definite physiological effects and <em>someone</em> has to pick up the slack. If this can’t be the directly affected team member, it’s someone else from the team, and so on. Not to mention the bad effect of modeling hero culture<sup><a id="ref-ch30fn22-marker"></a>[26](#ref-ch30fn22)</sup> to the rest of the team and seeing it being rewarded.
-->

但更糟糕的是，当一个女主角站起来担任特定角色时，通常是在工作时间之外或在苛刻的环境中，这意味着他们没有做原本计划做的工作。因此，需要一个替代的女主角来做那些原本不会完成的事情，而另一个依次做的事情，等等。诚然，团队通常必须尽其所能，但长期运行的生产事件具有明确的生理影响，<em>某人</em> 必须弥补不足。如果这不能是直接受影响的团队成员，那就是团队中的其他人，依此类推。更不用说向团队的其他成员塑造英雄文化<sup><a id="ref-ch30fn22-marker"></a>[26](#ref-ch30fn22)</sup>并看到它得到奖励的不良影响。

<!-- English original
Finally, it is worth noting that there can be a dichotomy in how we see ourselves versus how our value is perceived by others. As we just discussed, the profession takes on-call very seriously and tries to be good at it; yet, it is very, very rare to be promoted as a function of on-call performance. In 11 years at Google, I never saw it. It was difficult to be promoted if you were <em>bad</em> at on-call, but it was impossible if you were <em>good</em> at on-call and bad at other things. <a id="ref-idm45637748880392"></a>Alice Goldfuss talks about this in [her 2017 Monitorama talk](http://vimeo.com/221050366). The peculiarity of being rewarded in small ways for heroic behavior and yet being denied larger rewards as a consequence of that same behavior is unsettling.
-->

最后，值得注意的是，我们如何看待自己与他人如何看待我们的价值观可能存在二分法。正如我们刚才所讨论的，这个职业非常重视值班并试图擅长它；然而，作为值班性能的函数被推广是非常非常罕见的。在 Google 工作了 11 年，我从未见过它。如果你是很难晋升<em>坏</em>随叫随到，但如果你是不可能的<em>好</em>在值班和其他事情上都很糟糕。<a id="ref-idm45637748880392"></a>Alice Goldfuss 在[她的 2017 年 Monitorama 演讲](http://vimeo.com/221050366)。因同样的行为而以微小的方式获得奖励，但由于同样的行为而被拒绝的更大回报的特殊性是令人不安的。

<!-- English original
Yet, despite all of this, it is still seen in many quarters as a sign of weakness when someone dislikes on-call. Perhaps this is connected to our unwillingness to even think about alternatives to on-call, other than leaving the profession for a role without it.<a id="ref-idm45637748871800"></a><a id="ref-idm45637748870520"></a>
-->

然而，尽管如此，当有人不喜欢值班时，它在许多方面仍然被视为软弱的表现。也许这与我们甚至不愿考虑值班的替代方案有关，除了离开这个行业去一个没有它的角色。<a id="ref-idm45637748871800"></a><a id="ref-idm45637748870520"></a>

<!-- English original
<a id="ref-actual_solutions"></a>
-->

<a id="ref-actual_solutions"></a>

<!-- English original
## Actual Solutions
-->

## 实际解决方案

<!-- English original
<a id="ref-ch30.html7"></a>Summarizing everything up this point, the chain of argument is as follows.
-->

<a id="ref-ch30.html7"></a>总结这一点，论证链如下。

<!-- English original
If we accept the preceding facts—that on-call is used for many things, but primarily to cover the availability gap during software failures provoked by unknown-unknowns, and that humans are not in fact very good at it and it is bad for them to do it, it seems natural to ask if there’s anything else we can do.
-->

如果我们接受前面的事实——值班用于很多事情，但主要是为了弥补未知未知者引发的软件故障时的可用性差距，而且人类实际上并不擅长它，而且这样做对他们来说很不利，那么很自然地询问是否有我们能做的任何其他事情。

<!-- English original
Broadly speaking, we can try to make the existing situation better, or we can try to do something fundamentally new.
-->

从广义上讲，我们可以尝试使现有情况变得更好，或者我们可以尝试做一些根本性的新事物。

<!-- English original
For making the existing situation better, let us subdivide this into training, prioritization, accommodations, and improving on-the-job performance.
-->

为了使现有情况变得更好，让我们将其细分为培训、优先级、便利和提高在职绩效。

<!-- English original
<a id="ref-training-id00011"></a>
-->

<a id="ref-training-id00011"></a>

<!-- English original
### Training
-->

### 培训

<!-- English original
<a id="ref-idm45637748864584"></a><a id="ref-idm45637748861000"></a>Training is one of the worst problems, which is surprising given that it is also, in theory, one of the easiest to solve. Part of the reason for this is because of the vexed question about when in a career we might expect such training to take place. For example, there is, as far as I’m aware, no academic-level treatments of on-call in the course of any computer science degree anywhere.<sup><a id="ref-ch30fn23-marker"></a>[27](#ref-ch30fn23)</sup> Do please correct me if I’m wrong. So, people new to the sector often come to the on-call portion of a job completely unequipped to either support, critique, or modify the on-call situation they find when they get there. It is easy and very understandable to chafe at that responsibility and decide that the right thing to do is to (effectively) have others suffer. This does of course set up a lot of the bad relationships and contributes to incentive structures that end up making it worse for everyone. The good news is that there are multiple venues where best practices are discussed, so even if there is a dearth of publicly reshareable material—perhaps <em>Site Reliability Engineering</em>’s chapters on [on-call](https://landing.google.com/sre/book/chapters/being-on-call.html) and [troubleshooting](https://landing.google.com/sre/book/chapters/effective-troubleshooting.html) are a reasonable place to start, although PagerDuty’s [training materials](https://response.pagerduty.com/oncall/being_oncall/) perhaps assume less about what the reader knows—it’s still possible to improve. In any event, there are useful, widely available supports on how to do so.
-->

<a id="ref-idm45637748864584"></a><a id="ref-idm45637748861000"></a>培训是最糟糕的问题之一，这在理论上也是最容易解决的问题之一，这令人惊讶。部分原因是因为我们可能期望在职业生涯中何时进行此类培训的烦恼问题。例如，据我所知，在任何地方的任何计算机科学学位课程中都没有对值班的学术水平处理。<sup><a id="ref-ch30fn23-marker"></a>[27](#ref-ch30fn23)</sup> 如果我错了，请纠正我。因此，刚接触该行业的人经常会在完全没有能力支持、批评或修改他们到达那里时发现的值班情况的工作中接到电话部分。对这个责任感到恼火并决定正确的做法是（有效地）让他人受苦是很容易且非常容易理解的。这当然会建立许多不良关系，并有助于激励结构，最终使每个人的情况变得更糟。好消息是，有多个场所讨论了最佳实践，因此即使缺乏公开可再共享的材料——也许<em>SRE</em>的章节关于[值班](https://landing.google.com/sre/book/chapters/being-on-call.html)和 [故障排查](https://landing.google.com/sre/book/chapters/effective-troubleshooting.html)是一个合理的起点，尽管 PagerDuty 的[培训材料](https://response.pagerduty.com/oncall/being_oncall/)可能对读者所知道的假设较少——它仍然有可能改进。无论如何，有关于如何做到这一点的有用的、广泛可用的支持。

<!-- English original
<a id="ref-prioritization"></a>
-->

<a id="ref-prioritization"></a>

<!-- English original
### Prioritization
-->

### 优先级

<!-- English original
<a id="ref-ch30.html8"></a>But the larger part of improving is actually <em>wanting</em> to improve. That is firmly in the domain of culture, as Cindy Sridharan controversially but not unfairly pointed out.<sup><a id="ref-ch30fn24-marker"></a>[28](#ref-ch30fn24)</sup> In this context, a better culture would involve teaching product developers that actually, the way to have a better system while on call is not to sternly resist any attempts to be put on call, but instead to <em>prioritize</em> the fixes and engineering effort required to make it better when one <em>does</em> go on call. A piece of software that is improved in its operational characteristics is a universally better piece of software
-->

<a id="ref-ch30.html8"></a>但改进的大部分实际上是<em>想要</em>进行改进。这牢牢地属于文化领域，正如 Cindy Sridharan 有争议但并非不公平地指出的那样。<sup><a id="ref-ch30fn24-marker"></a>[28](#ref-ch30fn24)</sup> 在这种情况下，更好的文化将涉及到产品开发人员的教导，即拥有更好的系统的方法，而值班不是严厉地抵制任何试图进行值班的尝试，而是 <em>优先考虑</em> 实现它所需的修复和工程工作当一个 <em>确实</em> 进行值班时会更好。改进其操作特性的软件是一个普遍更好的软件

<!-- English original
> For some nonexhaustive arguments why, see [the SRE book’s chapter on automation](https://landing.google.com/sre/book/chapters/automation-at-google.html).
-->

> 有关一些非详尽的论据，请参见 [SRE 书的自动化一章](https://landing.google.com/sre/book/chapters/automation-at-google.html)。

<!-- English original
However, if a dichotomy emerges where product developers are the group most capable of improving a system’s behavior, and yet are the most insulated from when the behavior is bad, nothing good will result from this broken feedback loop. The business might happen to be successful, but it will always be paying a cost for decoupling that loop—whether it is in resource costs, staffing attrition costs, or agility costs—and fixing that eternal cost is, in a way, part of what SRE promises. A similar argument applies to postmortem follow-up actions.
-->

然而，如果出现了产品开发人员是最有能力改善系统行为的群体的二分法，但在行为不好的情况下却是最绝缘的，那么这个破碎的反馈循环不会带来任何好处。业务可能碰巧成功，但它总是要为脱钩而付出代价——无论是资源成本、人员流失成本还是敏捷性成本——而确定永恒成本在某种程度上是 SRE 承诺的一部分。类似的论点适用于事后复盘的后续行动。

<!-- English original
<a id="ref-accommodations"></a>
-->

<a id="ref-accommodations"></a>

<!-- English original
#### Accommodations
-->

#### 宿舍

<!-- English original
<a id="ref-idm45637748833432"></a><a id="ref-idm45637748842216"></a>Making accommodations for folks who are on call is also a key remediation. If more accommodations were made, on-call would inspire less fear, and more people would be able to do it. If more people were able to do it, the work would be spread across more people, which means more progress could be made. If more progress could be made, some time could be spent on operational clean-up work, and on-call would inspire less fear. A virtuous circle.
-->

<a id="ref-idm45637748833432"></a><a id="ref-idm45637748842216"></a>为值班的人提供住宿也是一种关键的补救措施。如果有更多的住宿，值班将减少恐惧，而更多的人将能够做到这一点。如果更多的人能够做到这一点，这项工作将分散在更多的人身上，这意味着可以取得更多进展。如果可以取得更多进展，可能会花一些时间在运营清理工作上，值班将减少恐惧。一个良性循环。

<!-- English original
Accommodations include but are not limited to: compensation for on-call work, particularly out of hours; reasonably flexible schedules so caregivers and others can move on-call work around (depending on how onerous the shift is, it can make even running the simplest of errands very hard); support for recovery and follow-up afterward; and mechanisms for those who are literally unable to do it to be excluded without backlash.
-->

住宿包括但不限于：值班工作的补偿，特别是 Out Of Hours；相当灵活的时间表，因此看护者和其他人可以移动随叫随到的工作（取决于转变的繁琐程度，它甚至可以使最简单的差事变得非常困难）；支持恢复和随访；以及那些实际上无法在没有强烈反对的情况下被排除的人的机制。

<!-- English original
<a id="ref-compensation-id00012"></a>
-->

<a id="ref-compensation-id00012"></a>

<!-- English original
#### Compensation
-->

#### 薪酬

<!-- English original
<a id="ref-idm45637748831160"></a><a id="ref-idm45637748839864"></a>Many people still work in roles for which there is no on-call compensation, or certainly no <em>formal</em> scheme. It is certainly immediately cheaper to run a company without one, but it is very much short-sighted. It is neither a good use of people’s lives nor morally correct. It’s also not even good for the business, despite short-term savings. <em>Instead, we should have a well-articulated industry-wide model</em>, or series of models so that each organization can pick the one that’s best for it, <em>and</em> the engineers working for it can pick and choose accordingly. A huge advantage of acknowledging the domain of human obligation in on-call (by providing supports for it) would be increasing the pool of people who elect to do it, with consequent benefit for team diversity, team members’ lives, and so on.
-->

<a id="ref-idm45637748831160"></a><a id="ref-idm45637748839864"></a>许多人仍然在没有随叫随到的补偿或肯定没有 <em>正式</em> 计划的角色中工作。在没有一家公司的情况下经营一家公司肯定会立即便宜，但它是非常短视的。它既不是对人们生活的好用，也不是道德上正确的。尽管短期节省了，但它甚至对业务也不利。<em>相反，我们应该有一个清晰的行业范围模型</em>，或者一系列模型，以便每个组织都可以选择最适合它的模型，<em>和</em> 为其工作的工程师可以相应地挑选和选择。在值班中承认人的义务领域的一个巨大优势（通过为它提供支持）将增加选择这样做的人的数量，从而对团队多样性、团队成员的生活等产生好处。

<!-- English original
<a id="ref-flexible_schedules"></a>
-->

<a id="ref-flexible_schedules"></a>

<!-- English original
#### Flexible schedules
-->

#### 灵活的时间表

<!-- English original
<a id="ref-idm45637748827064"></a><a id="ref-idm45637748829288"></a><a id="ref-idm45637748838152"></a>To enable flexible schedules, you should address the sources of inflexibility. Management might need to be convinced that performance will improve and hiring will be easier with more flexible schedules. Hours of coverage can vary, depending on when the statistical likelihood of outages happens. A formal Service-Level Agreement (SLA) helps immensely with not only Service-Level Objectives (SLO)–based alerting, which often lowers raw paging numbers, but even the act of negotiating one from where there was none before can help business owners to figure out that they don’t actually need to try (fruitlessly) for 100% availability. This in turn enables more flexible schedules.
-->

<a id="ref-idm45637748827064"></a><a id="ref-idm45637748829288"></a><a id="ref-idm45637748838152"></a>要启用灵活的时间表，您应该解决不灵活的来源。管理层可能需要确信绩效会提高，并且通过更灵活的时间表，招聘会更容易。覆盖时间可能会有所不同，具体取决于中断发生的统计可能性。正式的服务等级协议（SLA）不仅有助于基于服务等级目标（SLO）的告警，这通常会降低原始寻呼数量，甚至在以前没有的地方进行谈判的行为可以帮助企业主确定他们实际上并不需要尝试（无忧无虑地）100% 可用性。这反过来又实现了更灵活的时间表。

<!-- English original
<a id="ref-recovery_ch30"></a>
-->

<a id="ref-recovery_ch30"></a>

<!-- English original
#### Recovery
-->

#### 恢复

<!-- English original
<a id="ref-idm45637748812824"></a>Most on-call compensation schemes that I’ve seen focus on enabling compensation or time-off-in-lieu, but this does not necessarily happen immediately after a tiring shift. Companies could move to offering a morning off from the night before, after the activity during the shift had passed a certain threshold, outside of the terms of any time-off-in-lieu arrangement that might operate.
-->

<a id="ref-idm45637748812824"></a>我见过的大多数值班补偿计划都集中在支持补偿或休假时间，但这并不一定会在轮班后立即发生。在轮班期间的活动超过某个门槛后，公司可以在可能运营的任何时间安排的条款之外提供一个早晨的休息时间。

<!-- English original
<a id="ref-exclusion_backlash"></a>
-->

<a id="ref-exclusion_backlash"></a>

<!-- English original
#### Exclusion backlash
-->

#### 排除反弹

<!-- English original
<a id="ref-idm45637748815048"></a><a id="ref-idm45637748823416"></a><a id="ref-idm45637748822040"></a>Making sure people feel safe on your team—no matter what their attitude to on-call is or capability to do it—is mostly part of successful line management rather than company policy. But companies could signal in advance that they adopt a “opt-out of on-call without retaliation” policy, which would again help to attract more diversity in their workforce.<a id="ref-idm45637748817784"></a>
-->

<a id="ref-idm45637748815048"></a><a id="ref-idm45637748823416"></a><a id="ref-idm45637748822040"></a>确保人们对您的团队感到安全——无论他们对值班的态度或能力如何——主要是成功的线路管理而不是公司政策的一部分。但公司可以提前发出信号，他们采取“退出无报复”的政策，这将再次有助于吸引更多的劳动力多样性。<a id="ref-idm45637748817784"></a>

<!-- English original
<a id="ref-improving_on_the_job_performance"></a>
-->

<a id="ref-improving_on_the_job_performance"></a>

<!-- English original
### Improving On-the-Job Performance
-->

### 改善值班期间的表现

<!-- English original
<a id="ref-idm45637748818232"></a>On-the-job performance is in many ways the least important component of attacking the problem of on-call. For a start, it doesn’t actually advance the agenda of getting rid of it. Additionally, bad but passable on-call performance is unlikely to get you fired. If it did, an organization might well end up removing more people from an on-call rotation than are needed, resulting in an ever-increasing spiral until the subset of people left behind burn out and quit.
-->

<a id="ref-idm45637748818232"></a>在许多方面，在工作中的性能是攻击值班问题的最不重要的组成部分。首先，它实际上并没有推进摆脱它的议程。此外，糟糕但还可以的值班性能不太可能让您被解雇。如果是这样，一个组织最终可能会从呼叫轮换中移除更多的人，从而导致螺旋式不断增加，直到留下的一部分人精疲力竭并退出。

<!-- English original
Instead, typically speaking, what happens is that only the people who make egregious mistakes are let go, and what most management cares about is a good faith effort to solve a problem, not consistently low Mean Time to Recovery (MTTR) metrics in a Taylorist-style<sup><a id="ref-ch30fn25-marker"></a>[29](#ref-ch30fn25)</sup> scheme. Therefore, after the on-call person shows up and makes a good effort, there’s usually little enough incentive within the system itself to get better at it beyond not wanting to write yet another postmortem this week.
-->

相反，通常来说，只有犯了严重错误的人才会被解雇，大多数管理层关心的是解决问题的真诚努力，而不是始终如一地低平均恢复时间 (MTTR) 指标以泰勒式风格<sup><a id="ref-ch30fn25-marker"></a>[29](#ref-ch30fn25)</sup> 方案。因此，在值班人员出现并做出了很好的努力之后，系统本身通常没有足够的动力来更好地做到这一点，除了本周不想再写另一个事后复盘。

<!-- English original
Having said that, there are many techniques one can use to improve.
-->

话虽如此，有许多技术可以用来改进。

<!-- English original
<a id="ref-cognitive_hacks"></a>
-->

<a id="ref-cognitive_hacks"></a>

<!-- English original
#### Cognitive hacks
-->

#### 认知黑客

<!-- English original
<a id="ref-idm45637748808712"></a><a id="ref-idm45637748802344"></a>For a start, there are many cognitive “hacks” that can improve performance in on-call situations; for example, frowning can help us to feel less powerful, which in turn makes us less likely to “anchor” on specific scenarios to the exclusion of all else; reading John Allspaw’s materials on [blameless postmortems](https://codeascraft.com/2012/05/22/blameless-postmortems/) can also help to shake out assumptions about what is actually at fault when things go wrong in distributed systems, and helps to increase self-reflection, which is a crucial component of avoiding pure reactivity. As discussed earlier, reacting is a serious impediment to finding out complex truths, and there are no other types of truth in distributed systems.
-->

<a id="ref-idm45637748808712"></a><a id="ref-idm45637748802344"></a>首先，有许多认知“黑客”可以提高在呼叫情况下的表现；例如，皱眉可以帮助我们感觉不那么强大，这反过来又使我们不太可能“锚定”特定场景，排除所有其他因素；阅读 John Allspaw 在 [不指责的复盘](https://codeascraft.com/2012/05/22/blameless-postmortems/) 上的材料也可以帮助摆脱对分布式系统中出现问题时实际出错的假设，并有助于增加自我反射，这是避免纯反应性的关键组成部分。如前所述，反应是发现复杂真理的严重障碍，分布式系统中没有其他类型的真理。

<!-- English original
<a id="ref-idm45637748804472"></a><a id="ref-idm45637748796456"></a>Another potential hack is doing <em>pair on-call</em>; it has the very useful effect that when you need to explain yourself to someone else, having to articulate your idea often helps you figure out if you’re wrong, just by saying it. This is different from active/inactive primary/secondary shifts because it implies that the people are working closely together interactively during the shift. (This is most tractable during business hours and is hard to organize with small teams.) Aggressive hypothesizing, which is the technique of tossing out idea after idea about what’s going wrong, all as different as possible, can also be useful. This is particularly so when a number of things go wrong at the same time, due to the fact that increased stress narrows the mind. It also helps to correct for cognitive bias problems like anchoring. Finally, good discipline, such as always maintaining hand-off documents and following [a well-drilled incident management procedure](https://landing.google.com/sre/book/chapters/managing-incidents.html), is necessary to coping effectively with rapidly moving incidents; the “guide rails” provided by extensive drilling on a procedure helps you to react correctly in uncertain situations.<a id="ref-idm45637748797848"></a>
-->

<a id="ref-idm45637748804472"></a><a id="ref-idm45637748796456"></a>另一个潜在的黑客是做 <em>配对值班</em>；它具有非常有用的效果，当您需要向其他人解释自己时，必须表达您的想法通常可以帮助您确定是否错了，只需说出来即可。这与主动/不活跃的主要/次要转变不同，因为它意味着人们在轮班期间以互动方式紧密合作。（这在工作时间最容易处理，很难与小团队一起组织。）积极的假设，即一个又一个想法，一个人对出了什么问题，尽可能不同的想法，也可能是有用的。当许多事情同时出现问题时，尤其如此，因为压力增加会使头脑缩小。它还有助于纠正锚定等认知偏差问题。最后，良好的纪律，例如始终维护交接文件和遵循 [精心钻取的事件管理程序](https://landing.google.com/sre/book/chapters/managing-incidents.html)，对于有效应对快速移动的事件是必要的；大量钻孔提供的“导轨”可帮助您在不确定的情况下正确做出反应。<a id="ref-idm45637748797848"></a>

<!-- English original
<a id="ref-we_need_a_fundamental_change_in_approach"></a>
-->

<a id="ref-we_need_a_fundamental_change_in_approach"></a>

<!-- English original
## We Need a Fundamental Change in Approach
-->

## 我们需要从根本上改变方法

<!-- English original
<a id="ref-ch30.html9"></a>As useful as all of these practical recommendations are, there is something fundamentally unsatisfying with always chasing something you’ll never catch up with. A more interesting question, then, is what different things can we do to <em>fundamentally</em> change this situation?
-->

<a id="ref-ch30.html9"></a>尽管所有这些实用建议都很有用，但总是追逐你永远无法赶上的东西是从根本上不满意的。那么，一个更有趣的问题是，我们可以做些什么不同的事情<em>从根本上</em>改变这种情况？

<!-- English original
Of course, this depends on how you characterize the problem. Recall the central conflict at the heart of software systems: we know that they are deterministic,<sup><a id="ref-ch30fn26-marker"></a>[30](#ref-ch30fn26)</sup> yet they continually surprise us, in the worst of ways, in how their complexity and their behaviors interact to produce outages.
-->

当然，这取决于您如何描述问题。回想一下软件系统核心的核心冲突：我们知道它们是确定性的，<sup><a id="ref-ch30fn26-marker"></a>[30](#ref-ch30fn26)</sup> 然而，它们在最坏的方式上让我们感到惊讶，它们的复杂性和行为如何相互作用以产生中断。

<!-- English original
But how does that unreliability arise? A survey of Google outages in [<em>The Site Reliability Workbook</em>](http://shop.oreilly.com/product/0636920132448.do) suggests that binary and configuration pushes together constitute almost 70% of factors leading to an outage, with software itself and a failure in the development process turning up in almost 62% of root causes, and “complex system behaviors” being in only around 17% of postmortems. Remember these numbers, or at least the fact that analyzed outages have a structure to their causes.
-->

但这种不可靠性是如何产生的呢？[<em>网站可靠性工作簿</em>](http://shop.oreilly.com/product/0636920132448.do)中对 Google 中断的调查表明，二进制和配置的组合构成了导致中断的几乎 70%的因素，软件本身和开发过程中的失败几乎都出现了 62% 的根本原因和“复杂系统行为”仅占事后复盘的 17% 左右。记住这些数字，或者至少是分析中断有其原因的事实。

<!-- English original
At this point, let me introduce two positions that I refer to in the rest of this chapter; Strong-Anti-On-Call (SAOC) and Weak-Anti-On-Call (WAOC).
-->

至此，让我介绍本章其余部分中提到的两个立场；强抗值班 (SAOC) 和弱反值班 (WAOC)。

<!-- English original
<a id="ref-strong_anti_on_call"></a>
-->

<a id="ref-strong_anti_on_call"></a>

<!-- English original
### Strong-Anti-On-Call
-->

### 强反对值班立场

<!-- English original
<a id="ref-idm45637748779864"></a>Strong-Anti-On-Call (SAOC) runs as follows.
-->

<a id="ref-idm45637748779864"></a>强抗值班 (SAOC) 运行如下。

<!-- English original
Software systems are deterministic. We have two possible approaches to attacking the problem of outages. We can either remove the sources of the outages, or we can prevent outages from having a catastrophic effect. Because software systems are deterministic, if we remove all sources of outage, the system will not fail. (SAOC does not believe that doing <em>both</em> of these things is useful.)
-->

软件系统是确定性的。我们有两种可能的方法来解决中断问题。我们可以删除中断的来源，也可以防止中断产生灾难性的影响。因为软件系统是确定性的，如果我们删除所有中断源，系统就不会失败。（SAOC 不相信做 <em>这两件事</em> 是有用的。）

<!-- English original
Let us take a moment to recapitulate what the sources of unreliability are when constructing a software system. We can make a simple programming error, a typo, or equivalent. We can make a design error, constructing something that is guaranteed to go wrong. We can insulate ourselves from the environment incorrectly (libraries, dependencies, or simply parsing data incorrectly). We can treat remote dependencies incorrectly—for example, behaving as if they will always be reachable or will always return correct data.
-->

让我们花点时间回顾一下构建软件系统时不可靠的来源是什么。我们可以做一个简单的编程错误、一个错字或等价物。我们可能会犯一个设计错误，构建一些保证出错的东西。我们可能会错误地将自己与环境隔离（库、依赖项或只是错误地解析数据）。我们可能会错误地处理远程依赖关系——例如，表现得好像它们总是可访问或将始终返回正确的数据。

<!-- English original
As discussed earlier, the maddening thing about outages is that so many of them are entirely avoidable. The SAOC position involves preventing each of the identified sources of error in the list of categories in [“Underlying Assumptions Driving On-Call for Engineers”](#ref-underlying_assumptions_driving_on_call_fo) from manifesting in your system. Although there is too much to address in detail here, the good news is that many of the difficulties of change management are already well understood, and what we are trying to do is more successfully implement something that is already relatively well understood.
-->

如前所述，中断的令人抓狂的是，其中许多是完全可以避免的。SAOC 位置涉及防止 [“推动值班工程师值班”](#ref-underlying_assumptions_driving_on_call_fo) 在您的系统中出现的类别列表中的每个已识别的错误来源。虽然这里有太多要详细解决的问题，但好消息是变更管理的许多困难已经被很好地理解，我们正在尝试做的是更成功地实现已经相对较好的理解的事情。

<!-- English original
The bad news is that, if we keep getting it wrong, there might be a reason for that.
-->

坏消息是，如果我们一直弄错，可能是有原因的。

<!-- English original
However, to SAOC, this does not matter. We’ll get it right eventually. But we do have one hurdle to overcome first, which is the causes of outages that result from larger interactions, not necessarily system failures within the system itself or from simple “one-step” interactions, such as ingesting bad data.
-->

然而，对于 SAOC，这并不重要。我们最终会做对的。但我们确实有一个障碍首先要克服，这是由于较大的交互导致中断的原因，不一定是系统本身的系统故障，也不是简单的“一步”交互，例如摄入不良数据。

<!-- English original
So, we need to take the complexity out of our systems. Practically speaking, there are really only two known ways of doing that: building simple subcomponents with verified, known behavior, composed in deterministic ways; and running systems for a very long time to see where we were mistaken about their stability and then fixing those problems. Today, as an industry, we make it too easy to write unreliable software, by not consistently taking advantage of those two techniques and facilitating the fact that it’s still software engineers finding it easier to write code than read it that creates unreliable code.
-->

因此，我们需要消除系统的复杂性。实际上，实际上只有两种已知的方法：以确定的方式构建具有经过验证的已知行为的简单子组件；并运行系统很长时间，看看我们在哪里误解了它们的稳定性，然后解决了这些问题。今天，作为一个行业，我们很容易编写不可靠的软件，因为它没有始终如一地利用这两种技术，并促进了这样一个事实，即软件工程师发现编写代码比阅读代码更容易创建不可靠的代码。

<!-- English original
Instead, I argue we need to change the basic <em>layer</em> at which we build software. Today that is POSIX libc, win32, or the logical equivalent; in the future, particularly the distributed future, it must be at a higher level, and with more cross-cloud (or at least, cross-platform) features. To write a server, a product developer should pluck a well-known class off the shelf, with good monitoring, logging, crisis load handling, graceful degradation, and failure characteristics <em>for free</em> and <em>enabled by default</em>. It should be actively <em>difficult</em> to write something bad. Innovation long ago moved out of the platform layer, yet we pay so much for the right to rewrite from the ground up, and gain so little in return, it is difficult to understand why we tolerate it.
-->

相反，我认为我们需要改变基本<em>层</em>我们在其中构建软件。今天就是 POSIX libc、win32 或逻辑等价物；在未来，特别是分布式的未来，它必须处于更高的层次，并且具有更多的跨云（或至少，跨平台）的特征。要编写服务器，产品开发人员应将一个著名的类从架子中取出，具有良好的监控、日志记录、危机负载处理、优雅的退化和故障特性<em>免费</em>和<em>默认启用</em>。它应该积极<em>难</em>写坏事。创新很久以前就移出了平台层，但我们为从头开始改写的权利付出了这么多，而回报却如此之少，很难理解我们为什么容忍它。

<!-- English original
Simultaneously, we need better ways to insulate bad application layer logic from the rest of the platform; today, across the industry, such insulation is essentially infinitely gradated across the spectrum—from none at all, which is unfortunately common, to completely isolated, which is unfortunately uncommon. Again, this speaks to a preexisting toolkit that is easier to use than not.
-->

同时，我们需要更好的方法来将糟糕的应用层逻辑与平台的其余部分隔离开来；今天，在整个行业中，这种绝缘材料基本上是无限分级的——从根本没有，不幸的是，到完全孤立的，不幸的是并不常见。同样，这说明了一个比不使用更容易使用的预先存在的工具包。

<!-- English original
Thus, SAOC finds itself arguing for a methodical approach to eliminating sources of error and a toolkit approach, not because of resilience, but because of eliminating complexities of interaction. There are a number of weaknesses to this position, but one glaringly obvious one is that the methodical elimination is only ever going to happen after a software system is deployed; ideally, we would be reusing only pieces of software to which this elimination had already been applied. That argues for a toolkit approach again, except one in which the software components have already been “ground down” to deterministic subcomponents.
-->

因此，SAOC 发现自己在争论一种有条不紊的方法来消除误差来源和工具包方法，这不是因为弹性，而是因为消除了交互的复杂性。这个职位有许多弱点，但一个明显的是，有条不紊地消除只有在软件系统部署后才会发生；理想情况下，我们将仅重用已应用此消除的软件。这再次支持了一种工具包方法，除了一种软件组件已经“从基础”到确定性子组件的方法。

<!-- English original
<a id="ref-weak_anti_on_call"></a>
-->

<a id="ref-weak_anti_on_call"></a>

<!-- English original
### Weak-Anti-On-Call
-->

### 弱反对值班立场

<!-- English original
<a id="ref-idm45637748777848"></a>If you have come this far but do not agree that the strong case is either practical or worth striving for, allow me to convince you of a slightly weaker but still useful position.
-->

<a id="ref-idm45637748777848"></a>如果你已经走到了这一步，但不同意强有力的案例要么实用，要么值得努力，请允许我说服你一个稍微弱但仍然有用的位置。

<!-- English original
In this view of the world, you might indeed believe that software is deterministic, but you are convinced that we will never be able to react successfully and programmatically to unknown-unknowns and that interaction between arbitrarily complicated systems will always produce failure of some kind. We can still make progress on eliminating on-call, except we need to look at it in a different way.
-->

在这种世界观中，您可能确实相信软件是确定性的，但您确信我们永远无法成功地以编程方式对未知的未知数做出反应，并且任意复杂的系统之间的交互总是会产生某种类型的失败。我们仍然可以在消除值班方面取得进展，除非我们需要以不同的方式看待它。

<!-- English original
Unlike with SAOC, we are not trying to eliminate emergency medicine by replacing it with ward medicine. Instead, we are trying to implement <em>driverless trains</em>: systems for which we know we cannot control the environment completely, but we more or less have one useful reaction (stop the individual train, if not the entire system), and the question is to what extent we can stop the train and not imperil the system as a whole until the human driver arrives.
-->

与 SAOC 不同，我们并没有试图通过用 Ward Medicine 代替急诊药物。相反，我们试图实现<em>无人驾驶列车</em>：我们知道我们无法完全控制环境的系统，但我们或多或少有一个有用的反应（如果不是整个系统，如果不是整个系统，如果不是整个系统），问题是我们可以在多大程度上停止火车而不是在人类司机到达之前危及整个系统。

<!-- English original
This approach therefore relies not on attempting to prevent human intervention from occurring, but on delaying it until some notion of “business hours” arrives, or otherwise removing it from the domain of emergency medicine.
-->

因此，这种方法不依赖于试图阻止人类干预的发生，而是将其推迟到“营业时间”的某些概念到来，或者以其他方式将其从紧急医学领域中移除。

<!-- English original
In this view of the world, the most important thing to do is not to prevent outages, but to insulate the system against failure better. The strange thing is that this position actually looks quite similar to the previous one: we need the same thing, reusable standardized toolkit software, except instead of optimizing for complexity reduction, we optimize for the equivalent of driverless train failure: we automatically stop in the safest way possible, depending on what we can learn about the circumstances. It is interesting to consider how much thought a typical engineer puts into having a software system fail safely as opposed to making forward progress successfully. Failure cases are often disregarded in the hazy optimism of a favored editor, and there is every reason to suppose that we would be more successful at engineering resilience if this was more of a focus or, more important, if more guide rails were provided to do so.
-->

在这种世界观中，最重要的事情不是防止中断，而是更好地使系统免受故障。奇怪的是，这个位置实际上看起来与上一个非常相似：我们需要同样的东西，可重用的标准化工具包软件，除了不是优化降低复杂性，我们针对无人驾驶列车故障进行优化：我们自动以最安全的方式停止，这取决于我们可以了解的知识情况。有趣的是，一个典型的工程师在软件系统安全故障方面投入了多少思考，而不是成功地向前推进。失败的案例在受青睐的编辑的模糊乐观主义中经常被忽视，并且有充分的理由认为，如果这更集中，或者更重要的是，如果提供更多的导轨来做到这一点，我们将在工程弹性方面更成功。

<!-- English original
The details of safe failure would vary so much from domain to domain it is not efficient to talk about them here, but the key principle is again that the work performed should be amenable to partitioning such that components of the system that encounter fatal errors can be safely removed, with no significant impact on system capacity, or at least a limited one; enough to give the human operator a little leeway to deal with it in the office. Then it is a matter of scaling the system such that the failure domains meet this goal, and then you can avoid on-call, safe in the knowledge that you might be drastically over-dimensioned in hardware, but at least you won’t be paying attrition-related staff costs.
-->

安全故障的细节因领域而异，在这里谈论它们是不有效的，但关键的原则是，所执行的工作应该能够进行分区，以便可以安全地删除系统中遇到致命错误的组件，对系统容量没有重大影响，或者至少是有限的一；足以给人工操作员在办公室处理它的一点回旋余地。那么就是对系统进行缩放，使故障域达到这个目标，然后你可以避免在硬件上大幅度过度维度的情况下，安全地避免值班，但至少你不会支付与消耗相关的员工费用。

<!-- English original
<a id="ref-union_of_the_two"></a>
-->

<a id="ref-union_of_the_two"></a>

<!-- English original
### A Union of the Two
-->

### 两种立场的结合

<!-- English original
<a id="ref-idm45637748759288"></a>Yes, there is nothing to stop us combining the viewpoints of both approaches. In fact, even though the theoretical positions are quite different, you have already seen that both of them call for same remedies: in particular, standardized toolkits for the construction of software, albeit for different reasons.
-->

<a id="ref-idm45637748759288"></a>是的，没有什么可以阻止我们结合这两种方法的观点。事实上，尽管理论立场完全不同，但您已经看到它们都需要相同的补救措施：特别是用于构建软件的标准化工具包，尽管原因不同。

<!-- English original
It seems clear to me as, a result, that the industry needs put effort into making very reliable subcomponents, out of which most services could be composed; they might even be proved formally correct,<sup><a id="ref-ch30fn27-marker"></a>[31](#ref-ch30fn27)</sup> harking back to the cloud stack conversation outlined earlier. Yet I agree that it feels a little unrealistic to suggest this in a world where a startup can become wildly successful with some hacked-together Ruby that just happens to be a good product-market fit for a particular use case: today, what drives usage is the product-market fit, not the operability.
-->

对我来说，很明显，行业需要努力制造非常可靠的子组件，大多数服务都可以由这些组件组成；它们甚至可能被正式证明是正确的，<sup><a id="ref-ch30fn27-marker"></a>[31](#ref-ch30fn27)</sup> 回到前面概述的云堆栈对话。然而，我同意在一个初创公司可以通过一些被黑的 Ruby 恰好适合特定用例的产品市场的世界中取得巨大成功的建议感觉有点不切实际：今天，推动使用的是产品-市场的契合性，而不是可操作性。

<!-- English original
Furthermore, as long as a huge multinational corporation finds it cheaper to hire operations engineers to take pagers and reboot systems than to fix real problems with their software operability, there cannot be any real change. For real change, we must fix the problem at its point of origin: we must change how easy it is to write unreliable software. We must make it, if not impossible, then <em>actively hard</em> to write poorly operable software. Anything else will not lead to a fundamental change.
-->

此外，只要一家大型跨国公司发现聘请运营工程师来获取寻呼机和重新启动系统比解决其软件可操作性的实际问题更便宜，就不可能有任何真正的变化。对于真正的改变，我们必须在原点解决问题：我们必须改变编写不可靠的软件的容易程度。我们必须做到，如果不是不可能的话，那么 <em>积极地努力</em> 编写可操作性差的软件。其他任何事情都不会导致根本性的变化。

<!-- English original
The benefits of <em>standardization on a cloud stack</em> also play to the assumption of the SAOC position: it is way easier to methodically eliminate sources of error if you’re not rediscovering them separately inside your company each time. A single attack surface, inspected by many eyeballs, will surely converge more quickly than multiple attack surfaces inspected by fewer.<a id="ref-idm45637748754504"></a>
-->

<em>标准化在云堆栈</em> 上的好处也有助于假设 SAOC 位置：如果您没有每次在公司内部单独重新发现错误，那么有条不紊地消除错误的来源会更容易。由许多眼球检查的单个攻击面肯定会比检查较少的多个攻击面更快地收敛。<a id="ref-idm45637748754504"></a>

<!-- English original
<a id="ref-conclusion-id00013"></a>
-->

<a id="ref-conclusion-id00013"></a>

<!-- English original
## Conclusion
-->

## 小结

<!-- English original
To get rid of the scourge of on-call will require an industry-wide effort, given that what we are proposing is collaboration on toolkits explicitly designed to be rewritten as little as possible, yet used by as many people as possible.
-->

为了摆脱值班的祸害，需要在整个行业范围内做出努力，因为我们提出的是明确设计的工具包的协作，以尽可能少地重写，但尽可能多的人使用。

<!-- English original
But if we <em>did</em> do this, the benefits would be incalculable: an industry-wide set of architectures so stable they could be taught in schools; a consistent approach to layering business logic; a more welcoming environment for caregivers and minorities; a set of methodically applied best practices and consistent data processing across companies, never mind within teams in the same company, never mind within individuals in the same team!
-->

但是，如果我们 <em>确实</em> 这样做了，其好处将是无法估量的：一套行业范围的架构如此稳定，可以在学校教授；分层业务逻辑的一致方法；更适合照顾者和少数群体的环境；一组有条不紊地应用的最佳实践和跨公司的一致数据处理，更不用说在同一公司的团队中，更不用说在同一团队中的个人中了！

<!-- English original
It might sound impossible, but in essence is a task of convergence. As an industry and indeed in society, we have in the past converged on odder things: VHS, the x86 instruction set, and English come to mind, but there are surely more. Now the task is to push for it, because it would be of benefit to all, even if it is only us right now who see what the future could be.<a id="ref-idm45637748741448"></a><a id="ref-idm45637748744584"></a>
-->

这听起来可能是不可能的，但本质上是一项收敛的任务。作为一个行业，甚至在社会中，我们过去都集中在一些奇怪的事物上：VHS、x86 指令集和英语浮现在脑海中，但肯定还有更多。现在的任务是推动它，因为它对所有人都有好处，即使只有我们现在才看到未来会是什么。<a id="ref-idm45637748741448"></a><a id="ref-idm45637748744584"></a>

<!-- English original
<a id="ref-idm45637748743112"></a>
-->

<a id="ref-idm45637748743112"></a>

<!-- English original
## Contributor Bio
-->

## 贡献者经历

<!-- English original
Niall Richard Murphy has been working in internet infrastructure for over 20 years, and is currently Director of Software Engineering for Azure Production Infrastructure Engineering in Microsoft’s Dublin office. He is a company founder, an author, a photographer, and holds degrees in computer science and mathematics and poetry studies. He is the instigator, coauthor, and editor of <em>Site Reliability Engineering</em> and <em>The Site Reliability Workbook</em>.
-->

Niall Richard Murphy 在互联网基础设施领域工作了 20 多年，目前是 Microsoft 都柏林办公室的 Azure 生产基础设施工程软件工程总监。他是公司创始人、作家、摄影师，拥有计算机科学、数学和诗歌研究学位。他是<em>SRE</em>和<em>站点可靠性工作簿</em>的煽动者、合著者和编辑。

<!-- English original
## Notes
-->

## 注释

<!-- English original
<a id="ref-ch30fn1"></a><sup>[1](#ref-ch30fn1-marker)</sup> See, for example, [“How on-call and irregular scheduling harm the American workforce”](http://theconversation.com/how-on-call-and-irregular-scheduling-harm-the-american-workforce-46063) from The Conversation, or [“Why You Should End On-Call Scheduling and What to Do Instead”](https://wheniwork.com/blog/on-call-scheduling/) from When I Work, outlining the impact on income and family; the costs to the systems themselves are hard to estimate, but “friendly fire” in on-call situations is estimated to occur in over 1% of on-call shifts.
-->

<a id="ref-ch30fn1"></a><sup>[1](#ref-ch30fn1-marker)</sup> 例如，请参阅 [“值班和不定期安排如何损害美国劳动力”](http://theconversation.com/how-on-call-and-irregular-scheduling-harm-the-american-workforce-46063)，或 [“为什么您应该结束值班调度以及做什么来代替”](https://wheniwork.com/blog/on-call-scheduling/)，概述了对收入的影响和家人；系统本身的成本很难估计，但在值班情况下的“友好火灾”估计会发生在超过 1% 的值班班次中。

<!-- English original
<a id="ref-ch30fn2"></a><sup>[2](#ref-ch30fn2-marker)</sup> Bletchley Park and its complement of WRNS (Women’s Royal Naval Service) on-call operators.
-->

<a id="ref-ch30fn2"></a><sup>[2](#ref-ch30fn2-marker)</sup> Bletchley Park 及其补充的 WRNS（女子皇家海军服务） 值班运营商。

<!-- English original
<a id="ref-ch30fn3"></a><sup>[3](#ref-ch30fn3-marker)</sup> According to, for example, [Tom’s Hardware](http://www.tomshardware.com/reviews/upgrade-repair-pc,3000-2.html), around the Bletchley Park era, “in a large system, \[a vacuum tube\] failed every hour or so.”
-->

<a id="ref-ch30fn3"></a><sup>[3](#ref-ch30fn3-marker)</sup> 例如，在布莱切利公园时代，[Tom 的硬件](http://www.tomshardware.com/reviews/upgrade-repair-pc,3000-2.html)在大型系统中，“在一个大型系统中，\[真空管\]每小时左右就会发生故障。”

<!-- English original
<a id="ref-ch30fn4"></a><sup>[4](#ref-ch30fn4-marker)</sup> See, for example, [this MedicineNet article](https://www.medicinenet.com/script/main/art.asp?articlekey=39965) or [this free medical dictionary](https://medical-dictionary.thefreedictionary.com/on-call), making specific reference to being reachable in 30 minutes of being paged.
-->

<a id="ref-ch30fn4"></a><sup>[4](#ref-ch30fn4-marker)</sup> 例如，参见 [This MedicineNet 文章](https://www.medicinenet.com/script/main/art.asp?articlekey=39965) 或 [此免费医学词典](https://medical-dictionary.thefreedictionary.com/on-call)，特别提到在呼叫值班人员 30 分钟内可以访问。

<!-- English original
<a id="ref-ch30fn5"></a><sup>[5](#ref-ch30fn5-marker)</sup> “Accident &amp; Emergency” in the UK/Ireland; Emergency Room (ER) in the US.
-->

<a id="ref-ch30fn5"></a><sup>[5](#ref-ch30fn5-marker)</sup> 英国/爱尔兰的“事故和紧急情况”；美国的急诊室（ER）。

<!-- English original
<a id="ref-ch30fn6"></a><sup>[6](#ref-ch30fn6-marker)</sup> Note that doctors get a lot of automatic alerting as well, it’s just that it seems that a lot of it is very low quality; see, for example, [this Washington Post article](https://www.washingtonpost.com/national/health-science/doctors-are-overloaded-with-electronic-alerts-and-thats-bad-for-patients/2016/06/10/0cae6b4a-20fa-11e6-9e7f-57890b612299_story.html).
-->

<a id="ref-ch30fn6"></a><sup>[6](#ref-ch30fn6-marker)</sup> 请注意，医生也会收到很多自动告警，只是似乎很多质量都很低；例如，参见 [这篇《华盛顿邮报》文章](https://www.washingtonpost.com/national/health-science/doctors-are-overloaded-with-electronic-alerts-and-thats-bad-for-patients/2016/06/10/0cae6b4a-20fa-11e6-9e7f-57890b612299_story.html)。

<!-- English original
<a id="ref-ch30fn7"></a><sup>[7](#ref-ch30fn7-marker)</sup> See, for example, [this article](http://www.medicalprotection.org/ireland/new-doctor/volume-2-issue-1/surviving-on-call) from Medical Protection Ireland, emphasizing not eating junk food, paying bills in advance of a week of night-shift work, and double-checking calculations made during night shifts.
-->

<a id="ref-ch30fn7"></a><sup>[7](#ref-ch30fn7-marker)</sup> 例如，参见 [来自爱尔兰医疗保护局的这篇文章](http://www.medicalprotection.org/ireland/new-doctor/volume-2-issue-1/surviving-on-call)，强调不吃垃圾食品、在一周的夜班工作之前支付账单，以及在夜班期间进行的仔细检查计算。

<!-- English original
<a id="ref-ch30fn8"></a><sup>[8](#ref-ch30fn8-marker)</sup> For example, [this article](https://journals.lww.com/em-news/Fulltext/2013/03211/News__Beating_the_80_20_Rule_in_the_ED.1.aspx) claims that 5% of their ER admissions gave rise to 22% of their costs; [this piece](https://www.medscape.com/viewarticle/835473) argues more broadly that Pareto Principle–style effects are distributed throughout medicine; and [this article](https://citations.springer.com/item?doi=10.1007/s00228-014-1665-2) showed that adverse drug effects obeyed a Pareto Principle–like distribution across a sample of 700-plus cases.
-->

<a id="ref-ch30fn8"></a><sup>[8](#ref-ch30fn8-marker)</sup> 例如，[这篇文章](https://journals.lww.com/em-news/Fulltext/2013/03211/News__Beating_the_80_20_Rule_in_the_ED.1.aspx) 声称他们的 5% 的 ER 录取产生了 22% 的成本；[这篇](https://www.medscape.com/viewarticle/835473)更广泛地认为，帕累托原理风格的效应分布在整个医学中；[这篇](https://citations.springer.com/item?doi=10.1007/s00228-014-1665-2) 表明，药物的不良反应在 700 多例病例中服从了帕累托原理样的分布。

<!-- English original
<a id="ref-ch30fn9"></a><sup>[9](#ref-ch30fn9-marker)</sup> As best I can tell, this situation is unique to software: industries that deal with very complex hardware, such as airplanes, do have problems related to complexity, and uncover latent problems with particular revisions of sensors, and so on, but the nature of software being changed <em>all the time</em> is found, as far as I know, nowhere else.
-->

<a id="ref-ch30fn9"></a><sup>[9](#ref-ch30fn9-marker)</sup> 据我所知，这种情况是软件所特有的：处理非常复杂的硬件的行业，例如飞机，确实存在与复杂性相关的问题，并且发现了特定版本的传感器的潜在问题，但是软件的性质正在改变<em>据我所知，时间</em>没有其他地方。

<!-- English original
<a id="ref-ch30fn10"></a><sup>[10](#ref-ch30fn10-marker)</sup> On-call in the medical professional also serves as a triage function, which is partially outsourced to monitoring software in the SRE case.
-->

<a id="ref-ch30fn10"></a><sup>[10](#ref-ch30fn10-marker)</sup> 值班 in the Medical Professional 还用作分类功能，部分外包给 SRE 案例中的监控软件。

<!-- English original
<a id="ref-ch30fn11"></a><sup>[11](#ref-ch30fn11-marker)</sup> Leaving aside the considerable problems with persuading the public, this would be a good idea.
-->

<a id="ref-ch30fn11"></a><sup>[11](#ref-ch30fn11-marker)</sup> 撇开说服公众的相当大的问题不谈，这将是一个好主意。

<!-- English original
<a id="ref-ch30fn12"></a><sup>[12](#ref-ch30fn12-marker)</sup> This applies to operations engineers generally, and sometimes to product software engineers.
-->

<a id="ref-ch30fn12"></a><sup>[12](#ref-ch30fn12-marker)</sup> 这通常适用于运营工程师，有时也适用于产品软件工程师。

<!-- English original
<a id="ref-ch30fn13"></a><sup>[13](#ref-ch30fn13-marker)</sup> For the purposes of this footnote, I want to attack the notion that failure is unavoidable and that everything in computing is wobbly stacks built on soggy marshes of unpredictability. This is not the case. There are large classes of software systems that run without issue for years. In fact, we might propose (say) a Murphy’s First Law of Production: a system operating stably in production continues to operate stably in production unless acted on by an external force. This is true for many embedded systems, disconnected from the internet. It is not largely true for non-embedded, internet-connected systems. Complexity is surely part of the answer why, but there is something we are missing.
-->

<a id="ref-ch30fn13"></a><sup>[13](#ref-ch30fn13-marker)</sup> 出于这个脚注的目的，我想攻击失败是不可避免的，并且计算中的一切都是在不可预测的湿漉漉的沼泽上建立的摇摇晃晃的堆栈。情况并非如此。有大量软件系统运行多年没有问题。事实上，我们可能会提出（说）墨菲的第一条生产定律：除非受到外部力量的影响，否则在生产中稳定运行的系统继续在生产中稳定运行。这对于许多与互联网断开连接的嵌入式系统都是如此。对于非嵌入式互联网连接系统，这在很大程度上并非如此。复杂性肯定是答案的一部分，但我们缺少一些东西。

<!-- English original
<a id="ref-ch30fn14"></a><sup>[14](#ref-ch30fn14-marker)</sup> See [this definition](https://academic.oup.com/jxb/article/60/3/712/453685) of the phrase.
-->

<a id="ref-ch30fn14"></a><sup>[14](#ref-ch30fn14-marker)</sup> 见[这个定义](https://academic.oup.com/jxb/article/60/3/712/453685)的短语。

<!-- English original
<a id="ref-ch30fn15"></a><sup>[15](#ref-ch30fn15-marker)</sup> See, for example, [this wonderful article](http://www.leanessays.com/2017/11/the-cost-center-trap.html).
-->

<a id="ref-ch30fn15"></a><sup>[15](#ref-ch30fn15-marker)</sup> 例如，参见[这篇精彩的文章](http://www.leanessays.com/2017/11/the-cost-center-trap.html)。

<!-- English original
<a id="ref-ch30fn16"></a><sup>[16](#ref-ch30fn16-marker)</sup> See, for example, [this definition.](http://www.doublecloud.org/2010/11/what-lessons-you-can-learn-from-google-on-building-infrastructure/)
-->

<a id="ref-ch30fn16"></a><sup>[16](#ref-ch30fn16-marker)</sup> 例如，参见 [这个定义。](http://www.doublecloud.org/2010/11/what-lessons-you-can-learn-from-google-on-building-infrastructure/)

<!-- English original
<a id="ref-ch30fn17"></a><sup>[17](#ref-ch30fn17-marker)</sup> Note that I am being deliberately careful with my wording here. Canarying has limits: for example, you shouldn’t canary in a nontransactional environment in which each operation is “important” (as opposed to a simple retryable web query); an operation will irrevocably alter state (perhaps with some monetary value attached) and yet can’t be rolled back. You also can’t canary in an environment in which fractional traffic isn’t routable safely to a subset of processors. Running a canary fleet is more expensive, too, unless you’re cannibalizing your production serving capacity, which is problematic on its own, and, finally, your cloud/colo/etc. provider might not provide easy hooks for canarying. But I (carefully) don’t say, “canarying can solve everything.” I say, “It’s hard to think of a situation where you can’t canary to good effect.” Those are different statements, and I expect that canarying could solve a very wide array of problems that it doesn’t solve today, mostly because we put people on call rather than go to the time and expense of setting up a canarying infrastructure.
-->

<a id="ref-ch30fn17"></a><sup>[17](#ref-ch30fn17-marker)</sup> 请注意，我在这里故意小心我的措辞。Canary 部署有限制：例如，您不应该在每个操作都“重要”的非事务性环境中使用 Canary（而不是简单的可重试的 Web 查询）；一项操作将不可撤销地改变状态（可能带有一些货币价值），但无法回滚。在分数流量无法安全路由到部分处理器的环境中，您也无法使用 Canary。运行 Canary 车队也更昂贵，除非您正在蚕食您的生产服务能力，这本身就有问题，最后是您的云/COLO/等。提供商可能无法为 Canary 部署提供简单的钩子。但我（仔细地）不说，“Canary 部署可以解决所有问题。” 我说：“很难想出一个你不能用金丝雀做得很好的情况。” 这些是不同的陈述，我希望 Canary 部署可以解决它今天无法解决的一系列非常广泛的问题，主要是因为我们让人们值班而不是花时间和费用来建立 Canary 部署基础设施。

<!-- English original
<a id="ref-ch30fn18"></a><sup>[18](#ref-ch30fn18-marker)</sup> In this context, “ground” often equals POSIX libc, although it shouldn’t.
-->

<a id="ref-ch30fn18"></a><sup>[18](#ref-ch30fn18-marker)</sup> 在这种情况下，“地面”通常等于 POSIX libc，尽管它不应该。

<!-- English original
<a id="ref-ch30fn19"></a><sup>[19](#ref-ch30fn19-marker)</sup> See, for example, [this devopsdays talk](https://www.devopsdays.org/events/2017-oslo/program/hannah-foxwell/) by Hannah Foxwell.
-->

<a id="ref-ch30fn19"></a><sup>[19](#ref-ch30fn19-marker)</sup> 例如，参见 Hannah Foxwell 的 [This DevOpsdays Talk](https://www.devopsdays.org/events/2017-oslo/program/hannah-foxwell/)。

<!-- English original
<a id="ref-ch30fn20"></a><sup>[20](#ref-ch30fn20-marker)</sup> Poorly in comparison to what, is a valid question: here, I mean compared with a notional resolution that involves no mistakes or blind alleys, but does involve the usual delays in detection, starting analysis, and so on.
-->

<a id="ref-ch30fn20"></a><sup>[20](#ref-ch30fn20-marker)</sup> 与什么相比，这是一个有效的问题：在这里，我的意思是与不涉及错误或盲点的概念分辨率进行比较，但确实涉及检测、开始分析等中的通常延迟。

<!-- English original
<a id="ref-idm45637748911800"></a><sup>[21](#ref-idm45637748911800-marker)</sup> See, for example, Ray Panko’s site for [a comparison table](http://panko.shidler.hawaii.edu/HumanErr/Basic.htm).
-->

<a id="ref-idm45637748911800"></a><sup>[21](#ref-idm45637748911800-marker)</sup> 例如，参见 Ray Panko 的 [比较表](http://panko.shidler.hawaii.edu/HumanErr/Basic.htm) 的站点。

<!-- English original
<a id="ref-ch30fn21"></a><sup>[22](#ref-ch30fn21-marker)</sup> More shocking and yet also completely believable is a line item stating that failing to act correctly within 1 minute of an emergency situation developing has a probability of <em>90%</em>; see [this article](https://www.lifetime-reliability.com/cms/tutorials/reliability-engineering/human_error_rate_table_insights/) for more.
-->

<a id="ref-ch30fn21"></a><sup>[22](#ref-ch30fn21-marker)</sup> 更令人震惊但又完全可信的是一个项目，指出在紧急情况下未能正确采取行动的可能性为 <em>90%</em>；有关更多信息，请参阅 [这篇文章](https://www.lifetime-reliability.com/cms/tutorials/reliability-engineering/human_error_rate_table_insights/)。

<!-- English original
<a id="ref-idm45637748913384"></a><sup>[23](#ref-idm45637748913384-marker)</sup> Ashton Anderson, Jon Kleinberg, Sendhil Mullainathan, [“Assessing Human Error Against a Benchmark of Perfection”](https://www.microsoft.com/en-us/research/wp-content/uploads/2016/06/assessing-human-error.pdf).
-->

<a id="ref-idm45637748913384"></a><sup>[23](#ref-idm45637748913384-marker)</sup> Ashton Anderson、Jon Kleinberg、Sendhil Mullainathan，[“根据完美基准评估人为错误”](https://www.microsoft.com/en-us/research/wp-content/uploads/2016/06/assessing-human-error.pdf)。

<!-- English original
<a id="ref-idm45637748902280"></a><sup>[24](#ref-idm45637748902280-marker)</sup> See [this paper](https://www.sciencedaily.com/releases/2015/08/150804074052.htm) on on-call fatigue.
-->

<a id="ref-idm45637748902280"></a><sup>[24](#ref-idm45637748902280-marker)</sup> 参见 [关于值班疲劳的论文](https://www.sciencedaily.com/releases/2015/08/150804074052.htm)。

<!-- English original
<a id="ref-idm45637748901752"></a><sup>[25](#ref-idm45637748901752-marker)</sup> Mark O’Connell, [“Why We Sleep by Matthew Walker review – how more sleep can save your life”](https://www.theguardian.com/books/2017/sep/21/why-we-sleep-by-matthew-walker-review).
-->

<a id="ref-idm45637748901752"></a><sup>[25](#ref-idm45637748901752-marker)</sup> Mark O’Connell，[“为什么我们睡觉，作者 Matthew Walker 评论——更多的睡眠可以挽救你的生命”](https://www.theguardian.com/books/2017/sep/21/why-we-sleep-by-matthew-walker-review)。

<!-- English original
<a id="ref-ch30fn22"></a><sup>[26](#ref-ch30fn22-marker)</sup> See, for example, [Emily Gorcenski’s talk](https://www.usenix.org/conference/srecon17europe/program/presentation/gorcenski) at SRECon Europe 2017.
-->

<a id="ref-ch30fn22"></a><sup>[26](#ref-ch30fn22-marker)</sup> 例如，参见 SRECON 2017 上的 [Emily Gorcenski 的演讲](https://www.usenix.org/conference/srecon17europe/program/presentation/gorcenski)。

<!-- English original
<a id="ref-ch30fn23"></a><sup>[27](#ref-ch30fn23-marker)</sup> In contrast with medicine, as discussed earlier.
-->

<a id="ref-ch30fn23"></a><sup>[27](#ref-ch30fn23-marker)</sup> 与医学相反，如前所述。

<!-- English original
<a id="ref-ch30fn24"></a><sup>[28](#ref-ch30fn24-marker)</sup> Cindy Sridharan, [“On-call doesn’t have to suck”](https://medium.com/@copyconstruct/on-call-b0bd8c5ea4e0), Medium.com.
-->

<a id="ref-ch30fn24"></a><sup>[28](#ref-ch30fn24-marker)</sup> Cindy Sridharan，[“值班不必吸”](https://medium.com/@copyconstruct/on-call-b0bd8c5ea4e0)，medium.com。

<!-- English original
<a id="ref-ch30fn25"></a><sup>[29](#ref-ch30fn25-marker)</sup> Frederick Taylor was a scientific management theorist who introduced the all-too-successful idea of dehumanizing people in work situations by closely managing metrics.
-->

<a id="ref-ch30fn25"></a><sup>[29](#ref-ch30fn25-marker)</sup> Frederick Taylor是一位科学管理理论家，他引入了通过密切管理指标来使工作环境中的人失去人性的非常成功的想法。

<!-- English original
<a id="ref-ch30fn26"></a><sup>[30](#ref-ch30fn26-marker)</sup> So they keep saying, anyway.
-->

<a id="ref-ch30fn26"></a><sup>[30](#ref-ch30fn26-marker)</sup> 所以他们一直在说，无论如何。

<!-- English original
<a id="ref-ch30fn27"></a><sup>[31](#ref-ch30fn27-marker)</sup> This is not as ridiculous as you might think; for example, [AWS uses formal methods](http://lamport.azurewebsites.net/tla/formal-methods-amazon.pdf).
-->

<a id="ref-ch30fn27"></a><sup>[31](#ref-ch30fn27-marker)</sup> 这并不像你想象的那么荒谬。例如，[AWS 使用形式方法](http://lamport.azurewebsites.net/tla/formal-methods-amazon.pdf)。
