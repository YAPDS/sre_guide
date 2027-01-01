{
  "title": "第 11 章　深受 DevOps 从业者欢迎的 SRE 模式",
  "heading": "第 11 章　深受 DevOps 从业者欢迎的 SRE 模式",
  "weight": 17,
  "translationKey": "seeking-sre/11-sre-patterns-loved-by-devops-people-everywhere",
  "source": "https://learning.oreilly.com/library/view/seeking-sre/9781491978856/ch11.html",
  "previous": "10-clearing-the-way-for-sre-in-the-enterprise",
  "following": "12-devops-and-sre-voices-from-the-community"
}

> **机器翻译**：本页为机器翻译初稿，部分内容已校订。

<!-- English original
# Chapter 11. SRE Patterns Loved by DevOps People Everywhere
-->

<!-- English original
<a id="ref-sre_patterns_loved_by_devops_people_every"></a>
-->

<a id="ref-sre_patterns_loved_by_devops_people_every"></a>

<!-- English original
<em>Gene Kim, IT Revolution</em>
-->

<em>Gene Kim，IT Revolution</em>

<!-- English original
> This is an edited excerpt from [<em>The DevOps Handbook</em>](http://shop.oreilly.com/product/9781942788003.do) by Gene Kim, Jez Humble, John Willis, and Patrick Debois (O’Reilly, 2016).
-->

> 这是 Gene Kim、Jez Humble、John Willis 和 Patrick Debois 的 [<em>DevOps 手册</em>](http://shop.oreilly.com/product/9781942788003.do) 的编辑摘录（O'Reilly，2016 年）。

<!-- English original
<a id="ref-ch11.html0"></a><a id="ref-ch11.html1"></a><a id="ref-ch11.html2"></a><a id="ref-ch11.html3"></a><a id="ref-ch11.html4"></a><a id="ref-ch11.html5"></a><a id="ref-ch11.html6"></a>When David Blank-Edelman asked me to contribute a chapter on the SRE body of knowledge and the impact it has had on the DevOps community, I gave a very enthusiastic “Yes!”
-->

<a id="ref-ch11.html0"></a><a id="ref-ch11.html1"></a><a id="ref-ch11.html2"></a><a id="ref-ch11.html3"></a><a id="ref-ch11.html4"></a><a id="ref-ch11.html5"></a><a id="ref-ch11.html6"></a>当 David Blank-Edelman 让我为 SRE 知识体系及其对 DevOps 社区的影响贡献一章时，我非常热情地“是！”

<!-- English original
Although some might argue that SRE and DevOps are mutually exclusive, I argue the opposite. In my opinion, it is difficult to overstate the impact that SRE has had on framing how the operations community can best contribute to organizational goals and improving the productivity of developers. <a id="ref-idm45637753571368"></a>As Ben Treynor Sloss, VP of SRE at Google, famously said in his 2014 SREcon presentation: “I define SRE as what happens when software engineers create an operations group.”
-->

尽管有些人可能会争辩说 SRE 和 DevOps 是相互排斥的，但我认为相反。在我看来，很难夸大 SRE 对构建运营社区如何最好地为组织目标做出贡献和提高开发人员生产力的影响。<a id="ref-idm45637753571368"></a>正如 Google SRE 副总裁 Ben Treynor Sloss 在他的 2014 年 SRECON 演示中所说的那样：“我将 SRE 定义为软件工程师创建运营组时会发生什么。”

<!-- English original
In that famous presentation, Treynor Sloss introduces the breathtaking concept of a truly self-balancing system, where an organization first decides on an acceptable error budget, which then guides the prioritization of nonfunctional requirements and gates the decision to deploy and release.
-->

在那次著名的演示文稿中，Treynor Sloss 引入了一个真正自我平衡系统的令人叹为观止的概念，组织首先决定可接受的错误预算，然后指导非功能性需求的优先级排序，并决定部署和发布的决定。

<!-- English original
During the research and writing of <em>The DevOps Handbook</em> (along with my coauthors Jez Humble, John Willis, and Patrick Debois), I couldn’t help but notice how many of the DevOps patterns that we love and now can take for granted were pioneered at Google.
-->

在<em>DevOps 手册</em>的研究和写作过程中（与我的合著者 Jez Humble、John Willis 和 Patrick DeBois 一起），我不禁注意到我们喜爱的 DevOps 模式有多少授予是在 Google 开创的。

<!-- English original
Here are three of my favorite patterns, excerpted from <em>The DevOps Handbook</em>, that can be traced to the SRE body of knowledge. Almost any organization can integrate them into its daily work.
-->

以下是我最喜欢的三个模式，摘自 <em>DevOps 手册</em>，可以追溯到 SRE 的知识体系。几乎任何组织都可以将它们整合到其日常工作中。

<!-- English original
<a id="ref-pattern_1_birth_of_automated_testing_at_g"></a>
-->

<a id="ref-pattern_1_birth_of_automated_testing_at_g"></a>

<!-- English original
## Pattern 1: Birth of Automated Testing at Google
-->

## 模式 1：Google 自动化测试的诞生

<!-- English original
<a id="ref-ch11.html7"></a><a id="ref-ch11.html8"></a><a id="ref-ch11.html9"></a><a id="ref-ch11.html10"></a><a id="ref-ch11.html11"></a>Automated testing addresses a truly significant and unsettling problem. Gary Gruver observes that “without automated testing, the more code we write, the more time and money is required to test our code—in most cases, this is a totally unscalable business model for any technology organization.”
-->

<a id="ref-ch11.html7"></a><a id="ref-ch11.html8"></a><a id="ref-ch11.html9"></a><a id="ref-ch11.html10"></a><a id="ref-ch11.html11"></a>自动化测试解决了一个真正重要且令人不安的问题。Gary Gruver 观察到“如果没有自动化测试，我们编写的代码越多，测试代码所需的时间和金钱就越多——在大多数情况下，这对于任何技术组织来说都是完全无法扩展的商业模式。”

<!-- English original
Although Google now undoubtedly exemplifies a culture that values automated testing at scale, this wasn’t always the case. <a id="ref-idm45637753551400"></a>In 2005, when Mike Bland joined the organization, deploying to <em>Google.com</em> was often extremely problematic, especially for the Google Web Server (GWS) team. As Bland explains:
-->

尽管 Google 现在无疑体现了一种重视大规模自动化测试的文化，但情况并非总是如此。<a id="ref-idm45637753551400"></a> 2005 年，当 Mike Bland 加入组织时，部署到 <em>google.com</em> 通常会出现极大的问题，尤其是对于 Google Web 服务器 (GWS) 团队。正如布兰德解释的那样：

<!-- English original
> The GWS team had gotten into a position in the mid-2000s where it was extremely difficult to make changes to the web server, a C++ application that handled all requests to Google’s home page and many other Google web pages. As important and prominent as [Google.com](http://Google.com) was, being on the GWS team was not a glamorous assignment—it was often the dumping ground for all the different teams who were creating various search functionality, all of whom were developing code independently of each other. They had problems such as builds and tests taking too long, code being put into production without being tested, and teams checking in large, infrequent changes that conflicted with those from other teams.
-->

> GWS 团队在 2000 年代中期进入了一个位置，很难对 Web 服务器进行更改，这是一个处理对 Google 主页和许多其他 Google 网页的所有请求的 C++ 应用程序。与 [google.com](http://Google.com) 一样重要和突出的是，加入 GWS 团队并不是一个迷人的任务——它通常是所有创建各种搜索功能的不同团队的垃圾场，他们都在开发代码。他们遇到的问题，例如构建和测试时间过长，代码在没有经过测试的情况下投入生产，团队检查与其他团队的大规模、不经常发生的更改。

<!-- English original
The consequences of this were large—search results could have errors or become unacceptably slow, affecting thousands of search queries on [<em>google.com</em>](https://google.com). The potential result was loss not only of revenue, but customer trust.
-->

其后果很大——搜索结果可能有错误或变得无法接受的慢，影响 [<em>google.com</em>](https://google.com) 上的数千个搜索查询。潜在的结果不仅是收入的损失，而且是客户的信任。

<!-- English original
Bland describes how it affected developers deploying changes: “Fear became the mind-killer. Fear stopped new team members from changing things because they didn’t understand the system. But fear also stopped experienced people from changing things because they understood it all too well.”<sup><a id="ref-ch12fn01-marker"></a>[1](#ref-ch12fn01)</sup> Bland was part of the group that was determined to solve this problem.
-->

布兰德描述了它如何影响开发人员部署变更：“恐惧变成了心灵杀手。恐惧阻止了新的团队成员因为他们不了解系统而改变事物。但恐惧也阻止了有经验的人改变事物，因为他们太了解了这一切。”<sup><a id="ref-ch12fn01-marker"></a>[1](#ref-ch12fn01)</sup> Bland 是确定的团队的一部分来解决这个问题。

<!-- English original
<a id="ref-idm45637753552824"></a>GWS team lead Bharat Mediratta believed automated testing would help. As Bland describes:
-->

<a id="ref-idm45637753552824"></a>GWS 团队负责人 Bharat Mediratta 认为自动化测试会有所帮助。正如布兰德所描述的：

<!-- English original
> They created a hard line: no changes would be accepted into GWS without accompanying automated tests. They set up a continuous build and religiously kept it passing. They set up test coverage monitoring and ensured that their level of test coverage went up over time. They wrote up policy and testing guides and insisted that contributors both inside and outside the team follow them.
-->

> 他们形成了一条强硬路线：如果不伴随自动化测试，GWS 不会接受任何更改。他们建立了一个连续的建筑，并虔诚地保持它的通过。他们设置了测试覆盖率监控，并确保他们的测试覆盖率随着时间的推移而上升。他们撰写了政策和测试指南，并坚持让团队内外的贡献者遵循他们的态度。

<!-- English original
The results were startling. As Bland notes:
-->

结果令人吃惊。正如布兰德所说：

<!-- English original
> GWS quickly became one of the most productive teams in the company, integrating large numbers of changes from different teams every week while maintaining a rapid release schedule. New team members were able to make productive contributions to this complex system quickly, thanks to good test coverage and code health. Ultimately, their radical policy enabled the [Google.com](http://Google.com) home page to quickly expand its capabilities and thrive in an amazingly fast-moving and competitive technology landscape.
-->

> GWS 迅速成为公司中最有效率的团队之一，每周整合来自不同团队的大量变更，同时保持快速的发布时间表。得益于良好的测试覆盖率和代码健康，新的团队成员能够快速为这个复杂的系统做出富有成效的贡献。最终，他们激进的政策使 [google.com](http://Google.com) 主页能够快速扩展其能力并在惊人的快速发展和竞争激烈的技术环境中蓬勃发展。

<!-- English original
But GWS was still a relatively small team in a large and growing company. The team wanted to expand these practices across the entire organization. Thus, the Testing Grouplet was born, an informal group of engineers who wanted to elevate automated testing practices across the entire organization. Over the next five years, they helped replicate this culture of automated testing across all of Google.<sup><a id="ref-ch12fn02-marker"></a>[2](#ref-ch12fn02)</sup>
-->

但 GWS 在一家大型且不断发展的公司中仍然是一个相对较小的团队。该团队希望在整个组织中扩展这些实践。因此，测试小组诞生了，这是一组非正式的工程师，他们希望在整个组织中提升自动化测试实践。在接下来的五年里，他们帮助在整个 Google 中复制了这种自动化测试文化。<sup><a id="ref-ch12fn02-marker"></a>[2](#ref-ch12fn02)</sup>

<!-- English original
Now when any Google developer commits code, it is automatically run against a suite of hundreds of thousands of automated tests. If the code passes, it is automatically merged into trunk, ready to be deployed into production. Many Google properties build hourly or daily, then pick which builds to release; others adopt a continuous “Push on Green” delivery philosophy.
-->

现在，当任何 Google 开发人员提交代码时，它会自动针对数十万个自动化测试套件运行。如果代码通过，它会自动合并到 Trunk 中，准备部署到生产环境中。许多 Google 属性每小时或每天构建一次，然后选择要发布的版本；其他人则采用连续的“推动绿色”交付理念。

<!-- English original
The stakes are higher than ever—a single code deployment error at Google can take down every property, all at the same time (such as a global infrastructure change or when a defect is introduced into a core library that every property depends upon).
-->

风险比以往任何时候都高——Google 的单个代码部署错误可以同时击倒每个属性（例如全球基础设施更改或每个属性依赖的核心库中引入缺陷时）。

<!-- English original
<a id="ref-idm45637753530920"></a>Eran Messeri, an engineer in the Google Developer Infrastructure group, notes, “Large failures happen occasionally. You’ll get a ton of instant messages and engineers knocking on your door. \[When the deployment pipeline is broken,\] we need to fix it right away, because developers can no longer commit code. Consequently, we want to make it very easy to roll back.”
-->

<a id="ref-idm45637753530920"></a>Google 开发者基础设施小组的工程师 Eran Messeri 指出，“偶尔会发生大故障。你会得到大量的即时消息和工程师敲门。\[当部署管道被破坏时，\]我们需要立即修复它，因为开发人员不能再提交代码了，因此，我们希望让它变得非常容易回滚。”

<!-- English original
What enables this system to work at Google is engineering professionalism and a high-trust culture that assumes everyone wants to do a good job as well as the ability to detect and correct issues quickly. Messeri explains:
-->

使该系统能够在 Google 工作的是工程专业性和高度信任文化，假设每个人都想做好工作以及快速检测和纠正问题的能力。梅塞里解释说：

<!-- English original
> There are no hard policies at Google, such as, “If you break production for more than 10 projects, you have an SLA to fix the issue within 10 minutes.” Instead, there is mutual respect between teams and an implicit agreement that everyone does whatever it takes to keep the deployment pipeline running. We all know that one day, I’ll break your project by accident; the next day, you may break mine.
-->

> Google 没有任何硬政策，例如“如果你在 10 个以上项目中断生产，你就有一个 SLA 在 10 分钟内解决问题。” 相反，团队之间存在相互尊重，并表示每个人都不惜一切代价保持部署管道的运行。我们都知道有一天，我会偶然破坏你的项目；第二天，你可能会打破我的。

<!-- English original
<a id="ref-idm45637753533368"></a>What Mike Bland and the Testing Grouplet team achieved has made Google one of the most productive technology organizations in the world. By 2013, automated testing and continuous integration at Google enabled more than 4,000 small teams to work together and stay productive, all simultaneously developing, integrating, testing, and deploying their code into production. All their code is in a single, shared repository, made up of billions of files, all being continuously built and integrated, with 50% of their code being changed each month. Some other impressive statistics on their performance include the following:
-->

<a id="ref-idm45637753533368"></a>Mike Bland 和 Testing Grouplet 团队所取得的成就使 Google 成为世界上最高效的技术组织之一。到 2013 年，Google 的自动化测试和持续集成使 4,000 多个小型团队能够一起工作并保持生产力，同时开发、集成、测试和部署代码到生产中。他们所有的代码都在一个共享的存储库中，由数十亿个文件组成，所有文件都在不断构建和集成，每个月有 50% 的代码被更改。其他一些令人印象深刻的统计数据包括：

<!-- English original
- 40,000 code commits/day
- 50,000 builds/day (on weekdays, this can exceed 90,000)
- 120,000 automated test suites
- 75 million test cases run daily
- 100-plus engineers working on the test engineering, continuous integration, and release engineering tooling to increase developer productivity (making up 0.5% of the R&amp;D workforce)<a id="ref-idm45637753526584"></a><a id="ref-idm45637753540456"></a><a id="ref-idm45637753527320"></a><a id="ref-idm45637753524088"></a><a id="ref-idm45637753522712"></a>
-->

- 40,000 代码提交/天
- 50,000 次/天（工作日，这可能超过 90,000）
- 120,000 个自动化测试套件
- 每天运行 7500 万个测试用例
- 从事测试工程、持续集成和释放工程工具的 100 多名工程师，以提高开发人员的生产力（占研发人员的 0.5%）<a id="ref-idm45637753526584"></a><a id="ref-idm45637753540456"></a><a id="ref-idm45637753527320"></a><a id="ref-idm45637753524088"></a><a id="ref-idm45637753522712"></a>

<!-- English original
<a id="ref-pattern_2_launch_and_handoff_readiness_re"></a>
-->

<a id="ref-pattern_2_launch_and_handoff_readiness_re"></a>

<!-- English original
## Pattern 2: Launch and Handoff Readiness Review at Google
-->

## 模式 2：Google 的上线与交接就绪评审

<!-- English original
<a id="ref-ch11.html13"></a><a id="ref-ch11.html14"></a><a id="ref-ch11.html15"></a><a id="ref-ch11.html16"></a>Even when developers are writing and running their code in production-like environments in their daily work, operations can still experience disastrous production releases because it is the first time we actually see how our code behaves during a release and under true production conditions. This result occurs because operational learnings often happen too late in the software life cycle.
-->

<a id="ref-ch11.html13"></a><a id="ref-ch11.html14"></a><a id="ref-ch11.html15"></a><a id="ref-ch11.html16"></a>即使开发人员在日常工作中在类似于生产环境的环境中编写和运行他们的代码，操作仍然会遇到灾难性的生产版本，因为这是我们第一次真正看到代码在发布时和真实生产条件下的表现。出现此结果是因为操作学习经常在软件生命周期中发生得太晚。

<!-- English original
When this is left unaddressed, the result is often production software that is difficult to operate. As an anonymous ops engineer once said, “In our group, most system administrators lasted only six months. Things were always breaking in production, the hours were insane, and application deployments were painful beyond belief—the worst part was pairing the application server clusters, which would take us six hours. During each moment, we all felt like the developers personally hated us.”
-->

当这一点没有得到解决时，结果往往是难以操作的生产软件。正如一位匿名操作工程师曾经说过的，“在我们的团队中，大多数系统管理员只持续了六个月。事情总是在生产中破裂，时间是疯狂的，应用程序的部署令人难以置信——最糟糕的部分是将应用程序服务器集群配对，这将需要我们六个小时的时间。所有人都觉得开发人员个人讨厌我们。”

<!-- English original
This can be an outcome of not having enough ops engineers to support all the product teams and the services we already have in production, which can happen in both functionally and market-oriented teams.
-->

这可能是由于没有足够的运营工程师来支持所有产品团队和我们已经在生产中的服务，这可能发生在功能性和市场导向的团队中。

<!-- English original
One potential countermeasure is to do what Google does, which is have development groups self-manage their services in production before they become eligible for a centralized ops group to manage. By having developers be responsible for deployment and production support, we are far more likely to have a smooth transition to operations.
-->

一种潜在的对策是做 Google 所做的事情，即让开发团队在他们有资格获得集中的运营集团管理之前在他们的生产中自我管理他们的服务。通过让开发人员负责部署和生产支持，我们更有可能顺利过渡到运营。

<!-- English original
To prevent the possibility of problematic, self-managed services going into production and creating organizational risk, we can define launch requirements that must be met in order for services to interact with real customers and be exposed to real production traffic. Furthermore, to help the product teams, ops engineers should act as consultants to help them make their services production-ready.
-->

为了防止有问题的、自我管理的服务投入生产并产生组织风险的可能性，我们可以定义必须满足的发布要求，以便服务与真实客户互动并接触到真实的生产流量。此外，为了帮助产品团队，OPS 工程师应充当顾问，以帮助他们为生产做好准备。

<!-- English original
By creating launch guidance, we help ensure that every product team benefits from the cumulative and collective experience of the entire organization, especially operations. Launch guidance and requirements will likely include the following:
-->

通过创建发布指南，我们帮助确保每个产品团队都能从整个组织的累积和集体经验中受益，尤其是运营。发射指南和要求可能包括以下内容：

<!-- English original
**<dfn>Defect counts and severity</dfn>**
-->

**<dfn>缺陷计数和严重性</dfn>**

<!-- English original
Does the application actually perform as designed?
-->

应用程序是否实际按设计执行？

<!-- English original
**<dfn>Type/frequency of pager alerts</dfn>**
-->

**<dfn>值班告警的类型/频率</dfn>**

<!-- English original
Is the application generating an unsupportable number of alerts in production?
-->

应用程序在生产中是否生成了数量不支持的告警？

<!-- English original
**<dfn>Monitoring coverage</dfn>**
-->

**<dfn>监控覆盖率</dfn>**

<!-- English original
Is the coverage of monitoring sufficient to restore service when things go wrong?
-->

当出现问题时，监控的覆盖范围是否足以恢复服务？

<!-- English original
**<dfn>System architecture</dfn>**
-->

**<dfn>系统架构</dfn>**

<!-- English original
Is the service loosely coupled enough to support a high rate of changes and deployments in production?
-->

服务是否松散地耦合到足以支持生产中的高变化率和部署？

<!-- English original
**<dfn>Deployment process</dfn>**
-->

**<dfn>部署过程</dfn>**

<!-- English original
Is there a predictable, deterministic, and sufficiently automated process to deploy code into production?
-->

是否有一个可预测的、确定性和足够自动化的流程来将代码部署到生产中？

<!-- English original
**<dfn>Production hygiene</dfn>**
-->

**<dfn>生产卫生</dfn>**

<!-- English original
Is there evidence of enough good production habits that would allow production support to be managed by anyone else?
-->

是否有足够的良好生产习惯可以让其他人管理生产支持的证据？

<!-- English original
Superficially, these requirements might appear similar to traditional production checklists we have used in the past. However, the key differences are that we require effective monitoring to be in place, deployments to be reliable and deterministic, and an architecture that supports fast and frequent deployments.
-->

从表面上看，这些要求可能与我们过去使用的传统生产清单相似。然而，关键的区别在于我们需要有效的监控、可靠和确定性的部署以及支持快速和频繁部署的架构。

<!-- English original
If any deficiencies are found during the review, the assigned ops engineer should help the feature team resolve the issues or even help re-engineer the service if necessary so that it can be easily deployed and managed in production.
-->

如果在审查过程中发现任何缺陷，指定的 OPS 工程师应帮助特征团队解决问题，甚至在必要时帮助重新设计服务，以便在生产中轻松部署和管理它。

<!-- English original
At this time, we might also want to learn whether this service is subject to any regulatory compliance objectives or if it is likely to be in the future:
-->

目前，我们可能还想了解此服务是否符合任何法规合规性目标，或者未来是否可能：

<!-- English original
- Does the service generate a significant amount of revenue? (For example, if it is more than 5% of total revenue of a publicly held US corporation, it is a “significant account” and in-scope for compliance with Section 404 of the Sarbanes-Oxley Act of 2002 \[SOX\].)
- Does the service have high user traffic or have high outage/impairment costs (i.e., do operational issues risk creating availability or reputational risk)?
- Does the service store payment cardholder information such as credit card numbers, or personally identifiable information such as Social Security numbers or patient care records? Are there other security issues that could create regulatory, contractual obligation, privacy, or reputation risk?
- Does the service have other regulatory or contractual compliance requirements associated with it, such as US export regulations, PCI-DSS, HIPAA, and so forth?
-->

- 该服务是否产生了大量的收入？（例如，如果它占美国上市公司总收入的 5% 以上，则它是一个“重大账户”，并且在遵守 2002 年萨班斯-奥克斯利法案第 404 条的范围内 \[索克斯\]。）
- 该服务是否具有高用户流量或具有高服务中断/损坏成本（即运营问题是否有可能导致可用性或声誉风险）？
- 服务是否存储了信用卡号码等支付卡持有人信息或个人身份信息（如社会安全号码或患者护理记录）？是否有其他可能造成监管、合同义务、隐私或声誉风险的安全问题？
- 该服务是否有与之相关的其他监管或合同合规要求，例如美国出口法规、PCI-DSS、HIPAA 等？

<!-- English original
This information helps ensure that we effectively manage not only the technical risks associated with this service, but also potential security and compliance risks. It also provides essential input into the design of the production control environment. See examples of the launch and handoff readiness reviews in Figures [11-1](#ref-fig1101) and [11-2](#ref-quotation_marklaunch_readiness_review_and).
-->

此信息有助于确保我们不仅有效地管理与此服务相关的技术风险，还有效管理潜在的安全和合规风险。它还为生产控制环境的设计提供了必要的投入。请参阅图 [11-1](#ref-fig1101) 和 [11-2](#ref-quotation_marklaunch_readiness_review_and) 中的启动和交接准备审查示例。

<!-- English original
<a id="ref-fig1101"></a>
-->

<a id="ref-fig1101"></a>

<!-- English original
![The launch readiness review” at Google](assets/ssre_1101.png)
-->

![Google 的发布准备审查”](assets/ssre_1101.png)

<!-- English original
<em>Figure 11-1. The launch readiness review at Google (source: [“SRE@Google: Thousands of DevOps Since 2004”](https://www.youtube.com/watch?v=iIuTnhdTzK0), YouTube video, 45:57, posted by USENIX, January 12, 2012)</em>
-->

<em>图 11-1　Google 的发布准备审查（来源：[“sre@google：自 2004 年以来的数千个 DevOps”](https://www.youtube.com/watch?v=iIuTnhdTzK0)，YouTube 视频，45:57，由 Usenix 发布，2012 年 1 月 12 日）</em>

<!-- English original
<a id="ref-quotation_marklaunch_readiness_review_and"></a>
-->

<a id="ref-quotation_marklaunch_readiness_review_and"></a>

<!-- English original
![The handoffs readiness review” at Google](assets/ssre_1102.png)
-->

![Google 的移交准备审查”](assets/ssre_1102.png)

<!-- English original
<em>Figure 11-2. The handoffs readiness review at Google (source: [“SRE@Google: Thousands of DevOps Since 2004”](https://www.youtube.com/watch?v=iIuTnhdTzK0), YouTube video, 45:57, posted by USENIX, January 12, 2012)</em>
-->

<em>图 11-2　Google 的移交准备审查（来源：[“sre@google：自 2004 年以来的数千个 DevOps”](https://www.youtube.com/watch?v=iIuTnhdTzK0)，YouTube 视频，45:57，由 Usenix 发布，2012 年 1 月 12 日）</em>

<!-- English original
<a id="ref-idm45637753485400"></a>As Tom Limoncelli, coauthor of <em>The Practice of Cloud System Administration</em> (Addison-Wesley, 2002) and a former site reliability engineer at Google, mentions in one of his talks, “In the best case, product teams have been using the LRR checklist as a guideline, working on fulfilling it in parallel with developing their service, and reaching out to SREs to get help when they need it.” Furthermore, Limoncelli once told me in 2016:
-->

<a id="ref-idm45637753485400"></a>正如<em>云系统管理实践</em>（Addison-Wesley，2002）和 Google 的前 SRE 工程师的合著者 Tom Limoncelli 在他的一项演讲中提到的，“在最好的情况下，产品团队一直在使用 LRR 清单作为指导，在开发他们的服务的同时实现它，并在他们需要时联系 SRE 以获得帮助。” 此外，Limoncelli 在 2016 年曾告诉我：

<!-- English original
> The teams that have the fastest HRR production approval are the ones that worked with SREs earliest, from the early design stages up until launch. And the great thing is, it’s always easy to get an SRE to volunteer to help with your project. Every SRE sees value in giving advice to project teams early and will likely volunteer a few hours or days to do just that.
-->

> 获得 HRR 生产批准最快的团队是最早与 SRE 合作的团队，从早期设计阶段到发布。最棒的是，让 SRE 自愿帮助您完成项目总是很容易的。每个 SRE 都认为提前向项目团队提供建议是有价值的，并且可能会自愿花费数小时或数天来做到这一点。

<!-- English original
The practice of SREs helping product teams early is an important cultural norm that is continually reinforced at Google. Limoncelli explained, “Helping product teams is a long-term investment that will pay off many months later when it comes time to launch. It is a form of ‘good citizenship’ and ‘community service’ that is valued; it is routinely considered when evaluating engineers for SRE promotions.”<a id="ref-idm45637753482168"></a><a id="ref-idm45637753476888"></a><a id="ref-idm45637753473912"></a><a id="ref-idm45637753472488"></a>
-->

SRE 尽早帮助产品团队的做法是 Google 不断加强的重要文化规范。Limoncelli 解释说：“帮助产品团队是一项长期投资，在推出时将在数月后得到回报。这是一种被重视的‘良好公民’和‘社区服务’的形式；在评估 SRE 工程师时，通常会考虑这种形式。促销活动。”<a id="ref-idm45637753482168"></a><a id="ref-idm45637753476888"></a><a id="ref-idm45637753473912"></a><a id="ref-idm45637753472488"></a>

<!-- English original
<a id="ref-pattern_3_create_a_shared_source_code_rep"></a>
-->

<a id="ref-pattern_3_create_a_shared_source_code_rep"></a>

<!-- English original
## Pattern 3: Create a Shared Source Code Repository
-->

## 模式 3：创建共享源代码库

<!-- English original
<a id="ref-ch11.html17"></a><a id="ref-ch11.html18"></a><a id="ref-ch11.html19"></a><a id="ref-ch11.html20"></a>A firm-wide, shared source-code repository is one of the most powerful mechanisms used to integrate local discoveries across the entire organization. When engineers update anything in the source code repository (e.g., a shared library), it rapidly and automatically propagates to every other service that uses that library, and it is integrated through each team’s deployment pipeline.
-->

<a id="ref-ch11.html17"></a><a id="ref-ch11.html18"></a><a id="ref-ch11.html19"></a><a id="ref-ch11.html20"></a>公司范围内的共享源代码库是用于整合整个组织的本地发现的最强大的机制之一。当工程师更新源代码库（例如共享库）中的任何内容时，它会快速自动传播到使用该库的所有其他服务，并通过每个团队的部署管道进行集成。

<!-- English original
Google is one of the largest examples of using an organization-wide shared source-code repository. By 2015, Google had a single shared source-code repository with more than 1 billion files and more than 2 billion lines of code. This repository is used by every one of its 25,000 engineers and spans every Google property, including Google Search, Google Maps, Google Docs, Google+, Google Calendar, Gmail, and YouTube.<sup><a id="ref-ch12fn03-marker"></a>[3](#ref-ch12fn03)</sup>
-->

Google 是使用整个组织范围的共享源代码库的最大示例之一。到 2015 年，Google 拥有一个共享的源代码库，拥有超过 10 亿个文件和超过 20 亿行代码。其 25,000 名工程师中的每一位都使用此存储库，并涵盖每个 Google 属性，包括 Google 搜索、Google 地图、Google 文档、Google+、Google 日历、Gmail 和 YouTube。<sup><a id="ref-ch12fn03-marker"></a>[3](#ref-ch12fn03)</sup>

<!-- English original
One of the valuable results of this is that engineers can leverage the diverse expertise of everyone in the organization. <a id="ref-idm45637753459992"></a>Rachel Potvin, a Google engineering manager overseeing the Developer Infrastructure group, told [<em>Wired</em>](https://www.wired.com/2015/09/google-2-billion-lines-codeand-one-place/) that every Google engineer can access “a wealth of libraries” because “almost everything has already been done.”
-->

其中有价值的结果之一是工程师可以利用组织中每个人的多样化专业知识。<a id="ref-idm45637753459992"></a>负责开发开发者基础设施组的 Google 工程经理 Rachel Potvin 告诉[<em>有线</em>](https://www.wired.com/2015/09/google-2-billion-lines-codeand-one-place/)，每个 Google 工程师都可以访问“丰富的库”，因为“几乎所有事情都已经完成了。”

<!-- English original
<a id="ref-idm45637753464872"></a>Furthermore, as Eran Messeri explains, one of the advantages of using a single repository is that it allows users to easily access all of the code in its most up-to-date form, without the need for coordination.
-->

<a id="ref-idm45637753464872"></a>此外，正如 Eran Messeri 所解释的那样，使用单个存储库的优点之一是它允许用户以最新形式轻松访问所有代码，而无需协调。

<!-- English original
We put into our shared source-code repository not only source code, but also other artifacts that encode knowledge and learning, including the following:
-->

我们不仅将源代码和其他编码知识和学习的工件放入共享的源代码库中，包括以下内容：

<!-- English original
- Configuration standards for our libraries, infrastructure, and environments (Chef recipes, Puppet manifests, etc.)
- Deployment tools
- Testing standards and tools, including security
- Deployment pipeline tools
- Monitoring and analysis tools
- Tutorials and standards
-->

- 我们的库、基础设施和环境（厨师食谱、木偶清单等）的配置标准
- 部署工具
- 测试标准和工具，包括安全性
- 部署管道工具
- 监控和分析工具
- 教程和标准

<!-- English original
Encoding knowledge and sharing it through this repository is one of the most powerful mechanisms we have for propagating knowledge. <a id="ref-idm45637753454392"></a>As Randy Shoup told me in 2014:
-->

对知识进行编码并通过此存储库共享是我们传播知识的最强大机制之一。<a id="ref-idm45637753454392"></a>正如 Randy Shoup 在 2014 年告诉我的那样：

<!-- English original
> The most powerful mechanism for preventing failures at Google is the single code repository. Whenever someone checks in anything into the repo, it results in a new build, which always uses the latest version of everything. Everything is built from source rather than dynamically linked at runtime—there is always a single version of a library that is the current one in use, which is what gets statically linked during the build process.
-->

> 在 Google 上防止故障的最强大机制是单个代码存储库。每当有人在 repo 中签入任何内容时，都会产生一个新版本，它始终使用最新版本的所有内容。一切都是从源代码构建的，而不是在运行时动态链接的——库中总是有一个版本的库，它是当前正在使用的库，这是构建过程中静态链接的内容。

<!-- English original
<a id="ref-idm45637753452328"></a>In his book, Tom Limoncelli states that the value of having a single repository for an entire organization is so powerful, it is difficult to even explain.
-->

<a id="ref-idm45637753452328"></a>在他的书中，Tom Limoncelli 指出，为整个组织拥有一个存储库的价值是如此强大，甚至难以解释。

<!-- English original
> You can write a tool exactly once and have it be usable for all projects. You have 100% accurate knowledge of who depends on a library; therefore, you can refactor it and be 100% sure of who will be affected and who needs to test for breakage. I could probably list a hundred more examples. I can’t express in words how much of a competitive advantage this is for Google.
-->

> 您可以只编写一次工具并使其可用于所有项目。您对依赖图书馆的人有 100% 准确的了解；因此，您可以重构它并 100% 确定谁会受到影响以及谁需要测试破损。我可能会再列出一百个例子。我无法用语言表达这对 Google 有多大的竞争优势。

<!-- English original
At Google, every library (e.g., libc, OpenSSL, as well as internally developed libraries such as Java threading libraries) has an owner who is responsible for ensuring that the library not only compiles, but also successfully passes the tests for all projects that depend upon it, much like a real-world librarian. That owner is also responsible for migrating each project from one version to the next.
-->

在 Google，每个库（例如，libc、openssl，以及内部开发的库，如 Java 线程库）都有一个所有者，负责确保库不仅编译，而且成功通过所有依赖它的项目的测试，就像一个现实世界一样图书管理员。该所有者还负责将每个项目从一个版本迁移到下一个版本。

<!-- English original
Consider the real-life example of an organization that runs 81 different versions of the Java Struts framework library in production—all but one of those versions have critical security vulnerabilities, and maintaining all of those versions, each with its own quirks and idiosyncrasies, creates significant operational burden and stress. Furthermore, all of this variance makes upgrading versions risky and unsafe, which in turn discourages developers from upgrading. And the cycle continues.
-->

考虑一个在生产中运行 81 个不同版本的 Java Struts 框架库的组织的真实示例——除了这些版本中的一个版本之外，所有版本都具有严重的安全漏洞，并且维护所有这些版本，每个版本都有自己的怪癖和特性操作负担和压力。此外，所有这些差异使升级版本具有风险和不安全性，进而阻止开发人员升级。循环继续。

<!-- English original
The single source repository solves much of this problem, as well as having automated tests that allow teams to migrate to new versions safely and confidently.
-->

单一源存储库解决了大部分问题，并进行了自动化测试，允许团队安全可靠地迁移到新版本。

<!-- English original
If we are not able to build everything off a single source tree, we must find another means to maintain known good versions of the libraries and their dependencies. For instance, we might have an organization-wide repository such as Nexus, Artifactory, or a Debian or RPM repository, which we must then update where there are known vulnerabilities, both in these repositories and in production systems.<a id="ref-idm45637753438936"></a><a id="ref-idm45637753443192"></a><a id="ref-idm45637753439704"></a><a id="ref-idm45637753451528"></a>
-->

如果我们无法从单个源树中构建所有内容，我们必须找到另一种方法来维护已知的库及其依赖项的良好版本。例如，我们可能有一个组织范围的存储库，例如 Nexus、Artifactory 或 Debian 或 RPM 存储库，然后我们必须在这些存储库和生产系统中的已知漏洞的地方更新它们。<a id="ref-idm45637753438936"></a><a id="ref-idm45637753443192"></a><a id="ref-idm45637753439704"></a><a id="ref-idm45637753451528"></a>

<!-- English original
<a id="ref-conclusion_ch11"></a>
-->

<a id="ref-conclusion_ch11"></a>

<!-- English original
## Conclusion
-->

## 小结

<!-- English original
I hope these patterns show a glimpse of the obvious bridges between SRE and DevOps—they have far more in common than most would imagine and are certainly grounded in similar principles and goals.<a id="ref-idm45637753435112"></a><a id="ref-idm45637753435800"></a><a id="ref-idm45637753437048"></a><a id="ref-idm45637753434056"></a><a id="ref-idm45637753432680"></a><a id="ref-idm45637753431304"></a><a id="ref-idm45637753429928"></a>
-->

我希望这些模式能看到 SRE 和 DevOps 之间明显的桥梁——它们的共同点远远超出大多数人的想象，而且肯定基于类似的原则和目标。<a id="ref-idm45637753435112"></a><a id="ref-idm45637753435800"></a><a id="ref-idm45637753437048"></a><a id="ref-idm45637753434056"></a><a id="ref-idm45637753432680"></a><a id="ref-idm45637753431304"></a><a id="ref-idm45637753429928"></a>

<!-- English original
<a id="ref-further_reading_and_source_material"></a>
-->

<a id="ref-further_reading_and_source_material"></a>

<!-- English original
## Further Reading and Source Material
-->

## 进一步阅读和源材料

<!-- English original
- DevOps Enterprise Summit 2015 talk by Mike Bland: [“Pain Is Over, If You Want It”](http://www.slideshare.net/ITRevolution/does15-mike-bland-pain-is-over-if-you-want-it-55236521), Slideshare.net, posted by Gene Kim, November 18, 2015.
- GOTO Conference talk by Eran Messeri, “What Goes Wrong When Thousands of Engineers Share the Same Continuous Build?” Aarhus, Denmark, October 2, 2013.
- Tom Limoncelli, [“SRE@Google: Thousands Of DevOps Since 2004”](http://www.youtube.com/watch?v=iIuTnhdTzK0), YouTube video of USENIX Association Talk, NYC, posted by USENIX, 45:57, posted January 12, 2012.
- Ben Treynor, [“Keys to SRE”](https://www.usenix.org/conference/srecon14/technical-sessions/presentation/keys-sre) (presentation, Usenix SREcon14, Santa Clara, CA, May 30, 2014).
- Cade Metz, [“Google Is 2 Billion Lines of Code—and It’s All in One Place”](http://www.wired.com/2015/09/google-2-billion-lines-codeand-one-place/), <em>Wired</em>, September 16, 2015.
- Eran Messeri, [“What Goes Wrong When Thousands of Engineers Share the Same Continuous Build?”](http://scribes.tweetscriber.com/realgenekim/206) (2013).
- Tom Limoncelli, [“Yes, you can really work from HEAD”](http://everythingsysadmin.com/2014/03/yes-you-really-can-work-from-head.html), EverythingSysAdmin.com, March 15, 2014.
- Tom Limoncelli, [“Python is better than Perl6”](https://everythingsysadmin.com/2011/01/python-is-better-than-perl6.html), [EverythingSysAdmin.com](http://EverythingSysAdmin.com), January 10, 2011.
- “Which programming languages does Google use internally?,” [Quora.com](http://Quora.com) forum, accessed May 29, 2016; [“When will Google permit languages other than Python, C++, Java and Go to be used for internal projects?”](https://www.quora.com/When-will-Google-permit-languages-other-than-Python-C-Java-and-Go-to-be-used-for-internal-projects/answer/Neil-Kandalgaonkar), [Quora.com](http://Quora.com) forum, accessed May 29, 2016.
- Tom Limoncelli, Strata Chalup, and Christina Hogan, <em>The Practice of Cloud System Administration</em> (Addison-Wesley: 2002).
-->

- DevOps Enterprise Summit 2015 Mike Bland 演讲：[“如果你想要的话，痛苦已经结束”](http://www.slideshare.net/ITRevolution/does15-mike-bland-pain-is-over-if-you-want-it-55236521)，Slideshare.net，Gene Kim 发布，2015 年 11 月 18 日。
- Eran Messeri 的 GoTo Conference Talk：“当数千名工程师共享相同的连续构建时，会出现什么问题？” 2013 年 10 月 2 日，丹麦奥胡斯。
- Tom Limoncelli，[“sre@google：自 2004 年以来的数千个 DevOps”](http://www.youtube.com/watch?v=iIuTnhdTzK0)，纽约 Usenix 协会谈话的 YouTube 视频，由 Usenix 发布，45:57，发布于 1 月 12 日，2012。
- Ben Treynor，[“SRE 的钥匙”](https://www.usenix.org/conference/srecon14/technical-sessions/presentation/keys-sre)（演示文稿，Usenix Srecon14，加利福尼亚州圣克拉拉，2014 年 5 月 30 日）。
- Cade Metz，[“Google 是 20 亿行代码——它就在一个地方”](http://www.wired.com/2015/09/google-2-billion-lines-codeand-one-place/)，<em>有线</em>，2015 年 9 月 16 日。
- Eran Messeri, [“当数千名工程师共享相同的连续构建时会出现什么问题？”](http://scribes.tweetscriber.com/realgenekim/206) (2013)。
- Tom Limoncelli，[“是的，你真的可以从头开始工作”](http://everythingsysadmin.com/2014/03/yes-you-really-can-work-from-head.html)，Everythingsysadmin.com，2014 年 3 月 15 日。
- Tom Limoncelli，[“Python 优于 Perl6”](https://everythingsysadmin.com/2011/01/python-is-better-than-perl6.html)，[EverythingSysadmin.com](http://EverythingSysAdmin.com)，2011 年 1 月 10 日。
- “Google 在内部使用哪些编程语言？”[quora.com](http://Quora.com) 论坛，2016 年 5 月 29 日访问；[“Google 什么时候允许使用 Python、C++、Java 和 Go 以外的语言用于内部项目？”](https://www.quora.com/When-will-Google-permit-languages-other-than-Python-C-Java-and-Go-to-be-used-for-internal-projects/answer/Neil-Kandalgaonkar)，[quora.com](http://Quora.com) 论坛，2016 年 5 月 29 日访问。
- Tom Limoncelli、Strata Chalup 和 Christina Hogan，<em>云系统管理的实践</em>（Addison-Wesley：2002）。

<!-- English original
<a id="ref-idm45637753426536"></a>
-->

<a id="ref-idm45637753426536"></a>

<!-- English original
## Contributor Bio
-->

## 贡献者经历

<!-- English original
Gene Kim is a multiple award-winning CTO, researcher, and coauthor of <em>The Phoenix Project</em>, <em>The DevOps Handbook</em>, and <em>Accelerate</em> (IT Revolution). He is the organizer of the DevOps Enterprise Summit conferences.
-->

Gene Kim 是屡获殊荣的 CTO、研究员和合著者 <em>Phoenix Project</em>、<em>DevOps 手册</em> 和 <em>Accelerate</em> （它革命）。他是 DevOps 企业峰会会议的组织者。

<!-- English original
## Notes
-->

## 注释

<!-- English original
<a id="ref-ch12fn01"></a><sup>[1](#ref-ch12fn01-marker)</sup> Bland described that at Google, one of the consequences of having so many talented developers was that it created “imposter syndrome,” a term coined by psychologists to informally describe people who are unable to internalize their accomplishments. Wikipedia states that “despite external evidence of their competence, those exhibiting the syndrome remain convinced that they are frauds and do not deserve the success they have achieved. Proof of success is dismissed as luck, timing, or a result of deceiving others into thinking they are more intelligent and competent than they believe themselves to be.”
-->

<a id="ref-ch12fn01"></a><sup>[1](#ref-ch12fn01-marker)</sup> 布兰德描述，在 Google，拥有如此多才华横溢的开发人员的后果之一是它创造了“冒名顶替综合症”，这是心理学家创造的一个术语，用于非正式地描述无法将其成就内化的人。维基百科说：“尽管有其能力的外部证据，但那些表现出这种综合症的人仍然确信他们是欺诈，不应该取得成功。自己成为。”

<!-- English original
<a id="ref-ch12fn02"></a><sup>[2](#ref-ch12fn02-marker)</sup> They created training programs, pushed the famous Testing on the Toilet newsletter (which they posted in the bathrooms), developed the Test Certified roadmap and certification program, and led multiple “fix-it” days (i.e., improvement blitzes), which helped teams improve their automated testing processes so that they could replicate the amazing outcomes that the GWS team was able to achieve.
-->

<a id="ref-ch12fn02"></a><sup>[2](#ref-ch12fn02-marker)</sup> 他们制定了培训计划，推动了著名的厕所通讯测试（他们在浴室中发布），制定了测试认证的路线图和认证计划，并领导了多个“修复”天数（即改进闪电战），这帮助团队改进了他们的自动化测试流程，以便他们可以复制令人惊叹的 GWS 团队能够取得的成果。

<!-- English original
<a id="ref-ch12fn03"></a><sup>[3](#ref-ch12fn03-marker)</sup> The Chrome and Android projects reside in a separate source-code repository, and certain algorithms that are kept secret, such as PageRank, are available only to certain teams.
-->

<a id="ref-ch12fn03"></a><sup>[3](#ref-ch12fn03-marker)</sup> Chrome 和 Android 项目位于单独的源代码库中，某些保密的算法（例如 PageRank）仅对某些团队可用。
