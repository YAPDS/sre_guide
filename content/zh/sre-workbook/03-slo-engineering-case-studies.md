{
  "title": "第 3 章 SLO 工程实践案例",
  "heading": "第 3 章 SLO 工程实践案例",
  "weight": 11,
  "translationKey": "sre-workbook/03-slo-engineering-case-studies",
  "source": "https://learning.oreilly.com/library/view/the-site-reliability/9781492029496/ch03.html",
  "previous": "02-implementing-slos",
  "following": "04-monitoring"
}

> **机器翻译**：本页为机器翻译初稿，部分内容已校订。

<!-- English original
# Chapter 3. SLO Engineering Case Studies
-->

<!-- English original
<a id="ref-slo_engineering_case_studies"></a>
-->

<a id="ref-slo_engineering_case_studies"></a>

<!-- English original
<em>By Ben McCormack (Evernote) and<br> William Bonnell (The Home Depot)<br> with Garrett Plasky (Evernote), Alex Hidalgo,<br> Betsy Beyer, and Dave Rensin</em>
-->

<em>作者：Ben McCormack (Evernote) and<br> William Bonnell (The Home Depot)<br> 协作：Garrett Plasky (Evernote), Alex Hidalgo,<br> Betsy Beyer, and Dave Rensin</em>

<!-- English original
While many tenets of SRE were shaped within the walls of Google, its principles have long lived outside our gates.<a id="ref-idm140087958571568"></a> Many standard Google SRE practices have been discovered in parallel or otherwise been adopted by many other organizations across the industry.
-->

SRE 的许多基本理念是在 Google 内部形成的，但这些原则在其他地方也早有实践。<a id="ref-idm140087958571568"></a>业内许多组织独立摸索出了类似的做法，或通过其他途径采用了 Google SRE 的常规实践。

<!-- English original
SLOs are fundamental to the SRE model. <a id="ref-idm140087958569584"></a>Since we <a id="ref-idm140087958567712"></a>launched the Customer Reliability Engineering (CRE) team—a group of experienced SREs who help Google Cloud Platform (GCP) customers<a id="ref-idm140087958566496"></a> build more reliable services—almost every customer interaction starts and ends with SLOs.<a id="ref-idm140087958564656"></a>
-->

SLO 是 SRE 模型的基础。<a id="ref-idm140087958569584"></a>自从我们 <a id="ref-idm140087958567712"></a>发布客户可靠性工程（CRE） 团队——一群经验丰富的 SRE 帮助 Google Cloud 平台（GCP） 客户 <a id="ref-idm140087958566496"></a> 建立更可靠的服务以来，几乎每一次客户互动都以 SLO 开始和结束。<a id="ref-idm140087958564656"></a>

<!-- English original
Here we present two stories, told by two very different companies, that outline their journeys toward adopting an SLO and error budget–based approach while working with the Google CRE team. For a more general discussion about SLOs and error budgets, see [Chapter 2](02-implementing-slos.md#ref-implementing_slos) in this book, and [Chapter 3](http://bit.ly/2so6uOc) in our first book.
-->

在这里，我们展示了两家截然不同的公司讲述的两个故事，它们概述了他们在与 Google CRE 团队合作时采用基于 SLO 和错误预算的方法的旅程。有关 SLO 和错误预算的更一般性讨论，请参阅本书中的 [第 2](02-implementing-slos.md#ref-implementing_slos) 章和我们的第一本书中的 [第 3](http://bit.ly/2so6uOc) 章。

<!-- English original
<a id="ref-evernoteapostrophes_slo_story"></a>
-->

<a id="ref-evernoteapostrophes_slo_story"></a>

<!-- English original
<a id="sec-1"></a>
-->

<a id="sec-1"></a>

<!-- English original
## Evernote’s SLO Story
-->

## Evernote 的 SLO 实践

<!-- English original
<em>by Ben McCormack, Evernote</em>
-->

<em>作者：Ben McCormack, Evernote</em>

<!-- English original
Evernote is a cross-platform app that helps individuals and teams create, assemble, and share information. <a id="ref-ix_SLOEv"></a><a id="ref-ix_Evcase"></a>With more than 220 million users worldwide, we store over 12 billion pieces of information—a mix of text-based notes, files, and attachments/images—within the platform. Behind the scenes, the Evernote service is supported by 750+ MySQL instances.
-->

Evernote 是一款跨平台应用，帮助个人和团队创建、整理和分享信息。<a id="ref-ix_SLOEv"></a><a id="ref-ix_Evcase"></a>我们在全球拥有超过 2.2 亿用户，平台存储了超过 120 亿条信息，包括文字笔记、文件、附件和图片。支撑 Evernote 服务的是 750 多个 MySQL 实例。

<!-- English original
We introduced the concept of SLOs to Evernote as part of a much wider technology revamp aimed at increasing engineering velocity while maintaining quality of service. <a id="ref-idm140087958551040"></a>Our goals included:
-->

我们将 SLO 的概念引入 Evernote 作为更广泛的技术改造的一部分，旨在提高工程速度，同时保持服务质量。<a id="ref-idm140087958551040"></a>我们的目标包括：

<!-- English original
- Move engineering focus away from undifferentiated heavy lifting in datacenters and toward product engineering work that customers actually cared about. To that end, we stopped running our physical datacenters and moved to a public cloud.
- Revise the working model of operations and software engineers to support an increase in feature velocity while maintaining overall quality of service.
- Revamp how we look at SLAs to ensure that we increase focus on how failures impact our large global customer base.
-->

- 将工程重点从数据中心的无差别的繁重工作转移到客户真正关心的产品工程工作上。为此，我们停止运行我们的物理数据中心并转移到公共云。
- 修改操作和软件工程师的工作模型，以支持提高特征速度，同时保持整体服务质量。
- 修改我们看待 SLA 的方式，以确保我们更加关注故障如何影响我们庞大的全球客户群。

<!-- English original
These goals may look familiar to organizations across many industries. While no single approach to making these types of changes will work across the board, we hope that sharing our experience will provide valuable insights for others facing similar challenges.
-->

这些目标对于许多行业的组织来说可能看起来很熟悉。虽然没有单一的方法来进行这些类型的更改，但我们希望分享我们的经验将为面临类似挑战的其他人提供宝贵的见解。

<!-- English original
<a id="ref-why_did_evernote_adopt_the_sre_modelquest"></a>
-->

<a id="ref-why_did_evernote_adopt_the_sre_modelquest"></a>

<!-- English original
<a id="sec-2"></a>
-->

<a id="sec-2"></a>

<!-- English original
### Why Did Evernote Adopt the SRE Model?
-->

### Evernote 为什么采用 SRE 模式？

<!-- English original
At the outset of this transition, Evernote was characterized by a traditional ops/dev split: an operations team protected the sanctity <a id="ref-idm140087958546672"></a><a id="ref-idm140087958544896"></a><a id="ref-idm140087958542944"></a>of the production environment, while a development team was tasked with developing new product features for customers. These objectives were usually in conflict: the dev team felt constrained by lengthy operational requirements, while the ops team became frustrated when new code introduced new issues in production. As we swung wildly between these two goals, the ops and dev teams developed a frustrated and strained relationship. We wanted to reach a happier medium that better balanced the varying needs of the teams involved.
-->

在这种过渡的开始，Evernote 的特点是传统的 OPS/Dev 分裂：运维团队保护了生产环境的神圣性 <a id="ref-idm140087958546672"></a><a id="ref-idm140087958544896"></a><a id="ref-idm140087958542944"></a>，而开发团队的任务是为客户开发新的产品功能。这些目标通常是冲突的：开发团队感到受制于冗长的操作要求，而当新代码在生产中引入新问题时，OPS 团队感到沮丧。当我们在这两个目标之间疯狂地摇摆时，OPS 和开发团队建立了一种沮丧和紧张的关系。我们希望达到一个更快乐的媒介，更好地平衡所涉及的团队的不同需求。

<!-- English original
We attempted to address the gaps in this traditional dichotomy in various ways over the course of five-plus years. After trying out a “You wrote it, you run it” (development) model, and a “You wrote it, we run it for you” (operations) model, we moved toward an SLO-centric SRE approach.
-->

在五年多的时间里，我们试图以各种方式解决这种传统二分法中的差距。在尝试了“你写了它，你运行它”（开发）模型和一个“你写了它，我们为你运行”（操作）模型之后，我们转向了以 SLO 为中心的 SRE 方法。

<!-- English original
So what motivated Evernote to move in this direction?
-->

那么是什么促使 Evernote 朝这个方向前进呢？

<!-- English original
At Evernote, we view the core disciplines of operations and development as separate professional tracks in which engineers can specialize. One track is concerned with the nearly 24/7 ongoing delivery of a service to customers. The other is concerned with the extension and evolution of that service to meet customer needs in the future. These two disciplines have moved toward each other in recent years as movements like SRE and DevOps emphasize software development as applied to operations. (This convergence has been furthered by advances in datacenter automation and the growth of public clouds, both of which give us a datacenter that can be fully controlled by software.) On the other side of the spectrum, full-stack ownership and continuous deployment are increasingly applied to software development.
-->

在 Evernote，我们将运营和开发的核心学科视为工程师可以专业化的独立专业轨道。一轨道涉及近 24/7 的持续向客户提供服务。另一个关注该服务的扩展和发展，以满足未来客户的需求。近年来，随着 SRE 和 DevOps 等运动强调应用到运营中的软件开发，这两个学科相互转向。（数据中心自动化的进步和公共云的发展推动了这种融合，这两者都为我们提供了一个可以完全由软件控制的数据中心。）在频谱的另一方面，全栈所有权和持续部署越来越多地应用于软件开发。

<!-- English original
We were drawn to the SRE model because it fully embraces and accepts the differences between operations and development while encouraging teams to work toward a common goal. It does not try to transform operations engineers into application developers, or vice versa. Instead, it gives both a common frame of reference. In our experience, an error budget/SLO approach has led both teams to make similar decisions when presented with the same facts, as it removes a good deal of subjectivity from the conversation.
-->

我们被 SRE 模型所吸引，因为它完全接受并接受了运营和发展之间的差异，同时鼓励团队朝着共同的目标努力。它不会尝试将运营工程师转变为应用程序开发人员，反之亦然。相反，它提供了一个共同的参考框架。根据我们的经验，错误预算/SLO 方法导致两个团队在呈现相同的事实时做出类似的决定，因为它从对话中消除了大量的主观性。

<!-- English original
<a id="ref-introduction_of_slos_a_journey_in_progres"></a>
-->

<a id="ref-introduction_of_slos_a_journey_in_progres"></a>

<!-- English original
<a id="sec-3"></a>
-->

<a id="sec-3"></a>

<!-- English original
### Introduction of SLOs: A Journey in Progress
-->

### 引入 SLO 的历程

<!-- English original
The first part of our journey was the move from <a id="ref-ix_Evcaseintr"></a>physical<a id="ref-ix_SLOEvintr"></a> datacenters to Google Cloud Platform.<sup><a id="ref-ch03fn1-marker"></a>[1](#ref-ch03fn1)</sup> Once the Evernote service was up and running on GCP and stabilized, we introduced SLOs. Our objectives here were twofold:
-->

我们旅程的第一部分是从 <a id="ref-ix_Evcaseintr"></a>Physical <a id="ref-ix_SLOEvintr"></a> 数据中心迁移到 Google Cloud Platform。<sup><a id="ref-ch03fn1-marker"></a>[1](#ref-ch03fn1)</sup> 一旦 Evernote 服务在 GCP 上启动并稳定运行，我们就引入了 SLO。我们在这里的目标有两个：

<!-- English original
- Align teams internally around Evernote SLOs, ensuring that all teams were working within the new framework.
- Incorporate Evernote’s SLO into how we work with the Google Cloud team, who now had responsibility for our underlying infrastructure. Since we now had a new partner within the overall model, we needed to ensure the move to GCP did not dilute or mask our commitment to our users.
-->

- 围绕 Evernote SLO 内部协调团队，确保所有团队都在新框架内工作。
- 将 Evernote 的 SLO 融入我们与 Google Cloud 团队合作的方式中，该团队现在对我们的底层基础设施负责。由于我们现在在整体模型中有了一个新的合作伙伴，因此我们需要确保迁移到 GCP 不会淡化或掩盖我们对用户的承诺。

<!-- English original
After actively using SLOs for about nine months, Evernote is already on version 3 of its SLO practice!
-->

在积极使用 SLO 大约九个月后，Evernote 已经在其 SLO 实践的第 3 版中使用！

<!-- English original
Before getting into the technical details of an SLO, it is important to start the conversation from your customers’ point of view: what promises are you trying to uphold? Similar to most services, Evernote has many features and options that our users put to use in a variety of creative ways. <a id="ref-idm140087958536560"></a>We wanted to ensure we initially focused on the most important and common customer need: <em>the availability of the Evernote service for users to access and sync their content across multiple clients.</em> Our SLO journey started from that goal. We kept our first pass simple by focusing on uptime. Using this simple first approach, we could clearly articulate what we were measuring, and how.
-->

在进入 SLO 的技术细节之前，从客户的角度开始对话非常重要：你试图兑现哪些承诺？与大多数服务类似，Evernote 有许多功能和选项，我们的用户以各种创造性的方式使用。<a id="ref-idm140087958536560"></a>我们希望确保我们最初专注于最重要和最常见的客户需求：<em>Evernote 服务的可用性，可供用户访问和同步多个客户之间的内容。</em> 我们的 SLO 之旅从这个目标开始。我们通过专注于正常运行时间来保持我们的第一次简单通行证。使用这个简单的第一个方法，我们可以清楚地表达我们正在测量的内容以及如何测量。

<!-- English original
Our first SLOs document contained the following:
-->

我们的第一份 SLO 文件包含以下内容：

<!-- English original
**<dfn>A definition of the SLOs</dfn>**
-->

**<dfn>SLO 的定义</dfn>**

<!-- English original
This was an uptime measure: 99.95% uptime measured over a monthly window, set for certain services and methods.<a id="ref-idm140087958522384"></a> We chose this number based upon discussions with our internal customer support and product teams and—more importantly—user feedback. We deliberately chose to bind our SLOs to a calendar month versus a rolling period to keep us focused and organized when running service reviews.
-->

这是一个正常运行时间指标：为某些服务和方法设置的每月窗口中测量的 99.95% 正常运行时间。<a id="ref-idm140087958522384"></a> 我们根据与内部客户支持和产品团队的讨论以及更重要的是用户反馈选择了这个数字。我们故意选择将我们的 SLO 绑定到一个日历月，而不是滚动周期，以在运行服务评论时让我们保持专注和井井有条。

<!-- English original
**<dfn>What to measure, and how to measure it</dfn>**
-->

**<dfn>测量什么以及如何测量它</dfn>**

<!-- English original
**<dfn>What to measure</dfn>**
-->

**<dfn>测量什么</dfn>**

<!-- English original
We specified a service endpoint we <a id="ref-idm140087958516832"></a>could call to test whether the service was functioning as expected. In our case, we have a status page built into our service that exercises most of our stack and returns a 200 status code if all is well.
-->

我们指定了一个服务端点，我们 <a id="ref-idm140087958516832"></a> 可以调用来测试服务是否按预期运行。在我们的案例中，我们的服务中内置了一个状态值班告警，可以锻炼我们的大部分堆栈并返回 200 状态代码，如果一切顺利。

<!-- English original
**<dfn>How to measure</dfn>**
-->

**<dfn>如何测量</dfn>**

<!-- English original
We wanted a prober that called the status page periodically.<a id="ref-idm140087958511760"></a> We wanted that prober to be located completely outside of and independent from our environment so we could test <em>all</em> our components, including our load balancing stack. Our goal here was to make sure that we were measuring any and all failures of both the GCP service and the Evernote application. However, we did not want random internet issues to trigger false positives. <a id="ref-idm140087958514496"></a>We chose to use a third-party company that specializes in building and running such probers. We selected [Pingdom](http://www.pingdom.com/), but there are many others in the market. We conduct our measurements as follows:
-->

我们想要一个定期调用状态值班告警的问题。<a id="ref-idm140087958511760"></a> 我们希望该探测器完全位于环境之外且独立于我们的环境，以便我们可以测试 <em>所有</em> 组件，包括我们的负载均衡堆栈。我们的目标是确保我们测量 GCP 服务和 Evernote 应用程序的所有故障。但是，我们不希望随机的互联网问题触发误报。<a id="ref-idm140087958514496"></a>我们选择使用一家专门建造和运营此类探测器的第三方公司。我们选择了[pingdom](http://www.pingdom.com/)，但市场上还有很多其他的。我们按如下方式进行测量：

<!-- English original
- <strong>Frequency of probe:</strong> We poll our frontend nodes every minute.
- <strong>Location of probers:</strong> This setting is configurable; we currently use multiple probes in North America and Europe.
- <strong>Definition of “down”:</strong> If a prober check fails, the node is marked as Unconfirmed Down and then a second geographically separate prober performs a check. If the second check fails, the node is marked down for SLO calculation purposes. The node will continue to be marked as down as long as consecutive probe requests register errors.
-->

- <strong>探测频率：</strong> 我们每分钟轮询我们的前端节点。
- <strong>探测器的位置：</strong> 此设置是可配置的；我们目前在北美和欧洲使用多个探头。
- <strong>“down”的定义：</strong> 如果探测器检查失败，则该节点被标记为未确认的向下，然后第二个地理上独立的探测器执行检查。如果第二次检查失败，则将节点标记为 SLO 计算目的。只要连续的探测请求寄存器错误，该节点将继续被标记为 DOWN。

<!-- English original
**<dfn>How to calculate SLOs from monitoring data</dfn>**
-->

**<dfn>如何从监测数据计算 SLO</dfn>**

<!-- English original
Finally, we carefully documented how we calculate the SLO from the raw data we received from Pingdom.<a id="ref-idm140087958500240"></a> For example, we specified how to account for maintenance windows: we could not assume that all of our hundreds of millions of users knew about our published maintenance windows. Uninformed users would therefore experience these windows as generic and unexplained downtime, so our SLO calculations treated maintenance as downtime.
-->

最后，我们仔细记录了我们如何根据从 Pingdom 收到的原始数据计算 SLO。<a id="ref-idm140087958500240"></a> 例如，我们指定了如何考虑维护窗口：我们无法假设我们数亿的用户都知道我们发布的维护窗口。因此，不知情的用户会将这些窗口视为通用和无法解释的停机时间，因此我们的 SLO 计算将维护视为停机时间。

<!-- English original
Once we defined our SLOs, we had to do something with them. We wanted the SLOs to drive software and operations changes that would make our customers happier and keep them happy. How best to do this?
-->

一旦我们定义了我们的 SLO，我们就必须对他们做点什么。我们希望 SLO 能够推动软件和运营变更，让我们的客户更快乐并让他们满意。如何最好地做到这一点？

<!-- English original
We use the SLO/error budget concept as a method to allocate resources going forward.<a id="ref-idm140087958500736"></a> For example, if we missed the SLO for last month, that behavior helps us prioritize relevant fixes, improvements, and bug fixes. We keep it simple: teams from both Evernote and Google conduct a monthly review of SLO performance. At this meeting, we review the SLO performance from the previous month and perform a deep dive on any outages. Based on this analysis of the past month, we set action items for improvements that may not have been captured through the regular root-cause-analysis process.
-->

我们使用 SLO/错误预算概念作为未来分配资源的方法。<a id="ref-idm140087958500736"></a> 例如，如果我们上个月错过了 SLO，该行为有助于我们确定相关修复、改进和错误修复的优先级。我们保持简单：Evernote 和 Google 的团队每月对 SLO 性能进行审查。在本次会议上，我们回顾了上个月的 SLO 表现，并对任何中断进行了深入研究。基于对过去一个月的分析，我们为可能无法通过常规根因分析过程捕获的改进设置了操作项目。

<!-- English original
Throughout this process, our guiding principle has been “Perfect is the enemy of good.” Even when SLOs aren’t perfect, they’re good enough to guide improvements over time. A “perfect” SLO would be one that measures every possible user interaction with our service and accounts for all edge cases. While this is a great idea on paper, it would take many months to achieve (if achieving perfection were even possible)—time which we could use to improve the service. Instead, we selected an initial SLO that covered most, but not all, user interactions, which was a good proxy for quality of service.
-->

在整个过程中，我们的指导原则一直是“完美的敌人”。即使 SLO 并不完美，它们也足以指导随着时间的推移进行改进。一个“完美”的 SLO 将是衡量所有可能的用户与我们的服务交互并考虑所有边缘情况的 SLO。虽然这在纸面上是一个好主意，但需要几个月的时间才能实现（如果实现完美是可能的）——我们可以用来改进服务的时间。相反，我们选择了一个涵盖大多数（但不是全部）用户交互的初始 SLO，这是服务质量的一个很好的代表。

<!-- English original
Since we began, we have revised our SLOs twice, according to signals from both our internal service reviews and in response to customer-impacting outages. Because we weren’t aiming for perfect SLOs at the outset, we were comfortable with making changes to better align with the business. In addition to our monthly Evernote/Google review of SLO performance, we’ve settled on a six-month SLO review cycle, which strikes the right balance between changing SLOs too often and letting them become stale. In revising our SLOs, we’ve also learned that it’s important to balance what you would <em>like</em> to measure with what’s <em>possible</em> to measure.
-->

自从我们开始以来，我们已经两次修改了我们的 SLO，根据我们的内部服务评论和响应客户影响中断的信号。因为我们一开始的目标不是完美的 SLO，所以我们很乐意做出改变以更好地与业务保持一致。除了我们每月对 SLO 表现的 Evernote/Google 审查之外，我们还确定了一个为期六个月的 SLO 审查周期，这在经常改变 SLO 和让它们变得陈旧之间取得了适当的平衡。在修改我们的 SLO 时，我们还了解到，平衡你想要的 <em>喜欢</em> 与 <em>可能的</em> 来衡量的内容非常重要。

<!-- English original
Since introducing SLOs, the relationship between our operations and development teams has subtly but markedly improved.<a id="ref-idm140087958494752"></a> The teams now have a common measure of success: removing the human interpretation of quality of service (QoS) has allowed both teams to maintain the same view and standards. To provide just one example, SLOs provided a common ground when we had to facilitate multiple releases in a compressed timeline in 2017. While we chased down a complex bug, product development requested that we apportion our normal weekly release over multiple separate windows, each of which would potentially impact customers. By applying an SLO calculation to the problem and removing human subjectivity from the scenario, we were able to better quantify customer impact and reduce our release windows<a id="ref-idm140087958487552"></a> from five to two to minimize customer pain. <a id="ref-idm140087958488864"></a>
-->

自引入 SLO 以来，我们的运营和开发团队之间的关系已经微妙但显着改善。<a id="ref-idm140087958494752"></a> 团队现在有一个共同的成功衡量标准：消除人类对服务质量（QoS） 的解释使两支团队都能够保持相同的观点和标准。仅举一个例子，SLO 提供了一个共同点，我们必须在 2017 年的压缩时间线中促进多个版本。虽然我们追踪了一个复杂的错误，但产品开发要求我们在多个单独的窗口上分配正常的每周发布，每个窗口都可能影响客户。通过对问题应用 SLO 计算并从场景中移除人性主观性，我们能够更好地量化客户影响并将我们的发布窗口 <a id="ref-idm140087958487552"></a> 减少到 5 到 2，以最大限度地减少客户的痛苦。 <a id="ref-idm140087958488864"></a>

<!-- English original
<a id="ref-breaking_down_the_slo_wall_between_custom"></a>
-->

<a id="ref-breaking_down_the_slo_wall_between_custom"></a>

<!-- English original
<a id="sec-4"></a>
-->

<a id="sec-4"></a>

<!-- English original
### Breaking Down the SLO Wall Between Customer and Cloud Provider
-->

### 打破客户与云服务商之间的 SLO 壁垒

<!-- English original
A virtual wall between customer and cloud provider concerns might seem natural or inevitable.<a id="ref-idm140087958480448"></a><a id="ref-idm140087958480976"></a> While Google has SLOs and SLAs (service level agreements) for the GCP platforms we<a id="ref-idm140087958492800"></a> run Evernote on, Evernote has its own SLOs and SLAs.<a id="ref-idm140087958491520"></a> It’s not always expected that two such engineering teams would be informed about each other’s SLAs.<a id="ref-idm140087958481328"></a>
-->

客户和云提供商关注点之间的虚拟墙似乎是自然的或不可避免的。<a id="ref-idm140087958480448"></a><a id="ref-idm140087958480976"></a> 虽然 Google 为我们 <a id="ref-idm140087958492800"></a> 运行 Evernote 的 GCP 平台制定了 SLO 和 SLA（服务等级协议），但 Evernote 有自己的 SLO 和 SLA。<a id="ref-idm140087958491520"></a> 并不总是期望两个这样的工程团队会被告知彼此的 SLA。<a id="ref-idm140087958481328"></a>

<!-- English original
Evernote never wanted such a wall. Of course, we could have engineered to a dividing wall, basing our SLOs and SLAs on the underlying GCP metrics. Instead, from the beginning, we wanted Google to understand which performance characteristics were most important to us, and why. We wanted to align Google’s objectives with ours, and for both companies to view Evernote’s reliability successes and failures as shared responsibilities. To achieve this, we needed a way to:
-->

Evernote 从不想要这样的墙。当然，我们本可以设计一个分隔墙，基于我们的 SLO 和 SLA 的基础 GCP 指标。相反，从一开始，我们就希望 Google 了解哪些性能特征对我们最重要，以及为什么。我们希望将 Google 的目标与我们的目标保持一致，并让两家公司将 Evernote 的可靠性成功和失败视为共同的责任。为此，我们需要一种方法：

<!-- English original
- Align objectives
- Ensure our partner (in this case, Google) really understood what’s important to us
- Share both successes and failures
-->

- 对齐目标
- 确保我们的合作伙伴（在这种情况下，Google）真正了解对我们来说重要的事情
- 分享成功和失败

<!-- English original
Most service providers manage to the published SLO/SLAs for their cloud services. Working within this context is important, but it can’t holistically represent how well our service is running within the cloud provider’s environment.
-->

大多数服务提供商为其云服务管理已发布的 SLO/SLA。在这种情况下工作很重要，但它不能全面地代表我们的服务在云提供商环境中的运行情况。

<!-- English original
For example, a given cloud provider probably runs hundreds of thousands of virtual machines globally, which they manage for uptime and availability. GCP promises 99.95% availability for Compute Engine (i.e., its virtual machines).<a id="ref-idm140087958469952"></a><a id="ref-idm140087958473152"></a> Even when GCP SLO graphs are green (i.e., above 99.95%), Evernote’s view of the same SLO might be very different: because our virtual machine footprint is only a small percentage of the global GCP number, outages isolated to our region (or isolated for other reasons) may be “lost” in the overall rollup to a global level.
-->

例如，某个云提供商可能会在全球范围内运行数十万台虚拟机，他们管理的是正常运行时间和可用性。GCP 承诺 Compute Engine（即其虚拟机）的 99.95% 可用性。<a id="ref-idm140087958469952"></a><a id="ref-idm140087958473152"></a> 即使当 GCP SLO 图为绿色（即高于 99.95%）时，Evernote 对同一 SLO 的观点也可能非常不同：因为我们的虚拟机占用空间仅占全球 GCP 数量的一小部分，因此中断与我们的区域隔离（或出于其他原因而孤立）可能在整体汇总中“丢失”到全球水平。

<!-- English original
To correct for scenarios like this, we share our SLO and real-time performance against SLO with Google. As a result, both the Google CRE team and Evernote work with same performance dashboards. This may seem like a very simple point, but has proven a rather powerful way to drive truly customer-focused behavior. As a result, rather than receiving generic “Service X is running slow”–type notifications, Google provides us with notifications that are more specific to our environment. For example, in addition to a generic “GCP load balancing environment is running slow today,” we’ll also be informed that this issue is causing a 5% impact to Evernote’s SLO. This relationship also helps teams within Google, who can see how their actions and decisions impact customers.
-->

为了更正这种情况，我们与 Google 分享了针对 SLO 的 SLO 和实时性能。因此，Google CRE 团队和 Evernote 都使用相同的性能仪表盘。这似乎是一个非常简单的点，但已被证明是推动真正以客户为中心的行为的一种相当强大的方式。因此，Google 没有收到通用的“Service X 运行缓慢”类型的通知，而是为我们提供了更具体的通知，这些通知更适合我们的环境。例如，除了通用的“GCP 负载均衡环境今天运行缓慢”之外，我们还会被告知此问题对 Evernote 的 SLO 造成 5% 的影响。这种关系还可以帮助 Google 中的团队，他们可以查看他们的行动和决策如何影响客户。

<!-- English original
This two-way relationship has also given us a very effective framework to support major incidents.<a id="ref-idm140087958470336"></a> Most of the time, the usual model of P1–P5 tickets and regular support channels works well and allows us to maintain good service and a good relationship with Google. But we all know there are times when a P1 ticket (“major impact to our business”) is not enough—the times when your whole service is on the line and you face extended business impact.
-->

这种双向关系也为我们提供了一个非常有效的框架来支持重大事件。<a id="ref-idm140087958470336"></a> 大多数时候，P1-P5 工单和常规支持渠道的通常模式效果很好，让我们能够与 Google 保持良好的服务和良好的关系。但我们都知道，有时 P1 工单（“对我们的业务的重大影响”）是不够的——你的整个服务在线且你面临着广泛的业务影响的时候。

<!-- English original
At times like these, our shared SLOs and relationship with the CRE team come to fruition. We have a common understanding that if the SLO impact is high enough, both parties will treat the issue as a P1 ticket with special handling. Quite often, this means that Evernote and Google’s CRE Team rapidly mobilize on a shared conference bridge. The Google CRE team monitors the SLO we jointly defined and agreed upon, allowing us to remain in sync in terms of prioritization and appropriate responses.
-->

在这样的时候，我们共同的 SLO 和与 CRE 团队的关系取得了成果。我们有一个共同的理解，如果 SLO 的影响足够高，双方将把这个问题视为 P1 票，并特别处理。很多时候，这意味着 Evernote 和 Google 的 CRE 团队在共享的会议桥上迅速动员起来。Google CRE 团队监控我们共同定义和同意的 SLO，使我们能够在优先级和适当的响应方面保持同步。

<!-- English original
<a id="ref-current_state"></a>
-->

<a id="ref-current_state"></a>

<!-- English original
<a id="sec-5"></a>
-->

<a id="sec-5"></a>

<!-- English original
### Current State
-->

### 现状

<!-- English original
After actively using SLOs for about nine months, Evernote is already on version 3 of its SLO practice.<a id="ref-idm140087958461936"></a> <a id="ref-idm140087958463632"></a>The next version of SLOs will progress from our simple uptime SLO. We plan to start probing individual API calls and accounting for the in-client view of metrics/performance so we can represent user QoS even better.
-->

在积极使用 SLO 大约九个月后，Evernote 已经在其 SLO 实践的第 3 版中使用。<a id="ref-idm140087958461936"></a> <a id="ref-idm140087958463632"></a>SLO 的下一个版本将从我们简单的 Uptime SLO 中进行。我们计划开始探测单个 API 调用并考虑客户端的指标/性能视图，以便我们可以更好地表示用户 QoS。

<!-- English original
By providing a standard and defined way of measuring QoS, SLOs have allowed Evernote to better focus on how our service is running. We can now have data-driven conversations—both internally, and with Google—about the impact of outages, which enables us to drive service improvements, ultimately making for more effective support teams and happier customers.<a id="ref-idm140087958456000"></a><a id="ref-idm140087958459712"></a>
-->

通过提供标准和明确的 QoS 测量方法，SLO 使 Evernote 能够更好地关注我们的服务如何运行。我们现在可以就中断的影响进行数据驱动的内部和 Google 对话，这使我们能够推动服务改进，最终为更有效的支持团队和更快乐的客户提供服务。<a id="ref-idm140087958456000"></a><a id="ref-idm140087958459712"></a>

<!-- English original
<a id="ref-home_depotapostrophes_slo_story"></a>
-->

<a id="ref-home_depotapostrophes_slo_story"></a>

<!-- English original
<a id="sec-6"></a>
-->

<a id="sec-6"></a>

<!-- English original
## The Home Depot’s SLO Story
-->

## 家得宝的 SLO 实践

<!-- English original
<em>by William Bonnell, The Home Depot</em>
-->

<em>作者：William Bonnell, The Home Depot</em>

<!-- English original
The Home Depot (THD) is the world’s largest home improvement retailer: we have more than 2,200 stores across <a id="ref-ix_SLOHD"></a>North America,<a id="ref-ix_HDcase"></a> each filled with more than 35,000 unique products (and supplemented with over 1.5 million products online). Our infrastructure hosts a variety of software applications that support nearly 400,000 associates and process more than 1.5 billion customer transactions per year. The stores are deeply integrated with a global supply chain and an ecommerce website that receives more than 2 billion visits per year.<a id="ref-idm140087958449104"></a>
-->

家得宝（The Home Depot，简称 THD）是全球最大的家居建材零售商。我们在<a id="ref-ix_SLOHD"></a>北美<a id="ref-ix_HDcase"></a>有 2,200 多家门店，每家门店都有超过 35,000 种商品，线上还提供超过 150 万种商品。我们的基础设施运行着多种应用程序，为近 40 万名员工提供支持，每年处理超过 15 亿笔客户交易。门店与全球供应链和电商网站紧密相连，网站每年的访问量超过 20 亿次。<a id="ref-idm140087958449104"></a>

<!-- English original
In a recent refresh to our operations approach aimed at increasing the velocity and quality of our software development, THD both pivoted to Agile software development and changed how we design and manage our software. We moved from centralized support teams that supported large, monolithic software packages to a microservices architecture led by small, independently operated software development teams. As a result, our system now had smaller chunks of constantly changing software, which also needed to be integrated across the stack.
-->

在最近一次刷新我们的运营方法中，旨在提高我们软件开发的速度和质量，THD 既转向敏捷软件开发，又改变了我们设计和管理软件的方式。我们从支持大型单片软件包的集中支持团队转变为由独立运营的小型软件开发团队领导的微服务架构。结果，我们的系统现在有更小的不断变化的软件，这些软件也需要集成到整个堆栈中。

<!-- English original
Our move to microservices was complemented by a move to a new “freedom and responsibility culture” of full-stack ownership. This approach gives developers freedom to push code when they want, but also makes them jointly responsible for the operations of their service. For this model of joint ownership to work, operations and development teams need to speak a common language that promotes accountability and cuts across complexity: service level objectives. Services that depend upon each other need to know information like:
-->

我们转向微服务的举动与全栈所有权的新“自由和责任文化”相辅相成。这种方法使开发人员可以在他们需要时自由推送代码，同时也使他们共同负责其服务的操作。对于这种共同所有权的工作模式，运营和开发团队需要说一种共同语言，以促进问责制和跨越复杂性的削减：服务等级目标。相互依赖的服务需要知道以下信息：

<!-- English original
- How reliable is your service? Is it built for three 9s, three and a half 9s, or four 9s (or better)? Is there planned downtime?
- What kind of latency can I expect at the upper bounds?
- Can you handle the volume of requests I am going to send? How do you handle overload? Has your service achieved its SLOs over time?
-->

- 你的服务有多可靠？它是为三个 9、3 半 9 还是四个 9s（或更好）而建造的？有计划的停机时间吗？
- 我可以在上限期待什么样的延迟？
- 你能处理我要发送的请求量吗？你如何处理超载？随着时间的推移，你的服务是否实现了 SLO？

<!-- English original
If every service could provide transparent and consistent answers to these questions, teams would have a clear view into their dependencies, which allows for better communication and increased trust and accountability between teams.
-->

如果每项服务都可以为这些问题提供透明和一致的答案，团队将清楚地了解他们的依赖关系，从而实现团队之间更好的沟通和增加信任和问责制。

<!-- English original
<a id="ref-slo_culture_project"></a>
-->

<a id="ref-slo_culture_project"></a>

<!-- English original
<a id="sec-7"></a>
-->

<a id="sec-7"></a>

<!-- English original
### The SLO Culture Project
-->

### SLO 文化项目

<!-- English original
Before we began this shift in our service model, The Home Depot didn’t have a culture of SLOs.<a id="ref-idm140087958442768"></a><a id="ref-idm140087958443456"></a> Monitoring tools and dashboards were plentiful, but were scattered everywhere and didn’t track data over time. We weren’t always able to pinpoint the service at the root of a given outage. Often, we began troubleshooting at the user-facing service and worked backward until we found the problem, wasting countless hours. If a service required planned downtime, its dependent services were surprised. If a team needed to build a three and a half 9s service, they wouldn’t know if the service they had a hard dependency on could support them with even better uptime (four 9s). These disconnects caused confusion and disappointment between our software development and operations teams.
-->

在我们开始这种服务模式的转变之前，家得宝没有 SLO 的文化。<a id="ref-idm140087958442768"></a><a id="ref-idm140087958443456"></a> 监控工具和仪表盘很丰富，但分散在各处，不会随着时间的推移跟踪数据。我们并不总是能够在给定中断的根源处精确定位服务。通常，我们开始在面向用户的服务上进行故障排查，并向后工作直到我们发现问题，浪费了无数时间。如果一项服务需要计划的停机时间，其依赖服务就会感到惊讶。如果一个团队需要建立一个三分半的 9s 服务，他们将不知道他们依赖的服务是否可以用更好的正常运行时间来支持他们（四个 9 秒）。这些脱节造成了我们的软件开发和运维团队之间的混乱和失望。

<!-- English original
We needed to address these disconnects by building a common culture of SLOs. Doing so required an overarching strategy to influence people, process, and technology. Our efforts spanned four general areas:
-->

我们需要通过建立 SLO 的共同文化来解决这些脱节。这样做需要一个总体战略来影响人员、流程和技术。我们的努力跨越了四个一般领域：

<!-- English original
**<dfn>Common vernacular</dfn>**
-->

**<dfn>普通白话</dfn>**

<!-- English original
Define SLOs in the context of THD. Define how to measure them in a consistent way.
-->

在 THD 的上下文中定义 SLO。定义如何以一致的方式衡量它们。

<!-- English original
**<dfn>Evangelism</dfn>**
-->

**<dfn>传福音</dfn>**

<!-- English original
Spread the word across the company.
-->

在公司中传播信息。

<!-- English original
- Create training material to sell why SLOs matter, road shows across the company, internal blogs, and promotional materials like t-shirts and stickers.<a id="ref-idm140087958428784"></a>
- Enlist a few early adopters to implement SLOs and demonstrate the value to others.
- Establish a catchy acronym (VALET; as discussed later) to help the idea spread.
- Create a training program (FiRE Academy: Fundamentals in Reliability Engineering) to train developers on SLOs and other reliability concepts.<sup><a id="ref-ch03fn2-marker"></a>[2](#ref-ch03fn2)</sup>
-->

- 创建培训材料以出售为什么 SLO 很重要、公司的路演、内部博客和 T 恤和贴纸等宣传材料。<a id="ref-idm140087958428784"></a>
- 招募一些早期采用者来实施 SLO 并向其他人展示其价值。
- 建立一个引人注目的首字母缩写词（代客；如后面讨论的）以帮助这个想法传播。
- 创建一个培训计划（Fire Academy：可靠性工程基础），以培训开发人员了解 SLO 和其他可靠性概念。<sup><a id="ref-ch03fn2-marker"></a>[2](#ref-ch03fn2)</sup>

<!-- English original
**<dfn>Automation</dfn>**
-->

**<dfn>自动化</dfn>**

<!-- English original
To reduce the friction of adoption, implement a metric collection platform to automatically <a id="ref-idm140087958421232"></a>collect service level indicators for any service deployed to production. These SLIs can later be more easily turned into SLOs.
-->

为了减少采用的摩擦，实现一个度量收集平台，以自动收集部署到生产中的任何服务的服务等级指标 <a id="ref-idm140087958421232"></a>。这些 SLI 以后可以更容易地变成 SLO。

<!-- English original
**<dfn>Incentive</dfn>**
-->

**<dfn>激励</dfn>**

<!-- English original
Establish annual goals for all development managers to set and measure SLOs for their <a id="ref-idm140087958418896"></a>services.
-->

为所有发展经理制定年度目标，为他们的 <a id="ref-idm140087958418896"></a> 服务设定和衡量 SLO。

<!-- English original
Establishing a common vernacular was critical to getting everybody on the same page. We also wanted to keep this framework as simple as possible to help the idea spread faster.<a id="ref-idm140087958420112"></a> To get started, we took a critical look at the metrics we monitored across our various services and discovered some patterns.<a id="ref-idm140087958414880"></a><a id="ref-idm140087958416400"></a><a id="ref-idm140087958413472"></a> Every service monitored some form of its <em>traffic volume</em>, <em>latency</em>, <em>errors</em>, and <em>utilization</em>—metrics <a id="ref-idm140087958410528"></a><a id="ref-idm140087958409056"></a>that map closely to Google SRE’s [Four Golden Signals](http://bit.ly/2LSLpDQ). In addition, many services monitored <em>uptime or availability</em> distinctly from errors. Unfortunately, across the board, all categories of metrics were inconsistently monitored, were named differently, or had insufficient data.<a id="ref-idm140087958407904"></a>
-->

建立一个共同的白话对于让每个人都在同一值班告警上至关重要。我们还希望使这个框架尽可能简单，以帮助该想法更快地传播。<a id="ref-idm140087958420112"></a> 为了开始，我们对我们在各种服务中监控的指标进行了批判性的研究，并发现了一些模式。<a id="ref-idm140087958414880"></a> <a id="ref-idm140087958416400"></a> <a id="ref-idm140087958413472"></a> 每项服务都监控某种形式的 <em>流量</em> , <em>延迟</em>、<em>错误</em> 和<em>利用率</em> —metrics <a id="ref-idm140087958410528"></a> <a id="ref-idm140087958409056"></a> 与 Google SRE [四个金色信号](http://bit.ly/2LSLpDQ) 密切相关。此外，许多服务监控<em>的正常运行时间或可用性</em>与错误明显不同。不幸的是，所有类别的指标都受到不一致的监控、不同的命名或数据不足。<a id="ref-idm140087958407904"></a>

<!-- English original
None of our services had SLOs. The closest metric our production systems had to a customer-facing SLO was support tickets. <a id="ref-idm140087958408208"></a>The primary (and often only) way we measured the reliability of the applications deployed to our stores was by tracking the number of support calls our internal support desk receives.
-->

我们的服务都没有 SLO。我们的生产系统与面向客户的 SLO 最接近的指标是支持工单。<a id="ref-idm140087958408208"></a>我们测量部署到我们商店的应用程序的可靠性的主要（通常也是唯一的）方式是通过跟踪我们的内部支持台收到的支持电话的数量。

<!-- English original
<a id="ref-our_first_set_of_slos"></a>
-->

<a id="ref-our_first_set_of_slos"></a>

<!-- English original
<a id="sec-8"></a>
-->

<a id="sec-8"></a>

<!-- English original
### Our First Set of SLOs
-->

### 第一组 SLO

<!-- English original
We couldn’t create SLOs for every aspect of our systems that could be measured, so we had to decide which metrics or SLIs should also have SLOs.<a id="ref-ix_HDcase1st"></a><a id="ref-ix_SLOHD1st"></a>
-->

我们无法为系统的各个方面创建 SLO，因此我们必须决定哪些指标或 SLI 也应该具有 SLO。<a id="ref-ix_HDcase1st"></a><a id="ref-ix_SLOHD1st"></a>

<!-- English original
<a id="ref-availability_and_latency_for_api_calls"></a>
-->

<a id="ref-availability_and_latency_for_api_calls"></a>

<!-- English original
<a id="sec-9"></a>
-->

<a id="sec-9"></a>

<!-- English original
#### Availability and latency for API calls
-->

#### API 调用的可用性和延迟

<!-- English original
We decided that each microservice had to have availability and latency SLOs for its API calls that were called by <em>other</em> microservices. <a id="ref-idm140087958394944"></a><a id="ref-idm140087958393168"></a><a id="ref-idm140087958391840"></a>For example, the Cart microservice called the Inventory microservice. For those API calls, the Inventory microservice published SLOs that the Cart microservice (and other microservices that needed Inventory) could consult to determine if the Inventory microservice could meet its reliability requirements
-->

我们决定每个微服务都必须为其 API 调用提供可用性和延迟 SLO，这些调用由 <em>其他</em> 微服务调用。<a id="ref-idm140087958394944"></a><a id="ref-idm140087958393168"></a><a id="ref-idm140087958391840"></a>例如，购物车微服务称为库存微服务。对于这些 API 调用，库存微服务发布的 SLO，即 CART 微服务（以及其他需要库存的微服务）可以咨询以确定库存微服务是否可以满足其可靠性要求

<!-- English original
<a id="ref-infrastructure_utilization"></a>
-->

<a id="ref-infrastructure_utilization"></a>

<!-- English original
<a id="sec-10"></a>
-->

<a id="sec-10"></a>

<!-- English original
#### Infrastructure utilization
-->

#### 基础设施利用率

<!-- English original
Teams at THD measure infrastructure utilization in different ways, but the most typical measurement is real-time infrastructure utilization at one minute granularity.<a id="ref-idm140087958389568"></a> We decided against setting utilization SLOs for a few reasons. To begin with, microservices aren’t overly concerned with this metric—your users don’t really care about utilization as long as you can handle the traffic volume, your microservice is up, it’s responding quickly, it’s not throwing errors, and you’re not in danger of running out of capacity. Additionally, our impending move to the cloud meant that utilization would be less of a concern, so cost planning would overshadow capacity planning. (We’d still need to monitor utilization and perform capacity planning, but we didn’t need to include it in our SLO framework.)
-->

THD 的团队以不同的方式衡量基础设施利用率，但最典型的衡量标准是一分钟粒度的实时基础设施利用率。<a id="ref-idm140087958389568"></a> 由于几个原因，我们决定不设置使用 SLO。首先，微服务并没有过分关注这个指标——只要你能处理流量，你的微服务已经启动，响应速度很快，它没有抛出错误，你也没有用完的危险，你的用户并不真正关心利用率。容量。此外，我们即将转向云意味着利用率将不再那么令人担忧，因此成本规划将掩盖容量规划。（我们仍然需要监控利用率和执行容量规划，但我们不需要将其包含在我们的 SLO 框架中。）

<!-- English original
<a id="ref-traffic_volume"></a>
-->

<a id="ref-traffic_volume"></a>

<!-- English original
<a id="sec-11"></a>
-->

<a id="sec-11"></a>

<!-- English original
#### Traffic volume
-->

#### 流量

<!-- English original
Because THD didn’t already have a culture of capacity planning, we needed a mechanism for software and<a id="ref-idm140087958384816"></a> operations teams to communicate how much volume their service could handle.<a id="ref-idm140087958381520"></a> Traffic was easy to define as requests to a service, but we needed to decide if we should track average requests per second, peak requests per second, or the volume of requests over the reporting time period. We decided to track all three and let each service select the most appropriate metric. We debated whether or not to set an SLO for traffic volume because this metric is determined by user behavior, rather than internal factors that we can control. Ultimately, we decided that as a retailer we needed to size our service for peaks like Black Friday, so we set an SLO according to expected peak capacity.
-->

因为 THD 还没有能力规划文化，我们需要一个软件机制和 <a id="ref-idm140087958384816"></a> 运维团队来传达他们的服务可以处理多少数量。<a id="ref-idm140087958381520"></a> 流量很容易定义为对服务的请求，但我们需要决定是否应该跟踪每秒的平均请求、每秒的峰值请求或在报告时间段内的请求数量。我们决定跟踪所有三个，让每个服务选择最合适的指标。我们争论是否为流量量设置 SLO，因为该指标是由用户行为而不是我们可以控制的内部因素决定的。最终，我们决定作为一家零售商，我们需要为黑色星期五等高峰量化我们的服务，因此我们根据预期的峰值容量设置了 SLO。

<!-- English original
<a id="ref-latency"></a>
-->

<a id="ref-latency"></a>

<!-- English original
<a id="sec-12"></a>
-->

<a id="sec-12"></a>

<!-- English original
#### Latency
-->

#### 延迟

<!-- English original
We let each service define its SLO for latency and determine where to best measure it.<a id="ref-idm140087958371840"></a> Our only request was that a service should supplement our common white-box performance monitoring with black-box monitoring to catch issues caused by the network or other layers like caches and proxies that fail outside the microservice. We also decided that percentiles were more appropriate than arithmetic averages. At minimum, services needed to hit a 90th percentile target; user-facing services had a preferred target of 95th and/or 99th percentile.
-->

我们让每个服务定义其 SLO 的延迟并确定在哪里最好地衡量它。<a id="ref-idm140087958371840"></a> 我们唯一的要求是，服务应该通过黑盒监控来补充我们常见的白盒性能监控，以捕获网络或其他层（如缓存和微服务之外的代理故障）引起的问题。我们还认为百分位数比算术平均值更合适。至少，达到第 90 个百分位目标所需的服务；面向用户的服务的首选目标是第 95 个和/或第 99 个百分位数。

<!-- English original
<a id="ref-errors"></a>
-->

<a id="ref-errors"></a>

<!-- English original
<a id="sec-13"></a>
-->

<a id="sec-13"></a>

<!-- English original
#### Errors
-->

#### 错误

<!-- English original
Errors were somewhat complicated to account for.<a id="ref-idm140087958370592"></a> Since we were primarily dealing with web services, we had to standardize what constitutes an error and how to return errors. <a id="ref-idm140087958376320"></a>If a web service encountered an error, we naturally standardized on HTTP response codes:
-->

错误有点复杂。<a id="ref-idm140087958370592"></a> 由于我们主要处理 Web 服务，因此我们必须标准化什么是错误以及如何返回错误。<a id="ref-idm140087958376320"></a>如果一个 Web 服务遇到错误，我们自然会对 HTTP 响应代码进行标准化：

<!-- English original
- A service should not indicate an error in the body of a 2xx response; rather, it should throw either a 4xx or a 5xx.
- An error caused by a problem with the service (for example, out of memory) should throw a 5xx error.
- An error caused by the client (for example, sending a malformed request) should throw a 4xx error.
-->

- 服务不应指示 2xx 响应主体中的错误；相反，它应该抛出 4xx 或 5xx。
- 由服务问题（例如，内存不足）引起的错误应抛出 5xx 错误。
- 由客户端引起的错误（例如，发送格式错误的请求）应抛出 4xx 错误。

<!-- English original
After much deliberation, we decided to track both 4xx and 5xx errors, but used 5xx errors only to set SLOs. Similar to our approach for other SLO-related elements, we kept this dimension generic so that different applications could leverage it for different contexts. For example, in addition to HTTP errors, errors for a batch processing service might be the number of records that failed to process.
-->

经过深思熟虑，我们决定同时跟踪 4xx 和 5xx 错误，但仅使用 5xx 错误来设置 SLO。与我们的其他 SLO 相关元素的方法类似，我们将此维度保持为通用，以便不同的应用程序可以将其用于不同的上下文。例如，除了 HTTP 错误之外，批处理服务的错误可能是无法处理的记录数。

<!-- English original
<a id="ref-tickets"></a>
-->

<a id="ref-tickets"></a>

<!-- English original
<a id="sec-14"></a>
-->

<a id="sec-14"></a>

<!-- English original
#### Tickets
-->

#### 工单

<!-- English original
As previously mentioned, tickets were originally the primary way we evaluated most of our production software.<a id="ref-idm140087958364752"></a> For historical reasons, we decided to continue to track tickets alongside our other SLOs. You can consider this metric as analogous to something like “software operation level.”
-->

如前所述，工单最初是我们评估大部分生产软件的主要方式。<a id="ref-idm140087958364752"></a> 由于历史原因，我们决定继续跟踪我们的其他 SLO 的工单。你可以将此指标视为类似于“软件操作级别”。

<!-- English original
<a id="ref-valet"></a>
-->

<a id="ref-valet"></a>

<!-- English original
<a id="sec-15"></a>
-->

<a id="sec-15"></a>

<!-- English original
#### VALET
-->

#### VALET

<!-- English original
We summed up our new SLOs into a <a id="ref-idm140087958362000"></a>handy acronym: VALET.
-->

我们将我们的新 SLO 总结为 <a id="ref-idm140087958362000"></a> 方便的首字母缩略词：代客。

<!-- English original
**<dfn>Volume (traffic)</dfn>**
-->

**<dfn>业务量（流量）</dfn>**

<!-- English original
How much business volume can <a id="ref-idm140087958357136"></a>my service handle?
-->

<a id="ref-idm140087958357136"></a>我的服务可以处理多少业务量？

<!-- English original
**<dfn>Availability</dfn>**
-->

**<dfn>可用性</dfn>**

<!-- English original
Is the service up when I need it?
-->

在我需要的时候服务会启动吗？

<!-- English original
**<dfn>Latency</dfn>**
-->

**<dfn>延迟</dfn>**

<!-- English original
Does the service respond fast when I use it?
-->

当我使用它时，服务会响应快速吗？

<!-- English original
**<dfn>Errors</dfn>**
-->

**<dfn>错误</dfn>**

<!-- English original
Does the service throw an error when I use it?
-->

使用时服务会抛出错误吗？

<!-- English original
**<dfn>Tickets</dfn>**
-->

**<dfn>工单</dfn>**

<!-- English original
Does the service require manual<a id="ref-idm140087958350656"></a> intervention to <a id="ref-idm140087958348832"></a>complete my request?
-->

服务是否需要手动 <a id="ref-idm140087958350656"></a> 干预才能 <a id="ref-idm140087958348832"></a> 完成我的请求？

<!-- English original
<a id="ref-evangelizing_slos"></a>
-->

<a id="ref-evangelizing_slos"></a>

<!-- English original
<a id="sec-16"></a>
-->

<a id="sec-16"></a>

<!-- English original
### Evangelizing SLOs
-->

### 推广 SLO

<!-- English original
Armed with an easy-to-remember acronym, we set<a id="ref-idm140087958344592"></a> out to <a id="ref-idm140087958345344"></a>evangelize <a id="ref-idm140087958342464"></a>SLOs to the enterprise:
-->

有了一个易于记忆的首字母缩略词，我们将<a id="ref-idm140087958344592"></a>设置为<a id="ref-idm140087958345344"></a>向企业传福音<a id="ref-idm140087958342464"></a>SLO：

<!-- English original
- Why SLOs are important
- How SLOs support our “freedom and responsibility” culture
- What should be measured
- What to do with the results
-->

- 为什么 SLO 很重要
- SLO 如何支持我们的“自由和责任”文化
- 应该测量什么
- 如何处理结果

<!-- English original
Since developers were now responsible for the operation of their software, they needed to establish SLOs to demonstrate their ability to build and support reliable software, and also to communicate with the consumers of their services and product managers for customer-facing services. However, most of this audience was unfamiliar with concepts like SLAs and SLOs, so they needed to be educated on this new VALET framework.
-->

由于开发人员现在负责其软件的运行，他们需要建立 SLO 来展示他们构建和支持可靠软件的能力，并与他们的服务消费者和产品经理进行面向客户的服务进行沟通。然而，这些观众中的大多数人都不熟悉 SLA 和 SLO 等概念，因此他们需要接受有关这个新代客框架的教育。

<!-- English original
As we needed to secure executive backing for our move to SLOs, our education campaign started with senior leadership. We then met with development teams one by one to espouse the values of SLOs. We encouraged teams to move from their custom metric-tracking mechanisms (which were often manual) to the VALET framework. To keep the momentum going, we sent a weekly SLO report in VALET format, which we paired with commentary around general reliability concepts and lessons learned from internal events, to senior leadership. This also helped frame business metrics like purchase orders created (Volume) or purchase orders that failed to process (Errors) in terms of VALET.
-->

由于我们需要获得高管的支持，我们搬到 SLO，我们的教育活动始于高级领导层。然后，我们与开发团队一一会面，以支持 SLO 的价值观。我们鼓励团队从他们的自定义指标跟踪机制（通常是手动的）转移到代客框架。为了保持势头，我们每周发送一份 Valet 格式的 SLO 报告，我们将有关一般可靠性概念和从内部活动中吸取的教训的评论与高级领导层配对。这也有助于框架诸如创建的采购订单（数量）或未能根据代客处理（错误）的采购订单等业务指标。

<!-- English original
We also scaled our evangelism in a number of ways:
-->

我们还通过多种方式扩展了我们的传福音：

<!-- English original
- We set up an internal WordPress site to host blogs about VALET and reliability, outlinking to useful resources.
- We conducted internal Tech Talks (including a Google SRE guest speaker) to discuss general reliability concepts and how to measure with VALET.
- We conducted a series of VALET training workshops (which would later evolve into FiRE Academy), and opened the invite to whomever wanted to attend. The attendance for these workshops stayed strong for several months.
- We even created VALET laptop stickers and t-shirts to support a comprehensive internal marketing campaign.
-->

- 我们建立了一个内部 WordPress 网站来托管有关 Valet 和可靠性的博客，与有用的资源无关。
- 我们进行了内部技术讲座（包括 Google SRE 客座演讲者），以讨论一般可靠性概念以及如何使用 Valet 进行衡量。
- 我们举办了一系列代客培训研讨会（后来演变成火学院），并向任何想参加的人开放了邀请。这些研讨会的出席人数持续了几个月。
- 我们甚至创建了代客笔记本电脑贴纸和 T 恤来支持全面的内部营销活动。

<!-- English original
Soon everybody in the company knew VALET, and our new culture of SLOs began to take hold. SLO implementation even began to officially factor into THD’s annual performance reviews for development managers. While roughly 50 services were regularly capturing and reporting on their SLOs on a weekly basis, we were storing the metrics ad hoc in a spreadsheet. Although the idea of VALET had caught on like wildfire, we needed to automate data collection to foster widespread adoption.
-->

很快，公司中的每个人都知道了代客服务，我们的新 SLO 文化开始占据一席之地。SLO 的实施甚至开始正式考虑到 THD 对开发经理的年度绩效评估。虽然大约 50 项服务每周定期捕获和报告他们的 SLO，但我们将这些指标临时存储在电子表格中。尽管 Valet 的想法像野火一样流行起来，但我们需要自动化数据收集以促进广泛采用。

<!-- English original
<a id="ref-automating_valet_data_collection"></a>
-->

<a id="ref-automating_valet_data_collection"></a>

<!-- English original
<a id="sec-17"></a>
-->

<a id="sec-17"></a>

<!-- English original
### Automating VALET Data Collection
-->

### 自动采集 VALET 数据

<!-- English original
While our culture of<a id="ref-idm140087958327504"></a> SLOs now had a strong <a id="ref-idm140087958332448"></a>foothold, automating VALET data collection would accelerate SLO adoption.
-->

虽然我们 <a id="ref-idm140087958327504"></a> SLO 的文化现在具有强大的 <a id="ref-idm140087958332448"></a> 立足点，但自动化代客数据收集将加速 SLO 的采用。

<!-- English original
<a id="ref-tps_reports"></a>
-->

<a id="ref-tps_reports"></a>

<!-- English original
<a id="sec-18"></a>
-->

<a id="sec-18"></a>

<!-- English original
#### TPS Reports
-->

#### TPS 报告

<!-- English original
We built a framework to automatically capture VALET data for any service that was deployed to our new GCP environment. We called this framework <em>TPS Reports</em>, a play on the term we used for volume and performance testing (transactions per second), and, of course, to [poke fun](http://bit.ly/2J4bGkL)<sup><a id="ref-ch03fn3-marker"></a>[3](#ref-ch03fn3)</sup> at the idea that multiple managers might want to review this data. We built the TPS Reports framework on top of GCP’s BigQuery database platform. All of the logs generated by our web-serving frontend were fed into BigQuery for processing by TPS Reports. We eventually also included metrics from a variety of other monitoring systems such as Stackdriver’s probe for availability.
-->

我们构建了一个框架来自动捕获部署到新 GCP 环境的任何服务的代客数据。我们将此框架称为<em>TPS Reports</em>，这是我们用于交易量和性能测试的术语（每秒事务），当然，[poke fun](http://bit.ly/2J4bGkL)<sup><a id="ref-ch03fn3-marker"></a>[3](#ref-ch03fn3)</sup> 管理人员可能希望查看此数据。我们在 GCP 的 BigQuery 数据库平台之上构建了 TPS 报告框架。我们的 Web 服务前端生成的所有日志都被输入 BigQuery 以供 TPS 报告处理。我们最终还包含了来自各种其他监控系统的指标，例如 Stackdriver 的可用性探头。

<!-- English original
TPS Reports transformed this data into hourly VALET metrics that anyone could query. Newly created services were automatically registered into TPS Reports and therefore could be immediately queried. Since the data was all stored in BigQuery, we could efficiently report on VALET metrics across time frames. We used this data to build a variety of automated reports and alerts. The most interesting integration was a chatbot that let us directly report on the VALET of services in a commercial chat platform. For example, any service could display VALET for the last hour, VALET versus previous week, services out of SLO, and a variety of other interesting data right inside the chat channel.
-->

TPS 报告将这些数据转换为任何人都可以查询的每小时代客指标。新创建的服务自动注册到 TPS 报告中，因此可以立即查询。由于数据全部存储在 BigQuery 中，因此我们可以有效地跨时间范围报告代客指标。我们使用这些数据来构建各种自动报告和告警。最有趣的集成是一个聊天机器人，让我们可以直接在商业聊天平台上报告服务的代客服务。例如，任何服务都可以显示最后一个小时的代客泊车、代客服务与上周、SLO 之外的服务以及聊天频道内的各种其他有趣数据。

<!-- English original
<a id="ref-valet_service"></a>
-->

<a id="ref-valet_service"></a>

<!-- English original
<a id="sec-19"></a>
-->

<a id="sec-19"></a>

<!-- English original
#### VALET service
-->

#### VALET 服务

<!-- English original
Our next step was to create a VALET application to store and report on SLO data. Because SLOs are best leveraged as a trending tool, the service tracks SLOs at daily, weekly, and monthly granularity. Note that our SLOs are a trending tool that we can use for error budgets, but aren’t directly connected to our monitoring systems. Instead, we have a variety of disparate monitoring platforms, each with its own alerting. Those monitoring systems aggregate their SLOs on a daily basis and publish to the VALET service for trending. The downside of this setup is that alerting thresholds set in the monitoring systems aren’t integrated with SLOs; however, we have the flexibility to change out monitoring systems as needed.
-->

我们的下一步是创建一个代客应用程序来存储和报告 SLO 数据。由于 SLO 最适合作为趋势工具，因此该服务在每日、每周和每月的粒度跟踪 SLO。请注意，我们的 SLO 是我们可以用于错误预算的趋势工具，但未直接连接到我们的监控系统。相反，我们有各种不同的监控平台，每个平台都有自己的告警。这些监控系统每天汇总他们的 SLO 并发布到代客服务以进行趋势化。这种设置的缺点是监控系统中设置的告警阈值未与 SLO 集成。但是，我们可以灵活地根据需要更换监控系统。

<!-- English original
Anticipating the need to integrate VALET with other applications not running in GCP, we created a VALET integration layer that provides an API to collect aggregated VALET data for a service daily. TPS Reports was the first system to integrate with the VALET service, and we eventually integrated with a variety of on-premises application platforms (more than half of the services registered in VALET).
-->

预计需要将 Valet 与未在 GCP 中运行的其他应用程序集成，我们创建了一个 Valet 集成层，该层提供了一个 API 来为服务收集聚合的代客数据。TPS 报告是第一个与 Valet 服务集成的系统，我们最终与各种本地应用程序平台（在 Valet 中注册的服务的一半以上）进行了集成。

<!-- English original
<a id="ref-valet_dashboard"></a>
-->

<a id="ref-valet_dashboard"></a>

<!-- English original
<a id="sec-20"></a>
-->

<a id="sec-20"></a>

<!-- English original
#### VALET Dashboard
-->

#### VALET 仪表盘

<!-- English original
The VALET Dashboard (shown in [Figure 3-1](#ref-valet_dashboard-id00004)) is our UI to visualize and report<a id="ref-idm140087958301312"></a> on this data and is relatively straightforward. It allows users to:
-->

代客仪表盘（显示在[图 3-1](#ref-valet_dashboard-id00004)) 是我们的 UI 可视化和报告<a id="ref-idm140087958301312"></a>在这个数据上相对简单。它允许用户：

<!-- English original
- Register a new service. This typically means assigning the service to one or more URLs, which may already have VALET data collected.
- Set SLO objectives for any of the five VALET categories.
- Add new metrics types under each of the VALET categories. For example, one service may track latency at the 99th percentile, while another tracks latency at the 90th percentile (or both). Or, a backend processing system may track volume at a daily level (purchase orders created in a day), whereas a customer-serving frontend may track peak transactions per second.
-->

- 注册新服务。这通常意味着将服务分配给可能已经收集的代客数据的一个或多个 URL。
- 为五个代客类别中的任何一个设置 SLO 目标。
- 在每个代客类别下添加新的指标类型。例如，一项服务可能会跟踪第 99 个百分位的延迟，而另一项服务则跟踪第 90 个百分位的延迟（或两者）。或者，后端处理系统可以跟踪每日水平的交易量（一天内创建的订单），而客户服务的前端可以跟踪每秒的峰值交易。

<!-- English original
The VALET Dashboard lets users report on SLOs for many services at once, and to slice and dice the data in a variety of ways. For example, a team can view stats for all of their services that missed SLO in the past week. A team seeking to review service performance can view latency across all of their services and the services they depend upon. The VALET Dashboard stores the data in a simple Cloud SQL database, and developers use a popular commercial reporting tool to build reports.
-->

Valet 仪表盘允许用户一次性地报告许多服务的 SLO，并以多种方式对数据进行切片和切块。例如，团队可以查看过去一周错过 SLO 的所有服务的统计数据。寻求审查服务绩效的团队可以查看其所有服务及其所依赖的服务的延迟。Valet 仪表盘将数据存储在一个简单的 Cloud SQL 数据库中，开发人员使用流行的商业报告工具来构建报表。

<!-- English original
These reports became the foundation for a new best practice with developers: regular SLO reviews of their services (typically, either weekly or monthly). Based upon these reviews, developers can create action items to return a service to its SLO, or perhaps decide that an unrealistic SLO needs to be adjusted.
-->

这些报告成为开发人员新的最佳实践的基础：定期 SLO 对其服务的审查（通常是每周或每月）。基于这些评论，开发人员可以创建操作项目以将服务返回到其 SLO，或者可能决定需要调整不切实际的 SLO。

<!-- English original
<a id="ref-valet_dashboard-id00004"></a>
-->

<a id="ref-valet_dashboard-id00004"></a>

<!-- English original
![The VALET Dashboard](assets/tsrw_0301.png)
-->

![代客仪表盘](assets/tsrw_0301.png)

<!-- English original
<em>Figure 3-1. The VALET Dashboard</em>
-->

<em>图 3-1　代客仪表盘</em>

<!-- English original
<a id="ref-proliferation_of_slos"></a>
-->

<a id="ref-proliferation_of_slos"></a>

<!-- English original
<a id="sec-21"></a>
-->

<a id="sec-21"></a>

<!-- English original
### The Proliferation of SLOs
-->

### SLO 的普及

<!-- English original
Once SLOs were firmly cemented in the organization’s collective mind and effective automation and reporting were in place, new SLOs proliferated quickly.<a id="ref-idm140087958314112"></a><a id="ref-idm140087958312864"></a> After tracking SLOs for about 50 services at the beginning of the year, by the end of the year we were tracking SLOs for 800 services, with about 50 new services per month being registered with VALET.
-->

一旦 SLO 在组织的集体思维中牢固地巩固，有效的自动化和报告到位，新的 SLO 就会迅速激增。<a id="ref-idm140087958314112"></a><a id="ref-idm140087958312864"></a> 在年初跟踪约 50 项服务的 SLO 后，到年底，我们跟踪 SLO 以获得 800 项服务，每月约有 50 项新服务在代客泊车中注册。

<!-- English original
Because VALET allowed us to scale SLO adoption across THD, the time effort required to develop automation was well worth it. However, other companies shouldn’t be scared away from adopting an SLO-based approach if they can’t develop similarly complex automation. While automation provided THD extra benefits, there are benefits to just writing SLOs in the first place.
-->

由于 Valet 允许我们跨 THD 扩展 SLO 的采用，因此开发自动化所需的时间是非常值得的。但是，如果其他公司无法开发出类似复杂的自动化，则不应害怕采用基于 SLO 的方法。虽然自动化提供了额外的好处，但首先编写 SLO 也有好处。

<!-- English original
<a id="ref-applying_valet_to_batch_applications"></a>
-->

<a id="ref-applying_valet_to_batch_applications"></a>

<!-- English original
<a id="sec-22"></a>
-->

<a id="sec-22"></a>

<!-- English original
### Applying VALET to Batch Applications
-->

### 在批处理应用中使用 VALET

<!-- English original
As we developed robust reporting around SLOs, we discovered some additional uses for VALET.<a id="ref-idm140087958293680"></a><a id="ref-idm140087958294704"></a> With a little adjusting, batch applications can fit into this framework as follows:
-->

随着我们围绕 SLO 开发了强大的报告，我们发现了代客的一些额外用途。<a id="ref-idm140087958293680"></a><a id="ref-idm140087958294704"></a> 稍加调整，Batch 应用程序就可以将其安装到这个框架中，如下所示：

<!-- English original
**<dfn>Volume</dfn>**
-->

**<dfn>音量</dfn>**

<!-- English original
The volume of records processed
-->

处理的记录量

<!-- English original
**<dfn>Availability</dfn>**
-->

**<dfn>可用性</dfn>**

<!-- English original
How often (as a percentage) the job completed by a certain time
-->

某一时间完成的工作（按百分比）完成的频率

<!-- English original
**<dfn>Latency</dfn>**
-->

**<dfn>延迟</dfn>**

<!-- English original
The amount of time it takes for the job to run
-->

作业运行所需的时间

<!-- English original
**<dfn>Errors</dfn>**
-->

**<dfn>错误</dfn>**

<!-- English original
The records that failed to process
-->

未能处理的记录

<!-- English original
**<dfn>Tickets</dfn>**
-->

**<dfn>工单</dfn>**

<!-- English original
The number of times an operator has to manually fix data and reprocess a job
-->

操作员必须手动修复数据和重新处理作业的次数

<!-- English original
<a id="ref-using_valet_in_testing"></a>
-->

<a id="ref-using_valet_in_testing"></a>

<!-- English original
<a id="sec-23"></a>
-->

<a id="sec-23"></a>

<!-- English original
### Using VALET in Testing
-->

### 在测试中使用 VALET

<!-- English original
Since we were developing an SRE culture at the same time, we found that VALET supported our destructive testing (chaos engineering) automation in our staging environments.<a id="ref-idm140087958282128"></a><a id="ref-idm140087958280752"></a> With the TPS Reports framework in place, we could automatically run destructive tests and record the impact (or hopefully lack of impact) to the service’s VALET data.
-->

由于我们同时开发了 SRE 培养物，我们发现 Valet 在我们的分期环境中支持我们的破坏性测试（混沌工程）自动化。<a id="ref-idm140087958282128"></a><a id="ref-idm140087958280752"></a> 有了 TPS 报告框架，我们可以自动运行破坏性测试并记录对服务的代客数据的影响（或希望缺乏影响）。

<!-- English original
<a id="ref-future_aspirations"></a>
-->

<a id="ref-future_aspirations"></a>

<!-- English original
<a id="sec-24"></a>
-->

<a id="sec-24"></a>

<!-- English original
### Future Aspirations
-->

### 未来展望

<!-- English original
With 800 services (and growing) collecting VALET data, we have a lot of useful operational data at our disposal.<a id="ref-idm140087958276784"></a><a id="ref-idm140087958275200"></a> We have several aspirations for the future.
-->

有 800 项服务（并且不断增长）收集代客数据，我们可以使用大量有用的运营数据。<a id="ref-idm140087958276784"></a><a id="ref-idm140087958275200"></a> 我们对未来有几个愿望。

<!-- English original
Now that we are effectively collecting SLOs, we want to use this data to take action. Our next step is an error budget culture similar to Google, whereby a team stops pushing new features (other than improvements to reliability) when a service is out of SLO. To protect the velocity demands of our business, we’ll have to strive to find a good balance between the SLO reporting time frame (weekly or monthly) and the frequency of SLOs being breached. Like many companies adopting error budgets, we’re weighing the pros and cons of rolling windows versus fixed windows.
-->

现在我们正在有效地收集 SLO，我们希望使用这些数据来采取行动。我们的下一步是类似于 Google 的错误预算文化，即当服务超出 SLO 时，团队将停止推送新功能（除了提高可靠性）。为了保护我们业务的速度需求，我们必须努力在 SLO 报告时间框架（每周或每月）和 SLO 被违反频率之间找到一个良好的平衡点。像许多采用错误预算的公司一样，我们正在权衡滚动窗口与固定窗口的利弊。

<!-- English original
We want to further refine VALET to track detailed endpoints and the consumers of a service. Currently, even if a particular service has multiple endpoints, we track VALET only across the entire service. As a result, it’s difficult to distinguish between different operations (for example, a write to the catalog versus a read to the catalog; while we monitor and alert on these operations separately, we don’t track SLOs). Similarly, we’d also like to differentiate VALET results for different consumers of a service.
-->

我们希望进一步完善代客服务以跟踪详细的端点和服务的消费者。目前，即使特定服务有多个端点，我们也仅在整个服务中跟踪代客服务。因此，很难区分不同的操作（例如，对目录的写入与对目录的读取；虽然我们分别监控和告警这些操作，但我们不跟踪 SLO）。同样，我们还想为服务的不同消费者区分代客服务结果。

<!-- English original
Although we currently track latency SLOs at the web-serving layer, we’d also like to track a latency SLO for end users. This measurement would capture how factors like third-party tags, internet latency, and CDN caching affect how long it takes a page to start rendering and to complete rendering.
-->

尽管我们目前在 Web 服务层跟踪延迟 SLO，但我们也希望跟踪最终用户的延迟 SLO。此测量将捕获第三方标签、互联网延迟和 CDN 缓存等因素如何影响值班告警开始渲染和完成渲染所需的时间。

<!-- English original
We’d also like to extend VALET data to application deployments. Specifically, we’d like to use automation to verify that VALET is within tolerance before rolling out a change to the next server, zone, or region.
-->

我们还希望将代客数据扩展到应用程序部署。具体来说，我们希望使用自动化来验证 Valet 在对下一个服务器、区域或区域进行更改之前是否在容差范围内。

<!-- English original
We’ve started to collect information about service dependencies, and have prototyped a visual graph that shows where we’re not hitting VALET metrics along a call tree. This type of analysis will become even easier with emerging service mesh platforms.
-->

我们已经开始收集有关服务依赖关系的信息，并制作了一个可视化图表，以显示我们没有沿着调用树达到代客指标的位置。随着新兴的服务网格平台，这种类型的分析将变得更加容易。

<!-- English original
Finally, we strongly believe that the SLOs for a service should be set by the business owner of the service (often called a product manager) based on its criticality to the business. At the very least, we want the business owners to set the requirement for a service’s uptime and use that SLO as a shared objective between product management and development. Although technologists found VALET intuitive, the concept wasn’t so intuitive for product managers. We are striving to simplify the concepts of VALET using terminology relevant to them: we’ve both simplified the number of choices for uptime and provided example metrics. We also emphasize the significant investment required to move from one level to another. Here’s an example of simplified VALET metrics we might provide:
-->

最后，我们坚信服务的 SLO 应由服务的企业主（通常称为产品经理）根据其对业务的重要性来设置。至少，我们希望企业主设定对服务正常运行时间的要求，并将该 SLO 用作产品管理和开发之间的共同目标。尽管技术专家发现代客是直观的，但对于产品经理来说，这个概念并不那么直观。我们正在努力使用与之相关的术语来简化代客的概念：我们既简化了正常运行时间的选择数量，也提供了示例指标。我们还强调从一个层面转移到另一层所需的重大投资。这是我们可能提供的简化代客指标的示例：

<!-- English original
- 99.5%: Applications that are not used by store associates or an MVP of a new service
- 99.9%: Adequate for the majority of nonselling systems at THD
- 99.95%: Selling systems (or services that support selling systems)
- 99.99%: Shared infrastructure services
-->

- 99.5%：商店员工或新服务的 MVP 未使用的应用程序
- 99.9%：适用于 THD 的大多数非销售系统
- 99.95%：销售系统（或支持销售系统的服务）
- 99.99%：共享基础设施服务

<!-- English original
Casting metrics in business terms and sharing a visible goal (an SLO!) between product and development will reduce a lot of misaligned expectations about reliability often seen in large companies.<a id="ref-idm140087958260032"></a><a id="ref-idm140087958265184"></a>
-->

在业务方面铸造指标并在产品和开发之间共享一个可见的目标（SLO！）将减少对大公司经常出现的对可靠性的许多不一致的期望。<a id="ref-idm140087958260032"></a><a id="ref-idm140087958265184"></a>

<!-- English original
<a id="ref-summary"></a>
-->

<a id="ref-summary"></a>

<!-- English original
<a id="sec-25"></a>
-->

<a id="sec-25"></a>

<!-- English original
### Summary
-->

### 小结

<!-- English original
Introducing a new process, let alone a new culture, to a large company takes a good strategy, executive buy-in, strong evangelism, easy adoption patterns, and—most of all—patience. It might take years for a significant change like SLOs to become firmly established at a company. We’d like to emphasize that The Home Depot is a traditional enterprise; if we can introduce such a large change successfully, you can too. You also don’t have to approach this task all at once. While we implemented SLOs piece by piece, developing a comprehensive evangelism strategy and clear incentive structure facilitated a quick transformation: we went from 0 to 800 SLO-supported services in less than a year.
-->

向一家大公司引入一个新的流程，更不用说一种新的文化，需要一个好的战略、高管的支持、强烈的传福音、简单的收养模式，以及——最重要的是——耐心。像 SLO 这样的重大变革可能需要数年时间才能在公司牢固地建立起来。我们想强调的是，家得宝是一家传统企业；如果我们可以成功引入如此大的变化，你也可以。你也不必一次完成此任务。在我们逐步实施 SLO 的同时，制定全面的传福音战略和清晰的激励结构促进了快速转型：我们在不到一年的时间内从 0 到 800 台 SLO 支持的服务。

<!-- English original
<a id="ref-conclusion-id00005"></a>
-->

<a id="ref-conclusion-id00005"></a>

<!-- English original
<a id="sec-26"></a>
-->

<a id="sec-26"></a>

<!-- English original
## Conclusion
-->

## 结语

<!-- English original
SLOs and error budgets are powerful concepts that help address many different problem sets. These case studies from Evernote and The Home Depot present very real examples of how implementing an SLO culture can bring product development and operations closer together. Doing so can facilitate communication and better inform development decisions. It will ultimately result in better experiences for your customers—whether those customers are internal, external, humans, or other services.
-->

SLO 和错误预算是帮助解决许多不同问题集的强大概念。来自 Evernote 和 Home Depot 的这些案例研究提供了非常真实的例子，说明实施 SLO 文化如何将产品开发和运营更紧密地结合在一起。这样做可以促进沟通并更好地为发展决策提供信息。它最终将为你的客户带来更好的体验——无论这些客户是内部的、外部的、人的还是其他的服务。

<!-- English original
These two case studies highlight that SLO culture is an ongoing process and not a one-time fix or solution. While they share philosophical underpinnings, THD’s and Evernote’s measurement styles, SLIs, SLOs, and implementation details are markedly different. Both stories complement Google’s own take on SLOs by demonstrating that SLO implementation need not be Google-specific. Just as these companies tailored SLOs to their own unique environments, so can other companies and organizations.
-->

这两个案例研究强调 SLO 文化是一个持续的过程，而不是一次性的解决方案或解决方案。虽然它们具有哲学基础，但 THD 和 Evernote 的测量样式、SLI、SLO 和实现细节明显不同。这两个故事都通过证明 SLO 实现不必是特定于 Google 的 SLO 来补充 Google 自己对 SLO 的看法。正如这些公司根据自己独特的环境定制 SLO 一样，其他公司和组织也可以。

<!-- English original
## Notes
-->

## 注释

<!-- English original
<a id="ref-ch03fn1"></a><sup>[1](#ref-ch03fn1-marker)</sup> But that’s a story for another book—see more details at [<em>http://bit.ly/2spqgcl</em>](http://bit.ly/2spqgcl).
-->

<a id="ref-ch03fn1"></a><sup>[1](#ref-ch03fn1-marker)</sup> 但这是另一本书的故事——请参阅 [<em>http://bit.ly/2spqgcl</em>](http://bit.ly/2spqgcl) 的更多详细信息。

<!-- English original
<a id="ref-ch03fn2"></a><sup>[2](#ref-ch03fn2-marker)</sup> Training options range from a one-hour primer to half-day workshops to intense four-week immersion with a mature SRE team, complete with a graduation ceremony and a FiRE badge.
-->

<a id="ref-ch03fn2"></a><sup>[2](#ref-ch03fn2-marker)</sup> 培训选择范围从一小时的底漆到半天的研讨会，再到与成熟的 SRE 团队进行的四周沉浸式，以及毕业典礼和消防徽章。

<!-- English original
<a id="ref-ch03fn3"></a><sup>[3](#ref-ch03fn3-marker)</sup> As made famous in the 1999 film [<em>Office Space</em>](http://www.imdb.com/title/tt0151804/).
-->

<a id="ref-ch03fn3"></a><sup>[3](#ref-ch03fn3-marker)</sup> 正如在 1999 年的电影 [<em>办公空间</em>](http://www.imdb.com/title/tt0151804/)中出名的。
