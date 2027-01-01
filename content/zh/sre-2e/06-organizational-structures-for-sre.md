{
  "title": "第 6 章　SRE 的组织结构",
  "heading": "第 6 章　SRE 的组织结构",
  "weight": 15,
  "translationKey": "sre-2e/06-organizational-structures-for-sre",
  "original": false,
  "math": false,
  "previous": "05-sre-hiring-training-and-career-management",
  "following": "07-sre-engagement-models"
}

> **机器翻译**：本页为机器翻译初稿，部分内容已校订。 [参与人工审校](https://github.com/YAPDS/sre_guide/issues/15)

<!-- English original
# Chapter 6. Organizational Structures for SRE
-->


<!-- English original
<a id="ref-ch06"></a>
-->

<a id="ref-ch06"></a>

<!-- English original
*By Brian Kudzia, Christof Leng, Derek Remund, Mahesh Chellappa, Roman Seibel, and Vartika Agarwal<br> with Carmela Quinito*
-->

*作者：Brian Kudzia、Christof Leng、Derek Remund、Mahesh Chellappa、Roman Seibel、Vartika Agarwal<br>协作者：Carmela Quinito*

<!-- English original
Site Reliability Engineering is not only a methodology, mindset, or role—fundamentally, it’s an organizational construct. Organizational structures that support this construct are important because:

- Site Reliability Engineers do not exist in isolation. To thrive, they need a team around them, and those teams need to be embedded in a broader organizational context to be sustainable and mature.
- SRE is a specialization that is dedicated to building unique expertise in reliable systems. It is not a set of skills that every software engineer is expected to master at the same level as a full-time SRE. However, it does make sense for every software engineer to have a basic understanding of operations—the DevOps philosophy is complementary to SRE in that regard.<sup><a id="ref-id1386-marker"></a>[1](#ref-id1386)</sup>
-->

站点可靠性工程 不仅仅是一种方法、心态或角色，支持这一结构的组织结构很重要，因为：

- 站点可靠性工程师 不存在孤立状态。为了繁荣，他们需要一支团队围绕他们，这些团队需要嵌入更广泛的组织背景，才能持续和成熟。
- SRE 是一个专门致力于在可靠系统中建立独特的专业知识的专业。并不是每个软件工程师都期望在与全职相同的水平上掌握的一套技能 SRE。然而，每个软件工程师对操作有一个基本的理解——即 DevOps 哲学是对 SRE 在这方面。<sup><a id="ref-id1386-marker"></a>[1](#ref-id1386)</sup>

<!-- English original
The design of an SRE organization needs to adapt to the requirements of the broader organizational context. That said, organizations can pick from and build upon a set of organizational building blocks and best practices for tracking maturity and performance to create their own successful SRE function.
-->

SRE 组织的设计需要适应更广泛的组织背景的要求。尽管如此，各组织可以借鉴和借鉴一套组织组成部分和最佳做法，跟踪成熟程度和业绩，以创建自己的成功功能 SRE。

<!-- English original
In this chapter, we explore the trade-offs of centralized versus decentralized SRE functions, the design and operation of SRE teams, and how to track the maturity of your SRE practice.
-->

在本章中，我们探索集中制与分散制 SRE 功能的权衡，SRE 团队的设计和运作，以及如何跟踪你 SRE 实践的成熟度。

<!-- English original
<a id="sec-1"></a>
-->

<a id="sec-1"></a>

<!-- English original
## Organizational Structures That Support SRE
-->

## 支持 SRE 的组织结构

<!-- English original
An SRE team’s practical success is heavily influenced by how lines of control and communication are laid out. Like most discussions of organizational structures, we begin this chapter by referencing Conway’s law:<sup><a id="ref-id1387-marker"></a>[2](#ref-id1387)</sup>

> Organizations which design systems (in the broad sense used here) are constrained to produce designs which are copies of the communication structures of these organizations.
-->

An SRE 团队的实际成功受到如何划分控制线和沟通线的很大影响。与大部分关于组织结构的讨论一样，我们首先引用 Conway 的法律：<sup><a id="ref-id1387-marker"></a>[2](#ref-id1387)</sup>

> 设计系统（广义上此处使用）的组织不得不制作这些组织的通讯结构复制件。

<!-- English original
Conway’s law recognizes that the social pathways between roles and teams are reflected in the products they produce and support. This scenario is certainly of concern during the initial design and implementation of a product, but it also can produce echoes long into its lifecycle. Standing up an SRE practice is a multiyear endeavor, and your decisions about organizational structure matter: once an approach has been established, it can be difficult to change direction, and you can’t expect reality to quickly realign.
-->

Conway 的法律承认，角色和团队之间的社会途径体现在他们生产和支持的产品中。这种情景在产品的初步设计和实施过程中当然引起关注，但也会在其生命周期中产生长的回声。站立 SRE 实践是多年的努力，你关于组织结构的决定是一件大事：一旦确立了一种方法，就可能很难改变方向，而你无法期望现实会迅速调整。

<!-- English original
<a id="sec-2"></a>
-->

<a id="sec-2"></a>

<!-- English original
### Centralization Versus Decentralization
-->

### 集中式与分散式组织

<!-- English original
As with nearly any<a id="ref-orgs_cendecen"></a><a id="ref-cenorg"></a><a id="ref-decenorg"></a> function, you can organize SREs in a centralized or decentralized fashion. Many organizational decisions affect the way SREs deliver services, but deciding between centralization and decentralization is often one of the earliest made and one of the most impactful. Each approach has its own advantages and disadvantages, and inevitably most organizations’ SRE implementations fall somewhere on the continuum between centralization and decentralization, to provide a careful balance among those factors. For example, SRE at Google is a centralized organization but leverages a number of mechanisms to also gain advantages akin to a decentralized approach (see [“Hybrid Approaches”](#ref-ch06_hybrid_approaches)).
-->

如同几乎所有<a id="ref-orgs_cendecen"></a><a id="ref-cenorg"></a><a id="ref-decenorg"></a>功能一样，你可以集中或分散组织 SRE。许多组织决定影响着提供服务的方式 SRE，但在集中化和权力下放之间作出决定，往往是最早作出的，也是影响最大的决定之一。每一种方法都有其自己的利弊，而且不可避免地大多数组织 SRE 的执行都落在集中与权力下放之间的连续点上，以便在这些因素之间提供谨慎的平衡。例如，SRE at Google 是一个集中的组织，但利用一些机制也获得类似于分散化方法的优势（见[“混合方法”](#ref-ch06_hybrid_approaches) ）。

<!-- English original
In a centralized model, SREs operate from a single-team hierarchy and are responsible for the reliability and operational health of a wide range of services and systems across the enterprise (or the particular subset of the enterprise in which SRE is being rolled out). They all report to the same leaders (e.g., the VP of SRE). In low-trust or high-control organizations (those that demand strict adherence to defined standards and processes with little latitude for uncontrolled innovation), a centralized model tends to be a natural starting point, because the higher-level leadership may not trust the individual suborganizations to align and ultimately deliver. If the impetus and will to create an SRE function are not sufficiently widespread, a central function may be the only viable way to get it off the ground initially. In this early model, it is common for the scope to cover a limited set of services, perhaps as a test or proof of concept.
-->

在集中式模式中，SRE 从单一团队等级运行，负责企业内部广泛系列服务和系统（或正在推出 SRE 的特定企业子集）的可靠性和运行健康。他们都向同样的领导人报告（例如 SRE 的 VP）。在低信任或高控制组织（那些要求严格遵守既定标准和流程，而无控制创新的余地很小的组织）中，集中模式往往是一个自然的起点，因为高层领导可能不相信个别子组织来调整并最终交付。如果创造 SRE 功能的动力和意志不够广泛，一个中心功能可能是最初将其从地面上清除出来的唯一可行方法。在这个早期的模型中，范围通常包括有限的一套服务，也许作为概念的检验或证明。

<!-- English original
Decentralized models involve SRE teams operating with a high degree of independence, in alignment with the applications they support. Each team acts within its assigned product organization and may be fully funded and populated by that group. This approach naturally aligns them with their product development partners and can result in improved reliability of each team’s specific product. However, it can be difficult or even scary for low-trust or early-stage organizations to adopt. Leaders who have been charged with reliability improvement in such environments may be uncomfortable giving independent SRE teams the agency to define standards and build tools, and communication channels and organizational structures are often set up to discourage innovation, favoring tight centralized control. In a distributed model, the teams hiring and training SREs have a high degree of autonomy to change or even eliminate the role, while in a centralized model they may feel those occupying the role are inherently outsiders. What’s more, trust is bidirectional: low-trust organizations lack the top-down trust that enables decentralized teams to succeed, while those teams lack bottom-up trust in the broader organization and therefore prefer to act independently and retain as much local control as possible.
-->

分散模式涉及 SRE 团队在运作上具有高度的独立性，与他们所支持的应用一致。每个团队在其指定的产品组织内行事，可以由该团队提供全部资金和人员。这种做法自然使它们与产品发展伙伴保持一致，并可以提高每个团队具体产品的可靠性。然而，低信任或早期组织采用这种做法可能很困难，甚至令人害怕。负责在这样的环境下改善可靠性的领导人可能会感到不舒服，让独立 SRE 团队来定义标准和建立工具，而沟通渠道和组织结构往往是为了劝阻创新，倾向于严格的集中控制。在分布式模式中，团队雇佣和培训 SRE 在改变甚至取消角色方面拥有高度的自主权，而在集中式模式中，他们可能觉得占据角色的人是内在的外人。更何况，信任是双向的：低信任组织缺乏自上而下的信任，无法使分散的团队成功，而这些团队则缺乏对更广泛的组织自下而上的信任，因此更倾向于独立行动，并尽可能地保留当地控制。

<!-- English original
Perhaps the key advantage of a centralized approach is the ability to concentrate expertise and maintain consistency. While exact technical skill sets may vary from SRE to SRE—often desirably so—mastery of SRE principles such as risk analysis, design thinking, reliability measurement, and blamelessness (see [“Blamelessness and blame awareness”](04-The-Cultural-Context-of-SRE.md#ref-ch04_blamelessness_and_blame_awareness)) is critical to a well-functioning and sustainable SRE practice. Centralized teams can more easily ensure that all SREs are operating from this baseline, and as the state of the art evolves, they can promote consistency in approach across the group. A centralized approach also guards against fragmentation of perspectives; rather than several different teams each with its own ideas about how to build and run reliable systems, a (theoretically) unbiased perspective on reliability concerns can apply across product teams. This unified perspective then makes it easier to organize central efforts such as SRE onboarding and enablement, production health checks, and unified tooling.
-->

也许集中办法的主要优点是能够集中专门知识和保持一致性。虽然精确的成套技术技能可能从 SRE 到 SRE——通常希望如此——掌握 SRE 项原则，如风险分析、设计思维、可靠性衡量和无责（见[“无耻和责怪意识”](04-the-cultural-context-of-sre.md#ref-ch04_blamelessness_and_blame_awareness)），对于运作良好和可持续的 SRE 做法至关重要。集中式队伍可以更容易地确保所有 SRE 从这个基线运行，随着最新技术的发展，他们可以促进整个团体的方法的一致性。集中的办法也防止观点的分散；而不是由几个不同的团队各自提出如何建立和运行可靠系统的想法，而（理论上）对可靠性关切的无偏见的观点可以适用于产品团队。这样统一的观点就更容易组织中央的努力，例如 SRE 登机和赋能，生产健康检查，以及统一的工具。

<!-- English original
Decentralized models seek to accomplish the same goals, but with deeper integration and context and faster feedback loops. Organizationally colocating SREs with the developers and product professionals they support fosters a shared perspective of the service, often reflected in unified project backlogs and an increased sense of ownership. Reduced bottlenecks may improve iteration timelines, and the tight coupling of SREs with application teams can make them strong advocates for the technical and operational needs of the services under their purview. In a centralized model, there can be latency to iteration, both when SREs need to onboard to a service and when services have unique requirements that require <a id="ref-id1388"></a>special attention.
-->

分散化模式力求实现相同的目标，但需要更深入的整合和背景，并加快反馈循环。与它们支持的开发者和产品专业人员在组织上配合 SRE，促进了服务的共同视角，常常体现在项目的统一积压和主人翁感的增强上。减少瓶颈可能会改善迭代时间，SRE 与应用团队的紧密结合，可以使它们强烈倡导其权限范围内的服务的技术和业务需求。在集中模式中，既当 SRE 需要登机某服务时，又当服务有需要<a id="ref-id1388"></a>特别关注的独特要求时，重复也可以有延迟。

<!-- English original
<a id="sec-3"></a>
-->

<a id="sec-3"></a>

<!-- English original
#### Context and expertise
-->

#### 背景知识与专业能力

<!-- English original
Building and running <a id="ref-id1391"></a>systems at scale is complex and context-dependent work. As the world of production becomes more platform-oriented, SREs may become increasingly focused on the things that make their services unique. Locating SREs more closely to the services they support makes that context easier to obtain and maintain, as they are immersed day-to-day in the reality of the lifecycles of those systems.

> **Warning**
>
> SREs that are strongly centralized should take care to avoid a traditional “IT services” mindset, where interactions are transactional and the focus becomes simply maintaining a steady state rather than advancing the quality of the product.
-->

建设和运行<a id="ref-id1391"></a>系统规模复杂，依环境而定。随着生产世界的平台导向性增强，SRE 可能会越来越关注那些使其服务独特性的东西。更贴近于它们所支持的服务 SRE，使得这种环境更容易获得和维护，因为它们每天都浸入这些系统生命周期的现实之中。

> **警告**
>
> SRE 高度集中的应注意避免传统的“IT 服务”思维，即互动是交易性的，重点只是保持稳定状态，而不是提高产品的质量。

<!-- English original
Simultaneously, SREs must ensure they are increasing their impact by generalizing the solutions they create for their services, working across their community of practice so that improvements to areas such as observability, production readiness, and toil management benefit the full array of products. Ultimately, such solutions may become part of a standard production platform.
-->

同时，SRE 必须确保它们通过概括它们为服务创造的解决办法，在它们的实际社区中开展工作，从而改进诸如可观测性、生产准备状态和琐务管理等领域，使各种产品受益，从而增加它们的影响。最终，这种解决办法可能成为标准生产平台的一部分。

<!-- English original
The distribution of expertise among individuals can weigh heavily toward centralization in nascent SRE organizations. Simple numbers in terms of personnel and their skills may force the centralization of some reliability functions, but this can pay dividends as well. SREs need each other, and the more colocated they are organizationally, the less friction there tends to be for knowledge transfer, individual upskilling, and cross-pollination of approaches to problem solving, risk mitigation, and incident response. As the organization scales, the centralized function can continue to optimize by rebalancing teams as required while also seeding new teams with experienced SREs.
-->

个人之间专门知识的分布可以在很大程度上促进新生组织的集中化 SRE。人员及其技能方面的简单数字可能迫使一些可靠性功能集中，但这也可以产生红利。SRE 彼此需要，而且它们越是合用同一地点，那么在知识转让、个人技能提高和交叉保值方面往往会越少发生摩擦，从而解决问题、减轻风险和事件响应。随着组织规模的扩大，集中式功能可以继续通过按需要重新平衡团队来优化，同时为经验丰富的新团队播种 SRE。

<!-- English original
A strong social culture of psychological safety and blamelessness (see [“Psychological safety”](04-The-Cultural-Context-of-SRE.md#ref-ch04_psychological_safety)) coupled with an engineering culture dedicated to improving systems and unlocking velocity can counteract some of the negative pressures of centralization (discomfort with loss of local control, resistance to outside mandates, and so forth), and that culture may be easier to establish and maintain with a more centralized organization. Culture (see [Chapter 4](04-The-Cultural-Context-of-SRE.md#ref-ch04)) is ultimately what teams fall back on during tough situations, and centralized SRE groups often have a depth of support that makes deviation from those tenets less likely and more quickly corrected.
-->

强大的社会心理安全感和无责文化（见[“心理安全感”](04-the-cultural-context-of-sre.md#ref-ch04_psychological_safety)），加上致力于改进系统并解锁速度的工程文化，可以抵消中央集权的一些负面压力（不适于失去地方控制）。，对外部任务的抵制，等） ） 的） 的" 评议"。，文化可能更容易建立和保持，而组织则更集中。文化（见[第 4 章](04-the-cultural-context-of-sre.md#ref-ch04)）最终是团队在艰难的情况下重新陷入困境，集中 SRE 团体往往有深度的支持，使得偏离这些原则的可能性降低，并且更快地改正。

<!-- English original
<a id="sec-4"></a>
-->

<a id="sec-4"></a>

<!-- English original
#### Ownership
-->

#### 责任归属

<!-- English original
In the best-case scenario, the <a id="ref-orgs_cendecen_ownrshp"></a>high-context focus of a decentralized approach leads to a strong sense of ownership in SREs. SREs defend the reliability targets of their products, which can engender a sense of camaraderie with the product development team. This is not to say that centralized SREs don’t care about their services, but ownership is more natural when the scope is narrower and the partnership with developers is closer.
-->

在最佳情况下，<a id="ref-orgs_cendecen_ownrshp"></a> 分散式方法的高文本焦点导致 SRE 强烈的主人翁感。SRE 捍卫其产品的可靠性目标，这可以产生与产品开发团队的友情感。这并不是说集中 SRE 并不关心他们的服务，但当范围狭窄，

<!-- English original
When capturing the ownership gains of decentralization, be careful not to return to an old-school “us-versus-them” mentality. While SREs are dedicated to their individual services, those services are likely intertwined with others, and the entire service chain and product portfolio are important to the business. Cross-team events and exercises, unified onboarding and training, and a well-defined SRE role can all help keep the teams happy ([Chapter 5](05-SRE-Hiring-Training-and-Career-Management.md#ref-ch05) covers <a id="ref-id1392"></a>this in more detail).
-->

在掌握权力下放的自主权成果时，要小心不要回到老式的“我们与他们”心态。SRE 虽然致力于他们个人的服务，但这些服务可能与其他服务相互交织，整个服务链和产品组合对企业很重要。跨团队的活动和练习，统一登上并训练，以及一个定义明确的 SRE 角色，都能够帮助各团队保持快乐（[第 5 章](05-sre-hiring-training-and-career-management.md#ref-ch05)更详细地覆盖<a id="ref-id1392"></a>）。

<!-- English original
<a id="sec-5"></a>
-->

<a id="sec-5"></a>

<!-- English original
#### Career path
-->

#### 职业发展路径

<!-- English original
As technical <a id="ref-id1393"></a><a id="ref-id1394"></a>professionals move upward in their careers as individual contributors, they often tend to become more specialized. This tendency can lead to rewards initially, but ultimately may result in pigeonholing and stagnation of development. SREs are as prone to this stagnation as any other role, and clarity of career path can encourage them to focus more on doing great engineering than on managing their growth. Centralized teams make it easier to establish consistent pathways for growth, although if individuals do stagnate, fewer alternatives exist without leaving the company (see the discussion of internal mobility in [“Collaboration”](#ref-ch06_collaboration)). Neither approach has a definitive advantage, but pay attention to aligning day-to-day work with the things that engineers find satisfying and growth-promoting.
-->

由于技术<a id="ref-id1393"></a> <a id="ref-id1394"></a>专业人员作为个人贡献者的职业向上发展，他们往往会更加专业化。这一趋势最初可能导致奖励，但最终可能导致发展停滞。SRE 与任何其他角色一样容易陷入这种停滞状态，清晰的职业道路可以鼓励他们更注重做伟大的工程，而不是管理自己的成长。集中化的团队使得建立一致的增长途径变得更容易，虽然如果个人确实停滞不前，那么没有离开公司就存在的替代方案较少（见关于内部流动性的讨论在[“协作”](#ref-ch06_collaboration)中）。这两种方法都具有明确优势，但注意日常工作与工程师发现的满足和促进增长的东西相协调。

<!-- English original
<a id="sec-6"></a>
-->

<a id="sec-6"></a>

<!-- English original
#### Economies of scale
-->

#### 规模经济

<!-- English original
Any transformation <a id="ref-id1395"></a>effort inevitably must address questions of cost; indeed, many begin for the purpose of controlling cost of service. A naive examination of SRE may consider it a high-cost approach to providing a service, as it uses very skilled labor. But once economies of scale and improvements to reliability are taken into account, it can be a very cost-effective approach. Presuming you’ve chosen an SRE model, decisions about implementation then have further impacts on the economics of reliability.
-->

任何转变<a id="ref-id1395"></a>的努力都不可避免地必须解决成本问题；事实上，许多改革都是为了控制服务成本而开始的。对 SRE 的天真检查可能认为它是提供某项服务的成本高昂的方法，因为它使用非常熟练的劳动力。但是，一旦考虑到规模经济和可靠性的提高，它就可能是一种非常具有成本效益的办法。假设你选择了 SRE 模型，执行决定对可靠性经济学有进一步的影响。

<!-- English original
Engineering work is, of course, one of the primary costs of providing reliability. Centralized teams can more easily avoid duplication of effort by more directly controlling tool proliferation and process consistency, but they must take care not to stifle innovation or create organizational overhead. Often, the best ideas for new approaches come from individual services meeting their own needs, the results of which can then be generalized to other teams and services.
-->

当然，工程工作是提供可靠性的主要成本之一。集中的团队可以更直接地控制工具扩散和流程一致性，从而更容易避免工作重复，但它们必须注意不要扼杀创新或创造组织间接费用。新方法的最佳想法往往来自满足自身需要的个别服务，其结果可以推广到其他团队和服务机构。

<!-- English original
Some personnel efficiencies may also exist with centralized groups, as roles such as program management can be shared, and fungibility of SREs may make it easier to shift effort between services as their needs change. However, the most efficient model on paper is not always the most efficient in practice, as an overfocus on efficiencies can lead to operational overload (see [“Situational Awareness”](01-Introduction-Modeling-What-We-Do-and-Why.md#ref-ch01_situational_awareness)) and lower reliability across products. Toil <a id="ref-id1396"></a><a id="ref-id1397"></a>management (see [“Effective Strategies for Addressing Toil”](13-Automation-and-Tooling.md#ref-ch13_effective_strategies_for_addressing_toil)) becomes ever more important in these cases.
-->

中央集权团体也可能存在一些人事效率，因为可以分享程序管理等角色，可互换性 SRE 可能随着服务需求的变化而更容易在服务之间转移努力。然而，纸面上最有效的模型并不总是实际中最有效的，因为过于注重效率会导致业务超载（见[“了解情况”](01-introduction-modeling-what-we-do-and-why.md#ref-ch01_situational_awareness)），降低产品之间的可靠性。琐务 <a id="ref-id1396"></a> <a id="ref-id1397"></a> 管理（见[“解决的有效战略琐务”](13-automation-and-tooling.md#ref-ch13_effective_strategies_for_addressing_toil)）在这些案例中变得日益重要。

<!-- English original
<a id="ref-ch06_hybrid_approaches"></a>
-->

<a id="ref-ch06_hybrid_approaches"></a>

<!-- English original
<a id="sec-7"></a>
-->

<a id="sec-7"></a>

<!-- English original
### Hybrid Approaches
-->

### 混合模式

<!-- English original
Even when a set point is carefully<a id="ref-orgs_cendecen_hybrid"></a> chosen along the continuum between centralized and decentralized, drift will inevitably occur. This drift is desirable to a point, as smart teams will adjust their ways of working to be more efficient and productive. However, you should avoid extreme adjustments, which can result in “shadow SRE,” along the lines of ad hoc IT functions that often pop up in dysfunctional organizations.<sup><a id="ref-id1398-marker"></a>[3](#ref-id1398)</sup>
-->

即使一个设定点被仔细选择<a id="ref-orgs_cendecen_hybrid"></a>，沿着集中和分散之间的连续体，漂移也不可避免地会发生。这种漂移是可取的，因为聪明的团队会调整自己的工作方式，以提高效率和生产力。然而，你应该避免极端的调整，这会导致“影子 SRE，”与通常在功能失调的组织中出现的特别 IT 功能相似。<sup><a id="ref-id1398-marker"></a>[3](#ref-id1398)</sup>

<!-- English original
Several strategies exist for establishing a starting point as a happy middle ground to minimize drift. Some examples include:
-->

有若干战略将起点确定为尽可能减少漂移的幸福中间点。举例如下：

<!-- English original
**Maintaining a purposeful community of practice**
-->

**维持有目的的实践社区**

<!-- English original
A strong community of practice (CoP) among practitioner SREs can provide many of the benefits of strong centralization, but it does require advocacy and resources to maintain. A CoP can provide continuing education, internal events, minimum practice standards, and similar coordinating efforts even in more decentralized settings. It’s usually led by a selection of practitioners and leaders, with a mandate to involve SREs and related roles at all levels. Contribution to the CoP should be encouraged as impactful work.
-->

实践者中强大的实践群体 SRE 可以提供强大的集中化的许多好处，但确实需要宣传和资源来维持。欧委会可以提供继续教育、内部活动、最低实践标准，以及类似的协调努力，甚至在更分散的环境中也是如此。通常由一些从业者和领导者领导，任务是让 SRE 和各级的相关角色参与。应鼓励将协助缔约方会议作为有影响的工作。

<!-- English original
**Establishing clear engagement models**
-->

**建立明确的接触模式**

<!-- English original
Centralized SRE groups can provide more effective and higher-context support to their associated products through engagement models that define clear inputs, outputs, time frames, and other expectations (see [Chapter 7](07-SRE-Engagement-Models.md#ref-ch07)). Standardizing these models shortens the adoption cycle and leads to higher-quality delivery, as SREs and product teams have less negotiation to perform and can focus more on context and quality.
-->

集中化 SRE 团体可以通过界定明确投入、产出、时限和其他期望的接触模式，为其相关产品提供更有效和更高质量的支持（见[第 7 章](07-sre-engagement-models.md#ref-ch07)）。标准化这些模型缩短了采用周期，并导致质量更高的交付，因为 SRE 和产品团队的操作谈判较少，可以更注重背景和质量。

<!-- English original
**Building a strong SRE program management function**
-->

**构建强大的 SRE 程序管理功能**

<!-- English original
Technical program managers (TPMs) are important enough that Google has an SRE-specific TPM role. Much of SRE’s effectiveness depends on the feedback loops among SREs, product engineers, and product and business stakeholders, and maintaining the context and consistency of those interactions is core work for an SRE TPM. TPMs keep the machine turning and can iron out inefficiencies generated by your chosen level of (de)centralization.
-->

技术程序管理员（TPMs）的重要性足以使 Google 具有 SRE-具体 TPM 的作用。大部分 SRE 的有效性取决于 SRE、产品工程师、产品和企业利益相关方之间的反馈循环，保持这些互动的背景和一致性是 SRETPM 的核心工作。TPMs 保持机器的转动，并可以消除你选择的（去）集中程度所产生的效率低下。

<!-- English original
An example hybrid model might be established as follows:

- A strong senior leader heads a centralized SRE group.
- The centralized group provides a variety of functions, including:

  - Time-limited reliability engagements of varying depth with application/ product teams, such as reliability review, SLO construction, or postmortem facilitation and follow-up
  - Standardization of production readiness standards
  - Engineering muscle to build tooling and generalize solutions innovated by application teams
  - Leadership of the SRE community of practice, including ongoing enablement, as described previously
- Products with a combination of sufficient size, complexity, uniqueness, and/or importance have dedicated, permanent SRE teams aligned with their structures.
- SREs on dedicated teams are onboarded through the central team, and SRE culture is maintained through the CoP, standardized practices and role performance guidelines, and continuing enablement <a id="ref-id1399"></a>and engineering exercises.
-->

混合模式的例子可确立如下：

- 强势高层领导领导集中 SRE 组。
- 集中团队提供各种职能，包括：

  - 与应用/产品团队进行不同深度的有限可靠性接触，例如可靠性审查、SLO 构建或事后复盘便利化和后续行动
  - 生产准备状态标准标准化
  - 工程肌肉，用于构建工具，并普及应用团队创新的解决方案
  - SRE 实践社区的领导，包括持续赋能，如前所述
- 具有足够大小，复杂，独特和/或重要性的综合产品，都有专注，永久 SRE 团队与它们的结构保持一致。
- SRE 专用团队通过中央团队入职，SRE 通过 CoP，标准化做法和角色绩效指南，以及持续赋能<a id="ref-id1399"></a>和工程演练，文化得到保持。

<!-- English original
<a id="sec-8"></a>
-->

<a id="sec-8"></a>

<!-- English original
### Making SRE Transformation Work
-->

### 如何成功推进 SRE 转型

<!-- English original
Much like <a id="ref-id1400"></a>residents of many cities seem to think they have the most variable weather, or the worst drivers, quite a few engineers will complain that their teams are reorganized more than any other. SRE-driven companies are not immune to this tendency. Reorgs come with downsides in opposition to their intended upsides, such as:

- Trust and morale deficits, and even cultural damage
- Context losses with supported product teams
- Destruction of the webs of common practice among teams, particularly if less formalized
- Organizational memory that resists or routes around change
- Extra load during the trough of the [J-curve](https://oreil.ly/ieRlt)
-->

和<a id="ref-id1400"></a>许多城市的居民似乎认为他们的天气变化最大，或者车手最差，相当一部分工程师会抱怨他们的队伍被重组得比其他任何的都要多。SRE- 驱动的公司也未能幸免这一趋势。与他们意图的颠倒相反，

- 信任和士气不足，甚至文化损害
- 受支持产品组的上下文损失
- 摧毁各团队之间共同做法的网络，特别是如果不正规化的话
- 抵制变革或围绕变革的路线的组织记忆
- [J- 曲线](https://oreil.ly/ieRlt) 槽内的额外负荷

<!-- English original
Given the risks associated with change, core SRE strategies such as gradual rollout (in this case, of organization change) are critical. Whichever direction you are moving along the centralization continuum, consider identifying first-mover services or products that are critical enough to require SRE support and representative of typical strategy and architecture. As these teams adopt the new approach, focus on tight iterations and frequent feedback. The use of metrics, whether related to incidents, focused on software delivery (such as [DORA](https://dora.dev)), or based on sentiment analysis, can support the continued rollout of your changes.
-->

鉴于与变革有关的风险，核心 SRE 战略，如逐步推出（在此情况下，即组织变革）至关重要。无论你沿着中央集权连续体前进的方向，考虑确定最关键的先行服务或产品，以达到需要 SRE 支持和代表典型的战略和架构。由于这些团队采用新的办法，因此注重紧凑的迭代和频繁的反馈。使用衡量标准，无论是与事件有关，都集中在软件的交付（如[DORA](https://dora.dev)）上，还是基于情绪分析，都能够支持继续推出你的修改。

<!-- English original
In the interest of showing how organizations other than Google have implemented successful organizational structures for their SRE teams, the following case study provides a look at how Spotify approaches SRE.
-->

为了说明 Google 以外的组织如何为其 SRE 个团队成功实施组织结构，以下案例研究提供了如何 Spotization 方法的考察 SRE。

<!-- English original
<a id="ref-ch06_spotify_s_distributed_reliability_engagement_model"></a>
-->

<a id="ref-ch06_spotify_s_distributed_reliability_engagement_model"></a>

<!-- English original
<a id="sec-9"></a>
-->

<a id="sec-9"></a>

<!-- English original
## Spotify’s Distributed Reliability Engagement Model
-->

## Spotify 的分布式可靠性协作模式

<!-- English original
*By Laura “Morgy” Morgan and Oskar Arvidsson with John Stäck and Niklas Gustavsson*
-->

*作者：Laura “Morgy” Morgan、Oskar Arvidsson，协作者：John Stäck、Niklas Gustavsson*

<!-- English original
Spotify <a id="ref-spot_drem"></a>provides a global, latency-sensitive consumer platform with a complex service ecosystem and continuously evolving client surfaces. In this environment, reliability is a first-order product concern alongside development velocity and cost efficiency. Spotify’s engagement model illustrates a stable alternative to a centralized SRE organization: *operational ownership remains primarily with the product and infrastructure teams that build and maintain systems*, while the organization invests in shared capabilities that keep that ownership sustainable at scale.
-->

Spotify <a id="ref-spot_drem"></a> 提供了一个全球性，延迟 - 敏感的消费者平台，具有复杂的服务生态系统，并不断演变的客户表面。在这种环境中，可靠性是第一订单产品，同时是发展速度和成本效益问题。Spotify 的参与模式表明，一个集中组织 SRE 有一个稳定的替代方案：*业务所有权仍主要由建立和维护系统的产品和基础设施团队负责*，而该组织则投资于共同的能力，使这种所有权在规模上可以持续。

<!-- English original
This case study focuses on Spotify’s reliability engagement model. It describes how reliability work is initiated, supported, and scaled when responsibility stays distributed across teams, and what enabling mechanisms are required to make that approach durable.
-->

本案例研究的重点是 Spotify 的可靠性参与模式。它说明了在责任分散在各团队之间时如何启动、支持和扩展可靠性工作，以及为使这种做法持久需要何种扶持机制。

<!-- English original
<a id="sec-10"></a>
-->

<a id="sec-10"></a>

<!-- English original
### Reliability Ownership Without a Centralized SRE Organization
-->

### 没有集中式 SRE 组织时如何落实可靠性责任

<!-- English original
In many organizations, “SRE engagement” is synonymous with a central SRE team taking on a defined set of services (often including primary on-call). Spotify’s model is intentionally different and rooted in a simple operational principle: *the teams that own services also operate them*.
-->

在许多组织中，“SRE 参与”与一个中央 SRE 团队承担一套界定的服务（通常包括初级值班）是同义词。Spotify 的模型有意不同，根植于简单的操作原理：*拥有服务的机构也提供这些服务。*。

<!-- English original
In practice, this typically means that they manage their own on-call rotation, handbooks, alerts, and monitoring. They are expected to properly mitigate incidents as they happen as well as follow up after incidents. Historically, this was described as *Ops in Squads*,<sup><a id="ref-id1401-marker"></a>[4](#ref-id1401)</sup> where a squad (a small, cross-functional development team) operates the services it ships.
-->

在实践中，这通常意味着他们管理自己的轮值，手册，告警，以及监控。预期它们会在发生事件时适当减轻事件，并在事件发生后采取后续行动。历史上，这被描述为*行动团队*，<sup><a id="ref-id1401-marker"></a>[4](#ref-id1401)</sup>，其中一个小队（一个小型的跨功能开发团队）经营它所运送的服务。

<!-- English original
Spotify keeps accountability close to where systems are built:

- Product and infrastructure teams own the reliability of the services they build and operate.
- Reliability work is not automatically “pulled” into a central group; instead, the platform engineering team provides capabilities to teams through shared standards and tools so that reliability becomes a built-in part of the development cycle.
- A small, central function supports cross-team incidents in cases where coordination, rather than hands-on troubleshooting or mitigation, becomes the limiting factor. At Spotify this function is called IMOC; we’ll go into more detail on it in the next section.
-->

分散式使问责制接近于建立系统的地点：

- 产品和基础设施团队拥有其建立和运营的服务可靠性。
- 可靠性工作并不是自动“推入”一个中心组；而是平台工程团队通过共享标准和工具向团队提供能力，从而使可靠性成为开发周期内在的一部分。
- 在一个小的中央职能支持跨团队事件的情况下，协调而不是实际解决问题或缓解问题，成为限制因素。在 Spotify 时，此函数称为 IMOC 将更详细地讨论下一节。

<!-- English original
This structure does not imply that every engineer is a reliability specialist or that teams operate in isolation. Rather, it assumes that reliability practices become part of normal engineering work, supported by organization-wide mechanisms that reduce variance and make “doing the right thing” the default.
-->

这种结构并不意味着每个工程师都是可靠性专家，也不意味着团队单独运作。相反，它假定可靠性做法成为正常工程工作的一部分，并辅之以全组织机制，以减少差异，使“做正确的事情”成为默认。

<!-- English original
Coupling development and operations with ownership tightens the feedback loop between engineering choices and operational outcomes. When teams are on-call for what they build, operational costs are immediate and visible: noisy alerts, slow mitigations, or unclear failure modes translate directly into time spent by the people closest to the code. That feedback loop shapes both prioritization and design.
-->

将发展和业务与所有权结合起来，会加强工程选择与业务结果之间的反馈循环。当团队值班 为其所建设，运行成本是立即和明显的：吵 告警，缓缓缓解，或不明故障模式直接转化为最接近代码的人花费的时间。这种反馈循环既会形成优先顺序，也会形成设计。

<!-- English original
In practice, this model reinforces several behaviors:
-->

在实践中，这个模型强化了几种行为：

<!-- English original
**Shorter feedback cycles**
-->

**缩短反馈周期**

<!-- English original
Reliability issues surface quickly and can be addressed through normal development work rather than risking being deferred indefinitely.
-->

可靠性问题很快出现，可以通过正常的发展工作加以解决，而不是冒着无限期推迟的风险。

<!-- English original
**Aligned incentives**
-->

**对应奖励**

<!-- English original
Teams have incentives to invest early in observability, safe deployment mechanisms, and clearer operational interfaces.
-->

团队有奖励措施，可以早期投资可观测性，安全部署机制，以及更清晰的操作界面。

<!-- English original
**Contextual trade-offs**
-->

**环境权衡**

<!-- English original
Decisions about availability, latency, degradation, and cost are made in direct product context rather than in a centralized SRE team with less domain knowledge.
-->

关于可用性，延迟，退化，成本的决定是在直接的产品背景下作出的，而不是在一个集中的 SRE 团队中，拥有较少的域知识。

<!-- English original
This approach scales well for day-to-day operations and for incidents where a single owning team (or a small set of teams) has clear responsibility. However, at a larger scale, a distributed model needs additional structure for incidents that span boundaries or lack obvious ownership.
-->

这种办法对日常业务和单一拥有的团队（或一组团队）负有明确责任的事件都作了很好的衡量。然而，在更大的规模上，分布式模型需要为跨越边界或缺乏明显所有权的事件增加结构。

<!-- English original
<a id="sec-11"></a>
-->

<a id="sec-11"></a>

<!-- English original
### Incident Management as a Shared Capability
-->

### 将事件管理作为共享能力

<!-- English original
Spotify’s incident response model resolves most incidents efficiently because the owning team typically has the context, access, and incentives needed to diagnose and mitigate issues. In the common case, adding a coordinator would slow response rather than help it.
-->

Spotify 的事件响应模式高效解决了大多数事件，因为拥有团队通常具备诊断和缓解问题所需的背景、准入和激励。通常情况下，增加一名协调员会减缓反应，而不是帮助反应。

<!-- English original
At Spotify’s scale, however, a smaller but critically important class of incidents exposes the limits of distributed ownership alone: incidents where ownership is ambiguous, where multiple teams must coordinate under time pressure, or where decisions cut across organizational boundaries. In these cases, the primary bottleneck is often *coordination, clarity, and decision making* rather than technical execution.
-->

然而，在 Spotify 的规模上，规模较小但极为重要的事件暴露出分配所有权的局限性：所有权不明确、多个团队必须在时间压力下进行协调或决定跨越组织界限的事件。在这些情况下，主要的瓶颈往往是*协调、明确和决策*而不是技术执行。

<!-- English original
To address this gap, Spotify maintains an *Incident Manager On-Call* (IMOC) rotation. This is a company wide on-call rotation scheduled to follow the sun and staffed by senior engineers with strong incident response experience. IMOC’s role is intentionally narrow in scope:

- IMOC does *not* own services.
- IMOC does *not* routinely participate in incident response as a responder.
- IMOC does *not* take over diagnosis, mitigation, and remediation when engaged.
-->

为了弥补这一差距，Spotify 维持*事件管理员 值班*（IMOC）旋转。这是公司大值班 轮值计划跟随太阳，配备有经验强的高级工程师事件响应。IMOC 角色有意缩小范围：

- IMOC 实有*不详* 服务。
- IMOC 做*不详* 例行参与事件响应 作为应答者。
- IMOC 确实*不详*在进行接触时接管诊断、缓解和补救。

<!-- English original
IMOC is engaged when coordination becomes the limiting factor, while owning teams retain responsibility for diagnosis, mitigation, and remediation. Any team can escalate an incident to IMOC, typically when one or more of the following conditions apply:

- The incident spans multiple teams, ownership is unclear, or the incident is evolving across boundaries.
- The impact or duration requires sustained delegation, broader visibility, or escalation beyond the immediate responders.
- Cross-cutting decisions or escalations are required (for example, risk trade-offs, rerouting traffic, or engaging external parties).
-->

IMOC 当协调成为限制因素时，参与，而拥有团队的则保留诊断、缓解和补救的责任。任何团队都可以将事件升级为 IMOC，典型的条件是适用以下一个或几个条件：发生事故时，需要经过一个或几个时间才能达到。

- 事件跨越多个团队，所有权不明，或者事件正在跨越边界演变。
- 影响或持续时间要求持续下放权力、扩大能见度或超越直接反应者，逐步扩大。
- 需要做出贯穿各领域的决定或升级（例如风险权衡、改道交通或与外部各方接触）。

<!-- English original
From an engagement model perspective, IMOC functions as a *scalable capability*: it can be applied broadly without deep service-specific knowledge, and it is engaged dynamically based on incident characteristics rather than fixed service ownership. Its purpose is to reduce cognitive load on responders by coordinating communication, clarifying ownership, and enabling timely decisions—so teams with domain expertise can stay focused on mitigation.
-->

从参与模式的角度来看，IMOC 功能是*可扩展能力*：在没有深入的服务特定知识的情况下，可以广泛应用，并且基于事件特征而不是固定的服务所有权而动态地进行参与。其目的是通过协调沟通、澄清所有权和及时作出决定，减少应对者的认知负担——这样，具有领域专长的团队就可以继续专注于缓解。

<!-- English original
<a id="sec-12"></a>
-->

<a id="sec-12"></a>

<!-- English original
### Scaling the Model
-->

### 推广这一模式

<!-- English original
To sustain its core model of distributed ownership amid rapid growth, Spotify has prioritized reducing operational variance. As the ecosystem’s diversity grows, scaling distributed operations becomes increasingly nonlinear: coordination overhead and reliability work rise faster than the number of engineers, especially when each team maintains a unique stack and set of practices. A fundamental lesson learned is that scaling distributed operations is much easier when infrastructure, service design patterns (frameworks and libraries), and tooling are standardized. With strong standards, operational expectations and expertise transfer across the fleet. It’s as much about reducing variance as it is about adding staff.
-->

为了在快速增长的情况下维持其分配所有权的核心模式，Spotify 将减少业务差异列为优先事项。随着生态系统多样性的扩大，分布式操作的扩大越来越非线性：协调的间接费用和可靠性工作比工程师人数的上升更快，特别是在每个团队都保持独特的堆叠和一套做法的情况下。一个基本的经验教训是，如果基础设施、服务设计模式（框架和图书馆）和工具的标准化，扩大分布式业务就容易得多。拥有强大的标准，业务预期和全舰队的专门知识转移。减少差异与增加工作人员同样重要。

<!-- English original
Spotify has made significant investments in shared platforms and standardization to make reliability improvements repeatable and systemic. It’s able to do this by investing in central bodies that drive specific efforts around reliability and operations.
-->

Spotify 公司对共享平台和标准化进行了大量投资，使可靠性的提高能够重复和系统化。它可以通过投资推动可靠性和操作性的具体努力的中央机构来做到这一点。

<!-- English original
For example, the Platform Engineering organization focuses on:
-->

例如，平台工程组织的重点是：

<!-- English original
**Standardized stacks**
-->

**标准化堆栈**

<!-- English original
Providing opinionated service frameworks, system design, and production service standards
-->

提供有意见的服务框架、系统设计和生产服务标准

<!-- English original
**Centralized platforms**
-->

**中央平台**

<!-- English original
Implementing company-wide platforms and practices for deployment, observability, and incident response
-->

实施全公司平台和做法，用于部署、可观测性和事件响应

<!-- English original
**Automation**
-->

**自动化**

<!-- English original
Utilizing platform teams to enforce baseline practices and enable large-scale automation
-->

利用平台团队实施基线做法，实现大规模自动化

<!-- English original
Observability and metrics are part of that standardization. The platform provides a common observability toolchain and metrics foundation that teams get by default when they adopt the service framework: baseline dashboards, standard alerts, and consistent service-level signals come bundled via standard monitoring and alerting configurations. Teams can extend this with domain- and feature-specific indicators, while the platform provides rollups from services to teams so failures, blast radius, and impact can be understood consistently across the company.
-->

可观测性 和衡量标准是标准化的一部分。该平台提供了一个共同可观测性工具链和度量衡基础，各团队在采用服务框架时默认获得：基线仪表板，标准告警，通过标准监控以及告警配置来捆绑一致的服务级信号。团队可以将这一点与域和特征指标相扩展，而平台则提供从服务向团队的滚动，这样，整个公司都可以一致地理解故障，影响范围，以及撞击。

<!-- English original
These initiatives lighten the cognitive load on individual teams and ensure a more uniform level of reliability by default. They also foster a [*fleet-first*](https://oreil.ly/aBg8R) *operational mindset*, where services are managed as a continuously evolving fleet rather than disparate systems. This approach supports frequent, automated changes, keeping the systems healthier and reducing the risks associated with less frequent, major migrations.
-->

这些倡议减轻了单个团队的认知负荷，确保了默认的更统一可靠性水平。服务也促进[*集群第一*](https://oreil.ly/aBg8R)*业务思维*，其中的服务管理是一个不断发展的车队，而不是互不相干。这种办法支持频繁、自动化的改变，使系统更健康，减少与频率较低、重大迁移有关的风险。

<!-- English original
While standardization has been an ongoing effort, it has accelerated recently. By utilizing mechanisms to ensure production software follows Spotify standards and moves both client and backend fleets to monorepos, Spotify is unlocking significant opportunities for central, platformed management. Crucially, this positions the company to better leverage automation and AI to offload tedious, toilsome duties that currently detract from core product and platform development.
-->

虽然标准化工作一直在进行，但最近已加快。通过利用各种机制确保生产软件遵循 Spotify 标准，并同时移动客户机和后端机群进行单重置，Spotify 正在为中央平台管理打开重要机会。关键是，这让公司能够更好地利用自动化和 AI 卸下目前有损核心产品和平台开发的乏味、令人费力的职责。

<!-- English original
To sustain these initiatives over time, Spotify provides governance, guidance, and policy around these standards using bodies and functions that, while central, represent the wider engineering community. The Reliability Advisory Board, comprising senior engineering representatives from across Spotify, partners closely with Platform Engineering to ensure reliability standards and expectations are both well supported and consistently met. Complementing this, the Backend Advisory Board provides similar stewardship earlier in the lifecycle, guiding service design patterns and backend standards that underpin reliable operation at scale.
-->

为了长期维持这些举措，Spotify 利用那些虽然是中心机构，但代表更广泛的工程界的机构与职能，围绕这些标准提供治理、指导和政策。可靠性咨询委员会由来自 Spotify 的高级工程代表组成，与平台工程 密切配合，以确保可靠性标准和期望得到良好支持并始终如一地得到实现。作为补充，后端咨询委员会在生命周期较早时提供类似的指导，指导服务设计模式和后端标准，作为可靠规模业务的基础。

<!-- English original
Concurrently, operational ownership has shifted toward *Ops in Areas*, where an Area is typically a set of closely related squads (at Spotify, we call these Product Areas). An Area aligns incident response and coordination, which is better suited for larger systems where reliability concerns span multiple services and dependencies. As stacks become more homogeneous, operational work becomes easier to share, reinforcing the incentive for teams to converge further on common practices and platforms.
-->

与此同时，业务所有权已经转移到*地区行动*，一个区域通常是一组密切相关的团队（在 Spotify，我们称之为这些产品区）。An Area Collader 事件响应 和协调，这更适合在可靠性问题涉及多个服务和依赖关系的大型系统。随着堆栈更加一致，业务工作也更容易分享，这加强了各团队进一步就共同做法和平台达成共识的动力。

<!-- English original
<a id="sec-13"></a>
-->

<a id="sec-13"></a>

<!-- English original
### Trade-offs and Lessons
-->

### 权衡与经验

<!-- English original
Centralized SRE organizations are a proven and effective engagement model. They can concentrate expertise, drive deep reliability improvements, and enforce strong production standards. Many organizations benefit from that approach, especially when tight control and consistency are paramount.
-->

集中化 SRE 组织是一个被证明有效的参与模式。它们可以集中专门知识，推动深度的可靠性改进，并强制实施强有力的生产标准。许多组织从这一办法中受益，特别是在严格控制和一致性至关重要的情况下。

<!-- English original
Spotify’s model represents a slightly different equilibrium: both accountability and operational responsibility remain *within the product team*, while the organization invests centrally to enable that accountability at scale through standardization, shared platforms, and targeted incident coordination.
-->

Spotify 的模式代表着一种稍有不同的平衡：问责制和业务责任都保持不变*产品组内*，而该组织则通过标准化、共享平台和有针对性的事件协调，集中投资，使问责制得以在规模上发挥作用。

<!-- English original
There will always be trade-offs with either path, and for us those are sometimes very real:

- Distributed ownership of reliability requires sustained investment in production standards, opinionated service patterns, and fleet-managed upgrades. Without standardization, autonomy can devolve into inconsistency and operational overload.
- Incident facilitation must remain carefully scoped to avoid turning escalation into an implicit handoff of accountability—for example, IMOC should not become the default escalation path for routine incidents. By maintaining a healthy, blameless culture around incidents, we are better able to engage with that scoping.
- Reliability expertise must be grown and shared through platforms, practices, and learning mechanisms, rather than assumed to live in a single specialized org.
- Accountability at scale depends on platform-provided observability defaults and higher-level insights, so teams can quickly connect service failures to user impact, and the organization can track reliability outcomes consistently and drive clear follow-up across the company.
-->

不论走哪条道路，总会有权衡，对我们来说，这些道路有时是非常真实的：

- 分散的可靠性所有权要求持续投资生产标准，有观点的服务模式，以及车队管理的升级。没有标准化，自主性就可能演变成不一致和操作超负荷。
- 事件便利必须保持谨慎的范围，以避免升级变成隐含的问责制的移交——例如 IMOC 不应成为例行事件的默认升级途径。通过在各种事件周围保持一种健康的、无责的文化，我们能够更好地参与这一范围界定。
- 必须通过平台、做法和学习机制，而不是假设生活在一个单一的专门组织中，培养和分享可靠的专门知识。
- 规模上的问责取决于平台提供的可观测性默认和更高层次的洞察力，因此团队可以快速将服务故障与用户影响联系起来，组织可以一致跟踪可靠性结果，推动整个公司采取清晰的跟踪行动。

<!-- English original
Specialized product expertise allows us to solve complex challenges. To fill the gap in deep reliability engineering expertise, we foster a continuous learning culture by providing courses, detailed documentation, and structured training from day one. This investment in learning, technology, and infrastructure drives our operational excellence. We then leverage our Reliability Advisory Board to institutionalize and govern organization-wide best practices, setting standards and monitoring adherence. This ensures a unified, high-standard reliability approach across all operations.
-->

专门的产品专门知识使我们能够解决复杂的挑战。为了填补在深度可靠性工程专业知识方面的空白，我们通过提供课程、详细文献和从第一天起就进行结构化培训，培养一种持续的学习文化。学习、技术和基础设施方面的投资，推动了我们的业务上的卓越。然后，我们利用可靠性咨询委员会，将全组织的最佳做法制度化并管理起来，制定标准并监控遵守情况。这保证了在所有业务中采用统一、高标准的可靠性方法。

<!-- English original
The broader takeaway is not that one engagement model is universally superior. The more durable lesson is that engagement models succeed when *ownership boundaries, interfaces, and shared capabilities* align with the organization’s scale and product needs. Reliability emerges less from org charts and more from how work is initiated, how decisions are made, and how the system is <a id="ref-id1402"></a>made operable by default.
-->

更广泛的外卖并不是说一种参与模式具有普遍优越性。较为持久的教训是，当*所有权界限、接口和共享能力*与组织的规模和产品需求相一致时，参与模式就取得成功。可靠性较少从 Org 图表中出现，更多来自如何启动工作，如何决策，以及系统是如何在默认情况下可以运行的<a id="ref-id1402"></a>。

<!-- English original
<a id="sec-14"></a>
-->

<a id="sec-14"></a>

<!-- English original
## Team Design
-->

## 团队设计

<!-- English original
The SRE team is the <a id="ref-id1403"></a><a id="ref-id1404"></a><a id="ref-id1405"></a>nucleus of the SRE organization. A singleton SRE is not sustainable. They are a single point of failure. They have no one to learn from or to exchange ideas with. They can’t take on bigger responsibilities, like multiperson projects or staffing an on-call rotation. If you don’t have the headcount to staff a small team, it is often better to establish a DevOps mindset within product development and make production expertise a shared responsibility.
-->

SRE 团队是 SRE 组织的<a id="ref-id1403"></a> <a id="ref-id1404"></a> <a id="ref-id1405"></a>核心。单顿 SRE 是不可持续的。它们是失败的单一点。他们没有向别人学习或与之交流想法。无法承担更大的责任，轮值。通常最好在产品开发中建立 DevOps 个心态，让生产专业知识成为共同的责任。

<!-- English original
Healthy teams with a purposeful design are the foundation of SRE work. To achieve this, every SRE team needs a clear scope and mission, and the necessary resources to fulfill this mission (see [“Scoping SRE Engagements”](07-SRE-Engagement-Models.md#ref-ch07_scoping_sre_engagements)). At Google, every SRE team is required to have a charter document approved by its leadership to ensure this clarity.
-->

具有目的性设计的健康团队是 SRE 工作的基础。为了实现这一目标，每个 SRE 团队都需要明确的范围和任务，以及完成这一任务所需的资源（见[“界定 SRE 参与”](07-sre-engagement-models.md#ref-ch07_scoping_sre_engagements)）。Google，每支 SRE 队需要获得其领导层批准的章程文件，以确保这种清晰度。

<!-- English original
The charter (see [Appendix B](Appendix-B-SRE-Team-Charter-Template.md#ref-appb)) defines the mission statement of the team, along with its scope in terms of technology environment, the product development partners it works with, its offerings, and the services it’s working on. The scope should not be a collection of random items but should form an interconnected whole. Because SREs are outside the responsibility of any individual product development team, they can be very effective at building an end-to-end view of neighboring services and shared technologies, as well as identifying and addressing risks and opportunities that might otherwise be overlooked.
-->

章程（见[附录 B](appendix-b-sre-team-charter-template.md#ref-appb)）界定了团队的任务说明，以及团队在技术环境、与其合作的产品开发伙伴、其提供品以及团队正在提供的服务等方面的范围。范围不应是随机项目集，而应形成一个相互联系的整体。由于 SRE 不属于任何单个产品开发团队的责任范围，它们可以非常有效地构建邻里服务的端到端视角和共享技术，以及识别和应对否则可能被忽视的风险和机会。

<!-- English original
The charter also defines what success looks like for the team. These success criteria should be defined as measurable outcomes that have a substantial positive impact on the users and the business. As discussed in [“An Outcome-Focused Approach”](07-SRE-Engagement-Models.md#ref-ch07_an_outcome_focused_approach), outcomes should have a timeline attached to them. Teams are expected to regularly review and update their charters over time. See [Appendix C](Appendix-C-SRE-Team-Charter-Team-Example.md#ref-appd) for a hypothetical charter example.
-->

章程还定义了团队的成功面貌。这些成功标准应界定为对用户和企业具有重大积极影响的可衡量成果。如[“注重结果的办法”](07-sre-engagement-models.md#ref-ch07_an_outcome_focused_approach)所述，结果应附有一个时间表。期望各团队定期审查和更新其章程。假设的宪章例子见[附录 C](appendix-c-sre-team-charter-team-example.md#ref-appd)。

<!-- English original
The general rules for building successful teams apply to SRE teams as well. The research findings on team success and foundational qualities of successful teams [that Google has published on Project Aristotle](https://oreil.ly/JTbR5) can be very helpful to build a healthy SRE organization. This research stresses the importance of psychological safety, which is especially relevant to SRE.
-->

建设成功团队的一般规则也适用于 SRE 团队。关于团队成功和成功团队基础素质的研究结果[Google 已在亚里士多德计划上发表](https://oreil.ly/JTbR5)可以非常有助于建立一个健康的 SRE 组织。这一研究强调了心理安全感的重要性，这与 SRE 特别相关。

<!-- English original
<a id="sec-15"></a>
-->

<a id="sec-15"></a>

<!-- English original
### Team Roles
-->

### 团队角色

<!-- English original
There are a wide array <a id="ref-id1406"></a>of skill sets in SRE, ranging from systems engineering through software engineering and into organization and management. This diverse set of skills and backgrounds enables SRE teams to adapt to a wide range of technically and organizationally complex and challenging environments.
-->

SRE 中有广泛的阵<a id="ref-id1406"></a>技能集，从系统工程到软件工程，到组织和管理。这种多样的技能和背景使得 SRE 团队能够适应广泛的技术和组织上复杂而具有挑战性的环境。

<!-- English original
Formally, an SRE team at Google includes the roles of manager, tech lead (TL), and technical program manager. The remaining team members are usually called individual contributors (ICs). Not every team staffs all three of those roles; some are more successful with only two of the three. Some people operate best when the roles have well-defined responsibilities, the major benefit of this being that they can make in-scope decisions quickly and safely. Others operate best in a more fluid environment, with shifting responsibilities depending on dynamic negotiation. It’s crucial to pick a level of formality that lets the individuals on the team thrive and fits the culture of the wider organization. Depending on the team and organization, that may be dictated from the top or self-organized by the team.
-->

形式上，Google 的一个 SRE 团队包括了经理，技术领头（TL），技术程序经理等角色。其余的队员通常被称为个人贡献者（ICs）。并不是每个团队都为这三个角色配备工作人员；有些角色更成功，只有三个角色中的两个。一些人在角色有明确的责任时发挥得最好，其主要好处是他们能够迅速和安全地作出范围内的决定。另一些国家则在更不稳定的环境中运作最好，责任的转移取决于动态谈判。关键是要选择一种形式，让团队中的个人能够兴旺成长，并适应更广泛的组织文化。视团队和组织情况而定，这可以从高层决定，也可以由团队自行组织。

<!-- English original
Let’s consider each role in more detail:

- The *manager* is both <a id="ref-id1407"></a>a technical and organizational leader. They set the team’s strategy, encompassing development, culture, execution, performance management, stakeholder management, and alignment with an organization’s business objectives. The manager also handles staffing and organizes work assignments for team members.
- The *tech lead* is deeply <a id="ref-id1408"></a>knowledgeable about the domain area and defines the technical vision. They are responsible for the technical direction of the team and the health of the services in scope. They coach and encourage good technical practices within the team and with product development partners, collaborating closely with those partners and the broader SRE community.
- The *technical program manager* acts as<a id="ref-id1409"></a><a id="ref-id1410"></a> a force multiplier and improves the quality and velocity of the team’s work. They handle program/project management, planning, process design, stakeholder management, and communication. The TPM often works at cross-functional boundaries and enables fast decision making and forward momentum. They are responsible for efficient delivery of programs that can span multiple organizations and locations. To ensure that the planning is founded in engineering reality, they should possess the technical judgment of an engineer.
-->

让我们更详细地考虑每个角色：

- *管理器*既是<a id="ref-id1407"></a>技术领导者，也是组织领导者。它们制定了团队的战略，包括发展、文化、执行、业绩管理、利益相关方管理，以及与一个组织的业务目标保持一致。经理还处理人员配置问题，并为团队成员安排工作。
- *技术领导*深 <a id="ref-id1408"></a> 了解域，定义技术视野。他们负责团队的技术指导和范围服务的健康。他们与这些合作伙伴和广大社区密切合作，在团队内部以及与产品开发伙伴一起，指导和鼓励良好的技术做法 SRE。
- *技术程序管理器*作为<a id="ref-id1409"></a><a id="ref-id1410"></a> 增强战斗力，提高队伍工作的质量和速度。他们处理方案/项目管理，规划，流程设计，利益相关方管理，以及沟通。TPM 经常在跨功能边界上工作，并能够快速决策，并有前进的势头。它们负责高效地实施能够跨越多个组织和地点的方案。为了确保规划建立在工程现实中，他们应当拥有工程师的技术判断力。

<!-- English original
All three roles work together to prioritize work and define the quarterly plan in team objectives and key results (OKRs) and operational work. The other engineers on the team are also encouraged and, depending on their seniority, expected to provide input to planning and team direction.
-->

所有这三个角色都合作，根据团队目标和关键成果（OKRs）和业务工作确定工作的优先次序和季度计划。团队中的其他工程师也受到鼓励，并根据其资历，期望为规划和团队指导提供投入。

<!-- English original
<a id="ref-ch06_on_call_considerations"></a>
-->

<a id="ref-ch06_on_call_considerations"></a>

<!-- English original
<a id="sec-16"></a>
-->

<a id="sec-16"></a>

<!-- English original
### On-Call Considerations
-->

### 值班注意事项

<!-- English original
An SRE team must balance <a id="ref-id1411"></a><a id="ref-id1412"></a>engineering projects and operational responsibilities. At Google, the guideline is that an SRE team’s time must be devoted to at least 50% engineering work such as coding, analysis, and design, and at most 50% operational work such as on-call duties, tickets, and maintenance. No more than 25% of an SRE’s time should be spent on on-call duties. These figures are thresholds, not targets. In general, we aim for a substantially lower fraction of operational work. The actual operational workload of a team depends on many factors, including maturity of the services, breadth of scope, and user growth rate.
-->

SRE 团队必须平衡<a id="ref-id1411"></a><a id="ref-id1412"></a>工程项目和业务责任。而在 Google，指导准则是，SRE 团队的时间必须用于至少 50%的工程工作，如编码，分析和设计，以及最多 50%的作业工作，如值班职责，门票，维修等。不应超过 25%的 SRE 时间用于值班职责。这些数字是阈值，而不是目标。总的来说，我们的目标是业务工作大大降低。团队的实际业务工作量取决于许多因素，包括服务的成熟程度、范围广度和用户增长率。

<!-- English original
In our experience, the ops work thresholds can be best maintained when the SRE team has a certain minimum size. Many SRE teams at Google are split between two sites, separated by a time zone difference of six to nine hours. This setup enables a “follow-the-sun” on-call model, where SREs at each site are on-call during their day and evening, but not at night. Larger time zone differences make team collaboration even more difficult. In this two-site setup, a team should have at least six engineers per site. This setup works out to approximately two to three on-call weeks per quarter for each engineer (15–25% of their time), leaving enough uninterrupted time for project work while not risking them getting out of practice on incident response. In a single-site setup, where the engineers are also on-call at night, the team should have a minimum size of at least eight on-callers. Teams can (and often should) grow beyond these minimum sizes, but when a team reaches twice the minimum, it typically makes sense to split it into two teams to minimize the cognitive load on the engineers. Growing and splitting teams is much less disruptive than creating new teams from scratch.
-->

根据我们的经验，当 SRE 团队拥有一定的最小规模时，行动工作门槛可以最好地维持。众多 SRE 队在 Google 被两个站点分割，以 6 到 9 小时的时区差分隔。这种设置使得能够采用“追太阳”值班模式，其中每个地点的 SRE 在白天和晚上值班，而不是在晚上。较大的时区差异使得团队合作更加困难。在这个两站点设置中，一个团队每个站点至少应有 6 名工程师。工程设计每季大约为两到三周值班，每个工程师（占其时间的 15-25%），为项目工作留下足够的不间断时间，同时不会冒着退出事件响应的险。在单站场设置中，工程师们也在夜间值班，队伍应至少有 8 名待命人员的最低规模。团队可以（而且往往应该）成长到超过这些最小的大小，但当一个团队达到最低的两倍时，通常会将其分成两个团队，以尽量减少工程师的认知负荷。成长和分裂的队伍比从零开始创建新的队伍要少得多。

<!-- English original
Ideally, the operational work can be fully handled by the current on-caller, representing about 15% of the team’s capacity (e.g., 1/8 or 2/12) based on these minimum team sizes—well below the 50% threshold.
-->

理想的情况是，业务工作可以由目前的待命人员完全处理，根据这些最低团队规模，大约占团队能力的 15%（如 1/8 或 2/12），远远低于 50%的门槛。

<!-- English original
It is possible to have SRE teams with less than eight engineers, but in such scenarios a more conscious and disciplined approach to ops workload monitoring is required to ensure that the team stays below the 50% ops threshold that ensures the SREs have sufficient time for improvements through engineering work.
-->

有可能有 SRE 团队拥有不足 8 名工程师，但在这样的情景下，需要更自觉和有纪律的操作工作量监控方法，以确保团队保持在 50%的操作阈值以下，确保 SRE 有足够的时间通过工程工作改进。

<!-- English original
<a id="ref-ch06_collaboration"></a>
-->

<a id="ref-ch06_collaboration"></a>

<!-- English original
<a id="sec-17"></a>
-->

<a id="sec-17"></a>

<!-- English original
## Collaboration
-->

## 协作

<!-- English original
SRE is an inherently <a id="ref-id1413"></a>collaborative role. It spans technical domains and team boundaries, both across SRE teams and across the product development organizations. To be successful, SREs must master the skills of leading without authority and building consensus in loosely coupled groups—often for ideas and proposals that may look radical and disruptive.
-->

SRE 是一个内在<a id="ref-id1413"></a> 的合作角色。它跨越技术领域和团队界限，既跨越 SRE 团队，也跨越产品开发组织。SRE 要取得成功，就必须掌握在没有权威的情况下发挥领导作用和在松散的组合中建立共识的技能，这些组合往往用于可能看起来激进和破坏性的想法和建议。

<!-- English original
Aside from organizational boundaries, many SRE organizations and their product development partners are geographically dispersed. Collaborating effectively across time zones requires strong written communication skills and opportunities to travel. In-person interactions are deferrable but ultimately necessary for a high-quality relationship, to pay off the “relationship debt” (analogous to technical debt) that accrues over time. Modern online collaboration and videoconferencing tools can help keep the relationships alive in between, but we recommend meeting your most important partners and colleagues in person at least once per year. Otherwise, even if you’re a great writer, you risk becoming just an email address.
-->

除了组织界限之外，许多 SRE 组织及其产品发展伙伴在地理上分散。跨时区有效协作需要强有力的书面沟通技能和旅行机会。人与人之间的相互作用是可以推迟的，但最终是高质量的关系所必须的，以便偿还随着时间的推移累积的“关系债务”（与技术债务）。现代的在线合作和视频会议工具可以帮助保持两者之间的关系，但我们建议每年至少亲自与你最重要的伙伴和同事会面一次。也有可能成为电子邮件地址。

<!-- English original
<a id="sec-18"></a>
-->

<a id="sec-18"></a>

<!-- English original
### Product Development
-->

### 产品开发

<!-- English original
At Google, an SRE team <a id="ref-colab_proddev"></a><a id="ref-proddev_colab"></a><a id="ref-dev_prod_cloab"></a>always has at least one product development partner. If a service is not actively developed, the team has limited opportunity for impact, and it is unlikely to be the best investment of SRE resources.<sup><a id="ref-id1414-marker"></a>[5](#ref-id1414)</sup> An SRE team is a software engineering team responsible for minimizing the need for ops, not taking over the role of the ops team. In practice, most SRE teams at Google partner with multiple—sometimes more than 10—product development teams. For more on interactions with product development, see [Chapter 7](07-SRE-Engagement-Models.md#ref-ch07). While this setup is organizationally challenging, it enables Google SREs to build a broad view of the technical ecosystem, transfer ideas across teams, and optimize system health at a global level.
-->

在 Google，一个 SRE 团队<a id="ref-colab_proddev"></a> <a id="ref-proddev_colab"></a> <a id="ref-dev_prod_cloab"></a> 总是至少有一个产品开发伙伴。如果一项服务没有积极发展，团队的影响力机会有限，不太可能是 SRE 资源的最佳投资。 <sup><a id="ref-id1414-marker"></a>[5](#ref-id1414)</sup> A SRE 团队是负责尽量减少行动需要的软件工程团队，而不是接管行动团队的作用。实际上，大多数 SRE 队在 Google 与多个——有时超过 10 个——产品开发队结成伙伴。更多关于与产品开发的互动，见[第 7 章](07-sre-engagement-models.md#ref-ch07)。虽然这种设置在组织上具有挑战性，但它使得 GoogleSRE 能够建立对技术生态系统的广泛观点，跨团队传递想法，并在全球一级优化系统健康。

<!-- English original
On the operational side, Google SRE encourages shared product development and SRE on-call rotations. For example, product development teams can be on-call during their business hours with SRE as an escalation path, and SRE can be primary during off-hours with product development teams as the escalation path. This setup helps product development teams to get direct exposure to production, which enables them to design and build robust and manageable systems while still benefiting from SRE’s operational expertise and support during critical incidents. In cases where the primary on-call rotation is exclusively staffed with SREs, product development teams are generally expected to maintain a 24×7 on-call escalation path through a secondary rotation. While SREs can handle most incidents on their own, sometimes engineers with detailed knowledge about the latest code changes are crucial to quickly identify nonobvious triggers for an outage and their mitigations.
-->

在操作方面，GoogleSRE 鼓励共享产品开发，以及 SRE 轮值。例如，产品开发团队在营业时间可以值班，其中 SRE 作为升级路径，SRE 可以在非时段作为初级，以产品开发团队作为升级路径。这种设置有助于产品开发团队直接接触生产，这使得他们能够设计和建立健全且可管理的系统，同时在重大事件期间仍受益于 SRE 的业务专业知识和支持。在初等轮值机完全配备 SRE 的情况下，一般期望产品开发团队通过二次轮机保持 24×7 值班的升级路径。虽然 SRE 可以自行处理大多数事件，但有时对最新代码变化有详细了解的工程师对于迅速识别一个服务中断及其缓解的不明显的触发点至关重要。

<!-- English original
On the project side, the SRE and product development teams at Google should engage in shared planning and prioritization. Ideally, this work has strong buy-in from the senior leadership of the product development partner organization and is closely tied to business outcomes. When an SRE team’s business value is not well understood, it risks becoming irrelevant to both the business and its development partners. SRE and product development teams should maintain a shared backlog and roadmap that both sides contribute to and execute. Generally, the team that is best positioned to deliver a particular piece of work efficiently and with high quality should own it.
-->

在项目方面，SRE 和 Google 的产品开发团队应共同进行规划和确定优先次序。理想的情况是，这项工作得到产品开发伙伴组织的高级领导强有力的支持，并与业务成果密切相关。当一个 SRE 团队的商业价值没有得到很好的理解时，它就有可能变得与企业及其发展伙伴都无关。SRE 和产品开发团队应保持共同的积压和路线图，双方对此作出贡献并执行。一般而言，最有能力高效完成某项工作、而且质量高的团队应拥有这项工作。

<!-- English original
Close collaboration <a id="ref-id1415"></a><a id="ref-id1416"></a><a id="ref-id1417"></a>between engineers from product development teams and SRE helps build visibility, mutual understanding, and trust. The teams should meet regularly to keep information flowing in both directions. The most fundamental of these meetings is the production meeting. Other shared activities that focus on a longer-term perspective are quarterly business reviews, shared OKR planning, and roadmap planning.

> <a id="ref-ch06_production_meetings"></a>
>
> **Production Meetings**
>
> SRE teams at Google <a id="ref-tms_wkmtgs"></a><a id="ref-mtgs_typ"></a>have a weekly meeting with the whole team, typically called an ops review or production meeting, to discuss:
>
> - Significant incidents
> - Upcoming changes
> - Relevant project work
> - SLI performance
> - Bug triage status
> - Bug SLO compliance
>
> This meeting ensures visibility into all production-relevant topics across all services for every member of the team. Production meetings are the cornerstone of an SRE team’s work as a whole. They are not about individuals giving project updates; they are service-oriented and capture the health of production.
>
> When an SRE team works with only one or a small number of product development partners, inviting them (or at least representatives, such as their TLs) to the production meeting is a good practice. However, when a team has many product development partners, this scenario quickly becomes unwieldy. In this case, it should run separate production syncs with each of its product development partners in addition to its own production meeting. These syncs can take place weekly or fortnightly and do not require the whole team; delegates from the SRE and product development teams can relay the communication to the other team members.
>
> Production meetings tend to be highly structured rituals with a prepared template and agenda. This helps maintain discipline and avoids wasting time or overlooking relevant issues. The typical agenda consists of the following topics:
>
> **Outages and pages**
>
> Any incident that resulted in an on-call page should be discussed. Was the monitoring working as intended? Were the root causes identified and the problem fixed in such a way that the probability of recurrence is low? Noteworthy outages deserve a postmortem.
>
> **Postmortems**
>
> Have all relevant outages received a postmortem? Was it reviewed and action items executed? Many SRE organizations run separate, additional postmortem reviews with their product development partners to increase their visibility across team boundaries.
>
> **SLOs and service health**
>
> Are the service health numbers where they need to be? Are there worrying trends that require the team to take action?
>
> **Non-paging alerts and tickets**
>
> Are you staying on top of alerts and tickets, and are any changes needed? These operational tasks interrupt work and can often take up a significant amount of SRE time. Keep track of the workload and ensure that no backlog is building up. The production meeting is a great opportunity to identify alerts that should be eliminated because they are not actionable or relevant, or that should be promoted to paging events because they turn out to be too critical to be left in the ticket queue. If a relevant problem was detected manually, updating the monitoring to detect it automatically in the future may make sense.
>
> **Upcoming and in-flight production changes**
>
> Is the product development team planning any launches or service changes that may impact production? Are large increases or decreases in load expected? Is SRE working on any infrastructure changes that the on-callers should be aware of? The goal is not to stop changes but to raise awareness and ensure that they get executed safely. The visibility helps derisk potentially conflicting changes and enable faster fixes if a change has an unexpected effect or outcome.
>
> While the structure <a id="ref-id1418"></a><a id="ref-id1419"></a>outlined here helps facilitate collaboration during production meetings, the work doesn’t end there—there needs to be follow-up action. It’s best practice to write down action items and review their resolution in subsequent production meetings. See [Appendix D](Appendix-D-Example-Production-Meeting-Minutes.md#ref-appc) for an example of the minutes from a production meeting.
-->

来自产品开发团队的工程师和 SRE 之间的密切合作<a id="ref-id1415"></a><a id="ref-id1416"></a><a id="ref-id1417"></a>有助于建立知名度，相互理解，以及信任。各团队应定期举行会议，使信息源源不断朝两个方向流动。其中最根本的一次会议是制作会议。其他侧重于长期观点的共享活动包括季度业务审查、共享 OKR 规划和路线图规划。

> <a id="ref-ch06_production_meetings"></a>
>
> **制作会议**
>
> SRE 团队在 Google <a id="ref-tms_wkmtgs"></a> <a id="ref-mtgs_typ"></a> 每周与整个团队举行一次会议，通常称为行动审查或生产会议，讨论：
>
> - 重大事件
> - 即将发生的变化
> - 相关项目工作
> - SLI 性能
> - 错误分解状态
> - 错误 SLO 合规
>
> 这次会议确保了团队每个成员在所有服务中都能看到与制作有关的所有专题。生产会议是 SRE 团队整体工作的基石。这些问题不是个人提供项目最新情况；而是面向服务，掌握生产的健康。
>
> 当一个 SRE 团队只与一个或少数产品开发伙伴合作时，邀请他们（或至少代表，如他们的 TLs）参加生产会议是一种良好做法。然而，当一个团队拥有许多产品开发伙伴时，这种情景很快就变得不易操作。在这种情况下，除了自己的生产会议之外，它还应与每个产品开发伙伴分别进行生产同步。这些同步可以每周或每两周进行，不需要整个团队；来自 SRE 和产品开发团队的代表可以将通信转发给其他团队成员。
>
> 制作会议往往结构严密，会议有一套准备好的模板和议程。这有助于保持纪律，避免浪费时间或忽视相关问题。典型的议程包括以下专题：
>
> **服务中断 和页**
>
> 任何导致值班页的事件都应讨论。监控是否如意所为？根本原因 是否已经确定，问题是否已经固定，重现的可能性很低？值得注意的服务中断值得一 事后复盘。
>
> **事后复盘**
>
> 服务中断 是否收到事后复盘 所有相关信息？是否审查过并实施了行动项目？许多 SRE 组织与产品开发伙伴分别运行，附加事后复盘审查，以提高其跨团队界限的知名度。
>
> **SLO 和服务健康**
>
> 服务健康号码是否在需要的地方？是否有令人担忧的趋势需要团队采取行动？
>
> **不呼告警和票**
>
> 你是否要继续上台告警和票，需要任何改变吗？这些业务任务中断了工作，并常常会占用大量时间 SRE。跟踪工作量，确保不出现积压。制作会议是查明告警的绝好机会，因为其不能行动或相关，或者由于结果过于关键而无法留在票排队，应该推广到呼喊事件。如果用人工手段发现相关问题，更新监控以便在今后自动发现可能是合理的。
>
> **即将到来的飞行中生产变化**
>
> 产品开发团队是否计划任何可能影响生产的发布或服务变化？负荷预期会大量增加还是减少？SRE 是否在研究待命人员应该知道的任何基础设施变化？目标不是阻止变革，而是提高认识并确保变革得到安全执行。这种可见度有助于消除可能相互冲突的改变，如果改变产生意想不到的效果或结果，则能够更快地修正。
>
> 本文<a id="ref-id1418"></a><a id="ref-id1419"></a>概述的结构有助于在制作会议期间促进合作，但工作并没有在那里结束，需要采取后续行动。写下行动项目并在随后的制作会议上审查它们是否解决，是最佳的做法。生产会议记录的例子见[附录 D](appendix-d-example-production-meeting-minutes.md#ref-appc)。

<!-- English original
<a id="sec-19"></a>
-->

<a id="sec-19"></a>

<!-- English original
### SRE-Internal Collaboration
-->

### SRE 内部协作

<!-- English original
SRE at Google has a <a id="ref-colab_sreint"></a><a id="ref-tms_sreintcolab"></a>healthy culture of small teams empowered to solve problems quickly without getting bogged down by significant process or administrative overhead. And we want to keep it that way. The downside, however, is that this setup has sometimes resulted in a proliferation of overlapping and redundant solutions, leading to wasted time and effort. There is also an opportunity cost in failing to build a high-quality ecosystem overall. Training and ramp-up can be difficult, and the lack of standards limits the transferability of knowledge within SRE. To address these problems, SREs are encouraged to “look left and right” before building custom solutions.
-->

SRE at Google 拥有<a id="ref-colab_sreint"></a> <a id="ref-tms_sreintcolab"></a> 健康的小团队文化，他们被赋予权力，可以快速解决问题，而不会因为重大过程或行政间接费用而陷入困境。我们想保持这样然而，缺点是，这种设置有时导致重叠和多余的解决办法激增，导致浪费时间和精力。未能建立高质量的整体生态系统，也会产生机会成本。培训和升级可能很困难，缺乏标准限制了知识在 SRE 范围内的可转让性。为了解决这些问题，SRE 鼓励在建立定制解决方案之前“看左右”。

<!-- English original
An SRE team works across many services and has good visibility into their common production needs. While many problems are highly service-specific, more often than not the same solution applies to a class of problems that many services share. This is even more true when you look across team boundaries. So, before an SRE team decides to build custom automation, it needs to investigate whether that problem is truly service-specific. If not, the next step is to research existing tooling that others have built and see if it can be applied to the problem. This step may involve contributing to the existing solution to make it reusable in more scenarios. In cases where no solution exists yet, the SRE team should keep reusability in mind. Sometimes these initially local solutions grow into an infrastructure product that becomes widely used across the company.
-->

A SRE 团队在很多服务领域工作，在他们共同的生产需求中具有良好的知名度。虽然许多问题都高度针对服务，但许多服务共同面对的问题往往适用同样的解决办法。越看越多的队伍范围，情况就越是这样。因此，在 SRE 一个团队决定建设定制自动化之前，它需要调查这个问题是否真正是服务特异性的。如果不是，下一步是研究其他工具已经建立的现有工具，看看是否能够应用到这个问题上。这一步骤可能涉及促进现有解决办法，使其在更多情况下可重复使用。在还没有解决方案的情况下，SRE 团队应该牢记复用性。有时这些最初是本地解决方案，后来发展成为一种基础设施产品，在全公司广泛使用。

<!-- English original
When a team comes up with a novel solution, it should communicate that solution through the appropriate channels. Tech talks are an effective way to do so. Since an engineering site typically hosts SRE teams from multiple product areas, local tech talk series can create visibility far beyond the immediate organization. These talks can cover software tools, new methodologies, experience reports, processes, and collaboration models. Solutions that have shown value repeatedly in a broad set of scenarios can be canonicalized into training modules to educate new SREs or production-interested developers.
-->

当一个团队提出新的解决方案时，它应该通过适当的渠道传达这一解决方案。技术会谈是这样做的有效途径。由于一个工程网站一般会主机 SRE 来自多个产品领域的团队，本地技术谈话系列可以创造远超即时组织范围的能见度。这些会谈可以涵盖软件工具、新方法、经验报告、进程和合作模式。在一系列广泛的情景中反复显示价值的解决方案可以被卡通化为培训模块，以教育新的 SRE 或对生产感兴趣的开发者。

<!-- English original
More than ideas migrate across team boundaries. Personal <a id="ref-id1420"></a>mobility is another important aspect of the SRE culture. Engineers moving freely from one SRE team to another, or from SRE to product development or vice versa, can disseminate important institutional knowledge and pollinate a widespread culture of reliability.
-->

不只是想法跨越团队界限迁移。个人<a id="ref-id1420"></a>行动是 SRE 文化的另一个重要方面。工程师从一个 SRE 团队自由移动到另一个团队，或者从 SRE 团队自由移动到产品开发，或者反之亦然，可以传播重要的机构知识，并传粉传播广泛的可靠性文化。

<!-- English original
Google SRE supports this mobility and culture exchange with a number of programs, such as:
-->

Google SRE 支持这种与一些方案的流动和文化交流，例如：

<!-- English original
**Mission Control**
-->

**任务控制**

<!-- English original
Developers can join SRE from other teams for a six-month rotation.
-->

开发者可以加入其他团队 SRE，进行六个月的轮换。

<!-- English original
**SRE Exchange**
-->

**SRE 交换**

<!-- English original
SREs can join another SRE team for a week, learn how they work, and report what they learned back to their home team.
-->

SRE 可以加入另一支 SRE 队一周，学习他们的工作方式，并向家乡队汇报学到的。

<!-- English original
**N+1 mentors**
-->

**N+1 导师**

<!-- English original
Mentoring for new SREs across team boundaries helps them gain a broader understanding of SRE and start building their networks inside the company.
-->

跨团队边界指导新 SRE 有助于他们获得对 SRE 的更广泛的了解，并开始在公司内部建立他们的网络。

<!-- English original
Managers cannot stop their engineers from transferring to another team—this setup is intentional. Engineers can <a id="ref-id1421"></a><a id="ref-id1422"></a>transfer out of teams that are not a fit for them.
-->

管理人员不能阻止他们的工程师转移到另一支队伍——这种设置是故意的。工程师可以<a id="ref-id1421"></a><a id="ref-id1422"></a>调出不适合他们的团队。

<!-- English original
<a id="sec-20"></a>
-->

<a id="sec-20"></a>

<!-- English original
## Maturity Matrices
-->

## 成熟度矩阵

<!-- English original
The amount<a id="ref-matmat"></a><a id="ref-org_matmat"></a> and nature of SRE involvement depends heavily on organizational maturity across several dimensions, including:
-->

<a id="ref-matmat"></a> <a id="ref-org_matmat"></a>的数量和 SRE 参与的性质在很大程度上取决于组织在几个方面的成熟程度，其中包括：

<!-- English original
**Operational processes**
-->

**业务进程**

<!-- English original
Activities and metrics used to maintain production health
-->

用于维持生产健康的活动和衡量标准

<!-- English original
**Risk management**
-->

**风险管理**

<!-- English original
Evaluation, identification, and mitigation of production risks
-->

评估、确定和减轻生产风险

<!-- English original
**Productivity**
-->

**生产力**

<!-- English original
Impact of checks and balances on feature launches
-->

制衡对专题发布的影响

<!-- English original
**Velocity**
-->

**速度**

<!-- English original
Rate at which new features and capabilities are delivered to production
-->

交付新特性和新能力的速度

<!-- English original
**System complexity**
-->

**系统复杂性**

<!-- English original
System architecture, paired with the dependency graph of a product or service
-->

系统架构，与产品或服务的依赖图配对

<!-- English original
**Product lifecycle**
-->

**产品生命周期**

<!-- English original
Stage in the lifecycle, from incubation to decline
-->

生命周期的阶段，从孵化到下降

<!-- English original
**Teams**
-->

**团队**

<!-- English original
Operating model, values, and team ethos
-->

操作模式、价值和团队精神

<!-- English original
**Leadership**
-->

**领导**

<!-- English original
Commitment of leadership to engage beyond siloed ownership<sup><a id="ref-id1423-marker"></a>[6](#ref-id1423)</sup>
-->

领导层承诺超越孤立的自主权<sup><a id="ref-id1423-marker"></a>[6](#ref-id1423)</sup>

<!-- English original
The intention of the maturity matrix is not to provide a score or act as a checklist but to determine where an organization’s maturity lies on a continuum so that SRE involvement can be dialed in and out accordingly. Different services may be at different maturity levels at any given time.
-->

成熟度矩阵的目的不是提供分数或作为核对表，而是确定一个组织的成熟度位于一个连续体上，以便 SRE 参与可以相应拨打。任何特定时间，不同的服务都可能处于不同的成熟程度。

<!-- English original
SREs have a unique perspective because they are exposed to a broader view than a product development organization. That unique vantage point often enables SRE teams to foresee reliability issues and risks earlier and more clearly. Since SREs are often scarce and in high demand, choosing the right SRE engagement model <a id="ref-id1424"></a>based on the maturity matrix yields the maximum returns. The engagement can range from foundational services provided by SRE (with or without shared maintenance) to full production support owned by SRE.
-->

SRE 具有独特的视角，因为它们比产品开发组织更能接触更广泛的视角。这一独特的有利点往往使 SRE 团队能够更早和更明确地预见可靠性问题和风险。由于 SRE 经常稀缺，需求很高，根据成熟度矩阵选择正确的 SRE 协作模式<a id="ref-id1424"></a>，产生最大回报。参与范围可以包括 SRE（有或无共享维护）提供的基础服务，以及 SRE 拥有的全部生产支持。

<!-- English original
An appropriate engagement model ensures a healthy SRE organization and reduces reliability risk for the services and systems it supports. The health of the SRE organization can be understood across three dimensions:
-->

适当的参与模式确保了组织的健康 SRE，并降低了其支持的服务和系统的可靠性风险。SRE 组织的健康状况可以从三个方面来理解：

<!-- English original
**Organizational health**
-->

**组织卫生**

<!-- English original
Purpose, staffing, and operating model
-->

宗旨、人员配置和业务模式

<!-- English original
**Operational health**
-->

**业务保健**

<!-- English original
Balance of engineering and operational work, and opportunities for automation
-->

工程和业务工作的平衡以及自动化的机会

<!-- English original
**System health**
-->

**系统保健**

<!-- English original
Unresolved risks and reliability gaps in the systems
-->

系统未解决的风险和可靠性差距

<!-- English original
These aspects reflect the level of risk to the production environment. To reduce this risk, it is critical to accurately assess organizational maturity and apply the appropriate engagement model. It is also important to develop a strategy for progressing toward the maturity level that yields the greatest return on investment for SRE engagement. The different levels, or phases of <a id="ref-orgrel_phss"></a>organizational reliability, can be arranged along a continuum, as follows:

- Absent
- Reactive
- Proactive
- Strategic
- Visionary
-->

这些方面反映了风险水平生产环境。为减少这种风险，必须准确评估组织成熟程度，并采用适当的参与模式。还必须制定战略，逐步达到成熟水平，为 SRE 参与带来最大的投资回报。不同级别，或<a id="ref-orgrel_phss"></a>组织可靠性的阶段，可按连续体排列如下：

- 缺失阶段
- 被动响应阶段
- 主动预防阶段
- 战略阶段
- 前瞻阶段

<!-- English original
These phases describe the organization’s overall mindset. Each one is associated with a certain set of attributes. An organization may operate at different levels of maturity across different attributes, depending on its focus and strengths.
-->

这些阶段说明了本组织的总体思维。每个都与一定的一组属性相关联。组织在不同属性之间，视其重点和长处不同，在不同成熟程度运作。

<!-- English original
To better understand the continuum, let’s take a closer look at each of the phases.
-->

更深入地了解各个阶段，

<!-- English original
<a id="sec-21"></a>
-->

<a id="sec-21"></a>

<!-- English original
### Absent
-->

### 缺失阶段

<!-- English original
In this phase, product<a id="ref-id1425"></a> functionality is the main driver for the organization, with reliability being secondary. The following characteristics denote the absent phase:

- Feature launch with high velocity is the key organizational metric and the focus for incentives.
- A majority of issues are found by users or testers. The organization is not aware of long-term reliability and availability risks.
- The organization recognizes those who work on feature or product launches through bonuses, public callouts, and promotions, but it does not reward efforts to reduce technical debt or improve production quality.
-->

在这一阶段，产品<a id="ref-id1425"></a>功能是组织的主要驱动力，可靠性是次要的。以下特征表示不存在阶段：

- 具有高速度的特色发布是关键的组织尺度和奖励的重点。
- 大多数问题由用户或测试者找到。该组织并不了解长期可靠性和可用性风险。
- 该组织通过奖金，公开点名，晋级等方式表彰那些从事特色或产品发布工作的人，但并不奖励削减技术债务或提高生产质量的努力。

<!-- English original
Having SRE involvement early in the lifecycle, even during the architecture phase (see [Chapter 7](07-SRE-Engagement-Models.md#ref-ch07)), could avoid reliability and scalability being treated as an afterthought and prevent an expensive rearchitecture or redesign in the future. Even a small investment in SRE at this stage can help ensure systems are built with the reliability, scalability, and operational capabilities needed to meet user expectations. As product adoption expands, it’s important to consider an increase in SRE engagement to maintain the production system while minimizing operational load and risk.
-->

SRE 参与生命周期早期，甚至在建筑阶段（见[第 7 章](07-sre-engagement-models.md#ref-ch07)），可以避免可靠性和可扩展性被作为事后考虑处理，并防止今后出现昂贵的重塑或重新设计。即使是在现阶段对 SRE 的小额投资，也能帮助确保系统建设具有满足用户期望所需的可靠性，可扩展性，以及操作能力。随着产品采用量的扩大，考虑增加 SRE 参与以维持生产系统，同时尽量减少操作负荷和风险是很重要的。

<!-- English original
SREs will typically prioritize their engagement with services that are business-critical or have high user impact. When a service enters a declining phase of its lifecycle, user adoption and the rate of new feature development typically decreases. This presents an opportunity to reduce SRE engagement and reallocate capacity to other priorities that are business-critical—a transition that is both expected and efficient.
-->

SRE 通常会优先安排他们与业务关键或具有较高用户影响的服务的联系。当某项服务进入其生命周期的衰落阶段时，用户的采用率和新功能开发率通常会下降。这为减少 SRE 参与和重新分配能力，使之适应其他对业务至关重要的优先事项——这是预期的和有效的过渡——提供了机会。

<!-- English original
In other words, this phase could be an intentional choice for the organization in these scenarios:

- The service is still in the incubation phase and not yet available to the public or customers.
- The service is in a declining phase, with maintenance work fully automated and feature velocity and churn at a minimum.
-->

换言之，在以下情况下，这一阶段可能是该组织的有意选择：

- 该服务仍处于孵化阶段，尚未向公众或客户提供。
- 服务处于下降阶段，维修工作完全自动化，至少具有特征速度和摇摆。

<!-- English original
<a id="sec-22"></a>
-->

<a id="sec-22"></a>

<!-- English original
### Reactive
-->

### 被动响应阶段

<!-- English original
In the<a id="ref-reactph_orgrel"></a> reactive phase, the SRE organization is focused on fixing recent outages with sporadic follow-through. Longer-term investments in fixing system issues are rare. Product development and SRE teams work independently. This phase is characterized by the following:

- SREs write postmortems for outages and create action items for tactical fixes.
- Some metrics exist, but they are not comprehensive or monitored over time.
- Heroic efforts by a few individuals or teams maintain reasonable availability.
- Developer productivity is throttled due to temporary shifts in priority due to outages.
- Feature development may be frozen for short periods of time.
-->

<a id="ref-reactph_orgrel"></a>反应阶段，SRE 组织注重用零星的跟踪方式修复近期服务中断。固定系统问题的长期投资很少。产品开发与 SRE 团队独立工作。这一阶段的特点是：

- SRE 写 事后复盘 for 服务中断 并创建用于战术修补的动作项目。
- 有一些衡量标准，但随着时间的推移，它们并不全面或监控。
- 少数个人或团队的英雄努力保持合理可用性。
- 由于服务中断 暂时转移了优先级，开发者生产力受到节制。
- 特性开发可能短期冻结。

<!-- English original
This phase is appropriate for products or projects in pre-launch or in a stable long-term maintenance phase. Due to the reactive mode of maintenance, SREs and product development teams have an increased operational load that can deter them from delivering engineering work. Since the SRE and product development teams operate in silos, the organizational health and accountability of individual teams are also impacted. Unmanaged risks and unknown deficiencies affect the health of systems. Identifying this phase and shifting the organization’s maturity into the next phase is critical to <a id="ref-id1426"></a>restoring the health of the production system.
-->

这一阶段适合在发布前或处于稳定的长期维护阶段的产品或项目。由于反应式的维护，SRE 和产品开发团队的操作负荷增加，可以阻止他们交付工程工作。由于 SRE 和产品开发团队在孤立的状态下运作，各个团队的组织健康和问责制也受到影响。未经管理的风险和未知的缺陷影响着系统的健康。确定这一阶段并将组织的成熟度转移到下一阶段对于<a id="ref-id1426"></a>恢复生产系统的健康至关重要。

<!-- English original
<a id="sec-23"></a>
-->

<a id="sec-23"></a>

<!-- English original
### Proactive
-->

### 主动预防阶段

<!-- English original
SRE has a well-defined <a id="ref-id1427"></a>engagement with the product development organization in this phase. The teams work together seamlessly, with joint ownership of production health. Regular organizational processes identify and address potential risks. The following characteristics denote this phase:

- The product development team and SRE team regularly review and prioritize risks, and the two functions work together as one unit.
- Teams proactively manage dependencies and review their reliability metrics, such as SLOs.
- Product development and SRE teams jointly own service reliability and may be on the same rotation for production support.
- The teams assess new designs for known risks and failure modes early on. Graceful degradation is a basic requirement (except where degradation cannot be applied, such as in policy-enforcing systems, where you can’t let some policies just fail open on load).
- Both SRE and product development organizations prioritize headcount and investment.
- The teams proactively look at the manual toil in the operational load and work together to automate and reduce toil.
-->

SRE 在这一阶段与产品开发组织有明确的<a id="ref-id1427"></a>接触。各团队携手无缝合作，共同掌握生产卫生工作。常规组织程序确定和处理潜在风险。以下特征表示这一阶段：

- 产品开发团队和 SRE 团队定期审查和确定风险的轻重缓急，两个职能作为一个单位共同工作。
- 团队主动管理依赖性，并审查其可靠性度量，如 SLO。
- 产品开发与 SRE 团队共同拥有服务可靠性，并可能进行相同的轮值生产支持。
- 工作队对已知风险和故障模式的新设计进行了早期评估。优雅降级是基本要求（除非无法适用退化，例如政策强制系统，你不能让某些政策在负荷上失败）。
- SRE 和产品开发组织都优先进行人头统计和投资。
- 团队在操作负荷中主动关注手册琐务，并合作实现自动化和减少琐务。

<!-- English original
Ideally, most products should be at least at this level—particularly if they have a large blast radius or are critical to the business. Once an organization’s maturity reaches this phase, it should invest in moving to the strategic phase. Taking this step will improve organizational health and morale, enabling a shift from tactical work toward more engineering-focused and innovative work.
-->

理想的情况是，大多数产品至少应该达到这一水平，特别是如果它们具有很大的影响范围或对企业至关重要。一旦一个组织的成熟程度达到这一阶段，它就应投入资金，进入战略阶段。采取这一步骤将改善组织健康和士气，使战术工作能够转向更注重工程和更具创新的工作。

<!-- English original
<a id="sec-24"></a>
-->

<a id="sec-24"></a>

<!-- English original
### Strategic
-->

### 战略阶段

<!-- English original
Organizations <a id="ref-id1428"></a>at this phase manage categories of risk via systemic changes to architectures, products, and processes. SRE engagement is similar to that in the proactive phase, but SREs engage early in product development to instill reliability principles right from the architecture and design stage. This phase is characterized by the following:

- Mature processes are inherent and ingrained in how the organization designs, operates, and develops software.
- Complexity is addressed holistically through product architecture. Dependencies are constantly reduced or improved.
- New architectures and design rewrites are prioritized to improve the reliability and/or scalability of existing systems.
- SRE and product development teams can sustain reliability and developer velocity simultaneously.
- Both teams widely celebrate quality and stability milestones.
-->

组织<a id="ref-id1428"></a>在这一阶段通过系统改变结构、产品和流程来管理各类风险。SRE 参与与主动阶段类似，但 SRE 及早参与产品开发，从结构和设计阶段就将可靠性原则注入。这一阶段的特点是：

- 成熟过程是组织设计、操作和开发软件的内在和内在因素。
- 复杂性通过产品结构得到整体解决。依赖性不断减少或改善。
- 新的架构和设计重写被优先安排，以提高现有系统的可靠性和/或可扩展性。
- SRE 和产品开发团队可以同时保持可靠性和开发者的速度。
- 两支团队都广泛庆祝质量和稳定性里程碑。

<!-- English original
The strategic phase is appropriate for services and products that require very high availability to meet business-critical needs. SRE engagement is strategic in this phase, rather than tactical, as it is in the proactive phase. As mentioned previously, this setup increases organizational health and improves morale within the SRE team through the satisfaction of delivering meaningful engineering work. The production systems have minimal or well-controlled known risks. When toil is significantly reduced, SRE involvement can be scaled down and redirected toward engagements that provide a better return on investment.
-->

战略阶段适用于非常需要可用性的服务和产品，以满足业务关键需要。SRE 接触是现阶段的战略，而不是战术，因为它处于主动阶段。如前所述，这种设置通过满足交付有意义的工程工作，提高了组织健康，提高了团队内部的士气 SRE。生产系统的风险极少或控制得当。琐务 大幅减少后，SRE 参与可以缩小规模，并转向提供更好投资回报的参与。

<!-- English original
<a id="sec-25"></a>
-->

<a id="sec-25"></a>

<!-- English original
### Visionary
-->

### 前瞻阶段

<!-- English original
An organization <a id="ref-visnph_orgrel"></a>at this phase has reached the highest level of reliability and is able to drive best practices based on its experiences and broader reliability efforts within and outside the company—for example, by writing papers and sharing knowledge. At this point, SRE can shift its focus and move to other areas that need more attention. The following characteristics denote this phase:

- Production health exists broadly across the organization. Production knowledge exists broadly across all engineers and teams.
- Systems are self-healing and can automatically recover from failures and maintain operations without human intervention.
- Architectural improvements positively impact productivity and release velocity due to reduction of maintenance work/toil.
-->

<a id="ref-visnph_orgrel"></a> 在这一阶段，一个组织达到了最高的可靠性水平，能够根据其经验和公司内外更广泛的可靠性努力，例如通过撰写论文和分享知识，推动最佳做法。此时 SRE 可以转移重点，转移到需要更多关注的其他领域。以下特征表示这一阶段：

- 整个组织广泛存在生产保健。所有工程师和团队广泛拥有生产知识。
- 系统是自我康复的，可以在没有人类干预的情况下，从故障中自动恢复并维持运行。
- 建筑改善对生产力和释放速度产生积极影响，因为维修工作减少/琐务。

<!-- English original
Very few services or products are at this level, and those that are lead the industry.
-->

很少有服务或产品处于这一级别，而且这些服务或产品是行业的主导者。

<!-- English original
Driving the maturity metrics within your organization incurs significant costs. Reaching the strategic level can take four or more years and requires significant investment across the business. Without ongoing focus and sustained investment, it is very easy for an organization to regress.
-->

贵组织内部的成熟度衡量标准需要花费大量费用。达到战略水平需要四年或更长的时间，需要在整个企业中进行大量投资。没有持续的重点和持续投资，一个组织就很容易倒退。

<!-- English original
It is important to note that the optimal maturity level for an organization can vary over time, for different reasons. While most organizations will progress along the continuum as they mature, regression is possible (e.g., from proactive to reactive) if rigor is not maintained. Furthermore, the model is not strictly linear: there are scenarios where product usage and the blast radius are contained (e.g., when the product is nearing the end of its life) and where it may be reasonable for maturity to shift between levels. Maturity metrics are neither a prescriptive list of tasks nor a set of mandated principles. The key point is that these trade-offs are intentional, based<a id="ref-id1429"></a><a id="ref-id1430"></a><a id="ref-id1431"></a> on an <a id="ref-id1432"></a>organization’s context and journey.
-->

必须指出，一个组织的最佳成熟程度可能因时间不同而不同，原因不同。虽然大多数组织将随着其成熟而沿着连续体前进，但如果不保持僵硬，则有可能出现倒退（例如从主动到被动）。此外，模型并非严格意义上的线性：有些情景是产品使用量和影响范围被控制（例如，当产品寿命接近尾声时），而成熟度在水平之间转移可能是合理的。成熟度衡量标准既不是规定性的任务清单，也不是一套法定原则。关键点是这些权衡是故意的，基于<a id="ref-id1429"></a><a id="ref-id1430"></a><a id="ref-id1431"></a>一个<a id="ref-id1432"></a>组织的背景和旅程。

<!-- English original
<a id="sec-26"></a>
-->

<a id="sec-26"></a>

<!-- English original
## Scorecards
-->

## 记分卡

<!-- English original
Scorecards are a <a id="ref-id1433"></a><a id="ref-kpi_scrcrd"></a>popular mechanism to track an organization’s key performance indicators (KPIs) and progress within a maturity matrix in the form of dashboards. They can be useful when used with care but can backfire when used naively. The intention is to condense strategic production health into quantifiable metrics that are actionable. While they are neither categorically useful nor not useful, they’re often institutionally mandated.
-->

记分卡是一种<a id="ref-id1433"></a><a id="ref-kpi_scrcrd"></a> 流行机制，用来跟踪一个组织的关键业绩指标（KPIs），以及以仪表板形式在成熟矩阵内的进展。使用时小心谨慎，但使用时天真，会起反作用。其目的是将战略生产健康浓缩为可操作的可量化的衡量标准。虽然这些计划既不明确有用，也不有用，

<!-- English original
W. Edwards Deming wrote, “It is wrong to suppose that if you can’t measure it, you can’t manage it—a costly myth.”<sup><a id="ref-id1434-marker"></a>[7](#ref-id1434)</sup> Yet, measuring can make some things easier to manage. And there’s also the risk that if you don’t measure something, it tends to become worse.
-->

W.Edwards Deming 写道 ：“ 假设你无法测量，<sup><a id="ref-id1434-marker"></a>[7](#ref-id1434)</sup>然而，测量可以使一些事情更容易管理。也存在风险，如果你不测量某物，它就会变得更糟。

<!-- English original
So, while measurement isn’t a prerequisite for management, a set of KPIs can help simplify a complex problem. They build alignment within the group on what is important and how to measure success. Agreed-upon objective metrics can reduce interpersonal conflict driven by subjective perception. If your SLOs are green, SRE and product development should not have to debate whether the service is healthy or not.
-->

如此一来，虽然衡量并不是管理的先决条件，但一套 KPIs 可以帮助简化一个复杂的问题。它们使团队内部在什么是重要和如何衡量成功方面保持一致。商定的客观衡量标准可以减少主观观念驱使的人际冲突。如果您 SLO 是绿色的，SRE 产品开发不应该对服务是否健康进行辩论。

<!-- English original
<a id="sec-27"></a>
-->

<a id="sec-27"></a>

<!-- English original
### Why Do They Fall Short?
-->

### 记分卡为何达不到预期？

<!-- English original
However, scorecards <a id="ref-id1435"></a>are not without risks. Good KPIs can be very hard to define—especially because modern production software systems are inherently complex and are often multiple levels removed from direct business outcomes like revenue or customer retention.
-->

然而，记分卡<a id="ref-id1435"></a>并非没有风险。Good KPIs 可能很难定义——特别是因为现代生产软件系统本质上是复杂的，常常是收入或客户保留等直接商业结果中去掉的多个层次。

<!-- English original
Almost all KPIs are proxy metrics. They don’t measure the elusive business performance directly but rather something that is more easily measurable. In other words, KPIs correlate with business outcomes but are not the same; 100% alignment between those two does not exist.
-->

几乎所有 KPIs 都是代理度量衡。而非更容易衡量的。换言之，KPIs 与业务结果相关，但并不相同；两者之间不存在 100%的一致。

<!-- English original
This mismatch can have negative consequences in both directions. First, leadership may “weaponize” the metrics to put pressure on the engineering teams. Teams that don’t have sufficiently good numbers may face consequences. Leaders may not be interested in understanding the situation the team is in, or why it was not in a position that allowed it to make the desired progress. “Managing by numbers” without empathy or deeper understanding undermines psychological safety and spreads fear instead of nurturing change. As Jeff Bezos once put it: “When the data and the anecdotes disagree, the anecdotes are usually right.”<sup><a id="ref-id1436-marker"></a>[8](#ref-id1436)</sup>
-->

这种不匹配现象可能给双方带来负面后果。首先，领导层可能“武器化”的衡量标准，对工程团队施加压力。人数不足的团队可能会面临后果。领导人可能不感兴趣于了解团队所处的状况，或为什么团队无法取得预期进展。“按数字管理”，没有同情心或更深刻的理解，会损害心理安全感，并散布恐惧，而不是培育变化。正如 Jeff Bezos 曾经说过的：“当数据和传闻有分歧时，传闻通常是对的。” <sup><a id="ref-id1436-marker"></a>[8](#ref-id1436)</sup>

<!-- English original
Second, teams that are not committed to the spirit of the scorecards may find opportunities to game the metrics. When you measure your CI/CD performance via deployment frequency, as the widely adopted [DORA metrics](https://oreil.ly/uLeaN) suggest, a team may choose to deploy the same binary every hour instead of releasing new binaries more often. That doesn’t actually improve CI/CD performance, but it looks great on the scorecard.
-->

第二，不致力于记分卡精神的团队可能会找到机会来游戏衡量标准。当通过部署频率来测量自己的 CI/CD 性能时，如被广泛采纳的[DORA 度量衡](https://oreil.ly/uLeaN)表示，一个团队可能选择每小时部署相同的二进制，而不是更频繁地发布新的二进制。也并不真正改善 CI/CD 的性能，

<!-- English original
[Goodhart’s law](https://oreil.ly/pwFdA), which states that “when a measure becomes a target, it ceases to be a good measure,” also applies to scorecards. When an organization treats them at face value without considering their inherent limitations and chooses to chase target numbers blindly, scorecards can do more harm than good.
-->

[Goodhart 定律](https://oreil.ly/pwFdA)，其中指出，“当某项措施成为目标时，它就不再是一项好措施”，也适用于计分卡。当一个组织在对待它们时，不考虑它们固有的局限性，选择盲目追逐目标数时，记分卡会比好更有害。

<!-- English original
Finally, a scorecard is always a selection of KPIs. You cannot measure everything. The scorecard narrows the view, and things that are not being measured may get overlooked or even entirely forgotten over time. This “tunnel vision” can be quite risky, because long-term production health may deteriorate unnoticed. When problems eventually surface, the situation is often so bad that it takes tremendous effort and time to get back on track.
-->

最后，记分卡总是选择 KPIs。你无法衡量一切。计分卡缩小了视野，没有被测量的东西可能会逐渐被忽略甚至完全被遗忘。这种“隧道远景”可能相当危险，因为长期生产健康可能恶化，而人们却对此不觉。当问题最终浮现时，情况往往如此糟糕，需要巨大的努力和时间才能回到正轨。

<!-- English original
<a id="sec-28"></a>
-->

<a id="sec-28"></a>

<!-- English original
### Why Are Scorecards Hard to Get Rid Of?
-->

### 为什么很难弃用记分卡？

<!-- English original
While a <a id="ref-id1437"></a>scorecard may not capture production health perfectly, it does provide objective facts. Discussing a number is much easier than discussing a sentiment. Scorecards can help reduce conflict and create traction for previously unmanageable production health improvement effort.
-->

虽然一个<a id="ref-id1437"></a>记分卡可能无法完美地记录生产健康，但它确实提供了客观的事实。讨论一个数字比讨论一个情绪容易得多。记分卡有助于减少冲突，并为以前无法管理的生产健康改进工作创造牵引力。

<!-- English original
Not all teams dislike them. The teams that have great numbers on the scorecard, for whatever reason, may be very proud. Often they have put in hard work to get there. Removing the scorecard without a reasonable replacement may disorient these teams. They might feel that their work is not recognized and that the organization lacks direction. This scenario can undermine morale and jeopardize future attempts at improving production health.
-->

并不是所有的队伍都不喜欢他们。计分卡上拥有大量数字的团队无论出于何种原因，都可能会非常自豪。他们常常努力去到那里。在没有合理替换的情况下取消计分卡可能会使这些团队失去方向。他们可能感到他们的工作没有得到承认，该组织缺乏方向。这种局面可能破坏士气，并破坏今后改善生产健康的努力。

<!-- English original
Finally, long-term production health is complex. Most teams do not have the time or capacity to go very deep—they are focused on other priorities, such as dealing with the latest outage or writing code for a feature request. Scorecards make a highly abstract problem tangible. A tool with limits may be better than no tool at all.
-->

最后，长期生产健康是复杂的。大多数团队没有时间或能力去深入——他们专注于其他优先事项，例如处理最新的服务中断或为一个特征请求写代码。计分卡使一个高度抽象的问题变得有形。一种有限度的工具可能比任何工具都好。

<!-- English original
Often, acknowledging the limits of scorecards and leveraging what they are good at makes more sense than blindly chasing numbers. They can be useful when used with care.
-->

通常，承认记分卡的局限性和发挥它们擅长的杠杆作用，比盲目追逐数字更有意义。使用时小心谨慎，可以有用。

<!-- English original
<a id="sec-29"></a>
-->

<a id="sec-29"></a>

<!-- English original
### Case Study: ProdEx—Google’s Production Excellence Program
-->

### 案例研究：Google 卓越生产计划 ProdEx

<!-- English original
Google SRE’s program <a id="ref-id1438"></a><a id="ref-id1439"></a><a id="ref-id1440"></a>to assess production excellence, ProdEx, demonstrates a use of scorecards in a way that minimizes their risks. The ProdEx program was created in 2015, and it has conducted over 1,900 reviews since. The tool that Google SRE built for ProdEx aggregates metrics from across production health domains in a central scorecard. These metrics include on-call workload, alerting quality, outages, postmortems, SLOs, data integrity, resource efficiency, bug hygiene, and OKR discipline. Teams supplement this data by referencing their relevant team processes and charter documents. The idea is to provide a comprehensive, high-level overview of an SRE team’s health and the state of the production services it is responsible for.
-->

Google SRE 程序 <a id="ref-id1438"></a> <a id="ref-id1439"></a> <a id="ref-id1440"></a> 评估生产优异性，ProdEx，展示了使用计分卡的方式，以尽量减少其风险。ProdEx 方案创建于 2015 年，此后共进行了 1900 多次审查。Google SRE 为 ProdEx 公司在中央计分卡中从生产健康领域获取的汇总度量衡而建的工具。这些指标包括值班工作量，告警质量，服务中断，事后复盘，SLO，数据完整性，资源效率，虫虫卫生，以及 OKR 纪律。各团队通过参考其相关团队程序和章程文件来补充这些数据。其理念是全面，高水平地概括 SRE 团队的健康和其所负责的生产服务状况。

<!-- English original
Live reviews via videoconference are held every few quarters with each SRE team using the ProdEx scorecard. Psychological safety is a key element of these reviews. The reviewers are two very senior SREs—directors or principal engineers—who are from other parts of the organization and are not part of the leadership chain responsible for the team. This organizational distance reduces the pressure on the team to “show good numbers.” The focus is on accountability without shame and coaching instead of judgment.
-->

通过视频会议进行现场审查每几个季度举行一次，每个 SRE 团队使用 ProdEx 计分卡。心理安全感是这些审查的一个关键要素。审查员是两名非常资深的 SRE——主任或主要工程师——他们来自组织其他部门，不属于负责团队的领导链。这种组织距离减少了团队“显示好数字”的压力。重点是不带羞耻感的问责制和不带判断力的辅导。

<!-- English original
While ProdEx is highly data-driven, the reviewers are trained to take the team’s context into account and to use the review conversation to enrich the picture the data is painting. The scores and action items that are the outcome of the ProdEx reviews are manually defined by the reviewers to ensure a fair assessment.
-->

虽然 ProdEx 是高度数据驱动，但审查人员接受了培训，以考虑到团队的背景，并利用审查对话来丰富数据所描绘的画面。ProdEx 审查的结果是评分和动作项目，审查者对它们进行人工界定，以确保公平评估。

<!-- English original
This combination of data and empathy has helped establish the ProdEx program as a cornerstone of the Google SRE organization’s strategic situational awareness, with Ben Treynor Sloss describing it as “one of SRE leadership’s most important bits of telemetry about the health of SRE teams.” At the same time, ProdEx remains popular with the vast majority of reviewed teams—not bad for what is essentially an audit program.
-->

数据与同情的结合有助于将 ProdEx 方案确立为 GoogleSRE 组织战略形势意识的基石，Ben Treynor Sloss 称其为“SRE 领导层对 SRE 团队健康最重要的遥测之一。与此同时，ProdEx 仍然受到绝大多数被审查团队的欢迎 — — 对本质上审计方案来说并不坏。

<!-- English original
<a id="sec-30"></a>
-->

<a id="sec-30"></a>

<!-- English original
### Effective Scorecard Use
-->

### 如何有效使用记分卡

<!-- English original
Any organization, <a id="ref-scrcrds_use"></a>regardless of size, requires some governance and change management to effect transformation. These processes vary in terms of formality, consistency, and effectiveness, but they often include some type of health check, scorecard, or maturity model.
-->

任何组织，<a id="ref-scrcrds_use"></a>无论大小，都需要一些治理和变革管理才能实现转型。这些过程在形式、一致性和有效性方面各不相同，但往往包括某种类型的健康检查、记分卡或成熟度模型。

<!-- English original
Here we discuss some firms that worked with Google Cloud Consulting to establish and grow SRE practices. They provide implementation examples that you might find useful for your own scorecard usage. Each had a desire for some type of scorecard to measure SRE progress, and variations on the scorecard model helped each achieve its goals in a way compatible with its culture and starting point.
-->

在这里我们讨论一些与 Google Cloud 咨询公司合作建立和发展 SRE 做法的公司。它们提供了执行实例，你可能会发现这些实例对自己的计分卡使用有用。每一个都希望某种计分卡来衡量 SRE 进展，计分卡模式的变化有助于每个计分卡以与其文化和起点相适应的方式实现其目标。

<!-- English original
<a id="sec-31"></a>
-->

<a id="sec-31"></a>

<!-- English original
#### Case study: Large financial services firm
-->

#### 案例研究：大型金融服务公司

<!-- English original
One of the primary barriers to wide, efficient SRE adoption in this firm was the existence of several verticals that had been in place since before its employees had computers on their desks. Any violation of these silos’ borders was an immediate alarm-raiser, and if governance of SRE transformation was to be done, each vertical wanted to own it for themselves.
-->

该公司广泛、高效地采用 SRE 的一个主要障碍是，自其雇员的办公桌上装有计算机之前就已经存在了若干垂直。任何侵犯这些仓储的边界的行为都是立即的警报，如果要进行 SRE 的治理，每个纵向都想为自己拥有。

<!-- English original
In this case, a focus on a *capabilities* model, rather <a id="ref-id1441"></a><a id="ref-id1442"></a>than a *maturity* model, proved to be the answer. Capabilities can be technical (automated rollouts, pervasive tracing), organizational (shared, reallocatable headcount between dev and SRE), operational (clear and consistent postmortem processes), or cultural (consistently blameless culture). These capabilities also lie along a developmental pathway, with some strictly dependent on developing others first. The exact constellation of necessary capabilities varies by organization and even by product, based primarily on reliability targets but also on market specifics, organizational history, and a variety of other factors.
-->

在这种情况下，将重点放在：*能力*模型，比较<a id="ref-id1441"></a><a id="ref-id1442"></a>超过*到期*模型，证明是答案。能力可以是技术（自动推出、普遍追查）、组织（dev 和 SRE 之间共享、可重新分配）、操作（清晰和一致事后复盘程序）或文化（一贯的无责文化）。这些能力也存在于发展道路上，有些能力严格依赖发展其他能力。必要的能力的确切星座因组织而异，甚至因产品而异，主要依据是可靠性目标，但也依据市场具体情况、组织历史和各种其他因素。

<!-- English original
By developing a baseline list of required capabilities to be adopted by all verticals, and then customized capabilities maps for each major product area within those verticals, we were able to incentivize verticals to adopt shared approaches to SRE, while still feeling like they had enough control and individualization to maintain their sovereignty. Scoring could then be done in terms of individual verticals’ and products’ advancement relative to their specific required capabilities, rather than on an arbitrary, linear, five-level maturity scale. This approach has encouraged individual services to iterate rapidly rather than spend their time on intra- and inter-vertical comparisons and finger-pointing.
-->

通过制定所有垂直机构采用的必要能力的基线清单，然后对这些垂直机构内每个主要产品区进行定制的能力地图，我们得以激励垂直机构采取共享的方法 SRE，同时仍然感到它们有足够的控制和个性化能力来维护其主权。然后，可以按照个人纵向和产品相对于其具体所需能力而言的进度，而不是任意的、线性的、五级成熟度尺度来进行分红。这种方法鼓励个人服务迅速进行迁移，而不是将其时间花在纵向和纵向之间的比较和指向上。

<!-- English original
<a id="sec-32"></a>
-->

<a id="sec-32"></a>

<!-- English original
#### Case study: National retail chain
-->

#### 案例研究：全国性零售连锁企业

<!-- English original
In this case, a national retailer<a id="ref-id1443"></a> was focused on improving the reliability of its internal logistics applications. Careful and controlled development of SRE practices over nearly a decade had resulted in strong results on the consumer side, but the internal applications were still owned by legacy, infrastructure-focused teams. Much of the ongoing development was handled by a few people tweaking applications written years ago by long-departed contractors.
-->

在这种情况下，一家全国性零售商<a id="ref-id1443"></a>专注于提高其内部物流应用的可靠性。SRE 近十年来，在谨慎和有控制地发展做法，在消费者方面产生了强劲的成果，但内部应用仍然由遗产，以基础设施为重点的团队所拥有。目前正在进行的开发工作大多是由一些长期离职的承包商几年前撰写的微调申请处理的。

<!-- English original
In this case, the company was not simply looking to apply new SRE approaches to old applications; they also needed to modernize, and in some cases redevelop, the applications for which they wanted to stand up reliability practices. We proposed a tandem model tying application uplift to SRE practice development, creating shared fate and tight integration between the nascent development teams and the SRE organization.
-->

在这种情况下，公司并不只是想对旧的应用应用新的 SRE 方法；它们也需要现代化，在某些情况下，需要重新开发它们想要支持的可靠性做法的应用。我们提出了一个将应用提升到 SRE 实践开发的协同模式，在新生的发展团队和 SRE 组织之间创造了共同的命运和紧密的融合。

<!-- English original
In the model we implemented, each service was compared to a template “model service,” in accordance with its criticality and usage level. This determined its current state relative to a baseline set of capabilities. For example, a “tier 1” service might require automated rollbacks and be deployed as a set of containers in the organization’s current production-standard Kubernetes environment, while a “tier 3” service might for the moment remain on legacy virtual machines.
-->

在我们实施的模型中，根据服务的重要性和使用水平，将每项服务与“模式服务”模板进行比较。这决定了相对于一套基线能力的现状。例如，" 第一级 " 服务可能需要自动化回滚，并作为一套容器部署在本组织目前的生产标准 Kubernetes 环境中，而 " 第三级 " 服务目前可能仍留在遗留的虚拟机上。

<!-- English original
A shared backlog was then created for developers and SREs to address jointly. Primary scoring was done on the basis of accomplishment of backlog items relative to the whole, individualizing the process to the specific services’ needs. Rather than SREs being seen as an outside force coming in to fix an application, they were seen as partners, particularly because they arrived with engineering time available for addressing the backlog and driving <a id="ref-id1444"></a><a id="ref-id1445"></a>applications toward the required maturity.
-->

随后为开发者创建了共享的积压，并 SRE 共同解决。初等评分是根据积压项目相对于整体的成绩进行的，使过程符合具体服务的需要。与其说 SRE 被视为一种外部力量，来修正申请，不如说他们被视为伙伴，特别是因为他们到达时有处理积压问题的工程时间，并驱动<a id="ref-id1444"></a><a id="ref-id1445"></a>申请达到要求的成熟。

<!-- English original
<a id="sec-33"></a>
-->

<a id="sec-33"></a>

<!-- English original
## Conclusion
-->

## 小结

<!-- English original
Building a mature SRE function in any organization is a multiyear endeavor. A healthy SRE culture and a working organizational structure are inherently intertwined. Ideally, they support each other.
-->

在任何组织中建立成熟的 SRE 功能都是多年的努力。健康的 SRE 文化和工作组织结构在本质上是相互交织的。理想的情况是，它们相互支持。

<!-- English original
While any successful SRE team has dedication to and expertise in reliability engineering—in addition to critical aspects of SRE culture, such as blamelessness—deep business understanding and collaboration are also important. No matter where you end up on the centralization spectrum, these tenets are essential to maximizing your SRE function’s impact and usefulness.
-->

虽然任何成功的 SRE 团队都对可靠性工程有奉献精神和专门知识——除了 SRE 文化的关键方面，如无责——深厚的商业理解和合作也很重要。无论你最终走到哪条中央集权线上，这些原则对于最大限度地发挥你的 SRE 功能的影响和作用都是必不可少的。

<!-- English original
As you implement these organizational structures, it is particularly important to keep an eye on the maturity and performance of SRE itself, the services it supports, and SRE engagements. This process can have both positive and negative consequences—if you measure the wrong aspects or the right aspects in the wrong way, it can hinder organizational development and alienate the engineers involved. Be conscious and critical about what you measure.
-->

在实施这些组织结构时，尤其重要的是要注意 SRE 本身的成熟和业绩、它所支持的服务以及 SRE 参与。这一过程既可以产生积极的后果，也可以产生消极后果——如果你以错误的方式衡量错误的方面或正确方面，它会阻碍组织发展，并疏远有关的工程师。注意并批评你测量的

<!-- English original
Since the journey is long, keeping track of progress is crucial. A maturity model can help you understand where you are, as well as next steps. SREs love data to support their decision making, so clear success metrics can help guide the journey. However, always be aware that scorecards are only proxies. While they can do a lot of good, they can also derail SRE work when taken too literally as a statement that “team A is better than team B,” dividing “winners” and “losers.” Keeping psychological safety top of mind as the most important ingredient for a healthy SRE organization will pay dividends on this journey.
-->

由于旅途漫长，跟踪进展至关重要。一个成熟模型可以帮助你了解你的位置，以及下一步。SRE 爱数据支持他们的决策，因此清晰的成功度量标准可以帮助引导旅程。然而，始终要注意记分卡只是代用。虽然他们可以做很多好事，但他们也可以让工作脱轨 SRE，因为如果被太实际地认为“A 队胜过 B 队 ” ，“ 胜者”和“输者 ”。保持心理安全感是健康组织最重要的要素 SRE，那么在这段旅程中将产生红利。

<!-- English original
## Notes
-->

## 注释

<!-- English original
<a id="ref-id1386"></a>
<sup>[1](#ref-id1386-marker)</sup> See Gene Kim et al., *The DevOps Handbook: How to Create World-Class Agility, Reliability, and Security in Technology Organizations* (IT Revolution, 2016).
-->

<a id="ref-id1386"></a>
<sup>[1](#ref-id1386-marker)</sup> 见 Gene Kim 等人，*DevOps 手册：如何创造世界级的敏捷性、可靠性和技术组织的安全*（IT 革命，2016 年）。

<!-- English original
<a id="ref-id1387"></a>
<sup>[2](#ref-id1387-marker)</sup> Melvin Conway, [“How Do Committees Invent?”](https://oreil.ly/Kz5gP), *Datamation*, 14, no. 4 (1968): 28–31.
-->

<a id="ref-id1387"></a>
<sup>[2](#ref-id1387-marker)</sup> Melvin Conway，[“各委员会如何发明？”](https://oreil.ly/Kz5gP)，*数据*，14，No. 4 （1968）：28–31。

<!-- English original
<a id="ref-id1398"></a>
<sup>[3](#ref-id1398-marker)</sup> “Shadow SRE” is an analogy to [“shadow IT”](https://oreil.ly/DZtk9), a common term of art: ad hoc IT functions that spring up in dysfunctional organizations as individual branches of the organization try to solve for their needs in a non-coordinated fashion.
-->

<a id="ref-id1398"></a>
<sup>[3](#ref-id1398-marker)</sup> “Shadow SRE”是一个类比，比作[“阴影 IT”](https://oreil.ly/DZtk9)，一个常见的艺术术语：在组织个别分支试图以不协调的方式解决其需要时，在功能失调的组织中产生的特设 IT 功能。

<!-- English original
<a id="ref-id1401"></a>
<sup>[4](#ref-id1401-marker)</sup> See [Chapter 7 of *Seeking SRE*](https://www.oreilly.com/library/view/seeking-sre/9781491978856/ch07.html), curated and edited by David N. Blank-Edelman (O’Reilly, 2018).
-->

<a id="ref-id1401"></a>
<sup>[4](#ref-id1401-marker)</sup> 见[*寻求 SRE* 第七章国家](https://www.oreilly.com/library/view/seeking-sre/9781491978856/ch07.html)，由 David N. Blank-Edelman 选编（O'Reilly，2018）。

<!-- English original
<a id="ref-id1414"></a>
<sup>[5](#ref-id1414-marker)</sup> If your team supports third-party or open source software, your setup will be different. There is still active development, but it happens outside your organization. Establishing communication channels and trust between the product development and SRE teams is equally valuable, but the approach needs to be tailored to the development model.
-->

<a id="ref-id1414"></a>
<sup>[5](#ref-id1414-marker)</sup> 如果您的团队支持第三方或开源软件，您的设置将会有所不同。仍然有积极的发展，但发生在你组织之外。建立产品开发与 SRE 团队之间的沟通渠道和信任同样有价值，但该方法需要适合开发模式。

<!-- English original
<a id="ref-id1423"></a>
<sup>[6](#ref-id1423-marker)</sup> By “leadership,” we mean an individual or group who has influence over an organization and guides it toward a shared goal.
-->

<a id="ref-id1423"></a>
<sup>[6](#ref-id1423-marker)</sup> 我们所说的“领导”是指对一个组织有影响力并指导它实现共同目标的个人或团体。

<!-- English original
<a id="ref-id1434"></a>
<sup>[7](#ref-id1434-marker)</sup> W. Edwards Deming, *The New Economics* (MIT Press, 1993), 35.
-->

<a id="ref-id1434"></a>
<sup>[7](#ref-id1434-marker)</sup> W. Edwards Deming，*《新经济学》*（麻省理工学院出版社，1993 年），第 35 页。

<!-- English original
<a id="ref-id1436"></a>
<sup>[8](#ref-id1436-marker)</sup> Roger Dooley, [“A Two-Minute Masterclass from Jeff Bezos - Five Powerful Insights”](https://oreil.ly/vvAEt), *Forbes*, December 9, 2024.
-->

<a id="ref-id1436"></a>
<sup>[8](#ref-id1436-marker)</sup> Roger Dooley，[“Jeff Bezos 的二米级大师级——五大力量洞察力”](https://oreil.ly/vvAEt)，*福布斯语 Name*，2024 年 12 月 9 日。

<!-- English original
---

[← Previous](05-SRE-Hiring-Training-and-Career-Management.md) · [Contents](00-00-Contents.md) · [Next →](07-SRE-Engagement-Models.md)
-->
