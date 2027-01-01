{
  "title": "第 1 章　SRE 中的背景信息与管控",
  "heading": "第 1 章　SRE 中的背景信息与管控",
  "weight": 7,
  "translationKey": "seeking-sre/01-context-versus-control-in-sre",
  "source": "https://learning.oreilly.com/library/view/seeking-sre/9781491978856/ch01.html",
  "previous": "01-00-part-i-sre-implementation",
  "following": "02-interviewing-site-reliability-engineers"
}

> **机器翻译**：本页为机器翻译初稿，部分内容已校订。

<!-- English original
# Chapter 1. Context Versus Control in SRE
-->

<!-- English original
<a id="ref-context_versus_control_in_sre"></a>
-->

<a id="ref-context_versus_control_in_sre"></a>

<!-- English original
<em>A discussion with Coburn Watson, Microsoft (formerly Netflix) and David N. Blank-Edelman</em>
-->

<em>与 Coburn Watson、Microsoft（前身为 Netflix）和 David N. Blank-Edelman 的讨论</em>

<!-- English original
<a id="ref-ch01.html0"></a><a id="ref-ch01.html1"></a><a id="ref-ch01.html2"></a><a id="ref-ch01.html3"></a><a id="ref-ch01.html4"></a><strong>David:</strong> We’ve had the pleasure of talking about a lot of things in the time we’ve known each other. One of the most interesting things I’ve heard you speak about is a way of doing SRE that focuses on providing context instead of using processes that are centered around control (the more common way SRE is practiced). Can we dig some more into this? Can you explain what you mean by context versus control and what a good example of each would be?
-->

<a id="ref-ch01.html0"></a><a id="ref-ch01.html1"></a><a id="ref-ch01.html2"></a><a id="ref-ch01.html3"></a><a id="ref-ch01.html4"></a><strong>David：</strong> 我们认识这么久，很高兴能一起交流过不少话题。我听你谈过一种很有意思的 SRE 做法。业界更常见的做法是通过流程来管控，而你强调先给团队提供决策所需的背景信息。能不能展开谈谈？你所说的背景信息与管控分别指什么？能各举个例子吗？

<!-- English original
<strong>Coburn:</strong> I think of context as providing additional, pertinent information, which allows someone to better understand the rationale behind a given request or statement. At the highest level, availability-related context as shared at Netflix with an engineering team would be the trended availability of their microservice\[s\] and how that relates to the desired goal, including availability of downstream dependencies. With this domain-specific context, an engineering team has the responsibility (and context) to take the necessary steps to improve their availability.
-->

<strong>Coburn：</strong> 我说的背景信息，是指能帮助对方理解某个请求或说法背后原因的相关补充信息。在 Netflix，我们会向工程团队提供可用性方面的概况，例如该团队的微服务\[s\]可用性随时间的变化、是否达到预期目标，以及下游依赖的可用性。掌握这些与自身业务有关的信息后，工程团队就有责任采取必要的措施来提高可用性，也有依据判断该怎么做。

<!-- English original
<a id="ref-idm45637755903960"></a>In a control-based model a team will be aware of their microservice\[s\] availability goal, but if they fail to achieve that goal there might be a punitive action. This action might involve removing their ability to push code to production. At Netflix, we err toward the former model, sharing context on microservice-level availability, then working with teams when needed to help improve availability.
-->

<a id="ref-idm45637755903960"></a>在以管控为主的模式下，团队同样知道自己负责的微服务\[s\]有哪些可用性目标，但未达标就可能受到处罚，例如被取消向生产环境部署代码的权限。在 Netflix，我们更倾向于先共享微服务层面的可用性信息，再在需要时协助团队提高可用性。

<!-- English original
The challenge is making sure sufficient context is provided to teams. When someone makes a nonideal operational decision at Netflix, the first question to ask is whether that person had sufficient context to make a better decision. Quite often, the SRE team will find that a hit to availability is a result of insufficient context being passed to the team, in particular context related to reliability. Those are the gaps we seek to close as an SRE team to improve overall availability.
-->

难点在于确保团队拿到足够的信息。有人在运维中做了不理想的决定时，我们首先会问，对方当时是否具备作出更好决定所需的信息。SRE 团队经常发现，可用性下降是因为团队缺少相关信息，尤其是服务可靠性方面的信息。为了提高整体可用性，我们着力补齐的正是这些缺口。

<!-- English original
In a very large organization, it can be challenging to provide enough context such that, based on context alone, people can achieve the desired availability goals for their services. In organizations of this scale, you often have to fall back on more processes to achieve your availability goals. One example is the Google error budget model.<sup><a id="ref-ch01fn1-marker"></a>[1](#ref-ch01fn1)</sup> Another case for a more control-based model is when lives are on the line. If someone frequently writes unsafe software for an airplane autopilot system, that person (and company) probably has a very low tolerance for a primarily context-based approach. They don’t want to get together and figure out how to improve their availability through additional context if planes are falling out of the sky. It’s up to each SRE organization to determine how much risk they can assume as one factor in finding the split between a context- versus control-based model.
-->

在一个非常大的组织中，提供足够的上下文可能具有挑战性，这样仅根据上下文，人们就可以实现其服务的预期可用性目标。在这种规模的组织中，您通常必须依靠更多流程来实现您的可用性目标。一个例子是 Google 错误预算模型。<sup><a id="ref-ch01fn1-marker"></a>[1](#ref-ch01fn1)</sup> 另一个基于控制的模型的另一个案例是生命处于危险之中。如果有人经常为飞机自动驾驶系统编写不安全的软件，那么该人（和公司）对主要基于上下文的方法的容忍度可能非常低。他们不想聚在一起，想出如果飞机从天空中掉下来，如何通过额外的环境来提高他们的可用性。由每个 SRE 组织决定他们可以承担多少风险作为寻找基于上下文与控制的模型之间的分裂的一个因素。

<!-- English original
I believe there is a difference between information and context. In systems monitoring, information could just be a bunch of availability metrics I jam into a dashboard and email to the team. A typical engineer receiving such an email would ignore it because, 1) they are in charge of writing business logic for a service, and 2) they lack the expertise to digest and understand resource and availability metrics presented as time series.
-->

我相信信息和上下文之间是有区别的。在系统监控中，信息可能只是我将一堆可用性指标塞进仪表板并通过电子邮件发送给团队。收到这样一封电子邮件的典型工程师会忽略它，因为，1）他们负责为服务编写业务逻辑，以及 2）他们缺乏专业知识来消化和理解呈现为时间序列的资源和可用性指标。

<!-- English original
At Netflix we have hundreds of thousands of operational metrics available to us. In order to support a context-driven model to improve availability, we have to bring specific domain knowledge to bear on the data. This requires taking the information and massaging it into a format that tells a story about availability. By applying such a transformation, we are able to push this context to teams on an as-needed basis so they can measure if availability improves for the given microservice. As an example, one key availability metric is the trended success rate from dependent services on a given microservice (as measured from the client side and breaking down failure rates based on cause).
-->

在 Netflix，我们有数十万个运营指标可供我们使用。为了支持上下文驱动的模型来提高可用性，我们必须将特定的领域知识与数据相关联。这需要获取信息并将其按摩为讲述可用性故事的格式。通过应用这样的转换，我们能够根据需要将此上下文推送到团队中，以便他们可以衡量给定微服务的可用性是否提高。例如，一个关键的可用性指标是来自给定微服务上的依赖服务的趋势成功率（从客户端测量并根据原因分解故障率）。

<!-- English original
My team doesn’t own availability, but our job is to improve it over time. Why? Because someone can always blow a tire off the car. Oftentimes teams reach out and say, “I’m not quite sure why my availability dropped; can we talk about that?” While investigating the situation, it could be discovered that someone modified a client library or changed a timeout setting. As mentioned earlier, it is important to start from the principle that people are not operating in a negligent manner; they’re just lacking the context to make the better decisions. We also don’t forget that the systems can be overly complex and the operational bar required to avoid incidents is both too high or unnecessary. An example in this latter category is the tuning of static timeouts in a dynamic system.
-->

我的团队没有自己的可用性，但我们的工作是随着时间的推移改进它。为什么？因为总有人可以把轮胎吹掉汽车。团队经常伸出手说：“我不太确定为什么我的可用性下降；我们能谈谈吗？” 在调查情况时，可能会发现有人修改了客户端库或更改了超时设置。如前所述，重要的是从人们不以疏忽的方式运作的原则；他们只是缺乏做出更好决定的背景。我们也不会忘记系统可能过于复杂，避免事件所需的操作栏太高或不必要。后一类中的一个例子是动态系统中静态超时的调整。

<!-- English original
Though a context-driven model is ideal, you can drift toward the needed control when you see a team having repeated incidents. They have been provided the same effective availability context as other teams, yet their availability continues to suffer. In some companies, control takes the form of prohibiting code from being pushed to production, and then of course engineers come to management because they need to push code to production. At Netflix I’ll lead with the “you’re on my list” discussion with an engineering manager, which involves in-person additional level-setting around expectations of service availability. If there is a common view, then I’ll mention that they are developing a lot of features, but not addressing the necessary changes required to improve availability. I end by asking, “How do we get those on your list?” In my mind, that’s about the extent of control I really want. I am lucky to work in a company with a mature set of individuals who recognize the importance of availability to the business and prioritize efforts appropriately. I find this type of discussion typically gets the needle pointing in the right direction.
-->

尽管上下文驱动的模型是理想的，但当您看到团队重复事件时，您可以转向所需的控制。它们的有效可用性上下文与其他团队相同，但它们的可用性继续受到影响。在一些公司中，Control 采用禁止将代码推向生产的形式，然后工程师当然会因为需要将代码推向生产而进入管理层。在 Netflix，我将与一位工程经理进行“你在我的名单上”讨论，其中涉及围绕对服务可用性的期望进行的额外级别设置。如果有一个共同的观点，那么我会提到他们正在开发很多功能，但没有解决提高可用性所需的必要更改。最后我问：“我们如何将这些列入您的名单？” 在我看来，这就是我真正想要的控制程度。我很幸运能在一家拥有成熟个人的公司工作，他们认识到企业可用性的重要性并适当地优先考虑努力。我发现这种类型的讨论通常会使针向正确的方向指向。

<!-- English original
Mentioned previously, but worth calling out again, before I make context-versus-control seem like a utopia that everyone can achieve, just remember that we run a business where if we have a failure, maybe streams don’t get delivered. We don’t have planes falling out of the sky or people’s heart machines stopping. That gives us more flexibility about where we fall on the context-versus-control spectrum.
-->

前面提到过，但值得再次呼吁，在我让上下文与控制看起来像是每个人都可以实现的乌托邦之前，请记住，如果我们有失败，可能无法交付流，则可能无法交付流。我们没有飞机从天上掉下来，也没有人们的心脏机器停下来。这为我们在上下文与控制频谱上的位置提供了更大的灵活性。

<!-- English original
<strong>David:</strong> Does this mean that a context-based approach works at smaller scales but not nearly as well at larger scales?
-->

<strong>David：</strong> 这是否意味着基于上下文的方法在较小的尺度上有效，但在较大的尺度上效果不佳？

<!-- English original
<strong>Coburn:</strong> I believe the “scale” at which context over control works has little to do with the size of the production environment or customer base. It’s more about the organization size and how they operate between teams. As you grow an organization, the effective use of context for availability can be challenging. A key factor may be less one-on-one communication or face-to-face time as the company grows.
-->

<strong>Coburn：</strong> 我相信上下文控制工作的“规模”与生产环境或客户群的规模几乎没有关系。更多的是关于组织规模以及他们在团队之间的运作方式。随着组织的发展，有效使用上下文的可用性可能具有挑战性。随着公司的发展，一个关键因素可能是减少一对一的沟通或面对面的时间。

<!-- English original
At Netflix, I have the luxury of all the engineering teams I engage with residing on one campus. I can have coffee with any manager at Netflix. I’ve worked at large companies like HP with teams sitting on the other side of the globe. In that global situation, I still get them appropriate context, but it requires more work to give effective context. My assumption is if a company leans in and starts with control it’s primarily because (regardless of scale) they’re much more comfortable leading with process and control.
-->

在 Netflix，我拥有居住在一个校园的所有工程团队的奢侈。我可以和 Netflix 的任何经理一起喝咖啡。我曾在 HP 等大公司工作，团队位于全球的另一端。在这种全球情况下，我仍然为他们提供适当的上下文，但需要更多的工作来提供有效的背景。我的假设是，如果一家公司倾向于并从控制开始，这主要是因为（无论规模如何）他们更愿意在流程和控制方面进行领导。

<!-- English original
<strong>David:</strong> Is there a way that infrastructure plays into reliability as related to context?
-->

<strong>David：</strong> 有没有一种方法可以让基础设施与上下文相关的可靠性发挥作用？

<!-- English original
<strong>Coburn:</strong> We consider ourselves in our push-model perspective to have great reliability because we’re immutable in nature. I think we’ve all worked at companies where we upgrade something, and it turns out it was bad and we spend the night firefighting it because we’re trying to get the site back up because the patch didn’t work. When we go to put new code into production, we never upgrade anything, we just push a new version alongside the current code base. It’s that red/black or blue/green—whatever people call it at their company. The new version of code goes in, and if something breaks in the canary, we just take it back out and we immediately roll back, or we don’t even go through with the full deployment. This brings recovery down from possibly hours to minutes.
-->

<strong>Coburn：</strong> 我们认为自己在推模型的角度具有极高的可靠性，因为我们本质上是不可变的。我想我们都在公司工作过，我们升级了一些东西，结果很糟糕，我们整晚都在消防它，因为我们正试图让网站恢复正常，因为补丁不起作用。当我们将新代码投入生产时，我们从不升级任何东西，我们只是将新版本推送到当前代码库旁边。它是红色/黑色或蓝色/绿色——无论人们在他们的公司里怎么称呼它。新版本的代码进入，如果 Canary 中有什么东西坏了，我们只需将其取回并立即回滚，或者我们甚至没有完成完整的部署。这将恢复从可能的数小时减少到几分钟。

<!-- English original
<a id="ref-idm45637755884456"></a>Although we have immutable code deployments, we also have something called Fast Properties. This means we can go into production with a later ability to dynamically update an application property. Since this breaks our immutable model but is often required, we see this capability being overused and leading to production incidents. Much like other common problems in production, if we see a team or collection of teams stumbling over the problem of dynamic property management, we look for ways to remove the risk through improved tooling. In our production environment, we now use Spinnaker, our continuous delivery platform, to manage staggered rollouts of dynamic properties to minimize blast radius and identify issues early. We refer to this general strategy as a “guardrail.”
-->

<a id="ref-idm45637755884456"></a>尽管我们有不可变的代码部署，但我们也有一种叫做快速属性的东西。这意味着我们可以通过以后的动态更新应用程序属性进入生产环境。由于这打破了我们的不可变模型，但通常是必需的，因此我们看到这种功能被过度使用并导致了生产事件。就像生产中的其他常见问题一样，如果我们看到一个团队或团队因动态物业管理问题而绊倒，我们会寻找通过改进工具来消除风险的方法。在我们的生产环境中，我们现在使用连续交付平台 Spinnaker 来管理交错推出的动态属性，以最大限度地减少影响范围并尽早识别问题。我们将这一总体战略称为“护栏”。

<!-- English original
Even once we’ve done that, sometimes teams still go change something manually instead of going through a fast property pipeline and break production. If it happens again, we’re like, “OK, they clearly haven’t gotten the message. We need to go meet with them and say, ‘please don’t push this button’.” We try at all costs to not take away the button, but at some point, we probably will.
-->

即使我们这样做了，有时团队仍然会手动更改某些内容，而不是通过快速的房地产管道并破坏生产。如果再次发生这种情况，我们会说：“好吧，他们显然没有得到消息。我们需要去见他们，说‘请不要按这个按钮’。” 我们不惜一切代价不拿走按钮，但在某个时候，我们可能会。

<!-- English original
<strong>David:</strong> This brings up a question about feedback loops. It sounds like some of your feedback signals are “did the site go down?”, “did something trend positive?”, or in terms of money “did it trend negative in the way you wanted it to?” Is there a more direct way to get an understanding from the humans whether they got the context they needed besides observing the system in a black box fashion and seeing whether the indicators you were looking at changed?
-->

<strong>David:</strong> 这提出了一个关于反馈循环的问题。听起来您的一些反馈信号是“网站是否出现故障？”，“是否有积极趋势？”，或者在金钱方面“它是否以您想要的方式呈负面趋势？” 除了以黑匣子方式观察系统并查看您正在查看的指标是否改变之外，是否有更直接的方法来了解他们是否获得了所需的上下文？

<!-- English original
<strong>Coburn:</strong> That’s one of the evolutions we’ve made as our company’s grown. At Netflix we probably have 2,000 engineers, and that covers all different product domains. I could be building an internal tools UI, an encoding engine, standing up an infrastructure stack, or something to give you better recommendations. Some of those efforts have a more significant impact on customer-facing availability than others. From a numbers perspective, probably 50% of our engineering teams on a given day can do whatever they want in production and it has no possible risk to our service availability in any way whatsoever.
-->

<strong>Coburn：</strong> 这是我们随着公司发展而做出的演变之一。在 Netflix，我们可能有 2,000 名工程师，涵盖了所有不同的产品领域。我可能正在构建内部工具 UI、编码引擎、支持基础架构堆栈，或者为您提供更好的建议。其中一些努力比其他努力对面向客户的可用性有更大的影响。从数字的角度来看，在某一天，我们可能有 50% 的工程团队可以在生产中为所欲为，而且对我们的服务可用性没有任何风险。

<!-- English original
Initially we used to walk around the hall banging the virtual pan and yelling, “Hey, our availability is at three-nines; this is a problem!” The problem is it’s a very diffuse message and 50% of the people are like, “OK, great, um, you’re saying availability is not good, but what can I do about it as my services can’t impact availability?”
-->

最初，我们经常在大厅里敲打虚拟平底锅大喊：“嘿，我们的空位是三分之一；这是一个问题！” 问题是这是一个非常分散的信息，50% 的人会说：“好吧，太好了，你说的可用性不好，但我能做些什么，因为我的服务不会影响可用性？”

<!-- English original
Then, we changed our messaging to focus the banging of the pan on the teams that actually affect availability, which might be the other 50% of the population. So, now, at least our message about service availability is hitting the right audience. The next step is to funnel context, which is specific to each engineering team and allows them to evaluate if they have substandard availability.
-->

然后，我们更改了我们的消息传递，将平底锅的敲击集中在实际影响可用性的团队上，这可能是其他 50% 的人口。所以，现在，至少我们关于服务可用性的信息正在吸引合适的受众。下一步是对每个工程团队进行特定的上下文，并允许他们评估他们是否具有不合格的可用性。

<!-- English original
But even figuring out who to provide this information to isn’t always easy. In a microservice architecture, there might be 40-plus teams that actually have microservices running at any given time, which can impact availability on the service critical path. If we’re measuring availability at the edge of our service and determine that one-tenth of 1% of users couldn’t play movies in a given hour, it’s quite challenging to identify which team might have actually driven that outage. Even more challenging is that, in many cases, it’s externally driven. As one example, think of an online gaming platform that needs to be available to play a title on the service. In that case perhaps I have to go to the UI team at Netflix that depends on that service and see if they can build resiliency to the external vendor service failure (which we have done).
-->

但即使弄清楚向谁提供这些信息并不总是那么容易。在微服务架构中，可能有 40 多个团队在任何给定时间实际运行微服务，这可能会影响服务关键路径的可用性。如果我们在服务的边缘衡量可用性，并确定 1% 的用户中的十分之一无法在给定的时间内播放电影，那么确定哪个团队可能实际导致了中断是非常具有挑战性的。更具挑战性的是，在许多情况下，它是外部驱动的。例如，想想一个在线游戏平台，它需要在服务上玩游戏。在这种情况下，我可能必须去 Netflix 的 UI 团队，该团队依赖于该服务，看看他们是否可以建立对外部供应商服务故障的弹性（我们已经完成了）。

<!-- English original
I find it helpful to be clear within your organization when referring to the terms “availability” and “reliability.” As an analogy to how we use these terms at Netflix in the context of our streaming service, I refer to a disk array which might be part of a Storage-Area Network. If the disk array represents the service, the underlying disk drives in the array would represent microservices. The design of the disk array takes into account that individual drives might fail, but the array should still function to both serve and persist data. Using this model, you would calculate availability as the percentage of time the disk array (the Netflix streaming service, in my world) is able to provide service to a client. The rate at which drives fail in the array represents the reliability of the drive (in my case, a microservice).
-->

在提到“可用性”和“可靠性”这两个术语时，我发现在您的组织内明确很有帮助。作为我们在流媒体服务上下文中使用这些术语的类比，我指的是可能是存储区域网络的一部分的磁盘阵列。如果磁盘阵列代表服务，则阵列中的底层磁盘驱动器将代表微服务。磁盘阵列的设计考虑到单个驱动器可能会发生故障，但阵列仍应用于服务和保留数据。使用此模型，您将计算可用性，因为磁盘阵列（在我的世界中的 Netflix 流媒体服务）能够为客户端提供服务的时间百分比。阵列中驱动器故障的速率代表了驱动器的可靠性（在我的情况下是微服务）。

<!-- English original
Much as with disk array configurations (RAID configuration, caching, etc.), you can apply operational patterns in a microservice architecture to improve overall service availability in light of possible microservice failures. One such example in use at Netflix is the Hystrix framework, based on the bulkhead pattern, which opens up “circuits” between microservices when a downstream microservice fails. The framework serves a fallback experience when possible to still provide service to an end user.
-->

与磁盘阵列配置（RAID 配置、缓存等）一样，您可以在微服务架构中应用操作模式，以提高整体服务可用性，因为可能存在微服务故障。Netflix 中使用的一个这样的例子是基于隔板模式的 Hystrix 框架，当下游微服务出现故障时，它会在微服务之间打开“电路”。该框架在可能仍为最终用户提供服务时提供后备体验。

<!-- English original
In conclusion, setting and measuring reliability goals at the microservice level lets you move toward a desired aggregate service-level availability. Different organizations might use the terms availability and reliability differently, but this is how we define them in light of our operational model.
-->

总之，在微服务级别设置和衡量可靠性目标可以让您实现所需的总体服务级别可用性。不同的组织可能会以不同的方式使用术语可用性和可靠性，但这就是我们根据我们的运营模型定义它们的方式。

<!-- English original
<strong>David:</strong> So, what sort of info can you give to that team that would be actionable?
-->

<strong>David：</strong> 那么，你能给那支可行的团队提供什么样的信息？

<!-- English original
<strong>Coburn:</strong> Another company I talked to had a microservice availability report. They looked at the rate at which services were providing successful calls to their neighbor. If I’m a service that handles subscriber or member information and I have 30 services talking to me, my primary measure of availability should be the rate of success my dependencies have. Many times, teams will focus on their service-side view of being up and running. This doesn’t guarantee you are servicing requests successfully at the desired rate, but it all comes down to the measures.
-->

<strong>Coburn：</strong> 与我交谈过的另一家公司有一份微服务可用性报告。他们查看了服务向邻居提供成功呼叫的速度。如果我是处理订阅者或会员信息的服务，并且我有 30 项服务与我交谈，那么我衡量可用性的主要指标应该是我的依赖关系的成功率。很多时候，团队将专注于他们对启动和运行的服务方面的看法。这并不能保证您以所需的速度成功地服务请求，但这一切都取决于措施。

<!-- English original
We liked the model from the other company and looked to see how we could apply it to our own infrastructure. Luckily, we have a common IPC \[interprocess communication\] framework and we have metrics around Hystrix and other commands that record the rate at which a client (dependent service) is having successful calls. We aggregate this information for all our critical microservices and compare the trend to the previous 30 days. It isn’t meant to be near real time, it’s meant to be more operational—are you getting better or worse.
-->

我们喜欢另一家公司的模型，并研究如何将其应用于我们自己的基础设施。幸运的是，我们有一个通用的 IPC \[Interprocess Communication \] 框架，我们有关于 Hystrix 和其他命令的指标，这些指标记录了客户端（依赖服务）成功调用的速率。我们为所有关键微服务汇总这些信息，并将趋势与过去 30 天进行比较。它并不意味着接近实时，它意味着更具操作性——你是变得更好还是更糟。

<!-- English original
Let’s say a team owns three microservices, and the goal is for the microservices to have four-nines availability for calls from clients. If these microservices stay above four-nines, the team will never receive an email (availability report). If the last 7 days compared to the previous 21 have a deviation in a negative manner, or if the microservices are failing to achieve the four-nines, a report will be sent to the team. The report shows week over week as a bar chart. Green indicates you’re achieving the goal for a given week. Red or yellow means you’re failing to achieve the goal. Yellow means improvement over the previous week; red indicates degradation. Clicking on a bar in the graph will deliver a detailed report that shows for the entire window call rates of upstream (client) services talking to the microservice and the availability to those calls. On the right panel is a view of downstream dependency call and success rates, which is helpful as the microservice availability might be reduced by downstream dependency. We call this internal implementation the “microservice availability scorecard framework.” At this point, the SRE team (working with Data Analytics) has provided information to a team about the microservices they own, and in particular their microservice availability to dependent client services, independent of Netflix service availability. This should be very actionable information. When dashboards are continually pushed to engineers, they can stop looking at them relatively quickly. The SRE solution at Netflix is to only push a scorecard when something changes that a team might need to pay attention to.
-->

假设一个团队拥有三个微服务，其目标是让微服务为客户的呼叫提供四九个可用性。如果这些微服务保持在四九以上，团队将永远不会收到电子邮件（可用性报告）。如果过去 7 天与之前的 21 天有偏差，或者如果微服务未能实现四九个，则将向团队发送一份报告。该报告显示周复一周作为条形图。绿色表示您正在实现给定一周的目标。红色或黄色意味着您未能实现目标。黄色意味着比上周有所改善；红色表示退化。单击图表中的栏将提供详细的报告，显示上游（客户端）服务与微服务的整个窗口调用率以及这些呼叫的可用性。右侧面板上是下行依赖调用和成功率的视图，这很有帮助，因为下游依赖性可能会降低微服务可用性。我们将其称为“微服务可用性评分框架”。此时，SRE 团队（使用数据分析）向团队提供了有关他们拥有的微服务的信息，特别是他们对依赖客户端服务的微服务可用性，独立于 Netflix 服务的可用性。这应该是非常可行的信息。当仪表板不断推送给工程师时，他们可以相对快速地停止查看它们。Netflix 的 SRE 解决方案是仅在团队可能需要注意的变化时才推送记分卡。

<!-- English original
<strong>David:</strong> So, this sounds pretty <em>reactive</em>, right? You send them a scorecard because you’d like to see something that already happened be different in the future. What’s the <em>proactive</em> side of this? How do you help someone who is trying to make a good decision well before they would get a scorecard?
-->

<strong>David：</strong> 所以，这听起来很漂亮 <em>反应式</em>，对吧？您向他们发送记分卡，因为您希望看到未来已经发生的事情有所不同。<em>主动</em>的一面是什么？在获得记分卡之前，您如何帮助试图做出正确决定的人？

<!-- English original
<strong>Coburn:</strong> A good analogy for the scorecard is a message on your car dash indicating “your right front tire is losing pressure.” It doesn’t tell you what to do about it, just provides information that a trend is going in the wrong direction. When thinking about how to best inform people, I leveraged experience from past work in the performance domain, where we’re not as worried about catching large performance deviations. We have canaries that evaluate a system looking for significant deviations, so if CPU demand happens to jump 20% on a push, alarms start going off. What ends up getting you in the long run is the five-millisecond increase week over week for a six-month period. At the end of which you say, “Wow, I’m suddenly running with three times as much capacity for that service; what happened?” The role of the scorecard is to catch smaller deviations as well to avoid that slow and dangerous drift. I think the analogous situation for reliability is if you ignore the small deviations and fail to proactively address them, you’re just waiting for the big outage.
-->

<strong>Coburn：</strong> 记分卡的一个很好的类比是你的汽车破折号上的一条消息，表明“你的右前轮胎正在失去压力”。它不会告诉您该怎么做，只是提供了趋势朝着错误方向发展的信息。在考虑如何最好地告知人们时，我利用了过去在性能领域的工作经验，我们并不担心捕捉到很大的性能偏差。我们有金丝雀评估系统以寻找重大偏差，因此如果 CPU 需求碰巧在推送时跃升 20%，告警就会开始响起。从长远来看，最终让你在六个月内每周增加 5 毫秒。最后，你说：“哇，我突然以三倍的能力运行该服务；发生了什么？” 记分卡的作用是捕获较小的偏差，以避免这种缓慢而危险的漂移。我认为可靠性的类似情况是，如果您忽略小偏差并且未能主动解决它们，您只是在等待大中断。

<!-- English original
<strong>David:</strong> OK, so what do you do from a contextual perspective to allow people to make the right decisions in the moment? In theory, the error budget concept means that at any time <em>T</em>, I have a way to determine at that moment whether I should do or not do something like launch a new version. What is the contextual version of that? Is the theory that people look at a scorecard synchronously and then make the right decision?
-->

<strong>David：</strong> 好的，那么你从上下文的角度做了什么来让人们当下做出正确的决定呢？理论上，错误预算的概念意味着在任何时候<em>t</em>，我有一种方法来确定我是否应该做一些事情，比如推出新版本。它的上下文版本是什么？人们是同步看记分卡然后做出正确决定的理论吗？

<!-- English original
<strong>Coburn:</strong> If someone is having a problem where they’re significantly impacting actual production availability, such as consistently having production incidents that result in customers not being able to stream content, then the microservice availability scorecard context is probably not the way to solve that problem. In that case, they have most likely been receiving the report but not acting on it. The way to solve that problem is to gather in a room and figure a path forward. It still doesn’t mean they should stop pushing code, because they have a lot of other services dependent on them.
-->

<strong>Coburn：</strong>如果某人遇到了对实际生产可用性产生重大影响的问题，例如持续发生导致客户无法流式传输内容的生产事件，那么微服务可用性评分卡上下文可能不是解决该问题的方法。在这种情况下，他们很可能收到了这份报告，但没有采取行动。解决这个问题的方法是聚集在一个房间里，找到一条前进的道路。这仍然不意味着他们应该停止推送代码，因为他们有很多其他依赖于它们的服务。

<!-- English original
To your question about more real-time inputs to help engineers make better deployment decisions in the moment, we strive to put the information inside of the tools they are working with. Spinnaker now exposes availability trends at the cluster (the AWS term is Autoscaling Group) and it is right in front of the engineer if they are making a change via the UI.
-->

对于您关于更多实时输入的问题，以帮助工程师在当下做出更好的部署决策，我们努力将信息放入他们正在使用的工具中。Spinnaker 现在公开了集群的可用性趋势（AWS 术语是自动扩展组），如果他们通过 UI 进行更改，它就在工程师面前。

<!-- English original
When we look at continually improving availability, the target falls into two primary categories: avoiding all incidents, regardless of type, and a specific failure pattern someone has that’s causing an incident or repeated outage.
-->

当我们查看不断提高可用性时，目标分为两大类：避免所有事件，无论类型如何，以及某人导致事件或重复中断的特定故障模式。

<!-- English original
From a context perspective, if they’re having a problem where they’re making a set of decisions over and over that result in production-impacting incidents, that requires a human-delivered versus a system-delivered report. At Netflix, the Core SRE team doesn’t have the responsibility to step in and troubleshoot and resolve microservice-specific issues, but the team is instead considered the “central nervous system of Netflix.” Taking the central nervous system analogy a bit further, this is the only team at Netflix that sees all the failures, whether external, internal, CDN \[Content Delivery Network\], network, etc., with the resultant responsibility to determine which teams to reach out to and engage.
-->

从上下文的角度来看，如果他们遇到问题，他们一遍又一遍地做出一系列决定，从而导致生产影响事件，这需要人工交付而不是系统交付的报告。在 Netflix，核心 SRE 团队没有责任介入和解决特定于微服务的问题，但该团队被认为是“Netflix 的中枢神经系统”。再以中枢神经系统的类比为例，这是 Netflix 唯一一支看到所有故障的团队，无论是外部的、内部的、CDN \[内容交付网络\]、网络等，并有责任确定要联系哪些团队参与。

<!-- English original
<strong>David:</strong> Viewing your group as the nervous system of Netflix, what process do you have for propagating information throughout the org so that people in one part can learn from the other parts (either a good way to do something or not to repeat a bad experience)?
-->

<strong>David：</strong> 将您的团队视为 Netflix 的神经系统，您有什么过程可以在整个组织中传播信息，以便人们可以从其他部分学习（无论是做某事的好方法还是不重复糟糕的经历）？

<!-- English original
<strong>Coburn:</strong> Based on the specific shortcoming in operational risk we would like to address, we have a couple of channels to get the best practice applied: drive to get the necessary enhancements into our operational tools (for example, Spinnaker, canary analysis) to seamlessly expose it to all teams or socialize the suggested change via an availability newsletter which is published monthly. In some cases, the suggested best practice is one of the tooling extensions previously incorporated into tooling.
-->

<strong>Coburn：</strong> 基于我们想解决的运营风险的具体缺点，我们有几个渠道可以应用最佳实践：驱动我们的运营工具（例如，Spinnaker，Canary Analysis）无缝地将其暴露给所有团队或社交建议的更改通过每月发布的可用性通讯。在某些情况下，建议的最佳实践是先前并入工具中的工具扩展之一。

<!-- English original
Both of these are methods to help move the needle on availability in an aggregate manner.
-->

这两种方法都是帮助以综合方式帮助移动针头的方法。

<!-- English original
Some changes that we incorporate into tooling might be referred to as a guardrail. A concrete example is an additional step in deployment added to Spinnaker that detects when someone attempts to remove all cluster capacity while still taking significant amounts of traffic. This guardrail helps call attention to a possibly dangerous action, which the engineer was unaware was risky. This is a method of “just in time” context.
-->

我们在工具中纳入的一些更改可能被称为护栏。一个具体的例子是添加到 Spinnaker 的部署中的一个额外步骤，它可以检测某人何时尝试删除所有集群容量，同时仍然占用大量流量。这条护栏有助于引起人们对可能危险的行动的注意，工程师不知道这是有风险的。这是一种“及时”上下文的方法。

<!-- English original
<strong>David:</strong> What about cases where somebody uses one of your tools like Hystrix in a way that is a perfectly valid way to use it, but experience has shown that this way yields negative results? It’s not the case that you want to change the tool because the tool is just fine. How do you propagate experience like this through the org once you’ve learned that lesson? It sounds like the availability reports would be one of the examples of that?
-->

<strong>David：</strong> 有人以一种完全有效的方式使用 Hystrix 之类的工具（如 Hystrix）的情况下，但经验表明这种方式会产生负面结果？不是你想改变工具的情况，因为工具很好。一旦你吸取了教训，你如何通过组织传播这样的经验？听起来可用性报告将是其中之一？

<!-- English original
<strong>Coburn:</strong> That’s right. The availability report is actually challenging to interpret. Once you receive it, you need to click in three to four strategic (and often hidden) places on the report just to get to actionable data. This was a fairly significant barrier to adoption, and so we created a four-minute video to function as an onboarding tutorial for report usage. When people get the report, it says please watch this four-minute video to understand how to use this report. It didn’t move the needle fully but definitely improved the actionability of the report for those who took the time to use it.
-->

<strong>Coburn：</strong> 没错。可用性报告实际上难以解释。收到后，您需要点击报告中的三到四个战略（通常是隐藏的）位置，以获取可操作的数据。这是一个相当大的采用障碍，因此我们创建了一个四分钟的视频，作为报告使用情况的入门教程。当人们收到报告时，它说请观看这段四分钟的视频，了解如何使用此报告。它并没有完全移动针头，但绝对提高了报告的可操作性，对于那些花时间使用它的人。

<!-- English original
<strong>David:</strong> Let’s talk about the limitations of context versus control. Do you think that a context-based system works as well in an environment where the product and the metrics for it are more complex than Netflix? Is it the simplicity of the Netflix product that makes it work so well for you?
-->

<strong>David：</strong> 让我们谈谈上下文与控制的局限性。您是否认为基于上下文的系统在产品及其指标比 Netflix 更复杂的环境中运行良好？是 Netflix 产品的简单性让它对您如此有效吗？

<!-- English original
<strong>Coburn:</strong> First I would point out that in aggregate the Netflix service (in terms of its interacting parts) is as complex as you might find anywhere else. There are a number of factors that allow context to be more broadly effective at Netflix versus other companies. It ties directly to a lack of complexity in the engineering organization and the structure of our service. The following are some of the key factors:
-->

<strong>Coburn:</strong> 首先我要指出的是，总的来说，Netflix 服务（就其交互部分而言）与您在其他任何地方都可能找到的一样复杂。与其他公司相比，有许多因素使背景在 Netflix 中更广泛地有效。它与工程组织缺乏复杂性和我们服务的结构直接相关。以下是一些关键因素：

<!-- English original
- We have all the engineers sitting in one location. Common engineering principles are easily socialized and additional tribal knowledge of best practices is implicitly socialized and discussed.
- We have one dominant version of the software running in a given region at a given time. We additionally have control over that software stack and we can change it whenever we want (not shipped to customers, with the exception of device applications).
- We have a service where people don’t die if it breaks.
- We have a little bit of runway and we have an SRE team who is willing to take a bunch of bullets if availability gets worse and say “my job is to fix it.”
-->

- 我们所有的工程师都坐在一个地方。常见的工程原则很容易被社会化，并且对最佳实践的额外部落知识隐含地进行了社会化和讨论。
- 我们在给定时间在给定区域运行了一种主要版本的软件。我们还可以控制该软件堆栈，我们可以随时更改它（不运送给客户，设备应用程序除外）。
- 我们有一项服务，如果它坏了，人们就不会死。
- 我们有一点跑道，我们有一个 SRE 团队，如果可用性变得更糟，他们愿意接受一堆子弹，并说“我的工作是修复它”。

<!-- English original
For this last bullet point, it can be somewhat of a difficult situation for the reliability organization to say they’re responsible for improving availability, but at the same time don’t have total control over the factors that impact availability. A lot of people aren’t comfortable with saying they’re responsible for improving something they don’t necessarily have absolute control over.
-->

对于最后一个要点，可靠性组织要说他们负责提高可用性可能有点困难，但同时对影响可用性的因素没有完全控制权。很多人不愿意说他们有责任改进他们不一定能完全控制的事情。

<!-- English original
At a company where you ship a product to the field (for example, self-driving car software), this model might not work. You wouldn’t want to wait and say, “Wow, look, that car drove off the road. That was an error. Who wrote that? Well, let’s get it right next year.” In contrast, the space we operate in allows a fair amount of room to leverage context over control, as we don’t put lives at risk and can make changes quickly to the aggregate product environment. That said, I think you can see situations when companies start to scale where they started with context but move over time to have a bit more control as warranted by the needs of the customer and reliability. You could generalize this perspective in that you will eventually move more toward the other end of the spectrum from which you started, if even only a little bit.
-->

在您将产品运送到现场的公司（例如，自动驾驶汽车软件），此模型可能不起作用。你不会想等着说：“哇，看，那辆车驶离了路。那是一个错误。谁写的？好吧，让我们明年做对吧。” 相比之下，我们经营的空间允许有相当多的空间来利用上下文而不是控制，因为我们不会将生命置于危险之中，并且可以快速对总产品环境做出改变。也就是说，我认为您可以看到公司开始扩展他们从上下文开始的位置，但随着时间的推移以客户的需求和可靠性进行更多控制的情况。你可以概括这个观点，因为你最终会更多地走向你开始的光谱的另一端，即使只是一点点。

<!-- English original
<strong>David:</strong> In the past we’ve talked a bit about context versus control from an engineering investment perspective. Can you say a bit more about this?
-->

<strong>David：</strong> 过去我们从工程投资的角度谈到了一些关于背景与控制的内容。你能多说一点吗？

<!-- English original
<strong>Coburn:</strong> I think about four primary dimensions: rate of innovation, security, reliability, and efficiency (infrastructure/operations). Depending on how your organization is structured, you could own one or more of the dimensions. Even if you don’t own a given dimension, the decisions you make in your own space can have significant impacts on the others. I’m in a situation where I own at least two, reliability and efficiency, because I also own capacity planning. When I think about how hard I want to push on teams to improve those dimensions I want to try as little as possible to reduce drag on the others (rate of innovation, security). Keeping this model top-of-mind allows us as an SRE organization to be more thoughtful in our asks of other engineering teams.
-->

<strong>Coburn：</strong> 我想到了四个主要维度：创新率、安全性、可靠性和效率（基础设施/运营）。根据您的组织的结构，您可以拥有一个或多个维度。即使您没有给定的维度，您在自己的空间中做出的决定也会对其他维度产生重大影响。我处于至少拥有两个可靠性和效率的情况，因为我还拥有容量规划。当我想到我想推动团队提高这些维度时，我想尽可能少地尝试以减少对其他人的拖累（创新率、安全性）。将此模型放在首位，使我们作为 SRE 组织能够在我们对其他工程团队的要求中更加周到。

<!-- English original
Somewhat related, we also make explicit trade-offs in order to improve one dimension at the cost of another. We have cases where we run significantly inefficient (over-provisioned) for a given microservice for the purposes of increased rate of innovation or reliability. If we have a service that needs to run with twice as much headroom because of bursty traffic, I don’t care if that costs me an additional tens of thousands of dollars a year, because all I need is one big outage to quickly burn that amount of engineering effort/time.
-->

在某种程度上，我们还进行了明确的权衡，以以牺牲另一个维度来改进一个维度。我们的情况是，为了提高创新率或可靠性，我们针对给定的微服务运行了显着效率低下（过度配置）的情况。如果我们有一项由于突发的流量而需要运行两倍的空间，我不在乎这是否每年额外花费我数万美元，因为我所需要的只是一次大规模的中断，以快速消耗大量的工程工作时间。

<!-- English original
<strong>David:</strong> OK, so how do you connect that back to context versus control?
-->

<strong>David：</strong> 好的，那么你如何将它与上下文与控制联系起来呢？

<!-- English original
<strong>Coburn:</strong> With control as an example, let’s say I actually take away the ability for someone to push code because I need to increase this dimension of reliability. On the one hand it stops the near-term breakage, but it slows down innovation. The goal is to try to provide more context to avoid forcibly slowing down other dimensions and let the owner of a given service determine which dimension to optimize for, taking into account their current demands. In contrast, control has a much more binary effect on other dimensions.
-->

<strong>Coburn：</strong> 以控制为例，假设我实际上剥夺了某人推送代码的能力，因为我需要增加可靠性的维度。一方面，它可以阻止近期破损，但它会减慢创新速度。目标是尝试提供更多上下文，以避免强行减慢其他维度，并让给定服务的所有者确定要优化哪个维度，并考虑到他们当前的需求。相反，控制对其他维度有更多的二元影响。

<!-- English original
<strong>David:</strong> Does context have a positive or negative effect on any of those dimensions? Control clearly does, as you just mentioned, but what about context?
-->

<strong>David：</strong> 上下文是否对这些维度有积极或消极的影响？正如您刚才提到的，控制显然确实如此，但是上下文呢？

<!-- English original
<strong>Coburn:</strong> Context does have a strong upside and track record, at least in our case. In the past five years, our customer population has grown six times, our streaming has grown six times, our availability has improved every year, our number of teams has increased every year, and our rate of innovation has gone up every year. That’s without applying control to improve availability, but rather predominantly by improving through context combined with improvement of the platform so engineers spend less time working on operational aspects that shouldn’t be required in their role (such as determining how to configure pipelines to have staggered pushes across regions).
-->

<strong>Coburn：</strong> 上下文确实有很强的上行空间和记录，至少在我们的情况下是这样。在过去的五年中，我们的客户数量增长了六倍，我们的流媒体增长了六倍，我们的可用性每年都在提高，我们的团队数量每年都在增加，我们的创新速度每年都在增长。这不是应用控制来提高可用性，而是主要通过通过上下文和平台的改进来进行改进，因此工程师花费更少的时间来处理其角色中不应需要的操作方面（例如确定如何配置管道在跨区域进行交错推送）。

<!-- English original
<strong>David:</strong> If control can have a negative effect on those dimensions, can context can have a similar adverse effect?
-->

<strong>David：</strong> 如果控制可以对这些维度产生负面影响，上下文是否会产生类似的不利影响？

<!-- English original
<strong>Coburn:</strong> It can, but I have yet to see where the context we provide to teams results in an undesired behavior that actually harms availability. One area in which this can be a risk is infrastructure efficiency. Although we provide detailed infrastructure cost context to teams, we don’t have or enforce cloud cost budgets on teams. Case in point, engineers simply deploy whatever infrastructure they need and receive a cost report each month that provides them context about their cost. With this context one team chose to try and optimize efficiency by staying on an older and less reliable instance type, which was of course much less expensive. We then had an outage due to poorly performing and less reliable instances, often running underprovisioned. In this case, we provided cost context, the decision was to overindex on efficiency, and as a result reliability took a hit. We decided to socialize with teams that we would rather run less efficient than compromise reliability, aligned with our explicit prioritization of domain concerns.<a id="ref-idm45637755845816"></a><a id="ref-idm45637755847544"></a><a id="ref-idm45637755836024"></a><a id="ref-idm45637755854248"></a><a id="ref-idm45637755853000"></a><a id="ref-idm45637755841576"></a><a id="ref-idm45637755840328"></a><a id="ref-idm45637755832664"></a><a id="ref-idm45637755831416"></a><a id="ref-idm45637755830168"></a><a id="ref-idm45637755827832"></a><a id="ref-idm45637755826584"></a><a id="ref-idm45637755825336"></a><a id="ref-idm45637755823880"></a><a id="ref-idm45637755822632"></a><a id="ref-idm45637755821384"></a><a id="ref-idm45637755818808"></a><a id="ref-idm45637755817592"></a><a id="ref-idm45637755816280"></a><a id="ref-idm45637755814904"></a><a id="ref-idm45637755813528"></a><a id="ref-idm45637755812152"></a><a id="ref-idm45637755810776"></a><a id="ref-idm45637755809176"></a><a id="ref-idm45637755807480"></a><a id="ref-idm45637755805832"></a><a id="ref-idm45637755804184"></a><a id="ref-idm45637755802808"></a><a id="ref-idm45637755801432"></a><a id="ref-idm45637755800056"></a>
-->

<strong>Coburn：</strong> 可以，但我还没有看到我们为团队提供的上下文在哪里导致了一种不希望的行为，实际上损害了可用性。可能存在风险的一个领域是基础设施效率。尽管我们为团队提供了详细的基础架构成本背景，但我们没有或强制执行团队的云成本预算。例如，工程师只需部署他们需要的任何基础设施，并每月收到一份成本报告，为他们提供有关其成本的背景信息。在这种情况下，一个团队选择通过停留在较旧且不太可靠的实例类型上来尝试优化效率，这当然要便宜得多。然后，由于性能不佳和不太可靠的实例，我们经常中断，通常配置不足。在这种情况下，我们提供了成本背景，决策是对效率进行过索引，因此可靠性受到了打击。我们决定与团队进行社交，我们宁愿运行效率低于妥协的可靠性，这与我们对领域关注的明确优先级相一致。<a id="ref-idm45637755845816"></a><a id="ref-idm45637755847544"></a><a id="ref-idm45637755836024"></a><a id="ref-idm45637755854248"></a><a id="ref-idm45637755853000"></a><a id="ref-idm45637755841576"></a><a id="ref-idm45637755840328"></a><a id="ref-idm45637755832664"></a><a id="ref-idm45637755831416"></a><a id="ref-idm45637755830168"></a><a id="ref-idm45637755827832"></a><a id="ref-idm45637755826584"></a><a id="ref-idm45637755825336"></a><a id="ref-idm45637755823880"></a><a id="ref-idm45637755822632"></a><a id="ref-idm45637755821384"></a><a id="ref-idm45637755818808"></a><a id="ref-idm45637755817592"></a><a id="ref-idm45637755816280"></a><a id="ref-idm45637755814904"></a><a id="ref-idm45637755813528"></a><a id="ref-idm45637755812152"></a><a id="ref-idm45637755810776"></a><a id="ref-idm45637755809176"></a><a id="ref-idm45637755807480"></a><a id="ref-idm45637755805832"></a><a id="ref-idm45637755804184"></a><a id="ref-idm45637755802808"></a><a id="ref-idm45637755801432"></a><a id="ref-idm45637755800056"></a>

<!-- English original
<a id="ref-idm45637755846312"></a>
-->

<a id="ref-idm45637755846312"></a>

<!-- English original
## Contributor Bio
-->

## 贡献者经历

<!-- English original
Coburn Watson is currently a partner in the Production Infrastructure Engineering organization at Microsoft. He recently concluded a six year adventure at Netflix where he led the organization responsible for site reliability, performance engineering, and cloud infrastructure. His 20+ years of experience in the technology domain spans systems management through application development and large-scale site reliability and performance.
-->

Coburn Watson 目前是 Microsoft 生产基础设施工程组织的合伙人。他最近在 Netflix 结束了为期六年的冒险，领导了负责站点可靠性、性能工程和云基础设施的组织。他在技术领域 20 多年的经验通过应用程序开发和大规模站点的可靠性和性能跨越系统管理。

<!-- English original
## Notes
-->

## 注释

<!-- English original
<a id="ref-ch01fn1"></a><sup>[1](#ref-ch01fn1-marker)</sup> See [Chapter 4, “Service Level Objectives”](https://landing.google.com/sre/book/chapters/service-level-objectives.html), from Google’s first <em>Site Reliability Engineering</em> book.
-->

<a id="ref-ch01fn1"></a><sup>[1](#ref-ch01fn1-marker)</sup> 参见 [第 4 章“服务等级目标”](https://landing.google.com/sre/book/chapters/service-level-objectives.html)，来自 Google 的第一本 <em>SRE</em> 书。
