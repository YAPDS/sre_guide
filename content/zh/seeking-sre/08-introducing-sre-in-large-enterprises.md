{
  "title": "第 8 章　在大型企业中引入 SRE",
  "heading": "第 8 章　在大型企业中引入 SRE",
  "weight": 14,
  "translationKey": "seeking-sre/08-introducing-sre-in-large-enterprises",
  "source": "https://learning.oreilly.com/library/view/seeking-sre/9781491978856/ch08.html",
  "previous": "07-sre-without-sre-the-spotify-case-study",
  "following": "09-from-sysadmin-to-sre-in-8-963-words"
}

> **机器翻译**：本页为机器翻译初稿，部分内容已校订。

<!-- English original
# Chapter 8. Introducing SRE in Large Enterprises
-->

<!-- English original
<a id="ref-introducing_sre_in_large_enterprises"></a>
-->

<a id="ref-introducing_sre_in_large_enterprises"></a>

<!-- English original
<em>Sriram Gollapalli, Agilent Technologies</em>
-->

<em>Sriram Gollapalli，安捷伦科技</em>

<!-- English original
<a id="ref-ch08.html0"></a><a id="ref-ch08.html1"></a><a id="ref-ch08.html2"></a>This chapter describes my story of how an acquired Software as a Service (SaaS) startup (founded in 2006) introduced SRE into a large enterprise (originally founded in the 1930s), including the challenges and opportunities of traditional IT, operations, support/quality teams, and distinct product engineering divisions working in concert with one another. This is intended for managers who understand that SRE is what their organization and products need but they are struggling to determine how to implement these ideas. This was adapted from a talk I gave at SRECon17 Europe in the summer of 2017 in Dublin, Ireland.
-->

<a id="ref-ch08.html0"></a><a id="ref-ch08.html1"></a><a id="ref-ch08.html2"></a>本章描述了我的故事，讲述了一个收购软件即服务（SaaS）初创公司（成立于 2006 年）如何将 SRE 引入大型企业（最初成立于 1930 年代），包括传统 IT、运营、支持/质量团队和不同产品的挑战和机遇。工程部门相互协作。这适用于那些了解 SRE 是他们的组织和产品需要的管理者，但他们正在努力确定如何实施这些想法。这改编自 2017 年夏天在爱尔兰都柏林的 SRECON17 欧洲演讲。

<!-- English original
> <em><a id="ref-idm45637754440248"></a>Quality means doing it right when no one is looking.</em>
>
> Henry Ford
-->

> <em><a id="ref-idm45637754440248"></a>质量意味着当没有人在寻找时做对。</em>
>
> Henry Ford

<!-- English original
<a id="ref-background"></a>
-->

<a id="ref-background"></a>

<!-- English original
## Background
-->

## 背景

<!-- English original
As a cofounder of a small SaaS startup, joining a large organization was a thrilling experience for me. Our team was excited to share our knowledge and take advantage of the resources and infrastructure this larger company could provide to expand our business. Our startup learned that the matrixed structure—in which groups have dual reporting relationships, by function and also to the product lines—can be both flexible as well as challenging when it comes to introducing new paradigms.
-->

作为一家小型 SaaS 初创公司的联合创始人，加入一家大型组织对我来说是一次激动人心的经历。我们的团队很高兴能分享我们的知识，并利用这家大公司可以提供的资源和基础设施来扩展我们的业务。我们的初创公司了解到，在引入新范式时，群体具有双重报告关系、按功能和与产品线的关系，既可以灵活又具有挑战性。

<!-- English original
Our organization, Agilent Technologies, has deep Silicon Valley roots from the late 1930s. As a large instrument manufacturer with primarily shrink-wrapped software products, we traditionally have delivered software by burning CDs and DVDs and mailing them, with major releases every 12 to 24 months. As our customers are starting to accept more electronic delivery of their products, we’ve introduced downloadable patches and upgrades, but size limitations still make shipping sometimes more efficient.
-->

我们的组织 Agilent Technologies 从 1930 年代后期起具有深厚的硅谷根源。作为一家主要拥有收缩包装软件产品的大型仪器制造商，我们传统上通过刻录 CD 和 DVD 并邮寄它们来交付软件，每 12 到 24 个月就会发布一次。随着我们的客户开始接受更多的电子交付产品，我们引入了可下载的补丁和升级，但尺寸限制仍然使运输有时更有效。

<!-- English original
As Agilent acquires SaaS companies and introduces SaaS products, continuous integration and deployment pipelines offer evolving conduits for delivery, which challenge traditional processes and organizational structures and roles. Organizations such as the United States Postal Service and FedEx used to be the sole source for the reliability of our software product releases. As cloud delivery becomes more ubiquitous, we have to be that source. It becomes an integral component of our brand promise and customer experience.
-->

随着安捷伦收购 SaaS 公司并引入 SaaS 产品，持续集成和部署管道提供不断发展的交付渠道，挑战传统流程和组织结构和角色。美国邮政服务和联邦快递等组织曾经是我们软件产品发布可靠性的唯一来源。随着云交付变得越来越普遍，我们必须成为那个来源。它成为我们品牌承诺和客户体验的组成部分。

<!-- English original
<a id="ref-introducing_sre"></a>
-->

<a id="ref-introducing_sre"></a>

<!-- English original
## Introducing SRE
-->

## 介绍 SRE

<!-- English original
<a id="ref-ch08.html3"></a>It’s important to understand that fundamentally SRE is a vehicle to maintain and improve the health of customer-facing products while increasing software engineering velocity. This message resonates with executives and helps to advocate for dedicated SRE resources. In order to introduce SRE, we used the following approach, which you can see in [Figure 8-1](#ref-steps_to_implementing_sre_in_an_enterpris).
-->

<a id="ref-ch08.html3"></a>重要的是要了解 SRE 从根本上说是一种工具，可以在提高软件工程速度的同时保持和改善面向客户的产品的健康状况。这条信息引起了高管的共鸣，并有助于倡导专用的 SRE 资源。为了介绍 SRE，我们使用了以下方法，您可以在 [图 8-1](#ref-steps_to_implementing_sre_in_an_enterpris) 中看到。

<!-- English original
<a id="ref-steps_to_implementing_sre_in_an_enterpris"></a>
-->

<a id="ref-steps_to_implementing_sre_in_an_enterpris"></a>

<!-- English original
![Steps to implementing SRE in an enterprise.](assets/ssre_0801.png)
-->

![在企业中实施 SRE 的步骤。](assets/ssre_0801.png)

<!-- English original
<em>Figure 8-1. Steps to implementing SRE in an enterprise.</em>
-->

<em>图 8-1　在企业中实施 SRE 的步骤。</em>

<!-- English original
<a id="ref-defining_current_state"></a>
-->

<a id="ref-defining_current_state"></a>

<!-- English original
### Defining Current State
-->

### 定义当前状态

<!-- English original
<a id="ref-ch08.html4"></a>To determine where SRE will fit in the future and how to present the business case to your leadership, you have to start by understanding the organizational structure. There are many components to consider when evaluating current capabilities and potential gaps.
-->

<a id="ref-ch08.html4"></a>要确定 SRE 在未来的位置以及如何向您的领导层展示业务案例，您必须首先了解组织结构。在评估当前能力和潜在差距时，需要考虑许多组件。

<!-- English original
<a id="ref-start_by_defining_the_roles_and_responsib"></a>
-->

<a id="ref-start_by_defining_the_roles_and_responsib"></a>

<!-- English original
#### Start by defining the roles and responsibilities of traditional functions in the organization to understand the landscape
-->

#### 首先定义组织中传统职能的角色和职责，以了解景观

<!-- English original
Typical enterprises will have central functions such as the following:
-->

典型的企业将具有以下核心功能：

<!-- English original
- Information technology/central IT/information systems/help desk
- Product support and services
- Global operations
-->

- 信息技术/中央 IT/信息系统/帮助台
- 产品支持和服务
- 全球运营

<!-- English original
Given the unique combination of skill sets needed that span multiple groups, the cross-functional nature of SRE will present an initial challenge to determining where to position SRE in the organization. We conducted informal surveys with our peers at similar large enterprises—there isn’t always a clear home for the group. To determine the best organizational structure, <em>identify leaders and/or executives</em> in leadership positions to gauge their operational experience and appetite for embracing a new approach to operations. This will later be important for SRE education and sharing the business case. Example roles could include the CIO, VP of operations, VP of support, VP of cloud, or VP of engineering. It’s possible that one of these groups will be a logical fit under which your SRE team can incubate.
-->

鉴于所需的跨越多个群体的技能组合的独特组合，SRE 的跨职能性质将对确定 SRE 在组织中的位置提出初步的挑战。我们与类似大型企业的同行进行了非正式调查——该集团并不总是有一个清晰的家。为了确定最佳的组织结构，<em>确定领导职位的领导者和/或高管</em>，以衡量他们对采用新运营方式的运营经验和兴趣。这对 SRE 教育和共享商业案例很重要。示例角色可能包括 CIO、运营副总裁、支持副总裁、云副总裁或工程副总裁。这些小组中的一个可能会成为您的 SRE 团队可以孵化的合乎逻辑的契合。

<!-- English original
> To help us identify who to work with, we looked at an established SaaS product. We imagined it becoming suddenly unavailable and followed an incident to see which roles and groups would be affected. This took us to traditional product support, and IT support, and, more importantly, revealed gaps where there was neither a clear owner nor established process to comprehensively manage and monitor the product.
-->

> 为了帮助我们确定与谁合作，我们研究了一个已建立的 SaaS 产品。我们想象它突然变得不可用，并在事件之后查看哪些角色和群体会受到影响。这将我们带到了传统的产品支持和 IT 支持，更重要的是，揭示了缺口，既没有明确的所有者也没有既定的流程来全面管理和监控产品。

<!-- English original
<a id="ref-prepare_the_business_case_personalize_and"></a>
-->

<a id="ref-prepare_the_business_case_personalize_and"></a>

<!-- English original
#### Prepare the business case: personalize and evaluate the cost of having engineering resources responsible for reliability
-->

#### 准备业务案例：个性化并评估工程资源对可靠性负责的成本

<!-- English original
<a id="ref-idm45637754416728"></a><a id="ref-idm45637754411592"></a>Imagine this scenario: your sprint has well-planned stories with consistent definitions of done, groomed backlog, acceptance tests approved—it’s a sprint planned to within striking distance of completion with ample buffer for unplanned incidents. It’s Tuesday afternoon, you’re getting ready to dive into another focused coding session, and you get pinged from your support team: “Hey, I’m getting some customer tickets that they can’t add items to their shopping cart, could you take a look?”
-->

<a id="ref-idm45637754416728"></a><a id="ref-idm45637754411592"></a>想象一下这种情况：您的 Sprint 有精心策划的故事，其定义一致，即完成、梳理积压、验收测试——这是计划在完成的距离内完成的冲刺，并为计划外的事件提供充足的缓冲。现在是星期二下午，你正准备潜入另一个集中的编码会议，你得到了支持团队的联系：“嘿，我得到了一些客户票，他们不能在他们的购物车中添加物品，你能看看吗？”

<!-- English original
Poof! Any hope of hitting your sprint goals and velocity is out the window while you focus on trying to figure out what happened.
-->

呸! 当您专注于弄清楚发生了什么时，任何达到您的冲刺目标和速度的希望都在窗外。

<!-- English original
Sound familiar?
-->

听起来很熟悉？

<!-- English original
Context switching increasingly reduces the efficiency in task delivery. The first element of your business case can focus on the fact that without SRE resources, <em>traditional engineering resources cannot focus on the business-prioritized product enhancements and improvements</em>.
-->

上下文切换越来越多地降低了任务交付的效率。您的业务案例的第一个要素可以集中在没有 SRE 资源的事实上，<em>传统工程资源无法专注于业务优先的产品增强和改进</em>。

<!-- English original
Gather stories from your support, sales, marketing, and other customer-facing teams of how engineering could have completed products more efficiently and high-level estimates of time wasted looking at outages or incidents.
-->

从您的支持、销售、营销和其他面向客户的团队中收集故事，了解工程如何更有效地完成产品，并对中断或事件浪费的时间进行高层次估计。

<!-- English original
<a id="ref-prepare_the_business_case_calculate_cost"></a>
-->

<a id="ref-prepare_the_business_case_calculate_cost"></a>

<!-- English original
#### Prepare the business case: calculate cost of similar resources doing duplicate work
-->

#### 准备业务案例：计算类似资源执行重复工作的成本

<!-- English original
In large organizations with multiple products (cloud and otherwise), there will likely be multiple resources or even teams with SRE-like responsibilities. Collaborating across these resources can result in knowledge sharing and cost savings by focusing these efforts in a centralized manner. <em>Disparate resources across the organization could be defining and developing similar processes and tools</em>. Identify these resources and estimate the cost of redundant work efforts.
-->

在拥有多种产品（云和其他）的大型组织中，可能会有多种资源甚至具有类似 SRE 职责的团队。通过集中方式集中这些努力，跨这些资源进行协作可以实现知识共享和成本节约。<em>整个组织中不同的资源可以定义和开发类似的流程和工具</em>。识别这些资源并估计冗余工作的成本。

<!-- English original
<a id="ref-to_establish_a_roadmap_for_what_products"></a>
-->

<a id="ref-to_establish_a_roadmap_for_what_products"></a>

<!-- English original
#### To establish a roadmap for what products SRE will be responsible for, survey the current infrastructure landscape
-->

#### 要为 SRE 将负责哪些产品制定路线图，请调查当前的基础设施格局

<!-- English original
As we started to identify the kinds of products that would benefit from an SRE engagement, we gathered information about the technology footprints the products were built on. We saw a wide variety, from a ready-to-release-to-cloud product with [snowflake servers](https://martinfowler.com/bliki/SnowflakeServer.html) spread out, to a product with a complex Windows architecture and dependencies that had a history of failures and fragile ecosystem (unsupported operating system versions, limited vendor support, etc.). <em>Don’t underestimate the complexity of operationalizing an existing environment</em> and include that in your assessment.<a id="ref-idm45637754396328"></a>
-->

当我们开始确定将受益于 SRE 参与的产品种类时，我们收集了有关产品构建的技术足迹的信息。我们看到了各种各样的产品，从具有 [Snowflake Servers](https://martinfowler.com/bliki/SnowflakeServer.html) 的即用型即时到云产品，到具有复杂 Windows 架构和依赖关系的产品，这些产品具有故障和脆弱的生态系统（不受支持的操作） 系统版本、有限的供应商支持等）。<em>不要低估现有环境的操作复杂性</em>，并将其包含在您的评估中。<a id="ref-idm45637754396328"></a>

<!-- English original
<a id="ref-identifying_and_educating_stakeholders"></a>
-->

<a id="ref-identifying_and_educating_stakeholders"></a>

<!-- English original
### Identifying and Educating Stakeholders
-->

### 识别和教育利益相关方

<!-- English original
<a id="ref-idm45637754397208"></a><a id="ref-idm45637754394584"></a>Once you understand the current environment, start to have conversations and build the story of what SRE will mean to your organization and the impact it can have.
-->

<a id="ref-idm45637754397208"></a><a id="ref-idm45637754394584"></a>一旦您了解了当前环境，就开始进行对话并构建 SRE 对您的组织及其可能产生的影响的故事。

<!-- English original
<a id="ref-start_having_conversations_with_leaders_a"></a>
-->

<a id="ref-start_having_conversations_with_leaders_a"></a>

<!-- English original
#### Start having conversations with leaders and champions in the organization
-->

#### 开始与组织中的领导和拥护者进行对话

<!-- English original
<a id="ref-idm45637754391864"></a><a id="ref-idm45637754390120"></a>As identified in the previous section, leaders can include the CIO, VP of operations, VP of support, and VP of engineering. We started with one-on-one conversations to understand current responsibilities and pain points that each group was experiencing. We used this time to identify and tailor the story of how SRE could improve each of their functional areas.
-->

<a id="ref-idm45637754391864"></a><a id="ref-idm45637754390120"></a>如上一节所述，领导者可以包括 CIO、运营副总裁、支持副总裁和工程副总裁。我们从一对一的对话开始，以了解每个小组正在经历的当前职责和痛点。我们利用这段时间来确定和定制 SRE 如何改进每个功能领域的故事。

<!-- English original
Because we did our homework and understood our product footprint, we started these conversations sharing a high-level analysis of our current state and disparate product delivery models (see [Figure 8-2](#ref-kinds_of_software_products_and_their_deli)). We used this opportunity to introduce cloud delivery concepts and how they differ from the traditional shrink-wrapped software.
-->

因为我们做了功课并了解我们的产品足迹，所以我们开始了这些对话，分享了对我们当前状态和不同的产品交付模型的高层次分析（参见 [图 8-2](#ref-kinds_of_software_products_and_their_deli)）。我们利用这个机会介绍了云交付概念以及它们与传统收缩包装软件的不同之处。

<!-- English original
<a id="ref-kinds_of_software_products_and_their_deli"></a>
-->

<a id="ref-kinds_of_software_products_and_their_deli"></a>

<!-- English original
![Kinds of software products and their delivery method (the dots represent a unique product).](assets/ssre_0802.png)
-->

![软件产品的种类及其交付方式（点代表独特的产品）。](assets/ssre_0802.png)

<!-- English original
<em>Figure 8-2. Kinds of software products and their delivery method (the dots represent a unique product).</em>
-->

<em>图 8-2　软件产品的种类及其交付方式（点代表独特的产品）。</em>

<!-- English original
With that context, we discussed the evolution of the delivery and operating models, which started with traditional system administrators that were usually in a central IT department. Even though our organization wasn’t aspiring to be the next SaaS unicorn or hyped social media product, using examples from Google, Netflix, and so on helped to provide the background to show how the delivery models in the industry were shifting to being more integrated with the engineering organizations (see [Figure 8-3](#ref-evolution_of_software_delivery_models)). We used this to highlight the differences among traditional operating paradigms and the lack of an obvious home in an organization.
-->

在这种情况下，我们讨论了交付和操作模型的演变，这些模式始于通常位于中央 IT 部门的传统系统管理员。尽管我们的组织不希望成为下一个 SaaS 独角兽或被炒作的社交媒体产品，但使用 Google、Netflix 等的示例帮助提供了背景，以展示行业中的交付模式如何转向与工程组织更集成（参见 [图） 8-3](#ref-evolution_of_software_delivery_models)）。我们用这一点来强调传统运营范式之间的差异以及组织中缺乏明显的家园。

<!-- English original
<a id="ref-evolution_of_software_delivery_models"></a>
-->

<a id="ref-evolution_of_software_delivery_models"></a>

<!-- English original
![Evolution of software delivery models.](assets/ssre_0803.png)
-->

![软件交付模型的演变。](assets/ssre_0803.png)

<!-- English original
<em>Figure 8-3. Evolution of software delivery models.</em>
-->

<em>图 8-3　软件交付模型的演变。</em>

<!-- English original
<a id="ref-defining_sre"></a>
-->

<a id="ref-defining_sre"></a>

<!-- English original
#### Defining SRE
-->

#### 定义 SRE

<!-- English original
<a id="ref-ch08.html6"></a><a id="ref-ch08.html7"></a>This brought us to defining the key tenets of SRE as adapted for Agilent:
-->

<a id="ref-ch08.html6"></a><a id="ref-ch08.html7"></a>这使我们将 SRE 的关键原则定义为适用于 Agilent：

<!-- English original
- The SRE team runs production services—a set of related systems, <em>operated for our customers</em>, who can be internal or external—and this team is ultimately responsible for the <em>health of these services</em>.
- Successfully operating a service entails a wide range of activities:

  - Developing and implementing monitoring systems for performance, availability, latency, and efficiency
  - Capacity planning, server management, disaster recovery
  - Emergency incident response, ensuring the root causes of outages are addressed
  - Working closely with the product team on release management
  - Setting and meeting availability targets
- When SREs engage with a service, the aim is to improve the service along these elements (improved incident response resolution time, increased availability, etc.), which makes managing production environments for the service easier.
- SREs represent the user’s interest that the software product is always available and running.
- SRE’s goal is to let traditional engineering resources focus on the product and <em>increase velocity.</em>
-->

- SRE 团队运行生产服务——一组相关系统，<em>为我们的客户运营</em>，他们可以是内部的或外部的——这个团队最终负责 <em>的这些服务的健康状况</em>。
- 成功运营服务需要广泛的活动：

  - 为性能、可用性、延迟和效率开发和实施监控系统
  - 容量规划、服务器管理、灾难恢复
  - 紧急事件响应，确保中断的根本原因得到解决
  - 与产品团队紧密合作发布管理
  - 设置和满足可用性目标
- 当 SRE 与服务互动时，目的是改善这些元素的服务（改进的事件响应解决时间、增加的可用性等），这使得服务的生产环境管理更容易。
- SRE 代表用户对软件产品始终可用和运行的兴趣。
- SRE 的目标是让传统的工程资源专注于产品并提高 <em>的速度。</em>

<!-- English original
At first, some of these seemed counterintuitive and overlapping with our existing functions (i.e., IT infrastructure support or product support). However, upon further conversations, it became clearer that SRE is a unique function that interacts with software engineering groups and resources much more closely than traditional enterprise support groups have done in the past.
-->

起初，其中一些似乎与我们现有的功能（即 IT 基础设施支持或产品支持）违反直觉和重叠。然而，在进一步的对话中，SRE 是一种独特的功能，它与软件工程组和资源的交互比传统的企业支持小组过去更紧密地交互变得更加清晰。

<!-- English original
> During these conversations, everyone agreed that engineering resources were filling this role to keep the products afloat. We also agreed that was a distraction for those resources and also prevented them from working on business-prioritized features. The initial inclination was to expand the scope of the operations team to include these SRE responsibilities. However, as we defined the technical skills required and the emerging similar needs for other products in the portfolio, it became clearer that this needed dedicated product engineering experience with an operations mindset, while staying close to the product groups.
-->

> 在这些对话中，每个人都同意工程资源正在填补这一角色，以保持产品的运转。我们还同意这会分散这些资源的注意力，也阻止了它们开发业务优先级的功能。最初的倾向是扩大运营团队的范围以包括这些 SRE 职责。然而，当我们定义了产品组合中其他产品所需的技术技能和新兴的类似需求时，更清楚地表明，这需要具有运营心态的专业产品工程经验，同时与产品组保持密切联系。

<!-- English original
In addition, current roles did not have the capacity or technical knowledge to take on disparate products with the level of detail necessary to support a healthy experience.
-->

此外，目前的角色没有能力或技术知识来处理不同的产品，这些产品具有支持健康体验所需的详细程度。

<!-- English original
Arming ourselves with these definitions and summary, we scheduled one-on-one meetings with each of the previously identified leaders and walked them through the SRE concepts and fundamentals. This education proved to be key to allowing us to present a business case to fund a team and move forward.<a id="ref-idm45637754358376"></a><a id="ref-idm45637754366808"></a>
-->

用这些定义和总结武装自己，我们安排了与之前确定的每个领导者的一对一会面，并带领他们了解了 SRE 的概念和基础。事实证明，这种教育是允许我们提出商业案例来资助团队并继续前进的关键。<a id="ref-idm45637754358376"></a><a id="ref-idm45637754366808"></a>

<!-- English original
<a id="ref-presenting_the_business_case"></a>
-->

<a id="ref-presenting_the_business_case"></a>

<!-- English original
### Presenting the Business Case
-->

### 介绍业务案例

<!-- English original
<a id="ref-idm45637754361400"></a><a id="ref-idm45637754359880"></a>Because we had spent a few months preparing with stakeholders, we concluded this phase by having a large group meeting during which we summarized the opportunity and presented it as a business case. In that meeting, we presented the following story:
-->

<a id="ref-idm45637754361400"></a><a id="ref-idm45637754359880"></a>因为我们花了几个月的时间与利益相关方做准备，所以我们通过一个大型小组会议结束了这个阶段，在此期间，我们总结了机会并将其作为商业案例进行了介绍。在那次会议上，我们介绍了以下故事：

<!-- English original
- The current challenges/business problem we were facing
- Current effort/costs spent in similar but noncohesive functions
- Description of the approach of incubating SRE function under our technical leadership
- Potential positive impact on operations/reliability
- Proposed timeline and milestones to achieve return on the investment
-->

- 我们面临的当前挑战/业务问题
- 用于类似但非内聚功能的当前努力/成本
- 在我们的技术领导下孵育 SRE 功能的方法的描述
- 对运营/可靠性的潜在积极影响
- 提议的时间表和实现投资回报的里程碑

<!-- English original
<a id="ref-implementing_the_sre_team"></a>
-->

<a id="ref-implementing_the_sre_team"></a>

<!-- English original
### Implementing the SRE Team
-->

### 实施 SRE 团队

<!-- English original
<a id="ref-ch08.html8"></a><a id="ref-ch08.html9"></a>By this point, the business case and the “why” we are doing SRE should be answered. Now comes the “how.” Start with setting goals and staffing the team. Identify the kinds of resources that are doing this kind of work already for the product(s) you’re responsible for, and try to separate them into a distinct group apart from their engineering obligations so that they can now focus on SRE responsibilities.
-->

<a id="ref-ch08.html8"></a><a id="ref-ch08.html9"></a>至此，商业案例和我们正在做的“为什么”应该得到回答。现在是“如何”。从设定目标并为团队配备人员开始。确定已经为您负责的产品进行此类工作的资源类型，并尝试将它们分成一个不同的组，除了他们的工程义务，以便他们现在可以专注于 SRE 责任。

<!-- English original
<a id="ref-setting_goals_and_defining_metrics_of_suc"></a>
-->

<a id="ref-setting_goals_and_defining_metrics_of_suc"></a>

<!-- English original
#### Setting goals and defining metrics of success
-->

#### 设定目标和确定成功的指标

<!-- English original
<a id="ref-idm45637754344664"></a><a id="ref-idm45637754343128"></a><a id="ref-idm45637754342008"></a>Given this will likely be a unique team in the organization, consistent metrics and updates are important to define, measure, and report out to your stakeholders. A good starting point to measure the success of your SRE implementation is Google’s [Four Golden Signals](https://landing.google.com/sre/book/chapters/monitoring-distributed-systems.html#xref_monitoring_golden-signals): traffic (number of requests per minute), errors (number of incidents/errors per day, per product), saturation (number of web workers active), and latency (number of timeouts or page-load duration). Monitoring these can influence an overall product uptime metric.
-->

<a id="ref-idm45637754344664"></a><a id="ref-idm45637754343128"></a><a id="ref-idm45637754342008"></a>鉴于这可能是组织中的一个独特团队，一致的指标和更新对于定义、衡量和报告给您的利益相关方很重要。衡量 SRE 实现成功的一个很好的起点是 Google 的 [四个黄金信号](https://landing.google.com/sre/book/chapters/monitoring-distributed-systems.html#xref_monitoring_golden-signals)：流量（每分钟的请求数）、错误（每天的事件数/错误数）、饱和度（网络工作人员的数量） 活动）和延迟（超时数或页面加载持续时间）。监控这些会影响整个产品的正常运行时间指标。

<!-- English original
<a id="ref-growing_the_team_insource_or_outsourceque"></a>
-->

<a id="ref-growing_the_team_insource_or_outsourceque"></a>

<!-- English original
#### Growing the team: insource or outsource?
-->

#### 成长团队：外包还是外包？

<!-- English original
<a id="ref-idm45637754336392"></a><a id="ref-idm45637754339992"></a><a id="ref-idm45637754334200"></a><a id="ref-idm45637754332824"></a>It could be tempting to hire contractors to focus on your product’s reliability and delivery (this might be the case in your organization already, in fact) to add more global coverage, redundant knowledge, support, and so on. This is a “supporting role” after all, right? Generally speaking, this wouldn’t be prudent.
-->

<a id="ref-idm45637754336392"></a><a id="ref-idm45637754339992"></a><a id="ref-idm45637754334200"></a><a id="ref-idm45637754332824"></a>聘请承包商专注于您的产品的可靠性和交付（实际上可能已经在您的组织中出现这种情况）以添加更多全球覆盖、冗余知识、支持等可能很诱人。毕竟这是一个“支持角色”，对吧？一般来说，这不会是谨慎的。

<!-- English original
Although it might seem expedient and lower risk at first, we found that one of our products became too reliant on contractors for a similar supporting function. One day, the contractor had some internal turnover and it tried to manage knowledge transfer among its staff with a replacement. The contractor’s transition was challenging for us because it was out of our control and the replacement didn’t have the in-depth knowledge that the prior resource had about our products. More important, we realized that <em>we didn’t even</em> have the details to take over the support—our product-specific knowledge had been completely outsourced.
-->

尽管起初它看起来很方便且风险较低，但我们发现我们的一种产品变得过于依赖承包商来获得类似的支持功能。有一天，承包商有一些内部人员流动，并试图通过替代人员管理其员工之间的知识转移。承包商的过渡对我们来说具有挑战性，因为它超出了我们的控制范围，而且更换人员没有深入了解先前的资源对我们的产品的深入了解。更重要的是，我们意识到<em>我们甚至</em>没有细节来接管支持——我们的产品特定知识已经完全外包了。

<!-- English original
When you’re just starting to implement the SRE function, investing in a set of dedicated employees with specific product domain expertise will prove to be invaluable. Contractor turnover, and time for knowledge transfer for production systems are two reasons that using contractors as key members of your team can be challenging in the long term. When you’re just starting out, <em>contractors could add cost and time</em> to have a consistent, reliable SRE function. You want to focus your efforts on building in-house capabilities and expertise, not worrying about managing an outsourcing operation.
-->

当您刚刚开始实施 SRE 功能时，投资一组具有特定产品领域专业知识的专业员工将被证明是无价的。承包商的营业额和生产系统知识转移的时间是使用承包商作为团队关键成员的两个原因，从长远来看可能具有挑战性。当您刚开始时，<em>承包商可以增加成本和时间</em> 以获得一致、可靠的 SRE 功能。您希望将精力集中在建立内部能力和专业知识上，而不是担心管理外包业务。

<!-- English original
Instances for which contractors could work include when you’re looking to scale up the SRE operations, after processes are well documented and you need to add first-level triage for additional capacity.
-->

承包商可以工作的实例包括当您希望扩展 SRE 操作时，在流程得到充分记录后，您需要添加一级分类以获得额外的容量。

<!-- English original
<a id="ref-insourcing_experienced_talent_rotating_en"></a>
-->

<a id="ref-insourcing_experienced_talent_rotating_en"></a>

<!-- English original
#### Insourcing experienced talent: rotating engineering team members
-->

#### 内包经验丰富的人才：轮换工程团队成员

<!-- English original
<a id="ref-idm45637754329928"></a>One attribute of successful SRE team members is that they’re closely tied to the engineering and development process. This kind of experience and in-depth product architecture knowledge makes current engineering team members a great funnel for resources. One way to softly recruit while spreading the SRE mindset throughout the organization is to work with engineering management to <em>rotate engineering team members onto the SRE team</em>. Find a timeframe that works for your organization; two to three months generally works well. You’ll be surprised to find that sometimes resources already exist for doing this work in the product software divisions. When you bring them onto a central team, they become more exposed to the broader product portfolio and will benefit from all of the knowledge sharing.
-->

<a id="ref-idm45637754329928"></a>成功的 SRE 团队成员的一个特点是他们与工程和开发过程密切相关。这种经验和深入的产品架构知识使当前的工程团队成员成为资源的绝佳渠道。在整个组织中传播 SRE 思维方式的同时，软招募的一种方法是与工程管理部门合作<em>将工程团队成员轮换到 SRE 团队</em>。找到适合您组织的时间框架；两到三个月一般效果很好。您会惊讶地发现，有时在产品软件部门完成这项工作的资源已经存在。当您将他们带入中央团队时，他们会更深入地了解更广泛的产品组合，并将从所有知识共享中受益。

<!-- English original
<a id="ref-sre_throughout_the_development_cycle"></a>
-->

<a id="ref-sre_throughout_the_development_cycle"></a>

<!-- English original
#### SRE throughout the development cycle
-->

#### 整个开发周期的 SRE

<!-- English original
<a id="ref-idm45637754328264"></a>After the team is established, it’s important to start engaging with product teams during all parts of the product development life cycle, as described in [Figure 8-4](#ref-responsibilitiescomma_sample_activitiesco). The SRE function will be more effective the earlier you can involve it in each product. Informing and educating engineering, product marketing, and support teams will result in more successful relationships and implementation of the SRE function.
-->

<a id="ref-idm45637754328264"></a>团队建立后，在产品开发生命周期的所有部分开始与产品团队互动非常重要，如[图 8-4](#ref-responsibilitiescomma_sample_activitiesco) 中所述。SRE 功能将越早参与每个产品的有效性。告知和教育工程、产品营销和支持团队将导致更成功的关系和 SRE 功能的实施。

<!-- English original
<a id="ref-responsibilitiescomma_sample_activitiesco"></a>
-->

<a id="ref-responsibilitiescomma_sample_activitiesco"></a>

<!-- English original
![Responsibilities, sample activities, and benefits of engaging SRE at each stage of the product development life cycle](assets/ssre_0804.png)
-->

![在产品开发生命周期的每个阶段参与 SRE 的职责、样本活动和好处](assets/ssre_0804.png)

<!-- English original
<em>Figure 8-4. Responsibilities, sample activities, and benefits of engaging SRE at each stage of the product development life cycle</em>
-->

<em>图 8-4　在产品开发生命周期的每个阶段参与 SRE 的职责、样本活动和好处</em>

<!-- English original
<a id="ref-idm45637754318296"></a>As Matt Klein, software engineer at Lyft, says, “SREs should be embedded into product teams, while not reporting to the product team engineering manager. This allows the SREs to scrum with their team, gain mutual trust, and still have appropriate checks and balances in place such that a real conversation can take place when attempting to weigh reliability versus feature.”<sup><a id="ref-ch08fn1-marker"></a>[1](#ref-ch08fn1)</sup>
-->

<a id="ref-idm45637754318296"></a>正如 Lyft 软件工程师 Matt Klein 所说，“SRE 应该嵌入到产品团队中，而不是向产品团队工程经理报告。这使 SRE 能够与他们的团队一起争吵，获得相互信任，并且仍然可以进行适当的检查和平衡，以便进行真正的对话在尝试权衡可靠性与功能时。”<sup><a id="ref-ch08fn1-marker"></a>[1](#ref-ch08fn1)</sup>

<!-- English original
<a id="ref-defining_the_role_of_supporting_divisions"></a>
-->

<a id="ref-defining_the_role_of_supporting_divisions"></a>

<!-- English original
#### Defining the role of supporting divisions
-->

#### 定义支持部门的作用

<!-- English original
<a id="ref-idm45637754312600"></a>A final component of the successful implementation will be to understand how SRE will leverage, depend on, and enhance existing divisions and functions in the enterprise. Here are some example interactions and relationships to build that could work:
-->

<a id="ref-idm45637754312600"></a>成功实施的最后一个组成部分是了解 SRE 将如何利用、依赖和增强企业中现有的部门和职能。以下是一些可以工作的交互和关系示例：

<!-- English original
- Information technology/central IT/information systems/help desk

  - These groups are likely responsible for infrastructure layers (i.e., network, data centers, corporate security) as well as running enterprise security operations centers and network operation centers. Ensure that you have <em>key points of contacts</em> and responsibilities defined to avoid duplicative effort.
- Product support and services

  - This group will usually have the front line of user-facing support, calls, and defined-incident management processes. Similarly, invest time in introducing the SRE team and its capabilities. Use it when setting up an escalation process and seamless handoff to minimize confusion. This group might also be great for handling customer-facing communications in the middle of incidents. It will be a strong partner in your successful implementation.
- Global operations

  - This group could have centralized dashboards that executives already are attuned to reviewing. Partner with them to incorporate SRE metrics and statistics of the products you’re monitoring into their communications.
-->

- 信息技术/中央 IT/信息系统/帮助台

  - 这些组可能负责基础设施层（即网络、数据中心、企业安全）以及运营企业安全运营中心和网络运营中心。确保您拥有 <em>关键点的联系人</em> 并定义了避免重复工作的职责。
- 产品支持和服务

  - 该组通常具有面向用户的支持、呼叫和定义事件管理流程的第一线。同样，投入时间介绍 SRE 团队及其能力。在设置升级过程和无缝切换时使用它，以最大限度地减少混乱。该组也可能非常适合在事件中处理面向客户的通信。它将成为您成功实施的有力合作伙伴。
- 全球运营

  - 这个小组可以拥有高管已经适应审查的集中仪表板。与他们合作，将您监控的产品的 SRE 指标和统计数据整合到他们的通信中。

<!-- English original
You will constantly be interacting with these kinds of divisions; don’t replicate effort and institutional knowledge. By leveraging these existing resources and functions, you’ll have an opportunity to jumpstart your SRE function. Take the time to understand these capabilities and look for the intersection points.<a id="ref-idm45637754299480"></a><a id="ref-idm45637754295688"></a>
-->

您将不断与这些部门互动；不要复制努力和机构知识。通过利用这些现有资源和功能，您将有机会启动您的 SRE 功能。花时间了解这些能力并寻找交叉点。<a id="ref-idm45637754299480"></a><a id="ref-idm45637754295688"></a>

<!-- English original
<a id="ref-lessons_learned"></a>
-->

<a id="ref-lessons_learned"></a>

<!-- English original
### Lessons Learned
-->

### 经验教训

<!-- English original
<a id="ref-idm45637754301672"></a>Following are some lessons we learned during our process of introducing SRE into our organization:
-->

<a id="ref-idm45637754301672"></a>以下是我们在将 SRE 引入我们的组织过程中学到的一些经验教训：

<!-- English original
**Challenge the status quo**
-->

**挑战现状**

<!-- English original
It might not be immediately apparent that SRE is the right answer for your organization. Don’t be afraid to introduce SRE as a methodology to tackle the problems you’re facing. The unique blend that combines engineering, operations, IT, and support skills into a cohesive offering for next-generation products can be complex to communicate. We were fortunate to engage with leadership that had a forward-looking mindset that embraced new models of product delivery. Don’t be complacent and try to slot SRE responsibilities across existing functions—use industry examples and continue to make your case.
-->

SRE 可能不会立即为您的组织提供正确的答案。不要害怕将 SRE 作为解决您面临的问题的方法。将工程、运营、IT 和支持技能结合到下一代产品的凝聚力产品中的独特组合可能是复杂的沟通。我们很幸运能够与具有前瞻性思维的领导层接触，采用新的产品交付模式。不要自满，并尝试在现有功能中分配 SRE 职责——使用行业示例并继续为您提供案例。

<!-- English original
**Invest time in understanding your organizational structures**
-->

**投入时间了解您的组织结构**

<!-- English original
Whether you’re in a small division or sit next to the CIO, take a moment to place yourself in leadership’s shoes and define where you believe an SRE function would fit. If it’s not immediately apparent, work with leadership to introduce the concept as described. Change is possible; after you align executive support and prove the business case, you should have the green light to incubate an SRE group. In addition, network with key leadership roles. You will need their support to introduce SRE.
-->

无论您是在小部门还是坐在 CIO 旁边，都要花点时间将自己置于领导层，并确定您认为 SRE 功能适合的地方。如果不是立即显而易见的，请与领导层合作引入所描述的概念。改变是可能的；在您调整高管支持并证明商业案例后，您应该有绿灯孵化 SRE 集团。此外，具有关键领导角色的网络。您将需要他们的支持来介绍 SRE。

<!-- English original
**Frame the SRE introduction around a business case structure**
-->

**围绕业务案例结构构建 SRE 介绍**

<!-- English original
The business case will resonate with executives and provide a natural approach to the conversation with the organization’s leadership. It imperative for you to have the technical knowledge to support why SRE is what your organization needs, but distilling into a business case can be effective.
-->

商业案例将引起高管的共鸣，并为与组织领导层的对话提供一种自然的方法。您必须具备技术知识来支持 SRE 是您的组织需要的原因，但提炼到业务案例中可能是有效的。

<!-- English original
**Setting boundaries and focus**
-->

**设定界限和焦点**

<!-- English original
After you’ve established your group, it’s imperative to set limits of what your group can deliver. Start small and focus on the reliability of a few production systems. After you’re successful, you can scale and build a shared center of excellence. We were thought of as the “new kid on the block,” and different groups came to us asking for assistance in improving the reliability of their systems. It was tempting to add more products to our scope; however, we realized that we needed to focus on our original set of priorities first. After you have a good infrastructure and proven set of processes in place, the next natural step will be to scale up and add more products to the SRE group’s responsibilities.
-->

在您建立团队后，必须限制您的团队可以交付的内容。从小处着手，专注于一些生产系统的可靠性。成功后，您可以扩展并建立一个共享的卓越中心。我们被认为是“街区里的新手”，不同的团体来找我们寻求帮助，以提高他们系统的可靠性。将更多产品添加到我们的范围很诱人；然而，我们意识到我们需要首先关注我们最初的优先事项。在您拥有良好的基础设施和经过验证的流程后，下一步将是扩大规模并将更多产品添加到 SRE 集团的职责中。

<!-- English original
<a id="ref-sample_implementation_roadmap"></a>
-->

<a id="ref-sample_implementation_roadmap"></a>

<!-- English original
### Sample Implementation Roadmap
-->

### 实施路线图示例

<!-- English original
<a id="ref-idm45637754282648"></a>After you have established and funded your team, here are some sample activities for starting with a single product:
-->

<a id="ref-idm45637754282648"></a>在您建立和资助您的团队后，以下是从单一产品开始的一些示例活动：

<!-- English original
- Quarter 1

  - Plan overall dashboard
  - Decide on availability monitoring and error monitoring tools
  - Decide on incident management tools
  - Decide on customer-facing status site
  - Identify on-call rotation plan
  - Reduce noise from any existing monitoring tools in place (N/A if no monitoring currently in place)
  - Define the SLOs that you want to monitor
  - Investigate Continuous Improvement/Continuous Deployment tools
  - Implement 12×5 on-call rotation
- Quarter 2

  - Build/go live with dashboard
  - Implement availability monitoring tool in production environments
  - Implement 18×5 on-call rotation
  - Standardize environments configurations
  - Autodeploy to environments
  - Self-service deploy of production systems via user interface
  - Implement error monitoring across all environments
  - Monitor and manage error budgets—coordinate with product marketing teams
  - Integrate customer-facing status site to monitoring and internal chat (Slack, Stride, etc.)
- Quarter 3

  - Conduct Disaster Recovery/Business Continuity Planning test (make sure to document and test Recovery Time Objectives and Recovery Point Objectives)
  - Experiment with container management and container orchestration (as products become more complex with microservices, containers will be important to understand as a delivery vehicle)
  - Research technologies and prepare for microservice deployments by piloting test application deployments
  - Confirm the environment has met resiliency and high-availability goals for key infrastructure components
  - Formalize sign-off in product development life cycle process as described in [Figure 8-4](#ref-responsibilitiescomma_sample_activitiesco)
- Quarter 4

  - Investigate and test tools for predictive analytics from logging analysis
  - Implement 24/7 on-call rotation
-->

- 第一季度

  - 计划整体仪表板
  - 决定可用性监控和错误监控工具
  - 决定事件管理工具
  - 决定面向客户的状态站点
  - 确定值班轮换计划
  - 减少现有监测工具的噪音（如果目前没有监测，不适用）
  - 定义要监控的 SLO
  - 调查持续改进/持续部署工具
  - 实现 12×5 呼叫旋转
- 第二季度

  - 使用仪表板构建/上线
  - 在生产环境中实施可用性监控工具
  - 实现 18×5 呼叫旋转
  - 标准化环境配置
  - 自动部署到环境
  - 通过用户界面自助部署生产系统
  - 在所有环境中实现错误监控
  - 监控和管理错误预算 - 与产品营销团队协调
  - 将面向客户的状态站点集成到监控和内部聊天（Slack、Stride 等）
- 第三季度

  - 进行灾难恢复/业务连续性规划测试（确保记录和测试恢复时间目标和恢复点目标）
  - 尝试容器管理和容器编排（随着微服务的产品变得越来越复杂，容器作为一个交付工具将变得很重要）
  - 通过试点测试应用程序部署研究技术并为微服务部署做准备
  - 确认环境已满足关键基础设施组件的弹性和高可用性目标
  - 在[图 8-4 中描述的产品开发生命周期过程中正式签署](#ref-responsibilitiescomma_sample_activitiesco)
- 第四季度

  - 调查和测试来自日志分析的预测分析工具
  - 实现 24/7 呼叫旋转

<!-- English original
<a id="ref-closing_thoughts-id00004"></a>
-->

<a id="ref-closing_thoughts-id00004"></a>

<!-- English original
## Closing Thoughts
-->

## 结束思想

<!-- English original
Good luck on introducing SRE into your enterprise. SRE has an exciting future in small and large organizations alike<a id="ref-idm45637754262104"></a>.<a id="ref-idm45637754261144"></a><a id="ref-idm45637754259224"></a><a id="ref-idm45637754257944"></a>
-->

祝您将 SRE 引入您的企业好运。SRE 在大小组织中都有令人兴奋的未来<a id="ref-idm45637754262104"></a>。<a id="ref-idm45637754261144"></a><a id="ref-idm45637754259224"></a><a id="ref-idm45637754257944"></a>

<!-- English original
<a id="ref-further_reading_ch08"></a>
-->

<a id="ref-further_reading_ch08"></a>

<!-- English original
## Further Reading
-->

## 延伸阅读

<!-- English original
1. <em>Accelerate: The Science of Lean Software and DevOps: Building and Scaling High Performing Technology Organizations</em>, by Nicole Forsgren, Jez Humble, and Gene Kim (IT Revolution Press, 2018)
2. <em>Increment On-Call</em>
3. <em>Starting and Scaling DevOps in the Enterprise</em>, by Gary Gruver (BookBaby, 2016)
4. Ideas on metrics
5. [Skill sets for successful SRE team members](https://www.atlassian.com/it-unplugged/devops/site-reliability-engineering-sre)
6. [Templates for incident management](https://response.pagerduty.com)
-->

1. <em>加速：精益软件和 DevOps 的科学：建立和扩展高绩效技术组织</em>，作者 Nicole Forsgren、Jez Humble 和 Gene Kim（IT 革命出版社，2018 年）
2. <em>增量值班</em>
3. <em>Gary Gruver 在企业中启动和扩展 DevOps</em>（Bookbaby，2016）
4. 关于指标的想法
5. [成功的 SRE 团队成员的技能组合](https://www.atlassian.com/it-unplugged/devops/site-reliability-engineering-sre)
6. [事件管理模板](https://response.pagerduty.com)

<!-- English original
<a id="ref-idm45637754254856"></a>
-->

<a id="ref-idm45637754254856"></a>

<!-- English original
## Contributor Bio
-->

## 贡献者经历

<!-- English original
Sriram Gollapalli has spent over 15 years designing, developing, and implementing enterprise SaaS product and solutions. He was the cofounder and COO/CTO of iLab Solutions, an enterprise SaaS focused on the healthcare market that Agilent acquired in the summer of 2016. Prior to that, he spent several years as a consultant at Deloitte Consulting focusing on strategic technology enterprise solutions and at Intel as a system engineer. Sriram has a B.S. in Computer Science and masters in information systems management from Carnegie Mellon University.
-->

Sriram Gollapalli 在设计、开发和实施企业 SaaS 产品和解决方案方面花费了 15 年的时间。他是 iLab Solutions 的联合创始人和首席运营官/首席技术官，一家 SaaS 专注于安捷伦在 2016 年夏天收购的医疗保健市场。在此之前，他在德勤咨询公司担任了几年的顾问，专注于战略技术企业解决方案和英特尔系统工程师。斯里拉姆有一个学士学位卡内基梅隆大学计算机科学和信息系统管理硕士学位。

<!-- English original
## Notes
-->

## 注释

<!-- English original
<a id="ref-ch08fn1"></a><sup>[1](#ref-ch08fn1-marker)</sup> Matt Klein, [“The human scalability of DevOps”](https://medium.com/@mattklein123/the-human-scalability-of-devops-e36c37d3db6a).
-->

<a id="ref-ch08fn1"></a><sup>[1](#ref-ch08fn1-marker)</sup> Matt Klein，[“DevOps 的人类可扩展性”](https://medium.com/@mattklein123/the-human-scalability-of-devops-e36c37d3db6a)。
