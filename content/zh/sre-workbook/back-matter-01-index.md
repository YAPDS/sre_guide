{
  "title": "索引",
  "heading": "索引",
  "weight": 36,
  "translationKey": "sre-workbook/back-matter-01-index",
  "source": "https://learning.oreilly.com/library/view/the-site-reliability/9781492029496/ix01.html",
  "previous": "appendix-c-results-of-postmortem-analysis",
  "following": "back-matter-02-about-the-editors"
}

> **机器翻译**：本页为机器翻译初稿，部分内容已校订。

<!-- English original
# Index
-->

<!-- English original
<a id="ref-idm140087951355568"></a>
-->

<a id="ref-idm140087951355568"></a>

<!-- English original
<a id="sec-1"></a>
-->

<a id="sec-1"></a>

<!-- English original
## A
-->

## A

<!-- English original
- abandoned phase (service lifecycle), SRE engagement in, [Phase 6: Abandoned](18-sre-engagement-model.md#ref-idm140087952730448)
- Abuse SRE and Common Abuse Tool (CAT) teams, Ares case study, [Case Study 1: Ares](18-sre-engagement-model.md#ref-ix_AbuseSRECAT)-[Case Study 1: Ares](18-sre-engagement-model.md#ref-idm140087952467152)
- access control policies for data processing pipelines, [Adhere to Access Control and Security Policies](13-data-processing-pipelines.md#ref-idm140087954418624)
- accidents, view in DevOps, [Accidents Are Normal](01-how-sre-relates-to-devops.md#ref-idm140087959331504)
- ACM Queue article on Canary Analysis service, [Conclusion](14-configuration-design-and-best-practices.md#ref-idm140087953774688)
- action items in postmortems, [Key action item characteristics missing](10-postmortem-culture-learning-from-failure.md#ref-idm140087955825536)

  - gamification of postmortem action items, [Gamification](10-postmortem-culture-learning-from-failure.md#ref-idm140087955456368)
  - in good postmortem example, [Clarity](10-postmortem-culture-learning-from-failure.md#ref-idm140087955550048)

    - blamelessness of, [Blamelessness](10-postmortem-culture-learning-from-failure.md#ref-idm140087955522736)
    - concrete action items, [Concrete action items](10-postmortem-culture-learning-from-failure.md#ref-idm140087955543584)
  - monitoring tool for, [Postmortem follow-up](10-postmortem-culture-learning-from-failure.md#ref-idm140087955333408)
  - rewarding closeout of, [Reward action item closeout](10-postmortem-culture-learning-from-failure.md#ref-idm140087955474560)
- active development phase (service lifecycle), SRE engagement in, [Phase 2: Active Development](18-sre-engagement-model.md#ref-idm140087952761648)
- ADKAR, [The Prosci ADKAR Model](21-organizational-change-management-in-sre.md#ref-idm140087951728816), [Background](21-organizational-change-management-in-sre.md#ref-idm140087951618640)

  - (see also Prosci ADKAR model)
- AdMob and AdSense systems, [What we decided to do](07-simplicity.md#ref-idm140087956913520)
- AdWords NALSD example, [AdWords Example](12-introducing-non-abstract-large-system-design.md#ref-ix_AdWd)-[Evaluation](12-introducing-non-abstract-large-system-design.md#ref-idm140087954691856)

  - design process, [Design Process](12-introducing-non-abstract-large-system-design.md#ref-idm140087954959264)
  - distributed system, [Distributed System](12-introducing-non-abstract-large-system-design.md#ref-ix_AdWdds)-[Evaluation](12-introducing-non-abstract-large-system-design.md#ref-idm140087954695120)

    - LogJoiner, [LogJoiner](12-introducing-non-abstract-large-system-design.md#ref-idm140087954849184)
    - MapReduce, evaluating, [MapReduce](12-introducing-non-abstract-large-system-design.md#ref-idm140087954860624)
  - initial requirements, [Initial Requirements](12-introducing-non-abstract-large-system-design.md#ref-idm140087954935984)
  - running application on one machine, [One Machine](12-introducing-non-abstract-large-system-design.md#ref-idm140087954919696)
  - scaling resources for parsing logs, [Calculations](12-introducing-non-abstract-large-system-design.md#ref-idm140087954896800)
- alerts

  - alert suppression, [Alerts](04-monitoring.md#ref-idm140087958197232)
  - alerting on SLOs, [Alerting on SLOs](05-alerting-on-slos.md#ref-ix_alrtSLO)-[Conclusion](05-alerting-on-slos.md#ref-idm140087957605648)

    - burn rate for error budgets, [4: Alert on Burn Rate](05-alerting-on-slos.md#ref-idm140087957860272)
    - considerations in, [Alerting Considerations](05-alerting-on-slos.md#ref-idm140087957955712)
    - increased alert window, [2: Increased Alert Window](05-alerting-on-slos.md#ref-idm140087957904096)
    - incrementing alert duration, [3: Incrementing Alert Duration](05-alerting-on-slos.md#ref-idm140087957878288)
    - low-traffic services and error budget alerting, [Low-Traffic Services and Error Budget Alerting](05-alerting-on-slos.md#ref-ix_alrtSLOlow)-[Extreme Availability Goals](05-alerting-on-slos.md#ref-idm140087957672032)
    - making sure alerting is scalable, [Alerting at Scale](05-alerting-on-slos.md#ref-idm140087957656016)
    - multiple burn rate alarms, [5: Multiple Burn Rate Alerts](05-alerting-on-slos.md#ref-idm140087957813648)
    - multiwindow, multi-burn-rate alerts, [6: Multiwindow, Multi-Burn-Rate Alerts](05-alerting-on-slos.md#ref-idm140087957769472)
    - services with extreme availability goals, [Extreme Availability Goals](05-alerting-on-slos.md#ref-idm140087957663248)
    - target error rate ࣙ SLO threshold, [1: Target Error Rate ≥ SLO Threshold](05-alerting-on-slos.md#ref-idm140087957932880)
  - contributors to high pager load, [Pager load inputs](08-on-call.md#ref-idm140087956613104)
  - paging alerts, defining thresholds for, [Alerting](08-on-call.md#ref-idm140087956485456)
  - provided by monitoring system, [Alerts](04-monitoring.md#ref-idm140087958207248)

    - in metrics-based and logs-based systems, [Sources of Monitoring Data](04-monitoring.md#ref-idm140087958177488)
  - separating alerting in monitoring systems, [Prefer Loose Coupling](04-monitoring.md#ref-idm140087958091552)
  - testing alerting logic in monitoring system, [Testing Alerting Logic](04-monitoring.md#ref-idm140087957988000)
  - using good alerts and consoles to identify cause of pages, [Identification delay](08-on-call.md#ref-idm140087956525008)
- analysis of postmortems, [Postmortem analysis](10-postmortem-culture-learning-from-failure.md#ref-idm140087955325360), [Results of Postmortem Analysis](appendix-c-results-of-postmortem-analysis.md#ref-idm140087951384416)
- animated (undesirable) language in postmortems, [Animated language](10-postmortem-culture-learning-from-failure.md#ref-idm140087955798944)
- anycast, [Google Cloud Load Balancing](11-managing-load.md#ref-idm140087955280576)

  - stabilized, implementation of, [Stabilized anycast](11-managing-load.md#ref-idm140087955262320)
- APIs

  - availability and latency for API calls, Home Depot case study, [Availability and latency for API calls](03-slo-engineering-case-studies.md#ref-idm140087958393168)
  - availability and latency SLIs, [API and HTTP server availability and latency](02-implementing-slos.md#ref-idm140087958927920)
  - case study, end-to-end API simplicity, [Background](07-simplicity.md#ref-idm140087956969920)
  - machine consumable, [Everything Important Eventually Becomes a Platform](19-sre-reaching-beyond-your-walls.md#ref-idm140087952392960)
  - proposed SLOs for the API, [Using the SLIs to Calculate Starter SLOs](02-implementing-slos.md#ref-idm140087958844192)
- application errors in data processing pipeline, [Pipeline application or configuration](13-data-processing-pipelines.md#ref-idm140087954174608)
- Application Readiness Reviews (ARRs), [Aligning Goals](18-sre-engagement-model.md#ref-idm140087952684464)
- architecture and design phase (service lifecycle), SRE engagement in, [Phase 1: Architecture and Design](18-sre-engagement-model.md#ref-idm140087952772480)
- architecture and design, SRE team partnering on, [Partnering on architecture](20-sre-team-lifecycles.md#ref-idm140087952018752)
- architectures (opaque), troubleshooting for, [Troubleshooting for Opaque Architectures](06-eliminating-toil.md#ref-idm140087957487040)
- artificial load generation, [Artificial Load Generation](16-canarying-releases.md#ref-idm140087953091264)
- aspirational SLOs, [Improving the Quality of Your SLO](02-implementing-slos.md#ref-idm140087958701136)
- authoring of postmortems, including all participants in, [Include all incident participants in postmortem authoring](10-postmortem-culture-learning-from-failure.md#ref-idm140087955486224)
- autohealing, [Handling Unhealthy Machines](11-managing-load.md#ref-idm140087955103584)
- automated builds, [Release Engineering Principles](16-canarying-releases.md#ref-idm140087953340976)
- automated health checking, [New bugs](08-on-call.md#ref-idm140087956549952)
- automation

  - archiving and migration, in filer-backed home directory decommissioning, [Archiving and migration automation](06-eliminating-toil.md#ref-idm140087957078896)
  - assessing risks of, [Assess Risk Within Automation](06-eliminating-toil.md#ref-idm140087957396384)
  - automating this year’s job away, [Automate This Year’s Job Away](01-how-sre-relates-to-devops.md#ref-idm140087959260176)
  - automating toil response, [Automate Toil Response](06-eliminating-toil.md#ref-idm140087957390016)
  - increasing uniformity in production environment, [Increase Uniformity](06-eliminating-toil.md#ref-idm140087957411120)
  - measuring effectiveness of automated tasks, [Use Feedback to Improve](06-eliminating-toil.md#ref-idm140087957374528)
  - partial automation with human-backed interfaces, [Start with Human-Backed Interfaces](06-eliminating-toil.md#ref-idm140087957442368), [Start with human-backed interfaces](06-eliminating-toil.md#ref-idm140087957054656)
  - using to reduce toil in datacenter, case study, [Case Study 1: Reducing Toil in the Datacenter with Automation](06-eliminating-toil.md#ref-ix_autocase)-[Think holistically](06-eliminating-toil.md#ref-idm140087957178832)
- autoscaling, [Autoscaling](11-managing-load.md#ref-ix_autosc)-[Avoiding Traffic Imbalance](11-managing-load.md#ref-idm140087955060960)

  - avoiding overloading backends, [Avoiding Overloading Backends](11-managing-load.md#ref-idm140087955069088)
  - avoiding traffic imbalance, [Avoiding Traffic Imbalance](11-managing-load.md#ref-idm140087955056864)
  - configuring conservatively, [Configuring Conservatively](11-managing-load.md#ref-idm140087955087312)
  - handling unhealthy machines, [Handling Unhealthy Machines](11-managing-load.md#ref-idm140087955116016)
  - implementing for data processing pipelines, [Implement Autoscaling and Resource Planning](13-data-processing-pipelines.md#ref-idm140087954436192)
  - in Spotify case study, [Capacity planning](13-data-processing-pipelines.md#ref-idm140087954017248)
  - including kill switches and manual overrides, [Including Kill Switches and Manual Overrides](11-managing-load.md#ref-idm140087955073888)
  - load-based, using with load balancing, [Combining Strategies to Manage Load](11-managing-load.md#ref-idm140087955062192)
  - load-based, using with load shedding, [Combining Strategies to Manage Load](11-managing-load.md#ref-idm140087955047696)
  - setting constraints on the autoscaler, [Setting Constraints](11-managing-load.md#ref-idm140087955082832)
  - using with load balancing and load shedding, precautions with, [Lessons learned](11-managing-load.md#ref-idm140087955016992)
  - working with stateful systems, [Working with Stateful Systems](11-managing-load.md#ref-idm140087955101376)
- availability

  - alerting on services with extreme availability goals, [Extreme Availability Goals](05-alerting-on-slos.md#ref-idm140087957660784)
  - during canary deployment, [Minimizing Risk to SLOs and the Error Budget](16-canarying-releases.md#ref-idm140087953211168)
  - Evernote’s goal for, [Introduction of SLOs: A Journey in Progress](03-slo-engineering-case-studies.md#ref-idm140087958536560)
  - factoring dependencies into, [Troubleshooting for Opaque Architectures](06-eliminating-toil.md#ref-idm140087957479664)
  - for API calls, SLOs in Home Depot case study, [Availability and latency for API calls](03-slo-engineering-case-studies.md#ref-idm140087958391840)
  - grouping request types into buckets of similar availability requirements, [Alerting at Scale](05-alerting-on-slos.md#ref-idm140087957650176)
  - high availability with GCLB, [GCLB: High Availability](11-managing-load.md#ref-idm140087955195136)
- availability SLI, [A Worked Example](02-implementing-slos.md#ref-idm140087958972768)

  - API and HTTP server availability, [API and HTTP server availability and latency](02-implementing-slos.md#ref-idm140087958924576)
  - measuring availability with health-checking handler, [Improving the Quality of Your SLO](02-implementing-slos.md#ref-idm140087958703408)
-->

- 废弃阶段（服务生命周期），SRE 参与， [阶段六：停止维护](18-sre-engagement-model.md#ref-idm140087952730448)
- Abuse SRE 团队和通用滥用防范工具（CAT）团队，Ares 案例研究， [案例一：Ares](18-sre-engagement-model.md#ref-ix_AbuseSRECAT)-[案例一：Ares](18-sre-engagement-model.md#ref-idm140087952467152)
- 数据处理流水线的访问控制策略， [遵守访问控制和安全策略](13-data-processing-pipelines.md#ref-idm140087954418624)
- DevOps 如何看待事故， [意外在所难免](01-how-sre-relates-to-devops.md#ref-idm140087959331504)
- 《ACM Queue》关于金丝雀分析服务的文章， [结语](14-configuration-design-and-best-practices.md#ref-idm140087953774688)
- 事后复盘中的行动项， [行动项缺少关键信息](10-postmortem-culture-learning-from-failure.md#ref-idm140087955825536)

  - 事后复盘行动项的游戏化， [游戏化](10-postmortem-culture-learning-from-failure.md#ref-idm140087955456368)
  - 优秀复盘示例中的行动项， [表述清晰](10-postmortem-culture-learning-from-failure.md#ref-idm140087955550048)

    - 不指责任何人， [不指责任何人](10-postmortem-culture-learning-from-failure.md#ref-idm140087955522736)
    - 具体行动项， [行动项具体](10-postmortem-culture-learning-from-failure.md#ref-idm140087955543584)
  - 监控工具， [复盘后续跟进](10-postmortem-culture-learning-from-failure.md#ref-idm140087955333408)
  - 奖励收盘， [奖励落实行动项的团队和个人](10-postmortem-culture-learning-from-failure.md#ref-idm140087955474560)
- 积极开发阶段（服务生命周期），SRE 参与， [阶段二：积极开发](18-sre-engagement-model.md#ref-idm140087952761648)
- 阿德卡尔， [Prosci ADKAR 模型](21-organizational-change-management-in-sre.md#ref-idm140087951728816), [背景](21-organizational-change-management-in-sre.md#ref-idm140087951618640)

  - （另见 Prosci Adkar 模型）
- AdMob 和 AdSense 系统 [我们的方案](07-simplicity.md#ref-idm140087956913520)
- AdWords NALSD 示例， [AdWords 示例](12-introducing-non-abstract-large-system-design.md#ref-ix_AdWd)-[评估](12-introducing-non-abstract-large-system-design.md#ref-idm140087954691856)

  - 设计过程， [设计过程](12-introducing-non-abstract-large-system-design.md#ref-idm140087954959264)
  - 分布式系统， [分布式系统](12-introducing-non-abstract-large-system-design.md#ref-ix_AdWdds)-[评估](12-introducing-non-abstract-large-system-design.md#ref-idm140087954695120)

    - 登录器， [LogJoiner](12-introducing-non-abstract-large-system-design.md#ref-idm140087954849184)
    - MapReduce，评估， [MapReduce](12-introducing-non-abstract-large-system-design.md#ref-idm140087954860624)
  - 初期要求， [初始需求](12-introducing-non-abstract-large-system-design.md#ref-idm140087954935984)
  - 在一台机器上运行应用程序， [单机方案](12-introducing-non-abstract-large-system-design.md#ref-idm140087954919696)
  - 用于解析日志的扩展资源， [计算能力](12-introducing-non-abstract-large-system-design.md#ref-idm140087954896800)
- 告警

  - 告警抑制， [告警](04-monitoring.md#ref-idm140087958197232)
  - 在 SLO 上发出告警， [SLO 上的告警](05-alerting-on-slos.md#ref-ix_alrtSLO)-[结语](05-alerting-on-slos.md#ref-idm140087957605648)

    - 错误预算的错误预算消耗速率， [方法四：按错误预算消耗速率告警](05-alerting-on-slos.md#ref-idm140087957860272)
    - 考虑在内， [设计告警时的考量](05-alerting-on-slos.md#ref-idm140087957955712)
    - 增加告警窗口， [方法二：延长告警窗口](05-alerting-on-slos.md#ref-idm140087957904096)
    - 增加告警持续时间， [方法三：增加触发告警所需的持续时间](05-alerting-on-slos.md#ref-idm140087957878288)
    - 低流量服务和错误预算告警， [低流量服务与错误预算告警](05-alerting-on-slos.md#ref-ix_alrtSLOlow)-[极高的可用性目标](05-alerting-on-slos.md#ref-idm140087957672032)
    - 确保告警是可扩展的， [大规模告警管理](05-alerting-on-slos.md#ref-idm140087957656016)
    - 多个错误预算消耗速率报警器， [方法五：按多档消耗速率告警](05-alerting-on-slos.md#ref-idm140087957813648)
    - 多窗口，多错误预算消耗速率告警， [方法六：结合多个窗口和多档消耗速率告警](05-alerting-on-slos.md#ref-idm140087957769472)
    - 具有极端可用性目标的服务， [极高的可用性目标](05-alerting-on-slos.md#ref-idm140087957663248)
    - 目标错误率ࣙ SLO 阈值， [方法一：目标错误率 ≥ SLO 阈值](05-alerting-on-slos.md#ref-idm140087957932880)
  - 高值班告警负荷的贡献者， [影响告警负荷的因素](08-on-call.md#ref-idm140087956613104)
  - 值班告警，定义阈值， [告警](08-on-call.md#ref-idm140087956485456)
  - 由监控系统提供， [告警](04-monitoring.md#ref-idm140087958207248)

    - 在基于指标和基于日志的系统中， [监控数据来源](04-monitoring.md#ref-idm140087958177488)
  - 在监控系统中分离告警， [优先采用松耦合设计](04-monitoring.md#ref-idm140087958091552)
  - 在监控系统中测试告警逻辑， [测试告警逻辑](04-monitoring.md#ref-idm140087957988000)
  - 使用良好的告警和控制台来识别值班告警的原因， [识别耗时](08-on-call.md#ref-idm140087956525008)
- 事后复盘的分析 [分析复盘报告](10-postmortem-culture-learning-from-failure.md#ref-idm140087955325360), [事后复盘分析结果](appendix-c-results-of-postmortem-analysis.md#ref-idm140087951384416)
- 事后复盘中的动画（不良）语言， [措辞情绪化](10-postmortem-culture-learning-from-failure.md#ref-idm140087955798944)
- 任播， [Google Cloud 负载均衡](11-managing-load.md#ref-idm140087955280576)

  - 稳定，实施， [稳定化任播](11-managing-load.md#ref-idm140087955262320)
- 蜜蜂

  - API 调用、家得宝案例研究的可用性和延迟 [API 调用的可用性和延迟](03-slo-engineering-case-studies.md#ref-idm140087958393168)
  - 可用性和延迟 SLI， [API 和 HTTP 服务器的可用性与延迟](02-implementing-slos.md#ref-idm140087958927920)
  - 案例研究，端到端 API 简单性， [背景](07-simplicity.md#ref-idm140087956969920)
  - 机器耗材， [重要的系统最终都会成为平台](19-sre-reaching-beyond-your-walls.md#ref-idm140087952392960)
  - API 的拟议 SLO， [根据 SLI 设定初始 SLO](02-implementing-slos.md#ref-idm140087958844192)
- 数据处理流水线中的应用程序错误， [流水线应用程序或配置](13-data-processing-pipelines.md#ref-idm140087954174608)
- 申请准备审查（ARRs）， [统一目标](18-sre-engagement-model.md#ref-idm140087952684464)
- 架构和设计阶段（服务生命周期），SRE 参与， [阶段一：架构与设计](18-sre-engagement-model.md#ref-idm140087952772480)
- 架构与设计，SRE 团队合作， [共同设计架构](20-sre-team-lifecycles.md#ref-idm140087952018752)
- 架构（不透明），故障排查， [在不透明的架构中排查故障](06-eliminating-toil.md#ref-idm140087957487040)
- 人工负荷生成， [生成模拟负载](16-canarying-releases.md#ref-idm140087953091264)
- 有抱负的 SLO， [提高 SLO 的质量](02-implementing-slos.md#ref-idm140087958701136)
- 事后复盘的创作，包括所有参与者， [让所有参与事件处理的人共同撰写复盘报告](10-postmortem-culture-learning-from-failure.md#ref-idm140087955486224)
- 自动修复， [处理不健康的机器](11-managing-load.md#ref-idm140087955103584)
- 自动化构建， [发布工程原则](16-canarying-releases.md#ref-idm140087953340976)
- 自动健康检查， [新增缺陷](08-on-call.md#ref-idm140087956549952)
- 自动化

  - 归档和迁移，在 filer 支持的主目录退役中， [自动归档与迁移](06-eliminating-toil.md#ref-idm140087957078896)
  - 评估风险， [评估自动化风险](06-eliminating-toil.md#ref-idm140087957396384)
  - 自动化今年的工作， [让自动化接手今年的工作](01-how-sre-relates-to-devops.md#ref-idm140087959260176)
  - 自动化琐碎事务响应， [自动处理琐碎事务](06-eliminating-toil.md#ref-idm140087957390016)
  - 在生产环境中不断提高统一性 [提高一致性](06-eliminating-toil.md#ref-idm140087957411120)
  - 测量自动化任务的有效性， [根据反馈改进](06-eliminating-toil.md#ref-idm140087957374528)
  - 人工界面的部分自动化， [从人工处理的接口起步](06-eliminating-toil.md#ref-idm140087957442368), [从人工处理的接口起步](06-eliminating-toil.md#ref-idm140087957054656)
  - 用于减少数据中心的琐碎事务，案例研究， [案例一：通过自动化减少数据中心的琐碎事务](06-eliminating-toil.md#ref-ix_autocase)-[从全局考虑问题](06-eliminating-toil.md#ref-idm140087957178832)
- 自动扩缩容， [自动扩缩容](11-managing-load.md#ref-ix_autosc)-[避免流量分布不均](11-managing-load.md#ref-idm140087955060960)

  - 避免后端超载， [防止后端过载](11-managing-load.md#ref-idm140087955069088)
  - 避免流量不平衡， [避免流量分布不均](11-managing-load.md#ref-idm140087955056864)
  - 保守地配置 [采用保守的配置](11-managing-load.md#ref-idm140087955087312)
  - 处理不健康的机器， [处理不健康的机器](11-managing-load.md#ref-idm140087955116016)
  - 实施数据处理流水线， [实施自动扩缩容与资源规划](13-data-processing-pipelines.md#ref-idm140087954436192)
  - 在 Spotify 案例研究中， [容量规划](13-data-processing-pipelines.md#ref-idm140087954017248)
  - 包括终止开关和手动覆盖， [提供紧急停用开关和人工干预机制](11-managing-load.md#ref-idm140087955073888)
  - 基于负载的，与负载均衡一起使用， [结合多种策略管理负载](11-managing-load.md#ref-idm140087955062192)
  - 基于负载的，用于减载， [结合多种策略管理负载](11-managing-load.md#ref-idm140087955047696)
  - 在自动扩缩容器上设置约束， [设定约束](11-managing-load.md#ref-idm140087955082832)
  - 与负载均衡和减载、注意事项一起使用， [经验教训](11-managing-load.md#ref-idm140087955016992)
  - 使用有状态系统， [管理有状态系统](11-managing-load.md#ref-idm140087955101376)
- 可用性

  - 提醒具有极端可用性目标的服务， [极高的可用性目标](05-alerting-on-slos.md#ref-idm140087957660784)
  - 在金丝雀部署期间， [尽量降低违反 SLO 和耗尽错误预算的风险](16-canarying-releases.md#ref-idm140087953211168)
  - Evernote 的目标， [引入 SLO 的历程](03-slo-engineering-case-studies.md#ref-idm140087958536560)
  - 将依赖关系分解为 [在不透明的架构中排查故障](06-eliminating-toil.md#ref-idm140087957479664)
  - 对于 API 调用，在 Home Depot 案例研究中的 SLO， [API 调用的可用性和延迟](03-slo-engineering-case-studies.md#ref-idm140087958391840)
  - 将请求类型分组到类似可用性要求的存储桶中， [大规模告警管理](05-alerting-on-slos.md#ref-idm140087957650176)
  - GCLB 的高可用性， [GCLB：高可用性](11-managing-load.md#ref-idm140087955195136)
- 可用性 [完整示例](02-implementing-slos.md#ref-idm140087958972768)

  - API 和 HTTP 服务器的可用性， [API 和 HTTP 服务器的可用性与延迟](02-implementing-slos.md#ref-idm140087958924576)
  - 通过健康检查处理程序测量可用性， [提高 SLO 的质量](02-implementing-slos.md#ref-idm140087958703408)

<!-- English original
<a id="sec-2"></a>
-->

<a id="sec-2"></a>

<!-- English original
## B
-->

## B

<!-- English original
- backend services, avoiding overloading in autoscaling, [Avoiding Overloading Backends](11-managing-load.md#ref-idm140087955067328)
- balance between on-call and project work for SREs, [Recap of “Being On-Call” Chapter of First SRE Book](08-on-call.md#ref-idm140087956795328)
- baseline of a functional team, [Reducing Overload and Restoring Team Health](17-identifying-and-recovering-from-overload.md#ref-idm140087952830944)
- Beyond Corp network security protocol, [Problem Statement](06-eliminating-toil.md#ref-idm140087957139200)
- BGP (Border Gateway Protocol), [Anycast](11-managing-load.md#ref-idm140087955276176)
- blameful language, mitigating damage of, [Failing to reinforce the culture](10-postmortem-culture-learning-from-failure.md#ref-idm140087955418928)
- blameless language, [Use blameless language](10-postmortem-culture-learning-from-failure.md#ref-idm140087955492112)
- blameless postmortems, [Compare and Contrast](01-how-sre-relates-to-devops.md#ref-idm140087959204832), [It’s Better to Fix It Yourself; Don’t Blame Someone Else](01-how-sre-relates-to-devops.md#ref-idm140087959166800), [Postmortem Culture: Learning from Failure](10-postmortem-culture-learning-from-failure.md#ref-idm140087955941392)

  - (see also postmortems)
  - blamelessness in good postmortem example, [Blamelessness](10-postmortem-culture-learning-from-failure.md#ref-idm140087955528272)
  - modeling and enforcing blameless behavior, [Model and Enforce Blameless Behavior](10-postmortem-culture-learning-from-failure.md#ref-idm140087955496704)
  - responding to culture failures in, [Respond to Postmortem Culture Failures](10-postmortem-culture-learning-from-failure.md#ref-idm140087955428512)
- blue/green deployment, [Blue/Green Deployment](16-canarying-releases.md#ref-idm140087953096832)
- boiling the frog, [Vigilance](08-on-call.md#ref-idm140087956413568)
- Borg, [Background](07-simplicity.md#ref-idm140087956950736)
- breaks (long-term) in on-call scheduling, [Plan for long-term breaks](08-on-call.md#ref-idm140087956355568)
- Bridges Transition Model, [Emotion-Based Models](21-organizational-change-management-in-sre.md#ref-idm140087951721904), [How These Theories Apply to SRE](21-organizational-change-management-in-sre.md#ref-idm140087951691376)
- bucketing, using with SLIs, [Grading Interaction Importance](02-implementing-slos.md#ref-idm140087958631520)
- bugs

  - bug tracking systems, [Data quality](08-on-call.md#ref-idm140087956427328)
  - new bugs in production environment, [New bugs](08-on-call.md#ref-idm140087956582512)
  - preexisting bugs in production environment, [Preexisting bugs](08-on-call.md#ref-idm140087956601376)
  - tracking new bugs in production, [New bugs](08-on-call.md#ref-idm140087956542784)
- burn rate (error budgets)

  - alerting on, [4: Alert on Burn Rate](05-alerting-on-slos.md#ref-idm140087957856816)
  - multiple alerts on, [5: Multiple Burn Rate Alerts](05-alerting-on-slos.md#ref-idm140087957809856)
  - multiwindow multi-burn-rate alerts, [6: Multiwindow, Multi-Burn-Rate Alerts](05-alerting-on-slos.md#ref-idm140087957769744)
- business intelligence, [Data Analytics](13-data-processing-pipelines.md#ref-idm140087954635776)
- business priorities, communicating between SRE and developer teams, [Communicating Business and Production Priorities](18-sre-engagement-model.md#ref-idm140087952714064)
- business processes producing toil, [Business Processes](06-eliminating-toil.md#ref-idm140087957526208)

  - questioning, [Challenge assumptions and retire expensive business processes](06-eliminating-toil.md#ref-idm140087957060976)
-->

- 后端服务，避免自动扩缩容中的过载， [防止后端过载](11-managing-load.md#ref-idm140087955067328)
- SRE 的值班和项目工作之间的平衡， [回顾《站点可靠性工程》中的值班一章](08-on-call.md#ref-idm140087956795328)
- 一个功能团队的基线， [减轻过载，恢复团队健康](17-identifying-and-recovering-from-overload.md#ref-idm140087952830944)
- 超越公司网络安全协议， [问题描述](06-eliminating-toil.md#ref-idm140087957139200)
- BGP（边界网关协议）， [任播](11-managing-load.md#ref-idm140087955276176)
- 可恶的语言，减轻损害， [未能持续巩固复盘文化](10-postmortem-culture-learning-from-failure.md#ref-idm140087955418928)
- 不指责的语言， [措辞避免指责](10-postmortem-culture-learning-from-failure.md#ref-idm140087955492112)
- 不指责的复盘， [异同对比](01-how-sre-relates-to-devops.md#ref-idm140087959204832), [主动解决问题，避免指责他人](01-how-sre-relates-to-devops.md#ref-idm140087959166800), [事后复盘文化：从失败中学习](10-postmortem-culture-learning-from-failure.md#ref-idm140087955941392)

  - （另见事后复盘）
  - 在良好的事后复盘示例中不指责任何人， [不指责任何人](10-postmortem-culture-learning-from-failure.md#ref-idm140087955528272)
  - 建模和执行不指责的行为， [以身作则，落实不指责的原则](10-postmortem-culture-learning-from-failure.md#ref-idm140087955496704)
  - 应对文化中的失败， [应对复盘文化中的问题](10-postmortem-culture-learning-from-failure.md#ref-idm140087955428512)
- 蓝/绿部署， [蓝绿部署](16-canarying-releases.md#ref-idm140087953096832)
- 煮青蛙， [警觉性](08-on-call.md#ref-idm140087956413568)
- Borg [背景](07-simplicity.md#ref-idm140087956950736)
- 在值班调度中的中断（长期）， [为长期休假做好准备](08-on-call.md#ref-idm140087956355568)
- 桥梁过渡模型， [基于情绪的模型](21-organizational-change-management-in-sre.md#ref-idm140087951721904), [这些理论如何应用于 SRE](21-organizational-change-management-in-sre.md#ref-idm140087951691376)
- 与 SLI 配合使用， [按重要性划分交互等级](02-implementing-slos.md#ref-idm140087958631520)
- 疯狂

  - 错误跟踪系统， [数据质量](08-on-call.md#ref-idm140087956427328)
  - 生产环境中的新错误， [新增缺陷](08-on-call.md#ref-idm140087956582512)
  - 生产环境中预先存在的错误， [已有缺陷](08-on-call.md#ref-idm140087956601376)
  - 跟踪生产中的新错误， [新增缺陷](08-on-call.md#ref-idm140087956542784)
- 错误预算消耗速率（错误预算）

  - 告警， [方法四：按错误预算消耗速率告警](05-alerting-on-slos.md#ref-idm140087957856816)
  - 多个告警开启， [方法五：按多档消耗速率告警](05-alerting-on-slos.md#ref-idm140087957809856)
  - 多窗口多错误预算消耗速率告警， [方法六：结合多个窗口和多档消耗速率告警](05-alerting-on-slos.md#ref-idm140087957769744)
- 商业智能， [数据分析](13-data-processing-pipelines.md#ref-idm140087954635776)
- 业务优先级，在 SRE 和开发人员团队之间进行通信， [沟通业务和生产运维的优先事项](18-sre-engagement-model.md#ref-idm140087952714064)
- 生产琐碎事务的业务流程， [业务流程](06-eliminating-toil.md#ref-idm140087957526208)

  - 提问， [质疑既有假设，淘汰成本高昂的业务流程](06-eliminating-toil.md#ref-idm140087957060976)

<!-- English original
<a id="sec-3"></a>
-->

<a id="sec-3"></a>

<!-- English original
## C
-->

## C

<!-- English original
- calculations support (monitoring systems), [Calculations](04-monitoring.md#ref-idm140087958215392)
- CALMS (Culture, Automation, Lean, Measurement, and Sharing), [Background on DevOps](01-how-sre-relates-to-devops.md#ref-idm140087959343664)
- canarying releases, [Identification delay](08-on-call.md#ref-idm140087956520928), [Canarying Releases](16-canarying-releases.md#ref-ix_canrel)-[Conclusion](16-canarying-releases.md#ref-idm140087953071216)

  - balancing release velocity and reliability, [Balancing Release Velocity and Reliability](16-canarying-releases.md#ref-idm140087953307920)
  - canary implementation, [Canary Implementation](16-canarying-releases.md#ref-ix_canrelimpl)-[Choosing a Canary Population and Duration](16-canarying-releases.md#ref-idm140087953197440)

    - choosing canary population and duration, [Choosing a Canary Population and Duration](16-canarying-releases.md#ref-idm140087953202496)
    - minimizing risk to SLOs and error budget, [Minimizing Risk to SLOs and the Error Budget](16-canarying-releases.md#ref-idm140087953217872)
  - canarying, defined, [What Is Canarying?](16-canarying-releases.md#ref-idm140087953285744)
  - dependencies and isolation, [Dependencies and Isolation](16-canarying-releases.md#ref-idm140087953139904)
  - for data processing pipeline, [Canarying](13-data-processing-pipelines.md#ref-idm140087954482640)
  - in noninteractive systems, [Canarying in Noninteractive Systems](16-canarying-releases.md#ref-idm140087953132944)
  - related concepts, [Related Concepts](16-canarying-releases.md#ref-idm140087953104112)

    - artificial load generation, [Artificial Load Generation](16-canarying-releases.md#ref-idm140087953091536)
    - blue/green deployment, [Blue/Green Deployment](16-canarying-releases.md#ref-idm140087953102160)
    - traffic teeing, [Traffic Teeing](16-canarying-releases.md#ref-idm140087953080656)
  - release engineering and canarying, [Release Engineering and Canarying](16-canarying-releases.md#ref-idm140087953286464)

    - example setup, [Our Example Setup](16-canarying-releases.md#ref-idm140087953261504)
    - requirements of canary process, [Requirements of a Canary Process](16-canarying-releases.md#ref-idm140087953270848)
  - release engineering principles, [Release Engineering Principles](16-canarying-releases.md#ref-ix_canrelreprin)-[Balancing Release Velocity and Reliability](16-canarying-releases.md#ref-idm140087953311616)
  - requirements on monitoring data, [Requirements on Monitoring Data](16-canarying-releases.md#ref-idm140087953127200)
  - roll forward deployment vs. simple canary deployment, [A Roll Forward Deployment Versus a Simple Canary Deployment](16-canarying-releases.md#ref-ix_canrelrollfwd)-[Canary Implementation](16-canarying-releases.md#ref-idm140087953233200)
  - selecting and evaluating metrics, [Selecting and Evaluating Metrics](16-canarying-releases.md#ref-ix_canrelmtr)-[Use a Gradual Canary for Better Metric Selection](16-canarying-releases.md#ref-idm140087953150688)

    - before/after evaluation, riskiness of, [Before/After Evaluation Is Risky](16-canarying-releases.md#ref-idm140087953166592)
    - metrics indicating problems, [Metrics Should Indicate Problems](16-canarying-releases.md#ref-idm140087953177584)
    - representative and attributable metrics, [Metrics Should Be Representative and Attributable](16-canarying-releases.md#ref-idm140087953154384)
    - using gradual canary for better metric selection, [Use a Gradual Canary for Better Metric Selection](16-canarying-releases.md#ref-idm140087953144608)
  - separating components that change at different rates, [Balancing Release Velocity and Reliability](16-canarying-releases.md#ref-idm140087953295456)
  - with GCLB, [GCLB: High Availability](11-managing-load.md#ref-idm140087955192272)
- capacity planning, [Cost Engineering and Capacity Planning](06-eliminating-toil.md#ref-idm140087957500528)

  - for data processing pipeline, [Implement Autoscaling and Resource Planning](13-data-processing-pipelines.md#ref-idm140087954421504)
  - in Spotify case study, [Capacity planning](13-data-processing-pipelines.md#ref-idm140087954022800)
  - setting traffic volume SLOs in Home Depot case study, [Traffic volume](03-slo-engineering-case-studies.md#ref-idm140087958381520)
- CCN (cyclomatic complexity number), [Measuring Complexity](07-simplicity.md#ref-idm140087957014032)
- change control, [Organizational Change Management in SRE](21-organizational-change-management-in-sre.md#ref-idm140087951775056)
- change management

  - in DevOps and SRE, [Compare and Contrast](01-how-sre-relates-to-devops.md#ref-idm140087959215616)
  - organizational change management in SRE, [Organizational Change Management in SRE](21-organizational-change-management-in-sre.md#ref-ix_chgmgorg)-[Conclusion](21-organizational-change-management-in-sre.md#ref-idm140087951538080)

    - case study, common tooling adoption in SRE, [Background](21-organizational-change-management-in-sre.md#ref-ix_chgmgorgcs2)-[Lessons Learned](21-organizational-change-management-in-sre.md#ref-idm140087951583024)
    - case study, scaling Waze, [Background](21-organizational-change-management-in-sre.md#ref-ix_chgmgorgcs)-[Lessons Learned](21-organizational-change-management-in-sre.md#ref-idm140087951660560)
    - emotion-based models, [Emotion-Based Models](21-organizational-change-management-in-sre.md#ref-idm140087951719296)
    - how change management theories apply to SRE, [How These Theories Apply to SRE](21-organizational-change-management-in-sre.md#ref-idm140087951702784)
    - Kotter’s eight-step process, [Kotter’s Eight-Step Process for Leading Change](21-organizational-change-management-in-sre.md#ref-idm140087951756512)
    - Lewin’s three-stage model, [Lewin’s Three-Stage Model](21-organizational-change-management-in-sre.md#ref-idm140087951762736)
    - McKinsey’s 7-S model, [McKinsey’s 7-S Model](21-organizational-change-management-in-sre.md#ref-idm140087951747280)
    - Prosci ADKAR model, [The Prosci ADKAR Model](21-organizational-change-management-in-sre.md#ref-idm140087951731168)
    - SRE embracing change, [SRE Embraces Change](21-organizational-change-management-in-sre.md#ref-idm140087951782944)
- changes

  - avoiding changes that can’t be rolled back, [Mitigation delay](08-on-call.md#ref-idm140087956495568)
  - change tracking for configurations, [Ownership and Change Tracking](14-configuration-design-and-best-practices.md#ref-idm140087953791808)
  - gradual change in DevOps, [Change Should Be Gradual](01-how-sre-relates-to-devops.md#ref-idm140087959323008)
  - monitoring intended changes in services, [Intended Changes](04-monitoring.md#ref-idm140087958057536)
  - safe configuration change application, [Safe Configuration Change Application](14-configuration-design-and-best-practices.md#ref-idm140087953788464)
- checklist for new SRE team training, [Training roadmap](08-on-call.md#ref-idm140087956760944)
- checklist for postmortems, [Postmortem checklist](10-postmortem-culture-learning-from-failure.md#ref-idm140087955350320)
- checkpointing in data processing pipelines, [Checkpointing](13-data-processing-pipelines.md#ref-idm140087954349664)
- clarity in good postmortem example, [Clarity](10-postmortem-culture-learning-from-failure.md#ref-idm140087955556832)
- click-through rate (CTR), [AdWords Example](12-introducing-non-abstract-large-system-design.md#ref-idm140087954964464)

  - calculating, [Initial Requirements](12-introducing-non-abstract-large-system-design.md#ref-idm140087954932736)
- ClickMap (AdWords example), [LogJoiner](12-introducing-non-abstract-large-system-design.md#ref-idm140087954838016)

  - in multidatacenter design, [Multidatacenter](12-introducing-non-abstract-large-system-design.md#ref-idm140087954747824)
  - scaling, calculations for, [Calculations](12-introducing-non-abstract-large-system-design.md#ref-idm140087954810592)

    - in multidatacenter design, [Calculations](12-introducing-non-abstract-large-system-design.md#ref-idm140087954730672)
- client behavior changes, resulting in bugs, [New bugs](08-on-call.md#ref-idm140087956564144)
- Clos network topology, [Background](06-eliminating-toil.md#ref-idm140087957331376)
- cloud environment

  - breaking down SLO wall between GCP and Evernote, [Breaking Down the SLO Wall Between Customer and Cloud Provider](03-slo-engineering-case-studies.md#ref-idm140087958480448)
  - Evernote, on-call setup for cloud datacenters, [Moving our on-prem infrastructure to the cloud](08-on-call.md#ref-ix_cloudEv)-[Practical Implementation Details](08-on-call.md#ref-idm140087956669520)
  - Google Cloud Platform (GCP), [SLO Engineering Case Studies](03-slo-engineering-case-studies.md#ref-idm140087958566496)
- code

  - code patterns for data processing pipelines, [Code Patterns](13-data-processing-pipelines.md#ref-idm140087954338064)
  - configuration as code or data, [Separate Configuration and Resulting Data](14-configuration-design-and-best-practices.md#ref-idm140087953858272)
  - cyclomatic code complexity, [Measuring Complexity](07-simplicity.md#ref-idm140087957007232)
- codelabs, [Training roadmap](08-on-call.md#ref-idm140087956751776)
- collaboration in DevOps and SRE, [Compare and Contrast](01-how-sre-relates-to-devops.md#ref-idm140087959211936)
- colocation facilities (colos), racks of proxy/cache machines in, [Case Study](10-postmortem-culture-learning-from-failure.md#ref-idm140087955925216)
- communication

  - between teams, understanding differences in, [Understand differences in communication](18-sre-engagement-model.md#ref-idm140087952554912)
  - in incident response, [Incident Command System](09-incident-response.md#ref-idm140087956248912)

    - deciding on communication channel, [Decide on a communication channel](09-incident-response.md#ref-idm140087955986128)
    - failure in Google Home incident, [Review](09-incident-response.md#ref-idm140087956213680)
    - keeping your audience informed, [Keep your audience informed](09-incident-response.md#ref-idm140087955977136)
  - maintaining open line between SRE and other teams, [Maintaining an Open Line of Communication](18-sre-engagement-model.md#ref-idm140087952594528)
- Communications Lead (CL), [Incident](09-incident-response.md#ref-idm140087956077792)
- completeness SLO (Spotify case study), [Completeness](13-data-processing-pipelines.md#ref-idm140087954068496)
- complexity

  - case study, project lifecycle complexity, [Case Study 2: Project Lifecycle Complexity](07-simplicity.md#ref-idm140087956957072)
  - measuring, [Measuring Complexity](07-simplicity.md#ref-ix_compmea)-[Measuring Complexity](07-simplicity.md#ref-idm140087956988432)
- complexity toil, [Configuration-Induced Toil](15-configuration-specifics.md#ref-idm140087953752208)
- components

  - separating components that change at different rates, [Balancing Release Velocity and Reliability](16-canarying-releases.md#ref-idm140087953300992)
  - types of, [Types of components](02-implementing-slos.md#ref-idm140087958999968)

    - SLIs for different types, [A Worked Example](02-implementing-slos.md#ref-idm140087958963344)
- Compute Engine, [Breaking Down the SLO Wall Between Customer and Cloud Provider](03-slo-engineering-case-studies.md#ref-idm140087958473152)
- conciseness in postmortems, [Conciseness](10-postmortem-culture-learning-from-failure.md#ref-idm140087955506592)
- configuration, [Configuration Design and Best Practices](14-configuration-design-and-best-practices.md#ref-ix_cfg)-[Conclusion](14-configuration-design-and-best-practices.md#ref-idm140087953765360)

  - about, [What Is Configuration?](14-configuration-design-and-best-practices.md#ref-idm140087953951264)
  - and reliability, [Configuration and Reliability](14-configuration-design-and-best-practices.md#ref-idm140087953941328)
  - configuration-induced toil, [Configuration-Induced Toil](15-configuration-specifics.md#ref-idm140087953755360)

    - reducing, [Reducing Configuration-Induced Toil](15-configuration-specifics.md#ref-idm140087953750400)
  - critical properties and pitfalls of configuration systems, [Critical Properties and Pitfalls of Configuration Systems](15-configuration-specifics.md#ref-ix_cfgcrit)-[Pitfall 5: Using an Existing General-Purpose Scripting Language Like Python, Ruby, or Lua](15-configuration-specifics.md#ref-idm140087953654416)

    - building too much domain-specific optimization, [Pitfall 3: Building Too Much Domain-Specific Optimization](15-configuration-specifics.md#ref-idm140087953689984)
    - designing accidental or ad hoc language features, [Pitfall 2: Designing Accidental or Ad Hoc Language Features](15-configuration-specifics.md#ref-idm140087953693968)
    - failing to recognize configuration as programming language problem, [Pitfall 1: Failing to Recognize Configuration as a Programming Language Problem](15-configuration-specifics.md#ref-idm140087953710304)
    - interleaving configuration evaluation with side effects, [Pitfall 4: Interleaving “Configuration Evaluation” with “Side Effects”](15-configuration-specifics.md#ref-idm140087953680800)
    - using general-purpose scripting languages, [Pitfall 5: Using an Existing General-Purpose Scripting Language Like Python, Ruby, or Lua](15-configuration-specifics.md#ref-idm140087953673424)
  - data processing pipeline, causing failures, [Pipeline application or configuration](13-data-processing-pipelines.md#ref-idm140087954180288)
  - effectively operating a configuration system, [Effectively Operating a Configuration System](15-configuration-specifics.md#ref-ix_cfgopsys)-[Testing](15-configuration-specifics.md#ref-idm140087953450672)

    - testing, [Testing](15-configuration-specifics.md#ref-idm140087953466688)
    - using source control, [Source Control](15-configuration-specifics.md#ref-idm140087953475088)
    - versioning, [Versioning](15-configuration-specifics.md#ref-idm140087953487616)
  - guarding against abusive configuration, [Guarding Against Abusive Configuration](15-configuration-specifics.md#ref-idm140087953386224)
  - integrating a configuration language, [Integrating a Configuration Language](15-configuration-specifics.md#ref-idm140087953643888)

    - driving multiple applications, [Driving Multiple Applications](15-configuration-specifics.md#ref-idm140087953629840)
    - generating config in specific formats, [Generating Config in Specific Formats](15-configuration-specifics.md#ref-idm140087953641824)
  - integrating custom applications, [Integrating Custom Applications (In-House Software)](15-configuration-specifics.md#ref-ix_cfgintcusapp)-[Integrating Custom Applications (In-House Software)](15-configuration-specifics.md#ref-idm140087953495712)
  - integrating existing application, Kubernetes, [Integrating an Existing Application: Kubernetes](15-configuration-specifics.md#ref-ix_cfgintKub)-[Integrating the Configuration Language](15-configuration-specifics.md#ref-idm140087953531360)

    - example Kubernetes config, [Example Kubernetes Config](15-configuration-specifics.md#ref-idm140087953592880)
    - integrating the configuration language, [Integrating the Configuration Language](15-configuration-specifics.md#ref-idm140087953581552)
  - mechanics of, [Mechanics of Configuration](14-configuration-design-and-best-practices.md#ref-ix_cfgmech)-[Conclusion](14-configuration-design-and-best-practices.md#ref-idm140087953771264)

    - importance of tooling, [Importance of Tooling](14-configuration-design-and-best-practices.md#ref-idm140087953828096)
    - ownership and change tracking, [Ownership and Change Tracking](14-configuration-design-and-best-practices.md#ref-idm140087953800848)
    - safe configuration change application, [Safe Configuration Change Application](14-configuration-design-and-best-practices.md#ref-idm140087953789936)
    - separating configuration and resulting data, [Separate Configuration and Resulting Data](14-configuration-design-and-best-practices.md#ref-idm140087953863408)
  - monitoring system, treating as code, [Treat Your Configuration as Code](04-monitoring.md#ref-idm140087958118720)
  - philosophy of, [Configuration Philosophy](14-configuration-design-and-best-practices.md#ref-ix_cfgphil)-[Escaping Simplicity](14-configuration-design-and-best-practices.md#ref-idm140087953883904)

    - configuration asks users questions, [Configuration Asks Users Questions](14-configuration-design-and-best-practices.md#ref-idm140087953913104)
    - escaping simplicity, [Escaping Simplicity](14-configuration-design-and-best-practices.md#ref-idm140087953880256)
    - mandatory and optional questions, [Mandatory and Optional Questions](14-configuration-design-and-best-practices.md#ref-idm140087953898656)
    - questions should be close to user goals, [Questions Should Be Close to User Goals](14-configuration-design-and-best-practices.md#ref-idm140087953891360)
  - separating philosophy and mechanics, [Separating Philosophy and Mechanics](14-configuration-design-and-best-practices.md#ref-idm140087953934480)
  - when to evaluate, [When to Evaluate Configuration](15-configuration-specifics.md#ref-ix_cfgeval)-[Cons](15-configuration-specifics.md#ref-idm140087953392608)

    - early evaluation, checking in the JSON, [Very Early: Checking in the JSON](15-configuration-specifics.md#ref-idm140087953438848)
    - late evaluation at runtime, [Late: Evaluate at Runtime](15-configuration-specifics.md#ref-idm140087953407168)
    - middle of the road, evaluation at build time, [Middle of the Road: Evaluate at Build Time](15-configuration-specifics.md#ref-idm140087953420864)
- configuration syntax, tooling for, [Configuration syntax](14-configuration-design-and-best-practices.md#ref-idm140087953816272)
- connection tracking, [Maglev](11-managing-load.md#ref-idm140087955241776)
- consensus algorithms, [Multidatacenter](12-introducing-non-abstract-large-system-design.md#ref-idm140087954742560)
- consistent hashing, [Maglev](11-managing-load.md#ref-idm140087955240704)

  - using with stateful systems, [Working with Stateful Systems](11-managing-load.md#ref-idm140087955094944)
- contacts, preparing for an incident, [Prepare a list of contacts](09-incident-response.md#ref-idm140087955969392)
- context, missing, in bad postmortem, [Missing context](10-postmortem-culture-learning-from-failure.md#ref-idm140087955837584)
- continuous integration and continuous delivery (CI/CD), [Change Should Be Gradual](01-how-sre-relates-to-devops.md#ref-idm140087959313728), [Canarying Releases](16-canarying-releases.md#ref-idm140087953364032)

  - coupled with release automation, virtuous cycle of, [Release Engineering Principles](16-canarying-releases.md#ref-idm140087953318080)
- coordination of incident response effort, [Incident Command System](09-incident-response.md#ref-idm140087956252832)
- correctness SLI, [A Worked Example](02-implementing-slos.md#ref-idm140087958947840)
- correctness SLOs, [Data correctness](13-data-processing-pipelines.md#ref-idm140087954560976)
- corrupt data (in data processing pipeline), [Corrupt data](13-data-processing-pipelines.md#ref-idm140087954205264)
- cost engineering, [Cost Engineering and Capacity Planning](06-eliminating-toil.md#ref-idm140087957499840)
- coverage SLI, [A Worked Example](02-implementing-slos.md#ref-idm140087958944816)

  - implementation for pipeline coverage, [Pipeline freshness, coverage, and correctness](02-implementing-slos.md#ref-idm140087958906640), [Pipeline freshness, coverage, and correctness](02-implementing-slos.md#ref-idm140087958902864)
- coverage, SLO lacking, [Improving the Quality of Your SLO](02-implementing-slos.md#ref-idm140087958714992)
- CRE (see Google’s Customer Reliability Engineering (CRE) team)
- CRITICAL requests, [Alerting at Scale](05-alerting-on-slos.md#ref-idm140087957639856)
- cross-team reviews of postmortems, [Conduct cross-team reviews](10-postmortem-culture-learning-from-failure.md#ref-idm140087955445984)
- CRUD-style APIs, monitoring system configuration, [Treat Your Configuration as Code](04-monitoring.md#ref-idm140087958107536)
- Cs of incident management (coordinate, communicate, control), [Incident Command System](09-incident-response.md#ref-idm140087956255536)
- CTR (see click-through rate)
- culture

  - and tooling in DevOps, [Tooling and Culture Are Interrelated](01-how-sre-relates-to-devops.md#ref-idm140087959307744)
  - learning from failure in postmortems (see postmortems)
  - responding to postmortem culture failures, [Respond to Postmortem Culture Failures](10-postmortem-culture-learning-from-failure.md#ref-idm140087955432528)
  - SLO culture project at Home Depot, [The SLO Culture Project](03-slo-engineering-case-studies.md#ref-idm140087958443456)
- customers

  - having a hard time, [When Your Customers Have a Hard Time, You Have to Slow Down](19-sre-reaching-beyond-your-walls.md#ref-idm140087952388256)
  - practicing SRE with, [You Will Need to Practice SRE with Your Customers](19-sre-reaching-beyond-your-walls.md#ref-idm140087952378240)
  - SRE with, how to, [How to: SRE with Your Customers](19-sre-reaching-beyond-your-walls.md#ref-ix_cusSRE)-[Step 5: Practice, Practice, Practice](19-sre-reaching-beyond-your-walls.md#ref-idm140087952305872)
- cyclomatic code complexity, [Measuring Complexity](07-simplicity.md#ref-idm140087957008240)
-->

- 计算支持（监控系统）， [计算能力](04-monitoring.md#ref-idm140087958215392)
- 平静（文化、自动化、精益、测量和共享） [DevOps 的背景](01-how-sre-relates-to-devops.md#ref-idm140087959343664)
- 金丝雀部署版本， [识别耗时](08-on-call.md#ref-idm140087956520928), [金丝雀部署版本](16-canarying-releases.md#ref-ix_canrel)-[结语](16-canarying-releases.md#ref-idm140087953071216)

  - 平衡释放速度和可靠性， [平衡发布速度与可靠性](16-canarying-releases.md#ref-idm140087953307920)
  - 金丝雀实施 [实现金丝雀发布](16-canarying-releases.md#ref-ix_canrelimpl)-[选择金丝雀发布的对象和持续时间](16-canarying-releases.md#ref-idm140087953197440)

    - 选择金丝雀种群和持续时间， [选择金丝雀发布的对象和持续时间](16-canarying-releases.md#ref-idm140087953202496)
    - 最大限度地减少 SLO 和错误预算的风险， [尽量降低违反 SLO 和耗尽错误预算的风险](16-canarying-releases.md#ref-idm140087953217872)
  - 金丝雀部署，定义， [什么是金丝雀发布？](16-canarying-releases.md#ref-idm140087953285744)
  - 依赖和隔离， [依赖关系与隔离](16-canarying-releases.md#ref-idm140087953139904)
  - 对于数据处理流水线， [金丝雀发布](13-data-processing-pipelines.md#ref-idm140087954482640)
  - 在非交互式系统中， [非交互式系统中的金丝雀发布](16-canarying-releases.md#ref-idm140087953132944)
  - 相关概念， [相关概念](16-canarying-releases.md#ref-idm140087953104112)

    - 人工负荷生成， [生成模拟负载](16-canarying-releases.md#ref-idm140087953091536)
    - 蓝/绿部署， [蓝绿部署](16-canarying-releases.md#ref-idm140087953102160)
    - 流量拥堵， [流量镜像](16-canarying-releases.md#ref-idm140087953080656)
  - 发布工程和金丝雀部署， [发布工程与金丝雀发布](16-canarying-releases.md#ref-idm140087953286464)

    - 示例设置， [示例环境](16-canarying-releases.md#ref-idm140087953261504)
    - 金丝雀工艺的要求， [金丝雀发布流程的要求](16-canarying-releases.md#ref-idm140087953270848)
  - 释放工程原理， [发布工程原则](16-canarying-releases.md#ref-ix_canrelreprin)-[平衡发布速度与可靠性](16-canarying-releases.md#ref-idm140087953311616)
  - 对监测数据的要求， [对监控数据的要求](16-canarying-releases.md#ref-idm140087953127200)
  - 前滚部署与简单的金丝雀部署， [对比前向部署和简单的金丝雀部署](16-canarying-releases.md#ref-ix_canrelrollfwd)-[实现金丝雀发布](16-canarying-releases.md#ref-idm140087953233200)
  - 选择和评估指标， [选择和评估指标](16-canarying-releases.md#ref-ix_canrelmtr)-[通过渐进式金丝雀发布改进指标选择](16-canarying-releases.md#ref-idm140087953150688)

    - 评估之前/之后，风险， [对比变更前后的指标有风险](16-canarying-releases.md#ref-idm140087953166592)
    - 指示问题的指标， [指标应能揭示问题](16-canarying-releases.md#ref-idm140087953177584)
    - 代表性和可归因的指标， [指标应具有代表性且能用于归因](16-canarying-releases.md#ref-idm140087953154384)
    - 使用渐进金丝雀更好地选择度量选择， [通过渐进式金丝雀发布改进指标选择](16-canarying-releases.md#ref-idm140087953144608)
  - 以不同的速率分隔变化的组件， [平衡发布速度与可靠性](16-canarying-releases.md#ref-idm140087953295456)
  - 与 GCLB， [GCLB：高可用性](11-managing-load.md#ref-idm140087955192272)
- 容量规划， [成本工程与容量规划](06-eliminating-toil.md#ref-idm140087957500528)

  - 对于数据处理流水线， [实施自动扩缩容与资源规划](13-data-processing-pipelines.md#ref-idm140087954421504)
  - 在 Spotify 案例研究中， [容量规划](13-data-processing-pipelines.md#ref-idm140087954022800)
  - 在 Home Depot 案例研究中设置流量量 SLO， [流量](03-slo-engineering-case-studies.md#ref-idm140087958381520)
- CCN（循环复杂度数）， [度量复杂度](07-simplicity.md#ref-idm140087957014032)
- 变更控制， [SRE 中的组织变革管理](21-organizational-change-management-in-sre.md#ref-idm140087951775056)
- 变更管理

  - 在 DevOps 和 SRE 中， [异同对比](01-how-sre-relates-to-devops.md#ref-idm140087959215616)
  - SRE 中的组织变革管理， [SRE 中的组织变革管理](21-organizational-change-management-in-sre.md#ref-ix_chgmgorg)-[结语](21-organizational-change-management-in-sre.md#ref-idm140087951538080)

    - 案例研究，SRE 中常见的工具采用， [背景](21-organizational-change-management-in-sre.md#ref-ix_chgmgorgcs2)-[经验教训](21-organizational-change-management-in-sre.md#ref-idm140087951583024)
    - 案例研究，扩展 Waze， [背景](21-organizational-change-management-in-sre.md#ref-ix_chgmgorgcs)-[经验教训](21-organizational-change-management-in-sre.md#ref-idm140087951660560)
    - 基于情感的模型， [基于情绪的模型](21-organizational-change-management-in-sre.md#ref-idm140087951719296)
    - 变革管理理论如何应用于 SRE， [这些理论如何应用于 SRE](21-organizational-change-management-in-sre.md#ref-idm140087951702784)
    - 科特的八个步骤 [科特领导变革的八步法](21-organizational-change-management-in-sre.md#ref-idm140087951756512)
    - 勒温的三阶段模型， [勒温的三阶段模型](21-organizational-change-management-in-sre.md#ref-idm140087951762736)
    - 麦肯锡的 7-S 型号， [麦肯锡 7S 模型](21-organizational-change-management-in-sre.md#ref-idm140087951747280)
    - 普罗西阿德卡尔模型， [Prosci ADKAR 模型](21-organizational-change-management-in-sre.md#ref-idm140087951731168)
    - 拥抱变化， [SRE 拥抱变化](21-organizational-change-management-in-sre.md#ref-idm140087951782944)
- 变化

  - 避免无法回滚的更改， [止血耗时](08-on-call.md#ref-idm140087956495568)
  - 更改配置跟踪， [明确负责人并跟踪变更](14-configuration-design-and-best-practices.md#ref-idm140087953791808)
  - DevOps 中的渐变， [逐步实施变更](01-how-sre-relates-to-devops.md#ref-idm140087959323008)
  - 监控服务的预期变化， [计划内变更](04-monitoring.md#ref-idm140087958057536)
  - 安全配置更改应用程序， [安全地应用配置变更](14-configuration-design-and-best-practices.md#ref-idm140087953788464)
- 新的 SRE 团队培训清单， [培训计划](08-on-call.md#ref-idm140087956760944)
- 事后复盘清单， [复盘检查清单](10-postmortem-culture-learning-from-failure.md#ref-idm140087955350320)
- 数据处理流水线中的检查点， [设置检查点](13-data-processing-pipelines.md#ref-idm140087954349664)
- 在良好的事后复盘示例中清晰， [表述清晰](10-postmortem-culture-learning-from-failure.md#ref-idm140087955556832)
- 点击率（CTR）， [AdWords 示例](12-introducing-non-abstract-large-system-design.md#ref-idm140087954964464)

  - 计算， [初始需求](12-introducing-non-abstract-large-system-design.md#ref-idm140087954932736)
- ClickMap（AdWords 示例）， [LogJoiner](12-introducing-non-abstract-large-system-design.md#ref-idm140087954838016)

  - 在多数据中心设计中， [多数据中心](12-introducing-non-abstract-large-system-design.md#ref-idm140087954747824)
  - 缩放，计算， [计算能力](12-introducing-non-abstract-large-system-design.md#ref-idm140087954810592)

    - 在多数据中心设计中， [计算能力](12-introducing-non-abstract-large-system-design.md#ref-idm140087954730672)
- 客户行为改变，导致错误， [新增缺陷](08-on-call.md#ref-idm140087956564144)
- CLOS 网络拓扑， [背景](06-eliminating-toil.md#ref-idm140087957331376)
- 云环境

  - 打破 GCP 和 Evernote 之间的 SLO 墙， [打破客户与云服务商之间的 SLO 壁垒](03-slo-engineering-case-studies.md#ref-idm140087958480448)
  - Evernote，云数据中心的值班设置， [将本地基础设施迁至云端](08-on-call.md#ref-ix_cloudEv)-[具体实施细节](08-on-call.md#ref-idm140087956669520)
  - Google 云平台（GCP）， [SLO 工程案例研究](03-slo-engineering-case-studies.md#ref-idm140087958566496)
- 代码

  - 用于数据处理流水线的代码模式， [代码模式](13-data-processing-pipelines.md#ref-idm140087954338064)
  - 配置为代码或数据， [将配置与生成的数据分开](14-configuration-design-and-best-practices.md#ref-idm140087953858272)
  - 循环代码复杂性， [度量复杂度](07-simplicity.md#ref-idm140087957007232)
- 代码实验室， [培训计划](08-on-call.md#ref-idm140087956751776)
- DevOps 和 SRE 中的协作 [异同对比](01-how-sre-relates-to-devops.md#ref-idm140087959211936)
- 托管设施（COLOS），代理/缓存机器的机架， [案例研究](10-postmortem-culture-learning-from-failure.md#ref-idm140087955925216)
- 通讯

  - 团队之间，了解差异， [理解沟通方式的差异](18-sre-engagement-model.md#ref-idm140087952554912)
  - 在事件响应中， [事件指挥系统](09-incident-response.md#ref-idm140087956248912)

    - 决定沟通渠道， [选定沟通渠道](09-incident-response.md#ref-idm140087955986128)
    - Google Home 事件失败， [回顾](09-incident-response.md#ref-idm140087956213680)
    - 让你的观众了解情况， [及时通报进展](09-incident-response.md#ref-idm140087955977136)
  - 保持 SRE 与其他团队之间的开放线路， [保持沟通渠道畅通](18-sre-engagement-model.md#ref-idm140087952594528)
- 沟通负责人（CL）， [事件经过](09-incident-response.md#ref-idm140087956077792)
- 完整性 SLO（Spotify 案例研究）， [完整性](13-data-processing-pipelines.md#ref-idm140087954068496)
- 复杂

  - 案例研究，项目生命周期复杂性， [案例二：项目生命周期的复杂性](07-simplicity.md#ref-idm140087956957072)
  - 测量, [度量复杂度](07-simplicity.md#ref-ix_compmea)-[度量复杂度](07-simplicity.md#ref-idm140087956988432)
- 复杂性 [配置引发的琐碎事务](15-configuration-specifics.md#ref-idm140087953752208)
- 组件

  - 以不同的速率分隔变化的组件， [平衡发布速度与可靠性](16-canarying-releases.md#ref-idm140087953300992)
  - 种类， [组件类型](02-implementing-slos.md#ref-idm140087958999968)

    - 不同类型的 SLI， [完整示例](02-implementing-slos.md#ref-idm140087958963344)
- 计算引擎， [打破客户与云服务商之间的 SLO 壁垒](03-slo-engineering-case-studies.md#ref-idm140087958473152)
- 事后复盘的简洁， [内容简明](10-postmortem-culture-learning-from-failure.md#ref-idm140087955506592)
- 配置， [配置设计和最佳实践](14-configuration-design-and-best-practices.md#ref-ix_cfg)-[结语](14-configuration-design-and-best-practices.md#ref-idm140087953765360)

  - 关于， [什么是配置？](14-configuration-design-and-best-practices.md#ref-idm140087953951264)
  - 和可靠性， [配置与可靠性](14-configuration-design-and-best-practices.md#ref-idm140087953941328)
  - 配置引起的琐碎事务， [配置引发的琐碎事务](15-configuration-specifics.md#ref-idm140087953755360)

    - 减少， [减少配置引发的琐碎事务](15-configuration-specifics.md#ref-idm140087953750400)
  - 配置系统的关键属性和陷阱， [配置系统的关键特性与常见陷阱](15-configuration-specifics.md#ref-ix_cfgcrit)-[陷阱五：直接使用 Python、Ruby、Lua 等通用脚本语言](15-configuration-specifics.md#ref-idm140087953654416)

    - 构建过多的领域特定优化， [陷阱三：过度针对特定领域优化](15-configuration-specifics.md#ref-idm140087953689984)
    - 设计意外或临时语言功能， [陷阱二：无意中引入语言特性或临时拼凑特性](15-configuration-specifics.md#ref-idm140087953693968)
    - 无法将配置识别为编程语言问题， [陷阱一：忽视配置本质上是编程语言问题](15-configuration-specifics.md#ref-idm140087953710304)
    - 有副作用的交织配置求值， [陷阱四：把配置求值与副作用混在一起](15-configuration-specifics.md#ref-idm140087953680800)
    - 使用通用脚本语言， [陷阱五：直接使用 Python、Ruby、Lua 等通用脚本语言](15-configuration-specifics.md#ref-idm140087953673424)
  - 数据处理流水线，导致故障， [流水线应用程序或配置](13-data-processing-pipelines.md#ref-idm140087954180288)
  - 有效运行配置系统， [有效运维配置系统](15-configuration-specifics.md#ref-ix_cfgopsys)-[测试](15-configuration-specifics.md#ref-idm140087953450672)

    - 测试， [测试](15-configuration-specifics.md#ref-idm140087953466688)
    - 使用源代码控制， [源码管理](15-configuration-specifics.md#ref-idm140087953475088)
    - 版本化， [版本管理](15-configuration-specifics.md#ref-idm140087953487616)
  - 防范滥用配置， [防范配置滥用](15-configuration-specifics.md#ref-idm140087953386224)
  - 集成配置语言， [集成配置语言](15-configuration-specifics.md#ref-idm140087953643888)

    - 驱动多个应用程序， [驱动多个应用程序](15-configuration-specifics.md#ref-idm140087953629840)
    - 以特定格式生成配置， [生成特定格式的配置](15-configuration-specifics.md#ref-idm140087953641824)
  - 集成定制应用， [集成自研应用程序](15-configuration-specifics.md#ref-ix_cfgintcusapp)-[集成自研应用程序](15-configuration-specifics.md#ref-idm140087953495712)
  - 集成现有应用程序，Kubernetes， [集成现有应用程序：Kubernetes](15-configuration-specifics.md#ref-ix_cfgintKub)-[集成配置语言](15-configuration-specifics.md#ref-idm140087953531360)

    - 示例 Kubernetes 配置， [Kubernetes 配置示例](15-configuration-specifics.md#ref-idm140087953592880)
    - 集成配置语言， [集成配置语言](15-configuration-specifics.md#ref-idm140087953581552)
  - 的力学， [配置的实现机制](14-configuration-design-and-best-practices.md#ref-ix_cfgmech)-[结语](14-configuration-design-and-best-practices.md#ref-idm140087953771264)

    - 工具的重要性， [工具的重要性](14-configuration-design-and-best-practices.md#ref-idm140087953828096)
    - 所有权和变更跟踪， [明确负责人并跟踪变更](14-configuration-design-and-best-practices.md#ref-idm140087953800848)
    - 安全配置更改应用程序， [安全地应用配置变更](14-configuration-design-and-best-practices.md#ref-idm140087953789936)
    - 分离配置和结果数据， [将配置与生成的数据分开](14-configuration-design-and-best-practices.md#ref-idm140087953863408)
  - 监控系统，以代码形式对待， [像管理代码一样管理配置](04-monitoring.md#ref-idm140087958118720)
  - 哲学， [配置的设计理念](14-configuration-design-and-best-practices.md#ref-ix_cfgphil)-[突破简单配置的限制](14-configuration-design-and-best-practices.md#ref-idm140087953883904)

    - 配置向用户提问， [配置向用户提出问题](14-configuration-design-and-best-practices.md#ref-idm140087953913104)
    - 逃避简单， [突破简单配置的限制](14-configuration-design-and-best-practices.md#ref-idm140087953880256)
    - 强制性和可选问题， [必答问题与可选问题](14-configuration-design-and-best-practices.md#ref-idm140087953898656)
    - 问题应该接近用户目标， [问题应贴近用户目标](14-configuration-design-and-best-practices.md#ref-idm140087953891360)
  - 分离哲学和机制， [区分设计理念与实现机制](14-configuration-design-and-best-practices.md#ref-idm140087953934480)
  - 何时评估， [何时对配置求值](15-configuration-specifics.md#ref-ix_cfgeval)-[缺点](15-configuration-specifics.md#ref-idm140087953392608)

    - 早期评估，在 JSON 中检查， [尽早求值：将 JSON 文件提交到代码库](15-configuration-specifics.md#ref-idm140087953438848)
    - 运行时的延迟评估， [延后求值：在运行时求值](15-configuration-specifics.md#ref-idm140087953407168)
    - 中路，在建造时进行评估， [折中方案：在构建时求值](15-configuration-specifics.md#ref-idm140087953420864)
- 配置语法、工具 [配置语法](14-configuration-design-and-best-practices.md#ref-idm140087953816272)
- 连接跟踪， [Maglev](11-managing-load.md#ref-idm140087955241776)
- 共识算法， [多数据中心](12-introducing-non-abstract-large-system-design.md#ref-idm140087954742560)
- 一致的哈希， [Maglev](11-managing-load.md#ref-idm140087955240704)

  - 与有状态系统一起使用， [管理有状态系统](11-managing-load.md#ref-idm140087955094944)
- 联系人，为事件做准备， [准备联系人名单](09-incident-response.md#ref-idm140087955969392)
- 上下文，缺少，在坏的事后复盘中， [缺少背景信息](10-postmortem-culture-learning-from-failure.md#ref-idm140087955837584)
- 持续集成和持续交付（CI/CD）， [逐步实施变更](01-how-sre-relates-to-devops.md#ref-idm140087959313728), [金丝雀部署版本](16-canarying-releases.md#ref-idm140087953364032)

  - 再加上释放自动化，良性循环， [发布工程原则](16-canarying-releases.md#ref-idm140087953318080)
- 协调事件响应工作， [事件指挥系统](09-incident-response.md#ref-idm140087956252832)
- 正确性 SLI， [完整示例](02-implementing-slos.md#ref-idm140087958947840)
- 正确性 [数据正确性](13-data-processing-pipelines.md#ref-idm140087954560976)
- 损坏的数据（在数据处理流水线中）， [数据损坏](13-data-processing-pipelines.md#ref-idm140087954205264)
- 成本工程， [成本工程与容量规划](06-eliminating-toil.md#ref-idm140087957499840)
- 覆盖 SLI， [完整示例](02-implementing-slos.md#ref-idm140087958944816)

  - 流水线覆盖的实现， [数据流水线的新鲜度、覆盖率和正确性](02-implementing-slos.md#ref-idm140087958906640), [数据流水线的新鲜度、覆盖率和正确性](02-implementing-slos.md#ref-idm140087958902864)
- 覆盖，SLO 缺乏， [提高 SLO 的质量](02-implementing-slos.md#ref-idm140087958714992)
- CRE（请参阅 Google 的客户可靠性工程（CRE） 团队）
- 关键要求， [大规模告警管理](05-alerting-on-slos.md#ref-idm140087957639856)
- 事后复盘的跨团队评论， [开展跨团队评审](10-postmortem-culture-learning-from-failure.md#ref-idm140087955445984)
- CRUD 风格的 API，监控系统配置， [像管理代码一样管理配置](04-monitoring.md#ref-idm140087958107536)
- 事件管理的 CS（协调、沟通、控制） [事件指挥系统](09-incident-response.md#ref-idm140087956255536)
- CTR（见点击率）
- 文化

  - 和 DevOps 中的工具， [工具与文化相互影响](01-how-sre-relates-to-devops.md#ref-idm140087959307744)
  - 从事后复盘中的失败中学习（见事后复盘）
  - 应对事后复盘文化失败， [应对复盘文化中的问题](10-postmortem-culture-learning-from-failure.md#ref-idm140087955432528)
  - Home Depot 的 SLO 文化项目， [SLO 文化项目](03-slo-engineering-case-studies.md#ref-idm140087958443456)
- 顾客

  - 过得很辛苦， [客户遇到困难时，你也要放慢脚步](19-sre-reaching-beyond-your-walls.md#ref-idm140087952388256)
  - 练习 SRE， [你需要和客户一起实践 SRE](19-sre-reaching-beyond-your-walls.md#ref-idm140087952378240)
  - SRE，如何， [如何与客户共同实践 SRE](19-sre-reaching-beyond-your-walls.md#ref-ix_cusSRE)-[第五步：反复演练](19-sre-reaching-beyond-your-walls.md#ref-idm140087952305872)
- 循环代码复杂性， [度量复杂度](07-simplicity.md#ref-idm140087957008240)

<!-- English original
<a id="sec-4"></a>
-->

<a id="sec-4"></a>

<!-- English original
## D
-->

## D

<!-- English original
- dashboards

  - building shared SLO dashboards with customers, [Step 2: Audit the Monitoring and Build Shared Dashboards](19-sre-reaching-beyond-your-walls.md#ref-idm140087952339744)
  - for data processing pipeline, [Pipeline maturity matrix](13-data-processing-pipelines.md#ref-idm140087954269184)
  - providing for SLOs, [Dashboards and Reports](02-implementing-slos.md#ref-idm140087958759344)
  - separate dashboarding system in monitoring, [Prefer Loose Coupling](04-monitoring.md#ref-idm140087958078784)
  - showing SLI trends, [Dashboards and Reports](02-implementing-slos.md#ref-idm140087958750320)
  - VALET dashboard, Home Depot case study, [VALET Dashboard](03-slo-engineering-case-studies.md#ref-idm140087958301312)
- data analysis pipeline, case study, [Case Study 2: Data Analysis Pipeline](18-sre-engagement-model.md#ref-ix_dataanal)-[Decommission](18-sre-engagement-model.md#ref-idm140087952444592)
- data analytics, [Data Analytics](13-data-processing-pipelines.md#ref-idm140087954636800)
- data collection to monitor causes in on-call load, [Data quality](08-on-call.md#ref-idm140087956433920)
- data correctness, [Data correctness](13-data-processing-pipelines.md#ref-idm140087954558576)
- data formats for configuration information, [Separate Configuration and Resulting Data](14-configuration-design-and-best-practices.md#ref-idm140087953851280)
- data freshness, [Data freshness](13-data-processing-pipelines.md#ref-idm140087954570544)
- data isolation, [Data isolation/load balancing](13-data-processing-pipelines.md#ref-idm140087954547040)

  - canarying releases and, [Dependencies and Isolation](16-canarying-releases.md#ref-idm140087953135120)
  - in noninteractive systems, [Canarying in Noninteractive Systems](16-canarying-releases.md#ref-idm140087953122576)
- data processing pipelines, [Data Processing Pipelines](13-data-processing-pipelines.md#ref-ix_dppipe)-[Conclusion](13-data-processing-pipelines.md#ref-idm140087953968624)

  - best practices, [Pipeline Best Practices](13-data-processing-pipelines.md#ref-ix_dppipebp)-[Plan Escalation Paths](13-data-processing-pipelines.md#ref-idm140087954401408)

    - adhering to access control and security policies, [Adhere to Access Control and Security Policies](13-data-processing-pipelines.md#ref-idm140087954410832)
    - creating and maintaining pipeline documentation, [Create and Maintain Pipeline Documentation](13-data-processing-pipelines.md#ref-idm140087954516320)
    - defining and measuring service level objectives, [Define and Measure Service Level Objectives](13-data-processing-pipelines.md#ref-ix_dppipebpSLO)-[End-to-end measurement](13-data-processing-pipelines.md#ref-idm140087954553888)
    - implementing autoscaling and resource planning, [Implement Autoscaling and Resource Planning](13-data-processing-pipelines.md#ref-idm140087954436896)
    - mapping your development lifecycle, [Map Your Development Lifecycle](13-data-processing-pipelines.md#ref-ix_dppipebpmap)-[Deploying to production](13-data-processing-pipelines.md#ref-idm140087954455472)
    - planning escalation paths, [Plan Escalation Paths](13-data-processing-pipelines.md#ref-idm140087954409904)
    - planning for dependency failure, [Plan for Dependency Failure](13-data-processing-pipelines.md#ref-idm140087954538192)
    - reducing hotspotting and workload patterns, [Reduce Hotspotting and Workload Patterns](13-data-processing-pipelines.md#ref-idm140087954450224)
  - case study, Spotify, [Case Study: Spotify](13-data-processing-pipelines.md#ref-ix_dppipecsSP)-[Summary](13-data-processing-pipelines.md#ref-idm140087953963264)

    - customer integration and support, [Customer Integration and Support](13-data-processing-pipelines.md#ref-ix_dppipecsSPcus)-[Incident handling](13-data-processing-pipelines.md#ref-idm140087953977136)
    - event delivery, [Event Delivery](13-data-processing-pipelines.md#ref-idm140087954146912)
    - event delivery system design and architecture, [Event Delivery System Design and Architecture](13-data-processing-pipelines.md#ref-idm140087954141840)
    - event delivery system operation, [Event Delivery System Operation](13-data-processing-pipelines.md#ref-ix_dppipeevdelop)-[Completeness](13-data-processing-pipelines.md#ref-idm140087954067488)
  - failures, prevention and response, [Pipeline Failures: Prevention and Response](13-data-processing-pipelines.md#ref-ix_dppipefail)-[Region-level outage](13-data-processing-pipelines.md#ref-idm140087954157744)

    - potential causes, [Pipeline dependencies](13-data-processing-pipelines.md#ref-idm140087954183472)
    - potential failure modes, [Delayed data](13-data-processing-pipelines.md#ref-idm140087954211440)
  - pipeline applications, [Pipeline Applications](13-data-processing-pipelines.md#ref-ix_dppipeapp)-[Machine Learning](13-data-processing-pipelines.md#ref-idm140087954585888)

    - data analytics, [Data Analytics](13-data-processing-pipelines.md#ref-idm140087954634304)
    - event processing and data transformation, [Event Processing/Data Transformation to Order or Structure Data](13-data-processing-pipelines.md#ref-idm140087954663632)
    - machine learning, [Machine Learning](13-data-processing-pipelines.md#ref-idm140087954623072)
  - requirements and design, [Pipeline Requirements and Design](13-data-processing-pipelines.md#ref-ix_dppipereq)-[Using the microservice approach to creating pipelines](13-data-processing-pipelines.md#ref-idm140087954330176)

    - checkpointing, [Checkpointing](13-data-processing-pipelines.md#ref-idm140087954348976)
    - code patterns, [Code Patterns](13-data-processing-pipelines.md#ref-idm140087954346944)
    - features, [What Features Do You Need?](13-data-processing-pipelines.md#ref-idm140087954397104)
    - idempotent and two-phase mutations, [Idempotent and Two-Phase Mutations](13-data-processing-pipelines.md#ref-idm140087954363680)
    - pipeline production readiness, [Pipeline Production Readiness](13-data-processing-pipelines.md#ref-ix_dppipereqpr)-[Pipeline Failures: Prevention and Response](13-data-processing-pipelines.md#ref-idm140087954224560)
- data-only languages (configuration), [Pitfall 1: Failing to Recognize Configuration as a Programming Language Problem](15-configuration-specifics.md#ref-idm140087953707856)
- datacenters

  - multidatacenter in AdWords example, [Multidatacenter](12-introducing-non-abstract-large-system-design.md#ref-idm140087954750784)
  - using automation to reduce toil, case study, [Case Study 1: Reducing Toil in the Datacenter with Automation](06-eliminating-toil.md#ref-ix_dactrcase)-[Think holistically](06-eliminating-toil.md#ref-idm140087957191392)
- debugging, [Encourage Consistency](04-monitoring.md#ref-idm140087958103328)

  - for data processing pipeline, [Pipeline maturity matrix](13-data-processing-pipelines.md#ref-idm140087954275088)
  - in App Engine errors, [Problem](04-monitoring.md#ref-idm140087958158320)
  - metrics for, [Implementing Purposeful Metrics](04-monitoring.md#ref-idm140087957997936)
- delayed data (in data processing pipeline), [Delayed data](13-data-processing-pipelines.md#ref-idm140087954207952)
- Deming Cycle, [The Deming Cycle](21-organizational-change-management-in-sre.md#ref-idm140087951709424)
- dependencies

  - canarying releases and, [Dependencies and Isolation](16-canarying-releases.md#ref-idm140087953137280)
  - circular dependency, pDNS, [Background](07-simplicity.md#ref-idm140087956865248)
  - effects on availability, [Troubleshooting for Opaque Architectures](06-eliminating-toil.md#ref-idm140087957478064)
  - external dependencies and incident response, [Incident](09-incident-response.md#ref-idm140087956154960)
  - in data processing pipeline, causing failures, [Pipeline dependencies](13-data-processing-pipelines.md#ref-idm140087954194096)
  - modeling, [Modeling Dependencies](02-implementing-slos.md#ref-idm140087958599840)
  - monitoring system metrics from, [Dependencies](04-monitoring.md#ref-idm140087958045008)
  - planning for failure in data processing pipelines, [Plan for Dependency Failure](13-data-processing-pipelines.md#ref-idm140087954530832)
- deployments

  - automated, [Release Engineering Principles](16-canarying-releases.md#ref-idm140087953336496)
  - blue/green, [Blue/Green Deployment](16-canarying-releases.md#ref-idm140087953098432)
  - continuous, [Change Should Be Gradual](01-how-sre-relates-to-devops.md#ref-idm140087959315248)

    - (see also continuous integration and continuous delivery)
  - deploying data processing pipeline to production, [Deploying to production](13-data-processing-pipelines.md#ref-idm140087954454496)
  - partial, performing for data processing pipelines, [Performing a partial deployment](13-data-processing-pipelines.md#ref-idm140087954459200)
  - roll forward deployment vs. simple canary deployment, [A Roll Forward Deployment Versus a Simple Canary Deployment](16-canarying-releases.md#ref-ix_deployrfcan)-[Canary Implementation](16-canarying-releases.md#ref-idm140087953226208)
  - small, [Release Engineering Principles](16-canarying-releases.md#ref-idm140087953333696)
- deprecation phase (service lifecycle), SRE engagement in, [Phase 5: Deprecation](18-sre-engagement-model.md#ref-idm140087952736576)
- depth in postmortems, [Depth](10-postmortem-culture-learning-from-failure.md#ref-idm140087955517952)
- design phase (service lifecycle), SRE engagement in, [Phase 1: Architecture and Design](18-sre-engagement-model.md#ref-idm140087952771248)
- design process (NALSD), [Design Process](12-introducing-non-abstract-large-system-design.md#ref-idm140087954954928)
- destructive testing or fuzzing, [Preexisting bugs](08-on-call.md#ref-idm140087956592672)
- detection time (SLO alerts), [Alerting Considerations](05-alerting-on-slos.md#ref-idm140087957943008)
- development

  - development process in Spotify case study, [Development process](13-data-processing-pipelines.md#ref-idm140087954002912)
  - mapping data processing pipeline development lifecycle, [Map Your Development Lifecycle](13-data-processing-pipelines.md#ref-ix_devmapdpp)-[Deploying to production](13-data-processing-pipelines.md#ref-idm140087954464576)
  - partnership with SRE, critical importance of, [When Can Substitute for Whether](01-how-sre-relates-to-devops.md#ref-idm140087959149776)
  - placing your first SRE in development team, [Placing Your First SRE](20-sre-team-lifecycles.md#ref-idm140087952233648)
  - setting up relationship between SRE and development team, [Setting Up the Relationship](18-sre-engagement-model.md#ref-ix_devSRE)-[Planning and Executing](18-sre-engagement-model.md#ref-idm140087952609216)

    - aligning goals, [Aligning Goals](18-sre-engagement-model.md#ref-ix_devSREalign)-[Aligning Goals](18-sre-engagement-model.md#ref-idm140087952647584)
    - communicating business and production priorities, [Communicating Business and Production Priorities](18-sre-engagement-model.md#ref-idm140087952712352)
    - identifying risks, [Identifying Risks](18-sre-engagement-model.md#ref-idm140087952703824)
    - planning and executing, [Planning and Executing](18-sre-engagement-model.md#ref-idm140087952617504)
    - setting ground rules, [Setting Ground Rules](18-sre-engagement-model.md#ref-idm140087952638768)
  - SRE teams having responsibility for, [Self-regulating workload](20-sre-team-lifecycles.md#ref-idm140087951996432)
  - SRE-to-developer ratio and support of multiple services by single SRE team, [Supporting Multiple Services with a Single SRE Team](18-sre-engagement-model.md#ref-idm140087952531488)
  - SREs sharing ownership with developers, [Share Ownership with Developers](01-how-sre-relates-to-devops.md#ref-idm140087959248192)
  - sustaining an effective ongoing relationship between SRE and development teams, [Sustaining an Effective Ongoing Relationship](18-sre-engagement-model.md#ref-ix_devSREsus)-[Understand differences in communication](18-sre-engagement-model.md#ref-idm140087952551136)
- DevOps

  - about, [Background on DevOps](01-how-sre-relates-to-devops.md#ref-idm140087959349456)
  - accidents, view of, [Accidents Are Normal](01-how-sre-relates-to-devops.md#ref-idm140087959329792)
  - comparing and contrasting with SRE, [Compare and Contrast](01-how-sre-relates-to-devops.md#ref-idm140087959221040)
  - elimination of silos, [No More Silos](01-how-sre-relates-to-devops.md#ref-idm140087959342352)
  - gradual change, [Change Should Be Gradual](01-how-sre-relates-to-devops.md#ref-idm140087959320480)
  - implementation by SRE, [Background on SRE](01-how-sre-relates-to-devops.md#ref-idm140087959293952)
  - interrelation of tooling and culture, [Tooling and Culture Are Interrelated](01-how-sre-relates-to-devops.md#ref-idm140087959308272)
  - measurement as crucial, [Measurement Is Crucial](01-how-sre-relates-to-devops.md#ref-idm140087959304416)
  - organizational context and fostering successful adoption, [Organizational Context and Fostering Successful Adoption](01-how-sre-relates-to-devops.md#ref-ix_DOocadopt)-[Strive for Parity of Esteem: Career and Financial](01-how-sre-relates-to-devops.md#ref-idm140087959139456)
- disaster and recovery testing, practicing with customers, [Step 5: Practice, Practice, Practice](19-sre-reaching-beyond-your-walls.md#ref-idm140087952314336)
- disaster recovery testing (DiRT) at Google, [Drills](09-incident-response.md#ref-idm140087955957808), [Plan for Dependency Failure](13-data-processing-pipelines.md#ref-idm140087954523104)
- diskerase, [Case Study](10-postmortem-culture-learning-from-failure.md#ref-idm140087955933536)
- Display Ads Spiderweb, simplification of (case study), [Background](07-simplicity.md#ref-idm140087956918144)
- distributed SRE teams, running, [Running Cohesive Distributed SRE Teams](18-sre-engagement-model.md#ref-idm140087952501952)
- distributed SREs, [Distributed SREs](20-sre-team-lifecycles.md#ref-idm140087952196496)
- documentation

  - creating and maintaining for data processing pipelines, [Create and Maintain Pipeline Documentation](13-data-processing-pipelines.md#ref-idm140087954515712)
  - Spotify case study, customer integration and support, [Documentation](13-data-processing-pipelines.md#ref-idm140087954039952)
- domain-specific languages (DSLs) for configuration, [Pitfall 5: Using an Existing General-Purpose Scripting Language Like Python, Ruby, or Lua](15-configuration-specifics.md#ref-idm140087953668688)
- domain-specific optimization (excessive) in configurations, [Pitfall 3: Building Too Much Domain-Specific Optimization](15-configuration-specifics.md#ref-idm140087953689200)
- draining requests away from buggy system elements, [Mitigation delay](08-on-call.md#ref-idm140087956490080)
- drills (incident management), [Drills](09-incident-response.md#ref-idm140087955964480)
- dropping work, [Prioritize and triage within one quarter](17-identifying-and-recovering-from-overload.md#ref-idm140087952818784)
- durability SLI, [A Worked Example](02-implementing-slos.md#ref-idm140087958941984)
- duration parameter (alerts), incrementing, [3: Incrementing Alert Duration](05-alerting-on-slos.md#ref-idm140087957879584)
-->

- 仪表盘

  - 与客户建立共享的 SLO 仪表盘， [第二步：审查监控体系，建立共享仪表盘](19-sre-reaching-beyond-your-walls.md#ref-idm140087952339744)
  - 对于数据处理流水线， [流水线成熟度矩阵](13-data-processing-pipelines.md#ref-idm140087954269184)
  - 提供 SLO， [仪表盘与报告](02-implementing-slos.md#ref-idm140087958759344)
  - 监控中的独立仪表盘系统， [优先采用松耦合设计](04-monitoring.md#ref-idm140087958078784)
  - 显示 SLI 趋势， [仪表盘与报告](02-implementing-slos.md#ref-idm140087958750320)
  - 代客仪表盘，家得宝案例研究， [VALET 仪表盘](03-slo-engineering-case-studies.md#ref-idm140087958301312)
- 数据分析流水线，案例研究， [案例二：数据分析流水线](18-sre-engagement-model.md#ref-ix_dataanal)-[下线](18-sre-engagement-model.md#ref-idm140087952444592)
- 数据分析， [数据分析](13-data-processing-pipelines.md#ref-idm140087954636800)
- 数据收集以监控值班加载中的原因， [数据质量](08-on-call.md#ref-idm140087956433920)
- 数据正确性， [数据正确性](13-data-processing-pipelines.md#ref-idm140087954558576)
- 配置信息的数据格式， [将配置与生成的数据分开](14-configuration-design-and-best-practices.md#ref-idm140087953851280)
- 数据新鲜度， [数据新鲜度](13-data-processing-pipelines.md#ref-idm140087954570544)
- 数据隔离， [数据隔离与负载均衡](13-data-processing-pipelines.md#ref-idm140087954547040)

  - 金丝雀部署版本和 [依赖关系与隔离](16-canarying-releases.md#ref-idm140087953135120)
  - 在非交互式系统中， [非交互式系统中的金丝雀发布](16-canarying-releases.md#ref-idm140087953122576)
- 数据处理流水线， [数据处理流水线](13-data-processing-pipelines.md#ref-ix_dppipe)-[结语](13-data-processing-pipelines.md#ref-idm140087953968624)

  - 最佳实践， [流水线最佳实践](13-data-processing-pipelines.md#ref-ix_dppipebp)-[规划升级处理路径](13-data-processing-pipelines.md#ref-idm140087954401408)

    - 坚持访问控制和安全策略， [遵守访问控制和安全策略](13-data-processing-pipelines.md#ref-idm140087954410832)
    - 创建和维护流水线文档， [编写和维护流水线文档](13-data-processing-pipelines.md#ref-idm140087954516320)
    - 定义和衡量服务等级目标， [定义并度量服务等级目标](13-data-processing-pipelines.md#ref-ix_dppipebpSLO)-[端到端度量](13-data-processing-pipelines.md#ref-idm140087954553888)
    - 实施自动扩展和资源规划， [实施自动扩缩容与资源规划](13-data-processing-pipelines.md#ref-idm140087954436896)
    - 映射你的开发生命周期， [梳理开发生命周期](13-data-processing-pipelines.md#ref-ix_dppipebpmap)-[部署到生产环境](13-data-processing-pipelines.md#ref-idm140087954455472)
    - 规划升级路径， [规划升级处理路径](13-data-processing-pipelines.md#ref-idm140087954409904)
    - 计划依赖失败， [为依赖项故障做好准备](13-data-processing-pipelines.md#ref-idm140087954538192)
    - 减少热点和工作负载模式， [减少热点，平衡工作负载](13-data-processing-pipelines.md#ref-idm140087954450224)
  - 案例研究，Spotify， [案例研究：Spotify](13-data-processing-pipelines.md#ref-ix_dppipecsSP)-[小结](13-data-processing-pipelines.md#ref-idm140087953963264)

    - 客户集成和支持， [客户接入与支持](13-data-processing-pipelines.md#ref-ix_dppipecsSPcus)-[事件处理](13-data-processing-pipelines.md#ref-idm140087953977136)
    - 活动交付， [事件投递](13-data-processing-pipelines.md#ref-idm140087954146912)
    - 事件传递系统设计和架构， [事件投递系统的设计与架构](13-data-processing-pipelines.md#ref-idm140087954141840)
    - 事件传递系统操作， [事件投递系统的运维](13-data-processing-pipelines.md#ref-ix_dppipeevdelop)-[完整性](13-data-processing-pipelines.md#ref-idm140087954067488)
  - 失败，预防和应对， [预防和应对流水线故障](13-data-processing-pipelines.md#ref-ix_dppipefail)-[区域级服务中断](13-data-processing-pipelines.md#ref-idm140087954157744)

    - 潜在原因， [流水线依赖项](13-data-processing-pipelines.md#ref-idm140087954183472)
    - 潜在的故障模式， [数据延迟](13-data-processing-pipelines.md#ref-idm140087954211440)
  - 流水线应用， [流水线的应用场景](13-data-processing-pipelines.md#ref-ix_dppipeapp)-[机器学习](13-data-processing-pipelines.md#ref-idm140087954585888)

    - 数据分析， [数据分析](13-data-processing-pipelines.md#ref-idm140087954634304)
    - 事件处理和数据转换， [通过事件处理和数据转换整理数据](13-data-processing-pipelines.md#ref-idm140087954663632)
    - 机器学习， [机器学习](13-data-processing-pipelines.md#ref-idm140087954623072)
  - 要求和设计， [流水线需求与设计](13-data-processing-pipelines.md#ref-ix_dppipereq)-[采用微服务方式构建流水线](13-data-processing-pipelines.md#ref-idm140087954330176)

    - 检查点， [设置检查点](13-data-processing-pipelines.md#ref-idm140087954348976)
    - 代码模式， [代码模式](13-data-processing-pipelines.md#ref-idm140087954346944)
    - 特点， [需要哪些功能？](13-data-processing-pipelines.md#ref-idm140087954397104)
    - 幂等和两相突变， [幂等变更与两阶段变更](13-data-processing-pipelines.md#ref-idm140087954363680)
    - 流水线生产准备， [流水线上线准备](13-data-processing-pipelines.md#ref-ix_dppipereqpr)-[预防和应对流水线故障](13-data-processing-pipelines.md#ref-idm140087954224560)
- 仅数据语言（配置）， [陷阱一：忽视配置本质上是编程语言问题](15-configuration-specifics.md#ref-idm140087953707856)
- 数据中心

  - AdWords 示例中的多数据中心， [多数据中心](12-introducing-non-abstract-large-system-design.md#ref-idm140087954750784)
  - 使用自动化来减少琐碎事务，案例研究， [案例一：通过自动化减少数据中心的琐碎事务](06-eliminating-toil.md#ref-ix_dactrcase)-[从全局考虑问题](06-eliminating-toil.md#ref-idm140087957191392)
- 调试， [提高一致性](04-monitoring.md#ref-idm140087958103328)

  - 对于数据处理流水线， [流水线成熟度矩阵](13-data-processing-pipelines.md#ref-idm140087954275088)
  - 在 App Engine 错误中， [问题](04-monitoring.md#ref-idm140087958158320)
  - 指标， [按用途设计指标](04-monitoring.md#ref-idm140087957997936)
- 延迟数据（在数据处理流水线中）， [数据延迟](13-data-processing-pipelines.md#ref-idm140087954207952)
- 戴明周期， [戴明循环](21-organizational-change-management-in-sre.md#ref-idm140087951709424)
- 依赖

  - 金丝雀部署版本和 [依赖关系与隔离](16-canarying-releases.md#ref-idm140087953137280)
  - 循环依赖，PDN， [背景](07-simplicity.md#ref-idm140087956865248)
  - 对可用性的影响， [在不透明的架构中排查故障](06-eliminating-toil.md#ref-idm140087957478064)
  - 外部依赖和事件响应， [事件经过](09-incident-response.md#ref-idm140087956154960)
  - 在数据处理流水线中，导致故障， [流水线依赖项](13-data-processing-pipelines.md#ref-idm140087954194096)
  - 造型， [依赖关系建模](02-implementing-slos.md#ref-idm140087958599840)
  - 监控系统指标， [依赖项](04-monitoring.md#ref-idm140087958045008)
  - 规划数据处理流水线故障， [为依赖项故障做好准备](13-data-processing-pipelines.md#ref-idm140087954530832)
- 部署

  - 自动化， [发布工程原则](16-canarying-releases.md#ref-idm140087953336496)
  - 蓝绿， [蓝绿部署](16-canarying-releases.md#ref-idm140087953098432)
  - 连续， [逐步实施变更](01-how-sre-relates-to-devops.md#ref-idm140087959315248)

    - （另见持续集成和持续交付）
  - 将数据处理流水线部署到生产中， [部署到生产环境](13-data-processing-pipelines.md#ref-idm140087954454496)
  - 部分，执行数据处理流水线， [局部部署](13-data-processing-pipelines.md#ref-idm140087954459200)
  - 前滚部署与简单的金丝雀部署， [对比前向部署和简单的金丝雀部署](16-canarying-releases.md#ref-ix_deployrfcan)-[实现金丝雀发布](16-canarying-releases.md#ref-idm140087953226208)
  - 小， [发布工程原则](16-canarying-releases.md#ref-idm140087953333696)
- 弃用阶段（服务生命周期），SRE 参与， [阶段五：弃用](18-sre-engagement-model.md#ref-idm140087952736576)
- 事后复盘的深度， [分析深入](10-postmortem-culture-learning-from-failure.md#ref-idm140087955517952)
- 设计阶段（服务生命周期），SRE 参与， [阶段一：架构与设计](18-sre-engagement-model.md#ref-idm140087952771248)
- 设计流程（NALSD）， [设计过程](12-introducing-non-abstract-large-system-design.md#ref-idm140087954954928)
- 破坏性测试或模糊测试， [已有缺陷](08-on-call.md#ref-idm140087956592672)
- 检测时间（SLO 告警）， [设计告警时的考量](05-alerting-on-slos.md#ref-idm140087957943008)
- 发育

  - Spotify 案例研究中的开发过程， [开发流程](13-data-processing-pipelines.md#ref-idm140087954002912)
  - 映射数据处理流水线开发生命周期， [梳理开发生命周期](13-data-processing-pipelines.md#ref-ix_devmapdpp)-[部署到生产环境](13-data-processing-pipelines.md#ref-idm140087954464576)
  - 与 SRE 的伙伴关系，至关重要的重要性， [把“做不做”换成“何时做”](01-how-sre-relates-to-devops.md#ref-idm140087959149776)
  - 将你的第一个 SRE 置于开发团队中， [确定第一位 SRE 工程师的归属](20-sre-team-lifecycles.md#ref-idm140087952233648)
  - 建立 SRE 与开发团队之间的关系， [建立协作关系](18-sre-engagement-model.md#ref-ix_devSRE)-[规划与执行](18-sre-engagement-model.md#ref-idm140087952609216)

    - 调整目标， [统一目标](18-sre-engagement-model.md#ref-ix_devSREalign)-[统一目标](18-sre-engagement-model.md#ref-idm140087952647584)
    - 沟通业务和生产优先事项， [沟通业务和生产运维的优先事项](18-sre-engagement-model.md#ref-idm140087952712352)
    - 识别风险， [识别风险](18-sre-engagement-model.md#ref-idm140087952703824)
    - 规划和执行， [规划与执行](18-sre-engagement-model.md#ref-idm140087952617504)
    - 制定基本规则， [制定基本规则](18-sre-engagement-model.md#ref-idm140087952638768)
  - 有责任的 SRE 团队， [自主调节工作负荷](20-sre-team-lifecycles.md#ref-idm140087951996432)
  - 单一 SRE 团队对多项服务的 SRE-与开发人员的比率和支持， [由一个 SRE 团队支持多项服务](18-sre-engagement-model.md#ref-idm140087952531488)
  - SRE 与开发人员共享所有权， [与开发人员共同承担责任](01-how-sre-relates-to-devops.md#ref-idm140087959248192)
  - 保持 SRE 与开发团队之间有效的持续关系， [维持有效的长期协作](18-sre-engagement-model.md#ref-ix_devSREsus)-[理解沟通方式的差异](18-sre-engagement-model.md#ref-idm140087952551136)
- 发展行动

  - 关于， [DevOps 的背景](01-how-sre-relates-to-devops.md#ref-idm140087959349456)
  - 事故，视野， [意外在所难免](01-how-sre-relates-to-devops.md#ref-idm140087959329792)
  - 与 SRE 比较和对比， [异同对比](01-how-sre-relates-to-devops.md#ref-idm140087959221040)
  - 消除部门壁垒， [打破部门壁垒](01-how-sre-relates-to-devops.md#ref-idm140087959342352)
  - 渐渐的变化， [逐步实施变更](01-how-sre-relates-to-devops.md#ref-idm140087959320480)
  - 由 SRE 实施， [SRE 的背景](01-how-sre-relates-to-devops.md#ref-idm140087959293952)
  - 工具和文化的相互关系， [工具与文化相互影响](01-how-sre-relates-to-devops.md#ref-idm140087959308272)
  - 测量为关键， [度量至关重要](01-how-sre-relates-to-devops.md#ref-idm140087959304416)
  - 组织环境和促进成功采用， [结合组织实际推动落地](01-how-sre-relates-to-devops.md#ref-ix_DOocadopt)-[让不同岗位在职业发展和薪酬上得到同等重视](01-how-sre-relates-to-devops.md#ref-idm140087959139456)
- 灾难和恢复测试，与客户一起练习， [第五步：反复演练](19-sre-reaching-beyond-your-walls.md#ref-idm140087952314336)
- Google 的灾难恢复测试（Dirt）， [演练](09-incident-response.md#ref-idm140087955957808), [为依赖项故障做好准备](13-data-processing-pipelines.md#ref-idm140087954523104)
- 磁盘， [案例研究](10-postmortem-culture-learning-from-failure.md#ref-idm140087955933536)
- 显示广告蜘蛛网，简化（案例研究）， [背景](07-simplicity.md#ref-idm140087956918144)
- 分布式 SRE 团队，运行， [保持分布式 SRE 团队的凝聚力](18-sre-engagement-model.md#ref-idm140087952501952)
- 分布式 SRE， [分散在不同团队中的 SRE 工程师](20-sre-team-lifecycles.md#ref-idm140087952196496)
- 文档

  - 为数据处理流水线创建和维护， [编写和维护流水线文档](13-data-processing-pipelines.md#ref-idm140087954515712)
  - Spotify 案例研究、客户集成和支持 [文档](13-data-processing-pipelines.md#ref-idm140087954039952)
- 用于配置的特定于域的语言（DSL） [陷阱五：直接使用 Python、Ruby、Lua 等通用脚本语言](15-configuration-specifics.md#ref-idm140087953668688)
- 配置中的特定领域优化（过度）， [陷阱三：过度针对特定领域优化](15-configuration-specifics.md#ref-idm140087953689200)
- 将请求从存在缺陷的系统组件上移走， [止血耗时](08-on-call.md#ref-idm140087956490080)
- 演习（事件管理）， [演练](09-incident-response.md#ref-idm140087955964480)
- 放弃工作， [在一个季度内完成任务分类和优先级排序](17-identifying-and-recovering-from-overload.md#ref-idm140087952818784)
- 耐久性 SLI [完整示例](02-implementing-slos.md#ref-idm140087958941984)
- 持续时间参数（告警），递增， [方法三：增加触发告警所需的持续时间](05-alerting-on-slos.md#ref-idm140087957879584)

<!-- English original
<a id="sec-5"></a>
-->

<a id="sec-5"></a>

<!-- English original
## E
-->

## E

<!-- English original
- ease of implementation and transparency

  - for data processing pipeline, [Pipeline maturity matrix](13-data-processing-pipelines.md#ref-idm140087954256816)
- emergency response, practicing, [Identification delay](08-on-call.md#ref-idm140087956533104)
- emotion-based models for change management, [Emotion-Based Models](21-organizational-change-management-in-sre.md#ref-idm140087951723200)
- end-to-end measurement for data processing pipeline SLOs, [End-to-end measurement](13-data-processing-pipelines.md#ref-idm140087954544064)
- ending SRE engagements, [Ending the Relationship](18-sre-engagement-model.md#ref-ix_endSRE)-[Decommission](18-sre-engagement-model.md#ref-idm140087952458400)

  - case study, Ares, [Case Study 1: Ares](18-sre-engagement-model.md#ref-ix_endSREcs)-[Case Study 1: Ares](18-sre-engagement-model.md#ref-idm140087952466352)
  - case study, data analysis pipeline, [Case Study 2: Data Analysis Pipeline](18-sre-engagement-model.md#ref-idm140087952464000)
- Equal-Cost Multi-Path (ECMP) forwarding, [Maglev](11-managing-load.md#ref-idm140087955248656)
- error budgets, [Introduction of SLOs: A Journey in Progress](03-slo-engineering-case-studies.md#ref-idm140087958500736)

  - (see also service level objectives)
  - addressing missed SLO caused by a dependency, [Modeling Dependencies](02-implementing-slos.md#ref-idm140087958605392)
  - adjusting priorities according to, [Adjusting Priorities According to Your SLOs and Error Budget](18-sre-engagement-model.md#ref-idm140087952570640)
  - agreed-upon by SRE and development teams for a service, [Setting Ground Rules](18-sre-engagement-model.md#ref-idm140087952624064)
  - alerting on burn rate, [4: Alert on Burn Rate](05-alerting-on-slos.md#ref-idm140087957858896)

    - multiple alarms, [5: Multiple Burn Rate Alerts](05-alerting-on-slos.md#ref-idm140087957811888)
    - multiwindow, multi-burn-rate alerts, [6: Multiwindow, Multi-Burn-Rate Alerts](05-alerting-on-slos.md#ref-idm140087957771840)
  - calculating, [What to Measure: Using SLIs](02-implementing-slos.md#ref-idm140087959037664)
  - dashboard showing error budget consumption, [Dashboards and Reports](02-implementing-slos.md#ref-idm140087958744400)
  - decision making using, [Decision Making Using SLOs and Error Budgets](02-implementing-slos.md#ref-ix_errbudec)-[Advanced Topics](02-implementing-slos.md#ref-idm140087958649904)
  - documenting error budget policy, [Documenting the SLO and Error Budget Policy](02-implementing-slos.md#ref-idm140087958780176)
  - establishing error budget policy, [Establishing an Error Budget Policy](02-implementing-slos.md#ref-idm140087958798912)
  - example policy, [Service Overview](appendix-b-example-error-budget-policy.md#ref-ix_errbudex)-[Background](appendix-b-example-error-budget-policy.md#ref-idm140087951389280)
  - for example game service, [Error Budget](appendix-a-example-slo-document.md#ref-idm140087951449376)
  - low-traffic services and error budget alerting, [Low-Traffic Services and Error Budget Alerting](05-alerting-on-slos.md#ref-ix_errbudalrt)-[Extreme Availability Goals](05-alerting-on-slos.md#ref-idm140087957667856)

    - combining services, [Combining Services](05-alerting-on-slos.md#ref-idm140087957701120)
    - generating artificial traffic, [Generating Artificial Traffic](05-alerting-on-slos.md#ref-idm140087957709888)
    - lowering the SLO or increasing the window, [Lowering the SLO or Increasing the Window](05-alerting-on-slos.md#ref-idm140087957682080)
    - making service and infrastructure changes, [Making Service and Infrastructure Changes](05-alerting-on-slos.md#ref-idm140087957696000)
  - minimizing risk to by canarying releases, [Minimizing Risk to SLOs and the Error Budget](16-canarying-releases.md#ref-idm140087953212736)
  - prerequisites for adopting as SRE approach, [Getting Started](02-implementing-slos.md#ref-idm140087959078960)
  - reliability targets and, [Reliability Targets and Error Budgets](02-implementing-slos.md#ref-idm140087959059888)
  - rolling back recent changes and, [Mitigation delay](08-on-call.md#ref-idm140087956500400)
  - support tickets per day vs. measured loss in budget, [Improving the Quality of Your SLO](02-implementing-slos.md#ref-idm140087958726576)
- errors

  - alerting for target error rate over SLO threshold, [1: Target Error Rate ≥ SLO Threshold](05-alerting-on-slos.md#ref-idm140087957931136)
  - debugging in different monitoring systems, [Problem](04-monitoring.md#ref-idm140087958155840)
  - defining SLOs for in Home Depot case study, [Errors](03-slo-engineering-case-studies.md#ref-idm140087958370592)
  - errors per hour metric in canary deployment, [Requirements on Monitoring Data](16-canarying-releases.md#ref-idm140087953107904)
  - increased alert window for SLO errors, [2: Increased Alert Window](05-alerting-on-slos.md#ref-idm140087957902672)
  - measurement in Home Depot case study, [The SLO Culture Project](03-slo-engineering-case-studies.md#ref-idm140087958416400)
- evangelism, SLOs at Home Depot, [The SLO Culture Project](03-slo-engineering-case-studies.md#ref-idm140087958428784), [Evangelizing SLOs](03-slo-engineering-case-studies.md#ref-idm140087958345344)
- events

  - event delivery in Spotify case study, [Event Delivery](13-data-processing-pipelines.md#ref-idm140087954152304)
  - event processing to order or structure data, [Event Processing/Data Transformation to Order or Structure Data](13-data-processing-pipelines.md#ref-idm140087954640848)
- Evernote, SLO case study, [Evernote’s SLO Story](03-slo-engineering-case-studies.md#ref-ix_Evcase)-[Current State](03-slo-engineering-case-studies.md#ref-idm140087958459712)

  - current state of SLO use and practice, [Current State](03-slo-engineering-case-studies.md#ref-idm140087958463632)
  - introduction of SLOs, journey in progress, [Introduction of SLOs: A Journey in Progress](03-slo-engineering-case-studies.md#ref-ix_Evcaseintr)-[Introduction of SLOs: A Journey in Progress](03-slo-engineering-case-studies.md#ref-idm140087958488864)
  - why Evernote adopted SRE model, [Why Did Evernote Adopt the SRE Model?](03-slo-engineering-case-studies.md#ref-idm140087958544896)
- extract, transform, load (ETL) model, [Event Processing/Data Transformation to Order or Structure Data](13-data-processing-pipelines.md#ref-idm140087954647344)

  - ETL pipelines, [Event Processing/Data Transformation to Order or Structure Data](13-data-processing-pipelines.md#ref-idm140087954662576)
  - in Spotify case study, [Extract Transform Load](13-data-processing-pipelines.md#ref-idm140087954118384)
-->

- 易于实施和透明度

  - 对于数据处理流水线， [流水线成熟度矩阵](13-data-processing-pipelines.md#ref-idm140087954256816)
- 应急响应，练习， [识别耗时](08-on-call.md#ref-idm140087956533104)
- 基于情感的变革管理模型， [基于情绪的模型](21-organizational-change-management-in-sre.md#ref-idm140087951723200)
- 数据处理流水线 SLO 的端到端测量， [端到端度量](13-data-processing-pipelines.md#ref-idm140087954544064)
- 结束 SRE 约定， [结束协作关系](18-sre-engagement-model.md#ref-ix_endSRE)-[下线](18-sre-engagement-model.md#ref-idm140087952458400)

  - 案例研究，阿瑞斯， [案例一：Ares](18-sre-engagement-model.md#ref-ix_endSREcs)-[案例一：Ares](18-sre-engagement-model.md#ref-idm140087952466352)
  - 案例研究，数据分析流水线， [案例二：数据分析流水线](18-sre-engagement-model.md#ref-idm140087952464000)
- 等成本多路径（ECMP）转发， [Maglev](11-managing-load.md#ref-idm140087955248656)
- 错误预算， [引入 SLO 的历程](03-slo-engineering-case-studies.md#ref-idm140087958500736)

  - （另请参阅服务等级目标）
  - 解决因依赖性导致的错过的 SLO， [依赖关系建模](02-implementing-slos.md#ref-idm140087958605392)
  - 按优先级调整， [根据 SLO 和错误预算调整优先级](18-sre-engagement-model.md#ref-idm140087952570640)
  - SRE 和开发团队商定的服务， [制定基本规则](18-sre-engagement-model.md#ref-idm140087952624064)
  - 警告错误预算消耗速率， [方法四：按错误预算消耗速率告警](05-alerting-on-slos.md#ref-idm140087957858896)

    - 多个报警， [方法五：按多档消耗速率告警](05-alerting-on-slos.md#ref-idm140087957811888)
    - 多窗口，多错误预算消耗速率告警， [方法六：结合多个窗口和多档消耗速率告警](05-alerting-on-slos.md#ref-idm140087957771840)
  - 计算， [用 SLI 确定度量对象](02-implementing-slos.md#ref-idm140087959037664)
  - 显示错误预算消耗的仪表盘， [仪表盘与报告](02-implementing-slos.md#ref-idm140087958744400)
  - 使用决策， [利用 SLO 和错误预算做决策](02-implementing-slos.md#ref-ix_errbudec)-[进阶主题](02-implementing-slos.md#ref-idm140087958649904)
  - 记录错误预算策略， [记录 SLO 和错误预算策略](02-implementing-slos.md#ref-idm140087958780176)
  - 制定错误预算策略， [制定错误预算策略](02-implementing-slos.md#ref-idm140087958798912)
  - 示例政策， [服务概览](appendix-b-example-error-budget-policy.md#ref-ix_errbudex)-[背景](appendix-b-example-error-budget-policy.md#ref-idm140087951389280)
  - 例如游戏服务， [错误预算](appendix-a-example-slo-document.md#ref-idm140087951449376)
  - 低流量服务和错误预算告警， [低流量服务与错误预算告警](05-alerting-on-slos.md#ref-ix_errbudalrt)-[极高的可用性目标](05-alerting-on-slos.md#ref-idm140087957667856)

    - 结合服务， [合并多个服务](05-alerting-on-slos.md#ref-idm140087957701120)
    - 产生人工流量， [生成模拟流量](05-alerting-on-slos.md#ref-idm140087957709888)
    - 降低 SLO 或增加窗口， [降低 SLO 或延长窗口](05-alerting-on-slos.md#ref-idm140087957682080)
    - 改变服务和基础设施， [调整服务和基础设施](05-alerting-on-slos.md#ref-idm140087957696000)
  - 最大限度地减少金丝雀部署版本的风险， [尽量降低违反 SLO 和耗尽错误预算的风险](16-canarying-releases.md#ref-idm140087953212736)
  - 采用 SRE 方法的先决条件， [如何起步](02-implementing-slos.md#ref-idm140087959078960)
  - 可靠性目标和 [可靠性目标与错误预算](02-implementing-slos.md#ref-idm140087959059888)
  - 回滚最近的变化和， [止血耗时](08-on-call.md#ref-idm140087956500400)
  - 每天支持工单与预算损失的支持工单， [提高 SLO 的质量](02-implementing-slos.md#ref-idm140087958726576)
- 错误

  - 告警 SLO 阈值上的目标错误率， [方法一：目标错误率 ≥ SLO 阈值](05-alerting-on-slos.md#ref-idm140087957931136)
  - 在不同的监控系统中进行调试， [问题](04-monitoring.md#ref-idm140087958155840)
  - 在家得宝案例研究中定义 SLO， [错误](03-slo-engineering-case-studies.md#ref-idm140087958370592)
  - 金丝雀部署中的每小时错误度量， [对监控数据的要求](16-canarying-releases.md#ref-idm140087953107904)
  - SLO 错误的告警窗口增加， [方法二：延长告警窗口](05-alerting-on-slos.md#ref-idm140087957902672)
  - 家得宝案例研究中的测量， [SLO 文化项目](03-slo-engineering-case-studies.md#ref-idm140087958416400)
- 传福音，家得宝的 SLO， [SLO 文化项目](03-slo-engineering-case-studies.md#ref-idm140087958428784), [推广 SLO](03-slo-engineering-case-studies.md#ref-idm140087958345344)
- 事件

  - Spotify 案例研究中的事件交付， [事件投递](13-data-processing-pipelines.md#ref-idm140087954152304)
  - 事件处理以订购或结构数据， [通过事件处理和数据转换整理数据](13-data-processing-pipelines.md#ref-idm140087954640848)
- Evernote，SLO 案例研究， [Evernote 的 SLO 实践](03-slo-engineering-case-studies.md#ref-ix_Evcase)-[现状](03-slo-engineering-case-studies.md#ref-idm140087958459712)

  - SLO 使用和实践的现状， [现状](03-slo-engineering-case-studies.md#ref-idm140087958463632)
  - SLO 的介绍，正在进行的旅程， [引入 SLO 的历程](03-slo-engineering-case-studies.md#ref-ix_Evcaseintr)-[引入 SLO 的历程](03-slo-engineering-case-studies.md#ref-idm140087958488864)
  - 为什么 Evernote 采用 SRE 模型， [Evernote 为什么采用 SRE 模式？](03-slo-engineering-case-studies.md#ref-idm140087958544896)
- 提取、变换、加载（ETL）模型， [通过事件处理和数据转换整理数据](13-data-processing-pipelines.md#ref-idm140087954647344)

  - ETL 流水线， [通过事件处理和数据转换整理数据](13-data-processing-pipelines.md#ref-idm140087954662576)
  - 在 Spotify 案例研究中， [抽取、转换和加载](13-data-processing-pipelines.md#ref-idm140087954118384)

<!-- English original
<a id="sec-6"></a>
-->

<a id="sec-6"></a>

<!-- English original
## F
-->

## F

<!-- English original
- failures, [Accidents Are Normal](01-how-sre-relates-to-devops.md#ref-idm140087959326080)

  - data processing pipeline, prevention and response, [Pipeline Failures: Prevention and Response](13-data-processing-pipelines.md#ref-ix_faildpp)-[Region-level outage](13-data-processing-pipelines.md#ref-idm140087954161808)

    - potential causes, [Pipeline dependencies](13-data-processing-pipelines.md#ref-idm140087954182320)
    - potential failure modes, [Delayed data](13-data-processing-pipelines.md#ref-idm140087954210912)
  - dependency failure in data processing pipeline, [Plan for Dependency Failure](13-data-processing-pipelines.md#ref-idm140087954539792)
  - failure tolerance in data processing pipeline, [Pipeline maturity matrix](13-data-processing-pipelines.md#ref-idm140087954307568)
  - handling mistakes appropriately, [Handling Mistakes Appropriately](18-sre-engagement-model.md#ref-idm140087952565328)
  - not passing off blame for, [It’s Better to Fix It Yourself; Don’t Blame Someone Else](01-how-sre-relates-to-devops.md#ref-idm140087959170224)
  - reducing cost of, [Move Fast by Reducing the Cost of Failure](01-how-sre-relates-to-devops.md#ref-idm140087959256832)
- feature isolation, [Mitigation delay](08-on-call.md#ref-idm140087956493696)
- features

  - feature coverage in SRE with customers, [Be Thoughtful and Disciplined](19-sre-reaching-beyond-your-walls.md#ref-idm140087952296784)
  - planning for data processing pipelines, [What Features Do You Need?](13-data-processing-pipelines.md#ref-idm140087954398128)
  - separating feature launches from binary releases, [Balancing Release Velocity and Reliability](16-canarying-releases.md#ref-idm140087953290336)
  - tradeoffs between feature velocity and reliability, [Reliability Targets and Error Budgets](02-implementing-slos.md#ref-idm140087959053360)
- feedback from users, toil management with, [Use Feedback to Improve](06-eliminating-toil.md#ref-idm140087957377280)
- finger pointing in postmortems, [Counterproductive finger pointing](10-postmortem-culture-learning-from-failure.md#ref-idm140087955806400)
- follow-up to pager alerts, rigor in, [Rigor of follow-up](08-on-call.md#ref-idm140087956465328)
- follow-up to postmortems, [Postmortem follow-up](10-postmortem-culture-learning-from-failure.md#ref-idm140087955335072)
- forming your first SRE team, [Forming](20-sre-team-lifecycles.md#ref-idm140087952170880)
- Four Golden Signals, [The SLO Culture Project](03-slo-engineering-case-studies.md#ref-idm140087958413472), [Dependencies](04-monitoring.md#ref-idm140087958040736)
- freshness

  - data freshness SLOs for data processing pipeline, [Data freshness](13-data-processing-pipelines.md#ref-idm140087954572352)
  - of data in monitoring system, [Speed](04-monitoring.md#ref-idm140087958228832)
- freshness SLI, [A Worked Example](02-implementing-slos.md#ref-idm140087958951008)

  - implementation for pipeline freshness, [Pipeline freshness, coverage, and correctness](02-implementing-slos.md#ref-idm140087958908144)
- funding and hiring (SREs), [SRE Funding and Hiring](20-sre-team-lifecycles.md#ref-idm140087951808512)
- future protection from overload, [Protect yourself in the future](17-identifying-and-recovering-from-overload.md#ref-idm140087952812816)
-->

- 失败， [意外在所难免](01-how-sre-relates-to-devops.md#ref-idm140087959326080)

  - 数据处理流水线，预防和响应， [预防和应对流水线故障](13-data-processing-pipelines.md#ref-ix_faildpp)-[区域级服务中断](13-data-processing-pipelines.md#ref-idm140087954161808)

    - 潜在原因， [流水线依赖项](13-data-processing-pipelines.md#ref-idm140087954182320)
    - 潜在的故障模式， [数据延迟](13-data-processing-pipelines.md#ref-idm140087954210912)
  - 数据处理流水线中的依赖失败， [为依赖项故障做好准备](13-data-processing-pipelines.md#ref-idm140087954539792)
  - 数据处理流水线中的故障容限， [流水线成熟度矩阵](13-data-processing-pipelines.md#ref-idm140087954307568)
  - 妥善处理错误， [妥善处理失误](18-sre-engagement-model.md#ref-idm140087952565328)
  - 不把责备放下， [主动解决问题，避免指责他人](01-how-sre-relates-to-devops.md#ref-idm140087959170224)
  - 降低成本， [降低失败成本，加快迭代](01-how-sre-relates-to-devops.md#ref-idm140087959256832)
- 功能隔离， [止血耗时](08-on-call.md#ref-idm140087956493696)
- 面貌

  - 与客户的 SRE 功能覆盖， [深思熟虑，严守规范](19-sre-reaching-beyond-your-walls.md#ref-idm140087952296784)
  - 规划数据处理流水线， [需要哪些功能？](13-data-processing-pipelines.md#ref-idm140087954398128)
  - 将功能与二进制版本分开， [平衡发布速度与可靠性](16-canarying-releases.md#ref-idm140087953290336)
  - 特征速度和可靠性之间的权衡， [可靠性目标与错误预算](02-implementing-slos.md#ref-idm140087959053360)
- 来自用户的反馈，琐碎事务管理， [根据反馈改进](06-eliminating-toil.md#ref-idm140087957377280)
- 事后复盘中的指尖， [相互指责，适得其反](10-postmortem-culture-learning-from-failure.md#ref-idm140087955806400)
- 跟进值班告警，严谨， [后续跟进是否到位](08-on-call.md#ref-idm140087956465328)
- 事后复盘的跟进， [复盘后续跟进](10-postmortem-culture-learning-from-failure.md#ref-idm140087955335072)
- 组建你的第一个 SRE 团队， [组建期](20-sre-team-lifecycles.md#ref-idm140087952170880)
- 四个金色信号， [SLO 文化项目](03-slo-engineering-case-studies.md#ref-idm140087958413472), [依赖项](04-monitoring.md#ref-idm140087958040736)
- 新鲜

  - 用于数据处理流水线的数据新鲜度 SLO， [数据新鲜度](13-data-processing-pipelines.md#ref-idm140087954572352)
  - 监测系统中的数据， [速度](04-monitoring.md#ref-idm140087958228832)
- 新鲜度 SLI [完整示例](02-implementing-slos.md#ref-idm140087958951008)

  - 流水线新鲜度的实现， [数据流水线的新鲜度、覆盖率和正确性](02-implementing-slos.md#ref-idm140087958908144)
- 资金和招聘（SRE）， [SRE 经费与招聘](20-sre-team-lifecycles.md#ref-idm140087951808512)
- 未来过载保护， [避免今后再次过载](17-identifying-and-recovering-from-overload.md#ref-idm140087952812816)

<!-- English original
<a id="sec-7"></a>
-->

<a id="sec-7"></a>

<!-- English original
## G
-->

## G

<!-- English original
- G Suite Team Drive, [What We Decided to Do](06-eliminating-toil.md#ref-idm140087957128448)
- GCE (see Google Compute Engine)
- GCLB (Google Cloud Load Balancer), [Google Cloud Load Balancing](11-managing-load.md#ref-idm140087955291344)

  - (see also Google Cloud Load Balancing)
- general availability phase (service lifecycle), SRE engagement in, [Phase 4: General Availability](18-sre-engagement-model.md#ref-idm140087952742864)
- generic mitigations, [What could have been handled better?](09-incident-response.md#ref-idm140087956137776)

  - useful, in GKE CreateCluster failure case study, [What could have been handled better?](09-incident-response.md#ref-idm140087956127856)
- geographical splits (SRE teams), [Geographical Splits](20-sre-team-lifecycles.md#ref-idm140087951945360)

  - finance, travel budget, [Finance: Travel budget](20-sre-team-lifecycles.md#ref-idm140087951886320)
  - leadership, joint ownership of a service, [Leadership: Joint ownership of a service](20-sre-team-lifecycles.md#ref-idm140087951879184)
  - parity, distributing work and avoiding a night shift, [Parity: Distributing Work Between Offices and Avoiding a “Night Shift”](20-sre-team-lifecycles.md#ref-idm140087951922704)
  - people and projects, seeding the team, [People and projects: Seeding the team](20-sre-team-lifecycles.md#ref-idm140087951929632)
  - placement, and having three shifts, [Placement: What about having three shifts?](20-sre-team-lifecycles.md#ref-idm140087951903408)
  - placement, time zones apart, [Placement: How many time zones apart should the teams be?](20-sre-team-lifecycles.md#ref-idm140087951935216)
  - should both halves of the team start at the same time, [Timing: Should both halves of the team start at the same time?](20-sre-team-lifecycles.md#ref-idm140087951894944)
- Global Software Load Balancer (GSLB), [Global Software Load Balancer](11-managing-load.md#ref-idm140087955234592)
- glossary in good postmortem example, [Good Postmortem](10-postmortem-culture-learning-from-failure.md#ref-idm140087955598800), [Clarity](10-postmortem-culture-learning-from-failure.md#ref-idm140087955552224)
- goals, aligning between SRE and development teams, [Aligning Goals](18-sre-engagement-model.md#ref-ix_goalalgn)-[Aligning Goals](18-sre-engagement-model.md#ref-idm140087952642560)
- golden signals (see Four Golden Signals)
- Google AdWords (see AdWords NALSD example)
- Google Analytics, [Data Analytics](13-data-processing-pipelines.md#ref-idm140087954620368)
- Google Apps Script, [Google’s template](10-postmortem-culture-learning-from-failure.md#ref-idm140087955382240)
- Google Assistant (version 1.88), bug in, [Context](09-incident-response.md#ref-idm140087956220192)
- Google Cloud Load Balancer (GCLB), [Google Cloud Load Balancing](11-managing-load.md#ref-idm140087955296608)

  - high availability with, [GCLB: High Availability](11-managing-load.md#ref-idm140087955196688)
- Google Cloud Load Balancing, [Google Cloud Load Balancing](11-managing-load.md#ref-ix_GCLB)-[Future-proofing](11-managing-load.md#ref-idm140087955129504)

  - anycast network addressing and routing, [Anycast](11-managing-load.md#ref-idm140087955278512)

    - stabilized anycast, [Stabilized anycast](11-managing-load.md#ref-idm140087955264672)
  - case study, Pokémon GO on GCLB, [Case Study 1: Pokémon GO on GCLB](11-managing-load.md#ref-ix_GCLBcs)-[Future-proofing](11-managing-load.md#ref-idm140087955135712)

    - future-proofing, [Future-proofing](11-managing-load.md#ref-idm140087955144032)
    - migrating to GCLB, [Migrating to GCLB](11-managing-load.md#ref-idm140087955163152)
    - resolving issue with request spikes and GFE, [Resolving the issue](11-managing-load.md#ref-idm140087955158688)
  - Global Software Load Balancer (GSLB), [Global Software Load Balancer](11-managing-load.md#ref-idm140087955227280)
  - Google Front End (GFE), [Google Front End](11-managing-load.md#ref-idm140087955220128)
  - low latency with GCLB, [GCLB: Low Latency](11-managing-load.md#ref-idm140087955206592)
  - Maglev packet-level load balancer, [Maglev](11-managing-load.md#ref-idm140087955252784)
- Google Cloud Platform (GCP), [SLO Engineering Case Studies](03-slo-engineering-case-studies.md#ref-idm140087958564656), [Moving our on-prem infrastructure to the cloud](08-on-call.md#ref-idm140087956712832)

  - breaking down SLO wall between GCP and Evernote, [Breaking Down the SLO Wall Between Customer and Cloud Provider](03-slo-engineering-case-studies.md#ref-idm140087958492800)
- Google Compute Engine (GCE), [Data collection](13-data-processing-pipelines.md#ref-idm140087954122464)

  - Autoscaler, [Data delivery](13-data-processing-pipelines.md#ref-idm140087954100144), [Capacity planning](13-data-processing-pipelines.md#ref-idm140087954018976)
  - losing large number of disk trays, incident response case study, [Incident](09-incident-response.md#ref-ix_GCEir)-[Review](09-incident-response.md#ref-idm140087956060992)
- Google Front Ends (GFE), [Maglev](11-managing-load.md#ref-idm140087955236880), [Google Front End](11-managing-load.md#ref-idm140087955216416)

  - capacity reduction caused by synchronous client retries, [Migrating to GCLB](11-managing-load.md#ref-idm140087955160336)
- Google Home software bug incident response case study, [Case Study 1: Software Bug—The Lights Are On but No One’s (Google) Home](09-incident-response.md#ref-ix_GHcs)-[Review](09-incident-response.md#ref-idm140087956196096)
- Google Kubernetes Engine (GKE), CreateCluster failure case study, [Case Study 2: Service Fault—Cache Me If You Can](09-incident-response.md#ref-ix_GKEcs)-[What could have been handled better?](09-incident-response.md#ref-idm140087956113104)
- Google’s Colossus File System, [What We Decided to Do](06-eliminating-toil.md#ref-idm140087957125920)
- Google’s Customer Reliability Engineering (CRE) team, [SLO Engineering Case Studies](03-slo-engineering-case-studies.md#ref-idm140087958567712), [Engaging with CRE](08-on-call.md#ref-idm140087956685968)
- Google’s template for postmortems, [Google’s template](10-postmortem-culture-learning-from-failure.md#ref-idm140087955384176)
- GSLB (Global Software Load Balancer), [Global Software Load Balancer](11-managing-load.md#ref-idm140087955226304)
-->

- G Suite 团队驱动器， [我们的方案](06-eliminating-toil.md#ref-idm140087957128448)
- GCE（请参阅 Google 计算引擎）
- GCLB（Google 云负载均衡器）， [Google Cloud 负载均衡](11-managing-load.md#ref-idm140087955291344)

  - （另请参阅 Google Cloud 负载均衡）
- 一般可用性阶段（服务生命周期），SRE 参与， [阶段四：全面开放](18-sre-engagement-model.md#ref-idm140087952742864)
- 通用止血措施， [哪些地方可以做得更好？](09-incident-response.md#ref-idm140087956137776)

  - 有用的，在 GKE CreateCluster 故障案例研究中， [哪些地方可以做得更好？](09-incident-response.md#ref-idm140087956127856)
- 地理分割（SRE 团队）， [按地域拆分](20-sre-team-lifecycles.md#ref-idm140087951945360)

  - 财政、旅行预算、 [经费：差旅预算](20-sre-team-lifecycles.md#ref-idm140087951886320)
  - 领导，服务的共同所有权， [领导职责：共同负责一项服务](20-sre-team-lifecycles.md#ref-idm140087951879184)
  - 同等，分配工作和避免夜班， [公平分工：在各地办公室之间分配工作，避免一方总值夜班](20-sre-team-lifecycles.md#ref-idm140087951922704)
  - 人和项目，播种团队， [人员与项目：为团队配备骨干](20-sre-team-lifecycles.md#ref-idm140087951929632)
  - 安置，并进行三个班次， [选址：能否采用三班制？](20-sre-team-lifecycles.md#ref-idm140087951903408)
  - 位置，时区分开， [选址：团队之间相隔几个时区合适？](20-sre-team-lifecycles.md#ref-idm140087951935216)
  - 如果团队的两半同时开始， [时机：两地团队是否应同时起步？](20-sre-team-lifecycles.md#ref-idm140087951894944)
- 全局软件负载均衡器（GSLB）， [全局软件负载均衡器](11-managing-load.md#ref-idm140087955234592)
- 词汇表在良好的事后复盘示例中， [正面复盘示例](10-postmortem-culture-learning-from-failure.md#ref-idm140087955598800), [表述清晰](10-postmortem-culture-learning-from-failure.md#ref-idm140087955552224)
- SRE 和开发团队之间的目标， [统一目标](18-sre-engagement-model.md#ref-ix_goalalgn)-[统一目标](18-sre-engagement-model.md#ref-idm140087952642560)
- 金色信号（见四种黄金信号）
- Google AdWords（请参阅 AdWords NALSD 示例）
- Google 分析， [数据分析](13-data-processing-pipelines.md#ref-idm140087954620368)
- Google 应用程序脚本， [Google 的模板](10-postmortem-culture-learning-from-failure.md#ref-idm140087955382240)
- Google 助手（1.88 版） [背景](09-incident-response.md#ref-idm140087956220192)
- Google 云负载均衡器（GCLB）， [Google Cloud 负载均衡](11-managing-load.md#ref-idm140087955296608)

  - 高可用性， [GCLB：高可用性](11-managing-load.md#ref-idm140087955196688)
- Google 云负载均衡， [Google Cloud 负载均衡](11-managing-load.md#ref-ix_GCLB)-[为将来做好准备](11-managing-load.md#ref-idm140087955129504)

  - 任播网络寻址和路由， [任播](11-managing-load.md#ref-idm140087955278512)

    - 稳定的任播， [稳定化任播](11-managing-load.md#ref-idm140087955264672)
  - 案例研究，Pokémon Go GCLB， [案例一：在 GCLB 上运行 Pokémon GO](11-managing-load.md#ref-ix_GCLBcs)-[为将来做好准备](11-managing-load.md#ref-idm140087955135712)

    - 面向未来， [为将来做好准备](11-managing-load.md#ref-idm140087955144032)
    - 迁移到 GCLB， [迁移到 GCLB](11-managing-load.md#ref-idm140087955163152)
    - 解决请求尖峰和 GFE 的问题， [解决问题](11-managing-load.md#ref-idm140087955158688)
  - 全局软件负载均衡器（GSLB）， [全局软件负载均衡器](11-managing-load.md#ref-idm140087955227280)
  - Google 前端（GFE）， [Google 前端](11-managing-load.md#ref-idm140087955220128)
  - GCLB 的低延迟， [GCLB：低延迟](11-managing-load.md#ref-idm140087955206592)
  - Maglev 数据包级负载均衡器， [Maglev](11-managing-load.md#ref-idm140087955252784)
- Google 云平台（GCP）， [SLO 工程案例研究](03-slo-engineering-case-studies.md#ref-idm140087958564656), [将本地基础设施迁至云端](08-on-call.md#ref-idm140087956712832)

  - 打破 GCP 和 Evernote 之间的 SLO 墙， [打破客户与云服务商之间的 SLO 壁垒](03-slo-engineering-case-studies.md#ref-idm140087958492800)
- Google 计算引擎（GCE）， [数据采集](13-data-processing-pipelines.md#ref-idm140087954122464)

  - 自动扩缩容器， [数据投递](13-data-processing-pipelines.md#ref-idm140087954100144), [容量规划](13-data-processing-pipelines.md#ref-idm140087954018976)
  - 丢失大量磁盘托盘，事件响应案例研究， [事件经过](09-incident-response.md#ref-ix_GCEir)-[回顾](09-incident-response.md#ref-idm140087956060992)
- Google 前端（GFE）， [Maglev](11-managing-load.md#ref-idm140087955236880), [Google 前端](11-managing-load.md#ref-idm140087955216416)

  - 同步客户端重试导致的容量降低， [迁移到 GCLB](11-managing-load.md#ref-idm140087955160336)
- Google 家庭软件错误事件响应案例研究， [案例一：软件缺陷——灯亮着，Google Home 却没反应](09-incident-response.md#ref-ix_GHcs)-[回顾](09-incident-response.md#ref-idm140087956196096)
- Google Kubernetes 引擎（GKE），CreateCluster 故障案例研究， [案例二：服务故障——追踪缓存问题](09-incident-response.md#ref-ix_GKEcs)-[哪些地方可以做得更好？](09-incident-response.md#ref-idm140087956113104)
- Google 的巨像文件系统， [我们的方案](06-eliminating-toil.md#ref-idm140087957125920)
- Google 的客户可靠性工程（CRE）团队， [SLO 工程案例研究](03-slo-engineering-case-studies.md#ref-idm140087958567712), [与客户可靠性工程团队（CRE）合作](08-on-call.md#ref-idm140087956685968)
- Google 的事后复盘模板， [Google 的模板](10-postmortem-culture-learning-from-failure.md#ref-idm140087955384176)
- GSLB（全球软件负载均衡器）， [全局软件负载均衡器](11-managing-load.md#ref-idm140087955226304)

<!-- English original
<a id="sec-8"></a>
-->

<a id="sec-8"></a>

<!-- English original
## H
-->

## H

<!-- English original
- HashiCorp Configuration Language, [Generating Config in Specific Formats](15-configuration-specifics.md#ref-idm140087953633952)
- health checking, automated, problems with, [New bugs](08-on-call.md#ref-idm140087956548560)
- help, asking for, [Identification delay](08-on-call.md#ref-idm140087956512592)
- HIGH_FAST requests, [Alerting at Scale](05-alerting-on-slos.md#ref-idm140087957638176)
- HIGH_SLOW requests, [Alerting at Scale](05-alerting-on-slos.md#ref-idm140087957636784)
- Home Depot, SLO case study, [The Home Depot’s SLO Story](03-slo-engineering-case-studies.md#ref-ix_HDcase)-[Future Aspirations](03-slo-engineering-case-studies.md#ref-idm140087958265184)

  - applying VALET to batch applications, [Applying VALET to Batch Applications](03-slo-engineering-case-studies.md#ref-idm140087958294704)
  - automating VALET data collection, [Automating VALET Data Collection](03-slo-engineering-case-studies.md#ref-idm140087958327504)
  - evangelizing SLOs, [Evangelizing SLOs](03-slo-engineering-case-studies.md#ref-idm140087958342464)
  - first set of SLOs, [Our First Set of SLOs](03-slo-engineering-case-studies.md#ref-ix_HDcase1st)-[VALET](03-slo-engineering-case-studies.md#ref-idm140087958348832)
  - future aspirations, [Future Aspirations](03-slo-engineering-case-studies.md#ref-idm140087958275200)
  - proliferation of SLOs, [The Proliferation of SLOs](03-slo-engineering-case-studies.md#ref-idm140087958314112)
  - using VALET in testing, [Using VALET in Testing](03-slo-engineering-case-studies.md#ref-idm140087958282128)
- horizontal projects, [Horizontal Projects](20-sre-team-lifecycles.md#ref-idm140087951838608)
- horizontal SRE team, [Assembling a horizontal SRE team](20-sre-team-lifecycles.md#ref-idm140087952156512)

  - risks and mitigations for, [Horizontal SRE team](20-sre-team-lifecycles.md#ref-idm140087952111312)
- hotspotting, reducing in data processing pipeline, [Reduce Hotspotting and Workload Patterns](13-data-processing-pipelines.md#ref-idm140087954448400)
- HTTP requests

  - grading importance of, [Grading Interaction Importance](02-implementing-slos.md#ref-idm140087958634176)
  - success of, SLIs for, [What to Measure: Using SLIs](02-implementing-slos.md#ref-idm140087959044464)
- HTTP servers, availability and latency, [API and HTTP server availability and latency](02-implementing-slos.md#ref-idm140087958931792)
- HTTP status codes, [Errors](03-slo-engineering-case-studies.md#ref-idm140087958376320), [Problem](04-monitoring.md#ref-idm140087958164928), [Clarifications and Caveats](appendix-a-example-slo-document.md#ref-idm140087951442960)

  - including in metrics-based monitoring, [Proposed solution](04-monitoring.md#ref-idm140087958149504)
  - monitoring system metrics on served traffic, [Status of Served Traffic](04-monitoring.md#ref-idm140087958010768)
- human error causing new bugs in production, [New bugs](08-on-call.md#ref-idm140087956542144)
- human processes in pager load, [Pager load inputs](08-on-call.md#ref-idm140087956607424)
- human-backed interfaces, starting with, [Start with Human-Backed Interfaces](06-eliminating-toil.md#ref-idm140087957443488), [Start with human-backed interfaces](06-eliminating-toil.md#ref-idm140087957056624)
- Hyrum’s Law, [Measuring Complexity](07-simplicity.md#ref-idm140087956993728)
-->

- Hashicorp 配置语言， [生成特定格式的配置](15-configuration-specifics.md#ref-idm140087953633952)
- 健康检查，自动化，有问题， [新增缺陷](08-on-call.md#ref-idm140087956548560)
- 求助，求求， [识别耗时](08-on-call.md#ref-idm140087956512592)
- high_fast 请求， [大规模告警管理](05-alerting-on-slos.md#ref-idm140087957638176)
- high_slow 请求， [大规模告警管理](05-alerting-on-slos.md#ref-idm140087957636784)
- 家得宝，SLO 案例研究， [家得宝的 SLO 实践](03-slo-engineering-case-studies.md#ref-ix_HDcase)-[未来展望](03-slo-engineering-case-studies.md#ref-idm140087958265184)

  - 将代客应用到批次应用中， [在批处理应用中使用 VALET](03-slo-engineering-case-studies.md#ref-idm140087958294704)
  - 自动化代客数据收集， [自动采集 VALET 数据](03-slo-engineering-case-studies.md#ref-idm140087958327504)
  - 传福音， [推广 SLO](03-slo-engineering-case-studies.md#ref-idm140087958342464)
  - 第一套 SLO， [第一组 SLO](03-slo-engineering-case-studies.md#ref-ix_HDcase1st)-[VALET](03-slo-engineering-case-studies.md#ref-idm140087958348832)
  - 未来的愿望， [未来展望](03-slo-engineering-case-studies.md#ref-idm140087958275200)
  - SLO 的扩散， [SLO 的普及](03-slo-engineering-case-studies.md#ref-idm140087958314112)
  - 在测试中使用代客， [在测试中使用 VALET](03-slo-engineering-case-studies.md#ref-idm140087958282128)
- 横向项目 [横向项目](20-sre-team-lifecycles.md#ref-idm140087951838608)
- 横向 SRE 团队， [组建横向 SRE 团队](20-sre-team-lifecycles.md#ref-idm140087952156512)

  - 风险和缓解措施， [横向 SRE 团队](20-sre-team-lifecycles.md#ref-idm140087952111312)
- 热点，减少数据处理流水线， [减少热点，平衡工作负载](13-data-processing-pipelines.md#ref-idm140087954448400)
- HTTP 请求

  - 分级重要性， [按重要性划分交互等级](02-implementing-slos.md#ref-idm140087958634176)
  - SLI 的成功， [用 SLI 确定度量对象](02-implementing-slos.md#ref-idm140087959044464)
- HTTP 服务器，可用性和延迟， [API 和 HTTP 服务器的可用性与延迟](02-implementing-slos.md#ref-idm140087958931792)
- HTTP 状态码， [错误](03-slo-engineering-case-studies.md#ref-idm140087958376320), [问题](04-monitoring.md#ref-idm140087958164928), [补充说明与注意事项](appendix-a-example-slo-document.md#ref-idm140087951442960)

  - 包括在基于指标的监控中， [解决方案](04-monitoring.md#ref-idm140087958149504)
  - 监控服务流量的系统指标， [服务流量的处理状态](04-monitoring.md#ref-idm140087958010768)
- 导致生产中出现新错误的人为错误， [新增缺陷](08-on-call.md#ref-idm140087956542144)
- 值班告警负荷中的人工过程， [影响告警负荷的因素](08-on-call.md#ref-idm140087956607424)
- 人工支持的接口，从 [从人工处理的接口起步](06-eliminating-toil.md#ref-idm140087957443488), [从人工处理的接口起步](06-eliminating-toil.md#ref-idm140087957056624)
- 海伦定律， [度量复杂度](07-simplicity.md#ref-idm140087956993728)

<!-- English original
<a id="sec-9"></a>
-->

<a id="sec-9"></a>

<!-- English original
## I
-->

## I

<!-- English original
- IC (Incident Commander), [Main Roles in Incident Response](09-incident-response.md#ref-idm140087956242160)
- ICS (Incident Command System), [Incident Command System](09-incident-response.md#ref-idm140087956261088)
- idempotent mutations, [Idempotent and Two-Phase Mutations](13-data-processing-pipelines.md#ref-idm140087954356768)
- identification delay for causes of pages, [Identification delay](08-on-call.md#ref-idm140087956540912)
- incentives

  - for SLO setting and measuring at Home Depot, [The SLO Culture Project](03-slo-engineering-case-studies.md#ref-idm140087958418896)
  - for successful adoption of DevOps and SRE, [Organizational Context and Fostering Successful Adoption](01-how-sre-relates-to-devops.md#ref-ix_incent)-[Strive for Parity of Esteem: Career and Financial](01-how-sre-relates-to-devops.md#ref-idm140087959133184)

    - avoiding passing of blame, [It’s Better to Fix It Yourself; Don’t Blame Someone Else](01-how-sre-relates-to-devops.md#ref-idm140087959172256)
    - narrow incentives narrowing success, [Narrow, Rigid Incentives Narrow Your Success](01-how-sre-relates-to-devops.md#ref-idm140087959178608)
    - striving for parity of esteem, [Strive for Parity of Esteem: Career and Financial](01-how-sre-relates-to-devops.md#ref-idm140087959134832)
- incident response, [Incident Response](09-incident-response.md#ref-ix_incres)-[Conclusion](09-incident-response.md#ref-idm140087955942688)

  - basic principles, [Incident Response](09-incident-response.md#ref-idm140087956271456)
  - best practices, using, [Putting Best Practices into Practice](09-incident-response.md#ref-ix_incresbp)-[Drills](09-incident-response.md#ref-idm140087955949024)

    - drills, [Drills](09-incident-response.md#ref-idm140087955963952)
    - preparing beforehand, [Prepare Beforehand](09-incident-response.md#ref-idm140087955980912)
    - training, [Incident Response Training](09-incident-response.md#ref-idm140087956000624)
  - case study, Google Home software bug and failure to communicate, [Case Study 1: Software Bug—The Lights Are On but No One’s (Google) Home](09-incident-response.md#ref-ix_increscsGH)-[Review](09-incident-response.md#ref-idm140087956195152)

    - incident, [Incident](09-incident-response.md#ref-idm140087956210560)
    - review, [Review](09-incident-response.md#ref-idm140087956202160)
  - case study, Google Kubernetes Engine (GKE), cluster creation failure, [Case Study 2: Service Fault—Cache Me If You Can](09-incident-response.md#ref-ix_increscsGKE)-[What could have been handled better?](09-incident-response.md#ref-idm140087956105968)

    - incident, [Incident](09-incident-response.md#ref-idm140087956177840)
    - responses that needed improvement, [What could have been handled better?](09-incident-response.md#ref-idm140087956136848)
    - responses that went well, [What went well?](09-incident-response.md#ref-idm140087956141200)
  - case study, incident response at PagerDuty, [Case Study 4: Incident Response at PagerDuty](09-incident-response.md#ref-ix_incresPD)-[Tools used for incident response](09-incident-response.md#ref-idm140087956004224)

    - major incident response, [Major incident response at PagerDuty](09-incident-response.md#ref-idm140087956045216)
    - tools used, [Tools used for incident response](09-incident-response.md#ref-idm140087956019264)
  - case study, lightning strikes at Google datacenter, [Case Study 3: Power Outage—Lightning Never Strikes Twice…Until It Does](09-incident-response.md#ref-ix_increscslight)-[Review](09-incident-response.md#ref-idm140087956057296)

    - incident, [Incident](09-incident-response.md#ref-idm140087956095824)
    - review, [Review](09-incident-response.md#ref-idm140087956058160)
  - incident management at Google, [Incident Management at Google](09-incident-response.md#ref-ix_incresG)-[Main Roles in Incident Response](09-incident-response.md#ref-idm140087956229520)

    - Incident Command System (ICS), [Incident Command System](09-incident-response.md#ref-idm140087956261888)
    - main roles in incident response, [Main Roles in Incident Response](09-incident-response.md#ref-idm140087956243584)
  - practicing in SRE with customers, [Step 5: Practice, Practice, Practice](19-sre-reaching-beyond-your-walls.md#ref-idm140087952313392)
- incidents

  - establishing criteria for, [Establish criteria for an incident](09-incident-response.md#ref-idm140087955973824)
  - finding causes of repeating incidents, [Repeating incidents](10-postmortem-culture-learning-from-failure.md#ref-idm140087955407024)
  - incident handling in Spotify case study, [Incident handling](13-data-processing-pipelines.md#ref-idm140087953992240)
  - root cause and trigger, in postmortem analysis results, [Results of Postmortem Analysis](appendix-c-results-of-postmortem-analysis.md#ref-idm140087951383344)
  - weekly reporting of, [Report incidents and outages weekly](10-postmortem-culture-learning-from-failure.md#ref-idm140087955437408)
- infrastructure-centric view (configuration), [Configuration Asks Users Questions](14-configuration-design-and-best-practices.md#ref-idm140087953908720)
- intent-based configuration, monitoring system, [Treat Your Configuration as Code](04-monitoring.md#ref-idm140087958110576)
- interpersonal risk taking, [Problem Statement](17-identifying-and-recovering-from-overload.md#ref-idm140087952940624)
- interrupts, [Identifying and Recovering from Overload](17-identifying-and-recovering-from-overload.md#ref-idm140087953058112)

  - triaging, [Lessons Learned](17-identifying-and-recovering-from-overload.md#ref-idm140087952982912)
  - work overload and, [From Load to Overload](17-identifying-and-recovering-from-overload.md#ref-idm140087953023600)
- iterations for SLO quality improvement, [Improving the Quality of Your SLO](02-implementing-slos.md#ref-idm140087958697920)
-->

- IC（事件指挥官）， [事件响应的主要角色](09-incident-response.md#ref-idm140087956242160)
- ICS（事件指挥系统）， [事件指挥系统](09-incident-response.md#ref-idm140087956261088)
- 幂等突变， [幂等变更与两阶段变更](13-data-processing-pipelines.md#ref-idm140087954356768)
- 值班告警原因的识别延迟， [识别耗时](08-on-call.md#ref-idm140087956540912)
- 激励

  - 在家得宝进行 SLO 设置和测量， [SLO 文化项目](03-slo-engineering-case-studies.md#ref-idm140087958418896)
  - 为了成功采用 DevOps 和 SRE， [结合组织实际推动落地](01-how-sre-relates-to-devops.md#ref-ix_incent)-[让不同岗位在职业发展和薪酬上得到同等重视](01-how-sre-relates-to-devops.md#ref-idm140087959133184)

    - 避免责备传递， [主动解决问题，避免指责他人](01-how-sre-relates-to-devops.md#ref-idm140087959172256)
    - 狭窄的激励措施缩小成功率， [狭隘僵化的激励机制会限制成效](01-how-sre-relates-to-devops.md#ref-idm140087959178608)
    - 争取尊重的平等， [让不同岗位在职业发展和薪酬上得到同等重视](01-how-sre-relates-to-devops.md#ref-idm140087959134832)
- 事件响应， [事件响应](09-incident-response.md#ref-ix_incres)-[结语](09-incident-response.md#ref-idm140087955942688)

  - 基本原则， [事件响应](09-incident-response.md#ref-idm140087956271456)
  - 最佳实践，使用， [落实最佳实践](09-incident-response.md#ref-ix_incresbp)-[演练](09-incident-response.md#ref-idm140087955949024)

    - 演习， [演练](09-incident-response.md#ref-idm140087955963952)
    - 事先准备， [提前准备](09-incident-response.md#ref-idm140087955980912)
    - 培训， [事件响应培训](09-incident-response.md#ref-idm140087956000624)
  - 案例研究，Google 家居软件错误和无法沟通， [案例一：软件缺陷——灯亮着，Google Home 却没反应](09-incident-response.md#ref-ix_increscsGH)-[回顾](09-incident-response.md#ref-idm140087956195152)

    - 事件， [事件经过](09-incident-response.md#ref-idm140087956210560)
    - 复习， [回顾](09-incident-response.md#ref-idm140087956202160)
  - 案例研究，Google Kubernetes Engine (GKE)，集群创建失败， [案例二：服务故障——追踪缓存问题](09-incident-response.md#ref-ix_increscsGKE)-[哪些地方可以做得更好？](09-incident-response.md#ref-idm140087956105968)

    - 事件， [事件经过](09-incident-response.md#ref-idm140087956177840)
    - 需要改进的反应， [哪些地方可以做得更好？](09-incident-response.md#ref-idm140087956136848)
    - 反应顺利， [哪些地方做得好？](09-incident-response.md#ref-idm140087956141200)
  - 案例研究，PagerDuty 事件响应， [案例四：PagerDuty 的事件响应](09-incident-response.md#ref-ix_incresPD)-[事件响应工具](09-incident-response.md#ref-idm140087956004224)

    - 重大事件响应， [PagerDuty 如何响应重大事件](09-incident-response.md#ref-idm140087956045216)
    - 使用的工具， [事件响应工具](09-incident-response.md#ref-idm140087956019264)
  - 案例研究，Google 数据中心的雷击， [案例三：停电——雷电也会两次击中同一处](09-incident-response.md#ref-ix_increscslight)-[回顾](09-incident-response.md#ref-idm140087956057296)

    - 事件， [事件经过](09-incident-response.md#ref-idm140087956095824)
    - 复习， [回顾](09-incident-response.md#ref-idm140087956058160)
  - Google 事件管理 [Google 的事件管理](09-incident-response.md#ref-ix_incresG)-[事件响应的主要角色](09-incident-response.md#ref-idm140087956229520)

    - 事件指挥系统（ICS）， [事件指挥系统](09-incident-response.md#ref-idm140087956261888)
    - 事件响应中的主要作用， [事件响应的主要角色](09-incident-response.md#ref-idm140087956243584)
  - 与客户一起在 SRE 练习， [第五步：反复演练](19-sre-reaching-beyond-your-walls.md#ref-idm140087952313392)
- 事件

  - 制定标准， [制定事件判定标准](09-incident-response.md#ref-idm140087955973824)
  - 寻找重复事件的原因， [同类事件反复发生](10-postmortem-culture-learning-from-failure.md#ref-idm140087955407024)
  - Spotify 案例研究中的事件处理， [事件处理](13-data-processing-pipelines.md#ref-idm140087953992240)
  - 在事后复盘分析结果中的根本原因和触发 [事后复盘分析结果](appendix-c-results-of-postmortem-analysis.md#ref-idm140087951383344)
  - 每周报告， [每周通报事件和服务中断情况](10-postmortem-culture-learning-from-failure.md#ref-idm140087955437408)
- 以基础设施为中心的视图（配置）， [配置向用户提出问题](14-configuration-design-and-best-practices.md#ref-idm140087953908720)
- 基于意图的配置，监控系统， [像管理代码一样管理配置](04-monitoring.md#ref-idm140087958110576)
- 人际风险承担， [问题描述](17-identifying-and-recovering-from-overload.md#ref-idm140087952940624)
- 中断， [识别和从过载中恢复](17-identifying-and-recovering-from-overload.md#ref-idm140087953058112)

  - 分类， [经验教训](17-identifying-and-recovering-from-overload.md#ref-idm140087952982912)
  - 工作超载和， [从负载到过载](17-identifying-and-recovering-from-overload.md#ref-idm140087953023600)
- 用于 SLO 质量改进的迭代， [提高 SLO 的质量](02-implementing-slos.md#ref-idm140087958697920)

<!-- English original
<a id="sec-10"></a>
-->

<a id="sec-10"></a>

<!-- English original
## J
-->

## J

<!-- English original
- JavaScript, [Generating Config in Specific Formats](15-configuration-specifics.md#ref-idm140087953637456)
- jitter, [Future-proofing](11-managing-load.md#ref-idm140087955136880)
- JSON, [Generating Config in Specific Formats](15-configuration-specifics.md#ref-idm140087953640096)

  - configuration data in, [Separate Configuration and Resulting Data](14-configuration-design-and-best-practices.md#ref-idm140087953837520)
  - configuration items in Kubernetes represented as JSON objects, [What Kubernetes Provides](15-configuration-specifics.md#ref-idm140087953602368)
  - examples of bad and good JSON output by Jsonnet, [Integrating Custom Applications (In-House Software)](15-configuration-specifics.md#ref-idm140087953519728)
- Jsonnet, [Separate Configuration and Resulting Data](14-configuration-design-and-best-practices.md#ref-idm140087953831600), [Pitfall 5: Using an Existing General-Purpose Scripting Language Like Python, Ruby, or Lua](15-configuration-specifics.md#ref-idm140087953656352), [Integrating Custom Applications (In-House Software)](15-configuration-specifics.md#ref-idm140087953532752)

  - converting existing template to, [Integrating the Configuration Language](15-configuration-specifics.md#ref-idm140087953546688)
  - generating JSON for configuration evaluation, [When to Evaluate Configuration](15-configuration-specifics.md#ref-ix_Jsonnet)-[Cons](15-configuration-specifics.md#ref-idm140087953394544)
  - guarding against abusive configurations in, [Guarding Against Abusive Configuration](15-configuration-specifics.md#ref-idm140087953384896)
  - library functions for outputting INI and XML, [Generating Config in Specific Formats](15-configuration-specifics.md#ref-idm140087953628096)
  - quick introduction to, [Pitfall 5: Using an Existing General-Purpose Scripting Language Like Python, Ruby, or Lua](15-configuration-specifics.md#ref-idm140087953658800)
  - using with Kubernetes configurations, [Integrating the Configuration Language](15-configuration-specifics.md#ref-idm140087953579312)
  - validating JSON with JSONschema, [Integrating Custom Applications (In-House Software)](15-configuration-specifics.md#ref-idm140087953505856)
  - versioning in, [Versioning](15-configuration-specifics.md#ref-idm140087953483280)
  - writing tests as Jsonnet files, [Testing](15-configuration-specifics.md#ref-idm140087953461968)
-->

- JavaScript, [生成特定格式的配置](15-configuration-specifics.md#ref-idm140087953637456)
- 抖动， [为将来做好准备](11-managing-load.md#ref-idm140087955136880)
- json， [生成特定格式的配置](15-configuration-specifics.md#ref-idm140087953640096)

  - 配置数据， [将配置与生成的数据分开](14-configuration-design-and-best-practices.md#ref-idm140087953837520)
  - 以 JSON 对象表示的 Kubernetes 中的配置项， [Kubernetes 提供的功能](15-configuration-specifics.md#ref-idm140087953602368)
  - Jsonnet 的坏和好的 json 输出的例子， [集成自研应用程序](15-configuration-specifics.md#ref-idm140087953519728)
- Jsonnet， [将配置与生成的数据分开](14-configuration-design-and-best-practices.md#ref-idm140087953831600), [陷阱五：直接使用 Python、Ruby、Lua 等通用脚本语言](15-configuration-specifics.md#ref-idm140087953656352), [集成自研应用程序](15-configuration-specifics.md#ref-idm140087953532752)

  - 将现有模板转换为 [集成配置语言](15-configuration-specifics.md#ref-idm140087953546688)
  - 生成用于配置求值的 JSON， [何时对配置求值](15-configuration-specifics.md#ref-ix_Jsonnet)-[缺点](15-configuration-specifics.md#ref-idm140087953394544)
  - 防范滥用配置， [防范配置滥用](15-configuration-specifics.md#ref-idm140087953384896)
  - 用于输出 INI 和 XML 的库函数， [生成特定格式的配置](15-configuration-specifics.md#ref-idm140087953628096)
  - 快速介绍， [陷阱五：直接使用 Python、Ruby、Lua 等通用脚本语言](15-configuration-specifics.md#ref-idm140087953658800)
  - 与 Kubernetes 配置一起使用， [集成配置语言](15-configuration-specifics.md#ref-idm140087953579312)
  - 使用 JsonSchema 验证 JSON， [集成自研应用程序](15-configuration-specifics.md#ref-idm140087953505856)
  - 版本化， [版本管理](15-configuration-specifics.md#ref-idm140087953483280)
  - 将测试写为 Jsonnet 文件， [测试](15-configuration-specifics.md#ref-idm140087953461968)

<!-- English original
<a id="sec-11"></a>
-->

<a id="sec-11"></a>

<!-- English original
## K
-->

## K

<!-- English original
- key details omitted in bad postmortem, [Key details omitted](10-postmortem-culture-learning-from-failure.md#ref-idm140087955838608)
- kill switches and manual overrides in autoscaling, [Including Kill Switches and Manual Overrides](11-managing-load.md#ref-idm140087955074864)
- Kotter’s eight-step process for leading change, [Kotter’s Eight-Step Process for Leading Change](21-organizational-change-management-in-sre.md#ref-idm140087951739856), [How These Theories Apply to SRE](21-organizational-change-management-in-sre.md#ref-idm140087951700032)

  - in Waze case study, [Background](21-organizational-change-management-in-sre.md#ref-idm140087951675792)
- Kubernetes, [What we decided to do](07-simplicity.md#ref-idm140087956942416), [Integrating an Existing Application: Kubernetes](15-configuration-specifics.md#ref-ix_Kubint)-[Integrating the Configuration Language](15-configuration-specifics.md#ref-idm140087953536480)

  - capabilities of, [What Kubernetes Provides](15-configuration-specifics.md#ref-idm140087953601680)
  - example Kubernetes config, [Example Kubernetes Config](15-configuration-specifics.md#ref-idm140087953591184)
  - GKE CreateCluster failure, incident response case study, [Case Study 2: Service Fault—Cache Me If You Can](09-incident-response.md#ref-ix_Kubircs)-[What could have been handled better?](09-incident-response.md#ref-idm140087956107760)
  - integrating the configuration language, [Integrating the Configuration Language](15-configuration-specifics.md#ref-idm140087953582640)
  - using Jsonnet to build and deploy objects, [Guarding Against Abusive Configuration](15-configuration-specifics.md#ref-idm140087953377632)
- Kübler-Ross Change Curve, [Emotion-Based Models](21-organizational-change-management-in-sre.md#ref-idm140087951716912), [How These Theories Apply to SRE](21-organizational-change-management-in-sre.md#ref-idm140087951688096)
-->

- 坏事后复盘中省略的关键细节， [遗漏关键细节](10-postmortem-culture-learning-from-failure.md#ref-idm140087955838608)
- 在自动扩缩容中终止开关和手动覆盖， [提供紧急停用开关和人工干预机制](11-managing-load.md#ref-idm140087955074864)
- 科特引领变革的八步流程， [科特领导变革的八步法](21-organizational-change-management-in-sre.md#ref-idm140087951739856), [这些理论如何应用于 SRE](21-organizational-change-management-in-sre.md#ref-idm140087951700032)

  - 在 Waze 案例研究中， [背景](21-organizational-change-management-in-sre.md#ref-idm140087951675792)
- Kubernetes， [我们的方案](07-simplicity.md#ref-idm140087956942416), [集成现有应用程序：Kubernetes](15-configuration-specifics.md#ref-ix_Kubint)-[集成配置语言](15-configuration-specifics.md#ref-idm140087953536480)

  - 的能力， [Kubernetes 提供的功能](15-configuration-specifics.md#ref-idm140087953601680)
  - 示例 Kubernetes 配置， [Kubernetes 配置示例](15-configuration-specifics.md#ref-idm140087953591184)
  - GKE CreateCluster 故障，事件响应案例研究， [案例二：服务故障——追踪缓存问题](09-incident-response.md#ref-ix_Kubircs)-[哪些地方可以做得更好？](09-incident-response.md#ref-idm140087956107760)
  - 集成配置语言， [集成配置语言](15-configuration-specifics.md#ref-idm140087953582640)
  - 使用 Jsonnet 构建和部署对象， [防范配置滥用](15-configuration-specifics.md#ref-idm140087953377632)
- 库伯勒-罗斯变化曲线， [基于情绪的模型](21-organizational-change-management-in-sre.md#ref-idm140087951716912), [这些理论如何应用于 SRE](21-organizational-change-management-in-sre.md#ref-idm140087951688096)

<!-- English original
<a id="sec-12"></a>
-->

<a id="sec-12"></a>

<!-- English original
## L
-->

## L

<!-- English original
- languages, configuration

  - choosing language to store configuration in, [Separate Configuration and Resulting Data](14-configuration-design-and-best-practices.md#ref-idm140087953860880)
  - configuration syntax features, [Configuration syntax](14-configuration-design-and-best-practices.md#ref-idm140087953818720)
  - failing to recognize configuration as programming language problem, [Pitfall 1: Failing to Recognize Configuration as a Programming Language Problem](15-configuration-specifics.md#ref-idm140087953712576)
  - integrating a configuration language, [Integrating a Configuration Language](15-configuration-specifics.md#ref-idm140087953646176)
  - integrating in Kubernetes, [Integrating the Configuration Language](15-configuration-specifics.md#ref-idm140087953579008)
  - semantic validation, [Semantic validation](14-configuration-design-and-best-practices.md#ref-idm140087953820784)
  - using existing general-purpose scripting languges for configuration, [Pitfall 5: Using an Existing General-Purpose Scripting Language Like Python, Ruby, or Lua](15-configuration-specifics.md#ref-idm140087953670656)
- latency

  - calculations for multidatacenter design in AdWords example, [Calculations](12-introducing-non-abstract-large-system-design.md#ref-idm140087954735136)
  - for API calls in Home Depot case study, [Availability and latency for API calls](03-slo-engineering-case-studies.md#ref-idm140087958394944)
  - low latency with GCLB, [GCLB: Low Latency](11-managing-load.md#ref-idm140087955203616)
  - measurement in Home Depot case study, [The SLO Culture Project](03-slo-engineering-case-studies.md#ref-idm140087958410528)
  - SLOs in Home Depot case study, [Latency](03-slo-engineering-case-studies.md#ref-idm140087958371840)
- latency SLI, [A Worked Example](02-implementing-slos.md#ref-idm140087958971728)

  - API and HTTP server latency, [API and HTTP server availability and latency](02-implementing-slos.md#ref-idm140087958925616)
- Launch Coordination Engineering (LCE) teams, [Launch Coordination Engineering Teams](20-sre-team-lifecycles.md#ref-idm140087951812832)
- leadership in geographically split SRE teams, [Leadership: Joint ownership of a service](20-sre-team-lifecycles.md#ref-idm140087951877888)
- legacy systems, [Use Feedback to Improve](06-eliminating-toil.md#ref-idm140087957370032)

  - decommissioning filer-backed home directories, case study, [Case Study 2: Decommissioning Filer-Backed Home Directories](06-eliminating-toil.md#ref-ix_legacycs)-[Employ organizational nudges](06-eliminating-toil.md#ref-idm140087957036384)
- Lewin’s three-stage model for managing change, [Lewin’s Three-Stage Model](21-organizational-change-management-in-sre.md#ref-idm140087951764096)
- limited audience in bad postmortem example, [Limited audience](10-postmortem-culture-learning-from-failure.md#ref-idm140087955781952)
- limited availability phase (service lifecycle), SRE engagement in, [Phase 3: Limited Availability](18-sre-engagement-model.md#ref-idm140087952754928)
- line-card repair

  - design first effort, Saturn line-card repair, [Design First Effort: Saturn Line-Card Repair](06-eliminating-toil.md#ref-idm140087957289184)
  - Saturn automated line-card repair workflow, [Implementation](06-eliminating-toil.md#ref-idm140087957278192)
  - Saturn vs. Jupiter line-card repair, [Implementation](06-eliminating-toil.md#ref-idm140087957257408)
  - workflow before automation, [Background](06-eliminating-toil.md#ref-idm140087957325616)
- linters, [Configuration syntax](14-configuration-design-and-best-practices.md#ref-idm140087953811184)
- live version, [Our Example Setup](16-canarying-releases.md#ref-idm140087953260736)
- load

  - artificial generation of, [Artificial Load Generation](16-canarying-releases.md#ref-idm140087953093072)
  - bugs manifesting only at specific levels of load, [New bugs](08-on-call.md#ref-idm140087956559744)
  - load-based autoscaling, [Combining Strategies to Manage Load](11-managing-load.md#ref-idm140087955052336)
  - testing, [Preexisting bugs](08-on-call.md#ref-idm140087956586288)
- load balancer monitoring, [API and HTTP server availability and latency](02-implementing-slos.md#ref-idm140087958922608)
- load balancing

  - combining strategies to manage load, [Combining Strategies to Manage Load](11-managing-load.md#ref-ix_ldbalcom)-[Case Study 2: When Load Shedding Attacks](11-managing-load.md#ref-idm140087955037728)

    - precautions with, [Lessons learned](11-managing-load.md#ref-idm140087955004976)
  - for priority items in data processing pipelines, [Data isolation/load balancing](13-data-processing-pipelines.md#ref-idm140087954541760)
  - Google Cloud, [Google Cloud Load Balancing](11-managing-load.md#ref-ix_ldbal)-[Future-proofing](11-managing-load.md#ref-idm140087955128080)

    - case study, Pokémon GO on GCLB, [Case Study 1: Pokémon GO on GCLB](11-managing-load.md#ref-ix_ldbalGCcs)-[Future-proofing](11-managing-load.md#ref-idm140087955133264)
    - GCLB, high availability with, [GCLB: High Availability](11-managing-load.md#ref-idm140087955200080)
    - GCLB, low latency with, [GCLB: Low Latency](11-managing-load.md#ref-idm140087955208480)
    - Global Software Load Balancer (GSLB), [Global Software Load Balancer](11-managing-load.md#ref-idm140087955233136)
    - Google Front End, [Google Front End](11-managing-load.md#ref-idm140087955218336)
    - Maglev load balancer, [Maglev](11-managing-load.md#ref-idm140087955254368)
    - using anycast, [Anycast](11-managing-load.md#ref-idm140087955283632)
  - task-level, using with autoscaling on stateful systems, [Working with Stateful Systems](11-managing-load.md#ref-idm140087955092688)
  - using with autoscaling, [Handling Unhealthy Machines](11-managing-load.md#ref-idm140087955109824)
- load shedding, [New bugs](08-on-call.md#ref-idm140087956545952), [Combining Strategies to Manage Load](11-managing-load.md#ref-idm140087955040784)

  - case study, when load shedding attacks, [Case Study 2: When Load Shedding Attacks](11-managing-load.md#ref-ix_ldshd)-[Conclusion](11-managing-load.md#ref-idm140087954997808)

    - precautions with load shedding, [Lessons learned](11-managing-load.md#ref-idm140087955010480)
- LogJoiner (AdWords example), [LogJoiner](12-introducing-non-abstract-large-system-design.md#ref-idm140087954848448)

  - scaling, calculations, [Calculations](12-introducing-non-abstract-large-system-design.md#ref-idm140087954823920)
  - sharded, [Sharded LogJoiner](12-introducing-non-abstract-large-system-design.md#ref-idm140087954787824)
- logs, [Sources of Monitoring Data](04-monitoring.md#ref-idm140087958184016)

  - choosing between log-based and metrics-based monitoring systems, [Problem](04-monitoring.md#ref-idm140087958160384)
  - logging change information, [Identification delay](08-on-call.md#ref-idm140087956518640)
  - logs-based monitoring systems, [Sources of Monitoring Data](04-monitoring.md#ref-idm140087958182784)
- long term goals (SRE team), [Setting Ground Rules](18-sre-engagement-model.md#ref-idm140087952631280)
- LOW (availability) requests, [Alerting at Scale](05-alerting-on-slos.md#ref-idm140087957631168)
- low-traffic services, error budget alerting on, [Low-Traffic Services and Error Budget Alerting](05-alerting-on-slos.md#ref-ix_lowtr)-[Extreme Availability Goals](05-alerting-on-slos.md#ref-idm140087957665776)

  - combining services, [Combining Services](05-alerting-on-slos.md#ref-idm140087957699056)
  - generating artificial traffic, [Generating Artificial Traffic](05-alerting-on-slos.md#ref-idm140087957711008)
  - lowering the SLO or increasing the window, [Lowering the SLO or Increasing the Window](05-alerting-on-slos.md#ref-idm140087957683056)
  - making service and infrastructure changes, [Making Service and Infrastructure Changes](05-alerting-on-slos.md#ref-idm140087957694656)
-->

- 语言，配置

  - 选择语言来存储配置， [将配置与生成的数据分开](14-configuration-design-and-best-practices.md#ref-idm140087953860880)
  - 配置语法功能， [配置语法](14-configuration-design-and-best-practices.md#ref-idm140087953818720)
  - 无法将配置识别为编程语言问题， [陷阱一：忽视配置本质上是编程语言问题](15-configuration-specifics.md#ref-idm140087953712576)
  - 集成配置语言， [集成配置语言](15-configuration-specifics.md#ref-idm140087953646176)
  - 集成在 Kubernetes 中， [集成配置语言](15-configuration-specifics.md#ref-idm140087953579008)
  - 语义验证， [语义验证](14-configuration-design-and-best-practices.md#ref-idm140087953820784)
  - 使用现有的通用脚本语言进行配置， [陷阱五：直接使用 Python、Ruby、Lua 等通用脚本语言](15-configuration-specifics.md#ref-idm140087953670656)
- 潜伏

  - AdWords 示例中的多数据中心设计计算， [计算能力](12-introducing-non-abstract-large-system-design.md#ref-idm140087954735136)
  - 对于 Home Depot 案例研究中的 API 调用， [API 调用的可用性和延迟](03-slo-engineering-case-studies.md#ref-idm140087958394944)
  - GCLB 的低延迟， [GCLB：低延迟](11-managing-load.md#ref-idm140087955203616)
  - 家得宝案例研究中的测量， [SLO 文化项目](03-slo-engineering-case-studies.md#ref-idm140087958410528)
  - 家得宝案例研究中的 SLO， [延迟](03-slo-engineering-case-studies.md#ref-idm140087958371840)
- 延迟 SLI， [完整示例](02-implementing-slos.md#ref-idm140087958971728)

  - API 和 HTTP 服务器延迟， [API 和 HTTP 服务器的可用性与延迟](02-implementing-slos.md#ref-idm140087958925616)
- 启动协调工程（LCE）团队， [上线协调工程团队](20-sre-team-lifecycles.md#ref-idm140087951812832)
- 在地理上分裂的 SRE 团队中的领导地位， [领导职责：共同负责一项服务](20-sre-team-lifecycles.md#ref-idm140087951877888)
- 传统系统， [根据反馈改进](06-eliminating-toil.md#ref-idm140087957370032)

  - 退役 Filer 支持的主目录、案例研究、 [案例二：停用文件服务器上的用户主目录](06-eliminating-toil.md#ref-ix_legacycs)-[通过组织措施引导行为](06-eliminating-toil.md#ref-idm140087957036384)
- Lewin 管理变革的三阶段模式， [勒温的三阶段模型](21-organizational-change-management-in-sre.md#ref-idm140087951764096)
- 在糟糕的事后复盘示例中受众有限， [分享范围有限](10-postmortem-culture-learning-from-failure.md#ref-idm140087955781952)
- 有限可用性阶段（服务生命周期），SRE 参与， [阶段三：有限开放](18-sre-engagement-model.md#ref-idm140087952754928)
- 线卡维修

  - 设计第一努力，Saturn 线卡维修， [第一版设计：维修 Saturn 线卡](06-eliminating-toil.md#ref-idm140087957289184)
  - Saturn 自动线卡修复工作流程， [实现](06-eliminating-toil.md#ref-idm140087957278192)
  - Saturn 与 Jupiter 线卡修复， [实现](06-eliminating-toil.md#ref-idm140087957257408)
  - 自动化前的工作流程 [背景](06-eliminating-toil.md#ref-idm140087957325616)
- 衬垫， [配置语法](14-configuration-design-and-best-practices.md#ref-idm140087953811184)
- 直播版， [示例环境](16-canarying-releases.md#ref-idm140087953260736)
- 加载

  - 人工生成， [生成模拟负载](16-canarying-releases.md#ref-idm140087953093072)
  - 仅在特定负载级别出现的错误， [新增缺陷](08-on-call.md#ref-idm140087956559744)
  - 基于负载的自动扩缩容， [结合多种策略管理负载](11-managing-load.md#ref-idm140087955052336)
  - 测试， [已有缺陷](08-on-call.md#ref-idm140087956586288)
- 负载均衡器监控， [API 和 HTTP 服务器的可用性与延迟](02-implementing-slos.md#ref-idm140087958922608)
- 负载均衡

  - 结合管理负载的策略， [结合多种策略管理负载](11-managing-load.md#ref-ix_ldbalcom)-[案例二：负载卸载适得其反](11-managing-load.md#ref-idm140087955037728)

    - 注意事项 [经验教训](11-managing-load.md#ref-idm140087955004976)
  - 对于数据处理流水线中的优先项目， [数据隔离与负载均衡](13-data-processing-pipelines.md#ref-idm140087954541760)
  - Google 云， [Google Cloud 负载均衡](11-managing-load.md#ref-ix_ldbal)-[为将来做好准备](11-managing-load.md#ref-idm140087955128080)

    - 案例研究，Pokémon Go GCLB， [案例一：在 GCLB 上运行 Pokémon GO](11-managing-load.md#ref-ix_ldbalGCcs)-[为将来做好准备](11-managing-load.md#ref-idm140087955133264)
    - GCLB，高可用性， [GCLB：高可用性](11-managing-load.md#ref-idm140087955200080)
    - GCLB，低延迟， [GCLB：低延迟](11-managing-load.md#ref-idm140087955208480)
    - 全局软件负载均衡器（GSLB）， [全局软件负载均衡器](11-managing-load.md#ref-idm140087955233136)
    - Google 前端， [Google 前端](11-managing-load.md#ref-idm140087955218336)
    - Maglev 负载均衡器， [Maglev](11-managing-load.md#ref-idm140087955254368)
    - 使用任播， [任播](11-managing-load.md#ref-idm140087955283632)
  - 任务级，在有状态系统上与自动扩缩容一起使用， [管理有状态系统](11-managing-load.md#ref-idm140087955092688)
  - 与自动扩缩容一起使用， [处理不健康的机器](11-managing-load.md#ref-idm140087955109824)
- 减负荷， [新增缺陷](08-on-call.md#ref-idm140087956545952), [结合多种策略管理负载](11-managing-load.md#ref-idm140087955040784)

  - 案例研究，当减载攻击时， [案例二：负载卸载适得其反](11-managing-load.md#ref-ix_ldshd)-[结语](11-managing-load.md#ref-idm140087954997808)

    - 减载注意事项， [经验教训](11-managing-load.md#ref-idm140087955010480)
- LogJoiner（AdWords 示例）， [LogJoiner](12-introducing-non-abstract-large-system-design.md#ref-idm140087954848448)

  - 缩放、计算、 [计算能力](12-introducing-non-abstract-large-system-design.md#ref-idm140087954823920)
  - 分片， [分片式 LogJoiner](12-introducing-non-abstract-large-system-design.md#ref-idm140087954787824)
- 原木， [监控数据来源](04-monitoring.md#ref-idm140087958184016)

  - 在基于日志和基于指标的监控系统之间进行选择， [问题](04-monitoring.md#ref-idm140087958160384)
  - 记录变更信息， [识别耗时](08-on-call.md#ref-idm140087956518640)
  - 基于日志的监控系统， [监控数据来源](04-monitoring.md#ref-idm140087958182784)
- 长期目标（SRE 团队）， [制定基本规则](18-sre-engagement-model.md#ref-idm140087952631280)
- 低（可用性）请求， [大规模告警管理](05-alerting-on-slos.md#ref-idm140087957631168)
- 低流量服务，错误预算告警， [低流量服务与错误预算告警](05-alerting-on-slos.md#ref-ix_lowtr)-[极高的可用性目标](05-alerting-on-slos.md#ref-idm140087957665776)

  - 结合服务， [合并多个服务](05-alerting-on-slos.md#ref-idm140087957699056)
  - 产生人工流量， [生成模拟流量](05-alerting-on-slos.md#ref-idm140087957711008)
  - 降低 SLO 或增加窗口， [降低 SLO 或延长窗口](05-alerting-on-slos.md#ref-idm140087957683056)
  - 改变服务和基础设施， [调整服务和基础设施](05-alerting-on-slos.md#ref-idm140087957694656)

<!-- English original
<a id="sec-13"></a>
-->

<a id="sec-13"></a>

<!-- English original
## M
-->

## M

<!-- English original
- machine learning, [Machine Learning](13-data-processing-pipelines.md#ref-idm140087954624208)

  - example machine learning data processing pipeline, [Machine Learning](13-data-processing-pipelines.md#ref-idm140087954612976)
- Maglev, [Anycast](11-managing-load.md#ref-idm140087955273456)

  - implementing stabilized anycast with, [Stabilized anycast](11-managing-load.md#ref-idm140087955265984)
  - packet delivery using consistent hashing and connection tracking, [Maglev](11-managing-load.md#ref-idm140087955238544)
- major incident response at PagerDuty, [Major incident response at PagerDuty](09-incident-response.md#ref-idm140087956046512)
- manual overrides and kill switches in autoscaling, [Including Kill Switches and Manual Overrides](11-managing-load.md#ref-idm140087955073120)
- MapReduce, evaluating for use in AdWords distributed system, [MapReduce](12-introducing-non-abstract-large-system-design.md#ref-idm140087954863088)
- maturity matrix for data processing pipeline, [Pipeline maturity matrix](13-data-processing-pipelines.md#ref-ix_matdpp)-[Pipeline Failures: Prevention and Response](13-data-processing-pipelines.md#ref-idm140087954220416)
- McKinsey’s 7-S change management model, [McKinsey’s 7-S Model](21-organizational-change-management-in-sre.md#ref-idm140087951750288)
- mean time to repair (MTTR), [Move Fast by Reducing the Cost of Failure](01-how-sre-relates-to-devops.md#ref-idm140087959245968)
- measurements

  - decision on what/how to measure for SLOs at Evernote, [Introduction of SLOs: A Journey in Progress](03-slo-engineering-case-studies.md#ref-idm140087958516832)
  - effectiveness of automated tasks, [Use Feedback to Improve](06-eliminating-toil.md#ref-idm140087957374032)
  - end-to-end measurement for data processing pipeline SLOs, [End-to-end measurement](13-data-processing-pipelines.md#ref-idm140087954543552)
  - importance in DevOps, [Measurement Is Crucial](01-how-sre-relates-to-devops.md#ref-idm140087959303344)
  - in DevOps and SRE, [Compare and Contrast](01-how-sre-relates-to-devops.md#ref-idm140087959207616)
  - in SRE with customers, [Step 3: Measure and Renegotiate](19-sre-reaching-beyond-your-walls.md#ref-idm140087952336528)
  - measurability in action items in postmortems, [Concrete action items](10-postmortem-culture-learning-from-failure.md#ref-idm140087955536048)
  - measuring the SLIs, [Measuring the SLIs](02-implementing-slos.md#ref-ix_measSLI)-[Using the SLIs to Calculate Starter SLOs](02-implementing-slos.md#ref-idm140087958858352)
  - measuring toil, [Measuring Toil](06-eliminating-toil.md#ref-ix_meastoil)-[Measuring Toil](06-eliminating-toil.md#ref-idm140087957532032), [Identify and Measure Toil](06-eliminating-toil.md#ref-idm140087957467456)
  - metrics for Home Depot services, [The SLO Culture Project](03-slo-engineering-case-studies.md#ref-idm140087958420112)
  - sources of, for API and HTTP sever availability and latency SLI, [API and HTTP server availability and latency](02-implementing-slos.md#ref-idm140087958919856)
  - with service level indicators (SLIs), [What to Measure: Using SLIs](02-implementing-slos.md#ref-idm140087959052048)
- meeting in person to resolve issues, [Meet in person (or as close to it as possible) to resolve issues](18-sre-engagement-model.md#ref-idm140087952553712)
- metrics, [Sources of Monitoring Data](04-monitoring.md#ref-idm140087958186208)

  - (see also measurements)
  - choosing between metrics-based and logs-based monitoring systems, [Problem](04-monitoring.md#ref-idm140087958161104)
  - collecting in canary deployments, time limits on, [Requirements on Monitoring Data](16-canarying-releases.md#ref-idm140087953113760)
  - establishing to evaluate team workload, [Protect yourself in the future](17-identifying-and-recovering-from-overload.md#ref-idm140087952814256)
  - indicating work overload, [Recognizing the Symptoms of Overload](17-identifying-and-recovering-from-overload.md#ref-idm140087952857008)
  - metric-based monitoring system, [Sources of Monitoring Data](04-monitoring.md#ref-idm140087958177024)
  - quantifiable, in good postmortem example, [Clarity](10-postmortem-culture-learning-from-failure.md#ref-idm140087955548448)
  - restructuring at Evernote for cloud datacenters, [Restructuring our monitoring and metrics](08-on-call.md#ref-idm140087956694224)
  - selecting and evaluating for canary deployments, [Selecting and Evaluating Metrics](16-canarying-releases.md#ref-ix_mtrccan)-[Use a Gradual Canary for Better Metric Selection](16-canarying-releases.md#ref-idm140087953148384)
  - selection for canarying in noninteractive systems, [Canarying in Noninteractive Systems](16-canarying-releases.md#ref-idm140087953119568)
  - visible and useful, from monitoring system, [Metrics with Purpose](04-monitoring.md#ref-ix_metricvisuse)-[Implementing Purposeful Metrics](04-monitoring.md#ref-idm140087957996192)

    - dependencies, [Dependencies](04-monitoring.md#ref-idm140087958051600)
    - implementing purposeful metrics, [Implementing Purposeful Metrics](04-monitoring.md#ref-idm140087958000224)
    - intended changes to your service, [Intended Changes](04-monitoring.md#ref-idm140087958060960)
    - on resource usage saturation, [Saturation](04-monitoring.md#ref-idm140087958025376)
    - status of served traffic, [Status of Served Traffic](04-monitoring.md#ref-idm140087958010384)
- microservices

  - combining for low-traffic services and error budget alerting, [Combining Services](05-alerting-on-slos.md#ref-idm140087957698368)
  - limiting how much an SRE team can accomplish, [SRE Engagement Model](18-sre-engagement-model.md#ref-idm140087952791552)
  - running hundreds on a shared platform, case study, [Background](07-simplicity.md#ref-idm140087956891808)
  - using microservice approach to creating data processing pipelines, [Using the microservice approach to creating pipelines](13-data-processing-pipelines.md#ref-idm140087954329776)
- migrations, [Migrations](06-eliminating-toil.md#ref-idm140087957506272)

  - automation in filer-backed home directory decommissioning, [Archiving and migration automation](06-eliminating-toil.md#ref-idm140087957079584)
- Mission Control program (SRE teams), [Mission Control](20-sre-team-lifecycles.md#ref-idm140087951857232)
- mistakes, handling appropriately, [Handling Mistakes Appropriately](18-sre-engagement-model.md#ref-idm140087952566176)
- mitigation delays, reducing, [Mitigation delay](08-on-call.md#ref-idm140087956511008)
- mitigation in incident response, [What could have been handled better?](09-incident-response.md#ref-idm140087956122880)

  - prioritizing mitigation above all else, [What could have been handled better?](09-incident-response.md#ref-idm140087956120448)
- mobility for SREs, [SRE Mobility](20-sre-team-lifecycles.md#ref-idm140087951839232)
- Moira portal, [Moira Portal](06-eliminating-toil.md#ref-idm140087957095904)
- monitoring, [Monitoring](04-monitoring.md#ref-ix_mon)-[Conclusion](04-monitoring.md#ref-idm140087957964320)

  - auditing and building shared dashboards in SRE with customers, [Step 2: Audit the Monitoring and Build Shared Dashboards](19-sre-reaching-beyond-your-walls.md#ref-idm140087952346384)
  - calculating SLOs from data, [Introduction of SLOs: A Journey in Progress](03-slo-engineering-case-studies.md#ref-idm140087958500240)
  - choosing between monitoring systems, examples, [Examples](04-monitoring.md#ref-idm140087958170752)
  - covering in interviews with SREs, [Finding Your First SRE](20-sre-team-lifecycles.md#ref-idm140087952245792)
  - data collection for causes of on-call paging, [Data quality](08-on-call.md#ref-idm140087956442176)
  - decisions on reliability and, [Your Users, Not Your Monitoring, Decide Your Reliability](19-sre-reaching-beyond-your-walls.md#ref-idm140087952412192)
  - desirable features of monitoring strategy, [Desirable Features of a Monitoring Strategy](04-monitoring.md#ref-ix_monfeat)-[Alerts](04-monitoring.md#ref-idm140087958194544)

    - alerts, [Alerts](04-monitoring.md#ref-idm140087958212560)
    - calculations support, [Calculations](04-monitoring.md#ref-idm140087958216080)
    - interfaces for data display, [Interfaces](04-monitoring.md#ref-idm140087958208256)
    - speed of data retrieval, [Speed](04-monitoring.md#ref-idm140087958231984)
  - for data processing pipeline, [Pipeline maturity matrix](13-data-processing-pipelines.md#ref-idm140087954273648)
  - implementation in common tooling adoption in SRE case study, [Implementation: Monitoring](21-organizational-change-management-in-sre.md#ref-idm140087951578160)
  - managing monitoring systems, [Managing Your Monitoring System](04-monitoring.md#ref-ix_monmg)-[Prefer Loose Coupling](04-monitoring.md#ref-idm140087958073856)

    - encouraging consistency, [Encourage Consistency](04-monitoring.md#ref-idm140087958101856)
    - loose coupling of components, [Prefer Loose Coupling](04-monitoring.md#ref-idm140087958092384)
    - treating configuration as code, [Treat Your Configuration as Code](04-monitoring.md#ref-idm140087958115312)
  - of release pipeline, [Release Engineering Principles](16-canarying-releases.md#ref-idm140087953324048)
  - or prevention fixes for pager alerts, [Rigor of follow-up](08-on-call.md#ref-idm140087956457584)
  - providing visible and useful metrics, [Metrics with Purpose](04-monitoring.md#ref-ix_monmet)-[Implementing Purposeful Metrics](04-monitoring.md#ref-idm140087957997248)

    - implementing purposeful metrics, [Implementing Purposeful Metrics](04-monitoring.md#ref-idm140087958000672)
    - on dependencies, [Dependencies](04-monitoring.md#ref-idm140087958047888)
    - on resource usage saturation, [Saturation](04-monitoring.md#ref-idm140087958023904)
    - status of served traffic, [Status of Served Traffic](04-monitoring.md#ref-idm140087958011536)
  - requirements in canary evaluation, [Requirements on Monitoring Data](16-canarying-releases.md#ref-idm140087953160112)
  - restructuring at Evernote for cloud datacenters, [Restructuring our monitoring and metrics](08-on-call.md#ref-idm140087956708016)
  - sources of data, [Sources of Monitoring Data](04-monitoring.md#ref-idm140087958189664)
  - system monitoring in Spotify case study, [System monitoring](13-data-processing-pipelines.md#ref-idm140087954029808)
  - testing alerting logic, [Testing Alerting Logic](04-monitoring.md#ref-idm140087958002864)
- Moonwalk, [Moonwalk](06-eliminating-toil.md#ref-idm140087957097456)
- multidatacenter design (AdWords example), [Multidatacenter](12-introducing-non-abstract-large-system-design.md#ref-idm140087954749104)

  - evaluating dataflow, [Evaluation](12-introducing-non-abstract-large-system-design.md#ref-idm140087954705984)
  - scaling, calculations for, [Calculations](12-introducing-non-abstract-large-system-design.md#ref-idm140087954732816)
- Murphy-Beyer effect, [Automate This Year’s Job Away](01-how-sre-relates-to-devops.md#ref-idm140087959254624)
- mutations, idempotent and two-phase, [Idempotent and Two-Phase Mutations](13-data-processing-pipelines.md#ref-idm140087954360400)
-->

- 机器学习， [机器学习](13-data-processing-pipelines.md#ref-idm140087954624208)

  - 机器学习数据处理流水线示例， [机器学习](13-data-processing-pipelines.md#ref-idm140087954612976)
- Maglev、 [任播](11-managing-load.md#ref-idm140087955273456)

  - 实施稳定的任播， [稳定化任播](11-managing-load.md#ref-idm140087955265984)
  - 使用一致的哈希和连接跟踪来传递数据包， [Maglev](11-managing-load.md#ref-idm140087955238544)
- PagerDuty 的重大事件响应， [PagerDuty 如何响应重大事件](09-incident-response.md#ref-idm140087956046512)
- 自动扩缩容中的手动覆盖和终止开关， [提供紧急停用开关和人工干预机制](11-managing-load.md#ref-idm140087955073120)
- MapReduce，评估在 AdWords 分布式系统中使用， [MapReduce](12-introducing-non-abstract-large-system-design.md#ref-idm140087954863088)
- 用于数据处理流水线的成熟度矩阵， [流水线成熟度矩阵](13-data-processing-pipelines.md#ref-ix_matdpp)-[预防和应对流水线故障](13-data-processing-pipelines.md#ref-idm140087954220416)
- 麦肯锡 7S 变更管理模式， [麦肯锡 7S 模型](21-organizational-change-management-in-sre.md#ref-idm140087951750288)
- 平均修复时间（MTTR）， [降低失败成本，加快迭代](01-how-sre-relates-to-devops.md#ref-idm140087959245968)
- 测量

  - 决定在 Evernote 上衡量什么/如何衡量 SLO， [引入 SLO 的历程](03-slo-engineering-case-studies.md#ref-idm140087958516832)
  - 自动化任务的有效性， [根据反馈改进](06-eliminating-toil.md#ref-idm140087957374032)
  - 数据处理流水线 SLO 的端到端测量， [端到端度量](13-data-processing-pipelines.md#ref-idm140087954543552)
  - 在 DevOps 中的重要性 [度量至关重要](01-how-sre-relates-to-devops.md#ref-idm140087959303344)
  - 在 DevOps 和 SRE 中， [异同对比](01-how-sre-relates-to-devops.md#ref-idm140087959207616)
  - 在与客户的 SRE 中， [第三步：度量并重新协商](19-sre-reaching-beyond-your-walls.md#ref-idm140087952336528)
  - 事后复盘中的行动项的可测量性， [行动项具体](10-postmortem-culture-learning-from-failure.md#ref-idm140087955536048)
  - 测量 SLI， [度量 SLI](02-implementing-slos.md#ref-ix_measSLI)-[根据 SLI 设定初始 SLO](02-implementing-slos.md#ref-idm140087958858352)
  - 测量琐碎事务， [度量琐碎事务](06-eliminating-toil.md#ref-ix_meastoil)-[度量琐碎事务](06-eliminating-toil.md#ref-idm140087957532032), [识别和度量琐碎事务](06-eliminating-toil.md#ref-idm140087957467456)
  - 家得宝服务指标， [SLO 文化项目](03-slo-engineering-case-studies.md#ref-idm140087958420112)
  - 对于 API 和 HTTP 服务器可用性和延迟 SLI 的源， [API 和 HTTP 服务器的可用性与延迟](02-implementing-slos.md#ref-idm140087958919856)
  - 带服务等级指标（SLI）， [用 SLI 确定度量对象](02-implementing-slos.md#ref-idm140087959052048)
- 亲自开会解决问题， [尽量当面解决问题](18-sre-engagement-model.md#ref-idm140087952553712)
- 指标， [监控数据来源](04-monitoring.md#ref-idm140087958186208)

  - （另见测量）
  - 在基于指标的和基于日志的监控系统之间进行选择， [问题](04-monitoring.md#ref-idm140087958161104)
  - 收集金丝雀部署，时间限制， [对监控数据的要求](16-canarying-releases.md#ref-idm140087953113760)
  - 建立评估团队工作量， [避免今后再次过载](17-identifying-and-recovering-from-overload.md#ref-idm140087952814256)
  - 表示工作过载， [识别过载的迹象](17-identifying-and-recovering-from-overload.md#ref-idm140087952857008)
  - 基于指标的监控系统， [监控数据来源](04-monitoring.md#ref-idm140087958177024)
  - 可量化的，在良好的事后复盘示例中， [表述清晰](10-postmortem-culture-learning-from-failure.md#ref-idm140087955548448)
  - 在 Evernote for Cloud 数据中心进行重组， [重构监控体系和指标](08-on-call.md#ref-idm140087956694224)
  - 为金丝雀部署选择和评估， [选择和评估指标](16-canarying-releases.md#ref-ix_mtrccan)-[通过渐进式金丝雀发布改进指标选择](16-canarying-releases.md#ref-idm140087953148384)
  - 在非交互式系统中选择金丝雀部署， [非交互式系统中的金丝雀发布](16-canarying-releases.md#ref-idm140087953119568)
  - 可见和有用的，来自监控系统， [明确指标的用途](04-monitoring.md#ref-ix_metricvisuse)-[按用途设计指标](04-monitoring.md#ref-idm140087957996192)

    - 依赖， [依赖项](04-monitoring.md#ref-idm140087958051600)
    - 实施有目的的指标， [按用途设计指标](04-monitoring.md#ref-idm140087958000224)
    - 对你的服务的预期更改， [计划内变更](04-monitoring.md#ref-idm140087958060960)
    - 关于资源使用饱和度， [饱和度](04-monitoring.md#ref-idm140087958025376)
    - 服务流量状况， [服务流量的处理状态](04-monitoring.md#ref-idm140087958010384)
- 微服务

  - 结合低流量服务和错误预算告警， [合并多个服务](05-alerting-on-slos.md#ref-idm140087957698368)
  - 限制一个 SRE 团队可以完成多少， [SRE 参与模型](18-sre-engagement-model.md#ref-idm140087952791552)
  - 在共享平台上运行数百个，案例研究， [背景](07-simplicity.md#ref-idm140087956891808)
  - 使用微服务方法创建数据处理流水线， [采用微服务方式构建流水线](13-data-processing-pipelines.md#ref-idm140087954329776)
- 迁移、 [迁移](06-eliminating-toil.md#ref-idm140087957506272)

  - Filer 支持的主目录退役中的自动化， [自动归档与迁移](06-eliminating-toil.md#ref-idm140087957079584)
- 任务控制计划（SRE 团队）， [任务控制计划（Mission Control）](20-sre-team-lifecycles.md#ref-idm140087951857232)
- 错误，妥善处理， [妥善处理失误](18-sre-engagement-model.md#ref-idm140087952566176)
- 缩短止血时间， [止血耗时](08-on-call.md#ref-idm140087956511008)
- 事件响应中的止血措施， [哪些地方可以做得更好？](09-incident-response.md#ref-idm140087956122880)

  - 优先止血， [哪些地方可以做得更好？](09-incident-response.md#ref-idm140087956120448)
- SRE 的移动性 [SRE 工程师内部流动](20-sre-team-lifecycles.md#ref-idm140087951839232)
- 莫伊拉门户， [Moira 门户](06-eliminating-toil.md#ref-idm140087957095904)
- 监控， [监测](04-monitoring.md#ref-ix_mon)-[结语](04-monitoring.md#ref-idm140087957964320)

  - 在 SRE 中与客户审核和构建共享仪表盘， [第二步：审查监控体系，建立共享仪表盘](19-sre-reaching-beyond-your-walls.md#ref-idm140087952346384)
  - 从数据计算 SLO， [引入 SLO 的历程](03-slo-engineering-case-studies.md#ref-idm140087958500240)
  - 在监控系统、示例之间进行选择 [示例](04-monitoring.md#ref-idm140087958170752)
  - 在与 SRE 的采访中报道， [物色第一位 SRE 工程师](20-sre-team-lifecycles.md#ref-idm140087952245792)
  - 呼叫呼叫原因的数据收集， [数据质量](08-on-call.md#ref-idm140087956442176)
  - 关于可靠性的决定， [用户体验决定可靠性，监控无法代替用户判断](19-sre-reaching-beyond-your-walls.md#ref-idm140087952412192)
  - 监测策略的理想特征， [监控策略应具备的特性](04-monitoring.md#ref-ix_monfeat)-[告警](04-monitoring.md#ref-idm140087958194544)

    - 告警， [告警](04-monitoring.md#ref-idm140087958212560)
    - 计算支持， [计算能力](04-monitoring.md#ref-idm140087958216080)
    - 数据显示接口， [接口](04-monitoring.md#ref-idm140087958208256)
    - 数据检索速度， [速度](04-monitoring.md#ref-idm140087958231984)
  - 对于数据处理流水线， [流水线成熟度矩阵](13-data-processing-pipelines.md#ref-idm140087954273648)
  - 在 SRE 案例研究中的通用工具采用中的实施， [实施：监控](21-organizational-change-management-in-sre.md#ref-idm140087951578160)
  - 管理监控系统， [管理监控系统](04-monitoring.md#ref-ix_monmg)-[优先采用松耦合设计](04-monitoring.md#ref-idm140087958073856)

    - 鼓励一致性， [提高一致性](04-monitoring.md#ref-idm140087958101856)
    - 零部件松耦合， [优先采用松耦合设计](04-monitoring.md#ref-idm140087958092384)
    - 将配置视为代码， [像管理代码一样管理配置](04-monitoring.md#ref-idm140087958115312)
  - 发布流水线， [发布工程原则](16-canarying-releases.md#ref-idm140087953324048)
  - 或针对值班告警的预防修复， [后续跟进是否到位](08-on-call.md#ref-idm140087956457584)
  - 提供可见和有用的指标， [明确指标的用途](04-monitoring.md#ref-ix_monmet)-[按用途设计指标](04-monitoring.md#ref-idm140087957997248)

    - 实施有目的的指标， [按用途设计指标](04-monitoring.md#ref-idm140087958000672)
    - 根据依赖， [依赖项](04-monitoring.md#ref-idm140087958047888)
    - 关于资源使用饱和度， [饱和度](04-monitoring.md#ref-idm140087958023904)
    - 服务流量状况， [服务流量的处理状态](04-monitoring.md#ref-idm140087958011536)
  - 金丝雀评估中的要求， [对监控数据的要求](16-canarying-releases.md#ref-idm140087953160112)
  - 在 Evernote for Cloud 数据中心进行重组， [重构监控体系和指标](08-on-call.md#ref-idm140087956708016)
  - 数据来源， [监控数据来源](04-monitoring.md#ref-idm140087958189664)
  - Spotify 案例研究中的系统监控， [系统监控](13-data-processing-pipelines.md#ref-idm140087954029808)
  - 测试告警逻辑， [测试告警逻辑](04-monitoring.md#ref-idm140087958002864)
- 月球漫步， [Moonwalk](06-eliminating-toil.md#ref-idm140087957097456)
- 多数据中心设计（AdWords 示例）， [多数据中心](12-introducing-non-abstract-large-system-design.md#ref-idm140087954749104)

  - 评估数据流， [评估](12-introducing-non-abstract-large-system-design.md#ref-idm140087954705984)
  - 缩放，计算， [计算能力](12-introducing-non-abstract-large-system-design.md#ref-idm140087954732816)
- 墨菲-拜尔效应， [让自动化接手今年的工作](01-how-sre-relates-to-devops.md#ref-idm140087959254624)
- 突变，幂等和两相， [幂等变更与两阶段变更](13-data-processing-pipelines.md#ref-idm140087954360400)

<!-- English original
<a id="sec-14"></a>
-->

<a id="sec-14"></a>

<!-- English original
## N
-->

## N

<!-- English original
- NALSD (see non-abstract large system design)
- negative acknowledgments (NACKs), [Google Front End](11-managing-load.md#ref-idm140087955212624)
- NFS/CIFS protocols, [Background](06-eliminating-toil.md#ref-idm140087957155648)
- non-abstract large system design (NALSD), [Introducing Non-Abstract Large System Design](12-introducing-non-abstract-large-system-design.md#ref-ix_NALSD)-[Conclusion](12-introducing-non-abstract-large-system-design.md#ref-idm140087954674608)

  - about, [What Is NALSD?](12-introducing-non-abstract-large-system-design.md#ref-idm140087954987664)
  - AdWords example, [AdWords Example](12-introducing-non-abstract-large-system-design.md#ref-ix_NALSDex)-[Evaluation](12-introducing-non-abstract-large-system-design.md#ref-idm140087954690400)

    - design process, [Design Process](12-introducing-non-abstract-large-system-design.md#ref-idm140087954957920)
    - distributed system, designing, [Distributed System](12-introducing-non-abstract-large-system-design.md#ref-ix_NALSDexdd)-[Evaluation](12-introducing-non-abstract-large-system-design.md#ref-idm140087954693920)
    - initial requirements, [Initial Requirements](12-introducing-non-abstract-large-system-design.md#ref-idm140087954935696)
    - running application on one machine, [One Machine](12-introducing-non-abstract-large-system-design.md#ref-idm140087954918608)
  - key questions in design iterations, [Conclusion](12-introducing-non-abstract-large-system-design.md#ref-idm140087954677344)
  - why non-abstract, [Why “Non-Abstract”?](12-introducing-non-abstract-large-system-design.md#ref-idm140087954974288)
- noninteractive systems, canarying in, [Canarying in Noninteractive Systems](16-canarying-releases.md#ref-idm140087953161712)
- norming (SRE teams), [Norming](20-sre-team-lifecycles.md#ref-idm140087952071568)
- NO_SLO requests, [Alerting at Scale](05-alerting-on-slos.md#ref-idm140087957629600)
-->

- NALSD（请参阅非抽象大规模系统设计）
- 负面确认（NACK）， [Google 前端](11-managing-load.md#ref-idm140087955212624)
- NFS/CIFS 协议， [背景](06-eliminating-toil.md#ref-idm140087957155648)
- 非抽象大规模系统设计（NALSD）， [介绍非抽象大系统设计](12-introducing-non-abstract-large-system-design.md#ref-ix_NALSD)-[结语](12-introducing-non-abstract-large-system-design.md#ref-idm140087954674608)

  - 关于， [什么是 NALSD？](12-introducing-non-abstract-large-system-design.md#ref-idm140087954987664)
  - AdWords 示例， [AdWords 示例](12-introducing-non-abstract-large-system-design.md#ref-ix_NALSDex)-[评估](12-introducing-non-abstract-large-system-design.md#ref-idm140087954690400)

    - 设计过程， [设计过程](12-introducing-non-abstract-large-system-design.md#ref-idm140087954957920)
    - 分布式系统，设计， [分布式系统](12-introducing-non-abstract-large-system-design.md#ref-ix_NALSDexdd)-[评估](12-introducing-non-abstract-large-system-design.md#ref-idm140087954693920)
    - 初期要求， [初始需求](12-introducing-non-abstract-large-system-design.md#ref-idm140087954935696)
    - 在一台机器上运行应用程序， [单机方案](12-introducing-non-abstract-large-system-design.md#ref-idm140087954918608)
  - 设计迭代中的关键问题， [结语](12-introducing-non-abstract-large-system-design.md#ref-idm140087954677344)
  - 为什么不抽象， [为什么强调“非抽象”？](12-introducing-non-abstract-large-system-design.md#ref-idm140087954974288)
- 非交互式系统，金丝雀部署， [非交互式系统中的金丝雀发布](16-canarying-releases.md#ref-idm140087953161712)
- 规范（SRE 团队）， [规范期](20-sre-team-lifecycles.md#ref-idm140087952071568)
- NO_SLO 请求， [大规模告警管理](05-alerting-on-slos.md#ref-idm140087957629600)

<!-- English original
<a id="sec-15"></a>
-->

<a id="sec-15"></a>

<!-- English original
## O
-->

## O

<!-- English original
- Omega, [Background](07-simplicity.md#ref-idm140087956947504)
- on-call, [On-Call](08-on-call.md#ref-ix_onc)-[Conclusion](08-on-call.md#ref-idm140087956282352)

  - actions in incident response, [Incident Response Training](09-incident-response.md#ref-idm140087955993888)
  - balancing between geographically split SRE teams, [Parity: Distributing Work Between Offices and Avoiding a “Night Shift”](20-sre-team-lifecycles.md#ref-idm140087951912096)
  - example setup within Google, [Example On-Call Setups Within Google and Outside Google](08-on-call.md#ref-ix_oncexG)-[Afterword](08-on-call.md#ref-idm140087956722496)
  - example setups, Evernote case study, [Moving our on-prem infrastructure to the cloud](08-on-call.md#ref-ix_oncexEv)-[Practical Implementation Details](08-on-call.md#ref-idm140087956668192)
  - flexibility in, [On-Call Flexibility](08-on-call.md#ref-ix_oncflex)-[Plan for part-time work schedules](08-on-call.md#ref-idm140087956331696)

    - scenario, a change in personal circumstances, [Scenario: A change in personal circumstances](08-on-call.md#ref-ix_oncflexscen)-[Plan for part-time work schedules](08-on-call.md#ref-idm140087956339136)
  - pager load, [Anatomy of Pager Load](08-on-call.md#ref-ix_oncpager)-[Vigilance](08-on-call.md#ref-idm140087956399584)

    - appropriate response times for pages, [Anatomy of Pager Load](08-on-call.md#ref-idm140087956657104)
    - contributors to high pager load, [Pager load inputs](08-on-call.md#ref-idm140087956624992)
    - scenario, a team in overload, [Scenario: A team in overload](08-on-call.md#ref-idm140087956634000)
  - recap from first SRE book, [Recap of “Being On-Call” Chapter of First SRE Book](08-on-call.md#ref-idm140087956799200)
  - team dynamics, [On-Call Team Dynamics](08-on-call.md#ref-ix_oncteamdyn)-[Proposal two: Improve team relations](08-on-call.md#ref-idm140087956294512)

    - scenario, a survive the week culture, [Scenario: A culture of “survive the week”](08-on-call.md#ref-ix_oncteamdynsur)-[Proposal two: Improve team relations](08-on-call.md#ref-idm140087956296384)
- operational load (or operational workload), [Identifying and Recovering from Overload](17-identifying-and-recovering-from-overload.md#ref-idm140087953049984)
- operational overload (or work overload), [Identifying and Recovering from Overload](17-identifying-and-recovering-from-overload.md#ref-idm140087953059952)
- operations, [How SRE Relates to DevOps](01-how-sre-relates-to-devops.md#ref-idm140087959360864)

  - and separation between development and production, [Share Ownership with Developers](01-how-sre-relates-to-devops.md#ref-idm140087959240992)
  - benefits provided by release engineering principles, [Release Engineering Principles](16-canarying-releases.md#ref-idm140087953330336)
  - covering in interviews with SREs, [Finding Your First SRE](20-sre-team-lifecycles.md#ref-idm140087952251008)
  - creating operational rigor with customers, [Step 5: Practice, Practice, Practice](19-sre-reaching-beyond-your-walls.md#ref-idm140087952315712)
  - developer involvement in, [Setting Ground Rules](18-sre-engagement-model.md#ref-idm140087952619920)
  - empowering ops engineers in SRE, [Proposal one: Empower your ops engineers](08-on-call.md#ref-idm140087956314432)
  - placing your first SRE in operations team, [Placing Your First SRE](20-sre-team-lifecycles.md#ref-idm140087952231152)
- Operations or Ops Lead (OL), [Main Roles in Incident Response](09-incident-response.md#ref-idm140087956244736)
- organizational change (positive), rewarding, [Reward positive organizational change](10-postmortem-culture-learning-from-failure.md#ref-idm140087955472000)
- organizational change management in SRE, [Organizational Change Management in SRE](21-organizational-change-management-in-sre.md#ref-ix_orgchg)-[Conclusion](21-organizational-change-management-in-sre.md#ref-idm140087951536464)

  - case study, common tooling adoption in SRE, [Background](21-organizational-change-management-in-sre.md#ref-ix_orgchgcs2)-[Lessons Learned](21-organizational-change-management-in-sre.md#ref-idm140087951551776)
  - case study, scaling Waze, [Background](21-organizational-change-management-in-sre.md#ref-ix_orgchgcs)-[Lessons Learned](21-organizational-change-management-in-sre.md#ref-idm140087951630128)
  - introduction to change management, [Introduction to Change Management](21-organizational-change-management-in-sre.md#ref-ix_orgchgintro)-[How These Theories Apply to SRE](21-organizational-change-management-in-sre.md#ref-idm140087951687584)

    - Deming Cycle, [The Deming Cycle](21-organizational-change-management-in-sre.md#ref-idm140087951706368)
    - emotion-based models, [Emotion-Based Models](21-organizational-change-management-in-sre.md#ref-idm140087951711568)
    - how the theories apply to SRE, [How These Theories Apply to SRE](21-organizational-change-management-in-sre.md#ref-idm140087951704912)
    - Kotter’s eight-step process, [Kotter’s Eight-Step Process for Leading Change](21-organizational-change-management-in-sre.md#ref-idm140087951754576)
    - Lewin’s three-stage model, [Lewin’s Three-Stage Model](21-organizational-change-management-in-sre.md#ref-idm140087951758784)
    - McKinsey’s 7-S model, [McKinsey’s 7-S Model](21-organizational-change-management-in-sre.md#ref-idm140087951749264)
    - Prosci ADKAR model, [The Prosci ADKAR Model](21-organizational-change-management-in-sre.md#ref-idm140087951728304)
  - SRE embraces change, [SRE Embraces Change](21-organizational-change-management-in-sre.md#ref-idm140087951781328)
- outages

  - problem summary in postmortems, [Key details omitted](10-postmortem-culture-learning-from-failure.md#ref-idm140087955829216)
  - reporting weekly, [Report incidents and outages weekly](10-postmortem-culture-learning-from-failure.md#ref-idm140087955436272)
  - top triggers of, [Results of Postmortem Analysis](appendix-c-results-of-postmortem-analysis.md#ref-idm140087951380624)
- overload, identifying and recovering from, [Identifying and Recovering from Overload](17-identifying-and-recovering-from-overload.md#ref-ix_ovrld)-[Conclusion](17-identifying-and-recovering-from-overload.md#ref-idm140087952795632)

  - case study, perceived overload after organizational and workload changes, [Background](17-identifying-and-recovering-from-overload.md#ref-ix_ovrlcs2)-[Lessons Learned](17-identifying-and-recovering-from-overload.md#ref-idm140087952863984)

    - decision on the solution, [What We Decided to Do](17-identifying-and-recovering-from-overload.md#ref-idm140087952947728)
    - lessons learned, [Lessons Learned](17-identifying-and-recovering-from-overload.md#ref-idm140087952876096)
    - long-term actions to address, [Long-term actions](17-identifying-and-recovering-from-overload.md#ref-idm140087952884416)
    - mid-term actions to address, [Mid-term actions](17-identifying-and-recovering-from-overload.md#ref-idm140087952905216)
    - problem statement, [Problem Statement](17-identifying-and-recovering-from-overload.md#ref-idm140087952945632)
    - results of actions, [Effects](17-identifying-and-recovering-from-overload.md#ref-idm140087952882464)
    - short-term actions to address, [Short-term actions](17-identifying-and-recovering-from-overload.md#ref-idm140087952922240)
  - case study, work overload when half a team leaves, [Background](17-identifying-and-recovering-from-overload.md#ref-ix_ovrldcs1)-[Lessons Learned](17-identifying-and-recovering-from-overload.md#ref-idm140087952973392)

    - decision on the solution, [What We Decided to Do](17-identifying-and-recovering-from-overload.md#ref-idm140087953007152)
    - implementation of the solution, [Implementation](17-identifying-and-recovering-from-overload.md#ref-idm140087952989680)
    - lessons learned, [Lessons Learned](17-identifying-and-recovering-from-overload.md#ref-idm140087952981152)
    - problem statement, [Problem Statement](17-identifying-and-recovering-from-overload.md#ref-idm140087953000064)
  - from load to overload, [From Load to Overload](17-identifying-and-recovering-from-overload.md#ref-ix_ovrldfrom)-[From Load to Overload](17-identifying-and-recovering-from-overload.md#ref-idm140087953017632)
  - mitigation strategies, [Strategies for Mitigating Overload](17-identifying-and-recovering-from-overload.md#ref-ix_ovrldmit)-[Protect yourself in the future](17-identifying-and-recovering-from-overload.md#ref-idm140087952807696)

    - recognizing symptoms of overload, [Recognizing the Symptoms of Overload](17-identifying-and-recovering-from-overload.md#ref-idm140087952866640)
    - reducing overload and restoring team health, [Reducing Overload and Restoring Team Health](17-identifying-and-recovering-from-overload.md#ref-idm140087952836048)
- ownership

  - action items in good postmortem example, [Concrete action items](10-postmortem-culture-learning-from-failure.md#ref-idm140087955540352)
  - missing, in bad postmortem example, [Missing ownership](10-postmortem-culture-learning-from-failure.md#ref-idm140087955788560)
  - of a service in geographically split SRE team, [Leadership: Joint ownership of a service](20-sre-team-lifecycles.md#ref-idm140087951875680)
  - of configurations, [Ownership and Change Tracking](14-configuration-design-and-best-practices.md#ref-idm140087953801616)
  - viewing postmortem owners as leaders, [Hold up postmortem owners as leaders](10-postmortem-culture-learning-from-failure.md#ref-idm140087955465152)
-->

- Omega， [背景](07-simplicity.md#ref-idm140087956947504)
- 呼叫， [呼叫](08-on-call.md#ref-ix_onc)-[结语](08-on-call.md#ref-idm140087956282352)

  - 事件响应中的行动， [事件响应培训](09-incident-response.md#ref-idm140087955993888)
  - 在地理上分裂的 SRE 团队之间平衡， [公平分工：在各地办公室之间分配工作，避免一方总值夜班](20-sre-team-lifecycles.md#ref-idm140087951912096)
  - Google 中的示例设置 [Google 内外的值班安排示例](08-on-call.md#ref-ix_oncexG)-[后记](08-on-call.md#ref-idm140087956722496)
  - 示例设置，Evernote 案例研究， [将本地基础设施迁至云端](08-on-call.md#ref-ix_oncexEv)-[具体实施细节](08-on-call.md#ref-idm140087956668192)
  - 灵活性， [灵活安排值班](08-on-call.md#ref-ix_oncflex)-[兼顾兼职工作安排](08-on-call.md#ref-idm140087956331696)

    - 场景，个人情况的变化， [情景：个人情况发生变化](08-on-call.md#ref-ix_oncflexscen)-[兼顾兼职工作安排](08-on-call.md#ref-idm140087956339136)
  - 值班告警负荷， [分析值班告警负荷](08-on-call.md#ref-ix_oncpager)-[警觉性](08-on-call.md#ref-idm140087956399584)

    - 值班告警的适当响应时间， [分析值班告警负荷](08-on-call.md#ref-idm140087956657104)
    - 高值班告警负荷的贡献者， [影响告警负荷的因素](08-on-call.md#ref-idm140087956624992)
    - 场景，一个超载的团队， [情景：团队不堪重负](08-on-call.md#ref-idm140087956634000)
  - 回顾第一本 SRE 书， [回顾《站点可靠性工程》中的值班一章](08-on-call.md#ref-idm140087956799200)
  - 团队动态， [值班团队的协作方式](08-on-call.md#ref-ix_oncteamdyn)-[建议二：改善团队关系](08-on-call.md#ref-idm140087956294512)

    - 场景，生存一周文化， [情景：“熬过这一周”的文化](08-on-call.md#ref-ix_oncteamdynsur)-[建议二：改善团队关系](08-on-call.md#ref-idm140087956296384)
- 操作负荷（或操作工作负荷）， [识别和从过载中恢复](17-identifying-and-recovering-from-overload.md#ref-idm140087953049984)
- 操作过载（或工作过载）， [识别和从过载中恢复](17-identifying-and-recovering-from-overload.md#ref-idm140087953059952)
- 操作， [SRE 与 DevOps 有何关系](01-how-sre-relates-to-devops.md#ref-idm140087959360864)

  - 以及开发和生产的分离， [与开发人员共同承担责任](01-how-sre-relates-to-devops.md#ref-idm140087959240992)
  - 发布工程原理提供的好处， [发布工程原则](16-canarying-releases.md#ref-idm140087953330336)
  - 在与 SRE 的采访中报道， [物色第一位 SRE 工程师](20-sre-team-lifecycles.md#ref-idm140087952251008)
  - 与客户建立运营严谨性， [第五步：反复演练](19-sre-reaching-beyond-your-walls.md#ref-idm140087952315712)
  - 开发人员参与， [制定基本规则](18-sre-engagement-model.md#ref-idm140087952619920)
  - 在 SRE 中赋予 OPS 工程师权力， [建议一：给运维工程师充分授权](08-on-call.md#ref-idm140087956314432)
  - 将你的第一个 SRE 放在运维团队中， [确定第一位 SRE 工程师的归属](20-sre-team-lifecycles.md#ref-idm140087952231152)
- 运维负责人（OL）， [事件响应的主要角色](09-incident-response.md#ref-idm140087956244736)
- 组织变革（积极的），有回报的， [奖励组织层面的积极变化](10-postmortem-culture-learning-from-failure.md#ref-idm140087955472000)
- SRE 中的组织变革管理， [SRE 中的组织变革管理](21-organizational-change-management-in-sre.md#ref-ix_orgchg)-[结语](21-organizational-change-management-in-sre.md#ref-idm140087951536464)

  - 案例研究，SRE 中常见的工具采用， [背景](21-organizational-change-management-in-sre.md#ref-ix_orgchgcs2)-[经验教训](21-organizational-change-management-in-sre.md#ref-idm140087951551776)
  - 案例研究，扩展 Waze， [背景](21-organizational-change-management-in-sre.md#ref-ix_orgchgcs)-[经验教训](21-organizational-change-management-in-sre.md#ref-idm140087951630128)
  - 变更管理简介， [变革管理简介](21-organizational-change-management-in-sre.md#ref-ix_orgchgintro)-[这些理论如何应用于 SRE](21-organizational-change-management-in-sre.md#ref-idm140087951687584)

    - 戴明周期， [戴明循环](21-organizational-change-management-in-sre.md#ref-idm140087951706368)
    - 基于情感的模型， [基于情绪的模型](21-organizational-change-management-in-sre.md#ref-idm140087951711568)
    - 这些理论如何适用于 SRE， [这些理论如何应用于 SRE](21-organizational-change-management-in-sre.md#ref-idm140087951704912)
    - 科特的八个步骤 [科特领导变革的八步法](21-organizational-change-management-in-sre.md#ref-idm140087951754576)
    - 勒温的三阶段模型， [勒温的三阶段模型](21-organizational-change-management-in-sre.md#ref-idm140087951758784)
    - 麦肯锡的 7-S 型号， [麦肯锡 7S 模型](21-organizational-change-management-in-sre.md#ref-idm140087951749264)
    - 普罗西阿德卡尔模型， [Prosci ADKAR 模型](21-organizational-change-management-in-sre.md#ref-idm140087951728304)
  - SRE 拥抱变化， [SRE 拥抱变化](21-organizational-change-management-in-sre.md#ref-idm140087951781328)
- 服务中断

  - 事后复盘中的问题摘要， [遗漏关键细节](10-postmortem-culture-learning-from-failure.md#ref-idm140087955829216)
  - 每周报道， [每周通报事件和服务中断情况](10-postmortem-culture-learning-from-failure.md#ref-idm140087955436272)
  - 顶级触发器， [事后复盘分析结果](appendix-c-results-of-postmortem-analysis.md#ref-idm140087951380624)
- 超载、识别和恢复， [识别和从过载中恢复](17-identifying-and-recovering-from-overload.md#ref-ix_ovrld)-[结语](17-identifying-and-recovering-from-overload.md#ref-idm140087952795632)

  - 案例研究，组织和工作量变化后的超负荷， [背景](17-identifying-and-recovering-from-overload.md#ref-ix_ovrlcs2)-[经验教训](17-identifying-and-recovering-from-overload.md#ref-idm140087952863984)

    - 决定解决， [我们的方案](17-identifying-and-recovering-from-overload.md#ref-idm140087952947728)
    - 吸取的教训， [经验教训](17-identifying-and-recovering-from-overload.md#ref-idm140087952876096)
    - 长期采取的行动， [长期措施](17-identifying-and-recovering-from-overload.md#ref-idm140087952884416)
    - 中期采取的行动， [中期措施](17-identifying-and-recovering-from-overload.md#ref-idm140087952905216)
    - 问题陈述， [问题描述](17-identifying-and-recovering-from-overload.md#ref-idm140087952945632)
    - 行动的结果， [成效](17-identifying-and-recovering-from-overload.md#ref-idm140087952882464)
    - 解决短期行动， [短期措施](17-identifying-and-recovering-from-overload.md#ref-idm140087952922240)
  - 案例研究，半个团队离开时工作超负荷， [背景](17-identifying-and-recovering-from-overload.md#ref-ix_ovrldcs1)-[经验教训](17-identifying-and-recovering-from-overload.md#ref-idm140087952973392)

    - 决定解决， [我们的方案](17-identifying-and-recovering-from-overload.md#ref-idm140087953007152)
    - 解决方案的实施， [实现](17-identifying-and-recovering-from-overload.md#ref-idm140087952989680)
    - 吸取的教训， [经验教训](17-identifying-and-recovering-from-overload.md#ref-idm140087952981152)
    - 问题陈述， [问题描述](17-identifying-and-recovering-from-overload.md#ref-idm140087953000064)
  - 从负载到超载， [从负载到过载](17-identifying-and-recovering-from-overload.md#ref-ix_ovrldfrom)-[从负载到过载](17-identifying-and-recovering-from-overload.md#ref-idm140087953017632)
  - 缓解策略， [缓解过载的策略](17-identifying-and-recovering-from-overload.md#ref-ix_ovrldmit)-[避免今后再次过载](17-identifying-and-recovering-from-overload.md#ref-idm140087952807696)

    - 识别超负荷症状， [识别过载的迹象](17-identifying-and-recovering-from-overload.md#ref-idm140087952866640)
    - 减少超载和恢复团队健康， [减轻过载，恢复团队健康](17-identifying-and-recovering-from-overload.md#ref-idm140087952836048)
- 所有权

  - 良好事后复盘示例中的操作项目， [行动项具体](10-postmortem-culture-learning-from-failure.md#ref-idm140087955540352)
  - 在糟糕的事后复盘示例中缺失， [责任归属不明](10-postmortem-culture-learning-from-failure.md#ref-idm140087955788560)
  - 在地理上分裂的 SRE 团队中的服务， [领导职责：共同负责一项服务](20-sre-team-lifecycles.md#ref-idm140087951875680)
  - 的配置， [明确负责人并跟踪变更](14-configuration-design-and-best-practices.md#ref-idm140087953801616)
  - 将事后复盘所有者视为领导者， [让复盘负责人发挥带头作用](10-postmortem-culture-learning-from-failure.md#ref-idm140087955465152)

<!-- English original
<a id="sec-16"></a>
-->

<a id="sec-16"></a>

<!-- English original
## P
-->

## P

<!-- English original
- pager load, [Anatomy of Pager Load](08-on-call.md#ref-ix_pager)-[Vigilance](08-on-call.md#ref-idm140087956399184)

  - appropriate response times, [Anatomy of Pager Load](08-on-call.md#ref-idm140087956653408)
  - determining causes of high load, [Pager load inputs](08-on-call.md#ref-idm140087956625248)

    - alerting, [Alerting](08-on-call.md#ref-idm140087956484368)
    - data quality, [Data quality](08-on-call.md#ref-idm140087956432688)
    - identification delay for root cause of pages, [Identification delay](08-on-call.md#ref-idm140087956535152)
    - mitigation delay, [Mitigation delay](08-on-call.md#ref-idm140087956509952)
    - new bugs in production, [New bugs](08-on-call.md#ref-idm140087956581472)
    - preexisting bugs, [Preexisting bugs](08-on-call.md#ref-idm140087956599808)
    - rigor of follow-up, [Rigor of follow-up](08-on-call.md#ref-idm140087956469600)
    - vigilance, [Vigilance](08-on-call.md#ref-idm140087956409744)
  - scenario, a team in overload, [Scenario: A team in overload](08-on-call.md#ref-idm140087956635088)
- PagerDuty, incident response case study, [Case Study 4: Incident Response at PagerDuty](09-incident-response.md#ref-ix_PaDu)-[Tools used for incident response](09-incident-response.md#ref-idm140087956004960)
- part-time work schedules for on-call engineers, [Plan for part-time work schedules](08-on-call.md#ref-idm140087956349808)
- participatory management, [What We Decided to Do](17-identifying-and-recovering-from-overload.md#ref-idm140087952947984)
- Paxos consensus algorithm, [Multidatacenter](12-introducing-non-abstract-large-system-design.md#ref-idm140087954739904)
- pDNS (Production DNS), eliminating dependency on itself (case study), [Background](07-simplicity.md#ref-idm140087956870608)
- peak-end rule, [Your Users, Not Your Monitoring, Decide Your Reliability](19-sre-reaching-beyond-your-walls.md#ref-idm140087952412912)
- perceived overload, [Identifying and Recovering from Overload](17-identifying-and-recovering-from-overload.md#ref-idm140087953038656), [From Load to Overload](17-identifying-and-recovering-from-overload.md#ref-idm140087953033744)

  - after organizational and workload changes, case study, [Background](17-identifying-and-recovering-from-overload.md#ref-ix_percovr)-[Lessons Learned](17-identifying-and-recovering-from-overload.md#ref-idm140087952871888)
  - reducing by giving team members more control and power, [Reducing Overload and Restoring Team Health](17-identifying-and-recovering-from-overload.md#ref-idm140087952836880)
- performance

  - current performance as determinant of SLOs, [What to Measure: Using SLIs](02-implementing-slos.md#ref-idm140087959018208)
  - KPI (key performance indicator), SLO compliance as, [Getting Started](02-implementing-slos.md#ref-idm140087959075440)
- performing (SRE team), [Performing](20-sre-team-lifecycles.md#ref-idm140087952028128)

  - partnering on architecture, [Partnering on architecture](20-sre-team-lifecycles.md#ref-idm140087952021936)
  - self-regulating workload, [Self-regulating workload](20-sre-team-lifecycles.md#ref-idm140087952012384)
- pets vs. cattle approach, [Increase Uniformity](06-eliminating-toil.md#ref-idm140087957408944)
- pipeline components, [Types of components](02-implementing-slos.md#ref-idm140087958995040)

  - SLIs for freshness, coverage, and correctness, [Pipeline freshness, coverage, and correctness](02-implementing-slos.md#ref-idm140087958910976)
- pipelines, data processing (see data processing pipelines)
- Piper/Git-on-Borg version control system, [What We Decided to Do](06-eliminating-toil.md#ref-idm140087957124368)
- Plan-Do-Check-Act (or PDCA) Cycle, [The Deming Cycle](21-organizational-change-management-in-sre.md#ref-idm140087951708544)
- planning by SRE and development teams, [Planning and Executing](18-sre-engagement-model.md#ref-idm140087952615712)
- platforms

  - everything important becomes a platform, [Everything Important Eventually Becomes a Platform](19-sre-reaching-beyond-your-walls.md#ref-idm140087952399552)
  - running, reliability and, [If You Run a Platform, Then Reliability Is a Partnership](19-sre-reaching-beyond-your-walls.md#ref-idm140087952403744)
- playbooks, maintaining, [Training roadmap](08-on-call.md#ref-idm140087956741440)

  - entries for data processing pipelines, [Playbook entries](13-data-processing-pipelines.md#ref-idm140087954508992)
- point fixes for paging alerts, [Rigor of follow-up](08-on-call.md#ref-idm140087956461808)
- Pokémon GO on GCLB, case study, [Case Study 1: Pokémon GO on GCLB](11-managing-load.md#ref-ix_Pkemn)-[Future-proofing](11-managing-load.md#ref-idm140087955131232)
- positive behaviors, [Be positive](18-sre-engagement-model.md#ref-idm140087952556416)
- postmortems, [Postmortem Culture: Learning from Failure](10-postmortem-culture-learning-from-failure.md#ref-ix_pmrt)-[Conclusion](10-postmortem-culture-learning-from-failure.md#ref-idm140087955307088)

  - bad postmortem example, [Case Study](10-postmortem-culture-learning-from-failure.md#ref-ix_pmrtbad)-[Why Is This Postmortem Bad?](10-postmortem-culture-learning-from-failure.md#ref-idm140087955846096)

    - flaws in, [Why Is This Postmortem Bad?](10-postmortem-culture-learning-from-failure.md#ref-ix_pmrtbadwhy)-[Delayed publication](10-postmortem-culture-learning-from-failure.md#ref-idm140087955780816)
  - blameless, [Compare and Contrast](01-how-sre-relates-to-devops.md#ref-idm140087959202432), [It’s Better to Fix It Yourself; Don’t Blame Someone Else](01-how-sre-relates-to-devops.md#ref-idm140087959166464)
  - case study, rack decommission leading to service latency, [Case Study](10-postmortem-culture-learning-from-failure.md#ref-ix_pmrtcs)-[Case Study](10-postmortem-culture-learning-from-failure.md#ref-idm140087955910496)
  - conducting joint postmortems with customers, [Step 5: Practice, Practice, Practice](19-sre-reaching-beyond-your-walls.md#ref-idm140087952308256)
  - good postmortem example, [Good Postmortem](10-postmortem-culture-learning-from-failure.md#ref-ix_pmrtgood)-[Why Is This Postmortem Better?](10-postmortem-culture-learning-from-failure.md#ref-idm140087955562544)

    - good writing practices used, [Why Is This Postmortem Better?](10-postmortem-culture-learning-from-failure.md#ref-idm140087955560400)
  - organizational incentives for, [Organizational Incentives](10-postmortem-culture-learning-from-failure.md#ref-ix_pmrtorg)-[Repeating incidents](10-postmortem-culture-learning-from-failure.md#ref-idm140087955393040)

    - modeling and enforcing blameless behavior, [Model and Enforce Blameless Behavior](10-postmortem-culture-learning-from-failure.md#ref-idm140087955497232)
    - responding to postmortem culture failures, [Respond to Postmortem Culture Failures](10-postmortem-culture-learning-from-failure.md#ref-idm140087955430896)
    - rewarding postmortem outcomes, [Reward Postmortem Outcomes](10-postmortem-culture-learning-from-failure.md#ref-idm140087955481776)
    - sharing postmortems openly, [Share Postmortems Openly](10-postmortem-culture-learning-from-failure.md#ref-idm140087955452640)
  - results of postmortem analysis, [Results of Postmortem Analysis](appendix-c-results-of-postmortem-analysis.md#ref-idm140087951385872)
  - templates for, [Tools and Templates](10-postmortem-culture-learning-from-failure.md#ref-idm140087955391840)

    - Google template, [Google’s template](10-postmortem-culture-learning-from-failure.md#ref-idm140087955386384)
    - other industry templates, [Other industry templates](10-postmortem-culture-learning-from-failure.md#ref-idm140087955377856)
  - tools for, [Postmortem Tooling](10-postmortem-culture-learning-from-failure.md#ref-idm140087955365360)

    - checklist, [Postmortem checklist](10-postmortem-culture-learning-from-failure.md#ref-idm140087955351216)
    - follow-up on postmortems, [Postmortem follow-up](10-postmortem-culture-learning-from-failure.md#ref-idm140087955335888)
    - other industry tools, [Other industry tools](10-postmortem-culture-learning-from-failure.md#ref-idm140087955316528)
    - postmortem analysis, [Postmortem analysis](10-postmortem-culture-learning-from-failure.md#ref-idm140087955324416)
    - postmortem creation, [Postmortem creation](10-postmortem-culture-learning-from-failure.md#ref-idm140087955361296)
    - storage, [Postmortem storage](10-postmortem-culture-learning-from-failure.md#ref-idm140087955340256)
- precision in SLO alerts, [Alerting Considerations](05-alerting-on-slos.md#ref-idm140087957949344)
- preparations for incidents, [Prepare Beforehand](09-incident-response.md#ref-idm140087955988816)
- preventative actions in postmortems, [Key action item characteristics missing](10-postmortem-culture-learning-from-failure.md#ref-idm140087955817696), [Concrete action items](10-postmortem-culture-learning-from-failure.md#ref-idm140087955532096)
- priorities

  - adjusting according to SLOs and error budget, [Adjusting Priorities According to Your SLOs and Error Budget](18-sre-engagement-model.md#ref-idm140087952571600)
  - business and production, understanding, [Communicating Business and Production Priorities](18-sre-engagement-model.md#ref-idm140087952712880)
- prioritizing and triaging issues, [Prioritize and triage within one quarter](17-identifying-and-recovering-from-overload.md#ref-idm140087952819808)
- probers, [What to Measure: Using SLIs](02-implementing-slos.md#ref-idm140087959019488), [Introduction of SLOs: A Journey in Progress](03-slo-engineering-case-studies.md#ref-idm140087958514496), [Generating Artificial Traffic](05-alerting-on-slos.md#ref-idm140087957705056)

  - use at Evernote in monitoring, [Introduction of SLOs: A Journey in Progress](03-slo-engineering-case-studies.md#ref-idm140087958511760)
- problem summary (postmortems), [Key details omitted](10-postmortem-culture-learning-from-failure.md#ref-idm140087955831152)
- problems (simulated), practicing with customers, [Step 5: Practice, Practice, Practice](19-sre-reaching-beyond-your-walls.md#ref-idm140087952311472)
- process documentation for data processing pipelines, [Process documentation](13-data-processing-pipelines.md#ref-idm140087954507728)
- production

  - automation, covering in interviews with SREs, [Finding Your First SRE](20-sre-team-lifecycles.md#ref-idm140087952243008)
  - boundaries between application development and, [Share Ownership with Developers](01-how-sre-relates-to-devops.md#ref-idm140087959243920)
  - contributors to high pager load, [Pager load inputs](08-on-call.md#ref-idm140087956616240)

    - preexisting bugs, [Preexisting bugs](08-on-call.md#ref-idm140087956598128)
  - data processing pipeline readiness for, [Pipeline Production Readiness](13-data-processing-pipelines.md#ref-ix_proddpp)-[Pipeline Failures: Prevention and Response](13-data-processing-pipelines.md#ref-idm140087954221744)
  - managing services in DevOps and SRE, [Compare and Contrast](01-how-sre-relates-to-devops.md#ref-idm140087959204480)
  - priorities, communication by SRE and developer teams, [Communicating Business and Production Priorities](18-sre-engagement-model.md#ref-idm140087952710768)
  - production excellence reviews, [Production Excellence](20-sre-team-lifecycles.md#ref-idm140087951807904)
  - wisdom from, [Work to Minimize Toil](01-how-sre-relates-to-devops.md#ref-idm140087959266112)
- production interrupts, [Production Interrupts](06-eliminating-toil.md#ref-idm140087957510816)
- Production Readiness Reviews (PRRs), [Pipeline Production Readiness](13-data-processing-pipelines.md#ref-idm140087954326400), [SRE Engagement Model](18-sre-engagement-model.md#ref-idm140087952798496), [Aligning Goals](18-sre-engagement-model.md#ref-idm140087952671120)
- productionizing a service, [Phase 2: Active Development](18-sre-engagement-model.md#ref-idm140087952756752)
- programming languages

  - configuration as code, [Separate Configuration and Resulting Data](14-configuration-design-and-best-practices.md#ref-idm140087953853088)
  - designing accidental or ad hoc language features in configuration system, [Pitfall 2: Designing Accidental or Ad Hoc Language Features](15-configuration-specifics.md#ref-idm140087953695328)
  - failing to recognize configuration as programming language problem, [Pitfall 1: Failing to Recognize Configuration as a Programming Language Problem](15-configuration-specifics.md#ref-idm140087953713520)
  - use for configuration, [What Is Configuration?](14-configuration-design-and-best-practices.md#ref-idm140087953947696)
  - using existing general-purpose scripting languages for configuration, [Pitfall 5: Using an Existing General-Purpose Scripting Language Like Python, Ruby, or Lua](15-configuration-specifics.md#ref-idm140087953675184)
- project lifecycle complexity, case study, [Case Study 2: Project Lifecycle Complexity](07-simplicity.md#ref-idm140087956955648)
- Prometheus monitoring system, [Prefer Loose Coupling](04-monitoring.md#ref-idm140087958081120)
- Prosci ADKAR model, [The Prosci ADKAR Model](21-organizational-change-management-in-sre.md#ref-idm140087951730144), [How These Theories Apply to SRE](21-organizational-change-management-in-sre.md#ref-idm140087951696096), [Background](21-organizational-change-management-in-sre.md#ref-idm140087951608592), [What We Decided to Do](21-organizational-change-management-in-sre.md#ref-idm140087951596720)

  - mapping implementation phase of change project, [Design](21-organizational-change-management-in-sre.md#ref-idm140087951586176)
- protocol buffers, [Pitfall 1: Failing to Recognize Configuration as a Programming Language Problem](15-configuration-specifics.md#ref-idm140087953700496), [Integrating Custom Applications (In-House Software)](15-configuration-specifics.md#ref-idm140087953498944)
- psychological safety

  - in on-call rotations, [Recap of “Being On-Call” Chapter of First SRE Book](08-on-call.md#ref-idm140087956790192)
  - interpersonal risk taking, [Problem Statement](17-identifying-and-recovering-from-overload.md#ref-idm140087952946704)
  - regaining by identifying and alleviating psychological stressors, [Identify and alleviate psychosocial stressors](17-identifying-and-recovering-from-overload.md#ref-idm140087952828544)
- publication of postmortems, [Delayed publication](10-postmortem-culture-learning-from-failure.md#ref-idm140087955779648), [Promptness](10-postmortem-culture-learning-from-failure.md#ref-idm140087955507312)
-->

- 值班告警负荷， [分析值班告警负荷](08-on-call.md#ref-ix_pager)-[警觉性](08-on-call.md#ref-idm140087956399184)

  - 适当的响应时间， [分析值班告警负荷](08-on-call.md#ref-idm140087956653408)
  - 确定高负荷的原因， [影响告警负荷的因素](08-on-call.md#ref-idm140087956625248)

    - 告警， [告警](08-on-call.md#ref-idm140087956484368)
    - 数据质量， [数据质量](08-on-call.md#ref-idm140087956432688)
    - 值班告警根本原因的识别延迟， [识别耗时](08-on-call.md#ref-idm140087956535152)
    - 止血耗时， [止血耗时](08-on-call.md#ref-idm140087956509952)
    - 生产中的新错误， [新增缺陷](08-on-call.md#ref-idm140087956581472)
    - 预先存在的错误， [已有缺陷](08-on-call.md#ref-idm140087956599808)
    - 后续的严谨， [后续跟进是否到位](08-on-call.md#ref-idm140087956469600)
    - 警惕， [警觉性](08-on-call.md#ref-idm140087956409744)
  - 场景，一个超载的团队， [情景：团队不堪重负](08-on-call.md#ref-idm140087956635088)
- PagerDuty，事件响应案例研究， [案例四：PagerDuty 的事件响应](09-incident-response.md#ref-ix_PaDu)-[事件响应工具](09-incident-response.md#ref-idm140087956004960)
- 值班工程师的兼职工作时间表， [兼顾兼职工作安排](08-on-call.md#ref-idm140087956349808)
- 参与式管理， [我们的方案](17-identifying-and-recovering-from-overload.md#ref-idm140087952947984)
- Paxos 共识算法， [多数据中心](12-introducing-non-abstract-large-system-design.md#ref-idm140087954739904)
- PDNS（生产 DNS），消除对自身的依赖（案例研究）， [背景](07-simplicity.md#ref-idm140087956870608)
- 高峰期规则， [用户体验决定可靠性，监控无法代替用户判断](19-sre-reaching-beyond-your-walls.md#ref-idm140087952412912)
- 感知过载， [识别和从过载中恢复](17-identifying-and-recovering-from-overload.md#ref-idm140087953038656), [从负载到过载](17-identifying-and-recovering-from-overload.md#ref-idm140087953033744)

  - 在组织和工作量变化之后，案例研究， [背景](17-identifying-and-recovering-from-overload.md#ref-ix_percovr)-[经验教训](17-identifying-and-recovering-from-overload.md#ref-idm140087952871888)
  - 通过赋予团队成员更多的控制权和权力来减少 [减轻过载，恢复团队健康](17-identifying-and-recovering-from-overload.md#ref-idm140087952836880)
- 表演

  - 当前性能作为 SLO 的决定因素， [用 SLI 确定度量对象](02-implementing-slos.md#ref-idm140087959018208)
  - KPI（关键绩效指标），SLO 合规性， [如何起步](02-implementing-slos.md#ref-idm140087959075440)
- 表演（SRE 团队）， [高效期](20-sre-team-lifecycles.md#ref-idm140087952028128)

  - 与建筑合作， [共同设计架构](20-sre-team-lifecycles.md#ref-idm140087952021936)
  - 自我调节工作量， [自主调节工作负荷](20-sre-team-lifecycles.md#ref-idm140087952012384)
- 宠物与牛的方法， [提高一致性](06-eliminating-toil.md#ref-idm140087957408944)
- 流水线组件， [组件类型](02-implementing-slos.md#ref-idm140087958995040)

  - SLI 用于新鲜度、覆盖率和正确性， [数据流水线的新鲜度、覆盖率和正确性](02-implementing-slos.md#ref-idm140087958910976)
- 流水线、数据处理（见数据处理流水线）
- Piper/Git-on-Borg 版本控制系统， [我们的方案](06-eliminating-toil.md#ref-idm140087957124368)
- 计划-做-检查-ACT（或 PDCA）循环， [戴明循环](21-organizational-change-management-in-sre.md#ref-idm140087951708544)
- SRE 和开发团队的规划， [规划与执行](18-sre-engagement-model.md#ref-idm140087952615712)
- 平台

  - 重要的一切都变成了一个平台， [重要的系统最终都会成为平台](19-sre-reaching-beyond-your-walls.md#ref-idm140087952399552)
  - 运行、可靠性、 [运营平台需要与客户共同保障可靠性](19-sre-reaching-beyond-your-walls.md#ref-idm140087952403744)
- 剧本，维护， [培训计划](08-on-call.md#ref-idm140087956741440)

  - 数据处理流水线的条目， [操作手册条目](13-data-processing-pipelines.md#ref-idm140087954508992)
- 值班告警的点修复， [后续跟进是否到位](08-on-call.md#ref-idm140087956461808)
- Pokémon Go on GCLB，案例研究， [案例一：在 GCLB 上运行 Pokémon GO](11-managing-load.md#ref-ix_Pkemn)-[为将来做好准备](11-managing-load.md#ref-idm140087955131232)
- 积极的行为， [保持积极态度](18-sre-engagement-model.md#ref-idm140087952556416)
- 事后复盘， [事后复盘文化：从失败中学习](10-postmortem-culture-learning-from-failure.md#ref-ix_pmrt)-[结语](10-postmortem-culture-learning-from-failure.md#ref-idm140087955307088)

  - 糟糕的事后复盘示例， [案例研究](10-postmortem-culture-learning-from-failure.md#ref-ix_pmrtbad)-[这份复盘报告有哪些问题？](10-postmortem-culture-learning-from-failure.md#ref-idm140087955846096)

    - 缺陷， [这份复盘报告有哪些问题？](10-postmortem-culture-learning-from-failure.md#ref-ix_pmrtbadwhy)-[发布不及时](10-postmortem-culture-learning-from-failure.md#ref-idm140087955780816)
  - 不指责任何人， [异同对比](01-how-sre-relates-to-devops.md#ref-idm140087959202432), [主动解决问题，避免指责他人](01-how-sre-relates-to-devops.md#ref-idm140087959166464)
  - 案例研究，机架退役导致服务延迟， [案例研究](10-postmortem-culture-learning-from-failure.md#ref-ix_pmrtcs)-[案例研究](10-postmortem-culture-learning-from-failure.md#ref-idm140087955910496)
  - 与客户联合事后复盘， [第五步：反复演练](19-sre-reaching-beyond-your-walls.md#ref-idm140087952308256)
  - 好的事后复盘示例， [正面复盘示例](10-postmortem-culture-learning-from-failure.md#ref-ix_pmrtgood)-[这份复盘报告好在哪里？](10-postmortem-culture-learning-from-failure.md#ref-idm140087955562544)

    - 使用的良好写作实践， [这份复盘报告好在哪里？](10-postmortem-culture-learning-from-failure.md#ref-idm140087955560400)
  - 组织激励措施， [组织激励措施](10-postmortem-culture-learning-from-failure.md#ref-ix_pmrtorg)-[同类事件反复发生](10-postmortem-culture-learning-from-failure.md#ref-idm140087955393040)

    - 建模和执行不指责的行为， [以身作则，落实不指责的原则](10-postmortem-culture-learning-from-failure.md#ref-idm140087955497232)
    - 应对事后复盘文化失败， [应对复盘文化中的问题](10-postmortem-culture-learning-from-failure.md#ref-idm140087955430896)
    - 奖励事后复盘结果， [奖励复盘带来的成果](10-postmortem-culture-learning-from-failure.md#ref-idm140087955481776)
    - 公开分享事后复盘， [公开分享复盘报告](10-postmortem-culture-learning-from-failure.md#ref-idm140087955452640)
  - 事后复盘分析结果， [事后复盘分析结果](appendix-c-results-of-postmortem-analysis.md#ref-idm140087951385872)
  - 模板， [工具与模板](10-postmortem-culture-learning-from-failure.md#ref-idm140087955391840)

    - Google 模板， [Google 的模板](10-postmortem-culture-learning-from-failure.md#ref-idm140087955386384)
    - 其他行业模板， [其他业界模板](10-postmortem-culture-learning-from-failure.md#ref-idm140087955377856)
  - 工具， [事后复盘工具](10-postmortem-culture-learning-from-failure.md#ref-idm140087955365360)

    - 清单， [复盘检查清单](10-postmortem-culture-learning-from-failure.md#ref-idm140087955351216)
    - 跟进事后复盘， [复盘后续跟进](10-postmortem-culture-learning-from-failure.md#ref-idm140087955335888)
    - 其他行业工具， [其他业界工具](10-postmortem-culture-learning-from-failure.md#ref-idm140087955316528)
    - 事后复盘分析， [分析复盘报告](10-postmortem-culture-learning-from-failure.md#ref-idm140087955324416)
    - 事后复盘创建， [创建复盘报告](10-postmortem-culture-learning-from-failure.md#ref-idm140087955361296)
    - 存储， [保存复盘报告](10-postmortem-culture-learning-from-failure.md#ref-idm140087955340256)
- SLO 告警的精确度， [设计告警时的考量](05-alerting-on-slos.md#ref-idm140087957949344)
- 事件准备， [提前准备](09-incident-response.md#ref-idm140087955988816)
- 事后复盘中的预防措施， [行动项缺少关键信息](10-postmortem-culture-learning-from-failure.md#ref-idm140087955817696), [行动项具体](10-postmortem-culture-learning-from-failure.md#ref-idm140087955532096)
- 优先事项

  - 根据 SLO 和错误预算进行调整， [根据 SLO 和错误预算调整优先级](18-sre-engagement-model.md#ref-idm140087952571600)
  - 商业和生产，理解， [沟通业务和生产运维的优先事项](18-sre-engagement-model.md#ref-idm140087952712880)
- 优先考虑和分类问题， [在一个季度内完成任务分类和优先级排序](17-identifying-and-recovering-from-overload.md#ref-idm140087952819808)
- 探测器， [用 SLI 确定度量对象](02-implementing-slos.md#ref-idm140087959019488), [引入 SLO 的历程](03-slo-engineering-case-studies.md#ref-idm140087958514496), [生成模拟流量](05-alerting-on-slos.md#ref-idm140087957705056)

  - 在 Evernote 监控中使用， [引入 SLO 的历程](03-slo-engineering-case-studies.md#ref-idm140087958511760)
- 问题摘要（事后复盘）， [遗漏关键细节](10-postmortem-culture-learning-from-failure.md#ref-idm140087955831152)
- 问题（模拟），与客户一起练习， [第五步：反复演练](19-sre-reaching-beyond-your-walls.md#ref-idm140087952311472)
- 数据处理流水线的流程文档， [流程文档](13-data-processing-pipelines.md#ref-idm140087954507728)
- 产生式

  - 自动化，在与 SRE 的采访中涵盖， [物色第一位 SRE 工程师](20-sre-team-lifecycles.md#ref-idm140087952243008)
  - 应用开发和应用程序之间的界限 [与开发人员共同承担责任](01-how-sre-relates-to-devops.md#ref-idm140087959243920)
  - 高值班告警负荷的贡献者， [影响告警负荷的因素](08-on-call.md#ref-idm140087956616240)

    - 预先存在的错误， [已有缺陷](08-on-call.md#ref-idm140087956598128)
  - 数据处理流水线准备就绪， [流水线上线准备](13-data-processing-pipelines.md#ref-ix_proddpp)-[预防和应对流水线故障](13-data-processing-pipelines.md#ref-idm140087954221744)
  - DevOps 和 SRE 中的服务管理 [异同对比](01-how-sre-relates-to-devops.md#ref-idm140087959204480)
  - 优先级、SRE 和开发人员团队的沟通， [沟通业务和生产运维的优先事项](18-sre-engagement-model.md#ref-idm140087952710768)
  - 卓越生产评审， [卓越生产](20-sre-team-lifecycles.md#ref-idm140087951807904)
  - 智慧来自， [尽量减少琐碎事务](01-how-sre-relates-to-devops.md#ref-idm140087959266112)
- 生产中断， [生产环境中的临时干扰](06-eliminating-toil.md#ref-idm140087957510816)
- 生产就绪评审（PRRs）， [流水线上线准备](13-data-processing-pipelines.md#ref-idm140087954326400), [SRE 参与模型](18-sre-engagement-model.md#ref-idm140087952798496), [统一目标](18-sre-engagement-model.md#ref-idm140087952671120)
- 生产服务， [阶段二：积极开发](18-sre-engagement-model.md#ref-idm140087952756752)
- 编程语言

  - 配置为代码， [将配置与生成的数据分开](14-configuration-design-and-best-practices.md#ref-idm140087953853088)
  - 在配置系统中设计意外或临时语言功能， [陷阱二：无意中引入语言特性或临时拼凑特性](15-configuration-specifics.md#ref-idm140087953695328)
  - 无法将配置识别为编程语言问题， [陷阱一：忽视配置本质上是编程语言问题](15-configuration-specifics.md#ref-idm140087953713520)
  - 用于配置， [什么是配置？](14-configuration-design-and-best-practices.md#ref-idm140087953947696)
  - 使用现有的通用脚本语言进行配置， [陷阱五：直接使用 Python、Ruby、Lua 等通用脚本语言](15-configuration-specifics.md#ref-idm140087953675184)
- 项目生命周期复杂性，案例研究， [案例二：项目生命周期的复杂性](07-simplicity.md#ref-idm140087956955648)
- Prometheus 监测系统， [优先采用松耦合设计](04-monitoring.md#ref-idm140087958081120)
- 普罗西阿德卡尔模型， [Prosci ADKAR 模型](21-organizational-change-management-in-sre.md#ref-idm140087951730144), [这些理论如何应用于 SRE](21-organizational-change-management-in-sre.md#ref-idm140087951696096), [背景](21-organizational-change-management-in-sre.md#ref-idm140087951608592), [我们的方案](21-organizational-change-management-in-sre.md#ref-idm140087951596720)

  - 变革项目的映射实施阶段， [设计](21-organizational-change-management-in-sre.md#ref-idm140087951586176)
- 协议缓冲区， [陷阱一：忽视配置本质上是编程语言问题](15-configuration-specifics.md#ref-idm140087953700496), [集成自研应用程序](15-configuration-specifics.md#ref-idm140087953498944)
- 心理安全

  - 在呼叫轮值中， [回顾《站点可靠性工程》中的值班一章](08-on-call.md#ref-idm140087956790192)
  - 人际风险承担， [问题描述](17-identifying-and-recovering-from-overload.md#ref-idm140087952946704)
  - 通过识别和减轻心理压力来恢复， [识别并缓解心理和社会压力](17-identifying-and-recovering-from-overload.md#ref-idm140087952828544)
- 事后复盘的出版， [发布不及时](10-postmortem-culture-learning-from-failure.md#ref-idm140087955779648), [及时发布](10-postmortem-culture-learning-from-failure.md#ref-idm140087955507312)

<!-- English original
<a id="sec-17"></a>
-->

<a id="sec-17"></a>

<!-- English original
## Q
-->

## Q

<!-- English original
- quality of service (QoS)

  - agreement on definition at Evernote, [Introduction of SLOs: A Journey in Progress](03-slo-engineering-case-studies.md#ref-idm140087958494752)
  - maintaining while increasing feature velocity, [Evernote’s SLO Story](03-slo-engineering-case-studies.md#ref-idm140087958551040)
- quality SLI, [A Worked Example](02-implementing-slos.md#ref-idm140087958956032)
- QueryMap (AdWords example), [LogJoiner](12-introducing-non-abstract-large-system-design.md#ref-idm140087954834992)

  - scaling, calculations for

    - in multidatacenter design, [Calculations](12-introducing-non-abstract-large-system-design.md#ref-idm140087954726400)
- QueryStore (AdWords example), [LogJoiner](12-introducing-non-abstract-large-system-design.md#ref-idm140087954844976)

  - scaling, calculations for, [Calculations](12-introducing-non-abstract-large-system-design.md#ref-idm140087954816448)
-->

- 服务质量（QoS）

  - evernote 上的定义协议， [引入 SLO 的历程](03-slo-engineering-case-studies.md#ref-idm140087958494752)
  - 在增加特征速度的同时保持 [Evernote 的 SLO 实践](03-slo-engineering-case-studies.md#ref-idm140087958551040)
- 质量 SLI， [完整示例](02-implementing-slos.md#ref-idm140087958956032)
- 查询映射（AdWords 示例）， [LogJoiner](12-introducing-non-abstract-large-system-design.md#ref-idm140087954834992)

  - 缩放，计算

    - 在多数据中心设计中， [计算能力](12-introducing-non-abstract-large-system-design.md#ref-idm140087954726400)
- QueryStore（AdWords 示例）， [LogJoiner](12-introducing-non-abstract-large-system-design.md#ref-idm140087954844976)

  - 缩放，计算， [计算能力](12-introducing-non-abstract-large-system-design.md#ref-idm140087954816448)

<!-- English original
<a id="sec-18"></a>
-->

<a id="sec-18"></a>

<!-- English original
## R
-->

## R

<!-- English original
- recall (SLO alerts), [Alerting Considerations](05-alerting-on-slos.md#ref-idm140087957946000)
- recovery efforts (in postmortems), [Key details omitted](10-postmortem-culture-learning-from-failure.md#ref-idm140087955822464)
- region-level outages in data processing pipeline, [Region-level outage](13-data-processing-pipelines.md#ref-idm140087954167696)
- regional groups of instances (RMiGs), autoscalers balancing instances across, [Avoiding Traffic Imbalance](11-managing-load.md#ref-idm140087955057312)
- relationships, sustaining between SRE and other teams, [Sustaining an Effective Ongoing Relationship](18-sre-engagement-model.md#ref-ix_relsus)-[Understand differences in communication](18-sre-engagement-model.md#ref-idm140087952549984)
- release candidate version, [Our Example Setup](16-canarying-releases.md#ref-idm140087953255424)
- release engineering, [Canarying Releases](16-canarying-releases.md#ref-idm140087953365040)

  - and canarying, [Release Engineering and Canarying](16-canarying-releases.md#ref-idm140087953279904)
  - principles, [Release Engineering Principles](16-canarying-releases.md#ref-ix_relengr)-[Balancing Release Velocity and Reliability](16-canarying-releases.md#ref-idm140087953311248)
- releases

  - benefits of frequent, smaller releases, [Identification delay](08-on-call.md#ref-idm140087956521856)
  - canarying (see canarying releases)
  - shepherding, [Release Shepherding](06-eliminating-toil.md#ref-idm140087957515248)
- reliability

  - as a partnership if you run a platform, [If You Run a Platform, Then Reliability Is a Partnership](19-sre-reaching-beyond-your-walls.md#ref-idm140087952405648)
  - as most important feature, [Reliability Is the Most Important Feature](19-sre-reaching-beyond-your-walls.md#ref-idm140087952428528)
  - balancing release velocity and, [Balancing Release Velocity and Reliability](16-canarying-releases.md#ref-idm140087953306512)
  - configuration and, [Configuration and Reliability](14-configuration-design-and-best-practices.md#ref-idm140087953943568)
  - considering work on as specialized role, [Consider Reliability Work as a Specialized Role](01-how-sre-relates-to-devops.md#ref-idm140087959147008)
  - decided by users, not monitoring, [Your Users, Not Your Monitoring, Decide Your Reliability](19-sre-reaching-beyond-your-walls.md#ref-idm140087952416080)
  - experimenting with relaxing SLOs, [Experimenting with Relaxing Your SLOs](02-implementing-slos.md#ref-idm140087958594288)
  - improvements in, resulting from postmortems, [Highlight improved reliability](10-postmortem-culture-learning-from-failure.md#ref-idm140087955466272)
  - reliability hackathon for products at risk, [Reassessing When Ground Rules Start to Slip](18-sre-engagement-model.md#ref-idm140087952583744)
  - reliability targets and error budgets, [Reliability Targets and Error Budgets](02-implementing-slos.md#ref-idm140087959067648)
- rename-and-shame, [Conclusion](01-how-sre-relates-to-devops.md#ref-idm140087959127728)
- repeating incidents, finding causes of, [Repeating incidents](10-postmortem-culture-learning-from-failure.md#ref-idm140087955405712)
- replication toil, [Configuration-Induced Toil](15-configuration-specifics.md#ref-idm140087953744896)

  - automating for configuration, [Reducing Configuration-Induced Toil](15-configuration-specifics.md#ref-idm140087953737376)
- reports on SLO compliance, [Dashboards and Reports](02-implementing-slos.md#ref-idm140087958754144)
- reproducible builds, [Release Engineering Principles](16-canarying-releases.md#ref-idm140087953345888)
- request-driven components, [Types of components](02-implementing-slos.md#ref-idm140087958997008)
- requests

  - grouping request types into buckets of similar availability requirements, [Alerting at Scale](05-alerting-on-slos.md#ref-idm140087957652272)
  - specific mix of, bugs manifesting with, [New bugs](08-on-call.md#ref-idm140087956557280)
- Requiem (postmortem storage tool), [Postmortem storage](10-postmortem-culture-learning-from-failure.md#ref-idm140087955339760)
- reset time (SLO alerts), [Alerting Considerations](05-alerting-on-slos.md#ref-idm140087957940752)
- resources

  - metrics about resource consumption, [Calculations](04-monitoring.md#ref-idm140087958225248)
  - monitoring resource usage, [Saturation](04-monitoring.md#ref-idm140087958026880)
  - resource planning for data processing pipelines, [Implement Autoscaling and Resource Planning](13-data-processing-pipelines.md#ref-idm140087954424032)
  - unexpected growth in data processing pipeline, causing failures, [Unexpected resource growth](13-data-processing-pipelines.md#ref-idm140087954169968)
- response times to pages, [Anatomy of Pager Load](08-on-call.md#ref-idm140087956651328)
- reusing code in data processing pipelines, [Reusing code](13-data-processing-pipelines.md#ref-idm140087954337376)
- revenue coverage, [Be Thoughtful and Disciplined](19-sre-reaching-beyond-your-walls.md#ref-idm140087952301728)
- reviews, designing in SRE with customers, [Step 4: Design Reviews and Risk Analysis](19-sre-reaching-beyond-your-walls.md#ref-idm140087952325696)
- revision control system, storing monitoring system configuration in, [Treat Your Configuration as Code](04-monitoring.md#ref-idm140087958116416)
- risk analysis in SRE with customers, [Step 4: Design Reviews and Risk Analysis](19-sre-reaching-beyond-your-walls.md#ref-idm140087952325024)
- risks and mitigations for first SRE team, [Risks and mitigations](20-sre-team-lifecycles.md#ref-idm140087952146384)
- risks, identifying by SRE team to developer team, [Identifying Risks](18-sre-engagement-model.md#ref-idm140087952701968)
- roadmaps, [Planning and Executing](18-sre-engagement-model.md#ref-idm140087952610960)
- roll forward deployment vs. simple canary deployment, [A Roll Forward Deployment Versus a Simple Canary Deployment](16-canarying-releases.md#ref-ix_rollfwd)-[Canary Implementation](16-canarying-releases.md#ref-idm140087953231360)
- rollback strategy for releases, [New bugs](08-on-call.md#ref-idm140087956567072)

  - configuration changes, [Safe Configuration Change Application](14-configuration-design-and-best-practices.md#ref-idm140087953778848)
  - promptly removing bugs from production, [Mitigation delay](08-on-call.md#ref-idm140087956505280)
- rolling update strategy, [Safe Configuration Change Application](14-configuration-design-and-best-practices.md#ref-idm140087953776912)
- root causes and trigger (in postmortems), [Key details omitted](10-postmortem-culture-learning-from-failure.md#ref-idm140087955826992), [Blamelessness](10-postmortem-culture-learning-from-failure.md#ref-idm140087955524032)
- routing

  - anycast methodology, [Anycast](11-managing-load.md#ref-idm140087955281856)
- RPCs (remote procedure calls)

  - managing load with, [Lessons learned](11-managing-load.md#ref-idm140087955009712)
  - monitoring system metrics on, [Dependencies](04-monitoring.md#ref-idm140087958040000)
-->

- 召回（SLO 告警）， [设计告警时的考量](05-alerting-on-slos.md#ref-idm140087957946000)
- 恢复工作（事后复盘）， [遗漏关键细节](10-postmortem-culture-learning-from-failure.md#ref-idm140087955822464)
- 数据处理流水线中的区域级中断， [区域级服务中断](13-data-processing-pipelines.md#ref-idm140087954167696)
- 区域实例组（RMIG）、自动扩缩容器平衡实例 [避免流量分布不均](11-managing-load.md#ref-idm140087955057312)
- SRE 和其他团队之间的关系， [维持有效的长期协作](18-sre-engagement-model.md#ref-ix_relsus)-[理解沟通方式的差异](18-sre-engagement-model.md#ref-idm140087952549984)
- 发布候选版本， [示例环境](16-canarying-releases.md#ref-idm140087953255424)
- 释放工程， [金丝雀部署版本](16-canarying-releases.md#ref-idm140087953365040)

  - 和金丝雀部署， [发布工程与金丝雀发布](16-canarying-releases.md#ref-idm140087953279904)
  - 原则， [发布工程原则](16-canarying-releases.md#ref-ix_relengr)-[平衡发布速度与可靠性](16-canarying-releases.md#ref-idm140087953311248)
- 发布

  - 频繁、较小的版本的好处， [识别耗时](08-on-call.md#ref-idm140087956521856)
  - 金丝雀部署（请参阅金丝雀部署版本）
  - 牧羊人， [跟进发布](06-eliminating-toil.md#ref-idm140087957515248)
- 可靠性

  - 作为合作伙伴，如果你运行平台， [运营平台需要与客户共同保障可靠性](19-sre-reaching-beyond-your-walls.md#ref-idm140087952405648)
  - 作为最重要的功能， [可靠性是最重要的功能](19-sre-reaching-beyond-your-walls.md#ref-idm140087952428528)
  - 平衡释放速度和， [平衡发布速度与可靠性](16-canarying-releases.md#ref-idm140087953306512)
  - 配置和， [配置与可靠性](14-configuration-design-and-best-practices.md#ref-idm140087953943568)
  - 考虑担任专业角色， [考虑设立专职的可靠性岗位](01-how-sre-relates-to-devops.md#ref-idm140087959147008)
  - 由用户决定，而不是监控， [用户体验决定可靠性，监控无法代替用户判断](19-sre-reaching-beyond-your-walls.md#ref-idm140087952416080)
  - 尝试放松的 SLO， [尝试放宽 SLO](02-implementing-slos.md#ref-idm140087958594288)
  - 事后复盘带来的改进， [突出可靠性的改善](10-postmortem-culture-learning-from-failure.md#ref-idm140087955466272)
  - 有风险的产品的可靠性黑客马拉松， [基本规则逐渐失效时重新评估](18-sre-engagement-model.md#ref-idm140087952583744)
  - 可靠性目标和错误预算， [可靠性目标与错误预算](02-implementing-slos.md#ref-idm140087959067648)
- 重命名和耻辱， [结语](01-how-sre-relates-to-devops.md#ref-idm140087959127728)
- 重复事件，找出原因， [同类事件反复发生](10-postmortem-culture-learning-from-failure.md#ref-idm140087955405712)
- 复制琐碎事务， [配置引发的琐碎事务](15-configuration-specifics.md#ref-idm140087953744896)

  - 自动化配置， [减少配置引发的琐碎事务](15-configuration-specifics.md#ref-idm140087953737376)
- SLO 合规性报告， [仪表盘与报告](02-implementing-slos.md#ref-idm140087958754144)
- 可重复的构建， [发布工程原则](16-canarying-releases.md#ref-idm140087953345888)
- 请求驱动的组件， [组件类型](02-implementing-slos.md#ref-idm140087958997008)
- 请求

  - 将请求类型分组到类似可用性要求的存储桶中， [大规模告警管理](05-alerting-on-slos.md#ref-idm140087957652272)
  - 具体的组合，出现的错误， [新增缺陷](08-on-call.md#ref-idm140087956557280)
- 安魂曲（事后复盘存储工具）， [保存复盘报告](10-postmortem-culture-learning-from-failure.md#ref-idm140087955339760)
- 重置时间（SLO 告警）， [设计告警时的考量](05-alerting-on-slos.md#ref-idm140087957940752)
- 资源

  - 有关资源消耗的指标， [计算能力](04-monitoring.md#ref-idm140087958225248)
  - 监控资源使用情况， [饱和度](04-monitoring.md#ref-idm140087958026880)
  - 数据处理流水线的资源规划， [实施自动扩缩容与资源规划](13-data-processing-pipelines.md#ref-idm140087954424032)
  - 数据处理流水线意外增长，导致故障， [资源用量意外增长](13-data-processing-pipelines.md#ref-idm140087954169968)
- 对值班告警的响应时间， [分析值班告警负荷](08-on-call.md#ref-idm140087956651328)
- 在数据处理流水线中重用代码， [复用代码](13-data-processing-pipelines.md#ref-idm140087954337376)
- 收入覆盖率， [深思熟虑，严守规范](19-sre-reaching-beyond-your-walls.md#ref-idm140087952301728)
- 评论，与客户一起在 SRE 中设计， [第四步：设计评审与风险分析](19-sre-reaching-beyond-your-walls.md#ref-idm140087952325696)
- 修订控制系统，存储监控系统配置， [像管理代码一样管理配置](04-monitoring.md#ref-idm140087958116416)
- SRE 中与客户的风险分析， [第四步：设计评审与风险分析](19-sre-reaching-beyond-your-walls.md#ref-idm140087952325024)
- 一级 SRE 团队的风险和缓解措施 [风险及应对措施](20-sre-team-lifecycles.md#ref-idm140087952146384)
- 风险，由 SRE 团队识别到开发人员团队， [识别风险](18-sre-engagement-model.md#ref-idm140087952701968)
- 路线图， [规划与执行](18-sre-engagement-model.md#ref-idm140087952610960)
- 前滚部署与简单的金丝雀部署， [对比前向部署和简单的金丝雀部署](16-canarying-releases.md#ref-ix_rollfwd)-[实现金丝雀发布](16-canarying-releases.md#ref-idm140087953231360)
- 发布的回滚策略， [新增缺陷](08-on-call.md#ref-idm140087956567072)

  - 配置更改， [安全地应用配置变更](14-configuration-design-and-best-practices.md#ref-idm140087953778848)
  - 及时从生产中删除错误， [止血耗时](08-on-call.md#ref-idm140087956505280)
- 滚动更新策略， [安全地应用配置变更](14-configuration-design-and-best-practices.md#ref-idm140087953776912)
- 根本原因和触发器（在事后复盘中）， [遗漏关键细节](10-postmortem-culture-learning-from-failure.md#ref-idm140087955826992), [不指责任何人](10-postmortem-culture-learning-from-failure.md#ref-idm140087955524032)
- 路由

  - 任播方法， [任播](11-managing-load.md#ref-idm140087955281856)
- RPC（远程过程调用）

  - 管理负载， [经验教训](11-managing-load.md#ref-idm140087955009712)
  - 监控系统指标， [依赖项](04-monitoring.md#ref-idm140087958040000)

<!-- English original
<a id="sec-19"></a>
-->

<a id="sec-19"></a>

<!-- English original
## S
-->

## S

<!-- English original
- satellites, [Case Study](10-postmortem-culture-learning-from-failure.md#ref-idm140087955924544)
- scaling, [Autoscaling](11-managing-load.md#ref-idm140087955122416)

  - (see also autoscaling)
  - calculations for AdWords NALSD example, [Calculations](12-introducing-non-abstract-large-system-design.md#ref-idm140087954898048)
  - calculations for LogJoiner, QueryStore, ClickMap,, and QueryMap in AdWords example, [Calculations](12-introducing-non-abstract-large-system-design.md#ref-idm140087954825392)
  - during limited availability phase of service lifecycle, [Phase 3: Limited Availability](18-sre-engagement-model.md#ref-idm140087952749136)
  - of SRE to larger environments, [Scaling SRE to Larger Environments](18-sre-engagement-model.md#ref-ix_scaleSRE)-[Running Cohesive Distributed SRE Teams](18-sre-engagement-model.md#ref-idm140087952507072)
  - scalability of data processing pipeline, [Pipeline maturity matrix](13-data-processing-pipelines.md#ref-idm140087954288912)
  - Waze case study, [Background](21-organizational-change-management-in-sre.md#ref-ix_scaleWaze)-[Lessons Learned](21-organizational-change-management-in-sre.md#ref-idm140087951637936)
- scheduling on-call engineers, [On-Call Flexibility](08-on-call.md#ref-ix_schedonc)-[Plan for part-time work schedules](08-on-call.md#ref-idm140087956333680)

  - scenario, a change in personal circumstances, [Scenario: A change in personal circumstances](08-on-call.md#ref-ix_schedoncscen)-[Plan for part-time work schedules](08-on-call.md#ref-idm140087956332240)

    - automating on-call scheduling, [Automate on-call scheduling](08-on-call.md#ref-idm140087956373328)
    - planning for long-term breaks, [Plan for long-term breaks](08-on-call.md#ref-idm140087956357888)
    - planning for part-time work schedules, [Plan for part-time work schedules](08-on-call.md#ref-idm140087956348976)
    - planning for short-term swaps, [Plan for short-term swaps](08-on-call.md#ref-idm140087956362928)
- scripting languages, general-purpose, using for configuration system, [Pitfall 5: Using an Existing General-Purpose Scripting Language Like Python, Ruby, or Lua](15-configuration-specifics.md#ref-idm140087953672480)
- security policies for data processing pipeline, adhering to, [Adhere to Access Control and Security Policies](13-data-processing-pipelines.md#ref-idm140087954411248)
- self-healing, [New bugs](08-on-call.md#ref-idm140087956547200)
- self-regulating workload (SRE team), [Self-regulating workload](20-sre-team-lifecycles.md#ref-idm140087952013360)
- self-service methods for users, [Provide Self-Service Methods](06-eliminating-toil.md#ref-idm140087957436432), [Build self-service interfaces](06-eliminating-toil.md#ref-idm140087957047760)
- semantic validation (configuration), [Semantic validation](14-configuration-design-and-best-practices.md#ref-idm140087953821888)
- service complexity and forming more SRE teams, [Where to split](20-sre-team-lifecycles.md#ref-idm140087951971504)

  - pitfalls of team splits, [Pitfalls](20-sre-team-lifecycles.md#ref-idm140087951963120)
  - where to split the work, [Where to split](20-sre-team-lifecycles.md#ref-idm140087951970640)
- service level agreements (SLAs)

  - and dependency failures in data processing pipelines, [Plan for Dependency Failure](13-data-processing-pipelines.md#ref-idm140087954529264)
  - Google and Evernote, [Breaking Down the SLO Wall Between Customer and Cloud Provider](03-slo-engineering-case-studies.md#ref-idm140087958491520)
- service level indicators (SLIs), [Implementing SLOs](02-implementing-slos.md#ref-idm140087959104960)

  - abstracting your system into types of components, [Types of components](02-implementing-slos.md#ref-idm140087959000768)
  - architecture for example mobile phone game, [A Worked Example](02-implementing-slos.md#ref-ix_SLIarch)-[Moving from SLI Specification to SLI Implementation](02-implementing-slos.md#ref-idm140087958938992)
  - automation of collection of data at Home Depot, [The SLO Culture Project](03-slo-engineering-case-studies.md#ref-idm140087958421232)
  - canary metrics and, [Metrics Should Indicate Problems](16-canarying-releases.md#ref-idm140087953174400)
  - changing SLI implementation, [Improving the Quality of Your SLO](02-implementing-slos.md#ref-idm140087958706288)
  - dashboards showing SLI trends, [Dashboards and Reports](02-implementing-slos.md#ref-idm140087958749520)
  - explaining to customers, [Step 1: SLOs and SLIs Are How You Speak](19-sre-reaching-beyond-your-walls.md#ref-idm140087952347792)
  - for example game service SLOs, [SLIs and SLOs](appendix-a-example-slo-document.md#ref-idm140087951486560)
  - implementation, [What to Measure: Using SLIs](02-implementing-slos.md#ref-idm140087959024224)
  - measurements with, [What to Measure: Using SLIs](02-implementing-slos.md#ref-idm140087959049792)
  - measuring, [Measuring the SLIs](02-implementing-slos.md#ref-ix_SLImeas)-[Using the SLIs to Calculate Starter SLOs](02-implementing-slos.md#ref-idm140087958856640)

    - calculating SLIs over previous week, [Calculating the SLIs](02-implementing-slos.md#ref-idm140087958875936)
  - moving from specification to implementation, [Moving from SLI Specification to SLI Implementation](02-implementing-slos.md#ref-idm140087958935312)

    - API and HTTP server availability and latency, [API and HTTP server availability and latency](02-implementing-slos.md#ref-idm140087958932800)
    - pipeline freshness, coverage, and correctness, [Pipeline freshness, coverage, and correctness](02-implementing-slos.md#ref-idm140087958909520)
  - specifications, [What to Measure: Using SLIs](02-implementing-slos.md#ref-idm140087959033056)
  - using to calculate starter SLOs, [Using the SLIs to Calculate Starter SLOs](02-implementing-slos.md#ref-idm140087958854688)
- service level objectives (SLOs), [Implementing SLOs](02-implementing-slos.md#ref-ix_SLO)-[Conclusion](02-implementing-slos.md#ref-idm140087958581136)

  - adjusting priorities according to, [Adjusting Priorities According to Your SLOs and Error Budget](18-sre-engagement-model.md#ref-idm140087952569136)
  - alerting on, [Alerting on SLOs](05-alerting-on-slos.md#ref-ix_SLOalrt)-[Conclusion](05-alerting-on-slos.md#ref-idm140087957604512)

    - considerations in, [Alerting Considerations](05-alerting-on-slos.md#ref-idm140087957968992)
    - low-traffic services and error budget alerting, [Low-Traffic Services and Error Budget Alerting](05-alerting-on-slos.md#ref-ix_SLOalrtlow)-[Extreme Availability Goals](05-alerting-on-slos.md#ref-idm140087957671392)
    - making sure alerting is scalable, [Alerting at Scale](05-alerting-on-slos.md#ref-idm140087957657552)
    - pager alerts, [Alerting](08-on-call.md#ref-idm140087956477760)
    - services with extreme availability goals, [Extreme Availability Goals](05-alerting-on-slos.md#ref-idm140087957663968)
    - significant events, [Ways to Alert on Significant Events](05-alerting-on-slos.md#ref-ix_SLOalrtsig)-[Low-Traffic Services and Error Budget Alerting](05-alerting-on-slos.md#ref-idm140087957732768)
  - by SRE and development teams for a service, [Setting Ground Rules](18-sre-engagement-model.md#ref-idm140087952628096)
  - continuous improvement of SLO targets, [Continuous Improvement of SLO Targets](02-implementing-slos.md#ref-ix_SLOCI)-[Decision Making Using SLOs and Error Budgets](02-implementing-slos.md#ref-idm140087958693680)

    - improving quality of SLOs, [Improving the Quality of Your SLO](02-implementing-slos.md#ref-idm140087958729200)
  - decision making using SLOs and error budgets, [Decision Making Using SLOs and Error Budgets](02-implementing-slos.md#ref-ix_SLOdec)-[Advanced Topics](02-implementing-slos.md#ref-idm140087958650736)
  - defining and measuring for data processing pipelines, [Define and Measure Service Level Objectives](13-data-processing-pipelines.md#ref-idm140087954580768)

    - data correctness, [Data correctness](13-data-processing-pipelines.md#ref-idm140087954561968)
    - data freshness, [Data freshness](13-data-processing-pipelines.md#ref-idm140087954575568)
    - data isolation/load balancing, [Data isolation/load balancing](13-data-processing-pipelines.md#ref-idm140087954550304)
    - end-to-end measurement, [End-to-end measurement](13-data-processing-pipelines.md#ref-idm140087954555696)
  - defining before general availability phase of service lifecycle, [Phase 3: Limited Availability](18-sre-engagement-model.md#ref-idm140087952751024)
  - design and implementation by your first SRE, [Bootstrapping Your First SRE](20-sre-team-lifecycles.md#ref-idm140087952212944)
  - Evernote case study, [Evernote’s SLO Story](03-slo-engineering-case-studies.md#ref-ix_SLOEv)-[Current State](03-slo-engineering-case-studies.md#ref-idm140087958456000)

    - breaking down SLO wall between customer and cloud provider, [Breaking Down the SLO Wall Between Customer and Cloud Provider](03-slo-engineering-case-studies.md#ref-idm140087958480976)
    - current state of SLOs, [Current State](03-slo-engineering-case-studies.md#ref-idm140087958461936)
    - introduction of SLOs, [Introduction of SLOs: A Journey in Progress](03-slo-engineering-case-studies.md#ref-ix_SLOEvintr)-[Introduction of SLOs: A Journey in Progress](03-slo-engineering-case-studies.md#ref-idm140087958487552)
    - why Evernote adopted SRE model, [Why Did Evernote Adopt the SRE Model?](03-slo-engineering-case-studies.md#ref-idm140087958546672)
  - example document for game service, [Example SLO Document](appendix-a-example-slo-document.md#ref-ix_SLOsex)-[Clarifications and Caveats](appendix-a-example-slo-document.md#ref-idm140087951443408)
  - for Spotify event delivery system operation, [Event Delivery System Operation](13-data-processing-pipelines.md#ref-idm140087954098336)

    - skewness SLO, [Skewness](13-data-processing-pipelines.md#ref-idm140087954077456)
    - timeliness SLO, [Timeliness](13-data-processing-pipelines.md#ref-idm140087954085808)
  - fundamental importance in SRE, [SLO Engineering Case Studies](03-slo-engineering-case-studies.md#ref-idm140087958569584)
  - getting started with, [Getting Started](02-implementing-slos.md#ref-ix_SLOstart)-[Types of components](02-implementing-slos.md#ref-idm140087958986064)

    - measurements using SLIs, [What to Measure: Using SLIs](02-implementing-slos.md#ref-ix_SLOstartmeas)-[Types of components](02-implementing-slos.md#ref-idm140087958987232)
    - reliability targets and error budgets, [Reliability Targets and Error Budgets](02-implementing-slos.md#ref-idm140087959071424)
  - Home Depot case study, [The Home Depot’s SLO Story](03-slo-engineering-case-studies.md#ref-ix_SLOHD)-[Future Aspirations](03-slo-engineering-case-studies.md#ref-idm140087958260032)

    - applying VALET to batch applications, [Applying VALET to Batch Applications](03-slo-engineering-case-studies.md#ref-idm140087958293680)
    - automating VALET data collection, [Automating VALET Data Collection](03-slo-engineering-case-studies.md#ref-idm140087958332448)
    - evangelizing SLOs, [Evangelizing SLOs](03-slo-engineering-case-studies.md#ref-idm140087958344592)
    - first set of SLOs, [Our First Set of SLOs](03-slo-engineering-case-studies.md#ref-ix_SLOHD1st)-[VALET](03-slo-engineering-case-studies.md#ref-idm140087958350656)
    - future aspirations, [Future Aspirations](03-slo-engineering-case-studies.md#ref-idm140087958276784)
    - proliferation of SLOs, [The Proliferation of SLOs](03-slo-engineering-case-studies.md#ref-idm140087958312864)
    - SLO culture project, [The SLO Culture Project](03-slo-engineering-case-studies.md#ref-idm140087958442768)
    - using VALET in testing, [Using VALET in Testing](03-slo-engineering-case-studies.md#ref-idm140087958280752)
  - implementing, worked example, [A Worked Example](02-implementing-slos.md#ref-ix_SLOimpl)-[Dashboards and Reports](02-implementing-slos.md#ref-idm140087958741712)

    - choosing appropriate time window, [Choosing an Appropriate Time Window](02-implementing-slos.md#ref-idm140087958821904)
    - dashboards and reports, [Dashboards and Reports](02-implementing-slos.md#ref-idm140087958760432)
    - documenting SLOs and error budget policy, [Documenting the SLO and Error Budget Policy](02-implementing-slos.md#ref-idm140087958786896)
    - establishing error budget policy, [Establishing an Error Budget Policy](02-implementing-slos.md#ref-idm140087958796336)
    - getting stakeholder agreement, [Getting Stakeholder Agreement](02-implementing-slos.md#ref-idm140087958805648)
    - measuring the SLIs, [Measuring the SLIs](02-implementing-slos.md#ref-ix_SLOimplmeas)-[Using the SLIs to Calculate Starter SLOs](02-implementing-slos.md#ref-idm140087958860768)
    - moving from SLI specification to implementation, [Moving from SLI Specification to SLI Implementation](02-implementing-slos.md#ref-ix_SLOimplSLIsp)
    - using SLIs to calculate starter SLOs, [Using the SLIs to Calculate Starter SLOs](02-implementing-slos.md#ref-idm140087958853040)
  - in SRE with customers, [Step 1: SLOs and SLIs Are How You Speak](19-sre-reaching-beyond-your-walls.md#ref-idm140087952364992)

    - auditing monitoring and building shared dashboards, [Step 2: Audit the Monitoring and Build Shared Dashboards](19-sre-reaching-beyond-your-walls.md#ref-idm140087952343776)
    - measuring and renegotiating, [Step 3: Measure and Renegotiate](19-sre-reaching-beyond-your-walls.md#ref-idm140087952331184)
  - managing by, in SRE, [Manage by Service Level Objectives (SLOs)](01-how-sre-relates-to-devops.md#ref-idm140087959280640)
  - minimizing risk to by canarying releases, [Minimizing Risk to SLOs and the Error Budget](16-canarying-releases.md#ref-idm140087953218896)
  - refining

    - experimenting with relaxing SLOs, [Experimenting with Relaxing Your SLOs](02-implementing-slos.md#ref-idm140087958591440)
    - grading interaction importance, [Grading Interaction Importance](02-implementing-slos.md#ref-idm140087958635072)
    - modeling dependencies, [Modeling Dependencies](02-implementing-slos.md#ref-idm140087958610944)
    - modeling user journeys, [Modeling User Journeys](02-implementing-slos.md#ref-idm140087958645392)
  - tracking performance over time at Evernote, [Tracking our performance over time](08-on-call.md#ref-idm140087956675264)
  - using for SRE practices without SREs, [SRE Practices Without SREs](20-sre-team-lifecycles.md#ref-idm140087952278128)
  - using to reduce toil, [Use SLOs to Reduce Toil](06-eliminating-toil.md#ref-idm140087957449888)
  - why SREs need them, [Why SREs Need SLOs](02-implementing-slos.md#ref-idm140087959102336)
- service lifecycle, SRE engagement during, [The Service Lifecycle](18-sre-engagement-model.md#ref-ix_serlife)-[Phase 7: Unsupported](18-sre-engagement-model.md#ref-idm140087952722656)

  - abandoned phase, [Phase 6: Abandoned](18-sre-engagement-model.md#ref-idm140087952738672)
  - active development phase, [Phase 2: Active Development](18-sre-engagement-model.md#ref-idm140087952761120)
  - architecture and design phase, [Phase 1: Architecture and Design](18-sre-engagement-model.md#ref-idm140087952773984)
  - deprecation phase, [Phase 5: Deprecation](18-sre-engagement-model.md#ref-idm140087952740688)
  - general availability phase, [Phase 4: General Availability](18-sre-engagement-model.md#ref-idm140087952744768)
  - limited availability phase, [Phase 3: Limited Availability](18-sre-engagement-model.md#ref-idm140087952753712)
  - unsupported phase, [Phase 7: Unsupported](18-sre-engagement-model.md#ref-idm140087952726448)
- service reviews (regular), performing, [Performing Regular Service Reviews](18-sre-engagement-model.md#ref-idm140087952592640)
- services

  - multiple, supporting with single SRE team, [Supporting Multiple Services with a Single SRE Team](18-sre-engagement-model.md#ref-idm140087952535408)
  - SRE rollout for, [SRE Rollout](20-sre-team-lifecycles.md#ref-idm140087951954192)
- sharded LogJoiner (AdWords example), [Calculations](12-introducing-non-abstract-large-system-design.md#ref-idm140087954783024)
- sharing postmortems openly, [Share Postmortems Openly](10-postmortem-culture-learning-from-failure.md#ref-idm140087955454000)
- shift length for on-call SREs, [On-Call Flexibility](08-on-call.md#ref-idm140087956393280)
- short term goals (SRE team), [Setting Ground Rules](18-sre-engagement-model.md#ref-idm140087952635376)
- side effects, interleaving with configuration evaluation, [Pitfall 4: Interleaving “Configuration Evaluation” with “Side Effects”](15-configuration-specifics.md#ref-idm140087953681472)
- silos, elimination of, [No More Silos](01-how-sre-relates-to-devops.md#ref-idm140087959344336)
- simplicity, [Simplicity Is End-to-End, and SREs Are Good for That](07-simplicity.md#ref-ix_simpl)-[Conclusion](07-simplicity.md#ref-idm140087956856864)

  - case study, end-to-end API simplicity, [Background](07-simplicity.md#ref-idm140087956976464)
  - case study, project lifecycle complexity, [Case Study 2: Project Lifecycle Complexity](07-simplicity.md#ref-idm140087956959584)
  - escaping in configuration, [Escaping Simplicity](14-configuration-design-and-best-practices.md#ref-idm140087953872928), [Integrating the Configuration Language](15-configuration-specifics.md#ref-idm140087953553120)
  - regaining

    - case study, eliminating pDNS dependency on itself, [Background](07-simplicity.md#ref-idm140087956873616)
    - case study, running hundreds of microservices on shared platform, [Background](07-simplicity.md#ref-idm140087956893568)
    - case study, simplifying Display Ads Spiderweb, [Background](07-simplicity.md#ref-idm140087956917504)
- site reliability engineering (see SRE)
- site reliability engineers (see SREs)
- skewness SLO (Spotify case study), [Skewness](13-data-processing-pipelines.md#ref-idm140087954075472)
- SLAs (see service level agreements)
- SLIs (see service level indicators)
- SLOs (see service level objectives)
- software engineering, [Finding Your First SRE](20-sre-team-lifecycles.md#ref-idm140087952248384)
- software-defined networking (SDN), [Background](06-eliminating-toil.md#ref-idm140087957321728)
- source control, using with configurations, [Source Control](15-configuration-specifics.md#ref-idm140087953476336)
- speed of data retrieval (monitoring system), [Speed](04-monitoring.md#ref-idm140087958226848)
- Spotify case study, [Case Study: Spotify](13-data-processing-pipelines.md#ref-ix_Spotcs)-[Summary](13-data-processing-pipelines.md#ref-idm140087953969808)

  - customer integration and support, [Customer Integration and Support](13-data-processing-pipelines.md#ref-ix_Spotcscus)-[Incident handling](13-data-processing-pipelines.md#ref-idm140087953994640)

    - capacity planning, [Capacity planning](13-data-processing-pipelines.md#ref-idm140087954021424)
    - development process, [Development process](13-data-processing-pipelines.md#ref-idm140087954006912)
    - documentation, [Documentation](13-data-processing-pipelines.md#ref-idm140087954041200)
    - incident handling, [Incident handling](13-data-processing-pipelines.md#ref-idm140087953989088)
    - system monitoring, [System monitoring](13-data-processing-pipelines.md#ref-idm140087954030096)
  - event delivery, [Event Delivery](13-data-processing-pipelines.md#ref-idm140087954147856)
  - event delivery system design and architecture, [Event Delivery System Design and Architecture](13-data-processing-pipelines.md#ref-idm140087954134288)

    - data collection, [Data collection](13-data-processing-pipelines.md#ref-idm140087954124960)
    - data delivery, [Data delivery](13-data-processing-pipelines.md#ref-idm140087954109504)
    - extract, transform, load process, [Extract Transform Load](13-data-processing-pipelines.md#ref-idm140087954117040)
  - event delivery system operation, [Event Delivery System Operation](13-data-processing-pipelines.md#ref-ix_Spotcsevdel)-[Completeness](13-data-processing-pipelines.md#ref-idm140087954070032)
- SRE (site reliability engineering)

  - about, [Background on SRE](01-how-sre-relates-to-devops.md#ref-idm140087959297152)
  - comparing and contrasting with DevOps, [Compare and Contrast](01-how-sre-relates-to-devops.md#ref-idm140087959219712)
  - development by Google and others, [SLO Engineering Case Studies](03-slo-engineering-case-studies.md#ref-idm140087958571568)
  - organizational context and fostering successful adoption, [Organizational Context and Fostering Successful Adoption](01-how-sre-relates-to-devops.md#ref-ix_SREocadopt)-[Strive for Parity of Esteem: Career and Financial](01-how-sre-relates-to-devops.md#ref-idm140087959137808)
  - practices without SREs, [SRE Practices Without SREs](20-sre-team-lifecycles.md#ref-idm140087952279680)
  - principles, [Background on SRE](01-how-sre-relates-to-devops.md#ref-ix_Sreprin)-[Use the Same Tooling, Regardless of Function or Job Title](01-how-sre-relates-to-devops.md#ref-idm140087959226848)

    - managing by SLOs, [Manage by Service Level Objectives (SLOs)](01-how-sre-relates-to-devops.md#ref-idm140087959282064)
    - moving fast by reducing cost of failure, [Move Fast by Reducing the Cost of Failure](01-how-sre-relates-to-devops.md#ref-idm140087959249792)
    - sharing ownership with developers, [Share Ownership with Developers](01-how-sre-relates-to-devops.md#ref-idm140087959242320)
    - using same tooling regardless of job title, [Use the Same Tooling, Regardless of Function or Job Title](01-how-sre-relates-to-devops.md#ref-idm140087959235536)
    - working to minimize toil, [Work to Minimize Toil](01-how-sre-relates-to-devops.md#ref-idm140087959274640)
  - reaching beyond your walls, [SRE: Reaching Beyond Your Walls](19-sre-reaching-beyond-your-walls.md#ref-ix_SREreach)-[Conclusion](19-sre-reaching-beyond-your-walls.md#ref-idm140087952285392)
  - reasons for adoption by Evernote, [Why Did Evernote Adopt the SRE Model?](03-slo-engineering-case-studies.md#ref-idm140087958542944)
  - rollout for services, [SRE Rollout](20-sre-team-lifecycles.md#ref-idm140087951955456)
- SRE engagement model, [SRE Engagement Model](18-sre-engagement-model.md#ref-ix_SREeng)-[Conclusion](18-sre-engagement-model.md#ref-idm140087952434688)

  - ending the relationship, [Ending the Relationship](18-sre-engagement-model.md#ref-ix_SREengend)-[Decommission](18-sre-engagement-model.md#ref-idm140087952441280)
  - scaling SRE to larger environments, [Scaling SRE to Larger Environments](18-sre-engagement-model.md#ref-ix_SREengscale)-[Running Cohesive Distributed SRE Teams](18-sre-engagement-model.md#ref-idm140087952497280)
  - service lifecycle, [The Service Lifecycle](18-sre-engagement-model.md#ref-ix_SREengserlf)-[Phase 7: Unsupported](18-sre-engagement-model.md#ref-idm140087952723840)
  - setting up relationship with development team, [Setting Up the Relationship](18-sre-engagement-model.md#ref-ix_SREengrel)-[Planning and Executing](18-sre-engagement-model.md#ref-idm140087952604320)
  - sustaining an effective ongoing relationship, [Sustaining an Effective Ongoing Relationship](18-sre-engagement-model.md#ref-ix_SREengrelsus)-[Understand differences in communication](18-sre-engagement-model.md#ref-idm140087952545904)
- SRE teams

  - adjusting structures to changing circumstances, [Adapting SRE Team Structures to Changing Circumstances](18-sre-engagement-model.md#ref-idm140087952512592)
  - cohesive distributed SRE teams, running, [Running Cohesive Distributed SRE Teams](18-sre-engagement-model.md#ref-idm140087952511472)
  - forming new team at Google, [Initial scenario](08-on-call.md#ref-ix_SREteam)-[Afterword](08-on-call.md#ref-idm140087956726928)

    - afterword, [Afterword](08-on-call.md#ref-idm140087956722048)
    - initial scenario, [Initial scenario](08-on-call.md#ref-idm140087956776256)
    - maintaining playbooks, [Training roadmap](08-on-call.md#ref-idm140087956732176)
    - training, [Training roadmap](08-on-call.md#ref-idm140087956764256)
  - lifecycles, [SRE Team Lifecycles](20-sre-team-lifecycles.md#ref-ix_SREteamlife)-[Conclusion](20-sre-team-lifecycles.md#ref-idm140087951788432)

    - making more SRE teams, [Making More SRE Teams](20-sre-team-lifecycles.md#ref-ix_SREteamlifemore)-[Leadership: Joint ownership of a service](20-sre-team-lifecycles.md#ref-idm140087951868448)
    - starting an SRE role, [Finding Your First SRE](20-sre-team-lifecycles.md#ref-ix_SREteamlifestart)-[Distributed SREs](20-sre-team-lifecycles.md#ref-idm140087952195056)
    - suggested practices for running many teams, [Suggested Practices for Running Many Teams](20-sre-team-lifecycles.md#ref-ix_SREteamlifemany)-[SRE Funding and Hiring](20-sre-team-lifecycles.md#ref-idm140087951795616)
    - your first SRE team, [Your First SRE Team](20-sre-team-lifecycles.md#ref-ix_SREteamlifefirst)-[Self-regulating workload](20-sre-team-lifecycles.md#ref-idm140087951990528)
  - on-call engineers in survive the week culture, [Scenario: A culture of “survive the week”](08-on-call.md#ref-ix_SREteamonc)-[Proposal two: Improve team relations](08-on-call.md#ref-idm140087956298464)
  - single team supporting multiple services, [Supporting Multiple Services with a Single SRE Team](18-sre-engagement-model.md#ref-idm140087952533936)
  - structuring multiple SRE team environment, [Structuring a Multiple SRE Team Environment](18-sre-engagement-model.md#ref-idm140087952523888)
  - work overload when half a team leaves, case study, [Background](17-identifying-and-recovering-from-overload.md#ref-ix_SREteamovr)-[Lessons Learned](17-identifying-and-recovering-from-overload.md#ref-idm140087952972080)
- SREs (site reliability engineers)

  - being on-call (see on-call)
  - exchange program at Google, [SRE Exchange](20-sre-team-lifecycles.md#ref-idm140087951852384)
  - funding and hiring, [SRE Funding and Hiring](20-sre-team-lifecycles.md#ref-idm140087951799984)
  - mobility for, [SRE Mobility](20-sre-team-lifecycles.md#ref-idm140087951838864)
  - starting an SRE role, [Finding Your First SRE](20-sre-team-lifecycles.md#ref-ix_SREsstart)-[Distributed SREs](20-sre-team-lifecycles.md#ref-idm140087952191840)

    - bootstrapping your first SRE, [Bootstrapping Your First SRE](20-sre-team-lifecycles.md#ref-idm140087952215552)
    - distributed SREs, [Distributed SREs](20-sre-team-lifecycles.md#ref-idm140087952194304)
    - finding your first SRE, [Finding Your First SRE](20-sre-team-lifecycles.md#ref-idm140087952254976)
    - placing your first SRE, [Placing Your First SRE](20-sre-team-lifecycles.md#ref-idm140087952235200)
  - training for, [Training](20-sre-team-lifecycles.md#ref-idm140087951851296)
  - why they need SLOs, [Why SREs Need SLOs](02-implementing-slos.md#ref-idm140087959101984)
  - work overload (see overload, identifying and recovering from)
- staging, [New bugs](08-on-call.md#ref-idm140087956570528)
- stakeholders, getting agreement from on SLOs, [Getting Stakeholder Agreement](02-implementing-slos.md#ref-idm140087958811984)
- stateful systems

  - traffic teeing in, [Traffic Teeing](16-canarying-releases.md#ref-idm140087953088032)
  - using autoscaling with, [Working with Stateful Systems](11-managing-load.md#ref-idm140087955100576)
- statsd metric aggregation daemon, [Prefer Loose Coupling](04-monitoring.md#ref-idm140087958083248)
- storage systems, [Types of components](02-implementing-slos.md#ref-idm140087958988464)

  - alternatives to filer-based home directories, [What We Decided to Do](06-eliminating-toil.md#ref-idm140087957135424)
- storming (first SRE team), [Storming](20-sre-team-lifecycles.md#ref-idm140087952151264)
- stressors (psychological), identifying and alleviating, [Identify and alleviate psychosocial stressors](17-identifying-and-recovering-from-overload.md#ref-idm140087952829680)
- string interpolation, [Pitfall 1: Failing to Recognize Configuration as a Programming Language Problem](15-configuration-specifics.md#ref-idm140087953701504)
- sunk cost fallacy, [Problem Statement](17-identifying-and-recovering-from-overload.md#ref-idm140087952998336)
- superfluous (undesirable) language in postmortems, [Animated language](10-postmortem-culture-learning-from-failure.md#ref-idm140087955798144)
- support for services, deciding on, [When Can Substitute for Whether](01-how-sre-relates-to-devops.md#ref-idm140087959152032)
- survive the week culture, [Scenario: A culture of “survive the week”](08-on-call.md#ref-ix_surv)-[Proposal two: Improve team relations](08-on-call.md#ref-idm140087956292640)

  - empowering ops engineers in SRE, [Proposal one: Empower your ops engineers](08-on-call.md#ref-idm140087956309936)
  - improving team relations, [Proposal two: Improve team relations](08-on-call.md#ref-idm140087956304064)
- swaps (short-term) in on-call scheduling, [Plan for short-term swaps](08-on-call.md#ref-idm140087956364224)
- symptoms of overload, [Recognizing the Symptoms of Overload](17-identifying-and-recovering-from-overload.md#ref-idm140087952864848)
- system architecture, covering in interviews with SREs, [Finding Your First SRE](20-sre-team-lifecycles.md#ref-idm140087952240448)
- system diagrams for data processing pipeline, [System diagrams](13-data-processing-pipelines.md#ref-idm140087954513024)
- systemic fixes for pager alerts, [Rigor of follow-up](08-on-call.md#ref-idm140087956450688)
- systems

  - complexity of, measures for, [Measuring Complexity](07-simplicity.md#ref-idm140087957001776)
  - keeping architectural drawings of, [Simplicity Is End-to-End, and SREs Are Good for That](07-simplicity.md#ref-idm140087956980864)
  - maturity levels, [Getting Started](02-implementing-slos.md#ref-idm140087959088560)
-->

- 卫星， [案例研究](10-postmortem-culture-learning-from-failure.md#ref-idm140087955924544)
- 缩放， [自动扩缩容](11-managing-load.md#ref-idm140087955122416)

  - （另见自动扩缩容）
  - AdWords NALSD 示例的计算， [计算能力](12-introducing-non-abstract-large-system-design.md#ref-idm140087954898048)
  - AdWords 中的 LogJoiner、QueryStore、ClickMap 和 QueryMap 的计算， [计算能力](12-introducing-non-abstract-large-system-design.md#ref-idm140087954825392)
  - 在服务生命周期的有限可用性阶段， [阶段三：有限开放](18-sre-engagement-model.md#ref-idm140087952749136)
  - SRE 到更大的环境， [在更大的环境中推广 SRE](18-sre-engagement-model.md#ref-ix_scaleSRE)-[保持分布式 SRE 团队的凝聚力](18-sre-engagement-model.md#ref-idm140087952507072)
  - 数据处理流水线的可扩展性 [流水线成熟度矩阵](13-data-processing-pipelines.md#ref-idm140087954288912)
  - 韦兹案例研究， [背景](21-organizational-change-management-in-sre.md#ref-ix_scaleWaze)-[经验教训](21-organizational-change-management-in-sre.md#ref-idm140087951637936)
- 调度值班工程师， [灵活安排值班](08-on-call.md#ref-ix_schedonc)-[兼顾兼职工作安排](08-on-call.md#ref-idm140087956333680)

  - 场景，个人情况的变化， [情景：个人情况发生变化](08-on-call.md#ref-ix_schedoncscen)-[兼顾兼职工作安排](08-on-call.md#ref-idm140087956332240)

    - 自动呼叫调度， [自动排班](08-on-call.md#ref-idm140087956373328)
    - 计划长期休息， [为长期休假做好准备](08-on-call.md#ref-idm140087956357888)
    - 规划兼职工作时间表， [兼顾兼职工作安排](08-on-call.md#ref-idm140087956348976)
    - 计划短期互换， [为临时换班做好准备](08-on-call.md#ref-idm140087956362928)
- 脚本语言，通用，用于配置系统， [陷阱五：直接使用 Python、Ruby、Lua 等通用脚本语言](15-configuration-specifics.md#ref-idm140087953672480)
- 数据处理流水线的安全策略，坚持， [遵守访问控制和安全策略](13-data-processing-pipelines.md#ref-idm140087954411248)
- 自我修复， [新增缺陷](08-on-call.md#ref-idm140087956547200)
- 自我调节工作量（SRE 团队）， [自主调节工作负荷](20-sre-team-lifecycles.md#ref-idm140087952013360)
- 用户自助服务方式， [提供自助服务](06-eliminating-toil.md#ref-idm140087957436432), [构建自助服务接口](06-eliminating-toil.md#ref-idm140087957047760)
- 语义验证（配置）， [语义验证](14-configuration-design-and-best-practices.md#ref-idm140087953821888)
- 服务复杂性和组建更多的 SRE 团队， [从哪里拆分](20-sre-team-lifecycles.md#ref-idm140087951971504)

  - 团队分裂的陷阱， [常见陷阱](20-sre-team-lifecycles.md#ref-idm140087951963120)
  - 在哪里拆分工作， [从哪里拆分](20-sre-team-lifecycles.md#ref-idm140087951970640)
- 服务等级协议（SLA）

  - 和数据处理流水线中的依赖失败， [为依赖项故障做好准备](13-data-processing-pipelines.md#ref-idm140087954529264)
  - Google 和 Evernote， [打破客户与云服务商之间的 SLO 壁垒](03-slo-engineering-case-studies.md#ref-idm140087958491520)
- 服务水平指示器（SLI）， [实施 SLO](02-implementing-slos.md#ref-idm140087959104960)

  - 将系统抽象为组件类型， [组件类型](02-implementing-slos.md#ref-idm140087959000768)
  - 例如手机游戏的架构， [完整示例](02-implementing-slos.md#ref-ix_SLIarch)-[从定义 SLI 到实现 SLI](02-implementing-slos.md#ref-idm140087958938992)
  - 在家得宝收集数据的自动化， [SLO 文化项目](03-slo-engineering-case-studies.md#ref-idm140087958421232)
  - 金丝雀指标和 [指标应能揭示问题](16-canarying-releases.md#ref-idm140087953174400)
  - 改变 SLI 实现， [提高 SLO 的质量](02-implementing-slos.md#ref-idm140087958706288)
  - 显示 SLI 趋势的仪表盘， [仪表盘与报告](02-implementing-slos.md#ref-idm140087958749520)
  - 向客户解释， [第一步：用 SLO 和 SLI 沟通](19-sre-reaching-beyond-your-walls.md#ref-idm140087952347792)
  - 例如游戏服务 SLO， [SLI 与 SLO](appendix-a-example-slo-document.md#ref-idm140087951486560)
  - 执行， [用 SLI 确定度量对象](02-implementing-slos.md#ref-idm140087959024224)
  - 测量与 [用 SLI 确定度量对象](02-implementing-slos.md#ref-idm140087959049792)
  - 测量, [度量 SLI](02-implementing-slos.md#ref-ix_SLImeas)-[根据 SLI 设定初始 SLO](02-implementing-slos.md#ref-idm140087958856640)

    - 计算前一周的 SLI， [计算 SLI](02-implementing-slos.md#ref-idm140087958875936)
  - 从规范到实现， [从定义 SLI 到实现 SLI](02-implementing-slos.md#ref-idm140087958935312)

    - API 和 HTTP 服务器的可用性和延迟， [API 和 HTTP 服务器的可用性与延迟](02-implementing-slos.md#ref-idm140087958932800)
    - 流水线新鲜度、覆盖率和正确性， [数据流水线的新鲜度、覆盖率和正确性](02-implementing-slos.md#ref-idm140087958909520)
  - 规格、 [用 SLI 确定度量对象](02-implementing-slos.md#ref-idm140087959033056)
  - 用于计算起动器 SLO， [根据 SLI 设定初始 SLO](02-implementing-slos.md#ref-idm140087958854688)
- 服务等级目标（SLO）, [实施 SLO](02-implementing-slos.md#ref-ix_SLO)-[结语](02-implementing-slos.md#ref-idm140087958581136)

  - 按优先级调整， [根据 SLO 和错误预算调整优先级](18-sre-engagement-model.md#ref-idm140087952569136)
  - 告警， [SLO 上的告警](05-alerting-on-slos.md#ref-ix_SLOalrt)-[结语](05-alerting-on-slos.md#ref-idm140087957604512)

    - 考虑在内， [设计告警时的考量](05-alerting-on-slos.md#ref-idm140087957968992)
    - 低流量服务和错误预算告警， [低流量服务与错误预算告警](05-alerting-on-slos.md#ref-ix_SLOalrtlow)-[极高的可用性目标](05-alerting-on-slos.md#ref-idm140087957671392)
    - 确保告警是可扩展的， [大规模告警管理](05-alerting-on-slos.md#ref-idm140087957657552)
    - 值班告警， [告警](08-on-call.md#ref-idm140087956477760)
    - 具有极端可用性目标的服务， [极高的可用性目标](05-alerting-on-slos.md#ref-idm140087957663968)
    - 重大事件， [如何针对重大事件发出告警](05-alerting-on-slos.md#ref-ix_SLOalrtsig)-[低流量服务与错误预算告警](05-alerting-on-slos.md#ref-idm140087957732768)
  - 由 SRE 和开发团队提供服务， [制定基本规则](18-sre-engagement-model.md#ref-idm140087952628096)
  - SLO 目标的持续改进， [持续改进 SLO](02-implementing-slos.md#ref-ix_SLOCI)-[利用 SLO 和错误预算做决策](02-implementing-slos.md#ref-idm140087958693680)

    - 提高 SLO 质量， [提高 SLO 的质量](02-implementing-slos.md#ref-idm140087958729200)
  - 使用 SLO 和错误预算进行决策， [利用 SLO 和错误预算做决策](02-implementing-slos.md#ref-ix_SLOdec)-[进阶主题](02-implementing-slos.md#ref-idm140087958650736)
  - 定义和测量数据处理流水线， [定义并度量服务等级目标](13-data-processing-pipelines.md#ref-idm140087954580768)

    - 数据正确性， [数据正确性](13-data-processing-pipelines.md#ref-idm140087954561968)
    - 数据新鲜度， [数据新鲜度](13-data-processing-pipelines.md#ref-idm140087954575568)
    - 数据隔离/负载均衡， [数据隔离与负载均衡](13-data-processing-pipelines.md#ref-idm140087954550304)
    - 端到端测量， [端到端度量](13-data-processing-pipelines.md#ref-idm140087954555696)
  - 在服务生命周期的一般可用性阶段之前定义， [阶段三：有限开放](18-sre-engagement-model.md#ref-idm140087952751024)
  - 通过你的第一个 SRE 设计和实施， [帮助第一位 SRE 工程师起步](20-sre-team-lifecycles.md#ref-idm140087952212944)
  - Evernote 案例研究， [Evernote 的 SLO 实践](03-slo-engineering-case-studies.md#ref-ix_SLOEv)-[现状](03-slo-engineering-case-studies.md#ref-idm140087958456000)

    - 打破客户和云提供商之间的 SLO 墙， [打破客户与云服务商之间的 SLO 壁垒](03-slo-engineering-case-studies.md#ref-idm140087958480976)
    - SLO 的当前状态， [现状](03-slo-engineering-case-studies.md#ref-idm140087958461936)
    - SLO 的介绍， [引入 SLO 的历程](03-slo-engineering-case-studies.md#ref-ix_SLOEvintr)-[引入 SLO 的历程](03-slo-engineering-case-studies.md#ref-idm140087958487552)
    - 为什么 Evernote 采用 SRE 模型， [Evernote 为什么采用 SRE 模式？](03-slo-engineering-case-studies.md#ref-idm140087958546672)
  - 游戏服务示例文档， [示例 SLO 文档](appendix-a-example-slo-document.md#ref-ix_SLOsex)-[补充说明与注意事项](appendix-a-example-slo-document.md#ref-idm140087951443408)
  - 对于 Spotify 事件交付系统操作， [事件投递系统的运维](13-data-processing-pipelines.md#ref-idm140087954098336)

    - 偏斜 SLO， [数据倾斜](13-data-processing-pipelines.md#ref-idm140087954077456)
    - 及时性 SLO， [时效性](13-data-processing-pipelines.md#ref-idm140087954085808)
  - SRE 中的根本重要性， [SLO 工程案例研究](03-slo-engineering-case-studies.md#ref-idm140087958569584)
  - 入门， [如何起步](02-implementing-slos.md#ref-ix_SLOstart)-[组件类型](02-implementing-slos.md#ref-idm140087958986064)

    - 使用 SLI 进行测量 [用 SLI 确定度量对象](02-implementing-slos.md#ref-ix_SLOstartmeas)-[组件类型](02-implementing-slos.md#ref-idm140087958987232)
    - 可靠性目标和错误预算， [可靠性目标与错误预算](02-implementing-slos.md#ref-idm140087959071424)
  - 家得宝案例研究， [家得宝的 SLO 实践](03-slo-engineering-case-studies.md#ref-ix_SLOHD)-[未来展望](03-slo-engineering-case-studies.md#ref-idm140087958260032)

    - 将代客应用到批次应用中， [在批处理应用中使用 VALET](03-slo-engineering-case-studies.md#ref-idm140087958293680)
    - 自动化代客数据收集， [自动采集 VALET 数据](03-slo-engineering-case-studies.md#ref-idm140087958332448)
    - 传福音， [推广 SLO](03-slo-engineering-case-studies.md#ref-idm140087958344592)
    - 第一套 SLO， [第一组 SLO](03-slo-engineering-case-studies.md#ref-ix_SLOHD1st)-[VALET](03-slo-engineering-case-studies.md#ref-idm140087958350656)
    - 未来的愿望， [未来展望](03-slo-engineering-case-studies.md#ref-idm140087958276784)
    - SLO 的扩散， [SLO 的普及](03-slo-engineering-case-studies.md#ref-idm140087958312864)
    - SLO 文化项目， [SLO 文化项目](03-slo-engineering-case-studies.md#ref-idm140087958442768)
    - 在测试中使用代客， [在测试中使用 VALET](03-slo-engineering-case-studies.md#ref-idm140087958280752)
  - 实施，工作示例， [完整示例](02-implementing-slos.md#ref-ix_SLOimpl)-[仪表盘与报告](02-implementing-slos.md#ref-idm140087958741712)

    - 选择合适的时间窗口， [选择合适的时间窗口](02-implementing-slos.md#ref-idm140087958821904)
    - 仪表盘和报告， [仪表盘与报告](02-implementing-slos.md#ref-idm140087958760432)
    - 记录 SLO 和错误预算策略， [记录 SLO 和错误预算策略](02-implementing-slos.md#ref-idm140087958786896)
    - 制定错误预算策略， [制定错误预算策略](02-implementing-slos.md#ref-idm140087958796336)
    - 获得利益相关方协议， [与利益相关方达成共识](02-implementing-slos.md#ref-idm140087958805648)
    - 测量 SLI， [度量 SLI](02-implementing-slos.md#ref-ix_SLOimplmeas)-[根据 SLI 设定初始 SLO](02-implementing-slos.md#ref-idm140087958860768)
    - 从 SLI 规范转移到实现， [从定义 SLI 到实现 SLI](02-implementing-slos.md#ref-ix_SLOimplSLIsp)
    - 使用 SLI 计算起动 SLO， [根据 SLI 设定初始 SLO](02-implementing-slos.md#ref-idm140087958853040)
  - 在与客户的 SRE 中， [第一步：用 SLO 和 SLI 沟通](19-sre-reaching-beyond-your-walls.md#ref-idm140087952364992)

    - 审核监控和构建共享仪表盘， [第二步：审查监控体系，建立共享仪表盘](19-sre-reaching-beyond-your-walls.md#ref-idm140087952343776)
    - 测量和重新谈判， [第三步：度量并重新协商](19-sre-reaching-beyond-your-walls.md#ref-idm140087952331184)
  - 在 SRE 中管理 [用服务等级目标（SLO）管理服务](01-how-sre-relates-to-devops.md#ref-idm140087959280640)
  - 最大限度地减少金丝雀部署版本的风险， [尽量降低违反 SLO 和耗尽错误预算的风险](16-canarying-releases.md#ref-idm140087953218896)
  - 精制

    - 尝试放松的 SLO， [尝试放宽 SLO](02-implementing-slos.md#ref-idm140087958591440)
    - 分级交互重要性， [按重要性划分交互等级](02-implementing-slos.md#ref-idm140087958635072)
    - 建模依赖， [依赖关系建模](02-implementing-slos.md#ref-idm140087958610944)
    - 模拟用户路径， [用户路径建模](02-implementing-slos.md#ref-idm140087958645392)
  - 跟踪 Evernote 随时间推移的性能， [持续跟踪表现](08-on-call.md#ref-idm140087956675264)
  - 在没有 SRE 的情况下用于 SRE 实践， [没有专职 SRE 工程师时如何实践 SRE](20-sre-team-lifecycles.md#ref-idm140087952278128)
  - 用于减少琐碎事务， [借助 SLO 减少琐碎事务](06-eliminating-toil.md#ref-idm140087957449888)
  - 为什么需要它们， [SRE 为什么需要 SLO](02-implementing-slos.md#ref-idm140087959102336)
- 服务生命周期，SRE 参与期间， [服务生命周期](18-sre-engagement-model.md#ref-ix_serlife)-[阶段七：停止支持](18-sre-engagement-model.md#ref-idm140087952722656)

  - 废弃阶段， [阶段六：停止维护](18-sre-engagement-model.md#ref-idm140087952738672)
  - 积极的开发阶段， [阶段二：积极开发](18-sre-engagement-model.md#ref-idm140087952761120)
  - 建筑和设计阶段， [阶段一：架构与设计](18-sre-engagement-model.md#ref-idm140087952773984)
  - 弃用阶段， [阶段五：弃用](18-sre-engagement-model.md#ref-idm140087952740688)
  - 一般可用性阶段， [阶段四：全面开放](18-sre-engagement-model.md#ref-idm140087952744768)
  - 有限的可用性阶段， [阶段三：有限开放](18-sre-engagement-model.md#ref-idm140087952753712)
  - 不支持的阶段， [阶段七：停止支持](18-sre-engagement-model.md#ref-idm140087952726448)
- 服务审查（常规），执行， [定期开展服务评审](18-sre-engagement-model.md#ref-idm140087952592640)
- 服务

  - 多个，支持单个 SRE 团队， [由一个 SRE 团队支持多项服务](18-sre-engagement-model.md#ref-idm140087952535408)
  - SRE 发布， [推广 SRE](20-sre-team-lifecycles.md#ref-idm140087951954192)
- Sharded Logjoiner（AdWords 示例）， [计算能力](12-introducing-non-abstract-large-system-design.md#ref-idm140087954783024)
- 公开分享事后复盘， [公开分享复盘报告](10-postmortem-culture-learning-from-failure.md#ref-idm140087955454000)
- 值班 SRE 的移位长度， [灵活安排值班](08-on-call.md#ref-idm140087956393280)
- 短期目标（SRE 团队）， [制定基本规则](18-sre-engagement-model.md#ref-idm140087952635376)
- 副作用，与配置求值交错， [陷阱四：把配置求值与副作用混在一起](15-configuration-specifics.md#ref-idm140087953681472)
- 孤岛，消除， [打破部门壁垒](01-how-sre-relates-to-devops.md#ref-idm140087959344336)
- 简单， [简洁性贯穿端到端，正是 SRE 的长处](07-simplicity.md#ref-ix_simpl)-[结语](07-simplicity.md#ref-idm140087956856864)

  - 案例研究，端到端 API 简单性， [背景](07-simplicity.md#ref-idm140087956976464)
  - 案例研究，项目生命周期复杂性， [案例二：项目生命周期的复杂性](07-simplicity.md#ref-idm140087956959584)
  - 在配置中逃脱， [突破简单配置的限制](14-configuration-design-and-best-practices.md#ref-idm140087953872928), [集成配置语言](15-configuration-specifics.md#ref-idm140087953553120)
  - 重新获得

    - 案例研究，消除对自身的 PDNS 依赖， [背景](07-simplicity.md#ref-idm140087956873616)
    - 案例研究，在共享平台上运行数百个微服务， [背景](07-simplicity.md#ref-idm140087956893568)
    - 案例研究，简化展示广告蜘蛛网， [背景](07-simplicity.md#ref-idm140087956917504)
- SRE（见 SRE）
- SRE 工程师（见 SRE）
- 数据倾斜 SLO（Spotify 案例研究）， [数据倾斜](13-data-processing-pipelines.md#ref-idm140087954075472)
- SLA（见服务等级协议）
- SLI（见服务等级指标）
- SLO（参见服务等级目标）
- 软件工程， [物色第一位 SRE 工程师](20-sre-team-lifecycles.md#ref-idm140087952248384)
- 软件定义网络（SDN）， [背景](06-eliminating-toil.md#ref-idm140087957321728)
- 源代码控制，使用与配置， [源码管理](15-configuration-specifics.md#ref-idm140087953476336)
- 数据检索速度（监控系统） [速度](04-monitoring.md#ref-idm140087958226848)
- Spotify 案例研究， [案例研究：Spotify](13-data-processing-pipelines.md#ref-ix_Spotcs)-[小结](13-data-processing-pipelines.md#ref-idm140087953969808)

  - 客户集成和支持， [客户接入与支持](13-data-processing-pipelines.md#ref-ix_Spotcscus)-[事件处理](13-data-processing-pipelines.md#ref-idm140087953994640)

    - 容量规划， [容量规划](13-data-processing-pipelines.md#ref-idm140087954021424)
    - 开发过程， [开发流程](13-data-processing-pipelines.md#ref-idm140087954006912)
    - 文档， [文档](13-data-processing-pipelines.md#ref-idm140087954041200)
    - 事件处理， [事件处理](13-data-processing-pipelines.md#ref-idm140087953989088)
    - 系统监控， [系统监控](13-data-processing-pipelines.md#ref-idm140087954030096)
  - 活动交付， [事件投递](13-data-processing-pipelines.md#ref-idm140087954147856)
  - 事件传递系统设计和架构， [事件投递系统的设计与架构](13-data-processing-pipelines.md#ref-idm140087954134288)

    - 数据采集， [数据采集](13-data-processing-pipelines.md#ref-idm140087954124960)
    - 数据交付， [数据投递](13-data-processing-pipelines.md#ref-idm140087954109504)
    - 提取、转换、加载过程、 [抽取、转换和加载](13-data-processing-pipelines.md#ref-idm140087954117040)
  - 事件传递系统操作， [事件投递系统的运维](13-data-processing-pipelines.md#ref-ix_Spotcsevdel)-[完整性](13-data-processing-pipelines.md#ref-idm140087954070032)
- SRE (SRE)

  - 关于， [SRE 的背景](01-how-sre-relates-to-devops.md#ref-idm140087959297152)
  - 与 DevOps 进行比较和对比， [异同对比](01-how-sre-relates-to-devops.md#ref-idm140087959219712)
  - 由 Google 和其他人开发， [SLO 工程案例研究](03-slo-engineering-case-studies.md#ref-idm140087958571568)
  - 组织环境和促进成功采用， [结合组织实际推动落地](01-how-sre-relates-to-devops.md#ref-ix_SREocadopt)-[让不同岗位在职业发展和薪酬上得到同等重视](01-how-sre-relates-to-devops.md#ref-idm140087959137808)
  - 没有 SRE 的实践， [没有专职 SRE 工程师时如何实践 SRE](20-sre-team-lifecycles.md#ref-idm140087952279680)
  - 原则， [SRE 的背景](01-how-sre-relates-to-devops.md#ref-ix_Sreprin)-[不同职能和岗位使用同一套工具](01-how-sre-relates-to-devops.md#ref-idm140087959226848)

    - 由 SLO 管理， [用服务等级目标（SLO）管理服务](01-how-sre-relates-to-devops.md#ref-idm140087959282064)
    - 通过降低故障成本快速移动， [降低失败成本，加快迭代](01-how-sre-relates-to-devops.md#ref-idm140087959249792)
    - 与开发者共享所有权， [与开发人员共同承担责任](01-how-sre-relates-to-devops.md#ref-idm140087959242320)
    - 无论职称如何使用相同的工具， [不同职能和岗位使用同一套工具](01-how-sre-relates-to-devops.md#ref-idm140087959235536)
    - 努力尽量减少琐碎事务， [尽量减少琐碎事务](01-how-sre-relates-to-devops.md#ref-idm140087959274640)
  - 超越你的墙壁， [SRE：超越你的墙壁](19-sre-reaching-beyond-your-walls.md#ref-ix_SREreach)-[结语](19-sre-reaching-beyond-your-walls.md#ref-idm140087952285392)
  - Evernote 采用的原因， [Evernote 为什么采用 SRE 模式？](03-slo-engineering-case-studies.md#ref-idm140087958542944)
  - 服务的发布， [推广 SRE](20-sre-team-lifecycles.md#ref-idm140087951955456)
- SRE 参与模式， [SRE 参与模型](18-sre-engagement-model.md#ref-ix_SREeng)-[结语](18-sre-engagement-model.md#ref-idm140087952434688)

  - 结束关系， [结束协作关系](18-sre-engagement-model.md#ref-ix_SREengend)-[下线](18-sre-engagement-model.md#ref-idm140087952441280)
  - 将 SRE 扩展到更大的环境， [在更大的环境中推广 SRE](18-sre-engagement-model.md#ref-ix_SREengscale)-[保持分布式 SRE 团队的凝聚力](18-sre-engagement-model.md#ref-idm140087952497280)
  - 服务生命周期， [服务生命周期](18-sre-engagement-model.md#ref-ix_SREengserlf)-[阶段七：停止支持](18-sre-engagement-model.md#ref-idm140087952723840)
  - 与开发团队建立关系， [建立协作关系](18-sre-engagement-model.md#ref-ix_SREengrel)-[规划与执行](18-sre-engagement-model.md#ref-idm140087952604320)
  - 维持有效的持续关系， [维持有效的长期协作](18-sre-engagement-model.md#ref-ix_SREengrelsus)-[理解沟通方式的差异](18-sre-engagement-model.md#ref-idm140087952545904)
- SRE 团队

  - 调整结构以适应不断变化的环境， [根据情况调整 SRE 团队结构](18-sre-engagement-model.md#ref-idm140087952512592)
  - 有凝聚力的分布式 SRE 团队，运行， [保持分布式 SRE 团队的凝聚力](18-sre-engagement-model.md#ref-idm140087952511472)
  - 在 Google 组建新团队， [初始情况](08-on-call.md#ref-ix_SREteam)-[后记](08-on-call.md#ref-idm140087956726928)

    - 事后， [后记](08-on-call.md#ref-idm140087956722048)
    - 初期场景， [初始情况](08-on-call.md#ref-idm140087956776256)
    - 维护剧本， [培训计划](08-on-call.md#ref-idm140087956732176)
    - 培训， [培训计划](08-on-call.md#ref-idm140087956764256)
  - 生命周期， [SRE 团队生命周期](20-sre-team-lifecycles.md#ref-ix_SREteamlife)-[结语](20-sre-team-lifecycles.md#ref-idm140087951788432)

    - 组建更多 SRE 团队， [组建更多 SRE 团队](20-sre-team-lifecycles.md#ref-ix_SREteamlifemore)-[领导职责：共同负责一项服务](20-sre-team-lifecycles.md#ref-idm140087951868448)
    - 开始一个 SRE 角色， [物色第一位 SRE 工程师](20-sre-team-lifecycles.md#ref-ix_SREteamlifestart)-[分散在不同团队中的 SRE 工程师](20-sre-team-lifecycles.md#ref-idm140087952195056)
    - 为许多团队提供建议的做法， [管理多个团队的实践建议](20-sre-team-lifecycles.md#ref-ix_SREteamlifemany)-[SRE 经费与招聘](20-sre-team-lifecycles.md#ref-idm140087951795616)
    - 你的第一个 SRE 团队， [第一个 SRE 团队](20-sre-team-lifecycles.md#ref-ix_SREteamlifefirst)-[自主调节工作负荷](20-sre-team-lifecycles.md#ref-idm140087951990528)
  - 值班工程师在一周文化中生存， [情景：“熬过这一周”的文化](08-on-call.md#ref-ix_SREteamonc)-[建议二：改善团队关系](08-on-call.md#ref-idm140087956298464)
  - 支持多种服务的单一团队， [由一个 SRE 团队支持多项服务](18-sre-engagement-model.md#ref-idm140087952533936)
  - 构建多个 SRE 团队环境， [组织多个 SRE 团队](18-sre-engagement-model.md#ref-idm140087952523888)
  - 半个团队离开时工作超负荷，案例研究， [背景](17-identifying-and-recovering-from-overload.md#ref-ix_SREteamovr)-[经验教训](17-identifying-and-recovering-from-overload.md#ref-idm140087952972080)
- SRE（SRE 工程师）

  - 正在呼叫（见值班）
  - Google 的交换计划， [SRE 交流计划](20-sre-team-lifecycles.md#ref-idm140087951852384)
  - 融资和招聘， [SRE 经费与招聘](20-sre-team-lifecycles.md#ref-idm140087951799984)
  - 移动性， [SRE 工程师内部流动](20-sre-team-lifecycles.md#ref-idm140087951838864)
  - 开始一个 SRE 角色， [物色第一位 SRE 工程师](20-sre-team-lifecycles.md#ref-ix_SREsstart)-[分散在不同团队中的 SRE 工程师](20-sre-team-lifecycles.md#ref-idm140087952191840)

    - 引导你的第一个 SRE， [帮助第一位 SRE 工程师起步](20-sre-team-lifecycles.md#ref-idm140087952215552)
    - 分布式 SRE， [分散在不同团队中的 SRE 工程师](20-sre-team-lifecycles.md#ref-idm140087952194304)
    - 找到你的第一个 SRE， [物色第一位 SRE 工程师](20-sre-team-lifecycles.md#ref-idm140087952254976)
    - 放置你的第一个 SRE， [确定第一位 SRE 工程师的归属](20-sre-team-lifecycles.md#ref-idm140087952235200)
  - 训练， [培训](20-sre-team-lifecycles.md#ref-idm140087951851296)
  - 为什么他们需要 SLO， [SRE 为什么需要 SLO](02-implementing-slos.md#ref-idm140087959101984)
  - 工作过载（见过载、识别和恢复）
- 分期， [新增缺陷](08-on-call.md#ref-idm140087956570528)
- 利益相关方，从 SLO 获得协议， [与利益相关方达成共识](02-implementing-slos.md#ref-idm140087958811984)
- 有状态系统

  - 流量拥挤， [流量镜像](16-canarying-releases.md#ref-idm140087953088032)
  - 使用自动扩缩容， [管理有状态系统](11-managing-load.md#ref-idm140087955100576)
- statsd 度量聚合守护程序， [优先采用松耦合设计](04-monitoring.md#ref-idm140087958083248)
- 存储系统， [组件类型](02-implementing-slos.md#ref-idm140087958988464)

  - 基于 filer 的主目录的替代方案， [我们的方案](06-eliminating-toil.md#ref-idm140087957135424)
- 风暴（第一组 SRE 团队）， [磨合期](20-sre-team-lifecycles.md#ref-idm140087952151264)
- 压力源（心理），识别和缓解， [识别并缓解心理和社会压力](17-identifying-and-recovering-from-overload.md#ref-idm140087952829680)
- 字符串插值， [陷阱一：忽视配置本质上是编程语言问题](15-configuration-specifics.md#ref-idm140087953701504)
- 沉没成本谬误， [问题描述](17-identifying-and-recovering-from-overload.md#ref-idm140087952998336)
- 事后复盘中的多余（不良）语言， [措辞情绪化](10-postmortem-culture-learning-from-failure.md#ref-idm140087955798144)
- 支持服务，决定， [把“做不做”换成“何时做”](01-how-sre-relates-to-devops.md#ref-idm140087959152032)
- 生存一周文化， [情景：“熬过这一周”的文化](08-on-call.md#ref-ix_surv)-[建议二：改善团队关系](08-on-call.md#ref-idm140087956292640)

  - 在 SRE 中赋予 OPS 工程师权力， [建议一：给运维工程师充分授权](08-on-call.md#ref-idm140087956309936)
  - 改善团队关系， [建议二：改善团队关系](08-on-call.md#ref-idm140087956304064)
- 值班调度中的交换（短期）， [为临时换班做好准备](08-on-call.md#ref-idm140087956364224)
- 超负荷症状， [识别过载的迹象](17-identifying-and-recovering-from-overload.md#ref-idm140087952864848)
- 系统架构，在与 SRE 的采访中涵盖， [物色第一位 SRE 工程师](20-sre-team-lifecycles.md#ref-idm140087952240448)
- 用于数据处理流水线的系统图， [系统图](13-data-processing-pipelines.md#ref-idm140087954513024)
- 值班告警的系统性修复， [后续跟进是否到位](08-on-call.md#ref-idm140087956450688)
- 系统

  - 复杂性，措施， [度量复杂度](07-simplicity.md#ref-idm140087957001776)
  - 保留建筑图纸， [简洁性贯穿端到端，正是 SRE 的长处](07-simplicity.md#ref-idm140087956980864)
  - 成熟度， [如何起步](02-implementing-slos.md#ref-idm140087959088560)

<!-- English original
<a id="sec-20"></a>
-->

<a id="sec-20"></a>

<!-- English original
## T
-->

## T

<!-- English original
- TCP, [Anycast](11-managing-load.md#ref-idm140087955276752)
- team, existing, converting to SRE team, [Converting a team in place](20-sre-team-lifecycles.md#ref-idm140087952153152), [Norming](20-sre-team-lifecycles.md#ref-idm140087952048976)

  - risks and mitigations for, [A team converted in place](20-sre-team-lifecycles.md#ref-idm140087952097792)
- templates

  - for postmortems, [Postmortem Templates](10-postmortem-culture-learning-from-failure.md#ref-idm140087955387760)
  - templating engines, using for configuration, [Pitfall 1: Failing to Recognize Configuration as a Programming Language Problem](15-configuration-specifics.md#ref-idm140087953704704)
  - testing templates in a configuration system, [Testing](15-configuration-specifics.md#ref-idm140087953466288)
  - using for configurations, [Integrating the Configuration Language](15-configuration-specifics.md#ref-idm140087953552832)
- testing

  - alerting logic in monitoring system, [Testing Alerting Logic](04-monitoring.md#ref-idm140087957986704)
  - automated tests, [Release Engineering Principles](16-canarying-releases.md#ref-idm140087953340464)
  - for configuration systems, [Testing](15-configuration-specifics.md#ref-idm140087953464160)
  - for preexisting bugs in production environment, [Preexisting bugs](08-on-call.md#ref-idm140087956591408)
  - quick fixes for bugs, [Mitigation delay](08-on-call.md#ref-idm140087956503824)
  - software testing to reduce bugs reaching production, [New bugs](08-on-call.md#ref-idm140087956578752)
  - testing pyramid philosophy in Spotify development process, [Development process](13-data-processing-pipelines.md#ref-idm140087954000592)
  - unit and integration testing, data processing pipeline, [Pipeline maturity matrix](13-data-processing-pipelines.md#ref-idm140087954242288)
- The Home Depot (THD) (see Home Depot, SLO case study)
- three Cs of incident management, [Incident Command System](09-incident-response.md#ref-idm140087956257296)
- tickets

  - new ticket SLO in perceived overload case study, [Background](17-identifying-and-recovering-from-overload.md#ref-idm140087952959888)
  - P1-P5 tickets in Evernote/Google relationship, [Breaking Down the SLO Wall Between Customer and Cloud Provider](03-slo-engineering-case-studies.md#ref-idm140087958470336)
  - SLOs in Home Depot case study, [Tickets](03-slo-engineering-case-studies.md#ref-idm140087958364752)
  - support tickets for Home Depot services, [The SLO Culture Project](03-slo-engineering-case-studies.md#ref-idm140087958408208)
  - ticket toil, [Business Processes](06-eliminating-toil.md#ref-idm140087957523168)
- tiered SRE engagement, [Outcomes](07-simplicity.md#ref-idm140087956881552)
- time for postmortems, lacking, [Lacking time to write postmortems](10-postmortem-culture-learning-from-failure.md#ref-idm140087955411872)
- time windows for SLOs, [Choosing an Appropriate Time Window](02-implementing-slos.md#ref-idm140087958820080)

  - at Evernote, [Introduction of SLOs: A Journey in Progress](03-slo-engineering-case-studies.md#ref-idm140087958522384)
- timeliness SLO (Spotify case study), [Timeliness](13-data-processing-pipelines.md#ref-idm140087954088048)
- toil

  - configuration-induced, [Configuration-Induced Toil](15-configuration-specifics.md#ref-idm140087953766976)

    - reducing, [Reducing Configuration-Induced Toil](15-configuration-specifics.md#ref-idm140087953750032)
  - getting ahead of by helping customers, [When Your Customers Have a Hard Time, You Have to Slow Down](19-sre-reaching-beyond-your-walls.md#ref-idm140087952379120)
  - metrics in work overload, [Recognizing the Symptoms of Overload](17-identifying-and-recovering-from-overload.md#ref-idm140087952844688)
  - working to minimize in SRE, [Work to Minimize Toil](01-how-sre-relates-to-devops.md#ref-idm140087959277328)
- toil, eliminating, [Eliminating Toil](06-eliminating-toil.md#ref-ix_toil)-[Conclusion](06-eliminating-toil.md#ref-idm140087957017664)

  - case study, decommissioning filer-backed home directories, [Case Study 2: Decommissioning Filer-Backed Home Directories](06-eliminating-toil.md#ref-ix_toilcase2)-[Employ organizational nudges](06-eliminating-toil.md#ref-idm140087957033952)

    - background, [Background](06-eliminating-toil.md#ref-idm140087957154576)
    - decision on the solution, [What We Decided to Do](06-eliminating-toil.md#ref-idm140087957136704)
    - design and implementation, [Design and Implementation](06-eliminating-toil.md#ref-idm140087957112400)
    - key components of the solution, [Moonwalk](06-eliminating-toil.md#ref-ix_toilcase2key)-[Archiving and migration automation](06-eliminating-toil.md#ref-idm140087957062032)
    - lessons learned, [Lessons Learned](06-eliminating-toil.md#ref-ix_toilcase2less)-[Employ organizational nudges](06-eliminating-toil.md#ref-idm140087957027728)
    - problem statement, [Problem Statement](06-eliminating-toil.md#ref-idm140087957150432)
  - case study, reducing toil in datacenter with automation, [Case Study 1: Reducing Toil in the Datacenter with Automation](06-eliminating-toil.md#ref-ix_toilcase1)-[Think holistically](06-eliminating-toil.md#ref-idm140087957192448)

    - background, [Background](06-eliminating-toil.md#ref-ix_toilcase1bkg)-[Problem Statement](06-eliminating-toil.md#ref-idm140087957309408)
    - decision on the solution, [What We Decided to Do](06-eliminating-toil.md#ref-idm140087957297328)
    - design first effort, Saturn line-card repair, [Design First Effort: Saturn Line-Card Repair](06-eliminating-toil.md#ref-idm140087957290432)
    - design second effort, Saturn vs. Jupiter line-card repair, [Implementation](06-eliminating-toil.md#ref-idm140087957256560)
    - implementation, Jupiter line-card repair, [Implementation](06-eliminating-toil.md#ref-idm140087957242176)
    - implementation, Saturn line-card repair with automation, [Implementation](06-eliminating-toil.md#ref-idm140087957284528)
    - lessons learned, [Lessons Learned](06-eliminating-toil.md#ref-ix_toilcase1less)-[Think holistically](06-eliminating-toil.md#ref-idm140087957175648)
    - problem statement, [Problem Statement](06-eliminating-toil.md#ref-idm140087957307744)
  - characteristics and examples of toil, [What Is Toil?](06-eliminating-toil.md#ref-ix_toildef)-[What Is Toil?](06-eliminating-toil.md#ref-idm140087957572704)
  - measuring toil, [Measuring Toil](06-eliminating-toil.md#ref-ix_toilmeas)-[Measuring Toil](06-eliminating-toil.md#ref-idm140087957532752)
  - taxonomy of toil, [Toil Taxonomy](06-eliminating-toil.md#ref-ix_toiltax)-[Troubleshooting for Opaque Architectures](06-eliminating-toil.md#ref-idm140087957476064)

    - business processes, [Business Processes](06-eliminating-toil.md#ref-idm140087957525120)
    - cost engineering and capacity planning, [Cost Engineering and Capacity Planning](06-eliminating-toil.md#ref-idm140087957500736)
    - migrations, [Migrations](06-eliminating-toil.md#ref-idm140087957505984)
    - production interrupts, [Production Interrupts](06-eliminating-toil.md#ref-idm140087957510288)
    - release shepherding, [Release Shepherding](06-eliminating-toil.md#ref-idm140087957508096)
    - troubleshooting for opaque architectures, [Troubleshooting for Opaque Architectures](06-eliminating-toil.md#ref-idm140087957484240)
  - toil management strategies, [Toil Management Strategies](06-eliminating-toil.md#ref-ix_toilmgmt)-[Use Feedback to Improve](06-eliminating-toil.md#ref-idm140087957364848)

    - assessing risks in automation, [Assess Risk Within Automation](06-eliminating-toil.md#ref-idm140087957397936)
    - automating toil response, [Automate Toil Response](06-eliminating-toil.md#ref-idm140087957400592)
    - engineering toil out of the system, [Engineer Toil Out of the System](06-eliminating-toil.md#ref-idm140087957462432)
    - getting support from management and colleagues, [Get Support from Management and Colleagues](06-eliminating-toil.md#ref-idm140087957430800)
    - identifying and measuring toil, [Identify and Measure Toil](06-eliminating-toil.md#ref-idm140087957467088)
    - increasing uniformity, [Increase Uniformity](06-eliminating-toil.md#ref-idm140087957414496)
    - legacy systems, [Use Feedback to Improve](06-eliminating-toil.md#ref-idm140087957371664)
    - promoting toil reduction as a feature, [Promote Toil Reduction as a Feature](06-eliminating-toil.md#ref-idm140087957421680)
    - providing self-service methods, [Provide Self-Service Methods](06-eliminating-toil.md#ref-idm140087957434144)
    - rejecting toil, [Reject the Toil](06-eliminating-toil.md#ref-idm140087957456928)
    - starting small, then improving, [Start Small and Then Improve](06-eliminating-toil.md#ref-idm140087957417600)
    - starting with human-backed interfaces, [Start with Human-Backed Interfaces](06-eliminating-toil.md#ref-idm140087957441008)
    - using feedback to improve, [Use Feedback to Improve](06-eliminating-toil.md#ref-idm140087957379264)
    - using open source and third-party tools, [Use Open Source and Third-Party Tools](06-eliminating-toil.md#ref-idm140087957383232)
    - using SLOs to reduce toil, [Use SLOs to Reduce Toil](06-eliminating-toil.md#ref-idm140087957448448)
- tooling

  - in DevOps and SRE, [Compare and Contrast](01-how-sre-relates-to-devops.md#ref-idm140087959210000)
  - relationship with culture in DevOps, [Tooling and Culture Are Interrelated](01-how-sre-relates-to-devops.md#ref-idm140087959310352)
  - using same tooling regardless of job title, [Use the Same Tooling, Regardless of Function or Job Title](01-how-sre-relates-to-devops.md#ref-idm140087959229344)
- tools

  - common tooling adoption in SRE, case study, [Background](21-organizational-change-management-in-sre.md#ref-ix_toolscs)-[Lessons Learned](21-organizational-change-management-in-sre.md#ref-idm140087951550880)
  - for configuration systems, [Tooling](15-configuration-specifics.md#ref-idm140087953470464)
  - for incident response, [Tools used for incident response](09-incident-response.md#ref-idm140087956017600)
  - for postmortems, [Postmortem Tooling](10-postmortem-culture-learning-from-failure.md#ref-idm140087955366336)
  - in configuration system, [Importance of Tooling](14-configuration-design-and-best-practices.md#ref-idm140087953825920)
  - increasing uniformity in, [Increase Uniformity](06-eliminating-toil.md#ref-idm140087957407664)
  - using open source and third-party tools, [Use Open Source and Third-Party Tools](06-eliminating-toil.md#ref-idm140087957383488)
- traffic teeing, [Traffic Teeing](16-canarying-releases.md#ref-idm140087953078960)
- traffic volume metrics, [The SLO Culture Project](03-slo-engineering-case-studies.md#ref-idm140087958409056)

  - SLOs in Home Depot case study, [Traffic volume](03-slo-engineering-case-studies.md#ref-idm140087958384816)
- training

  - for incident response, [Incident Response Training](09-incident-response.md#ref-idm140087955999072)
  - for SREs, [Training](20-sre-team-lifecycles.md#ref-idm140087951849952)
  - new SRE team at Google, [Training roadmap](08-on-call.md#ref-idm140087956763552)
  - teaching customers, [You Will Need to Practice SRE with Your Customers](19-sre-reaching-beyond-your-walls.md#ref-idm140087952376736)
  - to reduce perceived work overload, [Mid-term actions](17-identifying-and-recovering-from-overload.md#ref-idm140087952896832)
  - using postmortems to train new engineers, [Hold training exercises](10-postmortem-culture-learning-from-failure.md#ref-idm140087955440320)
- travel for SRE teams, [Travel](20-sre-team-lifecycles.md#ref-idm140087951817808)
- triaging interrupts, [Lessons Learned](17-identifying-and-recovering-from-overload.md#ref-idm140087952982208)
- troubleshooting for opaque architectures, [Troubleshooting for Opaque Architectures](06-eliminating-toil.md#ref-idm140087957485312)
- truncated exponential backoff, [Future-proofing](11-managing-load.md#ref-idm140087955140288)
- two-phase mutations, [Idempotent and Two-Phase Mutations](13-data-processing-pipelines.md#ref-idm140087954357168)
-->

- TCP， [任播](11-managing-load.md#ref-idm140087955276752)
- 团队，现有，转换为 SRE 团队， [将现有团队转型为 SRE 团队](20-sre-team-lifecycles.md#ref-idm140087952153152), [规范期](20-sre-team-lifecycles.md#ref-idm140087952048976)

  - 风险和缓解措施， [由原团队直接转型的团队](20-sre-team-lifecycles.md#ref-idm140087952097792)
- 模板

  - 对于事后复盘， [事后复盘模板](10-postmortem-culture-learning-from-failure.md#ref-idm140087955387760)
  - 模板引擎，用于配置， [陷阱一：忽视配置本质上是编程语言问题](15-configuration-specifics.md#ref-idm140087953704704)
  - 在配置系统中测试模板， [测试](15-configuration-specifics.md#ref-idm140087953466288)
  - 用于配置， [集成配置语言](15-configuration-specifics.md#ref-idm140087953552832)
- 测试

  - 监控系统中的告警逻辑， [测试告警逻辑](04-monitoring.md#ref-idm140087957986704)
  - 自动化测试， [发布工程原则](16-canarying-releases.md#ref-idm140087953340464)
  - 对于配置系统， [测试](15-configuration-specifics.md#ref-idm140087953464160)
  - 对于生产环境中的预先存在的错误， [已有缺陷](08-on-call.md#ref-idm140087956591408)
  - 快速修复错误， [止血耗时](08-on-call.md#ref-idm140087956503824)
  - 软件测试以减少到达生产的错误， [新增缺陷](08-on-call.md#ref-idm140087956578752)
  - 在 Spotify 开发过程中测试金字塔哲学， [开发流程](13-data-processing-pipelines.md#ref-idm140087954000592)
  - 单元和集成测试，数据处理流水线， [流水线成熟度矩阵](13-data-processing-pipelines.md#ref-idm140087954242288)
- 家得宝（THD）（见 Home Depot，SLO 案例研究）
- 事件管理的三个 C [事件指挥系统](09-incident-response.md#ref-idm140087956257296)
- 工单

  - 感知过载案例研究中的新工单 SLO， [背景](17-identifying-and-recovering-from-overload.md#ref-idm140087952959888)
  - Evernote/Google 关系中的 P1-P5 工单， [打破客户与云服务商之间的 SLO 壁垒](03-slo-engineering-case-studies.md#ref-idm140087958470336)
  - 家得宝案例研究中的 SLO， [工单](03-slo-engineering-case-studies.md#ref-idm140087958364752)
  - Home Depot 服务的支持工单， [SLO 文化项目](03-slo-engineering-case-studies.md#ref-idm140087958408208)
  - 工单 [业务流程](06-eliminating-toil.md#ref-idm140087957523168)
- 分层 SRE 参与， [成效](07-simplicity.md#ref-idm140087956881552)
- 事后复盘的时间，缺乏， [没有时间撰写复盘报告](10-postmortem-culture-learning-from-failure.md#ref-idm140087955411872)
- SLO 的时间窗口， [选择合适的时间窗口](02-implementing-slos.md#ref-idm140087958820080)

  - 在 Evernote， [引入 SLO 的历程](03-slo-engineering-case-studies.md#ref-idm140087958522384)
- 及时性 SLO（发现案例研究）， [时效性](13-data-processing-pipelines.md#ref-idm140087954088048)
- 琐碎事务

  - 配置引起的， [配置引发的琐碎事务](15-configuration-specifics.md#ref-idm140087953766976)

    - 减少， [减少配置引发的琐碎事务](15-configuration-specifics.md#ref-idm140087953750032)
  - 通过帮助客户，领先一步， [客户遇到困难时，你也要放慢脚步](19-sre-reaching-beyond-your-walls.md#ref-idm140087952379120)
  - 工作过载中的指标， [识别过载的迹象](17-identifying-and-recovering-from-overload.md#ref-idm140087952844688)
  - 在 SRE 中尽量减少 [尽量减少琐碎事务](01-how-sre-relates-to-devops.md#ref-idm140087959277328)
- 琐碎事务，消除， [消除琐碎事务](06-eliminating-toil.md#ref-ix_toil)-[结语](06-eliminating-toil.md#ref-idm140087957017664)

  - 案例研究，退役 Filer 支持的主目录， [案例二：停用文件服务器上的用户主目录](06-eliminating-toil.md#ref-ix_toilcase2)-[通过组织措施引导行为](06-eliminating-toil.md#ref-idm140087957033952)

    - 背景， [背景](06-eliminating-toil.md#ref-idm140087957154576)
    - 决定解决， [我们的方案](06-eliminating-toil.md#ref-idm140087957136704)
    - 设计与实现， [设计与实现](06-eliminating-toil.md#ref-idm140087957112400)
    - 解决方案的关键组成部分， [Moonwalk](06-eliminating-toil.md#ref-ix_toilcase2key)-[自动归档与迁移](06-eliminating-toil.md#ref-idm140087957062032)
    - 吸取的教训， [经验教训](06-eliminating-toil.md#ref-ix_toilcase2less)-[通过组织措施引导行为](06-eliminating-toil.md#ref-idm140087957027728)
    - 问题陈述， [问题描述](06-eliminating-toil.md#ref-idm140087957150432)
  - 案例研究，通过自动化减少数据中心的琐碎事务， [案例一：通过自动化减少数据中心的琐碎事务](06-eliminating-toil.md#ref-ix_toilcase1)-[从全局考虑问题](06-eliminating-toil.md#ref-idm140087957192448)

    - 背景， [背景](06-eliminating-toil.md#ref-ix_toilcase1bkg)-[问题描述](06-eliminating-toil.md#ref-idm140087957309408)
    - 决定解决， [我们的方案](06-eliminating-toil.md#ref-idm140087957297328)
    - 设计第一努力，Saturn 线卡维修， [第一版设计：维修 Saturn 线卡](06-eliminating-toil.md#ref-idm140087957290432)
    - 设计第二次努力，Saturn 与 Jupiter 线卡修复， [实现](06-eliminating-toil.md#ref-idm140087957256560)
    - 实施，Jupiter 线卡修复， [实现](06-eliminating-toil.md#ref-idm140087957242176)
    - 实施，Saturn 线卡修复自动化， [实现](06-eliminating-toil.md#ref-idm140087957284528)
    - 吸取的教训， [经验教训](06-eliminating-toil.md#ref-ix_toilcase1less)-[从全局考虑问题](06-eliminating-toil.md#ref-idm140087957175648)
    - 问题陈述， [问题描述](06-eliminating-toil.md#ref-idm140087957307744)
  - 琐碎事务的特点和例子， [什么是琐碎事务？](06-eliminating-toil.md#ref-ix_toildef)-[什么是琐碎事务？](06-eliminating-toil.md#ref-idm140087957572704)
  - 测量琐碎事务， [度量琐碎事务](06-eliminating-toil.md#ref-ix_toilmeas)-[度量琐碎事务](06-eliminating-toil.md#ref-idm140087957532752)
  - 琐碎事务的分类学， [琐碎事务的分类](06-eliminating-toil.md#ref-ix_toiltax)-[在不透明的架构中排查故障](06-eliminating-toil.md#ref-idm140087957476064)

    - 业务流程， [业务流程](06-eliminating-toil.md#ref-idm140087957525120)
    - 成本工程和容量规划， [成本工程与容量规划](06-eliminating-toil.md#ref-idm140087957500736)
    - 迁移、 [迁移](06-eliminating-toil.md#ref-idm140087957505984)
    - 生产中断， [生产环境中的临时干扰](06-eliminating-toil.md#ref-idm140087957510288)
    - 释放牧羊人， [跟进发布](06-eliminating-toil.md#ref-idm140087957508096)
    - 不透明架构的故障排查， [在不透明的架构中排查故障](06-eliminating-toil.md#ref-idm140087957484240)
  - 琐碎事务管理策略， [管理琐碎事务的策略](06-eliminating-toil.md#ref-ix_toilmgmt)-[根据反馈改进](06-eliminating-toil.md#ref-idm140087957364848)

    - 评估自动化风险， [评估自动化风险](06-eliminating-toil.md#ref-idm140087957397936)
    - 自动化琐碎事务响应， [自动处理琐碎事务](06-eliminating-toil.md#ref-idm140087957400592)
    - 工程系统从系统中提取， [用工程手段消除系统中的琐碎事务](06-eliminating-toil.md#ref-idm140087957462432)
    - 获得管理层和同事的支持， [争取管理层和同事的支持](06-eliminating-toil.md#ref-idm140087957430800)
    - 识别和测量琐碎事务， [识别和度量琐碎事务](06-eliminating-toil.md#ref-idm140087957467088)
    - 增加统一性， [提高一致性](06-eliminating-toil.md#ref-idm140087957414496)
    - 传统系统， [根据反馈改进](06-eliminating-toil.md#ref-idm140087957371664)
    - 促进减少琐碎事务作为一项功能， [把减少琐碎事务作为一项功能来推广](06-eliminating-toil.md#ref-idm140087957421680)
    - 提供自助服务方式， [提供自助服务](06-eliminating-toil.md#ref-idm140087957434144)
    - 拒绝琐碎事务， [拒绝琐碎事务](06-eliminating-toil.md#ref-idm140087957456928)
    - 从小开始，然后改进， [从小处着手，逐步改进](06-eliminating-toil.md#ref-idm140087957417600)
    - 从人工支持的接口开始， [从人工处理的接口起步](06-eliminating-toil.md#ref-idm140087957441008)
    - 利用反馈改进， [根据反馈改进](06-eliminating-toil.md#ref-idm140087957379264)
    - 使用开源和第三方工具， [使用开源工具和第三方工具](06-eliminating-toil.md#ref-idm140087957383232)
    - 使用 SLO 来减少琐碎事务， [借助 SLO 减少琐碎事务](06-eliminating-toil.md#ref-idm140087957448448)
- 工具

  - 在 DevOps 和 SRE 中， [异同对比](01-how-sre-relates-to-devops.md#ref-idm140087959210000)
  - DevOps 中与文化的关系， [工具与文化相互影响](01-how-sre-relates-to-devops.md#ref-idm140087959310352)
  - 无论职称如何使用相同的工具， [不同职能和岗位使用同一套工具](01-how-sre-relates-to-devops.md#ref-idm140087959229344)
- 工具

  - SRE、案例研究中的常见工具采用 [背景](21-organizational-change-management-in-sre.md#ref-ix_toolscs)-[经验教训](21-organizational-change-management-in-sre.md#ref-idm140087951550880)
  - 对于配置系统， [工具](15-configuration-specifics.md#ref-idm140087953470464)
  - 对于事件响应， [事件响应工具](09-incident-response.md#ref-idm140087956017600)
  - 对于事后复盘， [事后复盘工具](10-postmortem-culture-learning-from-failure.md#ref-idm140087955366336)
  - 在配置系统中， [工具的重要性](14-configuration-design-and-best-practices.md#ref-idm140087953825920)
  - 不断增强统一性， [提高一致性](06-eliminating-toil.md#ref-idm140087957407664)
  - 使用开源和第三方工具， [使用开源工具和第三方工具](06-eliminating-toil.md#ref-idm140087957383488)
- 流量拥堵， [流量镜像](16-canarying-releases.md#ref-idm140087953078960)
- 流量指标， [SLO 文化项目](03-slo-engineering-case-studies.md#ref-idm140087958409056)

  - 家得宝案例研究中的 SLO， [流量](03-slo-engineering-case-studies.md#ref-idm140087958384816)
- 训练

  - 对于事件响应， [事件响应培训](09-incident-response.md#ref-idm140087955999072)
  - 对于 SRE， [培训](20-sre-team-lifecycles.md#ref-idm140087951849952)
  - Google 的新 SRE 团队， [培训计划](08-on-call.md#ref-idm140087956763552)
  - 教导客户， [你需要和客户一起实践 SRE](19-sre-reaching-beyond-your-walls.md#ref-idm140087952376736)
  - 为了减少感知的工作过载， [中期措施](17-identifying-and-recovering-from-overload.md#ref-idm140087952896832)
  - 使用事后复盘培训新工程师， [开展培训演练](10-postmortem-culture-learning-from-failure.md#ref-idm140087955440320)
- 为 SRE 团队旅行， [出差](20-sre-team-lifecycles.md#ref-idm140087951817808)
- 分行中断， [经验教训](17-identifying-and-recovering-from-overload.md#ref-idm140087952982208)
- 不透明架构的故障排查， [在不透明的架构中排查故障](06-eliminating-toil.md#ref-idm140087957485312)
- 截断指数回退， [为将来做好准备](11-managing-load.md#ref-idm140087955140288)
- 两相突变， [幂等变更与两阶段变更](13-data-processing-pipelines.md#ref-idm140087954357168)

<!-- English original
<a id="sec-21"></a>
-->

<a id="sec-21"></a>

<!-- English original
## U
-->

## U

<!-- English original
- ulimit utility, [Guarding Against Abusive Configuration](15-configuration-specifics.md#ref-idm140087953373520)
- unhealthy instances, handling, [Handling Unhealthy Machines](11-managing-load.md#ref-idm140087955117696)
- uniformity, increasing, [Increase Uniformity](06-eliminating-toil.md#ref-idm140087957414080), [Melt snowflakes](06-eliminating-toil.md#ref-idm140087957053360)
- unsupported phase, service lifecycle, [Phase 7: Unsupported](18-sre-engagement-model.md#ref-idm140087952727776)
- user behaviors causing bugs to manifest, [New bugs](08-on-call.md#ref-idm140087956555440)
- user journeys, modeling, [Modeling User Journeys](02-implementing-slos.md#ref-idm140087958642720)
- user-centric view (configuration), [Configuration Asks Users Questions](14-configuration-design-and-best-practices.md#ref-idm140087953905504)

  - mandatory and optional configuration questions, [Mandatory and Optional Questions](14-configuration-design-and-best-practices.md#ref-idm140087953899184)
  - questions asked should be close to user goals, [Questions Should Be Close to User Goals](14-configuration-design-and-best-practices.md#ref-idm140087953906432)
- users

  - deciding reliability, [Your Users, Not Your Monitoring, Decide Your Reliability](19-sre-reaching-beyond-your-walls.md#ref-idm140087952414560)
  - helping past difficulties, [When Your Customers Have a Hard Time, You Have to Slow Down](19-sre-reaching-beyond-your-walls.md#ref-idm140087952386848)
- utilization

  - infrastructure utilization in Home Depot case study, [Infrastructure utilization](03-slo-engineering-case-studies.md#ref-idm140087958389568)
  - measurement in Home Depot case study, [The SLO Culture Project](03-slo-engineering-case-studies.md#ref-idm140087958414880)
  - monitoring system metrics on saturation, [Saturation](04-monitoring.md#ref-idm140087958027856)
-->

- ulimit 实用程序， [防范配置滥用](15-configuration-specifics.md#ref-idm140087953373520)
- 不健康的实例，处理， [处理不健康的机器](11-managing-load.md#ref-idm140087955117696)
- 均匀性，增加， [提高一致性](06-eliminating-toil.md#ref-idm140087957414080), [消除特例](06-eliminating-toil.md#ref-idm140087957053360)
- 不支持的阶段，服务生命周期， [阶段七：停止支持](18-sre-engagement-model.md#ref-idm140087952727776)
- 导致错误表现的用户行为， [新增缺陷](08-on-call.md#ref-idm140087956555440)
- 用户路径、建模、 [用户路径建模](02-implementing-slos.md#ref-idm140087958642720)
- 以用户为中心的视图（配置）， [配置向用户提出问题](14-configuration-design-and-best-practices.md#ref-idm140087953905504)

  - 强制性和可选配置问题， [必答问题与可选问题](14-configuration-design-and-best-practices.md#ref-idm140087953899184)
  - 提出的问题应该接近用户目标， [问题应贴近用户目标](14-configuration-design-and-best-practices.md#ref-idm140087953906432)
- 用户

  - 确定可靠性， [用户体验决定可靠性，监控无法代替用户判断](19-sre-reaching-beyond-your-walls.md#ref-idm140087952414560)
  - 帮助过去的困难， [客户遇到困难时，你也要放慢脚步](19-sre-reaching-beyond-your-walls.md#ref-idm140087952386848)
- 采用

  - 家得宝案例研究中的基础设施利用率， [基础设施利用率](03-slo-engineering-case-studies.md#ref-idm140087958389568)
  - 家得宝案例研究中的测量， [SLO 文化项目](03-slo-engineering-case-studies.md#ref-idm140087958414880)
  - 监控饱和度的系统指标， [饱和度](04-monitoring.md#ref-idm140087958027856)

<!-- English original
<a id="sec-22"></a>
-->

<a id="sec-22"></a>

<!-- English original
## V
-->

## V

<!-- English original
- VALET (SLOs at Home Depot), [VALET](03-slo-engineering-case-studies.md#ref-idm140087958362000)
- versioning, using with configurations, [Ownership and Change Tracking](14-configuration-design-and-best-practices.md#ref-idm140087953796720), [Versioning](15-configuration-specifics.md#ref-idm140087953488704)
- virtual machines run by cloud provider, availability of, [Breaking Down the SLO Wall Between Customer and Cloud Provider](03-slo-engineering-case-studies.md#ref-idm140087958469952)
- visualizations, [Dashboards and Reports](02-implementing-slos.md#ref-idm140087958757440)

  - (see also dashboards)
  - for data processing pipeline, [Pipeline maturity matrix](13-data-processing-pipelines.md#ref-idm140087954263968)
- volume (traffic), [The SLO Culture Project](03-slo-engineering-case-studies.md#ref-idm140087958407904)

  - (see also traffic volume metrics)
  - in Home Depot VALET SLOs, [VALET](03-slo-engineering-case-studies.md#ref-idm140087958357136)
-->

- 代客（家得宝的 SLO）， [VALET](03-slo-engineering-case-studies.md#ref-idm140087958362000)
- 版本控制，与配置一起使用， [明确负责人并跟踪变更](14-configuration-design-and-best-practices.md#ref-idm140087953796720), [版本管理](15-configuration-specifics.md#ref-idm140087953488704)
- 云提供商运行的虚拟机，可用性， [打破客户与云服务商之间的 SLO 壁垒](03-slo-engineering-case-studies.md#ref-idm140087958469952)
- 可视化， [仪表盘与报告](02-implementing-slos.md#ref-idm140087958757440)

  - （另见仪表盘）
  - 对于数据处理流水线， [流水线成熟度矩阵](13-data-processing-pipelines.md#ref-idm140087954263968)
- 音量（流量）， [SLO 文化项目](03-slo-engineering-case-studies.md#ref-idm140087958407904)

  - （另请参阅流量指标）
  - 在家得宝代客 SLO， [VALET](03-slo-engineering-case-studies.md#ref-idm140087958357136)

<!-- English original
<a id="sec-23"></a>
-->

<a id="sec-23"></a>

<!-- English original
## W
-->

## W

<!-- English original
- Waze, scaling, change management case study, [Background](21-organizational-change-management-in-sre.md#ref-ix_Wazecs)-[Lessons Learned](21-organizational-change-management-in-sre.md#ref-idm140087951635808)
- wisdom of production, [Work to Minimize Toil](01-how-sre-relates-to-devops.md#ref-idm140087959267456)
- work overload, [Identifying and Recovering from Overload](17-identifying-and-recovering-from-overload.md#ref-idm140087953053824)

  - (see also overload, identifying and recovering from)
- workloads

  - distributing between geographically split SRE teams, [Parity: Distributing Work Between Offices and Avoiding a “Night Shift”](20-sre-team-lifecycles.md#ref-idm140087951923536)
  - SRE teams having complete self-determination of, [Performing](20-sre-team-lifecycles.md#ref-idm140087952034272)
  - SRE teams regulating, [Your First SRE Team](20-sre-team-lifecycles.md#ref-idm140087952182848)
  - workload coverage, [Be Thoughtful and Disciplined](19-sre-reaching-beyond-your-walls.md#ref-idm140087952293920)
-->

- Waze, Scaling, Change Management 案例研究, [背景](21-organizational-change-management-in-sre.md#ref-ix_Wazecs)-[经验教训](21-organizational-change-management-in-sre.md#ref-idm140087951635808)
- 生产智慧， [尽量减少琐碎事务](01-how-sre-relates-to-devops.md#ref-idm140087959267456)
- 工作超负荷， [识别和从过载中恢复](17-identifying-and-recovering-from-overload.md#ref-idm140087953053824)

  - （另请参阅超载、识别和恢复）
- 工作负载

  - 在地理上分裂的 SRE 团队之间分配， [公平分工：在各地办公室之间分配工作，避免一方总值夜班](20-sre-team-lifecycles.md#ref-idm140087951923536)
  - SRE 团队具有完全自决权， [高效期](20-sre-team-lifecycles.md#ref-idm140087952034272)
  - SRE 团队监管， [第一个 SRE 团队](20-sre-team-lifecycles.md#ref-idm140087952182848)
  - 工作负载覆盖率， [深思熟虑，严守规范](19-sre-reaching-beyond-your-walls.md#ref-idm140087952293920)

<!-- English original
<a id="sec-24"></a>
-->

<a id="sec-24"></a>

<!-- English original
## X
-->

## X

<!-- English original
- x20 filesystem, [What We Decided to Do](06-eliminating-toil.md#ref-idm140087957132272)
-->

- X20 文件系统， [我们的方案](06-eliminating-toil.md#ref-idm140087957132272)

<!-- English original
<a id="sec-25"></a>
-->

<a id="sec-25"></a>

<!-- English original
## Y
-->

## Y

<!-- English original
- YAML, [Generating Config in Specific Formats](15-configuration-specifics.md#ref-idm140087953638240)

  - configs written in, JSON and, [Integrating the Configuration Language](15-configuration-specifics.md#ref-idm140087953577312)
  - JSON object encoded as YAML streams in Kubernetes, [What Kubernetes Provides](15-configuration-specifics.md#ref-idm140087953600160)
-->

- 亚尔， [生成特定格式的配置](15-configuration-specifics.md#ref-idm140087953638240)

  - 写入的配置，json 和， [集成配置语言](15-configuration-specifics.md#ref-idm140087953577312)
  - 在 Kubernetes 中编码为 YAML 流的 JSON 对象， [Kubernetes 提供的功能](15-configuration-specifics.md#ref-idm140087953600160)
