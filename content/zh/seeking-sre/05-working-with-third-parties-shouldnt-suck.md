{
  "title": "第 5 章　怎样与第三方顺畅合作",
  "heading": "第 5 章　怎样与第三方顺畅合作",
  "weight": 11,
  "translationKey": "seeking-sre/05-working-with-third-parties-shouldnt-suck",
  "source": "https://learning.oreilly.com/library/view/seeking-sre/9781491978856/ch05.html",
  "previous": "04-using-incident-metrics-to-improve-sre-at-scale",
  "following": "06-how-to-apply-sre-principles-without-dedicated-sre-teams"
}

> **机器翻译**：本页为机器翻译初稿，部分内容已校订。

<!-- English original
# Chapter 5. Working with Third Parties Shouldn’t Suck
-->

<!-- English original
<a id="ref-working_with_third_parties_shouldnapostro"></a>
-->

<a id="ref-working_with_third_parties_shouldnapostro"></a>

<!-- English original
<em>Jonathan Mercereau, traffiq corp. (formerly LinkedIn)</em>
-->

<em>Jonathan Mercereau，Traffiq Corp. （前身为 LinkedIn）</em>

<!-- English original
<a id="ref-ch05.html0"></a><a id="ref-ch05.html1"></a>Over the years, the definition of Site Reliability Engineering (SRE) has evolved, but the easiest to digest is subjectively “what happens when software engineering is tasked with what used to be called ‘operations.’”<sup><a id="ref-idm45637755470296-marker"></a>[1](#ref-idm45637755470296)</sup> Most Site Reliability teams consider <em>operations</em> as the applications running on their own infrastructure. These days, more and more companies rely on third parties to serve a very specific function in which they specialize. This includes things like Domain Name System (DNS), Content Delivery Network (CDN), Application Performance Management (APM), Storage, Payments, Email, Messaging (SMS), Security (such as Single Sign-On \[SSO\] or Two-Factor Authentication \[2FA\]), Log Processing, and more. Any one of these resources, if not implemented properly, is a dependency that has the capacity to bring down your site.
-->

<a id="ref-ch05.html0"></a><a id="ref-ch05.html1"></a>多年来，SRE (SRE) 的定义已经演变，但最容易消化的是“当软件工程的任务是过去被称为‘操作’时会发生什么。”<sup><a id="ref-idm45637755470296-marker"></a>[1](#ref-idm45637755470296)</sup> 大多数站点可靠性团队都认为 <em>操作</em> 作为应用在自己的基础设施上运行的应用程序。如今，越来越多的公司依靠第三方来服务于他们专长的非常具体的功能。这包括域名系统 (DNS)、内容交付网络 (CDN)、应用程序性能管理 (APM)、存储、支付、电子邮件、消息传递 (SMS)、安全性（例如单点登录 \[SSO\] 或两因素身份验证） \[2FA\]、日志处理等。如果实施不当，这些资源中的任何一种都是能够关闭您的网站的依赖项。

<!-- English original
Are vendors black boxes that we don’t control? Not necessarily. As we approach working with vendors, it’s important that we apply the same suite of SRE disciplines to working with third parties in an effort to make it suck less.
-->

供应商是我们无法控制的黑匣子吗？不一定。当我们与供应商合作时，重要的是我们应用相同的 SRE 学科套件来与第三方合作，以减少吸吮的麻烦。

<!-- English original
<a id="ref-buildcomma_buycomma_or_adoptquestion_mark"></a>
-->

<a id="ref-buildcomma_buycomma_or_adoptquestion_mark"></a>

<!-- English original
## Build, Buy, or Adopt?
-->

## 建造、购买或采用？

<!-- English original
<a id="ref-ch05.html2"></a><a id="ref-ch05.html3"></a>Before we dive into the topic of working with vendors, we should discuss the decisions that would lead us to <em>buy</em> over <em>build</em> or <em>adopt</em>. Our level of involvement in this process will depend on the combination of importance and stakeholders. Determining importance is the first step in this entire process and will dictate the significance of other deciding factors, such as weight of cost, the weight of support, influencers, Service-Level Agreements (SLAs), and more.
-->

<a id="ref-ch05.html2"></a><a id="ref-ch05.html3"></a>在我们深入讨论与供应商合作的主题之前，我们应该讨论将导致我们的决策<em>购买</em>过度<em>建立</em>或<em>收养</em>。我们在这个过程中的参与程度将取决于重要性和利益相关方的组合。确定重要性是整个过程的第一步，它将决定其他决定因素的重要性，例如成本的权重、支持的权重、影响者、服务等级协议 (SLA) 等。

<!-- English original
<a id="ref-establishing_importance"></a>
-->

<a id="ref-establishing_importance"></a>

<!-- English original
### Establish Importance
-->

### 确定重要性

<!-- English original
<a id="ref-idm45637755465880"></a>Determining importance can be challenging for an SRE leading a project or integration. For instance, if the decision is on which JavaScript framework to use for the next version of the website, it’s clear that there are going to be many stakeholders involved in the decision-making process and many more impacted, such as Data Science, Quality Assurance, Tools, and more.
-->

<a id="ref-idm45637755465880"></a>对于领导项目或集成的 SRE 确定重要性可能具有挑战性。例如，如果决定使用哪个 JavaScript 框架来用于网站的下一个版本，很明显将有许多利益相关方参与决策过程以及更多受影响的利益相关方，例如数据科学、质量保证、工具等。

<!-- English original
<a id="ref-idm45637755461304"></a><a id="ref-idm45637755460296"></a>However, the decision over which certificate authority (CA) to select is another story altogether. For some, the choice of certificate is as simple as saying, “Let’s just use Let’s Encrypt,” and move ahead. There are, however, a handful of companies that must make considerations that go beyond the choice between a single name certificate and a multiname certificate.
-->

<a id="ref-idm45637755461304"></a><a id="ref-idm45637755460296"></a>然而，关于选择哪个证书颁发机构 (CA) 的决定完全是另一回事。对于一些人来说，证书的选择就像说“让我们使用 Let's Encrypt”一样简单，然后继续前进。但是，有少数公司必须考虑超出单一名称证书和多名证书之间的选择。

<!-- English original
If you’re scratching your head right now, good. Let’s explore this a bit more.
-->

如果你现在正在挠头，那很好。让我们进一步探索一下。

<!-- English original
Depending on the SRE team, certificates might simply imply security. To other SRE teams, certificates might elicit concerns of impact on performance. Yet <em>other</em> SRE teams might question the impact to protocols and cipher suites. And beyond SRE teams comes the question of long-term ownership, integration, changes to request process, workflow, access control, revocation process, certificate rotation, and more.
-->

根据 SRE 团队的不同，证书可能只是暗示安全性。对于其他 SRE 团队，证书可能会引起人们对性能影响的担忧。然而 <em>其他</em> SRE 团队可能会质疑对协议和密码套件的影响。除了 SRE 团队之外，还存在长期所有权、集成、请求流程更改、工作流、访问控制、撤销流程、证书轮换等问题。

<!-- English original
Determining the importance of an integration early on will help avoid technical debt and scaling limitations down the road.
-->

尽早确定整合的重要性将有助于避免未来的技术债务和扩大规模限制。

<!-- English original
<a id="ref-identify_stakeholders"></a>
-->

<a id="ref-identify_stakeholders"></a>

<!-- English original
### Identify Stakeholders
-->

### 确定利益相关方

<!-- English original
<a id="ref-idm45637755451912"></a><a id="ref-idm45637755456744"></a>The smaller the company, the easier the decision-making process is. However, as companies grow, it is important to at least consider factors that will impact scale, slow growth, reduce productivity, and cause headaches down the road. Further, understanding importance also allows us to identify who might be impacted by our decisions so that they can be brought into the fold.
-->

<a id="ref-idm45637755451912"></a><a id="ref-idm45637755456744"></a>公司越小，决策过程就越容易。然而，随着公司的发展，重要的是至少考虑会影响规模、增长缓慢、降低生产力并导致未来令人头疼的因素。此外，了解重要性还可以让我们确定谁可能受到我们的决定的影响，以便将它们带入其中。

<!-- English original
As SREs, we know firsthand the role collaboration plays in site reliability. <a id="ref-idm45637755448744"></a>The earliest SRE teams at Google were embedded with software engineering teams, provided valuable insights into scaling, and took an operational approach to building reliable services. It would only make sense that as we consider the impact of integration, we identify the stakeholders and influencers who will prove key to our project’s overall success.
-->

作为 SRE，我们直接知道协作在站点可靠性方面的作用。<a id="ref-idm45637755448744"></a>Google 最早的 SRE 团队嵌入了软件工程团队，为扩展提供了宝贵的见解，并采用了一种运营方法来构建可靠的服务。只有当我们考虑到整合的影响时，我们才有意义，我们确定了将证明是我们项目整体成功关键的利益相关方和影响者。

<!-- English original
The sense of ownership and importance play a significant role in a project’s success. It goes without saying that people don’t like unplanned work and they don’t like being told what to do. The earlier stakeholders are identified and consulted, the easier it will be to apply ownership and have additional people to work toward the project’s success. Nothing is worse than starting a project and committing time and energy, only to have it shot down by a stakeholder whose role was not considered.
-->

主人翁意识和重要性在项目的成功中起着重要作用。不用说，人们不喜欢计划外的工作，也不喜欢被告知该做什么。较早的利益相关方被识别和咨询，应用所有权并让更多的人为项目的成功而努力就越容易。没有什么比开始一个项目并投入时间和精力更糟糕的了，只是让它被一个不考虑角色的利益相关方击落。

<!-- English original
<a id="ref-decision_making_time"></a>
-->

<a id="ref-decision_making_time"></a>

<!-- English original
### Make a Decision
-->

### 做决定

<!-- English original
<a id="ref-idm45637755442264"></a>After you have established importance and stakeholders, we can begin evaluating the decision to <em>build</em> or <em>buy</em>. Quite often, the build discussion is heavily dependent on the incorporation of an open source solution, which I propose is an altogether new category to be considered: <em>adopt</em>. Let’s break down the differences between each option.
-->

<a id="ref-idm45637755442264"></a>在您确定了重要性和利益相关方之后，我们可以开始评估 <em>build</em> 或 <em>buy</em> 的决定。很多时候，构建讨论在很大程度上依赖于开源解决方案的结合，我建议这是一个需要考虑的全新类别：<em>采用</em>。让我们分解每个选项之间的差异。

<!-- English original
**Build (developed in-house from scratch)**
-->

**构建（从头开始内部开发）**

<!-- English original
Your needs are so custom and innovative that it cannot be done by anyone other than your company. Often, these solutions are open-sourced after battle hardening. Such examples include Kafka by LinkedIn, React by Facebook, and Envoy by Lyft.
-->

您的需求是如此定制和创新，以至于您的公司以外的任何人都无法做到这一点。通常，这些解决方案在战斗硬化后是开源的。这些例子包括 LinkedIn 的 Kafka、Facebook 的 React 和 Lyft 的 Envoy。

<!-- English original
**Buy (SaaS, hosted, or licensed solution)**
-->

**购买（SaaS、托管或许可解决方案）**

<!-- English original
Your needs are common and a paid solution exists to solve that problem.
-->

您的需求很常见，并且存在解决该问题的付费解决方案。

<!-- English original
**Adopt (integration of an open source solution)**
-->

**采用（开源解决方案的集成）**

<!-- English original
Your needs are common and open source solutions exist.
-->

您的需求很常见，并且存在开源解决方案。

<!-- English original
As we deliberate whether to build<em>,</em> buy<em>,</em> or adopt, we might note that some key differences exist in when and where the money is spent. As we consider adopting an open source solution, the <a id="ref-idm45637755437336"></a><a id="ref-idm45637755434968"></a>capital expenditure (CapEx) and operational expense (OpEx) can be difficult to predict. Evaluating and researching an open source project for a <a id="ref-idm45637755433960"></a>Proof-of-Concept (PoC) is relatively inexpensive; however, as the project is utilized at scale, issues such as memory utilization, computational constraints, and storage requirements can quickly exceed benchmarks captured during R&amp;D. Additionally, skilled personnel are necessary not only for initial integration, but also for the continued operation, enhancements, and inevitable upgrades. Open source projects will have bugs that can lead to exposure to significant security vulnerabilities, memory leaks, and loss of data. In some cases, full version upgrades create incompatibilities with other integrations as a result of feature deprecation. Last, but not least, migrating between open source versions introduces <em>breaking changes,</em> often causing full configuration rewrites, loss of backward compatibility, and operational instability. These sorts of issues are generally covered in a single line item in the CapEx table, but that line item should be expanded into its own project operating expense (PrOpEx) table.
-->

当我们考虑是否建造<em>、</em> 购买<em>、</em>或采用时，我们可能会注意到，在何时何地花费资金时存在一些关键差异。当我们考虑采用开源解决方案时，<a id="ref-idm45637755437336"></a><a id="ref-idm45637755434968"></a>资本支出 (CAPEX) 和运营费用 (OPEX) 可能难以预测。评估和研究 <a id="ref-idm45637755433960"></a> 概念验证 (POC) 的开源项目相对便宜；然而，由于项目被大规模使用，诸如内存利用率、计算限制和存储需求等问题可以迅速超过研发期间捕获的基准。此外，熟练的人员不仅是初始整合所必需的，而且对于持续的操作、增强和不可避免的升级也是必要的。开源项目将存在可能导致重大安全漏洞、内存泄漏和数据丢失的漏洞。在某些情况下，由于功能弃用，完整版本升级会导致与其他集成不兼容。最后但同样重要的是，在开源版本之间迁移会引入 <em>突破性的变化，</em> 经常导致完全配置重写、向后兼容性丢失和操作不稳定。这些类型的问题通常在 CAPEX 表中的单个行项目中涵盖，但该行项目应扩展到其自己的项目运营费用 (Propex) 表中。

<!-- English original
As a result, our predictions often aim low if we don’t consult with an experienced project manager. In the buy case, CapEx is generally low with little integration cost, while OpEx is generally <em>perceived</em> as high—perceived because we often do not consider the personnel hours we would otherwise have to spend to produce a similarly operationally viable product. Many of the considerations involved in an open source adoption are resolved by a third-party solution, and they are on the hook for maintaining that operational stability.
-->

因此，如果我们不咨询经验丰富的项目经理，我们的预测往往目标很低。在买入的情况下，资本支出通常很低，集成成本很低，而 Opex 通常 <em>被认为</em> 很高——因为我们经常不考虑我们通常不考虑花费的人员时间来生产类似可操作的可行产品。开源采用中涉及的许多考虑因素都是由第三方解决方案解决的，它们正处于维持运营稳定性的目的。

<!-- English original
Neither adopt nor buy solutions invalidate the need for documentation, maintenance, monitoring, logging, tooling, automation, and all other aspects that define a service. The difference between a PoC, a functional prototype, a Minimum Viable Product (MVP), and a first-class service with high operational integrity resembles the distance between the sun and each planet. Toward the end of this chapter, we address some of the critical facets that define a first-class service.
-->

采用或购买解决方案不会使对文档、维护、监控、日志记录、工具、自动化和定义服务的所有其他方面的需求无效。POC、功能原型、最小可行产品 (MVP) 和具有高操作完整性的一流服务之间的区别类似于太阳与每个行星之间的距离。在本章的结尾，我们讨论了定义一流服务的一些关键方面。

<!-- English original
However, now that we’re at least considering the difference between build, buy, and adopt, we can address some additional points of consideration.
-->

但是，现在我们至少考虑了构建、购买和采用之间的区别，我们可以解决一些额外的考虑点。

<!-- English original
<a id="ref-acknowledge_reality"></a>
-->

<a id="ref-acknowledge_reality"></a>

<!-- English original
### Acknowledge Reality
-->

### 承认现实

<!-- English original
<a id="ref-idm45637755430248"></a>You’re a fantastic SRE. You produce eloquent code. You’re a natural leader. Scalability comes naturally to you. But you aren’t good at everything. It’s likely that you’ve found a niche that allows you to excel. The next interesting project might not be something that should be built from scratch. Not because you can’t, but because business decisions are rife with justifications that go beyond your personal interests. As a responsible SRE, prioritizing business objectives over personal interests can lead to success. The unfortunate reality is that working on something cool is not always what’s best for business.
-->

<a id="ref-idm45637755430248"></a>你是一个很棒的 SRE。你产生雄辩的代码。你是一个天生的领导者。可扩展性对您来说是自然而然的。但你并不擅长一切。您很可能已经找到了一个可以让您脱颖而出的利基市场。下一个有趣的项目可能不应该从头开始构建。不是因为你不能，而是因为商业决策充满了超出你个人利益的理由。作为一个负责任的 SRE，优先考虑业务目标而不是个人利益可以带来成功。不幸的现实是，做一些很酷的事情并不总是最适合商业的。

<!-- English original
As we let that reality sink in, let’s take a look at some other project considerations that we need to assess:
-->

当我们让这个现实沉入其中时，让我们来看看我们需要评估的其他一些项目注意事项：

<!-- English original
- What problem is being solved?
- How does this impact the bottom line?
- Will this impact the critical path?
- Is this a core competency?
- Maturity of a solution?
- Nice to have or need to have?
- Will this have continued adoption?
- What vulnerabilities are exposed?
- What is our CapEx?
- What are our OpExes?
- What are our PrOpExes?
- What are our abandonment expenses?
- Who are our customers?
- To whom are we a customer?
- Did we identify ancillary benefits?
- What is the delta of inception to production?
- What is the integration timeline?
- How will this be monitored?
- Who’s responsible long term?
- What does escalation look like?
- What are the SLAs? Is that critical?
- What are the risks/benefits?
- What is our fallback?
- How to measure success?
- How to tolerate failure?
- What happens if I get hit by a truck?
-->

- 正在解决什么问题？
- 这对底线有何影响？
- 这会影响关键路径吗？
- 这是核心能力吗？
- 解决方案的成熟度？
- 很高兴拥有或需要拥有？
- 这会继续采用吗？
- 暴露了哪些漏洞？
- 我们的资本支出是什么？
- 我们的运营商是什么？
- 我们的 Propexes 是什么？
- 我们的放弃费用是多少？
- 谁是我们的客户？
- 我们是谁的客户？
- 我们确定了辅助福利吗？
- 《盗梦空间与生产的三角洲》是什么？
- 什么是集成时间线？
- 这将如何被监控？
- 长期负责的人是谁？
- 升级是什么样子的？
- 什么是 SLA？这很关键吗？
- 风险/收益是什么？
- 我们的后备是什么？
- 如何衡量成功？
- 如何容忍失败？
- 如果我被卡车撞到了怎么办？

<!-- English original
These points are only a handful of the considerations to keep in the back of your mind when debating whether to buy or adopt. Going through each consideration with your team depends on the significance of the integration. As we consider buy options, it’s worth expanding on a few of these points to provoke additional thoughts that you might not have considered.
-->

在讨论是否购买或采用时，这些要点只是您脑海中的少数考虑因素。与您的团队一起进行每个考虑取决于集成的重要性。在我们考虑买入期权时，值得扩展其中一些要点，以激发您可能没有考虑过的其他想法。

<!-- English original
<a id="ref-is_this_a_core_competencyquestion_mark"></a>
-->

<a id="ref-is_this_a_core_competencyquestion_mark"></a>

<!-- English original
#### Is this a core competency?
-->

#### 这是核心能力吗？

<!-- English original
<a id="ref-idm45637755405592"></a>Always weigh whether a solution/integration under consideration is both your core competency as well as the company’s core competency.
-->

<a id="ref-idm45637755405592"></a>始终权衡所考虑的解决方案/集成是否既是您的核心能力，也是公司的核心竞争力。

<!-- English original
Third parties offer specialized solutions and have teams of engineers working to expand their value proposition by building additional features and services. A Software as a Service (SaaS) solution for log aggregation might be more effective in the long run than trying to adopt an open source solution such as Elasticsearch. You have to decide whether Elasticsearch is really something that you, your team, and your company need to focus on.
-->

第三方提供专门的解决方案，并让工程师团队致力于通过构建其他功能和服务来扩展其价值主张。从长远来看，用于日志聚合的软件即服务 (SaaS) 解决方案可能比尝试采用 Elasticsearch 等开源解决方案更有效。您必须决定 Elasticsearch 是否真的是您、您的团队和您的公司需要关注的事情。

<!-- English original
<a id="ref-integration_timelinequestion_mark"></a>
-->

<a id="ref-integration_timelinequestion_mark"></a>

<!-- English original
#### Integration timeline?
-->

#### 集成时间表？

<!-- English original
<a id="ref-idm45637755402232"></a>However long you think it’s going to take to complete an integration, double it. Then add a little more. A PoC for an open source solution might be easy to implement, but this does not mean that the project is production ready. <a id="ref-idm45637755399384"></a>The definition of <em>production readiness</em> for SREs should encompass testing/staging, monitoring, logging, configuration management, deployment procedure, disaster recovery, and beyond.
-->

<a id="ref-idm45637755402232"></a>无论您认为完成集成需要多长时间，将其加倍。然后再加一点。开源解决方案的 POC 可能很容易实现，但这并不意味着该项目已准备就绪。<a id="ref-idm45637755399384"></a>SRE 的生产准备<em>的定义</em>应包括测试/登台、监控、日志记录、配置管理、部署程序、灾难恢复等。

<!-- English original
With things like CDN, DNS, monitoring, CA, and messaging solutions, implementation of these production readiness factors can prove to be incredibly challenging, and in some cases, impossible. Fortunately, with third-party integrations, especially at larger companies, a variety of teams will evaluate the solution as we work on the integration. You should expect that Legal, Security, and Procurement<sup><a id="ref-ch05fn1-marker"></a>[2](#ref-ch05fn1)</sup> teams will play a role during the purchase process. Each of these teams will introduce its own processes, which can delay getting the third-party solution into production.
-->

有了 CDN、DNS、监控、CA 和消息传递解决方案，这些生产准备因素的实施可能会变得非常具有挑战性，在某些情况下是不可能的。幸运的是，通过第三方集成，尤其是在大型公司中，各种团队将在我们进行集成时评估解决方案。您应该期望法律、安全和采购<sup><a id="ref-ch05fn1-marker"></a>[2](#ref-ch05fn1)</sup> 团队将在购买过程中发挥作用。这些团队中的每一个都将引入自己的流程，这可能会延迟将第三方解决方案投入生产。

<!-- English original
<a id="ref-project_operating_expense_and_abandonment"></a>
-->

<a id="ref-project_operating_expense_and_abandonment"></a>

<!-- English original
#### Project Operating Expense and Abandonment Expense
-->

#### 项目运营费用和放弃费用

<!-- English original
<a id="ref-idm45637755390488"></a>Beyond consideration for the initial cost to purchase goods and services (CapEx, such as hardware, software, and one-time licenses) and the ongoing costs to run and maintain (OpEx, such as monthly server prices, recurring service fees), additional expense categories should be a part of the consideration process.
-->

<a id="ref-idm45637755390488"></a>除了考虑购买商品和服务的初始成本（如硬件、软件和一次性许可证）和持续运行和维护成本（OPEX，如每月服务器价格、经常性服务费用）的初始成本外，额外的费用类别应成为对价过程的一部分。

<!-- English original
**Project Operating Expense (PrOpEx)**
-->

**项目运营费用（PROPEX）**

<!-- English original
<a id="ref-idm45637755388760"></a>Implementation costs for a solution. Typically a single line item in the CapEx table, implementation costs can prove to be a more significant factor in the decision over build, buy, or adopt choices. Implementation costs to consider include services that will be utilized as the solution is implemented, such as legal fees, vulnerability probing, additional monitoring and performance infrastructure, and professional or consulting services. These costs can also expose overlooked OpEx costs.
-->

<a id="ref-idm45637755388760"></a>解决方案的实施成本。通常，资本支出表中的单一项目，实施成本可以证明是决定构建、购买或采用选择的更重要因素。需要考虑的实施成本包括将在实施时使用的服务，例如法律费用、漏洞探测、额外的监控和性能基础设施以及专业或咨询服务。这些成本也可能暴露出被忽视的运营支出成本。

<!-- English original
**Abandonment expense (AbEx)**
-->

**放弃费用（ABEX）**

<!-- English original
<a id="ref-idm45637755386536"></a>This is the cost to abandon a solution to implement another altogether. This is sometimes referred to by the softer term <a id="ref-idm45637755386888"></a><em>migration cost</em>. There is always the potential that adopting an open source solution might result in abandonment in order to buy a fleshed-out SaaS solution, or vice versa. Costs will differ between abandonment scenarios. <a id="ref-idm45637755379256"></a>In the <em>buy-to-adopt</em> scenario, you might be required to pay out contractual obligations such as monthly usage commitments in addition to the incurred costs of restarting a project. <a id="ref-idm45637755378200"></a>In the <em>adopt-to-buy</em> scenario, cost is less of an issue; however, time is a much larger factor. In the previous section, we saw that Legal, Security, and Procurement processes can prolong time to production. It’s in our best interest to plan accordingly and abandon early.
-->

<a id="ref-idm45637755386536"></a>这是放弃一个解决方案来完全实现另一个的成本。这有时被较软的术语 <a id="ref-idm45637755386888"></a><em>迁移成本</em> 提及。总是有可能采用开源解决方案可能会导致放弃购买充足的 SaaS 解决方案，反之亦然。放弃场景之间的成本会有所不同。<a id="ref-idm45637755379256"></a>在 <em>购买到-采纳</em> 场景中，除了重启项目的发生成本外，您可能还需要支付每月使用承诺等合同义务。<a id="ref-idm45637755378200"></a>在<em>采购</em>场景中，成本不是问题；然而，时间是一个更大的因素。在上一节中，我们看到法律、安全和采购流程可以延长生产时间。相应地计划并尽早放弃符合我们的最大利益。

<!-- English original
You should consider AbEx throughout the lifetime of a project. <a id="ref-idm45637755380408"></a>Working with third parties means that we should also consider the <em>buy-to-buy</em> abandonment scenario, as well—that is, leaving one vendor to use a cheaper, more robust vendor’s solution. If you’re not careful, one vendor’s custom solution could cause <a id="ref-idm45637755377464"></a><em>vendor lock-in</em>, ultimately increasing abandonment expense. Vendor lock-in can also tip the scales in the vendor’s favor when it comes time to renegotiate contracts.
-->

您应该在整个项目的整个生命周期中考虑 Abex。<a id="ref-idm45637755380408"></a>与第三方合作意味着我们还应该考虑 <em>买入购买</em> 放弃场景，也就是说，让一个供应商使用更便宜、更强大的供应商解决方案。如果您不小心，一位供应商的自定义解决方案可能会导致 <a id="ref-idm45637755377464"></a><em>供应商锁定</em>，最终增加放弃费用。在重新谈判合同时，供应商锁定还可以使规模对供应商有利。

<!-- English original
> <a id="ref-case_study"></a>
>
> #### Case Study
>
> <a id="ref-idm45637755374232"></a><a id="ref-idm45637755371240"></a>Although LinkedIn worked with a variety of third parties for DNS, CDNs, monitoring, CAs, and the like, we always considered whether a vendor’s solution would cause us to be locked in to a solution. To a less experienced engineer, DNS and CDN appear to be straightforward solutions for steering your users to your home page and accelerating your content, respectively. However, sales engineers at third parties often push features that make their product unique and cool. Even though these are often great features, they are not feasible with competing vendors. Some generic examples of this include Geo-steering provided by a DNS provider or <a id="ref-idm45637755369880"></a>Edge Side Includes (ESI) by CDN/Dynamic Site Acceleration (DSA) providers.
>
> Let’s dive deeper into an example. ESI allows for caching of reusable portions of a page—such as title bars, menus, footers, and so on—to be stitched together in the final delivery at the edge. Although this solution can marginally reduce page load times or improve load on origin servers, ESI implementation is inconsistently implemented across providers.<sup><a id="ref-ch05fn2-marker"></a>[3](#ref-ch05fn2)</sup> After you begin using one solution and its unique features, your cost to undo new and evolving workflows begins to outweigh the cost to implement a competing third party or implement alternate solutions such as server-side includes, alternate compression techniques, or client-side includes/scripting.
-->

> <a id="ref-case_study"></a>
>
> #### 案例分析
>
> <a id="ref-idm45637755374232"></a><a id="ref-idm45637755371240"></a>尽管 LinkedIn 与各种 DNS、CDN、监控、CA 等第三方合作，但我们一直在考虑供应商的解决方案是否会导致我们被锁定在解决方案中。对于经验不足的工程师来说，DNS 和 CDN 似乎是将用户引导至主页和加速内容的简单解决方案。然而，第三方的销售工程师经常推送使他们的产品独特和酷的功能。尽管这些通常是很好的功能，但它们在竞争供应商中是不可行的。这方面的一些通用示例包括由 DNS 提供商提供的地理引导或 <a id="ref-idm45637755369880"></a> 边的包括 (ESI) 的 CDN/动态站点加速 (DSA) 提供商。
>
> 让我们深入了解一个例子。ESI 允许缓存页面的可重用部分——例如标题栏、菜单、页脚等——在边缘的最终交付中拼接在一起。尽管此解决方案可以稍微减少页面加载时间或提高源服务器的负载，但 ESI 实现在跨提供商之间实现不一致。<sup><a id="ref-ch05fn2-marker"></a>[3](#ref-ch05fn2)</sup> 在开始使用一种解决方案及其独特功能后，您撤消新的和不断发展的工作流程的成本开始超过实施竞争第三方或实施替代解决方案（如服务器端包括、备用压缩技术或客户端包含/脚本）的成本。

<!-- English original
After deliberating the risks and benefits to every solution, you may reach the decision to buy. Therefore, it should come as no surprise to the higher-ups that there’s work involved in setting up the third party beyond simple configuration. SREs have an obligation to build world-class solutions, and to that end, we should explore some best practices to move third parties from being <em>ancillary</em> to your tech stack to being an <em>extension</em> of it.<a id="ref-idm45637755366600"></a><a id="ref-idm45637755359688"></a>
-->

在考虑到每个解决方案的风险和收益之后，您可能会做出购买的决定。因此，对于上级来说，在简单配置之外设置第三方所涉及的工作应该不足为奇。SRE 有义务构建世界级的解决方案，为此，我们应该探索一些最佳实践，将第三方从 <em>辅助</em> 转变为您的技术堆栈，成为 <em>扩展</em>。<a id="ref-idm45637755366600"></a><a id="ref-idm45637755359688"></a>

<!-- English original
<a id="ref-third_parties_as_first_class_citizens"></a>
-->

<a id="ref-third_parties_as_first_class_citizens"></a>

<!-- English original
## Third Parties as First-Class Citizens
-->

## 第三方作为一等公民

<!-- English original
<a id="ref-ch05.html4"></a><a id="ref-ch05.html5"></a>In many organizations, you hear the term “first-class citizen” being thrown around in reference to some mission-critical service—for example, auth/login or ads. Rarely will you hear “third party” and “first-class citizen” in the same sentence. By and large, third parties are treated as ancillary to the tech stack. That sentiment is to be expected—if you’re paying another company for its products, features, and services, it’s that company’s responsibility to manage its SLAs. However, your end users (your customers) do not necessarily share that sentiment, nor are they as forgiving. For all intents and purposes, your third-party integrations are an extension of your company.
-->

<a id="ref-ch05.html4"></a><a id="ref-ch05.html5"></a>在许多组织中，您会听到“一流公民”一词被引用到某些关键任务服务——例如，auth/登录或广告。您很少在同一句话中听到“第三方”和“一等公民”。总的来说，第三方被视为技术堆栈的辅助工具。这种情绪是意料之中的——如果您要为另一家公司的产品、功能和服务付费，那么该公司有责任管理其 SLA。但是，您的最终用户（您的客户）不一定分享这种情绪，也不是宽容的。出于所有意图和目的，您的第三方集成是您公司的延伸。

<!-- English original
<a id="ref-when_theyapostrophere_downcomma_youapostr"></a>
-->

<a id="ref-when_theyapostrophere_downcomma_youapostr"></a>

<!-- English original
### When They’re Down, You’re Down
-->

### 当他们倒下时，你会倒下

<!-- English original
<a id="ref-ch05.html6"></a><a id="ref-ch05.html7"></a>Third-party integrations take many forms. As we integrate with third-party solutions, it’s important to define how these can have an impact on our end users. In [Figure 5-1](#ref-third_parties_can_fit_anywhere_around_the), there are a few third-party integration points that have <em>direct</em> and <em>indirect</em> impacts to end-user experience.
-->

<a id="ref-ch05.html6"></a><a id="ref-ch05.html7"></a>第三方集成有多种形式。当我们与第三方解决方案集成时，定义这些解决方案如何对我们的最终用户产生影响非常重要。在[图 5-1](#ref-third_parties_can_fit_anywhere_around_the)中，有一些第三方集成点对最终用户体验有<em>直接</em>和<em>间接</em>的影响。

<!-- English original
<a id="ref-third_parties_can_fit_anywhere_around_the"></a>
-->

<a id="ref-third_parties_can_fit_anywhere_around_the"></a>

<!-- English original
![Third parties can fit anywhere around the edge of your tech stack.](assets/ssre_0501.png)
-->

![第三方可以适合您技术堆栈边缘的任何地方。](assets/ssre_0501.png)

<!-- English original
<em>Figure 5-1. Third parties can fit anywhere around the edge of your tech stack</em>
-->

<em>图 5-1　第三方可以适合您技术堆栈边缘的任何地方</em>

<!-- English original
<a id="ref-direct_impact"></a>
-->

<a id="ref-direct_impact"></a>

<!-- English original
#### Direct impact
-->

#### 直接影响

<!-- English original
<a id="ref-idm45637755344152"></a><a id="ref-idm45637755341768"></a>Quite often, the third-party providers that we work with have a direct impact on site availability, site reliability, and performance. In fact, these third parties are obviously impactful to the overall reliability. Here is a short list of providers with direct impact:
-->

<a id="ref-idm45637755344152"></a><a id="ref-idm45637755341768"></a>很多时候，与我们合作的第三方提供商对站点可用性、站点可靠性和性能有直接影响。事实上，这些第三方显然对整体可靠性有影响。以下是具有直接影响的供应商的简短列表：

<!-- English original
- DNS is the first system that end users experience. When DNS is down, you’re down.
- Edge products, such as site accelerators, wide-area firewall, forward proxies/load balancers, and so on, can suffer congestion issues, human configuration error, and routing failures.
- CDNs for static objects, such as JavaScript and stylesheets, play a role in <em>perceived</em> user experience; improper configuration can lead to ineffective cacheability and high page load times, leading to increased bounce rates. The ability to diagnose and triage performance has become increasingly complicated with <a id="ref-idm45637755338248"></a>Single-Page Application (SPA) frameworks.<sup><a id="ref-ch05fn3-marker"></a>[4](#ref-ch05fn3)</sup>
-->

- DNS 是最终用户体验的第一个系统。当 DNS 关闭时，您会关闭。
- 边缘产品（如站点加速器、广域防火墙、前向代理/负载均衡器等）可能会遭受拥塞问题、人工配置错误和路由故障。
- 用于静态对象（如 JavaScript 和样式表）的 CDN 在 <em>Perceived</em> 用户体验中发挥作用；不正确的配置可能导致无效的缓存性和高页面加载时间，从而导致跳出率增加。借助 <a id="ref-idm45637755338248"></a>单页应用程序 (SPA) 框架，诊断和分类性能的能力变得越来越复杂。<sup><a id="ref-ch05fn3-marker"></a>[4](#ref-ch05fn3)</sup>

<!-- English original
<a id="ref-indirect_impact"></a>
-->

<a id="ref-indirect_impact"></a>

<!-- English original
#### Indirect impact
-->

#### 间接影响

<!-- English original
<a id="ref-idm45637755332760"></a><a id="ref-idm45637755331416"></a>Some providers impact site reliability in less obvious ways. Based on experience, these are third parties that process transactions on the backend of the technology stack. The following are examples of providers with indirect impact:
-->

<a id="ref-idm45637755332760"></a><a id="ref-idm45637755331416"></a>一些供应商以不太明显的方式影响站点可靠性。根据经验，这些是在技术堆栈后端处理交易的第三方。以下是具有间接影响的提供者的示例：

<!-- English original
- Payment processors outages—for instance, failed API key rotation or incorrect billing codes—should not delay user experience. An optimistic approach might use previous billing history to indicate future payment processing success and will simply queue the transaction.
- <a id="ref-idm45637755329048"></a><a id="ref-idm45637755326840"></a>Synthetic and Real-User Monitoring (RUM) are necessary for telemetry; however, use caution when utilizing either for automation.<sup><a id="ref-ch05fn4-marker"></a>[5](#ref-ch05fn4)</sup>
- SMS and email integrations generally have no direct touchpoints between your end users and your tech stack. However, end users have come to expect instant gratification; therefore, undelivered payment receipts or delayed two-factor verification codes will lead to a negative perception of your company.
-->

- 支付处理器中断（例如 API 密钥轮换或不正确的计费代码）不应延迟用户体验。乐观的方法可能会使用以前的结算历史记录来指示未来的支付处理成功，并将简单地排队交易。
- <a id="ref-idm45637755329048"></a><a id="ref-idm45637755326840"></a>远程测量需要合成和真实用户监控 (RUM)；但是，在使用任何一种进行自动化时要小心。<sup><a id="ref-ch05fn4-marker"></a>[5](#ref-ch05fn4)</sup>
- 短信和电子邮件集成通常在您的最终用户和您的技术堆栈之间没有直接的接触点。然而，最终用户已经开始期待即时满足；因此，未送达的付款收据或延迟的两因素验证代码将导致对您的公司的负面看法。

<!-- English original
SREs are not only seeking excellent uptimes, but also a consistent user experience overall. A theoretically simple mitigation strategy for mission-critical services is to establish redundancy. Whether direct or indirect, these mission-critical third-party integrations should be treated as first-class citizens and run like any other service in your tech stack.
-->

SRE 不仅寻求出色的正常运行时间，而且总体上是一致的用户体验。理论上简单的任务关键服务缓解策略是建立冗余。无论是直接的还是间接的，这些关键任务的第三方集成应该被视为一流的公民，并像您的技术堆栈中的任何其他服务一样运行。

<!-- English original
But if third parties are categorized as black boxes, we shouldn’t expect much from them in terms of data, right? That’s simply not true in modern day. More and more third parties are building APIs that allow us to take advantage of running their infrastructure as code, which means we are able to manage configuration, reporting, and a suite of other features to run our third-party products more like services.<a id="ref-idm45637755321752"></a><a id="ref-idm45637755320008"></a>
-->

但是，如果第三方被归类为黑匣子，我们就不应该对他们抱有太多期望，对吧？这在现代根本不是真的。越来越多的第三方正在构建 API，使我们能够利用其基础架构作为代码运行，这意味着我们能够管理配置、报告和一套其他功能来运行我们的第三方产品更像服务。<a id="ref-idm45637755321752"></a><a id="ref-idm45637755320008"></a>

<!-- English original
<a id="ref-running_the_black_box_like_a_service"></a>
-->

<a id="ref-running_the_black_box_like_a_service"></a>

<!-- English original
### Running the Black Box Like a Service
-->

### 像服务一样运行黑匣子

<!-- English original
<a id="ref-idm45637755324072"></a><a id="ref-idm45637755316056"></a>Third-party solutions are not like the services you run in your tech stack; therefore, the consensus view is that they’re black boxes—you put stuff in and get stuff out. Each third-party vendor offers a set of products and features that provide some value propositions. Depending on the vendor, its solution could very well be a black box. However, many modern vendors have come to understand the need for transparency and have built APIs to facilitate integrations. Thus, rather than stamping a vendor as a black box, we should consider a vendor as being on a spectrum.
-->

<a id="ref-idm45637755324072"></a><a id="ref-idm45637755316056"></a>第三方解决方案不像您在技术堆栈中运行的服务；因此，共识的观点是它们是黑匣子——你把东西放进去，把东西拿出来。每个第三方供应商都提供一组提供一些价值主张的产品和功能。根据供应商的不同，它的解决方案很可能是一个黑匣子。然而，许多现代供应商已经开始了解透明度的需求，并构建了 API 以促进集成。因此，与其将供应商标记为黑匣子，不如将供应商视为频谱。

<!-- English original
We can use [Figure 5-2](#ref-not_all_third_party_solutions_are_black_b) as a way to determine where on the spectrum a third-party vendor might land. Let’s take two vendors. Vendor A might have great reporting, tons of monitoring capabilities, simple configurations, access to a robust set of APIs, and high-caliber documentation to maximize self-service. Vendor B could have the best solution with simple configurations through an intuitive portal, but if we’re looking for the ability to utilize Vendor B to help automate processes, limited API access will prevent us from fully implementing its solution. In this example, Vendor A is a very open box, and Vendor B is a more closed solution, perhaps closer to a black box.
-->

我们可以使用 [图 5-2](#ref-not_all_third_party_solutions_are_black_b) 作为确定第三方供应商可能登陆的频谱的一种方式。让我们以两个供应商为例。供应商 A 可能具有出色的报告、大量的监控功能、简单的配置、访问一组强大的 API 和高水准的文档，以最大限度地提高自助服务。供应商 B 可以通过直观的门户获得简单配置的最佳解决方案，但如果我们正在寻找能够利用供应商 B 帮助自动化流程的能力，有限的 API 访问将阻止我们全面实施其解决方案。在这个例子中，供应商 A 是一个非常开放的盒子，而供应商 B 是一个更封闭的解决方案，可能更接近黑匣子。

<!-- English original
<a id="ref-not_all_third_party_solutions_are_black_b"></a>
-->

<a id="ref-not_all_third_party_solutions_are_black_b"></a>

<!-- English original
![Not all third-party solutions are black box.](assets/ssre_0502.png)
-->

![并非所有第三方解决方案都是黑匣子。](assets/ssre_0502.png)

<!-- English original
<em>Figure 5-2. Not all third-party solutions are black box</em>
-->

<em>图 5-2　并非所有第三方解决方案都是黑匣子</em>

<!-- English original
It’s often hard to determine which part of a third-party integration could possibly be treated like a custom-built service. To that end, we need to define the top-level functionality that we are attempting to achieve. After we understand that functionality well, we should refine the activities needed to manage that integration to yield a set of predictable and actionable states. Some of these states might be the following:
-->

通常很难确定第三方集成的哪一部分可能被视为定制服务。为此，我们需要定义我们正在尝试实现的顶级功能。在我们很好地了解功能之后，我们应该优化管理该集成所需的活动，以产生一组可预测和可操作的状态。其中一些状态可能如下：

<!-- English original
**Fully operational**
-->

**全面运作**

<!-- English original
All vendor operations working as expected.
-->

所有供应商操作按预期工作。

<!-- English original
**Operational but degraded performance**
-->

**运行但性能下降**

<!-- English original
Vendor solution is operational but performance is degraded; for example, CDN is delivering content, but objects are being delivered slowly.
-->

供应商解决方案可操作但性能下降；例如，CDN 正在交付内容，但对象正在缓慢交付。

<!-- English original
**Operational but limited visibility**
-->

**可操作但可见性有限**

<!-- English original
Vendor solution is operational but telemetry does not reflect operational state. An example of this with a third-party integration could be reporting API or Log Delivery Service outage if you rely on third-party data to flag service state.
-->

供应商解决方案是可操作的，但遥测不反映操作状态。如果您依靠第三方数据来标记服务状态，那么第三方集成的一个示例可能是 Reporting API 或 Log Delivery Service 中断。

<!-- English original
**Operational but API down**
-->

**可操作但 API 下降**

<!-- English original
Vendor solution is operational but its configuration API and/or portal are down. Vendors typically segregate configuration from operation. Fortunately, we can still be up, operationally, but this might create a bottleneck.
-->

供应商解决方案可操作，但其配置 API 和/或门户已关闭。供应商通常将配置与操作隔离。幸运的是，我们仍然可以在操作上保持领先，但这可能会造成瓶颈。

<!-- English original
**Hard down**
-->

**硬下来**

<!-- English original
Vendor solution is not operational.
-->

供应商解决方案无法运行。

<!-- English original
With third parties, some additional states might include portal outages, processing delays, data consistency issues, regional performance degradation, regional service outages, and so on. The level of observability we have will dictate our success when we’re dealing with these states. Let’s dig into what it takes to help manage these states.
-->

对于第三方，一些额外的州可能包括门户中断、处理延迟、数据一致性问题、区域性能下降、区域服务中断等。当我们处理这些州时，我们的可观察程度将决定我们的成功。让我们深入研究如何帮助管理这些状态。

<!-- English original
<a id="ref-service_level_indicatorscomma_service_lev"></a>
-->

<a id="ref-service_level_indicatorscomma_service_lev"></a>

<!-- English original
### Service-Level Indicators, Service-Level Objectives, and SLAs
-->

### 服务等级指标、服务等级目标和 SLA

<!-- English original
<a id="ref-ch05.html8"></a><a id="ref-ch05.html9"></a>We can’t talk about running a service without talking about Service-Level Indicators (SLI), Service-Level Objectives (SLO), and SLAs. But how do you capture SLIs on services that run outside of your tech stack that are seemingly out of your control? This is where we need to be creative.
-->

<a id="ref-ch05.html8"></a><a id="ref-ch05.html9"></a>我们不能在不谈论服务等级指标 (SLI)、服务等级目标 (SLO) 和 SLA 的情况下谈论运行服务。但是，您如何在似乎无法控制的技术堆栈之外运行的服务上捕获 SLI？这是我们需要创造性的地方。

<!-- English original
<a id="ref-slis_on_black_boxes"></a>
-->

<a id="ref-slis_on_black_boxes"></a>

<!-- English original
#### SLIs on black boxes
-->

#### 黑盒上的 SLI

<!-- English original
<a id="ref-idm45637755309928"></a><a id="ref-idm45637755292824"></a>SLIs for services within our own tech stack are objectively easy to collect. In many cases, it’s a matter of running a daemon to collect operating system/virtual machine/container stats or a library/SDK that we import to emit metrics to our metrics collection cluster. Easy enough. Vendors run their services within their own tech stack. They will not typically emit server-level metrics; however, they do offer a wealth of data in a couple of different forms.
-->

<a id="ref-idm45637755309928"></a><a id="ref-idm45637755292824"></a>我们自己的技术堆栈中的 SLI 服务客观上很容易收集。在许多情况下，运行一个守护程序来收集操作系统/虚拟机/容器统计数据或我们导入的库/SDK 以向我们的指标集群发出指标是一个问题。够轻松。供应商在自己的技术堆栈中运行他们的服务。他们通常不会发出服务器级指标；但是，它们确实以两种不同的形式提供了大量数据。

<!-- English original
<a id="ref-polling_api_informs_slis"></a>
-->

<a id="ref-polling_api_informs_slis"></a>

<!-- English original
##### Polling API informs SLIs
-->

##### 轮询 API 通知 SLI

<!-- English original
<a id="ref-idm45637755281352"></a><a id="ref-idm45637755288104"></a>If your vendor does not offer a robust reporting API, walk away. <a id="ref-idm45637755285592"></a>Reporting APIs will be a first step toward building your SLIs. You should not, however, trust these nor use them as if they were real time. Many vendors will try to keep their reporting APIs as close to “real time” as possible; however, there is <em>always</em> a processing delay. Any provider running a distributed network will likely suffer from some reporting latency—they will need to aggregate, process, and provide a flexible API—and this all comes at a cost that is not necessarily beneficial to their bottom line.
-->

<a id="ref-idm45637755281352"></a><a id="ref-idm45637755288104"></a>如果您的供应商没有提供强大的报告 API，请离开。<a id="ref-idm45637755285592"></a> 报告 API 将是构建 SLI 的第一步。但是，您不应该相信这些也不应该像它们是实时的那样使用它们。许多供应商将尽量使他们的报告 API 尽可能接近“实时”；然而，<em>总是</em>有一个处理延迟。任何运行分布式网络的提供商都可能遭受一些报告延迟——他们需要聚合、处理和提供灵活的 API——这一切都需要付出不一定对他们的底线有益的成本。

<!-- English original
<a id="ref-real_time_data_informs_slis"></a>
-->

<a id="ref-real_time_data_informs_slis"></a>

<!-- English original
##### Real-time data informs SLIs
-->

##### 实时数据通知 SLI

<!-- English original
<a id="ref-idm45637755279864"></a>As technology has progressed, vendors are beginning to offer real-time logs delivered via Syslog, HTTP POST, or SFTP upload. In addition, log processing companies have partnered with these vendors to facilitate integration and dashboards. With these integrations in place, we can see the paradigm shift from <em>the vendor is a black box</em> to <em>the vendor is a partner.</em> With the data on hand, we are allowed to lift the weight of vendor dependency to becoming more self-reliant. If real-time data is offered as a paid service, ask that it be free. Ultimately, you, as an SRE, will utilize this to troubleshoot issues, thus alleviating their customer support.
-->

<a id="ref-idm45637755279864"></a>随着技术的进步，供应商开始提供通过系统日志、HTTP POST 或 SFTP 上传提供的实时日志。此外，日志处理公司还与这些供应商合作，以促进集成和仪表板。有了这些集成，我们可以看到范式的转变从 <em>供应商是一个黑匣子</em> 到 <em>供应商是合作伙伴。</em> 有了手头的数据，我们可以提升供应商依赖的权重，以变得更加自力更生。如果提供实时数据作为付费服务，请要求它是免费的。最终，作为 SRE，您将利用它来解决问题，从而减轻他们的客户支持。

<!-- English original
<a id="ref-synthetic_monitoring_informs_slis"></a>
-->

<a id="ref-synthetic_monitoring_informs_slis"></a>

<!-- English original
##### Synthetic monitoring informs SLIs
-->

##### 综合监控通知 SLI

<!-- English original
<a id="ref-idm45637755282424"></a><a id="ref-idm45637755275896"></a>Trust but verify. Our providers can give us a wealth of data, and it’s unlikely that our vendors would hide anything. But for services that we run that have a very broad scope, such as CDN or DNS, it can often be extremely difficult to triage and diagnose an issue. Synthetic monitoring (APM solutions such as Catchpoint and Keynote) provides an additional layer of detail that could not be seen through service metrics alone. Synthetic tests will often reveal configuration issues, delivery latency, cache efficiency, compression handling, and corner cases that would be difficult to find with log data alone. For SREs that own CDN and DNS, this is becoming critical. And if you’re wondering, synthetic monitoring providers offer both real-time and polling APIs, so you can do more cool stuff with test results.
-->

<a id="ref-idm45637755282424"></a><a id="ref-idm45637755275896"></a>信任但验证。我们的供应商可以为我们提供大量数据，而且我们的供应商不太可能隐藏任何东西。但是对于我们运行的范围非常广的服务（例如 CDN 或 DNS），通常很难对问题进行分类和诊断。综合监控（APM 解决方案，如 Catchpoint 和 Keynote）提供了额外的细节层，仅通过服务指标就无法看到。综合测试通常会揭示单独使用日志数据很难找到的配置问题、交付延迟、缓存效率、压缩处理和角落情况。对于拥有 CDN 和 DNS 的 SRE 来说，这变得至关重要。如果您想知道，合成监控提供商提供实时和轮询 API，因此您可以使用测试结果做更多很酷的事情。

<!-- English original
<a id="ref-rum_informs_slis"></a>
-->

<a id="ref-rum_informs_slis"></a>

<!-- English original
##### RUM informs SLIs
-->

##### 朗姆酒通知 SLI

<!-- English original
<a id="ref-idm45637755258904"></a><a id="ref-idm45637755272232"></a>Nothing is better than real-user data. With advancements made in modern browsers, there is a wealth of information that we can garner from navigation timing and resource timing APIs (client side). RUM can tell you all sorts of information about how users are experiencing your third-party services, which includes CDN, DNS, CA, payment processors, ads, and more.
-->

<a id="ref-idm45637755258904"></a><a id="ref-idm45637755272232"></a>没有什么比真实用户数据更好的了。随着现代浏览器的进步，我们可以从导航时序和资源时序 API（客户端）获得大量信息。RUM 可以告诉您有关用户如何体验第三方服务的各种信息，包括 CDN、DNS、CA、支付处理器、广告等。

<!-- English original
<a id="ref-slos"></a>
-->

<a id="ref-slos"></a>

<!-- English original
#### SLOs
-->

#### 斯洛

<!-- English original
<a id="ref-idm45637755262792"></a><a id="ref-idm45637755261128"></a>SREs typically focus on meeting their SLOs—the agreement between SRE and product owners for how often a service’s SLIs can be out of spec. As an SRE working with a provider, SLOs can be difficult to calculate and even more difficult to define. It’s not simply a matter of carrying over the SLA from the vendor. SREs responsible for third-party integrations might be dealing with multiple vendors simultaneously and support a broad range of product teams, as is the case with payments, ads, CDN, and DNS. In this scenario, the product owners end up being your sibling SRE teams. The SLOs we define in this scenario allow our sibling SRE teams to calculate risk and formulate error budgets.
-->

<a id="ref-idm45637755262792"></a><a id="ref-idm45637755261128"></a>SRE 通常专注于满足他们的 SLO——SRE 和产品所有者之间的协议，即服务的 SLI 多久可能超出规格。作为与供应商合作的 SRE，SLO 可能难以计算，甚至更难定义。这不仅仅是从供应商处结转 SLA 的问题。负责第三方集成的 SRE 可能会同时与多个供应商打交道并支持广泛的产品团队，就像支付、广告、CDN 和 DNS 一样。在这种情况下，产品所有者最终成为您的同级 SRE 团队。我们在这种情况下定义的 SLO 允许我们的同级 SRE 团队计算风险并制定错误预算。

<!-- English original
<a id="ref-negotiating_slas_with_vendors"></a>
-->

<a id="ref-negotiating_slas_with_vendors"></a>

<!-- English original
##### Negotiating SLAs with vendors
-->

##### 与供应商协商 SLA

<!-- English original
<a id="ref-idm45637755269016"></a><a id="ref-idm45637755267224"></a>When you first sign up for service with your vendor, you sign a lot of things, including a <a id="ref-idm45637755256184"></a>Master Service Agreement (MSA), which covers all of the vendor’s products and services, and an SLA. Historically, SREs haven’t had to work with MSAs or SLAs, but with the evolution of the SRE role and broadened scope of work, these agreements are more commonplace for the SRE. That said, if you’re big enough to have a legal team and a procurement team, be sure they are in the loop before signing anything.
-->

<a id="ref-idm45637755269016"></a><a id="ref-idm45637755267224"></a>当您第一次向供应商注册服务时，您签署了很多东西，包括涵盖所有供应商产品和服务的 <a id="ref-idm45637755256184"></a> 主服务协议 (MSA)，以及 SLA。从历史上看，SRE 不必与 MSA 或 SLA 合作，但随着 SRE 角色的演变和工作范围的扩大，这些协议对 SRE 来说更为普遍。也就是说，如果您足够大，可以拥有一个法律团队和一个采购团队，请确保他们在签署任何内容之前处于循环中。

<!-- English original
Often, vendor SLAs provide credits for service when they fail to meet their end of the agreement. Most SLAs include 99.5% uptime. Unless there’s a catastrophic event, these SLA targets are easily met. Things get tricky when we begin to consider SLAs that meet specific needs, such as throughput for large object delivery on a CDN, indexing latency for our log processing companies, or metric accuracy for our synthetic monitoring providers.
-->

通常，供应商 SLA 在未能满足协议终结时提供服务积分。大多数 SLA 包括 99.5% 的正常运行时间。除非发生灾难性事件，否则这些 SLA 目标很容易实现。当我们开始考虑满足特定需求的 SLA 时，事情变得棘手，例如 CDN 上的大对象交付的吞吐量、我们的日志处理公司的索引延迟或我们的综合监控提供商的指标准确性。

<!-- English original
Use the same SLIs and SLOs to inform your SLAs to hold vendors accountable for their service availability and performance. Your procurement team will appreciate the transparency and validation of their hard work.<a id="ref-idm45637755265736"></a><a id="ref-idm45637755249096"></a>
-->

使用相同的 SLI 和 SLO 通知您的 SLA 让供应商对其服务可用性和性能负责。您的采购团队将欣赏他们辛勤工作的透明度和验证。<a id="ref-idm45637755265736"></a><a id="ref-idm45637755249096"></a>

<!-- English original
<a id="ref-playbook_from_staging_to_production"></a>
-->

<a id="ref-playbook_from_staging_to_production"></a>

<!-- English original
### Playbook: From Staging to Production
-->

### 剧本：从舞台到制作

<!-- English original
<a id="ref-ch05.html10"></a>With many of the services we run, we have to adhere to some sort of playbook—a means for running our service in production. This involves a detailed explanation of what the service is intended to do, how to test it, how to deploy it, and how to deal with it should things go sideways.
-->

<a id="ref-ch05.html10"></a>对于我们运行的许多服务，我们必须坚持某种剧本——一种在生产中运行我们的服务的方法。这涉及到服务的目的，如何测试，如何部署以及如何处理它的详细说明，如果事情发生横向。

<!-- English original
<a id="ref-testing_and_staging"></a>
-->

<a id="ref-testing_and_staging"></a>

<!-- English original
#### Testing and staging
-->

#### 测试和分期

<!-- English original
<a id="ref-idm45637755245576"></a><a id="ref-idm45637755244056"></a><a id="ref-idm45637755242696"></a><a id="ref-idm45637755241272"></a>Quarterly releases are ancient history. These days, Continuous Integration (CI) and Continuous Deployment (CD) are standard. We’ve become accustomed to maintaining a deployment pipeline similar to one that is triggered by committing code to master and allowing our automation to run a suite of unit tests, followed by deployment to a staging environment, followed by Selenium testing, followed by canary deployment, and finally production deployment.
-->

<a id="ref-idm45637755245576"></a><a id="ref-idm45637755244056"></a><a id="ref-idm45637755242696"></a><a id="ref-idm45637755241272"></a>季刊发布是古老的历史。如今，持续集成 (CI) 和持续部署 (CD) 是标准配置。我们已经习惯于维护类似于通过将代码提交给 master 并允许我们的自动化运行一套单元测试，然后部署到暂存环境，然后进行 Selenium 测试，然后进行 Canary 部署，以及最终生产部署的部署管道。

<!-- English original
Third-party integrations can pose a different set of challenges with regard to properly testing functionality within staging environments. It’s unlikely that CDN, DNS, certificates, and edge proxy configurations are considered as part of a CI/CD pipeline. It’s even less likely that your staging environment resembles production, if that staging environment even exists. Unfortunately, as these products have been seen as ancillary, little attention has been given to how these technologies play a role in the deployment process.
-->

第三方集成可能会在暂存环境中正确测试功能方面提出一系列不同的挑战。CDN、DNS、证书和边缘代理配置不太可能被视为 CI/CD 管道的一部分。如果存在这种暂存环境，那么您的分期环境与生产的可能性更小。不幸的是，由于这些产品被视为辅助产品，因此很少有人关注这些技术如何在部署过程中发挥作用。

<!-- English original
With the emergence of new players in the CDN, DNS, certificate, edge, and APM space, progress is being made as to how we can configure and manage their respective products via code. As a result, replication of environments has become more feasible. Additionally, some vendors offer some form of staging environment. For example, Akamai offers configuration staging as a standard part of its configuration deployment procedure; the staged configuration is triggered by modifying hostname resolution to target the staging hosts. Staging environments ultimately encourage the creation of unit, regression, and Selenium test regimens.
-->

随着 CDN、DNS、证书、边缘和 APM 领域的新玩家的出现，我们如何通过代码配置和管理他们各自的产品正在取得进展。因此，环境的复制变得更加可行。此外，一些供应商提供某种形式的分期环境。例如，Akamai 提供配置分级作为其配置部署过程的标准部分；通过修改主机名解析来针对分级主机来触发分阶段配置。分期环境最终鼓励创建单元、回归和硒测试方案。

<!-- English original
> <a id="ref-case_study-id00001"></a>
>
> #### Case Study
>
> <a id="ref-idm45637755239336"></a><a id="ref-idm45637755230392"></a><a id="ref-idm45637755238040"></a>For LinkedIn’s CDN integrations, we maintained a suite of regression tests that were executed before and after every configuration change and mapped to a set of content profiles (static images versus JavaScript versus stylesheets). Even though a set of content might have a shared origin server<sup><a id="ref-ch05fn5-marker"></a>[6](#ref-ch05fn5)</sup> and edge hostname/configuration,<sup><a id="ref-ch05fn6-marker"></a>[7](#ref-ch05fn6)</sup> the context-path mapped to different underlying services with a variety of caching headers. Sprites and logos rarely change and are highly cacheable; therefore, query parameters can be ignored, implement long expiries, and disable edge compression. On the contrary, to optimize delivery performance, JavaScript was minified and concatenated to take advantage of a single connection. Further, JavaScript concatenation required query parameters included as part of the cache key, a long expiry, and support for edge compression.
>
> The suite of regression tests validated cacheability, retention rules, negative testing (what happens when something goes wrong; e.g., HTTP 404 or HTTP 500), error handling, compression, and protocol because they vary between each content profile. In addition to running regression tests before and after configuration changes, these tests were also executed periodically. This allowed us to detect modifications to the underlying services acting as origins, thus allowing us to get ahead of any major performance or reliability issues.
-->

> <a id="ref-case_study-id00001"></a>
>
> #### 案例分析
>
> <a id="ref-idm45637755239336"></a><a id="ref-idm45637755230392"></a><a id="ref-idm45637755238040"></a>对于 LinkedIn 的 CDN 集成，我们维护了一套回归测试，这些测试在每次配置更改之前和之后执行，并映射到一组内容配置文件（静态图像与 JavaScript 与样式表）。尽管一组内容可能具有共享的源服务器<sup><a id="ref-ch05fn5-marker"></a>[6](#ref-ch05fn5)</sup>和边缘主机名/配置，但<sup><a id="ref-ch05fn6-marker"></a>[7](#ref-ch05fn6)</sup>将上下文路径映射到具有各种缓存头的不同底层服务。精灵和徽标很少改变并且高度可缓存；因此，查询参数可以被忽略，实现长时间到期，并禁用边缘压缩。相反，为了优化交付性能，JavaScript 被缩小和连接以利用单个连接。此外，JavaScript 连接需要作为缓存键的一部分、长时间到期和支持边缘压缩的查询参数。
>
> 这套回归测试验证了可缓存性、保留规则、负面测试（出现问题时会发生什么；例如，HTTP 404 或 HTTP 500）、错误处理、压缩和协议，因为它们在每个内容配置文件之间有所不同。除了在配置更改之前和之后运行回归测试外，这些测试还会定期执行。这使我们能够检测到作为起源的底层服务的修改，从而使我们能够领先于任何主要的性能或可靠性问题。

<!-- English original
<a id="ref-monitoring"></a>
-->

<a id="ref-monitoring"></a>

<!-- English original
#### Monitoring
-->

#### 监测

<!-- English original
<a id="ref-ch05.html11"></a><a id="ref-ch05.html12"></a>There are two categories of monitoring that we should consider with third-party solutions: <a id="ref-idm45637755222216"></a><em>integration monitoring</em> (is the integration working?) and <a id="ref-idm45637755223704"></a><em>impact monitoring</em> (what impact does the solution have on our users?). Obviously, we want to ensure that the integrated service (CDN, message processor, etc.) is stable; hence, we should be looking at whether the third party is up or down. Additionally, we want to know when the integrated service is dropping connections, becoming overloaded, or introducing processing delays. Some third-party integrations rely entirely on APIs; thus, monitoring the integration is a bit more straightforward, as is the case with an SMS or email provider.
-->

<a id="ref-ch05.html11"></a><a id="ref-ch05.html12"></a>第三方解决方案需要考虑两类监控：<a id="ref-idm45637755222216"></a><em>集成监控</em>（集成工作？）和<a id="ref-idm45637755223704"></a><em>影响监控</em>（解决方案对我们的用户？）。显然，我们要确保集成服务（CDN、消息处理器等）稳定；因此，我们应该看看第三方是向上还是向下。此外，我们想知道集成服务何时断开连接、过载或引入处理延迟。一些第三方集成完全依赖于 API；因此，监控集成更简单一些，就像短信或电子邮件提供商的情况一样。

<!-- English original
Impact monitoring is a bit different. When we relinquish some control of our site to third parties—for example, content delivery by CDN or steering to data centers by DNS providers—monitoring a third party’s impact on our users becomes a bit more challenging. To understand how end users are impacted by these critical path integrations, we should rely on synthetic monitoring or RUM.
-->

影响监控有点不同。当我们将网站的部分控制权交给第三方时（例如，CDN 的内容交付或 DNS 提供商的数据中心），监控第三方对我们用户的影响变得更具挑战性。为了了解最终用户如何受到这些关键路径集成的影响，我们应该依赖于综合监控或 RUM。

<!-- English original
<a id="ref-uses_for_synthetic_monitoring"></a>
-->

<a id="ref-uses_for_synthetic_monitoring"></a>

<!-- English original
##### Uses for synthetic monitoring
-->

##### 用于合成监测的用途

<!-- English original
<a id="ref-idm45637755217336"></a><a id="ref-idm45637755215608"></a>Synthetic monitoring is a dimension of end-user experience testing that relies on probes or nodes that run canned tests at regular intervals. Many third parties specialize in this type of APM solution; these include Catchpoint, Keynote, Gomez, Pingdom, and Thousand Eyes. This type of monitoring is great for things as simple as testing whether an endpoint is up or down, or as complicated as transactional workflows.
-->

<a id="ref-idm45637755217336"></a><a id="ref-idm45637755215608"></a>综合监控是最终用户体验测试的一个维度，它依赖于定期运行罐装测试的探测器或节点。许多第三方专门研究这种类型的 APM 解决方案；这些包括 Catchpoint、Keynote、Gomez、Pingdom 和千眼。这种类型的监控非常适合简单地测试端点是向上还是向下，或者像事务性工作流一样复杂的事情。

<!-- English original
Here are some things to do:
-->

以下是一些要做的事情：

<!-- English original
- Utilize real-time push APIs rather than polling for aggregated test data. Polling APIs will cause delayed Mean Time to Detect (MTTD) if you’re using synthetic tests to identify failures due to reporting aggregation delays. Push APIs can ensure that you get the raw results.
- Create multiple synthetic tests for each CDN/edge configuration. Each CDN can behave differently within the same region, and synthetic tests can possibly reflect regional performance and reliability issues.
- Monitor for content errors such as HTTP error codes or connection resets or timeouts on child assets (not just base page) to better understand how a CDN provider is handling your content.
- Run DNS tests against authoritative name servers so that you remain aware of issues related to your traffic steering; testing against default resolvers will not isolate issues to your DNS provider(s).
- Ensure good test node coverage over your highest-traffic geographies and maintain low test intervals to ensure maximum test data. This will allow you to flag for errors from a consensus of servers over a smaller rolling window.
-->

- 利用实时推送 API 而不是对聚合测试数据进行轮询。如果您使用合成测试来识别因报告聚合延迟而导致的故障，则轮询 API 将导致延迟检测平均时间 (MTTD)。推送 API 可以确保您获得原始结果。
- 为每个 CDN/EDGE 配置创建多个合成测试。每个 CDN 在同一区域内的行为可能不同，综合测试可能反映区域性能和可靠性问题。
- 监控 HTTP 错误代码或连接重置或子资产（不仅仅是基本页面）的超时等内容错误，以更好地了解 CDN 提供商如何处理您的内容。
- 针对权威名称服务器运行 DNS 测试，以便您了解与流量指导相关的问题；针对默认解析器进行测试不会将问题隔离到您的 DNS 提供商。
- 确保在您的流量最高的地理位置上良好的测试节点覆盖率，并保持低测试间隔以确保最大的测试数据。这将允许您在较小的滚动窗口上标记服务器共识中的错误。

<!-- English original
And here are some pitfalls to avoid:
-->

以下是一些需要避免的陷阱：

<!-- English original
- Don’t rely on polling of third-party reporting APIs. This data is generally aggregated.
- Don’t configure long test intervals to save money. Long test execution intervals will limit granularity. Because each node will generally run a test only once within a given interval, it’s unlikely that monitoring consecutive events from a single node will flag failures. Instead, consensus for a test over a given interval might prove more fruitful.
- Don’t run static page tests to monitor your CDNs. Synthetic test nodes will likely hit the same CDN edge Point-of-Presence (PoP) repeatedly and artificially improve cache efficiency anyway. Therefore, static page testing will tell you only how well a CDN serves cached content; this does not represent how well a CDN serves content from origin to end user.
- Don’t pick nodes for the sake of picking nodes. Some nodes might not be on eyeball networks (such as Comcast or Time Warner); instead, nodes sit on Backbone networks in data centers or peering facilities. Performance data from backbone networks might not be a reflection of what real eyeball networks experience.
- Don’t select nodes that are regionally disparate from your actual users. Selecting a node in Timbuktu when most of your customers are in North America is simply illogical.
-->

- 不要依赖第三方报告 API 的轮询。该数据通常是汇总的。
- 不要配置长测试间隔以节省资金。较长的测试执行间隔将限制粒度。因为每个节点通常只在给定的间隔内运行一次测试，因此从单个节点监控连续事件不太可能标记失败。相反，在给定区间内进行测试的共识可能会证明更有成效。
- 不要运行静态页面测试来监控您的 CDN。合成测试节点可能会反复击中相同的 CDN 边缘存在点 (POP) 并人为地提高缓存效率。因此，静态页面测试只会告诉您 CDN 对缓存内容的服务程度；这并不代表 CDN 对从原点到最终用户的内容的服务程度。
- 不要为了挑选节点而选择节点。一些节点可能不在眼球网络上（例如康卡斯特或时代华纳）；相反，节点位于数据中心或对等设施中的骨干网络上。来自骨干网络的性能数据可能无法反映真实眼球网络的体验。
- 不要选择与实际用户不同的区域。当您的大多数客户都在北美时，在 Timbuktu 中选择一个节点是不合逻辑的。

<!-- English original
<a id="ref-uses_for_rum"></a>
-->

<a id="ref-uses_for_rum"></a>

<!-- English original
##### Uses for RUM
-->

##### 用于朗姆酒

<!-- English original
<a id="ref-idm45637755202200"></a>RUM also falls within the dimension of end-user experience testing. The key distinction is that RUM is executed on the client side. The improvements in browser APIs have allowed for enhanced reporting data. We now have access to navigation timing APIs—page load time—and more interestingly, resource timing APIs—per object load times—across most modern browsers. The same third parties that offer a synthetic monitoring solution often offer a complementary RUM solution in the form of a JavaScript beacon.
-->

<a id="ref-idm45637755202200"></a>RUM 也属于最终用户体验测试的维度。关键的区别是 RUM 在客户端执行。浏览器 API 的改进允许增强的报告数据。我们现在可以访问大多数现代浏览器中的导航计时 API（页面加载时间），更有趣的是，每个对象加载时间的资源计时 API。提供合成监控解决方案的同一第三方通常以 JavaScript 信标的形式提供互补的 RUM 解决方案。

<!-- English original
Here are some things to do:
-->

以下是一些要做的事情：

<!-- English original
- Take advantage of both navigation and resource timing APIs to pinpoint content delivery issues.
- If using vendor-agnostic hostnames (hostnames that are not vendor specific), implement a custom header to identify which third-party vendor was responsible for object delivery.
- If your company has a Data Science/Performance team, it is likely that real-user data is already being collected and processed through a data pipeline. They might be enticed to enhance that data pipeline to include enhanced delivery details from resource timing APIs.
- Ensure Security and Privacy teams evaluate the RUM beacons that you are considering using. This is especially important because RUM can expose personally identifiable information (PII), cookies, and IP details. This might run afoul of the EU’s General Data Protection Regulation (GDPR)<sup><a id="ref-ch05fn7-marker"></a>[8](#ref-ch05fn7)</sup> compliance rules, which went into effect on May 25, 2018.
-->

- 利用导航和资源时序 API 来确定内容交付问题。
- 如果使用与供应商无关的主机名（不是供应商特定的主机名），请实现自定义标头以确定哪个第三方供应商负责对象交付。
- 如果您的公司拥有数据科学/绩效团队，则很可能已经通过数据管道收集和处理了真实用户数据。他们可能会被诱使增强该数据管道以包含来自资源定时 API 的增强交付详细信息。
- 确保安全和隐私团队评估您正在考虑使用的朗姆酒信标。这一点尤其重要，因为 Rum 可以公开个人身份信息 (PII)、Cookie 和 IP 详细信息。这可能与欧盟的一般数据保护条例（GDPR）<sup><a id="ref-ch05fn7-marker"></a>[8](#ref-ch05fn7)</sup> 合规性规则相冲突，该规则于 2018 年 5 月 25 日生效。

<!-- English original
Again, here are some pitfalls to avoid:
-->

同样，这里有一些要避免的陷阱：

<!-- English original
- Don’t reinvent the wheel; if you have a Data Science or other team concerned about RUM, it might already have a data pipeline<sup><a id="ref-ch05fn8-marker"></a>[9](#ref-ch05fn8)</sup> that we can utilize. Similarly, Google, Amazon Web Services (AWS), and others offer solutions for message queueing and streaming.
- <a id="ref-idm45637755185976"></a>Don’t rely on third-party APIs as a conduit for monitoring third-party health. Third parties generally do an excellent job of performing what they’re paid to do; however, their reporting APIs are not necessarily their core competency. If you rely on third-party reporting APIs, you are likely relying on data that is stale or inaccurate. This is because of data aggregation delays, processing delays, data pruning, and repackaging of that data for your consumption. Instead, we want to rely on as much real data as possible, such as data that can be pulled from logs in real time.
-->

- 不要重新发明轮子；如果您有一个数据科学或其他关注朗姆酒的团队，它可能已经有一个我们可以使用的数据管道<sup><a id="ref-ch05fn8-marker"></a>[9](#ref-ch05fn8)</sup>。同样，Google、Amazon Web Services (AWS) 和其他人为消息队列和流式传输提供解决方案。
- <a id="ref-idm45637755185976"></a>不要依赖第三方 API 作为监控第三方健康的渠道。第三方通常在执行他们有报酬的事情方面做得很好；然而，他们的报告 API 不一定是他们的核心能力。如果您依赖第三方报告 API，您可能依赖于陈旧或不准确的数据。这是因为数据聚合延迟、处理延迟、数据修剪和重新打包数据供您使用。相反，我们希望依赖尽可能多的真实数据，例如可以实时从日志中提取的数据。

<!-- English original
> <a id="ref-case_study-id00002"></a>
>
> ##### Case Study
>
> <a id="ref-idm45637755187528"></a><a id="ref-idm45637755186552"></a>Many large organization use a combination of synthetic and RUM to diagnose issues. While at LinkedIn, my team was responsible for synthetic monitoring, and we grew the suite of tests 15-fold to cover all products and detect issues. Synthetic monitoring was utilized to identify content delivery issues in a variety of ways for CDN and DNS and was a great secondary resource for identifying issues with configuration changes.<a id="ref-idm45637755176504"></a><a id="ref-idm45637755178024"></a>
-->

> <a id="ref-case_study-id00002"></a>
>
> ##### 案例分析
>
> <a id="ref-idm45637755187528"></a><a id="ref-idm45637755186552"></a>许多大型组织使用合成和朗姆酒的组合来诊断问题。在 LinkedIn 期间，我的团队负责合成监控，我们将测试套件扩大了 15 倍，以涵盖所有产品并检测问题。综合监控用于以多种方式识别 CDN 和 DNS 的内容交付问题，并且是识别配置更改问题的重要辅助资源。<a id="ref-idm45637755176504"></a><a id="ref-idm45637755178024"></a>

<!-- English original
<a id="ref-tooling"></a>
-->

<a id="ref-tooling"></a>

<!-- English original
#### Tooling
-->

#### 工具

<!-- English original
<a id="ref-idm45637755182776"></a><a id="ref-idm45637755181336"></a>Tooling is a critical part of our third-party integration, especially in a larger organization. As an SRE responsible for third-party integrations, we want to avoid being a <a id="ref-idm45637755181688"></a>choke point as much as possible. To that end, we should build systems that take advantage of everything the third party has to offer via APIs. These APIs facilitate integrations by allowing you to build the tools needed to effectively manage your third-party integrations. As these APIs are employed, we will want to consider AbEx and avoid the use of custom features that could create vendor lock-in. We can see an example of this in CDN purge APIs—some vendors utilize surrogate keys, some utilize some form of regular expression, some utilize wildcards, and some utilize batching. Any of these implementations into our regular workflow could cause an issue if we need to replace or add another vendor’s solution.
-->

<a id="ref-idm45637755182776"></a><a id="ref-idm45637755181336"></a>工具是我们第三方集成的关键部分，尤其是在较大的组织中。作为负责第三方集成的 SRE，我们希望尽可能避免成为 <a id="ref-idm45637755181688"></a> 阻塞点。为此，我们应该构建利用第三方通过 API 提供的一切的系统。这些 API 通过允许您构建有效管理第三方集成所需的工具来促进集成。由于使用了这些 API，我们将考虑 ABEX 并避免使用可能创建供应商锁定的自定义功能。我们可以在 CDN 清除 API 中看到一个例子——一些供应商使用替代密钥，一些使用某种形式的正则表达式，一些使用通配符，有些则利用批处理。如果我们需要替换或添加其他供应商的解决方案，我们常规工作流程中的任何这些实现都可能导致问题。

<!-- English original
Further removing us from being a choke point, we want to avoid any integration that requires we play a role in access control. Managing access to vendor portals for every engineer is overly cumbersome and has the potential to lead to security issues and technical debt.
-->

进一步将我们从阻塞点中移除，我们希望避免任何需要我们在访问控制中发挥作用的集成。管理每个工程师对供应商门户的访问过于繁琐，并且有可能导致安全问题和技术债务。

<!-- English original
Finally, as we create tooling around our vendor’s API, it’s critical that we consider abandonment. Try to maintain a modular architecture to support a variety of third parties. This layer of abstraction allows for additional providers and swapability should a third-party vendor need to be replaced.
-->

最后，当我们围绕供应商的 API 创建工具时，我们考虑放弃是至关重要的。尝试维护模块化架构以支持各种第三方。如果需要更换第三方供应商，这一抽象层允许额外的提供者和可交换性。

<!-- English original
> <a id="ref-case_study-id00003"></a>
>
> #### Case Study
>
> For years, LinkedIn has worked with upward of six CDNs and three DNS providers. To prevent becoming a choke point, we implemented tools that allowed for tedious, manual processes to be implemented across all providers uniformly. Tasks such as content purge, DNS record changes, and reporting data are handled via centralized systems. Requests are abstracted and data is normalized to maximize implementations across each provider.
-->

> <a id="ref-case_study-id00003"></a>
>
> #### 案例分析
>
> 多年来，LinkedIn 一直与超过六个 CDN 和三个 DNS 提供商合作。为了防止成为阻塞点，我们实现了允许在所有提供商之间统一实施繁琐的手动流程的工具。诸如内容清除、DNS 记录更改和报告数据等任务通过集中式系统进行处理。对请求进行抽象和数据标准化，以最大限度地实现每个提供程序的实现。

<!-- English original
<a id="ref-automation"></a>
-->

<a id="ref-automation"></a>

<!-- English original
#### Automation
-->

#### 自动化

<!-- English original
<a id="ref-idm45637755174440"></a><a id="ref-idm45637755172840"></a>As an extension of tooling, we want to be able to automate some of the functionality of our third-party solutions as much as possible. The possibilities here are endless and fully depend on how you make use of your third party’s APIs. To give you an idea of what we can do, let’s look at the following examples:
-->

<a id="ref-idm45637755174440"></a><a id="ref-idm45637755172840"></a>作为工具的扩展，我们希望能够尽可能地自动化我们第三方解决方案的一些功能。这里的可能性是无穷无尽的，完全取决于您如何使用第三方的 API。为了让您了解我们可以做什么，让我们看以下示例：

<!-- English original
**Automating content removal on account closure**
-->

**在帐户关闭时自动删除内容**

<!-- English original
When a user closes their account, certain privacy laws apply and require that user PII is deleted. As a result, it’s possible to utilize your company’s data pipeline (or similar message queue) to identify such events to automate the image removal process. This will be necessary for GDPR compliance.
-->

当用户关闭其帐户时，某些隐私法律适用并要求删除用户 PII。因此，可以利用您公司的数据管道（或类似的消息队列）来识别此类事件以自动化图像删除过程。这对于 GDPR 合规性是必要的。

<!-- English original
**Automating data center/endpoint selection**
-->

**自动化数据中心/端点选择**

<!-- English original
In the event that a critical service is down behind an endpoint, we can use DNS APIs to steer traffic away from the affected endpoint.
-->

如果关键服务出现在端点后面，我们可以使用 DNS API 来引导流量远离受影响的端点。

<!-- English original
**Automating certificate renewal**
-->

**自动更新证书**

<!-- English original
In the event that certificates are ready to expire, you could easily use your CA’s API to reinstall certificates to your endpoints rather than relying on manual intervention or outage.<strong></strong>
-->

如果证书已准备就绪，您可以轻松地使用 CA API 将证书重新安装到端点，而不是依赖于手动干预或中断。<strong></strong>

<!-- English original
<a id="ref-logging"></a>
-->

<a id="ref-logging"></a>

<!-- English original
#### Logging
-->

#### 注册

<!-- English original
<a id="ref-idm45637755168424"></a><a id="ref-idm45637755166648"></a><a id="ref-idm45637755155880"></a><a id="ref-idm45637755154808"></a><a id="ref-idm45637755153416"></a>Third-party reporting APIs are generally not great. Often, the reporting data we receive via pull APIs are aggregated, processed, and scrubbed. Aggregation delays are common with pull API and should not necessarily be used for raising alerts. As an SRE, we need to know what’s happening now, not what happened 15 minutes ago. To that end, third-party integrations have often been looked at as black boxes with little to no visibility into their operations.
-->

<a id="ref-idm45637755168424"></a><a id="ref-idm45637755166648"></a><a id="ref-idm45637755155880"></a><a id="ref-idm45637755154808"></a><a id="ref-idm45637755153416"></a>第三方报告 API 通常不是很好。通常，我们通过 Pull API 收到的报告数据是聚合、处理和清理的。聚合延迟在 Pull API 中很常见，不一定用于发出告警。作为 SRE，我们需要知道现在发生了什么，而不是 15 分钟前发生的事情。为此，第三方集成通常被视为黑匣子，几乎看不到其运营的可见性。

<!-- English original
But times have changed. Many third parties offer real-time data feeds that include all sorts of useful data; CDNs are offering delivery receipts for every object; DNS providers are offering query data; and synthetic monitoring providers offer granular test data.
-->

但时代变了。许多第三方提供包括各种有用数据的实时数据馈送；CDN 为每个对象提供交货收据；DNS 提供商提供查询数据；合成监控提供商提供粒度测试数据。

<!-- English original
The benefit to all of this available data is that we’re able to build with it as we see fit. However, this is also a risk. Just because we have the data does not mean that it’s entirely useful. As we utilize real-time logging data, we need to be sure we’re utilizing what we need to supplement our monitoring as well as provide a way to track down issues. For example, CDN logs can include a browser type, extension details, client IP details, cookies, and other request headers. Much of this is unnecessary for most applications, such as regional isolation of HTTP response codes.
-->

所有这些可用数据的好处是我们能够根据我们认为合适的方式构建它。然而，这也是一个风险。仅仅因为我们有数据并不意味着它完全有用。当我们利用实时记录数据时，我们需要确保我们正在利用我们需要的内容来补充我们的监控，并提供一种追踪问题的方法。例如，CDN 日志可以包括浏览器类型、扩展详细信息、客户端 IP 详细信息、Cookie 和其他请求标头。对于大多数应用程序，例如 HTTP 响应代码的区域隔离，其中大部分是不必要的。

<!-- English original
Finally, logging can be absurdly expensive. Not only do some vendors charge for the delivery of this data, but you’re also responsible for consuming, indexing, processing, and retaining it. This can be a large undertaking in and of itself, and you should approach it with caution.
-->

最后，日志记录可能非常昂贵。一些供应商不仅为这些数据的交付收费，而且您还负责消费、索引、处理和保留这些数据。这本身可能是一项艰巨的任务，您应该谨慎对待它。

<!-- English original
<a id="ref-disaster_planning"></a>
-->

<a id="ref-disaster_planning"></a>

<!-- English original
#### Disaster planning
-->

#### 灾害规划

<!-- English original
<a id="ref-idm45637755147912"></a><a id="ref-idm45637755145320"></a>Although we don’t like to think about it, working with a third-party vendor incurs some risk. As part of our playbook, we will need to consider what to do when the vendor is <em>hard down</em>. Disaster planning should include considerations for the removal of the third party altogether. You will likely have to consider the following:
-->

<a id="ref-idm45637755147912"></a><a id="ref-idm45637755145320"></a>尽管我们不喜欢考虑它，但与第三方供应商合作会带来一些风险。作为我们剧本的一部分，我们需要考虑当供应商 <em>硬</em> 时该怎么做。灾害规划应包括对第三方完全撤职的考虑。您可能必须考虑以下事项：

<!-- English original
- Maintaining an additional (as active or standby) provider
- Having capacity to serve requests ourselves
- Queueing requests to be handled later
-->

- 维护额外的（作为活动或备用）提供商
- 有能力自己服务请求
- 排队请求稍后处理

<!-- English original
Removal of a CDN might require that we accept a certain amount of latency. Removal of a payment processor might require an optimistic approach to ensure a good customer experience. Some delay in a welcome message or payment receipt via email might not be entirely noticeable to an end user. Remember, slow is better than down.
-->

删除 CDN 可能需要我们接受一定数量的延迟。删除支付处理器可能需要一种乐观的方法来确保良好的客户体验。欢迎消息或通过电子邮件收据的一些延迟对最终用户可能并不完全明显。记住，慢比下来好。

<!-- English original
<a id="ref-communication"></a>
-->

<a id="ref-communication"></a>

<!-- English original
#### Communication
-->

#### 通讯

<!-- English original
<a id="ref-idm45637755136328"></a><a id="ref-idm45637755140872"></a>With third-party integrations, it’s important to not live in a silo. Talking to a solutions or sales engineer actually plays to your advantage for discussing product enhancements, discovering unknown or underutilized features, understanding their product roadmap, and preparing third parties for future events such as product releases. Additionally, it pays to maintain bidirectional communication to align priorities. Third-party vendors should be under NDA; therefore, it’s helpful to communicate any upcoming projects that might alter the relationship.
-->

<a id="ref-idm45637755136328"></a><a id="ref-idm45637755140872"></a>通过第三方集成，重要的是不要生活在孤岛中。与解决方案或销售工程师交谈在讨论产品增强、发现未知或未充分利用的功能、了解其产品路线图以及为未来的产品发布等未来活动做好准备方面对您有利。此外，维持双向通信以调整优先级是值得的。第三方供应商应在 NDA 下；因此，交流任何可能改变关系的项目会很有帮助。

<!-- English original
Establishing a regular call cadence can be useful but might not be ideal for all SREs. Often, these calls are tedious are time-consuming, and can conflict with production issues. Additionally, there is a bit of organization required, especially when you’re working with multiple vendors. To that end, it’s often a good idea to work with a project manager or someone similar who can facilitate these calls and keep detailed notes. Support from a project manager will help you keep your vendors aligned with your team’s and company’s priorities.
-->

建立常规呼叫节奏可能很有用，但可能并不适合所有 SRE。通常，这些调用很乏味，很耗时，并且可能与生产问题发生冲突。此外，还需要一些组织，尤其是在与多个供应商合作时。为此，与项目经理或类似的人一起工作通常是一个好主意，他们可以促进这些电话并保留详细的笔记。项目经理的支持将帮助您的供应商与您的团队和公司的优先事项保持一致。

<!-- English original
<a id="ref-decommissioning"></a>
-->

<a id="ref-decommissioning"></a>

<!-- English original
#### Decommissioning
-->

#### 退役

<!-- English original
<a id="ref-idm45637755138488"></a><a id="ref-idm45637755125624"></a>When it comes time to decommission a service, we consider all of our dependencies. The same is true of dealing with third parties. We obviously need to consider removal of tooling, service monitoring, alerts, and data collection services/endpoints. In addition, we are obliged to consider a few other dependencies that play a role in the integration.
-->

<a id="ref-idm45637755138488"></a><a id="ref-idm45637755125624"></a>当需要停用一项服务时，我们会考虑我们所有的依赖项。与第三方打交道也是如此。我们显然需要考虑删除工具、服务监控、告警和数据收集服务/终端。此外，我们有义务考虑在集成中发挥作用的其他一些依赖项。

<!-- English original
Sometimes, termination is not as simple as stating “you’re fired.” Terms of the termination are generally stated in your service agreements. If you’re deciding to terminate a contract for financial reasons, you might be able to negotiate in advance of termination. <a id="ref-idm45637755133480"></a>In these cases, use caution when evaluating contracts that include Most Favored Customer (MFC) clauses because these often make it harder to negotiate a better deal. Some agreements also allow for autorenewal months prior to a contract’s end date. Your legal and procurement teams might have prevented this, but it’s important to look at the contract and discuss termination with them.
-->

有时，终止并不像说“你被解雇”那么简单。终止条款通常在您的服务协议中说明。如果您出于经济原因决定终止合同，您可能可以在终止之前进行谈判。<a id="ref-idm45637755133480"></a>在这些情况下，在评估包含最受青睐的客户 (MFC) 条款的合同时要小心，因为这些通常会使谈判更难达成更好的交易。一些协议还允许在合同结束日期之前进行自动续订。您的法律和采购团队可能已经阻止了这一点，但重要的是查看合同并与他们讨论终止。

<!-- English original
Communication obviously played a role in the purchase and ongoing relationship of your third-party integration. <a id="ref-idm45637755121256"></a><a id="ref-idm45637755128424"></a><a id="ref-idm45637755123160"></a>Communication is even more critical during contract termination. If, for instance, the third party was not meeting SLAs but that was never communicated, it’s not necessarily fair to that vendor and could prove costly for the third-party sales teams.
-->

沟通显然在您的第三方集成的购买和持续关系中发挥了作用。<a id="ref-idm45637755121256"></a><a id="ref-idm45637755128424"></a><a id="ref-idm45637755123160"></a>在合同终止期间，沟通更为关键。例如，如果第三方没有与 SLA 会面，但从未与 SLA 进行沟通，那么它对该供应商不一定是公平的，并且可能证明对第三方销售团队来说是昂贵的。

<!-- English original
The tech industry is small, and stories of a bad breakup will haunt you and your company. These stories could play a role in your future integration attempts. Sales organizations remember which customers were most difficult to work with, and salespeople move between companies, especially within the same industry. Failure to communicate during the decommissioning process can tarnish reputations and complicate future relationships.
-->

科技行业很小，分手的故事会困扰您和您的公司。这些故事可能会在您未来的集成尝试中发挥作用。销售组织记得哪些客户最难与之合作，销售人员在公司之间移动，尤其是在同一行业中。在退役过程中未能沟通会损害声誉并使未来的关系复杂化。

<!-- English original
The best way to avoid this is to communicate your intent to terminate a third party well in advance of the end date—at least a quarter ahead. This gives the third-party sales team an opportunity to rectify any problems that might have persisted during the integration life cycle. We vote with our dollars. Losing a large enough customer can incentivize a third party to prove themselves.
-->

避免这种情况的最佳方法是在结束日期之前（至少提前四分之一）传达您打算终止第三方的意图。这使第三方销售团队有机会纠正在集成生命周期中可能存在的任何问题。我们用我们的美元投票。失去足够大的客户可以激励第三方证明自己。

<!-- English original
<a id="ref-closing_thoughts"></a>
-->

<a id="ref-closing_thoughts"></a>

<!-- English original
## Closing Thoughts
-->

## 结束思想

<!-- English original
Many SREs consider working with third-party solutions to be a disappointment from both an intellectual-challenge and career-path perspective. Not only would we rather solve large problems by building our own custom, in-house solutions, but we’re often encouraged to do so to advance our professional trajectory. However, custom solutions are not necessarily in the best interest of our company or our end users.
-->

许多 SRE 认为与第三方解决方案合作从智力挑战和职业道路的角度来看都是令人失望的。我们不仅宁愿通过建立自己的定制内部解决方案来解决大问题，而且我们经常被鼓励这样做以推进我们的专业轨迹。但是，定制解决方案不一定符合我们公司或我们的最终用户的最佳利益。

<!-- English original
Quite often, buy options offer as much of a challenge as the build or adopt options. We should shift our mindset away from third-party solutions getting in the way of our creativity and instead consider how a third-party solution plays a role in end-user experience and site reliability.
-->

很多时候，购买期权提供的挑战与构建或采用期权一样多。我们应该将我们的思维方式从阻碍我们创造力的第三方解决方案转移，而是考虑第三方解决方案如何在最终用户体验和网站可靠性方面发挥作用。

<!-- English original
As we close out, you should take the following points with you:
-->

当我们结束时，您应该随身携带以下几点：

<!-- English original
- Third parties are an <em>extension</em> of your stack, not <em>ancillary</em>.
- If it’s critical path, treat it like a service.
- Consider <em>abandonment</em> during the life cycle of an integration.
- The quality of your third-party integration depends<a id="ref-idm45637755112888"></a> on good communication<a id="ref-idm45637755119688"></a><a id="ref-idm45637755110664"></a>.<a id="ref-idm45637755109224"></a><a id="ref-idm45637755107864"></a>
-->

- 第三方是堆栈的 <em>扩展</em>，而不是 <em>辅助</em>。
- 如果它是关键路径，请将其视为服务。
- 在整合的生命周期中考虑 <em>放弃</em>。
- 第三方集成的质量取决于<a id="ref-idm45637755112888"></a> 良好的沟通<a id="ref-idm45637755119688"></a><a id="ref-idm45637755110664"></a>。<a id="ref-idm45637755109224"></a><a id="ref-idm45637755107864"></a>

<!-- English original
<a id="ref-idm45637755106312"></a>
-->

<a id="ref-idm45637755106312"></a>

<!-- English original
## Contributor Bio
-->

## 贡献者经历

<!-- English original
Jonathan Mercereau has spent his career leading teams and architecting resilient, fault tolerant, and performant solutions working with the biggest players in DNS, CDN, Certificate Authority, and Synthetic Monitoring. Chances are, you’ve experienced the results of his work, from multi-CDN and optimizing streaming algorithms at Netflix to all multi-vendor solutions and performance enhancements at LinkedIn. In 2016, Jonathan cofounded a SaaS startup, [traffiq corp](https://traffiq.io), to bring big company traffic engineering best practices, orchestration, and automation to the broader web.
-->

Jonathan Mercereau 在他的职业生涯中一直领导团队，并与 DNS、CDN、证书颁发机构和综合监控领域的最大参与者合作，构建弹性、容错和高性能解决方案。很有可能，您已经体验过他的工作成果，从 Netflix 的多 CDN 和优化流算法到 LinkedIn 的所有多供应商解决方案和性能增强。2016 年，Jonathan 共同创立了一家 SaaS 初创公司 [Traffiq Corp](https://traffiq.io)，将大公司流量工程的最佳实践、编排和自动化引入更广泛的网络。

<!-- English original
## Notes
-->

## 注释

<!-- English original
<a id="ref-idm45637755470296"></a><sup>[1](#ref-idm45637755470296-marker)</sup> <em>Site Reliability Engineering</em>, [Introduction](https://landing.google.com/sre/book/chapters/introduction.html).
-->

<a id="ref-idm45637755470296"></a><sup>[1](#ref-idm45637755470296-marker)</sup> <em>SRE</em>，[简介](https://landing.google.com/sre/book/chapters/introduction.html)。

<!-- English original
<a id="ref-ch05fn1"></a><sup>[2](#ref-ch05fn1-marker)</sup> <a id="ref-idm45637755397672"></a>Procurement teams are the experts in handling of purchase orders and subcontracts. They purchase the goods and services required for the project and company initiatives. They pay the bills to keep the website on, but also ensure that legal and business obligations are met.
-->

<a id="ref-ch05fn1"></a><sup>[2](#ref-ch05fn1-marker)</sup> <a id="ref-idm45637755397672"></a>采购团队是处理采购订单和分包合同的专家。他们购买项目和公司计划所需的商品和服务。他们支付账单以保持网站运行，但也确保履行法律和商业义务。

<!-- English original
<a id="ref-ch05fn2"></a><sup>[3](#ref-ch05fn2-marker)</sup> Several third-party CDN providers offer ESI solutions. Some providers offer basic ESI support based on [Specification 1.0](https://www.w3.org/tr/esi-lang), while others offer extensions and custom solutions.
-->

<a id="ref-ch05fn2"></a><sup>[3](#ref-ch05fn2-marker)</sup> 一些第三方 CDN 提供商提供 ESI 解决方案。一些提供商提供基于 [Specification 1.0](https://www.w3.org/tr/esi-lang) 的基本 ESI 支持，而其他提供商则提供扩展和自定义解决方案。

<!-- English original
<a id="ref-ch05fn3"></a><sup>[4](#ref-ch05fn3-marker)</sup> SPA frameworks dynamically rewrite the current page rather than reloading the page from the server; that is, SPAs use client-side rendering instead of server-side rendering. They do so by loading HTML, JavaScript, and stylesheets in a single page load and caching those objects locally in the browser. Content is then loaded dynamically via WebSockets, polling over AJAX, server-sent events, or event-triggered AJAX calls. For a cached SPA, traditional page load timing using Navigation Timing API is incredibly low; however, the page is likely unusable without the dynamic content. Triggering a Resource Timing API in modern browsers well after expected page load times can help with the ability to diagnose and triage user experience issues.
-->

<a id="ref-ch05fn3"></a><sup>[4](#ref-ch05fn3-marker)</sup> SPA 框架动态重写当前页面，而不是从服务器重新加载页面；也就是说，SPA 使用客户端渲染而不是服务器端渲染。他们通过在单个页面加载和在浏览器中本地缓存这些对象来加载 HTML、JavaScript 和样式表来实现。然后通过 WebSockets 动态加载内容、通过 Ajax、服务器发送事件或事件触发的 AJAX 调用进行轮询。对于缓存的 SPA，使用导航计时 API 的传统页面加载时间非常低；但是，如果没有动态内容，该页面可能无法使用。在预期的页面加载时间之后，在现代浏览器中触发资源计时 API 可以帮助您诊断和分类用户体验问题。

<!-- English original
<a id="ref-ch05fn4"></a><sup>[5](#ref-ch05fn4-marker)</sup> Use of monitoring-based automation is growing among large companies. Synthetic monitoring solutions utilize a wide dispersion of nodes running tests on set intervals. Automation relying on consecutive event triggers from synthetic test nodes can be unwieldy and inconsistent, especially between geographies. Instead, triggers based on event consensus among test nodes can yield better results. RUM can be just as unwieldy for larger sites because the amount of data is much larger. A more surgical approach to automation is required for working with RUM-based automation.
-->

<a id="ref-ch05fn4"></a><sup>[5](#ref-ch05fn4-marker)</sup> 大公司中使用基于监控的自动化正在增长。综合监测解决方案利用了在设定的间隔内运行测试的广泛节点。依赖于合成测试节点连续事件触发的自动化可能是笨拙和不一致的，尤其是在地理之间。相反，基于测试节点之间事件共识的触发器可以产生更好的结果。朗姆酒对于较大的网站来说同样笨拙，因为数据量要大得多。使用基于朗姆酒的自动化需要更多的手术方法来实现自动化。

<!-- English original
<a id="ref-ch05fn5"></a><sup>[6](#ref-ch05fn5-marker)</sup> An origin server in the context of CDNs is simply the source of the original content.
-->

<a id="ref-ch05fn5"></a><sup>[6](#ref-ch05fn5-marker)</sup> CDNs 上下文中的源服务器只是原始内容的来源。

<!-- English original
<a id="ref-ch05fn6"></a><sup>[7](#ref-ch05fn6-marker)</sup> A CDN edge hostname generally maps to a single configuration/protocol combination; that configuration contains a mapping to the origin server and content rules. Conditional rules (such as request headers or context-path) can trigger alternate origin server selection, caching rules, header modification, and so on.
-->

<a id="ref-ch05fn6"></a><sup>[7](#ref-ch05fn6-marker)</sup> CDN 边缘主机名通常映射到单个配置/协议组合；该配置包含到源服务器和内容规则的映射。条件规则（如请求头或上下文路径）可以触发备用源服务器选择、缓存规则、标头修改等。

<!-- English original
<a id="ref-ch05fn7"></a><sup>[8](#ref-ch05fn7-marker)</sup> GDPR applies to all foreign companies and extends current data protection regulations for all EU residents. You can find more information at [<em>https://www.eugdpr.org</em>](https://www.eugdpr.org).
-->

<a id="ref-ch05fn7"></a><sup>[8](#ref-ch05fn7-marker)</sup> GDPR 适用于所有外国公司，并为所有欧盟居民扩展当前的数据保护法规。您可以在 [<em>https://www.eugdpr.org</em>](https://www.eugdpr.org) 找到更多信息。

<!-- English original
<a id="ref-ch05fn8"></a><sup>[9](#ref-ch05fn8-marker)</sup> Many companies use a data pipeline for interapplication messaging following a publish–subscribe (pub–sub) architecture to trigger events. These pipelines are often also utilized for streaming data, such as page views, application logs, or real-user data.
-->

<a id="ref-ch05fn8"></a><sup>[9](#ref-ch05fn8-marker)</sup> 许多公司在发布-订阅 (Pub-Sub) 架构之后使用数据管道进行应用间消息传递以触发事件。这些管道通常还用于流数据，例如页面视图、应用程序日志或真实用户数据。
