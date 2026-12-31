{
  "title": "序一",
  "heading": "序一",
  "weight": 5,
  "translationKey": "sre-workbook/00-06-foreword-i",
  "source": "https://learning.oreilly.com/library/view/the-site-reliability/9781492029496/foreword01.html",
  "previous": "00-05-copyright",
  "following": "00-07-foreword-ii"
}

> **机器翻译**：本页为机器翻译初稿，部分内容已校订。

<!-- English original
# Foreword I
-->

<!-- English original
<a id="ref-foreword-id00001"></a>
-->

<a id="ref-foreword-id00001"></a>

<!-- English original
<em>Mark Burgess</em>
-->

<em>Mark Burgess</em>

<!-- English original
Having introduced the first SRE book for O’Reilly, I am honored to be invited back for the sequel. In this book, the writing team is leaving the history of the first book to speak for itself and reaching out to a broader audience, offering direct experiences, case studies, and informal guidance. The broad themes will be familiar to anyone in IT, perhaps relabeled and reprioritized, and with a modern sense of business awareness. In place of technical descriptions, here we have user-facing services and their promises or objectives. We see human-computer systems originate from within the evolving business, intrinsic to its purpose, rather than as foreign meteorites impacting an unsuspecting and pristine infrastructure. Cooperation of all human-computer parts is the focus. Indeed, the book might be summarized as follows:
-->

我曾为 O’Reilly 出版的第一本 SRE 著作作序，这次又受邀为续作写几句话，深感荣幸。作者们把回顾历史的任务留给了前作，转而面向更广泛的读者，分享亲身经历、案例研究和实践建议。IT 从业者对书中的主要议题应该都不陌生，只是有些换了名称，有些调整了优先级，也更多地考虑了当今的业务需要。书中从面向用户的服务及其承诺或目标讲起，取代了单纯的技术描述。我们看到，人与计算机共同组成的系统从不断演进的业务中生长出来，服务于业务本身的目标。它们并非天外来客，突然撞上一套原本完好无损、毫无防备的基础设施。全书关注的是人和计算机的各个部分如何协作。其要义或许可以归纳为三点。

<!-- English original
- Commit to clear promises that set service objectives, expectations, and levels.
- Assess those promises continuously, with metrics and budgetary limits.
- React quickly to keep and repair promises, be on-call, and guard autonomy to avoid new gatekeepers.
-->

- 作出明确的承诺，说明服务的目标、用户的预期以及要达到的服务等级。
- 借助指标和预算上限，持续评估承诺的履行情况。
- 安排人员值班，迅速响应，尽力兑现承诺，失约后及时补救。维护团队的自主权，避免新增审批关卡。

<!-- English original
Keeping promises reliably (to all stakeholders) depends on the stability of all their dependencies, of intent, and of the lives of the people involved (e.g., see [<em>Thinking in Promises</em>](https://oreil.ly/2snieke)). Remarkably, the human aspects of human-computer systems only grow alongside the perceived menace of scale: it turns out that automation doesn’t eliminate humans, after all; rather, it challenges us to reassert human needs across all scales, from the genesis of an individual idea to the massive deployments on behalf of a global user base.
-->

要稳定地兑现对所有利益相关方的承诺，既要保证所依赖的各个环节足够稳定，也要保持目标一致，让参与者的生活有保障（参见 [<em>Thinking in Promises</em>](https://oreil.ly/2snieke)）。值得注意的是，规模越让人望而生畏，人的作用就越凸显。自动化终究没有让人退出舞台。恰恰相反，从一个人萌生想法，到面向全球用户大规模部署，无论在哪种规模下，自动化都要求我们重新审视人的需要。

<!-- English original
Teaching these lessons is a service challenge in its own right—and, like any service, hard-won knowledge is an iterative process. We make these lessons our own by questioning, trying, failing, rehearsing, and perfecting them. There’s a wealth of material to ponder and adapt in the book, so let’s go.
-->

传授这些经验，本身就像提供服务一样充满挑战。和任何服务一样，来之不易的知识也要不断迭代。我们通过质疑、尝试、失败、演练和改进，才真正把别人的经验变成自己的经验。书中有许多值得琢磨、可以灵活运用的内容。现在就开始吧。
