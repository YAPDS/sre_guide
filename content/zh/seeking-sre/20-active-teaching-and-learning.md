{
  "title": "第 20 章　主动教学与学习",
  "heading": "第 20 章　主动教学与学习",
  "weight": 28,
  "translationKey": "seeking-sre/20-active-teaching-and-learning",
  "source": "https://learning.oreilly.com/library/view/seeking-sre/9781491978856/ch20.html",
  "previous": "19-do-docs-better-integrating-documentation-into-the-engineering-workflow",
  "following": "21-the-art-and-science-of-the-service-level-objective"
}

> **机器翻译**：本页为机器翻译初稿，部分内容已校订。

<!-- English original
# Chapter 20. Active Teaching and Learning
-->

<!-- English original
<a id="ref-active_teaching_and_learning"></a>
-->

<a id="ref-active_teaching_and_learning"></a>

<!-- English original
<em>Laura Nolan, formerly Google</em>
-->

<em>Laura Nolan，原 Google</em>

<!-- English original
> <a id="ref-ch20.html0"></a><a id="ref-ch20.html1"></a><em><a id="ref-idm45637751354168"></a>Spoon feeding in the long run teaches us nothing but the shape of the spoon.</em>
>
> E.M. Forster
-->

> <a id="ref-ch20.html0"></a><a id="ref-ch20.html1"></a><em><a id="ref-idm45637751354168"></a>从长远来看，勺子喂食只教会我们勺子的形状。</em>
>
> E.M. Forster

<!-- English original
The distributed datastore is down. Writes are failing on all replicas and reads are timing out. The SRE on call checks the monitoring; there are no clues as to the cause, yet it’s clear this key production service is in a bad state: the errors and latency graphs are the only ones going up and to the right. Revenue is being lost. The on-caller declares a production incident.
-->

分布式数据存储已关闭。所有副本上的写入失败，读取超时。SRE 值班检查监控；没有关于原因的线索，但很明显，这个关键的生产服务处于不良状态：错误和延迟图是唯一上升和向右的。收入正在流失。接线员宣布生产事件。

<!-- English original
The VP of engineering storms in, demanding to know what’s going on.
-->

工程副总裁冲进来，要求知道发生了什么。

<!-- English original
The other SREs in the room just laugh. Why? Because this is <em>Incident Manager</em>, a game designed to teach incident response skills and teamwork, and the current player just drew a bad card.
-->

房间里的另一个人只是笑了。为什么？因为这是<em>事件经理</em>，一个旨在教授事件反应技能和团队合作的游戏，而现在的玩家只是抽了一张坏牌。

<!-- English original
Incident management is a key SRE skill that can be learned—and it’s much better for your organization’s SLO budget (and the stress levels of your SRE team) to learn it via a fun and effective game rather than during an actual production incident.
-->

事件管理是可以学习的一项关键 SRE 技能——而且对于组织的 SLO 预算（以及 SRE 团队的压力水平）来说，通过有趣且有效的游戏而不是在实际生产事件中学习它会更好。

<!-- English original
Because SREs are both generalists and experts (one of the major reasons why it is difficult to hire them), they are constantly learning.
-->

因为 SRE 既是通才又是专家（难以雇用他们的主要原因之一），他们不断学习。

<!-- English original
The skillset of an SRE can span operating system internals, networking, monitoring and alerting, troubleshooting, debugging, incident management, software engineering, software performance, hardware, distributed systems, systems administration, capacity planning, security, and many other areas. Not all SREs are expert in all of these areas, of course; most SREs are “T-shaped”: broad in many areas, and deep in one, or a few.
-->

SRE 的技能集可以涵盖操作系统内部、网络、监控和告警、故障排查、调试、事件管理、软件工程、软件性能、硬件、分布式系统、系统管理、容量规划、安全性和许多其他领域。当然，并非所有 SRE 都是所有这些领域的专家。大多数 SRE 是“T 形”：在许多领域很宽，在一个或几个方面很深。

<!-- English original
This broad set of skills is channeled into a vast array of job functions, some of which might be new territory, such as the following:
-->

这套广泛的技能被引导到大量的工作职能中，其中一些可能是新的领域，例如：

<!-- English original
- Onboarding a new team member (or a few)
- Onboarding a new service (or a few)
- Making major changes to at least one existing service
- Dealing with changes in the systems with which our systems interact
- Dealing with explosive growth or some other major systems challenge
-->

- 加入新的团队成员（或少数人）
- 加入新服务（或一些）
- 对至少一项现有服务进行重大更改
- 处理我们系统交互的系统中的变化
- 应对爆炸式增长或其他一些主要系统挑战

<!-- English original
New team members are learning both their team’s systems and key SRE skills that they might not yet have. More established team members are developing their skills and knowledge as they deal with change and as they dive deeper into different areas of expertise.
-->

新的团队成员正在学习他们可能还没有的团队系统和关键的 SRE 技能。更成熟的团队成员正在发展他们的技能和知识，因为他们处理变化以及深入了解不同的专业领域。

<!-- English original
If we must be learning all the time, we should make our learning effective, and more importantly, fun.
-->

如果我们必须一直在学习，我们应该让我们的学习变得有效，更重要的是，有趣。

<!-- English original
<a id="ref-active_learning"></a>
-->

<a id="ref-active_learning"></a>

<!-- English original
## Active Learning
-->

## 主动学习

<!-- English original
> <a id="ref-idm45637751338360"></a><a id="ref-idm45637751336936"></a><em>I am convinced that the best learning takes place when the learner takes charge.</em>
>
> Seymour Papert
-->

> <a id="ref-idm45637751338360"></a><a id="ref-idm45637751336936"></a><em>我相信最好的学习发生在学习者掌权时。</em>
>
> Seymour Papert

<!-- English original
Seymour Papert, the inventor of the Logo programming language and the inspiration for Lego Mindstorms, said that learning was “building knowledge structures,” and that this works best when the learner is creating something. He also said that learning through play doesn’t mean that the material being learned is easy; it means it’s engaging. In Seymour Papert’s studies, learners called their learning fun because it was hard.
-->

Seymour Papert 是标志编程语言的发明者，也是乐高 Mindstorms 的灵感，他说学习是“构建知识结构”，当学习者创造一些东西时，这最有效。他还说，通过游戏学习并不意味着学习的材料很容易；这意味着它很吸引人。在 Seymour Papert 的研究中，学习者称他们的学习很有趣，因为这很难。

<!-- English original
<a id="ref-ch20.html2"></a>Trying to solve problems, either successfully or unsuccessfully, and receiving timely feedback seems to be key to the learning process. Games are ideal for this.
-->

<a id="ref-ch20.html2"></a>尝试成功或失败地解决问题，并及时收到反馈似乎是学习过程的关键。游戏是理想的。

<!-- English original
> <a id="ref-idm45637751332152"></a>
>
> ## Chess Is One of the Oldest Educational Games
>
> This isn’t a new idea. Chess is said to have originated over a millennium ago as a way to teach strategy to noblemen.
>
> <a id="ref-idm45637751329800"></a><em>Kriegsspiel</em> (which means “wargame” in German) was a system created in 1812 to train officers in the Prussian and German armies. It is a role-playing game, with a grid, gaming pieces and dice, and ways to simulate fog of war and communication difficulties. Players on either side act as commanders, and a gamemaster acts as umpire and decides the effects of player action.
>
> Games are still used in education today. <a id="ref-idm45637751327256"></a>In March 2017, the CIA showed some of its internal training board games at SXSW.<sup><a id="ref-idm45637751325032-marker"></a>[1](#ref-idm45637751325032)</sup> The games are designed to encourage problem solving and collaboration. One, designed by Ruhnke, is designed to teach players about the political situation in Afghanistan, and he believes it gives players a much more nuanced mental model of the issues in the region than just reading briefs.
-->

> <a id="ref-idm45637751332152"></a>
>
> ## 国际象棋是最古老的教育游戏之一
>
> 这不是一个新想法。据说国际象棋起源于一千多年前，作为向贵族教授战略的一种方式。
>
> <a id="ref-idm45637751329800"></a><em>Kriegsspiel</em>（在德语中意为“兵棋推演”）是 1812 年创建的一种系统，用于训练普鲁士和德国军队的军官。它是一款角色扮演游戏，具有网格、游戏碎片和骰子，以及模拟战争迷雾和通信困难的方法。任一方的玩家充当指挥官，游戏管理员充当裁判并决定玩家动作的效果。
>
> 游戏今天仍在教育中使用。<a id="ref-idm45637751327256"></a> 2017 年 3 月，中央情报局在 SXSW 展示了一些内部训练棋盘游戏。<sup><a id="ref-idm45637751325032-marker"></a>[1](#ref-idm45637751325032)</sup> 这些游戏旨在鼓励解决问题和协作。一款由 Ruhnke 设计，旨在向玩家介绍阿富汗的政治局势，他相信它为玩家提供了一个更细致入微的心理模型，而不仅仅是阅读简报。

<!-- English original
There are lots of examples of games in computing education in recent times, including [<em>Regex Golf</em>](https://alf.nu/RegexGolf), in which players write regular expressions to match given inputs accurately, and [<em>Deadlock Empire</em>](http://deadlockempire.github.io), in which the players attempt to reveal concurrency problems by acting as a scheduler.
-->

最近有很多计算教育中的游戏示例，包括 [<em>Regex Golf</em>](https://alf.nu/RegexGolf)，其中玩家编写正则表达式以准确匹配给定的输入，以及 [<em>deadlock 帝国</em>](http://deadlockempire.github.io)，玩家试图通过充当调度器来揭示并发问题。

<!-- English original
Games are effective learning tools because people enjoy them. They are a way to get effortlessly into a flow without fear of failure posing a distraction. They can be social. They have inbuilt and instant feedback, and they have rewards or scoring systems when players get things right. These are all great features of any learning experience.
-->

游戏是有效的学习工具，因为人们喜欢它们。它们是一种毫不费力地进入潮流的方式，而不会担心失败会分散注意力。他们可以是社交的。他们有内置和即时的反馈，当玩家做对了，他们有奖励或评分系统。这些都是任何学习经验的重要特征。

<!-- English original
Other forms of active learning exist. Tutorials and discussion groups are a common example. These sorts of learning structures don’t have scores and levels like games do, but they do include active and creative engagement with the material, and feedback should come from tutors and students in the group.
-->

存在其他形式的主动学习。教程和讨论组是一个常见的例子。这类学习结构不像游戏那样有分数和级别，但它们确实包括对材料的积极和创造性的参与，反馈应该来自小组中的导师和学生。

<!-- English original
<a id="ref-active_learning_example_wheel_of_misfortu"></a>
-->

<a id="ref-active_learning_example_wheel_of_misfortu"></a>

<!-- English original
### Active Learning Example: Wheel of Misfortune
-->

### 主动学习示例：“厄运之轮”

<!-- English original
<a id="ref-idm45637751318568"></a><a id="ref-idm45637751317480"></a><a id="ref-idm45637751316120"></a><em>Wheel of Misfortune</em> is one of the best training tools we at Google have for getting new SREs, or SREs new to a system, up to speed. And it’s a game—basically, a role-playing game. There’s no board, or simulator, or any equipment needed (although a laptop and a whiteboard usually come in handy).
-->

<a id="ref-idm45637751318568"></a><a id="ref-idm45637751317480"></a><a id="ref-idm45637751316120"></a><em>不幸之轮</em>是我们在 Google 获得新的 SRE 或 SRE 新系统的最佳培训工具之一，达到速度。它是一个游戏——基本上，一个角色扮演游戏。没有电路板、模拟器或任何需要的设备（尽管笔记本电脑和白板通常会派上用场）。

<!-- English original
<em>Wheel of Misfortune</em> starts out with a gamesmaster and a team member playing the on-call engineer. The gamesmaster describes some event happening to the on-caller, generally a page or maybe some escalation from another team. The engineer playing the on-caller then responds as they would in a real situation, mitigating, root-causing, fixing the issue, and escalating, as required. The gamesmaster acts as an oracle and will answer the on-caller’s questions about what the monitoring, logging, and so on would show.
-->

<em>不幸之轮</em> 以一名游戏管理员和一名团队成员扮演值班工程师开始。GamesMaster 描述了一些发生在呼叫者身上的事件，通常是一个页面，或者可能是来自另一个团队的一些升级。然后，扮演接线员的工程师会像在真实情况下一样做出反应，根据需要缓解、根本原因、解决问题和升级。GamesMaster 充当神谕，将回答呼叫者关于监控、日志记录等会显示什么的问题。

<!-- English original
This is a deceptively simple but incredibly valuable exercise for everyone involved. As the gamesmaster, you generally spend some time beforehand getting your scenario ready, and you need to have thought it through in considerable detail before you put it to your colleagues. As the engineer playing the on-caller, or as another colleague observing, you likewise learn about your system’s behavior, and also about its monitoring, any recovery tools, points of escalation, and so on.
-->

对于所有相关人员来说，这是一个看似简单但非常有价值的练习。作为 Gamesmaster，您通常会花一些时间准备好场景，并且在将其交给同事之前，您需要仔细考虑一下。作为扮演呼叫者的工程师，或者作为另一位同事观察，您同样会了解您的系统行为，以及它的监控、任何恢复工具、升级点等。

<!-- English original
There are also skills to be learned, like techniques for troubleshooting and root-cause analysis as well as incident management. <em>Wheel of Misfortune</em> is a great way to practice these in a low-risk and (relatively) low-pressure environment.
-->

还有一些技能需要学习，例如故障排查和根本原因分析以及事件管理的技术。<em>不幸之轮</em>是在低风险和（相对）低压环境中练习这些的好方法。

<!-- English original
We take <em>Wheel of Misfortune</em> so seriously that in the Dublin (Ireland) Google SRE building, we have a room that was specially designed for it. It has amphitheater-style seating, enough for the largest team or a set of related teams; a whiteboard, and a large screen. The best part is that we SREs got to name it: it’s called <a id="ref-idm45637751303544"></a>Kobayashi Maru, after the fictional no-win training exercise from <em>Star Trek</em> (and yes, it is styled as a starship bridge). Luckily, our <em>Wheel of Misfortune</em> exercises generally have a much happier ending than the Kobayashi Maru scenario does (usually it involves noting some action items to improve dashboards or playbooks and going for coffee, rather than the Klingons destroying your starship).
-->

我们非常重视 <em>不幸之轮</em>，以至于在都柏林（爱尔兰）Google SRE 大楼中，我们有一个专门为其设计的房间。它有圆形剧场式的座位，足以容纳最大的团队或一组相关团队；白板和大屏幕。最好的部分是我们可以命名它：它被称为 <a id="ref-idm45637751303544"></a>kobayashi Maru，在 <em>Star Trek</em> 的虚构无赢训练练习之后（是的，它被称为星舰桥）。幸运的是，我们的 <em>不幸之轮</em> 练习通常比 Kobayashi Maru 的结局更快乐（通常涉及注意一些动作项目来改进仪表板或剧本并去喝咖啡，而不是 Klingons 摧毁你的星舰）。

<!-- English original
<a id="ref-active_learning_example_incident_manager"></a>
-->

<a id="ref-active_learning_example_incident_manager"></a>

<!-- English original
### Active Learning Example: Incident Manager (a Card Game)
-->

### 主动学习示例：“事件指挥官”纸牌游戏

<!-- English original
<a id="ref-ch20.html3"></a><a id="ref-ch20.html4"></a><em>Incident Manager</em> is a card game that I’ve used as the [basis of workshops to teach incident management](https://landing.google.com/sre/book/chapters/managing-incidents.html) skills (it ran at SRECon Europe 2016 and I’ve run it within Google). Solid incident management practices can mean the difference between a minor outage and a prolonged and a major outage of the kind that hurts user trust. They are key to the success of any SRE team.
-->

<a id="ref-ch20.html3"></a><a id="ref-ch20.html4"></a><em>事件管理器</em> 是我用作 [研讨会的基础，用于教授事件管理](https://landing.google.com/sre/book/chapters/managing-incidents.html) 技能的纸牌游戏（它在 SRECON Europe 2016 上运行，我在 Google 中运行）。可靠的事件管理实践可能意味着轻微中断与长期中断和严重中断之间的差异，从而损害用户信任。它们是任何 SRE 团队成功的关键。

<!-- English original
Incident management skills are about communication and coordination, and a separation of responsibilities. The difficult thing about incident management is that the techniques need to be applied during incidents, which are often stressful and confusing moments. The incident manager game was devised to give people practice in applying incident management in something approximating how dealing with production incidents can feel.
-->

事件管理技能是关于沟通和协调，以及责任的分离。事件管理的困难在于，这些技术需要在事件中应用，这通常是压力和混乱的时刻。事件管理游戏旨在让人们在应用事件管理方面进行实践，以近似处理生产事件的感觉。

<!-- English original
One common example of the sort of thing that can go wrong while responding to an incident is simply lack of structure—responders jump in, don’t coordinate or communicate with the rest of the organization, and collectively miss something vital, or all end up investigating the same potential root cause.
-->

在响应事件时可能出错的一种常见示例是缺乏结构——响应者跳进去，不与组织的其他人进行协调或沟通，集体错过了一些重要的事情，或者最终都在调查相同的潜在根本原因。

<!-- English original
Another well-known incident response antipattern is when a junior member of a team sees a potential problem but isn’t confident enough to point it out. Worse, sometimes when one person does point out an issue, others might still ignore it. I have seen postmortems describing more than one serious outage that was unnecessarily prolonged because the correct answer was suggested but no one listened. Experience (as provided in this game) can help teach confidence, and it can also help people to learn to listen to other team members who might have valuable insights.
-->

另一个著名的事件响应反模式是团队的初级成员看到潜在问题，但没有足够的信心指出它。更糟糕的是，有时当一个人确实指出一个问题时，其他人可能仍然会忽略它。我见过事后复盘描述了不止一次严重的中断，因为建议了正确的答案，但没有人听过，这些中断被不必要地延长了。经验（如本游戏中提供的）可以帮助教授信心，它还可以帮助人们学习倾听可能有宝贵见解的其他团队成员。

<!-- English original
Like <em>Wheel of Misfortune</em>, <em>Incident Manager</em> presents a production system and an outage scenario, with a gamesmaster presiding. With a team that works together on a real service, you could use that service. Running this with mixed groups, I use a short system description for a distributed storage system that looks much like the [Google File System](https://research.google.com/archive/gfs.html) (GFS), including some notes about its monitoring and other deployment information.
-->

与 <em>不幸之轮</em> 一样，<em>Incident Manager</em> 展示了一个生产系统和一个中断场景，由 GamesMaster 主持。与一个在真正服务上合作的团队，您可以使用该服务。使用混合组运行此功能，我使用的分布式存储系统使用简短的系统描述，该系统看起来很像 [Google 文件系统](https://research.google.com/archive/gfs.html) (GFS)，包括有关其监控和其他部署信息的一些说明。

<!-- English original
Participants split into two teams (representing two shifts, Europe/Middle East/Asia \[EMEA\] and US, of an on-call rotation for the service suffering the outage) and are dealt playing cards. The cards add the structure of a game, which a <em>Wheel of Misfortune</em> session lacks. They also provide useful prompts about the incident management process—their real purpose. The scenario adds the sorts of distraction from incident management processes that a real production incident does.
-->

参与者分成两个团队（代表两个班次，欧洲/中东/亚洲 \[EMEA\] 和 US，因服务中断服务而进行的值班轮换）并被发牌。卡片添加了游戏的结构，<em>不幸之轮</em> 会话缺乏。他们还提供有关事件管理过程的有用提示——它们的真正目的。该场景增加了实际生产事件所造成的事件管理流程的注意力。

<!-- English original
There are four card types: basic rules, roles, keepers, and actions, all shown in [Figure 20-1](#ref-cards_from_the_incident_manager_game).
-->

有四种卡片类型：基本规则、角色、保持器和操作，全部显示在 [图 20-1](#ref-cards_from_the_incident_manager_game) 中。

<!-- English original
<a id="ref-cards_from_the_incident_manager_game"></a>
-->

<a id="ref-cards_from_the_incident_manager_game"></a>

<!-- English original
![Cards from the Incident Manager game](assets/ssre_2001.png)
-->

![事件管理游戏中的卡片](assets/ssre_2001.png)

<!-- English original
<em>Figure 20-1. Cards from the Incident Manager game</em>
-->

<em>图 20-1　事件管理游戏中的卡片</em>

<!-- English original
Here are the basic rules:
-->

以下是基本规则：

<!-- English original
- Your team is collaborating to solve an incident, which will be described by the facilitator.
- The Incident Commander of the active shift (whichever is closest to the current location) plays first.
- If a player starts a turn with no cards in hand, they draw two.
- Each player may play one card per turn. On drawing a PLAY NOW card, the player must play it.
-->

- 您的团队正在合作解决一个事件，该事件将由主持人描述。
- 主动轮班的事件指挥官（以最接近当前位置为例）的事件指挥官首先播放。
- 如果玩家在没有牌的情况下开始回合，他们会抽两张。
- 每个玩家每回合可以打一张牌。在抽取 Play Now 卡片时，玩家必须玩它。

<!-- English original
Each player gets one role card, which they keep for the duration of the game. As in real incident management situations, roles come with responsibilities and with special powers. Each role card belongs either to an EMEA or US shift. The gamesmaster removes responder cards from the deck as needed to ensure that each shift has critical lead roles staffed.
-->

每个玩家获得一张角色卡，他们在游戏期间保留这些角色卡。与实际事件管理情况一样，角色伴随着责任和特殊权力。每个角色卡都属于 EMEA 或 US 班次。Gamesmaster 根据需要从牌组中移除响应者卡，以确保每个班次都配备关键的主角角色。

<!-- English original
Here are the roles:
-->

以下是角色：

<!-- English original
**<dfn>Incident commander (IC)</dfn>**
-->

**<dfn>事件指挥官（IC）</dfn>**

<!-- English original
The IC is the final authority on all decisions. You can veto any action taken by another player.
-->

IC 是所有决定的最终权威。您可以否决其他玩家采取的任何行动。

<!-- English original
The IC can take one action of their choice each round, subject to the facilitator’s approval (no action card required).
-->

IC 可以在每轮中采取他们选择的一项行动，但须经辅导员批准（无需行动卡）。

<!-- English original
**<dfn>Planning lead</dfn>**
-->

**<dfn>计划线索</dfn>**

<!-- English original
The planning lead tracks the status of the incident, including actions taken, efforts under way, and anything that might need to be done later (for instance, undoing mitigation efforts).
-->

计划负责人跟踪事件的状态，包括采取的行动、正在进行的努力以及以后可能需要做的任何事情（例如，取消缓解努力）。

<!-- English original
You can check and reorder the next five cards in the deck each turn.
-->

您可以每回合检查并重新排列卡组中的下五张牌。

<!-- English original
**<dfn>Operations lead</dfn>**
-->

**<dfn>运营领导</dfn>**

<!-- English original
The operations lead coordinates responders, making sure that efforts are not duplicated.
-->

操作负责人协调响应者，确保工作不重复。

<!-- English original
You can check any one piece of monitoring or logging each turn (no action card required).
-->

您可以每回合检查任何一项监控或记录（无需操作卡）。

<!-- English original
**<dfn>Communications lead</dfn>**
-->

**<dfn>通信线索</dfn>**

<!-- English original
You are responsible for updating any affected teams or external users about the status of this incident.
-->

您有责任更新任何受影响的团队或外部用户了解此事件的状态。

<!-- English original
You can communicate with users or escalate internally to another team or a business owner each turn (no action card required).
-->

您可以与用户沟通或在内部升级到另一个团队或企业主（无需操作卡）。

<!-- English original
**<dfn>Responder</dfn>**
-->

**<dfn>响应者</dfn>**

<!-- English original
The responder has no special abilities.
-->

响应者没有特殊能力。

<!-- English original
Yours is but to contribute to the effort as your cards allow and as the IC thinks best.
-->

您的只是在您的卡允许和 IC 认为最好的情况下为努力做出贡献。

<!-- English original
As in real life, the incident commander should start an incident document describing the progress toward resolving the “incident” (this could be a shared document or a whiteboard/flipchart).
-->

与现实生活中一样，事件指挥官应启动一份事件文件，描述解决“事件”的进展情况（这可能是共享文件或白板/挂图）。

<!-- English original
Each player on the active shift takes a turn, as described by the basic rules. They draw action cards—some of these can be kept, but some must be played immediately. The actions are the sort of things that might happen during an incident—some of these are helpful and some are not.
-->

如基本规则所述，主动班次上的每个玩家都会轮流。他们抽取动作牌——其中一些可以保留，但有些必须立即打出。这些行动是事件中可能发生的事情——其中一些是有帮助的，有些则没有。

<!-- English original
Here are some examples of actions:
-->

以下是一些行动的例子：

<!-- English original
- Check monitoring
- Query a running process
- Query logs for a given job
- Roll back a process
- Modify load-balancing configurations
- Develop a new utility or script (the facilitator decides how many turns this will require, and the player who plays this will be out of the game for that number of turns)
- Modify a job (change flags, number of instances, etc.)
- Bug fix, cherry-pick and roll-out—again, requires a number of turns to be decided by the facilitator
- Escalate to developers (played by the facilitator)—the player who plays this loses a number of subsequent turns depending on how well the facilitator feels the SRE team did on investigating the situation before escalating
- Escalate to business owners (for an answer about any decision impacting users)
-->

- 检查监控
- 查询正在运行的进程
- 给定作业的查询日志
- 回滚进程
- 修改负载均衡配置
- 开发一个新的实用程序或脚本（主持人决定这需要多少回合，玩这个的玩家将在这个回合中退出游戏）
- 修改作业（更改标志、实例数量等）
- 错误修复、挑选和推出——同样，需要由辅导员决定许多转弯
- 升级到开发者（由主持人扮演）——玩这个游戏的玩家会输掉许多后续回合，这取决于主持人在升级之前对情况的表现如何
- 升级到企业主（有关影响用户的任何决策的答案）

<!-- English original
Here are some examples of PLAY NOW cards:
-->

以下是 Play Now 卡片的一些示例：

<!-- English original
- Shift change: active shift loses all their cards; the other shift takes over
- An unspecified terrible thing happens (the gamesmaster decides)
- Noisy alerting: paged for an irrelevant minor problem, lose a turn
- Interfering executive: communications lead misses their next turn dealing with it (also a planning lead variant)
- Engineers not involved in the incident response overload your monitoring: lose all your monitoring check cards
-->

- 班次变化：主动班次失去所有卡片；另一个转变接管
- 发生了未指明的可怕事情（GamesMaster 决定）
- 噪音告警：寻呼无关小问题，输掉转弯
- 干涉主管：沟通主管错过了下一轮处理它的问题（也是计划的领导变体）
- 不参与事件响应的工程师会超载您的监控：丢失所有监控检查卡

<!-- English original
This game teaches incident management skills quickly, without being dull (and really, very little is duller than sitting through a bunch of slides about processes). Here, people get to actually use the process, with time and resource constraints like in a real incident. It builds confidence that they can use the incident management processes under stress. The cards reinforce real-world problems that arise in incident management (such as the interfering executives who can descend if communication isn’t good, or bystanders overloading monitoring if the operations lead isn’t coordinating who is working on different tasks).
-->

这个游戏可以快速教授事件管理技能，而不是沉闷（实际上，几乎没有比坐在一堆关于流程的幻灯片上更迟钝了）。在这里，人们可以实际使用该过程，就像真实事件中的时间和资源限制一样。它建立了他们可以在压力下使用事件管理流程的信心。这些卡片强化了事件管理中出现的现实问题（例如，如果沟通不佳的情况下，干涉的高管可能会下降，或者如果操作负责人没有协调谁在不同的任务中工作，则旁观者会超载监控）。

<!-- English original
This game requires preparation to work well. It won’t work well if the group size is larger than around 12. The group also needs to have a shared understanding of the system that the game is based on, either because it’s their actual system or via a description. Like <em>Wheel of Misfortune</em>, it needs careful preparation of the scenarios by the gamesmaster, so that the gamesmaster can answer the questions that players will ask about system behavior. You should also organize props, like a shared incident document, ahead of time<a id="ref-idm45637751250264"></a><a id="ref-idm45637751241944"></a>.<a id="ref-idm45637751251544"></a>
-->

这个游戏需要做好准备才能正常工作。如果组的大小大于 12 左右，它就无法正常工作。该组还需要对游戏所基于的系统有一个共同的理解，因为它是他们的实际系统或通过描述。像<em>不幸之轮</em>，需要由 Gamesmaster 仔细准备场景，以便 GamesMaster 可以回答玩家对系统行为提出的问题。您还应该提前组织道具，例如共享事件文档 <a id="ref-idm45637751250264"></a><a id="ref-idm45637751241944"></a>。<a id="ref-idm45637751251544"></a>

<!-- English original
<a id="ref-active_learning_example_sre_classroom"></a>
-->

<a id="ref-active_learning_example_sre_classroom"></a>

<!-- English original
### Active Learning Example: SRE Classroom
-->

### 主动学习示例：SRE 课堂

<!-- English original
<a id="ref-idm45637751249352"></a><a id="ref-idm45637751248008"></a>SRE Classroom isn’t a game. It’s a workshop that a number of Google SREs (including me) have been running since 2012. We’ve run it at many public conferences (including [USENIX LISA](https://www.usenix.org/blog/non-abstract-large-system-design-sysadmins), USENIX SREcon, O’Reilly Velocity, and FLOSS UK) and we’ve run it by invitation at Google offices. It has been run in two formats: half day, with only design exercises, and as a full day, which includes some talks.
-->

<a id="ref-idm45637751249352"></a><a id="ref-idm45637751248008"></a>SRE 课堂不是游戏。这是一个自 2012 年以来一直运行的 Google SRE（包括我）的研讨会。我们在许多公共会议上运行它（包括[usenix lisa](https://www.usenix.org/blog/non-abstract-large-system-design-sysadmins)、usenix srecon、o'reilly velocity，和 Floss UK），我们已经在 Google 办公室通过邀请运行它。它以两种形式运行：半天，只有设计练习，全天，包括一些演讲。

<!-- English original
SRE Classroom is intended to teach people how to do practical distributed systems design and basic capacity planning. This is quite an ambitious thing; it’s a complex area of practice, and people attend with radically different levels of experience.
-->

SRE 课堂旨在教人们如何进行实用的分布式系统设计和基本容量规划。这是一个相当雄心勃勃的事情。这是一个复杂的实践领域，人们以完全不同的经验水平参加。

<!-- English original
I’m one of the very few SREs who have been on both sides of the fence for this particular event. Before I joined Google I attended one of the very first versions of this workshop, at the Google office in London in 2012. After I started at Google, I was quite active in updating the content of the workshop along with several others, and I taught it many times. Recently, I developed a more in-depth version of it (it’s around three days long if run continuously) for new Google SREs without systems design experience, or for non-SRE Googlers who are interested in joining SRE.
-->

我是为数不多的 SRE 之一，为这一特殊事件站在了围栏的两边。在我加入 Google 之前，我参加了本次研讨会的第一个版本，即 2012 年在伦敦的 Google 办公室。在我开始使用 Google 之后，我非常积极地与其他几个人一起更新了研讨会的内容，并且我教了很多次。最近，我为没有系统设计经验的新 Google SRE 或有兴趣加入 SRE 的非 SRE Google 人开发了一个更深入的版本（如果连续运行大约三天）。

<!-- English original
In the workshop, we throw the participants in at the deep end of the pool, to sink or swim. At the beginning of the workshop we split the participants into groups of around five, each group having a facilitator. They get a problem statement and some nonfunctional requirements around scale and resilience to failure. These scaling and resilience requirements are really the heart of the problem. One of our problems uses business logic that is as simple as a SQL join, but the system being designed must scale to roughly the number of page views that Google serves daily—which is a lot!
-->

在研讨会上，我们把参与者扔到游泳池的深处，下沉或游泳。在研讨会开始时，我们将参与者分成大约五人组，每个小组都有一个促进者。他们得到一个问题陈述和一些关于规模和对故障的弹性的非功能性要求。这些扩展和弹性要求确实是问题的核心。我们的问题之一使用的业务逻辑与 SQL 连接一样简单，但所设计的系统必须大致扩展到 Google 每天提供的页面浏览量——这很多！

<!-- English original
Then, each team is asked to design the system and to come up with some initial capacity estimates for the hardware needed to run it. At the end, we run through a design that meets the goals and then discuss.
-->

然后，每个团队都被要求设计系统，并对运行它所需的硬件进行一些初始容量估计。最后，我们完成了一个符合目标的设计，然后进行讨论。

<!-- English original
Teams work together on the design. The facilitator’s job isn’t to give answers. The facilitator’s job is to clarify anything in the problem that isn’t clear, to help the team by asking the right questions when needed to avoid spending too much time down rabbit holes, and to make sure that no one person is dominating the conversation. The team does the work together, because what we are trying to do is to develop their ability to design distributed systems (and that is not quite the same thing as coming up with a correct design for this particular system). In many ways, it doesn’t really matter if the team actually gets all the way to the “correct” answer. The process is the point. What really matters is that people have spent time wrestling with the problems and thinking about the trade-offs that different solutions imply.
-->

团队在设计上共同努力。主持人的工作不是给出答案。主持人的工作是澄清问题中任何不清楚的问题，通过在需要时提出正确的问题来帮助团队，以避免在兔子洞中花费太多时间，并确保没有人主导对话。团队一起完成工作，因为我们正在努力发展他们设计分布式系统的能力（这与为这个特定系统提出正确的设计并不完全相同）。在许多方面，团队是否真的完全得到“正确”的答案并不重要。过程是重点。真正重要的是，人们花时间与问题搏斗，思考不同解决方案所暗示的权衡取舍。

<!-- English original
As I mentioned earlier, I’ve been on the nonteaching side of the fence as well, and it is in some ways hard work. But my experience of it, as both learner and teacher, is that it’s possible to lose yourself in the work so deeply that you and your team will entirely lose track of time working and discussing the problems. Like Seymour Papert’s students, they find that it is fun because it is hard. The large majority of those who have attended have enjoyed it and found it useful (as reported on post-session surveys). Participants are certainly significantly more skilled and confident at systems design and capacity estimation at the end of the workshop. Only a small minority of students (low single-digit percentages) strongly disliked the active learning experience. Those participants tended to be people who wanted to sit back and let someone read slides to them rather than learning through experience.
-->

正如我之前提到的，我也一直站在栅栏的非教化方面，这在某些方面是一项艰苦的工作。但我作为学习者和教师的经验是，有可能深深地迷失在工作中，以至于您和您的团队将完全忘记工作时间和讨论问题。就像 Seymour Papert 的学生一样，他们发现这很有趣，因为这很难。大多数参加过的人都喜欢它并发现它很有用（正如会后调查中报道的那样）。在研讨会结束时，参与者在系统设计和容量估计方面肯定更加熟练和自信。只有少数学生（低个位数百分比）强烈不喜欢主动学习体验。这些参与者往往是那些想坐下来让某人为他们阅读幻灯片而不是通过经验来学习的人。

<!-- English original
This sort of exercise is also quite an effective way of learning the reasons for the architecture of a system. We’ve used different system designs as the basis of this workshop at different times, but one we’ve used quite often is <a id="ref-idm45637751240840"></a>[Photon](https://research.google.com/pubs/pub41318.html), a log-joining pipeline. The reason we like using this one is that for most workshop attendees, it’s different from the sorts of systems they work on day to day, so it’s more of a challenge. Photon is a fairly complicated beast—I was on the SRE team that owned the service. I noticed that going through an exercise like the SRE Classroom workshop yields a much deeper and better understanding of Photon than just reading about it or watching someone talk about it. Putting in the effort to wrestle with the problems yourself really works. This really pays dividends when you are an SRE and trying to figure out the latest failure mode that your system is currently exhibiting.
-->

这种练习也是学习系统架构原因的一种非常有效的方法。我们在不同时间使用了不同的系统设计作为本次研讨会的基础，但我们经常使用的一种是 <a id="ref-idm45637751240840"></a>[Photon](https://research.google.com/pubs/pub41318.html)，这是一种日志连接管道。我们喜欢使用这个的原因是对于大多数研讨会与会者来说，它与他们日常工作的系统类型不同，所以它更具挑战性。Photon 是一头相当复杂的野兽——我在拥有该服务的 SRE 团队中。我注意到，通过像 SRE 课堂研讨会这样的练习可以产生对 Photon 的更深入、更好的理解，而不是仅仅阅读或观看某人谈论它。努力解决自己的问题确实有效。当您是 SRE 并试图找出您的系统当前展示的最新故障模式时，这确实会带来回报。

<!-- English original
This is a technique I use myself now when I need to learn a new system: first figure out the functional and nonfunctional requirements, then sketch a design myself, and only then read about how the system actually works. Regardless of whether what I came up with was close to reality, I find I understand its constraints and trade-offs much faster than I can just by learning about it passively. It takes longer, but in many cases the time investment is well worth it.
-->

这是我现在需要学习新系统时使用的一项技术：首先找出功能和非功能性需求，然后自己绘制一个设计，然后才了解系统的实际工作原理。不管我想出的东西是否接近现实，我发现我了解它的限制和权衡比通过被动了解它要快得多。这需要更长的时间，但在许多情况下，投资是非常值得的。

<!-- English original
If your team is taking on a new service, or using a new piece of infrastructure, you can do this sort of thing with your entire team, a whiteboard, and a little preparation, and it’s a lot more fun than sitting through a presentation. The downside of it is that it’s not a great technique for remote teams; being in a room together really helps.
-->

如果您的团队正在接受新服务，或者使用新的基础设施，您可以与整个团队、白板和一些准备工作一起做这种事情，而且比坐着观看演示要有趣得多。不利的一面是它对于远程团队来说不是一个很好的技术。一起在房间里真的很有帮助。

<!-- English original
<a id="ref-costs_of_failing_to_learn"></a>
-->

<a id="ref-costs_of_failing_to_learn"></a>

<!-- English original
## The Costs of Failing to Learn
-->

## 学习失败的代价

<!-- English original
<a id="ref-idm45637751244632"></a>SRE teams are sometimes going to learn things the hard way. We might cause or extend an outage. Much worse, we might cause a security breach; we might lose user data. Production problems are going to bite us sometimes, but it’s a very, very expensive way to learn and we can’t afford to repeat the lesson. We need to do better. SRE organizations must therefore be training and learning organizations.
-->

<a id="ref-idm45637751244632"></a>SRE 团队有时会以艰难的方式学习事物。我们可能会导致或延长中断。更糟糕的是，我们可能会导致安全漏洞；我们可能会丢失用户数据。生产问题有时会困扰我们，但这是一种非常非常昂贵的学习方式，我们不能重复这节课。我们需要做得更好。因此，SRE 组织必须是培训和学习组织。

<!-- English original
There are other tangible costs to any SRE organization that isn’t a good training organization. The first cost is a longer time for new hires or for those switching between teams to become productive. In larger organizations with multiple SRE teams, you might also find less cohesion between SRE teams. If they don’t share a common training and learning system and share knowledge, teams will diverge in their mindset, techniques, and approaches to the job. Teams are likely to create or adopt different tools and processes for the same purpose, increasing development cost and adding barriers for those switching between teams.
-->

任何不是好的培训组织的 SRE 组织还有其他有形的成本。第一个成本是新员工或团队之间切换以提高工作效率的时间更长。在拥有多个 SRE 团队的大型组织中，您还可能会发现 SRE 团队之间的凝聚力较少。如果他们不共享一个共同的培训和学习系统并分享知识，团队将在他们的工作思维、技术和方法上产生分歧。团队可能会出于相同目的创建或采用不同的工具和流程，从而增加开发成本并为团队之间的切换增加障碍。

<!-- English original
SRE teams that can’t share knowledge won’t work as effectively with other non-SRE engineering teams in their organization. SRE teams are, in effect, constantly training development teams and their own junior members about good production practices. They do this via design reviews, launch readiness reviews, postmortems, and maybe other avenues like formal training or rotations working with the SRE team.
-->

无法共享知识的 SRE 团队与其组织中的其他非 SRE 工程团队有效地工作。SRE 团队实际上是不断培训开发团队和他们自己的初级成员了解良好的生产实践。他们通过设计审查、发布准备审查、事后复盘以及与 SRE 团队合作的正式培训或轮换等其他途径来做到这一点。

<!-- English original
Another major cost for SRE teams who aren’t strong in training is that newer team members who aren’t confident in their skills and in their knowledge of their service can find themselves under increased stress, particularly when they are on call. This is a major risk factor for burnout, and it’s awful for team effectiveness and morale. Furthermore, a burned-out SRE team is a far less effective SRE team, and that can pose an existential risk to the entire enterprise. We owe it to ourselves and our teams to be good at both teaching and learning.
-->

对于训练不强的 SRE 团队来说，另一个主要成本是对自己的技能和对服务的了解没有信心的新团队成员可能会发现自己承受着更大的压力，尤其是在他们被叫的时候。这是倦怠的主要风险因素，对团队的有效性和士气来说是可怕的。此外，烧毁的 SRE 团队是一个效率低得多的 SRE 团队，这可能会对整个企业构成生存风险。我们应该为自己和我们的团队做好教学和学习。

<!-- English original
SRE teams that don’t learn and don’t teach are ineffective. Learning and teaching are therefore core SRE skills; but they’re skills in which many of us aren’t specifically trained. They’re also skills that most of us don’t really think about as being vital to SRE.
-->

不学习和不教的 SRE 团队效率低下。因此，学习和教学是 SRE 的核心技能；但它们是我们中的许多人没有经过专门培训的技能。它们也是我们大多数人并不真正认为对 SRE 至关重要的技能。

<!-- English original
In recent years, we have explicitly added teaching and education to the SRE job description at Google in order to recognize that it should be one of core competencies.
-->

近年来，我们明确将教学和教育添加到 Google 的 SRE 职位描述中，以认识到它应该是核心竞争力之一。

<!-- English original
<a id="ref-learning_habits_of_effective_sre_teams"></a>
-->

<a id="ref-learning_habits_of_effective_sre_teams"></a>

<!-- English original
## Learning Habits of Effective SRE Teams
-->

## 有效 SRE 团队的学习习惯

<!-- English original
<a id="ref-ch20.html5"></a><a id="ref-ch20.html6"></a>Learning isn’t only about onboarding new team members or services. Effective SRE teams incorporate learning into their regular working practices. The two most widespread learning habits for SRE teams are regular production meetings and postmortem incident analysis. It is very difficult to run a large and complex service reliably without implementing both of these practices.
-->

<a id="ref-ch20.html5"></a><a id="ref-ch20.html6"></a>学习不仅仅是为新团队成员或服务提供服务。有效的 SRE 团队将学习纳入他们的常规工作实践。SRE 团队的两个最广泛的学习习惯是定期生产会议和事后复盘事件分析。如果不实施这两种做法，就很难可靠地运行大型复杂的服务。

<!-- English original
<a id="ref-production_meetings"></a>
-->

<a id="ref-production_meetings"></a>

<!-- English original
### Production Meetings
-->

### 生产会议

<!-- English original
<a id="ref-idm45637751212904"></a><a id="ref-idm45637751216696"></a>You can view a weekly production meeting, in which developers and SREs [meet to discuss the state of their service](https://landing.google.com/sre/book/chapters/communication-and-collaboration.html), partly as a process of learning. The team as a whole learns new things about how the service is performing and what problems are occurring. Individuals on the team usually learn some new things about how the service operates, too. Most well-run production meetings tend to spawn sets of follow-up actions that require people to go and find answers that weren’t known during the meeting.
-->

<a id="ref-idm45637751212904"></a><a id="ref-idm45637751216696"></a>您可以查看每周生产会议，开发人员和 SRE [会面讨论他们的服务状态](https://landing.google.com/sre/book/chapters/communication-and-collaboration.html)，部分是作为学习的过程。整个团队将了解有关服务的执行情况以及正在发生的问题的新内容。团队中的个人通常也会了解有关服务如何运作的一些新内容。大多数运行良好的生产会议往往会产生一系列后续行动，这些行动要求人们去寻找会议期间不为人知的答案。

<!-- English original
There are a couple of ways to maximize the value of your production meeting as an active learning opportunity.
-->

有几种方法可以最大限度地提高您的生产会议作为积极学习机会的价值。

<!-- English original
For engineers new to the team, consider having them keep a list of anything that comes up in the production meeting that isn’t clear to them. In most organizations, the new engineer should have a team member designated as a mentor to help them get up to speed. After each production meeting, that mentor can explain items noted from the production meeting to the new engineer. This is also a good opportunity to make sure your team documentation is up to date.
-->

对于团队中的新工程师，请考虑让他们保留生产会议中出现的任何他们不清楚的内容的清单。在大多数组织中，新工程师应该有一个团队成员指定为导师，以帮助他们加快速度。在每次生产会议之后，该导师可以向新工程师解释生产会议记录的项目。这也是确保您的团队文档是最新的好机会。

<!-- English original
When issues arising in the production meeting are not clear to experienced members of the team, another learning opportunity presents itself. One engineer (either someone who does understand the issue or who is tasked to research it) can bring the knowledge back to the rest of the team, perhaps during the next production meeting. These sorts of poorly understood corners of your systems are also among the best sources of ideas for your <em>Wheel of Misfortune</em> sessions.
-->

当生产会议中出现的问题对团队的经验丰富的成员不清楚时，另一个学习机会就会出现。一位工程师（无论是了解问题的人还是负责研究它的人）都可以将知识带回团队的其他成员，可能是在下一次生产会议期间。您系统中这些难以理解的角落也是您 <em>不幸</em> 会议的最佳想法来源之一。

<!-- English original
<a id="ref-postmortems-id00016"></a>
-->

<a id="ref-postmortems-id00016"></a>

<!-- English original
### Postmortems
-->

### 事后复盘

<!-- English original
<a id="ref-idm45637751233080"></a><a id="ref-idm45637751203832"></a>Postmortems are another great (if sometimes expensive) learning opportunity. Both the process of writing them and the final artifacts are really valuable for learning curious corners of your systems and technologies (as well as for the headline purpose of actually avoiding repeating the incident).
-->

<a id="ref-idm45637751233080"></a><a id="ref-idm45637751203832"></a>事后复盘是另一个很好的（如果有时是昂贵的）学习机会。编写它们的过程和最终的工件对于学习系统和技术的奇怪角落非常有价值（以及实际上避免重复事件的标题）。

<!-- English original
Postmortems, however, are not very active in and of themselves. You can activate them, though.
-->

然而，事后复盘本身并不是很活跃。不过，您可以激活它们。

<!-- English original
I set up a postmortem reading club as a key avenue for a number of closely related SRE teams to share understanding about the systems we run. Every fortnight we choose the most interesting postmortem from the recent past, and we have a semi-structured discussion. There is a rotating chairperson, whose responsibility is to lead the discussion and keep notes. We generally use a whiteboard to describe the sequence of events to everyone’s satisfaction, drawing on the knowledge of the people in the room to fill in any blanks or required context. When that is complete, we look at action items, again drawing on the collective wisdom of the room to add meaning.
-->

我成立了一个事后复盘阅读俱乐部，作为许多密切相关的 SRE 团队分享对我们运行的系统的理解的关键途径。每隔两周，我们就会从最近的过去中选择最有趣的事后复盘，我们进行了半结构化的讨论。有一位轮换主席，他的职责是领导讨论并保持笔记。我们通常使用白板来描述每个人都满意的事件顺序，利用房间里的人的知识来填补任何空白或所需的上下文。完成后，我们再看动作项目，再次借鉴房间的集体智慧来增加意义。

<!-- English original
Attending one of these sessions is a much richer learning experience than simply reading a document.
-->

参加其中一个会议是比简单地阅读文档更丰富的学习体验。

<!-- English original
Operations reviews are a lighter-hearted incarnation of the same sort of idea—pager-carriers and on-call people of all varieties come together for sociable and humorous discussions of recent problems and outages. Frequently at Google, we encourage attendance at such events with bribes such as cake. Expensing the weekly ops review donuts might be one of the best financial investments an SRE manager can make in their team’s development.<a id="ref-idm45637751207512"></a><a id="ref-idm45637751200552"></a>
-->

运营审查是同一种想法的轻松化身——寻呼机和值班各种人聚集在一起，就最近的问题和中断进行社交和幽默的讨论。经常在 Google 上，我们鼓励带着蛋糕等贿赂参加此类活动。花费每周运营审查甜甜圈可能是 SRE 经理可以在团队发展中进行的最佳财务投资之一。<a id="ref-idm45637751207512"></a><a id="ref-idm45637751200552"></a>

<!-- English original
<a id="ref-call_to_action_ditch_the_boring_slides"></a>
-->

<a id="ref-call_to_action_ditch_the_boring_slides"></a>

<!-- English original
## A Call to Action: Ditch the Boring Slides
-->

## 行动号召：放弃无聊的幻灯片

<!-- English original
In this chapter, I’ve talked about a variety of ways that I and other Googlers have used active methods to teach and learn. You can apply these sorts of techniques to your own team’s tools, systems, and processes, too.
-->

在本章中，我谈到了我和其他 Google 员工使用积极的方法进行教学和学习的各种方式。您也可以将这些技术应用于您自己团队的工具、系统和流程。

<!-- English original
There is almost nothing more critical to the success of any SRE team than the ability of its members to learn. Active learning methods are among the most effective (and often the most engaging and fun) ways of achieving that. So, why not ditch the slides and use some of these techniques next time you need to run some kind of training?<a id="ref-idm45637751195784"></a><a id="ref-idm45637751194232"></a>
-->

任何 SRE 团队的成功几乎没有什么比其成员的学习能力更重要的了。主动学习方法是实现这一目标的最有效（也是最有趣和最有趣）的方法之一。那么，为什么不在下次需要进行某种培训时放弃幻灯片并使用其中一些技术呢？<a id="ref-idm45637751195784"></a><a id="ref-idm45637751194232"></a>

<!-- English original
<a id="ref-idm45637751197816"></a>
-->

<a id="ref-idm45637751197816"></a>

<!-- English original
## Bio
-->

## 贡献者经历

<!-- English original
Laura Nolan taught herself to program in her teens, did a CS degree, and worked as a developer and as a software performance engineer before joining Google SRE in early 2013. At Google, she worked mainly on large data processing pipelines and the network, so all tubes basically. She was co-chair of USENIX’s SREcon EMEA conference in 2017 and 2018.
-->

Laura Nolan在 2013 年初加入 Google SRE 之前，在她十几岁的时候自学了编程，获得了 CS 学位，并担任了开发人员和软件性能工程师。在 Google，她主要从事大型数据处理管道和网络工作，因此所有管子基本上都是如此。她是 2017 年和 2018 年 USENIX 的 SRECON EMEA 会议的联合主席。

<!-- English original
## Notes
-->

## 注释

<!-- English original
<a id="ref-idm45637751325032"></a><sup>[1](#ref-idm45637751325032-marker)</sup> [“The CIA Is Training Its Officers With D&amp;D-Style Tabletop RPGs”](http://io9.gizmodo.com/the-cia-is-training-its-officers-with-d-d-style-tableto-1793295549) by Beth Elderkin and [“Why the CIA uses board games to train its officers”](http://money.cnn.com/2017/03/13/technology/cia-board-games-training/) by Selena Larson.
-->

<a id="ref-idm45637751325032"></a><sup>[1](#ref-idm45637751325032-marker)</sup> [“中央情报局正在用 D&D 风格的桌面 RPG 培训其官员”](http://io9.gizmodo.com/the-cia-is-training-its-officers-with-d-d-style-tableto-1793295549)Beth Elderkin 和[“为什么中央情报局使用棋盘游戏来训练其官员”](http://money.cnn.com/2017/03/13/technology/cia-board-games-training/)由 Selena Larson。
