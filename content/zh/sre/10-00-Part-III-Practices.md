{
  "title": "第三部分 实践",
  "heading": "第三部分 实践",
  "weight": 15,
  "slug": "part-iii-practices",
  "previous": "09-simplicity",
  "following": "10-practical-alerting-from-time-series-data",
  "source": "https://learning.oreilly.com/library/view/zhan-dian-ke-kao-xing-gong-cheng/9798341657281/part03.html"
}

<a id="part_sre-practices"></a>

<a id="idm46158849556152"></a>简单地说，SRE 负责运营服务--一套为内部或外部用户运营的相关系统--并最终对这些服务的健康状况负责。  成功运营一项服务需要开展一系列广泛的活动：开发监控系统、规划容量、应对事故、确保解决故障的根本原因，等等。本节将讨论 SRE 日常活动的理论和实践：构建和运行大型分布式计算系统。

<a id="idm46158849554232"></a>我们可以用亚伯拉罕-马斯洛（Abraham Maslow）对人类需求进行分类的方式<a href="../bibliography/#Mas43">[Mas43]</a>来描述服务的健康程度--从系统作为服务发挥作用所需的最基本要求到更高层次的功能--允许自我实现和主动控制服务方向，而不是被动地救火。  这种理解对于我们如何评估谷歌的服务至关重要，但直到包括我们的前同事 Mikey Dickerson 在内的一些谷歌 SRE 暂时加入了与谷歌截然不同的企业文化后，这种理解才得以明确、<sup><a href="#idm46158849552040" id="idm46158849552040-marker">1</a></sup>他们需要一种方法来解释如何提高系统的可靠性<em>。</em>

<a id="idm46158849549112"></a>我们将利用<a href="#fig_part-practices_reliability-hierarchy">图 III-1</a> 所示的这一层次结构，从最基本到最先进的角度来审视使服务可靠的要素。

<a id="fig_part-practices_reliability-hierarchy"></a>

![Service Reliability Hierarchy.](assets/srle_01.png)

<em>图 III-1. 服务可靠性层次结构</em>

监测

<a id="idm46158849543896"></a>如果没有监控，您甚至无法判断服务是否正常运行；如果没有经过深思熟虑设计的监控基础架构，您就会陷入盲目状态。也许每个尝试使用网站的人都会出错，也许不会，但你要在用户发现问题之前就意识到。我们将在<a href="../practical-alerting/#chapter_borgmon">第 10 章 "<em>从时间序列数据发出实用警报 "</em></a>中讨论相关工具和理念。

事件响应

<a id="idm46158849540184"></a><a id="idm46158849539224"></a>SRE 并不只是为了值班而值班：相反，值班支持是我们用来实现更大使命的一种工具，也是我们了解分布式计算系统如何实际工作（和失败！）的一种工具。如果我们能找到一种方法，让自己不用携带寻呼机，我们一定会这么做。在<a href="../being-on-call/#chapter_oncall-engineer">第 11 章 "<em>随叫随到</em></a>"中，我们将介绍如何平衡随叫随到职责和其他责任。

一旦意识到存在问题，如何让它消失？这并不一定意味着要一劳永逸地解决问题--也许你可以通过降低系统精度或暂时关闭某些功能来止血，让它优雅地降级，或者你可以将流量引导到另一个正常工作的服务实例。您所选择实施的解决方案的具体细节必须针对您的服务和组织。但是，有效应对事件适用于所有团队。

找出问题所在是第一步；我们在<a href="../effective-troubleshooting/#chapter_troubleshooting">第 12 章 "<em>有效排除故障 "</em></a>中提供了一种结构化方法。

在事故发生时，人们往往会被肾上腺素所诱惑，开始临时应对。我们在<a href="../emergency-response/#chapter_emergency-response">第 13 章 "<em>应急响应</em></a>"中建议大家不要受这种诱惑，并在<a href="../managing-incidents/#chapter_managing-incidents">第 14 章 "<em>管理事故</em></a>"中提出建议，即有效管理事故应能降低其影响并限制因停机引发的焦虑。

事后分析和根本原因分析

<a id="idm46158849529416"></a><a id="idm46158849528456"></a>我们的目标是及时发现并手动解决服务中出现的令人兴奋的新问题；重复 "解决 "同样的问题是非常无聊的。事实上，这种心态是 SRE 理念与一些更传统的以运营为重点的环境之间的关键区别之一。 这一主题将在两章中探讨。

如<a href="../postmortem-culture/#chapter_postmortem-culture">第 15 章 "</a>复盘文化 "所述，建立无责的<a href="../postmortem-culture/#chapter_postmortem-culture"> <em>死</em></a>后<a href="../postmortem-culture/#chapter_postmortem-culture"> <em>文化</em></a>是了解出错之处（以及正确之处！）的第一步：<a href="../postmortem-culture/#chapter_postmortem-culture"> <em>从失败中学习</em></a>。

与此讨论相关，在<a href="../tracking-outages/#chapter_outalator">第 16 章 "<em>跟踪停机</em></a>"中，我们简要介绍了一种内部工具--停机跟踪器，它允许 SRE 团队跟踪最近的生产事故、事故原因以及针对事故采取的措施。

测试

<a id="idm46158849521992"></a>了解了容易出错的地方后，我们的下一步就是设法预防，因为一盎司的预防胜过一磅的治疗。  我们将在<a href="../testing-reliability/#chapter_testing">第 17 章 "<em>可靠性测试</em></a> <a href="../testing-reliability/#chapter_testing">"</a>中讨论如何更好地使用测试套件。

容量规划

<a id="idm46158849518296"></a><a id="idm46158849517336"></a>在<a href="../software-engineering-in-sre/#chapter_auxon">第 18 章 "<em>SRE 中的软件工程</em></a>"中，我们通过 Auxon 这一自动化容量规划工具，对 SRE 中的软件工程进行了案例研究。

当然，在进行容量规划后，负载平衡可确保我们正确使用已构建的容量。  我们将在<a href="../load-balancing-frontend/#chapter_load-balance-frontend">第 19 章 "<em>前端负载平衡</em>"</a>中讨论如何将服务请求发送到数据中心。然后，我们将在<a href="../load-balancing-datacenter/#chapter_load-balance-datacenter">第 20 章 "<em>数据中心的负载平衡 "</em></a>和<a href="../handling-overload/#chapter_load-balance-overload">第 21 章 "<em>处理过载</em></a> <a href="../handling-overload/#chapter_load-balance-overload">"</a>中继续讨论，这两章对于确保服务可靠性至关重要。

最后，在<a href="../addressing-cascading-failures/#chapter_cascading-failure">第 22 章 "<em>处理级联故障</em></a>"中，我们将提供处理级联故障的建议，无论是在系统设计中，还是在服务发生级联故障时。

发展

<a id="idm46158849507448"></a><a id="idm46158849506488"></a>谷歌网站可靠性工程方法的一个重要方面是，我们在公司内部开展了大量的大规模系统设计和软件工程工作。

在<a href="../managing-critical-state/#chapter_distributed-consensus">第 23 章 "<em>管理关键状态 "</em></a>中，我们将介绍分布式共识<a href="../managing-critical-state/#chapter_distributed-consensus"> <em>：</em></a>在第 23 章 "管理关键状态：<a href="../managing-critical-state/#chapter_distributed-consensus"> <em>实现可靠性的分布式共识</em></a>"中，我们将解释分布式共识，它（以 Paxos 的名义）是 Google 许多分布式系统的核心，包括我们的全球分布式 Cron 系统。在<a href="../distributed-periodic-scheduling/#chapter_reliable-cron">第 24 章 "<em>使用 Cron 的分布式定期调度 "</em></a>中，我们概述了一个可以扩展到整个数据中心甚至更广范围的系统，这绝非易事。

<a href="../data-processing-pipelines/#chapter_continuous-pipelines">第 25 章 "<em>数据处理管道</em></a>"讨论了数据处理管道的各种形式：从周期性运行的单次 MapReduce 作业到接近实时运行的系统。  不同的架构可能会带来令人惊讶和反直觉的挑战。

在<a href="../data-integrity/#chapter_data-integrity">第 26 章 "<em>数据完整性</em></a>"中，我们将介绍如何确保数据安全：在第 26 章 "<a href="../data-integrity/#chapter_data-integrity"> <em>数据完整性</em></a>：<a href="../data-integrity/#chapter_data-integrity"> <em>所读即所写</em></a>"<a href="../data-integrity/#chapter_data-integrity"> <em>中</em></a>，我们将介绍如何确保数据安全。

产品

<a id="idm46158849497304"></a>最后，在可靠性金字塔的顶端，我们发现自己已经拥有了一个可行的产品。在<a href="../reliable-product-launches/#chapter_launches">第 27 章 "<em>可靠的规模化产品发布</em></a>"中，我们将介绍谷歌如何进行可靠的规模化产品发布，以便从 "零日 "开始为用户提供最佳体验。

来自 Google SRE 的更多信息

<a id="idm46158849493656"></a><a id="idm46158849492696"></a><a id="idm46158849492008"></a>如前文所述，测试是很微妙的，执行不当会对整体稳定性产生很大影响。在 ACM 的一篇文章<a href="../bibliography/#Kri12">[Kri12]</a>中，我们介绍了谷歌如何在<em>全公司范围内</em>执行弹性测试，以确保在僵尸启示录或其他灾难来临时，我们有能力应对突发事件。

<a id="idm46158849489368"></a>能力规划通常被认为是一门黑暗的艺术，充满了预知未来的神秘电子表格，但能力规划却至关重要，正如<a href="../bibliography/#Hix15a">[Hix15a]</a>所说，要做好能力规划其实<em>并不需要</em>水晶球。

<a id="idm46158849486536"></a><a id="idm46158849485848"></a><a id="idm46158849484904"></a>最后，<a href="../bibliography/#War14">[War14]</a> 详细介绍了一种有趣的企业网络安全新方法，即用设备和用户凭证取代特权内网。在基础设施层面的 SRE 推动下，当你创建下一个网络时，这绝对是一个值得牢记的方法。

## 脚注 {#footnotes}

<a id="idm46158849552040"></a>

<sup><a href="#idm46158849552040-marker">1</a></sup>Mikey 于 2014 年夏天离开谷歌，成为美国数字服务（<a href="https://www.usds.gov"><em>https://www.usds.gov）</em></a>的首任管理员，该机构（部分）旨在将 SRE 原则和实践引入美国政府的 IT 系统。
