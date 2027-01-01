{
  "title": "第 13 章　Facebook 的生产工程",
  "heading": "第 13 章　Facebook 的生产工程",
  "weight": 19,
  "translationKey": "seeking-sre/13-production-engineering-at-facebook",
  "source": "https://learning.oreilly.com/library/view/seeking-sre/9781491978856/ch13.html",
  "previous": "12-devops-and-sre-voices-from-the-community",
  "following": "14-00-part-ii-near-edge-sre"
}

> **机器翻译**：本页为机器翻译初稿，部分内容已校订。

<!-- English original
# Chapter 13. Production Engineering at Facebook
-->

<!-- English original
<a id="ref-production_engineering_at_facebook"></a>
-->

<a id="ref-production_engineering_at_facebook"></a>

<!-- English original
<em><a id="ref-ch13.html0"></a><a id="ref-ch13.html1"></a><a id="ref-ch13.html2"></a><a id="ref-ch13.html3"></a><em>A discussion with Pedro Canahuati, Facebook, and David N. Blank-Edelman</em></em>
-->

<em><a id="ref-ch13.html0"></a><a id="ref-ch13.html1"></a><a id="ref-ch13.html2"></a><a id="ref-ch13.html3"></a><em>与 Pedro Canahuati、Facebook 和 David N. Blank-Edelman 的讨论</em></em>

<!-- English original
<strong>David:</strong> What’s production engineering?
-->

<strong>David：</strong> 什么是生产工程？

<!-- English original
<strong>Pedro:</strong> Philosophically, production engineering stems from the belief that operational problems should be solved through software solutions and that the engineers who are actually building the software are the best people to operate that software in production.
-->

<strong>Pedro：</strong> 从哲学上讲，生产工程源于这样一种信念，即运营问题应该通过软件解决方案解决，并且实际构建软件的工程师是在生产中操作该软件的最佳人才。

<!-- English original
In the early days of software, a developer who wrote the code also debugged and fixed it. Sometimes, they even had to dive into hardware issues. Over the years, with the advent of remote software systems, the internet, and large data centers, this practice changed dramatically. Today, it’s still common to see software engineers writing and developing applications, then handing off their code to a QA team for testing, and then handing that off to another team for deploying and debugging. In some environments, a release engineering team is responsible for deploying code and an operations team ensures the system is stable and responds to alerts. This works fairly well when QA and operations have the knowledge required to fix problems, and when the feedback loops between the teams are healthy. When this isn’t the case, fixing and/or debugging production issues needs to work its way back to the software engineers, and this workflow can significantly delay fixes. At Facebook, our production engineering \[PE\] team is simply bringing back the concept of integrating software engineering \[SWE\] and operations.
-->

在软件的早期，编写代码的开发人员也对其进行了调试和修复。有时，他们甚至不得不深入研究硬件问题。多年来，随着远程软件系统、互联网和大型数据中心的出现，这种做法发生了巨大变化。今天，软件工程师编写和开发应用程序，然后将他们的代码交给 QA 团队进行测试，然后将其交给另一个团队进行部署和调试仍然很常见。在某些环境中，发布工程团队负责部署代码，运营团队确保系统稳定并响应告警。当 QA 和操作具备解决问题所需的知识以及团队之间的反馈循环健康时，这非常有效。情况并非如此，修复和/或调试生产问题需要回到软件工程师的工作范围内，并且此工作流程可能会显着延迟修复。在 Facebook，我们的生产工程 \[PE\] 团队只是将软件工程 \[SWE\] 和运营集成的概念带回。

<!-- English original
We started the PE model a few years ago to focus on building a more collaborative culture between the software engineering and operations teams. Our goal is to ensure that Facebook’s infrastructure is healthy and our robust community of users can access the platform at any hour. The PE team is a critical component in accomplishing this through automation, writing new tools to make operations easier for everyone, performance analysis, hardcore systems debugging, firefighting when necessary and by teaching others how to run their systems themselves. Facebook engineering has built common infrastructure that everyone uses to build and deploy software. Facebook’s infrastructure has grown organically over the years, and while I’m confident that we will solve many of the operational problems we have today, we still haven’t. Production engineers help bridge this gap to ensure teams can get back to solving the hard software problems we face and spend as little time as possible on operational problems.
-->

几年前，我们开始使用 PE 模型，专注于在软件工程和运营团队之间建立更具协作性的文化。我们的目标是确保 Facebook 的基础设施健康，我们强大的用户社区可以随时访问该平台。PE 团队是通过自动化、编写新工具以使每个人的操作更容易、性能分析、硬核系统调试、必要时的消防以及通过教其他人如何运行自己的系统来实现这一目标的关键组成部分。Facebook Engineering 建立了每个人都用来构建和部署软件的通用基础设施。多年来，Facebook 的基础设施不断增长，虽然我相信我们将解决我们今天遇到的许多运营问题，但我们仍然没有。生产工程师帮助弥合这一差距，以确保团队能够重新解决我们面临的困难软件问题，并在运营问题上花费尽可能少的时间。

<!-- English original
The PE team not only writes code to minimize operational complexity, but also debugs hard problems in live production that impact billions of people around the world—from backend services like Facebook’s Hadoop data warehouses, to frontend services like News Feed, to infrastructure components like caching, load balancing, and deployment systems. PE, working side by side with SWE, keeps Facebook running. The team also helps software engineers understand how their software interacts with its environment.
-->

PE 团队不仅编写代码以最大限度地减少操作复杂性，还调试实时生产中影响全球数十亿人的难题，从 Facebook 的 Hadoop 数据仓库等前端服务，到新闻提要等前端服务，再到缓存、负载均衡和部署系统等基础设施组件。PE 与 SWE 并肩工作，让 Facebook 保持运转。该团队还帮助软件工程师了解他们的软件如何与环境交互。

<!-- English original
Think of production engineering as the intersection of large-scale manufacturing (hardware, automotive, industrial, etc.), expert engineering, and good operational management. A production engineer typically has wide knowledge of engineering practices and is aware of the challenges related to production operations. The goal of PE is to ensure production is running in the smoothest way. A great analogy to our role is that of a production line for manufacturing automobiles. A team of designers creates the car, a team of engineers builds the hardware and another team is responsible for the automation that puts it all together. When this process breaks, a production engineer steps in with knowledge of the whole flow of the production line, including everything upstream and downstream. They understand how the automobile was designed, how it’s supposed to function, and what the software used to build it is supposed to do. Armed with this knowledge, production engineers can troubleshoot, diagnose, and fix the issue if they need to, and they also work with the entire team to prevent it from happening in the future.
-->

将生产工程视为大型制造（硬件、汽车、工业等）、专业工程和良好的运营管理的交叉点。生产工程师通常对工程实践有广泛的了解，并了解与生产操作相关的挑战。PE 的目标是确保生产以最顺畅的方式运行。与我们的角色的一个很好的类比是生产汽车的生产线。一个设计师团队创造汽车，一个工程师团队构建硬件，另一个团队负责将它们组合在一起的自动化。当这个过程中断时，生产工程师会在生产线的整个流程中加入，包括上游和下游的一切。他们了解汽车的设计方式、它应该如何运作以及用于构建它的软件应该做什么。有了这些知识，生产工程师可以根据需要对问题进行故障排查、诊断和修复，并且他们还与整个团队合作以防止将来发生。

<!-- English original
At Facebook, production engineers are not line operators, but they do know how everything in the line actually operates. For example, when software is responding to user traffic, or even when it’s failing, production engineers are often the ones who best understand how the code interacts with its environment, how to fix and improve it, and how to make it performant over time.
-->

在 Facebook，生产工程师不是生产线运营商，但他们确实知道生产线中的一切实际上是如何运作的。例如，当软件响应用户流量时，甚至在失败时，生产工程师通常是最了解代码如何与环境交互、如何修复和改进以及如何使其性能随时间推移的人。

<!-- English original
<strong>David:</strong> <a id="ref-ch13.html4"></a>Can you say a little bit more about the origin story of PE?
-->

<strong>David：</strong> <a id="ref-ch13.html4"></a>你能多说一点体育的起源故事吗？

<!-- English original
<strong>Pedro:</strong> During its early years, Facebook applied the then-industry-accepted approach to operating its production website and services via a dedicated operations team. The operations team consisted of separate Site Reliability Engineering \[SRE\] and <a id="ref-ch13.html5"></a>Application Operations \[AppOps\] teams.
-->

<strong>Pedro：</strong> 在其早期，Facebook 应用了当时行业认可的方法，通过专门的运营团队运营其生产网站和服务。运营团队由单独的 SRE \[SRE\] 和 <a id="ref-ch13.html5"></a>应用操作 \[APPOS\] 团队组成。

<!-- English original
The SRE team had more in common with a traditional communications provider’s network operations center \[NOC\] than it did with solving operations problems through software. At the time, a team of less than 20 monitored the systems infrastructure for issues, reacted to alerts, and triaged problems using a three-tier escalation process with the support of AppOps. SRE worked in three shifts to provide 24/7 coverage. AppOps, on the other hand, was a small set of individuals already embedded within Software Engineering \[SWE\] teams. The model back then was effectively one AppOps engineer per service (for example, newsfeed, ads, web chat, search, data infrastructure) with a ratio of production engineers to software engineers of approximately 1:10 but could range as high as 1:40. Sometimes, there was one AppOps engineer assigned to multiple services. For example, data warehouse and centralized logging systems had one embedded AppOps engineer. Early on, AppOps was able to understand the full application stack well enough to react to and resolve outages quickly.
-->

SRE 团队与传统通信提供商的网络运营中心 \[NOC\] 的共同点比通过软件解决运营问题的方式要多。当时，一个不到 20 人的团队在 APPOS 的支持下，使用三层升级流程监控系统基础设施的问题、对告警和分类问题的反应。SRE 分三个班次提供 24/7 全天候覆盖。另一方面，Appops 是一小群已经嵌入到软件工程 \[SWE\] 团队中的人。当时该模型实际上是每项服务的一名 Appops 工程师（例如，新闻源、广告、网络聊天、搜索、数据基础设施），生产工程师与软件工程师的比例约为 1:10，但范围可能高达 1:40。有时，有一位 Appops 工程师被分配到多个服务。例如，数据仓库和集中式日志系统有一名嵌入式 APPOS 工程师。早期，Appops 能够很好地了解完整的应用程序堆栈，以快速响应和解决中断问题。

<!-- English original
Even though the SRE team was supposed to be engaged with SWE teams developing software, SRE was often absent in the early development process and regularly found out about new software changes or new services being built as they were being deployed. The relationship between SRE, AppOps, and SWE wasn’t strong. The SRE team also had to juggle the additional responsibility of lighting up new data centers and ensuring capacity needs were met during peak traffic hours. SRE ensured capacity needs were met by shifting users’ loads across multiple data centers using web interfaces on enterprise-level load balancers. There was some level of automation happening through ad hoc shell scripting and lightweight tooling that incorporated APIs from these devices or from in-house written code bases.
-->

尽管 SRE 团队应该与开发软件的 SWE 团队合作，但在早期开发过程中经常缺席 SRE，并经常在部署时发现新的软件更改或正在构建的新服务。SRE、APPOS 和 SWE 之间的关系并不强。SRE 团队还必须兼顾照亮新数据中心并确保在交通高峰时满足容量需求的额外责任。通过使用企业级负载均衡器上的 Web 界面在多个数据中心中转移用户负载来满足 SRE 的容量需求。通过 Ad Hoc Shell 脚本和轻量级工具集成了来自这些设备的 API 或内部编写的代码库，实现了某种程度的自动化。

<!-- English original
While the SRE, AppOps, and SWE teams focused on scaling the website and infrastructure for web-based services, users started transitioning from desktop to mobile, and the whole company was reprioritized to follow a mobile-first strategy. This significantly increased service complexity and accelerated the need to provision an ever-increasing amount of infrastructure. The scaling of Facebook’s services in a mobile world, combined with hyper-scale customer growth, overwhelmed the SRE and AppOps teams. The majority of the AppOps engineers had to be on call 24/7, and firefighting was the norm. As user growth and complexity increased, both SRE and AppOps were unable to focus on recruiting and couldn’t hire additional staff for months, pushing the teams further underwater.
-->

SRE、APPOS 和 SWE 团队专注于为基于 Web 的服务扩展网站和基础设施，用户开始从桌面过渡到移动设备，整个公司被重新优先考虑采用移动优先战略。这显着增加了服务的复杂性，并加速了提供越来越多的基础设施的需求。Facebook 服务在移动世界中的扩展性，加上超大规模的客户增长，压倒了 SRE 和 APPOS 团队。大多数 APPOS 工程师必须是值班 24/7，消防是常态。随着用户增长和复杂性的增加，SRE 和 APPOS 都无法专注于招聘，也无法在几个月内雇用额外的员工，从而推动团队进一步下水。

<!-- English original
Adding to an already challenging situation, infrastructure capacity was falling behind due to a lack of automated data center provisioning from the SRE team and the constant need to fix individual servers in production. Without the necessary automation to keep up with server failures and adding new clusters, we ended up in a capacity crunch. People were overwhelmed and experiencing burnout. A better approach was clearly needed. Our management team recognized that the operations team had not kept pace with changes in the business and that the current operating model was no longer adequate.
-->

加上已经具有挑战性的情况，由于 SRE 团队缺乏自动化数据中心配置以及不断需要修复生产中的各个服务器，基础设施容量正在落后。如果没有必要的自动化来跟上服务器故障并添加新集群，我们最终陷入了容量紧缩。人们不知所措并经历倦怠。显然需要更好的方法。我们的管理团队认识到，运营团队没有跟上业务的变化，目前的运营模式不再足够。

<!-- English original
The main challenges we faced were unclear expectations of the roles of SRE, AppOps, and SWE; an inability to balance firefighting, server failures, and turning up new capacity; weak credibility with the SWE teams when asking for changes in architecture.
-->

我们面临的主要挑战是对 SRE、APPOS 和 SWE 的作用的预期不明；无法平衡消防、服务器故障和增加新能力；在要求更改架构时，SWE 团队的可信度较弱。

<!-- English original
We first focused our efforts in clarifying the roles for SRE, AppOps, and SWE. We understood that we needed to be involved earlier in the software process and that the embedded model had a higher likelihood of effecting change. We also needed to establish stronger working relationships and credibility between the software and operations teams and ensure that the SWE teams had stronger ownership of their services.
-->

我们首先专注于澄清 SRE、Appops 和 SWE 的角色。我们了解到，我们需要更早地参与到软件过程中，并且嵌入式模型更有可能实现变革。我们还需要在软件和运营团队之间建立更牢固的工作关系和可信度，并确保 SWE 团队对他们的服务拥有更强的所有权。

<!-- English original
We executed a multistep reorganization and hired different types of engineers. To continue managing the growing infrastructure needs, we decided to split the SRE staff into two. We would retire the SRE moniker and stand up a new Site Reliability Operations \[SRO\] team, and we would expand the existing AppOps team with some members from the former SRE team. By moving key individuals from the former SRE team we were able to expand AppOps’ operational knowledge and staffing quickly and double the team’s size. Retiring the SRE moniker also helped change expectations from the SWE teams over time.
-->

我们执行了多步骤重组并聘请了不同类型的工程师。为了继续管理不断增长的基础设施需求，我们决定将 SRE 员工一分为二。我们将退出 SRE 名称并支持新的站点可靠性操作 \[SRO\] 团队，我们将与来自前 SRE 团队的一些成员一起扩展现有的 Appops 团队。通过从前 SRE 团队中转移关键人员，我们能够快速扩展 Appops 的运营知识和人员配备，并将团队的规模扩大一倍。随着时间的推移，退役 SRE 的绰号也有助于改变 SWE 团队的期望。

<!-- English original
SRO’s remit was to focus in two areas. The first was to continue the needed and noble effort of firefighting outages. The second was to build software and automation to reduce the human involvement in these efforts. We also moved some of the reorganized SREs into an SRO function focused on turning up new capacity.
-->

SRO 的职权范围是专注于两个领域。首先是继续进行消防中断所需和崇高的努力。第二个是构建软件和自动化，以减少人类对这些工作的参与。我们还将一些重组后的 SRE 转移到了一个专注于提高新能力的 SRO 功能。

<!-- English original
The discussions around expectations of these roles brought to light the fact that many SWEs didn’t have empathy for the role of these operational teams. Operations was a bit of a black box to many software engineers, and we needed to change this perception. The embedded model would help to make sure that the SWEs understood what it takes to operate a service at scale, and, later, as we embraced shared on-call, we would make space for SWEs to gain more empathy. However, we didn’t always have the credibility needed to influence the SWE teams to change the architecture to be more stable. Part of the problem was that SWE, SRO, and AppOps didn’t speak the same language of algorithms, concurrency, scalability, and efficiency that goes into building a distributed system. There were a few engineers in SRO and AppOps that had this knowledge, but it became clear that we needed additional individuals who were more like software engineers and also understood operations to help make this transition. As a first step, we actively recruited and hired several technical leaders with deep experience in operations and infrastructure, focusing heavily on candidates who demonstrated a strong cultural fit in addition to technical acumen. These new hires needed both algorithmic and practical coding skills in addition to an understanding of low-level systems and building distributed services. We also desired supportive communication and influence skills. We were successful in finding this type of engineer and adding them to both SRO and AppOps.
-->

围绕这些角色的期望的讨论揭示了许多瑞典人对这些运营团队的作用没有同情心的事实。对许多软件工程师来说，运营有点像黑匣子，我们需要改变这种看法。嵌入式模型将有助于确保 SWES 了解大规模运营服务所需的条件，后来，当我们接受共享值班时，我们将为 SWE 腾出空间以获得更多同理心。然而，我们并不总是具备影响 SWE 团队将架构更改为更稳定所需的可信度。部分问题是 SWE、SRO 和 APPOS 的算法、并发性、可扩展性和效率与构建分布式系统的效率不同。SRO 和 Appops 中有一些工程师拥有这些知识，但很明显，我们需要更多更像软件工程师并且了解运营的人来帮助实现这一转变。作为第一步，我们积极招聘和聘请了几位在运营和基础设施方面具有丰富经验的技术领导者，重点关注除了技术能力之外表现出强大文化契合的候选人。除了了解低级系统和构建分布式服务外，这些新员工还需要算法和实用的编码技能。我们还希望支持性沟通和影响技能。我们成功地找到了这种类型的工程师并将它们添加到 SRO 和 Appops 中。

<!-- English original
Changing the expectations for SRO and AppOps from SWEs is challenging. Engineers that had been at Facebook when SRE and AppOps had been established expected these teams to merely do firefighting and operational work <em>for</em> the SWE teams. A typical comment overheard in meetings when discussing remediation of issues during outages and ownership of stability would have been: “Well, that’s the AppOps job. I shouldn’t be doing this as a SWE.” Even though there were some SWE teams that had a culture of strong ownership of stability and did firefighting or worked on solving operational problems, many did not. We needed to change the expectation of what the operations teams did and we needed the SWEs to take ownership of their stability and operational issues in production.
-->

改变 SWE 对 SRO 和 Appops 的期望具有挑战性。当 SRE 和 APPOS 成立时，曾在 Facebook 的工程师期望这些团队仅进行消防和运营工作<em>为</em>瑞典队。在讨论中断期间问题的补救和稳定所有权时，在会议上无意中听到的典型评论是：“好吧，这就是 Appops 的工作。我不应该作为 SWE 这样做。” 尽管有一些 SWE 团队拥有强大的稳定所有权并进行消防或致力于解决运营问题，但许多团队没有。我们需要改变对运营团队所做工作的期望，我们需要 SWE 掌握他们在生产中的稳定性和运营问题。

<!-- English original
It wasn’t enough that we had changed our hiring practices to focus more on software engineering skills, in addition to network fundamentals, systems internals, and large-scale systems designs. In order to reset the expectation bit, we needed to rebrand. We decided to remove the word “Ops” from the “AppOps” name and became Production Engineering.
-->

除了网络基础、系统内部和大规模系统设计外，我们还改变了招聘实践，更多地关注软件工程技能是不够的。为了重置期望位，我们需要重新命名。我们决定从“appops”名称中删除“ops”一词，成为生产工程。

<!-- English original
Removing “Ops” from the name had two main outcomes:
-->

从名称中删除“操作”有两个主要结果：

<!-- English original
- It communicated to the rest of the company that we were an engineering team building software to solve operational problems, not just traditional operators of systems.
- It helped reset the notion that SWEs could just have their services run by some other ops team.
-->

- 它向公司的其他成员传达了我们是一个工程团队，可以构建软件来解决运营问题，而不仅仅是传统的系统运营商。
- 它帮助重新调整了瑞典人可以让其他运营团队运行他们的服务的概念。

<!-- English original
We still had one major hurdle to overcome related to ownership of stability and operational issues. As more SWEs and, now production engineers worked on scaling services, SRO continued to be an operational backstop during service outages and responded to alerts 24/7. SRO embarked on building an automation framework we named <a id="ref-idm45637753168952"></a>FBAR \[<strong>F</strong>ace<strong>B</strong>ook <strong>A</strong>uto <strong>R</strong>emediation\] that solved one of the main pain points at the time of running a service in production: removing failing servers and replacing them with healthy ones. SRO continued to grow while this system matured with a future eye of handing over this operational work to automation written by PEs and SWEs.
-->

在稳定性和运营问题的所有权方面，我们还有一个主要障碍需要克服。随着越来越多的 SWE 和现在生产工程师从事扩展服务，SRO 在服务中断期间继续成为运营支持，并 24/7 响应告警。SRO 着手构建一个我们命名为 <a id="ref-idm45637753168952"></a>FBAR \[<strong>F</strong>ACE<strong>B</strong>OOK <strong>A</strong>UTO 的自动化框架 <strong>R</strong>Emediation\] 解决了生产中运行服务时的主要痛点之一：删除失败的服务器并用健康的服务器替换它们。SRO 继续发展，同时该系统成熟，未来将这项运营工作交给由 PE 和 SWES 编写的自动化。

<!-- English original
After a few years of building up PE teams and hiring more SROs, the complexity of our infrastructure grew so much that our centralized SRO team no longer was able to comprehend how every service worked. Their ability to respond to outages became difficult, and SROs became worried that instead of fixing the issue, they may cause a new outage. We realized we needed to dissolve the SRO team and hand complete operational ownership 24/7 to the PE and SWE teams. SRO spent the next 18 months working with PEs and SWEs to write code that ran on FBAR to handle many of the server issues that required SRO response. Where we had PEs paired with SWEs, they created a shared on-call rotation. Where SWEs didn’t work with PEs, they took on-call ownership. At the end of these 18 months, the centralized SRO team was dissolved, and its members moved over to production engineering. It took about four years to complete the transition from SRE and AppOps to all production engineering<a id="ref-idm45637753190744"></a>.<a id="ref-idm45637753166360"></a>
-->

经过几年建立 PE 团队和雇用更多 SRO 后，我们基础设施的复杂性变得如此之大，以至于我们的集中式 SRO 团队无法再理解每项服务的运作方式。他们应对中断的能力变得困难，SRO 开始担心，他们可能会导致新的中断，而不是解决问题。我们意识到我们需要解散 SRO 团队并将 24/7 的完整运营所有权交给 PE 和 SWE 团队。SRO 在接下来的 18 个月中与 PES 和 SWES 一起编写了在 FBAR 上运行的代码，以处理许多需要 SRO 响应的服务器问题。在我们将 PES 与 SWES 配对的地方，他们创建了共享的值班轮换。在 SWES 不与 PES 合作的地方，他们接管了值班所有权。在这 18 个月结束时，集中式 SRO 团队解散，其成员转移到生产工程。从 SRE 和 APPOS 到所有生产工程的过渡花了大约四年的时间<a id="ref-idm45637753190744"></a>。<a id="ref-idm45637753166360"></a>

<!-- English original
<strong>David:</strong> Let’s talk a little bit about structures. Some SRE models have this notion that software teams get an SRE after a certain amount of work is completed by the SWEs. SREs are sourced from a completely separate group that is not part of the product group or the service group. They live in their own org. <a id="ref-ch13.html6"></a>How do you think of the organization around PE? How do production engineers relate to the larger org tree?
-->

<strong>David：</strong> 让我们谈谈结构。一些 SRE 模型有这样的概念，即软件团队在 SWE 完成一定数量的工作后获得 SRE。SRE 来自不属于产品组或服务组的完全独立组。他们生活在自己的组织中。<a id="ref-ch13.html6"></a>您如何看待 PE 周围的组织？生产工程师如何与较大的组织树联系起来？

<!-- English original
<strong>Pedro:</strong> Our model borrows from the separate organizational structure of some companies and the embedded nature of some SRE and operations teams, where they report into the product group or the business unit. We have a <em>centralized reporting</em> structure and a <em>decentralized seating</em> structure.
-->

<strong>Pedro：</strong> 我们的模型借鉴了一些公司的单独组织结构和一些 SRE 和运营团队的嵌入性质，在那里他们向产品组或业务部门报告。我们有 <em>集中报告</em> 结构和 <em>去中心化座位</em> 结构。

<!-- English original
The operations function needs to ensure that operations is running smoothly across all of the engineering functions. Sometimes, this may be hindered by competing priorities of the people who report to the highest C-level executive (for example, the CEO). In many companies, the highest-level operational executive (Head of Ops) usually wants to report to the CEO, and I believe this causes more problems than it solves. I believe the operational executive should instead report to the most senior software engineering executive (Head of Eng). This effectively makes the Head of Ops a peer to other software engineering groups instead of a peer to the Head of Eng. This also makes the Head of Eng responsible for the success of operations. When performance assessments are taken seriously, and if the operations team isn’t succeeding, then the engineering executive is not succeeding. This, in my opinion, fixes a lot of the dynamics of “Dev versus Ops” because Ops is now part of Dev.
-->

操作功能需要确保在所有工程功能中运行顺利运行。有时，向最高 C 级高管（例如 CEO）报告的人的竞争优先事项可能会阻碍这一点。在许多公司中，最高级别的运营主管（运营主管）通常想向首席执行官报告，我相信这会导致的问题多于解决的问题。我相信运营主管应该向最高级的软件工程主管（Eng 负责人）报告。这有效地使 OPS 的负责人成为其他软件工程组的同行，而不是对等到 ENG 的负责人。这也使 ENG 负责人对运营的成功负责。当认真对待绩效评估时，如果运营团队没有成功，那么工程主管就不会成功。在我看来，这修复了“开发与操作”的许多动态，因为 Ops 现在是 Dev 的一部分。

<!-- English original
<a id="ref-ch13.html7"></a>I recognize that there are a lot of larger companies out there that have splintered their operations teams and they each report into the head of their business unit. I’m sure in some cases this works, but it’s very hard to make that work well. What I’ve seen happen more often is that the head of a business unit forces the operational team to do their bidding and the escalation path is very muddy when it comes time to deal with a disagreement.
-->

<a id="ref-ch13.html7"></a>我认识到有很多大公司分裂了他们的运营团队，他们每个人都向他们的业务部门负责人报告。我确信在某些情况下这是有效的，但很难让它运作良好。我经常看到的是，业务部门的负责人迫使作战团队听从他们的报价，而升级路径在处理分歧时非常混乱。

<!-- English original
So, to prevent some of these dynamics, we kept a centralized reporting structure for these main reasons:
-->

因此，为了防止其中一些动态，我们保留了一个集中的报告结构，原因如下：

<!-- English original
**Flexibility**
-->

**灵活性**

<!-- English original
Our production engineers can work on hardware design, UI, backend software, and everything in between. For example, a production engineering team designed and built out a Faraday cage for wireless mobile phone testing. We developed a specialized rack with mobile devices where engineers can run their software on various types of mobile hardware and do on-device testing. The centralized reporting structure gives us the flexibility to set our own goals and decide what kind of work we “should do” versus being told what work needs to be done by the lead of a specific business unit. The headcount for people doing PE work is managed separately from the broader engineering headcount and so the leadership in PE can ensure this work won’t get reprioritized by the business lead who may have different priorities.
-->

我们的生产工程师可以从事硬件设计、UI、后端软件以及介于两者之间的所有工作。例如，一个生产工程团队设计并建造了一个用于无线手机测试的法拉第笼。我们开发了一个带有移动设备的专用机架，工程师可以在各种类型的移动硬件上运行他们的软件并进行设备测试。集中的报告结构使我们能够灵活地设定自己的目标，并决定我们“应该做什么”的工作，而不是被告知特定业务部门的领导需要做什么工作。从事体育工作的人的人数与更广泛的工程人员分开管理，因此 PE 的领导层可以确保这项工作不会被可能有不同优先事项的业务负责人重新确定优先级。

<!-- English original
**Motivation**
-->

**动机**

<!-- English original
PE managers are able to motivate their teams to get work done based on the problem they’re trying to solve, as opposed to focusing on shipping a product or service. There’s a qualitative and a quantitative aspect to evaluating production engineers, and certain things that motivate individuals in production engineering are not necessarily what motivates software engineers. The PE management team is able to give people the guidance to work on the context switching that operations-minded folks are really good at when it’s needed, and the ability to solve software engineering problems when it’s time to focus on them.
-->

体育经理能够激励他们的团队根据他们试图解决的问题完成工作，而不是专注于运输产品或服务。评估生产工程师有一个定性和定量的方面，而激励生产工程中个人的某些事情不一定是激励软件工程师的原因。PE 管理团队能够为人们提供指导，让他们在需要时，有运营头脑的人真正擅长的环境转换，以及在需要专注于软件工程问题时解决软件工程问题的能力。

<!-- English original
I’ve found that there are those, like me, who run toward a problem instead of away. I’m pretty sure one of the reasons I chose to not go the pure software route was because I enjoyed the context switching. I have found that even though the folks who like PE-type work may complain about context switching, they actually enjoy it. There’s also a certain adrenaline-like rush they get when they finally figure out that one little detail in the system that unblocked the problem, restored the service, and allowed everyone to breathe easily and get back to work. I’ve always found that the best way to hire and manage a PE is to figure out what excites them about this kind of work and hire managers who can understand this aspect of their personality. Having performed the same (or similar) type of role in the past more often than not increases the likelihood that these managers will be able to successfully motivate them. I’ve found, conversely, that many of the managers who really just want to think about algorithms and write pure software are challenged by how to manage and motivate PEs.
-->

我发现有些人，像我一样，跑向问题而不是离开。我很确定我选择不采用纯软件路线的原因之一是因为我喜欢上下文切换。我发现，即使喜欢 PE 类型工作的人可能会抱怨上下文切换，但他们实际上很喜欢它。当他们最终发现系统中的一个小细节消除了问题，恢复了服务，让每个人都能轻松呼吸并重新开始工作时，他们还会遇到某种肾上腺素样的冲动。我一直发现雇用和管理 PE 的最佳方式是弄清楚这类工作让他们兴奋的原因，并聘请了能够理解他们个性这方面的经理。过去执行过相同（或类似）类型的角色经常会增加这些经理成功激励他们的可能性。相反，我发现许多真正只想思考算法和编写纯软件的经理都面临着如何管理和激励 PE 的挑战。

<!-- English original
**Shared accountability with slight tension**
-->

**轻微紧张的共同责任**

<!-- English original
We hire external software engineers that may come from a traditional Dev-to-QA-to-Ops model and believe operations should do the things software engineers don’t want to do. A separate organizational structure creates a buffer for the production engineering leadership team between operational stability and features. The SWE and PE teams need to come together to build a stable, reliable, secure, efficient, and feature-rich service. If a software engineering manager and a production engineering manager have a disagreement, we need to make sure that they are working together to solve the problem. The software engineering manager can’t say to the PE team, “You should do all my operations work for me.” The production engineering manager also can’t say to the SWE team, “You should only work on stability and reliability.” There needs to be a balance between these two competing priorities. Our structure provides that healthy tension and shared accountability for doing what’s needed, not what might be defined by a single manager’s responsibility.
-->

我们聘请了可能来自传统开发到 QA 到 OPS 模型的外部软件工程师，并相信运营应该做软件工程师不想做的事情。单独的组织结构为生产工程领导团队在运营稳定性和特征之间创造了缓冲。SWE 和 PE 团队需要齐心协力，建立稳定、可靠、安全、高效和功能丰富的服务。如果软件工程经理和生产工程经理有分歧，我们需要确保他们共同努力解决问题。软件工程经理不能对 PE 团队说：“你应该为我做所有的操作。” 生产工程经理也不能对 SWE 团队说：“你应该只研究稳定性和可靠性。” 这两个相互竞争的优先事项之间需要平衡。我们的结构为做需要做的事情提供了健康的紧张和共同的责任感，而不是单一经理的责任所定义的。

<!-- English original
At Facebook, we have a saying: “code wins arguments.” We’ve applied a similar model to keep teams accountable when there’s disagreement between operational load and new features. When this happens, we bring the managers and tech leads of both SWE and PE together to discuss their views with senior leaders in their respective organizations. These managers and tech leads provide operational metrics that help us all understand what is not working in a system/service and what the team is going to prioritize to improve these metrics. The discussion also needs to touch on what features may be delayed based on this prioritization. This way, all the leaders understand the potential impact to the business and can make an informed decision. Ultimately, I and my counterparts on the SWE teams are held accountable by our manager to build systems that are feature-rich, stable, and operable. Since the org tree for all of us meets at the same level, if we don’t do our jobs, our performance suffers. This, in my opinion, gives us the best of both worlds.
-->

在 Facebook 上，我们有一句话：“代码赢得论点”。我们应用了一个类似的模型来让团队在运营负载和新功能之间存在分歧时保持责任。发生这种情况时，我们将 SWE 和 PE 的经理和技术主管聚集在一起，与各自组织的高级领导讨论他们的观点。这些经理和技术负责人提供了运营指标，帮助我们所有人了解系统/服务中不起作用的内容以及团队将优先考虑哪些方面以改进这些指标。讨论还需要触及基于此优先级可能延迟哪些功能。这样，所有领导者都了解对业务的潜在影响，并可以做出明智的决定。最终，我和我的 SWE 团队的同行被我们的经理追究责任，以构建功能丰富、稳定且可操作的系统。由于我们所有人的组织树在同一水平上相遇，如果我们不做我们的工作，我们的表现就会受到影响。在我看来，这给了我们两全其美的优势。

<!-- English original
The decentralized, embedded model gives us greater abilities to influence how services are built. PEs sit right next to their SWE peers. They go to their meetings and offsites; they’re available for hallway conversations and ad hoc discussions about architecture. Both the SWE and PE managers work on what the road map should look like for a service, what will make the service more reliable, and also what features are needed to enable growth. They compromise between features and stability.
-->

去中心化的嵌入式模型为我们提供了更大的能力来影响服务的构建方式。PES 就在他们的 SWE 同行旁边。他们去参加他们的会议和场外活动；它们可用于走廊对话和有关建筑的临时讨论。SWE 和 PE 经理都在研究服务的路线图应该是什么样子，是什么使服务更可靠，以及实现增长所需的功能。它们在功能和稳定性之间做出了妥协。

<!-- English original
With this embedded structure, the software team also gets the constant vigilance of the production engineers as well as the interaction of pointing out problems that are actively happening and need to be solved. When problems surface in production, both SWEs and PEs huddle together, shoulder to shoulder, solving the problem. When the software engineer is on call, the production engineer is sitting there with them, and the software engineer can also just lean over and ask, “Hey, I don’t know how to do this operation in production right now. Can you jump in with me, help me, and teach me how to do that so I can be more effective in the future?”
-->

借助这种嵌入式结构，软件团队还获得了生产工程师的持续警惕，以及指出正在积极发生和需要解决的问题的相互作用。当问题在生产中浮出水面时，SWES 和 PES 并肩并肩并肩解决问题。当软件工程师在值班时，生产工程师和他们坐在那儿，软件工程师也可以俯身问：“嘿，我现在不知道如何在生产中做这个操作。你能和我一起跳进去，帮助我，教我怎么做，这样我就可以做得更多未来有效？”

<!-- English original
I’m sure that this isn’t the only way that works and there are likely other organizational models that can perform in the same way and don’t need to have the same reporting structure with colocated people. This is the way that we’ve found works the best for us at Facebook<a id="ref-idm45637753140312"></a>.<a id="ref-idm45637753126600"></a>
-->

我敢肯定，这不是唯一有效的方式，并且可能还有其他组织模型可以以相同的方式执行并且不需要与位于同一地点的人具有相同的报告结构。这是我们在 Facebook<a id="ref-idm45637753140312"></a> 中找到最适合我们的方式。<a id="ref-idm45637753126600"></a>

<!-- English original
<strong>David:</strong> <a id="ref-idm45637753156040"></a><a id="ref-idm45637753154728"></a>You mentioned on-call earlier in the PE organization’s origin story, but I thought you said that the software engineers were on call, and the PEs were not on call. Is that always the case?
-->

<strong>David：</strong> <a id="ref-idm45637753156040"></a><a id="ref-idm45637753154728"></a>你在 PE 组织的起源故事中提到了值班，但我想你说软件工程师是值班，而 PES 不是值班。总是这样吗？

<!-- English original
<strong>Pedro:</strong> No, not always. A phrase I often use is: “if you write code and release it to production, <em>congratulations</em>, you own it.” This meant we needed to get SWEs to take responsibility for keeping their services up in production and also taking primary on-call. PE is not primary on-call for services we don’t own or build outright. We have a shared on-call model when we’re embedded with an SWE team and how that on-call rotation manifests itself is situational. In most cases, it’s a weekly rotation. There’s a software engineer on call for one week, then a PE on call the next week, and so forth. In some cases, due to cognitive load or because the infrastructure is currently harder to manage, some teams do shorter on-call rotations of a few days. We have only two scenarios where solely software engineers or production engineers are on call:
-->

<strong>Pedro：</strong> 不，并非总是如此。我经常使用的一个短语是：“如果你编写代码并将其发布到生产环境中，<em>恭喜</em>，你拥有它。” 这意味着我们需要让瑞典人承担起继续生产服务的责任，并进行主要的值班。PE 不是我们不拥有或直接构建的服务的主要接听电话。当我们嵌入 SWE 团队以及值班轮换如何表现出来时，我们有一个共享的值班模型是情境的。在大多数情况下，这是每周轮换。有一个软件工程师值班一周，然后是下周的 PE 值班，等等。在某些情况下，由于认知负荷或基础设施目前更难管理，一些团队在几天内进行更短的呼叫轮换。我们只有两种情况，只有软件工程师或生产工程师是值班的：

<!-- English original
- A software engineering team that doesn’t have embedded production engineers. In this scenario, they have no choice because they have to be on call for their service.
- Places in our environment where production engineers build everything end to end.
-->

- 一个没有嵌入式生产工程师的软件工程团队。在这种情况下，他们别无选择，因为他们必须为他们的服务而随叫随到。
- 在我们的环境中，生产工程师端到端地构建一切的地方。

<!-- English original
<strong>David:</strong> Like infrastructure, the DNS team, that sort of thing?
-->

<strong>David：</strong> 像基础设施，DNS 团队之类的东西？

<!-- English original
<strong>Pedro:</strong> Yes, exactly—PE actually owns a couple of pieces of infrastructure, like the software used to provision servers, or manage server replacements in production <a id="ref-idm45637753121272"></a>(FBAR). [FBAR](https://www.facebook.com/notes/facebook-engineering/making-facebook-self-healing/10150275248698920/) is an automated system that handles repetitive issues so that engineers (SWE and PE) can focus on solving and preventing larger, more complex site disruptions. We also built systems that automate service migrations during maintenance and another focused on turning up new clusters from scratch. We own and built the L4 load balancer that sits in between our L7 load balancer and our web servers. For the Faraday cage-like rack I mentioned earlier, we built [Augmented Traffic Control](http://facebook.github.io/augmented-traffic-control/) \[ATC\] that allows developers to test their mobile application across varying network conditions, easily emulating high-speed, mobile-carrier, and even severely impaired networks.
-->

<strong>Pedro：</strong> 是的，确切地说——PE 实际上拥有几块基础设施，例如用于配置服务器的软件，或管理生产中的服务器更换 <a id="ref-idm45637753121272"></a>(FBAR)。[FBAR](https://www.facebook.com/notes/facebook-engineering/making-facebook-self-healing/10150275248698920/) 是一个自动化系统，可处理重复性问题，因此工程师（SWE 和 PE）可以专注于解决和防止更大、更复杂的站点中断。我们还构建了在维护期间自动化服务迁移的系统，另一个专注于从头开始创建新集群。我们拥有并构建了位于我们的 L7 负载均衡器和 Web 服务器之间的 L4 负载均衡器。对于我前面提到的法拉第笼式机架，我们构建了[增强的流量控制](http://facebook.github.io/augmented-traffic-control/) \[ATC\]，允许开发人员在不同的网络条件下测试他们的移动应用程序，轻松模拟高速移动载体，甚至严重受损的网络。

<!-- English original
In these last few examples (and there are others), we are on call 100% of the time, because we’re the ones who built these systems. It follows the same model I described earlier where the team that built and deploys the software into production owns it, and the team that built it has the accountability to fix it when it breaks.
-->

在最后几个例子中（还有其他例子），我们有 100% 的时间是值班，因为我们是构建这些系统的人。它遵循我之前描述的相同模型，构建和部署软件到生产中的团队拥有它，而构建它的团队有责任在它中断时修复它。

<!-- English original
<strong>David:</strong> <a id="ref-idm45637753134328"></a>Given this structure, how do you manage the relationships between the PE org and other teams?
-->

<strong>David：</strong> <a id="ref-idm45637753134328"></a>鉴于这种结构，您如何管理 PE 组织和其他团队之间的关系？

<!-- English original
<strong>Pedro:</strong> Company-wide, we send out what we call Pulse Surveys every six months. One of the questions asked relates to how well a team collaborates with their partner teams. Facebook has built a lot of common software that is used by other teams and is critical to its operation. So teams need to collaborate well together, and this includes PEs embedded in SWE teams. The survey outputs a general favorability score that tells us if the PE team thinks it collaborates well with other teams. Often there have been signs along the way and this survey is now specific data we can use to narrow down the problem. We start by asking a bunch of questions. For example: “Is the relationship working well? Does the PE team feel like they have a voice? Are the PEs listening to the SWE team’s needs to lessen operational load and building tools to solve these problems? Do the PEs feel like they’re being treated as equals? Do the SWEs understand what work PE should be doing, and vice versa?”
-->

<strong>Pedro：</strong> 在全公司范围内，我们每六个月发送一次我们所谓的 Pulse Surveys。提出的问题之一涉及团队与合作伙伴团队合作的程度。Facebook 构建了许多其他团队使用的常用软件，并且对其运营至关重要。所以团队需要很好地合作，这包括嵌入 SWE 团队中的 PE。该调查输出了一个总体好评分数，告诉我们体育团队是否认为它与其他团队合作得很好。在此过程中经常有迹象，这项调查现在是我们可以用来缩小问题范围的具体数据。我们首先问一堆问题。例如：“这种关系是否运作良好？PE 团队是否觉得他们有发言权？PES 是否听取了 SWE 团队的需求以减轻运营负荷和解决这些问题的构建工具？PES 是否觉得他们被平等对待？应该做，反之亦然？”

<!-- English original
If we find that the relationship isn’t healthy, we talk to the PE and SWE managers and tech leads to gather more feedback. If the feedback points to confusion around how to work with PE, or vice versa, we educate everyone on what a successful PE and SWE team engagement looks like and what a successful healthy partnership feels like. We also discuss what shared ownership means and how SWEs need to care about the stability of their system and that more PEs potentially doing firefighting isn’t sustainable. We make sure the PEs aren’t being obstructionists and preventing the SWE team from innovating, if for example, they are constantly saying “No” to changes. People and relationships are challenging and sometimes value systems are just not aligned, but we can’t ignore these relationships and let them become toxic.
-->

如果我们发现这种关系不健康，我们会与 PE 和 SWE 经理进行交谈，以获取更多反馈。如果反馈表明如何与 PE 合作或反之亦然，我们会教育每个人成功的 PE 和 SWE 团队参与度以及成功的健康伙伴关系的感觉。我们还讨论了共享所有权意味着什么以及瑞典需要如何关心其系统的稳定性，以及更多可能进行消防的 PES 是不可持续的。我们确保 PE 不是阻碍者，并阻止 SWE 团队进行创新，例如，如果他们不断地对变化说“不”。人和人际关系具有挑战性，有时价值体系只是不一致，但我们不能忽视这些关系，让它们变得有毒。

<!-- English original
Ultimately, if we can’t come to an agreement on how to work together, we need to make a change. If the relationship problems stem from the PEs, we work on removing the individuals causing these problems, talk to them and their manager about our collaboration expectations, and begin the work to rebuild the team if necessary. If the relationship problems stem from SWEs not wanting to own their services in the way we’ve described or constantly dismissing the work needed to make a system more stable, we will also talk to their manager and tech leads. We’ll revisit the situation sometime in the future after we’ve given everyone time to work things out. If the SWE team’s expectations of PE continue to focus on handing off operational work, then we will gladly redeploy PEs into other SWE teams. There are plenty of places where the PE skill set and discipline will be valued, treated equally, and able to effect change.
-->

最终，如果我们不能就如何合作达成协议，我们需要做出改变。如果关系问题源于 PES，我们会努力消除导致这些问题的个人，与他们和他们的经理讨论我们的合作期望，并在必要时开始重建团队的工作。如果关系问题源于 SWE 不想以我们描述的方式拥有他们的服务或不断忽视使系统更稳定所需的工作，我们还将与他们的经理和技术领导者交谈。在我们给每个人时间解决问题之后，我们将在未来的某个时候重新审视这种情况。如果 SWE 团队对 PE 的期望继续专注于交付运营工作，那么我们将很乐意将 PE 重新部署到其他 SWE 团队中。有很多地方可以重视体育技能组合和纪律，平等对待并能够实现变革。

<!-- English original
Removing an embedded PE team is a lever we pull as a last resort and after we’ve exhausted all our methods to build a strong relationship. I have only done it a small number of times because we can definitely lose credibility with the SWE team and it will make it much harder to build trust in the future. That being said, I would rather not burn out PEs trying to force something. In the few cases where this has happened, the SWE teams have come back some months later asking to try to work together again. The reality is that some software teams don’t have people who have an operational mindset and can quickly get overwhelmed with work due to a skills gap or the mounting operational debt. Sometimes, learning a lesson the hard way is the best way for everyone to start fresh.
-->

移除嵌入式 PE 团队是我们作为最后手段的杠杆，在我们用尽所有方法来建立牢固的关系之后。我只做过几次，因为我们肯定会失去对 SWE 团队的可信度，这将使未来建立信任变得更加困难。话虽如此，我宁愿不要烧掉试图强迫某事的 PE。在发生这种情况的少数情况下，SWE 团队几个月后回来要求再次尝试合作。现实情况是，一些软件团队没有具有运营思维的人，并且由于技能差距或不断增加的运营债务而很快就会被工作压得喘不过气来。有时，以艰难的方式吸取教训是每个人重新开始的最佳方式。

<!-- English original
<strong>David:</strong> Let’s continue down this path of organizational structure for one more moment. Does every project get a PE? What do you do when you show up?
-->

<strong>David：</strong> 让我们再沿着这条组织结构的道路再走一会儿。每个项目都有 PE 吗？当你出现时你会做什么？

<!-- English original
<strong>Pedro:</strong> You noted earlier that in some companies, SREs don’t arrive until they hit some level of maturity or operational stability. At Facebook, our M.O. has been to ruthlessly prioritize. Not every SWE team gets to work with an embedded production engineering team and it is situational. It has to do with the service itself and its stage of development, the maturity of the service and the team. We would ideally like to enter in the nascent phase of a software team, because they’re building something new and might not know exactly what it’s going to become. By embedding ourselves early on, we could get some of the operational work accomplished early and quickly. Sometimes that happens, and sometimes it doesn’t.
-->

<strong>Pedro：</strong> 你之前注意到，在一些公司中，SRE 直到达到一定程度的成熟度或运营稳定性才到来。在 Facebook，我们的 M.O. 一直在无情地优先考虑。并非每个 SWE 团队都可以与嵌入式生产工程团队合作，这是情境化的。它与服务本身及其发展阶段、服务的成熟度和团队有关。理想情况下，我们希望进入软件团队的新生阶段，因为他们正在构建新的东西，并且可能不知道它会变成什么样子。通过尽早嵌入自己，我们可以尽快快速完成一些运营工作。有时会发生这种情况，有时不会发生。

<!-- English original
There are software engineering teams that end up building some services in the beginning that don’t have production engineers. This is typically a new service that doesn’t quite have a well-defined use case. It could be someone’s innovative idea to solve a problem, but it will take a while to develop. Once that service is established, and they realize that they’re hitting the stage where scaling is critical, they come to us looking for help. We keep a running list of these services and teams and as we hire more production engineers, we use that list to prioritize what is critical and what needs the most help.
-->

有些软件工程团队最终会在一开始就建立一些没有生产工程师的服务。这通常是一个没有明确定义的用例的新服务。解决问题可能是某人的创新想法，但需要一段时间才能发展。一旦建立了该服务，他们意识到他们正在达到扩展至关重要的阶段，他们就会来找我们寻求帮助。我们保留这些服务和团队的运行列表，随着我们聘请更多的生产工程师，我们使用该列表来确定关键是什么，什么是最需要帮助的。

<!-- English original
In some cases, like when we built out live video and our generalized videos infrastructure, we knew this was going to be a legitimate use case and so we were involved from the beginning. Unfortunately, we had to pull valuable members from other teams to stand that team up, and there’s always a conversation about the trade-offs we’re making.
-->

在某些情况下，例如当我们构建实时视频和我们的通用视频基础设施时，我们知道这将是一个合法的用例，因此我们从一开始就参与其中。不幸的是，我们不得不从其他团队中吸引有价值的成员来支持这个团队，而且总是有关于我们正在做出的权衡的对话。

<!-- English original
When we engage in the scaling stage of a service, we need to figure out what work the team should tackle first, and that’s sometimes hard to pin down. The service may be suffering from any one of reliability problems, capacity, deployment issues, or monitoring issues. <a id="ref-idm45637753129576"></a><a id="ref-idm45637753130840"></a>Andrew Ryan, a production engineer on our team who often helps us with organizational design, came up with a “Service Pyramid” that is loosely based on <a id="ref-idm45637753110424"></a><a id="ref-idm45637753116568"></a>Maslow’s Hierarchy of Needs. I presented about this hierarchy of needs in an SRECon talk about production engineering. I later found out that Mickey Dickerson also presented about a similar service reliability hierarchy of needs at an O’Reilly conference. It was nice to see that this concept for how to approach work was shared across a few other teams.
-->

当我们进入服务的扩展阶段时，我们需要弄清楚团队应该首先处理哪些工作，这有时很难确定。该服务可能存在可靠性问题、容量、部署问题或监控问题中的任何一项。<a id="ref-idm45637753129576"></a><a id="ref-idm45637753130840"></a>Andrew Ryan 是我们团队中经常帮助我们进行组织设计的生产工程师，他提出了一个“服务金字塔”，它大致基于 <a id="ref-idm45637753110424"></a><a id="ref-idm45637753116568"></a>Maslow 的需求层次结构。我在关于生产工程的 SRECON 演讲中介绍了这种需求层次结构。后来我发现 Mickey Dickerson 还在 O'Reilly 会议上提出了类似的服务可靠性层次结构。很高兴看到这个如何处理工作的概念在其他几个团队中共享。

<!-- English original
We use this service hierarchy to prioritize the type of work production engineers do when they’re first engaged with a team. The bottom layer of the pyramid is focused on ensuring that the service is integrated well with standard Facebook tooling to deal with the life cycle of a server (provisioning, monitoring, replacement, migration, decommissioning) and service deployments (new deployments, integration tests, canarying, etc). Once you have the basic needs of your server and service met, you can move up the layers of the pyramid to working on higher-level components like performance tuning and efficiency, disaster recovery, anomaly detection, and failure modeling.
-->

我们使用此服务层次结构来优先考虑生产工程师第一次与团队互动时所做的工作类型。金字塔的底层侧重于确保服务与标准 Facebook 工具完美集成，以处理服务器的生命周期（配置、监控、替换、迁移、退役）和服务部署（新部署、集成测试、金丝雀部署等）。一旦你满足了你的服务器和服务的基本需求，你就可以将金字塔的层面转移到更高级别的组件上，比如性能调整和效率、灾难恢复、异常检测和故障建模。

<!-- English original
Only then can you efficiently work at the top of the pyramid on “weird stuff.” These are things that may not happen at smaller scale but happen in our environment due to the influx of data and the amount of work done on backend systems. Every PE and SWE has an obligation to investigate these weird issues, but if the basic needs of the service aren’t met, they might find themselves chasing issues that should have already been dealt with automatically instead of real problems of scalability.
-->

只有这样，您才能在金字塔的顶部有效地处理“奇怪的东西”。这些事情可能不会在较小的范围内发生，但由于数据的涌入和后端系统上所做的工作量，会发生在我们的环境中。每个 PE 和 SWE 都有义务调查这些奇怪的问题，但如果服务的基本需求没有得到满足，他们可能会发现自己正在追逐应该已经自动处理的问题，而不是真正的可扩展性问题。

<!-- English original
<strong>David:</strong> <a id="ref-idm45637753105800"></a>What do you mean by stages of development?
-->

<strong>David：</strong> <a id="ref-idm45637753105800"></a>发展阶段是什么意思？

<!-- English original
<strong>Pedro:</strong> I see teams and services go through three phases in this order:
-->

<strong>Pedro：</strong> 我看到团队和服务按此顺序经历了三个阶段：

<!-- English original
**Bootstrap phase**
-->

**引导阶段**

<!-- English original
Do anything and everything that you need to get the service up and running. That might mean a lot of firefighting and manual intervention to fix things. It might mean quick, iterative deployments that fail fast. It might mean just allowing a trickle of traffic at first. You build up these operational muscles and figure out what the failure modes are and how it affects other systems.
-->

做任何你需要的服务来启动和运行所需的一切。这可能意味着大量的消防和手动干预来解决问题。这可能意味着快速失败的快速迭代部署。这可能意味着一开始只允许一小段交通。您可以建立这些操作肌肉并弄清楚故障模式是什么以及它如何影响其他系统。

<!-- English original
**Scale phase**
-->

**比例相位**

<!-- English original
Once you’re out of the bootstrap phase, you start to move into the scale phase. This might include deploying the service into multiple regions, getting the service used by millions or billions of people depending on the type of service. The team gets much more mature at being able to operate the service and its feature set, understanding the dependencies on other systems, and the architectural changes that may need to occur over time.
-->

退出引导阶段后，您开始进入缩放阶段。这可能包括将服务部署到多个区域，根据服务类型获得数百万或数十亿人使用的服务。该团队在能够操作服务及其功能集、了解对其他系统的依赖以及可能需要随时间发生的架构变化方面变得更加成熟。

<!-- English original
**<em>Awesomize</em> phase**
-->

**<em>令人敬畏的</em> 阶段**

<!-- English original
Now the service needs to become really, really awesome. Do the last 10 to 20% of work needed to optimize the service to be more efficient and more performant. I call it “awesomize” because when I try to ask people to optimize something, nobody really wants to do that. But everybody wants to make something awesome, so I call it the awesomize phase.
-->

现在服务需要变得非常非常棒。完成优化服务所需的最后 10% 到 20% 的工作，以提高效率和性能。我称之为“令人敬畏”，因为当我试图要求人们优化某些东西时，没有人真的愿意这样做。但是每个人都想做一些很棒的东西，所以我称之为令人敬畏的阶段。

<!-- English original
The people required for each of these phases might be different. There is a certain set of people on both the software and production engineering teams who really love to do the bootstrapping work. There are also those who really love the middle of this continuum. The bootstrapping is done, and they want to scale the service: make it better, more resilient, and bigger; take on more users; and deal with the consistency and concurrency problems and the big disaster recovery problems that will arrive with a higher level of maturity. There are even others that want to make something performant, efficient, and rock-solid. Some people will evolve over time and grow with each of these phases, but my experience has been that most do not stay with the service through these three phases. They’ll find their sweet spot, and they’ll move around in the organization to find the work that plays to their strengths. Ultimately, we want everybody to do the awesomization work, but the reality is that not everybody does and that’s OK.
-->

每个阶段所需的人员可能会有所不同。软件和生产工程团队中有一定的人真的很喜欢做引导工作。也有一些人真的很喜欢这个连续体的中间。引导完成，他们想要扩展服务：使其更好、更有弹性、更大；接待更多用户；并处理一致性和并发性问题以及将以更高的成熟度到达的重大灾难恢复问题。甚至还有其他人想要制作高性能、高效和坚如磐石的东西。有些人会随着时间的推移而发展，并随着这些阶段的每一个而成长，但我的经验是，大多数人不会在这三个阶段继续使用服务。他们会找到自己的最佳位置，他们将在组织中四处寻找能够发挥他们优势的作品。最终，我们希望每个人都做令人敬畏的工作，但现实是不是每个人都这样做，这没关系。

<!-- English original
<strong>David:</strong> <a id="ref-idm45637753091800"></a><a id="ref-idm45637753107960"></a>Given these phases and people’s inclinations toward them, how do you create teams?
-->

<strong>David：</strong> <a id="ref-idm45637753091800"></a><a id="ref-idm45637753107960"></a>鉴于这些阶段和人们对它们的倾向，您如何创建团队？

<!-- English original
<strong>Pedro:</strong> I’ve seen a tendency to try to stretch people to do everything and become a jack-of-all-trades that can work up and down the stack, from lower-level hardware issues, to middle-layer protocol problems, to UI programming. This model is useful and needed in many startup environments but does not work well at scale. There is no way that one human can do that type of work and make themselves sustainable over time and not burn out, so we focus more on matching individuals to technologies. For example, on the cache team, knowledge about network protocols and debugging is needed, but understanding how the overall system works is the ultimate goal.
-->

<strong>PEDRO：</strong>我已经看到一种倾向于尝试让人们做所有事情，并成为可以在堆栈中上下工作的多面手，从低层硬件问题到中间层协议问题，再到 UI 编程。该模型在许多启动环境中很有用并且需要，但在规模上不能很好地工作。一个人不可能做这种类型的工作，让自己随着时间的推移而可持续发展，不会职业倦怠，所以我们更专注于将个人与技术相匹配。例如，在缓存团队中，需要了解网络协议和调试，但了解整个系统的工作原理是最终目标。

<!-- English original
When we are starting up a new team, we look for four factors and ask these questions:
-->

当我们组建一个新团队时，我们会寻找四个因素并提出以下问题：

<!-- English original
- Is there enough work for at least three people for the next 18 to 24 months? I came up with three because that number, to me, really defines a team. If there are only two people and one is sick or wants to take vacation, the other person has to take the entire workload. When a third person is added, then at least people can pair up on projects, define shared responsibilities, etc. It’s simple team dynamics.
- Does the service fit our prioritization model? We need to understand how the service is solving a business need and that it will be something that’s used and not just a prototype that may never see production scale. Is it the right time to prioritize this team over another? This one is tricky because it’s much more subjective.
- Do we have a manager who can work with the production engineers and build out a larger team? The manager is a critical component, making sure that engineers are focused and getting things done. It’s important that everyone is developing and growing over time. We need to ensure the team is getting the right level of context for their work and that they’re learning from other people.
- Is there a local SWE team to work with on this service? This is primarily in the case where we’re not the ones building the software. We need to make sure that there is an SWE team that can engage in shoulder-to-shoulder debugging and in-person discussions around architecture and problems.
-->

- 在接下来的 18 到 24 个月内，至少三个人的工作是否足够？我想出了三个，因为对我来说，这个数字真的定义了一个团队。如果只有两个人，一位生病或想休假，另一个人必须承担全部工作量。当添加第三个人时，至少人们可以在项目上配对，定义共同的责任等。这是简单的团队动力。
- 服务是否符合我们的优先级模型？我们需要了解该服务如何解决业务需求，并且它将是使用的东西，而不仅仅是一个可能永远看不到生产规模的原型。现在是将这支球队优先于另一个团队的合适时机吗？这一项很棘手，因为它更主观。
- 我们是否有可以与生产工程师一起工作并组建更大团队的经理？经理是一个关键组成部分，确保工程师专注并完成工作。重要的是每个人都在随着时间的推移发展和成长。我们需要确保团队为他们的工作获得适当的背景，并向其他人学习。
- 是否有当地的 SWE 团队可以与此服务合作？这主要是在我们不是构建软件的人的情况下。我们需要确保有一个 SWE 团队可以围绕架构和问题进行肩到肩的调试和面对面的讨论。

<!-- English original
These four ingredients have to come together. That filters out a bunch of nascent projects that may take up valuable people. Although it would be nice to have production engineers on every type of team, it doesn’t make sense based on our prioritization model.
-->

这四种成分必须结合在一起。这可以过滤掉可能占用有价值的人的一堆新生项目。尽管在每种类型的团队中都有生产工程师会很好，但根据我们的优先级模型，它没有意义。

<!-- English original
In order to establish a new location with production engineering teams, the four ingredients above need to exist and we add another constraint. We need to ensure the new location has the ability to sustain three different teams, of at least three people for 18 to 24 months working with SWEs locally. This means we establish PE teams later into the site’s maturity.
-->

为了与生产工程团队建立一个新的位置，上述四种成分需要存在，我们添加了另一个限制。我们需要确保新地点能够维持三个不同的团队，至少三个人的团队，在 18 到 24 个月内与当地的 SWES 合作。这意味着我们稍后会在网站的成熟度上建立 PE 团队。

<!-- English original
<strong>David:</strong> It does, but what about the small stuff? The things that have to be done but aren’t going to take that long? Is there a catch-all team?
-->

<strong>David：</strong> 确实如此，但是那些小东西呢？必须做但不会花那么长时间的事情？有没有包罗万象的团队？

<!-- English original
<strong>Pedro:</strong> No, there’s no catch-all team that does that kind of work. In general, it is the software engineering team’s responsibility to manage their technical and operational debt. They do this for as long as they can, but eventually if their service needs to be prioritized and it makes sense to build a team, then we do. Oftentimes, PEs that have an affinity for certain work might see something on a team without PEs and spend a couple of weeks on it to make it better, and then come back to their original team. We think this is valuable overall and where we can, we encourage it because it can help the SWE team gain some quick operational efficiency and knowledge.
-->

<strong>Pedro：</strong> 不，没有一个包罗万象的团队来做这种工作。一般来说，管理他们的技术和运营债务是软件工程团队的责任。他们尽可能长时间地这样做，但最终如果他们的服务需要被优先考虑并且建立一个团队是有意义的，那么我们就这样做了。通常，对某些工作有亲和力的 PE 可能会在没有 PE 的情况下看到一些东西，并在其上花费几周时间来使其变得更好，然后回到他们原来的团队。我们认为这总体上很有价值，我们鼓励它，因为它可以帮助 SWE 团队获得一些快速的运营效率和知识。

<!-- English original
In infrastructure, we generally focus on making operational things like bootstrapping go away. We have built a lot of services that give engineers “more for free.” They can use our containerization service for deployments. They will get general server health monitoring for free. We have a centralized monitoring system with built-in graphing, anomaly detection, and alerting. The service gets basic remediation for free through things like FBAR (originally built by SRO, then significantly augmented by PE). All the basics are handled for you so you can focus more on the higher-level software problems. This allows our software engineers to do rapid prototyping and work on the small things first and figure out whether there’s something worthwhile building versus having to focus on the small stuff. This kind of “more for free” stuff gets you through some of the bootstrapping phase I discussed earlier without needing too much initial help because it’s all self-service.
-->

在基础设施中，我们通常专注于使自举等操作的东西消失。我们已经建立了许多服务，为工程师提供“更多免费”服务。他们可以使用我们的容器化服务进行部署。他们将免费获得一般服务器运行状况监控。我们有一个内置图形、异常检测和告警的集中监控系统。该服务通过诸如 FBAR（最初由 SRO 构建，然后由 PE 显着增强）获得免费的基本修复。所有的基础知识都为您处理，因此您可以更多地关注更高级别的软件问题。这使我们的软件工程师能够首先进行快速原型制作并处理小事，并弄清楚是否有一些值得构建而不是专注于小事的东西。这种“更多免费”的东西让你通过了我之前讨论的一些引导阶段而不需要太多的初始帮助，因为它都是自助服务。

<!-- English original
<strong>David:</strong> We’ve talked a little bit about how a PE gets involved with a team and the product or service. How does a PE leave the team?
-->

<strong>David：</strong> 我们谈到了 PE 如何参与团队以及产品或服务。PE 如何离开球队？

<!-- English original
<strong>Pedro:</strong> Mobility is actually a core tenet of ours.
-->

<strong>Pedro：</strong> 流动性实际上是我们的核心原则。

<!-- English original
We like to hire generalists. In addition to the core practical and algorithmic programming skills, we also look for other traits. We expect PEs we hire or train to understand network protocols and how to debug them. They need to have lower-level systems knowledge and understand how software interacts with the kernel, the hardware, and the network layer. If they are further in their careers, they need to understand how to build distributed systems. These are the general skills we look for when hiring PEs. When they join a team, they may not be experts in every one of these dimensions, but, over time, they’ll gain this knowledge and experience and they’ll become even stronger engineers. This knowledge allows them to move around more easily within PE.
-->

我们喜欢聘请通才。除了核心的实用和算法编程技能外，我们还要寻找其他特性。我们希望我们租用或训练的 PE 了解网络协议以及如何调试它们。他们需要具备较低级别的系统知识，并了解软件如何与内核、硬件和网络层进行交互。如果他们在职业生涯中更进一步，他们需要了解如何构建分布式系统。这些是我们在雇用 PE 时寻找的一般技能。当他们加入一个团队时，他们可能不是这些维度中的每一个方面的专家，但随着时间的推移，他们会获得这些知识和经验，他们会成为更强大的工程师。这种知识使他们能够更轻松地在 PE 中四处走动。

<!-- English original
They will also learn how to use Facebook-built tools and services. Many of these mimic services outside of Facebook, like a containerization service. If the service is using our in-house containerization system—be it Cache, Messaging, Ads, or Newsfeed, or anything else—it’s still the same containerization service. The inner workings of the system they’re working with and the problems that come up—concurrency, consistency, disaster recovery, for example—will vary depending on the service. That is what a PE needs to learn when they land on a team, but the general skills of managing systems in our environment and how to use the tools we’ve built appropriately are portable. PEs can take all of this knowledge and move to any team at Facebook as long as they are colocated with the SWE team building that service. It’s a lot easier to collaborate that way rather than having the operations team and software engineering team located in different areas or even different time zones.
-->

他们还将学习如何使用 Facebook 构建的工具和服务。其中许多模仿 Facebook 以外的服务，就像容器化服务。如果该服务使用我们的内部容器化系统——无论是缓存、消息传递、广告、或其他任何东西，它仍然是同一个容器化服务。他们正在使用的系统的内部工作以及出现的问题——例如并发、一致性、灾难恢复——将因服务而异。这就是 PE 在登陆团队时需要学习的内容，但管理我们环境中系统的一般技能以及如何使用我们构建的工具是可移植的。只要他们与建设该服务的 SWE 团队位于同一地点，PES 就可以获取所有这些知识并转移到 Facebook 的任何团队。与运营团队和软件工程团队位于不同的区域甚至不同的时区相比，以这种方式进行协作要容易得多。

<!-- English original
So, to answer the original question, we influence our managers to ask at 18 to 24 months into the PE’s time on the team whether they have thought about moving to another team. Generally, the answer to that question is, “No. I love the job that I’m doing. The service that I’m building still has to mature. I like my team and the work. Go away and talk to me later.” This is fine and it introduces the concept in their mind and lets them know that it’s OK to consider moving at some point and that we value mobility.
-->

因此，为了回答最初的问题，我们会在 18 到 24 个月的时间内询问我们的经理是否考虑过搬到另一支球队。一般来说，这个问题的答案是，“不。我喜欢我正在做的工作。我正在建立的服务仍然需要成熟。我喜欢我的团队和工作。稍后再和我谈谈。” 这很好，它在他们的脑海中引入了这个概念，并让他们知道可以考虑在某个时候移动并且我们重视流动性。

<!-- English original
We approach the question again at 24 to 36 months and we start looking for things that would complement their current knowledge. For example, if Jane, a PE on the storage team, has been there for a long time, we might ask her if she’s ever thought of joining an in-memory cache team. The conversation goes something like this: “Hey, Jane, you’ve been on the storage team for a while, and I’d like to make sure you become a more well-rounded engineer. Have you considered moving to the cache team? They need a senior engineer like you and you have a lot of experience scaling systems rapidly. Sure, it’s cache and not storage, but you should go talk to Joan about this and see what’s going on.” Generally, her answer is, “That sounds interesting. Let me go talk to her.” Or Jane will come back and say, “You know, I’ve got three or four more months of work that I want to do. Let me finish this project, and then I’ll consider a transfer to Joan’s team or do a hack-a-month.”
-->

我们在 24 到 36 个月再次处理这个问题，我们开始寻找能够补充他们当前知识的东西。例如，如果 Storage 团队的 PE 已经存在很长时间，我们可能会问她是否曾想过加入内存缓存团队。谈话是这样的：“嘿，Jane，你在存储团队中工作了一段时间，我想确保你成为一个更全面的工程师。你考虑过转移到缓存团队吗？他们需要像你这样的高级工程师，你有很多经验扩展系统的经验。当然，它是缓存而不是存储，但你应该去和琼谈谈这件事，看看发生了什么。” 一般来说，她的回答是，“这听起来很有趣。让我去和她谈谈。” 或者 Jane 会回来说：“你知道，我还有三四个月的工作时间。让我完成这个项目，然后我会考虑转移到琼的团队或做一个月的黑客。”

<!-- English original
<a id="ref-idm45637753095512"></a><em>Hack-a-months</em> are something that spun out of hack-a-thons when we realized that in all of our engineering teams, we needed a better way to give people the chance to learn something new. A hack-a-month serves two main purposes. One: encourage any engineer who has been on the same project for more than a year to leave their team for a month to work on something completely different. Many use these for a little break from their normal routine. Two: to find a new team and figure out if they want to move. In either case, the team has to be able to handle the person being out, so the manager needs to ensure their staffing is at a good level or needs to work on finding someone else to take their place.
-->

<a id="ref-idm45637753095512"></a><em>当我们意识到在我们所有的工程团队中，我们需要一种更好的方式来让人们有机会学习新事物时，Hack-A-Months</em> 是从 Hack-A-Thons 中产生的。一个月的黑客有两个主要目的。一：鼓励任何在同一项目上工作一年多的工程师离开他们的团队一个月，从事完全不同的事情。许多人使用这些来从他们的正常程序中休息一下。二：找一支新队伍，弄清楚他们是否想搬家。在任何一种情况下，团队都必须能够处理外出的人，因此经理需要确保他们的人员配备处于良好的水平，或者需要努力寻找其他人来取代他们的位置。

<!-- English original
To best evaluate folks in these hack-a-months, the two managers need to be in sync on performance during that period of time. In the case of someone learning something new, there’s usually a well-defined project that has an end state that can be objectively measured. In the case of moving to a new team, we give people the room to ramp up into the new space and we take that into consideration in their performance evaluation.
-->

为了最好地评估这些黑客月份的人，这两个经理需要在这段时间内保持同步的绩效。在有人学习新事物的情况下，通常有一个定义明确的项目，其最终状态可以客观地衡量。在搬到新团队的情况下，我们为人们提供了进入新空间的空间，并在他们的绩效评估中考虑到这一点。

<!-- English original
After 36 months on the team, we more directly talk to the engineer about moving to another team. We do this because I believe that when people get stuck in a rut, they can slow down the progress of their team. When a new PE (or SWE) joins the team and proposes a new idea, they may be shot down by the engineer who is comfortable with the way the system works. The established engineer might reject this new idea because it changes their mental model and it changes their comfort with the system. This might stifle innovation. We’ve actually experienced this, and so we’re much more prescriptive about moving engineers to new teams when they have been in the same team for three or more years. As we expand into new geographies, engineers that are hitting this three-year mark should have enough mobility to move into other teams.
-->

在团队工作了 36 个月后，我们更直接地与工程师讨论搬到另一个团队的情况。我们这样做是因为我相信当人们陷入困境时，他们会减慢团队的进步。当一个新的 PE（或 SWE）加入团队并提出新的想法时，他们可能会被对系统工作方式感到满意的工程师击落。成熟的工程师可能会拒绝这个新想法，因为它改变了他们的心理模型，它改变了他们对系统的舒适度。这可能会扼杀创新。我们实际上已经经历过这一点，因此当工程师在同一团队中工作了三年或更长时间时，我们对将工程师转移到新团队更加规范。当我们扩展到新的地理位置时，达到这个三年标记的工程师应该有足够的机动性来转移到其他团队。

<!-- English original
We have quite a few senior engineers who have done this over and over again. And they have their own thoughts behind this, such as how managers influence them, how they influence themselves, how they talk to each other, whether it is easy to move, and how they deal with impostor syndrome if it sets in again. We encourage these engineers to share their stories candidly because it gives others insight into this process from a nonmanager’s perspective. If an engineer experiences impostor syndrome but knows their manager has their back, it makes it easier. If the organization built around them provides this mechanism to try something new and not worry too much about performance, then mobility becomes a more fluid process.
-->

我们有相当多的高级工程师一遍又一遍地做到这一点。他们背后有自己的想法，例如管理者如何影响他们，他们如何影响自己，他们如何相互交谈，是否容易移动，以及如果再次出现冒名顶替综合症，他们如何处理。我们鼓励这些工程师坦率地分享他们的故事，因为它让其他人从非管理者的角度深入了解这个过程。如果工程师经历了冒名顶替综合症，但知道他们的经理支持他们，那就更容易了。如果围绕他们建立的组织提供了这种机制来尝试新事物，而不是过多地担心性能，那么流动性将成为一个更流畅的过程。

<!-- English original
<strong>David:</strong> <a id="ref-ch13.html8"></a>What are the things required to be a successful production engineer?
-->

<strong>David：</strong> <a id="ref-ch13.html8"></a>成为一名成功的生产工程师需要什么？

<!-- English original
<strong>Pedro:</strong> I’ll try to list a few of the key traits that come to mind:
-->

<strong>Pedro：</strong>我将尝试列出一些我想到的关键特征：

<!-- English original
**A focus on getting stuff done**
-->

**专注于完成工作**

<!-- English original
Production engineers need to have a bias for action. When we’re looking at a problem, building a system, or creating a team, there has to be a tangible problem we can work on and fix for the long term. There’s definitely a reactive portion to the role and it’s needed because systems break all the time. PEs need to be building sustainable solutions to these problems so there needs to be a focus on proactively addressing things. If we’re stuck in one mode of operation, turning the crank on the same thing over and over again, we’re not succeeding in the role.
-->

生产工程师需要对行动有偏见。当我们关注问题、构建系统或创建团队时，必须有一个我们可以长期解决和解决的切实问题。这个角色肯定有一个被动的部分，它是必要的，因为系统一直在崩溃。PE 需要为这些问题建立可持续的解决方案，因此需要专注于主动解决问题。如果我们被困在一种操作模式中，一遍又一遍地在同一件事上转动曲柄，我们就不会成功。

<!-- English original
**Supportive communication and influence skills**
-->

**支持性沟通和影响技能**

<!-- English original
You can’t be a jerk. Jerks generally do not interact well with people. Those of us that have been in the industry for a long time remember that the image of someone in operations associated with the BOFH \[Bastard Operator from Hell\]. Dealing with outages and fixing things on a regular basis can wear people down and potentially turn them into angry curmudgeons, so we need to ensure we hire folks who understand when to be direct and still be civil in the way they talk to people. It really irks me when someone wants to show off their knowledge and shoot somebody down who might not have as much experience as they do. Production engineers need to be good at communicating to be successful in the role. The “no asshole” rule applies here, and when you find these folks, you should coach them to communicate differently, and if they don’t, you should aggressively manage them out because their toxicity can easily permeate through the team.
-->

你不能成为一个混蛋。混蛋通常不会与人很好地互动。我们这些长期从事该行业的人还记得，与来自地狱的 BOFH \[ 混蛋操作员相关的操作人员的形象\]。处理中断和定期修复可能会使人们失望并可能将他们变成愤怒的笨蛋，因此我们需要确保我们雇佣那些了解何时保持直接并且在与人交谈的方式中仍然保持文明的人。当有人想炫耀他们的知识并击落可能没有他们那么多经验的人时，这真的让我很恼火。生产工程师需要善于沟通才能在这个角色中取得成功。“不混蛋”规则在这里适用，当你找到这些人时，你应该指导他们以不同的方式进行沟通，如果他们不这样做，你应该积极地管理他们，因为他们的毒性很容易渗透到团队中。

<!-- English original
**Technical knowledge and skills**
-->

**技术知识和技能**

<!-- English original
Production engineers not only need to speak the same language as software engineers, they also need to be able to speak the language of others. For example: network engineers, capacity engineers, data center engineers, and project managers. This means that they need to have knowledge about these different disciplines and be able to jump into any problem in the stack, whether it be a hardware problem or a UI issue. For example, in order to find a problem in the rendering layer, PEs need to be able to look at the code and understand how it renders data. Production engineers don’t necessarily need to be experts at all of these disciplines, but they can’t shy away from them. This is why our interview looks for a variety of technical skills and we also train engineers over time to gain more knowledge. Finding the unicorn that knows everything isn’t a goal, so we’re careful about expecting deep understanding of everything.
-->

生产工程师不仅需要说与软件工程师相同的语言，还需要能够说他人的语言。例如：网络工程师、容量工程师、数据中心工程师和项目经理。这意味着他们需要了解这些不同的学科，并且能够跳入堆栈中的任何问题，无论是硬件问题还是 UI 问题。例如，为了在渲染层中找到问题，PE 需要能够查看代码并了解它如何呈现数据。生产工程师不一定需要成为所有这些学科的专家，但他们不能回避它们。这就是为什么我们的采访会寻找各种技术技能，并且随着时间的推移，我们还培训工程师以获得更多知识。找到无所不知的独角兽不是目标，所以我们小心期待对一切的深刻理解。

<!-- English original
**Flexibility**
-->

**灵活性**

<!-- English original
PEs play different roles at different times and need to understand when certain skills will be used. For example, on some teams, PEs need to be the communicator or the liaison. In other instances, they might need to be the problem solver, the debugger, or the fire fighter. Sometimes, they may need to code a critical component of a service. The role of a production engineer isn’t neatly defined in a box, and this is by design. We specifically chose to have a broad definition because we engage at different stages in the service life cycle that I described earlier. The team’s composition is a key factor in ensuring success in the role and we need to draw on each other’s strengths in different areas to solve the problem. We really stress not falling into the “not my job” mentality, and PEs need to be open to doing things that aren’t well defined in a job description.
-->

PE 在不同的时间扮演不同的角色，需要了解何时使用某些技能。例如，在某些团队中，PE 需要是沟通者或联络人。在其他情况下，它们可能需要是问题解决者、调试器或消防员。有时，他们可能需要对服务的关键组件进行编码。生产工程师的角色并没有在盒子中巧妙地定义，这是设计使然。我们特别选择有一个广泛的定义，因为我们在我之前描述的服务生命周期的不同阶段参与。团队的组成是确保角色成功的关键因素，我们需要利用彼此在不同领域的优势来解决问题。我们真的很强调不落入“不是我的工作”的心态，PE 需要对做一些工作描述中没有明确定义的事情持开放态度。

<!-- English original
**Collaboration and compromise**
-->

**协作和妥协**

<!-- English original
Our model is that we work with the software teams, not for the software teams, and vice versa. On the one hand, we want SWEs to care about reliability, stability, and operations. On the other, we as PEs need to ensure we’re not always using the stability hammer and need to care about features and delivering new services. We all need to work together to do what’s right for the business, the service, and the team. Sometimes, that means that we’ll need to compromise on operational issues, and sometimes that means SWE will need to compromise on features. One dimension shouldn’t be the one that wins all the time. If there isn’t compromise when we work together, then this could lead to unhealthy working relationships. The PE leadership often talks about this concept with PE teams because it’s easy to get stuck in one mode of operating without taking the time to self-reflect and make sure that we’re not actually the ones causing the rift between Dev and Ops.
-->

我们的模型是我们与软件团队合作，而不是软件团队，反之亦然。一方面，我们希望 SWE 关心可靠性、稳定性和操作。另一方面，我们作为 PE 需要确保我们不总是使用稳定锤，需要关心功能和提供新服务。我们都需要共同努力，为业务、服务和团队做正确的事情。有时，这意味着我们需要在运营问题上妥协，有时这意味着 SWE 需要在功能上妥协。一维不应该是一直获胜的一维。如果我们一起工作时没有妥协，那么这可能会导致不健康的工作关系。体育领导层经常与 PE 团队谈论这个概念，因为很容易陷入一种运营模式，而无需花时间自我反思，并确保我们实际上不是导致开发人员和运营人员之间裂痕的人。

<!-- English original
**Willingness to teach and not be a SPOF \[Single Point of Failure\]**
-->

**愿意教书而不是 spof \[ 失败的单点\]**

<!-- English original
None of the roles we play are sustainable in the long term. PEs need to be focused on building software, establishing processes, and evolving over time so they can no longer be needed. PEs need to be careful to always be the one the team calls on to solve a specific type of problem or own a specific domain on their own. PEs need to ensure they’re building tools that will allow them to replace themselves.
-->

从长远来看，我们所扮演的角色都不是可持续的。PE 需要专注于构建软件、建立流程和随着时间的推移而发展，因此不再需要它们。PE 需要小心，始终成为团队要求解决特定类型问题或自行拥有特定领域的人。PE 需要确保它们正在构建能够让它们自行更换的工具。

<!-- English original
Production engineering kind of resembles a trade within the engineering discipline, and understanding how to operate systems isn’t something that’s taught in school or university. Since it’s something that you learn on the job and through experience, it means that we have to teach others how to do what we know how to do. I have found that in the beginning of their careers, few software engineers are constantly thinking about failure or the “what if?” scenarios and building systems that will be resilient to these failures. There is definitely a mindset that comes with being a successful PE, but I strongly believe this can be learned behavior. It’s our responsibility to infuse those around us with this mindset. The more practiced software engineers know how to do this well, but the reality is that we’re adding more and more new software engineers into our ranks and I believe PE helps them gain the knowledge of how to build more resilient software faster. This also means you need to make room for this kind of training and development and not just expect quantitative output from production engineers on the team.<a id="ref-idm45637753059080"></a>
-->

生产工程有点类似于工程学科中的行业，了解如何操作系统不是学校或大学教授的。由于这是您在工作和经验中学到的东西，这意味着我们必须教他人如何做我们知道如何做的事情。我发现，在他们职业生涯的初期，很少有软件工程师不断思考失败或“如果？” 能够抵御这些故障的场景和建筑系统。作为一个成功的体育肯定有一种心态，但我坚信这可以学习行为。我们有责任为我们周围的人注入这种心态。更熟练的软件工程师知道如何很好地做到这一点，但现实是我们正在将越来越多的新软件工程师添加到我们的队伍中，我相信 PE 帮助他们获得了如何更快地构建更具弹性的软件的知识。这也意味着您需要为这种培训和开发腾出空间，而不仅仅是期望团队中的生产工程师的定量输出。<a id="ref-idm45637753059080"></a>

<!-- English original
<strong>David:</strong> Can we talk a bit about how you train new production engineers? Facebook is famous for its onboarding Bootcamp; do production engineers go through a Bootcamp? Is there a PE curriculum that is part of Bootcamp?
-->

<strong>David：</strong> 我们能谈谈你如何培训新的生产工程师吗？Facebook 以其入职训练营而闻名；生产工程师会通过训练营吗？是否有作为训练营一部分的体育课程？

<!-- English original
<a id="ref-ch13.html9"></a><strong>Pedro:</strong> How we gained a stronger position in Bootcamp is the part of the PE origin story that I didn’t cover earlier. When I got to Facebook, operations wasn’t allowed to join the existing software engineering Bootcamp. I had read about Bootcamp and seen the videos before joining and was excited. However, when I joined, I was told: “You’re in operations, why would you ever want to commit code?” I was pretty irate. I spent the first year or so of my career at Facebook working hard to change this perception and prove folks wrong. I came from a computer science background, and I had written code my whole career. It felt unfair to be penalized because I chose to be in operations because I like to solve broad operational problems through software.
-->

<a id="ref-ch13.html9"></a><strong>Pedro：</strong> 我们如何在训练营中获得更强大的地位是我之前没有报道过的体育起源故事的一部分。当我到达 Facebook 时，不允许运营商加入现有的软件工程训练营。我在加入之前读过关于训练营的信息，看过视频，很兴奋。然而，当我加入时，我被告知：“你在运营中，你为什么要提交代码？” 我很生气。我在 Facebook 职业生涯的第一年左右都在努力改变这种看法并证明人们是错的。我来自计算机科学背景，我的整个职业生涯都写了代码。因为我喜欢通过软件解决广泛的运营问题，所以因为我选择从事运营而受到惩罚感到不公平。

<!-- English original
The first few weeks of an engineer’s time at Facebook is where they get taught the fundamentals of operating as an engineer: how to commit code, learn about Facebook’s code quality standards, work with our tools, deploy stuff into production, learn how to monitor it and add instrumentation, and more. This seemed like very relevant material that we also needed to understand, but since we weren’t allowed to attend Bootcamp, we initially had to build our own version. In parallel, some of us spent more time with the Bootcamp leaders and through many conversations and by hiring more people with stronger software backgrounds, we were eventually able to gain entry.
-->

工程师在 Facebook 工作的最初几周是他们学习作为工程师的基础知识的地方：如何提交代码、了解 Facebook 的代码质量标准、使用我们的工具、将内容部署到生产中、了解如何监控并添加仪器等。这似乎是我们也需要了解的非常相关的材料，但由于我们不被允许参加训练营，我们最初必须构建自己的版本。与此同时，我们中的一些人花了更多时间与训练营的领导者相处，通过许多对话，并通过雇用更多具有更强大软件背景的人，我们最终能够进入。

<!-- English original
Bootcamp has now been part of the onboarding process of all production engineers for a long time. We have influenced a lot of the classes taught to both software and production engineers, so that everyone gets some fundamental operational knowledge about systems before they land on a team.
-->

Bootcamp 长期以来一直是所有生产工程师入职流程的一部分。我们影响了许多教授软件和生产工程师的课程，以便每个人在登陆团队之前都能获得一些关于系统的基本操作知识。

<!-- English original
We follow the same model for team selection that software engineering does here at Facebook. PEs spend three or four weeks getting fundamental technical knowledge in Bootcamp, and then spend two-plus weeks on team selection. We hold a career fair, for lack of a better term, where all the teams that are looking for people get together with all the Bootcampers that are looking for teams. We try to find a match based on the needs of the team and the skill set and desire of the individual. Some people have an affinity for security, for example, while others have an affinity for product-facing services or backend systems. For the most part, this works fine but this team selection process doesn’t always work for everyone. Some people we hire want to know the team they’ll be working on before they join Facebook. So we spend a bit more time up front learning about them and then narrowing down the set of teams to make it a little easier.
-->

我们遵循与 Facebook 软件工程相同的团队选择模式。PE 花费三到四个星期在训练营中获得基本的技术知识，然后花费两个多星期的时间进行团队选择。我们举办了一场职业博览会，因为没有更好的任期，所有正在寻找人的团队与所有正在寻找团队的训练营人员聚在一起。我们试图根据团队的需求以及个人的技能和愿望找到匹配。例如，有些人对安全性有亲和力，而另一些人则对面向产品的服务或后端系统有着亲和力。在大多数情况下，这工作正常，但这个团队选择过程并不总是适合所有人。我们雇用的一些人想在加入 Facebook 之前了解他们将要合作的团队。因此，我们花了更多的时间来了解它们，然后缩小一组团队的范围以使其更容易一些。

<!-- English original
Over time, we found that there’s still some type of work that doesn’t necessarily apply to every software engineer joining Facebook. So, we created another mini Bootcamp that we call PE Fundamentals. That curriculum is geared specifically toward production engineers, network engineers, and other operational-like teams. In Bootcamp, we’re trying to pack in a lot of information into a short period of time. I think it’s overall very successful, but the content isn’t as meaningful until the engineer has landed on their team and has spent a little more time understanding the infrastructure. About four weeks after PEs exit Bootcamp and have been on their team, they come back to a more hands-on set of classes that explains the nuances of our tools. Now armed with context of the system they’re working on, they can make better connections in their mind about how our tools apply to their work.
-->

随着时间的推移，我们发现仍然有某种类型的工作不一定适用于加入 Facebook 的每个软件工程师。因此，我们创建了另一个我们称之为 PE 基础的迷你训练营。该课程专门针对生产工程师、网络工程师和其他类似运营的团队。在训练营中，我们试图在短时间内将大量信息打包。我认为它总体上非常成功，但在工程师登陆他们的团队并花更多时间了解基础设施之前，内容没有那么有意义。在 PES 退出训练营并加入他们的团队大约四个星期后，他们又回到了一组更多的实践课程，解释了我们工具的细微差别。现在，有了他们正在开发的系统的上下文，他们可以在他们的脑海中建立更好的联系，了解我们的工具如何应用于他们的工作。

<!-- English original
We also do more cultural onboarding in PE Fundamentals. For example, we cover how to apply some healthy tension without going overboard. When we’re talking to engineers about their solutions, we need to be careful about always being the naysayer because something might not be perfect. We can’t always say “No.” In these onboarding presentations, other PEs share their war stories so new folks can build examples in their mind for how to deal with potential disagreements on their team. PEs learn about being part of a culture that enables others to solve their problems as opposed to being a blocker to change.<a id="ref-idm45637753026040"></a>
-->

我们还在 PE 基础上进行更多的文化入职。例如，我们涵盖了如何在不过火的情况下应用一些健康的张力。当我们与工程师讨论他们的解决方案时，我们需要小心永远是反对者，因为有些事情可能并不完美。我们不能总是说“不”。在这些入职演示中，其他 PE 分享了他们的战争故事，以便新人可以在他们的脑海中建立例子，让他们在团队中处理潜在的分歧。PE 了解成为一种文化的一部分，使他人能够解决他们的问题，而不是成为改变的阻碍者。<a id="ref-idm45637753026040"></a>

<!-- English original
<strong>David:</strong> <a id="ref-ch13.html10"></a>Let’s go to the wider picture around production engineering as a model. We’ve talked about the uniqueness of the PE organization at Facebook. Do you think that a PE organization could be implemented outside Facebook and still feel like a PE organization to you?
-->

<strong>David：</strong> <a id="ref-ch13.html10"></a>让我们以生产工程为模型的更广泛的图景。我们在 Facebook 上讨论了 PE 组织的独特性。您是否认为 PE 组织可以在 Facebook 之外实施，并且对您来说仍然像一个 PE 组织？

<!-- English original
<strong>Pedro:</strong> Yes, I think a similar PE organization can be created elsewhere. I believe that Facebook’s secret sauce is actually the people we hire and how they get things done. There are a lot of cultural factors that might need to be there, but I’d be wrong to assume that we’re the only company that has a culture of autonomy, independence, empowerment, and healthy debate, among others. I do worry that other companies may adopt monikers and don’t adopt the cultural implications that come with them. I’ve talked with a lot of teams outside some of the bigger companies that will build an SRE team, and in reality, it’s just a rebranded SysAdmin team with a completely separate Ops role and no expectation of automation, collaboration, and equality. I believe it’s because they want to be able to attract people externally, but the work doesn’t necessarily change. The engagement model with the software engineers doesn’t change. The ability to influence change isn’t different. The relationship at the leadership levels and the shared accountability doesn’t exist.
-->

<strong>Pedro：</strong> 是的，我认为可以在其他地方创建一个类似的 PE 组织。我相信 Facebook 的秘诀实际上是我们雇用的人以及他们如何完成工作。有很多文化因素可能需要存在，但我认为我们是唯一一家拥有自主、独立、赋权和健康辩论的文化的公司是错误的。我确实担心其他公司可能会采用绰号，并且不采用随之而来的文化影响。我与一些将建立 SRE 团队的大公司之外的许多团队进行了交谈，实际上，这只是一个重塑的系统管理员团队，具有完全独立的运营角色，没有对自动化、协作和平等的期望。我相信这是因为他们希望能够在外部吸引人，但工作并不一定会改变。与软件工程师的参与模式不会改变。影响变革的能力没有什么不同。领导层的关系和共同的责任感是不存在的。

<!-- English original
I strongly believe that software teams should ultimately be accountable for their operations, but I also recognize that PEs can help ensure this isn’t too hectic. I want to emphasize again that PEs should not be doing operations <em>for</em> SWEs, they should be doing it <em>with</em> them. If this construct of working <em>with</em> others instead of <em>for</em> others exists, then I think this model can work in other places.
-->

我坚信软件团队最终应该对他们的运营负责，但我也认识到 PES 可以帮助确保这不会太忙。我想再次强调 PES 不应该进行操作<em>为</em>瑞典人，他们应该这样做<em>以</em>他们。如果这个工作结构<em>以</em>其他而不是<em>为</em>其他存在，那么我认为这个模型可以在其他地方工作。

<!-- English original
<strong>David:</strong> So how do you know whether an org is a PE org in the same way you define it?
-->

<strong>David：</strong> 那么你怎么知道一个组织是否是一个 PE 组织，就像你定义它的方式一样？

<!-- English original
<strong>Pedro:</strong> I want to be clear that the way we’ve built and run our org isn’t the only way. Many companies are trying to figure out how to best run operations in their environment and it’s great if they seek other models to reference—we should all be learning more from each other. However, this model isn’t one-size-fits-all. When companies are trying to build their organizations, they should pick and choose the things that work for them and the things that can apply to their environment. If they choose to implement some of the concepts I’ve talked about, modify them, and make them their own, that’s great. If, however, they try to follow some set of strict rules, I can almost guarantee that it will fail because everyone is different, every company is different, and every infrastructure challenge is different.
-->

<strong>Pedro：</strong> 我想清楚，我们构建和运行我们的组织的方式并不是唯一的方式。许多公司正试图弄清楚如何在其环境中最好地运营运营，如果他们寻求其他模型来参考，那就太好了——我们都应该互相学习更多。然而，这个模型不是一刀切的。当公司试图建立他们的组织时，他们应该挑选适合他们的东西以及适用于他们环境的东西。如果他们选择实现我所说的一些概念，修改它们，并让它们成为自己的，那就太好了。但是，如果他们试图遵守一些严格的规则，我几乎可以保证它会失败，因为每个人都是不同的，每个公司都是不同的，每个基础设施的挑战都是不同的。

<!-- English original
With that being said, if I had to quickly summarize the ways to evaluate the PE model, here are the main things to consider:
-->

话虽如此，如果我必须快速总结评估 PE 模型的方法，以下是要考虑的主要事项：

<!-- English original
- Shared on-call with an embedded and collaborative model
- Strong relationships with technical credibility
- Balance between operations and features
- Leadership accountable to delivering a feature-rich and stable system
-->

- 通过嵌入式和协作模型共享值班
- 具有技术可信度的牢固关系
- 操作和功能之间的平衡
- 领导负责提供功能丰富且稳定的系统

<!-- English original
Let’s break those down into a bit more detail.
-->

让我们将它们分解为更多细节。

<!-- English original
When I want to gauge how close another team is to our PE model, the first question I ask is: “Who is on call? When things go down, who is responding to a service outage?”
-->

当我想衡量另一个团队与我们的 PE 模型有多接近时，我问的第一个问题是：“值班是谁？当事情发生故障时，谁在回应服务中断？”

<!-- English original
If they respond that it’s SRE, production engineering, DevOps, or whatever, as opposed to software engineering (or a shared on-call rotation between SWE and the operational team), then I know they’re not building the PE model in the way we’ve defined it. In my opinion, the ultimate accountability for a service’s stability needs to fall on those who are building the service. If the primary builders are SWEs, then that’s who needs to be on call.
-->

如果他们回应说它是 SRE、生产工程、DevOps 或其他任何东西，而不是软件工程（或 SWE 和运营团队之间的共享值班轮换），那么我知道他们并没有按照我们定义的方式构建 PE 模型。在我看来，服务稳定性的最终责任需要落在那些正在建立服务的人身上。如果主要建设者是瑞典人，那么这就是需要随叫随到的人。

<!-- English original
Another factor I look for in determining how closely someone’s implementation resembles our model is related to equality and perception. In my experience, there are software engineering teams that look down on operational work and, conversely, operational teams that don’t respect pure software work. Internally, I use a framework that highlights that Different != Bad.
-->

我在确定某人的实施与我们的模型与我们的模型有多接近的另一个因素与平等和感知相关时寻找的另一个因素。根据我的经验，有一些软件工程团队看不起运营工作，相反，运营团队不尊重纯软件工作。在内部，我使用一个突出不同的框架！= BAD。

<!-- English original
Often, software engineers spend their mental time on algorithms and features instead of thinking about operational complexity. This isn’t inherently bad, but it can lead to perception issues from operations. PEs, on the other hand, spend mental time and energy on other things that aren’t purely software. Focusing on availability, scalability, operability, failure modes, security, deployments, reliability, and monitoring instead of software is also not inherently bad. The mental time spent is just on different things. It’s everyone’s responsibility to ensure there’s shared context with respect to decisions and actions being taken by everyone on the team. I look for this type of shared understanding in my evaluation of whether someone else is implementing a similar model.
-->

通常，软件工程师将精神上的时间花在算法和功能上，而不是考虑操作的复杂性。这本质上并不是坏事，但它可能会导致运营中的感知问题。另一方面，PE 将精神上的时间和精力花在其他不是纯粹软件的事情上。专注于可用性、可扩展性、可操作性、故障模式、安全性、部署、可靠性和监控而不是软件本质上也不是坏事。花费的精神时间只是在不同的事情上。每个人都有责任确保团队中每个人都采取的决定和行动有共同的背景。我在评估其他人是否正在实施类似的模型时寻找这种类型的共同理解。

<!-- English original
My typical follow-up question is about prioritization of features over operational stability. “When faced with prioritizing between features and operational stability, how often does operational stability lose?” When a team wants to build a service and repeatedly chooses to overrule the stability work even though they understand that the operational debt is going to be high, then the team is not succeeding at this model.
-->

我的典型后续问题是关于功能的优先级优先于操作稳定性。“当面临功能和操作稳定性之间的优先级时，运营稳定性会损失多久？” 当一个团队想要建立一个服务并反复选择推翻稳定性工作时，即使他们明白运营债务会很高，那么团队在这个模式上就没有成功。

<!-- English original
This leads me to another set of questions related to when the operational team is engaged in discussions regarding the architecture of a system. If the software team views the PEs, SREs, etc. as equal contributors, then discussions related to architecture will happen with both groups of people in the room. If they aren’t seen as equal, and the operational team is consulted after the fact, then the implementation isn’t going so well.
-->

这让我想到了与运营团队参与有关系统架构的讨论时的另一组问题。如果软件团队将 PES、SRE 等视为平等的贡献者，那么与房间内的两组人的讨论都将与建筑有关。如果他们不被视为平等，并且事后咨询运营团队，那么实施就不会那么顺利。

<!-- English original
I don’t think that any system or team will ever be perfect, but diversity of thought needs to exist in the team to build something that’s going to be feature-rich and resilient under pressure. This last factor has a lot more to do with the relationship than it does with the level of technical knowledge. If the relationship is adversarial or if there’s a large technical gap between the groups, the result will be a weaker system. If there’s trust between the groups, there’s shared technical understanding and the conversations are constructive, then a better, stronger system will be built.
-->

我认为任何系统或团队都不会完美，但团队中需要存在思想的多样性，以构建在压力下功能丰富且具有弹性的东西。这最后一个因素与这种关系有更多的关系，而不是与技术知识水平有关。如果这种关系是对抗性的，或者如果团队之间存在很大的技术差距，结果将是一个较弱的系统。如果团队之间有信任，则有共同的技术理解，对话是建设性的，那么将建立一个更好、更强大的系统。

<!-- English original
When it comes to features versus stability, I think everybody should win a little and lose a little. The software team should sometimes deprioritize features to ensure stability. The PE team should sometimes deprioritize some gains in stability to ensure features are being built. Stability shouldn’t regress, but sometimes it might be OK to hold the line. The software teams need to continue to innovate and PE’s role is to help enable this innovation by reducing the operational load and solve operational problems through software. PE also needs to simultaneously work with the software team to reduce operational complexity. If PE is 100% focused on stability and reliability, then the software teams may dismiss them and the critical work won’t happen. The work needs to be balanced over a longer time horizon. For example, some months may be heavily skewed toward features and then the following months may be heavily skewed toward operational stability. As long as this is balanced, then the implementation is working fine.
-->

在功能与稳定性方面，我认为每个人都应该赢一点，输一点。软件团队有时应该对功能进行优先级降低，以确保稳定性。PE 团队有时应该降低稳定性的一些收益，以确保功能正在构建。稳定性不应该倒退，但有时可以坚持下去。软件团队需要继续创新，PE 的作用是通过减少运营负荷并通过软件解决运营问题来帮助实现这一创新。PE 还需要与软件团队同时合作以降低运营复杂性。如果 PE 100% 专注于稳定性和可靠性，那么软件团队可能会忽略它们，关键工作不会发生。工作需要在更长的时间范围内平衡。例如，一些月份可能会严重偏向于功能，然后接下来的几个月可能会严重偏向于运营稳定性。只要这是平衡的，那么实现就可以正常工作了。

<!-- English original
The last component is related to accountability. If the system isn’t feature-rich and stable, are the leaders in software and operations held accountable together? When it comes to promotions and performance assessments, are these held to equal standards or are they different? At Facebook, for example, when we are assessing the performance of senior leaders in SWE and PE, we talk about them in the same set of discussions. Their impact, their ability to execute, work cross-functionally, and to build healthy organizations is held to the same standard.
-->

最后一个组成部分与问责制有关。如果系统功能丰富且不稳定，那么软件和运营的领导者是否一起负责？在促销和绩效评估方面，这些标准是平等的还是不同的？例如，在 Facebook 上，当我们评估 SWE 和 PE 高级领导者的表现时，我们会在同一组讨论中讨论它们。他们的影响力、他们的执行能力、跨职能工作和建立健康组织的能力都遵循同样的标准。

<!-- English original
As I said earlier, I do think that everyone’s implementation might be slightly different and they should pick and choose the things that work well in their environment. I’ve talked to a few companies, and while they aren’t doing the exact same things we are, overall, I think they’re being successful in their implementation<a id="ref-idm45637753016664"></a>.<a id="ref-idm45637753015480"></a><a id="ref-idm45637753007800"></a><a id="ref-idm45637753041496"></a><a id="ref-idm45637753019000"></a>
-->

正如我之前所说，我确实认为每个人的实现可能略有不同，他们应该选择在环境中运作良好的东西。我与一些公司进行了交谈，虽然他们没有做与我们完全相同的事情，但总的来说，我认为他们在实施方面取得了成功<a id="ref-idm45637753016664"></a>。<a id="ref-idm45637753015480"></a><a id="ref-idm45637753007800"></a><a id="ref-idm45637753041496"></a><a id="ref-idm45637753019000"></a>

<!-- English original
<a id="ref-idm45637753013080"></a>
-->

<a id="ref-idm45637753013080"></a>

<!-- English original
## Contributor Bio
-->

## 贡献者经历

<!-- English original
With over 20 years of experience in software design, architecture, and operating robust services at scale, Pedro Canahuati is the Vice President of Production Engineering and Security at Facebook. In this capacity, Canahuati is responsible for ensuring Facebook’s infrastructure is stable and that the data of its over two billion users is secure. Throughout Canahuati’s career, he has built and managed global engineering teams with a focus on operationally scaling companies to provide users with the best experience.
-->

Pedro Canahuati 拥有超过 20 年的软件设计、架构和大规模运营强大服务经验，是 Facebook 的生产工程和安全副总裁。以这种身份，Canahuati 负责确保 Facebook 的基础设施稳定，并且其超过 20 亿用户的数据是安全的。在卡纳瓦蒂的整个职业生涯中，他建立和管理了全球工程团队，专注于运营扩展公司，为用户提供最佳体验。
