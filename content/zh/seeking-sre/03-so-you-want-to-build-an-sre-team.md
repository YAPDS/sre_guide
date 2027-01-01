{
  "title": "第 3 章　你想组建一支 SRE 团队？",
  "heading": "第 3 章　你想组建一支 SRE 团队？",
  "weight": 9,
  "translationKey": "seeking-sre/03-so-you-want-to-build-an-sre-team",
  "source": "https://learning.oreilly.com/library/view/seeking-sre/9781491978856/ch03.html",
  "previous": "02-interviewing-site-reliability-engineers",
  "following": "04-using-incident-metrics-to-improve-sre-at-scale"
}

> **机器翻译**：本页为机器翻译初稿，部分内容已校订。

<!-- English original
# Chapter 3. So, You Want to Build an SRE Team?
-->

<!-- English original
<a id="ref-socomma_you_want_to_build_an_sre_teamques"></a>
-->

<a id="ref-socomma_you_want_to_build_an_sre_teamques"></a>

<!-- English original
<em>Luke Stone, Google</em>
-->

<em>Luke Stone，Google</em>

<!-- English original
<a id="ref-ch03.html0"></a><a id="ref-ch03.html1"></a>This chapter is for leaders in organizations that are not practicing Site Reliability Engineering (SRE). It’s for the IT managers who are facing disruption from the cloud. It’s for operations directors who are dealing with more and more complexity every day. It’s for CTOs who are building new technical capabilities. You might be thinking about building an SRE team. Is it a good fit for your organization? I want to help you decide.
-->

<a id="ref-ch03.html0"></a><a id="ref-ch03.html1"></a>本章适用于不执业 SRE (SRE) 的组织中的领导者。它适用于面临云端中断的 IT 经理。它适用于每天处理越来越复杂的运营总监。它适用于正在构建新技术能力的 CTO。您可能正在考虑建立一个 SRE 团队。它适合您的组织吗？我想帮助你决定。

<!-- English original
Since 2014, I’ve worked in Google Cloud Platform, and I’ve met at least a hundred leaders in this situation. My first job at Google was before SRE existed, and today I work with cloud customers who are applying SRE in their organizations. I’ve seen SRE teams grow from seeds in many environments. I’ve also seen teams that struggled to find energy and nutrition.
-->

自 2014 年以来，我在 Google Cloud Platform 工作过，在这种情况下我遇到了至少一百个领导者。我在 Google 的第一份工作是在 SRE 存在之前，今天我与在其组织中应用 SRE 的云客户一起工作。我见过 SRE 团队在许多环境中从种子中成长。我还见过那些努力寻找能量和营养的团队。

<!-- English original
So, let’s assume that you want to build an SRE team. Why? I’ve heard some themes that come up over and over. These made-up quotes illustrate the themes:
-->

所以，假设你想建立一个 SRE 团队。为什么？我听说过一遍又一遍地出现的一些主题。这些虚构的引语说明了主题：

<!-- English original
- “My friends think SRE is cool and it would look nifty on my résumé.”
- “I got yelled at the last time we had an outage.”
- “My organization wants more predictable reliability and is willing to pay for it.”
-->

- “我的朋友们认为 SRE 很酷，在我的简历上看起来很漂亮。”
- “上次我们服务中断时，我被大喊大叫了。”
- “我的组织需要更可预测的可靠性，并愿意为此付费。”

<!-- English original
They are cheeky distillations of more nuanced situations, but they might resonate with you. Each one points to several opportunities and pitfalls. Understanding them will help you to figure out how SRE would fit into your organization. Let’s take a look at the real meaning of each one.
-->

它们是对更细微差别的情况的厚颜无耻的蒸馏，但它们可能会引起您的共鸣。每一个都指向几个机会和陷阱。了解它们将帮助您弄清楚 SRE 将如何适合您的组织。让我们来看看每一种的真正含义。

<!-- English original
<a id="ref-choose_sre_for_the_right_reasons"></a>
-->

<a id="ref-choose_sre_for_the_right_reasons"></a>

<!-- English original
## Choose SRE for the Right Reasons
-->

## 出于正确的原因选择 SRE

<!-- English original
> <a id="ref-ch03.html2"></a>“My friends think SRE is cool and it would look nifty on my résumé.”
-->

> <a id="ref-ch03.html2"></a>“我的朋友们认为 SRE 很酷，在我的简历上看起来很漂亮。”

<!-- English original
The first point is about avoiding misconceptions: your organization must understand SRE at a deeper level.
-->

第一点是关于避免误解：您的组织必须更深入地了解 SRE。

<!-- English original
If SRE seems cool to you, congratulations on your excellent taste! It is pretty cool to take something as theoretical as an error budget and apply it to a real-world problem…and to see results. It’s science! It’s engineering!
-->

如果 SRE 对您来说看起来很酷，那么恭喜您的美味！将一些理论作为错误预算并将其应用于现实世界的问题并看到结果是非常酷的。这是科学！这是工程！

<!-- English original
However, in the long run, SRE is not going to thrive in your organization based purely on its current popularity. Every outage will be a test of the team’s ability to deliver real value. The bad news is that it takes a lot of work to build trust around a team that is highly visible when things go disastrously wrong. The good news is that SRE is well designed, detailed, and tested in the real world. It can be the backbone of your plan to achieve the reliability that you need.
-->

但是，从长远来看，SRE 不会仅仅根据其当前的受欢迎程度在您的组织中蓬勃发展。每次中断都将是对团队提供真正价值的能力的测试。坏消息是，当事情发生灾难性的错误时，围绕一个高度可见的团队建立信任需要大量的工作。好消息是 SRE 在现实世界中经过精心设计、详细和测试。它可以成为您计划的支柱，以实现您需要的可靠性。

<!-- English original
So, you can’t count on the coolness to take you very far. A well-functioning SRE team has a culture that develops over time, and it’s going to be a long-term, high-effort project to start a team in your organization. We’re talking months to years. If this is not your idea of fun, you can still get some quick results by adopting a few SRE practices. For example, you can practice consistently writing postmortems and reviewing them with your team. This can be useful, but don’t expect it to have the same impact as adopting the full set of SRE principles.
-->

所以，你不能指望冷静带你走得很远。一个运作良好的 SRE 团队拥有随着时间的推移而发展的文化，在您的组织中组建一个团队将是一个长期、精力充沛的项目。我们正在谈论几个月到几年。如果这不是您对乐趣的想法，您仍然可以通过采用一些 SRE 实践获得一些快速的结果。例如，您可以不断练习编写事后复盘并与您的团队一起审查它们。这可能很有用，但不要指望它会产生与采用全套 SRE 原则相同的影响。

<!-- English original
Similarly, don’t expect to have impact from your SRE team if it is not practicing the SRE approach to production engineering all day, every day. It’s tempting to slap the SRE label on an existing team, change a few job titles, and claim that you’ve taken the first steps. You can probably guess that this is unlikely to succeed because it doesn’t actually change anything about the systems themselves. An SRE team is fundamentally a team of software engineers who are pointed at the reliability problem, so if your organization doesn’t sustain software engineers, it’s not right for SRE. If you have software engineers but can’t focus their energy on an SRE approach to production reliability, you’ll have another flavor of “SRE in name only.”
-->

同样，如果 SRE 没有全天、每天都在实践生产工程的 SRE 方法，请不要期望 SRE 团队会产生影响。很容易给现有团队贴上 SRE 标签，更改一些职位，并声称您已经迈出了第一步。您可能会猜到这不太可能成功，因为它实际上并没有改变系统本身的任何内容。SRE 团队基本上是一个软件工程师团队，他们指出可靠性问题，因此如果您的组织不支持软件工程师，那么它不适合 SRE。如果您有软件工程师，但无法将精力集中在生产可靠性的 SRE 方法上，那么您将拥有另一种“仅名义上的 SRE”的风格。

<!-- English original
An effective SRE team requires a certain environment. There must be support from the ground up, also from the sides and above. You’ll need to get buy-in from the SRE team members themselves, their peers (development teams and other SRE teams), and management. The team will not thrive in isolation. It needs to be integrated into your company’s technical core. Ease of communication matters, so consider physical colocation with development teams or investing in high-quality video conferencing. SRE needs to be at the table for high-level decisions about reliability needs and levels of investment in people and redundant infrastructure.
-->

一个有效的 SRE 团队需要一定的环境。必须从地面向上，也有侧面和上方的支撑。您需要获得 SRE 团队成员、他们的同行（开发团队和其他 SRE 团队）和管理层的支持。团队不会孤立地茁壮成长。它需要集成到您公司的技术核心中。沟通的便利性很重要，因此请考虑与开发团队进行物理托管或投资高质量的视频会议。SRE 需要就人员和冗余基础设施的可靠性需求和投资水平进行高层决策。

<!-- English original
The members of the team must be dedicated and trustworthy to one another. They must be skilled at automation and technical troubleshooting. They must possess the generosity necessary to continually build one another up because SRE is really a team effort and there is a saying: “No heroes.” Avoid teams that have been scraped together from far-flung individuals. It might be better to repurpose a well-functioning team to bootstrap your SRE team.
-->

团队的成员必须彼此敬业且值得信赖。他们必须精通自动化和技术故障排查。他们必须拥有不断建立彼此所需的慷慨，因为 SRE 真的是一个团队的努力，有一句话：“没有英雄。” 避免远方的个人被拼凑在一起的团队。最好重新建立一个功能良好的团队来引导您的 SRE 团队。

<!-- English original
<a id="ref-idm45637755640904"></a>SRE teams interact with other teams, particularly development teams, so these need to be bought in, too. For example, it’s hard to create a blameless postmortem culture if developers or managers are pointing fingers. When paired with an SRE team, a development team should put something of value into the partnership. Here are some examples:
-->

<a id="ref-idm45637755640904"></a>SRE 团队与其他团队（尤其是开发团队）交互，因此也需要购买这些团队。例如，如果开发人员或经理指责，就很难创建不指责的复盘文化。当与 SRE 团队配对时，开发团队应该将一些有价值的东西投入到合作伙伴关系中。以下是一些示例：

<!-- English original
- Fund the team
- Agree to take some on-call shifts
- Give SRE a mechanism to prioritize SRE needs
- Dedicate the best software engineers to the SRE team
-->

- 资助团队
- 同意进行一些随叫随到的轮班
- 给 SRE 一个优先考虑 SRE 需求的机制
- 将最好的软件工程师献给 SRE 团队

<!-- English original
Here’s a recipe for disaster: when the dev team expects the SRE team to “just fix it.” SRE should be empowered to ensure that the software can be operated reliably, and the dev team should be interested in collaborating toward that goal. The developers should be expected to actively participate in production operations—for example, by pairing with SREs or taking a small slice of the SRE team’s operational duties. This will make them aware of the value of the SRE team and also gives some firsthand data about what it’s like to operate the system. It’s also very important for business continuity in case the SRE team needs to “hand back the pager” and stop supporting the system. If the developers cannot or will not take responsibility for some portion of the production engineering tasks, SRE is not going to work.
-->

这是灾难的秘诀：当开发团队期望 SRE 团队“修复它”时。SRE 应该有权确保软件能够可靠地运行，并且开发团队应该有兴趣协作实现这一目标。应该期望开发人员积极参与生产运营——例如，通过与 SRE 配对或承担 SRE 团队的一小部分运营职责。这将使他们了解 SRE 团队的价值，并提供一些关于操作系统的第一手数据。如果 SRE 团队需要“收回寻呼机”并停止支持系统，这对于业务连续性也非常重要。如果开发人员不能或不会对某些生产工程任务负责，则 SRE 将无法工作。

<!-- English original
SRE thrives in an environment of open, effective communication. It will be very difficult if the SRE team is excluded from the conversations about the future of the product or service. This can be unintentional friction, for example if the SRE team is in a remote location, works in a different time zone, or uses another language (spoken or programming language, that is). It’s even worse if the SRE team is local but excluded from planning or social events.
-->

SRE 在开放、有效的沟通环境中茁壮成长。如果 SRE 团队被排除在关于产品或服务未来的对话之外，这将是非常困难的。这可能是无意的摩擦，例如，如果 SRE 团队位于远程位置、在不同的时区工作或使用其他语言（即口语或编程语言）。如果 SRE 团队是本地的但被排除在计划或社交活动之外，情况会更糟。

<!-- English original
But wait, I thought SRE was obviously cool! I mean, look at SREcon attendance growing every year, and the SRE book’s a best-seller. At Google, SREs wear awesome bomber jackets and they have a logo with a dragon on it. Super cool!
-->

但是等等，我认为 SRE 显然很酷！我的意思是，看看 SRECON 的出勤率每年都在增长，这本书是畅销书。在 Google，SRE 穿着很棒的飞行员夹克，上面有一个带有龙的标志。超级酷！

<!-- English original
If you want to make SRE successful in your organization, it definitely helps to make it cool. That doesn’t mean it needs to be elitist or exclusive. There will be a tendency for other teams to reject SRE if they don’t understand it, so it’s very important to get all technical leaders to introduce the concepts and the people into their teams. You might be willing to try a rotation program between dev and SRE, or a policy whereby people can freely transfer between dev and SRE teams. It’s about building personal relationships and treating SRE as equals.
-->

如果您想让 SRE 在您的组织中取得成功，这绝对有助于让它变得酷。这并不意味着它需要是精英或排他的。如果其他团队不理解 SRE，他们会倾向于拒绝 SRE，因此让所有技术领导者将这些概念和人员引入他们的团队非常重要。您可能愿意尝试 Dev 和 SRE 之间的轮换计划，或者人们可以在 Dev 和 SRE 团队之间自由转移的政策。这是关于建立个人关系和平等对待 SRE。

<!-- English original
At a higher level, the executive leadership must be willing to back up the SRE team when it is acting according to its principles, even when the world appears to be on fire. Leadership must defer to SREs who are managing a live incident. They must be willing to sign off on [Service-Level Objectives (SLOs)](https://landing.google.com/sre/book/chapters/service-level-objectives.html), meaning that they are taking responsibility for defending some amount of downtime as acceptable. They must be willing to enforce error budgets, meaning enforcing consequences like feature freezes when budgets are exceeded.<a id="ref-idm45637755637320"></a>
-->

在更高的层次上，行政领导层必须愿意在 SRE 团队按照其原则行事时支持 SRE 团队，即使世界似乎着火了。领导必须服从管理实时事件的 SRE。他们必须愿意签署 [服务等级目标 (SLO)](https://landing.google.com/sre/book/chapters/service-level-objectives.html)，这意味着他们负责捍卫一些可接受的停机时间。他们必须愿意执行错误预算，这意味着在超出预算时执行功能冻结等后果。<a id="ref-idm45637755637320"></a>

<!-- English original
<a id="ref-orienting_to_a_data_driven_approach"></a>
-->

<a id="ref-orienting_to_a_data_driven_approach"></a>

<!-- English original
## Orienting to a Data-Driven Approach
-->

## 面向数据驱动的方法

<!-- English original
> “I got yelled at the last time we had an outage.”
-->

> “上次我们服务中断时，我被大喊大叫了。”

<!-- English original
<a id="ref-idm45637755627368"></a><a id="ref-idm45637755624920"></a>This point is about recognizing that an organization is compatible with SRE only if it’s driven by facts and data.
-->

<a id="ref-idm45637755627368"></a><a id="ref-idm45637755624920"></a>这一点是为了认识到一个组织只有在事实和数据驱动的情况下才与 SRE 兼容。

<!-- English original
My grandfather was not an SRE. He was a truck driver and an entrepreneur. At one point in the 1950s he invested in a novel gadget: an alarm clock that turns off when the user screams. Very effective for getting everyone up in the morning. It’s the only machine I’ve ever seen that does the right thing when you yell at it.
-->

我的祖父不是 SRE。他是一名卡车司机和企业家。在 1950 年代的某个时刻，他投资了一种新颖的小工具：当用户尖叫时会关闭的闹钟。非常有效地让每个人早上起床。当你对它大喊大叫时，它是我见过的唯一一台做正确事情的机器。

<!-- English original
<a id="ref-idm45637755633384"></a><a id="ref-idm45637755619544"></a>If your organization reacts to engineering problems by applying emotion, it’s not ready for SRE. People will need to keep cool heads in order to get to the bottom of increasingly difficult reliability problems. When people feel threatened, they are motivated to hide information, and SRE requires an open and collaborative atmosphere. For example, some teams give awards, not punishment, to people who take responsibility for causing an outage, <em>if</em> they follow up with an appropriate incident response and postmortem.
-->

<a id="ref-idm45637755633384"></a><a id="ref-idm45637755619544"></a>如果您的组织通过应用情感对工程问题做出反应，那么它还没有为 SRE 做好准备。人们需要保持冷静的头脑，才能找到日益困难的可靠性问题。当人们感到受到威胁时，他们有动力隐藏信息，SRE 需要一种开放和协作的氛围。例如，一些团队会对对导致中断负责的人给予奖励而不是惩罚，<em>如果</em> 他们跟进适当的事件响应和事后复盘。

<!-- English original
Be alert for signs of maturity like focus on long-term benefits, incremental improvement, and acknowledgment of existing problems. If people can face problems, a blameless postmortem culture can take root. If they want to measure the pace of improvement, SLOs and error budgets will work. If they are willing to invest, automation will thrive and toil melts away.
-->

警惕成熟的迹象，例如关注长期利益、渐进式改进和对现有问题的承认。如果人们可能面临问题，不指责的复盘文化可以扎根。如果他们想衡量改进的速度，SLO 和错误预算将起作用。如果他们愿意投资，自动化将蓬勃发展，琐碎事务将消失。

<!-- English original
A good sign is the use of objective metrics to drive business discussions. People agree ahead of time on the desired, measurable outcomes, and then periodic reviews check the numbers and adjust as necessary. If you have seen a scenario in which someone’s review was full of bad news, and the group’s reaction was to offer help, the culture might be right for SRE.
-->

一个好兆头是使用客观指标来推动业务讨论。人们提前就期望的、可衡量的结果达成一致，然后定期审查检查数字并根据需要进行调整。如果您看到某人的评论充满了坏消息，并且该小组的反应是提供帮助，那么这种文化可能适合 SRE。

<!-- English original
Another good sign of maturity is when the organization can reward “landings” (e.g., automation in production providing measurable savings) instead of “launches” (like a new, shiny tool). Do you reward significant clean-ups and grunge work that improves maintainability and operational effectiveness?
-->

成熟的另一个好兆头是组织可以奖励“着陆”（例如，生产中的自动化提供可衡量的节约）而不是“发射”（就像一个新的、闪亮的工具）。您是否奖励提高可维护性和运营效率的重大清理和垃圾工作？

<!-- English original
SRE relies on a fact-based approach, like hard science. It can take time to get some difficult facts, like the root cause of an outage or an analysis of when the current capacity will be inadequate. It’s very important that these facts get the respect they deserve. Look for people who are patient about gathering the facts. Look for people who question assumptions and demand hard evidence. Avoid people who don’t have the focus or the interest to get to the bottom of a complex technical situation.
-->

SRE 依赖于基于事实的方法，例如硬科学。获得一些困难的事实可能需要时间，例如中断的根本原因或对当前容量何时不足的分析。这些事实得到他们应得的尊重是非常重要的。寻找对收集事实有耐心的人。寻找质疑假设并要求确凿证据的人。避免那些没有专注或没有兴趣的人来深入了解复杂的技术情况。

<!-- English original
People across your organization will need to put their trust in the SRE process as their chosen tool for managing reliability. They will need to stick to the process and live with the reliability goals that they originally agreed to. An SLO and an error budget are like a contract with performance targets and consequences. Sticking to this contract in the face of an incident requires a cool head. It needs to be OK for SRE to say, “errors increased, but stayed within SLO, so this is not an emergency.”
-->

您组织中的人员将需要信任 SRE 流程，作为他们选择的管理可靠性工具。他们需要坚持这个过程，并遵守他们最初同意的可靠性目标。SLO 和错误预算就像具有绩效目标和后果的合同。面对事件，坚持这份合同需要冷静的头脑。SRE 需要说：“错误增加，但保持在 SLO 中，所以这不是紧急情况。”

<!-- English original
<a id="ref-commitment_to_sre"></a>
-->

<a id="ref-commitment_to_sre"></a>

<!-- English original
## Commitment to SRE
-->

## 对 SRE 的承诺

<!-- English original
> <a id="ref-idm45637755608232"></a>“My organization wants more predictable reliability and is willing to pay for it.”
-->

> <a id="ref-idm45637755608232"></a>“我的组织需要更可预测的可靠性，并愿意为此付费。”

<!-- English original
This brings us to the last point: your organization must be willing to invest the attention and resources required to sustain an SRE team.
-->

这将我们带到了最后一点：您的组织必须愿意投入所需的注意力和资源来维持 SRE 团队。

<!-- English original
SRE can be expensive. You’ll want to be sure about what you’re getting from it. A sustainable SRE team needs enough people to cover on-call duties without getting burned out, and enough people to have cycles for automation, tooling, and other production engineering projects. They will also need enough people to respond to the service’s myriad operational needs that come up. If the team is understaffed, even by a little, the most talented people will leave and you won’t achieve your goal. There is a minimum team size necessary to carry SRE responsibilities for a system. This doesn’t make sense for smaller systems, so some things will be out of scope for the SRE team. They are not expected to solve everyone’s problems.
-->

SRE 可能很昂贵。你会想确定你从中得到了什么。一个可持续的 SRE 团队需要足够多的人来承受值班职责而不会被烧毁，而有足够的人来进行自动化、工具和其他生产工程项目的循环。他们还需要足够的人来响应该服务的无数运营需求。如果团队人手不足，即使是一点点，最有才华的人就会离开，你将无法实现你的目标。对系统承担 SRE 职责所需的最低团队规模。这对于较小的系统没有意义，因此有些事情将超出 SRE 团队的范围。他们不希望解决每个人的问题。

<!-- English original
Many people think that SRE is about continually increasing reliability, forever, asymptotically approaching 100%. That could be your goal, but at some point, you’ll get diminishing returns on your resources. SRE is really about managing your reliability so that it doesn’t get in the way of other business goals. The organization must be able to accept reliability under 100%—because no systems are perfect. Some amount of downtime must be anticipated, accepted, and even embraced. Reluctance to face this reality is the single most significant barrier to adopting SRE.
-->

许多人认为 SRE 是关于不断提高可靠性的，永远，渐近地接近 100%。这可能是你的目标，但在某些时候，你的资源会获得递减的回报。SRE 实际上是关于管理您的可靠性，以便它不会妨碍其他业务目标。组织必须能够接受低于 100% 的可靠性——因为没有系统是完美的。一定程度的停机时间必须被预料到，接受，甚至被接受。不愿面对这一现实是采用 SRE 的最重要障碍。

<!-- English original
What goals would be more important than reliability? When technology is a differentiator to the business. Where innovation is important. In these cases, you might want a product development team going as fast as possible—and it would be worthwhile to have an SRE team providing some reliability guardrails. For example, SRE could provide a deployment system with canary servers and easy rollbacks.
-->

什么目标比可靠性更重要？当技术是业务的差异化因素时。创新很重要的地方。在这些情况下，您可能希望产品开发团队尽可能快地进行——并且有一个 SRE 团队提供一些可靠性护栏是值得的。例如，SRE 可以为部署系统提供 Canary 服务器和轻松回滚。

<!-- English original
SRE can fit into your organization if you have enough discipline to trust the process. At first, it seems like SRE establishes another set of constraints. But, actually, people gain freedom when they adopt practices like SLOs and blameless postmortems. An SLO is a codification of clear expectations. It allows local optimizations and empowers people to reason about the reliability impacts of their decisions. A blameless postmortem is explicit permission to point out things that went wrong. It allows you to begin to address the root cause of your reliability issues. These are powerful tools. Like all good tools, they require training and maintenance. And, of course, they should be used according to their design and best purpose.
-->

如果您有足够的纪律来信任流程，SRE 可以融入您的组织。起初，似乎 SRE 建立了另一组约束。但是，实际上，当人们采用 SLO 和不指责的复盘等实践时，他们会获得自由。SLO 是明确期望的编纂。它允许本地优化，并使人们能够推断其决策的可靠性影响。不指责的复盘明确允许指出出现问题的情况。它允许您开始解决可靠性问题的根本原因。这些是强大的工具。像所有好的工具一样，它们需要培训和维护。当然，它们应该根据它们的设计和最佳目的使用。

<!-- English original
<a id="ref-making_a_decision_about_sre"></a>
-->

<a id="ref-making_a_decision_about_sre"></a>

<!-- English original
## Making a Decision About SRE
-->

## 做出关于 SRE 的决定

<!-- English original
<a id="ref-idm45637755602456"></a>I hope this chapter has given you some perspective on whether SRE is a good fit for your organization. The steps for actually starting the team can be covered in another chapter, or perhaps another book! If you’re still not sure whether SRE is right for you, here are some ideas for gathering more information:
-->

<a id="ref-idm45637755602456"></a>我希望本章能让您了解 SRE 是否适合您的组织。实际启动团队的步骤可以在另一章或另一本书中介绍！如果您仍然不确定 SRE 是否适合您，以下是收集更多信息的一些想法：

<!-- English original
- Find some influential people in your organization (leaders and old-timers, for example) and have them read the first few chapters of the [original SRE book](https://landing.google.com/sre/book/index.html). Do the ideas resonate? Does SRE seem realistic?
- Brainstorm some SLOs for your service. Test them with the people who are responsible for the user experience. Play “what if” with a few scenarios, like unplanned outages of various durations, planned maintenance for a feature, and degraded service.
- Try to think of a mature, important system with which to start. Are there clear reliability metrics? Is it clear who would decide on the SLOs and error budget?
- Imagine that you’ve built an SRE team. How do you tell if it’s working well? More reliability with fewer people? At greater release velocity? Something that’s measurable.
-->

- 在您的组织中找到一些有影响力的人（例如领导者和老前辈），并让他们阅读 [原始 SRE 书籍](https://landing.google.com/sre/book/index.html) 的前几章。这些想法会引起共鸣吗？sre 看起来很现实吗？
- 为您的服务集思广益。与负责用户体验的人员一起测试。在一些场景中播放“如果”，例如不同持续时间的计划外中断、功能的计划维护和降级服务。
- 试着想一个成熟的、重要的系统来开始。是否有明确的可靠性指标？是否清楚谁来决定 SLO 和错误预算？
- 想象一下，您已经建立了一个 SRE 团队。你怎么判断它是否运行良好？更少的人更可靠？以更高的释放速度？可衡量的东西。

<!-- English original
You are now well armed with questions to help you evaluate the possibility of SRE in your organization. Be sure to include your colleagues and stakeholders while you are gathering data and deliberating. This decision is too big to be taken by one person. Working together, you can make a wise decision on starting your SRE team. Good luck!<a id="ref-idm45637755606744"></a><a id="ref-idm45637755592264"></a>
-->

您现在拥有丰富的问题，可以帮助您评估组织中 SRE 的可能性。在收集数据和深思熟虑时，请务必包括您的同事和利益相关方。这个决定太大了，不能被一个人做出。一起工作，您可以在启动您的 SRE 团队时做出明智的决定。祝你好运!<a id="ref-idm45637755606744"></a><a id="ref-idm45637755592264"></a>

<!-- English original
<a id="ref-idm45637755594872"></a>
-->

<a id="ref-idm45637755594872"></a>

<!-- English original
## Contributor Bio
-->

## 贡献者经历

<!-- English original
Luke Stone joined Google in 2002 as the first technical support engineer for AdSense. He witnessed SRE’s impact on Google from the beginning and joined Google SRE as a founding member of the Customer Reliability Engineering team. Before Google, Luke was a system administrator and developer in academic and nonprofit organizations, and studied computer science at Stanford.
-->

Luke Stone 于 2002 年加入 Google，成为 AdSense 的第一位技术支持工程师。他从一开始就见证了 SRE 对 Google 的影响，并作为客户可靠性工程团队的创始成员加入了 Google SRE。在 Google 之前，卢克是学术和非营利组织的系统管理员和开发人员，并在斯坦福大学学习计算机科学。
