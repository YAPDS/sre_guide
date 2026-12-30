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

> **机器翻译**：本页机器翻译已经人工审校。。 [参与人工审校](https://github.com/YAPDS/sre_guide/issues/6)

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

《*站点可靠性工程*》第一版在十年前出版。当时我们还不知道，有多少人会对书里的内容感兴趣。大家后来把它简称为《SRE》。书里汇集了我们在运行 Google 规模的分布式系统时积累的许多知识、经验、最佳实践和想法。我们担心这些内容太艰深，或是太贴合 Google 的情况，难以在别处派上用场。我们当时估计，也许会有几千人读这本书，真正把它用到工作中的人还会更少。

<!-- English original
I am pleased to say that we may have *slightly* underestimated the interest in our material. Adoption exceeded our wildest expectations, and it has become one of O’Reilly’s most popular books. Engineers and organizations across the industry have incorporated ideas, terminology, and challenges from the SRE Book into their own thinking and practices, often finding their own way of implementing, incorporating, or extending the concepts we covered. In the same period, SRE as a discipline has grown and matured, largely outside of Google itself. Within Google SRE, we are both proud of what we have achieved and happy that we have been successful in sharing it.
-->

现在我很高兴地说，我们可能 *稍微* 低估了大家的兴趣。实践这些理念的人远比我们最乐观的预期还多，这本书也成了 O’Reilly 最受欢迎的图书之一。业界各处的工程师和组织把书中的理念、术语和提出的问题带入各自的思考与实践，还常常摸索出自己的方法，把书中的概念用起来、融入现有工作，或在此基础上继续发展。与此同时，SRE 也逐渐发展成熟。这一领域的大部分进展发生在 Google 之外。在 Google 的 SRE 团队，我们既为取得的成果感到自豪，也很高兴这些经验能帮到同行。

<!-- English original
With another decade of SRE behind us, we also have several new observations about the profession and industry that are worth sharing and that form the subtext for much of what is in this second edition.
-->

又经过十年的 SRE 实践，我们对这个职业和整个行业有了几项值得分享的新观察。理解这些观察，也有助于理解第二版为什么关注这些问题。

<!-- English original
First, we find it notable that the growth of SRE has not come at the expense of other approaches to systems management. The You-Build-It-You-Run-It (YBIYRI) approach continues to be a default for many organizations, including several inside Google, and is often the optimal choice early in a service’s life. Many of the technical principles covered in the SRE Book—progressive rollout, circuit breakers, cascading failure protection—are independent of the organizational principles, and services that incorporate these technical principles often find less early utility in also adopting SRE organizational structures. This is a sign of progress!
-->

首先，SRE 发展起来之后，其他系统管理方式仍然发挥着作用。许多组织依然默认采用「谁构建，谁运行」（YBIYRI）的方式，Google 内部也有几个这样的组织。对刚起步的服务来说，这往往是最佳选择。第一版介绍了渐进式发布、熔断和级联故障防护等技术原则。采用这些原则，无须先改变组织结构。一项服务如果已经用上了这些技术，在早期再引入 SRE 组织结构，能获得的额外收益往往有限。这是进步的标志！

<!-- English original
With this continued heterogeneity of operational models, however, we have also observed cases where services and teams that started as YBIYRI have grown to the point where SRE’s organizational design would be more efficient for them, but inertia or even bias impedes the change. Here, a quantitative benchmark is useful to help teams assess their current state. As of this writing, across Google:

- SRE is less than 4% of total engineering headcount.
- Production work consumes less than 15% of total engineering time.
-->

在这些并存的运维模式中，我们也看到一些最初采用 YBIYRI 的服务和团队，规模已经大到采用 SRE 组织结构会更高效，却因惯性甚至成见迟迟没有改变。这时，量化基准可以帮助团队评估自己的现状。写作时，Google 全公司的数据如下。

- SRE 工程师占工程人员总数的比例不到 4%。
- 生产运维占工程总工时的比例不到 15%。

<!-- English original
These figures represent a moment in time, and we expect them to further improve over the coming years as we move more toil work into automation. However, we have found this quantitative benchmark to be compelling, since many software as a service (SaaS) teams spend 30%+ of their total engineering time on production work and toil. Faced with the evidence that a sub-4% team can reduce engineering toil by half, the provocative question “Would you like to free up more than 10% of your headcount for feature development?” is often persuasive. Few engineering leaders will turn down extra engineers, and the roughly 4:1 return in engineering cycles on an investment in SRE is a straightforward way for them to get those extra engineers. SRE’s core proposition has thus become even stronger as evidence, technology, and practice have accumulated.
-->

这些数字反映的是写作时的情况。随着越来越多的琐碎事务实现自动化，我们预计今后几年这两项数字还会改善。我们认为这个基准很有说服力，因为许多软件即服务（SaaS）团队在生产运维和琐碎事务上花费的时间，占工程总工时的 30% 以上。既然有证据表明，人数占比不到 4% 的团队就能把工程工作中的琐碎事务减半，不妨问一句：「你愿不愿意腾出超过 10% 的工程人手来开发新功能？」很少有工程负责人会拒绝更多工程人力。投入一份 SRE 工时，约能腾出四份工程工时，这是增加可用人力的一种直接方式。随着证据、技术和实践不断积累，SRE 的核心价值也更有说服力了。

<!-- English original
Second, over the last decade we increasingly encountered the limits of reliability by policy, and we have been replacing it with reliability by default. We gradually observed that SRE teams across Google had successfully developed automation and tooling for specific classes of tasks, but with three key challenges:

1. Individual SRE teams developed tools that solved their specific use cases but did not work for all other teams. Thus, instead of a single way to (say) roll out a configuration change globally, there were several distinct solutions, each tailored to a subset of systems: stateless versus stateful, regional versus global, etc. Each system had a large enough group of users that it was self-sustaining, and each tried to gain additional adherents in order to get more developers contributing to its codebase.
2. As our collective understanding of reliability principles continued to evolve, each individual system often did not immediately implement the latest findings. Thus, SRE had an excellent set of *policies* governing reliability—for example, “all rollouts to 99.95%+ reliable systems shall be progressive”—but it was up to many individual teams to translate these policies into their specific tools and correctly implement them, and any team that used a tool or system that hadn’t implemented the latest policies would be exposed to increased reliability risk.
3. Finally, since reliability tooling was up to individual SRE teams, there was no need for them to adopt the existing systems. If a new type of service didn’t neatly work with one of the existing tools, SRE teams were free to create their own—often missing several of the hard-won lessons encoded in existing systems, and again increasing their services’ reliability risk.
-->

其次，过去十年里，我们越来越清楚地看到，单靠制度来保障可靠性有其局限。我们逐步把这些要求落实到工具和平台里，让系统默认就能可靠运行。Google 的 SRE 团队陆续为各类具体任务开发了自动化和工具，实践中遇到了三个问题。

1. 各团队开发的工具能解决自己的问题，却很难通用于所有团队。以全球发布配置变更为例，有的方案适合无状态系统，有的适合有状态系统，有的服务于区域系统，有的服务于全球系统。每套方案都有足够多的用户，能维持自身运转，也都在争取更多用户，希望有更多开发人员参与维护和开发。
2. 随着我们对可靠性原则的理解不断加深，各套系统却常常来不及落实最新的经验。比如，我们有一条很明确的可靠性 *政策*，可靠性要求 99.95% 或更高的系统，所有发布都必须采用渐进式发布。各团队还得分别在自己的工具里正确落实这些政策。任何团队只要用了未落实最新政策的工具或系统，就要承担更高的可靠性风险。
3. 可靠性工具由各团队自行决定，新团队可以不采用已有系统。如果某种新服务和现有工具不太适配，SRE 团队就能自己另做一套。这样很容易漏掉已有系统里那些来之不易的经验，增加服务的可靠性风险。

<!-- English original
The combination of these three issues led to both duplicative engineering work—*N* systems each implementing *K* policies—and a number of avoidable outages. The latter issue was eventually dubbed “Treynor’s Lament” after I repeatedly observed during postmortems that “There are no new outages at Google, only new instances of old outages.” The solution was simple, though not easy:

1. Standardize all teams on a single system for each class of reliability practice (e.g., configuration change management).
2. *Mandate* that all SRE teams use only that system for automating their changes.
-->

这三个问题加在一起，既造成了重复的工程工作（ *N* 套系统各自实现 *K* 条政策），也引发了一些本可避免的服务中断。我在事后复盘中反复感叹：「Google 从来没有新类型故障导致服务中断，只是同类故障又发生了一次。」后来，这个现象被称为「Treynor 的叹息」。解决方案说起来简单，做起来却很难。

1. 每类可靠性实践（例如配置变更管理）只选用一套系统，所有团队采用同一套系统。
2. *明确要求*所有 SRE 团队只用对应的这套系统来自动化变更。

<!-- English original
The combination of these two requirements was called Convergence and was a program that spanned much of the past decade. Convergence was combined with an increased extra-SRE development focus on common tooling; together, the two produced what we now call the Google Production Platform (GPP). We call this combination reliability by default, because any new SRE team will adopt GPP, extend it as necessary to work with its specific service, and in so doing inherit all of Google’s collective reliability experience.
-->

这两项要求合在一起，形成了「统一化」（Convergence）计划，持续了过去十年里的大部分时间。与此同时，SRE 以外的开发团队也加大了对通用工具的投入。两方面的工作共同促成了如今的 Google 生产平台（GPP）。这让我们能做到「默认就能可靠运行」。新成立的 SRE 团队会采用 GPP，按需扩展平台来适配自己的服务，同时继承 Google 在可靠性上积累的经验。

<!-- English original
It is worth noting that the Convergence change was not popular with the SRE teams for which it required changing systems, and thus more short-term work! However, there is no arguing with the result: with an SRE team that has maintained a fixed &lt;5% ratio of total engineering headcount, Google has observed an integer (&gt;2!) step-function improvement in its total outage frequency × scope × duration since implementing Convergence.
-->

对需要迁移系统的 SRE 团队来说，「统一化」计划并不受欢迎，因为短期内要多做不少工作。不过，实施这项计划后，SRE 工程师占全公司工程人员的比例一直稳定在 5% 以下，而 Google 的服务中断综合指标出现了阶跃式改善（改善倍数大于 2）。按「中断频率 × 影响范围 × 持续时间」衡量，这项指标降到了原来的一半以下。

<!-- English original
Third, we continue to find that the early decisions to hold a consistent hiring and skills bar for SRE and product developers but to keep the SRE organization distinct from engineering are both critical to the team’s ability to deliver the earlier-cited 4:1 engineering efficiency gain of an investment in SRE relative to YBIYRI. Part of the benefit comes from SRE teams’ ability to maintain focus and priority: while feature needs often change quarter to quarter (and sometimes more frequently), SRE teams can remain focused on and personally invested in optimizing reliability and feature velocity. Another part of the benefit is that SREs regularly move out of the team and into other parts of Google software engineering, bringing with them both the experience and the culture from SRE.
-->

第三，我们依然认为，早期定下的两项原则至关重要。对 SRE 工程师和产品开发人员采用相同的招聘与技能标准，同时让 SRE 团队在组织上独立于产品开发团队。有了这两项原则，相比 YBIYRI，投入 SRE 才能获得前面提到的约 4∶1 的工程工时回报。一方面，SRE 团队可以坚持自己的工作重点和优先级。产品功能需求经常每季度一变甚至更快，而 SRE 团队可以持续投入，提高可靠性，并加快功能交付。另一方面，SRE 工程师也经常转到 Google 的其他软件工程团队，把 SRE 的经验和文化带过去。

<!-- English original
Finally, the first edition of *Site Reliability Engineering* opened with “It is a truth universally acknowledged that systems do not run themselves.” Part of what is so exciting about our current historical moment is that machine learning is becoming increasingly capable of doing, or automating, ever more of the manual production toil that SREs still tend to. The opportunities for ML to multiply the effectiveness of each SRE are legion, including AI agents looking through the codebase to find all the places where remote procedure calls do not include exponential backoff and fixing them; taking postmortem action items and looking for similar patterns or latent booby traps throughout the entire codebase, not just the system being reviewed; performing automated STPA risk analysis for *all* systems, not just the handful we have cycles for now; and so much more. It is a heady time for SRE, and I look forward to our progress over the next decade with both excitement and optimism.
-->

最后，《*站点可靠性工程*》第一版以一句话开篇：「系统不会自己运行，这是举世公认的真理。」如今让人兴奋的是，机器学习（ML）越来越有能力接手 SRE 工程师仍在手动处理的生产运维琐碎事务，或将它们自动化。借助机器学习，每位 SRE 工程师都能大幅提高工作成效。例如，人工智能（AI）智能体可以遍查代码库，找出没有采用指数退避的远程过程调用并加以修复。它们也可以根据事后复盘的行动项，到整个代码库寻找类似模式或潜在隐患，把检查范围扩展到这次复盘所涉系统之外。我们还可以为 *所有* 系统自动开展系统理论过程分析（STPA），评估相关风险。目前靠团队的时间和人力，这项分析只能覆盖少数系统。诸如此类的机会还有很多。SRE 正处在一个令人振奋的时期，我满怀期待，也对未来十年的进展充满信心。

<!-- English original
*Benjamin Treynor Sloss*
-->

*Benjamin Treynor Sloss*

<!-- English original
---

[← Previous](00-06-Dedication.md) · [Contents](00-00-Contents.md) · [Next →](00-08-Preface.md)
-->
