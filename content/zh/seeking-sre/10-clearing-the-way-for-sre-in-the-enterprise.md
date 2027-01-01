{
  "title": "第 10 章　为 SRE 在企业落地扫清障碍",
  "heading": "第 10 章　为 SRE 在企业落地扫清障碍",
  "weight": 16,
  "translationKey": "seeking-sre/10-clearing-the-way-for-sre-in-the-enterprise",
  "source": "https://learning.oreilly.com/library/view/seeking-sre/9781491978856/ch10.html",
  "previous": "09-from-sysadmin-to-sre-in-8-963-words",
  "following": "11-sre-patterns-loved-by-devops-people-everywhere"
}

> **机器翻译**：本页为机器翻译初稿，部分内容已校订。

<!-- English original
# Chapter 10. Clearing the Way for SRE in the Enterprise
-->

<!-- English original
<a id="ref-clearing_the_way_for_sre_in_the_enterpris"></a>
-->

<a id="ref-clearing_the_way_for_sre_in_the_enterpris"></a>

<!-- English original
<em>Damon Edwards, Rundeck, Inc.</em>
-->

<em>Damon Edwards，Rundeck，Inc。</em>

<!-- English original
<a id="ref-ch10.html0"></a><a id="ref-ch10.html1"></a>“Sounds great, but how would that ever work here?”
-->

<a id="ref-ch10.html0"></a><a id="ref-ch10.html1"></a>“听起来很棒，但这怎么会在这里工作？”

<!-- English original
Do you work in a medium- to large-sized enterprise? Did this question cross your mind while reading this book? Know that you are not alone.
-->

您是否在中大型企业工作？在阅读这本书时，你是否想到了这个问题？知道你并不孤单。

<!-- English original
Changing how an organization does its operations is difficult at any scale. However, it is in the enterprise where the challenges and roadblocks to change will often seem like insurmountable mountains.
-->

在任何规模上改变一个组织的运营方式都是困难的。然而，在企业中，改变的挑战和障碍往往看起来像是无法逾越的山脉。

<!-- English original
<em>Change your tools?</em> Complicated, but doable at any size.
-->

<em>更改您的工具？</em> 复杂，但任何尺寸都可行。

<!-- English original
<em>Teach individuals new skills?</em> Difficult, slow work, but there are known paths for everyone to follow.
-->

<em>教个人新技能？</em> 困难、缓慢的工作，但每个人都有已知的道路。

<!-- English original
<em>Fundamentally change how your organization works?</em> This is where you hit that metaphorical mountain in all but the smallest of organizations.
-->

<em>从根本上改变您的组织的运作方式？</em> 这是您在除最小的组织之外的所有组织中遇到的隐喻山峰的地方。

<!-- English original
Fear not, moving from a classic enterprise operations model to an SRE model is doable. Companies are doing it right now as you read this book.
-->

不要害怕，从经典的企业运营模型转向 SRE 模型是可行的。当您阅读这本书时，公司正在这样做。

<!-- English original
This chapter is for enterprise leaders who are seeking to transform their traditional operations organizations to SRE. You will learn how to identify and clear the obstacles that, if left unaddressed, would otherwise undermine your SRE transformation.
-->

本章适用于寻求将其传统运营组织转变为 SRE 的企业领导者。您将学习如何识别和清除如果不加以解决的障碍，否则将破坏您的 SRE 转型。

<!-- English original
This chapter comes from a compilation of knowledge gained while working with large enterprises to transform their operations organizations. These folks have taken the uncharted path to SRE so that your journey might be easier.
-->

本章来自与大型企业合作以转变其运营组织时获得的知识汇编。这些人走上了 SRE 的未知道路，以便您的旅程更轻松。

<!-- English original
First, I will examine the systemic forces that will be standing in your way. Second, I will highlight techniques for clearing those obstacles so that you can start and sustain your SRE transformation.
-->

首先，我将检查阻碍你的系统性力量。其次，我将强调清除这些障碍的技术，以便您可以开始和维持您的 SRE 转型。

<!-- English original
How should you measure success? Improved reliability, improved MTTD/MTTR,<sup><a id="ref-ch10fn1-marker"></a>[1](#ref-ch10fn1)</sup> improved organizational agility, and fulfilled effective colleagues. What is failure? Ending up with some new “SRE” job titles, but not much else changing.
-->

你应该如何衡量成功？提高了可靠性，改进了 MTTD/MTTR，<sup><a id="ref-ch10fn1-marker"></a>[1](#ref-ch10fn1)</sup> 提高了组织的敏捷性，并满足了有效的同事。什么是失败？最终获得了一些新的“SRE”职位，但没有太多改变。

<!-- English original
<a id="ref-toilcomma_the_enemy_of_sre"></a>
-->

<a id="ref-toilcomma_the_enemy_of_sre"></a>

<!-- English original
## Toil, the Enemy of SRE
-->

## 琐碎事务：SRE 的大敌

<!-- English original
<a id="ref-ch10.html2"></a><a id="ref-ch10.html3"></a>Toil is the hidden villain in the journey to SRE. In organizations that have already internalized the SRE way of working, spotting and eliminating toil is a natural reflex. In organizations that are coming from a traditional operations culture, spotting and eliminating toil is a organization-wide skill that often needs to be learned.
-->

<a id="ref-ch10.html2"></a><a id="ref-ch10.html3"></a>在引入 SRE 的过程中，琐碎事务往往是个不易察觉的障碍。已经形成 SRE 工作方式的组织，会自然而然地识别和消除琐碎事务。对沿用传统运维文化的组织来说，这是一项需要整个组织学习的能力。

<!-- English original
<a id="ref-idm45637753955256"></a><a id="ref-idm45637753961000"></a>What is toil? [Vivek Rau from Google](https://landing.google.com/sre/book/chapters/eliminating-toil.html) articulates this answer well: “Toil is the kind of work tied to running a production service that tends to be manual, repetitive, automatable, tactical, devoid of enduring value, and that scales linearly as a service grows.” The more of these attributes a task has, the more certain you can be that the task should be classified as toil.
-->

<a id="ref-idm45637753955256"></a><a id="ref-idm45637753961000"></a>什么是琐碎事务？[Google 的 Vivek Rau](https://landing.google.com/sre/book/chapters/eliminating-toil.html) 概括得很好：“琐碎事务是为运行生产服务而做的工作。它通常需要手工完成、反复发生、可以自动化，只解决眼前问题，无法带来持久价值，而且工作量会随着服务规模线性增长。”一项任务符合的特征越多，就越有把握将它归为琐碎事务。

<!-- English original
Being classified as toil doesn’t mean that a task is frivolous or unnecessary. On the contrary, most organizations would grind to a halt if the toil didn’t get done. The value of toil is often a point of confusion among traditional enterprise operations teams. To some, manual intervention in the running of services <em>is</em> their job description.
-->

被归类为琐碎事务并不意味着一项任务是轻浮或不必要的。相反，如果琐碎事务没有完成，大多数组织都会停下来。琐碎事务的价值往往是传统企业运营团队的一个混淆点。对某些人来说，人工干预服务运行 <em>是他们的工作描述</em>。

<!-- English original
Just because a task is necessary to deliver value to a customer, that doesn’t necessarily mean that it is <em>value-adding</em> work. For people who are familiar with Lean manufacturing principles, this isn’t dissimilar to Type 1 Muda<sup><a id="ref-ch10fn2-marker"></a>[2](#ref-ch10fn2)</sup> (necessary, nonvalue adding tasks). Toil can be necessary at times, but it doesn’t add enduring value (i.e., a change in the perception of value by customers or the business).
-->

仅仅因为一项任务是为客户传递价值所必需的，这并不一定意味着它是 <em>增值</em> 的工作。对于熟悉精益制造原则的人来说，这与 1 型 Muda<sup><a id="ref-ch10fn2-marker"></a>[2](#ref-ch10fn2)</sup>（必要的、非增值任务）没有什么不同。琐碎事务有时可能是必要的，但它不会增加持久的价值（即，客户或企业对价值的看法的变化）。

<!-- English original
<a id="ref-ch10.html4"></a>Instead of your SREs spending their time on non-value-adding toil, you want them spending as much of their time as possible on value-adding engineering work. Also pulling from Vivek Rau’s helpful definitions, engineering work can be defined as the creative and innovative work that requires human judgment, has enduring value, and can be leveraged by others (see [Table 10-1](#ref-comparing_characteristics_of_toil_and_eng)).
-->

<a id="ref-ch10.html4"></a>您希望他们将尽可能多的时间花在非增值工程上，而不是您的 SRE 花时间在非增值琐碎事务上。同样从 Vivek Rau 的有用定义中提取，工程工作可以被定义为需要人类判断、具有持久价值并且可以被其他人利用的创造性和创新性工作（参见 [表 10-1](#ref-comparing_characteristics_of_toil_and_eng)）。

<!-- English original
<table id="ref-comparing_characteristics_of_toil_and_eng">
<caption><span>Table 10-1. </span>Comparing characteristics of toil and engineering work</caption>
<thead>
<tr>
<th><strong>Toil</strong></th>
<th><strong>Engineering work</strong></th>
</tr>
</thead>
<tbody>
<tr>
<td>Lacks enduring value</td>
<td>Builds enduring value</td>
</tr>
<tr>
<td>Rote, repetitive</td>
<td>Creative, iterative</td>
</tr>
<tr>
<td>Tactical</td>
<td>Strategic</td>
</tr>
<tr>
<td>Increases with scale</td>
<td>Enables scaling</td>
</tr>
<tr>
<td>Can be automated</td>
<td>Requires human creativity</td>
</tr>
</tbody>
</table>
-->

<table id="ref-comparing_characteristics_of_toil_and_eng">
<caption><span>表 10-1　</span>琐碎事务和工程工作的特性比较</caption>
<thead>
<tr>
<th><strong>琐碎事务</strong></th>
<th><strong>工程工作</strong></th>
</tr>
</thead>
<tbody>
<tr>
<td>缺乏持久的价值</td>
<td>建立持久的价值</td>
</tr>
<tr>
<td>死记硬背，重复</td>
<td>创意，迭代</td>
</tr>
<tr>
<td>战术</td>
<td>战略</td>
</tr>
<tr>
<td>随规模增加</td>
<td>启用缩放</td>
</tr>
<tr>
<td>可以自动化</td>
<td>需要人类的创造力</td>
</tr>
</tbody>
</table>

<!-- English original
Working in an organization with a high ratio of engineering work–to-toil feels like, metaphorically speaking, everyone is swimming toward a goal. Working in an organization with a low ratio of engineering work–to-toil feels more like you are treading water, at best, or sinking, at worst.
-->

在一个工程工作与琐碎事务比例较高的组织中工作感觉就像，比喻地说，每个人都在朝着目标游去。在一个工程工作与琐碎事务比例较低的组织中工作感觉更像是你在踩水，或者在最坏的情况下沉没。

<!-- English original
A goal of “no toil” sounds nice in theory but, in reality, that isn’t attainable in an ongoing business. Technology organizations are always in flux, and new developments (expected or unexpected) will almost always cause toil.
-->

理论上，“No 琐碎事务”的目标听起来不错，但实际上，这在正在进行的业务中是无法实现的。技术组织总是在不断变化，新的发展（预期或意外）几乎总是会导致琐碎事务。

<!-- English original
The best we can hope for is to be effective at reducing toil and keeping toil at a manageable level across the organization. Toil will come from things you already know about but just don’t have the time or budget to automate initially (e.g., semimanual deployments, schema updates/rollbacks, changing storage quotas, network changes, user adds, adding capacity, DNS changes, and service failover). Toil will also come from any number of the unforeseen conditions that can cause incidents requiring manual intervention (e.g., restarts, diagnostics, performance checks, and changing config settings).
-->

我们所希望的最好的办法是有效地减少琐碎事务并将琐碎事务保持在整个组织的可管理级别。琐碎事务将来自您已经知道但没有时间或预算来自动化的事情（例如，半手动部署、模式更新/回滚、更改存储配额、网络更改、用户添加、添加容量、DNS 更改和服务故障转移）。琐碎事务还将来自任何数量的不可预见的情况，这些情况可能会导致需要手动干预的事件（例如，重新启动、诊断、性能检查和更改配置设置）。

<!-- English original
Toil might seem innocuous in small amounts. Concern over individual incidents of toil is often dismissed with a response like “There’s nothing wrong with a little busy work.” However, when left unchecked, toil can quickly accumulate to levels that are toxic to both the individual and the organization.
-->

琐碎事务在少量的情况下可能看起来无害。对琐碎事务的个别事件的担忧经常被忽略，例如“有点忙碌的工作没有错”。然而，如果不加以控制，琐碎事务会迅速积累到对个人和组织都有毒的水平。

<!-- English original
For the individual, high levels of toil lead to the following:
-->

对于个体，高水平的琐碎事务会导致以下因素：

<!-- English original
- Discontent and a lack of feeling of accomplishment
- Burnout
- More errors, leading to time-consuming rework to fix
- No time to learn new skills
- Career stagnation (hurt by a lack of opportunity to deliver value-adding projects)
-->

- 不满和缺乏成就感
- 倦怠
- 更多错误，导致耗时的返工修复
- 没有时间学习新技能
- 职业停滞（因缺乏交付增值项目的机会而受到伤害）

<!-- English original
For the organization, high levels of toil lead to the following:
-->

对于本组织而言，高水平的琐碎事务会导致以下问题：

<!-- English original
- Constant shortages of team capacity
- Excessive operational support costs
- Inability to make progress on strategic initiatives (the “everybody is busy, but nothing is getting done” syndrome)
- Inability to retain top talent (and acquire top talent after word gets out about how the organization functions)
-->

- 团队能力持续短缺
- 过高的运营支持成本
- 无法在战略举措上取得进展（“每个人都很忙，但什么都没有完成”综合症）
- 无法留住顶尖人才（并在消息传出后获得顶尖人才有关组织的运作方式）

<!-- English original
One of the most dangerous aspects of toil is that it requires engineering work to eliminate it. Think about the last deluge of manual, repetitive tasks you experienced. Doing those tasks doesn’t prevent the next batch from appearing.
-->

琐碎事务最危险的方面之一是它需要工程工作来消除它。想想你经历的手动、重复的任务的最后一次泛滥。执行这些任务并不能阻止下一批出现。

<!-- English original
Reducing toil requires engineering time to either build supporting automation to automate away the need for manual intervention or enhance the system to alleviate the need for the intervention in the first place.
-->

减少琐碎事务需要工程时间来构建支持自动化以自动化手动干预的需要，或者增强系统以首先减少对干预的需求。

<!-- English original
Engineering work needed to reduce toil will typically be a choice of creating external automation (i.e., scripts and automation tools outside of the service), creating internal automation (i.e., automation delivered as part of the service), or enhancing the service to not require maintenance intervention.
-->

减少琐碎事务所需的工程工作通常是创建外部自动化（即服务外部的脚本和自动化工具）、创建内部自动化（即作为服务的一部分交付的自动化）或增强服务以无需维护干预的选择。

<!-- English original
Toil eats up the time needed to do the engineering work that will prevent future toil. If you aren’t careful, the level of toil in an organization can increase past a point where the organization won’t have the capacity needed to stop it. If aligned with the technical debt metaphor, this would be “engineering bankruptcy,” as illustrated in [Figure 10-1](#ref-excessive_toil_consumes_a_teamapostrophes).
-->

琐碎事务占用了完成工程工作所需的时间，以防止未来的琐碎事务。如果您不小心，组织中的琐碎事务水平可能会增加到组织无法阻止它所需的能力的点。如果与技术债务隐喻保持一致，这将是“工程破产”，如 [图 10-1](#ref-excessive_toil_consumes_a_teamapostrophes) 所示。

<!-- English original
<a id="ref-excessive_toil_consumes_a_teamapostrophes"></a>
-->

<a id="ref-excessive_toil_consumes_a_teamapostrophes"></a>

<!-- English original
![Excessive toil consumes a team’s capacity to perform engineering work to both improve the business and reduce toil.](assets/ssre_1001.png)
-->

![过度的琐碎事务会消耗团队执行工程工作的能力，以改善业务并减少琐碎事务。](assets/ssre_1001.png)

<!-- English original
<em>Figure 10-1. Excessive toil consumes a team’s capacity to perform engineering work to both improve the business and reduce toil</em>
-->

<em>图 10-1　过多的琐碎事务消耗了团队执行工程工作的能力，以改善业务并减少琐碎事务</em>

<!-- English original
The SRE model of working—and all of the benefits that come with it—depends on teams having ample capacity for engineering work. If toil eats up that capacity, the SRE model can’t be launched or sustained. An SRE perpetually buried under toil isn’t an SRE, just a traditional long-suffering SysAdmin with a new title<a id="ref-idm45637753919560"></a>.<a id="ref-idm45637753919832"></a><a id="ref-idm45637753917240"></a>
-->

SRE 的工作模式——以及随之而来的所有好处——取决于拥有充足工程工作能力的团队。如果琐碎事务消耗了这种容量，SRE 模型就无法启动或持续。SRE 永远埋在琐碎事务下不是 SRE，只是一个具有新头衔的传统长期受苦的系统管理员<a id="ref-idm45637753919560"></a>。<a id="ref-idm45637753919832"></a><a id="ref-idm45637753917240"></a>

<!-- English original
<a id="ref-toil_in_the_enterprise"></a>
-->

<a id="ref-toil_in_the_enterprise"></a>

<!-- English original
## Toil in the Enterprise
-->

## 企业中的琐碎事务

<!-- English original
<a id="ref-idm45637753912152"></a>Enterprises are fertile ground for toil. First, when it comes to the concept of toil, legacy operations management philosophies were either blind (“Everybody looks busy. Great efficiency!”) or indifferent (“Why are you complaining about these headaches? I pay you to have headaches.”). Second, the high level of organizational complexity found in an enterprise creates toil and gets in the way of efforts to reduce it.
-->

<a id="ref-idm45637753912152"></a>企业是琐碎事务的沃土。首先，当谈到琐碎事务的概念时，传统运营管理理念要么是盲目的（“每个人看起来都很忙。效率很高！”）或冷漠（“你为什么抱怨这些头痛？我付钱让你头疼。”）。其次，企业中发现的高度组织复杂性会造成琐碎事务并妨碍减少工作的努力。

<!-- English original
For this discussion, let’s define an “enterprise” as any company that has had the historical success needed to accumulate a significant amount of legacy (culture, organization, process, and technology).
-->

对于本次讨论，让我们将“企业”定义为任何拥有积累大量遗产（文化、组织、流程和技术）所需的历史成功的公司。

<!-- English original
Enterprises have a distinct “look.” From a business perspective, you’ll find multiple business lines, each born or acquired during different eras that had unique context and underlying assumptions. From a technology perspective, you’ll find multiple generations of platforms and tools—some brand new, some old and evolving, some orphaned—that all need to hang together to provide services to customers.
-->

企业有独特的“外观”。从业务角度来看，您会发现多个业务线，每个业务线在不同时代都有独特的背景和基本假设。从技术的角度来看，您会发现多代平台和工具——一些全新的、一些旧的和不断进化的、一些孤立的——它们都需要团结在一起，为客户提供服务。

<!-- English original
It is good to keep in mind that nothing in an enterprise lives in isolation. What you are working on is dependent on others. What others are working on is dependent on you. In classic architectures, these dependencies are fixed and obvious. In modern architectures, these dependencies are often dynamic and abstracted away, but still exist. At the human level, incentives, budgets, policies, beliefs, and cultural norms are all intertwined across the various ends of an enterprise.
-->

记住企业中没有任何东西是孤立的，这是很好的。你正在做的事情取决于他人。其他人在做什么取决于你。在经典架构中，这些依赖是固定的和明显的。在现代建筑中，这些依赖通常是动态的和抽象的，但仍然存在。在人的层面上，企业的各个方面都交织在一起，激励、预算、政策、信仰和文化规范都交织在一起。

<!-- English original
This interconnectedness makes eliminating toil significantly more challenging in the enterprise. The toil of your team’s own making can be eliminated with straightforward engineering work. But what about all of the toil that is due to conditions or systems that exist in other parts of the organization? Eliminating it is out of a team’s control unless that team can effect solutions across organizational boundaries, which anyone with enterprise experience knows is no trivial feat.
-->

这种互连性使得在企业中消除琐碎事务更具挑战性。通过简单的工程工作可以消除您团队自己制造的琐碎事务。但是，由于组织其他部分存在的条件或系统，所有的琐碎事务呢？除非该团队能够跨组织边界实施解决方案，否则消除它是团队无法控制的，任何有企业经验的人都知道这绝非易事。

<!-- English original
Toil that is partially, or wholly, out of a team’s control is especially dangerous. It pushes the team closer to that bankruptcy threshold at which toil crowds out all engineering work. This is a common cause of the antipattern where SysAdmin teams are rebranded “SRE teams,” but the lack of engineering blocks transformation beyond the new name.
-->

部分或全部不受团队控制的琐碎事务尤其危险。它使团队更接近破产门槛，琐碎事务将所有工程工作赶出。这是系统管理员团队重新命名为“SRE 团队”的反模式的常见原因，但缺乏工程阻碍了新名称之外的转型。

<!-- English original
<a id="ref-siloscomma_queuescomma_and_tickets"></a>
-->

<a id="ref-siloscomma_queuescomma_and_tickets"></a>

<!-- English original
## Silos, Queues, and Tickets
-->

## 部门壁垒、队列和工单

<!-- English original
<a id="ref-ch10.html5"></a>After you’ve established that excessive toil will prevent an enterprise from shifting to an SRE model, it logically follows that you are going to have to work across organizational boundaries in order to effectively contain toil. However, working across organizational boundaries is one of the great challenges in enterprise IT.
-->

<a id="ref-ch10.html5"></a>在您确定过多的琐碎事务将阻止企业转变为 SRE 模型之后，从逻辑上讲，您将不得不跨组织边界工作以有效地包含琐碎事务。然而，跨组织边界工作是企业 IT 面临的巨大挑战之一。

<!-- English original
Working across organizational boundaries is difficult because of a confluence of silo effects, request queues, and the most venerable of all IT operations workhorses, tickets.
-->

由于筒仓效应、请求队列以及所有 IT 运营主力中最受尊敬的工单中最可敬的信息，跨组织边界工作是困难的。

<!-- English original
<a id="ref-silos_get_in_the_way"></a>
-->

<a id="ref-silos_get_in_the_way"></a>

<!-- English original
### Silos Get in the Way
-->

### 部门壁垒阻碍协作

<!-- English original
<a id="ref-ch10.html6"></a><a id="ref-ch10.html7"></a><a id="ref-ch10.html8"></a><a id="ref-ch10.html9"></a>The silo metaphor is first attributed to <a id="ref-idm45637753892216"></a>Phil S. Ensor, who used it in 1988<sup><a id="ref-ch10fn3-marker"></a>[3](#ref-ch10fn3)</sup> to describe the organizational challenges at his employer, Goodyear Tire. Since then, the concept of “silos” has been discussed by the Lean manufacturing movement and the DevOps movement. Some people mistakenly think “silos = teams,” but in reality, silos don’t have that much to do with organizational structure. The idea of a silo really has everything to do with how a group(s) works within an organization.
-->

<a id="ref-ch10.html6"></a><a id="ref-ch10.html7"></a><a id="ref-ch10.html8"></a><a id="ref-ch10.html9"></a>筒仓比喻首先归因于 <a id="ref-idm45637753892216"></a>Phil S. Ensor，他在 1988 年<sup><a id="ref-ch10fn3-marker"></a>[3](#ref-ch10fn3)</sup> 中使用它来描述他的雇主固特异轮胎的组织挑战。从那时起，精益制造运动和 DevOps 运动讨论了“筒仓”的概念。有些人错误地认为“孤岛 = 团队”，但实际上，孤岛与组织结构没有太大关系。孤岛的想法实际上与一个团体在组织内的运作方式有关。

<!-- English original
In simple terms, a group is said to be “working in a silo” when its members are working in a disconnected manner from other groups (whether they know it or not), as depicted in [Figure 10-2](#ref-silos_describe_a_way_of_disconnected_work). When spotting silos, look for situations in which a group is working in a different context from other groups, their work is coming from a different source than other groups (i.e., different backlogs), and the group is working under different incentives or priorities (and often part of a different management chain). It is almost certain that this group is working in a silo and experiencing any number of symptoms: bottlenecks, slow handoffs, miscommunication, tooling mismatches, delivery errors, excessive rework, and conflict (usually the finger-pointing type).
-->

简单地说，当一个小组的成员以与其他团体的不连贯方式工作时（无论他们是否知道），一个小组被称为“在一个筒仓中工作”，如[图 10-2](#ref-silos_describe_a_way_of_disconnected_work) 中所描绘的。在发现孤岛时，寻找一个小组在与其他群体不同的环境中工作的情况，他们的工作来自与其他群体不同的来源（即不同的积压），并且该小组在不同的激励或优先事项（通常是不同管理链的一部分）下工作。几乎可以肯定的是，这个小组正在一个筒仓中工作并出现任何症状：瓶颈、缓慢的交接、沟通不畅、工具不匹配、交付错误、过度返工和冲突（通常是指指类型）。

<!-- English original
<a id="ref-silos_describe_a_way_of_disconnected_work"></a>
-->

<a id="ref-silos_describe_a_way_of_disconnected_work"></a>

<!-- English original
![Silos describe a way of disconnected working rather than a specific organizational structure.](assets/ssre_1002.png)
-->

![筒仓描述了一种断开工作的方式，而不是特定的组织结构。](assets/ssre_1002.png)

<!-- English original
<em>Figure 10-2. Silos describe a way of disconnected working rather than a specific organizational structure</em>
-->

<em>图 10-2　筒仓描述了一种脱节的工作方式，而不是特定的组织结构</em>

<!-- English original
If you’ve worked in operations in an enterprise, you probably recognize this condition. Some might even ruefully describe it as “the way things have always worked.” It is endemic to the classic operations model in which you have lots of specialist teams divided by functional expertise and use ticket systems and a heavy reliance on project management to coordinate work and push it through the organization.
-->

如果您曾在企业中从事过运营，您可能会认识到这种情况。有些人甚至可以将其描述为“事情一直运作的方式”。它是经典运营模式的特有的，在该模型中，您有许多专业团队，由功能专业知识和使用工单系统以及严重依赖项目管理来协调工作并推动组织工作。

<!-- English original
Operations teams don’t set out to work in silos or suffer the consequences of silos. It is usually the natural byproduct of traditional management philosophies based on the human urge to “optimize” large-scale efforts by sorting people according to functional specialization, grouping like with like, and then incentivizing them to look inward and optimize.
-->

运营团队没有开始在孤岛中工作或遭受孤岛的后果。它通常是传统管理理念的自然副产品，基于人类的冲动，即通过根据功能专业化对人进行排序、与喜欢进行分组，然后激励他们向内看和优化来“优化”大规模努力。

<!-- English original
Problematic handoffs (too slow, incorrect, lots of rework, etc.) are the most commonly cited problem that can be attributed to silo effects. This makes sense given that silos only become a problem when you need something from someone outside of the silo (or someone outside of the silo needs something from you).
-->

有问题的切换（太慢、不正确、大量返工等）是最常被引用的问题，可以归因于筒仓效应。这是有道理的，因为只有当您需要筒仓外的人（或筒仓外的人需要您的东西）时才会成为问题。

<!-- English original
And remember, in the enterprise, nothing lives in isolation. Doing anything significant usually means information and work is going to have to cross one or more organizational boundaries.
-->

请记住，在企业中，没有什么是孤立的。做任何重要的事情通常意味着信息和工作将不得不跨越一个或多个组织界限。

<!-- English original
<a id="ref-idm45637753886264"></a>What goes wrong when work has to pass between siloed groups? It usually has to do with mismatches (see [Figure 10-3](#ref-handoffs_between_silos_are_problematic_du)):
-->

<a id="ref-idm45637753886264"></a>当工作必须在孤立的群体之间通过时，会出现什么问题？它通常与不匹配有关（参见 [图 10-3](#ref-handoffs_between_silos_are_problematic_du)）：

<!-- English original
**Information mismatches**
-->

**信息不匹配**

<!-- English original
The parties on either side of the handoff are working with different information or are processing the information from different points of view, leading to an increase in errors and rework (i.e., repeat work due to previous errors).
-->

交接两侧的各方正在处理不同的信息或从不同的角度处理信息，导致错误和返工的增加（即由于先前的错误而重复工作）。

<!-- English original
**Process mismatches**
-->

**过程不匹配**

<!-- English original
The parties on either side of the handoff are following either different processes or processes that are nominally the same but take a different approach and produce results not expected by the other party. Timing and cadence mismatches between parts of a process that take place in different silos also lead to an increase in errors and rework.
-->

交接两方的各方都在遵循不同的流程或流程，这些流程名义上是相同的，但采用不同的方法并产生对方无法预期的结果。发生在不同筒仓中的过程中的时间和节奏不匹配也会导致错误和返工的增加。

<!-- English original
**Tooling mismatches**
-->

**工具不匹配**

<!-- English original
An increase in errors and rework is seen when different parties on either side of silo boundaries are using different tooling or tooling that isn’t set up to connect seamlessly. When the work needs to be translated on the fly by a person moving information and artifacts by hand from one tool to another, delay, variance, and errors are bound to be introduced into the process.
-->

当筒仓边界任一侧的不同方使用不同的工具或未设置为无缝连接的工具时，会出现错误和返工的增加。当一个人需要将作品从一个工具移动到另一个工具时，移动信息和人工制品需要翻译时，延迟、方差和错误必然会被引入到过程中。

<!-- English original
**Capacity mismatches**
-->

**容量不匹配**

<!-- English original
Bottlenecks and delays occur when the amount or rate of requests coming from one side of the silo boundary exceeds the capacity of those fielding the requests. Requests levels often exceed or are below expectations, which has the ripple effect of disrupting the planning and flow of work for other parts of the organization.<a id="ref-idm45637753872552"></a><a id="ref-idm45637753870264"></a><a id="ref-idm45637753868312"></a><a id="ref-idm45637753875608"></a>
-->

当来自 Silo 边界一侧的请求数量或率超过满足请求的容量时，就会出现瓶颈和延迟。请求水平通常超过或低于预期，这会扰乱组织其他部门的计划和工作流程。<a id="ref-idm45637753872552"></a><a id="ref-idm45637753870264"></a><a id="ref-idm45637753868312"></a><a id="ref-idm45637753875608"></a>

<!-- English original
<a id="ref-handoffs_between_silos_are_problematic_du"></a>
-->

<a id="ref-handoffs_between_silos_are_problematic_du"></a>

<!-- English original
![Handoffs between silos are problematic due to mismatches.](assets/ssre_1003.png)
-->

![由于不匹配，筒仓之间的切换是有问题的。](assets/ssre_1003.png)

<!-- English original
<em>Figure 10-3. Handoffs between silos are problematic due to mismatches</em>
-->

<em>图 10-3　由于不匹配，筒仓之间的切换是有问题的</em>

<!-- English original
<a id="ref-ticket_driven_request_queues_are_expensiv"></a>
-->

<a id="ref-ticket_driven_request_queues_are_expensiv"></a>

<!-- English original
### Ticket-Driven Request Queues Are Expensive
-->

### 以工单驱动的请求队列成本高昂

<!-- English original
For decades, the go-to countermeasure for dealing with the handoff problems caused by silos is to insert a request queue to govern the handoff (usually a ticket system). On the surface, request queues might seem like an orderly and efficient way to manage work that crosses the divides of an organization. However, if you look under the surface, you will find that request queues are a major source of economic waste for any business. Let’s look at the following list, created by noted author and product development expert, <a id="ref-idm45637753863640"></a>Donald G. Reinertsen, that catalogs the negative impact of queues (see also [Figure 10-4](#ref-queues_have_been_proved_to_be_economicall)):<sup><a id="ref-ch10fn4-marker"></a>[4](#ref-ch10fn4)</sup>
-->

几十年来，处理由筒仓引起的切换问题的首选对策是插入一个请求队列来管理切换（通常是票证系统）。从表面上看，请求队列似乎是一种有序且有效的方式来管理跨越组织鸿沟的工作。但是，如果您从表面上看，您会发现请求队列是任何企业的主要经济浪费来源。让我们看看以下由著名作者和产品开发专家创建的列表，<a id="ref-idm45637753863640"></a>Donald G. Reinertsen，对队列的负面影响进行分类（参见[图 10-4](#ref-queues_have_been_proved_to_be_economicall)):<sup><a id="ref-ch10fn4-marker"></a>[4](#ref-ch10fn4)</sup>

<!-- English original
**Longer cycle time**
-->

**更长的循环时间**

<!-- English original
Queues increase cycle time because it takes longer to reach the front of a large queue than a small one. Even small delays can exponentially compound within a complex interdependent system like an enterprise IT organization.
-->

队列增加了周期时间，因为到达一个大队列的前部比一个小队列需要更长的时间。即使是很小的延迟也可以在复杂的相互依赖的系统中呈指数级复合，例如企业 IT 组织。

<!-- English original
**Increased risk**
-->

**风险增加**

<!-- English original
Queues increase the time between request and fulfillment, which in turn increases likelihood of the context of the original request changing (a race condition). If a problem does arise, the requestor is now in a different mental position (often working on something else) from where they were when they made the request.
-->

队列增加了请求和履行之间的时间，这反过来又增加了原始请求更改上下文（竞争条件）的可能性。如果确实出现了问题，请求者现在处于与他们提出请求时不同的心理位置（通常是在处理其他问题）。

<!-- English original
**More variability**
-->

**更多的可变性**

<!-- English original
Longer queues lead to high levels of utilization, and higher levels of utilization amplify variability. This leads to longer wait times and a higher likelihood of errors.
-->

更长的队列导致高利用率，更高的利用率会放大可变性。这导致更长的等待时间和更高的错误可能性。

<!-- English original
**More overhead**
-->

**更多的开销**

<!-- English original
Queues add a management overhead for managing the queue, reporting on status, and handling exceptions. The longer the queue, the more these overhead costs grow in a compounded manner.
-->

队列添加管理队列、报告状态和处理异常的管理开销。排队时间越长，这些间接费用就越多地以复合方式增长。

<!-- English original
**Lower quality**
-->

**质量较低**

<!-- English original
Queues lower quality by delaying feedback to those who are upstream in the process. Delays in feedback cause the cost of fixing problems to be much higher (e.g., bugs are easier to fix when caught sooner) and often mean that additional problems of a similar origin have been created before the first negative feedback arrives.
-->

通过延迟对过程中上游的人的反馈来降低质量。反馈的延迟会导致修复问题的成本要高得多（例如，在较早发现的情况下，错误更容易修复），并且通常意味着在第一个负面反馈到来之前就产生了类似来源的其他问题。

<!-- English original
**Less motivation**
-->

**动力少**

<!-- English original
Queues have a negative psychological effect by undermining motivation and initiative. This is due to queues (especially longer queues) removing the sense of urgency and immediacy of outcomes from the requestor’s work. If you don’t feel the impact and don’t see the outcome, it’s human nature to grow negatively disconnected from the work.
-->

队列通过破坏动机和主动性会产生负面心理影响。这是由于队列（尤其是较长的队列）消除了请求者工作中对结果的紧迫感和即时性。如果您没有感受到影响并且看不到结果，那么与工作产生负面脱节是人性。

<!-- English original
<a id="ref-queues_have_been_proved_to_be_economicall"></a>
-->

<a id="ref-queues_have_been_proved_to_be_economicall"></a>

<!-- English original
![Queues have been proved to be economically expensive.](assets/ssre_1004.png)
-->

![队列已被证明在经济上是昂贵的。](assets/ssre_1004.png)

<!-- English original
<em>Figure 10-4. Queues have been proved to be economically expensive</em>
-->

<em>图 10-4　队列已被证明在经济上很昂贵</em>

<!-- English original
Looking at the science behind the impact of queues, it is difficult to justify inserting queues all over your organization. It doesn’t make sense to willingly inject longer cycle times, slower feedback, more risk, more variability, more overhead, lower quality, and decreased motivation into your organization.
-->

看看队列影响背后的科学，很难证明在整个组织中插入队列是合理的。愿意为组织注入更长的周期、更慢的反馈、更多的风险、更多的可变性、更多的开销、更低的质量和降低的动力是没有意义的。

<!-- English original
Despite this, what is the most common method of managing work within IT operations organizations? Request queues in the form of ticket systems.
-->

尽管如此，在 IT 运营组织中管理工作的最常见方法是什么？以票证系统的形式请求队列。

<!-- English original
When an organization manages the interaction between people working in other silos via tickets, you are undermining people’s capacity for value-adding engineering work both directly (more wait time, more overhead, more disconnects, more errors) and indirectly (more toil). Worse still, much of this lack of capacity and increased toil is beyond their capability to fix because the cause is in another silo.
-->

当一个组织通过工单管理在其他筒仓中工作的人员之间的互动时，你会直接破坏人们在增值工程工作中的能力（更多的等待时间、更多的开销、更多的断开、更多的错误）和间接的（更多的琐碎事务）。更糟糕的是，这种能力不足和增加的琐碎事务的大部分内容超出了他们的修复能力，因为原因在另一个筒仓中。

<!-- English original
In the coming sections, I discuss how to eliminate silos, queues, and tickets—and how to avoid their harmful effects where they can’t be eliminated.<a id="ref-idm45637753843224"></a>
-->

在接下来的部分中，我将讨论如何消除孤岛、排队和门票——以及如何在无法消除的情况下避免它们的有害影响。<a id="ref-idm45637753843224"></a>

<!-- English original
<a id="ref-take_action_now"></a>
-->

<a id="ref-take_action_now"></a>

<!-- English original
## Take Action Now
-->

## 立即采取行动

<!-- English original
<a id="ref-ch10.html10"></a>Hopefully, the first part of this chapter made the case that SRE demands a change to the fundamental conditions prevalent in legacy enterprise operations organizations. The following sections lay out steps that you can take to clear the obstacles to an SRE transformation.
-->

<a id="ref-ch10.html10"></a>希望本章的第一部分说明 SRE 要求改变传统企业运营组织中普遍存在的基本条件。以下部分列出了您可以采取的步骤来清除 SRE 转换的障碍。

<!-- English original
As with any transformation, you should favor a continuous improvement approach. Your organization is a complex system. Big bang transformations of complex systems are risky and have a poor record of success. No matter how much you plan up front for an SRE transformation, it will likely go differently after you begin moving. Encourage your team to embark on a series of steady, deliberate actions.
-->

与任何转换一样，您应该倾向于持续改进方法。您的组织是一个复杂的系统。复杂系统的大爆炸转换是有风险的，而且成功的记录很差。无论您为 SRE 转型计划多少预先计划，在您开始搬家后，它可能会有所不同。鼓励您的团队开始一系列稳定、深思熟虑的行动。

<!-- English original
The suggestions in the rest of this chapter should not be looked at as prerequisites to taking action or a definitive formula to follow (i.e., “the one true way”). These are patterns and lessons to apply on a continuous basis. Gather your new SRE team. Empower it to begin transforming how it works. Empower the team to reach across organizational boundaries and collaborate on improvements that will benefit everyone. Favor action and continuous improvement.
-->

本章其余部分的建议不应被视为采取行动或遵循的明确公式（即“真正的一种方式”）的先决条件。这些是持续应用的模式和教训。收集您的新 SRE 团队。授权它开始改变它的工作方式。使团队能够跨越组织边界并协作进行使每个人受益的改进。支持行动和持续改进。

<!-- English original
<a id="ref-start_by_leaning_on_lean"></a>
-->

<a id="ref-start_by_leaning_on_lean"></a>

<!-- English original
## Start by Leaning on Lean
-->

## 从精益方法入手

<!-- English original
<a id="ref-ch10.html11"></a><a id="ref-ch10.html12"></a>If you are going to transform how your operations organization works, you might as well leverage a proven body of transformational knowledge. The Lean manufacturing movement has produced a wealth of design patterns and techniques<sup><a id="ref-idm45637753836872-marker"></a>[5](#ref-idm45637753836872)</sup> that we can apply to improve any work process. In particular, it is the principle of <em>Kaizen</em> (which roughly translates to “continuous improvement”), born from the <a id="ref-idm45637753835096"></a>Toyota Production System, that speeds transformations and drives an organization’s ability to learn continuously. <a id="ref-ch10.html13"></a><a id="ref-ch10.html14"></a>To bring Kaizen to an organization, there is a method called <em>Kata</em>, also based on Toyota Production System.
-->

<a id="ref-ch10.html11"></a><a id="ref-ch10.html12"></a>如果您要改变您的运营组织的运作方式，您不妨利用经过验证的转型知识体系。精益制造运动产生了丰富的设计模式和技术<sup><a id="ref-idm45637753836872-marker"></a>[5](#ref-idm45637753836872)</sup>，我们可以应用这些方法来改进任何工作流程。特别是<em>kaizen</em>的原则（大致翻译为“持续改进”），源于<a id="ref-idm45637753835096"></a>丰田生产系统，它加速了转型并推动了组织的持续学习能力。<a id="ref-ch10.html13"></a><a id="ref-ch10.html14"></a>将改善带入组织，有一种称为<em>kata</em>的方法，也基于丰田生产系统。

<!-- English original
Kata is an excellent methodology to apply to the challenge of eliminating toil, silos, and request queues. Kata encourages organizations to look at the end-to-end flow of work and methodically experiment until the desired outcome is reached. Teams are encouraged to see beyond their work silo and think holistically about problems. Kata will help you identify what stands in the way of your goals and then stay aligned as you iterate toward those goals.
-->

Kata 是一种很好的方法，可以应用于消除琐碎事务、孤岛和请求队列的挑战。Kata 鼓励组织查看端到端的工作流程并有条不紊地进行实验，直到达到预期的结果。鼓励团队超越他们的工作孤岛，全面思考问题。Kata 将帮助您确定哪些阻碍您的目标，然后在您朝着这些目标迭代时保持对齐。

<!-- English original
It is important to point out that Kata is about teams improving <em>themselves</em>. Lasting performance improvement comes from when people know how to fix problems as part of their day-to-day work. One-off projects or external help might provide a specific benefit at a specific point in time. However, enterprises don’t stand still. New challenges, large and small, will arise all the time.
-->

重要的是要指出，Kata 是关于团队改进的 <em>他们自己</em>。当人们知道如何解决问题作为日常工作的一部分时，持久的性能改进来自于。一次性项目或外部帮助可能会在特定时间点提供特定的好处。然而，企业并没有停滞不前。无论大小，新的挑战都会不断出现。

<!-- English original
SRE teams are meant to do engineering work to improve the reliability and operability of systems and reduce toil (freeing up more time for engineering work). SRE teams, by definition, must be learning teams who can spot and fix problems as part of their day-to-day work. Kata is an excellent reference to teach new SRE teams how to think and work like that.
-->

SRE 团队旨在进行工程工作，以提高系统的可靠性和可操作性并减少琐碎事务（为工程工作腾出更多时间）。根据定义，SRE 团队必须是学习团队，他们可以在日常工作中发现和解决问题。Kata 是教新 SRE 团队如何思考和工作的绝佳参考。

<!-- English original
The Kata approach is already becoming a common practice in Agile and DevOps efforts looking to improve development and delivery processes. However, operations processes are rarely deemed worthy of the effort, especially in legacy operations cultures. This oversight is unfortunate because operational quality is equal in value to any other quality measure in your organization. Even ad hoc operations processes (e.g., one-offs due to an incident or similar type of event) are processes that are worthy of study.
-->

Kata 方法已经成为 Agile 和 DevOps 努力改进开发和交付流程的常见做法。然而，运营流程很少被认为值得努力，尤其是在传统运营文化中。这种疏忽是不幸的，因为运营质量的价值与您组织中的任何其他质量衡量标准相同。即使是临时运营流程（例如，由于事件或类似事件类型的一次性事件）也是值得研究的过程。

<!-- English original
If you are considering the move to SRE, you should assume that your organization already knows the value of investing in improving operations work. If not, a conversation on value needs to happen among both technical and business leaders in your company.
-->

如果您正在考虑转向 SRE，您应该假设您的组织已经知道投资在改进运营工作方面的价值。如果没有，就需要在贵公司的技术和业务领导者之间就价值进行对话。

<!-- English original
There are many books, presentations, and other resources available to take you deep into the practice of Kata. I highly recommend the works of Mike Rother<sup><a id="ref-ch10fn5-marker"></a>[6](#ref-ch10fn5)</sup> and John Shook.<sup><a id="ref-ch10fn6-marker"></a>[7](#ref-ch10fn6)</sup> However, part of the beauty of Kata is that you don’t need much knowledge to get started and begin seeing benefits. Here is an overview of the Kata process in an operations context:
-->

有许多书籍、演示文稿和其他资源可让您深入了解 Kata 的实践。我强烈推荐 Mike Rother<sup><a id="ref-ch10fn5-marker"></a>[6](#ref-ch10fn5)</sup> 和 John Shook 的作品。<sup><a id="ref-ch10fn6-marker"></a>[7](#ref-ch10fn6)</sup> 然而，Kata 的部分美妙之处在于您不需要太多的知识就可以开始并开始看到好处。以下是操作上下文中的 Kata 流程的概述：

<!-- English original
1. <em>Pick a direction or challenge.</em> This is your higher-level directional goal. Where do you want to go as an organization? What is the business value that you are there to maximize? What is the ideal state of operations work at your company?

   It is critical that there is consensus on what the value of operations is to the business and what performance and reliability levels need to be in order to maximize that value. The entire organization (from frontline engineers to leadership) should know why they are embarking on this SRE transformation and how it will improve the business.

   The answers don’t need to be overly detailed or address how you are going to get there. However, if the answers end up sounding like general platitudes or a vague mission statement, that is a failure (e.g., “Delight customers with highly available and speedy services”). Keep trying until people have a decent notion of where the organization needs to go and why. There should be some recognition of both measurable operational outcomes (e.g., reducing incidents, improving response times, and increased frequency of change) and desired business outcomes (e.g., increased sales and higher net promoter score).
2. <em>Grasp the current condition.</em> Build a clear understanding of how things work today. Take an end-to-end view of the process that you want to improve and strive to understand how it is actually done today. Why does it happen this way? What is needed to get it done? Who is needed to get it done? What gets in the way? When does it go wrong?

   Be sure to look at each of the types of work in your organization. Project-oriented work is an obvious choice (systems engineering, environment build outs, etc.). It is equally important to look at incidents (i.e., failure scenarios). Examining incidents as processes might sound odd because incidents rarely follow much of a standard process beyond some communication and information gathering formalities. However, if you look at enough incidents, you will find common patterns. Incidents provide a very enlightening look into how an organization is really “programmed” to work.

   <a id="ref-idm45637753810120"></a>Remember, silos are your enemy. Doing this kind of analysis in private or limiting it to a team of “experts” delivers minimal value to your organization. Enterprises are notorious for their compartmentalization of information. Very few people will know how end-to-end processes actually happen—and even they will disagree. You are bound to open a lot of eyes and hear comments like, “Hmm, that’s not how I thought that worked,” or, “I never knew that,” from even the longest-tenured employees. That alone is worth the effort.

   Do your analysis in the open and encourage participation from as many people as possible. Look upstream and downstream for participants with knowledge to contribute. Invite developers, program managers, and other operations teams. Your transformation to SRE has the best chance of success if as many people as possible have a similar understanding of what needs to change.

   <a id="ref-idm45637753808248"></a>Visual analysis is a very effective way to get a group of people aligned—assuming you do the visual analysis as a group. In <a id="ref-idm45637753800760"></a>Lean terminology, this is known as “Going to the Gemba,” which roughly translates to “going to the place where the work happens,” In the physical manufacturing world, this means going to the factory and directly observing the work firsthand.

   In IT operations, you can’t actually see most of the work happen. Other than some artifacts, the work is all abstractions and individual’s mental models. So, Going to the Gemba in our context only works if you are getting people together and aligning those mental models the best you can in a process retrospective session. [Figure 10-5](#ref-artifacts_from_visual_analysis_created_du) shows the results of one of these sessions. This alignment is extremely important because those individual mental models are the lens through which every person in your organization evaluates and executes their daily work.

   <a id="ref-artifacts_from_visual_analysis_created_du"></a>

   ![Artifacts from visual analysis created during a process retrospective session.](assets/ssre_1005.png)

   <em>Figure 10-5. Artifacts from visual analysis created during a process retrospective session</em>

   So how do you do this? This visual analysis works best when you look at one process at a time. Pick a process (a specific delivery of project work or a specific incident). Get people together who have first-hand knowledge of the process (enough to look at it end-to-end). Draw out what actually happened (focus on the flow of work, with people and tools as second-level supporting details). Finally, get the participants to identify and discuss what got in the way. Repeat this with enough instances of the process (or group of related processes) until there is reasonable consensus on how the process happens, why it happens (if it is an incident), and what gets in the way.

   There are other resources you can draw on to develop your visualization and analysis technique. Value Stream Mapping<sup><a id="ref-ch10fn7-marker"></a>[8](#ref-ch10fn7)</sup> and [Lean Waste classification](https://itrevolution.com/the-7-wastes-of-devops/) are highly useful.
3. <em>Establish your next target condition.</em> This step is where you decide on the next improvement target that your organization will attempt to reach. Again, this is best done as a group. Based on the directional goal determined in step 1 and the current condition uncovered in step 2, what is the next major intermediate step we are going to try to accomplish? This is what the organization is going to focus on, so everyone should be able to articulate what it should be like when the target condition is achieved.

   <a id="ref-idm45637753787752"></a>As Mike Rother advises, “Setting the target condition is not about choosing between existing options or best practices. It’s about aspiring to new performance. By setting a target condition and trying to achieve it, you learn why you cannot. <em>That’s what you work on.</em>”
4. <em>Experiment toward the target condition.</em> Get the organization into an iterative rhythm of forming hypotheses (e.g, “If we could stop/start <em>x,</em> it would reduce/increase <em>y</em> by <em>z</em> amount”), testing alternatives (e.g., process, tooling, or org changes), and evaluating the result. If the result moves you toward the target condition, implement whatever was tested and continue with other experiments. If you see the Scientific Method in this, you are correct. Repeat the experimentation until you’ve reached the next target condition.
-->

1. <em>选择方向或挑战。</em> 这是您更高层次的方向性目标。作为一个组织，你想去哪里？您可以最大化的商业价值是什么？贵公司的理想运营状态是什么？

   对于运营价值对业务的价值以及性能和可靠性水平的最大化，才能最大限度地实现这一价值，至关重要的是要达成共识。整个组织（从一线工程师到领导层）都应该知道他们为什么要进行这种 SRE 转型以及它将如何改善业务。

   答案不需要过于详细或解决您将如何到达那里。但是，如果答案最终听起来像一般陈词滥调或模糊的使命宣言，那就是失败（例如，“高可用性和快速服务的客户”）。继续努力，直到人们对组织需要去哪里以及为什么有一个体面的概念。应该对可衡量的运营结果（例如，减少事件、改善响应时间和增加的变更频率）和期望的业务结果（例如，增加的销售额和更高的净推广者得分）进行一些认可。
2. <em>掌握当前状况。</em> 清晰地了解当今事物的运作方式。对您想要改进的过程进行端到端的看法，并努力了解它今天的实际情况。为什么会以这种方式发生？完成它需要什么？谁需要完成它？什么阻碍了？什么时候出错？

   请务必查看组织中的每种工作类型。面向项目的工作是一个明显的选择（系统工程、环境建设等）。查看事件（即故障场景）同样重要。将事件检查为过程可能听起来很奇怪，因为超出一些通信和信息收集形式的事件很少遵循标准流程。但是，如果您查看足够多的事件，您会发现常见的模式。事件提供了一个非常有启发性的观察一个组织如何真正“编程”发挥作用。

   <a id="ref-idm45637753810120"></a>记住，筒仓是你的敌人。私下进行这种分析或将其限制在“专家”团队中，为您的组织带来了最小的价值。企业因其对信息的划分而臭名昭著。很少有人会知道端到端的过程是如何发生的——甚至他们也会不同意。你一定会睁开很多眼睛，听到诸如“嗯，这不是我认为这行得通”的评论，或者，“我从来不知道”，即使是任职时间最长的员工。仅此一项就值得付出努力。

   公开进行分析，鼓励尽可能多的人参与。向上游和下游寻找有知识的参与者做出贡献。邀请开发人员、项目经理和其他运营团队。如果尽可能多的人对需要改变的内容有类似的理解，您向 SRE 的转变最有可能获得成功。

   <a id="ref-idm45637753808248"></a>视觉分析是一种非常有效的方法，可以让一组人保持一致——假设您作为一个小组进行视觉分析。在 <a id="ref-idm45637753800760"></a> 精益术语中，这被称为“去 Gemba”，大致翻译为“去工作发生的地方”，在物理制造领域，这意味着去工厂直接观察工作。

   在 IT 运营中，您实际上无法看到大部分工作发生。除了一些人工制品，作品都是抽象和个人的心理模型。因此，只有在您将人们聚集在一起并在流程回顾性会议中尽可能地调整这些心理模型时，才在我们的背景下使用 Gemba 有效。[图 10-5](#ref-artifacts_from_visual_analysis_created_du) 显示了这些会话之一的结果。这种对齐非常重要，因为那些个人的心理模型是组织中每个人评估和执行日常工作的镜头。

   <a id="ref-artifacts_from_visual_analysis_created_du"></a>

   ![在过程回顾会话期间创建的视觉分析中的伪影。](assets/ssre_1005.png)

   <em>图 10-5　在过程回顾会话期间创建的视觉分析中的伪影</em>

   那么你是怎么做到的呢？当您一次查看一个流程时，这种可视化分析效果最佳。选择一个流程（项目工作或特定事件的特定交付）。让对这个过程有第一手知识的人聚在一起（足以从头到尾地看待它）。画出实际发生的事情（关注工作流程，以人和工具作为二级支持细节）。最后，让参与者识别和讨论阻碍的原因。用足够多的过程实例（或一组相关的过程）重复此操作，直到对该过程如何发生、为什么发生（如果是事件）以及发生了什么问题达成了合理的共识。

   您可以利用其他资源来开发您的可视化和分析技术。价值流映射<sup><a id="ref-ch10fn7-marker"></a>[8](#ref-ch10fn7)</sup>和[精益分类](https://itrevolution.com/the-7-wastes-of-devops/)非常有用。
3. <em>确定您的下一个目标条件。</em> 此步骤是您决定组织将尝试达到的下一个改进目标的地方。同样，这最好作为一个群体完成。基于步骤 1 中确定的方向目标和步骤 2 中未覆盖的当前条件，我们将尝试完成的下一个主要中间步骤是什么？这就是组织将要关注的内容，因此每个人都应该能够阐明达到目标条件时应该是什么样的。

   <a id="ref-idm45637753787752"></a>正如 Mike Rother 建议的那样，“设定目标条件不是在现有选项或最佳实践之间进行选择。而是追求新的性能。通过设置目标条件并尝试实现它，您可以了解为什么无法做到。<em>这就是您的工作。</em>”
4. <em>向目标条件进行实验。</em> 让组织进入形成假设的迭代节奏（例如，“如果我们可以停止/启动 <em>x，</em>，它会减少/增加 <em>y</em> <em>z</em> 量”），测试替代方案（例如，工艺、工具或组织更改），并评估结果。如果结果将您移向目标条件，请实施任何测试并继续进行其他实验。如果您看到其中的科学方法，您是正确的。重复实验，直到达到下一个目标条件。

<!-- English original
During step 4 of this process, be sure you revisit step 2 often to make sure everyone still grasps the current condition. Also, make sure that you are reviewing the specification of the next target condition often to ensure that everyone stays aligned.
-->

在此过程的第 4 步中，请确保您经常重新访问第 2 步，以确保每个人仍然掌握当前的情况。此外，请确保您经常查看下一个目标条件的规范，以确保每个人都保持对齐。

<!-- English original
When you hit the target condition, repeat step 1 (“is the goal still valid?”) and then steps 2 through 4<a id="ref-idm45637753788760"></a><a id="ref-idm45637753784200"></a>.<a id="ref-idm45637753795576"></a><a id="ref-idm45637753786424"></a>
-->

当您达到目标条件时，重复步骤 1（“目标仍然有效吗？”），然后步骤 2 到 4<a id="ref-idm45637753788760"></a><a id="ref-idm45637753784200"></a>。<a id="ref-idm45637753795576"></a><a id="ref-idm45637753786424"></a>

<!-- English original
<a id="ref-get_rid_of_as_many_handoffs_as_possible"></a>
-->

<a id="ref-get_rid_of_as_many_handoffs_as_possible"></a>

<!-- English original
## Get Rid of as Many Handoffs as Possible
-->

## 尽量减少交接

<!-- English original
<a id="ref-ch10.html15"></a><a id="ref-ch10.html16"></a>As was described earlier in this chapter, silos and their accompanying problematic handoffs and expensive request queues do considerable damage to an organization. So, perhaps it is obvious that the first strategy to relieve this problem is to get rid of as many silos and handoffs as you can.
-->

<a id="ref-ch10.html15"></a><a id="ref-ch10.html16"></a>如本章前面所述，筒仓及其伴随的有问题的切换和昂贵的请求队列对组织造成了相当大的损害。所以，也许很明显，缓解这个问题的第一个策略是尽可能多地摆脱孤岛和交接。

<!-- English original
Forward-thinking organizations are transforming from a traditional “vertical” structure aligned by functional skill to a “horizontal” structure aligned by value stream or product. The vertical structure is the classic divide-by-function strategy (Dev, QA, Ops, Net, Sec, etc.). <a id="ref-ch10.html17"></a><a id="ref-ch10.html18"></a>The horizontal structure comprises cross-functional teams that can own the entire end-to-end life cycle of a service.
-->

有远见的组织正在从功能技能对齐的传统“垂直”结构转变为按价值流或产品对齐的“水平”结构。垂直结构是经典的功能分割策略（DEV、QA、OPS、NET、SEC 等）。<a id="ref-ch10.html17"></a><a id="ref-ch10.html18"></a>横向结构包括跨职能团队，他们可以拥有服务的整个端到端生命周期。

<!-- English original
The idea behind cross-functional teams is that they will handle as much of the life cycle as possible without needing to hand off work to other teams. There are no significant handoffs or breaks in context, and everyone’s work flows from a single backlog aligned by common priorities. Bottlenecks are largely avoided, feedback loops are shorter, and cycle times are quicker. If a problem does arise, it is easier for a cross-functional team to respond and rectify the problem, as illustrated in [Figure 10-6](#ref-cross_functional_teams_alleviate_the_need).
-->

跨职能团队背后的想法是，他们将尽可能多地处理生命周期，而无需将工作交给其他团队。在上下文中没有明显的交接或中断，每个人的工作都来自一个由共同优先事项对齐的积压。瓶颈在很大程度上被避免，反馈回路更短，循环时间更快。如果确实出现了问题，跨职能团队更容易响应和纠正问题，如[图 10-6](#ref-cross_functional_teams_alleviate_the_need) 所示。

<!-- English original
<a id="ref-cross_functional_teams_alleviate_the_need"></a>
-->

<a id="ref-cross_functional_teams_alleviate_the_need"></a>

<!-- English original
![Cross-functional teams alleviate the need for many handoffs.](assets/ssre_1006.png)
-->

![跨职能团队减轻了对许多交接的需求。](assets/ssre_1006.png)

<!-- English original
<em>Figure 10-6. Cross-functional teams alleviate the need for many handoffs</em>
-->

<em>图 10-6　跨职能团队减轻了许多交接的需要</em>

<!-- English original
<a id="ref-idm45637753770120"></a><a id="ref-idm45637753768376"></a><a id="ref-idm45637753767368"></a>These cross-functional teams are also often referred to as <em>service-oriented teams</em>, <em>product-oriented teams</em>, or <em>market-oriented teams</em>. These labels emphasize that the goal of these teams is alignment toward a business-recognizable delivery of value to a customer (i.e., a specific customer-identifiable service). This alignment allows for the team members to understand how their work impacts the business and then optimize the team for maximizing customer value (rather than functional efficiency).
-->

<a id="ref-idm45637753770120"></a><a id="ref-idm45637753768376"></a><a id="ref-idm45637753767368"></a>这些跨职能团队通常也被称为<em>面向服务的团队</em>、<em>以产品为导向的团队</em>或<em>市场导向的团队</em>。这些标签强调，这些团队的目标是与向客户提供的业务可识别的价值（即特定客户可识别的服务）的交付一致。这种一致性使团队成员能够了解他们的工作如何影响业务，然后优化团队以最大化客户价值（而不是功能效率）。

<!-- English original
Although the idea of cross-functional teams appears simple, implementation is a significant structural and cultural change for enterprises.
-->

尽管跨职能团队的想法看起来很简单，但实施对企业来说是一个重大的结构和文化变革。

<!-- English original
To understand why this is such a significant shift for enterprises, look no further than the rules of corporate accounting. Admittedly, this is an area in which most engineers thought they would never have to delve. However, some basic concepts provide a window into some of the most fundamental forces that shape an enterprise.
-->

要了解为什么这对企业来说是一个如此重大的转变，那就是公司会计规则。诚然，这是大多数工程师认为他们永远不必深入研究的领域。然而，一些基本概念提供了一个了解塑造企业的一些最基本力量的窗口。

<!-- English original
<a id="ref-idm45637753757560"></a>Project-based funding is often the primary flow of money in enterprise IT. After a business need is identified, there is a process to define a project and fund it with a specific budget. After funding, the project will proceed through the various functional silos of the IT organization until the project reaches production and is deemed complete. The next iteration is generally looked upon as a new project with a distinct budget.
-->

<a id="ref-idm45637753757560"></a>基于项目的资金通常是企业 IT 资金的主要流动。在确定了业务需求后，有一个流程来定义一个项目并用特定的预算资助它。经资助后，该项目将通过 IT 组织的各种功能孤岛进行，直到项目投入生产并被视为完成。下一次迭代通常被视为具有不同预算的新项目。

<!-- English original
Project-based funding increases the pressure on operations in several ways:
-->

基于项目的资金在几个方面增加了对运营的压力：

<!-- English original
- First, the proliferation of services and bespoke infrastructure generates a significant amount of toil for operations. When an organization is project oriented, teams move from project to project, often leaving a trail of new software and new infrastructure behind. The movement of teams to new projects deprives the teams of learning from operational feedback. Also, as discussed earlier in this chapter, the constant creation of net new software and infrastructure (even if built following documented patterns) creates new technical debt and errors from unknown conditions. These behaviors are continuous sources of toil for the teams on which operational responsibility is dumped.
- Second, in the drive to hit a project’s finish line, operational concerns are not always adequately addressed before being pushed to production. Delivering the project at or under the budget is what the delivery teams are judged on. It is only human nature that operational concerns like stability, scalability, deployability, configurability, observability, and manageability tend to get superficial treatment or are often the first thing cut in a time crunch. In the worst cases, these operational concerns are not considered at all. Although the high-value development resources are quickly recycled and reattached to projects, an operations team has to catch each project and own reliability and scale. In a traditional model, this is a continuous stream of toil that usually requires adding more headcount. However, even assuming that the operations teams are equipped with the skills to do engineering work in an SRE model, these teams are still in perpetual catch-up mode, and engineering bankruptcy is always a risk if toil levels get too high.
- Third, with projects being the primary funding vehicle, operations budgets are viewed as mostly <a id="ref-idm45637753759016"></a>operations and maintenance expenses, or <em>OpEx</em> in accounting lingo. OpEx is the budget category that gets the most scrutiny and cost controls because it directly impacts the current year’s profitability. Teams whose funding largely comes from OpEx are naturally susceptible to management impulses for organization-by-function and efficiency mandates, both of which encourage siloed working.
-->

- 首先，服务和定制基础设施的扩散为运营带来了大量的琐碎事务。当一个组织以项目为导向时，团队会从一个项目转移到另一个项目，经常留下新的软件和新的基础设施。团队向新项目的移动剥夺了团队从运营反馈中获得的学习。此外，如本章前面所述，不断创建网络新软件和基础设施（即使按照记录的模式构建）会从未知条件中产生新的技术债务和错误。这些行为是转储运营责任的团队的连续来源。
- 其次，在推动项目终点线的过程中，在被推向生产之前，运营问题并不总是得到充分解决。在预算下交付项目是交付团队的判断力。稳定性、可扩展性、可部署性、可配置性、可观测性和可管理性等操作问题往往会得到表面处理，或者通常是时间紧迫的第一件事。在最坏的情况下，根本不考虑这些操作问题。尽管高价值的开发资源可以快速回收并重新连接到项目中，但运营团队必须抓住每个项目并拥有自己的可靠性和规模。在传统模型中，这是一个连续的琐碎事务流，通常需要添加更多的人数。然而，即使假设运营团队具备在 SRE 模型中进行工程工作的技能，这些团队仍然处于永久追赶模式，如果琐碎事务水平过高，工程破产总是存在风险。
- 第三，项目是主要资助工具，运营预算主要被视为 <a id="ref-idm45637753759016"></a> 运营和维护费用，或 <em>Opex</em> 会计术语。OPEX 是预算类别最受审查和成本控制的类别，因为它直接影响了当年的盈利能力。资金主要来自 OPEX 的团队自然容易受到管理层对功能和效率要求的管理冲动，这两者都鼓励孤立的工作。

<!-- English original
Toil mostly appears around operations and maintenance work, which is OpEx. <a id="ref-idm45637753751768"></a>Generally, all of the project-based funding is <em>CapEx</em> (capital expenses). Engineering work to build or improve a system is usually CapEx because it is improving an asset (and can be amortized over several years, so the negative impact on current year profit is smaller). A team funded out of an OpEx budget and being managed for efficiency often won’t have the budget (or the general charter) to engage in significant engineering work.
-->

琐碎事务主要出现在运营和维护工作中，即运营支出。<a id="ref-idm45637753751768"></a>一般来说，所有基于项目的资金都是<em>Capex</em>（资本支出）。构建或改进系统的工程工作通常是资本支出，因为它正在改进资产（并且可以在几年内摊销，因此对当年利润的负面影响较小）。一个由运营支出预算资助并获得效率管理的团队通常没有预算（或一般章程）从事重要的工程工作。

<!-- English original
To move to an SRE model, you do not need to be an accounting expert. However, it does pay dividends to be acutely aware of how the money flows in your company. If you want your move to SRE to be more than a change in job titles, you are going to need to make the case that the SRE team should be funded to do engineering work and attached to teams who own the service life cycle, from inception to decommissioning. The move from project-based funding to product-based funding (with cross-functional teams) is already gaining traction in Agile and DevOps discussions. If this idea is making headway in your organization, try to leverage it for your SRE transformation.
-->

要迁移到 SRE 模型，您不需要成为会计专家。但是，敏锐地了解贵公司的资金如何流动确实会带来回报。如果您希望将 SRE 的转变不仅仅是职位头衔的更改，您将需要资助 SRE 团队进行工程工作，并附属于拥有服务生命周期的团队，从开始到退役。从基于项目的资金到基于产品的资金（与跨职能团队）的转变已经在敏捷和 DevOps 的讨论中获得了吸引力。如果这个想法在您的组织中取得了进展，请尝试利用它进行 SRE 转型。

<!-- English original
Two common patterns are shaping up in enterprises experimenting with cross-functional teams and SRE. The first is to have SREs (and other functional roles) join dedicated product teams. This creates cross-functional teams that can own a service from inception to decommissioning. Development and ongoing operations all happen from within these cross-functional teams. From an enterprise perspective, this is often seen as a radical departure from traditional organization models. <a id="ref-idm45637753752728"></a>Sometimes, you might hear this referred to as the “Netflix” model.
-->

在跨职能团队和 SRE 的试验中，两种常见的模式正在形成。首先是让 SRE（和其他功能角色）加入专门的产品团队。这创建了可以从初始化到退役的跨职能团队。开发和持续运营都发生在这些跨职能团队中。从企业的角度来看，这通常被视为与传统组织模式的根本性背离。<a id="ref-idm45637753752728"></a>有时，您可能会听到这被称为“Netflix”模型。

<!-- English original
The second pattern is to have SRE remain a distinct organization. Development teams have SRE skills and initially will own the full life cycle of a service. When the service has reached a certain level of performance and stability, there is a formal handoff to an SRE team that has embedded development skills. This SRE team manages the availability and scalability of the service according to performance agreements made with the development teams.
-->

第二种模式是让 SRE 仍然是一个独特的组织。开发团队具有 SRE 技能，最初将拥有服务的整个生命周期。当服务达到一定的性能和稳定性时，就有一个嵌入开发技能的 SRE 团队的正式交接。该 SRE 团队根据与开发团队签订的性能协议管理服务的可用性和可扩展性。

<!-- English original
If further changes made by the development team drop the performance of the service below the agreed-upon levels, there is a mechanism to return more operational responsibility to the development team. From an enterprise perspective, the general shape of this model seems the most familiar. However, how work happens in this model is still a radical departure from traditional operations models. <a id="ref-idm45637753737672"></a>Sometimes this is referred to as the <em>Google model</em>.
-->

如果开发团队的进一步更改将服务的性能降至商定的水平以下，则有一种机制可以将更多的运营责任归还给开发团队。从企业的角度来看，这个模型的一般形状似乎是最熟悉的。然而，这种模型中的工作方式仍然与传统的运营模型有着根本的背离。<a id="ref-idm45637753737672"></a>有时这被称为<em>Google 模型</em>。

<!-- English original
Of course, employees from both Netflix and Google will be quick to point out that there is a lot more nuance to either model. However, these descriptions provide a possible high-level starting point for thinking about how to devise a model that works best for your company’s unique conditions.
-->

当然，Netflix 和 Google 的员工都会很快指出，这两种模式都有更多的细微差别。然而，这些描述为思考如何设计最适合贵公司独特条件的模型提供了一个可能的高层次起点。

<!-- English original
The options available to you will likely be constrained by how the rest of your company wants to operate. For example, changing organizational structure to move to product-aligned teams entirely will require buy-in from at least development and product management (which will likely need broader business discussions). Staying with a traditional development and operations organizational divide has the benefit of not upending the entrenched political structures within your company, but at the same time, those political structures can reinforce the old ways of working and unintentionally undermine improvement efforts.
-->

您可以使用的选项可能会受到公司其他部门想要运营的限制。例如，改变组织结构以完全与产品对齐的团队完全需要开发和产品管理（这可能需要更广泛的业务讨论）的支持。坚持传统的发展和运营组织分歧有利于不颠覆公司内部根深蒂固的政治结构，但同时，这些政治结构可以强化旧的工作方式，并无意中破坏改进工作。

<!-- English original
The visualization techniques described in step 2 of the Kata process (grasp the current condition) can help with discussions on organizational structure changes. Not only does visualization help people understand the flow of work, but it also helps them see how organizational structure impacts that flow of work.
-->

Kata 流程第 2 步中描述的可视化技术（掌握当前条件）可以帮助讨论组织结构变化。可视化不仅可以帮助人们了解工作流程，还可以帮助他们了解组织结构如何影响工作流程。

<!-- English original
In any model you choose, there is still bound to be culture shock when the walls between traditionally development-only teams and operations-only teams are broken down. SREs play an essential role in bringing operations skill and experience to previously development-only teams. In the physical-fitness world there is an expression, “Great abs are made in the kitchen, not in the gym.” Likewise, “Great operations begins in development, not in production.” SRE’s play the critical role in bringing operations skills and discipline to previously development-only teams<a id="ref-idm45637753745336"></a><a id="ref-idm45637753730232"></a>.<a id="ref-idm45637753747048"></a><a id="ref-idm45637753740552"></a>
-->

在您选择的任何模式中，当传统上仅限开发的团队和仅限运营的团队之间的隔离墙被分解时，仍然会有文化冲击。SRE 在将运营技能和经验带到以前仅限开发的团队中发挥着重要作用。在体能世界中，有一种表达，“伟大的腹肌是在厨房里做的，而不是在健身房里做的。” 同样，“伟大的运营始于开发，而不是生产。” SRE 在为以前仅限开发的团队带来运营技能和纪律方面发挥着关键作用<a id="ref-idm45637753745336"></a><a id="ref-idm45637753730232"></a>。<a id="ref-idm45637753747048"></a><a id="ref-idm45637753740552"></a>

<!-- English original
<a id="ref-replace_remaining_handoffs_with_self_serv"></a>
-->

<a id="ref-replace_remaining_handoffs_with_self_serv"></a>

<!-- English original
## Replace Remaining Handoffs with Self-Service
-->

## 用自助服务取代剩余的交接

<!-- English original
<a id="ref-ch10.html19"></a><a id="ref-ch10.html20"></a><a id="ref-ch10.html21"></a>There are always cases in the enterprise in which you cannot put all of the required skills and knowledge into cross-functional teams. For practical, financial, or political reasons, most companies operating at significant scale cannot avoid having functional specialist teams. Networks, platforms, security, and data management are common areas in which enterprises rely on centralized teams because of either not enough specialists to go around or the need (perceived or real) to centralize control.
-->

<a id="ref-ch10.html19"></a><a id="ref-ch10.html20"></a><a id="ref-ch10.html21"></a>企业中总有一些情况下，您无法将所有必需的技能和知识投入到跨职能团队中。出于实际、财务或政治原因，大多数大规模运营的公司都无法避免拥有职能专家团队。网络、平台、安全和数据管理是企业依赖集中团队的共同领域，因为要么没有足够的专家去四处走动，要么需要（感知的或真实的）来集中控制。

<!-- English original
The presence of these specialist teams means that handoffs can’t be avoided during the normal flow of work through the organization. Either you need something from one of them to get your work done, or you are on one of these specialist teams where everyone needs something from you.
-->

这些专业团队的存在意味着在通过组织的正常工作流程期间无法避免交接。要么您需要其中一位来完成您的工作，要么您需要这些专业团队之一，每个人都需要您的一些东西。

<!-- English original
Dependencies between services (a fact of life in the enterprise) require teams to consume services from other teams and make operational requests of those teams (e.g., configuration changes, health checks, performance tuning, deployment coordination, and adding accounts). This creates yet another set of unavoidable handoffs.
-->

服务之间的依赖关系（企业中的一个事实）要求团队使用其他团队的服务并向这些团队提出运营请求（例如，配置更改、运行状况检查、性能调整、部署协调和添加帐户）。这产生了另一组不可避免的交接。

<!-- English original
As was discussed earlier, whenever there is a handoff point, and work has to move from one team’s context to another, there is an opportunity for silo effects to take hold and create problems.
-->

如前所述，每当有交接点，并且工作必须从一个团队的环境转移到另一个团队的环境中时，筒仓效应就有机会站稳脚跟并制造问题。

<!-- English original
Because you cannot get rid of all handoffs, you need to apply techniques and tooling to mitigate the negative impact of those handoffs. Deploying the traditional solution of ticket-driven request queues is expensive, is toxic to the organization, and should only be a last resort.
-->

因为您无法摆脱所有切换，因此您需要应用技术和工具来减轻这些切换的负面影响。部署票证驱动的请求队列的传统解决方案是昂贵的，对组织有害，应该只是最后的手段。

<!-- English original
Instead, the go-to solution should be to deploy self-service capabilities at those handoff points. These self-service capabilities should provide pull-based interfaces to whatever was previously needed to be done by someone on the other end of a request queue (investigating performance issues, changing network/firewall settings, adding capacity, updating database schemas, restarts, etc.).
-->

相反，首选解决方案应该是在这些交接点部署自助服务功能。这些自助服务功能应该为请求队列另一端的人以前需要完成的任何操作提供基于拉取的接口（调查性能问题、更改网络/防火墙设置、添加容量、更新数据库模式、重新启动等）。

<!-- English original
The point of self-service is to stay out of the way of people who need an operations task completed. Rather than having someone fill out a ticket and sitting in a request queue, you give them a GUI, API, or command-line tool to do it themselves, when they need to do it. This capability eliminates wait time, shortens feedback loops, avoids miscommunication, and improves the labor capacity of the teams that previously had to field those requests, freeing them from repetitive requests so that they can focus on value-adding engineering work.
-->

自助服务的目的是远离需要完成运营任务的人的方式。与其让某人填写票证并坐在请求队列中，您在需要时为他们提供了一个 GUI、API 或命令行工具来自己完成。此功能消除了等待时间，缩短了反馈循环，避免了沟通不畅，并提高了以前必须处理这些请求的团队的劳动能力，使他们免于重复的请求，以便他们可以专注于增值工程工作。

<!-- English original
<a id="ref-self_service_is_more_than_a_button"></a>
-->

<a id="ref-self_service_is_more_than_a_button"></a>

<!-- English original
### Self-Service Is More Than a Button
-->

### 自助服务不仅仅是一个按钮

<!-- English original
The idea of self-service isn’t new. However, the traditional approach to self-service is to have a privileged operations team create somewhat static “buttons” for less-privileged teams to push (e.g., push-button deployment for new <em>.war</em> files). There are a limited number of scenarios in which this static approach works. Also, it still leaves the higher-privileged team as the bottleneck because they are the ones who need to build—and maintain—the button and the underlying automation. This maintenance burden alone limits the amount of static self-service capabilities an operations organization can expose.
-->

自助服务的想法并不新鲜。然而，自助服务的传统方法是让特权运营团队为不太特权的团队创建一些静态的“按钮”来推动（例如，新 <em>.war</em> 文件的按钮部署）。这种静态方法的工作场景数量有限。此外，它仍然将更高特权的团队作为瓶颈，因为他们是需要构建和维护按钮和底层自动化的团队。仅此维护负担就限制了运营组织可以公开的静态自助服务功能的数量。

<!-- English original
<a id="ref-idm45637753721688"></a>To maximize the effectiveness of self-service, the ability to both define and execute automated procedures needs to be provided, as demonstrated in [Figure 10-7](#ref-traditional_ticket_driven_request_fulfill). Of course, you need to put constraints in place to enforce security boundaries and help prevent mistakes, but providing the ability to define <em>and</em> execute delivers the most value.
-->

<a id="ref-idm45637753721688"></a>为了最大限度地提高自助服务的有效性，需要提供定义和执行自动化程序的能力，如 [图 10-7](#ref-traditional_ticket_driven_request_fulfill) 所示。当然，您需要设置约束来强制执行安全边界并帮助防止错误，但提供定义 <em>和</em> 的能力提供了最大的价值。

<!-- English original
<a id="ref-traditional_ticket_driven_request_fulfill"></a>
-->

<a id="ref-traditional_ticket_driven_request_fulfill"></a>

<!-- English original
![Traditional ticket-driven request fulfillment versus full self-service.](assets/ssre_1007.png)
-->

![传统的票务驱动请求履行与完全自助服务。](assets/ssre_1007.png)

<!-- English original
<em>Figure 10-7. Traditional ticket-driven request fulfillment versus full self-service</em>
-->

<em>图 10-7　传统的票务驱动请求履行与全套自助服务</em>

<!-- English original
<a id="ref-idm45637753715880"></a><a id="ref-idm45637753714568"></a>For example, consider the [Elastic Compute Cloud (EC2)](https://aws.amazon.com/ec2/) service from Amazon Web Services (AWS). The ability to press a button and get a running virtual machine was interesting. However, the ability to control your own destiny by making your own machine images (AMIs) and configuration was revolutionary. It empowered individuals and allowed teams to decouple and move at their own pace. However, it isn’t unfettered access. Users are constrained for security reasons by both [AWS and their own self-selected security policies](https://docs.aws.amazon.com/IAM/latest/UserGuide/introduction.html). Users are also constrained in their choices to provide “guardrails” to keep users of the system from making some types of mistakes or impacting performance of other users. In this example, the ability to define and execute automation is pushed to end users and governance is shared by the operators (AWS in this case) and end users.
-->

<a id="ref-idm45637753715880"></a><a id="ref-idm45637753714568"></a>例如，考虑来自 Amazon Web Services (AWS) 的 [弹性计算云 (EC2)](https://aws.amazon.com/ec2/) 服务。按下按钮并获得正在运行的虚拟机的能力很有趣。但是，通过制作自己的机器图像 (AMI) 和配置来控制自己的命运的能力是革命性的。它赋予了个人权力，并允许团队按照自己的节奏分离和移动。但是，它不是不受约束的访问权限。出于安全原因，用户受到 [AWS 和他们自己选择的安全策略的约束](https://docs.aws.amazon.com/IAM/latest/UserGuide/introduction.html)。用户还被限制在他们的选择中提供“护栏”，以防止系统用户犯一些类型的错误或影响其他用户的性能。在此示例中，定义和执行自动化的能力被推送到最终用户，并且由运营商（在本例中为 AWS）和最终用户共享治理。

<!-- English original
To maximize the value of self-service in the enterprise, replicate this pattern of moving the ability to define and execute automation to wherever in the organization it will improve the flow of work.
-->

为了最大限度地提高企业自助服务的价值，将定义和执行自动化的能力复制到组织中的任何地方，从而改善工作流程。

<!-- English original
<a id="ref-self_service_helps_sres_in_multiple_ways"></a>
-->

<a id="ref-self_service_helps_sres_in_multiple_ways"></a>

<!-- English original
### Self-Service Helps SREs in Multiple Ways
-->

### 自助服务以多种方式帮助 SRE

<!-- English original
<a id="ref-idm45637753709896"></a>Within an enterprise, effective self-service capabilities are a boost to SRE efforts. The following is a list of some of the benefits:
-->

<a id="ref-idm45637753709896"></a>在企业内，有效的自助服务能力是 SRE 努力的推动力。以下是一些好处的列表：

<!-- English original
**Reduces toil**
-->

**减少琐碎事务**

<!-- English original
<a id="ref-idm45637753707272"></a>With few exceptions, fielding repetitive requests is toil. Having effective self-service capabilities can help SREs reduce toil by quickly turning around automation to reduce those repetitive requests. Often repetitive requests do not follow the same pattern each time, and this can undermine an SRE’s ability to set up reusable automation. If you can set up the right primitives and then give requestors the ability and permission to create their own automated procedures, you can create self-service for an even broader set of repetitive requests. Examining which self-service processes end up being built can also indicate to both SREs and developers where their current engineering efforts should be focused to reduce the need for future intervention.
-->

<a id="ref-idm45637753707272"></a>除了少数例外，处理重复请求是琐碎事务。拥有有效的自助服务功能可以通过快速扭转自动化来减少重复请求来帮助 SRE 减少琐碎事务。通常重复请求不会每次都遵循相同的模式，这可能会破坏 SRE 建立可重用自动化的能力。如果您可以设置正确的原语，然后授予请求者创建自己的自动化程序的能力和权限，您可以为更广泛的重复请求创建自助服务。检查最终构建哪些自助服务流程也可以向 SRE 和开发人员表明，他们当前的工程工作应该集中在哪些方面，以减少对未来干预的需求。

<!-- English original
**Alleviates security and compliance concerns**
-->

**减轻安全和合规性问题**

<!-- English original
<a id="ref-idm45637753701944"></a>Security and regulatory compliance are unavoidable facts of life in the enterprise. Whether it is organizational scar tissue from past problems, a response to industry fears, or a directive from an auditor, your SRE transformation will need to work within existing security and compliance requirements. I do not advise trying to introduce a new operations model and question existing security or compliance policies. Pick your battles.
-->

<a id="ref-idm45637753701944"></a>安全和合规性是企业中不可避免的事实。无论是来自过去问题的组织疤痕组织、对行业恐惧的反应，还是来自审计师的指令，您的 SRE 转型都需要在现有的安全性和合规性要求范围内工作。我不建议尝试引入新的运营模型并质疑现有的安全性或合规性策略。选择你的战斗。

<!-- English original
Self-service capabilities can provide both a system of record for operations activity and a point of policy enforcement. You can use the same self-service mechanisms within teams and across team boundaries. This will give you both the ability to track operational activity to meet compliance requirements and a way to safely expand the distribution of access privilege. By doing so, SREs can work across a wider scope of your infrastructure than was previously permitted. This also enables your traditionally nonoperations colleagues to participate in operations activity without opening tickets for others to do it for them.
-->

自助服务功能既可以为运营活动提供记录系统，也可以提供策略执行点。您可以在团队中和跨团队边界使用相同的自助服务机制。这将使您能够跟踪运营活动以满足合规性要求，并能够安全地扩展访问权限的分布。通过这样做，SRE 可以在比以前允许的更广泛的基础设施中工作。这也使您传统上的非运营同事能够参与运营活动，而无需为其他人打开门票。

<!-- English original
<a id="ref-idm45637753687400"></a>Separation of duties is a standard requirement of most enterprises. No matter if it is to comply with specific regulations (e.g., [PCI DSS Requirement 6.4](https://www.pcisecuritystandards.org/documents/PCI_DSS_v3-2.pdf)) or to satisfy more general regulatory controls, separation of duties can interfere with a team’s plans to take cross-functional ownership of the development, testing, and operations of a service.
-->

<a id="ref-idm45637753687400"></a>职责分离是大多数企业的标准要求。不管它是否符合特定的规定（例如，[PCI DSS 要求 6.4](https://www.pcisecuritystandards.org/documents/PCI_DSS_v3-2.pdf)) 或为了满足更一般的监管控制，职责分离可能会干扰团队对服务的开发、测试和运营进行跨职能所有权的计划。

<!-- English original
Self-service tooling can help by providing a mechanism through which a person in a development role can create a procedure that someone in an operations role can quickly vet and execute. Also, those in privileged operations roles can create preapproved, limited self-service capabilities that can be executed on demand by those in nonprivileged roles (e.g., development or QA roles). You can often persuade auditors that this form of self-service still meets a separation of duties requirement because the operations role sets up the procedure, grants specific access, and receives the logs and notification of its use.
-->

自助服务工具可以通过提供一种机制来提供帮助，通过该机制，一个开发角色的人可以创建一个操作角色的人可以快速审查和执行的过程。此外，那些处于特权运营角色的人可以创建预先批准的、有限的自助服务功能，这些功能可以由非特权角色（例如，开发或 QA 角色）的人按需执行。您通常可以说服审计师这种形式的自助服务仍然满足职责分离要求，因为操作角色设置了程序、授予特定访问权限并接收日志和使用通知。

<!-- English original
Security concerns are also the culprit behind many of today’s repetitive requests that can be labeled as toil. Purely for security reasons, people are currently being forced into queues and are waiting for someone to do something for them. Self-service, done correctly, gives the requesters the ability to take action themselves. You can maintain security postures through fine-grained access control, full logging, and automated notifications.
-->

安全问题也是当今许多可被标记为琐碎事务的重复请求的罪魁祸首。纯粹出于安全原因，人们目前被迫排队，等待有人为他们做点什么。正确完成的自助服务使请求者能够自己采取行动。您可以通过细粒度的访问控制、完整的日志记录和自动通知来维护安全状态。

<!-- English original
**Improves incident response**
-->

**改善事件响应**

<!-- English original
Self-service capabilities are helpful for capturing a team’s best practices as checklists and automated runbooks. When responding to incidents, checklists can improve both individual and team performance. Setting up checklists as automated runbooks not only encourages consistency but also allows running the checklists—and watching the output—to be a group activity.
-->

自助服务功能有助于捕获团队的最佳实践作为清单和自动运行手册。在响应事件时，清单可以提高个人和团队的绩效。将清单设置为自动运行簿不仅鼓励一致性，而且允许运行检查表（并观察输出）成为一项小组活动。

<!-- English original
**Maximizes the value of standard services and infrastructure**
-->

**最大化标准服务和基础设施的价值**

<!-- English original
It is considered a best practice for SRE teams to use some of their engineering time to build and maintain standard infrastructure (e.g., platforms and environments) and operations services (e.g., deployment systems and observability). The better the self-service capabilities are, the more an organization will be able to leverage these standard components and services.
-->

SRE 团队利用他们的一些工程时间来构建和维护标准基础设施（例如平台和环境）和运营服务（例如，部署系统和可观测性）被认为是最佳实践。自助服务能力越好，组织就越能利用这些标准组件和服务。

<!-- English original
<a id="ref-operations_as_a_service"></a>
-->

<a id="ref-operations_as_a_service"></a>

<!-- English original
### Operations as a Service
-->

### 运维即服务

<!-- English original
<a id="ref-idm45637753696600"></a><a id="ref-idm45637753694456"></a>If you examine companies that both employ an SRE style of operations and are regarded as high performers by their peers, you will find that they have often built custom-purpose tooling to enable self-service capabilities. For example, look at Netflix’s combination of Spinnaker,<sup><a id="ref-idm45637753693064-marker"></a>[9](#ref-idm45637753693064)</sup> Winston,<sup><a id="ref-idm45637753685272-marker"></a>[10](#ref-idm45637753685272)</sup> and Bolt.<sup><a id="ref-idm45637753681480-marker"></a>[11](#ref-idm45637753681480)</sup> These were originally purpose-built tools developed from the ground up for Netflix’s focused, purpose-built organization. Enterprises will probably find that they need more generic self-service capabilities to embrace the heterogeneity that comes from decades of acquisition and accumulation.
-->

<a id="ref-idm45637753696600"></a><a id="ref-idm45637753694456"></a>如果您检查既采用 SRE 运营方式并被同行视为高绩效的公司，您会发现他们经常构建定制工具来实现自助服务功能。例如，看看 Netflix 的 Spinnaker、<sup><a id="ref-idm45637753693064-marker"></a>[9](#ref-idm45637753693064)</sup> Winston、<sup><a id="ref-idm45637753685272-marker"></a>[10](#ref-idm45637753685272)</sup> 和 Bolt.<sup><a id="ref-idm45637753681480-marker"></a>[11](#ref-idm45637753681480)</sup> 的组合。这些最初是为 Netflix 专注的、专门构建的组织从头开始开发的专用工具。企业可能会发现他们需要更多通用的自助服务能力来拥抱来自数十年收购和积累的异质性。

<!-- English original
Operations as a Service (OaaS) is a generic and deceptively simple design pattern for creating generic self-service operations capabilities. The basic idea of [OaaS](https://www.rundeck.com/oaas-guide) is that it is a platform for safely distributing the ability to both define and execute automated procedures, as shown in [Figure 10-8](#ref-overview_of_oaas_design_pattern).
-->

操作即服务 (OAAS) 是一种通用且看似简单的设计模式，用于创建通用的自助操作功能。[OAAS](https://www.rundeck.com/oaas-guide) 的基本思想是它是一个安全地分配定义和执行自动化过程的能力的平台，如 [图 10-8](#ref-overview_of_oaas_design_pattern) 所示。

<!-- English original
<a id="ref-overview_of_oaas_design_pattern"></a>
-->

<a id="ref-overview_of_oaas_design_pattern"></a>

<!-- English original
![Overview of OaaS design pattern.](assets/ssre_1008.png)
-->

![OAAS 设计模式概述。](assets/ssre_1008.png)

<!-- English original
<em>Figure 10-8. Overview of OaaS design pattern</em>
-->

<em>图 10-8　OAAS 设计模式概述</em>

<!-- English original
Critical to the success of this design pattern is the requirement that the platform both is lightweight and works with any popular scripting language or tool. Forcing teams to standardize on one language or automation framework just isn’t realistic given the heterogeneous nature of modern enterprises. In fact, it is not just unrealistic, it can actually slow an organization down. Teams need to be able to use the automation languages and tools that they want (or inherited) while allowing for other tools to orchestrate procedures across those underlying frameworks and languages.
-->

这种设计模式成功的关键是该平台既轻量又适用于任何流行的脚本语言或工具。鉴于现代企业的异质性，强迫团队在一种语言或自动化框架上标准化是不现实的。事实上，它不仅仅是不切实际的，它实际上会减慢组织的速度。团队需要能够使用他们想要（或继承）的自动化语言和工具，同时允许其他工具在这些基础框架和语言之间编排过程。

<!-- English original
Access control and auditability are also critical to the success of this design pattern. For any solution to thrive in the enterprise, ultimate control needs to remain with people and teams that are deemed to have a higher level of access privilege.
-->

访问控制和可审计性对于这种设计模式的成功也至关重要。对于在企业中蓬勃发展的任何解决方案，最终控制需要留在被认为具有更高访问权限的人员和团队中。

<!-- English original
OaaS efforts have the best chance of exceeding expectations when paired with monitoring and observability projects. Implementation projects tend to focus heavily on automation. However, when the project progresses, many organizations discover that visibility into operational health, state, and configuration is lacking. Metaphorically speaking, they are distributing the keys to the car without giving people the capability to see where they are going. To avoid this problem, put equal emphasis from the beginning on both “the view” and “the do.”
-->

在与监测和可观测性项目配对时，OAAS 的努力最有可能超出预期。实施项目倾向于专注于自动化。然而，当项目进行时，许多组织发现缺乏对运营健康、状态和配置的可见性。比喻说，他们正在分配汽车的钥匙，而没有让人们看到他们要去哪里。为避免这个问题，从一开始就把“观点”和“做”都同等强调。

<!-- English original
The OaaS design pattern should be compatible with any operations operating model. Whether you are moving to cross-functional teams ([Figure 10-9](#ref-oaas_design_pattern_with_a_cross_function)) or staying with closer to a traditional development and operations organization divide ([Figure 10-10](#ref-oaas_design_pattern_with_a_more_tradition)), developing your organization’s self-service capabilities will pay dividends.<a id="ref-idm45637753672856"></a><a id="ref-idm45637753673768"></a><a id="ref-idm45637753671208"></a>
-->

OAAS 设计模式应与任何操作模式兼容。无论您是转到跨职能团队（[图 10-9](#ref-oaas_design_pattern_with_a_cross_function)）还是与传统的开发和运营组织分歧更近（[图 10-10](#ref-oaas_design_pattern_with_a_more_tradition)），发展贵组织的自助服务能力将付费股息。<a id="ref-idm45637753672856"></a><a id="ref-idm45637753673768"></a><a id="ref-idm45637753671208"></a>

<!-- English original
<a id="ref-oaas_design_pattern_with_a_cross_function"></a>
-->

<a id="ref-oaas_design_pattern_with_a_cross_function"></a>

<!-- English original
![OaaS design pattern with a cross-functional teams organizational model.](assets/ssre_1009.png)
-->

![具有跨职能团队组织模型的 OAAS 设计模式。](assets/ssre_1009.png)

<!-- English original
<em>Figure 10-9. OaaS design pattern with a cross-functional teams organizational model</em>
-->

<em>图 10-9　具有跨职能团队组织模型的 OAAS 设计模式</em>

<!-- English original
<a id="ref-oaas_design_pattern_with_a_more_tradition"></a>
-->

<a id="ref-oaas_design_pattern_with_a_more_tradition"></a>

<!-- English original
![OaaS design pattern with a more traditional development and Ops/SRE split organizational model.](assets/ssre_1010.png)
-->

![具有更传统开发和 OPS/SRE 分裂组织模式的 OAAS 设计模式。](assets/ssre_1010.png)

<!-- English original
<em>Figure 10-10. OaaS design pattern with a more traditional development and Ops/SRE split organizational model</em>
-->

<em>图 10-10　具有更传统开发和 OPS/SRE 分裂组织模式的 OAAS 设计模式</em>

<!-- English original
<a id="ref-error_budgetscomma_toil_limitscomma_and_o"></a>
-->

<a id="ref-error_budgetscomma_toil_limitscomma_and_o"></a>

<!-- English original
## Error Budgets, Toil Limits, and Other Tools for Empowering Humans
-->

## 错误预算、琐碎事务上限及其他帮助工程师的工具

<!-- English original
One of the more powerful developments to come out of the SRE movement is the popularization of a set of management concepts that formalize the expectations around an organization’s operational activity. For those who work in companies that had an SRE model from inception, the following ideas might be self-evident. For those who work in traditional enterprise IT operations, these ideas often highlight how much of a departure the SRE model is from traditional operations beliefs and practices.
-->

SRE 运动中产生的更强大的发展之一是普及一组管理概念，这些概念将对组织运营活动的期望进行形式化。对于那些从一开始就拥有 SRE 模型的公司工作的人来说，以下想法可能是不言而喻的。对于那些在传统企业 IT 运营中工作的人来说，这些想法通常强调 SRE 模型与传统运营信念和实践有多大的不同。

<!-- English original
<a id="ref-error_budgets"></a>
-->

<a id="ref-error_budgets"></a>

<!-- English original
### Error Budgets
-->

### 错误预算

<!-- English original
<a id="ref-ch10.html22"></a><a id="ref-ch10.html23"></a>There are often tensions in an organization over how much risk is tolerable for a particular service and who is responsible when the <a id="ref-idm45637753654136"></a>Service-Level Objectives (SLOs) are not met. In traditional enterprise divides, the product end of a company is incentivized to go faster, and the operations end is incentivized to avoid downtime and other performance problems. This is the type of mismatch in incentives that encourages silos to form. How do you keep both interests aligned? How do you keep all roles investing in both speed and reliability?
-->

<a id="ref-ch10.html22"></a><a id="ref-ch10.html23"></a>组织中经常存在关于特定服务可以承受多少风险以及当 <a id="ref-idm45637753654136"></a> 服务等级目标 (SLO) 未达到时谁负责的紧张局势。在传统的企业分歧中，公司的产品端被激励加快运转，运营端被激励以避免停机时间和其他性能问题。这是鼓励形成筒仓的激励措施中的不匹配类型。你如何使两个利益保持一致？您如何让所有角色都投资于速度和可靠性？

<!-- English original
Error budgets are a framework for measuring, and utilizing, allowable risk. Specifically, it is the gap between theoretically perfect reliability and an acceptable SLO agreed upon by business and technology stakeholders. Error budgets provide a framework to negotiate with the business on how much failure is acceptable and still be able to meet the needs of the business.
-->

错误预算是衡量和利用允许风险的框架。具体来说，它是理论上完美的可靠性和商业和技术利益相关方同意的可接受的 SLO 之间的差距。错误预算提供了一个框架，可以与企业协商多少失败是可以接受的，并且仍然能够满足业务的需求。

<!-- English original
It is not an accident that the metaphor of a budget is used. Budgets are a representation of currency that is available to be spent. That is the same with error budgets. Developers and SREs can use that budget in attempts to move the business forward. If a service has a small error budget, developers and SREs must be more conservative to favor stability. If a service has a bigger error budget, developers and SREs can be more aggressive and favor speed and production experimentation. As with other types of budgets, the negotiation is about how to best spend it—and in some cases, don’t spend it at all (see [Figure 10-11](#ref-error_budget_is_the_difference_between_pe)).
-->

使用预算的隐喻并非偶然。预算是可供花费的货币的代表。这与错误预算相同。开发人员和 SRE 可以使用该预算来推动业务向前发展。如果一个服务的错误预算很小，开发人员和 SRE 必须更加保守以支持稳定性。如果一个服务有更大的错误预算，开发人员和 SRE 可能会更积极，有利于速度和生产实验。与其他类型的预算一样，谈判是关于如何最好地使用它——在某些情况下，不要花掉它（参见 [图 10-11](#ref-error_budget_is_the_difference_between_pe)）。

<!-- English original
<a id="ref-error_budget_is_the_difference_between_pe"></a>
-->

<a id="ref-error_budget_is_the_difference_between_pe"></a>

<!-- English original
![Error budget is the difference between perfection and the agreed-upon SLO.](assets/ssre_1011.png)
-->

![错误预算是完美与商定的 SLO 之间的区别。](assets/ssre_1011.png)

<!-- English original
<em>Figure 10-11. Error budget is the difference between perfection and the agreed-upon SLO</em>
-->

<em>图 10-11　错误预算是完美与商定的 SLO 之间的区别</em>

<!-- English original
What happens if you exceed the error budget? Error budgets are attached to a service, not a particular role. All roles involved with the service must respect the budget. For example, if the error budget is violated due to aggressive or problematic change, those in development roles need to adapt their behavior (including often taking over more operational responsibility) and adapt the service to perform within the error budget allotted.
-->

如果您超过错误预算会发生什么？错误预算附加到服务，而不是特定角色。与服务有关的所有角色都必须尊重预算。例如，如果由于积极或有问题的变化而违反了错误预算，则那些处于开发角色的人需要调整他们的行为（包括经常接管更多的运营责任），并使服务适应在分配的错误预算内执行。

<!-- English original
<a id="ref-idm45637753638536"></a>This is a sharp contrast to the traditional business-mandated Service-Level Agreements (SLAs) found in enterprise IT operations. If those traditional SLAs were broken, operations (in a service provider role) incurred the penalty and development—already on to their next project—usually did not. Also, the concept of a Service-Level Indicator (SLI; quantifiable performance measure), an SLO (performance target), and the error budget (current amount above the SLO) is more nuanced and pragmatic than traditional SLA approaches. You need to be sure that teams coming from traditional operations cultures understand the differences.<a id="ref-idm45637753643224"></a><a id="ref-idm45637753641672"></a>
-->

<a id="ref-idm45637753638536"></a>这与企业 IT 运营中的传统业务授权服务等级协议 (SLA) 形成鲜明对比。如果那些传统的 SLA 被破坏，运营（担任服务提供商角色）通常不会受到惩罚和开发——已经在他们的下一个项目上。此外，服务等级指标（SLI；可量化绩效衡量标准）、SLO（绩效目标）和错误预算（SLO 上的当前金额）的概念比传统的 SLA 方法更加微妙和实用。您需要确保来自传统运营文化的团队了解其中的差异。<a id="ref-idm45637753643224"></a><a id="ref-idm45637753641672"></a>

<!-- English original
<a id="ref-toil_limits"></a>
-->

<a id="ref-toil_limits"></a>

<!-- English original
### Toil Limits
-->

### 琐碎事务的上限

<!-- English original
<a id="ref-idm45637753647256"></a><a id="ref-idm45637753645400"></a>Toil limits are another concept that challenges traditional operations thinking. I have already covered why toil undermines the SRE function. Defining a limit on the amount of toil that is to be undertaken by an individual SRE or team both makes a statement about priorities and protects an individual or team’s capacity to do engineering work.
-->

<a id="ref-idm45637753647256"></a><a id="ref-idm45637753645400"></a>琐碎事务限制是挑战传统运营思维的另一个概念。我已经介绍了为什么琐碎事务会破坏 SRE 功能。定义对 SRE 或团队将要承担的琐碎事务数量的限制，既能说明优先级，又保护个人或团队从事工程工作的能力。

<!-- English original
Toil limits are also indicators of a team’s health. If a team’s toil exceeds a predetermined threshold (e.g., Google’s default limit of 50% of an engineer’s capacity), the organization can swarm to find out ways to help rectify the situation. Like error budgets, toil limits help SREs reach an agreement on expected behavior, provide clear signals when help is needed, and avoid being overrun by non-value-adding repetitive work. In a traditional IT operations culture, teams rarely have these types of protections.
-->

琐碎事务限制也是团队健康状况的指标。如果一个团队的琐碎事务超过了预定的阈值（例如，Google 的默认限制为工程师的 50% 的容量），组织可以蜂拥而至，以找出帮助纠正这种情况的方法。与错误预算一样，琐碎事务限制有助于 SRE 就预期行为达成协议，在需要帮助时提供明确的信号，并避免被非增值重复工作所占用。在传统的 IT 运营文化中，团队很少有这些类型的保护。

<!-- English original
The concept of toil is largely absent from traditional enterprise operations culture (despite high levels of what you can now identify as toil). For people working in modern SRE-inspired organizations, toil feels bad. The urge is to find ways to eliminate it, and your colleagues support the effort. In traditional enterprise culture, toil is, at best, considered a “nice to fix” item and, at worst, just accepted.
-->

琐碎事务的概念在传统的企业运营文化中基本上没有（尽管您现在可以将其识别为琐碎事务的水平很高）。对于在受 SRE 启发的现代组织工作的人来说，琐碎事务感觉很糟糕。冲动是找到消除它的方法，你的同事支持这项工作。在传统的企业文化中，琐碎事务充其量被认为是一个“好修复”的项目，最坏的情况是被接受。

<!-- English original
When introducing toil limits, you will need to educate your people to socialize the concept of toil and to get them to understand why toil is destructive to both the individual and the organization.
-->

在引入琐碎事务限制时，您需要教育您的员工对琐碎事务的概念进行社交化，并让他们了解为什么琐碎事务对个人和组织都具有破坏性。

<!-- English original
<a id="ref-leverage_existing_enthusiasm_for_devops"></a>
-->

<a id="ref-leverage_existing_enthusiasm_for_devops"></a>

<!-- English original
### Leverage Existing Enthusiasm for DevOps
-->

### 利用现有的对 DevOps 的热情

<!-- English original
<a id="ref-idm45637753629736"></a><a id="ref-idm45637753635960"></a>Although DevOps was once the exclusive domain of web-scale startups, it has become an accepted ideal in most enterprises. <a id="ref-idm45637753634824"></a>Born in 2009, DevOps is a broad cultural and professional movement focused on “world-class quality, reliability, stability, and security at ever lower cost and effort; and accelerated flow and reliability throughout the technology value stream.”<sup><a id="ref-ch10fn8-marker"></a>[12](#ref-ch10fn8)</sup>
-->

<a id="ref-idm45637753629736"></a><a id="ref-idm45637753635960"></a>尽管 DevOps 曾经是 Web 规模初创公司的独家领域，但它已成为大多数企业公认的理想。<a id="ref-idm45637753634824"></a>DevOps 出生于 2009 年，是一个广泛的文化和专业运动，专注于“以更低的成本和精力实现世界级的质量、可靠性、稳定性和安全性；以及整个技术价值流的加速流动和可靠性”。<sup><a id="ref-ch10fn8-marker"></a>[12](#ref-ch10fn8)</sup>

<!-- English original
There is quite a bit of overlap between the goals of DevOps and SRE. There is also quite a bit of overlap between the theoretical underpinnings of DevOps and SRE. <a id="ref-idm45637753623144"></a>Benjamin Treynor Sloss, the Google leader who first coined the term SRE and presided over the codification of Google’s SRE practices, sees a clear overlap between DevOps and SRE:
-->

DevOps 和 SRE 的目标之间存在相当多的重叠。DevOps 和 SRE 的理论基础之间也存在相当多的重叠。<a id="ref-idm45637753623144"></a>Benjamin Treynor Sloss是 Google 领导者，他首先创造了 SRE 这个词，并主持了 GoogleSRE 实践的编纂，他看到了 DevOps 和 SRE 之间的明显重叠：

<!-- English original
> One could view DevOps as a generalization of several core SRE principles to a wider range of organizations, management structures, and personnel. One could equivalently view SRE as a specific implementation of DevOps with some idiosyncratic extensions.<sup><a id="ref-ch10fn9-marker"></a>[13](#ref-ch10fn9)</sup>
-->

> 人们可以将 DevOps 视为对更广泛的组织、管理结构和人员的几项核心 SRE 原则的概括。人们可以将 SRE 视为具有一些特殊扩展的 DevOps 的特定实现。<sup><a id="ref-ch10fn9-marker"></a>[13](#ref-ch10fn9)</sup>

<!-- English original
Within the enterprise, DevOps has been applied most often to the limited scope that starts with software development and moves through the service delivery pipeline (from source code check-in to automated deployment). In these enterprises, the penetration of the DevOps transformation is minimal beyond deployment and the bulk of operations practices have remained unchanged. SRE is an opportunity to leverage the momentum started by DevOps and continue the transformation efforts throughout to the rest of the post-deployment life cycle.
-->

在企业中，DevOps 最常被应用于从软件开发开始并通过服务交付管道（从源代码签到到自动化部署）的有限范围。在这些企业中，DevOps 转型的渗透率在部署之后的渗透率很小，而且大部分运营实践都保持不变。SRE 是一个机会，可以利用 DevOps 发起的势头，并在部署后生命周期的其余部分继续进行转型工作。

<!-- English original
I recommend looking for DevOps momentum in your organization and aligning your SRE transformation efforts. There are lessons that each can learn from the other. Working both Dev-toward-Ops (DevOps) and Ops-toward-Dev (SRE) will give your company’s transformation the best chance of success.
-->

我建议在您的组织中寻找 DevOps Momentum 并调整您的 SRE 转型工作。每个人都可以从另一个方面吸取教训。同时工作到开发者（DevOps）和 Ops-Toward-Dev（SRE）将为您的公司转型提供最佳成功机会。

<!-- English original
<a id="ref-unify_backlogs_and_protect_capacity"></a>
-->

<a id="ref-unify_backlogs_and_protect_capacity"></a>

<!-- English original
### Unify Backlogs and Protect Capacity
-->

### 统一待办事项并为工程工作保留容量

<!-- English original
<a id="ref-idm45637753611496"></a><a id="ref-idm45637753610424"></a><a id="ref-idm45637753617848"></a>The concept of working from a single, well-managed backlog and protecting a team’s capacity did not start with the SRE movement. These are both fundamental Lean concepts for improving the flow of work and are popular in both the Agile and DevOps communities. These concepts are a lot less prevalent in traditional operations cultures but can be extremely useful for managing the work of—and protecting—teams transitioning to SRE.
-->

<a id="ref-idm45637753611496"></a><a id="ref-idm45637753610424"></a><a id="ref-idm45637753617848"></a>从单一的、管理良好的积压工作和保护团队能力的概念并不是从 SRE 运动开始的。这些都是改善工作流程的基本精益概念，并且在敏捷和 DevOps 社区中都很受欢迎。这些概念在传统运营文化中的普遍性要低得多，但对于管理过渡到 SRE 的团队的工作和保护非常有用。

<!-- English original
SRE work, by definition, is a mix of planned and unplanned work. This mix of work types is among the most difficult to manage. Planned and unplanned work are different modes of working and do not mix well. Having different backlogs for each type of work makes things even worse. It is like serving multiple masters at the same time. It is easy to be pulled in too many directions or to be completely run over by the competing demands.
-->

根据定义，SRE 工作是计划中和计划外的工作的组合。这种工作类型的组合是最难管理的。计划和计划外的工作是不同的工作方式，不能很好地混合。每种类型的工作都有不同的积压工作使情况变得更糟。这就像同时为多个主人提供服务一样。很容易被拉向太多的方向或完全被竞争的需求碾压。

<!-- English original
Engineers working in traditional IT operations organizations often have multiple backlogs with different sources of work managed in different ways. There is one system through which formal project work comes to them. Then there can be another way the team maintains a backlog and manages engineering work that doesn’t bubble up to a formal project. Then, of course, there is a different way that interrupt-driven requests, like incidents, are handled.
-->

在传统 IT 运营组织中工作的工程师通常有多个积压工作，其中不同的工作来源以不同的方式管理。有一个系统可以通过正式的项目工作来到他们身边。然后，团队可以通过另一种方式维护积压工作，并管理不会冒泡到正式项目的工程工作。然后，当然，处理中断驱动的请求（如事件）的处理方式不同。

<!-- English original
Moving each team to a single, unified (planned + unplanned) backlog pays dividends. Rather than the constant tension between valuable planned work and necessary unplanned work, unified backlogs make prioritization and trade-offs clear. Unified backlogs also make it easier to reserve capacity for unplanned work (really another type of “budget”).
-->

将每个团队转移到一个统一的（计划的 + 计划外的）积压工作中，会带来回报。统一的积压工作不是有价值的计划工作和必要的计划外工作之间的持续紧张关系，而是明确了优先级和权衡。统一的积压工作还使为计划外工作（实际上是另一种类型的“预算”）预留能力变得更加容易。

<!-- English original
<a id="ref-idm45637753601000"></a><em>Kanban</em> is a management methodology that features ideas like unified backlogs and protected capacity. Kanban has been shown to significantly improve the flow of work in organizations with mixed types of work. The writing and presentations of longtime Kanban expert and author [Dominica DeGrandis](http://ddegrandis.com) are a good place to start, as she is one of the pioneers in the application of Kanban to operations organizations.
-->

<a id="ref-idm45637753601000"></a><em>Kanban</em> 是一种管理方法，它以统一的积压和受保护的能力等思想为特色。看板已被证明可以显着改善混合类型工作组织的工作流程。长期看板专家和作者 [Dominica Degrandis](http://ddegrandis.com) 的写作和演示是一个很好的起点，因为她是将看板应用于运营组织的先驱之一。

<!-- English original
<a id="ref-psychological_safety_and_human_factors"></a>
-->

<a id="ref-psychological_safety_and_human_factors"></a>

<!-- English original
### Psychological Safety and Human Factors
-->

### 心理安全感与人为因素

<!-- English original
<a id="ref-idm45637753607096"></a>It might now seem like common sense that optimizing the performance of your most important assets, your people, is critical to the success of any technology business. However, this was not always the case. If you have been in the IT operations industry long enough, you have seen traditional operations cultures that treated its people like interchangeable cogs. If a cog wore out, it must not have been tough enough! If the machine broke, there must be a cog to blame! Cogs are just parts, so keep looking elsewhere for the cheapest supplier of cogs!
-->

<a id="ref-idm45637753607096"></a>现在似乎常识是，优化您最重要的资产（员工）的性能对任何技术业务的成功都至关重要。然而，情况并非总是如此。如果您在 IT 运营行业工作的时间足够长，您就已经看到传统的运营文化将其人员视为可互换的齿轮。如果一个齿轮磨损了，它一定不够坚固！如果机器坏了，一定要有一个齿轮的罪魁祸首！齿轮只是零件，因此请继续寻找最便宜的齿轮供应商！

<!-- English original
If you want to build a highly effective, fast-moving organization, you need a culture that empowers your people to engage in reasonable risk-taking, bring up bad news to superiors, engage in creativity, and support their coworkers. Psychological safety and human factors<sup><a id="ref-idm45637753614840-marker"></a>[14](#ref-idm45637753614840)</sup> are related fields of study that are much broader than IT but have a lot to offer to our industry. From examinations of airplane disasters to medical tragedies, there is a reusable body of knowledge on how to maximize human performance in stressful, complex situations.<a id="ref-idm45637753604600"></a>
-->

如果您想建立一个高效、快速发展的组织，您需要一种文化，使您的员工能够参与合理的冒险、向上级提出坏消息、发挥创造力并支持他们的同事。心理安全和人为因素<sup><a id="ref-idm45637753614840-marker"></a>[14](#ref-idm45637753614840)</sup>是相关的研究领域，它们比它更广泛，但对我们的行业有很多东西可以提供。从对飞机灾难的检查到医疗悲剧，关于如何在压力重重、复杂的情况下最大限度地提高人类表现的知识有着可重复使用的知识体系。<a id="ref-idm45637753604600"></a>

<!-- English original
<a id="ref-join_the_movement"></a>
-->

<a id="ref-join_the_movement"></a>

<!-- English original
## Join the Movement
-->

## 加入运动

<!-- English original
We are working during a unique moment in IT operations history. Although we often get new technologies and tools, rarely do we get an opportunity to reshape the structure, behaviors, and culture of operations. This is an opportunity to improve the work lives of operations professionals around the globe <em>and</em> improve outcomes for their employers.
-->

我们在 IT 运营历史上的一个独特时刻工作。尽管我们经常获得新的技术和工具，但我们很少有机会重塑运营的结构、行为和文化。这是一个改善全球运营专业人员工作生活的机会 <em>和</em> 改善雇主的成果。

<!-- English original
SRE is a continuously evolving practitioner-led movement. The best part of a practitioner-led movement is that you can be a part of it. Whether it is online or in person at conferences or meetups, join in.
-->

SRE 是一个不断发展的从业者主导的运动。由从业者主导的运动中最好的部分是你可以成为其中的一部分。无论是在线还是在会议或聚会上亲自，请加入。

<!-- English original
As with most of IT, the early adopters and promoters tend to not be from enterprises. Don’t let this dissuade you. First, the lessons learned and the principles debated are more generally applicable than you would think. Second, enterprises might not be quick to adopt new practices, but as community acceptance grows, enterprise adoption will certainly follow. Getting involved early with SRE is a way to both prepare your skills and make your company more competitive.
-->

与大多数人一样，早期采用者和发起人往往不是来自企业。不要让这劝阻你。首先，所吸取的教训和辩论的原则比你想象的更普遍。其次，企业可能不会很快采用新的做法，但随着社区接受度的增长，企业的采用肯定会随之而来。尽早参与 SRE 是一种准备技能并使您的公司更具竞争力的方式。

<!-- English original
It doesn’t matter if you are learning from the experiences of other practitioners or validating your learnings through sharing your experiences, your participation will return more value than the effort you put in.
-->

无论您是从其他从业者的经验中学习还是通过分享您的经验来验证您的学习，您的参与都会带来比您付出的努力更多的价值。

<!-- English original
Now let’s roll up our sleeves and get to work.<a id="ref-idm45637753596584"></a><a id="ref-idm45637753596920"></a>
-->

现在让我们卷起袖子开始工作。<a id="ref-idm45637753596584"></a><a id="ref-idm45637753596920"></a>

<!-- English original
<a id="ref-idm45637753591256"></a>
-->

<a id="ref-idm45637753591256"></a>

<!-- English original
## Contributor Bio
-->

## 贡献者经历

<!-- English original
Damon Edwards is a cofounder of Rundeck Inc., the makers of Rundeck, the popular open source operations management platform. Damon was previously a managing partner at DTO Solutions, a DevOps and IT operations improvement consultancy focused on large enterprises. Damon is a frequent conference speaker, writer, and podcast host.
-->

Damon Edwards 是流行的开源运营管理平台 Rundeck 的制造商 Rundeck Inc. 的联合创始人。Damon 之前是 DTO Solutions 的管理合伙人，该公司是一家专注于大型企业的 DevOps 和 IT 运营改进咨询公司。Damon 是一位频繁的会议演讲者、作家和播客主持人。

<!-- English original
## Notes
-->

## 注释

<!-- English original
<a id="ref-ch10fn1"></a><sup>[1](#ref-ch10fn1-marker)</sup> <a id="ref-idm45637753970472"></a>Mean Time to Detect (MTTD) is the average length of time between the onset of a problem and the problem being detected. <a id="ref-idm45637753972360"></a>Mean Time to Repair (MTTR) is the average length of time between the onset of a problem and the resolution of the problem. Although these are commonly used operations metrics, their use is not without controversy. The first point of controversy is how precise of a judgment you can make using these metrics to evaluate operational performance. If no two incidents are alike, how valid is looking at an average? The other controversy is over which metric should take priority. Rapid detection can be an indicator of a system better instrumented and better understood, leading to more consistent resolution and better prevention. Rapid repair might indicate better automation or failover capabilities, and repairing/restoring is the ultimate goal in any incident.
-->

<a id="ref-ch10fn1"></a><sup>[1](#ref-ch10fn1-marker)</sup> <a id="ref-idm45637753970472"></a>平均检测时间（MTTD）是问题发作和被检测到的问题之间的平均时间长度。<a id="ref-idm45637753972360"></a>平均修复时间（MTTR）是问题发作和问题解决之间的平均时间长度。尽管这些是常用的操作指标，但它们的使用并非没有争议。争议的第一个点是您可以使用这些指标来评估运营绩效的准确性。如果没有两个事件是相同的，那么看平均值的有效性如何？另一个争议是关于哪个指标应该优先考虑。快速检测可以成为更好地检测和更好理解的系统的指标，从而实现更一致的分辨率和更好的预防。快速修复可能表明更好的自动化或故障转移功能，修复/恢复是任何事件的最终目标。

<!-- English original
<a id="ref-ch10fn2"></a><sup>[2](#ref-ch10fn2-marker)</sup> Womack, J. P., &amp; Jones, D. T. (2010). <em>Lean Thinking: Banish Waste and Create Wealth in Your Corporation</em>. Riverside: Free Press.
-->

<a id="ref-ch10fn2"></a><sup>[2](#ref-ch10fn2-marker)</sup> 沃马克，J.P.，&amp; 琼斯，D. T. (2010)。<em>精益思维：消除浪费并在您的公司中创造财富</em>。河滨：自由新闻。

<!-- English original
<a id="ref-ch10fn3"></a><sup>[3](#ref-ch10fn3-marker)</sup> Ensor, Philip. S. (1988, Spring). The Functional Silo Syndrome. <em>Target</em>. Association for Manufacturing Excellence.
-->

<a id="ref-ch10fn3"></a><sup>[3](#ref-ch10fn3-marker)</sup> 传感器，菲利普。S.（1988 年，春天）。功能性筒仓综合征。<em>目标</em>。卓越制造协会。

<!-- English original
<a id="ref-ch10fn4"></a><sup>[4](#ref-ch10fn4-marker)</sup> Reinertsen, Donald G. (2009). <em>The Principles of Product Development Flow: Second Generation Lean Product Development</em>. Redondo Beach, CA: Celeritas Publishing.
-->

<a id="ref-ch10fn4"></a><sup>[4](#ref-ch10fn4-marker)</sup> Reinertsen，唐纳德 G. (2009)。<em>产品开发流程原理：第二代精益产品开发</em>。加利福尼亚州雷东多海滩：Celeritas 出版社。

<!-- English original
<a id="ref-idm45637753836872"></a><sup>[5](#ref-idm45637753836872-marker)</sup> [<em>https://www.goldratt.com</em>](https://www.goldratt.com) and [<em>https://www.lean.org</em>](https://www.lean.org)
-->

<a id="ref-idm45637753836872"></a><sup>[5](#ref-idm45637753836872-marker)</sup> [<em>https://www.goldratt.com</em>](https://www.goldratt.com) 和 [<em>https://www.lean.org</em>](https://www.lean.org)

<!-- English original
<a id="ref-ch10fn5"></a><sup>[6](#ref-ch10fn5-marker)</sup> [“The Improvement Kata”](http://www-personal.umich.edu/~mrother/The_Improvement_Kata.html)
-->

<a id="ref-ch10fn5"></a><sup>[6](#ref-ch10fn5-marker)</sup> [“改进的卡塔”](http://www-personal.umich.edu/~mrother/The_Improvement_Kata.html)

<!-- English original
<a id="ref-ch10fn6"></a><sup>[7](#ref-ch10fn6-marker)</sup> Rother, Mike, and John Shook (2009). <em>Learning to See Value-Stream Mapping to Create Value and Eliminate Muda</em>. Cambridge, MA: Lean Enterprise Institute; Shook, John (2010). <em>Managing to Learn: Using the A3 Management Process to Solve Problems</em>, Gain Agreement, Mentor, and Lead. Cambridge, MA: Lean Enterprise Institute.
-->

<a id="ref-ch10fn6"></a><sup>[7](#ref-ch10fn6-marker)</sup> Rother, Mike 和 John Shook (2009)。<em>学习价值流映射以创造价值并消除 MUDA</em>。马萨诸塞州剑桥市：精益企业研究所；舒克，John (2010)。<em>管理学习：使用 A3 管理流程解决问题</em>，获得协议，导师和领导。马萨诸塞州剑桥市：精益企业研究所。

<!-- English original
<a id="ref-ch10fn7"></a><sup>[8](#ref-ch10fn7-marker)</sup> Rother, Mike, and John Shook. (2003). <em>Learning to See: Value-Stream Mapping to Create Value and Eliminate Muda</em>. Cambridge, MA: The Lean Enterprise Institute.
-->

<a id="ref-ch10fn7"></a><sup>[8](#ref-ch10fn7-marker)</sup> Rother, Mike 和 John Shook。（2003）。<em>学习看：价值流映射以创造价值并消除 MUDA</em>。马萨诸塞州剑桥市：精益企业研究所。

<!-- English original
<a id="ref-idm45637753693064"></a><sup>[9](#ref-idm45637753693064-marker)</sup> [<em>https://www.spinnaker.io</em>](https://www.spinnaker.io)
-->

<a id="ref-idm45637753693064"></a><sup>[9](#ref-idm45637753693064-marker)</sup> [<em>https://www.spinnaker.io</em>](https://www.spinnaker.io)

<!-- English original
<a id="ref-idm45637753685272"></a><sup>[10](#ref-idm45637753685272-marker)</sup> Netflix Technology blog, [“Introducing Winston — Event driven Diagnostic and Remediation Platform”](https://medium.com/netflix-techblog/introducing-winston-event-driven-diagnostic-and-remediation-platform-46ce39aa81cc).
-->

<a id="ref-idm45637753685272"></a><sup>[10](#ref-idm45637753685272-marker)</sup> Netflix 技术博客，[“介绍 Winston — 事件驱动的诊断和修复平台”](https://medium.com/netflix-techblog/introducing-winston-event-driven-diagnostic-and-remediation-platform-46ce39aa81cc)。

<!-- English original
<a id="ref-idm45637753681480"></a><sup>[11](#ref-idm45637753681480-marker)</sup> Netflix Technology blog, [“Introducing Bolt: On Instance Diagnostic and Remediation Platform”](https://medium.com/netflix-techblog/introducing-bolt-on-instance-diagnostic-and-remediation-platform-176651b55505)
-->

<a id="ref-idm45637753681480"></a><sup>[11](#ref-idm45637753681480-marker)</sup> Netflix 技术博客，[“简介 Bolt：实例诊断和修复平台”](https://medium.com/netflix-techblog/introducing-bolt-on-instance-diagnostic-and-remediation-platform-176651b55505)

<!-- English original
<a id="ref-ch10fn8"></a><sup>[12](#ref-ch10fn8-marker)</sup> Kim, Gene, Patrick Debois, John Willis, and Jez Humble. (2017). <em>The DevOps Handbook</em>. Portland, OR: IT Revolution Press, LLC.
-->

<a id="ref-ch10fn8"></a><sup>[12](#ref-ch10fn8-marker)</sup> 金、吉恩、Patrick Debois、John Willis 和 Jez Humble。（2017）。<em>DevOps 手册</em>。俄勒冈州波特兰市：IT 革命出版社，LLC。

<!-- English original
<a id="ref-ch10fn9"></a><sup>[13](#ref-ch10fn9-marker)</sup> <em>Site Reliability Engineering: How Google Runs Production Systems</em>, [Introduction](https://landing.google.com/sre/book/chapters/introduction.html).
-->

<a id="ref-ch10fn9"></a><sup>[13](#ref-ch10fn9-marker)</sup> <em>SRE：Google 如何运行生产系统</em>，[简介](https://landing.google.com/sre/book/chapters/introduction.html)。

<!-- English original
<a id="ref-idm45637753614840"></a><sup>[14](#ref-idm45637753614840-marker)</sup> [<em>https://www.youtube.com/watch?v=CFMJ3V4VakA</em>](https://www.youtube.com/watch?v=CFMJ3V4VakA) and [<em>http://stella.report</em>](http://stella.report)
-->

<a id="ref-idm45637753614840"></a><sup>[14](#ref-idm45637753614840-marker)</sup> [<em>https://www.youtube.com/watch?v=CFMJ3V4VakA</em>](https://www.youtube.com/watch?v=CFMJ3V4VakA) 和 [<em>http://stella.report</em>](http://stella.report)
