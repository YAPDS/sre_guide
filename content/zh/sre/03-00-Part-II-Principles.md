{
  "title": "第二部分 原则",
  "heading": "第二部分 原则",
  "weight": 7,
  "slug": "part-ii-principles",
  "previous": "02-the-production-environment-at-google-from-the-viewpoint-of-an-sre",
  "following": "03-embracing-risk",
  "source": "https://learning.oreilly.com/library/view/zhan-dian-ke-kao-xing-gong-cheng/9798341657281/part02.html"
}

<a id="part_sre-principles"></a>

本节探讨 SRE 团队通常工作方式的基本<em>原则</em>--影响 SRE 运作一般领域的模式、行为和关注领域。

本节的第一章是<a href="../embracing-risk/#chapter_risk-management">第 3 章 "<em>拥抱风险</em></a>"，如果您想从最广阔的角度了解 SRE 的具体工作以及我们如何对其进行推理，那么这一章是最重要的。 它从风险的角度审视 SRE--其评估、管理以及使用误差预算为服务管理提供有用的中立方法。

服务级别目标是 SRE 的另一个基础概念单元。业界通常将不同的概念归结为服务级别协议，这种倾向使我们更难清晰地思考这些概念。<a href="../service-level-objectives/#chapter_sli-slo-sla">第 4 章 "<em>服务级别目标</em></a>"试图将指标、目标和协议区分开来，研究 SRE 如何使用这些术语，并就如何为自己的应用程序找到有用的指标提出一些建议。

消除劳累是 SRE 最重要的任务之一，也是<a href="../eliminating-toil/#chapter_what-is-toil">第 5 章 "<em>消除劳累 "</em></a>的主题。我们将<em>辛劳</em>定义为平凡、重复的业务工作，这些工作不提供持久价值，而且随着服务的增长呈线性增长。

无论是在谷歌还是在其他地方，监控绝对是在生产中做正确事情的重要组成部分。如果不能监控服务，就不知道发生了什么；如果对发生的事情视而不见，就无法保证服务的可靠性。请阅读<a href="../monitoring-distributed-systems/#chapter_monitoring">第 6 章 "<em>监控分布式系统</em></a>"，了解有关监控内容和方式的建议，以及一些与实施无关的最佳实践。

在<a href="../automation-at-google/#chapter_automation">第 7 章 "<em>自动化在 Google 的演变</em></a>"中，我们将研究 SRE 的自动化方法，并通过一些案例研究 SRE 如何实施自动化，包括成功和失败的案例。

大多数公司将发布工程视为事后考虑的问题。然而，正如你将在<a href="../release-engineering/#chapter_release-engineering">第 8 章 "<em>发布工程</em></a>"中了解到的，发布工程不仅对整个系统的稳定性至关重要--因为大多数故障都是由推送某种变更造成的。它还是确保版本一致性的最佳途径。

简洁性是任何有效软件工程（不仅是面向可靠性的工程）的一个关键原则，它是一种品质，一旦失去，就很难再找回。 然而，正如一句古老的格言所说，一个能运行的复杂系统必然是从一个能运行的简单系统演化而来的。<a href="../simplicity/#chapter_simplicity">第 9 章 "<em>简单性</em></a>"将详细介绍这一主题。

### 来自 Google SRE 的更多信息 {#section-1}

<a id="idm46158849923480"></a><a id="idm46158849922808"></a>安全地提高产品速度是任何组织的核心原则。  在 2014 年 10 月发表的《让 "绿色推进 "成为现实》<a href="../bibliography/#Kle14">[Kle14]</a>一文中，我们展示了将人类从发布流程中剥离出来，可以在<em>提高</em>系统可靠性的同时减少 SRE 的辛劳。
