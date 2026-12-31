{
  "title": "第 19 章 SRE：跨越组织边界",
  "heading": "第 19 章 SRE：跨越组织边界",
  "weight": 29,
  "translationKey": "sre-workbook/19-sre-reaching-beyond-your-walls",
  "source": "https://learning.oreilly.com/library/view/the-site-reliability/9781492029496/ch19.html",
  "previous": "18-sre-engagement-model",
  "following": "20-sre-team-lifecycles"
}

> **机器翻译**：本页为机器翻译初稿，部分内容已校订。

<!-- English original
# Chapter 19. SRE: Reaching Beyond Your Walls
-->

<!-- English original
<a id="ref-sre_reaching_beyond_your_walls"></a>
-->

<a id="ref-sre_reaching_beyond_your_walls"></a>

<!-- English original
<em>By Dave Rensin<br> with Betsy Beyer, Niall Richard Murphy, and Liz Fong-Jones</em>
-->

<em>作者：Dave Rensin<br> 协作：Betsy Beyer, Niall Richard Murphy, and Liz Fong-Jones</em>

<!-- English original
It has been 14 years since we started practicing SRE at Google.<a id="ref-ix_SREreach"></a> Some of what has come in that time seems obvious in retrospect, while other developments came as something of a shock. The past two years since the publication of [our first SRE book](http://bit.ly/2kIcNYM) have been especially interesting. The number of companies now practicing the SRE discipline and the amount of time we spend talking about it at conferences and with customers has grown beyond anything we previously imagined.
-->

我们在 Google 开始实践 SRE 至今已有 14 年。<a id="ref-ix_SREreach"></a>回头看，有些变化似乎理所当然，有些则着实出人意料。自[第一本 SRE 著作](http://bit.ly/2kIcNYM)出版以来的这两年尤其有意思。无论是实践 SRE 的公司数量，还是我们在会议上和与客户交流时花在讨论 SRE 上的时间，都远远超出了当初的想象。

<!-- English original
That change in particular—the rapid expansion of the non-Google ecosystem around SRE—is the most exciting development, but it makes predicting the future of the SRE profession more difficult. Still, in our own SRE work at Google we are starting to see some trends that might inform an outline of the profession’s future. This chapter represents our effort to share what we, along with our SRE coworkers around the globe, have seen, and what we have concluded so far.
-->

尤其是这种变化——围绕 SRE 的非 Google 生态系统的快速扩展——是最令人兴奋的发展，但它使预测 SRE 专业的未来变得更加困难。尽管如此，在我们自己在 Google 的 SRE 工作中，我们开始看到一些趋势，这些趋势可能会为该行业的未来概述提供信息。本章代表了我们努力分享我们与全球 SRE 同事所看到的内容以及我们迄今为止的结论。

<!-- English original
<a id="ref-truths_we_hold_to_be_self_evident"></a>
-->

<a id="ref-truths_we_hold_to_be_self_evident"></a>

<!-- English original
<a id="sec-1"></a>
-->

<a id="sec-1"></a>

<!-- English original
## Truths We Hold to Be Self-Evident
-->

## 我们认为不言自明的道理

<!-- English original
The only way to make any useful sense of the future is to start with a set of principles and work forward. Some of what follows should be uncontroversial. Other bits, not so much. In every case, though, these principles are based on real things [we’re seeing in the world](http://bit.ly/2JcAIKg).
-->

要对未来作出有意义的判断，唯一的办法是从一组原则出发，逐步推演。下面有些原则大概不会引起争议，另一些则未必。不过，每一条原则都有[现实中观察到的事实](http://bit.ly/2JcAIKg)作为依据。

<!-- English original
<a id="ref-reliability_is_the_most_important_feature"></a>
-->

<a id="ref-reliability_is_the_most_important_feature"></a>

<!-- English original
<a id="sec-2"></a>
-->

<a id="sec-2"></a>

<!-- English original
### Reliability Is the Most Important Feature
-->

### 可靠性是最重要的功能

<!-- English original
People don’t normally disagree much with us when we assert that “reliability is the most important feature of<a id="ref-idm140087952428528"></a> any system”—as long as we take care to point out that “reliability” often covers a wide area.
-->

当我们断言“可靠性是<a id="ref-idm140087952428528"></a>任何系统的最重要特征”时，人们通常不会与我们分歧——只要我们注意指出“可靠性”通常涵盖广泛的范围。

<!-- English original
The argument is simple enough:
-->

论证很简单：

<!-- English original
- If a system isn’t reliable, users won’t trust it.
- If users don’t trust a system, when given a choice, they won’t use it.
- Since all software systems are governed by network effects, if a system has no users, it’s worth nothing.
- You are what you measure, so choose your metrics carefully.
-->

- 如果系统不可靠，用户将不会信任它。
- 如果用户不信任一个系统，当有选择时，他们将不会使用它。
- 由于所有软件系统都受网络效应的约束，如果一个系统没有用户，那就一文不值。
- 你就是你所衡量的，所以要仔细选择你的指标。

<!-- English original
<a id="ref-your_userscomma_not_your_monitoringcomma"></a>
-->

<a id="ref-your_userscomma_not_your_monitoringcomma"></a>

<!-- English original
<a id="sec-3"></a>
-->

<a id="sec-3"></a>

<!-- English original
### Your Users, Not Your Monitoring, Decide Your Reliability
-->

### 用户体验决定可靠性，监控无法代替用户判断

<!-- English original
Since the value of a system is related to its users, it stands to reason that the only measure of reliability that matters<a id="ref-idm140087952416080"></a><a id="ref-idm140087952414560"></a> is how your users experience reliability. <a id="ref-idm140087952412192"></a>If your user is worried that your platform is responsible for instability they’re experiencing, then telling them “our monitoring looks fine; the problem must be on your end” won’t make them any less grumpy. <a id="ref-idm140087952412912"></a>They’re experiencing your system as unstable, and that’s what they will remember when the time comes to choose between you and your competitor. (This phenomenon is called the [peak-end rule](http://bit.ly/2sy1jul).)
-->

由于系统的价值与其用户相关，因此重要的是衡量可靠性的唯一指标<a id="ref-idm140087952416080"></a><a id="ref-idm140087952414560"></a> 是用户如何体验可靠性。<a id="ref-idm140087952412192"></a>如果你的用户担心你的平台对他们所经历的不稳定负责，那么告诉他们“我们的监控看起来不错；问题一定是在你的问题上”不会让他们变得不那么脾气暴躁。<a id="ref-idm140087952412912"></a>他们正在经历你的系统不稳定，这就是他们在你和竞争对手之间做出选择时会记住的。（这种现象称为[峰值规则](http://bit.ly/2sy1jul)。）

<!-- English original
Your monitoring, logs, and alerting are valuable only insofar as they help you notice problems before your customers do.
-->

你的监控、日志和告警仅在帮助你在客户之前发现问题时才有价值。

<!-- English original
<a id="ref-if_you_run_a_platformcomma_then_reliabili"></a>
-->

<a id="ref-if_you_run_a_platformcomma_then_reliabili"></a>

<!-- English original
<a id="sec-4"></a>
-->

<a id="sec-4"></a>

<!-- English original
### If You Run a Platform, Then Reliability Is a Partnership
-->

### 运营平台需要与客户共同保障可靠性

<!-- English original
<em>If</em> the only way for someone to use your system is via a visual user interface (e.g., a web page) <em>and</em> your system is consumed only <a id="ref-idm140087952405648"></a>by actual human beings (as opposed to machines), <em>then</em> the reliability your users experience is almost exclusively tied to the job you do as an SRE keeping your system healthy.
-->

<em>如果</em> 某人使用你的系统的唯一方法是通过可视化用户界面（例如，网页） <em>和</em> 你的系统仅被实际人（与机器相反）消耗 <a id="ref-idm140087952405648"></a>，<em>然后</em>你的用户体验的可靠性几乎完全与你作为 SRE 保持系统健康的工作相关。

<!-- English original
However, once you add an API and some of your “users” are actually other machines, you are running a platform and the rules change.<a id="ref-idm140087952403744"></a>
-->

但是，一旦你添加了一个 API 并且你的一些“用户”实际上是其他机器，你就会运行一个平台并且规则会发生变化。<a id="ref-idm140087952403744"></a>

<!-- English original
When your product acts as a platform, the reliability your users experience isn’t limited to the choices you make. Reliability becomes a partnership. If your users build or operate a system on your platform that never achieves better than 99% availability—even if you’re running your platform at 99.999% availability—then their [<em>best-case</em> experience](http://bit.ly/2HbIiDl) is 98.99901%.
-->

当你的产品充当平台时，你的用户体验的可靠性不仅限于你做出的选择。可靠性成为一种伙伴关系。如果你的用户在你的平台上构建或操作一个无法达到 99% 可用性的系统——即使你以 99.999% 的可用性运行你的平台，那么他们的 [<em>best-case</em> 经验](http://bit.ly/2HbIiDl) 是 98.99901%。

<!-- English original
The choices these users make directly affect the experience they have and associate with your service. You might not like it, but they will hold you accountable for whatever they experience—even if it’s not “your fault.”
-->

这些用户做出的选择直接影响他们的体验并与你的服务相关联。你可能不喜欢它，但他们会让你对他们所经历的一切负责——即使这不是“你的错”。

<!-- English original
<a id="ref-everything_important_eventually_becomes_a"></a>
-->

<a id="ref-everything_important_eventually_becomes_a"></a>

<!-- English original
<a id="sec-5"></a>
-->

<a id="sec-5"></a>

<!-- English original
### Everything Important Eventually Becomes a Platform
-->

### 重要的系统最终都会成为平台

<!-- English original
Since the value of your system increases with the number of people using it, you will want to find ways to reach other large established user pools.<a id="ref-idm140087952399552"></a> As you attract more users, other software systems will want to reach your audience, too.
-->

由于你的系统的价值随着使用它的人数而增加，你将希望找到方法来访问其他大型已建立的用户池。<a id="ref-idm140087952399552"></a> 随着你吸引更多用户，其他软件系统也会希望接触到你的受众。

<!-- English original
This is when other companies start making their machines talk to your machines via APIs.<a id="ref-idm140087952392960"></a> If your system is even remotely popular, integration is an inevitable step in your evolution.
-->

这是其他公司开始让他们的机器通过 API 与你的机器交谈的时候。<a id="ref-idm140087952392960"></a> 如果你的系统甚至是远程流行，集成是你进化中不可避免的步骤。

<!-- English original
Even if you decide that you don’t care about other user communities, and decide to never create a machine-consumable API, you still won’t be able to avoid this future. Other people will simply [wrap](http://bit.ly/2JoZwlR) your UI into a machine API and consume it. The only difference is that you’ll have no control over the outcome.
-->

即使你决定不关心其他用户社区，并决定永远不要创建机器消耗的 API，你仍然无法避免这种未来。其他人会简单地将[包装](http://bit.ly/2JoZwlR)你的 UI 放入机器 API 中并使用它。唯一的区别是你无法控制结果。

<!-- English original
Once your system becomes a gateway to a large collection of users, it becomes valuable. APIs—official or unofficial—will be a part of your future.
-->

一旦你的系统成为大量用户的门户，它就变得很有价值。API——官方或非官方的——将成为你未来的一部分。

<!-- English original
<a id="ref-when_your_customers_have_a_hard_timecomma"></a>
-->

<a id="ref-when_your_customers_have_a_hard_timecomma"></a>

<!-- English original
<a id="sec-6"></a>
-->

<a id="sec-6"></a>

<!-- English original
### When Your Customers Have a Hard Time, You Have to Slow Down
-->

### 客户遇到困难时，你也要放慢脚步

<!-- English original
When your customers have a hard time, their<a id="ref-idm140087952388256"></a> frustration turns into friction for you. <a id="ref-idm140087952386848"></a>Even if you don’t have traditional modes of support (trouble tickets, email, phone, etc.), you will still spend time triaging questions and responding to complaints via StackOverflow, or even Twitter, Facebook, and other social platforms.
-->

当你的客户遇到困难时，他们的 <a id="ref-idm140087952388256"></a> 挫折会对你产生摩擦。<a id="ref-idm140087952386848"></a>即使你没有传统的支持模式（故障单、电子邮件、电话等），你仍然会花时间通过 StackOverflow 甚至 Twitter、Facebook 和其他社交平台来分类问题和回应投诉。

<!-- English original
Whatever energy you put into helping users past their difficult moments is energy you can’t invest in advancing your system. We have seen many teams (and companies) allow their time to be slowly absorbed by break/fix customer problems—leaving an ever-diminishing innovation budget. These teams are consumed by toil.
-->

无论你投入多少精力帮助用户度过困难时刻，你都无法投入到推进系统的能量。我们已经看到许多团队（和公司）让他们的时间慢慢地被中断/修复客户问题所吸收——留下不断减少的创新预算。这些团队被琐碎事务消耗。

<!-- English original
Once in this state, it’s hard to dig out (see [Chapter 6](06-eliminating-toil.md#ref-eliminating_toil)). A better plan is to get ahead of the impending toil.<a id="ref-idm140087952379120"></a> You might be reading this and thinking, <em>Gee, I’m on an internal platform team. This doesn’t apply to me!</em>
-->

一旦处于这种状态，就很难挖掘（参见 [第 6](06-eliminating-toil.md#ref-eliminating_toil) 章）。一个更好的计划是领先于即将到来的琐碎事务。<a id="ref-idm140087952379120"></a> 你可能正在阅读这篇文章并思考，<em>，我是一个内部平台团队。这不适用于我！</em>

<!-- English original
We’re sorry to inform you that this <em>doubly</em> applies to you! In your case, your customers are the consumers of your system within your company.
-->

很遗憾地通知你，这 <em>双重</em> 适用于你！在你的情况下，你的客户是你公司内系统的消费者。

<!-- English original
This leads us to the next conclusion.
-->

这引出了下一个结论。

<!-- English original
<a id="ref-you_will_need_to_practice_sre_with_your_c"></a>
-->

<a id="ref-you_will_need_to_practice_sre_with_your_c"></a>

<!-- English original
<a id="sec-7"></a>
-->

<a id="sec-7"></a>

<!-- English original
### You Will Need to Practice SRE with Your Customers
-->

### 你需要和客户一起实践 SRE

<!-- English original
If you want your customers to design and operate reliable systems using your platform, you have to teach them how to do it.<a id="ref-idm140087952378240"></a><a id="ref-idm140087952376736"></a> Yes, this includes your <em>internal</em> customers, too. Just because you work on an internal platform team doesn’t mean you escape this dynamic—in fact, you’re likeliest to run into it first.
-->

如果你希望你的客户使用你的平台设计和操作可靠的系统，你必须教他们如何做到这一点。<a id="ref-idm140087952378240"></a><a id="ref-idm140087952376736"></a> 是的，这也包括你的 <em>Internal</em> 客户。仅仅因为你在一个内部平台团队中工作并不意味着你逃避了这种动态——事实上，你最有可能首先遇到它。

<!-- English original
Even if you could perfectly distill that information into highly scaled one-to-many forms (books, blog posts, architecture diagrams, videos, etc.), you still need a way to figure out what content and training to include. As you grow and improve your platform, those lessons will change. You will always need a way to keep these resources from getting stale.
-->

即使你可以将这些信息完美地提炼成高度规模的一对多形式（书籍、博客文章、架构图、视频等），你仍然需要一种方法来确定要包含哪些内容和培训。随着你的平台的成长和改进，这些教训将发生变化。你将始终需要一种方法来防止这些资源变得陈旧。

<!-- English original
The best way to learn these lessons is to “do SRE” with your customers.
-->

学习这些课程的最佳方法是与客户“做”。

<!-- English original
That doesn’t necessarily mean you need to take the pagers for your customers’ systems, but you do need to undertake most of the work that normally leads up to pager handoff (meaning the system has met certain minimum viable reliability requirements), with at least a representative sample of your users.
-->

这并不一定意味着你需要为客户的系统获取值班告警，但你确实需要承担通常导致值班告警切换的大部分工作（意味着该系统已满足某些最低可行的可靠性要求），至少有一个代表性的用户样本。

<!-- English original
<a id="ref-how_to_sre_with_your_customers"></a>
-->

<a id="ref-how_to_sre_with_your_customers"></a>

<!-- English original
<a id="sec-8"></a>
-->

<a id="sec-8"></a>

<!-- English original
## How to: SRE with Your Customers
-->

## 如何与客户共同实践 SRE

<!-- English original
The idea of walking an SRE journey with your customers might seem a little daunting.<a id="ref-ix_cusSRE"></a> You’re probably reading this book because you’re not entirely sure how to walk it yourself! No worries. It’s possible to do both at the same time. In fact, the former can help you accelerate the latter.
-->

与客户一起踏上 SRE 旅程的想法似乎有点令人生畏。<a id="ref-ix_cusSRE"></a> 你可能正在阅读这本书，因为你不完全确定如何自己行走！不用担心。可以同时做这两件事。事实上，前者可以帮助你加速后者。

<!-- English original
Here are the steps we like to follow. They work pretty well for us, and we think they’ll be useful for you, too.
-->

以下是我们喜欢遵循的步骤。它们对我们很有效，我们认为它们对你也很有用。

<!-- English original
<a id="ref-step_1_slos_and_slis_are_how_you_speak"></a>
-->

<a id="ref-step_1_slos_and_slis_are_how_you_speak"></a>

<!-- English original
<a id="sec-9"></a>
-->

<a id="sec-9"></a>

<!-- English original
### Step 1: SLOs and SLIs Are How You Speak
-->

### 第一步：用 SLO 和 SLI 沟通

<!-- English original
You want your customers to perceive your system as reliable. <a id="ref-idm140087952364992"></a>Otherwise, you risk losing them. It stands to reason, therefore, that you should care a lot about <em>how</em> they form those opinions. What do they measure? How do they measure it? Most importantly, what [promises](https://oreil.ly/2snieke) are they making to <em>their</em> customers?
-->

你希望你的客户认为你的系统是可靠的。<a id="ref-idm140087952364992"></a>否则，你可能会失去它们。因此，你应该非常关心<em>如何</em>他们形成这些意见。他们测量什么？他们如何衡量它？最重要的是，什么[承诺](https://oreil.ly/2snieke)他们在做<em>其</em>客户？

<!-- English original
Your life will be a lot better if your customers measure SLIs and [alert on SLOs](http://bit.ly/2KNCD9F), and if they share those measurements with you. Otherwise, you will spend a lot of energy in conversations like this:
-->

如果你的客户测量 SLI 并且[SLO 上的告警](http://bit.ly/2KNCD9F)，如果他们与你分享这些测量结果。否则，你将在这样的对话中花费大量精力：

<!-- English original
> <strong>Customer:</strong> API call X usually takes time T, but now it’s taking time U. I think you are having a problem. Please look into it and get back to me immediately.
>
> <strong>You:</strong> That performance seems in line with what we expect, and everything looks fine on our end. Is it a problem if API call X takes this long?
>
> <strong>Customer:</strong> I don’t know. It doesn’t usually take this long, so obviously something has changed and we’re worried about it.
-->

> <strong>客户：</strong> API 调用 X 通常需要时间 T，但现在需要时间 U。我认为你遇到了问题。请调查并立即回复我。
>
> <strong>你：</strong> 表现似乎符合我们的预期，一切看起来都很好。如果 API 调用 X 需要这么长时间，这是一个问题吗？
>
> <strong>客户：</strong> 我不知道。它通常不会花这么长时间，所以显然有些事情发生了变化，我们很担心。

<!-- English original
This conversation will go round in circles and never reach a satisfactory answer. You will either spend a lot of time convincing your customer that they shouldn’t care, or you will spend a lot of time root-causing the change so you can convince your customer they shouldn’t care. In either case, you’re spending a lot of effort that you could be using elsewhere.
-->

这次谈话将转圈，永远无法得到令人满意的答案。你要么花很多时间说服你的客户他们不应该关心，要么你会花很多时间来推动改变，这样你就可以说服你的客户不应该在意。在任何一种情况下，你都在花费大量精力来使用其他地方。

<!-- English original
The root cause of this problem is that the customer isn’t using SLOs to figure out if they should care about the performance they’re seeing. They’re just noticing an unexpected change and deciding to worry about it. Remember, in the absence of a stated SLO, your customer will inevitably invent one and not tell you until you don’t meet it! You’d much rather have this conversation:
-->

这个问题的根本原因是客户没有使用 SLO 来确定他们是否应该关心他们所看到的性能。他们只是注意到一个意想不到的变化并决定担心它。请记住，在没有规定的 SLO 的情况下，你的客户将不可避免地发明一个，并且在你没有遇到它之前不会告诉你！你更愿意进行这种对话：

<!-- English original
> <strong>Customer:</strong> We’re burning through our SLO for application FOO too quickly and the application is in jeopardy. SLIs X and Y seem to have fallen off a cliff. They both depend on your API X.
>
> <strong>You:</strong> Okay. Let me look into how API X is performing in our system and/or how it’s performing specific to you.
-->

> <strong>客户：</strong> 我们正在通过我们的 SLO for application foo 过快，应用程序处于危险之中。SLI X 和 Y 似乎已经从悬崖上掉下来了。它们都取决于你的 API X。
>
> <strong>你：</strong> 好的。让我看看 API X 在我们的系统中的表现和/或它对你的特定性能。

<!-- English original
That’s a <em>much</em> more productive conversation because (a) it will happen only when the SLO is threatened, and (b) it relies on mutually understood metrics (SLIs) and targets (SLOs).
-->

这是一个 <em>更多</em> 更有成效的对话，因为（a） 它只会在 SLO 受到威胁时发生，并且（b） 它依赖于相互理解的指标（SLI） 和目标（SLO）。

<!-- English original
If you’re running your systems using SRE practices, then you are speaking SLOs internally. Your life will be better and your customers will be happier if they are speaking SLOs, too, because it makes it easier for the two of you to talk.
-->

如果你使用 SRE 实践运行你的系统，那么你在内部说 SLO。你的生活会更好，如果你的客户也说 SLO，他们也会更快乐，因为这让你们两个更容易说话。

<!-- English original
We recommend a simple exercise to make your working relationship with a customer a lot better: sit down with your customer.<a id="ref-idm140087952347792"></a> Explain SLOs, SLIs, and error budgets—and especially how you practice them in your teams. Then help them describe the critical applications they’ve built on your platform in those terms.
-->

我们建议一个简单的练习来改善你与客户的工作关系：与你的客户坐下来。<a id="ref-idm140087952347792"></a> 解释 SLO、SLI 和错误预算——尤其是你如何在团队中练习它们。然后帮助他们用这些术语描述他们在你的平台上构建的关键应用程序。

<!-- English original
<a id="ref-step_2_audit_the_monitoring_and_build_sha"></a>
-->

<a id="ref-step_2_audit_the_monitoring_and_build_sha"></a>

<!-- English original
<a id="sec-10"></a>
-->

<a id="sec-10"></a>

<!-- English original
### Step 2: Audit the Monitoring and Build Shared Dashboards
-->

### 第二步：审查监控体系，建立共享仪表盘

<!-- English original
Once your customers have picked some basic SLOs for their application, the next question is if they are [measuring the right things](http://bit.ly/2LgroWF) to determine whether or not they’re meeting those goals.<a id="ref-idm140087952346384"></a> You should help them figure out if the measurements they’re using are appropriate.<a id="ref-idm140087952343776"></a>
-->

一旦你的客户为他们的应用选择了一些基本的 SLO，下一个问题是他们是否 [测量正确的事物](http://bit.ly/2LgroWF) 以确定他们是否实现了这些目标。<a id="ref-idm140087952346384"></a> 你应该帮助他们弄清楚他们使用的测量结果是否合适。<a id="ref-idm140087952343776"></a>

<!-- English original
In our experience, up to half of the things your customer is measuring (and alerting on) have zero impact on their SLOs. Your life will be better when you point this out to them and they turn off the offending alerting. It will mean fewer pages for them, and for you!
-->

根据我们的经验，你的客户测量（和提醒）的东西中有一半对他们的 SLO 产生零影响。当你向他们指出这一点并且他们关闭了违规告警时，你的生活会更好。这将意味着他们和你的值班告警更少！

<!-- English original
The remaining measurements are useful candidate SLIs. Help your customer assemble those measurements to calculate their SLOs.
-->

其余测量值是有用的候选 SLI。帮助你的客户组装这些测量值以计算他们的 SLO。

<!-- English original
Once you begin this exercise, you’ll quickly find that parts of the SLOs are <em>uncovered</em>—there aren’t relevant measurements in place to say anything useful about these dimensions. You should help your customer cover these parts of their SLOs, too.
-->

一旦你开始这个练习，你会很快发现 SLO 的一部分是 <em>未发现的</em>——没有相关的测量值来说明这些维度的任何有用的信息。你也应该帮助你的客户覆盖他们的 SLO 的这些部分。

<!-- English original
Now, your customers can start to say something about their application’s SLO performance on your platform.
-->

现在，你的客户可以开始谈论他们的应用程序在你的平台上的 SLO 性能。

<!-- English original
Finally, build a set of shared SLO dashboards with your customer.<a id="ref-idm140087952339744"></a> You should be able to see their application SLOs, and you should share any information you have that’s relevant to how they’re experiencing your system performance. Your goal is that whenever your customer contacts you because their SLO seems threatened, you shouldn’t have to swap much additional information. All of that information should be in the shared monitoring.
-->

最后，与你的客户建立一组共享的 SLO 仪表盘。<a id="ref-idm140087952339744"></a> 你应该能够看到他们的应用程序 SLO，并且你应该分享你拥有的与他们如何体验你的系统性能相关的任何信息。你的目标是，每当你的客户与你联系，因为他们的 SLO 似乎受到威胁时，你就不必交换太多额外的信息。所有这些信息都应该在共享监控中。

<!-- English original
<a id="ref-step_3_measure_and_renegotiate"></a>
-->

<a id="ref-step_3_measure_and_renegotiate"></a>

<!-- English original
<a id="sec-11"></a>
-->

<a id="sec-11"></a>

<!-- English original
### Step 3: Measure and Renegotiate
-->

### 第三步：度量并重新协商

<!-- English original
Once you sort the measurements out, <a id="ref-idm140087952336528"></a>you should collect data for a month or two. Be prepared for the likelihood that your customer is in for a rude awakening. The application they thought was operating at “five 9s” (99.999%; <em>everybody</em> thinks they’re getting five 9s) is probably achieving only 99.5%–99.9% when measured against their shiny new SLOs.<a id="ref-idm140087952331184"></a>
-->

一旦你对测量结果进行了整理，<a id="ref-idm140087952336528"></a>你应该收集一两个月的数据。为你的客户有可能进行粗鲁的觉醒做好准备。他们认为在“五个 9s”运行的应用程序（99.999%；<em>每个人</em>认为他们得到了 5 个 9s），与他们闪亮的新的相比，可能只实现了 99.5%–99.9% 斯洛。<a id="ref-idm140087952331184"></a>

<!-- English original
After the initial shock wears off, this is a great time to point out that their users aren’t yelling all the time, so they probably never needed the five 9s they haven’t really been getting.
-->

在最初的冲击消失后，这是指出他们的用户并不是一直在大喊大叫的好时机，所以他们可能从来不需要他们真正得到的五个 9。

<!-- English original
The key question is, how satisfied are their users with the application’s performance? If their users are happy, and there’s no evidence that improving performance or availability will increase user adoption/retention/usage, then you’re done. You should periodically ask yourself this question to make sure that your budgets and priorities are still correct. (See [Chapter 2](02-implementing-slos.md#ref-implementing_slos) for a more in-depth treatment of this topic.)
-->

关键问题是，他们的用户对应用程序的性能满意吗？如果他们的用户很高兴，并且没有证据表明提高性能或可用性会增加用户采用/保留/使用，那么你就完成了。你应该定期问自己这个问题，以确保你的预算和优先事项仍然正确。（参见[第 2](02-implementing-slos.md#ref-implementing_slos) 章，对这个主题进行更深入的研究。）

<!-- English original
If the customer thinks they still need to make things a little better, move on to the next step.
-->

如果客户认为他们仍然需要让事情变得更好，请继续下一步。

<!-- English original
<a id="ref-step_4_design_reviews_and_risk_analysis"></a>
-->

<a id="ref-step_4_design_reviews_and_risk_analysis"></a>

<!-- English original
<a id="sec-12"></a>
-->

<a id="sec-12"></a>

<!-- English original
### Step 4: Design Reviews and Risk Analysis
-->

### 第四步：设计评审与风险分析

<!-- English original
Sit down with your customer and really understand how their application is designed and operated. <a id="ref-idm140087952325696"></a><a id="ref-idm140087952325024"></a>Do they have any hidden single point of failures (SPOFs)? Are their rollouts and rollbacks manual? Basically, conduct the same exercise you conduct for your own internal applications.
-->

与你的客户坐下来，真正了解他们的应用程序是如何设计和运行的。<a id="ref-idm140087952325696"></a><a id="ref-idm140087952325024"></a>他们是否有任何隐藏的单点故障（SPOFs）？他们的发布和回滚是手动的吗？基本上，为你自己的内部应用进行与你进行的相同练习。

<!-- English original
Next, rank the issues you find by how much of their error budget each item consumes. (Read more about how to do that [on the Google Cloud Platform Blog](http://bit.ly/2LOwWZo).) Pay attention to which items your customer chooses to fix in order to “earn back the 9s” they want (e.g., to move from 99.5% to 99.9%).
-->

接下来，按每个项目消耗的错误预算对你发现的问题进行排名。（阅读更多关于如何做到这一点[在 Google Cloud 平台博客上](http://bit.ly/2LOwWZo).) 注意你的客户选择修复哪些项目以“赢回他们想要的 9s”（例如，从 99.5% 移动到 99.9%）。

<!-- English original
What you learn from these reviews will tell you:
-->

你从这些评论中学到的内容将告诉你：

<!-- English original
- How your customers consume your platform
- What reliability mistakes they make when doing so
- Which tradeoffs they choose when trying to improve
-->

- 你的客户如何使用你的平台
- 他们在这样做时会犯什么可靠性错误
- 在尝试改进时选择哪些权衡

<!-- English original
This exercise will also help your customer set realistic expectations around the reliability they should experience with their current application. Their expectations will affect their perceptions, so setting them appropriately can only be helpful in earning and keeping their trust.
-->

此练习还将帮助你的客户围绕他们当前应用程序的可靠性设定现实的期望。他们的期望会影响他们的认知，因此适当地设置他们只能有助于赚取和保持他们的信任。

<!-- English original
<a id="ref-step_5_practicecomma_practicecomma_practi"></a>
-->

<a id="ref-step_5_practicecomma_practicecomma_practi"></a>

<!-- English original
<a id="sec-13"></a>
-->

<a id="sec-13"></a>

<!-- English original
### Step 5: Practice, Practice, Practice
-->

### 第五步：反复演练

<!-- English original
The final step is to create some operational rigor with your customer. <a id="ref-idm140087952315712"></a>Practice simulated<a id="ref-idm140087952314336"></a> problems (Wheel of Misfortune exercises, [disaster and recovery testing](http://bit.ly/2sAoKTX), paper game days, etc.).<a id="ref-idm140087952313392"></a><a id="ref-idm140087952311472"></a>
-->

最后一步是与你的客户建立一些运营严谨性。<a id="ref-idm140087952315712"></a>练习模拟<a id="ref-idm140087952314336"></a>问题（不幸练习之轮，[灾难和恢复测试](http://bit.ly/2sAoKTX)、纸质游戏日等）。<a id="ref-idm140087952313392"></a><a id="ref-idm140087952311472"></a>

<!-- English original
Develop a healthy muscle memory between the teams for effective ways to communicate during a crisis. It’s a great way to build trust, lower the MTTR, and learn about weird operational edge cases that you can integrate as enhancements into your platform features.
-->

在团队之间建立健康的肌肉记忆，以便在危机期间进行有效的沟通方式。这是建立信任、降低 MTTR 和了解你可以将其集成到平台功能中的奇怪操作边缘情况的好方法。

<!-- English original
When an incident does occur, don’t just share your postmortems with your customer.<a id="ref-idm140087952308256"></a> Actually conduct some [<em>joint postmortems</em>](http://bit.ly/2LhcdfY). Doing so will also build trust and teach you some invaluable lessons.<a id="ref-idm140087952305872"></a>
-->

当发生事件时，不要只与你的客户共享你的事后复盘。<a id="ref-idm140087952308256"></a> 实际进行一些 [<em>联合事后复盘</em>](http://bit.ly/2LhcdfY)。这样做还将建立信任并教给你一些宝贵的教训。<a id="ref-idm140087952305872"></a>

<!-- English original
<a id="ref-be_thoughtful_and_disciplined"></a>
-->

<a id="ref-be_thoughtful_and_disciplined"></a>

<!-- English original
<a id="sec-14"></a>
-->

<a id="sec-14"></a>

<!-- English original
### Be Thoughtful and Disciplined
-->

### 深思熟虑，严守规范

<!-- English original
It will quickly become impossible to carry out these steps with more than a small percentage of your customers. Please don’t try extending this model to everyone. Instead, make some principled decisions about how you will make selections. Here are some common approaches:
-->

很快就无法在超过一小部分客户的情况下执行这些步骤。请不要尝试将此模型扩展到所有人。相反，就如何做出选择做出一些有原则的决定。以下是一些常用方法：

<!-- English original
**<dfn>Revenue coverage</dfn>**
-->

**<dfn>收入覆盖范围</dfn>**

<!-- English original
Select the minimum number of customers to account for XX% of your revenue. If your revenue is heavily weighted to a few large customers, then this might be the right choice for you.<a id="ref-idm140087952301728"></a>
-->

选择最小的客户数量以占你收入的 xx%。如果你的收入对一些大客户来说很重，那么这可能是你的正确选择。<a id="ref-idm140087952301728"></a>

<!-- English original
**<dfn>Feature coverage</dfn>**
-->

**<dfn>功能覆盖</dfn>**

<!-- English original
Select the minimum number of customers to cover more than XX% of your platform features. <a id="ref-idm140087952296784"></a>If you run a highly diverse platform with a long tail of customers doing a lot of different things, then this approach will help you avoid surprises.
-->

选择最少的客户数量以覆盖你平台功能的 XX% 以上。<a id="ref-idm140087952296784"></a>如果你运行一个高度多样化的平台，客户的长尾会做很多不同的事情，那么这种方法将帮助你避免意外。

<!-- English original
**<dfn>Workload coverage</dfn>**
-->

**<dfn>工作负载覆盖率</dfn>**

<!-- English original
Your platform’s usage may be dominated by a few distinct use cases or customer types. <a id="ref-idm140087952293920"></a>Perhaps no individual customer in those types is dominant, but you can easily group them into cohorts. In that case, sampling one or two customers from each cohort is a good way to get platform coverage and discover operational differences between the use cases.
-->

你的平台的使用可能会受到一些不同的用例或客户类型的支配。<a id="ref-idm140087952293920"></a> 也许这些类型中没有个别客户占主导地位，但你可以轻松地将它们分组为队列。在这种情况下，从每个队列中抽样一两个客户是获取平台覆盖和发现用例之间的操作差异的好方法。

<!-- English original
Whatever approach you choose, stick to it. Mixing and matching will confuse your stakeholders and quickly overwhelm your team.
-->

无论你选择什么方法，坚持下去。混合和匹配将使你的利益相关方感到困惑，并迅速压倒你的团队。

<!-- English original
<a id="ref-conclusion-id00093"></a>
-->

<a id="ref-conclusion-id00093"></a>

<!-- English original
<a id="sec-15"></a>
-->

<a id="sec-15"></a>

<!-- English original
## Conclusion
-->

## 结语

<!-- English original
Over the last few years, the SRE profession and role has spread widely outside the walls of Google. Although we never expected this, we are nonetheless thrilled by it. We might be able to say something credible about how we think the discipline will evolve inside Google, but in the wild—well, that’s an [“uncomfortably exciting” proposition](https://sreworkbook.page.link/Ux8Y).
-->

在过去的几年里，SRE 的职业和角色已经广泛传播到 Google 的墙外。尽管我们从未预料到这一点，但我们仍然对此感到兴奋。我们可以说一些可信的话，我们认为这门学科将如何在 Google 内部发展，但在野外——嗯，这是一个[“令人不安的令人兴奋”的提议](https://sreworkbook.page.link/Ux8Y)。

<!-- English original
One thing we feel pretty sure about is that as you adopt SRE principles into your organization, you will cross many of the same inflection points we did (and some we have not!)—including the need to blur the lines more between where your customers end and where you start.
-->

我们很确定的一件事是，当你将 SRE 原则纳入你的组织时，你将跨越我们所做的许多相同的拐点（有些我们没有！）——包括需要更多地模糊客户的终点和你开始的地方之间的界限。

<!-- English original
Engaging with individual customers at this level of operational depth is a rewarding new frontier for us, and we’re still very much on the path. (You can follow along online at the [Google Cloud Platform Blog](http://bit.ly/2xwZ2oQ).) The further we go, however, the more certain we are that this is a journey that you, too, will need to take.<a id="ref-idm140087952285392"></a>
-->

以这种运营深度与个人客户互动对我们来说是一个有益的新领域，我们仍然非常在这条路上。（你可以在 [Google Cloud 平台博客](http://bit.ly/2xwZ2oQ) 上在线关注）但是，我们越确定，我们就越确定这是你也需要踏上的旅程。<a id="ref-idm140087952285392"></a>
