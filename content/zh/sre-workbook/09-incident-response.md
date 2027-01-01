{
  "title": "第 9 章 事件响应",
  "heading": "第 9 章 事件响应",
  "weight": 18,
  "translationKey": "sre-workbook/09-incident-response",
  "source": "https://learning.oreilly.com/library/view/the-site-reliability/9781492029496/ch09.html",
  "previous": "08-on-call",
  "following": "10-postmortem-culture-learning-from-failure"
}

> **机器翻译**：本页为机器翻译初稿，部分内容已校订。

<!-- English original
# Chapter 9. Incident Response
-->

<!-- English original
<a id="ref-incident_response"></a>
-->

<a id="ref-incident_response"></a>

<!-- English original
<em>By Jennifer Mace, Jelena Oertel, Stephen Thorne,<br> and Arup Chakrabarti (PagerDuty)<br> with Jian Ma and Jessie Yang</em>
-->

<em>作者：Jennifer Mace, Jelena Oertel, Stephen Thorne,<br> and Arup Chakrabarti (PagerDuty)<br> 协作：Jian Ma and Jessie Yang</em>

<!-- English original
Everyone wants their services to run smoothly all the time, but we live in an imperfect world in which outages <em>do</em> occur.<a id="ref-ix_incres"></a> What happens when a not-so-ordinary, urgent problem requires multiple individuals or teams to resolve it? You are suddenly faced with simultaneously managing the incident response and resolving the problem.
-->

人人都希望服务始终平稳运行，但现实并不完美，服务中断<em>确实</em>时有发生。<a id="ref-ix_incres"></a>如果遇到一个不寻常的紧急问题，需要多人甚至多个团队协作才能解决，会怎么样？这时，你突然得同时做好两件事，既要协调事件响应，又要解决问题本身。

<!-- English original
Resolving an incident means mitigating the impact and/or restoring the service to its previous condition. Managing an incident means coordinating the efforts of responding teams in an efficient manner and ensuring that communication flows both between the responders and to those interested in the incident’s progress. Many tech companies, including Google, have adopted and adapted best practices for managing incidents from emergency response organizations, which have been using these practices for many years.
-->

解决事件，是指采取止血措施减轻影响，或将服务恢复到先前的状态，也可能两者都要做。管理事件，则是指高效协调各响应团队的工作，确保响应人员之间沟通顺畅，也让关心事件进展的人及时了解情况。应急响应机构在长期实践中积累了许多管理事件的好办法，包括 Google 在内的许多科技公司都借鉴了这些做法，并根据自身情况加以调整。

<!-- English original
The basic premise of incident management is to respond to an incident in a structured way. Large-scale incidents can be confusing; a structure that teams agree on beforehand can reduce chaos. Formulating rules about how to communicate and coordinate your efforts <em>before</em> disaster strikes allows your team to concentrate on resolving an incident when it occurs. If your team has already practiced and familiarized themselves with communication and coordination, they don’t need to worry about these factors during an incident.
-->

事件管理的基本前提是以结构化的方式应对事件。大规模事件可能会令人困惑；团队事先同意的结构可以减少混乱。制定有关如何沟通和协调你的努力的规则 <em>灾难袭击之前</em> 允许你的团队在事件发生时专注于解决事件。如果你的团队已经练习并熟悉了沟通和协调，他们就不需要在事件中担心这些因素。

<!-- English original
Setting up an incident response process doesn’t need to be a daunting task. <a id="ref-idm140087956271456"></a>There are a number of widely available resources that can provide some guidance, such as [Managing Incidents](http://bit.ly/2J7G0qt) in the first SRE Book. The basic principles of incident response include the following:
-->

设置事件响应流程不需要是一项艰巨的任务。<a id="ref-idm140087956271456"></a>有许多广泛可用的资源可以提供一些指导，例如[管理事件](http://bit.ly/2J7G0qt) 在第一本 SRE 书中。事件响应的基本原则包括：

<!-- English original
- Maintain a clear line of command.
- Designate clearly defined roles.
- Keep a working record of debugging and mitigation as you go.
- Declare incidents early and often.
-->

- 保持清晰的指挥线。
- 指定明确定义的角色。
- 边处理边记录调试过程和止血措施。
- 提早并经常宣布事件。

<!-- English original
This chapter shows how incident management is set up at Google and PagerDuty, and gives examples of where we got this process right and where we didn’t. The simple checklist in [“Putting Best Practices into Practice”](#ref-putting_best_practices_into_practice) can help you get started on creating your own incident response practice, if you don’t already have one.
-->

本章展示了如何在 Google 和 PagerDuty 中设置事件管理，并举例说明了我们在哪里正确完成了此过程以及我们没有完成的位置。[“将最佳实践付诸实践”](#ref-putting_best_practices_into_practice) 中的简单清单可以帮助你开始创建自己的事件响应实践，如果你还没有的话。

<!-- English original
<a id="ref-incident_management_at_google"></a>
-->

<a id="ref-incident_management_at_google"></a>

<!-- English original
<a id="sec-1"></a>
-->

<a id="sec-1"></a>

<!-- English original
## Incident Management at Google
-->

## Google 的事件管理

<!-- English original
Incident response provides a system for responding to and managing an incident. A framework and<a id="ref-ix_incresG"></a> set of defined procedures allow a team to respond to an incident effectively and scale up their response. Google’s incident response system is based on the [Incident Command System (ICS)](http://bit.ly/2Jcs6Dq).
-->

事件响应提供了一个响应和管理事件的系统。一个框架和 <a id="ref-ix_incresG"></a> 一组定义的程序允许团队有效地响应事件并扩大他们的响应范围。Google 的事件响应系统基于 [事件指挥系统（ICS）](http://bit.ly/2Jcs6Dq)。

<!-- English original
<a id="ref-incident_command_system"></a>
-->

<a id="ref-incident_command_system"></a>

<!-- English original
<a id="sec-2"></a>
-->

<a id="sec-2"></a>

<!-- English original
### Incident Command System
-->

### 事件指挥系统

<!-- English original
ICS was established in 1968 by firefighters as a way to manage wildfires. <a id="ref-idm140087956261088"></a>This framework provides <a id="ref-idm140087956261888"></a>standardized ways to communicate and fill clearly specified roles during an incident. Based upon the success of the model, companies later adapted ICS to respond to computer and system failures. This chapter explores two such frameworks: [PagerDuty’s Incident Response process](http://bit.ly/2JlldDs) and Incident Management At Google ([IMAG](http://bit.ly/2J7G0qt)).
-->

ICS 由消防员于 1968 年成立，旨在管理野火。<a id="ref-idm140087956261088"></a>此框架提供了<a id="ref-idm140087956261888"></a>在事件中进行明确指定角色的沟通和填补的标准化方式。基于该模型的成功，公司后来调整了 IC 以应对计算机和系统故障。本章探讨了两个这样的框架：[PagerDuty 的事件响应过程](http://bit.ly/2JlldDs) 和 Google 的事件管理（[imag](http://bit.ly/2J7G0qt)）。

<!-- English original
Incident response frameworks have three common goals, also known as the “three Cs” (3Cs) of <a id="ref-idm140087956255536"></a>incident<a id="ref-idm140087956257296"></a> management:
-->

各种事件响应框架都有三个共同目标，合称<a id="ref-idm140087956255536"></a>事件<a id="ref-idm140087956257296"></a>管理的“3C”。

<!-- English original
- <em>Coordinate</em> response<a id="ref-idm140087956252832"></a> effort.
- <em>Communicate</em> between incident responders, within the organization, and to the outside world.<a id="ref-idm140087956248912"></a>
- Maintain <em>control</em> over the incident response.
-->

- <em>协调</em>响应<a id="ref-idm140087956252832"></a>工作（Coordinate）。
- <em>沟通</em>（Communicate），确保响应人员之间、组织内部以及组织与外界之间的信息畅通。<a id="ref-idm140087956248912"></a>
- 始终<em>掌控</em>事件响应的进程（Control）。

<!-- English original
When something goes wrong with incident response, the culprit is likely in one of these areas. Mastering the 3Cs is essential for effective incident response.
-->

事件响应一旦出了问题，原因很可能就在这三方面之一。要有效应对事件，就必须掌握这三个要领。

<!-- English original
<a id="ref-main_roles_in_incident_response"></a>
-->

<a id="ref-main_roles_in_incident_response"></a>

<!-- English original
<a id="sec-3"></a>
-->

<a id="sec-3"></a>

<!-- English original
### Main Roles in Incident Response
-->

### 事件响应的主要角色

<!-- English original
The main roles in incident response are the Incident Commander (IC), Communications Lead (CL), and Operations or Ops Lead (OL). <a id="ref-idm140087956243584"></a>IMAG organizes these roles into a hierarchy: the IC leads the incident response, and the CL and OL report to the IC. <a id="ref-idm140087956244736"></a><a id="ref-idm140087956242160"></a>
-->

事件响应有三个主要角色，分别是事件指挥官（IC）、沟通负责人（CL）和运维负责人（OL）。<a id="ref-idm140087956243584"></a>IMAG 为这三个角色规定了明确的指挥关系。IC 领导事件响应工作，CL 和 OL 向 IC 汇报。 <a id="ref-idm140087956244736"></a><a id="ref-idm140087956242160"></a>

<!-- English original
When disaster strikes, the person who declares the incident typically steps into the IC role and directs the high-level state of the incident. The IC concentrates on the 3Cs and does the following:
-->

发生重大故障时，通常由宣布事件发生的人担任 IC，统筹整个事件的处置。IC 围绕 3C 开展以下工作。

<!-- English original
- Commands and <em>coordinates</em> the incident response, delegating roles as needed. By default, the IC assumes all roles that have not been delegated yet.
- <em>Communicates</em> effectively.
- Stays in <em>control</em> of the incident response.
- Works with other responders to resolve the incident.
-->

- 指挥和<em>协调</em>事件响应工作，按需将各项职责分配给其他人。尚未分配出去的职责默认由 IC 承担。
- <em>沟通</em>时确保信息有效传达。
- 始终<em>掌控</em>事件响应的进程。
- 与其他响应人员一起解决问题。

<!-- English original
The IC may either hand off their role to someone else and assume the OL role, or assign the OL role to someone else. The OL works to respond to the incident by applying operational tools to mitigate or resolve the incident.
-->

事件指挥官（IC）可以把指挥职责交给他人，自己担任运维负责人（OL），也可以指定其他人担任 OL。OL 负责使用运维工具止血或解决问题。

<!-- English original
While the IC and OL work on mitigating and resolving the incident, the CL is the public face of the incident response team. The CL’s main duties include providing periodic updates to the incident response team and stakeholders, and managing inquiries about the incident.
-->

IC 和 OL 忙于止血和解决问题时，沟通负责人（CL）代表事件响应团队对外沟通。CL 的主要职责是定期向响应团队和利益相关方通报进展，并处理有关事件的咨询。

<!-- English original
Both the CL and OL may lead a team of people to help manage their specific areas of incident response. These teams can expand or contract as needed. If the incident becomes small enough, the CL role can be subsumed back into the IC role.<a id="ref-idm140087956229520"></a>
-->

CL 和 OL 都可以各自带领一支团队，负责相应领域的事件响应工作。团队规模可以按需调整。当事件规模缩小到一定程度时，IC 可以重新兼任 CL。<a id="ref-idm140087956229520"></a>

<!-- English original
<a id="ref-case_studies-id00039"></a>
-->

<a id="ref-case_studies-id00039"></a>

<!-- English original
<a id="sec-4"></a>
-->

<a id="sec-4"></a>

<!-- English original
## Case Studies
-->

## 案例研究

<!-- English original
The following four large-scale incidents illustrate how incident response works in practice. Three of these case studies are from Google, and the last is a case study from PagerDuty, which provides perspective on how other organizations use ICS-derived frameworks. The Google examples start with an incident that wasn’t managed effectively, and progress to incidents that were managed well.
-->

下面通过四起大规模事件，看看事件响应在实践中是如何运作的。前三个案例来自 Google，从一起管理不善的事件讲起，接下来是管理得当的案例。最后一个案例来自 PagerDuty，展示了其他组织如何使用从 ICS 演变而来的框架。

<!-- English original
<a id="ref-case_study_1_software_bugem_dashthe_light"></a>
-->

<a id="ref-case_study_1_software_bugem_dashthe_light"></a>

<!-- English original
<a id="sec-5"></a>
-->

<a id="sec-5"></a>

<!-- English original
### Case Study 1: Software Bug—The Lights Are On but No One’s (Google) Home
-->

### 案例一：软件缺陷——灯亮着，Google Home 却没反应

<!-- English original
This example shows how failing to declare <a id="ref-ix_increscsGH"></a>an incident early <a id="ref-ix_GHcs"></a>on can leave a team without the tools to respond to an incident quickly and efficiently. While this incident was resolved without major calamity, early escalation would have produced a quicker, more organized response, and a better outcome.
-->

此示例显示未能提前声明 <a id="ref-ix_increscsGH"></a> 事件 <a id="ref-ix_GHcs"></a> 会如何使团队无法快速有效地响应事件。虽然这一事件在没有重大灾难的情况下得到解决，但早期的升级会产生更快、更有组织的反应和更好的结果。

<!-- English original
<a id="ref-context"></a>
-->

<a id="ref-context"></a>

<!-- English original
<a id="sec-6"></a>
-->

<a id="sec-6"></a>

<!-- English original
#### Context
-->

#### 背景

<!-- English original
Google Home is a smart speaker and home assistant that responds to voice commands. The voice commands interact with Google Home’s software, which is called Google Assistant.
-->

Google Home 是一款智能音箱和家庭助手，可响应语音命令。语音命令与 Google Home 的软件（称为 Google Assistant）交互。

<!-- English original
Interacting with Google Home starts when a user says a <em>hotword</em>, a given phrase that triggers Google Assistant. Multiple users can use the same Google Home device by training the assistant to listen for a given hotword. The hotword model that identifies speakers is trained on the client, but the training data (i.e., the speaker recognition files) is stored on the server. The server handles bidirectional streaming of data. To handle overload during busy times, the server has a quota policy for Google Assistant. In order to protect servers from overly large request values, the quota limit is significantly higher than the baseline usage for Google Assistant on a given device.
-->

当用户说出 <em>Hotword</em> 时，与 Google Home 的交互开始，这是一个触发 Google Assistant 的短语。多个用户可以通过训练助手来监听给定的热词来使用同一个 Google Home 设备。识别说话者的 HotWord 模型在客户端上进行了训练，但训练数据（即说话者识别文件）存储在服务器上。服务器处理双向数据流。要在繁忙时间处理过载，服务器有 Google Assistant 的配额政策。为了保护服务器免受过大的请求值，配额限制明显高于给定设备上 Google 助理的基准使用情况。

<!-- English original
A bug in Google Assistant version 1.88 caused <a id="ref-idm140087956220192"></a>speaker recognition files to be fetched 50 times more often than expected, exceeding this quota. Initially, Google Home users in the central United States experienced only small traffic losses. As the rollout increased progressively to all Google Home devices, however, users lost half of their requests during the weekend of June 3, 2017.
-->

Google Assistant 1.88 版本中的一个错误导致 <a id="ref-idm140087956220192"></a> 扬声器识别文件的获取频率比预期的要多 50 倍，超过了此配额。最初，美国中部的 Google Home 用户仅经历了少量的流量损失。然而，随着对所有 Google Home 设备的发布逐步增加，用户在 2017 年 6 月 3 日的周末失去了一半的请求。

<!-- English original
<a id="ref-incident"></a>
-->

<a id="ref-incident"></a>

<!-- English original
<a id="sec-7"></a>
-->

<a id="sec-7"></a>

<!-- English original
#### Incident
-->

#### 事件经过

<!-- English original
At 11:48 a.m. PST on Monday, May 22, Jasper, the developer on-call for Google Home, happened to be looking<a id="ref-idm140087956210560"></a> at the queries per second (QPS) graphs and noticed something strange: Google Assistant had been pinging training data every 30 minutes, instead of once per day as expected. He stopped the release of version 1.88, which had rolled out to 25% of users. He raised a bug—let’s call it bug 12345—with Google’s bug tracking system to explore why this was happening. On the bug, he noted that Google Assistant was pinging data 48 times a day, causing it to exceed its QPS capacity.
-->

5 月 22 日星期一上午 11 点 48 分，Google Home 的开发者值班的 Jasper 恰好在每秒查询（QPS）图表中查看<a id="ref-idm140087956210560"></a>，并注意到一些奇怪的事情：Google Assistant 一直在 Ping 30 分钟，而不是预期的每天一次。他停止了 1.88 版的发布，该版本已向 25% 的用户发布。他用 Google 的错误跟踪系统提出了一个错误——我们称之为错误 12345——来探索为什么会发生这种情况。关于这个漏洞，他指出 Google 助理每天对数据进行 48 次 ping 数据，导致其超过 QPS 容量。

<!-- English original
Another developer, Melinda, linked the issue to a previously reported bug, which we’ll call bug 67890: any time an app refreshed the device authentication and enrollment state, the speech processor restarted. This bug was slated to be fixed after the version 1.88 release, so the team requested a temporary increase in quota for the model to mitigate the overload from extra queries.
-->

另一位开发人员 Melinda 将此问题与之前报告的错误联系起来，我们将其称为 Bug 67890：任何时候应用程序刷新设备身份验证和注册状态，语音处理器都会重新启动。此错误计划在版本 1.88 发布后修复，因此该团队要求为模型暂时增加配额以减轻额外查询的过载。

<!-- English original
The version 1.88 release was started again and continued to roll out, reaching 50% of users by Wednesday, May 31. Unfortunately, the team later learned that bug 67890, while responsible for some extra traffic, was not the actual root cause of the more frequent fetches that Jasper had noticed.
-->

1.88 版重新启动并继续发布，到 5 月 31 日星期三达到 50%的用户。不幸的是，团队后来得知 bug 67890 虽然负责一些额外的流量，但并不是更频繁获取的更频繁的根本原因贾斯珀注意到了。

<!-- English original
That same morning, customers started reporting an issue to Google’s support team: any time someone said “OK Google” (or any other hotword to activate Google Home), the device responded with an error message. This issue prevented users from giving commands to Google Assistant. The team began to investigate what could be causing the errors that users reported. They suspected quota issues, so they requested another increase to the quota, which seemed to mitigate the problem.
-->

当天上午，Google 支持团队开始收到客户反馈。用户只要说出“OK Google”或其他唤醒 Google Home 的关键词，设备就会报错，导致用户无法向 Google 助理发出指令。团队随即着手排查。由于怀疑问题出在配额上，他们再次申请提高配额。这一止血措施看起来奏效了。

<!-- English original
Meanwhile, the team continued to investigate bug 12345 to see what was triggering the errors. Although the quota connection was established early in the debugging process, miscommunication between the client and server developers had led developers down the wrong path during troubleshooting, and the full solution remained out of reach.
-->

同时，该团队继续调查错误 12345 以了解触发错误的原因。尽管配额连接是在调试过程的早期建立的，但客户端和服务器开发人员之间的误传导致开发人员在故障排查过程中走上了错误的路径，完整的解决方案仍然遥不可及。

<!-- English original
The team also puzzled over why Google Assistant’s traffic kept hitting quota limits. The client and server developers were confused by client-side errors that didn’t seem to be triggered by any problems on the server side. The developers added logging to the next release to help the team understand the errors better, and hopefully make progress in resolving the incident.
-->

该团队还对 Google Assistant 的流量一直达到配额限制的原因感到困惑。客户端和服务器开发人员对服务器端的任何问题似乎没有触发的客户端错误感到困惑。开发人员在下一个版本中添加了日志记录，以帮助团队更好地了解错误，并希望在解决事件方面取得进展。

<!-- English original
By Thursday, June 1, users reported that the issue had been resolved. No new issues were reported, so the version 1.88 release continued to roll out. However, the root cause of the original issue had not yet been identified.
-->

到 6 月 1 日星期四，用户报告该问题已解决。没有报告新问题，因此版本 1.88 版本继续发布。然而，尚未确定原始问题的根本原因。

<!-- English original
By early Saturday morning, June 3, the version 1.88 release rollout surpassed 50%. The rollout was happening on a weekend, when developers were not readily available. The team had not followed the best practice of performing rollouts only during business days to ensure developers are around in case something goes wrong.
-->

到 6 月 3 日星期六凌晨，1.88 版的发布发布超过 50%。发布是在周末进行的，当时开发人员并不容易上手。该团队没有遵循仅在工作日执行发布的最佳实践，以确保开发人员在附近，以防出现问题。

<!-- English original
When the version 1.88 release rollout reached 100% on Saturday, June 3, the client once more hit server limits for Google Assistant traffic. New reports from customers started coming in. Google employees reported that their Google Home devices were throwing errors. The Google Home support team received numerous customer phone calls, tweets, and Reddit posts about the issue, and Google Home’s help forum displayed [a growing thread](http://bit.ly/2Jkbk8N) discussing the issue. Despite all the user reports and feedback, the bug wasn’t escalated to a higher priority.
-->

当 6 月 3 日星期六版本 1.88 版本发布达到 100% 时，客户端再次达到了 Google 助理流量的服务器限制。来自客户的新报告开始出现。Google 员工报告说，他们的 Google Home 设备正在抛出错误。Google Home 支持团队收到了许多关于该问题的客户电话、推文和 Reddit 帖子，Google Home 的帮助论坛显示了 [不断增长的线程](http://bit.ly/2Jkbk8N) 讨论该问题。尽管有所有用户报告和反馈，但该错误并没有升级到更高的优先级。

<!-- English original
On Sunday, June 4, as the number of customer reports continued to increase, the support team finally raised the bug priority to the highest level. The team did not declare an incident, but continued to troubleshoot the issue via “normal” methods, using the bug tracking system for communication. The on-call developer noticed error rates in one of the datacenter clusters and pinged SRE, asking them to drain it. At the same time, the team submitted another request for a quota increase. Afterward, an engineer on the developer team noticed the drain had pushed errors into other cells, which provided additional evidence of quota issues. At 3:33 p.m., the developer team manager increased the quota for Google Assistant once again, and the impact on users stopped. The incident was over. The team identified the root cause (see the previous “Context” section) shortly thereafter.
-->

6 月 4 日星期日，随着客户反馈不断增加，支持团队终于把缺陷的优先级提到最高。团队没有宣布进入事件响应状态，仍按“常规”方式排查故障，借助缺陷跟踪系统沟通。值班开发人员注意到某个数据中心集群的错误率异常，便联系 SRE，请他们移走该集群上的流量。与此同时，团队再次申请提高配额。随后，一名开发工程师注意到，移走流量后，错误也转移到了其他单元。这进一步印证了问题与配额有关。下午 3:33，开发团队经理再次提高了 Google 助理的配额，用户不再受到影响。事件就此结束。不久后，团队找到了根因（见前文“背景”一节）。

<!-- English original
<a id="ref-review"></a>
-->

<a id="ref-review"></a>

<!-- English original
<a id="sec-8"></a>
-->

<a id="sec-8"></a>

<!-- English original
#### Review
-->

#### 回顾

<!-- English original
Some aspects of incident handling went really well, while others had room for improvement.
-->

事件处理的某些方面进展顺利，而其他方面则有改进的余地。

<!-- English original
First, the developers rallied on the weekend and provided valuable input to resolve the issue. <a id="ref-idm140087956202160"></a>This was both good and bad. While the team valued the time and effort these individuals contributed over the weekend, successful incident management shouldn’t rely on heroic efforts of individuals. What if the developers had been unreachable? At the end of the day, Google supports a good work-life balance—engineers shouldn’t be tapped during their free time to fix work-related problems. Instead, we should have conducted rollouts during business hours or organized an on-call rotation that provided paid coverage outside of business hours.
-->

首先，开发人员在周末集会并提供了宝贵的意见来解决这个问题。<a id="ref-idm140087956202160"></a>这既好也坏。虽然团队重视这些人在周末贡献的时间和精力，但成功的事件管理不应该依赖个人的英勇努力。如果开发人员无法访问怎么办？归根结底，Google 支持良好的工作与生活平衡——工程师不应该在空闲时间解决与工作相关的问题。相反，我们应该在工作时间进行发布，或组织一次呼叫轮值，在工作时间之外提供付费保险。

<!-- English original
Next, the team worked to mitigate the issue. Google always aims to first stop the impact of an incident, and then find the root cause (unless the root cause just happens to be identified early on). Once the issue is mitigated, it’s just as important to understand the root cause in order to prevent the issue from happening again. In this case, mitigation successfully stopped the impact on three separate occasions, but the team could only prevent the issue from recurring when they discovered the root cause. After the first mitigation, it would have been better to postpone the rollout until the root cause was fully determined, avoiding the major disruption that happened over the weekend.
-->

接下来，团队着手止血。除非很早就找到了根因，否则 Google 一贯的做法是先消除事件影响，再查找根因。止血之后，弄清根因同样重要，只有这样才能防止问题再次发生。在这个案例中，团队先后三次成功止血，直到查明根因才阻止了问题反复出现。回过头看，第一次止血后就应该暂缓发布，等到彻底查明根因再继续。这样就能避免周末那次大范围服务中断。

<!-- English original
Finally, the team did not declare an incident when problems first appeared.<a id="ref-idm140087956213680"></a> Our experience shows that managed incidents are resolved faster. Declaring an incident early ensures that:
-->

最后，当问题首次出现时，该团队没有宣布事件。<a id="ref-idm140087956213680"></a> 我们的经验表明，托管事件的解决速度更快。提前宣布事件可确保：

<!-- English original
- Miscommunication between the client and server developers is prevented.
- Root-cause identification and incident resolution occur sooner.
- Relevant teams are looped in earlier, making external communications faster and smoother.
-->

- 防止了客户端和服务器开发人员之间的错误通信。
- 根本原因识别和事件解决发生得更快。
- 相关团队更早地加入，使外部通信更快、更流畅。

<!-- English original
Centralized communication is an important principle of the IMAG protocol. For example, when disaster strikes, SREs typically gather in a “war room.” The war room can be a physical location like a conference room, or it can be virtual: teams might gather on an IRC channel or Hangout. The key here is to gather all the incident responders in one place and to communicate in real time to manage—and ultimately resolve—an incident.<a id="ref-idm140087956196096"></a><a id="ref-idm140087956195152"></a>
-->

集中式通信是 IMAG 协议的一个重要原则。例如，当灾难发生时，SRE 通常聚集在“作战室”中。作战室可以是像会议室一样的物理位置，也可以是虚拟的：团队可能聚集在 IRC 频道或聚会上。这里的关键是将所有事件响应者聚集在一个地方，并实时沟通以管理并最终解决事件。<a id="ref-idm140087956196096"></a><a id="ref-idm140087956195152"></a>

<!-- English original
<a id="ref-case_study_2_service_faultem_dashcache_me"></a>
-->

<a id="ref-case_study_2_service_faultem_dashcache_me"></a>

<!-- English original
<a id="sec-9"></a>
-->

<a id="sec-9"></a>

<!-- English original
### Case Study 2: Service Fault—Cache Me If You Can
-->

### 案例二：服务故障——追踪缓存问题

<!-- English original
The following incident illustrates what happens when a team of experts tries to debug a system with so<a id="ref-ix_increscsGKE"></a> <a id="ref-ix_GKEcs"></a>many interactions that no single person can grasp <em>all</em> the details.<a id="ref-ix_Kubircs"></a> Sound familiar?
-->

以下事件说明了当一个专家团队尝试使用 SO<a id="ref-ix_increscsGKE"></a> <a id="ref-ix_GKEcs"></a>许多交互无法掌握 <em>所有</em> 细节时会发生什么。<a id="ref-ix_Kubircs"></a> 听起来很熟悉？

<!-- English original
<a id="ref-context-id00040"></a>
-->

<a id="ref-context-id00040"></a>

<!-- English original
<a id="sec-10"></a>
-->

<a id="sec-10"></a>

<!-- English original
#### Context
-->

#### 背景

<!-- English original
Kubernetes is an open source container management system built collaboratively by many companies and individual contributors. Google Kubernetes Engine, or GKE, is a Google-managed system that creates, hosts, and runs Kubernetes clusters for users. This hosted version operates the control plane, while users upload and manage workloads in the way that suits them best.
-->

Kubernetes 是一个开源容器管理系统，由许多公司和个人贡献者协同构建。Google Kubernetes Engine 或 GKE 是一个 Google 管理的系统，为用户创建、托管和运行 Kubernetes 集群。此托管版本运行控制平面，而用户以最适合他们的方式上传和管理工作负载。

<!-- English original
When a user first creates a new cluster, GKE fetches and initializes the Docker images their cluster requires. Ideally, these components are fetched and built internally so we can validate them. But because Kubernetes is an open source system, new dependencies sometimes slip in through the cracks.
-->

当用户首次创建新集群时，GKE 获取并初始化其集群所需的 Docker 映像。理想情况下，这些组件是在内部获取和构建的，因此我们可以对其进行验证。但由于 Kubernetes 是一个开源系统，新的依赖有时会从裂缝中溜进来。

<!-- English original
<a id="ref-incident-id00041"></a>
-->

<a id="ref-incident-id00041"></a>

<!-- English original
<a id="sec-11"></a>
-->

<a id="sec-11"></a>

<!-- English original
#### Incident
-->

#### 事件经过

<!-- English original
One Thursday at 6:41 a.m. PST, London’s on-call SRE for GKE, Zara, was paged for CreateCluster prober failures across several zones.<a id="ref-idm140087956177840"></a> No new clusters were being successfully created. Zara checked the prober dashboard and saw that failures were above 60% for two zones. She verified this issue was affecting user attempts to create new clusters, though traffic to existing clusters was not affected. Zara followed GKE’s documented procedure and declared an incident at 7:06 a.m.
-->

一个星期四，太平洋标准时间上午 6:41，伦敦负责 GKE 值班的 SRE 工程师 Zara 收到告警，多个可用区的 CreateCluster 探测失败。<a id="ref-idm140087956177840"></a>新集群都无法成功创建。Zara 查看探测仪表盘，发现两个可用区的失败率超过 60%。她确认用户创建新集群的操作也受到了影响，但现有集群的流量未受影响。Zara 按照 GKE 的书面流程，于上午 7:06 宣布进入事件响应状态。

<!-- English original
Initially, four people were involved in the incident:
-->

最初，有四人参与了这起事件：

<!-- English original
- Zara, who first noticed the problem, and was therefore the designated default Incident Commander
- Two of Zara’s teammates
- Rohit, the customer support engineer paged by the incident procedure
-->

- Zara，他首先注意到了这个问题，因此是指定的默认事件指挥官
- Zara 的两个队友
- Rohit，客户支持工程师按事件程序发送值班告警

<!-- English original
Since Rohit was based in Zurich, Zara (the IC) opened a GKE Panic IRC channel where the team could debug together. While the other two SREs dug into monitoring and error messages, Zara explained the outage and its impact to Rohit. By 7:24 a.m., Rohit posted a notice to users that CreateCluster was failing in the Europe-West region. This was turning into a large incident.
-->

由于 Rohit 位于苏黎世，Zara（IC）开设了一个 GKE Panic IRC 频道，团队可以一起调试。当另外两个 SRE 深入研究监控和错误消息时，Zara 解释了中断及其对 Rohit 的影响。到上午 7 点 24 分，Rohit 向用户发布了一条通知，称 CreateCluster 在欧洲西部地区出现故障。这变成了一个大事件。

<!-- English original
Between 7 a.m. and 8:20 a.m., Zara, Rohit, and the others worked on troubleshooting the issue. They examined cluster startup logs, which revealed an error:
-->

上午 7 点到 8:20，Zara、Rohit 和其他人一起排查问题。他们在集群启动日志中发现了一条错误信息。

<!-- English original
~~~
error: failed to run Kubelet: cannot create certificate signing request: Post
https://192.0.2.53/apis/certificates.k8s.io/v1beta1/certificatesigningrequests
~~~
-->

~~~
error: failed to run Kubelet: cannot create certificate signing request: Post
https://192.0.2.53/apis/certificates.k8s.io/v1beta1/certificatesigningrequests
~~~

<!-- English original
They needed to determine which part of the certificate creation failed. The SREs investigated the network, resource availability, and the certificate signing process. All seemed to work fine separately. At 8:22 a.m., Zara posted a summary of the investigation to the incident management system, and looked for a developer who could help her.
-->

他们需要弄清楚证书创建过程在哪一步出了问题。SRE 逐一检查了网络、资源可用性和证书签名流程，单独看每一项似乎都正常。上午 8:22，Zara 将调查结果摘要发到事件管理系统，并开始寻找能帮上忙的开发人员。

<!-- English original
Thankfully, GKE had a developer on-call who could be paged for emergencies. The developer, Victoria, joined the channel. She asked for a tracking bug and requested that the team escalate the issue to the infrastructure on-call team.
-->

好在 GKE 安排了开发人员值班，遇到紧急情况可以随时呼叫。值班开发人员 Victoria 加入了频道。她请大家创建缺陷工单来跟踪问题，并要求团队将问题升级到基础设施值班团队。

<!-- English original
It was now 8:45 a.m. The first Seattle SRE, Il-Seong, arrived at the office, lightly caffeinated and ready for the day. Il-Seong was a senior SRE with many years of experience in incident response. When he was informed about the ongoing incident, he jumped in to help. First, Il-Seong checked the day’s release against the timing of the alerts, and determined that the day’s release did not cause the incident. He then started a working document<sup><a id="ref-ch09fn1-marker"></a>[1](#ref-ch09fn1)</sup> to collect notes. He suggested that Zara escalate the incident to the infrastructure, cloud networking, and compute engine teams to possibly eliminate those areas as root causes. As a result of Zara’s escalation, additional people joined the incident response:
-->

此时是上午 8:45。西雅图第一位到办公室的 SRE 是 Il-Seong。他刚喝了点咖啡，准备开始一天的工作。Il-Seong 是一位有多年事件响应经验的资深 SRE，得知正在发生的事件后立刻加入了处置工作。他先核对当天的发布时间与告警时间，排除了当天的发布引发事件的可能性。随后，他新建了一份工作文档<sup><a id="ref-ch09fn1-marker"></a>[1](#ref-ch09fn1)</sup>来汇总调查记录。他建议 Zara 把事件升级到基础设施、云网络和 Compute Engine 团队，看看能否排除这些方面的原因。经 Zara 升级后，以下人员也加入了事件响应。

<!-- English original
- The developer lead for GKE nodes
- Cloud Networking on-call
- Compute Engine on-call
- Herais, another Seattle SRE
-->

- GKE 节点的开发负责人
- Cloud Networking 值班人员
- Compute Engine 值班人员
- 西雅图的另一位 SRE Herais

<!-- English original
At 9:10 a.m., the incident channel had a dozen participants. The incident was 2.5 hours old, with no root cause and no mitigation. Communication was becoming a challenge. Normally, on-call handover from London to Seattle occurred at 10 a.m., but Zara decided to hand over incident command to Il-Seong before 10 a.m., since he had more experience with IMAG.
-->

上午 9:10，事件沟通频道已有十几人参与。事件已持续两个半小时，团队既没找到根因，也没能止血，沟通也开始变得困难。伦敦和西雅图通常在上午 10 点交接班，但考虑到 Il-Seong 更熟悉 IMAG，Zara 决定提前把事件指挥权交给他。

<!-- English original
As Incident Commander, Il-Seong set up a formal structure to address the incident. He then designated Zara as Ops Lead and Herais as Communications (Comms) Lead. Rohit remained the External Communications Lead. Herais immediately sent an “all hands on deck” email to several GKE lists, including all developer leads, and asked experts to join the incident response.
-->

作为事件指挥官，Il-Seong 建立了正式的事件响应组织架构。他指定 Zara 担任运维负责人，Herais 担任沟通负责人。Rohit 继续负责对外沟通。Herais 随即向 GKE 的多个邮件列表发出全员支援请求，收件人包括所有开发负责人，呼吁各领域的专家加入事件响应。

<!-- English original
So far, the incident responders knew the following:
-->

至此，响应人员已经掌握了以下情况。

<!-- English original
- Cluster creation failed where nodes attempted to register with the master.
- The error message indicated the certificate signing module as the culprit.
- All cluster creation in Europe was failing; all other continents were fine.
- No other GCP services in Europe were seeing network or quota problems.
-->

- 集群创建失败发生在节点尝试向主节点注册时。
- 错误信息指向证书签名模块。
- 欧洲所有集群创建操作均告失败，其他大洲一切正常。
- 欧洲其他 GCP 服务均未出现网络或配额问题。

<!-- English original
Thanks to the call for all hands on deck, Puanani, a GKE Security team member, joined the effort.<a id="ref-idm140087956154960"></a> She noticed the certificate signer was not starting. The certificate signer was trying to pull an image from DockerHub, and the image appeared to be corrupted. Victoria (the on-call GKE developer) ran Docker’s `pull` command for the image in two geographic locations. It failed when it ran on a cluster in Europe and succeeded on a cluster in the US. This indicated that the European cluster was the problem. At 9:56 a.m., the team had identified a plausible root cause.
-->

收到全员支援请求后，GKE 安全团队的 Puanani 也加入了排查。<a id="ref-idm140087956154960"></a>她发现证书签名程序没有启动。该程序试图从 DockerHub 拉取一个镜像，但镜像似乎已经损坏。GKE 值班开发人员 Victoria 在两个地理位置分别对这个镜像执行了 Docker 的 `pull` 命令。在欧洲的集群上执行失败，在美国的集群上却成功了。这表明问题出在欧洲的集群。到上午 9:56，团队已经找到了一个可能的根因。

<!-- English original
Because DockerHub was an external dependency, mitigation and root causing would be especially challenging. The first option for mitigation was for someone at Docker to quickly fix the image. The second option was to reconfigure the clusters to fetch the image from a different location, such as Google Container Registry (GCR), Google’s secure image hosting system. All the other dependencies, including other references to the image, were located in GCR.
-->

DockerHub 是外部依赖，这给止血和查找根因都带来了很大困难。第一种止血方案是请 Docker 的人员尽快修复镜像。第二种方案是重新配置集群，改从其他位置拉取镜像，例如 Google 的安全镜像托管系统 Google Container Registry（GCR）。其他依赖项，包括对该镜像的其他引用，都已经在 GCR 中。

<!-- English original
Il-Seong assigned owners to pursue both options. He then delegated a team to investigate fixing the broken cluster. Discussion became too dense for IRC, so detailed debugging moved to the shared document, and IRC became the hub for decision making.
-->

Il-Seong 为两种方案分别指定了负责人，又安排一支团队研究如何修复故障集群。由于讨论过于密集，IRC 已经难以承载，大家便将详细的调试记录转移到共享文档中，集中在 IRC 上做决策。

<!-- English original
For the second option, pushing a new configuration meant rebuilding binaries, which took about an hour. At 10:59 a.m., when the team was 90% done rebuilding, they discovered another location that was using the bad image fetch path. In response, they had to restart the build.
-->

第二种方案需要先重新构建二进制文件，才能推送新配置，耗时约一小时。上午 10:59，构建进度已达 90%，团队却发现还有一处也使用了有问题的镜像拉取路径，只好从头开始构建。

<!-- English original
While the engineers on IRC worked on the two mitigation options, Tugay, an SRE, had an idea. Instead of rebuilding the configuration and pushing it out (a cumbersome and risky process), what if they intercepted Docker’s `pull` requests and substituted the response from Docker with an internal cached image? GCR had a mirror for doing precisely this. Tugay reached out to contacts on GCR’s SRE team, and they confirmed that the team could set `--registry-mirror=``https://mirror.gcr.io` on the Docker configuration. Tugay started setting up this functionality and discovered that <em>the mirror was already in place!</em>
-->

工程师们在 IRC 上研究两种止血方案时，SRE Tugay 想到了一个办法。重新生成并推送配置既麻烦又有风险，能否直接拦截 Docker 的 `pull` 请求，用内部缓存的镜像替换 Docker 返回的内容？GCR 恰好有一个镜像站能做到这一点。Tugay 联系了 GCR 的 SRE 团队，确认可以在 Docker 配置中设置 `--registry-mirror=``https://mirror.gcr.io`。他动手配置时才发现，<em>镜像站早就配好了！</em>

<!-- English original
At 11:29 a.m., Tugay reported to IRC that these images were being pulled <em>from the GCR mirror, not DockerHub</em>. At 11:37 a.m., the Incident Commander paged GCR on-call. At 11:59 a.m., GCR on-call purged the corrupt image from their European storage layer. By 12:11 p.m., all European zones had fallen to 0% error.
-->

上午 11:29，Tugay 在 IRC 上报告，这些镜像<em>实际来自 GCR 镜像站，并非 DockerHub</em>。上午 11:37，事件指挥官呼叫了 GCR 值班人员。上午 11:59，GCR 值班人员从欧洲的存储层清除了损坏的镜像。到中午 12:11，欧洲所有可用区的错误率都已降至 0%。

<!-- English original
The outage was over. All that remained was cleanup, and writing a truly epic postmortem.
-->

服务中断结束了。接下来只剩收尾工作，以及撰写一份堪称鸿篇巨制的事后复盘报告。

<!-- English original
CreateCluster had failed in Europe for 6 hours and 40 minutes before it was fixed. In IRC, 41 unique users appeared throughout the incident, and IRC logs stretched to 26,000 words. The effort spun up seven IMAG task forces at various times, and as many as four worked simultaneously at any given time. On-calls were summoned from six teams, not including those from the “all hands on deck” call. The postmortem contained 28 action items.
-->

从出现故障到修复，欧洲的 CreateCluster 共中断了 6 小时 40 分钟。事件期间先后有 41 人参与 IRC 讨论，聊天记录长达 26,000 词。团队先后组建了 7 个 IMAG 专项工作组，最多有 4 个组同时工作。仅通过值班渠道就召集了 6 个团队的人员，还没算上响应全员支援请求的人。事后复盘报告列出了 28 个行动项。

<!-- English original
<a id="ref-review-id00042"></a>
-->

<a id="ref-review-id00042"></a>

<!-- English original
<a id="sec-12"></a>
-->

<a id="sec-12"></a>

<!-- English original
#### Review
-->

#### 回顾

<!-- English original
The GKE CreateCluster outage was a large incident by anyone’s standards. Let’s explore what went well, and what could have been handled better.
-->

无论按什么标准衡量，GKE CreateCluster 中断都算得上一次重大事件。下面我们看看哪些地方做得好，哪些地方还可以改进。

<!-- English original
<a id="ref-what_went_wellquestion_mark"></a>
-->

<a id="ref-what_went_wellquestion_mark"></a>

<!-- English original
<a id="sec-13"></a>
-->

<a id="sec-13"></a>

<!-- English original
##### What went well?
-->

##### 哪些地方做得好？

<!-- English original
The <a id="ref-idm140087956141200"></a>team had several documented escalation paths and was familiar with incident response tactics. Zara, the GKE on-call, quickly verified that the impact was affecting actual customers. She then used an incident management system prepared beforehand to bring in Rohit, who communicated the outage to customers.
-->

<a id="ref-idm140087956141200"></a>团队事先记录了多条升级路径，也熟悉事件响应方法。GKE 值班人员 Zara 很快就确认这次中断确实影响了客户。随后，她通过事先准备好的事件管理系统请 Rohit 加入，由他向客户通报中断情况。

<!-- English original
<a id="ref-what_could_have_been_handled_betterquesti"></a>
-->

<a id="ref-what_could_have_been_handled_betterquesti"></a>

<!-- English original
<a id="sec-14"></a>
-->

<a id="sec-14"></a>

<!-- English original
##### What could have been handled better?
-->

##### 哪些地方可以做得更好？

<!-- English original
The service itself had some areas of concern. <a id="ref-idm140087956136848"></a>Complexity and dependence on specialists were problematic. Logging was insufficient for diagnosis, and the team was distracted by the corruption on DockerHub, which was not the real issue.
-->

服务本身也有几个值得警惕的问题。<a id="ref-idm140087956136848"></a>系统过于复杂，对专家依赖过重。日志不足以支持故障诊断，团队又把注意力放在了 DockerHub 上的镜像损坏问题上，而真正的问题并不在那里。

<!-- English original
At the beginning of the incident, the Incident Commander didn’t put a formal incident response structure in place. While Zara assumed this role and moved the conversation to IRC, she could have been much more proactive in coordinating information and making decisions. As a result, a handful of first responders pursued their own investigations without coordination. Il-Seong put a formal incident response structure in place two hours after the first page.
-->

事件刚发生时，事件指挥官没有建立正式的响应机制。虽然 Zara 担任了事件指挥官，并把讨论转移到了 IRC 上，但她本可以更主动地汇总信息、协调各方并作出决策。结果，最早响应的几个人各自排查，彼此缺少协调。直到第一条值班告警发出两小时后，Il-Seong 才建立起正式的事件响应机制。

<!-- English original
Finally, the incident<a id="ref-idm140087956137776"></a> revealed <a id="ref-idm140087956122880"></a>a gap in GKE’s disaster readiness: the service didn’t have any early generic mitigations that would reduce user pain. <em>Generic mitigations</em> are actions that first responders take to alleviate pain, even before the root cause is fully understood. For example, responders could roll back a recent release when an outage is correlated with the release cycle, or reconfigure load balancers to avoid a region when errors are localized. It’s important to note that generic mitigations are blunt instruments and may cause other disruptions to the service. However, while they may have broader impact than a precise solution, they can be put in place quickly to stop the bleeding while the team discovers and addresses the root cause.<a id="ref-idm140087956127856"></a>
-->

最后，这起事件<a id="ref-idm140087956137776"></a>暴露了<a id="ref-idm140087956122880"></a> GKE 在灾难应对准备上的一个缺口。团队缺少能在事件初期减轻用户影响的通用止血措施。<em>通用止血措施</em>是指最先响应事件的人员在尚未完全弄清根因时就能采取的减损行动。例如，服务中断的时间与发布周期吻合时，可以回滚最近一次发布。如果错误集中在某个区域，可以重新配置负载均衡器，绕开该区域。这类措施比较粗放，可能给服务带来其他干扰。与针对根因的精确修复相比，它们波及的范围可能更广，但胜在能迅速实施，让团队在查找和解决根因期间先止住损失。<a id="ref-idm140087956127856"></a>

<!-- English original
Let’s look at the timeline of this incident again to see where a generic mitigation might have been effective:
-->

我们再来看看这起事件的时间线，找出本可以采取通用止血措施的时机。

<!-- English original
- <strong>7 a.m. (Assessed impact).</strong> Zara confirmed that users were affected by the outage.
- <strong>9:56 a.m. (Found possible cause).</strong> Puanani and Victoria identified a rogue image.
- <strong>10:59 a.m. (Bespoke mitigation).</strong> Several team members worked on rebuilding binaries to push a new configuration that would fetch images from a different location.
- <strong>11:59 a.m. (Found root cause and fixed the issue).</strong> Tugay and GCR on-call disabled GCR caching and purged a corrupt image from their European storage layer.
-->

- <strong>上午 7 点（评估影响）。</strong>Zara 确认服务中断已影响用户。
- <strong>上午 9:56（发现可能的原因）。</strong>Puanani 和 Victoria 找到了一个异常镜像。
- <strong>上午 10:59（针对性止血措施）。</strong>几名团队成员着手重新构建二进制文件，以便推送新配置，改从其他位置拉取镜像。
- <strong>上午 11:59（找到根因并解决问题）。</strong>Tugay 和 GCR 值班人员停用了 GCR 缓存，并从欧洲存储层清除了损坏的镜像。

<!-- English original
A generic mitigation after step 2 (found possible cause) would have been very useful here. If the responders had rolled back all images to a known good state once they discovered the issue’s general location, the incident would have been mitigated by 10 a.m. To mitigate an incident, you don’t have to fully understand the details—you only need to know the location of the root cause. Having the ability to mitigate an outage before its cause is fully understood is crucial for running robust services with high availability.
-->

如果在第 2 步发现可能的原因后就采取通用止血措施，效果会很好。响应人员一旦大致定位了问题，如果立即把所有镜像回滚到已知正常的状态，最迟上午 10 点就能止血。要为事件止血，只需知道根因出在哪里，无须先弄清所有细节。要让服务既稳健又具备高可用性，关键就在于能否在彻底查清原因之前先止血。

<!-- English original
In this case, the responders would have benefited from some sort of tool that facilitated rollbacks. Mitigation tools do take engineering time to develop. The right time to create general-purpose mitigation tools is before an incident occurs, not when you are responding to an emergency. Browsing postmortems is a great way to discover mitigations and/or tools that would have been useful in retrospect, and build them into services so that you can better manage incidents in the future.
-->

在这个案例中，如果有工具能简化回滚，响应人员就能从中受益。开发止血工具确实需要投入工程时间。通用止血工具应该在事件发生前就准备好，等到紧急响应时再开发就晚了。翻阅以往的事后复盘报告，往往能发现哪些措施或工具本可以派上用场。把它们集成到服务中，日后就能更好地管理事件。

<!-- English original
It’s important <a id="ref-idm140087956120448"></a>to remember that first responders must <em>prioritize mitigation above all else</em>, or time to resolution suffers. Having a generic mitigation in place, such as rollback and drain, speeds recovery and leads to happier customers. Ultimately, customers do not care whether or not you fully understand what caused an outage. What they want is to stop receiving errors.
-->

务必<a id="ref-idm140087956120448"></a>记住，最先响应事件的人员必须<em>把止血放在首位</em>，否则解决问题就要花更长时间。事先准备好回滚、移走流量等通用止血措施，有助于加快恢复，提高客户满意度。归根结底，客户并不在意你是否已经完全弄清了中断的原因。他们只希望别再收到错误信息。

<!-- English original
With mitigation as top priority, an active incident should be addressed as follows:
-->

既然止血是首要任务，事件发生后应按以下顺序处理。

<!-- English original
1. Assess the impact of the incident.
2. Mitigate the impact.
3. Perform a root-cause analysis of the incident.
4. After the incident is over, fix what caused the incident and write a postmortem.
-->

1. 评估事件的影响。
2. 先止血，减轻影响。
3. 对事件进行根因分析。
4. 事件结束后，修复导致事件的原因并编写事后复盘。

<!-- English original
Afterward, you can run incident response drills to exercise the vulnerabilities in the system, and engineers can work on projects to address these vulnerabilities.<a id="ref-idm140087956113104"></a><a id="ref-idm140087956107760"></a><a id="ref-idm140087956105968"></a>
-->

之后，你可以运行事件响应演习来锻炼系统中的漏洞，工程师可以处理项目以解决这些漏洞。<a id="ref-idm140087956113104"></a><a id="ref-idm140087956107760"></a><a id="ref-idm140087956105968"></a>

<!-- English original
<a id="ref-case_study_3_lightning_never_strikes_twic"></a>
-->

<a id="ref-case_study_3_lightning_never_strikes_twic"></a>

<!-- English original
<a id="sec-15"></a>
-->

<a id="sec-15"></a>

<!-- English original
### Case Study 3: Power Outage—Lightning Never Strikes Twice…Until It Does
-->

### 案例三：停电——雷电也会两次击中同一处

<!-- English original
The previous examples showed what can go wrong when you don’t have good incident response strategies in place. <a id="ref-ix_increscslight"></a>The next example illustrates an incident that was successfully managed. When you follow a well-defined and clear response protocol, you can handle even rare or unusual incidents with ease.
-->

前面的示例显示了当你没有良好的事件响应策略时会出现什么问题。<a id="ref-ix_increscslight"></a>下一个示例说明了成功管理的事件。当你遵循定义明确且清晰的响应协议时，你可以轻松处理罕见或不寻常的事件。

<!-- English original
<a id="ref-context-id00043"></a>
-->

<a id="ref-context-id00043"></a>

<!-- English original
<a id="sec-16"></a>
-->

<a id="sec-16"></a>

<!-- English original
#### Context
-->

#### 背景

<!-- English original
Power grid events, such as lightning strikes, cause the power coming into a datacenter facility to vary wildly. Lightning strikes affecting the power grid are rare, but not unexpected. Google protects against sudden, unexpected power outages with backup generators and batteries, which are well tested and known to work in these scenarios.
-->

电网事件，例如雷击，导致进入数据中心设施的电力发生巨大变化。影响电网的雷击很少见，但并不出人意料。Google 通过备用发电机和电池来防止突然的、意外的停电，这些情况经过了良好的测试，并且可以在这些情况下工作。

<!-- English original
Many of Google’s servers have a large number of disks attached to them, with the disks located on a separate tray above or below the server. These trays have their own uninterruptible power supply (UPS) battery. When a power outage occurs, the backup generators activate but take a few minutes to start. During this period, the backup batteries attached to the servers and disk trays provide power until the backup generators are fully running, thereby preventing power grid events from impacting datacenter operation.
-->

Google 的许多服务器都附有大量磁盘，磁盘位于服务器上方或下方的单独托盘上。这些托盘有自己的不间断电源（UPS） 电池。发生停电时，备用发电机会激活，但需要几分钟才能启动。在此期间，连接到服务器和磁盘托盘的备用电池在备用发电机完全运行之前提供电能，从而防止电网事件影响数据中心的操作。

<!-- English original
<a id="ref-incident-id00044"></a>
-->

<a id="ref-incident-id00044"></a>

<!-- English original
<a id="sec-17"></a>
-->

<a id="sec-17"></a>

<!-- English original
#### Incident
-->

#### 事件经过

<!-- English original
In mid-2015, lightning struck the power grid near a Google datacenter in Belgium four times within two minutes.<a id="ref-idm140087956095824"></a> The datacenter’s backup generators activated to supply power to all the machines. While the backup generators were starting up, most of the servers ran on backup batteries for a few minutes.
-->

2015 年年中，闪电在比利时的 Google 数据中心附近四次击中电网。<a id="ref-idm140087956095824"></a> 数据中心的备用发电机可为所有机器供电。在备用发电机启动时，大多数服务器都使用备用电池运行了几分钟。

<!-- English original
The UPS batteries in the disk trays did not swap power usage to the backup batteries on the third and fourth lightning strikes because the strikes were too closely spaced. As a result, the disk trays lost power until the backup generators kicked in. The servers did not lose power, but were unable to access the disks that had power cycled.<a id="ref-idm140087956094064"></a>
-->

磁盘托盘中的 UPS 电池在第三次和第四次雷击时没有将功耗交换到备用电池，因为撞击间隔太近。结果，磁盘托盘在备用发电机启动之前断电。服务器没有断电，但无法访问已停电的磁盘。<a id="ref-idm140087956094064"></a>

<!-- English original
Losing a large number of disk trays on persistent disk storage resulted in read and write errors for many virtual machine (VM) instances running <a id="ref-ix_GCEir"></a>on Google Compute Engine (GCE). The Persistent Disk SRE on-call was immediately notified of these errors. Once the Persistent Disk SRE team established the impact, a major incident was declared and announced to all affected parties. The Persistent Disk SRE on-call assumed the role of Incident Commander.
-->

在 Persistent Disk 存储上丢失大量磁盘托盘导致在 Google Compute Engine (GCE) 上运行 <a id="ref-ix_GCEir"></a> 的许多虚拟机（VM） 实例的读写错误。Persistent Disk SRE 值班立即收到这些错误的通知。一旦持久磁盘 SRE 团队确定了影响，就宣布并向所有受影响的各方宣布了重大事件。持久磁盘 SRE 值班担任事件指挥官的角色。

<!-- English original
After an initial investigation and communication between stakeholders, we established that:
-->

在利益相关方之间进行初步调查和沟通后，我们确定：

<!-- English original
- Each machine that lost a disk tray because of the temporary power outage needed to be rebooted.
- While waiting for the reboot, some customer VMs had trouble reading and writing to their disks.
- Any host that had both a disk tray and customer VMs could not simply be “rebooted” without losing the customer VMs that hadn’t been affected. Persistent Disk SRE asked GCE SRE to migrate unaffected VMs to other hosts.
-->

- 凡是因短暂停电而无法访问某个磁盘托盘的机器，都需要重启。
- 在等待重启时，一些客户虚拟机无法读取和写入磁盘。
- 任何同时拥有磁盘托盘和客户虚拟机的主机都不能简单地“重新启动”而不丢失未受影响的客户虚拟机。Persistent Disk SRE 要求 GCE SRE 将未受影响的 VM 迁移到其他主机。

<!-- English original
The Persistent Disk SRE’s primary on-call retained the IC role, since that team had the best visibility into customer impact.
-->

持久磁盘 SRE 主值班保留了 IC 角色，因为该团队对客户的影响具有最佳的可见性。

<!-- English original
Operations team members were tasked with the following objectives:
-->

运维团队成员的任务是实现以下目标：

<!-- English original
- Safely restore power to use grid power instead of backup generators.
- Restart all machines that were not hosting VMs.
- Coordinate between Persistent Disk SRE and GCE SRE to safely move VMs away from the affected machines before restarting them.
-->

- 安全地恢复电力以使用电网而不是备用发电机。
- 重新启动所有未托管 VM 的计算机。
- 在 Persistent Disk SRE 和 GCE SRE 之间进行协调，以便在重新启动之前安全地将 VM 移离受影响的计算机。

<!-- English original
The first two objectives were clearly defined, well understood, and documented. The datacenter ops on-call immediately started working to safely restore power, providing regular status reports to the IC. Persistent Disk SRE had defined procedures for restarting all machines not hosting virtual machines. A team member began restarting those machines.
-->

前两个目标明确定义、充分理解和记录。Datacenter Ops 值班立即开始安全地恢复电源，向 IC 提供定期状态报告。持久磁盘 SRE 已定义的程序用于重新启动所有未托管虚拟机的计算机。一个团队成员开始重新启动这些机器。

<!-- English original
The third objective was more vague and wasn’t covered by any existing procedures. The Incident Commander assigned a dedicated operations team member to coordinate with GCE SRE and Persistent Disk SRE. These teams collaborated to safely move VMs away from the affected machines so the affected machines could be rebooted. The IC closely monitored their progress and realized that this work called for new tools to be written quickly. The IC organized more engineers to report to the operations team so they could create the necessary tools.
-->

第三个目标更加模糊，没有任何现有程序涵盖。事件指挥官指派了一名专门的运维团队成员来与 GCE SRE 和 Persistent Disk SRE 进行协调。这些团队合作将虚拟机安全地移离受影响的机器，以便重新启动受影响的机器。IC 密切监控他们的进展，并意识到这项工作需要快速编写新工具。IC 组织了更多的工程师向运维团队报告，以便他们可以创建必要的工具。

<!-- English original
The Communications Lead observed<a id="ref-idm140087956077792"></a> and asked questions about all incident-related activities, and was responsible for reporting accurate information to multiple audiences:
-->

沟通负责人跟进<a id="ref-idm140087956077792"></a>与事件有关的各项工作，主动询问进展，负责向以下各方准确通报情况。

<!-- English original
- Company leaders needed information about the extent of the problem, and assurance that the problem was being addressed.
- Teams with storage concerns needed to know when their storage would be fully available again.
- External customers needed to be proactively informed about the problem with their disks in this cloud region.
- Specific customers who had filed support tickets needed more information about the problems they were seeing, and advice on workarounds and timelines.
-->

- 公司领导需要有关问题程度的信息，并确保问题得到解决。
- 有存储问题的团队需要知道他们的存储何时可以再次完全可用。
- 外部客户需要主动了解他们在云区域中的磁盘问题。
- 提交支持工单的特定客户需要更多关于他们看到的问题的信息，以及有关解决方法和时间表的建议。

<!-- English original
After we mitigated the initial customer impact, we needed to do some follow-up, such as:
-->

采取止血措施控制住最初对客户的影响后，我们还需要做一些后续工作。

<!-- English original
- Diagnosing why the UPS used by the disk trays failed, and making sure that it doesn’t happen again.
- Replacing the batteries in the datacenter that failed.
- Manually clearing “stuck” operations caused by losing so many storage systems simultaneously.
-->

- 诊断磁盘托盘使用的 UPS 失败的原因，并确保它不会再次发生。
- 更换故障数据中心中的电池。
- 手动清除由于同时丢失大量存储系统而导致的“卡住”操作。

<!-- English original
Post-incident analysis revealed that only a small number of writes—the writes pending on the machines that lost power during the incident—weren’t ever written to disk. Since Persistent Disk snapshots and all Cloud Storage data are stored in multiple datacenters for redundancy, only 0.000001% of data from running GCE machines was lost, and only data from running instances was at risk.
-->

事后分析表明，只有少量写入最终没有落盘，都是事发时断电机器上尚未完成的写入。由于 Persistent Disk 快照和 Cloud Storage 中的所有数据都在多个数据中心冗余存储，运行中的 GCE 虚拟机仅丢失了 0.000001% 的数据，而且只有运行中的实例才存在数据丢失风险。

<!-- English original
<a id="ref-review-id00045"></a>
-->

<a id="ref-review-id00045"></a>

<!-- English original
<a id="sec-18"></a>
-->

<a id="sec-18"></a>

<!-- English original
#### Review
-->

#### 回顾

<!-- English original
By declaring the incident early and organizing<a id="ref-idm140087956058160"></a> a response with clear leadership, a carefully managed group of people handled this complex incident effectively.
-->

通过提前宣布事件并组织<a id="ref-idm140087956058160"></a> 明确领导的回应，一群精心管理的人有效地处理了这一复杂的事件。

<!-- English original
The Incident Commander delegated the normal problems of restoring power and rebooting servers to the appropriate Operations Lead. Engineers worked on fixing the issue and reported their progress back to the Operations Lead.
-->

事件指挥官把恢复供电、重启服务器等常规问题交给相应的运维负责人处理。工程师负责解决问题，并向运维负责人汇报进展。

<!-- English original
The more complex problem of meeting the needs of both GCE and Persistent Disk required coordinated decision making and interaction among multiple teams. The Incident Commander made sure to assign appropriate operations team members from both teams to the incident, and worked directly with them to drive toward a solution. The Incident Commander wisely focused on the most important aspect of the incident: addressing the needs of the impacted<a id="ref-idm140087956057296"></a> customers as quickly as possible.<a id="ref-idm140087956060992"></a>
-->

满足 GCE 和持久磁盘需求的更复杂的问题需要多个团队之间的协调决策和交互。事件指挥官确保将两个团队的适当运维团队成员分配到事件中，并直接与他们合作以寻求解决方案。事件指挥官明智地关注事件中最重要的方面：尽快满足受影响的<a id="ref-idm140087956057296"></a> 客户的需求。<a id="ref-idm140087956060992"></a>

<!-- English original
<a id="ref-case_study_4_incident_response_at_pagerdu"></a>
-->

<a id="ref-case_study_4_incident_response_at_pagerdu"></a>

<!-- English original
<a id="sec-19"></a>
-->

<a id="sec-19"></a>

<!-- English original
### Case Study 4: Incident Response at PagerDuty
-->

### 案例四：PagerDuty 的事件响应

<!-- English original
<em>by Arup Chakrabarti of PagerDuty</em>
-->

<em>作者：Arup Chakrabarti of PagerDuty</em>

<!-- English original
PagerDuty has developed and refined our internal incident response practices over the course of several years. <a id="ref-ix_incresPD"></a><a id="ref-ix_PaDu"></a>Initially, we staffed a permanent, company-wide Incident Commander and dedicated specific engineers per service to take part in incident response. As PagerDuty grew to over 400 employees and dozens of engineering teams, our Incident Response processes also changed. Every few months, we take a hard look at our processes, and update them to reflect business needs. Nearly everything we have learned is documented at [<em>https://response.pagerduty.com.</em>](https://response.pagerduty.com.) Our Incident Response processes are purposefully not static; they change and evolve just as our business does.
-->

PagerDuty 在几年内开发和完善了我们的内部事件响应实践。<a id="ref-ix_incresPD"></a><a id="ref-ix_PaDu"></a>最初，我们在公司范围内配备了一名永久性的、全公司范围的事件指挥官和专门的特定工程师，以参与事件响应。随着 PagerDuty 的员工人数增加到 400 多人和数十名工程团队，我们的事件响应流程也发生了变化。每隔几个月，我们就会仔细查看我们的流程，并对其进行更新以反映业务需求。几乎我们学到的所有内容都记录在 [<em>https://response.pagerduty.com.</em>](https://response.pagerduty.com.) 的记录，我们的事件响应过程故意不是静态的；它们的变化和发展就像我们的业务一样。

<!-- English original
<a id="ref-major_incident_response_at_pagerduty"></a>
-->

<a id="ref-major_incident_response_at_pagerduty"></a>

<!-- English original
<a id="sec-20"></a>
-->

<a id="sec-20"></a>

<!-- English original
#### Major incident response at PagerDuty
-->

#### PagerDuty 如何响应重大事件

<!-- English original
Typically, small incidents require only a single on-call engineer to respond.<a id="ref-idm140087956046512"></a> When it comes to larger incidents, we place heavy emphasis on teamwork.<a id="ref-idm140087956045216"></a> An engineer shouldn’t feel alone in high-stress and high-impact scenarios. We use the following techniques to help promote teamwork:
-->

通常，小事件只需要一名值班工程师就可以做出回应。<a id="ref-idm140087956046512"></a> 当涉及到更大的事件时，我们非常重视团队合作。<a id="ref-idm140087956045216"></a> 在高压力和高影响的情况下，工程师不应该感到孤独。我们使用以下技术来帮助促进团队合作：

<!-- English original
**<dfn>Participating in simulation exercises</dfn>**
-->

**<dfn>参加模拟练习</dfn>**

<!-- English original
One way we teach teamwork is by participating in [Failure Friday](http://bit.ly/2LP7JOE). PagerDuty drew inspiration from [Netflix’s Simian Army](http://bit.ly/2yukZU8) to create this program. Originally, Failure Friday was a manual failure injection exercise aimed at learning more about the ways our systems could break. Today, we also use this weekly exercise to recreate common problems in production and incident response scenarios.
-->

我们教授团队合作的一种方式是参与 [周五的失败](http://bit.ly/2LP7JOE)。PagerDuty 从 [Netflix 的猿猴军队](http://bit.ly/2yukZU8) 中汲取灵感来创建此程序。最初，Failure Friday 是一个手动故障注入练习，旨在更多地了解我们的系统可能破裂的方式。今天，我们还使用这个每周练习来重现生产和事件响应场景中的常见问题。

<!-- English original
Before Failure Friday starts, we nominate an Incident Commander (typically, a person training to become an IC). They are expected to behave and act like a real IC while conducting failure injection exercises. Throughout the drill, subject-matter experts use the same processes and vernacular they would use during an actual incident. This practice both familiarizes new on-call engineers with incident response language and processes and provides more seasoned on-call engineers with a refresher.
-->

在周五失败开始之前，我们指定一名事件指挥官（通常是训练成为 IC 的人）。在进行故障注入练习时，他们应该表现得像一个真正的 IC。在整个演习中，主题专家使用他们在实际事件中将使用的相同过程和白话。这种做法既让新的值班工程师熟悉事件响应语言和流程，还为更有经验的值班工程师提供了复习。

<!-- English original
**<dfn>Playing time-bound simulation games</dfn>**
-->

**<dfn>玩时限模拟游戏</dfn>**

<!-- English original
While Failure Friday exercises go a long way toward training engineers on different roles and processes, they can’t fully replicate the urgency of actual major incidents. We use simulation games with a time-bound urgency to capture that aspect of incident response.
-->

虽然周五失败的练习对培训工程师进行了不同的角色和流程有很大的帮助，但它们无法完全复制实际重大事件的紧迫性。我们使用具有时间限制的紧迫性的模拟游戏来捕捉事件响应的这一方面。

<!-- English original
[“Keep Talking and Nobody Explodes”](http://www.keeptalkinggame.com/) is one game we’ve leveraged heavily. It requires players to work together to defuse bombs within time limits. The stressful and communication-intensive nature of the game forces players to cooperate and work together effectively.
-->

[“继续说话，没有人爆炸”](http://www.keeptalkinggame.com/) 是我们大量利用的游戏。它要求玩家在时间范围内共同努力化解炸弹。游戏的压力和沟通密集型的性质迫使玩家有效地合作和合作。

<!-- English original
**<dfn>Learning from previous incidents</dfn>**
-->

**<dfn>从以前的事件中学习</dfn>**

<!-- English original
Learning from previous incidents helps us respond better to major incidents in the future. To this end, we conduct and regularly review postmortems.
-->

从以前的事件中学习有助于我们更好地应对未来的重大事件。为此，我们进行和定期审查事后复盘。

<!-- English original
PagerDuty’s postmortem process involves open meetings and thorough documentation. By making this information easily accessible and discoverable, we aim to reduce the resolution time of future incidents, or prevent a future incident from happening altogether.
-->

PagerDuty 的事后复盘流程涉及公开会议和全面的文档。通过使这些信息易于访问和发现，我们旨在减少未来事件的解决时间，或防止未来事件的发生。

<!-- English original
We also record all of the phone calls involved in a major incident so we can learn from the real-time communication feed.
-->

我们还记录了与重大事件有关的所有电话，以便我们可以从实时通信源中学习。

<!-- English original
Let’s look at a recent incident in which PagerDuty had to leverage our incident response process. The incident occurred on October 6, 2017, and lasted more than 10 hours, but had very minimal customer impact.
-->

让我们看看最近发生的事件，其中 PagerDuty 必须利用我们的事件响应流程。该事件发生在 2017 年 10 月 6 日，持续了 10 多个小时，但对客户的影响非常小。

<!-- English original
- <strong>7:53 p.m.</strong> A member of the PagerDuty SRE team was alerted that PagerDuty internal NTP servers were exhibiting clock drift. The on-call SRE validated that all automated recovery actions had been executed, and completed the mitigation steps in relevant runbooks. This work was documented in the SRE team’s dedicated Slack channel.
- <strong>8:20 p.m.</strong> A member of PagerDuty Software Team A received an automated alert about clock drift errors in their services. Software Team A and the SRE team worked toward resolving the problem.
- <strong>9:17 p.m.</strong> A member of PagerDuty Software Team B received an automated alert about clock drift errors on their services. The engineer from Team B joined the Slack channel where the issue was already being triaged and debugged.
- <strong>9:49 p.m.</strong> The SRE on-call declared a major incident and alerted the Incident Commander on-call.
- <strong>9:55 p.m.</strong> The IC assembled the response team, which included every on-call engineer that had a service dependent on NTP, and PagerDuty’s customer support on-call. The IC had the response team join the dedicated conference call and Slack channel.

  For the next eight hours, the response team worked on addressing and mitigating the issue. When the procedures in our runbooks didn’t resolve the issue, the response team started trying new recovery options in a methodical manner.

  During this time, we rotated on-call engineers and the IC every four hours. Doing so encouraged engineers to get rest and brought new ideas into the response team.
- <strong>5:33 a.m.</strong> The on-call SRE made a configuration change to the NTP servers.
- <strong>6:13 a.m.</strong> The IC validated that all services had recovered with their respective on-call engineers. Once validation was complete, the IC shut off the conference call and Slack channel and declared the incident complete. Given the wide impact of the NTP service, a postmortem was warranted. Before closing out the incident, the IC assigned the postmortem analysis to the SRE team on-call for the service.
-->

- <strong>晚上 7:53。</strong>PagerDuty SRE 团队的一名成员收到告警，得知 PagerDuty 内部的 NTP 服务器出现时钟漂移。值班 SRE 确认所有自动恢复操作均已执行，随后完成了相关操作手册中的止血步骤，并把处理过程记录在 SRE 团队专用的 Slack 频道里。
- <strong>晚上 8 点 20 分</strong> PagerDuty 软件团队 A 的一名成员收到了有关其服务中时钟漂移错误的自动告警。软件团队 A 和 SRE 团队致力于解决问题。
- <strong>9:17 p.m.</strong> PagerDuty 软件团队的一名成员收到了有关其服务上的时钟漂移错误的自动告警。B 队的工程师加入了 Slack 频道，该频道已经被分类和调试。
- <strong>晚上 9 点 49 分</strong> SRE 值班宣布发生重大事件，并提醒事件指挥官值班。
- <strong>9:55 p.m.</strong> IC 组建了响应团队，其中包括每位依赖 NTP 的值班工程师和 PagerDuty 的客户支持值班。IC 让响应团队加入了专用电话会议和 Slack 频道。

  接下来的八小时里，响应团队一直在设法止血和解决问题。操作手册中的步骤没能奏效，团队便开始有条不紊地尝试其他恢复方案。

  在此期间，我们每四个小时轮值一次值班工程师和 IC。这样做鼓励工程师休息并为响应团队带来新想法。
- <strong>上午 5:33</strong> 值班 SRE 对 NTP 服务器进行了配置更改。
- <strong>上午 6 点 13 分</strong> IC 验证了所有服务都已与各自的值班工程师一起恢复。验证完成后，IC 关闭了电话会议和 Slack 通道，并宣布事件完成。鉴于 NTP 服务的广泛影响，事后复盘是有保证的。在结束事件之前，IC 将事后复盘分析分配给 SRE 团队值班进行服务。

<!-- English original
<a id="ref-tools_used_for_incident_response"></a>
-->

<a id="ref-tools_used_for_incident_response"></a>

<!-- English original
<a id="sec-21"></a>
-->

<a id="sec-21"></a>

<!-- English original
#### Tools used for incident response
-->

#### 事件响应工具

<!-- English original
Our Incident Response <a id="ref-idm140087956019264"></a>processes leverage<a id="ref-idm140087956017600"></a> three main tools:
-->

我们的事件响应 <a id="ref-idm140087956019264"></a> 处理杠杆 <a id="ref-idm140087956017600"></a> 三个主要工具：

<!-- English original
**<dfn>PagerDuty</dfn>**
-->

**<dfn>PagerDuty</dfn>**

<!-- English original
We store all of our on-call information, service ownership, postmortems, incident metadata, and the like, in PagerDuty. This allows us to rapidly assemble the right team when something goes wrong.
-->

我们将所有值班信息、服务所有权、事后复盘、事件元数据等存储在 PagerDuty 中。这使我们能够在出现问题时迅速组建正确的团队。

<!-- English original
**<dfn>Slack</dfn>**
-->

**<dfn>松弛</dfn>**

<!-- English original
We maintain a dedicated channel (#incident-war-room) as a gathering place for all subject-matter experts and Incident Commanders. The channel is used mostly as an information ledger for the scribe, who captures actions, owners, and timestamps.
-->

我们为所有主题专家和事件指挥官提供一个专用渠道（#incident-war-room）作为聚集地。该频道主要用作抄写员的信息分类帐，其捕获动作、所有者和时间戳。

<!-- English original
**<dfn>Conference calls</dfn>**
-->

**<dfn>电话会议</dfn>**

<!-- English original
When asked to join any incident response, on-call engineers are required to dial in to a static conference call number. We prefer that all coordination decisions are made in the conference call, and that decision outcomes are recorded in Slack. We found this was the fastest way to make decisions. We also record every call to make sure that we can recreate any timeline in case the scribe misses important details.
-->

当被要求加入任何事件响应时，值班工程师必须拨打静态会议电话号码。我们更喜欢在电话会议中做出所有协调决定，并且该决策结果记录在 Slack 中。我们发现这是最快的决策方式。我们还记录了每个电话，以确保我们可以重新创建任何时间线，以防抄写员错过重要细节。

<!-- English original
While Slack and conference calls are our communication channels of choice, you should use the communication method that works best for your company and its engineers.
-->

虽然 Slack 和电话会议是我们的首选沟通渠道，但你应该使用最适合你的公司及其工程师的沟通方法。

<!-- English original
At PagerDuty, how we handle incident response relates directly to the success of the company. Rather than facing such events unprepared, we purposefully prepare for incidents by conducting simulation exercises, reviewing previous incidents, and choosing the right tools to help us be resilient to any major incident that may come our way.<a id="ref-idm140087956004224"></a><a id="ref-idm140087956004960"></a>
-->

在 PagerDuty，我们如何处理事件响应与公司的成功直接相关。我们没有准备好面对这些事件，而是通过进行模拟练习、回顾以前的事件以及选择合适的工具来帮助我们应对可能发生的任何重大事件，故意为事件做好准备。<a id="ref-idm140087956004224"></a><a id="ref-idm140087956004960"></a>

<!-- English original
<a id="ref-putting_best_practices_into_practice"></a>
-->

<a id="ref-putting_best_practices_into_practice"></a>

<!-- English original
<a id="sec-22"></a>
-->

<a id="sec-22"></a>

<!-- English original
## Putting Best Practices into Practice
-->

## 落实最佳实践

<!-- English original
We’ve seen examples of incidents that were handled well, and some that were not. By the time<a id="ref-ix_incresbp"></a> a pager alerts you to a problem, it’s too late to think about how to manage the incident. The time to start thinking about an incident management process is <em>before</em> an incident occurs. So how do you prepare and put theory into practice before disaster strikes? This section provides some recommendations.
-->

我们已经看到处理得很好的事件的例子，有些则没有。到时候<a id="ref-ix_incresbp"></a> 一个值班告警提醒你一个问题，考虑如何管理事件已经太晚了。开始思考事件管理过程的时间是<em>在</em>发生事件之前。那么，在灾难发生之前，你如何准备和付诸实践理论呢？本节提供了一些建议。

<!-- English original
<a id="ref-incident_response_training"></a>
-->

<a id="ref-incident_response_training"></a>

<!-- English original
<a id="sec-23"></a>
-->

<a id="sec-23"></a>

<!-- English original
### Incident Response Training
-->

### 事件响应培训

<!-- English original
We highly recommend training responders to organize an incident so they have a pattern to follow in a real emergency.<a id="ref-idm140087956000624"></a><a id="ref-idm140087955999072"></a> Knowing how to organize an incident, having a common language to use throughout the incident, and sharing the same expectations reduce the chance of miscommunication.
-->

我们强烈建议培训响应者组织事件，以便他们在真正的紧急情况下遵循模式。<a id="ref-idm140087956000624"></a><a id="ref-idm140087955999072"></a> 了解如何组织事件、在整个事件中使用共同语言以及分享相同的期望可减少沟通不畅的机会。

<!-- English original
The full Incident Command System approach may be more than you need, but you can develop a framework for handling incidents by selecting the parts of the incident<a id="ref-idm140087955993888"></a> management process that are important to your organization. For example:
-->

完整的事件指挥系统方法可能超出你的需要，但你可以通过选择对你的组织很重要的事件 <a id="ref-idm140087955993888"></a> 管理流程的部分来开发处理事件的框架。例如：

<!-- English original
- Let on-calls know they can delegate and escalate during an incident.
- Encourage a mitigation-first response.
- Define Incident Commander, Communications Lead, and Operations Lead roles.
-->

- 让值班的人知道他们可以在事件中委派和升级。
- 鼓励响应人员优先止血。
- 明确事件指挥官、沟通负责人和运维负责人的职责。

<!-- English original
You can adapt and summarize your incident response framework, and create a slide deck to present to new team members. We’ve learned that people are more receptive to incident response training when they can connect the theory of incident response to actual scenarios and concrete actions. Therefore, be sure to include hands-on exercises and share what happened in past incidents, analyzing what went well and what didn’t go so well. You might also consider using external agencies that specialize in incident response classes and training.
-->

你可以调整和总结你的事件响应框架，并创建一个幻灯片，向新的团队成员展示。我们了解到，当人们可以将事件响应理论与实际场景和具体行动联系起来时，他们更容易接受事件响应培训。因此，请务必包括动手练习并分享过去事件中发生的事情，分析哪些进展顺利，哪些进展不顺利。你还可以考虑使用专门从事事件响应课程和培训的外部机构。

<!-- English original
<a id="ref-prepare_beforehand"></a>
-->

<a id="ref-prepare_beforehand"></a>

<!-- English original
<a id="sec-24"></a>
-->

<a id="sec-24"></a>

<!-- English original
### Prepare Beforehand
-->

### 提前准备

<!-- English original
In addition to incident response training, it helps to prepare for an incident beforehand. <a id="ref-idm140087955988816"></a><a id="ref-idm140087955980912"></a>Use the following tips and strategies to be better prepared.
-->

除了事件响应培训外，它还有助于事先为事件做好准备。<a id="ref-idm140087955988816"></a><a id="ref-idm140087955980912"></a>使用以下技巧和策略来做好准备。

<!-- English original
<a id="ref-decide_on_a_communication_channel"></a>
-->

<a id="ref-decide_on_a_communication_channel"></a>

<!-- English original
<a id="sec-25"></a>
-->

<a id="sec-25"></a>

<!-- English original
#### Decide on a communication channel
-->

#### 选定沟通渠道

<!-- English original
Decide and agree on a communication channel (Slack, a phone bridge, IRC, HipChat, etc.) beforehand—no <a id="ref-idm140087955986128"></a>Incident Commander wants to make this decision during an incident. Practice using it so there are no surprises. If possible, pick a communications channel the team is already familiar with so that everyone on the team feels comfortable using it.
-->

事先决定并就沟通渠道（Slack、电话桥、IRC、HipChat 等）达成一致——没有 <a id="ref-idm140087955986128"></a> 事件指挥官不想在事件中做出这个决定。练习使用它，所以没有惊喜。如果可能的话，选择一个团队已经熟悉的沟通渠道，这样团队中的每个人都可以使用它。

<!-- English original
<a id="ref-keep_your_audience_informed"></a>
-->

<a id="ref-keep_your_audience_informed"></a>

<!-- English original
<a id="sec-26"></a>
-->

<a id="sec-26"></a>

<!-- English original
#### Keep your audience informed
-->

#### 及时通报进展

<!-- English original
Unless you acknowledge that an incident is happening and actively being addressed, people will automatically assume nothing is being done to resolve the issue. <a id="ref-idm140087955977136"></a>Similarly, if you forget to call off the response once the issue has been mitigated or resolved, people will assume the incident is ongoing. You can preempt this dynamic by keeping your audience informed throughout the incident with regular status updates. Having a prepared list of contacts (see the next tip) saves valuable time and ensures you don’t miss anyone.
-->

如果你没有明确告知大家事件已经发生、团队正在积极处理，大家自然会以为什么都没人管。<a id="ref-idm140087955977136"></a>同样，如果止血或解决问题后忘了宣布响应结束，大家就会以为事件还在持续。在事件处理期间定期通报进展，就能避免这种情况。事先备好联系人名单（见下一条建议），既能节省宝贵的时间，也能确保通知到所有相关人员。

<!-- English original
Think ahead about how you’ll draft, review, approve, and release public blog posts or press releases. At Google, teams seek guidance from the PR team. Also, prepare two or three ready-to-use templates for sharing information, making sure the on-call knows how to send them. No one wants to write these announcements under extreme stress with no guidelines. The templates make sharing information with the public easy and minimally stressful.
-->

提前考虑你将如何起草、审查、批准和发布公共博客文章或新闻稿。在 Google，团队寻求公关团队的指导。此外，准备两到三个现成的模板以共享信息，确保值班知道如何发送这些信息。没有人愿意在没有指导方针的情况下在极端压力下写这些公告。这些模板使与公众共享信息变得容易且压力最小。

<!-- English original
<a id="ref-prepare_a_list_of_contacts"></a>
-->

<a id="ref-prepare_a_list_of_contacts"></a>

<!-- English original
<a id="sec-27"></a>
-->

<a id="sec-27"></a>

<!-- English original
#### Prepare a list of contacts
-->

#### 准备联系人名单

<!-- English original
Having a list of people to email or page prepared beforehand<a id="ref-idm140087955969392"></a> saves critical time and effort. In [“Case Study 2: Service Fault—Cache Me If You Can”](#ref-case_study_2_service_faultem_dashcache_me), the Comms Lead made an “all hands on deck” call by sending an email to several GKE lists that were prepared beforehand.
-->

事先准备好电子邮件或值班告警的人员列表<a id="ref-idm140087955969392"></a> 节省了关键的时间和精力。在 [“案例研究 2：服务故障——如果可以的情况下缓存我”](#ref-case_study_2_service_faultem_dashcache_me) 中，Comms 负责人通过向多个事先准备好的 GKE 列表发送电子邮件来拨打“All Hands on Deck”电话。

<!-- English original
<a id="ref-establish_criteria_for_an_incident"></a>
-->

<a id="ref-establish_criteria_for_an_incident"></a>

<!-- English original
<a id="sec-28"></a>
-->

<a id="sec-28"></a>

<!-- English original
#### Establish criteria for an incident
-->

#### 制定事件判定标准

<!-- English original
Sometimes it’s clear that a paging issue is truly an incident. <a id="ref-idm140087955973824"></a>Other times, it’s not so clear. It’s helpful to have an established list of criteria for determining if an issue is indeed an incident. A team can come up with a solid list of criteria by looking at past outages, taking known high-risk areas into consideration.
-->

有时很明显，呼叫问题确实是一个事件。<a id="ref-idm140087955973824"></a>其他时候，还不是很清楚。建立一个确定的问题是否确实是事件的标准列表会很有帮助。一个团队可以通过考虑过去的中断，考虑到已知的高风险区域来提出一个可靠的标准列表。

<!-- English original
In summary, it’s important to establish common ground for coordination and communication when responding to incidents. Decide on ways to communicate the incident, who your audience is, and who is responsible for what during an incident. These guidelines are easy to set up and have high impact on shortening the resolution time of an incident.
-->

总之，在应对事件时建立协调和沟通的共同点非常重要。决定如何传达事件的方式、你的受众是谁以及在事件期间谁负责什么。这些指南易于设置，对缩短事件的解决时间有很大的影响。

<!-- English original
<a id="ref-drills"></a>
-->

<a id="ref-drills"></a>

<!-- English original
<a id="sec-29"></a>
-->

<a id="sec-29"></a>

<!-- English original
### Drills
-->

### 演练

<!-- English original
The final step in the incident management process is practicing your incident management skills. <a id="ref-idm140087955963952"></a><a id="ref-idm140087955964480"></a>By practicing during less critical situations, your team develops good habits and patterns of behavior for when lightning strikes—figuratively and literally. After introducing the theory of incident response through training, practice ensures that your incident response skills stay fresh.
-->

事件管理过程的最后一步是练习你的事件管理技能。<a id="ref-idm140087955963952"></a><a id="ref-idm140087955964480"></a>通过在不太危急的情况下练习，你的团队会养成良好的习惯和行为模式，以便在闪电袭击时——比喻和字面意思。在通过培训引入事件响应理论后，实践可确保你的事件响应技能保持新鲜。

<!-- English original
There are several ways to <a id="ref-idm140087955957808"></a>conduct incident management drills. Google runs company-wide resilience testing (called Disaster Recovery Testing, or DiRT; see Kripa Krishnan’s article “Weathering the Unexpected”<sup><a id="ref-ch09fn2-marker"></a>[2](#ref-ch09fn2)</sup>), in which we create a controlled emergency that doesn’t actually impact customers. Teams respond to the controlled emergency as if it were a real emergency. Afterward, the teams review the emergency response procedures and discuss what happened. Accepting failure as a means of learning, finding value in gaps identified, and getting our leadership on board were key to successfully establishing the DiRT program at Google. On a smaller scale, we practice responding to specific incidents using exercises like Wheel of Misfortune (see [“Disaster Role Playing”](http://bit.ly/2Hb8ONg) in <em>Site Reliability Engineering</em>).
-->

<a id="ref-idm140087955957808"></a>进行事件管理演习有几种方法。Google 在全公司范围内进行韧性测试（称为灾难恢复测试或污垢；请参阅 Kripa Krishnan 的文章“天气预料不好”<sup><a id="ref-ch09fn2-marker"></a>[2](#ref-ch09fn2)</sup>），其中我们创建了一个实际上不会影响客户的受控紧急情况。团队响应受控紧急情况，就好像这是一个真正的紧急情况一样。之后，团队审查紧急响应程序并讨论发生了什么。接受失败作为学习的一种手段，在确定的差距中找到价值，并让我们的领导力参与进来是成功在 Google 上建立 Dirt 计划的关键。在较小的范围内，我们使用不幸之轮等练习来响应特定事件（参见 [“灾难角色扮演”](http://bit.ly/2Hb8ONg) 中的 <em>SRE</em>）。

<!-- English original
You can also practice incident response by intentionally treating minor problems as major ones requiring a large-scale response. This lets your team practice with the procedures and tools in a real-world situation with lower stakes.
-->

你还可以通过将小问题视为需要大规模响应的主要问题来练习事件响应。这使你的团队可以在具有较低风险的现实情况下使用程序和工具进行练习。

<!-- English original
Drills are a friendly way of trying out new incident response skills. Anyone on your team who could get swept into incident response—SREs, developers, and even customer support and marketing partners—should feel comfortable with these tactics.
-->

演习是尝试新的事件响应技能的友好方式。你团队中任何可能被事件响应（SRE、开发人员，甚至客户支持和营销合作伙伴）扫到的人都应该对这些策略感到自在。

<!-- English original
To stage a drill, you can invent an outage and allow your team to respond to the incident. You can also create outages from postmortems, which contain plenty of ideas for incident management drills. Use real tools as much as possible to manage the incident. Consider breaking your test environment so the team can perform real troubleshooting using existing tools.
-->

演练时，可以虚构一次服务中断，让团队练习如何应对。也可以根据事后复盘报告重现故障，这些报告为事件管理演练提供了丰富的素材。演练中应尽量使用平时处理事件的工具。还可以考虑在测试环境中人为引入故障，让团队用现有工具实际排查问题。

<!-- English original
All these drills are far more useful if they’re run periodically. You can make drills impactful by following up each exercise with a report detailing what went well, what didn’t go well, and how things could have been handled better. The most valuable part of running a drill is examining their outcomes, which can reveal a lot about any gaps in incident management. Once you know what they are, you can work toward closing them.<a id="ref-idm140087955949024"></a>
-->

如果它们定期进行，所有这些演习都会更有用。你可以通过跟踪每个练习来使演习具有影响力，并详细说明哪些进展顺利，哪些不顺利，以及如何更好地处理事情。进行演习的最有价值的部分是检查他们的结果，这可以揭示很多关于事件管理中的任何差距的信息。一旦你知道它们是什么，你就可以努力关闭它们。<a id="ref-idm140087955949024"></a>

<!-- English original
<a id="ref-conclusion-id00046"></a>
-->

<a id="ref-conclusion-id00046"></a>

<!-- English original
<a id="sec-30"></a>
-->

<a id="sec-30"></a>

<!-- English original
## Conclusion
-->

## 结语

<!-- English original
Be prepared for when disaster strikes. If your team practices and refreshes your incident response procedures regularly, you won’t panic when the inevitable outage occurs.
-->

为灾难发生时做好准备。如果你的团队定期练习并更新你的事件响应程序，你将不会在不可避免的中断发生时感到恐慌。

<!-- English original
The circle of people you need to collaborate with during an incident expands with the size of the incident. When you’re working with people you don’t know, procedures help create the structure you need to quickly move toward a resolution. We strongly recommend establishing these procedures ahead of time when the world is <em>not</em> on fire. Regularly review and iterate on your incident management plans and playbooks.
-->

在事件中，你需要与之合作的人群会随着事件的规模而扩大。当你与不认识的人一起工作时，程序有助于创建快速解决方案所需的结构。我们强烈建议在世界 <em>not</em> 着火时提前建立这些程序。定期审查和迭代你的事件管理计划和剧本。

<!-- English original
The Incident Command System is a simple concept that is easily understood. It scales up or down according to the size of the company and the incident. Although it’s simple to understand, it isn’t easy to implement, especially in the middle of an incident when panic suddenly overtakes you. Staying calm and following the response structure during an emergency takes practice, and practice builds “muscle memory.” This gives you the confidence you’ll need for a real emergency.
-->

事件指挥系统是一个易于理解的简单概念。它根据公司的规模和事件的规模扩大或缩小。虽然它很容易理解，但并不容易实现，尤其是在恐慌突然超越你的事件中。在紧急情况下保持冷静并遵循反应结构需要练习，练习可以建立“肌肉记忆”。这为你提供了真正紧急情况所需的信心。

<!-- English original
We strongly recommend carving out some time in your team’s busy schedule to practice incident management on a regular basis. Secure support from leadership for dedicated practice time, and make sure they understand how incident response works in case you need to involve them in a real incident. Disaster preparedness can shave off valuable minutes or hours from response time and gives you a competitive edge. No company gets it right all the time—learn from your mistakes, move on, and do better the next time.<a id="ref-idm140087955942688"></a>
-->

我们强烈建议你在团队繁忙的日程中抽出一些时间来定期练习事件管理。获得领导力的专门实践时间的支持，并确保他们了解事件响应的工作原理，以防你需要让他们参与到真实的事件中。备灾可以从响应时间缩短宝贵的时间或数小时，并为你提供竞争优势。没有一家公司一直把它做好——从你的错误中吸取教训，继续前进，下次做得更好。<a id="ref-idm140087955942688"></a>

<!-- English original
## Notes
-->

## 注释

<!-- English original
<a id="ref-ch09fn1"></a><sup>[1](#ref-ch09fn1-marker)</sup> When three or more people work on an incident, it’s useful to start a collaborative document that lists working theories, eliminated causes, and useful debugging information, such as error logs and suspect graphs. The document preserves this information so it doesn’t get lost in the conversation.
-->

<a id="ref-ch09fn1"></a><sup>[1](#ref-ch09fn1-marker)</sup> 当三个或更多人处理事件时，创建一个列出工作理论、消除原因和有用的调试信息的协作文档很有用，例如错误日志和可疑图表。该文档保留了这些信息，因此它不会在对话中丢失。

<!-- English original
<a id="ref-ch09fn2"></a><sup>[2](#ref-ch09fn2-marker)</sup> Kripa Krishan, “Weathering the Unexpected,” <em>Communications of the ACM</em> 10, no. 9 (2012), [<em>https://queue.acm.org/detail.cfm?id=2371516</em>](https://queue.acm.org/detail.cfm?id=2371516).
-->

<a id="ref-ch09fn2"></a><sup>[2](#ref-ch09fn2-marker)</sup> Kripa Krishan，“风化意外”，<em>ACM</em> 10 的交流，第 10 期。9 (2012), [<em>https://queue.acm.org/detail.cfm?id=2371516</em>](https://queue.acm.org/detail.cfm?id=2371516)。
