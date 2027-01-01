{
  "title": "第 22 章　SRE：一种促进成功的文化",
  "heading": "第 22 章　SRE：一种促进成功的文化",
  "weight": 30,
  "translationKey": "seeking-sre/22-sre-as-a-success-culture",
  "source": "https://learning.oreilly.com/library/view/seeking-sre/9781491978856/ch22.html",
  "previous": "21-the-art-and-science-of-the-service-level-objective",
  "following": "23-sre-antipatterns"
}

> **机器翻译**：本页为机器翻译初稿，部分内容已校订。

<!-- English original
# Chapter 22. SRE as a Success Culture
-->

<!-- English original
<a id="ref-sre_as_a_success_culture"></a>
-->

<a id="ref-sre_as_a_success_culture"></a>

<!-- English original
<em>Kurt Andersen, LinkedIn</em>
-->

<em>Kurt Andersen，领英</em>

<!-- English original
<a id="ref-ch22.html0"></a><a id="ref-ch22.html1"></a>If you read much about the practices of Site Reliability Engineering (SRE) or the professional concerns discussed by site reliability engineers (also SRE), you could quickly gain the impression that the central concept is failure, or the results of failures, or having fewer failures, or avoiding failure in distributed computing systems. However, SRE is most productive and valuable when focused on achieving business success than when focused on preventing or mitigating failure. Peter Senge captured some of the key mental shifts that characterize site reliability engineering:
-->

<a id="ref-ch22.html0"></a><a id="ref-ch22.html1"></a>如果您阅读了很多关于 SRE (SRE) 实践或 SRE 工程师讨论的专业问题（也是 SRE）的信息，您可能会很快获得核心概念是失败、失败或失败的结果，或者更少的故障或避免分布式计算系统故障的印象。然而，SRE 在专注于实现业务成功时比专注于预防或缓解失败时最有成效和价值。Peter Senge 捕捉到了 SRE 特征的一些关键心理转变：

<!-- English original
> \[a\] shift of mind from seeing parts to seeing wholes, ... from reacting to the present to creating the future.<sup><a id="ref-ch22fn1-marker"></a>[1](#ref-ch22fn1)</sup>
-->

> \[A\] 思维从看到部分到看到整体，……从对现在的反应到创造未来。<sup><a id="ref-ch22fn1-marker"></a>[1](#ref-ch22fn1)</sup>

<!-- English original
Unlocking the full benefit of SRE involves cultural changes to empower teams to optimize the full-service life cycle toward successfully delivering the business metrics (service level) to delight their users. SRE teams and practices are most effective when aligned with a supportive corporate culture. To get the full value from the SRE work in your company, it is also important to ensure that site reliability is considered proactively throughout the life cycle of services—from ideation through retirement.
-->

释放 SRE 的全部好处涉及文化变革，使团队能够优化全方位服务的生命周期，以成功交付业务指标（服务水平）以使用户满意。SRE 团队和实践在与支持性的企业文化保持一致时最有效。为了从您公司的 SRE 工作中获得全部价值，确保站点可靠性在整个服务的整个生命周期中被积极考虑（从构思到退休）也很重要。

<!-- English original
<a id="ref-where_did_sre_come_fromquestion_mark"></a>
-->

<a id="ref-where_did_sre_come_fromquestion_mark"></a>

<!-- English original
## Where Did SRE Come From?
-->

## SRE 是从哪里来的？

<!-- English original
<a id="ref-ch22.html2"></a><a id="ref-ch22.html3"></a>The idea of SRE coalesced sometime around 2003 to 2007. This is roughly the same period when the idea of the <a id="ref-idm45637751051848"></a>“DevOps” movement came into being, and both originated in the tech sector of Silicon Valley. Although DevOps focuses on the leading edge of how to reliably create and deploy software into production, the companies that were the innovators for SRE already had effective practices which would be labeled Continuous Integration (CI) and Continuous Deployment (CD) today. With these fundamentals already in place, SRE practice was able to focus later in the value chain on customer benefit.
-->

<a id="ref-ch22.html2"></a><a id="ref-ch22.html3"></a>SRE 的想法在 2003 年到 2007 年的某个时候融合在一起。这大致与 <a id="ref-idm45637751051848"></a>“DevOps”运动的想法产生的同一时期，两者都起源于硅谷的科技领域。尽管 DevOps 专注于如何可靠地创建和部署到生产中的软件的领先优势，但作为 SRE 创新者的公司已经有有效的实践，这些实践将被标记为持续集成 (CI) 和持续部署 (CD)。有了这些基本面，SRE 实践就能够在价值链的后期关注客户利益。

<!-- English original
> SREs work at the intersection of software and systems engineering to sustain highly reliable and scalable distributed systems engineering and all of the necessary disciplines to support those practices.<sup><a id="ref-idm45637751048936-marker"></a>[2](#ref-idm45637751048936)</sup>
-->

> SRE 在软件和系统工程的交叉领域工作，以维持高度可靠和可扩展的分布式系统工程和支持这些实践的所有必要学科。<sup><a id="ref-idm45637751048936-marker"></a>[2](#ref-idm45637751048936)</sup>

<!-- English original
The complete ecosystem of any given product or service includes not just the utilities (equipment, software, third-party functions) that are used to provide the service, but also the data, other service providers, the users, and the complex interplay among all of those components. All of these components are in the purview of a mature SRE team. To accomplish their work, SREs rely on measurement and data rather than guesses or instinct, following <a id="ref-idm45637751037544"></a>Lord Kelvin’s dictum:
-->

任何给定产品或服务的完整生态系统不仅包括用于提供服务的实用程序（设备、软件、第三方功能），还包括用于提供服务的数据、其他服务提供商、用户以及所有这些组件之间的复杂相互作用。所有这些组件都在成熟的 SRE 团队的范围内。为了完成他们的工作，SRE 依赖于测量和数据，而不是猜测或本能，遵循 <a id="ref-idm45637751037544"></a> Kelvin 勋爵的格言：

<!-- English original
> When you can measure what you are speaking about, and express it in numbers, you know something about it; but when you cannot measure it, when you cannot express it in numbers, your knowledge is of a meagre and unsatisfactory kind; it may be the beginning of knowledge, but you have scarcely, in your thoughts, advanced to the stage of science, whatever the matter may be.<sup><a id="ref-ch22fn2-marker"></a>[3](#ref-ch22fn2)</sup>
-->

> 当你能衡量你在说什么，并用数字表达它时，你就会知道一些事情；但是当你无法衡量它时，当你无法用数字表达它时，你的知识是微不足道的、不令人满意的；这可能是知识的开始，但无论发生什么，你都没有在你的思想中进步到科学的阶段。<sup><a id="ref-ch22fn2-marker"></a>[3](#ref-ch22fn2)</sup>

<!-- English original
SRE uses measurement to define and track the adherence to Service-Level Objectives (SLOs) and leading indicators that are traditionally known as <a id="ref-idm45637751036136"></a>Key Performance Indicators (KPIs). It is still somewhat challenging to directly measure “user satisfaction,” but SREs are ultimately focused on increasing user satisfaction and business success through providing the right levels of reliability and responsiveness that allow the rest of the development teams to deliver a continuously improving feature set to the users.
-->

SRE 使用测量来定义和跟踪对服务等级目标 (SLO) 和传统上称为 <a id="ref-idm45637751036136"></a>关键性能指标 (KPI) 的领先指标的遵守情况。直接衡量“用户满意度”仍然有些挑战性，但 SRE 最终专注于通过提供正确的可靠性和响应能力水平来提高用户满意度和业务成功，使开发团队的其他成员能够为用户提供持续改进的功能集。

<!-- English original
<a id="ref-idm45637751033928"></a>Tim O’Reilly described SRE in [<em>WTF? What’s the Future and Why It’s Up to Us</em>](https://www.oreilly.com/tim/wtf-book.html) as “…its core \[is\] the practice of ‘debugging’ the disconnect between software development and operations…building new connective tissue.” This is particularly the case with regard to the complexities that arise as systems move from the domain of being complicated into being complex/chaotic as distributed architectures. Even though this characterization is true—SREs are highly capable of debugging complex distributed systems—that capability comes as a byproduct of focusing on entire system aggregates and, at the same time, being able to zoom in to critical minutiae that affect the behavior and performance of systems. In the most effective engagements, site reliability considerations are engineered into services from their initial conceptual stages just like [bugs are most cheaply fixed early in the software life cycle](https://www.researchgate.net/figure/255965523_IBM-System-Science-Institute-Relative-Cost-of-Fixing-Defects).
-->

<a id="ref-idm45637751033928"></a>Tim O'Reilly 在 [<em>WTF 中描述了 SRE？未来是什么以及为什么它取决于我们</em>](https://www.oreilly.com/tim/wtf-book.html)，因为“……它的核心\[是\]“调试”软件开发和运营之间的脱节的做法……建立新的结缔组织。” 尤其是当系统从复杂的领域转变为作为分布式架构的复杂/混乱的领域时，出现的复杂性尤其如此。尽管这种表征是正确的——SRE 能够调试复杂的分布式系统——这种能力是专注于整个系统聚合的副产品，同时能够放大到影响系统行为和性能的关键细节。在最有效的业务中，站点可靠性考虑因素是从其初始概念阶段设计到服务中的，就像 [bug 在软件生命周期的早期最便宜地固定](https://www.researchgate.net/figure/255965523_IBM-System-Science-Institute-Relative-Cost-of-Fixing-Defects)一样。

<!-- English original
SRE practices have arisen among groups and organizations supporting service delivery models that have been “born in the cloud.” The lifeblood of these organizations is the continuous delivery of online value. With an online service, users are impacted in near real time by changes to the system rather than being removed in both time and place via some intermediate software distribution mechanism. If the site is not “up” and performing correctly with adequate response speed, it is not being reliable and it is not delivering the intended benefit to the end users. This immediate or near-real-time feedback loop facilitates reliability engineering at a whole-site level. Rapid feedback for large-scale system behaviors enables a qualitatively different approach, analogous to the way that unit tests and Test-Driven Design (TDD) changed software engineering and increased the reliability of individual pieces of software. Reliability engineering is a broader discipline that encompasses safety disciplines. SRE practices, as applied to computing functions, are extending beyond their cloud-origin cultures to be implemented in other contexts, including critical internal-facing IT services, banking, manufacturing and other segments.<a id="ref-idm45637751031592"></a><a id="ref-idm45637751029528"></a>
-->

SRE 实践已经出现在支持“诞生于云”的服务交付模式的团体和组织中。这些组织的命脉是在线价值的持续传递。通过在线服务，用户会受到系统变化的近乎实时的影响，而不是通过一些中间软件分发机制在时间和地点被移除。如果网站没有“启动”并且以足够的响应速度正确运行，则它不可靠，也没有为最终用户提供预期的利益。这种即时或近乎实时的反馈回路促进了整个站点级别的可靠性工程。大规模系统行为的快速反馈提供了一种质量不同的方法，类似于单元测试和测试驱动设计 (TDD) 改变软件工程的方式，并提高了各个软件的可靠性。可靠性工程是一个更广泛的学科，涵盖安全学科。应用于计算功能的 SRE 实践正在超出其云源文化，以在其他环境中实施，包括关键的面向内部的 IT 服务、银行、制造业和其他细分市场。<a id="ref-idm45637751031592"></a><a id="ref-idm45637751029528"></a>

<!-- English original
<a id="ref-key_values_for_sre"></a>
-->

<a id="ref-key_values_for_sre"></a>

<!-- English original
## Key Values for SRE
-->

## SRE 的关键值

<!-- English original
<a id="ref-ch22.html4"></a>There are four key values for the practice of site reliability. Different organizations might phrase them slightly differently or have different relative rankings, but they are widely spread in the zeitgeist of the profession. Without establishing these as fundamental cultural values SRE will not exist in the way it is currently known. Just as [<em>Effective DevOps</em>](http://shop.oreilly.com/product/0636920039846.do) focused on the crucial importance of “building a culture of collaboration, affinity, and tooling at scale,” SRE is much more than a collection of techniques and practices. The techniques and practices organically grow out of core cultural values. Here are those fundamental values:
-->

<a id="ref-ch22.html4"></a>现场可靠性实践有四个关键值。不同的组织可能对它们的措辞略有不同或具有不同的相对排名，但它们在行业的时代精神中广泛传播。如果不将这些作为基本的文化价值观，SRE 将不会以目前已知的方式存在。正如 [<em>Effective DevOps</em>](http://shop.oreilly.com/product/0636920039846.do) 专注于“建立协作文化、亲和力和工具的规模”的关键重要性，SRE 不仅仅是一系列技术和实践。这些技术和实践从核心文化价值中有机地发展而来。以下是这些基本价值观：

<!-- English original
- Keeping the site up
- Empowering dev teams to “do the right thing”/distributed decision making
- Approaching operations as an engineering problem
- Achieving business success through promises made, measured, and fulfilled
-->

- 保持网站运行
- 授权开发团队“做正确的事”/分布式决策
- 将运营视为工程问题
- 通过做出、衡量和兑现的承诺来实现业务成功

<!-- English original
<a id="ref-site_up"></a>
-->

<a id="ref-site_up"></a>

<!-- English original
### Keeping the Site Up
-->

### 保持网站运行

<!-- English original
<a id="ref-ch22.html5"></a><a id="ref-ch22.html6"></a>For SRE teams, keeping the site (or website) “up” is the ultimate goal of all of their day-to-day work efforts. Although the use of the phrase “site up” and even the use of the term “site” within SRE hearkens back to the origins of the SRE practice, SRE work and skills are being employed on a growing basis to keep services, networks, internal and external-facing infrastructure, and products reliable. As “software is eating the world”<sup><a id="ref-idm45637751011000-marker"></a>[4](#ref-idm45637751011000)</sup> and capabilities that were once the province of custom silicon move to horizontally scaled general-purpose hardware complemented with the right software, SRE practices become more important than chipset design or assembling the right constellation of unique hardware. For the sake of terminology, I will stick with the term “site” (or “website”) in this chapter, but please read that term in a widely inclusive sense. Nothing constrains the value of SRE practices to the HTTP protocol.
-->

<a id="ref-ch22.html5"></a><a id="ref-ch22.html6"></a>对于 SRE 团队来说，保持网站（或网站）“向上”是他们所有日常工作的最终目标。尽管在 SRE 中使用“站点”一词甚至使用“站点”一词都可以追溯到 SRE 实践的起源，但越来越多的 SRE 工作和技能被用于保持服务、网络、内部和外部的基础设施和产品的可靠性。随着“软件正在吞噬世界”<sup><a id="ref-idm45637751011000-marker"></a>[4](#ref-idm45637751011000)</sup> 以及曾经是定制硅省份的功能，以水平扩展的通用硬件和正确的软件补充，SRE 实践变得比芯片组设计或组装正确的独特硬件星座更重要。为了术语的缘故，我将坚持本章中的“站点”（或“网站”）一词，但请以广泛的包容意义阅读该术语。没有任何限制 SRE 实践对 HTTP 协议的价值。

<!-- English original
As pointed out in “Gray Failure: The Achilles’ Heel of Cloud-Scale Systems”<sup><a id="ref-idm45637751000728-marker"></a>[5](#ref-idm45637751000728)</sup>, for modern websites, there can be a lot of nuance in what “up” means. Distributed systems can fail in catastrophic ways, such as the British Airways incident on May 27, 2017,<sup><a id="ref-idm45637751000360-marker"></a>[6](#ref-idm45637751000360)</sup> and further notes a week later,<sup><a id="ref-idm45637751009096-marker"></a>[7](#ref-idm45637751009096)</sup> but generally the influence of reliability engineering will serve to mitigate the impact into what might more appropriately be called “gray failures” or a “brown out” rather than a full “black out” outage. Some of the techniques that SREs use to keep as much as possible of the functionality operational include the following:
-->

正如“灰色失败：云尺度系统的致命弱点”<sup><a id="ref-idm45637751000728-marker"></a>[5](#ref-idm45637751000728)</sup>中所指出的，对于现代网站来说，“向上”的含义可能有很多细微差别。分布式系统可能会以灾难性的方式发生故障，例如 2017 年 5 月 27 日的英国航空公司事件，<sup><a id="ref-idm45637751000360-marker"></a>[6](#ref-idm45637751000360)</sup> 和进一步的说明，<sup><a id="ref-idm45637751009096-marker"></a>[7](#ref-idm45637751009096)</sup>，但通常可靠性工程的影响将有助于减轻影响 “灰色失败”或“超出”而不是完全“服务中断”中断。SRE 用于尽可能多地保持功能的可操作性的一些技术包括：

<!-- English original
- Isolated failure domains
- Redundant systems
- Graduated degradation of service under load
-->

- 孤立的故障域
- 冗余系统
- 负载下服务的分级降级

<!-- English original
<a id="ref-isolating_failure_domains"></a>
-->

<a id="ref-isolating_failure_domains"></a>

<!-- English original
#### Isolated failure domains
-->

#### 孤立的故障域

<!-- English original
<a id="ref-idm45637751004872"></a><a id="ref-idm45637751003752"></a><a id="ref-idm45637750994696"></a>If a site is built using a monolithic code base and with a single backing database, it will be vulnerable to a full “black-out” experience if any of those single points of failure experiences an outage. To guard against such a scenario, site reliability practices will segment the code (using either a microservice architecture or through functional segmentation across different failure domains) and also the underlying data store so that a failure in any critical component will not take everything down. Note that in this aspect, as in a variety of others, SRE is extending good software engineering practices to a “system” or more “macro” level. At each level, similar principles apply, but the tools that are available differ as the scale changes.
-->

<a id="ref-idm45637751004872"></a><a id="ref-idm45637751003752"></a><a id="ref-idm45637750994696"></a>如果一个站点是使用单一的代码库和一个单一的后备数据库构建的，如果其中任何一个故障点出现中断，它将容易受到完整的“服务中断”体验。为了防范这种情况，站点可靠性实践将对代码进行分割（使用微服务架构或跨不同故障域的功能分割）以及底层数据存储，因此任何关键组件的故障都不会使所有内容都被淘汰。请注意，在这方面，与其他各种其他方面一样，SRE 正在将良好的软件工程实践扩展到“系统”或更多“宏”级别。在每个级别，类似的原则适用，但可用的工具随着规模的变化而不同。

<!-- English original
<a id="ref-idm45637750993176"></a>Highly reliable system design includes a constant awareness to avoid single points of failure. As the use of horizontally scaled services across commodity hardware became more economical and commonplace than investing in “big iron,” distributed system principles became much more important to the proper execution of systems. Perhaps foremost among those principles is the conclusion drawn from the [fallacies of distributed computing](https://en.wikipedia.org/wiki/Fallacies_of_distributed_computing) that anything can fail at any time, even things that used to be considered, in simpler environments, rock solid. Working at scale has another consequence, too: problems affect only “1 in a million” are painfully frequent when dealing with hundreds of millions or billions of events. In such an environment, minimizing the losses from expected failures becomes a critical design guideline. The goal has to shift away from failure <em>avoidance</em> toward reducing or containing failure <em>impact</em>.
-->

<a id="ref-idm45637750993176"></a>高度可靠的系统设计包括持续的意识，以避免单点故障。随着跨商品硬件上横向扩展服务的使用变得比投资“大铁”变得更加经济和普遍，分布式系统原则对于系统的正确执行变得更加重要。也许这些原则中最重要的是从[分布式计算的谬误](https://en.wikipedia.org/wiki/Fallacies_of_distributed_computing)中得出的结论，即任何时候，即使是在更简单的环境中，任何东西都可能失败，即使是在更简单的环境中，坚如磐石的东西。大规模工作也有另一个后果：在处理数亿或数十亿事件时，问题仅影响“百万分之一”。在这样的环境中，最小化预期故障造成的损失成为关键的设计准则。目标必须从失败<em>避免</em>转向减少或包含故障<em>影响</em>。

<!-- English original
<a id="ref-redundant_systems"></a>
-->

<a id="ref-redundant_systems"></a>

<!-- English original
#### Redundant systems
-->

#### 冗余系统

<!-- English original
<a id="ref-idm45637750983832"></a><a id="ref-idm45637750981000"></a>Just like hardware teams have learned to employ multiple fallback redundancies, site reliability teams also employ redundancy to protect their sites. Redundancy can be through multiple locations, multiple copies of data, and multiple providers of services at every level of the stack, from Domain Name System (DNS) through Content Delivery Network (CDN).
-->

<a id="ref-idm45637750983832"></a><a id="ref-idm45637750981000"></a>就像硬件团队已经学会使用多个后备冗余一样，站点可靠性团队也使用冗余来保护他们的站点。冗余可以通过堆栈的每个级别的多个位置、多个数据副本和多个服务提供商，从域名系统 (DNS) 到内容交付网络 (CDN)。

<!-- English original
<a id="ref-graduated_degradation"></a>
-->

<a id="ref-graduated_degradation"></a>

<!-- English original
#### Graduated degradation
-->

#### 分级退化

<!-- English original
<a id="ref-idm45637750991368"></a><a id="ref-idm45637750990040"></a><a id="ref-idm45637750988888"></a>Not all features are equally important and not all users need to use the same sets of features. As part of engineering reliable performance, economic and business trade-offs can be made to ensure the most important features continue to operate while sacrificing less important features when there are problems within the environment. Ideally, well-designed boundaries exist between “sacrificial” systems and “essential” systems, and continuing to work with development teams to ensure that graceful degradation under failure conditions is a key function for site reliability teams.<a id="ref-idm45637750987464"></a><a id="ref-idm45637750976936"></a>
-->

<a id="ref-idm45637750991368"></a><a id="ref-idm45637750990040"></a><a id="ref-idm45637750988888"></a>并非所有功能都同样重要，并非所有用户都需要使用相同的功能集。作为工程可靠性能的一部分，可以进行经济和商业权衡，以确保最重要的功能继续运行，同时在环境中出现问题时牺牲不太重要的功能。理想情况下，“牺牲”系统和“必需”系统之间存在精心设计的边界，并继续与开发团队合作，以确保在故障条件下的优雅降级是站点可靠性团队的关键功能。<a id="ref-idm45637750987464"></a><a id="ref-idm45637750976936"></a>

<!-- English original
<a id="ref-empowering_teams_to_quotation_markdo_the"></a>
-->

<a id="ref-empowering_teams_to_quotation_markdo_the"></a>

<!-- English original
### Empowering Teams to “Do the Right Thing”
-->

### 授权团队“做正确的事”

<!-- English original
<a id="ref-idm45637750973816"></a><a id="ref-idm45637750972072"></a>SREs focus on the operation of distributed systems, and the best teams recognize that they themselves are also subject to the same stresses and failure modes that they work to manage in their sites. To achieve the “Holy Grail” of scaling their own teams and effectiveness, SREs need to strive toward both educating their development counterparts and empowering them to find the right information and make the right choices: fostering a shared ownership around the importance of “site up.” A lot of this happens by cultivating shared values as well as demonstrating the ongoing value that SRE teams bring to the table.
-->

<a id="ref-idm45637750973816"></a><a id="ref-idm45637750972072"></a>SRE 专注于分布式系统的操作，最好的团队认识到他们自己也受到与他们在网站中管理的相同的压力和失败模式的约束。为了实现扩展自己的团队和有效性的“圣杯”，SRE 需要努力教育他们的发展同行，并授权他们找到正确的信息并做出正确的选择：围绕“站点向上”的重要性培养共享所有权。很多这种情况是通过培养共享价值以及展示 SRE 团队带来的持续价值而发生的。

<!-- English original
When a company grows to have distinct development teams, the individual development teams usually end up being highly focused on the particular portion of the whole site “stack” for which they are responsible to deliver features. The rest of the stack will fade into a peripheral awareness, but for the SRE, the way in which the individual pieces of the site fit together and interoperate is fundamental. This important perspective is stewarded by SREs as individual teams make design decisions.
-->

当一家公司成长为拥有不同的开发团队时，各个开发团队通常最终会高度关注整个网站“堆栈”的特定部分，他们负责交付功能。堆栈的其余部分将逐渐消失在外围意识中，但对于 SRE 来说，站点的各个部分组合在一起和互操作的方式是至关重要的。当个别团队做出设计决策时，这一重要观点由 SRE 管理。

<!-- English original
By providing tooling frameworks to instrument and visualize site and individual (micro)service performance, SREs help the development teams to identify both good and bad aspects of their individual pieces of the website. With the right tools to facilitate observability as well as monitoring and alerting around the measurements, SREs enable developers to respond to how their code is performing in near real time with live user interactions. This enables rapid iteration toward the achievement of business goals for each component of the website or service.
-->

通过提供工具框架来仪器和可视化站点和个人（微）服务性能，SRE 帮助开发团队识别其各个网站的好坏方面。借助正确的工具来促进可观测性以及监控和告警周围的测量，SRE 使开发人员能够通过实时用户交互来响应他们的代码在近乎实时的情况下的表现。这使得能够快速迭代网站或服务的每个组件的业务目标。

<!-- English original
Giving development teams the capability to understand the effect of their pieces in the context of the whole is both fundamental to the effectiveness of the SRE teams and to promoting a culture of self-responsibility in which problems are not “thrown over the wall” in an oppositional us-versus-them dynamic.
-->

让开发团队能够在整体背景下了解他们的作品的效果，这对于 SRE 团队的有效性和促进一种自我责任文化的基础，在对立的美国与他们的动态中，问题不“被抛在墙上”。

<!-- English original
<a id="ref-approaching_operations_as_an_engineering"></a>
-->

<a id="ref-approaching_operations_as_an_engineering"></a>

<!-- English original
### Approaching Operations as an Engineering Problem
-->

### 将运营视为工程问题

<!-- English original
<a id="ref-ch22.html7"></a><a id="ref-ch22.html8"></a>Brian <a id="ref-idm45637750959400"></a>Koen describes engineering as follows:
-->

<a id="ref-ch22.html7"></a><a id="ref-ch22.html8"></a>Brian <a id="ref-idm45637750959400"></a>Koen 将工程描述如下：

<!-- English original
> pursuing a strategy for causing the best change in a poorly understood or uncertain situation within the available resources.<sup><a id="ref-ch22fn3-marker"></a>[8](#ref-ch22fn3)</sup>
-->

> 在可用资源中对了解不足或不确定的情况下进行最佳改变的战略。<sup><a id="ref-ch22fn3-marker"></a>[8](#ref-ch22fn3)</sup>

<!-- English original
Site reliability as a role has emerged to handle the complexity of modern distributed systems along with the near-real-time feedback loops that are enabled by online service delivery. Computer systems and networks used to be within the realm of personal comprehensibility—as reflected in the naming patterns that would encompass the entire group of machines within the span of the “seven dwarves.” As systems in aggregate grew from being treated like pets to the scale where they need to be managed more like a [herd of cattle](http://cloudscaling.com/blog/cloud-computing/the-history-of-pets-vs-cattle/), and now people are suggesting that they need to be considered even more transitory (or prolific) like [poultry](https://dzone.com/articles/cloud-computing-pets-cattle), the combinatorial complications have undertaken a phase change into being not just complicated, but complex.
-->

站点可靠性作为一个角色已经出现，用于处理现代分布式系统的复杂性以及在线服务交付启用的近实时反馈回路。计算机系统和网络过去常常在个人可理解性的范围内——这反映在“七个矮人”跨度内的整个机器组的命名模式中。随着系统从像宠物一样被对待到需要像[牛群](http://cloudscaling.com/blog/cloud-computing/the-history-of-pets-vs-cattle/)进行管理的规模，现在人们建议它们需要被认为是更短暂的（或多产的） [家禽](https://dzone.com/articles/cloud-computing-pets-cattle)，组合并发症使相变不仅复杂，而且复杂。

<!-- English original
<a id="ref-idm45637750955368"></a>Complex distributed systems do not necessarily respond in intuitive ways and require tooling to both expose inner state information as well as to exert control over the systems. Complex systems are also characterized by nonlinear effects, so tooling is critical for safe management of the larger systems. Only through this tooling can a team have any opportunity to handle the ever-expanding number of systems and software services that execute upon them, often coming into existence, performing activities for a short time, and then going away again while other services take their place.
-->

<a id="ref-idm45637750955368"></a>复杂的分布式系统不一定以直观的方式做出响应，并且需要工具来公开内部状态信息以及对系统进行控制。复杂的系统还具有非线性效应，因此工具对于较大系统的安全管理至关重要。只有通过这种工具，一个团队才能有机会处理不断扩大的系统和软件服务，这些服务经常出现，在短时间内执行活动，然后在其他服务取而代之时再次消失。

<!-- English original
This ever-shifting and growing landscape is why “engineering” is a key discipline for strategically working toward site reliability. <a id="ref-idm45637750945096"></a>As Dave Zwieback wrote in [<em>Beyond Blame</em>](http://shop.oreilly.com/product/0636920033981.do) (O’Reilly):
-->

这种不断变化和不断增长的格局是为什么“工程”是战略性地努力实现站点可靠性的关键学科的原因。<a id="ref-idm45637750945096"></a>正如 Dave Zwieback 在 [<em>Beyond Black</em>](http://shop.oreilly.com/product/0636920033981.do) 中所写的（O'Reilly）：

<!-- English original
> The root cause for both the functioning and malfunctions in all complex systems is impermanence (i.e., the fact that all systems are changeable by nature). Knowing the root cause, we no longer seek it, and instead look for the many conditions that allowed a particular situation to manifest. We accept that not all conditions are knowable or fixable.
-->

> 所有复杂系统中功能和故障的根本原因是无常（即所有系统本质上都是可变的）。知道根本原因，我们不再寻求它，而是寻找允许特定情况显现的许多条件。我们接受并非所有条件都是可知的或可修复的。

<!-- English original
<a id="ref-idm45637750942504"></a>Mathias Lafeldt summarized this “single root cause” as: “All things are compounded objects in a continuous change of condition.”<sup><a id="ref-ch22fn4-marker"></a>[9](#ref-ch22fn4)</sup>
-->

<a id="ref-idm45637750942504"></a>Mathias Lafeldt 总结了这个“单一根本原因”：“所有事物都是在不断变化的条件下的复合对象。”<sup><a id="ref-ch22fn4-marker"></a>[9](#ref-ch22fn4)</sup>

<!-- English original
The daily task for an SRE team is to deal with the inconstant nature of the systems that they support: a point-in-time snapshot gives one an impression of a solid network of interrelated services, but the reality is that the relationships between the services and even the composition of the services themselves are an ever-shifting matrix of changeable components. These changeable components are further obscured from true understanding by the nature of the human–computer interface and even basic physics.<sup><a id="ref-ch22fn5-marker"></a>[10](#ref-ch22fn5)</sup>
-->

SRE 团队的日常任务是处理他们支持的系统的不恒定性：时间点快照给人的印象是一个坚实的相互关联的服务网络，但现实情况是服务和服务本身的组成之间的关系是不断变化的可变组件的矩阵。这些可变的组件被人机界面甚至基本物理学的本质的真正理解进一步掩盖。<sup><a id="ref-ch22fn5-marker"></a>[10](#ref-ch22fn5)</sup>

<!-- English original
As described in the [<em>Stella Report</em>](https://stella.report) and shown in [Figure 28-1](28-sre-cognitive-work.md#ref-schematic_drawing_of_a_system_including_e) (also from the <em>Stella Report</em>), people are critically dependent upon the tools that they build to represent information about their systems. <a id="ref-idm45637750935288"></a>Tim O’Reilly describes this in <em>What the Future?</em> as follows:
-->

如[<em>Stella Report</em>](https://stella.report)和[图 28-1](28-sre-cognitive-work.md#ref-schematic_drawing_of_a_system_including_e)所示（也来自<em>Stella Report</em>）中所述，人们严重依赖他们构建的工具来表示有关其系统的信息。<a id="ref-idm45637750935288"></a>Tim O'Reilly 在<em>未来描述了这一点？</em>如下：

<!-- English original
> Every Silicon Valley firm builds two intertwined systems: the application that serves users, and a hidden set of applications that they use to understand what is happening so that they can continually improve their service.
-->

> 每个硅谷公司都构建了两个相互交织的系统：为用户服务的应用程序，以及他们用来了解正在发生的事情的一组隐藏应用程序，以便他们可以不断改进他们的服务。

<!-- English original
Building and maintaining the “hidden set of applications,” or tooling—which can ensure that an up-to-date mental model is readily available to everyone who needs it—is a significant function of the SRE team.<a id="ref-idm45637750931160"></a><a id="ref-idm45637750931992"></a>
-->

构建和维护“隐藏的应用程序集”或工具——这可以确保每个需要它的人都可以轻松获得最新的心理模型——是 SRE 团队的重要功能。<a id="ref-idm45637750931160"></a><a id="ref-idm45637750931992"></a>

<!-- English original
<a id="ref-business_success_through_promises_left_pa"></a>
-->

<a id="ref-business_success_through_promises_left_pa"></a>

<!-- English original
### Achieving Business Success Through Promises (Service Levels)
-->

### 以服务等级承诺保障业务成功

<!-- English original
<a id="ref-idm45637750927976"></a>All of the work that goes into SRE must be oriented toward the fundamental core business objectives and the contributing enablers for the achievement of those objectives, or it will be wasted. As <a id="ref-idm45637750926392"></a>Peter Drucker wrote:
-->

<a id="ref-idm45637750927976"></a>进入 SRE 的所有工作都必须面向基本的核心业务目标和实现这些目标的促成因素，否则将被浪费掉。正如<a id="ref-idm45637750926392"></a>Peter Drucker 写道：

<!-- English original
There is surely nothing quite so useless as doing with great efficiency something that should not be done at all.<sup><a id="ref-ch22fn6-marker"></a>[11](#ref-ch22fn6)</sup>
-->

没有什么比以高效率做一些根本不应该做的事情更无用的了。<sup><a id="ref-ch22fn6-marker"></a>[11](#ref-ch22fn6)</sup>

<!-- English original
Successful SRE teams both understand the business metrics and have developed frameworks of measurement that can help achieve those goals, supporting both site performance and usage patterns. <a id="ref-idm45637750922600"></a>The treatment of Service-Level Agreements (SLAs), objectives, and indicators covered in [<em>Site Reliability Engineering</em>](https://landing.google.com/sre/book/index.html) is probably the canonical framing of these topics. The most important aspects of service levels (agreements, objectives, and indicators) have to do with the alignment of objectives between the development teams and their SREs. The goal is for both groups to work together to define the targets, achieve them, and maintain performance on a daily basis, in spite of the ongoing evolution in site components and user demand.
-->

成功的 SRE 团队既了解业务指标，又开发了可以帮助实现这些目标的测量框架，支持站点性能和使用模式。<a id="ref-idm45637750922600"></a>[<em>SRE</em>](https://landing.google.com/sre/book/index.html)中涵盖的服务等级协议 (SLA)、目标和指标的处理可能是这些主题的规范框架。服务级别的最重要方面（协议、目标和指标）与开发团队与其 SRE 之间的目标一致性有关。尽管站点组件和用户需求不断发展，但目标是两组共同努力定义目标、实现目标并保持日常性能。

<!-- English original
Setting these benchmarks and then developing and executing plans to achieve them distinguishes SRE from other related disciplines such as software engineering. It is also the mechanism within the mantra: “Hope is not a plan.”
-->

设置这些基准，然后制定和执行计划以实现它们，将 SRE 与软件工程等其他相关学科区分开来。这也是咒语中的机制：“希望不是计划”。

<!-- English original
<a id="ref-progression_in_service_level_execution"></a>
-->

<a id="ref-progression_in_service_level_execution"></a>

<!-- English original
#### Progression in Service-Level Execution
-->

#### 服务级别执行的进展

<!-- English original
<a id="ref-idm45637750917448"></a><a id="ref-idm45637750916008"></a>Initial efforts at service-level monitoring often start because of contractual obligations. At this level, the SLAs are extrinsically driven and often reflect only gross measures such as availability or some components of response times. The monitoring is often highly selective or ad hoc, generating contractually mandated reports on a periodic basis and motivated by the desire to avoid financial penalties. Neither insight nor understanding of the service execution is an objective at this level of execution.
-->

<a id="ref-idm45637750917448"></a><a id="ref-idm45637750916008"></a>由于合同义务，服务水平监测的初步努力通常会开始。在这个层面，SLA 是外在驱动的，通常只反映诸如可用性或响应时间的某些组成部分等粗略度量。监测通常是高度选择性的或临时性的，定期生成合同强制性的报告，并出于避免经济惩罚的愿望。在这种执行级别上，对服务执行的洞察力和理解都不是目标。

<!-- English original
As an organization progresses, it will begin to understand the limitations of ad hoc SLA reporting and the mandatory measurements that support the reports, and will develop internally motivated SLOs that will begin to provide some insights about the execution characteristics of its services. Usually these SLOs will start by measuring parameters that are relatively easy to determine or measure.
-->

随着组织的进展，它将开始了解 Ad hoc SLA 报告的局限性以及支持报告的强制性衡量标准，并将发展内部动机 SLO，开始提供有关其服务执行特性的一些见解。通常，这些 SLO 将首先测量相对容易确定或测量的参数。

<!-- English original
More advanced organizations will develop a set of “leading indicators” or KPIs that will enable them to proactively respond to threats that can endanger the achievement of their SLOs as well as provide more nuanced understandings of how their services operate and depend on related services (internal or external). Over time, the continuous monitoring of KPIs and SLOs will provide a baseline from which experienced SRE teams can make educated inferences about the services that they support and the relationships with adjacent services throughout the entirety of their stacks.<a id="ref-idm45637750905032"></a>
-->

更先进的组织将制定一套“领先指标”或 KPI，使它们能够主动应对可能危及其 SLO 的威胁的威胁，并提供更微妙的了解其服务如何运作和依赖相关服务（内部或外部）。随着时间的推移，对 KPI 和 SLO 的持续监控将提供一个基线，经验丰富的 SRE 团队可以从中对他们支持的服务以及与整个堆栈中的相邻服务的关系做出有根据的推论。<a id="ref-idm45637750905032"></a>

<!-- English original
<a id="ref-critical_enabling_functions_of_sre"></a>
-->

<a id="ref-critical_enabling_functions_of_sre"></a>

<!-- English original
## Critical Enabling Functions of SRE
-->

## SRE 的关键启用功能

<!-- English original
<a id="ref-ch22.html9"></a><a id="ref-ch22.html10"></a>The achievement of service levels is a difficult task for organizations that do not have them ingrained as a cultural tenet. To support a service-level-oriented practice, SRE teams work across five pillars of practice:
-->

<a id="ref-ch22.html9"></a><a id="ref-ch22.html10"></a>对于那些没有根深蒂固作为文化原则的组织来说，实现服务水平是一项艰巨的任务。为了支持面向服务水平的实践，SRE 团队在五个实践支柱中工作：

<!-- English original
- Monitoring, metrics, and KPIs
- Incident management and emergency response
- Capacity planning and demand forecasting
- Performance analysis and optimization
- Provisioning, change management, and velocity
-->

- 监控、指标和 KPI
- 事件管理和应急响应
- 容量规划和需求预测
- 性能分析与优化
- 配置、变更管理和速度

<!-- English original
<a id="ref-monitoringcomma_metricscomma_and_kpis"></a>
-->

<a id="ref-monitoringcomma_metricscomma_and_kpis"></a>

<!-- English original
### Monitoring, Metrics, and KPIs
-->

### 监控、指标和 KPI

<!-- English original
<a id="ref-idm45637750898696"></a><a id="ref-idm45637750897240"></a><a id="ref-idm45637750896232"></a><a id="ref-idm45637750894776"></a><a id="ref-idm45637750893384"></a>As noted previously, if you can’t measure it, you really don’t understand whatever the “it” is. Having a robust set of metrics that relate to what really matters for the business (KPIs) is critical to developing service-level definitions and reporting against those definitions.
-->

<a id="ref-idm45637750898696"></a><a id="ref-idm45637750897240"></a><a id="ref-idm45637750896232"></a><a id="ref-idm45637750894776"></a><a id="ref-idm45637750893384"></a>如前所述，如果您无法衡量它，您真的不了解“它”是什么。拥有与业务 (KPI) 真正重要的一组强大的指标对于开发服务级别定义和针对这些定义进行报告至关重要。

<!-- English original
Because metrics are so fundamental to the practices of SRE, SRE teams will often be involved in the core enabling technologies within their companies or organizations that allow and encourage the larger development community to instrument their code in consistent reliable ways.
-->

由于指标对 SRE 的实践至关重要，因此 SRE 团队通常会参与其公司或组织内的核心支持技术，这些技术允许并鼓励更大的开发社区以一致可靠的方式来分析其代码。

<!-- English original
SREs are often also involved on the “export” end of the metrics pipelines in making the data visible and usable by whoever needs access to it, whether software engineers managing their own code or business executives needing high-level overviews.
-->

SRE 通常还涉及指标管道的“导出”端，以使需要访问数据的人（无论是管理自己的代码的软件工程师还是需要高级概述的业务主管）使数据可见和可用。

<!-- English original
<a id="ref-incident_management_and_emergency_respons"></a>
-->

<a id="ref-incident_management_and_emergency_respons"></a>

<!-- English original
### Incident Management and Emergency Response
-->

### 事件管理与应急响应

<!-- English original
<a id="ref-idm45637750888072"></a><a id="ref-idm45637750890936"></a><a id="ref-idm45637750885832"></a><a id="ref-idm45637750884472"></a>Because SRE teams are often at the intersection of multiple software development teams and involved with the system-level dynamics between different services, they play a key role in incident response. Often SREs will be involved in incident command and coordination roles, and their system-wide perspectives can be key to effective learnings in postmortem analysis following incidents. SRE teams can also help with the meta-task of ensuring an effective on-call function within the engineering teams such as with the open sourced [Iris and Oncall tools](https://engineering.linkedin.com/blog/2017/06/open-sourcing-iris-and-oncall) from LinkedIn SRE organization and integrating code commit responsibilities into a distributed response framework, as detailed in [this blog post](https://engineering.linkedin.com/blog/2018/01/project-star-streamlining-our-on-call-process).
-->

<a id="ref-idm45637750888072"></a><a id="ref-idm45637750890936"></a><a id="ref-idm45637750885832"></a><a id="ref-idm45637750884472"></a>因为 SRE 团队通常在多个软件开发团队的交汇处，并参与不同服务之间的系统级动态，因此它们在事件响应中起着关键作用。SRE 通常会参与事件指挥和协调角色，其全系统视角可能是事件后事后复盘分析中有效学习的关键。SRE 团队还可以帮助确保工程团队中有效的值班功能（例如使用 LinkedIn SRE 组织的开源 [iris 和值班工具](https://engineering.linkedin.com/blog/2017/06/open-sourcing-iris-and-oncall)）的元任务，并将代码提交责任整合到分布式响应框架中，如[本博文](https://engineering.linkedin.com/blog/2018/01/project-star-streamlining-our-on-call-process)中详述。

<!-- English original
<a id="ref-capacity_planning_and_demand_forecasting"></a>
-->

<a id="ref-capacity_planning_and_demand_forecasting"></a>

<!-- English original
### Capacity Planning and Demand Forecasting
-->

### 容量规划和需求预测

<!-- English original
<a id="ref-idm45637750879960"></a><a id="ref-idm45637750878376"></a><a id="ref-idm45637750877224"></a><a id="ref-idm45637750875832"></a>Frequently, software engineers will not understand exactly how their software is being used in practice. The gap between the designed usage and the actual usage can have huge effects and impacts on <a id="ref-idm45637750874744"></a>capital expenditures (CapEx) and <a id="ref-idm45637750872840"></a>operational expenditures (OpEx) to implement and maintain a service. SRE teams are well positioned to measure, report, and forecast both what the system can deliver (capacity) and, when looped into business discussions and ongoing design strategy, a sense of what future usage requirements will be (demand).
-->

<a id="ref-idm45637750879960"></a><a id="ref-idm45637750878376"></a><a id="ref-idm45637750877224"></a><a id="ref-idm45637750875832"></a>通常，软件工程师不会确切了解其软件在实践中的使用方式。设计用法和实际使用之间的差距会对 <a id="ref-idm45637750874744"></a> 资本支出 (CAPEX) 和 <a id="ref-idm45637750872840"></a> 运营支出 (OPEX) 实现和维护服务产生巨大影响和影响。SRE 团队可以很好地衡量、报告和预测系统可以提供的功能（容量），以及当循环到业务讨论和正在进行的设计策略时，了解未来的使用要求（需求）。

<!-- English original
<a id="ref-performance_analysis_and_optimization"></a>
-->

<a id="ref-performance_analysis_and_optimization"></a>

<!-- English original
### Performance Analysis and Optimization
-->

### 性能分析与优化

<!-- English original
<a id="ref-idm45637750869608"></a><a id="ref-idm45637750868168"></a><a id="ref-idm45637750867048"></a><a id="ref-idm45637750865384"></a>A big part of understanding capacity involves knowing how a service (or constellation of services) performs, both with and without stress (aka failure). With the measurement frameworks available to them, SREs are well equipped to assist their development partners to characterize the performance of services in aggregate and use their system-level point of view to suggest optimizations that can increase capacity or performance.
-->

<a id="ref-idm45637750869608"></a><a id="ref-idm45637750868168"></a><a id="ref-idm45637750867048"></a><a id="ref-idm45637750865384"></a>理解能力的很大一部分涉及了解服务（或服务群）的表现，无论有没有压力（也就是失败）。有了他们可用的测量框架，SRE 有能力帮助他们的开发合作伙伴全面描述服务的性能，并使用他们的系统级观点来建议可以提高容量或性能的优化。

<!-- English original
<a id="ref-provisioningcomma_change_managementcomma"></a>
-->

<a id="ref-provisioningcomma_change_managementcomma"></a>

<!-- English original
### Provisioning, Change Management, and Velocity
-->

### 配置、变更管理和速度

<!-- English original
<a id="ref-idm45637750862584"></a><a id="ref-idm45637750860584"></a><a id="ref-idm45637750859160"></a><a id="ref-idm45637750858040"></a><a id="ref-idm45637750856152"></a><a id="ref-idm45637750854760"></a>Although different organizations will have varying approaches to provisioning hardware and services and managing change within their environment, the SRE teams play a key role by improving automation whenever possible to maximize the velocity of change while preserving performance within the boundaries of the established service levels. Sometimes this means that SRE teams help to establish or strengthen CI/CD frameworks and pipelines or that they apply automation tooling ideas to “racking and stacking” or reliably operating warehouses and other logistical entities.
-->

<a id="ref-idm45637750862584"></a><a id="ref-idm45637750860584"></a><a id="ref-idm45637750859160"></a><a id="ref-idm45637750858040"></a><a id="ref-idm45637750856152"></a><a id="ref-idm45637750854760"></a>尽管不同的组织将有不同的方法来提供硬件和服务以及在其环境中管理变革，但 SRE 团队通过尽可能提高自动化来发挥关键作用，以最大限度地提高变革速度，同时保持已建立服务级别的性能。有时这意味着 SRE 团队有助于建立或加强 CI/CD 框架和管道，或者将自动化工具理念应用于“货架和堆叠”或可靠地运营仓库和其他物流实体。

<!-- English original
<a id="ref-idm45637750844552"></a>An equally important component of provisioning is tearing down (deprovisioning) obsolete services. Unfortunately, no one likes to plan for retirement (of their services) so the SRE teams, looking across the landscape of functions and services, are frequently the ones who have to push for the removal of the “walking dead”—zombie services with no effective engineering support that consume resources without contributing to the benefit of the business.<a id="ref-idm45637750843128"></a><a id="ref-idm45637750846200"></a>
-->

<a id="ref-idm45637750844552"></a>配置的一个同样重要的组成部分是拆除（取消配置）过时的服务。不幸的是，没有人愿意计划退休（他们的服务），因此 SRE 团队经常看到功能和服务的格局，往往是那些不得不推动移除“行尸走肉”的人——没有有效的工程支持的僵尸服务，这些服务会消耗资源而不为生意。<a id="ref-idm45637750843128"></a><a id="ref-idm45637750846200"></a>

<!-- English original
<a id="ref-phases_of_sre_execution"></a>
-->

<a id="ref-phases_of_sre_execution"></a>

<!-- English original
## Phases of SRE Execution
-->

## SRE 执行阶段

<!-- English original
<a id="ref-ch22.html11"></a><a id="ref-ch22.html12"></a>Many organizations will go through three or four major phases<sup><a id="ref-idm45637750841672-marker"></a>[12](#ref-idm45637750841672)</sup> as they implement the cultural shifts necessary to achieve a functional SRE practice that spans the full life cycle of the service. This progression follows a move from the reactive end of the value chain back toward the earlier phases of the service life cycle. As SRE teams become more effective along this spectrum, the quality of their interactions with corresponding development teams improves and their participation becomes more highly desired and sought after.
-->

<a id="ref-ch22.html11"></a><a id="ref-ch22.html12"></a>许多组织将经历三个或四个主要阶段<sup><a id="ref-idm45637750841672-marker"></a>[12](#ref-idm45637750841672)</sup>，因为它们实施了必要的文化转变，以实现跨越服务整个生命周期的功能性 SRE 实践。这种进展是在从价值链的反应端向服务生命周期的早期阶段转变的。随着 SRE 团队在这个范围内变得更加有效，他们与相应开发团队的互动质量得到了提高，他们的参与变得更加被人们追捧和追捧。

<!-- English original
<a id="ref-phase_1_firefightingsolidusreactive"></a>
-->

<a id="ref-phase_1_firefightingsolidusreactive"></a>

<!-- English original
### Phase 1: Firefighting/Reactive
-->

### 第一阶段：被动救火

<!-- English original
<a id="ref-idm45637750839384"></a><a id="ref-idm45637750838312"></a><a id="ref-idm45637750837128"></a>In the first phase, teams are starting from a reactive stance. Too many moving parts, overwhelming complexity, unexpected interactions that cascade in unanticipated ways lead the teams to feel like it will never again see the light of day, much less have a hope of being able to apply any “engineering” to a chaotic situation.
-->

<a id="ref-idm45637750839384"></a><a id="ref-idm45637750838312"></a><a id="ref-idm45637750837128"></a>在第一阶段，团队从反应性的姿势开始。太多的活动部分，压倒性的复杂性，意外的互动，以意想不到的方式级联，让团队觉得它永远不会再看到曙光，更不用说能够将任何“工程”应用到混乱的情况下。

<!-- English original
In this firefighting/reactive stage, teams have little recourse but to keep struggling to respond to each crisis while at the same time trying to reserve enough attention and energy to gain leverage within the untenable situation. Calling a halt to feature development so that teams can collectively focus on wrestling the bugs in the system down to a manageable level is one strategy for getting some relief. Teams can also be supplemented with extra personnel to help structure automation that can reduce the load of manual toil.
-->

在这个消防/反应阶段，团队几乎没有办法，只能继续努力应对每一次危机，同时试图保留足够的注意力和精力，以在无法持久的情况下获得影响力。呼吁停止功能开发，以便团队可以共同专注于将系统中的错误降低到可管理的水平是获得一些缓解的一种策略。团队还可以补充额外的人员，以帮助结构自动化，从而减少手动琐碎事务的负载。

<!-- English original
This phase can be the hardest one for a team to overcome because it requires a dual perspective: on one hand “keeping the lights on,” while at the same time building a new approach through automation and enabling adjacent teams.
-->

这一阶段可能是团队最难克服的阶段，因为它需要双重视角：一方面“保持灯亮”，同时通过自动化和支持相邻的团队来构建新的方法。

<!-- English original
Being reactive, this phase is also reflective of SRE teams that are engaged late in the process of releasing a new service. Perhaps they were called in to clean up the mess of a service that is already in production but performing badly, or perhaps the service is just about to go into production without having reliability engineered into it during the design phase.
-->

由于反应性，这一阶段也反映了在发布新服务的过程中参与较晚的 SRE 团队。也许他们被要求清理已经在生产中但性能很差的服务的混乱，或者服务即将投入生产，而在设计阶段却没有将可靠性设计进去。

<!-- English original
<a id="ref-phase_2_gatekeepers"></a>
-->

<a id="ref-phase_2_gatekeepers"></a>

<!-- English original
### Phase 2: Gatekeepers
-->

### 第二阶段：把关

<!-- English original
<a id="ref-idm45637750834920"></a><a id="ref-idm45637750832376"></a>As the crisis-driven approach wanes, and the team gets past the worst of the reactive toil, the gatekeeping phase of team evolution can happen. The temptation for SRE teams in this phase is to set themselves up as a gatekeeper, a single choke point through which changes to production systems must pass and be approved. At small scales, this can be mostly functional, but as scale increases, teams will be under growing pressure to get out of the way and must cede control by empowering the development teams to do the right thing. SREs in this stage need to become partners, not doors.
-->

<a id="ref-idm45637750834920"></a><a id="ref-idm45637750832376"></a>随着危机驱动的方法的减弱，团队克服了最糟糕的反应式琐碎事务，团队进化的守门阶段可能会发生。在这个阶段，SRE 团队的诱惑是将自己设置为一个看门人，一个单一的阻塞点，对生产系统的更改必须通过并获得批准。在小规模上，这可能主要是功能性的，但随着规模的增加，团队将承受越来越大的压力，让他们摆脱困境，必须通过授权开发团队做正确的事情来放弃控制权。在这个阶段，SRE 需要成为合作伙伴，而不是门。

<!-- English original
The gatekeeping phase is also a common next step for teams that are looking to become engaged with their dev partners earlier in the process. It can be implemented as a “launch control,” “operational readiness review,” or “release to production” process. Even though those terms can reflect positive engagement with the development teams, they most often indicate a gatekeeper mentality that can lock teams in an us-versus-them struggle. If SREs position themselves as the gatekeepers, this sets them in opposition to the feature teams and incentivizes feature teams to circumvent the process (and the SREs) whenever they interfere with the feature priorities.
-->

对于希望在此过程中尽早与开发合作伙伴互动的团队来说，把关阶段也是一个常见的下一步。它可以实施为“启动控制”、“运营准备审查”或“释放到生产”过程。尽管这些术语可以反映与开发团队的积极参与，但它们通常表明一种看门人的心态，可以将团队锁定在美国与他们的斗争中。如果 SRE 将自己定位为看门人，这将使他们与功能团队对立，并激励功能团队在他们干扰特征优先级时规避流程（和 SRE）。

<!-- English original
<a id="ref-phase_3_advocatessoliduspartners"></a>
-->

<a id="ref-phase_3_advocatessoliduspartners"></a>

<!-- English original
### Phase 3: Advocates/Partners
-->

### 第三阶段：倡导与协作

<!-- English original
<a id="ref-idm45637750826904"></a><a id="ref-idm45637750825640"></a><a id="ref-idm45637750816968"></a>By building jointly agreed-upon frameworks, such as the error budget concept explained in [<em>The SRE Book</em>,](https://landing.google.com/sre/book/index.html) [Chapter 3](https://landing.google.com/sre/book/chapters/embracing-risk.html), SREs are able to remove their teams from the critical path for service releases and rely on an objective measure. When everyone agrees on adhering to this measure, the SRE team is freed up to partner with the dev team(s) to help them achieve the agreed target and then to continue to meet it. The SRE team is also involved with continually evolving the components of the service measured to include all important aspects that impact the user experience.
-->

<a id="ref-idm45637750826904"></a><a id="ref-idm45637750825640"></a><a id="ref-idm45637750816968"></a>通过建立共同商定的框架，例如[<em>SRE Book</em>、](https://landing.google.com/sre/book/index.html)[第 3](https://landing.google.com/sre/book/chapters/embracing-risk.html) 章中解释的错误预算概念，SRE 能够将其团队从服务发布的关键路径并依赖于客观的衡量标准。当每个人都同意遵守这一措施时，SRE 团队可以与开发团队合作，帮助他们实现商定的目标，然后继续实现它。SRE 团队还参与不断发展的服务组件，以包括影响用户体验的所有重要方面。

<!-- English original
The partner phase sees SRE teams involved much earlier in the development process for upcoming services. They work to ensure that the designs consider reliability in their architecture and build defenses against the most likely or expensive failures.
-->

合作伙伴阶段让 SRE 团队更早地参与到即将到来的服务的开发过程中。他们致力于确保设计考虑其架构的可靠性，并为最有可能或昂贵的故障建立防御。

<!-- English original
SRE teams become much more effective because the engagement is less antagonistic with the dev teams, and design changes that are introduced early are less expensive to implement and provide longer-term value. Teams often have much higher satisfaction among their members because they feel that their work is valued by their partners. The SRE team has become an important contributor rather than being viewed as the “cleanup crew” or a gatekeeping roadblock. SRE services become sought after by the dev teams who recognize this value.
-->

SRE 团队变得更加有效，因为参与度与开发团队的对立不那么对立，而早期引入的设计更改实现并提供更长期的价值的成本更低。团队通常对他们的成员有更高的满意度，因为他们觉得他们的工作受到合作伙伴的重视。SRE 团队已成为重要的贡献者，而不是被视为“清理人员”或看门路障。SRE 服务受到认可的开发团队的追捧。

<!-- English original
<a id="ref-phase_4_catalytic"></a>
-->

<a id="ref-phase_4_catalytic"></a>

<!-- English original
### Phase 4: Catalytic
-->

### 第四阶段：推动变革

<!-- English original
<a id="ref-idm45637750812216"></a><a id="ref-idm45637750819976"></a>The final stage for SREs to operate within their organizations is in a catalytic role. Just as a chemical catalyst facilitates reactions and can guide the process of those reactions, SREs serve to consult with development teams, bringing a consistent mindfulness of the business goals, reliability, and security into the full life cycle of every service component. SREs should be involved from conception through decommissioning of every service and help to provide the right tools so that the development teams are intimately familiar with the effects that their code has on the overall site or service function.
-->

<a id="ref-idm45637750812216"></a><a id="ref-idm45637750819976"></a>SRE 在其组织内运作的最后阶段是发挥催化作用。正如化学催化剂促进反应并指导这些反应的过程一样，SRE 与开发团队协商，将业务目标、可靠性和安全性的一致正念带入每个服务组件的整个生命周期。SRE 应该从构思到每个服务的退役，并帮助提供正确的工具，以便开发团队非常熟悉他们的代码对整个站点或服务功能的影响。

<!-- English original
Executing SRE at this level provides the greatest leverage for the SRE teams, enabling their influence to scale beyond their headcount increase. SRE engagement with the dev teams has moved fully into a “pull” model with dev teams seeking SRE input rather than the Phase 1 and 2 “push” model that is usually imposed by management. Voluntary, value-based engagement is more enjoyable for all of the participants and sustains a virtuous circle of ongoing benefit to the company both internally and externally.
-->

在这个级别执行 SRE 为 SRE 团队提供了最大的影响力，使他们的影响力能够超出他们的人数增加。SRE 与开发团队的参与已完全转变为“拉动”模式，开发团队《探寻 SRE》 输入，而不是通常由管理层强加的第 1 阶段和第 2 阶段“推送”模式。对所有参与者来说，自愿的、基于价值的参与更令人愉快，并为公司内部和外部维持了持续利益的良性循环。

<!-- English original
<a id="ref-complications_of_differing_phases"></a>
-->

<a id="ref-complications_of_differing_phases"></a>

<!-- English original
### Complications of Differing Phases
-->

### 各阶段面临的问题

<!-- English original
<a id="ref-idm45637750822968"></a>Teams in different phases of execution have significantly different priorities and allocate their attention in very different ways. This can cause a lot of friction because teams will seem to be speaking different languages. It is important to understand a team’s context in order to avoid misunderstandings. If a Phase 4 team talks to a Phase 1 team about engaging during the design phase with their development counterparts, the Phase 1 team is likely to consider that completely unrealistic.
-->

<a id="ref-idm45637750822968"></a>处于不同执行阶段的团队的优先级明显不同，并以非常不同的方式分配他们的注意力。这可能会引起很多摩擦，因为团队似乎会说不同的语言。了解团队的背景以避免误解非常重要。如果第 4 阶段团队与第 1 阶段团队讨论在设计阶段与开发同行的互动，第一阶段团队可能会认为这是完全不现实的。

<!-- English original
From discussions with a variety of people across the industry, it appears that there are few shortcuts that can enable a team to leap from the fires of Phase 1 to the bliss of Phase 4 without progressively growing through the various stages of engagement. With high-level management support, it is possible for SRE teams to engage only in Phase 3 and above engagements, but even then, it requires significant fortitude to withhold support from struggling development teams. This fortitude is usually only found in fairly mature SRE organizations who have experienced the benefits of engaging with willing development partners.<a id="ref-idm45637750806152"></a><a id="ref-idm45637750795896"></a>
-->

从与业内各种人的讨论中，似乎很少有捷径可以使团队从第一阶段的大火跳到第四阶段的幸福，而无需通过各个阶段的逐步增长。有了高层次的管理支持，SRE 团队就可以只参与第 3 阶段及以上的活动，但即便如此，它也需要极大的毅力来阻止陷入困境的开发团队的支持。这种坚韧通常只在经历了与愿意的发展伙伴接触的好处的相当成熟的 SRE 组织中才能找到。<a id="ref-idm45637750806152"></a><a id="ref-idm45637750795896"></a>

<!-- English original
<a id="ref-focus_on_the_details_of_success"></a>
-->

<a id="ref-focus_on_the_details_of_success"></a>

<!-- English original
## Focus on the Details of Success
-->

## 专注于成功的细节

<!-- English original
<a id="ref-idm45637750800248"></a>Having a holistic view of each service as well as the overall site, understanding aspects of networking and system performance that are taken for granted by most feature-oriented developers, and being able to develop and execute on plans for mitigating risk to a site and its services are all daily aspects of SRE. The most effective SREs epitomize a growth mindset.<sup><a id="ref-ch22fn7-marker"></a>[13](#ref-ch22fn7)</sup> SREs need to be able to analyze problems in the context of the bigger picture of the business metrics that are relevant. Like rock climbers or alpinists, they need to be able to take issues that appear to be insurmountable and work to overcome them step by step. SREs also need to be able to uncover and solve the problems that turn up around the edges of all of the [leaky abstractions](https://www.joelonsoftware.com/2002/11/11/the-law-of-leaky-abstractions/) that most of the development teams don’t want to know or worry about—all in pursuit of site reliability. If the site is not “up,” nothing else much matters. Business success for an online service relies fundamentally on the effective work and the continual focus on site reliability through engineering attention and skill while features that delight the users are brought into being.<a id="ref-idm45637750803896"></a><a id="ref-idm45637750802536"></a>
-->

<a id="ref-idm45637750800248"></a>全面了解每个服务和整个站点，了解大多数面向功能的开发人员认为理所当然的网络和系统性能方面，以及能够开发和执行以降低对网站及其服务的风险的计划，这些都是 SRE 的日常方面。最有效的 SRE 体现了成长心态。<sup><a id="ref-ch22fn7-marker"></a>[13](#ref-ch22fn7)</sup> SRE 需要能够在相关的业务指标的更大图景中分析问题。像攀岩者或登山者一样，他们需要能够解决看似无法克服的问题，并努力逐步克服这些问题。SRE 还需要能够发现和解决大多数开发团队不想知道或担心的所有 [泄漏抽象](https://www.joelonsoftware.com/2002/11/11/the-law-of-leaky-abstractions/) 的边缘出现的问题——所有这些都是为了追求网站的可靠性。如果网站没有“向上”，其他都不重要。在线服务的商业成功基本上依赖于有效的工作和通过工程注意力和技能不断关注站点可靠性的功能，同时让用户感到高兴的功能。<a id="ref-idm45637750803896"></a><a id="ref-idm45637750802536"></a>

<!-- English original
<a id="ref-further_reading-id00008"></a>
-->

<a id="ref-further_reading-id00008"></a>

<!-- English original
## Further Reading
-->

## 延伸阅读

<!-- English original
1. Victor Chircu, [“Understanding the 8 fallacies of Distributed Systems”](http://www.simpleorientedarchitecture.com/8-fallacies-of-distributed-systems/).
2. Carol Dweck at TEDxNorrkoping, [“The power of believing that you can improve”](https://www.ted.com/talks/carol_dweck_the_power_of_believing_that_you_can_improve).
3. Carol Dweck, [“What Having a ‘Growth Mindset’ Actually Means”](https://hbr.org/2016/01/what-having-a-growth-mindset-actually-means), Harvard Business Review.
4. Senge, Peter M. (1990) <em>The Fifth Discipline. The Art and Practice of the Learning Organization</em>. London: Random House.
5. McChrystal, Stanley (2015). <em>Team of Teams: New Rules of Engagement for a Complex World.</em> New York: Penguin Group.
6. The paradigm shift to view SRE as focused on success rather than failure parallels the change in other industries, such as air traffic management; see Erik Hollnagel et al. [“From Safety-I to Safety-II: A White Paper”](https://www.skybrary.aero/bookshelf/books/2437.pdf). EUROCONTROL 2013.
-->

1. Victor Chircu，[“了解分布式系统的 8 个谬误”](http://www.simpleorientedarchitecture.com/8-fallacies-of-distributed-systems/)。
2. Carol Dweck 在 TEDxNorrkoping，[“相信你可以改进的力量”](https://www.ted.com/talks/carol_dweck_the_power_of_believing_that_you_can_improve)。
3. Carol Dweck，[“拥有‘成长心态’实际上意味着什么”](https://hbr.org/2016/01/what-having-a-growth-mindset-actually-means)，哈佛商业评论。
4. Senge, Peter M. (1990) <em>第五个学科。学习组织的艺术与实践</em>。伦敦：兰登书屋。
5. 麦克里斯特尔，斯坦利 (2015)。<em>团队团队：复杂世界的新参与规则。</em> 纽约：企鹅集团。
6. 将 SRE 视为专注于成功而不是失败的范式转变与其他行业的变革相似，例如空中交通管理；参见 Erik Hollnagel 等人。[“从安全 I 到安全-II：白皮书”](https://www.skybrary.aero/bookshelf/books/2437.pdf)。2013 年欧洲控制

<!-- English original
<a id="ref-idm45637750780104"></a>
-->

<a id="ref-idm45637750780104"></a>

<!-- English original
## Contributor Bio
-->

## 贡献者经历

<!-- English original
Kurt Andersen started his career dealing with big data at NASA’s Jet Propulsion Laboratory. He’s been involved with shared standards since the early ’90s instigating the PERL DBD/DBI specification and now works on various IETF standards. Kurt is currently the senior individual contributor for the Product SRE team at LinkedIn. He also works as one of the program committee chairs for the [Messaging, Malware, and Mobile Anti-Abuse Working Group](http://www.M3AAWG.org). He has spoken at M3AAWG, Velocity, SREcon, and SANOG on reliability, authentication, and security.
-->

Kurt Andersen 的职业生涯始于 NASA 的喷气推进实验室处理大数据。自 90 年代初以来，他一直在参与共享标准，以制定 Perl DBD/DBI 规范，现在可以使用各种 IETF 标准。Kurt 目前是 LinkedIn 产品 SRE 团队的高级个人贡献者。他还担任 [消息、恶意软件和移动反滥用工作组的项目委员会主席之一](http://www.M3AAWG.org)。他曾在 M3AAWG、Velocity、Srecon 和 Saog 就可靠性、身份验证和安全性发表过演讲。

<!-- English original
## Notes
-->

## 注释

<!-- English original
<a id="ref-ch22fn1"></a><sup>[1](#ref-ch22fn1-marker)</sup> Senge, Peter M. (1990). <em>The Fifth Discipline: The Art and Practice of the Learning Organization</em>. London: Random House.
-->

<a id="ref-ch22fn1"></a><sup>[1](#ref-ch22fn1-marker)</sup> 森格，彼得 M. (1990)。<em>第五学科：学习组织的艺术与实践</em>。伦敦：兰登书屋。

<!-- English original
<a id="ref-idm45637751048936"></a><sup>[2](#ref-idm45637751048936-marker)</sup> Tim O’Reilly, [<em>WTF? What’s the Future and Why It’s Up to Us</em>](https://www.oreilly.com/tim/wtf-book.html)
-->

<a id="ref-idm45637751048936"></a><sup>[2](#ref-idm45637751048936-marker)</sup> Tim O’Reilly，[<em>wtf？未来是什么以及为什么取决于我们</em>](https://www.oreilly.com/tim/wtf-book.html)

<!-- English original
<a id="ref-ch22fn2"></a><sup>[3](#ref-ch22fn2-marker)</sup> Lecture on “Electrical Units of Measurement” (May 3, 1883), published in [<em>Popular Lectures</em>](https://archive.org/stream/popularlecturesa01kelvuoft#page/73/mode/1up%7C)[, Vol. I, p. 73](https://archive.org/stream/popularlecturesa01kelvuoft#page/73/mode/1up%7C).
-->

<a id="ref-ch22fn2"></a><sup>[3](#ref-ch22fn2-marker)</sup> 关于“电测量单位”的讲座（1883 年 5 月 3 日），发表于 [<em>热门讲座</em>](https://archive.org/stream/popularlecturesa01kelvuoft#page/73/mode/1up%7C)[，卷。我，P。73](https://archive.org/stream/popularlecturesa01kelvuoft#page/73/mode/1up%7C)。

<!-- English original
<a id="ref-idm45637751011000"></a><sup>[4](#ref-idm45637751011000-marker)</sup> Marc Andreessen \[paywall\], [“Why Software Is Eating The World”](https://www.wsj.com/articles/SB10001424053111903480904576512250915629460), republished at [Andreessen Horowitz](https://a16z.com/2016/08/20/why-software-is-eating-the-world/).
-->

<a id="ref-idm45637751011000"></a><sup>[4](#ref-idm45637751011000-marker)</sup> Marc Andreessen \[Paywall\]，[“为什么软件正在吞噬世界”](https://www.wsj.com/articles/SB10001424053111903480904576512250915629460)，在 [Andreessen Horowitz](https://a16z.com/2016/08/20/why-software-is-eating-the-world/) 中转载。

<!-- English original
<a id="ref-idm45637751000728"></a><sup>[5](#ref-idm45637751000728-marker)</sup> Peng Huang, Chuanxiong Guo, Lidong Zhou, Jacob R. Lorch, Yingnong Dang, Murali Chintalapati, Randolph Yao, [“Gray Failure: The Achilles’ Heel of Cloud-Scale Systems”](https://www.microsoft.com/en-us/research/wp-content/uploads/2017/06/paper-1.pdf)
-->

<a id="ref-idm45637751000728"></a><sup>[5](#ref-idm45637751000728-marker)</sup> 黄鹏、郭川雄、周立东、Jacob R. Lorch、英农当、Murali Chintalapati、Randolph Yao，[“灰色失灵：云尺度的阿喀琉斯之跟系统”](https://www.microsoft.com/en-us/research/wp-content/uploads/2017/06/paper-1.pdf)

<!-- English original
<a id="ref-idm45637751000360"></a><sup>[6](#ref-idm45637751000360-marker)</sup> Jude Karabus, [“BA’s ‘global IT system failure’ was due to ‘power surge’”](http://www.theregister.co.uk/2017/05/27/ba_it_systems_failure_down_to_power_supply_issue/).
-->

<a id="ref-idm45637751000360"></a><sup>[6](#ref-idm45637751000360-marker)</sup> Jude Karabus，[“BA 的‘全球 IT 系统故障’是由于‘电涌’”](http://www.theregister.co.uk/2017/05/27/ba_it_systems_failure_down_to_power_supply_issue/)。

<!-- English original
<a id="ref-idm45637751009096"></a><sup>[7](#ref-idm45637751009096-marker)</sup> Gareth Corfield, [“BA IT systems failure: Uninterruptible Power Supply was interrupted”](https://www.theregister.co.uk/2017/06/02/british_airways_data_centre_configuration/).
-->

<a id="ref-idm45637751009096"></a><sup>[7](#ref-idm45637751009096-marker)</sup> Gareth Corfield，[“BA IT 系统故障：不间断电源中断”](https://www.theregister.co.uk/2017/06/02/british_airways_data_centre_configuration/)。

<!-- English original
<a id="ref-ch22fn3"></a><sup>[8](#ref-ch22fn3-marker)</sup> [Cited by John Allspaw: Koen, Billy V. (1985). <em>Definition of the Engineering Method</em>. Washington, DC: American Society for Engineering Education, p. 5](https://www.kitchensoap.com/2017/08/12/multiple-perspectives-on-technical-problems-and-solutions/).
-->

<a id="ref-ch22fn3"></a><sup>[8](#ref-ch22fn3-marker)</sup> [John Allspaw 引用：Koen, Billy V. (1985)。<em>工程方法的定义</em>。华盛顿特区：美国工程教育协会，p。5](https://www.kitchensoap.com/2017/08/12/multiple-perspectives-on-technical-problems-and-solutions/)。

<!-- English original
<a id="ref-ch22fn4"></a><sup>[9](#ref-ch22fn4-marker)</sup> Lafeldt, Mathias. (2017). [“Impermanence: The Single Root Cause”](https://medium.com/production-ready/impermanence-the-single-root-cause-bd9ebadf1e8e), Medium.com.
-->

<a id="ref-ch22fn4"></a><sup>[9](#ref-ch22fn4-marker)</sup> 拉菲尔特，马蒂亚斯。（2017）。[“无常：单一根本原因”](https://medium.com/production-ready/impermanence-the-single-root-cause-bd9ebadf1e8e)，medium.com。

<!-- English original
<a id="ref-ch22fn5"></a><sup>[10](#ref-ch22fn5-marker)</sup> [Watch Grace Hopper illustrate a nanosecond](https://www.youtube.com/watch?v=JEpsKnWZrJ8). <a id="ref-idm45637750934328"></a> Understanding the state of a computer system that executes multiple instructions per nanosecond when your view of that system is an indeterminate length of time removed from the real execution means that the interface through which you come to understand the system is, at best, seeing “through a glass darkly.”
-->

<a id="ref-ch22fn5"></a><sup>[10](#ref-ch22fn5-marker)</sup> [观看 Grace Hopper 说明纳秒](https://www.youtube.com/watch?v=JEpsKnWZrJ8)。<a id="ref-idm45637750934328"></a> 了解每纳秒执行多条指令的计算机系统的状态，当您对该系统的看法是从实际执行中移除的不确定时间长度时，您了解系统的接口充其量只是“透过玻璃”看待。

<!-- English original
<a id="ref-ch22fn6"></a><sup>[11](#ref-ch22fn6-marker)</sup> [Drucker, Peter F. (1963). “Managing for Business Effectiveness,” Harvard Business Review.](https://hbr.org/1963/05/managing-for-business-effectiveness)
-->

<a id="ref-ch22fn6"></a><sup>[11](#ref-ch22fn6-marker)</sup> [德鲁克，彼得 F. (1963)。“管理业务有效性”，哈佛商业评论。](https://hbr.org/1963/05/managing-for-business-effectiveness)

<!-- English original
<a id="ref-idm45637750841672"></a><sup>[12](#ref-idm45637750841672-marker)</sup> See Benjamin Purgason’s presentation, [“The Evolution of Site Reliability Engineering”](https://www.usenix.org/conference/srecon18asia/presentation/purgason) for more on the subject.
-->

<a id="ref-idm45637750841672"></a><sup>[12](#ref-idm45637750841672-marker)</sup> 有关该主题的更多信息，请参阅 Benjamin Purgason 的演示文稿 [“SRE 的演变”](https://www.usenix.org/conference/srecon18asia/presentation/purgason)。

<!-- English original
<a id="ref-ch22fn7"></a><sup>[13](#ref-ch22fn7-marker)</sup> Dweck, Carol. (2007). <em>Mindset: The New Psychology of Success</em>, updated edition. New York: Ballantine Books; [<em>https://hbr.org/2016/01/what-having-a-growth-mindset-actually-means</em>](https://hbr.org/2016/01/what-having-a-growth-mindset-actually-means) or [<em>https://mindsetonline.com/</em>](https://mindsetonline.com/)
-->

<a id="ref-ch22fn7"></a><sup>[13](#ref-ch22fn7-marker)</sup> 德维克，卡罗尔。（2007）。<em>心态：成功的新心理学</em>，更新版。纽约：芭蕾舞书籍；[<em>https://hbr.org/2016/01/what-having-a-growth-mindset-actually-means</em>](https://hbr.org/2016/01/what-having-a-growth-mindset-actually-means)或 [<em>https://mindsetonline.com/</em>](https://mindsetonline.com/)
