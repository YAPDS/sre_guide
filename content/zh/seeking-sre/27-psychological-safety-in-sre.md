{
  "title": "第 27 章　SRE 中的心理安全感",
  "heading": "第 27 章　SRE 中的心理安全感",
  "weight": 36,
  "translationKey": "seeking-sre/27-psychological-safety-in-sre",
  "source": "https://learning.oreilly.com/library/view/seeking-sre/9781491978856/ch27.html",
  "previous": "27-00-part-iv-the-human-side-of-sre",
  "following": "28-sre-cognitive-work"
}

> **机器翻译**：本页为机器翻译初稿，部分内容已校订。

<!-- English original
# Chapter 27. Psychological Safety in SRE
-->

<!-- English original
<a id="ref-psychological_safety_in_sre"></a>
-->

<a id="ref-psychological_safety_in_sre"></a>

<!-- English original
<em>John Looney, Facebook (formerly Google)</em>
-->

<em>John Looney，Facebook（前身为 Google）</em>

<!-- English original
> This work was previously published in [Intercom](https://blog.intercom.com/psychological-safety/) and in <em>;login:</em> magazine before being reworked specifically for an SRE audience.
-->

> 这项工作之前曾在 [Intercom](https://blog.intercom.com/psychological-safety/) 和 <em>;Login:</em> 杂志上发表过，然后专门为 SRE 受众进行了改造。

<!-- English original
<a id="ref-primary_indicator_of_a_successful_team"></a>
-->

<a id="ref-primary_indicator_of_a_successful_team"></a>

<!-- English original
## The Primary Indicator of a Successful Team
-->

## 成功团队的先行指标

<!-- English original
<a id="ref-ch27.html0"></a><a id="ref-ch27.html1"></a><a id="ref-ch27.html2"></a><a id="ref-ch27.html3"></a>When I worked for Google as an SRE, I was lucky enough to travel around the world with a group called “Team Development.” Our mission was to design and deliver team-building courses to teams who wanted to work better together. Our work was based on research later published as [Project Aristotle](https://rework.withgoogle.com/blog/five-keys-to-a-successful-google-team/). It found that the primary indicator of a successful team wasn’t tenure, seniority, or salary levels, but psychological safety.
-->

<a id="ref-ch27.html0"></a><a id="ref-ch27.html1"></a><a id="ref-ch27.html2"></a><a id="ref-ch27.html3"></a>当我在 Google 作为 SRE 工作时，我很幸运能够与一个名为“团队发展”的团体一起环游世界。我们的使命是为希望一起更好地合作的团队设计和提供团队建设课程。我们的工作是基于后来发表为 [亚里士多德项目](https://rework.withgoogle.com/blog/five-keys-to-a-successful-google-team/)的研究。结果发现，成功团队的主要指标不是任期、资历或薪水水平，而是心理安全。

<!-- English original
Think of a team you work with closely. How strongly do you agree with these five statements?
-->

想想一个与你密切合作的团队。您对这五个陈述有多认同？

<!-- English original
1. If I take a chance and screw up, it will be held against me.
2. Our team has a strong sense of culture, and it’s difficult for new people to join.
3. My team is slow to offer help to people who are struggling.
4. Using my unique skills and talents comes second to the objectives of the team.
5. It’s uncomfortable to have open honest conversations about our team’s sensitive issues.
-->

1. 如果我抓住机会并搞砸了，它将对我不利。
2. 我们的团队有很强的文化意识，新人很难加入。
3. 我的团队为正在苦苦挣扎的人提供帮助的速度很慢。
4. 使用我独特的技能和才能是团队目标的第二个。
5. 对我们团队的敏感问题进行公开诚实的对话是不舒服的。

<!-- English original
Teams that score high on questions like these can be deemed to be “unsafe.” Unsafe to innovate, unsafe to resolve conflict, unsafe to admit they need help. Unsafe teams can deliver for short periods of time, provided they can focus on goals and ignore interpersonal problems. Eventually, unsafe teams will underperform or shatter because they resist change.
-->

在这些问题上得分高的团队可以被认为是“不安全的”。创新不安全，解决冲突不安全，承认他们需要帮助不安全。不安全的团队可以在短时间内交付，前提是他们可以专注于目标而忽略人际关系问题。最终，不安全的团队会表现不佳或破碎，因为他们抵制变革。

<!-- English original
Let me highlight the impact an unsafe team can have on an individual, as seen through the eyes of an imaginary, capable, and enthusiastic new college graduate.
-->

让我强调一个不安全的团队对个人的影响，正如一个想象中、有能力和热情的新大学毕业生的眼睛所看到的那样。

<!-- English original
This imaginary graduate—we’ll call her Karen—read about a low-level locking optimization for distributed databases and realized it applied to the service for which her team was on call. Test results showed a 15% CPU saving! She excitedly rolled it out to production. Changes to the database configuration file didn’t go through the usual code-review process, and, unfortunately, it caused a hard-lock-up of the database. There was a brief but total website outage. Thankfully, her more experienced colleagues spotted the problem and rolled back the change within 10 minutes. Being professionals, the incident was discussed at the weekly postmortem meeting.
-->

这位想象中的毕业生——我们称她为凯伦——阅读了分布式数据库的低级锁定优化，并意识到它适用于她的团队所使用的服务。测试结果显示 CPU 节省了 15%！她兴奋地将其推广到生产中。对数据库配置文件的更改没有经过通常的代码审查过程，不幸的是，它导致了数据库的硬锁定。有一个短暂但完全的网站中断。值得庆幸的是，她更有经验的同事发现了这个问题，并在 10 分钟内将变化推回了方向。作为专业人士，该事件在每周事后复盘会议上进行了讨论。

<!-- English original
<strong>1. “If I take a chance, and screw up, it will be held against me”</strong>
-->

<strong>1.“如果我抓住机会，搞砸了，它将对我不利”</strong>

<!-- English original
At the meeting, the engineering director asserted that causing downtime by chasing small optimizations was unacceptable. Karen was described as “irresponsible” in front of the team. The team suggested ways to ensure that it wouldn’t happen again. Unlike Karen, the director soon forgot about this interaction.
-->

在会议上，工程总监断言，通过追逐小优化导致停机是不可接受的。凯伦在球队面前被描述为“不负责任”。该团队提出了确保它不会再次发生的方法。与凯伦不同，导演很快就忘记了这种互动。

<!-- English original
Karen would never try to innovate without explicit permission again.
-->

未经明确许可，凯伦永远不会尝试创新。

<!-- English original
<strong>2. “Our team has a strong sense of culture, and it’s hard for new people to join”</strong>
-->

<strong>2.“我们的团队有很强的文化意识，新人很难加入”</strong>

<!-- English original
The impact on Karen was magnified because no one stood up for her. No one pointed out the lack of code reviews on the database configuration. No one highlighted the difference between one irresponsible act and labeling someone as irresponsible. The team was proud of its system’s reliability, so defending its reputation was more important than defending a new hire.
-->

对凯伦的影响被放大了，因为没有人为她挺身而出。没有人指出数据库配置上缺乏代码审查。没有人强调一种不负责任的行为与将某人标记为不负责任之间的区别。该团队为其系统的可靠性感到自豪，因此捍卫其声誉比捍卫新员工更重要。

<!-- English original
Karen learned that her team, and her manager, didn’t have her back.
-->

凯伦了解到她的团队和她的经理没有支持她。

<!-- English original
<strong>3. “My team is slow to offer help to people who are struggling”</strong>
-->

<strong>3.“我的团队为正在苦苦挣扎的人提供帮助的速度很慢”</strong>

<!-- English original
Karen was new to being on call for a “production” system, so she had no formal training in incident management, production hygiene, or troubleshooting distributed systems. Her team was mostly made up of people with decades of experience who never needed training or new-hire documentation. They didn’t need playbooks. There were no signals that it was OK for a new graduate to spend time learning these skills. There were certainly no explicit offers of help, other than an initial whiteboarding session that seemed to spend more time on how it used to work than it did today.
-->

Karen 是“生产”系统的值班新手，因此她没有在事件管理、生产卫生或分布式系统故障排查方面接受过正式培训。她的团队主要由拥有数十年经验的人组成，他们不需要培训或新员工文件。他们不需要剧本。没有迹象表明新毕业生可以花时间学习这些技能。当然，除了最初的白板会议似乎花费了更多的时间在它过去的工作方式上，当然没有明确的帮助。

<!-- English original
Karen was terrified of being left with the pager. She didn’t understand how she passed the hiring process and frequently wondered why she hadn’t been fired yet. We call this [impostor syndrome](https://en.wikipedia.org/wiki/Impostor_syndrome).
-->

凯伦很害怕被传呼机留下。她不明白她是如何通过招聘过程的，经常想知道为什么她还没有被解雇。我们称之为 [冒名顶替综合征](https://en.wikipedia.org/wiki/Impostor_syndrome)。

<!-- English original
<strong>4. “Using my unique skills and talents comes second to the goals of the team”</strong>
-->

<strong>4.“运用我独特的技能和才能，仅次于团队的目标”</strong>

<!-- English original
Karen’s background was in algorithms, data structures, and distributed computing. She realized the existing system had design flaws and could never handle load spikes. The team had always blamed the customers for going over its contracted rates, which is like a parent blaming their infant for eating dirt. Karen rightly expected that her nonoperations background would have been a benefit to the team. It’s not always clear whether a problem will require understanding a database schema, Ruby debugging, C++ performance understanding, product knowledge, or people skills.
-->

Karen 的背景是算法、数据结构和分布式计算。她意识到现有系统有设计缺陷，永远无法处理负载尖峰。该团队一直指责顾客检查其收缩费率，这就像父母指责他们的婴儿吃污垢一样。凯伦正确地预计她的非运营背景会对团队产生好处。问题是否需要理解数据库模式、Ruby 调试、C++ 性能理解、产品知识或人际交往能力并不总是很清楚。

<!-- English original
Karen proposed a new design based on technology she’d used during her internship. Her coworkers were unfamiliar with the new technology and immediately considered it too risky. Karen dropped her proposal without discussion. She wanted to write code and build systems, not have pointless arguments.
-->

凯伦提出了一种基于她在实习期间使用的技术的新设计。她的同事不熟悉这项新技术，并立即认为它风险太大。凯伦没有讨论就放弃了她的提议。她想编写代码和构建系统，没有毫无意义的论据。

<!-- English original
<strong>5. “It’s uncomfortable to have open, honest conversations about our team’s sensitive issues”</strong>
-->

<strong>5. “对我们团队的敏感问题进行公开、诚实的对话会很不舒服”</strong>

<!-- English original
When a large customer traffic spike caused the product to be unavailable for a number of hours, the CEO demanded a meeting with the operations team. Many details were discussed, and Karen explained that the existing design meant it could never deal with such spikes, and then she mentioned her design. Her director reminded her that her design had already been turned down at an Engineering Review, and then he promised the CEO they could improve the existing design.
-->

当大量客户流量激增导致产品在数小时内无法使用时，首席执行官要求与运营团队会面。讨论了许多细节，凯伦解释说，现有的设计意味着它永远无法处理这样的尖峰，然后她提到了她的设计。她的导演提醒她，她的设计已经在工程审查中被拒绝了，然后他向首席执行官保证他们可以改进现有的设计。

<!-- English original
Karen discussed the meeting with one of her teammates afterward. She expressed dismay that the director couldn’t see that his design was the root cause of their problems. The teammate shrugged and pointed out that the team had delivered a really good service for the past five years and thus had no interest in arguing about alternate designs with the director.
-->

凯伦后来与她的一位队友讨论了这次会面。她对导演看不到他的设计是他们问题的根本原因表示沮丧。队友耸了耸肩，指出在过去的五年里，团队提供了非常好的服务，因此没有兴趣与导演争论替代设计。

<!-- English original
Karen left work early to look for a new job. The company didn’t miss her when she left. After all, she was “reckless, whiny, and had a problem with authority.” They didn’t reflect on the design that would have saved the company from repeated outages that caused a customer exodus.
-->

凯伦早早下班去找新工作。她离开时，公司并没有想念她。毕竟，她“鲁莽、爱发牢骚、有权威问题”。他们没有反思可以使公司免于导致客户外流的反复中断的设计。

<!-- English original
<a id="ref-how_to_build_psychological_safety_into_yo"></a>
-->

<a id="ref-how_to_build_psychological_safety_into_yo"></a>

<!-- English original
### How to Build Psychological Safety into Your Own Team
-->

### 如何在团队中建立心理安全感

<!-- English original
<a id="ref-ch27.html4"></a><a id="ref-ch27.html5"></a>What is special about operations that drives away so many promising engineers and suffers others to achieve less than their potential?
-->

<a id="ref-ch27.html4"></a><a id="ref-ch27.html5"></a>驱赶这么多有前途的工程师并让其他工程师获得比潜力更低的运营有什么特别之处？

<!-- English original
We know that success requires a strong sense of culture, shared understandings, and common values. We need to balance that respect for our culture with an openness to change it as needed. A team—initially happy to work from home—needs to colocate if they take on interns. Teams—proud that every engineer is on call for their service—might need to professionalize around a smaller team of operations-focused engineers as the potential production impact of an outage grows.
-->

我们知道，成功需要强烈的文化意识、共同的理解和共同的价值观。我们需要平衡对我们文化的尊重与需要根据需要进行更改的开放性。一个团队——最初很乐意在家工作——如果他们接待实习生，就需要在他们的位置上进行合作。团队——为每一位工程师都在为他们的服务提供服务而自豪——随着服务中断的潜在生产影响的增长，可能需要专业化一支以运营为重点的小型工程师团队。

<!-- English original
We need to be thoughtful about how we balance work that people love with work the company needs to get done. Good managers are proactive about transferring out an engineer who cannot make progress on a team’s workload due to a mismatch in interest or skills. Great managers expand their team’s remit to make better use of the engineers they have, so they feel their skills and talents are valued. Engineers whose skills go unused grow frustrated. Engineers who are ill-equipped to succeed at assigned work will feel set up to fail.
-->

我们需要考虑如何平衡人们喜爱的工作与公司需要完成的工作。优秀的管理者积极主动地调出由于兴趣或技能不匹配而无法在团队工作量上取得进展的工程师。优秀的管理人员会扩大团队的职权范围，以更好地利用他们拥有的工程师，因此他们认为自己的技能和才能受到重视。技能未使用的工程师会感到沮丧。没有能力在指定工作中取得成功的工程师会感到失败。

<!-- English original
<a id="ref-make_respect_part_of_your_teamapostrophes"></a>
-->

<a id="ref-make_respect_part_of_your_teamapostrophes"></a>

<!-- English original
#### Make respect part of your team’s culture
-->

#### 让尊重成为团队文化的一部分

<!-- English original
<a id="ref-idm45637749860552"></a><a id="ref-idm45637749862888"></a><a id="ref-idm45637749850760"></a>It’s difficult to give 100% if you spend mental energy pretending to be someone else. We need to make sure people can be themselves by ensuring that we say something when we witness disrespect. <a id="ref-idm45637749855544"></a>David Morrison (Australia’s Chief of the Army) captured this sentiment perfectly, in his [“The standard you walk past is the standard you accept” speech](https://vividmethod.com/transcript-the-standard-you-walk-past-is-the-standard-you-accept/).
-->

<a id="ref-idm45637749860552"></a><a id="ref-idm45637749862888"></a><a id="ref-idm45637749850760"></a>如果你花在精神上的精力假装是别人，就很难付出 100% 的力量。我们需要确保人们在目睹不尊重时说些什么来确保人们可以做自己。<a id="ref-idm45637749855544"></a>David Morrison（澳大利亚的陆军首长）完美地捕捉到了这种情绪，在他的 [中，“你走过的标准就是你接受的标准”演讲](https://vividmethod.com/transcript-the-standard-you-walk-past-is-the-standard-you-accept/)。

<!-- English original
Being thoughtless about people’s feelings and experiences can shut them down. Here are some examples in which I’ve personally intervened:
-->

对人们的感受和经历的轻率可能会关闭他们。以下是我亲自干预的一些示例：

<!-- English original
- Someone welcomed a new female PM to the team on her first day but made the assumption that she wasn’t technical. The team member used baby words to explain a service, as an attempt at humor. I immediately highlighted that the new PM had a PhD in computer science. No harm was intended, and the speaker expressed embarrassment that their attempt at fun could be taken any other way. It’s sometimes hard to distinguish unconscious bias from innocence.
- In a conversation about people’s previous positions, one person mentioned they had worked for a no-longer-successful company. A teammate mocked this person for being “brave enough” to admit it. I pointed out that mocking people is unprofessional and unwelcome, and everyone present became aware of a line that hadn’t been visible previously.
- A quiet, bright engineer consistently was talked over by extroverts in meetings. I pointed out to the “loud” people that we were missing an important viewpoint by not ensuring everyone speaks up. Everyone becomes more self-aware, though I had to stress in 1:1s that I expect all senior people to speak up.
-->

- 有人在第一天欢迎新的女性 PM 加入团队，但假设她不是技术人员。团队成员用小词来解释服务，作为幽默的尝试。我立即强调，新的 PM 拥有计算机科学博士学位。没有故意伤害的意思，演讲者对他们的乐趣尝试可以采取任何其他方式表示尴尬。有时很难将无意识的偏见与纯真区分开来。
- 在谈到人们以前的职位时，有人提到他们曾为一家不再成功的公司工作。一个队友嘲笑这个人“足够勇敢”承认这一点。我指出，嘲笑人是不专业和不受欢迎的，在场的每个人都意识到了一条以前不可见的台词。
- 一个安静、聪明的工程师在会议上一直被外向的人谈论。我向“大声”的人指出，我们错过了一个重要的观点，因为不确保每个人都说出来。每个人都变得更加自我意识，尽管我不得不以 1:1 的方式强调我希望所有老年人都能说出来。

<!-- English original
It’s essential to challenge lack of respect immediately, politely, and in front of everyone who heard the disrespect. It would have been wonderful had someone reminded Karen’s director, in front of the group, that Karen wasn’t irresponsible, the outage wasn’t a big deal, and the team should improve its test coverage. Imagine how grateful Karen would have been had a senior engineer at the Engineering Review offered to work on her design with her so that it was more acceptable to the team. Improve people’s ideas rather than discount them.
-->

必须立即、礼貌地和在每个听到不尊重的人面前挑战缺乏尊重是必不可少的。如果有人在小组面前提醒凯伦的导演凯伦不是不负责任的，中断并不是什么大问题，团队应该改善其测试覆盖率，那就太好了。想象一下，如果一位高级工程师在工程审查中提出与她一起设计，以便团队更容易接受，凯伦会多么感激凯伦。改善人们的想法，而不是打折他们。

<!-- English original
<a id="ref-make_space_for_people_to_take_chances"></a>
-->

<a id="ref-make_space_for_people_to_take_chances"></a>

<!-- English original
#### Make space for people to take chances
-->

#### 为人们腾出空间

<!-- English original
<a id="ref-idm45637749842040"></a><a id="ref-idm45637749846008"></a><a id="ref-idm45637749839992"></a>Some companies talk of 20% time. Intercom, where I worked, has “buffer” weeks in between some of their [six-week sprints](https://blog.intercom.com/6-week-cycle-for-product-teams/). People often took that chance to scratch an itch that was bothering them, without it having an impact on the external commitments the team had made. Creating an expectation that everyone on the team has permission to innovate and at the same time encouraging the entire team to go off-piste sends a powerful message.
-->

<a id="ref-idm45637749842040"></a><a id="ref-idm45637749846008"></a><a id="ref-idm45637749839992"></a>一些公司谈论 20% 的时间。我工作的 Intercom 在他们的一些 [六周冲刺](https://blog.intercom.com/6-week-cycle-for-product-teams/) 之间有“缓冲”周。人们经常借此机会抓住困扰他们的瘙痒，而不会对团队做出的外部承诺产生影响。创造一个期望团队中的每个人都可以创新的许可，同时鼓励整个团队越离滑雪，传递了一个强有力的信息。

<!-- English original
Be careful that “innovation time” isn’t the only time people should take chances. I worked with one company in the automotive industry that considers “innovation time” to be 2:30 PM on Tuesdays! Ideas that people think are worthy should be given air-time at team design reviews, not just dismissed. Use them as an opportunity to share context on why an idea that seems good isn’t appropriate.
-->

小心，“创新时间”不是人们唯一应该抓住机会的时候。我与一家汽车行业的公司合作，该公司认为“创新时间”是周二下午 2:30！人们认为有价值的想法应该在团队设计审查中给予通话时间，而不仅仅是被驳回。利用它们作为一个机会来分享为什么一个看起来不错的想法不合适的背景。

<!-- English original
<a id="ref-make_it_obvious_when_your_team_is_doing_w"></a>
-->

<a id="ref-make_it_obvious_when_your_team_is_doing_w"></a>

<!-- English original
#### Make it obvious when your team is doing well
-->

#### 当您的团队表现良好时，请使其显而易见

<!-- English original
<a id="ref-idm45637749834760"></a><a id="ref-idm45637749837144"></a>One engineer describes his experience of on-call as “being like the maintenance crew at the fairground. No one notices our work, until there is a horrible accident.” Make sure people across the organization notice when your team is succeeding; let team members send out announcements of their success. Don’t let senior people hog the limelight during all-hands meetings.
-->

<a id="ref-idm45637749834760"></a><a id="ref-idm45637749837144"></a>一位工程师将他在值班的经历描述为“就像展览场地的维修人员一样。没有人注意到我们的工作，直到发生可怕的事故。” 确保整个组织中的人员在您的团队成功时通知；让团队成员发出他们成功的公告。不要让老年人在全体会议中成为众人瞩目的焦点。

<!-- English original
I love how my team writes goals on Post-it notes at our daily standups and weekly goal meetings. These visible marks of incremental success can be cheered as they are moved to the “done” pile. We can also celebrate glorious failure!
-->

我喜欢我的团队在我们的日常站立和每周目标会议上如何在便利贴上写目标。当这些明显的增量成功标记被移动到“完成”堆时，它们可以被欢呼。我们也可以庆祝光荣的失败！

<!-- English original
Many years ago, when I was running one of Google’s storage SRE teams, we were halfway through a three-year project to replace the old Google File System. Through a confluence of bad batteries, firmware bugs, poor tooling, untested software, an aggressive rollout schedule, and two power cuts, we lost an entire storage cell for a number of hours. Though all services would have had storage in other availability zones, the team spent three long days and three long nights rebuilding the cluster. After it was done, the team members—and I—were dejected. Demoralized. Defeated. An amazing manager (who happened to be visiting our office) realized I was down and pointed out that we’d just learned more about our new storage stack in those three days than we had in the previous three months. He reckoned a celebration was in order.
-->

许多年前，当我运行 Google 的 Storage SRE 团队之一时，我们完成了一个为期三年的项目来替换旧的 Google 文件系统。通过不良电池、固件错误、不良工具、未经测试的软件、激进的推出计划和两次停电的汇合，我们失去了整个存储单元数小时。尽管所有服务都将在其他可用区中存储，但该团队花费了三天漫长的日子和三个漫长的夜晚来重建集群。完成后，团队成员——我——都很沮丧。士气低落。击败。一位了不起的经理（恰好访问了我们的办公室）意识到我很沮丧，并指出我们在这三天里刚刚了解了比过去三个月更多的关于我们的新存储堆栈的信息。他认为庆祝是为了。

<!-- English original
I bought some cheap sparkling wine from the local supermarket, and along with another manager, took over a big conference room for a few hours. Each time someone wrote something they learned on the whiteboard, we toasted them. The team that left that room was utterly different from the one that entered it.
-->

我从当地超市买了一些便宜的起泡酒，和另一位经理一起接管了一个大会议室几个小时。每次有人在白板上写下他们学到的东西时，我们都会为他们干杯。离开那个房间的团队与进入房间的团队完全不同。

<!-- English original
I’m sure Karen would have loved being appreciated for her uncovering the team’s weak noncode test coverage and its undocumented love of uptime-above-all-else.
-->

我敢肯定，凯伦会因为她发现团队的弱非代码测试覆盖率以及对正常运行时间的无证热爱而受到赞赏。

<!-- English original
<a id="ref-make_your_communication_clear_and_your_ex"></a>
-->

<a id="ref-make_your_communication_clear_and_your_ex"></a>

<!-- English original
#### Make your communication clear and your expectations explicit
-->

#### 让您的沟通清晰，您的期望明确

<!-- English original
<a id="ref-idm45637749832360"></a><a id="ref-idm45637749826600"></a><a id="ref-idm45637749828984"></a><a id="ref-idm45637749824472"></a>Rather than yelling at an engineering team each time it has an outage, help the engineers build tools to measure what an outage is, a [Service-Level Objective (SLO)](https://en.wikipedia.org/wiki/Service_level_objective) that shows how they are doing, and a culture that means they use the space between their objective and reality to choose the most impactful work.
-->

<a id="ref-idm45637749832360"></a><a id="ref-idm45637749826600"></a><a id="ref-idm45637749828984"></a><a id="ref-idm45637749824472"></a>与其在每次中断时向工程团队大喊大叫，不如帮助工程师构建工具来衡量中断是什么，[服务等级目标 (SLO)](https://en.wikipedia.org/wiki/Service_level_objective) 显示他们的表现，以及一种文化，这意味着他们使用了目标与现实之间的空间选择最具影响力的作品。

<!-- English original
When discussing failures, people need to feel safe to share all relevant information, with the understanding that they will be judged not on how they fail, but how their handling of failures improved their team, their product, and their organization as a whole. Teams with operational responsibilities need to come together and discuss outages and process failures. It’s essential to approach these as fun learning opportunities, not root-cause obsessed witch hunts.
-->

在讨论失败时，人们需要感到安全来分享所有相关信息，并理解他们将被评判的不是失败，而是他们对失败的处理如何改善了他们的团队、他们的产品和整个组织。有运营职责的团队需要聚集在一起讨论中断和流程故障。必须将这些视为有趣的学习机会，而不是根本原因痴迷的猎巫。

<!-- English original
I’ve seen a team paralyzed, trying to decide whether to ship an efficiency win that would increase end-user latency by 20%. A short conversation with the product team resulted in updates to the SLO, detailing “estimated customer attrition due to different latency levels,” and the impact that would have on the company’s bottom line. Anyone on the team could see in seconds that low latency was far more important than hardware costs, and instead drastically over-provisioned.
-->

我见过一个团队陷入瘫痪，试图决定是否提供能将最终用户延迟增加 20% 的效率胜利。与产品团队的简短对话导致了 SLO 的更新，详细说明了“由于不同延迟水平而导致的估计客户流失率”，以及对公司利润的影响。团队中的任何人都可以在几秒钟内看到低延迟远比硬件成本更重要，而是大幅过度配置。

<!-- English original
If you expect someone to do something for you, ask for a specific commitment—“When might this be done?”—rather than assuming that everyone agrees on its urgency. Trust can be destroyed by missed commitments; this is why a primary responsibility of management is to set context, to provide structure and clarity.
-->

如果您希望某人为您做某事，请要求一个具体的承诺——“这什么时候可以完成？”——而不是假设每个人都同意它的紧迫性。信任可能会因错过的承诺而被摧毁；这就是为什么管理的主要职责是设置背景，提供结构和清晰度。

<!-- English original
Karen would have enjoyed a manager who told her in advance that the team considered reliability sacred, and asked her to work on reliability improvements, rather than optimizations.
-->

凯伦会喜欢一位提前告诉她该团队认为可靠性是神圣的经理，并要求她致力于提高可靠性而不是优化。

<!-- English original
<a id="ref-make_your_team_feel_safe"></a>
-->

<a id="ref-make_your_team_feel_safe"></a>

<!-- English original
#### Make your team feel safe
-->

#### 让您的团队感到安全

<!-- English original
<a id="ref-idm45637749814088"></a><a id="ref-idm45637749810264"></a>If you are inspired to make your team feel more psychologically safe, there are a few things you can do today:
-->

<a id="ref-idm45637749814088"></a><a id="ref-idm45637749810264"></a>如果您受到启发，让您的团队在心理上更安全，那么您今天可以做一些事情：

<!-- English original
- Give your team a short survey (like the questions posed at the beginning of this chapter), and share the results with your team. Perhaps get a trusted person from outside the team to do 1:1s with them, promising to summarize and anonymize the feedback.
- Discuss what “safety” means to your team; see if they’ll share when they felt “unsafe,” because [safety means different things to different people](https://hbr.org/2017/07/being-the-boss-in-brussels-boston-and-beijing)—it can mean having confidence to speak up, having personal connections with the team, or feeling trained and competent to succeed at their job.
- Build a culture of respect and clear communication, starting with your actions.
-->

- 给您的团队一个简短的调查（如本章开头提出的问题），并与您的团队分享结果。也许让一个值得信赖的人从团队外部与他们一起做 1:1，并承诺总结和匿名化反馈。
- 讨论“安全”对您的团队意味着什么；看看他们是否会在他们感到“不安全”时分享，因为 [安全对不同的人意味着不同的事情](https://hbr.org/2017/07/being-the-boss-in-brussels-boston-and-beijing)——这可能意味着有信心说出来，与团队建立个人联系，或者感觉到受过训练和有能力在工作中取得成功。
- 从您的行动开始，建立尊重和清晰沟通的文化。

<!-- English original
Treat psychological safety as a key business metric, as important as revenue, cost of sales, or uptime. This will feed into your team’s effectiveness, productivity, and staff retention and any other business metric you value. Don’t optimize for it exclusively—if someone who feels unsafe quits your team, your metrics go up, which does not indicate success!
-->

将心理安全视为关键业务指标，与收入、销售成本或正常运行时间一样重要。这将影响您团队的有效性、生产力和员工保留率以及您重视的任何其他业务指标。不要专门针对它进行优化——如果有人觉得不安全的人退出了您的团队，您的指标就会上升，这并不表明成功！

<!-- English original
<a id="ref-why_are_operations_teams_more_likely_to_f"></a>
-->

<a id="ref-why_are_operations_teams_more_likely_to_f"></a>

<!-- English original
#### Why are operations teams more likely to feel unsafe than other engineering teams?
-->

#### 为什么运营团队比其他工程团队更容易感到不安全？

<!-- English original
<a id="ref-idm45637749806568"></a>Let’s unpick the melange of personality quirks and organizational necessities that put operations teams, and specifically SRE, into danger.
-->

<a id="ref-idm45637749806568"></a>让我们解开将运营团队，特别是 SRE 置于危险之中的个性怪癖和组织必需品的混合。

<!-- English original
<a id="ref-we_love_interrupts_and_the_torrents_of_in"></a>
-->

<a id="ref-we_love_interrupts_and_the_torrents_of_in"></a>

<!-- English original
##### We love interrupts and the torrents of information
-->

##### 我们爱中断和信息的洪流

<!-- English original
<a id="ref-idm45637749803864"></a><a id="ref-idm45637749802472"></a><a id="ref-idm45637749799992"></a>Humans suck at multitasking. Trying to do multiple things at once either doubles the time it takes to complete the task or doubles the mistakes.<sup><a id="ref-ch30ftnref1-marker"></a>[1](#ref-ch30ftnref1)</sup> A team that’s expected to make progress with project work while being expected to be available for interrupt work (tickets, on-call, walk-ups) is destined to fail. And yet, operations attracts people who like being distracted by novel events. Do one thing at a time. “Timebox” inbound communications as well as interrupt time.
-->

<a id="ref-idm45637749803864"></a><a id="ref-idm45637749802472"></a><a id="ref-idm45637749799992"></a>人类在多任务处理方面很糟糕。尝试一次做多个事情要么增加完成任务所需的时间，要么将错误加倍。<sup><a id="ref-ch30ftnref1-marker"></a>[1](#ref-ch30ftnref1)</sup> 一个有望在项目工作中取得进展的团队，同时被期望用于中断工作（门票、值班、walk-ups），注定会失败。然而，运营吸引了那些喜欢被小说事件分心的人。一次做一件事。“TimeBox”入站通信以及中断时间。

<!-- English original
Operations teams are expected to manage risk and uncertainty for their organization. We build philosophies for reasoning about risk; strategies for coping with bad outcomes; defense in depth, playbooks, incident management, escalation policies, and so on. When humans are exposed to uncertainty, the resultant “Information Gap” results in a hunger for information, often exaggerated past the point of utility.<sup><a id="ref-ch30ftnref2-marker"></a>[2](#ref-ch30ftnref2)</sup> This can lead to information overload in the shape of ludicrously ornate and hard-to-understand dashboards, torrents of email, alerts, and automatically filed bugs. We all know engineers who have hundreds of bugs assigned to them, which they cannot possibly ever fix, but refuse to mark them “Won’t Fix.” Another pathology is subscribing to developer mailing lists, to be aware of every change being made to the system. Our love of novelty blinds us to the lack of value in information we cannot act on.
-->

运营团队应为其组织管理风险和不确定性。我们为推理风险建立哲学；应对不良结果的策略；防御深度、剧本、事件管理、升级策略等。当人类面临不确定性时，由此产生的“信息差距”会导致对信息的渴望，这通常被夸大了，超出了效用点。<sup><a id="ref-ch30ftnref2-marker"></a>[2](#ref-ch30ftnref2)</sup> 这可能导致信息过载，形状可笑的华丽和难以理解的仪表板、电子邮件、告警和自动提交的错误。我们都知道有数百个错误分配给他们的工程师，他们无法修复，但拒绝标记它们“不会修复”。另一种病理学是订阅开发人员邮件列表，以了解对系统所做的每一个更改。我们对新奇事物的热爱使我们无法了解我们无法采取行动的信息的价值。

<!-- English original
Admit that most information is not actionable; be brutal with your bugs, your mail filters, and your open chat apps. Tell your team that it’s OK to assume anything urgent will page; any other work can be picked up after they finish tasks.
-->

承认大多数信息是不可行的；对您的错误、邮件过滤器和开放式聊天应用程序保持残酷。告诉您的团队，可以假设任何紧急的遗嘱页面；任何其他工作都可以在他们完成任务后被拾取。

<!-- English original
<a id="ref-on-call_and_operations"></a>
-->

<a id="ref-on-call_and_operations"></a>

<!-- English original
##### On-call and operations
-->

##### 呼叫和操作

<!-- English original
<a id="ref-idm45637749787672"></a><a id="ref-idm45637749789784"></a>The stress of on-call drives people away from operations roles. Curiously, 24/7 shifts are not the problem. The real problem is underpopulated on-call teams, working long, frequent shifts. The more time people spend on call, the more likely they are to suffer from depression and anxiety.<sup><a id="ref-ch30ftnref3-marker"></a>[3](#ref-ch30ftnref3)</sup> The expectation of having to act is more stressful than acting itself.<sup><a id="ref-ch30ftnref4-marker"></a>[4](#ref-ch30ftnref4)</sup> It’s one thing to accept that on-call is part of a job; it’s another thing altogether to tell your five-year-old daughter that you can’t bring her to the playground.
-->

<a id="ref-idm45637749787672"></a><a id="ref-idm45637749789784"></a>值班的压力使人们远离运营角色。奇怪的是，24/7 班次不是问题。真正的问题是值班团队，长时间轮班工作。人们在值班上花费的时间越多，他们就越有可能患上抑郁和焦虑。<sup><a id="ref-ch30ftnref3-marker"></a>[3](#ref-ch30ftnref3)</sup> 对必须采取行动的期望比采取行动本身更有压力。<sup><a id="ref-ch30ftnref4-marker"></a>[4](#ref-ch30ftnref4)</sup> 接受值班是工作的一部分是一回事。告诉你五岁的女儿你不能把她带到操场上是另一回事。

<!-- English original
We can mitigate this stress by ensuring on-call rotations of no less than six people, with comp time for those with significant expectations around response times, or personal life curtailment. Compensate teams based on time expecting work, not time doing work. Having per-shift on-call payments (or giving comp time)—as opposed to including on-call compensation in the base compensation package—implies employers value the sacrifice of their employees’ personal time. Incident management training or frequent “Wheel of Misfortune” drills can also reduce stress, by increasing people’s confidence. Ensure on-call engineers prioritize finding someone to fix a problem when multiple incidents happen concurrently.<sup><a id="ref-ch30ftnref5-marker"></a>[5](#ref-ch30ftnref5)</sup>
-->

我们可以通过确保不少于六人的值班轮换来缓解这种压力，对于那些对响应时间或个人生活缩减有重大期望的人来说，有补偿时间。根据预期工作的时间而不是时间工作来补偿团队。每次轮班通话费（或给予补偿时间）——而不是在基本薪酬包中包含值班补偿——意味着雇主重视牺牲员工的个人时间。事件管理培训或频繁的“不幸之轮”训练也可以通过增加人们的信心来减轻压力。确保值班工程师在同时发生多起事件时优先寻找某人来解决问题。<sup><a id="ref-ch30ftnref5-marker"></a>[5](#ref-ch30ftnref5)</sup>

<!-- English original
<a id="ref-cognitive_overload"></a>
-->

<a id="ref-cognitive_overload"></a>

<!-- English original
##### Cognitive overload
-->

##### 认知超载

<!-- English original
<a id="ref-idm45637749779960"></a><a id="ref-idm45637749778744"></a>Operations teams support software written by much larger teams. I know a team of 65 SREs that supports software written by 3,500 software engineers. Teams faced with supporting software written in multiple languages, with different underlying technologies and frameworks, spend a huge amount of time trying to understand the system and consequently have less time to improve it.
-->

<a id="ref-idm45637749779960"></a><a id="ref-idm45637749778744"></a>运营团队支持由更大的团队编写的软件。我认识一个由 65 SRE 组成的团队，支持由 3,500 名软件工程师编写的软件。面对支持用多种语言编写的支持软件的团队，使用不同的底层技术和框架，花费大量时间尝试理解系统，因此有更少的时间来改进它。

<!-- English original
To reduce complexity, software engineers deploy more and more abstractions. <a id="ref-idm45637749775976"></a>Abstractions can be like quicksand. Object/relational mappers (ORMs) are a wonderful example of a tool that can make a developer’s life easy by reducing the amount of time thinking about database schemas. By obviating the need for developers to understand the underlying schema, developers no longer consider how ORM changes impact production performance. Operations now need to understand the ORM layer <em>and</em> why it impacts the database.
-->

为了降低复杂性，软件工程师部署了越来越多的抽象。<a id="ref-idm45637749775976"></a>抽象可以像流沙一样。对象/关系映射器 (ORM) 是一个很好的工具示例，它可以通过减少对数据库模式的思考时间来使开发人员的生活变得轻松。通过消除开发人员了解底层模式的需要，开发人员不再考虑 ORM 的变化如何影响生产性能。操作现在需要了解 ORM 层 <em>和</em> 为什么它会影响数据库。

<!-- English original
Monolithic designs are often easier to develop and extend than microservices. There can be valid business reasons to avoid duplication of sensitive or complex code, and they have simpler orchestration configuration. However, because they attract heterogeneous traffic classes and costs, monolithic architectures are a nightmare for operations teams to troubleshoot or capacity-plan.
-->

整体设计通常比微服务更容易开发和扩展。可以有有效的商业理由来避免敏感或复杂代码的重复，并且它们具有更简单的编排配置。然而，由于它们吸引了异构流量类别和成本，单片架构对于运营团队进行故障排查或容量规划是一场噩梦。

<!-- English original
Most of us understand that onboarding new, evolving software strains an operations team. We ignore the burden of mature “stable” services. There is rarely any glamorous work to be done on such services, but the team still needs to understand it. The extra care required not to impair mature services while iterating on newer ones must be accounted during time-and-effort estimation.
-->

我们中的大多数人都知道，新的、不断发展的软件会对运营团队造成压力。我们忽略了成熟“稳定”服务的负担。在此类服务上很少有任何迷人的工作要做，但团队仍然需要了解它。在迭代较新服务时不影响成熟服务所需的额外小心必须在时间和精力估计期间进行考虑。

<!-- English original
Ensure teams document the impact of cognitive load on development velocity. It has a direct and serious impact on the reliability of the software, the morale and well-being of the operations team, and the long-term success of the organization.
-->

确保团队记录认知负荷对发展速度的影响。它对软件的可靠性、运营团队的士气和福祉以及组织的长期成功有直接而严重的影响。

<!-- English original
<a id="ref-imaginary_expectations"></a>
-->

<a id="ref-imaginary_expectations"></a>

<!-- English original
##### Imaginary expectations
-->

##### 想象中的期望

<!-- English original
<a id="ref-idm45637749774232"></a><a id="ref-idm45637749772552"></a><a id="ref-idm45637749768376"></a>Good operations teams take pride in their work. When there is ambiguity around expectations of a service, we will err on the side of caution and do more work than needed. Do we consider all of our services to be as important as each other? Are there some we can drop to “best effort”? Do we really need to fix all bugs logged against our team, or can we say, “Sorry, that’s not our team’s focus”? Are our Service-Level Agreements (SLAs) worded well enough that the entire team knows where their effort is best directed on any given day? Do we start our team meeting with the team’s most important topics, or do we blindly follow process?
-->

<a id="ref-idm45637749774232"></a><a id="ref-idm45637749772552"></a><a id="ref-idm45637749768376"></a>优秀的运营团队为他们的工作感到自豪。当对服务的期望有歧义时，我们会谨慎行事，做的工作超出需要。我们是否认为我们所有的服务都一样重要？有一些我们可以下降到“尽力而为”吗？我们真的需要修复针对我们团队记录的所有错误，还是可以说“对不起，这不是我们团队的重点”？我们的服务等级协议 (SLA) 是否措辞足够好，以至于整个团队都知道他们的努力在任何一天最好的方向是什么？我们是以团队最重要的话题开始我们的团队会议，还是盲目地遵循流程？

<!-- English original
Ensure that there are no magic numbers in your alerts and SLAs. If your team is being held to account for something, verify that there is a good reason that everyone agrees with and understands.
-->

确保告警和 SLA 中没有神奇的数字。如果您的团队被追究某事的责任，请验证是否有充分的理由让每个人都同意和理解。

<!-- English original
<a id="ref-operations_teams_are_bad_at_estimating_th"></a>
-->

<a id="ref-operations_teams_are_bad_at_estimating_th"></a>

<!-- English original
##### Operations teams are bad at estimating their level of psychological safety
-->

##### 运营团队在估计其心理安全水平方面表现不佳

<!-- English original
<a id="ref-idm45637749762072"></a>Finally, I’ll leave you with a thought: people who are good at operations are bad at recognizing psychologically unsafe situations. We consider occasionally stressful on-call “normal,” and don’t feel it getting worse until we burn out. Over-emphasizing acts of sacrifice during work normalizes sacrifice, and turns sacrifice into expectations.<sup><a id="ref-idm45637749756920-marker"></a>[6](#ref-idm45637749756920)</sup> The curiosity that allows us to be creative drives us to information overload. Despite being realistic about how terrible everything is, we stay strongly optimistic that the systems, software, and people we work with will get better.
-->

<a id="ref-idm45637749762072"></a>最后，我会给你一个想法：擅长操作的人不擅长识别心理上不安全的情况。我们认为偶尔有压力的呼叫“正常”，并且在我们筋疲力尽之前不会觉得它变得更糟。在工作中过分强调牺牲的行为可以使牺牲正常化，并将牺牲转化为期望。<sup><a id="ref-idm45637749756920-marker"></a>[6](#ref-idm45637749756920)</sup> 让我们有创造力的好奇心驱使我们去信息过载。尽管对一切有多糟糕持现实态度，但我们仍然非常乐观地认为与我们合作的系统、软件和人员会变得更好。

<!-- English original
I’ve conducted surveys of deeply troubled teams for which every response seemed to indicate everything was wonderful. I’d love to hear from people who have experience uncovering such cognitive dissonance in engineers. After all these years, I’m still surprised when I uncover it<a id="ref-idm45637749753016"></a><a id="ref-idm45637749758232"></a>.<a id="ref-idm45637749759768"></a><a id="ref-idm45637749754888"></a><a id="ref-idm45637749752184"></a><a id="ref-idm45637749750760"></a>
-->

我对陷入困境的团队进行了调查，每一个回应似乎都表明一切都很棒。我很想听听那些有经验揭示工程师这种认知失调的人的意见。这么多年过去了，当我发现它时，我仍然感到惊讶<a id="ref-idm45637749753016"></a><a id="ref-idm45637749758232"></a>。<a id="ref-idm45637749759768"></a><a id="ref-idm45637749754888"></a><a id="ref-idm45637749752184"></a><a id="ref-idm45637749750760"></a>

<!-- English original
<a id="ref-recommended_reading-id00009"></a>
-->

<a id="ref-recommended_reading-id00009"></a>

<!-- English original
## Further Reading
-->

## 延伸阅读

<!-- English original
- Kim Scott, [<em>Radical Candor</em>](https://www.radicalcandor.com/the-book/).
- Kerry Patterson, Joseph Grenny, Ron McMillan, and Al Switzler, [<em>Crucial Conversations</em>](https://www.vitalsmarts.com/resource/crucial-conversations-book/).
-->

- Kim Scott，[<em>激进的坦率</em>](https://www.radicalcandor.com/the-book/)。
- Kerry Patterson、Joseph Grenny、Ron McMillan 和 Al Switzler，[<em>关键对话</em>](https://www.vitalsmarts.com/resource/crucial-conversations-book/)。

<!-- English original
<a id="ref-idm45637749744824"></a>
-->

<a id="ref-idm45637749744824"></a>

<!-- English original
## Bio
-->

## 贡献者经历

<!-- English original
John Looney is a production engineer at Facebook, managing a data center provisioning team. Before that, he helped built a modern SaaS-based infrastructure platform for Intercom, one of the fastest-growing technology companies in the world. Before that, he was a full-stack SRE at Google who did everything from rack design and data center automation through ads-serving, stopping at GFS, Borg, and Colossus along the way. He wrote a chapter of the SRE book on automation and is on the steering committee for USENIX SRECon.
-->

John Looney 是 Facebook 的生产工程师，负责管理数据中心的配置团队。在此之前，他帮助为 Intercom 建立了一个现代化的基于 SaaS 的基础设施平台，这是世界上发展最快的技术公司之一。在此之前，他是 Google 的全栈 SRE，他从事了从机架设计和数据中心自动化到广告服务、在 GFS、Borg 和 Colossus 的所有工作。他写了 SRE 自动化书的一章，并在 USENIX SRECON 的指导委员会任职。

<!-- English original
## Notes
-->

## 注释

<!-- English original
<a id="ref-ch30ftnref1"></a><sup>[1](#ref-ch30ftnref1-marker)</sup> Paul Atchley, [“You Can’t Multitask, So Stop Trying”](https://hbr.org/2010/12/you-cant-multi-task-so-stop-tr), Harvard Business Review.
-->

<a id="ref-ch30ftnref1"></a><sup>[1](#ref-ch30ftnref1-marker)</sup> Paul Atchley，[“你不能多任务处理，所以停止尝试”](https://hbr.org/2010/12/you-cant-multi-task-so-stop-tr)，哈佛商业评论。

<!-- English original
<a id="ref-ch30ftnref2"></a><sup>[2](#ref-ch30ftnref2-marker)</sup> George Loewsenstein, [“The Psychology of Curiosity”](https://www.cmu.edu/dietrich/sds/docs/loewenstein/PsychofCuriosity.pdf), Psychological Bulletin.
-->

<a id="ref-ch30ftnref2"></a><sup>[2](#ref-ch30ftnref2-marker)</sup> George Loewsenstein，[“好奇心心理学”](https://www.cmu.edu/dietrich/sds/docs/loewenstein/PsychofCuriosity.pdf)，心理公报。

<!-- English original
<a id="ref-ch30ftnref3"></a><sup>[3](#ref-ch30ftnref3-marker)</sup> Anne-Marie Nicol and Jackie Botterill, [“On-call work and health: a review”](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC539298/), Environ Health.
-->

<a id="ref-ch30ftnref3"></a><sup>[3](#ref-ch30ftnref3-marker)</sup> Anne-Marie Nicol 和 Jackie Botterill，[“值班工作与健康：综述”](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC539298/)，环境健康。

<!-- English original
<a id="ref-ch30ftnref4"></a><sup>[4](#ref-ch30ftnref4-marker)</sup> J. Dettmers et. al., [“Extended work availability and its relation with start-of-day mood and cortisol”](https://www.ncbi.nlm.nih.gov/pubmed/26236956).
-->

<a id="ref-ch30ftnref4"></a><sup>[4](#ref-ch30ftnref4-marker)</sup> J.德特默斯等人 al., [“扩展工作可用性及其与开始情绪和皮质醇的关系”](https://www.ncbi.nlm.nih.gov/pubmed/26236956)。

<!-- English original
<a id="ref-ch30ftnref5"></a><sup>[5](#ref-ch30ftnref5-marker)</sup> Dave O’Connor, [“Bad Machinery”](https://www.usenix.org/conference/srecon15europe/program/presentation/oconnor), SREcon15 EU.
-->

<a id="ref-ch30ftnref5"></a><sup>[5](#ref-ch30ftnref5-marker)</sup> Dave O'Connor，[“坏机器”](https://www.usenix.org/conference/srecon15europe/program/presentation/oconnor)，Srecon15 欧盟。

<!-- English original
<a id="ref-idm45637749756920"></a><sup>[6](#ref-idm45637749756920-marker)</sup> Emily Gorcenski, [“The Cult(Ure) of Strength”](https://www.usenix.org/conference/srecon17europe/program/presentation/gorcenski), SRECON.
-->

<a id="ref-idm45637749756920"></a><sup>[6](#ref-idm45637749756920-marker)</sup> Emily Gorcenski，[“力量的崇拜”](https://www.usenix.org/conference/srecon17europe/program/presentation/gorcenski)，Srecon。
