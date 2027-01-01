{
  "title": "第 23 章　SRE 反模式",
  "heading": "第 23 章　SRE 反模式",
  "weight": 31,
  "translationKey": "seeking-sre/23-sre-antipatterns",
  "source": "https://learning.oreilly.com/library/view/seeking-sre/9781491978856/ch23.html",
  "previous": "22-sre-as-a-success-culture",
  "following": "24-immutable-infrastructure-and-sre"
}

> **机器翻译**：本页为机器翻译初稿，部分内容已校订。

<!-- English original
# Chapter 23. SRE Antipatterns
-->

<!-- English original
<a id="ref-sre_antipatterns"></a>
-->

<a id="ref-sre_antipatterns"></a>

<!-- English original
<em>Blake Bisset, Dropbox, Inc.</em>
-->

<em>Blake Bisset，Dropbox，Inc。</em>

<!-- English original
<a id="ref-ch23.html0"></a><a id="ref-ch23.html1"></a>Human brains are built and trained for threat avoidance. We might be terrible at weighing relative risk,<sup><a id="ref-ch23fn1-marker"></a>[1](#ref-ch23fn1)</sup> but we’re excellent at picking out the one thing in a pile of other things that looks like a failure mode that we’ve seen before.<sup><a id="ref-ch23fn2-marker"></a>[2](#ref-ch23fn2)</sup>
-->

<a id="ref-ch23.html0"></a><a id="ref-ch23.html1"></a>人脑是为了避免威胁而构建和训练的。我们可能在权衡相对风险方面很糟糕，<sup><a id="ref-ch23fn1-marker"></a>[1](#ref-ch23fn1)</sup> 但我们擅长在一堆看起来像我们以前见过的失败模式的东西中挑选出一件事。<sup><a id="ref-ch23fn2-marker"></a>[2](#ref-ch23fn2)</sup>

<!-- English original
Let’s face it. Failure is fun!<sup><a id="ref-ch23fn3-marker"></a>[3](#ref-ch23fn3)</sup> And failure [makes a good story](https://blog.bufferapp.com/science-of-storytelling-why-telling-a-story-is-the-most-powerful-way-to-activate-our-brains). So, it can often be both easier and more effective to catalog the things you shouldn’t do rather than just the things you should.
-->

让我们面对它。失败很有趣！<sup><a id="ref-ch23fn3-marker"></a>[3](#ref-ch23fn3)</sup> 失败 [创造了一个好故事](https://blog.bufferapp.com/science-of-storytelling-why-telling-a-story-is-the-most-powerful-way-to-activate-our-brains)。因此，对您不应该做的事情进行分类通常会更容易和更有效，而不仅仅是您应该做的事情。

<!-- English original
But “antipatterns” are not your average “this one time, at Foo camp” Tale of Fail. They’re the things we’ve seen go horribly wrong not once, not twice, but over and over again. Antipatterns are attractive fallacies. Strategies that succeed for a little less time than you will find you needed them to. Common sense that turns out to be more common than sensible.
-->

但“反模式”并不是普通的“一次，在 Foo Camp”的失败故事。它们是我们所看到的可怕的错误，不是一次，不是两次，而是一次又一次。反模式是有吸引力的谬误。成功的策略比你会发现你需要的时间少一点。常识被证明比明智更常见。

<!-- English original
Throughout the rest of this book, you’ll find examples of things that you should do. That’s not what I’m about here in this chapter. Think of this section as your “Defense Against the ‘D’oh!’ Arts” glossary. Or just sit back and enjoy imagining all the stuff I and a host of colleagues past and present had to screw up in order to get to the point where I could share this short list with you. SREs are not perfect. Some of these mistakes I’ve even made more than once myself. That’s why they’re antipatterns.
-->

在本书的其余部分中，您会找到应该做的事情的例子。这不是我在本章中的内容。将此部分视为您的“防御‘哦！’艺术”词汇表。或者只是坐下来享受想象我和许多同事过去和现在必须搞砸的东西，以便达到我可以与您分享这份短名单的地步。sre 并不完美。其中一些错误我自己甚至不止一次犯过。这就是为什么它们是反模式的。

<!-- English original
<a id="ref-antipattern_1_site_reliability_operations"></a>
-->

<a id="ref-antipattern_1_site_reliability_operations"></a>

<!-- English original
## Antipattern 1: Site Reliability Operations
-->

## 反模式 1：把可靠性工程做成日常运维

<!-- English original
> <em>A new mission cannot always be achieved with old tools and methods.</em>
>
> Site Reliability Operations: The practice of rebranding your operations as Site Reliability without fundamentally changing their approach to problems and the nature of the work they are expected and empowered to accomplish.
-->

> <em>新的使命不能总是用旧的工具和方法来实现。</em>
>
> 站点可靠性操作：将您的运营重新命名为站点可靠性的做法，而不是从根本上改变他们对问题的方法以及他们被期望和授权完成的工作的性质。

<!-- English original
Site Reliability Operations is not a thing. Site reliability is a software, network, and systems engineering discipline. <a id="ref-idm45637750763256"></a>You cannot take a bunch of technicians sitting in a Network Operations Center (NOC), give them a GitHub account and a public cloud budget, tell them to move some stuff to containers, and magically rebrand them as SREs.<sup><a id="ref-ch23fn4-marker"></a>[4](#ref-ch23fn4)</sup>
-->

站点可靠性操作不是一回事。站点可靠性是一门软件、网络和系统工程学科。<a id="ref-idm45637750763256"></a>你不能让一群技术人员坐在网络运营中心 (NOC) 中，给他们一个 GitHub 帐户和公共云预算，告诉他们将一些东西移动到容器中，并将它们神奇地重新命名为 SRE。<sup><a id="ref-ch23fn4-marker"></a>[4](#ref-ch23fn4)</sup>

<!-- English original
The NOC is an outgrowth of several outmoded ideas. The first is that there are specific people whose job is to keep the systems that have already been built running at all costs. SREs don’t do this. SREs build systems to require less human intervention and to fail less often, and they modify existing systems to remove emergent failure modes. They do not babysit, or feed the machine with blood, sweat, tears, dinosaur grease, or any other biological product.
-->

NOC 是几个过时想法的产物。首先是有特定的人的工作是不惜一切代价保持已经构建的系统。SRE 不这样做。SRE 构建系统需要更少的人工干预和更少的故障，并且它们修改现有系统以消除紧急故障模式。他们不照看孩子，也不会用血液、汗水、泪水、恐龙油脂或任何其他生物产品喂机器。

<!-- English original
SREs should spend more than half their time building better systems, rather than conducting or documenting operational tasks. In a word, they should be <em>engineering</em>. Good engineering requires flow. Flow dies in an interruptive environment. Give your teams the time and space they need to keep ahead of the technical problem set by doing engineering, and you will get increased efficiency in all things, even as you increase scale, velocity, and scope.
-->

SRE 应该花费一半以上的时间来构建更好的系统，而不是执行或记录操作任务。总之，它们应该是<em>工程</em>。良好的工程需要流程。Flow 在一个中断的环境中死亡。为您的团队提供他们需要的时间和空间，让他们在工程技术问题上保持领先，即使您增加了规模、速度和范围，您也将在所有方面获得更高的效率。

<!-- English original
We’ve seen a lot of people coming in to SRE conferences talking about the NOC they’ve built for their SREs. NOCs are cool. They’re inspirational. The best of them can make you feel like a hero with the fate of the world—or at least the business—riding on your shoulders. But hero culture is an antipattern in and of itself, and SREs don’t work in a NOC, even though NOCs originally evolved for very understandable reasons.
-->

我们已经看到很多人参加 SRE 会议，谈论他们为 SRE 建造的 NOC。NOC 很酷。他们很鼓舞人心。他们中最好的可以让你感觉自己像一个英雄，肩负着世界的命运——或者至少是事业——骑在你的肩上。但英雄文化本身就是一种反模式，SRE 在 NOC 中不起作用，尽管 NOC 最初是出于非常容易理解的原因而进化的。

<!-- English original
Sometimes, you can’t beat the communications bandwidth that comes from having everyone working on a problem in the same physical space, but the tools they’re using to do that work shouldn’t be tied to that room and neither should the jobs and/or people. NOC’s aren’t conducive to good engineering work.
-->

有时，您无法击败来自让每个人都在同一个物理空间中解决问题的通信带宽，但他们用来完成这项工作的工具不应该与该房间联系起来，工作和/或人员也不应该。NOC 不利于良好的工程工作。

<!-- English original
The NOC is the most open of open plan offices, with extra blinky and noisy distractions thrown in on top of the sea of coworkers to boot. And it is incomprehensible how our industry, which prides itself on being data driven, remains so willfully data-blind to the growing scientific evidence of how utterly unsuitable the open-plan office is for the work conducted by engineering teams.<sup><a id="ref-ch23fn5-marker"></a>[5](#ref-ch23fn5)</sup>
-->

NOC 是最开放的开放式办公室，在同事的海洋上有额外的眨眼和嘈杂的分心。令人难以理解的是，我们以数据驱动而自豪的行业仍然如此故意地对越来越多的科学证据表明开放式办公室完全不适合工程团队进行的工作的越来越多的科学证据。<sup><a id="ref-ch23fn5-marker"></a>[5](#ref-ch23fn5)</sup>

<!-- English original
Don’t spend your time and treasure building rooms that try to bring ops people closer to the machines and each other 24/7.
-->

不要花时间和宝藏室，这些房间试图让 Ops 人员 24/7 更接近机器和彼此。

<!-- English original
The key here is distributed sharing and collaboration from anywhere, so that just the engineers who should actually be on call at the moment can respond immediately without leaving the productive comforts of their home, office, or really well-designed cube.<sup><a id="ref-ch23fn6-marker"></a>[6](#ref-ch23fn6)</sup> If you want to share a link to a particular plot of a time series, you should be able to post it into a chat or an incident response tool where everyone interested in the incident can then look at the same plot with the same filters for traffic, start and end time, resolution, and so on.
-->

这里的关键是从任何地方进行分布式共享和协作，因此只有当下真正应该被呼叫的工程师可以立即做出反应，而不会离开他们家、办公室或设计精良的立方体的富有成效的舒适感。<sup><a id="ref-ch23fn6-marker"></a>[6](#ref-ch23fn6)</sup> 如果您想共享指向特定时间序列的特定图的链接，您应该能够将其发布到聊天或事件响应工具中，然后每个对事件感兴趣的人都可以查看具有相同过滤器的流量、开始和结束时间、分辨率等的情节。

<!-- English original
Ideally, this tooling should share live data, not just a static graph or a screenshot, so that folks can use it as a starting point to play with theories, and to dig in and find discrepancies or alternate explanations for whatever is being held up as odd or offered as a cause. Any ephemeral data from these live links should be preservable with a checkbox/flag-type operation so that it will be available later for your postmortem.
-->

理想情况下，此工具应该共享实时数据，而不仅仅是静态图表或屏幕截图，以便人们可以将其作为玩理论的起点，并深入研究并找到对被搁置的任何东西的差异或替代解释。来自这些实时链接的任何临时数据都应通过复选框/标志类型操作保存，以便稍后将其用于您的事后复盘。

<!-- English original
Having to have everybody who wants to discuss something have to put it up on a shared monitor where other folks can’t poke at it—like you do in an NOC or an old-school war room—isn’t as good. More brains and hands able to manipulate information directly while still preserving collaboration and sharing will get you to a remediation of your issues faster and more consistently. And freeing your engineers from the NOC will improve their ability to deliver on actual engineering work.
-->

必须让每个想要讨论某事的人都必须将其放在共享显示器上，而其他人无法戳它——就像你在 NOC 或老式战争室中所做的那样——没有那么好。更多的大脑和手能够直接操纵信息，同时仍然保持协作和共享将使您更快、更一致地解决问题。将您的工程师从 NOC 中解放出来将提高他们完成实际工程工作的能力。

<!-- English original
<a id="ref-antipattern_2_humans_staring_at_screens"></a>
-->

<a id="ref-antipattern_2_humans_staring_at_screens"></a>

<!-- English original
## Antipattern 2: Humans Staring at Screens
-->

## 反模式 2：人类盯着屏幕

<!-- English original
> <em>If you have to wait for a human to detect an error, you’ve already lost.</em>
>
> Humans Staring at Screens: Any practice for which the detection of a problem condition relies on a human noticing that a particular series of data is abnormal, or a combination of several datasets is problematic, or that a particular condition is relevant to a known error or outage rather than relying on thresholds, correlation engines, velocity metrics, structured logs parsers, and other tooling to detect those conditions and surface them for analysis by only the relevant humans.
-->

> <em>如果您必须等待人检测到错误，那么您已经迷路了。</em>
>
> 人类盯着屏幕：任何一种实践检测问题状况依赖于特定系列数据异常，或多个数据集的组合存在问题，或者特定条件与已知的错误或中断而不是依赖于阈值，相关性，相关性的任何做法引擎、速度度量、结构化日志解析器和其他工具，用于检测这些条件并将它们显示为仅供相关人员进行分析。

<!-- English original
Another old NOC paradigm is that having human beings looking at data—even partially aggregated or correlated data—is a good way to detect and respond to potential problems before they get too bad. It is not. It is an adequate way, but it is not good. Machines are much better at finding patterns in large datasets, and they should be used to do so whenever possible.
-->

另一个古老的 NOC 范式是，让人类查看数据——甚至部分聚合或相关数据——是在潜在问题变得太糟糕之前检测和响应潜在问题的好方法。它不是。这是一个适当的方法，但它并不好。机器更擅长在大型数据集中查找模式，并且应该尽可能使用它们。

<!-- English original
Even modeling large amounts of data in statistically valid and yet still humanly understandable ways is difficult, let alone consuming it in any quantity or over any prolonged period. Don’t spend your innovation and attention on getting a feel for constantly evolving complex systems. Machines don’t need lots of tricky user experience (UX) to consume structured data. Feed it to them and then focus on grooming only the bits that matter for human consumption.
-->

即使以统计上有效但仍然人类可理解的方式对大量数据进行建模也是困难的，更不用说以任何数量或任何长时间的时间消耗数据。不要把你的创新和注意力花在不断发展的复杂系统上。机器不需要大量棘手的用户体验 (UX) 来消耗结构化数据。把它喂给他们，然后只专注于梳理那些对人类消费很重要的部分。

<!-- English original
Instead of watching graphs and manually feeding an alert or ticket into a server to document and coordinate response when you detect a problem (people feeding worthwhile work to machines), build systems that can watch data for you and detect when something is going wrong. Preferably systems that can attempt some form of automated response to it, before alerting a human if the canned playbook response doesn’t resolve the condition (machines feeding people worthwhile work), both to prevent interruptions and to speed recovery, because humans can’t process incident detection and response fast enough without it as Service-Level Objectives (SLOs) begin to creep above four-9s.
-->

当您检测到问题时（人们将有价值的工作提供给机器），而不是观看图表并手动将告警或票证输入服务器以记录和协调响应，而是构建可以为您监视数据并检测何时出现问题的系统。最好是可以尝试某种形式的自动响应的系统，如果罐装的剧本响应没有解决问题（机器为有价值的人提供工作），以防止中断和加速恢复，则在提醒人类之前，因为没有它作为服务级别，人类无法快速处理事件检测和响应目标 (SLO) 开始爬到 4-9 以上。

<!-- English original
Build tools that make it easier for engineers who spend most of their time doing engineering work in good engineering conditions (not NOCs or open-plan offices) to be notified reliably and immediately when something needs human attention and to achieve rapid access to information, systems, and one another as necessary.
-->

构建工具，使大部分时间在良好的工程条件（而不是 NOC 或开放式办公室）中进行工程工作的工程师更容易在需要人力关注的情况下立即得到通知，并在必要时实现快速获取信息、系统和另一个方面的信息。

<!-- English original
<a id="ref-antipattern_3_mob_incident_response"></a>
-->

<a id="ref-antipattern_3_mob_incident_response"></a>

<!-- English original
## Antipattern 3: Mob Incident Response
-->

## 反模式 3：一拥而上的事件响应

<!-- English original
> <em>Keep your eyes on the ball, but your feet in your zone.</em>
>
> Mob Incident Response: All-hands-on-deck incident handling with little thought to coordination of effort, reserves, and OSHT<sup><a id="ref-ch23fn7-marker"></a>[7](#ref-ch23fn7)</sup> troubleshooting, sleep cycles, human cognitive limits, or the deleterious effect of interrupts on engineering work.
-->

> <em>把你的眼睛留在球上，但你的脚在你的区域。</em>
>
> 暴民事件响应：几乎没有考虑协调努力、储备和 OSHT<sup><a id="ref-ch23fn7-marker"></a>[7](#ref-ch23fn7)</sup> 的全手工事件处理，故障排查、睡眠周期、人类认知限制或中断对工程工作的有害影响。

<!-- English original
One of the other problems engendered by carrying over the NOC model to SRE teams, or even of using distributed systems that don’t carefully scope the alerts they generate, is that the natural human tendency is for everyone within the reach of an alert or a troubling graph to sort of pile on and begin poking at the problem. Or, at the very least, they are pulled out of their flow and have the condition taking up attention at the back of their brain until it is resolved.
-->

将 NOC 模型传递给 SRE 团队，甚至使用不仔细确定告警范围的分布式系统而产生的其他问题之一是，自然的人类趋势是让每个人都能接触到告警或令人不安的图表，以某种方式堆积并开始戳问题。或者，至少，它们被拉出它们的血流，并在大脑后部引起注意力，直到它得到解决。

<!-- English original
Not only is this disruptive to engineering work, but without extremely good policies and discipline surrounding incident response, you can actually increase the time to analyze and resolve an issue. This is especially true if multiple people begin making changes to test multiple hypotheses simultaneously, creating unplanned interactions that prevent anyone realizing they’d found the solution to the original problem or hiding/destroying evidence that would help in tracing the sources of the issue.
-->

这不仅会破坏工程工作，而且如果没有围绕事件响应的极好的政策和纪律，您实际上可以增加分析和解决问题的时间。如果多人开始进行更改以同时测试多个假设，则尤其如此，创建计划外的交互，阻止任何人意识到他们找到了原始问题的解决方案或隐藏/破坏了有助于追踪问题来源的证据。

<!-- English original
Even if you avoid such complications through good coordination, teams can end up in situations where a problem drags on without an imminent resolution, and because everyone piled on immediately, there’s no fresh set of eyes or second shift to come in and manage the situation as the first responders’ effectiveness begins to wear down.
-->

即使你通过良好的协调避免了这种复杂性，团队最终可能会遇到问题拖延而无法解决的情况，并且因为每个人都立即堆积起来，随着第一响应者的有效性开始下降，没有新的眼睛或第二个班次来管理情况。

<!-- English original
The Incident Command System (ICS)<sup><a id="ref-idm45637750716920-marker"></a>[8](#ref-idm45637750716920)</sup> provides a good procedural framework for handling such situations and learning and implementing something similar<sup><a id="ref-idm45637750729880-marker"></a>[9](#ref-idm45637750729880)</sup> can help no matter what your tech stack or working environment looks like.
-->

事件命令系统 (ICS)<sup><a id="ref-idm45637750716920-marker"></a>[8](#ref-idm45637750716920)</sup> 为处理此类情况提供了一个很好的程序框架，学习和实施类似的东西<sup><a id="ref-idm45637750729880-marker"></a>[9](#ref-idm45637750729880)</sup> 无论您的技术堆栈或工作环境是什么样子都可以提供帮助。

<!-- English original
That said, we all know that relying on humans to follow procedure consistently in abnormal situations is not the best choice for avoiding problems. Why place the burden on the people you work with to do the right thing every time?
-->

也就是说，我们都知道在异常情况下依靠人类始终如一地遵循程序并不是避免问题的最佳选择。为什么每次都把负担放在和你一起工作的人身上做正确的事？

<!-- English original
Build your detection and alerting and incident management systems to allow the necessary people to engage fully with managing the problem while protecting and preserving the attention and energies of the others until they are needed. Sooner or later, you will be glad for the foresight.
-->

建立您的检测和告警和事件管理系统，使必要的人员能够充分参与管理问题，同时保护和保护其他人的注意力和精力，直到需要。迟早，你会为远见而高兴。

<!-- English original
<a id="ref-antipattern_4_root_cause_equals_human_err"></a>
-->

<a id="ref-antipattern_4_root_cause_equals_human_err"></a>

<!-- English original
## Antipattern 4: Root Cause = Human Error
-->

## 反模式 4：根本原因 = 人为错误

<!-- English original
> <a id="ref-ch23.html3"></a><em>If a well-intentioned human can “break” it, [it was already broken](https://codeascraft.com/2012/05/22/blameless-postmortems/).</em>
>
> Root Cause = Human Error: Blaming failures upon the well-intentioned actions of a human who came to an erroneous conclusion as to the probable outcome of a given action based upon the best understanding of the system available at that time or, more generally, reducing the explanation for any unwanted outcome to a single cause.
-->

> <a id="ref-ch23.html3"></a><em>如果一个善意的人可以“打破”它，[它已经被打破了](https://codeascraft.com/2012/05/22/blameless-postmortems/)。</em>
>
> 根本原因 = 人为错误：将失败归咎于一个人的善意行为，即基于对当时可用系统的最佳理解或更一般地，将对任何不想要的结果的解释减少到单一原因。

<!-- English original
When systems break, it is good and right to look for factors contributing to the failure so that we can seek to reduce the likelihood that the system will fail in that same manner again. The desire to prevent such recurrent failures is a very powerful incentive to identify causes that can be understood and remedied. When, in the course of such an investigation, we arrive at a human making a choice that brings about an unintended and harmful consequence, it is very tempting to stop there, for several reasons.
-->

当系统破裂时，寻找导致失败的因素是好的和正确的，以便我们可以寻求降低系统以同样方式再次失败的可能性。防止这种反复失败的愿望是确定可以理解和补救的原因的非常有力的动力。当在这样的调查过程中，我们得出一个人做出一个会带来意想不到和有害后果的选择时，停在那里是很诱人的，原因有几个。

<!-- English original
It allows us to feel we can shift from an investigative mode to “fixing the problem,” which gives us closure and the thought we might be protected from a future problem.
-->

它让我们感觉我们可以从调查模式转变为“解决问题”，这让我们可以结束和认为我们可能免受未来问题的影响。

<!-- English original
It is also objectively harder to map all of the possible chains of contributing factors inherent in a person as opposed to a machine. Figuring out the context in which that person was operating—their knowledge, the exact actions they took, and the myriad possible inputs and factors they bring with them, not only from the work environment, but even from their life outside the immediately relevant interaction—is toilsome and imprecise at best and can produce outright misleading and erroneous data and conclusions at worst.<sup><a id="ref-ch23fn8-marker"></a>[10](#ref-ch23fn8)</sup>
-->

在客观上绘制一个人与机器相对的所有可能的促成因素的链条也更困难。弄清楚那个人的工作环境——他们的知识，他们采取的确切行动，以及他们带来的无数可能的输入和因素，不仅来自工作环境，甚至来自他们在直接相关的互动之外的生活——充其量是辛劳的和不精确的，并且可以直接产生最坏的情况是误导和错误的数据和结论。<sup><a id="ref-ch23fn8-marker"></a>[10](#ref-ch23fn8)</sup>

<!-- English original
We have collectively cut our teeth on decades of dualistic explanations seeking to determine whether the “cause” of an incident was a hardware failure or a human screw-up. But even “purely” mechanical failures could probably be traced back to a human error of commission or omission by an omniscient investigator. The bearing that seized wasn’t lubricated properly, or cooled too quickly during manufacturing, or was dropped, or inserted with too much force, or should have been replaced more frequently, or, or, or.
-->

我们集体对数十年的二元解释进行了集体化，以确定事件的“原因”是硬件故障还是人为搞砸。但即使是“纯粹”的机械故障也可能可以追溯到无所不知的调查人员的人为错误或遗漏的人为错误。被抓住的轴承没有正确润滑，或者在制造过程中冷却得太快，或者被过大的力，或者应该更频繁地更换，或者，或，或，或。

<!-- English original
And the same is true conversely for “human” causes. If a human didn’t perform any of those actions appropriately, there was probably a mechanical test that could have caught it, or a greater tolerance that could have been built into the part or the system, or a more visual checklist indicator that could have made the failure to perform maintenance an immediately apparent and recoverable error rather than a catastrophic production failure.
-->

相反，对于“人类”的原因也是如此。如果一个人没有适当地执行任何这些操作，可能会有一个机械测试可以捕捉到它，或者可能内置在零件或系统中的更大的容差，或者一个更可视化的检查列表指示器，可能使未能立即执行维护成为一个明显和可恢复的错误，而不是一个灾难性的生产失败。

<!-- English original
There are two seductive but unhelpful tendencies at play here. The first is the misperception of human or hardware or software or any other particular class of error as a cause of failure rather than an effect of a flawed system that would inevitably generate failure again, given a chance.
-->

这里有两种诱人但无益的倾向。第一个是对人工或硬件或软件或任何其他特定错误类别的误解作为失败的原因，而不是有机会不可避免地再次产生故障的有缺陷的系统的影响。

<!-- English original
The second is the notion that post hoc incident analysis can or should actually be reduced to a “root cause” at all. Postmortem analysis should have as a goal a thorough understanding of all aspects of a failure, not the search for a discrete smoking gun.
-->

第二个概念是事后事件分析可以或实际上应该被简化为“根本原因”。事后复盘分析应该以全面了解失败的各个方面为目标，而不是寻找离散的烟枪。

<!-- English original
All too often, the “root cause” is just the place where we decided we knew enough to stop analyzing and trying to learn more, whether because it was difficult to go further or because the step in question matches well with a previous condition we think we understand or for which we have a likely solution.
-->

很多时候，“根本原因”只是我们决定我们足够了解停止分析和尝试了解更多的地方，无论是因为很难走得更远，还是因为所讨论的步骤与我们认为我们理解的或我们有可能解决的先前条件非常吻合。

<!-- English original
Instead of a root cause, or even causes, I like to think of contributing factors, whereby any one of them might not be enough to cause the observed behavior, but they all contributed to a pattern of failure that ultimately became perceptible to users of the system. Analysis needs to allow for systems where a surprising and/or undesirable emergent behavior is the result of a web of many separate conditions, all of which are necessary but none of which is sufficient to bring about or initiate the problem rather than flowing from a linear causal chain of consequences back to the first toppled domino.
-->

我喜欢考虑促成因素，而不是根本原因，甚至原因，其中任何一个可能不足以导致观察到的行为，但它们都导致了一种最终对系统用户来说的失败模式。分析需要允许那些令人惊讶的和/或不希望的出现行为是许多不同条件的网络的结果的系统，所有这些都是必要的，但没有一个足以引起或引发问题，而不是从线性因果链的后果链中回流多米诺骨牌。

<!-- English original
The traditional postmortem template has spaces for both, but the most interesting things always turn up in the contributing factors. That’s where we find things that might not even have been the most critical flaw to directly influence the outcome currently under investigation but which might have much more profound and far reaching influence on a broader group of systems and teams and outcomes in the overall organization.
-->

传统的事后复盘模板有空间，但最有趣的事情总是出现在促成因素中。在那里，我们发现可能甚至不是直接影响正在调查的结果的最严重缺陷的东西，但可能对整个组织中更广泛的系统、团队和结果产生更深远和深远的影响。

<!-- English original
So, don’t hate on those horrible humans, and don’t race to root. Causal analysis is not Capture the Flag. Even if you think you already know what happened and where things “went wrong,” take your time and explore the system as a whole and all the events and conditions leading up to a problem you’re trying to analyze.<sup><a id="ref-ch23fn9-marker"></a>[11](#ref-ch23fn9)</sup>
-->

所以，不要讨厌那些可怕的人，也不要争先恐后地扎根。因果分析不是捕获旗帜。即使您认为您已经知道发生了什么以及哪里“出错”，也要花点时间探索整个系统以及导致您试图分析的问题的所有事件和条件。<sup><a id="ref-ch23fn9-marker"></a>[11](#ref-ch23fn9)</sup>

<!-- English original
<a id="ref-antipattern_5_passing_the_pager"></a>
-->

<a id="ref-antipattern_5_passing_the_pager"></a>

<!-- English original
## Antipattern 5: Passing the Pager
-->

## 反模式 5：把值班责任推给别人

<!-- English original
> <em>On-call can’t be off-loaded.</em>
>
> Passing the Pager: Assigning ultimate responsibility for responding to system failures to teams or individuals who did not create the system generating the failures.
-->

> <em>值班无法卸载。</em>
>
> 传递寻呼机：将响应系统故障的最终责任分配给未创建系统生成故障的团队或个人。

<!-- English original
Another hangover from the old operations world is that a lot of product developers hear about the way Google SREs take the pager for services and think that means incident response isn’t still the product team’s job—that they should get one of those SRE teams so they don’t have to be on call.
-->

旧运营界的另一个宿醉是，许多产品开发人员听到了 Google SRE 将寻呼机用于服务的方式，并认为这意味着事件响应不是产品团队的工作——他们应该获得这些 SRE 团队之一，这样他们就不必被打电话。

<!-- English original
This isn’t the first or last time I will say this, but reliability engineering is velocity engineering. One of the key characteristics of highly performant organizations is rapid feedback loops from the moment production code is created, through integration, testing, and deployment, right up to the performance of that production code in the real world.
-->

这不是我第一次或最后一次这么说，但可靠性工程是速度工程。高性能组织的关键特征之一是从创建生产代码的那一刻起，通过集成、测试和部署，直至该生产代码在现实世界中的性能，快速反馈循环。

<!-- English original
Divorcing the creation of software from the production consequences of that software by off-loading the pager entirely breaks that feedback cycle, prevents rapid learning and iteration on the part of the product team, and sets teams up for an antagonistic relationship as production teams attempt to gain some measure of control over the behavior of systems created by product developers who have no incentive so strong as the delivery of features.
-->

通过卸载寻呼机完全打破该反馈循环，阻止产品团队的快速学习和迭代，并为生产团队试图获得某种程度的控制权由产品开发人员创建的系统，这些系统没有像功能交付那样强大的激励。

<!-- English original
This is not the SRE paradigm. On-call is a shared responsibility. There are a lot of different patterns for how to share it (product devs rotating through SRE stints, product taking secondary on-call, both product and SRE in the same on-call rotation, etc.), but even where SREs completely own the primary pager response, the product development team needs to participate in the form of a product on-call that can be contacted by the SRE team to speed resolution of any problems that aren’t purely the result of deployment or infrastructure issues.
-->

这不是 SRE 范式。值班是一项共同的责任。有很多不同的模式来分享它（产品开发人员通过 SRE Stints 轮换，产品采用二级值班，产品和 SRE 处于相同的呼叫轮换等），但即使在 SRE 完全拥有主页响应的情况下，产品开发团队也需要参与 SRE 团队可以联系的产品值班形式，以加快解决任何不纯粹是部署或基础设施问题的结果的问题。

<!-- English original
In all cases, ultimate responsibility for handling production incidents remains at all times with the team developing a service. If the operations load becomes too heavy, the product team needs to take the overflow, fix the technical debt, or might even end up losing pager support entirely.
-->

在所有情况下，处理生产事件的最终责任始终由团队开发服务。如果操作负荷变得太重，产品团队需要承担溢出、修复技术债务，甚至可能最终完全失去寻呼机支持。

<!-- English original
Of course, if the load is just the result of a healthy service whose operational load is growing sublinearly beyond the capacity of the SRE team, growing the SRE team is an option as well. Some people are tempted to do this even when they know the system is overburdened with technical debt: “Let’s just add some folks for now, and then we’ll fix it down the line.”
-->

当然，如果负载只是健康服务的结果，其运营负荷正在超出 SRE 团队的能力范围内，那么发展 SRE 团队也是一种选择。有些人即使知道系统负担过重，也很想这样做：“让我们暂时添加一些人，然后我们将修复它。”

<!-- English original
But good SREs are even harder to hire than good product developers, so it’s not really possible to hire ahead of the operational load of an undesirably burdensome service without dragging a team down into an operational quagmire from which the organization you end up with will be unable to recover.
-->

但是，优秀的 SRE 比优秀的产品开发人员更难雇用，因此，如果不将团队拖入您最终所处的组织将无法恢复的运营泥潭，就不可能在不良繁重的服务的运营负担之前招聘。

<!-- English original
It is almost impossible to hire your way out of technical debt. You need to commit your organization to valuing and pursuing reliability and scalability with whatever resources you have, and that means not accepting bad scaling models, whether technical or human.
-->

几乎不可能摆脱技术债务。您需要使用您拥有的任何资源来评估和追求可靠性和可扩展性，这意味着不接受糟糕的缩放模型，无论是技术上的还是人性的。

<!-- English original
<a id="ref-antipattern_6_magic_smoke_jumpingexclamat"></a>
-->

<a id="ref-antipattern_6_magic_smoke_jumpingexclamat"></a>

<!-- English original
## Antipattern 6: Magic Smoke Jumping!
-->

## 反模式 6：魔法烟雾跳跃！

<!-- English original
> <em>Elite warrior/hero culture is a trap.</em>
>
> [Magic Smoke Jumping](https://en.wikipedia.org/wiki/Magic_smoke): valuing incident response heroics over prudent design and preventive planning. This includes situations where all three are being done, but it is the IR heroics that receive the only or the most effusive public praises and rewards.
-->

> <em>精英战士/英雄文化是一个陷阱。</em>
>
> [神奇的烟雾跳跃](https://en.wikipedia.org/wiki/Magic_smoke)：重视事件反应的英雄气概，而不是谨慎的设计和预防性规划。这包括所有三个都在完成的情况，但 IR 英雄主义者会得到唯一或最热烈的公众赞扬和奖励。

<!-- English original
Most of us have been guilty of this. SREs are not [Smokejumpers](https://www.fs.usda.gov/detail/r5/fire-aviation/?cid=FSEPRD494036). They are not Systems SEALs. Yes, it is a calling that requires a rare combination of skills and knowledge. Yes, we continually prepare and drill and train to handle outages when they do come.
-->

我们大多数人都为此感到内疚。SRE 不是 [SmokeJumpers](https://www.fs.usda.gov/detail/r5/fire-aviation/?cid=FSEPRD494036)。它们不是系统密封件。是的，这是一个需要罕见的技能和知识组合的召唤。是的，我们不断准备、钻孔和训练以处理服务中断。

<!-- English original
And yes, it feels good when people from all through the organization—especially senior people and business or product development folks not even in your department—recognize <em>you</em> as the responder who saved the day and thank you for everything you endured in order to prevent the End of the World. Plus, we get these neat patches and achievement badges and get to tell “war stories” about “fighting fires.”
-->

是的，当来自整个组织的人——尤其是高级人员和甚至不在您部门的产品开发人员——承认 <em>you</em> 是拯救了这一天的响应者并感谢您为防止末日结束所做的一切而感谢您所做的一切时，感觉很好世界。另外，我们获得了这些简洁的补丁和成就徽章，并可以讲述有关“灭火”的“战争故事”。

<!-- English original
But the hero culture concept that lauds and rewards responders for personal sacrifice in the face of system failures is destructive. Not only does the response itself suffer, but rewarding operational endurance rather than good engineering and prevention provides the wrong incentives and leads directly to ops churn and engineer burnout.
-->

但是，在系统故障面前称赞和奖励响应者个人牺牲的英雄文化概念是破坏性的。不仅响应本身受到影响，而且奖励运营耐力而不是良好的工程和预防会提供错误的激励，并直接导致 Ops 流失和工程师倦怠。

<!-- English original
Unrested engineers are unproductive engineers and, on the whole, more unhappy people than they would be without prolonged or frequent interruptions in their work and personal life.
-->

没有休息的工程师是低效的工程师，总的来说，比他们在工作和个人生活中没有长时间或频繁的中断而更不快乐的人。

<!-- English original
Being on call is a good way to learn how complex services fail and keep in touch with the as-built characteristics of your systems. But it should be once or twice a quarter, not once or twice a week, and it shouldn’t involve sprinting a marathon because the team is too small and there’s no one else on it or outside of it to whom you can hand off.
-->

值班是了解复杂服务如何失败并与系统的构建特性保持联系的好方法。但它应该是每季度一次或两次，而不是每周一次或两次，而且它不应该涉及冲刺马拉松，因为团队太小，没有其他人可以交给他们。

<!-- English original
The incident load per shift should be low enough so as not to overwhelm the time available for work, sleep, family, or any other critical component in a sustainable life—a couple a week at most on average, and when someone gets blasted with more than that in a shift, there should be no shame in rotating in other engineers to pick up the overflow or to pick up other duties while the on-call catches up on sleep...or life.
-->

每班的事件负荷应该足够低，以免压倒可持续生活中可用于工作、睡眠、家庭或任何其他关键组成部分的时间——平均每周几次，当有人在班次中遇到超过这个时间的时候，其他工程师应该没有羞耻感在值班赶上睡眠或生活时，捡起溢出或接听其他职责。

<!-- English original
Instead of praising someone who takes on an entire outage themselves, we should be questioning why we didn’t rotate in additional personnel as needed, and asking whether the system design is as simple, reliable, resilient, and autonomous as possible.
-->

与其称赞自己承担整个中断的人，我们应该质疑为什么我们没有根据需要轮换额外的人员，并询问系统设计是否尽可能简单、可靠、有弹性和自主。

<!-- English original
If you’re a leader in the site reliability function at your organization, you need to do everything you can to promote a culture throughout the company or institution, all the way to the highest levels, that models sustainable work and incident response, and praises engineering work that improves scale, resilience, robustness, and efficiency above responders who throw themselves into the breach left by the company as a whole not prioritizing such work.
-->

如果您是组织中网站可靠性功能的领导者，您需要尽一切努力在整个公司或机构中推广文化，一直到最高水平，模拟可持续的工作和事件响应，并赞扬提高规模、弹性、稳健性和效率的工程工作将自己投入到整个公司留下的违规行为中，不优先考虑此类工作。

<!-- English original
<a id="ref-antipattern_7_alert_reliability_engineeri"></a>
-->

<a id="ref-antipattern_7_alert_reliability_engineeri"></a>

<!-- English original
## Antipattern 7: Alert Reliability Engineering
-->

## 反模式 7：只盯着告警的可靠性工程

<!-- English original
> <em>Monitoring is about ensuring the steady flow of traffic, not a steady flow of alerts.</em>
>
> Alert Reliability Engineering: Creating a monitoring/logging infrastructure that results in a constant flow of notifications to the system operators. Often a result of adding a new alert or threshold for every individual system or every historically observed failure.
-->

> <em>监控是为了确保交通的稳定流动，而不是稳定的告警流动。</em>
>
> 告警可靠性工程：创建监控/记录基础设施，从而向系统运营商提供持续的通知。通常是为每个单独的系统或每个历史观察到的故障添加新的告警或阈值的结果。

<!-- English original
Alerts need to scale sublinearly with system size and activity just like everything else SRE does. You should not become uneasy because you haven’t heard any low-level, nonurgent, spammy system notices from your logs and monitoring in the last hour and it’s quiet; too quiet, and you need to begin looking for magic smoke signals and fire up those jump planes.
-->

告警需要像 SRE 所做的一切一样，使用系统大小和活动进行亚线性扩展。您不应该因为在最后一个小时内没有听到任何低级、非紧急、垃圾邮件系统的通知而感到不安，而且它很安静；太安静了，你需要开始寻找魔法烟雾信号并启动那些跳跃飞机。

<!-- English original
Stop paging yourself for anything other than UX alerts. Or, at the very most, those user-facing outages plus any imminent failures on whatever Single Points of Failure that you might not yet have engineered out of your organization. For critical failures that are not immediately customer detectable, velocity-bounded thresholds are your friends here. If you are losing systems at an unsustainable rate, or if you get down to three replicas out of five, or if your data store detects corruption that you need to head off before it ends up replicated into your clean copies, by all means page away. But don’t do it naively at every failure or sign of trouble.
-->

停止为 UX 告警以外的任何内容寻呼自己。或者，在大多数情况下，那些面向用户的中断以及您可能尚未从组织中设计出来的任何单点故障的任何迫在眉睫的故障。对于无法立即检测到客户的严重故障，速度受限的阈值是您的朋友。如果您以不可持续的速度丢失系统，或者您在五分之二的副本中获得了三个副本，或者您的数据存储检测到您需要在最终将其复制到您的干净副本中之前离开的损坏，请务必将页面移开。但不要在每一次失败或有麻烦的迹象时天真地做这件事。

<!-- English original
There’s no shame in accommodating a system with a mixed maturity model where necessary. You start with the hand you’re given, and work to change out the jokers as you’re able. But you’ll never get to a big payday if you don’t accept that it’s more important to focus effort on improving your systems than it is to burden people trying to achieve a state of flow and do effective engineering work with a stream of constant alerts and attention interrupts.
-->

在必要时容纳具有混合成熟度模型的系统并不可耻。你从你被给予的手开始，并尽可能地改变小丑。但是，如果您不接受将精力集中在改进系统上而不是让试图达到流量状态并通过持续不断的告警和注意力中断进行有效的工程工作更重要的人的负担更重要，那么您将永远无法获得高薪日。

<!-- English original
Outside of that, however, host alerts are worse than no alerts. Focus on alerting for system- or at least site-wide metrics. Otherwise, you will either end up with alert fatigue and miss critical issues, or the vital project work that can get—and keep—you out of operational churn will be buried under an avalanche of interrupts, and you will never start the virtuous cycles of productivity/efficiency that are at the heart of SRE.
-->

然而，除此之外，主机告警比没有告警更糟糕。专注于告警系统或至少在整个站点范围内的指标。否则，您将最终陷入警觉疲劳和错过关键问题，或者使您无法正常工作的重要项目工作将被埋葬在一连串的中断中，并且您永远不会开始以生产力/效率为核心的良性循环斯雷。

<!-- English original
In a reasonable system, outages page. Lower-grade problems that can’t be resolved automatically go into your ticketing system. Anything else you feel you have to note goes into logs, if anywhere. No email spam. Email is for high-value, actionable data created by your colleagues,<sup><a id="ref-ch23fn10-marker"></a>[12](#ref-ch23fn10)</sup> like meeting invites and 401K renewal notices.<sup><a id="ref-ch23fn11-marker"></a>[13](#ref-ch23fn11)</sup>
-->

在合理的系统中，中断页面。无法自动解决的低级问题进入您的工单系统。如果任何地方，您觉得必须注意的任何其他内容都会进入日志。没有电子邮件垃圾邮件。电子邮件用于由您的同事创建的高价值、可操作的数据，<sup><a id="ref-ch23fn10-marker"></a>[12](#ref-ch23fn10)</sup> 类似会议邀请和 401k 续订通知。<sup><a id="ref-ch23fn11-marker"></a>[13](#ref-ch23fn11)</sup>

<!-- English original
Don’t accept the noise floor and either alert too much or stop alerting on it. You can fix this with aggregation and velocity trending.
-->

不要接受噪音地板，要么太警惕，要么停止告警。您可以通过聚合和速度趋势来解决此问题。

<!-- English original
<a id="ref-antipattern_8_hiring_a_dog_walker_to_tend"></a>
-->

<a id="ref-antipattern_8_hiring_a_dog_walker_to_tend"></a>

<!-- English original
## Antipattern 8: Hiring a Dog-Walker to Tend Your Pets
-->

## 反模式 8：聘请遛狗者来照顾您的宠物

<!-- English original
> <em>Configuration management should not be used as a crutch.</em>
>
> Hiring a Dog-Walker: Using advanced configuration-management tools like Puppet or Chef to scale mutable infrastructure and snowflake servers to large numbers of nodes, rather than to help migrate to an “immutable” infrastructure.
-->

> <em>配置管理不应用作拐杖。</em>
>
> 聘请狗行者：使用高级配置管理工具（如 Puppet 或 Chef）将可变基础架构和 Snowflake 服务器扩展到大量节点，而不是帮助迁移到“不可变”的基础设施。

<!-- English original
Configuration management is great. It is a prerequisite for doing real reliability engineering, but we’ve seen people presenting on how they’ve managed to scale it to support hundreds of configurations for thousands of hosts.
-->

配置管理很棒。这是进行真正可靠性工程的先决条件，但我们已经看到人们展示了如何将其扩展为支持数千个主机的数百种配置。

<!-- English original
This is a trap. You will never be able to scale your staff sublinearly to your footprint if you don’t instead use configuration management as a tool to consolidate and migrate to immutable infrastructure. And if you’re not scaling your staff sublinearly, you’re not doing SRE. Or not successfully, anyway. Sublinear scaling is the SRE watchword, for people, processes, systems—everything.<sup><a id="ref-ch23fn12-marker"></a>[14](#ref-ch23fn12)</sup>
-->

这是一个陷阱。如果您不使用配置管理作为整合和迁移到不可变基础设施的工具，您将永远无法将您的员工细分成您的足迹。如果你没有细分地扩展你的员工，你就不是在做 SRE。或者不成功，无论如何。亚线性缩放是 SRE 的口号，适用于人、流程、系统——一切。<sup><a id="ref-ch23fn12-marker"></a>[14](#ref-ch23fn12)</sup>

<!-- English original
Pets &lt; Cattle<sup><a id="ref-ch23fn13-marker"></a>[15](#ref-ch23fn13)</sup> &lt; Poultry.<sup><a id="ref-ch23fn14-marker"></a>[16](#ref-ch23fn14)</sup> Containers and microservices are the One True Path.<sup><a id="ref-ch23fn15-marker"></a>[17](#ref-ch23fn15)</sup> At least until they are potentially replaced by “serverless” functions.<sup><a id="ref-ch23fn16-marker"></a>[18](#ref-ch23fn16)</sup> In the meantime,<sup><a id="ref-ch23fn17-marker"></a>[19](#ref-ch23fn17)</sup> get your fleet standardized on as few platforms as possible, running idempotent pushes of hermetic build and config pairings. I could throw some more buzzwords at you here, but instead I’ll just tell you to read Jonah Horowitz’s chapter on immutable infrastructure, right here in this very book ([Chapter 24](24-immutable-infrastructure-and-sre.md#ref-immutable_infrastructure_and_sre)).
-->

宠物&lt; 牛<sup><a id="ref-ch23fn13-marker"></a>[15](#ref-ch23fn13)</sup> &lt; 家禽。<sup><a id="ref-ch23fn14-marker"></a>[16](#ref-ch23fn14)</sup> 容器和微服务是一种真正的途径。<sup><a id="ref-ch23fn15-marker"></a>[17](#ref-ch23fn15)</sup> 至少在它们可能被“无服务器”功能取代之前。<sup><a id="ref-ch23fn16-marker"></a>[18](#ref-ch23fn16)</sup> 与此同时，<sup><a id="ref-ch23fn17-marker"></a>[19](#ref-ch23fn17)</sup> 让您的车队在尽可能少的平台上进行标准化，运行密封构建和配置配对的幂等推送。我可以在这里向你扔更多的流行语，但我只是告诉你阅读 Jonah Horowitz 关于不可变基础设施的章节，就在这本书中（[第 24](24-immutable-infrastructure-and-sre.md#ref-immutable_infrastructure_and_sre) 章）。

<!-- English original
<a id="ref-antipattern_9_speed_bump_engineering"></a>
-->

<a id="ref-antipattern_9_speed_bump_engineering"></a>

<!-- English original
## Antipattern 9: Speed-Bump Engineering
-->

## 反模式 9：阻碍交付的工程工作

<!-- English original
> <em>Prevention of all errors is impossible, costly, and annoying to anyone trying to get things done.</em>
>
> Speed-Bump Engineering: Any process that increases the length of the time between the creation of a change and its production release without either adding value to or providing definitive feedback on the production impacts of the change.
-->

> <em>对于任何试图完成工作的人来说，防止所有错误都是不可能的、代价高昂的和烦人的。</em>
>
> 加速撞击工程：任何增加更改创建和生产版本之间的时间长度的过程，而无需为变革的生产影响增加价值或提供明确的反馈。

<!-- English original
Don’t become a speed bump. Our job is to enable and enhance velocity, not impair it. Reliable systems enhance velocity, and systems with quick production pipelines and accurate real-time feedback on system changes and problems introduced enhance reliability.
-->

不要成为减速带。我们的工作是启用和提高速度，而不是削弱它。可靠的系统提高了速度，系统具有快速的生产管道和对系统变化和问题的准确实时反馈，提高了可靠性。

<!-- English original
Consider using error budgets to control release priorities and approvals.<sup><a id="ref-ch23fn18-marker"></a>[20](#ref-ch23fn18)</sup> If you aren’t, define explicitly what criteria you’re using, instead, and how they provide an effective mechanism for controlling technical debt without requiring political conflict between production and product engineering.
-->

考虑使用错误预算来控制发布优先级和批准。<sup><a id="ref-ch23fn18-marker"></a>[20](#ref-ch23fn18)</sup> 如果您不是，请明确定义您使用的标准，以及它们如何提供有效的机制来控制技术债务，而无需生产和产品工程之间的政治冲突。

<!-- English original
Whatever it is needs to be nonsubjective, and not require everyone in the conversation to have an intimate technical understanding of every aspect of every component in the service. Change Control Boards fail both of these tests, and generally fail at satisfying reliability, velocity, and engineering time efficiency as well.
-->

无论是什么都需要是非主观的，并且不要求对话中的每个人都对服务中每个组件的每个方面有深入的技术理解。变更控制板在这两个测试中都没有通过，并且通常也无法满足可靠性、速度和工程时间效率。

<!-- English original
Studies have shown that lightweight, peer-review-based release controls (whether pair coding, or pre- or post-commit code reviews) achieve higher software delivery performance, while additional controls external to the engineers creating the changes are negatively correlated with feature lead time, deployment frequency, and system restore time in the event of a failure. They also have no correlation with the rate of change-induced failures.<sup><a id="ref-ch23fn19-marker"></a>[21](#ref-ch23fn19)</sup>
-->

研究表明，轻量级、基于同行评审的发布控制（无论是对编码还是提交前或提交后的代码审查）都可以实现更高的软件交付性能，而创建更改的工程师外部的其他控制与功能提前期、部署频率和系统恢复时间呈负相关。失败。它们也与变化引起的故障率无关。<sup><a id="ref-ch23fn19-marker"></a>[21](#ref-ch23fn19)</sup>

<!-- English original
There are legitimate reasons to gate releases, but they should only be around concerns not related to the contents of the releases themselves, such as capacity planning and so forth. They should also be ruthlessly pruned and analyzed regularly to make certain they apply only to the minimum set of circumstances possible (completely new product launches rather than feature releases on existing products, for example, or capacity planning requirements for launches on services over a certain percentage of total system capacity) and only for as long as the constraining circumstances that require them are applicable (so long as the company is building its own data centers/clusters rather than contracting with third-party cloud providers that can provide capacity on demand, perhaps, or only until a standardized framework can be created to automatically handle the implications of new privacy legislation appropriately).
-->

有正当的理由发布 GATE 版本，但它们应该只关注与版本本身内容无关的问题，例如容量规划等。还应定期修剪和分析它们，以确保它们仅适用于可能的最低情况（例如，现有产品的全新产品发布，或对现有产品的功能发布，或在总系统容量的一定比例下启动服务的容量规划要求），并且仅适用于需要他们的约束情况是适用的（只要公司正在建立自己的数据中心/集群，而不是与第三方云提供商签订合同，这些服务可能会提供容量，或者仅在可以创建标准化框架以自动适当处理新隐私立法的影响之前）。

<!-- English original
Be very careful about placing any obstacle between an engineer and the release of a change. Make certain that each one is critical and adds value, and revisit them often to make certain they still provide that value and have not been rendered irrelevant by other changes in the system.
-->

在工程师和变更的释放之间设置任何障碍时要非常小心。确保每一项都是关键的并增加价值，并经常重新审视它们，以确保它们仍然提供该价值，并且不会因系统中的其他变化而变得无关紧要。

<!-- English original
<a id="ref-antipattern_10_design_chokepoints"></a>
-->

<a id="ref-antipattern_10_design_chokepoints"></a>

<!-- English original
## Antipattern 10: Design Chokepoints
-->

## 反模式 10：人为设置瓶颈

<!-- English original
> <a id="ref-idm45637750634200"></a><em>Build better tools and frameworks to reduce the toil of service launches.</em>
>
> Design Chokepoints: When the only way for every service, product, and so on in an organization to be adapted to current production best practices is to go through a non-lightweight process involving direct consultation with a limited number of production engineering staff.
-->

> <a id="ref-idm45637750634200"></a><em>构建更好的工具和框架，以减少服务发布的琐碎事务。</em>
>
> 设计阻塞点：当组织中每个服务、产品等适应当前生产最佳实践的唯一途径是通过非轻量级流程，涉及与有限数量的生产工程人员进行直接协商。

<!-- English original
Your reliability team should be consulting with every product design. But your reliability team cannot scale sublinearly if they do consult on every product design. How do you resolve this?
-->

您的可靠性团队应该咨询每个产品设计。但是，如果您对每个产品设计进行咨询，您的可靠性团队就无法进行亚线性扩展。你如何解决这个问题？

<!-- English original
Many teams use direct consultation models, either through embedding the engineers working on production tooling and site reliability within their product development organization or by holding office hours for voluntary SRE consults and conducting mandatory production reviews prior to launch.
-->

许多团队使用直接咨询模型，通过将从事生产工具和现场可靠性的工程师嵌入到他们的产品开发组织中，或者通过在发布前进行自愿 SRE 咨询的办公时间并进行强制性生产审查。

<!-- English original
Direct or embedded engagement has many things to recommend it, and I still use it for building new relationships with product teams or for large, complex, and critical projects. But, eventually, we reach a point where even temporary direct engagements like tech talks, developer production rotations/boot camps, production readiness reviews, and office hours can’t scale.
-->

直接或嵌入式参与有很多东西可以推荐它，我仍然用它来与产品团队或大型、复杂和关键项目建立新的关系。但是，最终，我们甚至达到了技术谈话、开发人员生产轮换/新兵训练营、生产就绪评审和办公时间等临时直接参与的地步。

<!-- English original
That’s no reason not to do them, because they are incredibly beneficial in their own right to collaboration, education, and recruitment. But we need something more.
-->

这不是不这样做的理由，因为它们在自己的协作、教育和招聘权方面非常有益。但我们需要更多的东西。

<!-- English original
If you’re not looking at creating and maintaining development frameworks for your organization that incorporate the production standards you want to maintain, you’re missing a great opportunity to extend SRE’s impact, increase the velocity of your development and launch processes, and reduce cognitive load, toil, and human errors.
-->

如果您不希望为您的组织创建和维护包含您想要维护的生产标准的开发框架，那么您将错过一个扩展 SRE 影响、提高开发和启动流程的速度以及减少认知负荷、琐碎事务和人为错误的绝佳机会。

<!-- English original
Frameworks can make certain that monitoring is compatible with existing production systems; that data layer calls are safe; that distributed deployment is balanced across maintenance zones; that global and local load balancing follow appropriate, familiar, and standardized patterns; and that nobody forgets to check the network class of service on that tertiary synchronization service cluster or comes out of a production review surprised to learn that they have three weeks’ worth of monitoring configurations to write and a month-long wait to provision redundant storage in Zone 7 before they’ll be able to launch because of a typo when they filled out the service template.<sup><a id="ref-ch23fn20-marker"></a>[22](#ref-ch23fn20)</sup>
-->

框架可以确保监控与现有生产系统兼容；数据层调用是安全的；分布式部署在维护区域之间保持平衡；全局和本地负载均衡遵循适当、熟悉和标准化的模式；并且没有人忘记检查该三级同步服务集群上的网络服务类，或者从生产审查中惊喜地得知他们有三周的监控配置可写，并且要在 7 区内提供冗余存储空间，然后才能够启动填写服务模板时的错字。<sup><a id="ref-ch23fn20-marker"></a>[22](#ref-ch23fn20)</sup>

<!-- English original
<a id="ref-antipattern_11_too_much_stickcomma_not_en"></a>
-->

<a id="ref-antipattern_11_too_much_stickcomma_not_en"></a>

<!-- English original
## Antipattern 11: Too Much Stick, Not Enough Carrot
-->

## 反模式 11：惩罚太多，激励太少

<!-- English original
> <em>SRE is a pull function, not a push function.</em>
>
> Too Much Stick: The tendency to mandate adoption of systems, frameworks, or practices, rather than providing them as an attractive option that accomplishes your goals while making it easier for your partners to achieve theirs at the same time.
-->

> <em>SRE 是拉动功能，而不是推送功能。</em>
>
> 太多的棍子：倾向于强制采用系统、框架或实践，而不是将它们作为一个有吸引力的选择来实现您的目标，同时让您的合作伙伴更容易同时实现他们的目标。

<!-- English original
A common theme uniting the previous two antipatterns but extending beyond them is that you will not get any place you want to go by trying to be the gatekeepers of production, or by building a tool and then trying to force people to use it.
-->

将前两个反模式结合在一起但超越它们的一个共同主题是，您将无法通过尝试成为生产的守门人，或者通过构建工具然后试图强迫人们使用它来获得任何您想去的地方。

<!-- English original
Worse, it has been scientifically verified that you will do harm. Organizations where teams can choose their own tooling, and which have lightweight, intrateam review processes, deliver better results faster than those trying to impose such decisions on their teams externally.<sup><a id="ref-ch23fn21-marker"></a>[23](#ref-ch23fn21)</sup>
-->

更糟糕的是，已经科学证实了你会造成伤害。团队可以选择自己的工具，并且具有轻量级的团队内部审查流程，比试图将此类决策强加给外部团队的组织更快地提供更好的结果。<sup><a id="ref-ch23fn21-marker"></a>[23](#ref-ch23fn21)</sup>

<!-- English original
Security and production engineering teams that make it harder for people to do their jobs rather than easier will find they haven’t eliminated any risk; they’ve only created a cottage industry in the creative bypass of controls and policies.
-->

使人们更难完成工作而不是更容易的安全和生产工程团队会发现他们没有消除任何风险；他们只是在控制和政策的创造性绕过中创造了一个家庭手工业。

<!-- English original
At Dropbox, the mascot for one of our major infrastructure efforts around rearchitecting the way teams deploy services is an astronaut holding a flag emblazoned with a carrot emblem ([Figure 23-1](#ref-to_boldly_growdot22)). It’s not just cute, it’s an important daily reminder to the teams involved.
-->

在 Dropbox，我们的主要基础设施工作之一的吉祥物是围绕团队部署服务的方式进行重新设计的方式是一名宇航员，手持带有胡萝卜标志的旗帜（[图 23-1](#ref-to_boldly_growdot22)）。它不仅很可爱，而且是对相关团队的重要日常提醒。

<!-- English original
<a id="ref-to_boldly_growdot22"></a>
-->

<a id="ref-to_boldly_growdot22"></a>

<!-- English original
![To boldly grow.](assets/ssre_2301.png)
-->

![大胆成长。](assets/ssre_2301.png)

<!-- English original
<em>Figure 23-1. To boldly grow<sup><a id="ref-ch23fn22-marker"></a>[24](#ref-ch23fn22)</sup></em>
-->

<em>图 23-1　大胆成长<sup><a id="ref-ch23fn22-marker"></a>[24](#ref-ch23fn22)</sup></em>

<!-- English original
You should focus on building better developer infrastructure and production utilities such that product teams will see productivity wins from adopting your tools and services, either because they are better than their own, or because they are “good enough” for the 80% use case while still offloading significant development effort, and significant operational load as well, for turning up and supporting services.
-->

您应该专注于构建更好的开发人员基础设施和生产实用程序，以便产品团队可以从采用您的工具和服务中看到生产力的胜利，要么是因为它们比自己的更好，要么是因为它们对于 80% 的用例来说“足够好”，同时仍能卸下大量的开发工作和大量的运营负载。用于启动和支持服务。

<!-- English original
Your goal is to be building cool-enough stuff by listening to your colleagues’ pain points that they will see better advantage and an increase in their ability to execute from adding an engineer to the SRE team than they would to their own, and will begin lamenting that you can’t find more people to hire rather than fighting over funding.<sup><a id="ref-ch23fn23-marker"></a>[25](#ref-ch23fn23)</sup>
-->

您的目标是通过倾听同事的痛点来构建足够酷的东西，即他们将看到更好的优势和执行能力的提高，因为将工程师添加到 SRE 团队中的执行能力比他们自己的团队增加，并且会开始感叹您找不到更多的人来雇用而不是争吵资金。<sup><a id="ref-ch23fn23-marker"></a>[25](#ref-ch23fn23)</sup>

<!-- English original
The only way to do this is to build good tools and collect good metrics about the real productivity benefits they provide. The good news is that reliability engineering is also velocity engineering. You are not a cost center. You are not a bureaucrat. You are not a build cop. You are a force multiplier for development and a direct contributor to getting the customer what they want: reliable, performant access to the services that make their lives better and more efficient.
-->

做到这一点的唯一方法是构建好的工具并收集有关它们提供的真正生产力优势的良好指标。好消息是可靠性工程也是速度工程。你不是成本中心。你不是官僚。你不是一个构建警察。您是发展的力量倍增者，也是为客户提供他们想要的东西的直接贡献者：可靠、高性能的访问服务，使他们的生活变得更好、更高效。

<!-- English original
<a id="ref-antipattern_12_postponing_production"></a>
-->

<a id="ref-antipattern_12_postponing_production"></a>

<!-- English original
## Antipattern 12: Postponing Production
-->

## 反模式 12：把生产运行的考虑一拖再拖

<!-- English original
> <em>Overly cautious rollouts can produce bigger problems.</em>
>
> Postponing Production: The imposition of excessive lead time and testing delays in a misguided attempt to prevent any possibility of system failure, especially where it interferes with the capability for engineers to get feedback on the real impacts of their changes rapidly and easily.
-->

> <em>过于谨慎的推出会产生更大的问题。</em>
>
> 延期生产：在误导的尝试中施加过多的交货时间和测试延迟，以防止系统发生故障，尤其是在干扰工程师快速轻松地获得有关其变化的实际影响的能力的情况下。

<!-- English original
Sometimes, in our desire to protect production from potentially bad changes, we set up all sorts of checks and tests and bake-in periods to try to detect any problems before the new bits ever see a production request.
-->

有时，为了保护生产免受潜在的不良变化，我们设置了各种检查和测试以及烘焙时间，以尝试在新位看到生产请求之前检测任何问题。

<!-- English original
Testing before production is important, but we need to make sure that it doesn’t introduce a significant delay between when developers make changes and when they get real feedback on the impact of their release.
-->

在生产之前进行测试很重要，但我们需要确保它不会在开发人员进行更改和获得有关其发布的影响的真正反馈之间引入明显的延迟。

<!-- English original
The best way to do this is through automation and careful curation of tests, and, where possible, through providing early opportunities for production feedback through dark launches, production/integration canaries, and “1%” pushes, potentially even in tandem with the execution of your slower and more time-consuming tests (load, performance, etc.), depending on your service’s tolerance for, or ability to retry, errors.
-->

最好的方法是通过自动化和精心的测试进行测试，并在可能的情况下，通过黑暗发射、生产/集成金丝雀和“1%”推送提供早期的生产反馈机会，甚至可能与执行较慢和更耗时的测试（负载，性能等），取决于您的服务对错误的容忍度或重试能力。

<!-- English original
We need to make it possible for product developers to know the actual impacts of their release as soon as possible. Did error rates go up? Down? How about latency? We should expose these kinds of impacts automatically as part of their workflow, rather than making them go look for information.
-->

我们需要让产品开发人员尽快了解其发布的实际影响。错误率上升了吗？下来？延迟呢？我们应该将这些影响作为其工作流程的一部分自动暴露出来，而不是让它们去寻找信息。

<!-- English original
Product developers are part of your team. They should be able to see what results their efforts are producing in production in as close to real time as possible.
-->

产品开发人员是您团队的一部分。他们应该能够尽可能接近实时地看到他们的努力在生产中产生了什么结果。

<!-- English original
Focus on shortening the feedback loop for everything you can, from early development testing to performance testing to production metrics. Faster feedback delivers greater velocity while actually increasing safety, rather than imperiling it, especially if you are doing automated canary analysis and performance/load testing. Computers are better at finding patterns in large datasets than humans. Don’t rely on humans.
-->

从早期开发测试到性能测试再到生产指标，专注于缩短反馈循环。更快的反馈提供了更大的速度，同时实际上提高了安全性，而不是危及它，尤其是在您进行自动金丝雀分析和性能/负载测试时。计算机比人类更擅长在大型数据集中查找模式。不要依赖人。

<!-- English original
The ability to quickly roll forward or backward, in conjunction with the ability to slice and dice your traffic along as many meaningful distinctions as possible and control what portions get delivered to which systems, reduces the risk of these practices because when a problem is discovered you can react to it. When coupled with the ability to automate rollback of changes that are detectably bad or not performant, the risk drops almost to nothing.
-->

快速向前或向后滚动的能力，以及尽可能多地分割和切割流量的能力，并控制将哪些部分交付到哪些系统，从而降低了这些实践的风险，因为当发现问题时，您可以对其做出反应。再加上可检测到的不良或性能不佳的变更自动回滚的能力，风险几乎下降到零。

<!-- English original
<a id="ref-antipattern_13_optimizing_failure_avoidan"></a>
-->

<a id="ref-antipattern_13_optimizing_failure_avoidan"></a>

<!-- English original
## Antipattern 13: Optimizing Failure Avoidance Rather Than Recovery Time (MTTF > MTTR)
-->

## 反模式 13：优化故障避免而不是恢复时间（MTTF > MTTR）

<!-- English original
> <a id="ref-ch23.html9"></a><a id="ref-ch23.html10"></a><em>Failure is inevitable. Get good at handling it, rather than betting everything on avoiding it.</em>
>
> MTTF > MTTR: Inappropriately optimizing for failure avoidance (increasing Mean Time to Failure \[MTTF\]), especially to the neglect of the ability to rapidly detect and recover from failure (Mean Time to Recovery \[MTTR\]).
-->

> <a id="ref-ch23.html9"></a><a id="ref-ch23.html10"></a><em>失败是不可避免的。善于处理它，而不是把一切都押在避免它上。</em>
>
> MTTF > MTTR：不适当地优化故障避免（增加平均故障时间\[MTTF\]），特别是忽视快速检测和从故障中恢复的能力（平均恢复时间） \[MTTR\]）。

<!-- English original
Delayed production rolls are essentially a variant of a broader antipattern, which is spending disproportionate design and operational effort to keep systems from failing, rather than ensuring that they can recover from the inevitable failures quickly and with minimal user impacts. But resilience trumps robustness except where entropy prevents it.
-->

延迟生产卷本质上是更广泛的反模式的一个变体，它花费了不成比例的设计和操作努力来防止系统失效，而不是确保它们能够快速从不可避免的故障中恢复，并以最小的用户影响。但弹性胜过稳健性，除非熵阻止它。

<!-- English original
The truth is, there are applications for which it is not possible to recover from some kinds of failures. To take a page from medicine, when someone experiences brain death, we can’t bring them back. So, it makes sense to try to make the body as robust as possible through exercise and healthy diet and do everything we can to prevent an organ failure or other breakdown that might cascade into a “negative patient outcome.”
-->

事实是，有些应用程序无法从某些类型的故障中恢复。从医学中汲取一页，当有人经历脑死亡时，我们无法将他们带回来。因此，尝试通过运动和健康饮食使身体尽可能健壮是有意义的，并尽我们所能防止器官衰竭或其他可能导致“负面患者结果”的崩溃。

<!-- English original
Exercise and diet can improve resilience and work to prevent the occurrence of, say, a heart attack that will cause the heart to stop. But even a single lifetime ago, we used to be unable to bring people back from acute hypothermia or cardiac arrest. This was followed by laborious manual resuscitation in the 50s, then centralized defibrillation by doctors dispatched from hospitals in the 60s, then rapid response decentralized portable defibrillation by paramedics in the 70s, then even more rapid automated highly distributed defibrillation by EMTs in the 80s, and ubiquitous automated defibrillation by the general public in the 90s and the implantable/wearable units that followed.<sup><a id="ref-ch23fn24-marker"></a>[26](#ref-ch23fn24)</sup>
-->

运动和饮食可以提高复原力和工作，以防止心脏病发作，例如会导致心脏停止的心脏病发作。但即使是一生前，我们也无法让人们从急性低温或心脏骤停中恢复过来。随后在 50 年代进行了费力的手动复苏，然后由 60 年代医院派出的医生进行集中除颤，然后在 70 年代由护理人员进行快速反应去中心化的便携式除颤，然后更快速的自动化 80 年代 EMT 的高度分布式除颤，以及 90 年代公众和随后的植入/可穿戴设备无处不在的自动除颤。<sup><a id="ref-ch23fn24-marker"></a>[26](#ref-ch23fn24)</sup>

<!-- English original
Now, we have recovery mechanisms that can help restore function for people suffering those traumas even where prevention failed. We can even use the planned inducement of one failure (hypothermia) to help increase the survivability of other traumas (drowning, heart stoppage), or even cause a controlled heart attack to help us prevent a larger, more damaging unplanned one in the future. Every year, we get better at replacing all sorts of organs we couldn’t prevent from failing. We haven’t cracked the problem yet, but we’re already seeing rapid detection, response, and recoverability averting catastrophes that prevention could not.
-->

现在，我们有恢复机制，即使在预防失败的情况下也可以帮助为遭受创伤的人恢复功能。我们甚至可以使用计划的诱导一种失败（低温）来帮助增加其他创伤（溺水、心脏停滞）的生存能力，甚至导致心脏病发作，以帮助我们防止未来更大、更具破坏性的计划。每年，我们都能更好地更换各种我们无法阻止的器官。我们还没有解决这个问题，但我们已经看到了快速的检测、反应和可恢复性，避免了预防无法实现的灾难。

<!-- English original
We’re much further along that path when it comes to computing. The companies whose site reliability efforts I have knowledge of experience failure every day. But they expect it, anticipate it, and design everything in the sure and certain knowledge that things will break, traffic will need to be rerouted without pause, and failed systems will need to be brought back into play in short order, with automated redeployments rather than extensive administrative effort.
-->

在计算方面，我们走得更远。网站可靠性努力的公司我每天都有经验失败的知识。但他们期待它，预料到它，并在确定和某些知识会破裂的知识中设计一切，交通需要毫不停顿地重新路由，失败的系统将需要在短时间内重新发挥作用，自动重新部署而不是广泛的管理工作。

<!-- English original
Chaos Engineering is a critical tool of modern service planning and design. One hundred percent uptime is a myth, because all change introduces risk into your system. But freezing changes removes your ability to address existing risk before it results in failure, and there is always risk.
-->

混沌工程是现代服务规划和设计的关键工具。百分百的正常运行时间是一个神话，因为所有的变化都会给你的系统带来风险。但冻结变化会剥夺您在导致失败之前解决现有风险的能力，并且总是存在风险。

<!-- English original
Either way, your systems will fail, so it’s important to accept that failure will occur and seek to minimize the size of your failure domains. Introduce capabilities to tolerate failure and provide degraded service rather than errors where possible. Sufficiently distribute your service so that it can use that capacity for toleration to continue service from the portions of your infrastructure outside the failure domain. And minimize the time and degree of human intervention needed to recover from failure and—where appropriate—reprocess any errors.
-->

无论哪种方式，您的系统都会失败，因此接受失败并寻求最小化故障域的大小非常重要。引入功能以容忍故障并尽可能提供降级服务，而不是错误。充分分配您的服务，以便它可以使用该容许的能力从故障域之外的基础设施部分继续服务。并尽量减少从故障中恢复所需的人工干预时间和程度，并在适当的情况下重新处理任何错误。

<!-- English original
One of the best ways to ensure that these design principles are adhered to in practice is to introduce survivable failures routinely into your system.
-->

确保这些设计原则在实践中得到遵守的最佳方法之一是将可生存的故障例行地引入您的系统。

<!-- English original
An interviewer once asked me, “What are the characteristics of a good SRE?” One answer is that SREs need to be good at writing software, debugging systems, and imagining how things can fail.
-->

一位面试官曾经问我：“一个好的 SRE 有什么特点？” 一种答案是，SRE 需要擅长编写软件、调试系统和想象事物如何失败。

<!-- English original
That last one is part of what defines the difference for me between a software engineer working primarily on reliability and one working primarily on product development. We play a game sometimes in which we’ll take a running instance of production, isolate it, and then try to guess what will happen if we break something in a particular way.
-->

最后一个是定义我主要从事可靠性工作的软件工程师与主要从事产品开发的软件工程师之间的区别的一部分。我们有时会玩一个游戏，在其中我们会进行生产的运行实例，隔离它，然后尝试猜测如果我们以特定方式破坏某些东西会发生什么。

<!-- English original
Then we go ahead and do it and see whether we get the predicted behavior or some other failure mode that’s maybe a little more exciting and unexpected. We try to find the thresholds and the tipping points and the corner-case interactions and all the wonderful ways in which a complex system you thought you knew intimately can still surprise you after several years.
-->

然后我们继续做，看看我们是否得到了预测的行为或其他一些可能更令人兴奋和意外的失败模式。我们试图找到阈值和临界点以及角案例的相互作用，以及您认为自己熟悉的复杂系统在几年后仍然可以让您感到惊讶的所有美妙方式。

<!-- English original
It’s a lot like hacking or software testing, just with a different focus, and so a different set of attack surfaces and leverage. After a while, we become connoisseurs of failure. And then we get to try to figure out how to keep the things we discover from affecting the users of the service, and then try to break those fixes all over again. It’s a good time, if you’re into that sort of thing.
-->

这很像黑客或软件测试，只是重点不同，因此一组不同的攻击浮出水面和杠杆作用。一段时间后，我们成为失败的鉴赏家。然后我们可以尝试弄清楚如何防止我们发现的东西影响服务的用户，然后尝试重新打破这些修复。如果你喜欢这种事情，这是一个好时机。

<!-- English original
When you’ve played that game, though, the best thing is to take the most impactful of the lessons you’ve learned from it and incorporate them into your automated stress/canary/production testing—your Chaos Monkey or whatever tooling you’re using—so that these kinds of tests are applied to the system regularly over time and help make sure that future system changes don’t result in degraded robustness or resilience. This is possible only if you have good resiliency, and specifically, detection, rollback, and recoverability, so that production traffic can be shielded from the consequences of any newly introduced weaknesses/regressions.
-->

但是，当您玩过该游戏时，最好的办法是从中学到的最有影响力的经验教训，并将其纳入您的自动压力/金丝雀/生产测试——您的 Chaos Monkey 或您使用的任何工具——以便这些类型的测试定期应用于系统随着时间的推移并帮助确保未来的系统更改不会导致稳健性或弹性下降。只有当您具有良好的弹性（特别是检测、回滚和可恢复性）时，才有可能，这样生产流量就可以免受任何新引入的弱点/回归的后果。

<!-- English original
When we work to make sure that systems will face these kinds of tests regularly, it forces site reliability developers to think more about product design and what infrastructure help they can provide to product teams. It also forces product developers to think more about designing for scale and survivability and making sure they take advantage of the reliability features and services that SRE helps provide for them. This keeps the explicit contract at the genesis of SRE—to prioritize reliability as a technical feature wherever it is required—front and center in everything the organization undertakes, without extraneous effort from either group.<a id="ref-idm45637750596296"></a><a id="ref-idm45637750583896"></a>
-->

当我们努力确保系统将定期面对这些类型的测试时，它会迫使站点可靠性开发人员更多地考虑产品设计以及他们可以为产品团队提供哪些基础设施。它还迫使产品开发人员更多地考虑设计规模和生存能力，并确保他们利用 SRE 为他们提供的可靠性功能和服务。这使明确的合同保持在 SRE 的起源——将可靠性作为技术特征的优先级优先级——放在组织所承担的一切中，而不是任何一组的额外努力。<a id="ref-idm45637750596296"></a><a id="ref-idm45637750583896"></a>

<!-- English original
<a id="ref-antipattern_14_dependency_hell"></a>
-->

<a id="ref-antipattern_14_dependency_hell"></a>

<!-- English original
## Antipattern 14: Dependency Hell
-->

## 反模式 14：依赖地狱

<!-- English original
> <em>Dependency control is failure domain control.</em>
>
> Dependency Hell: Any environment in which it is difficult or impossible to tell what systems depend upon one another, to tell whether any of those dependencies are circularities, or to control or receive notification of the addition of new dependency relationships, as well as any impending changes to the interoperability or availability of entities within the dependency web.
-->

> <em>依赖控制是故障域控制。</em>
>
> 依赖地狱：在任何环境中很难或不可能判断哪些系统相互依赖，判断这些依赖项中的任何一个是否是循环，或者控制或接收添加新的依赖关系的通知，以及对依赖关系中实体的互操作性或可用性的任何即将发生的变化网络。

<!-- English original
In any mature organization, where the software development life cycle (SDLC) has reached the point that old projects and tools are being deprecated and retired as new platforms and components and launched, unless care is taken, it will inevitably reach the point at which the interdependence of those components grow beyond the easy knowledge of any one person. The ability to predict what might be affected by your changes or what other changes might affect the systems under your control and plan accordingly becomes humanly impossible.
-->

在任何成熟的组织中，软件开发生命周期 (SDLC) 已经达到了旧项目和工具被弃用并退休的地步，除非小心，否则它将不可避免地达到这些组件的相互依赖性增长的程度任何人的轻松知识。预测可能会受到您的更改或其他更改可能会影响您控制下的系统的能力，因此计划的能力变得人性化是不可能的。

<!-- English original
Make sure you have a facility to detect in an automated way what dependencies are being added to your services in something akin to real time (so that you can have timely conversations ahead of launching with the new dependency, if necessary) and to make sure that your disaster plans and road maps are updated accordingly.
-->

确保您有一个功能，可以自动检测哪些依赖项被添加到您的服务中，类似于实时（以便您可以在启动新依赖之前进行及时对话），并确保您的灾难计划和路线图得到相应更新。

<!-- English original
Chaos engineering—or even simply business as usual—will point this out to you eventually, of course, but it’s far better to track and plan for this before things get to that point. As an added bonus, explicit tracking of this can be used bidirectionally and can save service owners a great deal of time and energy in the process of migration, deprecation, and turndown.
-->

当然，混沌工程——甚至只是像往常一样简单地向你指出这一点，当然，最好在事情达到这一点之前跟踪和计划这一点。作为额外的好处，可以双向使用，并可以在迁移、弃用和拒绝的过程中为服务所有者节省大量时间和精力。

<!-- English original
<a id="ref-antipattern_15_ungainly_governance"></a>
-->

<a id="ref-antipattern_15_ungainly_governance"></a>

<!-- English original
## Antipattern 15: Ungainly Governance
-->

## 反模式 15：笨拙的治理

<!-- English original
> <em>You can’t steer a mosquito fleet like a supertanker.</em>
>
> Ungainly Governance: It is difficult, if not impossible, to run an Agile service delivery and dev/prod infrastructure group within a larger organization that is unwilling to adopt Lean and Agile principles in its other operations as well, or at least at the point of demarcation.
-->

> <em>你不能像超级油轮那样引导蚊子舰队。</em>
>
> 无效的治理：即使不是不可能，也很难在一个更大的组织中运行敏捷的服务交付和开发/生产基础设施组，该组织也不愿意在其其他操作中采用精益和敏捷原则，或者至少在划界时。

<!-- English original
If your larger organization is locked into an antique structure of traditional IT governance, in which approvals, budget, and deliverables are tied to specific large projects or project bundles, you’re going to have a hard time realizing the kind of continuous development, improvement, and release processes that are at the core of SRE, even if you are Lean and Agile within your own purview. Rigid money buckets, inadequate or unused features, zombie projects, and all manner of pervasive capacity misallocation will inevitably result.
-->

如果您的大型组织被锁定在传统 IT 治理的古董结构中，其中批准、预算和可交付成果与特定的大型项目或项目捆绑在一起，您将很难实现作为核心的持续开发、改进和发布流程的类型 SRE，即使您在自己的职权范围内精益敏捷。僵硬的钱桶、不充分或未使用的功能、僵尸项目以及各种普遍的容量错误分配将不可避免地导致。

<!-- English original
Budget should be something that flows to organizations, not projects. And organizational leadership should be held accountable for outcomes—the results delivered across the company for the resources invested in the organization—rather than which hardware was purchased for what prices and how many hours were spent on what tasks.
-->

预算应该是流向组织的东西，而不是项目。组织领导层应该对结果负责——整个公司为在组织中投入的资源提供的结果——而不是以什么价格购买了哪些硬件，以及在什么任务上花费了多少小时。

<!-- English original
Incentivize leaders to deliver quality results efficiently, and then trust them to budget and drive that process within their own organization rather than pushing down requirements and prescriptions. Prefer tracking the metrics of how you’re improving current or eventual business outcomes continually over the course of work rather than judging or enforcing outcomes by adherence to the original plan or budget and use those metrics to guide you in updating your planning and execution as you go. Look at using strategic alignment techniques like [Hoshin Kanri](https://www.leanproduction.com/hoshin-kanri.html), [Catchball](https://kanbanize.com/lean-management/hoshin-kanri/what-is-catchball/), and [Objectives and Key Results (OKRs)](https://www.atiim.com/google-okr-objectives-key-results-video-transcript/) to transmit broad goals to your reliability engineering organization, rather than fully enmeshing them in any more rigid systems that might pertain elsewhere in your enterprise.
-->

激励领导者有效地交付高质量的结果，然后相信他们可以在自己的组织内预算和推动该流程，而不是降低要求和处方。更喜欢在工作过程中不断改进当前或最终业务成果的指标，而不是通过遵守原始计划或预算来判断或执行结果，并使用这些指标来指导您在进行计划和执行时更新您的计划和执行情况。看看使用[Hoshin Kanri](https://www.leanproduction.com/hoshin-kanri.html)、[Catchball](https://kanbanize.com/lean-management/hoshin-kanri/what-is-catchball/)和[目标和关键结果(OKRS)](https://www.atiim.com/google-okr-objectives-key-results-video-transcript/)等战略对齐技术，将广泛的目标传递给您的可靠性工程组织，而不是完全将它们置于可能与企业其他地方相关的任何更严格的系统中。

<!-- English original
Honestly, this is one of those implicit assumptions that nobody talks about because most SRE organizations exist in a culture that has already abandoned the old governance models, and SREs don’t realize we’re swimming in the water until we wash up on the shores of some brown-field opportunity and suddenly find ourselves wide-eyed and gasping.<sup><a id="ref-ch23fn25-marker"></a>[27](#ref-ch23fn25)</sup>
-->

老实说，这是没有人谈论的隐含假设之一，因为大多数 SRE 组织都存在于已经放弃旧治理模式的文化中，并且 SRE 没有意识到我们在水中游泳，直到我们冲上一些棕地的机会并突然发现自己睁大眼睛，喘着粗气。<sup><a id="ref-ch23fn25-marker"></a>[27](#ref-ch23fn25)</sup>

<!-- English original
Getting these kinds of foundational, cultural alignments in place is critical to getting an effective reliability engineering culture and teams under way in an existing technology organization, right up there with not Passing the Pager (Antipattern 2) or (re-)inventing Site Reliability Operations (Antipattern 1).
-->

建立这些基础的文化一致性对于在现有技术组织中建立有效的可靠性工程文化和团队至关重要，就在那儿，不通过寻呼机（反模式 2）或（重新）发明站点可靠性操作（反模式 1）。

<!-- English original
<a id="ref-antipattern_16_ill_considered_sloh_ohapos"></a>
-->

<a id="ref-antipattern_16_ill_considered_sloh_ohapos"></a>

<!-- English original
## Antipattern 16: Ill-Considered SLOh-Ohs
-->

## 反模式 16：欠考虑的服务等级目标

<!-- English original
> <em>SLOs are neither primarily technical nor static measures.</em>
>
> Ill-Considered SLOh-Ohs: SLOs set or existing in a vacuum of user and business input and either not tied bidirectionally to business outcomes, priorities, and commitments, or not updated to reflect changes in the same.
-->

> <em>SLO 主要不是技术或静态措施。</em>
>
> 考虑不周的 SLOH-OHS：SLO 设置或存在于用户和业务投入的真空中，要么与业务结果、优先事项和承诺没有双向联系，要么没有更新以反映相同的变化。

<!-- English original
SLOs are business-level objectives. They should not be set based on what you can deliver but based on what you need to deliver in order to be successful with your customers, whether internal or external.
-->

SLO 是业务层面的目标。它们不应该基于您可以交付的内容而设置，而是基于您需要交付的内容，以便与您的客户取得成功，无论是内部的还是外部的。

<!-- English original
Time after time, we see teams slap a monitor on their system, measure all sorts of things for a month, and then pick some Service-Level Indicators (SLIs) and set their SLOs based on what they measured over that period. And then never think about those levels again.
-->

一次又一次，我们看到团队在他们的系统上贴上监视器，测量一个月的各种事物，然后选择一些服务等级指标 (SLI) 并根据他们在此期间测量的内容设置 SLO。然后永远不要再考虑这些水平。

<!-- English original
The SLO process begins when you’re designing a system. It should be based on the business case and deliverables for the system, as discovered through product management, customer support, developer relations, and any number of other channels.
-->

SLO 流程在您设计系统时开始。它应该基于系统的业务案例和可交付成果，通过产品管理、客户支持、开发人员关系和任何数量的其他渠道发现。

<!-- English original
SLIs should be chosen based on intelligent engineering discussion of what things matter in a system and how appropriate operation of those things can be proven.
-->

SLI 的选择应该基于智能工程讨论系统中的重要内容以及如何证明这些事物的适当操作。

<!-- English original
SLOs should be set through reasoned analysis of what performance and availability are needed to be useful to (and preferred by!) customers over the other options already or soon to be available to them.
-->

SLO 应该通过合理分析来设置，需要哪些性能和可用性对客户有用（并被优先考虑！）而不是其他选项，而不是他们已经或很快可供他们使用。

<!-- English original
If you’re not doing this, you’ll end up optimizing for the wrong things, and find that adoption is stunted in sectors that you were counting on, even though your service has good adoption in others. You’ll also find that you’ve made the wrong choices in instrumentation, so that when you conduct some kinds of maintenance, or experience certain transmission problems, service errors, or capacity degradation, your system becomes useless to customers without you even being aware that anything is wrong until it shows up on Twitter or Reddit.
-->

如果你不这样做，你最终会针对错误的事情进行优化，并发现在您指望的领域中的采用受到阻碍，即使您的服务在其他方面也得到了很好的采用。您还会发现您在仪器仪表中做出了错误的选择，因此当您进行某些类型的维护或遇到某些传输问题、服务错误或容量下降时，您的系统对客户变得毫无用处，而您甚至在没有意识到任何问题之前都没有意识到任何问题，直到它出现在 Twitter 或 Reddit 上。

<!-- English original
SLOs should be a living document. If you don’t have a mechanism for revisiting them periodically or as needed, they are going to become irrelevant. If your targets don’t keep up with users’ changing needs, they will abandon your service. If you’re exceeding the promised level of service significantly and consistently, you’re going to surprise users in unpleasant ways when you make decisions about what strategies are acceptable for migrations, maintenance, production testing, or new rollouts.
-->

SLO 应该是一个活的文件。如果您没有定期或根据需要重新访问它们的机制，它们将变得无关紧要。如果您的目标跟不上用户不断变化的需求，他们将放弃您的服务。如果您显着且一致地超越了承诺的服务水平，那么当您决定迁移、维护、生产测试或新推出的策略可接受时，您会以不愉快的方式让用户感到惊讶。

<!-- English original
Most important of all, your entire business needs to be aligned behind your SLOs. Everyone needs to know explicitly how they tie to revenue or other business goals. The SLO is not simply a stick with which to beat SREs when goals are being missed. It is a lever that should be able to elicit support and resources from the larger organization as necessary as well as driving design decisions, launch schedules, and operational work. These are business commitments, not just SRE commitments.
-->

最重要的是，您的整个业务需要在您的 SLO 后面保持一致。每个人都需要明确地知道他们如何与收入或其他业务目标联系起来。SLO 不仅仅是在错过目标时击败 SRE 的一根棍子。它是一个杠杆，应该能够在必要时从更大的组织中获得支持和资源，并推动设计决策、启动时间表和运营工作。这些是商业承诺，而不仅仅是 SRE 承诺。

<!-- English original
Capital and operational budgets need to reflect the priorities expressed in these metrics. Staffing, design decisions, and work prioritization will, at the root, flow from this data every bit as much as market research or product brainstorming sessions.
-->

资本和运营预算需要反映这些指标中表达的优先事项。从根本上说，人员配备、设计决策和工作优先级将与市场研究或产品头脑风暴会议一样多地从这些数据中流出。

<!-- English original
Decisions need data, and if everything is working properly, the data about how current resource allocation is affecting service and how service is affecting revenue—or work outputs, or patient outcomes, or whatever top-level organizational goal it ultimately ties to—is one of the most fundamental decision inputs that will drive your organization. So make sure these key metrics and targets are well chosen, appropriately scoped, and broadly understood and accepted.
-->

决策需要数据，如果一切正常，有关当前资源分配如何影响服务以及服务如何影响收入（或工作产出，或患者结果）的数据，或者它最终与之相关的任何顶级组织目标——是推动组织的最基本的决策输入之一。因此，请确保这些关键指标和目标经过精心挑选、适当范围、广泛理解和接受。

<!-- English original
At their heart, SLIs and SLOs are a tool for reasoning and communicating about the success of an organization. That organizations inevitably produce systems that reflect their organizational communication structures is received truth at this point.<sup><a id="ref-ch23fn26-marker"></a>[28](#ref-ch23fn26)</sup>
-->

SLI 和 SLO 在他们的核心是推理和交流组织成功的工具。在这一点上，组织不可避免地产生反映其组织沟通结构的系统。<sup><a id="ref-ch23fn26-marker"></a>[28](#ref-ch23fn26)</sup>

<!-- English original
We don’t have experimental evidence for causality in the other direction, but in the case of SLOs, it seems likely that organizations inevitably evolve to reflect their established communication structures every bit as much as do the systems they produce.
-->

我们没有实验证据证明另一个方向的因果关系，但在 SLO 的情况下，组织似乎不可避免地进化到与他们产生的系统一样多地反映其已建立的通信结构。

<!-- English original
<a id="ref-antipattern_17_tossing_your_api_over_the"></a>
-->

<a id="ref-antipattern_17_tossing_your_api_over_the"></a>

<!-- English original
## Antipattern 17: Tossing Your API Over the Firewall
-->

## 反模式 17：把 API 扔过防火墙就撒手不管

<!-- English original
> <em>Server-side SLOs guarantee customer outages.</em>
>
> Tossing Your API Over the Firewall: Failing to collaborate and integrate with key external parties using the well-established methods by which SREs collaborate and integrate with their internal customers and partners, and not measuring, sharing responsibility for, and attempting to remediate risks from outside your own systems to successful customer outcomes.
-->

> <em>服务器端 SLO 保证客户中断。</em>
>
> 将您的 API 放在防火墙上：未能使用 SRE 与内部客户和合作伙伴协作和集成的成熟方法与主要外部各方进行协作和集成，而不是衡量、分担责任并试图修复来自您自己系统外部的风险成功的客户结果。

<!-- English original
<a id="ref-idm45637750537576"></a>At the core of what the DevOps philosophy teaches us is the realization that <em>operational silos result in missed SLOs.</em> The effects of laggy communication boundaries and “Somebody Else’s Problem” between distinct organizations are not as different as we would like to believe from the effects they create between the distinct teams within them.
-->

<a id="ref-idm45637750537576"></a>DevOps 哲学教给我们的核心是意识到 <em>操作孤岛导致错过 SLO。</em> 迟滞的沟通边界和不同组织之间的“其他人的问题”的影响并没有我们希望的不同，因为他们在其中不同的团队之间产生的影响。

<!-- English original
Tossing your API over the internet to your customers—that is, handing them a Service-Level Agreement (SLA) for response times at the edge of your network, cashing their check, and then waiting for their inevitable support tickets—is as much an antipattern as tossing your code or binaries over the wall to the ops team was a decade ago, and for the same reasons.
-->

将您的 API 通过 Internet 发送给您的客户——也就是说，向他们提供服务等级协议 (SLA) 以在您的网络边缘响应时间，兑现他们的支票，然后等待他们不可避免的支持工单 - 就像折腾您的代码一样或者是十年前的 Ops 团队的二进制文件，出于同样的原因。

<!-- English original
Before you become too indignant about this statement, remember: tossing requirements and code over the wall was a conscientious, disciplined, and accepted business practice a decade ago, just like defining SLIs and SLOs based only on the systems controlled by your own company is today.
-->

在你对这个声明变得过于愤慨之前，请记住：将需求和代码翻过墙是十年前的一种认真、纪律严明和被接受的商业实践，就像今天仅基于您自己公司控制的系统来定义 SLI 和 SLO 一样。

<!-- English original
I’m going to steal some math here for a moment,<sup><a id="ref-ch23fn27-marker"></a>[29](#ref-ch23fn27)</sup> but over a 30-day window, hitting a 99.99% reliability target means you can miss your SLO for only 4.32 minutes. If you want to hit 99.999%, that drops to 26 seconds.
-->

我将在这里窃取一些数学知识，<sup><a id="ref-ch23fn27-marker"></a>[29](#ref-ch23fn27)</sup> 但在 30 天的窗口中，达到 99.99% 的可靠性目标意味着您只能错过 4.32 分钟的 SLO。如果你想达到 99.999%，下降到 26 秒。

<!-- English original
What this math means is that without shared metrics and alerting, in which you are paying attention to the performance of the clients that are ultimately consuming your service, and any intermediate partners that own those clients and depend on you in order to service them, there is no way for your customers to consistently meet even a four 9s SLO for their own users, even if your system achieves that threshold itself.
-->

这个数学意味着，如果没有共享的指标和告警，你会关注最终消费你服务的客户的表现，以及任何拥有这些客户并依靠你来为他们服务的中间合作伙伴，你的客户甚至无法始终如一地满足四个 9S SLO 对于他们自己的用户，即使您的系统本身达到了该阈值。

<!-- English original
Just the time needed for them to get paged, investigate, file a ticket that pages you, and have you investigate—even without repair time—will blow their error budget for the month. Likely for the entire quarter.
-->

只是他们呼叫值班人员、调查、提交传票提醒您的时间，并让您调查——即使没有维修时间——将破坏他们本月的错误预算。可能整个季度。

<!-- English original
After your own house is in order and you can deliver four 9s or higher, you need to get out ahead of this. Look at your traffic. Talk to your PMs. Figure out who your critical customers are. Integrate and establish cooperation in advance.
-->

在您自己的房子井然有序并且您可以交付四个 9 或更高的房子之后，您需要在此之前离开。看看你的流量。与您的 PMS 交谈。弄清楚你的关键客户是谁。提前整合和建立合作。

<!-- English original
Decide on shared metrics. You can’t have a conversation if you aren’t talking about the same things. Make sure everyone understands what the SLOs really mean, and that the on-call response guarantees make sense with the SLOs. Put shared communication and incident response procedures in place before you have a problem, so you can have the same kinds of response patterns to your critical customers’ issues as you have to the issues of other teams within your organization.
-->

决定共享指标。如果你不谈论同样的事情，你就不能进行对话。确保每个人都了解 SLO 的真正含义，并且值班响应保证对 SLO 有意义。在您遇到问题之前，将共享的通信和事件响应程序放在适当的位置，这样您就可以对关键客户的问题采取与组织内其他团队问题相同的响应模式。

<!-- English original
When I onboard significant external customers, we sit down and look at what they are measuring versus what we are measuring, and at what the system as a whole, both our parts and theirs, needs to deliver to their customers rather than just to them. We determine any changes needed to grow gracefully together, and we roll them out in conjunction.
-->

当我加入重要的外部客户时，我们坐下来看看他们正在测量什么与我们测量的内容，以及整个系统，无论是我们的零件还是他们的，都需要为他们的客户提供服务，而不仅仅是向他们提供服务。我们确定了优雅地一起成长所需的任何变化，我们将它们结合起来推出。

<!-- English original
To do that, we need to commit to immediate alerting without first establishing that the problem is on one end or the other, and we have to provide remote pathways to shared integration testbeds and production canaries. Always, of course, keeping in mind that SRE’s customers must be good partners regardless of whether they are internal or external, and unresolved tech debt and unsustainable operational burdens will result in devolving this kind of unmediated engagement.
-->

为此，我们需要承诺立即告警，而无需首先确定问题是一端还是另一端，我们必须提供共享集成测试平台和生产金丝雀的远程路径。当然，始终牢记 SRE 客户必须是良好的合作伙伴，无论他们是内部还是外部，未解决的技术债务和不可持续的运营负担都会导致这种无中介的参与下去。

<!-- English original
It is <em>not</em> just the Googles and the Amazons that need to think about this sort of thing. As demand for ubiquitous services grows, and more companies build interdependent offerings, we’re going to have to collaborate more with our most valuable customers and partners. The level at which Google CRE<sup><a id="ref-idm45637750543592-marker"></a>[30](#ref-idm45637750543592)</sup> is doing this might be beyond the scope needed today by most organizations, but the ideas are readily applicable to many services.
-->

<em>不是</em> 只有 Google 和亚马逊人需要考虑这类事情。随着对无处不在的服务需求的增长，越来越多的公司建立了相互依赖的产品，我们将不得不与我们最有价值的客户和合作伙伴进行更多合作。Google CRE<sup><a id="ref-idm45637750543592-marker"></a>[30](#ref-idm45637750543592)</sup> 这样做的水平可能超出了大多数组织今天所需的范围，但这些想法很容易适用于许多服务。

<!-- English original
<a id="ref-antipattern_18_fixing_the_ops_team"></a>
-->

<a id="ref-antipattern_18_fixing_the_ops_team"></a>

<!-- English original
## Antipattern 18: Fixing the Ops Team
-->

## 反模式 18：把问题归咎于运维团队

<!-- English original
> <em>Organizations produce the results that they value, not the results their components strive for.</em>
>
> Fixing the Ops Team: The mistaken belief that service delivery can be improved by bringing SREs to do SRE “to” a company, rather than for a company to start doing SRE.
-->

> <em>组织产生他们重视的结果，而不是其组成部分所追求的结果。</em>
>
> 修复 OPS 团队：错误地认为服务交付可以通过让 SRE “对”公司进行 SRE 而不是让一家公司开始做 SRE 来改善。

<!-- English original
This is another of those broad fallacies that people embracing the SRE brand for the first time don’t always initially understand. It’s basically the opposite end of the spectrum from Site Reliability Operations (Antipattern 1) in which the organization thinks that SRE is just a buzzword they can rebrand with and use to try and keep up in the recruiting competition with other companies.
-->

这是人们第一次接受 SRE 品牌的另一个广泛谬误，最初并不总是理解的。这基本上与站点可靠性运营（AntiPattern 1）的范围相反，在该领域，组织认为 SRE 只是一个流行语，他们可以重新命名并用于尝试与其他公司保持招聘竞争的步伐。

<!-- English original
At this end, people think they have an ops problem that is centered in their ops team, and if they just replace those ops engineers with SREs who have the secret sauce, they’ll get the kind of results that Google and Facebook and the like get from their production engineering. But the problem isn’t the ops team, it’s the systemic structure that makes their operations mission impossible to achieve at scale.
-->

在这方面，人们认为他们有一个以运营团队为中心的运营问题，如果他们只是用 SRE 代替那些有秘诀的 SRE 工程师，他们将从他们的生产工程中获得 Google 和 Facebook 之类的结果。但问题不在于运营团队，而是系统结构使他们的运营任务无法大规模实现。

<!-- English original
SRE is not about fixing ops. It isn’t just an ops methodology. Successful SRE requires fundamentally reordering how the entire company or institution conducts business: how priorities are set; how planning is conducted; how decisions are made; how systems are designed and built; and how teams interact with one another.
-->

SRE 不是关于修复操作。它不仅仅是一种操作方法。成功的 SRE 需要从根本上重新排列整个公司或机构开展业务的方式：如何确定优先级；如何进行规划；如何做出决定；如何设计和构建系统；以及团队如何相互互动。

<!-- English original
SRE is a particular formula for doing “DevOps” in a way that is organizationally more efficient and sustainable, and more focused on production service quality. It’s not just a job or a team. It’s a company-wide cultural shift to get away from gatekeepers, shadow operational costs, and institutionalized toil, and to create a healthy feedback system for balancing the allocation of engineering resources more effectively and with reduced conflict.
-->

SRE 是一种特定的公式，可以在组织上更高效、更可持续，更注重生产服务质量来进行“DevOps”。这不仅仅是一份工作或一个团队。这是一种公司范围内的文化转变，以摆脱看门人、影子运营成本和制度化的琐碎事务，并创建一个健康的反馈系统，以更有效地平衡工程资源的分配，并减少冲突。

<!-- English original
At the core of it is the commitment to appropriately scoped reliability as a core feature of any systems the organization creates or relies upon; to relentlessly winnowing out operational toil, delay, and human error through process and software engineering; and to shared responsibility for outcomes.
-->

它的核心是致力于将可靠性作为组织创建或依赖的任何系统的核心特征。通过流程和软件工程无情地筛选出运营的琐碎事务、延迟和人为错误；并对结果分担责任。

<!-- English original
As with Lean and DevOps, both of which SRE ideally has many characteristics in common, it is an ongoing process that requires dedicated attention not just from the expert team responsible for coordinating the efforts, but also from all the other business units upon which the value stream depends.
-->

与精益和 DevOps 一样，这两者都理想地具有许多共同特征，它是一个持续的过程，不仅需要负责协调工作的专家团队的关注，还需要负责协调工作的所有其他业务部门的关注。

<!-- English original
Thus, absent commitment from the very top of the organization<sup><a id="ref-ch23fn28-marker"></a>[31](#ref-ch23fn28)</sup> to driving this model, your ability to realize the benefits will be limited. You can still make substantial improvements in your team processes and systems. With enough grassroots support from other teams, you might even end up with a fairly functional DevOps model.
-->

因此，如果没有组织最高层<sup><a id="ref-ch23fn28-marker"></a>[31](#ref-ch23fn28)</sup> 对推动这种模式的承诺，您实现收益的能力将受到限制。您仍然可以在团队流程和系统中进行实质性改进。有了其他团队的足够基层支持，您甚至可能会得到一个相当实用的 DevOps 模型。

<!-- English original
But if you want to reliably create virtuous cycles of productivity through prioritizing engineering over toil, even at the potential cost of an SLO shortfall now and then; to establish well-aligned priorities across the organization that won’t be repeatedly abandoned or regularly mired in the <em>conflict du jour</em>; to create and safeguard the sustainable work balance and systems needed to attract and retain top talent then; the further up the organization that understanding and buy-in to SRE principles goes, the closer you will come to realizing your goals. Do whatever work you must in order to make certain the entire organization subscribes to the same strategy.
-->

但是，如果您想通过优先考虑工程而不是琐碎事务来创造生产力的良性循环，即使不时 SLO 短缺的潜在成本；在整个组织中建立一致的优先事项，这些优先事项不会在 <em>Conflict du Jour</em> 中反复放弃或定期陷入困境；创造和保护当时吸引和留住顶尖人才所需的可持续工作平衡和系统；了解和支持 SRE 原则的组织越深入，您就越接近实现目标。做任何你必须做的工作，以确保整个组织都订阅相同的策略。

<!-- English original
<a id="ref-socomma_thatapostrophes_itcomma_thenquest"></a>
-->

<a id="ref-socomma_thatapostrophes_itcomma_thenquest"></a>

<!-- English original
## So, That’s It, Then?
-->

## 那么，就这样吧？

<!-- English original
> <em>That’s all of them? We’ve got it all figured out?</em>
>
> So, what does this all mean? What do we do with this information, with these hard-won lessons in unintended consequences? Just a handful of little dead ends to watch for, and as long as we avoid these we’ll never have a problem, right?
-->

> <em>这就是他们的全部？我们都搞清楚了吗？</em>
>
> 那么，这一切是什么意思呢？我们如何处理这些信息，这些来之不易的教训，这些来之不易的教训？只有少数小死点需要注意，只要我们避免这些，我们就永远不会有问题，对吧？

<!-- English original
Sadly, not. Because each unhappy technology or business is unhappy in its own way, and because I haven’t been around to see even more than a fraction of them, we have to expect this list to keep growing and changing as the industry does.
-->

可悲的是，不是。因为每一个不愉快的技术或业务都以自己的方式不愉快，而且因为我没有看到他们中的一小部分，所以我们必须期望这份清单会随着行业的发展而不断增长和变化。

<!-- English original
The important thing here is the process—the most fundamentally SRE process—of continuing to look at the places we and our peers have run into trouble, and then not only creating learning opportunities for our own organizations, but turning those catalogs of failure into stories that we can share across the industry as well.
-->

这里最重要的是过程——最根本的 SRE 过程——继续关注我们和同行遇到麻烦的地方，然后不仅为我们自己的组织创造学习机会，而且将这些失败的目录转化为我们可以在整个行业中分享的故事。

<!-- English original
In fact, I think the time might even be ripe for an antipattern repository where peers can share, discuss, and categorize potential new patterns or variations. If you have one that we’ve left out, we definitely want to hear from you before we stub our own toes on it. So @BlakeBisset me on Twitter, #SREantipatterns. Even if we do not find anything new, at least we might perhaps find the conversation very pleasant?
-->

事实上，我认为一个反模式存储库的时机可能已经成熟，同行可以在其中共享、讨论和分类潜在的新模式或变体。如果您有一个我们遗漏的，我们绝对希望在我们将自己的脚趾踩在上面之前收到您的来信。所以@blakebisset 我在 Twitter 上，#sreantipatterns。即使我们没有发现任何新东西，至少我们可能会觉得谈话非常愉快？

<!-- English original
Spes non consilium est!<sup><a id="ref-ch23fn29-marker"></a>[32](#ref-ch23fn29)</sup><a id="ref-idm45637750508584"></a><a id="ref-idm45637750502824"></a>
-->

SPES 非 Consilium EST！<sup><a id="ref-ch23fn29-marker"></a>[32](#ref-ch23fn29)</sup><a id="ref-idm45637750508584"></a><a id="ref-idm45637750502824"></a>

<!-- English original
<a id="ref-idm45637750516936"></a>
-->

<a id="ref-idm45637750516936"></a>

<!-- English original
## Contributor Bio
-->

## 贡献者经历

<!-- English original
Blake Bisset got his first legal tech job at 16. He did three startups (one biochem, one pharma, and this one time a bunch of kids were sitting around wondering why they couldn’t watch movies on the internet) before becoming an SRM at YouTube and Chrome, where his happiest accomplishment was holding the go/bestpostmortem link at Google for multiple years. He currently serves on the USENIX SRECon program committee and as Head of Reliability Engineering at Dropbox.
-->

Blake Bisset在 16 岁时获得了他的第一份合法技术工作。他在 YouTube 和 Chrome 成为 SRM 之前，做了三家初创公司（一个生物化学，一家制药公司，还有一次一群孩子坐在周围想知道为什么他们不能在互联网上看电影） 成就一直在 Google 持有 GO/BestPostMortem 链接多年。他目前在 USENIX SRECON 计划委员会任职，并在 Dropbox 担任可靠性工程主管。

<!-- English original
## Notes
-->

## 注释

<!-- English original
<a id="ref-ch23fn1"></a><sup>[1](#ref-ch23fn1-marker)</sup> Perhaps not even as reliably as plants! See this [article about Hagai Shemesh and Alex Kacelnik](https://www.nytimes.com/2016/07/01/science/pea-plants-risk-assessment.html) and the accompanying link to a [Society for Risk Analysis article](http://sds.hss.cmu.edu/risk/articles/WhyStudyRiskPercep.pdf).
-->

<a id="ref-ch23fn1"></a><sup>[1](#ref-ch23fn1-marker)</sup> 也许甚至不如植物可靠！请参阅这篇 [文章关于 Hagai Shemesh 和 Alex Kacelnik](https://www.nytimes.com/2016/07/01/science/pea-plants-risk-assessment.html) 以及与 [风险分析社会文章](http://sds.hss.cmu.edu/risk/articles/WhyStudyRiskPercep.pdf) 的相关链接。

<!-- English original
<a id="ref-ch23fn2"></a><sup>[2](#ref-ch23fn2-marker)</sup> For a great reading list on risk perception, check out [Bruce Schneier’s bibliography for his Psychology of Security essay](https://www.schneier.com/essays/archives/2008/01/the_psychology_of_se.html).
-->

<a id="ref-ch23fn2"></a><sup>[2](#ref-ch23fn2-marker)</sup> 有关风险感知的重要阅读清单，请查看 [Bruce Schneier 的安全心理学论文书目](https://www.schneier.com/essays/archives/2008/01/the_psychology_of_se.html)。

<!-- English original
<a id="ref-ch23fn3"></a><sup>[3](#ref-ch23fn3-marker)</sup> As long as it’s someone else’s. Including sufficiently-long-enough-in-the-past-you, because, let’s admit it, in the immortal words of Bugs Bunny: “What a maroon!”
-->

<a id="ref-ch23fn3"></a><sup>[3](#ref-ch23fn3-marker)</sup> 只要是别人的。包括足够长的过去你，因为，让我们承认，用 Bugs Bunny 的不朽话语：“真是个栗色！”

<!-- English original
<a id="ref-ch23fn4"></a><sup>[4](#ref-ch23fn4-marker)</sup> Well, you can, of course. Minus the magic part. But it isn’t going to end up any better than your existing system. This does not seem to stop people from taking this approach time and again. And then giving talks about it. All of which seem to end right at the point of the rebranding, as though that were “Mission Accomplished!” in and of itself without actually effecting measurable changes in reliability.
-->

<a id="ref-ch23fn4"></a><sup>[4](#ref-ch23fn4-marker)</sup> 嗯，当然可以。减去魔法部分。但它不会比您现有的系统更好。这似乎并没有阻止人们一次又一次地采取这种方法。然后谈论它。所有这些似乎在品牌重塑时就结束了，就好像那是“完成任务！” 本身并没有实际影响可靠性的可衡量变化。

<!-- English original
<a id="ref-ch23fn5"></a><sup>[5](#ref-ch23fn5-marker)</sup> [Decreased Productivity](https://onlinelibrary.wiley.com/doi/10.1002/9781119992592.ch6); [Decreased Well Being](http://www.jstor.org/stable/255498); [Increased Sick Days](https://www.ncbi.nlm.nih.gov/pubmed/21528171); [2014 New Yorker review of literature](https://www.newyorker.com/business/currency/the-open-office-trap); [Memory performs better if we have our own consistent space](http://www.bbc.com/capital/story/20170105-open-offices-are-damaging-our-memories); [Effects of interruption on engineer productivity](http://blog.ninlabs.com/2013/01/programmer-interrupted/).
-->

<a id="ref-ch23fn5"></a><sup>[5](#ref-ch23fn5-marker)</sup> [生产力下降](https://onlinelibrary.wiley.com/doi/10.1002/9781119992592.ch6)；[健康下降](http://www.jstor.org/stable/255498)；[增加病假日](https://www.ncbi.nlm.nih.gov/pubmed/21528171)；[2014 《纽约客文学评论》](https://www.newyorker.com/business/currency/the-open-office-trap)；[如果我们有自己的一致空间，记忆效果会更好](http://www.bbc.com/capital/story/20170105-open-offices-are-damaging-our-memories)；[中断对工程师生产力的影响](http://blog.ninlabs.com/2013/01/programmer-interrupted/)。

<!-- English original
<a id="ref-ch23fn6"></a><sup>[6](#ref-ch23fn6-marker)</sup> Anything’s better than endless tables with no visual or auditory separation, and [even cubes can be cool.](https://www.hermanmiller.co.uk/research/research-summaries/forward-thinking-why-the-ideas-from-the-man-who-invented-cubicles-still-make-sense.html)
-->

<a id="ref-ch23fn6"></a><sup>[6](#ref-ch23fn6-marker)</sup> 任何东西都比没有视觉或听觉分离的无尽桌子更好，而且 [即使是立方体也可以很酷。](https://www.hermanmiller.co.uk/research/research-summaries/forward-thinking-why-the-ideas-from-the-man-who-invented-cubicles-still-make-sense.html)

<!-- English original
<a id="ref-ch23fn7"></a><sup>[7](#ref-ch23fn7-marker)</sup> 1. Observe the situation. 2. State the problem. 3. Hypothesize the cause/solution. 4. Test the solution.
-->

<a id="ref-ch23fn7"></a><sup>[7](#ref-ch23fn7-marker)</sup> 1. 观察情况。2. 陈述问题。3. 假设原因/解决方案。4. 测试解决方案。

<!-- English original
<a id="ref-idm45637750716920"></a><sup>[8](#ref-idm45637750716920-marker)</sup> [Wikipedia entry on Incident Command System](https://en.wikipedia.org/wiki/Incident_Command_System).
-->

<a id="ref-idm45637750716920"></a><sup>[8](#ref-idm45637750716920-marker)</sup> [事件指挥系统的维基百科条目](https://en.wikipedia.org/wiki/Incident_Command_System)。

<!-- English original
<a id="ref-idm45637750729880"></a><sup>[9](#ref-idm45637750729880-marker)</sup> pagerduty incident response [“Being On-Call”](https://response.pagerduty.com/) and [“Incident management at Google — adventures in SRE-land”](https://cloudplatform.googleblog.com/2017/02/Incident-management-at-Google-adventures-in-SRE-land.html) by Paul Newson.
-->

<a id="ref-idm45637750729880"></a><sup>[9](#ref-idm45637750729880-marker)</sup> PagerDuty 事件响应 [“被呼叫”](https://response.pagerduty.com/) 和 [“Google 事件管理——SRE-Land 历险记”](https://cloudplatform.googleblog.com/2017/02/Incident-management-at-Google-adventures-in-SRE-land.html)，Paul Newson。

<!-- English original
<a id="ref-ch23fn8"></a><sup>[10](#ref-ch23fn8-marker)</sup> Assuming the human is even available to interview afterward, which in a severe accident is not always the case, the disturbing evidence of the past few decades is that many of the things we remember never actually took place: [“The movie that doesn’t exist and the Redditors who think it does”](https://www.newstatesman.com/science-tech/internet/2016/12/movie-doesn-t-exist-and-redditors-who-think-it-does) by Amelia Tait and [“Why Science Tells Us Not to Rely on Eyewitness Accounts”](https://www.scientificamerican.com/article/do-the-eyes-have-it/) by Hal Arkowitz and Scott O. Lilienfeld
-->

<a id="ref-ch23fn8"></a><sup>[10](#ref-ch23fn8-marker)</sup> 假设人类甚至可以在之后接受采访，这在严重的事故中并非总是如此，过去几十年令人不安的证据是，我们记得的许多事情从未真正发生过：[“不存在的电影和认为它的 Redditors 做”](https://www.newstatesman.com/science-tech/internet/2016/12/movie-doesn-t-exist-and-redditors-who-think-it-does) Amelia Tait 和 [“为什么科学告诉我们不要依赖目击者的描述”](https://www.scientificamerican.com/article/do-the-eyes-have-it/) 作者：Hal Arkowitz 和 Scott O. Lilienfeld

<!-- English original
<a id="ref-ch23fn9"></a><sup>[11](#ref-ch23fn9-marker)</sup> Most of my theory in this area comes from Allspaw’s writings and from the cross-disciplinary sources to which they have introduced so many production engineers. For a more detailed discussion of this topic, see John Allspaw’s “[The Infinite Hows](https://www.oreilly.com/ideas/the-infinite-hows)” and Woods/Dekker/Cook/Johannesen/Sarter’s [<em>Behind Human Error</em>](https://www.amazon.com/Behind-Human-Error-David-Woods/dp/0754678342).<a id="ref-idm45637750710904"></a>
-->

<a id="ref-ch23fn9"></a><sup>[11](#ref-ch23fn9-marker)</sup> 我在这方面的大部分理论都来自 Allspaw 的著作和他们引入了如此多生产工程师的跨学科资源。有关此主题的更详细讨论，请参阅 John Allspaw 的“[无限方式](https://www.oreilly.com/ideas/the-infinite-hows)”和 Woods/Dekker/Cook/Johannesen/Sarter 的 [<em>错误</em>](https://www.amazon.com/Behind-Human-Error-David-Woods/dp/0754678342)。<a id="ref-idm45637750710904"></a>

<!-- English original
<a id="ref-ch23fn10"></a><sup>[12](#ref-ch23fn10-marker)</sup> Artificial intelligence does not count as a colleague. Yet.
-->

<a id="ref-ch23fn10"></a><sup>[12](#ref-ch23fn10-marker)</sup> 人工智能不算作同事。然而。

<!-- English original
<a id="ref-ch23fn11"></a><sup>[13](#ref-ch23fn11-marker)</sup> High-value examples courtesy of my ranting partner Jonah Horowitz, who also contributed to this book.
-->

<a id="ref-ch23fn11"></a><sup>[13](#ref-ch23fn11-marker)</sup> 高价值的例子由我的咆哮搭档 Jonah Horowitz 提供，他也为这本书做出了贡献。

<!-- English original
<a id="ref-ch23fn12"></a><sup>[14](#ref-ch23fn12-marker)</sup> Except, hopefully, compensation. :-)
-->

<a id="ref-ch23fn12"></a><sup>[14](#ref-ch23fn12-marker)</sup> 除了，希望补偿。:-)

<!-- English original
<a id="ref-ch23fn13"></a><sup>[15](#ref-ch23fn13-marker)</sup> Thank you, Randy Bias.
-->

<a id="ref-ch23fn13"></a><sup>[15](#ref-ch23fn13-marker)</sup> 谢谢你，Randy Bias。

<!-- English original
<a id="ref-ch23fn14"></a><sup>[16](#ref-ch23fn14-marker)</sup> Thank you, Bernard Golden.
-->

<a id="ref-ch23fn14"></a><sup>[16](#ref-ch23fn14-marker)</sup> 谢谢你，Bernard Golden。

<!-- English original
<a id="ref-ch23fn15"></a><sup>[17](#ref-ch23fn15-marker)</sup> Except, of course, where they aren’t.
-->

<a id="ref-ch23fn15"></a><sup>[17](#ref-ch23fn15-marker)</sup> 当然，除了他们不在的地方。

<!-- English original
<a id="ref-ch23fn16"></a><sup>[18](#ref-ch23fn16-marker)</sup> Leading to the inevitable addition “Poultry &lt; Insects.” Or whatever slightly less bug-related mascot we eventually land on FaaS offerings like Lambda, GCF, Azure Functions, and OpenWhisk. Protozoa perhaps?
-->

<a id="ref-ch23fn16"></a><sup>[18](#ref-ch23fn16-marker)</sup> 导致不可避免的添加“家禽&lt;昆虫”。或者我们最终会登陆 Lambda、GCF、Azure 函数和 OpenWhisk 等 FaaS 产品。也许是原生动物？

<!-- English original
<a id="ref-ch23fn17"></a><sup>[19](#ref-ch23fn17-marker)</sup> Which given how much shorter the reign of each successive paradigm in the Mainframe > Commoditization > Virtualization > Containerization timeline has been—and how much less mature when production services began shifting to it—should be approximately 8:45 AM next Tuesday.
-->

<a id="ref-ch23fn17"></a><sup>[19](#ref-ch23fn17-marker)</sup> 鉴于大型机 > 商品化 > 虚拟化 > 容器化时间线中每个连续范式的统治要短得多，以及生产服务开始转移到它的成熟程度如何 - 应该在下周二上午 8 点 45 分左右。

<!-- English original
<a id="ref-ch23fn18"></a><sup>[20](#ref-ch23fn18-marker)</sup> Error budgets have been covered extensively in O’Reilly’s first SRE handbook as well as in an inordinate number of conference talks (of which I am perhaps guilty of having given an inordinate percentage). If you don’t know about them already, find the book or one of the many videos, and prosper.
-->

<a id="ref-ch23fn18"></a><sup>[20](#ref-ch23fn18-marker)</sup> O'Reilly 的第一本 SRE 手册以及过多的会议谈话中广泛涵盖了错误预算（我可能犯了过多的百分比而感到内疚）。如果您还不了解它们，请找到这本书或众多视频之一，然后繁荣昌盛。

<!-- English original
<a id="ref-ch23fn19"></a><sup>[21](#ref-ch23fn19-marker)</sup> Forsgren, Nicole, Jez Humble, and Gene Kim. (2018). <em>Accelerate: The Science of Lean Software and DevOps</em>. Portland, OR: IT Revolution Press.
-->

<a id="ref-ch23fn19"></a><sup>[21](#ref-ch23fn19-marker)</sup> Forsgren、Nicole、Jez Humble 和 Gene Kim。（2018）。<em>加速：精益软件和 DevOps 的科学</em>。俄勒冈州波特兰市：IT 革命出版社。

<!-- English original
<a id="ref-ch23fn20"></a><sup>[22](#ref-ch23fn20-marker)</sup> Hypothetically. Nothing like this has ever actually happened to anyone I know who wasn’t using SRE supported frameworks at any major internet company.
-->

<a id="ref-ch23fn20"></a><sup>[22](#ref-ch23fn20-marker)</sup> 假设。在任何大型互联网公司都没有使用 SRE 支持的框架的任何人中，没有真正发生过这样的事情。

<!-- English original
<a id="ref-ch23fn21"></a><sup>[23](#ref-ch23fn21-marker)</sup> Forsgren, Nicole, Jez Humble, and Gene Kim. (2018). <em>Accelerate: The Science of Lean Software and DevOps</em>. Portland, OR: IT Revolution Press.
-->

<a id="ref-ch23fn21"></a><sup>[23](#ref-ch23fn21-marker)</sup> Forsgren、Nicole、Jez Humble 和 Gene Kim。（2018）。<em>加速：精益软件和 DevOps 的科学</em>。俄勒冈州波特兰市：IT 革命出版社。

<!-- English original
<a id="ref-ch23fn22"></a><sup>[24](#ref-ch23fn22-marker)</sup> Thanks to Maggie Nelson and Serving Platform for being more awesome than a box of carrot cupcakes.
-->

<a id="ref-ch23fn22"></a><sup>[24](#ref-ch23fn22-marker)</sup> 感谢 Maggie Nelson 和 Service Platform 比一盒胡萝卜纸杯蛋糕更棒。

<!-- English original
<a id="ref-ch23fn23"></a><sup>[25](#ref-ch23fn23-marker)</sup> Amusingly, any sufficiently large carrot is also functionally a stick.
-->

<a id="ref-ch23fn23"></a><sup>[25](#ref-ch23fn23-marker)</sup> 有趣的是，任何足够大的胡萝卜在功能上也是一根棍子。

<!-- English original
<a id="ref-ch23fn24"></a><sup>[26](#ref-ch23fn24-marker)</sup> Seattle was a pioneer in cardiac response as well as cloud computing, so these dates might not match up exactly with what you know from your own history, but the gist is probably the same: [<em>https://en.wikipedia.org/wiki/History_of_cardiopulmonary_resuscitation</em>](https://en.wikipedia.org/wiki/History_of_cardiopulmonary_resuscitation).
-->

<a id="ref-ch23fn24"></a><sup>[26](#ref-ch23fn24-marker)</sup> 西雅图是心脏反应和云计算的先驱，因此这些日期可能与您自己的历史所知道的不完全匹配，但要点可能相同：[<em>https://en.wikipedia.org/wiki/History_of_cardiopulmonary_resuscitation</em>](https://en.wikipedia.org/wiki/History_of_cardiopulmonary_resuscitation)。

<!-- English original
<a id="ref-ch23fn25"></a><sup>[27](#ref-ch23fn25-marker)</sup> I’ve dealt with both systems before, but it’s been so long I would never have thought to call this out to people if <a id="ref-idm45637750557464"></a>Mark Schwartz hadn’t made a point about it after coming back to Amazon following his stint in government.
-->

<a id="ref-ch23fn25"></a><sup>[27](#ref-ch23fn25-marker)</sup> 我以前处理过这两个系统，但如果 <a id="ref-idm45637750557464"></a> Mark Schwartz 在政府任职后回到亚马逊后没有提出任何观点，我再也想不到将这一点提及到人们身上。

<!-- English original
<a id="ref-ch23fn26"></a><sup>[28](#ref-ch23fn26-marker)</sup> See [Conway’s Law](https://en.wikipedia.org/wiki/Conway's_law).
-->

<a id="ref-ch23fn26"></a><sup>[28](#ref-ch23fn26-marker)</sup> 参见 [Conway 定律](https://en.wikipedia.org/wiki/Conway's_law)。

<!-- English original
<a id="ref-ch23fn27"></a><sup>[29](#ref-ch23fn27-marker)</sup> Dave Rensin did a great presentation laying out all the technical principles behind this calculation at SRECon Americas in 2017. If you haven’t seen it, go check out the [recording and slides](https://www.usenix.org/conference/srecon17americas/program/presentation/rensin).
-->

<a id="ref-ch23fn27"></a><sup>[29](#ref-ch23fn27-marker)</sup> Dave Rensin 在 2017 年的 SRECON Americas 上做了一个很好的演示，列出了这项计算背后的所有技术原理。如果您还没有看过它，请查看 [记录和幻灯片](https://www.usenix.org/conference/srecon17americas/program/presentation/rensin)。

<!-- English original
<a id="ref-idm45637750543592"></a><sup>[30](#ref-idm45637750543592-marker)</sup> Dave Rensin, [“Introducing Google Customer Reliability Engineering”](https://cloudplatform.googleblog.com/2016/10/introducing-a-new-era-of-customer-support-Google-Customer-Reliability-Engineering.html).
-->

<a id="ref-idm45637750543592"></a><sup>[30](#ref-idm45637750543592-marker)</sup> Dave Rensin，[“介绍 Google 客户可靠性工程”](https://cloudplatform.googleblog.com/2016/10/introducing-a-new-era-of-customer-support-Google-Customer-Reliability-Engineering.html)。

<!-- English original
<a id="ref-ch23fn28"></a><sup>[31](#ref-ch23fn28-marker)</sup> CEO is best, C-level is decent. At the least, the heads of your product development and production engineering teams should agree on budget, staffing, on-call, toil, change control, and epic schwag.
-->

<a id="ref-ch23fn28"></a><sup>[31](#ref-ch23fn28-marker)</sup> CEO 是最好的，C 级是体面的。至少，您的产品开发和生产工程团队的负责人应该就预算、人员配备、值班、琐碎事务、变更控制和 Epic Schwag 达成一致。

<!-- English original
<a id="ref-ch23fn29"></a><sup>[32](#ref-ch23fn29-marker)</sup> Hope is not a strategy!
-->

<a id="ref-ch23fn29"></a><sup>[32](#ref-ch23fn29-marker)</sup> 希望不是策略！
