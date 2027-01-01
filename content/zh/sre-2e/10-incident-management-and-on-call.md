{
  "title": "第 10 章　事件管理与值班",
  "heading": "第 10 章　事件管理与值班",
  "weight": 20,
  "translationKey": "sre-2e/10-incident-management-and-on-call",
  "original": false,
  "math": false,
  "previous": "09-observability-and-monitoring",
  "following": "11-learning-from-incidents"
}

> **机器翻译**：本页为机器翻译初稿，部分内容已校订。 [参与人工审校](https://github.com/YAPDS/sre_guide/issues/20)

<!-- English original
# Chapter 10. Incident Management and On-Call
-->


<!-- English original
<a id="ref-ch10"></a>
-->

<a id="ref-ch10"></a>

<!-- English original
*By Dan Dennison, David Huska, Garrett Plasky, Jennifer Mace, and Michelle Brush<br> with Garrett Holthaus*
-->

*作者：Dan Dennison、David Huska、Garrett Plasky、Jennifer Mace、Michelle Brush<br>协作者：Garrett Holthaus*

<!-- English original
Complex systems fail. This is an unavoidable reality of software engineering at scale. When they do, organized incident management and on-call practices are the difference between a system that is quickly and smoothly restored to full operation and one that remains unhealthy or unavailable for longer than necessary.
-->

复杂系统失效。这是不可避免的现实软件工程 规模。这样做时，组织事件管理和值班做法是迅速顺利恢复全面运行的系统与长期不健康或无法使用系统之间的区别。

<!-- English original
In this chapter, we provide a practical guide to navigating broken systems. It covers foundational concepts around how to set up sustainable on-call rotations and organize your incident response to effectively triage, mitigate, and resolve outages. We’ll discuss our model for incident response at Google, identify common organizational pitfalls, and offer technical and cultural solutions to them.
-->

在本章中，我们提供了导航破损系统的实际指南。它涵盖了如何建立可持续轮值的基础概念，并组织你的事件响应，以有效分解，减轻，解决服务中断。我们讨论一下我们的模式事件响应时间 Google 找出共同的组织缺陷，并为之提供技术和文化解决办法。

<!-- English original
We’ll also specifically address the human element: the specific, learnable skills required for incident response and how to ensure your team is able to respond effectively when everything seems to be going wrong.
-->

我们还将具体处理人的因素：为：事件响应如何确保你的团队能够在一切似乎都出错时做出有效的反应

<!-- English original
Finally, we’ll examine how AI and ML fit into incident response, exploring their current and expected capabilities and risks in this domain. The chapter wraps up with a case study illustrating how Etsy applies the principles discussed in this chapter to its incident management practices.
-->

最后，我们将研究 AI 和 ML 如何融入事件响应，探讨它们在这一领域目前和预期的能力和风险。本章最后是一份个案研究，说明 Etsy 如何将本章所讨论的原则适用于其做法事件管理。

<!-- English original
<a id="sec-1"></a>
-->

<a id="sec-1"></a>

<!-- English original
## Incidents, Outages, and Bugs
-->

## 事件、服务中断与软件缺陷

<!-- English original
Let’s start by defining the term *incident* and how it <a id="ref-id1779"></a>relates to outages and software bugs. An incident is any event that suggests one of the following:

- Users are having a bad experience.
- Important system properties are degraded.
- An outage is occurring or imminent.
-->

开始定义这个词吧*事件*怎么样<a id="ref-id1779"></a>有关服务中断和软件错误。事件是指任何表明以下事件之一的事件：

- 用户经历不佳。
- 重要的系统特性退化。
- 服务中断 正在发生或即将发生。

<!-- English original
The term “outage” is <a id="ref-id1780"></a>typically reserved for when a service or critical feature is unavailable or so severely degraded that it cannot fulfill its purpose. In contrast, software bugs <a id="ref-id1781"></a>are unexpected system behaviors that may or may not reach the level of breaking the service. Not all bugs are incidents, and not all incidents are outages. Yet, the distinction between these categories is often unclear when an issue is first detected.
-->

“服务中断”一词通常为无法提供服务或关键特性或严重退化以致无法实现其目标时保留的<a id="ref-id1780"></a>。相比之下，软件 bugs<a id="ref-id1781"></a>是可能或不会达到破解服务等级的出乎意料的系统行为。并非所有的 bug 都是事件，并非所有事件都是服务中断。然而，当首次发现问题时，这些类别之间的区别往往不明确。

<!-- English original
To handle the ambiguity, it’s good practice to establish clear criteria for distinguishing bugs, incidents, and outages. As we’ll see, responding to an incident is not without the risk of compounding the situation by introducing new problems. Teams should therefore set guidelines for how people are expected to behave in each case. The risk and urgency of action should reflect the threat to the organization. For example, an outage might call for immediate and active engagement, whereas a bug might be handled by filing a tracking ticket.
-->

处理模糊性，确定区分错误、事件和服务中断的明确标准是好的做法。应对事件并非没有带来新问题而使局势复杂化的危险。因此，各团队应制定准则，说明人们在每种情况下应如何行事。行动的风险和紧迫性应反映对该组织的威胁。例如，服务中断 可能要求立即积极接触，而错误可以通过提交追踪票处理。

<!-- English original
In large organizations, politics can influence the classification of an incident. If the organization is counting outages as a performance metric, there could be pressure not to label an incident an outage. Alternatively, if calling something an outage allows teams to bypass a policy or restriction, they may be incentivized to overescalate. Having clear criteria in place can mitigate these dynamics.
-->

在大型组织中，政治可以影响一个事件的分类。如果该组织在计 服务中断 作为一种性能衡量标准，可能会有压力不将事件标注为服务中断。或者，如果将某事称为服务中断，允许团队绕过某项政策或限制，则可能会鼓励他们过度升级。制定明确的标准可以缓解这些动态。

<!-- English original
To avoid politics playing a prominent role in incidents, a core aspect of Google’s approach is that anyone can declare an incident and escalate it to an outage. To ensure there are no unintended consequences for premature escalation, we can label an incident as a false positive if we later discover the situation wasn’t as bad as we initially thought.
-->

为了避免政治在事件中扮演突出角色，Google 方法的核心方面是任何人都可以宣布事件，并将其升级为服务中断。也希望我们能将事件称为虚假的正面事件，

<!-- English original
<a id="sec-2"></a>
-->

<a id="sec-2"></a>

<!-- English original
## Foundations of On-Call
-->

## 值班基础

<!-- English original
Incident management encompasses <a id="ref-id1783"></a>the activities required to mitigate and ultimately resolve an incident. While not all teams require an active on-call rotation to handle incidents, the incident management process is most effective when performed by an on-call team.
-->

事件管理包括缓解并最终解决事故所需的活动<a id="ref-id1783"></a>。虽然并非所有团队都要求主动轮值处理事件，但事件管理过程在由值班个团队执行时最为有效。

<!-- English original
On-call is effectively a mechanism for coordinating urgent work. Determining what work falls under the responsibility of an <a id="ref-id1784"></a>on-call rotation varies, but it often includes responding to automated alerts, handling urgent operational tasks, and managing incidents. In some cases, an on-call rotation may handle customer support cases or fix bugs. One that primarily responds to routine customer service requests (account questions, quota increases, etc.) is unlikely to manage incidents.
-->

值班 有效是协调紧急工作的机制。确定哪些工作属于<a id="ref-id1784"></a>值班轮值的责任范围，但往往包括自动告警的响应，处理紧急业务任务，以及管理事故。在某些情况下，轮值可能处理客户支持案件或修复 bug。主要回应日常客户服务要求（账户问题、增加配额等）的客户服务请求不太可能管理事件。

<!-- English original
Some organizations <a id="ref-id1785"></a>forego incident management rotations and rely instead on best effort structures, such as notifying the whole team or a team leader when something is wrong. The problem with notifying the whole team is that it can lead to the bystander effect: no one responds because everyone assumes someone else will. Conversely, relying on a single individual, such as a manager or tech lead, makes that person a single point of failure. This is why structured response mechanisms like the ones described throughout this chapter are preferred. They ensure that there is always someone with the right skills and training who knows they are expected to respond in a timely manner, and that these skills are applied effectively before, during, and after an incident.
-->

一些组织<a id="ref-id1785"></a>放弃事件管理轮换，而是依靠最佳努力结构，如在有问题时通知整个团队或一个团队领导。通知整个团队的问题是，它能导致旁观者的效果：没有人回应，因为每个人都认为别人会回应。相反，依靠一个人，如经理或技术领导，使此人成为单一的失败点。因此，更倾向于采用本章所述结构化的反应机制。它们确保总是有掌握适当技能和培训的人知道他们预期会及时作出反应，并确保在事件发生之前、期间和之后有效地应用这些技能。

<!-- English original
We’ll start by identifying key factors to consider when structuring an on-call rotation. [“Incident Response Teams”](#ref-ch10_incident_response_teams) discusses another approach for structuring incident response.
-->

将首先确定关键因素，轮值。[“事件响应团队”](#ref-ch10_incident_response_teams) 讨论另一种结构化方法事件响应。

<!-- English original
<a id="sec-3"></a>
-->

<a id="sec-3"></a>

<!-- English original
## Structuring an On-Call Rotation
-->

## 设计轮值制度

<!-- English original
Designing an on-call rotation for a service involves a number of considerations, such as paging load, hours of availability, response time requirements, system properties, and customer needs. Each of these factors influences the ultimate shape and size of the on-call team.
-->

为某项服务设计一个轮值涉及一些考虑因素，例如呼号负载，时数可用性，响应时间要求，系统属性，以及客户需求。这些因素都影响着值班团队的最终形状和规模。

<!-- English original
<a id="sec-4"></a>
-->

<a id="sec-4"></a>

<!-- English original
### Optimal Paging Load
-->

### 合理的呼叫负荷

<!-- English original
The primary concern <a id="ref-id1786"></a><a id="ref-id1787"></a>for on-call is the anticipated load. Ideally, an SRE should handle at most two incidents per shift, assuming each incident lasts four to six hours each. Beyond this, the responders become overloaded and won’t have time to investigate the incident thoroughly.
-->

值班的主要关注<a id="ref-id1786"></a><a id="ref-id1787"></a>是预期的负载。理想的情况是，一个 SRE 最多每班应处理两起事件，假设每起事件持续 4 至 6 小时。回应者也变得过重，也无暇彻底调查此事。

<!-- English original
A heavier load commonly leads to a degraded response. When engineers are constantly interrupted or overwhelmed, remediations are slower, investigations are shallower, and the time spent learning from the incident is shorter. High pager volume increases the risk of critical alerts being missed or responses delayed as engineers experience “alert fatigue.”
-->

负荷较重通常会导致反应退化。当工程师不断被打断或不堪重负时，补救速度会放慢，调查会更浅，从事件中学习花费的时间会更短。呼号量大增加了在工程师体验“告警疲劳”时出现严重告警被错过或反应延迟的风险。

<!-- English original
Conversely, too few incidents can create underload, which can also slow and degrade incident response due to lack of experience and familiarity with the system. Smooth and effective incident response requires practice—knowing exactly which tools to use, how to use them, and when. A service that rarely pages might not justify SRE support at all, as the development team will be much better prepared to respond because they frequently interact with the codebase. That said, it’s more common for teams to find themselves dealing with too many incidents rather than too few.
-->

相反，事件很少能造成负载不足，这也能够减缓和降解事件响应，因为缺乏经验和对系统的熟悉。平稳有效的事件响应需要实践——确切知道使用何种工具，如何使用，何时使用。很少页面可以证明 SRE 支持是完全没有道理的，因为开发团队会更准备做出回应，因为他们经常与代码库互动。更常见的是，团队会发现自己处理过多的事件，

<!-- English original
<a id="sec-5"></a>
-->

<a id="sec-5"></a>

<!-- English original
### Hours of Availability
-->

### 值班覆盖时段

<!-- English original
The next concern <a id="ref-id1788"></a><a id="ref-id1789"></a>for designing an on-call rotation is the hours of the day people are on-call. Twenty-four-hour coverage is not essential for every service or user base, and it’s expensive in terms of both the cost to the organization and the toll on the responders—especially if the rotation has a small number of participants or doesn’t span many time zones. On-call coverage should be justified by business risk. Here are some typical on-call schedules:
-->

下一个关注<a id="ref-id1788"></a><a id="ref-id1789"></a> 设计轮值是人们的日时是值班。24 小时的覆盖面对每一个服务或用户基础来说都并非必不可少，而且从组织的费用和响应者的费用来说，这都非常昂贵，特别是如果轮换的参与者人数很少或跨越许多时区。值班 涵盖范围应当以商业风险为理由。以下是一些典型的值班时间表：

<!-- English original
**Business hours only (8 a.m. to 5 p.m.)**
-->

**仅工作时间（上午 8 时至下午 5 时）**

<!-- English original
This is generally not considered on-call work but rather a rotation of on-duty engineers to respond quickly to issues.
-->

这一般不被认为是值班工作，而是轮值工程师对问题做出迅速反应。

<!-- English original
**Daytime hours only (6 a.m. to 8 p.m.)**
-->

**仅白天（上午 6 时至下午 8 时）**

<!-- English original
This schedule may be a good choice for those services that support a user base in adjacent time zones, or where problems detected overnight do not require staffing multiple sites or waking up an on-caller to resolve them.
-->

对于那些支持邻近时区用户群的服务来说，或对于一夜之间发现的问题不需要为多个站点配备工作人员或召集待命人员来解决的问题，这一时间表也许是很好的选择。

<!-- English original
**Daylight hours only (e.g., 5:30 a.m. CET to 8:30 p.m. ET)**
-->

**仅限日间时间（如上午 5 时 30 分 CET 至 8 时 30 分 ET）**

<!-- English original
This schedule provides nearly 21 hours of coverage without anyone having to work during late-night hours, but it requires teams staffed in multiple locations. The exact coverage depends on the time zones involved.
-->

这一时间表提供近 21 小时的覆盖时间，任何人都不必在深夜工作，但需要多地配备团队。确切的覆盖范围取决于所涉及的时区。

<!-- English original
**Full 24-hour schedule**
-->

**24 小时全时安排**

<!-- English original
This schedule is essential for services requiring an immediate, around-the-clock response. To manage it sustainably without exceeding maximum operational load limits, organizations might employ a “follow-the-sun” approach using geographically diverse, appropriately sized teams (see [Chapter 6](06-Organizational-Structures-for-SRE.md#ref-ch06)). Alternatively, they may provide on-call engineers with flexible working hours, compensatory time, or other measures to support long-term team health.
-->

这一时间表对于需要立即、24 小时响应的服务至关重要。为了在不超出最大业务负荷限度的情况下进行可持续管理，各组织可以采用“跟踪太阳”办法，使用地域多样性、规模适当的团队（见[第 6 章](06-organizational-structures-for-sre.md#ref-ch06)）。或者，它们可以提供值班工程师灵活工作时间、补偿时间或其他措施，以支持长期团队健康。

<!-- English original
Note that local jurisdictions sometimes have labor regulations regarding work outside of typical business hours, which may add other scheduling considerations.
-->

请注意，地方司法管辖部门有时对在典型工作时间以外工作有劳动条例，这可能增加其他时间安排因素。

<!-- English original
<a id="sec-6"></a>
-->

<a id="sec-6"></a>

<!-- English original
### Response Time to Notifications
-->

### 通知响应时间

<!-- English original
Different services <a id="ref-oncll_restmreq"></a>have different requirements for on-call response. Some require the engineer to join a call or have hands on the keyboard within five minutes of an alert. Others are comfortable with up to 30-minute or even 60-minute response times. The response time selected depends on a number of factors, such as financial and reputational damage to the organization when the service is down, the service’s SLO, regulatory compliance, and so on. The availability of automated remedial options in production may also shape response time.
-->

不同的服务<a id="ref-oncll_restmreq"></a>对值班响应有不同的要求。部分要求工程师在 5 分钟内加入呼叫或手握键盘告警。其他人则可以自在地接受最多 30 分钟甚至 60 分钟的回复时间。选择的反应时间取决于一些因素，比如服务衰落时组织的财务和声誉受损，服务 SLO，监管合规等。可用性 生产中的自动补救选项也可能塑造响应时间。

<!-- English original
In practice, any rotation that requires a response in three minutes or less needs to have at least two engineers ready and able to respond within that time frame in order to ensure coverage for basic human needs. Five-minute response schedules are a bit more forgiving. However, both require handoff during commutes and explicit planning for periods of personal unavailability. In this situation, a page might go simultaneously to all on-call engineers, although a common configuration is to designate an alerting order: alerts go first to the primary engineer, then the secondary if the alert is not acknowledged, and so on. These response windows also require the on-caller to carry a phone, a laptop, or both at all times during their shift, depending on whether they are required to begin actively working on the incident or just to acknowledge it within the required response time.
-->

实际上，任何需要三分钟或不到三分钟时间作出反应的轮换，都需要至少两名工程师准备好，并能够在这一时限内作出反应，以确保满足人类的基本需要。五分钟的回复时间表更让人宽容。然而，这两项要求都要求在通勤期间交割，并对个人无法前往的时期进行明确的规划。在这种情况下，一个页面可能同时通向所有值班工程师，虽然一个共同的配置是指定告警令：告警先到初级工程师，然后如果告警不被承认，则再到次要，等等。这些响应窗口还要求待命人员携带手机，笔记本电脑，或者在值班期间随时同时携带，这取决于是否要求他们开始积极处理事件，或者只是在规定的响应时间内承认。

<!-- English original
If the response requirement is 30 minutes or more, on-callers have the flexibility to finish a commute, run errands, and even go out to dinner with friends or family while on-call. Depending on the expectations, they might not even need <a id="ref-id1790"></a>to carry a laptop with them.
-->

如果回应要求为 30 分钟或以上，随叫随到的人可以灵活地完成通勤，跑腿，甚至可以在值班期间与朋友或家人一起出去吃饭。根据预期，他们甚至可能不需要<a id="ref-id1790"></a>携带笔记本电脑。

<!-- English original
<a id="sec-7"></a>
-->

<a id="sec-7"></a>

<!-- English original
### System Properties
-->

### 系统特性

<!-- English original
Some services <a id="ref-id1791"></a><a id="ref-id1792"></a>can tolerate lower response times and/or less coverage because the system is designed in a way that service degradation or even downtime can be temporarily tolerated. This may be the case if the service is not in the serving path of any critical user interactions, dependent systems are able to gracefully degrade if the service fails, or the service has self-healing properties. For example, a batch service that runs once per day to clean up data may only need someone to respond within business hours. As another example, a recommendation engine may not be critical to the system if the system can leverage intelligent defaults when the engine is down.
-->

一些服务<a id="ref-id1791"></a> <a id="ref-id1792"></a>可以容忍较低的响应时间和/或更少的覆盖，因为系统的设计方式是服务退化甚至停机时间可以暂时容忍。如果服务没有在任何关键用户路径的可用路径上，依赖系统能够优雅地降解，如果服务失败，或者服务具有自我愈合的属性，则可能出现这种情况。例如，每天运行一次的批量服务来清理数据，可能只需要有人在营业时间内做出回应。另一个例子是，如果系统在引擎下沉时能够利用智能默认，那么推荐引擎可能不会对系统至关重要。

<!-- English original
<a id="sec-8"></a>
-->

<a id="sec-8"></a>

<!-- English original
### Customer Requirements
-->

### 客户要求

<!-- English original
Customer requirements <a id="ref-id1793"></a>may add constraints to the design of an on-call rotation. For example, some customers may request that responders be physically located within their region or country. Other customers may request that the engineers meet citizenship, immigration, or employment status requirements or have specific certifications or clearances.
-->

<a id="ref-id1793"></a> 客户要求可能会给轮值的设计增添限制。例如，一些客户可能要求将答复者实际设在其区域或国家内。其他客户可要求工程师满足公民身份、移民或就业身份要求，或有具体的证明或许可。

<!-- English original
Organizations that agree to such requests will have to build response teams that satisfy the customer’s location, time zone, and personnel requirements. However, with more geographically diverse teams, additional constraints often affect on-call schedules, such as differential pay for on-call work, limits on consecutive days on-call, limits on hours worked per week, or restricted times in which on-call is not permitted.
-->

同意这种要求的组织必须建立能够满足客户地点、时区和人员要求的响应团队。然而，由于队伍地域较为多样化，额外的限制往往会影响值班时间表，如值班工作的报酬差别，连续天数的限制值班，每周工作时间的限制，或者不允许值班的限定时间。

<!-- English original
Satisfying a wide variety of requirements may require creativity, including relying on other teams, functions, or even companies to achieve the necessary geographical diversity. With this approach, the main challenge is having sufficient tooling, documentation, policies, and training. Additionally, more complex incidents will likely still require occasional escalation to subject matter experts. The escalations themselves may have further restrictions.
-->

满足各种要求可能需要创造性，包括依靠其他团队、职能，甚至公司来实现必要的地域多样性。采用这种方法，主要挑战是掌握足够的工具、文件、政策和培训。此外，更复杂的事件仍可能需要专题专家偶尔升级。升级本身可能具有进一步的限制。

<!-- English original
<a id="sec-9"></a>
-->

<a id="sec-9"></a>

<!-- English original
### Additional Implementation Considerations
-->

### 实施时的其他考虑

<!-- English original
Planning sustainable <a id="ref-id1794"></a>on-call rotations requires balancing numerous considerations, which becomes labor-intensive when performed manually. A constraint solver can ensure compliance with local laws and policies without overloading planners. Google utilizes an internal on-call optimizer to manage these variables and ensure fairness. Similar tools are available publicly to assist with this task.
-->

规划可持续<a id="ref-id1794"></a>轮值需要平衡许多考虑因素，这些考虑因素在人工操作时会变成劳动密集型的。解决制约问题的机构可以确保当地法律和政策得到遵守，而不会使规划者负担过重。Google 利用内部值班优化器来管理这些变量并确保公平。也公开提供类似工具，协助完成这项任务。

<!-- English original
If no solution exists given the constraints, the organization will have to decide what constraints to relax. For example, if it’s infeasible to staff a dual-site, follow-the-sun model for 24×7 response, the organization can compromise on response time requirements, offer compensatory time, or have a nontraditional work schedule. While these compromises are not ideal, they are better than risking employee burnout by expecting constant, around-the-clock availability for extended durations.
-->

如果鉴于这些限制，没有解决办法，则本组织必须决定放松哪些限制。例如，如果工作人员无法采用 24x7 反应的双站式、太阳后继模式，该组织可以就反应时间要求作出妥协，提供补偿时间，或制定非传统的工作时间表。虽然这些妥协并不理想，但比在较长的时间内通过持续、24 小时可用性的预期来让雇员陷入火热，这要好得多。

<!-- English original
<a id="sec-10"></a>
-->

<a id="sec-10"></a>

<!-- English original
### Escalation Rotations
-->

### 升级响应轮值

<!-- English original
In addition <a id="ref-id1795"></a><a id="ref-id1796"></a>to the core on-call rotations for services, organizations often need to create escalation rotations. The most common is an incident response team (see [“Incident Response Teams”](#ref-ch10_incident_response_teams)) staffed with seasoned responders who are paged into more complex and longer-running incidents that span teams and even functions. Because escalation rotations are invoked less frequently than product rotations, they can be scheduled more flexibly. However, the cognitive load of these escalations is high. Sustainability is an important concern for these rotations as well.

> <a id="ref-ch10_sidebar_incident_management_at_google"></a>
>
> **Incident Management at Google**
>
> *Incident Management at Google* (IMAG) is <a id="ref-IMAG"></a><a id="ref-incdntman_imag"></a>Google’s standardized framework for effectively dealing with all types of incidents, including service outages. Adapted from the [Incident Command System](https://oreil.ly/4LY28) developed by emergency response agencies in the United States and widely used internationally, it establishes an operational structure with clear roles, responsibilities, and communication channels that expand or shrink easily to meet the needs of the immediate situation.
>
> There are three primary roles:
>
> **Incident commander**
>
> Leads and coordinates the overall response, assigns tasks, and makes decisions
>
> **Communications lead**
>
> Ensures communication channels are established, documents the state of the outage, and regularly updates stakeholders
>
> **Operations lead**
>
> Performs the investigations and actions required to triage, mitigate, and resolve the outage at the direction of the incident commander
>
> The incident commander owns all roles until they are delegated. For simple outages, it is possible for the incident commander to perform all roles if they are sure that they can communicate effectively, stay in control of the incident response, and work with other responders to resolve the incident. If they feel that they cannot perform all of these roles simultaneously, they need to activate the other responder roles.
>
> In more complex incidents, there is only one incident commander for the overall incident, but depending on the scale, complexity, and other circumstances, multiple people might serve in the other roles. For example, if an incident is impacting customers, there can be both an internal communications lead and an external communications lead. The information presented to these audiences is obviously different.
>
> Google tracks incidents on an internal incident management platform, where anyone responding to the incident can see and update status, while the system ensures established practices are maintained. The platform follows the same detect, triage, mitigate, resolve, and learn approach outlined in [“The Lifecycle of an Incident”](#ref-ch10_the_lifecycle_of_an_incident), and allows transition to any state at any time because of the often nonlinear flow of incidents.
>
> For complex incidents, Google sometimes creates a tracking hierarchy. At the top is a parent incident, with the overall incident commander coordinating the full response—typically a member of an incident response team. Underneath that is a tree of child incidents, with each service having its own responders. This allows a “divide and conquer” approach while still making sure the response is fully coordinated by a single person, avoiding confusion about who is in charge and letting the people most familiar with their services make the decisions for their areas of expertise.
>
> Google’s approach to incident management follows a key principle: move the decision to the information. We recognize that in high-stress, high-urgency situations, the people with the most context about the system should be making the calls. The incident commander of an outage is fully empowered to make decisions, take actions, and bring in any person they need to resolve the<a id="ref-id1798"></a><a id="ref-id1799"></a> situation.
-->

此外<a id="ref-id1795"></a><a id="ref-id1796"></a>到核心值班服务轮换，组织往往需要建立升级轮换。最常见的是一支事件响应团队（参见[“事件响应团队”](#ref-ch10_incident_response_teams)），配备了有经验的应答人员，他们被呼唤到更复杂和运行时间更长的跨团队甚至功能的事件中。由于升级旋转比产品旋转频繁，因此可以更灵活地安排。然而，这些升级的认知负荷很大。可持续性也是这些轮换的一个重要关切。

> <a id="ref-ch10_sidebar_incident_management_at_google"></a>
>
> **事件管理 at Google （中文（简体） ）。**
>
> *事件管理 at Google （中文（简体） ）。* （IMAG）是<a id="ref-IMAG"></a> <a id="ref-incdntman_imag"></a> Google 有效处理包括服务在内的各类事件的标准化框架服务中断。由美国应急机构开发的[事件指挥系统](https://oreil.ly/4LY28)并广泛在国际上使用，它建立了一个业务结构，具有明确的角色，责任，以及通信渠道，可以扩大或容易缩小，以满足当前形势的需要。
>
> 有三个主要角色：
>
> **事件指挥官**
>
> 领导和协调总体应对工作，分配任务，作出决策。
>
> **通信牵头**
>
> 确保建立沟通渠道，记录服务中断 状态，并定期更新利益相关方
>
> **业务牵头**
>
> 进行调查和采取必要行动，按照事件指挥官 指示进行分解、减轻和解决服务中断
>
> 事件指挥官拥有所有角色，直到他们被授权。简而言之服务中断，事件指挥官如果确信可以有效沟通，保持控制事件响应，并与其他应答者合作解决事件，则可以发挥所有角色。如果他们觉得自己不能同时履行所有这些角色，他们就需要激活其他的应答角色。
>
> 在更复杂的事件中，整个事件只有 1 事件指挥官，但视规模，复杂程度和其他情况而定，多人可能担任其他角色。例如，如果事件正在影响客户，既可以有内部通信线索，也可以有外部通信线索。提供给这些受众的信息显然不同。
>
> Google 追踪内部事件管理平台上的事件，任何对事件作出反应的人都能看到和更新状态，而系统则确保既定做法得以维持。该平台遵循[“事故的生命周期”](#ref-ch10_the_lifecycle_of_an_incident)中概述的相同检测，分解，缓解，解决，学习的方法，并允许随时向任何状态过渡，因为事件往往非线性流动。
>
> 对于复杂的事件，Google 有时会建立追踪等级。顶部是母体事件，整体上事件指挥官协调了全方位的反应——典型的是一个事件响应团队的成员。里面是一棵儿童事件之树，每个部门都有自己的应对者。这允许采取“分裂和征服”的办法，同时确保对策由一人充分协调，避免对谁负责产生混淆，并让最熟悉其服务的人为其专长领域作出决定。
>
> Google 其处理事件管理的方法遵循了关键原则：将决定移到信息上。我们认识到，在压力大、局势紧急的情况下，最了解该系统的人应该打电话。事件指挥官 一个服务中断完全有权作出决定，采取行动，并带任何需要的人来解决<a id="ref-id1798"></a> <a id="ref-id1799"></a> 情况。

<!-- English original
<a id="ref-ch10_incident_response_teams"></a>
-->

<a id="ref-ch10_incident_response_teams"></a>

<!-- English original
<a id="sec-11"></a>
-->

<a id="sec-11"></a>

<!-- English original
## Incident Response Teams
-->

## 事件响应团队

<!-- English original
An incident response team (IRT) is <a id="ref-id1801"></a>typically a group of experienced engineers, often seasoned SREs, who provide support and coordination during significant, complex, or wide-reaching incidents. Their primary goal is to efficiently resolve major issues by quickly mitigating the impact and ensuring effective communication among all involved stakeholders.
-->

事件响应团队（IRT）是<a id="ref-id1801"></a> 典型的一群经验丰富的工程师，他们经常是 SRE ，在重大，复杂或影响深远的事件中提供支持和协调。其主要目标是通过迅速减轻影响和确保有关各方之间有效沟通，有效地解决重大问题利益相关方。

<!-- English original
If SREs are good at handling outages, why are IRTs even necessary? They usually get involved through escalation when an incident spans multiple services or teams, or exceeds the capacity of the initial responders. IRTs may even be paged directly if the incident matches certain criteria. These teams provide an important complement to general SRE response: they act as a higher-level coordinator of more specialized SRE teams.
-->

如果 SRE 能处理服务中断，为什么 IRTs 甚至有必要？当某一事件跨越多个服务或团队时，或者超过初始响应者的能力时，它们通常会通过升级而介入。IRTs 如果事件符合某些标准，甚至可以直接呼呼。这些团队为一般 SRE 回应提供了重要的补充：他们作为更专业的 SRE 团队的高级协调员。

<!-- English original
IRTs at Google often differ structurally and/or operationally depending on their area of responsibility, but most share these characteristics:
-->

IRTs 载于 Google，通常因其责任领域而结构上和/或业务上有所不同，但大多数都具有这些特点：

<!-- English original
**Incident command**
-->

**事件命令**

<!-- English original
Often taking on the incident commander role to manage the overall response
-->

经常承担事件指挥官 管理总体对策的作用

<!-- English original
**Coordination**
-->

**协调**

<!-- English original
Orchestrating the efforts of multiple teams and responders, including triage
-->

指挥多个团队和应答者的努力，包括分门别类

<!-- English original
**Communication**
-->

**通讯**

<!-- English original
Ensuring clear and timely communication with other teams and to stakeholders, including up the leadership chain and often to external customers
-->

确保与其他团队和利益相关方，包括领导链上层，并经常与外部客户进行明确和及时的沟通

<!-- English original
**Escalation**
-->

**升级**

<!-- English original
Knowing who to page and how to escalate further when needed, potentially involving other IRTs or subject matter experts
-->

了解谁可呼叫，以及在需要时如何进一步升级，可能涉及其他 IRTs 或专题专家

<!-- English original
**Resource allocation**
-->

**资源分配**

<!-- English original
Finding and allocating resources to address the incident
-->

寻找和分配资源处理这一事件

<!-- English original
**Technical expertise**
-->

**技术专长**

<!-- English original
Providing broad technical knowledge to guide troubleshooting and mitigation efforts
-->

提供广泛的技术知识，指导解决问题和缓解工作

<!-- English original
<a id="sec-12"></a>
-->

<a id="sec-12"></a>

<!-- English original
### Organization
-->

### 组织方式

<!-- English original
The optimal <a id="ref-irt_org_fed"></a>structure for an incident response team depends heavily on the scale of the organization and the complexity of its systems. While Google employs a variety of IRT models tailored to different product areas and functions (see [“SRE Managing Real-World Safety: An Example with Waymo”](22-SRE-in-Diverse-Environments.md#ref-ch22_sre_managing_real_world_safety_an_example_with_waymo)), external organizations should choose a style that matches their operational situation.
-->

事件响应团队的最佳<a id="ref-irt_org_fed"></a>结构在很大程度上取决于组织的规模及其系统的复杂性。Google 虽然采用了各种 IRT 个适合不同产品领域和功能的模型（见[“SRE 管理现实世界安全：与 Waymo 一起的例子”](22-sre-in-diverse-environments.md#ref-ch22_sre_managing_real_world_safety_an_example_with_waymo)），但外部组织应当选择一种符合其业务状况的风格。

<!-- English original
<a id="sec-13"></a>
-->

<a id="sec-13"></a>

<!-- English original
#### Large organizations: Federating incident response
-->

#### 大型组织：联合开展事件响应

<!-- English original
Large organizations with broad product portfolios and complex infrastructure often find that a single, centralized IRT is insufficient. The coordination overhead and the breadth of domain knowledge required become too great. The NIST Computer Security Incident Handling Guide defines both centralized and distributed incident response team structures;<sup><a id="ref-id1802-marker"></a>[1](#ref-id1802)</sup> however, in practice, large technology companies often combine these into a hybrid or federated model to balance central coordination with localized expertise.
-->

拥有广泛产品组合和复杂基础设施的大型组织往往发现，单一的集中 IRT 是不够的。所需的协调间接费用和广泛的域知识变得太过庞大。电话 NIST 计算机安全事件处理指南，既定义集中处理，又界定分布处理事件响应团队结构；<sup><a id="ref-id1802-marker"></a>[1](#ref-id1802)</sup>然而，在实践中，大型技术公司往往将这些技术合并成一个混合或联合模式，以平衡中央协调与本地化专门知识。

<!-- English original
In this federated model, the organization maintains a “global” or “core” IRT alongside multiple IRTs specific to particular product areas (PAs):
-->

在这个联合模式中，本组织维持一个“全球”或“核心”IRT，同时保留一个针对特定产品领域的多个 IRTs（PAs）：

<!-- English original
**Global IRT**
-->

**全球 IRT**

<!-- English original
This <a id="ref-id1803"></a>team handles incidents that affect core infrastructure or span multiple business units, functioning as a central coordinating body. Its members are experts in large-scale coordination and crisis management. At Google, Tech IRT fulfills this role, responding to major outages that impact fundamental infrastructure.
-->

<a id="ref-id1803"></a> 这个团队处理影响核心基础设施或跨越多个业务单位的事件，作为一个中央协调机构运作。其成员是大规模协调和危机管理专家。at Google，Tech IRT 完成这一角色，应对影响基本基础设施的重力服务中断。

<!-- English original
**PA-specific IRTs**
-->

**PA- 具体 IRTs**

<!-- English original
These <a id="ref-id1804"></a>teams are embedded within specific product areas or business units. They possess deeper domain context than the core IRT but broader systems awareness than service teams. They handle large incidents within their specific domains. At Google, teams like Cloud IRT, Search IRT, and YouTube SRE IRT exemplify this pattern, providing specialized response for their respective platforms.
-->

<a id="ref-id1804"></a>这些团队嵌入特定产品领域或业务单位。它们拥有比核心更深的域域背景 IRT，但比服务团队更广阔的系统意识。他们处理各自具体领域内的大型事件。在 Google，Cloud IRT，Search IRT，YouTube SREIRT 等团队都体现了这种模式，为各自平台提供了专门的响应。

<!-- English original
Several best practices contribute to successfully introducing incident response teams to an established organization:
-->

几种最佳做法有助于成功地向一个既定组织引进事件响应团队：

<!-- English original
**Define clear escalation triggers**
-->

**界定明确的升级触发因素**

<!-- English original
Avoid ambiguity about when to engage which team. Use objective criteria such as the number of services impacted, duration of impact, or customer severity.
-->

避免在何时与哪支队伍交战的问题上出现模糊不清之处。采用客观标准，如受影响服务的数量、影响期限或客户严重程度。

<!-- English original
**Maintain a unified command framework**
-->

**维持一个统一的指挥框架**

<!-- English original
Even with multiple teams, the roles (incident commander, communications lead, operations lead) must remain consistent. A responder moving from a service team to a PA-specific IRT should encounter the same operational language and expectations.
-->

即使有多个团队，角色（事件指挥官，通信领头，业务领头）也必须保持一致性。从服务团队向 PA-特定 IRT 移动的响应者，应遇到相同的操作语言和期望。

<!-- English original
**Foster a community of practice**
-->

**培养实践社区**

<!-- English original
Regular training and joint exercises between the core IRT and PA-specific IRTs help build trust and ensure smooth handoffs during real incidents.
-->

核心 IRT 和 PA-具体 IRTs 之间定期开展培训和联合演习，有助于建立信任，并确保在实际事件中顺利进行交割。

<!-- English original
**Beware of coordination overhead**
-->

**注意协调间接费用**

<!-- English original
Adding more teams can increase communication latency. Ensure that the engagement of an IRT clarifies command rather than adding another layer of bureaucracy.
-->

增加队伍可以增加沟通延迟。确保 IRT 的参与澄清命令，而不是增加另一层官僚主义。

<!-- English original
**Prevent skill atrophy**
-->

**防止技能萎缩**

<!-- English original
Service teams must not become overreliant on IRTs. The IRT’s primary value is coordinating the response and handling complex failure modes, not basic firefighting. Service teams must remain capable of handling routine<a id="ref-id1805"></a> incidents.
-->

服务团队决不能过度依赖 IRTs。IRT 首要价值是协调反应和处理复杂的故障模式，而不是基本的消防。服务团队必须保持处理例行事件的能力<a id="ref-id1805"></a>。

<!-- English original
<a id="sec-14"></a>
-->

<a id="sec-14"></a>

<!-- English original
#### Small organizations: Bootstrapping the first IRT
-->

#### 小型组织：组建首支事件响应团队

<!-- English original
For smaller <a id="ref-irt_org_princmod"></a>organizations, dedicated, full-time IRT staffing is rarely justifiable. The pager load is typically too low to maintain skills, and the cost is prohibitive. Instead, the goal is to create a repeatable pattern for handling “black swan” events without dedicated headcount. An effective pattern for a smaller organization is a per-incident swarm model.
-->

对于规模较小的<a id="ref-irt_org_princmod"></a>组织，专职的专职 IRT 人员配备很少是正当的。传呼器负荷一般过低，无法维持技能，成本也太高。相反，目标是建立一种可重复的模式，在没有专门人数统计的情况下处理“黑天鹅”事件。规模较小的组织的有效模式是每事件群的模式。

<!-- English original
This relies on a pool of experienced senior engineers who volunteer or are nominated to be on an escalation rotation. They perform their normal duties but are paged into major incidents to provide coordination and high-stakes decision-making support. This model leverages existing expertise without the cost of a dedicated team.
-->

这取决于一批有经验的高级工程师，他们自愿或被提名参加升级轮岗。他们履行正常职责，但被召见为重大事件，以提供协调和高度决策支持。这一模式在不花费专门团队费用的情况下，利用现有专门知识。

<!-- English original
Here are some best practices for introducing an IRT in a smaller organization:
-->

以下是在较小的组织中引入 IRT 的一些最佳做法：

<!-- English original
**Empower through inversion of authority**
-->

**通过权力倒置赋予权力**

<!-- English original
The single most important factor in bootstrapping an IRT is cultural, not structural. The organization must explicitly empower the incident responder (acting as incident commander) to make decisions and direct resources regardless of the normal management hierarchy.
-->

拖鞋中最重要的因素之一 IRT 是文化，而不是结构。该组织必须明确授权事件应对者（作为事件指挥官）无论正常的管理等级，都做出决策并直接提供资源。

<!-- English original
**Provide business context**
-->

**提供商业背景**

<!-- English original
Ensure that responders have access to business context (e.g., which customers are critical, what data is sensitive) before the incident occurs. This avoids the antipattern of relying on executives to make technical decisions in the moment because they are the only people with the necessary context.
-->

确保反应者在事件发生前能够了解商业环境（例如，哪些客户是关键，哪些数据是敏感的）。这避免了目前依赖高管们做出技术决定的反模式，因为他们是唯一具有必要背景的人。

<!-- English original
**Start small**
-->

**开始小**

<!-- English original
Begin with a small pool of trusted, senior engineers. Focus on establishing the process and building confidence before expanding the pool.
-->

开始是一群信任的高级工程师注重在扩大人才库之前建立进程和建立信任。

<!-- English original
**Avoid “incident theater”**
-->

**避免“事故剧场”**

<!-- English original
Do not equate a large number of people on an incident bridge with effective management. The response should be as large as it has to be and as small as it can be to be effective.
-->

不要把事故桥上的大批人等同于有效管理。对策应大而小，以至有效。

<!-- English original
**Protect volunteers from burnout**
-->

**保护志愿者免受烧伤**

<!-- English original
Because participants have day jobs, ensure that their IRT participation is recognized in performance reviews and that they are not penalized <a id="ref-id1806"></a>for focusing on an incident instead of their normal project work.
-->

由于参与者有白天工作，确保他们 IRT 参与在绩效审查中得到承认，并且不会因专注于事故而不是正常的项目工作而受到处罚<a id="ref-id1806"></a>。

<!-- English original
<a id="sec-15"></a>
-->

<a id="sec-15"></a>

<!-- English original
### Influence on Organizational Technical Policy
-->

### 对组织技术政策的影响

<!-- English original
Beyond managing crises, an <a id="ref-id1807"></a>IRT is uniquely positioned to influence broad technical policy. Because these teams see the most complex failures across the entire system, they can spot systemic risks that individual service teams might miss. They become powerful advocates for architectural improvements, standard platforms, and better observability practices across the company.
-->

除了管理危机之外，一个<a id="ref-id1807"></a> IRT 具有独特的地位，可以影响广泛的技术政策。因为这些团队看到整个系统最复杂的失败，他们可以发现单个服务团队可能错过的系统性风险。他们成为了整个公司的建筑改良，标准平台，以及更好可观测性做法的有力倡导者。

<!-- English original
<a id="sec-16"></a>
-->

<a id="sec-16"></a>

<!-- English original
### Potential Drawbacks
-->

### 潜在弊端

<!-- English original
Implementing IRTs <a id="ref-irts_trdofs"></a>involves trade-offs because it can introduce some risks. Used appropriately, the benefits outweigh them; however, here are some risks to be aware of:
-->

执行 IRTs <a id="ref-irts_trdofs"></a> 涉及权衡，因为它可以带来一些风险。适当使用的好处大于这些好处；然而，这里有一些风险需要意识到：

<!-- English original
**Coordination overhead**
-->

**协调间接费用**

<!-- English original
Introducing an IRT adds more people and a layer of coordination. This requires clear roles and communication to avoid confusion. Google minimizes this overhead by requiring IRTs to use the same framework used by incident response teams across the company (see the sidebar [“Incident Management at Google”](#ref-ch10_sidebar_incident_management_at_google)).
-->

引入一个 IRT 会增加更多的人，并增加一层协调。这需要明确的作用和沟通，以避免混淆。Google 将这种间接费用降到最低，要求 IRTs 使用全公司事件响应个团队使用的相同框架（见侧栏[“事件管理 载于 Google”](#ref-ch10_sidebar_incident_management_at_google)。

<!-- English original
**Handoffs**
-->

**交接**

<!-- English original
Transferring context from the initial responders to the IRT (and possibly back again once the severity of the incident is reduced) must be efficient and effective. The IRT is typically not the owner of the affected service and may require more context than a responder who regularly handles outages on the service.
-->

将上下文从最初的响应者转移到 IRT（一旦事件的严重程度降低，可能再次回归）必须高效高效。IRT 通常不是受影响服务的所有人，可能比在服务上经常处理服务中断的响应者需要更多的上下文。

<!-- English original
**Engagement latency**
-->

**交战延迟**

<!-- English original
Teams might delay paging the IRT, hoping to solve the problem themselves but potentially prolonging and worsening the impact. The value of IRTs is maximized when they are engaged early.
-->

团队可能会延迟呼救 IRT，希望自己解决问题，但有可能延长和恶化影响。IRTs 的值当它们早期参与时被最大化。

<!-- English original
**Availability**
-->

**可用性**

<!-- English original
Some IRTs, especially smaller or best-effort ones, rely on the availability of key experienced individuals. If these people are unavailable when needed, the purpose of the IRT is defeated.
-->

部分 IRTs，特别是较小或最优的，依靠关键经验个人的可用性。如果这些人在需要的时候无法到达，则 IRT 的目的就被击败。

<!-- English original
**Skill atrophy**
-->

**技能萎缩**

<!-- English original
If the IRT becomes a default escalation for any moderately difficult issue, service teams may lose their edge in handling incidents independently. An IRT should be viewed as a partner and a resource for exceptional circumstances, not a replacement for existing service-level on-call capabilities.
-->

如果 IRT 成为任何中等难度问题的默认升级，服务团队可能会失去独立处理事件的优势。IRT 应被视为一个伙伴，是特殊情况的资源，而不是对现有服务级别值班能力的替代。

<!-- English original
**Political considerations**
-->

**政治考虑**

<!-- English original
Friction can arise if service teams or even whole product divisions feel the IRT is infringing on their autonomy. This is especially true when IRTs are required to make difficult triage decisions that produce a suboptimal outcome for one group or service in order to reduce the <a id="ref-id1808"></a>total impact caused by the larger incident.
-->

如果服务团队甚至整个产品部门感到 IRT 侵犯了他们的自主权，就会产生滑动。当 IRTs 被要求做出难以分辨的决定，为某一群体或服务产生不理想的结果，以减少较大事件造成的<a id="ref-id1808"></a>总影响时，情况尤其如此。

<!-- English original
<a id="sec-17"></a>
-->

<a id="sec-17"></a>

<!-- English original
### Alternatives
-->

### 替代方案

<!-- English original
IRTs aren’t the <a id="ref-id1809"></a><a id="ref-id1810"></a>only answer to managing large and complex incidents. Some organizations adopt a consensus-driven model, and others ask executives and other leaders to run the response. Google’s experience is that these two approaches lead to slower mitigation and more confusion and stress. As such, Google prefers using incident response teams, but the alternatives may be appropriate for other organizations.
-->

IRTs 并非<a id="ref-id1809"></a><a id="ref-id1810"></a> 只回应管理大型复杂事件。一些组织采用协商一致驱动的模式，另一些组织则要求执行官和其他领导者来负责应对。Google 经验是这两种方法导致减缓速度较慢，并导致更多的混乱和压力。因此，Google 更喜欢使用事件响应个团队，但其他的替代方案可能适合其他组织。

<!-- English original
<a id="sec-18"></a>
-->

<a id="sec-18"></a>

<!-- English original
#### Consensus-driven response
-->

#### 以共识驱动响应

<!-- English original
When incidents span teams, one option for coordinating the overall response is to bring all the subject matter experts together in a forum—a situation room, chat space, virtual meeting, or call—and let the group build consensus on mitigation options. This approach can work if the group is small, aligned on objectives, and has a culture of high trust and psychological safety, aligning with Westrum’s model of a “generative culture” (see [Chapter 4](04-The-Cultural-Context-of-SRE.md#ref-ch04)).
-->

当事件跨越团队时，协调总体对策的一个选择是把所有主题专家聚集在一个论坛——一个情况室、聊天空间、虚拟会议或电话——让团队就缓解备选办法达成共识。如果这个团体规模小，与目标一致，并且具有高度信任和心理安全感的文化，与韦斯特鲁姆的“遗传文化”模式一致，这个办法就能奏效（见[第 4 章](04-the-cultural-context-of-sre.md#ref-ch04)）。

<!-- English original
The major downside of this approach is that it may take a while for the responders to come to consensus. Additionally, it can lead to groupthink and bad outcomes if consensus is prioritized at the expense of psychological safety. Even worse, if the organization demonstrates Westrum’s “pathological” culture, the consensus approach can turn political, with more assertive teams pushing the investigations in a direction that exculpates their team or blames others.
-->

这种办法的主要缺点是，答复者可能需要一段时间才能达成共识。此外，如果以牺牲心理安全感为代价优先达成共识，则可能导致群体思维和不良结果。更糟糕的是，如果该组织展示威斯特鲁姆的“病理”文化，那么共识方法可以变成政治性，而更自信的团队将调查推向可以指责他们的团队或责怪别人的方向。

<!-- English original
<a id="sec-19"></a>
-->

<a id="sec-19"></a>

<!-- English original
#### Executives as incident commanders
-->

#### 高管担任事件指挥官

<!-- English original
Some organizations<a id="ref-id1811"></a> default to having executives or other senior leaders act as de facto incident commanders rather than standing up a response team. The advantage of this approach is that executives are experienced at making difficult decisions and have more authority to garner resources. The challenge is that often executives have the least visibility of the technical complexity of the system and aren’t well versed in mitigation options, including the preplanned procedures teams might have in place to deal with these exact scenarios. This leads to the executives pulling information from the responders, trying to form a mental model of the system in the moment, and disrupting established workflows and procedures, which slows the response. Additionally, it makes a small set of senior leaders bottlenecks—or worse, single points of failure—during outages.
-->

一些组织<a id="ref-id1811"></a>默认由高管或其他高级领导作为事实上的事件指挥官，而不是建立反应团队。这种方法的优点是，管理人员在作出困难决定方面经验丰富，并拥有更大的权力来筹集资源。挑战在于，管理人员往往最不了解系统的技术复杂性，对缓解方案不熟悉，包括预先计划的程序团队可能已经到位，以处理这些确切的情况。这导致高管从响应者那里提取信息，试图在此时形成系统的精神模型，并干扰既定的工作流程和程序，从而延缓响应。此外，这还使得一系列高级领导人瓶颈——或者说更糟糕的单一失败点——在服务中断期间出现。

<!-- English original
Often, people want the executives to make incident response decisions out of fear that the engineers are missing business context. A better strategy is for the organization to make it possible for skilled responders to understand the business context through discovery, training, or frequent context sharing. As an example, Google occasionally has to make the decision to shut down certain racks in a datacenter to perform maintenance or reduce load on the cooling system. Being able to discover whether customers are running critical workloads in those racks is essential to making a quality decision about which rack to drain. As such, the information is queryable by incident response teams.
-->

人们往往希望高管们做出事件响应决定，因为担心工程师们会失去商业背景。更好的战略是，本组织通过发现、培训或经常分享情况，使技术熟练的应答者能够了解业务环境。例如 Google 偶尔不得不在数据中心关闭某些架子，以进行维护或减少冷却系统负荷。能够发现客户是否在这些架子上承担着重要的工作量，对于作出关于哪一个架子排水的质量决定至关重要。因此，这些信息可以被事件响应团队查询。

<!-- English original
Additionally, the power that executives have to garner resources can be granted to an incident response team. Google allows its IRT members to redirect capacity, commandeer resources, and pull in anyone necessary through the inversion of authority model discussed earlier.
-->

此外，行政主管必须获得的资源权力可以授予一个事件响应团队。Google 允许其 IRT 成员通过前述权力模式的倒置来重新定位能力，指令资源，并拉动任何必要的人。

<!-- English original
<a id="ref-ch10_the_lifecycle_of_an_incident"></a>
-->

<a id="ref-ch10_the_lifecycle_of_an_incident"></a>

<!-- English original
<a id="sec-20"></a>
-->

<a id="sec-20"></a>

<!-- English original
## The Lifecycle of an Incident
-->

## 事件的生命周期

<!-- English original
Incidents <a id="ref-id1812"></a>can be stressful, high-stakes situations. To make incident response go as smoothly as possible, follow a structured process that covers the various stages of response: detection, triage, investigation, mitigation, resolution, and learning. It’s important to note that incidents don’t always proceed in an orderly fashion through these steps. Sometimes an attempted mitigation triggers new symptoms that are then detected, or the mitigation fails and requires more investigation. In really complex incidents, there may be multiple workstreams of investigations and mitigation attempts.
-->

事件<a id="ref-id1812"></a>可以是压力大，高悬的情节。为了让事件响应尽可能顺利进行，遵循一个涵盖反应的不同阶段的有条理的过程：检测，分解，调查，缓解，解析，以及学习。事件并非总能有序地进行。有时，试图缓解会触发新的症状，然后被检测出来，否则缓解失败，需要更多的调查。在非常复杂的事件中，调查和缓解努力可能有多种工作流程。

<!-- English original
This section walks through the stages of the incident lifecycle, outlining the key activities and objectives for each phase. By breaking down the response into discrete steps, teams can focus on the right priorities at the right time.
-->

本节贯穿了事件生命周期的各个阶段，概述了每个阶段的关键活动和目标。通过将响应细分为离散的步骤，团队可以在合适的时间集中关注正确的优先事项。

<!-- English original
<a id="sec-21"></a>
-->

<a id="sec-21"></a>

<!-- English original
### Detection
-->

### 发现事件

<!-- English original
Detection is the moment <a id="ref-id1813"></a>when some symptom of the incident is apparent to either a person or a software system capable of responding. Examples include:

- Automated alerts firing based on SLOs or other monitoring
- Customers opening support cases
- Engineers noticing the system is no longer behaving as expected
-->

侦测是<a id="ref-id1813"></a> 事件的某些症状在一个人或能够作出反应的软件系统中明显出现的时刻。实例包括：

- 基于 SLO 或其他监控的自动告警射击
- 客户开立支助个案
- 发现系统已经不再如预期那样

<!-- English original
Ideally, most incidents are automatically detected. However, this is challenging in practice due to the sheer complexity of how users and systems interact. Chapters [8](08-Service-Level-Objectives.md#ref-ch08) and [9](09-Observability-and-Monitoring.md#ref-ch09) offer ideas for addressing these challenges.
-->

理想的情况是，大多数事件是自动发现的。然而，由于用户和系统互动的复杂程度，这在实践中是具有挑战性的。第[8](08-service-level-objectives.md#ref-ch08)和[9](09-observability-and-monitoring.md#ref-ch09)章提出了应对这些挑战的想法。

<!-- English original
<a id="sec-22"></a>
-->

<a id="sec-22"></a>

<!-- English original
### Triage
-->

### 初步分诊

<!-- English original
Triage is <a id="ref-incid_lfc_trg"></a>about understanding the severity of the situation and who needs to address it. The guiding principle here centers on the user experience. It can be tempting to jump to easy-to-measure signals like errors and latency as a means of resolving the early ambiguity of an incident. However, getting data that can tell you whether the people using the service are experiencing broken or severely degraded functionality is a higher priority in the triage process.
-->

Trage 是<a id="ref-incid_lfc_trg"></a>关于了解情况的严重性和需要解决的问题。指导原则以用户的经验为中心。可能诱导跳跃到诸如错误和延迟等容易测量的信号，作为解决事件早期模糊性的手段。然而，获取能够告诉你使用该服务的人是否正在经历功能中断或严重退化的数据是分解过程中的更高优先事项。

<!-- English original
You can’t triage situations you don’t know about, so encourage *anyone* in your organization to declare an incident early. It’s much better to overescalate and later recategorize the severity or stand down completely than to let an outage worsen because someone was afraid of being wrong or causing trouble. There should be no penalty (formal, cultural, or otherwise) for declaring an incident that turns out to be a false positive. The cost of investigating a declared outage is not zero, however, so the team responsible for triage should use automation, well-curated dashboards, etc. to lower this cost as much as possible. Watch out for political incentives too; if teams are punished for having outages, they will find ways to classify them as something else, which only hides the problem.
-->

也鼓励组织中的*任何人*提前宣布事件。更应该把严重性重新分类或完全退缩，服务中断更糟糕的是，有人害怕被错或者制造麻烦。宣布某一事件为虚假的正面事件，不应受到处罚（形式、文化或其他）。然而，调查一个申报服务中断的成本并不是零，因此负责分解的团队应该使用自动化，精密的仪表板等，以尽可能降低这一成本。注意政治激励；如果团队因拥有服务中断而受到惩罚，他们会找到方法将其归类为别的东西，这只会掩盖问题。

<!-- English original
When responding to an <a id="ref-id1814"></a>outage, rarely do you have the luxury of all the facts. Effective triage under pressure means making quality decisions with incomplete information, not waiting for a perfect diagnosis. The process starts by asking a few critical questions:

- How many users are affected?
- Is this a global issue or isolated to a single location?
- What critical user journeys are broken?
-->

当回答一个<a id="ref-id1814"></a>服务中断时，你很少拥有所有事实的奢侈。压力下的有效分化意味着在信息不完整的情况下做出高质量的决定，而不是等待一个完美的诊断。这一进程首先提出几个关键问题：

- 有多少用户受到影响？
- 这是全球性问题还是孤立在一个地点？
- 哪些关键用户路径被打破？

<!-- English original
The answers to these questions help decide the level of urgency and the tolerance for risk-taking during mitigation attempts. An incident that is widely visible to users can often be approached with a higher risk tolerance when choosing a mitigation strategy. An incident that is causing only minimal impact to users should be treated with more caution because the opportunity to accidentally make things worse is higher.
-->

这些问题的答案有助于确定缓解努力中的风险承担的紧迫性和容忍度。用户广泛可见的事件，在选择缓解战略时，往往可以更高的风险容忍度来处理。对用户影响很小的事件，应当更加谨慎地对待，因为意外使情况恶化的机会更大。

<!-- English original
During triage, accessible, clear outage data is more valuable than comprehensive information hidden in logs. Additionally, the following practices improve triage speed and accuracy:

- Avoid overindexing on a single source of information.
- Integrate automated alerts with customer support reports for a clearer view of impact. See also [“The Role of AI in Incident Response”](#ref-ch10_the_role_of_ai_in_incident_response) and [“Case Study: Detectr”](21-How-AI-Supports-SRE.md#ref-ch21_case_study_detectr).
- Use consolidated dashboards to view key metrics together rather than switching between tools.
-->

在分解，可访问，清晰服务中断数据比隐藏在日志中的全面信息更有价值。此外，下列做法提高了分解速度和准确性：

- 避免在单一信息来源上过度索引。
- 将自动告警与客户支持报告整合，以更清晰地了解影响。另见[“事件响应中 AI 的作用......”](#ref-ch10_the_role_of_ai_in_incident_response)和[“个案研究：探测器”](21-how-ai-supports-sre.md#ref-ch21_case_study_detectr)。
- 使用合并的仪表板来一起查看关键度量衡，而不是在工具之间切换。

<!-- English original
Tools and dashboards should be prepared in advance, and the team must be proficient with them.
-->

工具和仪表板应事先准备，队伍必须精通。

<!-- English original
Success in triage is not about finding the fix; it is about speed to accurate classification and appropriate escalation. If you correctly identify the severity, mobilize the right responders, and stop the bleeding (or escalate to make this happen), then you have succeeded. Even if it turns out to be a false alarm, a rapid triage that leads to a quick stand-down is a win, not a<a id="ref-id1815"></a> waste of time.
-->

分类的成功不是找到固定点；而是准确分类和适当升级的速度。如果你正确识别出严重程度，动员正确的响应者，并止血（或升级以达到此目的），那么你已经成功。即使事实证明是虚假的警报，导致快速站立的快速分解也是胜利，而不是浪费时间<a id="ref-id1815"></a>。

<!-- English original
<a id="sec-23"></a>
-->

<a id="sec-23"></a>

<!-- English original
### Investigation
-->

### 调查

<!-- English original
The investigation <a id="ref-id1816"></a>phase of incident response covers the activities meant to help the response team form a mental model of the incident so that they can be more effective at identifying potential mitigation strategies. The priority here is finding a path to mitigation, not deeply understanding what went wrong. Depending on the complexity of the system and the organizational maturity, investigations tend to follow one of three approaches:

- Root cause analysis
- OODA (observe, orient, decide, act)
- Multiple hypotheses
-->

事件响应的调查<a id="ref-id1816"></a>阶段涵盖旨在帮助反应团队形成事件心理模型的活动，以便它们能够更有效地确定潜在的缓解战略。这里的优先事项是找到减缓措施的途径，而不是深刻理解出问题的原因。根据系统的复杂性和组织成熟程度，调查倾向于遵循三种办法之一：

- 根因分析
- OODA （观察，方向，决定，行为）。
- 多种假设

<!-- English original
<a id="sec-24"></a>
-->

<a id="sec-24"></a>

<!-- English original
#### Root cause analysis
-->

#### 根因分析

<!-- English original
The idea <a id="ref-id1817"></a><a id="ref-id1818"></a>behind root cause analysis is to find “the one thing” that went wrong in the system and fix it. In this approach to investigation, responders tend to spend more time troubleshooting and debugging and may try to reproduce the issue in another environment. The main criticisms of root cause analysis (which we’ll explore in more detail in [Chapter 12](12-Safety-Engineering-for-SRE-with-STPA-and-CAST.md#ref-ch12)) are as follows:

- In any reasonably complex system, it’s very likely that multiple things will have gone wrong. Trying to find a single “cause” is reductive and may delay mitigation.
- Debugging and troubleshooting require deep expertise and the luxury of time. High-stakes incidents move fast, and the experts might not be available.
- Designation of a “root cause” can be political. Teams may refuse to join the response because they’re not responsible for that part of the system. Leaders may fixate on one error or defect because it fits their biases about what constitutes bad design or bad behavior.
-->

根因分析背后的<a id="ref-id1817"></a> <a id="ref-id1818"></a>思想是找出系统中出错的“唯一的东西”并修复它。在这种调查方法中，反应者往往花更多的时间来排除故障和调试，并可能试图在另一种环境中复制这个问题。根因分析的主要批评（我们将在[第 12 章](12-safety-engineering-for-sre-with-stpa-and-cast.md#ref-ch12)中更详细地探讨）如下：

- 任何合理的复杂体系中，都很有可能会出现多种错误。试图找到单一的“原因”是可减轻的，可能会拖延缓解。
- 调试和排除故障需要深层的专业知识和时间的奢侈。高收事件进展迅速，专家可能无法到场。
- 指定“根本原因”可以是政治性的。团队可能拒绝加入回应，领导人可能因为错误或缺陷而纠缠在某一个错误或缺陷上，因为这符合他们对什么构成不良设计或不良行为的偏见。

<!-- English original
<a id="sec-25"></a>
-->

<a id="sec-25"></a>

<!-- English original
#### OODA
-->

#### OODA 循环

<!-- English original
The OODA model, first <a id="ref-id1819"></a><a id="ref-id1820"></a>introduced by US Air Force Colonel John Boyd, addresses the downsides of root cause analysis by organizing the investigation efforts around understanding the situation and taking action, regularly recalibrating your mental model based on new information. Incident responders use alerts, dashboards, logs, and system diagrams to observe and orient themselves. They decide on a course of action, execute it, and learn from how the system responds.
-->

OODA 模式，第一<a id="ref-id1819"></a><a id="ref-id1820"></a>由 US 空军上校 John Boyd 引入，通过组织调查工作围绕了解情况并采取行动，解决了根因分析的缺点，根据新信息定期重新校正你的心理模型。事件应对器使用告警，仪表板，日志，以及系统图表来观察和定位自己。他们决定行动方针，执行，学习系统如何应对。

<!-- English original
Critics of the OODA approach point out that it still suggests a linear model of incident response, in which responders are working with one mental model and action at a time. Additionally, the *orient* and *decide* parts of the approach are complex cognitive activities, and the model does not provide guidance on how best to approach them. Finally, in highly complex systems, it can be difficult to understand whether an action actually led to perceived change in system behavior—the observed effect might have been a coincidence.
-->

OODA 方法的批评者指出，它仍然建议事件响应的线性模型，其中反应者一次用一个精神模型和行动来工作。此外，*东方*和*决定*部分的方法是复杂的认知活动，模型没有就如何最好地处理它们提供指导。最后，在高度复杂的系统中，很难理解某项行动是否实际导致所察觉的系统行为的变化——所观察到的效果可能是巧合。

<!-- English original
<a id="sec-26"></a>
-->

<a id="sec-26"></a>

<!-- English original
#### Multiple hypotheses
-->

#### 多种假设

<!-- English original
The multiple hypotheses approach<a id="ref-id1821"></a> to investigations moves responders away from linear thinking toward regularly forming and testing new hypotheses to explain system behavior and identify potential mitigation options. In this approach, responders treat the investigation as a process of disproving hypotheses until they are left with one that can inform a reasonable and safe mitigation. The advantages are:

- Responders can pursue multiple ideas in parallel.
- The framing reduces confirmation bias by asking responders to disprove ideas rather than confirm them.
- Mitigation is often faster because the first mitigation to work wins.
-->

多种假设方法<a id="ref-id1821"></a> 调查使响应者从线性思维转向定期形成和测试新的假设，以解释系统行为和确定潜在的缓解选择。在这种方法中，答复者将调查视为反驳假设的过程，直到他们能够提供合理和安全的缓解措施。其优点是：

- 反弹者可以平行地追求多种想法。
- 框架要求答复者反驳而不是确认这些想法，从而减少了确认偏差。
- 减缓速度往往更快，因为第一个减缓效果的减缓方式是获胜的。

<!-- English original
Of course, it also has downsides:

- Multiple responders are needed to fully realize the efficiencies.
- There is a higher coordination cost to ensure that people aren’t performing simultaneous mitigations that combine in unintended ways or create confusion.
- Coming up with hypotheses and experiments to test them is challenging work that requires a high degree of skills, experience, and expertise.
-->

当然，它也有缺点：

- 需要多个应对机构来充分实现效率。
- 协调成本较高，以确保人们不会同时进行缓解，
- 提出假设和实验来测试这些假设和实验，是具有挑战性的工作，需要高度的技能、经验和专长。

<!-- English original
Despite the challenges, however, this is the preferred approach at Google, as we have found it yields faster mitigation and a more coordinated response.
-->

然而，尽管面临挑战，这是 Google 的首选办法，因为我们发现，这种方法能够更快地减缓影响，并作出更协调的反应。

<!-- English original
<a id="sec-27"></a>
-->

<a id="sec-27"></a>

<!-- English original
### Mitigation
-->

### 缓解影响

<!-- English original
A primary goal <a id="ref-id1822"></a><a id="ref-id1823"></a>of incident response is to reduce the impact of the outage on the user by taking action. This goal takes priority over in-depth diagnosis. A mitigation-first mindset recognizes that the most damaging phase of any outage is the period in which users are experiencing breakage. Because expediency is critical during this phase, responders are often working with a limited understanding of the outage. Reducing the impact on users as quickly as possible—even if you can’t fully eliminate it—is preferable to attempting to fully understand why a service is broken before taking action.
-->

事件响应中的首要目标<a id="ref-id1822"></a><a id="ref-id1823"></a>是通过采取行动来减少服务中断对用户的影响。这一目标优先于深入诊断。缓解第一思维模式认识到任何服务中断中最有害的阶段是用户经历断裂的时期。由于在这一阶段的权宜之计至关重要，响应者往往对"服务中断"的理解有限。减少对用户的影响，即使你无法完全消除，也比试图在采取行动前完全理解为何服务被中断更为可取。

<!-- English original
Mitigation is most effective with a toolbox of [safe, “generic” strategies](https://oreil.ly/F334I) such as rollbacks, capacity increases, reboots, and traffic shifts, any of which can be applied broadly without requiring a deep understanding of the incident. Rather than being considered a separate phase, mitigation should be interwoven with investigation; applying a safe mitigation can act as a diagnostic experiment that reduces user pain while simultaneously ruling out some hypotheses. Once a mitigation succeeds, responders have space for a more thorough investigation.
-->

缓解效果最大的是工具箱[安全、“通用”战略](https://oreil.ly/F334I)，如回滚，容量增加，重潮，以及交通转移，其中任何一种都可以广泛应用，而不需要对事件有深刻的理解。缓解与其被视为单独的阶段，不如与调查相互交织；应用安全缓解可以起到诊断实验的作用，减轻用户的痛苦，同时排除一些假设。一旦缓解措施成功，反应方有进行更彻底调查的空间。

<!-- English original
The ability to safely mitigate incidents is ultimately an architectural property of the system. A system supports broad mitigation patterns only if its design is robust to specific emergency actions, such as rolling restarts, backward-compatible rollbacks, or rapid capacity increases. Additionally, the organization’s culture must be one where reasonable actions taken during mitigation are never the source of blame or punishment, even if the actions inadvertently exacerbate the incident. Leaders must avoid outcome bias, or “resulting,” where they judge actions not by the quality of the decision based upon the information available at the time, but by the results that could only be known in hindsight. In complex systems, cause and effect are not always obvious, and actions that appear safe one day can easily be unsafe the next due to software bugs or changes in system assumptions.
-->

安全减轻事故的能力最终是该系统的建筑财产。只有当系统的设计对具体的紧急行动，如滚动重启，落后兼容回滚，或者快速的能力增强，系统才会支持广泛的缓解模式。此外，该组织的文化必须是，在减轻影响期间采取的合理行动绝不是责备或惩罚的来源，即使这些行动无意中加剧了事件。领导人必须避免结果的偏向，或者“结果”，他们根据当时掌握的信息，而不是根据事后才能知道的结果，判断决定的质量。在复杂的系统中，因果关系并不总是显而易见的，而某一天看起来安全的行动，由于软件错误或系统假设的变化，下一天很容易不安全。

<!-- English original
During mitigation, safety is critical. Transparency, risk analysis, and predictable failure modes are required to reduce the likelihood of a mitigation making things worse. However, it is important to note that safety is not guaranteed through policy and compliance. More often, safety is achieved by having an organizational culture where individuals feel an ethical and professional responsibility and where the people closest to the information are empowered to make decisions. Additionally, all actions must be weighed against the risk of doing nothing; in outages, often the system is so broken that it’s worth taking relatively safe but speculative actions to get it working again quickly.
-->

在减缓灾害期间，安全至关重要。透明度、风险分析和可预测的失败模式是减少缓解使情况恶化的可能性的必要条件。然而，必须指出，安全没有通过政策和遵守得到保障。更常见的情况是，通过一种组织文化来实现安全，个人感到有道德和专业责任，最接近信息的人有权作出决定。并且，所有行动都必须与无所作为的风险相权衡；在服务中断中，系统往往被打破，值得采取相对安全但投机的行动，以便使其重新迅速运作。

<!-- English original
<a id="sec-28"></a>
-->

<a id="sec-28"></a>

<!-- English original
### Resolution
-->

### 解决问题

<!-- English original
Once an incident <a id="ref-id1824"></a>is mitigated, the emergency phase ends and focus shifts to resolution. In this phase, the system is returned to the stable state it was in before the incident: rollbacks are fully stabilized, temporary mitigations are complete, and so on. Unlike mitigation, which typically involves applying a temporary fix or workaround without necessarily knowing all the factors that contributed to the incident, during resolution the responders are expected to have a deeper understanding of the outage, and the produced solutions should reflect that understanding.
-->

一旦一个事件<a id="ref-id1824"></a>得到缓解，紧急阶段就结束，焦点转移到解决。在这一阶段，系统恢复到事件发生前的稳态：回滚完全稳定，临时缓解完成，等等。缓解通常涉及临时固定或绕行，而不一定知道造成事故的所有因素，与此不同，在解决过程中，应对者预期对服务中断有更深的理解，所产生的解决方案应反映这种理解。

<!-- English original
In the resolution phase, the velocity of the response can—and should—slow down. The intense pressure to restore the service is lifted, and the remaining responders may take a more measured approach to finding a stable solution. This transition allows the incident commander to reduce the size of the response team, freeing up people to return to their normal duties.
-->

在解决阶段，反应速度能够而且应该放慢。恢复服务的巨大压力被解除，剩下的响应者可能采取更审慎的方法寻找稳定的解决方案。这种过渡使得事件指挥官能够缩小反应团队的规模，使人们能够自由返回正常的职责。

<!-- English original
For an incident to move from “Mitigated” to “Resolved” in Google’s incident management tracking system, one or more of these conditions must be met:

- The primary cause or causes of the incident have been identified, and people are confident they won’t recur.
- A stable fix has been implemented, or the primary breaking change has been rolled back and blocked from redeployment.
- The incident no longer requires an active, organized incident response because the system is in a good enough state that work can be done according to normal timelines and processes.
-->

事件要从 Google 的事件管理追踪系统中的 " 解决 " 转向 " 解决 " ，必须满足其中一项或多项条件：

- 事件的主要原因已经查明，人们相信不会重演。
- 已实施稳定固定，或主要突破性改变被回滚，并阻止重新部署。
- 事件不再需要主动，有组织的事件响应，因为系统处于足够好的状态，可以按照正常的时间表和流程来完成工作。

<!-- English original
In complex incidents, it is often a best practice to declare a “wait and see” intermediate state after mitigation but before full resolution. This allows for a period of observation to confirm that the system is stable or for external parties or automated tests to verify that the impact has ended. In cases that involve a hierarchy of incidents, the parent incident might remain in this intermediate state until all child incidents are resolved. This prevents premature closure of incidents that might flare up again.
-->

在复杂的事件中，在减缓之后但在完全解决之前宣布“等待和看”中间状态往往是最佳做法。这样可以有一段时间的观察时间来确认系统是稳定的，也可以让外部方或自动测试来核实撞击是否已经结束。如果涉及分级事件，父母事件可能处于这种中间状态，直到所有儿童事件得到解决。这样做可以防止过早地结束可能再次爆发的事件。

<!-- English original
Once the incident commander, in consultation with other members of the response team, determines that the incident is fully resolved, they take the following actions:

- Conclude the emergency response measures.
- Explicitly communicate that the incident is resolved and closed on all channels used during the incident.
-->

事件指挥官经与反应团队其他成员协商，确定事件已完全解决后，采取以下行动：1。

- 完成应急处置措施。
- 明确告知事件解决，关闭事件期间使用的所有渠道。

<!-- English original
The focus then shifts to the final phase: learning from the incident through the postmortem process.
-->

随后焦点转移到最后阶段：通过事后复盘过程从事件中学习。

<!-- English original
<a id="sec-29"></a>
-->

<a id="sec-29"></a>

<!-- English original
### Learning
-->

### 学习

<!-- English original
After the <a id="ref-id1825"></a><a id="ref-id1826"></a>incident is resolved, the responders pivot to documenting the outage in preparation for post-incident analysis, completing any remaining work, such as creating bug reports to track known issues and action items. This is also where planning begins for larger efforts to address the underlying failure mode to prevent it from happening again. (How organizations learn from incidents is covered in more detail in [Chapter 11](11-Learning-from-Incidents.md#ref-ch11).) However, it’s important to explicitly stress here that learning from the incident is a critical part of the overall response.
-->

<a id="ref-id1825"></a><a id="ref-id1826"></a>事件解决后，反应者将记录服务中断的信号作为准备进行事件后分析，完成任何剩余的工作，如创建错误报告以跟踪已知的问题和行动项目。这也是解决根本失败模式以防止其再次发生的计划开始的地方。（各组织如何从事件中学习更详细见[第 11 章](11-learning-from-incidents.md#ref-ch11)。） 然而，在此必须明确强调从事件中学习是总体反应的关键部分。

<!-- English original
Additionally, capturing the responders’ experience is essential to that learning process. As such, it helps if incident response tools and processes make it easier to analyze pain points during the response. Recording the names and roles of participants, capturing the alerts and signals that fired, preserving notes and chat logs, and automatically recording key timeline events will go a long way toward making post-incident analysis faster and more effective. This data provides a wealth of information about which signals turned out to be red herrings, which tools didn’t work as expected, and which people ultimately needed to be involved to resolve the incident.
-->

此外，掌握答复者的经验对于学习过程至关重要。因此，如果事件响应工具和过程使得在反应过程中更容易分析疼痛点，则会有所帮助。记录参与者的姓名和角色，捕捉告警和发布信号，保存笔记和聊天日志，以及自动记录关键时间事件，将大大有助于使事件后分析更快，更有效。这些数据提供了大量信息，说明哪些信号变成了红色的，哪些工具没有预期的效果，

<!-- English original
<a id="sec-30"></a>
-->

<a id="sec-30"></a>

<!-- English original
## Collaboration and Communication
-->

## 协作与沟通

<!-- English original
The ideal incident<a id="ref-incdresp_colabacomm"></a><a id="ref-colab_incidresp"></a><a id="ref-comms_incdntres"></a> response is one where the alert goes straight to the person (or, as we’ll see soon, agent) best equipped to analyze and mitigate the situation. However, we often don’t get to experience this ideal, and many incidents require several people working together to resolve them. Unfortunately, as more people become engaged in a response, more effort is needed to communicate, coordinate, and ensure everyone is working from the same mental model. A response requiring tens—or worse, hundreds—of people might be a sign that the organization needs to invest in observability, training, or better practices. The goal is to have as many people as you need, but for that number to be as small as possible.
-->

理想事件<a id="ref-incdresp_colabacomm"></a><a id="ref-colab_incidresp"></a><a id="ref-comms_incdntres"></a>是反应，其中告警直接到人身上（或如我们很快看到的，智能体）最能分析并缓解局势。许多人需要合作才能解决问题。不幸的是，随着更多的人参与应对，需要做出更多努力来沟通、协调和确保每个人都从同样的精神模式出发工作。需要数十人，甚至更糟糕的数百人的反应，可能表明该组织需要投资于可观测性、培训或更好的做法。目标是拥有尽可能多的人，并且尽可能少。

<!-- English original
That being said, a good cultural norm during incident response is to encourage bringing in more people if responders feel stuck or need more expertise. In some organizations, incident responders might be afraid to page in more people, or they might not even know who to page. To minimize this friction, having a directory of all service rotations with clear instructions on how to reach out to the on-callers is helpful. However, in most organizations, there is still some amount of tacit knowledge required to identify the right people. This is another place where an IRT can be helpful: if nothing else, they know who to get involved.
-->

说到这一点，事件响应期间一个良好的文化规范是鼓励在反应者感到困窘或需要更多专业知识时，引进更多的人。在一些组织，事件应对者可能害怕在更多人中呼呼，或者他们甚至可能不知道谁在呼呼。为了尽量减少这种摩擦，有一个所有服务轮换的目录，并明确指示如何与待命人员联系，是有助益的。然而，在大多数组织中，仍然有一些需要的隐性知识来识别合适的人。这也是一个 IRT 可以有所帮助的地方：如果没有别的，他们知道谁参与其中。

<!-- English original
On-callers should be <a id="ref-id1827"></a>trained that when paged, they are expected to be focused on the incident and remain engaged for as long as they can be useful. However, once they are no longer useful, they should be encouraged to disengage. Humans are notoriously bad at passive monitoring for more than 30 minutes at a time, which includes waiting for their names to be mentioned in chats and calls. A responder who hasn’t been asked a question, provided input, or assigned a specific task in over an hour should be assumed to be disengaged.
-->

待命人员应<a id="ref-id1827"></a>训练，在呼叫时，他们要专注于事件，只要有用，就继续参与。然而，一旦不再有用，就应鼓励它们脱离接触。人类在被动监控时一次超过 30 分钟，声名狼藉地表现不良，这包括等待在聊天和通话中提及自己的名字。回答者若在超过一小时的时间里没有被问到、没有投入或分配具体任务，

<!-- English original
Additionally, response tends to be smoother when people explicitly page in other responders, as opposed to using casual communication mechanisms like email or chat. Paging sends a clear message that you’re urgently needed, and people shouldn’t feel like they have to constantly check email and chats outside of business hours. Also, engineers need focus time to do engineering work; a page-first norm allows them to enter a state of flow knowing they will be paged if needed.
-->

此外，当人们明确在其他响应者中呼呼时，反应往往比较平稳，而不是使用电子邮件或聊天等随意的通信机制。呼声发出一个明确的信息，即你迫切需要，人们不应该觉得他们必须不停地检查电子邮件和在工作时间之外聊天。另外，工程师需要时间来做工程工作；一个第一页的规范允许他们进入流动状态，知道在需要时会被呼叫。

<!-- English original
Encouraging responders to wait to be paged and to disengage if they are no longer needed can be counterintuitive. At Google, we favor a small number of incident response participants with clear roles and responsibilities. Folks are allowed to leave the response knowing that if they are needed again, they’ll be paged and asked to rejoin the response. Large organizations can make the mistake of engaging in “incident theater,” where they treat the volume of people on the incident bridge or sitting in the situation room as a signal of good incident management when it is not. This comes at a significant coordination cost.

> **Measuring the Effectiveness of Incident Response**
>
> Organizations often want to measure whether their incident response is effective or not. Typically, they focus on metrics like mean time to resolution (MTTR) or mean time to mitigation (MTTM). The challenge with these metrics is not just that averages are misleading and fail to capture the variability of the data; it’s that different incidents have wildly different expected timelines for response. An incident that involves a single service returning errors on 100% of traffic after a rollout should take minutes, or at most hours, to resolve. However, resolving an incident requiring a physical intervention of some kind—hardware repair, water evacuation, full power recovery—would likely take multiple hours or days.
>
> Courtney Nash, who researches publicly available incident reports for [the VOID](https://www.thevoid.community), goes so far as to propose that measuring and *minimizing* the number of people or unique teams involved is a better metric for the effectiveness of incident response than common metrics like MTTR. This can seem counterintuitive because many assume that taking an “all-hands-on-deck” approach demonstrates the right organizational culture. However, the “more is better” approach to incident response ignores the opportunity cost of having too many engineers involved and increases the coordination costs.
>
> In fact, Dr. Laura Mcguire talks about the [“cost of coordination”](https://oreil.ly/40d9s) as a way to reason about response effectiveness. While there is no single metric that captures this cost, understanding aspects like how long it takes new responders to come up to speed, how often responders are interrupted to provide status updates, and the number of different communication channels or tools involved in the response can lead to deeper insights on how to improve response.
>
> Looking at the number of people involved, costs of coordination, or other activity-related metrics is a good way to find patterns that can lead to improvements in processes and tools. These patterns can provide deeper insights than high-level metrics such as MTTR or MTTM.
-->

鼓励回应者等待呼叫，如果不再需要他们，则脱离接触，这可能会是反直觉的。at Google，我们赞成少数事件响应参与者，他们有明确的角色和责任。民众若再需要，便会接到呼救，要求重新回复。大型组织可以错误地参与"事件剧场"，他们把事件桥上或情况室里的人数量当作好兆头事件管理，如果不是的话。这样做需要大量协调费用。

> **衡量成效事件响应**
>
> 各组织往往想要衡量其事件响应是否有效。通常，它们侧重于衡量标准，如分辨率的平均值（MTTR）或缓解的平均值（MTTM）。衡量标准的挑战不仅仅是平均数据具有误导性，无法反映数据的可变性；不同的事件有截然不同的预期反应时间表。涉及单一服务在推出后 100%的流量回错的事件，应当花费几分钟，或者最多几个小时才能解决。然而，解决需要某种物理干预的事故——修理硬件、水后送、完全恢复电力——可能需要几个小时或几天。
>
> Courtney Nash 研究了公开的事故报告[数据 VOID](https://www.thevoid.community)，甚至提出，衡量和*最小化*参与的人数或独特团队是衡量事件响应效果的更好的尺度，比普通的衡量标准如 MTTR。这似乎与直觉相反，因为许多人认为，采取“一手抓”的做法表明了正确的组织文化。然而，事件响应的“更好”办法忽视了让太多工程师参与的机会成本，并增加了协调成本。
>
> 事实上，医生。Laura Mcguire 谈到"[“协调费用”](https://oreil.ly/40d9s)"，以此来解释反应效果。虽然没有单一的衡量标准来记录这一成本，但了解一些方面，如新回应者需要多长时间才能跟上速度，响应者多久被打断才能提供状态更新，而参与响应的不同沟通渠道或工具的数量，可以导致关于如何改进响应的更深入的见解。
>
> 审视所涉人数、协调费用或其他与活动有关的衡量标准，是找到可导致改进进程和工具的模式的良好途径。这些模式可以提供比高层次的度量标准更深的洞察力，如 MTTR 或 MTTM。

<!-- English original
There are several <a id="ref-id1829"></a>antipatterns to watch out for here. In large organizations, stakeholders may join incident responses to try to expedite mitigation or to satisfy their curiosity. These well-meaning individuals can inadvertently delay mitigation by interrupting the flow of the discussion, distracting responders from key tasks, or, in the worst case, demoralizing them.
-->

有几个<a id="ref-id1829"></a> 抗帕特森人在这里小心。在大型组织中，利益相关方可以加入事件应对，试图加快缓解或满足他们的好奇心。这些善意的个人可能会无意中拖延缓解，因为会干扰讨论的进行，分散对关键任务的响应者注意力，或者在最坏的情况下，会使他们士气低落。

<!-- English original
If people join the response and start engaging in the following behaviors, the incident responders should gently redirect them:
-->

如果人们加入响应，开始从事以下行为，事件响应者应该轻轻地引导他们：

<!-- English original
**Repeatedly asking for updates, ETAs, or customer-specific information**
-->

**反复要求更新 ETAs，或针对客户的信息**

<!-- English original
**Mitigation:** Responders should point them to where regular updates are being provided as part of the standard incident response process so they can follow along. This behavior is also a good sign that the response needs a communications lead (see the sidebar [“Incident Management at Google”](#ref-ch10_sidebar_incident_management_at_google)).
-->

**缓解：** 响应者应将其指向作为标准事件响应进程的一部分提供定期更新的地方，以便它们可以遵循。这种行为也是个好迹象，表明反应需要通信线索（参见侧边栏[“事件管理 载于 Google”](#ref-ch10_sidebar_incident_management_at_google)）。

<!-- English original
**Making demoralizing statements about the length or pace of the response**
-->

**发表关于答复时间或速度的降级声明**

<!-- English original
**Mitigation:** Ask them to record their thoughts somewhere else and share them as constructive suggestions during post-incident analysis.
-->

**缓解：** 要求他们在别处记录他们的想法，并在事发后分析期间作为建设性建议分享。

<!-- English original
**Criticizing the system design or proposing major changes—e.g., rearchitectures or new features**
-->

**批评系统设计或提出重大改变——例如重新配置或新特征**

<!-- English original
**Mitigation:** As in the previous case, redirect them to contributing their ideas to the post-incident analysis.
-->

**缓解：** 和前一次一样，重新引导他们为事件后分析贡献他们的想法。

<!-- English original
**Asking frequent, rudimentary questions about the system**
-->

**经常提出有关该系统的基本问题**

<!-- English original
**Mitigation:** Point them to other resources for coming up to speed (e.g., search, documentation, or AI tools), or pair them with a more experienced responder.
-->

**缓解：** 指向其它资源来达到速度（例如搜索，文档，或 AI 工具），或用更有经验的响应器来配对。

<!-- English original
**Interfering with incident command by giving conflicting directions or overruling decisions**
-->

**通过提供相互矛盾的指示或推翻决定，干涉事件指挥**

<!-- English original
**Mitigation:** Give them a specific task to focus on, or, if they are better suited to lead the response, offer to hand over the incident commander role to reduce confusion <a id="ref-id1830"></a><a id="ref-id1831"></a><a id="ref-id1832"></a>and speed the response.
-->

**缓解：** 给他们一个具体的任务，让他们专注于，或者，如果他们更适合领导反应，提出交出事件指挥官的角色，以减少混淆<a id="ref-id1830"></a><a id="ref-id1831"></a><a id="ref-id1832"></a>，并加快反应。

<!-- English original
<a id="ref-ch10_training_and_practice"></a>
-->

<a id="ref-ch10_training_and_practice"></a>

<!-- English original
<a id="sec-31"></a>
-->

<a id="sec-31"></a>

<!-- English original
## Training and Development
-->

## 培训与发展

<!-- English original
Incident <a id="ref-id1833"></a><a id="ref-id1834"></a>management requires a set of skills that improve with experience. Fortunately, those skills can also be developed or improved *outside* of incidents.
-->

事件<a id="ref-id1833"></a><a id="ref-id1834"></a>管理需要一套技能，这些技能会随着经验而提高。幸运的是，这些技能也可以得到发展或改进*外部*。

<!-- English original
Techniques for incident management and response were covered extensively in [Chapter 14](https://sre.google/sre-book/managing-incidents) of the first edition of this book and [Chapter 9](https://sre.google/workbook/incident-response) of *The Site Reliability Workbook*. Here’s a brief recap:
-->

本书第一版[第 14 章](https://sre.google/sre-book/managing-incidents)和*网站可靠性工作手册*的[第 9 章](https://sre.google/workbook/incident-response)广泛介绍了事件管理的技术及回应。以下是一个简短的概述：

<!-- English original
**Disaster Resilience Testing (DiRT)**
-->

**灾害韧性测试（DIRT）**

<!-- English original
These periodic, <a id="ref-id1835"></a>organization-wide resilience exercises (formerly referred to as Disaster Recovery Testing at Google) validate system recovery and practice large-scale coordination. Integrate your incident management procedures into these tests to evaluate how teams handle simulated emergencies under realistic, cross-functional conditions. For more information, see [“Disaster Recovery and Resilience”](14-Testing.md#ref-ch14_disaster_recovery_and_resilience).
-->

这些定期<a id="ref-id1835"></a>全组织韧性演习（以前称为 Google 的灾后恢复测试）验证系统恢复，并进行大规模协调。将你的事件管理程序纳入这些测试中，评价团队在现实，跨功能的条件下如何处理模拟紧急情况。更多信息见[“灾后恢复和韧性”](14-testing.md#ref-ch14_disaster_recovery_and_resilience)。

<!-- English original
**Wheel of Misfortune**
-->

**不幸之轮**

<!-- English original
To <a id="ref-id1836"></a>build muscle memory and familiarity with diagnostic tools in a low-stress environment, incident response teams can regularly participate in localized role-playing simulations (see [Chapter 5](05-SRE-Hiring-Training-and-Career-Management.md#ref-ch05)).
-->

为了<a id="ref-id1836"></a>在低压环境中建立肌肉记忆和对诊断工具的熟悉，事件响应团队可以定期参与局部角色扮演模拟（参见[第 5 章](05-sre-hiring-training-and-career-management.md#ref-ch05)）。

<!-- English original
**Production reviews**
-->

**生产审查**

<!-- English original
These regular meetings <a id="ref-id1837"></a>analyze recent outages, review paging events, and track postmortem action items as a team (see the sidebar [“Production Meetings”](06-Organizational-Structures-for-SRE.md#ref-ch06_production_meetings)). Analyzing operational history in a collaborative setting accelerates the development of systems thinking and helps engineers calibrate their technical judgment.
-->

这些定期会议<a id="ref-id1837"></a>分析最近服务中断，回顾呼号事件，并作为一个团队追踪事后复盘行动项目（见侧栏[“会议”](06-organizational-structures-for-sre.md#ref-ch06_production_meetings)。在协作环境下分析运行历史可以加速系统思维的发展，并帮助工程师校准技术判断。

<!-- English original
**Onboarding and ongoing education**
-->

**在职和继续教育**

<!-- English original
The skills described in <a id="ref-id1839"></a><a id="ref-id1840"></a>this chapter can all be taught, making structured onboarding crucial to the success of new SREs on your team. Seasoned responders also benefit from periodic refreshers as systems and tools inevitably drift over time. Google has developed SRE EDU (see [“Formal training programs”](05-SRE-Hiring-Training-and-Career-Management.md#ref-ch05_formal_training_programs)), a peer-driven education program created and run by practicing SREs, for exactly this purpose.
-->

<a id="ref-id1839"></a> <a id="ref-id1840"></a> 本章描述的技能都可以被教授，使结构化的上岗对于你团队中的新 SRE 的成功至关重要。定期复习也使有季节性的应答者受益，因为各种系统和工具不可避免地随时间而漂移。Google 已经开发了 SRE EDU （参见[“正规培训方案”](05-sre-hiring-training-and-career-management.md#ref-ch05_formal_training_programs)），一个由练习 SRE 所创建和运行的同行驱动的教育方案，正是为了这个目的。

<!-- English original
<a id="sec-32"></a>
-->

<a id="sec-32"></a>

<!-- English original
### The Ghost in the Machine
-->

### 机器中的幽灵

<!-- English original
Managing the human element of an <a id="ref-id1842"></a>outage is just as important as (if not more important than) managing the technical aspects of an outage. Experience has taught us that the following less-obvious skills contribute to successful incident resolution:
-->

管理一个<a id="ref-id1842"></a>服务中断的人的因素与管理一个服务中断的技术方面同样重要（如果不是比它更重要的话）。经验告诉我们，以下不太明显的技能有助于成功解决事件：

<!-- English original
**Quick judgment**
-->

**快速判决**

<!-- English original
Making fast, quality decisions with limited information
-->

以有限信息作出迅速、高质量的决定

<!-- English original
**Remaining calm in a crisis**
-->

**危机中仍然平静**

<!-- English original
Staying composed in high pressure situations
-->

处于高压状态

<!-- English original
**Command-style leadership**
-->

**指挥式领导**

<!-- English original
Explicitly delegating work and aligning people on a common mental model
-->

明确下放工作，使人民适应共同的精神模式

<!-- English original
**Systems thinking**
-->

**系统思考**

<!-- English original
Keeping a holistic perspective and understanding feedback loops
-->

保持整体视角，理解反馈循环

<!-- English original
These skills are distinct from the education, training, and experience most engineers receive in their day-to-day work. This section examines what it takes to deliberately develop them for incident response.
-->

这些技能不同于教育、培训和大多数工程师在日常工作中获得的经验。本节探讨为这些开发而有意开发它们所需的条件事件响应。

<!-- English original
<a id="sec-33"></a>
-->

<a id="sec-33"></a>

<!-- English original
#### Developing judgment
-->

#### 培养判断力

<!-- English original
Decision making in an <a id="ref-id1843"></a>incident response requires thinking critically, evaluating evidence, checking for bias, and weighing trade-offs. However, these steps must happen quickly and with limited information. To improve the speed and quality of decision making in incident response, responders need to calibrate their judgment.
-->

<a id="ref-id1843"></a> 事件响应 在一个中的决策需要审慎的思考，评价证据，检查偏差，权衡。然而，这些步骤必须迅速进行，而且信息有限。为了提高事件响应决策的速度和质量，回应者需要校准判断。

<!-- English original
One of the best ways to improve judgment is to learn how others make decisions in similar situations. One strategy is to have an experienced and knowledgeable responder with a track record of quality decision making “think out loud” when faced with a tough decision. An observer listens to how this “high-judgment individual” processes information, weighs alternatives, and makes choices quickly. This allows the observer to calibrate their own decision-making processes. Shadowing is one way to create opportunities for this type of learning, but it works only if the experienced incident responders are deliberately explaining their thought processes.
-->

改进判断的最佳方法之一是了解其他人如何在类似情况下作出决定。一项战略是，在面临艰难决定时，有一个经验丰富、知识丰富的回应者，在作出高质量决策时“大声思考”。一位观察员聆听了这个“高判断力个人”如何处理信息，权衡各种选择，并迅速作出选择。这使得观察员能够调整自己的决策过程。影子是创造这种学习机会的一种方式，但只有经验丰富的事件应对者刻意解释他们的思维过程，影子才能奏效。

<!-- English original
Scenarios and simulations, as discussed in [Chapter 5](05-SRE-Hiring-Training-and-Career-Management.md#ref-ch05), also create opportunities to practice and calibrate judgment, as long as the participants are reflecting on their thought processes and getting feedback.
-->

设想和模拟，如[第 5 章](05-sre-hiring-training-and-career-management.md#ref-ch05)所述，也创造了练习和校准判断的机会，只要参与者在反思自己的思维过程并获得反馈。

<!-- English original
<a id="sec-34"></a>
-->

<a id="sec-34"></a>

<!-- English original
#### Staying calm in crisis
-->

#### 在危机中保持冷静

<!-- English original
Incident response <a id="ref-id1844"></a>depends on individuals being able to work together effectively under stress. To avoid the response getting derailed by frustration or fear, the responders need to stay calm regardless of whether the incident involves a single service, a multiservice cascading failure, or an actual disaster.
-->

事件响应 <a id="ref-id1844"></a> 取决于个人在压力下能否有效地合作。为了避免因挫折或恐惧而使反应脱轨，无论事件涉及单一服务，多服务连锁故障，还是实际灾难，反应者都需要保持冷静。

<!-- English original
While some people are naturally good at being calm in crisis, for those who aren’t, a commonly recommended tool is practicing *mindfulness*. Mindfulness involves a variety of techniques, but generally, the practice teaches people to observe, name, and release negative thoughts or feelings so they can focus on being present in the moment. Some of the most experienced incident managers at Google have found that regular meditation strengthens the mental muscle needed to pause, reset, and focus when frustration or fear is getting in the way of incident response.
-->

一些人自然在危机中很会冷静，*注意点*。意念涉及各种技巧，但一般来讲，这个实践教人们观察，命名，释放负面的思想或感觉，以便他们能够专注于在瞬间存在。部分最有经验的事件管理员 Google 发现，常规冥想会增强在挫折或恐惧逐渐妨碍事件响应时需要暂停，重置，以及集中的精神肌肉。

<!-- English original
In addition to mindfulness, using the incident response tooling and processes *outside* of stressful situations helps build calm during an incident by removing an additional source of stress: if everyone in the response is well versed in the tools and processes, no one is struggling to learn them during the outage. (This is also an argument for investing in the usability of incident response tooling.)
-->

除了注意外，使用事件响应 工具和过程*外部* 压力状况有助于在事件中通过消除另一个压力源来建立平静：如果反应中的每个人都精通工具和过程，那么在服务中断 期间没有人在学习这些手段和过程时挣扎。（这也是投资事件响应工具可用性的理由。）

<!-- English original
Finally, the incident lead can help here by making it safe for people to step away and take a small break if needed, even going so far as to kindly recommend that they do.
-->

事件线索可以帮助人们安全地离开，必要时可以稍稍休息，甚至可以建议他们这样做。

<!-- English original
<a id="sec-35"></a>
-->

<a id="sec-35"></a>

<!-- English original
#### Adapting leadership skills
-->

#### 调整领导方式

<!-- English original
While incident response <a id="ref-id1845"></a>requires standard leadership skills and practices such as communication, delegation, and transparency, they must be adapted for the high-pressure environment of an incident. In typical leadership scenarios, such as being a technical lead or manager, one might adjust their leadership approach to suit an individual’s style. However, effective incident response demands that leadership take a consistent “command and control” approach, being clear and explicit while still maintaining psychological safety.
-->

事件响应 <a id="ref-id1845"></a> 虽然需要交流，授权，透明等标准的领导技能和做法，但必须适应事件高压环境。在典型的领导方式中，例如担任技术领导或经理，人们可能会调整其领导方式，以适应个人的风格。然而，有效的事件响应要求领导层采取一贯的“指挥和控制”办法，既要明确又明确，同时仍要维护心理安全感。

<!-- English original
Delegating work to the responders is the first way this difference shows up. In a routine team meeting, a leader might seek interested volunteers by asking, “Who wants to investigate this issue?” Conversely, an incident commander should assign tasks directly to specific individuals with clear expectations to avoid the diffusion of responsibility. They might say, “\[Name\], please investigate the latest service rollout and report if its progress matches the timing and locations of our increased latency.” In larger incidents, the incident commander should refrain from taking on tasks themselves in order to focus on coordinating the response. This may feel awkward for leaders who like to take on unrewarding or toilsome work or deferring to their teams as a way of demonstrating “servant leadership,” a leadership approach characterized by managers sharing power and focusing on team needs first.
-->

这种差异首先体现在如何给响应人员分配工作。在日常团队会议上，负责人可能会问：“谁愿意调查这个问题？”但在事件响应中，为了避免责任分散，事件指挥官应把任务直接分派给具体的人，并说明预期结果。例如：“\[姓名\]，请调查最近一次服务发布，确认发布进度与延迟上升的时间和地点是否吻合。”处理较大规模的事件时，指挥官应避免亲自承担具体任务，以便专心协调响应工作。习惯通过主动承担吃力不讨好的工作或琐务、尊重团队决定来践行“服务型领导”的人，可能会对此感到不习惯。这种领导方式强调管理者与团队分享权力，优先考虑团队的需求。

<!-- English original
Furthermore, the incident commander must ensure all participants share the same mental model and facts. This requires a succinct, direct communication style, frequently repeating critical information and reevaluating assumptions as new information arrives: “Just so we’re all clear, this evidence means we can rule out the rollout as a contributing factor.”
-->

此外，事件指挥官必须确保所有参与者分享同样的精神模式和事实。这需要简洁、直接的沟通风格，经常重复重要信息，并在新信息到达时重新评估假设：“这样我们就可以清楚，这些证据意味着我们可以排除推开作为促成因素。”

<!-- English original
A great way to get everyone aligned on a mental model and to make sure people stay focused on the goals is to ask pointed questions. For instance, asking “Is there anything we can do to speed the rollback?” focuses the response on an objective without getting into the details of how the rollback system works. This can also be a way to make it safe for people to ask for assistance. For example, you could ask, “Would it help if we have someone join you to help you troubleshoot?”
-->

让人们都接受精神模式，确保人们继续专注于目标，一个伟大的方法是提出尖锐的问题。例如，问“我们是否能够做点什么来加快回滚？” ，将反应集中在目标上，而不详细了解回滚系统的运作情况。这也是人们要求援助的安全性。例如，你可以问，“如果我们有人来帮助你解决麻烦，那会有什么帮助？”

<!-- English original
Developing this explicit leadership style requires observing effective incident commanders, practicing outside of the stress of a real incident using simulations or role-playing, and potentially, getting coached by seasoned responders. Simulations and reverse shadowing serve as excellent methods for gaining this experience and receiving constructive feedback.
-->

发展这种明确的领导风格需要观察有效事件指挥官，在真实事件的压力之外使用模拟或角色扮演来练习，并有可能被经验丰富的应答者担任教练。模拟和反向阴影是获得这种经验和获得建设性反馈的极佳方法。

<!-- English original
<a id="sec-36"></a>
-->

<a id="sec-36"></a>

<!-- English original
#### Cultivating systems thinking
-->

#### 培养系统思维

<!-- English original
Incident responders <a id="ref-id1846"></a>have to constantly zoom in and out on the system as they evaluate hypotheses and incorporate new information. They must be able to recognize feedback loops and reason about how the hardware, software, people, and processes all interact. This skill is commonly referred to as “systems thinking.” You can grow your ability to “think in systems” by practicing modeling complex systems, identifying feedback loops, and reasoning about system behavior.
-->

事件应对器<a id="ref-id1846"></a>在评价假设和纳入新信息时，必须不断放大系统内外。他们必须能够识别回馈循环和关于硬件、软件、人和流程如何相互作用的理由。这种技能通常被称为“系统思维 ”。你可以通过练习模拟复杂的系统、识别反馈循环和系统行为推理来增强自己“系统思维”的能力。

<!-- English original
Teaching this is much like teaching judgment—people learn from skilled and experienced practitioners as they “think out loud.” Having responders follow along in analyses like CAST or STPA, covered in [Chapter 12](12-Safety-Engineering-for-SRE-with-STPA-and-CAST.md#ref-ch12), is another effective way to teach systems thinking.
-->

教授这与教人判断一样，人们在“大声思考”时向有技能和经验的从业人员学习。回答者在分析中也跟着学习，如 CAST 或 STPA，在[第 12 章](12-safety-engineering-for-sre-with-stpa-and-cast.md#ref-ch12)中涵盖，是教授系统思维的另一种有效方式。

<!-- English original
<a id="ref-ch10_the_role_of_ai_in_incident_response"></a>
-->

<a id="ref-ch10_the_role_of_ai_in_incident_response"></a>

<!-- English original
<a id="sec-37"></a>
-->

<a id="sec-37"></a>

<!-- English original
## The Role of AI in Incident Response
-->

## AI 在事件响应中的作用

<!-- English original
As AI’s role in systems <a id="ref-id1847"></a><a id="ref-id1848"></a>development grows, to keep pace with the velocity and inevitable complexity, incident response needs to incorporate it as well. This section describes some areas benefiting from the early application of AI.
-->

随着 AI 在系统<a id="ref-id1847"></a> <a id="ref-id1848"></a>中的角色不断增长，为了跟上速度和不可避免的复杂性，事件响应 也需要纳入其中。本节介绍早期应用 AI 所获益的一些地区。

<!-- English original
The introduction of this technology is understandably being met with excitement and a degree of trepidation as the models are getting increasingly good at performing engineering activities—and as with any new technology, its accuracy and safety are being heavily scrutinized, particularly within SRE. Our focus here is specifically on incident management, but we discuss the integration of AI into SRE more broadly in [Chapter 21](21-How-AI-Supports-SRE.md#ref-ch21).
-->

可以理解的是，随着模型越来越善于进行工程活动，这种技术的采用正受到兴奋和一定程度的惊恐，而且，就任何新技术而言，其准确性和安全性正受到严格审查，特别是在 SRE 之内。我们这里的焦点是具体地讲事件管理，但我们讨论在[第 21 章](21-how-ai-supports-sre.md#ref-ch21)中将 AI 更广义地整合到 SRE。

<!-- English original
Introducing AI—and particularly, autonomous agents—into the domain of incident response can be a gradual process that minimizes risk.
-->

引入 AI——特别是自主智能体——进入事件响应领域，可是一个渐进的过程，可以将风险降至最低。

<!-- English original
<a id="sec-38"></a>
-->

<a id="sec-38"></a>

<!-- English original
### Detection and Triage
-->

### 发现事件与初步分诊

<!-- English original
Triage and detection <a id="ref-id1849"></a><a id="ref-id1850"></a>are relatively safe places to introduce AI because with the right framing (assume the worst until proven otherwise), the biggest risk is that an incident is overescalated. With additional guardrails, covered in [Chapter 21](21-How-AI-Supports-SRE.md#ref-ch21), even the risk of overescalation can be reduced.
-->

绊痕和检测<a id="ref-id1849"></a><a id="ref-id1850"></a>是相对安全的地方引入 AI，因为用正确的框架（在证明不到位之前假设最糟糕），最大的风险是事件过度升级。加上额外的护卫铁道，覆盖在[第 21 章](21-how-ai-supports-sre.md#ref-ch21)，甚至可以降低过度升级的风险。

<!-- English original
Traditional incident detection relies heavily on standard telemetry such as metrics, logs, and traces, which are good at catching known failure modes but can miss novel issues or those that primarily manifest as user pain without triggering static alarms. As discussed in [“Case Study: Detectr”](21-How-AI-Supports-SRE.md#ref-ch21_case_study_detectr), AI and large language models (LLMs) can serve as a powerful semantic addition to traditional telemetry. By surfacing insights from unstructured customer feedback, AI tools help responders quickly identify novel or emerging failure patterns that purely statistical anomaly detection might miss.
-->

传统的事件探测在很大程度上依赖于标准遥测，如测量、日志和痕迹，这些都能够很好地抓住已知的故障模式，但能够错过新问题或主要表现为用户疼痛的问题，而不会触发静态警报。如[“个案研究：探测器”](21-how-ai-supports-sre.md#ref-ch21_case_study_detectr)所述，AI 和大语言模型（大语言模型）可以作为传统遥测法的强大语义补充。通过从无结构化的客户反馈中浏览透视，AI 工具帮助响应者快速识别出纯粹统计异常检测可能错过的新颖或新出现的故障模式。

<!-- English original
<a id="sec-39"></a>
-->

<a id="sec-39"></a>

<!-- English original
### Outage Communication
-->

### 服务中断期间的沟通

<!-- English original
Even at this early<a id="ref-id1851"></a><a id="ref-id1852"></a><a id="ref-id1853"></a> stage, another effective place to introduce LLMs is in producing summaries of outages for stakeholders and responders who are coming up to speed on the current state of the incident. Rather than interrupting the response flow with questions, interested parties can ask for AI-generated summaries of transcripts, chats, and working documents.
-->

即使在这个早期<a id="ref-id1851"></a><a id="ref-id1852"></a><a id="ref-id1853"></a>阶段，另一个有效的引入大语言模型的地方是制作服务中断摘要，供利益相关方和正在赶来加速事件目前状态的响应者使用。感兴趣的各方可以要求 AI-生成的录音记录、聊天和工作文件摘要，而不是用提问打断答复流程。

<!-- English original
<a id="sec-40"></a>
-->

<a id="sec-40"></a>

<!-- English original
### Investigation
-->

### 调查

<!-- English original
AI can generate <a id="ref-id1854"></a><a id="ref-id1855"></a>dynamic investigation dashboards on the fly, customized for an ongoing incident. By analyzing historical similarities, the context of the triggered playbook, and the logical intent of the alert, the agent dynamically assembles a single pane of glass containing the most relevant graphs and logs for that specific outage.
-->

AI 可以生成<a id="ref-id1854"></a> <a id="ref-id1855"></a> 苍蝇上的动态调查仪表板，为正在发生的事件定制。通过分析历史相似性，触发的游戏本的背景，以及逻辑意图告警，智能体动态地组装了包含该特定内容最相关的图表和日志的单一玻璃板。 服务中断。

<!-- English original
<a id="sec-41"></a>
-->

<a id="sec-41"></a>

<!-- English original
### Hypothesis Generation
-->

### 提出假设

<!-- English original
To accelerate <a id="ref-id1856"></a><a id="ref-id1857"></a>the investigation phase, AI can automatically generate a high-confidence incident hypothesis. By ingesting real-time monitoring anomalies, application logs, and patterns from similar past incidents, the agent provides the on-caller with a single credible lead and concrete verification steps. Alternatively, AI agents can propose and test hypotheses in a multiple hypotheses approach. They can also serve as “rubber duck debuggers,” helping responders check their assumptions about how the system actually works against their mental model of how it should work.
-->

为了加速<a id="ref-id1856"></a> <a id="ref-id1857"></a>调查阶段，AI 可以自动生成一个高自信事件假说。该智能体通过摄取过去类似事件的实时监控异常、应用记录和模式，向待命人员提供单一可信的牵头和具体的核查步骤。或者，AI 剂可以在多种假设方法中提出并测试假设。也能够充当“橡皮鸭调试者”，帮助反应者对照其应如何运作的心理模型，检查系统实际运作的方式。

<!-- English original
<a id="sec-42"></a>
-->

<a id="sec-42"></a>

<!-- English original
### On-call Handoff
-->

### 值班交接

<!-- English original
The communication <a id="ref-id1858"></a><a id="ref-id1859"></a><a id="ref-id1860"></a>overhead during an incident scales with the number of responders involved. Agents can monitor communication surfaces such as chat spaces, video transcripts, and incident documents to passively synthesize the state of all activity. They can summarize exactly what was tried, what failed, and what tools were used, and importantly keep the most relevant data in the forefront as the picture of the incident comes into focus. This allows new responders to get caught up rapidly without distracting the active incident commander.
-->

通信 <a id="ref-id1858"></a><a id="ref-id1859"></a><a id="ref-id1860"></a> 事件规模期间的间接费用，涉及的响应者数量。智能体可以监视通信表面，如聊天空间，视频记录，以及事件文件，被动地合成所有活动的状态。他们可以总结一下所尝试的，失败的，以及使用的工具，并且随着事件画面的聚焦，重要的是将最相关的数据放在最前列。这使得新反应者能够快速被抓住，而不会分散活动者注意力事件指挥官。

<!-- English original
<a id="sec-43"></a>
-->

<a id="sec-43"></a>

<!-- English original
### Autonomy in Production
-->

### 生产环境中的自主决策

<!-- English original
Before allowing <a id="ref-id1861"></a><a id="ref-id1862"></a>AI to participate in mitigation efforts by making changes in production, it is important to have sufficient guardrails and observability in place and to ensure that you’re following robust change management practices. Any agents performing AI operations should have robust [evaluation mechanisms](https://oreil.ly/AzhbD) and feedback loops that ensure agents perform as expected and produce quality results. Other considerations include identity and authorization for agents.
-->

在允许<a id="ref-id1861"></a><a id="ref-id1862"></a>AI 通过改变生产参与缓解努力之前，重要的是要设置足够的护栏和可观测性，并确保你遵循强有力的变革管理做法。任何执行 AI 业务的智能体都应有坚固的[评估机制](https://oreil.ly/AzhbD)和反馈循环，以确保智能体按预期进行工作并产生质量结果。其他考虑因素包括身份和智能体的授权。

<!-- English original
Any change made to production by an autonomous agent during an incident should be reversible. Each change should be treated as an atomic operation: the action, immediate validation, and, if validation fails, an automatic rollback should be executed as a single, auditable transaction. To ensure transparency and provide input to further improvement, agents should log their complete reasoning, including signals used and their confidence levels.
-->

事故发生期间，自主智能体构对生产所作的任何变更，应当可逆转。每次变更应作为原子操作处理：动作，即时验证，如果验证失败，则自动回滚应作为单一，可审计的交易执行。为确保透明度和为进一步改进提供投入，智能体应记录其全部推理，包括所用的信号和信心水平。

<!-- English original
It is important to note that processes and operations that are already automated or can easily be automated with classic non-AI-based systems do not need to be replaced with AI versions as long as they meet business needs. Traditional automation is easier to reason about and repair if it starts misbehaving.
-->

必须指出，已经自动化或可以容易地与经典的非 AI-基系统自动化的流程和操作只要满足业务需要，就不需要用 AI 版本来替换。如果传统自动化开始出现行为不当，则更容易进行推理和修复。

<!-- English original
Additionally, since agents are a form of automation, all of the considerations covered in [Chapter 13](13-Automation-and-Tooling.md#ref-ch13) apply to agents as well. Most notably, for the use of AI to be safe and effective, the underlying production systems must be designed for machine interaction.
-->

此外，由于智能体是一种自动化形式，[第 13 章](13-automation-and-tooling.md#ref-ch13) 中涵盖的所有考虑因素也适用于智能体。最值得注意的是，为了 AI 的使用安全有效，基础生产系统必须设计为机器交互。

<!-- English original
<a id="sec-44"></a>
-->

<a id="sec-44"></a>

<!-- English original
### A North Star for Agent Safety
-->

### 智能体安全的指导原则

<!-- English original
Looking to the future, the goal <a id="ref-incres_ai_humovrcons"></a><a id="ref-ai_incdresp_humnovrsht"></a>for agentic incident response is to have agents handle routine or low-complexity incidents with little to no human intervention, reserving the human responders for more complex and novel situations where their involvement is needed to resolve ambiguity and create safety. As AI improves, more and more incidents should be handled by agents. This is a natural progression of SRE’s philosophy of scale through automation.
-->

展望未来，<a id="ref-incres_ai_humovrcons"></a> <a id="ref-ai_incdresp_humnovrsht"></a>用于智能体事件响应的目标是让智能体处理日常或低复杂事件，而很少或根本没有人类干预，将人类应对者留给更复杂和新的情况，因为需要他们参与解决模糊性并创造安全。随着 AI 的改进，越来越多的事件应该由智能体处理。这是 SRE 通过自动化实现规模哲学的自然进步。

<!-- English original
A major consideration in adopting AI in incident response is how much human oversight is required. A range of approaches and opinions have been published on the necessity of a human in the loop, particularly questioning whether the human should act as an *approver* of AI actions or an *observer*. Some proposals for AI incident response suggest more of an observer model, skipping human approval for routine tasks under the assumption that as systems get more and more complex, the approval process will bottleneck response. Others suggest humans must approve every agent action, overlooking the fact that approval processes, particularly those that come late in the process, can become a form of “safety clutter” and lead to “approval-by-default” behavior because understanding what is being approved requires significant cognitive effort.
-->

事件响应 采用 AI 的一个主要考虑因素是需要多少人监督。已经发表了关于人在这个圈子里的必要性的一系列方针和意见，特别是质疑人应该充当 AI 行动的*核准人*还是*观察员*。AI 事件响应的一些提议更是建议了观察模式，在假设系统变得越来越复杂，批准程序会阻碍反应的情况下，跳过人类对日常任务的批准。其他人则建议，人类必须批准每一项智能体行动，忽略了批准程序，特别是批准过程较晚的审批程序，可能成为“安全杂乱”的形式，并导致“逐项批准”行为，因为了解正在批准的内容需要大量认知努力。

<!-- English original
Rather than adhering to one extreme or the other, organizations should adopt a balanced and progressive approach. Initially, agents can be allowed production-safe, read-only access; then, potentially, authorization to make safe, routine changes. More complex changes should initially require human review until the agents demonstrate sufficient success. This human-in-the-loop “review and approve” model is not toil but rather feedback to safely train the model for higher levels of autonomy, culminating in end-to-end performance of certain tasks in production with full autonomy. This approach nicely aligns with SRE principles of production safety and automation.
-->

各组织不应坚持这种极端或那种极端，而应采取平衡和渐进的办法。最初，可以允许智能体安全生产，只读访问；然后，有可能授权安全，例行修改。更复杂的变化最初需要经过人文审查，直到智能体证明充分成功。这种人行走的“审查和批准”模式不是琐务而是反馈，以便安全地训练模式，提高自主程度，最终在生产中完全自主地完成某些任务。这种方法与 SRE 生产安全和自动化原则非常一致。

<!-- English original
As AI-assisted tools allow developers to deliver dramatically more code at faster speeds, traditional production automation will no longer be sufficient to scale these systems reliably. SRE will certainly adopt these same powerful tools, and incident management and on-call are excellent early candidates for adoption. The opportunity is immense! It is an exciting time <a id="ref-id1863"></a><a id="ref-id1864"></a>to be an SRE.
-->

由于 AI-辅助工具允许开发者以更快的速度大幅地交付更多代码，传统的生产自动化将不再足以可靠地规模化这些系统。SRE 无疑会采用这些同样强大的工具，事件管理和值班是极好的早期被采纳的候选人。机会是巨大的！成为 SRE 的刺激时刻<a id="ref-id1863"></a><a id="ref-id1864"></a>。

<!-- English original
<a id="sec-45"></a>
-->

<a id="sec-45"></a>

<!-- English original
## Case Study: Incident Response and Management at Etsy
-->

## 案例研究：Etsy 的事件响应与管理

<!-- English original
*By Nick Bitzer*
-->

*作者：Nick Bitzer*

<!-- English original
Etsy is the<a id="ref-incresetsy"></a><a id="ref-etsycs"></a> global marketplace for original and creative goods that connects a community of makers, artisans, and creative entrepreneurs to millions of buyers looking for something special. Behind our platform sits a complex engineering organization that processes billions of events each day—from clicks and favorites to adds-to-cart and purchases—while maintaining the reliability expectations of a modern ecommerce business. What sets Etsy apart is not just the scale of our technical operations but the cultural foundation that enables our engineering teams to respond to incidents effectively and collaboratively.
-->

Etsy 是<a id="ref-incresetsy"></a><a id="ref-etsycs"></a> 原创和创意商品的全球市场，将一个由制造者、手工业者和创意企业家组成的社区与数百万寻找特殊事物的买家联系起来。我们的平台背后是一个复杂的工程组织，每天处理数十亿个事件，从点击和喜欢到加载和购买，同时保持现代电子商务业务的可靠性期望。造成埃齐分裂的不仅仅是我们技术业务的规模，而且还有文化基础，使我们的工程队能够有效和协作地应对事件。

<!-- English original
This case study examines how we have evolved from quietly handling incidents in team-specific channels with low visibility to embracing radical transparency (when possible) across the entire organization. This transformation demonstrates that effective incident response is built primarily on cultural investments—namely psychological safety and blameless practices—before technical tooling or process improvements can take hold.
-->

本案例研究研究了我们如何从在低能见度的团队特定渠道悄悄处理事件，发展到在整个组织中（尽可能）接受彻底的透明度。这一转变表明，有效的事件响应主要建立在文化投资上——即心理安全感和无责的做法——在技术工具或程序改进得以建立之前。

<!-- English original
Our approach offers valuable lessons for organizations of any size, demonstrating the power of the belief that everyone is doing their best when they show up to work, that incidents provide opportunities for improvement rather than punishment, and that transparency during high-stress moments produces better outcomes.
-->

我们的做法为任何规模的组织提供了宝贵的经验教训，表明人们相信人人都在工作时尽其所能，事件提供了改进而不是惩罚的机会，在高度紧张的时刻透明度会产生更好的结果。

<!-- English original
<a id="sec-46"></a>
-->

<a id="sec-46"></a>

<!-- English original
### The Cultural Foundation
-->

### 文化基础

<!-- English original
At Etsy, our incident response program relies on the principle of psychological safety that permeates the entire engineering organization. This is not merely a policy statement; it is a lived practice (evident throughout all contributor levels) that determines how our engineers and leadership behave during the most stressful moments of their work.
-->

在 Etsy，我们的事件响应程序依赖于贯穿整个工程组织的精神安全原则。这不仅仅是一项政策声明；这是一种活的惯例（在所有贡献者级别上都是显而易见的），它决定了我们的工程师和领导在他们工作最紧张的时刻如何行事。

<!-- English original
<a id="sec-47"></a>
-->

<a id="sec-47"></a>

<!-- English original
#### Blameless culture as bedrock
-->

#### 以无责文化为基础

<!-- English original
Our commitment to [blameless culture](https://oreil.ly/gYC7Y) enables the transparent incident process that has become a cornerstone of our engineering organization. The philosophy is straightforward: even though everyone is doing their best, incidents will happen, and that is acceptable. This perspective differs markedly from that of blame-focused organizations in which leaders pressure teams for quick resolutions, often at the expense of allowing experts time to identify the causes of incidents without fear of retribution.
-->

我们承诺[无责文化](https://oreil.ly/gYC7Y)，使事件过程透明，成为我们工程组织的基石。哲学是直截了当的：尽管每个人都在尽力，但事件还是会发生，这是可以接受的。这种观点与以责难为重点的组织明显不同，在这些组织中，领导人压力团队要求迅速解决问题，往往牺牲专家的时间来查明事件的原因，而不必担心报复。

<!-- English original
Engineers who fear shouldering the blame for an incident are naturally disincentivized to publicly deconstruct the failure mechanism with transparency. But for an engineer whose actions contributed to an incident, a blameless culture leaves no room for shaming. Rather, they are encouraged to provide detailed accounts of what actions they took, what effects they observed, what expectations and assumptions they held when making a change, and their understanding of the timeline, all without fear of punishment.
-->

担心对某一事件承担罪责的工程师自然会失去公开透明地解构失败机制的动力。但对于一个其行为促成事件工程师来说，无责文化没有留下羞辱的余地。相反，鼓励他们详细说明他们采取的行动、观察到的效果、他们在改变时所持的期望和假设，以及他们对时间表的理解，而不必担心受到惩罚。

<!-- English original
<a id="sec-48"></a>
-->

<a id="sec-48"></a>

<!-- English original
#### Etsy’s trust culture and psychological safety
-->

#### Etsy 的信任文化与心理安全感

<!-- English original
Our engineering culture operates with extraordinarily high levels of trust. We do not enforce a “get approval first” culture but rather favor autonomy for engineers at all levels to ideate and drive solutions they deem valuable. This trust extends directly into incident response; our goal is that no one fears opening an incident, regardless of its severity or their personal level of experience. From junior engineers to VPs, when something happens, everyone at Etsy is encouraged to open an incident.
-->

我们的工程文化运作时，具有极高的信任度。我们不实行“先获得批准”的文化，而是主张各级工程师自主地设想和推动他们认为有价值的解决办法。这种信任直接延伸到事件响应；我们的目标是，没有人害怕引发事件，无论事件的严重性或个人经验水平如何。从初级工程师到 VPs，当发生什么事情时，鼓励埃特西的每个人开启事件。

<!-- English original
Psychological safety is reinforced through visible executive support. At Etsy, it’s common to find all levels of engineering leadership participating in incident channels, modeling the right behaviors and demonstrating why incident response is everyone’s responsibility, not a specialized function delegated to certain teams or levels. When leadership shows up during incidents, not to assign blame but to contribute or provide support and direction, it signals to the entire organization that transparency is a core value in the incident resolution process.
-->

通过明显的行政支持加强心理安全感。通常情况下，工程领导阶层都参与事故频道，树立正确行为模式，并展示为何事件响应 是每个人的责任，当领导在事件期间出现时，而不是指责，而是帮助或提供支持和指导，它向整个组织表明透明度是事件解决进程的核心价值。

<!-- English original
<a id="sec-49"></a>
-->

<a id="sec-49"></a>

<!-- English original
### Our Incident Response Evolution
-->

### 我们的事件响应如何演进

<!-- English original
Many years ago, our incident process looked quite different from how it does today. Incidents—especially those of lower priority—were generally handled quietly in team channels, with limited discussion in broader channels unless they were truly critical (e.g., a full-site outage). We were using homegrown tooling to manage the incident process, which had limitations (our core competency, after all, is building a marketplace, not incident management software). There was limited visibility into noncritical issues; incident information was difficult to obtain, and metrics were not widely reported across engineering.
-->

几年前，我们的事件过程与今天的情况大不相同。事件——特别是低优先事件——一般在团队渠道中悄悄处理，在更广泛的渠道中讨论有限，除非它们真正具有关键意义（例如，一个全场服务中断）。我们利用本土工具来管理事件进程，但有其局限性（毕竟，我们的核心能力是建立一个市场，而不是事件管理软件）。非关键问题的能见度有限；事件信息难以获取，整个工程的计量标准没有被广泛报道。

<!-- English original
We did, however, always maintain a strong postmortem process, although the information around incident metrics remained opaque to most of the organization. Teams had a shared understanding of incident severities and customer impact, but the broader patterns were not yet being identified.
-->

然而，我们始终保持一个强有力的过程事后复盘，尽管大多数组织仍然不透明围绕事件衡量标准的信息。各团队对事件断裂和客户影响有共同的理解，但更广泛的模式尚未确定。

<!-- English original
Over the last few years, we have accelerated our purposeful shift toward radical transparency in incident management processes when possible. Critical incident metrics (e.g., total number of incidents, total number of follow-ups from incidents, number of postmortems held) are now reported monthly to senior leadership and, barring any sensitivities, made available via a company-wide slide deck for everyone at Etsy to view. All nonsensitive incidents, no matter their severity level, are announced in a central Slack channel (#incident-announce) with roughly 1,000 members, including nearly the entire engineering organization and senior leadership. High-severity incidents (SEV1 and SEV2) are announced to even broader forums with more than 1,200 members.
-->

过去几年来，我们加快了我们有意向事件管理进程的根本透明化转变。关键事件衡量标准（例如，事件总数、事件后续行动总数、事后复盘次）现在每月向高级领导报告，除任何敏感性外，通过全公司滑板提供给 Etsy 的所有人观看。所有非敏感事件，无论严重程度如何，都通过中央 Slack 频道（#事件-宣布）公布，约有 1000 名成员，包括几乎整个工程组织和高级领导。高发事件（SEV1 和 SEV2）被宣布给拥有 1200 多名成员的更广大论坛。

<!-- English original
Our cultural messaging has evolved alongside these process changes. We now promote these key principles:

- Everyone sees incidents; this is normal and desired.
- Everyone is empowered to open an incident.
- If you notice even the slightest indication of an incident, just open one and include anyone you suspect might be able to help.
- No one will ever get in trouble for opening an incident.
- Do not let an incident go to waste. Learn from it.
-->

我们的文化信息随着这些进程的变化而演变。我们现在促进这些关键原则：

- 每个人都看到事件；这是正常的，也是人们所期望的。
- 人人都有权发动事件。
- 如果你注意到哪怕是轻微的事故，只要打开一个，包括任何你怀疑的人，可能可以帮助。
- 开案后没人会惹上麻烦
- 不要让一个事件浪费。学其道。

<!-- English original
This transformation required dedicated time and bandwidth from senior leadership during the initial rollout. The cultural investment over time has paid off: our blameless and supportive cultural foundation made the technical evolution possible, not the other way around.
-->

这一转变需要高级领导层在初步推出期间投入专门的时间和带宽。随着时间的推移，文化投资已经得到回报：我们无责无咎和有支持的文化基础使技术演变成为可能，而不是相反。

<!-- English original
<a id="sec-50"></a>
-->

<a id="sec-50"></a>

<!-- English original
### Incident Response in Action
-->

### 事件响应实战

<!-- English original
With a supportive cultural foundation established, the underlying principles of incident management become practical steps during an actual outage. The following sections outline how this organized response operates in practice, beginning the moment a problem is first noticed.
-->

有了支持性的文化基础，事件管理的基本原则在实际服务中断期间成为实际步骤。以下各节概述了这种有组织的反应在实践中的运作情况，从首次注意到问题的那一刻开始。

<!-- English original
<a id="sec-51"></a>
-->

<a id="sec-51"></a>

<!-- English original
#### Detection and declaration
-->

#### 发现与宣布事件

<!-- English original
We implemented an extremely low barrier to opening incidents. Simple tooling integrated into Slack (where everyone already communicates) allows engineers to quickly declare incidents and automatically create a shared coordination space. We also publish guidance around severity levels to bring clarity to engineers who are opening incidents, but the cultural norm remains: *When in doubt, open an incident*. We’ve set up our tooling to ensure safe defaults when declaring an incident, allowing engineers to open incidents and adjust relevant information such as severity levels and impacted services later. Each incident receives a dedicated Slack channel upon declaration, clearly establishing where individuals should go to support incident resolution, gain context, and follow along. With this system, we are able to centralize incident context in a single place, allowing for more efficient communication and follow-up.
-->

我们设置了非常低的屏障，以阻止事件发生。简单的工具集成到 Slack（即每个人都已经通信）中，使工程师能够快速宣布事件，并自动创建共享协调空间。我们还发布了关于严重程度的指南，以澄清正在开工的工程师，但文化规范仍然存在：*疑惑时，会立案*。也让工程师能公开事件，并调整相关资讯，如严重程度及影响服务，每个事件在申报时都有一个专门的 Slack 频道，明确规定个人应到哪里去支持事件解决，增加背景，并跟踪其后。通过这一系统，我们能够将事件背景集中到一个地方，从而能够更有效地沟通和采取后续行动。

<!-- English original
Our tooling supports not only manual creation but also automated detection of incidents. Automated systems can create incidents from monitoring alerts, while manual creation handles those “something seems wrong, but I don’t see any alerts” moments. This dual approach acknowledges that complex systems fail in complex ways that monitoring cannot always anticipate.
-->

我们的工具不仅支持手工创建，而且支持自动发现事件。自动系统可以制造监控事件告警，而人工创建则处理那些“似乎有问题，但我看不出有任何告警”的时刻。这种双重办法承认，复杂的系统以监控无法总预见的复杂方式失败。

<!-- English original
With the recent evolution of agentic tooling, we have begun exploring how AI might help us make sense of large amounts of context and data during incidents. These early explorations position AI as an additional tool in the incident process. While we are still evaluating the value of these approaches, we see potential for AI to provide an extra level of support to engineering teams as they work to identify incident causes and resolutions.
-->

随着最近代理工具的发展，我们开始探索如何 AI 帮助我们理解事件期间的大量背景和数据。这些早期探索位置 AI 是事件过程中的附加工具。虽然我们仍在评估这些方法的价值，但我们认为 AI 有可能在工程团队努力查明事件起因和解决时向其提供额外水平的支持。

<!-- English original
<a id="sec-52"></a>
-->

<a id="sec-52"></a>

<!-- English original
#### The LSE coordinator role
-->

#### LSE 协调员的职责

<!-- English original
We created the large-scale event (LSE) coordinator position, a role staffed from a small group of senior engineering leaders who possess both the business and technical context to make difficult decisions during incidents. This role deliberately separates business decisions from technical problem solving, allowing engineers working on the incident to focus on service restoration while coordinators handle stakeholder communication and business impact assessment.
-->

我们设立了大型活动（LSE）协调员职位，这个角色由一小群资深工程领导组成，他们既具备商业条件，也具有技术条件，在事故中做出艰难的决定。这个角色有意将业务决策与技术问题解决分开，让从事事故工作的工程师在协调员处理利益相关方通信和业务影响评估的同时，专注于服务恢复。

<!-- English original
The LSE coordinator position is staffed voluntarily, with members participating in an on-call rotation to ensure availability. The staff are distributed across our global teams, with a single coordinator on a 24×7 rotation for a week at a time. We publish documentation that clearly explains the role and how to engage the on-call coordinator, reducing friction when help is needed. For high-severity incidents, our tooling automatically pages and adds the LSE on-call, removing the burden of decision making from engineers already managing an incident.
-->

LSE 协调员的职位是自愿配备的，成员参加轮值任，以确保可用性。工作人员分布于我们的全球团队，每星期由一名 24x7 轮值的协调员担任。我们出版的文件明确解释了角色和如何与值班协调员接触，在需要帮助时减少摩擦。对于高强度事件，我们的工具自动页面并添加 LSE 值班，从已经管理过事件的工程师身上去掉决策的负担。

<!-- English original
<a id="sec-53"></a>
-->

<a id="sec-53"></a>

<!-- English original
#### Cross-organizational collaboration
-->

#### 跨组织协作

<!-- English original
We promote a “pitch-in” culture during incidents. If you believe you can add value, you are encouraged to engage through established incident response processes. Engineers and leaders from multiple teams often collaborate to support incident resolution. During incident response, there is a strong sense of shared ownership. People step in to support where they can, approaching issues as collective responsibilities across Etsy.
-->

我们提倡在事件中“插管”文化。如果你认为你可以增加价值，则鼓励您通过既定的事件响应进程参与。多个团队的工程师和领导经常合作支持事件解决。事件响应期间，人们强烈地感受到了共同所有制。人们介入到他们能够支持的地方，把问题当作整个埃特西的集体责任来对待。

<!-- English original
To foster our pitch-in culture without sacrificing clarity, we assign an incident lead. This role is crucial for ensuring we avoid the issue of too many competing opinions muddying the situation. The incident lead is responsible for supplying regular updates in the incident channel, doling out tasks when needed, and keeping engineers focused on the core problem at hand.
-->

为了培养我们的投球文化而不牺牲清晰度，我们指定了一个事件线索。这一作用对于确保我们避免太多相互竞争的意见使局势陷入泥潭至关重要。事件线索负责在事件频道中提供定期更新，必要时完成任务，使工程师们关注当前核心问题。

<!-- English original
<a id="sec-54"></a>
-->

<a id="sec-54"></a>

<!-- English original
### Our Postmortem Process
-->

### 我们的复盘流程

<!-- English original
Upon resolution of every incident, our tooling asks if a postmortem should be held or not. We have a rule of thumb that all SEV1 and SEV2 incidents must have a postmortem due to the level of impact, but for other severity levels (SEV3 and SEV4) it’s optional, and the decision is left up to those involved in the incident. This small reminder reinforces the importance of learning from incidents and reduces the friction of remembering that a postmortem may be needed.
-->

每次事件一经解决，我们的工具问是否应该举行事后复盘。我们有一个拇指规则，即所有 SEV1 和 SEV2 事件都因为影响程度而必须有一个事后复盘，但对于其他严重程度（SEV3 和 SEV4）来说，这是可选的，决定权由事件所涉人员决定。这种小的提醒加强了从事件中学习的重要性，并减少了记忆中可能需要事后复盘的摩擦。

<!-- English original
Every postmortem opens with a standard statement reinforcing blameless culture. The focus is on learning, not punishment. Terms like “root cause” are avoided, as is naming specific people who might have contributed to the incident. The meeting centers on replaying incident events without finger-pointing, asking, “How do we get better?” rather than, “Who messed up?”
-->

每事后复盘开场都有一个标准声明，强化无责文化。重点是学习，而不是惩罚。避免使用“根本原因”等术语，并点名可能促成这一事件的具体人员。会议集中重放事件，而不指手画脚，问“我们如何改善？”而不是“谁搞砸了？”

<!-- English original
We run a postmortem facilitator training program, with all postmortems led by engineering individual contributors across the organization. This approach helps ensure the discussion focuses on systems and processes rather than hierarchy—the problem, not the people.
-->

我们开办一个事后复盘促进者培训方案，所有事后复盘都由整个组织的各个工程个人贡献者领导。这种办法有助于确保讨论侧重于制度和进程，而不是等级制度——问题，而不是人民。

<!-- English original
New facilitators are onboarded regularly, and postmortem facilitator efforts are celebrated throughout the year. Participation is self-driven; it is not a requirement for any engineer to be a facilitator. Engineers run the entire process, from scheduling and meeting organization through facilitation, wrap-up, and organizational communications.
-->

新主持人定期上任，全年庆祝事后复盘调解人的努力。参与是自行驱动的；任何工程师都不必担任调解人。工程师负责整个过程，从安排和会议组织到提供便利、总结和组织沟通。

<!-- English original
<a id="sec-55"></a>
-->

<a id="sec-55"></a>

<!-- English original
### Lessons for Other Organizations
-->

### 其他组织可以借鉴的经验

<!-- English original
We believe our experience offers some transferable insights:
-->

我们认为，我们的经验提供了一些可转移的见解：

<!-- English original
**Culture is paramount.**
-->

**文化是至高无上。**

<!-- English original
Our supportive, open culture is the foundation of our successful incident program, and without it, no amount of tooling would have produced the same results.
-->

我们的支持性开放文化是我们成功事件计划的基础，没有它，任何数量的工具化都不会产生同样的结果。

<!-- English original
**Transparency requires psychological safety.**
-->

**透明度要求心理安全感。**

<!-- English original
You cannot ask people to be transparent about their mistakes if visibility leads to punishment.
-->

如果能见度导致惩罚，你就不能要求人们对自己的错误保持透明。

<!-- English original
**Leadership presence and modeling matter enormously.**
-->

**领导才能的存在和建模具有重大意义。**

<!-- English original
When members of senior leadership participate in incident channels and postmortems, they signal that these activities are valued, not merely allowed.
-->

当高级领导成员参与事件频道和事后复盘时，他们表示这些活动是受到重视的，而不仅仅是被允许的。

<!-- English original
**Tooling and processes must be low-friction.**
-->

**工具和工艺必须低温。**

<!-- English original
If the barrier to opening and managing incidents is high, people are less likely to utilize the system. The bar should be low enough to trip over.
-->

如果在事件开放和管理方面的障碍很大，人们就不太可能利用这一系统。酒吧应该低到可以绊倒

<!-- English original
Perhaps most importantly: small organizations can start here, and large organizations can arrive here. Cultural transformation is possible regardless of scale, though it requires patience, consistency, and genuine commitment from everyone involved.
-->

也许最重要的是：团队织可以从这里开始，大组织可以到达这里。文化变革无论规模大小都是可能的，尽管它需要耐心、一致性和所有有关方面的真正承诺。

<!-- English original
<a id="sec-56"></a>
-->

<a id="sec-56"></a>

<!-- English original
### Takeaways
-->

### 要点

<!-- English original
Our incident response journey demonstrates that an outstanding incident process is achievable with the right cultural support. We continue to refine our approach, recognizing that incident management is an ongoing journey rather than a destination. For organizations seeking to improve their own incident response capabilities, our story offers a clear message: invest in culture, not just process. Build psychological safety before building dashboards, and create an environment where people feel safe being transparent about <a id="ref-id1865"></a><a id="ref-id1866"></a>failure. The tools and processes will follow.
-->

我们事件响应的旅程表明，如果有正确的文化支持，一个突出的事件进程是可以实现的。我们继续完善我们的方法，认识到事件管理是一个不断的旅程，而不是一个目的地。对于寻求提高自身能力的组织事件响应，我们的故事提供了一个明确的信息：投资于文化，而不仅仅是进程。在建造仪表板之前建立心理安全感，并创造一种人们感到安全透明<a id="ref-id1865"></a> <a id="ref-id1866"></a>失败的环境。将采用这些工具和进程。

<!-- English original
<a id="sec-57"></a>
-->

<a id="sec-57"></a>

<!-- English original
## Conclusion
-->

## 小结

<!-- English original
Incident management is a sociotechnical discipline blending the structure of preparation and a growing set of tools with human understanding and adaptation. This chapter explored fundamental practices for incident management and on-call, which are both crucial for maintaining reliable products. As you approach on-call and incident response within your own organization, keep the following takeaways in mind:

- Adopting or defining a structured incident response model that is regularly practiced outside the stressful environment of a live incident makes for a more effective response.
- Incident response requires developing skills beyond technical expertise, including the ability to make fast decisions, stay calm, and lead others without compromising psychological safety in high-stress, fast-moving situations.
- AI is a useful tool for responders and should be integrated strategically throughout the response lifecycle, while recognizing when humans are better equipped to lead the response.
-->

事件管理是一个社会技术学科，将准备结构与不断增长的一套工具与人类的理解和适应融合在一起。本章探讨了事件管理和值班的基本做法，两者对于维持可靠的产品都至关重要。在你接近值班和事件响应 组织内部时，请记住以下外卖：

- 采用或定义一种结构化的事件响应模式，在现场事件的压力环境外经常采用，这样就能够更有效地作出反应。
- 事件响应 需要发展超越技术专长的技能，包括有能力做出快速决定，保持冷静，在高压，快速移动的情况下带领他人而不损害心理安全感。
- AI 是反应者的有用工具，应该在整个反应生命周期中进行战略整合，同时认识到当人类有更好的能力领导反应时。

<!-- English original
During incident response, there is intense pressure to move fast and fix things—and if the right structures are not established, incident response can be chaotic and slow. Ultimately, reliable incident management is not just about technology but about cultivating a capable, calm, and empowered culture of responders. The old saying, “Slow is smooth, and smooth is fast” very much applies.
-->

事件响应期间，有强烈的压力要求快速移动和修复事物——如果没有建立合适的结构，事件响应可能会混乱和缓慢。最终，可靠的事件管理不仅仅是技术，而是培养一个有能力、平静和有权力的响应者文化。古老的说法是，“慢是滑的，而滑的是快的”，这非常适用。

<!-- English original
## Notes
-->

## 注释

<!-- English original
<a id="ref-id1802"></a>
<sup>[1](#ref-id1802-marker)</sup> Paul Cichonski et al., “Computer Security Incident Handling Guide,” NIST Special Publication 800-61 Revision 2, 2012.
-->

<a id="ref-id1802"></a>
<sup>[1](#ref-id1802-marker)</sup> Paul Cichonski 等人，“计算机安全事件处理指南”，NIST 特别出版物 800-61 订正 2,2012 年。

<!-- English original
---

[← Previous](09-Observability-and-Monitoring.md) · [Contents](00-00-Contents.md) · [Next →](11-Learning-from-Incidents.md)
-->
