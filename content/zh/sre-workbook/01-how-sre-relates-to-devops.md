{
  "title": "第 1 章 SRE 与 DevOps 的关系",
  "heading": "第 1 章 SRE 与 DevOps 的关系",
  "weight": 8,
  "translationKey": "sre-workbook/01-how-sre-relates-to-devops",
  "source": "https://learning.oreilly.com/library/view/the-site-reliability/9781492029496/ch01.html",
  "previous": "00-08-preface",
  "following": "02-00-part-i-foundations"
}

> **机器翻译**：本页为机器翻译初稿，部分内容已校订。

<!-- English original
# Chapter 1. How SRE Relates to DevOps
-->

<!-- English original
<a id="ref-sre_relates_devops"></a>
-->

<a id="ref-sre_relates_devops"></a>

<!-- English original
<em>class SRE implements interface DevOps</em>
-->

<em>类 SRE 实现接口 DevOps</em>

<!-- English original
<em>By Niall Richard Murphy,<br> Liz Fong-Jones, and Betsy Beyer,<br> with Todd Underwood, Laura Nolan,<br> and Dave Rensin</em>
-->

<em>作者：Niall Richard Murphy,<br> Liz Fong-Jones, and Betsy Beyer,<br> 协作：Todd Underwood, Laura Nolan,<br> and Dave Rensin</em>

<!-- English original
Operations, as a discipline, is <em>hard</em>.<sup><a id="ref-idm140087959361648-marker"></a>[1](#ref-idm140087959361648)</sup> Not only is there the generally unsolved question of how to run systems well, but the best practices that <em>have</em> been found to work are highly context-dependent and far from widely adopted.<a id="ref-idm140087959360864"></a> There is also the largely unaddressed question of how to run operations teams well. Detailed analysis of these topics is generally thought to originate with [Operational Research](http://bit.ly/2HeARLw) devoted to improving processes and output in the Allied military during World War II, but in reality, we have been thinking about how to [operate things better for millennia](http://bit.ly/2HcEH7R).
-->

运维这门学问，确实<em>很难</em>。<sup><a id="ref-idm140087959361648-marker"></a>[1](#ref-idm140087959361648)</sup>怎样把系统运行好，至今仍没有普遍适用的答案。即使是<em>已经</em>证明有效的最佳实践，也高度依赖具体情境，远未得到广泛采用。<a id="ref-idm140087959360864"></a>至于怎样管理好运维团队，人们探讨得就更少了。一般认为，对这些问题的系统研究始于第二次世界大战期间的[运筹学](http://bit.ly/2HeARLw)。当时，盟军希望借助这门学科改进流程、提高产出。实际上，几千年来，人类一直在思考[如何把事情运转得更好](http://bit.ly/2HcEH7R)。

<!-- English original
Yet, despite all this effort and thought, reliable production operations remains elusive—particularly in the domains of [information technology](http://bit.ly/2JoeVmi) and [software operability](http://bit.ly/2Lf1hiQ). The enterprise world, for example, often treats operations as a cost center,<sup><a id="ref-idm140087959356768-marker"></a>[2](#ref-idm140087959356768)</sup> which makes meaningful improvements in outcomes difficult if not impossible. The tremendous short-sightedness of this approach is not yet widely understood, but dissatisfaction with it has given rise to a revolution in how to organize what we do in IT.
-->

尽管我们为此投入了大量心血，要让生产系统可靠运行依然很难，尤其是在[信息技术](http://bit.ly/2JoeVmi)和[软件可运维性](http://bit.ly/2Lf1hiQ)方面。例如，企业往往把运维部门视为成本中心。<sup><a id="ref-idm140087959356768-marker"></a>[2](#ref-idm140087959356768)</sup>在这种情况下，想取得实质性改进即使并非全无可能，也相当困难。很多人尚未意识到这种做法有多短视。不过，人们对它的不满已经引发了一场变革，改变了 IT 工作的组织方式。

<!-- English original
That revolution stemmed from trying to solve a common set of problems. The newest solutions to these problems are called by two separate names—DevOps and Site Reliability Engineering (SRE). Although we talk about them individually as if they are totally separate reactions to the enterprise mentality just described,<sup><a id="ref-idm140087959365184-marker"></a>[3](#ref-idm140087959365184)</sup> we hope to persuade you that in fact they are much more alike, and practitioners of each have much more in common, than you might assume.<a id="ref-idm140087959351504"></a>
-->

这场变革源于人们对同一组问题的探索。近来出现的两种解决思路分别叫作 DevOps 和站点可靠性工程（SRE）。我们常把它们分开讨论，仿佛两者是对上述企业思维截然不同的回应。<sup><a id="ref-idm140087959365184-marker"></a>[3](#ref-idm140087959365184)</sup>希望读完本章，你会发现，无论是这两种方法还是实践它们的人，共同之处都比你想象的多。<a id="ref-idm140087959351504"></a>

<!-- English original
But first, some background on the key tenets of each.
-->

我们先来了解两者的基本原则及其由来。

<!-- English original
<a id="ref-idm140087959352336"></a>
-->

<a id="ref-idm140087959352336"></a>

<!-- English original
<a id="sec-1"></a>
-->

<a id="sec-1"></a>

<!-- English original
## Background on DevOps
-->

## DevOps 的背景

<!-- English original
DevOps is a loose set of practices, guidelines, and culture designed to break down silos in IT development, operations, networking, and security.<a id="ref-idm140087959349456"></a> Articulated by John Willis, Damon Edwards, and Jez Humble, [CA(L)MS](https://www.atlassian.com/devops)—which stands for Culture, Automation, Lean (as in [Lean management](http://bit.ly/2Hd0nkp); also see [continuous delivery](http://bit.ly/1V7EIyd)), Measurement, and Sharing—is a useful acronym for remembering the key points of DevOps philosophy.<a id="ref-idm140087959343664"></a> Sharing and collaboration are at the forefront of this movement. In a DevOps approach, you improve something (often by automating it), measure the results, and share those results with colleagues so the whole organization can improve. All of the CALMS principles are facilitated by a supportive culture.
-->

DevOps 是一套松散的实践、指南和文化，旨在打破 IT 开发、运营、网络和安全方面的孤岛。<a id="ref-idm140087959349456"></a> 由 John Willis、Damon Edwards 和 Jez Humble 表达，[CA(l)MS](https://www.atlassian.com/devops)——代表文化、自动化、精益（如 [精益管理](http://bit.ly/2Hd0nkp)；另见 [连续交付](http://bit.ly/1V7EIyd)、测量和共享——是记住 DevOps 哲学关键点的有用首字母缩写词。<a id="ref-idm140087959343664"></a> 共享和协作是这一运动的最前沿。在 DevOps 方法中，你可以改进某些内容（通常通过自动化）、衡量结果，并与同事分享这些结果，以便整个组织能够改进。支持性文化促进了所有平静原则。

<!-- English original
DevOps, Agile, and a variety of other business and software reengineering techniques are all examples of a general worldview on how best to do business in the modern world. None of the elements in the DevOps philosophy are easily separable from each other, and this is essentially by design. There are, however, a few key ideas that can be discussed in relative isolation.
-->

DevOps、Agile 以及各种其他业务和软件再造技术都是关于如何在现代世界中开展业务的一般世界观的示例。DevOps 哲学中的任何元素都不容易彼此分离，这本质上是设计的。然而，有一些关键的想法可以相对孤立地讨论。

<!-- English original
<a id="ref-idm140087959338704"></a>
-->

<a id="ref-idm140087959338704"></a>

<!-- English original
<a id="sec-2"></a>
-->

<a id="sec-2"></a>

<!-- English original
### No More Silos
-->

### 打破部门壁垒

<!-- English original
The first key idea is <em>no more silos</em>. This is<a id="ref-idm140087959344336"></a> a reaction to a <a id="ref-idm140087959342352"></a>couple ideas:
-->

第一个关键思想是<em>不再是部门壁垒</em>。这是<a id="ref-idm140087959344336"></a>对<a id="ref-idm140087959342352"></a>夫妻想法的反应：

<!-- English original
- The historically popular but now increasingly old-fashioned arrangement of separate operations and development teams
- The fact that extreme [siloization of knowledge](http://bit.ly/2J9m5HG), incentives for purely local optimization, and [lack of collaboration](http://bit.ly/2J80L5D) have in many cases been actively bad for business<sup><a id="ref-idm140087959334080-marker"></a>[4](#ref-idm140087959334080)</sup>
-->

- 历史上流行但现在越来越老式的独立运营和开发团队的安排
- 极端[知识的分裂](http://bit.ly/2J9m5HG)、纯粹局部优化的激励和[缺乏协作](http://bit.ly/2J80L5D)在许多情况下对企业不利的事实<sup><a id="ref-idm140087959334080-marker"></a>[4](#ref-idm140087959334080)</sup>

<!-- English original
<a id="ref-idm140087959332608"></a>
-->

<a id="ref-idm140087959332608"></a>

<!-- English original
<a id="sec-3"></a>
-->

<a id="sec-3"></a>

<!-- English original
### Accidents Are Normal
-->

### 意外在所难免

<!-- English original
The second key idea is that accidents are not just a result of the isolated actions of an individual, but rather result from missing<a id="ref-idm140087959331504"></a> safeguards <a id="ref-idm140087959329792"></a>for when things inevitably go wrong.<sup><a id="ref-idm140087959328176-marker"></a>[5](#ref-idm140087959328176)</sup> For example, a bad interface inadvertently encourages the wrong action under pressure; a system misfeature makes failure inevitable if the (unarticulated) wrong circumstances occur; broken monitoring makes it impossible to know if something is wrong, never mind <em>what</em> is wrong.<a id="ref-idm140087959326080"></a> Some more traditionally minded businesses possess the cultural instinct to root out the mistake maker and punish them. But doing so has its own consequences: most obviously, it creates incentives to confuse issues, hide the truth, and blame others, all of which are ultimately unprofitable distractions. Therefore, it is more profitable to focus on speeding recovery than preventing accidents.
-->

第二个关键思想是，事故不仅仅是个人孤立行为的结果，而是由于缺少 <a id="ref-idm140087959331504"></a> 保障 <a id="ref-idm140087959329792"></a> 的结果，因为当事情不可避免地出现问题时。<sup><a id="ref-idm140087959328176-marker"></a>[5](#ref-idm140087959328176)</sup> 例如，坏接口无意中鼓励了压力下的错误动作；如果发生（未表达的）错误情况，系统的错误功能将不可避免地发生故障；失控的监控使无法知道是否有问题，更不用说 <em>什么</em>是错误的。<a id="ref-idm140087959326080"></a> 一些更传统的企业具有文化本能，可以根除错误制造者并惩罚他们。但这样做有其自身的后果：最明显的是，它创造了混淆问题、隐藏真相和指责他人的动力，所有这些最终都是无利可图的分心。因此，专注于加速恢复比防止事故更有利可图。

<!-- English original
<a id="ref-idm140087959324752"></a>
-->

<a id="ref-idm140087959324752"></a>

<!-- English original
<a id="sec-4"></a>
-->

<a id="sec-4"></a>

<!-- English original
### Change Should Be Gradual
-->

### 逐步实施变更

<!-- English original
The third key idea is that [change is best when it is small and frequent](http://bit.ly/2Js80IK). In environments <a id="ref-idm140087959323008"></a>where change committees meet monthly <a id="ref-idm140087959320480"></a>to discuss thoroughly documented plans to make changes to the mainframe configuration, this is a radical idea. However, this is not a new idea. The notion that all changes must be considered by experienced humans and batched for efficient consideration turns out to be more or less the opposite of best practice. Change is risky, true, but the correct response is to split up your changes into smaller subcomponents where possible. Then you build a steady pipeline of low-risk change out of regular output from product, design, and infrastructure changes.<sup><a id="ref-idm140087959319040-marker"></a>[6](#ref-idm140087959319040)</sup> This strategy, coupled with<a id="ref-idm140087959315248"></a> automatic testing of smaller changes and reliable rollback of bad changes, leads to approaches to <a id="ref-idm140087959313728"></a>change management like [continuous integration (CI)](http://bit.ly/2J9meec) and [continuous delivery or deployment (CD)](http://bit.ly/1V7EIyd).
-->

第三个关键思想是 [变化较小且频繁时最好](http://bit.ly/2Js80IK)。在 <a id="ref-idm140087959323008"></a> 变更委员会每月开会 <a id="ref-idm140087959320480"></a> 讨论对大型机配置进行彻底记录的计划的环境中，这是一个激进的想法。然而，这不是一个新想法。所有改变都必须由有经验的人考虑并进行批处理以进行有效考虑的概念或多或少与最佳实践相反。改变是有风险的，正确的，但正确的反应是在可能的情况下将你的更改拆分为更小的子组件。然后，你从产品、设计和基础设施变革的常规输出中构建出稳定的低风险变更流水线。<sup><a id="ref-idm140087959319040-marker"></a>[6](#ref-idm140087959319040)</sup> 这种策略，加上<a id="ref-idm140087959315248"></a>自动测试较小的变化和可靠的不良变化回滚，导致<a id="ref-idm140087959313728"></a>变更管理，如[连续集成（CI）](http://bit.ly/2J9meec) 和 [持续交付或部署（CD）](http://bit.ly/1V7EIyd)。

<!-- English original
<a id="ref-idm140087959312720"></a>
-->

<a id="ref-idm140087959312720"></a>

<!-- English original
<a id="sec-5"></a>
-->

<a id="sec-5"></a>

<!-- English original
### Tooling and Culture Are Interrelated
-->

### 工具与文化相互影响

<!-- English original
Tooling is an important component of DevOps, particularly given the emphasis on managing change correctly—today, change management relies on highly specific tools.<a id="ref-idm140087959308272"></a><a id="ref-idm140087959310352"></a><a id="ref-idm140087959307744"></a> Overall, however, proponents of DevOps strongly emphasize organizational culture—rather than tooling—as the key to success in adopting a new way of working. A good culture can work around broken tooling, but the opposite rarely holds true. As the saying goes, [culture eats strategy for breakfast](http://bit.ly/2sokzLC). Like operations, change itself is hard.
-->

工具是 DevOps 的一个重要组成部分，特别是考虑到正确管理变更——今天，变更管理依赖于高度具体的工具。<a id="ref-idm140087959308272"></a><a id="ref-idm140087959310352"></a><a id="ref-idm140087959307744"></a> 然而，总体而言，DevOps 的支持者强烈强调组织文化——而不是工具——是成功采用新工作方式的关键。一个好的文化可以围绕破碎的工具工作，但相反的情况很少是正确的。俗话说，[文化吃早餐的策略](http://bit.ly/2sokzLC)。就像操作一样，改变本身也很难。

<!-- English original
<a id="ref-idm140087959306144"></a>
-->

<a id="ref-idm140087959306144"></a>

<!-- English original
<a id="sec-6"></a>
-->

<a id="sec-6"></a>

<!-- English original
### Measurement Is Crucial
-->

### 度量至关重要

<!-- English original
Finally, measurement is particularly crucial in the overall business context of, for example, breaking down silos and incident resolution.<a id="ref-idm140087959303344"></a><a id="ref-idm140087959304416"></a> In each of these environments, you establish the reality of what’s happening by means of objective measurement, verify that you’re changing the situation as you expect, and create an objective foundation for conversations that different functions agree upon. (This applies in both business <em>and</em> other contexts, such as on-call.)
-->

最后，测量在整个业务环境中尤其重要，例如打破孤岛和事件分辨率。<a id="ref-idm140087959303344"></a><a id="ref-idm140087959304416"></a> 在每个环境中，你通过客观测量来确定正在发生的事情的现实，验证你是否按照你的预期改变了情况，并为不同功能一致的对话奠定了客观的基础。（这适用于业务 <em>和</em> 其他上下文，例如值班。）

<!-- English original
<a id="ref-idm140087959295632"></a>
-->

<a id="ref-idm140087959295632"></a>

<!-- English original
<a id="sec-7"></a>
-->

<a id="sec-7"></a>

<!-- English original
## Background on SRE
-->

## SRE 的背景

<!-- English original
Site Reliability Engineering (SRE) is a term (and associated job role) coined by Ben Treynor Sloss, a VP of engineering at Google.<sup><a id="ref-idm140087959296592-marker"></a>[7](#ref-idm140087959296592)</sup> As we can<a id="ref-idm140087959297152"></a> see in the previous section, DevOps is a broad set of principles about whole-lifecycle collaboration between operations and product development. SRE is a job role, a set of practices (described next) we’ve found to work, and some beliefs that animate those practices. If you think of DevOps<a id="ref-idm140087959293952"></a> as a philosophy and an approach to working, you can argue that SRE implements some of the philosophy that DevOps describes, and is somewhat closer to a concrete definition of a job or role than, say, “DevOps engineer.”<sup><a id="ref-idm140087959298096-marker"></a>[8](#ref-idm140087959298096)</sup> So, in a way, <em>class SRE implements interface DevOps</em>.
-->

SRE (SRE) 是由 Google 工程副总裁 Ben Treynor Sloss 创造的一个术语（和相关的工作角色）。<sup><a id="ref-idm140087959296592-marker"></a>[7](#ref-idm140087959296592)</sup> 正如我们<a id="ref-idm140087959297152"></a>在上一节中看到的那样，DevOps 是关于运营和产品开发之间的整个生命周期协作的广泛原则。SRE 是一个工作角色，是一组我们发现有效的实践（下文描述），以及一些使这些实践变得活跃的信念。如果你认为 DevOps<a id="ref-idm140087959293952"></a> 是一种哲学和工作方法，你可以说 SRE 实现了 DevOps 所描述的一些哲学，并且比“DevOps 工程师”<sup><a id="ref-idm140087959298096-marker"></a>[8](#ref-idm140087959298096)</sup> 更接近于对工作或角色的具体定义。一种方式，<em>类 SRE 实现了接口 DevOps</em>。

<!-- English original
Unlike the DevOps movement, which originated from collaborations between leaders and practitioners at multiple companies, SRE at Google inherited much of its culture from the surrounding company before the term <em>SRE</em> became widely popularized across the industry. Given that trajectory, the discipline as a whole currently does not foreground cultural change by default quite as much as DevOps. (That doesn’t imply anything about whether cultural change is necessary to do SRE in an arbitrary organization, of course.)
-->

与源自多家公司领导者和从业者之间合作的 DevOps 运动不同，Google 的 SRE 在 <em>SRE</em> 一词在整个行业中广泛普及之前从周围的公司继承了其大部分文化。鉴于这一轨迹，整个学科目前并没有像 DevOps 那样突出文化变化。（当然，这并不意味着在任意组织中进行文化变革是否需要进行 SRE。）

<!-- English original
SRE is defined by the following<a id="ref-ix_Sreprin"></a> concrete principles.
-->

SRE 由以下<a id="ref-ix_Sreprin"></a> 具体原则定义。

<!-- English original
<a id="ref-idm140087959284896"></a>
-->

<a id="ref-idm140087959284896"></a>

<!-- English original
<a id="sec-8"></a>
-->

<a id="sec-8"></a>

<!-- English original
### Operations Is a Software Problem
-->

### 运维是一个软件问题

<!-- English original
The basic tenet of SRE is that doing operations well is a software problem. SRE should therefore use software engineering approaches to solve that problem. This is across a wide field of view, encompassing everything from process and business change to similarly complicated but more traditional software problems, such as rewriting a stack to eliminate single points of failure in business logic.
-->

SRE 的基本原则是做好操作是一个软件问题。因此，SRE 应该使用软件工程方法来解决这个问题。这涵盖了广泛的视野，涵盖了从流程和业务变更到类似复杂但更传统的软件问题的所有内容，例如重写堆栈以消除业务逻辑中的单点故障。

<!-- English original
<a id="ref-idm140087959291920"></a>
-->

<a id="ref-idm140087959291920"></a>

<!-- English original
<a id="sec-9"></a>
-->

<a id="sec-9"></a>

<!-- English original
### Manage by Service Level Objectives (SLOs)
-->

### 用服务等级目标（SLO）管理服务

<!-- English original
SRE does not attempt to give everything 100% availability. As discussed in our first book, [<em>Site Reliability Engineering</em>](http://bit.ly/2kIcNYM), this is the wrong <a id="ref-idm140087959282064"></a>target for<a id="ref-idm140087959280640"></a> a number of reasons. Instead, the product team and the SRE team select an appropriate availability target for the service and its user base, and the service is managed to that SLO.<sup><a id="ref-idm140087959279360-marker"></a>[9](#ref-idm140087959279360)</sup> Deciding on such a target requires strong collaboration from the business. SLOs have cultural implications as well: as collaborative decisions among stakeholders, SLO violations bring teams back to the drawing board, blamelessly.
-->

SRE 不会尝试提供 100% 的可用性。正如我们的第一本书 [<em>SRE</em>](http://bit.ly/2kIcNYM) 中所讨论的，这是错误的 <a id="ref-idm140087959282064"></a> 目标，因为 <a id="ref-idm140087959280640"></a> 有很多原因。相反，产品团队和 SRE 团队为服务及其用户群选择了适当的可用性目标，并且该服务被管理到该 SLO。<sup><a id="ref-idm140087959279360-marker"></a>[9](#ref-idm140087959279360)</sup> 确定这样的目标需要企业的强有力合作。SLO 也具有文化影响：作为利益相关方之间的协作决策，SLO 违规行为将团队不指责任何人地带回绘图板。

<!-- English original
<a id="ref-idm140087959278992"></a>
-->

<a id="ref-idm140087959278992"></a>

<!-- English original
<a id="sec-10"></a>
-->

<a id="sec-10"></a>

<!-- English original
### Work to Minimize Toil
-->

### 尽量减少琐碎事务

<!-- English original
For SRE, any manual, <a id="ref-idm140087959277328"></a>structurally mandated operational task is abhorrent. (That doesn’t mean we don’t <em>have</em> any such operations: we have <a id="ref-idm140087959274640"></a>plenty of them. We just don’t like them.) We believe that if a machine <em>can</em> perform a desired operation, then a machine often <em>should</em>. [This is a distinction (and a value)](http://bit.ly/2xvlcIa) not often seen in other organizations, where toil <em>is</em> the job, and that’s what you’re paying a person to do. For SRE in the Google context, toil is <em>not </em>the job—it can’t be. Any time spent on operational tasks means time not spent on project work—and project work is how we make our services more reliable and scalable.
-->

对于 SRE，任何手册，<a id="ref-idm140087959277328"></a> 结构性强制性的操作任务都是令人厌恶的。（这并不意味着我们没有<em>有</em>任何这样的操作：我们有很多<a id="ref-idm140087959274640"></a>它们。我们只是不喜欢它们。）我们相信，如果机器<em>可以</em>执行所需的操作，那么机器经常 <em>应该</em>。[这是一种区别（和一个价值）](http://bit.ly/2xvlcIa)，在其他组织中并不常见，其中琐碎事务 <em>是</em> 的工作，这就是你付钱给一个人做的事情。对于 Google 上下文中的 SRE，琐碎事务是 <em>不是</em> 的工作——它不可能。花费在运营任务上的任何时间都意味着不花在项目工作上的时间——而项目工作是我们使我们的服务更可靠和可扩展的方式。

<!-- English original
Performing operational tasks does, however, by “the wisdom of production,” provide vital input into decisions. This work keeps us grounded by providing real-time feedback from a given system. Sources of toil need to be identifiable so you can minimize or eliminate them. However, if you find yourself in a position of operational underload, you may need to push new features and changes more often so that engineers remain familiar with the workings of the service you support.
-->

然而，通过“生产的智慧”来执行操作任务确实为决策提供了重要的投入。这项工作通过提供来自给定系统的实时反馈来使我们保持扎实。琐碎事务的来源需要可识别，以便你可以最大限度地减少或消除它们。但是，如果你发现自己处于操作不足的位置，你可能需要更频繁地推送新功能和更改，以便工程师保持熟悉你支持的服务的工作原理。

<!-- English original
> <a id="ref-idm140087959269168"></a>
>
> **The Wisdom of Production**
>
> A note on “the wisdom of production”: by this phrase, we mean the wisdom you get <a id="ref-idm140087959266112"></a>from<a id="ref-idm140087959267456"></a> something running in production—the messy details of how it <em>actually</em> behaves, and how software should <em>actually</em> be designed, rather than a whiteboarded view of a service isolated from the facts on the ground. All of the pages you get, the tickets the team gets, and so on, are a direct connection with reality that should inform better system design and behavior.
-->

> <a id="ref-idm140087959269168"></a>
>
> **生产的智慧**
>
> 关于“生产的智慧”的说明：这句话是指你获得的智慧<a id="ref-idm140087959266112"></a>来自<a id="ref-idm140087959267456"></a>在生产中运行的某些东西-实际的<em>实际</em>的行为以及软件应该如何表现的混乱细节 <em>实际上</em> 设计，而不是与地面事实隔离的服务的白板视图。你获得的所有值班告警、团队获得的工单等等，都是与现实的直接联系，应该为更好的系统设计和行为提供信息。

<!-- English original
<a id="ref-idm140087959263648"></a>
-->

<a id="ref-idm140087959263648"></a>

<!-- English original
<a id="sec-11"></a>
-->

<a id="sec-11"></a>

<!-- English original
### Automate This Year’s Job Away
-->

### 让自动化接手今年的工作

<!-- English original
The real work in this area is determining what to automate, under what conditions, and how to <a id="ref-idm140087959260176"></a>automate it.
-->

该领域的真正工作是确定自动化，在什么条件下，以及如何 <a id="ref-idm140087959260176"></a> 自动化。

<!-- English original
SRE as practiced in Google has a hard limit of how much time a team member can spend on toil, as opposed to engineering that produces lasting value: 50%. Many people think of this limit as a <em>cap</em>. In fact, it’s much more useful to think of it as a <em>guarantee</em>—an explicit statement, and enabling mechanism, for taking an engineering-based approach to problems rather than just toiling at them over and over.
-->

在 Google 中实践的 SRE 对团队成员可以在琐碎事务上花费的时间进行了严格限制，而不是产生持久价值的工程：50%。许多人认为这个限制是<em>上限</em>。事实上，将其视为<em>保证</em>——一种明确的陈述和支持机制，对问题采取基于工程的方法，而不是一遍又一遍地解决问题更有用。

<!-- English original
There is an unintuitive and interesting interaction between this benchmark and how it plays out when we think about automation and toil.<a id="ref-idm140087959254624"></a> Over time, an SRE team winds up automating all that it can for a service, leaving behind things that can’t be automated ([the Murphy-Beyer effect](http://bit.ly/2Js7hau)). Other things being equal, this comes to dominate what an SRE team does unless other actions are taken. In the Google environment, you tend to either add more services, up to some limit that still supports 50% engineering time, or you are so successful at your automation that you can go and do something else completely different instead.
-->

当我们考虑自动化和琐碎事务时，这个基准与它如何发挥作用之间存在不直观和有趣的相互作用。<a id="ref-idm140087959254624"></a> 随着时间的推移，SRE 团队最终会为服务自动化所有能力，留下无法自动化的东西（[墨菲-拜尔效应](http://bit.ly/2Js7hau)）。在其他条件相同的情况下，除非采取其他行动，否则这会支配 SRE 团队所做的事情。在 Google 环境中，你倾向于添加更多服务，甚至支持 50% 的工程时间，或者你在自动化方面取得了成功，以至于你可以去做其他完全不同的事情。

<!-- English original
<a id="ref-idm140087959257504"></a>
-->

<a id="ref-idm140087959257504"></a>

<!-- English original
<a id="sec-12"></a>
-->

<a id="sec-12"></a>

<!-- English original
### Move Fast by Reducing the Cost of Failure
-->

### 降低失败成本，加快迭代

<!-- English original
One of the main benefits of SRE engagement is not necessarily increased reliability, although obviously that does happen; it is actually improved product <a id="ref-idm140087959256832"></a>development output. <a id="ref-idm140087959249792"></a>Why? Well, a reduced mean time to repair (MTTR) for common faults results in increased product developer velocity, as engineers don’t have to waste time and focus cleaning up after these issues.<a id="ref-idm140087959245968"></a> This follows from the well-known fact that the later in the product lifecycle a problem is discovered, [the more expensive it is to fix](http://bit.ly/2sqVEXL). SREs are specifically charged with improving undesirably late problem discovery, yielding benefits for the company as a whole.
-->

SRE 参与的主要好处之一不一定是提高可靠性，尽管显然确实发生了这种情况；它实际上是改进的产品<a id="ref-idm140087959256832"></a>开发产出。<a id="ref-idm140087959249792"></a>为什么？好吧，减少常见故障的平均修复时间（MTTR） 会增加产品开发人员的速度，因为工程师不必浪费时间并在这些问题后集中精力清理。<a id="ref-idm140087959245968"></a> 这源于众所周知的事实，即在产品生命周期中发现了一个问题，[修复的成本越高](http://bit.ly/2sqVEXL)。SRE 专门负责改进不良后期的问题发现，为整个公司带来好处。

<!-- English original
<a id="ref-idm140087959246848"></a>
-->

<a id="ref-idm140087959246848"></a>

<!-- English original
<a id="sec-13"></a>
-->

<a id="sec-13"></a>

<!-- English original
### Share Ownership with Developers
-->

### 与开发人员共同承担责任

<!-- English original
Rigid boundaries between “application development” and “production” (sometimes called programmers and operators) are <a id="ref-idm140087959248192"></a>counterproductive.<a id="ref-idm140087959243920"></a><a id="ref-idm140087959242320"></a> This is especially true if the segregation of responsibilities and classification of ops as a cost center leads to power imbalances or discrepancies in esteem or pay.<a id="ref-idm140087959240992"></a>
-->

“应用程序开发”和“生产”（有时称为程序员和操作员）之间的严格界限是 <a id="ref-idm140087959248192"></a> 适得其反的。<a id="ref-idm140087959243920"></a><a id="ref-idm140087959242320"></a> 如果责任的隔离和作为成本中心的分类导致权力失衡或尊重或薪酬的差异，情况尤其如此。<a id="ref-idm140087959240992"></a>

<!-- English original
SREs tend to be inclined to focus on production problems rather than business logic problems, but as their approach brings software engineering tools to bear on the problem, they share skill sets with product development teams. In general, an SRE has particular expertise around the availability, latency, performance, efficiency, change management, monitoring, emergency response, and capacity planning of the service(s) they are looking after. Those specific (and usually well-defined) competencies are the bread-and-butter of what SRE does for a product and for the associated product development team.<sup><a id="ref-idm140087959238400-marker"></a>[10](#ref-idm140087959238400)</sup> Ideally, both product development and SRE teams should have a holistic view of the stack—the frontend, backend, libraries, storage, kernels, and physical machine—and no team should jealously own single components. It turns out that you can get a lot more done if you “blur the lines”<sup><a id="ref-idm140087959239056-marker"></a>[11](#ref-idm140087959239056)</sup> and have SREs instrument JavaScript, or product developers qualify kernels: knowledge of how to make changes and the authority to do so are much more widespread, and incentives to jealously guard any particular function are removed.
-->

SRE 倾向于专注于生产问题而不是业务逻辑问题，但由于他们的方法带来了软件工程工具来解决问题，他们与产品开发团队共享技能。一般来说，SRE 在他们所照顾的服务的可用性、延迟、性能、效率、变更管理、监控、应急响应和容量规划方面具有特殊的专业知识。那些特定的（通常是明确定义的）能力是 SRE 对产品和相关产品开发团队所做的工作的基本要素。<sup><a id="ref-idm140087959238400-marker"></a>[10](#ref-idm140087959238400)</sup> 理想情况下，产品开发和 SRE 团队都应该对堆栈有一个整体视图——前端、后端、库、存储、内核和物理机器——任何团队都不应该嫉妒地拥有单个组件。事实证明，如果你“模糊了界限”<sup><a id="ref-idm140087959239056-marker"></a>[11](#ref-idm140087959239056)</sup> 并拥有 SRE 仪器 JavaScript 或产品开发人员，你可以完成更多工作：了解如何进行更改和执行此操作的权限更为广泛，并且激励了嫉妒地保护任何特定功能的动机。

<!-- English original
In [<em>Site Reliability Engineering</em>](http://bit.ly/2kIcNYM), we did not make it sufficiently clear that product development teams in Google own their service by default. SRE is neither available nor warranted for the bulk of services, although SRE principles still inform how services are managed throughout Google.<sup><a id="ref-idm140087959236592-marker"></a>[12](#ref-idm140087959236592)</sup> The ownership model when an SRE team works with a product development team is ultimately a shared model as well.
-->

在 [<em>SRE</em>](http://bit.ly/2kIcNYM) 中，我们没有充分说明 Google 中的产品开发团队是否默认拥有其服务。SRE 对大部分服务既不可用也不保证，尽管 SRE 原则仍能告知整个 Google 的服务方式。<sup><a id="ref-idm140087959236592-marker"></a>[12](#ref-idm140087959236592)</sup> SRE 团队与产品开发团队合作时的所有权模型最终也是共享模型。

<!-- English original
<a id="ref-idm140087959231328"></a>
-->

<a id="ref-idm140087959231328"></a>

<!-- English original
<a id="sec-14"></a>
-->

<a id="sec-14"></a>

<!-- English original
### Use the Same Tooling, Regardless of Function or Job Title
-->

### 不同职能和岗位使用同一套工具

<!-- English original
Tooling is an incredibly important determinant of behavior, and it would be naive to assume that the efficacy of SRE in the Google<a id="ref-idm140087959229344"></a> context<a id="ref-idm140087959235536"></a> has nothing to do with the widely accessible [unified codebase](http://bit.ly/2J4jgMi), the wide array of software and systems tooling, the [highly optimized and proprietary](http://bit.ly/2J6wkkp) production stack, and so on. Yet we share this absolute assumption with DevOps: teams minding a service<sup><a id="ref-idm140087959227104-marker"></a>[13](#ref-idm140087959227104)</sup> should use the same tools, regardless of their role in the organization. There is no good way to manage a service that has one tool for the SREs and another for the product developers, behaving differently (and potentially catastrophically so) in different situations. The more divergence you have, the less your company benefits from each effort to improve each individual tool.<a id="ref-idm140087959226848"></a>
-->

工具是一个非常重要的行为决定因素，假设 SRE 在 Google <a id="ref-idm140087959229344"></a>上下文中的功效<a id="ref-idm140087959235536"></a>与广泛可访问的[无关是很天真的。统一代码库](http://bit.ly/2J4jgMi)，广泛的软件和系统工具，[高度优化和专有的](http://bit.ly/2J6wkkp)生产堆栈等。然而，我们与 DevOps 分享了这个绝对假设：关注服务的团队<sup><a id="ref-idm140087959227104-marker"></a>[13](#ref-idm140087959227104)</sup> 应该使用相同的工具，无论他们在组织中的角色如何。没有一个好的方法来管理一个有 SRE 工具的服务，而另一种是为产品开发人员提供的，在不同的情况下表现不同（而且可能是灾难性的）。你的分歧越大，你的公司从改进每个单独工具的每一项努力中受益就越少。<a id="ref-idm140087959226848"></a>

<!-- English original
<a id="ref-idm140087959300208"></a>
-->

<a id="ref-idm140087959300208"></a>

<!-- English original
<a id="sec-15"></a>
-->

<a id="sec-15"></a>

<!-- English original
## Compare and Contrast
-->

## 异同对比

<!-- English original
Looking at the preceding principles, we immediately see quite a lot of commonality in the <a id="ref-idm140087959219712"></a>points <a id="ref-idm140087959221040"></a>outlined:
-->

看看前面的原理，我们立即在<a id="ref-idm140087959219712"></a>点<a id="ref-idm140087959221040"></a>概述中看到了相当多的共性：

<!-- English original
- DevOps and SRE are both contingent on an acceptance that change is necessary in order to improve. Without that, there’s not much room for maneuvering.<sup><a id="ref-idm140087959217152-marker"></a>[14](#ref-idm140087959217152)</sup>
- Collaboration is front and center for DevOps work. <a id="ref-idm140087959211936"></a>An effective shared ownership model and partner team relationships are necessary for SRE to function. Like DevOps, SRE also has strong values shared across the organization, which can make climbing out of team-based silos slightly easier.
- Change management is best pursued as small, continual actions, the majority of which are ideally both automatically tested and applied.<a id="ref-idm140087959215616"></a> The critical interaction between change and reliability makes this especially important for SRE.
- The right tooling is critically important, and tooling to a certain extent determines the scope of your acts.<a id="ref-idm140087959210000"></a> Yet we must not focus too hard on whether something is achieved using some specific set of tools; at the end of the day, API orientation for system management is a more important philosophy that will outlast any particular implementation of it.
- Measurement is<a id="ref-idm140087959207616"></a> absolutely key to how both DevOps and SRE work. For SRE, SLOs are dominant in determining the actions taken to improve the service. Of course, you can’t have SLOs without measurement (as well as cross-team debate—ideally among product, infrastructure/SRE, and the business). For DevOps, the act of measurement is often used to understand what the outputs of a process are, what the duration of feedback loops is, and so on. Both DevOps and SRE are data-oriented things, whether they are professions or philosophies.
- The brute reality of managing production services means that bad things happen occasionally, and you have to talk about why.<a id="ref-idm140087959204480"></a> SRE and DevOps both practice [blameless postmortems](http://bit.ly/2J2Po2W) in order to offset unhelpful, adrenaline-laden reactions.<a id="ref-idm140087959202432"></a><a id="ref-idm140087959204832"></a>
- Ultimately, implementing DevOps <em>or</em> SRE is a holistic act; both hope to make the whole of the team (or unit, or organization) better, as a function of working together in a highly specific way. For both DevOps and SRE, better velocity should be the outcome.<sup><a id="ref-idm140087959194624-marker"></a>[15](#ref-idm140087959194624)</sup>
-->

- DevOps 和 SRE 都取决于接受改变是必要的，以进行改进。没有这个，没有太多的机动空间。<sup><a id="ref-idm140087959217152-marker"></a>[14](#ref-idm140087959217152)</sup>
- 协作是 DevOps 工作的前沿和中心。<a id="ref-idm140087959211936"></a> 有效的共享所有权模型和合作伙伴团队关系是 SRE 发挥作用所必需的。与 DevOps 一样，SRE 也在整个组织中共享强大的价值观，这可以使从基于团队的孤岛中爬出更容易。
- 最好将变革管理视为小型、持续的行动，其中大部分都是自动测试和应用的。<a id="ref-idm140087959215616"></a> 变化和可靠性之间的关键相互作用使这对 SRE 来说尤其重要。
- 正确的工具至关重要，工具在一定程度上决定了你的行为范围。<a id="ref-idm140087959210000"></a> 然而，我们不能过分关注是否使用某些特定的工具集实现某事。归根结底，系统管理的 API 导向是一种更重要的理念，它将比任何特定的实现更持久。
- 测量是 <a id="ref-idm140087959207616"></a> DevOps 和 SRE 工作方式的绝对关键。对于 SRE，SLO 在决定为改善服务而采取的行动方面占主导地位。当然，如果没有测量（以及跨团队辩论——理想情况下是产品、基础设施/SRE 和业务），你就不能拥有 SLO。对于 DevOps，测量行为通常用于了解流程的输出是什么，反馈回路的持续时间是多少，等等。DevOps 和 SRE 都是面向数据的东西，无论是职业还是哲学。
- 管理生产服务的残酷现实意味着坏事偶尔会发生，你必须谈谈原因。<a id="ref-idm140087959204480"></a> SRE 和 DevOps 都练习 [不指责的复盘](http://bit.ly/2J2Po2W) 以抵消无益的、富含肾上腺素的反应。<a id="ref-idm140087959202432"></a><a id="ref-idm140087959204832"></a>
- 最终，实施 DevOps <em>或</em> SRE 是一种整体行为；两者都希望使整个团队（或单位，或组织）变得更好，作为以高度具体的方式合作的功能。对于 DevOps 和 SRE，结果应该是更好的速度。<sup><a id="ref-idm140087959194624-marker"></a>[15](#ref-idm140087959194624)</sup>

<!-- English original
As you can see, there are many areas of commonality between DevOps and SRE.
-->

如你所见，DevOps 和 SRE 之间有许多共同点。

<!-- English original
Yet there are significant differences as well. DevOps is in some sense a wider philosophy and culture. Because it effects wider change than does SRE, DevOps is more context-sensitive. DevOps is relatively silent on how to run operations at a detailed level. For example, it is not prescriptive around the precise management of services. It chooses instead to concentrate on breaking down barriers in the wider organization. This has much value.
-->

然而，也存在显着差异。DevOps 在某种意义上是一种更广泛的哲学和文化。因为它比 SRE 带来更广泛的变化，所以 DevOps 对上下文更敏感。DevOps 对如何在详细级别上运行操作相对保持沉默。例如，它不是围绕服务的精确管理的规定性。相反，它选择专注于打破更广泛组织的障碍。这有很大的价值。

<!-- English original
SRE, on the other hand, has relatively narrowly defined responsibilities and its remit is generally service-oriented (and end-user-oriented) rather than whole-business-oriented. As a result, it brings an opinionated intellectual framework (including concepts like [error budgets](http://bit.ly/2so6uOc)) to the problem of how to run systems effectively. Although SRE is, as a profession, highly aware of incentives and their effects, it in turn is relatively silent on topics like siloization and information barriers. It would support CI and CD not necessarily because of the business case, but because of the improved operational practices involved. Or, to put it another way, SRE <em>believes in the same things as DevOps but for slightly different reasons.</em>
-->

另一方面，SRE 的职责定义相对狭窄，其职责范围通常是面向服务（和最终用户导向的）而不是整个业务导向。因此，它为如何有效运行系统的问题带来了一个固有的智力框架（包括 [错误预算](http://bit.ly/2so6uOc) 等概念）。尽管作为一个职业，SRE 高度意识到激励及其影响，但它反过来又对孤岛化和信息障碍等话题相对沉默。它支持 CI 和 CD 不一定是因为商业案例，而是因为所涉及的运营实践得到了改进。或者，换句话说，SRE <em>相信与 DevOps 相同的事情，但原因略有不同。</em>

<!-- English original
<a id="ref-idm140087959187472"></a>
-->

<a id="ref-idm140087959187472"></a>

<!-- English original
<a id="sec-16"></a>
-->

<a id="sec-16"></a>

<!-- English original
## Organizational Context and Fostering Successful Adoption
-->

## 结合组织实际推动落地

<!-- English original
DevOps and SRE have a very large conceptual overlap in how they operate. As you might expect, they also have<a id="ref-ix_DOocadopt"></a> a similar set of conditions <a id="ref-ix_SREocadopt"></a>that have to be true within the organization in order for them to a) be implementable in the first place, and b) obtain the maximum benefit from that implementation. As [Tolstoy almost but never quite said](http://bit.ly/2LPfiog), effective operations approaches are all alike, whereas broken approaches are all broken in their own way. Incentives can in part explain why that is.
-->

DevOps 和 SRE 在它们的运作方式上有很大的概念重叠。正如你所期望的那样，他们还拥有 <a id="ref-ix_DOocadopt"></a> 一组类似的条件 <a id="ref-ix_SREocadopt"></a>，这些条件必须在组织内为 a) 首先可实施，并且 b) 从该实现中获得最大的利益。正如 [Tolstoy 几乎但从未说过](http://bit.ly/2LPfiog)，有效的操作方法都是相似的，而破碎的方法都以自己的方式被打破。激励措施可以部分解释为什么会这样。

<!-- English original
If an organization’s culture values the benefits of a DevOps approach and is willing to bear those costs—typically expressed as difficulties in hiring, the energy required to maintain fluidity in teams and responsibilities, and increased financial resources dedicated to compensating a skill set that is necessarily more rare—then that organization must also make sure the <em>incentives</em> are correct in order to achieve the full benefit of this approach.<a id="ref-ix_incent"></a>
-->

如果一个组织的文化重视 DevOps 方法的好处并愿意承担这些成本——通常表示为招聘困难、维持团队和责任的流动性所需的能量，以及增加的资金用于补偿必然更罕见的技能组合——那么该组织也必须使确保 <em>激励</em> 是正确的，以实现这种方法的全部好处。<a id="ref-ix_incent"></a>

<!-- English original
Specifically, the following should hold true in the context of both DevOps and SRE.
-->

具体来说，以下内容在 DevOps 和 SRE 的上下文中都应成立。

<!-- English original
<a id="ref-idm140087959184912"></a>
-->

<a id="ref-idm140087959184912"></a>

<!-- English original
<a id="sec-17"></a>
-->

<a id="sec-17"></a>

<!-- English original
### Narrow, Rigid Incentives Narrow Your Success
-->

### 狭隘僵化的激励机制会限制成效

<!-- English original
Many companies accidentally define formal incentives that undermine collective performance. <a id="ref-idm140087959178608"></a>To avoid this mistake, don’t structure incentives to be narrowly tied to launch-related or reliability-related outcomes. As [any economist](http://bit.ly/2J7AZhA) can tell you, if there <em>is</em> a numeric measure, people will find a way to game it to bad effect, sometimes even in a completely well-intentioned way.<sup><a id="ref-idm140087959177184-marker"></a>[16](#ref-idm140087959177184)</sup> Instead, you should allow your people the freedom to find the right tradeoffs. As discussed earlier, DevOps or SRE can act as an accelerant for your product team in general, allowing the rest of the software org to ship features to customers in a continuous and reliable fashion. Such a dynamic also fixes one persistent problem with the traditional and divergent systems/software group approach: the lack of a feedback loop between design and production. A system with early SRE engagement (ideally, at design time) typically works better in production after deployment, regardless of who is responsible for managing the service. (Nothing slows down feature development like losing user data.)
-->

许多公司意外地定义了破坏集体绩效的正式激励措施。<a id="ref-idm140087959178608"></a>为了避免这个错误，不要将激励机制与发射相关或可靠性相关的结果狭义地联系起来。正如[任何经济学家](http://bit.ly/2J7AZhA)可以告诉你的，如果<em>是</em>是一个数字度量，人们会找到一种方法来将其效果不佳，有时甚至在一个完全善意的情况下方式。<sup><a id="ref-idm140087959177184-marker"></a>[16](#ref-idm140087959177184)</sup> 相反，你应该让你的员工自由找到正确的权衡。如前所述，DevOps 或 SRE 可以充当你的产品团队的加速器，允许软件 Org 的其余部分以连续和可靠的方式向客户提供功能。这种动态还解决了传统和发散的系统/软件组方法的一个持续问题：设计和生产之间缺乏反馈回路。具有早期 SRE 参与（理想情况下）的系统在部署后通常在生产中效果更好，无论谁负责管理服务。（没有什么比丢失用户数据更能减慢功能开发的速度了。）

<!-- English original
<a id="ref-idm140087959173440"></a>
-->

<a id="ref-idm140087959173440"></a>

<!-- English original
<a id="sec-18"></a>
-->

<a id="sec-18"></a>

<!-- English original
### It’s Better to Fix It Yourself; Don’t Blame Someone Else
-->

### 主动解决问题，避免指责他人

<!-- English original
Furthermore, avoid any incentives to pass off the blame for production incidents or system failures onto other groups. <a id="ref-idm140087959172256"></a><a id="ref-idm140087959170224"></a>In many ways, the dynamics of passing off blame is the core problem with the traditional model for engineering operations, as separating operations and software teams allows separate incentives to emerge. Instead, consider adopting the following practices to combat blame passing at an organizational level:
-->

此外，避免任何激励措施将生产事件或系统故障的责任推给其他群体。<a id="ref-idm140087959172256"></a><a id="ref-idm140087959170224"></a>在许多方面，冒犯的动力是工程操作传统模式的核心问题，因为分离运营和软件团队允许单独的激励措施出现。相反，考虑采用以下做法来打击组织层面的责备：

<!-- English original
- Don’t just allow, but actively <em>encourage</em>, engineers to change code and configuration when required for the product. Also allow these teams the authority to be radical within the limits of their mission, thereby eliminating incentives to proceed more slowly.
- Support blameless postmortems.<sup><a id="ref-idm140087959168528-marker"></a>[17](#ref-idm140087959168528)</sup> Doing so eliminates incentives to downplay or cover up a problem. <a id="ref-idm140087959166464"></a><a id="ref-idm140087959166800"></a>This step is crucial in fully understanding the product and actually optimizing its performance and functionality, and relies on the wisdom of production mentioned previously.
-->

- 不只是允许，而是积极<em>鼓励</em>，工程师在产品需要时更改代码和配置。还允许这些团队在其使命的范围内变得激进，从而消除了更缓慢进行的激励。
- 支持不指责的复盘.<sup><a id="ref-idm140087959168528-marker"></a>[17](#ref-idm140087959168528)</sup> 这样做消除了淡化或掩盖问题的动机。<a id="ref-idm140087959166464"></a><a id="ref-idm140087959166800"></a>这一步对于充分了解产品和实际优化其性能和功能性至关重要，并依赖于前面提到的生产智慧。

<!-- English original
Allow support to move away from products that are irredeemably operationally difficult. The threat of support withdrawal motivates product development to fix issues both in the run-up to support and once the product is itself supported, saving everyone time. What it means to be “irredeemably operationally difficult” may differ depending on your context—the dynamic here should be one of mutually understood responsibilities. Pushback to other orgs might be a softer, “We think there are higher-value uses of the time of people with this skill set,” or framed within the limit of, “These people will quit if they’re tasked with too much operational work and aren’t given the opportunity to use their engineering skill set.” At Google, the practice of outright withdrawing support from such products has become institutional.
-->

允许支持远离操作上难以挽回的困难的产品。支持撤回的威胁促使产品开发在支持和产品本身得到支持后解决问题，从而节省每个人的时间。“在操作上非常困难”的含义可能会因你的背景而异——这里的动态应该是相互理解的责任之一。对其他组织的抵制可能会更温和，“我们认为具有这种技能的人的时间有更高价值的用途”，或者在“这些人的任务中，如果他们的工作任务过多并且没有机会使用他们的工程技能的机会就会退出” 设置。” 在 Google，直接撤回此类产品支持的做法已成为机构。

<!-- English original
<a id="ref-idm140087959159472"></a>
-->

<a id="ref-idm140087959159472"></a>

<!-- English original
<a id="sec-19"></a>
-->

<a id="sec-19"></a>

<!-- English original
### Consider Reliability Work as a Specialized Role
-->

### 考虑设立专职的可靠性岗位

<!-- English original
At Google, SRE and product development are separate organizations.<a id="ref-idm140087959147008"></a> Each group has its own focus, priorities, and management, and does not have to do the bidding of the other. However, the product development teams effectively fund the growth of SRE with new hires when a product is successful. In this way, product development has a stake in the success of SRE teams, just as SREs have a stake in the success of the product development teams. SRE is also fortunate to receive high-level support from management, which ensures that engineering teams’ objections to supporting services “the SRE way” are generally short-lived. You don’t need to have an org chart to do things differently, though—you just need a different community of practice to emerge.
-->

在 Google，SRE 和产品开发是独立的组织。<a id="ref-idm140087959147008"></a> 每个小组都有自己的重点、优先事项和管理方式，而不必做对方的出价。然而，当产品成功时，产品开发团队通过新员工有效地为 SRE 的增长提供资金。通过这种方式，产品开发与 SRE 团队的成功息息相关，正如 SRE 与产品开发团队的成功息息相关。SRE 也有幸获得管理层的高层支持，这确保了工程团队对支持服务“SRE 方式”的反对意见通常是短暂的。不过，你不需要有组织图来做不同的事情——你只需要一个不同的实践社区就可以出现。

<!-- English original
Regardless of whether you fork your organizational chart or use more informal mechanisms, it’s important to recognize that specialization creates challenges. Practitioners of DevOps and SRE benefit from having a community of peers for support and career development, and job ladders that reward them<sup><a id="ref-idm140087959158528-marker"></a>[18](#ref-idm140087959158528)</sup> for the unique skills and perspectives they bring to the table.
-->

无论你是分叉组织结构图还是使用更非正式的机制，重要的是要认识到专业化会带来挑战。DevOps 和 SRE 的从业者受益于拥有一个由同行组成的社区来支持和职业发展，以及奖励他们的工作阶梯<sup><a id="ref-idm140087959158528-marker"></a>[18](#ref-idm140087959158528)</sup> 的独特技能和观点。

<!-- English original
It’s important to note that the organizational structure employed by Google, as well as some of the aforementioned incentives, is <em>somewhat</em> reliant on a sizeable organization. For example, if your 20-person startup has only one (comparatively small) product, there’s not much sense in allowing withdrawal of operational support. It’s still possible to take a DevOps-style approach,<sup><a id="ref-idm140087959155696-marker"></a>[19](#ref-idm140087959155696)</sup> but the ability to improve an operationally poor product is undermined if literally all you can do is help it grow. Usually, though, people have more choice than they imagine about how to fulfill those growth needs versus the rate at which technical debt accumulates.<sup><a id="ref-idm140087959142816-marker"></a>[20](#ref-idm140087959142816)</sup>
-->

重要的是要注意，Google 采用的组织结构以及上述一些激励措施<em>有点</em>依赖于大型组织。例如，如果你的 20 人初创公司只有一种（相对较小的）产品，那么允许撤回运营支持就没有多大意义。仍然可以采用 DevOps 风格的方法，<sup><a id="ref-idm140087959155696-marker"></a>[19](#ref-idm140087959155696)</sup> 但是，如果你能做的就是帮助它发展，那么改进操作上糟糕的产品的能力就会受到削弱。但通常，人们在如何满足这些增长需求与技术债务累积的速度方面有比他们想象的更多的选择。<sup><a id="ref-idm140087959142816-marker"></a>[20](#ref-idm140087959142816)</sup>

<!-- English original
<a id="ref-idm140087959156848"></a>
-->

<a id="ref-idm140087959156848"></a>

<!-- English original
<a id="sec-20"></a>
-->

<a id="sec-20"></a>

<!-- English original
### <em>When</em> Can Substitute for <em>Whether</em>
-->

### <em>何时做</em>可以替代<em>做不做</em>

<!-- English original
However, when your organization or product grows beyond a certain size, you can exercise more latitude<a id="ref-idm140087959152032"></a> in what products to support, or how to <em>prioritize</em> that support. If it’s clear that support for system X is going to happen much sooner than support for system Y, the implicit conditionality can play much the same role as the choice to <em>not </em>support services in the SRE world.
-->

但是，当你的组织或产品超出一定规模时，你可以锻炼更多的纬度<a id="ref-idm140087959152032"></a>在哪些产品支持，或如何<em>优先</em>那个支持。如果对 System X 的支持显然比对 System Y 的支持要早得多，那么隐式条件可以发挥与选择的作用大致相同的角色<em>不</em>SRE 世界的支持服务。

<!-- English original
At Google, SRE’s strong<a id="ref-idm140087959149776"></a> partnership with product development has proven to be critically important: if such a relationship exists at your organization, then the decision to withdraw (or supply) support can be based on objective data about comparative operational characteristics, thereby avoiding otherwise nonproductive conversations.
-->

在 Google 上，SRE Strong<a id="ref-idm140087959149776"></a> 与产品开发的合作伙伴关系已被证明非常重要：如果你的组织存在这种关系，那么撤回（或供应）支持的决定可以基于有关比较运营特征的客观数据，从而避免其他非生产性的对话。

<!-- English original
A productive relationship between SRE and product development also helps in avoiding the organizational anti-pattern in which a product development team has to ship a product or feature before it’s quite ready. Instead, SRE can work with a development team to improve the product before the burden of maintenance shifts away from the people with the most expertise to fix it.
-->

SRE 与产品开发之间的富有成效的关系也有助于避免产品开发团队必须在产品或功能完全准备好之前运送产品或功能的组织反模式。相反，SRE 可以与开发团队合作，在维护负担远离最专业的人来修复产品之前，改进产品。

<!-- English original
<a id="ref-idm140087959150720"></a>
-->

<a id="ref-idm140087959150720"></a>

<!-- English original
<a id="sec-21"></a>
-->

<a id="sec-21"></a>

<!-- English original
### Strive for Parity of Esteem: Career and Financial
-->

### 让不同岗位在职业发展和薪酬上得到同等重视

<!-- English original
Finally, make sure that the career incentives <a id="ref-idm140087959134832"></a>to do the right thing are in place: we want our DevOps/SRE organization to be held in the same esteem as their product development counterparts. Therefore, members of each team should be rated by roughly the same methods and have<a id="ref-idm140087959133184"></a> the same financial incentives.<a id="ref-idm140087959139456"></a><a id="ref-idm140087959137808"></a>
-->

最后，确保完成正确事情的职业激励措施 <a id="ref-idm140087959134832"></a>：我们希望我们的 DevOps/SRE 组织与产品开发同行保持相同的尊重。因此，每个团队的成员都应以大致相同的方法评分，并具有 <a id="ref-idm140087959133184"></a> 相同的财务激励措施。<a id="ref-idm140087959139456"></a><a id="ref-idm140087959137808"></a>

<!-- English original
<a id="ref-idm140087959131696"></a>
-->

<a id="ref-idm140087959131696"></a>

<!-- English original
<a id="sec-22"></a>
-->

<a id="sec-22"></a>

<!-- English original
## Conclusion
-->

## 结语

<!-- English original
In many ways, DevOps and SRE sit, in both practice and philosophy, very close to each other in the overall landscape of IT operations.
-->

在许多方面，DevOps 和 SRE 在实践和哲学方面都非常接近，在 IT 运营的整体环境中非常接近。

<!-- English original
Both DevOps and SRE require discussion, management support, and buy-in from the people actually doing the work to make serious progress.<a id="ref-idm140087959127728"></a> Implementing either of them is a journey and not a quick fix: the practice of rename-and-shame<sup><a id="ref-idm140087959126224-marker"></a>[21](#ref-idm140087959126224)</sup> is a hollow one, unlikely to yield benefit. Given that it is a more opinionated implementation of how to perform operations, SRE has more concrete suggestions on how to change your work practices earlier on in that journey, albeit requiring specific adaptation. DevOps, having a wider focus, is somewhat more difficult to reason about and translate into concrete steps, but precisely because of that wider focus, is likely to meet with weaker initial resistance.
-->

DevOps 和 SRE 都需要讨论、管理支持和实际工作的人的支持，以取得重大进展。<a id="ref-idm140087959127728"></a> 实施其中任何一个都是一段旅程，而不是一个快速的解决方案：重命名和羞辱的做法<sup><a id="ref-idm140087959126224-marker"></a>[21](#ref-idm140087959126224)</sup>是一种空洞的做法，不太可能产生好处。鉴于这是对如何执行操作的更自以为是的实现，SRE 对如何在该旅程的早期改变你的工作实践提出了更具体的建议，尽管需要具体调整。DevOps 有更广泛的关注点，更难推理和转化为具体的步骤，但正是因为更广泛的关注，很可能会遇到较弱的初始阻力。

<!-- English original
But practitioners of each use many of the same tools, the same approaches to change management, and the same data-based decision-making mindset. At the end of the day, we all face the same persistent problem: production, and making it better—no matter what we’re called.
-->

但每个从业者使用许多相同的工具，相同的变更管理方法，以及相同的基于数据的决策思维方式。归根结底，我们都面临着同样持久的问题：生产，并让它变得更好——无论我们被称为什么。

<!-- English original
For those interested in further reading, the following suggestions should help you develop a wider understanding of the cultural, business, and technical underpinnings of the operations revolution taking place right now:
-->

对于那些有兴趣进一步阅读的人，以下建议应该可以帮助你更广泛地了解目前正在发生的运营革命的文化、商业和技术基础：

<!-- English original
- [<em>Site Reliability Engineering</em>](http://bit.ly/2kIcNYM)
- [<em>Effective DevOps</em>](http://bit.ly/1ST4nI5)
- [<em>The Phoenix Project</em>](http://oreil.ly/1PfgBX8)
- [<em>The Practice of Cloud System Administration: DevOps and SRE Practices for Web Services, Volume 2</em>](https://amzn.to/2GZSY86)
- [<em>Accelerate: The Science of Lean Software and DevOps</em>](https://amzn.to/2LGQ9fK)
-->

- [<em>斯雷</em>](http://bit.ly/2kIcNYM)
- [<em>有效的 DevOps</em>](http://bit.ly/1ST4nI5)
- [<em>凤凰项目</em>](http://oreil.ly/1PfgBX8)
- [<em>云系统管理的实践：Web 服务的 DevOps 和 SRE 实践，第 2 卷</em>](https://amzn.to/2GZSY86)
- [<em>加速：精益软件和 DevOps 的科学</em>](https://amzn.to/2LGQ9fK)

<!-- English original
## Notes
-->

## 注释

<!-- English original
<a id="ref-idm140087959361648"></a><sup>[1](#ref-idm140087959361648-marker)</sup> Note that as this discussion appears in a book about SRE, some of this discussion is specific to software service operations, as opposed to IT operations.
-->

<a id="ref-idm140087959361648"></a><sup>[1](#ref-idm140087959361648-marker)</sup> 请注意，由于此讨论出现在有关 SRE 的书中，因此其中一些讨论特定于软件服务操作，而不是 IT 操作。

<!-- English original
<a id="ref-idm140087959356768"></a><sup>[2](#ref-idm140087959356768-marker)</sup> Mary Poppendieck has an excellent article on this called “[The Cost Center Trap](http://bit.ly/2LRFkHt).” Another way in which this approach fails is when a very large and improbable disaster completely wipes out the cost savings you made by moving to a low-grade operations model (c.f. the [British Airways outage in May 2017](https://ind.pn/2LNQflE)).
-->

<a id="ref-idm140087959356768"></a><sup>[2](#ref-idm140087959356768-marker)</sup> Mary Poppendieck 有一篇关于这个名为“[成本中心陷阱](http://bit.ly/2LRFkHt)”的优秀文章。这种方法失败的另一种方法是，当一场非常大且不太可能的灾难完全消除了你通过转向低级运营模式（参见 2017 年 5 月的 [英国航空公司停运](https://ind.pn/2LNQflE)）所节省的成本时。

<!-- English original
<a id="ref-idm140087959365184"></a><sup>[3](#ref-idm140087959365184-marker)</sup> Of course, there are a number of other potential reactions. For example, ITIL® is another approach to IT management that advocates for better standardization.
-->

<a id="ref-idm140087959365184"></a><sup>[3](#ref-idm140087959365184-marker)</sup> 当然，还有许多其他潜在的反应。例如，ITIL® 是另一种倡导更好标准化的 IT 管理方法。

<!-- English original
<a id="ref-idm140087959334080"></a><sup>[4](#ref-idm140087959334080-marker)</sup> Note also that because this is a complicated world, there are also [positive effects](http://bit.ly/2JaOddH) to [partitioning](http://bit.ly/2L9Mw0s), silos, and the like, but the downsides seem to be particularly pernicious in the domain of operations.
-->

<a id="ref-idm140087959334080"></a><sup>[4](#ref-idm140087959334080-marker)</sup> 还要注意，因为这是一个复杂的世界，所以也有[正效应](http://bit.ly/2JaOddH)到[分区](http://bit.ly/2L9Mw0s)、部门壁垒等，但缺点似乎在操作领域特别有害。

<!-- English original
<a id="ref-idm140087959328176"></a><sup>[5](#ref-idm140087959328176-marker)</sup> See [<em>https://en.wikipedia.org/wiki/Normal_Accidents</em>](https://en.wikipedia.org/wiki/Normal_Accidents).
-->

<a id="ref-idm140087959328176"></a><sup>[5](#ref-idm140087959328176-marker)</sup> 见 [<em>https://en.wikipedia.org/wiki/Normal_Accidents</em>](https://en.wikipedia.org/wiki/Normal_Accidents)。

<!-- English original
<a id="ref-idm140087959319040"></a><sup>[6](#ref-idm140087959319040-marker)</sup> Higher-risk changes, or those unvalidatable by automatic means, should obviously still be vetted by humans, if not enacted by them.
-->

<a id="ref-idm140087959319040"></a><sup>[6](#ref-idm140087959319040-marker)</sup> 高风险的变化，或者那些无法通过自动手段验证的变化，如果不是由他们制定的，显然仍然应该被人类审查。

<!-- English original
<a id="ref-idm140087959296592"></a><sup>[7](#ref-idm140087959296592-marker)</sup> The history of SRE at Google is that it sprang from a precursor team, which was more operationally focused, and Ben provided the impetus for treating the problem from an engineering standpoint.
-->

<a id="ref-idm140087959296592"></a><sup>[7](#ref-idm140087959296592-marker)</sup> Google SRE 的历史是它源于一个更专注于操作的前身团队，Ben 为从工程的角度提供了处理问题的动力。

<!-- English original
<a id="ref-idm140087959298096"></a><sup>[8](#ref-idm140087959298096-marker)</sup> This is a misnomer in a large number of ways, perhaps the most fundamental being that you can’t just hire some people, call them “DevOps engineers,” and expect benefits immediately. You have to buy into the whole philosophy of changing how you work in order to benefit. As [Andrew Clay Shafer says](http://bit.ly/2sy7UVI), “People sell DevOps, but you can’t buy it.” And, as Seth Vargo points out in [“The 10 Myths of DevOps”](http://bit.ly/2HcHmP1), you can’t “hire a DevOp to fix your organization.”
-->

<a id="ref-idm140087959298096"></a><sup>[8](#ref-idm140087959298096-marker)</sup> 这在很多方面都是用词不当，也许是你不能只雇用一些人，称他们为“DevOps 工程师”并立即期待好处的最根本的地方。你必须接受改变你的工作方式的整个理念，才能受益。正如 [Andrew Clay Shafer 所说](http://bit.ly/2sy7UVI)，“人们出售 DevOps，但你买不到它。” 而且，正如 Seth Vargo 在 [中指出的“DevOps 的 10 个神话”](http://bit.ly/2HcHmP1)，你不能“聘请 DevOp 来修复你的组织”。

<!-- English original
<a id="ref-idm140087959279360"></a><sup>[9](#ref-idm140087959279360-marker)</sup> A service level objective is a target for performance of a particular metric (e.g., available 99.9% of the time).
-->

<a id="ref-idm140087959279360"></a><sup>[9](#ref-idm140087959279360-marker)</sup> 服务等级目标是特定指标的性能目标（例如，99.9% 的可用时间）。

<!-- English original
<a id="ref-idm140087959238400"></a><sup>[10](#ref-idm140087959238400-marker)</sup> Of course, not every team does everything, but those are the most common headings under which SRE works.
-->

<a id="ref-idm140087959238400"></a><sup>[10](#ref-idm140087959238400-marker)</sup> 当然，并非每个团队都能完成所有工作，但这些是 SRE 最常见的标题。

<!-- English original
<a id="ref-idm140087959239056"></a><sup>[11](#ref-idm140087959239056-marker)</sup> Perform a layering violation, if you think of this as layered stacks.
-->

<a id="ref-idm140087959239056"></a><sup>[11](#ref-idm140087959239056-marker)</sup> 如果你将其视为分层堆栈，则执行分层违规。

<!-- English original
<a id="ref-idm140087959236592"></a><sup>[12](#ref-idm140087959236592-marker)</sup> In fact, there’s a Production Readiness Review for onboarding <em>anything</em>; SRE won’t just onboard services from a standing start.
-->

<a id="ref-idm140087959236592"></a><sup>[12](#ref-idm140087959236592-marker)</sup> 事实上，入职 <em>Anything</em> 有一个生产就绪评审；SRE 不只是从一开始就提供服务。

<!-- English original
<a id="ref-idm140087959227104"></a><sup>[13](#ref-idm140087959227104-marker)</sup> A service is loosely defined as software running to perform some business need, generally with availability constraints.
-->

<a id="ref-idm140087959227104"></a><sup>[13](#ref-idm140087959227104-marker)</sup> 服务被松散地定义为运行某些业务需求的软件，通常具有可用性限制。

<!-- English original
<a id="ref-idm140087959217152"></a><sup>[14](#ref-idm140087959217152-marker)</sup> Within Google, that question is largely settled, and services change state, configuration, ownership, direction, and so on, all the time. To a certain extent, SRE at Google is the beneficiary of the “change is necessary” argument having been fought and won a number of times in the past. But not completely [evenly distributed](http://bit.ly/2J1qnFf), as William Gibson might say.
-->

<a id="ref-idm140087959217152"></a><sup>[14](#ref-idm140087959217152-marker)</sup> 在 Google 中，这个问题在很大程度上是解决的，服务一直在改变状态、配置、所有权、方向等。在某种程度上，Google 的 SRE 是过去曾多次打过并赢得过多次“改变是必要的”论点的受益者。但不是完全 [均匀分布](http://bit.ly/2J1qnFf)，正如 William Gibson 所说的那样。

<!-- English original
<a id="ref-idm140087959194624"></a><sup>[15](#ref-idm140087959194624-marker)</sup> See relevant research at [<em>https://devops-research.com/research.html</em>](https://devops-research.com/research.html).
-->

<a id="ref-idm140087959194624"></a><sup>[15](#ref-idm140087959194624-marker)</sup> 请参阅 [<em>https://devops-research.com/research.html</em>](https://devops-research.com/research.html) 的相关研究。

<!-- English original
<a id="ref-idm140087959177184"></a><sup>[16](#ref-idm140087959177184-marker)</sup> See [<em>http://en.wikipedia.org/wiki/Goodhart%27s_law</em>](http://en.wikipedia.org/wiki/Goodhart%27s_law) and [<em>https://skybrary.aero/bookshelf/books/2336.pdf</em>](https://skybrary.aero/bookshelf/books/2336.pdf).
-->

<a id="ref-idm140087959177184"></a><sup>[16](#ref-idm140087959177184-marker)</sup> 见[<em>http://en.wikipedia.org/wiki/Goodhart%27s_law</em>](http://en.wikipedia.org/wiki/Goodhart%27s_law)和[<em>https://skybrary.aero/bookshelf/books/2336.pdf</em>](https://skybrary.aero/bookshelf/books/2336.pdf)。

<!-- English original
<a id="ref-idm140087959168528"></a><sup>[17](#ref-idm140087959168528-marker)</sup> See, for example, [<em>https://codeascraft.com/2012/05/22/blameless-postmortems/</em>](https://codeascraft.com/2012/05/22/blameless-postmortems/).
-->

<a id="ref-idm140087959168528"></a><sup>[17](#ref-idm140087959168528-marker)</sup> 例如，参见 [<em>https://codeascraft.com/2012/05/22/blameless-postmortems/</em>](https://codeascraft.com/2012/05/22/blameless-postmortems/)。

<!-- English original
<a id="ref-idm140087959158528"></a><sup>[18](#ref-idm140087959158528-marker)</sup> In orgs that have well-developed cultures of either. Early-stage companies likely do not have established ways to reward these job roles.
-->

<a id="ref-idm140087959158528"></a><sup>[18](#ref-idm140087959158528-marker)</sup> 在具有发达文化的组织中。早期公司可能没有确定的方式来奖励这些工作角色。

<!-- English original
<a id="ref-idm140087959155696"></a><sup>[19](#ref-idm140087959155696-marker)</sup> Indeed, arguably, that’s your <em>only</em> choice unless you outsource operations.
-->

<a id="ref-idm140087959155696"></a><sup>[19](#ref-idm140087959155696-marker)</sup> 确实，可以说，除非你将操作外包，否则这是你的 <em>only</em> 的选择。

<!-- English original
<a id="ref-idm140087959142816"></a><sup>[20](#ref-idm140087959142816-marker)</sup> For a discussion of how to apply SRE principles in different contexts, see [Chapter 20](20-sre-team-lifecycles.md#ref-sre_team_lifecycles).
-->

<a id="ref-idm140087959142816"></a><sup>[20](#ref-idm140087959142816-marker)</sup> 有关如何在不同环境中应用 SRE 原则的讨论，请参见 [第 20](20-sre-team-lifecycles.md#ref-sre_team_lifecycles) 章。

<!-- English original
<a id="ref-idm140087959126224"></a><sup>[21](#ref-idm140087959126224-marker)</sup> In other words, simply retitling a group DevOps or SRE with no other change in their organizational positioning, resulting in inevitable shaming of the team when promised improvement is not forthcoming.
-->

<a id="ref-idm140087959126224"></a><sup>[21](#ref-idm140087959126224-marker)</sup> 换句话说，简单地重新命名一个小组 DevOps 或 SRE，而他们的组织定位没有其他变化，导致在承诺的改进没有得到的情况下不可避免地羞辱团队。
