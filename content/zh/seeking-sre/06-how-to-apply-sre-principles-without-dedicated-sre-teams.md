{
  "title": "第 6 章　没有专职 SRE 团队，如何实践 SRE 原则",
  "heading": "第 6 章　没有专职 SRE 团队，如何实践 SRE 原则",
  "weight": 12,
  "translationKey": "seeking-sre/06-how-to-apply-sre-principles-without-dedicated-sre-teams",
  "source": "https://learning.oreilly.com/library/view/seeking-sre/9781491978856/ch06.html",
  "previous": "05-working-with-third-parties-shouldnt-suck",
  "following": "07-sre-without-sre-the-spotify-case-study"
}

> **机器翻译**：本页为机器翻译初稿，部分内容已校订。

<!-- English original
# Chapter 6. How to Apply SRE Principles Without Dedicated SRE Teams
-->

<!-- English original
<a id="ref-how_to_apply_sre_principles_without_dedic"></a>
-->

<a id="ref-how_to_apply_sre_principles_without_dedic"></a>

<!-- English original
<em>Björn Rabenstein and Matthias Rampke, SoundCloud Ltd.</em>
-->

<em>Björn Rabenstein 和 Matthias Rampke，SoundCloud Ltd。</em>

<!-- English original
<a id="ref-ch06.html0"></a><a id="ref-ch06.html1"></a><a id="ref-ch06.html2"></a>Often, mid-sized organizations find themselves in a position in which a relatively small number of engineers must develop and run a relatively large number of diverse features.
-->

<a id="ref-ch06.html0"></a><a id="ref-ch06.html1"></a><a id="ref-ch06.html2"></a>通常，中型组织发现自己处于这样一个位置，其中相对较少的工程师必须开发和运行相对大量的不同功能。

<!-- English original
SoundCloud has grown into exactly that situation. With each new feature added to the original monolithic Ruby on Rails code base, adding the next feature became more difficult. So around 2012, we began a gradual move to a microservices architecture. SoundCloud engineers have talked a lot about the various challenges that needed to be tackled for such a move to succeed.<sup><a id="ref-ch07ftnref1-marker"></a>[1](#ref-ch07ftnref1)</sup> In this chapter, we explore lessons learned from reliably running hundreds of services at SoundCloud with a much smaller number of engineers.
-->

SoundCloud 已经成长为这种情况。随着每个新功能添加到原始的单片 Ruby on Rails 代码库中，添加下一个功能变得更加困难。所以在 2012 年左右，我们开始逐渐转向微服务架构。SoundCloud 的工程师已经谈到了很多关于这样的举措需要应对的各种挑战。<sup><a id="ref-ch07ftnref1-marker"></a>[1](#ref-ch07ftnref1)</sup> 在本章中，我们将探讨在 SoundCloud 上可靠地运行数百种服务的经验教训，这些服务的工程师数量要少得多。

<!-- English original
<a id="ref-sres_to_the_rescueexclamation_mark_left_p"></a>
-->

<a id="ref-sres_to_the_rescueexclamation_mark_left_p"></a>

<!-- English original
## SREs to the Rescue! (and How They Failed)
-->

## 救援！（以及他们如何失败）

<!-- English original
<a id="ref-ch06.html3"></a>In 2012, SoundCloud happened to hire a couple of former Google SREs. Although dramatically smaller in scale, SoundCloud was moving toward technological patterns not so different from what larger internet companies had been doing for a while. By extension, it was an obvious move to also run those systems in the same way Google does. We tried “SRE by the book,” except that back then there was no actual book.
-->

<a id="ref-ch06.html3"></a>2012 年，SoundCloud 碰巧租用了几家前 Google SRE。尽管规模要小得多，但 SoundCloud 正朝着与大型互联网公司一段时间以来所做的技术模式相去甚远。同样，以 Google 的方式运行这些系统是一个明显的举措。我们尝试了“SRE By The Book”，除了当时没有真正的书。

<!-- English original
<a id="ref-matter_of_scale_in_terms_of_headcount"></a>
-->

<a id="ref-matter_of_scale_in_terms_of_headcount"></a>

<!-- English original
### A Matter of Scale in Terms of Headcount
-->

### 人数方面的规模问题

<!-- English original
<a id="ref-idm45637755086504"></a><a id="ref-idm45637755084872"></a>What is the smallest reasonable size of an SRE team? Because SREs ought to be on-call, the team needs to be large enough for at least one on-call rotation. Following the best practices for on-call rotations,<sup><a id="ref-ch07ftnref2-marker"></a>[2](#ref-ch07ftnref2)</sup> we end up with a minimum team size of eight. For organizations of a similar size as SoundCloud—that is, roughly 100 engineers—even that one SRE team of minimal size would already comprise 5 to 10 percent of the total engineering population. Doubling or tripling this percentage would not be feasible, which limits us to at most one SRE team. For an even smaller organization size, the headcount requirement of a dedicated SRE team appears to be prohibitive. At Google, with two orders of magnitude more engineers, there are obviously many SRE teams dedicated to certain areas, like Search or Ads, supporting a limited number of development teams.<sup><a id="ref-ch07ftnref3-marker"></a>[3](#ref-ch07ftnref3)</sup> The one SRE team SoundCloud could accommodate would be in charge of everything! However, SoundCloud needs to serve a very diverse set of features to different groups of users: listeners want to stream music; creators want to upload and manage their tracks; rights holders want reports and ultimately money; advertisers want to manage their campaigns. <a id="ref-idm45637755080664"></a>In fact, SoundCloud already had a catch-all on-call rotation, staffed by a team called <em>SysOps</em>. Even with fairly stable, mature services (and SoundCloud’s services at that time were far from that), the large number of moving parts would have led to an unsustainable pager load, violating the goal of keeping toil below 50% of each engineer’s time.<sup><a id="ref-ch07ftnref4-marker"></a>[4](#ref-ch07ftnref4)</sup> On top of that, the wide diversity of involved services made it unlikely that the on-call systems engineer could react competently to a given page. The usual reaction to a page was to identify the right team to which to escalate. We had to conclude that, despite being large enough to sustain a dedicated SRE team, our feature diversity effectively put us into the same situation as smaller organizations: we could not just copy Google SRE verbatim, we had to adjust the approach to our circumstances.
-->

<a id="ref-idm45637755086504"></a><a id="ref-idm45637755084872"></a>SRE 团队的最小合理规模是多少？因为 SRE 应该是值班，所以团队需要足够大，至少可以进行一次值班轮换。遵循值班轮换的最佳实践，<sup><a id="ref-ch07ftnref2-marker"></a>[2](#ref-ch07ftnref2)</sup> 我们最终的团队规模最小为 8。对于与 SoundCloud 规模相似的组织（即大约 100 名工程师），即使是一个规模最小的 SRE 团队已经占工程总人口的 5% 到 10%。将这个百分比翻倍或三倍是不可行的，这将我们限制在最多一支 SRE 团队。对于更小的组织规模，专门的 SRE 团队的员工人数要求似乎令人望而却步。在 Google，拥有两个数量级的工程师，显然有许多 SRE 团队专注于某些领域，例如搜索或广告，支持数量有限的开发团队。<sup><a id="ref-ch07ftnref3-marker"></a>[3](#ref-ch07ftnref3)</sup> SoundCloud 可以容纳的一支 SRE 团队将负责一切！然而，SoundCloud 需要为不同的用户群体提供非常多样化的功能：听众想要流式传输音乐；创作者想要上传和管理他们的曲目；权利人想要报告并最终获得金钱；广告商希望管理他们的广告系列。<a id="ref-idm45637755080664"></a>事实上，SoundCloud 已经进行了一个包罗万象的值班轮换，配备了一个名为 <em>sysops</em> 的团队。即使有相当稳定、成熟的服务（以及当时 SoundCloud 的服务远非如此），大量的活动部件也会导致不可持续的寻呼机负载，这违反了将琐碎事务保持在每个工程师 50%以下的目标时间。<sup><a id="ref-ch07ftnref4-marker"></a>[4](#ref-ch07ftnref4)</sup> 最重要的是，相关服务的广泛多样性使得值班系统工程师不太可能对给定页面做出有能力的反应。对页面的通常反应是确定要升级到的正确团队。我们必须得出结论，尽管规模足够大，可以维持一个专门的 SRE 团队，但我们的功能多样性有效地使我们与较小的组织处于相同的境地：我们不能只是逐字复制 Google SRE，我们必须根据情况调整方法。

<!-- English original
<a id="ref-embedded_sre"></a>
-->

<a id="ref-embedded_sre"></a>

<!-- English original
### The Embedded SRE
-->

### 嵌入式 SRE

<!-- English original
<a id="ref-idm45637755074184"></a><a id="ref-idm45637755070728"></a><a id="ref-idm45637755069656"></a>In a first attempt to apply SRE principles and reduce the pressure on the SysOps team on call for everything, we embedded SREs into the backend development teams. SoundCloud has always had a strong culture of software engineers controlling the deployment of their work. This was partially a holdover from the very early days when there was neither an operations team nor an on-call rotation. Later, it was perpetuated as part of a deliberate management strategy that optimizes for long-term velocity in delivering features.
-->

<a id="ref-idm45637755074184"></a><a id="ref-idm45637755070728"></a><a id="ref-idm45637755069656"></a>在第一次尝试应用 SRE 原则并减少对 Sysops 团队值班的压力时，我们将 SRE 嵌入到后端开发团队中。SoundCloud 一直拥有强大的软件工程师控制其工作部署的文化。这部分是从早期没有运营团队和值班轮换的早期保留下来的。后来，它作为一种深思熟虑的管理策略的一部分而延续，该策略优化了交付功能的长期速度。

<!-- English original
The approach of embedding SREs was doomed by the numbers: because development teams consisted of no more than 10 engineers, there was at most one SRE assigned to each of them, following the assumption that about 10% of engineers would be SREs.
-->

嵌入 SRE 的方法注定了这些数字：由于开发团队由不超过 10 名工程师组成，因此最多分配 1 个 SRE，假设大约 10% 的工程师将是 SRE。

<!-- English original
In this environment, individual SREs had very little leverage with which to influence the design and technical direction of new services. Even though some of them had soaked up the concept at Google, most of the other engineers and managers had not, and did not know what to do with that engineer who showed up one day and proclaimed to be “their SRE now.” In most cases, they were either ignored or treated as yet another backend engineer, but working with them was not seen as an opportunity to improve reliability or productivity.
-->

在这种环境下，个人 SRE 几乎没有影响新服务的设计和技术方向的影响力。尽管他们中的一些人已经在 Google 上吸收了这个概念，但大多数其他工程师和经理都不知道，也不知道如何处理有一天出现并宣称是“他们的 SRE”的工程师。在大多数情况下，他们要么被忽视，要么被视为另一位后端工程师，但与他们合作并不被视为提高可靠性或生产力的机会。

<!-- English original
Being embedded, they also could not work together as a team on the kind of impactful, strategic projects that would later provide a framework for empowering the development teams.<a id="ref-idm45637755059272"></a>
-->

由于嵌入式，他们也无法作为一个团队合作开展具有影响力的战略项目，这些项目后来将为开发团队提供授权。<a id="ref-idm45637755059272"></a>

<!-- English original
<a id="ref-you_build_itcomma_you_run_it"></a>
-->

<a id="ref-you_build_itcomma_you_run_it"></a>

<!-- English original
## You Build It, You Run It
-->

## 你构建它，你运行它

<!-- English original
<a id="ref-ch06.html4"></a><a id="ref-ch06.html5"></a>At this point, we had to try something new. We embraced what was already present in our cultural DNA: <em>you build it, you run it</em>. Or, as we sometimes like to put it: true DevOps, where there are no separate dev and ops teams anymore and not even designated dev or ops roles within a team. Arguably, this is contrary to fundamentals of SRE. After all, an SRE team <em>is</em> an operations team on some level, albeit with the premise of solving ops concerns with the mindset and the toolbox of software engineers. To successfully apply SRE principles in our scenario, we needed to instill the SRE mindset into everybody.
-->

<a id="ref-ch06.html4"></a><a id="ref-ch06.html5"></a>在这一点上，我们不得不尝试一些新的东西。我们接受了我们文化 DNA 中已经存在的东西：<em>你建立它，你运行它</em>。或者，正如我们有时喜欢说的那样：真正的 DevOps，不再有单独的开发和运营团队，甚至没有团队中指定的开发或运营角色。可以说，这与 SRE 的基本面背道而驰。毕竟，SRE 团队 <em>是</em> 在某种程度上是一个运营团队，尽管前提是解决了软件工程师的思维方式和工具箱的问题。为了在我们的场景中成功应用 SRE 原则，我们需要将 SRE 的心态灌输给每个人。

<!-- English original
<a id="ref-deployment_platform"></a>
-->

<a id="ref-deployment_platform"></a>

<!-- English original
### The Deployment Platform
-->

### 部署平台

<!-- English original
<a id="ref-idm45637755060472"></a><a id="ref-idm45637755062600"></a>Very early in our migration to microservices, we learned that our processes and infrastructure were not ready for the resulting large number of services. Each service required dedicated servers, the configuration management code to support them, and a deploy procedure to actually get code changes out.
-->

<a id="ref-idm45637755060472"></a><a id="ref-idm45637755062600"></a>在我们迁移到微服务的早期，我们了解到我们的流程和基础设施还没有准备好接受由此产生的大量服务。每个服务都需要专用服务器、支持它们的配置管理代码以及实际获取代码更改的部署过程。

<!-- English original
Application developers would deploy the code but did not control the infrastructure. Servers for new or existing services were provisioned exclusively by the SysOps team. For each new service, we needed to write configuration management and deployment scripts.<sup><a id="ref-ch07ftnref5-marker"></a>[5](#ref-ch07ftnref5)</sup> This led to friction and long cycle times for bringing up new services or for scaling out existing ones. For example, adding more servers to the Rails monolith, at the time still the biggest single service by far, required multiple hand-offs between SysOps and the backend development team to provision the servers, add an initial set of configuration management to prepare for the deployment, deploy the code, and then change configuration management to actually create the processes.
-->

应用程序开发人员将部署代码，但不控制基础设施。新服务或现有服务的服务器由 sysops 团队专门提供。对于每个新服务，我们都需要编写配置管理和部署脚本。<sup><a id="ref-ch07ftnref5-marker"></a>[5](#ref-ch07ftnref5)</sup> 这导致了提供新服务或扩展现有服务的摩擦和较长的周期时间。例如，在 Rails Monolith 中添加更多服务器，当时仍然是迄今为止最大的单一服务，需要 Sysops 和后端开发团队之间的多个切换来配置服务器，添加初始配置管理集以准备部署、部署代码，然后更改配置管理实际创建流程。

<!-- English original
<a id="ref-idm45637755048008"></a>To deal with this situation, a handful of engineers had already begun to create a container-based deployment platform that would empower all developers to build, deploy, and operate their services. It was, by design, superficially similar to the popular Heroku Platform as a Service. It supported [12-factor applications](https://12factor.net/), which was luckily not a big step for many existing services. To build a new version and make it ready to deploy, developers would push to a Git repository. This made the deployment system immediately accessible to application developers without the steep learning curve of configuration management. Its constraints shaped the design of applications and made it easy to do the right thing without stifling innovation.
-->

<a id="ref-idm45637755048008"></a>为了应对这种情况，一些工程师已经开始创建一个基于容器的部署平台，使所有开发人员能够构建、部署和运营他们的服务。从设计上看，它表面上类似于流行的 Heroku 平台作为服务。它支持 [12 因素应用程序](https://12factor.net/)，幸运的是，这对于许多现有服务来说并不是一大步。要构建新版本并准备好部署，开发人员将推送到 Git 存储库。这使得部署系统能够在没有配置管理的陡峭学习曲线的情况下立即被应用程序开发人员访问。它的限制因素塑造了应用程序的设计，并且可以轻松地完成正确的事情而不会扼杀创新。

<!-- English original
The engineering management realized that a dedicated team was needed to support and further develop the new deployment platform as well as other “platform services” like monitoring. This was the birth of the Platforms team. Besides the developers of the deployment platform, the new team drew heavily on the formerly embedded SREs, resulting in a mix of engineers with very solid software engineering skills but also a good understanding of systems and operational concerns. Almost accidentally, the Platforms team became the role model for a self-sufficient, autonomous development team: from the beginning, it was on call for all the services it provided, including the supporting infrastructure.
-->

工程管理人员意识到，需要一个专门的团队来支持和进一步开发新的部署平台以及其他“平台服务”，如监控。这是平台团队的诞生。除了部署平台的开发人员外，新团队还大量利用了以前嵌入的 SRE，从而使工程师混合在一起，具有非常扎实的软件工程技能，同时对系统和操作问题也有很好的理解。几乎是偶然的，平台团队成为了一个自给自足的自主开发团队的榜样：从一开始，它就为它提供的所有服务（包括支持基础设施）提供了服务。

<!-- English original
> Historical note: our deployment platform was called Bazooka. You might still find references to it in talks and posts on the internet. At its time, it was a highly innovative container orchestration platform. Back then, there was no Docker, containers were fairly arcane stuff to most, and there was obviously no established container orchestration platform available in the open source space. Hence, building Bazooka was a necessity and not a result of a not-invented-here syndrome. Later, we migrated completely to Kubernetes. Bazooka and the Platforms team are history now.
-->

> 历史注：我们的部署平台被称为火箭筒。您仍然可以在互联网上的谈话和帖子中找到对它的引用。在当时，它是一个高度创新的容器编排平台。那时，没有 Docker，容器对大多数人来说都是相当神秘的东西，而且在开源空间中显然没有成熟的容器编排平台。因此，建造火箭筒是必需品，而不是非发明这里综合症的结果。后来，我们完全迁移到 Kubernetes。火箭筒和平台团队现在已成为历史。

<!-- English original
<a id="ref-closing_the_loop_take_your_own_pager"></a>
-->

<a id="ref-closing_the_loop_take_your_own_pager"></a>

<!-- English original
### Closing the Loop: Take Your Own Pager
-->

### 关闭循环：使用您自己的寻呼机

<!-- English original
<a id="ref-idm45637755052712"></a><a id="ref-idm45637755051016"></a>Now that it was easy and quick to deploy changes and create new services, a new bottleneck became apparent: even though developers could deploy at any time, they had to be mindful and coordinate with those carrying the pager for their systems.
-->

<a id="ref-idm45637755052712"></a><a id="ref-idm45637755051016"></a>现在部署更改和创建新服务既简单又快捷，新的瓶颈变得显而易见：即使开发人员可以随时部署，他们也必须谨慎并与携带系统寻呼机的人进行协调。

<!-- English original
From the earliest days of SoundCloud, the decision of when to deploy changes had been with the developers making the change. On the other hand, the SysOps team, built from experienced systems and network engineers, had installed the first monitoring and, by default, received all of the notifications and pages.
-->

从 SoundCloud 的早期开始，何时部署更改的决定权在开发人员进行更改。另一方面，由经验丰富的系统和网络工程师构建的 Sysops 团队已经安装了第一个监控，默认情况下，接收到所有通知和寻呼机告警。

<!-- English original
This situation caused a large amount of friction: SysOps were regularly dealing with the consequences of code deploys over which they had no control. They were unfamiliar with the deploy mechanisms for those applications not running on Bazooka, and they did not know to which versions they could safely roll back. Because the global traffic peak usually happened just after regular work hours ended in Europe, performance regressions often hit in the off-hours. For most issues, the on-call SysOps engineer could do only one thing: find an application developer to whom to escalate. Because there was no organized developer rotation, this could at times be difficult, and the load of escalations was very unevenly distributed among developers.
-->

这种情况引起了大量的摩擦：Sysops 经常处理他们无法控制的代码部署的后果。他们不熟悉那些未在 Bazooka 上运行的应用程序的部署机制，他们不知道可以安全地回滚到哪些版本。由于全球交通高峰通常发生在欧洲正常工作时间结束后，因此性能回归通常会在下班时间出现。对于大多数问题，值班 Sysops 工程师只能做一件事：找到要升级到的应用程序开发人员。因为没有有组织的开发人员轮换，这有时可能很困难，而且升级的负载在开发人员之间分布非常不均匀。

<!-- English original
It was clear that we could not have a sustainable single on-call rotation while maintaining the independence of development teams to deploy features as quickly as possible. Adding more gatekeeping was out of the question. Instead, we went the other way: spearheaded by the Platforms team, more and more teams took over on-call duties for their own services.
-->

很明显，我们无法在保持开发团队的独立性以尽快部署功能的同时进行可持续的单次值班轮换。添加更多的把关是不可能的。相反，我们采取了另一种方式：在平台团队的带头下，越来越多的团队接管了值班的职责以获得自己的服务。

<!-- English original
Starting with the health of the service itself, developers gradually extended their responsibility to all direct dependencies such as database clusters. The main incentive for teams to take up the operational burden was autonomy: they could now build and deploy new features without having to wait for any other teams.
-->

从服务本身的健康状况开始，开发人员逐渐将责任扩展到所有直接依赖项，例如数据库集群。团队承担运营负担的主要动机是自主权：他们现在可以构建和部署新功能，而无需等待任何其他团队。

<!-- English original
To ease the transition for engineers who did not have on-call experience, we developed a series of interactive learning workshops. To help all engineers brush up on their operational skills, these workshops covered topics like monitoring, incident response, and conducting postmortems.
-->

为了简化没有值班经验的工程师的过渡，我们开发了一系列交互式学习研讨会。为了帮助所有工程师提高他们的操作技能，这些研讨会涵盖了监控、事件响应和事后复盘等主题。

<!-- English original
The resources freed up in SysOps were reinvested in continuously improving the tooling to support the development teams in their journey so that more ownership and alerts could be handed away. We had created a virtuous circle: the more we improved our systems and automation, the faster we could do so.
-->

Sysops 中释放的资源被重新投资于不断改进工具，以支持开发团队的旅程，以便可以放弃更多的所有权和告警。我们创造了一个良性循环：我们对系统和自动化的改进越多，我们就能做到这一点。

<!-- English original
<a id="ref-introducing_production_engineering"></a>
-->

<a id="ref-introducing_production_engineering"></a>

<!-- English original
### Introducing Production Engineering
-->

### 引入生产工程

<!-- English original
<a id="ref-ch06.html6"></a><a id="ref-ch06.html7"></a><a id="ref-ch06.html8"></a><a id="ref-ch06.html9"></a>As each team works within the boundaries of its own domain, overall availability suffers. Decoupling systems to such a degree that an outage in one does not influence any others can reduce this issue, but not completely eliminate it—at some point the user experience comes together to form a whole, and this is where cross-domain failures happen. The Production Engineering team’s function is to counter this, champion holistic system stability, and foster exchange of knowledge and good practices throughout the organization.
-->

<a id="ref-ch06.html6"></a><a id="ref-ch06.html7"></a><a id="ref-ch06.html8"></a><a id="ref-ch06.html9"></a>当每个团队在自己的领域的边界内工作时，整体可用性受到影响。解耦系统的程度，以至于中断不会影响任何其他问题，但不能完全消除它——在某些时候，用户体验汇集在一起形成一个整体，这就是跨域故障发生的地方。生产工程团队的职能是应对这种情况，支持整体系统稳定性，并促进整个组织的知识和良好实践的交流。

<!-- English original
As the SysOps team succeeded in handing away much of the daily operations of services and their direct dependencies, it remained primarily responsible for the buildout and maintenance of the physical layer—servers and networks. However, this position also caused it to loosely interact with almost all of the other teams. Teams would use this opportunity to gather input on system design, help with database issues, or become connected with other teams solving similar challenges.
-->

随着 SysOps 团队成功地放弃了大部分日常服务及其直接依赖关系，它仍然主要负责物理层（服务器和网络）的构建和维护。然而，这个职位也导致它与几乎所有其他团队的松散互动。团队将利用这个机会收集有关系统设计的意见，帮助解决数据库问题，或与其他团队联系以解决类似的挑战。

<!-- English original
As the SysOps team worked toward its own obsolescence, Production Engineering (or ProdEng for short) was formed by merging some of the former SysOps engineers with the aforementioned Platforms team, which had shrunk significantly after its big projects had been mostly completed. Thus, it again had the SRE-typical mix of systems and software engineers. The goal here was to increase focus by separating the consulting and data center operations functions.
-->

随着 Sysops 团队朝着自己过时的方向努力，生产工程（或简称 Prodeng）是通过将一些前 Sysops 工程师与上述平台团队合并而成的，该团队在其大型项目完成后显着缩小。因此，它再次具有系统和软件工程师的典型组合。这里的目标是通过分离咨询和数据中心运营功能来增加重点。

<!-- English original
A significant difference from both traditional operations teams and Google-style SRE teams is that ProdEng at SoundCloud does not have formal power to prevent feature releases, let alone any more sophisticated safeguards like error budgets. (In fact, in our early days, we only learned about our user-facing error rate from Twitter.) In contrast to a Google-style SRE team, ProdEng cannot even threaten to return the pager, because they don’t carry the pager for user-facing applications in the first place. Although this was a challenge, it proved possible to overcome. As we will see in more detail later, there was no “decree from heaven” to follow ProdEng’s advice, especially as our engineering culture placed a heavy focus on autonomy of teams.
-->

与传统运营团队和 Google 风格的 SRE 团队的显着区别在于，SoundCloud 的 Prodeng 没有正式的功能来防止功能发布，更不用说像错误预算这样的更复杂的保护措施。（事实上，在我们早期，我们只从 Twitter 上了解了我们面向用户的错误率。）与 Google 风格的 SRE 团队相比，Prodeng 甚至不能威胁要退回寻呼机，因为他们首先没有为面向用户的应用程序携带寻呼机。虽然这是一个挑战，但事实证明是可能克服的。正如我们稍后将更详细地看到的那样，没有“来自天堂的法令”可以听从 Prodeng 的建议，尤其是因为我们的工程文化将重点放在团队的自主性上。

<!-- English original
From the Platforms team, ProdEng inherited ownership of the deployment platform. By providing this fundamental service that every production deployment needs, they maintain contact with all engineering teams without needing to become a gatekeeper. Working up from the bottom of Mikey Dickerson’s Hierarchy of Service Reliability,<sup><a id="ref-ch07ftnref6-marker"></a>[6](#ref-ch07ftnref6)</sup> ProdEng offers assistance and common technologies for monitoring (so that we can detect outages before our users tweet about them), guide incident response, and facilitate the postmortem process, all with well-known SRE practices in mind.
-->

从平台团队中，Prodeng 继承了部署平台的所有权。通过提供每个生产部署所需的基本服务，他们与所有工程团队保持联系，而无需成为看门人。从 Mikey Dickerson 的服务可靠性层次结构中起步，<sup><a id="ref-ch07ftnref6-marker"></a>[6](#ref-ch07ftnref6)</sup> Prodeng 提供了用于监控的帮助和通用技术（以便我们可以在用户发布推文之前检测到中断），指导事件响应，并促进事后复盘流程，所有这些都与众所周知 SRE 实践。

<!-- English original
Because of the wide variety of experiences and exposure to past choices, ProdEng is also often called upon to help with the design of new systems. This step is, however, completely optional—development teams are free to choose whether they want to engage consultations at any step or leave it be. These consultations are often informal—for example, a hallway conversation might turn into a one-hour brainstorming in the early conception of a new feature. Formal reviews also happen, but only if the team owning a service feels the need. They are a desirable service that ProdEng provides, not a requirement for launch. Reviews can happen at any point in the service life cycle, with changes in service ownership being a common reason.
-->

由于丰富的经验和对过去选择的接触，Prodeng 也经常被要求帮助设计新系统。然而，这一步是完全可选的——开发团队可以自由选择他们是想在任何步骤进行咨询，还是不惜一切代价。这些咨询通常是非正式的——例如，走廊谈话可能会在早期的新功能概念中变成一小时的头脑风暴。正式审查也会发生，但前提是拥有服务的团队感觉到需要。它们是 Prodeng 提供的理想服务，而不是发射的要求。审查可以在服务生命周期的任何时候发生，服务所有权的变化是一个常见的原因。

<!-- English original
It is up to development teams whether, and in what form, they want to engage with ProdEng. This allows them to pace feature development as it suits their needs.
-->

这取决于开发团队是否以及以何种形式与 Prodeng 互动。这使他们能够根据自己的需求调整功能开发。

<!-- English original
Keeping development and production support within the same group creates self-regulation: a team that haphazardly ships half-baked features to production will be slowed down as a consequence of their choices, delaying future features. A team that overthinks and overdesigns will similarly be slow to deliver, but each team finds its own sweet spot on this continuum—and temporarily deviates from it if the circumstances demand it.
-->

在同一组内保持开发和生产支持会产生自我调节：将半生不熟的功能交付到生产中的团队将因他们的选择而减慢速度，从而延迟未来的功能。一个过度思考和过度设计的团队同样会缓慢交付，但每个团队都会在这个连续体上找到自己的最佳位置——如果情况需要，它会暂时偏离它。

<!-- English original
It is important to not damage the user experience too much while exercising this control loop. Quantifying and setting limits for the impact on the user experience is not trivial. We have set a few clearly defined high-level availability targets but rely otherwise on our common postmortem process to hold each team accountable for the impact of its choices, an approach mostly enabled by the limited size of our engineering organization and certainly helped by a strong sense of empathy with our users<a id="ref-idm45637755009000"></a><a id="ref-idm45637755007224"></a><a id="ref-idm45637755022312"></a><a id="ref-idm45637755008488"></a>.<a id="ref-idm45637755018072"></a><a id="ref-idm45637755014392"></a>
-->

在执行此控制环路时，重要的是不要对用户体验造成太大的损害。量化和设置对用户体验影响的限制并非微不足道。我们制定了一些明确定义的高层次可用性目标，但要依靠我们共同的事后复盘流程来让每个团队对其选择的影响负责，这种方法主要是由我们工程组织的有限规模实现的，并且肯定是由于对我们的强烈同情心而帮助的用户<a id="ref-idm45637755009000"></a><a id="ref-idm45637755007224"></a><a id="ref-idm45637755022312"></a><a id="ref-idm45637755008488"></a>。<a id="ref-idm45637755018072"></a><a id="ref-idm45637755014392"></a>

<!-- English original
<a id="ref-some_implementation_details"></a>
-->

<a id="ref-some_implementation_details"></a>

<!-- English original
## Some Implementation Details
-->

## 一些实现细节

<!-- English original
<a id="ref-ch06.html10"></a>This section provides concrete details of how we applied SRE principles in spirit while adjusting the implementation to our given situation in which a relatively small number of engineers run a relatively diverse set of features. We picked examples we deem most interesting and most suitable to illustrate how the adjustment worked out.
-->

<a id="ref-ch06.html10"></a>本节提供了我们如何在 Spirit 中应用 SRE 原则的具体细节，同时根据我们给定的情况调整实现，其中相对较少的工程师运行一组相对多样化的功能。我们选择了我们认为最有趣和最适合的例子来说明调整的效果。

<!-- English original
<a id="ref-developersapostrophe_productivity_and_hea"></a>
-->

<a id="ref-developersapostrophe_productivity_and_hea"></a>

<!-- English original
### Developers’ Productivity and Health Versus the Pager
-->

### 与寻呼机相比，开发人员的生产力和健康状况

<!-- English original
<a id="ref-ch06.html11"></a><a id="ref-ch06.html12"></a><a id="ref-ch06.html13"></a><a id="ref-ch06.html14"></a><a id="ref-ch06.html15"></a>Having a group of people on call for too many different moving parts is not only very prone to pager fatigue, it also makes it difficult to react in a competent way and thus leads to “pager monkey” devolution. However, the opposite end of the spectrum is equally dangerous. With our move to developers being on call for the systems they built, there was a natural tendency to have very small, expert-only rotations. This sounds great at first but falls into a number of traps:
-->

<a id="ref-ch06.html11"></a><a id="ref-ch06.html12"></a><a id="ref-ch06.html13"></a><a id="ref-ch06.html14"></a><a id="ref-ch06.html15"></a>让一群人因太多不同的活动部件而被呼叫，不仅很容易出现寻呼机疲劳，还会使以有能力的方式做出反应变得困难，从而导致“寻呼机”的权力下放。然而，光谱的另一端同样危险。随着我们对开发人员的转向值班为他们构建的系统，自然倾向于进行非常小的、仅限专家的轮换。这听起来不错，但落入了许多陷阱：

<!-- English original
- “Experts only” usually means very few engineers in the rotation, which leads to far too much time on call for a healthy work–life balance (especially if follow-the-sun is not an option and on-call times regularly span the night).
- Being on call for very few things creates a larger tolerance toward noisy pages, which would be unbearable in a rotation with more responsibilities. It is thus very easy to fall into bad habits and procrastinate improvements of the situation, given that there are usually more pressing things to work on.
- As there are only experts in the rotation, “tribal knowledge” is another bad habit to easily slip into. The incentive to write proper runbooks or even set up alerts in an easy-to-understand way becomes fairly low.
-->

- “仅限专家”通常意味着轮换中的工程师很少，这会导致健康的工作与生活平衡的时间过多（尤其是如果跟随太阳不是一种选择，并且经常接听时间的时间跨越夜晚）。
- 值班很少有事情会对嘈杂的寻呼机告警产生更大的容忍度，这在轮换中将无法承受更多的责任。因此，很容易陷入坏习惯并拖延情况的改善，因为通常有更紧迫的事情要做。
- 由于轮换中只有专家，“部落知识”是另一个容易陷入的坏习惯。以易于理解的方式编写适当的运行簿甚至设置告警的动机变得相当低。

<!-- English original
We fell into all of these traps and had countless two- or three-person rotations that were paged all the time by completely undocumented, often meaningless alerts. Getting out of that trough was not only a matter of discipline and strict guidelines; suitable technology (like [Prometheus](https://prometheus.io) for monitoring and alerting) played an important part in enabling meaningful alerting and facilitating incident response even for non-experts.
-->

我们陷入了所有这些陷阱，并有无数的两人或三人轮换，这些轮换一直被完全无证的、通常毫无意义的告警呼叫值班人员。摆脱那个低谷不仅仅是纪律和严格指导方针的问题。合适的技术（如 [Prometheus](https://prometheus.io) 用于监控和告警）在实现有意义的告警和促进事件响应方面发挥了重要作用，即使对于非专家也是如此。

<!-- English original
<a id="ref-idm45637754987672"></a>Following our strategy of making it easy to use the right solutions, without mandating them, we added extensive Prometheus instrumentation to the preferred application framework, which wraps [Finagle](https://twitter.github.io/finagle/). Most of our microservices work in a network-heavy scatter-gather fashion with only limited internal logic. By exposing metrics about incoming and outgoing network calls, the users of this framework get insight into the health of their services without the usually required boilerplate code. This, in turn, makes it more attractive to use the framework in the first place.
-->

<a id="ref-idm45637754987672"></a>遵循我们的策略，使正确的解决方案易于使用，而不是强制要求，我们在首选应用程序框架中添加了广泛的 Prometheus 仪器，它包装了 [FINAGLE](https://twitter.github.io/finagle/)。我们的大多数微服务都以网络密集的散点聚集方式工作，只有有限的内部逻辑。通过公开有关传入和传出网络呼叫的指标，该框架的用户无需通常需要的样板代码即可了解其服务的健康状况。反过来，这使得首先使用框架更具吸引力。

<!-- English original
ProdEng made it easy for teams to improve their own monitoring, and additionally provided some generic high-level alerting. With these as a starting point, it is now easier for development teams to have decent monitoring than no monitoring at all—a profound shift that removes the perception of monitoring as a burden.
-->

Prodeng 使团队可以轻松改进自己的监控，并提供一些通用的高级告警。以这些作为起点，开发团队现在更容易获得体面的监控，而不是根本没有监控——这一深刻的转变消除了对监控作为负担的看法。

<!-- English original
With the tools in place, we were ready to address the issue of small, noisy, expert-only on-call rotations. To limit the time being on call, we needed more engineers in the rotation, not only experts.
-->

有了这些工具，我们就可以解决小型、嘈杂、仅限专家的呼叫旋转问题。为了限制值班的时间，我们需要更多的工程师进行轮换，而不仅仅是专家。

<!-- English original
A few smaller teams began merging their on-call rotations into one. This meant that even without a dedicated SRE or Ops team, engineers were again on call for services for which they did not have a hand in writing and did not own. This was made possible by following SRE practices.
-->

一些较小的团队开始将他们的值班轮换合二为一。这意味着即使没有专门的 SRE 或 OPS 团队，工程师们也再次呼吁他们没有参与并且没有拥有的服务。通过遵循 SRE 实践，这成为可能。

<!-- English original
This group of teams documented and publicized their experiences as well as the ground rules they had developed for any other teams joining this rotation:
-->

这组团队记录并公开了他们为加入此轮换的任何其他团队制定的经验以及他们制定的基本规则：

<!-- English original
- Any team that has any service covered by the consolidated on-call rotation must have at least one engineer on the rotation. This way, teams could not hand off all operational responsibility without contributing back.
- All operational tasks for incident handling must be documented in a runbook. There must be a runbook entry at least giving context and an explanation for every alert.
- Noisy pages must be eliminated—every page to the consolidated rotation should have meaning. Unless there is a strong argument that future pages will be actionable, unactionable pages usually cause the alert to be eliminated or made less sensitive. This tends to eliminate cause-based alerts unless they are very strongly correlated with real and immediate issues.
- Mechanistic remediation actions should be automated whenever they can be.
- If the documentation is insufficient or the problem complex, incidents can be escalated to the team that owns the service. This happens infrequently enough that these teams usually do not have a separate rotation, but just spray the notification to everyone on the team.
- During the workday, the on-call engineer can delegate dealing with any pages to the team that owns the service. This relieves that engineer from figuring out what changes are being made to this service at the moment.
- It is the responsibility of the team that owns the service to prevent problems from occurring in the first place.
-->

- 任何拥有 Consolidated 值班轮换服务的团队都必须有至少一名工程师进行轮换。这样，团队就不能在不回馈的情况下交出所有运营责任。
- 事件处理的所有操作任务都必须记录在 Runbook 中。必须至少有一个 Runbook 条目，至少为每个告警提供上下文和解释。
- 必须消除嘈杂的寻呼机告警——整合轮换的每一页都应该有意义。除非有强有力的论点认为未来的寻呼机告警将是可行的，否则不可操作的寻呼机告警通常会导致告警被消除或变得不那么敏感。这往往会消除基于原因的告警，除非它们与真实和直接问题非常密切相关。
- 机械修复操作应尽可能自动化。
- 如果文档不足或问题复杂，事件可能会升级到拥有该服务的团队。这种情况很少发生，以至于这些团队通常没有单独的轮换，而只是将通知发送给团队中的每个人。
- 在工作日期间，值班工程师可以将处理任何寻呼机告警委托给拥有该服务的团队。这使工程师无法弄清楚目前正在对这项服务进行哪些更改。
- 拥有服务的团队有责任从一开始就防止问题发生。

<!-- English original
All of those together not only keep the shared on-call rotation viable, they also help the productivity and health of the developers who own the service. Having developers on call imposes an even stricter requirement to follow the best practices than dedicated SRE support. An SRE is at least a full-time SRE, whereas a developer with SRE responsibilities can wear their SRE hat for only small fractions of their time.
-->

所有这些人一起不仅使共享的值班轮换保持可行性，还有助于拥有该服务的开发人员的生产力和健康状况。让开发人员值班对遵循最佳实践的要求比专门的 SRE 支持提出了更严格的要求。SRE 至少是一个全职 SRE，而具有 SRE 职责的开发人员只能在他们的时间中佩戴他们的 SRE 帽子。

<!-- English original
Through the framing and incentive of reduced on-call load, it was attractive for teams to invest into their documentation and monitoring. Soon, more consolidated on-call rotations formed, often by groups of teams with related features and similar engineering cultures such as language and framework choice.
-->

通过减少呼叫负载的框架和激励，团队投资于他们的文档和监控是很有吸引力的。很快，形成了更巩固的值班轮换，通常由具有相关功能和类似的工程文化（如语言和框架选择）的团队组成。

<!-- English original
That the team owning a feature is ultimately responsible for the operation of all of the services related to it provides an important safety valve in this setup. Although teams have the freedom to weigh short-term feature delivery against long-term maintenance and tech debt, they cannot neglect the latter forever. As services reach the limits of their design, or as badly designed services are created, the operational load on the team increases. This slows down future feature delivery—drastically so if the situation becomes so bad that the services are removed from the consolidated rotation and on-call is again the responsibility of one team alone.<a id="ref-idm45637754974664"></a><a id="ref-idm45637754983368"></a><a id="ref-idm45637754977560"></a><a id="ref-idm45637754973192"></a><a id="ref-idm45637754971992"></a>
-->

拥有一个功能的团队最终负责所有与之相关的服务的运行，在这个设置中提供了一个重要的安全阀。尽管团队可以自由权衡短期功能交付与长期维护和技术债务，但他们不能永远忽视后者。随着服务达到其设计的极限，或者在设计不良的服务时，团队的运营负担会增加。这会减慢未来的功能交付速度——如果情况变得如此糟糕，以至于将服务从合并轮换中移除并且值班再次是一个团队的责任，这将大大减慢。<a id="ref-idm45637754974664"></a><a id="ref-idm45637754983368"></a><a id="ref-idm45637754977560"></a><a id="ref-idm45637754973192"></a><a id="ref-idm45637754971992"></a>

<!-- English original
<a id="ref-resolving_cross-team_reliability_issues_b"></a>
-->

<a id="ref-resolving_cross-team_reliability_issues_b"></a>

<!-- English original
### Resolving Cross-Team Reliability Issues by Using Postmortems
-->

### 使用事后复盘解决跨团队可靠性问题

<!-- English original
<a id="ref-idm45637754967560"></a><a id="ref-idm45637754965864"></a><a id="ref-idm45637754964520"></a>Even with the best of intentions, implicit instrumentation, and generic alerts, things do go wrong between systems owned by different teams. Maintenance has unexpected side effects, alerts are missing, or a new feature critically depends on a system whose owners are unaware of the new dependency.
-->

<a id="ref-idm45637754967560"></a><a id="ref-idm45637754965864"></a><a id="ref-idm45637754964520"></a>即使有最好的意图、隐式仪器和通用告警，不同团队拥有的系统之间的情况也会出现问题。维护有意想不到的副作用，缺少告警，或者新功能严重取决于所有者不知道新依赖的系统。

<!-- English original
A company-wide, firm but lightweight postmortem process<sup><a id="ref-ch07ftnref7-marker"></a>[7](#ref-ch07ftnref7)</sup> is the basis for addressing these issues. All teams document serious incidents, which helps them to prioritize and justify efforts to improve their own systems and their interactions with others. Integrated engineering teams that are responsible for maintaining their own systems have a strong incentive to address recurring causes of incidents, especially when estimating and reporting the time lost to incident response or toil that could have been used for feature work. At our size, it is possible for ProdEng to review all incidents company-wide and identify issues that occur across teams or that might be solved by a cross-team effort.
-->

全公司范围内、坚固但轻量化的事后复盘流程<sup><a id="ref-ch07ftnref7-marker"></a>[7](#ref-ch07ftnref7)</sup> 是解决这些问题的基础。所有团队都记录了严重的事件，这有助于他们优先考虑和证明改进自己的系统和与他人互动的努力是合理的。负责维护自己系统的集成工程团队有强烈的动力来解决事件的反复出现的原因，特别是在估计和报告可能用于功能工作的事件响应或琐碎事务所损失的时间时。按照我们的规模，Prodeng 可以在公司范围内审查所有事件并确定跨团队发生的问题，或者跨团队工作可能解决的问题。

<!-- English original
Postmortem documentation follows a specific format guided by a template in the internal wiki. We prioritize ease of use for humans over machine readability, but do also extract some automated reports.
-->

事后复盘文档遵循由内部 wiki 中的模板指导的特定格式。我们优先考虑人类的易用性而不是机器可读性，但也提取了一些自动报告。

<!-- English original
A weekly meeting is the forum for discussing recent incidents, resolutions, and future improvements. The meetings are attended by at least one representative for each incident on the agenda, ProdEng, and anyone else who wants to join. The majority of attendees are engineers directly involved in the development of the affected services. The wider perspectives of the attendees often bring new insights into the incidents at hand, or make connections between past and current incidents.
-->

每周会议是讨论最近事件、决议和未来改进的论坛。对于议程上的每个事件、Prodeng 和其他任何想加入的人，至少有一名代表参加了会议。大多数与会者是直接参与受影响服务开发的工程师。与会者更广泛的视角通常会为手头的事件带来新的见解，或者将过去和现在的事件联系起来。

<!-- English original
Postmortem meetings are an efficient way to spread knowledge about the patterns and practices that cause or avoid incidents, help to resolve them, and mitigate their impact. Here, smaller organizations have a big advantage over large corporations: if there is one meeting for the entire organization, such knowledge can reach into all teams within a very short period of time, without the need for elaborate processes or enforcement through management.
-->

事后复盘会议是传播有关导致或避免事件的模式和实践的有效方法，有助于解决这些事件并减轻其影响。在这里，较小的组织比大公司有很大的优势：如果整个组织有一次会议，这些知识可以在很短的时间内进入所有团队，而无需精心的流程或通过管理来执行。

<!-- English original
If there are too many incidents to discuss in a reasonable time, ProdEng curates based on noteworthiness or impact. Incidents with a very high impact are usually discussed, but this is not absolute—often, knowledge about a close miss and why it did not become a catastrophe is more important to share than a well-understood and accepted failure scenario with a clear resolution. In the end, all incident reports undergo a review of one sort or another, even if not all of them are subject to a meeting. Meetings dedicated to a single incident are held only in extraordinary circumstances and feed into the general postmortem meeting.
-->

如果有太多事件要在合理的时间内讨论，Prodeng 会根据注意力或影响进行策划。通常会讨论影响非常大的事件，但这不是绝对的——通常是关于近距离失误以及为什么它没有成为灾难的知识比一个清晰的、被接受的失败场景更重要。最后，所有事件报告都经过一种或另一种形式的审查，即使不是所有报告都要参加会议。专门针对单一事件的会议仅在特殊情况下举行，并提供给事后复盘会议。

<!-- English original
<a id="ref-idm45637754957320"></a>In general, and especially for cross-team issues, it can be easy to become stuck on assigning blame. The postmortem guidelines take this into account by focusing on the systemic issues that led to the event, finding ways to avoid the class of problems altogether, and attempting to understand the originating context and how it might be improved. The engineers who attend the meeting take these learnings back into their teams. The meeting often inspires additional means of knowledge sharing, such as internal tech talks, documentation, or pairing sessions.
-->

<a id="ref-idm45637754957320"></a>一般来说，特别是对于跨团队问题，很容易陷入指责。事后复盘指南通过关注导致事件的系统性问题、找到完全避免问题类别的方法以及尝试了解原始上下文以及如何改进来考虑这一点。出席会议的工程师将这些知识带回他们的团队。会议通常会激发额外的知识共享方式，例如内部技术讲座、文档或配对会议。

<!-- English original
<a id="ref-uniform_infrastructure_and_tooling_versus"></a>
-->

<a id="ref-uniform_infrastructure_and_tooling_versus"></a>

<!-- English original
### Uniform Infrastructure and Tooling Versus Autonomy and Innovation
-->

### 统一的基础设施和工具与自主和创新

<!-- English original
<a id="ref-ch06.html16"></a>Historically, SoundCloud’s technology stack has been quite diverse, especially when it comes to languages and runtimes. This has its advantages. Freedom of choice keeps developers happy and makes recruiting easier. Tools can be picked very specifically for the project at hand.
-->

<a id="ref-ch06.html16"></a>从历史上看，SoundCloud 的技术堆栈非常多样化，尤其是在语言和运行时方面。这有其优点。选择自由使开发人员感到高兴，并使招聘更容易。可以非常专门为手头的项目挑选工具。

<!-- English original
However, in the long run there is a price to pay. Transitioning systems between owners often means that the new owners need to learn yet another new set of technologies, and a lot of wheels need to be reinvented several times. Systems in less common languages will often lack the more sophisticated instrumentation and client-side load-balancing capabilities that we need to maintain a fleet of microservices.
-->

然而，从长远来看，要付出代价。业主之间的过渡系统通常意味着新所有者需要学习另一套新技术，许多车轮需要重新发明几次。不太常见的语言系统通常会缺少维护微服务车队所需的更复杂的仪器和客户端负载均衡功能。

<!-- English original
At SoundCloud, technical direction more often emerges from the bottom up than it is decided from the top down. In the transition away from being a “Ruby shop,” we had opened up to and recruited from many different language and platform communities. In this culture, it was unlikely that simply declaring a set of allowed technologies would be accepted. However, the Cambrian explosion of technologies caused an unsustainable fragmentation of efforts around tooling and frameworks. To rein this in, management began favoring the Java Virtual Machine (JVM), Scala, and Finagle stack over others by allocating resources to maintaining this ecosystem. However, we chose JSON over HTTP as the primary communications protocol over more efficient contenders such as [ThriftMux](https://twitter.github.io/finagle/guide/Protocols.html#mux). This <em>lingua franca</em> of service-to-service communication allowed us to go without immediately rewriting all the nonconforming services, and leaves room for experimentation with other languages and technologies. As a direct consequence, Go has gained a foothold for certain use cases for which its simplicity and performance outweigh the disadvantage of not benefiting from all the effort that went into the Scala framework.
-->

在 SoundCloud，技术方向自下而上出现的技术方向多于自上而下决定的技术方向。在从“红宝石店”过渡的过程中，我们向许多不同的语言和平台社区开放并招募了它。在这种文化中，简单地宣布一组允许的技术不太可能被接受。然而，寒武纪的技术爆炸导致了围绕工具和框架的努力的不可持续的分裂。为了解决这个问题，管理层开始偏爱 Java 虚拟机 (JVM)、Scala 和 Finagle Stack，通过分配资源来维护这个生态系统。然而，我们选择 JSON 而不是 HTTP 作为主要通信协议，而不是更高效的竞争者，例如 [ThriftMux](https://twitter.github.io/finagle/guide/Protocols.html#mux)。这种 <em>lingua franca</em> 的服务到服务通信使我们能够在不立即重写所有不合格服务的情况下进行，并为其他语言和技术的实验留出空间。作为一个直接的结果，Go 在某些用例中占据了立足点，因为它的简单性和性能超过了不受益于 Scala 框架的所有努力的缺点。

<!-- English original
This approach also extends beyond language choice. By providing an easy path for anyone following the common practices, development teams have a strong incentive not to introduce new technologies—but they <em>can</em> if the benefits outweigh the costs of blazing a new trail.
-->

这种方法也超出了语言选择。通过为遵循共同实践的任何人提供一条简单的途径，开发团队有强烈的动力不引入新技术——但如果收益超过开辟新道路的成本，他们<em>可以</em>。

<!-- English original
This also extends into the domain of data stores. Certain database and cache technologies ([Percona Server for MySQL](https://www.percona.com/software/mysql-database/percona-server), [Cassandra](http://cassandra.apache.org), and [Memcached](http://memcached.org)) are maintained as easily reusable, shared components. They allow any team to stand up a cluster very quickly and benefit from all the automation, documentation, and support of a widely used and well-understood tech stack.
-->

这也延伸到数据存储领域。某些数据库和缓存技术（[Percona Server for MySQL](https://www.percona.com/software/mysql-database/percona-server)、[Cassandra](http://cassandra.apache.org) 和 [Memcached](http://memcached.org)）被维护为易于重用的共享组件。它们使任何团队都能够非常快速地建立一个集群，并从广泛使用且易于理解的技术堆栈的所有自动化、文档和支持中受益。

<!-- English original
As mentioned earlier, although the setup is provided for them, teams are wholly responsible for the day-to-day on-call and maintenance of their dedicated infrastructure dependencies. They do not need to ask for permission or coordinate with anyone for changing a schema or creating a new feature. Consultation for schema and capacity planning is voluntary and often not necessary. In part, this is possible by virtue of physical separation. Dedicated database clusters for each system limit the blast radius of an ill-advised change or a lack of capacity. The increase in development velocity and the more predictable planning that results from this autonomy more than make up for the slightly reduced utilization of single-tenant clusters.
-->

如前所述，尽管为他们提供了设置，但团队完全负责其专用基础设施依赖项的日常呼叫和维护。他们不需要请求许可或与任何人协调以更改模式或创建新功能。架构和容量规划的咨询是自愿的，而且通常是没有必要的。部分原因是物理分离是可能的。每个系统的专用数据库集群限制了不明智的更改或缺乏容量的影响范围。这种自主权产生的发展速度的增加和更可预测的计划足以弥补了单租户集群的略微减少的利用率。

<!-- English original
Sometimes, though, a new technology can really solve a problem so much better that it is worth taking up. This is a decision that each team makes for itself. As an example, the Data Platform team adopted [Apache Kafka](https://kafka.apache.org) to power the central event bus, replacing the well-established [RabbitMQ](https://www.rabbitmq.com). Soon, Kafka gained traction with other teams as well, who could build on the prior work of the original explorers.
-->

不过，有时，一项新技术确实可以更好地解决问题，以至于值得一试。这是每个团队为自己做出的决定。例如，数据平台团队采用 [Apache Kafka](https://kafka.apache.org) 来为中心事件总线供电，取代成熟的 [rabbitmq](https://www.rabbitmq.com)。很快，卡夫卡也与其他团队一起获得了吸引力，他们可以在最初的探险者的先前工作的基础上再接再厉。

<!-- English original
However, maintaining a generic solution that works for many teams can become a strain on the resources of a team that should be focusing on the actual product. At this time, it makes sense to hand over the technology to a team oriented toward maintaining the common technological basis. A dedicated team was founded to support the common backend framework for JVM-based languages. Monitoring is one of the main “products” of the ProdEng team, mostly in the form of templates and automation for running Prometheus.
-->

但是，维护适用于许多团队的通用解决方案可能会对应该专注于实际产品的团队的资源造成压力。在这个时候，将技术交给一个致力于维护共同技术基础的团队是有意义的。成立了一个专门的团队来支持基于 JVM 的语言的通用后端框架。监控是 Prodeng 团队的主要“产品”之一，主要以模板和运行 Prometheus 的自动化形式。

<!-- English original
Shared components can go a long way and make teams autonomous in areas that are often guarded by dedicated teams providing them as a service. How far you want to go in this is up to you. For SoundCloud, ProdEng provides the deployment platform to all teams as a service. It is, however, not mandatory to use it—certain applications live outside of it by choice of the teams that maintain them.<a id="ref-idm45637754952040"></a>
-->

共享组件可以走很长的路，使团队在通常由提供服务的专门团队保护的区域中自主。你想在这方面走多远取决于你。对于 SoundCloud，Prodeng 为所有团队提供部署平台即服务。但是，使用它不是强制性的——通过选择维护它们的团队，某些应用程序存在于它之外。<a id="ref-idm45637754952040"></a>

<!-- English original
<a id="ref-getting_buy-in"></a>
-->

<a id="ref-getting_buy-in"></a>

<!-- English original
### Getting Buy-In
-->

### 获得买入

<!-- English original
<a id="ref-ch06.html17"></a>There is a common theme in the way in which Google ensures SRE practices are followed. <a id="ref-idm45637754936760"></a>Rather than enforcing “golden rules,” the preferred way is to create an incentive structure that aligns following best practices with the natural desire of an engineer to increase their own efficiency and productivity. The result is a low-overhead self-regulation. The proverbial example is the introduction of error budgets<sup><a id="ref-ch07ftnref8-marker"></a>[8](#ref-ch07ftnref8)</sup> rather than SRE-mandated stop gaps for releases. Where the self-regulation is not sufficient, a Google SRE team does not need intervention of higher management, but can simply threaten to return the pager. The privilege of SRE support outweighs the burden of following rules.
-->

<a id="ref-ch06.html17"></a>Google 确保遵循 SRE 实践的方式有一个共同的主题。<a id="ref-idm45637754936760"></a> 与其执行“黄金规则”，不如制定一种激励结构，将遵循最佳实践的激励结构与工程师的自然愿望相结合，以提高他们自己的效率和生产力。结果是低开销的自我调节。众所周知的例子是引入错误预算<sup><a id="ref-ch07ftnref8-marker"></a>[8](#ref-ch07ftnref8)</sup>，而不是发布的 SRE 要求的停止间隙。在自我监管不充分的情况下，Google SRE 团队不需要更高的管理层干预，而只是威胁要退回寻呼机。SRE 支持的特权超过遵循规则的负担。

<!-- English original
Does that mean management support is not needed at all? On the contrary. Although error budgets or the “nuclear option” of returning the pager foster self-regulation, putting those mechanisms in place and making them work requires extraordinarily strong management support, capable of mandating top-down decisions if need be.<sup><a id="ref-ch07ftnref9-marker"></a>[9](#ref-ch07ftnref9)</sup>
-->

这是否意味着根本不需要管理支持？相反。尽管错误预算或返回寻呼机的“核选项”促进了自我调节，但将这些机制到位并使其工作需要非常强大的管理支持，如果需要，能够强制执行自上而下的决策。<sup><a id="ref-ch07ftnref9-marker"></a>[9](#ref-ch07ftnref9)</sup>

<!-- English original
Introducing SRE principles into an established organization will first face the challenge of how to get buy-in by management on the various levels before even getting to the problem of how to incentivize individual engineers.
-->

将 SRE 原则引入成熟的组织将首先面临如何通过各个层面的管理层获得支持的挑战，甚至在遇到如何激励个人工程师的问题之前。

<!-- English original
At SoundCloud, the situation was, again, a bit special. Autonomy of individual teams has been deeply rooted in our engineering culture from the beginning. <a id="ref-idm45637754928216"></a>[Conway’s law](https://en.wikipedia.org/wiki/Conway%27s_law) was often quoted when it came to rationalizing our move to a microservices architecture, but it was also used in reverse to justify the team autonomy as a good fit for our engineering approach. This aspect of our engineering culture was both good and bad for the introduction of SRE principles. The good part was that there was little resistance to overcome. Senior management was, in general, very open to experiments and welcomed any attempt to tackle our increasing reliability problems. The bad part was that centrally introducing and enforcing any rules or even a framework like error budgets was difficult. Getting buy-in from team leads, who cherished their autonomy, was difficult, not to mention individual engineers. This problem was not limited to SRE practices.
-->

在 SoundCloud，情况又有点特别。各个团队的自主权从一开始就深深植根于我们的工程文化。<a id="ref-idm45637754928216"></a>[Conway 定律](https://en.wikipedia.org/wiki/Conway%27s_law)在合理化我们的微服务架构时经常被引用，但它也被反向使用，以证明团队自主权适合我们的工程方法。我们工程文化的这一方面对引入 SRE 原则有好有坏。好的部分是几乎没有抵抗力可以克服。总的来说，高级管理层对实验非常开放，并欢迎任何试图解决我们日益增长的可靠性问题的尝试。不好的部分是很难集中引入和执行任何规则，甚至是像错误预算这样的框架。获得珍惜自主权的团队领导的支持是很困难的，更不用说个别工程师了。这个问题不仅限于 SRE 实践。

<!-- English original
Enforcing anything that is contrary to your engineering culture is usually a bad idea, not only because you (hopefully) like your own culture. It’s much better if you can alter your approaches so that they play well with the existing culture or even gently encourage an organic cultural evolution toward a more mature organization.
-->

执行任何与您的工程文化相反的事情通常是一个坏主意，不仅仅是因为您（希望）喜欢自己的文化。如果你能改变你的方法，让它们与现有文化相得益彰，甚至温和地鼓励有机的文化演变向更成熟的组织发展，那就更好了。

<!-- English original
<a id="ref-idm45637754929480"></a>The episode of embedded SREs that we described earlier is a perfect case study. Nobody really opposed the idea. However, there was an implicit expectation that every individual team would independently change its proven habits to make good use of its embedded SRE. In hindsight, that was overly optimistic. Even during the era of the Platforms team, a frequent complaint by engineers on the team was that their advice was ignored or not even requested in the first place. Both cases prove that change is impossible if there is no incentive structure in place to drive it.
-->

<a id="ref-idm45637754929480"></a>我们之前描述的嵌入式 SRE 事件是一个完美的案例研究。没有人真正反对这个想法。然而，有一种隐含的期望，即每个团队都会独立地改变其已证明的习惯，以充分利用其嵌入的 SRE。事后看来，这过于乐观。即使在平台团队的时代，团队中的工程师也经常抱怨他们的建议被忽略甚至没有被要求。这两种情况都证明，如果没有激励结构来推动变革，那么改变是不可能的。

<!-- English original
Similar to Google SRE, we needed to create an incentive structure and self-regulation rather than mandating strict rules. However, for doing so, we could not rely on centralized decisions and guidance; rather, we had to embrace a cultural environment that is very open to experiments and innovation and highly values team autonomy.
-->

与 Google SRE 类似，我们需要创建一个激励结构和自我调节，而不是强制执行严格的规则。然而，为此，我们不能依赖集中的决策和指导；相反，我们必须拥抱一个对实验和创新非常开放并高度重视团队自主权的文化环境。

<!-- English original
In the success stories that we’ve related in this chapter, you can see the repeating pattern of teams gaining <em>more</em> autonomy by following the new ways: by taking their own pager, they took things into their own hands. Subsequently, they could make better trade-offs between features and stability. By adopting the common deployment platform, they could push changes more quickly and reduce operational overhead at the same time. Introducing modern monitoring practices not only helped to detect and resolve outages, but enabled entirely new ways of debugging and optimizing code. Monitoring is seen as a necessary evil in many places. At SoundCloud, it is by now almost seen as a privilege to have tools like Prometheus well integrated in the infrastructure, with direct support by domain experts in the ProdEng team.
-->

在我们在本章中提到的成功案例中，您可以看到团队的重复模式通过遵循新的方式获得 <em>更多</em> 自主性：通过使用自己的寻呼机，他们将事情掌握在自己手中。随后，它们可以在功能和稳定性之间做出更好的权衡。通过采用通用部署平台，他们可以更快地推动变革并同时减少运营开销。引入现代监控实践不仅有助于检测和解决中断问题，而且启用了全新的调试和优化代码方法。在许多地方，监控被视为必要的邪恶。在 SoundCloud，现在几乎被视为一种荣幸，能够在基础设施中得到 Prometheus 的集成，并得到 Prodeng 团队领域专家的直接支持。

<!-- English original
Some other helpful aspects of our engineering culture have evolved over time:
-->

随着时间的推移，我们的工程文化的其他一些有用的方面已经发展：

<!-- English original
- There is a strong notion of “learning from one another,” which sometimes counteracts or even supersedes the desire for autonomy. Soliciting and receiving help from others has always been an important part of the SoundCloud experience, but has become even more important over time. Opportunities to learn, like internal tech talks or the postmortem reviews, are well received, even without coercion by management.
- Perhaps related to the previous point, “leading by example” often works well after success has been proven. For example, the adoption of Prometheus initially required a lot of hard persuasion. It only gained traction after monitoring as the base of Dickerson’s Hierarchy of Reliability was sufficiently established to visibly improve our availability.
- The lack of alignment and cooperation between teams became a constant topic of complaint during retrospectives. At some point, the collective consciousness of the company gained the insight that <em>some</em> agreement to common practices is strictly necessary. The stronger alignment was certainly helping our SRE efforts but had a much broader impact on many aspects of engineering at SoundCloud<a id="ref-idm45637754910696"></a>.<a id="ref-idm45637754915224"></a>
-->

- “互相学习”有一种强烈的概念，有时会抵消甚至取代对自主的渴望。向他人征求和接受帮助一直是 SoundCloud 体验的重要组成部分，但随着时间的推移变得更加重要。即使没有管理层的强制，学习机会，例如内部技术讲座或事后复盘评论，也很受欢迎。
- 也许与上一点有关，“以身作则”通常在成功得到证明后效果很好。例如，Prometheus 的采用最初需要大量的硬说服力。它只是在监测后才获得牵引力，因为迪克森的可靠性层次结构的基础得到了充分建立，可以明显提高我们的可用性。
- 团队之间缺乏对齐和合作成为回顾期间不断抱怨的话题。在某些时候，公司的集体意识获得了 <em>一些</em> 对共同实践的一致性是绝对必要的。更强大的对齐肯定有助于我们的 SRE 努力，但对 SoundCloud 的工程的许多方面产生了更广泛的影响<a id="ref-idm45637754910696"></a>。<a id="ref-idm45637754915224"></a>

<!-- English original
<a id="ref-conclusion-id00001"></a>
-->

<a id="ref-conclusion-id00001"></a>

<!-- English original
## Conclusion
-->

## 小结

<!-- English original
For developers at Google, one of the most attractive aspects of getting SRE support is freedom from the operational burden. At first glance, we did exactly the opposite: instead of relieving developers of the operational burden, we put them in charge of it. However, while doing so, we embraced <em>the</em> fundamental principle of SRE all the more: “SRE is what happens when you ask a software engineer to design an operations team.”<sup><a id="ref-ch07ftnref10-marker"></a>[10](#ref-ch07ftnref10)</sup>
-->

对于 Google 的开发人员来说，获得 SRE 支持的最有吸引力的方面之一是摆脱运营负担。乍一看，我们完全相反：我们没有让开发商减轻运营负担，而是让他们负责。然而，在这样做的同时，我们更接受了<em>SRE 的</em>基本原则：“当你要求软件工程师设计一个运营团队时，会发生什么。”<sup><a id="ref-ch07ftnref10-marker"></a>[10](#ref-ch07ftnref10)</sup>

<!-- English original
The bottom line is that, in SoundCloud’s scenario of a mid-sized engineering organization in charge of a relatively broad and diverse spectrum of features, dedicated SRE teams might not work out as intended. But even without dedicated SRE teams, you can, and in fact must, apply SRE principles, precisely because your software engineers must wear an SRE hat during a good chunk of their work. Comprehensive monitoring, low-noise alerting, and decent operational documentation reduce the workload so that features can be shipped without offloading operations to another team; preferring certain platforms and a common postmortem process foster cohesion and exchange of knowledge; and a well-placed team in a consultative role does not need veto powers to maintain availability.
-->

底线是，在 SoundCloud 的一个中型工程组织负责相对广泛和多样化的功能的场景中，专门的 SRE 团队可能无法按预期进行。但即使没有专门的 SRE 团队，您也可以而且实际上必须应用 SRE 原则，正是因为您的软件工程师必须在他们的大部分工作中都戴上 SRE 帽子。全面的监控、低噪声告警和体面的操作文档可减少工作量，从而无需将操作卸载给另一个团队，即可将功能运送到另一个团队；更喜欢某些平台和共同的事后复盘流程促进知识的凝聚力和交流；一个担任咨询职务的团队不需要否决权来维持可用性。

<!-- English original
<a id="ref-recommended_reading-id00002"></a>
-->

<a id="ref-recommended_reading-id00002"></a>

<!-- English original
## Further Reading
-->

## 延伸阅读

<!-- English original
- Some of the initial impulses for these developments came from former Googlers, many of them SREs. The context from which they came from is well explained in [<em>Site Reliability Engineering: How Google Runs Production Systems</em>](https://landing.google.com/sre/book.html).
- Our postmortem process is based on the one developed at Etsy in the early 2010s. A good starting point is [the blog post](https://codeascraft.com/2012/05/22/blameless-postmortems/) that popularized it. More in-depth, Etsy has also published a [“Debriefing Facilitation Guide”](https://codeascraft.com/2016/11/17/debriefing-facilitation-guide/). A notable differences in our version of this process is that we do not hold separate meetings for every incident.
- Decoupling production readiness reviews from the initial release of a feature was inspired by Susan Fowler’s [<em>Production-Ready Microservices</em>](http://shop.oreilly.com/product/0636920053675.do) (O’Reilly, 2016)<em>.</em> Until its release, we had struggled to come up with a definition of “good” services that would not be seen as a burden. Although we place much less emphasis on standardization, the book provides a good starting point for questions to consider when building or owning a service.<a id="ref-idm45637754895928"></a><a id="ref-idm45637754897112"></a><a id="ref-idm45637754893160"></a>
-->

- 这些发展的一些最初冲动来自前 Google 人，其中许多是 SRE。它们来自的上下文在 [<em>SRE 中很好地解释了：Google 如何运行生产系统</em>](https://landing.google.com/sre/book.html)。
- 我们的事后复盘工艺基于 2010 年代初期在 Etsy 开发的工艺。一个好的起点是[推广它的博客文章](https://codeascraft.com/2012/05/22/blameless-postmortems/)。更深入地，Etsy 还发布了 [“汇报促进指南”](https://codeascraft.com/2016/11/17/debriefing-facilitation-guide/)。我们这一过程的一个显着差异是，我们不会为每一个事件举行单独的会议。
- 将生产就绪性评论从功能的初始版本中解耦，灵感来自 Susan Fowler 的 [<em>生产就绪微服务</em>](http://shop.oreilly.com/product/0636920053675.do)（O'Reilly，2016)<em>.</em> 在它发布之前，我们一直在努力提出一个不会被视为负担的“好”服务的定义。尽管我们对标准化的重视程度要低得多，但本书为构建或拥有服务时要考虑的问题提供了一个很好的起点。<a id="ref-idm45637754895928"></a><a id="ref-idm45637754897112"></a><a id="ref-idm45637754893160"></a>

<!-- English original
<a id="ref-idm45637754891464"></a>
-->

<a id="ref-idm45637754891464"></a>

<!-- English original
## Contributor Bios
-->

## 贡献者经历

<!-- English original
Björn Rabenstein is a production engineer at SoundCloud and a Prometheus developer. Previously, Björn was a site reliability engineer at Google and a number cruncher for science.
-->

Björn Rabenstein 是 SoundCloud 的生产工程师和 Prometheus 开发人员。此前，Björn 是 Google 的 SRE 工程师和科学数字运算师。

<!-- English original
Matthias Rampke joined SoundCloud in 2011 to help with internal IT. As part of the Systems and Production Engineering teams, he has been operating, debugging, and frequently restarting the glue that holds SoundCloud together since 2013.
-->

Matthias Rampke 于 2011 年加入 SoundCloud 以帮助内部 IT。作为系统和生产工程团队的一员，自 2013 年以来，他一直在运行、调试和频繁重启将 SoundCloud 整合在一起的胶水。

<!-- English original
## Notes
-->

## 注释

<!-- English original
<a id="ref-ch07ftnref1"></a><sup>[1](#ref-ch07ftnref1-marker)</sup> The [SoundCloud backstage blog](https://developers.soundcloud.com/blog/) is a good starter to learn more.
-->

<a id="ref-ch07ftnref1"></a><sup>[1](#ref-ch07ftnref1-marker)</sup> [SoundCloud 后台博客](https://developers.soundcloud.com/blog/) 是了解更多信息的良好入门。

<!-- English original
<a id="ref-ch07ftnref2"></a><sup>[2](#ref-ch07ftnref2-marker)</sup> <em>Site Reliability Engineering: How Google Runs Production Systems</em>, [Chapter 11](https://landing.google.com/sre/book/chapters/being-on-call.html).
-->

<a id="ref-ch07ftnref2"></a><sup>[2](#ref-ch07ftnref2-marker)</sup> <em>SRE：Google 如何运行生产系统</em>, [第 11 章](https://landing.google.com/sre/book/chapters/being-on-call.html).

<!-- English original
<a id="ref-ch07ftnref3"></a><sup>[3](#ref-ch07ftnref3-marker)</sup> Ibid., Introduction (p. 125).
-->

<a id="ref-ch07ftnref3"></a><sup>[3](#ref-ch07ftnref3-marker)</sup> 同上，简介（第 125 页）。

<!-- English original
<a id="ref-ch07ftnref4"></a><sup>[4](#ref-ch07ftnref4-marker)</sup> Ibid., [Chapter 5](http://bit.ly/2LQ4XMQ)
-->

<a id="ref-ch07ftnref4"></a><sup>[4](#ref-ch07ftnref4-marker)</sup> 同上，[第 5 章](http://bit.ly/2LQ4XMQ)

<!-- English original
<a id="ref-ch07ftnref5"></a><sup>[5](#ref-ch07ftnref5-marker)</sup> Because of our background in Ruby, we chose Chef for configuration management early on. Ruby services were usually deployed using Capistrano. As we began experimenting with alternatives to the Ruby on Rails monolith, many more technologies and methods came into play.
-->

<a id="ref-ch07ftnref5"></a><sup>[5](#ref-ch07ftnref5-marker)</sup> 由于我们在 Ruby 的背景，我们很早就选择了 Chef 进行配置管理。Ruby 服务通常使用 Capistrano 部署。当我们开始尝试使用 Ruby on Rails Monolith 的替代品时，更多的技术和方法开始发挥作用。

<!-- English original
<a id="ref-ch07ftnref6"></a><sup>[6](#ref-ch07ftnref6-marker)</sup> <em>Site Reliability Engineering: How Google Runs Production Systems</em>, [Figure 3-1](https://landing.google.com/sre/book/chapters/part3.html#fig_part-practices_reliability-hierarchy).
-->

<a id="ref-ch07ftnref6"></a><sup>[6](#ref-ch07ftnref6-marker)</sup> <em>SRE：Google 如何运行生产系统</em>，[图 3-1](https://landing.google.com/sre/book/chapters/part3.html#fig_part-practices_reliability-hierarchy)。

<!-- English original
<a id="ref-ch07ftnref7"></a><sup>[7](#ref-ch07ftnref7-marker)</sup> <em>Site Reliability Engineering: How Google Runs Production Systems</em>, [Chapter 15](https://landing.google.com/sre/book/chapters/postmortem-culture.html).
-->

<a id="ref-ch07ftnref7"></a><sup>[7](#ref-ch07ftnref7-marker)</sup> <em>SRE：Google 如何运行生产系统</em>, [第 15 章](https://landing.google.com/sre/book/chapters/postmortem-culture.html).

<!-- English original
<a id="ref-ch07ftnref8"></a><sup>[8](#ref-ch07ftnref8-marker)</sup> <em>Site Reliability Engineering: How Google Runs Production Systems</em>, [Chapters 1](https://landing.google.com/sre/book/chapters/introduction.html) and [3](https://landing.google.com/sre/book/chapters/embracing-risk.html).
-->

<a id="ref-ch07ftnref8"></a><sup>[8](#ref-ch07ftnref8-marker)</sup> <em>SRE：Google 如何运行生产系统</em>、[第 1](https://landing.google.com/sre/book/chapters/introduction.html) 章和 [3](https://landing.google.com/sre/book/chapters/embracing-risk.html)。

<!-- English original
<a id="ref-ch07ftnref9"></a><sup>[9](#ref-ch07ftnref9-marker)</sup> <em>Site Reliability Engineering: How Google Runs Production Systems</em>, [Chapter 1](https://landing.google.com/sre/book/chapters/introduction.html) (p. 7).
-->

<a id="ref-ch07ftnref9"></a><sup>[9](#ref-ch07ftnref9-marker)</sup> <em>SRE：Google 如何运行生产系统</em>，[第 1](https://landing.google.com/sre/book/chapters/introduction.html) 章（第 7 页）。

<!-- English original
<a id="ref-ch07ftnref10"></a><sup>[10](#ref-ch07ftnref10-marker)</sup> Ben Treynor in <em>Site Reliability Engineering: How Google Runs Production Systems</em>, [Chapter 1](https://landing.google.com/sre/book/chapters/introduction.html)
-->

<a id="ref-ch07ftnref10"></a><sup>[10](#ref-ch07ftnref10-marker)</sup> <em>SRE 中的 Ben Treynor：Google 如何运行生产系统</em>，[第 1 章](https://landing.google.com/sre/book/chapters/introduction.html)
