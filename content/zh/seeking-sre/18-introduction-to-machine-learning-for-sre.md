{
  "title": "第 18 章　面向 SRE 的机器学习入门",
  "heading": "第 18 章　面向 SRE 的机器学习入门",
  "weight": 25,
  "translationKey": "seeking-sre/18-introduction-to-machine-learning-for-sre",
  "source": "https://learning.oreilly.com/library/view/seeking-sre/9781491978856/ch18.html",
  "previous": "17-engineering-for-data-durability",
  "following": "19-00-part-iii-sre-best-practices-and-technologies"
}

> **机器翻译**：本页为机器翻译初稿，部分内容已校订。

<!-- English original
# Chapter 18. Introduction to Machine Learning for SRE
-->

<!-- English original
<a id="ref-introduction_to_machine_learning_for_sre"></a>
-->

<a id="ref-introduction_to_machine_learning_for_sre"></a>

<!-- English original
<em>Ricardo Amaro, Acquia</em>
-->

<em>Ricardo Amaro，阿奎亚</em>

<!-- English original
<a id="ref-why_use_machine_learning_for_srequestion"></a>
-->

<a id="ref-why_use_machine_learning_for_srequestion"></a>

<!-- English original
## Why Use Machine Learning for SRE?
-->

## 为什么在 SRE 中使用机器学习？

<!-- English original
<a id="ref-ch18.html0"></a><a id="ref-ch18.html1"></a><a id="ref-ch18.html2"></a>In <a id="ref-idm45637752093768"></a>clear and simple words: because it makes sense and mostly because we (now) can.
-->

<a id="ref-ch18.html0"></a><a id="ref-ch18.html1"></a><a id="ref-ch18.html2"></a>在 <a id="ref-idm45637752093768"></a> 清晰而简单的词中：因为它是有意义的，主要是因为我们（现在）可以。

<!-- English original
SRE, fundamentally, is what happens when you ask a software engineer to design an operations function.<sup><a id="ref-ch18fn1-marker"></a>[1](#ref-ch18fn1)</sup>
-->

从根本上说，SRE 是当您要求软件工程师设计操作功能时会发生什么。<sup><a id="ref-ch18fn1-marker"></a>[1](#ref-ch18fn1)</sup>

<!-- English original
This chapter is based on the [presentation I did at DrupalCon Vienna](https://events.drupal.org/vienna2017/sessions/intelligent-automation-and-machine-learning-site-reliability-engineering). Here we will be exploring some machine learning solutions for a few SRE open questions:
-->

本章基于[我在 Drupalcon 维也纳做的演讲](https://events.drupal.org/vienna2017/sessions/intelligent-automation-and-machine-learning-site-reliability-engineering)。在这里，我们将探索一些 SRE 开放式问题的机器学习解决方案：

<!-- English original
- How do we automate those repetitive tasks that just generate toil and that no one wants to do?
- How do we look at data and preview what’s going to happen to our system in the future?
- How do we reinforce “applying software engineering to an operations function”?
-->

- 我们如何自动化那些只产生琐碎事务并且没有人愿意做的重复任务？
- 我们如何查看数据并预览未来我们的系统将发生什么？
- 我们如何加强“将软件工程应用到运营功能”？

<!-- English original
The automation of operation processes is a critical target we pursue. As artificial intelligence (AI) and machine learning get better, the tasks that we can automate increase. If we keep the historical data to programmatically react to something new, we will be able to fix the issue beforehand because the system will alert us as to what is going to happen instead of having someone manually analyzing the past results and trying to preview the future.
-->

运营流程的自动化是我们追求的关键目标。随着人工智能（AI）和机器学习的进步，我们可以自动化的任务增加。如果我们保留历史数据以对新事物进行编程反应，我们将能够事先解决问题，因为系统会提醒我们将要发生的事情，而不是让某人手动分析过去的结果并尝试预览未来。

<!-- English original
> <a id="ref-idm45637752087304"></a><em>I’ve just picked up a fault in the AE35 unit. It’s going to go 100% failure in 72 hours.</em>
>
> HAL 9000, <em>2001: A Space Odyssey</em>
-->

> <a id="ref-idm45637752087304"></a><em>我刚刚在 AE35 单元中发现了一个故障。它将在 72 小时内失败 100%。</em>
>
> HAL 9000, <em>2001：太空奥德赛</em>

<!-- English original
That gives us the chance to use our time for more innovative tasks and feature development. Although this certainly is not an overnight achievement, lately we have seen the line between the work of machines and humans grow thin. Through the advances that machine learning and automation can offer, we can enable greater productivity among teams and businesses.
-->

这使我们有机会利用我们的时间进行更具创新性的任务和功能开发。虽然这当然不是一夜之间的成就，但最近我们看到机器和人类工作之间的界限变得越来越薄。通过机器学习和自动化可以提供的进步，我们可以在团队和企业之间实现更高的生产力。

<!-- English original
I’ve tried to make this chapter as simple as possible because it is intended for people who want to learn some basics about how to explore and improve automated response on critical systems and lower the level of manual operational work. The goal here is not to dive too deeply into machine learning (see the references at the end of the chapter) but just to give you an idea of how easy it is to get started playing with some of these techniques. Therefore, I go over the basics of AI implementations and then give some examples for using machine learning techniques, behavioral analytics, statistics, and specific tools for this domain.
-->

我试图使本章尽可能简单，因为它适用于想要学习一些关于如何在关键系统上探索和改进自动响应的基础知识，并降低手动操作工作水平的人。这里的目标不是太深入地研究机器学习（请参阅本章末尾的参考资料），只是为了让您了解开始使用其中一些技术是多么容易。因此，我回顾了 AI 实现的基础知识，然后给出了一些使用机器学习技术、行为分析、统计和特定工具的示例。

<!-- English original
<a id="ref-why_and_how_should_my_company_be_engaging"></a>
-->

<a id="ref-why_and_how_should_my_company_be_engaging"></a>

<!-- English original
## Why and How Should My Company Be Engaging in This?
-->

## 我的公司为什么以及如何参与其中？

<!-- English original
A few major and medium-sized companies are adopting AI and machine learning technology for its usefulness in augmenting human understanding of complex interaction and datasets by uncovering the unknowns. This enables preventing toil that could have been avoided and also frees resources to be more innovative and creative, bringing value to the businesses. That is the job of the SRE.
-->

一些中型和中型公司正在采用人工智能和机器学习技术，通过发现未知因素来增强人类对复杂交互和数据集的理解。这能够防止本可以避免的琐碎事务并释放资源以更具创新性和创造性，为企业带来价值。这是 SRE 的工作。

<!-- English original
<a id="ref-some_sre_problems_machine_learning_can_he"></a>
-->

<a id="ref-some_sre_problems_machine_learning_can_he"></a>

<!-- English original
### Some SRE Problems Machine Learning Can Help Solve
-->

### 机器学习可以帮助解决哪些 SRE 问题？

<!-- English original
<a id="ref-idm45637752075176"></a>Supposedly, we could solve all the problems that arise for SREs using techniques of automatic treatment of routines and carefully observing all past events, inferring strategies for regeneration of processes and services. But that day is yet to come, and we now can foresee such horizons only by investigating innovative forms of automation that subtly arrive to our work in the form of AI.
-->

<a id="ref-idm45637752075176"></a>据说，我们可以使用自动处理例程的技术和仔细观察过去的所有事件来解决 SRE 出现的所有问题，推断流程和服务再生的策略。但那一天还没有到来，我们现在只能通过研究以人工智能的形式巧妙地到达我们工作的创新形式的创新形式来预见这样的前景。

<!-- English original
In my day job, we have several thousands of instances running, supporting a huge number of production sites. They are generating dozens of petabytes of data transferred from several data centers and the corresponding volume of logs and metrics. Although this can seem overwhelming at first, we are continually automating and trying to find ways in which the machines can do the job for us. Nevertheless, alerts exist, in some amount, that might get out of hand if left unchecked.
-->

在我的日常工作中，我们运行了数千个实例，支持大量的生产站点。他们正在从多个数据中心以及相应的日志和指标量中生成数十 PB 的数据。尽管一开始这看起来很不知所措，但我们一直在不断自动化，并试图找到机器可以为我们完成工作的方式。尽管如此，告警的数量在一定程度上可能会失控，如果不加以控制。

<!-- English original
Here is a list of some operational challenges that we would like to solve in order to improve the SRE function:
-->

以下是我们希望解决的一些操作挑战的列表，以改善 SRE 功能：

<!-- English original
- Automate noise reduction to filter out a specific stream
- Look for outliers with anomaly detection—for example, cluster malfunctions.
- Automate workflows around “situations,” not individual alerts.
- Automate ticket categorization based on patterns of behavior.
- Forecast short-term for service levels and long-term for capacity planning.
-->

- 自动降低噪声以滤除特定流
- 寻找具有异常检测的异常值——例如，集群故障。
- 自动化围绕“情况”而不是单个告警的工作流程。
- 根据行为模式自动执行工单分类。
- 短期预测服务水平和长期容量规划。

<!-- English original
In addition to these are other existing solutions—for example, for text analysis like spam filtering, sentiment analysis, and information extraction.
-->

除此之外，还有其他现有解决方案——例如，用于垃圾邮件过滤、情感分析和信息提取等文本分析。

<!-- English original
All of these will hopefully reduce toil and alerts for humans by letting the machine do its job.
-->

所有这些都将有望通过让机器完成工作来减少琐碎事务和人类告警。

<!-- English original
<a id="ref-awakening_of_applied_ai"></a>
-->

<a id="ref-awakening_of_applied_ai"></a>

<!-- English original
## The Awakening of Applied AI
-->

## 应用人工智能的觉醒

<!-- English original
<a id="ref-idm45637752080344"></a>As senior site reliability engineer at my organization, I tend to search for long-term solutions that make the machine do the work for us—the best path to reach durable automation.
-->

<a id="ref-idm45637752080344"></a>作为我组织的高级 SRE 工程师，我倾向于寻找使机器为我们完成工作的长期解决方案——这是实现持久自动化的最佳途径。

<!-- English original
This is the story of an investigation that is still ongoing. It has left me sometimes frustrated, there being so many complex software options (see [Figure 18-1](#ref-different_software_for_machine_learningdo)), apart from a lot of work and hours spent collecting server data, arranging it, and processing it. But on one of those tiring nights, after putting the kids to bed, I sat down and randomly picked up a movie from 1968 to watch. This single masterpiece, produced 50 years ago, had so much to do with this research that it inspired me with a few clear ideas about what we could do. <a id="ref-idm45637752064040"></a><a id="ref-idm45637752062552"></a>Kubrick’s <em>2001: A Space Odyssey</em> has an almost encrypted message that intelligence is the higher paradigm of evolution; it combines science, technology, philosophy, history, memory—much like AI combines them. The movie’s only problem was that it was too generous in foreseeing the future that would happen for the year 2001. It’s 2018 and we’re not quite there yet. The visionary for the movie was <a id="ref-idm45637752057544"></a>Arthur C. Clarke, who combined AI with a Fully Automated Service capable of forecasting system and hardware failures hours in advance. <a id="ref-idm45637752058568"></a>HAL 9000 is the dream (or the nightmare) of a self-sustained, self-regulated, and flawless machine that serves both the crew and the mission in order to achieve the objectives defined by humans. I strongly believe that we are now, in 2018, very close to <em>2001</em>’s incredible imagined achievements.
-->

这是一项仍在进行中的调查的故事。它让我有时感到沮丧，除了大量的工作和花费大量工作和时间用于收集服务器数据、安排和处理之外，还有很多复杂的软件选项（参见 [图 18-1](#ref-different_software_for_machine_learningdo)）。但在那些疲惫的夜晚，在让孩子们上床睡觉后，我坐下来随机拿起 1968 年的电影观看。这部 50 年前制作的杰作与这项研究有很大关系，以至于它激发了我对我们可以做什么的一些明确的想法。<a id="ref-idm45637752064040"></a><a id="ref-idm45637752062552"></a>Kubrick 的 <em>2001：太空奥德赛</em> 有一个几乎加密的信息，即智能是进化的更高范式；它结合了科学、技术、哲学、历史、记忆——就像人工智能结合了它们一样。这部电影的唯一问题是，它太慷慨地预见了 2001 年的未来。现在是 2018 年，我们还没有到那里。这部电影的远见者是 <a id="ref-idm45637752057544"></a>Arthur C. Clarke，他将 AI 与能够提前数小时预测系统和硬件故障的全自动服务相结合。<a id="ref-idm45637752058568"></a>HAL 9000 是一台自我维持、自我调节和完美无瑕的机器的梦想（或噩梦），它为船员和任务提供服务，以实现人类定义的目标。我坚信我们现在，在 2018 年，非常接近 <em>2001</em> 令人难以置信的想象成就。

<!-- English original
Data science and machine learning software have been available for some time now. The languages they use makes them more reachable by engineers to explore new ways to apply machine learning. In [Figure 18-1](#ref-different_software_for_machine_learningdo), we see Python and the R language being the clear winners in this field. Notably, Anaconda, TensorFlow, and scikit-learn all use Python for interfacing with the user. For the hands-on section later in this chapter, we use TensorFlow, Python, and some Keras.
-->

数据科学和机器学习软件已经上市一段时间了。他们使用的语言使工程师更容易接触到应用机器学习的新方法。在 [图 18-1](#ref-different_software_for_machine_learningdo) 中，我们看到 Python 和 R 语言是该领域的明显赢家。值得注意的是，Anaconda、TensorFlow 和 scikit-learn 都使用 Python 与用户进行接口。对于本章后面的动手部分，我们使用 TensorFlow、Python 和一些 Keras。

<!-- English original
<a id="ref-different_software_for_machine_learningdo"></a>
-->

<a id="ref-different_software_for_machine_learningdo"></a>

<!-- English original
![Different software for machine learning.](assets/ssre_1801.png)
-->

![不同的机器学习软件。](assets/ssre_1801.png)

<!-- English original
<em>Figure 18-1. Different software for machine learning (source: [<em>https://www.kdnuggets.com/2017/05/poll-analytics-data-science-machine-learning-software-leaders.html</em>](https://www.kdnuggets.com/2017/05/poll-analytics-data-science-machine-learning-software-leaders.html))</em>
-->

<em>图 18-1　不同的机器学习软件（来源：[<em>https://www.kdnuggets.com/2017/05/poll-analytics-data-science-machine-learning-software-leaders.html</em>](https://www.kdnuggets.com/2017/05/poll-analytics-data-science-machine-learning-software-leaders.html)）</em>

<!-- English original
<a id="ref-what_is_machine_learningquestion_mark"></a>
-->

<a id="ref-what_is_machine_learningquestion_mark"></a>

<!-- English original
## What Is Machine Learning?
-->

## 什么是机器学习？

<!-- English original
<a id="ref-ch18.html3"></a>Machine learning <a id="ref-idm45637752050264"></a>refers to the statistical methods used to create algorithms that <em>learn</em> to improve performance over time, with increased emphasis on using computers to statistically estimate complicated functions and proving confidence intervals around these functions. These methods use two central approaches to statistics: <a id="ref-idm45637752046232"></a><a id="ref-idm45637752044616"></a><em>frequentist estimators</em> and <em>Bayesian inference</em>. The AI market is projected to swell to &#36;3 trillion by 2024, and machine learning, which is a part of AI, is the biggest chunk of this growth.
-->

<a id="ref-ch18.html3"></a>机器学习<a id="ref-idm45637752050264"></a>是指用于创建算法<em>学习</em>以提高性能的统计方法，同时越来越强调使用计算机来统计估计复杂的函数，并证明这些函数周围的置信区间。这些方法使用两种主要的统计方法：<a id="ref-idm45637752046232"></a><a id="ref-idm45637752044616"></a><em>频繁估计者</em>和<em>贝叶斯推理</em>。到 2024 年，人工智能市场预计将增长到&#36;3万亿，而作为人工智能一部分的机器学习是这一增长的最大部分。

<!-- English original
Every time you use Google Search to find something, every time Facebook recognizes your friend’s face, every time your computer marks something as spam—those are all examples of machine learning. <a id="ref-idm45637752040536"></a>Machine learning works by using <em>intelligent agents</em>.<sup><a id="ref-ch18fn2-marker"></a>[2](#ref-ch18fn2)</sup> An agent is an AI concept; it is anything that can be viewed as perceiving its environment through data or sensors and acting upon that environment through data or sensors and acting upon that environment, toward achieving goals, by actuators and displaying, sending, or writing data.
-->

每次您使用 Google 搜索来查找某些内容时，每次 Facebook 识别您朋友的脸时，每次您的计算机将某些内容标记为垃圾邮件时，这些都是机器学习的示例。<a id="ref-idm45637752040536"></a>机器学习通过使用<em>智能代理</em>.<sup><a id="ref-ch18fn2-marker"></a>[2](#ref-ch18fn2)</sup> 代理是一个人工智能概念；它可以被视为通过数据或传感器感知其环境，并通过数据或传感器作用于该环境，并作用于该环境，通过执行器和显示、发送或写入数据来实现目标。

<!-- English original
We can divide most machine learning algorithms into three broad categories: <em>supervised</em> learning, <em>unsupervised</em> learning, and <em>reinforcement</em> learning. [Figure 18-2](#ref-machine_learning_categories) illustrates these categories.
-->

我们可以将大多数机器学习算法分为三大类：<em>有监督</em>学习，<em>无监督</em>学习和<em>强化</em>学习。[图 18-2](#ref-machine_learning_categories) 说明了这些类别。

<!-- English original
<a id="ref-machine_learning_categories"></a>
-->

<a id="ref-machine_learning_categories"></a>

<!-- English original
![Machine learning categories.](assets/ssre_1802.png)
-->

![机器学习类别。](assets/ssre_1802.png)

<!-- English original
<em>Figure 18-2. Machine learning categories</em>
-->

<em>图 18-2　机器学习类别</em>

<!-- English original
<a id="ref-what_do_we_mean_by_learningquestion_mark"></a>
-->

<a id="ref-what_do_we_mean_by_learningquestion_mark"></a>

<!-- English original
### What Do We Mean by Learning?
-->

### 我们所说的学习是什么意思？

<!-- English original
<a id="ref-idm45637752031320"></a>Let’s look at a modern definition of learning in terms of the machine:
-->

<a id="ref-idm45637752031320"></a>让我们看一下机器学习的现代定义：

<!-- English original
> <a id="ref-idm45637752029080"></a>A computer program is said to learn from experience E with respect to some class of tasks T and performance measure P, if its performance at tasks in T, as measured by P, improves with experience E.
>
> Tom Mitchell<sup><a id="ref-ch18fn3-marker"></a>[3](#ref-ch18fn3)</sup>
-->

> <a id="ref-idm45637752029080"></a>据说计算机程序可以从经验 E 中学习某些类别的任务 T 和性能测量 P，如果它在 T 任务中的表现（由 P 测量）随着经验 e 的提高而提高。
>
> Tom Mitchell<sup><a id="ref-ch18fn3-marker"></a>[3](#ref-ch18fn3)</sup>

<!-- English original
Let’s give a clear example for learning to play checkers:
-->

让我们给出一个学习玩跳棋的清晰例子：

<!-- English original
- <strong>E</strong> = the experience of playing many games of checkers
- <strong>T</strong> = the task of playing checkers.
- <strong>P</strong> = the probability that the program will win the next game
-->

- <strong>E</strong> = 玩许多跳棋游戏的体验
- <strong>T</strong> = 玩跳棋的任务。
- <strong>P</strong> = 程序赢得下一场比赛的概率

<!-- English original
We can solve many kinds of tasks within the three main types of learning:
-->

我们可以在三种主要类型的学习中解决多种任务：

<!-- English original
In <em>supervised learning</em>, the agent receives some examples of input to output and learns a function that maps from input to output. Here are some of supervised learning’s common tasks:
-->

在<em>有监督学习</em>中，代理接收到输出输入的一些示例，并学习了一个从输入到输出的映射函数。以下是一些监督学习的常见任务：

<!-- English original
**Classification**
-->

**分类**

<!-- English original
In this type of task, the computer program is asked to specify to which of <em>k</em> categories some input belongs. Example: find if the input server data belongs to either “Healthy,” “Unhealthy,” or some other class.
-->

在这种类型的任务中，计算机程序被要求指定某些输入所属的 <em>K</em> 类别中的哪一个。示例：查找输入服务器数据是否属于“健康”、“不健康”或其他类。

<!-- English original
**Classification with missing inputs**
-->

**缺少输入的分类**

<!-- English original
When some of the inputs might be missing, rather than providing a single classification function, the learning algorithm must learn a set of functions.
-->

当某些输入可能丢失，而不是提供单一的分类函数时，学习算法必须学习一组函数。

<!-- English original
**Regression**
-->

**海退**

<!-- English original
A regression task is a kind of machine learning problem that tries to predict a continuous (typically, floating-point) value for an input based on previous information. Example: predict storage usage given a set of features of a server dataset.
-->

回归任务是一种机器学习问题，它试图根据先前的信息预测输入的连续（通常是浮点）值。示例：给定服务器数据集的一组要素的预测存储使用情况。

<!-- English original
In <em>unsupervised learning</em>, the agent learns patterns in the input, despite the fact that no concrete feedback is given. Following is the most common task:
-->

在<em>无监督学习</em>中，尽管没有给出具体的反馈，但代理会在输入中学习模式。以下是最常见的任务：

<!-- English original
**Clustering**
-->

**聚类**

<!-- English original
Clusters of useful input examples are detected. For example, a machine might gradually develop a concept of “good site traffic” and “bad site traffic” without ever having a human teaching intervention.
-->

检测到有用的输入示例的集群。例如，一台机器可能会逐渐发展出“良好的站点流量”和“不良的站点流量”的概念，而无需进行人工教学干预。

<!-- English original
In <em>reinforcement learning</em>, the agent learns by using rewards (reinforcements). For example, it can be penalized for not spotting a security occurrence in a traffic stream or awarded points for every correct finding. The agent will then do better over time.
-->

在<em>强化学习</em>中，代理通过使用奖励（强化）进行学习。例如，它可能会因在流量流中没有发现安全事件或为每个正确发现获得积分而受到处罚。随着时间的推移，代理会做得更好。

<!-- English original
Of course, other tasks and types of tasks are possible, like anomaly detection, and there are still many being discovered as of this writing. The types of tasks we list here are intended only as examples of machine learning basics; keep in mind that AI has a larger scope than machine learning.
-->

当然，其他任务和任务类型也是可能的，比如异常检测，在撰写本文时仍有许多任务正在被发现。我们在这里列出的任务类型仅作为机器学习基础的示例；请记住，AI 的范围比机器学习更大。

<!-- English original
<a id="ref-from_chess_to_go_how_deep_can_we_diveques"></a>
-->

<a id="ref-from_chess_to_go_how_deep_can_we_diveques"></a>

<!-- English original
### From Chess to Go: How Deep Can We Dive?
-->

### 从国际象棋到围棋：我们可以潜多深？

<!-- English original
<a id="ref-ch18.html4"></a>Historically, the reason why AI gained traction in the first place and made huge progress in dedicated computation power has been due to search algorithms and their use in games. Although solving problems using search algorithms tends to be slower, code also needs to be implemented that, most of the time, demands a lot of memory with huge [time complexity](https://en.wikipedia.org/wiki/Time_complexity). This includes not only the MiniMax algorithm, shown in [Figure 18-3](#ref-solving_problems_by_searching_several_lev) solving a simple tic-tac-toe puzzle, but also other search algorithms like <em>Breadth-First Traversal</em>, <em>Depth-First</em> search, <em>A\*</em> search, and many more, which are used in modern games. You can find more information on these in the books referenced in [“Further Reading”](#ref-further_reading-id00007).
-->

<a id="ref-ch18.html4"></a>从历史上看，人工智能之所以首先获得关注并在专用计算能力方面取得了巨大进展，是由于搜索算法及其在游戏中的应用。尽管使用搜索算法解决问题往往较慢，但代码也需要实现，大多数时候，需要大量的内存[时间复杂度](https://en.wikipedia.org/wiki/Time_complexity)。这不仅包括最小最大算法，如所示[图 18-3](#ref-solving_problems_by_searching_several_lev)解决一个简单的 tic-tac-toe 谜题，以及其他搜索算法，如<em>广度优先遍历</em>, <em>深度优先</em>搜索，<em>\\*</em>搜索等，用于现代游戏。您可以在参考的书中找到有关这些的更多信息[“进一步阅读”](#ref-further_reading-id00007).

<!-- English original
<a id="ref-solving_problems_by_searching_several_lev"></a>
-->

<a id="ref-solving_problems_by_searching_several_lev"></a>

<!-- English original
![Solving problems by searching several levels of possibilities.](assets/ssre_1803.png)
-->

![通过搜索多个级别的可能性来解决问题。](assets/ssre_1803.png)

<!-- English original
<em>Figure 18-3. Solving problems by searching several levels of possibilities</em>
-->

<em>图 18-3　通过搜索多个级别的可能性来解决问题</em>

<!-- English original
To explain better the impact of games on AI development over the years, I would like to tell you a short story about two specific human–machine games. In 1997, in the second of two six-game chess matches, <a id="ref-idm45637752000040"></a><a id="ref-idm45637752000600"></a>Garry Kasparov, the world chess champion, lost a chess game to Deep Blue, a machine from IBM. This outcome got everyone thinking that machines like Deep Blue would solve very important problems.
-->

为了更好地解释这些年来游戏对人工智能开发的影响，我想告诉你一个关于两个特定人机游戏的短篇小说。1997 年，在两场六场棋盘比赛中的第二场，<a id="ref-idm45637752000040"></a><a id="ref-idm45637752000600"></a>世界象棋冠军 Garry Kasparov 在国际象棋比赛中输给了深蓝的一台机器。这个结果让每个人都认为像深蓝色这样的机器可以解决非常重要的问题。

<!-- English original
In 2015, nearly 20 years later, the <a id="ref-idm45637751998248"></a><a id="ref-idm45637751996248"></a><a id="ref-idm45637751995176"></a>ancient Chinese game Go, which has many more possible moves than chess, was won by DeepMind,<sup><a id="ref-ch18fn4-marker"></a>[4](#ref-ch18fn4)</sup> using a program called AlphaGo, via the application of <a id="ref-idm45637751993256"></a><em>deep reinforcement learning</em>, which is a much different approach than using search algorithms. [Table 18-1](#ref-machine-methodologies) compares the two machines and their methodologies.
-->

近 20 年后的 2015 年，<a id="ref-idm45637751998248"></a><a id="ref-idm45637751996248"></a><a id="ref-idm45637751995176"></a>中国古代的游戏，比国际象棋有很多可能的动作，由 DeepMind 赢得，<sup><a id="ref-ch18fn4-marker"></a>[4](#ref-ch18fn4)</sup>使用一个名为 AlphaGo 的程序，通过<a id="ref-idm45637751993256"></a><em>深度强化学习</em>，这是一种与使用搜索算法大不相同的方法。[表 18-1](#ref-machine-methodologies)比较这两台机器及其方法。

<!-- English original
<table id="ref-machine-methodologies">
<caption><span>Table 18-1. </span>The two machines and their methodologies</caption>
<thead>
<tr>
<th><strong>Deep Blue; Chess; May 1997</strong></th>
<th><strong>DeepMind; AlphaGo; October 2015</strong></th>
</tr>
</thead>
<tbody>
<tr>
<td><ul>
<li><p>Brute force</p></li>
<li><p>Search Algorithm</p></li>
<li><p>Developer: <strong>IBM</strong></p></li>
<li><p>Adversary: Garry Kasparov</p></li>
</ul></td>
<td><ul>
<li><p>Deep learning</p></li>
<li><p>Machine learning</p></li>
<li><p>Developer: <strong>Google</strong></p></li>
<li><p>Adversary: Fan Hui</p></li>
</ul></td>
</tr>
</tbody>
</table>
-->

<table id="ref-machine-methodologies">
<caption><span>表 18-1　</span>两台机器及其方法</caption>
<thead>
<tr>
<th><strong>深蓝色；国际象棋；1997 年 5 月</strong></th>
<th><strong>深思；阿尔法戈；2015 年 10 月</strong></th>
</tr>
</thead>
<tbody>
<tr>
<td><ul>
<li><p>蛮力</p></li>
<li><p>搜索算法</p></li>
<li><p>开发人员：<strong>IBM</strong></p></li>
<li><p>对手：Garry Kasparov</p></li>
</ul></td>
<td><ul>
<li><p>深度学习</p></li>
<li><p>机器学习</p></li>
<li><p>开发人员：<strong>Google</strong></p></li>
<li><p>对手：范慧</p></li>
</ul></td>
</tr>
</tbody>
</table>

<!-- English original
<a id="ref-idm45637751978104"></a>But the first game that gripped the world’s attention in AI was checkers, with the pioneer Arthur Samuel, who coined the term “machine learning” back in 1959. This first game used alpha–beta pruning. Since then, AI has been alternating between being the key to our civilization’s future and tossed on to technology’s trash heap.
-->

<a id="ref-idm45637751978104"></a>但在人工智能中吸引世界注意力的第一款游戏是 Checkers，先驱 Arthur Samuel 早在 1959 年就创造了“机器学习”一词。这第一款游戏使用了 Alpha-beta 修剪。从那时起，人工智能一直在成为我们文明未来的关键和被抛入技术的垃圾堆之间。

<!-- English original
Today it’s absolutely unfair to say “human versus machine” in any of these and other games given that the machines are in a clear position of strength. Over the past few years, we’ve seen AI exploding, mostly due to Graphics Processing Units (GPUs) making parallel processing faster and cheaper as well as a flood of data of every stripe: images, text, transactions, logs—you name it.<a id="ref-idm45637751969096"></a>
-->

今天，在这些和其他游戏中说“人与机器”是绝对不公平的，因为这些机器处于明显的实力位置。在过去的几年里，我们看到人工智能爆炸，主要是由于图形处理单元（GPU）使并行处理更快、更便宜，以及各种条带的大量数据：图像、文本、交易、日志——你可以说它。<a id="ref-idm45637751969096"></a>

<!-- English original
<a id="ref-why_nowquestion_mark_what_changed_for_usq"></a>
-->

<a id="ref-why_nowquestion_mark_what_changed_for_usq"></a>

<!-- English original
### Why Now? What Changed for Us?
-->

### 为什么现在？是什么改变了我们？

<!-- English original
<a id="ref-idm45637751975640"></a>In the SRE world, deployments are getting faster and faster, and we (humans) can react only so fast. We need to automate more and get decisions right. And we need smarter monitoring.
-->

<a id="ref-idm45637751975640"></a>在 SRE 世界中，部署越来越快，我们（人类）的反应速度只有如此之快。我们需要自动化更多并做出正确的决定。我们需要更智能的监控。

<!-- English original
The rise of AI is happening now because we have enough data<sup><a id="ref-ch18fn5-marker"></a>[5](#ref-ch18fn5)</sup> from all of the big data initiatives out there and cheap GPUs<sup><a id="ref-ch18fn6-marker"></a>[6](#ref-ch18fn6)</sup> for machine learning algorithms to churn on.
-->

人工智能的兴起正在发生，因为我们从所有大数据计划中获得了足够的数据<sup><a id="ref-ch18fn5-marker"></a>[5](#ref-ch18fn5)</sup>，以及用于机器学习算法的廉价 GPU<sup><a id="ref-ch18fn6-marker"></a>[6](#ref-ch18fn6)</sup>。

<!-- English original
In addition, what’s surprising about deep learning is how simple it is. Last decade, no one suspected that we would achieve these incredible results with respect to machine perception problems. Now, it turns out that all you need is <em>sufficiently large</em> parametric models trained with gradient descent on <em>sufficiently many</em> examples.
-->

此外，深度学习令人惊讶的是它有多简单。过去十年，没有人怀疑我们会在机器感知问题方面取得这些令人难以置信的结果。现在，事实证明，您需要的只是 <em>足够大的</em> 参数模型，在 <em>上使用梯度下降训练的参数模型足够多</em> 示例。

<!-- English original
> It’s not complicated, it’s just a lot of it.
>
> Richard Feynman, in the 1972 interview, Take the World from a Different Point of View
-->

> 它并不复杂，只是很多。
>
> Richard Feynman在 1972 年的采访中，从不同的角度看世界

<!-- English original
So that gives us a fairly good idea of why we now can do deep learning in such a reachable way and who to blame for the whole thing—gamers and games.
-->

因此，这让我们对为什么我们现在可以以如此可达的方式进行深度学习以及为整个事情负责的人——游戏玩家和游戏负责。

<!-- English original
Next, we’ll explore three different machine learning techniques: <em>decision trees</em>, <em>neural networks</em>, and <em>long short-term memory</em> networks.
-->

接下来，我们将探讨三种不同的机器学习技术：<em>决策树</em>、<em>神经网络</em>和<em>长短期记忆</em>网络。

<!-- English original
**<a id="ref-idm45637751960920"></a>Decision trees**
-->

**<a id="ref-idm45637751960920"></a>决策树**

<!-- English original
Decision support tools that use a tree-like graph or model of decisions and their possible consequences, including chance–event outcomes, resource costs, and utility.
-->

使用类似树形图或决策模型及其可能后果的决策支持工具，包括机会事件结果、资源成本和效用。

<!-- English original
**<a id="ref-idm45637751959144"></a>Long short-term memory (LSTM) networks**
-->

**<a id="ref-idm45637751959144"></a>长短期记忆 (LSTM) 网络**

<!-- English original
Well suited to learn from experience to classify, process, and predict time series given time lags of unknown size and bound between important events.
-->

非常适合从经验中学习，以给定时间序列的分类、处理和预测时间序列，并在重要事件之间存在未知大小和界限。

<!-- English original
**Neural networks**
-->

**神经网络**

<!-- English original
A bit complicated to begin with, so let’s take a moment to dive into them separately.<a id="ref-idm45637751954344"></a>
-->

一开始有点复杂，所以让我们花点时间分别深入研究它们。<a id="ref-idm45637751954344"></a>

<!-- English original
<a id="ref-what_are_neural_networksquestion_mark"></a>
-->

<a id="ref-what_are_neural_networksquestion_mark"></a>

<!-- English original
## What Are Neural Networks?
-->

## 什么是神经网络？

<!-- English original
<a id="ref-ch18.html5"></a><a id="ref-ch18.html6"></a>In this section, we try to answer this question by briefly walking you through the basics of neural networks, deep learning techniques, and how to apply them to real data problems.
-->

<a id="ref-ch18.html5"></a><a id="ref-ch18.html6"></a>在本节中，我们尝试通过简要介绍神经网络、深度学习技术以及如何将它们应用于实际数据问题来回答这个问题。

<!-- English original
<a id="ref-neurons_and_neural_networks"></a>
-->

<a id="ref-neurons_and_neural_networks"></a>

<!-- English original
### Neurons and Neural Networks
-->

### 神经元和神经网络

<!-- English original
<a id="ref-idm45637751948104"></a>Unfortunately, it’s not possible for us to jump right into some deep learning magic Python for SRE without first talking a bit about neural networks to get a basis for our code.<strong></strong>
-->

<a id="ref-idm45637751948104"></a>不幸的是，我们不可能在没有首先讨论神经网络的情况下直接跳入一些深度学习魔术 Python for SRE 来为我们的代码提供基础。<strong></strong>

<!-- English original
A neural network is composed of <em>artificial neurons</em>. An artificial neuron is just a mathematical function conceived as a model of the biological neuron. It receives one or more inputs, and sums them to produce an output. The activation function usually has a sigmoid, or step function, shape, but can also take the form of other functions. [Figure 18-4](#ref-biological_neuron_and_an_artificial_neuro) demonstrates this relation.
-->

神经网络由<em>人工神经元组成</em>。人工神经元只是一个被构想为生物神经元模型的数学函数。它接收一个或多个输入，并将它们相加以产生输出。激活函数通常具有 sigmoid 或阶跃函数形状，但也可以采用其他函数的形式。[图 18-4](#ref-biological_neuron_and_an_artificial_neuro) 证明了这种关系。

<!-- English original
<a id="ref-biological_neuron_and_an_artificial_neuro"></a>
-->

<a id="ref-biological_neuron_and_an_artificial_neuro"></a>

<!-- English original
![A biological neuron and an artificial neuron](assets/ssre_1804.png)
-->

![生物神经元和人工神经元](assets/ssre_1804.png)

<!-- English original
<em>Figure 18-4. A biological neuron and an artificial neuron.</em>
-->

<em>图 18-4　生物神经元和人工神经元。</em>

<!-- English original
We can achieve the artificial neuron by using a simple Python function that in turn will be grouped in layers, thus creating the neural network. We directly interact with some of these layers, like the input and output layers, while some are hidden layers, as shown in [Figure 18-5](#ref-example_of_a_neural_network_with_two_hidd).
-->

我们可以通过使用简单的 Python 函数来实现人工神经元，该函数将分层分层，从而创建神经网络。我们直接与其中一些层（如输入和输出层）交互，而有些是隐藏层，如[图 18-5](#ref-example_of_a_neural_network_with_two_hidd) 所示。

<!-- English original
<a id="ref-example_of_a_neural_network_with_two_hidd"></a>
-->

<a id="ref-example_of_a_neural_network_with_two_hidd"></a>

<!-- English original
![An example of a neural network with two hidden layers.](assets/ssre_1805.png)
-->

![具有两个隐藏层的神经网络的示例。](assets/ssre_1805.png)

<!-- English original
<em>Figure 18-5. An example of a neural network with two hidden layers</em>
-->

<em>图 18-5　具有两个隐藏层的神经网络示例</em>

<!-- English original
<a id="ref-how_and_when_should_we_apply_neural_netwo"></a>
-->

<a id="ref-how_and_when_should_we_apply_neural_netwo"></a>

<!-- English original
### How and When Should We Apply Neural Networks?
-->

### 我们应该如何以及何时应用神经网络？

<!-- English original
<a id="ref-idm45637751935976"></a>The following checklist will help you get started with using a neural network to perform machine learning tasks on your data:
-->

<a id="ref-idm45637751935976"></a>以下清单将帮助您开始使用神经网络对您的数据执行机器学习任务：

<!-- English original
1. See whether a traditional algorithm will work before applying a neural network.
2. Check whether a neural network can solve the problem.
3. Choose a library or language for that neural network architecture.
4. Format and batch the data so that is consumable.
5. Augment the data to increase the sample size for better training.
6. Feed batches to the neural network.
7. Validate during training and improve by using test data.
8. Test your model and save it for future use.
-->

1. 在应用神经网络之前，查看传统算法是否可以工作。
2. 检查神经网络是否可以解决问题。
3. 为该神经网络架构选择库或语言。
4. 格式化和批处理数据，以便可消耗。
5. 增加数据以增加样本量以进行更好的培训。
6. 将批次馈送到神经网络。
7. 在训练期间进行验证，并使用测试数据进行改进。
8. 测试您的模型并保存以备将来使用。

<!-- English original
After we decide that we are indeed using a neural network or another machine learning model, we need to get the raw data, which will be unstructured most of the time. Cleaning and structuring that data will be the biggest chunk of the process, while building the model, testing, and predicting will be the last part of the process.
-->

在我们决定使用神经网络或其他机器学习模型之后，我们需要获取原始数据，大部分时间都是非结构化的。清理和构建数据将是该过程的最大部分，而构建模型、测试和预测将是该过程的最后一部分。

<!-- English original
Keep in mind that neural networks require clear and informative data (and mostly big data) with which to train. The more training you can provide, the better your model will operate. And you need to have an appropriate type of neural network to solve the problem. Each problem has its own demands. So, the data defines the way you approach the problem. For instance, if the problem is of sequence generation, <a id="ref-idm45637751921880"></a><em>recurrent neural networks</em> are more suitable. But if it is an image-related problem, you would probably be better off using <a id="ref-idm45637751926040"></a><em>convolutional neural networks</em>. Last but not least, running a deep neural network model can have substantial hardware requirements. Neural networks go way back, but they are more accepted now because computational resources are better, cheaper, and more powerful. If you want to solve a real-life problem with neural networks, be ready to spend some money on computational power!
-->

请记住，神经网络需要清晰且信息丰富的数据（主要是大数据）来进行训练。您可以提供的培训越多，您的模型的运作就越好。你需要有一个合适的神经网络类型来解决这个问题。每个问题都有自己的要求。因此，数据定义了您处理问题的方式。例如，如果问题是序列生成，<a id="ref-idm45637751921880"></a><em>递归神经网络</em>更适合。但如果是与图像相关的问题，您可能最好使用 <a id="ref-idm45637751926040"></a><em>卷积神经网络</em>。最后但并非最不重要的一点是，运行深度神经网络模型可能有大量的硬件要求。神经网络可以追溯到很久以前，但它们现在更容易被接受，因为计算资源更好、更便宜、更强大。如果您想用神经网络解决现实生活中的问题，请准备好在计算能力上花一些钱！

<!-- English original
In the end, you can even decide that the best thing for your problem is to apply simple statistics or even common engineering data structure and algorithms. So, don’t rush applying machine learning; first carefully analyze the problem and the data.
-->

最后，您甚至可以决定最适合您的问题的是应用简单的统计数据，甚至是常见的工程数据结构和算法。所以，不要急于应用机器学习；首先仔细分析问题和数据。

<!-- English original
<a id="ref-what_kinds_of_data_can_we_usequestion_mar"></a>
-->

<a id="ref-what_kinds_of_data_can_we_usequestion_mar"></a>

<!-- English original
### What Kinds of Data Can We Use?
-->

### 我们可以使用哪些类型的数据？

<!-- English original
<a id="ref-idm45637751918664"></a>There are plenty of datasets out there that we can use. Some are more in line with what we normally have handy in our SRE dashboards; other sets are more generic or come from the most unexpected sources. Take your time to think about what you have, what you need to assemble, and how much you have of it. Don’t forget that the more data you have, the better results you can achieve. Here are the most common sources:
-->

<a id="ref-idm45637751918664"></a>有很多我们可以使用的数据集。有些更符合我们通常在 SRE 仪表板中的便利；其他集更通用或来自最意想不到的来源。花点时间想想你有什么，你需要组装什么，你有多少。不要忘记，您拥有的数据越多，您可以获得的结果就越好。以下是最常见的来源：

<!-- English original
**Machine data**
-->

**机器数据**

<!-- English original
Includes log messages created by applications, trap events created by infrastructure, and alerts generated by tools.
-->

包括应用程序创建的日志消息、基础设施创建的陷阱事件以及工具生成的告警。

<!-- English original
**Traffic data**
-->

**交通数据**

<!-- English original
Network communications between different systems.
-->

不同系统之间的网络通信。

<!-- English original
**Agent data**
-->

**代理数据**

<!-- English original
From byte-code instrumentation and call-stack sampling. Code diagnostic tools often generate this data and are commonly used by development and QA teams.
-->

从字节码检测和调用堆栈采样。代码诊断工具通常会生成这些数据，并且通常由开发和 QA 团队使用。

<!-- English original
**Synthetic data**
-->

**合成数据**

<!-- English original
From synthetic transactions and service checks.
-->

从合成交易和服务检查。

<!-- English original
**Human sentiment data**
-->

**人类情绪数据**

<!-- English original
The electronic coding of human communications, often in the form of service-desk tickets and social media messages, capturing perceptions and sentiment.
-->

人类通信的电子编码，通常以服务台票和社交媒体信息的形式，捕捉感知和情绪。

<!-- English original
<a id="ref-practical_machine_learning"></a>
-->

<a id="ref-practical_machine_learning"></a>

<!-- English original
## Practical Machine Learning
-->

## 实用的机器学习

<!-- English original
In this section, we use some tools and dive into some practical examples that we can apply to SRE.
-->

在本节中，我们使用一些工具并深入了解我们可以应用于 SRE 的一些实际示例。

<!-- English original
<a id="ref-popular_libraries_for_neural_networks"></a>
-->

<a id="ref-popular_libraries_for_neural_networks"></a>

<!-- English original
### Popular Libraries for Neural Networks
-->

### 用于神经网络的热门库

<!-- English original
<a id="ref-idm45637751914344"></a>Machine learning libraries’ popularity, shown in [Figure 18-6](#ref-recent_github_popularity_metrics_left_par), has been changing over time.
-->

<a id="ref-idm45637751914344"></a>机器学习库的受欢迎程度，如图所示[图 18-6](#ref-recent_github_popularity_metrics_left_par)，随着时间的推移一直在变化。

<!-- English original
<a id="ref-recent_github_popularity_metrics_left_par"></a>
-->

<a id="ref-recent_github_popularity_metrics_left_par"></a>

<!-- English original
![Recent GitHub popularity metrics (forks) of machine learning libraries.](assets/ssre_1806.png)
-->

![机器学习库的最新 GitHub 流行度指标（分叉）。](assets/ssre_1806.png)

<!-- English original
<em>Figure 18-6. Recent GitHub popularity metrics (forks) of machine learning libraries</em>
-->

<em>图 18-6　机器学习库的最新 GitHub 流行度指标（分叉）</em>

<!-- English original
Popular libraries include the following:
-->

热门库包括以下内容：

<!-- English original
- [TensorFlow](https://www.tensorflow.org)
- [Keras](https://keras.io)
- [Caffe](http://caffe.berkeleyvision.org)
- [SkLearn](http://scikit-learn.org)
- [Theano](http://www.deeplearning.net/software/theano)
- [Torch](http://torch.ch)
-->

- [张量流](https://www.tensorflow.org)
- [克拉斯](https://keras.io)
- [咖啡](http://caffe.berkeleyvision.org)
- [学习](http://scikit-learn.org)
- [泰诺](http://www.deeplearning.net/software/theano)
- [火炬](http://torch.ch)

<!-- English original
Over the course of this investigation we worked with all of these, but in this chapter, I focus mostly on Keras and TensorFlow.<a id="ref-idm45637751904088"></a><a id="ref-idm45637751894936"></a>
-->

在本次调查过程中，我们使用了所有这些，但在本章中，我主要关注 Keras 和 TensorFlow。<a id="ref-idm45637751904088"></a><a id="ref-idm45637751894936"></a>

<!-- English original
<a id="ref-practical_machine_learning_examples"></a>
-->

<a id="ref-practical_machine_learning_examples"></a>

<!-- English original
### Practical Machine Learning Examples
-->

### 实用的机器学习示例

<!-- English original
<a id="ref-ch18.html7"></a>OK, so now let’s play with some basic machine learning SRE-oriented exercises so that you get a sense of how easy it is to get started.
-->

<a id="ref-ch18.html7"></a>好的，现在让我们玩一些基本的机器学习 SRE 导向练习，让您了解开始的难易程度。

<!-- English original
<a id="ref-installing_pythoncomma_ipythoncomma_and_j"></a>
-->

<a id="ref-installing_pythoncomma_ipythoncomma_and_j"></a>

<!-- English original
#### Installing Python, IPython, and Jupyter Notebook
-->

#### 安装 Python、IPython 和 Jupyter Notebook

<!-- English original
<a id="ref-idm45637751887768"></a><a id="ref-idm45637751887112"></a><a id="ref-idm45637751886088"></a><a id="ref-idm45637751884712"></a>For this practical guide, you need to install Python from [python.org](https://www.python.org/), and then run the `pip` command, as demonstrated here (Pip is already installed on Python version 2.7.9 and above or version 3.4 and above):
-->

<a id="ref-idm45637751887768"></a><a id="ref-idm45637751887112"></a><a id="ref-idm45637751886088"></a><a id="ref-idm45637751884712"></a>对于本实用指南，您需要从 [python.org](https://www.python.org/) 安装 Python，然后运行 `pip` 命令，如下所示（pip 已经安装在 Python 2.7.9 和更高版本或 3.4 及以上版本上）：

<!-- English original
~~~
pip install --upgrade pip
~~~
-->

~~~
pip install --upgrade pip
~~~

<!-- English original
I also advise that you use IPython and Jupyter Notebooks in order to have your work saved in files as you proceed with testing:
-->

我还建议您在进行测试时使用 ipython 和 jupyter 笔记本将您的工作保存在文件中：

<!-- English original
~~~
pip install jupyter
   jupyter notebook
~~~
-->

~~~
pip install jupyter
   jupyter notebook
~~~

<!-- English original
Now check your installation by creating a new notebook on the browser page that will open at [<em>http://localhost:8888</em>](http://localhost:8888), as illustrated in [Figure 18-7](#ref-creating_a_new_notebook). [Figure 18-8](#ref-jupyter_notebook_solving_the_fibonacci_se) shows a Jupyter notebook solving the Fibonacci sequence.
-->

现在，通过在浏览器页面上创建一个新笔记本来检查您的安装，该笔记本将在 [<em>http://localhost:8888</em>](http://localhost:8888) 打开，如 [图 18-7](#ref-creating_a_new_notebook) 所示。[图 18-8](#ref-jupyter_notebook_solving_the_fibonacci_se) 显示了一个 Jupyter 笔记本来解决斐波那契数列。

<!-- English original
<a id="ref-creating_a_new_notebook"></a>
-->

<a id="ref-creating_a_new_notebook"></a>

<!-- English original
![Creating a new notebook.](assets/ssre_1807.png)
-->

![创建一个新的笔记本。](assets/ssre_1807.png)

<!-- English original
<em>Figure 18-7. Creating a new notebook</em>
-->

<em>图 18-7　创建新笔记本</em>

<!-- English original
<a id="ref-jupyter_notebook_solving_the_fibonacci_se"></a>
-->

<a id="ref-jupyter_notebook_solving_the_fibonacci_se"></a>

<!-- English original
![The Jupyter notebook solving the Fibonacci Sequence.](assets/ssre_1808.png)
-->

![求解斐波那契数列的 Jupyter 笔记本。](assets/ssre_1808.png)

<!-- English original
<em>Figure 18-8. The Jupyter notebook solving the Fibonacci sequence</em>
-->

<em>图 18-8　求解斐波那契数列的 Jupyter 笔记本</em>

<!-- English original
<a id="ref-decision_trees"></a>
-->

<a id="ref-decision_trees"></a>

<!-- English original
#### Decision trees
-->

#### 决策树

<!-- English original
<a id="ref-ch18.html8"></a><a id="ref-ch18.html9"></a>To give concrete examples, let’s now look at some demonstrations. The first one uses a simple <em>decision tree</em> to determine whether a server is healthy or not, based on our sample data against the current CPU, RAM, and storage percent usage over the past six hours. These algorithms have always influenced a wide area of machine learning and are used both in classification and regression. In this kind of analysis, we can use a decision tree to visually and explicitly represent decisions and decision making. The model follows the branching structure of a tree as it makes decisions and is frequently used in data mining in order to reach a particular goal.
-->

<a id="ref-ch18.html8"></a><a id="ref-ch18.html9"></a>给出具体的例子，现在让我们看一些演示。第一个使用简单的 <em>决策树</em> 来根据我们在过去六小时内当前 CPU、RAM 和存储百分比使用情况的示例数据来确定服务器是否健康。这些算法一直影响着广泛的机器学习领域，并用于分类和回归。在这种分析中，我们可以使用决策树来直观和明确地表示决策和决策。该模型在做出决策时遵循树的分支结构，并且经常用于数据挖掘以实现特定目标。

<!-- English original
First, you need to install NumPy, SciPy, and scikit-learn from the command line:
-->

首先，您需要从命令行安装 numpy、scipy 和 scikit-learn：

<!-- English original
~~~
pip install numpy scipy scikit-learn graphviz
~~~
-->

~~~
pip install numpy scipy scikit-learn graphviz
~~~

<!-- English original
Running the following Python code in the notebook, we will train a decision tree:
-->

在笔记本中运行以下 Python 代码，我们将训练一个决策树：

<!-- English original
~~~
from sklearn import tree
import graphviz

# training data:
# Status,CPU,RAM,STORAGE
data = [
 ['healthy',45, 32, 65],
 ['unhealthy', 87, 67, 100],
 ['unhealthy', 100, 1, 1],
 ['unhealthy', 76, 70, 90],
 ['unhealthy', 1, 1, 100],
 ['unhealthy', 31, 100, 50],
 ['healthy', 12, 65, 39],
 ['healthy', 20, 10, 46],
 ['unhealthy', 100, 50, 50],
 ['healthy', 34, 70, 37],
 ['healthy', 1, 50, 50],
 ['unhealthy', 50, 50, 100],
 ['healthy', 50, 1, 50],
 ['unhealthy', 1, 100, 1],
 ['healthy', 50, 50, 1],
 ['healthy', 53, 53, 80],
]

metrics = [row[1:] for row in data]
states = [row[0] for row in data]
~~~
-->

~~~
from sklearn import tree
import graphviz

# training data:
# Status,CPU,RAM,STORAGE
data = [
 ['healthy',45, 32, 65],
 ['unhealthy', 87, 67, 100],
 ['unhealthy', 100, 1, 1],
 ['unhealthy', 76, 70, 90],
 ['unhealthy', 1, 1, 100],
 ['unhealthy', 31, 100, 50],
 ['healthy', 12, 65, 39],
 ['healthy', 20, 10, 46],
 ['unhealthy', 100, 50, 50],
 ['healthy', 34, 70, 37],
 ['healthy', 1, 50, 50],
 ['unhealthy', 50, 50, 100],
 ['healthy', 50, 1, 50],
 ['unhealthy', 1, 100, 1],
 ['healthy', 50, 50, 1],
 ['healthy', 53, 53, 80],
]

metrics = [row[1:] for row in data]
states = [row[0] for row in data]
~~~

<!-- English original
In this initial part of the code, notice that we begin by importing the tree model from `sklearn` library and also `graphviz` for the graph that you’ll see in [Figure 18-9](#ref-resulting_decision_treedot_blue_is_falsed). The data variable is populated with samples of several healthy servers. State names are given to the y-axis, and metrics to the x-axis:
-->

在代码的初始部分中，请注意，我们首先从 `sklearn` 库中导入树模型，以及 `graphviz` 中将在 [图 18-9](#ref-resulting_decision_treedot_blue_is_falsed) 中看到的图表。数据变量填充了几个健康服务器的样本。y 轴的状态名称和 x 轴的指标：

<!-- English original
~~~
mytree = tree.DecisionTreeClassifier()
mytree = mytree.fit(metrics, states)
~~~
-->

~~~
mytree = tree.DecisionTreeClassifier()
mytree = mytree.fit(metrics, states)
~~~

<!-- English original
After populating the dataset, we instantiate the `mytree` object with the decision tree classifier from scikit-learn and train the model with our previous data. `mytree.fit` takes (x-axis,y-axis) from earlier:
-->

填充数据集后，我们使用 scikit-learn 的决策树分类器实例化 `mytree` 对象，并使用我们之前的数据训练模型。`mytree.fit` 采用（x 轴，y 轴）来自之前：

<!-- English original
~~~
# is 10% cpu, 80% RAM, 10% Storage healthy?
print("10% CPU, 80% RAM, 10% Storage", (mytree.predict([[10, 80, 10]])))
# is 80% cpu, 10% RAM, 90% Storage healthy?
print("80% CPU, 10% RAM, 90% Storage (high)", mytree.predict([[80, 10, 90]]))
# is 60% cpu, 90% RAM, 10% Storage healthy?
print("60% CPU, 90% RAM (high), 10% Storage", mytree.predict([[60, 90, 10]]))
~~~
-->

~~~
# is 10% cpu, 80% RAM, 10% Storage healthy?
print("10% CPU, 80% RAM, 10% Storage", (mytree.predict([[10, 80, 10]])))
# is 80% cpu, 10% RAM, 90% Storage healthy?
print("80% CPU, 10% RAM, 90% Storage (high)", mytree.predict([[80, 10, 90]]))
# is 60% cpu, 90% RAM, 10% Storage healthy?
print("60% CPU, 90% RAM (high), 10% Storage", mytree.predict([[60, 90, 10]]))
~~~

<!-- English original
This results in the following output:
-->

这导致以下输出：

<!-- English original
~~~
10% CPU, 80% RAM, 10% Storage ['healthy']
80% CPU, 10% RAM, 90% Storage (high) ['unhealthy']
60% CPU, 90% RAM (high), 10% Storage ['unhealthy']
~~~
-->

~~~
10% CPU, 80% RAM, 10% Storage ['healthy']
80% CPU, 10% RAM, 90% Storage (high) ['unhealthy']
60% CPU, 90% RAM (high), 10% Storage ['unhealthy']
~~~

<!-- English original
Next, we test and print the results of the prediction, as illustrated in [Figure 18-9](#ref-resulting_decision_treedot_blue_is_falsed). Notice that decision tree was able to figure out that the unhealthy ones have high CPU and RAM usage, as we intended with our training:
-->

接下来，我们测试和打印预测结果，如 [图 18-9](#ref-resulting_decision_treedot_blue_is_falsed) 所示。请注意，Decision Tree 能够确定不健康的 CPU 和 RAM 使用率很高，正如我们所打算的训练：

<!-- English original
~~~
# Visualize the decision tree
dot_data = tree.export_graphviz(mytree,
feature_names=['CPU','RAM','Storage'],
class_names=['healthy','unhealthy'],
filled=True, rounded=True,out_file=None)

graphviz.Source(dot_data)
~~~
-->

~~~
# Visualize the decision tree
dot_data = tree.export_graphviz(mytree,
feature_names=['CPU','RAM','Storage'],
class_names=['healthy','unhealthy'],
filled=True, rounded=True,out_file=None)

graphviz.Source(dot_data)
~~~

<!-- English original
<a id="ref-resulting_decision_treedot_blue_is_falsed"></a>
-->

<a id="ref-resulting_decision_treedot_blue_is_falsed"></a>

<!-- English original
![Resulting decision tree: right side branches are false, and left side branches get closer to true until the last branch](assets/ssre_1809.png)
-->

![结果决策树：右侧分支是假的，左侧分支越来越接近 true，直到最后一个分支](assets/ssre_1809.png)

<!-- English original
<em>Figure 18-9. Resulting decision tree: right side branches are false, and left side branches get closer to true until the last branch</em>
-->

<em>图 18-9　结果决策树：右侧分支是假的，左侧分支越来越接近 true，直到最后一个分支</em>

<!-- English original
Finally, let’s briefly analyze how this works. [Figure 18-9](#ref-resulting_decision_treedot_blue_is_falsed) shows the decision tree we created with our training. The data upon which it made its decision passes through a series of Boolean decisions based on the values it has for comparison. If any of the checks return false, it returns `'unhealthy'`, but if all checks return true, we have `'healthy'`.
-->

最后，让我们简要分析一下这是如何工作的。[图 18-9](#ref-resulting_decision_treedot_blue_is_falsed) 显示了我们在训练中创建的决策树。它做出决定的数据通过一系列布尔决策，基于它的比较值。如果任何检查返回 false，则返回 `'unhealthy'`，但如果所有检查都返回 true，我们有 `'healthy'`。

<!-- English original
This demonstration has shown that by using a simple set of data and a decision tree, we can already do a lot.<a id="ref-idm45637751850536"></a><a id="ref-idm45637751846136"></a>
-->

这个演示表明，通过使用一组简单的数据和一个决策树，我们已经可以做很多事情了。<a id="ref-idm45637751850536"></a><a id="ref-idm45637751846136"></a>

<!-- English original
<a id="ref-neural_network_from_scratch"></a>
-->

<a id="ref-neural_network_from_scratch"></a>

<!-- English original
#### A neural network from scratch
-->

#### 从头开始的神经网络

<!-- English original
<a id="ref-ch18.html10"></a><a id="ref-ch18.html11"></a>Next, let’s explore some more examples, like some simple Python code to train a three-layer neural network from scratch. First, just using NumPy, we can construct a simple neuron using a <a id="ref-ch18.html12"></a>“Sigmoid.” This is the activation of a neuron, a function that will map any value to a value between 0 and 1 so that it <em>creates probabilities</em> out of numbers:
-->

<a id="ref-ch18.html10"></a><a id="ref-ch18.html11"></a>接下来，让我们探索更多的例子，比如一些简单的 Python 代码，从头开始训练三层神经网络。首先，仅使用 NumPy，我们可以使用 <a id="ref-ch18.html12"></a>“sigmoid”构建一个简单的神经元。这是一个神经元的激活，一个将任何值映射到 0 到 1 之间的值的函数，因此它 <em>创建了概率</em> 的数字：

<!-- English original
~~~
import numpy as np

def nonlin(x,deriv=False):
  if(deriv==True):
    return (x*(1–x))
  return (1/(1+np.exp(-x)))
~~~
-->

~~~
import numpy as np

def nonlin(x,deriv=False):
  if(deriv==True):
    return (x*(1–x))
  return (1/(1+np.exp(-x)))
~~~

<!-- English original
[Figure 18-10](#ref-sigmoid_function) shows the preceding code in action.
-->

[图 18-10](#ref-sigmoid_function) 显示了前面的代码。

<!-- English original
<a id="ref-sigmoid_function"></a>
-->

<a id="ref-sigmoid_function"></a>

<!-- English original
![A Sigmoid function.](assets/ssre_1810.png)
-->

![sigmoid 函数。](assets/ssre_1810.png)

<!-- English original
<em>Figure 18-10. A Sigmoid function</em>
-->

<em>图 18-10　sigmoid 函数</em>

<!-- English original
The artificial neuron that we saw in [Figure 18-4](#ref-biological_neuron_and_an_artificial_neuro) has different inputs (<em>x<sub>1</sub>...x<sup>n</sup></em>) with different weights (<em>w<sub>1</sub>...w<sub>n</sub></em>). The weighted sum of these inputs is then passed through a Sigmoid or a Heaviside step function <em>f</em>, as shown here:
-->

我们看到的人工神经元[图 18-4](#ref-biological_neuron_and_an_artificial_neuro)有不同的输入（<em>x<sub>1</sub>...x<sup>n</sup></em>) 具有不同的权重 (<em>w<sub>1</sub>...W<sub>n</sub></em>)。然后将这些输入的加权和通过 sigmoid 或 heaviside 阶跃函数<em></em>，如图所示：

<!-- English original
~~~
# Initialize the dataset as a matrix with input Data:
X = np.array([[0,0,1],
             [0,1,1],
             [1,0,1],
             [1,1,1]])

# Output Data with one output neuron each:
Y = np.array([[1],
              [0.7],
              [1],
              [0]])
# Seed to make them deterministic
np.random.seed(1)
# Create synapse matrices.
synapse0 = 2 * np.random.random((3, 4)) - 1
synapse1 = 2 * np.random.random((4, 1)) - 1
~~~
-->

~~~
# Initialize the dataset as a matrix with input Data:
X = np.array([[0,0,1],
             [0,1,1],
             [1,0,1],
             [1,1,1]])

# Output Data with one output neuron each:
Y = np.array([[1],
              [0.7],
              [1],
              [0]])
# Seed to make them deterministic
np.random.seed(1)
# Create synapse matrices.
synapse0 = 2 * np.random.random((3, 4)) - 1
synapse1 = 2 * np.random.random((4, 1)) - 1
~~~

<!-- English original
Next, we initialize the dataset as a matrix with input data (x). Each row is a different training example and each column represents a different neuron. The output data (y) has one output neuron each, and we seed them to make them deterministic; this yields random numbers with the same starting point (useful for debugging), so we can get the same sequence of generated numbers every time we run the program. To complete this simple neural network, we create two <em>synapse matrices</em> and initialize the weights of the neural network. We have just created a neural network with two layers of weights:
-->

接下来，我们将数据集初始化为具有输入数据 (x) 的矩阵。每一行都是一个不同的训练例子，每列代表一个不同的神经元。输出数据 (y) 各有一个输出神经元，我们对它们进行播种以使它们具有确定性；这会产生具有相同起点的随机数（用于调试），因此我们每次运行程序时都可以获得相同的生成数字序列。为了完成这个简单的神经网络，我们创建了两个 <em>突触矩阵</em> 并初始化了神经网络的权重。我们刚刚创建了一个具有两层权重的神经网络：

<!-- English original
~~~
# Training code (loop)
for j in xrange(100000):
    # Layers layer0,layer1,layer2
    layer0 = X
    # Prediction step
    layer1 = nonlin(np.dot(layer0, synapse0))
    layer2 = nonlin(np.dot(layer1, synapse1))
    # Get the error rate
    layer2_error = Y - layer2
    # Print the average error
    if(j % 10000) == 0:
        print "Error:" + str(np.mean(np.abs(layer2_error)))
    # Multiply the error rate
    layer2_delta = layer2_error * nonlin(layer2, deriv=True)
    # Backpropagation
    layer1_error = layer2_delta.dot(synapse1.T)
    # Get layer1's delta
    layer1_delta = layer1_error * nonlin(layer1, deriv=True)
    # Gradient Descent
    synapse1 += layer1.T.dot(layer2_delta)
    synapse0 += layer0.T.dot(layer1_delta)
~~~
-->

~~~
# Training code (loop)
for j in xrange(100000):
    # Layers layer0,layer1,layer2
    layer0 = X
    # Prediction step
    layer1 = nonlin(np.dot(layer0, synapse0))
    layer2 = nonlin(np.dot(layer1, synapse1))
    # Get the error rate
    layer2_error = Y - layer2
    # Print the average error
    if(j % 10000) == 0:
        print "Error:" + str(np.mean(np.abs(layer2_error)))
    # Multiply the error rate
    layer2_delta = layer2_error * nonlin(layer2, deriv=True)
    # Backpropagation
    layer1_error = layer2_delta.dot(synapse1.T)
    # Get layer1's delta
    layer1_delta = layer1_error * nonlin(layer1, deriv=True)
    # Gradient Descent
    synapse1 += layer1.T.dot(layer2_delta)
    synapse0 += layer0.T.dot(layer1_delta)
~~~

<!-- English original
The training code in the preceding example is a bit more involved, where we optimize the network for the given dataset. The first layer (`layer0`) is just our input data. The prediction step performs matrix multiplication between each layer and its synapse. We then run the Sigmoid function on the matrix to create the next layer. With the `layer1`/`layer2` prediction of the output in `layer2`, we can compare it to the expected output data by using subtraction to get an error rate. We then keep printing the average error at a set interval to make sure it goes down every time.
-->

前面示例中的训练代码更涉及一些，我们为给定的数据集优化了网络。第一层（`layer0`）只是我们的输入数据。预测步骤在每个层和它的突触之间执行矩阵乘法。然后，我们在矩阵上运行 sigmoid 函数以创建下一层。通过 `layer1`/`layer2` 预测 `layer2` 中的输出，我们可以通过使用减法来将其与预期输出数据进行比较以获得错误率。然后，我们继续以设定的间隔打印平均误差，以确保每次都下降。

<!-- English original
We multiply the error rate by the slope of the Sigmoid at the values in `layer2` and do <a id="ref-idm45637751813320"></a><em>backpropagation</em>,<sup><a id="ref-ch18fn7-marker"></a>[7](#ref-ch18fn7)</sup> which is short for “backward propagation of errors”—i.e., what `layer1` contributed to the error on `layer2`, and multiply `layer2` delta by synapses 1’s transpose.
-->

我们将误差率乘以 sigmoid 的斜率在`layer2`中的值和 do <a id="ref-idm45637751813320"></a><em>backpropagation</em>,<sup><a id="ref-ch18fn7-marker"></a>[7](#ref-ch18fn7)</sup>中的“反向传播”的缩写，即什么 `layer1` 导致了 `layer2` 上的误差，并将 `layer2` 增量乘以突触 1 的转置。

<!-- English original
Next, we get `layer1`’s delta by multiplying its error by the result of the Sigmoid function and do <a id="ref-idm45637751808152"></a><em>gradient descent</em>,<sup><a id="ref-ch18fn8-marker"></a>[8](#ref-ch18fn8)</sup> a first-order iterative optimization algorithm for finding the minimum of a function, where we finally update weights. Now that we have deltas for each of our layers, we can use them to update our synapse rates to reduce the error rate even more every time we iterate. This produces the following:
-->

接下来，我们通过将其误差乘以 sigmoid 函数的结果得到 `layer1` 的 delta 和 do <a id="ref-idm45637751808152"></a><em>梯度下降</em>，<sup><a id="ref-ch18fn8-marker"></a>[8](#ref-ch18fn8)</sup> 一种一阶迭代优化算法，用于找到最小的 a 函数，我们最终更新权重。现在我们的每个层都有增量，我们可以使用它们来更新我们的突触速率，以在每次迭代时更加降低错误率。这产生以下内容：

<!-- English original
~~~
Error:0.434545246367
Error:0.00426490134801
Error:0.00285547679431
Error:0.00226684843815
Error:0.00192718684831
Error:0.00170049171577
Error:0.00153593455208
Error:0.00140973826096
Error:0.00130913223749
Error:0.00122657710472
~~~
-->

~~~
Error:0.434545246367
Error:0.00426490134801
Error:0.00285547679431
Error:0.00226684843815
Error:0.00192718684831
Error:0.00170049171577
Error:0.00153593455208
Error:0.00140973826096
Error:0.00130913223749
Error:0.00122657710472
~~~

<!-- English original
This means the error is getting closer to zero, as our neural network learns. And if we print each `layer2` and our objective:
-->

这意味着误差越来越接近零，因为我们的神经网络学习。如果我们打印每个 `layer2` 和我们的目标：

<!-- English original
~~~
print "Output after training"
print layer2

Output after training
[[ 0.99998867]
 [ 0.69999105]
 [ 0.99832904]
 [ 0.00293799]]
~~~
-->

~~~
print "Output after training"
print layer2

Output after training
[[ 0.99998867]
 [ 0.69999105]
 [ 0.99832904]
 [ 0.00293799]]
~~~

<!-- English original
~~~
print "Initial Objective"
print Y

Initial Objective
[[ 1. ]
 [ 0.7]
 [ 1. ]
 [ 0. ]]
~~~
-->

~~~
print "Initial Objective"
print Y

Initial Objective
[[ 1. ]
 [ 0.7]
 [ 1. ]
 [ 0. ]]
~~~

<!-- English original
we have successfully created a neural network using just NumPy and some math, and trained it to get closer to the initial objective by using backpropagation and gradient descent. This can be useful in bigger scenarios in which we teach a neural network to recognize patterns like anomaly detection, sound, images, or even certain occurrences in our platform, as we will see<a id="ref-idm45637751799128"></a>.<a id="ref-idm45637751797608"></a><a id="ref-idm45637751796184"></a>
-->

我们仅使用 Numpy 和一些数学成功地创建了一个神经网络，并通过反向传播和梯度下降对其进行训练以更接近初始目标。这在更大的场景中很有用，在这些场景中，我们教神经网络识别异常检测、声音、图像甚至某些事件中的模式，如我们将看到的<a id="ref-idm45637751799128"></a>。<a id="ref-idm45637751797608"></a><a id="ref-idm45637751796184"></a>

<!-- English original
<a id="ref-using_tensorflow_and_tensorboard"></a>
-->

<a id="ref-using_tensorflow_and_tensorboard"></a>

<!-- English original
#### Using TensorFlow and TensorBoard
-->

#### 使用 TensorFlow 和 TensorBoard

<!-- English original
<a id="ref-ch18.html13"></a><a id="ref-ch18.html14"></a>Google’s TensorFlow is nothing but the NumPy we just looked at with a huge twist, as we will see now. The major difference is that TensorFlow first builds a graph of all the operations to be done, and then when a “session” is called, it “runs” the graph. It’s built to be scalable and takes advantage of the GPU via CUDA. Keras, another library, simplifies TensorFlow’s coding (see [Figure 18-11](#ref-tensordot9)).
-->

<a id="ref-ch18.html13"></a><a id="ref-ch18.html14"></a>正如我们现在将看到的那样，Google 的 TensorFlow 只不过是我们刚刚看到的 Numpy。主要区别在于 TensorFlow 首先构建了所有要完成的操作的图表，然后在调用“会话”时，它“运行”图表。它是可扩展的，并通过 CUDA 利用 GPU。Keras，另一个库，简化了 TensorFlow 的编码（参见 [图 18-11](#ref-tensordot9)）。

<!-- English original
<a id="ref-tensordot9"></a>
-->

<a id="ref-tensordot9"></a>

<!-- English original
![A tensor.](assets/ssre_1811.png)
-->

![一个张量。](assets/ssre_1811.png)

<!-- English original
<em>Figure 18-11. A tensor<sup><a id="ref-ch18fn9-marker"></a>[9](#ref-ch18fn9)</sup></em>
-->

<em>图 18-11　一个张量<sup><a id="ref-ch18fn9-marker"></a>[9](#ref-ch18fn9)</sup></em>

<!-- English original
Keep in mind that TensorFlow doesn’t have “neurons,” per se, but it does love linear algebra. The neuron is a past fixation on the biological metaphor. Everything is just <em>matrix math</em>—or, for arbitrary dimensions, <em>tensor math</em>. This is the choice TensorFlow makes. It makes TensorFlow really flexible and lets it achieve efficient computation that would be more difficult otherwise.
-->

请记住，TensorFlow 本身没有“神经元”，但它确实喜欢线性代数。神经元是过去对生物隐喻的关注。一切都只是 <em>Matrix Math</em>——或者，对于任意维度，<em>Tensor Math</em>。这是 TensorFlow 做出的选择。它使 TensorFlow 非常灵活，并使其实现高效的计算，否则将更加困难。

<!-- English original
You can install TensorFlow from the `pip` package manager:
-->

您可以从 `pip` 软件包管理器安装 TensorFlow：

<!-- English original
~~~
pip install tensorflow
~~~
-->

~~~
pip install tensorflow
~~~

<!-- English original
To test the installation, you can run this set of commands:
-->

要测试安装，您可以运行以下命令集：

<!-- English original
~~~
import tensorflow as tf
a = tf.constant(1.0)
b = tf.constant(2.0)
c = a + b
sess = tf.Session()
print(sess.run(c))
~~~
-->

~~~
import tensorflow as tf
a = tf.constant(1.0)
b = tf.constant(2.0)
c = a + b
sess = tf.Session()
print(sess.run(c))
~~~

<!-- English original
The resulting operation is diagrammed in [Figure 18-12](#ref-resulting_operation).
-->

生成的操作图中[图 18-12](#ref-resulting_operation).

<!-- English original
<a id="ref-resulting_operation"></a>
-->

<a id="ref-resulting_operation"></a>

<!-- English original
![Resulting operation.](assets/ssre_1812.png)
-->

![由此产生的操作。](assets/ssre_1812.png)

<!-- English original
<em>Figure 18-12. Resulting operation</em>
-->

<em>图 18-12　由此产生的操作</em>

<!-- English original
Ignore any warnings about the CPU. The result of our TensorFlow run should be `3.0`.
-->

忽略有关 CPU 的任何警告。我们的 TensorFlow 运行的结果应该是 `3.0`。

<!-- English original
The preceding test, although not very impressive, shows how TensorFlow declares things, before actually running them in a session.
-->

前面的测试虽然不是很令人印象深刻，但显示了 TensorFlow 在实际在会话中运行它们之前如何声明事物。

<!-- English original
The following Python code,<sup><a id="ref-ch18fn10-marker"></a>[10](#ref-ch18fn10)</sup> although not using a real dataset, does some data neuron training using TensorFlow:
-->

以下 Python 代码<sup><a id="ref-ch18fn10-marker"></a>[10](#ref-ch18fn10)</sup> 虽然不使用真实数据集，但使用 TensorFlow 进行了一些数据神经元训练：

<!-- English original
~~~
1  import tensorflow as tf
2 
3  x = tf.constant(1.0, name='input')
4  w = tf.Variable(0.8, name='weight')
5  y = tf.multiply(w, x, name='output')
6  y_ = tf.constant(0.0, name='correct_value')
7  loss = tf.pow(y – y_, 2, name='loss')
8  train_step = tf.train.GradientDescentOptimizer(0.025).minimize(loss)
9 
10 for value in[x, w, y, y_, loss]:
11     tf.summary.scalar(value.op.name, value)
12
13 session = tf.Session()
14
15 summaries = tf.summary.merge_all()
16 summary_writer = tf.summary.FileWriter('log_simple_stats', session.graph)
17
18 session.run(tf.global_variables_initializer())
19 for i in range(100):
20      summary_writer.add_summary(session.run(summaries), i)
21      session.run(train_step)
22      if (i % 10) == 0: print (session.run(y))
23
24 summary_writer.close()
~~~
-->

~~~
1  import tensorflow as tf
2 
3  x = tf.constant(1.0, name='input')
4  w = tf.Variable(0.8, name='weight')
5  y = tf.multiply(w, x, name='output')
6  y_ = tf.constant(0.0, name='correct_value')
7  loss = tf.pow(y – y_, 2, name='loss')
8  train_step = tf.train.GradientDescentOptimizer(0.025).minimize(loss)
9 
10 for value in[x, w, y, y_, loss]:
11     tf.summary.scalar(value.op.name, value)
12
13 session = tf.Session()
14
15 summaries = tf.summary.merge_all()
16 summary_writer = tf.summary.FileWriter('log_simple_stats', session.graph)
17
18 session.run(tf.global_variables_initializer())
19 for i in range(100):
20      summary_writer.add_summary(session.run(summaries), i)
21      session.run(train_step)
22      if (i % 10) == 0: print (session.run(y))
23
24 summary_writer.close()
~~~

<!-- English original
This code imports TensorFlow and creates a graph on it using the definitions from lines 3 through 8.
-->

此代码导入 TensorFlow 并使用第 3 行到第 8 行的定义在其上创建图表。

<!-- English original
Initially, the system takes the input 1.0 and returns 0.8, which is wrong because the `'correct_value'` is 0.0. We need a way to measure how wrong the system is. Let’s call that measure the “loss” and give our system the goal of minimizing the loss in the `training_step` using the gradient descent optimizer to make the neuron learn what the value should be.
-->

最初，系统采用输入 1.0 并返回 0.8，这是错误的，因为 `'correct_value'` 是 0.0。我们需要一种方法来衡量系统的错误程度。让我们称其为“损失”，并为我们的系统提供最小化 `training_step` 中的损失的目标，使用梯度下降优化器使神经元了解应该是什么值。

<!-- English original
On line 13, we start our TensorFlow session. Then, we prepare some summaries to visualize on the TensorBoard, and we finally run our session optimizing in a 100-step loop at line 19.
-->

在第 13 行，我们开始我们的 TensorFlow 会话。然后，我们准备一些摘要以在 TensorBoard 上可视化，最后我们在第 19 行的 100 步循环中运行我们的会话优化。

<!-- English original
The run shows the output getting closer and closer to 0 as expected by the optimization:
-->

run 显示输出越来越接近于优化的预期：

<!-- English original
~~~
0.76
0.45504
0.272449
0.163125
0.0976692
0.0584782
0.035013
0.0209636
0.0125517
0.00751515
~~~
-->

~~~
0.76
0.45504
0.272449
0.163125
0.0976692
0.0584782
0.035013
0.0209636
0.0125517
0.00751515
~~~

<!-- English original
<a id="ref-ch18.html15"></a>TensorBoard is a graphical dashboard that displays the summaries saved during the execution of one or more TensorFlow programs. You can obtain and visualize the graph and the values of this operation there:
-->

<a id="ref-ch18.html15"></a>TensorBoard 是一个图形仪表板，显示在执行一个或多个 TensorFlow 程序期间保存的摘要。您可以在此处获取图形和此操作的值并可视化：

<!-- English original
~~~
25  !tensorboard --logdir=log_simple_stats
 
  Starting TensorBoard b'54' at http://localhost:6006
  (Press CTRL+C to quit)
~~~
-->

~~~
25  !tensorboard --logdir=log_simple_stats
 
  Starting TensorBoard b'54' at http://localhost:6006
  (Press CTRL+C to quit)
~~~

<!-- English original
Notice that we ran the preceding optimization before starting TensorBoard, while the values are kept on `log_simple_stats` for later usage by TensorBoard. The results are now as expected, as demonstrated in Figures [18-13](#ref-loss_function_being_minimized) and [18-14](#ref-neuronapostrophes_output_training_100_tim).
-->

请注意，我们在启动 TensorBoard 之前运行了前面的优化，同时将这些值保留在 `log_simple_stats` 上，以便以后由 TensorBoard 使用。如同预期的那样，如在图[18-13](#ref-loss_function_being_minimized)和[18-14](#ref-neuronapostrophes_output_training_100_tim)中所展示的结果。

<!-- English original
<a id="ref-loss_function_being_minimized"></a>
-->

<a id="ref-loss_function_being_minimized"></a>

<!-- English original
![The loss function being minimized.](assets/ssre_1813.png)
-->

![损失函数被最小化。](assets/ssre_1813.png)

<!-- English original
<em>Figure 18-13. The <em>loss</em> function being minimized</em>
-->

<em>图 18-13　<em>loss</em> 功能被最小化</em>

<!-- English original
<a id="ref-neuronapostrophes_output_training_100_tim"></a>
-->

<a id="ref-neuronapostrophes_output_training_100_tim"></a>

<!-- English original
![The neuron’s output training 100 times.](assets/ssre_1814.png)
-->

![神经元的输出训练 100 次。](assets/ssre_1814.png)

<!-- English original
<em>Figure 18-14. The neuron’s <em>output</em> training 100 times</em>
-->

<em>图 18-14　神经元的<em>输出</em>训练 100 次</em>

<!-- English original
Looking at the Graphs tab on TensorBoard, we see our Main graph and an auxiliary GradientDescent graph that was used to find the minimum of our function, as depicted in [Figure 18-15](#ref-main_graph_and_an_auxiliary_gradientdesce).
-->

查看 TensorBoard 上的图表选项卡，我们看到我们的主图表和用于查找函数的最小值的辅助梯度下降图，如 [图 18-15](#ref-main_graph_and_an_auxiliary_gradientdesce) 所示。

<!-- English original
<a id="ref-main_graph_and_an_auxiliary_gradientdesce"></a>
-->

<a id="ref-main_graph_and_an_auxiliary_gradientdesce"></a>

<!-- English original
![Main graph and an auxiliary GradientDescent graph in TensorBoard.](assets/ssre_1815.png)
-->

![TensorBoard 中的主图和辅助梯度下降图。](assets/ssre_1815.png)

<!-- English original
<em>Figure 18-15. Main graph and an auxiliary GradientDescent graph in TensorBoard</em>
-->

<em>图 18-15　TensorBoard 中的主图和辅助梯度下降图</em>

<!-- English original
Besides visualizing graphs and scalars data, TensorBoard also allows you to see image data, audio data, distributions, histograms, embeddings, and text. That’s why I think it’s a great tool that you should include in your machine learning for SRE learning path. TensorBoard produces both powerful and somewhat complex graphs. However, using TensorFlow with graph visualization can help you understand and debug them.
-->

除了可视化图形和标量数据之外，TensorBoard 还允许您查看图像数据、音频数据、分布、直方图、嵌入和文本。这就是为什么我认为它是一个很好的工具，你应该将其包含在用于 SRE 学习路径的机器学习中。TensorBoard 生成强大且有些复杂的图表。但是，将 TensorFlow 与图形可视化一起使用可以帮助您理解和调试它们。

<!-- English original
There are a lot of ready-to-use TensorFlow models that you can find in the TensorFlow GitHub repository, together with a CPU and a GPU Dockerfile, at [<em>https://github.com/tensorflow/models</em>](https://github.com/tensorflow/models), including:
-->

在 [<em>https://github.com/tensorflow/models</em>](https://github.com/tensorflow/models) 中，您可以在 Tensorflow GitHub 存储库中找到许多现成的 TensorFlow 模型，以及一个 CPU 和 GPU Dockerfile 模型，包括：

<!-- English original
**Mnist**
-->

**MNIST**

<!-- English original
A basic model to classify image digits from the MNIST dataset.
-->

从 MNIST 数据集中对图像数字进行分类的基本模型。

<!-- English original
**Resnet**
-->

**雷斯网**

<!-- English original
A deep residual network that you can use to classify both CIFAR-10 and ImageNet’s dataset of 1,000 classes.
-->

一个深度残差网络，可用于对 CIFAR-10 和 ImageNet 的 1,000 个类的数据集进行分类。

<!-- English original
**Wide_deep**
-->

**宽深**

<!-- English original
A model that combines a wide model and deep network to classify census income data<a id="ref-idm45637751744520"></a>.<a id="ref-idm45637751742424"></a><a id="ref-idm45637751739928"></a>
-->

结合广泛模型和深度网络对人口普查收入数据进行分类的模型<a id="ref-idm45637751744520"></a>。<a id="ref-idm45637751742424"></a><a id="ref-idm45637751739928"></a>

<!-- English original
<a id="ref-time_series_server_requests_waiting"></a>
-->

<a id="ref-time_series_server_requests_waiting"></a>

<!-- English original
#### Time series: server requests waiting
-->

#### 时间序列：服务器请求等待

<!-- English original
<a id="ref-ch18.html16"></a>Up to this point, we haven’t yet seen the best out of machine learning for SRE. In my opinion, I believe that distinction rests with time series. A time series is a signal that is measured in regular time steps. In this example, we see a set of server requests that experiences a huge jump around May 2017, as shown in [Figure 18-16](#ref-time_series_is_a_signal_that_is_measured).
-->

<a id="ref-ch18.html16"></a>到目前为止，我们还没有看到最适合 SRE 的机器学习。在我看来，我相信这种区别在于时间序列。时间序列是以常规时间步长测量的信号。在这个例子中，我们看到一组服务器请求，在 2017 年 5 月左右经历了巨大的跳跃，如 [图 18-16](#ref-time_series_is_a_signal_that_is_measured) 所示。

<!-- English original
<a id="ref-time_series_is_a_signal_that_is_measured"></a>
-->

<a id="ref-time_series_is_a_signal_that_is_measured"></a>

<!-- English original
![A time series is a signal that is measured in regular time steps.](assets/ssre_1816.png)
-->

![时间序列是以常规时间步长测量的信号。](assets/ssre_1816.png)

<!-- English original
<em>Figure 18-16. A time series example</em>
-->

<em>图 18-16　时间序列示例</em>

<!-- English original
How nice would it be if we could do the following:
-->

如果我们能做到以下几点，该有多好：

<!-- English original
- Use anomaly detection to find and trigger responsive automation
- Forecast server requests a few hours in advance
-->

- 使用异常检测来查找和触发响应式自动化
- 预报服务器提前几个小时请求

<!-- English original
Before we can use this data, there are a few important points to keep in mind:
-->

在我们使用这些数据之前，有几个要点需要牢记：

<!-- English original
- The estimation of future values in a time series is commonly done using past values of the same time series.
- Notice that the time step of a series may be of any length, for example seconds, hours, days, years, and so on.
- We need to choose a correct time step for what we want to predict, and, for that, it needs to be tested. It needs to be tried several times and with different values before we get to a final choice.
- Deep learning, despite being a data science, has a lot of trial and error before getting to a good solution, mostly because it deals with probabilities.
-->

- 时间序列中未来值的估计通常使用相同时间序列的过去值进行。
- 请注意，一个系列的时间步长可以是任何长度，例如秒、小时、天、年等。
- 我们需要为我们想要预测的内容选择一个正确的时间步长，为此，需要对其进行测试。在我们做出最终选择之前，它需要多次尝试和不同的值。
- 深度学习虽然是一门数据科学，但在找到一个好的解决方案之前有很多试验和错误，主要是因为它处理了概率。

<!-- English original
In the example that follows, shown in [Figure 18-17](#ref-recurrent_neural_network_with_sequential), we grab several months of nginx requests data and try to predict the tendency over the next 20 hours. This model is experimental right now, and like weather prediction, it can fail. This is a recurrent neural network with sequential model, used in the Keras code using TensorFlow backend, which is available online:
-->

在下面的示例中，显示在[图 18-17](#ref-recurrent_neural_network_with_sequential)，我们抓取了几个月的 Nginx 请求数据，并尝试预测未来 20 小时内的趋势。这个模型现在是实验性的，就像天气预报一样，它可能会失败。这是一个具有顺序模型的循环神经网络，在 Keras 代码中使用 TensorFlow 后端，可在线获得：

<!-- English original
<a id="ref-recurrent_neural_network_with_sequential"></a>
-->

<a id="ref-recurrent_neural_network_with_sequential"></a>

<!-- English original
![Recurrent neural network with sequential model.](assets/ssre_1817.png)
-->

![具有顺序模型的递归神经网络。](assets/ssre_1817.png)

<!-- English original
<em>Figure 18-17. Recurrent neural network with sequential model. (source: [<em>https://github.com/ricardoamaro/MachineLearning4SRE/blob/master/demo_predicting_nginx_requests-Final.ipynb</em>](https://github.com/ricardoamaro/MachineLearning4SRE/blob/master/demo_predicting_nginx_requests-Final.ipynb))</em>
-->

<em>图 18-17　具有顺序模型的递归神经网络。（来源：[<em>https://github.com/ricardoamaro/MachineLearning4SRE/blob/master/demo_predicting_nginx_requests-Final.ipynb</em>](https://github.com/ricardoamaro/MachineLearning4SRE/blob/master/demo_predicting_nginx_requests-Final.ipynb)）</em>

<!-- English original
The provided code in the repository loads the data, normalizes it, predicts sequences, and plots the results, which you can see in [Figure 18-18](#ref-time_series_forecasting_based_on_past_dat). The actual training is done in 100 epochs.
-->

存储库中提供的代码加载数据，对其进行归一化，预测序列并绘制结果，您可以在[图 18-18](#ref-time_series_forecasting_based_on_past_dat) 中看到这些结果。实际训练在 100 epoch 中完成。

<!-- English original
<a id="ref-time_series_forecasting_based_on_past_dat"></a>
-->

<a id="ref-time_series_forecasting_based_on_past_dat"></a>

<!-- English original
![Time series forecasting based on past data.](assets/ssre_1818.png)
-->

![基于过去数据的时间序列预测。](assets/ssre_1818.png)

<!-- English original
<em>Figure 18-18. Time series forecasting based on past data</em>
-->

<em>图 18-18　基于过去数据的时间序列预测</em>

<!-- English original
The output graph shows a sample of 160 hours of traffic from the past data we obtained, which we call the test set. The model was trained using 120 days of data against a cross-validation set of also 160 hours. This was the ratio that returned the best results. The black dashed lines represent around 20-hour predictions in the future, which are not perfect but clearly give an idea that the model was able to predict the tendency of the traffic.
-->

输出图显示了我们从过去获得的数据中的 160 小时流量的样本，我们称之为测试集。该模型使用 120 天的数据进行训练，针对 160 小时的交叉验证集。这是返回最佳结果的比率。黑色虚线代表未来大约 20 小时的预测，这些预测并不完美，但清楚地表明该模型能够预测交通趋势。

<!-- English original
In conclusion, these results clearly show good progress in forecasting within a certain time frame in the future, including a presence of a spike, such that we could actually provision new hardware if needed, avoiding an outage problem. For SRE, this type of analysis can be useful—for instance, in incident response and capacity planning<a id="ref-idm45637751716536"></a>.<a id="ref-idm45637751710232"></a>
-->

总之，这些结果清楚地显示了未来特定时间范围内的预测进展，包括出现峰值，因此我们可以在需要时实际配置新硬件，避免中断问题。对于 SRE，这种类型的分析可能很有用——例如，在事件响应和容量规划中<a id="ref-idm45637751716536"></a>。<a id="ref-idm45637751710232"></a>

<!-- English original
<a id="ref-success_stories"></a>
-->

<a id="ref-success_stories"></a>

<!-- English original
## Success Stories
-->

## 成功故事

<!-- English original
<a id="ref-idm45637751714120"></a>There are a few areas of enterprise IT for which AI has and will have a significant impact:
-->

<a id="ref-idm45637751714120"></a>企业 IT 的一些领域对人工智能具有重大影响：

<!-- English original
- Log analysis
- Capacity planning
- Infrastructure scaling
- Cost management
- Performance tuning
- Energy efficiency
- Security
-->

- 日志分析
- 容量规划
- 基础设施扩展
- 成本管理
- 性能调整
- 能源效率
- 安全

<!-- English original
<a id="ref-idm45637751703832"></a><a id="ref-idm45637751702648"></a>Recently, Google started managing data center cooling through DeepMind. In one instance, it managed to <em>reduce the amount of energy used by 40 percent</em>, as illustrated in [Figure 18-19](#ref-reduction_of_40percent_spent_on_datacente).
-->

<a id="ref-idm45637751703832"></a><a id="ref-idm45637751702648"></a>最近，Google 开始通过 DeepMind 管理数据中心冷却。在一种情况下，它设法将 <em>减少了 40% 的能量</em>，如[图 18-19](#ref-reduction_of_40percent_spent_on_datacente) 所示。

<!-- English original
<a id="ref-reduction_of_40percent_spent_on_datacente"></a>
-->

<a id="ref-reduction_of_40percent_spent_on_datacente"></a>

<!-- English original
![Reduction of 40% spent on data center energy using DeepMind.](assets/ssre_1819.png)
-->

![使用 DeepMind 减少了 40% 的数据中心能源投入。](assets/ssre_1819.png)

<!-- English original
<em>Figure 18-19. Reduction of 40% spent on data center energy using DeepMind (source: [<em>https://deepmind.com/blog/deepmind-ai-reduces-google-data-centre-cooling-bill-40</em>](https://deepmind.com/blog/deepmind-ai-reduces-google-data-centre-cooling-bill-40))</em>
-->

<em>图 18-19　使用 DeepMind 减少 40% 的数据中心能源消耗（来源：[<em>https://deepmind.com/blog/deepmind-ai-reduces-google-data-centre-cooling-bill-40</em>](https://deepmind.com/blog/deepmind-ai-reduces-google-data-centre-cooling-bill-40)）</em>

<!-- English original
It accomplished this by using the historical sensor data, such as temperatures, power, pump speeds, setpoints, and so on, that were already collected by thousands of units in the data center. This data was then used to train an ensemble of deep neural networks on the average future Power Usage Effectiveness (PUE), and the model was used and tested directly on the data center cooling system.
-->

它通过使用历史传感器数据（例如温度、功率、泵速、设定点等）已经由数据中心数千个单元收集的数据来实现这一点。然后使用该数据来训练一组深度神经网络的平均未来电力使用效率 (PUE)，并直接在数据中心冷却系统上使用和测试该模型。

<!-- English original
Neural networks are also being used extensively in image recognition. For example, data center security is using it to spot nonauthorized personnel by analyzing video frames from surveillance cameras in real time.
-->

神经网络也被广泛用于图像识别。例如，数据中心安全性通过实时分析监控摄像机的视频帧来发现未经授权的人员。

<!-- English original
Apart from neural networks and deep learning, there are, of course, other machine learning success examples out there, such as Naive Bayes classifiers, that filter email spam automatically and have been used in the industry for a long time with great success. Your email provider is probably using this today.
-->

除了神经网络和深度学习之外，还有其他机器学习成功的例子，比如朴素的贝叶斯分类器，它们会自动过滤垃圾邮件，并在行业中使用了很长时间，取得了巨大的成功。您的电子邮件提供商可能今天正在使用它。

<!-- English original
Another field of IT where we have seen good results from machine learning is in security, where anomaly detection, for instance, is used for credit card fraud detection and many other applications that improve the security automation immensely with outlier detection.<a id="ref-idm45637751692456"></a><a id="ref-idm45637751694680"></a><a id="ref-idm45637751691208"></a>
-->

另一个我们从机器学习中看到好的结果的领域是安全性，例如，异常检测用于信用卡欺诈检测和许多其他通过异常检测极大提高安全自动化的应用。<a id="ref-idm45637751692456"></a><a id="ref-idm45637751694680"></a><a id="ref-idm45637751691208"></a>

<!-- English original
<a id="ref-further_reading-id00007"></a>
-->

<a id="ref-further_reading-id00007"></a>

<!-- English original
## Further Reading
-->

## 延伸阅读

<!-- English original
This chapter has taken a very light approach to the subjects of machine learning and AI. If you want to go deeper into your investigation, I suggest exploring some open source code, some of which you can find in my repository and two reference books. <em>Deep Learning</em> you can read online for free at [<em>deeplearningbook.org</em>](http://www.deeplearningbook.org), or get the print version. It’s time to apply machine learning in your organization.
-->

本章对机器学习和人工智能的主题采取了非常简单的方法。如果您想更深入地进行调查，我建议您探索一些开源代码，其中一些您可以在我的存储库和两本参考书中找到。<em>深度学习</em> 您可以在[<em>DeepLearningBook.org</em>](http://www.deeplearningbook.org)免费在线阅读，或获取印刷版。是时候在您的组织中应用机器学习了。

<!-- English original
<a id="ref-my_github_repository"></a>
-->

<a id="ref-my_github_repository"></a>

<!-- English original
### My GitHub Repository
-->

### 我的 GitHub 存储库

<!-- English original
- [<em>https://github.com/ricardoamaro/MachineLearning4SRE</em>](https://github.com/ricardoamaro/MachineLearning4SRE)
-->

- [<em>https://github.com/ricardoamaro/MachineLearning4SRE</em>](https://github.com/ricardoamaro/MachineLearning4SRE)

<!-- English original
<a id="ref-recommended_books"></a>
-->

<a id="ref-recommended_books"></a>

<!-- English original
### Recommended Books
-->

### 推荐书目

<!-- English original
- Russell, Stuart J., Peter Norvig, and John F. Canny. <em>Artificial Intelligence: A Modern Approach</em>. Upper Saddle River, NJ: Pearson International (2003).
- Goodfellow, Ian, Yoshua Bengio, and Aaron Courville. <em>Deep Learning</em>. Cambridge, MA: MIT Press (2016). [<em>www.mitpress.mit.edu/books/deep-learning</em>](http://www.mitpress.mit.edu/books/deep-learning).
-->

- Russell, Stuart J.、Peter Norvig 和 John F. Canny。<em>人工智能：现代方法</em>。新泽西州上萨德尔河：皮尔逊国际（2003 年）。
- Goodfellow、Ian、Yoshua Bengio 和 Aaron Courville。<em>深度学习</em>。马萨诸塞州剑桥市：麻省理工学院出版社（2016 年）。[<em>www.mitpress.mit.edu/books/deep-learning</em>](http://www.mitpress.mit.edu/books/deep-learning)。

<!-- English original
<a id="ref-idm45637751677720"></a>
-->

<a id="ref-idm45637751677720"></a>

<!-- English original
## Contributor Bio
-->

## 贡献者经历

<!-- English original
Ricardo Amaro is currently performing senior site reliability engineering functions in Acquia, one of the largest companies in the world of Free Software with around 20,000 servers in production. Ricardo is president of ADP—Associação Drupal Portugal and had his first contact with open technologies and especially Linux in the ’90s. Ricardo started applying Agile techniques and encouraging the DevOps culture very early. He is also a passionate advocate of free software, digital rights, and is a frequent speaker at IT events.
-->

Ricardo Amaro 目前正在 Acquia 执行高级 SRE 职能，该公司是全球最大的自由软件公司之一，生产的服务器约有 20,000 台。Ricardo 是 ADP-Associação Drupal Portugal 的总裁，并在 90 年代首次接触到 Open Technologies，尤其是 Linux。Ricardo 很早就开始应用敏捷技术并鼓励 DevOps 文化。他还是自由软件、数字版权的热情倡导者，并且经常在 IT 活动中发表演讲。

<!-- English original
## Notes
-->

## 注释

<!-- English original
<a id="ref-ch18fn1"></a><sup>[1](#ref-ch18fn1-marker)</sup> Ben Treynor Sloss, Google Engineering.
-->

<a id="ref-ch18fn1"></a><sup>[1](#ref-ch18fn1-marker)</sup> Ben Treynor Sloss，Google 工程。

<!-- English original
<a id="ref-ch18fn2"></a><sup>[2](#ref-ch18fn2-marker)</sup> Russell, S. J. and Peter Norvig. <em>Artificial Intelligence—A Modern Approach.</em> Upper Saddle River, NJ: Pearson Education, 2003, Chapter 2.
-->

<a id="ref-ch18fn2"></a><sup>[2](#ref-ch18fn2-marker)</sup> 罗素、S.J. 和 Peter Norvig。<em>人工智能——一种现代方法。</em> 新泽西州上萨德尔河：Pearson Education，2003 年，第 2 章。

<!-- English original
<a id="ref-ch18fn3"></a><sup>[3](#ref-ch18fn3-marker)</sup> Definition proposed by Tom Mitchell in 1998, Machine Learning Research.
-->

<a id="ref-ch18fn3"></a><sup>[3](#ref-ch18fn3-marker)</sup> 由 Tom Mitchell 在 1998 年提出的定义，机器学习研究。

<!-- English original
<a id="ref-ch18fn4"></a><sup>[4](#ref-ch18fn4-marker)</sup> DeepMind Technologies is a British artificial intelligence company founded in September 2010. It was acquired by Google in 2014.
-->

<a id="ref-ch18fn4"></a><sup>[4](#ref-ch18fn4-marker)</sup> DeepMind Technologies 是一家英国人工智能公司，成立于 2010 年 9 月，2014 年被 Google 收购。

<!-- English original
<a id="ref-ch18fn5"></a><sup>[5](#ref-ch18fn5-marker)</sup> According to a report from IBM, “10 Key Marketing Trends For 2017,” every day we create 2.5 quintillion bytes of data and 90% of the data today has been created in the past two years alone. That corresponds to 10 million Blu-ray discs, which if stacked would be as tall as four Eiffel Towers.
-->

<a id="ref-ch18fn5"></a><sup>[5](#ref-ch18fn5-marker)</sup> 根据 IBM 的一份报告，“2017 年的 10 个关键营销趋势”，我们每天都会创建 2.5 位字节的数据，而今天的 90% 的数据是仅在过去两年中创建的。这对应于 1000 万个蓝光光盘，如果堆叠起来，它将与四个埃菲尔铁塔一样高。

<!-- English original
<a id="ref-ch18fn6"></a><sup>[6](#ref-ch18fn6-marker)</sup> Nvidia GeForce GPU cards were initially ramped up in terms of GigaFlop (GFLOP)/s capabilities by games in need of good graphical performance to satisfy the greedy processing requirements of image rendering. GPUs surpassed CPUs in terms of GFLOP/s around 2004, and today the best graphical cards are much faster than 5,000 GFLOP/s, while CPUs are much slower at around 1,000 GFLOP/s.
-->

<a id="ref-ch18fn6"></a><sup>[6](#ref-ch18fn6-marker)</sup> NVIDIA GeForce GPU 卡最初在 GigaFlop (GFLOP)/S 功能方面被需要良好的图形性能以满足图像渲染的贪婪处理要求而提升。GPU 在 2004 年左右的 GFLOP/S 方面超过了 CPU，如今最好的图形卡比 5,000 GFLOP/s 快得多，而 CPU 在 1,000 GFLOP/s 左右的速度要慢得多。

<!-- English original
<a id="ref-ch18fn7"></a><sup>[7](#ref-ch18fn7-marker)</sup> The primary algorithm for performing <em>gradient descent</em> on <em>neural networks</em>. First, the output values of each node are calculated (and cached) in a forward pass. Then, the partial derivative of the error with respect to each parameter is calculated in a backward pass through the graph.
-->

<a id="ref-ch18fn7"></a><sup>[7](#ref-ch18fn7-marker)</sup> 执行的主要算法<em>梯度下降</em>上<em>神经网络</em>。首先，在正向传递中计算（并缓存）每个节点的输出值。然后，在通过图的反向传递中计算关于每个参数的误差的偏导数。

<!-- English original
<a id="ref-ch18fn8"></a><sup>[8](#ref-ch18fn8-marker)</sup> A technique to minimize <em>loss</em> by computing the gradients of loss with respect to the model’s parameters, conditioned on training data. Informally, gradient descent iteratively adjusts parameters, gradually finding the best combination of <em>weights</em> and bias to minimize loss.
-->

<a id="ref-ch18fn8"></a><sup>[8](#ref-ch18fn8-marker)</sup> 一种通过计算模型参数的损失梯度来最小化 <em>损失</em> 的技术，以训练数据为条件。非正式地，梯度下降迭代地调整参数，逐渐找到<em>权重</em>和偏差的最佳组合，以最大限度地减少损失。

<!-- English original
<a id="ref-ch18fn9"></a><sup>[9](#ref-ch18fn9-marker)</sup> In mathematics, <em>tensors</em> are geometric objects that describe linear relations between geometric vectors, scalars, and other tensors. Elementary examples of such relations include the dot product, the cross product, and linear maps. (Source: [<em>https://en.wikipedia.org/wiki/Tensor</em>](https://en.wikipedia.org/wiki/Tensor).)
-->

<a id="ref-ch18fn9"></a><sup>[9](#ref-ch18fn9-marker)</sup> 在数学中，<em>张量</em>是描述几何向量、标量和其他张量之间的线性关系的几何对象。这种关系的基本例子包括点积、交叉积和线性映射。（来源：[<em>https://en.wikipedia.org/wiki/Tensor</em>](https://en.wikipedia.org/wiki/Tensor)。）

<!-- English original
<a id="ref-ch18fn10"></a><sup>[10](#ref-ch18fn10-marker)</sup> [<em>https://www.oreilly.com/learning/hello-tensorflow</em>](https://www.oreilly.com/learning/hello-tensorflow); credit: Aaron Schumacher.
-->

<a id="ref-ch18fn10"></a><sup>[10](#ref-ch18fn10-marker)</sup> [<em>https://www.oreilly.com/learning/hello-tensorflow</em>](https://www.oreilly.com/learning/hello-tensorflow); 信用：亚伦舒马赫。
