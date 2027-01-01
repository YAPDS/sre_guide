{
  "title": "第 31 章　复杂系统挽歌",
  "heading": "第 31 章　复杂系统挽歌",
  "weight": 40,
  "translationKey": "seeking-sre/31-elegy-for-complex-systems",
  "source": "https://learning.oreilly.com/library/view/seeking-sre/9781491978856/ch31.html",
  "previous": "30-against-on-call-a-polemic",
  "following": "32-intersections-between-operations-and-social-activism"
}

> **机器翻译**：本页为机器翻译初稿，部分内容已校订。

<!-- English original
# Chapter 31. Elegy for Complex Systems
-->

<!-- English original
<a id="ref-elegy_for_complex_systems"></a>
-->

<a id="ref-elegy_for_complex_systems"></a>

<!-- English original
<em>Mikey Dickerson, Layer Aleph (formerly United States Digital Service)</em>
-->

<em>Mikey Dickerson，Layer Aleph（前身为美国数字服务）</em>

<!-- English original
<a id="ref-ch31.html0"></a><a id="ref-ch31.html1"></a><strong>March 19, 2018: Farmhouse Motel, Paso Robles, California.</strong> Diverted here and lost a day on the way south, because of a rainstorm that was too much for a motorcycle. 18 hours left to make it 220 miles to the next appointment. This isn’t going to plan. Nothing ever goes to plan.
-->

<a id="ref-ch31.html0"></a><a id="ref-ch31.html1"></a><strong>2018 年 3 月 19 日：加利福尼亚州帕索罗伯斯的农舍汽车旅馆。</strong> 在这里转移了一天的时间，因为一场摩托车的暴雨太过分了。还剩 18 小时，到达下一次约会 220 英里。这不会计划。没有什么能按计划进行。

<!-- English original
Six years ago, I was a middle manager in SRE at Google. I was about three years into an enormous, and mostly unnecessary, project to reinvent MySQL on Google storage, and my last two promotion applications had not been read by anyone. I was, in the phrasing that our HR person liked to use, “loose in the saddle.” <a id="ref-idm45637748734952"></a><a id="ref-idm45637748728936"></a><a id="ref-idm45637748730488"></a>The high-energy collision that sent me completely out of orbit was that I was asked by President Obama to attempt a last-ditch rescue of healthcare.gov, the so-called “federally facilitated marketplace” that was threatening to sink the Affordable Care Act, and with it, the concept of universal healthcare for another generation.
-->

六年前，我是 Google SRE 的中层经理。我在一个巨大的、几乎不必要的项目中进入了大约三年的时间来在 Google 存储上重塑 MySQL，而我的最后两个促销应用程序还没有被任何人阅读过。在我们的人力资源人员喜欢使用的措辞中，我是“松动马鞍”。<a id="ref-idm45637748734952"></a><a id="ref-idm45637748728936"></a><a id="ref-idm45637748730488"></a>使我完全脱离轨道的高能碰撞是奥巴马总统要求我尝试最后一次拯救医疗保健.gov，即所谓的“联邦便利市场”，威胁要击沉负担得起的护理法案，以及它，为另一代人提供全民医疗保健的概念。

<!-- English original
The healthcare.gov rescue grew into a round-the-clock effort by a couple dozen SREs, mostly from the Bay Area. Most of them today agree they would not trade the experience for anything, and also that they would never wish a similar experience on anyone else. <a id="ref-idm45637748729304"></a>The rescue in turn grew into a new government entity, the US Digital Service. And we were set loose on the most stubborn IT issues in the US government, most of which started out as an attempt to replace one large and complex system with another.
-->

Healthcare.gov 救援发展成为几十个 SRE 的全天候努力，主要来自湾区。他们中的大多数人都同意他们不会用这种经验来换取任何东西，而且他们永远不会希望其他人也有类似的体验。<a id="ref-idm45637748729304"></a>救援又发展成为一个新的政府实体，即美国数字服务。我们对美国政府中最顽固的 IT 问题感到放松，其中大部分都是为了用另一个系统取代一个大型复杂的系统。

<!-- English original
There’s a linguistic clue to the first major challenge: Who talks about “IT” anymore? Well, an enormous, sprawling, “enterprise”-industrial complex does. The federal government alone spends more than &#36;80 billion a year on what it calls “IT.” The Nation of IT was founded approximately in the post-WWII era, the idea being to replace the paper and analog processes of every big bureaucracy with computerized versions. Forms became screens, filing cabinets became databases, memos became emails. Tremendous improvements in efficiency were realized and then gradually forgotten as the infrastructure became geriatric and developed its own, all-new problems.
-->

第一个重大挑战有一个语言线索：谁再谈论“它”？嗯，一个巨大的、蔓延的、“企业”的工业综合体确实如此。仅联邦政府每年就在所谓的“它”上花费超过&#36;80十亿。它的国家大约成立于二战后时代，其想法是用计算机化版本取代每个大型官僚机构的纸质和模拟过程。表格变成屏幕，文件柜变成数据库，备忘录变成电子邮件。随着基础设施变得老年人并发展出自己的全新问题，效率得到了巨大的提高，然后逐渐被遗忘。

<!-- English original
The Nation of IT’s jargon, job titles (“CIO,” “enterprise architect”), and technology (mainframes and PCs) calcified and did not adapt to the discovery of the internet, an event which has made a lot of people angry and is widely regarded as a bad move. Those of us at Google or Facebook in the 2010s belonged to what might as well be another nation. The Nation of Tech has new buzzwords and new technology fads. Culturally, it claims not to care about job titles, hierarchy, or fashion; none of these claims stands up to scrutiny, but they are important to an understanding of how Tech sees itself.
-->

它的国家的行话、职称（“CIO”、“企业建筑师”）和技术（大型机和 PC）不适应互联网的发现，这个事件让很多人感到愤怒，被广泛认为是一个糟糕的举动。2010 年代我们在 Google 或 Facebook 的人也属于另一个国家。科技国家有新的流行语和新技术时尚。在文化上，它声称不关心职位、等级制度或时尚；这些说法都经得起审查，但它们对于理解科技如何看待自己很重要。

<!-- English original
The Nation of Tech refers to anything from the Nation of IT as “legacy.” IT refers to anything from Tech as a “fad.” Lost somewhere in the middle is the fact that the core problem—the problem that hobbles the best efforts of both nations—is unchanged: we are much better at building complexity than at managing it.
-->

科技国家将其国家中的任何事物称为“遗产”。它将任何技术中的任何东西都称为“时尚”。在中间的某个地方迷失了一个事实，即核心问题——阻碍两国最大努力的问题——没有改变：我们在构建复杂性方面比管理它更擅长。

<!-- English original
Somewhere between Google, the IRS, Medicare, the Department of Defense, the FBI, electronic medical records, and a dozen others, I have become convinced that all sufficiently complex systems have a number of behaviors in common.
-->

在 Google、美国国税局、医疗保险、国防部、联邦调查局、电子病历和其他十几个人之间的某个地方，我已经确信所有足够复杂的系统都有许多共同的行为。

<!-- English original
<a id="ref-computer_and_human_systems_cannot_be_sepa"></a>
-->

<a id="ref-computer_and_human_systems_cannot_be_sepa"></a>

<!-- English original
## The Computer and Human Systems Cannot Be Separated
-->

## 计算机和人工系统无法分离

<!-- English original
<a id="ref-idm45637748727016"></a><a id="ref-idm45637748733016"></a><a id="ref-idm45637748722280"></a>It was 1967 when Mel Conway asserted that “all organizations which design systems are constrained to produce designs which are copies of the communication structures of the organizations.” It seems as if every organization since 1967 has considered “Conway’s Law” an affront and has attempted to disprove it.
-->

<a id="ref-idm45637748727016"></a><a id="ref-idm45637748733016"></a><a id="ref-idm45637748722280"></a>1967 年，Mel Conway 断言“所有设计系统的组织都被限制生产作为组织沟通结构副本的设计”。似乎自 1967 年以来的每个组织都将“Conway 定律”视为侮辱，并试图反驳它。

<!-- English original
They rarely succeed. And by “rarely,” I mean “never, only I don’t feel like arguing about it.” There are good reasons why software components end up arranged like human components. In either case, the large system cannot function unless the interfaces between components are carefully defined and change slowly. Whatever they may be called, they are contracts that let each side rely on an abstraction that tells them what to expect from the other side.
-->

他们很少成功。我所说的“很少”的意思是“从来没有，只有我不想为此争论。” 软件组件最终像人工组件一样排列是有充分理由的。在任何一种情况下，除非仔细定义组件之间的接口并缓慢变化，否则大型系统无法运行。无论它们被称为什么，它们都是让每一方都依赖于一个抽象来告诉他们对另一方有什么期望的契约。

<!-- English original
When a system falls into chronic dysfunction, the technical problems and people problems are inevitably congruent. Show me two software components that fail to interoperate, and I will show you two teams that do not interact. A week ago, I interviewed people at a large team whose project has a basic requirement of being able to execute transactions on a DB2 database on a mainframe. In two years, no one has been able to do this. With some difficulty, we located one of the contractors that maintains the database. He arrived about 10 minutes late and explained that it took him a while to find the conference room because he’d never been to this end of the building before.
-->

当一个系统陷入慢性功能障碍时，技术问题和人员问题不可避免地一致。向我展示两个无法互操作的软件组件，我将向您展示两个不交互的团队。一周前，我采访了一个大型团队的人，他们的项目有一个基本要求，即能够在大型机上的 DB2 数据库上执行事务。两年来，没有人能做到这一点。遇到一些困难，我们找到了维护数据库的承包商之一。他迟到了大约 10 分钟，并解释说他花了一段时间才找到会议室，因为他以前从未去过大楼的这端。

<!-- English original
If you are called on to diagnose a system that does not have a tidy issue with a “root cause,” but rather seems to be misfiring all over and not quite right anywhere, a great place to start is by drawing two diagrams, an org chart and a system flow diagram, to see how badly they have diverged. Remember that they are both mutable, and a solution can arise from changes in either one.
-->

如果你被要求诊断一个没有“根本原因”的系统，而是似乎到处失火，而且在任何地方都不完全正确，一个很好的起点是绘制两个图表，一个组织图和一个系统流程图，看看它们有多糟糕发散了。请记住，它们都是可变的，并且可以从任何一种的变化中产生一种解决方案。

<!-- English original
<a id="ref-decoherence_and_cascading_failure"></a>
-->

<a id="ref-decoherence_and_cascading_failure"></a>

<!-- English original
## Decoherence and Cascading Failure
-->

## 退相干和级联失败

<!-- English original
<a id="ref-idm45637748711672"></a><a id="ref-idm45637748715464"></a>Any system of any size can get a simple question wrong, such as rendering an incorrect decision on an insurance claim, or the wrong billing address for a customer. But only a large, distributed system can disagree with itself. This special failure mode in which the system is not able to render any answer at all is sometimes called <em>decoherence</em>.
-->

<a id="ref-idm45637748711672"></a><a id="ref-idm45637748715464"></a>任何规模的任何系统都可能导致错误的简单问题，例如对保险索赔做出不正确的决定，或者为客户提供错误的账单地址。但只有一个大型的分布式系统才能与自己不同意。这种系统根本无法给出任何答案的特殊故障模式有时称为<em>退相干</em>。

<!-- English original
As always, there are abundant examples in humans and software. Anyone who works on distributed storage is accustomed to the problem where multiple replicas, chunk servers, or tablet servers have become desynchronized. In such a situation, the answer to a query depends on which server you ask, which violates the abstraction the designers have tried to create. Typically, the solution is some sort of voting scheme in which one version of the data wins, and the minority opinion is quietly deep-sixed, never to be spoken of again. Theory papers usually assume that the majority opinion will be “correct.”
-->

与往常一样，人类和软件中有大量的例子。从事分布式存储的任何人都习惯于多个副本、块服务器或平板服务器变得不同步的问题。在这种情况下，查询的答案取决于您要求的服务器，这违反了设计人员试图创建的抽象。通常，解决方案是某种表决方案，其中一种版本的数据获胜，少数观点悄悄地被六种观点所困扰，永远不会再被提及。理论论文通常假设多数意见是“正确的”。

<!-- English original
Human examples are even easier to find. At the time of this writing, the US legal system is unable to answer the question “is marijuana legal.” The answer is both yes and no at the same time, and it depends on which court you ask. Thousands of veterans are both alive and dead according to the VA and its computers. Errors in the voter registration records are everywhere, and also almost nonexistent.
-->

人类的例子更容易找到。在撰写本文时，美国法律体系无法回答“大麻合法”的问题。答案是是和否同时，这取决于您要求的法院。根据 VA 及其计算机，成千上万的退伍军人既活着又死去。选民登记记录中的错误无处不在，而且几乎不存在。

<!-- English original
<a id="ref-idm45637748719624"></a><a id="ref-idm45637748718376"></a>Decoherence has a well-known relative called <em>cascading failure</em>. When a system is tightly coupled, a failure in one component tends to cause failures in others that are connected. These days, half the fun of the job derives from the fact that “connected” can have many surprising definitions. You probably know how your software components exchange data according to the architecture diagram. Do you know which ones run on the same machines? Or share a network switch? Or a power distribution unit? Or BIOS version? If you are responsible for a large system for long enough, you will.
-->

<a id="ref-idm45637748719624"></a><a id="ref-idm45637748718376"></a>退相干有一个众所周知的亲属，称为<em>级联失败</em>。当系统紧密耦合时，一个组件的故障往往会导致连接的其他组件发生故障。如今，工作的一半乐趣源于“连接”可以有许多令人惊讶的定义这一事实。您可能知道软件组件如何根据架构图交换数据。你知道哪些机器在同一台机器上运行吗？还是共享网络交换机？还是配电单元？还是 BIOS 版本？如果你对一个大系统负责足够长的时间，你会的。

<!-- English original
When debugging incorrect outcomes rendered by a complex system, always remember that it is not enough to look for a “root cause,” popping out of hiding now and then to flip bits—probably while cackling and twirling its mustache. You might be looking at nonintuitive results of the error-correction algorithms that protect the system against disagreements with itself. These algorithms are only sometimes designed on purpose.
-->

在调试复杂系统带来的错误结果时，请始终记住，寻找“根本原因”是不够的，不时从隐藏中弹出，然后翻转位——可能是在咯咯笑着和扭曲胡须时。您可能正在查看保护系统免受与自身分歧的纠错算法的非直观结果。这些算法有时只是故意设计的。

<!-- English original
<a id="ref-always_in_a_state_of_partial_failure"></a>
-->

<a id="ref-always_in_a_state_of_partial_failure"></a>

<!-- English original
## Always in a State of Partial Failure
-->

## 始终处于部分故障状态

<!-- English original
<a id="ref-idm45637748699688"></a><a id="ref-idm45637748698408"></a>Working backward through the wreckage of cascading failures in systems that you maintain, you will realize that various parts of the system had already failed before the catastrophe. Large systems exist in a state of partial failure at all times. This is an inescapable fact of the interaction between <a id="ref-idm45637748694680"></a><a id="ref-idm45637748707832"></a>Mean Time Between Failures (MTBF) and Mean Time to Repair (MTTR).
-->

<a id="ref-idm45637748699688"></a><a id="ref-idm45637748698408"></a>在您维护的系统中，通过级联故障的残骸向后工作，您将意识到系统的各个部分在灾难发生之前已经失败了。大型系统始终处于部分故障状态。这是 <a id="ref-idm45637748694680"></a><a id="ref-idm45637748707832"></a> 平均故障时间 (MTBF) 与平均修复时间 (MTTR) 之间相互作用的不可避免的事实。

<!-- English original
Operations groups often take on big projects to increase MTBF and decrease MTTR, usually at the level of hardware components, because this is the only level at which assumptions of rationality hold well enough for “mean time to anything” to be well defined.
-->

运营小组通常会采取大型项目来增加 MTBF 并减少 MTTR，通常是在硬件组件的层面上，因为这是唯一能很好地定义“平均时间”的假设。

<!-- English original
It’s certainly worthwhile for a team to optimize within one “accountability domain” like this. Even so, when you’re looking at the entire system, an increase in fault tolerance beyond “barely acceptable” tends to be immediately eaten up by another layer.
-->

对于一个团队来说，在一个“问责领域”中进行优化当然是值得的。即便如此，当您查看整个系统时，容错能力的增加往往会立即被另一层吞噬。

<!-- English original
Suppose that you have a distributed storage system that was deployed to tolerate three simultaneous disk failures in an array. Then the hardware team, full of gumption and wishing to be promoted, takes clever measures to “guarantee” that the array will never have more than one disk down. Check back in a year, and you will find that the application has been reoptimized and can now tolerate only one failure. Why not? A statistical retrospective showed that this would “always” be good enough.
-->

假设您有一个分布式存储系统，可以容忍阵列中的三个同时发生磁盘故障。然后硬件团队，充满进取心和希望被提升，采取了巧妙的措施来“保证”阵列永远不会有超过一块磁盘。一年后再回来查看，您会发现该应用程序已重新优化，现在只能容忍一次故障。为什么不呢？统计回顾表明，这“总是”足够好。

<!-- English original
The right hand giveth nines, and the left hand taketh them away.
-->

右手给九分，左手把它们带走。

<!-- English original
A large number of teams (and system components, which are the same thing) interacting will exhibit many examples of this give-and-take, and since human accountability is diffused, the laws of evolution take over. Just as in biology, evolution does not produce the optimum solution; it produces a solution just good enough to get by. The natural state of such a system is “one failure away from catastrophe.”
-->

大量的团队（和系统组件，它们是同一件事）交互将展示许多例子，并且由于人为责任，进化定律占据了主导地位。就像在生物学中一样，进化并没有产生最佳解决方案；它产生了一个足够好的解决方案。这种系统的自然状态是“远离灾难”。

<!-- English original
A great illustration of the cycle of how safety margins are created and consumed and how failures accumulate unnoticed in the progression toward “one failure away from catastrophe” is found in the after-accident investigations of both the <a id="ref-idm45637748691368"></a><a id="ref-idm45637748688888"></a><a id="ref-idm45637748702648"></a><em>Columbia</em> and <em>Challenger</em> space shuttle disasters. These were tightly managed works of complex engineering, in which every component was over-built to ensure incredible reliability. And the final safety record of the shuttle system was two catastrophic failures in 135 flights.
-->

安全边际是如何产生和消耗的循环的一个很好的例证，以及在“一场远离灾难的失败”的进展中如何在未被注意到的情况下积累失败，这是在两国的事故调查中 <a id="ref-idm45637748691368"></a><a id="ref-idm45637748688888"></a><a id="ref-idm45637748702648"></a><em>哥伦比亚</em>和<em>挑战者</em>航天飞机灾难。这些是复杂工程的严格管理的工作，其中每个组件都被过度建造，以确保令人难以置信的可靠性。航天飞机系统的最终安全记录是 135 次航班的两次灾难性故障。

<!-- English original
If you should be so lucky as to review the design of a new application before it is launched, watch out for plans that assume infrastructure components will perform to published Service-Level Agreements (SLAs). To do so is to consume all of the safety margin of the underlying layers. At the very least, try to design for the performance measured and documented in the historical record.
-->

如果您很幸运能够在新应用程序推出之前查看新应用程序的设计，请注意假设基础设施组件将对已发布的服务等级协议 (SLA) 执行的计划。这样做就是消耗底层的所有安全边际。至少，尝试设计历史记录中衡量和记录的性能。

<!-- English original
<a id="ref-novelty_priority_inversion"></a>
-->

<a id="ref-novelty_priority_inversion"></a>

<!-- English original
## Novelty Priority Inversion
-->

## 新奇优先反转

<!-- English original
<a id="ref-idm45637748682088"></a>I have mentioned engineer promotions twice now, and not (merely) to be facetious. Because the human system and the computer system are isomorphic, the human <a id="ref-idm45637748680840"></a><a id="ref-idm45637748685816"></a>incentive structure is the invisible hand that drives the change in the computer system over time. The desire of the hardware maintainers to optimize for MTTR is predictable because it will get them promoted. The desire of the storage operators to optimize the new safety margin away, and cut costs, is predictable because it will get them promoted.
-->

<a id="ref-idm45637748682088"></a>我现在已经提到过两次工程师晋升，而不是（仅仅）开玩笑。因为人类系统和计算机系统是同构的，所以人类<a id="ref-idm45637748680840"></a><a id="ref-idm45637748685816"></a>激励结构是驱动计算机系统变化的无形之手。硬件维护人员对 MTTR 进行优化的愿望是可以预见的，因为这将使它们得到提升。存储运营商希望优化新的安全利润并削减成本的愿望是可以预见的，因为这将使他们得到推广。

<!-- English original
As someone who was once responsible for staffing dozens of engineering projects that meant life or death to thousands of people, I have recruited on “mission” as much as anyone. Mission will carry you a good distance, and when you have little money to work with, a good one sure helps. Someday burnout will catch up with even the most pure-hearted, and quality-of-life concerns become dispositive.
-->

作为一个曾经负责为成千上万的人设计生死攸关的工程项目的人，我和任何人一样招募了“使命”。Mission 会带你一个很好的距离，当你没有钱工作时，一个好的肯定会有所帮助。有一天，即使是最纯粹的、生活质量的担忧，也会赶上倦怠。

<!-- English original
The values of the Nation of Tech being what they are, it is rare for a successful engineer to be rewarded with less work to do. That leaves us with “quality of life” defined as money. This is not a culture that is leading to great outcomes, but it is what the Nation of Tech has.
-->

技术国家的价值观就是它们的本来面目，成功的工程师很少能得到更少的工作来获得回报。这给我们留下了定义为金钱的“生活质量”。这不是一种导致伟大成果的文化，但它是科技国家所拥有的。

<!-- English original
Money, in turn, is governed by bureaucratic, heavyweight, bonus and promotion processes. So, these processes determine the long-term behavior of your company and every system you manage. What do they reward? Ignore what the company says it rewards; instead, look at the list of who was promoted. Behaviors associated with these people will be emulated. Behaviors associated with those left behind will not. This evolutionary pressure will overwhelm any stated intentions of the company leaders.
-->

反过来，金钱受官僚、重量级、奖金和晋升过程的支配。因此，这些流程决定了您公司和您管理的每个系统的长期行为。他们奖励什么？忽略公司所说的奖励；相反，看看谁被提拔的名单。与这些人相关的行为将被模仿。与留下的人相关的行为不会。这种进化压力将压倒公司领导人的任何陈述意图。

<!-- English original
This is the oracle to consult any time you wonder whether to start a new project, or help an adjacent team, or pay the cost of adopting the latest new thing. You can still choose to row against the tide. For a while. But it will always help to know which way all the other boats are going to drift.
-->

这是 Oracle 随时咨询您是否开始新项目、帮助相邻团队或支付采用最新新事物的费用的咨询。您仍然可以选择逆潮而行。一会儿。但它总是有助于知道所有其他船只会以何种方式漂移。

<!-- English original
<a id="ref-nobody_anticipates_the_overhead_of_coordi"></a>
-->

<a id="ref-nobody_anticipates_the_overhead_of_coordi"></a>

<!-- English original
## Nobody Anticipates the Overhead of Coordination
-->

## 没有人预料到协调的开销

<!-- English original
<a id="ref-idm45637748679352"></a><a id="ref-idm45637748670888"></a><a id="ref-idm45637748669672"></a>Heavyweight promotion processes bring to mind the last point, which is that nobody, ever, anticipates how expensive it is to communicate across a large system.
-->

<a id="ref-idm45637748679352"></a><a id="ref-idm45637748670888"></a><a id="ref-idm45637748669672"></a>重量级的推广流程让人想起最后一点，即没有人会预料到跨大型系统进行通信的成本是多么昂贵。

<!-- English original
<a id="ref-idm45637748677400"></a>Legend has it that the Pentagon was designed so that it is possible for a messenger to travel from any location in the building to any other location in about 8 minutes. No one is quite sure if this is true. But it was built under the existential crisis of World War II and meant for coordinating decisions as fast as possible across a large organization. The first thing that might strike you about the building is the corridors are as much as 40 feet wide along main routes. This gives a clue to how many people and objects the architects expected to be in transit at a given moment.
-->

<a id="ref-idm45637748677400"></a>传说五角大楼的设计使信使可以在大约 8 分钟内从建筑物中的任何位置前往任何其他位置。没有人能确定这是否属实。但它是在二战的生存危机下建造的，旨在尽可能快地协调一个大型组织的决策。关于这座建筑的第一件事是，走廊沿主要路线有多达 40 英尺宽。这为建筑师在特定时刻预计将在运输中的人和物体提供了线索。

<!-- English original
The Pentagon reminded me of Google designs for internal cluster networking, which were meant to offer wire-speed transfers between any two points in the cluster (a similar constraint). These ended up being phenomenally expensive to implement. It is likely that there were more watts and more CPUs routing packets than doing any other work in the cluster.
-->

五角大楼让我想起了 Google 的内部集群网络设计，旨在提供集群中任何两个点之间的线速传输（类似的约束）。这些最终的实施非常昂贵。与集群中的任何其他工作相比，可能有更多的瓦特和更多的 CPU 路由数据包。

<!-- English original
Tech companies introduce new tools or programming languages all the time. An engineer might need to spend a couple dozen hours in a quarter, or fewer, to learn shiny new things, yet plans will be made for training, classes, workshops, announcements, and support staff.
-->

科技公司一直在引入新的工具或编程语言。工程师可能需要在一个季度或更少的时间内花费几十个小时来学习闪亮的新事物，但将为培训、课程、研讨会、公告和支持人员制定计划。

<!-- English original
The same engineers will spend a couple dozen hours a week on meetings, video conferences, and phone calls. I have never seen a curriculum designed to teach the effective use of any of these tools, much less a training or workshop to help cope with the introduction of a new remote office, possibly in a different company, with a different culture.
-->

相同的工程师每周将花费数十个小时进行会议、视频会议和电话会议。我从未见过旨在教授有效使用任何这些工具的课程，更不用说帮助应对可能在不同公司中引入具有不同文化的新远程办公室的培训或研讨会。

<!-- English original
If you are responsible for the smooth operation of any large human or computer system, pay attention to these costs. They become the largest sink of your watts, or calories, much sooner than you think.
-->

如果您负责任何大型人力或计算机系统的顺利运行，请注意这些成本。它们比您想象的要快得多，成为您瓦数或卡路里的最大汇。

<!-- English original
<a id="ref-your_healthcaredotgov_is_out_there"></a>
-->

<a id="ref-your_healthcaredotgov_is_out_there"></a>

<!-- English original
## Your healthcare.gov Is Out There
-->

## 您的 Healthcare.gov 就在那里

<!-- English original
These few ideas will not be everything you need to know to maintain and repair large complex systems. They are ones that I think tend to be overlooked and under-appreciated. And they are by no means specific to the narrow concept of “large complex system” that SREs usually look at.
-->

这几个想法并不是你维护和修复大型复杂系统所需要知道的一切。我认为它们往往被忽视和被低估。它们绝不是 SRE 通常会关注的“大型复杂系统”的狭隘概念的特有。

<!-- English original
A few of us, former SREs from the Nation of Technology, found that to be true and left those settled posts in the hierarchy a few years ago. Now we spend our time at the uneasy frontier between IT and Technology, studying and occasionally solving problems for large and important human–machine systems.
-->

我们中的一些人，前来自技术国家的 SRE，发现这是真实的，几年前将那些定居的职位留在了等级制度中。现在，我们将时间花在 IT 和技术之间的不安的前沿，研究并偶尔解决大型和重要的人机系统的问题。

<!-- English original
This is how I came to leave Mountain View for a godforsaken beige office park in Virginia, then Maryland, then the White House Situation Room, and last week, Sacramento to look at the California child welfare system. Which is how I come to be in this motel, on the road between the Bay Area and Los Angeles. Where it is time to go to sleep, because I have to get up early enough to make it 220 miles tomorrow. Tomorrow there will be another important system that is a deeply entangled human–machine hybrid, one step away from catastrophe.
-->

这就是我离开山景城前往弗吉尼亚州的一个被遗弃的米色办公公园的方式，然后是马里兰州，然后是白宫情况室，上周，萨克拉门托，看看加州儿童福利系统。这就是我来到这家汽车旅馆的原因，在湾区和洛杉矶之间的路上。是时候去睡觉了，因为我必须早点起床才能跑 220 英里。明天将有另一个重要的系统，它是一种深度纠缠的人机混合体，距离灾难只有一步之遥。

<!-- English original
Maybe I’ll see you there.
-->

也许我会在那里见到你。

<!-- English original
<a id="ref-to_get_involved"></a>
-->

<a id="ref-to_get_involved"></a>

<!-- English original
### To Get Involved
-->

### 参与

<!-- English original
<a id="ref-idm45637748666712"></a>If these sorts of problems interest you, and you are looking to work on harder problems in much less comfort, consider getting in touch with any of the following: Layer Aleph LLC, Ad Hoc LLC, Nava PBC, or [Truss](http://truss.works). Each group is a little different, but they all contain fine people that often run into one another at the scene of a big-old tire fire.<a id="ref-idm45637748655624"></a><a id="ref-idm45637748656120"></a>
-->

<a id="ref-idm45637748666712"></a>如果您对这类问题感兴趣，并且您希望以更少的舒适度解决更难的问题，请考虑与以下任何一项联系：Layer Aleph LLC、Ad Hoc LLC、NAVA PBC 或 [truss](http://truss.works)。每组都有些不同，但它们都包含了经常在大轮胎火灾现场相互碰撞的优秀人才。<a id="ref-idm45637748655624"></a><a id="ref-idm45637748656120"></a>

<!-- English original
<a id="ref-further_reading-id00014"></a>
-->

<a id="ref-further_reading-id00014"></a>

<!-- English original
## Further Reading
-->

## 延伸阅读

<!-- English original
Let me be the first to say that I might not have written a single original idea in this chapter. If you would like to read more, and in the original English, please consider the following:
-->

让我成为第一个说我可能没有在本章中写过一个原创想法的人。如果您想阅读更多内容，并使用原文，请考虑以下事项：

<!-- English original
- <em>Inside Bureaucracy</em> by Anthony Downs, published by the RAND Corporation in 1967. It’s out of print, but you can usually find it on Amazon (where I have personally driven up the price by 300%; sorry). Do not confuse this with the 36-page paper published with the same title in 1964. The paper is also good, and you can download it from RAND for free, but it is a tiny fraction of the book. If you read only one book, read this one.
- <em>The Tyranny of Structurelessness</em> by Jo Freeman (aka Joreen), 1970. Printed, reprinted, edited, and copied in dozens of places in subsequent years, but currently canonically available at [<em>jofreeman.com</em>](http://www.jofreeman.com). If you read only one article, read this one.
- <em>The Mythical Man-Month</em> by Fred Brooks, 1975. Of course. Covers Conway’s Law and a lot more.
- The <em>Rogers Commission report</em> on the <em>Challenger</em> disaster, published in 1986. But mostly Appendix F, being the “personal observations” of Richard Feynman, who could not reach any agreement with the rest of the committee and threatened to remove his endorsement from the report if his chapter was not included. (In homage, and out of the same necessities, there are a handful of Obama-era internal policy papers that include an appendix singly authored by one Mikey Dickerson. I don’t think anyone ever realized what I was doing.)
- <em>How Complex Systems Fail</em> published by Richard Cook at the University of Chicago in 1998, available online. Also presented at O’Reilly Velocity 2012, which is on YouTube.
- <em>Engineering a Safer World</em> by Nancy Leveson, MIT Press, 2012. Professor Leveson has published dozens of papers on “systems safety,” across three decades, which you can find on her web page. She has taught workshops and consulted for dozens of companies and government agencies.
- And anything you can find on the history of nuclear accidents will be fascinating—two good surveys are <em>Command and Control</em> by Eric Schlosser, 2014, and <em>Atomic Accidents</em> by James Muhaffey, 2015.
-->

- <em>由兰德公司于 1967 年出版的 Anthony Downs 出版的《官僚作风》</em>。它已绝版，但您通常可以在亚马逊上找到它（我个人将价格推高了 300%；抱歉）。不要将其与 1964 年出版的同名出版的 36 页论文混淆。该论文也不错，您可以从 Rand 免费下载，但它只是这本书的一小部分。如果你只读一本书，请阅读这一本书。
- <em>Jo Freeman（又名 Joreen），1970 年的《无结构暴政》</em>。随后几年在数十个地方印刷、再版、编辑和复制，但目前在 [<em>jofreeman.com</em>](http://www.jofreeman.com)。如果您只阅读一篇文章，请阅读这篇文章。
- <em>Fred Brooks 的神话月</em>，1975 年。当然。涵盖 Conway 定律等等。
- <em>罗杰斯委员会报告</em> 关于 <em>挑战者</em> 灾难，发表于 1986 年。但主要是附录 F，是 Richard Feynman 的“个人意见”，他无法与其他人达成任何协议委员会的成员，并威胁说，如果他的分会不包括在内，他将从报告中删除他的认可。（出于致敬，出于同样的需要，有一些奥巴马时代的内部政策文件，其中包括一个由 Mikey Dickerson 单独撰写的附录。我认为没有人意识到我在做什么。）
- <em>1998 年，Richard Cook 在芝加哥大学出版的复杂系统如何失败</em>，可在线获取。也在 YouTube 上的 O'Reilly Velocity 2012 上发表。
- <em>工程一个更安全的世界</em> 作者：MIT 出版社，麻省理工学院出版社，2012 年。Leveson 教授在她的网页上发表了数十篇关于“系统安全”的论文。她曾为数十家公司和政府机构提供研讨会和咨询。
- 关于核事故历史的任何内容都会令人着迷——两个很好的调查是<em>命令和控制</em>，Eric Schlosser，2014，和 <em>Atomic Accidents</em> by James 穆哈菲，2015。

<!-- English original
<a id="ref-idm45637748641864"></a>
-->

<a id="ref-idm45637748641864"></a>

<!-- English original
## Contributor Bio
-->

## 贡献者经历

<!-- English original
Mikey Dickerson graduated with a math degree from Pomona College. After various odd jobs, he was hired by the obviously desperate Google Site Reliability Engineering department in 2006. He was eventually promoted into middle management. Having thus achieved every child’s dream, he was ready to move on to help the Obama administration repair <em>healthcare.gov</em> in 2013, then accepted a White House appointment to run the US Digital Service from August 2014 until the end of the administration.
-->

Mikey Dickerson 毕业于波莫纳学院，获得数学学位。经过各种零工后，他于 2006 年被明显绝望的 Google SRE 部门聘用。他最终被提升为中层管理人员。实现了每个孩子的梦想，他准备在 2013 年继续帮助奥巴马政府修复 <em>healthcare.gov</em>，然后接受白宫任命，从 2014 年 8 月到政府结束。
