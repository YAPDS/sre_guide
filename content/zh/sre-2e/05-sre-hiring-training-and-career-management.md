{
  "title": "第 5 章　SRE 的招聘、培训与职业发展",
  "heading": "第 5 章　SRE 的招聘、培训与职业发展",
  "weight": 14,
  "translationKey": "sre-2e/05-sre-hiring-training-and-career-management",
  "original": false,
  "math": false,
  "previous": "04-the-cultural-context-of-sre",
  "following": "06-organizational-structures-for-sre"
}

> **机器翻译**：本页为机器翻译初稿，部分内容已校订。 [参与人工审校](https://github.com/YAPDS/sre_guide/issues/14)

<!-- English original
# Chapter 5. SRE Hiring, Training, and Career Management
-->


<!-- English original
<a id="ref-ch05"></a>
-->

<a id="ref-ch05"></a>

<!-- English original
*By Igor Oks, Jennifer Petoff, Nevin Lazarus, and Steffen Mueller<br> with Garrett Holthaus*
-->

*作者：Igor Oks、Jennifer Petoff、Nevin Lazarus、Steffen Mueller<br>协作者：Garrett Holthaus*

<!-- English original
The effectiveness of SRE is closely tied to the expertise and capabilities of the SRE team. Just as hiring the right people is fundamental to building a successful team, it’s equally important to make sure your SREs are equipped with the right skill set during onboarding and to continue cultivating their skills over time. In this chapter, we offer our perspective on how to build and develop a successful SRE capability for your organization. We’ll walk you through strategies directly applicable to the SRE domain, including:

- Practical insights into identifying and recruiting successful SREs
- Enhancing SREs’ skills through targeted training
- Establishing clear career pathways that foster a robust and efficient SRE organization
-->

SRE 的效能与 SRE 团队的专业知识和能力紧密相连。也同样重要的是，要确保您的 SRE 在上岗期间具备合适的技能，并持续培养他们的技能。在本章中，我们提出了如何建设和发展一个成功的组织 SRE 能力的观点。我们通过直接适用于 SRE 域的战略，

- 确定和征聘成功的实际见解 SRE
- 通过有针对性的培训提高 SRE 的技能
- 建立明确的职业途径，促进一个强大而有效的组织 SRE

<!-- English original
We’ll discuss how organizations can implement these strategies, and how individuals—both new and experienced SREs, as well as SRE managers—can advance their careers while building successful SRE teams.
-->

我们将讨论各组织如何执行这些战略，以及个人——无论是新人还是有经验的人 SRE，以及 SRE 管理人员——如何在建立成功的 SRE 团队的同时推进他们的事业。

<!-- English original
<a id="ref-ch05_hiring_sres"></a>
-->

<a id="ref-ch05_hiring_sres"></a>

<!-- English original
<a id="sec-1"></a>
-->

<a id="sec-1"></a>

<!-- English original
## Hiring SREs
-->

## 招聘 SRE

<!-- English original
Hiring for any role in <a id="ref-hir_sres"></a>the software engineering space is challenging, but hiring SREs is uniquely challenging. The ability to attract and select excellent candidates is of strategic importance for establishing and maintaining a successful SRE practice. The experienced engineers needed to bootstrap a new SRE function are in high demand and command a premium. What’s more, the rapid evolution of AI has already introduced new concerns (e.g., a temptation to cheat) in remote interviews. We recognize that SRE hiring processes must evolve in the near to medium term to remain aligned with the shifting responsibilities of the role within a software industry that’s being disrupted.
-->

招聘任何角色在<a id="ref-hir_sres"></a> 软件工程 空间是挑战性的，但招聘 SRE 是独特的挑战性。吸引和选择优秀候选人的能力对于建立和维持成功的 SRE 做法具有战略意义。需要有经验的工程师拖带新的 SRE 功能需求很大并且有很高的利润。更何况 AI 的迅速演变已经在远程采访中提出了新的关注（例如欺骗的诱惑）。我们承认 SRE 招聘过程必须在近期至中期内演变，以与软件行业内角色的转移责任保持一致，而软件行业正在被打乱。

<!-- English original
Finding candidates with the necessary blend of skills for operating distributed systems at scale also can be difficult. While a strong foundation in technical skills such as coding, system design, and troubleshooting is essential, these alone are not sufficient. Cultural attributes and mindset are equally, if not more, critical. It’s important to identify individuals who are passionate, curious, and able to quickly grasp how unfamiliar systems work. A key cultural aspect is a low tolerance for toil—manual, repetitive work that doesn’t deliver enduring value—driving a desire to automate and challenge the operational status quo rather than just fixing the same problems repeatedly. Adopting SRE principles requires a fundamental shift in thinking, placing greater emphasis on culture than tools.
-->

寻找具备必要组合的操作技能的候选人分布式系统规模上也可能是困难的。虽然编码、系统设计和故障排除等技术能力的坚实基础至关重要，但光靠这些基础是不够的。文化属性和心态即使不是更重要，也是同样重要的。找出那些热情、好奇、能迅速了解不熟悉系统如何运作的个人，一个关键的文化方面是对琐务的低容忍度——不产生持久价值的手工重复工作——驱使一种使业务现状自动化并提出质疑的愿望，而不是仅仅反复地解决同样的问题。采纳 SRE 原则要求思想发生根本转变，比工具更强调文化。

<!-- English original
As our SRE practice at Google matured, we found that the specific skills we needed evolved, both overall and separately within each product engagement. While early-stage SRE efforts on a new system might focus more on automating operations and reactive problem solving, a mature practice requires a shift toward proactively identifying and mitigating reliability risks through system design and engineering. This includes analyzing system architecture, developing strategic roadmaps with the product development team, designing resilient systems, and driving technical decisions across the organization. Recognizing this evolution is vital for tailoring the hiring process. In the following sections, we will delve deeper into the attributes that define a great SRE and their implications for designing an effective <a id="ref-id1321"></a>and robust SRE hiring process.
-->

随着我们在 Google 的 SRE 实践的成熟，我们发现，我们所需要的具体技能在总体上和在每种产品参与中都有了变化。虽然早期 SRE 关于新系统的努力可能更侧重于自动化操作和被动解决问题，但成熟的做法需要通过系统设计和工程，向主动发现和减轻可靠性风险的方向转变。这包括分析系统架构，与产品开发团队制定战略路线图，设计具有复原力的系统，推动整个组织作出技术决定。承认这一演变对于调整聘用过程至关重要。在以下各节中，我们将更深入地探讨界定伟大 SRE 的属性及其对设计有效<a id="ref-id1321"></a>和强力 SRE 聘用过程的影响。

<!-- English original
<a id="sec-2"></a>
-->

<a id="sec-2"></a>

<!-- English original
### Attributes of a Successful SRE
-->

### 优秀 SRE 的特质

<!-- English original
What makes a great<a id="ref-hir_sres_canatt"></a> SRE? A blend of technical acumen, problem-solving skills, and specific cultural attributes. Crucially, SREs often come from a wide variety of backgrounds and experiences. We consider this diversity of perspectives a key strength of the SRE function at Google because it drives creative problem solving in complex environments. Successful SREs have backgrounds ranging from traditional computer science or self-taught system administration to academic fields such as biochemistry, math, electrical engineering, physics, and even journalism and music theory. Candidate performance in interviews with future colleagues tends to be a better predictor of success than educational background.
-->

何谓大<a id="ref-hir_sres_canatt"></a> SRE ？技术敏锐、解决问题的技能以及具体文化特征的结合。关键是 SRE 经常来自广泛的背景和经验。我们认为这种观点的多样性是 SRE 在 Google 函数的关键力量，因为它推动在复杂环境中创造性地解决问题。SRE 成功的背景从传统的计算机科学或自学的系统管理到生物化学，数学，电气工程，物理，甚至新闻学和音乐理论等学术领域。与未来同事面谈时，候选人的表现往往比教育背景更能预测成功。

<!-- English original
SREs must be able to solve problems with software, meaning they should be able to write and maintain software, although they are not expected to code all the time. A typical SRE project might involve significant time spent on design, research, and convincing stakeholders before implementing a small code or configuration change. At Google, we expect every SRE candidate to be proficient at writing code, and many bring strong data structure and algorithms backgrounds. They must be skilled at technical system design, understanding systems down to their fundamental principles. Creative and systematic troubleshooting skills are essential for dissecting complex system failures, identifying potential causes, and triaging issues in an analytical way, often by formulating and testing hypotheses. SREs look for correlations and patterns across classes of incidents, rather than just solving the immediate problem. They display interest in and curiosity about technical infrastructure, seeking a deeper understanding of systems, processes, and problems.
-->

SRE 软件必须能够解决问题，意思是他们应该能够写作和维护软件，尽管他们不会一直被期望编码。一个典型的 SRE 项目可能涉及大量时间用于设计，研究，并令人信服利益相关方，然后实施一个小代码或配置变化。at Google，我们期望每个 SRE 候选人都精通写作代码，许多人带来了强大的数据结构和算法背景。他们必须精通技术系统设计，了解系统，使其符合基本原则。创造性和系统的排除故障技能对于解析复杂的系统故障、查明潜在原因和以分析方式对问题进行分类至关重要，通常通过制定和测试假设。SRE 寻找各类事件之间的关联性和规律，而不是仅仅解决眼前的问题。他们对技术基础设施表现出兴趣和好奇，寻求更深入地了解系统、流程和问题。

<!-- English original
A great SRE requires a [T-shaped blend of technical skills](https://oreil.ly/nGvpi). A consistent observation at Google is that breadth of technical knowledge and experience tends to be a better predictor of success in an SRE role than depth in a single technical field. Consequently, we encourage our hiring managers and decision makers to look for a candidate’s strengths, rather than getting hung up on gaps in some areas. This requires hiring managers to holistically assess candidates across performance in all interviews—an individual interview having gone poorly does not necessarily indicate an unsuitable candidate and could just as well reflect the performance of the interviewer. Broader contextual understanding allows SREs to quickly reason about unfamiliar system designs and their interdependencies. A successful SRE also needs the ability to think in terms of risks, proactively identifying potential issues and areas for improvement. Identifying and addressing a reliability risk before it causes an incident is naturally preferable to fixing issues after they happen. At Google, the majority of SRE hires do not have a specific SRE background or SRE experience; instead, we look for these core traits and skills.
-->

A great SRE 需要一个[T- 技术技能的成形组合](https://oreil.ly/nGvpi)。在 Google 上的一个一致的观察是，技术知识和经验的广度往往比在单一技术领域深度更能预测 SRE 作用的成功。因此，我们鼓励我们的雇用管理人员和决策者寻找候选人的优势，而不是沉迷于某些领域的空白。这就要求征聘管理人员在所有面试中全面评估候选人的各方面业绩——个别面试做得不好并不一定表明候选人不合适，而且也能够反映面试者的业绩。更广泛的背景理解允许 SRE 快速地解释不熟悉的系统设计及其相互依存关系。成功的 SRE 还需要有能力从风险角度思考，主动确定潜在的问题和需要改进的领域。确定和处理造成事故的可靠性风险，当然比在事故发生后解决问题更为可取。Google，大多数 SRE 的员工没有具体的 SRE 背景或 SRE 经验；相反，我们寻找这些核心特征和技能。

<!-- English original
Expanding on the behavioral aspects of great SREs, we value helpfulness very highly. In fact, we share this quote with every new SRE who joins Google as part of our SRE EDU onboarding program:

> Here’s what you do when someone breaks something or finds something very difficult to debug: You say thank you. Thank you for finding this edge case. Thank you for highlighting this overcomplicated part of our system. Thank you for pointing out this gap in our docs. And then you go make it so nobody can break it the same way again.
>
> Tanya Reilly, Google SRE 2005–2018 and author of [*The Staff Engineer’s Path*](https://www.oreilly.com/library/view/the-staff-engineers/9781098118723/) (O’Reilly, 2022)
-->

扩展伟大行为方面 SRE，我们高度评价帮助。事实上，我们与每一个加入 Google 的新 SRE 人分享这段话，作为我们 SREEDU 登机程序的一部分：

> 如此一来，当有人打破了某些东西或发现一些非常难调试的东西时，你就会这么做：你应该说谢谢。谢谢你找到这个边缘的案子谢谢你强调我们系统这个过于复杂的部分。谢谢你指出我们的文件的这个空白然后你去做它这样没有人能再打破它的方式。
>
> Tanya Reilly，2005—2018 年担任 Google SRE，著有[*《资深工程师之路》*](https://www.oreilly.com/library/view/the-staff-engineers/9781098118723/)（O’Reilly，2022 年）

<!-- English original
For example, the Google-wide incident response team—to whom we escalate the most fundamental and wide-ranging incidents—has adopted a culture of helping the requester above all, regardless of whether the escalation was necessary. If needed, feedback and education are provided after the incident concludes. In contrast, less successful critical response groups have been less welcoming and can be intimidating to new or junior staff, which might unintentionally discourage escalation of severe incidents (see [“Psychological safety”](04-The-Cultural-Context-of-SRE.md#ref-ch04_psychological_safety)).
-->

例如，Google - 整个事件响应团队—— 我们把最根本和最广泛的事件升级到他们身上—— 采用了一种首先帮助请求者的文化，无论升级是否必要。如有必要，在事件结束后提供反馈和教育。相比之下，不太成功的批评反应团队则不那么受欢迎，可能对新工作人员或低级工作人员造成恐吓，这可能会无意中阻止严重事件的升级（见[“心理安全感”](04-the-cultural-context-of-sre.md#ref-ch04_psychological_safety)）。

<!-- English original
At Google, SREs are expected to be able to challenge the status quo in an incident or technical debate alike, making a culture of psychological safety and respectful yet candid interaction indispensable. We remind people of this with a rallying cry, “No jerks!” Due to our broad purview, we often work with far more senior colleagues in the product development organization. Consequently, SRE fosters significant leadership and influencing skills earlier in an engineer’s career than in pure product development teams.
-->

Google，SRE 预计能够在事件或技术辩论中挑战现状，使一种心理安全感和尊重但坦率的互动文化成为不可或缺的。我们用一个叫喊“不要混蛋！”的呼声提醒人们注意这一点。由于我们的职权范围广泛，我们经常与产品开发组织中更多资深同事合作。因此，SRE 较之纯产品开发团队，在工程师职业生涯中更早地培养了重要的领导才能和影响技能。

<!-- English original
We expect SRE managers—all the way to the executive level—to bring solid technical skills and judgment to the role. It’s common practice that new managers and directors hired into Google SRE spend their first six months working as an individual contributor (IC). This typically includes an important learning experience: qualifying for being on-call for a major service or product. It’s perfectly fine for them to be a little out of practice. Their good judgment will return quickly, and we find that their willingness to engage in this technical onboarding<a id="ref-id1322"></a> period is a good predictor of being a culture fit for Google.
-->

我们期望 SRE 管理人员——一直到执行一级——为角色带来坚实的技术能力和判断力。通常的做法是，新聘任的经理和主任 GoogleSRE 将头六个月作为个人贡献者（IC）工作。这通常包括重要的学习经验：有资格成为值班主要服务或产品。也完全可以让这些孩子离开训练圈。他们的判断力会很快回归，我们发现他们愿意参与这个技术登机<a id="ref-id1322"></a>时期，是适合 Google 的文化的良好预测。

<!-- English original
<a id="sec-3"></a>
-->

<a id="sec-3"></a>

<!-- English original
### The Hiring Process
-->

### 招聘流程

<!-- English original
Many large companies<a id="ref-hir_sres_procs"></a> have a concept of role profiles or career ladders, which describe the expectations for employees in a given job role and seniority level. Google is no exception. Our desire to attract SREs with a plethora of perspectives and backgrounds led to SRE having *two* distinct role profiles, each with different interview configurations that can be optimized for different candidates’ strengths. The SRE Software Engineering (SRE-SWE) profile is strongly aligned to pure software development backgrounds, heavy on data structures and algorithms. The SRE System Engineering (SRE-SE) profile<a id="ref-id1323"></a><a id="ref-id1324"></a> recognizes the importance of holistic systems knowledge, with less focus on pure software development skills. Hires on either career path perform the same duties, but they bring the aforementioned diversity of approach to an SRE team. The way we connect the distinct role profiles to hiring is through what’s known as the “Treynor Curve,” which <a id="ref-treycrv_skls"></a>illustrates the spectrum of acceptable skill blends from both types of backgrounds ([Figure 5-1](#ref-ch05_fig01)).
-->

许多大公司<a id="ref-hir_sres_procs"></a>都有角色简介或职业阶梯的概念，这描述了在特定岗位角色和资历水平上对雇员的期望。Google 亦无例外。我们想要吸引 SRE，有着众多观点和背景，导致 SRE 角色特征*双*，SRE 软件工程 （SRE-SWE） 剖面与纯软件开发背景紧密一致，重压数据结构和算法。SRE 系统工程（SRE-SE）剖面<a id="ref-id1323"></a><a id="ref-id1324"></a>认识到整体系统知识的重要性，较少关注纯软件开发技能。职业道路上的受雇者都履行同样的职责，但他们将上述多样化的方法带到一个 SRE 的队伍中。将不同角色与雇用联系起来的方式是通过所谓的“Treynor 曲线”，<a id="ref-treycrv_skls"></a> 说明了两种背景（[图 5-1](#ref-ch05_fig01)）中可接受的技能组合的谱面。

<!-- English original
<a id="ref-ch05_fig01"></a>
![Diagram illustrating the Treynor Curve in SRE hiring, showing the balance between systems engineering skills and software engineering skills to evaluate candidates against different hiring bars.](assets/sre2_0501.png)
-->

<a id="ref-ch05_fig01"></a>
![图表在招聘中说明 Treynor 曲线 SRE，显示系统工程技能和软件工程技能之间的平衡，以不同雇佣栏来评价候选人。](assets/sre2_0501.png)

<!-- English original
**Figure 5-1. The Treynor Curve<sup><a id="ref-id1325-marker"></a>[1](#ref-id1325)</sup> of SRE hiring**
-->

**图 5-1. SRE 雇用的 Treynor 曲线<sup><a id="ref-id1325-marker"></a>[1](#ref-id1325)</sup>**

<!-- English original
The interview process <a id="ref-id1326"></a>is structured to cover a range of skills essential for the role, assigning specific topics to each interviewer. This accommodates candidates who might have traded some depth in one field for breadth across both development and systems fields, sometimes referred to as “hybrid” candidates.
-->

面试过程<a id="ref-id1326"></a>的结构涵盖角色所必需的一系列技能，为每个面试者分配特定的主题。这容纳了可能在一个领域进行深度交易，跨越发展和系统领域，有时被称为“hybrid”候选人的候选人。

<!-- English original
Let’s look more closely at the two main tracks candidates might follow. The SRE-SWE track<a id="ref-id1327"></a><a id="ref-id1328"></a> follows the same hiring process used for product development teams at Google. This typically centers on data structures and algorithms, as well as high-level software and API design. The SRE-SE track places more emphasis on system design skills, specifically non-abstract large system design (NALSD), which are evaluated in an interview dedicated to this topic. What sets these interviews apart from a SWE system design interview is that we also assess candidates on their ability to provide realistic numeric estimates and reason about trade-offs for reliability, cost, and difficulty, working through design layers, potentially down to the hardware. We look for candidates who can quickly understand how something works, even if they haven’t seen it before.
-->

让我们更仔细地看看可能遵循的两大轨道候选人。SRE-SWE 轨 <a id="ref-id1327"></a> <a id="ref-id1328"></a> 遵循产品开发团队在 Google 时使用的相同的聘用流程。这通常以数据结构和算法以及高端软件和 API 设计为中心。SRE-SE 曲目更强调系统设计技能，具体来说是非抽象的大型系统设计（NALSD），在专为这个专题进行的采访中评价这些技能。将这些面试与 SWE 系统设计面试区分开来，也是我们评估候选人是否有能力提供现实的数字估计和理由，以在可靠性、成本和难度方面作出权衡，通过设计层进行，可能到硬件上。我们寻找能很快理解事物如何运作的候选人，

<!-- English original
Due to SRE’s cross-functional nature, we consider the ability to lead and influence a core skill. We typically expect a senior SRE to be capable of acting as a technical lead for an entire SRE team, and a staff SRE to be able to provide technical leadership to the aligned product development organizations. Consequently, all senior SRE candidates receive an interview that focuses on leadership skills.
-->

由于 SRE 的跨功能性质，我们考虑领导和影响核心技能的能力。我们一般期望一名高级 SRE 能够作为整个 SRE 团队的技术领头人，以及一名工作人员 SRE 能够为配合产品开发组织提供技术领导。因此，所有高级 SRE 候选人都接受以领导技能为重点的面试。

<!-- English original
Naturally, management candidates are interviewed for their management skills and experience, but since they are expected to meet the technical bar of a staff engineer, they also receive the same set of technical interviews that any individual contributor would.
-->

自然，管理候选人接受面试时，会获得管理技能和经验，但由于预期他们会遇到一名工作人员工程师的技术问题，他们也会接受与任何个人贡献者相同的技术面试。

<!-- English original
Given what is typically taught in universities, early career hires often follow a SWE-centric hiring process. The specific considerations and strategies for hiring new university graduates into SRE are a distinct topic, which we <a id="ref-id1329"></a>will cover in detail in the next section.
-->

鉴于大学通常教授什么，早期职业雇用往往遵循 SWE- 以为中心的雇用过程。SRE 雇用新的大学毕业生的具体考虑和战略是一个独特的议题，我们<a id="ref-id1329"></a>将在下一节详细论述。

<!-- English original
<a id="sec-4"></a>
-->

<a id="sec-4"></a>

<!-- English original
### Hiring New Graduates into SRE: A Case Study in Ireland
-->

### 招聘应届毕业生担任 SRE：爱尔兰案例研究

<!-- English original
SRE principles <a id="ref-id1330"></a>and practices and large system design are not routinely taught in school. There is also a perception among many existing SRE practitioners that to be successful in this field, you have to be fairly senior already. Despite this, we’ve found it is absolutely possible to hire students directly from colleges and universities and bootstrap these new graduates into the SRE role. While it is a big leap to go from running a pet project spun up on a single VM for a class assignment to serving millions or even billions of users, it is possible to teach new graduates the skills required to be effective SREs through experience and targeted outreach programs. In this section, we explore our experience turning new graduates into new SREs in a volunteer-driven program that we ran in Ireland. While what follows describes our experience in that setting, we have now successfully replicated this approach in a number of other countries in Europe and beyond.

> **Warning**
>
> While we believe that new graduate SREs can be successful in both large and small organizations, the size of your organization will determine how much effort you can afford to invest in a program like this. What follows worked for us as a large SRE organization where we were able to harness small contributions spread across dozens of volunteers (one to eight hours per person per quarter, on average). If you are a start-up or smaller company, this level of investment is likely prohibitive. Consider using the strategies we will describe next, but on a smaller scale (e.g., focus your efforts on raising awareness of the SRE profession at a single conveniently located school).
-->

SRE 原理 <a id="ref-id1330"></a> 以及实践和大型系统设计在学校中并没有例行教学。在许多已有的 SRE 从业人员中，也有一种看法，即要在这一领域取得成功，你就必须已经相当高的级别了。也让新毕业生进入角色 SRE。虽然从一个宠物项目运行到一个单项 VM 的课堂任务，到服务数百万甚至数十亿用户，这是一个巨大的飞跃，但通过经验和有针对性的外联方案，可以向新毕业生传授有效所需的技能 SRE。本文探讨在爱尔兰举办的志愿者推动的方案中，我们把新毕业生变成新毕业生的经验 SRE。下面介绍的是我们在这方面的经验，但我们现在在欧洲和其他一些国家成功地复制了这一方法。

> **警告**
>
> 虽然我们认为新毕业生 SRE 在大团队织中都能获得成功，但你们组织的规模将决定你们能为这样的计划投资多少努力。接下来的我们作为一个大型组织 SRE 工作，我们能够利用分散在数十个志愿者（平均每季度每人 1 至 8 小时）的小贡献。如果你是一家创办或较小的公司，这种投资水平很可能是令人望而却步的。考虑使用我们接下来描述的战略，但规模较小（例如，将努力的重点放在提高一个位于方便的学校对 SRE 职业的认识上）。

<!-- English original
<a id="sec-5"></a>
-->

<a id="sec-5"></a>

<!-- English original
#### Identifying the challenges
-->

#### 识别挑战

<!-- English original
When we started our <a id="ref-hrng_nwgrad_chlngs"></a>program focused on new graduate SRE hiring in Ireland, we analyzed our existing new grad hiring pipeline and identified several key challenges. First, students in Ireland weren’t aware that Google hired engineers in Dublin at all. In addition, many students did not know what the SRE role was, so enticing them to apply was a problem. We discovered that many students lacked practical coding experience outside the classroom, and they often weren’t trained on how to write compelling resumes or CVs, making it difficult for recruiters to assess them “on paper.” Interviews were also a challenge—students sometimes didn’t do well due to nervousness or simply not being accustomed to talking through their thought processes on the spot. They didn’t realize how important it is to give the interviewer enough signal to assess them for the SRE role. Furthermore, once hired, [imposter syndrome](https://oreil.ly/qCPQf) is a very real challenge for newcomers ramping up in demanding technical roles like SRE, and new <a id="ref-id1331"></a>graduates are no exception.
-->

当我们开始我们的<a id="ref-hrng_nwgrad_chlngs"></a>计划时，专注于爱尔兰的新毕业生 SRE 的招聘，我们分析了我们现有的新的毕业生招聘管道，并确定了几个关键的挑战。学生们都觉得自己没有意识到 Google 都柏林的工程师此外，许多学生不知道 SRE 的角色是什么，因此诱导他们申请是个问题。我们发现许多学生在课堂外缺乏实际的编码经验，他们常常没有受过如何写出令人信服的简历或 CVs 的培训，因此招聘者很难“在纸上”评估这些内容。访谈也是一个挑战 — — 学生有时因为紧张或者不习惯通过当场思考过程交谈，所以成绩不好。给采访者足够的信号，让他们为 SRE 角色做出评价，此外，[冒牌货综合症](https://oreil.ly/qCPQf)一旦被雇用，对于在要求担任 SRE 等技术角色方面更形激烈的新人来说，是一个非常现实的挑战，而<a id="ref-id1331"></a>新毕业生也不例外。

<!-- English original
<a id="sec-6"></a>
-->

<a id="sec-6"></a>

<!-- English original
#### Raising awareness and skill building
-->

#### 提升认识与培养技能

<!-- English original
Addressing these challenges required a proactive two-pronged approach focused on awareness raising and skill building. SRE is about running services in production, which is not typically an academic pursuit. As a result, it was essential to make students aware of SRE as a profession and pique their curiosity and interest to learn more and try out the role. We did this through large-scale open houses at our offices and campus tech talks. Partnering with student groups and showing up at relevant events (e.g., those hosted by student computer science societies) helped us build a high-quality pipeline. Cultivating contacts among faculty and career services was also key to getting the word out that we were recruiting new graduates.
-->

应对这些挑战需要采取积极的双管齐下的办法，重点是提高认识和技能建设。SRE 是关于在生产中经营服务，这通常不是学术追求。因此，必须让学生认识到 SRE 是一种职业，并激发他们的好奇心和兴趣，以学习更多，并尝试这个角色。我们通过在办公室和校园技术会谈大规模开放房屋来完成这项工作。与学生团体合作，并在相关活动（如学生计算机科学协会主办的活动）中露面，帮助我们建造了高质量的管道。培养教师与职业服务机构之间的联系，也是我们招聘新毕业生的关键所在。

<!-- English original
Skill building is <a id="ref-id1332"></a>equally important to help students succeed in the hiring process. Offering resume workshops helped students craft better applications that stood out. To signal the importance of practical problem-solving experience, we ran algorithms workshops and code retreats, and we sponsored and signal-boosted coding competitions. This helped students improve their resumes and interview-readiness. Publicly available resources, such as our [SRE Classroom materials](https://sre.google/classroom) that dive deep into the principles of non-abstract large system design, were also useful in introducing students to SRE. Finally, we forged partnerships beyond Ireland to scale our SRE new grad outreach. In particular, we partnered with Major League Hacking on a global scholarship program that included a course on SRE fundamentals.
-->

技能建设<a id="ref-id1332"></a>对于帮助学生在聘用过程中取得成功同样重要。提供恢复性讲习班有助于学生更好地应用这些突出的应用。为了表明实际解决问题经验的重要性，我们运行了算法工作坊和代码退场，我们赞助和信号启动编码竞赛。这有助于学生改进简历和面试准备情况。公共资源，如我们[SRE 教室材料](https://sre.google/classroom)深入非抽象大系统设计原理的潜入，也有益于向学生介绍 SRE。最后，我们建立了超越爱尔兰的伙伴关系，以扩大我们 SRE 新的分级外联。特别是，我们与大联盟黑客合作，实施了一项全球奖学金方案，其中包括一个 SRE 基本知识课程。

<!-- English original
<a id="sec-7"></a>
-->

<a id="sec-7"></a>

<!-- English original
#### Strategies for forging new SREs from new graduates
-->

#### 将应届毕业生培养为 SRE 的策略

<!-- English original
Our strategy for bringing<a id="ref-sre_hng_plcmntstrat"></a><a id="ref-hir_nwgrads_plcmntstrat"></a> new graduates into Google SRE roles involved several steps. As discussed in the previous section, we started by raising awareness of engineering opportunities, specifically emphasizing SRE through various targeted events. We also created a dedicated hashtag that students could reference on social media to stay up-to-date on the latest events and opportunities. Having someone active on social media be a single face for our student outreach in Ireland was also very effective. At one point, career services at different universities were telling their students to connect with our “front person” on LinkedIn.
-->

我们把<a id="ref-sre_hng_plcmntstrat"></a><a id="ref-hir_nwgrads_plcmntstrat"></a>新毕业生纳入 GoogleSRE 角色的战略涉及几个步骤。如上一节所述，我们首先通过各种有针对性的活动，提高对工程机会的认识，特别强调 SRE。学生们可以在社交媒体上参考，以了解最新事件及机会。由活跃在社交媒体上的人来做我们爱尔兰学生的单一面孔，不同大学的职业服务机构曾一度要求学生在 LinkedIn 上与我们的“前身”联系。

<!-- English original
We then put a strong focus on getting students in as interns as early as their first or second year of university. The barrier to entry tends to be lower for internships, and time-bound placements provide students with valuable hands-on experience working with large distributed systems. Many students that we recruited through our outreach program in Ireland came back for multiple internships before graduation. Internships allow students to try SRE before committing to it as a full-time career choice.
-->

然后，我们大力强调让学生早在大学一二年级就作为实习生进入学校。进入的壁垒往往较少用于实习，有时限的安置为学生提供了与大型合作的宝贵亲身体验分布式系统。我们通过在爱尔兰的外联方案招募的许多学生在毕业前回来接受多个实习。实习允许学生在承诺作为全职职业选择之前尝试 SRE。

<!-- English original
We worked to mobilize our existing SRE community as volunteers and role models. Our engineers talked about their work, built excitement, and demystified the role. We found that recent graduates who had come through the program themselves were particularly relatable to current students. Because the students could see a bit of themselves in these SRE speakers, this helped to address the issue of imposter syndrome in hiring new graduates (“If they can do it, so can I!”). One student who attended early events and workshops, interned in Google SRE in Dublin, and is now a staff SRE and tech lead, later hosted an intern himself. Another student attended our flagship Open House, interned, was hired as a full-time SRE, and then volunteered to run events and mentor new students. These examples illustrate what we affectionately refer to as the “circle of life.” Students recruited through the program now run the program, with a core volunteer team spanning four generations of SRE hires sustaining its operations.
-->

我们努力动员我们现有的 SRE 社区成为志愿者和榜样。我们的工程师谈论了他们的工作，建立了兴奋，并解密了这个角色。我们发现，最近通过这个课程的毕业生本人特别能为现在的学生所赞叹。因为学生们可以看到自己在这些 SRE 发言者中，这有助于解决雇用新毕业生时冒牌综合症的问题（“如果他们能做到这一点，我也能！”）。一名学生参加了早期的活动和讲习班，在都柏林 GoogleSRE 被实习，现为教职员 SRE 和技术领头人，后来亲自主持实习。另一位学生参加了我们的旗舰开放之家，实习，被聘为全职 SRE，之后志愿主持活动，辅导新生。这些例子说明了我们所热切地称之为“生命圈 ”。通过该方案招聘的学生现在管理着该方案，一个核心志愿者团队跨越四代 SRE 雇佣了维持其运作。

<!-- English original
Once hired, whether as an intern or full-time, newcomers benefit greatly from structured support. Internship hosts or new hire mentors serve as primary points of contact, scheduling regular check-ins and offering guidance tailored to the new grad’s skill set and level. These hosts and mentors lower the barrier for new graduates to ask questions. A starter project that is useful, self-contained, achievable, and not time-sensitive (see [“Training SREs”](#ref-ch05_training_sres) for more on this) is a good backbone for learning, introducing the new hire to important team concepts, infrastructure, and codebases through practical application.
-->

无论是作为实习生还是全职，新来者一旦被雇用，就从结构化支助中受益匪浅。实习东道主或新聘导师是主要联系人，定期报到，并针对新的研究生技能设置和级别提供指导。这些主持人和导师降低了新毕业生问问题的障碍。一个有用、自足、可实现、不具有时间敏感性的启动项目（关于这一点，详见[“培训 SRE”](#ref-ch05_training_sres)）是学习的良好支柱，通过实际应用，将新聘人引入重要的团队概念、基础设施和代码库。

<!-- English original
It’s important to play the long game when building a new grad SRE recruiting program, recognizing that increasing hiring numbers significantly can take several years. Our own graph shows a steady increase over seven years, during which time we multiplied our hires by more than an order of magnitude ([Figure 5-2](#ref-ch05_fig02)).
-->

成立新格勒 SRE 招聘计划时，一定要玩这个长游戏，我们自己的图表显示，在 7 年里，雇用人数稳步增加，在此期间，我们雇用人数增加了一个数量级以上（[图 5-2](#ref-ch05_fig02)）。

<!-- English original
<a id="ref-ch05_fig02"></a>
![Graph showing a steady increase in new grad hiring, with full-time roles and internships/placements growing over a seven-year period.](assets/sre2_0502.png)
-->

<a id="ref-ch05_fig02"></a>
![图显示，新的研究生雇用人数稳步增加，全职角色和实习/职位在七年中不断增长。](assets/sre2_0502.png)

<!-- English original
**Figure 5-2. New grad hiring trends at Google over a seven-year period**
-->

**图 5-2. Google 7 年期间新的格级雇用趋势**

<!-- English original
However, demonstrating short-term wins, such as an increase in applicants, in the fraction of applicants who were selected for interviews, and in interns hired, helped us maintain interest and support for the program from our stakeholders. If you are at a smaller company or a start-up and feel like seven years is an untenable amount of time to wait for results, take heart: as this graph indicates, a big chunk of the hiring benefits (e.g., increased student placements) were realized in less than two years.
-->

然而，短期的证明胜负，例如申请人增加，被选中面试的申请人比例增加，以及被聘用的实习生，帮助我们保持对节目的兴趣和支持利益相关方。若要在较小的公司或开办企业，觉得七年是等待结果的无法忍受的时间，请记住：如此图所示，雇用福利（例如增加学生安置）的很大一部分在不到两年的时间里实现。

<!-- English original
Former interns converting to full-time hires was a critical success metric for the program. Taking a broad view of success was also valuable. We consider it a success if a student is hired into an internship or full-time role anywhere in the world. Additionally, while we primarily focus on SRE recruiting, we treat it as a “win” if we successfully place students into a wide range of engineering roles, including software engineering or product management. Those who interned in SRE but ended up working as software developers carried their knowledge and experience with SRE far and wide across Google, which <a id="ref-id1333"></a><a id="ref-id1334"></a>was in itself a win for reliability.
-->

将前实习生转为全职，是该方案的一个重要成功尺度。广泛看待成功也是有价值的。我们认为，如果雇用学生到世界任何地方实习或担任全职职务，这是成功的。此外，虽然我们主要关注 SRE 招聘，但如果我们成功地将学生安排到广泛的工程角色中，包括软件工程或产品管理，我们把它视为一种"胜利"。那些在 SRE 中实习但最后作为软件开发者工作的人，在 Google 中广泛而广泛地传播了与 SRE 的知识和经验，<a id="ref-id1333"></a> <a id="ref-id1334"></a>本身就是可靠性的胜利。

<!-- English original
<a id="sec-8"></a>
-->

<a id="sec-8"></a>

<!-- English original
#### Collaborating effectively with staffing teams
-->

#### 与招聘团队有效协作

<!-- English original
Successfully <a id="ref-hir_nwgrads_impprog"></a>implementing a new grad hiring program requires cross-functional collaboration. For example, the expertise, processes, and support provided by our recruiting team were essential, even though at first they were skeptical about this university outreach effort led from within the Google SRE team in Dublin. If you encounter skeptics, as we did, take the time to understand their concerns. Our steady progress increasing applicants and success in the interview process turned them into allies. Recruiting a recruiter to join the core outreach team was also highly beneficial to the program.
-->

成功<a id="ref-hir_nwgrads_impprog"></a> 执行一个新的格蕾招聘方案需要跨功能协作。例如，我们招聘团队提供的专门知识、流程和支持至关重要，尽管他们起初对在都柏林 GoogleSRE 团队内领导的大学外联工作持怀疑态度。如果你像我们一样遇到怀疑者，需要时间来理解他们的关切。我们稳步取得进展，使更多的申请人和面试进程的成功，使他们成为盟友。招聘一名招聘人员加入核心外联团队，也对该方案非常有益。

<!-- English original
It’s important to point out that an SRE student outreach program like ours can be carried out as a grassroots effort rather than by formally staffing a team. Our experience in Ireland showed that with distributed but sustained effort, a 20% project<sup><a id="ref-id1335-marker"></a>[2](#ref-id1335)</sup> spearheaded by a passionate group of volunteers on the SRE team can be effectively developed into a robust and sustainable new graduate <a id="ref-id1336"></a>hiring pipeline. So, yes—you *can* forge new graduates into new SREs.
-->

需要指出的是，SRE 学生推广计划，我们爱尔兰的经验表明，通过分散但持续的努力，SRE 团队中一群热情的志愿者带头的 20%的项目<sup><a id="ref-id1335-marker"></a>[2](#ref-id1335)</sup>可以有效地发展成为一支强大和可持续的新毕业生<a id="ref-id1336"></a> 雇用管道。如此，是的，你*能够* 将新毕业生塑造成新 SRE。

<!-- English original
<a id="sec-9"></a>
-->

<a id="sec-9"></a>

<!-- English original
### SRE Hiring Antipatterns
-->

### SRE 招聘中的反模式

<!-- English original
Just like <a id="ref-hir_progchlngs"></a>running services in production, we recognize that perfection is impossible with processes, too. Our hiring process into SRE at Google is definitely not perfect, but we continuously try to improve it. We’ll cover some of our (often hard-won) learnings here, but we want to acknowledge that there is always more to learn and improve about the SRE hiring experience.
-->

就像<a id="ref-hir_progchlngs"></a>在生产中运行服务一样，我们承认，过程也不可能完美。我们的 SRE 在 Google 的招聘过程绝对不是完美的，但我们不断尝试改进。也希望承认 SRE 的雇用经验总是更多，

<!-- English original
When hiring Site Reliability Engineers, it’s crucial to recognize that the recruitment process is far more than a simple operational function. It likely serves as a potential future colleague’s very first exposure to the SRE role—an unfamiliar role for many candidates—and these initial impressions are formative. Speed matters in the hiring process: prolonged waiting periods between stages can be particularly stressful for candidates, especially those less familiar with the role’s expectations. Our internal research showed a direct relationship between the time from a candidate’s initial application to an offer and candidate dropout rate, especially where the process extended past about 40 calendar days. Instead of solely focusing on process throughput, we continuously review and optimize for single-candidate latency to increase hiring success. We’ve learned to never underestimate the importance of the candidate experience, regardless of the candidate’s seniority level.
-->

招聘站点可靠性工程师时，必须认识到招聘过程远不止是简单的操作功能。这可能是未来同事第一次接触 SRE 角色——许多候选人不熟悉的角色——这些初步印象是成形的。征聘过程中的速度问题：各阶段之间的长时间等待对候选人，特别是那些不太熟悉角色期望的候选人来说，可能特别紧张。我们的内部研究表明，从候选人最初提出申请到申请和候选人退学率之间有着直接的关系，特别是在这一过程超过 40 个日历日的情况下。我们不仅注重流程吞吐量，还不断审查和优化单一候选人延迟，以增加聘用成功。不论候选人的资历如何，我们学会了永远不要低估候选人经验的重要性。

<!-- English original
It is also crucial that those involved in making hiring decisions don’t just look for reasons to reject candidates. Instead, we look for the strengths and value-adds that a candidate brings. This is especially vital in SRE because the role uniquely benefits from diverse perspectives and a breadth of experience. Our focus on strengths manifests in the hiring process through offering candidates a choice of interview slates that are tuned to reflect their different backgrounds. We avoid interviews focused on brainteasers or trivia and instead structure them to cover essential SRE skills. Building concrete large-scale systems and coding are key skills we look for in all candidates.
-->

参与决定雇用的人不要仅仅寻找理由拒绝候选人，这一点也至关重要。相反，我们寻找候选人带来的优势和附加值。这在 SRE 中特别重要，因为角色从不同的观点和广泛的经验中独有地受益。我们注重实力，通过向候选人提供选择的面试名单，反映他们不同的背景，在征聘过程中表现出来。我们避免采访专注于脑电图或三角形，而是安排他们来覆盖基本 SRE 技能。建立具体的大规模系统和编码是我们在所有候选人中寻找的关键技能。

<!-- English original
The practice of separating the interviewing process from the final hiring decision and utilizing a committee of engineers to make hire/no-hire determinations is essential to ensure a consistent standard, given the criticality of the systems SREs own. This committee assesses the merits of each potential hire on a case-by-case basis and helps prevent individual managers from potentially compromising hiring standards to fill immediate vacancies. While this separation of interviews and decisions does not come without process overhead, it contributes to our overarching goal to hire candidates who are smart, passionate, and able to quickly understand new systems, recognizing that for SRE the right mindset and potential for growth are more important than a <a id="ref-id1337"></a>specific conventional background.
-->

鉴于系统本身的临界性，将面试过程与最后雇用决定分开，并利用工程师委员会来确定雇用/不雇用合同的做法对于确保标准一致至关重要 SRE。该委员会根据具体情况评估每个潜在雇用的利弊，帮助防止个别管理人员可能损害征聘标准，以填补立即出现的空缺。虽然这种将面试和决定分开的做法并非没有程序管理费，但它有助于我们的总目标，即雇用聪明、热情和能够迅速了解新系统的候选人，认识到 SRE 正确的思维和增长潜力比<a id="ref-id1337"></a>具体的传统背景更重要。

<!-- English original
<a id="ref-ch05_training_sres"></a>
-->

<a id="ref-ch05_training_sres"></a>

<!-- English original
<a id="sec-10"></a>
-->

<a id="sec-10"></a>

<!-- English original
## Training SREs
-->

## 培训 SRE

<!-- English original
In this <a id="ref-id1338"></a>section, we’ll explore how Site Reliability Engineers acquire and maintain the skills required throughout their careers. We’ll address the topic from two different perspectives: organizations that need to build and manage effective SRE training programs, and individual SREs navigating their personal learning journeys. We will look at both the formal programs organizations can implement, such as structured training courses and onboarding processes, and the various informal learning approaches individuals can utilize to develop and deepen their technical expertise and system-specific context. The goal is to provide insights relevant to a broad audience: aspiring SREs just starting out, practicing SREs looking to grow, and the managers responsible for supporting their team members’ development and career growth.
-->

在那间<a id="ref-id1338"></a>将探索如何在“我们”中站点可靠性工程师获得并保持其整个职业生涯所需的技能。需要建立和管理有效的 SRE 培训方案的组织，以及个人 SRE ，以个人学习旅程为目的。我们将审视正规方案组织能够执行的两种方案，例如结构化培训课程和入职程序，以及个人可以利用的各种非正式学习方法来发展和深化其技术专长和系统的具体情况。目标是提供与广大受众相关的见解：志向 SRE 刚刚开始，练习 SRE，期待成长，以及负责支持团队成员发展和职业成长的管理人员。

<!-- English original
<a id="sec-11"></a>
-->

<a id="sec-11"></a>

<!-- English original
### Setting SREs Up for Success as an Organization
-->

### 组织如何帮助 SRE 取得成功

<!-- English original
Let’s start by focusing on the vital role organizations play in developing the skills of their SREs. We’ll explore how organizations can effectively design, implement, and manage training initiatives, drawing insights from approaches and programs that we’ve established at Google. We’ll dive into how to identify learning needs, structure formal training courses, and incorporate valuable and scalable informal learning opportunities.
-->

以组织在培养技能中所起的关键作用为起点 SRE。我们将探索各组织如何有效地设计、实施和管理培训举措，从我们制定的方法和方案中汲取深刻的见解。Google。如何确定学习需求、安排正规培训课程、以及纳入宝贵且可扩展的非正式学习机会。

<!-- English original
Our goal is to make sure that new team members are set up for success and that experienced team members have opportunities to build and exercise new skills, all while reinforcing a robust culture of reliability.
-->

我们的目标是确保为成功而设立新的团队成员，确保有经验的团队成员有机会建立和运用新的技能，同时加强强有力的可靠性文化。

<!-- English original
<a id="sec-12"></a>
-->

<a id="sec-12"></a>

<!-- English original
#### The case for investment in training
-->

#### 为什么值得投资培训

<!-- English original
But first, why<a id="ref-trn_sres"></a> invest in training at all? Let’s start by considering the case of no training—the “sink or swim” approach. “Sink or swim” means you just let your SREs figure things out on their own with no guidance or support. This lack-of-training strategy breeds stress, frustration, low morale, imposter syndrome, and even attrition.
-->

但首先，为什么<a id="ref-trn_sres"></a> 投资培训呢？开始考虑不训练的情况，“沉或游泳”是指你只是让你 SRE 自己去想，却又得不到任何指导或支持。这种缺乏训练的战略滋生压力，沮丧，士气低落，冒牌货综合症，甚至自然减员。

<!-- English original
Proactively training your SREs has several key benefits in addition to avoiding the challenges inherent in that approach. Investing in training:

- Signals leaders’ commitment to employee development
- Ensures everyone is operating under the same set of principles and practices
- Reinforces desired behaviors
- Helps disseminate or perpetuate the desired organizational culture
-->

主动培训你的 SRE 除了避免这种方法固有的挑战之外，还有几个关键的好处。投资于培训：

- 领导人对雇员发展的承诺
- 确保每个人按照同样的原则和做法行事
- 强化期望的行为
- 帮助传播或延续所期望的组织文化

<!-- English original
The return on investment (ROI) of a <a id="ref-id1339"></a>training program can also be calculated more tangibly. Let’s work through the new hire scenario ([Table 5-1](#ref-ch05_table_01)).
-->

<a id="ref-id1339"></a> 培训方案的投资收益（ROI）也可以更具体地计算。透过新的雇佣方案（[表 5-1](#ref-ch05_table_01)），

<!-- English original
<a id="ref-ch05_table_01"></a>
-->

<a id="ref-ch05_table_01"></a>

<!-- English original
**Table 5-1. Factors that influence new hire training ROI**

| **Factor** | **“Sink or swim”** | **With training** |
| --- | --- | --- |
| Time to find and onboard a new hire | X weeks | Same |
| Effort to find and onboard a new hire | Y weeks recruiter/interviewer time; Z dollars in advertising, travel, relocation, etc. | Same |
| Time from onboarding to fully actualized and productive SRE | A weeks | A – B weeks<br> B = rate at which training accelerates ramp-up |
| Time to complete onboarding training | 0 weeks | C weeks |
| Effort to train | 0 weeks | D hours mentor/instructor time per new hire |
| Rate of attrition within the first year | E% | E – F%<br> F = the decrease in attrition rate attributable to effective onboarding |
-->

**表 5-1. 影响新聘培训的因素 ROI**

| **因素** | **“沉或游泳”** | **培训** |
| --- | --- | --- |
| 是时候找份新工作了 | X 周数 | 一样 |
| 努力寻找新工作并上岗 | Y 周招聘/采访时间；Z 元在广告，旅行，搬迁等环节。 | 一样 |
| 从上岗到完全实现和有成效的时间 SRE | 一个星期 | A — B 周<br> B = 培训加速升级的速度 |
| 完成入职培训的时间 | 0 个星期 | C 周数 |
| 努力训练 | 0 个星期 | 每新雇用的辅导员/教官时间 D 小时 |
| 第一年内自然减员率 | 占总预算的% | E — F% <br> F = 有效上岗导致的自然减员率下降 |

<!-- English original
There is a worked example in [Appendix A](Appendix-A-Calculating-the-ROI-of-Training-Investment.md#ref-appa) if you’d like to go deeper into making the business case for your own SRE training program. The time invested in training can be recouped in a faster ramp-up (e.g., to on-call), decreased attrition, or both. In some cases, a reputation for having a strong onboarding program can make it easier to hire, thus indirectly reducing the <a id="ref-id1340"></a>cost of recruiting.
-->

[附录 A](appendix-a-calculating-the-roi-of-training-investment.md#ref-appa) 中有一个实例，如果您想更深入地为自己的 SRE 培训方案做商业论证，投入培训的时间可以被加速提升（如至值班），减员，或者两者兼而有之。在某些情况下，由于拥有强大的上岗计划而获得的声誉可以使得招聘更加容易，从而间接降低招聘成本<a id="ref-id1340"></a>。

<!-- English original
<a id="sec-13"></a>
-->

<a id="sec-13"></a>

<!-- English original
#### Training options by org size
-->

#### 不同规模组织的培训选择

<!-- English original
Building<a id="ref-trn_sres_orgszcons"></a> and running training programs does not happen for free. The training approaches you consider and how they are delivered necessarily vary based on organization size.
-->

建设<a id="ref-trn_sres_orgszcons"></a>和运行的培训方案不会免费进行。培训办法和如何提供，必然因组织规模而异。

<!-- English original
There is no one-size fits all approach to SRE training; rather, training methods lie along a continuum from low effort to high effort.<sup><a id="ref-id1341-marker"></a>[3](#ref-id1341)</sup> Typical methods include (from lowest to highest effort):
-->

SRE 培训没有一种单一的适用于所有方法；相反，培训方法是沿着从低努力到高努力的连续体。<sup><a id="ref-id1341-marker"></a>[3](#ref-id1341)</sup> 典型方法包括（从低努力到最高努力）：

<!-- English original
**Self-study**
-->

**自学**

<!-- English original
Point <a id="ref-id1342"></a>people at relevant resources, but leave them to consume the material on their own.
-->

<a id="ref-id1342"></a>点相关资源的人，但让他们自己消耗材料。

<!-- English original
**The buddy system**
-->

**哥们系统**

<!-- English original
Pair people up so that the less experienced person can learn from the more experienced person, or provide team members with a mentor to answer questions and to shadow or reverse shadow key operations.
-->

将人对齐，让经验较少的人能够向经验较丰富的人学习，或者为团队成员提供导师，回答问题，并阴影或反向阴影关键操作。

<!-- English original
**Ad hoc classes**
-->

**特设班**

<!-- English original
Offer training on different topics in the form of formal talks or informal<a id="ref-id1343"></a> whiteboard sessions.
-->

以正式会谈或非正式形式提供不同专题的培训<a id="ref-id1343"></a> 白板会议。

<!-- English original
**Systematic training**
-->

**系统培训**

<!-- English original
Provide a formal program with well-thought-out learning objectives and content to support those objectives. Training should be offered consistently on a scheduled basis.
-->

提供一份正式方案，其中包含深思熟虑的学习目标和内容，以支持这些目标。培训应始终如一地按期进行。

<!-- English original
It’s useful to draw an analogy between the software development lifecycle and the process of building and running a training program. Just as software development involves both the definition of what product features are to be built and the operational considerations of how they will be deployed reliably to meet user needs, a training program also has distinct what and how dimensions. The “what” is the training content itself—the curriculum, the topics covered, and the learning materials. The “how” is equally important, covering how the training is delivered in a consistent and reliable way that effectively meets learner needs.

> **Tip**
>
> Training options fall on a spectrum of development and operational cost. A self-paced curriculum requires the same if not more effort to develop, but the operational cost to run the program is much lower.
-->

软件开发生命周期与建立及运行培训程序的过程之间作个类比是有用的。正如软件开发既涉及如何确定将建立哪些产品特征，也涉及如何可靠地部署这些特征以满足用户需要的业务考虑，培训方案也具有不同的内容和内容。“什么”是培训内容本身——课程、所涉主题和学习材料。“如何”同样重要，它涵盖如何以一致和可靠的方式提供训练，从而有效地满足学习者的需求。

> **提示**
>
> 培训备选方案取决于发展和业务费用的方方面面。自行节奏的课程需要同样甚至更多的努力来开发，但运行程序的运作成本要低得多。

<!-- English original
The “how” is important for both small and large organizations. Small organizations lack the resources to stand up elaborate and time-intensive programs. In large organizations, the ability to effectively manage the delivery of training, including aspects like logistics, reporting, and the curation of materials to keep them up-to-date, directly impacts the program’s success and scalability. You likely have more people who can get involved and more organizational structures to hook into. However, the throughput of learners is probably higher too, and thus the operational cost of running a training program increases unless you take steps to ensure the program scales sustainably (more on that in [“Training Program Operations”](#ref-ch05_training_program_operations)).
-->

“如何”对大团队织都很重要。小型组织缺乏资源来支撑精心制定和时间密集的方案。在大型组织中，有效管理培训提供的能力，包括后勤、报告和教材的整理，以不断更新，直接影响到方案的成功和可扩展性。你可能有更多的人可以参与和更多的组织结构钩在一起。然而，学习者通过量可能也更高，因此，除非采取步骤确保方案规模的可持续性（更多在[“培训方案业务”](#ref-ch05_training_program_operations)中），否则实施培训方案的业务费用就会增加。

<!-- English original
The size of the organization and its growth rate are critical factors that influence how training should be approached and the level of effort that makes sense to invest.<sup><a id="ref-id1344-marker"></a>[4](#ref-id1344)</sup>
-->

组织的规模及其增长率是影响如何开展培训以及投资的合理努力水平的关键因素。<sup><a id="ref-id1344-marker"></a>[4](#ref-id1344)</sup>

<!-- English original
If your organization is:

- Small and growing slowly, focus on one-to-one knowledge transfer through mentoring, shadowing, and project-based learning
- Small but growing rapidly, invest in an onboarding program
- Large and growing slowly, invest in ongoing education as a retention and career development tool
- Large and growing rapidly, invest in a full-lifecycle training program covering onboarding, ramp-up, and continuing education

> **Tip**
>
> Invest the most in training under conditions of rapid growth. Small but rapidly growing organizations benefit the most from onboarding training. Don’t forget about <a id="ref-id1345"></a>your existing workforce. Invest in ongoing education for their career development.
-->

若您的组织是：

- 规模小，增长缓慢，通过辅导、跟踪和基于项目的学习，注重一对一的知识转让
- 投资一个上岗计划投资一个快速增长的小型
- 投资持续教育，将其作为保留和职业发展的工具，规模较大，增长缓慢
- 大规模快速增长，投资一个涵盖上岗、上岗和继续教育的全生命周期培训方案

> **提示**
>
> 在快速增长的条件下，对培训的投资最多。小型但迅速发展的组织从入职培训中受益最大。也不要忘记<a id="ref-id1345"></a>你现有的劳动力。投资持续教育促进他们的职业发展。

<!-- English original
<a id="sec-14"></a>
-->

<a id="sec-14"></a>

<!-- English original
#### Identifying your target audiences and their training needs
-->

#### 明确培训对象及其需求

<!-- English original
Regardless of an <a id="ref-trn_sres_trgtaud"></a>organization’s size, building effective reliability-focused training solutions begins with clearly identifying your target audiences and their specific training needs.
-->

无论<a id="ref-trn_sres_trgtaud"></a>组织规模大小，建立有效的可靠性重点培训解决方案，首先要明确确定目标受众及其具体培训需求。

<!-- English original
Common learner <a id="ref-id1346"></a>profiles include:
-->

常见学习者<a id="ref-id1346"></a>简介包括：

<!-- English original
**Aspiring SREs (aka “newbies”)**
-->

**发泄 SRE（aka “新人”）**

<!-- English original
Students, junior engineers, or IT professionals looking to transition into SRE roles, who may be new to core SRE concepts
-->

学生，初级工程师，或 IT 专业人士，期待向 SRE 角色过渡，他们可能是新到核心 SRE 概念

<!-- English original
**Internal transfers**
-->

**内部转让**

<!-- English original
People who have been with your company for a while but are new to SRE practices
-->

曾经和你们公司在一起过一段时间的人但他们是新人 SRE

<!-- English original
**Experienced teammates**
-->

**有经验的队友**

<!-- English original
Long-time members of your SRE team looking to further build their skills to continue to grow in their careers
-->

长期担任你的 SRE 团队成员，希望进一步培养技能，继续成长于职业生涯。

<!-- English original
**Industry veterans**
-->

**工业退伍军人**

<!-- English original
Individuals with extensive SRE experience gained elsewhere, but who are new to your specific company and infrastructure
-->

SRE 在别处获得广泛经验的个人，但对于你的具体公司和基础设施来说是新人

<!-- English original
**SRE managers**
-->

**SRE 管理人员**

<!-- English original
People leaders who are partners in their teams’ development while still needing to hone their own craft
-->

身为团队发展伙伴的领袖，

<!-- English original
**Product developers**
-->

**产品开发者**

<!-- English original
Software engineers building products and services who need to keep reliability in mind while doing so
-->

软件工程师在制造产品和服务时需要铭记可靠性

<!-- English original
Once you’ve identified your audience mix, the next step is determining the skills to cultivate. As discussed in [“Hiring SREs”](#ref-ch05_hiring_sres), SREs often need a greater breadth of knowledge across various systems and technologies than product developers, but they also need depth in specific areas relevant to the services they are supporting—T-shaped expertise, as mentioned earlier.
-->

下一步是决定培养技能。正如[“雇用 SRE”](#ref-ch05_hiring_sres)所讨论的，SRE 往往需要比产品开发者在各种系统和技术中拥有更广泛的知识，但他们也需要在与他们所支持的服务相关的具体领域——如前所述——T- 成型的专门知识。

<!-- English original
Google conducted a rigorous internal research study with the primary goal of providing a comprehensive analysis of the skills and competencies required for SREs (individual contributors only) from entry to senior levels. The research focused on identifying the essential skills needed for success at different points in an SRE’s career. The methodology used to gather this data involved quantitative survey feedback combined with qualitative interviews to corroborate findings and derive additional insights. A [MaxDiff survey](https://oreil.ly/xTjYb) was specifically employed to determine the preference share for various skills.
-->

Google 进行了严格的内部研究，主要目标是全面分析 SRE（仅个人贡献者）从进入高层所需的技能和能力。研究的重点是确定在 SRE 职业生涯的不同阶段取得成功所需的基本技能。收集这一数据的方法包括定量调查反馈和定性访谈，以证实调查结果并获得更多的见解。A[最大数据数据（ maxDiff） 调查](https://oreil.ly/xTjYb)被专门用来确定各种技能的偏好份额。

<!-- English original
The research yielded valuable insights into the skills that differentiate SREs across different levels of experience, highlighting the top five skills that SREs themselves <a id="ref-id1347"></a>identified as important at each level. Core competency areas identified included technical expertise, problem solving, incident response, communication and collaboration, and adaptability and continuous learning.
-->

研究对区分以下两种技能提出了宝贵的见解：SRE 突出前五名技能 SRE 自己来<a id="ref-id1347"></a>在每个级别都被认为很重要。确定的核心能力领域包括技术专长、解决问题、事件响应、沟通与合作、适应性和持续学习。

<!-- English original
The findings clearly illustrate how the mix of skills evolves as SREs advance in their careers ([Figure 5-3](#ref-ch05_fig03)). At junior levels, the emphasis is heavily on foundational technical skills, such as troubleshooting and understanding system basics. For example, a top skill at an entry level is to “follow a logical debug chain to diagnose and mitigate failure, using multiple different tools as appropriate.” While technical depth remains crucial as SREs progress, the focus expands to include proactive problem prevention, system design contributions, and technical leadership within a team or domain. As SREs become even more senior, we observe a significant pivot toward strategic thinking, leadership, and broader influence across the organization. For example, a top skill for a very senior SRE is to “translate business needs into solutions executed across production.” This evolution highlights the transition from an individual technical contributor to a leader and influencer driving SRE’s direction and business impact.
-->

调查结果清楚地表明技能组合如何随着 SRE 其职业生涯的进步而演变（[图 5-3](#ref-ch05_fig03) ）。在初级阶段，重点主要放在基础技术技能上，如排除故障和了解系统的基本知识。例如，初级一级的顶尖技能是“遵循逻辑调试链，酌情使用多种不同工具诊断和缓解故障 ”。尽管技术深度随着 SRE 进展仍然至关重要，但重点却扩大到包括主动预防问题、系统设计贡献以及团队或领域内部的技术领导。随着 SRE 变得更加高级，我们看到战略思维、领导力和整个组织更广泛的影响力方面的一个重要支柱。以“将商业需求转化为整个生产过程的解决方案”为例，一个非常高的 SRE 高手的顶尖技能就是“将商业需求转化为实现的解决方案 ”。这一演变凸显了从单个技术贡献者向驱动 SRE 方向和商业影响的领军者及影响者的过渡。

<!-- English original
<a id="ref-ch05_fig03"></a>
![Diagram illustrating how SRE skills evolve from reactive to directional as experience increases from entry-level to senior, emphasizing a shift from tactical to strategic approaches.](assets/sre2_0503.png)
-->

<a id="ref-ch05_fig03"></a>
![图表说明 SRE 随着经验从起步阶段增长到高级阶段，技能如何从被动向方向发展，强调从战术方式向战略方式的转变。](assets/sre2_0503.png)

<!-- English original
**Figure 5-3. How SRE skills evolve with experience**
-->

**图 5-3. SRE 技能如何随经验而演变**

<!-- English original
[Table 5-2](#ref-table-0502) explains the <a id="ref-id1348"></a>experience levels in [Figure 5-3](#ref-ch05_fig03) with example activities.
-->

[表 5-2](#ref-table-0502)用实例活动来解释[图 5-3](#ref-ch05_fig03)中的<a id="ref-id1348"></a>经验水平。

<!-- English original
<a id="ref-table-0502"></a>
-->

<a id="ref-table-0502"></a>

<!-- English original
**Table 5-2. Explanation of experience levels**

| **Level** | **Example activities** |
| --- | --- |
| Reactive | Troubleshoot system failures<br> Investigate systems<br> Manage production changes<br> Participate in on-call rotations<br> Simplify complex concepts<br> Understand the software development lifecycle<br> Develop and modify code |
| Proactive | Analyze and improve system architecture<br> Identify and address problem patterns<br> Propose efficient technical solutions<br> Develop and improve technical systems<br> Manage escalated issues<br> Contribute to production standards<br> Conduct root cause analysis |
| Comprehensive | Prioritize impactful work<br> Provide production expertise<br> Communicate project plans and rationale<br> Maximize work impact<br> Design holistic system solutions<br> Develop comprehensive solutions |
| Long-term | Identify system problems<br> Develop long-term technical strategy<br> Allocate resources strategically<br> Develop problem-solving strategies<br> Balance short-term and long-term needs<br> Negotiate technical debt boundaries |
| Directional | Develop production solutions<br> Build consensus on technical solutions<br> Promote SRE best practices<br> Advise on reliability decisions<br> Lead reliability initiatives |

> **Warning**
>
> It is important to note that the empirical skills research shared in this section was completed *before* the rapid emergence of generative AI. We <a id="ref-id1349"></a>recognize that the mix of skills that SREs will require in the coming years is evolving quickly. A collaborative research study between Google and Stanford University suggests that a product management skill set will become more important across the board to enable all employees, SREs included, to reap the full potential of this paradigm-shifting technology.<sup><a id="ref-id1350-marker"></a>[5](#ref-id1350)</sup>
-->

**表 5-2. 经验水平解释**

| **职等** | **实例活动** |
| --- | --- |
| 被动响应阶段 | 故障系统故障 <br> 调查系统 <br> 管理生产变化 <br> 参与轮值 <br> 简化复杂概念 <br> 了解软件开发生命周期 <br> 开发和修改代码 |
| 主动预防阶段 | 分析和改进系统架构<br> 查明和解决问题模式<br> 提出有效的技术解决方案<br> 开发和改进技术系统<br> 管理升级的问题<br> 协助制定生产标准<br> 进行根因分析 |
| 综合 | <br>提供生产专门知识 <br> 沟通项目计划和理由 <br> 最大限度地发挥工作影响 <br> 设计整体系统解决方案 <br> 制定全面解决方案 |
| 长期 | 找出系统问题<br> 制定长期技术战略<br> 战略性分配资源<br> 制定解决问题战略<br> 平衡短期和长期需求<br> 谈判技术债务边界 |
| 方向 | 制定生产解决方案 <br> 就技术解决方案达成共识 <br> 推广 SRE 最佳做法 <br> 就可靠性决定提供咨询意见 <br> 牵头的可靠性举措 |

> **警告**
>
> 必须指出，本节分享的经验性技能研究已经完成*之前的* 基因学的迅速出现 AI。我们<a id="ref-id1349"></a>认识到 SRE 在未来几年中所需的各种技能正在迅速演变。Google 与斯坦福大学的一项合作研究显示，产品管理技能集将变得更加重要，使包括 SRE 在内的所有员工能够充分挖掘这种范式转换技术的潜力。<sup><a id="ref-id1350-marker"></a>[5](#ref-id1350)</sup>

<!-- English original
<a id="sec-15"></a>
-->

<a id="sec-15"></a>

<!-- English original
#### Types of SRE training
-->

#### SRE 培训的类型

<!-- English original
Building on the <a id="ref-trn_sres_aprch"></a>identification of target audiences and their distinct learning needs, this section explores a variety of approaches we’ve found to be useful in [training SREs](https://sre.google/resources/practices-and-processes/training-site-reliability-engineers). We’ll cover informal methods such as mentoring, documentation, and learning through experience, which are expected to be useful to organizations small and large. We’ll also examine the critical role of team-specific training and project-based learning in providing the necessary hands-on experience and context for new and growing SREs. We’ll then take a deep dive into more formal, scaled offerings more applicable to larger enterprises, like the dedicated SRE education programs and internal classes that we’ve developed at Google. The goal is to provide a comprehensive overview of the tools and strategies organizations of all sizes can employ to cultivate confident and effective SREs and reliability-aware developers.

> **Note**
>
> While we concentrate here on the reliability-focused training needs of SREs, it is important to recognize that reliability is not just SRE’s concern but something the entire organization should care about. SRE principles and practices are valuable beyond dedicated SRE teams. Providing relevant training on reliability principles for non-SRE developers can help them build more reliable software and avoid common outage patterns.
-->

以<a id="ref-trn_sres_aprch"></a>确定目标受众及其独特的学习需求为基础，本节探讨我们发现[培训 SRE](https://sre.google/resources/practices-and-processes/training-site-reliability-engineers)有用的各种方法。我们将讨论诸如辅导、文献和通过经验学习等非正式方法，这些方法可望对大团队织有用。我们还将审查针对具体团队的培训和基于项目的学习在为新的和不断增长提供必要的实践经验和背景方面的关键作用 SRE。更适合大型企业，如 SRE 专注的教育方案和我们 Google 开发的内部课程。目标是全面概述各种规模的组织可以用来培养自信和有效 SRE 和了解可靠性的开发者的工具和战略。

> **注意**
>
> 虽然我们在这里集中关注 SRE 的可靠性培训需求，但重要的是认识到可靠性不仅仅是 SRE 的担忧，而是整个组织应该关心的事情。SRE 原则与做法的价值超越了专注的 SRE 团队。为非 SRE 开发者提供可靠性原则的相关培训，可以帮助他们建立更可靠的软件，并避免常见的服务中断模式。

<!-- English original
At Google, we have established a small full-time team that scales through dozens of volunteers from across the SRE organization to deliver a full-lifecycle training program: from onboarding to on-call ramp-up to ongoing skill development. However, we recognize that a small team cannot cover everything, especially the deep and broad technical knowledge required to support a wide range of services running in production. Therefore, our formal learning programs are enhanced by various grassroots initiatives across the organization. Let’s look at the spectrum of programming you might want to consider.
-->

Google，我们建立了一个小型全职团队，通过来自 SRE 个组织的数十名志愿者规模化，以提供全生命周期的培训方案：从上岗到值班升级到持续的技能发展。然而，我们认识到，一个小团队不能涵盖一切，特别是支持生产中广泛服务所需的深厚和广泛的技术知识。因此，整个组织的各种基层倡议加强了我们的正规学习方案。让我们看看您可能想要考虑的节目范围。

<!-- English original
<a id="sec-16"></a>
-->

<a id="sec-16"></a>

<!-- English original
##### Informal learning methods
-->

##### 非正式学习方法

<!-- English original
Ad hoc, self-paced, or<a id="ref-infrmllrnmthds"></a> one-on-one learning approaches are a good place to start for small organizations. For larger organizations, given the breadth and variety of things an SRE might need to learn, scaling—through grassroots efforts bootstrapped by individual SREs or SRE teams—is also important. Informal learning methods complement structured training programs by enabling SREs to acquire knowledge and skills through daily work, peer interaction, and specific activities that occur outside of formal classroom settings. Informal approaches can also dive deeper than centrally run programs can. Informal, team-based learning is vital for ongoing development and staying current in dynamic production environments. At Google, we accomplish this through several different methods:

- *Mentoring* programs <a id="ref-id1351"></a>provide valuable one-on-one support that can help new SREs settle into an organization. Mentors offer guidance and answer questions, which helps new SREs build confidence in their learning. Variations like *N* + 1 mentoring (referencing the reliability concept), where the mentor is from another team, can widen the support network. Peer knowledge exchange and career cohorts lessen feelings of isolation and imposter syndrome.
- *Shadowing* experienced <a id="ref-id1352"></a>SREs, particularly during on-call shifts, provides practical exposure to real-world incidents and troubleshooting, which is difficult to replicate in hypothetical exercises. A variation involves the experienced SRE reverse shadowing the new SRE as they prepare to go fully on-call themselves. Although SREs are rarely alone in their production work, new SREs may still feel isolated. Shadowing and reverse shadowing offer a psychological safety net, building their confidence while reinforcing that they are part of a team.
- *Learning from simulations* is an <a id="ref-id1353"></a>effective way to enhance on-call skills. While real incidents offer crucial experience essential for practical learning, controlled failure exercises such as the “Wheel of Misfortune”<sup><a id="ref-id1354-marker"></a>[6](#ref-id1354)</sup> provide a safer space to develop troubleshooting skills. These simulations allow both new and experienced SREs to discover new methodologies and tools. Generative AI tools, in particular, are showing incredible promise in speeding up delivery of both technical and sociotechnical simulations.
- *Reverse engineering* involves <a id="ref-id1355"></a>using debugging and monitoring tools to understand how systems work from their fundamentals. By dissecting existing systems, SREs cultivate the critical-thinking, troubleshooting, and improvisational skills that are vital when working with complex production environments. This grows an SRE’s “first principles” debugging superpowers, enabling them to troubleshoot and mitigate issues even with limited system-specific knowledge.
- *Reviewing postmortems* individually <a id="ref-id1356"></a>and in groups is crucial for SREs to learn from past incidents, better understand system weaknesses, and prioritize reliability efforts. Familiarity with past mitigation and resolution strategies also enables faster resolution of future outages. For more information, see [Chapter 11](11-Learning-from-Incidents.md#ref-ch11).
-->

临时的，自定节奏的，或<a id="ref-infrmllrnmthds"></a> 单对一的学习方法，是团队织开始的好地方。对于规模较大的组织来说，鉴于 SRE 可能需要学习的事物的广度和种类，通过由个人 SRE 或 SRE 团队组成的基层努力扩大规模也很重要。非正式学习方法通过使 SRE 能够通过日常工作、同行互动和在正式课堂环境之外开展的具体活动获得知识和技能，来补充结构化的培训方案。非正式方法也可以潜入比中央运行程序更深的深度。非正式的，基于团队的学习对于持续的发展和保持动态的时态至关重要生产环境。Google 我们通过几种不同的方法来完成这个任务：

- *辅导* 程序<a id="ref-id1351"></a>提供宝贵的一对一支持，可以帮助新的 SRE 定居到一个组织。导师们提供指导和回答问题，这帮助新 SRE 建立对其学习的信心。变体如*N*+1 导师（参考可靠性概念），导师来自另一支队伍，可以扩大支持网络。同行知识交流和职业群体减轻了孤立感和冒牌综合症。
- *阴影* 经验 <a id="ref-id1352"></a> SRE ，特别是在值班 转会期间，提供了实际接触现实世界事件和排除故障的机会，这在假设练习中很难复制。一个变化涉及经验丰富的 SRE 在准备完全去值班自己时反向影射新 SRE。虽然 SRE 在他们的制作工作中很少单独出现，但新 SRE 仍然可能感到孤立。影子和反向影子提供了心理安全感网，在增强他们的信心的同时，强化他们是一个团队的一部分。
- *从模拟学习*是提高值班技能的<a id="ref-id1353"></a>有效方法。虽然实际事件提供了实际学习所必不可少的关键经验，但诸如“灾难之水”等控制性失败练习<sup><a id="ref-id1354-marker"></a>[6](#ref-id1354)</sup> 却为发展排除故障的技能提供了更安全的空间。这些模拟可以使新颖和有经验的 SRE 都发现新方法和工具。特别是基因 AI 工具在加速技术和社会技术模拟的交付方面表现出令人难以置信的希望。
- *反向工程* 涉及<a id="ref-id1355"></a>使用调试和监控工具，从基本原理来理解系统是如何运作的。通过解析现有系统，SRE 培养了在与复杂体合作时至关重要的批判思维，排除故障，以及即兴发挥的技能生产环境。这使得 SRE 的“第一原则”调试超级大国，使它们能够排除麻烦和减轻问题，即使系统知识有限。
- *审阅 事后复盘* 单独<a id="ref-id1356"></a>和分组对于 SRE 学习过去的事件，更好地理解系统弱点，并优先进行可靠性工作至关重要。熟悉过去的缓解和解决战略也能够更快地解决未来的问题服务中断。更多信息见[第 11 章](11-learning-from-incidents.md#ref-ch11)。

<!-- English original
Beyond training SREs, it is useful to upskill the product developers to promote a reliability culture throughout the organization. At Google, we have the Mission Control program, a rotational program designed to immerse software developers in SRE. This hands-on exposure gives them practical experience running systems in production and helps them gain a deeper appreciation for reliability and scalability principles. It also helps foster a stronger culture of reliability throughout their teams, as <a id="ref-id1357"></a>participants organically share what they have learned upon their return.
-->

除了培训 SRE，提高产品开发者的技能，在整个组织中推广可靠性文化是有用的。at Google，我们有任务控制程序，一个旋转程序，旨在浸泡软件开发者在 SRE。这种实际接触使它们在生产中获得了操作系统的实际经验，并帮助他们更深入地了解可靠性和可扩展性原则。这有助于在团队中培养更强大的可靠性文化，因为<a id="ref-id1357"></a>参与者在返回时有机地分享了他们学到的知识。

<!-- English original
<a id="sec-17"></a>
-->

<a id="sec-17"></a>

<!-- English original
##### Team and service-specific training
-->

##### 针对团队和服务的培训

<!-- English original
Team-specific or last-mile training <a id="ref-tms_spcftrn"></a><a id="ref-trnng_tmspc"></a><a id="ref-lstmletrn"></a>provides the deep, system-specific expertise necessary for supporting an SRE team’s services. Although SREs don’t need to know every detail about every system, they should have sufficient knowledge to effectively investigate and uncover necessary information about the services they support. At Google, SRE teams themselves develop and deliver this training, which covers infrastructure and service details pertinent to their responsibilities. SREs can also benefit from training developed by software developers.
-->

团队特异性或最后一英里训练<a id="ref-tms_spcftrn"></a><a id="ref-trnng_tmspc"></a><a id="ref-lstmletrn"></a>提供支持某 SRE 团队服务所需的深层，系统特异性专门知识。SRE 不需要了解每个系统的所有细节，但他们应该有足够的知识来有效调查和发现他们所支持的服务的必要信息。Google，SRE 团队自己制定并提供这一培训，涵盖与职责相关的基础设施和服务细节。SRE 还可以受益于软件开发者开发的培训。

<!-- English original
Debugging production <a id="ref-id1358"></a>is often like traversing a vast, undiscovered graph. You can’t hold the entire structure in your mind, but the more knowledge you have in memory and the more pointers to the right documentation, the faster you can follow the path to understanding the system’s behavior.
-->

调试制作<a id="ref-id1358"></a> 经常像翻转一个庞大的，未被发现的图表。无法将整个结构控制在你的脑海里，但记忆中的知识越多，正确的文档就越能被指向，

<!-- English original
The on-call learning checklist<a id="ref-id1359"></a> is a key tool for structuring team-specific training. This is an organized list of technologies, systems, and concepts that a new SRE must learn before joining the on-call rotation. This approach guides learning and aids in building a mental model of the team’s supported services. Furthermore, it makes it easy for mentors and managers to track a new SRE’s progress.
-->

值班学习核对表<a id="ref-id1359"></a>是构建团队特定培训的关键工具。这是一个有组织的技术，系统和概念清单，一个新 SRE 在加入轮值之前必须学习。这种方法指导学习和帮助建立团队辅助服务的精神模式。也让导师和管理人员容易追踪新进展 SRE。

<!-- English original
Documentation is a <a id="ref-id1360"></a>valuable asset for SRE because it is challenging to retain extensive knowledge in memory. Actively using and contributing to documentation reinforces learning, builds reputation, and develops essential writing and communication skills. Onboarding documentation is particularly crucial for new SREs, and it is important that this documentation remains accurate. Because new team members offer a fresh perspective, they are uniquely positioned to identify and update outdated onboarding documentation. Pairing them with an experienced SRE for expert verification can help ensure accuracy. Documentation is one of the lowest-overhead ways for small organizations to train their SREs.
-->

文献是<a id="ref-id1360"></a>对 SRE 的宝贵资产，因为要保留广泛的记忆知识，这是很困难的。积极使用和帮助编写文件，加强学习，树立声誉，发展基本的写作和交流技能。登机文件对新的 SRE 特别重要，而且重要的是，这种文件必须保持准确。由于新的团队成员提供了新的视角，他们具有独特的地位，可以识别和更新过时的登机文件。与经验丰富的 SRE 对等专家核查，有助于确保准确性。文献是小型组织训练其 SRE 最小的治理方式之一。

<!-- English original
Whiteboard talks <a id="ref-id1361"></a>are a valuable and low-toil “teach to learn” opportunity that reinforces a new SRE’s understanding of the team’s systems. The new SRE draws the system’s architecture for the rest of the team, explaining its structure, the purpose of each component, and the critical flows through the system. This should not be used as a test, but rather as a forcing function for them to learn about the system. These sessions also help other team members stay up-to-date on any recent changes to the state of production.
-->

白板会谈<a id="ref-id1361"></a>是一个宝贵且低调的琐务"学习的教学"机会，它强化了新 SRE 对团队系统的理解。新 SRE 为团队的其余部分绘制了系统架构，解释了其结构，每个组件的目的，以及关键流经系统。这不应用作一种测试，而应作为迫使他们了解该系统的功能。这些会议还帮助其他团队成员了解生产状况最近的任何变化。

<!-- English original
Facilitating regular <a id="ref-id1362"></a>knowledge-sharing sessions, such as biweekly tech talks, is also relatively straightforward and highly useful for continuous learning. Given that SREs often work across diverse projects and systems, these sessions help prevent knowledge silos and promote the growth of shared understanding within the team. Team members can present on technical topics, specific systems, or recent learnings, which reinforces their own understanding and benefits the broader audience by ensuring that the team’s collective knowledge remains current. Similarly, design reviews offer an opportunity to learn about upcoming changes to system architecture and practice system design skills while providing a forum to drive better decisions. Junior SREs can learn from their more experienced colleagues <a id="ref-id1363"></a><a id="ref-id1364"></a><a id="ref-id1365"></a>and the team’s combined expertise to develop more robust solutions.
-->

促进定期<a id="ref-id1362"></a>知识共享会议，如双周技术会谈，对于持续学习来说，也相对直截了当，非常有用。鉴于 SRE 经常跨不同的项目和系统工作，这些课程有助于防止知识仓，并促进团队内部共同理解的增长。团队成员可以介绍技术专题、具体系统或最近学习，通过确保团队的集体知识保持现有，加强自己的了解，使更多的受众受益。同样，设计审查也提供了机会，了解即将对系统架构和做法系统设计技能作出的改变，同时提供一个论坛，推动作出更好的决定。Junior SRE 可以学习他们经验较丰富的同事<a id="ref-id1363"></a><a id="ref-id1364"></a><a id="ref-id1365"></a>，以及团队的综合专业知识，以开发更强的解决方案。

<!-- English original
<a id="sec-18"></a>
-->

<a id="sec-18"></a>

<!-- English original
##### Project-based learning initiatives
-->

##### 基于项目的学习计划

<!-- English original
Project-based learning, particularly <a id="ref-prjtbsd"></a><a id="ref-trnng_projbsd"></a>through the assignment of starter projects<a id="ref-strtrproj_nwtmmem"></a> to new team members, is an important element in the SRE learning journey. The primary aim of starter projects is to cement knowledge through practical application.
-->

基于项目的学习，尤其是<a id="ref-prjtbsd"></a><a id="ref-trnng_projbsd"></a>通过向新的团队成员分配启动项目<a id="ref-strtrproj_nwtmmem"></a>，是 SRE 学习旅程中的一个重要因素。启动项目的主要目的是通过实际应用巩固知识。

<!-- English original
A key aspect of this approach is identifying and assigning the right projects to new team members, prioritizing those that are valuable learning opportunities. It’s essential to avoid the “sink or swim” approach (assigning overly complex starter projects) and the antipattern of assigning only toil work to new hires. Instead, carve out meaningful but achievable project work. This better aligns with SRE’s mission to drive reliability through proactive work, and with how adults learn—by doing.
-->

这种办法的一个关键方面是确定并向新的团队成员分配正确的项目，优先考虑那些宝贵的学习机会。避免“沉没或游泳”（将过于复杂的启动项目分配给新员工）和只分配琐务工作的做法至关重要。相反，应制定有意义但可实现的项目工作。更符合 SRE 通过主动工作推动可靠性的使命，也符合成年人如何学习，

<!-- English original
Project work gives new team members a greater sense of purpose and productivity, keeping them motivated and accelerating their onboarding. It allows them to split time between structured learning (like checklists) and practical application, providing a balance that some individuals may prefer over just going through training materials. Working on a project can also help foster a sense of ownership over some part of the system, which can significantly aid a new team member’s learning and help build trust among their colleagues.
-->

项目工作使新的团队成员具有更大的目的感和生产力，保持他们的动力并加快他们的上岗速度。这使得他们可以把时间分给有条理的学习（如核对表）和实际应用，从而提供平衡，使某些个人可能更喜欢仅仅通过培训材料。开展一个项目还有助于培养对系统某些部分的主人翁意识，这可大大帮助一名新的团队成员学习，并帮助在同事之间建立信任。

<!-- English original
An effective starter project should be:

- Useful to the team and/or the business
- Self-contained
- Achievable within a reasonable time frame
- Not especially time-sensitive
- Important to the team
- Not in the critical path for the service or project
-->

有效的启动项目应当：

- 对团队和/或企业有用
- 自足无缺
- 在合理时限内可实现
- 不太时间感应
- 对团队很重要
- 服务或项目的关键路径中未出现

<!-- English original
When assigning a starter project, consider the new team member’s background and the team’s context. A project with team relevance can give them a tour through the important systems and facilitate their onboarding. Choosing a project that aligns with their prior experience can boost their motivation, confidence, and initial productivity, particularly if other onboarding aspects tend to be more tedious. If you can find a project at the intersection of these two dimensions, you have a winner!
-->

在指定启动项目时，考虑新队员的背景和团队的背景。一个与团队相关的项目可以让他们通过重要的系统进行巡演，并便利他们登船。选择一个符合他们以往经验的项目可以提高他们的动力、信心和初步生产力，特别是如果其他入职方面往往更乏味的话。如果你能在这两个维度的交汇处找到一个项目，你就会有一个胜利者！

<!-- English original
The goal of a starter project <a id="ref-id1366"></a>is for the new hire to learn, so include extra buffer time to account for learning curve variability. The project should be self-contained to avoid dependencies that could lead to roadblocks, especially for new team members who may find it more difficult to navigate technical and organizational obstacles.
-->

启动项目<a id="ref-id1366"></a>的目标是让新聘人员学习，因此包括额外的缓冲时间来核算学习曲线的变异性。该项目应自成一体，以避免可能导致路障的依赖性，特别是对于新的团队成员而言，他们可能发现要克服技术和组织障碍更为困难。

<!-- English original
Newer SREs benefit from extra guidance on projects, so having a designated mentor can be particularly helpful. Experienced SREs can support the development of their less experienced teammates by delegating small or less time-sensitive tasks from their own projects. This approach offers reciprocal benefits: newer team members gain valuable learning opportunities and can take ownership of a small project area with minimal time pressure, while mentors can cultivate their leadership skills. When the project is complete, give the new team member the opportunity to share knowledge with the rest of the team so that everyone has an opportunity to learn something.
-->

Newer SRE 得益于项目的额外指导，因此拥有指定的导师可以特别有帮助。SRE 经验丰富的可以支持他们经验较少的队友的发展，方法是将小或小的时间敏感的任务从他们自己的项目中下放出去。这种做法提供了互惠的好处：较新的团队成员获得宝贵的学习机会，能够在时间压力最小的情况下掌握一个小项目领域的自主权，而导师则可以培养他们的领导技能。项目完成后，给予新队员与团队其他成员分享知识的机会，让每个人都有机会学习一些东西。

<!-- English original
Project-based learning is also a practical and low-overhead avenue for continuous learning. Even experienced team members often encounter projects that necessitate research to explore new tools or gain a more thorough understanding of existing systems. This process helps develop subject matter expertise, which can then be shared to further cultivate knowledge across<a id="ref-id1367"></a><a id="ref-id1368"></a> the team.
-->

基于项目的学习也是持续学习的一个实用和低水平的渠道。即使有经验的团队成员也经常遇到一些项目，需要进行研究，以探索新的工具或更透彻地了解现有的系统。这一过程有助于开发主题专门知识，然后可以分享，在整个团队中进一步培养知识<a id="ref-id1367"></a><a id="ref-id1368"></a>。

<!-- English original
<a id="ref-ch05_formal_training_programs"></a>
-->

<a id="ref-ch05_formal_training_programs"></a>

<!-- English original
<a id="sec-19"></a>
-->

<a id="sec-19"></a>

<!-- English original
##### Formal training programs
-->

##### 正式培训计划

<!-- English original
Formal training <a id="ref-frmltrnprog_sreedu"></a><a id="ref-sreedu_csstd"></a>programs offer a structured approach for organizations to impart the necessary skills and knowledge to their Site Reliability Engineers. These programs can range in scope and sophistication. We’ve found that it’s useful to tailor the approach to the size and maturity of the organization. What follows is a detailed case study of the SRE EDU program at Google, to give you a sense of what’s possible at the higher end of the spectrum of training effort. Smaller organizations will likely find these approaches to be more aspirational, while we expect larger organizations will more likely be in a position to undertake similar programs or elements of these programs.
-->

<a id="ref-frmltrnprog_sreedu"></a><a id="ref-sreedu_csstd"></a> 方案为各组织传授必要的技能和知识提供了一种结构化方法站点可靠性工程师。这些方案的范围和复杂性可以有所扩大。我们发现，根据组织的规模和成熟程度调整做法是有益的。以下详细介绍 Google 的 SRE EDU 计划，以让大家了解在培训工作的较高端可能发生的事情。较小的组织可能发现这些办法更具有愿望，而我们期望较大的组织更有可能实施类似的方案或这些方案的组成部分。

<!-- English original
<a id="sec-20"></a>
-->

<a id="sec-20"></a>

<!-- English original
##### Orientation
-->

##### 入职培训

<!-- English original
When we founded the SRE EDU team at Google, we started with Noogler (aka new hire) Orientation for SREs. Why? The onboarding process is critical to effectively bootstrapping new SREs into an organization and is key to perpetuating a healthy organizational culture. Our SRE EDU Orientation provides new SREs with a baseline understanding of the SRE culture, philosophy, and ways of working. The program is instructor-led and focused on building confidence rather than making our new SREs drink from the fire hose of technical information about production.
-->

当我们建立 SREEDU 团队在 Google，我们从 Noogler（新聘）开始 SRE。为什么？入职进程对于将新 SRE 有效拖入一个组织至关重要，是延续一个健康的组织文化的关键。我们 SRE EDU 的方向为新的 SRE 提供了对 SRE 文化、哲学和工作方式的基线理解。节目由教员主导，专注于建立信任，而不是让我们的新 SRE 从生产技术信息的消防管中饮用。

<!-- English original
Often, enthusiastic volunteer instructors want to go deep in an area where they have technical expertise. “Nooglers need a course on $foo!” they say. Avoid the temptation to pack everything into orientation, especially in a lecture format where retention is more difficult to achieve. We use a two-pronged litmus test to determine if something should be added to orientation:

1. Is this something that a two-week-old new hire needs to know?
2. If yes, is this topic more important than at least one item we are already teaching? (In other words, what do we need to drop to make room, since time is finite in our one-week orientation?)
-->

热情的志愿教员往往希望深入到他们具有技术专长的领域。博客们说，避免把一切内容都包成定向的诱惑，特别是避免在留校工作较难实现的讲座形式中。我们用双管齐下的试金石来决定方向是否应该增加一些内容：

1. 两周前的新雇员需要知道吗？
2. 如果有，这个话题是否比我们至少已经教过的项目更重要？ （换句话说，我们需要做什么才能腾出空间，因为时间在我们一周的定向中是有限的？ ）

<!-- English original
It’s important to recognize that [professionals learn best by *doing*](https://oreil.ly/UyhHd), so the centerpiece of Google’s SRE EDU Orientation is a series of hands-on breakage scenarios with just enough foundational material delivered by lecture to tackle the practical exercises.
-->

需要认识到[专业学习最好*进行中*](https://oreil.ly/UyhHd)，因此 Google 的 SRE EDU 定向的核心是一系列手动断裂情景，其中仅包含通过讲座提供的足以解决实际练习的基础材料。

<!-- English original
<a id="sec-21"></a>
-->

<a id="sec-21"></a>

<!-- English original
##### Breakage scenarios
-->

##### 故障场景

<!-- English original
The SRE EDU Orientation breakage scenarios utilize a dedicated training environment built by SRE volunteers. The breakage service was built from the ground up as a real, scalable Google production service that a new hire might encounter on their own team. It incorporates many elements you would find in a typical production system, including frontends and backends distributed over multiple clusters, load generators to simulate activity, a storage component with features such as quotas and redundancy distributed across multiple datacenters and regions, a user-facing frontend, monitoring, code, network components, and a pager queue with an on-call rotation.
-->

SRE EDU 定向断裂方案利用 SRE 志愿人员建立的专门培训环境。破碎服务从地面上建立为一个真实，可扩展 Google 生产服务，新雇人可能遇到他们自己的团队。它包含了许多您在典型生产系统中发现的元素，包括分布在多个集群的前端和后端，加载生成器模拟活动，存储组件，其特性如分布在多个数据中心和区域的配额和冗余，一个用户化的前端，监控，代码，网络组件，以及一个带有轮值的寻呼器队列。

<!-- English original
The breakage service runs on real Google production systems but is set up such that multiple complete instances, or stacks, exist. This allows orientation participants to have full ownership over their assigned stacks, enabling them to perform actions like bringing down jobs or manipulating the service without affecting other participants or other Google production jobs. The service is deliberately engineered with weaknesses to simulate plausible outages and provide opportunities for troubleshooting. The SRE EDU core team or our volunteer instructors can initiate a breakage on demand. Students then work in groups of three to triage, mitigate, and resolve the “outage.”
-->

断裂服务运行于真实的 Google 生产系统，但设置时存在多个完整的实例，或堆栈。这使得定向参与者能够完全拥有分配给他们的堆栈，使他们能够在不影响其他参与者或其他 Google 生产工作的情况下，开展诸如降职或操纵服务等行动。服务被刻意设计出弱点来模拟似似 服务中断 ，并提供排除故障的机会。SRE EDU 核心团队或我们的志愿教官可以根据要求发起中断。学生们然后分成三组进行分解、减轻和解决“服务中断 ”。

<!-- English original
The primary purpose of the breakage scenarios is to provide hands-on experience with real production systems *before* a new SRE goes on-call. While reading documentation or postmortem reports and disaster role-playing can help, the experience gained from experimenting under realistic conditions is helpful for building confidence. These breakage scenarios are crucial for developing reflexive responses using company tooling and monitoring to respond to a developing outage. Proactively learning about systems and troubleshooting in a controlled environment is far preferable to doing so under pressure during a real incident.
-->

断裂假想的主要目的是提供实际生产系统的亲身体验*之前的* 新 SRE 去值班。虽然阅读文献或事后复盘报告和灾难角色扮演可以有所帮助，但从现实条件下的实验中获取的经验有助于建立信任。这些断裂情景对于利用公司工具和监控来应对一个发展中的服务中断制定反射反应方案至关重要。主动了解在受控制环境中的系统和故障排除远比在实际事件中在压力下这样做要好。

<!-- English original
The SRE EDU curriculum is designed such that short classes covering specific topics are followed by a related breakage exercise. During these exercises, students typically work in small groups. They receive a page after the instructor flips a bit to “break” the system. Students then practice working with the tools used during an outage and follow the organization’s incident management procedures, such as Triage, Mitigate, and Resolve.
-->

SRE EDU 课程设计中，涵盖具体主题的短课后，会进行相关的断课练习。在这些练习期间，学生通常分成团队工作。教师翻翻了几页，“打破”系统，然后就得到一页。学生们随后练习使用一个服务中断期间使用的工具，并遵循组织事件管理的程序，如 Triage、Mitigate 和 Resolution。

<!-- English original
The teaching style for these hands-on activities evolves as the students gain confidence. Initially, the instructor might “drive” the entire exercise, asking for input from the participants, to demonstrate the process. As students progress, the instructor transitions to a coach role—getting students started and providing guidance—and finally to a “guide on the side,” offering less direct interaction and primarily answering questions as participants reason about the breakage.
-->

这些实践活动的教学风格随着学生信心的增强而演变。最初，教员可以“驱动”整个练习，请参加者提供投入，以展示这一过程。随着学生的进步，教员们向教练角色过渡——开始培养学生并提供指导——最后向“侧面指南”，提供较少的直接互动，主要回答与会者对中断问题的解释。

<!-- English original
Participating in breakage scenarios helps new SREs develop foundational technical skills, including troubleshooting and debugging, and gain a deeper understanding of systems. Specifically, they learn how to troubleshoot, mitigate, and resolve issues by examining logs, metrics, and other evidence. They also gain experience using the company’s tooling and monitoring systems.
-->

参与破解假想有助于新的 SRE 发展基础技术技能，包括排除故障和调试，并获得对系统的更深的理解。具体来说，他们通过审查日志、衡量标准和其他证据，学习如何排除、减轻和解决问题。他们还利用公司的工具和监控系统获得经验。

<!-- English original
Beyond technical skills, these exercises help prepare SREs for the stress of on-call duties, teaching them to “keep their cool” and manage their stress levels. The overall story woven into the training, including the breakage scenarios, is that things break, often in interesting and novel ways, and the goal is to learn strategies to combat these failures. Resolving deliberate breakages helps students better understand the reasoning behind the curriculum.
-->

除了技术技能外，这些练习还有助于 SRE 为值班义务的压力做好准备，教导他们“保持冷静”并管理压力水平。整个故事都编织在训练中，包括破解情节，是事物的破裂，往往以有趣和新颖的方式，目标是学习对抗这些失败的战略。解决蓄意断裂有助于学生更好地了解课程背后的推理。

<!-- English original
The breakage scenarios are an example of applying SRE principles to the training program itself. Learning from failures is a primary principle of SRE, and these exercises provide a controlled environment to practice incident response and root cause analysis. They also encourage collaboration among learners, as students typically work in groups.
-->

断裂假想是将 SRE 原则应用到培训方案本身的一个实例。从失败中学习是 SRE 的首要原则，这些练习为实践事件响应和根因分析提供了可控环境。它们还鼓励学生之间合作，因为学生通常在团队中工作。

<!-- English original
These hands-on exercises are similar in concept to other forms of disaster role-playing used within SRE teams, such as “Wheel of Misfortune” or “Walk the Plank” exercises, which are also used to hone emergency mitigation and system debugging skills. Successful disaster role-playing, like the breakage scenarios, ensures everyone learns something and inspires teammates.
-->

这些亲身练习在概念上类似于 SRE 团队内部使用的其他形式的灾害角色扮演，如"灾难之水"或"漫游浮游"练习，这些练习也用于处理紧急缓解和系统调试技能。成功的灾难角色扮演，如破解情节，确保每个人都能学到一些东西，并激励队友。

<!-- English original
<a id="sec-22"></a>
-->

<a id="sec-22"></a>

<!-- English original
##### On-call curriculum
-->

##### 值班培训课程

<!-- English original
Within the structured learning and training programs for SREs is Google’s SRE EDU Going On-Call curriculum. This series of classes is a critical component for preparing engineers for one of their most daunting responsibilities, and it’s designed as a direct follow-up to the foundational SRE EDU Orientation. Its primary objective is to equip engineers, particularly those who will be holding the pager, with the necessary knowledge and confidence to effectively handle on-call duties for a service. The curriculum is deliberately service-agnostic, ensuring that it is broadly applicable across the diverse services managed by different SRE teams. The detailed technical knowledge, processes, playbooks, etc. that are specific to an individual service are deliberately out of scope for the SRE EDU team. In an organization the size of Google, it would be impossible for a centralized training team to maintain the service-specific training discussed earlier in this chapter. Instead, the core EDU team provides general advice and support for delivering this kind of training, but it’s up to individual SRE teams to develop and execute it.
-->

课程 SRE 的结构性学习和培训方案是 Google SREEDU 走向值班。这一系列课程是帮助工程师准备承担最艰巨的责任之一的关键组成部分，它的设计是作为基础 SRE EDU 方向的直接后续。其主要目的是让工程师，特别是那些将持有传呼机的工程师具备必要的知识和信心，以便有效履行值班服务职责。课程是有意的，服务不可知的，确保它广泛适用于不同团队管理的不同服务 SRE。个人服务所特有的详细技术知识，流程，游戏本等，被故意超出 SREEDU 团队的范围。在规模达到 Google 的组织中，集中式培训团队不可能维持本章前面讨论的针对具体服务的培训。相反，核心 EDU 团队为提供这种培训提供一般建议和支持，但应由个人 SRE 团队来制定并执行。

<!-- English original
While SRE EDU Orientation is delivered as an instructor-led experience, the SRE EDU Going On-Call curriculum is deliberately a self-paced offering. This provides flexibility for learners while managing the operational overhead on the core EDU team. Later, we’ll dive deeper into important considerations for training program operations that influence decisions like these.
-->

SRE EDU 定向是作为教员引导的经验来进行，而 SRE EDU 走向值班 课程则是故意的自定进度的提供。这为学习者提供了灵活性，同时管理核心团队的运行管理费 EDU。训练计划会影响这些决策。

<!-- English original
While not a strict technical block, completing the on-call curriculum is highly encouraged for individuals, both SREs and developers, slated to go on-call. To ensure SRE Nooglers receive this essential preparation, they are automatically enrolled in the three-class program, typically one to two months after joining the team.
-->

虽然不是严格的技术障碍，但对于个人，无论是 SRE 还是开发者，都非常鼓励完成值班课程，预定值班。为确保 SRE 诺格勒人获得这一基本准备，他们自动进入三等课程，一般是在加入团队后一至两个月。

<!-- English original
The classes are:

- On-Call Basics (about the stages in handling a smaller outage)
- Incident Management at Google (IMAG) and Declaring an Incident
- On-Call Escalations (about the steps in handling outages where escalation is needed for whatever reason)
-->

课程如下：

- 值班 基本情况（关于处理较小的服务中断的阶段）
- 事件管理 at Google （IMAG） 和宣布事件
- 值班 升级（关于处理步骤服务中断，无论出于何种原因都需要升级）

<!-- English original
The goal of this curriculum is to give new SREs a mental map of where they are in the stages of an outage and to bolster their confidence in their ability to go on-call <a id="ref-id1369"></a><a id="ref-id1370"></a>for a service.
-->

本课程的目标是给新 SRE 一张他们处于服务中断阶段的心理地图，并增强他们对他们去值班<a id="ref-id1369"></a><a id="ref-id1370"></a>服务的能力的信心。

<!-- English original
<a id="sec-23"></a>
-->

<a id="sec-23"></a>

<!-- English original
##### Continuous education
-->

##### 持续教育

<!-- English original
Continuous education <a id="ref-id1371"></a><a id="ref-id1372"></a>is also important for SREs. While initial training programs like SRE EDU Orientation focus on building confidence, ongoing learning is more about keeping engineers up-to-date with specific techniques, tools, and system changes. Even large organizations have finite resources to bring to bear to train their SREs. Because of this, the SRE EDU team focuses on providing a scalable platform for continuing education, which we call the Annual Week of Education (AWE). AWE is a virtual learning event focused on reliability topics. It leverages content created and delivered by Googlers with expertise in a given topic. The SRE EDU team puts out a call for talks and is responsible for selecting the program, marketing the event to SRE and the broader developer community, and running the show.
-->

持续教育<a id="ref-id1371"></a><a id="ref-id1372"></a>对于 SRE 也很重要。虽然像 SREEDU 这样的初始培训方案注重建立信任，但不断学习更多是让工程师掌握最新的具体技术、工具和系统变化。连大型组织都有有限的资源来训练它们 SRE。由于这个原因，SREEDU 团队专注于为继续教育提供一个可扩展的平台，我们称之为"年度教育周"（AWE）。AWE 是一个注重可靠性主题的虚拟学习活动。它利用了谷歌公司在特定专题方面拥有专门知识而创造和交付的内容。SRE EDU 团队发出谈话呼吁，负责选择节目，将活动营销到 SRE 和更广泛的开发者社区，并主持节目。

<!-- English original
Because participants and instructors are globally distributed, AWE classes are taught almost around the clock throughout the week. Classes can be attended live, either locally or remotely, and are recorded to allow people in nonoverlapping time zones or those who missed a session to access the content later. These recordings are turned into self-paced training that people can then access throughout the year.
-->

由于参与者和教员分布在全球各地，AWE 整个星期几乎全天 24 小时上课。课程可以在当地或远程现场进行，并进行记录，以便不重叠时区的人或错过会议的人以后可以访问内容。这些录音被转化为自定进度的训练，人们然后可以全年都能够使用。

<!-- English original
The content is maintained by subject matter experts (SMEs), and the SRE EDU team monitors the freshness and continued validity of materials. Running a formal ongoing education week like AWE serves as a forcing function for SMEs to put together a training. Without the engineered urgency of an upcoming event, people often procrastinate and the training never gets created.
-->

内容由主题专家维护（SMEs），SREEDU 团队监控材料的新鲜性和持续有效性。运行像 AWE 这样的正规持续教育周，是 SMEs 组织培训的强迫功能。没有即将到来的活动的紧急性，人们往往拖延，培训也永远不会产生。

<!-- English original
<a id="sec-24"></a>
-->

<a id="sec-24"></a>

<!-- English original
##### Manager training
-->

##### 管理者培训

<!-- English original
One final consideration <a id="ref-id1373"></a><a id="ref-id1374"></a>for formal training programs is how to equip SRE managers with the skills they need to lead teams effectively. Programs like Google’s Site Reliability Manager Education (SRM EDU) are designed specifically for new SRE managers. SRM EDU covers important topics that aren’t usually included in general company management courses, focusing on SRE manager–specific processes, tooling, and challenges like working in split-site teams.
-->

正式培训方案的最后考虑<a id="ref-id1373"></a><a id="ref-id1374"></a>是如何使 SRE 管理人员掌握有效领导团队所需的技能。诸如 Google 的站点可靠性管理者教育（SRMEDU）等节目是专门为新 SRE 管理人员设计的。SRM EDU 涵盖一般公司管理课程通常没有包括的重要话题，侧重于 SRE 经理-特定流程，工具化，以及像分场团队工作这样的挑战。

<!-- English original
<a id="sec-25"></a>
-->

<a id="sec-25"></a>

<!-- English original
### Designing Effective Training Content
-->

### 设计有效的培训内容

<!-- English original
Now that you’ve identified your <a id="ref-trn_cont"></a>target audience(s) and seen different options for deploying both formal and informal learning and development programs, this section tackles how to design and build effective content using instructional design principles.
-->

已经确认自己<a id="ref-trn_cont"></a>本节论述如何利用教学设计原则设计和构建有效内容。

<!-- English original
A common model used in <a id="ref-id1375"></a>instructional design is the Analyze, Design, Develop, Implement, and Evaluate (ADDIE) model. You’ve already completed the Analyze phase by evaluating your audience and its learning needs. The Design phase focuses primarily on defining learning objectives based on what you’ve identified. It also involves defining evaluation strategies and exercises; identifying the necessary content, instructional guides, and media; and mapping out the desired student experience. For technical content, creating a list of SMEs on the topic is another key task. For hands-on curricula, creating a design document, similar to a software design document, provides a single source of truth for what the training will entail and how it will progress. The goal is to design content around clear learning objectives rather than covering the subject exhaustively. You don’t want to crank up the pressure on the fire hose of information!
-->

<a id="ref-id1375"></a>指令设计中使用的一个常见模型是分析，设计，开发，实施，以及评价（ADDIE）模型。也已经通过评价观众及学习需求，设计阶段主要侧重于根据您所认定的来界定学习目标。它还涉及确定评价战略和练习；确定必要的内容、教学指南和媒体；以及勾画学生所期望的经验。对于技术内容，就这个话题创建一份 SMEs 列表是另一项关键任务。对于实际操作课程，创建类似于软件设计文件的设计文件，为培训将涉及什么内容以及如何进行提供了单一的真相来源。目标是围绕明确的学习目标设计内容，而不是详尽地涵盖这一主题。也不愿让资讯的消防管受到压力。

<!-- English original
To help create clear learning objectives, Google’s SRE EDU team uses the “A Student Should Be Able To” framework, which emphasizes using action verbs to describe observable behaviors that participants should demonstrate after completing the training. This approach also makes evaluating the effectiveness of training much easier, since you can define exercises, quizzes, and survey instruments that provide data to corroborate whether the training is hitting the mark. A poor learning objective would be something like “a student should be able to understand our monitoring tool.” A better learning objective would be “a student should be able to identify memory usage using our monitoring tool.” Focusing on action verbs and avoiding vague terms like “understand” or “know” makes the training objectives clearer and more directly relevant to the job SREs are paid to do. Learning objectives guide the development of training content and materials, ensuring they directly support the intended outcomes and making it clear to students and stakeholders what skills will be gained and how effectiveness will be measured. They also make it easier to guard against incorporating too much information. If a slide, document, concept, or exercise doesn’t contribute to the agreed learning objectives, cut it.
-->

为了帮助创造明确的学习目标，Google 的 SRE EDU 团队使用“学生应该可以做到”的框架，该框架强调使用动作动词来描述参与者在完成训练后应该展示的可观察到的行为。这种方法还使评估培训效果的工作更加容易，因为您可以定义练习、测验和调查工具，以提供数据，证实培训是否达到标准。学习目标差，“学生应该能够理解我们的监控工具 ”。更好的学习目标是“学生应该能够使用我们的监控工具来识别记忆的使用情况 ”。注重动作动词和避免“理解”或“了解”等模糊术语，使得培训目标更加明确，与工作更直接相关 SRE。学习目标指导培训内容和材料的编写，确保直接支持预期的结果，并向学生说明利益相关方将获得哪些技能以及如何衡量效力。这样做还使防范纳入过多信息的工作更加容易。如果幻灯片、文档、概念或练习无助于商定的学习目标，

<!-- English original
Following the Design phase, the Develop phase involves assembling the training materials, building activities, and creating evaluation instruments based on these objectives. Designing for modularity around learning objectives is key, rather than including all content related to a topic. For instructor-led training, adequately preparing trainers with the context of these objectives is also essential for effective delivery.
-->

在设计阶段之后，开发阶段涉及汇编培训材料、开展建设活动以及根据这些目标创建评价工具。围绕学习目标设计模块性是关键，而不是包括与某一专题有关的所有内容。对于教员指导的培训，使教员对这些目标进行充分的训练，对于有效开展培训也是至关重要的。

<!-- English original
Once you’ve implemented the training by training the trainers,<sup><a id="ref-id1376-marker"></a>[7](#ref-id1376)</sup> scheduling and marketing the course, and holding sessions, keep a tight and iterative feedback loop in the Evaluate phase to drive continuous improvement. You might have to tweak the content or the delivery method. That’s where we’re <a id="ref-id1377"></a>headed next—a deep dive into training program operations.
-->

训练训练人员，<sup><a id="ref-id1376-marker"></a>[7](#ref-id1376)</sup> 安排和推销课程，并举办课程，保持评价阶段的紧凑和迭代反馈循环，你可能必须调整内容或送货方法。也正是我们身处此地。<a id="ref-id1377"></a>接下来是深入训练计划

<!-- English original
<a id="ref-ch05_training_program_operations"></a>
-->

<a id="ref-ch05_training_program_operations"></a>

<!-- English original
<a id="sec-26"></a>
-->

<a id="sec-26"></a>

<!-- English original
### Training Program Operations
-->

### 培训项目的运作

<!-- English original
A big “Aha!” moment for the Google SRE EDU team <a id="ref-train_sreprinc"></a>was the realization that SRE principles apply really well to training program operations. By treating the training program analogously to a production service, organizations can leverage concepts such as monitoring, incident response, testing, and capacity planning to ensure the program remains healthy and effective. This systematic approach to program operations also helps the team scale sublinearly to the training delivered and the audience served. By automating tasks such as managing materials, scheduling, and other administrative toil, the team is ultimately able to deliver a more reliable and impactful learning experience.
-->

GoogleSREEDU 团队<a id="ref-train_sreprinc"></a>的大型“Aha！”时刻是意识到 SRE 原则非常适用于培训方案的运作。通过将培训方案与生产服务相类似，各组织可以利用监控、事件响应、测试和容量规划等概念，确保方案保持健康和有效。这种系统化的方案操作方法也有助于团队在培训提供和服务对象的分线上进行规模划分。通过自动化管理材料，调度，以及其他行政琐务等任务，团队最终能够提供更可靠和更有影响力的学习经验。

<!-- English original
In some instances, applying SRE principles to our own program was the only way we could meet our goals. For example, the SRE EDU Orientation program has a theoretical maximum capacity of about 1,000 participants a year. A few years ago, we were tasked with bringing foundational SRE production principles and best practices to the broader community of software developers at Google: an audience that was well over an order of magnitude larger than our max capacity.
-->

在某些情况下，将 SRE 原则应用于我们自己的方案，是我们实现我们的目标的唯一途径。例如，SREEDU 定向方案在理论上每年最大容量约为 1000 名参与者。几年前，我们的任务是将基础 SRE 生产原则和最佳做法带给 Google 的软件开发者，这个受众远远超过我们最大容量的大小。

<!-- English original
The first inclination of our stakeholders was to put the devs through a mandatory instructor-led training. We looked at the “what” and the “how” and realized that this would be an operational impossibility given the size of the team and the time frame in which our stakeholders wanted to deliver the training. Instead, we opted for a self-paced training with automated delivery to the target audience. We implemented automation to deliver escalating nags up the management chain for people in the target audience who didn’t complete the training. We canaried the training by delivering it to a small fraction of the target audience (1%) and then did a progressive rollout, which enabled us to iterate early based on user feedback and led to a +30 pp jump in the [Net Promoter Score](https://oreil.ly/eNLmp) for what was essentially a compliance module. Required training tends to receive less positive feedback since it is “forced” upon the audience. By applying SRE principles to the training program, we were able to achieve Net Promoter Scores only a few percentage points behind our most popular instructor-led offerings. In this way, we were able to scalably deliver this production safety training to tens of thousands of engineers across Google. Over 95% of the target audience completed the training and were able to successfully answer nuanced questions about realistic production safety scenarios.
-->

我们利益相关方的第一个倾向是让副手通过强制性的教员指导培训。我们审视了“什么”和“如何”，认识到鉴于团队的规模和我们利益相关方希望提供培训的时间框架，这在业务上是不可能的。相反，我们选择了一种自动向目标受众提供训练的自定进度训练。向目标受众提供不断升级的升华，我们通过向一小部分目标受众（1%）提供培训，从而实现培训的顺利进行，然后渐进式发布，使我们能够根据用户的反馈及早地进行脚踏实地，并导致在[净促进者得分](https://oreil.ly/eNLmp)中跳出+30 页，因为本质上是一个遵守模块。要求的培训往往得到的反馈较少，因为培训“强制”对受众。通过将 SRE 原则应用于培训方案，我们实现了网络促进者得分比我们最受欢迎的教员领导的提供量仅低几个百分点。如此，我们得以以可扩展的方式向全方位的数万名工程师提供这种生产安全培训 Google。95%以上的目标受众完成了培训，并成功回答了关于现实生产安全设想的细微问题。

<!-- English original
Another great example of “SREing” a training program is what we’ve dubbed “On-Call Ready.” We noticed that more and more teams were asking us about our SRE EDU Orientation breakage scenarios. In theory, any engineer going on-call for a service, not only SREs, would benefit from completing at least one of these exercises. In their original incarnation, they were operationally intensive to run. The engineers on the SRE EDU core team took that as a challenge: could we make the breakage scenarios completely self-service and thus remove the 1,000-people-per-year upper limit on participation? The team created a reservation service where self-organized teams of three could “check out” a stack. Startup, cleanup, and reset of the stack was entirely automated. We supplemented this engineering automation with extra documentation. One person in each group of three volunteered to be the “teaching assistant” and was given extra step-by-step instructions for how to lead the team through the breakage. The team has already increased the number of participants five times above our theoretical maximum, and we expect this to go much higher as we market this <a id="ref-id1378"></a>training offering more broadly.
-->

训练计划的另一个伟大例子是我们所称之为“值班 准备就绪”的。我们注意到越来越多的团队正在向我们询问我们 SRE EDU 定向断裂情况。理论上，任何为某项服务而去值班的工程师，不仅 SRE，还至少完成其中一项练习，都会受益。在其原始化身中，他们投入了业务密集的运行。SRE EDU 核心团队的工程师们将此视为一个挑战：我们能否使断裂场景完全实现自助服务，从而取消每年 1000 人参与的上限？工作队设立了一个预约服务，由三人组成的自组团队可以“检查”一个堆。堆栈的启动，清理，和重置是完全自动化的。我们用额外文件补充了这个工程自动化系统。每组三人中就有一人自愿担任“教学助理”，并得到了关于如何带领团队渡过破裂期的分步指示。团队已经将参与者人数比我们的理论极限增加了五倍，我们预计随着我们营销这一<a id="ref-id1378"></a>培训提供范围更广，这一水平将更高得多。

<!-- English original
<a id="sec-27"></a>
-->

<a id="sec-27"></a>

<!-- English original
### Learning as a Vehicle for Individual Growth
-->

### 通过学习促进个人成长

<!-- English original
Now we’ll look at<a id="ref-trn_indgrwth"></a> strategies to help you chart your own course as an aspiring or new SRE. Be prepared for a journey that involves continuous learning and adaptation, often accompanied by feelings of imposter syndrome. Understanding that these feelings are common and that focusing on tangible learning objectives can help you build your confidence.
-->

将我们看一看<a id="ref-trn_indgrwth"></a>帮助您将自己的方向规划成一个有抱负或新的 SRE。准备一个需要不断学习和适应的旅程，经常伴有冒牌综合症的感觉。理解这些感觉是共同的，专注于有形的学习目标，可以帮助你建立信心。

<!-- English original
<a id="sec-28"></a>
-->

<a id="sec-28"></a>

<!-- English original
#### Navigating early challenges
-->

#### 应对早期挑战

<!-- English original
It is widely recognized that the path of a new SRE involves a steep learning curve. While software engineering practices are widely taught at universities, as we’ve discussed, students typically have very little exposure to SRE. Consequently, new SRE hires frequently possess less prior experience in the field and require substantial on-the-job training to ramp up. To succeed as an SRE, you should adopt a growth mindset, be adaptable, and continue to invest in learning.
-->

人们普遍承认，新 SRE 的路径涉及陡峭的学习曲线。虽曰。软件工程大学里广泛教授各种做法，正如我们讨论过的，学生通常很少接触 SRE。因此，新 SRE 人在外地的受雇经验往往较少，需要大量在职培训才能增加。成功为 SRE，你应该采取增长思维，适应性强，继续投资学习。

<!-- English original
<a id="sec-29"></a>
-->

<a id="sec-29"></a>

<!-- English original
#### Essential learning
-->

#### 必修内容

<!-- English original
To effectively navigate the SRE landscape and grow throughout your career, you will need to foster a combination of technical and professional abilities, and learn to think like an SRE.
-->

要有效地导航 SRE 景观，并在职业生涯中成长，你需要培养技术和专业能力的结合，学会像 SRE 一样思考。

<!-- English original
The broad technical foundation crucial for SRE work includes:

- Core technical proficiency in troubleshooting, debugging, and understanding how systems work
- Deep system-specific knowledge about particular infrastructure components and services that the team is responsible for
- The ability to write code in at least one programming language
- The ability to reverse engineer production services to foster improvisational thinking and the ability to solve problems from first principles
- An understanding of designing systems for simplicity, operability, reliability, and scalability (NALSD)
-->

SRE 工作的关键广泛技术基础包括：

- 排除故障、调试和了解系统如何运作的核心技术熟练程度
- 深入了解团队负责的特定基础设施组成部分和服务。
- 至少用一种编程语言写代码的能力
- 能够反向工程师生产服务，培养即兴思维，以及从第一原则解决问题的能力
- 理解设计系统，使之简单、可操作性、可靠性和可扩展性（NALSD）

<!-- English original
The materials that you’ll find on [*sre.google*](https://sre.google/classroom) are a good place to start. To grow your knowledge, utilize practical resources such as coding platforms (like LeetCode) or tutorials for system design, and gain insight into troubleshooting and distributed systems through reading tech blogs and incident postmortems.
-->

将找到的[*SRE.Google*](https://sre.google/classroom)材料是一个很好的起点。培养你的知识，利用实际资源，如编码平台（如 LetCode）或系统设计辅导，并通过阅读技术博客和事件事后复盘，深入了解故障排除和分布式系统。

<!-- English original
Experienced SREs can weave together many areas of knowledge across different infrastructures to debug complex systems and identify risks, and to build systems that make the right trade-offs.
-->

SRE 经验丰富的可以将不同基础设施的许多知识领域编织在一起，以调试复杂的系统并识别风险，并构建能够做出正确权衡的系统。

<!-- English original
In addition to technical capabilities, professional skills are essential for success. Given an SRE’s frequent interactions with various teams and stakeholders in incident management and project execution, the ability to communicate clearly and collaborate effectively is paramount.
-->

除了技术能力之外，专业技能对于成功也是必不可少的。与不同团队的频繁互动 SRE，以及事件管理和项目执行利益相关方，明确沟通和有效协作的能力至关重要。

<!-- English original
In a way, working in SRE is like working two different jobs that compete for your time: one involves planned project work to improve reliability or reduce toil; the other involves operational work, including being on-call, responding to pages, handling production tickets, writing postmortems, and dealing with other kinds of interrupt work. Due to this variety of work, you will likely experience frequent context switching between tasks, which hinders productivity. Effective time management and task prioritization skills are necessary to manage and balance both jobs. At Google, we set a maximum of 50% time on operational work to avoid teams getting consumed by toil.
-->

在某种程度上，在 SRE 工作就像在两个不同的岗位上为你们的时间而竞争：一个是计划的项目工作以提高可靠性或减少琐务；另一个是操作工作，包括值班，回应页面，处理生产票，写事后复盘，处理其他类型的中断工作。由于工作种类繁多，您可能经常遇到任务间上下文切换的情况，这阻碍了生产力。有效的时间管理和任务优先排序技能对管理和平衡这两个工作是必要的。在 Google，我们设定了最多 50%的运营时间，以避免团队被琐务消耗。

<!-- English original
Adopting an SRE mindset involves internalizing what SRE is and how it differs from other engineering roles, the importance of a blameless culture for learning from incidents, how SREs balance developer velocity with acceptable risk levels, and the core reasons and benefits behind SRE practices. Embracing the SRE culture and its ways of working is a journey that involves a shift in thinking, which you’ll develop over time. For more on this topic, see [Chapter 4](04-The-Cultural-Context-of-SRE.md#ref-ch04).
-->

采用 SRE 思维方式需要内部化什么是 SRE，如何与其他工程角色不同，一种无责文化对从事件中学习的重要性，SRE 如何平衡开发者的速度与可接受的风险水平，以及 SRE 做法背后的核心原因和好处。拥抱 SRE 文化及其工作方式是一个需要转变思维的旅程，你将随着时间的推移发展这种转变。关于此议题的更多信息，见[第 4 章](04-the-cultural-context-of-sre.md#ref-ch04)。

<!-- English original
<a id="sec-30"></a>
-->

<a id="sec-30"></a>

<!-- English original
#### Managing your individual learning journey
-->

#### 管理自己的学习进程

<!-- English original
As you continue on your SRE journey, it’s important to find the right learning opportunities. While you may initially get direction from more experienced SREs, over time you will be expected to take greater ownership of your professional growth.
-->

继续 SRE 的旅程，寻找正确的学习机会很重要。虽然你一开始可能从经验丰富的方向 SRE，但随着时间的推移，你将会对专业成长拥有更大的自主权。

<!-- English original
Actively seeking out the right projects can significantly impact your learning trajectory. After your starter project, consider what kind of project would best align with your skills, interests, and career goals. SRE work spans numerous areas, such as automating and eliminating toil, improving monitoring, and enhancing reliability. Evaluate the outcomes a project offers, like gaining experience with a new system, building subject matter expertise, or landing an impactful reliability improvement.
-->

积极寻找正确的项目，可以显著影响你的学习轨迹。考虑一下，在你的启动项目之后，什么样的项目最符合你的技能、兴趣和职业目标。SRE 工作跨越多个领域，例如自动化和消灭琐务，改进监控，提高可靠性。评价项目提供的结果，例如获得新系统的经验、建立主题专门知识或改进可靠性。

<!-- English original
It’s also beneficial to look for relevant learning opportunities, including both internal training and tech talks and external resources, such as the SREcon talks on the [USENIX YouTube channel](https://oreil.ly/e46XV). Beyond formal learning, broadening your knowledge by connecting with other SREs in the wider community (e.g., by attending industry conferences) is highly useful to learn from the experiences of others. At Google, we have an informal weekly meeting called a production meeting where engineers across a given site are invited to swap stories about the prior week’s failures and successes. This provides a valuable opportunity for SREs to learn from the technical experiences of other teams across the organization. Importantly, it also reinforces a blameless culture and other SRE best practices by exposing engineers to real-world examples.
-->

寻找相关的学习机会也是有益的，包括内部培训和技术会谈以及外部资源，如 SREcon 关于 The [USENIX YouTube 频道](https://oreil.ly/e46XV)的会谈。除了正规学习之外，通过在更广泛的社区中与其他 SRE 人建立联系（例如参加行业会议）来扩大你的知识，对于学习他人的经验是非常有用的。时 Google 每周都会有一次非正式的会议，名为制作会议，这为 SRE 学习全组织其他团队的技术经验提供了宝贵的机会。重要的是，它也通过让工程师们看到现实世界的榜样，强化了一种无责的文化和其他 SRE 最佳做法。

<!-- English original
By engaging in diverse learning activities and developing the necessary skills and mindset, you—as an aspiring or new SRE—can effectively navigate the steep learning curve, build confidence, contribute meaningfully to your team, and progress <a id="ref-id1379"></a>in your career.
-->

通过参与各种学习活动，发展必要的技能和心态，你——作为一个有抱负或新的 SRE——能够有效地驾驭陡峭的学习曲线，建立信任，为团队做出有意义的贡献，并在你的职业生涯中取得进展<a id="ref-id1379"></a>。

<!-- English original
<a id="sec-31"></a>
-->

<a id="sec-31"></a>

<!-- English original
## Career Management
-->

## 职业发展管理

<!-- English original
Building a career in SRE is a journey of cumulative impact and sustained growth. As discussed throughout this chapter, SRE as a discipline requires teams to have a breadth of knowledge and experience. To achieve that, we need people who are in it for the long haul—who are interested in growing to become leads and experts and building their careers as SREs. We look for talented engineers with the potential to become *force multipliers*—individuals who achieve through their own work and through leading others an impact that is an order of magnitude greater than what other engineers might achieve. This section explores how SREs progress in their careers and the role that both individuals and organizational structures play in this development. We focus here on how SRE managers can grow and retain people in their organizations, and how aspiring and practicing SREs manage their own careers.
-->

建设事业 SRE 是累积影响和持续增长的旅程。如本章通篇所讨论的，SRE 作为一个学科，要求团队拥有广泛的知识和经验。为此，我们需要长期参与其中的人——他们有兴趣成长成为领导者和专家，并建设他们的职业生涯 SRE。我们寻找有潜力成为*增强战斗力*的才智工程师——通过自己的工作并通过领导他人取得一个比其他工程师可能取得的规模更大的影响的个人。本节探讨 SRE 他们职业生涯的进展以及个人和组织结构在这一发展中发挥的作用。我们在这里集中研究 SRE 管理人员如何在组织中成长和留住人，以及希望和练习 SRE 如何管理自己的职业。

<!-- English original
<a id="sec-32"></a>
-->

<a id="sec-32"></a>

<!-- English original
### The Keys to a Successful SRE Career
-->

### SRE 职业发展的关键

<!-- English original
Achieving this level<a id="ref-cman_cskil"></a> of impact and building a long career in SRE relies on growing specific core skills. This section will focus on three vital elements: breadth of knowledge and involvement, proactive initiative, and teamwork. Obviously, the career path of every SRE will vary, but here we present some notable themes based upon what we’ve seen work (and not work) at Google and throughout the industry. Being a successful SRE ultimately boils down to consciously and continuously growing across the dimensions described here, all while proactively engaging within and across teams.
-->

实现这一水平<a id="ref-cman_cskil"></a> 影响，并在 SRE 建立长期职业生涯，依赖于不断增长的特定核心技能。本节将着重讨论三个重要因素：知识和参与的广度、主动主动和团队精神。很明显，每个 SRE 的职业生涯道路都会有所不同，但在此我们根据我们所看到的 Google 和整个行业的工作（而不是工作），提出了一些值得注意的主题。成为成功的 SRE 最终会逐渐地在本文所述的各个层面有意识地不断增长，同时在团队内部和团队之间都积极接触。

<!-- English original
<a id="sec-33"></a>
-->

<a id="sec-33"></a>

<!-- English original
#### Breadth
-->

#### 知识广度

<!-- English original
As discussed earlier, SREs need T-shaped expertise—breadth in addition to depth. Every SRE needs to develop a comprehensive understanding of the architecture of the whole ecosystem they are responsible for, so they can effectively introduce system changes and handle incidents. Because the systems are always evolving, this requires a significant regular investment in training. As an SRE’s career progresses, they need to be subject matter experts in the production environment, providing expertise and engineering leadership for their whole area of production infrastructure and software.
-->

如前所述，SRE 除了深度外，还需要 T-形的专业知识——面包。SRE 每一个都需要全面了解他们负责的整个生态系统的架构，这样它们就可以有效地引入系统变化和处理事件。由于这些系统总是在不断演变，这就要求对培训进行大量的经常性投资。作为一种 SRE 的职业生涯进步，他们需要成为生产环境的课题专家，为整个生产基础设施和软件领域提供专业知识和工程领导。

<!-- English original
An SRE needs expertise in up-to-date SRE practices (as covered in subsequent parts of this book), particularly in the context of their team. They should be able to make changes and debug incidents across key areas such as storage, networking, control planes, monitoring systems, load balancing, and data integrity, as well as other layers of the services their team owns. They need to be knowledgeable about upstream and downstream dependencies and know how to interact with the stakeholders from software development, operations, and other SRE teams. And, particularly as the discipline shifts toward human–AI collaboration (see [Chapter 21](21-How-AI-Supports-SRE.md#ref-ch21)), SREs must embrace AI-based tools and agents to maintain operational velocity. In this era of rapid innovation, staying up-to-date on efficient and reliable methods is essential, as yesterday’s approaches are quickly superseded.
-->

An SRE 需要最新 SRE 实践（本书后部分涵盖）的专门知识，特别是在他们的团队中。他们应该能够改变和调试跨越存储，联网，控制飞机，监控系统，负载均衡，数据完整性等关键领域，以及他们团队拥有的其他服务层。他们需要了解上下游的依赖性，并知道如何与利益相关方从软件开发，操作，以及其他 SRE 团队进行互动。特别是随着学科向人类 — — AI 合作（见[第 21 章](21-how-ai-supports-sre.md#ref-ch21)）转变，SRE 必须接受 AI- 基础工具和智能体来保持行动速度。在这个快速创新的时代，必须及时了解高效和可靠的方法，因为昨天的做法很快被取代。

<!-- English original
As an SRE grows in their career and seniority, the breadth of their influence also grows. A senior SRE is expected to be a source of projects, programs, and direction. Their impact and scope of responsibility extend beyond the team to the product, the business, and/or the organization as a whole. We would also use this opportunity to caution senior SREs against becoming disconnected from the systems they oversee: the ability to act as effective leaders and trusted arbiters of technical decisions tends to fade over time without regular hands-on engagement with production, so we advise making it a priority to spend time close to production, responding to incidents, being on-call, and writing code.
-->

随着 SRE 他们的职业生涯和资历的增长，他们影响力的广度也随之扩大。SRE 高级人才有望成为项目，方案和方向的来源。其影响和责任范围超越了团队，延伸到产品、企业和（或）整个组织。我们还将利用这一机会提醒资深 SRE 不要脱离他们所监督的系统：在不定期与生产进行接触的情况下，作为技术决定的有效领导者和信任的仲裁者的能力往往会随着时间的推移而逐渐消失，因此我们建议优先花时间接近生产，应对事件，是值班，并写出代码。

<!-- English original
Consider two examples from SREs at different levels in their careers. A junior SRE could have a project to improve the alert quality of one of their team’s services, which would require an understanding of “what can go wrong” across all the frontend and backend components. A more senior SRE might take on a project to design and lead the implementation of a set of alerting principles, templates, and libraries for all services across a product area. This would require an understanding of operational needs, architectures, and commonalities across multiple services.
-->

考虑两个来自 SRE 不同级别职业生涯的例子。初级 SRE 可以有一个项目来提高他们团队之一的告警服务质量，这将需要了解所有前端和后端组件的“可能出错”。更资深的 SRE 可能承担一个项目，设计和领导实施一套告警原则、模板和图书馆，用于整个产品领域的所有服务。这就需要了解多种服务的业务需要、结构和共同性。

<!-- English original
<a id="sec-34"></a>
-->

<a id="sec-34"></a>

<!-- English original
#### Initiative
-->

#### 主动性

<!-- English original
We covered breadth first because a broad understanding of systems enables SREs to be more effective in taking initiative and driving improvements. We strive as an organization to think beyond delivering on service level objectives, looking for *improvements that contribute beyond the obvious*. We strive to bring new ideas on how to make our products more reliable, more efficient, and more secure—the overarching goal of the SRE organization.
-->

我们首先涉及了宽度，因为对系统的广泛理解使 SRE 能够更有效地采取主动和推动改进。我们作为一个组织，努力思考超越实现服务等级目标，寻找*改进，超越明显的*。我们努力就如何使我们的产品更加可靠、更有效和更安全——本组织的首要目标——提出新的想法。SRE

<!-- English original
Early in an SRE’s career, this applies at the team level. Junior SREs are expected to bring forward and drive ideas that improve projects and positively impact other SREs, software engineers, and customers.
-->

早年在 1 年 SRE 的职业生涯中，这适用于团队级别。Junior SRE 预计将提出并推动一些想法，这些想法可以改进项目，并对其他 SRE，软件工程师，以及客户产生积极影响。

<!-- English original
With more senior SREs, the sphere of influence is larger. As SREs grow in their careers, we expect them to challenge the status quo, influence stakeholders from a position of deep system understanding, and make systems more reliable, efficient, and simple. Senior SREs are able to recognize areas for improvement at the organizational level, and put in place efforts to make things better, faster, and cleaner.
-->

加上更高级 SRE，势力范围更大。随着 SRE 他们的职业生涯的增长，我们期望他们挑战现状，从深层系统理解的位置上影响利益相关方，使系统更加可靠，高效，简单。SRE 高级能识别组织层面有待改进的领域，并努力使事情变得更好，更快，更清洁。

<!-- English original
In our example of projects dealing with improving the quality of alerts, a junior SRE’s project might require them to initiate some adjustments to the metrics used and their thresholds, and to convince their team or leads to agree to these changes. A senior SRE’s cross-infrastructure project might require them to influence several teams and leaders to adopt the new standard.
-->

以我们的项目为例，改善告警的质量，初级 SRE 项目可能要求他们开始对所使用的衡量标准及其阈值进行一些调整，资深 SRE 的跨基础设施项目可能要求他们影响多个团队和领导者采用新标准。

<!-- English original
<a id="sec-35"></a>
-->

<a id="sec-35"></a>

<!-- English original
#### Teamwork
-->

#### 团队合作

<!-- English original
Because of the broad scope covered by SRE, there are usually a vast number of moving parts and stakeholders. This requires SREs—especially the more senior among them—to hone key professional attributes such as leadership, communication, and empathy. Teamwork is absolutely essential for enabling the team to grow, through training and learning from each other. It is also critically important for handling production incidents.
-->

由于 SRE 涵盖的范围很广，通常有大量的移动部件和利益相关方。这需要 SRE——特别是其中较高级者——发挥领导、沟通和同情等关键专业特征。团队工作对于通过培训和相互学习使团队得以成长绝对必要。这对于处理生产事件也至关重要。

<!-- English original
At a junior level, teamwork means practices like sharing information, providing regular training to teammates, and collaborating with others on designing production changes. At a more senior level, SREs are responsible for actively championing, within their sphere of influence, the core cultural elements outlined in [Chapter 4](04-The-Cultural-Context-of-SRE.md#ref-ch04). This includes fostering practices such as blamelessness, collaboration, and psychological safety, while eliminating antipatterns such as knowledge silos, unsustainable heroics, and being territorial about work.
-->

在初级一级，团队合作是指分享信息、向队友提供定期培训、以及与其他方面合作设计生产变革等做法。在更高级别上，SRE 负责在自己的影响范围内积极倡导[第 4 章](04-the-cultural-context-of-sre.md#ref-ch04)中概述的核心文化要素。这包括鼓励诸如无责、合作和心理安全感等做法，同时消除诸如知识仓、不可持续的英雄以及作为工作的领地的反攻击者。

<!-- English original
Experienced SRE individual contributors (ICs) collaborate with many SRE and development teams. Their software development stakeholders are often more senior than they are, and it requires strong collaboration and influencing skills to achieve SRE goals.
-->

有经验的 SRE 个人贡献者（ICs）与许多 SRE 和发展团队合作。他们的软件开发利益相关方往往比他们更高级，需要强有力的协作和影响技能来实现 SRE 目标。

<!-- English original
At Google, we foster teamwork skills across the organization by evaluating them during the hiring process (as described in [“Hiring SREs”](#ref-ch05_hiring_sres)), making teamwork a factor in performance<a id="ref-id1380"></a> evaluations and requiring level-appropriate evidence of teamwork for promotion.
-->

Google 我们通过在雇用过程中评价（如[“雇用 SRE”](#ref-ch05_hiring_sres)所述），培养整个组织的团队协作技能，使团队协作成为业绩因素<a id="ref-id1380"></a> 评价，并要求有适当的团队协作证据来进行晋升。

<!-- English original
<a id="sec-36"></a>
-->

<a id="sec-36"></a>

<!-- English original
### The Individual Contributor’s Career Path in SRE
-->

### SRE 的个人贡献者职业路径

<!-- English original
SREs advance<a id="ref-cman_ic"></a> through their careers by developing and applying their skills, no matter their scope—be that the relatively small domain of a junior SRE or the organizational-level scope of a senior SRE. One track for career development involves becoming a manager. However, it’s important to also provide ICs with a non-management career track. We achieve that in Google SRE through technical leadership expectations.
-->

SRE 通过发展和应用他们的技能，通过他们的职业生涯前进<a id="ref-cman_ic"></a>，无论他们的范围如何——无论是初级 SRE 的相对小的领域还是高级 SRE 的组织范围。职业发展的一个方面是成为管理人员。也为 ICs 提供非管理职业赛道，我们通过技术领导的期望，在 GoogleSRE 中实现了这一点。

<!-- English original
In theory, we could expect technical leadership to be the responsibility of managers, but at Google, this is infeasible because we want managers to invest most of their time in managing and developing their teams. A Google SRE team is often relatively large (typically 7–10 people per location, and usually two locations), owns many different components developed by multiple development teams, and works with many stakeholders (e.g., software development teams, backends, dependencies, other parts of the SRE org). We do expect an SRE manager to be able to do solid engineering work on their team (and we certainly expect them to be on the team’s on-call rotation), but we don’t expect them to be the team’s best engineer or a technical leader. This provides technical leadership opportunities for mid-level and senior ICs, and it’s part of their formal job expectations.
-->

理论上，我们可以期望技术领导是管理人员的责任，但是在 Google，这不可行，因为我们希望管理人员将大部分时间投入到管理和发展团队中。A Google SRE 团队往往相对庞大（通常每个地点 7–10 人，通常有两个位置），拥有多个开发团队开发的许多不同组件，并与许多利益相关方（例如软件开发团队，后端，依赖，SRE org 的其他部分）合作。我们确实期望 SRE 经理能够对他们团队进行扎实的工程工作（我们当然期望他们参加团队的轮值任），但我们并不期望他们成为团队的最佳工程师或技术领袖。这为中高层和高层提供了技术领导机会 ICs，这也是他们正式工作期望的一部分。

<!-- English original
As we’ve said, SREs typically manage many services and interact with a vast number of stakeholders. Because of this, starting from mid-level SRE IC roles, there is a strong expectation of technical leadership and of achieving goals through influence and collaboration. This includes taking on tasks such as:

- Leading large projects that span multiple quarters and involve several other contributors
- Influencing other teams to align resources and direction of efforts
- Mentoring and training other team members
- Promoting insights, best practices, and standards that can be applied to improve operations across teams
- Contributing to the technical vision and roadmap for the team’s work
-->

也如我们所说，SRE 通常管理许多服务，并与大量利益相关方。由于这一点，从中层 SREIC 角色开始，人们强烈期望技术领导，并通过影响和合作实现各项目标。这包括承担以下任务：

- 领导涉及多个方面、涉及其他几个捐助方的大型项目
- 影响其他团队调整资源和工作方向
- 辅导和培训其他团队成员
- 推动可运用的洞察力、最佳做法和标准，以改进各团队的业务
- 协助团队工作的技术远景和路线图

<!-- English original
Such expectations manifest differently in similar mid-level roles in Google’s software development organizations. The ICs on the software engineering side are mainly focused on development of specific projects, but SRE at Google (as a flatter and more breadth-oriented organization) relies heavily on ICs for technical leadership across its services and ecosystem.
-->

这样的期望在 Google 软件开发组织的类似中层角色中表现得不同。软件工程一侧的 ICs 主要侧重于开发具体项目，但 Google（作为一个奉承和更加面向广度的组织）的 SRE 则严重依赖 ICs 对其服务和生态系统的技术领导。

<!-- English original
As SRE ICs advance through their careers into senior IC roles, such as an area tech lead or a production tech lead, the leadership expectations grow. They become responsible for:

- Ensuring their group’s direction is aligned with the rest of the business
- Translating business needs into technical reality, and stakeholder concerns and requirements into actionable insights for decision making
- Establishing consensus and driving decisions across multiple teams acting as a trusted and neutral arbiter
- Building up the leadership in the org by creating, encouraging, and supporting technical leadership opportunities
- Resolving and routing technical escalations
-->

随着 SRE ICs 职业生涯中进入高级 IC 角色，如地区技术领头或生产技术领头，领导期望值不断增长。这些机构负责：

- 确保他们的集团方向与企业其他部分一致
- 将业务需求转化为技术现实，以及利益相关方 将关切和要求转化为决策的可操作见解
- 建立共识，推动多个团队做出裁决，充当一个可信赖和中立的仲裁人
- 通过创造、鼓励和支持技术领导机会，在兽群中培养领导才能
- 解决和路线技术升级

<!-- English original
Ultimately, the SRE IC career path is one of increasing scope and leadership. The technical leadership track is essential for developing the expertise and collaborative influence needed for a reliability-focused organization, and <a id="ref-id1381"></a>it also helps retain top talent.
-->

最终，SREIC 职业道路是扩大范围和增加领导力的道路之一。技术领导轨道对于发展以可靠性为重点的组织所需的专门知识和合作影响至关重要，<a id="ref-id1381"></a> 技术领导轨道还有助于留住顶尖人才。

<!-- English original
<a id="sec-37"></a>
-->

<a id="sec-37"></a>

<!-- English original
### Attrition and Retention
-->

### 人员流失与留任

<!-- English original
As we discussed <a id="ref-carman_attret"></a><a id="ref-attman"></a><a id="ref-retman"></a>earlier in this chapter, the time it takes to onboard an SRE is much longer than in software development roles. It can take up to a year for a junior SRE to be ready to be on-call for a production service (depending on the scope and complexity of the products supported), and it can take a year or more for a senior software engineer to onboard to a similar role in SRE. This investment makes the cost of attrition very high. Hence, talent retention is important, and we have several strategies to achieve it, including:

- Preparing proactive mitigations for attrition
- Flexibility to accommodate individual SREs’ needs and constraints
- Opportunities for SREs to change things up and grow in their careers
-->

正如我们在本章早些时候讨论 <a id="ref-carman_attret"></a><a id="ref-attman"></a><a id="ref-retman"></a>时，登上 SRE 所需的时间比软件开发角色要长得多。初级 SRE 可以长达一年的时间准备值班用于生产服务（取决于所支持产品的范围和复杂性），高级软件工程师可以花费一年或一年以上的时间上船，以在 SRE 中扮演类似的角色。这一投资使自然减员的成本非常高。因此，留住人才很重要，我们有几项战略可以实现这一目标，包括：

- 筹备主动减缓自然减员
- 灵活兼顾个人 SRE 的需要和限制
- SRE 改变事物的机会和成长的事业

<!-- English original
A team should be fault-tolerant and robust to unexpected attrition. If it isn’t, the consequences can be serious: for example, not having enough people for the on-call rotation, loss of expertise, and having to reassign resources to staffing and training.
-->

团队应能耐过错，能强力应对意外减员。如此一来，后果可能很严重：比如，没有足够的人来进行轮值，失去专业知识，以及不得不重新调配资源来配置员工和进行培训。

<!-- English original
To avoid this, SRE managers apply classic SRE approaches—in the spirit of “hope is not a strategy”—to managing their teams. Best practices include being *N* + 1 on on-callers and experts, avoiding silos or single points of failure, using a data-driven approach to estimate average hiring needs, and maintaining a proactive pipeline of new hires. The goal is to grow and retain great engineers who can find career fulfillment within the team.
-->

为了避免这种情况，SRE 管理人员采用经典的 SRE 方法——本着“希望不是战略”的精神——管理他们的团队。最佳做法包括：*N*+1 待命人员和专家，避免仓储或单一故障点，采用数据驱动的方法估计平均雇用需求，以及保持主动的新雇用人员。目标是培养和留住能找到团队事业成就的优秀工程师。

<!-- English original
At Google, career management is viewed as the shared responsibility of an employee and their manager. The employee is responsible for the decision making and the final outcome, and the manager works to ensure that the employee has what they need to be productive, keep growing, and be happy in the team. Given the high cost of attrition in SRE, managers take a particularly active role in retention. Beyond standard practices such as career conversations, coaching, and assigning mentors, SRE managers must address challenges unique to the role, such as operational overload. A key responsibility is enabling direct reports to dedicate time to high-potential engineering work by aspiring to minimize toil, automate ops work, and have a portfolio of engineering projects at the ready.
-->

Google，职业管理被视为雇员及其管理人员的共同责任。员工负责决策和最终结果，经理努力确保员工拥有他们所需要的生产，不断成长，在团队中快乐。鉴于 SRE 自然减员成本很高，管理人员在保留方面发挥着特别积极的作用。除了职业对话，辅导，分配导师等标准做法之外，SRE 管理人员必须应对该角色特有的挑战，如业务超负荷。一项关键的责任是，通过实现最大限度的减少琐务，使业务自动化，并有一套工程项目，使直接报告能够把时间用于高潜力的工程工作。

<!-- English original
One of the most <a id="ref-id1382"></a>frequently given reasons for attrition from SRE is the on-call requirement. To retain people for whom the classic on-call schedule is not an option, we advise managers to implement more flexible on-call approaches. This includes shorter on-call shifts, splitting shifts between two people, clear emergency swap procedures, and full exemption procedures on a case-by-case basis.
-->

<a id="ref-id1382"></a> 经常提到的 SRE 的自然减员原因之一是值班要求。为了留住那些经典值班时间表不是选项的人，我们建议管理人员采取更灵活的做法值班。这包括缩短值班班次，两人分班，明确的应急互换程序，以及逐案实行完全豁免程序。

<!-- English original
Another aspect of SRE retention is mobility. We recognize that many people like to try something new after several years in one position, and we encourage them to do this within the SRE org by switching teams, rather than moving elsewhere. The increased standardization of services, infrastructure, and tooling has made internal team migration much easier than it was during the earlier stages of SRE. Not only does this allow us to retain core SRE expertise, it’s also a great way to share knowledge and best practices between teams. We achieve similar goals on a smaller scale through SRE-wide tech talks, rotation programs (e.g., Mission Control), and the short-term “SRE exchange” program, where people can spend a week in a team of their choice.
-->

SRE 保留的另一个方面是流动。我们承认许多人喜欢尝试一些新事物，几年后，我们鼓励他们在 SRE org 内部这样做，换个团队，而不是搬到别的地方。服务、基础设施和工具的标准化程度提高，使内部团队迁移比早期 SRE 阶段容易得多。不仅如此，我们得以保留核心 SRE 专长，这也是团队之间分享知识和最佳做法的伟大途径。我们通过 SRE- 宽技术会谈，轮换方案（如任务控制），以及短期的“SRE 交换”方案，在较小的尺度上实现类似的目标，人们可以在那里度过一个他们选择的团队一周的时间。

<!-- English original
At Google, a manager’s job is to support their direct reports in their career development, wherever it takes them. This approach ultimately contributes to the company’s broader ability to retain talent, even if it means an individual SRE moves to a different role. However, even in cases where folks move to another team (e.g., software engineering), it’s still a win for SRE since presumably that team member will bring a focus on reliability and the tenets of SRE <a id="ref-id1383"></a><a id="ref-id1384"></a><a id="ref-id1385"></a>culture with them.
-->

在 Google，经理的工作是支持他们的职业发展，无论他们在哪里。这种方法最终有助于公司拥有更广泛的人才保留能力，即使这意味着个人 SRE 转向不同的角色。即便人们搬到另一支队伍（例如软件工程），也还是 SRE 的胜利，因为该团队成员可能会关注 SRE 的可靠性及<a id="ref-id1383"></a>的<a id="ref-id1384"></a>的<a id="ref-id1385"></a>文化原则。

<!-- English original
<a id="sec-38"></a>
-->

<a id="sec-38"></a>

<!-- English original
## Conclusion
-->

## 小结

<!-- English original
In this chapter, we emphasized that the cornerstone of a successful SRE practice is its people. There are unique challenges to hiring SREs, and we examined some strategies for recruiting candidates with the right blend of technical expertise and cultural fit. Comprehensive training, both formal and informal, is important to onboard new hires and continually develop more experienced SREs. While finding the right people and ensuring they’re properly trained is essential, effective career management to promote growth in core areas—breadth, initiative, and teamwork—is equally important. Ultimately, strategic investment in the recruitment, development, and retention of skilled SREs is paramount for building robust teams and cementing the gains in system reliability that come with establishing an SRE practice.
-->

在本章中，我们强调成功做法的基石 SRE 是其人民。招聘工作面临独特的挑战 SRE，我们研究了一些征聘候选人的战略，这些战略适当地结合了技术专长和文化适宜性。正规和非正规的全面培训对于新聘人员上岗和不断发展更有经验的培训十分重要 SRE。寻找合适的人并确保他们得到适当培训至关重要，但同样重要的是，有效的职业管理，以促进核心领域的增长——面包、主动和团队精神。最终，对招聘、发展和留住技术人才的战略投资 SRE 对于建立强大的团队和巩固系统可靠性方面的成果至关重要，而这种收益与建立 SRE 做法相关。

<!-- English original
## Notes
-->

## 注释

<!-- English original
<a id="ref-id1325"></a>
<sup>[1](#ref-id1325-marker)</sup> See Chris Jones, Todd Underwood, and Shylaja Nukala, [“Hiring Site Reliability Engineers”](https://oreil.ly/tawU8), *;login:* 40, no. 3 (2015): 35–39.
-->

<a id="ref-id1325"></a>
<sup>[1](#ref-id1325-marker)</sup> 见 Chris Jones，Todd Underwood，和 Shylaja Nukala，[“雇用站点可靠性工程师”](https://oreil.ly/tawU8)，*； 登录 ：* 40，No. 3 （2015）：35–39。

<!-- English original
<a id="ref-id1335"></a>
<sup>[2](#ref-id1335-marker)</sup> A 20% project is time spent (up to one day per week) on work that is both interesting to the Googler and beneficial to Google, separate from the Googler’s primary assigned work. 20% projects are empowering and allow for experimentation, improvement, and innovation.
-->

<a id="ref-id1335"></a>
<sup>[2](#ref-id1335-marker)</sup> 一个 20%的项目是花费在谷歌公司感兴趣的、对 Google 有利的工作上的时间（每周最多一天），与谷歌公司的主要分配工作是分开的。20%的项目正在增强权能，并允许实验、改进和创新。

<!-- English original
<a id="ref-id1341"></a>
<sup>[3](#ref-id1341-marker)</sup> We discussed the perils of the “no effort” approach to training in the previous section.
-->

<a id="ref-id1341"></a>
<sup>[3](#ref-id1341-marker)</sup> 我们在上一节讨论了对培训采取“不作任何努力”做法的危险。

<!-- English original
<a id="ref-id1344"></a>
<sup>[4](#ref-id1344-marker)</sup> We discuss these topics in greater detail in [*Training Site Reliability Engineers*](https://sre.google/resources/practices-and-processes/training-site-reliability-engineers).
-->

<a id="ref-id1344"></a>
<sup>[4](#ref-id1344-marker)</sup> 我们在[*培训站点可靠性工程师*](https://sre.google/resources/practices-and-processes/training-site-reliability-engineers)中更详细地讨论这些议题。

<!-- English original
<a id="ref-id1350"></a>
<sup>[5](#ref-id1350-marker)</sup> Amanda Pratt and Melissa Valentine, [“To Drive AI Adoption, Build Your Team’s Product Management Skills”](https://oreil.ly/BneL7), *Harvard Business Review*, February 3, 2026.
-->

<a id="ref-id1350"></a>
<sup>[5](#ref-id1350-marker)</sup> Amanda Pratt 和 Melissa Valentine，[" 推动 AI 收养，建设你团队的产品管理技能 "](https://oreil.ly/BneL7)，*哈佛商业评论。*，2026 年 2 月 3 日。

<!-- English original
<a id="ref-id1354"></a>
<sup>[6](#ref-id1354-marker)</sup> See the “Disaster Role Playing” section of [Chapter 28 in the first edition of the SRE Book](https://sre.google/sre-book/accelerating-sre-on-call).
-->

<a id="ref-id1354"></a>
<sup>[6](#ref-id1354-marker)</sup> 见[SRE 书第一版第 28 章](https://sre.google/sre-book/accelerating-sre-on-call)的“灾难角色扮演”一节。

<!-- English original
<a id="ref-id1376"></a>
<sup>[7](#ref-id1376-marker)</sup> The depth of train the trainer activities depends on the complexity of the program and curriculum. Ramp-up of new instructors may involve live lectures, self-paced training, shadowing of experienced instructors, or simply thorough documentation. The goal is to ensure that the courses are taught consistently and reliably across the board.
-->

<a id="ref-id1376"></a>
<sup>[7](#ref-id1376-marker)</sup> 训练教练员活动的深度取决于课程和课程的复杂性。增加新教员可能包括现场讲座、自行安排培训、跟踪有经验的教员或仅仅提供详尽的文件。目标是确保课程的教学工作连贯一致和可靠。

<!-- English original
---

[← Previous](04-The-Cultural-Context-of-SRE.md) · [Contents](00-00-Contents.md) · [Next →](06-Organizational-Structures-for-SRE.md)
-->
