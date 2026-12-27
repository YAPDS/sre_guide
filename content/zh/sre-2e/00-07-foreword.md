{
  "title": "序言",
  "heading": "序言",
  "weight": 6,
  "translationKey": "sre-2e/00-07-foreword",
  "original": false,
  "math": false,
  "previous": "00-06-dedication",
  "following": "00-08-preface"
}

> **机器翻译**：本页为机器翻译初稿，部分内容已校订。 [参与人工审校](https://github.com/YAPDS/sre_guide/issues/6)

<!-- English original
# Foreword
-->


<!-- English original
<a id="ref-foreword"></a>
-->

<a id="ref-foreword"></a>

<!-- English original
The first edition of *Site Reliability Engineering* was published a decade ago, and at the time we weren’t sure how much interest there would be in its content. The SRE Book, as it became known, captured much of our accumulated knowledge, experiences, best practices, and ideas for operating Google-scale distributed systems. However, we were concerned that what we wrote about might be too esoteric or Google-specific to be broadly useful. We thought that perhaps a few thousand people might read our book, and fewer still would put it into practice.
-->

十年前，*《站点可靠性工程》* 第一版问世。当时，我们不知道会有多少人对书中的内容感兴趣。后来，大家都叫它“SRE 那本书”。书中汇集了我们在运行 Google 规模的分布式系统时积累的大量知识、经验、最佳实践和想法。不过，我们担心这些内容过于艰深，或是太贴近 Google 的具体情况，难以普遍适用。我们以为，也许会有几千人读这本书，真正付诸实践的人就更少了。

<!-- English original
I am pleased to say that we may have *slightly* underestimated the interest in our material. Adoption exceeded our wildest expectations, and it has become one of O’Reilly’s most popular books. Engineers and organizations across the industry have incorporated ideas, terminology, and challenges from the SRE Book into their own thinking and practices, often finding their own way of implementing, incorporating, or extending the concepts we covered. In the same period, SRE as a discipline has grown and matured, largely outside of Google itself. Within Google SRE, we are both proud of what we have achieved and happy that we have been successful in sharing it.
-->

我很高兴地说，我们或许*稍微*低估了大家的兴趣。读者的接受程度远远超出了我们最大胆的设想，本书也成了 O’Reilly 最受欢迎的图书之一。整个行业的工程师和组织都把书中的理念、术语和问题融入了自己的思考和实践。他们常常找到自己的办法去实现、吸收或拓展书中的概念。与此同时，SRE 作为一门学科逐渐发展成熟，其中大部分进展发生在 Google 以外。我们 Google SRE 团队既为自己取得的成就感到自豪，也很高兴能与大家成功分享这些成果。

<!-- English original
With another decade of SRE behind us, we also have several new observations about the profession and industry that are worth sharing and that form the subtext for much of what is in this second edition.
-->

又经历了十年的 SRE 实践，我们对这个职业和整个行业也有了一些值得分享的新观察。这些观察贯穿第二版的许多内容。

<!-- English original
First, we find it notable that the growth of SRE has not come at the expense of other approaches to systems management. The You-Build-It-You-Run-It (YBIYRI) approach continues to be a default for many organizations, including several inside Google, and is often the optimal choice early in a service’s life. Many of the technical principles covered in the SRE Book—progressive rollout, circuit breakers, cascading failure protection—are independent of the organizational principles, and services that incorporate these technical principles often find less early utility in also adopting SRE organizational structures. This is a sign of progress!
-->

首先，值得注意的是，SRE 的发展并没有挤压其他系统管理方式的生存空间。许多组织依然默认采用“谁构建，谁运行”（You-Build-It-You-Run-It，简称 YBIYRI）的方式，Google 内部也有几个这样的组织。在服务生命周期的早期，这往往是最佳选择。SRE 一书中介绍的许多技术原则，如渐进式发布、熔断和级联故障防护，都可以独立于组织原则来应用。已经采用这些技术原则的服务，早期再引入 SRE 组织结构所能获得的额外收益往往较小。这是进步的标志！

<!-- English original
With this continued heterogeneity of operational models, however, we have also observed cases where services and teams that started as YBIYRI have grown to the point where SRE’s organizational design would be more efficient for them, but inertia or even bias impedes the change. Here, a quantitative benchmark is useful to help teams assess their current state. As of this writing, across Google:

- SRE is less than 4% of total engineering headcount.
- Production work consumes less than 15% of total engineering time.
-->

然而，由于业务模式的这种持续差异，我们也观察到一些例子，即从 YBIYRI 开始的服务与团队已经发展到 SRE 的组织设计对他们来说会更有效，但惰性甚至偏见阻碍了变革。在这方面，量化基准有助于帮助各团队评估其目前状况。写到 Google：

- SRE 在工程总人数中不到 4%。
- 生产工程消耗的工程时间不到工程总工时的 15%。

<!-- English original
These figures represent a moment in time, and we expect them to further improve over the coming years as we move more toil work into automation. However, we have found this quantitative benchmark to be compelling, since many software as a service (SaaS) teams spend 30%+ of their total engineering time on production work and toil. Faced with the evidence that a sub-4% team can reduce engineering toil by half, the provocative question “Would you like to free up more than 10% of your headcount for feature development?” is often persuasive. Few engineering leaders will turn down extra engineers, and the roughly 4:1 return in engineering cycles on an investment in SRE is a straightforward way for them to get those extra engineers. SRE’s core proposition has thus become even stronger as evidence, technology, and practice have accumulated.
-->

这些数字是时间的一瞬间，我们期望它们在未来几年里随着更多的琐务工作进入自动化而得到进一步改善。也因此许多软件作为服务（SaaS）团队将总工程时间的 30 %用于生产工作及琐务。面对一个小-4%团队可以将工程琐务减半的证据，挑衅性的问题“你愿意将你 10%以上的人口数腾出来开发地物吗？” 常常是很有说服力的。很少有工程领导会拒绝额外的工程师，而工程周期中投资 SRE 的大约 4:1 回报是他们获得这些额外的工程师的直截了当的方法。SRE 的核心主张因此随着证据、技术和实践的积累而变得更加强大。

<!-- English original
Second, over the last decade we increasingly encountered the limits of reliability by policy, and we have been replacing it with reliability by default. We gradually observed that SRE teams across Google had successfully developed automation and tooling for specific classes of tasks, but with three key challenges:

1. Individual SRE teams developed tools that solved their specific use cases but did not work for all other teams. Thus, instead of a single way to (say) roll out a configuration change globally, there were several distinct solutions, each tailored to a subset of systems: stateless versus stateful, regional versus global, etc. Each system had a large enough group of users that it was self-sustaining, and each tried to gain additional adherents in order to get more developers contributing to its codebase.
2. As our collective understanding of reliability principles continued to evolve, each individual system often did not immediately implement the latest findings. Thus, SRE had an excellent set of *policies* governing reliability—for example, “all rollouts to 99.95%+ reliable systems shall be progressive”—but it was up to many individual teams to translate these policies into their specific tools and correctly implement them, and any team that used a tool or system that hadn’t implemented the latest policies would be exposed to increased reliability risk.
3. Finally, since reliability tooling was up to individual SRE teams, there was no need for them to adopt the existing systems. If a new type of service didn’t neatly work with one of the existing tools, SRE teams were free to create their own—often missing several of the hard-won lessons encoded in existing systems, and again increasing their services’ reliability risk.
-->

第二，过去十年来，我们越来越多地通过政策遇到可靠性的限度，我们一直以默认的可靠性来取代。我们逐渐注意到，SRE 个团队 Google 成功地为特定类别的任务开发了自动化和工具，但面临三大挑战：

1. 个别 SRE 团队开发了解决其具体使用案件的工具，但并没有为所有其他团队工作。因此，与其说在全球推出一种配置变化的单一方式，不如说有几种不同的解决方案，每种解决方案都适合一个系统：无国籍与状态、区域与全球等。每个系统都有足够庞大的用户群，可以自我维持，每个系统都试图获得更多的信徒，以便让更多的开发者为它的代码库做出贡献。
2. 随着我们对可靠性原则的集体理解不断演变，每个系统往往没有立即落实最新的调查结果。因此，SRE 拥有一套管理可靠性的优秀*政策*——例如，" 所有推出到 99.95 的可靠系统都是进步的 " ——但许多团队必须把这些政策转化为其具体工具并正确执行这些政策，任何使用工具或系统而未执行最新政策的人，其可靠性将面临更大的风险。
3. 最后，由于可靠性工具化取决于各 SRE 团队，因此没有必要采用现有的系统。如果新类型的服务没有与现有工具之一完美地工作，SRE 团队可以自由地创建自己的——往往缺少一些在现有系统中编码的来之不易的课，并再次增加其服务的可靠性风险。

<!-- English original
The combination of these three issues led to both duplicative engineering work—*N* systems each implementing *K* policies—and a number of avoidable outages. The latter issue was eventually dubbed “Treynor’s Lament” after I repeatedly observed during postmortems that “There are no new outages at Google, only new instances of old outages.” The solution was simple, though not easy:

1. Standardize all teams on a single system for each class of reliability practice (e.g., configuration change management).
2. *Mandate* that all SRE teams use only that system for automating their changes.
-->

这三个问题结合起来，既导致重复的工程工作—— *N*系统，又导致执行 *K* 政策——和一些可避免的 服务中断。后一个问题最终被称为“Treynor 的悲哀 ” ，因为在事后复盘期间我反复观察到“Google 没有新的服务中断，只有新的服务中断。”解决方案很简单，但并非简单：

1. 将所有团队统一在一个系统上，为每类可靠性实践（如配置变更管理）进行规范化。
2. *任务*，所有 SRE 团队只使用这个系统来自动进行他们的更改。

<!-- English original
The combination of these two requirements was called Convergence and was a program that spanned much of the past decade. Convergence was combined with an increased extra-SRE development focus on common tooling; together, the two produced what we now call the Google Production Platform (GPP). We call this combination reliability by default, because any new SRE team will adopt GPP, extend it as necessary to work with its specific service, and in so doing inherit all of Google’s collective reliability experience.
-->

这两项要求的组合被称为"聚合"，是一个贯穿了过去十年大部分时间的方案。结合了更多额外的 SRE 发展重点，即共同工具；两者共同产生了我们现在称之为 Google 生产平台（GPP）的东西。我们默认地称这种组合可靠性，因为任何新的 SRE 团队都会采用 GPP，并视需要扩展它以配合其具体服务，从而继承 Google 的所有集体可靠性经验。

<!-- English original
It is worth noting that the Convergence change was not popular with the SRE teams for which it required changing systems, and thus more short-term work! However, there is no arguing with the result: with an SRE team that has maintained a fixed &lt;5% ratio of total engineering headcount, Google has observed an integer (&gt;2!) step-function improvement in its total outage frequency × scope × duration since implementing Convergence.
-->

值得注意的是，"同心协力"的改变并不受到 SRE 团队的欢迎，它需要改变系统，因此更短期的工作！然而，没有与结果发生争论：SRE 团队在工程总人头数中保持了固定的 &lt;5%的比例，Google 观察到了整数（ & gt；2！） 其总的 服务中断 频率× 范围× 持续时间自实施 Convergence 以来的步函数改进。

<!-- English original
Third, we continue to find that the early decisions to hold a consistent hiring and skills bar for SRE and product developers but to keep the SRE organization distinct from engineering are both critical to the team’s ability to deliver the earlier-cited 4:1 engineering efficiency gain of an investment in SRE relative to YBIYRI. Part of the benefit comes from SRE teams’ ability to maintain focus and priority: while feature needs often change quarter to quarter (and sometimes more frequently), SRE teams can remain focused on and personally invested in optimizing reliability and feature velocity. Another part of the benefit is that SREs regularly move out of the team and into other parts of Google software engineering, bringing with them both the experience and the culture from SRE.
-->

第三，我们继续发现，早期决定为 SRE 和产品开发者设置一个一致的雇用和技能条，但将 SRE 组织与工程区分开来，这对团队实现先前提到的 SRE 投资相对于 YBIYRI 的 4:1 工程效率收益的能力至关重要。部分好处来自 SRE 团队保持重点和优先的能力：虽然特征需求往往会从季度改为季度（有时更频繁），SRE 团队可以继续专注于并亲自投入优化可靠性和特征速度。另一部分好处是 SRE 经常离开团队，进入 Google 软件工程的其他部门，带给他们来自 SRE 的经验和文化。

<!-- English original
Finally, the first edition of *Site Reliability Engineering* opened with “It is a truth universally acknowledged that systems do not run themselves.” Part of what is so exciting about our current historical moment is that machine learning is becoming increasingly capable of doing, or automating, ever more of the manual production toil that SREs still tend to. The opportunities for ML to multiply the effectiveness of each SRE are legion, including AI agents looking through the codebase to find all the places where remote procedure calls do not include exponential backoff and fixing them; taking postmortem action items and looking for similar patterns or latent booby traps throughout the entire codebase, not just the system being reviewed; performing automated STPA risk analysis for *all* systems, not just the handful we have cycles for now; and so much more. It is a heady time for SRE, and I look forward to our progress over the next decade with both excitement and optimism.
-->

最后，*站点可靠性工程*的第一版开篇是“一个公认的真理，即系统不能运行。” 对我们当前历史时刻的刺激部分在于，机器学习越来越有能力做或自动地生产琐务，而 SRE 仍然倾向于这样做。ML 使每个 SRE 的效能倍增的机会是军团的，包括 AI 智能体通过代码库查找远程程序调用不包括指数回转的所有地点并进行修复，带子事后复盘操作项目和在整个编码库中寻找类似模式或潜在诱杀陷阱，不只是被审查的系统，为*全部*系统进行自动 STPA 风险分析，不只是我们目前所经历的几轮，还要多得多现在，SRE 是头等时间，我期待着我们在今后十年中以激动和乐观的态度取得进展。

<!-- English original
*Benjamin Treynor Sloss*
-->

*Benjamin Treynor Sloss*

<!-- English original
---

[← Previous](00-06-Dedication.md) · [Contents](00-00-Contents.md) · [Next →](00-08-Preface.md)
-->
