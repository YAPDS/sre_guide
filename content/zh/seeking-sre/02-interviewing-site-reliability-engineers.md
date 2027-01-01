{
  "title": "第 2 章　如何面试 SRE 工程师",
  "heading": "第 2 章　如何面试 SRE 工程师",
  "weight": 8,
  "translationKey": "seeking-sre/02-interviewing-site-reliability-engineers",
  "source": "https://learning.oreilly.com/library/view/seeking-sre/9781491978856/ch02.html",
  "previous": "01-context-versus-control-in-sre",
  "following": "03-so-you-want-to-build-an-sre-team"
}

> **机器翻译**：本页为机器翻译初稿，部分内容已校订。

<!-- English original
# Chapter 2. Interviewing Site Reliability Engineers
-->

<!-- English original
<a id="ref-interviewing_site_reliability_engineers"></a>
-->

<a id="ref-interviewing_site_reliability_engineers"></a>

<!-- English original
<em>Andrew Fong, Dropbox, Inc.</em>
-->

<em>Andrew Fong，Dropbox, Inc.</em>

<!-- English original
<a id="ref-ch02.html0"></a><a id="ref-ch02.html1"></a>There are two phrases you continually hear about why projects are successful: “My engineers made it possible” or “My engineers did the impossible.”
-->

<a id="ref-ch02.html0"></a><a id="ref-ch02.html1"></a>关于项目成功的原因有两个短语：“我的工程师使它成为可能”或“我的工程师做了不可能的事情”。

<!-- English original
Much of this book is about technology and how to apply it to problems. That technology is completely useless without the right people. This chapter is dedicated to the softer side of our jobs: hiring those right people. Every one of these hires will operate and build the technology that is used to solve problems, disrupt industries, and achieve feats that no one thought were possible.
-->

本书的大部分内容都是关于技术以及如何将其应用于问题的。没有合适的人，这项技术是完全没用的。本章专门介绍我们工作中较软的一面：雇用那些合适的人。这些员工中的每一位都将运作和构建用于解决问题、扰乱行业并实现没有人认为的壮举的技术。

<!-- English original
It all begins with the engineer.
-->

这一切都始于工程师。

<!-- English original
<a id="ref-interviewing_101"></a>
-->

<a id="ref-interviewing_101"></a>

<!-- English original
## Interviewing 101
-->

## 面试入门

<!-- English original
<a id="ref-ch02.html2"></a>Before we get into the specifics of SRE hiring, it is useful to build a common understanding of how interviewing typically works. This is a general overview based on experiences working at companies such as AOL, Google, YouTube, and Dropbox.
-->

<a id="ref-ch02.html2"></a>在我们深入了解 SRE 招聘的细节之前，建立对面试通常如何运作的共同理解是有用的。这是基于在 AOL、Google、YouTube 和 Dropbox 等公司工作的经验的一般概述。

<!-- English original
<a id="ref-who_is_involved"></a>
-->

<a id="ref-who_is_involved"></a>

<!-- English original
### Who Is Involved
-->

### 谁参与

<!-- English original
Generally, there is a minimum of three parties involved: the candidate, the recruiter, and the hiring manager.
-->

通常，至少涉及三个方面：候选人、招聘人员和招聘经理。

<!-- English original
<a id="ref-industry_versus_university"></a>
-->

<a id="ref-industry_versus_university"></a>

<!-- English original
### Industry Versus University
-->

### 行业与高校

<!-- English original
<a id="ref-idm45637755786552"></a>Usually, there are two types of candidate profiles that hiring managers recruit: industry and university (which includes masters and PhDs). Industry candidates are engineers who have worked in similar positions at other companies. University candidates are exactly what it sounds like—students. Compared to recruiting software engineers, recruiting SREs from universities is significantly harder and more specialized. The major reason for this is that you will first need to educate university students on what SRE is before they will even apply for the role. In this book, we focus exclusively on industry recruiting.
-->

<a id="ref-idm45637755786552"></a>通常，招聘经理招聘的候选人档案有两种类型：行业和大学（包括硕士和博士）。行业候选人是在其他公司担任过类似职位的工程师。大学候选人正是它听起来的样子——学生。与招聘软件工程师相比，从大学招聘 SRE 更加困难和专业化。造成这种情况的主要原因是，在大学生申请该职位之前，您首先需要对 SRE 进行教育。在本书中，我们专注于行业招聘。

<!-- English original
<a id="ref-biases"></a>
-->

<a id="ref-biases"></a>

<!-- English original
### Biases
-->

### 认知偏差

<!-- English original
<a id="ref-idm45637755779704"></a><a id="ref-idm45637755778344"></a>Before we go too deep into the interviewing content, it is important to recognize that we are all humans and thus have biases. We do not cover how to avoid all biases within this chapter. However, we do call out two specific ways to combat biases that organizations starting to build out SRE teams should seek to implement. The first is to do a blind résumé review, and the second is to standardize your hiring processes. Both of these are simple enough tweaks to existing processes or are simply best practices for building a new interview process.
-->

<a id="ref-idm45637755779704"></a><a id="ref-idm45637755778344"></a>在我们深入采访内容之前，重要的是要认识到我们都是人类，因此有偏见。我们不讨论如何避免本章中的所有偏见。然而，我们确实提出了两种具体的方法来对抗开始组建 SRE 团队的组织应该寻求实施的偏见。第一个是做一个盲目的简历审查，第二个是标准化你的招聘流程。这两个过程对现有流程进行了足够的调整，或者只是构建新面试流程的最佳实践。

<!-- English original
<a id="ref-idm45637755769176"></a><a id="ref-idm45637755768104"></a>Blind résumé review means that you are attempting to remove biases from the résumé review by obfuscating identifying information within the résumé. You will need to understand what matters to your organization and calibrate the blind review process accordingly.
-->

<a id="ref-idm45637755769176"></a><a id="ref-idm45637755768104"></a>盲人简历审查意味着您试图通过混淆简历中的识别信息来消除简历审查中的偏见。您需要了解对您的组织很重要的事情，并相应地校准盲人审查流程。

<!-- English original
Helping you to standardize the hiring process is a goal of this chapter. By the end of this chapter you will have learned a systematic way of evaluating candidates, both at scale as well as for a limited number of positions.
-->

帮助您标准化招聘过程是本章的目标。在本章结束时，您将学习一种系统的方式来评估候选人，无论是在规模上还是在有限数量的职位上。

<!-- English original
At the end of this chapter, there are links to further reading on the topic of conscious and unconscious biases.
-->

在本章的结尾，有关于有意识和无意识偏见主题的进一步阅读的链接。

<!-- English original
<a id="ref-funnel"></a>
-->

<a id="ref-funnel"></a>

<!-- English original
### The Funnel
-->

### 漏斗

<!-- English original
<a id="ref-idm45637755772088"></a><a id="ref-idm45637755770760"></a><a id="ref-idm45637755775656"></a>Most companies think of hiring as a funnel that has stages through which candidates pass until they either fall out at a given stage or receive an offer. [Figure 2-1](#ref-hiring_funnel) illustrates what a typical funnel looks like.
-->

<a id="ref-idm45637755772088"></a><a id="ref-idm45637755770760"></a><a id="ref-idm45637755775656"></a>大多数公司认为招聘是一个漏斗，候选人要经历的阶段经过，直到他们在给定阶段失败或收到报价。[图 2-1](#ref-hiring_funnel) 说明了典型漏斗的外观。

<!-- English original
<a id="ref-hiring_funnel"></a>
-->

<a id="ref-hiring_funnel"></a>

<!-- English original
![The hiring funnel.](assets/ssre_0201.png)
-->

![招聘漏斗。](assets/ssre_0201.png)

<!-- English original
<em>Figure 2-1. The hiring funnel</em>
-->

<em>图 2-1　招聘漏斗</em>

<!-- English original
Let’s take a look at the individual steps involved:
-->

让我们来看看所涉及的各个步骤：

<!-- English original
1. Pre-interview chats
2. Recruiter screen
3. Phone screen
4. Onsite interview
5. Evaluation
6. Take-home questions
7. Additional evaluation
8. Reference checks
9. Selling candidates
10. Offer out
11. Offer accepted
-->

1. 面试前聊天
2. 招聘人员屏幕
3. 手机屏幕
4. 现场采访
5. 评价
6. 带回家的问题
7. 附加评估
8. 参考检查
9. 卖候选人
10. 提供
11. 接受报价

<!-- English original
Each of these stages serves a unique purpose. Measuring the stages of the funnel will help you to refine the process and hire world-class candidates. What and how you measure is a topic for another book. What’s important here is that you know the funnel exists and some of its basic stages.<a id="ref-idm45637755755096"></a>
-->

这些阶段中的每一个都有一个独特的目的。衡量漏斗的阶段将帮助您完善流程并聘请世界一流的候选人。什么以及如何衡量是另一本书的主题。这里重要的是您知道漏斗的存在及其一些基本阶段。<a id="ref-idm45637755755096"></a>

<!-- English original
<a id="ref-sre_funnels"></a>
-->

<a id="ref-sre_funnels"></a>

<!-- English original
## SRE Funnels
-->

## SRE 漏斗

<!-- English original
<a id="ref-ch02.html3"></a>Now that you know what a funnel is, there are three major areas that are crafted specifically for hiring SREs: the phone screen, onsite interviews, and take-home questions. This section lays out the purpose of each area and what technical and cultural areas it covers. The content of the interview and stages will differ between companies and is not meant to be a prescriptive formula to recruiting. As with all areas related to talent within your organization, you should apply the lens that your organization requires.
-->

<a id="ref-ch02.html3"></a>既然您知道什么是漏斗，那么有三个主要领域是专门为招聘 SRE 而设计的：电话屏幕、现场面试和带回家的问题。本节列出了每个地区的目的以及它所涵盖的技术和文化领域。面试和阶段的内容在公司之间会有所不同，并不是招聘的规定性公式。与组织内与人才相关的所有领域一样，您应该应用您组织所需的视角。

<!-- English original
<a id="ref-phone_screens"></a>
-->

<a id="ref-phone_screens"></a>

<!-- English original
### Phone Screens
-->

### 电话初筛

<!-- English original
<a id="ref-idm45637755748408"></a><a id="ref-idm45637755746728"></a><a id="ref-idm45637755745304"></a>Before you bring a candidate on site, it is important to get some basic signal with respect to motivation, technical aptitude, and general experience. The phone screen is done at the top of the funnel because it can help filter out candidates who will not make it through the interview. This prevents incurring a high expense at later stages, in the candidate’s time as well as your engineering team’s time. Also, you can use the phone screen to touch on a variety of topics to help form a hypothesis of where this engineer would fit or would not fit into your organization. If you are unable to formulate this hypothesis, you might want to walk away after the phone screen.
-->

<a id="ref-idm45637755748408"></a><a id="ref-idm45637755746728"></a><a id="ref-idm45637755745304"></a>在您将候选人带到现场之前，重要的是要获得一些关于动机、技术能力和一般经验的基本信号。电话屏幕在漏斗顶部完成，因为它可以帮助过滤掉无法通过面试的候选人。这可以防止在候选人的时间以及您的工程团队的时间在后期产生高昂的费用。此外，您可以使用手机屏幕触摸各种主题，以帮助形成假设工程师适合或不适合您的组织的假设。如果您无法制定此假设，您可能想在电话屏幕后离开。

<!-- English original
<a id="ref-conducting_a_phone_screen"></a>
-->

<a id="ref-conducting_a_phone_screen"></a>

<!-- English original
#### Conducting a phone screen
-->

#### 进行手机屏幕

<!-- English original
A good format that has been tested at multiple companies is to have phone-screen questions that are specific and concrete enough that the candidate is able to get to a solution within 20 minutes. For example, having a coding and a process or troubleshooting question allows you to determine someone’s technical breadth and experience.
-->

已经在多家公司测试过的一个很好的格式是有足够具体和具体的电话屏幕问题，让候选人能够在 20 分钟内找到解决方案。例如，有一个编码和过程或故障排查问题可以让你确定某人的技术广度和经验。

<!-- English original
Coding, which is pragmatic and simple enough to do in a shared online coding tool, works well and usually results in reasonable signal regarding the candidate’s technical depth.
-->

在共享的在线编码工具中进行的编码是务实和简单的，它工作得很好，通常会产生关于候选人技术深度的合理信号。

<!-- English original
Troubleshooting or process questions should aim at understanding how the candidate reasons through problems that do not involve code. A simple rule of thumb can be aiming for two 20-minute questions along with a 10- to 15-minute discussion about the role, company, and expectations; this combination typically fills a one-hour phone screen.
-->

故障排查或处理问题应旨在了解候选人如何通过不涉及代码的问题进行推理。一个简单的经验法则可以是针对两个 20 分钟的问题以及关于角色、公司和期望的 10 到 15 分钟的讨论；这种组合通常填满一小时的电话屏幕。

<!-- English original
You will want to have a few phone-screen questions in your tool chest and be willing to pivot depending on the candidate’s experience. Having an easy question that allows you to keep the conversation going is perfectly fine at this stage.
-->

您将希望在您的工具箱中有一些手机屏幕问题，并愿意根据候选人的经验进行调整。在这个阶段，有一个简单的问题可以让你保持对话的进行非常好。

<!-- English original
It’s important that the candidate walks away from the conversation with a positive view of your organization, even if you are not moving on to the next stage.
-->

即使您没有进入下一个阶段，候选人也必须以积极的态度离开对话，这一点很重要。

<!-- English original
<a id="ref-onsite_interview"></a>
-->

<a id="ref-onsite_interview"></a>

<!-- English original
### The Onsite Interview
-->

### 现场面试

<!-- English original
<a id="ref-idm45637755737800"></a><a id="ref-idm45637755739912"></a><a id="ref-idm45637755738568"></a>Before you bring a candidate into your office to interview, you should formulate an explicit hypothesis around the candidate. This allows you to do the following:
-->

<a id="ref-idm45637755737800"></a><a id="ref-idm45637755739912"></a><a id="ref-idm45637755738568"></a>在您将候选人带到您的办公室面试之前，您应该围绕候选人制定明确的假设。这允许您执行以下操作：

<!-- English original
- Set expectations for the interview panel
- Fully understand what your organization is looking to hire
- Craft an interview loop that will fairly evaluate the candidate
-->

- 设定面试小组的期望
- 充分了解您的组织正在招聘什么
- 制定一个面试循环，以公平评估候选人

<!-- English original
A good hypothesis will include the expected seniority, growth path, and leadership skill set, which you can validate via the interview process. For example:
-->

一个好的假设将包括预期的资历、成长路径和领导技能组合，您可以通过面试过程进行验证。例如：

<!-- English original
> The systems engineering team, which works on Linux automation, is looking to hire a senior engineer with strong distributed systems knowledge that will grow into a technical leader, either formal or informal, of a team of mostly junior engineers.
-->

> 从事 Linux 自动化工作的系统工程团队正在寻求聘请具有强大分布式系统知识的高级工程师，这些工程师将成长为一个主要由初级工程师组成的团队的正式或非正式的技术领导者。

<!-- English original
Teasing this apart, you can identify what the team is looking for in a candidate:
-->

分开这一点，您可以确定团队在候选人中寻找的内容：

<!-- English original
- Senior engineer
- Systems knowledge
- Distributed systems
- Technical leadership
- Mentorship
-->

- 高级工程师
- 系统知识
- 分布式系统
- 技术领导
- 指导

<!-- English original
Taking this data and combining it with other baseline requirements that you might have, such as coding, you can create an interview loop that accurately evaluates the candidate for the role. In this case, to evaluate these skills, you want to understand the candidate’s working knowledge of Linux, how that person operates distributed systems, and how well they can mentor and set technical direction on a team as well as whether the candidate possesses the baseline coding requirement.
-->

获取这些数据并将其与您可能具有的其他基线要求（例如编码）相结合，您可以创建一个面试循环，准确评估候选人的角色。在这种情况下，为了评估这些技能，您需要了解候选人的 Linux 工作知识、该人员如何操作分布式系统，以及他们对团队的指导和设定技术方向以及候选人是否具备基线编码要求。

<!-- English original
A good loop for a candidate that is being evaluated for that hypothesis would include the following:
-->

对于正在评估该假设的候选人，一个好的循环将包括以下内容：

<!-- English original
- Two medium-to-difficult coding questions that involve understanding of system designs
- Deep dive or architecture
- A focused interview on leadership, mentorship, and working with others
-->

- 两个涉及系统设计理解的中难编码问题
- 深度潜水或建筑
- 专注于领导力、指导和与他人合作的面试

<!-- English original
<a id="ref-coding_and_system_questions"></a>
-->

<a id="ref-coding_and_system_questions"></a>

<!-- English original
#### Coding and system questions
-->

#### 编码和系统问题

<!-- English original
<a id="ref-idm45637755718920"></a>Good questions that can test coding and systems tend to be those that are real world and are bounded by your organization’s size against a scaling factor of 10. For example, consider the following question:
-->

<a id="ref-idm45637755718920"></a>可以测试编码和系统的好问题往往是那些真实世界的问题，并且受组织规模的限制，与 10 的比例因子相结合。例如，考虑以下问题：

<!-- English original
> Design and code a system that can distribute a package in parallel to <em>N</em> servers.
-->

> 设计和编码一个系统，可以将包并行分发到 <em>n</em> 服务器。

<!-- English original
You want to select an <em>N</em> that is realistic for the scenario that you expect the candidate to face. If your organization has 100 servers, it’s realistic to expect it will grow to 1,000 but not 100,000. You will expect the SRE to solve the problem at hand when on the job, so ask the question in a way that is realistic for the working environment.
-->

您要选择一个 <em>N</em>，这对于您希望候选人面临的场景是现实的。如果您的组织有 100 台服务器，那么预计它将增长到 1,000 而不是 100,000 是现实的。您将期望 SRE 在工作时解决手头的问题，因此请以对工作环境现实的方式提出问题。

<!-- English original
<a id="ref-deep_dives_and_architecture_questions"></a>
-->

<a id="ref-deep_dives_and_architecture_questions"></a>

<!-- English original
#### Deep dives and architecture questions
-->

#### 深度潜水和建筑问题

<!-- English original
<a id="ref-idm45637755715384"></a>Deep dives and architecture test similar attributes of a candidate—namely, their ability to reason about technical trade-offs. However, you will want to set up the interviews in a slightly different way. Deep dives tend to work better when you ask the candidate to select the space ahead of time. This allows you to place an engineer with the candidate who has thought about the problem ahead of time. Architecture questions do not require this advance preparation. However, similar to the coding question, you want to set bounding parameters. An example of a bounding parameter can be to specify an initial scale and then increase the scale at various stages. By starting small, you can assess attributes of the candidate, such as their bias toward simple versus complex solutions as well as how they think about trade-offs at each stage of the problem.
-->

<a id="ref-idm45637755715384"></a>深度潜水和架构测试候选人的相似属性——即他们对技术权衡进行推理的能力。但是，您会希望以稍微不同的方式设置采访。当您要求候选人提前选择空间时，深度潜水往往会更好。这允许您提前考虑问题的候选人放置工程师。架构问题不需要提前准备。但是，与编码问题类似，您要设置边界参数。边界参数的一个示例可以是指定初始比例，然后在各个阶段增加比例。通过从小处着手，您可以评估候选人的属性，例如他们对简单与复杂解决方案的偏见，以及他们如何看待问题的每个阶段的权衡。

<!-- English original
<a id="ref-cultural_interviews"></a>
-->

<a id="ref-cultural_interviews"></a>

<!-- English original
#### Cultural interviews
-->

#### 文化采访

<!-- English original
<a id="ref-idm45637755711112"></a><a id="ref-idm45637755707992"></a>All cultural fit interviews are a way of ascertaining how well a candidate will fit into your organization’s cultural value system. This is not a “would I like to hang out with this person?” interview. Rather, it is a properly crafted set of questions that dig into the way an engineer works with others, whether the person focuses on the right areas, and whether they are able to articulate problems.
-->

<a id="ref-idm45637755711112"></a><a id="ref-idm45637755707992"></a>所有文化契合面试都是确定候选人在您组织的文化价值体系中的适应程度的一种方式。这不是“我想和这个人一起出去玩吗？” 采访。相反，它是一组精心设计的问题，深入研究工程师与他人合作的方式，该人是否专注于正确的领域，以及他们是否能够阐明问题。

<!-- English original
Cultural fit can even offset technical weaknesses depending on the size and structure of your organization. For example, an extremely talented engineer who cannot operate in a large company might be a pass, whereas someone who understands organizational leverage but has small technical gaps might be much more valuable at scale. You can determine this fit by posing questions that dig into the candidate’s working style, such as asking for examples of how the person approached a certain project and what reflections and learnings they took from the experience. Good candidates will typically be able to articulate the “why’s” behind their thought process and what they would do differently given your environment.
-->

根据组织的规模和结构，文化契合甚至可以抵消技术弱点。例如，一个非常有才华的工程师，不能在大公司工作，可能是通行证，而了解组织杠杆但存在较小技术差距的人可能在大规模上更有价值。您可以通过提出深入研究候选人工作方式的问题来确定这种合适性，例如询问该人如何处理某个项目以及他们从经验中获得的反思和学习的示例。优秀的候选人通常能够阐明他们的思维过程背后的“原因”，以及他们会在你的环境中做些什么不同的事情。

<!-- English original
<a id="ref-take-home_questions"></a>
-->

<a id="ref-take-home_questions"></a>

<!-- English original
### Take-Home Questions
-->

### 带回家完成的面试题

<!-- English original
<a id="ref-idm45637755693912"></a><a id="ref-idm45637755692328"></a>Occasionally, you will have a scenario in which you want to get additional technical signal after you have looked at the interview feedback. You can choose to have the candidate return for another technical interview or use a take-home question. Take-home questions have positives and negatives. Let’s explore both before examining what makes a good take-home question.
-->

<a id="ref-idm45637755693912"></a><a id="ref-idm45637755692328"></a>偶尔，您会在查看面试反馈后获得额外的技术信号的场景。您可以选择让候选人返回另一个技术面试或使用带回家的问题。带回家的问题有正面和负面。让我们在研究什么是一个好的带回家的问题之前先探索一下。

<!-- English original
On the positive side, take-home questions allow a candidate to fully showcase their ability to write software in a more real-world scenario. The candidate has access to their own development environment, access to their favorite search engine, and the ability to pace themselves. All of this results in much higher signal, including aspects around collaboration via clarifying questions, if needed, with the proctor.
-->

从积极的方面来说，带回家的问题允许候选人充分展示他们在更现实的场景中编写软件的能力。候选人可以访问他们自己的开发环境，访问他们最喜欢的搜索引擎，以及调整自己的能力。所有这些都会导致更高的信号，包括通过与监考人员澄清问题（如果需要）进行协作的方面。

<!-- English original
However, take-home questions are not without drawbacks. The major disadvantages of take-home questions involve the time commitment required of both the candidate and an engineer from your company. A typical scenario requires a three-day window for both parties to be available and will delay the potential offer. You should be very judicious in the use of a take-home question.
-->

然而，带回家的问题并非没有缺点。带回家的问题的主要缺点是候选人和贵公司的工程师所需的时间承诺。一个典型的场景需要双方提供三天的时间窗口，并将延迟潜在的报价。你应该非常明智地使用一个带回家的问题。

<!-- English original
Good take-home questions should be built in a way that can provide signal for the area or areas for which you lacked signal from the initial interviews. At this stage of the funnel, you will have very few candidates, and it will also be hard to calibrate your organization on the questions. To counteract this, having another hypothesis on what the take-home will validate is very important. It is equally important to not discount the onsite interview if parts of the take-home are not on par with the onsite. Remember, you are looking to validate something you did <em>not</em> get signal on during the initial onsite interview.
-->

好的带回家的问题应该以一种可以为您缺乏初步采访信号的区域提供信号的方式构建。在漏斗的这个阶段，你的候选人很少，而且很难在问题上校准你的组织。为了抵消这一点，对带回家的内容进行另一个假设非常重要。如果带回家的部分与现场不相称，同样重要的是不要打折现场面试。请记住，您希望验证您所做的事情 <em>not</em> 在最初的现场面试中获得信号。

<!-- English original
<a id="ref-advice_for_hiring_managers"></a>
-->

<a id="ref-advice_for_hiring_managers"></a>

<!-- English original
### Advice for Hiring Managers
-->

### 给招聘经理的建议

<!-- English original
<a id="ref-idm45637755698856"></a>The hiring manager, or the person responsible for staffing the role, has three major responsibilities during the interview process:
-->

<a id="ref-idm45637755698856"></a>在面试过程中，招聘经理或负责人员配备的人有三大职责：

<!-- English original
- Building the hypothesis (covered in [“The Onsite Interview”](#ref-onsite_interview))
- Convincing or selling the candidate to join your organization
- Knowing when to walk away from a candidate
-->

- 建立假设（在[“现场访谈”中涵盖](#ref-onsite_interview)）
- 说服或出售候选人加入您的组织
- 知道何时离开候选人

<!-- English original
<a id="ref-selling_candidates"></a>
-->

<a id="ref-selling_candidates"></a>

<!-- English original
#### Selling candidates
-->

#### 卖候选人

<!-- English original
<a id="ref-idm45637755687944"></a>From the first minute you meet and talk to a candidate, you should be selling them on your organization. How you do this will vary from person to person. You want to know the answer to three questions in order to to effectively sell a candidate:
-->

<a id="ref-idm45637755687944"></a>从您与候选人见面并与候选人交谈的第一分钟，您就应该在您的组织中出售他们。你如何做到这一点会因人而异。您想知道三个问题的答案，以便有效地推销候选人：

<!-- English original
- What motivates the candidate?
- What is their value system?
- What type of environment brings out their strengths?
-->

- 是什么激励候选人？
- 他们的价值体系是什么？
- 什么样的环境能发挥他们的优势？

<!-- English original
By understanding these dimensions, you can craft a compelling narrative for a candidate to join your organization.
-->

通过了解这些维度，您可以为候选人加入您的组织制定一个引人注目的叙述。

<!-- English original
<a id="ref-walking_away"></a>
-->

<a id="ref-walking_away"></a>

<!-- English original
#### Walking away
-->

#### 正在走开

<!-- English original
<a id="ref-idm45637755683672"></a>Walking away from a candidate is one of the hardest things to do during the process. You, and potentially your team and organization, will have made a time and emotional investment into a candidate. Walking away is also something that can occur at any stage, not just after you decide to pass because of interview performance.
-->

<a id="ref-idm45637755683672"></a>离开候选人是这个过程中最难做的事情之一。您，可能是您的团队和组织，将对候选人进行时间和情感投资。走开也是任何阶段都可能发生的事情，而不仅仅是在你因为面试表现而决定通过之后。

<!-- English original
The core reason for walking away from a candidate comes down to organizational fit. Each time you learn something new about a candidate is an opportunity to reevaluate. Just as in engineering, the hiring process is about trade-offs. A perfect candidate might demand a salary that you cannot afford, or they might have the perfect technical skills but none of the leadership skills you are looking for. Walking away is hard, but know that making the wrong hire is almost always worse in the long run. Optimize your pipeline to avoid false positives. If you are willing to take risks, be explicit and have a strong performance management program in place.
-->

离开候选人的核心原因归结为组织契合度。每次您了解候选人的新知识时，都是重新评估的机会。就像在工程中一样，招聘过程是关于权衡的。一个完美的候选人可能会要求你买不起的薪水，或者他们可能拥有完美的技术技能，但没有你正在寻找的领导技能。走开很难，但要知道从长远来看，错误的雇佣几乎总是更糟。优化您的管道以避免误报。如果您愿意承担风险，请明确并制定强大的绩效管理计划。

<!-- English original
<a id="ref-final_thoughts_on_interviewing_sres"></a>
-->

<a id="ref-final_thoughts_on_interviewing_sres"></a>

<!-- English original
## Final Thoughts on Interviewing SREs
-->

## 关于面试 SRE 的最终想法

<!-- English original
People form the backbone of your organization, and you should use your interviewing process to ensure that you have found the very best people for your organization. Be prepared to take risks and place bets on people just as you would if they were internal to your organization, because you will never know everything you want to know in such a short time with a candidate. This is an imperfect process attempting to get a perfect output, and thus you will need to iterate and be open-minded as well as take risks.
-->

人是组织的支柱，你应该使用你的面试过程来确保你找到了最适合你的组织的人。准备好冒险，像在你的组织内部一样对人们下注，因为在这么短的时间内你永远不会知道你想知道的一切与候选人在一起。这是一个试图获得完美输出的不完美过程，因此您需要迭代和思想开放以及冒险。

<!-- English original
At the end of the day, even if you decide to not make an offer based on the interview performance, make sure that the candidate walks away feeling the process was fair and they had a good experience.<a id="ref-idm45637755674024"></a> Wouldn’t that be what you would want if you were in their shoes?<a id="ref-idm45637755675736"></a><a id="ref-idm45637755676136"></a>
-->

归根结底，即使您决定不根据面试表现提出报价，也要确保候选人离开时觉得过程是公平的，并且他们有很好的经验。<a id="ref-idm45637755674024"></a> 如果你穿上他们的鞋子，那不是你想要的吗？<a id="ref-idm45637755675736"></a><a id="ref-idm45637755676136"></a>

<!-- English original
<a id="ref-further_reading_ch02"></a>
-->

<a id="ref-further_reading_ch02"></a>

<!-- English original
## Further Reading
-->

## 延伸阅读

<!-- English original
- [Hiring Site Reliability Engineers](https://www.usenix.org/system/files/login/articles/login_june_07_jones.pdf)
- [7 Practical Ways to Reduce Bias in Your Hiring Process](https://hbr.org/2017/06/7-practical-ways-to-reduce-bias-in-your-hiring-process)
- [Hiring Your First SRE](https://sreally.com/hiring-your-first-sre-bdda38ee175d)
-->

- [聘请 SRE 工程师](https://www.usenix.org/system/files/login/articles/login_june_07_jones.pdf)
- [减少招聘过程中偏见的 7 种实用方法](https://hbr.org/2017/06/7-practical-ways-to-reduce-bias-in-your-hiring-process)
- [雇用您的第一个 SRE](https://sreally.com/hiring-your-first-sre-bdda38ee175d)

<!-- English original
<a id="ref-idm45637755665704"></a>
-->

<a id="ref-idm45637755665704"></a>

<!-- English original
## Contributor Bio
-->

## 贡献者经历

<!-- English original
Andrew Fong is an engineering director at Dropbox. He is also one of the first members of the SRECon steering committee and helped cochair the inaugural conferences. He has spent his career in infrastructure at companies such as AOL, YouTube/Google, and Dropbox.
-->

Andrew Fong 是 Dropbox 的工程总监。他也是 SRECON 指导委员会的首批成员之一，并帮助共同主持就职会议。他的职业生涯曾在 AOL、YouTube/Google 和 Dropbox 等公司从事基础设施工作。
