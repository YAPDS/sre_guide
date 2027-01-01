{
  "title": "第 16 章　数据管理",
  "heading": "第 16 章　数据管理",
  "weight": 27,
  "translationKey": "sre-2e/16-data-management",
  "original": false,
  "math": false,
  "previous": "15-capacity-planning",
  "following": "17-00-part-v-resilient-products-and-emergent-reliability"
}

> **机器翻译**：本页为机器翻译初稿，部分内容已校订。 [参与人工审校](https://github.com/YAPDS/sre_guide/issues/27)

<!-- English original
# Chapter 16. Data Management
-->


<!-- English original
<a id="ref-ch16"></a>
-->

<a id="ref-ch16"></a>

<!-- English original
*By John Tobin and Victoria Wang<br> with Garrett Holthaus*
-->

*作者：John Tobin、Victoria Wang<br>协作者：Garrett Holthaus*

<!-- English original
Data management is the process of managing the data that your users and the company have entrusted to you, ethically and legally, while enabling your company to deliver services and value to your users. Data is one of a company’s most valuable assets and needs to be treated with appropriate safeguards and respect.
-->

数据管理是管理您的用户和公司在道德和法律上委托给您的数据，同时使您的公司能够向您的用户提供服务和价值的过程。数据是公司最宝贵的资产之一，需要以适当的保障和尊重对待。

<!-- English original
Many companies don’t think sufficiently about data management until something goes wrong, but like closing the barn door after the horse has bolted, it’s too late to start caring about it then. Failures in data management are categorically different from other types of failures because remediation is so much harder, and frequently impossible. Data loss is permanent if you don’t have working backups, and data security breaches can’t be undone once the data has been exfiltrated. The trust and reputational damage caused by data loss or a data security breach can be immense and take years to recover from, if recovery is even possible. Real-world examples of poor data management are numerous, so instead we’ll focus on an example of a company that handled data management exceptionally well. On 9/11, Aon’s offices in the World Trade Center were destroyed, but the company’s excellent data management plan allowed it to start operating again within a few hours and without any data loss.
-->

许多公司在出现问题之前对数据管理没有足够思考，但像马跑完后关闭谷仓门一样，数据管理方面的失败与其他类型的失败完全不同，因为补救工作困难得多，而且往往不可能。数据丢失是永久的，如果你没有工作备份，数据安全漏洞无法在数据被过滤后被解除。数据损失或数据安全漏洞造成的信任和声誉损害可能巨大，如果有可能恢复，则需要数年的时间才能恢复。数据管理不佳的实实在在的例子很多，911 年，安在世贸中心的办公室被摧毁，但该公司的优秀数据管理计划允许它在几个小时内重新开始运营，并且没有任何数据损失。

<!-- English original
This chapter breaks down how to build a robust data strategy, using real-world insights from Google SREs. It’s tempting to jump directly into the technical stuff, but data management must always serve business and legal needs first. The topics we will cover include:

- Aligning data management with organizational and legal requirements
- Categorizing data to apply the right management strategies
- Protecting data soundness and safeguarding it from threats
- Identifying risks, and the engineering techniques used to mitigate them
- Defining the core SRE metrics needed to measure success
- Utilizing replication, backups, and restores to keep data accessible
- Crafting actionable backup plans, data recovery processes, and recovery policies, while maintaining low costs
-->

本章将如何构建强力数据策略细分，使用来自 GoogleSRE 的实境洞察力。数据管理必须首先满足企业和法律需求。将讨论的专题包括：

- 使数据管理符合组织和法律要求
- 将数据分类以应用正确的管理战略
- 保护数据健全，保护数据不受威胁
- 查明风险，以及用于减轻风险的工程技术
- 界定衡量成功所需的核心 SRE 指标
- 利用复制、备份和恢复，使数据能够随时查阅
- 制定可操作备份计划、数据回收程序和回收政策，同时保持低成本

<!-- English original
This chapter is authored by SREs running Bigtable, one of Google’s largest infrastructure services, storing 10 exabytes of data and receiving 7 billion queries per second, so we’ll touch on Bigtable as we discuss the various facets of data management.
-->

本章由 SRE 运行 Bigtable（Bigtable），也是 Google 最大的基础设施服务之一，存储 10 个字节的数据，并每秒收到 70 亿次查询，

<!-- English original
<a id="ref-ch16_legal_and_ethical_considerations"></a>
-->

<a id="ref-ch16_legal_and_ethical_considerations"></a>

<!-- English original
<a id="sec-1"></a>
-->

<a id="sec-1"></a>

<!-- English original
## Legal and Ethical Considerations
-->

## 法律与伦理问题

<!-- English original
When dealing with data, we first need to think about the business, legal, and ethical requirements. Once we know those, we can decide on technical solutions. Some of these concerns depend on the industry, country, and/or global region. Some concerns depend on the sensitivity of the data—e.g., whether it includes personally identifiable information (PII). Others, particularly the ethical considerations (see [“Ethical Concerns”](#ref-ch16_ethical_concerns)), are directly influenced by your company’s values and culture.
-->

在处理数据时，我们首先需要考虑企业、法律和道德要求。一旦我们知道这些，我们就能够决定技术解决办法。其中一些关注取决于产业、国家和/或全球区域。一些关切取决于数据的敏感性——例如，它是否包括个人可识别的信息（PII）。其它，尤其是道德考虑（见[“伦理问题”](#ref-ch16_ethical_concerns)），直接受到你公司价值和文化的影响。

<!-- English original
<a id="sec-2"></a>
-->

<a id="sec-2"></a>

<!-- English original
### Legal Concerns
-->

### 法律问题

<!-- English original
We are not lawyers. As such, we won’t try to give you any legal advice, other than suggesting that you should find out what the legal requirements are in the jurisdictions where your data originates, is physically stored, and is processed (as they’re often different) and ensure you comply with them. Your organization should engage legal counsel with expertise in this area. We’ll give some brief pointers about things you should consider here, but by no means should this be considered a comprehensive list.
-->

我们不是律师。也请各位了解您的数据来源、实际储存、处理（因为通常不同）的辖区的法律要求，贵组织应聘请在这方面具有专门知识的法律顾问。也不应该将这份清单视为全面清单。

<!-- English original
<a id="sec-3"></a>
-->

<a id="sec-3"></a>

<!-- English original
#### Age of your users
-->

#### 用户年龄

<!-- English original
Some jurisdictions<a id="ref-id2311"></a><a id="ref-lgliss_datman"></a> have laws mandating different handling of user data relating to minors and adults. In many jurisdictions, you must minimize data collected from minors to only the data that is essential to provide the service, offer clear and plain language for the terms and conditions to minors, restrict processing of data related to minors, and refrain from building a behavioral profile for a minor.
-->

一些法域<a id="ref-id2311"></a><a id="ref-lgliss_datman"></a>有法律对不同处理与未成年人和成年人有关的用户数据作出规定。在许多司法管辖区，您必须尽量减少从未成年人收集的数据，只提供对提供服务至关重要的数据，为未成年人提供明确和简明的条款和条件，限制未成年人相关数据的处理，避免为未成年人建立行为特征。

<!-- English original
For example, the Children’s Online Privacy Protection Act (COPPA) in the US applies if your website or app provides services to children under 13. Before a company can collect any data from a child under the age of 13, verifiable consent must be obtained from an adult.
-->

例如，US 中的《儿童在线隐私保护法》（COPPA）适用于您的网站或应用为 13 岁以下儿童提供服务的情况。公司在从 13 岁以下儿童那里收集任何数据之前，必须获得成年人的可核实同意。

<!-- English original
<a id="sec-4"></a>
-->

<a id="sec-4"></a>

<!-- English original
#### Data retention
-->

#### 数据保留

<!-- English original
Many jurisdictions<a id="ref-id2312"></a> have laws about data retention, such as not storing data after it has been processed, or ensuring full deletion of data within a limited period of time after the user has requested that you delete it. You will need a clear understanding of the different layers of data processing and storage to allocate sufficient time for deletions. Full deletion includes the expiry of backups, which may limit the maximum retention period for your backups. You will also need to monitor the age of your data and the progress of deletion at each layer to detect violations, and budget engineering time to investigate and fix the causes of violations. You may even need to make changes to your product to be fully compliant with data retention regulations. For example, if your product has a sharing feature and supports reshares, when a user deletes shared data, does your product also delete the reshared data? You should check with your legal team whether this is required, as it might depend on the legal jurisdiction. Audits can be expensive, particularly for smaller companies, so it’s important to design your systems and processes to demonstrate compliance to auditors as easily and cheaply as possible.
-->

许多法域<a id="ref-id2312"></a>都制定了关于数据保留的法律，比如在数据处理完毕后不存储数据，或者在用户请求删除数据后，确保一定时间内完全删除数据。您需要清楚了解不同层次的数据处理和存储，以便分配足够的时间删除。完全删除包括备份的过期，这可能限制您备份的最大保留期。您还需要监控您数据的年龄和每一层删除进度，以发现违规情况，并需要预算工程时间来调查和解决违规原因。您甚至需要修改您的产品，以完全遵守数据保存规定。例如，如果您的产品具有共享特性并支持重分享，当用户删除共享数据时，您的产品是否也删除重分享数据？你应该问问你的法律团队是否有必要这么做，因为这可能取决于法律管辖权。审计可能很昂贵，特别是对于小公司来说，因此设计你的系统和程序很重要，以尽可能容易和便宜的方式向审计人员展示遵守规定的情况。

<!-- English original
Some techniques that can be helpful include:
-->

一些可能有用的技术包括：

<!-- English original
**Supporting soft and hard deletes**
-->

**支持软和硬删除**

<!-- English original
Depending on your requirements and data retention policies, you might want to support two deletion options. With a soft delete, the deleted item is marked as deleted so that it is no longer returned in searches, but it remains physically present in the database or storage system. This makes it much easier to restore the item if necessary. With a hard delete, all data associated with the deleted item is permanently removed from the storage system, making recovery impossible.
-->

根据您的要求和数据保留政策，您可能想要支持两个删除选项。软删除后，删除的项目被标记为删除，使其不再在搜索中返回，但仍然在数据库或存储系统中存在实物。这使得在必要时恢复项目变得容易得多。由于硬删除，所有与被删除项目相关的数据都会永久地从存储系统中移除，使得无法恢复。

<!-- English original
**Setting a time to live (TTL)**
-->

**设定生活时间 （TTL）**

<!-- English original
Some storage systems support setting a TTL on individual data objects when they are created or updated, enabling the system to automatically clean them up when the TTL expires. Ideally, the storage system will implement this as a soft delete so that the item can be recovered later if necessary. Ensure you know how to clear or change the TTL to prevent deletion of data with an incorrect TTL. It’s also a good idea to have a mechanism to disable TTL deletion entirely. You will want to measure how timely the deletions are, as well as their impact on your service—i.e., does your application depend on this data?
-->

一些存储系统支持在单个数据对象创建或更新时设置一个 TTL，使系统能够在 TTL 过期时自动清理。理想的情况是，存储系统会将此作为软删除执行，以便在必要时以后可以收回项目。确保您知道如何清除或更改 TTL，以防止错误的数据删除 TTL。拥有一个完全禁用 TTL 删除的机制也是一个好主意。您想要衡量删除的及时性，以及它们对服务的影响 — — 即您的应用程序是否依赖于此数据 ？

<!-- English original
A relevant regulation you may be familiar with is the <a id="ref-id2313"></a><a id="ref-id2314"></a>European Union’s General Data Protection Regulation (GDPR), which aims to give individuals greater control over how their personal data is used. The GDPR sets out detailed rules governing how organizations may collect, process, store, and share this data. Failure to comply can result in significant fines—up to €20 million or 4% of the organization’s global annual revenue, whichever is higher—as well as reputational damage.

> **Case Study: Data Retention in Google’s Bigtable**
>
> Google’s internal Bigtable <a id="ref-id2316"></a><a id="ref-id2317"></a>service provides two SLOs for data deletion: the *fast* SLO is what users can expect when everything is working normally, and the *eventual* SLO is what Bigtable guarantees even when there are disruptions (e.g., if a user has underprovisioned Bigtable for the load it is receiving). Delivering on the eventual SLO requires Bigtable to prioritize deletion over user-facing traffic, a change in behavior that was implemented specifically for GDPR compliance. Providing these SLOs allows upstream application developers to add these expectations into their products to help ensure they are achieving end-to-end compliance. The SLOs were determined by the Bigtable SRE team, in coordination with the teams running the underlying data storage systems and stakeholders from the largest applications using Bigtable.
>
> In the [original design](https://oreil.ly/CO1nc), Bigtable stored a bit of text from the user data as part of its metadata. Significant changes were made to Bigtable’s bookkeeping to ensure that this piece of user data is expunged in a timely manner.
-->

你可能熟悉的一条相关条例是<a id="ref-id2313"></a> <a id="ref-id2314"></a>欧洲联盟一般数据保护条例（GDPR），其目的是让个人对其个人数据的使用有更大的控制。GDPR 规定了关于各组织如何收集、处理、储存和分享这些数据的详细规则。不遵守规定可造成巨额罚款——最高达 2 000 万欧元，或占该组织全球年收入的 4%，以两者中较高者为准——以及声誉受损。

> **案例研究：数据保留在 Google 大表**
>
> Google 内部 Bigtable <a id="ref-id2316"></a> <a id="ref-id2317"></a> 服务提供两个 SLO 数据删除：*快速* SLO 是当一切正常运行时用户可以预期的，*最终* SLO 即使在出现中断时 Bigtable 也能保证（例如，如果用户对 Bigtable 的接收负载规定不足）。交付最终 SLO 需要 Bigtable 优先删除，而不是用户的视线流量，这是行为变化，是专门为 GDPR 遵守而实施的。提供这些 SLO 可以让上游应用开发者将这些期望加入到他们的产品中，以帮助确保它们实现端到端的合规。SLO 由 BigtableSRE 团队与运行基础数据存储系统的团队协调确定，并利益相关方来自使用 Bigtable 的最大应用程序。
>
> 在[原设计](https://oreil.ly/CO1nc)中，Bigtable 存储了用户数据中的一些文字，作为其元数据的一部分。Bigtable 的账簿管理发生了重大改变，以确保及时删除这一用户数据。

<!-- English original
<a id="sec-5"></a>
-->

<a id="sec-5"></a>

<!-- English original
#### Data residency
-->

#### 数据驻留

<!-- English original
Many jurisdictions <a id="ref-id2318"></a>have laws about data residency. You need to consider where the data originated, where it is stored and processed, and how it is handled in emergency situations. Google Cloud has a “hurricane policy” to ensure it doesn’t violate data residency commitments for data that customers have indicated is subject to data residency laws. It instructs SREs that, when dealing with regionally restricted data, they must not attempt to move it, as doing so could violate the law for some customers. Those customers would prefer unrecoverable data loss to breaking the law, so we accept data loss under these compliance conditions. For data that’s not subject to data residency requirements, however, we will of course do our utmost to move it if that’s what’s required to keep it safe. See [“Data Security”](#ref-ch16_data_security) for more on why securing data is an important aspect of data management.
-->

许多法域<a id="ref-id2318"></a>都制定了关于数据驻留的法律。您需要考虑数据来源地，存储和处理地，以及在紧急情况下如何处理。Google Cloud 有“飓风政策”以确保它不违反客户表示的数据驻留承诺，它指示 SRE，在处理区域受限制的数据时，它们不得试图移动数据，因为这样做会违反某些客户的法律。这些客户宁愿失去无法收回的数据，也不愿违法，因此我们接受在这些合规条件下的数据损失。也希望我们能尽力去移动，关于为什么数据安全是数据管理的一个重要方面，详见[“数据安全”](#ref-ch16_data_security)。

<!-- English original
For example, some digital-forward countries have rules restricting sensitive government data from traveling beyond their borders. From an infrastructure perspective, in the last decade, <a id="ref-id2319"></a>digital sovereignty has emerged as a focus. In Europe, multiple countries (e.g., France, Germany, and Italy) have started operating sovereign clouds that are controlled at the country level rather than by the hyperscalers themselves. The goal is to mitigate geopolitical risks associated with data governance and control.
-->

例如，一些数字化的前行国家制定了限制敏感政府数据出境的规则。从基础设施的角度来看，在过去十年中，<a id="ref-id2319"></a> 数字主权已成为焦点。在欧洲，多个国家（如法国、德国和意大利）已开始运行在国家一级而不是由超规模者自己控制的主权云。目标是减轻与数据管理和控制有关的地缘政治风险。

<!-- English original
<a id="sec-6"></a>
-->

<a id="sec-6"></a>

<!-- English original
#### Restrictions on usage of data
-->

#### 数据使用限制

<!-- English original
Many jurisdictions<a id="ref-datman_legiss_datus"></a> have restrictions on using user data for a different purpose than the purpose for which it was originally collected. If you have products that are quite different from one another, you will need to keep their data separate and record the purpose for which it was obtained. Depending on how the data is structured, it may need restructuring and separation, or applications may need to migrate from direct data access to access through a proxy that can make policy decisions about whether the access should be allowed. Both Google’s Cloud and internal storage and database systems have complex policy-based controls that authorize access. These policies are defined by the users, because they understand the data they’re storing.
-->

许多法域<a id="ref-datman_legiss_datus"></a>对用户数据用于与最初收集目的不同的目的有限制。如果产品彼此有很大不同，则需要将它们的数据分开，并记录获得目的。根据数据的结构，可能需要调整和分离，或应用程序可能需要从直接数据访问转移到访问，通过一个能够就是否允许访问作出决策的代理。Google Cloud 和内部存储和数据库系统都具有复杂的政策控制，授权访问。这些政策由用户定义，因为他们了解他们储存的数据。

<!-- English original
One provision of the EU’s <a id="ref-id2320"></a><a id="ref-id2321"></a>Digital Markets Act (DMA) restricts whether different divisions of a company are allowed to share data. Users of YouTube Music provide their music preferences to receive better recommendations, but those preferences are not used by Google Ads unless the user has explicitly given permission. Similarly, the US Health Insurance Portability and Accountability Act (HIPAA) restricts access to patient data unless it is authorized <a id="ref-id2322"></a><a id="ref-id2323"></a>by the patient.
-->

EU 的<a id="ref-id2320"></a><a id="ref-id2321"></a>数字市场法（DMA）的一项规定限制公司的不同部门是否允许共享数据。YouTube Music 的用户提供他们的音乐偏好，以获得更好的建议，但这些偏好并没有被 Google Ads 使用，除非用户明确给予许可。同样，US 健康保险的可携带性和问责制法（HIPAA）限制患者数据的获取，除非患者授权<a id="ref-id2322"></a><a id="ref-id2323"></a>。

<!-- English original
<a id="ref-ch16_ethical_concerns"></a>
-->

<a id="ref-ch16_ethical_concerns"></a>

<!-- English original
<a id="sec-7"></a>
-->

<a id="sec-7"></a>

<!-- English original
### Ethical Concerns
-->

### 伦理问题

<!-- English original
You may<a id="ref-datman_eth"></a><a id="ref-id2324"></a> have heard of *Dungeons &amp; Dragons* character alignments (see [Figure 16-1](#ref-ch16_fig01)), an idea that has become a popular tic-tac-toe-style meme format. The concept categorizes a character’s ethical outlook along two axes: good versus evil and lawful versus chaotic. Thus, for example, it’s possible for a character who never breaks the law to be *Lawful Good*, *Lawful Neutral*, or *Lawful Evil*:

- A Lawful Good character doesn’t just obey the law; they make altruistic decisions and will make sacrifices to help others.
- A Lawful Neutral character won’t actively exploit people, but won’t make sacrifices to help people either.
- A Lawful Evil character obeys the law but will always make choices to benefit themselves, regardless of the cost to others.
-->

你可能<a id="ref-datman_eth"></a> <a id="ref-id2324"></a>听说过*邓珍（ P） ； 龙*字符对齐（参见[图 16-1](#ref-ch16_fig01)），这个想法已经成为流行的 tic-tac-toe-tyle meme 格式。这个概念将人物的道德观分为两个轴心：善与恶，合法与混乱。例如，一个从未触犯法律的人物有可能*法性善良法性善良法律性善良法律性*，*合法中立*，或*法性邪恶*：

- 法律上的好品格并不只是服从法律，
- 中立的性格不会积极利用人民，
- 法邪性者服从法则，但总是会作出为自己谋福利的选择，不管对他人付出什么代价。

<!-- English original
<a id="ref-ch16_fig01"></a>
![Alignment chart illustrating the spectrum from Lawful Good to Chaotic Evil, highlighting moral and ethical decision-making.](assets/sre2_1601.png)
-->

<a id="ref-ch16_fig01"></a>
![显示从 Lawful Good 到 Chaotic Evil 等一系列情况的统一图表，突出道德和伦理决策。](assets/sre2_1601.png)

<!-- English original
**Figure 16-1. The alignment chart from Dungeons &amp; Dragons (image adapted from [Wikimedia](https://oreil.ly/mzysc))**
-->

**图 16-1. 敦煌和普龙的对齐图（改编自[维基媒体](https://oreil.ly/mzysc)）**

<!-- English original
Strive to be Lawful Good. Definitely don’t be Lawful Evil. There will likely be uses for the data you’ve been entrusted with that, while legal, are not ethical. If you do something the user didn’t explicitly ask for but you think it’s useful for them, it’s getting risky (so consider asking them first!). If you do something the user didn’t ask for and it’s only benefiting you, consider how they might react if they found out how their data was being used. These situations have led to negative press, loss of user trust, and impacted brand reputation.
-->

努力成为法性善良的人。绝对不要成为法无明文的邪恶。可能也会用到你所负责的数据，如果你做一些用户没有明确要求的事情，但认为这对他们有用，如果你做了用户没有要求的事情，并且这只会使你受益，考虑一下如果他们发现他们的数据是如何使用的，他们会怎样反应。这些情况导致负面的媒体，用户失去信任，并影响了品牌声誉。

<!-- English original
<a id="ref-ch16_data_classification"></a>
-->

<a id="ref-ch16_data_classification"></a>

<!-- English original
<a id="sec-8"></a>
-->

<a id="sec-8"></a>

<!-- English original
## Data Classification
-->

## 数据分类

<!-- English original
Data ranges <a id="ref-id2325"></a><a id="ref-id2326"></a>from being relatively inconsequential to encompassing highly sensitive information, such as financial records or medical histories. The value of the data affects the level of care you should take with it; losing someone’s high scores from a game is far less damaging than losing their financial data, which could have serious real-world consequences. Although the true value of a piece of data can only be determined by its owner, some reasonable generalizations can be made: financial data, email, and photos, for example, are all inherently valuable. If in doubt, consider the data valuable until you have time to classify it correctly.
-->

数据范围<a id="ref-id2325"></a><a id="ref-id2326"></a>从相对不必要到包含高度敏感的信息，如财务记录或医疗史。数据的价值影响你应该注意的程度；失去一个人的游戏高分远比失去他们的财务数据更不具有破坏性，因为财务数据可能会造成严重的现实后果。虽然一个数据的真实价值只能由它的拥有者来决定，但可以做一些合理的概括：例如，财务数据，电子邮件，和照片，都是内在有价值的。如果怀疑，请考虑数据的价值，直到你有时间正确分类为止。

<!-- English original
The data you’re responsible for can be classified along multiple independent dimensions, each of which has an impact on how it should be managed. From a business perspective, different kinds of data have different requirements. Some things to consider for each kind of data at your company are:

- How long should the data be stored?
- Who can access it?
- What should your backup strategy be? (Backups, snapshots, replication, and more are covered in detail later in the chapter.)
- What are the incident response procedures for restoring it?
-->

由您负责的数据可以按照多个独立维度进行分类，每个维度都对如何管理数据有影响。从商业角度看，不同种类的数据有不同的要求。公司中每种数据都考虑的有：

- 数据应储存多久？
- 谁能进入它？
- 备份策略是什么？ （背包、快照、复制，以及更多的内容将在本章后面详细介绍。）
- 事件响应 恢复的程序是什么？

<!-- English original
Let’s take a look at some of those classifications. This isn’t an exhaustive list; it’s intended to get you thinking about data classification in general.
-->

让我们看看其中一些分类。这并不是一个详尽的清单，它旨在让你思考数据分类的一般问题。

<!-- English original
<a id="sec-9"></a>
-->

<a id="sec-9"></a>

<!-- English original
### Original Data Versus Derived Data
-->

### 原始数据与衍生数据

<!-- English original
Derived data is <a id="ref-datman_datcls_odvdd"></a><a id="ref-datcls_odvdd"></a>created from original data through some transformation process. This is analogous to binaries and source code: the source code is your original data, whereas binaries are derived from the source code. Original data requires a higher standard of care than derived data because if it is lost it is unrecoverable. Source code is a good example again, but so are photos, user reviews, emails, and generally any kind of user-generated content. The aggregated ratings and recommendations derived from user reviews can be re-created as long as you have the user reviews as input. Backups are especially important for original data (see [“Backups and Restores”](#ref-ch16_backups_and_restores)).
-->

衍生数据是<a id="ref-datman_datcls_odvdd"></a><a id="ref-datcls_odvdd"></a>通过一些转换过程从原始数据中创建的。这与二进制和源代码类似：源代码是您的原始数据，而二进制则来自源代码。原始数据需要比衍生数据更高的注意标准，因为如果丢失，就无法恢复。源代码再次是一个好的例子，但照片、用户评论、电子邮件以及一般任何用户生成的内容也都是如此。用户评审得出的汇总评分和建议，只要有用户评审作为投入，就可以重新建立。备份对于原始数据特别重要（参见[“备份和恢复”](#ref-ch16_backups_and_restores)）。

<!-- English original
Some derived data could technically be re-created, but doing so would be too expensive, so it needs to be treated similarly to original data. The Google Search index is an example: the original data is available (and the index is always being refreshed), so the index could be re-created from it. However, re-creating the index would take substantial time and resources, and Google Search would be unavailable for some of that time, so <a id="ref-id2327"></a><a id="ref-id2328"></a>the index is treated with the same care as the original data.
-->

一些衍生数据可以在技术上重新生成，但这样做会太昂贵，因此需要像原始数据一样对待。Google 搜索索引是一个实例：原始数据是可获得的（而且索引总是被刷新），因此该索引可以从中重新创建。然而，重新创建指数需要大量的时间和资源，Google 搜索在这段时间里将无法使用，因此<a id="ref-id2327"></a><a id="ref-id2328"></a> 指数与原始数据一样受到同样的处理。

<!-- English original
<a id="sec-10"></a>
-->

<a id="sec-10"></a>

<!-- English original
### Identifiable Versus Nonidentifiable Data
-->

### 可识别与不可识别的数据

<!-- English original
Identifiable <a id="ref-id2329"></a><a id="ref-id2330"></a>data is any data that can be linked back to a specific person, business, organization, or other entity. Nonidentifiable data is identifiable data that has been anonymized. Identifiable data typically has stricter legal requirements for how it is managed than nonidentifiable data. Anonymization is extremely hard to do correctly, and the obvious approaches of hashing identifiers or simply removing identifiers are insufficient. Hashed identifiers can still be linked across pieces of data, and data with identifiers removed can often be deanonymized by joining it with other data sources. The overarching guideline used inside Google is “A piece of data must be generalized across multiple data subjects to be considered anonymous.” Google provides a public [guide](https://oreil.ly/55VLg) to data anonymization.
-->

可识别 <a id="ref-id2329"></a> <a id="ref-id2330"></a> 数据是指任何可以与特定的人，企业，组织或其他实体链接到的数据。不可识别数据是可识别的匿名数据。与不可识别数据相比，可识别数据通常对如何管理它有更严格的法律要求。匿名极难正确进行，散列识别器或简单地删除识别器的明显方法不足。散装识别器仍可连接到多个数据块之间，带有已删除识别器的数据往往可以通过与其他数据源的结合来解说匿名。Google 内部使用的总准则是“必须把一个数据泛指多个数据主体，以被视为匿名。” Google 提供数据匿名化的公开[指南](https://oreil.ly/55VLg)。

<!-- English original
<a id="sec-11"></a>
-->

<a id="sec-11"></a>

<!-- English original
### High-Value Personal Data
-->

### 高价值个人数据

<!-- English original
Some personal data <a id="ref-datman_datcls_hvpd"></a><a id="ref-datcls_hvpd"></a>is intrinsically more valuable to the user than other personal data. Common examples include:

- Passwords, private keys, and passphrases
- Date of birth, home address, and government identifiers (Social Security number, taxpayer identification number, etc.)
- Sensitive personal information such as ethnicity, sexual orientation, religious affiliation, and gender
-->

一些个人数据<a id="ref-datman_datcls_hvpd"></a> <a id="ref-datcls_hvpd"></a>在本质上比其他个人数据更能为用户所珍贵。常见的例子包括：

- 密码、私钥和密码句
- 出生日期、住址和政府识别标志（社会保障号码、纳税人识别号码等）
- 敏感个人信息，如种族、性取向、宗教信仰和性别

<!-- English original
Before collecting high-value personal information, ask yourself whether you absolutely require it. Do you have a clear justification for gathering sensitive user data? Imagine if this data were stolen, leaked, or sold. How would you explain to your users your decision to collect it and the storage architecture you store it in? More importantly, how would you explain it to your legal counsel? Data breaches are unfortunately common and expensive.<sup><a id="ref-id2331-marker"></a>[1](#ref-id2331)</sup>
-->

在收集高价值的个人信息之前，请询问您是否绝对需要这些信息。您是否有收集敏感用户数据的明确理由？想象一下，如果这些数据被窃取，泄露，或出售。您如何向用户解释您是否决定收集它和存储它的结构？更重要的是，你如何向你的法律顾问解释？数据被破坏不幸是常见的，而且费用高昂。 <sup><a id="ref-id2331-marker"></a>[1](#ref-id2331)</sup>

<!-- English original
If you have convinced yourself there is a good reason to obtain and store this information, you should seek legal advice to understand the legal requirements around managing the data. Some companies have dedicated privacy specialists. If yours does, consult them for a privacy review. The business value of having this information might not justify the business or legal risk.
-->

如果您确信自己有获得和储存这些信息的正当理由，您应当寻求法律咨询，以了解管理数据的法律要求。一些公司有专门的隐私专家。如果你有的话请咨询他们进行隐私审查拥有这种信息的商业价值可能不足以证明商业或法律风险是合理的。

<!-- English original
If your company already has sensitive or high-value data, be sure to request a legal review before applying it to a new use case. Consider whether the risks to the business and the users are justified by the benefits, whether the users agreed to this use of their information, and whether the processing you do meets the required <a id="ref-id2332"></a><a id="ref-id2333"></a>standards.
-->

如果您的公司已经掌握了敏感或高值的数据，请在对新使用案件应用之前，先要求进行法律审查。考虑企业和用户的风险是否以收益为理由，用户是否同意使用他们的信息，以及您确实的处理是否符合所要求的<a id="ref-id2332"></a><a id="ref-id2333"></a>标准。

<!-- English original
Here be dragons—be very wary of poking them.
-->

龙在这里，非常小心地戳它们。

<!-- English original
<a id="sec-12"></a>
-->

<a id="sec-12"></a>

<!-- English original
## The Hierarchy of Data Needs
-->

## 数据需求的层次

<!-- English original
Now that you’ve thought <a id="ref-id2334"></a>about legal and ethical considerations and classified your data, you’re ready to manage that data.
-->

已经考虑过<a id="ref-id2334"></a>法律和伦理因素，并且将数据分类，

<!-- English original
The motto of the Google Storage team is “You, and only you, can always read your data.” There’s a lot to unpack in this pithy statement. Briefly:

- “You, and only you” is the <a id="ref-id2335"></a>data security aspect (see [“Data Security”](#ref-ch16_data_security)). Your data must be accessible only to you and those you explicitly share it with.
- “…can always read your data” covers two aspects: <a id="ref-datint"></a>data integrity (see [“Data Integrity”](#ref-ch16_data_integrity)) and data availability (see [“Data Availability”](#ref-ch16_data_availability)). Your data must not be corrupted in any way; it must be returned to you exactly as it was written. Your data must also be available to you when you try to access it.
-->

Google 存储团队的座右铭是“只有你才能永远读取你的数据 ”。这份细微的语句中有许多东西需要解开。简而言之：

- “你，只有你”是<a id="ref-id2335"></a>数据安全方面（见[“数据安全”](#ref-ch16_data_security)）。您的数据必须只提供给您和您明确分享的用户。
- “......始终可以读取你的数据”包括两个方面：<a id="ref-datint"></a>数据完整性（见[“数据完整性”](#ref-ch16_data_integrity)）和数据可用性（见[“数据可用性”](#ref-ch16_data_availability)）。您的数据绝不能以任何方式被损坏； 它必须完全按照它写成的原样归还给您。您的数据也必须在您尝试访问时被提供。

<!-- English original
Although the motto doesn’t directly cover data efficiency (see [“Data Efficiency”](#ref-ch16_data_efficiency)), Google’s storage products ensure that you can access your data at a reasonable cost, because high access costs prevent actual usage.
-->

虽然格言并不直接涵盖数据效率（见[“数据效率”](#ref-ch16_data_efficiency)），但 Google 的存储产品确保您可以以合理的成本访问您的数据，因为高访问成本阻碍了实际使用。

<!-- English original
These four elements form the hierarchy of data needs, modeled on [Maslow’s famous hierarchy of needs](https://oreil.ly/l3QI9) ([Figure 16-2](#ref-ch16_fig02)).
-->

这四个要素构成数据需求的层次，模型基于[Maslow 著名的需求等级](https://oreil.ly/l3QI9) （[图 16-2](#ref-ch16_fig02)）。

<!-- English original
<a id="ref-ch16_fig02"></a>
![Diagram illustrating the Hierarchy of Data Needs with four levels: Data Integrity, Data Security, Data Availability, and Data Efficiency.](assets/sre2_1602.png)
-->

<a id="ref-ch16_fig02"></a>
![图表说明数据需求等级分四个级别：数据完整性，数据安全，数据可用性，和数据效率。](assets/sre2_1602.png)

<!-- English original
**Figure 16-2. The hierarchy of data needs**
-->

**图 16-2. 数据需求等级**

<!-- English original
<a id="ref-ch16_data_integrity"></a>
-->

<a id="ref-ch16_data_integrity"></a>

<!-- English original
<a id="sec-13"></a>
-->

<a id="sec-13"></a>

<!-- English original
### Data Integrity
-->

### 数据完整性

<!-- English original
The first layer in our pyramid is data integrity: the fundamental guarantee that retrieved information matches exactly what was originally written, ensuring that data is neither corrupted nor lost over time. Often summarized by the principle “what you read is what you wrote,” it serves as a critical measure of the accuracy and accessibility of the data stores used to provide a service. To maintain this standard, a robust data management strategy must coordinate several distinct technical mechanisms:

- Data resiliency through storage redundancy and fault tolerance to survive hardware failures
- Checksumming to proactively detect silent data corruption (SDC)
- Appropriate implementation choices such as append-only logs and multiversion concurrency control (MVCC) to minimize the risk of corruption
- Validation processes to identify and repair logical inconsistencies
-->

我们金字塔中的第一个层面是数据完整性：检索到的信息与最初的文字完全匹配，确保数据不会随着时间的推移而腐烂或丢失的基本保证。通常由“你所读的是你所写的”原则加以概括，它作为衡量用于提供服务的数据储存的准确性和可访问性的重要尺度。为了维持这一标准，强有力的数据管理战略必须协调若干不同的技术机制：

- 通过存储冗余和故障容积来维持硬件故障的数据恢复能力
- 检查以主动发现无声数据腐败 （SDC）
- 适当的实施选择，如仅附加日志和多转换货币控制（MVCC），以尽量减少腐败风险
- 鉴定和修复逻辑不一致的验证程序

<!-- English original
Together, these interconnected components ensure that user data remains trustworthy and consistent <a id="ref-id2336"></a>throughout its lifecycle.
-->

这些相互关联的组件共同确保用户数据在整个生命周期内始终可信和一致<a id="ref-id2336"></a>。

<!-- English original
<a id="sec-14"></a>
-->

<a id="sec-14"></a>

<!-- English original
#### Data resiliency
-->

#### 数据韧性

<!-- English original
Data must be stored<a id="ref-id2337"></a> in a way that is resilient to hardware and software failures. This requires redundancy across failure domains, including multiple disks or SSDs, servers, and racks. However, this still leaves your data in a single region, making it vulnerable to a regional failure. It is [highly recommended](https://oreil.ly/uzQly) that you keep copies of your data in multiple regions (while respecting legal and regulatory requirements) to protect against the unavailability or loss of an entire region. Replication policies (see [“Replication”](#ref-ch16_replication)) should be chosen carefully to balance resilience against costs.
-->

数据必须存储 <a id="ref-id2337"></a> ，以适应硬件和软件故障的方式存储。这需要跨故障域的冗余，包括多个磁盘或 SSDs，服务器，和架子。然而，这仍然使你的数据留在一个单一的区域，使其易受到区域失败的影响。[高度建议](https://oreil.ly/uzQly) 您保留了多个区域的数据副本（同时尊重法律法规要求），以防止整个区域的缺失或丢失。应谨慎选择复制政策（见[“复制”](#ref-ch16_replication)），以平衡韧性与成本。

<!-- English original
<a id="sec-15"></a>
-->

<a id="sec-15"></a>

<!-- English original
#### Consistency checks
-->

#### 一致性检查

<!-- English original
Internal consistency <a id="ref-id2338"></a>checks can prevent bad data from being written. SQL databases provide foreign key constraints to enforce referential integrity, `UNIQUE` constraints to prevent duplicates, and `CHECK` constraints to prevent invalid values from being written to a row. These are a valuable defense against application-level bugs that might result in storing bad data, although the application must be written to handle the errors returned by the database. Other types of higher-level storage systems may offer similar protections.
-->

内部一致性<a id="ref-id2338"></a>检查可以防止错误的数据被写入。SQL 数据库提供外国关键限制，以强制实施特惠完整性，`UNIQUE`限制防止重复，`CHECK`限制防止无效值被写入一行。这些是防止应用程序级别错误的宝贵防御手段，这些错误可能导致存储不良数据，尽管必须写出应用程序来处理数据库返回的错误。其他类型的更高层次的存储系统可能提供类似的保护。

<!-- English original
<a id="ref-ch16_checksums"></a>
-->

<a id="ref-ch16_checksums"></a>

<!-- English original
<a id="sec-16"></a>
-->

<a id="sec-16"></a>

<!-- English original
#### Checksums
-->

#### 校验和

<!-- English original
To protect against data <a id="ref-datint_chksms"></a><a id="ref-chksms"></a>integrity failures, Google uses checksums at multiple layers: the application layer, every storage layer underneath, and the RPC layers in between to cover data in flight. Calculating and verifying all those checksums is expensive, but it’s how we identify when data is corrupted.
-->

为了防止数据<a id="ref-datint_chksms"></a> <a id="ref-chksms"></a>完整性故障，Google 在多层使用验收和：应用层，下面的每个存储层，以及 RPC 层之间，以覆盖飞行中的数据。计算和核实所有这些校验和是昂贵的，但正是我们如何确定数据何时被破坏。

<!-- English original
Silent data corruption (SDC)<a id="ref-id2339"></a><a id="ref-id2340"></a> is a problem at scale: hardware failures can cause bit-flips in RAM or incorrect calculations on CPUs, corrupting data. Although these hardware failures are rare, at a large enough scale they will happen. It’s essential that SDC be detected as soon as possible to give the best chance of remediation. If an RPC can fail because SDC is detected, there’s a chance that the sender can retry the operation; however, if SDC is detected hours or days later, the data is far more likely to be unrecoverable.

> <a id="ref-ch16_case_study_file_corrupted_during_replication"></a>
>
> **Case Study: File Corrupted During Replication**
>
> Why do we have so many <a id="ref-fc_cs"></a><a id="ref-chksms_cs"></a>checksums? Because of collisions and the fact that corruption can happen in the CPU or RAM of any machine that’s processing the data, or on the network while it’s in transit. If checksums were computed and checked only by the last server in the chain, and data was corrupted before reaching that server, then the server would calculate the checksum of corrupted data.
>
> Once upon a time, an internal user opened a help request for the SREs managing the Google File System (GFS). The user reported that for a single file, approximately one read in three would fail to pass their application-level checksums. This had the hallmarks of a single corrupt chunk, so the SRE handling the help request computed checksums for the three chunk copies. (Data corruption is an acceptable reason to touch user data, and the SRE can perform such a check without looking at the raw data.) They deleted the chunk that was different and let GFS notice that a chunk was missing and re-replicate it.
>
> However, the client reported that the problem was still occurring, and when the SRE again compared the checksums of the three chunks, they found that one of them was once again different, despite being copied from a good server. No other problems were reported for that machine: it was serving other chunks correctly and running multiple services correctly. They engaged onsite hardware operations, who swapped out the RAM and CPUs on the destination server, the RAM and CPUs on the source servers, and the network switches between the servers—but the chunk was still corrupted when transferred to the destination server.
>
> Finally, they replaced the Cat5 cable between the destination server and the switch, and the chunk was transferred correctly. It turned out that the network cable was corrupting the data in transit in a way that passed the TCP-, RPC-, and GFS-layer checksums but was finally detected by the application-layer checksums. This illustrates why we have so many layers of checksums: at a large enough scale, one-in-a-trillion events will eventually happen. This rare event helped to create a company-wide culture of verifying<a id="ref-id2341"></a><a id="ref-id2342"></a> data.
-->

静态数据腐败 （SDC） <a id="ref-id2339"></a> <a id="ref-id2340"></a>是一个规模的问题：硬件故障可能导致 RAM 中的位点-flip，或者在 CPUs 上不正确的计算，腐蚀数据。虽然这些硬件故障是罕见的，但规模足够大，它们就会发生。尽快检测 SDC 以提供最佳补救机会至关重要。如果一个 RPC 可以因为 SDC 被检测到而失败，那么发送者有可能重新测试操作；然而，如果 SDC 在数小时或数天后被检测到，数据就更可能无法恢复。

> <a id="ref-ch16_case_study_file_corrupted_during_replication"></a>
>
> **案例研究：复制期间文件被损坏**
>
> 为什么我们有这么多<a id="ref-fc_cs"></a><a id="ref-chksms_cs"></a> 校验和？以及任何处理数据机器的 CPU 或 RAM 或网络在中转时的腐败。如果校验和只由链条中最后一个服务器计算和检查，并且数据在到达该服务器之前已经损坏，那么服务器会计算被损坏数据的校验和。
>
> 从前，一个内部用户打开了帮助请求 SRE 管理 Google 文件系统（GFS）。用户报告说，对于一个单一文件，大约三分之一的读数将无法通过应用程序一级的校验和。这有一个腐败块的标志，因此处理帮助请求的 SRE 对三个块副本计算校验和。（数据腐败是触摸用户数据的一个可接受的原因，SRE 可以不查看原始数据就进行这样的检查。） 他们删除了不同的块，并让 GFS 注意一个块缺失并重现它。
>
> 然而，客户端报告说问题仍然存在，当 SRE 再次比较三块的校验和时，他们发现其中之一再次不同，尽管是从一个好的服务器复制的。该机器没有报告其他问题：它正确服务于其他块，并正确运行多种服务。他们从事现场硬件操作，他们将目标服务器上的 RAM 和 CPUs，源服务器上的 RAM 和 CPUs，以及服务器间的网络交换器交换器交换出去——但当转移到目标服务器时，块仍然腐败。
>
> 最后，他们取代了目的地服务器和开关之间的 Cat5 电缆，块被正确转移。原来，网络电缆在中转中以通过 TCP -，RPC -，GFS-层验收和的方式腐蚀数据，但最终被应用层验收和检测到。这说明为什么我们有这么多层的校验和：在足够大的规模上，一连串的事件最终会发生。这一罕见的事件有助于形成全公司验证<a id="ref-id2341"></a><a id="ref-id2342"></a>数据的文化。

<!-- English original
[Bigtable](https://oreil.ly/CO1nc) is one of Google’s largest infrastructure services, so it has invested significantly in SDC prevention and detection, with checksums being the primary technique. This extensive use of checksumming has reduced the rate of SDC in Bigtable to roughly one minor event (e.g., a single unrecoverable file affecting a small number of tablets) per year. We have a data recovery policy (see [“Creating a Data Recovery Policy”](#ref-ch16_data_recovery_policy)) and data recovery <a id="ref-id2343"></a><a id="ref-id2344"></a>tooling for use in those events.
-->

[大小变化](https://oreil.ly/CO1nc)是 Google 最大的基础设施服务之一，因此它在 SDC 预防和检测方面投入了大量资金，其中检查和分数是主要技术。这种广泛使用检查弹劾的做法，将 Bigtable SDC 的速率降低到每年大约一个小事件（例如，一个影响少量片片的单一不可回收的文件）。我们有一个数据回收政策（见[“制定数据回收政策”](#ref-ch16_data_recovery_policy)）和数据回收<a id="ref-id2343"></a><a id="ref-id2344"></a>，用于这些事件的工具。

<!-- English original
<a id="sec-17"></a>
-->

<a id="sec-17"></a>

<!-- English original
#### Application-level verification
-->

#### 应用层验证

<!-- English original
Application-level verification <a id="ref-datint_applvlverif"></a><a id="ref-verfi_datint"></a>is very helpful in detecting application-level bugs that cause inconsistent data to be stored. Inconsistencies can be introduced in multiple ways. Here is a partial list to <a id="ref-id2345"></a>consider:

- Having two sources of truth for one piece of data that needs to stay in sync, where neither can be derived from the other
- Data that has been denormalized for performance reasons
- Race conditions between processes operating independently on the same data
- Updates across multiple data sources that cannot be wrapped in a single transaction
- A task crashing part way through an update
- Decisions made based on updates that haven’t completely replicated
-->

应用程序级验证<a id="ref-datint_applvlverif"></a> <a id="ref-verfi_datint"></a>非常有助于检测导致数据存储不一致的应用程序级错误。不一致可以多种方式引入。本文为部分列表，<a id="ref-id2345"></a>考虑：

- 拥有一个数据的两个真相来源，需要保持同步，其中两个数据都无法从另一个数据中获取
- 因业绩原因非正常化的数据
- 在同一数据上独立运行的进程之间的种族条件
- 跨越多个数据源但无法包在一个交易中更新
- 任务通过更新部分崩溃
- 以更新数据为基础做出的决定，

<!-- English original
Sometimes these inconsistencies and the resulting reconciliations are expected because of an engineering trade-off—e.g., queueing updates for later actuation rather than blocking on applying the full update when the user requests it. We distinguish between *reconciliations* and *repairs* to differentiate expected inconsistencies from unexpected inconsistencies. Expected inconsistencies are part of the system design, whereas unexpected inconsistencies are <a id="ref-id2346"></a>bugs that should be fixed.
-->

有时，由于工程上的权衡，这些不一致之处和由此而来的调节是预期的——例如，排队更新以便以后启动，而不是在用户要求时阻止应用全部更新。我们区分*调节*和*维修*，以区分预期的不一致和意想不到的不一致。预期不一致是系统设计的一部分，而意外不一致是<a id="ref-id2346"></a>应该固定的 bugs。

<!-- English original
Ideally, the repair process for unexpected inconsistencies should capture enough debugging information to enable application developers to debug, reproduce, and fix the bug. Silently repairing unexpected inconsistencies can hide bugs for a long time, and sometimes the inconsistencies can build up to the point where they can’t be repaired. Repair operations should be logged and monitored with alerts that fire when the number of repairs exceeds a certain threshold, which is decided by the business. In some cases, that threshold is one because any repair indicates a serious problem. In others a low background level of repairs may be acceptable, with an alert triggered if the number increases, indicating that a new bug may have been introduced.
-->

最理想的情况是，对意外不一致的修复过程应该捕捉到足够的调试信息，以便应用程序开发者能够调试，复制，并修复错误。沉默修复意外的不一致现象可以隐藏很久，有时不一致现象会积聚到无法修复的地步。修理作业应当记录并用告警，修理次数超过一定阈值时的火力监控，由企业决定。在某些情况下，这一门槛值是一个，因为任何修理都表明存在严重问题。在另一些情况下，低背景的修复水平可能是可以接受的，如果数字增加，则触发告警，表明可能引入了新的错误。

<!-- English original
Consider Google Play’s architecture for handling user migrations between family groups. Because cross-group migration is a rare change that impacts multiple downstream services, the platform records the change and applies it asynchronously rather than executing it synchronously. If a single dependency update fails, the next run of the reconciliation pipeline automatically catches and applies the missed state change. The transient delay is an acceptable, well-monitored engineering trade-off that minimizes overall<a id="ref-id2347"></a><a id="ref-id2348"></a> system blast radius.
-->

考虑 Google Play 处理家庭群体之间用户迁移的架构。由于跨组迁移是一种罕见的改变，它影响多个下游服务，所以平台记录了变化，并同步应用，而不是同步执行。如果一次依赖性更新失败，下一次调节管道会自动捕获并应用错失状态变化。瞬间延迟是一种可接受的，监控良好的工程权衡，可以将整体<a id="ref-id2347"></a><a id="ref-id2348"></a>系统影响范围降到最小。

<!-- English original
<a id="ref-ch16_data_security"></a>
-->

<a id="ref-ch16_data_security"></a>

<!-- English original
<a id="sec-18"></a>
-->

<a id="sec-18"></a>

<!-- English original
### Data Security
-->

### 数据安全性

<!-- English original
As [Figure 16-2](#ref-ch16_fig02) shows, the next<a id="ref-id2349"></a> layer of the pyramid is data security. Like data integrity, it is a foundational concern. Users care deeply about their data not being accessible to people or processes that they haven’t agreed can access it. (See [Cisco’s 2024 Consumer Privacy Survey](https://oreil.ly/vZPVA), where 75% of respondents said “I will not purchase from organizations I don’t trust with my data.”). This includes staff in the company providing the service to users, and staff at the underlying infrastructure providers used by the company. Every effort should be made to reduce and limit access to user data. Where exceptional access to data is essential—e.g., to debug a server that crashes when it tries to load data—the access granted should be as limited as possible (for example, access to a single account rather than all accounts, and only for the time required for the investigation). All exceptional accesses should be logged for future analysis, ideally to a system that is not under the control of the person who is accessing the user data, and without a way to skip this logging.
-->

如[图 16-2](#ref-ch16_fig02)所示，金字塔的下一层<a id="ref-id2349"></a>层是数据安全。与数据完整性一样，这是一个基本关切。用户深为担心自己数据无法被他们不同意的人或进程访问。（见[思科 2024 年消费者隐私调查](https://oreil.ly/vZPVA)，75%的受访者表示，“我不会向组织购买我不信任的数据 ”。）这包括公司为用户提供服务的工作人员和公司使用的基本基础设施供应商的工作人员。应尽一切努力减少和限制用户数据的获取。如果例外地访问数据是必要的——例如，调试在试图加载数据时崩溃的服务器——所允许的访问应尽可能受到限制（例如，访问单一账户而不是所有账户，并且只限调查所需的时间）。所有特殊访问应记录下来，以便将来进行分析，最好是输入一个不受用户数据访问者控制、而且没有办法跳过这种记录的系统。

<!-- English original
<a id="sec-19"></a>
-->

<a id="sec-19"></a>

<!-- English original
#### Data access
-->

#### 数据访问

<!-- English original
For each type of <a id="ref-datsec_datacc"></a>data you store, you should ask who can access that data and for how long. The core security principle governing access is the <a id="ref-id2350"></a><a id="ref-id2351"></a>principle of least access (PoLA), granting each user, service, and system the minimum necessary privileges to access the minimum data required. If you are storing your data in a cloud provider, customer-managed encryption keys allow you to ensure that your cloud provider can’t access your data. If you want to protect your data from a single entity attempting malicious actions (or just plain old human error), you can implement multiparty approval so that a second pair of eyes verifies that the operation won’t result in unwanted consequences. Different data or operations can have different requirements; for example, people’s names might be widely accessible but addresses kept tightly restricted.
-->

对于每种类型的<a id="ref-datsec_datacc"></a>您存储的数据，您应该询问谁可以访问这些数据，以及需要多长时间。规范访问的核心安全原则是<a id="ref-id2350"></a><a id="ref-id2351"></a>最小访问（PoLA）原则，赋予每个用户，服务和系统获取所需最低数据的最低必要特权。如果您将数据存储在云端提供者，客户管理的加密密钥可以确保您的云端提供者无法访问您的数据。想要保护数据免受一个实体试图恶意行动（或仅仅是普通的人类错误）的伤害，您可以执行多方批准，以便第二双眼睛可以验证操作不会造成不想要的后果。不同的数据或操作可能有不同的要求；例如，人们的名字可能可以广泛获得，但地址受到严格限制。

<!-- English original
You might have seen data classifications such as *confidential*, *internal-only*, *public*, *PII*, etc. You wouldn’t want your company’s website to be displaying data that is internal-only, and you might not want confidential information being shared across divisions for legal reasons. Classifying your data and putting in place rules for data access is important to ensure the data you intend to share is not being shared on an unintended platform or<a id="ref-id2352"></a> with unintended parties.
-->

你可能已经看到数据分类，如*机密资料*，*仅内部*，*公开*，*PII*等。也不愿因为法律原因让各分部分享机密资讯。分类和制定数据访问规则对于确保无意的平台或<a id="ref-id2352"></a>上与无意的当事方共享你打算共享的数据至关重要。

<!-- English original
<a id="sec-20"></a>
-->

<a id="sec-20"></a>

<!-- English original
#### Test data
-->

#### 测试数据

<!-- English original
Engineers need <a id="ref-id2353"></a><a id="ref-id2354"></a>data to test with, and the easiest option is often to test with production data. People generally start testing with production data because their live dataset is small and easily managed. In a fast-paced startup, they may believe there isn’t time to create test data and keep it up to date. While this is understandable, it’s not acceptable or sustainable in the long term: at some point, significant effort needs to be invested in creating test data and test environments.<sup><a id="ref-id2355-marker"></a>[2](#ref-id2355)</sup> In addition, cultural expectations must be set to maintain the test data through changes and to create new test data as an essential part of building new features. Otherwise, engineers retain far too much access to user data, and you’re only one bug away from accidentally running `delete from ...`. There are, sadly, many examples of data loss caused by an engineer mistakenly running test code or commands against production.
-->

工程师需要<a id="ref-id2353"></a><a id="ref-id2354"></a>数据来测试，最简单的选择是经常用生产数据进行测试。人们一般会开始用生产数据进行测试，因为他们的活数据集很小，管理起来容易。以快速启动方式，他们可能认为现在没有时间创建测试数据并更新数据。虽然这可以理解，但从长远来看却是不可接受的或无法持续：在某个时候，需要投入大量精力来创造测试数据和测试环境。<sup><a id="ref-id2355-marker"></a>[2](#ref-id2355)</sup> 此外，文化期望必须设定通过变化来维持测试数据，并创造新的测试数据，作为构建新特征的重要部分。否则，工程师们会保留太多的用户数据，你只是一个错误，与意外运行无关`delete from ...`。可悲的是，有许多例子表明，由于工程师错误地运行测试代码或命令而导致数据丢失。

<!-- English original
At Google, data is managed by dedicated Storage and Database teams. These teams have entirely separate test instances, frequently called “crash” instances (which gives you an idea of the stability and reliability to be expected from them), for engineers to experiment with. No important data is stored there. In the worst case, an instance can be turned down and re-created from scratch if necessary without any impact on user data, and most crash cells are wiped periodically. Most Storage and Database systems also provide shared sandbox-style instances for users to experiment with. The naming is deliberately very different from standard production instances so that users won’t get confused.
-->

at Google，数据由专门的存储和数据库团队管理。这些团队有完全独立的测试实例，经常被称为“崩溃”实例（这让你了解预期从中得到的稳定性和可靠性），供工程师进行实验。此处没有重要数据存储。在最坏的情况下，一个实例可以被拒绝，必要时从零开始重新创建，而不会对用户数据造成任何影响，大多数崩溃单元格会定期擦除。大多数存储和数据库系统也提供共享沙盒式实例供用户实验。命名与标准制作方式有意有很大不同，

<!-- English original
<a id="ref-ch16_data_availability"></a>
-->

<a id="ref-ch16_data_availability"></a>

<!-- English original
<a id="sec-21"></a>
-->

<a id="sec-21"></a>

<!-- English original
### Data Availability
-->

### 数据可用性

<!-- English original
Once we have<a id="ref-datman_dataval"></a> ensured our data’s integrity and secured it, we can move on to the third layer of the pyramid. Users expect their data to be available when they want to access it. Availability is the guarantee that a user can access their data whenever they need it, defined by specific uptime and latency SLOs that are tailored to the business’s core workflows. From an SRE perspective, achieving high availability requires a combination of replication, capacity provisioning, and maintenance—this ensures that the user experience won’t suffer from severe latency degradation during operational downtime.
-->

一旦我们<a id="ref-datman_dataval"></a>确保了数据的完整性并保障了数据的安全，我们就可以继续进入金字塔的第三层。用户期望在想要访问时可以获取他们的数据。可用性是用户随时可以访问其需要的数据的保证，由特定运行时间和延迟 SLO 定义，这些数据是适合企业核心工作流程的。从 SRE 的角度来看，实现高可用性需要复制、提供能力和维护相结合，这确保用户的经验不会在运行期间遭受严重的延迟退化停机时间。

<!-- English original
You might not know how the data you’re storing is being used. For example, data in Google Cloud Storage might be archives that are rarely accessed or static content used in a high-traffic website. Frequency of access is a poor proxy for estimating the impact of unavailability, and you can no doubt easily imagine scenarios where unavailability of a rarely accessed piece of data is very impactful. So, for each customer and each data classification, you must determine your latency and availability requirements.
-->

可能你不知道你所储存的数据是如何被使用的。例如，Google Cloud 存储中的数据可能是在高流量网站上很少访问或使用静态内容的档案。访问频率是估算无法获取影响的差的代词，你无疑可以很容易地想象，在无法获取很少获得的数据的情况下，会产生非常大的影响。所以，对于每个客户和每个数据分类，你必须确定自己的延迟和可用性要求。

<!-- English original
Different companies need different availability for their core workflows. Financial firms generally prioritize consistency because transactions must always be recorded in the correct order: losing a withdrawal or a deposit would result in regulatory problems and customers switching banks. Ecommerce prioritizes availability and latency because if a storefront isn’t up, a user can’t buy your product and might purchase from a competitor, causing you to lose revenue.
-->

不同的公司需要不同的可用性 来完成它们的核心工作流程。金融公司一般优先处理一致性问题，因为交易必须始终按正确的顺序记录：失去提款或存款将造成监管问题，客户将银行换乘。电子商务优先可用性和延迟，因为如果商店前期没有上架，用户无法购买你的产品，可能从竞争对手那里购买，导致你失去收入。

<!-- English original
Latency requirements <a id="ref-id2356"></a>vary greatly between workloads, and different workflows within a company may have very different needs. If you are running a cron job that needs to finish processing analytical data into a daily report for your finance desk, you can potentially tolerate latency on the order of hours. However, a user-facing system such as a payment processor requires subsecond latencies so that customers can make purchases.<sup><a id="ref-id2357-marker"></a>[3](#ref-id2357)</sup> Architectural strategies such as caching and geographic redundancy can reduce overall load and network costs, and they should be considered when planning where to store your data. Because user-facing transactions must be highly performant, they must be rigorously tested and monitored to ensure they remain fast. From an application or user’s perspective, a request timing out is equivalent to the data being unavailable for a short period, so it’s important to consider latency while considering availability.
-->

延迟要求 <a id="ref-id2356"></a> 工作量之间差异很大，公司内部不同的工作流程可能有着非常不同的需要。如果你正在运行一个需要完成分析数据处理成每日报告的工作，你财务服务台，你可能会容忍延迟按小时顺序。然而，付款处理器等用户-facing 系统需要子秒延迟，这样客户就可以进行购买。 <sup><a id="ref-id2357-marker"></a>[3](#ref-id2357)</sup> 缓存和地域冗余等建筑策略可以降低整体负荷和网络成本，在计划将您的数据存放到哪里时应当考虑这些策略。由于用户交易必须表现良好，因此必须对其进行严格测试和监控，以确保保持快速。从应用程序或用户的角度来看，请求的出厂时间相当于数据短期内无法获取，因此在考虑可用性时必须考虑延迟。

<!-- English original
Multiple techniques can improve availability, including:

- Replication or redundancy to provide extra replicas to read from. A simple system design will statically assign jobs to different replicas. A more sophisticated system will dynamically load-balance across replicas.
- Provisioning so that peak usage doesn’t overload your storage system.
- Designing systems that allow replicas to support routine software or hardware maintenance without compromising data availability. You don’t want to take all the replicas of a piece of data offline at the same time.
-->

多种技术可以改进可用性，包括：

- 复制或冗余，以提供额外的复制件供阅读。简单的系统设计将静态地为不同的复制品分配任务。更先进的系统将动态地在复制品之间保持负载平衡。
- 提供这样可以避免峰值使用量超过存储系统。
- 设计系统，允许复制品支持常规软件或硬件维护而不损害数据可用性。也不愿同时将数据复制件全部下线。

<!-- English original
Once you know your data and business requirements, you can choose a storage solution based on that information. You need SLOs around both availability and latency; for <a id="ref-id2358"></a>more details, see [“SLOs”](#ref-ch16_slos).
-->

一旦你知道了自己的数据和业务要求，就可以根据这些信息选择存储解决方案。需要 SLO 左右可用性和延迟；关于<a id="ref-id2358"></a> 更多细节，见[“SLO”](#ref-ch16_slos)。

<!-- English original
<a id="ref-ch16_data_efficiency"></a>
-->

<a id="ref-ch16_data_efficiency"></a>

<!-- English original
<a id="sec-22"></a>
-->

<a id="sec-22"></a>

<!-- English original
### Data Efficiency
-->

### 数据效率

<!-- English original
We’ve covered the <a id="ref-datman_dateff"></a>first three layers of the hierarchy of data needs, and we’re at our last stop: data efficiency. If you stored your entire dataset on every machine in a region, and clients read from multiple sources for high availability and low latency, you’d have a high-performance and resilient storage system. It would, however, be prohibitively expensive, and write latency would increase with the number of machines. Throwing money at a storage system<a id="ref-strgsys_ftrs"></a> may seem like the easiest way to make it resilient and fast, but it’s unsustainable at scale. Part of your job is to efficiently store data while delivering resilience and performance, balancing speed, cost, and quality. This isn’t easy; it will involve interesting engineering work, including decisions about what hardware and software to purchase, and choosing the right trade-offs based on your specific needs.
-->

我们已覆盖了<a id="ref-datman_dateff"></a>的数据需求等级结构的前三层，我们处于最后一站：数据效率。用户从多个来源读取高可用性和低延迟，就会有高性能和弹性的存储系统。然而，这将会是令人望而却步的昂贵，写作延迟会随着机器数量的增加而增加。向储物系统扔钱<a id="ref-strgsys_ftrs"></a> 似乎是最容易使其恢复力和速度的，但规模上却无法持续。你工作的一部分是高效存储数据，同时提供韧性和性能，平衡速度，成本和质量。包括决定购买哪些硬件和软件，以及根据你的具体需要选择正确的权衡。

<!-- English original
<a id="sec-23"></a>
-->

<a id="sec-23"></a>

<!-- English original
#### Storage costs
-->

#### 存储成本

<!-- English original
There are multiple <a id="ref-id2359"></a>storage costs to consider when building or buying a storage system: the cost of storing data on HDDs or SSDs, the CPU and RAM required to serve that data and perform maintenance, and the network bandwidth required to copy or move data between regions. You will need to balance these costs against performance, which requires understanding your performance requirements and the options available to you. Storing hot data on SSDs and cold data on HDDs, using memory-based filesystems for temporary storage, and using ferroelectric RAM (FRAM) for writes to reduce latency are all techniques that have been used successfully.
-->

建设或购买存储系统时需要考虑多种<a id="ref-id2359"></a>存储成本：存储 HDDs 或 SSDs 的数据的成本，服务该数据并进行维护所需的 CPU 和 RAM，以及复制或移动数据在区域之间的网络带宽。您需要权衡这些费用与绩效，这需要了解您的绩效要求和您可用的选项。存储热数据在 SSDs 和冷数据在 HDDs 上，使用基于内存的文件系统进行临时存储，使用铁电 RAM（FRAM）进行写作以减少延迟都是成功使用的技术。

<!-- English original
<a id="sec-24"></a>
-->

<a id="sec-24"></a>

<!-- English original
#### Striping data across regions
-->

#### 跨区域数据条带化

<!-- English original
One large storage <a id="ref-id2360"></a>user inside Google has moved from replicating all data across multiple regions to implementing something akin to a redundant array of independent disks (RAID) configuration across regions. Each region stores a subset of the data, like a hard disk in a RAID array storing a subset of the data. The subsets are distributed such that the loss of any single region can be recovered from, like the loss of any single hard disk in a RAID array. Instead of storing two copies of the data (100% overhead), it stores half of the data in one region, half in a second region, and a code block equal in size to half the data in a third region (50% overhead), reducing storage costs by 25%. The data storage layer in each region is stored in [Colossus](https://oreil.ly/IpEhG), which similarly uses a RAID-like encoding across multiple machines.
-->

Google 内部一个大型存储<a id="ref-id2360"></a>用户已经从跨多个区域复制所有数据，到实施类似于跨区域冗余系列独立磁盘（RAID）配置的类似内容。每个区域存储一个数据子集，比如一个硬盘在一个 RAID 阵列中存储一个数据子集。子集分布到这样，任何单个区域的损失都可以从中恢复，就像一个 RAID 阵列中任何单个硬盘的损失一样。它不存储两份数据（100%的间接费用），而是将一半的数据储存在一个区域，一半储存在第二个区域，还有一个码块大小相当于第三个区域一半的数据（50%的间接费用），将存储费用减少 25%。每个区域的数据存储层存储在[连环画](https://oreil.ly/IpEhG)中，它同样使用像 RAID-一样的编码跨多个机器。

<!-- English original
Now that we have described the features a storage system needs to provide and guarantee, let’s look at the ways that storage systems can fail, and how we can prevent or mitigate those <a id="ref-id2361"></a><a id="ref-id2362"></a>failures.
-->

也让我们看看如何防止或减轻这些<a id="ref-id2361"></a><a id="ref-id2362"></a> 失败。

<!-- English original
<a id="sec-25"></a>
-->

<a id="sec-25"></a>

<!-- English original
## What Failure Scenarios Do You Need to Consider?
-->

## 需要考虑哪些故障场景？

<!-- English original
Users usually don’t forgive <a id="ref-id2363"></a>failures in data management. Companies are generally less forgiving than individuals and will often choose to find another supplier if failures happen too often or are severe enough. Failures result in bad press, loss of user trust, and loss of revenue—sometimes compensation must be paid if an SLA is breached.
-->

用户通常不会原谅<a id="ref-id2363"></a>数据管理失败。公司一般比个人更宽容，如果失败发生得太频繁或严重，往往会选择另找供应商。失败导致新闻不良、用户信任丧失和收入损失——有时如果出现 SLA 被违反就必须支付赔偿。

<!-- English original
Implementing backups without considering the failure scenarios you could be recovering from will result in incomplete coverage or unnecessary expense. Here is a necessarily incomplete list of scenarios to consider.
-->

实施备份而不考虑你可能从失败中恢复的情景，将导致覆盖不完整或不必要的开支。以下是一个必然不完整的情景清单。

<!-- English original
<a id="sec-26"></a>
-->

<a id="sec-26"></a>

<!-- English original
### Operator Error or Malicious Action
-->

### 操作人员失误或恶意操作

<!-- English original
Human operators, configuration <a id="ref-id2364"></a>management systems, and autonomous AI agents are all inherently error-prone and will make mistakes. It’s also possible for a human to deliberately and maliciously delete data. Your options for defending against this are:

- Configuring snapshots, backups, or both. When restoring from a snapshot or backup, any writes made between the last known good recovery point (which can be difficult to identify) and the time when the operator error or malicious action occurred will likely be lost. Snapshots share fate with the live data, so it’s possible that an event affecting the live data will affect the snapshots, too. Backups are separate copies of the data, so they are less likely to be affected.
- Minimizing human access to your data, particularly unilateral human access, to reduce the risk of operator error or malicious action.

> **Note**
>
> Snapshots and backups will be discussed in detail in [“Backups and Restores”](#ref-ch16_backups_and_restores). The quick summary is that a snapshot is a metadata-only operation adding extra references to the underlying data that pin the underlying data and prevent it being overwritten or garbage collected. In contrast, a backup is a fully separate copy of the underlying metadata and data.
-->

人机操作器，配置<a id="ref-id2364"></a>管理系统，以及自主 AI 智能体都本质上容易出错，并将犯错误。人类也可能故意恶意删除数据。你可选择为此辩护：

- 配置快照，备份，或两者兼有。在从快照或备份恢复时，在最后已知的好恢复点（可能难以识别）和操作员错误或恶意动作发生时间之间所做的任何写法都很可能丢失。即时数据也有可能影响即时数据。备份是数据的独立副本，因此受影响的可能性较小。
- 尽量减少人类获取您的数据，特别是单方面获取，以减少操作员错误或恶意行为的风险。

> **注意**
>
> 将在[“备份和恢复”](#ref-ch16_backups_and_restores)中详细讨论快照和备份。快速摘要是，快照是一种只用元数据操作，它增加了对基础数据的额外引用，这些基础数据将给基础数据钉上钉子，防止其被覆盖或被收集到垃圾。与此相反，备份是完全独立的元数据和基础数据副本。

<!-- English original
<a id="sec-27"></a>
-->

<a id="sec-27"></a>

<!-- English original
### Bad Data Written by Applications
-->

### 应用程序写入错误数据

<!-- English original
All software has bugs, so <a id="ref-id2365"></a>there is a risk that an application will write bad data. Your options for defending against this are:

- Configuring snapshots, transaction logs (so you can replay writes after fixing the bug), or backups
- Adding application-level checks to detect bad data (e.g., checksums to detect hardware corruption or invariant checks to detect bugs)
- Adding reconciliation pipelines to detect and fix bad data
-->

所有软件都有错误，所以<a id="ref-id2365"></a> 应用程序有可能写坏数据。你可选择为此辩护：

- 配置快照、交易日志（ 这样您可以在修复错误后重播） ，或备份
- 添加应用级别检查以检测不良数据（例如检测和检测硬件腐败或检测错误的不常态检查）
- 添加对账管道以检测和修复不良数据

<!-- English original
Note that replication does not mitigate this risk because it automatically propagates corrupt data to all replicas.
-->

请注意，复制不会减轻这种风险，因为它会自动向所有复制品传播腐败的数据。

<!-- English original
<a id="sec-28"></a>
-->

<a id="sec-28"></a>

<!-- English original
### Data Destroyed or Corrupted by a Storage System
-->

### 存储系统破坏或损坏数据

<!-- English original
It’s unlikely, but <a id="ref-id2366"></a>possible, that a bug in a storage system could destroy your data, either at rest or during writes (e.g., deleting a table or writing partial data). How often does hardware failure cause corruption? Research conducted on Facebook’s RocksDB key-value storage engine indicated that corruptions were introduced roughly once every three months for each 100 petabytes of data. In 40% of those cases, it was determined that the corruption had already propagated to other replicas.<sup><a id="ref-id2367-marker"></a>[4](#ref-id2367)</sup>
-->

可能不会，但<a id="ref-id2366"></a>可能，存储系统中的 bug 可以在休息或写作时销毁您的数据（例如删除表格或写部分数据）。硬件故障导致腐败的频率如何？Facebook 的 RocksDB 键值存储引擎的研究表明，每 100 个微字节的数据，大约每三个月就出现一次腐败。在 40%的案件中，经确定，腐败已经传播到其他复制品中。<sup><a id="ref-id2367-marker"></a>[4](#ref-id2367)</sup>

<!-- English original
Your options for defending against this are:

- Configuring snapshots, backups, or both. Snapshots share fate with the live data, so it’s possible that the bug affecting the live data will affect the snapshots too. Backups are separate copies of the data, so they are less likely to be affected.
- Writing to two or more storage systems in parallel. These should be in different failure domains (e.g., regions) to minimize shared fate for other failure scenarios.
-->

你可选择为此辩护：

- 配置快照，备份，或两者兼有。即时截图与直播数据共享命运，备份是数据的独立副本，因此受影响的可能性较小。
- 并行写入两个或多个存储系统。这些应位于不同的故障域（例如区域），以尽量减少其他失败情景的共同命运。

<!-- English original
<a id="sec-29"></a>
-->

<a id="sec-29"></a>

<!-- English original
### Data Unavailability or Loss Due to Hardware Failure
-->

### 硬件故障导致数据不可用或丢失

<!-- English original
Good data written by <a id="ref-datman_fsdef_hdf"></a>your application could be corrupted by hardware failure. This is typically only detected when the data is read back and fails validation (hence Google’s heavy use of checksumming, as discussed in [“Checksums”](#ref-ch16_checksums)). The failure of a critical combination of machines or disks will lead to data unavailability or permanent loss in a storage system, similar to losing multiple hard disks in a RAID array. Your options for defending against this are:

- Changing the encoding of your data to tolerate more failures—e.g., changing from RAID5 to RAID6, allowing for high durability with lower storage costs than replication. Note that this is not supported by all storage systems.
- Configuring backups. Snapshots are not effective because they share fate with the live data.
- Replicating your data. This will allow you to serve from a separate failure domain while the hardware is restored. However, it won’t protect you from data that was corrupted before it<a id="ref-id2368"></a> was replicated.
-->

<a id="ref-datman_fsdef_hdf"></a> 写好的数据您的应用程序可能因为硬件故障而损坏。通常只有在数据被读回和验证失败时才会检测到这种情况（因此 Google 大量使用检查，如[“支票”](#ref-ch16_checksums)所述）。机器或磁盘的关键组合的失败会导致数据无法获取或存储系统中永久丢失，类似于在一个 RAID 阵列中丢失多个硬盘。你可选择为此辩护：

- 更改您数据编码以容忍更多的失败——例如从 RAID5 改为 RAID6，允许高耐久性，存储成本比复制低。注意，并非所有存储系统都支持此操作。
- 配置备份。即时截图无效，因为它们与直播数据共享命运。
- 复制你的数据。这将允许您在硬件恢复时从单独的故障域服务。无法保护你免受在复制之前被破坏的数据<a id="ref-id2368"></a>。

<!-- English original
<a id="sec-30"></a>
-->

<a id="sec-30"></a>

<!-- English original
### Data Unavailability or Loss Due to Region Failure
-->

### 区域故障导致数据不可用或丢失

<!-- English original
In extreme cases, such <a id="ref-id2369"></a>as a datacenter fire, an entire region may be lost. Your options for defending against this type of failure scenario are:

- Configuring backups, though the destination must be in a different region or offline at a remote storage facility
- Replicating your data to another region
-->

在极端情况下，如<a id="ref-id2369"></a>作为数据中心火，整个区域可能都丢失。您针对这种失败情形的防御方案是：

- 配置备份，但目的地必须位于不同的区域，或离线到远程储存设施
- 复制数据到其它区域

<!-- English original
When considering the risk, design a geographic placement strategy to ensure your backups and replicas sit outside the primary location’s blast radius. Synchronously replicating a database adds latency to writes and transactions but provides strong guarantees against failure of one region. Replicating files or blobs is typically asynchronous and may take hours. There are additional storage, processing, and networking costs associated with replication that need to be balanced against the increased reliability, particularly for data with a high churn rate.
-->

考虑风险时，设计一个地理定位策略，以确保您的备份和复制品位于主点影响范围之外。同步复制一个数据库会增加延迟写作和交易，但能提供强烈的保证，防止一个区域的失败。复制文件或 blobs 一般是同步的，可能需要几个小时。与复制有关的储存、处理和联网费用增加，需要与可靠性的提高加以平衡，特别是对于高频率的数据。

<!-- English original
<a id="ref-ch16_slos"></a>
-->

<a id="ref-ch16_slos"></a>

<!-- English original
<a id="sec-31"></a>
-->

<a id="sec-31"></a>

<!-- English original
## SLOs
-->

## 服务等级目标

<!-- English original
For a detailed <a id="ref-slo_datman"></a><a id="ref-datman_slo"></a>treatment of SLOs in general, see [Chapter 8](08-Service-Level-Objectives.md#ref-ch08). This section discusses SLOs as they pertain specifically to data management.
-->

详 <a id="ref-slo_datman"></a> <a id="ref-datman_slo"></a> 一般 SLO 的处理，参见[第 8 章](08-service-level-objectives.md#ref-ch08)。本节讨论 SLO，因为它们具体涉及数据管理。

<!-- English original
When designing data storage systems, you must account for three core objectives:
-->

在设计数据存储系统时，必须顾及三个核心目标：

<!-- English original
**Recovery Point Objective (RPO)**
-->

**恢复点目标（RPO）**

<!-- English original
The maximum acceptable age of data when restoring from a backup
-->

从备份恢复时数据的最大可接受年龄

<!-- English original
**Restore Time Objective (RTO)**
-->

**恢复时间目标 （RTO）**

<!-- English original
The maximum acceptable time allowed to fully restore the data after a failure
-->

失败后允许完全恢复数据的最大可接受时间

<!-- English original
**Restore Window Objective (RWO)**
-->

**恢复窗口目标（RWO）**

<!-- English original
How far back in time you need to restore your data
-->

时间的多远，你需要恢复你的数据

<!-- English original
[Figure 16-3](#ref-ch16_fig03) shows where each of these is relevant in the backup plan.
-->

[图 16-3](#ref-ch16_fig03) 显示备份计划中每个都相关的位置。

<!-- English original
<a id="ref-ch16_fig03"></a>
![Diagram illustrating the roles of Restore Window Objective (RWO), Recovery Point Objective (RPO), and Restore Time Objective (RTO) in determining the backup plan's strategy, with stages from oldest retained backup to full restoration following an incident.](assets/sre2_1603.png)
-->

<a id="ref-ch16_fig03"></a>
![图表说明恢复窗口目标（RWO），恢复点目标（RPO），恢复时间目标（RTO）在确定备份计划策略中的作用，从保存时间最长的备份到事件发生后完全恢复的阶段。](assets/sre2_1603.png)

<!-- English original
**Figure 16-3. Where each objective is relevant in the backup plan**
-->

**图 16-3. 与备份计划相关的每个目标**

<!-- English original
You will build your SLOs on these objectives—for example, “backups for 99% of data sources are within RPO 99% of the time.” Don’t fall into the trap of evaluating the capabilities of your existing storage systems, then designing and implementing a backup plan that can meet RPO, RTO, and RWO targets that seem achievable based on your current constraints. Rather, your RPO, RTO, and RWO should be considered first, and these should drive the design of your backup strategy. In many cases, they <a id="ref-id2370"></a>would also drive the design and implementation of your storage strategy.
-->

将基于这些目标 SLO — — 比如，“99%的数据源的备份在 RPO 99%的时间以内。不要陷入评估你现有存储系统能力的陷阱，然后设计和实施一个备份计划，满足 RPO、RTO 和 RWO 个基于你目前制约因素看来可以实现的目标。相反，应该首先考虑你的 RPO，RTO，RWO，这些应该推动你的备份策略的设计。在许多情况下，他们<a id="ref-id2370"></a>也会推动你的存储策略的设计与实施。

<!-- English original
<a id="sec-32"></a>
-->

<a id="sec-32"></a>

<!-- English original
### Recovery Point Objective
-->

### 恢复点目标

<!-- English original
How recent must <a id="ref-id2371"></a><a id="ref-id2372"></a>your data be when restoring? Or, looking at it from another perspective, how much business or user data can you afford to lose? RPO defines the maximum amount of time between backups, and thus how much data you’re prepared to lose. For example, for secondary reporting systems that aggregate data from other sources, a 24-hour RPO might be perfectly valid. For a banking application, the target might be zero seconds because no amount of data loss is acceptable, even if that target is not 100% achievable.
-->

<a id="ref-id2371"></a> <a id="ref-id2372"></a> 您的数据在恢复时必须有多近？或者，从另一个角度来审视，你能够承受多少商业或用户数据的损失？RPO 定义了备份之间最大时间，从而定义了您准备损失多少数据。例如，对于汇总其他来源数据的二级报告系统，24 小时 RPO 可能是完全有效的。对于银行应用，目标可能是零秒，因为数据损失量是不可接受的，即使该目标不能 100%实现。

<!-- English original
Deciding on your RPO will determine how frequently you need to take backups, which will limit how long any single backup can take. Limiting the duration of each backup will constrain your choice of backup system and might place an upper limit on the amount of data you can store in a single instance. An upper bound on the size of instances may require you to shard your storage, which may in turn require substantial changes to your application. You can see why deciding on RPO as early as possible is essential—it has a significant impact on many other parts of your system and can greatly constrain your implementation choices.
-->

决定您的 RPO 将决定您需要多少次备份，这将限制任何单一备份所能花费的时间。限制每个备份的持续时间会限制您选择备份系统，并可能对您在单一实例中存储的数据数量设置上限。大小大小的上方会要求您压缩您的存储，而存储又需要您的应用程序进行实质性的修改。尽早决定 RPO 是关键所在——这对你系统的许多其他部分有重大影响，并可能大大限制你执行的选择。

<!-- English original
<a id="sec-33"></a>
-->

<a id="sec-33"></a>

<!-- English original
### Restore Time Objective
-->

### 恢复时间目标

<!-- English original
How quickly do <a id="ref-id2373"></a><a id="ref-rto_datmanslo"></a>you need to be able to restore your data? The upper bound on acceptable restore time determines your RTO. Note that RTO is a cumulative metric that includes time to detect, time to action, and time to restore. This is ultimately a business decision driven by business needs. Your target RTO will also constrain your implementation choices. For example, restoring from a backup might take a prohibitively long time, so you may need to use snapshots or a hot spare instead. Defining your RTO will help you provision hardware appropriately: you need enough spare capacity for a full restore within the RTO, and if you’re talking about restoring 100 terabytes of data, that’s a lot of read, write, and network bandwidth—do your systems have enough?
-->

<a id="ref-id2373"></a> <a id="ref-rto_datmanslo"></a> 您需要多快恢复数据？可接受的恢复时间的上方约束决定了您的 RTO。注意 RTO 是一个累积的度量，包括探测时间，行动时间，以及恢复时间。这最终是商业需求驱动的商业决策。目标 RTO 也会限制你的执行选择。例如，从备份中恢复可能需要很长的时间，所以你可能需要使用快照或热的备用件。定义您的 RTO 将帮助您提供合适的硬件：您需要足够的剩余能力来在 RTO 内实现完全的恢复，如果您在谈论恢复 100 兆字节的数据，那么您系统的读、写和网络带宽就足够了吗？

<!-- English original
Snapshots are inherently faster to restore than backups because they require only metadata changes rather than data changes, but be aware of the shared fate aspect of snapshots: if the failure mode affects both live data and the snapshot you want to restore from, your snapshot isn’t a complete restore option. In a situation like that, you might be able to combine a snapshot restore for the vast majority of data with a targeted backup restore for the data that’s damaged in the snapshot. However, you will need to verify that it’s possible to identify the corrupted or lost data sufficiently well, that your backup system supports restoring a subset of a backup, and that restoring a subset of a backup will consistently run substantially faster than a full restore. There are a few reasons why this might not be the case, including:
-->

快照的恢复本能比备份快，因为它们只需要元数据变化而不是数据变化，但要意识到快照的共享命运方面：如果失败模式既影响活数据，也影响您想要恢复的快照，在这样的情况下，你也许可以把绝大多数数据的快照恢复和快照中损坏的数据的定向备份恢复结合起来。然而，你需要核实，能够很好地识别被腐蚀或丢失的数据，你的备份系统支持恢复一个备份子集，恢复一个备份子集将持续运行的速度大大快于完全恢复。原因可能并非如此，包括：

<!-- English original
**Sequential media constraints**
-->

**媒体的连带限制**

<!-- English original
Restoring from a backup on tape requires scanning through the tape to find the files you want. The time to restore depends on the position of the data on the tape; it will be faster if the data is at the start of the tape, but if it’s near the end it won’t be any faster than reading all the data off the tape. You might also need to transport the tape from off-site, adding to the delay.
-->

从磁带备份恢复需要扫描通过磁带找到你想要的文件。恢复时间取决于磁带上数据的位置；如果数据位于磁带的开头，那么恢复速度会更快，但如果数据接近结尾，那么它不会比从磁带上读取所有数据更快。你也许还需要从场外传送磁带增加延迟

<!-- English original
**Granularity limits**
-->

**颗粒性限制**

<!-- English original
If you back up an entire SQL database, your minimum restore granularity is likely to be a full table, even if you need only a single row from that table.
-->

如果你备份一个完整的 SQL 数据库，那么你最小的恢复颗粒度很可能是一个完整的表格，即使你只需要从该表格中排出一行。

<!-- English original
**Archive layouts**
-->

**归档布局**

<!-- English original
If you tar up multiple files and archive the resulting tar file, you will need to read through that file until you find the file you want. Zip files support seeking to the right file, but if your zip file is in cloud storage you will <a id="ref-id2374"></a>most likely have to transfer the entire file to local storage anyway.
-->

如果您要存储多个文件并归档生成的 tar 文件，您需要读取该文件，直到找到您想要的文件。Zip 文件支持向右文件求取，但如果您的 zip 文件在云存储中，您将 <a id="ref-id2374"></a> 很可能无论如何都要将全部文件转移到本地存储中。

<!-- English original
<a id="sec-34"></a>
-->

<a id="sec-34"></a>

<!-- English original
### Restore Window Objective (RWO)
-->

### 恢复窗口目标（RWO）

<!-- English original
How far back in <a id="ref-slo_datman_rwo"></a><a id="ref-datman_slo_rwo"></a><a id="ref-rwo_datmanslo"></a>time do you need to be able to restore your data? That window of available restores determines your RWO. Data loss, and particularly data corruption, frequently go undetected until something tries and fails to read the data. For example, if you have a policy of daily backups with a two-backup retention window, then you can’t recover from corruption from three days ago. Conversely, a retention policy of 14 days allows recovery from any day in that period, with the caveat that up to 24 hours of data could be lost. Why 24 hours? If backups are taken at midnight and corrupted data is written at 23:50, then the last good backup is almost 24 hours old.
-->

<a id="ref-slo_datman_rwo"></a> <a id="ref-datman_slo_rwo"></a> <a id="ref-rwo_datmanslo"></a> 时间有多远，你需要恢复你的数据？可用恢复的窗口决定了您的 RWO。数据丢失，特别是数据腐败，往往无法发现，直到有东西试图读取数据，却未能读取数据。以二手备用窗口为例，如果你有每日备份政策，相反，14 天的留存政策允许从该期间的任何时候收回，但告诫说，可能损失最多 24 小时的数据。为什么 24 小时？如果备份在午夜拍摄，损坏的数据在 23:50 写入，那么最后的好备份几乎是 24 小时的。

<!-- English original
Your RWO must be long enough to meet business requirements, while being short enough to satisfy data retention and deletion requirements (see [“Legal and Ethical Considerations”](#ref-ch16_legal_and_ethical_considerations)) and keep costs acceptable. Some workloads will naturally read all data in a dataset and quickly detect<a id="ref-id2375"></a><a id="ref-id2376"></a><a id="ref-id2377"></a> data loss or corruption.
-->

您的 RWO 必须足够长以满足业务要求，同时短到足以满足数据保留和删除要求（参见[“法律和道德考虑”](#ref-ch16_legal_and_ethical_considerations)），并保持成本可接受。一些工作量会自然地在数据集中读取所有数据，并迅速发现<a id="ref-id2375"></a><a id="ref-id2376"></a><a id="ref-id2377"></a>数据丢失或腐败。

<!-- English original
<a id="ref-ch16_replication"></a>
-->

<a id="ref-ch16_replication"></a>

<!-- English original
<a id="sec-35"></a>
-->

<a id="sec-35"></a>

<!-- English original
## Replication
-->

## 复制

<!-- English original
Data replication is a <a id="ref-id2378"></a>strategic business decision that balances cost against improved performance and availability, by giving you multiple regions to serve from so a service can survive the loss of one region. However, replication cannot be your sole recovery mechanism because of two well-known failure modes:
-->

数据复制是一个<a id="ref-id2378"></a>战略业务决定，它平衡成本与改善的绩效，可用性，通过给您多个区域服务，这样服务就可以在失去一个区域后幸存下来。然而，复制不能成为你唯一的回收机制，因为两种众所周知的故障模式：

<!-- English original
**Corruption propagation**
-->

**腐败的传播**

<!-- English original
If corrupt data is written to a primary instance, it immediately replicates to all downstream copies, leaving no pristine state to restore from.
-->

如果将腐败的数据写入初级实例，它立即复制到所有下游副本，使任何原始状态都无法恢复。

<!-- English original
**State-change replication**
-->

**国家变革的复制**

<!-- English original
Replication offers zero protection against accidental human error, application bugs, or malicious deletion, because the delete command happily replicates everywhere.
-->

复制为零保护，防止意外的人类错误，应用程序错误，或恶意删除，因为删除命令在任何地方都快乐地复制。

<!-- English original
To recover, you need a way to (partially) revert the corrupted data to a known good state, and for that you need snapshots or backups. If you are running a data analysis job on intermediate data, that intermediate data can be regenerated if lost, and only one copy may be necessary. If you’re storing data on credit card transactions, you cannot lose this data, for both regulatory and customer trust reasons.
-->

要恢复，你需要一种方法（部分）将损坏的数据恢复到已知的良好状态，为此你需要快照或备份。如果您正在运行中间数据的数据分析任务，如果丢失，中间数据可以重生成，可能只需要一份副本。无论是监管还是客户信任，都无法丢失此数据。

<!-- English original
<a id="sec-36"></a>
-->

<a id="sec-36"></a>

<!-- English original
### Considerations When Deciding Whether to Use Replication
-->

### 决定是否使用复制时的考虑因素

<!-- English original
If you choose <a id="ref-datrep_impcons"></a>to use replication, you will need to consider RPO, RTO, and RWO, as described in [“SLOs”](#ref-ch16_slos). Determining how many replicas your data needs is only the first step; you need to consider the maximum replication delay that still meets business needs. Synchronous replication makes recovery simpler, but it adds write latency to ensure consistency and also has the downside of replicating bad data synchronously. Asynchronous replication is fast, but it might be delayed for a long time, especially for hot data. This applies particularly to failovers: if your replication is five minutes behind, triggering a failover is effectively performing a hard reset to the state of the world five minutes ago. If that data loss isn’t acceptable, your replicas are providing an expensive false sense of security, and you should really be looking at a strongly consistent replication strategy.
-->

如果选择<a id="ref-datrep_impcons"></a>使用复制，则需要考虑 RPO，RTO，RWO，如[“SLO”](#ref-ch16_slos)所述。确定您需要多少复制数据只是第一步；您需要考虑仍然满足业务需要的最大复制延迟。同步复制使得恢复更加简单，但为了保证一致性，它增加了写 延迟，同时也有复制不良数据同步的缺点。同步复制的速度很快，但可能会被长时间拖延，特别是热数据。这尤其适用于故障：如果复制时间落后五分钟，触发故障将有效实现五分钟前世界状态的硬重置。如果数据损失是不可接受的，您的复制品提供了昂贵的虚假安全感，您应该真正研究一个非常一致的复制策略。

<!-- English original
For most mission-critical storage systems, the industry standard has been to store three replicas of the data, generally at least in different datacenters, but preferably in different cloud regions so you are guarded against natural disasters, utility failures, geopolitics, etc. If one datacenter goes offline, the business will remain operational with near-zero RPO.
-->

对于大多数任务关键存储系统，行业标准一直是存储三套数据复制品，一般至少存放在不同的数据中心，但最好是存放在不同云区，这样你才会被防范自然灾害，公用事业故障，地缘政治等。如果一个数据中心下线，业务将保持近零 RPO 的运行。

<!-- English original
Many workloads (e.g., online shopping) have far more reads than writes. In these cases, read-only replicas are an effective way to reduce load on the writable replicas. These replicas can also be deployed closer to users, so that only writes need to be sent to another region while reads are served locally.
-->

许多工作量（如在线购物）的阅读量远大于写作量。在这种情况下，只读复制品是减少可写复制品上负荷的有效方式。这些复制品也可以部署在更接近用户的地方，这样只需要将写作发送到另一个区域，而阅读则在当地服务。

<!-- English original
Be sure you thoroughly understand the details of how a storage system scales with each additional replica before deployment, to ensure you do not hit an unexpected performance cliff during high-growth phases.
-->

请务必彻底了解存储系统如何在部署之前与每个额外的复制件一起缩放的细节，以确保在高生长阶段不会撞上意外的性能悬崖。

<!-- English original
Evaluating a <a id="ref-id2379"></a>storage platform requires analyzing its replication architecture and observing how it behaves under realistic production workloads. There are two main configurations:
-->

评价一个<a id="ref-id2379"></a>存储平台需要分析其复制架构，并观察其在现实生产工作量下的表现。主要配置有两种：

<!-- English original
**Single-leader topologies**
-->

**单主拓扑**

<!-- English original
The simplest <a id="ref-id2380"></a>replication model, featuring a single primary and multiple followers. Because all write operations are routed through the single leader, the system enforces strict ordering constraints out of the box.
-->

最简单的<a id="ref-id2380"></a>复制模式，以单一主和多个追随者为特色。由于所有的写操作都是通过单头来进行路由，系统强制严格地命令从框中出动限制。

<!-- English original
**Multileader topologies**
-->

**多主拓扑**

<!-- English original
A more <a id="ref-id2381"></a>flexible, resilient, and scalable configuration featuring multiple primaries, potentially paired with multiple followers. This approach is well suited to geographically distributed deployments because clients can write directly to their local replica.
-->

更<a id="ref-id2381"></a> 灵活，有弹性，可伸缩的配置，以多个初选为特征，可能与多个追随者对齐。这种方法非常适合地理分布部署，因为客户可以直接写给本地复制品。

<!-- English original
With multileader topologies, there must be a method of conflict resolution to handle overlapping writes to different leaders. The existence of conflicts isn’t always reported to writers, and “last write wins” semantics may not be appropriate for your application. Ensure that you and your application developers understand the semantics of conflict resolution.
-->

有了多领导人的地形，必须有一种解决冲突的方法来处理给不同领导人的重叠的书信。冲突的存在并不总是向作者报告，“最后写得胜”语义可能不适合您的应用。确保您和您的应用程序开发人员理解冲突解决的语义。

<!-- English original
Another important factor is whether you want to make replication synchronous or asynchronous. Synchronous <a id="ref-id2382"></a>replication is much easier to reason about because a successful write will be visible on other replicas, but write latency is higher. Asynchronous replication offers much lower write latency, at the cost of a more difficult consistency model because a successful write may not be visible everywhere immediately.
-->

另一个重要因素是，您是想使复制同步还是同步同步。Synchronous <a id="ref-id2382"></a> 复制更方便，因为成功的写作会在其他复制品上可见，但写作延迟更高。同步复制提供了更低的写法延迟，代价是更难的一致模式，因为成功的写法可能不会立刻在任何地方都能看到。

<!-- English original
For <a id="ref-id2383"></a>asynchronous replication, determining an upper bound for latency is important—what is the maximum replication latency that meets your application’s needs, and how do you ensure that replication latency stays below that limit? If the leader of your data storage system is sharded and your replication is asynchronous, you need telemetry into the replication latency of different follower shards, because the application may need to handle different replication latencies depending on the shard.
-->

对于<a id="ref-id2383"></a>一个同步复制，确定延迟的上限很重要——满足应用程序需要的最大复制延迟是什么，如何确保复制延迟保持在这个限度以下？如果您的数据存储系统的头像被擦拭，复制是同步的，则需要遥测到不同的跟随器的复制延迟，因为应用程序可能需要根据硬度处理不同的复制延迟。

<!-- English original
Is replication guaranteed or best effort? In a best-effort scenario, your system attempts replication and abandons it if it’s unsuccessful; therefore, it’s potentially lossy. If you operate under best-effort semantics, you will need processes to handle divergent replicas. Divergent replicas are hard to detect and extremely hard to repair, particularly when the divergence cascades down to the application layer.
-->

复制工作是否得到保障或尽最大努力？在最佳的情况下，你的系统试图复制，如果它失败就放弃它；因此，它有可能丢失。如果在最优的语义下操作，则需要处理不同复制的程序。不同的复制品很难探测，而且极难修理，特别是在分级级联降至应用层时。

<!-- English original
Lastly, when changing replication strategies, don’t forget to plan for any additional compute, networking, and storage requirements, as these could impact <a id="ref-id2384"></a>replication performance.
-->

最后，在改变复制战略时，不要忘记计划任何额外的计算、联网和存储要求，因为这些要求可能影响<a id="ref-id2384"></a>复制性能。

<!-- English original
<a id="sec-37"></a>
-->

<a id="sec-37"></a>

<!-- English original
### Dealing with the Loss of a Replica
-->

### 应对副本丢失

<!-- English original
Replica loss will happen eventually, and you need to plan for the many different ways this can occur. As we’ve seen, there are two main topologies to consider, single leader and multiple leader, and we can lose either a follower or a leader in each. (Leaderless topologies like Cassandra deal with loss of a replica transparently.)
-->

复制品的丢失最终会发生，你需要计划出许多不同的可能发生的方式。我们看到，有两大地形需要考虑，一个是领导，一个是领导，另一个是领导。每一个都可能失去一个追随者或领导。（像卡珊德拉这样的领导者，处理丢失复制品的问题是透明的 ）。

<!-- English original
<a id="sec-38"></a>
-->

<a id="sec-38"></a>

<!-- English original
#### Single-leader topologies
-->

#### 单主拓扑

<!-- English original
If a follower <a id="ref-adtrep_replos_sinldr"></a>in a single-leader topology is temporarily unavailable but will recover, waiting can be a viable strategy. However, you will need enough storage on the leader to store the growing backlog of data that needs to be replicated, and there will be substantial load on the leader when the replica returns.
-->

如果单领地形学中的追随者<a id="ref-adtrep_replos_sinldr"></a>暂时无法进入但会恢复，等待可以是可行的策略。然而，您需要足够存储领导者，以存储需要复制的不断增多的积压数据，在复制后，领导者将有大量负荷。

<!-- English original
In the event that you lose a follower permanently, there should be a well-documented process for replacement. In many systems, that replacement can be performed automatically, but there are a few things you’ll want to consider before enabling this feature:

- Ensure that applications will automatically switch to the new follower, and that there is sufficient capacity on all nodes to handle one replica being down for an extended period. Because asynchronous replication can result in data gaps during a failover, ensure that your applications can handle skipped or delayed data.
- If you have only one follower (common with leader-follower database systems), is it better for applications reading from it to switch to the leader, or should they wait for the new follower, to avoid adding load to the leader? Ensure that the leader can handle the extra traffic. SREs should implement load shedding so that low-priority clients are limited during these peak periods.
-->

如有永久失去跟踪者，则应有完备的替换过程。在许多系统中，这种替换可以自动进行，但在启用此功能之前，你会考虑一些事情：

- 确保应用程序自动切换到新的跟踪器，并确保所有节点有足够的能力处理一个复制件被长时间的下架。由于同步复制会在故障期间导致数据空白，所以确保您的应用程序可以处理跳过或延迟的数据。
- 如果您只有一个跟随者（常见于头目-跟随者数据库系统），那么从它读到的应用程序切换到头目是更好的还是应该等待新的跟随者，以避免给头目添加负载？确保领导者能够处理额外的交通。SRE 应实施负载卸载，以便在这些高峰期限制低优先客户端。

<!-- English original
If you lose the leader, on the other hand, waiting is unlikely to be a viable strategy because no writes can be performed. Promoting a follower to leader should be an automated process or a well-documented and well-tested manual process.
-->

如果你失去了领导者，另一方面，等待不太可能是一个可行的策略因为没有写作可以执行。推动追随者成为领导者应当是一个自动化的过程，或者一个有良好记录和经过良好测试的手工过程。

<!-- English original
If replication is synchronous, it’s unlikely that any writes were lost. However, if replication is asynchronous, some writes may not yet have replicated. Consider the following:

- Do you have visibility into how delayed replication was so that you can calculate an upper bound on lost writes?
- Is it possible to replay those lost writes from application logs or other sources?
- How will your applications handle lost writes?
- Is automatic promotion of a follower to leader an option? If so, will your applications switch to the new leader once it has been promoted, or will they need <a id="ref-id2385"></a>to be reconfigured or restarted?
-->

如果复制是同步的，任何写作都不可能丢失。然而，如果复制是同步的，一些书写可能还没有复制。考虑如下：

- 您是否知道延迟复制是如何使您能够计算丢失的字条的上方链接 ？
- 是否有可能从应用程序日志或其他来源重放丢失的写作？
- 您的应用程序将如何处理丢失的写作 ？
- 自动晋升追随者成为领袖是否是一个选项？。如果是这样，您的应用程序在被提升后会切换到新领导，还是需要<a id="ref-id2385"></a> 重新配置或重启 ？

<!-- English original
<a id="sec-39"></a>
-->

<a id="sec-39"></a>

<!-- English original
#### Multileader topologies
-->

#### 多主拓扑

<!-- English original
The concerns related to losing a follower in a multileader topology are the same as those in a single-leader topology. However, the situation is different when it comes to losing a leader. Generally, replacing a leader is less urgent because the remaining leaders can continue to accept writes. Understanding whether writes were lost in asynchronous systems is potentially much harder, though, because replication delay can be highly variable, and you may be dealing with a fully connected graph with *N* nodes.
-->

在多铅地形学中失去追随者的关切与单铅地形学中的追随者的关切相同。然而，在失去一位领导人时情况却不同。通常，更换领导人并不那么紧迫，因为剩下的领导人可以继续接受写作。理解是否在同步系统中丢失了写法，虽然可能更难，因为复制延迟可以有很大的可变性，而你可能正在处理一个与*N*节点完全连接的图。

<!-- English original
If writes have propagated only to a subset of leaders, it may be possible to restore those writes to the leaders that do not have them. Beware of split-brain scenarios caused, for example, by a network link being down, as this may require manual determination of which writes should be retained. Ideally, the software will provide tooling to support this, because it’s complex; the process needs to write to a given replica without that write being replicated to all other replicas.
-->

如果写作只传播给一部分领导人，那么就有可能把那些写作恢复给没有这些写作的领导人。注意造成分裂大脑的情况，例如网络链接被关闭，因为这可能需要人工确定哪些写作应当保留。理想的情况是，软件将提供支持这一工具，因为它很复杂；这一过程需要写给某个复制品，而不需要复制给所有其他复制品。

<!-- English original
<a id="ref-ch16_backups_and_restores"></a>
-->

<a id="ref-ch16_backups_and_restores"></a>

<!-- English original
<a id="sec-40"></a>
-->

<a id="sec-40"></a>

<!-- English original
## Backups and Restores
-->

## 备份与恢复

<!-- English original
People often focus on backups without sufficient consideration for restores. Everybody cares about restores on the day they need to restore the data and service to users, but the process and outcomes are often untested. You need to figure out an appropriate backup schedule and process, ensuring that your backups don’t share fate with the data.
-->

人们常常在未充分考虑恢复的情况下，注重备份。每个人都在意在他们需要恢复数据与服务给用户的当天恢复，但过程和结果往往没有经过测试。您需要找出一个合适的备份时间表和进程，以确保您的备份不会与数据共享命运。

<!-- English original
<a id="sec-41"></a>
-->

<a id="sec-41"></a>

<!-- English original
### Snapshots Versus Backups
-->

### 快照与备份

<!-- English original
It’s important to <a id="ref-datman_snpsts_bcup"></a><a id="ref-snpsts_vbckups"></a><a id="ref-bck_csnpshts"></a>understand the difference between *snapshots* and *backups*. Many storage and database systems provide *copy-on-write snapshots*, which generally only require changes to metadata to preserve data as it was at a certain point in time.
-->

这对于<a id="ref-datman_snpsts_bcup"></a> <a id="ref-snpsts_vbckups"></a> <a id="ref-bck_csnpshts"></a>理解*即时快照*和*备份*的区别很重要。许多存储和数据库系统提供*复制到写上快照*，一般只需要修改元数据来保存数据，就像它处于某个时间点一样。

<!-- English original
However, snapshots partially share fate with the data they’re a snapshot of: if a live file is lost through data corruption, it will also be lost in all snapshots it’s present in. Conversely, snapshots remain unaffected by some other types of failures, such as an application bug writing bad data or an operator error deleting a file or directory. Because snapshot generation is quite cheap, teams can take snapshots frequently. They are particularly helpful as insurance before making a risky change, because you can quickly and easily roll back to the snapshot you took. This will still involve the loss of mutations made after the snapshot was taken, but it’s better than complete loss of the data.
-->

照片中所有照片中也会有。相反，快照仍然不受其他一些类型的失败的影响，例如应用程序错误写入不良数据或操作员错误删除文件或目录。由于快照生成相当便宜，团队可以频繁拍摄快照。保险是特别有帮助的，在做出风险改变之前，因为你可以快速和轻松地回到你拍的快照。也将会造成在拍摄照片后发生的突变，

<!-- English original
Backups are separate physical copies of the data, not logical copies like snapshots. Taken correctly, they should not share fate at all with the original data. There is a substantial cost to taking them, however: data needs to be read from the original location, transferred across the network, and written to the new location. (For strategies to balance backup costs against restoration performance and reliability, see [“Full, Incremental, or Differential?”](#ref-ch16_full_incremental_or_differential).)
-->

备份是数据的独立物理拷贝，而不是像快照那样的逻辑拷贝。正确无误地说，他们根本不应该与原始数据分享命运。然而，要采用这些数据，需要从原址读取数据，在整个网络中传输，并写到新的地点。（关于平衡备份成本与恢复性能和可靠性的战略，见[“完全、递增或差别？”](#ref-ch16_full_incremental_or_differential)。）

<!-- English original
The greater the separation between the original and the backup, the better: a backup on the same hard disk as the original data saves you if you overwrite the original data but doesn’t save you from hard disk failure. A “3-2-1” backup strategy<a id="ref-id2386"></a><a id="ref-id2387"></a> is recommended:
-->

原数据与备份的分离越大，越好：在同一硬盘上备份，与原始数据一样，如果您覆盖了原始数据，但不会从硬盘失败中拯救您。建议采用“3-2-1”备份战略<a id="ref-id2386"></a> <a id="ref-id2387"></a>：

<!-- English original
**3 copies**
-->

**3 份，3 份 3 份 ，3 份 ，请检查 date= units。**

<!-- English original
Maintain three distinct instances of your data (one primary production copy and at least two backups).
-->

保存您的三个不同实例的数据（一个初级生产副本和至少两个备份）。

<!-- English original
**2 media types**
-->

**2 种媒体**

<!-- English original
Store the backups on two different physical media types to protect against systemic hardware defects.
-->

将备份存储在两种不同的物理介质类型上，以防范系统硬件缺陷。

<!-- English original
**1 off-site location**
-->

**1 个场外地点**

<!-- English original
Keep at least one backup copy off-site or in a geographically distinct cloud service, taking local data residency and regulatory mandates into account.
-->

将至少一份备份副本留在外地或设在地理上不同的云服务处，同时考虑到当地的数据储存和管理规定。

<!-- English original
The credentials required to modify or delete a backup should be highly restricted, and ideally anything that can write to live data will have zero administrative access to backups to prevent the same bug or malicious action affecting the backups as well.
-->

修改或删除备份所需的证书应当受到高度限制，理想的情况是，任何能够写入实况数据的人都会对备份没有行政权限，以防止同样错误或恶意行动也影响备份。

<!-- English original
In practice, the most effective <a id="ref-id2388"></a>disaster recovery strategies often combine both mechanisms to gain the benefits of each. Snapshots are cheap and quick to take, so you can have many of them, and they are quick to restore, allowing for short RTOs. Backups are more expensive and slower both to create and to restore, but they do not share fate with the original data, as snapshots do. Having both gives you the option to quickly restore a recent snapshot when that’s the appropriate response to data loss or, when necessary, to restore from a backup that’s unlikely to have suffered the same data loss. The right mix of snapshots and backups will be determined by your RPO, RTO, and RWO, and their<a id="ref-id2389"></a><a id="ref-id2390"></a><a id="ref-id2391"></a> associated SLOs.
-->

实际上，最有效的<a id="ref-id2388"></a>灾后恢复战略往往将两种机制结合起来，以获得每个机制的利益。即时速拍的镜头便宜且快速，所以可以拥有许多镜头，而且它们也很快恢复，允许短 RTOs。备份既要创造又要恢复，成本更高，速度也更慢，但它们与原始数据并不共享命运，就像快照一样。两者都给了您一个选择，在最近一个快照是数据损失的适当反应时迅速恢复，或者在必要时从一个不太可能遭受同样数据损失的备份中恢复。将您 RPO，RTO，RWO，以及他们的<a id="ref-id2389"></a><a id="ref-id2390"></a>，<a id="ref-id2391"></a>相关 SLO 确定快照和备份的正确组合。

<!-- English original
<a id="sec-42"></a>
-->

<a id="sec-42"></a>

<!-- English original
### Point-in-Time Recovery
-->

### 按时间点恢复

<!-- English original
Point-in-time recovery (PITR) allows <a id="ref-id2392"></a><a id="ref-id2393"></a><a id="ref-id2394"></a>you to restore a system to an arbitrarily chosen point in time, rather than the time you last took a snapshot or backup. It’s typically implemented by taking a backup and then storing a log of all writes applied after the backup. Recovery is performed by restoring the backup and replaying the log of writes up to the specified time, giving you a very small RPO.
-->

按时间点恢复 （PITR） 允许 <a id="ref-id2392"></a> <a id="ref-id2393"></a> <a id="ref-id2394"></a> 将一个系统恢复到任意选择的时间点，而不是你上次拍摄快照或备份的时间。通常通过使用备份，然后存储一个在备份后应用的所有写入的日志来实施。恢复是通过恢复备份和重播到指定时间的写作日志来完成的，给你一个非常小的 RPO。

<!-- English original
The log of writes is expensive to store, particularly if hot data is overwritten frequently, because you store every write rather than just the most recent one. Restores can also be expensive and slow because writes are replayed. However, provided the organization can tolerate the accompanying storage costs and restoration latency penalties, PITR provides an exceptional safety net for mission-critical data (e.g., financial data).
-->

写作日志的存储成本昂贵，特别是热数据经常被覆盖，因为你存储了每一份写作，而不只是最近一份。恢复器也可能因为写作被重播而昂贵和缓慢。然而，如果组织能够容忍伴随的存储成本和恢复延迟处罚，PITR 为任务关键数据（如财务数据）提供例外的安全网。

<!-- English original
<a id="ref-ch16_full_incremental_or_differential"></a>
-->

<a id="ref-ch16_full_incremental_or_differential"></a>

<!-- English original
<a id="sec-43"></a>
-->

<a id="sec-43"></a>

<!-- English original
### Full, Incremental, or Differential?
-->

### 全量、增量还是差异备份？

<!-- English original
Depending on the system you are backing up, you may have the option of full, incremental, or differential backups. Let’s discuss the pros and cons of each to help you make an informed decision about which approach to choose.
-->

根据您所支持的系统，您可能选择全、增量或差分备份。来讨论一下每个人的利弊，

<!-- English original
<a id="sec-44"></a>
-->

<a id="sec-44"></a>

<!-- English original
#### Full backups
-->

#### 全量备份

<!-- English original
With full <a id="ref-datman_bckups_typ"></a><a id="ref-bkup_typs"></a><a id="ref-id2395"></a>backups, you take an entire new copy of the original data every time you take a backup.
-->

有了完整的<a id="ref-datman_bckups_typ"></a> <a id="ref-bkup_typs"></a> <a id="ref-id2395"></a>备份，每次带备份时，你都会带一份完整的原始数据新副本。

<!-- English original
Pros:

- Very simple.
- Restoring requires only one backup archive, unlike with incremental and differential backups.
- Each backup archive is entirely independent of other backups. No data is shared, so corruption or loss of one backup cannot affect others.
-->

职业：

- 非常简单。
- 恢复只需要一个备份存档，与递增和差分备份不同。
- 每个备份档案完全独立于其他备份。没有共享数据，因此腐败或失去一个备份不会影响其他数据。

<!-- English original
Cons:

- Very large storage overheads. As well as sufficient compute, I/O, and network resources to perform the backups, to store *N* backups, you need *N* times the storage capacity of your original data.
- Speed. Full backups are slow because of the sheer amount of data to be copied. This might limit the backup frequency, which in turn limits your RPO, RTO, and RWO.
-->

计数 ：

- 储量很大，超高以及足够的计算，I/O，和网络资源来进行备份，存储*N*备份，你需要的存储容量是原始数据的*N*倍。
- 速度。速度。完整的备份由于需要复制的数据数量庞大而缓慢。这可能会限制备份频率，这反过来又限制了你的 RPO，RTO，RWO。

<!-- English original
<a id="sec-45"></a>
-->

<a id="sec-45"></a>

<!-- English original
#### Incremental backups
-->

#### 增量备份

<!-- English original
With an incremental <a id="ref-id2396"></a>approach, you periodically take one full backup, then you take *N* incremental backups, each containing only the changes since the previous full or incremental backup. This is conceptually similar to version control, where you start with an empty file and commit the diffs between versions.
-->

采用递增式<a id="ref-id2396"></a>方法，你定期采取一个完整的备份，然后采取*N*的递增式备份，每个备份只包含自之前的完全或递增式备份以来的变化。这在概念上类似于版本控制，在版本之间，您从空文件开始，将 diffs 输入到版本之间。

<!-- English original
Pros:

- This is the backup option with the lowest overhead, because you’re only backing up changes since the previous backup. It requires less storage, less I/O, less network, and less compute—but only if there is an efficient way to identify the changes that need to be backed up (see cons).
- Incremental backups are faster (after the initial backup), so you can take them more frequently, enabling a more recent RPO.
-->

职业：

- 这是最低的备用选项，因为您只支持自先前的备用后的变化。它需要较少的存储，少 I/O，少网络，少计算——但只有在有有效的方法来识别需要备份的更改（见康恩）时。
- 递增备份更快（在初始备份之后），因此可以更频繁地进行，从而能够实现更近期的 RPO。

<!-- English original
Cons:

- Restoration is much harder and slower because you need the latest full backup plus all incremental backups since then.
- Loss of or damage to an incremental backup affects every subsequent backup until the next full backup.
- Not all systems have an efficient way to identify the changes that need to be backed up. For example, incremental backups work well on Unix filesystems, where last modification time tells you whether a file needs to be backed up. They don’t work as well on traditional databases, where there isn’t a native timestamp to identify modified rows that need backing up.
- Although the incremental backups are fast and cheap, you need to provision enough resources for the periodic full backup, including enough destination storage for one full backup, all the incremental backups, plus the new full backup—or more, depending on your RPO.
-->

计数 ：

- 修复工作更难，也更慢，因为你需要最新的完整备份，加上此后所有增量备份。
- 递增备份的丢失或损坏影响后续的每一个备份，直到下一个完整备份。
- 并非所有系统都有有效的方法来识别需要备份的改变。例如，递增备份在 Unix 文件系统中效果良好，其中上次修改时间告诉你一个文件是否需要备份。传统数据库上没有合适的工作，也没有本地时间戳来识别需要支撑的修改行。
- 尽管递增备份快速且廉价，但您需要为周期性全备份提供足够的资源，包括足够一个完整备份的目的地存储，所有递增备份，加上新的全备份——或更多，取决于您的 RPO。

<!-- English original
<a id="sec-46"></a>
-->

<a id="sec-46"></a>

<!-- English original
#### Differential backups
-->

#### 差异备份

<!-- English original
With this approach, <a id="ref-id2397"></a>you periodically take one full backup, then every subsequent differential backup contains everything that has changed since the last full backup. [Figure 16-4](#ref-ch16_fig04) compares this to the incremental approach.
-->

有了这个方法，<a id="ref-id2397"></a> 你定期采取一个完整的备份，然后每一个后续的差分备份都包含自上次完整的备份以来所有变化的。[图 16-4](#ref-ch16_fig04) 将此与递增法相比较。

<!-- English original
<a id="ref-ch16_fig04"></a>
![Diagram comparing incremental and differential backups, illustrating how changes are recorded from the last backup and the last full backup, highlighting efficiency and size differences.](assets/sre2_1604.png)
-->

<a id="ref-ch16_fig04"></a>
![图表比较增量和差量备份，说明从上一个备份和最后一个完整备份记录变化的方式，突出效率和大小差异。](assets/sre2_1604.png)

<!-- English original
**Figure 16-4. The differences between incremental and differential backups**
-->

**图 16-4. 递增备份和差异备份之间的差异**

<!-- English original
Pros:

- Lower compute, network, and storage overheads than full backups.
- Restores require only the full backup plus one differential backup, making them simpler and cheaper than the incremental approach and reducing the risk of shared fate. Loss of a differential backup affects only your ability to restore that backup; it does not affect your ability to restore from a later backup.
- You can take the differential backups more frequently than full backups.
-->

职业：

- 计算、网络和存储的间接费用比完整的备份要低。
- 恢复只需要完整的备份加上一个差分备份，使其比增量方法简单，更便宜，并降低共享命运的风险。失去差分备份只影响您恢复该备份的能力；不影响您从后期备份恢复的能力。
- 相比完整的备份，你可以更频繁地接受差分备份。

<!-- English original
Cons:

- Provisioning is similar to incremental backups, except that each differential backup will be more expensive than the last, until you reset with a full backup. When your data changes a lot, a differential backup can be nearly as large as a full backup.
- Not all systems have an efficient<a id="ref-id2398"></a><a id="ref-id2399"></a> way to identify the changes that need to be backed up.
-->

计数 ：

- 提供与增量备份类似，只是每个差分备份比上次更昂贵，直到你用一个完整的备份重置。当数据发生很大变化时，一个差分备份可以和完整的备份一样大。
- 并非所有系统都有一种高效的<a id="ref-id2398"></a><a id="ref-id2399"></a>方法来识别需要备份的更改。

<!-- English original
<a id="sec-47"></a>
-->

<a id="sec-47"></a>

<!-- English original
### Smart or Simple?
-->

### 智能还是简单？

<!-- English original
Another consideration is <a id="ref-datman_smrtvsimp"></a><a id="ref-bckups_smrtvsimp"></a><a id="ref-smrtvsimp"></a><a id="ref-simpbckvsmrt"></a>whether you should choose to make simple backups that might be more reliable but more expensive or smart backups that might be less reliable but cheaper.
-->

另一个考虑是<a id="ref-datman_smrtvsimp"></a> <a id="ref-bckups_smrtvsimp"></a> <a id="ref-smrtvsimp"></a> <a id="ref-simpbckvsmrt"></a> 你是否应该选择制作简单的备份，这些备份可能更可靠，但更昂贵或更聪明的备份，这些备份可能不太可靠但更便宜。

<!-- English original
Smart backups minimize ingestion windows and storage overhead. However, they can be less reliable because the smarter the backup, the more there is to go wrong and thus the more likely it is that the backup will be unrestorable. Additionally, the smarter the backup, the more there is that needs to go right during the restore, even when the backup was taken correctly.
-->

智能备份将摄入窗口和存储的顶端最小化。然而，它们可能不那么可靠，因为备份越聪明，就越会出错，因此，备份就越有可能是无法维持的。此外，备份越聪明，恢复期间需要右转的越多，即使备份被正确取走。

<!-- English original
Compare two ways of backing up a SQL database: copying the raw database files versus exporting the entire table via a SQL query. The former is smarter because you’re not putting a spiky load on the database and you don’t need intermediate storage for the backup. However, the latter is simpler to reason about because there is no risk of backing up inconsistent data by reading files while the database is writing to them. The downside is a significant load spike on the database.
-->

比较两种支持 SQL 数据库的方法：复制原始数据库文件，而不是通过 SQL 查询输出整个表格。前者更聪明，因为你没有在数据库中放一个尖端的负载，也不需要中间存储备份。然而，后者更简单，因为数据库在撰写文件时，不会通过阅读文件来备份不一致的数据。负值是数据库上一个显著的负载高峰。

<!-- English original
For restoration, the copy approach has more potential failure modes because if the database files are corrupt you’ve probably lost the entire backup. Another possible failure mode is that they’ll work only with the same database software, and even potentially only the same version of that database. Restoring from the SQL export is more reliable since if something is wrong with the backup, you can try to edit it, split it into chunks, or restore it to different database software if necessary.
-->

恢复时，复制方式有更大的失败模式，因为如果数据库文件腐败，可能已经失去整个备份。另一种可能的失败模式是，他们只能使用同一个数据库软件，甚至可能只能使用同一个版本的数据库。从 SQL 导出恢复更可靠，因为如果备份有问题，可以尝试编辑，分割成块，或者在必要时将其恢复到不同的数据库软件。

<!-- English original
When you’re designing your backups, it can be tempting to use the cutting-edge new feature—but it’s important to consider the new failure modes it brings and how or even if you can recover from those failure modes. We’re not saying never use that new feature, just that you should give it due thought and<a id="ref-id2400"></a><a id="ref-id2401"></a><a id="ref-id2402"></a><a id="ref-id2403"></a> test it frequently.
-->

设计备份时，使用尖端新功能可能很诱人，但重要的是考虑它带来的新失败模式，以及如何或甚至从这些失败模式中恢复。我们并不是说永远不要使用这个新功能，只是你应该给它一个适当的思考，<a id="ref-id2400"></a><a id="ref-id2401"></a><a id="ref-id2402"></a><a id="ref-id2403"></a> 经常测试它。

<!-- English original
<a id="sec-48"></a>
-->

<a id="sec-48"></a>

<!-- English original
### Restore Testing
-->

### 恢复测试

<!-- English original
All too often, teams<a id="ref-datman_rest_tst"></a><a id="ref-rest_tst"></a><a id="ref-tst_rest"></a> don’t test restores and only discover during an active crisis that a recovery path is broken, infrastructure resources are insufficient, or operational drift has rendered historical procedures obsolete. The solution is to test restores on a regular basis, ideally using automated tests rather than manual ones, with the aim that a manual restore just requires running the automated restore process with some different flags. This will likely require extra machine resources, but if you don’t have the resources to do a test restore, do you have the resources to do a real restore? Sharding your backups will reduce the resources required for testing and provide the additional benefit that restores will be faster if they’re ever needed for real. Automated restore testing, with proper monitoring and alerting, will help ensure that you can meet your RTO and will catch regressions (see [Chapter 14](14-Testing.md#ref-ch14)).
-->

通常，团队<a id="ref-datman_rest_tst"></a><a id="ref-rest_tst"></a><a id="ref-tst_rest"></a>不会测试恢复，仅在活跃的危机中发现恢复路径被打破，基础设施资源不足，或者运行中的漂移使得历史程序过时。解决办法是定期测试恢复，最好是使用自动化测试而不是人工测试，目的是手动恢复只需要用一些不同的旗帜运行自动化恢复过程。这可能需要额外的机器资源，但是如果你没有资源来进行测试恢复，你是否有资源来进行真正的恢复？将减少测试所需资源，并提供更多好处，如果真的需要这些支援，恢复速度会更快。自动恢复测试，并进行适当的监控告警，将有助于确保您能够 RTO 并捕捉回归（见[第 14 章](14-testing.md#ref-ch14)）。

<!-- English original
You need to consider different types of restores and ensure that your restore processes and testing cover each type. For example:

- Restores as part of normal business operations—e.g., restoring a nightly backup to a separate instance to run report generation against so that load doesn’t affect serving user requests
- Partial restores requested by a user—e.g., *I deleted all of my email; can you get it back for me please?*
- Partial or complete restores in response to an application writing bad data
- Partial or complete restores in response to hardware failure, ranging from a single bad hard disk to loss of a datacenter.
-->

您需要考虑不同类型的恢复，并确保您的恢复过程和测试覆盖每个类型。例如：

- 恢复正常业务操作的功能，例如恢复一个夜间备份到单独的实例，运行报告生成以对抗，这样负载不会影响用户的响应请求
- 用户要求的部分恢复——例如*我删除了我的所有邮件； 你能帮我拿回来吗？*
- 部分或完整恢复以响应写入错误数据的应用程序
- 部分或完整恢复以应对硬件故障，从一个坏硬盘到丢失一个数据中心不等。

<!-- English original
In addition to automated restores, the manual actions needed to initiate a restore must be documented, tested, and practiced to the same level as you practice other incident responses. Restore testing is an important part of your backup plan (discussed in the following section).
-->

除了自动恢复，启动恢复所需的人工动作必须记录，测试，练习到与练习其他事件响应相同的水平。恢复测试是您的备份计划的重要组成部分（在下面一节中讨论）。

<!-- English original
Let’s imagine a hypothetical strategy for backing up YouTube:

1. Generate a list of all videos.
2. Copy the files containing the videos.
3. Copy all the video metadata.
-->

以图图支持：

1. 生成所有视频的列表。
2. 复制包含视频的文件。
3. 复制所有视频元数据。

<!-- English original
While this seems logical, there’s an inherent race condition. Any videos that are uploaded between steps 1 and 3 will have their metadata backed up but not the video files themselves, because they won’t have been included in the list of video files to copy. In other words, if we restore this backup, some videos will have metadata but won’t have backing files to play. The bug here is that all the metadata is backed up, rather than it being filtered to match the video files being backed up.
-->

也存在内在的种族条件。任何在步骤 1 和步骤 3 之间上传的视频，都会有它们的元数据备份，但视频文件本身却不会备份，因为不会被收入要复制的视频文件列表中。换句话说，如果我们恢复备份，一些视频会拥有元数据，但不会有备份文件播放。这里的 bug 是所有元数据都备份，而不是被过滤来匹配正在备份的视频文件。

<!-- English original
There are two solutions to identifying bugs like this, and both are important. The first solution is human analysis looking for flaws in the design so they can be fixed. Google SRE has adopted STPA for this (as discussed in [Chapter 12](12-Safety-Engineering-for-SRE-with-STPA-and-CAST.md#ref-ch12)). The second solution is to have the application validate restored data and flag discrepancies for investigation, and include that application-level validation in your automated restore testing. In the YouTube example, a process that validates video metadata and backing video files would be useful to have anyway. Wiring it up to run against a test restore wouldn’t require much effort but would bring significant benefits. This type of application-level validation will not only help improve backup and restore processes; it will also identify opportunities to improve the application itself to reduce internal inconsistencies (even temporary ones).
-->

识别这样的虫子有两个解决方案，两者都很重要。第一个解决方案是人类分析，寻找设计中的缺陷，以便加以修复。Google SRE 为此通过了 STPA （如[第 12 章](12-safety-engineering-for-sre-with-stpa-and-cast.md#ref-ch12) 所讨论的）。第二个解决方案是让应用程序验证恢复的数据和标记差异，以便进行调查，并将该应用程序级验证纳入您的自动恢复测试中。在 YouTube 的例子中，验证视频元数据和支持视频文件的进程无论如何都会有用。将它连接起来，以对抗试恢复，这种类型的应用层面验证不仅有助于改进备份和恢复进程；还将确定改进应用程序本身的机会，以减少内部不一致（甚至是暂时的不一致）。

<!-- English original
Restores are a key component of disaster recovery, and as such are essential to a functional business continuity<a id="ref-id2404"></a><a id="ref-id2405"></a> plan. Give them the time and attention they deserve and require.
-->

恢复是灾后恢复的一个关键组成部分，因此对运作中的业务连续性<a id="ref-id2404"></a><a id="ref-id2405"></a>计划至关重要。给他们时间和注意力，让他们得到他们应得的和需要的。

<!-- English original
<a id="sec-49"></a>
-->

<a id="sec-49"></a>

<!-- English original
## Creating a Backup Plan
-->

## 制定备份计划

<!-- English original
Many people set up <a id="ref-id2406"></a><a id="ref-id2407"></a>backups ad hoc rather than planning them. While this is better than not having backups at all, with an ad hoc approach it’s easy to wind up with gaps in your backup coverage—for example, you might be missing one dataset entirely or have snapshots but not offline backups. Proper planning helps you avoid these gaps. It also helps ensure you aren’t making too many backups, whether by backing up to multiple systems without getting extra benefit from the additional backups, backing up too frequently, or keeping your backups for too long (depending on your business needs, backups from a year ago might not be useful). Proper planning for backups will help keep your backups efficient and properly provisioned. This section provides guidance on how to write a backup plan, as well as a few thoughts on implementation.

> **Note**
>
> To avoid cumbersome repetition, in this section, we use *backups* as a collective term for physical backups, snapshots, PITR, replication, and other recovery mechanisms described in this chapter.
-->

许多人设置<a id="ref-id2406"></a><a id="ref-id2407"></a> 备份是临时的，而不是计划好的。以临时方式，很容易在备份覆盖中找到漏洞，例如，你可能完全缺少一个数据集，或是没有快照，但没有离线备份。适当的规划有助于你避免这些差距。也有助于确保您不会做太多备份，无论是通过支持多个系统而不从额外的备份中获得额外好处，支持太频繁，还是将备份保留太久（取决于您的业务需要，一年前的备份可能没有用处 ）。妥善规划备份将有助于保持备份的高效和妥善供给。本节就如何编写后备计划提供指导，并就如何执行提出一些想法。

> **注意**
>
> 为了避免繁琐的重复，在本节中，我们使用*备份*作为集合词，用于本章节中描述的物理备份，快照，PITR，复制，以及其他恢复机制。

<!-- English original
<a id="sec-50"></a>
-->

<a id="sec-50"></a>

<!-- English original
### The Planning Framework
-->

### 规划框架

<!-- English original
Developing<a id="ref-id2408"></a><a id="ref-id2409"></a> a resilient recovery strategy requires following a structured five-stage lifecycle:
-->

制定<a id="ref-id2408"></a> <a id="ref-id2409"></a> 具有复原力的恢复战略需要遵循结构化的五阶段生命周期：

<!-- English original
**Data discovery and classification**
-->

**数据发现和分类**

<!-- English original
Identify all organizational data assets and categorize them by business criticality.
-->

查明所有组织数据资产，并按业务临界度分类。

<!-- English original
**SLO definition**
-->

**SLO 定义**

<!-- English original
Establish explicit RTOs, RPOs, RWOs, and corresponding SLOs for each data classification.
-->

建立明确的 RTOs，RPOs，RWOs，并对应 SLO 对每个数据分类。

<!-- English original
**Architecture**
-->

**建筑**

<!-- English original
Determine the appropriate technical recovery architecture for each tier based on its defined SLOs.
-->

根据每一级的定义确定适当的技术恢复架构 SLO。

<!-- English original
**Validation design**
-->

**验证设计**

<!-- English original
Design and implement automated restore testing and verification pipelines across all datasets and storage systems.
-->

设计和实施所有数据集和存储系统的自动恢复测试和核查管道。

<!-- English original
**Governance**
-->

**治理**

<!-- English original
Document the overall strategy and secure formal sign-off from key organizational stakeholders such as the CTO, CFO, and COO.
-->

记录总体战略，并确保关键组织正式签字利益相关方，如 CTO、CFO 和 COO。

<!-- English original
<a id="sec-51"></a>
-->

<a id="sec-51"></a>

<!-- English original
### Keep Business Needs in Mind at All Times
-->

### 始终牢记业务需求

<!-- English original
Your job is to design and implement a backup strategy that meets business needs and contributes to business continuity goals. An insufficient backup strategy places the business at risk. Overly frequent backups are an unnecessary expense for the business. Backups that are retained for too long might create legal risk. Some data should be retained indefinitely if practical—e.g., source code or legal documents. Some data is irreplaceable, some can be regenerated easily, and most falls somewhere in between. You need to balance all of these competing requirements and regularly review your backup strategy to ensure it stays relevant.
-->

你的工作是设计和实施一种满足业务需要和有助于业务连续性目标的备份战略。后备战略不足，使企业面临风险。超常备份是企业不必要的开支。长期保留备份可能会造成法律风险。如果数据是实用的，例如源代码或法律文件，就应当无限期地保留。有些数据是不可替代的，有些可以很容易地再生成，大多数数据落在两者之间。需要平衡所有这些竞相需求并定期审查你的备份策略以确保它保持相关性。

<!-- English original
<a id="sec-52"></a>
-->

<a id="sec-52"></a>

<!-- English original
### Classify Your Data Sources
-->

### 对数据源进行分类

<!-- English original
The simplest<a id="ref-id2410"></a><a id="ref-id2411"></a> strategy for implementing backups is to apply a one-size-fits-all approach, but that will nearly always result in some data sources being backed up at the wrong frequency or in a way that’s unsuitable. At the other end of the spectrum is having a completely custom backup configuration for every data source, which is fine if you have only a few but quickly becomes hard (or impossible) to manage. Somewhere in the middle is the sweet spot, and often the best way to achieve that is to classify your data sources into different buckets and use the same backup configuration for every data source in the same bucket.
-->

实施备份的最简单<a id="ref-id2410"></a> <a id="ref-id2411"></a> 策略是采用一刀切的方法，但这几乎总是会导致某些数据源被错误的频率或以不合适的方式备份。在光谱的另一端，每个数据源都有完全自定义的备份配置，如果只有少数数据，但很快变得难以（或不可能）管理，则这个配置是好的。中间的某个地方是甜点，而且往往是实现这一目的的最佳方式是将数据源分类为不同的桶，并且对同一个桶中的每一个数据源使用相同的备份配置。

<!-- English original
To help you determine what your buckets should be, we recommend building a catalog of data sources. Such a catalog has many more uses—e.g., compliance audits—and may already exist for other reasons. There is some overlap with data classification (see [“Data Classification”](#ref-ch16_data_classification)), so it often helps to start with that. Defining buckets first and classifying datasets into them might not result in the best classifications; a more useful approach is to group similar data together and then determine an appropriate classification for it. Once you have the catalog, give each data source some labels, based on your business requirements. Examples might include *user-provided*, *frequently updated*, *derived*, *legally sensitive, personally identifiable*, and *low-value*. (Low-value? Seriously? Yes, some of your data is likely low-value compared to other data, and it’s worthwhile taking that into account when creating your backup plan.) You can then use those labels to bucket your data sources. Depending on how many buckets that results in, you might need to combine buckets to keep the number manageable.
-->

为了帮助你确定你的桶应该是什么，我们建议建立一个数据源目录。这种目录还有许多用途——例如，遵守情况审计——可能已经存在，原因还有其他。数据分类有一些重叠（见[“数据分类”](#ref-ch16_data_classification)），因此往往有助于从这个开始。首先界定桶并分类数据集可能不会产生最佳分类；更有用的办法是将类似数据组合在一起，然后确定适当的分类。一旦您有了目录，请根据您的业务要求，给每个数据源一些标签。例子可包括*用户提供*、*经常更新*、*来源*、*法律敏感、可识别个人身份*和*低值*（低值？真的吗？是的，与其他数据相比，您的一些数据可能值很低，值得在创建备份计划时考虑这一点。） 然后您可以使用这些标签来打桶您的数据源。取决于有多少桶导致，你可能需要组合桶保持数量可控。

<!-- English original
<a id="sec-53"></a>
-->

<a id="sec-53"></a>

<!-- English original
### Set the Objectives for Each Bucket
-->

### 为每类数据设定目标

<!-- English original
Now that you <a id="ref-id2412"></a><a id="ref-id2413"></a>have buckets, you need to set an RPO, RTO, and RWO for each bucket; these determine the intent of the backup configuration. These two requirements, for example, will result in very different backup configurations:

- We can tolerate losing up to 24 hours of data, and the business will be okay if we can restore within 12 hours.
- We can’t tolerate more than 5 minutes of data loss because we buffer 10 minutes of data for replay, and we need the restore to happen in 3 minutes so that we have 2 minutes to replay the buffer before its contents start being discarded.
-->

现在，你<a id="ref-id2412"></a><a id="ref-id2413"></a>有桶，你需要为每个桶设置一个 RPO，RTO，RWO；这些决定了备份配置的意图。例如，这两项要求将导致非常不同的备份配置：

- 我们可以容忍损失长达 24 小时的数据，如果我们能在 12 小时内恢复，生意会好起来的。
- 我们无法容忍超过 5 分钟的数据损失，因为缓冲 10 分钟的数据进行重播，我们需要在 3 分钟后恢复，这样我们就可以有 2 分钟的时间在缓冲器被丢弃之前重放。

<!-- English original
It should also be clear that how you respond in each of those scenarios will be very different: manual response will be fine for the first, but the response to the second absolutely must be initiated and driven by software because a human can’t respond fast enough to prevent data loss.
-->

也应该清楚，你对这些假设的反应会非常不同：第一则手动反应会很好，但第二则反应绝对必须由软件发起和驱动，因为人类无法迅速反应以防止数据丢失。

<!-- English original
Keep in mind that some data shouldn’t be backed up—the business value might be too low to justify backups, or regenerating the data might be cheaper than backing it up—and make sure you have an explicit SLO for data without backups.
-->

记住一些数据不应该被备份，业务价值可能太低，无法证明备份是正当的，或者重生成数据可能比备份便宜，SLO 用于没有备份的数据。

<!-- English original
<a id="sec-54"></a>
-->

<a id="sec-54"></a>

<!-- English original
### Decide on the Backup Configuration for Each Bucket
-->

### 为每类数据确定备份配置

<!-- English original
The discussion in [“Backups and Restores”](#ref-ch16_backups_and_restores) can help <a id="ref-id2414"></a><a id="ref-id2415"></a>guide your backup configuration decisions. Key decisions include:
-->

[“备份和恢复”](#ref-ch16_backups_and_restores)中的讨论可以帮助<a id="ref-id2414"></a> <a id="ref-id2415"></a>指导你的备份配置决定。主要决定包括：

<!-- English original
**Snapshots or backups?**
-->

**抓图还是备份？**

<!-- English original
Snapshots are fast, lightweight, and can be frequent, but they don’t protect against all failures, whereas backups are slow and add a substantial load on the storage systems but protect against many different types of failures. You will probably need both.
-->

快速、轻量，并且可以频繁，但无法抵御所有故障，备份缓慢，且在存储系统上增加大量负荷，你可能需要两者

<!-- English original
**Full, incremental, or differential?**
-->

**完全的，递增的，还是差别的？**

<!-- English original
You need to weigh the trade-offs between the options (if your storage system supports all of them) and decide which best meets your needs. Also consider PITR backups.
-->

您需要权衡选项之间的权衡（ 如果您的存储系统支持全部选项） ，并决定哪些选项最符合您的需要。也考虑 PITR 备份。

<!-- English original
**Smart or simple?**
-->

**聪明还是简单？**

<!-- English original
Consider how the backup process can fail, and whether the risk of failure is justified by the benefits. Pay particular attention to whether there can be correlated failures where both backups and live data are affected by the same problem.
-->

考虑备份过程如何失败，以及失败的风险是否以效益为理由。特别注意在备份和直播数据都受到同一问题影响的情况下，是否存在相互关联的故障。

<!-- English original
<a id="sec-55"></a>
-->

<a id="sec-55"></a>

<!-- English original
### Decide How You Will Perform Restore Testing
-->

### 确定恢复测试的执行方式

<!-- English original
We’ve already <a id="ref-id2416"></a><a id="ref-id2417"></a><a id="ref-id2418"></a>discussed restore testing. This is a quick reminder that backups alone don’t provide any business value; restores as part of recovering the service do. Consequently, restore testing is essential and needs to be a first-class part of any backup and recovery plan. In some cases, changes will be required in storage systems or in applications to make restore testing viable, and it’s highly likely that you will need to argue in support of those changes and convince people of the necessity of investing in this testing.
-->

我们已<a id="ref-id2416"></a><a id="ref-id2417"></a><a id="ref-id2418"></a>讨论恢复测试。快速提醒您，仅备份并不能提供任何商业价值； 恢复是恢复服务的一部分。因此，恢复测试至关重要，需要成为任何备份和恢复计划的头等舱。在某些情况下，需要改变存储系统或应用程序，以使恢复测试可行，而且你很可能需要论证支持这些修改，并说服人们有必要投资于这种测试。

<!-- English original
Manual restore testing is better than no restore testing. Automated restore testing, with alerting on restore failure or RTO failure (and automatic validations that the recovered service is functional and consistent), is the gold standard.
-->

手动恢复测试比不进行恢复测试更好。自动恢复测试，在恢复故障或 RTO 故障（以及自动验证恢复的服务是实用和一致的）上，有告警，是金本位。

<!-- English original
<a id="sec-56"></a>
-->

<a id="sec-56"></a>

<!-- English original
### Write the Backup Plan
-->

### 编写备份计划

<!-- English original
It is very important <a id="ref-bckp_wrt"></a><a id="ref-datman_bkpn_wrt"></a>that all stakeholders, including leadership, the legal team, and your engineering peers, have a chance to review and understand your backup plan. Documentation of all relevant aspects of the plan, including the reasoning behind specific elements, is required so that everyone can understand the decisions. In addition, the plan must be updated regularly to ensure that it continues to meet business needs as things change over time.
-->

非常重要的<a id="ref-bckp_wrt"></a> <a id="ref-datman_bkpn_wrt"></a>，所有利益相关方，包括领导，法律团队，以及你的工程同行，都有机会审查和理解你的备份计划。需要将计划的所有有关方面，包括具体要素背后的推理，都记录在案，以便每个人都能理解这些决定。此外，必须定期更新该计划，以确保随着时间的变化，该计划继续满足业务需要。

<!-- English original
It’s best to annotate your data sources with the backup plans and SLOs so that it’s clear to users what they can expect. In particular, it should be easy to determine whether the SLO is sufficient for new use cases for any<a id="ref-id2419"></a><a id="ref-id2420"></a> piece of data.
-->

最好用备份计划及 SLO 来注释您的数据来源，特别是，应该很容易确定 SLO 是否足以为任何<a id="ref-id2419"></a> <a id="ref-id2420"></a>个数据的新使用例。

<!-- English original
<a id="sec-57"></a>
-->

<a id="sec-57"></a>

<!-- English original
### Implement the Backup Plan
-->

### 实施备份计划

<!-- English original
Once you have approved <a id="ref-id2421"></a><a id="ref-id2422"></a>backup policies, they need to be applied to your data sources. This is a substantial change to your operating environment: it consumes resources on the storage system and on the backup system. It may be tempting to back up everything at once, but it’s unlikely that your backup system is provisioned for this, and the extra load on your storage systems could trigger an outage. It’s better to test the backups and stagger the full deployment, similar to other deployments (for more information, see [“Change Management”](17-Designing-for-Resilience.md#ref-ch17_change_management)). During normal operation, you should stagger the backup schedules—a common antipattern is to run every backup at midnight, overloading either the backup sources or the backup destinations.
-->

一旦你批准了<a id="ref-id2421"></a><a id="ref-id2422"></a>备份政策，就需要应用到您的数据源中。这是对您的操作环境的重大变化：它消耗存储系统和备份系统的资源。可能马上会让一切恢复，但您的备份系统不太可能有这个功能，存储系统的额外负荷可能触发 服务中断。最好测试备份，并错开完整部署，类似于其他部署（更多信息见[“变化管理”](17-designing-for-resilience.md#ref-ch17_change_management) ）。在正常操作中，你应该错开备份时间表——一个常见的反模式是午夜运行每一个备份，超载备份来源或备份目的地。

<!-- English original
Another common failure mode is to perform a one-off sweep through all your data sources as part of setting up backups, but not to set up backups for new data sources. This can happen if creating new data sources is something your users are empowered to do but there isn’t a standard creation process that includes configuring backups. Similarly, if there isn’t sufficient guidance to enable users to choose the correct backup strategy, users might defer making the decision for a long time or make a bad decision that doesn’t meet their needs. Configuring backups and provisioning backup resources for new data sources must be a standard (or automatic) part of setting them up. In many cases, you will need your internal users (including you) to supply some metadata for each data source that you can use to classify it. Ideally, the process of creating new data sources will include this metadata or will directly configure the backup bucket.
-->

另一种常见的失败模式是作为建立备份的一部分，对您的所有数据源进行一次性扫描，但不会为新的数据源建立备份。如果创建新的数据源是您用户被赋予的任务，则会发生这种情况，但是没有包含配置备份的标准创建进程。用户可能要等很长时间才能做出决定，或做出不满足需求的错误决定。为新数据源配置备份和提供备份资源，必须是设置这些源的标准（或自动）部分。在许多情况下，您需要您的内部用户（包括您）为每个数据源提供一些元数据，用于分类。理想的情况是，创建新数据源的过程将包含这个元数据，或者直接配置备份桶。

<!-- English original
<a id="ref-ch16_data_recovery_policy"></a>
-->

<a id="ref-ch16_data_recovery_policy"></a>

<!-- English original
<a id="sec-58"></a>
-->

<a id="sec-58"></a>

<!-- English original
## Creating a Data Recovery Policy
-->

## 制定数据恢复策略

<!-- English original
Despite your <a id="ref-datman_restpol_creat"></a><a id="ref-restpln_creat"></a>best precautions, eventually some data will need to be restored or recovered. Maybe a bug in a piece of software writes bad data, an operator makes a mistake (though the system would ideally be robust against operator errors), or a hardware failure causes data to be lost or corrupted. If you have been testing your restore process, then your restore should work, and in the majority of data loss events that will be sufficient. When a restore is insufficient, you will transition to recovery. You should have a policy covering data restoration, data recovery, and data loss. This policy should be written well in advance of this type of event, reviewed and approved by leadership, and communicated to users so they know what to expect. Setting user expectations is very important: if they know that data will be declared lost in some scenarios, they are more likely to implement application-level safeguards than if they expect heroics from you.

> **The Data Recovery Process**
>
> Failures eventually happen, even if the probability of failure is minuscule. A *data restore* is the routine, well-rehearsed process of reinstating data directly from a backup to recover from typical operational incidents. In contrast, *data recovery* refers to the extraordinary tactics and reconstruction efforts employed to salvage or rebuild data only after standard restore mechanisms have failed or proven insufficient. Your product should have a data recovery process in place, as you really don’t want to be inventing that process the first time you need it. This could be as simple as dropping a replica and re-replicating, or you might use tooling that will reconstruct data from another source. Sometimes you will be able to restore at leisure, but sometimes there will be a hard deadline—e.g., it’s 11:10 p.m. and you need the data back for the daily pipelines that start at midnight. The classification you performed on your data will help incident responders determine the importance of the data, the urgency of restoration, and whether the best course of action is simply to declare it lost.
-->

尽管你<a id="ref-datman_restpol_creat"></a><a id="ref-restpln_creat"></a> 最好的预防措施，但最终需要恢复或恢复一些数据。也许软件片中的 bug 会写坏数据，操作员会犯错误（虽然系统最好能强力防操作员错误），或者硬件故障会导致数据丢失或损坏。如果你在测试你的恢复过程，那么你的恢复应该起作用，在大多数数据损失事件足够。修复不足时，您会过渡到恢复。您应该有一份覆盖数据恢复、数据恢复和数据损失的政策。这项政策应在此类活动之前及早制定，并经过领导审查批准，并传达给用户，以便他们知道预期会是什么。设定用户的期望非常重要：如果他们知道数据会在某些情景中被宣布丢失，他们比他们期待你们表现出英雄般的气质更有可能实施应用层面的保障。

> **数据回收过程**
>
> 失败最终会发生，即使失败概率是微小的。A *数据恢复*是直接从备份中重现数据，从典型的操作事故中恢复的例行，经过精心排练的过程。与之相对应的*数据恢复*则指只有在标准恢复机制失败或证明不足后，才采用非常的策略和重建努力来保存或重建数据。您的产品应该有一个数据回收过程，因为你真的不想在您第一次需要的时候发明这个过程。这可以和丢掉复制品和再复制一样简单，或者你可能使用工具来重建来自另一个来源的数据。有时你可以在闲暇时恢复，但有时会有一个很困难的最后期限—— 例如晚上 11 点 10 分，数据上你所做的分类将有助于事件响应者确定数据的重要性恢复的紧迫性以及最佳行动方针是否就是宣布它丢失

<!-- English original
Google’s internal Bigtable service uses the following data recovery policy:

> Infra Bigtable <a id="ref-id2424"></a>will perform data recovery to the fullest extent possible before declaring data loss, however data integrity is more important than data recovery, therefore we will not take any action that violates data integrity. When data recovery is complete we must be able to guarantee that a human has not compromised our users’ data. Any exceptions to this policy cannot be made unilaterally by Infra Bigtable and so will require appropriate approvals, with the exact approvals depending on circumstance, e.g., Dev or SRE VP approval, Customer approval, Legal approval.
-->

Google 内部 Bigtable 服务采用以下数据回收政策：

> effra Bigtable <a id="ref-id2424"></a> 在宣布数据丢失之前，将尽可能地进行数据回收，然而数据完整性比数据回收更重要，因此我们不会采取任何侵犯数据完整性的行动。数据恢复完成后，我们必须能够保证人类没有损害到用户的数据。这项政策的任何例外都不得由 Fra Bigtable 单方面作出，因此需要适当的批准，具体批准取决于具体情况，例如 Dev 或 SREVP 批准，客户批准，法律批准。

<!-- English original
This information is followed by a much longer explanation of what this means for Infra Bigtable SRE and Dev, and what it means for users. The sentence about humans compromising data is expanded upon in the longer explanation. To summarize, our source code is peer reviewed and our software is verifiably built and deployed, so we can give strong guarantees about data integrity and provenance. If humans are manually changing data in the recovery process, we lose those guarantees. Therefore, we prohibit manually changing data, even at the cost of losing that data, unless signed off on by people with the authority to make that decision and trade-off.
-->

这些信息之后会更长时间地解释这对 Infra Bigtable SRE 和 Dev 意味着什么，对用户意味着什么。关于人类损害数据的说法在较长的解释中有所扩展。概括地说，我们的源代码经过同行审查，我们的软件可以可核查地构建和部署，这样我们就可以对数据的完整性和来源给予有力的保证。如果人类在恢复过程中手动改变数据，我们失去了这些保证。因此，我们禁止人工改变数据，即使以失去数据为代价，除非有权力作出这一决定和权衡的人签字。

<!-- English original
Considerations to keep in mind when writing your policy include:

- Can you repair the data rather than restoring it (e.g., by rerunning a pipeline or by running specialized tooling designed for repair)? Your SLOs will be essential in determining whether repairing or restoring is the better response.
- Can you perform a partial restore?

- Can you minimize the loss in the data that has been written since the last backup was taken? E.g., if a bitflip has corrupted part of a file, can you extract the data before and after the bitflip? Google checksums individual records inside files to enable extraction of uncorrupted records from a corrupted file.
- If some data loss is unavoidable, how will the decision be made of which data to lose? E.g., if the choice is between losing some rows in a database completely versus rolling the entire database back to the last backup, who makes that decision, and what information will they need to make an informed decision?
- Does restoring a backup require taking the data source offline for the duration of the restore? Is that downtime acceptable?
- Is restoring the data more important than maintaining the security of the data? E.g., is it acceptable for engineers to examine the contents of the corrupted data to help understand the corruption?
- Can you debug or repair the corruption without breaking any laws or contractual agreements? E.g., if data needs to be moved to someone’s workstation for repair, does that violate guarantees about data locality or data provenance?
- Someone will eventually want to override the policy, and generally they will have a good reason—for example, if the value of the data that would be lost exceeds the legal or other costs of restoring it. Who has the authority to override the policy? Can the owner of the data agree that the policy can be bypassed, or does it require approval from legal and a VP or similar? Who will be available to provide that approval outside of business hours? Whose responsibility is it to obtain the approval—the owner of the data, the team running the storage service, or someone else entirely?
- Is engaging outside assistance, such as a data recovery specialist, an acceptable and viable option? If it is, does that affect how you handle the event? E.g., do you minimize writes to reduce the risk of overwriting data on hard disks?
- Is your data recovery tooling good enough that you can <a id="ref-id2425"></a><a id="ref-id2426"></a>honestly tell your users *we did everything we could*, or does the tooling need improvement?
-->

在制定政策时，需要考虑的包括：

- 您可以修复数据而不是恢复数据（例如，通过重运行一条管道或运行专门的工具来修复数据）吗？SLO 这对于确定修复或恢复是否是更好的反应至关重要。
- 你能做部分恢复吗？

- 你能把上次备份被拿走以来所写入的数据中的损失降到最低吗？例如，如果一个位点已损坏了文件的一部分，那么您能否在位点的前后提取数据？Google 校验和文件内的个人记录，以便能够从被损坏的文件中提取未损坏的记录。
- 如果某些数据损失是不可避免的，如何决定哪些数据损失？例如，如果选择是在数据库中完全失去一些行与将整个数据库回滚到最后备份之间，由谁作出这一决定，以及他们需要哪些信息来做出知情的决定？
- 恢复备份是否需要在恢复期间将数据源脱机？停机时间 是否可以接受？
- 恢复数据是否比维持数据的安全更重要？例如，工程师检查腐烂的数据内容以帮助理解腐化是否可以接受？
- 你能不违反任何法律或合同协议而调试或修复腐败吗？例如，如果数据需要移到某人的工作站进行修理，这是否违反了数据位置或数据来源的保证？
- 最终，有人会想推翻这项政策，而且一般来说，他们有很好的理由——例如，如果数据损失的价值超过恢复它的法律或其他费用。谁有权推翻政策？数据所有人能否同意可以绕过政策，或者它是否需要法律及一个 VP 或类似的许可？谁可在工作时间以外提供这种批准？获得批准的责任是谁——数据的所有者、管理存储服务的团队，还是完全由其他人负责？
- 聘请外部援助，如数据恢复专家，是否是一个可接受和可行的选择？如果是的话，这是否影响你处理事件的方式？例如，你是否将写作的最小化以减少硬盘上的数据覆盖的风险？
- 您的数据恢复工具是否足够好，以便您能够 <a id="ref-id2425"></a><a id="ref-id2426"></a> 诚实地告诉用户 *我们尽了一切所能*，还是工具需要改进 ？

<!-- English original
<a id="sec-59"></a>
-->

<a id="sec-59"></a>

<!-- English original
## Conclusion
-->

## 小结

<!-- English original
Data management is a complex area involving considerably more architectural layers, strategy, and discipline than might initially be expected. Effective data management is far more than a technical checklist; it is a fundamental commitment to the users who entrust their most sensitive information to our systems. As we have explored in this chapter, this responsibility spans a spectrum from navigating complex legal jurisdictions to engineering systems that satisfy the foundational tiers of the hierarchy of data needs: integrity, security, availability, and efficiency. Integrating these requirements into the design minimizes the cost of remediation. If someone is sailing from Ireland to New York, they want to find out they’re off course as soon as possible, rather than when they land in Florida.
-->

数据管理是一个复杂的领域，涉及比最初预期的建筑层、战略和纪律要多得多。有效的数据管理远不止是一份技术核对表；它也是对把最敏感信息委托给我们的系统的用户的一项基本承诺。正如我们在本章中所探讨的那样，这一责任涉及从导航复杂的法律管辖权到满足数据需求等级结构的基本层次的工程系统：完整性、安全性、可用性和效率。将这些要求纳入设计中，可以将补救费用降到最低。而非在佛罗里达登陆时。

<!-- English original
The choice of storage system will significantly affect the implementation of the software using it, and changing storage systems is a long and expensive undertaking. Your choice of storage system needs to be appropriate for your business requirements, and it must be capable of scaling to accommodate growth or have a clear and well-supported migration path to a system that will scale. The backup, replication, and recovery strategies supported by a storage system must be first-class considerations when evaluating it.
-->

储存系统的选择将严重影响使用该系统的软件的实施，而改变储存系统是一项长期和昂贵的工作。您选择的存储系统需要适合您的业务需求，它必须能够缩放以适应增长，或者有一条清晰且支持的迁移路径，以达到一个能够缩放的系统。在评价储存系统时，必须首先考虑储存系统支持的备份、复制和恢复战略。

<!-- English original
The core of a robust strategy lies in the shift from ad hoc reactive measures to proactive, SLO-driven planning. By defining clear Recovery Point Objectives, Restore Time Objectives, and Restore Window Objectives, teams can design architectures that align with actual business needs rather than arbitrary technical limits.
-->

强有力的战略的核心在于从临时性反应措施转向主动积极，SLO- 驱动的规划。通过定义明确的恢复点目标，恢复时间目标，恢复窗口目标，团队可以设计符合实际业务需要的架构，而不是任意的技术限制。

<!-- English original
Designing these systems requires balancing the day-to-day efficiency of optimized, “smart” backups against the resilient simplicity needed during a high-pressure restore. Operationally, teams must prepare for both routine, automated restores and the extraordinary engineering tactics of data recovery when standard safety nets fail. Even the most sophisticated backup plan is only as reliable as its last successful test.
-->

设计这些系统需要平衡优化后援的日常效率与高压恢复期间所需的弹性简便。在业务上，在标准安全网失效时，各团队必须准备例行的、自动的恢复和异常的工程技术，以进行数据回收。甚至最复杂的备份计划也只能像上次成功的测试一样可靠。

<!-- English original
Ultimately, failures are a statistical certainty at scale. Whether facing silent data corruption, operator error, or a catastrophic regional failure, the resilience of your service depends on a well-documented and leadership-approved data recovery strategy. By treating data management as a fundamental aspect of system design from the outset, organizations can safeguard their most valuable assets, maintain user trust, and ensure that they are never in the position of closing the stable door after the horse has bolted.
-->

归根结底，失败是统计的确定性。无论面对无声数据腐败，操作员错误，还是灾难性的区域故障，您服务的韧性取决于一个有详细记录和领导层批准的数据回收策略。通过从一开始就将数据管理视为系统设计的一个基本方面，各组织可以保障其最宝贵的资产，保持用户的信任，并确保它们永远无法在马栓紧后关闭稳定门。

<!-- English original
## Notes
-->

## 注释

<!-- English original
<a id="ref-id2331"></a>
<sup>[1](#ref-id2331-marker)</sup> For an analysis of the costs of a data breach, see Estefania Vergara Cobos and Selcen Cakir, [*A Review of the Economic Costs of Cyber Incidents*](https://oreil.ly/BKF-2) (World Bank, 2024). For information about the frequency of data breaches, see for example [Verizon’s Data Breach Investigations Reports](https://oreil.ly/VQB9z).
-->

<a id="ref-id2331"></a>
<sup>[1](#ref-id2331-marker)</sup> 关于数据破损成本分析，见 Estefania Vergara Cobos 和 Selcen Cakir，[*网络事件经济成本回顾*](https://oreil.ly/BKF-2)（世界银行，2024 年）。关于数据违反频率的信息，请参见[Verizon 的数据违反调查报告](https://oreil.ly/VQB9z) 。

<!-- English original
<a id="ref-id2355"></a>
<sup>[2](#ref-id2355-marker)</sup> The burden of generating test data (including images and videos) has been greatly reduced by AI.
-->

<a id="ref-id2355"></a>
<sup>[2](#ref-id2355-marker)</sup> 生成测试数据（包括图像和视频）的负担被大大减轻 AI。

<!-- English original
<a id="ref-id2357"></a>
<sup>[3](#ref-id2357-marker)</sup> Deloitte Digital, [“Milliseconds Make Millions”](https://oreil.ly/Ookrt), 2020.
-->

<a id="ref-id2357"></a>
<sup>[3](#ref-id2357-marker)</sup> Deloitte Digital，[“百万里士数”](https://oreil.ly/Ookrt)，2020. 德勤公司。

<!-- English original
<a id="ref-id2367"></a>
<sup>[4](#ref-id2367-marker)</sup> Siying Dong et al., [“Evolution of Development Priorities in Key-Value Stores Serving Large-Scale Applications: The RocksDB Experience”](https://oreil.ly/iIlsk), in *Proceedings of the 19th USENIX Conference on File and Storage Technologies* (2021).
-->

<a id="ref-id2367"></a>
<sup>[4](#ref-id2367-marker)</sup> 董思英等，[“在为大型应用服务的钥匙-价值商店中发展优先事项的演变：摇滚乐数据库的经验”](https://oreil.ly/iIlsk)，*USENIX 档案和存储技术会议议事录* （2021）。

<!-- English original
---

[← Previous](15-Capacity-Planning.md) · [Contents](00-00-Contents.md) · [Next →](17-00-Part-V-Resilient-Products-and-Emergent-Reliability.md)
-->
