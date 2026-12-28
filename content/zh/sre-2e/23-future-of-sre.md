{
  "title": "第 23 章　SRE 的未来",
  "heading": "第 23 章　SRE 的未来",
  "weight": 36,
  "translationKey": "sre-2e/23-future-of-sre",
  "original": false,
  "math": false,
  "previous": "22-sre-in-diverse-environments",
  "following": "appendix-a-calculating-the-roi-of-training-investment"
}

> **机器翻译**：本页为机器翻译初稿，部分内容已校订。 [参与人工审校](https://github.com/YAPDS/sre_guide/issues/36)

<!-- English original
# Chapter 23. Future of SRE
-->


<!-- English original
<a id="ref-ch23"></a>
-->

<a id="ref-ch23"></a>

<!-- English original
*By Matt Zelesko*
-->

*作者：Matt Zelesko*

<!-- English original
Throughout this book, we’ve explored a number of transitions. Transitions are nothing new—Google specifically, and the technology industry generally, have embraced and thrived through many of them. Frequently, the ultimate outcome looked very different from what we thought it would at the outset. With this in mind, we look into the future of SRE with a sense of humility. It’s not possible to fully predict what will come, but we can make an informed guess about what’s not likely to change about the SRE practice and what we suspect definitely will.
-->

全书讨论了多次转型。对 Google 和整个科技行业而言，转型早已是常态。我们经历过不少变革，也在其中取得了发展。最终的结果往往与起初的预想大不相同。因此，展望 SRE 的未来时，我们也要承认预测的局限。尽管无法预知一切，我们仍可以根据已有经验判断，SRE 实践的哪些方面可能保持不变，哪些方面很可能发生变化。

<!-- English original
<a id="sec-1"></a>
-->

<a id="sec-1"></a>

<!-- English original
## What Won’t Change
-->

## 哪些方面不会改变

<!-- English original
First, reliability <a id="ref-id2953"></a>remains as important as ever. In fact, the importance of reliability is *increasing* as the world becomes ever more reliant on technology. The products and infrastructure provided by Google and other innovative organizations are becoming increasingly critical to the daily lives of billions of users and to organizations globally. This means that our infrastructure is becoming *societal infrastructure* to governments, nongovernmental organizations, companies, and people around the world. We don’t take this responsibility lightly—it is central to our culture and our intention that “Google just works.” If we project forward, it is reasonable to assume that this global reliance will continue to increase (and perhaps dramatically), yet expectations will remain the same. As complexity grows, our approaches to reliability will change, but our mission will not.
-->

首先，可靠性<a id="ref-id2953"></a>一如既往地重要。随着全世界越来越依赖技术，可靠性也变得*更加重要*。无论是数十亿用户的日常生活，还是世界各地组织的运作，都越来越离不开 Google 和其他创新组织提供的产品与基础设施。我们的基础设施正在成为各国政府、非政府组织、企业和个人赖以运作的*社会基础设施*。

我们认真对待这份责任。让「Google 的服务正常运转」是我们文化的核心，也是我们努力实现的目标。展望未来，全球用户和组织对这些基础设施的依赖很可能继续加深，甚至大幅增加。人们对可靠性的期望会保持不变。随着系统日益复杂，我们保障可靠性的方法会变，使命依然如故。

<!-- English original
Second, we fully expect that humans will remain involved in the practice of SRE and the broader work of delivering reliable systems and products. As AI capabilities expand at pace, we view stewardship of our production systems as a collaboration between humans and AI. At present, our human SREs continue to perform most production changes, often with an AI companion. We expect that over time, the division of work between humans and AI will shift, with AI taking on more of the investigation, detection, mitigation, and post-incident response. At the same time, our most complex problems are often novel, don’t follow previously understood patterns, and are best solved by humans. We expect that will be the case for the foreseeable future. As this book has shown, many aspects of SRE go beyond production management and incident response, and human judgment continues to be essential there as well.
-->

其次，人仍将参与 SRE 实践，也会继续参与交付可靠的系统和产品。AI 的能力正在迅速扩展，我们将由人和 AI 共同管理生产系统。目前，大多数生产变更仍由站点可靠性工程师执行，AI 经常在旁协助。随着分工逐步变化，AI 会承担更多调查、检测、缓解故障影响和事件后续处置工作。

最复杂的问题往往是我们首次遇到的，已有的模式很难解释它们。由人来解决这类问题通常最合适，在可预见的未来也很可能如此。本书已经展示了 SRE 在生产系统管理和事件响应之外的许多工作，这些工作同样离不开人的判断。

<!-- English original
<a id="sec-2"></a>
-->

<a id="sec-2"></a>

<!-- English original
## What Is Transforming
-->

## 哪些方面正在改变

<!-- English original
Transitions involve transformations of many kinds, from process to platform to culture. We are hitting a major inflection point in SRE, and we need to rethink how we scale production while also striving to keep things simple. From abstracting away complexity to embracing agentic workflows, we are focused on making reliability the easy and default choice for our teams.
-->

转型涉及流程、平台和文化的多方面变革。SRE 正处在一个重要转折点。我们需要重新思考如何扩大生产系统的规模，同时尽量降低复杂度。无论是通过抽象隐藏复杂细节，还是采用智能体工作流，目标都是让团队轻松采用可靠的做法，并把这些做法设为默认选项。

<!-- English original
<a id="sec-3"></a>
-->

<a id="sec-3"></a>

<!-- English original
### Shift Left Turns Into Shift Down
-->

### 从左移到下移

<!-- English original
The desire to “shift left” elements<a id="ref-id2954"></a> of the product lifecycle has generated considerable discussion and led to many valuable outcomes. Shifting left ensures that domains such as quality, reliability, and security are addressed earlier in the product lifecycle, where issues can be resolved faster and at lower cost. That said, shifting left can also add considerable complexity and cognitive load to software development teams, which must now be experts not only in software development but also in quality, reliability, and security. This quickly becomes intractable even at small scale, and more so at the scale of large software companies.
-->

把产品生命周期中的一些工作「左移」<a id="ref-id2954"></a>，引发了广泛讨论，也带来了许多有价值的成果。左移意味着在产品生命周期的更早阶段处理质量、可靠性和安全性问题，这时解决问题通常更快、成本也更低。

左移也可能给软件开发团队增加不少复杂度和认知负担。开发团队既要精通软件开发，也要熟悉质量、可靠性和安全等领域。这种负担即使在小规模团队中也很快就难以承受，在大型软件公司尤为突出。

<!-- English original
This is why we have<a id="ref-id2955"></a> invested in platforms that allow us to “shift down” rather than “shift left” (see [“Platform Engineering”](18-Platform-Engineering-in-SRE.md#ref-ch18_platform_engineering) and Richard Seroter’s blog post on [shifting down](https://oreil.ly/_vByy)). Shifting down focuses on offloading these infrastructure and operational burdens onto the underlying platform. Instead of requiring developers to be full-stack experts who manage everything from Kubernetes configurations to network policies, organizations are encouraged to build or use platforms that abstract these complexities away, allowing developers to focus primarily on writing application code.
-->

为此，我们投入资源建设平台<a id="ref-id2955"></a>，把这些工作「下移」到平台层（参见[平台工程](18-platform-engineering-in-sre.md#ref-ch18_platform_engineering)和 Richard Seroter 关于[下移](https://oreil.ly/_vByy)的文章）。下移的重点是让底层平台承担基础设施和运维工作。组织可以建设或采用能够封装复杂细节的平台，由平台处理 Kubernetes 配置、网络策略等事项，让开发人员专注于编写应用代码。

<!-- English original
At its core, this strategy leverages managed services and opinionated frameworks that have best practices baked in by default. Converging on common runtime frameworks and platforms for rollouts, observability, and capacity management means the platform can handle the heavy lifting of scaling, availability, and compliance. By treating platforms as internal products that support engineers rather than new concepts they must master, we foster a more sustainable and innovative engineering culture while also making compliance with our production principles the easy choice (see [“Google’s Principles for Reliability and Resilience”](17-Designing-for-Resilience.md#ref-ch17_google_s_principles_for_reliability_and_resilience)).
-->

这种做法的核心是采用托管服务和内置最佳实践的框架。统一运行时框架、发布工具、可观测性工具和容量管理平台后，平台就可以承担扩缩容、保障可用性和满足合规要求等繁重任务。

我们把平台当作服务工程师的内部产品，尽量减少使用者需要掌握的新概念。这样既能培养更可持续、更鼓励创新的工程文化，也能让团队更容易遵循我们的生产环境准则。参见 [Google 的可靠性与韧性原则](17-designing-for-resilience.md#ref-ch17_google_s_principles_for_reliability_and_resilience)。

<!-- English original
<a id="sec-4"></a>
-->

<a id="sec-4"></a>

<!-- English original
### Risk as a Leading Indicator of Reliability
-->

### 将风险作为可靠性的先行指标

<!-- English original
Traditionally, SRE has focused <a id="ref-id2956"></a>on availability as a key reliability indicator, forming the basis for many SLIs and SLOs. This hasn’t always been the best approach, because availability is a trailing indicator of reliability: it is impacted when something goes wrong and the system is not available. However, the availability of a system is a manifestation of the inherent risk in the system and its dependencies. If we can identify that risk, we can start to understand the *leading* indicators of reliability rather than relying on the trailing ones.
-->

SRE 历来将可用性<a id="ref-id2956"></a>视为衡量可靠性的关键指标。许多服务等级指标（SLI）和服务等级目标（SLO）都以可用性为基础。这个做法有其局限。可用性是可靠性的滞后指标，系统出故障并变得不可用时，可用性才会下降。

系统的可用性反映了系统本身及其依赖项的固有风险。如果能识别这些风险，我们就能找到可靠性的*先行指标*，在故障发生前了解可靠性面临的风险。

<!-- English original
Identifying risks can be done in a number of ways. For example, in the spirit of the continuous improvement culture of SRE, every incident—and every near miss—contains lessons that can alert us to risks in our systems. A good postmortem does not just identify the action items required to detect, mitigate, and prevent similar incidents in the future. A good postmortem should also include a catalog of the risks discovered.
-->

识别风险有多种方法。按照 SRE 持续改进的理念，每起事件和每次险些酿成故障的情况，都能帮助我们发现系统中的风险。一份好的事后复盘应明确今后发现类似事件、缓解影响和防止事件重演所需的行动项，还应列出这次发现的风险。

<!-- English original
There are also proactive ways to identify risk. [Chapter 12](12-Safety-Engineering-for-SRE-with-STPA-and-CAST.md#ref-ch12) discusses STPA as a means for identifying systemic risks, and we expect application of this and similar methods to increase in the future. AI has the potential to identify risk through inspection of both design and architecture documents and source code, and we are seeing encouraging early results from this approach.
-->

我们也可以主动识别风险。[第 12 章](12-safety-engineering-for-sre-with-stpa-and-cast.md#ref-ch12)介绍了如何用系统理论过程分析（STPA）识别系统性风险。我们预计，未来会有更多团队采用这类方法。AI 也有望通过审阅设计文档、架构文档和源代码来识别风险，初步结果令人鼓舞。

<!-- English original
Once risks have been identified, they need to be cataloged and stored. We created a taxonomy, inspired by the [Software Engineering Institute’s taxonomy-based risk identification and approach](https://oreil.ly/5-86j), to classify them. Once we have a common classification scheme and a repository of risks, we can begin the process of systematically reducing them. The taxonomy is valuable in this context because it allows us to map impactful incidents to common categories, revealing recurring patterns and opportunities for improvement. For example, an analysis of this sort led us to conclude that many incidents were due to improper responses to overload, which encouraged us to build overload protections into our core RPC systems. This response to a widespread systemic risk made all Google systems better by default.
-->

识别风险后，我们需要把它们分类并记录下来。我们参考[软件工程研究所基于分类法的风险识别方法](https://oreil.ly/5-86j)，制定了一套风险分类体系。有了统一的分类标准和风险库，我们就能着手系统地降低风险。把影响较大的事件归入相应类别，可以看出反复出现的问题，并找到改进机会。

例如，一次这样的分析发现，许多事件源于系统对过载处理不当。为此，我们把过载防护机制内置到核心远程过程调用（RPC）系统中。这项改动解决了一类广泛存在的系统性风险，让所有 Google 系统默认都能受益。

<!-- English original
While identification and mitigation of common risks are largely manual processes today, AI will greatly accelerate both of them in the future.
-->

目前，识别常见风险和缓解其影响主要靠人工。未来，AI 将大幅加快这两项工作。

<!-- English original
<a id="sec-5"></a>
-->

<a id="sec-5"></a>

<!-- English original
### Evolving the Practice of SRE with AI
-->

### 借助 AI 改进 SRE 实践

<!-- English original
It is difficult to overstate <a id="ref-ai_sreevolv"></a>the impact that AI is already having on the practice of SRE. [Chapter 21](21-How-AI-Supports-SRE.md#ref-ch21) discussed some of the ways we are employing AI to elevate our practice across the hierarchy of production health. No other development is likely to have more impact than the introduction of AI agents into our production environments and the shift to agentic production.
-->

AI 已经深刻改变了 SRE 实践<a id="ref-ai_sreevolv"></a>。[第 21 章](21-how-ai-supports-sre.md#ref-ch21)介绍了我们如何用 AI 改进生产系统健康度各层面的工作。其中，最可能带来深远影响的是把 AI 智能体引入生产环境，逐步转向由智能体参与的生产运维。

<!-- English original
Over the last year, we have witnessed a profound transition from dialog-based interactions with LLMs to agents. Agentic workflows have already transformed the software development process, and they will transform production management just as quickly. We are transitioning from a human-centric to a human-supervised model. It’s not inconceivable that orders of magnitude more code will be created, resulting in orders of magnitude more production changes. To scale tools and processes to this new reality, we need to rethink everything, with agents at the center.
-->

过去一年，我们见证了从与大语言模型（LLM）对话到使用智能体的深刻转变。智能体工作流已经改变了软件开发流程，也会同样迅速地改变生产运维。我们正从以人工操作为主转向由人监督。

未来，生成的代码量可能增长几个数量级，生产变更的数量也可能随之增长几个数量级。为了让工具和流程跟上这个规模，我们需要围绕智能体重新设计工作方式。

<!-- English original
All this change marks an inflection point for SRE. To channel Marshall Goldsmith, “What got us here won’t get us there.”<sup><a id="ref-id2957-marker"></a>[1](#ref-id2957)</sup> What will? Well, to start:
-->

这些变化标志着 SRE 来到了一个转折点。借用马歇尔·戈德史密斯的话，「带我们走到今天的做法，无法带我们走到下一站。」<sup><a id="ref-id2957-marker"></a>[1](#ref-id2957)</sup> 接下来，可以从以下几方面着手。

<!-- English original
**New solutions for release volume and velocity**
-->

**应对更大的发布量和更快的发布节奏**

<!-- English original
In the face of dramatic increases in the volume of code being produced, a key question emerges: how will we get all that code into production? If we adhere to our current release processes and velocity, the number of changes in each release will explode, increasing the risk of each release and making it more difficult to identify root causes and perform rollbacks. We must develop new, massively pipelined ways to release many smaller changes, which is a challenge at Google’s scale.
-->

代码量大幅增长，带来了一个关键问题。我们怎么把这些代码部署到生产环境？如果沿用现有发布流程和节奏，每次发布包含的变更就会激增。这会增加单次发布的风险，也让排查根本原因和执行回滚变得更困难。我们需要建立能够大规模运行的发布流水线，将众多变更拆成更小的批次发布。在 Google 的规模下，这并不容易。

<!-- English original
**Larger service landscape**
-->

**服务体系进一步扩大**

<!-- English original
Agentic software development promises not just that dramatically more code will be produced, but also that dramatically more systems will populate the overall service landscape. As the number of systems grows, so does the complexity of dependency management. AI also makes creating new tools far easier, meaning many teams will build tools to address their specific use cases. The resulting proliferation and potential for duplication will present a significant obstacle to SRE’s goal of standardization. Innovation in dependency management, tool tracking, and standardization will be required to manage this increased complexity.
-->

智能体辅助的软件开发有望大幅增加代码产出，整个服务体系也将容纳更多系统。系统越多，依赖管理就越复杂。AI 也让创建新工具容易得多，许多团队会据此开发满足自身需求的工具。工具大量增加，还可能出现重复建设，这会给 SRE 推动标准化带来很大阻力。要应对这些复杂性，我们需要改进依赖管理、工具登记和跟踪，并探索新的标准化方法。

<!-- English original
**From specialist to generalist**
-->

**从专精某一领域到具备全局架构视角**

<!-- English original
While an SRE superpower is to see across product and systems boundaries when solving issues or architecting reliability, SREs remain specialized in certain domains. Specialization is required due to the scale and complexity of some of the domains, especially at the lower layers of our infrastructure. As we shift to agentic production, SREs will have less direct knowledge of the systems being deployed, but their more general understanding of the principles of reliability will enable them to direct agents toward those goals.
-->

站点可靠性工程师的一项长处，是能跨越产品和系统的边界解决问题，并从全局设计可靠性。实际工作中，他们仍会专攻某些领域。部分领域规模庞大、技术复杂，尤其是底层基础设施，因此需要专门的技术积累。随着智能体更多地参与生产运维，工程师对正在部署的具体系统会少一些直接了解。凭借对可靠性原则的广泛理解，他们仍能指导智能体实现可靠性目标。

<!-- English original
SRE has a long history of innovation to change the practice of reliability engineering. In fact, the first edition of this book made it clear that a key responsibility for an SRE is to “automate themselves out of a job”—to apply technology and automation to eliminate manual and repetitive parts of our work. In a world where AI has the potential to transform the employment landscape across many industries, this mantra has broader implications.
-->

SRE 长期以来都在通过创新改进可靠性工程实践。本书第一版就明确指出，站点可靠性工程师的一项重要职责是「用自动化让自己失业」。这句话的意思是用技术和自动化消除工作中需要手动完成的重复任务。如今，AI 可能改变许多行业的就业格局，这句口号也有了更广泛的含义。

<!-- English original
We choose to take a view of the future that is based on abundance. As Demis Hassabis, CEO of Google DeepMind, recently stated: “Assuming we steward AGI safely and responsibly into the world, and we are trying to play our part in that, then we should enter an era of radical abundance. It would bring incredible productivity and prosperity for society and, perhaps for the first time in human history, we wouldn’t view things in the world as zero-sum.”<sup><a id="ref-id2958-marker"></a>[2](#ref-id2958)</sup>
-->

我们选择从资源和机会将更加充裕的角度看待未来。Google DeepMind 首席执行官德米斯·哈萨比斯（Demis Hassabis）最近说过，「如果我们能以安全、负责任的方式让通用人工智能（AGI）进入社会，而我们正在为此尽一份力，那么我们有望迎来一个前所未有的丰裕时代。它将为社会带来惊人的生产力和繁荣。也许，人类将第一次不再把世界上的事情看成零和博弈。」<sup><a id="ref-id2958-marker"></a>[2](#ref-id2958)</sup>

<!-- English original
So while it is important to consider the impact AI might have on SRE, and on society more generally, we choose to lean into a future of abundance. Rather than SREs automating themselves out of jobs, we believe that we will be automating ourselves *into* jobs. The SRE role will look different in the future, much as the role today looks different than it did when the first edition of this book came out. Still, many of the traits of a great SRE remain the same: strong curiosity, broad technical expertise, and great judgment. The future will include less toil, less on-call, and more autonomy. But what is really exciting is that the future of SRE will allow us to spend much more time on what SRE does best: reliability <a id="ref-id2959"></a>engineering at scale, enabling reliability by default, ensuring that our systems “just work.”
-->

我们需要认真考虑 AI 可能对 SRE 乃至整个社会产生的影响。与此同时，我们也愿意迎接一个更加丰裕的未来。我们相信，自动化会让站点可靠性工程师腾出手来，*承担新的工作*。这个岗位的职责会继续变化，就像今天的职责已经和本书第一版问世时不同一样。优秀的站点可靠性工程师依然需要旺盛的好奇心、广博的技术知识和出色的判断力。

未来，工程师要处理的琐碎事务和承担的值班工作都会减少，工作中的自主空间也会更大。最令人期待的是，我们将有更多时间专注于 SRE 最擅长的工作<a id="ref-id2959"></a>。我们可以在大规模环境中开展可靠性工程，把可靠性内建到系统中，让系统默认就能可靠运行。

<!-- English original
## Notes
-->

## 注释

<!-- English original
<a id="ref-id2957"></a>
<sup>[1](#ref-id2957-marker)</sup> Marshall Goldsmith and Mark Reiter, *What Got You Here Won’t Get You There: How Successful People Become Even More Successful* (Hachette Books, 2007).
-->

<a id="ref-id2957"></a>
<sup>[1](#ref-id2957-marker)</sup> 马歇尔·戈德史密斯（Marshall Goldsmith）、马克·赖特（Mark Reiter），*What Got You Here Won’t Get You There: How Successful People Become Even More Successful*（Hachette Books，2007 年）。

<!-- English original
<a id="ref-id2958"></a>
<sup>[2](#ref-id2958-marker)</sup> Steve Rose, [“Demis Hassabis on Our AI Future: ‘It’ll Be 10 Times Bigger than the Industrial Revolution—and Maybe 10 Times Faster’”](https://oreil.ly/GvLpf), *The Guardian* (2025).
-->

<a id="ref-id2958"></a>
<sup>[2](#ref-id2958-marker)</sup> 史蒂夫·罗斯（Steve Rose），[《德米斯·哈萨比斯谈 AI 的未来——其影响将是工业革命的十倍，速度也可能快十倍》](https://oreil.ly/GvLpf)，《卫报》（2025 年）。

<!-- English original
---

[← Previous](22-SRE-in-Diverse-Environments.md) · [Contents](00-00-Contents.md) · [Next →](Appendix-A-Calculating-the-ROI-of-Training-Investment.md)
-->
