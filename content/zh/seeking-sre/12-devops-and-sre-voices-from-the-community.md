{
  "title": "第 12 章　DevOps 与 SRE：来自社区的声音",
  "heading": "第 12 章　DevOps 与 SRE：来自社区的声音",
  "weight": 18,
  "translationKey": "seeking-sre/12-devops-and-sre-voices-from-the-community",
  "source": "https://learning.oreilly.com/library/view/seeking-sre/9781491978856/ch12.html",
  "previous": "11-sre-patterns-loved-by-devops-people-everywhere",
  "following": "13-production-engineering-at-facebook"
}

> **机器翻译**：本页为机器翻译初稿，部分内容已校订。

<!-- English original
# Chapter 12. DevOps and SRE: Voices from the Community
-->

<!-- English original
<a id="ref-devops_and_sre_voices_from_the_community"></a>
-->

<a id="ref-devops_and_sre_voices_from_the_community"></a>

<!-- English original
<em>As told to David N. Blank-Edelman</em>
-->

<em>由 David N. Blank-Edelman 记录</em>

<!-- English original
<a id="ref-background-id00005"></a>
-->

<a id="ref-background-id00005"></a>

<!-- English original
## Background
-->

## 背景

<!-- English original
<a id="ref-ch12.html0"></a><a id="ref-ch12.html1"></a>From almost the very beginning of my time interacting with the SRE community, I’ve been curious about the relationship between DevOps and SRE. I’ve had the pleasure of talking about this with many smart people and heard many smart things. As far as I can tell, it’s not a settled question. Each person I have talked to added something to my understanding. When it came time to find a contributor on this topic, it seemed like the best thing I could do would be to invite as many voices into the discussion as possible.
-->

<a id="ref-ch12.html0"></a><a id="ref-ch12.html1"></a>从我与 SRE 社区互动的几乎一开始，我就一直对 DevOps 和 SRE 之间的关系感到好奇。我有幸与许多聪明人谈论这件事，并听到了许多聪明的事情。据我所知，这不是一个解决的问题。我与之交谈的每个人都为我的理解增添了一些东西。到了这个话题的贡献者的时候，我能做的最好的事情似乎是邀请尽可能多的声音参与讨论。

<!-- English original
Welcome to an experiment—an entirely crowdsourced chapter.
-->

欢迎来到一个实验——一个完全众包的章节。

<!-- English original
<a id="ref-method"></a>
-->

<a id="ref-method"></a>

<!-- English original
## Method
-->

## 方法

<!-- English original
At the end of February 2018, I put up a website with a page that asked the following:
-->

2018 年 2 月底，我建立了一个网页，其中有一个页面：

<!-- English original
> In two paragraphs or less, what do you think is the relationship between DevOps and SRE? How are they similar? How are they different? Can both be implemented at every organization? Can the two exist in the same org at the same time? And so on…
-->

> 在两段或更少的段落中，您认为 DevOps 和 SRE 之间的关系是什么？它们有何相似之处？它们有何不同？两者都可以在每个组织中实施吗？两者可以同时存在于同一个组织中吗？等等…

<!-- English original
I put a call out via Twitter and LinkedIn to my professional social network for contributions (and to ask them to pass a pointer to this web page to their network, as well, which many kindly did). In the end, Google Analytics reports 1,165 people from 34 separate countries came to the contribution page.
-->

我通过 Twitter 和 LinkedIn 向我的专业社交网络进行了电话会议（并要求他们将此网页的指针也传递到他们的网络，许多人都这样做了）。最后，Google 分析报告来自 34 个不同国家的 1,165 人来到贡献页面。

<!-- English original
<a id="ref-results"></a>
-->

<a id="ref-results"></a>

<!-- English original
## Results
-->

## 结果

<!-- English original
It was thrilling to see the sorts of thoughtful answers I received to these questions. I present to you now, only slightly copyedited, a sample of the responses<sup><a id="ref-ch12fn1-marker"></a>[1](#ref-ch12fn1)</sup> I received in no particular order and with no particular organization (so it accurately reflects the “messy” nature of the discussion as you would find it on the internet). For each reply, I’ve listed the person’s name, title, and affiliation if they chose to share that information.
-->

看到我对这些问题的各种深思熟虑的答案，真是令人兴奋。我现在向您介绍，仅稍作复制，我收到的回复样本<sup><a id="ref-ch12fn1-marker"></a>[1](#ref-ch12fn1)</sup> 没有特定的顺序和没有特定的组织（因此它准确地反映了讨论的“混乱”性质，正如您在互联网上找到的那样）。对于每个回复，我都会列出该人的姓名、头衔和隶属关系，如果他们选择共享该信息。

<!-- English original
It’s hardly a representative survey on the question, but I think it does an excellent job of showing both the heterogeneity and homogeneity of opinions on the subject. Hopefully just hearing this discussion will provide an opportunity for you to begin to form your own thoughts on the matter. I should also say that I am intentionally presenting these responses without my own comments or opinions. Rather than attempting to wrap this non-Newtonian fluid of a subject up in a neat bow (from which it would only escape) or impose my own impressions of the material on your thinking, I’m more interested in hearing your conclusions. Are you/we any closer to an answer on these questions?
-->

这几乎不是一个关于这个问题的有代表性的调查，但我认为它很好地展示了对这个主题的异质性和同质性。希望仅仅听到这个讨论将为您提供一个机会，让您开始就此事形成自己的想法。我还应该说，我故意在没有我自己的评论或意见的情况下提出这些回应。与其试图将这种非牛顿流体的主体包裹在整齐的弓中（它只会逃脱）或将我自己对材料的印象强加给你的想法，我更感兴趣地听听你的结论。您/我们是否更接近这些问题的答案？

<!-- English original
There’s obviously much more that can be said on this topic. Feel free to get in touch if you’d like to share your ideas, too, I’d love to hear them.
-->

关于这个话题，显然还有很多话要说。如果您也想分享您的想法，请随时与我们取得联系，我很想听听。

<!-- English original
<a id="ref-replies"></a>
-->

<a id="ref-replies"></a>

<!-- English original
## Replies
-->

## 回覆

<!-- English original
Site reliability is operational reliability, scalability, and efficiency. This includes business continuity (disaster recovery, high availability). The operational site becomes a product in and of itself and may include their own CI/CD for internal tooling. The automation tends toward custom tools; for example, Python with Boto library, Ruby with AWS \[Amazon Web Services\] SDK, and Go language rather than the use of high-level tools like Terraform and Ansible, as they are considered inefficient. Though this is not absolute, just a trend. SRE is programming the operations to create reliable and efficient infrastructure.
-->

站点可靠性是操作可靠性、可扩展性和效率。这包括业务连续性（灾难恢复、高可用性）。运营站点本身就成为一种产品，可能包括他们自己的内部工具 CI/CD。自动化倾向于定制工具；例如，使用 boto 库的 Python，带有 AWS \[Amazon Web Services\] SDK 的 Ruby 和 Go 语言，而不是使用 Terraform 和 Ansible 等高级工具，因为它们被认为是低效的。虽然这不是绝对的，只是一种趋势。SRE 正在对操作进行编程，以创建可靠且高效的基础设施。

<!-- English original
DevOps focuses on breaking down cultural silos and increasing efficiency or velocity of deployment (CI/CD) pipeline, from development to delivery; this includes building and pre/post artifact testing (testing before and after the artifact is built), thus CT, or <em>continual testing</em>. It takes over where Agile left off and embraces aspects of Lean. DevOps would work with optimization and integration upstream (build, test) and downstream toward deployment and delivery. There is overlap, where deployment/delivery to an operational site is a shared domain with SRE. There is also opposing ideals where DevOps is integrated across the pipeline, SRE is only on the operational infrastructure, and would be considered a silo under strict DevOps philosophy.<a id="ref-idm45637753386360"></a>
-->

DevOps 专注于打破文化孤岛并提高从开发到交付的效率或部署速度 (CI/CD) 管道；这包括构建和预/后伪影测试（伪影之前和之后的测试），因此 CT 或 <em>连续测试</em>。它接管了敏捷停止并包含精益方面的地方。DevOps 将在上游（构建、测试）和下游进行优化和集成，以实现部署和交付。有重叠，部署/交付到运营站点是一个与 SRE 的共享域。还有一些相反的理想，即 DevOps 整合到整个管道中，SRE 仅在运营基础设施上，并且在严格的 DevOps 理念下将被视为一个筒仓。<a id="ref-idm45637753386360"></a>

<!-- English original
<em><strong>—Joaquin Menchaca, Senior DevOps engineer, NinjaPants Consulting</strong></em>
-->

<em><strong>——Joaquin Menchaca，Ninjapants Consulting 高级 DevOps 工程师</strong></em>

<!-- English original
◆ ◆ ◆
-->

◆ ◆ ◆

<!-- English original
While many consider DevOps to be a single framework, it is in fact an umbrella for a pipeline of practices that span the organization’s value stream from concept to value creation. Most DevOps practices focus on the stages from development through deployment as Continuous Integration, Continuous Delivery and Continuous Deployment. To my mind, SRE is a natural extension of DevOps as Continuous Operations.
-->

虽然许多人认为 DevOps 是一个单一的框架，但它实际上是跨越组织价值流的一系列实践的总括，从概念到价值创造。大多数 DevOps 实践侧重于从开发到部署的各个阶段，如持续集成、持续交付和持续部署。在我看来，SRE 是 DevOps 作为连续操作的自然延伸。

<!-- English original
Under that same umbrella, SRE plays a key role in aligning and evolving ITIL/ITSM processes to DevOps. Monolithic processes such as incident, problem, knowledge, change and service-level management become less of a constraint and more of an enabler when managed and executed at the SRE level in order to accommodate the faster and more frequent flow of changes. Why? Because SRE is not only a set of practices: there is a defined SRE role with a set of responsibilities. That is another fundamental difference between SRE and DevOps; there is not a clearly defined “DevOps Engineer” role.
-->

在同样的保护伞下，SRE 在将 ITIL/ITSM 流程与 DevOps 进行协调和发展方面发挥着关键作用。在 SRE 级别进行管理和执行时，诸如事件、问题、知识、变更和服务水平管理等单一过程变得不再受制约，而是更多的推动力，以适应更快、更频繁的变化流程。为什么？因为 SRE 不仅仅是一套实践：有一个定义的 SRE 角色和一组职责。这是 SRE 和 DevOps 之间的另一个根本区别；没有明确定义的“DevOps 工程师”角色。

<!-- English original
<em><strong>—Jayne Groll, CEO, DevOps Institute</strong></em>
-->

<em><strong>——DevOps 研究所首席执行官 Jayne Groll</strong></em>

<!-- English original
◆ ◆ ◆
-->

◆ ◆ ◆

<!-- English original
DevOps is underpinned by three principles: systems thinking (looking at the whole system not just your slice), amplifying feedback loops, and a culture of continual experimentation and learning. SRE adheres to these same principles, as evidenced by SLOs, error budgets, and its involvement in all aspects of a system. In some ways, SRE is one way to go about doing DevOps, much like scrum is one way to implement Agile.
-->

DevOps 以三个原则为基础：系统思维（看整个系统不仅仅是你的切片）、放大反馈循环以及持续实验和学习的文化。SRE 遵循这些相同的原则，SLO、错误预算及其对系统各个方面的参与都证明了这一点。在某些方面，SRE 是进行 DevOps 的一种方式，就像 Scrum 是实现敏捷的一种方法。

<!-- English original
SRE differentiates itself from DevOps by its focus on engineering solutions. This focus on code enables scaling at a level other solutions cannot approach, making SRE essentially a highly scalable DevOps. Put another way, SRE is an engineering-solutions-focused implementation of DevOps.<a id="ref-idm45637753369832"></a>
-->

SRE 通过专注于工程解决方案将自己与 DevOps 区分开来。这种对代码的关注使得在其他解决方案无法接近的水平上进行扩展，使 SRE 本质上是一个高度可扩展的 DevOps。换句话说，SRE 是 DevOps 以工程解决方案为重点的实现。<a id="ref-idm45637753369832"></a>

<!-- English original
<strong><em>—Tanner Lund, Microsoft</em></strong>
-->

<strong><em>——坦纳隆德，微软</em></strong>

<!-- English original
◆ ◆ ◆
-->

◆ ◆ ◆

<!-- English original
I believe DevOps came up from the industry as an answer to the relentless increase in operational complexity driven by two huge trends in technology: the migration to the cloud, and immutable infrastructure plus infrastructure-as-code. With every company out there scrambling desperately to move to cloud providers and drastically change their cost structure and therefore valuation (cloud providers are variable operational costs, not fixed), and all companies trying desperately to catch up with the latest infrastructure-as-code breakthroughs (Docker and Kubernetes), operational complexity is increasing exponentially. Most companies lack the skill set and engineering culture treats that enable for a healthy balance of forces to release innovation and operate it reliably.
-->

我相信 DevOps 从行业中脱颖而出，是对两大技术趋势推动的运营复杂性不断增长的回应：迁移到云端，以及不可变基础设施和基础设施作为代码。每家公司都拼命争取转移到云提供商并彻底改变其成本结构并因此进行估值（云提供商是可变运营成本，而不是固定的），所有公司都在拼命赶上最新的基础设施即代码突破（Docker 和 Kubernetes），运营复杂度呈指数级增长。大多数公司缺乏能够平衡力量的技能组合和工程文化对待，以释放创新并可靠地运行它。

<!-- English original
I believe SRE is just Google’s, Microsoft’s, LinkedIn’s, Facebook’s and other huge companies’ efforts to tackle the same issue. These companies have been dealing with this level of operational complexity of this scale for well over a decade now, with many generations of engineering teams adopting it, executing, and moving on. Add to that a higher expectation of reliability and performance on their products, and you have a recipe for top-tier practices, well defined and polished for both learning and implementing at a team level. I believe SRE is basically DevOps, but it’s ahead by a whole decade of trial and error, and it now, thanks to a few books and whitepapers, has been made available for the rest of the industry to learn and adopt.<a id="ref-idm45637753373128"></a>
-->

我相信 SRE 只是 Google、Microsoft、LinkedIn、Facebook 和其他大公司解决同样问题的努力。十多年来，这些公司一直在处理这种规模的运营复杂性，许多代工程团队都采用、执行和继续前进。再加上对他们产品的可靠性和性能的更高期望，您就有了一个顶级实践的秘诀，这些实践的定义和完善，在团队级别的学习和实施中都得到了很好的定义和完善。我相信 SRE 基本上是 DevOps，但它已经领先了整个十年的反复试验，现在，由于一些书籍和白皮书，它已被提供给行业的其他人学习和采用。<a id="ref-idm45637753373128"></a>

<!-- English original
<strong><em>—Santiago Suarez Ordoñez, CTO, Blameless</em></strong>
-->

<strong><em>——Santiago Suarez Ordoñez，首席技术官，无可指责</em></strong>

<!-- English original
◆ ◆ ◆
-->

◆ ◆ ◆

<!-- English original
I think fundamentally these roles are very similar, but the difference is more in their focus in relation to the needs of the business. For a smaller business, or newer teams in larger businesses, things may be a bit more manual as there hasn’t been someone there to automate their common tasks. This may mean there is more of an immediate need for an operations engineer. I see a site reliability engineer as the natural progression after teaching an operations engineer how to apply software engineering principles to their work (DevOps), and they’ve automated away a sizable amount of their operational work. As part of this exercise, they’ve scaffolded and operated services that need to be available and reliable at scale. This gives them the necessary experience to step in to other projects and help implement improvements as well as to intuit software engineering patterns that will result in better systems.
-->

我认为从根本上说，这些角色非常相似，但不同之处在于它们对业务需求的关注程度更大。对于较小的企业或大型企业中的较新团队，事情可能会更加手动一些，因为没有人在那里自动化他们的共同任务。这可能意味着对运营工程师的迫切需求。我认为 SRE 工程师是在教授运营工程师如何将软件工程原则应用于他们的工作（DevOps）后的自然进步，他们已经自动化了相当多的运营工作。作为这项工作的一部分，他们已经为需要大规模提供和可靠的服务提供了支架和运营的服务。这为他们提供了必要的经验，可以介入其他项目并帮助实施改进以及直觉将导致更好系统的软件工程模式。

<!-- English original
I think these roles can be implemented at most organizations, but they will probably happen at slightly different times. The infrastructure being used to support the business should be built out, and then dedicated people can focus on building more reliable systems on top of these in a consistent way. This would really mean probably starting with operations engineers and focusing their work in a way that has them eventually acting like site reliability engineers. Starting to adopt an SRE program is not a sign that those doing Ops aren’t needed, or are deprecated, but in fact they are probably needed more to help continue to iterate on the supporting infrastructure and systems to ensure it continues to meet the demands of the business. While the core focus of these two roles is slightly different, it’s important to remember that they both can complement each other when used effectively within a single organization.<a id="ref-idm45637753388408"></a>
-->

我认为这些角色可以在大多数组织中实施，但它们可能会发生在稍微不同的时间。用于支持业务的基础设施应该建立起来，然后敬业的人可以专注于以一致的方式在这些基础上构建更可靠的系统。这实际上可能意味着从运营工程师开始，并以一种最终让他们像 SRE 工程师一样行事的方式集中他们的工作。开始采用 SRE 计划并不表明那些做 OP 的人不需要或被弃用，但实际上可能需要更多帮助继续迭代支持基础设施和系统，以确保其继续满足业务的需求。虽然这两个角色的核心焦点略有不同，但重要的是要记住，当在单个组织中有效使用时，它们都可以相互补充。<a id="ref-idm45637753388408"></a>

<!-- English original
<strong><em>—Tim Heckman, senior site reliability engineer, Netflix, Inc.</em></strong>
-->

<strong><em>——Tim Heckman，高级 SRE 工程师，Netflix, Inc.</em></strong>

<!-- English original
◆ ◆ ◆
-->

◆ ◆ ◆

<!-- English original
DevOps and SRE are engineering practices with a heavy focus on collaboration and automation in a culture where learning from failure is championed. Whereas DevOps focuses on frequent delivery of customer functionality in an Agile way, SREs concentrate on releasing products as reliably as possible by supporting DevOps teams with their expertise.
-->

DevOps 和 SRE 是工程实践，在支持从失败中学习的文化中，重点关注协作和自动化。DevOps 专注于以敏捷的方式频繁交付客户功能，而 SRE 专注于通过支持 DevOps 团队的专业知识来尽可能可靠地发布产品。

<!-- English original
Considering they share their fundamental principles, SRE and DevOps can coexist pretty easily as long as the organization is clear on the responsibility of build and run. Within ING, BizDevOps teams are end to end responsible for their service(s) and its incident response: SREs deliver monitoring and alerting solutions, work on traffic modeling, ChatOps and introducing a blameless culture where we embrace failure to our organization via postmortems and chaos engineering. The ratio of SRE versus DevOps is 7 to 1,700 engineers for the retail bank of ING in the Netherlands, and I think our SRE team is a bit on the smaller side compared to other organizations. Hiring SREs can be more difficult than hiring DevOps engineers due to the demand of automation capabilities, full-stack engineering skills, reliability mindset and soft skills required for consulting and educating others about SRE related topics.<a id="ref-idm45637753358920"></a><a id="ref-idm45637753379528"></a>
-->

考虑到他们分享他们的基本原则，只要组织清楚地了解构建和运行的责任，SRE 和 DevOps 就可以很容易地共存。在 ING 中，BizDevOps 团队对他们的服务及其事件响应负责端到端：SRE 提供监控和告警解决方案、进行交通建模、聊天和引入一种无可指责的文化，我们通过事后复盘和 Chaos Engineering 向我们的组织提供失败。SRE 与 DevOps 的比率为荷兰 ING 零售银行的 7 至 1,700 名工程师，我认为与其他组织相比，我们的 SRE 团队有点偏小。由于对自动化能力、全栈工程技能、可靠性思维方式和咨询和教育他人有关 SRE 相关主题的需求，招聘 SRE 可能比聘请 DevOps 工程师更困难。<a id="ref-idm45637753358920"></a><a id="ref-idm45637753379528"></a>

<!-- English original
<strong><em>—Janna Brummel and Robin van Zijll, IT chapter lead SRE and SRE/product owner, ING, respectively</em></strong>
-->

<strong><em>——Janna Brummel 和 Robin Van Zijll，分别是 SRE 和 SRE/产品所有者，ING</em></strong>

<!-- English original
◆ ◆ ◆
-->

◆ ◆ ◆

<!-- English original
From a purist view, in short DevOps is practice where the objective is to increase feedback cycles by reducing handoffs and increasing collaboration, whereas SRE is more aligned to actual role titles and is more engineering focused, driving change specifically through engineering outcomes. Where they are similar is that they both require a mindset, behavior and culture change. I do not agree with the term DevOps engineer, but in my mind that is what I view an SRE to be.
-->

从纯粹主义的角度来看，DevOps 的目标是通过减少交接和增加协作来增加反馈周期，而 SRE 更符合实际的角色标题，更注重工程，特别是通过工程成果推动变革。它们相似的地方是它们都需要心态、行为和文化的变化。我不同意 DevOps 工程师这个词，但在我看来，这就是我认为 SRE 的样子。

<!-- English original
DevOps can and should be implemented in every organization adopting Agile or an iterative way of working so as to close the feedback loop cycle to product owners or those owning the backlog of features to ensure service management waste is known and addressed. SRE’s are compatible with organizations that have or seek to foster an engineering culture and eliminate waste and find efficiencies with engineering outcomes. Both can coexist at the same time in the same organization when the organization is big enough or old enough. Organizations with what many people term as “legacy systems” can easily allow for DevOps ways of working while they form up targeted SRE teams for more green fields or evergreen systems. As the wise old proverb says, how do you eat an elephant? One bite at a time.<a id="ref-idm45637753345624"></a>
-->

DevOps 可以而且应该在每个组织中实施，采用敏捷或迭代的工作方式，以关闭产品所有者或拥有积压功能的人的反馈循环周期，以确保服务管理浪费是已知和解决的。SRE 与那些拥有或寻求培养工程文化和消除浪费并发现工程成果的效率的组织兼容。当组织足够大或足够老时，两者都可以同时在同一组织中共存。许多人称之为“遗产系统”的组织可以轻松地为 DevOps 的工作方式提供服务，同时他们为更多的绿色领域或常绿系统组建有针对性的 SRE 团队。正如明智的老谚语所说，你怎么吃大象？一次咬一口。<a id="ref-idm45637753345624"></a>

<!-- English original
<strong><em>—Michael Ewald, head of operations</em></strong>
-->

<strong><em>——Michael Ewald，运营主管</em></strong>

<!-- English original
◆ ◆ ◆
-->

◆ ◆ ◆

<!-- English original
Though my own title violates my own advice (and advice noted elsewhere), the term “DevOps” in a job title is inherently impractical. DevOps is more a philosophy, methodology, or practice one follows, much the same as Agile. Though one having a job title such as “Agile Developer” seems absurd in today’s world, it’s likely “DevOps Engineer” may (and arguably should) one day follow suit.
-->

尽管我自己的头衔违反了我自己的建议（以及其他地方提到的建议），但职位中的“DevOps”一词本质上是不切实际的。DevOps 更像是一种哲学、方法论或实践，与敏捷相似。尽管在当今世界拥有“敏捷开发人员”等职位似乎很荒谬，但“DevOps 工程师”可能会（可以说应该）有一天会效仿。

<!-- English original
An SRE tends to generalize the functions of the job. Be it they follow DevOps principles, Agile principles, or the next hot trend, their function remains the same: ensure the reliability of the “site” in all of its components, down to the underlying infrastructure, using methodology adopted and recognized as a fit for accomplishing that task.<a id="ref-idm45637753355592"></a>
-->

SRE 倾向于概括作业的功能。无论他们遵循 DevOps 原则、敏捷原则还是下一个热点趋势，它们的功能保持不变：确保“站点”在其所有组件中的可靠性，直至底层基础设施，使用采用和公认的方法来完成这项任务。<a id="ref-idm45637753355592"></a>

<!-- English original
<strong><em>—Keith McDuffee, senior manager, infrastructure &amp; DevOps, Cardinal Health</em></strong>
-->

<strong><em>—Keith McDuffee，基础设施和基础设施高级经理 DevOps，红衣主教健康</em></strong>

<!-- English original
◆ ◆ ◆
-->

◆ ◆ ◆

<!-- English original
DevOps and SRE are related, and we are all developers again. In my first job at IBM in the early 80’s, three kinds of people helped us ship products (“program products” back then): product programmers, systems programmers, and electricians. People who worked on program products were developers, systems programmers were developers. We’ve just gone back to a good model; we’re all developers. Some developers are responsible for keeping their software up and running as a platform for other developers, those developers are responsible for keeping their software up and running for other types of customers. In the modern world, both DevOps and SRE are oriented toward building and operating software, which is the concern of anyone who builds and operates a software product.
-->

DevOps 和 SRE 是相关的，我们又是开发人员。在我 80 年代初在 IBM 的第一份工作中，三种人帮助我们运送产品（当时的“程序产品”）：产品程序员、系统程序员和电工。从事程序产品工作的人是开发人员，系统程序员是开发人员。我们刚刚回到了一个好的模型；我们都是开发者。一些开发人员有责任为其他开发人员保持他们的软件正常运行和运行，这些开发人员有责任为其他类型的客户保持他们的软件的运行和运行。在现代世界中，DevOps 和 SRE 都倾向于构建和操作软件，这是任何构建和运营软件产品的人都关心的问题。

<!-- English original
As to the differences between DevOps and SRE, and whether they can coexist, every organization will likely have a different approach, just as Agile can be practiced differently by different teams. But, whether the customers of your software product are other software developers, or people shopping for a new pair of shoes, you need to build and operate products holistically, and avoid drawing boundaries around DevOps/SRE developers and other software developers. In some organizations, separating “DevOps” and “SRE” may be more driven by organizational or political structure rather than by a meaningful difference between the two. We are all developers, again.<a id="ref-idm45637753340216"></a>
-->

至于 DevOps 和 SRE 之间的差异，以及它们是否可以共存，每个组织都可能有不同的方法，就像敏捷可以被不同的团队以不同的方式实践一样。但是，无论您的软件产品的客户是其他软件开发人员，还是购买一双新鞋的人，您都需要全面构建和运营产品，并避免围绕 DevOps/SRE 开发人员和其他软件开发人员划定界限。在一些组织中，将“DevOps”和“SRE”分开可能更多地受组织或政治结构的驱动，而不是两者之间的有意义的差异。再一次，我们都是开发者。<a id="ref-idm45637753340216"></a>

<!-- English original
<strong><em>—Paula Paul, technology principal, ThoughtWorks</em></strong>
-->

<strong><em>——Paula Paul，ThoughtWorks 技术负责人</em></strong>

<!-- English original
◆ ◆ ◆
-->

◆ ◆ ◆

<!-- English original
Site Reliability Engineering: we don’t know what DevOps is, but we know we’re something slightly different.<a id="ref-idm45637753360696"></a>
-->

SRE：我们不知道 DevOps 是什么，但我们知道我们的情况略有不同。<a id="ref-idm45637753360696"></a>

<!-- English original
<strong><em>—Mike Doherty, successful reliability escapee</em></strong>
-->

<strong><em>—Mike Doherty，成功的可靠性逃脱</em></strong>

<!-- English original
◆ ◆ ◆
-->

◆ ◆ ◆

<!-- English original
If you look at job advertisements the answer is quite clear: the industry has decided that DevOps engineers focus on the SDLC pipeline with occasional responsibilities for production operations. Job advertisements for SREs focus on production operations with occasional responsibilities for the SDLC pipeline. The two are the same thing: The difference is in emphasis ([Figure 12-1](#ref-limoncelli_model_of_srecomma_devopscomma)).
-->

如果您查看招聘广告，答案很明确：行业已决定 DevOps 工程师专注于 SDLC 管道，偶尔负责生产运营。SRE 的招聘广告专注于生产运营，偶尔对 SDLC 管道负责。两者是相同的：差异在于强调（[图 12-1](#ref-limoncelli_model_of_srecomma_devopscomma)）。

<!-- English original
<a id="ref-limoncelli_model_of_srecomma_devopscomma"></a>
-->

<a id="ref-limoncelli_model_of_srecomma_devopscomma"></a>

<!-- English original
![The Limoncelli Model of SRE, DevOps, and Agile strategies.](assets/ssre_1201.png)
-->

![SRE、DevOps 和敏捷策略的 Limoncelli 模型。](assets/ssre_1201.png)

<!-- English original
<em>Figure 12-1. The Limoncelli model of SRE, DevOps, and Agile strategies</em>
-->

<em>图 12-1　SRE、DevOps 和敏捷策略的 Limoncelli 模型</em>

<!-- English original
<a id="ref-idm45637753363864"></a>Google SREs can focus on the later parts of the pipeline because within Google the earlier phases are either solved problems or delegated to other teams. Over time SRE has been able to purify their focus: excellence in operations. They dive into the earlier parts of the pipeline as a means to an end. If a production problem is rooted in insufficient or sloppy CI/CD discipline, SREs will parachute into the developer area and make improvements until production is no longer affected. DevOps, historically, have emphasized the earlier parts of the pipeline because DevOps are stuck solving the entire problem and experience has shown that transforming a project to use CI/CD is a prerequisite to everything else. This is not to say that DevOps does not care about production operations, but if you look at DevOps job advertisements and stories of “DevOps Transformations” they all tend to focus on moving a company towards CI/CD. Once CI/CD enables rapid releases, the focus changes to production operations and likewise job titles often then change to SRE.<a id="ref-idm45637753335128"></a>
-->

<a id="ref-idm45637753363864"></a>Google SRE 可以专注于管道的后续部分，因为在 Google 的早期阶段要么解决了问题，要么委派给其他团队。随着时间的推移，SRE 能够净化他们的重点：卓越的运营。它们潜入管道的早期部分，作为达到目的的手段。如果生产问题植根于不充分或草率的 CI/CD 纪律，SRE 将跳伞进入开发商区域并进行改进，直到生产不再受到影响。从历史上看，DevOps 强调了管道的早期部分，因为 DevOps 坚持解决整个问题，而经验表明，将项目转变为使用 CI/CD 是其他一切的先决条件。这并不是说 DevOps 不关心生产运营，但如果你看看 DevOps 招聘广告和“DevOps 转型”的故事，他们都倾向于将公司转向 CI/CD。一旦 CI/CD 启用快速发布，生产操作的焦点会发生变化，并且职位名称通常会更改为 SRE。<a id="ref-idm45637753335128"></a>

<!-- English original
<strong><em>—Thomas A. Limoncelli, SRE manager, Stack Overflow, Inc., Google SRE Alum</em></strong>
-->

<strong><em>—Thomas A. Limoncelli，SRE 经理，Stack Overflow, Inc.，Google SRE 校友</em></strong>

<!-- English original
◆ ◆ ◆
-->

◆ ◆ ◆

<!-- English original
They are similar in that both have a heavy focus on automation around developer and operations workflows. DevOps focuses on upgrading old workflows and cultures with efficient tools and strategies that scale. SRE focuses on preventing customer downtime by autohealing on events, knowing when there’s something wrong as soon as possible and load testing to plan for future capacity.
-->

它们的相似之处在于两者都非常关注围绕开发人员和运营工作流程的自动化。DevOps 专注于使用可扩展的高效工具和策略升级旧的工作流程和文化。SRE 专注于通过自动治疗事件来防止客户停机，了解何时出现问题并进行负载测试以计划未来的容量。

<!-- English original
DevOps is for newer teams to Agile that need to improve tooling and culture. SRE is for established Agile teams that are looking to improve uptime, monitoring, sanity and peace of mind. To use some actual examples, moving to the cloud should be a DevOps initiative, while setting up a failover disaster recovery site would be SRE. Both can be implemented together, as there will be people and parts of your company that are in different stages.<a id="ref-idm45637753323528"></a>
-->

DevOps 是为需要改进工具和文化的新团队提供敏捷的。SRE 适用于寻求改善正常运行时间、监控、理智和安心的成熟敏捷团队。要使用一些实际示例，迁移到云应该是 DevOps 计划，而设置故障转移灾难恢复站点将是 SRE。两者都可以一起实施，因为您公司的人员和部分处于不同的阶段。<a id="ref-idm45637753323528"></a>

<!-- English original
<strong><em>—Jefferson Hale, site reliability engineer, Seismic Games</em></strong>
-->

<strong><em>——Jefferson Hale，SRE 工程师，地震游戏</em></strong>

<!-- English original
◆ ◆ ◆
-->

◆ ◆ ◆

<!-- English original
An SRE typically doesn’t manage infrastructure. They might manage debugging dashboards or help to build them. DevOps seems more concerned with automating toil away from all humans.<a id="ref-idm45637753329672"></a>
-->

SRE 通常不管理基础设施。他们可能会管理调试仪表板或帮助构建它们。DevOps 似乎更关心将琐碎事务自动化远离所有人。<a id="ref-idm45637753329672"></a>

<!-- English original
<strong><em>—Adam Shannon, software engineer, Jack Henry and Associates</em></strong>
-->

<strong><em>——Adam Shannon，软件工程师，Jack Henry and Associates</em></strong>

<!-- English original
◆ ◆ ◆
-->

◆ ◆ ◆

<!-- English original
DevOps is, at its core, an amalgam of various IT practices from Lean, Agile, etc. Instilling a DevOps culture in an organization is a lot like embracing open source in an organization. It’s a new way of doing the things you’ve done before. But, like open source, you can do them faster and cheaper. However, where open source is about the software, DevOps is about the people, processes, and to a much lesser extent, tooling.
-->

DevOps 的核心是精益、敏捷等各种 IT 实践的综合体。在组织中灌输 DevOps 文化很像在组织中拥抱开源。这是一种新的方式来做你以前做过的事情。但是，就像开源一样，您可以更快、更便宜地完成它们。然而，在开源是关于软件的地方，DevOps 是关于人、流程的，而且在较小程度上是工具。

<!-- English original
SRE, on the other hand, takes a very analytical approach to service and software in production. Utilizing metrics, thresholds, SLAs, and SLOs a team can point to concrete facts about a system. There is no reason DevOps and SRE can’t work together. As a matter of fact, they make a lot of sense when paired together. Taking what an SRE team learns about production use of code and feeding it back into the delivery pipeline is literally “The Third Way” in DevOps.<a id="ref-idm45637753320056"></a>
-->

另一方面，SRE 对生产中的服务和软件采取了非常分析的方法。利用指标、阈值、SLA 和 SLO 团队可以指出有关系统的具体事实。DevOps 和 SRE 无法一起工作是没有理由的。事实上，当它们配对时，它们很有意义。将 SRE 团队了解到的有关代码生产使用的知识并将其反馈到交付管道中实际上是 DevOps 中的“第三种方式”。<a id="ref-idm45637753320056"></a>

<!-- English original
<strong><em>—Chris Short, senior DevOps advocate, SJ Technologies</em></strong>
-->

<strong><em>—SJ Technologies 高级 DevOps 倡导者 Chris Short</em></strong>

<!-- English original
◆ ◆ ◆
-->

◆ ◆ ◆

<!-- English original
To me, SRE and DevOps are similar but not the same. I view SRE as being the next evolution of a more traditional operations (system/network) environment that brings what was missing most from such an environment, the view of the software engineer in the operations. It is still highly skilled and focused teams managing the infrastructure, and the SRE world still seems to be a silo, but one that has taken system administration to the next level and continues to evolve and grow with modern infrastructure, platforms, tools, and concepts. Compared to SRE, I think that DevOps is most valuable when it is used as a means to facilitate better relationships between all parts of the business. DevOps introduces an operations mindset to software developers and a software mindset and understanding to the operations team. DevOps also leverages and keeps up with modern infrastructure, platforms, tools, and concepts, but it’s the cultural shifts and building of a shared sense of ownership across all teams that is the most valuable.
-->

对我来说，SRE 和 DevOps 是相似的，但并不相同。我认为 SRE 是一个更传统的运营（系统/网络）环境的下一个演变，它带来了这样一个环境中最缺少的东西，即软件工程师在运营中的观点。它仍然是管理基础设施的高技能和专注的团队，SRE 世界似乎仍然是一个孤岛，但将系统管理提升到一个新的水平，并随着现代基础设施、平台、工具和概念的不断发展和发展。与 SRE 相比，我认为 DevOps 被用作促进业务所有部分之间更好关系的一种手段时，它是最有价值的。DevOps 向软件开发人员介绍了一种运营思维方式，并为运营团队介绍了一种软件思维方式和理解力。DevOps 还利用并跟上现代基础设施、平台、工具和概念，但最有价值的是所有团队的文化转变和共享的主人翁意识。

<!-- English original
Can the two coexist? Yes. Should they coexist? It depends. What are the goals of the business, the organization(s), and team(s)? Not everything is one size fits all. SRE works great for very large organizations like Google, where it was born, who have very specific and very complex problems, but it might not make sense for you and your organization. The same is true for DevOps. As much as there is good that comes from DevOps, the benefits only come from everyone in the business being bought in.<a id="ref-idm45637753319448"></a>
-->

两者能并存吗？是的。他们应该共存吗？这取决于。企业、组织和团队的目标是什么？并非所有东西都是一种尺寸适合所有人。SRE 适用于像 Google 这样的大型组织，它们诞生的地方存在非常具体且非常复杂的问题，但这对您和您的组织来说可能没有意义。DevOps 也是如此。尽管 DevOps 带来了好处，但其好处仅来自被收购的企业中的每个人。<a id="ref-idm45637753319448"></a>

<!-- English original
<strong><em>—Sean Lutner, infrastructure architect, Edgewise Networks, Inc.</em></strong>
-->

<strong><em>—Sean Lutner，基础架构架构师，Edgewise Networks, Inc.</em></strong>

<!-- English original
◆ ◆ ◆
-->

◆ ◆ ◆

<!-- English original
To many <a id="ref-idm45637753309576"></a>large enterprises, the primary difference between DevOps and SRE are their ages as buzzwords. Outside of Google, the term DevOps is at least six years older than SRE. This means the books, blogs, conferences, and experts associated with SRE have had far less time to exert influence. So far, there have been significant overlaps in the subject matter and advice from DevOps and SRE. Both have produced great guidance on tools, processes, platforms, cultures, and places of work. Not everything SRE espouses will be entirely new, but it is all (well, mostly...) worth paying attention to, and anyone interested in the DevOps movement would be foolish to ignore it.
-->

对于许多 <a id="ref-idm45637753309576"></a> 大型企业来说，DevOps 和 SRE 之间的主要区别在于它们作为流行语的年龄。在 Google 之外，DevOps 一词至少比 SRE 早六年。这意味着与 SRE 相关的书籍、博客、会议和专家的影响力要少得多。到目前为止，DevOps 和 SRE 的主题和建议存在重大重叠。两者都对工具、流程、平台、文化和工作场所产生了很好的指导。并非所有 SRE 支持的东西都是全新的，但它是所有（嗯，主要是……）值得关注的，任何对 DevOps 运动感兴趣的人都会愚蠢地忽略它。

<!-- English original
It is, however, wrong to think of SRE as being just another name for DevOps. Often (and slightly ironically) people talking about DevOps tend to focus more on the development and release part of the software delivery life cycle compared to the operations side. SRE, on the other hand, has an existential leaning toward improving operations. To some extent, if DevOps can be thought of as stepping in where Agile moved a bottleneck in delivery from development to releasing code, SRE is stepping in to alleviate a new bottleneck in operating and scaling the live running of systems. SRE is also comfortable being something DevOps never was: a job title (and at that, one capable of giving an instant morale boost to folks working in operations). Finally, the SRE movement provides useful new terminology to increase discussion of topics such as repetitive manual work (toil) and release management (launch configuration engineer).<a id="ref-idm45637753298408"></a>
-->

然而，将 SRE 视为 DevOps 的另一个名称是错误的。与操作方面相比，谈论 DevOps 的人们通常（而且有点讽刺地）倾向于更多地关注软件交付生命周期的开发和发布部分。另一方面，SRE 具有改善运营的生存倾向。在某种程度上，如果可以将 DevOps 视为介入的地方，Agile 将交付的瓶颈从开发转移到发布代码，SRE 正在介入以缓解运行和扩展系统实时运行的新瓶颈。SRE 也很自在地成为 DevOps 从未有过的东西：一个职位（并且在此，能够为从事运营工作的人提供即时士气）。最后，SRE 运动提供了有用的新术语，以增加对重复手工工作 (琐碎事务) 和释放管理 (Launch Configuration Engineer) 等主题的讨论。<a id="ref-idm45637753298408"></a>

<!-- English original
<strong><em>—Mark Rendell, principal director, Accenture</em></strong>
-->

<strong><em>——埃森哲首席董事 Mark Rendell</em></strong>

<!-- English original
◆ ◆ ◆
-->

◆ ◆ ◆

<!-- English original
Reliability engineering and DevOps aim to solve the same problem set that most of the world is now realizing they are faced with: keeping digital services always online and available while improving functionality and operability over time. While DevOps remains elusive in a manifesto-type definition, reliability engineering assigns a more concrete role and responsibility to the term in many ways. At its core, site reliability engineering embodies and encourages the same exact principles that have been associated with DevOps since the term began entering the web operations lexicon. Building and operating digital services with 24/7 availability expectations has become a necessity for more than just Software as a Service vendors. Businesses, governments, and organizations across nearly every industry are faced with balancing rapid development of new functionality with maintaining the health and availability of the service.
-->

可靠性工程和 DevOps 旨在解决世界上大多数人现在所面临的相同问题集：保持数字服务始终在线和可用，同时随着时间的推移改善功能和可操作性。虽然 DevOps 在宣言类型的定义中仍然难以捉摸，但可靠性工程在许多方面为该术语分配了更具体的角色和责任。SRE 的核心是体现和鼓励自该术语开始进入 Web 运营词典以来与 DevOps 相关的确切原则。构建和运营具有 24/7 可用性预期的数字服务已成为不仅仅是软件即服务供应商的必需品。几乎每个行业的企业、政府和组织都面临着平衡新功能的快速发展与维护服务的健康和可用性。

<!-- English original
Engineering practices, teams, and individuals lumped in to the title of SRE helps businesses assign a concrete effort to these roles. The core reason for the existence of an SRE (team, individual, etc.) is to leverage technical skills in systems architecture, automation, and problem-solving along with social skills of collaboration and communication to seek new ways to know more about the system as a whole. This then feeds engineering teams to continuously seek out new and better ways of developing software as well as improving the architecture and delivery pipelines.<a id="ref-idm45637753306296"></a>
-->

工程实践、团队和个人被集中在 SRE 的标题中，帮助企业为这些角色分配具体的努力。SRE（团队、个人等）存在的核心原因是利用系统架构、自动化和解决问题的技术技能以及协作和沟通的社交技能，以寻求新的方式来了解整个系统。然后，这为工程团队不断寻找新的和更好的软件开发方法以及改进架构和交付管道提供了动力。<a id="ref-idm45637753306296"></a>

<!-- English original
<strong><em>—Jason Hand, Senior Cloud Ops Advocate, Microsoft (formerly VictorOps)</em></strong>
-->

<strong><em>——Jason Hand，微软高级云运营倡导者（前身为 VictorOps）</em></strong>

<!-- English original
◆ ◆ ◆
-->

◆ ◆ ◆

<!-- English original
At <a id="ref-idm45637753288248"></a>PayPal, we believe that site reliability engineers are both the ultimate enablers as well as the ideal practitioners of DevOps. To that end, we engineer for reliability in two major ways. The first, as platform providers, building and constantly improving the key tools that enable other SRE, dev, and ops teams across the enterprise. The second, as the embedded experts within business-critical product teams where dedicated reliability engineering is required to achieve world-class availability, productivity, and more.
-->

在 <a id="ref-idm45637753288248"></a> PayPal，我们相信 SRE 工程师既是最终的推动者，也是 DevOps 的理想实践者。为此，我们以两种主要方式设计可靠性。第一，作为平台提供商，构建和不断改进使企业内其他 SRE、开发和运营团队的关键工具。第二，作为业务关键产品团队中的嵌入式专家，需要专门的可靠性工程来实现世界一流的可用性、生产力等。

<!-- English original
As we’ve grown in our practice of DevOps, we’ve found that the mental model that a gifted SRE is able to develop around a complex system like PayPal is increasingly needed within the organization. This mental model is key to the development, by SRE, of highly effective tools and platforms. This mental model also enables SRE capabilities that are uniquely valuable to the wider dev and ops teams such as the exporting of systems knowledge, sharing in ownership of critical services, drawing on expertise during critical incidents, and driving insightful postmortems.<a id="ref-idm45637753302856"></a>
-->

随着我们在 DevOps 实践中的成长，我们发现在组织中越来越需要有天赋 SRE 能够围绕像 PayPal 这样的复杂系统开发的心理模型。这种心理模型是 SRE 开发高效工具和平台的关键。这种心理模型还支持对更广泛的开发和运营团队具有独特价值的 SRE 功能，例如系统知识的导出、关键服务的所有权共享、关键事件中的专业知识以及推动有洞察力的事后复盘。<a id="ref-idm45637753302856"></a>

<!-- English original
<strong><em>—Andrew Farmer, senior manager, SRE, PayPal, Inc.</em></strong>
-->

<strong><em>——Andrew Farmer，SRE，Paypal，Inc。</em></strong>

<!-- English original
◆ ◆ ◆
-->

◆ ◆ ◆

<!-- English original
I believe SRE is a practice that can help DevOps at scale. DevOps alone worked fine for us while we scaled the company from 8 to 20 teams. However, as the number of engineering teams practicing DevOps grew, it became apparent we needed something overarching to help guide and support those teams. Lessons weren’t being shared across all teams, and reliable practices weren’t always getting the attention they needed.
-->

我相信 SRE 是一种可以大规模帮助 DevOps 的做法。当我们将公司从 8 个团队扩展到 20 个团队时，仅 DevOps 就为我们工作得很好。然而，随着实践 DevOps 的工程团队数量的增加，很明显我们需要一些总体性来帮助指导和支持这些团队。并非所有团队都分享课程，可靠的做法并不总是得到他们需要的关注。

<!-- English original
SRE helps bring in a level of monitoring of how reliability focused our teams were beyond their recent incident history. Through testing and analysis, both manually and through tools, SRE is able to help the teams understand their reliability risks and help prioritize them. The SRE teams are also able to commit time to building cross-cutting tooling and services that support all the engineering teams in ensuring the reliability of their products. Just as DevOps and PaaS \[Platform as a Service\] can coexist so I believe DevOps and Reliability as a Service (SRE) can coexist.<a id="ref-idm45637753289784"></a>
-->

SRE 有助于对我们的团队超出他们最近的事件历史的可靠性进行一定程度的监控。通过手动和工具的测试和分析，SRE 能够帮助团队了解他们的可靠性风险并帮助确定他们的优先级。SRE 团队还能够投入时间来构建交叉工具和服务，以支持所有工程团队确保产品的可靠性。正如 DevOps 和 PaaS \[ 平台即服务 \] 可以共存，因此我相信 DevOps 和可靠性即服务 (SRE) 可以共存。<a id="ref-idm45637753289784"></a>

<!-- English original
<strong><em>—Bennie Johnston, head of SRE, Just Eat</em></strong>
-->

<strong><em>——Bennie Johnston，SRE 负责人，只是吃</em></strong>

<!-- English original
◆ ◆ ◆
-->

◆ ◆ ◆

<!-- English original
The largest difference is that DevOps is an approach and SRE is a specific job role. Despite that it typically manifests as a guardian of the “Deployment System,” DevOps is rooted in the multidisciplinary examination of delivery flow and overall effectiveness of managing services. The SRE role is a manifestation of labor division for online services. Unlike traditional specialization which focuses on function, SRE’s labor division aligns around the product regardless of function.
-->

最大的区别是 DevOps 是一种方法，而 SRE 是一个特定的工作角色。尽管它通常表现为“部署系统”的守护者，但 DevOps 植根于对交付流程和管理服务的整体有效性的多学科检查。SRE 的作用是在线服务的劳动分工的体现。与专注于功能的传统专业化不同，SRE 劳工部门在产品周围对齐，无论功能如何。

<!-- English original
A key cause of confusion between the two is that both strive for multidisciplinary or cross-functional methods applied on their focuses; but it is the focus which is what differentiates them. DevOps is focused on the process, and SRE is focused on the product.<a id="ref-idm45637753317528"></a>
-->

两者之间混淆的一个关键原因是，两者都争取应用在其重点上的多学科或跨职能方法；但正是重点才是他们的区别。DevOps 专注于流程，SRE 专注于产品。<a id="ref-idm45637753317528"></a>

<!-- English original
<strong><em>—Chris McEniry, systems architect</em></strong>
-->

<strong><em>——Chris McEniry，系统架构师</em></strong>

<!-- English original
◆ ◆ ◆
-->

◆ ◆ ◆

<!-- English original
SRE and DevOps have a wide scope of overlap, but they are distinct ideas. As used in practice, companies recruit for DevOps when they want their maintenance developers to also look after the production and nonproduction infrastructure as they continue to make improvements to an existing software system. In contrast to this, companies tend to recruit for site reliability engineers when they want to retain a division of labor between infrastructure management and development. The SRE will have deeper and broader infrastructure skills encompassing more of load balancers, networking, databases, and container orchestration systems like Kubernetes; whereas the DevOps developer will usually have deeper expertise in the business domain and preferred programming language.
-->

SRE 和 DevOps 有广泛的重叠范围，但它们是不同的想法。在实践中，当公司希望其维护开发人员还负责对现有软件系统进行改进时，他们会为 DevOps 进行招聘。与此相反，当公司想要在基础设施管理和开发之间保留分工时，他们倾向于招募 SRE 工程师。SRE 将拥有更深入和更广泛的基础设施技能，包括更多负载均衡器、网络、数据库和 Kubernetes 等容器编排系统；而 DevOps 开发人员通常会在业务领域和首选编程语言方面拥有更深层次的专业知识。

<!-- English original
DevOps teams are more likely in environments with either common technology stacks or cloud hosted infrastructure. In these cases, the cloud provider is taking care of the infrastructure so the developers can focus more on delivering business value. Increasingly, SREs are found in holdout companies that are biased toward self-hosting or environments that have complicated infrastructure requirements. These SREs provide the operational support that used to be the domain of systems administrators. The difference being that the SRE is expected to draw on programming skills to automate the environment buildouts and application deployments or write patches for infrastructure tools in ways that the traditional system administrator could not.<a id="ref-idm45637753316888"></a>
-->

DevOps 团队更有可能在具有通用技术堆栈或云托管基础设施的环境中。在这些情况下，云提供商正在照顾基础设施，以便开发人员可以更专注于提供业务价值。越来越多地发现 SRE 存在于偏向于自我托管或具有复杂基础设施要求的环境中的顽固公司。这些 SRE 提供了曾经是系统管理员领域的运营支持。不同之处在于，SRE 有望利用编程技能来自动化环境构建和应用程序部署，或者以传统系统管理员无法做到的方式为基础设施工具编写补丁。<a id="ref-idm45637753316888"></a>

<!-- English original
<strong><em>—John Siegrist, release engineer, Deswik Mining</em></strong>
-->

<strong><em>——John Siegrist，Deswik Mining 发布工程师</em></strong>

<!-- English original
◆ ◆ ◆
-->

◆ ◆ ◆

<!-- English original
While DevOps and SRE roles overlap a lot technical execution–wise, the distinction likely comes from the size and scale of the organization. Since software and its ecosystem do not follow [economies of scale](https://www.allankellyassociates.co.uk/archives/date/2015/10), it becomes imperative for teams to specialize and focus, as an organization’s software and infrastructure grows with scale; that is where the probable transition from DevOps to SRE comes into play. For smaller businesses and organizations, DevOps culture reduces the impedance between development and operations resulting in rapid iterations and change. As an organization grows and scales it becomes imperative to standardize how software is developed and deployed to reduce the cognitive load and effort when it comes to understating and getting things done.
-->

虽然 DevOps 和 SRE 角色在技术执行方面有很多重叠，但区别可能来自组织的规模和规模。由于软件及其生态系统不遵循 [规模经济](https://www.allankellyassociates.co.uk/archives/date/2015/10)，因此随着组织的软件和基础设施随着规模的增长而不断发展，团队必须专业化和专注；这就是从 DevOps 到 SRE 的可能转变发挥作用的地方。对于小型企业和组织，DevOps 文化减少了开发和运营之间的阻抗，从而导致快速迭代和变化。随着组织的发展和扩展，对软件的开发和部署方式进行标准化变得势在必行，以减少低估和完成工作时的认知负担和努力。

<!-- English original
Both DevOps and SRE roles can make contributions here, DevOps can focus more on developer productivity (e.g., tooling like build systems, trainings, better testing, etc.), while SREs focus on maintaining uptime, upkeep of production systems, and specialized tooling (e.g., distributed tracing infrastructure), both the roles become a full-time job with scale. The common aim is again to deliver change from code commit to production deployment, which is as frictionless as possible, highly visible, and predictable. Yes, DevOps and SRE roles can coexist, but the line is blurred and not easy to draw. It would largely depend on the organization, its business, and size.<a id="ref-idm45637753279864"></a>
-->

DevOps 和 SRE 角色都可以在这里做出贡献，DevOps 可以更多地关注开发人员的生产力（例如，构建系统、培训、更好的测试等工具），而 SRE 专注于维护正常运行时间、生产系统维护和专业工具 （例如，分布式追踪基础设施），这两个角色都成为一项规模化的全职工作。共同的目标是再次实现从代码提交到生产部署的变更，这是尽可能无摩擦、高度可见和可预测的。是的，DevOps 和 SRE 角色可以共存，但界限是模糊的，不容易绘制。这在很大程度上取决于组织、业务和规模。<a id="ref-idm45637753279864"></a>

<!-- English original
<strong><em>—Pranay Kanwar, staff site reliability engineer, LinkedIn</em></strong>
-->

<strong><em>——Pranay Kanwar，员工 SRE 工程师，LinkedIn</em></strong>

<!-- English original
◆ ◆ ◆
-->

◆ ◆ ◆

<!-- English original
Having a lot of experience with both DevOps and operations, and now running a number of SRE teams, this topic has always been something I found a bit fascinating. I believe that the two concepts have a lot of overlap, despite the fact that they remain rather distinct. On the one hand, we have DevOps, an international software development movement that emphasizes looking at the delivery of software from a systems-thinking perspective. On the other, we have SRE, which takes an approach of managing operations from a software engineering perspective. There are many parts of SRE that fit very easily into the DevOps CAMS model, especially as it relates to things like culture with error budgets and measurement with the four golden signals.
-->

在 DevOps 和运营方面有很多经验，现在运行许多 SRE 团队，这个话题一直让我觉得有点吸引人。我相信这两个概念有很多重叠，尽管它们仍然相当不同。一方面，我们有 DevOps，这是一个国际软件开发运动，强调从系统思维的角度看待软件的交付。另一方面，我们有 SRE，它采用从软件工程角度管理运营的方法。SRE 的许多部分非常容易融入 DevOps Cams 模型，特别是因为它与具有错误预算的文化和具有四种黄金信号的测量值等有关。

<!-- English original
I think for me, one of the most interesting things is that SRE brings back, from traditional operations work, a bit of the “[wall of confusion](http://dev2ops.org/2010/02/what-is-devops/)” that we always talk about eliminating as much as possible in DevOps. This in no way means in SRE software is “tossed over the wall” like we like to bemoan from traditional software development. However, unlike developers carrying pagers in the DevOps model, there is a clear line of responsibility in the SRE model where they are responsible for meeting the SLOs of the production systems, even if that means working on those problems with development. This is probably necessitated by scale. In some respects, SRE is a hybrid of the legacy model and the new DevOps model, bringing elements of the “Operations is a clearly distinct group” from legacy, and many components of the CAMS model from DevOps. Instead of having a wall of confusion, there is a wall of conversation or collaboration (it’s a low wall!). It’s no wonder we struggle to differentiate the two.<a id="ref-idm45637753267432"></a>
-->

我认为对我来说，最有趣的事情之一是 SRE 从传统的运营工作中带回了一些“[混乱之墙](http://dev2ops.org/2010/02/what-is-devops/)”，我们经常谈论在 DevOps 中尽可能多地消除。这绝不是 SRE 软件中的“翻墙”，就像我们喜欢从传统软件开发中哀叹一样。然而，与在 DevOps 模型中携带寻呼机的开发人员不同，在 SRE 模型中有明确的责任线，他们负责满足生产系统的 SLO，即使这意味着要解决这些开发问题。这可能是按规模所必需的。在某些方面，SRE 是传统模型和新 DevOps 模型的混合体，它带来了“操作是一个明显不同的群体”的元素，以及来自 DevOps 的 Cams 模型的许多组件。与其有一堵混乱的墙，不如说是一堵对话或协作的墙（这是一堵低墙！）。难怪我们很难区分两者。<a id="ref-idm45637753267432"></a>

<!-- English original
<strong><em>—Dave Mangot, former head of site reliability engineering, SolarWinds Cloud</em></strong>
-->

<strong><em>——Dave Mangot，前 SRE SolarWinds 云负责人</em></strong>

<!-- English original
◆ ◆ ◆
-->

◆ ◆ ◆

<!-- English original
DevOps is really about Dev and Ops working together, with complementary and overlapping skills, but really focused on different areas. The main goal is supporting developers in their quest to rapidly develop high-quality code, features, and value to the end user. At the same time, to deploy it cleanly and quickly onto high-quality, highly maintainable, and reliable infrastructure, then support and operate it to bring reliability, scalability, performance, security, and cost savings.
-->

DevOps 实际上是关于 Dev 和 Ops 合作的，具有互补和重叠的技能，但真正专注于不同的领域。主要目标是支持开发人员快速为最终用户开发高质量的代码、功能和价值。同时，将其干净快速地部署到高质量、高度可维护和可靠的基础设施中，然后支持和操作它，以实现可靠性、可扩展性、性能、安全性和成本节约。

<!-- English original
SRE on the other hand, is really about building and managing highly reliable systems and applications. Thus, it operates at a higher level in the conceptual stack, in that SRE focused on the architecture, configuration, tooling, monitoring, and management plus processes so the DevOps teams can really deliver on their goals. Developers and operations tend to be buried in the day-to-day, while SRE ensures the whole system and ecosystem can meet its goals.<a id="ref-idm45637753260744"></a>
-->

另一方面，SRE 实际上是关于构建和管理高度可靠的系统和应用程序。因此，它在概念堆栈中的更高层次运行，因为 SRE 专注于架构、配置、工具、监控和管理以及流程，以便 DevOps 团队能够真正实现他们的目标。开发人员和运营商往往被埋在日常生活中，而 SRE 确保整个系统和生态系统能够实现其目标。<a id="ref-idm45637753260744"></a>

<!-- English original
<strong><em>—Steve Mushero, CEO, OpsStack</em></strong>
-->

<strong><em>——Steve Mushero，OpsStack 首席执行官</em></strong>

<!-- English original
◆ ◆ ◆
-->

◆ ◆ ◆

<!-- English original
The relationship between DevOps and SRE is where an actual SRE role is defined and the methodologies from DevOps are actually implemented and practiced within that SRE team along with operations. Where DevOps/SRE become similar is asking an engineer (system/software) to apply software engineering principles to the operations of a software system that is providing a service to users or other systems. Where DevOps/SRE go in different directions is there is no manifesto with rules and regulations on how to implement DevOps. For SRE, while there is no defined prescription, organizations are making great strides to provide a playbook on how to define and implement SRE, so it doesn’t get watered down. For example, public cloud companies are providing customers free services to help implement SRE within their organization.
-->

DevOps 和 SRE 之间的关系是定义实际 SRE 角色的地方，并且 DevOps 的方法与运营一起在该 SRE 团队中实际实施和实践。DevOps/SRE 变得相似的地方是要求工程师（系统/软件）将软件工程原理应用于向用户或其他系统提供服务的软件系统的操作。DevOps/SRE 走向不同方向的地方是没有关于如何实施 DevOps 的规则和规定的宣言。对于 SRE，虽然没有明确的处方，但组织正在取得长足的进步，以提供有关如何定义和实施 SRE 的手册，因此它不会被淡化。例如，公共云公司正在为客户提供免费服务，以帮助在其组织内实施 SRE。

<!-- English original
When you implement SRE at your organization you’re automatically consuming the DevOps methodologies as part of that implementation, so, in a sense, you’re implementing within the organization. The idea to have both exist is to keep focus on the mission of leveraging software engineering principles when performing operational work of software systems and services the SRE team is supporting.<a id="ref-idm45637753256360"></a>
-->

当您在组织中实施 SRE 时，您会自动使用 DevOps 方法作为该实现的一部分，因此，从某种意义上说，您是在组织中实施。同时存在的想法是在执行 SRE 团队支持的软件系统和服务的操作工作时，专注于利用软件工程原理的使命。<a id="ref-idm45637753256360"></a>

<!-- English original
<strong><em>—Chad Todd</em></strong>
-->

<strong><em>——Chad Todd</em></strong>

<!-- English original
◆ ◆ ◆
-->

◆ ◆ ◆

<!-- English original
SRE is DevOps when you’re driven by SLOs. Both aim for the same goals but take different paths. The SLOs help steer effort and investment and there’s no similar instrument in DevOps.
-->

当您被 SLO 驱动时，SRE 是 DevOps。两者的目标是相同的目标，但采取不同的路径。SLO 有助于引导努力和投资，并且 DevOps 中没有类似的工具。

<!-- English original
DevOps is more common for startups, where the incentive to reach production as fast as possible clearly outweighs reliability or availability. SRE makes more sense on well-established businesses when the conflict between innovation and reliability start to emerge.<a id="ref-idm45637753264168"></a>
-->

DevOps 在初创公司中更为常见，因为它们的动力最快，可以明显超过可靠性或可用性。当创新和可靠性之间的冲突开始出现时，SRE 对成熟的企业更有意义。<a id="ref-idm45637753264168"></a>

<!-- English original
<strong><em>—Luis Mineiro, principal site reliability engineer, Zalando</em></strong>
-->

<strong><em>- Luis Mineiro，Zalando 首席工程师 SRE 工程师</em></strong>

<!-- English original
◆ ◆ ◆
-->

◆ ◆ ◆

<!-- English original
In my view, DevOps is a set of practices organizations can adopt to better enable the operation and delivery of products to their customers. <a id="ref-idm45637753252984"></a>The simplest summary of these practices is summed up in CAMS, which stands for Culture, Automation, Measurement and Sharing. SRE (site or service reliability engineering) is a role that is generally filled by individuals or teams. In my experience these folks are broadly focused on the stability and operation of products in an organization. By and large, most SRE professionals rely on the four pillars of CAMS to do their work and influence the organization to address operational needs.
-->

在我看来，DevOps 是组织可以采用的一组实践，以更好地实现产品向客户的运营和交付。<a id="ref-idm45637753252984"></a>这些实践的最简单总结是在 CAMS 中总结的，它代表文化、自动化、测量和共享。SRE（站点或服务可靠性工程）通常由个人或团队担任。根据我的经验，这些人广泛关注组织中产品的稳定性和运营。总的来说，大多数 SRE 专业人员依靠 CAM 的四大支柱来完成他们的工作并影响组织以满足运营需求。

<!-- English original
It’s worth noting that not all organizations “do” SRE the same way, especially as it relates to organizational structure. The two main forms I’m familiar with are “Horizontal” SRE integration and “Vertical” SRE integration. An organization with horizontally integrated SRE staff will generally have one or more independent teams made up of folks that do SRE work for the organization. Vertically integrated staff are generally integrated directly with engineering teams and remain dedicated to said team.<a id="ref-idm45637753277848"></a>
-->

值得注意的是，并非所有组织都以同样的方式“做”，尤其是与组织结构相关的情况。我熟悉的两种主要形式是“水平”SRE 集成和“垂直”SRE 集成。一个具有水平集成 SRE 员工的组织通常将拥有一个或多个独立团队，由为组织工作的人员组成。垂直整合的员工通常与工程团队直接集成，并保持专注于该团队。<a id="ref-idm45637753277848"></a>

<!-- English original
<strong><em>—Aaron Blew, director of service reliability engineering (SRE), iovation</em></strong>
-->

<strong><em>——Aaron Blew，服务可靠性工程（SRE），iOvation 总监</em></strong>

<!-- English original
◆ ◆ ◆
-->

◆ ◆ ◆

<!-- English original
DevOps 10 years ago to me was a way to express the need for a better, nonfunctional and nonpolitic agreement between who made software and changes to said software and who had the task of keeping the service up. DevOps now is a way to describe someone that has initiative and knowledge on the part of the stack that is fronting the service and feels comfortable changing that. Sadly, DevOps is a term used to indicate a skill set and a willingness to be one of the developers taking care of Ansible or Jenkins or tending to help fix package repositories and not someone to make what is called “silos” go away.
-->

DevOps 10 年前对我来说是一种表达方式，需要在开发人员和对所述软件的更改之间达成更好、非功能和非政治性的协议，以及谁负责保持服务的任务。DevOps Now 是一种描述具有主动性和知识的人，这些人在服务的前提下具有主动性和知识，并且对改变这一点感到自在。可悲的是，DevOps 是一个术语，用于表示一种技能，并愿意成为照顾 Ansible 或 Jenkins 或倾向于帮助修复软件包存储库而不是让所谓的“孤岛”消失的开发人员之一的意愿。

<!-- English original
SRE to me is a methodology and a set of roles with inverse energy as DevOps—SRE keep the lights on and have the ownership, budget, and final word on what goes to production and what needs care in all aspects I mentioned before. It is the evolution of the Ops teams we saw in the last decade, fit to companies that can handle that and better adapted to survive Conway’s law. In essence we all expect that developers know how their software works and their stack in \[depth\], but this is far from what someone tasked with running services does.<a id="ref-idm45637753236856"></a>
-->

对我来说，SRE 是一种方法论和一组具有逆能量作为 DevOps 的角色——它们保持灯光，并对我之前提到的各个方面的生产内容以及需要关心的内容有所有权、预算和最终决定权。这是我们在过去十年中看到的 OPS 团队的发展，适合能够处理这一点并更好地适应 Conway 定律的公司。从本质上讲，我们都希望开发人员知道他们的软件如何工作以及他们在 \[depth\] 中的堆栈，但这远非有人负责运行服务的工作。<a id="ref-idm45637753236856"></a>

<!-- English original
<strong><em>—Gleicon Moraes, director of engineering</em></strong>
-->

<strong><em>— Gleicon Moraes，工程总监</em></strong>

<!-- English original
◆ ◆ ◆
-->

◆ ◆ ◆

<!-- English original
As the SRE nomenclature continues to grow, it is interesting that some people see it as in conflict with the term DevOps. In most cases, this would seem to require a narrow view of at least one if not both of those terms, as they are really just different responses toward a common problem; the continually increasing pressure by companies to build and deploy software within ever faster iterations. In both cases the realization that the “old ways” are not going to work is paramount, and while the SRE model takes a more tactical, engineering-focused approach to solving the problem, DevOps approaches this more from the cultural side, but still with an idea of reducing friction and getting people to work across cultural barriers.
-->

随着 SRE 命名法的不断增长，有趣的是，有些人认为它与 DevOps 一词相冲突。在大多数情况下，这似乎需要对至少一个（如果不是两个）的狭隘观点，因为它们实际上只是对共同问题的不同反应；公司不断加大的压力，要求在更快的迭代中构建和部署软件。在这两种情况下，认识到“旧方法”不起作用是最重要的，虽然 SRE 模型采用了一种更加战术、以工程为重点的方法来解决问题，但 DevOps 更多地从文化方面解决了这个问题，但仍以减少摩擦和让人们跨文化工作的想法障碍。

<!-- English original
One interesting aspect \[of\] both of these ideas is that they suffer from their current adoption patterns. On the DevOps side, we have seen so much hyperbole around the term, and so many companies trying to twist DevOps to fit their own (often sales-based) definition, that it has diluted what “adopting DevOps” even means. Ironically, on the SRE side, that term is now so dominated by Google’s published information on the term that companies who don’t operate like Google (i.e., almost everyone) may not be able to be able to pick up the practice. Working in a company that started adopting an SRE-style approach to operations almost 10 years ago, it has become harder to hire for those positions as people’s expectations changed to looking for a specific set of practices rather than an agreed approach to operations to a more specific set of practices. My hope is that the conversation around these topics will continue to grow so that others can gain some of the benefits in ways that work for their organizations, whatever the form those organizations take.<a id="ref-idm45637753251416"></a>
-->

一个有趣的方面\[的\]这两个想法都是他们当前的采用模式受到影响。在 DevOps 方面，我们看到了很多关于这个词的夸张，许多公司试图扭曲 DevOps 以适应他们自己（通常是基于销售的）定义，以至于它淡化了“采用 DevOps”的含义。具有讽刺意味的是，在 SRE 方面，该术语现在由 Google 发布的有关不像 Google（即几乎每个人）运营的公司（几乎每个人）都无法掌握的术语的信息主导。大约 10 年前，在一家开始采用 SRE 式运营方式的公司工作，随着人们的期望转变为寻找特定的实践集而不是商定的运营方法，以更具体的实践集合，招聘这些职位变得更加困难。我希望围绕这些主题的对话将继续增长，以便其他人可以以对组织有用的方式获得一些好处，无论这些组织采取何种形式。<a id="ref-idm45637753251416"></a>

<!-- English original
<strong><em>—Robert Treat, CEO, OmniTI</em></strong>
-->

<strong><em>——Robert Treat，Omniti 首席执行官</em></strong>

<!-- English original
◆ ◆ ◆
-->

◆ ◆ ◆

<!-- English original
SRE is holistic at its core—everything on both Dev and Ops is connected and the approach is to identify, understand, and execute said connections by diving deep into the low- and high-level technical matters of Dev and Ops, and help the teams deploy the implementation with the provided help.
-->

SRE 是整体的核心——开发和运营上的一切都是连接的，方法是通过深入研究开发和运营的低级和高级技术问题来识别、理解和执行所述连接，并帮助团队在提供的帮助下部署实施。

<!-- English original
Unfortunately, SRE is often interpreted as an overseer position, like if it was an oracle where people go to ask questions, when it shouldn’t. At the end of the day, SRE could be whatever your organization needs it to be to ensure that you’re providing the best service possible and bringing teams together.<a id="ref-idm45637753234520"></a>
-->

不幸的是，SRE 通常被解释为一个监督职位，就像它是一个人们去提问的神谕，当它不应该的时候。归根结底，SRE 可以成为您的组织需要的任何内容，以确保您提供最好的服务并将团队聚集在一起。<a id="ref-idm45637753234520"></a>

<!-- English original
<strong><em>—Manuel Fernandez, SRE, VividCortex</em></strong>
-->

<strong><em>——Manuel Fernandez，SRE，VividCortex</em></strong>

<!-- English original
◆ ◆ ◆
-->

◆ ◆ ◆

<!-- English original
DevOps is a cultural term that embodies a spirit of enablement and accountability across operational and development teams. A typical team that adheres to the DevOps philosophy brings the operational mindset of service ownership to the development teams and provides the guidance and tools necessary for them to more effectively maintain a product through its full lifecycle. SRE is \[a\] class of operational user with a strong development background along with a deep understanding of operational principles and designs.
-->

DevOps 是一个文化术语，体现了运营和开发团队之间的支持和问责精神。一个遵循 DevOps 理念的典型团队将服务所有权的运营思维方式带给开发团队，并为他们提供必要的指导和工具，以便他们在产品的整个生命周期中更有效地维护产品。SRE 是 \[A\] 具有强大开发背景的运营用户类，以及对操作原则和设计的深入了解。

<!-- English original
SRE teams should closely embody the DevOps philosophy, using its basic tenets to provide the operational integrity and stability to their environment through contact with service owners and other operational teams.<a id="ref-idm45637753247400"></a>
-->

SRE 团队应密切体现 DevOps 理念，利用其基本原则，通过与服务所有者和其他运营团队的联系，为其环境提供运营完整性和稳定性。<a id="ref-idm45637753247400"></a>

<!-- English original
<strong><em>—Matt Jones, senior infrastructure security operations engineer</em></strong>
-->

<strong><em>—Matt Jones，高级基础设施安全运营工程师</em></strong>

<!-- English original
◆ ◆ ◆
-->

◆ ◆ ◆

<!-- English original
I’m working in a medium-sized startup where I actually hold both SRE and DevOps position. For me, being the SRE is about managing the production systems, making them reliable, handling the scale, automating, etc. While for the DevOps position I rather think it is about being the junction between our Devs and the production. Being that link includes helping Devs in many aspects: having available staging env, CI/CD pipelines, automated testing, etc. Overall I think the DevOps engineer should be everything possible to ease the Devs’ life so they can focus on coding.
-->

我在一家中型初创公司工作，实际上我同时担任 SRE 和 DevOps 职位。对我来说，SRE 是关于管理生产系统、使其可靠、处理规模、自动化等。而对于 DevOps 职位，我宁愿认为它是我们开发人员和生产之间的交汇点。由于该链接包括在许多方面帮助开发人员：具有可用的暂存 ENV、CI/CD 管道、自动化测试等。总的来说，我认为 DevOps 工程师应该尽一切可能让开发人员的生活变得轻松，以便他们可以专注于编码。

<!-- English original
While the two positions are different on the scope they are similar on the implementation. It would make sense that SREs build the staging and preproduction env, make it available to Devs, which would qualify as a DevOps mission (once again, ease the Devs’ life). The same goes for automation that can be implemented.<a id="ref-idm45637753246600"></a>
-->

虽然这两个职位在范围上不同，但它们在实现上是相似的。SRE 构建舞台和前期制作环境，使其可供开发人员使用，这将是有意义的，这将成为 DevOps 任务（再次简化开发人员的生活）。可以实现的自动化也是如此。<a id="ref-idm45637753246600"></a>

<!-- English original
<strong><em>—Julien Avenet, SRE, Kiwi.ki Gmbh</em></strong>
-->

<strong><em>——Julien Avenet，SRE，猕猴桃。</em></strong>

<!-- English original
◆ ◆ ◆
-->

◆ ◆ ◆

<!-- English original
A DevOps team member is someone who is familiar with installing and maintaining software on the systems for which they’re responsible. They know about an upcoming minor database upgrade, and what bug fixes and new features are part of that upgrade. They’re aware that the disk space situation isn’t that dire but will need addressing in the next three to six months, either by trimming the database, or at least partitioning some tables. The switch we’re currently using is adequate, but might be up for an upgrade, as well. Normally, things are fine, but in high-traffic situations, it has been struggling a little.
-->

DevOps 团队成员是熟悉在他们负责的系统上安装和维护软件的人。他们知道即将到来的小型数据库升级，以及哪些错误修复和新功能是升级的一部分。他们知道磁盘空间情况并没有那么可怕，但需要在接下来的三到六个月内通过修剪数据库或至少对一些表进行分区来解决。我们目前使用的交换机是足够的，但也可能需要升级。通常情况下，一切都很好，但在人流量大的情况下，它一直在苦苦挣扎。

<!-- English original
An SRE team member is thinking about how a new piece of software will need to integrate with other systems. Some situations will require additional table space in the database, and that requirement needs to be discussed with the DevOps folks. Two classes of servers will need to have low latency and redundant network connections, which shouldn’t be an issue, but will be another point to raise. And the code review should be interesting—we want to make sure that the algorithm is as smart as possible, but no smarter.<a id="ref-idm45637753217848"></a>
-->

SRE 团队成员正在考虑如何将新的软件与其他系统集成。有些情况需要数据库中的额外表空间，并且需要与 DevOps 人员讨论该要求。两类服务器需要具有低延迟和冗余网络连接，这应该不是问题，但将是另一个需要提出的点。代码审查应该很有趣——我们希望确保算法尽可能智能，但没有更智能。<a id="ref-idm45637753217848"></a>

<!-- English original
<strong><em>—Alex Beamish, software developer, independent</em></strong>
-->

<strong><em>——Alex Beamish，软件开发人员，独立</em></strong>

<!-- English original
◆ ◆ ◆
-->

◆ ◆ ◆

<!-- English original
I think of DevOps as an approach, and of SRE as a role. DevOps was a kick in the pants the infrastructure world needed. Its core message is simple: building and testing of infrastructure is something we can and should automate. It’s not prescriptive about how you structure your teams, though it definitely encourages structures that support collaboration between product and infrastructure engineers.
-->

我认为 DevOps 是一种方法，将 SRE 视为一种角色。DevOps 是基础设施世界所需的裤子。它的核心信息很简单：构建和测试基础设施是我们可以而且应该自动化的。它不是关于如何构建团队的规定性，尽管它绝对鼓励支持产品和基础设施工程师之间协作的结构。

<!-- English original
SRE is a role whose tenets align well with the goals of DevOps. Having dedicated SREs at an organization is a bit of a luxury. You have a group of people whose sole focus is making your service run better. Not every organization needs a whole team doing this! It’s perfectly fine to distribute the work around a more generalized engineering team, especially early in a company’s life.<a id="ref-idm45637753211976"></a>
-->

SRE 是一个角色，其宗旨与 DevOps 的目标非常吻合。在组织中拥有专门的 SRE 有点奢侈。您有一群人，他们的唯一重点是让您的服务更好地运行。不是每个组织都需要整个团队这样做！将工作分发给一个更通用的工程团队是完全没问题的，尤其是在公司生命的早期。<a id="ref-idm45637753211976"></a>

<!-- English original
<strong><em>—Chris Sinjakli, site reliability engineer, GoCardless</em></strong>
-->

<strong><em>——Chris Sinjakli，SRE 工程师，GoCardless</em></strong>

<!-- English original
◆ ◆ ◆
-->

◆ ◆ ◆

<!-- English original
It’s become repetitive for infrastructure-oriented Devs and SREs to repeat: “DevOps is a philosophy, not a job title.” At their cores, DevOps and SRE are both about putting developers in charge of operations—the difference is in ownership. A small dev team can practice fantastic DevOps—automated and frequent rollouts with CI/CD, comprehensive monitoring and alerting, and a shared on-call rotation, while the Devs themselves still own the services. SRE is a way to have a separate group of developers own the production environment when its reliability is critical to the organization.
-->

对于面向基础设施的开发人员和 SRE 来说，重复：“DevOps 是一种哲学，而不是一个职位。” DevOps 和 SRE 的核心都是让开发人员负责运营——不同之处在于所有权。小型开发团队可以通过 CI/CD 进行自动化和频繁的部署、全面的监控和告警以及共享的值班轮换来练习出色的 DevOps，而开发人员自己仍然拥有这些服务。SRE 是一种让单独的开发人员组拥有生产环境的方式，因为它的可靠性对组织至关重要。

<!-- English original
The difference is that SRE is structured, organized, and well defined, and DevOps is harder to pin down. In my opinion, organizations that want to practice DevOps are best suited to have a developer team read the SRE book and consider a few components to integrate across the entire team, not just for one or two “DevOps” people. Insofar as DevOps can be a superset of SRE, they can (and should) peacefully coexist in a healthy organization that recognizes a shared responsibility for reliability among all developers and SREs<a id="ref-idm45637753209416"></a>.<a id="ref-idm45637753227880"></a><a id="ref-idm45637753211176"></a>
-->

不同之处在于 SRE 是结构化、有组织和定义明确的，而 DevOps 更难确定。在我看来，想要练习 DevOps 的组织最适合让开发人员团队阅读 SRE 书并考虑在整个团队中集成的一些组件，而不仅仅是一两个“DevOps”人员。只要 DevOps 可以是 SRE 的超集，它们可以（并且应该）在一个健康的组织中和平共存，该组织承认所有开发人员和 SRE <a id="ref-idm45637753209416"></a> 的可靠性共同责任。<a id="ref-idm45637753227880"></a><a id="ref-idm45637753211176"></a>

<!-- English original
<strong><em>—Jason Gwartz, software developer</em></strong>
-->

<strong><em>——Jason Gwartz，软件开发人员</em></strong>

<!-- English original
## Notes
-->

## 注释

<!-- English original
<a id="ref-ch12fn1"></a><sup>[1](#ref-ch12fn1-marker)</sup> Space constraints prohibit me from including more, but I’m grateful for each and every response I received. Thank you!
-->

<a id="ref-ch12fn1"></a><sup>[1](#ref-ch12fn1-marker)</sup> 空间限制禁止我包括更多，但我很感激收到的每一个回复。谢谢!
