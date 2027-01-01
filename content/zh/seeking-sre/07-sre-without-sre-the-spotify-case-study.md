{
  "title": "第 7 章　没有专职 SRE 的 SRE 实践：Spotify 案例",
  "heading": "第 7 章　没有专职 SRE 的 SRE 实践：Spotify 案例",
  "weight": 13,
  "translationKey": "seeking-sre/07-sre-without-sre-the-spotify-case-study",
  "source": "https://learning.oreilly.com/library/view/seeking-sre/9781491978856/ch07.html",
  "previous": "06-how-to-apply-sre-principles-without-dedicated-sre-teams",
  "following": "08-introducing-sre-in-large-enterprises"
}

> **机器翻译**：本页为机器翻译初稿，部分内容已校订。

<!-- English original
# Chapter 7. SRE Without SRE: The Spotify Case Study
-->

<!-- English original
<a id="ref-sre_without_sre_the_spotify_case_study"></a>
-->

<a id="ref-sre_without_sre_the_spotify_case_study"></a>

<!-- English original
<em>Daniel Prata Almeida, Saunak Jai Chakrabarti, Jeff Eklund, David Poblador i Garcia, Niklas Gustavsson, Mattias Jansson, Drew Michel, Lynn Root, Johannes Russek, Spotify</em>
-->

<em>Daniel Prata Almeida、Saunak Jai Chakrabarti、Jeff Eklund、David Poblador i Garcia、Niklas Gustavsson、Mattias Jansson、Drew Michel、Lynn Root、Johannes Russek、Spotify</em>

<!-- English original
<a id="ref-ch07.html0"></a><a id="ref-ch07.html1"></a><a id="ref-ch07.html2"></a><a id="ref-ch07.html3"></a><a id="ref-ch07.html4"></a><a id="ref-ch07.html5"></a><a id="ref-ch07.html6"></a><a id="ref-ch07.html7"></a><a id="ref-ch07.html8"></a><a id="ref-ch07.html9"></a>Many people are surprised that Spotify does not actually have an SRE organization. We don’t have a central SRE team or even SRE-only teams, yet our ability to scale over time has been dependent on our ability to apply SRE principles in everything we do. Given this unusual setup, other companies have approached us to learn how our model (“Ops-in-Squads”) works. Some have adopted a similar model. Let us tell you a bit about how we came to this model and how it works for us so that you can see if a similar idea would work for you.
-->

<a id="ref-ch07.html0"></a><a id="ref-ch07.html1"></a><a id="ref-ch07.html2"></a><a id="ref-ch07.html3"></a><a id="ref-ch07.html4"></a><a id="ref-ch07.html5"></a><a id="ref-ch07.html6"></a><a id="ref-ch07.html7"></a><a id="ref-ch07.html8"></a><a id="ref-ch07.html9"></a>许多人对 Spotify 实际上没有 SRE 组织感到惊讶。我们没有中央 SRE 团队，甚至没有 SRE 团队，但我们随着时间的推移扩展的能力取决于我们在我们所做的每一件事中应用 SRE 原则的能力。鉴于这种不寻常的设置，其他公司已经与我们联系，以了解我们的模型（“Ops-in-Squads”）的工作原理。有些人采用了类似的模式。让我们告诉您一些关于我们如何使用此模型以及它如何为我们工作的信息，以便您查看类似的想法是否适合您。

<!-- English original
<a id="ref-idm45637754880904"></a>First, we need to share a little context about our engineering culture: at Spotify, we organize into small, autonomous teams. The idea is that every team owns a certain feature or user experience from front to back. In practice, this means a single engineering team consists of a cross-functional set of developers—from designer to backend developer to data scientist—working together on the various Spotify clients, backend services, and data pipelines.
-->

<a id="ref-idm45637754880904"></a>首先，我们需要分享一些关于我们的工程文化的背景：在 Spotify，我们组织成小型、自主的团队。这个想法是每个团队从前到后都拥有某种功能或用户体验。在实践中，这意味着单个工程团队由一组跨职能的开发人员组成——从设计师到后端开发人员再到数据科学家——在各种 Spotify 客户端、后端服务和数据管道上共同工作。

<!-- English original
To support our feature teams, we created groups centered around infrastructure. These infrastructure teams in turn also became small, cross-functional, and autonomous to provide self-service infrastructure products. Some examples of these are continuous integration, deployment, monitoring, software frameworks, and guidelines. The vast majority of the SREs at Spotify work in these teams, using their skills and experience to make the production environment reliable, scalable, and easy to work with for our feature teams.
-->

为了支持我们的功能团队，我们创建了以基础设施为中心的群组。反过来，这些基础设施团队也变得小型、跨职能和自主，以提供自助服务基础设施产品。其中一些示例是持续集成、部署、监控、软件框架和指南。Spotify 中的绝大多数 SRE 都在这些团队中工作，利用他们的技能和经验使生产环境可靠、可扩展且易于为我们的功能团队使用。

<!-- English original
However, some concerns of SRE are cross-cutting and can be addressed only from a central perspective. This includes outages caused by large cascading failures, teaching best practices for deployments, incident management, or postmortems. Our SREs organize themselves in working groups across the company, but these working groups are not exclusively engineers with the SRE title. Only half of the engineers on our central escalation on-call rotation (internally referred to as Incident Manager On Call, or IMOC), for instance, are SREs; the rest are engineers with various roles.
-->

然而，SRE 的一些担忧是跨领域的，只能从中心的角度来解决。这包括由大型级联故障引起的中断、部署的最佳实践、事件管理或事后复盘的教学。我们的 SRE 在整个公司的工作组中组织自己，但这些工作组不仅仅是拥有 SRE 头衔的工程师。例如，在我们的中央升级值班轮换（内部称为事件经理值班或 IMOC）中，只有一半的工程师是 SRE；其余的是具有各种角色的工程师。

<!-- English original
Why have we organized ourselves in such a way? What are the benefits of doing so, and what are the trade-offs? In the following sections, we discuss how Spotify built its SRE organization from a tiny startup with servers in a Stockholm apartment to the large global company that it is today. We highlight how Spotify has made operations the default among all engineers by providing a frictionless development environment and a culture of trust and knowledge sharing.
-->

为什么我们以这种方式组织自己？这样做有什么好处，权衡是什么？在以下部分中，我们将讨论 Spotify 如何从一家在斯德哥尔摩公寓中拥有服务器的小型初创公司到今天的大型全球公司建立其 SRE 组织。我们通过提供无摩擦的开发环境和信任和知识共享的文化，强调 Spotify 如何将运营置于所有工程师的默认状态。

<!-- English original
<a id="ref-tabula_rasa_2006en_dash2007"></a>
-->

<a id="ref-tabula_rasa_2006en_dash2007"></a>

<!-- English original
## Tabula Rasa: 2006–2007
-->

## 从一张白纸开始：2006–2007 年

<!-- English original
> <a id="ref-idm45637754853880"></a>
>
> - <a id="ref-idm45637754858168"></a>One ops engineer
> - Seven developers, approximately nine backend systems at the time of the invite-only beta release
-->

> <a id="ref-idm45637754853880"></a>
>
> - <a id="ref-idm45637754858168"></a>一名操作工程师
> - 在仅限受邀的测试版发布时，七个开发人员，大约九个后端系统

<!-- English original
<a id="ref-prelude-id00001"></a>
-->

<a id="ref-prelude-id00001"></a>

<!-- English original
### Prelude
-->

### 序幕

<!-- English original
<a id="ref-idm45637754861208"></a>We’ll talk a bit about how we began to incorporate an operations focus in our early history, including:
-->

<a id="ref-idm45637754861208"></a>我们将谈谈我们如何开始将运营重点纳入我们的早期历史，包括：

<!-- English original
**<dfn>Ops by default</dfn>**
-->

**<dfn>默认操作</dfn>**

<!-- English original
Unintentionally bringing in an operations focus from the beginning has influenced our engineering culture, proving to be beneficial in the future.
-->

无意中引入运营重点从一开始就影响了我们的工程文化，被证明在未来是有益的。

<!-- English original
**<dfn>Learning to iterate over failure</dfn>**
-->

**<dfn>学习迭代失败</dfn>**

<!-- English original
Although we might have had the foresight with operations, we were not impervious to the common traps that startups fall into.
-->

尽管我们可能在运营方面有远见，但我们并非不受初创公司落入的常见陷阱的影响。

<!-- English original
One of the curious aspects about the Spotify story of operations and SRE is how the initial staffing of the six-person company included an operations engineer.
-->

Spotify 运营和 SRE 故事的奇怪方面之一是这家六人公司的初始人员配备如何包括一名运营工程师。

<!-- English original
Many startups add an operations-minded person only after the first customers begin using the service. The unfortunate ops engineer might then discover a backend hobbled by undocumented scripts; services running inside of screen sessions; lack of backups; single points of failure; and layers of unfinished, good intentions. From this point on, the ops engineer might constantly be playing catch-up, trying to fight fires while keeping abreast of new developments.
-->

许多初创公司只有在第一个客户开始使用该服务后才会添加具有运营意识的人。不幸的操作工程师可能会发现一个由未记录的脚本蹒跚而行的后端；在屏幕会话中运行的服务；缺少备份；单点故障；和层层未完成，善意。从那时起，OPS 工程师可能会不断追赶，试图在与新发展保持同步的情况下扑灭火灾。

<!-- English original
Including an ops engineer from the beginning, ensured that operational soundness, by extension, was included in discussions as an equal partner, not left until the last minute. From the get-go, dev and ops worked side-by-side toward our common vision of streaming music to the entire world. This initial way of working led to a culture of collaboration and trust, which continues to thrive today.
-->

从一开始就包括一名运营工程师，确保作为平等合作伙伴的运营稳健性被包括在讨论中，直到最后一分钟才离开。从一开始，Dev 和 Ops 并肩工作，朝着我们将音乐流式传输到全世界的共同愿景而努力。这种最初的工作方式导致了一种协作和信任的文化，这种文化在今天继续蓬勃发展。

<!-- English original
Our backend, as originally envisioned, consists of many small services—a pattern now called <em>microservices</em>—which together provide the content for the Spotify clients. The microservices themselves are programs that do one thing and do it well.
-->

正如最初设想的那样，我们的后端由许多小型服务组成——这种模式现在称为 <em>microservices</em>——它们共同为 Spotify 客户端提供了内容。微服务本身就是做一件事并且做得很好的程序。

<!-- English original
During these first two years, work was distributed between dev and ops as follows: developers took care of the business logic in the form of client features or backend services, whereas ops owned everything else, including detecting problems in production as well as taking care of office technology.
-->

在最初的两年中，开发人员和 Ops 之间的工作分布如下：开发人员以客户端功能或后端服务的形式处理业务逻辑，而 Ops 拥有其他所有内容，包括检测生产中的问题以及处理办公技术。

<!-- English original
This was a startup, and as you might imagine, almost everything was done manually, like deployment of backend services and desktop client rollouts. As Spotify grew in the beginning, tools were added to lessen the load, but these tools only helped with manual tasks; humans still needed to make all the critical decisions.
-->

这是一家初创公司，正如您可能想象的那样，几乎所有事情都是手动完成的，例如部署后端服务和桌面客户端部署。随着 Spotify 一开始的发展，添加了工具来减轻负载，但这些工具只有助于手动任务；人类仍然需要做出所有关键的决定。

<!-- English original
<a id="ref-key_learnings-id00002"></a>
-->

<a id="ref-key_learnings-id00002"></a>

<!-- English original
### Key Learnings
-->

### 关键学习

<!-- English original
Some of our key learnings from this early period were:
-->

我们早期的一些关键学习是：

<!-- English original
- Including an ops engineer from the get-go influenced the engineering culture and proved highly beneficial as we grew.
- You should introduce an operational mindset into the engineering culture as early as possible.
- Aside from business logic architecture, ensure that an infrastructural architecture is in place, as early as possible.
-->

- 包括一名从一开始就影响的运营工程师影响了工程文化，并在我们成长的过程中被证明是非常有益的。
- 您应该尽早将操作思维引入工程文化。
- 除了业务逻辑架构，确保尽早建立基础架构架构。

<!-- English original
<a id="ref-beta_and_release_2008en_dash2009"></a>
-->

<a id="ref-beta_and_release_2008en_dash2009"></a>

<!-- English original
## Beta and Release: 2008–2009
-->

## 测试版和发布时间：2008-2009

<!-- English original
> <a id="ref-idm45637754843320"></a>
>
> - Three ops engineers
> - ~10 backend engineers
> - 1 data center
> - 10–20 backend services
> - 4 clients: Windows, Mac, iPhone, libspotify
-->

> <a id="ref-idm45637754843320"></a>
>
> - 三名运营工程师
> - ~10 后端工程师
> - 1 数据中心
> - 10–20 后端服务
> - 4 客户端：Windows、Mac、iPhone、Libspotify

<!-- English original
<a id="ref-prelude-id00003"></a>
-->

<a id="ref-prelude-id00003"></a>

<!-- English original
### Prelude
-->

### 序幕

<!-- English original
<a id="ref-ch07.html10"></a>In this section, we’ll talk about how our “Ops by default” philosophy shifted and how that links up with our core engineering values:
-->

<a id="ref-ch07.html10"></a>在本节中，我们将讨论我们的“默认操作”理念如何转变以及这如何与我们的核心工程价值相联系：

<!-- English original
**<dfn>Ops by default</dfn>**
-->

**<dfn>默认操作</dfn>**

<!-- English original
Bringing in operations into regular discussions of scalability and reliability with developers from the start was pivotal to creating the foundation of our engineering approach. Operations was a cornerstone in every engineer’s work, whether it was in developing and maintaining services, or in the intrinsic urge to help improve our infrastructure.
-->

从一开始就与开发人员定期讨论可扩展性和可靠性是我们工程方法的基础的关键。运营是每个工程师工作的基石，无论是在开发和维护服务方面，还是在帮助改善我们的基础设施方面的内在冲动。

<!-- English original
**<dfn>Core engineering values</dfn>**
-->

**<dfn>核心工程价值</dfn>**

<!-- English original
Innately trusting engineers set the foundation for one of the most prevalent principles we continue to have in the tech organization: autonomy.
-->

天生信任的工程师为我们在技术组织中继续拥有的最普遍的原则之一奠定了基础：自主权。

<!-- English original
Spotify went into “invite-only beta” in May 2007, and a premium (and “freemium”) option was released in 2008. During this period, Spotify experienced its first real dose of the dreaded problems that come with rapid user growth. At scale, pain points that are rare and mostly theoretical become visible. They applied not only to the backend services, but all the way down the stack. Here are a few examples:
-->

Spotify 于 2007 年 5 月进入“仅限受邀者的测试版”，并于 2008 年发布了高级（和“免费增值”）选项。在此期间，Spotify 经历了其首次真正剂量的用户快速增长所带来的可怕问题。在规模上，稀有且主要是理论上的痛点变得可见。它们不仅适用于后端服务，而且一直适用于堆栈。以下是几个例子：

<!-- English original
- The backend services had capacity-related outages during peak times.
- There were disk I/O performance issues when the battery of a RAID controller failed.
- A ZFS bug caused the servers responsible for critical data to become unresponsive under high utilization.
- Racking and stacking servers was painfully slow.
-->

- 后端服务在高峰时间出现与容量相关的中断。
- 当 RAID 控制器的电池发生故障时，存在磁盘 I/O 性能问题。
- ZFS 错误导致负责关键数据的服务器在高利用率下变得无响应。
- 机架和堆叠服务器非常缓慢。

<!-- English original
Adding to the problem, the number and complexity of the backend services rose as Spotify developed new features. With time and a lot of effort, each of these technical issues was solved, and the backend continued to scale with the number of users.
-->

除此之外，随着 Spotify 开发了新功能，后端服务的数量和复杂性增加。经过时间和大量的努力，这些技术问题中的每一个都得到了解决，后端随着用户数量的不断扩大。

<!-- English original
However, the way in which ops engineers initially worked did not scale as well as Spotify did. There were three ops engineers at the time who owned all of the following:
-->

然而，OPS 工程师最初的工作方式没有 Spotify 那么扩展。当时有三名运营工程师拥有以下所有这些：

<!-- English original
- Keeping an eye on all the services that were handed over to ops from dev
- Maintaining the underlying Linux server configuration
- Responding to service disruptions
- Ensuring incident remediations were prioritized
- Keeping up with system security
- Maintaining networking equipment and configuration
- Releasing new Spotify desktop clients and monitoring for deployment failures
- Data center management including procurement, vendor relationships, and provisioning
- Maintaining and expanding storage
- Maintaining our data infrastructure and pipelines
- Owning office IT (network, firewall, staff computers and peripherals, Google apps, LDAP, Samba, Kerberos, AFS, wiki, printers, etc.)
- Serving as a support center to all of our colleagues; for example, helping with laptop setup, explaining networking configurations and how TCP/IP works, or helping our peers work with system monitoring graphs
-->

- 密切关注 Dev 交给 Ops 的所有服务
- 维护底层 Linux 服务器配置
- 响应服务中断
- 确保事件补救的优先次序
- 跟上系统安全性
- 维护网络设备和配置
- 发布新的 Spotify 桌面客户端并监控部署失败
- 数据中心管理，包括采购、供应商关系和配置
- 维护和扩展存储
- 维护我们的数据基础设施和管道
- 拥有 Office IT（网络、防火墙、员工计算机和外围设备、Google Apps、LDAP、Samba、Kerberos、AFS、Wiki、打印机等）
- 作为我们所有同事的支持中心；例如，帮助设置笔记本电脑，解释网络配置以及 TCP/IP 的工作方式，或帮助我们的同行使用系统监控图

<!-- English original
There was quite a lot to do, but, at least initially, operations still had a little time left over for deep discussions like the future of IPv6, or bickering over the principles and pragma of the different free software licenses. However, as the different scalability issues hit us in increasingly large waves, it became clear that operations would fail spectacularly at keeping Spotify running if something wasn’t done.
-->

有很多事情要做，但至少在最初，运营还有一点时间进行深入的讨论，比如 IPv6 的未来，或者对不同自由软件许可证的原则和实用性的争论。然而，随着不同的可扩展性问题在越来越大的波浪中袭击了我们，很明显，如果没有完成某些事情，运营将无法保持 Spotify 的运行。

<!-- English original
<a id="ref-bringing_scalability_and_reliability_to_t"></a>
-->

<a id="ref-bringing_scalability_and_reliability_to_t"></a>

<!-- English original
### Bringing Scalability and Reliability to the Forefront
-->

### 将可扩展性和可靠性带到最前沿

<!-- English original
<a id="ref-idm45637754805992"></a><a id="ref-idm45637754804104"></a>Until this point, there were many people at Spotify who wanted to <em>help</em> with scalability and reliability-type problems, but only the ops staff was ultimately accountable for the work. But the ops team had too many responsibilities to juggle and needed to distribute those to the rest of the organization.
-->

<a id="ref-idm45637754805992"></a><a id="ref-idm45637754804104"></a>到目前为止，Spotify 有很多人想要 <em>帮助</em> 解决可扩展性和可靠性类型的问题，但只有 OPS 员工最终对这项工作负责。但 OPS 团队有太多的责任来处理，需要将这些责任分配给组织的其他成员。

<!-- English original
A weekly meeting was introduced during which all relevant backend developers and at least one ops engineer discussed services that were dealing with scalability issues. Every week, one or more services were discussed, and developer stories to scale up a system would usually trump feature work. Through this meeting, the ops engineers got some indication of which types of servers (high in disk space, CPU, or memory) was needed for the next procurement purchasing cycle.
-->

引入了每周一次的会议，所有相关的后端开发人员和至少一名 OPS 工程师讨论了处理可扩展性问题的服务。每周，都会讨论一项或多项服务，开发系统扩展的开发人员故事通常会胜过特色工作。通过这次会议，OPS 工程师了解了下一个采购采购周期需要哪些类型的服务器（磁盘空间、CPU 或内存）。

<!-- English original
The flavor of this meeting changed over time as dev and ops worked together. A single service’s scalability and reliability issues involved more and more dependencies on other services, so looking at each service in isolation was not enough; the focus of the meetings began to shift to the backend ecosystem as a whole.
-->

随着开发和运营合作，这次会议的风格随着时间的推移而发生了变化。单个服务的可扩展性和可靠性问题越来越多地依赖于其他服务，因此单独查看每个服务是不够的；会议的重点开始转移到整个后端生态系统。

<!-- English original
Although we didn’t know this at the time, a transformation was taking place in our organization. Gradually, the sense of responsibility for ensuring system health was moving from being an ops-only job to something shared by all engineers working in the backend, regardless of role.
-->

虽然我们当时并不知道这一点，但我们的组织正在发生转变。渐渐地，确保系统健康的责任感正在从仅限运营的工作转变为所有在后端工作的工程师共享的工作，无论其作用如何。

<!-- English original
At this point in the company’s history, some of the original backend developers had root access. <a id="ref-idm45637754791096"></a>Seeing how useful this was, we gave root access to all developers who needed it. This level of access was unheard of in most traditional companies. Since the advent of DevOps, this is now common practice, but it wasn’t at the time. Yet it never occurred to us to do it differently; we innately trusted our engineers. The company was young, and we were united in the belief that we would take over the world of music.
-->

在公司历史的这一点上，一些原始的后端开发人员拥有 root 访问权限。<a id="ref-idm45637754791096"></a>看到这有多大用处，我们为所有需要它的开发人员提供了 root 访问权限。在大多数传统公司中，这种访问水平是闻所未闻的。自从 DevOps 出现以来，这现在是常见的做法，但当时不是。然而，我们从来没有想过要做不同的事情。我们天生信任我们的工程师。公司很年轻，我们相信我们会接管音乐世界。

<!-- English original
By the time Spotify went out of beta, a new service would go from idea to production in the following way:
-->

当 Spotify 退出测试版时，一项新服务将通过以下方式从想法到生产：

<!-- English original
1. A developer would write and locally test the service.
2. The developer would then ask ops for one or more production servers.
3. After the servers were provisioned, the developer would log in to the host and configure the service and its dependencies.
-->

1. 开发人员将编写并本地测试服务。
2. 然后，开发人员会向 OPS 要求一台或多台生产服务器。
3. 配置服务器后，开发人员将登录到主机并配置服务及其依赖项。

<!-- English original
An unintended benefit of this new flow was that developers could now understand how their services behaved in the wild better than before. The entire problem of, “Well, it worked on my computer” was bypassed. Developers could now see how their code behaved in production, view logs as they were produced, trace running processes, and even modify the operating system if necessary.
-->

这种新流程的一个意外好处是开发人员现在可以比以前更好地了解他们的服务在野外的表现。“嗯，它在我的电脑上工作”的整个问题被绕过了。开发人员现在可以看到他们的代码在生产中的表现，在生成时查看日志，跟踪运行流程，甚至在必要时修改操作系统。

<!-- English original
Looking back, we were unintentionally disassociating the specialized role of the SRE from the individuals in ops into a set of skills and responsibilities that could be transferred onto anyone who was capable and motivated. Over the years to come, we reused this strategy multiple times with increasing scope and depth.
-->

回想起来，我们无意中将 SRE 的专业角色与 OPS 中的个人分开为一组技能和责任，这些技能和责任可以转移到任何有能力和有动力的人身上。在未来的几年里，我们以越来越多的范围和深度重复使用了这种策略。

<!-- English original
And this worked—for a time.
-->

这奏效了——一段时间了。

<!-- English original
<a id="ref-key_learnings-id00004"></a>
-->

<a id="ref-key_learnings-id00004"></a>

<!-- English original
### Key Learnings
-->

### 关键学习

<!-- English original
Our key learnings from this period of high growth were:
-->

我们从这个高速增长时期获得的主要经验是：

<!-- English original
- Make operations part of the solution life cycle. Scalability, reliability, maintainability, and other operational qualities should be discussed and addressed as early as possible.
- Granting privileged access (e.g., root) to everyone who needed it removed friction, unblocking and speeding up our iteration cycles. Reliability is about achieving trust: start by trusting your own.<a id="ref-idm45637754800344"></a>
-->

- 使操作成为解决方案生命周期的一部分。应尽早讨论和解决可扩展性、可靠性、可维护性和其他操作质量。
- 向所有需要它的人授予特权访问权限（例如，root）消除了摩擦、解锁和加快了我们的迭代周期。可靠性是关于实现信任：从信任自己开始。<a id="ref-idm45637754800344"></a>

<!-- English original
<a id="ref-curse_of_success_2010"></a>
-->

<a id="ref-curse_of_success_2010"></a>

<!-- English original
## The Curse of Success: 2010
-->

## 成功的诅咒：2010

<!-- English original
> <a id="ref-idm45637754781112"></a>
>
> - <a id="ref-ch07.html11"></a>Five ops engineers
> - &lt;25 backend engineers
> - 2 data centers
> - A few hundred machines
> - ~20 backend services
> - 7 clients (Windows, Mac, iPhone, Android, BlackBerry, S60, libspotify)
-->

> <a id="ref-idm45637754781112"></a>
>
> - <a id="ref-ch07.html11"></a>五名操作工程师
> - &lt;25 后端工程师
> - 2 个数据中心
> - 几百台机器
> - ~20 后端服务
> - 7 个客户端（Windows、Mac、iPhone、Android、BlackBerry、S60、LibSpotify）

<!-- English original
<a id="ref-prelude-id00005"></a>
-->

<a id="ref-prelude-id00005"></a>

<!-- English original
### Prelude
-->

### 序幕

<!-- English original
In this section, we’ll talk a bit about how we had to shift our operations’ mentality as we grew:
-->

在本节中，我们将谈谈随着成长的方式，我们将如何改变运营的心态：

<!-- English original
**<dfn>Ops by default</dfn>**
-->

**<dfn>默认操作</dfn>**

<!-- English original
Introducing the roles of dev and ops owner helped us perpetuate our natural inclination to be mindful of operations in the context of feature development.
-->

引入开发和操作所有者的角色帮助我们延续了我们在功能开发的背景下注意操作的自然倾向。

<!-- English original
**<dfn>Iterating over failure</dfn>**
-->

**<dfn>迭代失败</dfn>**

<!-- English original
We could not scale ourselves as an operations team fast enough, and therefore had to divest some of our responsibilities.
-->

作为一个运营团队，我们无法以足够快的速度扩展自己，因此不得不放弃我们的一些责任。

<!-- English original
Spotify continued to grow in popularity during 2010. This was reflected externally in an increasing number of registered users and concurrent active users, and internally in the number of features and corresponding backend services as well as more Spotify staff.
-->

2010 年，Spotify 的人气不断增长。这反映在越来越多的注册用户和并发活跃用户中，以及内部功能和相应的后端服务的数量以及更多的 Spotify 员工。

<!-- English original
<a id="ref-idm45637754768344"></a>This twin growth conundrum—a sharp upturn in both users and staff—hit the operations team very hard. Despite growing from three to five people, ops was facing a perfect storm. The increase in users led to more pressure on the backend, magnifying the risk of edge-case failures, and ultimately leading to more incidents and cross-service failures. At this time, the increase in Spotify staff was evenly split between technical and nontechnical, resulting in a higher demand for quality support with shorter lead times.
-->

<a id="ref-idm45637754768344"></a>这种双重增长难题——用户和员工的急剧好转——对运营团队造成了沉重打击。尽管从三人增长到五人，但 OPS 面临着一场完美的风暴。用户的增加导致后端的压力更大，放大了边缘案例故障的风险，并最终导致了更多的事件和跨服务故障。此时，Spotify 员工的增加在技术和非技术之间平均分配，导致对质量支持的需求更高，交货时间更短。

<!-- English original
In addition to these factors, with more skilled developers, features were being churned out much more quickly. In 2009 and 2010, Spotify released five more clients: our users could now access Spotify on an iPhone, Android, BlackBerry, S60 Nokia phones, and libspotify (a library enabling third-party developers to access the Spotify backend through their own applications). The backend saw more feature work as well, but the primary focus of 2010 was scalability and stability. Every system needed some sort of revamp, be it modification to enable easy horizontal scaling, a caching layer, or even complete rewrites.
-->

除了这些因素之外，有了更熟练的开发人员，功能的开发速度也更快。在 2009 年和 2010 年，Spotify 又发布了五个客户：我们的用户现在可以通过 iPhone、Android、Blackberry、Nokia 手机和 LibSpotify（一个库，第三方开发人员通过自己的应用程序访问 Spotify 后端）访问 Spotify。后端也看到了更多的功能，但 2010 年的主要重点是可扩展性和稳定性。每个系统都需要某种形式的改造，无论是修改以实现轻松的水平缩放、缓存层，甚至是完全重写。

<!-- English original
Each frontend and backend change to the Spotify ecosystem introduced new bugs, revealed new bottlenecks, and changed how the system as a whole behaved. Adding a new feature in the client caused unmodified and historically stable services to experience sudden pressure due to changing user behavior patterns. This in turn often led yet other systems to topple in a domino-like fashion. Complex systems are unpredictable and difficult to manage, and, in our case, only a handful of people knew how the entire ecosystem fit together.
-->

Spotify 生态系统的每个前端和后端变化都引入了新的错误，揭示了新的瓶颈，并改变了整个系统的行为方式。在客户端中添加一个新功能导致由于用户行为模式的变化而导致未经修改且历史稳定的服务遭受突然的压力。这反过来又经常导致其他系统以类似多米诺骨牌的方式倒塌。复杂的系统是不可预测且难以管理的，在我们的例子中，只有少数人知道整个生态系统是如何结合在一起的。

<!-- English original
Responding to unforeseen incidents became more and more of a full-time job. When Spotify experienced periods of backend instability, developers would often show up at the desk of an ops person, needing critical support. This prevented ops from creating tools to simplify and automate work. In addition, our model of enabling the backend developers with maintenance wasn’t working as well as it should have. Although developers continued to maintain their systems, pressure was steadily building to deliver features, and the informal and best-effort agreement of upkeeping their services suffered, often resulting in out-of-date components, bitrot, and security issues.
-->

应对不可预见的事件变得越来越成为全职工作。当 Spotify 经历了后端不稳定的时期时，开发人员通常会出现在运营人员的办公桌前，需要关键支持。这阻止了 OPS 创建工具以简化和自动化工作。此外，我们为后端开发人员提供维护的模型没有像应有的那样工作。尽管开发人员继续维护他们的系统，但仍在稳步建立提供功能的压力，并且维护他们的服务的非正式和最努力的协议遭受了损失，经常导致过时的组件、Bitrot 和安全问题。

<!-- English original
In the meantime, our developer colleagues were dealing with their own organizational problems. What was originally a small team of developers with a shared understanding on how to collaborate to deliver code grew to become multiple development teams. In this new setting, developers found that collaboration between teams was difficult without agreeing on things like sprint commitments. As a result, teams felt a greater sense of urgency to deliver what they committed to. An unfortunate side effect of this was that many developers became frustrated by not being able to fulfill their informal agreement with us to maintain their services.
-->

与此同时，我们的开发人员同事正在处理他们自己的组织问题。最初是一个小团队，对如何协作交付代码有着共同的理解，成长为多个开发团队。在这个新环境中，开发人员发现团队之间的协作是困难的，而没有就冲刺承诺之类的事情达成一致。结果，团队对交付他们承诺的东西有更大的紧迫感。一个不幸的副作用是，许多开发人员因无法与我们达成非正式协议以维持他们的服务而感到沮丧。

<!-- English original
At this point, operations became increasingly aware of how the success of the product translated into countless nights by the laptop, manually catching up with failing systems struggling with the load. All of this led to experimenting and, ultimately, adapting to a new reality.
-->

在这一点上，操作越来越意识到笔记本电脑的成功如何转化为无数个夜晚，手动赶上了在负载中挣扎的失败系统。所有这些都导致了实验，并最终适应了新的现实。

<!-- English original
<a id="ref-new_ownership_model"></a>
-->

<a id="ref-new_ownership_model"></a>

<!-- English original
### A New Ownership Model
-->

### 新的所有权模式

<!-- English original
<a id="ref-idm45637754756456"></a>We needed to clarify responsibilities across our operations and developer roles.
-->

<a id="ref-idm45637754756456"></a>我们需要澄清我们的运营和开发人员角色的职责。

<!-- English original
<a id="ref-dev_owner_role"></a>
-->

<a id="ref-dev_owner_role"></a>

<!-- English original
#### The dev owner role
-->

#### 开发所有者角色

<!-- English original
<a id="ref-idm45637754764568"></a><a id="ref-idm45637754751640"></a>In early 2010, we formalized the unofficial, best-effort agreement between ops and dev by introducing the dev owner role. Each service had an owner who worked in the feature team itself. Here’s what the dev owner’s responsibilities were:
-->

<a id="ref-idm45637754764568"></a><a id="ref-idm45637754751640"></a>2010 年初，我们通过引入开发所有者角色，正式确定了 Ops 和 Dev 之间的非官方、最努力的协议。每个服务都有一个在功能团队中工作的所有者。以下是开发所有者的职责：

<!-- English original
- Keep operating systems up-to-date with latest updates
- Think about scalability of the service on our ecosystem
- Ensuring development would be scheduled to keep up with growth
-->

- 通过最新更新使操作系统保持最新状态
- 考虑服务在我们的生态系统上的可扩展性
- 确保发展计划与增长保持同步

<!-- English original
Feature developers were also allocated one day during a sprint—a “system owner day”—when they were given dedicated time to maintain, upgrade, and generally nurture their services. The dev owner for each service was expected to call on us for help if needed. This eased some of the pressure on ops. This was not a controversial change, because many backend developers were already motivated to maintain their own services; this now ensured that they had the dedicated time to do so.
-->

有一天，在一个“系统所有者日”中，功能开发人员也被分配了一天的时间来维护、升级和一般地培养他们的服务。如果需要，每项服务的开发所有者都应该向我们寻求帮助。这减轻了对 Ops 的一些压力。这不是一个有争议的变化，因为许多后端开发人员已经有动力去维护自己的服务；现在，这确保了他们有专门的时间这样做。

<!-- English original
<a id="ref-ops_owner_role"></a>
-->

<a id="ref-ops_owner_role"></a>

<!-- English original
#### The ops owner role
-->

#### 运营所有者角色

<!-- English original
<a id="ref-idm45637754741784"></a><a id="ref-idm45637754740680"></a>The dev owner role helped us to spread the responsibilities of basic maintenance onto the largest group of engineers at the company, but if something went seriously wrong, ops was still accountable.
-->

<a id="ref-idm45637754741784"></a><a id="ref-idm45637754740680"></a>开发所有者的角色帮助我们将基本维护的责任转移到公司最大的工程师群体中，但如果出现严重问题，Ops 仍然是负责任的。

<!-- English original
However, there were many systems and still only five in ops. Because some of the more critical services needed more attention than others, we assigned an owner from ops to each of these important services. This way, even though every service had a dev owner, the significant ones had both a dev and an ops owner, enabling two people to focus on the services’ health.
-->

然而，有很多系统，而且仍然只有五个。因为一些更关键的服务比其他服务需要更多的关注，我们为这些重要服务中的每一个分配了一个 OPS 的所有者。这样，尽管每项服务都有一个开发所有者，但重要的服务拥有开发人员和运营所有者，使两个人能够专注于服务的健康。

<!-- English original
Within the ops team, everyone was an owner of at least one service. Ops was expected to know the idiosyncrasies and common failure modes of any of our services and be ready to be called at any point, day or night, to restore the service back to health. When redesigning a service, the dev and ops owner would often work together.
-->

在运营团队中，每个人都是至少一项服务的所有者。OPS 被期望知道我们任何服务的特质和常见故障模式，并随时准备在白天或晚上被召唤，以将服务恢复健康。在重新设计服务时，开发人员和运营所有者经常会一起工作。

<!-- English original
<a id="ref-formalizing_core_services"></a>
-->

<a id="ref-formalizing_core_services"></a>

<!-- English original
### Formalizing Core Services
-->

### 正式化核心服务

<!-- English original
<a id="ref-idm45637754743608"></a>Because our backend services were deeply interconnected with one another, most incidents affected multiple services; as a consequence, often one system needed to be sacrificed to save another. One of the hardest things to do was make a decision in the middle of the night, alone and sleep deprived, that might adversely impact the entire backend ecosystem. Each of us asked ourselves multiple times every week: “Am I making the right decision? What if I don’t have the complete picture?” This made work during the night very draining.
-->

<a id="ref-idm45637754743608"></a>因为我们的后端服务彼此之间有着深刻的联系，所以大多数事件都会影响多种服务；因此，通常需要牺牲一个系统来拯救另一个系统。最难做的事情之一是在半夜做出决定，独自一人和睡眠不足，这可能会对整个后端生态系统产生不利影响。我们每个人每周都会多次问自己：“我是否做出了正确的决定？如果我没有完整的画面怎么办？” 这使得夜间的工作非常耗人。

<!-- English original
When we finally identified this as a problem, a hierarchy of services was defined: those that were <em>critical</em>, those that were <em>important</em>, and those that could wait for free cycles. Out of this process came the “core services” concept. Because Spotify’s purpose was to enable people to listen to music, a core service was defined as any backend service that was in the critical path from a user logging in to client-side audio playback. This amounted to a handful of services, residing on a small cluster of servers. In addition to the core user-facing services, the infrastructural systems, such as our border routers, backend network switching, firewall, and DNS, were deemed critical.
-->

当我们最终将其确定为一个问题时，定义了服务的层次结构：那些<em>关键</em>的，那些<em>重要的</em>，以及那些可以等待自由循环的人。从这个过程中产生了“核心服务”概念。因为 Spotify 的目的是让人们听音乐，所以核心服务被定义为从用户登录到客户端音频播放的关键路径中的任何后端服务。这相当于少数服务，位于一小群服务器上。除了核心面向用户的服务外，基础设施系统，如我们的边界路由器、后端网络交换、防火墙和 DNS，都被认为是至关重要的。

<!-- English original
By making these designations, we lessened the burden of nighttime work, and could deal with decision-making in a healthier way.
-->

通过做出这些指定，我们减轻了夜间工作的负担，并可以以更健康的方式处理决策。

<!-- English original
<a id="ref-blessed_deployment_time_slots"></a>
-->

<a id="ref-blessed_deployment_time_slots"></a>

<!-- English original
### Blessed Deployment Time Slots
-->

### 核准部署时段

<!-- English original
<a id="ref-idm45637754728088"></a>Because ops had yet to formalize an on-call procedure, we were careful with making deployments during off hours. The norm was to make sensitive deployments during work hours when many people were available to help out if and when something went terribly wrong. This applied to all of our deploys with the exception of changes to network infrastructure, which was done when most of our users and employees were asleep.
-->

<a id="ref-idm45637754728088"></a>由于 OPS 尚未正式确定值班程序，因此我们在下班时间进行部署时非常谨慎。常态是在工作时间进行敏感部署，当时许多人都可以提供帮助，如果出现严重问题。这适用于我们所有的部署，但网络基础设施的变化是在我们的大多数用户和员工都睡着时完成的。

<!-- English original
Feature teams were encouraged to avoid any deployments on Fridays. This allowed us to have an honest chance of resting during the weekends.
-->

鼓励功能团队避免在周五进行任何部署。这让我们有一个诚实的机会在周末休息。

<!-- English original
<a id="ref-on-call_and_alerting"></a>
-->

<a id="ref-on-call_and_alerting"></a>

<!-- English original
### On-Call and Alerting
-->

### 值班与告警

<!-- English original
<a id="ref-idm45637754746040"></a><a id="ref-idm45637754734440"></a><a id="ref-idm45637754733016"></a>Up to this point, everyone and no one was on call. Ops had no system in place to automatically send alerts on system failure. If something went down in the middle of the night, it was left broken until the morning when someone checked the graphs and reacted. In the event of an outage we hadn’t noticed ourselves, our colleagues would call one of us and we would start the work of identifying the problem.
-->

<a id="ref-idm45637754746040"></a><a id="ref-idm45637754734440"></a><a id="ref-idm45637754733016"></a>到目前为止，每个人和没有人都是值班。OPS 没有系统可以自动发送有关系统故障的告警。如果有什么东西在半夜掉了，它就被打破了，直到早上有人检查图表并做出反应。如果我们没有注意到自己的中断，我们的同事会打电话给我们中的一个，我们将开始确定问题的工作。

<!-- English original
As a result, going to sleep was difficult because we didn’t know if we would be called. The stress affected our decision-making abilities at night as well as our capacity during work hours to operate well—or at all.
-->

结果，睡觉很困难，因为我们不知道我们是否会被叫到。压力影响了我们夜间的决策能力以及我们在工作时间良好的工作能力——或者根本上运行的能力。

<!-- English original
When ops grew to five people in early 2010, we could finally do what we should have done a long time prior to that but couldn’t due to workload: install a proper alerting system. This solved one of our key issues: it didn’t leave the detection of system anomalies and outages to chance.
-->

当 OPS 在 2010 年初增长到 5 人时，我们终于可以在这之前做我们应该做的很长时间但由于工作负载而无法做到的事情：安装适当的告警系统。这解决了我们的关键问题之一：它没有让系统异常和中断的检测到机会。

<!-- English original
We could now proceed with the next step in our plan, starting with defining a weekly on-call rotation. With one person on call for all backend service disruptions, the rest of us in ops were finally able to sleep, with the caveat that we might be looped in if the incident involved a core system for which we were the ops owner. Any incident concerning a noncore system was not a priority, and there was no need to fix the problem in the middle of the night. Instead, we did some basic troubleshooting to understand the problem; then, we let the service be until the following workday to be dealt with by the appropriate people. Finally, the on-call person had the mandate to call the CTO, who in turn could call anyone in the company should the need arise.
-->

我们现在可以继续我们的计划中的下一步，从定义每周的值班轮换开始。一个人接听所有后端服务中断，我们其他人终于能够入睡，需要注意的是，如果事件涉及我们作为运营所有者的核心系统，我们可能会陷入困境。任何关于非核心系统的事件都不是优先事项，也没有必要在半夜解决问题。相反，我们做了一些基本的故障排查来理解问题；然后，我们让服务直到下一个工作日由适当的人处理。最后，值班的人有权致电 CTO，如果需要，他可以打电话给公司中的任何人。

<!-- English original
<a id="ref-not_completely_pain_free"></a>
-->

<a id="ref-not_completely_pain_free"></a>

<!-- English original
#### Not completely pain-free
-->

#### 不完全无痛

<!-- English original
Even though an on-call rotation was defined and alerting set up, every day was full of surprises with unplanned work, issues, and outages. Firefighting and troubleshooting took precedence over any other work. Being on call meant carrying the pager for the whole of Spotify, alerting whenever some metric went over or under statically defined thresholds. If we weren’t paged while on call, it could only have meant one of two things: either we’ve run out of SMS credits, or our cell phone provider blocked our texts due to a high rate of alerts that we were sending.
-->

尽管定义了值班轮换并设置了告警，但每一天都充满了意外的工作、问题和中断。消防和故障排查优先于任何其他工作。值班意味着为整个 Spotify 携带寻呼机，每当某个指标超过或低于静态定义的阈值时提醒。如果我们在值班时没有呼叫值班人员，它可能只意味着两件事之一：要么我们的短信信用已经用完，要么由于我们发送的告警率很高，我们的手机提供商阻止了我们的短信。

<!-- English original
On-call fatigue was constant, but was alleviated by the company culture and camaraderie: anyone was willing to step in if the on-call engineer was tired and needed time off after hours of firefighting. It was also fun to troubleshoot outages happening in the most unpredictable ways. Learning through failure is an essential part of a healthy engineering culture.
-->

值班疲劳是恒定的，但因公司文化和友情而减轻：如果值班工程师累了，需要在数小时的消防后需要休息时间，任何人都愿意介入。以最不可预测的方式解决中断问题也很有趣。通过失败学习是健康工程文化的重要组成部分。

<!-- English original
<a id="ref-spawning_off_internal_office_support"></a>
-->

<a id="ref-spawning_off_internal_office_support"></a>

<!-- English original
### Spawning Off Internal Office Support
-->

### 将内部办公支持独立出去

<!-- English original
<a id="ref-idm45637754719096"></a>As mentioned earlier, a large part of our workload in ops until this point had been internal office IT systems and support. Due to our growth, some weeks we would have four new colleagues, each eager to get started, who needed a computer, a phone, LDAP credentials, email, an introduction to our wiki, and the usual password security lecture. On top of this, our office network and shared filesystems needed maintenance and polishing. Supporting nontechnical colleagues took time and patience and took focus away from our never-ending efforts at keeping backend entropy at bay.
-->

<a id="ref-idm45637754719096"></a>如前所述，我们在 OPS 中的大部分工作负载在此之前一直是内部办公室 IT 系统和支持。由于我们的成长，我们将有四位新同事，每个人都渴望开始，他们需要一台电脑、一部手机、LDAP 凭据、电子邮件、我们的 Wiki 介绍以及通常的密码安全讲座。最重要的是，我们的 Office 网络和共享文件系统需要维护和完善。支持非技术同事需要时间和耐心，并把注意力从我们永无止境的努力从阻止后端熵的努力中移开。

<!-- English original
<a id="ref-idm45637754724584"></a>To better support our use cases, Spotify finally split the ops team into two: production operations and internal IT operations. This enabled each team to concentrate on its respective work.
-->

<a id="ref-idm45637754724584"></a>为了更好地支持我们的用例，Spotify 最终将 OPS 团队一分为二：生产运营和内部 IT 运营。这使每个团队能够专注于各自的工作。

<!-- English original
<a id="ref-addressing_the_remaining_top_concerns"></a>
-->

<a id="ref-addressing_the_remaining_top_concerns"></a>

<!-- English original
### Addressing the Remaining Top Concerns
-->

### 解决剩余的主要问题

<!-- English original
We’ll talk a bit about some of the issues we faced at this stage and how we improved.
-->

我们将谈谈我们在这个阶段面临的一些问题以及我们如何改进。

<!-- English original
<a id="ref-long_lead_times"></a>
-->

<a id="ref-long_lead_times"></a>

<!-- English original
#### Long lead times
-->

#### 长交货时间

<!-- English original
<a id="ref-idm45637754716568"></a>Despite splitting our internal IT support to another team, we still had a large number of requests every week, including developers needing help with the maintenance of their services, addressing network issues, coordinating with external parties of how to integrate with the Spotify backend, and maintaining communication with data center and hardware vendors.
-->

<a id="ref-idm45637754716568"></a>尽管我们将内部 IT 支持分拆给另一个团队，但我们仍然每周收到大量请求，包括开发人员在维护其服务方面需要帮助、解决网络问题、与外部各方协调如何与 Spotify 后端集成，以及与数据中心和硬件供应商保持通信。

<!-- English original
All of these issues were dealt with in a best-effort way, which led, unsurprisingly, to very long lead times, and dissatisfied colleagues and customers.
-->

所有这些问题都以最努力的方式处理，这导致交货时间很长，以及不满意的同事和客户。

<!-- English original
<a id="ref-unintentional_specialization_and_misalign"></a>
-->

<a id="ref-unintentional_specialization_and_misalign"></a>

<!-- English original
#### Unintentional specialization and misalignment
-->

#### 无意的专业化和错位

<!-- English original
<a id="ref-idm45637754711448"></a><a id="ref-idm45637754704440"></a>We unwittingly become domain specialists by chance. If one of us solved a specific problem, the person who asked for help would inevitably return to the same person the next time they encountered a similar situation. Others would hear about this, and when <em>they</em> had questions on the topic, they would turn to this same person. Not only did we become knowledge silos, but because our respective approaches were not aligned with others’ outside of SRE, our solution space become siloed as well. For example, we had multiple deployment tools that were being used outside of SRE; the authors of one set of tools didn’t always know about the others’ work.
-->

<a id="ref-idm45637754711448"></a><a id="ref-idm45637754704440"></a>我们在不知不觉中偶然成为领域专家。如果我们中的一个人解决了一个特定的问题，寻求帮助的人下次遇到类似情况时，将不可避免地回到同一个人身边。其他人会听到这一点，当 <em>他们</em> 对这个话题有疑问时，他们会求助于同一个人。我们不仅成为了知识孤岛，而且因为我们各自的方法与 SRE 之外的其他人不一致，我们的解决方案空间也变得孤立。例如，我们有多个在 SRE 之外使用的部署工具；一组工具的作者并不总是知道其他工具的工作。

<!-- English original
<a id="ref-interruptions"></a>
-->

<a id="ref-interruptions"></a>

<!-- English original
#### Interruptions
-->

#### 中断

<!-- English original
<a id="ref-idm45637754700600"></a>Finally, there was a constant flow of interruptions, making our day-to-day work—sometimes requiring extended periods of time for analysis, planning, and implementation—very difficult.
-->

<a id="ref-idm45637754700600"></a>最后，中断持续不断，使我们的日常工作——有时需要较长时间的分析、计划和实施——非常困难。

<!-- English original
Although we were becoming a larger group of engineers, the close-knit relationship between the dev teams and what was now production operations was still alive and kicking. Many tasks and requests were handled as if we were one small team: someone looking for help, seeking guidance, or needing work done would walk over to our desks and ask for anyone around. Often, this would result in more than one person interrupting their current work, listening in, and joining the discussion. It was a fantastic way of collaborating, but the amount of context switches meant that we were much slower to make progress in our improvement work than desired.
-->

尽管我们正在成为一个更大的工程师群体，但开发团队和现在的生产运营之间的紧密联系仍然存在。许多任务和请求都像我们是一个小团队一样被处理：寻求帮助、寻求指导或需要完成的工作的人会走到我们的办公桌前询问周围的任何人。通常，这会导致不止一个人中断他们当前的工作、倾听和加入讨论。这是一种极好的协作方式，但上下文切换的数量意味着我们在改进工作中取得进展的速度比预期的要慢得多。

<!-- English original
<a id="ref-introducing_the_goalie_role"></a>
-->

<a id="ref-introducing_the_goalie_role"></a>

<!-- English original
#### Introducing the goalie role
-->

#### 介绍守门员角色

<!-- English original
<a id="ref-idm45637754696664"></a><a id="ref-idm45637754695080"></a>Our approach to solve these three problems was to introduce a new role: the goalie. The goalie was rotated weekly and served as the designated lightning rod for all incoming requests during office hours to the ops team. If the incoming requests queue was particularly low, the goalie would attempt to solve all issues on their own, occasionally asking for help from the other ops engineers. If the queue was overflowing, the goalie would then only triage, dropping some requests and passing the remaining ones to appropriate people in the team. Rotating the goalie role minimized knowledge siloing because everyone was exposed to the most common problems.
-->

<a id="ref-idm45637754696664"></a><a id="ref-idm45637754695080"></a>我们解决这三个问题的方法是引入一个新角色：守门员。守门员每周轮换一次，并作为指定避雷针，在办公时间内向 OPS 团队提供所有传入的请求。如果传入的请求队列特别低，守门员会尝试自行解决所有问题，偶尔会向其他 OPS 工程师寻求帮助。如果队列溢出，守门员只会分类，放弃一些请求并将剩余的请求传递给团队中的合适人员。轮换守门员的角色最大限度地减少了知识孤岛，因为每个人都接触到最常见的问题。

<!-- English original
<a id="ref-creating_detectives"></a>
-->

<a id="ref-creating_detectives"></a>

<!-- English original
### Creating Detectives
-->

### 培养善于排查问题的人

<!-- English original
<a id="ref-idm45637754684200"></a>One of the more creative and rewarding aspects of our work as SREs is when we roll up our sleeves and do forensics during and after a system anomaly. This detective work requires knowledge of every service in the ecosystem and how they fit together. A typical investigation could begin with peculiar behavior in one of our Spotify clients, leading us to study a flailing backend service, which, when stabilized, proved to be innocent. We’d then find a downstream system, which initially had seemed to be a model citizen, but in reality had triggered a chain of failures.
-->

<a id="ref-idm45637754684200"></a>作为 SRE，我们工作中更具创造性和有益的方面之一是当我们卷起袖子并在系统异常期间和之后进行取证时。这项侦探工作需要了解生态系统中的每项服务以及它们如何组合在一起。一项典型的调查可能会从我们的一位 Spotify 客户的特殊行为开始，导致我们研究一种摇摇欲坠的后端服务，当稳定后，该服务被证明是无辜的。然后我们会找到一个下游系统，它最初似乎是一个模范公民，但实际上已经引发了一系列失败。

<!-- English original
Even though we gained more and more knowledge and experience from jumping down rabbit holes and fighting complex and interesting incidents, we couldn’t keep up with the ever-growing backlog of remediations, leaving us exposed to repeating the same incidents again and again. To make matters worse, the influx of new developers and services was adding to the rate at which incidents occurred. And though we very much wanted to ask for help from our developer counterparts, given that they were experts on their respective services, most of them lacked the big picture.
-->

尽管我们从跳下兔子洞和对抗复杂而有趣的事件中获得了越来越多的知识和经验，但我们无法跟上不断增长的补救积压，让我们一次又一次地重复同样的事件。更糟糕的是，新的开发人员和服务的涌入增加了事件发生的速度。尽管我们非常想向我们的开发人员寻求帮助，因为他们是各自服务的专家，但他们中的大多数人都缺乏大局。

<!-- English original
There were only a handful of SRE detectives, and an increasing number of incidents to study and resolve. We needed more detectives.
-->

只有少数 SRE 侦探，以及越来越多的事件需要研究和解决。我们需要更多的侦探。

<!-- English original
A solution emerged: we could make more detectives by teaching developers how the backend system worked. Out of this insight sparked a rather popular lecture that came to be known as “Click-to-Play.”
-->

出现了一种解决方案：我们可以通过向开发人员教授后端系统的工作方式来制作更多的侦探。凭借这种洞察力，引发了一场相当受欢迎的讲座，后来被称为“点击播放”。

<!-- English original
Initially, we explained the backend and how it worked to a few interested developers. We noticed that it was easier both for us to teach and them to learn if we followed a scenario that touched upon all the backend systems involved, starting when a user logged in and ending with when a song began to play. Eventually, this became a standard component in the onboarding process for engineers at Spotify, and a shorter, nontechnical version is now taught to all Spotifiers around the globe.
-->

最初，我们向一些感兴趣的开发人员解释了后端以及它是如何工作的。我们注意到，如果我们遵循涉及所有后端系统的场景，从用户登录到开始播放歌曲时结束，我们就更容易教学和学习。最终，这成为 Spotify 工程师入职过程中的标准组件，现在向全球所有 Spotifiers 教授了更短的、非技术性的版本。

<!-- English original
<a id="ref-key_learnings-id00006"></a>
-->

<a id="ref-key_learnings-id00006"></a>

<!-- English original
### Key Learnings
-->

### 关键学习

<!-- English original
Our key takeaways from this period of high growth were:
-->

我们在这段高增长时期的主要收获是：

<!-- English original
- Deployment windows work to protect ops, so leverage them wisely.
- Alerting and on-call need to have processes and expectations in place. Fail fast and learn through failure.
- Teaching skills and responsibilities is an essential part of operations. Hold talks on teaching how the entire system works.
- It’s tempting to have a single team handle production and IT in an early stage, but to be a productive SRE team, you should split it.
- A “goalie” role or another formal way to handle interruptive work helps the team focus on proactive work.<a id="ref-idm45637754677848"></a>
-->

- 部署窗口用于保护操作，因此请明智地利用它们。
- 告警和呼叫需要有流程和期望。快速失败并通过失败学习。
- 教学技能和责任是运营的重要组成部分。就整个系统的工作方式进行讨论。
- 有一个团队在早期阶段处理生产是很诱人的，但要成为一个高效的 SRE 团队，你应该把它分开。
- “守门员”角色或处理干扰工作的其他正式方式有助于团队专注于积极的工作。<a id="ref-idm45637754677848"></a>

<!-- English original
<a id="ref-pets_and_cattlecomma_and_agile_2011"></a>
-->

<a id="ref-pets_and_cattlecomma_and_agile_2011"></a>

<!-- English original
## Pets and Cattle, and Agile: 2011
-->

## 宠物和牛和敏捷：2011

<!-- English original
> <a id="ref-idm45637754674072"></a>
>
> - <a id="ref-ch07.html12"></a>Eight ops engineers
> - &lt;25 backend engineers
> - 2 data centers
> - ~30 backend services
> - 7 clients
-->

> <a id="ref-idm45637754674072"></a>
>
> - <a id="ref-ch07.html12"></a>八个操作工程师
> - &lt;25 后端工程师
> - 2 个数据中心
> - ~30 后端服务
> - 7 个客户

<!-- English original
<a id="ref-prelude-id00007"></a>
-->

<a id="ref-prelude-id00007"></a>

<!-- English original
### Prelude
-->

### 序幕

<!-- English original
In this section, we talk about how we needed to become more agile in the way we approached operations and how our values informed that growth:
-->

在本节中，我们将讨论如何在我们进行运营的方式方面变得更加敏捷，以及我们的价值观如何为增长提供信息：

<!-- English original
**<dfn>Agile ops</dfn>**
-->

**<dfn>敏捷操作</dfn>**

<!-- English original
We needed to move from a mindset of treating servers like “pets” to one in which hardware clusters were “cattle”; this radically changed how we approached tooling and operations processes.
-->

我们需要从一种像“宠物”一样对待服务器的心态转变为硬件集群是“牛”的人；这从根本上改变了我们处理工具和操作流程的方式。

<!-- English original
**<dfn>Core engineering values</dfn>**
-->

**<dfn>核心工程价值</dfn>**

<!-- English original
Our inclination toward autonomy and trust from the start informed our ways of working. However, as we became comfortable with our operational processes, a larger shift was underway in the tech organization, which would cause us to again reevaluate our approach.
-->

我们从一开始就倾向于自主和信任，这说明了我们的工作方式。然而，随着我们对我们的运营流程感到满意，技术组织正在发生更大的转变，这将导致我们再次重新评估我们的方法。

<!-- English original
In the past, when we talked about services, we often talked about individual servers: “Server X’s disks are full”; “We need to add another CPU-heavy server to lighten the load of the other login servers”; and so on. This was important to us because each server had its own character and personality, and only by knowing this could we really optimize the usage of these servers. Furthermore, each healthy server was someone’s pet. You could tell which services were healthy by looking at how well the server was taken care of: for example, whether the <em>/home</em> directory was regularly cleaned or the service-specific logs were nice and ordered.
-->

过去，当我们谈到服务时，我们经常谈论个别服务器：“服务器 X 的磁盘已满”；“我们需要添加另一个 CPU 重的服务器来减轻其他登录服务器的负载”；等等。这对我们来说很重要，因为每个服务器都有自己的特征和个性，只有知道这一点，我们才能真正优化这些服务器的使用。此外，每个健康的服务器都是某人的宠物。您可以通过查看服务器的处理情况来判断哪些服务是健康的：例如，<em>/home</em> 目录是否定期清理，或者服务特定日志是否很好并被订购。

<!-- English original
Our world was server-centric rather than service-centric, and this showed in our conversations, our prioritizations, and our tools.
-->

我们的世界以服务器为中心而不是以服务为中心，这在我们的对话、优先级和我们的工具中得到了体现。

<!-- English original
<a id="ref-forming_bad_habits"></a>
-->

<a id="ref-forming_bad_habits"></a>

<!-- English original
### Forming Bad Habits
-->

### 养成坏习惯

<!-- English original
<a id="ref-idm45637754658296"></a>The tools initially built and used at Spotify to manage our nascent fleet assumed that a server, after it was installed and live, would continue to work in that corner of the backend until it was decommissioned. It was also assumed that provisioning a server itself would be an unusual event in the grand scheme of things—something done only a few times a month. Therefore, it was acceptable that the tool that installed a server took a few minutes to run, with frequent manual interventions. From beginning to end, the installation of a batch of servers could take anywhere between an hour to a full workday.
-->

<a id="ref-idm45637754658296"></a>Spotify 最初构建和使用的用于管理我们新兴车队的工具假设服务器在安装并实时运行后将继续在后端的那个角落工作，直到它退役。还假设在宏大的计划中，配置服务器本身将是一个不寻常的事件——每月只完成几次。因此，安装服务器的工具需要几分钟的时间运行是可以接受的，并且经常进行手动干预。从头到尾，一批服务器的安装可能需要一个小时到一个完整的工作日。

<!-- English original
By 2011, we were installing new servers far more often than anticipated. Repurposing servers was a known process, but there were often gotchas that forced operations to step in and fix things manually.
-->

到 2011 年，我们安装的新服务器的频率远远超过预期。重新利用服务器是一个已知的过程，但通常有一些问题迫使操作手动介入和修复问题。

<!-- English original
This wasn’t strange or wrong for a small company with a handful of servers, but at this point in our journey, Spotify already had two data centers with live traffic and a third on the way. With far more than a handful of servers, this was becoming increasingly difficult to do.
-->

对于一家拥有少数服务器的小公司来说，这并不奇怪或错误，但在我们旅程中的这一点上，Spotify 已经拥有两个实时流量的数据中心和第三个数据中心。拥有不止少数服务器，这变得越来越难以做到。

<!-- English original
<a id="ref-breaking_those_bad_habits"></a>
-->

<a id="ref-breaking_those_bad_habits"></a>

<!-- English original
### Breaking Those Bad Habits
-->

### 打破那些坏习惯

<!-- English original
<a id="ref-idm45637754646600"></a>There was a paradigm shift in the air, and though some of us saw it coming, none of us really knew what this would entail for us and the availability of our services. This paradigm shift, when it finally hit us, was simple and obvious: instead of adapting our intent to the hardware, we needed to adapt our hardware to our intent.
-->

<a id="ref-idm45637754646600"></a>空气中发生了范式转变，尽管我们中的一些人看到了它的到来，但我们都没有真正知道这对我们意味着什么以及我们服务的可用性。这种范式转变，当它最终击中我们时，简单而明显：我们需要将我们的硬件调整到我们的意图，而不是将我们的意图调整到硬件上。

<!-- English original
This shift was difficult for many of us to relate to because we were too comfortable in our routines. In fact, it took several years for this mindset to change completely, probably because it took that long for us to create the tools to make this shift in mindset possible in the first place.
-->

这种转变对我们中的许多人来说很难与之相关，因为我们对我们的日常生活太自在了。事实上，这种心态花了几年的时间才完全改变，可能是因为我们花了很长时间才创造出使这种思维方式转变成为可能的工具。

<!-- English original
Toward the end of 2011, another largely unnoticed shift began: feature developers were beginning to organize differently. Over lunches, we heard the devs talk about autonomous self-organizing teams and about which chapter they belonged to. We could still talk with them about services and users, but conversations now included a focus on products and stakeholders. The entire dev department was slowly making the transition into a scalable Agile organization, and we in ops observed this from the sidelines.
-->

到 2011 年底，另一个很大程度上未被注意到的转变开始了：功能开发人员开始组织不同的组织。午餐时间，我们听到开发人员谈论自主组织团队以及他们属于哪一章。我们仍然可以与他们讨论服务和用户，但现在对话包括对产品和利益相关方的关注。整个开发部门正在慢慢地过渡到一个可扩展的敏捷组织，我们在运营中从旁观者中观察到这一点。

<!-- English original
From the perspective of those of us in ops, what was most jarring about this organizational change was the ancillary effect it had on our role. The shift in nomenclature from “dev teams” to “squads” with the added emphasis on autonomy and self-organizing challenged the centrality to which we’d become accustomed. Squads were in turn grouped into so-called “tribes,” which also had explicit intent in being autonomous and self-organizing.
-->

从我们这些 OPS 人员的角度来看，这种组织变革最令人不安的是它对我们角色的辅助作用。命名法从“开发团队”到“小队”的转变，以及对自主性和自我组织的额外强调，挑战了我们已经习惯的中心性。小队又被归为所谓的“部落”，也明确打算自主和自组织。

<!-- English original
Instead of one organization to work with, ops was now faced with multiple tribes, each structured slightly differently, with worryingly few indications of staying homogenous.<a id="ref-idm45637754643336"></a>
-->

Ops 不是一个可以合作的组织，而是面临着多个部落，每个部落的结构略有不同，令人担忧的是，几乎没有保持同质化的迹象。<a id="ref-idm45637754643336"></a>

<!-- English original
<a id="ref-key_learnings-id00008"></a>
-->

<a id="ref-key_learnings-id00008"></a>

<!-- English original
### Key Learnings
-->

### 关键学习

<!-- English original
Some of our key learnings from this period were:
-->

这一时期我们的一些关键学习是：

<!-- English original
- Switch the mindset from server-centric to service-centric and make the tooling reflect that.
- The introduction of the Agile matrix organizational model forced us to rethink operations.
-->

- 将思维方式从以服务器为中心的思维方式切换到以服务为中心的位置，并使工具能够反映这一点。
- 敏捷矩阵组织模型的引入迫使我们重新思考运营。

<!-- English original
<a id="ref-system_that_didnapostrophet_scale_2012"></a>
-->

<a id="ref-system_that_didnapostrophet_scale_2012"></a>

<!-- English original
## A System That Didn’t Scale: 2012
-->

## 未扩展的系统：2012

<!-- English original
> <a id="ref-idm45637754653672"></a>
>
> - <a id="ref-ch07.html13"></a>&lt;25 ops engineers
> - &lt;70 backend engineers
> - Three data centers, a few thousand servers
> - &lt;50 backend services
-->

> <a id="ref-idm45637754653672"></a>
>
> - <a id="ref-ch07.html13"></a>&lt;25 操作工程师
> - &lt;70 后端工程师
> - 三个数据中心，几千台服务器
> - &lt;50 后端服务

<!-- English original
<a id="ref-prelude-id00009"></a>
-->

<a id="ref-prelude-id00009"></a>

<!-- English original
### Prelude
-->

### 序幕

<!-- English original
In this section we’ll talk about our challenges scaling the ops team with the organization:
-->

在本节中，我们将讨论与组织扩展运营团队的挑战：

<!-- English original
**<dfn>“Iterating over failure”</dfn>**
-->

**<dfn>“迭代失败”</dfn>**

<!-- English original
Scaling effectively continued to prove difficult, and divesting our responsibilities was not enough. We needed to revisit what operations at Spotify meant.
-->

有效地缩放规模继续被证明是困难的，剥夺我们的责任是不够的。我们需要重新审视 Spotify 的运营意味着什么。

<!-- English original
**<dfn>“Ops by default”</dfn>**
-->

**<dfn>“默认操作”</dfn>**

<!-- English original
A central ops team doing most of the operational work doesn’t scale. We needed to make ops truly default by completely shifting the operational responsibilities closer to developers.
-->

负责大部分运营工作的中央运营团队无法扩展。我们需要通过完全将运营职责完全转移到开发人员中来使 OPS 真正默认。

<!-- English original
It was now 2012 and the Spotify user base continued to grow, introducing new scalability and stability problems for us.
-->

现在是 2012 年，Spotify 用户群继续增长，为我们带来了新的可扩展性和稳定性问题。

<!-- English original
The ops team was composed of fewer than 10 SREs (it was, in fact, during this year that the term “SRE” was adopted), unevenly split between Stockholm and New York. As an ops owner, each SRE was operationally responsible for dozens of backend services: handling deployments of new versions, capacity planning, system design reviews, configuration management or code reviews, and maintaining operational handbooks, among several other day-to-day operational duties.
-->

OPS 团队由不到 10 个 SRE 组成（事实上，在今年采用了“SRE”一词），斯德哥尔摩和纽约之间的分裂不均匀。作为运营所有者，每个 SRE 在运营上负责数十种后端服务：处理新版本的部署、容量规划、系统设计审查、配置管理或代码审查，以及维护运营手册以及其他几个日常运营职责。

<!-- English original
Our backend was now running in three data centers, with a fourth on the horizon, which we had to operate and maintain. This meant that we were responsible for configuring rack switches, ordering hardware, remote hands cabling, server ingestion, host provisioning, packaging services, configuration management, and deployment—the whole chain from physical space through the application environment. As a result of this widening responsibility, we formed another team to develop tooling automation, which worked closely with ops. One of the early products developed by this team was a configuration management database (CMDB) for hardware inventory and capacity provisioning.
-->

我们的后端现在在三个数据中心运行，还有第四个数据中心，我们必须对其进行操作和维护。这意味着我们负责配置机架交换机、订购硬件、远程手动布线、服务器摄取、主机配置、打包服务、配置管理和部署——整个链从物理空间到应用程序环境。由于这种责任不断扩大，我们组建了另一个团队来开发与 Ops 密切合作的工具自动化。该团队开发的早期产品之一是用于硬件清单和容量配置的配置管理数据库 (CMDB)。

<!-- English original
With tailored configurations and nonuniformity, predictability was hard. An ops owner worked closely with the dev owner of a service in efforts to improve quality, follow production readiness practices, and run through a now-formalized deployment checklist to ensure that operational standards were present even during the initial service design. Concerns we regularly brought up included the following:
-->

对于定制配置和不均匀性，可预测性是困难的。一位运营所有者与服务的开发所有者密切合作，努力提高质量、遵循生产准备实践，并通过一个现在正式化的部署清单，以确保即使在初始服务设计期间也存在运营标准。我们经常提出的担忧包括：

<!-- English original
- Is the service packaged and built on our build system?
- Does the service produce logs?
- Is there graphing, monitoring, and alerting?
- Are backups set up and restore tests defined?
- Was there a security review?
- Who owns this service? What are its dependencies?
- Any potential scalability concerns? Are there any single points of failure?
-->

- 服务是否打包并构建在我们的构建系统上？
- 该服务是否生成日志？
- 是否有图形、监控和告警？
- 是否定义了备份设置和恢复测试？
- 有没有安全审查？
- 谁拥有这项服务？它的依赖性是什么？
- 任何潜在的可扩展性问题？是否有任何单点故障？

<!-- English original
<a id="ref-manual_work_hits_a_cliff"></a>
-->

<a id="ref-manual_work_hits_a_cliff"></a>

<!-- English original
### Manual Work Hits a Cliff
-->

### 人工运维达到极限

<!-- English original
<a id="ref-idm45637754623736"></a>Even though we deployed constantly, either manually or via configuration management, continuous delivery was not in place. We were still delivering at a good pace, continuously, at the expense of work done by hand.
-->

<a id="ref-idm45637754623736"></a>尽管我们经常手动或通过配置管理部署，但持续交付并没有到位。我们仍然以良好的速度交付，以牺牲手工完成的工作为代价。

<!-- English original
Service discovery consisted of static DNS records with manually edited and maintained zone files. DNS changes were usually reviewed and deployed by ops. We achieved mutual exclusion during DNS deploys by shouting “DNS DEPLOY!” on IRC and manually executing a script.
-->

服务发现由具有手动编辑和维护的区域文件的静态 DNS 记录组成。DNS 更改通常由 OPS 审查和部署。在 DNS 部署期间，我们通过喊“DNS 部署！”实现了互斥。在 IRC 上并手动执行脚本。

<!-- English original
The ops owner and dev owner regularly went through a capacity planning spreadsheet to ensure that the service had enough capacity to sustain the current increase in usage. Access patterns and resource utilization were collected and used to predict capacity needs according to the current growth. For an ops owner of dozens of services, that meant doing a lot of capacity planning.
-->

OPS 的所有者和开发人员定期检查容量规划电子表格，以确保该服务有足够的能力来维持当前的使用量增长。根据当前的增长，收集并使用访问模式和资源利用率来预测容量需求。对于拥有数十种服务的运营所有者来说，这意味着要进行大量的容量规划。

<!-- English original
During the second half of 2012, we hit one million concurrent users. That meant a million people listening to music connecting directly to one of our three data centers. A pretty huge feat.
-->

2012 年下半年，我们的并发用户达到 100 万。这意味着有 100 万人直接连接到我们三个数据中心之一的音乐。一个相当大的壮举。

<!-- English original
Looking back, that should be attributed to some early decisions like Spotify backend architecture being designed to scale, early client/protocol/backend optimizations, and good implementation that paid off. Also, with no multitenancy, most failures could be easily pinpointed and isolated. Every backend service did one thing and did it right. We kept it simple.
-->

回顾这一点，这应该归因于一些早期的决策，例如 Spotify 后端架构被设计为扩展、早期的客户端/协议/后端优化以及获得回报的良好实现。此外，在没有多租户的情况下，大多数故障都可以很容易地被精确定位和隔离。每个后端服务都做了一件事并且做对了。我们保持简单。

<!-- English original
As the number of users streaming music continued to increase exponentially, the ops team couldn’t do the same. We found that the centralized ops SRE team was a system that could not scale.
-->

随着流媒体音乐的用户数量呈指数级增长，OPS 团队无法做到这一点。我们发现集中式 OPS SRE 团队是一个无法扩展的系统。

<!-- English original
<a id="ref-key_learnings-id00010"></a>
-->

<a id="ref-key_learnings-id00010"></a>

<!-- English original
### Key Learnings
-->

### 关键学习

<!-- English original
Our key learnings from this period were:
-->

我们从这一时期获得的主要经验是：

<!-- English original
- Make ops truly default from the get-go; if you build it, you run and operate it.
- Shift operational responsibilities closer to the know-how: the developers.
- As your service ecosystem scales, make sure to revisit how operational work is scaling. What worked well yesterday might not work well today.<a id="ref-idm45637754622072"></a>
-->

- 从一开始就让操作真正默认；如果你建造它，你就运行并操作它。
- 将运营职责转移到更接近专业知识的地方：开发人员。
- 随着您的服务生态系统的扩展，请确保重新审视运营工作的扩展方式。昨天运作良好的今天可能效果不佳。<a id="ref-idm45637754622072"></a>

<!-- English original
<a id="ref-introducing_ops-in-squads_2013en_dash2015"></a>
-->

<a id="ref-introducing_ops-in-squads_2013en_dash2015"></a>

<!-- English original
## Introducing Ops-in-Squads: 2013–2015
-->

## 将运维融入各小队：2013–2015 年

<!-- English original
> <a id="ref-idm45637754602872"></a>
>
> - <a id="ref-ch07.html14"></a><a id="ref-ch07.html15"></a>&lt;50 ops engineers
> - &lt;150 backend engineers
> - 3 data centers
> - 60 backend services
> - 1 cloud provider for staging environment
-->

> <a id="ref-idm45637754602872"></a>
>
> - <a id="ref-ch07.html14"></a><a id="ref-ch07.html15"></a>&lt;50 个操作工程师
> - &lt;150 后端工程师
> - 3 个数据中心
> - 60 后端服务
> - 1 用于暂存环境的云提供商

<!-- English original
<a id="ref-prelude-id00011"></a>
-->

<a id="ref-prelude-id00011"></a>

<!-- English original
### Prelude
-->

### 序幕

<!-- English original
In this section we talk about how a new approach to operations reduced bottlenecks and allowed the tech organization to grow more rapidly:
-->

在本节中，我们将讨论一种新的运营方法如何减少瓶颈并使技术组织更快地发展：

<!-- English original
**<dfn>“Iterating over failure”</dfn>**
-->

**<dfn>“迭代失败”</dfn>**

<!-- English original
Adopting the new model of Ops-in-Squads freed us up to focus on minimizing our amount of manual work.
-->

采用新的队列操作模式使我们更专注于最大限度地减少手工工作量。

<!-- English original
**<dfn>Core engineering values</dfn>**
-->

**<dfn>核心工程价值</dfn>**

<!-- English original
Squads owning their own operations unwittingly helped us to maintain our values in autonomy and trust. Engineers had the potential to inflict widespread damage but were given the tools and processes to avoid it.
-->

小队拥有自己的行动不知不觉地帮助我们在自主和信任方面保持了我们的价值观。工程师有可能造成广泛的破坏，但获得了避免它的工具和流程。

<!-- English original
At this point, the engineering organization had become too large to operate as a single team. The Infrastructure and Operations (IO) tribe was formed, the home of teams focusing on delivering infrastructure for our backend developers and tackling the problems that came with operating at scale. One part of this tribe was called Service Availability (SA), mostly consisting of our engineers previously working in production operations. By 2013, SA consisted of four squads: security, monitoring, and two squads working on any other infrastructure tooling needed to provision and run servers. The rate at which we hired new developers and started new dev teams was too high for those four SA teams to keep up. More and more, the ability to deliver new or improved features slowed down due to the pace at which we could buy and rack new servers, review and merge Puppet changes, add DNS records, or set up alerting for a service. Dozens of feature teams were impatiently waiting to get their changes out to our users but had to wait on us for code reviews or provision hardware for their services.
-->

在这一点上，工程组织已经变得太大，无法作为一个团队运作。基础设施和运营 (IO) 部落成立，团队专注于为我们的后端开发人员提供基础设施并解决大规模运营带来的问题。这个部落的一部分被称为服务可用性 (SA)，主要由我们以前从事生产业务的工程师组成。到 2013 年，SA 由四个小队组成：安全、监控和两个小队，负责提供和运行服务器所需的任何其他基础设施工具。我们聘请新开发人员并启动新开发团队的速度太高，这四个 SA 团队无法跟上。由于我们可以购买和架设新服务器、查看和合并 Puppet 更改、添加 DNS 记录或设置服务告警的速度，交付新功能或改进功能的能力越来越慢。数十个功能团队迫不及待地等待将其更改交给我们的用户，但不得不等待我们等待我们的代码审查或为他们的服务提供硬件。

<!-- English original
We were also still on call for core services, and the operational quality and stability of those services suffered as we tried to keep up with our accumulation of tasks. The global “operations backlog” just kept on growing and growing.
-->

我们仍然呼吁核心服务，当我们试图跟上我们的任务积累时，这些服务的运营质量和稳定性受到了影响。全球“业务积压”不断增长。

<!-- English original
<a id="ref-lightening_the_manual_load"></a>
-->

<a id="ref-lightening_the_manual_load"></a>

<!-- English original
#### Lightening the manual load
-->

#### 减轻手动负载

<!-- English original
<a id="ref-idm45637754583704"></a>After looking at data of how our backend engineers worked and where they were most often blocked, we decided to focus on removing those blockers wherever possible. It was time to bring back the small startup collaboration with mutual trust between dev and ops and enable our feature teams to iterate fast while still keeping production reliable.
-->

<a id="ref-idm45637754583704"></a>在查看了我们的后端工程师如何工作以及他们最常被阻止的地方的数据后，我们决定尽可能专注于删除这些阻塞器。是时候恢复开发和运营之间相互信任的小型创业合作了，使我们的功能团队能够快速迭代，同时保持生产可靠。

<!-- English original
One of the first areas to improve was the provisioning of servers. When servers were available in our data centers, we still had to bootstrap the operating system and configure the basic environment. We had some basic automation, but to kick off that process, the backend engineers had to create a ticket for the ops team, specifying which data center they needed, how many servers, and for what service. The goalie would then pick this up and use our set of duct-taped databases and command-line tools to kick off the provisioning process. After about 40 minutes of automated tasks, the servers were often ready for backend developers.
-->

第一个需要改进的领域是提供服务器。当服务器在我们的数据中心可用时，我们仍然必须引导操作系统并配置基本环境。我们有一些基本的自动化，但为了启动这个过程，后端工程师必须为 OPS 团队创建一张票证，指定他们需要哪个数据中心、多少服务器以及提供什么服务。然后，守门员会拿起它并使用我们的一套胶带数据库和命令行工具来启动供应过程。经过大约 40 分钟的自动化任务后，服务器通常已为后端开发人员做好准备。

<!-- English original
Our first attempt at improving this process was a tool called provgun, short for “provisioning gun.” Instead of sending tickets to the ops team or hunting down an operations person, teams could now open a JIRA ticket to kick off the provisioning themselves. After a while, a cronjob would scan those open tickets and automatically kick off all the steps we previously did manually and then report back to the ticket when servers were successfully provisioned.
-->

我们第一次尝试改进这个过程是一个名为 Provgun 的工具，它是“配置枪支”的简称。团队现在可以打开 Jira 门票来启动预配置，而不是向 OPS 团队发送门票或追捕操作人员。一段时间后，cronjob 将扫描这些打开的票证并自动启动我们之前手动执行的所有步骤，然后在成功配置服务器时向票证报告。

<!-- English original
This freed up time for the ops team to focus on other things like working on the next iteration of this system: a custom web interface with hardware configurability and available stock exposed. This web interface would show the queue of outstanding requests, the locality of servers, rack diversity, and the current stock of available servers in every cage of the data centers, giving developers more choice and a better understanding of how we built our hardware ecosystem.
-->

这为 OPS 团队专注于其他事情（例如该系统的下一次迭代）腾出时间：具有硬件可配置性和可用库存的自定义 Web 界面。这个 Web 界面将显示未完成请求的队列、服务器的位置、机架多样性以及每个数据中心笼子中可用服务器的库存，让开发人员有更多的选择，并更好地了解我们如何构建硬件生态系统。

<!-- English original
<a id="ref-idm45637754586264"></a>The next thing that was tackled was the DNS infrastructure. At the time, DNS records for servers were manually added and deployed by the ops team. The first thing the ops team did was to use a CMDB as the source of truth for determining what server records should be automatically added to the zone files. This helped reduce the number of mistakes made, like forgetting to add the trailing dot. When enough confidence was built that these zone files were accurate, they were automatically deployed to the authoritative DNS servers. This, again, freed up much of our time, and developer satisfaction increased.
-->

<a id="ref-idm45637754586264"></a>接下来要解决的是 DNS 基础设施。当时，服务器的 DNS 记录由 OPS 团队手动添加和部署。Ops 团队做的第一件事是使用 CMDB 作为确定哪些服务器记录应自动添加到区域文件的真实源泉。这有助于减少所犯的错误数量，例如忘记添加尾随点。当这些区域文件的准确度建立了足够的信心时，它们会自动部署到权威的 DNS 服务器上。这再次释放了我们的大部分时间，并且开发人员的满意度增加了。

<!-- English original
Services in our backend discover one another using DNS SRV records. These, plus any user-friendly CNAMEs, had to be manually added to the zone files—a tedious and error-prone task that still required an operations engineer to review and deploy the changes.
-->

我们后端的服务使用 DNS SRV 记录相互发现。这些，加上任何用户友好的 CNAME，必须手动添加到区域文件中——这是一项乏味且容易出错的任务，仍然需要运营工程师审查和部署更改。

<!-- English original
To remove this bottleneck, we considered ways in which we could automate the review and deploy process. [A basic testing framework](https://github.com/spotify/rspec-dns) was introduced in which one could express things that would be looked for in a review, such as “is the playlist service discoverable in our data center?” We also created a bot that allowed anyone to merge a change as long as the tests passed and it had been peer reviewed.
-->

为了消除这个瓶颈，我们考虑了如何自动化审查和部署过程。[引入了一种基本测试框架](https://github.com/spotify/rspec-dns)，在该框架中，人们可以表达在评论中寻找的内容，例如“在我们的数据中心可以发现播放列表服务吗？” 我们还创建了一个机器人，只要测试通过并且已经过同行评审，任何人都可以合并更改。

<!-- English original
This was a scary addition: a simple change in one file could impact an entire data center. There were some initial incidents in which a bad push by a team took down much more than expected. But our backend developers quickly learned about the power and responsibilities that came with these changes; soon the number of mistakes dropped to almost zero. Again, this reduced the time they had to wait for the ops team from days to minutes.
-->

这是一个可怕的补充：一个文件中的一个简单更改可能会影响整个数据中心。最初的一些事件是，一个团队的糟糕推动比预期的要多得多。但是我们的后端开发人员很快了解了这些变化带来的力量和责任；很快，错误的数量几乎下降到了零。同样，这将他们不得不等待 OPS 团队的时间从几天减少到几分钟。

<!-- English original
After the success with DNS and server provisioning, the next piece of the puzzle was Puppet, the configuration management system that installed all the software on our servers and deployed our applications. The ops team had long before accepted patches to Puppet but reviewed every commit before merging anything. For larger commits or complex systems, this meant that they could be stuck in review limbo for days until someone found enough time to review it.
-->

在 DNS 和服务器配置成功之后，下一块拼图是 Puppet，即配置管理系统，它在我们的服务器上安装了所有软件并部署了我们的应用程序。Ops 团队早在接受 Puppet 的补丁之前就已经审查了每个提交，然后才合并任何内容。对于较大的提交或复杂的系统，这意味着它们可能会被困在审查难题中数天，直到有人找到足够的时间对其进行审查。

<!-- English original
We tried the approach taken with DNS: merging your own change as long as your patch had a positive review from someone else. For the first few weeks, we were all pretty anxious and monitored almost every commit that was merged. We soon found that we had little reason to. Giving backend developers a feedback cycle—of making a change, merge, deploy, find problem, and go back and do it all over again—gave them that much more insight into many common problems we had and overall led to improved code quality and fewer mistakes.
-->

我们尝试了使用 DNS 采取的方法：只要您的补丁有其他人的正面评价，就合并您自己的更改。在最初的几周里，我们都非常焦虑，几乎监控了所有被合并的提交。我们很快发现我们没有理由这样做。为后端开发人员提供一个反馈周期——进行更改、合并、部署、发现问题，然后回头再做一遍——让他们更深入地了解我们遇到的许多常见问题，并整体提高了代码质量和更少的错误。

<!-- English original
These first few steps in making the teams operationally responsible was a success. They could now get servers, add DNS records for those servers, and deploy configuration and applications to the newly provisioned servers by themselves. Not only did we remove major friction points and idle time for our developers, but the stability of the services increased as a result of this first shift from “build it” to “run it.”
-->

使团队在运营上负责的这些最初的几个步骤是成功的。他们现在可以获取服务器，为这些服务器添加 DNS 记录，并将配置和应用程序自行部署到新配置的服务器。我们不仅为开发人员消除了主要的摩擦点和空闲时间，而且由于第一次从“构建它”到“运行它”的转变，服务的稳定性增加了。

<!-- English original
<a id="ref-building_on_trust"></a>
-->

<a id="ref-building_on_trust"></a>

<!-- English original
### Building on Trust
-->

### 建立在信任的基础上

<!-- English original
<a id="ref-ch07.html16"></a>However, as we removed these “sanity checks” previously done by the ops team, we faced a new problem. Without the guidance of the ops team, the entropy in our backend exploded. Poorly tested services and simple experimentations made it into the production environment, sometimes causing outages and paging our ops on-call engineers who now lacked the required understanding of what was running in production. We needed to figure out how to get the knowledge and operational responsibilities back into one place, paging the right people to troubleshoot an incident.
-->

<a id="ref-ch07.html16"></a>然而，当我们删除了 OPS 团队之前完成的这些“理智检查”时，我们面临着一个新问题。在没有运营团队的指导下，我们后端的熵爆炸了。测试不良的服务和简单的实验使它进入生产环境，有时会导致中断和寻呼我们的 Ops 值班工程师，他们现在对生产中的运行缺乏必要的了解。我们需要弄清楚如何将知识和运营责任重新归还到一个地方，向合适的人发送故障排查事件。

<!-- English original
The traditional ops-owner approach worked well when Spotify was a small organization, but it had complexity and scalability issues, both technical and organizational. It became impossible to rely on a single or a pair of systems owners to figure them all out. We also realized that acting as a gatekeeper to operations meant we kept a monopoly on operational learning opportunities.
-->

当 Spotify 是一个小型组织时，传统的 Ops-Owner 方法运行良好，但它存在技术和组织的复杂性和可扩展性问题。依靠单个或一对系统所有者来解决它们变得不可能。我们还意识到，作为运营的看门人意味着我们垄断了运营学习机会。

<!-- English original
Handing this responsibility over to the backend teams seemed like the logical next step. The next question was how to proceed. We needed to actively engage the teams and figure out a way forward with the rest of the tech organization.
-->

将这一责任交给后端团队似乎是合乎逻辑的下一步。下一个问题是如何进行。我们需要积极参与团队，并与技术组织的其他成员一起寻找前进的方向。

<!-- English original
<a id="ref-idm45637754557144"></a>We started rolling out a new way of working—dubbed Ops-in-Squads—which in essence included everything needed to hand over on-call and operational responsibility for services to the teams that developed them. We needed to write tooling to do many of the things that were done by hand before; we needed better documentation and training so that developers would be able to troubleshoot production issues; and we needed buy-in from developers to drive this change.
-->

<a id="ref-idm45637754557144"></a>我们开始推出一种新的工作方式——被称为 Squads 的 Ops-in-Squads——这实质上包括了将值班交付给开发人员的服务和运营责任所需的一切。我们需要编写工具来完成以前手工完成的许多事情；我们需要更好的文档和培训，以便开发人员能够解决生产问题；我们需要开发人员的支持来推动这一变化。

<!-- English original
[A guild](https://labs.spotify.com/2014/03/27/spotify-engineering-culture-part-1/) created for developers and ops-people to share knowledge among everyone and open a bidirectional communication channel helped define some key things we needed:
-->

[一个为开发人员和运营人员创建的公会](https://labs.spotify.com/2014/03/27/spotify-engineering-culture-part-1/)，用于在每个人之间共享知识，并打开双向沟通渠道，帮助定义了我们需要的一些关键事项：

<!-- English original
- A standardized way of defining Service-Level Agreement (SLAs; we did not use the Service-Level Indicator \[SLI\]/Service-Level Objectives \[SLO\] concepts back then)
- A how-to crash course on being on call, handling incidents, performing root-cause analysis, and holding postmortems
- Guidance on capacity planning
- Best practices for setting up monitoring and alerting as well as instruction on interpreting monitoring data
- Training in troubleshooting, system interactions, and infrastructure tooling
-->

- 定义服务等级协议的标准化方法（SLA；我们当时没有使用服务级别指示器 \[SLI\]/服务等级目标 \[SLO\] 概念）
- 关于值班、处理事件、执行根本原因分析和持有事后复盘的 How-To Crash 课程
- 容量规划指南
- 设置监控和告警以及解释监控数据的说明的最佳做法
- 故障排查、系统交互和基础设施工具方面的培训

<!-- English original
Handing all of this responsibility over to the teams would of course be a big undertaking over a long period of time, and the infrastructure team still remained to support and build upon the core platform. We struggled with defining exactly what fell into the core platform; some things were obvious, like networking, monitoring, and provisioning, but other systems were harder to classify. Critical parts of our infrastructure, like the user login service, the playlist system, or the song encryption key system, needed to be evaluated: are they core infrastructure, or should they be handled like any other backend system?
-->

在很长一段时间内，将所有这些责任交给团队当然是一项艰巨的任务，基础设施团队仍然继续支持和构建核心平台。我们在努力定义属于核心平台的东西时苦苦挣扎。有些事情很明显，比如网络、监控和配置，但其他系统更难分类。我们基础设施的关键部分，如用户登录服务、播放列表系统或歌曲加密密钥系统，需要进行评估：它们是核心基础设施，还是应该像任何其他后端系统一样被处理？

<!-- English original
We wanted to make a deal: we remove gatekeeping and friction points in exchange for shifting operational responsibilities into feature teams. If a team needs to deploy a change on a Friday, it shouldn’t be prevented from doing so. We assumed that the knowledge for operating services is held closest to where it is developed.
-->

我们想达成协议：我们删除把关和摩擦点，以换取将运营职责转移到功能团队中。如果一个团队需要在星期五部署更改，则不应阻止它这样做。我们假设运营服务的知识与开发的地方最接近。

<!-- English original
This was not met with cheers and optimism from everyone in the organization; there were concerns about negatively impacting feature teams’ speed of iteration. How would teams have sufficient bandwidth to deliver on features and growth if they also handled the maintenance and operational duties of their systems? The teams consisted of developers, not SREs; how much of their time would they have to devote to learning and practicing operations? Preparation, process, and tooling would be essential to convince people to take on this responsibility.
-->

这没有得到组织中每个人的欢呼和乐观情绪。有人担心要素团队的迭代速度会产生负面影响。如果团队还处理其系统的维护和运营职责，他们将如何拥有足够的带宽来实现功能和增长？团队由开发人员组成，而不是 SRE；他们需要花费多少时间来学习和练习操作？准备、过程和工具对于说服人们承担这一责任至关重要。

<!-- English original
We continued investing heavily in picking blessed tooling, writing and promoting frameworks, and writing documentation to help make the transition as smooth as possible for most teams.<a id="ref-idm45637754551336"></a>
-->

我们继续在挑选有福的工具、编写和推广框架以及编写文档方面投入大量资金，以帮助大多数团队尽可能顺利地过渡。<a id="ref-idm45637754551336"></a>

<!-- English original
<a id="ref-driving_the_paradigm_shift"></a>
-->

<a id="ref-driving_the_paradigm_shift"></a>

<!-- English original
### Driving the Paradigm Shift
-->

### 推动范式转变

<!-- English original
> <em><a id="ref-idm45637754554488"></a>We aim to make mistakes faster than anyone else.</em>
>
> Daniel Ek, Spotify founder and CEO
-->

> <em><a id="ref-idm45637754554488"></a>我们的目标是比任何人更快地犯错误。</em>
>
> Spotify 创始人兼首席执行官 Daniel Ek

<!-- English original
<a id="ref-idm45637754552888"></a>To reach all the teams with the information and tools needed, we took several different approaches. We held presentations for developers, discussing how the systems in our backend fit together and how to use the shared infrastructure. Our principal architect internally held postmortems for dozens of developers, walking them through a large incident that had resulted from a cascading failure. We made it easier for teams to find documentation and ownership for infrastructure systems by having a central entry point. We developed an Ops-in-Squads handbook that became the standard document to which to point new developers. It contained most of the information that teams needed to get started; pointers on things to do; where to read more; and checklists of processes, technical features, or processes to implement. We embedded in backend teams for short periods to transition the host team to being on-call for their services; helped teach operations; and worked directly with improving the systems, deployment procedures, on call handbooks, and so on for teams that requested or needed it. Again, we made a deal: we’ll work with the team for a few sprints and “clean house” before handing over the on-call responsibilities to them.
-->

<a id="ref-idm45637754552888"></a>为了向所有团队提供所需的信息和工具，我们采取了几种不同的方法。我们为开发人员举办了演示，讨论了我们后端的系统如何组合在一起以及如何使用共享基础设施。我们的首席架构师在内部为数十名开发人员举办了事后复盘，引导他们经历了一场因级联故障而导致的大型事件。我们通过具有中央切入点使团队更容易找到基础设施系统的文档和所有权。我们开发了一个 Ops-in-Squads 手册，成为指向新开发人员的标准文档。它包含团队入门所需的大部分信息；关于要做的事情的指针；在哪里阅读更多；以及要实施的流程、技术特征或流程的清单。我们在短时间内嵌入后端团队，将主持团队过渡到值班以获取他们的服务；帮助教授运营；并直接与需要或需要它的团队一起改进系统、部署程序、值班手册等。同样，我们达成了一项协议：我们将与团队合作进行一些冲刺和“清洁屋”，然后将值班责任交给他们。

<!-- English original
In 2014, this approach—embedding engineers in teams—was expanded into an Ops-in-Squads tour where some parts of our operations team went week by week to different teams, engaging with their daily work and trying to help them on anything with which they struggled.
-->

2014 年，这种方法——嵌入团队中的工程师——被扩展到 Ops-in-Squads 巡回演唱会，我们的运营团队的某些部分每周都去不同的团队，参与他们的日常工作，并试图帮助他们解决任何困难。

<!-- English original
During these embeds, we reviewed the architecture of the host teams and looked at alerting and monitoring, helping to improve these when needed. We also discussed how to do on-call and shared best practices around schedule rotation, how to escalate problems, and how to hold postmortems. Postmortems, in particular, had a reputation of being time-sink ceremonies. Teams that had a lot of incidents often skipped postmortems because the work to establish timelines, find root causes, and define remediations for 10 or 20 incidents per week seemed like too much overhead. Finding different ways of approaching postmortems proved useful in these cases, like clustering incidents after a theme, or doing short postmortems for multiple incidents at once. Often many incidents had similar root causes; exact timelines weren’t as important as identifying the top remediations that would reduce the likelihood of that type of incident by 90% in the future. Throughout this shift, we retained the principle of <em>blameless</em> postmortems, emphasizing the importance of learning from our mistakes, and ensuring that no one was thrown under the bus.
-->

在这些嵌入中，我们回顾了主机团队的架构，并查看了告警和监控，帮助在需要时进行改进。我们还讨论了如何在日程轮换、如何升级问题以及如何保持事后复盘方面进行值班和共享最佳实践。尤其是事后复盘以计时赛仪式而闻名。有很多事件的团队经常跳过事后复盘，因为建立时间表、找到根本原因和定义每周 10 或 20 起事件的补救措施的工作似乎过多的开销。在这些情况下，找到接近事后复盘的不同方法被证明是有用的，例如在一个主题之后聚类事件，或者同时为多个事件做简短的事后复盘。许多事件通常具有相似的根本原因；确切的时间表不如确定将来将此类事件发生的可能性降低 90% 的顶级补救措施那么重要。在整个转变过程中，我们保留了 <em>无责</em> 事后复盘的原则，强调从错误中吸取教训的重要性，并确保没有人被扔到公共汽车下。

<!-- English original
<a id="ref-key_learnings-id00012"></a>
-->

<a id="ref-key_learnings-id00012"></a>

<!-- English original
### Key Learnings
-->

### 关键学习

<!-- English original
Some of our key learnings from this period were:
-->

这一时期我们的一些关键学习是：

<!-- English original
- Strive to automate <em>everything</em>. Removing manual steps, friction, and blockers improves your ability to iterate on product.
- Ensure that self-service operational tooling has adequate protection and safety nets in place.
- Teaching ops through collaboration is vital to making ops “default” in the organization.<a id="ref-idm45637754537352"></a><a id="ref-idm45637754538280"></a>
-->

- 力求自动化<em>一切</em>。移除手动步骤、摩擦和阻滞剂可提高您迭代产品的能力。
- 确保自助式操作工具有足够的保护和安全网。
- 通过协作教授行动对于使组织在组织中“默认”至关重要。<a id="ref-idm45637754537352"></a><a id="ref-idm45637754538280"></a>

<!-- English original
<a id="ref-autonomy_versus_consistency_2015en_dash20"></a>
-->

<a id="ref-autonomy_versus_consistency_2015en_dash20"></a>

<!-- English original
## Autonomy Versus Consistency: 2015–2017
-->

## 自主性与一致性：2015-2017

<!-- English original
> <a id="ref-idm45637754534136"></a>
>
> - <a id="ref-ch07.html17"></a><a id="ref-ch07.html18"></a>&lt;100 ops engineers
> - &lt;200 backend engineers
> - 4 data centers
> - 120 services
> - Multiple cloud providers
-->

> <a id="ref-idm45637754534136"></a>
>
> - <a id="ref-ch07.html17"></a><a id="ref-ch07.html18"></a>&lt;100 个操作工程师
> - &lt;200 名后端工程师
> - 4 个数据中心
> - 120 服务
> - 多个云提供商

<!-- English original
<a id="ref-prelude-id00013"></a>
-->

<a id="ref-prelude-id00013"></a>

<!-- English original
### Prelude
-->

### 序幕

<!-- English original
In this section we’ll talk a bit about how we tried to balance autonomy for squads with consistency in the tech stack:
-->

在本节中，我们将讨论如何尝试平衡技术堆栈中具有一致性的小队的自主性：

<!-- English original
**<dfn>Iterating over failure</dfn>**
-->

**<dfn>迭代失败</dfn>**

<!-- English original
Our first approach at introducing consistency in the technology stack caused unintentional further fragmentation. Although we continued to reiterate and address these newly exposed concerns, we found ourselves blocking teams once again.
-->

我们在技术堆栈中引入一致性的第一种方法会导致无意中的进一步碎片化。尽管我们继续重申和解决这些新暴露的担忧，但我们发现自己再次阻止了团队。

<!-- English original
**<dfn>Core engineering values</dfn>**
-->

**<dfn>核心工程价值</dfn>**

<!-- English original
Focusing on unblocking feature teams allowed us to maintain squad independence and freedom while introducing much-needed infrastructure consistency.
-->

专注于解锁功能团队使我们能够在引入急需的基础设施一致性的同时保持小队的独立性和自由度。

<!-- English original
In moving forward with the Ops-in-Squads model, we shifted our focus to standardizing our technology stack. With this decentralized operations model, we needed to reduce the cost of operations for teams by providing consistency across our infrastructure. High entropy meant expensive context switches and unnecessary overhead. However, striking a balance between consistency and our penchant for autonomy took thoughtfulness and foresight.
-->

在使用 Squads 模型的过程中，我们将重点转移到标准化我们的技术堆栈上。借助这种去中心化运营模式，我们需要通过在基础设施中提供一致性来降低团队的运营成本。高熵意味着昂贵的上下文切换和不必要的开销。然而，在一致性和我们对自主的倾向之间取得平衡需要深思熟虑和远见。

<!-- English original
Bringing uniformity to Spotify’s stack came in a few forms. Although teams were now in charge of operating their services, we needed to get out of their way by building abstraction layers in the right places. The first levels of abstraction layers were tools for ourselves, iterating on our early successes of removing friction points with provgun and DNS. Out of this work came a number of tools: [moob](https://github.com/spotify/moob), for out-of-band management of hardware; neep, a job dispatcher to install, recycle, and restart hardware; and zonextgen, a batch job to create DNS records for all servers in use, to name a few.
-->

为 Spotify 的堆栈带来统一性有几种形式。尽管团队现在负责运营他们的服务，但我们需要通过在正确的地方构建抽象层来摆脱他们的范围。第一层抽象层是我们自己的工具，迭代了我们早期使用 Provgun 和 DNS 消除摩擦点的成功。这项工作产生了许多工具：[moob](https://github.com/spotify/moob)，用于硬件的带外管理；NEEP，用于安装、回收和重新启动硬件的作业调度程序；和 ZoneXtGen，一个批处理作业，用于为所有正在使用的服务器创建 DNS 记录，仅举几例。

<!-- English original
Building off of the earlier legwork, in 2015 through 2016 we concentrated on creating and iterating on self-service tooling and products for feature developers around capacity management, Dockerized deployments, monitoring, and SLA definitions. No longer did developers need to plan capacity with spreadsheets or deploy via SSH’ing into servers to do an apt-get install. A few simple clicks of a button and squads got the capacity they needed with their service deployed.
-->

基于早期的工作，在 2015 年至 2016 年的基础上，我们专注于为功能开发人员创建和迭代自助服务工具和产品，围绕容量管理、Dockerized 部署、监控和 SLA 定义。开发人员不再需要使用电子表格来规划容量或通过 SSH 部署到服务器中进行 apt-get 安装。只需单击几个按钮，小队就可以在部署服务时获得所需的容量。

<!-- English original
<a id="ref-idm45637754514760"></a>We established a blessed stack in 2015, one that is explicitly supported and maintained by the infrastructure team, that became the “Golden Path” for how a backend service is developed, deployed, and monitored at Spotify. We began using the term Golden Path to describe a series of steps that was supported, maintained, and optimized by our infrastructure team. Instead of dictating a “blessed stack” as a mandatory solution, we wanted to make the Golden Path so easy to use that there was almost no reason to use anything else.
-->

<a id="ref-idm45637754514760"></a>我们在 2015 年建立了一个有福的堆栈，该堆栈得到了基础设施团队的明确支持和维护，成为 Spotify 开发、部署和监控后端服务的“黄金之路”。我们开始使用“黄金之路”一词来描述由我们的基础设施团队支持、维护和优化的一系列步骤。我们不想将“祝福堆栈”作为强制性解决方案，而是希望使 Golden Path 变得如此易于使用，以至于几乎没有理由使用其他任何东西。

<!-- English original
The Golden Path consisted of step-by-step guide for our developers. It included how to set up their environment; create a simple, Dockerized service; manage secrets; add storage; prepare for on-call; and, finally, properly deprecate a service. We built [Apollo](https://github.com/spotify/apollo), our Java microservice framework, which would give a developer many features for free, like metrics instrumentation, logging, and service discovery. [Heroic](https://github.com/spotify/heroic) and Alien, our time series database (TSDB) and frontend, allowed engineers to create prepackaged dashboards and alerts of their instrumented-by-default Apollo services. Pairing with [Helios](https://github.com/spotify/helios) then provided a supported way to roll out Docker deployments in a controlled manner with zero downtime.
-->

黄金之路由我们开发人员的分步指南组成。它包括如何设置环境；创建简单的 Dockerized 服务；管理秘密；添加存储；准备接听电话；最后，正确弃用服务。我们构建了 [Apollo](https://github.com/spotify/apollo)，这是我们的 Java 微服务框架，它将为开发人员提供许多免费的功能，例如 Metrics Instrumentation、Logging 和 Service Discovery。[Heroic](https://github.com/spotify/heroic) 和我们的时间序列数据库 (TSDB) 和前端 Alien 允许工程师创建预先打包的仪表板和其默认的 Apollo 服务的告警。然后，与 [Helios](https://github.com/spotify/helios) 配对提供了一种受支持的方式，可以以受控方式推出 Docker 部署，停机时间为零。

<!-- English original
<a id="ref-benefits_ch07"></a>
-->

<a id="ref-benefits_ch07"></a>

<!-- English original
### Benefits
-->

### 好处

<!-- English original
<a id="ref-idm45637754517240"></a>Squads were now able to focus even more on building features because operational tasks were continuously being minimized. But developer speed was not the only benefit to improving the consistency within our infrastructure. It allowed our migration from our physical data centers to Google Cloud Platform to be fairly seamless. Most of the work happened behind the scenes from the developer point of view. Creating capacity in Google Cloud Platform was no different than on bare metal. Neither was deploying or monitoring a service. From the developer point of view, moving to a new squad or doing a temporary embed became frictionless, given a consistent set of tools to work with.
-->

<a id="ref-idm45637754517240"></a>小队现在能够更加专注于构建功能，因为操作任务不断被最小化。但开发人员的速度并不是提高我们基础设施内的一致性的唯一好处。它允许我们从物理数据中心迁移到 Google Cloud Platform 是相当无缝的。从开发人员的角度来看，大部分工作都发生在幕后。在 Google Cloud Platform 中创建容量与裸机没有什么不同。也没有部署或监控服务。从开发人员的角度来看，搬到新的小队或做一个临时嵌入变得无摩擦，考虑到一套一致的工具可以使用。

<!-- English original
Another benefit to a consistent, blessed stack is that it prevents us from falling into potential traps of trendy technologies that come and go. We also have insights and understanding about what engineers are using, informing us how to improve our products. There is less operational complexity and fragmentation, which can be a nightmare during incidents. We’re able to prescribe best practices for operating a service, and provide ongoing support. As an infrastructure team, we decided to have fewer responsibilities, but strived to handle them well.
-->

一致、有福的堆栈的另一个好处是它可以防止我们陷入来来去去的时尚技术的潜在陷阱。我们还对工程师使用的内容有见解和理解，告知我们如何改进我们的产品。操作复杂性和碎片化较少，这可能是事件中的噩梦。我们能够规定运营服务的最佳实践，并提供持续的支持。作为一个基础设施团队，我们决定减少责任，但努力把它们做好。

<!-- English original
<a id="ref-trade-offs"></a>
-->

<a id="ref-trade-offs"></a>

<!-- English original
### Trade-Offs
-->

### 权衡

<!-- English original
<a id="ref-idm45637754512024"></a>It was not all easy sailing, though. Standardizing a technology stack still had its drawbacks. Too restrictive, and we risk losing squad autonomy and experimentation, hindering development when not all use cases are addressed. We defined the Golden Path to be an Apollo service, but hadn’t yet provided explicit support for the legacy and internal Python services, frontend applications, or data pipelines and analytics. We provided the ability to easily create and destroy capacity, but we didn’t yet generally support autoscaling. These unaddressed use cases indirectly contributed to the fragmentation that we were confronting as some teams created their own bespoke tools for workarounds.
-->

<a id="ref-idm45637754512024"></a>不过，这并不容易航行。标准化技术堆栈仍然有其缺点。限制性太强，我们有可能失去小队的自主权和实验性，当并非所有用例都得到解决时会阻碍发展。我们将 Golden Path 定义为 Apollo 服务，但尚未为传统和内部 Python 服务、前端应用程序或数据管道和分析提供明确的支持。我们提供了轻松创建和破坏容量的能力，但我们还不支持自动扩展。这些未解决的用例间接导致了我们所面临的碎片化，因为一些团队创建了他们自己的定制工具来解决变通问题。

<!-- English original
In some cases, supported tools were not used. JetBrain’s TeamCity used to be the only Continuous Integration (CI) system used. It became too cumbersome for backend service developers, so squads spun up their own Jenkins instances. As evidence of team autonomy and experimentation, the use of Jenkins spread so quickly among squads that it soon became the de facto backend service CI tool. It made sense with the Ops-in-Squads model we adopted, except that teams lacked good habits to maintain their own Jenkins setup, leaving them out of date, vulnerable, and inadequately secured. It forced us to rethink our build pipeline support, where we ultimately developed an explicitly supported managed Jenkins service. Similarly, we found developers were not maintaining their Cassandra clusters, despite tools provided by our team. Fearing potential data loss and realizing maintenance was too much overhead for a feature team, we brought this, too, back into our operational ownership by offering a managed Cassandra service and related support.
-->

在某些情况下，未使用支持的工具。JetBrain 的 TeamCity 曾经是唯一使用的持续集成 (CI) 系统。对于后端服务开发人员来说，这变得太麻烦了，因此 Squad 创建了他们自己的 Jenkins 实例。作为团队自主和实验的证据，Jenkins 的使用在小队中传播得如此之快，以至于它很快成为了事实上的后端服务 CI 工具。我们采用的 Ops-Squads 模型是有道理的，除了团队缺乏保持自己的 Jenkins 设置的良好习惯，使他们远离过时、脆弱且不充分。它迫使我们重新思考我们的构建管道支持，我们最终开发了一个明确支持的托管 Jenkins 服务。同样，我们发现开发人员没有维护他们的 Cassandra 集群，尽管我们的团队提供了工具。担心潜在的数据丢失和实现维护对于功能团队来说是太多的开销，我们也通过提供托管的 Cassandra 服务和相关支持将其带回了我们的运营所有权。

<!-- English original
Even though we had many self-service tools to unblock feature teams, the IO tribe still got in the way. In 2017, our focus shifted again to strengthening our overall infrastructure by prioritizing ephemerality, security, and reliability. We built tools for initiating controlled rolling reboots of our entire fleet, which encouraged developers to write resilient services. We automated regional failover exercises, bringing to light inconsistencies that teams have in their services’ capacity across regions. As we make progress in taking advantage of products and services that Google Cloud Platform offers, teams are now needing to take time away from feature development to, for instance, migrate to a new cloud-native storage solution such as Bigtable but reap the benefits when they no longer need to maintain any infrastructure.
-->

尽管我们有许多自助服务工具来解锁功能团队，但 IO 部落仍然阻碍了它。2017 年，我们的重点再次转移到通过优先考虑短暂性、安全性和可靠性来加强我们的整体基础设施。我们构建了用于启动整个车队受控滚动重新启动的工具，这鼓励开发人员编写弹性服务。我们自动进行区域故障转移练习，揭示了团队在其跨地区的服务能力中的不一致之处。随着我们在利用 Google Cloud Platform 提供的产品和服务方面取得进展，团队现在需要从功能开发到迁移到新的云原生存储解决方案（如 Bigtable），但在不再需要维护任何基础设施时获得好处。

<!-- English original
Although we succeeded in shifting to the Ops-in-Squads model and struck a balance between autonomy and consistency, we are now focusing on removing friction from operations—but we still have a long road ahead.
-->

尽管我们成功地转向了 Ops-in-Squads 模型并在自主和一致性之间取得了平衡，但我们现在专注于消除运营中的摩擦——但我们仍有很长的路要走。

<!-- English original
<a id="ref-key_learnings-id00014"></a>
-->

<a id="ref-key_learnings-id00014"></a>

<!-- English original
### Key Learnings
-->

### 关键学习

<!-- English original
Some of our key learnings from this period were:
-->

这一时期我们的一些关键学习是：

<!-- English original
- Golden paths provide a low-friction way of getting from code to production fast.
- Support one blessed stack and support it well.
- Giving clear incentives is essential for a blessed stack adoption (e.g., operational monitoring, continuous deployment pipelines).<a id="ref-idm45637754497912"></a><a id="ref-idm45637754490664"></a>
-->

- 黄金路径提供了一种从代码到生产快速的低摩擦方式。
- 支持一堆祝福的堆栈并很好地支持它。
- 提供明确的激励措施对于采用祝福的堆栈（例如，运营监控、持续部署管道）至关重要。<a id="ref-idm45637754497912"></a><a id="ref-idm45637754490664"></a>

<!-- English original
<a id="ref-future_speed_at_scalecomma_safely"></a>
-->

<a id="ref-future_speed_at_scalecomma_safely"></a>

<!-- English original
## The Future: Speed at Scale, Safely
-->

## 未来：大规模、安全的速度

<!-- English original
<a id="ref-ch07.html19"></a>When thinking about the future, we can imagine a landscape where the operational burden for feature teams has been <em>safely</em> reduced to nearly zero. The infrastructure supports continuous deployment and rapid experimentation across hundreds of teams, and there is little to no cost for the majority of developers in operating their services at scale. This is the dream, but we’re not fully there yet.
-->

<a id="ref-ch07.html19"></a>在考虑未来时，我们可以想象要素团队的运营负担已安全 <em>安全地</em> 减少到几乎为零的情况。基础设施支持数百个团队的持续部署和快速实验，大多数开发人员在大规模运营服务方面几乎没有成本。这是梦想，但我们还没有完全实现。

<!-- English original
There are a number of technology shifts being made as part of this zero ops dream. The first part of this strategy for us is the migration to the cloud. Instead of spending time on tasks that don’t give us a competitive advantage, like data center management and hardware configuration, we can shift that problem to cloud providers and benefit from their economies of scale.
-->

作为这个零运营梦想的一部分，有许多技术转变正在进行中。该策略的第一部分是向云迁移。我们可以将这个问题转移到云提供商并从其规模经济中受益，而不是将时间花在那些没有给我们竞争优势的任务上，比如数据中心管理和硬件配置。

<!-- English original
The second part is around adopting cloud primitives, shifting from bespoke solutions to open source products with vibrant communities. An example of this is our planned move from our homegrown container orchestration system, Helios, to a managed Kubernetes services (Google Kubernetes Engine). In adopting Kubernetes instead of further investing in our own container orchestration system, we can benefit from the many contributions of the open source community. Making these shifts allows the ops teams to focus on higher-level problems facing the organization, thereby delivering more value.
-->

第二部分是采用云原语，从定制解决方案转变为具有充满活力的社区的开源产品。这方面的一个例子是我们计划从我们的本土容器编排系统 Helios 转移到托管 Kubernetes 服务（Google Kubernetes 引擎）。在采用 Kubernetes 而不是进一步投资我们自己的容器编排系统时，我们可以从开源社区的许多贡献中受益。做出这些转变使 OPS 团队能够专注于组织面临的更高层次的问题，从而提供更多价值。

<!-- English original
Even with the abstractions of the cloud, ops teams still own the uptime of the platform. <a id="ref-idm45637754481752"></a>Toward this end, we are adopting a mantra, <em>speed at scale, safely,</em> or s<sup>3</sup> for short. We want to enable Spotify to iterate as fast as possible but to do so in a way that is reliable and secure. Our move to the cloud is consistent with this message, but as infrastructure and operations engineers, we also face a more nuanced problem space. Initially, services, data centers, network, and hardware were all architected, provisioned, and managed by us; we understood the intricacies of operating and supporting these systems. With the cloud and, moreover, our ever-increasing scale, we need better insights, automation, and communication channels to ensure that we can meet our internal availability SLO of 99.95%. Therefore, we’ve invested in reliability as a product, which includes domains ranging from chaos engineering to black-box monitoring of services.
-->

即使有了云的抽象，OPS 团队仍然拥有平台的正常运行时间。<a id="ref-idm45637754481752"></a>为此，我们采用了口头禅，<em>速度，安全，简称</em>或 S<sup>3</sup>。我们希望使 Spotify 能够尽快迭代，但以可靠和安全的方式进行迭代。我们向云端迁移与此信息一致，但作为基础设施和运营工程师，我们也面临着更细微的问题空间。最初，服务、数据中心、网络和硬件都是由我们架构、配置和管理的；我们了解操作和支持这些系统的复杂性。随着云以及我们不断扩大的规模，我们需要更好的洞察力、自动化和沟通渠道，以确保我们能够满足 99.95% 的内部可用性 SLO。因此，我们将可靠性作为产品进行了投资，其中包括从混沌工程到服务的黑盒监控等领域。

<!-- English original
Another part of the challenge of <em>speed at scale, safely</em> involves how we guide feature teams through the myriad technology product offerings. We can’t serve as roadblocks to innovation, but we also need to ensure the reliability of the platform, which means we need to guarantee consistency in those cases for which reliability is a core concern. This involves building the right tooling, conformity engineering, a robust developer platform that engineers use to find the right product for their needs, and a concerted teaching and advocacy effort.
-->

<em>速度的另一部分，安全</em> 涉及我们如何通过无数的技术产品引导功能团队。我们不能作为创新的障碍，但我们还需要确保平台的可靠性，这意味着我们需要在可靠性是核心问题的情况下保证一致性。这涉及构建正确的工具、合格工程、工程师用来找到适合他们需求的合适产品的强大开发平台，以及协同的教学和宣传工作。

<!-- English original
Toward this end, we will also need to reevaluate our Ops-in-Squads model. Although this structure has served us well, we’ll need to consider how we can further reduce the operational burden that feature squads face today. In the few years since this change was put in place, we have grown and learned as a company, and the same metrics for success that applied in the past might not be as applicable in the future. We don’t know exactly what this will look like, but we know that we’ll be agile and continue to experiment to find the best solution. For example, consider our incident management process. A team’s on-call engineer will triage incidents affecting its services and, if needed, escalate to the IMOC for assistance with overall incident coordination and communication during high-impact situations. Although the IMOC structure has been an important mechanism to quickly swarm on high-impact issues, with our increasing workforce spread across the globe, it’s not always well understood when to page IMOC and, more generally, how to handle team on-call. In such cases, we will need to improve our teaching of operational best practices throughout the organization, and how we do so—how we advocate for operational quality— might require adjustments to our original thinking behind Ops-in-Squads.
-->

为此，我们还需要重新评估我们的 Ops-in-Squads 模型。尽管这种结构对我们很有帮助，但我们需要考虑如何进一步减轻特色小队今天面临的运营负担。自从这一变革到位以来的几年里，我们作为一家公司成长和学习了，过去应用的成功指标可能不适用于未来。我们并不确切知道这会是什么样子，但我们知道我们将保持敏捷并继续尝试以找到最佳解决方案。例如，考虑我们的事件管理流程。团队的值班工程师将对影响其服务的事件进行分类，并在需要时向 IMOC 升级，以在高影响情况下提供整体事件协调和沟通方面的帮助。尽管 IMOC 结构一直是快速解决高影响问题的重要机制，但随着我们越来越多的员工队伍在全球范围内分布，它并不总是很容易理解何时分页 iMoc，更一般地说，如何处理值班团队。在这种情况下，我们需要改进整个组织的运营最佳实践的教学，以及我们如何做到这一点——我们如何倡导运营质量——可能需要调整我们对阵地行动背后的原始想法。

<!-- English original
<a id="ref-idm45637754476296"></a>Finally, as the technology landscape changes, so do our site reliability needs. One area that we’re exploring is machine learning. With thousands of virtual machine instances and systems, and more than a hundred cross-functional teams, we might find machine learning an effective way to make sense of an ever-growing, complex ecosystem of microservices. Furthermore, we also have the opportunity to revolutionize what has largely been manual tunables in the past, whether it be “right-sizing” our cloud capacity needs or detecting the next big incident before it occurs; the opportunities here are manifold. We might not only predict incidents, but also mitigate them with self-healing services or by providing automatic failbacks to a trusted state.
-->

<a id="ref-idm45637754476296"></a>最后，随着技术格局的变化，我们网站的可靠性也需要。我们正在探索的一个领域是机器学习。拥有数千个虚拟机实例和系统，以及一百多个跨职能团队，我们可能会发现机器学习是一种有效的方式来理解不断增长的复杂的微服务生态系统。此外，我们还有机会彻底改变过去主要是手动可调谐的，无论是“调整大小”我们的云容量需求，还是在它发生之前检测到下一个重大事件；这里的机会是多方面的。我们不仅可以预测事件，还可以通过自我修复服务或通过向受信任的状态提供自动故障恢复来减轻它们。

<!-- English original
There are other infrastructural trends to consider; for instance, adopting serverless patterns imposes a set of challenges for our service infrastructure, from how we monitor to how we deploy and operate. We also see a shift that’s both organizational and technical; our developers are increasingly working across the landscape of backend, data, mobile, and machine learning systems. To support their end-to-end delivery, we need touchpoints that are seamless across these areas. Reliability can no longer be focused on the robustness of backend-only systems but must also consider the network of data and machine learning engines that provide increasing value to our ecosystem.
-->

还有其他基础设施趋势需要考虑；例如，采用无服务器模式会给我们的服务基础设施带来一系列挑战，从我们监控的方式到我们的部署和操作方式。我们还看到了组织和技术上的转变；我们的开发人员越来越多地跨越后端、数据、移动和机器学习系统。为了支持他们的端到端交付，我们需要在这些领域无缝的接触点。可靠性不再关注仅后端系统的稳健性，还必须考虑为我们的生态系统提供越来越多价值的数据和机器学习引擎网络。

<!-- English original
We hope you’ve enjoyed learning about our successes and failures in building a global operations and infrastructure organization. Although we’ve experimented with many different flavors of SRE and now function in this Ops-in-Squads model, we believe that what has made us successful is not the model itself but our willingness to embrace change while keeping core SRE principles in mind. As the technology landscape changes, we’ll also need to keep evolving to ensure that <em>the music never stops streaming</em><a id="ref-idm45637754462104"></a>.<a id="ref-idm45637754461016"></a><a id="ref-idm45637754472568"></a><a id="ref-idm45637754471320"></a><a id="ref-idm45637754466520"></a><a id="ref-idm45637754465128"></a><a id="ref-idm45637754463752"></a><a id="ref-idm45637754468936"></a><a id="ref-idm45637754480952"></a><a id="ref-idm45637754479576"></a><a id="ref-idm45637754456312"></a>
-->

我们希望您喜欢了解我们在建立全球运营和基础设施组织方面的成功和失败。尽管我们已经尝试了许多不同口味的 SRE，现在在这个 Squads 模型中发挥作用，但我们相信让我们成功的不是模型本身，而是我们在牢记核心 SRE 原则的同时拥抱变革的意愿。随着技术格局的变化，我们还需要不断发展，以确保 <em>音乐永远不会停止流媒体</em><a id="ref-idm45637754462104"></a>。<a id="ref-idm45637754461016"></a><a id="ref-idm45637754472568"></a><a id="ref-idm45637754471320"></a><a id="ref-idm45637754466520"></a><a id="ref-idm45637754465128"></a><a id="ref-idm45637754463752"></a><a id="ref-idm45637754468936"></a><a id="ref-idm45637754480952"></a><a id="ref-idm45637754479576"></a><a id="ref-idm45637754456312"></a>

<!-- English original
<a id="ref-idm45637754495704"></a>
-->

<a id="ref-idm45637754495704"></a>

<!-- English original
## Contributor Bios
-->

## 贡献者经历

<!-- English original
Daniel Prata Almeida is an infrastructure and operations product manager for reliability at Spotify. In a previous life as an SRE, he carried the pager and nurtured complex distributed systems. He’s addicted to uptime.
-->

Daniel Prata Almeida 是 Spotify 可靠性的基础设施和运营产品经理。在以前作为 SRE 的生活中，他带着寻呼机和培育了复杂的分布式系统。他沉迷于正常运行时间。

<!-- English original
Saunak Jai Chakrabarti leads infrastructure and operations in the US for Spotify. He’s passionate about distributed systems and loves to study all the different ways they break or work unexpectedly.
-->

Saunak Jai Chakrabarti 在美国领导 Spotify 的基础设施和运营。他对分布式系统充满热情，并且喜欢研究它们中断或意外工作的所有不同方式。

<!-- English original
Jeff Eklund, formerly at Spotify, is an SRE and technology historian with a passion for the arcane and quirky. He believes every computer problem can be solved by tenacity, camaraderie, and ramen.
-->

Jeff Eklund 曾在 Spotify 工作，是一位 SRE 和技术历史学家，对奥术和古怪充满热情。他相信每一个计算机问题都可以通过坚韧、友情和拉面来解决。

<!-- English original
David Poblador i Garcia, ex-SRE and product lead, now engineering lead for the technology platform at Spotify, is rumored to be the friendly face of deep technological knowledge and strategy.
-->

David Poblador i Garcia，前 SRE 和产品负责人，现为 Spotify 技术平台的工程主管，据传是深厚技术知识和战略的友好面孔。

<!-- English original
Niklas Gustavsson is the former owner of Spotify’s worst-behaving service and currently serves as Spotify’s Principal Architect.
-->

Niklas Gustavsson 是 Spotify 表现最差的服务的前所有者，目前担任 Spotify 的主要建筑师。

<!-- English original
Mattias Jansson (Spotify) is an ex-{Dev,Teacher,SRE,Manager}, current Agile coach. He’s a history geek with a passion for systems—both silicon- and carbon-based.
-->

Mattias Jansson (Spotify) 是现任敏捷教练的前任教练。他是一个对系统充满热情的历史极客——基于硅和碳基。

<!-- English original
Drew Michel is an SRE at Spotify trying to keep the lights on in the face of chaos. In his spare time, he enjoys running long distances and walking his Australian Shepherd dog.
-->

Drew Michel 是 Spotify 的 SRE，试图在混乱面前保持灯光。在业余时间，他喜欢长距离跑步和遛他的澳大利亚牧羊犬。

<!-- English original
Lynn Root is an SRE at Spotify with historical issues of using her last name as her username, and the resident FOSS evangelist. She is also a global leader of PyLadies and former Vice Chair of the Python Software Foundation Board of Directors. When her hands are not on a keyboard, they are usually holding a bass guitar.
-->

Lynn Root 是 Spotify 的 SRE，他的姓氏作为她的用户名和常驻福斯福音传教士的历史问题。她还是 Python 软件基金会董事会的前副主席。当她的手不在键盘上时，它们通常拿着一把低音吉他。

<!-- English original
Johannes Russek, officially former SRE and technical product manager at Spotify, unofficially dropped-ball finder and software systems archeologist. Favorite tool is a whiteboard.
-->

Johannes Russek，Spotify 的正式前 SRE 和技术产品经理，非正式丢球查找器和软件系统考古学家。最喜欢的工具是白板。
