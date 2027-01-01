{
  "title": "第 19 章　写好文档：将文档融入工程工作流",
  "heading": "第 19 章　写好文档：将文档融入工程工作流",
  "weight": 27,
  "translationKey": "seeking-sre/19-do-docs-better-integrating-documentation-into-the-engineering-workflow",
  "source": "https://learning.oreilly.com/library/view/seeking-sre/9781491978856/ch19.html",
  "previous": "19-00-part-iii-sre-best-practices-and-technologies",
  "following": "20-active-teaching-and-learning"
}

> **机器翻译**：本页为机器翻译初稿，部分内容已校订。

<!-- English original
# Chapter 19. Do Docs Better: Integrating Documentation into the Engineering Workflow
-->

<!-- English original
<a id="ref-do_docs_better"></a>
-->

<a id="ref-do_docs_better"></a>

<!-- English original
<em>Ríona MacNamara and Shylaja Nukala, with Stas Miasnikoŭ, Aaron Gillies, Jeremy Sharpe, Google, and Niall Richard Murphy, Microsoft</em>
-->

<em>Ríona MacNamara 和 Shylaja Nukala，与 Stas Miasnikoŭ、Aaron Gillies、Jeremy Sharpe、Google 和 Niall Richard Murphy，微软</em>

<!-- English original
<a id="ref-ch19.html0"></a><a id="ref-ch19.html1"></a><a id="ref-ch19.html2"></a><a id="ref-ch19.html3"></a><a id="ref-ch19.html4"></a><a id="ref-ch19.html5"></a><a id="ref-ch19.html6"></a>Across the software industry, confidence in engineering documentation is low. [Stack Overflow’s 2016 developer survey](https://insights.stackoverflow.com/survey/2016#work-challenges-at-work) ranked documentation as the number two challenge facing developers.
-->

<a id="ref-ch19.html0"></a><a id="ref-ch19.html1"></a><a id="ref-ch19.html2"></a><a id="ref-ch19.html3"></a><a id="ref-ch19.html4"></a><a id="ref-ch19.html5"></a><a id="ref-ch19.html6"></a>在整个软件行业，对工程文档的信心较低。[Stack Overflow 的 2016 年开发人员调查](https://insights.stackoverflow.com/survey/2016#work-challenges-at-work) 将文档列为开发人员面临的第二大挑战。

<!-- English original
This is a problem. Missing, incomplete, or stale or inaccurate documentation hurts development velocity, software quality, and—critically for SREs—service reliability. And the frustration it creates can be a [major cause of job unhappiness for developers](https://arxiv.org/pdf/1703.04993.pdf).
-->

这是一个问题。缺少、不完整、陈旧或不准确的文档会损害开发速度、软件质量，以及对 SRE 来说至关重要的服务可靠性。它造成的挫败感可能是开发人员工作不愉快的[主要原因](https://arxiv.org/pdf/1703.04993.pdf)。

<!-- English original
Documentation takes time and effort, and this is especially challenging for SREs. SREs often spend 35% of their time on operational work, which leaves only 65% for development. Time spent on documentation needs to come out of the development budget, and this is challenging if there’s a perception that creating and maintaining documentation is grunge work that might not be recognized or rewarded during performance review and promotion processes.
-->

文档需要时间和精力，这对 SRE 来说尤其具有挑战性。SRE 通常将 35% 的时间用于运营工作，而仅剩 65% 用于开发。花费在文档上的时间需要从开发预算中提取出来，如果认为创建和维护文档是在绩效审查和推广过程中可能无法得到认可或奖励的垃圾工作，这将是一项挑战。

<!-- English original
How can this be changed? How do you make your organization understand the value of engineering documentation, encourage engineers to create and maintain it, and convince management and leadership that doing so is an activity worthy of recognition, funding, and reward?
-->

这怎么能改变呢？您如何让您的组织了解工程文档的价值，鼓励工程师创建和维护它，并说服管理层和领导力，这样做是值得认可、资助和奖励的活动？

<!-- English original
<a id="ref-idm45637751649160"></a>At Google, we’re lucky to have a strong technical writing organization, but our writers tend to focus on high-impact, high-visibility projects. The truth is that most engineering and SRE teams need to create and maintain their own documentation, and they have not always found this easy or appealing. However, since 2015 we have made significant progress in improving the quality and availability of internal engineering information. In this chapter, we share what we’ve learned and provide recommendations in the hope that they will be useful to the SRE, SWE, or technical writer looking to do docs better. In particular, we focus on the following:
-->

<a id="ref-idm45637751649160"></a>在 Google，我们很幸运拥有一个强大的技术写作组织，但我们的作家倾向于专注于高影响力、高知名度的项目。事实是，大多数工程和 SRE 团队都需要创建和维护自己的文档，而且他们并不总是觉得这很容易或很吸引人。然而，自 2015 年以来，我们在提高内部工程信息的质量和可用性方面取得了重大进展。在本章中，我们分享了我们所学到的知识并提供了建议，希望它们对希望更好地做文档的 SRE、SWE 或技术作家有用。特别是，我们专注于以下方面：

<!-- English original
**<dfn>Defining documentation quality</dfn>**
-->

**<dfn>定义文档质量</dfn>**

<!-- English original
We propose a framework and vocabulary for defining documentation quality and show (with a focus on SRE operations) how you can use these to define documentation requirements.
-->

我们提出了一个框架和词汇来定义文档质量，并展示（专注于 SRE 操作）如何使用这些来定义文档要求。

<!-- English original
**<dfn>Integrating documentation into the engineering workflow</dfn>**
-->

**<dfn>将文档集成到工程工作流程中</dfn>**

<!-- English original
Documentation is a core part of engineering work. <em>In theory</em>! In practice, the creation and maintenance of documentation often requires expensive context switching and, as a result, tends to be neglected. We share our experience of integrating documentation with our code base and workflow tools.
-->

文档是工程工作的核心部分。<em>理论上</em>！在实践中，文档的创建和维护通常需要昂贵的上下文切换，因此往往会被忽视。我们分享了将文档与我们的代码库和工作流工具集成的经验。

<!-- English original
**<dfn>Communicating the value of documentation</dfn>**
-->

**<dfn>传达文档价值</dfn>**

<!-- English original
To drive change in an organization and to convince leadership that documentation is worth the investment, you need to be able to communicate the business impact of your documentation work.
-->

为了推动组织的变革并说服领导者相信文档值得投资，您需要能够传达文档工作对业务的影响。

<!-- English original
It might be true that documentation is not fully integrated into engineering practices today. Luckily, there is a precedent we can look to for inspiration, vocabulary, and models: software testing. Ten years ago, testing was very much in the same situation that documentation is now: ad hoc, unstandardized, and unpredictable. Today at Google, unit testing, regression testing, and integration testing are all so deeply integrated into engineering processes and tooling that pushing untested code to production simply isn’t practical. Testing at Google is a rigorous, highly accepted practice that is fully integrated into the engineering workflow. We can do the same for documentation.
-->

如今，文档没有完全集成到工程实践中，这可能是真的。幸运的是，我们可以寻找灵感、词汇和模型的先例：软件测试。十年前，测试与文档现在的情况非常相似：即席的、非标准化的和不可预测的。今天在 Google，单元测试、回归测试和集成测试都深深地融入了工程流程和工具，以至于将未经测试的代码投入生产根本不切实际。在 Google 上进行测试是一种严格、高度接受的实践，已完全集成到工程工作流程中。我们可以对文档做同样的事情。

<!-- English original
<a id="ref-defining_quality_what_do_good_docs_look_l"></a>
-->

<a id="ref-defining_quality_what_do_good_docs_look_l"></a>

<!-- English original
## Defining Quality: What Do Good Docs Look Like?
-->

## 定义质量：好的文档是什么样的？

<!-- English original
<a id="ref-ch19.html7"></a>The definition of documentation quality is, essentially, simple:
-->

<a id="ref-ch19.html7"></a>文档质量的定义本质上是简单的：

<!-- English original
> A document is good <em>when it fulfills its purpose</em>.
-->

> 一个文件是好的<em>当它实现它的目的时</em>。

<!-- English original
But before we can measure or report on documentation quality, we need a vocabulary for describing it. In this section, we propose a vocabulary lifted directly from the field of software testing, where it is used to describe various aspects of software quality. Essentially, there are two aspects of documentation quality—<em>structural quality</em> and <em>functional quality</em>—that each contribute to the overall quality of a document.
-->

但在我们测量或报告文档质量之前，我们需要一个词汇来描述它。在本节中，我们提出了一个直接从软件测试领域提升的词汇，用于描述软件质量的各个方面。从本质上讲，文档质量有两个方面——<em>结构质量</em>和<em>功能质量</em>——每个方面都有助于文档的整体质量。

<!-- English original
<a id="ref-ch19.html8"></a>Structural quality is what usually comes to mind when one is describing technical documentation, and it’s definitely the quality that is being invoked when technical writers refer to themselves as “wordsmiths.” Structural quality describes <em>what the documentation should be like</em>. A document or document set has high structural quality if it meets the following criteria:
-->

<a id="ref-ch19.html8"></a>当一个人描述技术文档时，通常会想到结构质量，而当技术作者称自己为“文字史密斯”时，这绝对是被调用的质量。结构质量描述了<em>文档应该是什么样的</em>。如果文档或文档集符合以下标准，其结构质量很高：

<!-- English original
- Spelling and grammar are correct
- It complies with style and usage guidelines
- It uses proper voice and tone
- It’s well organized and easy to navigate
-->

- 拼写和语法是正确的
- 它符合风格和使用指南
- 它使用正确的声音和语气
- 它组织良好且易于导航

<!-- English original
Structural quality can be relatively easy to determine: spelling is either correct or it isn’t; style is followed or it isn’t; links work or they don’t. This ease of measurement makes it tempting to use structural quality as the default measure of quality for your doc set. If you’re measured and evaluated on the basis of the structural quality of your docs, it’s tempting to overemphasize it at the expense of overall quality. Docs need only be good enough for their purpose, and internal-facing docs describing a system that is constantly in flux require a lower level of polish and style than customer-facing content.
-->

结构质量可以相对容易确定：拼写是正确的，或者不是；风格被遵循或不遵循；链接有效或无效。这种易于测量使使用结构质量作为您的文档集的默认质量衡量标准很容易。如果您根据文档的结构质量进行测量和评估，那么以牺牲整体质量为代价过分强调它是很容易的。文档只需满足其目的即可，而描述一个不断变化的系统的内部文档需要比面向客户的内容更低级别的抛光和风格。

<!-- English original
<a id="ref-idm45637751622488"></a>Functional quality<em>,</em> on the other hand, describes the <em>effectiveness</em> of your docs<em>.</em> A document with high functional quality is one that satisfies its stated requirements. These requirements generally reflect business goals. For example, outages cost money and erode customer experience, so they need to be resolved quickly. Therefore, playbooks relied on by SREs need to be complete and up to date; service overviews need to cover the basic information required to understand a service; and postmortems need to include information needed to understand what happened and provide a list of action items for reducing the possibility of recurrence and/or make recovery more straightforward.
-->

<a id="ref-idm45637751622488"></a>另一方面，功能质量<em>，</em>描述了您的文档的<em>有效性</em> <em>。</em> 一份高功能的文件是满足其规定的要求的文件。这些要求通常反映了业务目标。例如，中断会花费金钱并侵蚀客户体验，因此需要快速解决。因此，SRE 所依赖的剧本需要完整且最新；服务概览需要涵盖了解服务所需的基本信息；事后复盘需要包含了解发生的事情所需的信息，并提供了减少复发可能性和/或使恢复更直接的行动项列表。

<!-- English original
For example, for a playbook, we can ask whether it provides all the information an SRE needs to handle an emergency or outage:
-->

例如，对于剧本，我们可以询问它是否提供了 SRE 处理紧急或中断所需的所有信息：

<!-- English original
- Does the playbook provide 100% coverage of alerts?
- Can the team rely on the playbook to perform on-call duties?
- Is the playbook reliable (highly available)?
- Is it easy to create and update entries?
- Is each alert description accurate and complete?
- Does each entry give enough information to understand and resolve the alert?
- Does the entry give guidance on escalation?
-->

- Playbook 是否提供 100% 的告警覆盖率？
- 团队可以依靠剧本来履行值班职责吗？
- 剧本可靠（高度可用）吗？
- 创建和更新条目是否容易？
- 每个告警描述是否准确和完整？
- 每个条目是否提供了足够的信息来理解和解决告警？
- 条目是否提供升级指导？

<!-- English original
Now, it’s definitely true that functional quality often depends on structural quality. The most effective instructions in the world won’t be useful if SREs can’t navigate to them, or their links are broken, or the language is unintelligible. But the truth is that functional quality is <em>always</em> more important:
-->

现在，功能质量通常取决于结构质量是绝对正确的。如果 SRE 无法导航到它们，或者它们的链接被破坏，或者语言无法理解，世界上最有效的指令将没有用。但事实是，功能质量<em>总是</em>更重要：

<!-- English original
- High structural quality + low functional quality = poor overall quality
- OK structural quality + good functional quality = good overall quality
-->

- 高结构质量+低功能质量=整体质量差
- OK 结构质量 + 良好的功能质量 = 良好的整体质量

<!-- English original
Of course, high functional quality + high structural quality is ideal. But it might not be worth the effort. SRE doesn’t strive for 100% reliability in production, and we shouldn’t strive for perfection in documentation. Perfection costs too much, and its pursuit comes at the cost of work that could improve other documentation or even your service itself. What’s important, especially for internal documentation, is that critical information exists and is clearly conveyed.<a id="ref-idm45637751613864"></a>
-->

当然，高功能质量+高结构质量是理想的。但它可能不值得努力。SRE 不努力在生产中实现 100% 的可靠性，我们也不应该在文档中追求完美。完美的成本太高，其追求是以工作为代价的，可以改进其他文档甚至您的服务本身。重要的是，特别是对于内部文件而言，关键信息存在并被清楚地传达。<a id="ref-idm45637751613864"></a>

<!-- English original
Because it’s so tightly tied to business and product goals, functional quality has a much stronger relationship to what we perceive as <em>value</em>. We believe that to meet the goals of our business, functional quality must be our primary goal.
-->

因为它与业务和产品目标紧密地联系在一起，功能质量与我们认为的 <em>价值</em> 的关系要牢固得多。我们相信，要实现我们业务的目标，功能性质量必须是我们的首要目标。

<!-- English original
<a id="ref-functional_requirements_for_sre_documenta"></a>
-->

<a id="ref-functional_requirements_for_sre_documenta"></a>

<!-- English original
### Functional Requirements for SRE Documentation
-->

### SRE 文档的功能要求

<!-- English original
<a id="ref-ch19.html9"></a>In this section, we look at what SRE documentation must deliver to support the core SRE functions, including the following:
-->

<a id="ref-ch19.html9"></a>在本节中，我们将了解 SRE 文档必须提供哪些支持核心 SRE 功能，包括以下内容：

<!-- English original
**<dfn>Monitoring and metrics</dfn>**
-->

**<dfn>监控和指标</dfn>**

<!-- English original
Establishing desired service behavior, measuring how the service is actually behaving, and correcting discrepancies
-->

建立所需的服务行为，衡量服务的实际行为，并纠正差异

<!-- English original
**<dfn>Emergency response</dfn>**
-->

**<dfn>应急响应</dfn>**

<!-- English original
Noticing and responding effectively to service failures in order to preserve the service’s conformance to the Service-Level Agreement (SLA)
-->

为了保持服务符合服务等级协议 (SLA) 的一致性，有效地通知和响应服务故障

<!-- English original
**<dfn>Capacity planning</dfn>**
-->

**<dfn>容量规划</dfn>**

<!-- English original
Projecting future demand and ensuring that a service has enough capacity in appropriate locations to satisfy that demand
-->

预测未来需求并确保服务在适当的地点有足够的能力以满足该需求

<!-- English original
**<dfn>Service turnup and turndown</dfn>**
-->

**<dfn>服务复苏和翻转</dfn>**

<!-- English original
Instantiating and deleting service capacity in a predictable fashion, often as a consequence of capacity planning
-->

以可预测的方式实例化和删除服务能力，通常是容量规划的结果

<!-- English original
**<dfn>Change management</dfn>**
-->

**<dfn>变更管理</dfn>**

<!-- English original
Altering the behavior of a service while preserving desired service behavior
-->

在保留所需服务行为的同时更改服务的行为

<!-- English original
**<dfn>Performance</dfn>**
-->

**<dfn>表演</dfn>**

<!-- English original
Design, development, and engineering related to scalability, isolation, latency, throughput, and efficiency
-->

与可扩展性、隔离、延迟、吞吐量和效率相关的设计、开发和工程

<!-- English original
To do their job, SREs need to be effective across two domains (development and operations), and they need documentation to understand and run services in production. However, in this section we limit ourselves to discussing examples of the core documents SREs rely on to run production services. These include <em>service overviews</em>, <em>playbooks</em> and <em>procedures</em>, <em>postmortems</em>, <em>policies</em>, and <em>SLAs</em>. A comprehensive discussion of all types of SRE documentation is unfortunately beyond the scope of this chapter—as are the general requirements for project developer documentation—but you can apply the principles we describe to all technical documentation.
-->

为了完成他们的工作，SRE 需要跨两个领域（开发和运营）有效，他们需要文档来理解和运行生产中的服务。但是，在本节中，我们仅限于讨论 SRE 依赖于运行生产服务的核心文档的示例。其中包括<em>服务概览</em>、<em>Playbooks</em>和<em>程序</em>、<em>事后复盘</em>，<em>政策</em>和<em>斯拉</em>。不幸的是，对所有类型的 SRE 文档的全面讨论超出了本章的范围——项目开发人员文档的一般要求也是如此——但您可以将我们描述的原则应用于所有技术文档。

<!-- English original
<a id="ref-service_overviews"></a>
-->

<a id="ref-service_overviews"></a>

<!-- English original
#### Service overviews
-->

#### 服务概览

<!-- English original
<a id="ref-idm45637751585416"></a><a id="ref-idm45637751588312"></a>These are critical for SRE understanding of the services they support. SREs need to understand the system architecture, components and dependencies, and service contacts and owners. Service overviews are a collaborative effort between the development team and the SRE team. They are designed to guide and prioritize SRE engagement and uncover areas for further investigation. These overviews are often an output of the [production readiness review](https://landing.google.com/sre/book/chapters/evolving-sre-engagement-model.html) process.
-->

<a id="ref-idm45637751585416"></a><a id="ref-idm45637751588312"></a>这些对于 SRE 了解他们支持的服务至关重要。SRE 需要了解系统架构、组件和依赖项以及服务联系人和所有者。服务概览是开发团队和 SRE 团队之间的协作努力。它们旨在指导和优先 SRE 参与并发现进一步调查的领域。这些概述通常是 [生产就绪评审](https://landing.google.com/sre/book/chapters/evolving-sre-engagement-model.html) 过程的输出。

<!-- English original
A basic service overview provides SREs with enough information about the service to dig deeper, which is particularly important for onboarding new SREs. A complete service overview provides a thorough description of the service and how it reacts with the world around it as well as links to dashboards, metrics, and related information that SREs need to solve unexpected issues.
-->

基本服务概述为 SRE 提供了有关该服务的足够信息以更深入地挖掘，这对于新 SRE 的入门尤为重要。完整的服务概述提供了对服务的全面描述以及它与周围世界的反应以及指向解决意外问题的仪表板、指标和相关信息的链接。

<!-- English original
<a id="ref-playbooks"></a>
-->

<a id="ref-playbooks"></a>

<!-- English original
#### Playbooks
-->

#### 剧本

<!-- English original
<a id="ref-idm45637751582024"></a><a id="ref-idm45637751580312"></a>Playbooks are quintessential operational docs, and they enable on-call engineers to respond to alerts generated by service monitoring. Playbooks contain instructions for verification, troubleshooting, and escalation for each alert generated from monitoring processes. Playbooks typically match alert names generated from monitoring systems. They contain commands and steps that need to be tested and reviewed for accuracy. They often require updates when new troubleshooting processes become available, and when new failure modes are uncovered or dependencies are added.
-->

<a id="ref-idm45637751582024"></a><a id="ref-idm45637751580312"></a>剧本是典型的操作文档，它们使值班工程师能够响应服务监控生成的告警。Playbooks 包含有关从监控进程生成的每个告警的验证、故障排查和升级说明。剧本通常与监控系统生成的告警名称相匹配。它们包含需要测试和审查的准确性的命令和步骤。当新的故障排查过程可用时，以及在发现新的故障模式或添加依赖项时，它们通常需要更新。

<!-- English original
Playbooks are not exclusive to alerts and can also include <em>production procedures</em> for pushing releases, monitoring, and troubleshooting. Other examples of production procedures include service turnup and turndown, service maintenance, and emergency/escalation.
-->

剧本并非告警独有，还可以包括用于推送发布、监控和故障排查的 <em>生产程序</em>。生产程序的其他示例包括维修和倒车、服务维护和紧急/升级。

<!-- English original
<a id="ref-postmortems"></a>
-->

<a id="ref-postmortems"></a>

<!-- English original
#### Postmortems
-->

#### 事后复盘

<!-- English original
<a id="ref-idm45637751575656"></a><a id="ref-idm45637751573576"></a>SREs work with large-scale, complex, distributed systems, and they also enhance services with new features and addition of new systems. Therefore, incidents and outages are inevitable given the velocity of change. Postmortems are an essential tool for SRE, and they represent SRE’s formalized process of learning from incidents.
-->

<a id="ref-idm45637751575656"></a><a id="ref-idm45637751573576"></a>SRE 与大型、复杂的分布式系统一起工作，它们还通过新功能和添加新系统来增强服务。因此，考虑到变化的速度，事件和中断是不可避免的。事后复盘是 SRE 的重要工具，它们代表了从事件中学习的 SRE 正式过程。

<!-- English original
A postmortem describes a production outage or paging event, including (at minimum): a timeline, description of user impact, root cause, and action items and lessons learned. The postmortem is written by a member of the group that experienced the outage, preferably someone who was involved and can take responsibility for the follow-up. [A postmortem needs to be written in a blameless manner](https://landing.google.com/sre/book/chapters/postmortem-culture.html). It should include the information needed to understand what happened, and a list of action items that would significantly reduce the possibility of recurrence, reduce the impact, and/or make recovery more straightforward.
-->

事后复盘描述了生产中断或呼叫值班人员事件，包括（至少）：时间轴、用户影响的描述、根本原因以及操作项目和经验教训。事后复盘由经历过服务中断的小组成员编写，最好是参与并可以负责跟进的人。[事后复盘需要以无可指责的方式编写](https://landing.google.com/sre/book/chapters/postmortem-culture.html)。它应该包括了解发生的事情所需的信息，以及将显着降低复发可能性、减少影响和/或使恢复更直接的行动项列表。

<!-- English original
<a id="ref-policies"></a>
-->

<a id="ref-policies"></a>

<!-- English original
#### Policies
-->

#### 政策

<!-- English original
<a id="ref-idm45637751567272"></a><a id="ref-idm45637751571944"></a>These are documents that mandate specific technical and nontechnical policies for production.
-->

<a id="ref-idm45637751567272"></a><a id="ref-idm45637751571944"></a>这些是要求生产的特定技术和非技术政策的文件。

<!-- English original
Technical policies can apply to areas such as production change logging, logs retention, internal service naming (naming conventions engineers should adopt as they implement services), and use of protocols governing emergency access.
-->

技术政策可以适用于生产变更记录、日志保留、内部服务命名（工程师在实施服务时应采用的命名约定）以及使用管理紧急访问的协议等领域。

<!-- English original
Policies can also apply to process. Escalation policies help engineers to classify production issues as emergencies and nonemergencies, and provide recommendations on the appropriate action for each category. On-call expectations policies outline the structure and responsibilities of team members.
-->

政策也适用于流程。升级政策帮助工程师将生产问题分类为紧急情况和非紧急情况，并就每个类别的适当行动提供建议。值班期望政策概述了团队成员的结构和责任。

<!-- English original
<a id="ref-slas"></a>
-->

<a id="ref-slas"></a>

<!-- English original
#### SLAs
-->

#### 斯拉

<!-- English original
<a id="ref-idm45637751559432"></a><a id="ref-idm45637751562488"></a>SRE teams document their service(s) SLA for availability and latency, and monitor service performance relative to the SLA.
-->

<a id="ref-idm45637751559432"></a><a id="ref-idm45637751562488"></a>SRE 团队记录其服务的可用性和延迟，并监控相对于 SLA 的服务性能。

<!-- English original
Documenting and publishing an SLA and rigorously measuring the end-user experience and comparing it to the SLA allows SRE teams to innovate more quickly. This also results in less friction between SRE and SWE teams because they can negotiate targets and results objectively and avoid subjective discussions of risk.
-->

记录和发布 SLA 并严格衡量最终用户体验并将其与 SLA 进行比较，可以让 SRE 团队更快地进行创新。这也减少了 SRE 和 SWE 团队之间的摩擦，因为他们可以客观地协商目标和结果，并避免对风险进行主观讨论。

<!-- English original
<a id="ref-defining_success_metrics"></a>
-->

<a id="ref-defining_success_metrics"></a>

<!-- English original
#### Defining success metrics
-->

#### 定义成功指标

<!-- English original
As you define your documentation requirements, it’s also important to define how you will <em>measure</em> the functional quality of your docs. This is important both for ongoing maintenance and improvement for your docs, but it’s also essential if you want to be able to communicate the value of your work to the rest of your organization.
-->

在定义文档要求时，定义文档的功能质量<em>测量</em> 的功能也很重要。这对于您的文档的持续维护和改进都很重要，但如果您希望能够将您的工作价值传达给组织的其他成员，这也很重要。

<!-- English original
For example, a playbook should enable an on-call SRE to respond to an alert or complete a procedure. A playbook has high functional quality if an SRE was able to handle an alert without the need for escalation, and if the postmortem did not identify documentation as a contributing factor to the incident. A service overview has high functional quality if it provides the SRE the context needed to handle an outage<a id="ref-idm45637751551528"></a>.<a id="ref-idm45637751555816"></a>
-->

例如，PlayBook 应使值班 SRE 能够响应告警或完成程序。如果 SRE 能够处理告警而无需升级，并且事后复盘没有将文档确定为导致事件的促成因素，则 PlayBook 具有高功能质量。如果服务概述为 SRE 提供了处理中断所需的上下文，它具有高功能质量<a id="ref-idm45637751551528"></a>。<a id="ref-idm45637751555816"></a>

<!-- English original
<a id="ref-integrating_docs_into_the_engineering_wor"></a>
-->

<a id="ref-integrating_docs_into_the_engineering_wor"></a>

<!-- English original
## Integrating Docs into the Engineering Workflow
-->

## 将文档集成到工程工作流程中

<!-- English original
Based on our experience, we strongly recommend that SWE and SRE keep documentation in source control, alongside its associated code. We discuss this in more detail in the rest of this chapter, but in summary: when documentation is written in a simple format and stored in source control next to the code it describes, engineers can create and update that documentation as part of their regular engineering workflow, using their existing tools. In addition, this approach enables integration with the engineering toolchain, such as code search and review tools, and IDEs; and because the relationship between code and docs is explicit, it supports automation and better discovery of content.
-->

根据我们的经验，我们强烈建议 SWE 和 SRE 将文档与相关代码一起保存在源代码管理中。我们在本章的其余部分中更详细地讨论了这一点，但总结：当文档以简单的格式编写并存储在其描述的代码旁边的源代码管理中时，工程师可以使用他们现有的工具创建和更新该文档作为其常规工程工作流程的一部分。此外，这种方法可以与工程工具链集成，例如代码搜索和审查工具和 IDE；而且因为代码和文档之间的关系是明确的，它支持自动化和更好地发现内容。

<!-- English original
<a id="ref-google_experience_g3doc_and_engplay"></a>
-->

<a id="ref-google_experience_g3doc_and_engplay"></a>

<!-- English original
### The Google Experience: g3doc and EngPlay
-->

### Google 的实践：g3doc 和 engplay

<!-- English original
<a id="ref-ch19.html10"></a><a id="ref-ch19.html11"></a><a id="ref-ch19.html12"></a>Back in the spring of 2014, a couple of Google technical writers with some time on their hands decided to do something unprecedented: talk to their customers (internal engineers) and understand the challenges that they faced with respect to documentation. As expected, they found most engineers were deeply unhappy with the state of internal engineering docs. But almost universally they felt bad about feeling bad. They <em>understood</em> docs were important, they <em>knew</em> it wasn’t possible for every team to have a technical writer, and they <em>wished</em> they could do a better job.
-->

<a id="ref-ch19.html10"></a><a id="ref-ch19.html11"></a><a id="ref-ch19.html12"></a>早在 2014 年春天，一些有时间的 Google 技术作家决定做一些前所未有的事情：与他们的客户（内部工程师）交谈，了解他们在文档方面面临的挑战。正如预期的那样，他们发现大多数工程师对内部工程文档的状态非常不满意。但几乎普遍地，他们对自己的感觉感到难过。他们 <em>了解</em> 文档很重要，他们 <em>知道</em> 不可能每个团队都有一个技术作家，他们 <em>希望</em>他们能做得更好。

<!-- English original
Some of the issues came from mismatched expectations. For users, documentation is <em>urgent</em>: they need answers now. But for creators, documentation is often low-priority, especially given the obstacles to its creation. At Google, almost all of these obstacles stemmed from fragmentation: documentation was scattered across multiple repositories, including our internal wiki, Google Docs, our intranet, and internal [Google Sites](http://sites.google.com). This meant that in order to create or edit docs, engineers had to leave their development environment, find the right doc location, and spend time on formatting, layout, and other issues. Context switching like this is expensive. A 20-minute interruption while working on a project entails two context switches; realistically, this interruption results in a loss of a couple hours of truly productive work.
-->

一些问题来自不匹配的期望。对于用户来说，文档是 <em>urgent</em>：他们现在需要答案。但对于创作者来说，文档通常是低优先级的，特别是考虑到其创作的障碍。在 Google，几乎所有这些障碍都源于碎片：文档分散在多个存储库中，包括我们的内部 wiki、Google 文档、我们的 Intranet 和内部 [Google 站点](http://sites.google.com)。这意味着为了创建或编辑文档，工程师必须离开他们的开发环境，找到合适的文档位置，并花时间在格式化、布局和其他问题上。像这样的上下文切换是昂贵的。在项目中进行 20 分钟的中断需要两次上下文切换；实际上，这种中断导致损失了几个小时真正富有成效的工作。

<!-- English original
Given limited time and tough requirements, how could you justify work on documentation, especially when you weren’t confident that this work would be rewarded at performance review, and particularly when it stole focus from your primary task, coding? Something had to give. Generally, it was the docs.
-->

鉴于有限的时间和严格的要求，您如何证明在文档上的工作是合理的，尤其是当您不相信这项工作会在绩效评估中获得回报时，尤其是当它从您的主要任务中转移焦点时，尤其是当它从您的主要任务编码中转移注意力时？必须付出一些东西。一般来说，这是文档。

<!-- English original
Granted, Google is an extreme case. Our code base, google3, is described as having more than [2 billion lines of code](https://www.wired.com/2015/09/google-2-billion-lines-codeand-one-place/), and might be the biggest code base in the world. Many tens of thousands of engineers work with it and Piper (the version control system that sits on top of the code base), submitting tens of thousands of changes every day, modifying millions of lines of code each week. The workflow tools engineers used every day were deeply integrated with google3 and with Piper. Coding, building, testing, and releasing software in a system like this provides extraordinary efficiencies. But these efficiencies had no impact on documentation, which lived pretty much anywhere you wanted it to and had <em>no</em> explicit connection to the project code or standard engineering workflow and tools.
-->

诚然，Google 是一个极端情况。我们的代码库 Google3 被描述为拥有超过 [20 亿行代码](https://www.wired.com/2015/09/google-2-billion-lines-codeand-one-place/)，并且可能是世界上最大的代码库。数以万计的工程师使用它和 Piper（位于代码库顶部的版本控制系统），每天提交数万个更改，每周修改数百万行代码。工程师每天使用的工作流工具与 Google3 和 Piper 进行了深入集成。在这样的系统中编码、构建、测试和发布软件提供了非凡的效率。但是这些效率对文档没有影响，这些文档几乎可以在您想要的任何地方生活，并且与项目代码或标准工程工作流程和工具有 <em>NO</em> 的明确连接。

<!-- English original
What would be possible if documentation was written in a simple portable format called <a id="ref-idm45637751539032"></a>Markdown and stored next to its associated code? After all, GitHub’s documentation model—in which docs were written in Markdown and stored with the code—worked well. Why couldn’t we do the same at Google? Our initial idea was very simple: enable engineers to find, create, and maintain docs by keeping documentation in a <em>simple portable format</em> (Markdown), <em>next to its associated code</em>, and <em>rendering it at a URL that reflected its location in the code base</em>. This strategy had some obvious benefits:
-->

如果文档以称为 <a id="ref-idm45637751539032"></a>markdown 的简单可移植格式编写并存储在其相关代码旁边，可能会发生什么？毕竟，GitHub 的文档模型——其中文档是用 Markdown 编写并与代码一起存储的——效果很好。为什么我们不能在 Google 做同样的事情？我们最初的想法很简单：通过将文档保存在<em>简单可移植格式</em>（markdown），<em>的相关代码</em>和<em>渲染中，使工程师能够查找、创建和维护文档。它位于反映其在代码库中的位置的 URL</em>。这种策略有一些明显的好处：

<!-- English original
- Markdown is easy to learn and easily readable in source. Its simplicity also means that it’s portable: If what we designed didn’t work, it would be simple to take our Markdown content and move it somewhere else.
- SWEs and SREs could edit their docs, send them for review, and submit them to source control using the exact same tools they used to create and edit code.
- Keeping the docs with their associated code would make it much easier for engineers to find them. Instead of leaving their IDE and hunting around in Sites, wiki, or Docs, engineers could just edit a Markdown file in their regular IDE and send it for review along with the code that triggered its update.
- It created the very powerful possibility of integrating rendering into our internal IDEs, generating a default expectation that at least a minimal document—a README—would be present.
- Rendering the page at a URL that reflected the location of the doc in Piper would make the association between the doc and the project clear to users searching for information on our intranet.
-->

- Markdown 易于学习且在源代码中易于阅读。它的简单性也意味着它是可移植的：如果我们设计的内容不起作用，将我们的降价内容移动到其他地方会很简单。
- SWES 和 SRE 可以编辑他们的文档，将它们发送给审核，并使用他们用来创建和编辑代码的完全相同的工具将它们提交给源代码管理。
- 将文档与相关代码保持在一起将使工程师更容易找到它们。工程师无需将他们的 IDE 留在站点、维基或文档中，而是可以在其常规 IDE 中编辑一个降价文件，并将其与触发更新的代码一起发送以供查看。
- 它创造了将渲染集成到我们的内部 IDE 中的强大可能性，产生了一种默认的期望，即至少一个最少的文档——一个自述文件——将存在。
- 以反映 Piper 中文档位置的 URL 呈现页面将使文档与项目之间的关联清晰，用户在我们的 Intranet 上搜索信息。

<!-- English original
Our original prototype did very little other than render plain Markdown. We tested it with a couple of teams. “Wow, that’s ugly,” they said. “But the idea? It’s…interesting.” Give us a better look and feel, they said, and some navigation, and better formatting for things like code blocks, and we might use it.
-->

我们最初的原型除了渲染普通降价之外几乎没有什么作用。我们与几个团队进行了测试。“哇，这太丑了，”他们说。“但是这个想法？它……很有趣。” 他们说，给我们一个更好的外观和感觉，一些导航，以及更好的格式化代码块之类的东西，我们可能会使用它。

<!-- English original
The g3doc team went away and began adding these basic features as well as theming that removed the need for authors to think about formatting and look and feel. Quietly, we began working with a small number of teams to help migrate their content to the new platform. Slowly, word began spreading. As interest grew, several things happened:
-->

G3Doc 团队离开并开始添加这些基本功能以及主题，从而消除了作者对格式和外观的思考。悄悄地，我们开始与少数团队合作，帮助将他们的内容迁移到新平台。慢慢地，消息开始传播。随着兴趣的增长，发生了几件事：

<!-- English original
- The g3doc team was joined by engineers and writers from across Google who found that g3doc was missing features crucial to their teams and who volunteered to build those features. This grass-roots, bottom-up model of development was, we believe, critical to ensuring that the platform reflected the requirements of a very broad set of users.
- Other engineering tools, such as our internal code search and review tools, and our internal IDEs added g3doc-based features such as the ability to preview a file before it was submitted to the depot. These changes were small in and of themselves, but they removed friction from the workflow and made it far more seamless to create and edit files with regular engineering workflow tools.
- The platform acquired champions: highly visible engineers and leaders who promoted its usage to their teams and organizations posted on internal social media and began requiring their teams to use g3doc.
-->

- G3DOC 团队加入了来自 Google 各地的工程师和作家，他们发现 G3Doc 缺少对团队至关重要的功能，并且自愿构建这些功能。我们认为，这种基层、自下而上的开发模式对于确保平台反映非常广泛的用户的需求至关重要。
- 其他工程工具，例如我们的内部代码搜索和审查工具，以及我们的内部 IDE 添加了基于 G3Doc 的功能，例如在提交到仓库之前预览文件的功能。这些变化本身很小，但它们消除了工作流程中的摩擦，并使使用常规工程工作流程工具创建和编辑文件变得更加无缝。
- 该平台获得了冠军：高度可见的工程师和领导者，他们将其使用推广到他们的团队和组织，发布在内部社交媒体上，并开始要求他们的团队使用 G3DOC。

<!-- English original
For the first few months, adoption was slow, but about six months in, interest exploded. Adoption was largely viral: teams discovered g3doc and chose to migrate to it. Three years later (October 2017), almost all engineering documentation at Google (thousands of projects) use g3doc and its less engineering-centric cousin, CompanyDoc. As a result, Google deprecated its internal wiki, resulting in less fragmentation of engineering knowledge across the company.
-->

在最初的几个月里，收养速度很慢，但大约六个月后，利息爆发了。采用主要是病毒式的：团队发现了 G3DOC 并选择迁移到它。三年后（2017 年 10 月），Google（数千个项目）的几乎所有工程文档都使用 G3DOC 及其不太以工程为中心的表亲 CompanyDoc。结果，Google 放弃了内部维基，从而减少了整个公司的工程知识的碎片化。

<!-- English original
But even though adoption figures like these are gratifying, anybody can create documentation; what’s important is that the documentation is maintained up to date, and that requires a change in developer behavior. Our theory was that if you made it as simple as possible for engineers to create and maintain documentation, and if you enabled them to do that as part of their regular workflow, and if you created a cultural expectation that docs existed, the quality of engineering documentation would improve. And it appears to be working. About 75% of all Google engineers submit doc changes monthly; an average doc file is updated several times a month; and, crucially, around a third of all changelists containing code also contain documentation files. These metrics indicate that developer behavior is changing and that documentation is in fact becoming a standard part of internal engineering practice at Google.
-->

但是，即使像这样的采用数字令人满意，任何人都可以创建文档；重要的是文档是最新的，这需要改变开发人员的行为。我们的理论是，如果您尽可能简单地让工程师创建和维护文档，并且如果您使他们能够将其作为常规工作流程的一部分进行，并且如果您创建了文档存在的文化期望，那么工程文档的质量就会提高。它似乎正在工作。大约 75% 的 Google 工程师每月提交文档更改；一个平均的文档文件每月更新几次；而且，至关重要的是，包含代码的所有更改列表中的大约三分之一还包含文档文件。这些指标表明，开发人员的行为正在发生变化，而文档实际上已成为 Google 内部工程实践的标准组成部分。

<!-- English original
<a id="ref-ch19.html13"></a>We also launched EngPlay, a version of g3doc intended for SRE playbooks. EngPlay provides centralized hosting for playbooks within Google. EngPlay is more resilient than g3doc, to ensure that content is available in case of outages. EngPlay also has additional features to ensure that playbooks are complete and reflect the current state of the system:
-->

<a id="ref-ch19.html13"></a>我们还推出了 Engplay，这是一个用于 SRE 剧本的 G3DOC 版本。EngPlay 为 Google 中的 Playbook 提供集中托管。Engplay 比 G3Doc 更具弹性，以确保在中断时提供内容。EngPlay 还具有其他功能，可确保 PlayBook 完整并反映系统的当前状态：

<!-- English original
- Each alert has its own documentation page. A tool automatically compares alerts from the monitoring configs to the playbook entries and throws a warning if an alert is undocumented <em>or</em> documentation exists for a missing alert.
- If a page is not found at its expected URL, a minimalistic mechanism checks likely variants of that URL, increasing discoverability.
- Support for variables allows EngPlay to adjust alert documentation pages with information from our monitoring, such as the ID of the job that generated the alert, the ID of the affected cluster, and even live graphs that reflect the current state of the system.
-->

- 每个告警都有自己的文档页面。一个工具会自动将监控配置中的告警与 PlayBook 条目进行比较，并在未记录告警 <em>或</em> 文档中存在缺少告警的文档时引发警告。
- 如果在其预期 URL 中找不到页面，则简化机制会检查该 URL 的可能变体，从而提高可发现性。
- 对变量的支持允许 EngPlay 调整告警文档页面，其中包含来自我们监控的信息，例如生成告警的作业 ID、受影响集群的 ID，甚至反映系统当前状态的实时图表。

<!-- English original
Both g3doc and EngPlay use the same (EngDoc) server as a backend. EngPlay hosts playbooks with the sole focus of being extremely reliable, while g3doc is meant for general documentation. Therefore, the core differences between g3doc’s capabilities and EngPlay’s capabilities are conceptual.
-->

G3Doc 和 EngPlay 都使用相同的 (Engdoc) 服务器作为后端。Engplay 托管剧本的唯一重点是非常可靠，而 G3DOC 是用于一般文档的。因此，G3DOC 的能力和 Engplay 的能力之间的核心区别是概念性的。

<!-- English original
EngPlay’s reliability was a top priority from its beginning. It can survive almost all outages and is available if and when there is an emergency. Due to this need for extreme reliability, which requires EngPlay to be a separate job and have its own dedicated path in Piper to serve, its features are limited in comparison to g3doc.
-->

Engplay 的可靠性从一开始就是重中之重。它几乎可以在所有服务中断中幸存下来，并且在紧急情况下可用。由于这种对极端可靠性的需求，这需要 Engplay 是一项单独的工作，并且在 Piper 中拥有自己的专用路径，因此与 G3DOC 相比，它的功能受到限制。

<!-- English original
<a id="ref-what_we_learned"></a>
-->

<a id="ref-what_we_learned"></a>

<!-- English original
### What We Learned
-->

### 我们学到了什么

<!-- English original
This section outlines some of our core principles around documentation, based on our experience with g3doc and EngPlay.
-->

本节根据我们在 G3DOC 和 Engplay 方面的经验，概述了我们围绕文档的一些核心原则。

<!-- English original
<a id="ref-where_possiblecomma_documentation_should"></a>
-->

<a id="ref-where_possiblecomma_documentation_should"></a>

<!-- English original
#### <a id="ref-idm45637751509016"></a><a id="ref-idm45637751505400"></a>Where possible, documentation should live in source control, alongside its associated code
-->

#### <a id="ref-idm45637751509016"></a><a id="ref-idm45637751505400"></a>在可能的情况下，文档应与相关代码一起存在于源代码管理中

<!-- English original
This enables SWEs and SREs to edit their docs, send for review, and submit to source control using the same tools they use to create and edit code. As a result, engineers are far more likely to maintain the docs they do create. In addition, a predictable location for docs makes those docs more discoverable by humans and systems.
-->

这使 SWES 和 SRE 能够使用它们用于创建和编辑代码的相同工具编辑其文档、发送审核和提交到源代码管理。因此，工程师更有可能维护他们创建的文档。此外，文档的可预测位置使这些文档更容易被人类和系统发现。

<!-- English original
But we also discovered that keeping documentation alongside its associated code enabled new features and functionality that removed much of the toil from creating and maintaining documentation. For example:
-->

但我们还发现，将文档与其相关的代码保持在一起，使新的功能和功能使许多琐碎事务无法创建和维护文档。例如：

<!-- English original
- A Markdown linter and a formatter, eventually integrated into our IDEs and into the presubmit pipeline, removes the need to manually tinker with Markdown
- The ability to expose project metadata (such as project code locations and key contacts) from code configuration files on documentation sites
- The ability to automatically detect broken links in the documentation corpus and notify owners
- The ability to include live code in documentation instead of relying on static code blocks that are destined to decay as the underlying code changes
-->

- Markdown Linter 和 Formatter 最终集成到我们的 IDE 和预提交管道中，消除了手动修补 Markdown 的需要
- 能够从文档站点上的代码配置文件中公开项目元数据（例如项目代码位置和关键联系人）
- 能够自动检测文档语料库中断开的链接并通知所有者
- 能够在文档中包含实时代码，而不是依赖于随着基础代码的变化而注定会衰减的静态代码块

<!-- English original
Our experience tells us that the best solution is for docs to live alongside code; however, we realize it’s not always possible. If this g3doc-style system doesn’t work for your project, the most critical step is to <em>choose a canonical repository for your documents</em>.
-->

我们的经验告诉我们，最好的解决方案是让文档与代码一起生活；然而，我们意识到这并不总是可能的。如果这个 G3Doc 风格的系统不适用于您的项目，最关键的步骤是 <em>为您的文档选择一个规范的存储库</em>。

<!-- English original
<a id="ref-pick_the_simplest_markup_language_that_su"></a>
-->

<a id="ref-pick_the_simplest_markup_language_that_su"></a>

<!-- English original
#### Pick the simplest markup language that supports your needs
-->

#### 选择支持您需求的最简单的标记语言

<!-- English original
<a id="ref-idm45637751495656"></a><a id="ref-idm45637751493128"></a><a id="ref-idm45637751492008"></a>The two core principles behind g3doc’s decision to use Markdown are that <em>content must be easy to edit and read in source</em>, and that <em>content should be separated from display</em>. In our system, the g3doc server handles rendering and formatting. It should always be possible to ditch the renderer and read the content in source, and, in fact, in the case of certain outages, it might be essential that SRE playbooks are readable in source. Raw HTML is allowed but not encouraged for reasons of readability.
-->

<a id="ref-idm45637751495656"></a><a id="ref-idm45637751493128"></a><a id="ref-idm45637751492008"></a>G3Doc 决定使用 Markdown 背后的两个核心原则是<em>内容必须易于在源</em>中编辑和读取，并且<em>内容应与显示</em>分开。在我们的系统中，G3Doc 服务器处理渲染和格式化。应该总是可以放弃渲染器并阅读源代码中的内容，事实上，在某些中断的情况下，SRE 剧本在源代码中是可读的可能是必不可少的。原始 HTML 是允许的，但出于可读性的原因不鼓励使用。

<!-- English original
However, depending on your requirements, you might have different guiding principles. [DocBook](https://en.wikipedia.org/wiki/DocBook) is a nightmare to read in source, but it supports a lot of flexible output. Not everyone shares our love of Markdown. People often choose it because GitHub supports it, but GitHub also supports an awful lot of other formats such as reStructured Text (RST) and ASCIIdoc. There are a lot of different flavors of Markdown (g3doc uses GitHub-flavor with some added customizations, and our renderer is based on Hoedown). Just remember that your goal is to remove as much friction as possible from the task of creating and editing documentation. Any complexity in your choice of markup language must be justified by the real benefit you get from it.
-->

但是，根据您的要求，您可能有不同的指导原则。[docbook](https://en.wikipedia.org/wiki/DocBook)是在源代码中阅读的噩梦，但它支持大量灵活的输出。不是每个人都分享我们对 Markdown 的热爱。人们经常选择它是因为 GitHub 支持它，但 GitHub 还支持许多其他格式，例如重构文本 (RST) 和 Asciidoc。Markdown 有很多不同的风格（G3Doc 使用 GitHub-Flavor 添加了一些自定义项，我们的渲染器基于 Hoedown）。请记住，您的目标是从创建和编辑文档的任务中尽可能多地消除摩擦。您选择标记语言的任何复杂性都必须通过您从中获得的真正好处来证明是合理的。

<!-- English original
<a id="ref-integrations_are_key_to_adoption"></a>
-->

<a id="ref-integrations_are_key_to_adoption"></a>

<!-- English original
#### Integrations are key to adoption
-->

#### 集成是采用的关键

<!-- English original
<a id="ref-idm45637751487160"></a><a id="ref-idm45637751485944"></a>Our first integration was extremely simple: the ability to preview a rendered version of a document before it was submitted to source control. Yet adding this link to our code review tool was critical to adoption, and g3doc usage surged immediately after its launch. Similarly, we made it easy to view a rendered version of a doc directly from our code search and browse tool. Many smaller integrations (such as support for short links for internal URLs and syntax highlighting) followed; none of them was critical in itself, but each removed a small piece of friction from the documentation process and made the platform far more attractive as a result. Newer integrations have focused on removing much of the toil from the process of writing documentation. For example, a linter checks files for style and formatting issues, and a formatter automatically formats Markdown files so that they comply with the g3doc style guide. Both of these tools can be invoked from all IDEs used internally.<a id="ref-idm45637751477128"></a>
-->

<a id="ref-idm45637751487160"></a><a id="ref-idm45637751485944"></a>我们的第一次集成非常简单：能够在提交给源代码管理之前预览文档的渲染版本。然而，将此链接添加到我们的代码审查工具对于采用至关重要，G3Doc 在推出后立即激增。同样，我们可以轻松地从我们的代码搜索和浏览工具中轻松查看呈现的文档版本。许多较小的集成（例如支持用于内部 URL 和语法突出显示的短链接）随之而来；它们本身都不是至关重要的，但每个都从文档过程中消除了一小块摩擦，从而使平台更具吸引力。较新的集成专注于从编写文档的过程中删除大部分琐碎事务。例如，Linter 检查文件的样式和格式化问题，格式化程序会自动格式化 Markdown 文件，使其符合 G3Doc 样式指南。这两种工具都可以从内部使用的所有 IDE 中调用。<a id="ref-idm45637751477128"></a>

<!-- English original
Essentially, the most important lesson we learned is that <em>engineers will create and maintain documentation if you make it as simple as possible for them to do so</em><a id="ref-idm45637751480408"></a><a id="ref-idm45637751481480"></a><a id="ref-idm45637751479576"></a>.
-->

从本质上讲，我们学到的最重要的一课是，<em>工程师将创建和维护文档，如果您尽可能简单地这样做</em><a id="ref-idm45637751480408"></a><a id="ref-idm45637751481480"></a><a id="ref-idm45637751479576"></a>。

<!-- English original
<a id="ref-doing_docs_better_best_practices"></a>
-->

<a id="ref-doing_docs_better_best_practices"></a>

<!-- English original
## Doing Docs Better: Best Practices
-->

## 做更好的文档：最佳实践

<!-- English original
<a id="ref-ch19.html14"></a>In this section, we cover recommendations for documentation practices to improve the quality of the documentation for your organization.
-->

<a id="ref-ch19.html14"></a>在本节中，我们介绍了文档实践的建议，以提高您的组织的文档质量。

<!-- English original
<a id="ref-create_templates_for_each_documentation_t"></a>
-->

<a id="ref-create_templates_for_each_documentation_t"></a>

<!-- English original
### Create Templates for Each Documentation Type
-->

### 为每种文档类型创建模板

<!-- English original
<a id="ref-idm45637751472088"></a>After you’ve determined the functional requirements and quality indicators for each document your service delivers, codify those requirements by building them into a set of templates.
-->

<a id="ref-idm45637751472088"></a>在您确定了您的服务提供的每个文档的功能要求和质量指标后，将这些需求构建到一组模板中来编纂这些要求。

<!-- English original
Templates make documentation easier to create and far easier to use.
-->

模板使文档更容易创建和更易于使用。

<!-- English original
- <em>They make it easy for authors to create documentation</em> by providing a clear structure that they can populate quickly with relevant information. With a good template, creating a simple document can be as easy as filling out a form.
- <em>They ensure that documentation is complete</em> by including sections for all required pieces of documentation. If a certain piece of information is not yet available or doesn’t apply, it’s fine to mark these as “TBD” or “N/A,” but each section should be addressed.
- <em>They make it easy for readers</em> to quickly understand the topic of the doc, the type of information it’s likely to contain, and how it’s organized. In addition, your template should ensure that the reader knows when the doc was last updated and by whom.
-->

- <em>它们通过提供清晰的结构来轻松创建文档</em>，使他们可以快速填充相关信息。有了一个好的模板，创建一个简单的文档就像填写表单一样简单。
- <em>他们通过包括所有必需文件的部分来确保文档是完整的</em>。如果某条信息尚不可用或不适用，则可以将这些信息标记为“TBD”或“N/A”，但每个部分都应该得到解决。
- <em>它们使读者轻松</em>要快速了解文档的主题，它可能包含的信息类型以及它的组织方式。此外，您的模板应确保读者知道上次更新文档的时间以及由谁更新。

<!-- English original
[The <em>Site Reliability Engineering</em> book](https://landing.google.com/sre/book/index.html) contains several examples of documentation templates. Here’s a sample Playbook template that provides structure and guidance for engineers filling in the content:
-->

[<em>SRE</em> 书](https://landing.google.com/sre/book/index.html) 包含了几个文档模板示例。以下是为工程师填写内容的结构和指导提供的 Playbook 模板示例：

<!-- English original
~~~
Title
The title should be the name of the alert (e.g., Generic Alert_AlertTooGeneric).
Author:
Last updated:

Overview
Address the following:
What does this alert mean?
Is it a paging or an email-only alert?
What factors contributed to the alert?
What parts of the service are affected?
What other alerts accompany this alert?
Who should be notified?

Alert Severity
Indicate the reason for the severity (email or paging) of the alert 
and the impact of the alerted condition on the system or service.

Verification
Provide specific instructions on how to verify that the condition is ongoing.

Troubleshooting
List and describe debugging techniques and related information sources here.
Include links to relevant dashboards. Include warnings. Address the following:
What shows up in the logs when this alert fires?
What debug handlers are available?
What are some useful scripts or commands? What sort of output do they generate?
What are some additional tasks that need to be done after the alert is resolved?

Solution
List and describe possible solutions for addressing this alert. 
Address the following:
How do I fix the problem and stop this alert?
What commands should be run to reset things?
Who should be contacted if this alert happened due to user behavior?
Who has expertise at debugging this issue?

Escalation
List and describe paths of escalation. Identify whom to notify (person or team) 
and when. If there is no need to escalate, indicate that.

Related Links
Provide links to relevant related alerts, procedures, and overview documentation.
~~~
-->

~~~
Title
The title should be the name of the alert (e.g., Generic Alert_AlertTooGeneric).
Author:
Last updated:

Overview
Address the following:
What does this alert mean?
Is it a paging or an email-only alert?
What factors contributed to the alert?
What parts of the service are affected?
What other alerts accompany this alert?
Who should be notified?

Alert Severity
Indicate the reason for the severity (email or paging) of the alert 
and the impact of the alerted condition on the system or service.

Verification
Provide specific instructions on how to verify that the condition is ongoing.

Troubleshooting
List and describe debugging techniques and related information sources here.
Include links to relevant dashboards. Include warnings. Address the following:
What shows up in the logs when this alert fires?
What debug handlers are available?
What are some useful scripts or commands? What sort of output do they generate?
What are some additional tasks that need to be done after the alert is resolved?

Solution
List and describe possible solutions for addressing this alert. 
Address the following:
How do I fix the problem and stop this alert?
What commands should be run to reset things?
Who should be contacted if this alert happened due to user behavior?
Who has expertise at debugging this issue?

Escalation
List and describe paths of escalation. Identify whom to notify (person or team) 
and when. If there is no need to escalate, indicate that.

Related Links
Provide links to relevant related alerts, procedures, and overview documentation.
~~~

<!-- English original
<a id="ref-better_greater_than_best_set_realistic_st"></a>
-->

<a id="ref-better_greater_than_best_set_realistic_st"></a>

<!-- English original
### Better > Best: Set Realistic Standards for Quality
-->

### 先求改进：为文档质量设定可实现的标准

<!-- English original
<a id="ref-idm45637751452152"></a>A core SRE principle is that Google strives to make our systems reliable enough to keep our users happy, but no more reliable than that. Increasing reliability comes at a cost: maximizing stability limits how fast new features can be developed and how quickly products can be delivered to users, and it dramatically increases their cost, which in turn reduces the numbers of features that a team can afford to offer.
-->

<a id="ref-idm45637751452152"></a>一个核心的 SRE 原则是 Google 努力使我们的系统足够可靠，让我们的用户满意，但没有比这更可靠的了。提高可靠性是要付出代价的：最大限度地提高稳定性限制了新功能的开发速度以及产品交付给用户的速度，并显着增加了成本，从而减少了团队可以提供的功能数量。

<!-- English original
Requiring high standards of writing can be counterproductive, intimidating engineers from creating docs. Similarly, polishing a document past the point where key information is up to date, discoverable, and clearly conveyed is a waste of time that could be spent improving other parts of the documentation (or your service itself). Just as code is an iterative process, so too is documentation.
-->

要求高标准的写作可能会适得其反，令人生畏的工程师无法创建文档。同样，在关键信息是最新的、可发现的和明确传达的点上完善文档是浪费时间，可以用于改进文档的其他部分（或您的服务本身）。就像代码是一个迭代过程一样，文档也是如此。

<!-- English original
Learn to embrace what <a id="ref-idm45637751442552"></a>Anne Lamott describes as the “shitty first draft”: an imperfect document is infinitely more useful than a perfect one that does not yet exist. Ask yourself this: Does this doc meet its functional requirements and is the required information present and clearly conveyed? If the answer is yes, hold the doc changes to the minimum reasonable standard. After a document has met that quality bar, <em>move on</em>. Good writing is <em>great</em> to see, but don’t block changelists because the author used the passive voice in a doc. Don’t be that engineer.
-->

学会接受 <a id="ref-idm45637751442552"></a>Anne Lamott 所描述的“糟糕的初稿”：不完美的文件比尚未存在的完美文件更有用。问问自己：此文档是否符合其功能要求，所需信息是否存在且明确传达？如果答案是肯定的，请将文档更改为最低合理标准。在文档达到该质量栏后，<em>继续</em>。好的写作<em>很棒</em>，但不要因为作者在文档中使用了被动语态而阻止变更列表。不要成为那个工程师。

<!-- English original
<a id="ref-require_docs_as_part_of_code_review"></a>
-->

<a id="ref-require_docs_as_part_of_code_review"></a>

<!-- English original
### Require Docs as Part of Code Review
-->

### 要求文档作为代码审查的一部分

<!-- English original
<a id="ref-idm45637751464008"></a><a id="ref-idm45637751448200"></a>Documentation is like testing: nobody really wants to do it. But in other cases, code reviewers have power: we can withhold approval until the docs are sufficient. Do this!
-->

<a id="ref-idm45637751464008"></a><a id="ref-idm45637751448200"></a>文档就像测试：没有人真正愿意这样做。但在其他情况下，代码审阅者有权力：我们可以在文档足够之前暂停批准。这样做！

<!-- English original
Not all changes require doc updates, of course. Here’s a good rule of thumb:
-->

当然，并非所有更改都需要文档更新。这是一个很好的经验法则：

<!-- English original
> If a developer, SRE, or user of your project needs to change their behavior after this change, the changelist should include doc changes.
-->

> 如果项目的开发人员、SRE 或用户需要在更改后更改其行为，变更列表应包含文档更改。

<!-- English original
On the other hand, if a change doesn’t require tests, it probably <em>doesn’t</em> require documents either. Examples include refactors and experiment tweaks. Use your judgment.
-->

另一方面，如果更改不需要测试，它可能 <em>也不需要</em> 也不需要文档。示例包括重构和实验调整。使用你的判断。

<!-- English original
As always, simplify and automate this process as much as possible. At Google, teams can enforce a presubmit check that either looks for a flag that indicates a doc update isn’t necessary (presubmit checks for style issues can prevent a lot of arguments, too). We also allow owners of a file to submit changes without a review.
-->

与往常一样，尽可能简化和自动化此过程。在 Google 上，团队可以强制执行提交前检查，以查找指示不必要的文档更新的标志（对样式问题进行预提交检查也可以防止大量参数）。我们还允许文件的所有者在没有审查的情况下提交更改。

<!-- English original
If your team balks at the requirement, remind members that simple project documentation is about saving the information in your head so that others can access it later <em>without bothering you</em><em>.</em> And doc updates aren’t usually onerous; generally, the size of your documentation change scales with the size of your CL. If your CL contains a thousand lines of code, you might need to write a few hundred lines of documentation. If it contains a one-line change, you might just need to change only a word or two.
-->

如果您的团队不满足要求，请提醒成员简单的项目文档是关于将信息保存在您的脑海中，以便其他人可以稍后访问它 <em>，而不会打扰您</em><em>.</em> 并且文档更新通常并不繁重；通常，文档的大小会随着 CL 的大小而变化。如果您的 CL 包含一千行代码，则可能需要编写几百行文档。如果它包含一行更改，您可能只需要更改一两个字即可。

<!-- English original
Finally, remember that docs don’t need to be perfect; they need merely be <em>good enough</em>. What’s important is that key information is conveyed clearly.
-->

最后，请记住，文档不需要是完美的；它们只需要<em>足够好</em>。重要的是关键信息被清楚地传达。

<!-- English original
<a id="ref-ruthlessly_prune_your_docs"></a>
-->

<a id="ref-ruthlessly_prune_your_docs"></a>

<!-- English original
### Ruthlessly Prune Your Docs
-->

### 定期删减过时和多余的文档

<!-- English original
<a id="ref-idm45637751436744"></a>A small set of fresh and accurate docs is better than a large assembly of “documentation” in various states of disrepair.
-->

<a id="ref-idm45637751436744"></a>在各种年久失修的情况下，一小部分新鲜而准确的文档比大型“文档”集合要好。

<!-- English original
Every line of documentation, just like every line of code, should serve a purpose. When documentation isn’t serving a useful purpose, it should—like code—be archived or deleted. Unnecessary or unhelpful documentation is a tax; it’s a kind of technical debt, adding complexity and uncertainty and often obscuring or even contradicting useful information.
-->

就像每一行代码一样，每一行文档都应该有一个目的。当文档没有起到有用的作用时，它应该像代码一样被存档或删除。不必要或无益的文件是税收；这是一种技术债务，增加了复杂性和不确定性，经常掩盖甚至相互矛盾的有用信息。

<!-- English original
At Google, we encourage SWEs and SREs to fearlessly delete no-longer-useful documentation. The magic of source control means that we can easily restore them if the need occurs, but it rarely does.
-->

在 Google，我们鼓励 SWES 和 SRE 无所畏惧地删除不再有用的文档。源代码控制的魔力意味着如果需要，我们可以轻松恢复它们，但很少发生。

<!-- English original
If you don’t have a way to restore deleted documents, for the love of all that’s holy move them to an “Archived” directory, mark them as “Deprecated” (possibly the only legitimate use of `<blink>`), and ideally provide a link to the new version.
-->

如果您没有办法恢复已删除的文档，为了所有神圣的爱，将它们移至“存档”目录，将它们标记为“已弃用”（可能是 `<blink>` 的唯一合法使用），并理想地提供指向新版本的链接。

<!-- English original
<a id="ref-recognize_and_reward_documentation"></a>
-->

<a id="ref-recognize_and_reward_documentation"></a>

<!-- English original
### Recognize and Reward Documentation
-->

### 识别和奖励文档

<!-- English original
<a id="ref-idm45637751427368"></a>Documentation, as we have already noted, takes time and effort. One of the barriers to better documentation is that it has often been perceived as toil: drudge work that is not recognized or rewarded at performance review or in the promotion process. But documentation is [core engineering work that reduces toil](https://landing.google.com/sre/book/chapters/eliminating-toil.html) and improves the reliability of a service. If SREs are to do docs right, that work needs to come out of the 50% time they have budgeted for development.
-->

<a id="ref-idm45637751427368"></a>正如我们已经指出的，文档需要时间和精力。更好的文档的障碍之一是它经常被认为是琐碎事务：在绩效评估或晋升过程中没有得到认可或奖励的苦差事。但文档是 [的核心工程工作，它减少了琐碎事务](https://landing.google.com/sre/book/chapters/eliminating-toil.html) 并提高了服务的可靠性。如果 SRE 要正确地做文档，那么该工作需要从他们为开发预算的 50% 时间中完成。

<!-- English original
This is a reality that needs to be faced. It requires managers and leads to rigorously identify documentation requirements, establish baseline standards for quality, and ensure that this work is budgeted for in the project schedule and recognized during performance review and promotion time.
-->

这是一个需要面对的现实。它要求管理人员和领导者严格确定文件要求，建立质量基线标准，并确保该工作在项目时间表中进行预算，并在绩效审查和推广期间得到认可。

<!-- English original
Because leadership support is so important to driving change, the next section focuses on how to best communicate the value and impact of documentation work in your organization.<a id="ref-idm45637751426392"></a>
-->

因为领导力支持对于推动变革非常重要，下一节重点介绍如何最好地传达文档工作在您的组织中的价值和影响。<a id="ref-idm45637751426392"></a>

<!-- English original
<a id="ref-communicating_the_value_of_documentation"></a>
-->

<a id="ref-communicating_the_value_of_documentation"></a>

<!-- English original
## Communicating the Value of Documentation
-->

## 传达文档价值

<!-- English original
<a id="ref-ch19.html15"></a>If you want to convince fellow engineers and leadership to invest time and resources in documentation, it’s essential that you gather data that accurately demonstrates the <em>quality</em>, <em>effectiveness</em>, and <em>value</em> of your documentation.
-->

<a id="ref-ch19.html15"></a>如果您想说服工程师和领导层在文档上投入时间和资源，那么您必须收集准确地证明您的<em>质量</em>、<em>有效性</em>和<em>价值</em>的数据文档。

<!-- English original
Avoid the temptation to rely on structural quality data. Such data can be easy to collect, but it’s uncompelling and provides a weak statement of impact that is unlikely to support your case; for example:
-->

避免依赖结构质量数据的诱惑。这些数据很容易收集，但它并不引人注目，并且提供了一个不太可能支持你的案例的微弱影响；例如：

<!-- English original
- “I submitted 90 changelists that updated the documentation.”
- “I wrote 37 pages of a service overview.”
- “Everything was spelled correctly.”
- “My style and usage conform to our style guide.”
- “My documentation was mostly task based.”
-->

- “我提交了 90 个更新文档的变更列表。”
- “我写了 37 条服务概览的寻呼机告警。”
- “一切都拼写正确。”
- “我的风格和用法符合我们的风格指南。”
- “我的文档主要是基于任务的。”

<!-- English original
Sure, those stats are a bad way to evaluate the work of a very junior writer who is just beginning to learn the craft of technical writing. But they’re a <em>terrible</em> way to demonstrate the value and impact of the noble work you have undertaken to improve documentation in your organization.
-->

当然，这些统计数据是评估一个刚刚开始学习技术写作技巧的非常初级作家的作品的糟糕方式。但它们是一种 <em>可怕的</em> 方式，可以展示您为改进组织中的文档所做的高尚工作的价值和影响。

<!-- English original
Remember, when you talk about the impact of your doc work, you’re talking about the <em>business value of your output</em>. While structural data is unpersuasive, functional data is convincing.
-->

请记住，当您谈论文档工作的影响时，您是在谈论输出的 <em>业务价值</em>。虽然结构数据没有说服力，但功能数据令人信服。

<!-- English original
Although structural quality is generally pretty easy to measure, functional data has a different shape and can be trickier to gather. It typically falls into three buckets:
-->

虽然结构质量通常很容易衡量，但功能数据的形状不同，收集起来也比较棘手。它通常分为三个桶：

<!-- English original
**<dfn>Measurable success</dfn>**
-->

**<dfn>可衡量的成功</dfn>**

<!-- English original
If an alert was successfully handled using your documentation, and no documentation-related issues are revealed in the postmortem, your documentation has high functional quality.
-->

如果使用您的文档成功处理了告警，并且事后复盘中没有发现与文档相关的问题，则您的文档具有高功能质量。

<!-- English original
**<dfn>User behavior</dfn>**
-->

**<dfn>用户行为</dfn>**

<!-- English original
Your product team wants people to try out a new feature. If you can test how many users read the docs and try the feature, you can measure how well you satisfied this requirement.
-->

您的产品团队希望人们尝试新功能。如果您可以测试有多少用户阅读文档并尝试该功能，您可以衡量您满足此要求的程度。

<!-- English original
**<dfn>Sentiment data</dfn>**
-->

**<dfn>情绪数据</dfn>**

<!-- English original
This is trickier, is prone to misunderstanding, and can be too easily dismissed. “Not statistically significant!” “It’s just someone’s opinion!” But sentiment data is real data, and it can sometimes be the only data you can get. When a user tells you that they like your doc, they are explicitly telling you that the doc met their requirements. When a team adopts your documentation platform or uses your documentation templates, they are telling you that the platform or templates are useful to them. You can gather sentiment data via surveys, bug and issue tracking, feedback mechanisms on the page itself, or by talking to the teams you support.
-->

这更棘手，容易产生误解，而且很容易被忽视。“没有统计学意义！” “这只是一个人的意见！” 但情绪数据是真实数据，有时它可能是您可以获得的唯一数据。当用户告诉您他们喜欢您的文档时，他们会明确告诉您该文档符合他们的要求。当团队采用您的文档平台或使用您的文档模板时，他们会告诉您平台或模板对他们有用。您可以通过调查、错误和问题跟踪、页面本身上的反馈机制或与您支持的团队交谈来收集情感数据。

<!-- English original
Functional quality data enables you to build a compelling story around documentation, like this:
-->

功能质量数据使您能够围绕文档构建引人注目的故事，如下所示：

<!-- English original
- Our SRE team had a goal to decrease the time it takes for a new engineer to go on call.
- I pitched a proposal to create a playbook with complete documentation for all alerts.
- The team accepted the proposal. I worked with the engineers to revamp the playbook so that each entry clearly conveyed what the alert meant and provided ways to immediately address and mitigate any negative effect.
- As the result of the document effort, the revamped playbook received five times more visits.
- Engineers reported that they could rely on the playbook during on-call.
- A follow-up study indicated that there was an <em>x</em>% decrease in the time it takes for a new engineer to go for on-call.
-->

- 我们的 SRE 团队的目标是减少新工程师进行值班所需的时间。
- 我提出了一个提案，以创建一个包含所有告警的完整文档的剧本。
- 团队接受了这个提议。我与工程师合作修改了剧本，以便每个条目清楚地传达告警的含义，并提供了立即解决和减轻任何负面影响的方法。
- 由于文件的努力，改版后的剧本获得了五倍的访问。
- 工程师报告说，他们可以在值班期间依赖 Playbook。
- 一项后续研究表明，新工程师使用值班的时间减少了 <em>x</em>%。

<!-- English original
Here’s another example, demonstrating how Stas communicated the value of moving SRE playbooks to EngPlay:
-->

这是另一个示例，演示了 STAS 如何将 SRE 剧本移动到 Engplay 的价值：

<!-- English original
> With EngPlay, I developed an improved version of our playbook service, but the adoption wasn’t great. People preferred to stay with the old clunky but battle-tested implementation. After six months, only 10% moved onto the new version. Moreover, I was constantly dragged into explaining to people why I’ve done what I’ve done, why and how they should move onto a new version. I started feeling like I increased fragmentation instead of cleaning the mess. At that point, I wrote a <em>very</em> basic set of documents outlining the most common questions:
>
> - Why the new platform for playbooks?
> - What are the benefits?
> - How to migrate to it?
>
> As a result:
>
> - The stream of private conversations almost entirely drained. In the rare case that someone would ask, I could just send them a link to a document. I finally could concentrate on improving the platform itself.
> - When the documentation was available, new adopters began contributing to it. This created a chain reaction of more users → more improvements to the documentation → more users.
> - In the next three months, 30% more projects migrated to EngPlay—a six-fold increase in the adoption rate.
> - Six months later, almost all services had adopted EngPlay for their playbooks.
-->

> 借助 Engplay，我开发了我们的 PlayBook 服务的改进版本，但采用率并不高。人们更喜欢留在旧的笨拙但经过战斗测试的实施中。六个月后，只有 10% 的人进入了新版本。此外，我经常被拖到人们向人们解释我为什么做了我所做的事情，为什么以及他们应该如何转向新版本。我开始觉得我增加了碎片化而不是清理烂摊子。那时，我写了一组<em>非常</em>的基本文档，概述了最常见的问题：
>
> - 为什么是新的剧本平台？
> - 有什么好处？
> - 如何迁移到它？
>
> 结果：
>
> - 私人谈话的流几乎完全耗尽。在极少数情况下有人会问，我可以给他们发送一个文档的链接。我终于可以专注于改进平台本身。
> - 当文档可用时，新的采用者开始为它做出贡献。这引起了更多用户的连锁反应 → 对文档的更多改进 → 更多用户。
> - 在接下来的三个月中，30% 的项目迁移到 Engplay——采用率增加了 6 倍。
> - 六个月后，几乎所有服务都采用了 Engplay 作为他们的剧本。

<!-- English original
This is a story we can communicate in all sorts of ways:
-->

这是一个我们可以通过各种方式交流的故事：

<!-- English original
- With other SREs and with technical writers, who might be interested in learning from your experiences and adopting your processes.
- With our managers, who need to be able to understand why we’re spending our time on documentation.
- At performance review and promotion time, when you need to be able to build a case for recognition.
- With the other teams we work with and collaborate with on documentation.
-->

- 与其他 SRE 和技术作家一起，他们可能有兴趣从您的经验中学习和采用您的流程。
- 与我们的经理一起，他们需要能够理解我们为什么将时间花在文档上。
- 在绩效评估和推广时间，当您需要能够建立一个表彰的案例时。
- 与我们合作并与文档协作的其他团队。

<!-- English original
Functional data is compelling. Gather it and use it to state a case for impact and convince your team, your organization, and your leadership that investing in documentation is worth doing.
-->

功能数据令人信服。收集它并用它来陈述影响的案例，并说服你的团队、你的组织和你的领导层相信投资文档是值得做的。

<!-- English original
Because it is<a id="ref-idm45637751380408"></a>.<a id="ref-idm45637751379256"></a><a id="ref-idm45637751378008"></a><a id="ref-idm45637751376392"></a><a id="ref-idm45637751375176"></a><a id="ref-idm45637751373960"></a><a id="ref-idm45637751372744"></a><a id="ref-idm45637751371528"></a>
-->

因为它是<a id="ref-idm45637751380408"></a>。<a id="ref-idm45637751379256"></a><a id="ref-idm45637751378008"></a><a id="ref-idm45637751376392"></a><a id="ref-idm45637751375176"></a><a id="ref-idm45637751373960"></a><a id="ref-idm45637751372744"></a><a id="ref-idm45637751371528"></a>

<!-- English original
<a id="ref-related_reading"></a>
-->

<a id="ref-related_reading"></a>

<!-- English original
## Further Reading
-->

## 延伸阅读

<!-- English original
- ZWISCHENZUGS, [“Things I Learned Managing Site Reliability for Some of the World’s Busiest Gambling Sites”](https://zwischenzugs.com/2017/04/04/things-i-learned-managing-site-reliability-for-some-of-the-worlds-busiest-gambling-sites/).
-->

- Zwischenzugs，[“我学到的东西管理一些世界上最繁忙的赌博网站的网站可靠性”](https://zwischenzugs.com/2017/04/04/things-i-learned-managing-site-reliability-for-some-of-the-worlds-busiest-gambling-sites/)。

<!-- English original
<a id="ref-idm45637751366904"></a>
-->

<a id="ref-idm45637751366904"></a>

<!-- English original
## Contributor Bios
-->

## 贡献者经历

<!-- English original
Ríona MacNamara is a senior staff technical writer at Google who has focused extensively on internal engineering documentation and process, and believes that documentation is as fundamental to the discipline of software engineering as testing.
-->

Ríona MacNamara 是 Google 的高级技术专家，他一直专注于内部工程文档和流程，并认为文档与测试一样是软件工程学科的基础。

<!-- English original
Shylaja Nukala is a technical writing lead for Google Site Reliability Engineering, where she has worked for 12 years. She leads the documentation, information management, and select training efforts for SRE, Cloud, and Google engineers. Prior to Google, she was a staff technical writer at Epiphany and Sony Electronics. She holds a PhD in communication studies from Rutgers University.
-->

Shylaja Nukala 是 Google SRE 的技术写作负责人，她在那里工作了 12 年。她领导 SRE、云和 Google 工程师的文档、信息管理和精选培训工作。在加入 Google 之前，她是 Epiphany 和 Sony Electronics 的一名技术撰稿人。她拥有罗格斯大学传播学博士学位。

<!-- English original
Stas Miasnikoŭ is a site reliability engineer at Google.
-->

Stas Miasnikoŭ是 Google 的 SRE 工程师。

<!-- English original
Aaron Gillies manages a software documentation group in Google Cloud in New York City.
-->

Aaron Gillies 在纽约市的 Google Cloud 中管理一个软件文档组。

<!-- English original
Jeremy Sharpe is a senior software engineer at Google. Over six years with Google, he’s worked on ads, shopping, and cloud, but some of his favorite contributions have been to engineering documentation tools and education as part of his 20% time.
-->

Jeremy Sharpe 是 Google 的高级软件工程师。在 Google 工作了六年多，他从事广告、购物和云工作，但他最喜欢的一些贡献是作为工程文档工具和教育的一部分，作为他 20% 时间的一部分。

<!-- English original
Niall Richard Murphy has been working in internet infrastructure for over 20 years, and is currently Director of Software Engineering for Azure Production Infrastructure Engineering in Microsoft’s Dublin office. He is a company founder, an author, and a photographer, and holds degrees in computer science and mathematics and poetry studies. He is the instigator, coauthor, and editor of <em>Site Reliability Engineering</em> and <em>The Site Reliability Workbook</em> (both O’Reilly).
-->

Niall Richard Murphy 在互联网基础设施领域工作了 20 多年，目前是 Microsoft 都柏林办公室的 Azure 生产基础设施工程软件工程总监。他是公司创始人、作家和摄影师，拥有计算机科学、数学和诗歌研究学位。他是 <em>SRE</em> 和 <em>网站可靠性工作簿</em>（均为 O'Reilly）的煽动者、合著者和编辑。
