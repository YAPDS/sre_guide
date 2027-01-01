{
  "title": "第 16 章　数据库可靠性工程",
  "heading": "第 16 章　数据库可靠性工程",
  "weight": 23,
  "translationKey": "seeking-sre/16-database-reliability-engineering",
  "source": "https://learning.oreilly.com/library/view/seeking-sre/9781491978856/ch16.html",
  "previous": "15-the-intersection-of-reliability-and-privacy",
  "following": "17-engineering-for-data-durability"
}

> **机器翻译**：本页为机器翻译初稿，部分内容已校订。

<!-- English original
# Chapter 16. Database Reliability Engineering
-->

<!-- English original
<a id="ref-database_reliability_engineering"></a>
-->

<a id="ref-database_reliability_engineering"></a>

<!-- English original
<em>Laine Campbell, Fastly</em>
-->

<em>Laine Campbell，Fastly</em>

<!-- English original
> This is an edited excerpt from [<em>Database Reliability Engineering</em>](http://shop.oreilly.com/product/0636920039761.do) by Laine Campbell and Charity Majors (O’Reilly, 2017).
-->

> 这是 Laine Campbell 和 Charity Majors (O'Reilly, 2017) 的 [<em>数据库可靠性工程</em>](http://shop.oreilly.com/product/0636920039761.do) 的编辑摘录。

<!-- English original
<a id="ref-ch16.html0"></a><a id="ref-ch16.html1"></a>In this chapter, I talk about the craft of database reliability engineering as a subset of SRE. The database tier is the tier with the least tolerance for risk and is thus one of the greatest opportunities for growth through a culture of reliability engineering. Traditionally, DBAs were in the business of crafting silos and snowflakes. Their tools were different, their hardware was different, their languages were different. DBAs were writing SQL, systems engineers were writing Perl, software engineers were writing C++, web developers were writing PHP, and network engineers were crafting their own perfect appliances. Only half of the teams were using version control in any kind of way, and they certainly didn’t talk or step on one another’s turf. How could they? It was like entering a foreign land.
-->

<a id="ref-ch16.html0"></a><a id="ref-ch16.html1"></a>在本章中，我将讨论数据库可靠性工程作为 SRE 的子集的技巧。数据库层是对风险容忍度最低的层级，因此是通过可靠性工程文化实现增长的最大机会之一。传统上，DBA 从事制作筒仓和雪花的业务。他们的工具不同，他们的硬件不同，他们的语言不同。DBA 正在编写 SQL，系统工程师正在编写 Perl，软件工程师正在编写 C++，Web 开发人员正在编写 PHP，网络工程师正在制作自己的完美设备。只有一半的团队以任何方式使用版本控制，他们当然没有说话或踩到对方的地盘。他们怎么可能？这就像进入异国他乡。

<!-- English original
The days for which this model can prove itself to be effective and sustainable are numbered. This chapter is a view of reliability engineering as seen through a pair of database engineering glasses. I do not plan on covering everything possible here. Instead, I am describing what I do see as important, through the lens of the SRE experience. You can then apply this framework to multiple datastores, architectures, and organizations.
-->

这种模式可以证明自己有效和可持续的日子已经屈指可数。本章是通过一副数据库工程眼镜对可靠性工程的看法。我不打算在这里涵盖所有可能的事情。相反，我通过 SRE 体验的镜头描述了我认为重要的事情。然后，您可以将此框架应用于多个数据存储、架构和组织。

<!-- English original
<a id="ref-guiding_principles_of_the_database_reliab"></a>
-->

<a id="ref-guiding_principles_of_the_database_reliab"></a>

<!-- English original
## Guiding Principles of the Database Reliability Engineer
-->

## 数据库可靠性工程师的指导原则

<!-- English original
<a id="ref-ch16.html2"></a>I have spent a considerable amount of time considering how the paradigm of reliability engineering fits in the world of database engineering. One of the first questions I asked myself was what were the principles underlying this new iteration of the database profession? If the way people approached datastore design and management was changing, a definition for the foundations of this new world was required. Thus, here are the guiding principles of the database reliability engineer (DBRE).
-->

<a id="ref-ch16.html2"></a>我花了大量时间考虑可靠性工程的范式如何适应数据库工程领域。我问自己的第一个问题是数据库行业的新迭代背后的原则是什么？如果人们处理数据存储设计和管理的方式正在发生变化，那么就需要对这个新世界的基础进行定义。因此，这里是数据库可靠性工程师 (DBRE) 的指导原则。

<!-- English original
<a id="ref-protect_the_data"></a>
-->

<a id="ref-protect_the_data"></a>

<!-- English original
### Protect the Data
-->

### 保护数据

<!-- English original
<a id="ref-idm45637752687896"></a>Traditionally, this always has been a foundational principle of the database professional, and still is. The generally accepted approach has been attempted via the following:
-->

<a id="ref-idm45637752687896"></a>传统上，这一直是数据库专业的基本原则，现在仍然是。已通过以下方式尝试了普遍接受的方法：

<!-- English original
- A strict separation of duties between the software and the database engineer
- Rigorous backup and recovery processes, regularly tested
- Well-regulated security procedures, regularly audited
- Expensive database software with strong durability guarantees
- Underlying expensive storage with redundancy of all components
- Extensive controls on changes and administrative tasks
-->

- 软件和数据库工程师之间的职责分工严格
- 严格的备份和恢复流程，定期测试
- 监管良好的安全程序，定期审核
- 具有强大持久性保证的昂贵数据库软件
- 基础昂贵的存储，所有组件的冗余
- 对更改和管理任务进行广泛的控制

<!-- English original
For teams with collaborative cultures, the strict separation of duties can become not only burdensome, but restrictive of innovation and velocity. There are ways to create safety nets and reduce the need for separation of duties without impacting reliability.
-->

对于具有协作文化的团队来说，严格的职责分离不仅会变得繁重，而且会限制创新和速度。有一些方法可以创建安全网并减少职责分离的需要，而不会影响可靠性。

<!-- English original
The new approach to data protection might look more like this:
-->

数据保护的新方法可能看起来更像这样：

<!-- English original
- Responsibility of the data shared by cross-functional teams
- Standardized and automated backup and recovery processes blessed by DBRE
- Standardized security policies and procedures blessed by DBRE and security teams
- All policies enforced via automated provisioning and deployment
- Data requirements dictate the datastore, with evaluation of durability needs becoming part of the decision-making process
- Reliance on automated processes, redundancy, and well-practiced procedures rather than expensive, complicated hardware
- Changes incorporated into deployment and infrastructure automation, with focus on testing, fallback, and impact mitigation
-->

- 跨职能团队共享数据的责任
- DBRE 的标准化和自动备份和恢复流程
- DBRE 和安全团队祝福的标准化安全策略和程序
- 通过自动配置和部署实施的所有策略
- 数据需求决定了数据存储，持久性的评估需要成为决策过程的一部分
- 依赖自动化流程、冗余和精心操作的程序，而不是昂贵、复杂的硬件
- 部署到部署和基础设施自动化的变化，重点是测试、回退和影响缓解

<!-- English original
<a id="ref-self-service_for_scale"></a>
-->

<a id="ref-self-service_for_scale"></a>

<!-- English original
### Self-Service for Scale
-->

### 通过自助服务支持规模扩张

<!-- English original
<a id="ref-idm45637752672872"></a><a id="ref-idm45637752669880"></a>A talented DBRE is a rare commodity. Most companies cannot justify or retain more than one or two of these specialists. So, we must create the most value possible, which comes from creating self-service platforms for teams to use. By setting standards and providing tools, teams are able to deploy new services and make appropriate changes at the required pace without serializing on an overworked database engineer.
-->

<a id="ref-idm45637752672872"></a><a id="ref-idm45637752669880"></a>才华横溢的 DBRE 是一种稀有商品。大多数公司不能证明或保留这些专家中的一两个以上。因此，我们必须创造出最大的价值，这来自为团队创建自助服务平台。通过制定标准和提供工具，团队能够部署新服务并以所需的速度进行适当的更改，而无需对过度劳累的数据库工程师进行序列化。

<!-- English original
Following are some examples of these kinds of self-service methods:
-->

以下是这类自助服务方法的一些示例：

<!-- English original
- Ensuring the appropriate metrics are being collected from data stores by providing the correct plug-ins
- Building backup and recovery utilities that can be deployed for new data stores
- Defining reference architectures and configurations for data stores that are approved for operations and can be deployed by teams
- Working with Security to define standards for data store deployments
- Building safe deployment methods and test scripts for database migrations to be applied
-->

- 通过提供正确的插件来确保从数据存储中收集适当的指标
- 构建可用于新数据存储的备份和恢复实用程序
- 定义经批准用于运营且可由团队部署的数据存储的参考架构和配置
- 使用安全性定义数据存储部署标准
- 为要应用的数据库迁移构建安全部署方法和测试脚本

<!-- English original
In other words, the effective DBRE functions by empowering others and guiding them, not functioning as a gatekeeper.
-->

换句话说，有效的 DBRE 通过赋予他人权力并引导他们而发挥作用，而不是作为看门人。

<!-- English original
<a id="ref-databases_are_not_special"></a>
-->

<a id="ref-databases_are_not_special"></a>

<!-- English original
### Databases Are Not Special
-->

### 数据库不是特别的

<!-- English original
<a id="ref-idm45637752662760"></a><a id="ref-idm45637752660408"></a>Databases are often critical components of an organization’s infrastructure. They tend to generate the most risk in terms of needs for them to be available and complexity of recovering from failure and corruption. We must strive for standardization, automation, and resilience. Critical to this is the idea that the components of database clusters are not sacred. We should be able to lose any component, and efficiently replace it without worry. Fragile data stores in glass rooms should, and can, be a thing of the past.
-->

<a id="ref-idm45637752662760"></a><a id="ref-idm45637752660408"></a>数据库通常是组织基础设施的关键组成部分。他们倾向于在他们可用的需求以及从失败和腐败中恢复的复杂性方面产生最大的风险。我们必须努力实现标准化、自动化和弹性。对此至关重要的是数据库集群的组件不是神圣的。我们应该能够丢失任何组件，并无忧无虑地有效地更换它。玻璃房间里的脆弱数据存储应该也可以成为过去。

<!-- English original
The metaphor of pets versus cattle is often used to show the difference between a special snowflake and a commodity service component.<sup><a id="ref-ch17fn01-marker"></a>[1](#ref-ch17fn01)</sup> A pet server is one that you feed, care for, and nurture back to health when it is sick. It has a name—at Travelocity in 2000, our servers were Simpsons characters. Our two SGI servers running Oracle were named Patty and Selma. I spent so many hours with those gals on late nights. They were high maintenance!
-->

宠物与牛的比喻通常用于显示特殊雪花和商品服务成分之间的区别。<sup><a id="ref-ch17fn01-marker"></a>[1](#ref-ch17fn01)</sup> 宠物服务器是您在生病时喂养、照顾和养育健康的服务器。它有一个名字——在 2000 年的 Travelocity，我们的服务器是辛普森的角色。我们运行 Oracle 的两台 SGI 服务器被命名为 Patty 和 Selma。在深夜，我和那些女孩一起度过了很多小时。他们是高维护！

<!-- English original
Cattle servers have numbers, not names. You don’t spend time customizing servers, much less logging on to individual hosts. When they show signs of sickness, you cull them from the herd. You should, of course, keep those culled cattle around for forensics if you are seeing unusual amounts of sickness. But I’ll refrain from mangling this metaphor any further.
-->

牛服务器有数字，而不是名称。您不会花时间定制服务器，更不用说登录到单个主机了。当他们出现疾病迹象时，你会从牛群中剔除它们。当然，如果您看到不寻常的疾病数量，您应该将那些被淘汰的牛留在身边进行取证。但我不会再进一步修改这个比喻。

<!-- English original
Data stores are some of the last holdouts of “pethood.” After all, they hold “The Data” and simply cannot be treated as replaceable cattle with short lifespans and complete standardizations. What about the special replication rules for our reporting replica? What about the different configuration for the primary’s redundant standby?
-->

数据存储是“Pethood”的最后一个坚持。毕竟，它们持有“数据”，根本不能被视为寿命短且标准化的可替代牛。我们的报告副本的特殊复制规则呢？主冗余备用的不同配置怎么样？

<!-- English original
<a id="ref-why_guiding_principlesquestion_mark"></a>
-->

<a id="ref-why_guiding_principlesquestion_mark"></a>

<!-- English original
> ### Why Guiding Principles?
>
> Every day in our jobs, we find ourselves faced with an incredible number of decisions. Guiding principles reduce the cognitive overhead of these decisions, helping us to be consistent in our choices. Over time, each of these incremental decisions adds up to hopefully contribute to a coherent culture.<a id="ref-idm45637752651976"></a>
-->

> ### 为什么要指导原则？
>
> 在我们的工作中，我们发现自己面临着令人难以置信的决定。指导原则减少了这些决策的认知开销，帮助我们在选择上保持一致。随着时间的推移，这些渐进式决策中的每一个都加起来有望为连贯的文化做出贡献。<a id="ref-idm45637752651976"></a>

<!-- English original
<a id="ref-culture_of_database_reliability_engineeri"></a>
-->

<a id="ref-culture_of_database_reliability_engineeri"></a>

<!-- English original
## A Culture of Database Reliability Engineering
-->

## 数据库可靠性工程的文化

<!-- English original
<a id="ref-idm45637752655400"></a>The reason I feel there a real need for an emphasis on reliability in not just the job title of the DBRE, but in everything they do, is because the database is one of those places where risk and chaos simply has no place. A lot of what is now commonplace in our day-to-day work came about from innovation in areas of computing where risk could be tolerated. Now that these paradigms are ubiquitous, it is up to the stewards of one of the organization’s most precious resources, the data, to find paths to bring databases into the fold.
-->

<a id="ref-idm45637752655400"></a>我觉得真正需要在 DBRE 的职位上强调可靠性的原因，而且在他们所做的一切中，都是因为数据库是风险和混乱根本没有位置的地方之一。现在，我们日常工作中的许多司空见惯的事情来自于可以容忍风险的计算领域的创新。既然这些范式无处不在，那么该组织最宝贵的资源之一的数据就是寻找将数据库纳入其中的途径。

<!-- English original
Much of the work to make persistent data stores a first-class citizen of the world of reliability engineering is still in its early phases. There is only so much risk that an organization can tolerate when data comes into play. Thus, how we introduce these concepts to the rest of the organization or how we respond to others doing so becomes an actual discipline and job function for us. It is not enough to have the vision and the intent; we must simultaneously find ways to introduce this vision in such a way as to be successful.
-->

使持久数据存储成为可靠性工程领域的一流公民的大部分工作仍处于早期阶段。当数据发挥作用时，组织可以承受的风险只有这么多。因此，我们如何将这些概念引入组织的其他人或我们如何回应其他人这样做成为我们的实际学科和工作职能。仅仅有远见和意图是不够的；我们必须同时找到以成功的方式引入这一愿景的方法。

<!-- English original
What does a culture of database reliability look like and how can you promote it? There are many items that people think of when they think of reliability culture that are not specific to the database world, including the following:
-->

数据库可靠性文化是什么样的，您如何推广它？人们在想到数据库世界中的可靠性文化时会想到许多项目，包括以下内容：

<!-- English original
- Blameless postmortems
- Automating away repetitive work
- Structured and rational decision making
-->

- 布尔普雷夫
- 自动化重复工作
- 结构化和理性的决策

<!-- English original
This all makes sense, and everyone within an operations or SRE organization should constantly be working toward this. In this chapter, I look at two specific database engineering functions that an SRE can focus on to ensure that their database infrastructure and the supporting organization gains the benefits of reliability culture. These functions are data integrity and durability, and Continuous Delivery (CD).
-->

这一切都是有道理的，运营或 SRE 组织中的每个人都应该不断朝着这个方向努力。在本章中，我将介绍 SRE 可以关注的两个特定数据库工程功能，以确保其数据库基础架构和支持组织获得可靠性文化的好处。这些功能是数据完整性和持久性，以及持续交付 (CD)。

<!-- English original
While these functions are only part of the work that must be accomplished by the DBRE in the world of SRE, they encompass an excellent cross-section of the approach to operations and engineering expected.
-->

虽然这些功能只是 SRE 世界中 DBRE 必须完成的工作的一部分，但它们包含了预期的运营和工程方法的出色横截面。

<!-- English original
<a id="ref-recoverability"></a>
-->

<a id="ref-recoverability"></a>

<!-- English original
## Recoverability
-->

## 可恢复性

<!-- English original
<a id="ref-ch16.html3"></a><a id="ref-ch16.html4"></a>Let’s face it. Everyone considers backup and recovery to be dull and tedious. They think of it as the epitome of toil. It is often relegated to junior engineers, outside contractors, and third-party tooling with which the team is loath to interact. I’ve worked with some pretty horrible backup software before. Trust me, I empathize.
-->

<a id="ref-ch16.html3"></a><a id="ref-ch16.html4"></a>让我们面对它。每个人都认为备份和恢复是乏味和乏味的。他们认为它是琐碎事务的缩影。它通常被归入团队不愿意与之互动的初级工程师、外部承包商和第三方工具。我以前使用过一些非常可怕的备份软件。相信我，我很同情。

<!-- English original
Still, this is one of the most crucial processes in your operations toolkit. Moving your precious data between nodes, across data centers, and into long-term archives is the constant movement of your business’s most precious commodity: its data. Rather than relegating this to a second-class citizen of ops, we strongly suggest you treat it as a VIP. Everyone should not only understand the recovery targets, but be intimately familiar with operating and monitoring the processes. Many DevOps philosophies propose that everyone should have an opportunity to write and push code to production. We propose that every engineer should participate at least once in the recovery processes of critical data.
-->

尽管如此，这是您的运营工具包中最重要的流程之一。跨数据中心、跨数据中心和长期归档之间的宝贵数据是您的企业最宝贵的商品的持续流动：其数据。我们强烈建议您将其视为 VIP，而不是将其归咎于 OPS 的二等公民。每个人都应该了解恢复目标，还应该非常熟悉操作和监控流程。许多 DevOps 哲学建议每个人都应该有机会编写代码并将代码推向生产。我们建议每个工程师至少应参与关键数据的恢复过程一次。

<!-- English original
We create and store copies of data, otherwise known as backups and archives, as a means to accomplish the real need: recovery. Sometimes, this recovery is something nice and leisurely, such as building an environment for auditors or building an alternate environment. More often, though, the recovery is the need to rapidly replace failed nodes or to add capacity to existing clusters.
-->

我们创建和存储数据副本，也称为备份和归档，作为实现真正需求的一种手段：恢复。有时，这种恢复是美好而悠闲的事情，例如为审计员建立环境或建立替代环境。但是，通常需要快速替换故障节点或为现有集群增加容量。

<!-- English original
Today, in distributed environments, we face new challenges in the backup and recovery realm. Now, as before, most local datasets are distributed to reasonable sizes, of up to a few terabytes at most. The difference is that those local datasets are only one fraction of a larger distributed dataset. Recovering a node is a relatively manageable task, but keeping state across the cluster becomes more challenging.
-->

今天，在分布式环境中，我们在备份和恢复领域面临着新的挑战。现在，和以前一样，大多数本地数据集的分布都是合理的，最多可达几兆字节。不同之处在于，这些本地数据集只是较大分布式数据集的一小部分。恢复节点是一项相对可管理的任务，但在整个集群中保持状态变得更具挑战性。

<!-- English original
<a id="ref-considerations_for_recovery"></a>
-->

<a id="ref-considerations_for_recovery"></a>

<!-- English original
### Considerations for Recovery
-->

### 恢复的考虑因素

<!-- English original
<a id="ref-idm45637752639208"></a><a id="ref-idm45637752624184"></a><a id="ref-idm45637752635560"></a>When first evaluating an effective strategy, you should look back to your Service-Level Objectives (SLOs). Specifically, you need to consider availability and durability indicators. Any strategy that you choose will require you to be able to recover data within the uptime constraints you have set. And you need to get data backed up fast enough to ensure that you meet the necessary parameters for durability. If you back up every day, and your transaction logs between backups remain on node-level storage, you might very well lose those transactions before the next backup.
-->

<a id="ref-idm45637752639208"></a><a id="ref-idm45637752624184"></a><a id="ref-idm45637752635560"></a>在首次评估有效策略时，您应该回顾您的服务等级目标 (SLO)。具体来说，您需要考虑可用性和持久性指标。您选择的任何策略都需要您能够在您设置的正常运行时间限制内恢复数据。您需要足够快地备份数据，以确保满足持久性的必要参数。如果您每天备份，并且备份之间的事务日志仍保留在节点级存储上，那么您很可能会在下次备份之前丢失这些事务。

<!-- English original
Additionally, you need to consider how the dataset functions within the holistic ecosystem. For instance, your orders might be stored in a relational system where everything is committed in transactions and is thus easily recovered in relation to the rest of the data within that database. However, after an order is set, a workflow might be triggered via an event stored in a queuing system or a key-value store. Those systems might be eventually consistent, or even ephemeral, relying on the relational system for reference or recoverability. How do you account for those workflows when recovering?
-->

此外，您需要考虑数据集在整体生态系统中的功能。例如，您的订单可能存储在关系系统中，其中所有内容都提交到事务中，因此可以轻松恢复与该数据库中的其余数据相关。但是，在设置了订单后，可能会通过存储在队列系统或键值存储中的事件触发工作流。这些系统最终可能是一致的，甚至是短暂的，依赖于关系系统作为参考或可恢复性。恢复时如何考虑这些工作流程？

<!-- English original
If you are in an environment with rapid development, you might also find that data stored in a backup was written and utilized by a different version of the application than the one running after the restore is done. How will the application interact with that older data? Hopefully the data is versioned to allow for that, but you must be aware of this and prepared for such eventualities. Otherwise, the application could logically corrupt that data and create even larger issues down the road.
-->

如果您处于快速开发的环境中，您可能还会发现存储在备份中的数据是由不同版本的应用程序编写和使用的，而不是在恢复完成后运行的应用程序版本。应用程序将如何与旧数据交互？希望数据被版本化以允许这样做，但您必须意识到这一点并为此类可能发生的情况做好准备。否则，应用程序可能会在逻辑上破坏这些数据并在未来产生更大的问题。

<!-- English original
You must take into account each of these, and many other variables that you cannot plan for, when planning for data recovery. You simply can’t prepare for every eventuality. But this is a critical service. Data recoverability is one of the most significant responsibilities of the DBRE. So, your plan for data recoverability must be able to be as broad as possible, taking into account as many potential issues as possible.
-->

在规划数据恢复时，您必须考虑到这些以及您无法计划的许多其他变量。你根本无法为每一次可能发生的事情做好准备。但这是一项重要的服务。数据可恢复性是 DBRE 最重要的职责之一。因此，您的数据可恢复性计划必须能够尽可能广泛地考虑到尽可能多的潜在问题。

<!-- English original
<a id="ref-anatomy_of_a_recovery_strategy"></a>
-->

<a id="ref-anatomy_of_a_recovery_strategy"></a>

<!-- English original
### Anatomy of a Recovery Strategy
-->

### 恢复策略的组成

<!-- English original
<a id="ref-ch16.html5"></a>There is a reason why I say recovery strategy, rather than a backup strategy. Data recovery is the entire reason we do backups. Backups are simply a means to the end and thus are dependent on the true requirement: recovery within parameters. The simple question “Is your database backed up?” is a question that should be followed with the response “Yes, in multiple ways, depending on the recovery scenario.” A simple yes is naive and promotes a false sense of security that is irresponsible and dangerous.
-->

<a id="ref-ch16.html5"></a>我说恢复策略而不是备份策略是有原因的。数据恢复是我们进行备份的全部原因。备份只是达到目的的一种手段，因此取决于真正的要求：参数内的恢复。简单的问题“您的数据库是否已备份？” 是一个问题，应该“是的，以多种方式，取决于恢复情况”。一个简单的是是天真的，并促进了一种不负责任和危险的虚假安全感。

<!-- English original
An effective database recovery strategy not only approaches multiple scenarios with the most effective strategies, but also includes the detection of data loss/corruption, recovery testing, and recovery validation.
-->

有效的数据库恢复策略不仅可以处理具有最有效策略的多个场景，还包括检测数据丢失/腐败、恢复测试和恢复验证。

<!-- English original
<a id="ref-building_block_1_detection"></a>
-->

<a id="ref-building_block_1_detection"></a>

<!-- English original
### Building Block 1: Detection
-->

### 构建模块 1：检测

<!-- English original
<a id="ref-ch16.html6"></a><a id="ref-ch16.html7"></a>Early detection of potential data loss or corruption is crucial. This means that backups might even be aged out by the time the need for them is noticed. Thus, detection must be a high priority for all of engineering. In addition to building early detection around data loss or corruption, ensuring that there is as long of a window as possible in place to recover in case early detection fails is also critical. Let’s look at the different failure scenarios discussed and identify some real-world approaches to detection and lengthened recovery windows.
-->

<a id="ref-ch16.html6"></a><a id="ref-ch16.html7"></a>早期发现潜在的数据丢失或损坏至关重要。这意味着，当人们注意到对它们的需求时，备份甚至可能已经过时。因此，检测必须是所有工程的重中之重。除了围绕数据丢失或损坏构建早期检测之外，确保在早期检测失败时尽可能长的窗口恢复也很重要。让我们看看讨论的不同故障场景，并确定一些现实世界的检测方法和延长恢复窗口。

<!-- English original
<a id="ref-user_error"></a>
-->

<a id="ref-user_error"></a>

<!-- English original
#### User error
-->

#### 用户错误

<!-- English original
<a id="ref-idm45637752613032"></a><a id="ref-idm45637752610792"></a>One of the biggest impacts in reducing time to identifying data loss is through not allowing manual or ad hoc changes to be executed in production creating wrappers for scripts, or even API-level abstractions; engineers can be guided through effective steps for ensuring all changes are as safe as possible, tested, logged, and pushed up to the appropriate teams.
-->

<a id="ref-idm45637752613032"></a><a id="ref-idm45637752610792"></a>减少识别数据丢失时间的最大影响之一是不允许在生产中执行手动或临时更改，为脚本甚至 API 级抽象创建包装器；可以引导工程师通过有效的步骤来确保所有更改尽可能安全、经过测试、记录并推送到适当的团队中。

<!-- English original
An effective wrapper or API will be able to do the following:
-->

有效的包装器或 API 将能够执行以下操作：

<!-- English original
- Execute in multiple environments via parameterization
- A dry-run stage, where execution results can be estimated and validated
- A test suite for the code execution
- Validation post-execution to verify changes met expectations
- Soft-deletion or easy rollback via the same API
- Logging by ID of all data modified, for identification and recovery
-->

- 通过参数化在多个环境中执行
- 一个干运行阶段，可以在其中估计和验证执行结果
- 用于执行代码的测试套件
- 验证后的验证以验证更改是否符合预期
- 通过相同的 API 进行软删除或轻松回滚
- 按所有修改数据的 ID 记录，用于识别和恢复

<!-- English original
By removing the ad hoc and manual components of these processes, you can increase the likelihood that all changes will be trackable by troubleshooting engineers. All changes will be logged so that there is traceability and the change cannot simply disappear into the day-to-day noise.
-->

通过删除这些流程的临时和手动组件，您可以增加对工程师进行故障排查的所有更改的可能性。所有更改都将被记录，以便有可追溯性，并且更改不会简单地消失在日常噪音中。

<!-- English original
Similarly, you can coach software developers to change how they think about the removal, or deletion, of data from their environments. Instead of deleting data, or irrevocably changing data (also known as DELETE or UPDATE operations), developers can record a continuous timeline of actions (INSERT, NEW VERSION, DELETE). This allows an application to have a full history of an object, which allows for software-level recovery and auditing, as opposed to expensive and error-prone human recoveries. This is not a guarantee; after all, manual processes can be extremely well logged, and people can forget to set up logging in automated processes, or they can bypass them.
-->

同样，您可以指导软件开发人员更改他们对环境中数据删除或删除的看法。与删除数据或不可撤销地更改数据（也称为删除或更新操作），开发人员可以记录连续的操作时间线（插入、新版本、删除）。这允许应用程序具有对象的完整历史记录，这允许软件级恢复和审计，而不是昂贵且容易出错的人工恢复。这不是保证；毕竟，手动流程可以记录得非常好，人们可能会忘记在自动化流程中设置日志记录，或者他们可以绕过它们。

<!-- English original
<a id="ref-application_errors"></a>
-->

<a id="ref-application_errors"></a>

<!-- English original
#### Application errors
-->

#### 应用程序错误

<!-- English original
<a id="ref-idm45637752601464"></a><a id="ref-idm45637752600296"></a>When engineers introduce new objects and attributes, DBREs should work with them to identify data validation that can be done downstream, outside of the application itself. Initial work should focus on quick tests that provide fast feedback loops on critical data components, such as external pointers to files, relationship mapping to enforce referential integrity, and personal identification information (PII). As data and applications grow, this validation becomes more expensive and more valuable. Building a culture that holds engineers accountable for data quality and integrity rather than the storage engines pays dividends in terms not only of flexibility to use different databases, but also of helping people feel more confident about experimenting and moving fast on application features. Validation functions as a guardrail, helping everyone feel braver and more confident.
-->

<a id="ref-idm45637752601464"></a><a id="ref-idm45637752600296"></a>当工程师引入新的对象和属性时，DBRE 应该与它们一起识别可以在应用程序本身之外进行的下游进行的数据验证。最初的工作应侧重于快速测试，这些测试提供有关关键数据组件的快速反馈循环，例如指向文件的外部指针、强制参照完整性的关系映射和个人识别信息 (PII)。随着数据和应用程序的增长，这种验证变得更加昂贵和更有价值。建立一种让工程师对数据质量和完整性负责的文化，而不是存储引擎，不仅可以灵活地使用不同的数据库，还可以帮助人们对实验和快速应用功能更有信心。验证作为护栏，帮助每个人感到更勇敢和更自信。

<!-- English original
<a id="ref-infrastructure_services"></a>
-->

<a id="ref-infrastructure_services"></a>

<!-- English original
#### Infrastructure services
-->

#### 基础设施服务

<!-- English original
<a id="ref-idm45637752597064"></a><a id="ref-idm45637752595240"></a>Any catastrophic infrastructure impacts that require recovery should be caught rapidly by monitoring in the operational visibility stack. But there are changes that can cause silent data loss, data corruption, or availability. Using golden images and comparing them regularly to your infrastructure components can help identify straying from the test images quickly. Similarly, versioned infrastructure can help identify straying infrastructure and alert the appropriate engineers or automation.
-->

<a id="ref-idm45637752597064"></a><a id="ref-idm45637752595240"></a>任何需要恢复的灾难性基础设施影响都应通过在运营可见性堆栈中进行监控来迅速捕获。但有一些变化会导致无提示数据丢失、数据损坏或可用性。使用金色图像并定期将它们与基础设施组件进行比较有助于快速识别偏离测试图像的位置。同样，版本化的基础设施可以帮助识别偏离的基础设施并提醒适当的工程师或自动化。

<!-- English original
<a id="ref-operating_system_and_hardware_errors"></a>
-->

<a id="ref-operating_system_and_hardware_errors"></a>

<!-- English original
#### Operating system and hardware errors
-->

#### 操作系统和硬件错误

<!-- English original
<a id="ref-idm45637752582712"></a><a id="ref-idm45637752593176"></a><a id="ref-idm45637752592056"></a>As with infrastructure services, the majority of these problems should be rapidly caught by monitoring of logs and metrics. Edge cases that are not standard will require some thought and experience to identify and add to monitoring for early detection. Checksums on disk blocks is an example of this. Not all filesystems will do this, and teams working with critical data need to take the time to consider the appropriate filesystems that can identify silent corruption via checksumming.<a id="ref-idm45637752591048"></a><a id="ref-idm45637752581112"></a>
-->

<a id="ref-idm45637752582712"></a><a id="ref-idm45637752593176"></a><a id="ref-idm45637752592056"></a>与基础设施服务一样，这些问题中的大多数应该通过监控日志和指标来迅速发现。不标准的边缘情况需要一些思考和经验来识别和添加到监控中以进行早期检测。磁盘块上的校验和就是一个例子。并非所有文件系统都可以执行此操作，处理关键数据的团队需要花时间考虑可以通过 checksumming 识别静默损坏的适当文件系统。<a id="ref-idm45637752591048"></a><a id="ref-idm45637752581112"></a>

<!-- English original
<a id="ref-building_block_2_diverse_storage"></a>
-->

<a id="ref-building_block_2_diverse_storage"></a>

<!-- English original
### Building Block 2: Diverse Storage
-->

### 构建模块 2：多样化的存储

<!-- English original
<a id="ref-idm45637752588920"></a><a id="ref-idm45637752587384"></a>An effective recovery strategy relies on data being placed on diverse areas of storage with different operating characteristics. Different recovery needs can be served by different storage areas, which not only ensures the right performance, but also the right cost and the right durability for any number of scenarios.
-->

<a id="ref-idm45637752588920"></a><a id="ref-idm45637752587384"></a>有效的恢复策略依赖于将数据放置在具有不同操作特征的不同存储区域。不同的存储区域可以满足不同的恢复需求，这不仅确保了正确的性能，还可以确保适用于任意数量的场景的正确成本和正确的持久性。

<!-- English original
<a id="ref-onlinecomma_high-performance_storage"></a>
-->

<a id="ref-onlinecomma_high-performance_storage"></a>

<!-- English original
#### Online, high-performance storage
-->

#### 在线，高性能存储

<!-- English original
<a id="ref-idm45637752577208"></a>This is the storage pool most of your production data stores will run on. It is characterized by a high amount of throughput, low latency, and, thus, a high price point. When recovery time is of the utmost importance, putting recent copies of the datastore and associated incremental backups on this tier is paramount. This allows for rapid recovery for common and critical recovery scenarios, including full dataset copies after host failures or adding nodes rapidly for additional capacity. These pools often also have snapshots available.
-->

<a id="ref-idm45637752577208"></a>这是您的大部分生产数据存储将运行的存储池。它的特点是吞吐量高，延迟低，因此价格高。当恢复时间最重要时，将最近的数据存储和相关增量备份副本放在该层上是最重要的。这允许对常见和关键恢复方案进行快速恢复，包括主机故障后的完整数据集副本或快速添加节点以增加容量。这些池通常也有可用的快照。

<!-- English original
<a id="ref-onlinecomma_low-performance_storage"></a>
-->

<a id="ref-onlinecomma_low-performance_storage"></a>

<!-- English original
#### Online, low-performance storage
-->

#### 在线，低性能存储

<!-- English original
<a id="ref-idm45637752574056"></a>This storage pool is often utilized for data that is not sensitive to latency. Larger disks have low throughput and latency profiles, and a lower price point. These storage pools are often much larger, holding more copies of data from further back in time. Relatively infrequent, low-impact, or long-running recovery scenarios utilize these older backups. Typical use cases include finding and repairing application or user errors that slipped by early detection.
-->

<a id="ref-idm45637752574056"></a>此存储池通常用于对延迟不敏感的数据。较大的磁盘具有较低的吞吐量和延迟曲线，以及更低的价格点。这些存储池通常要大得多，可以保存更多数据副本。相对不频繁、低影响或长期运行的恢复方案使用这些较旧的备份。典型的用例包括查找和修复因早期检测而滑落的应用程序或用户错误。

<!-- English original
<a id="ref-offline_storage"></a>
-->

<a id="ref-offline_storage"></a>

<!-- English original
#### Offline storage
-->

#### 离线存储

<!-- English original
<a id="ref-idm45637752564216"></a><a id="ref-idm45637752571400"></a>Snapshots, <a id="ref-idm45637752570312"></a><a id="ref-idm45637752568984"></a>tape storage, or even something like Amazon Glacier are examples of this kind of storage. Snapshots store only Input/Output (I/O) blocks that have changed, allowing for even more copies to be retained at some level of resource overhead. Snapshots, if available via your volume manager or filesystem, can allow for rapid point-in-time recovery.
-->

<a id="ref-idm45637752564216"></a><a id="ref-idm45637752571400"></a>快照、<a id="ref-idm45637752570312"></a><a id="ref-idm45637752568984"></a>磁带存储，甚至是类似 Amazon Glacier 的东西就是此类存储的示例。快照仅存储已更改的输入/输出 (I/O) 块，允许在某种级别的资源开销中保留更多副本。如果通过卷管理器或文件系统提供快照，则可以快速恢复。

<!-- English original
Tape or Glacier is typically off-site, requiring movement via vehicle or slow pipelines to bring it to an area where it can be made available for recovery. This type of storage can support business continuity and audit requirements but does not have a place in day-to-day recovery scenarios. Still, due to the size and cost, vast amounts of storage are available here, allowing for the potential of storing all data for the life of the business, or at least for a full legal compliance term.
-->

胶带或冰川通常位于场外，需要通过车辆或缓慢的管道移动才能将其带到可以恢复的区域。这种类型的存储可以支持业务连续性和审计要求，但在日常恢复场景中没有一席之地。尽管如此，由于规模和成本，这里有大量的存储空间，允许存储企业生命周期中的所有数据，或者至少在完整的法律合规期限内存储所有数据。

<!-- English original
<a id="ref-object_storage"></a>
-->

<a id="ref-object_storage"></a>

<!-- English original
#### Object storage
-->

#### 对象存储

<!-- English original
<a id="ref-idm45637752557560"></a>Object storage is a storage architecture that manages data as objects rather than files or blocks. Object storage gives features not available through traditional storage architectures, such as APIs, object versioning, and high degrees of availability via replication and distribution. This enables easy recovery of specific objects. Amazon Simple Storage Service (Amazon S3) is a classic example of an inexpensive, scalable, and reliable object-level storage tier.
-->

<a id="ref-idm45637752557560"></a>对象存储是将数据作为对象而不是文件或块来管理的存储架构。对象存储通过传统的存储体系结构（如 API、对象版本控制和通过复制和分发的高可用性）提供了无法提供的功能。这使特定对象的恢复变得容易。Amazon Simple Storage Service (Amazon S3) 是廉价、可扩展和可靠的对象级存储层的经典示例。

<!-- English original
Each of these tiers plays a part in a comprehensive strategy for recoverability across multiple potential scenarios. Without being able to predict every possible scenario, it is this level of breadth that is required. Next, we discuss the tools that utilize these storage tiers to provide recoverability.
-->

这些层中的每一个都在跨多种潜在场景的可恢复性综合战略中发挥作用。无法预测每一个可能的场景，正是这种广度需要的。接下来，我们讨论利用这些存储层来提供可恢复性的工具。

<!-- English original
<a id="ref-building_block_3_a_varied_toolbox"></a>
-->

<a id="ref-building_block_3_a_varied_toolbox"></a>

<!-- English original
### Building Block 3: A Varied Toolbox
-->

### 构建模块 3：多样化的工具箱

<!-- English original
<a id="ref-idm45637752562328"></a>You will note that nowhere do I discuss replication as a way to effectively back up data for recovery. Replication is blind, and can cascade user errors, application errors, and corruption. You must look at replication as a necessary tool for data movement and synchronization, but not for creating useful recovery artifacts. Similarly, Redundant Array of Independent Disks (RAID) is not a backup; rather, it is a redundancy.
-->

<a id="ref-idm45637752562328"></a>你会注意到，我没有任何地方讨论复制作为有效备份数据以进行恢复的一种方式。复制是盲目的，可以级联用户错误、应用程序错误和损坏。您必须将复制视为数据移动和同步的必要工具，而不是创建有用的恢复工件。同样，独立磁盘的冗余阵列 (RAID) 不是备份；相反，它是一个冗余。

<!-- English original
<a id="ref-full_physical_backups"></a>
-->

<a id="ref-full_physical_backups"></a>

<!-- English original
#### Full physical backups
-->

#### 完整的物理备份

<!-- English original
<a id="ref-idm45637752558920"></a><a id="ref-idm45637752552328"></a><a id="ref-idm45637752550456"></a>We know that we will need to do full restores at each level of scope: node level, cluster level and data center level. Rapid, portable full restores are incredibly powerful and mandatory in dynamic environments. A full backup can be done via full data copies over the network or via volumes that you can easily attach and detach from specific hosts or instances. To do this, you need full backups.
-->

<a id="ref-idm45637752558920"></a><a id="ref-idm45637752552328"></a><a id="ref-idm45637752550456"></a>我们知道，我们需要在每个级别的范围内进行全面恢复：节点级别、集群级别和数据中心级别。在动态环境中，快速、便携式的全恢复功能非常强大且强制性。完整的备份可以通过网络上的完整数据副本或通过您可以轻松连接和从特定主机或实例中分离的卷来完成。为此，您需要完整的备份。

<!-- English original
A full backup using online, high-performance storage is for immediate replacement into an online cluster. These backups are typically uncompressed because decompressing them takes a lot of time. Full backups using online, low-performance storage are utilized for building different environments, such as test, or for analytics and data forensics. Compression is an effective tool to allow for longer timelines of full backups on limited storage pools.
-->

使用在线、高性能存储的完整备份可立即更换到在线集群中。这些备份通常是未压缩的，因为解压缩它们需要大量时间。使用在线、低性能存储的完整备份用于构建不同的环境，例如测试，或用于分析和数据取证。压缩是一种有效的工具，可以在有限的存储池上延长完整备份的时间表。

<!-- English original
<a id="ref-incremental_physical_backups"></a>
-->

<a id="ref-incremental_physical_backups"></a>

<!-- English original
#### Incremental physical backups
-->

#### 增量物理备份

<!-- English original
<a id="ref-idm45637752548632"></a>Incremental backups bridge the gap between the last full backup and a place in time after it. Physical incremental backups are generally done via data blocks that have a changed piece of data within it. Because full backups can be expensive, both in terms of performance impact during the backup as well as storage, incremental backups allow you to quickly bring up to date a full backup that might be older, for use in the cluster.
-->

<a id="ref-idm45637752548632"></a>增量备份弥合了上次完整备份与之后的时间之间的差距。物理增量备份通常通过数据块中有更改的数据块完成。由于完全备份可能会在备份和存储期间的性能影响方面很昂贵，因此增量备份允许您快速更新可能较旧的完整备份，以便在集群中使用。

<!-- English original
<a id="ref-full_and_incremental_logical_backups"></a>
-->

<a id="ref-full_and_incremental_logical_backups"></a>

<!-- English original
#### Full and incremental logical backups
-->

#### 完整和增量逻辑备份

<!-- English original
<a id="ref-idm45637752537976"></a><a id="ref-idm45637752546248"></a><a id="ref-idm45637752545064"></a>A full logical backup provides for portability and simpler extraction of subsets of data. They will not be used for rapid recovery of nodes, but instead are perfect tools for use in forensics, moving data between data stores and recovering specific subsets of data from large datasets.
-->

<a id="ref-idm45637752537976"></a><a id="ref-idm45637752546248"></a><a id="ref-idm45637752545064"></a>完整的逻辑备份提供了数据子集的便携性和更简单的提取。它们不会用于节点的快速恢复，而是用于取证、数据存储之间移动数据和从大型数据集恢复特定子集的完美工具。

<!-- English original
<a id="ref-object_stores"></a>
-->

<a id="ref-object_stores"></a>

<!-- English original
#### Object stores
-->

#### 对象存储

<!-- English original
<a id="ref-idm45637752542488"></a><a id="ref-idm45637752534760"></a>Object stores, like logical backups, can provide for easy recovery of specific objects. In fact, object storage is optimized for this specific use case, and APIs can easily use it to programmatically recover objects as needed.
-->

<a id="ref-idm45637752542488"></a><a id="ref-idm45637752534760"></a>对象存储，如逻辑备份，可以轻松恢复特定对象。事实上，对象存储针对这个特定的用例进行了优化，API 可以轻松地根据需要以编程方式恢复对象。

<!-- English original
<a id="ref-building_block_4_testing"></a>
-->

<a id="ref-building_block_4_testing"></a>

<!-- English original
### Building Block 4: Testing
-->

### 模块 4：测试

<!-- English original
<a id="ref-idm45637752531416"></a>For such an essential infrastructure process as recovery, it is astonishing how often testing tends to fall by the wayside. Testing is an essential process to ensure that your backups are usable for recovery. Testing is often set up as an occasional process, to be run on an intermittent basis such as monthly or quarterly. Although this is better than nothing, it allows for large periods of time between tests during which backups can stop working.
-->

<a id="ref-idm45637752531416"></a>对于像复苏这样的基本基础设施流程，令人惊讶的是，测试往往会被抛在一边。测试是确保您的备份可用于恢复的重要过程。测试通常被设置为一个偶尔的过程，以间歇性的方式进行，例如每月或每季度。尽管这总比没有好，但它允许在测试之间进行大量时间，在此期间备份可以停止工作。

<!-- English original
There are two effective approaches to adding testing into ongoing processes. The first one is incorporating recovery into everyday processes. This way, recovery is constantly tested, allowing for rapid identification of bugs and failures. Additionally, constant recovery creates data about how long your recovery takes, which is essential in calibrating your recovery processes to meet Service-Level Agreements (SLAs). Examples of constant integration of recovery into daily processes include the following:
-->

有两种有效的方法可以将测试添加到正在进行的过程中。第一个是将恢复融入日常流程。通过这种方式，恢复不断进行测试，允许快速识别错误和故障。此外，Constant Recovery 会创建有关恢复所需时间的数据，这对于校准您的恢复流程以满足服务等级协议 (SLA) 至关重要。将恢复持续集成到日常流程中的示例包括：

<!-- English original
- Building integration environments
- Building testing environments
- Regularly replacing nodes in production clusters
-->

- 构建集成环境
- 建筑测试环境
- 定期替换生产集群中的节点

<!-- English original
If your environment does not allow for enough opportunities to rebuild data stores, you can also create a continuous testing process, whereby recovery of the most recent backup is a constant process, followed by verification of the success of that restore. Regardless of the presence of automation, even off-site backup tiers do require occasional testing.
-->

如果您的环境不允许有足够的机会重建数据存储，您还可以创建一个连续的测试流程，从而恢复最近的备份是一个恒定的过程，然后验证该恢复的成功。无论自动化程度如何，即使是场外备份层也需要偶尔进行测试。

<!-- English original
With these building blocks, you can create a defense in depth for different recovery scenarios. By mapping out the scenarios and tools used to recover them, you can then begin evaluating your needs in terms of development and resources.
-->

借助这些构建块，您可以为不同的恢复场景创建深度防御。通过绘制用于恢复它们的场景和工具，您可以开始评估您在开发和资源方面的需求。

<!-- English original
<a id="ref-championing_recovery_reliability"></a>
-->

<a id="ref-championing_recovery_reliability"></a>

<!-- English original
### Championing Recovery Reliability
-->

### 支持恢复可靠性

<!-- English original
<a id="ref-idm45637752522952"></a>Much of this section has been about creating infrastructure and focusing on enabling development teams to make better choices about how they store, change, and recover their data. This is the heart of reliability: leveraging the entire organization to do the right thing and giving them the best range of tools with which to do it. Next, let’s discuss the function of continuous delivery<a id="ref-idm45637752526984"></a>.<a id="ref-idm45637752525432"></a><a id="ref-idm45637752518184"></a>
-->

<a id="ref-idm45637752522952"></a>本节的大部分内容都是关于创建基础设施并专注于使开发团队能够更好地选择存储、更改和恢复数据的方式。这是可靠性的核心：利用整个组织来做正确的事情，并为他们提供最好的工具范围。接下来，让我们讨论连续交付的功能<a id="ref-idm45637752526984"></a>。<a id="ref-idm45637752525432"></a><a id="ref-idm45637752518184"></a>

<!-- English original
<a id="ref-continuous_delivery_from_development_to_p"></a>
-->

<a id="ref-continuous_delivery_from_development_to_p"></a>

<!-- English original
## Continuous Delivery: From Development to Production
-->

## 持续交付：从开发到生产

<!-- English original
<a id="ref-ch16.html8"></a><a id="ref-ch16.html9"></a>One of the highest-value activities the SRE can do is working with software engineers to build, test, and deploy application features. The traditional DBA was a gatekeeper, reviewing each database migration, database object, and query accessing the database. When satisfied, the DBA would plan an appropriate hand-crafted change and shepherd it through into production. A gatekeeper can rapidly become a bottleneck, however, leading to burnout on the part of the DBA and frustrations in software engineering.
-->

<a id="ref-ch16.html8"></a><a id="ref-ch16.html9"></a>SRE 可以进行的最高价值活动之一是与软件工程师合作构建、测试和部署应用程序功能。传统的 DBA 是一个关卡，查看每个数据库迁移、数据库对象和访问数据库的查询。当满意时，DBA 将计划一个适当的手工制作的零钱，并将其投入生产中。然而，看门人可能会迅速成为瓶颈，导致 DBA 的倦怠和软件工程的挫败感。

<!-- English original
My goal in this section is to look at how to effectively utilize your time, skills, and experience to effectively support a software engineering process that utilizes Continuous Integration (CI) and even Continuous Deployment without becoming a bottleneck.
-->

我在本节中的目标是研究如何有效地利用您的时间、技能和经验来有效支持利用持续集成 (CI) 甚至持续部署而不会成为瓶颈的软件工程流程。

<!-- English original
<a id="ref-education_and_collaboration"></a>
-->

<a id="ref-education_and_collaboration"></a>

<!-- English original
### Education and Collaboration
-->

### 教育与合作

<!-- English original
<a id="ref-ch16.html10"></a>One of the first steps is educating the developer population. If a software engineer can make better choices about their data structures, their SQL, and the overall interaction strategies, there will be fewer needs for your direct intervention. By taking on the role of educator, you can have greater impact on the organization while fostering better relationships, trust, and communication.
-->

<a id="ref-ch16.html10"></a>第一步是教育开发者人口。如果软件工程师能够对其数据结构、SQL 和整体交互策略做出更好的选择，那么您对直接干预的需求就会减少。通过扮演教育者的角色，您可以对组织产生更大的影响，同时培养更好的关系、信任和沟通。

<!-- English original
I am suggesting that regular interactions and strategic efforts enable teams to have access to resources and autonomy for most decisions around the database. Remember to keep everything you do specific, measurable, and actionable. Define key metrics for your team’s success in this, and as you implement strategies and changes, see how they help the team.
-->

我建议定期互动和战略努力使团队能够获得资源和自主权，以应对数据库中的大多数决策。记住要让你所做的一切都具体、可衡量和可操作。定义团队在这方面取得成功的关键指标，并在实施策略和更改时，了解它们如何帮助团队。

<!-- English original
This requires cross-functional interactions between people of different backgrounds, skill levels, and professional contexts to collaborate closely. Education and collaboration is a huge part of this process; it’s a great opportunity to shift out of the legacy “DBA” mode and become an integrated part of your technical organization.
-->

这需要不同背景、技能水平和专业背景的人之间的跨职能互动才能密切合作。教育和协作是这一过程的重要组成部分；这是摆脱传统“DBA”模式并成为您技术组织的组成部分的绝佳机会。

<!-- English original
<a id="ref-architecture"></a>
-->

<a id="ref-architecture"></a>

<!-- English original
#### Architecture
-->

#### 结构

<!-- English original
<a id="ref-idm45637752510328"></a><a id="ref-idm45637752500456"></a>I am not a fan of static documentation separate from the processes that build and deploy architecture. With configuration management and orchestration systems, you get a lot of documentation for free. Putting tools on top of these to allow for easy discovery, borrowing, and, of course, annotation of notes and comments creates a living document for teams.
-->

<a id="ref-idm45637752510328"></a><a id="ref-idm45637752500456"></a>我不喜欢与构建和部署架构的进程分开的静态文档。使用配置管理和编排系统，您可以免费获得大量文档。将工具放在这些之上，以便轻松发现、借用，当然，注释和注释的注释为团队创建了一个活的文档。

<!-- English original
Your job is to make knowledge, context, and history available to engineers who are making decisions daily while working on features without your oversight. Building a knowledge base of design documents creates the structure necessary to build context and history around the architecture. These documents might apply to full projects that require new architectural components, or they might relate to smaller incremental changes or subprojects.
-->

您的工作是让工程师在没有您监督的情况下每天做出决策，从而为工程师提供知识、背景和历史。构建设计文档的知识库创建了构建围绕架构的上下文和历史所必需的结构。这些文档可能适用于需要新架构组件的完整项目，或者它们可能与较小的增量更改或子项目有关。

<!-- English original
<a id="ref-data_model"></a>
-->

<a id="ref-data_model"></a>

<!-- English original
#### Data model
-->

#### 数据模型

<!-- English original
<a id="ref-idm45637752493208"></a>Knowledge of the organization’s data is also critical. Knowing what is stored and where you can find it can eliminate a significant amount of redundancy and investigative time from the development process. This is also the opportunity to give best practices for which data stores are not appropriate for certain kinds of data.
-->

<a id="ref-idm45637752493208"></a>了解组织的数据也至关重要。知道存储了什么以及在哪里可以找到它可以从开发过程中消除大量的冗余和调查时间。这也是提供数据存储不适合某些类型数据的最佳实践的机会。

<!-- English original
<a id="ref-best_practices_and_standards"></a>
-->

<a id="ref-best_practices_and_standards"></a>

<!-- English original
#### Best practices and standards
-->

#### 最佳实践和标准

<!-- English original
<a id="ref-idm45637752489144"></a>Giving engineers standards for the activities they engage in regularly is another effective method for optimizing the amount of value you are able to generate. You can do this incrementally as you help engineers and make decisions. If your organization regularly hires new engineers with no domain expertise, you can also converge these incremental decisions into an onboarding and training program. Here are some examples of this:
-->

<a id="ref-idm45637752489144"></a>为工程师定期参与的活动提供标准是优化您能够产生的价值的另一种有效方法。您可以在帮助工程师和做出决策时逐步执行此操作。如果您的组织经常聘请没有领域专业知识的新工程师，您还可以将这些增量决策融合到入职和培训计划中。以下是一些示例：

<!-- English original
- Datatype standards
- Indexing
- Metadata attributes
- Datastores to use
- Metrics to expose
- Design patterns
- Migration and database change patterns
-->

- 数据类型标准
- 索引
- 元数据属性
- 要使用的数据存储
- 暴露的指标
- 设计模式
- 迁移和数据库更改模式

<!-- English original
Publishing these as you work with engineers allows for [a self-service knowledge base](https://martinfowler.com/articles/evodb.html), which teams can access at any time rather than being forced to bottleneck on you.
-->

在您与工程师合作时发布这些内容可以提供 [自助服务知识库](https://martinfowler.com/articles/evodb.html)，团队可以随时访问该知识库，而不是被迫对您造成瓶颈。

<!-- English original
<a id="ref-tools"></a>
-->

<a id="ref-tools"></a>

<!-- English original
#### Tools
-->

#### 工具

<!-- English original
<a id="ref-idm45637752483800"></a>Giving software engineers effective tools for their development process is the ultimate enabler. You might be helping them with benchmarking tools and scripts, data consistency evaluators, templates, or even configurators for new data stores. What you are doing is enabling greater velocity in the development process while simultaneously freeing up your time for higher-value efforts<a id="ref-idm45637752482168"></a>.<a id="ref-idm45637752480648"></a><a id="ref-idm45637752479144"></a>
-->

<a id="ref-idm45637752483800"></a>为软件工程师提供开发过程的有效工具是最终的推动力。您可能正在为新数据存储的基准测试工具和脚本、数据一致性评估器、模板甚至配置器提供帮助。您正在做的是在开发过程中实现更快的速度，同时为更高价值的努力腾出时间<a id="ref-idm45637752482168"></a>。<a id="ref-idm45637752480648"></a><a id="ref-idm45637752479144"></a>

<!-- English original
<a id="ref-collaboration"></a>
-->

<a id="ref-collaboration"></a>

<!-- English original
## Collaboration
-->

## 合作

<!-- English original
<a id="ref-idm45637752476264"></a>If you’re regularly educating, creating tools, and empowering engineers, you will naturally create good relationships. Any engineer should be empowered to reach out to you to ask for information or for the chance to pair while they work. This gives great value bidirectionally, as the SWEs learn more about how the SRE team works and what they look for, and the SRE team learns more about the software development process.
-->

<a id="ref-idm45637752476264"></a>如果您经常教育、创建工具和赋予工程师权力，您自然会建立良好的关系。任何工程师都应该有权与您联系，以询问信息或在他们工作时有机会配对。这在双向上提供了巨大的价值，因为 SWES 将更多地了解 SRE 团队的工作方式和他们的外观，并且 SRE 团队更多地了解了软件开发过程。

<!-- English original
You can facilitate this further by proactively reaching out to engineers. There are features that have a large dependency and reliance on database development and refactoring. This is where the DBRE should be focusing their efforts to help guarantee success and efficiency. Ask to pair or be part of a team on these stories. Similarly, keeping an eye on migrations being committed into mainline will help the DBRE team cherry-pick where it needs to perform reviews.
-->

您可以通过主动与工程师联系来进一步促进这一点。有些功能对数据库开发和重构具有很大的依赖性和依赖性。这是 DBRE 应该集中精力帮助保证成功和效率的地方。要求在这些故事中配对或成为团队的一员。同样，密切关注迁移到主线的迁移将有助于 DBRE 团队挑选需要执行评论的地方。

<!-- English original
Next, I discuss how to effectively support the various components of the delivery pipeline. While Continuous Delivery is not a new concept by any means, organizations have struggled to incorporate databases into the process. In each of the following sections, I will discuss how to effectively introduce the database layers into the full delivery cycle.
-->

接下来，我讨论如何有效地支持交付管道的各个组件。虽然持续交付无论如何都不是一个新概念，但组织一直在努力将数据库纳入该过程。在以下每个部分中，我将讨论如何有效地将数据库层引入完整的交付周期。

<!-- English original
<a id="ref-deployment"></a>
-->

<a id="ref-deployment"></a>

<!-- English original
## Deployment
-->

## 配置

<!-- English original
<a id="ref-ch16.html11"></a><a id="ref-ch16.html12"></a>It makes sense to decompose data migrations in such a way that engineers can easily and incrementally modify environments with a minimum of risk. Your goal should be to empower engineers to recognize when their database changes require analysis and management by experts in order to be effectively introduced into production. Additionally, you would be able to give those engineers the tools to safely and reliably introduce most changes into production themselves. Optimally, you would give them the ability to push changes at any time rather than during restrictive maintenance windows.
-->

<a id="ref-ch16.html11"></a><a id="ref-ch16.html12"></a>以这样一种方式分解数据迁移是有意义的，这样工程师就可以轻松地以最小的风险逐步修改环境。您的目标应该是使工程师能够识别他们的数据库更改何时需要专家进行分析和管理，以便有效地将其引入生产中。此外，您将能够为这些工程师提供安全可靠的工具，以安全可靠地将大部分更改引入生产中。最优的是，您可以让他们随时推送更改，而不是在限制性维护窗口期间。

<!-- English original
<a id="ref-migrations_and_versioning"></a>
-->

<a id="ref-migrations_and_versioning"></a>

<!-- English original
### Migrations and Versioning
-->

### 迁移和版本控制

<!-- English original
<a id="ref-idm45637752471560"></a>Each change set that is applied to the database should be given a numeric version. You generally do this by using incrementing integers that are stored in the database after a change set is applied. This way, your deployment system can easily look at the database and discover the current version. This allows you to easily apply changes when preparing to push code. If a code deployment is certified for database version 456, and the current database version is 455, the deployment team knows that it must apply the change set for 456 prior to pushing code.
-->

<a id="ref-idm45637752471560"></a>应用于数据库的每个更改集都应给出一个数字版本。您通常通过在应用更改集后使用存储在数据库中的整数来执行此操作。这样，您的部署系统可以轻松查看数据库并发现当前版本。这使您可以在准备推送代码时轻松应用更改。如果一个代码部署是针对数据库版本 456 的认证，而当前的数据库版本是 455，部署团队知道它必须在推送代码之前应用 456 的更改。

<!-- English original
So, a software engineer has committed change set 456 into the code base, and integration has been successfully run with no breaking changes. What comes next?
-->

因此，一位软件工程师已将变更集 456 投入到代码库中，并且已成功运行集成，没有任何重大更改。接下来会发生什么？

<!-- English original
<a id="ref-impact_analysis"></a>
-->

<a id="ref-impact_analysis"></a>

<!-- English original
### Impact Analysis
-->

### 影响分析

<!-- English original
<a id="ref-idm45637752455352"></a><a id="ref-idm45637752463352"></a>We discussed impact analysis in the previous section under post-commit testing. Some impacts, such as the invalidation of stored code in the database, or violation of security controls, are gates that cannot be passed. The software engineer must go back and modify their changes until these impacts have been mitigated.
-->

<a id="ref-idm45637752455352"></a><a id="ref-idm45637752463352"></a>我们在上一节的提交后测试中讨论了影响分析。一些影响，例如数据库中存储的代码失效或违反安全控制，是无法通过的门。软件工程师必须返回并修改其更改，直到这些影响得到缓解。

<!-- English original
Some impacts can include the following:
-->

一些影响可能包括以下内容：

<!-- English original
- Locking of shared objects
- Saturation of resources
- Data integrity issues
- Broken or stalled replication
-->

- 共享对象的锁定
- 资源饱和
- 数据完整性问题
- 破损或停滞的复制

<!-- English original
<a id="ref-migration_patterns"></a>
-->

<a id="ref-migration_patterns"></a>

<!-- English original
### Migration Patterns
-->

### 迁移模式

<!-- English original
<a id="ref-ch16.html13"></a><a id="ref-ch16.html14"></a>After impact analysis, the software engineer should be able to make a decision on the appropriate way to deploy the migration. For many migrations, there is no reason to need to go through a lot of incremental changes and extensive review work to execute. New objects, data inserts and other operations can be easily pushed through to production.
-->

<a id="ref-ch16.html13"></a><a id="ref-ch16.html14"></a>在影响分析之后，软件工程师应该能够就部署迁移的适当方式做出决定。对于许多迁移，没有理由需要进行大量增量更改和广泛的审查工作才能执行。新的对象、数据插入和其他操作可以很容易地推送到生产中。

<!-- English original
After data is in the system, however, changes or removal of existing data, and modification or removal of objects with data in them, can create opportunities for your migration to impact service levels, as discussed earlier. It is at this time that the engineer should bring the DBRE in. Luckily, there is a finite set of changes that can be planned for. As you work with engineers to plan and execute migrations, you build a repository of patterns for changes. At some point, if these migrations happen frequently and painlessly enough, you can automate them.
-->

然而，在系统中数据之后，如上所述，更改或删除现有数据，以及修改或删除其中包含数据的对象，可以为您的迁移创造机会以影响服务级别。正是在这个时候，工程师应该把 DBRE 带进来。幸运的是，有一组有限的变化可以计划。当您与工程师一起计划和执行迁移时，您会构建一个用于更改的模式存储库。在某些时候，如果这些迁移经常发生且足够轻松，您可以将它们自动化。

<!-- English original
The more flags and safeguards you put in place to enable safety in production for everyone, the more confidence you create in all teams. This results in development velocity. Now, assume that our intrepid software engineer who has checked in change set 456 has had their change flagged due to an alter that is deemed to be impactful. At this point, the engineer can use a migration pattern for that operation if it has been applied and documented. Otherwise, one should be created in collaboration with the DBRE team.
-->

您为每个人的生产安全而设置的旗帜和保护措施越多，您在所有团队中创造的信心就越多。这导致发展速度。现在，假设我们的 Intrepid 软件工程师在更改套件 456 中签名，他们的更改已被标记为有影响力的更改。此时，如果应用并记录了该操作，工程师可以使用迁移模式。否则，应与 DBRE 团队合作创建。

<!-- English original
<a id="ref-migration_testing"></a>
-->

<a id="ref-migration_testing"></a>

<!-- English original
#### Migration testing
-->

#### 迁移测试

<!-- English original
<a id="ref-idm45637752441592"></a>Even though it might seem self-evident, it is imperative to recognize that if a change set’s implementation details are modified, the revised migration must be committed and fully integrated before deployment in post-integration environments, including production.
-->

<a id="ref-idm45637752441592"></a>尽管这似乎是不言而喻的，但必须认识到，如果修改了变更集的实现细节，修改后的迁移必须在部署后集成到后集成环境（包括生产）之前进行承诺并完全集成。

<!-- English original
<a id="ref-rollback_testing"></a>
-->

<a id="ref-rollback_testing"></a>

<!-- English original
#### Rollback testing
-->

#### 回滚测试

<!-- English original
<a id="ref-idm45637752445448"></a><a id="ref-idm45637752447032"></a>In addition to testing migrations and their impact, the DBRE and their supported teams must consider the failure of migrations or deploys and the rolling back of partial or full change sets. Database change scripts should be checked in at the same time as migrations. There can be autogenerated defaults for some migrations such as table creations, but there must be an accounting for data that comes in. Therefore, I don’t recommend reverting by simply dropping an object. Renaming tables allows them to still be accessible in case data was written and must be recovered.
-->

<a id="ref-idm45637752445448"></a><a id="ref-idm45637752447032"></a>除了测试迁移及其影响外，DBRE 及其受支持的团队还必须考虑迁移或部署的失败以及部分或全部变更集的回滚。数据库更改脚本应与迁移同时签入。对于某些迁移（例如表创建）可能有自动生成的默认值，但必须对输入的数据进行核算。因此，我不建议通过简单地删除对象来恢复。重命名表允许它们在数据被写入并且必须被恢复的情况下仍然是可访问的。

<!-- English original
Migration patterns also enable ease in the process of defining rollbacks. The lack of an effective rollback script can be a gating factor in the integration and deployment process. To validate that the scripts work, you can use the following deployment and testing pattern:
-->

迁移模式还可以轻松定义回滚的过程。缺乏有效的回滚脚本可能是集成和部署过程中的一个门槛因素。要验证脚本是否有效，您可以使用以下部署和测试模式：

<!-- English original
- Apply change set
- Quick integration tests
- Apply rollback change set
- Quick integration tests
- Apply change set
- Quick integration tests
- Longer and periodic testing
-->

- 应用变更集
- 快速集成测试
- 应用回滚更改集
- 快速集成测试
- 应用变更集
- 快速集成测试
- 更长和周期性的测试

<!-- English original
Much like testing recoveries, testing fallbacks is critical and you must incorporate it into every build and deploy process.<a id="ref-idm45637752433016"></a><a id="ref-idm45637752431496"></a>
-->

与测试恢复一样，测试后备很关键，您必须将其整合到每个构建和部署过程中。<a id="ref-idm45637752433016"></a><a id="ref-idm45637752431496"></a>

<!-- English original
<a id="ref-championing_cd"></a>
-->

<a id="ref-championing_cd"></a>

<!-- English original
### Championing CD
-->

### 支持 CD

<!-- English original
<a id="ref-idm45637752427432"></a>Database changes are inevitably the last blocker for truly continuous delivery. The more you enable rapid, safe, and predictable changes to the database tier, the greater the organization’s ability to be competitive in the marketplace. Additionally, this is the greatest opportunity for building trust and rapport between teams. It must be a priority!<a id="ref-idm45637752426008"></a><a id="ref-idm45637752424600"></a>
-->

<a id="ref-idm45637752427432"></a>数据库更改不可避免地是真正持续交付的最后一个障碍。您对数据库层进行快速、安全和可预测的更改越多，组织在市场上具有竞争力的能力就越大。此外，这是在团队之间建立信任和融洽关系的最大机会。一定要优先！<a id="ref-idm45637752426008"></a><a id="ref-idm45637752424600"></a>

<!-- English original
<a id="ref-making_the_case_for_dbre"></a>
-->

<a id="ref-making_the_case_for_dbre"></a>

<!-- English original
## Making the Case for DBRE
-->

## 为 DBRE 辩护

<!-- English original
<a id="ref-idm45637752421640"></a>Throughout this chapter, I have attempted to show how the landscape of database engineering has shifted. I’d like to thank you for taking the time to read this. I am so very passionate about helping one of the most burdensome and byzantine of technical careers to evolve. I believe that the DBRE movement is one that can drive so much value to data-driven services and organizations.
-->

<a id="ref-idm45637752421640"></a>在本章中，我试图展示数据库工程的格局是如何转变的。我要感谢您花时间阅读本文。我非常热衷于帮助技术职业中最繁重和拜占庭式的发展之一。我相信 DBRE 运动可以为数据驱动的服务和组织带来如此多的价值。

<!-- English original
My hope is that you are inspired to explore these shifts in your organization and that you are eager to learn more. But, most important, I hope I’ve helped you see that there is opportunity to bring the time-honored role of DBA into the modern world and into the future. The role of DBA isn’t going away, and whether you are new to this career or a tried-and-scarred veteran, I want you to have a long career ahead of you as you drive value to every organization of which you are a part. Should you be inspired to dig more into this topic, I recommend the following readings.<a id="ref-idm45637752419992"></a><a id="ref-idm45637752411288"></a>
-->

我希望您受到启发去探索您组织中的这些转变，并且您渴望了解更多信息。但是，最重要的是，我希望我能帮助您看到有机会将 DBA 历史悠久的角色带入现代世界和未来。DBA 的角色并没有消失，无论您是这个职业的新手还是一个久经考验的老手，我希望您有很长的职业生涯，因为您将价值推向您所在的每个组织。如果您受到启发，深入研究这个主题，我推荐以下阅读。<a id="ref-idm45637752419992"></a><a id="ref-idm45637752411288"></a>

<!-- English original
<a id="ref-further_readings-id00015"></a>
-->

<a id="ref-further_readings-id00015"></a>

<!-- English original
## Further Reading
-->

## 延伸阅读

<!-- English original
- Campbell, Laine and Charity Majors. [<em>Database Reliability Engineering</em>](https://bit.ly/database-reliability-engineering) (O’Reilly, 2017).
- Kleppman, Martin. [<em>Designing Data Intensive Applications</em>](http://shop.oreilly.com/product/0636920032175.do) (O’Reilly, 2017).
- Morris, Kief. [<em>Infrastructure as Code</em>](http://shop.oreilly.com/product/0636920039297.do) (O’Reilly, 2015).
- Humble, Jez and David Farley. <em>Continuous Delivery</em> (Addison-Wesley).
-->

- 坎贝尔、莱恩和慈善专业。[<em>数据库可靠性工程</em>](https://bit.ly/database-reliability-engineering)（O'Reilly，2017）。
- 克莱普曼，马丁。[<em>设计数据密集型应用程序</em>](http://shop.oreilly.com/product/0636920032175.do)（O'Reilly，2017）。
- 莫里斯，基夫。[<em>基础设施作为代码</em>](http://shop.oreilly.com/product/0636920039297.do)（O'Reilly，2015）。
- 谦虚、杰兹和 David 法利。<em>连续交付</em>（艾迪生-韦斯利）。

<!-- English original
<a id="ref-idm45637752406744"></a>
-->

<a id="ref-idm45637752406744"></a>

<!-- English original
## Contributor Bio
-->

## 贡献者经历

<!-- English original
Laine Campbell works as Senior Vice President of Engineering at Fastly. She was also founder and CEO of PalominoDB/Blackbird, a consultancy servicing the database needs of companies including Obama for America, Activision Call of Duty, Adobe Echosign, Technorati, Livejournal, and Zendesk.
-->

Laine Campbell 在 Fastly 担任工程高级副总裁。她还是 Palominodb/Blackbird 的创始人兼首席执行官，该咨询公司为包括奥巴马在美国、Activision Call of Duty、Adobe EchoSign、Technorati、LiveJournal 和 Zendesk 在内的公司提供数据库需求。

<!-- English original
## Notes
-->

## 注释

<!-- English original
<a id="ref-ch17fn01"></a><sup>[1](#ref-ch17fn01-marker)</sup> Original attribution for this goes to Bill Baker, Microsoft Distinguished Engineer.
-->

<a id="ref-ch17fn01"></a><sup>[1](#ref-ch17fn01-marker)</sup> 最初的归属归于微软杰出工程师 Bill Baker。
