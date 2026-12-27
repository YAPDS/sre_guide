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

整个书中，我们探索了一些过渡。转型并不是什么新事物——具体来说——Google，技术工业通过其中的许多行业得到了接受和繁荣。最终结果往往与我们最初的想法大不相同。以此为念，我们以谦虚的心思展望未来 SRE。无法完全预测未来会怎样，但我们可以对 SRE 实践和我们所怀疑的绝对会怎样，做出明智的猜测。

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

首先，可靠性<a id="ref-id2953"></a>仍然一如既往重要。事实上，可靠性的重要性是*增加*，因为世界越来越依赖技术。Google 和其他创新组织提供的产品和基础设施，对数十亿用户的日常生活和全球各组织越来越至关重要。这意味着我们的基础设施正在成为*社会基础设施* 给各国政府、非政府组织、公司和全世界人民。我们并不轻视这一责任 — — 对我们的文化来说，以及我们的意图是“Google 公正奏效 ”。如果我们预测未来，可以合理地假设这种全球依赖性将继续增加（或许会急剧增加），但期望将保持不变。随着复杂性的提高，我们处理可靠性的方法将发生变化，但我们的任务不会改变。

<!-- English original
Second, we fully expect that humans will remain involved in the practice of SRE and the broader work of delivering reliable systems and products. As AI capabilities expand at pace, we view stewardship of our production systems as a collaboration between humans and AI. At present, our human SREs continue to perform most production changes, often with an AI companion. We expect that over time, the division of work between humans and AI will shift, with AI taking on more of the investigation, detection, mitigation, and post-incident response. At the same time, our most complex problems are often novel, don’t follow previously understood patterns, and are best solved by humans. We expect that will be the case for the foreseeable future. As this book has shown, many aspects of SRE go beyond production management and incident response, and human judgment continues to be essential there as well.
-->

第二，我们完全期望人类将继续参与 SRE 的实践和提供可靠系统和产品的更广泛工作。随着 AI 能力以速度扩张，我们认为管理我们的生产系统是人类和 AI 之间的一种协作。目前，我们的人类 SRE 继续进行大多数生产变化，经常有一个 AI 的伴奏。我们期望，随着时间的推移，人类和 AI 之间的分工将会转变，AI 承担更多的调查，侦测，缓解，以及后事件响应。也不要遵循先前所理解的规律，最好由人类来解决。我们期望在可预见的将来情况会如此。如这本书所显示，SRE 的许多方面超越了生产管理，事件响应，人类的判断也在那里仍然至关重要。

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

过渡涉及从过程到平台到文化的多种转变。我们正进入 SRE 中一个重大漏洞，我们需要重新考虑我们如何扩大生产规模，同时努力使事情简单化。从抽象的复杂到接受代理工作流程，我们侧重于使可靠性成为我们团队的简单和默认的选择。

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

产品生命周期中“左转”要素<a id="ref-id2954"></a>的愿望引起了大量讨论，并导致许多宝贵成果。左移确保了质量、可靠性和安全性等领域在产品生命周期中更早地得到解决，在这些生命周期中，问题可以更快和更低的成本得到解决。尽管如此，左移也可以给软件开发团队增加相当的复杂性和认知负荷，而软件开发团队现在必须不仅在软件开发方面，而且在质量、可靠性和安全方面成为专家。这一点很快就变得难以解决，即使是在小规模上，在大型软件公司的规模上更是如此。

<!-- English original
This is why we have<a id="ref-id2955"></a> invested in platforms that allow us to “shift down” rather than “shift left” (see [“Platform Engineering”](18-Platform-Engineering-in-SRE.md#ref-ch18_platform_engineering) and Richard Seroter’s blog post on [shifting down](https://oreil.ly/_vByy)). Shifting down focuses on offloading these infrastructure and operational burdens onto the underlying platform. Instead of requiring developers to be full-stack experts who manage everything from Kubernetes configurations to network policies, organizations are encouraged to build or use platforms that abstract these complexities away, allowing developers to focus primarily on writing application code.
-->

也因此我们投入了<a id="ref-id2955"></a>平台，允许我们“转向”而非“左转”（见[“平台工程”](18-platform-engineering-in-sre.md#ref-ch18_platform_engineering)和 Richard Seroter 在[向下移动](https://oreil.ly/_vByy)上的博客文章）。向下转移的重点是将这些基础设施和业务负担卸到平台上。与其要求开发人员成为管理从 Kubernetes 配置到网络政策的一切的全存储专家，不如鼓励组织建立或使用将这些复杂性抽象化的平台，让开发人员主要专注于写应用程序代码。

<!-- English original
At its core, this strategy leverages managed services and opinionated frameworks that have best practices baked in by default. Converging on common runtime frameworks and platforms for rollouts, observability, and capacity management means the platform can handle the heavy lifting of scaling, availability, and compliance. By treating platforms as internal products that support engineers rather than new concepts they must master, we foster a more sustainable and innovative engineering culture while also making compliance with our production principles the easy choice (see [“Google’s Principles for Reliability and Resilience”](17-Designing-for-Resilience.md#ref-ch17_google_s_principles_for_reliability_and_resilience)).
-->

该战略的核心是利用管理好的服务和有意见的框架，这些框架在默认情况下积累了最佳做法。汇合在通用运行时间框架和平台上展开，可观测性，能力管理意味着平台可以处理规模的举重，可用性，以及遵守。通过将平台视为支持工程师而不是他们必须掌握的新概念的内部产品，我们培养一种更可持续和创新的工程文化，同时使遵守我们的生产原则成为容易的选择（见[" Google 可靠性原则韧性 "](17-designing-for-resilience.md#ref-ch17_google_s_principles_for_reliability_and_resilience)）。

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

传统上，SRE 重点<a id="ref-id2956"></a>打开可用性作为一项关键可靠性指标，构成许多条约机构的基础。SLI 财务报告和已审计财务报表 SLO。也并非是最佳方法，因为可用性是可靠性的次要指标：当事情出错且系统无法使用时，然而，一个系统的可用性是系统内固有风险及其依赖性的体现。如果我们能够识别这种风险，我们就可以开始理解*领导*可靠性指标，而不是依赖后继指标。

<!-- English original
Identifying risks can be done in a number of ways. For example, in the spirit of the continuous improvement culture of SRE, every incident—and every near miss—contains lessons that can alert us to risks in our systems. A good postmortem does not just identify the action items required to detect, mitigate, and prevent similar incidents in the future. A good postmortem should also include a catalog of the risks discovered.
-->

确定风险可以采取若干方式。例如，本着持续改善 SRE 文化的精神，每一起事件——以及每一次几乎失手——都包含着告警我们系统的风险。一个好事后复盘并不仅仅确定未来发现，缓解，防止类似事件所需的行动项目。善事后复盘还应包括一份已发现风险的目录。

<!-- English original
There are also proactive ways to identify risk. [Chapter 12](12-Safety-Engineering-for-SRE-with-STPA-and-CAST.md#ref-ch12) discusses STPA as a means for identifying systemic risks, and we expect application of this and similar methods to increase in the future. AI has the potential to identify risk through inspection of both design and architecture documents and source code, and we are seeing encouraging early results from this approach.
-->

也有主动确定风险的方法。[第 12 章](12-safety-engineering-for-sre-with-stpa-and-cast.md#ref-ch12) 讨论 STPA 作为识别系统性风险的手段，我们期望今后会更多地采用这一方法及类似方法。AI 有可能通过检查设计和建筑文件及源代码来识别风险，我们正看到这一方法的早期成果令人鼓舞。

<!-- English original
Once risks have been identified, they need to be cataloged and stored. We created a taxonomy, inspired by the [Software Engineering Institute’s taxonomy-based risk identification and approach](https://oreil.ly/5-86j), to classify them. Once we have a common classification scheme and a repository of risks, we can begin the process of systematically reducing them. The taxonomy is valuable in this context because it allows us to map impactful incidents to common categories, revealing recurring patterns and opportunities for improvement. For example, an analysis of this sort led us to conclude that many incidents were due to improper responses to overload, which encouraged us to build overload protections into our core RPC systems. This response to a widespread systemic risk made all Google systems better by default.
-->

一旦查明风险，就需要加以编目和储存。我们创建了一个分类学，灵感来自[软件工程 研究所基于分类的风险识别和方法](https://oreil.ly/5-86j)，来分类它们。一旦我们有一个共同的分类办法和一个风险存放处，我们就能够开始系统地减少这些风险的进程。在这方面，分类法很有价值，因为它使我们能够将影响深远的事件划入共同的类别，揭示出反复出现的模式和改进的机会。例如，对这种类型的分析使我们得出结论，许多事件是由于对超载反应不当，这鼓励我们把超载防护措施建在核心系统 RPC。这种应对广泛系统性风险的对策使所有 Google 系统默认都更好。

<!-- English original
While identification and mitigation of common risks are largely manual processes today, AI will greatly accelerate both of them in the future.
-->

虽然目前确定和减轻共同风险主要是人工操作的过程，AI 今后将大大加快这两种过程。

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

AI 对 SRE 实践的影响很难过分强调<a id="ref-ai_sreevolv"></a>。[第 21 章](21-how-ai-supports-sre.md#ref-ch21) 讨论了我们采用的一些方法 AI，以提升我们的做法，跨越生产卫生的等级。没有任何其他发展可能比在我们生产环境中引入 AI 剂和转向智能体生产产生更大的影响。

<!-- English original
Over the last year, we have witnessed a profound transition from dialog-based interactions with LLMs to agents. Agentic workflows have already transformed the software development process, and they will transform production management just as quickly. We are transitioning from a human-centric to a human-supervised model. It’s not inconceivable that orders of magnitude more code will be created, resulting in orders of magnitude more production changes. To scale tools and processes to this new reality, we need to rethink everything, with agents at the center.
-->

去年，我们看到从对话互动大语言模型到智能体的深刻转变。智能体工作流程已经改变了软件开发过程，它们也会同样迅速地改变生产管理。我们正在从以人为中心的模式向以人为监督的模式过渡。数量级的代码会增加，导致数量级的产量变化，为了把工具和进程扩大为这一新的现实，我们需要重新思考一切，以智能体为中心。

<!-- English original
All this change marks an inflection point for SRE. To channel Marshall Goldsmith, “What got us here won’t get us there.”<sup><a id="ref-id2957-marker"></a>[1](#ref-id2957)</sup> What will? Well, to start:
-->

所有这些变化都标志着 SRE 的插座点。”用马歇尔·戈德史密斯的话说，“什么让我们来到这里，我们不会在那里。” <sup><a id="ref-id2957-marker"></a>[1](#ref-id2957)</sup>什么会？开始吧：

<!-- English original
**New solutions for release volume and velocity**
-->

**释放量和速度的新解决方案**

<!-- English original
In the face of dramatic increases in the volume of code being produced, a key question emerges: how will we get all that code into production? If we adhere to our current release processes and velocity, the number of changes in each release will explode, increasing the risk of each release and making it more difficult to identify root causes and perform rollbacks. We must develop new, massively pipelined ways to release many smaller changes, which is a challenge at Google’s scale.
-->

面对正在生产的代码数量剧增，出现了一个关键问题：我们如何把这些代码都投入生产？如果我们坚持目前的释放过程和速度，每次释放的改变次数就会爆炸，增加每次释放的风险，并使得识别根本原因和履行回滚更加困难。我们必须开发新的、大规模、有条不紊的方式，释放许多较小的变化，这是 Google 规模的挑战。

<!-- English original
**Larger service landscape**
-->

**更大的服务环境**

<!-- English original
Agentic software development promises not just that dramatically more code will be produced, but also that dramatically more systems will populate the overall service landscape. As the number of systems grows, so does the complexity of dependency management. AI also makes creating new tools far easier, meaning many teams will build tools to address their specific use cases. The resulting proliferation and potential for duplication will present a significant obstacle to SRE’s goal of standardization. Innovation in dependency management, tool tracking, and standardization will be required to manage this increased complexity.
-->

智能体辅助的软件开发不仅保证将产生大量代码，而且保证将大量使用更多的系统来覆盖整个服务环境。随着系统数量的增加，抚养管理的复杂性也随之增加。AI 也使得创造新工具变得更容易，这意味着许多团队会建立工具来解决他们的具体使用案例。由此产生的扩散和重复的可能性将严重阻碍 SRE 标准化的目标。管理这种日益复杂的情况需要依赖管理、工具跟踪和标准化方面的创新。

<!-- English original
**From specialist to generalist**
-->

**从专家到通论家**

<!-- English original
While an SRE superpower is to see across product and systems boundaries when solving issues or architecting reliability, SREs remain specialized in certain domains. Specialization is required due to the scale and complexity of some of the domains, especially at the lower layers of our infrastructure. As we shift to agentic production, SREs will have less direct knowledge of the systems being deployed, but their more general understanding of the principles of reliability will enable them to direct agents toward those goals.
-->

SRE 超级大国在解决问题或设计可靠性时，要看到产品和系统界限的交叉，但 SRE 仍然在某些领域具有专门性。由于一些领域的规模和复杂性，特别是在我国基础设施的低层，需要专门化。随着我们转向智能体生产，SRE 对所部署的系统将不太直接了解，但是，它们对于可靠性原则的更普遍理解将使它们能引导智能体朝这些目标迈进。

<!-- English original
SRE has a long history of innovation to change the practice of reliability engineering. In fact, the first edition of this book made it clear that a key responsibility for an SRE is to “automate themselves out of a job”—to apply technology and automation to eliminate manual and repetitive parts of our work. In a world where AI has the potential to transform the employment landscape across many industries, this mantra has broader implications.
-->

SRE 具有改变可靠性工程实践的悠久创新历史。事实上，这本书的第一版明确指出，SRE 的关键责任是“自动离开工作”——应用技术和自动化来消除我们工作中的手工和重复部分。在 AI 有可能改变许多行业就业环境的世界中，这种口号具有更广泛的影响。

<!-- English original
We choose to take a view of the future that is based on abundance. As Demis Hassabis, CEO of Google DeepMind, recently stated: “Assuming we steward AGI safely and responsibly into the world, and we are trying to play our part in that, then we should enter an era of radical abundance. It would bring incredible productivity and prosperity for society and, perhaps for the first time in human history, we wouldn’t view things in the world as zero-sum.”<sup><a id="ref-id2958-marker"></a>[2](#ref-id2958)</sup>
-->

我们选择以丰硕为基础看待未来。正如 Google DeepMind 的 CEO 的 Demis Hassabis 最近指出：“假设我们安全、负责任地管理 AGI 进入世界，我们正努力在这方面发挥作用，那么，我们应当进入一个富饶的时代。它将给社会带来令人难以置信的生产力和繁荣，也许我们人类历史上第一次不会把世界的事情视为零和。<sup><a id="ref-id2958-marker"></a>[2](#ref-id2958)</sup>

<!-- English original
So while it is important to consider the impact AI might have on SRE, and on society more generally, we choose to lean into a future of abundance. Rather than SREs automating themselves out of jobs, we believe that we will be automating ourselves *into* jobs. The SRE role will look different in the future, much as the role today looks different than it did when the first edition of this book came out. Still, many of the traits of a great SRE remain the same: strong curiosity, broad technical expertise, and great judgment. The future will include less toil, less on-call, and more autonomy. But what is really exciting is that the future of SRE will allow us to spend much more time on what SRE does best: reliability <a id="ref-id2959"></a>engineering at scale, enabling reliability by default, ensuring that our systems “just work.”
-->

因此，尽管考虑 AI 可能对 SRE 产生的影响很重要，而且更广泛地说，我们选择了走向富足的未来。与其 SRE 自动地离开工作，我们相信我们将自动地完成*输入*工作。SRE 角色将来会显得不同，与本书第一版上映时相比，今天的角色看起来也不同。尽管如此，一个伟大的 SRE 的许多特征依然不变：强烈的好奇心，广泛的技术专长，以及伟大的判断力。未来将包含更少琐务，更少值班，以及更多的自主。但真正令人兴奋的是，SRE 的未来将让我们花更多的时间来研究 SRE 最能做的：可靠性<a id="ref-id2959"></a>工程的规模，使可靠性在默认情况下得以实现，确保我们的系统“公正运作 ”。

<!-- English original
## Notes
-->

## 注释

<!-- English original
<a id="ref-id2957"></a>
<sup>[1](#ref-id2957-marker)</sup> Marshall Goldsmith and Mark Reiter, *What Got You Here Won’t Get You There: How Successful People Become Even More Successful* (Hachette Books, 2007).
-->

<a id="ref-id2957"></a>
<sup>[1](#ref-id2957-marker)</sup> 马歇尔·戈德史密斯和马克·雷特，*是什么让你到这儿来却无法到达那里：成功的人是如何变得更加成功的* （哈切特书社，2007 年）。

<!-- English original
<a id="ref-id2958"></a>
<sup>[2](#ref-id2958-marker)</sup> Steve Rose, [“Demis Hassabis on Our AI Future: ‘It’ll Be 10 Times Bigger than the Industrial Revolution—and Maybe 10 Times Faster’”](https://oreil.ly/GvLpf), *The Guardian* (2025).
-->

<a id="ref-id2958"></a>
<sup>[2](#ref-id2958-marker)</sup> 史蒂夫·罗斯，[“Demis Hassabis on Our AI Future：它将会比工业革命大 10 倍，](https://oreil.ly/GvLpf)，*卫报* （2025）。

<!-- English original
---

[← Previous](22-SRE-in-Diverse-Environments.md) · [Contents](00-00-Contents.md) · [Next →](Appendix-A-Calculating-the-ROI-of-Training-Investment.md)
-->
