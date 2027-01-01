{
  "title": "第 15 章　可靠性与隐私的交汇",
  "heading": "第 15 章　可靠性与隐私的交汇",
  "weight": 22,
  "translationKey": "seeking-sre/15-the-intersection-of-reliability-and-privacy",
  "source": "https://learning.oreilly.com/library/view/seeking-sre/9781491978856/ch15.html",
  "previous": "14-in-the-beginning-there-was-chaos",
  "following": "16-database-reliability-engineering"
}

> **机器翻译**：本页为机器翻译初稿，部分内容已校订。

<!-- English original
# Chapter 15. The Intersection of Reliability and Privacy
-->

<!-- English original
<a id="ref-intersection_of_reliability_and_privacy"></a>
-->

<a id="ref-intersection_of_reliability_and_privacy"></a>

<!-- English original
<em>Betsy Beyer and Amber Yust, Google</em>
-->

<em>Betsy Beyer 和 Amber Yust，Google</em>

<!-- English original
> <a id="ref-ch15.html0"></a><a id="ref-ch15.html1"></a><a id="ref-ch15.html2"></a>Privacy engineering is a young field in which industry players remain cautious with their public discussion. We hope that the relatively abstract concepts and approaches discussed in this chapter will spark ideas of more concrete privacy opportunities within your own organization and build an environment in which conversations around privacy innovation can thrive.
-->

> <a id="ref-ch15.html0"></a><a id="ref-ch15.html1"></a><a id="ref-ch15.html2"></a>隐私工程是一个年轻的领域，行业参与者对公开讨论保持谨慎。我们希望本章讨论的相对抽象的概念和方法能够激发您自己组织内更具体的隐私机会的想法，并建立一个围绕隐私创新的对话可以蓬勃发展的环境。

<!-- English original
With the recent publication of [Google’s SRE book](https://landing.google.com/sre/book.html) as well as a fair number of other publications and conferences about SRE, DevOps, and related movements, there’s a fairly active conversation about reliability engineering across the industry. As an inherently more sensitive topic, privacy engineering is less openly discussed, and, as a result, less well understood. Although many companies and organizations are beginning to think about many of the correct and important aspects of privacy and to consider privacy as an engineering discipline, this field is much less robust than SRE. Yet at the same time, privacy is a critically important concern for virtually every company or organization that handles private data, given that mishandling private data typically can’t be undone.
-->

随着 [Google 的 SRE 书籍](https://landing.google.com/sre/book.html) 以及有关 SRE、DevOps 和相关运动的大量其他出版物和会议最近出版，整个行业都对可靠性工程进行了相当积极的对话。作为一个本质上更敏感的话题，隐私工程的讨论不那么公开，因此不太了解。尽管许多公司和组织开始考虑隐私的许多正确和重要方面，并将隐私视为一门工程学科，但该领域远没有 SRE 那么强大。然而，与此同时，隐私对于处理私人数据的几乎所有公司或组织来说都是一个至关重要的问题，因为处理不当的私人数据通常无法撤消。

<!-- English original
After scanning the contents of this volume, you might be asking yourself, “Why does a book about SRE dedicate an entire chapter to privacy?” Sure, any organization that actually cares about its users should invest energy in both reliability and privacy. But beyond that, why is privacy so relevant to SRE?
-->

扫描本卷内容后，您可能会问自己：“为什么一本关于 SRE 的书会将一整章献给隐私？” 当然，任何真正关心其用户的组织都应该在可靠性和隐私方面投入精力。但除此之外，为什么隐私与 SRE 如此相关？

<!-- English original
As anyone working on reliability knows, SRE doesn’t exist in a vacuum. There are many concerns that arise when performing SRE work (e.g., reliability, cost, efficiency, scalability, and security); privacy is one of these related concerns, and arguably one of the most important. Although privacy engineering, security engineering, and SRE are related disciplines, privacy engineering is a distinct field/position because it requires distinct cultural knowledge. Privacy engineers bridge social and technical work by maintaining all of the real-world context and perspective to understand what data is sensitive to whom and under what conditions. This chapter will help you build a robust privacy engineering posture in your organization based on SRE-style principles, regardless of your background.
-->

正如任何从事可靠性工作的人都知道的那样，SRE 并不存在于真空中。在执行 SRE 工作时会出现许多问题（例如，可靠性、成本、效率、可扩展性和安全性）；隐私是这些相关问题之一，可以说是最重要的问题之一。尽管隐私工程、安全工程和 SRE 是相关学科，但隐私工程是一个独特的领域/职位，因为它需要不同的文化知识。隐私工程师通过维护所有现实世界的背景和视角来连接社会和技术工作，以了解哪些数据对谁和在什么条件下敏感。无论您的背景如何，本章将帮助您在您的组织中基于 SRE 风格的原则建立强大的隐私工程姿态。

<!-- English original
<a id="ref-intersection_of_reliability_and-id00003"></a>
-->

<a id="ref-intersection_of_reliability_and-id00003"></a>

<!-- English original
## The Intersection of Reliability and Privacy
-->

## 可靠性与隐私的交汇

<!-- English original
<a id="ref-idm45637752841784"></a>Why, as someone in the field of reliability engineering, do you also need to think about privacy engineering, and why are you well positioned to do so?
-->

<a id="ref-idm45637752841784"></a>为什么，作为可靠性工程领域的人，您还需要考虑隐私工程，为什么您有能力这样做？

<!-- English original
The starting point for both reliability and privacy is the same: to deeply understand your systems before you can begin to reason about what reliability and privacy should look like in a specific environment. From the opposite end, privacy and reliability resemble each other because they share an end goal: <em>satisfying user expectations</em>. Both disciplines examine their problem space through the lens of what users expect. Users expect a company or organization’s products to work, and to work most of the time; they also expect you to respect their privacy—including data—appropriately. Both reliability engineering and privacy engineering boil down to the ultimate goal of <em>ensuring user trust</em>. Both ask, “Is the system working in a way that makes sense to the user, or will the user be surprised because the system doesn’t behave as expected?” One way to look at user expectations is to consider surprise a failure mode of a system: if a user can’t trust a system with their data, that system might as well be down.
-->

可靠性和隐私的起点是相同的：在开始推理特定环境中的可靠性和隐私性之前，深入了解您的系统。从另一方面来看，隐私和可靠性彼此相似，因为它们具有共同的最终目标：<em>满足用户期望</em>。这两个学科都通过用户期望的视角来检查他们的问题空间。用户希望公司或组织的产品能够工作，并且大部分时间都能工作；他们还希望您适当地尊重他们的隐私——包括数据。可靠性工程和隐私工程都归结为<em>确保用户信任的最终目标</em>。两者都问：“系统是否以对用户有意义的方式工作，或者用户会因为系统没有按预期的行为而感到惊讶吗？” 查看用户期望的一种方法是考虑系统的故障模式：如果用户无法信任系统中的数据，则该系统还不如关闭。

<!-- English original
Reliability also intersects the privacy realm on a structural level: privacy is protected by actual technical and administrative operations. These systems need to work reliably to fulfill their mission of protecting user privacy. In terms of the software development life cycle, both privacy and reliability concerns are also analogous. Operations teams long ago realized that the earlier they are involved in the pipeline, the better the end result. The same principle holds true for privacy engineering.
-->

可靠性还在结构层面上与隐私领域相交：隐私受实际技术和管理操作的保护。这些系统需要可靠地工作以完成其保护用户隐私的使命。在软件开发生命周期方面，隐私和可靠性问题也是类似的。运营团队很久以前就意识到，他们越早参与管道，最终结果就越好。同样的原则也适用于隐私工程。

<!-- English original
As experts in reliability, SREs are already concerned with meeting user expectations when it comes to providing a reliable system or project. But when it comes to the people using your product, some of their strongest expectations (whether they realize it or not) involve privacy. Privacy issues have come to the forefront in current events and have risen in public awareness in recent years. More than ever, users expect more from service providers when it comes to privacy. Because privacy is so fundamentally tied up with user expectations and trust, there’s a high demand for providers to do what they say with user data. The people tasked with safeguarding user expectations—whether that be an engineer, technical project manager, or program manager explicitly working on privacy engineering, or a counterpart in SRE who’s positioned to do so—will be the guardians of this realm. These teams are responsible for meeting users’ implicit and explicit expectations, fundamentally creating a reliable user experience (UX).
-->

作为可靠性方面的专家，SRE 在提供可靠的系统或项目时已经关注满足用户的期望。但是当涉及到使用您产品的人时，他们的一些最强烈的期望（无论他们是否意识到）都涉及隐私。隐私问题已成为当前事件的最前沿，近年来公众意识也在上升。在隐私方面，用户比以往任何时候都更期望服务提供商。因为隐私与用户的期望和信任基本紧密地联系在一起，因此对供应商来说，对用户数据的要求很高。负责保护用户期望的人——无论是工程师、技术项目经理或明确从事隐私工程的项目经理，还是 SRE 中有能力这样做的人——都将成为该领域的守护者。这些团队负责满足用户的隐性和明确的期望，从根本上创造可靠的用户体验 (UX)。

<!-- English original
The good news is that there are people already doing work in the area of privacy engineering, and (as discussed in the section “Privacy and SRE: Common Approaches” later in this chapter) what they’ve learned can help you, as an SRE, to begin thinking about and approaching privacy in a productive way. Even better: if you’re just beginning to think about how to (better) engineer privacy into your system or service, you don’t need to start from scratch. SREs are already well equipped to create privacy value because SRE techniques are useful in the privacy space.
-->

好消息是，有些人已经在隐私工程领域工作，并且（如本章后面的“隐私和 SRE：常见方法”部分所述）他们所学的内容可以帮助您作为 SRE 开始以富有成效的方式思考和接近隐私。更好的是：如果您刚刚开始考虑如何（更好地）将隐私工程化到您的系统或服务中，您就不需要从头开始。SRE 已经有能力创造隐私价值，因为 SRE 技术在隐私空间中很有用。

<!-- English original
<a id="ref-general_landscape_of_privacy_engineering"></a>
-->

<a id="ref-general_landscape_of_privacy_engineering"></a>

<!-- English original
## The General Landscape of Privacy Engineering
-->

## 隐私工程的总体格局

<!-- English original
<a id="ref-ch15.html3"></a>A privacy engineer’s goal is to go above and beyond compliance to try to make good products. Privacy engineering is not solely about checking boxes to achieve legal compliance. Rather, it is about developing creative solutions to achieve products that people trust, often according to extremely challenging technical, administrative, and legal requirements.
-->

<a id="ref-ch15.html3"></a>隐私工程师的目标是超越合规性，尝试制造好的产品。隐私工程不仅仅是为了实现法律合规性而复选框。相反，它是关于开发创造性的解决方案来实现人们信任的产品，通常是根据极具挑战性的技术、行政和法律要求。

<!-- English original
There is no single checklist that answers, “Is this privacy, or not?” As a complex discipline, privacy engineering is characterized by a certain amount of subjectivity: different people (users from all different walks of life, product visionaries, governments) might have quite different desires about privacy-related matters. This is one of the reasons we tend to think about “user respect”—although user respect isn’t an explicit mental model, it gets people asking the right questions: “Having seen and read the product’s notices and policies, would I, as a user, feel that this product works correctly? What about another user who’s not like me?” In its ideal form, privacy engineering should pursue intentional diversity, incorporating a range of life experiences, demographics, and personal philosophies. To create really good products, you must incorporate as many perspectives as possible and make sure you don’t miss something that would be obvious from a different frame of reference (see the comments by Amber Yust in the Buzzfeed article, [“You’ve Never Heard of this Team at Google—But They’re Thinking of You”](https://www.buzzfeed.com/sheerafrenkel/google-has-a-secret-team-making-sure-its-products-are-safe)).
-->

没有一个清单可以回答：“这是隐私还是不是？” 作为一门复杂的学科，隐私工程的特点是一定程度的主观性：不同的人（来自各行各业的用户、产品远见者、政府）可能对与隐私相关的问题有完全不同的愿望。这是我们倾向于考虑“用户尊重”的原因之一——尽管用户尊重不是一个明确的心理模型，但它让人们提出了正确的问题：谁不像我？” 在理想的形式中，隐私工程应该追求有意的多样性，结合一系列生活经历、人口统计和个人理念。要创建真正优秀的产品，您必须尽可能多地结合视角，并确保您不会错过不同参考框架中明显的内容（请参阅 BuzzFeed 文章中 Amber Yust 的评论 [“您从未在 Google 听说过这个团队 - 但他们是想你”](https://www.buzzfeed.com/sheerafrenkel/google-has-a-secret-team-making-sure-its-products-are-safe)）。

<!-- English original
<a id="ref-idm45637752829512"></a>Google engineer Lea Kissner argues in her G+ post [“Privacy, Security, and Paranoia”](https://plus.google.com/+LeaKissner/posts/R83iUadqMUj) that privacy engineers “stand between our users and the dark places of the internet.” Privacy work tends to fall into three main categories (we’ll leave security engineering out of scope for this chapter—this is a substantial topic that deserves its own thorough treatment):
-->

<a id="ref-idm45637752829512"></a>Google 工程师 Lea Kissner 在她的 G+ 帖子 [“隐私、安全和偏执”](https://plus.google.com/+LeaKissner/posts/R83iUadqMUj) 中指出，隐私工程师“站在我们的用户和互联网的黑暗地方之间。” 隐私工作倾向于分为三大类（我们将把安全工程排除在本章的范围之外——这是一个值得自己彻底处理的实质性话题）：

<!-- English original
**<dfn>Guard</dfn>**
-->

**<dfn>守卫</dfn>**

<!-- English original
Find and solve potential privacy problems for products. Much of this work involves cultural mindset-related steps in addition to consulting and teaching good privacy practices to other teams, from product teams to business analysts to support teams.
-->

查找和解决产品的潜在隐私问题。这项工作的大部分内容除了向产品团队、业务分析师到支持团队的其他团队提供咨询和教授良好的隐私实践外，还涉及与文化思维相关的步骤。

<!-- English original
**<dfn>Strengthen</dfn>**
-->

**<dfn>加强</dfn>**

<!-- English original
Make it easy for all teams developing products to “do the right thing.” These are the technological infrastructure steps that follow the cultural mindset-related steps that we looked at earlier. To this end, privacy engineers design and build infrastructure, work with teams to improve existing systems, build privacy-related product features, and develop and provide shared libraries for easy implementation of privacy concepts.
-->

让所有开发产品的团队都可以轻松地“做正确的事”。这些是遵循我们之前看到的与文化思维相关的步骤的技术基础设施步骤。为此，隐私工程师设计和构建基础设施，与团队合作改进现有系统，构建与隐私相关的产品功能，并开发和提供共享库，以便轻松实现隐私概念。

<!-- English original
**<dfn>Extinguish</dfn>**
-->

**<dfn>熄灭</dfn>**

<!-- English original
When a fire does arise, privacy engineers put it out. They learn from these events by finding ways to generalize solutions or avoid problems in the future—not just for one team, but for many. Note that postmortem culture is just as useful for privacy as for SRE, although it’s often subject to wariness from legal departments due to the sometimes-sensitive nature of the fires.
-->

当发生火灾时，隐私工程师将其扑灭。他们通过寻找方法来概括解决方案或避免未来的问题——不仅仅是为一支团队，而是为许多团队从这些事件中学习。请注意，事后复盘文化对隐私和 SRE 一样有用，尽管由于火灾有时敏感的性质，它经常受到法律部门的警惕。

<!-- English original
Privacy engineers tend to think about the products and services they protect in a very specific way. <a id="ref-idm45637752813320"></a>When you ask a privacy engineer to evaluate a product or service, that engineer will be thinking about the following questions:
-->

隐私工程师倾向于以非常具体的方式考虑他们保护的产品和服务。<a id="ref-idm45637752813320"></a>当您要求隐私工程师评估产品或服务时，该工程师将考虑以下问题：

<!-- English original
- What data is involved?
- Where is the data stored?
- How is the data used?
- What are the potential implications of having this data available?
- What are the user’s expectations?
- Who has access to the data, and how?
-->

- 涉及哪些数据？
- 数据存储在哪里？
- 数据是如何使用的？
- 提供这些数据有什么潜在的影响？
- 用户的期望是什么？
- 谁可以访问数据以及如何访问？

<!-- English original
Note that this list is somewhat aspirational—these are nuanced questions that you might not be able to answer straightaway. At the same time, this list is incomplete: a good privacy engineer considers the nuances of how a product works and its real-world implications, not just the raw flow of data.
-->

请注意，这份清单有些有抱负——这些是您可能无法立即回答的细微问题。同时，这个列表是不完整的：一个好的隐私工程师考虑产品的工作方式及其对现实世界的影响的细微差别，而不仅仅是数据的原始流。

<!-- English original
Privacy engineers drill into aspects of a system or user behavior that aren’t obvious to the untrained eye. Even though they necessarily must keep state around complexity, there’s also a skill set around practicing empathy and how to factor that practice into engineering work. For example, when debugging or remediating a bug or incident, a privacy engineer thinks not only about user impact, but also about the specific intentions of users—their human motivations, desires, and goals. Furthermore, they don’t just think about “typical” users, but consider the many different user audiences and their diverse assumptions and expectations around product behavior and privacy.
-->

隐私工程师深入探讨了对未经训练的人来说并不明显的系统或用户行为的各个方面。尽管它们必须保持复杂性，但也有一种关于练习同理心以及如何将这种实践纳入工程工作的技能。例如，在调试或修复错误或事件时，隐私工程师不仅考虑用户影响，还考虑用户的特定意图——他们的人性动机、愿望和目标。此外，他们不仅考虑“典型”用户，还考虑许多不同的用户受众以及他们对产品行为和隐私的不同假设和期望。

<!-- English original
For example: for cases in which a system bug has resulted in unintended behavior, a fix generally consists of two parts: ensuring the specific cause/bug is fixed (“stopping the bleeding”), and then attempting to restore affected users to the intended/happy state (“cleaning up the mess”). Privacy engineers are especially useful for that second step because what the “intended state” is for a particular user is often a complex question to answer (consider: does a user mashing a button <em>really</em> want to perform the action repeatedly?). Having a clear record of explicit user interactions makes it easier to work backward to what results the user expected versus what they got. This can make a huge difference in how long it takes to restore expected system behavior. With this information, an engineer can analyze and replay inputs to return to a known-good state, even if the outputs were corrupted. This ability can be particularly crucial when the state the bug affected is privacy-critical, such as privacy preference data or access control lists (ACLs). Privacy engineers try to envision these scenarios ahead of time and ensure that this safety net infrastructure is built in from the ground up.<a id="ref-idm45637752818504"></a>
-->

例如：对于系统错误导致意外行为的情况，修复通常由两个部分组成：确保特定原因/错误被修复（“停止出血”），然后尝试将受影响的用户恢复到预期/快乐的状态（“清理混乱”）。隐私工程师在第二步中特别有用，因为对于特定用户来说，“预期状态”是一个复杂的问题（请考虑：用户是否真的 <em>是否真的</em> 想要重复执行该操作？）。清楚地记录用户交互的清晰记录，可以更容易地倒退到用户期望的结果与他们得到的结果。这可以对恢复预期的系统行为所需的时间产生巨大的影响。有了这些信息，工程师也可以分析和重放输入以返回已知良好的状态，即使输出已损坏。当受影响的漏洞对隐私至关重要时，这种能力尤其重要，例如隐私偏好数据或访问控制列表（ACL）。隐私工程师试图提前设想这些场景，并确保从头开始内置安全网基础设施。<a id="ref-idm45637752818504"></a>

<!-- English original
<a id="ref-privacy_and_sre_common_approaches"></a>
-->

<a id="ref-privacy_and_sre_common_approaches"></a>

<!-- English original
## Privacy and SRE: Common Approaches
-->

## 隐私和 SRE：常用方法

<!-- English original
<a id="ref-ch15.html4"></a>Given that reliability engineering and privacy engineering share the goal of ensuring user trust—a goal that requires big-picture thinking about worst-case scenarios—it’s no surprise that both tend to attract people with similar mindsets and outlooks. In both disciplines, the ability to “see broken things” is a key aspect of a good engineer. Although they have different foci (availability versus respect), both good privacy engineers and reliability engineers look at a system and see how it breaks, not how it succeeds. Many of the lessons SREs have learned over time also apply to privacy engineering.
-->

<a id="ref-ch15.html4"></a>鉴于可靠性工程和隐私工程的目标是确保用户信任——这一目标需要对最坏情况进行大图思考——两者都倾向于吸引具有相似心态和前景的人也就不足为奇了。在这两个学科中，“看到破碎的事物”的能力是优秀工程师的一个关键方面。尽管他们有不同的焦点（可用性与尊重性），但优秀的隐私工程师和可靠性工程师都在看系统，看看它是如何破裂的，而不是它是如何成功的。随着时间的推移，SRE 学到的许多经验教训也适用于隐私工程。

<!-- English original
<a id="ref-reducing_toil"></a>
-->

<a id="ref-reducing_toil"></a>

<!-- English original
### Reducing Toil
-->

### 减少琐碎事务

<!-- English original
<a id="ref-ch15.html5"></a><a id="ref-ch15.html6"></a>One key element that elevates SRE from straightforward operational work to a proper engineering discipline is its focus on reducing human time spent on toil. The same goal can be applied to privacy engineering: frameworks and careful selection of defaults are two opportunities to reduce human toil.
-->

<a id="ref-ch15.html5"></a><a id="ref-ch15.html6"></a>将 SRE 从简单的运营工作提升到适当的工程学科的一个关键要素是它专注于减少人力在琐碎事务上的时间。同样的目标也适用于隐私工程：框架和仔细选择默认值是减少人类琐碎事务的两个机会。

<!-- English original
<a id="ref-automation-one"></a>
-->

<a id="ref-automation-one"></a>

<!-- English original
#### Automation
-->

#### 自动化

<!-- English original
<a id="ref-idm45637752795976"></a><a id="ref-idm45637752798744"></a>You might not think that automation—a tried-and-true core concept of SRE—applies to privacy engineering in an immediate and obvious way. Privacy-related matters are judgment calls and human decisions, which means that they can’t just be automated away, right? Actually, automation can be helpful in privacy engineering.
-->

<a id="ref-idm45637752795976"></a><a id="ref-idm45637752798744"></a>您可能不会认为自动化——一个久经考验的 SRE 核心概念——以直接和明显的方式适用于隐私工程。与隐私相关的问题是判断电话和人为决定，这意味着它们不能被自动化，对吧？实际上，自动化可以帮助隐私工程。

<!-- English original
Automation often entails writing a script, program, or service that programmatically eliminates some aspect of human toil. To apply this model to privacy, you might write a script or simple program that checks to make sure auditing settings match up rather than requiring a human to perform manual verification. A simple example: checking that only a specifically designated set of storage buckets are world-readable, and all others are not. A more complex example: enforcing mutual exclusion between access to two datasets, if policy has determined they should never be cross-joined.
-->

自动化通常需要编写脚本、程序或服务，以编程方式消除人类琐碎事务的某些方面。要将此模型应用于隐私，您可以编写一个脚本或简单程序来检查以确保审计设置匹配，而不是要求人工执行手动验证。一个简单的例子：检查只有特定指定的存储桶集是世界可读的，而其他所有存储桶都不是。一个更复杂的例子：如果策略已经确定它们永远不应该交叉连接，则在访问两个数据集之间强制相互排斥。

<!-- English original
<a id="ref-default_behavior_for_shared_architectures"></a>
-->

<a id="ref-default_behavior_for_shared_architectures"></a>

<!-- English original
#### Default behavior for shared architectures
-->

#### 共享架构的默认行为

<!-- English original
<a id="ref-idm45637752808920"></a>Automation makes things simpler for humans, reducing the amount of effort required by humans and freeing up human time for other tasks. We can effectively “automate” many privacy improvements by building systems that “do the right thing” by default. In other words, “Make correct easy.” Specifically, we can implement system defaults that handle a great deal of decision making, drastically reducing how often engineers building a product need to consciously make a decision for which an improper choice could lead to an undesirable privacy outcome.
-->

<a id="ref-idm45637752808920"></a>自动化使人类的事情变得更简单，减少了人类所需的努力，并为其他任务腾出了人类的时间。我们可以通过构建默认“做正确事情”的系统来有效地“自动化”许多隐私改进。换句话说，“让正确更容易”。具体来说，我们可以实现处理大量决策的系统默认值，大幅减少构建产品的工程师需要有意识地做出决定的频率，因为不当的选择可能会导致不良的隐私结果。

<!-- English original
Instead of requiring the developers building your products to repeatedly face the same questions, and make the same decisions, sound privacy engineering should have them enumerate and contemplate these decision points in advance. If, for a given situation, there’s a correct or safe choice that applies to 80% of situations, make that choice your system default. Doing so relieves many people of that decision-making burden 80% of the time. For example, a shared library, a schema, or a data access layer might be good places to consider implementing defaults. As a result, you’ll no longer need to spend human time dealing with decisions that could have been made in advance. Instead, you can then spend your human time on decisions that are <em>actually</em> difficult. By focusing your time, you can dig deeper into the hard problems to find better (and more repeatable) solutions.
-->

与其要求开发人员重复面对相同的问题并做出相同的决定，不如让开发人员提前列举和考虑这些决策点。如果在给定的情况下，有一个正确或安全的选择适用于 80% 的情况，请将该选择设为您的系统默认值。这样做可以减轻许多人 80% 的决策负担。例如，共享库、架构或数据访问层可能是考虑实现默认值的好地方。因此，您不再需要花时间处理本可以提前做出的决定。相反，您可以将您的人类时间花在<em>实际上</em>困难的决策上。通过集中时间，您可以更深入地研究困难的问题，以找到更好（且更可重复）的解决方案。

<!-- English original
Note that one of the creative challenges privacy engineers face is when the common choice and the safest choice are not the same. It might not always be possible to adopt the safest choice as the default, which means downstream developers will want to carefully ensure that their usage matches their intent. Make sure these cases are well documented so that other developers know they exist.
-->

请注意，隐私工程师面临的创造性挑战之一是共同的选择和最安全的选择是不一样的。可能并不总是采用最安全的选择作为默认选项，这意味着下游开发人员将希望仔细确保其使用与其意图相匹配。确保这些案例有充分的记录，以便其他开发人员知道它们的存在。

<!-- English original
<a id="ref-frameworks"></a>
-->

<a id="ref-frameworks"></a>

<!-- English original
#### Frameworks
-->

#### 构架

<!-- English original
<a id="ref-idm45637752781208"></a><a id="ref-idm45637752792824"></a>Reliability and privacy concerns span multiple products and services. As they encounter new systems, engineers tasked with reliability and/or privacy must either find ways to understand a large variety of systems, or ways to standardize systems so that they don’t need to reunderstand them from scratch each time. Frameworks bake in reliability and privacy best practices in an efficient and scalable way. Factoring both aspects into system design also means that you don’t need to invest the energy and resources to retrofit a product to meet reliability and privacy standards.
-->

<a id="ref-idm45637752781208"></a><a id="ref-idm45637752792824"></a>可靠性和隐私问题涵盖多种产品和服务。当他们遇到新系统时，负责可靠性和/或隐私的工程师必须找到方法来了解各种系统，或者标准化系统的方法，这样他们就不需要每次都从头开始重新理解它们。框架以高效且可扩展的方式在可靠性和隐私最佳实践中进行烘焙。将这两个方面纳入系统设计还意味着您不需要投入精力和资源来改造产品以满足可靠性和隐私标准。

<!-- English original
So how might you practically apply the concept of frameworks to privacy in your organization? The following examples can get you started thinking about potential approaches:
-->

那么，您如何将框架的概念实际应用到您组织中的隐私中呢？以下示例可以让您开始思考潜在的方法：

<!-- English original
- How you handle access control should be one of the most important properties of your system. Establishing a framework for handling ACLs will ensure that all (new) systems can easily and consistently apply your recommended best practices.
- Deletion of user data is another canonical concern of privacy engineering. Having a consistent, organized system to propagate deletions throughout your system (including caches, syndication to third-party sites, etc.) helps ensure that you don’t leave data orphaned.
-->

- 如何处理访问控制应该是系统最重要的属性之一。建立处理 ACL 的框架将确保所有（新）系统能够轻松、一致地应用您推荐的最佳实践。
- 删除用户数据是隐私工程的另一个典型问题。拥有一个一致、有组织的系统来在整个系统中传播删除（包括缓存、联合到第三方站点等）有助于确保您不会将数据保留在孤立状态。

<!-- English original
The industry still has some work to do when it comes to frameworks. To provide just one specific example, it seems that few startups currently use Role-Based Access Control (RBAC), which is a basic and widely accepted tenet of good privacy engineering.<sup><a id="ref-ch16ftnref1-marker"></a>[1](#ref-ch16ftnref1)</sup> Surveying the industry for any kind of standard frameworks (for example, baking in the [principle of least privilege](https://en.wikipedia.org/wiki/principle_of_least_privilege) for free when turning up new products or services) also turns up few results.<a id="ref-idm45637752790120"></a><a id="ref-idm45637752775064"></a>
-->

在框架方面，该行业仍有一些工作要做。仅提供一个具体示例，似乎很少有初创公司使用基于角色的访问控制 (RBAC)，这是良好隐私工程的基本且被广泛接受的原则。<sup><a id="ref-ch16ftnref1-marker"></a>[1](#ref-ch16ftnref1)</sup> 对任何类型的标准框架进行调查（例如，在 [最小特权原则](https://en.wikipedia.org/wiki/principle_of_least_privilege) 中免费提供新产品或服务时，免费烘焙）也会产生很少的结果。<a id="ref-idm45637752790120"></a><a id="ref-idm45637752775064"></a>

<!-- English original
<a id="ref-efficient_and_deliberate_problem_solving"></a>
-->

<a id="ref-efficient_and_deliberate_problem_solving"></a>

<!-- English original
### Efficient and Deliberate Problem Solving
-->

### 高效且有意的解决问题

<!-- English original
<a id="ref-idm45637752776840"></a>As it has evolved, SRE has worked out many of the kinks that lead to inefficient, disjointed troubleshooting and problem solving. Privacy engineering can embrace these aspects of SRE culture without having to experience the same (sometimes painful) journey. Here are just a couple of examples of how SRE best practices in this area can also directly apply to privacy engineering.
-->

<a id="ref-idm45637752776840"></a>随着它的发展，SRE 已经解决了许多导致效率低下、脱节的故障排查和解决问题的问题。隐私工程可以接受 SRE 文化的这些方面，而无需体验相同的（有时是痛苦的）旅程。以下是 SRE 最佳实践如何直接应用于隐私工程的几个示例。

<!-- English original
<a id="ref-solve_challenges_once"></a>
-->

<a id="ref-solve_challenges_once"></a>

<!-- English original
#### Solve challenges once
-->

#### 解决一次挑战

<!-- English original
When you solve a problem, prevent other people from needing to reinvent the wheel by publicizing your solution. Widely communicate what you did to investigate and solve the problem, the decisions you made, why you made these decisions, the results of your decisions, and when and why others should also adopt this solution. Be sure to document the scope of what you’ve solved in terms of constraints and context. For example, when you address a privacy concern for the United States, that solution might not apply when you expand to the EU.
-->

解决问题时，请通过宣传您的解决方案来防止其他人需要重新发明轮子。广泛传达您为调查和解决问题所做的工作、您做出的决定、您做出这些决定的原因、您的决定的结果以及其他人在何时以及为何时也应该采用此解决方案。请务必在约束和上下文方面记录您所解决的范围。例如，当您解决美国的隐私问题时，该解决方案在您扩展到欧盟时可能不适用。

<!-- English original
For example, in the privacy space, you might do the following:
-->

例如，在隐私空间中，您可能会执行以下操作：

<!-- English original
- Build a system to create the necessary audit trails for user consent screens and then reuse it.
- Build a differentially private experiment system and then reuse it.<sup><a id="ref-ch16ftnref2-marker"></a>[2](#ref-ch16ftnref2)</sup>
- Perform UX studies to determine a clear and concise way of describing the privacy implications of a feature. Then, push to have that language used across all products with that type of feature. (Note that accessibility features intersect in interesting ways here.)<sup><a id="ref-ch16ftnref3-marker"></a>[3](#ref-ch16ftnref3)</sup>
-->

- 构建一个系统，为用户同意屏幕创建必要的审计跟踪，然后再使用它。
- 构建一个差异化的私有实验系统，然后再使用它。<sup><a id="ref-ch16ftnref2-marker"></a>[2](#ref-ch16ftnref2)</sup>
- 执行 UX 研究，以确定描述特征隐私影响的清晰简洁的方式。然后，推动在所有具有该类型功能的产品中使用该语言。（请注意，可访问性功能以有趣的方式相交。）<sup><a id="ref-ch16ftnref3-marker"></a>[3](#ref-ch16ftnref3)</sup>

<!-- English original
<a id="ref-find_and_address_root_causes"></a>
-->

<a id="ref-find_and_address_root_causes"></a>

<!-- English original
#### Find and address root causes
-->

#### 查找和解决根本原因

<!-- English original
<a id="ref-idm45637752769240"></a><a id="ref-idm45637752768072"></a>Merely fixing symptoms means that the same issue is likely to recur in the future. Step back, take a look at the bigger picture, and invest in the extra levels of investigation to determine the actual cause of the problem and fix it at its source. As discussed in relation to postmortems,<sup><a id="ref-ch16ftnref4-marker"></a>[4](#ref-ch16ftnref4)</sup> an investigation that assigns blame to people is counterproductive. Instead, fix the technical or process factor underlying the issue.
-->

<a id="ref-idm45637752769240"></a><a id="ref-idm45637752768072"></a>仅仅修复症状意味着未来可能会再次出现同样的问题。退后一步，看看更大的图景，并投资于额外的调查级别，以确定问题的实际原因并从源头解决问题。正如与事后复盘相关的讨论，<sup><a id="ref-ch16ftnref4-marker"></a>[4](#ref-ch16ftnref4)</sup> 将责任归咎于人们的调查适得其反。相反，修复问题背后的技术或流程因素。

<!-- English original
In the privacy space, you might apply this principle in the following ways:
-->

在隐私空间中，您可以通过以下方式应用此原则：

<!-- English original
- If a bug results in a data leak, don’t just fix the bug. Sometimes you might end up revising your documentation, safeguards, or tests; sometimes you might determine that something in a library or framework makes it difficult to do the right thing and therefore needs to be revised.
- If you find the ACL on a storage directory to be overly broad, don’t just fix that particular ACL. Find the tool that sets up the directories and change its default ACLs to be narrower.
- Create memorable ways to emphasize privacy concerns to other job functions early on in the design phase of a project. For example, you might have designs for sharing flows that consistently enumerate which user interface elements indicate each of “who-what-where” (who is sharing, what are they sharing, where are they sharing it). Eventually “who-what-where” will become a mantra.
-->

- 如果错误导致数据泄漏，请不要只是修复该错误。有时您可能最终会修改您的文档、保护措施或测试；有时您可能会确定库或框架中的某些内容使做正确的事情变得困难，因此需要进行修改。
- 如果您发现存储目录上的 ACL 过于宽泛，请不要只是修复该特定的 ACL。找到设置目录的工具并将其默认 ACL 更改为更窄。
- 在项目的设计阶段早期创造令人难忘的方式来强调对其他工作职能的隐私问题。例如，您可能有用于共享流的设计，这些设计一致地列举了哪些用户界面元素指示每个“谁-什么-哪里”（谁在分享，他们分享什么，他们在哪里分享）。最终，“谁什么”将成为口头禅。

<!-- English original
<a id="ref-relationship_management"></a>
-->

<a id="ref-relationship_management"></a>

<!-- English original
### Relationship Management
-->

### 关系管理

<!-- English original
<a id="ref-idm45637752749464"></a>Although concepts like automation and root causing might be obvious wins in the reliability and privacy environments, (as previously mentioned) neither privacy engineering nor SRE exist in a vacuum—both organizations work in a larger engineering and product ecosystem with multiple other players, each with its own priorities and goals. Note that privacy engineering is cross-functional in ways that differ from reliability engineering in that a lot of privacy work is driven not by engineering mandates, but by legal, policy, and compliance needs and business risks. Here, we focus on product team relationships and the ways in which privacy can leverage SRE wisdom.
-->

<a id="ref-idm45637752749464"></a>尽管像自动化和根源这样的概念在可靠性和隐私环境中可能是明显的胜利，但（如前所述）隐私工程和真空中都不存在，但两个组织都在一个更大的工程和产品生态系统中与多个其他参与者一起工作，每个参与者都有自己的优先级和目标。请注意，隐私工程与可靠性工程的不同方式是跨功能的，因为许多隐私工作不是由工程要求驱动的，而是由法律、政策和合规需求和业务风险驱动的。在这里，我们专注于产品团队关系以及隐私利用 SRE 智慧的方式。

<!-- English original
A key aspect of relationship management when it comes to privacy is making sure that you focus on what has the biggest pragmatic impact for the user, not features that are flashy or high profile. Privacy is unique in its potential impact and the high stakes involved. Unlike deciding on the perfect color schema or menu bar for a product, or even making sure that a service doesn’t violate an agreed-upon Service-Level Agreements (SLA), most privacy-related pitfalls tend to be one-way ratchets: mishandling private data typically can’t be undone.
-->

在隐私方面，关系管理的一个关键方面是确保您专注于对用户产生最大的实用影响，而不是华而不实或高调的功能。隐私在其潜在影响和所涉及的高风险方面是独一无二的。与确定产品的完美颜色模式或菜单栏，甚至确保服务不违反商定的服务等级协议（SLA）不同，大多数与隐私相关的陷阱往往是单向的棘轮：处理不当的私人数据通常不能撤消。

<!-- English original
Because of the high stakes, it’s important to foster strong collaborative relationships by providing your partners with actionable and constructive feedback. When giving guidance to product teams, avoid merely pointing out why their products or processes are flawed. Instead, focus on building a shared vision. Express feedback about how to meet your goals in the context of their goals and your larger shared goals. For example, align the privacy-centric goal of transparency and control with the product team’s goal of building trust in its product by describing how doing the right thing will delight users. Your feedback loop is a two-way street, as is your relationship: people on both sides of the equation can save each other time and energy by making their value propositions clear, explicitly acknowledging the other people’s goals, and working together toward a shared goal.
-->

由于高风险，通过为您的合作伙伴提供可行和建设性的反馈来建立牢固的协作关系非常重要。在向产品团队提供指导时，请避免仅仅指出他们的产品或流程存在缺陷的原因。相反，专注于建立共同的愿景。在目标和更大的共同目标的背景下表达关于如何实现目标的反馈。例如，通过描述做正确的事情将如何取悦用户，将透明度和控制权的以隐私为中心的目标与产品团队的目标建立起来，以建立对其产品的信任。你的反馈循环是一条双向的街道，就像你们的关系一样：等式两边的人可以通过明确他们的价值主张、明确承认其他人的目标并共同努力实现共同目标，从而节省彼此的时间和精力。

<!-- English original
<a id="ref-early_intervention_and_education_through"></a>
-->

<a id="ref-early_intervention_and_education_through"></a>

<!-- English original
### Early Intervention and Education Through Evangelism
-->

### 通过推广和教育及早介入

<!-- English original
<a id="ref-ch15.html7"></a>After your colleagues are aware that they need to factor reliability and privacy into product decisions, figure out where your talents are best applied and how to scale your expertise effectively by educating others. Spread knowledge about your goals—not just <em>what</em> your goals are, but <em>why</em> you have these particular goals. Instead of simply telling developers, “Your product needs to do x,” tell them <em>why</em> their product needs to do x (“If your product doesn’t do x, the fallout is y and z”). Even better, also point them to other products that do x, with proven benefits a and b.
-->

<a id="ref-ch15.html7"></a>在您的同事意识到他们需要将可靠性和隐私性纳入产品决策中后，找出最适合您的人才应用的地方以及如何通过教育他人来有效地扩展您的专业知识。传播有关您的目标的知识——而不仅仅是<em>什么</em>你的目标是，但是<em>为何</em>你有这些特殊的目标。与其简单地告诉开发人员“您的产品需要做 X”，不如告诉他们<em>为何</em>他们的产品需要做 X（“如果你的产品不做 X，那么后果是 Y 和 Z”）。更好的是，还可以将它们指向其他具有 X 的产品，具有经过验证的优点 A 和 B。

<!-- English original
In the reliability space, this conversation might look something like the following:
-->

在可靠性空间中，此对话可能如下所示：

<!-- English original
> <strong>Not so great:</strong> “We need you to move your service onto this RPC framework.”
>
> <strong>Better:</strong> “We need you to move your service onto this RPC framework because it will allow us to better monitor requests. That way, we can understand where slowdowns are, and then work to improve product performance.”
-->

> <strong>不太好：</strong> “我们需要您将服务转移到这个 RPC 框架上。”
>
> <strong>更好：</strong> “我们需要您将您的服务转移到这个 RPC 框架上，因为它可以让我们更好地监控请求。这样，我们可以了解放缓的位置，然后努力提高产品性能。”

<!-- English original
In the privacy space, this conversation might look something like the following:
-->

在隐私空间中，此对话可能如下所示：

<!-- English original
> <strong>Not so great:</strong> “We need your product to integrate with the new privacy settings account dashboard.”
>
> <strong>Better:</strong> “We need your product to integrate with the new privacy settings account dashboard. Products x, y, and z are already using this new dashboard, so integrating will help users find controls where they expect to find them. Our end goal here is to minimize user frustration by providing a consistent experience across products.”
-->

> <strong>不太好：</strong> “我们需要您的产品与新的隐私设置帐户仪表板集成。”
>
> <strong>更好：</strong> “我们需要您的产品与新的隐私设置帐户仪表板集成。产品 X、Y 和 Z 已经在使用此新仪表板，因此集成将帮助用户找到他们希望找到的控件。我们的最终目标是通过提供一致的体验来最大限度地减少用户的挫败感产品。”

<!-- English original
When it comes to both reliability- and privacy-related matters, when people understand why you’re supplying them with a specific piece of guidance, both that immediate project <em>and</em> future projects will benefit. If teams understand your areas of concern up front, next time they can proactively approach your team early in the project life cycle rather than shortly before they’re hoping to push to production. Again, the key to good communication here is to focus on your shared mission and assume good intent, rather than assigning blame.
-->

当涉及到可靠性和隐私相关的问题时，当人们了解您为他们提供特定的指导时，即直接项目 <em>和</em> 未来的项目将受益。如果团队预先了解您关注的领域，那么下次他们可以在项目生命周期的早期主动接近您的团队，而不是在他们希望推进生产之前不久。同样，这里进行良好沟通的关键是专注于您的共同使命并承担良好的意图，而不是指责。

<!-- English original
Early engagement is always best, and beyond providing frameworks to engage products from the design phase (see [“Frameworks”](#ref-frameworks)), proactive education is your best (and sometimes only) hope of getting your partners to talk about privacy and reliability at an appropriate time. Otherwise, people don’t even realize that they should engage with privacy engineering until they’re forced to talk to you, which tends to happen last when developing a new product or feature (if it happens at all). Failing to engage with a product from its early stages means that the product will veer into directions you don’t want it to go. Having a broad network of people who understand what you care about and why also helps your partners detect outages and other potential issues earlier.
-->

早期参与总是最好的，除了提供框架来参与设计阶段的产品（参见 [“框架”](#ref-frameworks)），主动教育是您最好（有时是唯一）的希望，让您的合作伙伴在适当的时候谈论隐私和可靠性。否则，人们甚至没有意识到他们应该参与隐私工程，直到他们被迫与您交谈，这往往会在开发新产品或功能时（如果发生这种情况）发生在最后。未能从早期阶段与产品互动意味着该产品将转向您不希望它去的方向。拥有广泛的人际网络，他们了解您关心什么以及为什么也可以帮助您的合作伙伴更早地发现中断和其他潜在问题。

<!-- English original
Proactively educating others about privacy also allows you to distribute load. The goal isn’t to avoid work your team should rightfully be handling, but to engage in knowledge sharing that enables you to spend your time on the hard problems that only you can solve. For issues that are clear-cut, after your partners understand what you care about and how to avoid obvious and predictable problems, they won’t need to come to you for these straightforward cases. The product team both saves time and avoids having to potentially redo work in light of privacy matters that they could have considered from square one.
-->

主动教育他人隐私也允许您分配负载。目标不是避免你的团队应该理所当然地处理的工作，而是参与知识共享，使你能够将时间花在只有你才能解决的困难问题上。对于明确的问题，在您的伴侣了解您关心什么以及如何避免明显和可预测的问题后，他们不需要为这些简单的案例来找您。产品团队既节省了时间，又避免了根据他们本可以从一号方考虑的隐私问题而不得不重做工作。

<!-- English original
<a id="ref-idm45637752732328"></a>For example, access control is a topic that every product team needs to approach strategically. Instead of starting this discussion from the basics with each and every product team, educate your developers on the benefits of having well-structured access control groups. From a reliability standpoint, this means engineers are less likely to cause an outage when making changes (for example, because some critical workflow is gated by an access path). From a privacy standpoint, it’s important to have good visibility into who has access to your systems so that you can prevent unauthorized access to user data. In a similar vein, you should also make sure that developers design their products to clearly track who’s talking to your service. If you can’t differentiate between the clients accessing your service, you won’t know who to work with to resolve a problem.
-->

<a id="ref-idm45637752732328"></a>例如，访问控制是每个产品团队都需要战略性地处理的主题。与其从每个产品团队的基础知识开始讨论，不如让您的开发人员了解拥有结构良好的访问控制小组的好处。从可靠性的角度来看，这意味着工程师在进行更改时不太可能导致中断（例如，因为某些关键的工作流程是由访问路径门控的）。从隐私的角度来看，重要的是要了解哪些人可以访问您的系统，这样您就可以防止未经授权访问用户数据。同样，您还应该确保开发人员设计他们的产品以清楚地跟踪谁在与您的服务交谈。如果您无法区分访问您服务的客户端，您将不知道与谁合作解决问题。

<!-- English original
You can make better decisions about the actually important and hard questions facing your team when you don’t need to waste time answering basic questions or providing standard design advice repeatedly. Your partners also benefit because they have a quicker turnaround time on their questions<a id="ref-idm45637752727208"></a>.<a id="ref-idm45637752729000"></a>
-->

当您不需要浪费时间回答基本问题或反复提供标准设计建议时，您可以对团队面临的实际重要和困难问题做出更好的决定。您的合作伙伴也会受益，因为他们在问题上的周转时间更快<a id="ref-idm45637752727208"></a>。<a id="ref-idm45637752729000"></a>

<!-- English original
<a id="ref-nuancescomma_differencescomma_and_trade-o"></a>
-->

<a id="ref-nuancescomma_differencescomma_and_trade-o"></a>

<!-- English original
## Nuances, Differences, and Trade-Offs
-->

## 细微差别、差异和权衡

<!-- English original
<a id="ref-idm45637752719480"></a>Despite their similarities, reliability engineering and privacy engineering have some fundamental differences.
-->

<a id="ref-idm45637752719480"></a>尽管它们有相似之处，但可靠性工程和隐私工程有一些根本性的差异。

<!-- English original
Although neither reliability nor privacy is strictly black and white, when it comes to user expectations around reliability, you have more latitude in defining an acceptable threshold that constitutes a “reliability outage.” Privacy “outages” are subject to many external factors, such as how users react to particular events and even legal and regulatory requirements. Even though users might be perfectly happy if a service is available for 99% of a year, they might not be so happy if you guarantee to handle only 99% of their data in the right way. Reliability issues are inherently also more “fixable”: if your service is down, you can fix the problem by getting that service back up and running, but there’s no way to “fix” a compromised database: you can’t unring a bell.
-->

尽管可靠性和隐私都不是严格的黑白，但当涉及到用户对可靠性的期望时，您在定义构成“可靠性中断”的可接受阈值方面有更大的自由度。隐私“中断”受许多外部因素的影响，例如用户对特定事件的反应，甚至是法律和监管要求。尽管如果一项服务在 99% 的时间内可用，用户可能会非常高兴，但如果您保证以正确的方式仅处理 99% 的数据，他们可能会不太高兴。可靠性问题本质上也更“可修复”：如果您的服务已停机，您可以通过重新启动和运行该服务来解决问题，但无法“修复”受感染的数据库：您无法解开铃声。

<!-- English original
Some design decisions might end up trading one of these aspects for the sake of the other; however, creating technical reliability at the cost of user surprise isn’t necessarily productive. This equation is far more likely to be weighted in favor of privacy. Sometimes, it makes sense to ship a product that’s not “perfectly reliable” for the sake of shipping something usable—mandating that a launch or service is 100% risk-free means that you’d never ship anything. But because of the consequences of an “outage,” privacy doesn’t have the same degree of flexibility. A service that goes down can be restored without lasting ill effects (customers understand an occasional outage), but a privacy incident can have permanent effects. These long-term effects should factor into operational decisions. At the end of the day, you’re creating a product that actual people use, not a hypothetical technical service with abstract “users.”
-->

一些设计决策可能最终会为了另一个方面而交易这些方面之一；然而，以用户惊喜为代价创造技术可靠性并不一定是富有成效的。这个方程更有可能被加权以支持隐私。有时，为了运送可用的东西而运送不“完全可靠”的产品是有意义的——强制发布或服务是 100% 无风险的，这意味着您永远不会运送任何东西。但由于“中断”的后果，隐私没有相同程度的灵活性。停机的服务可以在没有持久不良影响的情况下恢复（客户了解偶尔的中断），但隐私事件可能会产生永久性影响。这些长期影响应考虑在运营决策中。归根结底，您正在创建一个实际用户使用的产品，而不是具有抽象“用户”的假设技术服务。

<!-- English original
<a id="ref-conclusion-id00004"></a>
-->

<a id="ref-conclusion-id00004"></a>

<!-- English original
## Conclusion
-->

## 小结

<!-- English original
Reliability engineering and privacy engineering are fundamentally similar in many ways: both disciplines work from the same foundation and toward the same ultimate goal. Both can leverage many of the same best practices and approaches. Both are sufficiently important to users, and hard enough to get right, that they should be treated as proper engineering disciplines, not as afterthoughts. And both should be ingrained in your company or organization’s culture. Although their states of maturity may differ, SRE and privacy engineering are living, breathing, and quickly evolving fields—as their core tenets gain wider adoption across the industry, they both must evolve alongside user expectations.
-->

可靠性工程和隐私工程在许多方面基本相似：这两个学科的工作原理是相同的，朝着相同的最终目标工作。两者都可以利用许多相同的最佳实践和方法。两者对用户来说都足够重要，而且很难做到正确，以至于它们应该被视为适当的工程学科，而不是事后的想法。两者都应该在您的公司或组织的文化中根深蒂固。尽管它们的成熟状态可能有所不同，但 SRE 和隐私工程正在生活、呼吸和快速发展的领域——因为它们的核心原则在整个行业中获得了更广泛的采用，但它们都必须与用户期望一起发展。

<!-- English original
Google teams frequently make use of the techniques described in this chapter to build world-class products that respect user privacy. SREs are in an ideal position to advocate for user privacy, even if they don’t explicitly work in the privacy space (and particularly if your organization can’t dedicate specific resources to privacy engineering). Working from the base of effective problem-solving skills, privacy engineers combine those skills with empathy and societal context to tackle a different realm of user-centric challenges. As any well-seasoned SRE knows, metrics are just a means to an end; the user’s experience is what really matters.<a id="ref-idm45637752724072"></a><a id="ref-idm45637752709256"></a><a id="ref-idm45637752717320"></a>
-->

Google 团队经常利用本章中描述的技术来构建尊重用户隐私的世界一流产品。SRE 处于倡导用户隐私的理想位置，即使它们没有明确地在隐私空间中工作（特别是如果您的组织无法将特定资源用于隐私工程）。基于有效解决问题的技能，隐私工程师将这些技能与同理心和社会环境相结合，以应对以用户为中心的不同领域的挑战。正如任何经验丰富的 SRE 所知道的那样，指标只是达到目的的一种手段。用户的体验才是真正重要的。<a id="ref-idm45637752724072"></a><a id="ref-idm45637752709256"></a><a id="ref-idm45637752717320"></a>

<!-- English original
<a id="ref-recommended_reading-id00005"></a>
-->

<a id="ref-recommended_reading-id00005"></a>

<!-- English original
## Further Reading
-->

## 延伸阅读

<!-- English original
- [OECD Guidelines on the Protection of Privacy and Transborder Flows of Personal Data](http://www.oecd.org/sti/ieconomy/oecdguidelinesontheprotectionofprivacyandtransborderflowsofpersonaldata.htm)
- [Google’s Privacy Policy](https://policies.google.com/privacy) and [Privacy Technology and Principles](https://policies.google.com/technologies)
-->

- [经合组织关于保护个人数据隐私和跨境流动的准则](http://www.oecd.org/sti/ieconomy/oecdguidelinesontheprotectionofprivacyandtransborderflowsofpersonaldata.htm)
- [Google 的隐私政策](https://policies.google.com/privacy)和[隐私技术和原则](https://policies.google.com/technologies)

<!-- English original
<a id="ref-idm45637752715544"></a>
-->

<a id="ref-idm45637752715544"></a>

<!-- English original
## Contributor Bios
-->

## 贡献者经历

<!-- English original
Betsy Beyer is a technical writer for Google in New York City specializing in site reliability engineering. In addition to editing <em>Site Reliability Engineering</em> (O’Reilly, 2016), she has previously written documentation for Google’s Data Center and Hardware Operations teams in Mountain View and across its globally distributed data centers. Before moving to New York, Betsy was a lecturer on technical writing at Stanford University.
-->

Betsy Beyer 是纽约市 Google 专门从事 SRE 的技术作家。除了编辑 <em>SRE</em>（O'Reilly，2016 年）外，她还曾为 Mountain View 的 Google 数据中心和硬件运营团队及其全球分布式数据中心编写文档。在搬到纽约之前，Betsy 是斯坦福大学的技术写作讲师。

<!-- English original
Amber Yust worked in Google SRE before joining Google’s privacy effort in 2014. As a staff privacy engineer, she now leads a team working to engineer reliable privacy into Google’s products at a fundamental level.
-->

Amber Yust 在 2014 年加入 Google 的隐私工作之前曾在 Google SRE 工作过。作为一名员工隐私工程师，她现在带领一个团队，致力于在基本层面上为 Google 的产品设计可靠的隐私。

<!-- English original
## Notes
-->

## 注释

<!-- English original
<a id="ref-ch16ftnref1"></a><sup>[1](#ref-ch16ftnref1-marker)</sup> Also referred to as <em>scoped access</em>: narrowing the scope of access granted (both to humans and to production roles) not only helps protect privacy, it also reduces the potential impact of a security breach or production accident. This concept is sometimes alluded to in the general sysadmin advice of “don’t run everything as root,” but here is taken further and structured.
-->

<a id="ref-ch16ftnref1"></a><sup>[1](#ref-ch16ftnref1-marker)</sup> 也称为<em>范围访问</em>：缩小授予的访问范围（对人和生产角色）不仅有助于保护隐私，还减少了安全漏洞或生产事故的潜在影响。这个概念有时会在“不要以 root 身份运行所有内容”的一般系统管理员建议中提到，但这里是进一步和结构化的。

<!-- English original
<a id="ref-ch16ftnref2"></a><sup>[2](#ref-ch16ftnref2-marker)</sup> For an example of a system that’s similar in spirit, see the code for [Rappor](https://github.com/google/rappor), a privacy reporting system.
-->

<a id="ref-ch16ftnref2"></a><sup>[2](#ref-ch16ftnref2-marker)</sup> 有关 Spirit 系统相似的系统示例，请参阅隐私报告系统 [Rappor](https://github.com/google/rappor) 的代码。

<!-- English original
<a id="ref-ch16ftnref3"></a><sup>[3](#ref-ch16ftnref3-marker)</sup> Good examples of this standardization include app permission prompts on Android and iOS.
-->

<a id="ref-ch16ftnref3"></a><sup>[3](#ref-ch16ftnref3-marker)</sup> 这种标准化的好例子包括 Android 和 iOS 上的应用权限提示。

<!-- English original
<a id="ref-ch16ftnref4"></a><sup>[4](#ref-ch16ftnref4-marker)</sup> See the SRE Book, [Chapter 15: Postmortem Culture: Learning from Failure](https://landing.google.com/sre/book/chapters/postmortem-culture.html) and [Postmortem Action Items: Plan the Work and Work the Plan](https://ai.google/research/pubs/pub45906).
-->

<a id="ref-ch16ftnref4"></a><sup>[4](#ref-ch16ftnref4-marker)</sup> 参见 SRE 书，[第 15 章：事后复盘文化：从失败中学习](https://landing.google.com/sre/book/chapters/postmortem-culture.html) 和 [事后复盘行动项：计划工作并制定计划](https://ai.google/research/pubs/pub45906)。
