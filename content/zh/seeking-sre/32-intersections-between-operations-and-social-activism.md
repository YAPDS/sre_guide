{
  "title": "第 32 章　运维与社会行动的交汇",
  "heading": "第 32 章　运维与社会行动的交汇",
  "weight": 41,
  "translationKey": "seeking-sre/32-intersections-between-operations-and-social-activism",
  "source": "https://learning.oreilly.com/library/view/seeking-sre/9781491978856/ch32.html",
  "previous": "31-elegy-for-complex-systems",
  "following": "33-conclusion"
}

> **机器翻译**：本页为机器翻译初稿，部分内容已校订。

<!-- English original
# Chapter 32. Intersections Between Operations and Social Activism
-->

<!-- English original
<a id="ref-intersections_between_operations_and_soci"></a>
-->

<a id="ref-intersections_between_operations_and_soci"></a>

<!-- English original
<em>Emily Gorcenski and Liz Fong-Jones</em>
-->

<em>Emily Gorcenski 和 Liz Fong-Jones</em>

<!-- English original
<a id="ref-ch32.html0"></a><a id="ref-ch32.html1"></a><a id="ref-ch32.html2"></a><a id="ref-ch32.html3"></a><a id="ref-ch32.html4"></a><a id="ref-ch32.html5"></a>Measurement, risk mitigation, crisis response, and managing long-term follow-up are well-accepted parts of SRE and broadly of the discipline of software operations. We do design reviews to head issues off early, measure key service indicators, use incident management structures to manage complexity during outages, write postmortems, and guide our future work, based on what we learn. Our focus on measurement and data enables us to better advocate for users.
-->

<a id="ref-ch32.html0"></a><a id="ref-ch32.html1"></a><a id="ref-ch32.html2"></a><a id="ref-ch32.html3"></a><a id="ref-ch32.html4"></a><a id="ref-ch32.html5"></a>测量、风险缓解、危机应对和长期随访管理是 SRE 中广为接受的部分，也是软件操作学科的广泛部分。我们进行设计审查以提前解决问题，衡量关键服务指标，使用事件管理结构来管理中断期间的复杂性，编写事后复盘，并根据我们所学到的内容指导我们未来的工作。我们对测量和数据的关注使我们能够更好地为用户辩护。

<!-- English original
The collaborative, multidisciplinary approach of SRE involves coordinating many different stakeholders, and requires individuals to work together to avoid becoming overwhelmed by complexity or burned out. Managing human factors is often the most important skill that SREs learn.
-->

SRE 的协作、多学科方法涉及协调许多不同的利益相关方，并要求个人共同努力，以免被复杂性所淹没或精疲力尽。管理人为因素通常是 SRE 学习的最重要的技能。

<!-- English original
But our job as engineers does not stop purely with adherence to Service-Level Objectives (SLOs). A service that does a reliable job of harming people, exacerbating injustices, or excluding marginalized groups is not a service worth building and maintaining. Technology is poised to change the world, for good or for ill, and engineers of all kinds share a responsibility to ensure that their work is “for the public good” and “does not diminish quality of life, diminish privacy, or harm the environment.”<sup><a id="ref-ch32fn1-marker"></a>[1](#ref-ch32fn1)</sup>
-->

但我们作为工程师的工作并不纯粹是为了遵守服务等级目标 (SLO)。一项可靠的工作是伤害人们、加剧不公正或排除边缘化群体的服务不是值得建立和维护的服务。技术有望改变世界，无论好坏，各种工程师都有责任确保他们的工作是“为了公共利益”，“不会降低生活质量，减少隐私或危害环境”。<sup><a id="ref-ch32fn1-marker"></a>[1](#ref-ch32fn1)</sup>

<!-- English original
Therefore, we must turn our attention to <em>how</em> we ensure that our work is just and serves the public interest. Fortunately, successful activism for social change requires the same skills of measurement, risk mitigation, crisis response, and managing follow-up as SREs have honed through our professional practice. We can apply these skills to advocating for justice in the products we build, the broader industries we work in, and the communities we live in.
-->

因此，我们必须将注意力转向<em>如何</em>确保我们的工作是公正的，并符合公众利益。幸运的是，成功的社会变革激进主义需要与 SRE 通过我们的专业实践相同的衡量技能、风险缓解、危机应对和管理跟进技能。我们可以将这些技能应用到在我们制造的产品、我们工作的更广泛的行业以及我们所居住的社区中倡导正义。

<!-- English original
In this chapter, we provide an overview of how social activism movements such as those that Emily participated in as an antiracist organizer in Charlottesville, Virginia, collectively organize; describe their similarities to SRE; and then suggest ways to participate in social change that is meaningful to readers according to their own principles, both in the spheres of technology and the broader world. Emily approaches this case study from the perspective of an activist in tech and data ethics and who lives in a city where a deep legacy of anti-Black racism has left enduring scars. Liz’s career as an SRE has included forays into product inclusion and working-conditions advocacy, for which SRE skills better prepared her. Through this case study, we also see how activists have learned similar lessons as SREs about scaling incident response, developing empathy, and managing burnout.
-->

在本章中，我们概述了社会激进主义运动，例如弗吉尼亚州夏洛茨维尔作为反种族主义组织者参与的社会活动，如何集体组织；描述它们与 SRE 的相似之处；然后根据自己的原则，在技术领域和更广泛的世界中提出对读者有意义的社会变革的建议方式。艾米丽从技术和数据伦理活动家的角度处理这个案例研究，他生活在一个反黑人种族主义的深厚遗产留下了持久伤痕的城市。Liz 作为 SRE 的职业生涯包括涉足产品包容性和工作条件宣传，SRE 技能为她做好了更好的准备。通过这个案例研究，我们还看到活动人士如何从 SRE 中学到与 SRE 类似的教训，了解如何扩展事件响应、培养同理心和管理倦怠。

<!-- English original
<a id="ref-beforecomma_duringcomma_after"></a>
-->

<a id="ref-beforecomma_duringcomma_after"></a>

<!-- English original
## Before, During, After
-->

## 之前，期间，之后

<!-- English original
> <a id="ref-idm45637748614840"></a><em>But Mousie, thou art no thy-lane,</em>
>
> <em>In proving foresight may be vain:</em>
>
> <em>The best laid schemes o’ Mice an’ Men</em>
>
> <em>Gang aft agley,</em>
>
> <em>An’ lea’e us nought but grief an’ pain,</em>
>
> <em>For promis’d joy!</em>
>
> Robert Burns, “To a Mouse”
-->

> <a id="ref-idm45637748614840"></a><em>但莫西，你不是你的车道，</em>
>
> <em>在证明先见之明可能是徒劳的：</em>
>
> <em>最好的布置方案</em>
>
> <em>团伙后，</em>
>
> <em>安然无恙，只不过是悲伤和痛苦，</em>
>
> <em>为了快乐！</em>
>
> Robert Burns，“对一只老鼠”

<!-- English original
<a id="ref-idm45637748623656"></a>To an outsider, the roles and responsibilities of organizers and engineers might not appear to have much in common. When we see media coverage of protest movements, strikes, and other popular demonstrations, we witness the result of weeks or months of behind-the-scenes labor. Political organization often relies on the tireless efforts of experienced people with diverse skills. But, just as developers cannot build a product requiring no operations, even talented planners with broad skills cannot foresee every possible circumstance. Good organizers, like good engineers, will not optimize for the elimination of errors in the moment, but rather position themselves to build resilient structures that will respond most effectively when unforeseen breakdowns occur.
-->

<a id="ref-idm45637748623656"></a>对于局外人来说，组织者和工程师的角色和责任似乎没有太多共同点。当我们看到媒体对抗议运动、罢工和其他流行示威的报道时，我们见证了数周或数月的幕后劳动的结果。政治组织通常依赖于经验丰富的具有不同技能的人的不懈努力。但是，正如开发人员无法构建不需要操作的产品一样，即使是具有广泛技能的有才华的规划师也无法预见到每一种可能的情况。优秀的组织者，就像优秀的工程师一样，不会针对当下的错误进行优化，而是将自己定位为建立弹性结构，以便在发生不可预见的故障时做出最有效的反应。

<!-- English original
The workflows of political organization can be examined through the same lens as those of software engineering. These efforts are often broken down into pre-action, action, and post-action phases, much like software engineering cycles can contain sprint planning and launch preparation, development and deployment, and retrospective phases. Larger demonstrations, like major software releases, are often built up through series of smaller, more granular efforts leading up to the main event.
-->

政治组织的工作流程可以通过与软件工程相同的视角进行检查。这些努力通常分为行动前、行动和行动后阶段，就像软件工程周期可以包含冲刺计划和启动准备、开发和部署以及回顾阶段一样。较大的演示，如主要软件版本，通常是通过一系列较小、更精细的工作来建立的，导致主事件发生。

<!-- English original
<a id="ref-creating_the_perfect_plan"></a>
-->

<a id="ref-creating_the_perfect_plan"></a>

<!-- English original
### Creating the Perfect Plan
-->

### 创建完美计划

<!-- English original
<a id="ref-idm45637748612072"></a>All efforts must begin somewhere, and planning is a critical aspect of designing, building, and launching anything, whether it be a piece of software or an advocacy campaign.
-->

<a id="ref-idm45637748612072"></a>所有的努力都必须从某个地方开始，规划是设计、构建和推出任何东西的关键方面，无论是软件还是宣传活动。

<!-- English original
Political actions are the result of tireless dedicated hours spent planning, organizing, staging, and coordinating people, groups, institutions, and resources. The problems organizers of these events face will be familiar to any engineering manager: asymmetric distribution of talents, scarce resources (usually in terms of time, money, and labor), contingency planning, and so forth.
-->

政治行动是在计划、组织、分期和协调人员、团体、机构和资源方面的不懈投入时间的结果。这些活动的组织者面临的问题将是任何工程经理都熟悉的：人才分配不对称，资源稀缺（通常在时间、金钱和劳动力方面）、应急计划等。

<!-- English original
In the summer of 2017, local political activists in Charlottesville became acutely aware of these planning issues. In June of that year, the community learned of the two major events that would go on to shock the community: the Ku Klux Klan rally on July 8, and the “Unite the Right” rally on the weekend of August 12. Charlottesville is a small city with an even smaller activist community; the task of planning nonviolent counter-demonstrations for these events fell to a few dozen people. The local community knew that the August 12 Unite the Right rally would be bigger, more dangerous, and potentially more violent than the KKK rally. As a result, local activist organizations spent very little time preparing for July 8 until just a few days before.
-->

2017 年夏天，夏洛茨维尔的当地政治活动家敏锐地意识到这些规划问题。同年 6 月，社区了解到将继续震惊社区的两个重大事件：7 月 8 日的三 K 党集会，以及 8 月 12 日周末的“团结右翼”集会。夏洛茨维尔是一个小城市，活动社区更小；为这些事件计划非暴力反示威的任务落到了几十人身上。当地社区知道，8 月 12 日的团结右翼集会会比 KKK 集会更大、更危险，而且可能更暴力。结果，当地的激进组织花很少的时间为 7 月 8 日做准备，直到几天前。

<!-- English original
Nevertheless, organizers were able to quickly marshal community resources and scale operations to oppose the KKK. By engaging with groups and organizations rather than individuals, planners could delegate critical work to people who were not necessarily central to the planning process. This work included preparing and transporting food, water, and other wellness needs (to prevent hypoglycemia and dehydration); planning legal support in the event of arrests; preparing medical and mental health support; creating and distributing educational materials; in-action communication/coordination training; offsite support (from those not in physical attendance at the rally); social media monitoring; press and conventional media engagement; and more.
-->

尽管如此，组织者能够迅速组建社区资源和规模行动以反对 KKK。通过与团体和组织而不是个人接触，规划者可以将关键工作委派给不一定是规划过程核心的人。这项工作包括准备和运输食物、水和其他健康需求（以防止低血糖和脱水）；在逮捕时计划法律支持；准备医疗和心理健康支持；创建和分发教育材料；行动中的沟通/协调培训；场外支持（来自不参加集会的人）；社交媒体监控；新闻和传统媒体参与；还有更多。

<!-- English original
Many of these efforts have parallels in the engineering world: we coordinate meals for our engineers on release day; we prepare legal teams to review copy and terms of service; we create documentation and prepare marketing materials; we have external and internal comms plans; we staff people to watch Twitter to track social trends and identify bugs; and we work with the media to ensure product launches receive appropriate coverage. Indeed, the modern project manager has a very similar role to the modern political organizer.
-->

其中许多努力在工程领域具有相似之处：我们在发布日为我们的工程师协调膳食；我们准备法律团队审查副本和服务条款；我们创建文档并准备营销材料；我们有外部和内部通讯计划；我们让人们观看 Twitter 以跟踪社交趋势并识别错误；我们与媒体合作，以确保产品发布获得适当的报道。事实上，现代项目经理的角色与现代政治组织者非常相似。

<!-- English original
However, activists often speak fondly of nonhierarchical organizing models. This may seem odd to engineers accustomed to being held accountable by managers, shareholders, clients, and teammates. It is important to note that a lack of hierarchy does not necessarily imply a lack of accountability. In fact, by holding organizations rather than individuals accountable for specific, measurable tasks, activists are often able to get work done through the process of <em>coalition-building</em>. A central element to this concept is an implicit understanding that not every organization will share every outlook or value, but that in the context of the present struggle, the organizations occupy enough common ground to get work done.
-->

然而，活动家经常喜欢非等级组织模式。对于习惯于被经理、股东、客户和队友追究责任的工程师来说，这似乎很奇怪。需要注意的是，缺乏等级并不一定意味着缺乏问责制。事实上，通过让组织而不是个人对特定的、可衡量的任务负责，活动家通常能够通过<em>联盟建设</em>。这一概念的一个核心要素是一种隐含的理解，即并非每个组织都会分享每一个观点或价值，但在当前斗争的背景下，这些组织拥有足够的共同点来完成工作。

<!-- English original
A common model used by activists is a <em>spokescouncil.</em> In this model, organizations are held accountable to their commitments as groups, rather than individuals. The organizations involved are each represented by a <em>spokesperson</em>, who shares their concerns, needs, and capabilities, and receives those of other organizations, as well. When this model operates well, each organization is able to voice its concerns and offer its best gifts, even when some of those are in conflict with other groups. Structuring responsibility and action around groups, rather than individuals, helps avoid placing the blame on specific people in what is sure to be a high-stress, often dangerous or deadly, environment. Importantly, it empowers autonomy and allows people to work most closely with those in whom they trust the most.
-->

活动家使用的常见模型是 <em>SpokesCouncil。</em> 在这个模型中，组织对他们作为团体而不是个人的承诺负责。所涉及的组织各由 <em>Spokesperson</em> 代表，分享他们的担忧、需求和能力，并接受其他组织的关注。当这种模式运作良好时，每个组织都能够表达自己的担忧并提供最好的礼物，即使其中一些组织与其他团体发生冲突。围绕团体而不是个人构建责任和行动有助于避免将责任归咎于特定的人，因为它肯定是一个高压力，通常是危险或致命的环境。重要的是，它赋予了自主权，并允许人们与他们最信任的人最密切地合作。

<!-- English original
<a id="ref-principles_of_organizing"></a>
-->

<a id="ref-principles_of_organizing"></a>

<!-- English original
### Principles of Organizing
-->

### 组织原则

<!-- English original
<a id="ref-idm45637748601544"></a><a id="ref-idm45637748590536"></a>In 2008, activists organizing protests against the Republican National Convention in St. Paul, Minnesota, developed a set of operating guidelines to encourage disparate groups to work toward a common goal. <a id="ref-idm45637748590840"></a>Known now as the St. Paul Principles,<sup><a id="ref-ch32fn2-marker"></a>[2](#ref-ch32fn2)</sup> these guidelines seek to aid coalition building. Although one may not agree with the politics of their originators, the St. Paul Principles generally provide a set of guardrails for preparing for high-stress, high-conflict scenarios. The four principles are as follows:
-->

<a id="ref-idm45637748601544"></a><a id="ref-idm45637748590536"></a>2008 年，在明尼苏达州圣保罗组织抗议共和党全国代表大会的活动人士制定了一套运营指南，以鼓励不同的团体朝着共同目标努力。<a id="ref-idm45637748590840"></a>现在被称为圣保罗原则，<sup><a id="ref-ch32fn2-marker"></a>[2](#ref-ch32fn2)</sup> 这些准则旨在帮助建立联盟。尽管一个人可能不同意他们的发起人的政治，但圣保罗原则通常为准备高压力、高冲突的场景提供了一套护栏。四项原则如下：

<!-- English original
- Our solidarity will be based on respect for a diversity of tactics and the plans of other groups.
- The actions and tactics used will be organized to maintain a separation of time or space.
- Any debates or criticisms will stay internal to the movement, avoiding any public or media denunciations of fellow activists and events.
- We oppose any state repression of dissent, including surveillance, infiltration, disruption, and violence. We agree not to assist law enforcement actions against activists and others.
-->

- 我们的团结将基于对多样化策略和其他群体计划的尊重。
- 使用的行动和策略将被组织起来以保持时间或空间的分离。
- 任何辩论或批评都将留在运动的内部，避免公众或媒体对其他活动家和事件的谴责。
- 我们反对任何国家对异议的压制，包括监视、渗透、破坏和暴力。我们同意不协助对活动人士和其他人的执法行动。

<!-- English original
Although the vast majority of the services we operate as SREs are not as life-or-death critical as situations encountered by protesters, they still have immense impact upon the world. Therefore, we similarly need to ensure that we have psychological safety (see [Chapter 27](27-psychological-safety-in-sre.md#ref-psychological_safety_in_sre)), have trust among our teams, and have planned out how we will bring chaotic situations under control.
-->

尽管我们作为 SRE 运营的绝大多数服务不像抗议者遇到的情况那样危急，但它们仍然对世界产生巨大影响。因此，我们同样需要确保我们有心理安全（参见 [第 27](27-psychological-safety-in-sre.md#ref-psychological_safety_in_sre) 章），在我们的团队中保持信任，并计划我们将如何控制混乱局势。

<!-- English original
<a id="ref-principles_1_and_2_left_parenthesisinterf"></a>
-->

<a id="ref-principles_1_and_2_left_parenthesisinterf"></a>

<!-- English original
#### Principles 1 and 2 (interfaces and incident command)
-->

#### 原则 1 和 2（接口和事件命令）

<!-- English original
<a id="ref-idm45637748594440"></a>SREs can interpret the first two principles as an equivalent to our understanding that teams need to respect one another’s scope of responsibilities and plans. In incident management, each individual is empowered with a specific scope, and random freelancing outside of the parameters of engagement is discouraged. In organizing, this often means keeping your tactics and actions physically separated from others’ so as to contain risks.
-->

<a id="ref-idm45637748594440"></a>SRE 可以将前两个原则解释为等效于我们的理解，即团队需要尊重彼此的责任范围和计划。在事件管理中，每个人都有一个特定的范围，不鼓励在参与参数之外的自由职业者。在组织中，这通常意味着将您的战术和行动与他人分开，以遏制风险。

<!-- English original
Model-View-Controller paradigms, virtual machines, containers, and microservices are all highly specific variations on this theme. SREs define clear interfaces between, and SLOs for, systems and ensure that each component has a specific role, to avoid a tangled web of interdependencies or dependence upon implementation details. The operational principle is of isolation of the consequence of failures.
-->

模型-视图-控制器范式、虚拟机、容器和微服务都是这个主题的高度具体的变体。SRE 为系统定义了清晰的接口，并确保每个组件具有特定的作用，以避免相互依赖或依赖于实现细节的纠结网络。操作原理是对故障的结果进行隔离。

<!-- English original
<a id="ref-principles_3_and_4_left_parenthesisblamel"></a>
-->

<a id="ref-principles_3_and_4_left_parenthesisblamel"></a>

<!-- English original
#### Principles 3 and 4 (blameless retrospectives and psychological safety)
-->

#### 原则 3 和 4（无责备的回顾和心理安全）

<!-- English original
<a id="ref-idm45637748573320"></a><a id="ref-idm45637748579096"></a>The parallels of Principles 3 and 4 to SRE lie in how we approach postmortems and blameless interactions with each other during and after an incident. We must agree to avoid blameful behavior and keep our discussions about how to prevent future failures constructive. If we do not foster this atmosphere of collaboration, our colleagues will be unable to fully trust one another and we will fail.
-->

<a id="ref-idm45637748573320"></a><a id="ref-idm45637748579096"></a>原则 3 和 4 与 SRE 的相似之处在于我们如何在事件期间和之后处理事后复盘和无可指责的互动。我们必须同意避免责备行为，并继续讨论如何防止未来的失败具有建设性。如果我们不培养这种合作氛围，我们的同事将无法完全信任彼此，我们将失败。

<!-- English original
Principle 3 involves acknowledging the realities that people are susceptible to the outside world. Our teams, coalitions, companies, and communities must be aware of this in the lead-up to major events. Solidarity is the goal, even when things go badly. Honoring the good-faith commitments of our teammates or comrades is necessary. In practice, upholding Principle 3 means that hard discussions are often required early and often, before the magnitude of failure makes it more difficult to keep the underlying issues private. This can be a very unpleasant process, and it has sundered many a relationship in organizing spaces. Managing interpersonal conflict is universally challenging.
-->

原则 3 涉及承认人们对外部世界易感的现实。我们的团队、联盟、公司和社区必须在重大事件发生前意识到这一点。团结是目标，即使事情变得糟糕。尊重我们的队友或同志的善意承诺是必要的。在实践中，坚持原则 3 意味着在失败的严重性使潜在问题更难以保密之前，通常需要早期和经常需要进行艰苦的讨论。这可能是一个非常不愉快的过程，它已经破坏了组织空间的许多关系。管理人际冲突具有普遍的挑战性。

<!-- English original
To activists, it is critically important to manage interpersonal conflicts <em>before</em> the action. Life-altering outcomes are expected in political activism; in the worst of cases, lives have been lost. Activists must be able to trust one another and must be held accountable to one another. Proper preparation will instill a clarity of roles so that individual actors can focus on their own responsibilities to avoid making chaotic situations worse.
-->

对于活动家来说，在行动之前管理人际冲突 <em>在</em> 行动之前至关重要。预计政治激进主义会改变生活的结果；在最坏的情况下，生命已经丧失。活动家必须能够相互信任，并且必须相互负责。适当的准备将灌输角色的清晰度，以便个别参与者可以专注于自己的责任，以避免使混乱的情况变得更糟。

<!-- English original
<a id="ref-managing_crisis_responding_when_things_br"></a>
-->

<a id="ref-managing_crisis_responding_when_things_br"></a>

<!-- English original
### Managing Crisis: Responding When Things Break Down
-->

### 管理危机：当事情发生故障时做出回应

<!-- English original
<a id="ref-ch32.html6"></a><a id="ref-ch32.html7"></a>Despite the best planning and best intentions, reality is messy. Indeed, the purpose of planning is less about having a prescribed set of behaviors with foreseeable outcomes and more about developing the habits, intentions, and trust to drive a dynamic scenario toward the most favorable result.
-->

<a id="ref-ch32.html6"></a><a id="ref-ch32.html7"></a>尽管有最好的计划和最好的意图，但现实是混乱的。事实上，计划的目的与其说是拥有一套具有可预见结果的规定行为，不如说是培养习惯、意图和信任，以推动动态情景朝着最有利的结果发展。

<!-- English original
<a id="ref-handling_chaos_contrast_in_responses_duri"></a>
-->

<a id="ref-handling_chaos_contrast_in_responses_duri"></a>

<!-- English original
#### Handling chaos: contrast in responses during the July 8 KKK rally
-->

#### 处理混乱：7 月 8 日 KKK 集会期间的反应对比

<!-- English original
On July 8 in Charlottesville, almost 2,000 community members arrived at Justice Park to oppose the messages of bigotry and hate being brought to the Charlottesville community by 50 or so members of the Loyal White Knights of the Ku Klux Klan. The vast majority of these counter-demonstrators did not attend planning sessions and did not train for the event. As a result, organizers could not coordinate their actions and responses. In technology terms, the community counter-demonstrators were our customers of our process, behaving in often inscrutable and frustrating ways. But this behavior was not entirely unpredictable.
-->

7 月 8 日，在夏洛茨维尔，近 2,000 名社区成员抵达正义公园，反对 50 名忠诚的白骑士的忠诚白骑士将偏执和仇恨的信息带到夏洛茨维尔社区。这些反示威者中的绝大多数没有参加计划会议，也没有为活动进行培训。因此，组织者无法协调他们的行动和反应。在技术方面，社区反示威者是我们流程的客户，其行为常常令人难以理解和令人沮丧。但这种行为并非完全不可预测。

<!-- English original
Local activists prepared for the community response through role differentiation and relied on experience with managing (potentially angry and violent) crowds. Activists came prepared with extra banners and signs for people to carry. Outreach volunteers distributed educational materials explaining elements of social justice and activism. And chant-leaders corralled and led the crowd in ways that ensured that large gatherings of people didn’t linger long, avoiding violent encounters on a hot summer day.
-->

当地活动家通过角色分化为社区做出准备，并依靠管理（可能愤怒和暴力）的人群的经验。活动人士准备了额外的横幅和标志供人们携带。外展志愿者分发了解释社会正义和激进主义元素的教育材料。圣歌领袖们以确保大群人的聚会不会持续多久、避免在炎热的夏日发生暴力相遇的方式带领人群。

<!-- English original
Additionally, activists had a plan for civil disobedience and prepared to physically blockade the KKK from entering the park by standing in front of the entrance and interlocking arms. Blockading, an act of unlawful but nonviolent resistance, is a long-standing tradition in the movement for social justice. Local organizers alone were not enough to accomplish the task, but by inspiring impassioned local counter-demonstrators to join the picket, the community realized an effective action of civil disobedience.<sup><a id="ref-ch32fn3-marker"></a>[3](#ref-ch32fn3)</sup>
-->

此外，活动人士有一个公民不服从的计划，并准备通过站在入口和互锁的手臂前进行物理封锁 KKK 进入公园。封锁是一种非法但非暴力抵抗的行为，是社会正义运动的长期传统。仅当地组织者不足以完成这项任务，但通过激励热情洋溢的当地反示威者加入纠察队，社区实现了公民不服从的有效行动。<sup><a id="ref-ch32fn3-marker"></a>[3](#ref-ch32fn3)</sup>

<!-- English original
The counter-demonstration on July 8 was initially peaceful and effective. At one point during the afternoon, almost everything was operating perfectly according to plan.<sup><a id="ref-ch32fn4-marker"></a>[4](#ref-ch32fn4)</sup> Media team members were giving interviews, education and outreach team members were distributing materials and holding conversations about social justice and the racial history of Charlottesville, and the snack squad was distributing protein bars and bottled water to keep people fed and hydrated. For the moment, it appeared as though the afternoon would pass without major incident.
-->

7 月 8 日的反示威是和平而有效的。在下午的某个时间点，几乎一切都按计划完美运行。<sup><a id="ref-ch32fn4-marker"></a>[4](#ref-ch32fn4)</sup> 媒体团队成员正在接受采访，教育和外展团队成员分发材料并就社会正义和夏洛茨维尔的种族历史进行对话，零食小队正在分发蛋白质棒和瓶装水，以保持人们的食物和水分。就目前而言，似乎下午将过去，没有重大事件。

<!-- English original
But after the KKK departed, the heavily armed and armored police turned on the crowd. Within minutes of the Klan’s departure, police declared an unlawful assembly. Shortly after, the police deployed tear gas against the peaceful crowd, injuring bystanders, media, and several of their own officers in the process.
-->

但在 KKK 离开后，全副武装和装甲的警察向人群发起了攻击。在三 K 党离开后的几分钟内，警方宣布举行非法集会。不久之后，警察在和平的人群中使用催泪瓦斯，在此过程中伤害了旁观者、媒体和他们自己的几名警官。

<!-- English original
Organizers had to pivot rapidly to address a situation with increasing tension to keep it from spiraling out of control. An injured and immobilized counter-protester was in the path of advancing riot police. People who had been arrested earlier in the day had been processed and released and were seeking their friends and loved ones amidst the confusion. Uncertain and confusing messages were being exchanged as people were trying to figure out what was happening.
-->

组织者必须迅速转向解决紧张局势日益加剧的局势，以防止其失控。一名受伤和固定的反抗议者正朝着推进防暴警察的道路前进。当天早些时候被捕的人已被处理和释放，并在混乱中寻找他们的朋友和亲人。当人们试图弄清楚发生了什么时，不确定和令人困惑的信息正在被交换。

<!-- English original
This pattern may be familiar to any SRE who has experienced a system in crisis. Seemingly smooth operations suddenly fail. Alerting fires a storm of pages at on-callers. Incident response is spun up. There is no way to stop time to fix the issue in place, and the longer the outage lasts, the more disappointed our customers become.
-->

任何经历过危机系统的 SRE 都可能熟悉这种模式。看似平稳的操作突然失败。告警会向呼叫者发出一连串的寻呼机告警。事件响应被启动。没有办法停止解决问题的时间，服务中断持续的时间越长，我们的客户就越失望。

<!-- English original
Managing crisis response is a skill unto itself. The ability to triage information, prioritize work tasks, and handle communication is critical to successful crisis recovery. An after-action report commissioned by the City of Charlottesville<sup><a id="ref-ch32fn5-marker"></a>[5](#ref-ch32fn5)</sup> identified several issues with the police response, including a lack of interagency communication and unclear chains of command. Lacking proper oversight, an officer without the authorization to do so gave the order to deploy three tear gas grenades into the crowd. When confronted by his superiors about this decision, the officer who gave the order exclaimed, “You are damn right I gassed them; it needed to be done!”
-->

管理危机应对本身就是一项技能。分类信息、优先处理工作任务和处理沟通的能力对于成功的危机恢复至关重要。夏洛茨维尔市<sup><a id="ref-ch32fn5-marker"></a>[5](#ref-ch32fn5)</sup> 委托的一份行动后报告确定了警方反应的几个问题，包括缺乏机构间沟通和不明确的指挥链。由于缺乏适当的监督，一名未经授权的军官下令将三枚催泪弹气手榴弹部署到人群中。当他的上级就这个决定与他的上级对质时，下达命令的军官惊呼道：“你说得对，我把他们弄脏了；这需要做！”

<!-- English original
The impact of this decision had unintended long-lasting impacts: in trying to escape the noxious fumes, three counter-demonstrators covered their faces with t-shirts and bandanas and were consequently arrested on felony masking charges.<sup><a id="ref-ch32fn6-marker"></a>[6](#ref-ch32fn6)</sup>
-->

这一决定的影响产生了意想不到的长期影响：在试图逃避有害烟雾时，三名反示威者用 T 恤和头巾遮住了脸，因此因掩盖罪名被捕。<sup><a id="ref-ch32fn6-marker"></a>[6](#ref-ch32fn6)</sup>

<!-- English original
The July 8 KKK rally showed in great relief the differences between proper and improper response. While activists were able to handle the rapidly escalating scenario, providing medical aid to people, clearing vulnerable adults and children from the tear gas, and providing support to arrestees, the police response demonstrated poor communication and a lack of ability to process dynamic information in real time.
-->

7 月 8 日的 KKK 集会显着地展示了正确和不正确反应之间的差异。虽然活动人士能够处理快速升级的情况，为人们提供医疗援助，清除易受催泪瓦斯的成年人和儿童，并为被捕者提供支持，但警方的反应表明沟通不畅，缺乏实时处理动态信息的能力。

<!-- English original
<a id="ref-preparing_for_the_worst_handling_terror_a"></a>
-->

<a id="ref-preparing_for_the_worst_handling_terror_a"></a>

<!-- English original
#### Preparing for the worst: handling terror at Unite the Right
-->

#### 为最坏的情况做准备：在团结右翼处理恐怖

<!-- English original
During Unite the Right, a terrible and tragic event occurred when <a id="ref-idm45637748549416"></a>James Alex Fields allegedly attacked a crowd of counter-demonstrators with his car,<sup><a id="ref-ch32fn7-marker"></a>[7](#ref-ch32fn7)</sup> killing Charlottesville resident <a id="ref-idm45637748547672"></a>Heather Heyer and injuring 35 others in an apparent act of white-supremacist terror.
-->

在团结右翼期间，当 <a id="ref-idm45637748549416"></a>James Alex Fields 用他的汽车袭击了一群反示威者时，发生了一场可怕而悲惨的事件，<sup><a id="ref-ch32fn7-marker"></a>[7](#ref-ch32fn7)</sup> 杀死了夏洛茨维尔的居民 <a id="ref-idm45637748547672"></a>Heather Heyer 和其他 35 人受伤在一个明显的白人至上主义恐怖行为中。

<!-- English original
The attack occurred when an antifascist crowd marched up Fourth Street SE, several blocks away from the rally, in a “victory march” celebrating the fact that the authorities had shut down the rally after hours of brutal street violence. Because of the expected crowd size, Fourth Street SE was supposed to be closed all day; the street should have been blocked off to any vehicle traffic and open to pedestrians. These road closures were well-publicized before the event; in the moments prior to the attack, local activists were trying to move the march off of Water Street, which was open to traffic, and onto Fourth Street SE for safety and to avoid potential police escalation.
-->

袭击发生时，一群反法西斯主义者在距离集会几个街区的地方游行，这是一场“胜利游行”，庆祝当局在经历了数小时的残酷街头暴力后关闭了集会。由于预期的人群规模，第四街 SE 应该整天关闭；这条街应该被任何车辆交通封锁并向行人开放。这些道路封闭在活动开始前得到了广泛的宣传；在袭击发生前的那一刻，当地活动人士正试图将游行从通往交通的水街移开，并进入第四街 SE 以确保安全并避免潜在的警察升级。

<!-- English original
Although this event made national news due to Heyer’s death and the overt Nazi imagery present throughout the weekend, there are elements of the story that the public has overlooked. The crowd that Fields attacked had many experienced political activists who have been through dramatic, chaotic, and violent events before.
-->

尽管由于海尔的去世和整个周末出现的公开纳粹形象，这一事件成为全国新闻，但公众忽视了故事的一些元素。菲尔兹袭击的人群有许多经验丰富的政治活动家，他们以前经历过戏剧性、混乱和暴力的事件。

<!-- English original
Immediately following the incident, dozens of injured people were left lying on the street. Well-trained medics immediately began to render emergency care while other activists helped clear the street to make way for ambulances and other first responders. But other skills in that moment proved just as critical.
-->

事件发生后，数十名受伤人员立即躺在街上。训练有素的医务人员立即开始提供紧急护理，而其他活动人士则帮助清理街道，为救护车和其他急救人员让路。但那一刻的其他技能被证明同样重要。

<!-- English original
One of the cars damaged in the attack contained young children; preschool teachers in the crowd were able to calm and protect them while their parents received medical care. Clergy members nearby immediately ran toward the attack to provide comfort and support in a moment of deep trauma and uncertainty. And activists used their large banners and signs to create a “medic wall” that helped protect the privacy and safety of the injured. Each person had a job and each person had to do that job. Without that preparedness and that sense of trust, it is certain that the aftermath of the attack would have been far worse.
-->

其中一辆在袭击中受损的汽车载有幼儿；当他们的父母接受医疗护理时，人群中的学前教师能够平静和保护他们。附近的神职人员立即奔向袭击，在深深的创伤和不确定性的时刻提供安慰和支持。活动人士使用他们的大横幅和标志来创建一个“医疗墙”，帮助保护伤者的隐私和安全。每个人都有一份工作，每个人都必须做这项工作。如果没有这种准备和信任感，可以肯定的是，袭击的后果会更糟。

<!-- English original
Although the average SRE (hopefully) does not have to prepare for armed engagement with private militias and neo-Nazi terrorists, the parallels are nevertheless easy to draw. The success or failure of a company can depend on the ability to deliver on its promises. Failures in critical services can lead to millions or billions of dollars in productivity losses. As “Internet of Things” development continues and we integrate connected technology into spaces like healthcare, transportation, and more, it does not require a stretch of the imagination to envision an environment when reliability that deviates from the specification literally leads to life-or-death outcomes. As in activism, proper planning and preparation in the form of incident management protocols and predeveloped safeguards are necessary to be ready to address crisis situations.
-->

尽管普通 SRE（希望）不必为与私人民兵和新纳粹恐怖分子的武装接触做好准备，但这些相似之处仍然很容易得出。公司的成败可能取决于兑现承诺的能力。关键服务的失败可能导致数百万或数十亿美元的生产力损失。随着“物联网”的发展，我们将互联技术整合到医疗保健、交通等领域，不需要一段时间的想象力来设想一个偏离规范的可靠性实际上会导致生死攸关的环境。与激进主义一样，以事件管理协议和预先制定的保障措施的形式进行适当的规划和准备是准备好应对危机情况的必要条件。

<!-- English original
In the independent review of the Unite the Right rally, investigators found that Fourth Street was guarded only by a single police school resource officer. When police declared an unlawful assembly and cleared the park, rally-goers and counter-protesters were forced to disperse in the direction of Fourth Street. The officer, fearing for her safety, requested and was given permission to leave the area. This left the entrance to Fourth Street unprotected save for a single small plastic barrier, easily bypassed. The Public Works Department for the City of Charlottesville had offered dump trucks and school buses to provide a hard physical barrier to the closed streets; city officials planning the event did not respond.
-->

在联合右翼集会的独立审查中，调查人员发现，第四街只有一名警察学校资源官员守卫。当警察宣布举行非法集会并清理公园时，集会的观众和反抗议者被迫向第四街的方向散去。警官担心她的安全，要求并获准离开该地区。这使得第四街的入口不受保护，除了一个小的塑料屏障，很容易绕过。夏洛茨维尔市公共工程部提供自卸卡车和校车，为封闭的街道提供坚硬的物理屏障；规划此次活动的市政府官员没有回应。

<!-- English original
The political events of the summer of 2017 in Charlottesville should be seen as a lesson in preparedness. Not every outcome could have been predicted, but it is evident that individuals were able to plan for many possible outcomes, and that planning was able to prevent bad situations from being much worse. The crises were managed by individuals who developed frameworks of trust and who had diverse skills. The failures that enabled the crises to happen in the first place can largely be characterized by lack of trust and communication. It may not be possible to plan for every potential crisis. But it is possible to prepare mitigation and reaction strategies for when crisis inevitably strikes, particularly when a major event, whether it be a political rally or a software release, has a firm fixed date at some point in the future.
-->

夏洛茨维尔 2017 年夏天的政治事件应被视为准备的教训。并非每个结果都可以预测，但很明显，个人能够计划许多可能的结果，并且计划能够防止糟糕的情况变得更糟。危机由制定信任框架并具有不同技能的个人管理。导致危机首先发生的失败在很大程度上的特点是缺乏信任和沟通。可能无法为每一个潜在的危机做计划。但是，当危机不可避免地发生时，特别是当重大事件（无论是政治集会还是软件版本）在未来某个时间点固定日期时，可以准备缓解和反应策略。

<!-- English original
<a id="ref-corollary_to_trust_is_forgiveness"></a>
-->

<a id="ref-corollary_to_trust_is_forgiveness"></a>

<!-- English original
#### The corollary to trust is forgiveness
-->

#### 信任的必然结果是宽恕

<!-- English original
<a id="ref-idm45637748536056"></a><a id="ref-idm45637748529912"></a><a id="ref-idm45637748538168"></a>Chaotic situations are naturally stressful. To manage this stress, it is often necessary that one relinquish some control. The act of triage is, ultimately, the acknowledgment that some problems must be solved now, some problems can be solved later, and some problems cannot be solved at all. For engineers, this can be an emotionally difficult position to be in. Many engineers find it hard to let go of a problem they know they can solve given enough time. They lack the cognitive space to coordinate and plan while they are deep in the weeds problem solving.
-->

<a id="ref-idm45637748536056"></a><a id="ref-idm45637748529912"></a><a id="ref-idm45637748538168"></a>混乱的情况自然会带来压力。为了管理这种压力，通常需要放弃一些控制。最终，分流的行为是承认有些问题现在必须解决，有些问题以后可以解决，有些问题根本无法解决。对于工程师来说，这可能是一个情感上难以置信的位置。许多工程师发现很难放弃他们知道在足够时间就可以解决的问题。当他们深入解决杂草问题时，他们缺乏协调和计划的认知空间。

<!-- English original
<a id="ref-idm45637748537032"></a>Fundamentally, crises are simply a scarcity of time and attention. In a crisis environment, one must optimize for mitigating damage and minimizing lost time. The time-cost of poor decisions made under stress is measured both by the time invested in the wrong decision but also the additional time needed to mitigate the damage done by that wrong decision and reorient along the right path.
-->

<a id="ref-idm45637748537032"></a>从根本上说，危机只是时间和注意力的稀缺。在危机环境中，必须优化以减轻损害和最大限度地减少损失的时间。在压力下做出的错误决策的时间成本既是通过投入错误决定的时间来衡量的，也可以衡量减少错误决定所造成的损害所需的额外时间，并沿着正确的道路重新定位。

<!-- English original
Activists have acknowledged this cost in the <a id="ref-idm45637748543544"></a>Second St. Paul Principle: the actions and tactics used will be organized to maintain a separation of time or space. In political action, it is possible to perform a justifiable act at an unjustifiable time or place. This is doubly true when one is faced with life-or-death crises in political movements. When a planned action starts going badly, it is necessary to choose actions that minimize harms while maximizing impact. It does the movement no good to endanger people who cannot share the consequences of those actions, who cannot be endangered.
-->

活动人士在 <a id="ref-idm45637748543544"></a> 第二个圣保罗原则中承认了这笔代价：所使用的行动和策略将被组织起来以保持时间或空间的分离。在政治行动中，有可能在不合理的时间或地点执行正当的行为。当一个人面临政治运动中的生死攸关的危机时，这是双重的。当计划的行动开始恶化时，有必要选择在最大化影响的同时将危害降至最低的行动。运动对那些不能分担这些行为后果的人没有好处，他们不能受到威胁。

<!-- English original
Ultimately, successful triage depends on having a team of people with diverse skill sets who can be depended on to recognize the boundaries of their own expertise. Not every activist is a medic, not every medic is a media representative, not every media representative is arrestable. Trust is critical.
-->

最终，成功的分类取决于拥有一群具有不同技能的人，他们可以依靠他们来识别自己专业知识的界限。并非每个活动家都是医生，并非每个医生都是媒体代表，也不是每个媒体代表都是可逮捕的。信任至关重要。

<!-- English original
Think of managing a large-scale outage. Each principal in the incident (incident commander, communications lead, operations lead) plays a distinct role, and may further delegate and coordinate even more specialized responders. And in a situation spanning multiple teams or companies, hundreds of people might be organized according to the incident command system playbook, each fulfilling a critical role in the process of identifying the fault in the system, repairing the damage, and fortifying it against similar failures. Each party needs to trust the other to do their job, so they can focus on doing their own jobs.
-->

考虑管理大规模服务中断。事件中的每个负责人（事件指挥官、通信负责人、行动负责人）都扮演着不同的角色，并可能进一步委派和协调更专业的响应者。在跨越多个团队或公司的情况下，可能会根据事件指挥系统手册组织数百人，每个人都在识别系统故障、修复损坏和强化它免受类似故障的过程中发挥关键作用。每一方都需要相信对方才能完成自己的工作，这样他们才能专注于自己的工作。

<!-- English original
As Picard teaches,<sup><a id="ref-ch32fn8-marker"></a>[8](#ref-ch32fn8)</sup> it is possible to make no mistakes and still lose. Nowhere is this truer than in the quest for social justice. Oppression is not the result of people failing to make the right decisions to unlock the secrets of success, but rather the result of deliberate and patterned efforts to deny privilege and power. Decisions made in chaotic moments with limited information ultimately may not look like the right decisions when the complete truth is laid bare. When in a triage environment, people and things get left behind who do not deserve it. We will lose allies, customers, comrades, clients, safety, data, freedom, money. A crisis is a condition in which not everyone and everything can emerge unscathed.
-->

正如 Picard 所教导的那样，<sup><a id="ref-ch32fn8-marker"></a>[8](#ref-ch32fn8)</sup> 可以不犯错误，仍然会输。在寻求社会正义方面，这更真实。压迫不是人们未能做出正确的决定来解开成功的秘诀，而是由于故意和有格局的努力否认特权和权力的结果。在信息有限的情况下，在信息有限的情况下做出的决定最终可能看起来不像是正确的决定。当在分流环境中，人和事会被抛在后面，谁不值得。我们将失去盟友、客户、同志、客户、安全、数据、自由、金钱。危机是不是每个人和一切都可以毫发无损地出现的条件。

<!-- English original
We must recognize and hold sacred the ability to forgive each other in the chaos. Without this, we can never truly achieve trust. It is possible, and even likely, that we will make mistakes when things go badly. The ability to forgive mistakes is the key to sustainability. Forgiveness allows us to act with conviction in the moment; without it, we may be pushed to brashness or frozen by inaction. It is not enough to be blameless in the retrospective; we must be free to act with our best gifts.<a id="ref-idm45637748513608"></a><a id="ref-idm45637748518408"></a>
-->

我们必须承认并保持神圣的在混乱中互相宽恕的能力。没有这一点，我们永远无法真正实现信任。有可能，甚至很可能，当事情变得糟糕时，我们会犯错误。原谅错误的能力是可持续性的关键。宽恕使我们能够在当下坚信行事；没有它，我们可能会因无所作为而被推到鲁莽或冻结。在回顾展中无可指责是不够的；我们必须自由地带着我们最好的礼物行事。<a id="ref-idm45637748513608"></a><a id="ref-idm45637748518408"></a>

<!-- English original
<a id="ref-writing_our_own_history_making_sense_of_w"></a>
-->

<a id="ref-writing_our_own_history_making_sense_of_w"></a>

<!-- English original
### Writing Our Own History: Making Sense of What Went Down
-->

### 写下我们自己的历史：理解发生了什么

<!-- English original
<a id="ref-ch32.html8"></a><a id="ref-ch32.html9"></a>A commonly held perspective is that the real work begins when the crisis ends. Crises expose flaws that were previously unknown, or to put it another way, every user is also a QA analyst. Likewise, every activist becomes a historian, as the true and complete stories of political movements are rarely told in the newspapers and history books. Reflecting on the events and writing our own histories is important in activism as well as engineering.
-->

<a id="ref-ch32.html8"></a><a id="ref-ch32.html9"></a>一个普遍存在的观点是，真正的工作是在危机结束时开始的。危机暴露了以前未知的缺陷，或者换句话说，每个用户也是 QA 分析师。同样，每个活动家都成为历史学家，因为报纸和历史书中很少讲述政治运动的真实和完整故事。反思事件并编写我们自己的历史在激进主义和工程学中都很重要。

<!-- English original
In our careers as SREs, we would be exceptionally lucky to experience only a single crisis. Anyone wishing for a long career as an SRE, or as an organizer, should expect to handle multiple major incidents. How we respond and reflect in the days, weeks, and months following a major event is as important as how we planned for it and acted during it. Retrospective analysis is the necessary step of “closing the loop” and establishing productive feedback cycles that help educate and inform behaviors to prepare for the next crisis.
-->

在我们作为 SRE 的职业生涯中，我们将非常幸运地只经历一次危机。任何希望长期从事 SRE 或组织者职业生涯的人都应该期望处理多起重大事件。我们如何在重大事件发生后的几天、几周和几个月内做出反应和反思与我们如何计划和在其中采取行动一样重要。回顾性分析是“关闭循环”和建立有效的反馈周期的必要步骤，以帮助教育和告知行为以准备下一次危机。

<!-- English original
<a id="ref-charlottesville_in_review_assigning_and_a"></a>
-->

<a id="ref-charlottesville_in_review_assigning_and_a"></a>

<!-- English original
#### Charlottesville in review: assigning and avoiding blame
-->

#### 夏洛茨维尔在回顾：指责和避免责备

<!-- English original
<a id="ref-idm45637748524040"></a><a id="ref-idm45637748506760"></a>How did this play out for activists and police authorities in Charlottesville? Following the white supremacist rallies in the summer of 2017, the City of Charlottesville commissioned an independent review of the city’s handling of the events. This review was conducted by a former US attorney—a prosecutor not commonly known for antipolice or antistate sentiments. Nevertheless, the review criticized how the city and the police handled the events.
-->

<a id="ref-idm45637748524040"></a><a id="ref-idm45637748506760"></a>这对夏洛茨维尔的活动人士和警察当局有何影响？在 2017 年夏天的白人至上主义集会之后，夏洛茨维尔市委托对该市的事件处理进行了独立审查。这项审查是由一位前美国检察官进行的——一位不以反警察或反国家情绪而闻名的检察官。尽管如此，该评论批评了该市和警方如何处理这些事件。

<!-- English original
The report correctly identified many of the matters addressed earlier in this chapter, particularly with regard to police training and preparation. With respect to the July 8 rally, the report says:<sup><a id="ref-ch32fn9-marker"></a>[9](#ref-ch32fn9)</sup>
-->

该报告正确确定了本章前面讨论的许多问题，特别是在警察培训和准备方面。关于 7 月 8 日的集会，报告说：<sup><a id="ref-ch32fn9-marker"></a>[9](#ref-ch32fn9)</sup>

<!-- English original
> Unfortunately, the \[three other law enforcement\] agencies that did send personnel to assist CPD \[Charlottesville Police Department\] on July 8 were not well integrated. The disconnect between the agencies’ respective approaches to the Klan event began well in advance of July 8. There were no joint trainings for all personnel detailing the rules of engagement for this event. VSP \[Virginia State Police\] and CPD operated under separate operational plans on July 8. While CPD shared their plan with VSP leadership, VSP did not disclose its plan to CPD. The CPD officers and VSP officers who were assigned to work together in particular zones did not meet each other or have any communication prior to July 8. This represents a failure in preparation that undercut operational cohesion and effectiveness during the event.
-->

> 不幸的是，\[ 其他三个执法机构 \] 确实派遣了人员协助 CPD \[夏洛茨维尔警察局 \] 的 7 月 8 日没有很好地整合。机构各自对 Klan 活动的态度之间的脱节早在 7 月 8 日之前就开始了。没有对所有详细说明此次活动的参与规则的人员进行联合培训。VSP \[Virginia State Police \] 和 CPD 于 7 月 8 日在单独的运营计划下运营。虽然 CPD 与 VSP 领导层分享了他们的计划，但 VSP 没有向 CPD 披露其计划。被指派在特定区域一起工作的 CPD 官员和 VSP 官员在 7 月 8 日之前没有见面或没有任何沟通。这代表了在活动期间削弱了运营凝聚力和有效性的准备工作失败。

<!-- English original
Although these failures would be damning if July 8 was the only event of the summer, the fact that the police forces failed to properly learn from these events led to the chaos that ultimately ended in the death of <a id="ref-idm45637748502792"></a>Heather Heyer and the injuries of 35 others during the August 12 rally. Quoting again from the investigation report:<sup><a id="ref-ch32fn10-marker"></a>[10](#ref-ch32fn10)</sup>.
-->

尽管如果 7 月 8 日是夏季的唯一事件，这些失败将是该死的，但警察部队未能从这些事件中适当地吸取教训的事实导致了混乱，最终导致<a id="ref-idm45637748502792"></a>Heather Heyer 的死亡和 8 月 12 日其他 35 人的伤害集会。再次引用调查报告：<sup><a id="ref-ch32fn10-marker"></a>[10](#ref-ch32fn10)</sup>。

<!-- English original
> \[T\]he men and women tasked with preparing for the Unite The Right event did not sufficiently appreciate the challenge presented. They did not ask for advice or assistance from fairly obvious potential sources. They “didn’t know what they didn’t know,” which in part led to the inadequate preparation for this event.
>
> Despite the obvious similarity between these prior events and the Unite The Right rally, CPD planners did not sufficiently consult with officials in other jurisdictions as they planned for August 12. While they had brief discussions with officers in other jurisdictions, they did not make any attempt to incorporate lessons learned in their own operational plans. They did not travel to other jurisdictions, obtain other departments’ operational plans for similar events, or share their thoughts about Unite The Right with counterparts with more experience. This failure represents a tremendous missed opportunity.
-->

> \[\]负责为团结正确活动做准备的男性和女性没有充分欣赏所提出的挑战。他们没有从相当明显的潜在来源寻求建议或帮助。他们“不知道他们不知道什么”，这在一定程度上导致了对这一事件的准备不足。
>
> 尽管这些先前事件与联合右翼集会有明显的相似之处，但 CPD 规划者没有按照计划于 8 月 12 日的计划与其他司法管辖区的官员进行充分协商。虽然他们与其他司法管辖区的官员进行了简短的讨论，但他们没有尝试将经验教训纳入他们自己的业务计划。他们没有前往其他司法管辖区，也没有获得其他部门的类似事件的运营计划，也没有分享他们对团结权利的想法与经验丰富的同行。这种失败代表了巨大的错失机会。

<!-- English original
Any engineer working in a dysfunctional environment would see similarities in these failures to learn from errors. This reflects a culture of nonaccountability; when a group is unwilling or unable to accept or address its own failures, it is doomed to repeat those failures. The police refused to acknowledge any mismanagement or wrongdoing on July 8. As a result, they failed to engage in practices that could have corrected those flaws between then and August 12.
-->

任何在功能失调的环境中工作的工程师都会在这些失败中发现相似之处。这反映了一种不负责任的文化；当一个团体不愿意或无法接受或解决自己的失败时，注定要重复这些失败。警方在 7 月 8 日拒绝承认任何管理不善或不当行为。因此，他们未能采取可能纠正当时至 8 月 12 日之间这些缺陷的做法。

<!-- English original
<a id="ref-beyond_culpability_building_capacity_inst"></a>
-->

<a id="ref-beyond_culpability_building_capacity_inst"></a>

<!-- English original
#### Beyond culpability: building capacity instead of assigning blame
-->

#### 超越罪责：建立能力而不是指责

<!-- English original
<a id="ref-idm45637748510648"></a><a id="ref-idm45637748487064"></a>Engineering lately has adopted the concept of the blameless retrospective. The goal is to avoid turning individual engineers into scapegoats or pariahs. But blamelessness does not imply an absence of future accountability, and indeed it is necessary to address failures and flaws in the act of writing our own histories so that we will not repeat the same failures more than once. Learning requires periodic failure, and equally importantly, the ability to learn from the failures of others. Engineering teams that implement blameless retrospectives can learn from failure while building trust and sustainability.
-->

<a id="ref-idm45637748510648"></a><a id="ref-idm45637748487064"></a>工程最近采用了无可指责的回顾展的概念。目标是避免将个别工程师变成替罪羊或贱民。但无可指责并不意味着没有未来的问责制，事实上，有必要解决在编写我们自己的历史的行为中的失败和缺陷，这样我们就不会多次重复同样的失败。学习需要周期性的失败，同样重要的是，需要从他人的失败中学习的能力。实施无可指责的回顾的工程团队可以在建立信任和可持续性的同时从失败中吸取教训。

<!-- English original
This is an area where political organizing and social activism communities can learn from the engineering world. Many activist communities have difficulty sustaining activist energy. Deep divides have grown between communities, organizations, and individuals, in part as a result of the high stakes in the quest for social justice. <a id="ref-idm45637748491016"></a>Francis Lee writes:<sup><a id="ref-ch32fn11-marker"></a>[11](#ref-ch32fn11)</sup>
-->

这是一个政治组织和社会活动社区可以向工程界学习的领域。许多激进社区难以维持激进的能量。社区、组织和个人之间的分歧越来越深，部分原因是寻求社会正义的高风险。<a id="ref-idm45637748491016"></a>Francis Lee 写道：<sup><a id="ref-ch32fn11-marker"></a>[11](#ref-ch32fn11)</sup>

<!-- English original
> <a id="ref-idm45637748496488"></a>Black Lives Matter cofounder Alicia Garza gave an explosive speech to a roomful of brilliant and passionate organizers. She urged us to set aside our distrust and critique of newer activists and accept that they will hurt and disappoint us. Don’t shut them out because they don’t have the latest analysis on oppression, or they aren’t using the same language as us.
>
> If we are interested in building the mass movements needed to destroy mass oppression, our movements must include people not like us, people with whom we will never fully agree, and people with whom we have conflict.
-->

> <a id="ref-idm45637748496488"></a>Black Lives Matter 联合创始人 Alicia Garza 向一屋子的才华横溢且充满激情的组织者发表了爆炸性的演讲。她敦促我们搁置对新活动家的不信任和批评，并接受他们会伤害和让我们失望。不要因为他们没有最新的压迫分析，或者他们没有使用与我们相同的语言而将它们拒之门外。
>
> 如果我们有兴趣建立消灭群众压迫所需的群众运动，我们的运动必须包括不喜欢我们的人、我们永远不会完全同意的人以及与我们有冲突的人。

<!-- English original
Sustainability and healing does not mean we have to get everyone on the same page as ourselves. It means honoring the objectives, struggles, and expectations of others who work alongside us. It is easy to celebrate their victories when it suits our objectives; it is harder to avoid blaming their failures when the outcomes are not as favorable to ourselves. But to sustain and grow requires us to be uncomfortable.
-->

可持续性和治愈并不意味着我们必须让每个人都和我们自己在同一页上。这意味着尊重与我们一起工作的其他人的目标、斗争和期望。当它适合我们的目标时，很容易庆祝他们的胜利；当结果对我们自己不利时，很难避免责怪他们的失败。但要维持和成长需要我们感到不舒服。

<!-- English original
This may mean accepting that we own suboptimal environments, accepting that things would be better if they were done differently in the past, and that while we seek to mitigate the damage of factors outside of our control, those factors are ultimately outside of our control. Trust and forgiveness are as important now as in the moment, because the purpose of recovery is not to avoid the next crisis, but to ensure that we are ready to address the next one at full strength.
-->

这可能意味着接受我们拥有不理想的环境，接受如果过去以不同的方式做事会更好，并且当我们试图减轻我们无法控制的因素的损害时，这些因素最终超出了我们的控制范围。信任和宽恕现在和现在一样重要，因为恢复的目的不是避免下一次危机，而是确保我们准备好全力应对下一个危机。

<!-- English original
In the cloud world of critical dependencies upon others’ services, the principles of trust and forgiveness are especially important to the functioning of digital businesses. Demanding that engineers actively working an incident update an uninvolved stakeholder, rather than trust that engineer to do their best possible work, slows resolution of the underlying issues. Transparency and forgiveness have become key cornerstones of reassuring technological partners that causes of the failure in services are well-understood and will not recur once mitigations are put into place. There are no perfect systems, and empathy is the best way to build interconnected systems. #hugops is a common refrain between customers and suppliers, and between competitors, precisely because it emphasizes our own humanity and that any day it could be one of us in the hot seat solving an outage.<a id="ref-idm45637748475368"></a><a id="ref-idm45637748474136"></a>
-->

在关键依赖他人服务的云世界中，信任和宽恕的原则对数字企业的运作尤为重要。要求工程师积极处理事件，而不是相信工程师会尽力而为，从而减慢了潜在问题的解决。透明度和宽恕已成为让技术合作伙伴放心的关键基石，即服务失败的原因是众所周知的，一旦止血措施到位，就不会再次出现。没有完美的系统，同理心是构建互连系统的最佳方式。#Hugops 是客户和供应商之间以及竞争对手之间的常见副词，正是因为它强调了我们自己的人性，并且任何一天它都可能成为我们在解决中断问题的热门席位中的一员。<a id="ref-idm45637748475368"></a><a id="ref-idm45637748474136"></a>

<!-- English original
<a id="ref-long_tail_turning_action_into_change"></a>
-->

<a id="ref-long_tail_turning_action_into_change"></a>

<!-- English original
## The Long Tail: Turning Action into Change
-->

## 长尾：将行动转化为变革

<!-- English original
> <em><a id="ref-idm45637748482568"></a>Activism can be the journey rather than the arrival.</em>
>
> Grace Lee Boggs
-->

> <em><a id="ref-idm45637748482568"></a>激进主义可以是旅程而不是到达。</em>
>
> Grace Lee Boggs

<!-- English original
<a id="ref-ch32.html10"></a><a id="ref-ch32.html11"></a>In the technology industry, we work toward building better products and services as our sustained, long-term goal; toil, on-call shifts, and release days are necessary steps along the way, but it would be disingenuous to treat release days as the <em>raison d’être</em> of the average engineer’s career. For activists working on social justice, their goal is to bend the moral arc of the universe toward justice through intentional action, sustained growth, and faithful optimism—which takes time. In reality, both planned and spontaneous action are but a fraction of the meaningful work contributed toward the movement. The majority of an activist’s time is spent fostering and growing communities based on mutual support, love, and protection.
-->

<a id="ref-ch32.html10"></a><a id="ref-ch32.html11"></a>在科技行业，我们致力于打造更好的产品和服务，作为我们持续的长期目标；琐碎事务、值班轮班和释放天数是一路上的必要步骤，但将发布日视为普通工程师职业生涯的 <em>raison d'être</em> 是不诚实的。对于从事社会正义工作的活动家来说，他们的目标是通过有意识的行动、持续的成长和忠实的乐观主义来将宇宙的道德弧线转向正义——这需要时间。实际上，有计划的和自发的行动只是对运动做出有意义的工作的一小部分。活动家的大部分时间都花在基于相互支持、爱和保护的基础上培养和发展社区。

<!-- English original
Managing the moments between the capital-M Moments is perhaps the most vital part of sustainable activism. In these times, we learn hard lessons about who we are and whom we are among. In the period of time after a major incident, we are often beset by doubts, feelings of guilt, and an urge to assign blame. Relationships, particularly those that were tenuous before the incident, can be strained or broken.
-->

管理 Capital-M 时刻之间的时刻可能是可持续激进主义最重要的部分。在这些时代，我们学到了关于我们是谁以及我们是谁的艰难课程。在发生重大事件后的一段时间内，我们常常被怀疑、内疚感和指责的冲动所困扰。关系，尤其是那些在事件发生前很脆弱的关系，可能会紧张或破裂。

<!-- English original
In the long tail after an incident, it is worthwhile to reflect on which of those relationships we wish to maintain, which we wish to repair, which we wish to strengthen, and which we wish to sever. But broken trust is not an indication of a lack of worth or ability. The reality is that sometimes trust is broken beyond the point of repair. A broken relationship is unlikely to mend during the next crisis. Instead, the breakdown of trust will lead to a dysfunctional dynamic that may cause internal tension and lead to forces working against each other that should be working for each other. It may be better to address these difficult truths during the downtimes between crises than to risk exacerbating failure at an inopportune moment.
-->

在事件发生后的长尾中，值得反思我们希望维持哪些关系，我们希望修复哪些关系，我们希望加强哪些关系，以及我们希望切断哪些关系。但破碎的信任并不表明缺乏价值或能力。现实情况是，有时信任超出了修复的范围。在下一次危机中，破裂的关系不太可能得到改善。相反，信任的破裂将导致功能失调的动态，这可能会导致内部紧张，并导致相互作用的力量相互作用。在危机之间的停工期间解决这些困难的事实可能比在不合时宜的情况下加剧失败的风险要好。

<!-- English original
On the other hand, downtime (in the human sense) provides a fantastic opportunity to strengthen relationships that work well. If a team works well in its response to a crisis, it’s a worthy investment to reflect on what elements of those interpersonal relationships are strong and strive to improve them. Chances are, building on those strengths will have an impact in more areas than crisis response. And sharing best practices with other groups will strengthen their resiliency.
-->

另一方面，停机时间（在人类意义上）提供了一个绝佳的机会来加强有效的关系。如果一个团队在应对危机方面表现良好，那么反思这些人际关系中的哪些因素是强大的并努力改进它们是一项有价值的投资。有可能，在这些优势的基础上，将在比危机应对更多的领域产生影响。与其他团体分享最佳实践将增强他们的弹性。

<!-- English original
In the wake of the summer of 2017, it is certain that some relationships between activists will never be repaired, and that some have strengthened immensely. By all indications, Charlottesville will remain a target for white supremacist activity. The work continues, and the community will have to build on its effective trust models and relationships to keep moving forward.
-->

在 2017 年夏天之后，可以肯定的是，活动人士之间的一些关系永远不会得到修复，有些关系已经得到了极大的加强。从所有迹象来看，夏洛茨维尔仍将是白人至上主义活动的目标。这项工作仍在继续，社区将不得不建立其有效的信任模式和关系以继续前进。

<!-- English original
One approach is to use relatively stable periods to integrate new people into the work. By bringing in new people, which can include junior team members learning the ropes for the first time, or seasoned veterans coming onto a new team or new role, skills are refined through continuous training. The old saying, “the best way to learn is to teach,” holds true. Teaching allows us a chance to revisit our retrospectives with fresh perspectives.
-->

一种方法是使用相对稳定的时期将新人整合到工作中。通过引进新人，其中可以包括第一次学习绳索的初级团队成员，或者经验丰富的退伍军人加入新团队或新角色，通过持续培训来提高技能。老话“最好的学习方式是教书”，这是正确的。教学让我们有机会以全新的视角重新审视我们的回顾展。

<!-- English original
Teaching also allows us to hold close another truth: that we must accept imperfection. All people are imperfect, whether they be activists, engineers, organizers, or managers. We should always be interrogating our weaknesses, and the downtime between major events is a good time to allow ourselves to probe those weaknesses.
-->

教导也使我们能够紧紧地抓住另一个真理：我们必须接受不完美。所有人都是不完美的，无论他们是活动家、工程师、组织者还是管理者。我们应该始终审问我们的弱点，重大事件之间的停机时间是让自己探索这些弱点的好时机。

<!-- English original
Ultimately, the best use of downtime is preparation. There will always be a next crisis, a next release, a next action. The status quo should never be considered the default state of affairs. In the social justice world, maintaining the status quo means living with injustice and inequality. In the world of technology, maintaining the status quo means features aren’t shipping fast enough, our response skills are becoming rusty, or we aren’t making progress on reducing operational load. There always are postmortem action items to finish to make the system more resilient for the next time. We must reorient our thinking that the default is chaos separated by long periods of learning, not stability punctuated by brief bursts of chaos.
-->

最终，最好的停机时间是准备工作。总会有下一个危机，下一个版本，一个下一个行动。现状永远不应被视为默认状态。在社会正义世界中，维持现状意味着生活在不公正和不平等中。在技术领域，保持现状意味着功能不够快，我们的反应技能变得生疏了，或者我们在减少运营负荷方面没有取得进展。总有事后复盘动作项目要完成，以使系统下次更具弹性。我们必须重新定位我们的想法，即默认是混沌分隔的混沌，而不是被短暂的混乱所打断的稳定性。

<!-- English original
This can be a difficult proposition to accept, and it is as exhausting as it sounds. Ultimately, we must see this as shift work. We must allow ourselves to take breaks, to shelve our desire to get involved, to control the action, or to know everything. If we have done our jobs well, we have ensured that others are capable of doing our work. There is no movement or organization that finds long-term success by burning out its best.
-->

这可能是一个难以接受的提议，而且听起来很累。最终，我们必须将其视为轮班工作。我们必须让自己休息一下，搁置我们参与的愿望，控制行动，或了解一切。如果我们做得很好，我们就确保其他人有能力完成我们的工作。没有运动或组织可以通过耗尽其最好的方式获得长期成功。

<!-- English original
<a id="ref-activism_and_change_within_a_company"></a>
-->

<a id="ref-activism_and_change_within_a_company"></a>

<!-- English original
### Activism and Change Within a Company
-->

### 公司内部的激进主义和变革

<!-- English original
Not all activism looks like protesting in the streets. As technology workers, we possess influence that can be spent to the benefit of our coworkers, our customers, and the world at large. The simple steps include changes such as revising technical documentation to remove microaggressions or changing service-level indicators to measure availability for a wider range of users. More complex efforts include doing product advocacy in our role as trusted advisors in the design and launch process of software. But what about if you aren’t heard at first?
-->

并非所有的激进主义看起来都像在街头抗议。作为技术工作者，我们的影响力可以用于我们的同事、客户和整个世界。简单的步骤包括修改技术文档以消除微侵害或更改服务等级指标以衡量更广泛用户的可用性等更改。更复杂的工作包括在软件设计和发布过程中作为值得信赖的顾问进行产品宣传。但是，如果一开始你没有听到的话呢？

<!-- English original
If you encounter resistance from colleagues or from management in trying to address issues of equity in your company’s products, policies, or working conditions, there are several important considerations that will serve you well in advocating for equity.
-->

如果您在试图解决公司产品、政策或工作条件中的股权问题时遇到同事或管理层的抵制，那么有几个重要的考虑因素将为您提供良好的倡导服务。

<!-- English original
First, keep ears to the ground about things happening within your company so that you don’t find out after it’s too late to change easily. It’s a lot easier to change a decision that’s being contemplated or not yet implemented compared to a shipped product. Listen carefully to emotional and rational content of what others are saying. Listen to your colleagues when they have concerns and figure out whether they want empathy or problem-solving. Band together and form coalitions so you have a broader collective voice.
-->

首先，请注意公司内部发生的事情，这样您就不会在为时已晚而轻松更改后发现。与发货产品相比，改变正在考虑或尚未实施的决定要容易得多。仔细聆听他人所说的情感和理性内容。当你的同事有疑虑时，听取他们的意见，并弄清楚他们是想要同情心还是解决问题。团结起来，形成联盟，这样你就有了更广泛的集体声音。

<!-- English original
Second, keep your venting separate from engaging in constructive problem solving. There is a place for each of them, but constructive problem-solving with leadership requires minimizing emotional temperature. Vent to friends privately or find someone else who can advocate neutrally while you vent. Avoid saying things you’ll regret having attributed to you in a lawsuit or newspaper. You aren’t personally accountable for pushing the rock all the time.
-->

其次，将您的通风口与参与建设性的问题解决分开。他们每个人都有一个地方，但与领导力一起解决建设性的问题需要尽量减少情绪温度。私下向朋友发泄，或者在你发泄时找到可以中立的其他人。避免在诉讼或报纸上说出你会后悔的话。你个人不会一直对推动岩石负责。

<!-- English original
Third, make sure that you’ve identified the right person to escalate your concerns to; it may not be the messenger or team directly working on the issue you disagree with. Addressing feedback to someone who can’t do anything frustrates you and them; figure out who the decision-maker is. Once you’ve found the right decision-maker, assume at least initially that they’re also trying to act in good faith for the best interest of your company and users, but potentially with different axioms or priorities. Identify who they listen to that you can persuade to ally with you. Keep their trust and cultivate a positive working relationship; chances are that you’ll wind up needing to escalate to them in the future. And make sure that, rather than having a hundred different conversations, that you have a smaller number of liaisons working to proxy concerns to avoid defensiveness against a mob. Don’t allow rogue bystanders to get in the way.
-->

第三，确保您确定了将您的担忧升级到的合适人选；可能不是直接处理您不同意的问题的信使或团队。向无法做任何事情的人提出反馈意见，这会让您和他们感到沮丧；弄清楚谁是决策者。一旦你找到了正确的决策者，至少在最初假设他们也在努力为你的公司和用户的最大利益行事，但可能具有不同的公理或优先级。确定他们听谁的，你可以说服与你结盟。保持他们的信任，培养积极的工作关系；很可能你最终需要在未来升级到它们。并确保您有较少数量的联络人，而不是进行一百次不同的对话，以防止对暴民的防御。不要让流氓旁观者妨碍。

<!-- English original
Fourth, try to understand what factors influenced the decision-maker’s choice and explain your concerns in language that directly attempts to change the variables of the original decision. Your instincts about others’ rationales may be naive and quite off the mark; don’t argue against a nonexistent strawperson. Understanding the context around decisions and goals is critical. Framing of concerns requires explaining who is impacted in what situations, what specific interactions with your company’s products will result in a negative outcome for those people, and what the net harm is. Demonstrate that the company’s goals can still be met with a less harmful option.
-->

第四，尝试了解哪些因素影响了决策者的选择，并用直接尝试改变原始决策变量的语言来解释您的担忧。你对他人理由的直觉可能是幼稚的，而且很离谱；不要反对不存在的稻草人。了解决策和目标的背景至关重要。提出顾虑需要解释谁在什么情况下受到影响，与贵公司产品的具体互动将对这些人产生负面结果，以及净危害是什么。证明公司的目标仍然可以通过一个不那么有害的选择来实现。

<!-- English original
If all else fails, there are options to try before giving up. Employee petitions/open letters can be effective at getting the attention of executives if carefully worded and succinct. Less than 5% of a company openly dissenting can be effective, but only works if your employer tolerates internal dissent. Be cautious about undermining trust/progress by talking to the press; leaks can result in negative press and subsequently entrench the status quo due to defensiveness. The threshold of effort and badness to achieve enough negative press to force a change through is too high to be practical in many cases. If that last resort tactic doesn’t succeed, you can always vote with your feet if you can afford to.
-->

如果一切都失败了，在放弃之前可以尝试一些选择。如果措辞和简洁，员工请愿/公开信可以有效地引起高管的注意。不到 5% 的公司公开异议可以有效，但只有在您的雇主容忍内部异议的情况下才有效。谨慎通过与媒体交谈来破坏信任/进步；泄漏可能导致负面新闻，并随后因防御而巩固现状。在许多情况下，努力和不良的门槛来迫使改变通过太高而无法实用。如果最后的手段策略没有成功，如果你有能力，你可以随时用脚投票。

<!-- English original
Change can take a long time, and ensuring that your activism work is sustainable over time is critical. Burnout must be managed, and initial bursts of energy devoted to creating pressure can be used to empower a small, focused group working on long-term objectives with the mandate they need to succeed. Once chartered, working groups need trust and some breathing room; negotiations tend to be more successful when kept confidential until a mutually agreeable solution is finalized.
-->

改变可能需要很长时间，确保您的激进主义工作随着时间的推移是可持续的至关重要。必须管理倦怠，用于创造压力的初始能量爆发可用于赋予一个小型、专注的小组，以实现成功所需的长期目标。一旦获得特许，工作组需要信任和一些喘息的空间；在保密之前，谈判往往更成功，直到最终确定双方同意的解决方案。

<!-- English original
Whether by quiet resolution via 1:1 chat, formation of a working group without semi-public pressure, or a large crisis as a forcing function, employee voice is a way of ensuring that your company’s products conform to engineering ethics. The same communication and escalation skills that keep SREs adept at juggling product development, product management, and other SREs as stakeholders are great for doing internal activism. It’s a small step from the culturally ingrained and supported practice of pushing back on launches due to reliability concerns to pushing back on a launch for ethical reasons. It’s the least we can do for our industry and for society.<a id="ref-idm45637748434568"></a><a id="ref-idm45637748464040"></a>
-->

无论是通过 1:1 聊天的安静解决方案、组建没有半公共压力的工作组，还是作为强制功能的大危机，员工的声音都是确保您公司的产品符合工程道德规范的一种方式。与利益相关方一样，SRE 擅长兼顾产品开发、产品管理和其他 SRE 的沟通和升级技巧非常适合进行内部激进主义。由于可靠性的担忧，由于道德原因推迟发射，这与在文化上根深蒂固和受支持的推迟发射实践相去甚远。这是我们为我们的行业和社会所做的最少的事情。<a id="ref-idm45637748434568"></a><a id="ref-idm45637748464040"></a>

<!-- English original
<a id="ref-conclusion-id00015"></a>
-->

<a id="ref-conclusion-id00015"></a>

<!-- English original
## Conclusion
-->

## 小结

<!-- English original
As SREs, we have an interest in ensuring that our customers can use our products, but we often limit ourselves to the technical aspects of that rather than considering the social implications of our products and who can use them to full effect in practice. Our SLOs need to consider the experiences of all users and provide a positive experience across the board.
-->

作为 SRE，我们有兴趣确保我们的客户能够使用我们的产品，但我们通常将自己限制在技术方面，而不是考虑我们产品的社会影响，以及谁可以在实践中充分发挥作用。我们的 SLO 需要考虑所有用户的体验，并提供全面的积极体验。

<!-- English original
Applying our skills to social activism can make the world a more just place <em>and</em> enable users to have more equal access to the products that we build. You can start small by ensuring that service level indicators are inclusively measuring the experiences of <em>all</em> users, not just able-bodied users with fast, low-latency internet connections. Expanding your reach further, you can advocate for equity in products you contribute to. And your SRE skills come in useful if you choose to participate in social movements.<a id="ref-idm45637748455128"></a><a id="ref-idm45637748470152"></a><a id="ref-idm45637748456120"></a><a id="ref-idm45637748452136"></a><a id="ref-idm45637748444312"></a><a id="ref-idm45637748442968"></a>
-->

将我们的技能应用于社会活动可以使世界变得更加公正 <em>和</em> 使用户能够更平等地访问我们构建的产品。您可以通过确保服务水平指示器包括 <em>所有</em> 用户的体验，而不仅仅是具有快速、低延迟互联网连接的身体健全的用户的经验来从小处着手。进一步扩大您的影响力，您可以倡导您贡献的产品的公平性。如果您选择参与社会运动，您的 SRE 技能就会变得有用。<a id="ref-idm45637748455128"></a><a id="ref-idm45637748470152"></a><a id="ref-idm45637748456120"></a><a id="ref-idm45637748452136"></a><a id="ref-idm45637748444312"></a><a id="ref-idm45637748442968"></a>

<!-- English original
<a id="ref-idm45637748436344"></a>
-->

<a id="ref-idm45637748436344"></a>

<!-- English original
## Contributor Bio
-->

## 贡献者经历

<!-- English original
Emily Gorcenski is a data scientist and anti-racist activist from Charlottesville, Virginia, who now lives in Berlin. Her passion is the intersection of technology, regulation, and society, and she is a tireless advocate of transgender rights.
-->

Emily Gorcenski 是来自弗吉尼亚州夏洛茨维尔的数据科学家和反种族主义活动家，现在住在柏林。她的热情是技术、监管和社会的交叉点，她是跨性别权利的不懈倡导者。

<!-- English original
Liz Fong-Jones is a developer advocate, activist, and site reliability engineer (SRE) with 14+ years of experience based out of Brooklyn, New York, and San Francisco, California. She lives with her wife, metamour, and a Samoyed/Golden Retriever mix. In her spare time, she plays classical piano, leads an EVE Online alliance, and advocates for transgender rights as a board member of the National Center for Transgender Equality.
-->

Liz Fong-Jones 是一名开发者倡导者、活动家和 SRE 工程师 (SRE)，在纽约布鲁克林和加利福尼亚州旧金山拥有 14 年以上的经验。她和她的妻子 Metamour 以及 Samoyed/Golden Retriever 组合住在一起。在业余时间，她演奏古典钢琴，领导 EVE 在线联盟，并倡导跨性别权利，作为国家跨性别平等中心的董事会成员。

<!-- English original
## Notes
-->

## 注释

<!-- English original
<a id="ref-ch32fn1"></a><sup>[1](#ref-ch32fn1-marker)</sup> [ACM Code of Ethics](http://ethics.acm.org/code-of-ethics/software-engineering-code/)
-->

<a id="ref-ch32fn1"></a><sup>[1](#ref-ch32fn1-marker)</sup> [ACM 道德准则](http://ethics.acm.org/code-of-ethics/software-engineering-code/)

<!-- English original
<a id="ref-ch32fn2"></a><sup>[2](#ref-ch32fn2-marker)</sup> D’Arcy, Steven. (2014). <em>Languages of the Unheard: Why Militant Protest Is Good for Democracy</em>. London: Zed Books.
-->

<a id="ref-ch32fn2"></a><sup>[2](#ref-ch32fn2-marker)</sup> 达西，史蒂文。（2014）。<em>闻所未闻的语言：为什么好战抗议有利于民主</em>。伦敦：Zed 书籍。

<!-- English original
<a id="ref-ch32fn3"></a><sup>[3](#ref-ch32fn3-marker)</sup> On this day, 23 arrests were made, the majority of them related to the blockade action. After a local Black activist was found not guilty for obstructing a public passage, the remaining obstruction charges were dropped. The legacy of being willing to risk arrest and break minor laws in the pursuit of justice is a proud one and in doing so one acknowledges that civility and order are meaningless virtues in the face of racial injustice and white supremacist terror.
-->

<a id="ref-ch32fn3"></a><sup>[3](#ref-ch32fn3-marker)</sup> 这一天，逮捕了 23 人，其中大部分与封锁行动有关。在当地一名黑人活动家因妨碍公共通道而被判无罪后，其余的阻碍指控被撤销。在追求正义的过程中，愿意冒着逮捕和违反小法律的遗产是一项自豪的法律，在这样做的过程中，人们承认文明和秩序是面对种族不公正和白人至上主义恐怖的毫无意义的美德。

<!-- English original
<a id="ref-ch32fn4"></a><sup>[4](#ref-ch32fn4-marker)</sup> Experienced SREs reading this are likely thinking, “Uh oh...”
-->

<a id="ref-ch32fn4"></a><sup>[4](#ref-ch32fn4-marker)</sup> 有经验的 SRE 读到这可能会想，“哦哦……”

<!-- English original
<a id="ref-ch32fn5"></a><sup>[5](#ref-ch32fn5-marker)</sup> [Final Report: Independent Review of the 2017 Protest Events in Charlottesville, Virginia](https://www.charlottesvilleindependentreview.com/)
-->

<a id="ref-ch32fn5"></a><sup>[5](#ref-ch32fn5-marker)</sup> [最终报告：对弗吉尼亚州夏洛茨维尔 2017 年抗议活动的独立审查](https://www.charlottesvilleindependentreview.com/)

<!-- English original
<a id="ref-ch32fn6"></a><sup>[6](#ref-ch32fn6-marker)</sup> All three felony charges for unlawful masking were later dropped by the Commonwealth, citing the required element of intent to disguise one’s identity. Given the use of chemical weapons, these arrests could have been avoided had police adequately trained for the expected response to chemical deployments.
-->

<a id="ref-ch32fn6"></a><sup>[6](#ref-ch32fn6-marker)</sup> 所有三项非法掩盖的重罪指控后来都被英联邦撤销，理由是为了掩饰一个人的身份所需的意图。鉴于使用化学武器，如果警察对化学部署的预期反应进行了充分培训，这些逮捕是可以避免的。

<!-- English original
<a id="ref-ch32fn7"></a><sup>[7](#ref-ch32fn7-marker)</sup> At the time of this writing, Fields has been charged with first degree murder and eight charges of aggravated malicious wounding, among others. He awaits trial in late 2018 and is presumed innocent until proven guilty in a court of law.
-->

<a id="ref-ch32fn7"></a><sup>[7](#ref-ch32fn7-marker)</sup> 在撰写本文时，菲尔兹被指控犯有一级谋杀罪和八项严重恶意伤害指控等罪名。他在 2018 年底等待审判，并被推定为无辜，直到在法庭上被证明有罪。

<!-- English original
<a id="ref-ch32fn8"></a><sup>[8](#ref-ch32fn8-marker)</sup> <em>Star Trek: The Next Generation</em>, “Peak Performance,” Season 2, Episode 21
-->

<a id="ref-ch32fn8"></a><sup>[8](#ref-ch32fn8-marker)</sup> <em>星际迷航：下一代</em>，“高峰表现”，第 2 季，第 21 集

<!-- English original
<a id="ref-ch32fn9"></a><sup>[9](#ref-ch32fn9-marker)</sup> [Final Report: Independent Review of the 2017 Protest Events in Charlottesville, Virginia, page 66](https://www.charlottesvilleindependentreview.com/).
-->

<a id="ref-ch32fn9"></a><sup>[9](#ref-ch32fn9-marker)</sup> [最终报告：独立审查 2017 年弗吉尼亚州夏洛茨维尔的抗议活动，第 66 页](https://www.charlottesvilleindependentreview.com/).

<!-- English original
<a id="ref-ch32fn10"></a><sup>[10](#ref-ch32fn10-marker)</sup> Ibid, page 153
-->

<a id="ref-ch32fn10"></a><sup>[10](#ref-ch32fn10-marker)</sup> 同上，第 153 页

<!-- English original
<a id="ref-ch32fn11"></a><sup>[11](#ref-ch32fn11-marker)</sup> “[Lee, Francis (2017). Excommunicate Me from the Church of Social Justice](https://www.autostraddle.com/kin-aesthetics-excommunicate-me-from-the-church-of-social-justice-386640/),” Autostraddle, July 13.
-->

<a id="ref-ch32fn11"></a><sup>[11](#ref-ch32fn11-marker)</sup> “[李，弗朗西斯（2017）。将我逐出社会正义教会](https://www.autostraddle.com/kin-aesthetics-excommunicate-me-from-the-church-of-social-justice-386640/)，”Autostraddle，7 月 13 日。
